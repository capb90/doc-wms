# Mockups de Trazabilidad y Vigilancia (2026-12-01)

> **Origen:** el lienzo del usuario [«WMS Bodegas · Análisis de color»](https://claude.ai/artifact/QwFB7Da3pdouCCAA95Abvi), páginas «Trazabilidad» y «Vigilancia», copiadas aquí el 2026-12-01 desde su versión `1796161350-edb5`.
> **Plan que los usa:** [`../../plan-cerrado-f2-ajustes-pre-qa-2026-12-01.md`](../../plan-cerrado-f2-ajustes-pre-qa-2026-12-01.md).

| Archivo | Pantalla | Ruta de la app |
| --- | --- | --- |
| `TrazabilidadE.dc.html` | Trazabilidad: lista de camiones y expediente del camión (opción E) | `/` |
| `Ingreso.dc.html` | Vigilancia: registrar ingreso | `/operations/entries` |
| `Salida.dc.html` | Vigilancia: camiones en planta y registrar salida | `/operations/entries/exits` |

**Cómo leerlos:**

- Son componentes del lienzo (`.dc.html`): no se abren solos en el navegador, porque les falta el `support.js` del lienzo. Para verlos, se abre el lienzo. Para leer su estructura, textos y reglas, sirve este archivo: el marcado va arriba y los datos y reglas de ejemplo, en el `<script>` del final.
- Mandan su estructura, su orden, su jerarquía y la ubicación de sus botones. Sus colores, tipografía y medidas pasan a los componentes, clases y tokens de la app (`contexto/patrones-de-interfaz.md`, PI-31).
- Sus datos son de ejemplo: no se copian.
- Lo que el plan no toma de ellos:
  - «Deshacer» después de registrar un ingreso o una salida (D2);
  - las ayudas bajo la placa y el motivo del ingreso, y la validación del formato de la placa (D28, ajuste del usuario): solo queda la alerta del ingreso abierto;
  - los umbrales de 15 y 25 días, que son de ejemplo: los fija Administración › Umbrales de alertas (D3);
  - la barra superior y el menú lateral, que son los de la app.
