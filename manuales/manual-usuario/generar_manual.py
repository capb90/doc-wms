#!/usr/bin/env python3
"""Genera el Manual de Usuario del WMS en PDF desde los capítulos en Markdown de esta carpeta.

Uso:
    python generar_manual.py                              # ../Manual_Usuario_WMS.pdf con todos los capítulos
    python generar_manual.py --capitulos 02 --salida x.pdf   # solo esos capítulos
    python generar_manual.py --publico                       # el de la Ayuda, sin el capítulo 13

Requiere markdown y weasyprint (venv ~/.venvs/guiones-wms; ver docs/videos/guiones/generar-pdf.md).

Formato de un capítulo (NN-nombre.md): «# N · Título», una introducción y una tarea por cada «## N.M · Título».
Cada tarea lleva «<!-- video: S.V -->», las partes «**Para qué sirve.**», «**Antes de empezar.**», «**Pasos**»,
«**Qué debe ver.**» y «**Si algo falla**», y sus capturas (img/<video>-<nombre>.jpg).
Una captura pequeña se reduce con «{ancho=50}» (porcentaje del ancho de la hoja) después de la imagen.
"""
from __future__ import annotations

import argparse
import html
import re
from pathlib import Path

import markdown

AQUI = Path(__file__).resolve().parent
SALIDA = AQUI.parent / "Manual_Usuario_WMS.pdf"
# La Ayuda (/ayuda) se abre sin iniciar sesión: su manual no lleva el capítulo escrito para la gerencia.
# Queda fuera de git; lo toma `npm run catalogo` de Frontend/wms/tools/video-tutoriales.
SALIDA_PUBLICA = AQUI.parents[2] / "video-tutoriales-trabajo/salida/Manual_Usuario_WMS_publico.pdf"
NO_PUBLICOS = {"13"}
FUENTE_LETRA = '"Helvetica Neue", Helvetica, Arial, sans-serif'

CSS = """
@page { size: letter; margin: 21mm 19mm 19mm 19mm;
  @top-left { content: "Manual de Usuario · Sistema WMS"; font: 7.5pt LETRA; color: #64748b; }
  @top-right { content: string(capitulo); font: 7.5pt LETRA; color: #64748b; }
  @bottom-left { content: "Bodegas Asociadas · versión VERSION del sistema"; font: 7.5pt LETRA; color: #64748b; }
  @bottom-right { content: "Página " counter(page) " de " counter(pages); font: 600 7.5pt LETRA; color: #1e3a6e; } }
@page portada { margin: 0; @top-left { content: none } @top-right { content: none } @bottom-left { content: none } @bottom-right { content: none } }
html { font-family: LETRA; font-size: 10.5pt; line-height: 1.5; color: #1f2937; }
body { margin: 0; }
.portada { page: portada; height: 279.4mm; box-sizing: border-box; padding: 70mm 26mm 20mm; background: #11284f; color: #dbe7fb; position: relative; }
.portada h1 { font-size: 42pt; line-height: 1.05; margin: 0 0 8mm; color: #fff; }
.portada p { font-size: 13pt; max-width: 130mm; }
.portada .pie { position: absolute; left: 26mm; right: 26mm; bottom: 18mm; font-size: 9pt; display: flex; justify-content: space-between; }
.capitulo { break-before: page; }
h1.cap { string-set: capitulo content(); font-size: 24pt; line-height: 1.15; color: #11284f; margin: 0 0 3mm; }
.entrada { font-size: 11.5pt; color: #475569; margin-bottom: 7mm; }
.tarea + .tarea { break-before: page; }
.consulta + .consulta { margin-top: 9mm; }
.indice { break-before: page; } .indice h1 { font-size: 24pt; color: #11284f; margin: 0 0 5mm; }
.indice a { display: flex; color: #1f2937; text-decoration: none; font-size: 9.5pt; line-height: 1.55; padding-left: 6mm; }
.indice a.cap { font-size: 11pt; font-weight: 600; color: #11284f; padding-left: 0; margin-top: 2.5mm; break-after: avoid; }
.indice a span { flex: 1; } .indice a::after { content: target-counter(attr(href), page); }
.titulo { border-bottom: 1.5pt solid #1e3a6e; padding-bottom: 1.5mm; margin-bottom: 3.5mm; display: flex; align-items: baseline; break-after: avoid; }
h2 { font-size: 16pt; color: #11284f; margin: 0; flex: 1; }
.video { font-size: 9pt; font-weight: 600; color: #1e3a6e; }
p { margin: 0 0 3mm; } strong { font-weight: 600; color: #11284f; }
code { font-family: LETRA; font-weight: 600; color: #1e3a6e; }
ol { margin: 0 0 4mm; padding-left: 7mm; } li { margin-bottom: 1.6mm; } li::marker { font-weight: 700; color: #b45309; }
p.sigue { break-after: avoid; margin-bottom: 1.5mm; }
figure { margin: 3mm 0 5mm; break-inside: avoid; }
figure img { max-width: 100%; max-height: 72mm; border: 0.6pt solid #cbd5e1; border-radius: 2mm; box-sizing: border-box; }
figcaption { font-size: 8.5pt; color: #64748b; margin-top: 1mm; }
table { width: 100%; border-collapse: collapse; margin: 0 0 4mm; }
th { text-align: left; font-size: 9pt; color: #11284f; border-bottom: 1pt solid #1e3a6e; padding: 1.5mm 2mm 1.5mm 0; }
td { border-bottom: 0.5pt solid #dbe1ea; padding: 2mm 3mm 2mm 0; vertical-align: top; } .dos td:first-child { width: 42%; } .varias td:first-child { width: 24%; } tr { break-inside: avoid; }
blockquote { margin: 0 0 4mm; padding: 3mm 4mm; background: #f1f5fb; border-radius: 2mm; break-inside: avoid; } blockquote p { margin: 0; }
"""


