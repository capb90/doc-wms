# Consolidación de hallazgos — visita del 2026-12-18 (fase 1)

**Estado: aprobada por el usuario el 2026-12-19** («Solo tengo estos dos comentarios. y apruebo»), con los dos comentarios registrados como `C-207` y `C-208`.

Corte: 2026-12-19. Fase 1 del sprint 12 (`planes/sprint-12/plan-maestro-sprint-12-2026-12-19.md` §3.1). Versión del sistema en la visita: `v1.0.0-rc.9` en staging · Backend `develop` `7fbcd710` · Frontend `develop` `96583f6`.

> **Alcance.** Documento solo documental. Organiza, depura y clasifica lo que se recogió en la visita, y conserva de dónde salió cada cosa. No lee código para juzgar un hallazgo, no decide comportamientos, no prioriza ni estima. Todo lo que el documento pide es una **solicitud**: ninguna pasa a la fase 2 como comportamiento aprobado, y las soluciones que el texto sugiere se registran como **propuestas no aprobadas** (`PR-2xx`).

## 1. Contexto y alcance

**Visita.** El 2026-12-18 el usuario visitó al cliente para terminar la capacitación con los operarios y recorrer con cada uno sus flujos en el sistema. Lo encontrado quedó en `Hallazgos.docx`, escrito por el usuario, con 49 puntos en ocho secciones y una indicación de entrega: Auditoría y Administración van al final y lo anterior se puede desplegar sin ellas (P-48).

**Qué hace este documento.**

1. Transcribe el documento sin cambiarle el sentido (anexo A, párrafos `P-01` a `P-50`).
2. Separa los párrafos que traen varios pedidos: los 49 puntos dan **57 hallazgos atómicos** (`H-201` a `H-257`).
3. Clasifica cada hallazgo por módulo, pantalla, tipo y origen.
4. Lo vincula con las decisiones vigentes (`DEC-xxx`), con el levantamiento de noviembre (`H-0xx`, `PR-xx`, `AF-xx`) y con el plan del sprint 11 donde se construyó lo que toca, y **marca los choques** con decisiones vigentes para que la fase 2 se los muestre al usuario.
5. Agrupa los temas que cruzan módulos (`AG-2xx`), registra las referencias visuales (`RV-2xx`) y las aclaraciones del usuario (`C-201` a `C-208`).

**Tipos de hallazgo.**

| Tipo | Qué es |
| --- | --- |
| Defecto observado | El sistema hizo algo incorrecto en la visita o en una prueba |
| Ajuste | Cambio puntual de un campo, rótulo, botón, columna, menú o regla en algo que ya existe |
| Nueva funcionalidad | Capacidad que hoy no existe |
| Rediseño | Pantalla o modal que se replantea; el documento pide el diseño antes del código |
| Análisis solicitado | El documento pide analizar un caso antes de decidir |
| Comentario de contexto | Información de la operación; no pide un cambio |

**Origen** (criterio del usuario en `C-201`): los ajustes de pantalla salen de los **operarios**; las pruebas de anulación, los análisis pedidos y los rediseños son del **usuario**; la auditoría y la vista del dueño son del **usuario**, a partir de comentarios de la administración. Cuando un hallazgo de los operarios trae una pregunta o un análisis agregado por el usuario, su origen es «Operarios + usuario».

**Estados documentales.** *Consolidado* (claro y sin dudas de interpretación); *Consolidado con aclaración* (lo precisó una respuesta `C-2xx`); *Comentario* (no pide cambio). La marca **⚠ Choca** señala que el pedido contradice una decisión vigente o una regla de un plan cerrado; no es un estado: la fase 2 le muestra el choque al usuario y él decide.

**Datos reales.** Este documento no copia nombres de personas, placas, empresas ni números de documentos aduaneros (`DEC-007`).

## 2. Fuentes

| Código | Fuente | Ubicación | Qué aporta |
| --- | --- | --- | --- |
| F1 | Documento de hallazgos del usuario | `levantamiento-2026-12/Hallazgos.docx` (sha256 `de4ea61f33e2ccbf360edcec91de0c6962ac171ca346742188a086eee2f072da`, modificado el 2026-12-19 a las 09:55, hora de Colombia) | Los 49 puntos y la indicación de entrega (anexo A) |
| F2 | Informe diario de mercancías ingresadas del legacy, del 2026-12-18 | `documentos/Levantamiento 2026-12/INFORME INGRESO.pdf`, **fuera del repo** | Formato que cita P-45 (`RV-204`) |
| F3 | Inventario manual del operario | `documentos/inventario_manual.xlsx`, **fuera del repo** | Control de levantes que el operario lleva a mano (`RV-205`) |
| F4 | Lienzo de Claude Design «Modales de bodega simplificados» | <https://claude.ai/artifact/C4ASXj7VRAeNeLZBRWc1DU> (versión `1797686594-a5f0`) | Rediseño de Recepción física y Ejecutar salida, y tres opciones de inventario en una vista (`RV-201` a `RV-203`) |
| F5 | Aclaraciones del usuario a esta consolidación y comentarios al aprobarla (2026-12-19) | §2.1 | `C-201` a `C-208` |
| Ref. | Decisiones, levantamiento de noviembre y planes del sprint 11 | `contexto/decisiones.md`, `levantamiento-2026-11/`, `planes/sprint-11/` | Solo para los vínculos; las citas se verificaron en `decisiones.md` |

Las rutas de F2 y F3 son relativas a `/Volumes/Dock/Projects/bodegas_asociadas/`.

### 2.1. Aclaraciones del usuario (F5)

| ID | Pendiente | Pregunta | Respuesta del usuario | Afecta |
| --- | --- | --- | --- | --- |
| C-201 | PA-201 | ¿De quién sale cada punto del documento? | «Mixto por tipo»: los ajustes de pantalla son de los operarios; las pruebas de anulación, los análisis pedidos y los rediseños son del usuario. «Lo de auditoría y la vista del dueño son míos, la idea salió de algunos comentarios de la administración. Para estos dos puntos también incluye (/design)» | Columna «Origen» de todos; H-256 y H-257 pasan a rediseño con diseño previo |
| C-202 | PA-202 | P-16, «el responsable es el usuario último que edita el depósito»: ¿defecto o regla deseada? | «Es la regla deseada»: el responsable del PDF del depósito debe ser el último usuario que lo editó; hoy sale otro | H-217 |
| C-203 | PA-203 | P-22, guías consolidadas: ¿cuál es el caso? | «Un cobro por depósito»: una guía con varios depósitos debe generar un cobro por cada depósito; hoy la v2 la cobra una sola vez | H-224 |
| C-204 | PA-204 | P-44, «reports/policies en el menú cambiarlo a Facturación»: ¿qué cambia? | «Es mover el ítem del menú que está en el grupo de Aduana pasarlo al de Facturación, es un cambio en el menú» | H-252 |
| C-205 | PA-205 | P-45, «quitar los pesos» del Diario de ingresos: ¿cuáles? | «Quitar todos»: el diario de ingresos no lleva ninguna columna de peso | H-253 |
| C-206 | PA-206 | P-33, «se divide kg/1000 y se aproxima al mayor si está por encima .5»: ¿cómo se redondea? | «Entera; ,5 sube»: 32,2 t → 32 t; 32,5 t → 33 t; 32,6 t → 33 t | H-241 |
| C-207 | — (comentario al aprobar) | H-224 | «Debe soportar los dos casos, el actual y ampliar al que se describe H-224»: se conserva el cobro de hoy (una vez por guía) y se agrega el de un cobro por cada depósito de la guía consolidada | H-224 |
| C-208 | — (comentario al aprobar) | H-256 | «Adicional la tabla de auditoría genera demasiados registros que no se van a leer. También analizar si hay alguna posibilidad de encriptar la info o utilizar una base de datos alterna para que la DIAN no tenga acceso a estos datos, solo se quiere que administración o un superusuario los vea» | H-256 |

## 3. Resumen

| Concepto | Cantidad |
| --- | ---: |
| Párrafos del documento (`P-xx`) | 50 (49 puntos y la indicación de entrega P-48) |
| **Hallazgos atómicos (`H-2xx`)** | **57** |
| · Transversal (notificaciones) | 1 |
| · Báscula | 8 |
| · Bodega | 7 |
| · Comercio Exterior | 22 |
| · Facturación | 12 |
| · Reportes | 4 |
| · Configuración | 1 |
| · Auditoría y Administración (último lote, P-48) | 2 |
| Por tipo: defecto observado / ajuste / nueva funcionalidad / rediseño / análisis solicitado / comentario | 6 / 34 / 7 / 5 / 4 / 1 |
| Por origen: operarios / operarios + usuario / usuario | 42 / 6 / 9 |
| Hallazgos que **chocan** con una decisión vigente | 11 (H-202, H-208, H-218, H-224, H-225, H-226, H-232, H-233, H-239, H-253, H-257) |
| Posibles choques, según cómo se resuelvan | 4 (H-235, H-246, H-249 y el rol del dueño en H-257) |
| Choques con reglas de planes cerrados (no `DEC`) | 4 (H-210, H-227, H-237 y la regla de tres acciones de H-208 y H-249) |
| Propuestas no aprobadas (`PR-2xx`) | 5 |
| Referencias visuales (`RV-2xx`) | 5 |
| Agrupaciones (`AG-2xx`) | 12 |
| Aclaraciones (`C-2xx`) | 8 (seis respuestas a pendientes y dos comentarios al aprobar); pendientes de aclaración abiertos: 0 |

**Párrafos que se separaron:** P-05 (H-205 y H-206), P-19 (H-220 y H-221), P-27 (H-229 a H-232), P-28 (H-233 y H-234) y P-29 (H-235 a H-237).

## 4. Hallazgos por módulo

Formato: módulo y pantalla; tipo, origen y estado; qué se dijo (cita de F1 con su `P-xx`); lectura neutra; vínculos; propuesta del texto si la hay. Los vínculos usan estas claves de plan (rutas relativas a la raíz del hub):

| Clave | Plan del sprint 11 |
| --- | --- |
| P-F03 / P-F03UI / P-F03QA | `planes/sprint-11/f03-bascula/plan-cerrado-f2-f03-bascula-2026-11-24.md`, `…-f03-ajustes-ui-2026-11-24.md`, `…-f03-ajustes-qa-2026-11-24.md` |
| P-F04 / P-F04UI | `planes/sprint-11/f04-bodega/plan-cerrado-f2-f04-bodega-2026-11-25.md`, `…-f04-ajustes-ui-2026-11-25.md` |
| P-F05 / P-F05QA | `planes/sprint-11/f05-comercio-exterior/plan-cerrado-f2-f05-comercio-exterior-2026-11-25.md`, `…-f05-ajustes-qa-2026-11-26.md` |
| P-F06 | `planes/sprint-11/f06-salidas/plan-cerrado-f2-f06-salidas-2026-11-26.md` |
| P-F07 | `planes/sprint-11/f07-tarifas-acuerdos/plan-cerrado-f2-f07-tarifas-acuerdos-2026-11-26.md` |
| P-F08R2 | `planes/sprint-11/f08-operacion-facturas/plan-cerrado-f2-f08-ajustes-ronda-2-2026-12-01.md` |
| P-F09 | `planes/sprint-11/f09-notificaciones/plan-cerrado-f2-f09-notificaciones-2026-11-28.md` |
| P-PDFCL | `planes/sprint-11/plan-cerrado-f2-formatos-pdf-cliente-2026-11-27.md` |
| P-PREQA | `planes/sprint-11/plan-cerrado-f2-ajustes-pre-qa-2026-12-01.md` |
| P-BR | `planes/sprint-11/plan-cerrado-barrido-reportes-2026-12-08.md` |
| P-BCT | `planes/sprint-11/plan-cerrado-ajustes-bascula-ce-trazabilidad-2026-12-15.md` |
| P-AOB | `planes/sprint-11/plan-cerrado-ajustes-operario-bascula-2026-12-16.md` |
| P-CP | `planes/sprint-11/plan-cerrado-cobro-propio-operaciones-2026-12-16.md` |
| P-ACC | `planes/sprint-11/plan-cerrado-ajustes-comentarios-cliente-2026-12-17.md` |

