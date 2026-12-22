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

## Serie 5 · Báscula

Registro, cobro, tiquete y repesaje de los camiones.

### 5.1 · La cola de camiones
**Duración:** 1:14 · **Rol:** Operario báscula

**OBJETIVO** · Encontrar un camión en la cola, saber qué le falta y empezar o continuar su registro.
**GRABA CON** · `video.bascula` (C3).
**REQUISITOS** · Cinco camiones en la cola: VID102 y VID105 sin iniciar, PVD1001 por pesar, VID101 por cobrar y VID106 por repesar.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Abre `Báscula › Proceso de pesaje`. **Verás:** los camiones que esperan, con su estado y el tiempo de espera. | “En este video vas a conocer la cola de Báscula. Aquí aparecen los camiones que registró Vigilancia y que todavía tienen algo pendiente. El último en llegar queda de primero.” |
| 2 | Señala las pestañas «Sin iniciar», «Por pesar», «Por cobrar» y «Por repesar». | “Las pestañas dicen qué falta. Sin iniciar: nadie lo ha atendido. Por pesar: falta el primer peso. Por cobrar: ya se pesó y falta el cobro. Por repesar: falta el segundo peso.” |
| 3 | Pulsa «Por cobrar». **Verás:** solo VID101, con su mercancía, su documento y sus pesos. | “Al abrir una pestaña ves solo esos camiones, con su mercancía, su documento y sus pesos.” |
| 4 | Vuelve a «Todos» y escribe «vid105» en el filtro de «Placa». | “Para encontrar un camión, escribe su placa. También puedes buscar por la mercancía o por el documento.” |
| 5 | Pulsa «Atender». **Verás:** las opciones «Entrada», «Salida» y «Solo pesaje». | “Atender abre un camión nuevo. El sistema pregunta qué vas a registrar: una entrada, una salida o solo un pesaje.” |
| 6 | Cierra el menú, borra el filtro y pulsa «Continuar» en VID101. **Verás:** el paso «Cobro». | “En los camiones que ya empezaste, el botón dice Continuar. Te lleva directo al paso que falta.” |
| 7 | Pulsa «Cola» y luego vuelve con la flecha. **Verás:** el panel «Camiones en cola». | “Mientras atiendes un camión, el botón Cola te deja pasar a otro. La flecha te devuelve a la lista.” |

**Cierre:** Ya sabes usar la cola. En el siguiente video vas a registrar un solo pesaje.

### 5.2 · Solo pesaje
**Duración:** 1:11 · **Rol:** Operario báscula

**OBJETIVO** · Pesar y cobrar un camión que no deja ni retira mercancía.
**GRABA CON** · `video.bascula` (C3).
**REQUISITOS** · VID102 en la cola, sin iniciar, y su conductor en el catálogo.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | En la fila de VID102, pulsa «Atender» y elige «Solo pesaje». | “En este video vas a registrar un solo pesaje: un camión que viene a pesarse, sin dejar ni retirar mercancía. Presiona Atender y elige Solo pesaje.” |
| 2 | En «Buscar conductor» escribe «mario» y elígelo. | “La empresa y el país ya vienen con la placa, porque este camión había estado aquí. Busca al conductor por su nombre o su documento. Si es nuevo, créalo con el botón del más.” |
| 3 | Señala «Tercero (nombre o NIT, opcional)» y «Req. 2.º pesaje», apagado. | “El tercero es opcional. El segundo pesaje viene apagado: enciéndelo solo si el camión va a volver a pesarse.” |
| 4 | Escribe 18450 en «P. Indicador» y pulsa «Guardar». **Verás:** el paso «Cobro». | “Escribe el peso que marca el indicador y presiona Guardar.” |
| 5 | Elige «Consumidor final», deja «Pago inmediato» y «Efectivo», y pulsa «Cobrar». | “Elige a quién se le cobra y cómo paga. En este caso es el consumidor final y paga en efectivo. Presiona Cobrar.” |
| 6 | Pulsa «Imprimir» y confirma en la ventana. **Verás:** el tiquete. | “El pesaje quedó registrado. Presiona Imprimir, revisa lo que va a salir y confirma. Este es el tiquete que le entregas al conductor.” |
| 7 | Pulsa «Finalizar». **Verás:** la cola sin VID102. | “Presiona Finalizar. El camión ya no está en la cola y puede salir.” |