def leer_portada() -> dict[str, str]:
    texto = (AQUI / "00-portada.md").read_text(encoding="utf-8")
    cuerpo = re.match(r"^---\n(.*?)\n---", texto, flags=re.S).group(1)
    return {k.strip(): v.strip() for k, _, v in (l.partition(":") for l in cuerpo.splitlines())}


def a_html(texto: str) -> str:
    h = markdown.markdown(texto, extensions=["tables", "sane_lists"])
    def figura(m: re.Match) -> str:
        estilo = f' style="width: {m.group(3)}%; max-height: none"' if m.group(3) else ""
        return f'<figure><img src="{m.group(2)}" alt="{m.group(1)}"{estilo}><figcaption>{m.group(1)}</figcaption></figure>'

    h = re.sub(r'<p><img alt="([^"]*)" src="([^"]*)" ?/?>(?:\{ancho=(\d+)\})?</p>', figura, h)
    # Con tres columnas o más, la primera va más angosta.
    h = re.sub(r"<table>(.*?)</thead>", lambda m: f'<table class="{"dos" if m.group(1).count("<th") - 1 <= 2 else "varias"}">{m.group(1)}</thead>', h, flags=re.S)
    # «Pasos» y «Si algo falla» no se separan de su lista o su tabla.
    return re.sub(r"<p>(<strong>[^<]*[^.<]</strong>(?: \([^)<]*\))?)</p>", r'<p class="sigue">\1</p>', h)


PARTES = ("**Para qué sirve.**", "**Antes de empezar.**", "**Pasos", "**Qué debe ver.**", "**Si algo falla**")


def ancla(nombre: str) -> str:
    return "s-" + nombre.split(" ")[0].replace(".", "-")


def indice(rutas: list[Path]) -> str:
    """Capítulos y secciones con su página."""
    filas = [
        f'<a class="{"cap" if nivel == "#" else "sec"}" href="#{ancla(nombre)}"><span>{html.escape(nombre)}</span></a>'
        for ruta in rutas
        for nivel, nombre in re.findall(r"^(##?) (.+)$", ruta.read_text(encoding="utf-8"), flags=re.M)
    ]
    return f'<section class="indice"><h1>Contenido</h1>{"".join(filas)}</section>'