### 4.1. Transversal: notificaciones

#### H-201 — Las alertas de Bodega llegan por correo una y otra vez

- **Pantalla:** correos de notificación (Bodega y otros tipos).
- **Tipo:** Defecto observado · **Origen:** Operarios · **Estado:** Consolidado.
- **Qué se dijo (P-01):** «Los correos de alerta de bodega solo enviar 1 correo diario o una sola vez, ahora se está enviando de forma repetitiva, esto aplica para otros tipo de notificaciones.»
- **Lectura:** los correos de alerta de Bodega se repiten; el operario pide recibir cada alerta una sola vez o como mucho una vez al día, y extiende el pedido a los demás tipos de notificación.
- **Vínculos:** `DEC-070` (destinatarios de los correos por rol); noviembre AF-133, AF-57, PR-26, PR-14; P-F09; P-F04 D35–D36 (proceso de alertas de atraso, un aviso por nivel); `planes/sprint-11/plan-cerrado-correos-notificacion-por-rol-2026-11-05.md`. Agrupación AG-210.
- **Propuesta del texto:** PR-203.

### 4.2. Báscula

#### H-202 — Manifiesto opcional en exportación e inspección física

- **Pantalla:** registro de entrada de Báscula, modalidades exportación e inspección física.
- **Tipo:** Ajuste · **Origen:** Operarios · **Estado:** Consolidado · **⚠ Choca** con `DEC-080` (AF-12).
- **Qué se dijo (P-02):** «Para la modalidad de exportación e Inspección Fisica, el "No de Manifiesto" y el "P.Manifiesto" dejarlos siempre opcionales para cualquier tipo de documento, actualmente es obligatorio con "Carta Porte".»
- **Lectura:** en exportación e inspección física, el número y el peso del manifiesto deben ser opcionales aunque el documento sea carta porte.
- **Vínculos:** `DEC-080`, que acoge AF-12 («Ambos solo con carta porte»: número y peso del manifiesto se piden solo con carta porte; `levantamiento-2026-11/fase_2-analisis-funcional-2026-11-19.md`, fila AF-12); noviembre H-015, AF-17, AF-39; P-F03QA D6; P-F03 D16. Agrupación AG-207.

#### H-203 — La cola muestra el camión original al elegir el duplicado en atención

- **Pantalla:** «Camiones en cola» (drawer de la cola en Báscula).
- **Tipo:** Defecto observado · **Origen:** Operarios · **Estado:** Consolidado.
- **Qué se dijo (P-03):** «En el popup de Camiones en cola, cuando selecciono un camión duplicado en el estado en atención aparece el camión original no el duplicado seleccionado.»
- **Lectura:** al abrir desde la cola un registro duplicado que está «En atención», el sistema abre el registro original en lugar del duplicado.
- **Vínculos:** `DEC-119` (D1: la cola muestra las duplicadas pendientes junto a su camión); `DEC-083`; noviembre AF-44, AF-48, AF-50; P-F03QA D7–D11; `planes/sprint-11/f03-bascula/plan-cerrado-f2-f03-tipo-operacion-2026-11-27.md`. Agrupación AG-208.

#### H-204 — Marca «D» junto a la placa en el encabezado de una entrada duplicada

- **Pantalla:** encabezado del registro de una entrada duplicada.
- **Tipo:** Ajuste · **Origen:** Operarios · **Estado:** Consolidado.
- **Qué se dijo (P-04):** «Para una entrada duplicada poner en el encabezado en la a lado de la placa la "D" para diferenciarlo.»
- **Lectura:** el encabezado del registro de una entrada duplicada debe mostrar la «D» al lado de la placa. La «D» ya existe en la cola y en los historiales (P-F03UI D7); falta en el encabezado.
- **Vínculos:** noviembre AF-49, AF-44, H-021; P-F03UI D7; P-F03QA D11. Agrupación AG-208.

#### H-205 — La factura de una entrada anulada sigue en Pendientes y el camión se cobra otra vez

- **Pantalla:** Báscula (anular entrada) → Facturación › Pendientes.
- **Tipo:** Defecto observado · **Origen:** Usuario (prueba en la visita) · **Estado:** Consolidado.
- **Qué se dijo (P-05):** «En una prueba realizada, se anuló una entrada, pero la facturo seguía en pendiente sin ninguna notificación a facturación, al ingresar nuevamente el mismo camión en una nueva entrada se volvió a cobrar y facturar nuevamente. Si una entrada se anula la factura debería también anularse.»
- **Lectura:** tras anular una entrada, su factura quedó en Pendientes sin aviso a Facturación; el camión se registró de nuevo y se cobró y facturó otra vez, con lo que quedaron dos cobros del mismo ingreso.
- **Vínculos:** `DEC-121` (D11: anular un pesaje lista las facturas por revisar y avisa a Facturación); `DEC-083`; `DEC-102`; noviembre AF-23, AF-48, H-010; P-BCT §1.4; P-CP D11; P-F09 (tipo 20, «Revise la factura…»). Agrupación AG-201.
- **Propuesta del texto:** PR-201.

#### H-206 — Analizar qué pasa al anular en Báscula y qué restricciones poner

- **Pantalla:** anulación de entradas, salidas y registros de solo báscula.
- **Tipo:** Análisis solicitado · **Origen:** Usuario · **Estado:** Consolidado.
- **Qué se dijo (P-05):** «Cuando anulo un registro (Entrada, Salida, Solo Bascula) que sucede con los registros asociados que corresponda (Deposito, salidas, Guías, Facturas). […] Analizar las posibles restricciones de la anulación en bascula para evitar datos incongruentes.»
- **Lectura:** el usuario pide analizar, para cada tipo de registro de Báscula, qué pasa con el depósito, las salidas, las guías y las facturas al anularlo, y qué restricciones evitarían datos incongruentes.
- **Vínculos:** `DEC-121` (D11–D12); `DEC-083`; `DEC-124` (D7, anular sigue pidiendo motivo); noviembre AF-23, AF-26, H-010; P-BCT §1.4. Agrupación AG-201.

#### H-207 — Sin menú de acciones en los registros anulados

- **Pantalla:** historiales de Báscula (entradas, salidas, solo báscula).
- **Tipo:** Ajuste · **Origen:** Operarios · **Estado:** Consolidado.
- **Qué se dijo (P-06):** «Los registros anulados, sin importar si tiene o no tiquete, no mostrar el menú de acciones.»
- **Lectura:** una fila anulada, tenga o no tiquete, no muestra el menú de acciones.
- **Vínculos:** `DEC-119` (D19: la anulada abre con su motivo en rojo y las acciones van en el menú ⋮); noviembre AF-23, H-010; P-AOB D19–D20; P-F03UI D6. Agrupaciones AG-201 y AG-203.

#### H-208 — Columna de acciones con botones visibles en los historiales de Báscula

- **Pantalla:** historiales de entradas, salidas y solo báscula.
- **Tipo:** Ajuste · **Origen:** Operarios · **Estado:** Consolidado · **⚠ Choca** con `DEC-119` (D19) y con la regla de P-F03UI D6.
- **Qué se dijo (P-07):** «Rediseña la columna de acciones de las entradas, salidas y solo bascula, dejar 3 botones visibles, dos los más importantes (Imprimir, Repesar/Cerrar repesaje, etc…). El resto se muestran en el popup como menú.»
- **Lectura:** la columna muestra tres botones: las dos acciones más usadas del estado de la fila (por ejemplo, Imprimir y Repesar o Cerrar repesaje) y el menú con las demás.
- **Vínculos:** `DEC-119` D19 («Las acciones van solo en el menú ⋮ de la fila»); P-F03UI D6 («Más de tres acciones posibles: todas van a un menú»); noviembre AF-40, AF-53, AF-11, AF-129; P-AOB D19–D20. Agrupación AG-203.

#### H-209 — Columna «Mercancía» con un máximo de dos líneas

- **Pantalla:** `/operations/weighbridge`.
- **Tipo:** Ajuste · **Origen:** Operarios · **Estado:** Consolidado.
- **Qué se dijo (P-08):** «En la columna "Mercancía" de /operations/weighbridge, si la entrada tiene más de 1 mercancía para que la fila no se vuelva tan grande solo se muestra máximo 2, si hay más se indica la cantidad y la descripción en un popup.»
- **Lectura:** con más de dos mercancías, la celda muestra dos y un indicador con cuántas faltan; el detalle completo va en un popup.
- **Vínculos:** `DEC-119` (D10); noviembre AF-44, AF-15, H-003; P-AOB D10; P-F03UI D9.

### 4.3. Bodega

#### H-210 — Firma del conductor opcional en Recepción física y en Ejecutar salida

- **Pantalla:** modales «Recepción física de mercancía» y «Ejecutar salida».
- **Tipo:** Ajuste · **Origen:** Operarios · **Estado:** Consolidado · **⚠ Choca** con la regla de P-F06 D18 (firma obligatoria en «Ejecutar salida»).
- **Qué se dijo (P-09):** «La firma del conductor al realizar una recepción física y ejecutar una salida dejarla opcional.»
- **Lectura:** la firma del conductor no debe ser obligatoria en ninguno de los dos modales. Según P-F04, el API ya la deja opcional en la recepción.
- **Vínculos:** noviembre AF-59, AF-67, AF-70; P-F04 (notas de BE, firma opcional en C-F04-07/08); P-F06 D18. Agrupación AG-211.

#### H-211 — El QR de la etiqueta no muestra que la mercancía quedó sobre el vehículo

- **Pantalla:** ficha del depósito que abre el QR de la etiqueta.
- **Tipo:** Ajuste · **Origen:** Operarios · **Estado:** Consolidado.
- **Qué se dijo (P-10):** «Al leer el QR que se lee desde la etiqueta, no mostrar en la información que la mercancía quedo sobre el vehículo.»
- **Lectura:** la información que muestra la lectura del QR no debe indicar que la mercancía quedó sobre el vehículo.
- **Vínculos:** `DEC-061` (el QR abre la ficha del depósito); `DEC-081` (fórmula «descargada o sobre vehículo»); noviembre AF-119, AF-120; `planes/sprint-11/plan-cerrado-f2-qr-etiquetas-ficha-deposito-2026-12-02.md` D7; P-F04. Agrupaciones AG-202 y AG-211.

#### H-212 — Ocultar «Sobre vehículo» en los historiales: es control interno