**Cierre:** El pesaje quedó registrado y cobrado. En el siguiente video vas a registrar una entrada de importación.

### 5.3 · Entrada de importación
**Duración:** 1:19 · **Rol:** Operario báscula

**OBJETIVO** · Registrar un camión que trae mercancía de importación y tomar su primer peso.
**GRABA CON** · `video.bascula` (C3).
**REQUISITOS** · VID101 en la cola, sin iniciar, y su conductor en el catálogo.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | En la fila de VID101, pulsa «Atender» y elige «Entrada». **Verás:** el registro, en cuatro partes. | “En este video vas a registrar un camión con mercancía de importación. Presiona Atender y elige Entrada. El registro tiene cuatro partes y se llena de arriba hacia abajo.” |
| 2 | Señala «1. Vigilancia»; en «Buscar conductor» escribe «luis» y elígelo. | “La primera parte ya la llenó Vigilancia. En la segunda, revisa la empresa y el país, y busca al conductor.” |
| 3 | Con «Importación» marcada, escribe DEMO-CP-0001 en «Número de documento» y MAN-DEMO-0001 en «N.º de manifiesto». | “En la tercera, deja marcada Importación. Escribe el número de la carta porte y el del manifiesto. En una importación, los dos son obligatorios.” |
| 4 | Busca «cebolla», elige el producto y escribe 600 en «Cantidad». | “Busca el producto. El embalaje sale solo, y lo puedes cambiar. Escribe la cantidad que dice el documento. Si trae más mercancía, presiona Agregar producto.” |
| 5 | Escribe 34500 en «P. Indicador» y 28000 en «P. Manifiesto». **Verás:** la tara calculada y el peso de la mercancía. | “En la cuarta parte van los pesos. Escribe lo que marca el indicador y el peso del manifiesto. El sistema toma ese peso para la mercancía y calcula la tara.” |
| 6 | Señala «Req. 2.º pesaje», encendido. | “El segundo pesaje viene encendido, porque el camión se vuelve a pesar cuando descarga.” |
| 7 | Pulsa «Guardar». **Verás:** el aviso de que la entrada queda «Por cobrar» y el paso «Cobro». | “Presiona Guardar. El camión queda por cobrar y el sistema te lleva al cobro. Con esta entrada también se creó el depósito.” |

**Cierre:** La entrada quedó registrada. En el siguiente video vas a cobrarla.

### 5.4 · El cobro
**Duración:** 1:11 · **Rol:** Operario báscula

**OBJETIVO** · Elegir a quién se le cobra el pesaje y si paga ahora o queda pendiente.
**GRABA CON** · `video.bascula` (C3).
**REQUISITOS** · VID101 registrado con su primer peso (video 5.3), «Por cobrar».

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | En la fila de VID101, pulsa «Continuar». **Verás:** el paso «Cobro». | “En este video vas a cobrar un pesaje. El cobro se hace después del primer peso. Busca el camión que está por cobrar y presiona Continuar.” |
| 2 | Señala el resumen de «Registro» y «Editar registro». | “Arriba tienes el resumen de lo que registraste. Si algo está mal, corrígelo con Editar registro antes de cobrar.” |
| 3 | Señala las cuatro opciones de «¿A quién se le cobra?». | “Primero elige a quién se le cobra: a un tercero registrado, al conductor, a una persona que no está en el sistema o al consumidor final.” |
| 4 | Con «Tercero registrado», escribe «andina» en «Tercero» y elige el cliente. | “Este pesaje lo paga el cliente. Búscalo por su nombre o su NIT.” |
| 5 | Señala «Pago inmediato» y sus opciones «Efectivo» y «Transferencia». | “Si paga en este momento, deja Pago inmediato y elige efectivo o transferencia. La factura queda pagada de una vez.” |
| 6 | Elige «Pendiente por facturar». **Verás:** el texto que explica que el valor queda en la cuenta del destinatario. | “Si el cliente paga después, elige Pendiente por facturar. El valor queda en su cuenta y Facturación lo incluye en su próxima factura.” |
| 7 | Señala el total y pulsa «Cobrar». **Verás:** el aviso «Cobro pendiente por facturar.» y el paso «Tiquete». | “El valor lo calcula el sistema con la tarifa del cliente. Revísalo y presiona Cobrar. Listo: ya puedes imprimir el tiquete.” |

