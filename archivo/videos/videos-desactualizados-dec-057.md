# Videos publicados que `DEC-057` y `DEC-058` dejan desactualizados

> **Archivado el 2026-12-23.** Los videos y los manuales de esta lista se rehicieron en el sprint 12: `planes/sprint-12/videos-y-manual/plan-cerrado-s12-videos-y-manual-2026-12-22.md`.

> **Fecha:** 26 de octubre de 2026. **Origen:** `planes/sprints-anteriores/plan-cerrado-dec-057-hallazgos-operarios-2026-10-26.md`, §7.
> **Código de referencia:** Backend `develop` `a8d06dd` · Frontend `develop` `18f79f1`. El §5 (`DEC-058`, agregado el 2026-10-26 por `planes/sprints-anteriores/plan-cerrado-correccion-dec-057-2026-10-26.md` §6) se revisó contra Backend `911399c` · Frontend `e1e871a`.
> **Publicación revisada:** `video-tutoriales-trabajo/salida/publicacion/` (subtítulos `.vtt` de las series 3, 5 y 7). Solo lectura: no se editan los `.vtt` ni los videos publicados.
> **Regrabar en una tarea aparte**, como los de `videos-desactualizados-dec-029.md`. A diferencia de `DEC-029`, este plan **no** ajustó los guiones (`videos/guiones/guiones-video-tutoriales.md`) ni los scripts de grabación (`Frontend/wms/tools/video-tutoriales/`): la tarea de regrabación los actualiza primero.

## 1. Qué cambió en pantalla

| Antes | Ahora | Decisión |
| --- | --- | --- |
| Al salir del número del documento, un aviso «Se asociará al depósito …» y el camión entraba solo al depósito abierto | Selector: una tarjeta por depósito abierto (cliente, importador o exportador, agencia, transportadora, fecha del documento, placas y camiones) y «Es otro documento: crear depósito nuevo». «Guardar» espera la elección. Los cerrados y migrados se ven en gris, con candado, sin poder elegirlos | D1–D4 |
| «N.º de manifiesto (opcional)» y «Peso según manifiesto (kg) (opcional)» | «N.º de manifiesto» y «Peso según manifiesto (kg)», obligatorios en el ingreso a depósito | D7 |
| Primer pesaje: «Peso capturado (kg)» | Primer pesaje Bruto de un ingreso a depósito: «P. indicador (kg)» y el bloque P. indicador · P. manifiesto · T. vehículo · P. mercancía | D13 |
| Detalle del ciclo e historial con el neto solo por diferencia de pesajes | Los cuatro pesos, el neto «según manifiesto» con un solo pesaje y la columna «Manifiesto (kg)» en el historial | D12, D13 |
| Tiquete sin P. MANIFIESTO ni T. VEHÍCULO | «P. MANIFIESTO», «T. VEHÍCULO» (sin segundo pesaje) y «Kilogramos (según manifiesto)»; con convenio en $0, «SIN COBRO POR CONVENIO» | D12, D16 |
| Cobro con total y modo de pago siempre | Con convenio de báscula en $0: «Sin cobro por convenio.» sin total ni modo de pago | D16 |
| Requisitos para confirmar una importación sin el manifiesto DIAN | «número del manifiesto DIAN» en la lista «Para confirmar el depósito … falta:» | D8 |
| Tarjeta con «Transportadora», «Carta Porte: … » con la fecha de ingreso y la tabla Ampara · Saldo · Unidad · Embalaje · Mercancía | Sin transportadora; «{tipo}: {número} ({fecha del documento})»; Ampara · Saldo · Mercancía con el embalaje en el texto | D17, D18 |
| Una sola tarjeta por depósito | Además, «Tarjeta del camión» en la tabla de camiones del detalle del depósito, y la columna «Tarjeta» en el historial de impresiones | D19, D20 |
| Detalle de la factura sin acción sobre el destinatario | «Cambiar destinatario» en Borrador, con los terceros de los depósitos de la factura | D23 |

## 2. Subtítulos con narración desactualizada

Rutas relativas a `video-tutoriales-trabajo/salida/publicacion/subtitulos/`.

| Archivo | Línea | Dice | Debe decir |
| --- | ---: | --- | --- |
| `serie-5/5-03-ingreso-con-deposito.vtt` | 17–21 | «El manifiesto de cada camión lo exige Comercio Exterior para confirmar; si lo tienes a la mano, digítalo aquí.» | El número y el peso del manifiesto del camión son obligatorios para guardar el ingreso |
| `serie-5/5-07-mismo-documento-varios-camiones.vtt` | 9 | «Una carta porte puede llegar en varios camiones, y todos van al mismo depósito.» | Si la carta porte ya tiene depósitos, el operario elige el depósito del camión o crea uno nuevo |
| `serie-5/5-07-mismo-documento-varios-camiones.vtt` | 29–33 | «Cuando Comercio Exterior cierra el ingreso de camiones del documento, báscula ya no puede asociar más camiones y ve quién lo cerró y cuándo.» | El depósito cerrado se ve en gris, con quién lo cerró y cuándo; no se elige, y el camión nuevo abre otro depósito |