- **Pantalla:** tablas de historial de Bodega.
- **Tipo:** Ajuste · **Origen:** Operarios + usuario (la pregunta por las opciones) · **Estado:** Consolidado.
- **Qué se dijo (P-11):** «La etiqueta sobre vehículo que aparece en las tabla de historial, ocultarla, para la DIAN toda la mercancía se descarga, ellos no puede saber que una mercancía quedo sobre vehículo. Esto debe ser solo para control interno (¿Que opciones tenemos?)»
- **Lectura:** la marca «Sobre vehículo» no debe verse en los historiales, porque ante la DIAN toda la mercancía se descarga; el dato se conserva para control interno. El usuario pide las opciones para lograrlo.
- **Vínculos:** `DEC-081` (la fórmula «descargada o sobre vehículo» cobra un porcentaje según el camión se descargue: el dato alimenta la facturación); noviembre AF-116, AF-119, AF-120; P-F04 (QA2-F04-033); P-F07 D29–D30. Agrupaciones AG-202 y AG-211.

#### H-213 — Un descargue puede tardar hasta una semana

- **Pantalla:** —
- **Tipo:** Comentario de contexto · **Origen:** Operarios · **Estado:** Comentario.
- **Qué se dijo (P-12):** «Los descargues pueden durar hasta una semana sin descargar (comentario, no es hallazgo es para tenerlo en cuenta).»
- **Lectura:** un camión puede esperar hasta una semana sin descargar. No pide un cambio; la fase 2 lo tiene en cuenta en las alertas de atraso (H-201), en «sobre vehículo» (H-212) y en los tiempos de la recepción.
- **Vínculos:** P-F04 D35–D36 (alertas de atraso). Agrupación AG-211.

#### H-214 — Recepción física y Ejecutar salida, demasiado cargados

- **Pantalla:** modales «Recepción física de mercancía» y «Ejecutar salida».
- **Tipo:** Rediseño · **Origen:** Operarios + usuario (la propuesta de F4) · **Estado:** Consolidado.
- **Qué se dijo (P-13):** «Los modals de "Recepción física de mercancía" y "Ejecutar salida" están muy cargados de información para el operario, esta es una opción de rediseño hecho con IA que se puede tomar en cuenta: […]» (el enlace es F4)
- **Lectura:** los dos modales muestran más información de la que el operario necesita para su tarea; el usuario aporta un rediseño como opción, no como diseño aprobado.
- **Vínculos:** noviembre AF-59, AF-70, AF-130, PR-30; P-F04 (P-BOD-02, `ReceptionDialog`); P-F04UI D6; P-F06 D18 (`ExitLoadingDialog`). Agrupación AG-206.
- **Propuesta del texto:** PR-204 (RV-201 y RV-202).

#### H-215 — Botón de montacargas para pausar con otro color

- **Pantalla:** `/warehouse/receptions`.
- **Tipo:** Ajuste · **Origen:** Operarios · **Estado:** Consolidado.
- **Qué se dijo (P-14):** «El botón de montacargas cuando es para pausar en "warehouse/receptions" ponerlo de un color diferente para distinguirlo.»
- **Lectura:** cuando el botón de montacargas sirve para pausar (o terminar) el uso, debe tener otro color para distinguirlo del que lo inicia.
- **Vínculos:** noviembre AF-59, PR-13; P-F04 D24; P-F04UI D5. Agrupación AG-203.

#### H-216 — Inventario de Bodega en una sola vista

- **Pantalla:** `/warehouse/inventory`.
- **Tipo:** Rediseño · **Origen:** Operarios + usuario (el análisis y el diseño previo) · **Estado:** Consolidado.
- **Qué se dijo (P-15):** «En "/warehouse/inventory" analizar si se puede manejar solo una vista para el inventario, lo que le interesa al operario es saber el deposito en que estado esta (Nacionalizado, No nacionalizado), lo No de levantes, las cantidades, los pesos, y ubicar la mercancía fácilmente en bodega y los movimientos que ha tenido. Debe contar con filtros, presentar un rediseño en /design antes de hacer algo en el código.»
- **Lectura:** se pide analizar si el inventario de Bodega cabe en una vista con filtros que muestre, por depósito, su estado aduanero, sus levantes, cantidades, pesos, ubicación y movimientos. El diseño se presenta antes de tocar código.
- **Vínculos:** `DEC-091` (Inventario de Bodega en pestañas: Existencias, Movimientos y Ubicaciones); `DEC-061` (lector «Escanear etiqueta»); P-F04 D42; P-F04UI D10, D13. Se cruza con H-251, que pide unir esta vista con los reportes de inventario. Agrupaciones AG-202 y AG-206.
- **Propuesta del texto:** PR-205 (RV-203).

### 4.4. Comercio Exterior

#### H-217 — El responsable del PDF del depósito es el último que lo editó

- **Pantalla:** PDF del depósito.
- **Tipo:** Ajuste · **Origen:** Operarios · **Estado:** Consolidado con aclaración (C-202).
- **Qué se dijo (P-16):** «En el PDF del depósito el responsable es el usuario ultimo que edita el depósito.»
- **Lectura (C-202):** es la regla que se quiere: el «Responsable» del PDF debe ser el último usuario que editó el depósito; hoy sale otro.
- **Vínculos:** `DEC-060` (PDF del depósito con el formato del cliente); P-PDFCL D10 («Responsable» y «RECIBIDO POR»); P-F05QA D19.

#### H-218 — Quitar «Tipo de mercancía» de los datos principales del depósito

- **Pantalla:** detalle del depósito › Datos principales.
- **Tipo:** Ajuste · **Origen:** Operarios · **Estado:** Consolidado · **⚠ Choca** con `DEC-084` y `DEC-124` (D1–D3).
- **Qué se dijo (P-17):** «En datos principales, quitar el "Tipo de mercancía" solo facturación va a agregar este campo.»
- **Lectura:** Comercio Exterior deja de ver y asignar el tipo de mercancía; solo Facturación lo agrega.
- **Vínculos:** `DEC-084` («el tipo va en el depósito, uno por depósito, y lo asigna CE (Facturación también, desde "Depósitos")»); `DEC-124` D1 (el campo se queda en CE, opcional: «Si queda vacío, lo asigna Facturación»); noviembre AF-112, AF-125; P-ACC D1–D3; `planes/sprint-11/f07-tarifas-acuerdos/plan-cerrado-f2-f07-ajustes-carga-inicial-2026-11-29.md`. Agrupación AG-204.

#### H-219 — Precargar conductor y empresa de transporte en las salidas

- **Pantalla:** salida global y salida por tiquete.
- **Tipo:** Ajuste · **Origen:** Operarios · **Estado:** Consolidado.
- **Qué se dijo (P-18):** «En la salida global y por tiquete precargue el conductor y la empresa de transporte.»
- **Lectura:** al crear una salida global o por tiquete, el conductor y la empresa de transporte deben venir precargados.
- **Vínculos:** `DEC-097` (conductor del vehículo precargado en el cobro de la guía); noviembre AF-34, AF-37, AF-101, H-017; P-F06 D12. Agrupación AG-207.

#### H-220 — Anular una guía y emitir otra cobra dos veces

- **Pantalla:** Comercio Exterior › Salidas (anular guía) → Facturación › Pendientes.
- **Tipo:** Defecto observado · **Origen:** Usuario (prueba en la visita) · **Estado:** Consolidado.
- **Qué se dijo (P-19):** «Cuando anulo una guía de salida, la salida queda en borrador y emito una nueva guía, se vuelve a cobrar y la factura anterior sigue apareciendo en pendientes en facturación (Analizar este mismo caso en bascula, que no suceda lo mismo), esto se incluye en el análisis de los anulados que solicite en bascula.»
- **Lectura:** al anular la guía, la salida vuelve a Borrador; al emitir una guía nueva se genera otro cobro y la factura de la guía anulada sigue en Pendientes. El usuario pide revisar el mismo caso en Báscula y tratarlo junto con H-206.
- **Vínculos:** `DEC-081` (lo facturable va por guía, restando anulaciones); `DEC-056`; `DEC-121` (D9, D12); noviembre AF-90, AF-33; P-F06 D15 (anular guía devuelve la salida a Borrador); P-F09 (tipo 20). Agrupación AG-201.

#### H-221 — ¿Se cancela la salida o solo su guía?

- **Pantalla:** Comercio Exterior › Salidas.
- **Tipo:** Análisis solicitado · **Origen:** Usuario · **Estado:** Consolidado.
- **Qué se dijo (P-19):** «¿Una salida se puede cancelar o solo la guía?»
- **Lectura:** se pide definir si lo que se anula es la salida, la guía o ambas, y en qué casos.
- **Vínculos:** `DEC-081`; noviembre AF-30, AF-90; P-F06 D15 («Cancelar salida» solo en Borrador). Se cruza con H-236. Agrupación AG-201.

#### H-222 — Analizar qué pasa al anular un depósito

- **Pantalla:** detalle del depósito › Anular.
- **Tipo:** Análisis solicitado · **Origen:** Usuario · **Estado:** Consolidado.
- **Qué se dijo (P-20):** «Qué pasa si anulo un depósito, que sucede con los registros asociados como las entradas de bascula, facturación, etc… (Realizar un análisis)»
- **Lectura:** se pide analizar el efecto de anular un depósito sobre sus entradas de Báscula, su facturación y lo demás que dependa de él.
- **Vínculos:** `DEC-121` (D12: anular un depósito en CE cuenta las facturas); `DEC-102`; P-F05 D39 (C-F05-44, `…/cancel`); P-BCT §1.4; P-F09 (tipo 20). Agrupación AG-201.

#### H-223 — «Confirmar» visible junto a «Acciones» en el detalle del depósito

- **Pantalla:** detalle del depósito (encabezado).
- **Tipo:** Ajuste · **Origen:** Operarios · **Estado:** Consolidado.
- **Qué se dijo (P-21):** «En el detalle del depósito dejar el botón de confirmar visible junto al de acciones.»
- **Lectura:** «Confirmar» sale del menú «Acciones» y queda como botón visible a su lado.
- **Vínculos:** noviembre AF-73, PR-17; P-F05 D39 («Confirmar» dentro del menú «Acciones»). Agrupación AG-203.

#### H-224 — Guías consolidadas: también un cobro por cada depósito

- **Pantalla:** cobro de la guía de salida.
- **Tipo:** Ajuste · **Origen:** Operarios · **Estado:** Consolidado con aclaración (C-203, C-207) · **⚠ Choca** con `DEC-080` (AF-33), que se amplía.
- **Qué se dijo (P-22):** «Actualmente para las guías consolidadas (más de 1 deposito), se cobra por guía, en el nuevo sistema solo se permite el cobro de 1 guía, ampliar el cobro para soportar el caso actual.»
- **Lectura (C-203, C-207):** el sistema debe soportar los dos casos: el de hoy, en que la guía se cobra una sola vez, y el de una guía consolidada que genera un cobro por cada depósito que lleva. Cuándo aplica cada uno lo define la fase 2.
- **Vínculos:** `DEC-080`, que acoge AF-33 («una guía, un cobro»: cada guía se cobra una vez aunque la global reúna varios tiquetes); `DEC-041`; noviembre AF-32, H-042, PR-21; `planes/sprint-11/f01-nucleo/plan-cerrado-f2-f01-nucleo-2026-11-21.md` D36, D47; P-F06 D3. Agrupación AG-205.