**Cierre:** El pesaje quedó cobrado. En el siguiente video vas a repesar el camión y a imprimir su tiquete.

### 5.5 · Tiquete y repesaje
**Duración:** 1:11 · **Rol:** Operario báscula

**OBJETIVO** · Tomar el segundo peso del camión, ver el peso real de la mercancía e imprimir el tiquete.
**GRABA CON** · `video.bascula` (C3).
**REQUISITOS** · VID101 cobrado y descargado en Bodega, «Por repesar».

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Pulsa «Por repesar» y, en la fila de VID101, «Continuar». | “En este video vas a repesar un camión que ya descargó y a imprimir su tiquete. Abre la pestaña Por repesar y presiona Continuar.” |
| 2 | Señala «P. Indicador (bruto)» y escribe 6700 en «P. Vehículo / Tara (repesaje)». | “Aquí está el primer peso, cuando el camión llegó cargado. Ahora escribe lo que pesa vacío.” |
| 3 | Señala «P. Mercancía (indicador − tara real)». **Verás:** el peso real y la diferencia con el manifiesto. | “El sistema resta los dos pesos y te da el peso real de la mercancía. Si es distinto del manifiesto, abajo te muestra la diferencia.” |
| 4 | Pulsa «Registrar repesaje». **Verás:** los avisos «Repesaje registrado.» y «El ciclo quedó completo.» | “Presiona Registrar repesaje. Es uno solo por camión y no tiene otro cobro.” |
| 5 | Pulsa «Imprimir». **Verás:** las casillas «Entrada», «Tara» y «Repesaje», y «Incluir recibo». | “Presiona Imprimir y marca lo que debe salir: la entrada, la tara y el repesaje. Si el conductor pide el comprobante del cobro, enciende Incluir recibo.” |
| 6 | Pulsa «Imprimir» en la ventana. **Verás:** el tiquete con sus secciones. | “Este es el tiquete, con cada peso y su hora. También puedes imprimirlo antes del repesaje. En ese caso sale con los datos que haya hasta ese momento.” |
| 7 | Pulsa «Finalizar». **Verás:** la cola sin VID101. | “Presiona Finalizar para volver a la cola. El camión ya terminó en Báscula.” |

**Cierre:** El camión quedó repesado y con su tiquete. En el siguiente video vas a registrar una exportación y una inspección.

### 5.6 · Exportación e inspección física
**Duración:** 1:13 · **Rol:** Operario báscula

**OBJETIVO** · Saber qué cambia en el registro cuando el camión trae una exportación o viene a inspección.
**GRABA CON** · `video.bascula` (C3).
**REQUISITOS** · PVD1001 y VID104 en la cola, sin iniciar, y sus conductores en el catálogo.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Atiende PVD1001 como «Entrada» y elige el conductor. | “En este video vas a ver qué cambia cuando el camión trae una exportación o viene a inspección. Los dos se registran como una entrada.” |
| 2 | Marca «Exportación». **Verás:** que «N.º de manifiesto» ya no es obligatorio. | “Para la primera, marca Exportación. El manifiesto deja de ser obligatorio. El documento y la mercancía sí se piden.” |
| 3 | Escribe el documento, la mercancía y los pesos, y pulsa «Guardar». | “Llena el documento, la mercancía y los pesos, como en una importación, y presiona Guardar.” |
| 4 | Vuelve a la cola, atiende VID104 como «Entrada» y marca «Inspección física». | “Vuelve a la cola. Este otro camión viene a inspección. También es una entrada, pero aquí marcas Inspección física.” |
| 5 | Escribe la «Descripción de la inspección». **Verás:** que el documento, el manifiesto y la mercancía no son obligatorios. | “Aquí lo obligatorio es la descripción. Escribe qué se va a inspeccionar, con diez letras o más. El documento, el manifiesto y la mercancía son opcionales.” |
| 6 | Escribe el peso y pulsa «Guardar». **Verás:** el paso «Cobro». | “Escribe el peso y guarda. De aquí en adelante se cobra, se imprime y se repesa como cualquier otra entrada.” |