def capitulo(ruta: Path) -> str:
    texto = ruta.read_text(encoding="utf-8")
    # «$ 90.000», «0,3 %» y «2.500 kg» no se parten entre dos líneas.
    texto = re.sub(r"\$ (?=\d)", "$\u00a0", texto)
    texto = re.sub(r"(?<=\d) (?=(?:%|kg)(?!\w))", "\u00a0", texto)
    titulo = re.search(r"^# (.+)$", texto, flags=re.M).group(1)
    intro, *tareas = re.split(r"^## ", texto.split("\n", 1)[1], flags=re.M)
    partes = [f'<h1 class="cap" id="{ancla(titulo)}">{html.escape(titulo)}</h1><div class="entrada">{a_html(intro)}</div>']
    for t in tareas:
        nombre, cuerpo = t.split("\n", 1)
        video = re.search(r"<!-- video: ([\d., ]+) -->", cuerpo)
        faltan = [p for p in PARTES if p not in cuerpo]
        if video and (faltan or "![" not in cuerpo):
            raise ValueError(f"{ruta.name} · {nombre}: falta {', '.join(faltan) or 'una captura'}")
        for img in re.findall(r"\]\((img/[^)]+)\)", cuerpo):
            if not (AQUI / img).exists():
                raise FileNotFoundError(f"{ruta.name}: no existe {img}")
        cuerpo = re.sub(r"<!--.*?-->", "", cuerpo, flags=re.S)
        etiqueta = f'<span class="video">Video {video.group(1)}</span>' if video else ""
        # Una sección con video es una tarea y empieza en su hoja; las de consulta van seguidas.
        clase = "tarea" if video else "consulta"
        partes.append(f'<section class="{clase}" id="{ancla(nombre)}"><div class="titulo"><h2>{html.escape(nombre)}</h2>{etiqueta}</div>{a_html(cuerpo)}</section>')
    return f'<section class="capitulo">{"".join(partes)}</section>'


def main() -> None:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--capitulos", nargs="*", help="Prefijos de los capítulos (p. ej. 02 03); sin esto, todos")
    p.add_argument("--salida", type=Path)
    p.add_argument("--publico", action="store_true", help="La versión de la Ayuda, sin los capítulos internos")
    args = p.parse_args()
    args.salida = args.salida or (SALIDA_PUBLICA if args.publico else SALIDA)
    meta = leer_portada()
    rutas = [r for r in sorted(AQUI.glob("[0-9][0-9]-*.md")) if r.name != "00-portada.md"]
    if args.publico:
        rutas = [r for r in rutas if r.name[:2] not in NO_PUBLICOS]
        if args.salida.resolve() == SALIDA:
            p.error("--publico no puede escribir el PDF oficial, que lleva todos los capítulos")
    if args.capitulos:
        rutas = [r for r in rutas if r.name[:2] in args.capitulos]
        if args.salida == SALIDA:
            p.error("con --capitulos indica también --salida: el PDF oficial lleva todos los capítulos")
    portada = (f'<section class="portada"><h1>{html.escape(meta["titulo"])}</h1><p>{html.escape(meta["subtitulo"])}</p>'
               f'<div class="pie"><span>Bodegas Asociadas · Sistema WMS</span><span>Versión {meta["version_sistema"]} · {meta["fecha"]}</span></div></section>')
    css = CSS.replace("LETRA", FUENTE_LETRA).replace("VERSION", meta["version_sistema"])
    doc = (f'<!doctype html><html lang="es"><head><meta charset="utf-8"><title>{meta["titulo"]} · Sistema WMS</title>'
           f"<style>{css}</style></head><body>{portada}{indice(rutas) if len(rutas) > 1 else ''}{''.join(map(capitulo, rutas))}</body></html>")
    from weasyprint import HTML

    HTML(string=doc, base_url=str(AQUI)).write_pdf(args.salida, optimize_images=True, jpeg_quality=80, dpi=200)
    print(f"PDF generado: {args.salida}")


if __name__ == "__main__":
    main()