#### H-225 — La banda de la etiqueta dice «Inspección física»

- **Pantalla:** etiqueta del depósito de inspección.
- **Tipo:** Ajuste · **Origen:** Operarios · **Estado:** Consolidado · **⚠ Choca** con `DEC-060`.
- **Qué se dijo (P-23):** «Cambiar la etiqueta de inspección, actualmente aparece como inspección aduanera ponerle inspección física.»
- **Lectura:** la banda de la etiqueta pasa de «INSPECCIÓN ADUANERA» a «INSPECCIÓN FÍSICA».
- **Vínculos:** `DEC-060` (banda naranja «INSPECCIÓN ADUANERA»); P-PDFCL D15; `planes/sprint-11/plan-cerrado-f2-formatos-pdf-v2-2026-11-26.md` D22. Agrupación AG-209.

#### H-226 — La etiqueta de inspección sale con los amparados en cero

- **Pantalla:** depósito de inspección y su etiqueta.
- **Tipo:** Ajuste · **Origen:** Operarios · **Estado:** Consolidado · **⚠ Choca** con `DEC-080` (AF-87).
- **Qué se dijo (P-24):** «La etiqueta de inspección física para los depósitos de inspección siempre sale con lo amparado en 0, actualmente el operario cuando recibe el carta porte de alguna inspección (en algunos casos) realiza a mano la etiqueta poniendo las cantidades, en el nuevo sistema si debería tener la sección de cantidad amparada para que la etiqueta salga con los amparados (o Evaluar otra opción).»
- **Lectura:** como el depósito de inspección no tiene amparados, su etiqueta sale en cero y el operario la completa a mano cuando le llega la carta porte. Se pide que la etiqueta pueda salir con las cantidades amparadas.
- **Vínculos:** `DEC-080`, que acoge AF-87 («Sin Levantes; inspección sin Amparados»); `DEC-060`; noviembre AF-77; P-F05 D13, D16; P-PDFCL D15.
- **Propuesta del texto:** PR-202.

#### H-227 — La planilla de envío es de la entrada, no del depósito

- **Pantalla:** «Planilla de envío» (menú Acciones del depósito).
- **Tipo:** Ajuste · **Origen:** Operarios · **Estado:** Consolidado · **⚠ Choca** con la regla de P-F05QA D21.
- **Qué se dijo (P-25):** «La planilla de envió no es por deposito, sino por entrada o vehículo.»
- **Lectura:** el número de la planilla de envío se registra por entrada (vehículo), no una vez por depósito.
- **Vínculos:** P-F05QA D21 («La planilla de envío es un dato del depósito, no un documento»); P-F05 D39. Se cruza con H-253, que la pide como columna del Diario de ingresos. Agrupación AG-207.

#### H-228 — «Cliente» en lugar de «Destinatario» en el diario de salidas

- **Pantalla:** `/reports/daily-outgoing-goods`.
- **Tipo:** Ajuste · **Origen:** Operarios · **Estado:** Consolidado.
- **Qué se dijo (P-26):** «En /reports/daily-outgoing-goods cambiar el nombre de la columna destinatario por cliente.»
- **Lectura:** la columna «Destinatario» del reporte pasa a llamarse «Cliente».
- **Vínculos:** `DEC-104`; P-BR D5–D6; `planes/sprint-11/plan-cerrado-f2-pdf-encabezado-pie-2026-11-28.md` D11. Agrupación AG-209.

#### H-229 — Levantes provisionales: registrar primero solo los números

- **Pantalla:** detalle del depósito › Levantes.
- **Tipo:** Nueva funcionalidad · **Origen:** Operarios · **Estado:** Consolidado.
- **Qué se dijo (P-27):** «En el detalle del depósito en levantes, implementar una opción de agregar los números de levante (levantes provisionales), muchas veces sale primero solo los números de levante, pero sin la información restante. Se agrega la lista de números de levante.»
- **Lectura:** con frecuencia llegan primero los números de levante y después el resto de la información. Se pide registrar esa lista de números como levantes provisionales.
- **Vínculos:** `DEC-029` (§7.8, valor del levante una sola vez); `DEC-080` (nota del 2026-11-26 sobre el estado aduanero); noviembre AF-80, AF-82, AF-83, H-037; P-F05 D30. Agrupación AG-202. Referencia: RV-205 (el inventario manual con que el operario lleva hoy esos levantes).

#### H-230 — Los levantes provisionales salen en el Inventario general

- **Pantalla:** reporte de Inventario general.
- **Tipo:** Nueva funcionalidad · **Origen:** Operarios · **Estado:** Consolidado.
- **Qué se dijo (P-27):** «Se agrega esos levantes provisionales, esos números ya deben salir en el inventario general de bodega (los solicita la DIAN).»
- **Lectura:** los números de levante provisionales deben verse en el Inventario general, porque la DIAN los pide.
- **Vínculos:** `DEC-104` (Inventario general con «Por nacionalizar»); `DEC-080`; noviembre AF-91, H-043; P-BR D12–D13; P-F05 D33. Agrupación AG-202.

#### H-231 — Sugerir el número de levante al digitarlo

- **Pantalla:** tabla de levantes del depósito.
- **Tipo:** Ajuste · **Origen:** Operarios · **Estado:** Consolidado.
- **Qué se dijo (P-27):** «En la tabla actual cuando el operario va digitando el número de levante le vaya saliendo la lista que agrego.»
- **Lectura:** al digitar el número de levante en la tabla, el campo sugiere los números provisionales ya agregados.
- **Vínculos:** noviembre AF-79, AF-80, H-035; P-F05 D30; prefijos de `planes/sprint-11/f01-nucleo/plan-cerrado-f2-f01-nucleo-2026-11-21.md` (C-F01-08). Agrupación AG-202.

#### H-232 — Marcar a mano el depósito como nacionalizado

- **Pantalla:** detalle del depósito › Levantes.
- **Tipo:** Nueva funcionalidad · **Origen:** Operarios · **Estado:** Consolidado · **⚠ Choca** con la nota de `DEC-080` del 2026-11-26.
- **Qué se dijo (P-27):** «Y adicional agregar un switch para marcar o no nacionalizado el depósito (no se puede saber solo con los levantes si están completos para nacionalizar, el operario lo debe hacer manual).»
- **Lectura:** con solo los levantes no se sabe si el depósito está completo para nacionalizarse; el operario necesita un interruptor para marcarlo (o desmarcarlo) como nacionalizado.
- **Vínculos:** nota de `DEC-080` del 2026-11-26 (el depósito queda «Nacionalizado» en cuanto tiene un levante, «aunque no cubra todo lo ingresado»); noviembre H-043 (PA-15), AF-80; P-F05 D23; P-F05QA D4, D13. Agrupación AG-202.

#### H-233 — Nacionalizado automático con todos los levantes al 100 %

- **Pantalla:** estado aduanero del depósito.
- **Tipo:** Ajuste (regla) · **Origen:** Operarios · **Estado:** Consolidado · **⚠ Choca** con la nota de `DEC-080` del 2026-11-26.
- **Qué se dijo (P-28):** «Si un depósito no está nacionalizado manualmente por el usuario al registrar los levantes del punto anterior, Un depósito debe salir nacionalizado cuando todos los levantes se completen al 100% es decir los saldos estén en cero.»
- **Lectura:** si el operario no lo marcó a mano (H-232), el depósito pasa a nacionalizado cuando los levantes cubren todo lo ingresado, es decir, cuando los saldos llegan a cero.
- **Vínculos:** nota de `DEC-080` del 2026-11-26; noviembre H-040, H-043 (PA-15), AF-80; P-F05 D23; P-F05QA D4, D13. Agrupación AG-202.

#### H-234 — Avisar a Báscula cuando la mercancía queda nacionalizada

- **Pantalla:** notificaciones.
- **Tipo:** Nueva funcionalidad · **Origen:** Operarios · **Estado:** Consolidado.
- **Qué se dijo (P-28):** «y notificar al operario de bascula cuando la mercancía pase a nacionalizada.»
- **Lectura:** cuando un depósito pasa a nacionalizado, se avisa al operario de Báscula.
- **Vínculos:** `DEC-070`; noviembre AF-133, PR-26, H-043; P-F09. Agrupaciones AG-202 y AG-210.

#### H-235 — Salidas separadas en pestañas por estado

- **Pantalla:** `/foreign-trade/exits`.
- **Tipo:** Ajuste · **Origen:** Operarios · **Estado:** Consolidado · posible roce con `DEC-111`.
- **Qué se dijo (P-29):** «En /foreign-trade/exits separar en tabs diferente las salidas por estado (Borrador, Confirmada, Completada).»
- **Lectura:** la lista de salidas se divide en pestañas Borrador, Confirmada y Completada.
- **Vínculos:** `DEC-111` («Encima de la tabla queda solo lo que no tiene columna»; hoy el estado se filtra en su columna, P-F06 D10). Las listas de depósitos de CE ya usan pestañas por estado. Noviembre AF-30, AF-97.

#### H-236 — ¿Cuándo una salida queda «Cancelada» y qué pasa con lo que depende de ella?

- **Pantalla:** `/foreign-trade/exits`.
- **Tipo:** Análisis solicitado · **Origen:** Usuario · **Estado:** Consolidado.
- **Qué se dijo (P-29):** «El estado "Cancelada" validar si una salida puede tomar ese estado, ¿Cuándo, dónde y que pasa con los datos dependientes de este registro?»
- **Lectura:** se pide validar si una salida puede quedar «Cancelada»: cuándo, desde dónde y con qué efecto sobre lo que depende de ella.
- **Vínculos:** `DEC-081`; noviembre AF-30, AF-90; P-F06 D15, D35. Se cruza con H-221. Agrupación AG-201.

#### H-237 — Acciones visibles en Salidas y «Completar» en los borradores

- **Pantalla:** `/foreign-trade/exits`, columna de acciones.
- **Tipo:** Ajuste · **Origen:** Operarios · **Estado:** Consolidado · **⚠ Choca** con la regla de P-F06 D10 y P-F03UI D6.
- **Qué se dijo (P-29):** «Y poner los botones de acciones principales visibles máximo 2 y el 3 el actual que despliega el menú. Para borrador el botón no es de editar sino completar con el tooltip que diga (Completar).»
- **Lectura:** hasta dos acciones visibles más el menú; en un borrador, el botón principal es «Completar» (con ese tooltip), no «Editar».
- **Vínculos:** P-F06 D10 (con más de tres acciones, todas al menú; «Completar (creada en báscula)»); P-F03UI D6; noviembre AF-97, AF-99, AF-129. Agrupación AG-203.

#### H-238 — Alta rápida de ciudad en el formulario de salidas

- **Pantalla:** formulario de salida.
- **Tipo:** Ajuste · **Origen:** Operarios · **Estado:** Consolidado.
- **Qué se dijo (P-30):** «En el formulario de salidas permitir dar de alta rápida una ciudad.»
- **Lectura:** el selector de ciudad del formulario permite crear una ciudad sin salir de él.
- **Vínculos:** `DEC-109` (D28, altas rápidas); noviembre AF-54, AF-92 (H-029); P-F06 D12; `planes/sprint-11/f02-base/plan-cerrado-f2-f02-base-2026-11-21.md` (Configuración › Ciudades). Agrupación AG-207.