**Cierre:** Ya sabes registrar una exportación y una inspección. En el siguiente video vas a sumar otro camión a un depósito.

### 5.7 · Varios camiones con el mismo documento
**Duración:** 1:09 · **Rol:** Operario báscula

**OBJETIVO** · Sumar un camión al depósito que ya abrió otro con el mismo documento.
**GRABA CON** · `video.bascula` (C3).
**REQUISITOS** · VID101 ya registrado con DEMO-CP-0001 (abrió el depósito) y VID105 en la cola, sin iniciar.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Atiende VID105 como «Entrada» y elige el conductor. | “A veces una misma carta porte llega en varios camiones. En este video vas a sumar el segundo camión al depósito que abrió el primero. Regístralo como una entrada.” |
| 2 | Escribe «demo-cp» en «Número de documento» y elige DEMO-CP-0001. | “Escribe el número del documento. Desde la tercera letra, el sistema sugiere los que ya tienen un depósito abierto. Elige el tuyo.” |
| 3 | En «Depósito», señala los datos de la tarjeta y márcala. | “Aparece el depósito, con la transportadora y las placas que ya llegaron. Revisa que sea el correcto y márcalo.” |
| 4 | Señala «Es otro documento: crear depósito nuevo». | “Si solo coincide el número, pero es otra mercancía, marca Es otro documento. El sistema crea un depósito aparte.” |
| 5 | Escribe el manifiesto, la mercancía y los pesos de este camión. | “Escribe el manifiesto, la mercancía y los pesos de este camión. Cada camión lleva los suyos.” |
| 6 | Pulsa «Guardar». **Verás:** el paso «Cobro». | “Presiona Guardar. El camión quedó en el mismo depósito, con su propio tiquete y su propio cobro.” |

**Cierre:** Los dos camiones quedaron en el mismo depósito. En el siguiente video vas a registrar dos documentos de un mismo camión.

### 5.8 · Duplicar una entrada
**Duración:** 1:08 · **Rol:** Operario báscula

**OBJETIVO** · Registrar un camión que trae mercancía de dos documentos.
**GRABA CON** · `video.bascula` (C3).
**REQUISITOS** · VID106 registrado con el primer documento (DEMO-CP-0004), «Por cobrar».

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | En la fila de VID106, pulsa «Continuar» y luego «Editar registro». | “Si un camión trae mercancía de dos documentos, se registran dos entradas. Este ya tiene guardada la primera. Ábrelo y presiona Editar registro.” |
| 2 | Pulsa «Duplicar entrada». **Verás:** el aviso de que se agregó a la cola. | “Presiona Duplicar entrada. Este botón solo funciona cuando la primera ya está guardada.” |
| 3 | Vuelve a la cola. **Verás:** otra fila de VID106 con una «D» y «Duplicada pendiente». | “En la cola aparece otra fila del mismo camión, marcada con una D. Presiona Atender.” |
| 4 | Pulsa «Atender» y señala «Descartar duplicada». **Verás:** las secciones 1 y 2 ya llenas. | “El camión y el conductor ya vienen copiados. Si la creaste por error, quítala con Descartar duplicada.” |
| 5 | Escribe el segundo documento, su mercancía y sus pesos, y pulsa «Guardar». | “Llena el segundo documento, con su mercancía y sus pesos, y presiona Guardar.” |
| 6 | Señala el aviso del cobro y pulsa «Cobrar $ 0». **Verás:** el paso «Tiquete». | “El camión se cobra una sola vez, en la primera entrada. Por eso el cobro de la copia es de cero pesos. Confírmalo para que tenga su tiquete.” |

