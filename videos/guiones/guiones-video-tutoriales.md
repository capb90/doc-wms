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
**Duración:** 1:15 · **Rol:** Operario vigilancia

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

### 4.2 · Registrar la salida
**Duración:** 1:09 · **Rol:** Operario vigilancia

**OBJETIVO** · Registrar la salida de un camión y saber qué hacer cuando el sistema no la permite.
**GRABA CON** · `video.vigilancia` (C2).
**REQUISITOS** · Cuatro camiones en planta: VID104 (cuatro días), VID107, VID102 (con un pesaje de báscula sin terminar) y VID101. Límites de tiempo en planta: amarillo a los 3 días y rojo a los 7.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Abre `Vigilancia › Salida`. **Verás:** los camiones en planta, con el tiempo que lleva cada uno en «En planta»; el de VID104, en color. | “En este video vas a registrar la salida de un camión. Aquí están todos los que siguen en planta y el tiempo que llevan. Si el tiempo sale en color, el camión se ha demorado más de lo normal.” |
| 2 | Escribe «vid107» en el filtro «Placa». **Verás:** solo VID107. | “Escribe la placa para encontrar el camión. Puedes usar minúsculas.” |
| 3 | Pulsa «Registrar salida». **Verás:** la fila resaltada con «Cancelar» y «Confirmar salida». | “Presiona Registrar salida. El sistema te pide confirmar en la misma fila. Revisa que la placa sea la correcta.” |
| 4 | Pulsa «Confirmar salida». **Verás:** el aviso verde con la hora y el tiempo en planta; VID107 sale de la lista. | “Presiona Confirmar salida. El aviso muestra la hora y cuánto tiempo estuvo el camión, que ya no aparece en la lista.” |
| 5 | Escribe «vid102» y pulsa Enter dos veces. **Verás:** el aviso de que el camión tiene un pesaje de báscula sin terminar. | “También puedes usar el teclado: Enter para pedir la salida y Enter para confirmarla. Este camión no puede salir, porque tiene un pesaje sin terminar. Báscula debe terminarlo o anularlo primero.” |
| 6 | Pulsa «Cancelar» y escribe «vid999». **Verás:** «no tiene un ingreso abierto» y el enlace «Registrar ingreso →». | “Si la placa no tiene un ingreso abierto, el sistema te avisa. Verifica que esté bien escrita y, si el camión apenas llega, registra su ingreso.” |

**Cierre:** La salida quedó registrada. En el siguiente video vas a consultar el historial y a corregir un ingreso.

### 4.3 · Historial y correcciones
**Duración:** 1:11 · **Rol:** Operario vigilancia

**OBJETIVO** · Consultar los ingresos, saber en qué área está cada camión y corregir un dato mal registrado.
**GRABA CON** · `video.vigilancia` (C2).
**REQUISITOS** · Cuatro ingresos, uno en cada estado: VID190 (en patio, con la placa mal escrita), VID102 (en báscula), VID109 (en bodega) y VID107 (salió).

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Abre `Vigilancia › Historial`. **Verás:** los ingresos con su placa, motivo, estado, ingreso y salida. | “En este video vas a consultar el historial y a corregir un ingreso. Aquí quedan todos los camiones, con su hora de ingreso y de salida.” |
| 2 | Señala los estados «En patio», «En báscula», «En bodega» y «Salió». | “El estado te dice dónde va el camión. En patio, todavía no lo ha atendido nadie. En báscula y en bodega, ya lo atendió esa área. Salió, ya no está en planta.” |
| 3 | Escribe VID190 en el filtro de «Placa». **Verás:** solo ese ingreso. | “Este camión quedó con la placa mal escrita. Búscalo con el filtro de la columna Placa.” |
| 4 | En la columna «Acciones», pulsa el lápiz («Corregir»). | “En la columna Acciones, presiona el lápiz para corregirlo.” |
| 5 | Cambia la placa a VID110 y escribe el motivo de la corrección. **Verás:** en «Cambios», el dato anterior y el nuevo. | “Escribe la placa correcta y explica por qué la corriges, con diez letras o más. Abajo ves el dato anterior y el nuevo. Así también corriges el motivo y la hora de ingreso.” |
| 6 | Pulsa «Guardar corrección» y luego «Limpiar filtros». **Verás:** el aviso «Ingreso corregido.» y la marca «Corregido». | “Presiona Guardar corrección. Al limpiar los filtros, el ingreso aparece con la placa correcta y la marca Corregido.” |
| 7 | Pulsa el ojo («Ver detalle»). **Verás:** «Última corrección», con la fecha y quién la hizo. | “El ojo abre el detalle del ingreso. Ahí queda la fecha de la última corrección y quién la hizo.” |

**Cierre:** Ya sabes consultar el historial y corregir un ingreso. Con esto terminas la serie de Vigilancia.