### 4.5. Facturación

#### H-239 — Descartar una factura en Pendientes

- **Pantalla:** Facturación › Pendientes.
- **Tipo:** Nueva funcionalidad · **Origen:** Operarios + usuario (la pregunta por los otros servicios y el contado) · **Estado:** Consolidado · **⚠ Choca** con `DEC-053` y `DEC-087`.
- **Qué se dijo (P-31):** «Agregar en pendientes una opción de descartar una factura, por algún error o algo, actualmente solo deja anular y queda por refacturar, pero que pasa con los otros servicios y contado en caso que se deba descartar o eliminar, pendientes funciona como un embudo donde el operario valida y aprueba las facturas para continuar.»
- **Lectura:** Pendientes es el embudo donde Facturación valida y aprueba. Hoy una factura errada solo se puede anular, y la anulada queda esperando refacturación. Se pide poder descartarla, y analizar qué pasa con las de otros servicios y las de contado.
- **Vínculos:** `DEC-053` (un depósito sigue en Pendientes mientras tenga «una anulada sin refacturar»); `DEC-087` (lo mismo para otros servicios); `DEC-099`; `DEC-102`; noviembre AF-109, H-058; P-F08R2; `planes/sprint-11/plan-cerrado-pendientes-pestanas-por-servicio-2026-12-07.md`. Agrupación AG-201.

#### H-240 — Numeración y país de la placa en el reporte por servicio

- **Pantalla:** reporte por servicio (Cobros por servicio).
- **Tipo:** Ajuste · **Origen:** Operarios · **Estado:** Consolidado.
- **Qué se dijo (P-32):** «En el reporte por servicio agregar una columna al inicio con la numeración y en placa agregar abajo en una línea el país en iniciales (ECU, CO).»
- **Lectura:** una columna inicial con el número de fila y, bajo la placa, el país en iniciales.
- **Vínculos:** `DEC-103` (D7–D10, «Consecutivo»); `DEC-104`; `DEC-119` (D8–D9, país bajo la placa en Báscula); noviembre AF-110, H-049, H-050; `planes/sprint-11/plan-cerrado-ajustes-capacitacion-facturacion-2026-12-07.md` D7–D10; P-BR. Agrupación AG-205.

#### H-241 — Tarifa por tonelada: convertir el peso y redondear

- **Pantalla:** cálculo de la factura de almacenamiento (fórmulas por peso).
- **Tipo:** Ajuste (regla de cálculo) · **Origen:** Operarios + usuario (validar las unidades en todas las fórmulas) · **Estado:** Consolidado con aclaración (C-206).
- **Qué se dijo (P-33):** «En la factura de almacenamiento si la tarifa es por tonelada y el peso está en Kg, se convierte el peso a tonelada antes de aplicar la tarifa, se divide kg/1000 y se aproxima al mayor si está por encima .5 (Validar en al aplicar las fórmulas que las unidades que se van a utilizar sean las correctas, el peso siempre va estar en Kg por así se captura)»
- **Lectura (C-206):** con tarifa por tonelada, el peso (siempre capturado en kg) se divide entre 1000 y se redondea a toneladas enteras, con ,5 hacia arriba (32,2 t → 32 t; 32,5 t → 33 t). Además, se pide validar que cada fórmula use las unidades correctas.
- **Vínculos:** `DEC-093` (las fórmulas por peso prorratean por saldo); `DEC-094` (peso de mercancía del depósito); `DEC-106` (tarifa por tonelada); `DEC-117` («¿Cómo se calculó?»); noviembre AF-113, AF-116; P-F07 D29–D30 (`weightUnit` Ton/Kg); `planes/sprint-11/plan-cerrado-detalle-calculo-almacenamiento-2026-12-15.md`. Agrupación AG-205.

#### H-242 — Facturación cambia el tipo de mercancía y el cliente del depósito

- **Pantalla:** Facturación (depósito).
- **Tipo:** Ajuste · **Origen:** Operarios · **Estado:** Consolidado.
- **Qué se dijo (P-34):** «Permitir a facturación cambiar el tipo de mercancía y el cliente de un deposito.»
- **Lectura:** Facturación puede cambiar el tipo de mercancía y el cliente de un depósito. Hoy ya asigna ambos desde «Asignar cliente y tipo»; el pedido es poder cambiarlos.
- **Vínculos:** `DEC-084` (Facturación también asigna el tipo, desde «Depósitos»); `DEC-056`; `DEC-088`; `DEC-118` (D3–D4); noviembre AF-75, AF-76, AF-112; `planes/sprint-11/f08-operacion-facturas/plan-cerrado-f2-f08-ajustes-maquetacion-2026-11-30.md`; P-BCT D3–D4. Se cruza con H-218. Agrupación AG-204.

#### H-243 — Tipo, cliente y «Facturar a» más visibles en el detalle de Pendientes

- **Pantalla:** Facturación › Pendientes, detalle del depósito.
- **Tipo:** Ajuste · **Origen:** Operarios · **Estado:** Consolidado.
- **Qué se dijo (P-35):** «Mostrar en el detalle de un depósito en pendiente el tipo de mercancía y el cliente y el facturar a que sean más visibles.»
- **Lectura:** en el detalle del depósito en Pendientes, el tipo de mercancía, el cliente y «Facturar a» deben destacarse más.
- **Vínculos:** `DEC-088`; `DEC-101`; `DEC-102`; `DEC-110`; noviembre AF-109, AF-123; P-F08R2. Agrupación AG-204.

#### H-244 — El PDF de la factura consolidada trae un solo servicio

- **Pantalla:** PDF de la factura consolidada.
- **Tipo:** Defecto observado · **Origen:** Operarios · **Estado:** Consolidado.
- **Qué se dijo (P-36):** «Al descargar el pdf de la factura consolidada solo está tomando 1 servicio.»
- **Lectura:** el PDF de una factura que consolida varios servicios muestra solo uno.
- **Vínculos:** `DEC-109`; `DEC-110`; `DEC-113` (D12–D13, el «Detalle» se imprime en el PDF); `DEC-115`; `planes/sprint-11/plan-cerrado-ajustes-demo-facturacion-2026-12-10.md`; `planes/sprint-11/plan-cerrado-consolidacion-manual-2026-12-12.md`. Agrupación AG-205.

#### H-245 — Importador en el PDF de la factura

- **Pantalla:** PDF de la factura.
- **Tipo:** Ajuste · **Origen:** Operarios · **Estado:** Consolidado.
- **Qué se dijo (P-37):** «En el PDF de la factura, agregar el importador.»
- **Lectura:** el PDF de la factura muestra el importador.
- **Vínculos:** `DEC-084` (cliente responsable, importador intermediario); `DEC-060`; `DEC-097`; `DEC-110`; noviembre AF-112, AF-123, H-064, H-069; `planes/sprint-11/f08-operacion-facturas/plan-cerrado-f2-f08-operacion-facturas-2026-11-28.md` D23. Agrupaciones AG-204 y AG-205.

#### H-246 — Agregar y quitar líneas en Pendientes

- **Pantalla:** Facturación › Pendientes.
- **Tipo:** Nueva funcionalidad · **Origen:** Operarios · **Estado:** Consolidado · posible choque con `DEC-021` y `DEC-112` (D12).
- **Qué se dijo (P-38):** «En facturación en pendientes permitir agregar y quitar líneas, hacerlo más flexible para que el operario pueda armar las facturas de acuerdo a lo que requiera.»
- **Lectura:** Facturación quiere armar la factura en Pendientes agregando y quitando líneas. Qué es una «línea» (un cobro existente, un concepto libre o un depósito) lo precisa la fase 2.
- **Vínculos:** `DEC-021` (no hay creación manual de facturas en el frontend); `DEC-112` D12 (sale «Agregar cobro del cliente» de «Facturar»); `DEC-115` (unión manual en «Consolidar facturas»); `DEC-098`; noviembre AF-122; `planes/sprint-11/plan-cerrado-consolidar-facturas-2026-12-11.md`. Agrupación AG-205.

#### H-247 — Las facturas de Báscula en Pendientes no muestran los pesos

- **Pantalla:** Facturación › Pendientes › Báscula.
- **Tipo:** Defecto observado · **Origen:** Operarios · **Estado:** Consolidado.
- **Qué se dijo (P-39):** «En pendientes para las facturas de Bascula no se muestran los pesos.»
- **Lectura:** en la pestaña Báscula de Pendientes, las facturas no muestran los pesos del pesaje.
- **Vínculos:** `DEC-102`; `DEC-103` (el neto efectivo rige reportes y facturas); noviembre AF-110, H-047; `planes/sprint-11/plan-cerrado-pendientes-pestanas-por-servicio-2026-12-07.md`. Agrupación AG-205.

#### H-248 — Alerta en el detalle de Pendientes si cambió o se anuló el origen

- **Pantalla:** Facturación › Pendientes, detalle.
- **Tipo:** Ajuste · **Origen:** Operarios · **Estado:** Consolidado.
- **Qué se dijo (P-40):** «Es importante en las pendientes que si hay un cambio o se anuló el ticket, la guía etc. Aparezca la alerta en el detalle para que el operario se percate.»
- **Lectura:** si el tiquete, la guía u otro origen de una factura pendiente cambió o se anuló, el detalle lo muestra como alerta. Hoy el aviso llega como notificación (tipo 20).
- **Vínculos:** `DEC-121` (D11, aviso «Revise la factura…»); `DEC-022`; `DEC-124` (D10, aviso «Peso modificado»); noviembre AF-34, AF-135; P-F09 (tipo 20); P-CP D11. Agrupaciones AG-201 y AG-210.

#### H-249 — Acciones visibles en Facturas y Archivadas

- **Pantalla:** `/billing/invoices` y `/billing/invoices/archived`.
- **Tipo:** Ajuste · **Origen:** Operarios · **Estado:** Consolidado · posible roce con `DEC-100` y la regla de P-F03UI D6.
- **Qué se dijo (P-41):** «En billing/invoices y /billing/invoices/archived poner los botones de acciones más importantes directamente en la columna de acciones debe haber máximo 3 botones y el 3 corresponde al actual del menú.»
- **Lectura:** hasta dos acciones principales visibles y el menú como tercer botón.
- **Vínculos:** `DEC-100` («Pagar» a la vista y el resto en ⋮); `DEC-103` (D4–D6); `DEC-110` (D12); noviembre AF-99, AF-129; `planes/sprint-11/plan-cerrado-facturas-tabla-maestro-detalle-2026-12-07.md`; P-F03UI D6. Agrupación AG-203.

#### H-250 — Rediseño del detalle de la factura

- **Pantalla:** `/billing/invoices/{id}`.
- **Tipo:** Rediseño · **Origen:** Usuario · **Estado:** Consolidado.
- **Qué se dijo (P-42):** «Plantear un rediseño de "/billing/invoices/{id}" con /design, actualmente la columna de la derecha queda más larga que el resto y no facilita la lectura.»
- **Lectura:** la columna derecha del detalle queda más larga que el resto y dificulta la lectura; se pide un rediseño en Claude Design antes del código.
- **Vínculos:** `DEC-088` (el detalle de la factura es una página); `DEC-100`; noviembre AF-122, AF-130; P-F08R2. Agrupación AG-206.