**Cierre:** El camión quedó con sus dos documentos y un solo cobro. En el siguiente video vas a pesar una salida de mercancía.

### 5.9 · Salida de mercancía
**Duración:** 1:11 · **Rol:** Operario báscula

**OBJETIVO** · Pesar un camión que retira mercancía: vacío al llegar y cargado al salir.
**GRABA CON** · `video.bascula` (C3).
**REQUISITOS** · VID108 en la cola, sin iniciar, con una salida confirmada por Comercio Exterior y su guía.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | En la fila de VID108, pulsa «Atender» y elige «Salida». | “En este video vas a pesar un camión que viene a retirar mercancía. Se pesa vacío al llegar y cargado al salir. Presiona Atender y elige Salida.” |
| 2 | Elige el conductor y señala la tabla de «3. Salida de mercancía». | “Busca al conductor. Abajo aparece la salida que preparó Comercio Exterior para esta placa, con el depósito, la mercancía y la guía.” |
| 3 | Escribe 8200 en «P. Indicador» y pulsa «Guardar». | “Escribe el peso del camión vacío y presiona Guardar.” |
| 4 | Elige «Pendiente por facturar», pulsa «Cobrar» y luego «Finalizar». **Verás:** VID108 «Por repesar». | “Cobra el pesaje como en una entrada y presiona Finalizar. El camión sigue a Bodega para el cargue y queda por repesar.” |
| 5 | Pulsa «Continuar» y escribe 22500 en «P. Al salir (bruto, repesaje)». | “Cuando regresa cargado, presiona Continuar y escribe el nuevo peso. El sistema resta el camión vacío y te da el peso de la mercancía que sale.” |
| 6 | Pulsa «Registrar repesaje». **Verás:** el aviso «El ciclo quedó completo.» | “Presiona Registrar repesaje. Si es una importación sin guía, el sistema no deja cerrar el pesaje: Comercio Exterior debe confirmar la salida primero.” |
| 7 | Pulsa «Finalizar». **Verás:** la cola sin VID108. | “Imprime el tiquete si lo necesitas y presiona Finalizar. Vigilancia ya puede registrar la salida del camión.” |

**Cierre:** La salida quedó pesada. En el siguiente video vas a consultar los historiales y a corregir un registro.

### 5.10 · Historiales: consultar y corregir
**Duración:** 1:16 · **Rol:** Operario báscula

**OBJETIVO** · Encontrar un pesaje anterior, ver su detalle, imprimirlo de nuevo y corregirlo.
**GRABA CON** · `video.bascula` (C3).
**REQUISITOS** · VID101 con su entrada completa y VID102 con un solo pesaje cobrado.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Abre `Báscula › Entradas`. **Verás:** las pestañas «Importación», «Exportación» e «Inspección». | “Báscula tiene tres historiales: Entradas, Salidas y Solo báscula. En Entradas, las pestañas separan las importaciones, las exportaciones y las inspecciones.” |
| 2 | Abre la flecha de la fila de VID101. **Verás:** el depósito, el cobro, la mercancía y los pesos. | “Busca por placa, conductor, documento o tiquete. La flecha de la fila abre el detalle: el depósito, el cobro, la mercancía y los pesos.” |
| 3 | Pulsa «Acciones». **Verás:** «Imprimir», «Ver en pantalla completa», «Editar» y «Anular». | “En Acciones puedes imprimir otra vez el tiquete, editar el registro o anularlo.” |
| 4 | Elige «Ver en pantalla completa» y baja hasta «Correcciones». | “Para corregir un peso, abre la pantalla completa y baja hasta Correcciones.” |
| 5 | En el segundo pesaje, pulsa «Modificar pesaje», escribe 6700 y confirma. | “Presiona Modificar pesaje y escribe el peso correcto. El sistema te muestra la diferencia. Confirma el cambio: queda registrado quién lo hizo.” |
| 6 | Abre `Báscula › Solo báscula` y, en «Acciones» de VID102, elige «Editar». | “En Salidas y en Solo báscula, Editar abre esta ventana. Aquí corriges la placa, el conductor o los pesos.” |
| 7 | Elige el «Tercero» y pulsa «Guardar corrección». | “A este pesaje le faltaba el tercero. Búscalo y guarda la corrección. Si el pesaje ya terminó y cambias la placa o la fecha, el sistema te pide un motivo.” |