Los demás subtítulos de las series 3, 5 y 7 no contradicen `DEC-057` (grep del 2026-10-26 de «manifiesto», «asocia», «transportadora», «tara», «neto», «etiqueta», «destinatario» y «cero»). Algunos videos quedan incompletos, sin estar errados; van en el §3.

## 3. Videos con imagen desactualizada o incompleta

Rutas relativas a `video-tutoriales-trabajo/salida/publicacion/videos/`.

| Video | Qué se ve viejo o falta |
| --- | --- |
| `serie-5/5-03-ingreso-con-deposito.mp4` | Manifiesto «(opcional)»; aviso del documento sin el selector |
| `serie-5/5-05-pesos-y-tiquete.mp4` | Primer pesaje sin los cuatro pesos; tiquete sin P. MANIFIESTO |
| `serie-5/5-06-unidades-de-carga-e-inspeccion.mp4` | Inspección de un solo pesaje sin la tara ni la mercancía según manifiesto |
| `serie-5/5-07-mismo-documento-varios-camiones.mp4` | Asociación automática al depósito y bloqueo por ingreso cerrado (§2) |
| `serie-5/5-04-el-cobro.mp4` | Falta el cobro en $0 por convenio (escena nueva) |
| `serie-5/5-08-multideposito.mp4` | Falta que el depósito adicional no acepta un documento con un depósito abierto (cambio menor) |
| `serie-5/5-11-historial-de-bascula.mp4` | Sin la columna «Manifiesto (kg)» ni el neto «según manifiesto» |
| `serie-7/7-03-confirmar-el-deposito.mp4` | La lista de requisitos de una importación no incluye el manifiesto DIAN |
| `serie-7/7-04-etiqueta-y-documentos.mp4` | Tarjeta con transportadora, fecha de ingreso junto a la carta porte y columnas Unidad y Embalaje; falta la tarjeta del camión |
| `serie-3/3-04-facturas-de-bascula-montacargas-y-guia.mp4` | Falta el cambio de destinatario de una factura en Borrador (escena nueva, o un video aparte) |

## 4. Para la tarea de regrabación

- Ajustar primero los guiones y los scripts de grabación (§1); este plan no los tocó.
- Regrabar los 10 videos del §3, que incluyen los 2 del §2, y republicar sus `.vtt`.
- `pronunciacion.json`: revisar «P. indicador», «T. vehículo» y «P. mercancía» (se leen «peso indicador», «tara del vehículo» y «peso de la mercancía»).
- Grabar con la pantalla de `DEC-058` (§5): los videos de Báscula y el 7-01 se regraban con la cola en tabla, el panel de proceso y el tablero de columnas con buscador. Conviene regrabarlos una sola vez, con los cambios de `DEC-057` y `DEC-058` juntos.

## 5. Cambios de aspecto de `DEC-058`

`DEC-058` no cambia reglas de negocio, pero cambia el aspecto de Báscula, del tablero de depósitos de Comercio Exterior y de las páginas del menú. Los scripts de grabación (`Frontend/wms/tools/video-tutoriales/`) que buscan la ficha de báscula a la derecha, el buscador general o el paginador del tablero, o el título y el «Nuevo» de `AppTable`, se ajustan antes de regrabar.

### 5.1 Qué cambió en pantalla

| Antes | Ahora | Decisión |
| --- | --- | --- |
| Báscula en dos columnas: la cola de tarjetas a la izquierda y la ficha a la derecha | La cola es una tabla a todo el ancho (Placa, Estado, Motivo, Cliente, Conductor, Modalidad, Documento, Primer peso y Espera) y el camión se abre en un panel grande sobre la cola, con el fondo oscurecido. «Volver a la cola», «Atrás» del navegador o Alt+N lo cierran y conservan lo digitado; Esc no lo cierra. Los chips «Otros camiones en proceso» cambian de camión sin volver a la cola | B1, B2, B4–B8 |
| «Guardar» en un pie pegajoso al final de la ficha | «Guardar» en el encabezado del panel, junto a «Soltar camión» y «Volver a la cola» | B5 (ajuste pedido por el usuario) |
| «Recuperar operaciones» como enlace junto a la cola | Botón con su contador en el encabezado de la página | B1 |
| Tablero de depósitos con buscador general de número, selector de estado y un paginador por columna | Arriba solo el tipo y las fechas. Cada columna tiene su buscador («Documento, depósito, tercero o producto»), su scroll propio y carga más depósitos al bajar | K3, K4 |
| Cada página con su propio título; en las listas de `AppTable`, un título pequeño y un «Nuevo» gris | Todas las páginas del menú con la misma tarjeta de encabezado (título, subtítulo y acciones a la derecha, con el «Nuevo …» primario), la tarjeta de filtros y la tabla con el mismo estilo y paginador | U1–U5 |
| «Registrar Pago», «Recepción Directa», «Crear Ubicación» | «Nuevo pago», «Nueva Recepción Directa», «Nueva ubicación» | U1 |
| Botones con texto en las filas de Bodega: «Completar recepción», «Finalizar» (montacargas), «Ubicaciones» y «Registrar novedad» (inventario) | Botones de ícono, con ese texto como ayuda al pasar el mouse | U4 |
| «Acciones» con texto en cada fila de Facturas | Botón de ícono (rayo), con «Acciones» como ayuda al pasar el mouse | U4 (validación R9) |
| «Registrar prórroga» con texto en cada fila de Abandono | Botón de ícono (calendario con +), con «Registrar prórroga» como ayuda al pasar el mouse | U4 (validación R9) |
| «Generar Guía» con texto en cada fila de Pendientes de guía | Botón de ícono (documento), con «Generar Guía» como ayuda al pasar el mouse. El texto de la página dice «Use el botón «Generar Guía» (ícono de documento) de cada orden…» | U4 (validación R9) |
| «Generar Guía» en el encabezado de Pendientes de guía | «Nueva Guía», como en el historial de guías | U1 (validación R9) |