### 4.6. Reportes

#### H-251 — Un solo inventario: reportes y página de Bodega

- **Pantalla:** reportes Inventario general e Inventario nacionalizado, y `/warehouse/inventory`.
- **Tipo:** Rediseño · **Origen:** Operarios + usuario (la consolidación en una vista) · **Estado:** Consolidado.
- **Qué se dijo (P-43):** «El reporte de Inventario General, Inventario Nacionalizado y la pagina de inventario de bodega se puede consolidar en 1 sola vista con la opción de generar el reporte en PDF Excel, al tener diferentes puntos de consulta es confuso donde se puede revisar el inventario. agregar filtro de nacionalizada y no nacionalizada, la Dian solicita el inventario de nacionalizado y no nacionalizado con las ubicaciones de bodega. Actualmente el operario utiliza este reporte manual para llevar control de los levantes que aún no se pueden registrar en la aplicación porque no está completa la información (F3)»
- **Lectura:** tres puntos de consulta del inventario confunden al operario. Se pide una vista con filtro nacionalizado o no, ubicaciones y exportación a PDF y Excel, que es lo que pide la DIAN. Hoy el operario lleva a mano los levantes que aún no puede registrar (RV-205).
- **Vínculos:** `DEC-104` (Inventario general e Inventario nacionalizado); `DEC-091` (Inventario de Bodega en pestañas); noviembre AF-91, H-043; P-BR; P-F05 D33; P-F04 D42. Se cruza con H-216 y H-229–H-233. Agrupaciones AG-202 y AG-206.
- **Propuesta del texto:** PR-205 (RV-203).

#### H-252 — El reporte de pólizas pasa al grupo Facturación del menú

- **Pantalla:** menú lateral, `/reports/policies`.
- **Tipo:** Ajuste · **Origen:** Operarios · **Estado:** Consolidado con aclaración (C-204).
- **Qué se dijo (P-44):** «El "reports/policies" en el menú cambiarlo a "Facturación".»
- **Lectura (C-204):** la opción del menú que lleva a `/reports/policies` sale del grupo «Aduana» y pasa al grupo «Facturación». Es un cambio de menú.
- **Vínculos:** noviembre AF-111 (H-062), AF-127; P-PREQA D24 (Póliza en el grupo «Aduana»); `planes/sprint-11/f02-base/plan-cerrado-f2-f02-base-2026-11-21.md`. Agrupación AG-209.

#### H-253 — Diario de ingresos sin pesos y con la planilla de envío en columna

- **Pantalla:** reporte Diario de ingresos.
- **Tipo:** Ajuste · **Origen:** Operarios · **Estado:** Consolidado con aclaración (C-205) · **⚠ Choca** con `DEC-054`.
- **Qué se dijo (P-45):** «En los reportes de "Diario de ingresos" quitar los pesos y la planilla de envió va en columna (F2)»
- **Lectura (C-205):** el diario de ingresos no lleva ninguna columna de peso, y el número de la planilla de envío va en una columna. El informe del legacy (RV-204) sí trae una columna «PESO Kg» con totales: en esto el pedido se aparta del legacy.
- **Vínculos:** `DEC-054` («una fila por camión con el manifiesto DIAN y el peso de manifiesto»); P-BR; P-F05QA D21 (la columna «No. Planilla de Envío» ya existe con la planilla como dato del depósito). Se cruza con H-227. Agrupación AG-207.

#### H-254 — Buscador en el número de depósito de Movimientos de bodega

- **Pantalla:** `/reports/warehouse-movements`.
- **Tipo:** Ajuste · **Origen:** Operarios · **Estado:** Consolidado.
- **Qué se dijo (P-46):** «En el reporte (/reports/warehouse-movements) utilizar un select con buscador en el "Número de depósito".»
- **Lectura:** el filtro «Número de depósito» pasa a ser un select con buscador.
- **Vínculos:** noviembre AF-134 (PR-27), H-045; P-BR.

### 4.7. Configuración

#### H-255 — Sin «Nuevo servicio» en Servicios

- **Pantalla:** `/admin/services`.
- **Tipo:** Ajuste · **Origen:** Operarios · **Estado:** Consolidado.
- **Qué se dijo (P-47):** «En /admin/services ocultar el botón de "Nuevo servicio", no se va a permitir agregar nuevos servicios, solo los que están por semilla.»
- **Lectura:** no se crean servicios desde la aplicación; solo existen los de la semilla y el botón «Nuevo servicio» desaparece.
- **Vínculos:** noviembre AF-127; `planes/sprint-11/f02-base/plan-cerrado-f2-f02-base-2026-11-21.md` (Servicios); `planes/sprint-11/f02-base/plan-cerrado-f2-f02-ajustes-qa-2026-11-24.md` D9. Agrupación AG-209.

### 4.8. Auditoría y Administración (último lote, P-48)

#### H-256 — Auditoría que cuente la historia de un depósito

- **Pantalla:** `/admin/audit`.
- **Tipo:** Rediseño (con análisis de volumen y de acceso) · **Origen:** Usuario, a partir de comentarios de la administración (C-201) · **Estado:** Consolidado con aclaración (C-201: con diseño previo en Claude Design; C-208).
- **Qué se dijo (P-49):** «Rediseñar la auditoria "/admin/audit" la tabla es confusa para una persona no tecnológica. El objetivo principal de la auditoria es que el administrador pueda ver lo que paso con un depósito (durante todo el flujo) o una entrada de solo bascula y los cambios que se hicieron, desde la información que se ingresó inicialmente y la edición que se hicieron de los datos, el motivo (si lo tiene) y quien lo realizo. Algo similar a una trazabilidad pero que muestra es la evolución de los datos, Especialmente controlar el dinero y los datos clave que pueden conllevar a multas o sanciones por parte de la DIAN. Algunas ocasiones se han cometido errores humanos que conllevaron a sanciones y no se pudo saber quién fue el responsable y lo que paso.»
- **Lectura:** la tabla de auditoría no la entiende alguien sin formación técnica. Se pide una vista que muestre, para un depósito o una entrada de solo báscula, cómo evolucionaron sus datos desde el registro inicial: cada edición, su motivo y quién la hizo, con foco en el dinero y en los datos que pueden causar sanciones de la DIAN. El origen es que hubo errores con sanción sin que se supiera quién los cometió.
- **Comentario al aprobar (C-208):** «Adicional la tabla de auditoria genera demaciados registros que no se van a leer. Tambien analizar si hay alguna posibilidad de encriptar la info o utilizar una base de datos alterna para que la DIAN no tenga acceso a estos datos, solo se quiere que administración o un superusuario los vea.»
- **Lectura de C-208:** además del rediseño, se pide revisar el volumen de la auditoría (hoy guarda muchos registros que nadie va a leer) y analizar cómo restringir su consulta a la administración o a un superusuario: cifrar la información o guardarla en una base de datos aparte.
- **Vínculos:** `DEC-124` (D9, auditoría de las correcciones de peso, solo Admin); `DEC-055` (los procesos automáticos no dejan `audit_logs`); `DEC-030` (seis roles: hoy no existe un «superusuario»); noviembre AF-127; `planes/sprint-11/f02-base/plan-cerrado-f2-f02-base-2026-11-21.md` (Auditoría). Agrupaciones AG-206 y AG-212.

#### H-257 — Vista para el dueño con los datos del negocio

- **Pantalla:** nueva vista para el dueño y el administrador.
- **Tipo:** Nueva funcionalidad · **Origen:** Usuario, a partir de comentarios de la administración (C-201) · **Estado:** Consolidado con aclaración (C-201: con diseño previo en Claude Design) · **⚠ Choca** con `DEC-089`; posible roce con `DEC-030`.
- **Qué se dijo (P-50):** «El dueño de la bodega no está convencido que la inversión de este software haya tenido un beneficio frente al que tenían actualmente, por eso se necesita diseñar una vista exclusiva para el dueño y administrador, que le permita visualizar los datos que le interesan a él para el negocio, puede ser: Flujo de dinero, facturación por cliente, Clientes que facturan más, facturación por servicio, mercancía que más se mueven, control del personal y los que considere el agente de IA.»
- **Lectura:** el dueño no ve todavía el beneficio del sistema frente al anterior. Se pide una vista exclusiva para el dueño y el administrador con indicadores del negocio. La lista del texto es abierta: flujo de dinero, facturación por cliente y por servicio, clientes que más facturan, mercancía que más se mueve, control del personal y otros que se propongan.
- **Vínculos:** `DEC-089` («No hay tableros por módulo»); `DEC-030` (seis roles, sin permisos por usuario: roza si el dueño fuera un rol nuevo); noviembre AF-127, PR-28; P-PREQA D21–D22. Agrupaciones AG-206 y AG-212.

## 5. Agrupaciones que cruzan módulos

| ID | Tema | Hallazgos | Por qué se agrupan |
| --- | --- | --- | --- |
| AG-201 | Anulaciones y cobros dobles | H-205, H-206, H-207, H-220, H-221, H-222, H-236, H-239, H-248 | Anular una entrada, una guía, una salida o un depósito deja cobros vivos o duplicados en Facturación; el usuario pidió un solo análisis de los anulados (P-19) |
| AG-202 | Inventario, levantes y nacionalización ante la DIAN | H-211, H-212, H-216, H-229, H-230, H-231, H-232, H-233, H-234, H-251 | La DIAN pide el inventario nacionalizado y no nacionalizado con ubicaciones; los levantes provisionales y el estado del depósito alimentan esa vista |
| AG-203 | Acciones visibles en las tablas | H-207, H-208, H-215, H-223, H-237, H-249 | Varios módulos piden sacar las acciones principales del menú; la regla vigente las manda todas al menú (`DEC-119`, P-F03UI D6) |
| AG-204 | Cliente, tipo de mercancía y «Facturar a» del depósito | H-218, H-242, H-243, H-245 | Quién asigna y quién cambia el tipo y el cliente, y dónde se ven |
| AG-205 | Cobro y armado de las facturas | H-224, H-240, H-241, H-244, H-245, H-246, H-247 | Reglas de cobro, cálculo por peso, contenido de los PDF y flexibilidad de Pendientes |
| AG-206 | Rediseños con diseño previo en Claude Design | H-214, H-216, H-250, H-251, H-256, H-257 | El documento y `C-201` piden el diseño antes del código, con el aspecto real de la app |
| AG-207 | Transporte, documentos y planillas | H-202, H-219, H-227, H-238, H-253 | Datos del vehículo y de los documentos de ingreso y salida |
| AG-208 | Entradas duplicadas en la cola de Báscula | H-203, H-204 | Cómo se distingue y se abre la duplicada |
| AG-209 | Rótulos y menú | H-225, H-228, H-252, H-255 | Cambios de texto, de grupo del menú o de botones visibles |
| AG-210 | Notificaciones | H-201, H-234, H-248 | Cuántas veces y a quién se avisa |
| AG-211 | Evidencias y «sobre vehículo» en Bodega | H-210, H-211, H-212, H-213 | Firma, QR e historial frente a lo que ve la DIAN |
| AG-212 | Auditoría y Administración (último lote) | H-256, H-257 | P-48: van al final y lo demás se despliega sin ellas |

