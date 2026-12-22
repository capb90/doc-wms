---
titulo: Guiones de Video Tutoriales
subtitulo: Guía de producción para grabar el centro de ayuda del sistema WMS — qué mostrar en pantalla y qué narrar, video por video.
alcance: 8 series · 73 videos cortos
orden: primero los roles operativos sobre la v1.0.0-rc.13; después, administración, tarifas e introducción
incluye: objetivo, rol, requisitos, guion (acción + narración) y cierre de cada video
version: 3.0
fecha: Diciembre de 2026
pie_portada: Complemento del Manual de Usuario del Sistema WMS
---

<!--
Fuente editable de los guiones. Convenciones del archivo:
- `## ` = capítulo o serie. Una serie empieza con «## Serie N · …».
- `### N.M · Título` = guion. Debajo: la línea «**Duración:** … · **Rol:** …», los campos
  «**OBJETIVO** ·», «**GRABA CON** ·», «**REQUISITOS** ·», la tabla de tres columnas y «**Cierre:**».
- Los textos de pantalla van entre «…» tal cual aparecen en el sistema (los revisa `npm run comprobar-textos`).
- La narración no dice precios, fechas ni consecutivos completos.
-->

## Registro de cambios

**Versión 3.0 · diciembre de 2026.** Reemplaza la 2.0 de octubre, que queda en `docs/archivo/videos/guiones-video-tutoriales-v2.md`. La lista completa de los 73 videos, con el video anterior del que sale cada uno, está en `docs/planes/sprint-12/videos-y-manual/plan-cerrado-s12-videos-y-manual-2026-12-22.md` §3. Los guiones se agregan aquí serie por serie, a medida que se producen.

## Serie 4 · Vigilancia

Ingreso y salida de vehículos en portería.

### 4.1 · Registrar el ingreso
**Duración:** pendiente · **Rol:** Operario vigilancia

**OBJETIVO** · Registrar la entrada de un camión con su placa y su motivo.
**GRABA CON** · `video.vigilancia` (C2).
**REQUISITOS** · Dos camiones en planta (VID107 y VID102). VID101 sin registrar: se crea en cámara.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Abre `Vigilancia › Ingreso`. **Verás:** «Registrar ingreso» a la izquierda; a la derecha, «En planta ahora» y «Movimientos de hoy». | “En este video vas a registrar la entrada de un camión. A la derecha ves cuántos vehículos hay en planta y los ingresos de hoy.” |
| 2 | Escribe «vid 101» en «Placa». **Verás:** que queda VID101. | “Escribe la placa. El sistema quita los espacios y la pasa a mayúsculas. Si el camión viene por primera vez, se crea solo.” |
| 3 | En «Motivo de ingreso» escribe «descargue» y elige «Descargue mercancia importacion». | “Elige el motivo. Puedes escribir unas letras para encontrarlo más rápido. El motivo decide a dónde sigue el camión: a Báscula o directo a Bodega.” |
| 4 | En «Observaciones» escribe Carta porte DEMO-CP-0001. | “Las observaciones son opcionales. Sirven para dejar un dato útil, como la carta porte o un sello roto.” |
| 5 | Pulsa «Registrar ingreso». **Verás:** el aviso verde con la placa y la hora, y un vehículo más en «En planta ahora». | “Presiona Registrar ingreso. El aviso verde confirma la placa y la hora, que pone el sistema. El camión ya cuenta como uno más en planta.” |
| 6 | Escribe VID102. **Verás:** «No se puede abrir otro ingreso.» y «Registrar su salida». | “Si el camión ya está en planta, el sistema avisa y no deja abrir otro ingreso. Primero hay que registrar su salida, y desde aquí mismo puedes ir a hacerlo.” |
| 7 | Pulsa «Limpiar». **Verás:** el formulario vacío y los atajos «Enter» y «Esc». | “Limpiar borra el formulario. También puedes usar el teclado: Enter registra y Escape limpia.” |

**Cierre:** El ingreso quedó registrado. En el siguiente video vas a registrar la salida.