### 5.2 Subtítulos con narración desactualizada

Rutas relativas a `video-tutoriales-trabajo/salida/publicacion/subtitulos/`.

| Archivo | Línea | Dice | Debe decir |
| --- | ---: | --- | --- |
| `serie-5/5-01-la-pantalla-de-bascula.vtt` | 13 | «A la izquierda está la cola: los camiones que Vigilancia dejó entrar.» | La cola ocupa toda la pantalla, como una tabla con los camiones que Vigilancia dejó entrar |
| `serie-5/5-01-la-pantalla-de-bascula.vtt` | 29 | «A la derecha se abre la ficha.» | Al elegir un camión, su proceso se abre en un panel sobre la cola; «Volver a la cola» lo cierra sin perder lo digitado |
| `serie-5/5-10-retomar-y-descartar.vtt` | 13 | «Retomar abre la ficha justo donde quedó.» | Retomar abre el panel del camión justo donde quedó (cambio menor) |
| `serie-7/7-01-tablero-y-kanban.vtt` | 17 | «si hay más de diez, la columna pagina sola.» | La columna se desplaza por dentro y carga más depósitos al bajar |
| `serie-7/7-01-tablero-y-kanban.vtt` | 29 | «El buscador encuentra por número de depósito…» | Cada columna tiene su buscador: documento, depósito, tercero o producto. Arriba quedan el tipo y las fechas |
| `serie-6/6-08-novedades-de-mercancia.vtt` | 9 | «También se registra desde el inventario con Registrar novedad.» | Sigue siendo cierto, pero ahora es un botón de ícono con esa ayuda (cambio menor) |

Grep del 2026-10-26 sobre todas las series de «izquierda», «derecha», «ficha», «cola», «kanban», «columna», «buscador», «nuevo», «Registrar Pago», «Crear Ubicación», «Recepción Directa», «Completar recepción» y «Finalizar». Los demás subtítulos no contradicen `DEC-058`. Un segundo grep, del 2026-10-26 (validación R9), de «Acciones», «prórroga», «Generar guía», «Nueva guía», «Pendientes de guía», «Recuperar operaciones», «Nueva orden» y «Crear primera orden» no encuentra subtítulos que nombren esos botones: `7-08` habla de la prórroga y `7-13` de las pendientes sin nombrar el botón, así que no cambian.

### 5.3 Videos con imagen desactualizada

Rutas relativas a `video-tutoriales-trabajo/salida/publicacion/videos/`.

| Video | Qué se ve viejo |
| --- | --- |
| `serie-5/5-01` a `serie-5/5-10` | Báscula en dos columnas (cola a la izquierda, ficha a la derecha), en lugar de la cola en tabla y el panel de proceso. Los de `DEC-057` (§3) ya estaban en la lista |
| `serie-5/5-11-historial-de-bascula.mp4`, `serie-5/5-12-reporte-de-facturacion-diaria.mp4` | Encabezado, filtros y tabla con el aspecto anterior; el historial tenía una tarjeta dentro de otra |
| `serie-7/7-01-tablero-y-kanban.mp4` | Buscador general, selector de estado y paginador por columna (§5.2) |
| Los de la serie 7 que muestran listas: `7-07` (levantes), `7-08` (abandono), `7-09` (listas de empaque), `7-10` a `7-13` (órdenes de cargue y guías) y `7-15` (reportes) | Encabezado, filtros y tablas con el aspecto anterior; el flujo narrado sigue valiendo |
| Serie 1 (listas de Administración, en especial `1-10-ubicaciones.mp4` con «Crear Ubicación»), serie 3 (facturas, pagos con «Registrar Pago», configuración, reportes), serie 4 (historial de Vigilancia), serie 6 (recepción con «Recepción Directa», montacargas, inventario y novedades con botones de texto) y la serie 0 (notificaciones y trazabilidad) | Solo el aspecto: encabezado común, «Nuevo …» primario, tarjeta de filtros, tablas y los textos de botón del §5.1. El flujo narrado sigue valiendo |