## 6. Propuestas no aprobadas

| ID | Propuesta | Origen | Hallazgo | Estado |
| --- | --- | --- | --- | --- |
| PR-201 | «Si una entrada se anula la factura debería también anularse» | P-05 (usuario) | H-205 | No aprobada; la fase 2 la trata en AG-201 |
| PR-202 | Que el depósito de inspección tenga la sección de cantidad amparada para que la etiqueta salga con los amparados, «o evaluar otra opción» | P-24 (operarios) | H-226 | No aprobada; choca con AF-87 |
| PR-203 | Enviar cada alerta «1 correo diario o una sola vez» | P-01 (operarios) | H-201 | No aprobada; son dos alternativas |
| PR-204 | Recepción física y Ejecutar salida «una tarea a la vez» (RV-201, RV-202) | P-13 (usuario, F4) | H-214 | No aprobada; el texto la da como opción «que se puede tomar en cuenta» |
| PR-205 | Inventario en una vista, en tres variantes: vista única, fila expandible y tarjetas (RV-203) | F4 (usuario) | H-216, H-251 | No aprobada; insumo del rediseño |

## 7. Referencias visuales

| ID | Qué es | Fuente | Qué muestra |
| --- | --- | --- | --- |
| RV-201 | Tablero «Recepción física — simplificada» | F4, página 1 | Encabezado con la placa y el tiempo de espera; paso 1 «¿Qué se descargó?» (tipo de vehículo opcional, interruptor «La mercancía queda sobre el vehículo», cantidad recibida con botones − y +, ubicación con alta rápida); paso 2 «Evidencias» (firma del conductor y fotos, ambas opcionales); observación y cuadrilla como opcionales; pie con lo que falta y «Completar recepción» |
| RV-202 | Tablero «Ejecutar salida — simplificada» | F4, página 1 | El mismo criterio aplicado a la salida |
| RV-203 | Tableros «Inventario en bodega — vista única», «Opción B — fila expandible» y «Opción C — tarjetas sin tabla» | F4, página 2 | Tres maneras de mostrar el inventario en una sola vista |
| RV-204 | Informe diario de mercancías ingresadas del legacy | F2 | Una hoja por día, con un bloque por depósito: encabezado con depósito, intermediario e importador; columnas Manifiesto de carga, CPI, Manifiesto preimpreso, Placa, Fecha y hora, N.º de tiquete, N.º de planilla de envío, Empresa de transporte, Embalaje, Cantidad, Peso kg y Mercancía (un vehículo puede llevar varias líneas de mercancía); totales de peso y cantidad por depósito; al final, total de vehículos y firma del jefe de bodega |
| RV-205 | Inventario manual del operario | F3 | Una hoja, «IMPORTACION», de unas 90 filas, con las columnas IT, Fecha de ingreso, Depósito, C.P.I., Descripción del producto, Importador, Entra, Levantes (número) y Saldo |

## 8. Matriz de trazabilidad

Cada párrafo del documento tiene destino; no queda ninguno sin tratar.

| Párrafo | Sección del documento | Hallazgos | Otros | Agrupaciones |
| --- | --- | --- | --- | --- |
| P-01 | General | H-201 | PR-203 | AG-210 |
| P-02 | Báscula | H-202 | — | AG-207 |
| P-03 | Báscula | H-203 | — | AG-208 |
| P-04 | Báscula | H-204 | — | AG-208 |
| P-05 | Báscula | H-205, H-206 | PR-201 | AG-201 |
| P-06 | Báscula | H-207 | — | AG-201, AG-203 |
| P-07 | Báscula | H-208 | — | AG-203 |
| P-08 | Báscula | H-209 | — | — |
| P-09 | Bodega | H-210 | — | AG-211 |
| P-10 | Bodega | H-211 | — | AG-202, AG-211 |
| P-11 | Bodega | H-212 | — | AG-202, AG-211 |
| P-12 | Bodega | H-213 | — | AG-211 |
| P-13 | Bodega | H-214 | PR-204, RV-201, RV-202 | AG-206 |
| P-14 | Bodega | H-215 | — | AG-203 |
| P-15 | Bodega | H-216 | PR-205, RV-203 | AG-202, AG-206 |
| P-16 | Comercio Exterior | H-217 | C-202 | — |
| P-17 | Comercio Exterior | H-218 | — | AG-204 |
| P-18 | Comercio Exterior | H-219 | — | AG-207 |
| P-19 | Comercio Exterior | H-220, H-221 | — | AG-201 |
| P-20 | Comercio Exterior | H-222 | — | AG-201 |
| P-21 | Comercio Exterior | H-223 | — | AG-203 |
| P-22 | Comercio Exterior | H-224 | C-203, C-207 | AG-205 |
| P-23 | Comercio Exterior | H-225 | — | AG-209 |
| P-24 | Comercio Exterior | H-226 | PR-202 | — |
| P-25 | Comercio Exterior | H-227 | — | AG-207 |
| P-26 | Comercio Exterior | H-228 | — | AG-209 |
| P-27 | Comercio Exterior | H-229, H-230, H-231, H-232 | RV-205 | AG-202 |
| P-28 | Comercio Exterior | H-233, H-234 | — | AG-202, AG-210 |
| P-29 | Comercio Exterior | H-235, H-236, H-237 | — | AG-201, AG-203 |
| P-30 | Comercio Exterior | H-238 | — | AG-207 |
| P-31 | Facturación | H-239 | — | AG-201 |
| P-32 | Facturación | H-240 | — | AG-205 |
| P-33 | Facturación | H-241 | C-206 | AG-205 |
| P-34 | Facturación | H-242 | — | AG-204 |
| P-35 | Facturación | H-243 | — | AG-204 |
| P-36 | Facturación | H-244 | — | AG-205 |
| P-37 | Facturación | H-245 | — | AG-204, AG-205 |
| P-38 | Facturación | H-246 | — | AG-205 |
| P-39 | Facturación | H-247 | — | AG-205 |
| P-40 | Facturación | H-248 | — | AG-201, AG-210 |
| P-41 | Facturación | H-249 | — | AG-203 |
| P-42 | Facturación | H-250 | — | AG-206 |
| P-43 | Reportes | H-251 | PR-205, RV-203, RV-205 | AG-202, AG-206 |
| P-44 | Reportes | H-252 | C-204 | AG-209 |
| P-45 | Reportes | H-253 | C-205, RV-204 | AG-207 |
| P-46 | Reportes | H-254 | — | — |
| P-47 | Configuración | H-255 | — | AG-209 |
| P-48 | Auditoría y Administración | — | Indicación de entrega: este lote va al final (§1, plan maestro §3.3) | AG-212 |
| P-49 | Auditoría y Administración | H-256 | C-201, C-208 | AG-206, AG-212 |
| P-50 | Auditoría y Administración | H-257 | C-201 | AG-206, AG-212 |

## 9. Consideraciones para la fase 2

1. **Choques con decisiones vigentes.** Once hallazgos piden algo contrario a una decisión vigente: H-202 (`DEC-080`/AF-12), H-208 (`DEC-119` D19), H-218 (`DEC-084`, `DEC-124`), H-224 (`DEC-080`/AF-33), H-225 (`DEC-060`), H-226 (`DEC-080`/AF-87), H-232 y H-233 (nota de `DEC-080`), H-239 (`DEC-053`, `DEC-087`), H-253 (`DEC-054`) y H-257 (`DEC-089`). Cuatro más pueden chocar según cómo se resuelvan: H-235 (`DEC-111`), H-246 (`DEC-021`, `DEC-112`), H-249 (`DEC-100`) y el rol del dueño en H-257 (`DEC-030`). Y cuatro tocan reglas de planes cerrados: H-208, H-237 y H-249 (P-F03UI D6, P-F06 D10), H-210 (P-F06 D18) y H-227 (P-F05QA D21). La fase 2 muestra cada choque al usuario y no reabre nada sin su respuesta.
2. **Análisis que el documento pide de forma expresa.** Anulaciones en Báscula (H-206) y su caso gemelo en las guías (H-220); salida cancelada frente a guía anulada (H-221, H-236); anulación del depósito (H-222); descartar una factura y su efecto en otros servicios y en el contado (H-239); opciones para ocultar «sobre vehículo» (H-212); unidades en las fórmulas (H-241); si el inventario cabe en una vista (H-216). Conviene tratar AG-201 como un solo análisis, como pidió el usuario en P-19.
3. **«Sobre vehículo» alimenta la facturación.** La fórmula «descargada o sobre vehículo» de `DEC-081` cobra según ese dato: H-211 y H-212 piden ocultarlo, no borrarlo. Hay que decidir dónde se oculta y quién lo sigue viendo.
4. **Lo que exige la DIAN.** Inventario nacionalizado y no nacionalizado con ubicaciones (H-251), números de levante aunque el levante esté incompleto (H-230) y que «sobre vehículo» no se vea (H-212). Son requisitos externos; la fase 2 debe confirmar con el usuario el formato que la DIAN acepta.
5. **Posibles urgencias.** H-205, H-220 y H-244 describen cobros dobles o un PDF incompleto con staging en uso. Si el usuario quiere, se sacan como corrección urgente a `develop` sin esperar al resto del sprint (riesgo R2 del plan maestro).
6. **Rediseños antes del código (AG-206).** Inventario (H-216 con H-251), modales de Bodega (H-214, con F4 como punto de partida), detalle de la factura (H-250), auditoría (H-256) y vista del dueño (H-257). Se hacen en Claude Design con los estilos de la app (`contexto/patrones-de-interfaz.md` y el aspecto de `localhost:3000`). Los dos últimos van en el lote final (P-48).
7. **Datos por confirmar en el código.** Qué alertas de Bodega se repiten y por qué (H-201, con P-F04 D35–D36); qué muestra hoy el PDF como responsable (H-217); qué hace hoy el cobro de una guía consolidada (H-224); por qué el PDF consolidado imprime un solo servicio (H-244); qué pesos faltan en Pendientes › Báscula (H-247).
8. **Puntos con más de una lectura.** Qué es una «línea» en Pendientes (H-246); el formato del país bajo la placa, que el texto escribe «ECU, CO» (H-240); si «Cancelada» sigue existiendo en Salidas (H-236); el diario de ingresos sin pesos se aparta del legacy, que trae «PESO Kg» (H-253, C-205).
9. **Información interna frente a la DIAN (H-211, H-212, H-256).** Ocultar «sobre vehículo» y restringir la auditoría a la administración son controles internos. El análisis debe separar lo que es control interno de lo que la norma aduanera obliga a registrar, conservar o poner a disposición de la DIAN como depósito habilitado, y confirmar con el usuario que ninguna de las opciones (ocultar en pantalla, restringir por rol, cifrar o llevar la auditoría a otra base) deja de cumplir esas obligaciones.
10. **Volumen de la auditoría (C-208).** Qué se registra hoy en `audit_logs`, cuánto crece y qué sirve para reconstruir la historia de un depósito; de ahí sale qué conservar, resumir o dejar de registrar.
11. **Contexto de operación.** Un descargue puede tardar hasta una semana (H-213): afecta las alertas de atraso, la marca «sobre vehículo» y los tiempos de la recepción.