**Cierre:** Ya sabes consultar y corregir los pesajes. En el siguiente video vas a anular uno.

### 5.11 · Anular un pesaje
**Duración:** 1:05 · **Rol:** Operario báscula

**OBJETIVO** · Anular un pesaje y entender qué se anula con él.
**GRABA CON** · `video.bascula` (C3).
**REQUISITOS** · VID101 con su entrada completa y recibida en Bodega; su depósito, en Borrador.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Abre `Báscula › Entradas`; en «Acciones» de VID101, elige «Anular». | “En este video vas a anular un pesaje. Hazlo solo si todo el registro está mal. Si es un dato, es mejor corregirlo. En Acciones, elige Anular.” |
| 2 | Señala la lista de lo que se anula. **Verás:** el camión, el depósito, la recepción de Bodega, la mercancía y las facturas. | “Antes de anular, el sistema te muestra todo lo que se va con el pesaje: el depósito, lo que recibió Bodega y las facturas. Léelo completo, porque no se puede deshacer.” |
| 3 | Escribe el «Motivo». | “Escribe por qué lo anulas, con diez letras o más.” |
| 4 | Pulsa «Anular pesaje». **Verás:** «Pesaje anulado», con el resultado. | “Presiona Anular pesaje. Esta ventana te confirma lo que se anuló. Si una factura ya se había registrado en SIIGO, queda para que Facturación la revise.” |
| 5 | Pulsa «Cerrar». **Verás:** la fila en rojo, con el estado «Anulado» y sin «Acciones». | “El pesaje sigue en el historial, en rojo, pero ya no se puede cambiar.” |
| 6 | Abre la flecha de la fila. **Verás:** quién lo anuló, cuándo y por qué. | “En el detalle queda quién lo anuló y el motivo. Si la mercancía ya salió, el sistema no deja anular y te dice qué hay que resolver primero.” |

**Cierre:** El pesaje quedó anulado. En el siguiente video vas a sacar el reporte de Báscula.

### 5.12 · Reporte de báscula
**Duración:** 1:04 · **Rol:** Operario báscula

**OBJETIVO** · Consultar los pesajes de un período y sacar el reporte en PDF o en Excel.
**GRABA CON** · `video.bascula` (C3).
**REQUISITOS** · Cinco pesajes de hoy: dos entradas de importación, una salida, un solo pesaje y una entrada anulada.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Abre `Reportes › Reporte de báscula`. **Verás:** los pesajes de hoy. | “El reporte de Báscula resume los pesajes de un día o de varios. Está en el menú Reportes. Al abrirlo, muestra los de hoy.” |
| 2 | Señala «Desde», «Hasta» y los filtros; elige «Importación» en «Modalidad» y pulsa «Consultar». | “Elige las fechas. Puedes consultar hasta treinta y un días. También puedes filtrar por modalidad, cliente, placa o documento. Después presiona Consultar.” |
| 3 | Pulsa «Limpiar» y señala las tarjetas de totales. | “Limpiar quita los filtros. Arriba tienes los totales: cuántas operaciones hubo, el peso neto y el valor de los cobros.” |
| 4 | Señala «Detalle de Operaciones» y la fila «Anulado». | “En el detalle hay una fila por cada pesaje. Los anulados salen en rojo: cuentan como operación, pero no suman ni peso ni valor.” |
| 5 | Pulsa «Descargar PDF». **Verás:** el reporte en una hoja. | “Con Descargar PDF tienes el reporte listo para imprimir o enviar.” |
| 6 | Pulsa «Exportar Excel». | “Y con Exportar Excel, los mismos datos en una hoja de cálculo. Los dos respetan los filtros que tengas puestos.” |

**Cierre:** Ya sabes sacar el reporte. Con esto terminas la serie de Báscula.