## Anexo A. Transcripción literal de `Hallazgos.docx`

Texto tal como está en el documento (sha256 `de4ea61f…f072da`), sin corregir ortografía ni redacción. Cada párrafo lleva su número `P-xx`; los títulos de sección son los del documento. Lo único que cambia son las rutas locales de `inventario_manual.xlsx` y del PDF, que se reemplazan por su código de fuente (F3, F2).


**Hallazgos:**

- **P-01.** Los correos de alerta de bodega solo enviar 1 correo diario o una sola vez, ahora se está enviando de forma repetitiva, esto aplica para otros tipo de notificaciones.

**Bascula**

- **P-02.** Para la modalidad de exportación e Inspección Fisica, el “No de Manifiesto” y el “P.Manifiesto” dejarlos siempre opcionales para cualquier tipo de documento, actualmente es obligatorio con “Carta Porte”.
- **P-03.** En el popup de Camiones en cola, cuando selecciono un camión duplicado en el estado en atención aparece el camión original no el duplicado seleccionado
- **P-04.** Para una entrada duplicada poner en el encabezado en la a lado de la placa la “D” para diferenciarlo
- **P-05.** Cuando anulo un registro (Entrada, Salida, Solo Bascula) que sucede con los registros asociados que corresponda (Deposito, salidas, Guías, Facturas). En una prueba realizada, se anuló una entrada, pero la facturo seguía en pendiente sin ninguna notificación a facturación, al ingresar nuevamente el mismo camión en una nueva entrada se volvió a cobrar y facturar nuevamente. Si una entrada se anula la factura debería también anularse. Analizar las posibles restricciones de la anulación en bascula para evitar datos incongruentes.
- **P-06.** Los registros anulados, sin importar si tiene o no tiquete, no mostrar el menú de acciones.
- **P-07.** Rediseña la columna de acciones de las entradas, salidas y solo bascula, dejar 3 botones visibles, dos los más importantes (Imprimir, Repesar/Cerrar repesaje, etc…). El resto se muestran en el popup como menú
- **P-08.** En la columna “Mercancía” de /operations/weighbridge, si la entrada tiene más de 1 mercancía para que la fila no se vuelva tan grande solo se muestra máximo 2, si hay más se indica la cantidad y la descripción en un popup.

**Bodega:**

- **P-09.** La firma del conductor al realizar una recepción física y ejecutar una salida dejarla opcional.
- **P-10.** Al leer el QR que se lee desde la etiqueta, no mostrar en la información que la mercancía quedo sobre el vehículo.
- **P-11.** La etiqueta sobre vehículo que aparece en las tabla de historial, ocultarla, para la DIAN toda la mercancía se descarga, ellos no puede saber que una mercancía quedo sobre vehículo. Esto debe ser solo para control interno (¿Que opciones tenemos?)
- **P-12.** Los descargues pueden durar hasta una semana sin descargar (comentario, no es hallazgo es para tenerlo en cuenta)
- **P-13.** Los modals de “Recepción física de mercancía” y “Ejecutar salida” están muy cargados de información para el operario, esta es una opción de rediseño hecho con IA que se puede tomar en cuenta: https://claude.ai/artifact/C4ASXj7VRAeNeLZBRWc1DU#page-dcb81aee8d83
- **P-14.** El botón de montacargas cuando es para pausar en “warehouse/receptions” ponerlo de un color diferente para distinguirlo.
- **P-15.** En “/warehouse/inventory” analizar si se puede manejar solo una vista para el inventario, lo que le interesa al operario es saber el deposito en que estado esta (Nacionalizado, No nacionalizado), lo No de levantes, las cantidades, los pesos, y ubicar la mercancía fácilmente en bodega y los movimientos que ha tenido. Debe contar con filtros, presentar un rediseño en /design antes de hacer algo en el código.

**Comercio Exterior**

- **P-16.** En el PDF del depósito el responsable es el usuario ultimo que edita el depósito.
- **P-17.** En datos principales, quitar el “Tipo de mercancía” solo facturación va a agregar este campo.
- **P-18.** En la salida global y por tiquete precargue el conductor y la empresa de transporte.
- **P-19.** Cuando anulo una guía de salida, la salida queda en borrador y emito una nueva guía, se vuelve a cobrar y la factura anterior sigue apareciendo en pendientes en facturación (Analizar este mismo caso en bascula, que no suceda lo mismo), esto se incluye en el análisis de los anulados que solicite en bascula. ¿Una salida se puede cancelar o solo la guía?
- **P-20.** Qué pasa si anulo un depósito, que sucede con los registros asociados como las entradas de bascula, facturación, etc… (Realizar un análisis)
- **P-21.** En el detalle del depósito dejar el botón de confirmar visible junto al de acciones.
- **P-22.** Actualmente para las guías consolidadas (más de 1 deposito), se cobra por guía, en el nuevo sistema solo se permite el cobro de 1 guía, ampliar el cobro para soportar el caso actual.
- **P-23.** Cambiar la etiqueta de inspección, actualmente aparece como inspección aduanera ponerle inspección física
- **P-24.** La etiqueta de inspección física para los depósitos de inspección siempre sale con lo amparado en 0, actualmente el operario cuando recibe el carta porte de alguna inspección (en algunos casos) realiza a mano la etiqueta poniendo las cantidades, en el nuevo sistema si debería tener la sección de cantidad amparada para que la etiqueta salga con los amparados (o Evaluar otra opción).
- **P-25.** La planilla de envió no es por deposito, sino por entrada o vehículo
- **P-26.** En /reports/daily-outgoing-goods cambiar el nombre de la columna destinatario por cliente
- **P-27.** En el detalle del depósito en levantes, implementar una opción de agregar los números de levante (levantes provisionales), muchas veces sale primero solo los números de levante, pero sin la información restante. Se agrega la lista de números de levante. Se agrega esos levantes provisionales, esos números ya deben salir en el inventario general de bodega (los solicita la DIAN). En la tabla actual cuando el operario va digitando el número de levante le vaya saliendo la lista que agrego. Y adicional agregar un switch para marcar o no nacionalizado el depósito (no se puede saber solo con los levantes si están completos para nacionalizar, el operario lo debe hacer manual)
- **P-28.** Si un depósito no está nacionalizado manualmente por el usuario al registrar los levantes del punto anterior, Un depósito debe salir nacionalizado cuando todos los levantes se completen al 100% es decir los saldos estén en cero, y notificar al operario de bascula cuando la mercancía pase a nacionalizada.
- **P-29.** En /foreign-trade/exits separar en tabs diferente las salidas por estado (Borrador, Confirmada, Completada). El estado “Cancelada” validar si una salida puede tomar ese estado, ¿Cuándo, dónde y que pasa con los datos dependientes de este registro? Y poner los botones de acciones principales visibles máximo 2 y el 3 el actual que despliega el menú. Para borrador el botón no es de editar sino completar con el tooltip que diga (Completar)
- **P-30.** En el formulario de salidas permitir dar de alta rápida una ciudad.

**Facturación**

- **P-31.** Agregar en pendientes una opción de descartar una factura, por algún error o algo, actualmente solo deja anular y queda por refacturar, pero que pasa con los otros servicios y contado en caso que se deba descartar o eliminar, pendientes funciona como un embudo donde el operario valida y aprueba las facturas para continuar.
- **P-32.** En el reporte por servicio agregar una columna al inicio con la numeración y en placa agregar abajo en una línea el país en iniciales (ECU, CO)
- **P-33.** En la factura de almacenamiento si la tarifa es por tonelada y el peso está en Kg, se convierte el peso a tonelada antes de aplicar la tarifa, se divide kg/1000 y se aproxima al mayor si está por encima .5  (Validar en al aplicar las fórmulas que las unidades que se van a utilizar sean las correctas, el peso siempre va estar en Kg por así se captura)
- **P-34.** Permitir a facturación cambiar el tipo de mercancía y el cliente de un deposito
- **P-35.** Mostrar en el detalle de un depósito en pendiente el tipo de mercancía y el cliente y el facturar a que sean más visibles.
- **P-36.** Al descargar el pdf de la factura consolidada solo está tomando 1 servicio.
- **P-37.** En el PDF de la factura, agregar el importador.
- **P-38.** En facturación en pendientes permitir agregar y quitar líneas, hacerlo más flexible para que el operario pueda armar las facturas de acuerdo a lo que requiera.
- **P-39.** En pendientes para las facturas de Bascula no se muestran los pesos.
- **P-40.** Es importante en las pendientes que si hay un cambio o se anuló el ticket, la guía etc. Aparezca la alerta en el detalle para que el operario se percate.
- **P-41.** En billing/invoices y /billing/invoices/archived poner los botones de acciones más importantes directamente en la columna de acciones debe haber máximo 3 botones y el 3 corresponde al actual del menú,
- **P-42.** Plantear un rediseño de “/billing/invoices/{id}” con /design, actualmente la columna de la derecha queda más larga que el resto y no facilita la lectura.

**Reportes:**

- **P-43.** El reporte de Inventario General, Inventario Nacionalizado y la pagina de inventario de bodega se puede consolidar en 1 sola vista con la opción de generar el reporte en PDF Excel, al tener diferentes puntos de consulta es confuso donde se puede revisar el inventario. agregar filtro de nacionalizada y no nacionalizada, la Dian solicita el inventario de nacionalizado y no nacionalizado con las ubicaciones de bodega. Actualmente el operario utiliza este reporte manual para llevar control de los levantes que aún no se pueden registrar en la aplicación porque no está completa la información (F3)
- **P-44.** El “reports/policies” en el menú cambiarlo a “Facturación”
- **P-45.** En los reportes de “Diario de ingresos” quitar los pesos y la planilla de envió va en columna (F2)
- **P-46.** En el reporte (/reports/warehouse-movements) utilizar un select con buscador en el “Número de depósito”

**Configuración**

- **P-47.** En /admin/services ocultar el botón de “Nuevo servicio”, no se va a permitir agregar nuevos servicios, solo los que están por semilla.

**Auditoria y Administración**

- **P-48.** Estos ajustes son para el final, los anteriores se pueden desplegar sin los que siguen:
- **P-49.** Rediseñar la auditoria “/admin/audit” la tabla es confusa para una persona no tecnológica. El objetivo principal de la auditoria es que el administrador pueda ver lo que paso con un depósito (durante todo el flujo) o una entrada de solo bascula y los cambios que se hicieron, desde la información que se ingresó inicialmente y la edición que se hicieron de los datos, el motivo (si lo tiene) y quien lo realizo. Algo similar a una trazabilidad pero que muestra es la evolución de los datos, Especialmente controlar el dinero y los datos clave que pueden conllevar a multas o sanciones por parte de la DIAN. Algunas ocasiones se han cometido errores humanos que conllevaron a sanciones y no se pudo saber quién fue el responsable y lo que paso.
- **P-50.** El dueño de la bodega no está convencido que la inversión de este software haya tenido un beneficio frente al que tenían actualmente, por eso se necesita diseñar una vista exclusiva para el dueño y administrador, que le permita visualizar los datos que le interesan a él para el negocio, puede ser: Flujo de dinero, facturación por cliente, Clientes que facturan más, facturación por servicio, mercancía que más se mueven, control del personal y los que considere el agente de IA.
