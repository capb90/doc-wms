# Análisis funcional — Fase 2 del levantamiento de diciembre de 2026

> **Estado:** aprobado por el usuario, sección por sección, el 2026-12-19 (`AF-216`, `AF-220`, `AF-232`, `AF-239`, `AF-261`, `AF-284`, `AF-289`, `AF-298` y `AF-319`). `DEC-126` y sus notas entraron a `contexto/decisiones.md` con su «sí» (`AF-321`).
> **Insumo:** `levantamiento-2026-12/fase_1-consolidacion-hallazgos-2026-12-19.md`, con 57 hallazgos (H-201 a H-257), 5 propuestas (PR-201 a PR-205), 12 agrupaciones (AG-201 a AG-212) y 11 consideraciones (§9).
> **Siguiente paso:** la fase 3, que hace el plan técnico (`planes/sprint-12/plan-maestro-sprint-12-2026-12-19.md`). Este documento no planifica, no estima ni prioriza.

## 0. Portada

### 0.1. Alcance

- Toma los 57 hallazgos de la visita del 2026-12-18 y, para cada uno, define el problema real, las reglas de negocio, el impacto y los requerimientos (RQ-201 a RQ-258).
- El usuario tomó cada decisión: son las AF-201 a AF-321 (§3). Las aclaraciones `C-201` a `C-208` de la fase 1 ya eran respuestas suyas y no se volvieron a preguntar.
- Ningún hallazgo salió como corrección urgente (`AF-202`).
- La auditoría y los indicadores del negocio (AG-212) van en el último lote (P-48).

### 0.2. Fuentes y corte

| Fuente | Qué se leyó | Corte |
| --- | --- | --- |
| Backend `Backend/wms-api` | `develop` | `2f8f8ec0` |
| Frontend `Frontend/wms` | `develop` | `e302e8d` |
| Hub `docs` | `main`: decisiones, patrones, planes de los sprints 11 y 12 | `666578c` |
| Legacy `bodegas-legacy/` | Código PHP y esquema | Copia del workspace |
| Fase 1 | Consolidación aprobada el 2026-12-19 | `666578c` |

- **Staging** corría la `v1.0.0-rc.9`. El análisis describe `develop`.
- **Datos de prueba.** No se crearon. Ningún caso se reprodujo en local: los que piden verificación quedan para la fase 3 (§7).
- **Datos reales.** Las fuentes de fuera del repo se leyeron sin copiar nombres, placas, empresas ni números de documentos.
- **Diseños.** Todos los datos de los diseños son inventados.

### 0.3. Cómo leer las citas

Las citas `archivo:línea` usan prefijos, y cada línea se confirmó con grep en el corte de arriba:

| Prefijo | Carpeta |
| --- | --- |
| `B/` | `Backend/wms-api/` |
| `F/` | `Frontend/wms/app/` |
| `L/` | `bodegas-legacy/modulos/` |
| `LS/` | `bodegas-legacy/` |

Una cita sin prefijo que empieza en `docs/`, `planes/` o `contexto/` es de este hub. «P-F06 D18» es la decisión D18 del plan cerrado de F06 del sprint 11, y «CHG-22» es un cambio de `qa/plan-correccion-defectos.md`.

### 0.4. Rediseños

Están en el lienzo de Claude Design [«Sprint 12 · Rediseños de la fase 2»](https://claude.ai/artifact/SiteLmwCoSxYYTw8Yjdz4C), hecho con los estilos reales de la app (`contexto/patrones-de-interfaz.md` y la v2 en `localhost:3000`).

| Página | Pantallas | Sección | Aprobación |
| --- | --- | --- | --- |
| 2.3 Bodega | Recepción física, con y sin unidades de carga, y Ejecutar salida | 2.3 | `AF-228` |
| 2.5 Inventario | Inventario en una vista, exportes, ubicaciones, móvil y bloque de levantes de CE | 2.5 | `AF-256` a `AF-258`, versión `1797721068-d003` |
| 2.6 Factura | Detalle de la factura a crédito, de contado en grupo y en el celular | 2.6 | `AF-277` a `AF-280`, versión `1797724172-aafe` |
| 2.9 Auditoría y 2.9 Indicadores | Auditoría por expediente e Indicadores del negocio, del rol Auditor | 2.9 | `AF-315`, `AF-316` y `AF-319`, versión `1797731154-3957` |

### 0.5. Índice de decisiones

| Sección | Decisiones |
| --- | --- |
| Inicio | `AF-201` (reparto) y `AF-202` (sin urgencias) |
| 2.1. Anulaciones y cobros dobles | `AF-203` a `AF-216` |
| 2.2. Báscula | `AF-217` a `AF-220` |
| 2.3. Bodega | `AF-221` a `AF-232`, y `AF-253` |
| 2.4. Comercio Exterior | `AF-233` a `AF-239` |
| 2.5. Inventario y levantes | `AF-240` a `AF-261` |
| 2.6. Facturación | `AF-262` a `AF-284` |
| 2.7. Reportes, menú y configuración | `AF-285` a `AF-289` |
| 2.8. Transversales | `AF-290` a `AF-298` |
| 2.9. Auditoría e indicadores | `AF-299` a `AF-319` |
| Cierre | `AF-320` (commit) y `AF-321` (decisiones) |

### 0.6. Contenido

1. Resumen: cada hallazgo con su problema real y sus requerimientos.
2. Análisis por sección (2.1 a 2.9).
3. Decisiones del análisis (AF-201 a AF-321).
4. Decisiones vigentes que se reabren o precisan, con el texto propuesto.
5. Pendientes abiertos.
6. Matriz de cobertura.
7. Consideraciones para la fase 3.


## 1. Resumen

Cada hallazgo de la fase 1, con su problema real (clasificación de la fase 1, §1) y los requerimientos que salen de él. El detalle está en la sección indicada.

| Hallazgo | Sección | Problema real | Requerimientos |
| --- | --- | --- | --- |
| H-201 | 2.8 | **Regla que falta**: hoy nada evita los correos repetidos cuando el reloj vuelve a empezar, ni los de «Semana sin tasa» | RQ-249, RQ-250 |
| H-202 | 2.2 | **Choca con decisión** (`DEC-080`, AF-12), y además hay un **defecto confirmado**: en inspección con carta porte, el formulario deja guardar y el backend responde 400 | RQ-211 |
| H-203 | 2.2 | **Defecto (causa probable, sin reproducir).** Se puede duplicar antes de guardar el original, y eso invierte los roles | RQ-212 |
| H-204 | 2.2 | **Cambio de alcance menor:** falta la «D» en el encabezado | RQ-213 |
| H-205 | 2.1 | **Defecto confirmado.** La política de anulación deja viva la factura de contado pagada, y anular el depósito no toca los cobros de báscula. | RQ-201, RQ-202, RQ-203, RQ-204, RQ-205, RQ-210 |
| H-206 | 2.1 | **Regla que falta.** La recepción física no bloquea ni acompaña la anulación de una entrada con pesaje | RQ-202, RQ-206 |
| H-207 | 2.1 | **Cambio de alcance menor.** Precisa `DEC-119` D19 | RQ-207 |
| H-208 | 2.8 | **Choca con decisión** (`DEC-119` D19, PI-08) | RQ-251 |
| H-209 | 2.2 | **Cambio de alcance menor:** ajusta `DEC-119` D10 | RQ-214 |
| H-210 | 2.3 | **Choca con decisión** (P-F06 D18). Además, las capas no coinciden: en la recepción la exige el formulario y no el backend | RQ-215 |
| H-211 | 2.3, 2.5 | **Regla que falta:** qué pantallas operativas muestran el dato de control interno. No se borra ni cambia el dato. En 2.5: **Regla que falta.** La ubicación no puede revelar que la mercancía quedó sobre el vehículo (`AF-251`) | RQ-216, RQ-231 |
| H-212 | 2.3, 2.5 | **Regla que falta:** qué pantallas operativas muestran el dato de control interno. No se borra ni cambia el dato. En 2.5: **Regla que falta.** La ubicación no puede revelar que la mercancía quedó sobre el vehículo (`AF-251`) | RQ-216, RQ-231 |
| H-213 | 2.3 | **Sin requerimiento** (comentario de contexto) | Sin requerimiento: comentario de contexto (`AF-201`) |
| H-214 | 2.3 | **Cambio de alcance:** rediseño de los dos modales, con el contenido y los diseños aprobados | RQ-217, RQ-218 |
| H-215 | 2.8 | **Cambio de alcance menor**: ningún plan fija el color | RQ-252 |
| H-216 | 2.5 | **Cambio de alcance.** Choca con P-F04 D42 (pestañas) y con `DEC-104` (P3 y D4) | RQ-230 |
| H-217 | 2.4 | **Regla que falta** (`C-202`): el responsable debe ser el último que editó el depósito, y hoy no se guarda quién fue | RQ-219 |
| H-218 | 2.6 | **Choca con decisión** (`DEC-084`, `DEC-124` D1) | RQ-233 |
| H-219 | 2.4 | **Choca con decisión** (PI-34, `DEC-118`): se precisa para la salida | RQ-220 |
| H-220 | 2.1 | **Defecto confirmado.** Es el mismo mecanismo de H-205, en la guía | RQ-201, RQ-202, RQ-203, RQ-204 |
| H-221 | 2.1 | **Capacitación.** Las reglas de hoy son coherentes (`AF-208`): falta explicarlas en los diálogos | RQ-208 |
| H-222 | 2.1 | **Defecto confirmado y regla que falta.** Anular el depósito no aplica a Báscula la regla de los cobros, y el operario no ve qué va a pasar | RQ-201, RQ-202, RQ-205 |
| H-223 | 2.8 | **Choca con decisión** (P-F05 D39) | RQ-253 |
| H-224 | 2.6 | **Choca con decisión** (`DEC-080` AF-33), que se amplía (`C-207`) | RQ-237 |
| H-225 | 2.4 | **Choca con decisión** (`DEC-060`, P-PDFCL D15) | RQ-221 |
| H-226 | 2.4 | **Capacitación, con verificación**: ya se pueden registrar los productos en el ingreso de inspección. Falta confirmar que la etiqueta y el saldo salen bien | RQ-222 |
| H-227 | 2.4 | **Choca con decisión** (P-F05QA D21) | RQ-223 |
| H-228 | 2.7 | **Defecto confirmado** (PI-07): la misma columna tiene dos nombres | RQ-244 |
| H-229 | 2.5 | **Regla que falta.** El número de levante se conoce en la plataforma de la DIAN antes que el resto de datos, y la v2 no deja guardarlo solo | RQ-226 |
| H-230 | 2.5 | **Regla que falta.** Esos números deben verse ya en la etiqueta y en el inventario | RQ-227 |
| H-231 | 2.5 | **Regla que falta.** El número de levante se conoce en la plataforma de la DIAN antes que el resto de datos, y la v2 no deja guardarlo solo | RQ-226 |
| H-232 | 2.5 | **Choca con decisión** (nota de `DEC-080` del 2026-11-26). Un levante parcial no hace nacionalizado al depósito; lo sabe el operario, por la DIAN | RQ-228 |
| H-233 | 2.5 | **Choca con decisión** (nota de `DEC-080` del 2026-11-26). Un levante parcial no hace nacionalizado al depósito; lo sabe el operario, por la DIAN | RQ-228 |
| H-234 | 2.5 | **Regla que falta** | RQ-229 |
| H-235 | 2.4 | **Cambio de alcance menor**; roza `DEC-111` | RQ-224 |
| H-236 | 2.1 | **Capacitación.** Las reglas de hoy son coherentes (`AF-208`): falta explicarlas en los diálogos | RQ-208 |
| H-237 | 2.8 | **Choca con decisión** (P-F06 D10, PI-08) | RQ-251 |
| H-238 | 2.4 | **Cambio de alcance menor** | RQ-225 |
| H-239 | 2.1 | **Regla que falta, que choca con decisión.** Una factura de almacenamiento anulada no tiene salida sin refacturar (`DEC-053`, `DEC-087`) | RQ-203, RQ-209 |
| H-240 | 2.6 | **Cambio de alcance menor** | RQ-239 |
| H-241 | 2.6 | **Regla que falta** (`C-206`): hoy no hay redondeo de toneladas | RQ-238 |
| H-242 | 2.6 | **Cambio de alcance menor**: el API ya lo permite y falta la pantalla | RQ-234 |
| H-243 | 2.6 | **Cambio de alcance menor** | RQ-235 |
| H-244 | 2.6 | **Defecto confirmado** | RQ-240 |
| H-245 | 2.6 | **Cambio de alcance menor** | RQ-236 |
| H-246 | 2.6 | **Choca con decisión** (`DEC-021`, que se precisa) | RQ-241 |
| H-247 | 2.6 | **Cambio de alcance menor**; el «—» antes del segundo pesaje es la regla de `DEC-122` | RQ-242 |
| H-248 | 2.1 | **Regla que falta.** No hay alerta en el detalle, y el borrador que el WMS anula solo no avisa a nadie | RQ-210 |
| H-249 | 2.8 | **Choca con decisión** (`DEC-100`, PI-08) | RQ-251 |
| H-250 | 2.6 | **Cambio de alcance menor** (rediseño) | RQ-243 |
| H-251 | 2.5 | **Cambio de alcance.** Choca con P-F04 D42 (pestañas) y con `DEC-104` (P3 y D4) | RQ-230, RQ-232 |
| H-252 | 2.7 | **Cambio de alcance menor** | RQ-245 |
| H-253 | 2.7 | **Choca con decisión** (`DEC-054`) | RQ-246 |
| H-254 | 2.7 | **Cambio de alcance menor** | RQ-247 |
| H-255 | 2.7 | **Cambio de alcance menor** | RQ-248 |
| H-256 | 2.9 | **Mejora de lo que existe y choca con decisión** (`DEC-030`, `DEC-124` D9). | RQ-254, RQ-255, RQ-256, RQ-257 |
| H-257 | 2.9 | **Funcionalidad nueva y choca con decisión** (`DEC-089`, `DEC-030`). | RQ-254, RQ-258 |

## 2. Análisis por sección

Cada sección sigue el mismo orden: a. Alcance · b. Hoy · c. Problema real · d. Reglas de negocio y validaciones · e. Impacto · f. Requerimientos · g. Pantallas · h. Decisiones · i. Pendientes.

### 2.1. Anulaciones y cobros dobles (AG-201)

#### a. Alcance

Qué pasa con lo que depende de un registro cuando se anula: el pesaje de entrada, de salida o de solo báscula, la guía, la salida, el depósito y la factura en Pendientes. Es el «análisis de los anulados» que pidió el usuario (P-05, P-19, P-20, P-29, P-31, P-40).

| Hallazgo | Tema |
|---|---|
| H-205 | La factura de una entrada anulada sigue en Pendientes y el camión se cobra otra vez (PR-201) |
| H-206 | Qué pasa al anular en Báscula y qué restricciones poner |
| H-207 | Sin menú de acciones en los registros anulados |
| H-220 | Anular una guía y emitir otra cobra dos veces |
| H-221 | ¿Se cancela la salida o solo su guía? |
| H-222 | Qué pasa al anular un depósito |
| H-236 | ¿Cuándo una salida queda «Cancelada»? |
| H-239 | «Descartar» una factura en Pendientes |
| H-248 | Alerta en el detalle de Pendientes si cambió o se anuló el origen |

H-207 se cruza con las acciones visibles (2.8, AG-203). H-248 se cruza con las notificaciones (AG-210).

#### b. Hoy

**Qué hace cada anulación en la v2 y qué hacía el legacy**

| Se anula | v2 hoy | Legacy |
|---|---|---|
| **Pesaje de entrada** (Báscula › historial › Anular; motivo de 10 a 500 caracteres, `B/Wms.Application/Weighbridge/Commands/VoidWeighing/VoidWeighingCommandValidator.cs:12-14`) | La mercancía del camión sale del depósito con un movimiento, y lo ubicado se recorta a lo que queda, empezando por lo último que se ubicó, aunque sea de otro camión (`B/Wms.Application/Weighbridge/Common/Services/WeighbridgeEntryVoider.cs:119-150`; `B/Wms.Application/Warehouse/Common/Services/WarehousePlacementService.cs:128-146`). Se borran sus unidades de carga, la entrada queda anulada y el camión pierde su vínculo con el depósito (`WeighbridgeEntryVoider.cs:152-157`). Si era el último camión, el depósito se anula (`:165-174`) | `pesaje`, `recibo` y `detallerecibo` pasan a «eliminado» con motivo, usuario e IP (`L/mod_bascula/eliminarentrada.php:68`, `:118-119`); la tabla `factura` no se toca |
| **Pesaje de salida** | La mercancía no vuelve. Una salida Completada vuelve a Confirmada. La guía y su cobro no se tocan (`B/Wms.Application/Weighbridge/Commands/VoidWeighing/VoidWeighingCommandHandler.cs:95-96`) | `eliminarsalida.php` marca la salida como eliminada (`L/mod_bascula/eliminarsalida.php:85-88`) |
| **Solo báscula** | Se descarta el servicio y se borra el vínculo del camión (`VoidWeighingCommandHandler.cs:102`) | `L/mod_bascula/eliminarsolopeso.php:86-87` |
| **Guía** (CE › Salidas › «Anular guía», o «Reabrir salida» en inspección sin guía) | Ambas llaman a `POST exits/{id}/reopen` (`F/features/exits/composables/useExitActions.ts:80-81`). La guía vigente se anula, el stock vuelve y se reserva, y la salida pasa a Borrador (`B/Wms.Application/Exits/Commands/ReopenExitCommand.cs:48-65`). Al confirmar de nuevo se emite otra guía con un cobro nuevo (`B/Wms.Application/Exits/Common/ExitGuideIssuer.cs:105-141`) | La guía no tenía cobro (`L/mod_salidas/verguia.php:208-210`) ni anulación |
| **Salida** (CE › Salidas › «Cancelar salida») | Solo en Borrador y sin pesaje de salida vigente (`B/Wms.Application/Exits/Common/ExitStateRules.cs:82-90`). Libera lo reservado y deja la salida «Cancelada», su estado final. No toca stock, guía, cobro ni Báscula. También se cancela al anular el depósito del que era toda su mercancía (`B/Wms.Application/ForeignTrade/Common/Services/WarehouseStorageCancellationService.cs:88-121`) | `eliminarsalida.php` borra los productos de la salida, la marca eliminada y crea otra salida incompleta con sus pesajes (`L/mod_salidas/eliminarsalida.php:108-121`) |
| **Depósito** (CE › detalle › Acciones › Anular) | Se bloquea con una salida Confirmada o Completada, o con un camión de ciclo abierto (`WarehouseStorageCancellationService.cs:61-86`). Cancela las salidas en Borrador, saca el stock, libera ubicaciones, cierra los períodos abiertos con sus facturas y descarta el servicio (`:88-174`). **No toca** las entradas de Báscula, sus ciclos ni sus cobros, las recepciones ni las etiquetas. «Los levantes quedan como historia» (`:176`) | `eliminaringreso.php` solo marca el ingreso (`L/mod_ingresos/eliminaringreso.php:67-77`) |
| **Factura en Pendientes** | «Anular» si no está Pagada ni Anulada y no tiene pagos (`F/features/billing/utils/invoice-action-rules.ts:85-97`). La de contado pagada pide antes «Anular pago» (`B/Wms.Application/Billing/Common/Services/InvoiceCancellationPolicy.cs:31-38`). La de báscula, guía o montacargas anulada sale de Pendientes (`B/Wms.Application/Billing/Common/Services/PendingQueues.cs:40-49`). La de almacenamiento anulada se queda como «Anulada» esperando «Refacturar» (`DEC-053`). No existe «Descartar» | Anular una `facturaciigo` borraba su número y sus fechas y devolvía el depósito a activo para facturarlo otra vez (`L/mod_facturacion/eliminarfactura.php:57`) |

**Qué pasa con la factura del origen anulado.** Las tres anulaciones con cobro (pesaje, guía y depósito) usan la misma política (`InvoiceCancellationPolicy.cs:21-24`, `:69-75`):

- **Se anula sola** solo la factura en Borrador, sin pagos y no consolidada. Es el caso del crédito. No se avisa a nadie (`VoidWeighingCommandHandler.cs:137-143` avisa solo las que quedan por revisar).
- **Queda viva** la de contado (nace Borrador con el pago verificado y pasa a Pagada), la que ya tiene N.º SIIGO y la consolidada. Facturación recibe «Revise la factura N (estado, total): el WMS no la modificó» (tipo 20, `InvoiceToReviewAfterVoid`; `InvoiceCancellationPolicy.cs:104-108`). La de contado sin N.º SIIGO sigue en Pendientes como pagada por numerar.
- El diálogo de Báscula dice «Se anulan el pesaje, la mercancía declarada por este camión y su cobro» (`F/features/weighbridge/components/WeighbridgeEntryDialogs.vue:128`), que no se cumple en contado. El resultado sí separa «Facturas anuladas» y «Para revisión de Facturación» (`F/components/app/CorrectionResultDialog.vue:81-82`), con el total de las líneas de lo anulado (`DEC-121` D11).

**Por qué se cobra dos veces (H-205, H-220).** Al registrar otra vez el camión, el WMS no cuenta la entrada anulada como anterior (`B/Wms.Application/Weighbridge/Common/Services/DuplicateEntryLookup.cs:22-24`), y el cobro solo se bloquea con un ciclo vivo del mismo servicio y camión (`B/Wms.Application/Weighbridge/Commands/Storage/ProcessPayment/ProcessStoragePaymentHandler.cs:105-115`). Con la guía pasa lo mismo: cada confirmación emite guía y cobro nuevos. Si la factura anterior era de contado, quedan dos pagadas por el mismo servicio.

**El caso de la visita tiene dos explicaciones, y el código no dice cuál fue:**

1. Báscula anuló un pesaje de contado: la factura pagada quedó viva, pero sí salió el aviso tipo 20.
2. Comercio Exterior anuló el depósito: no se tocó el cobro de báscula y no salió ningún aviso. Esto coincide con «seguía en pendiente sin ninguna notificación».

**Bloqueos de hoy al anular en Báscula (H-206)**

- Ya anulado (409).
- Tiquete en una salida no cancelada.
- Mercancía reservada o despachada.
- Levantes que ya no caben.
- Unidad de carga comprometida (`WeighbridgeEntryVoider.cs:26-117`).
- El depósito Cerrado (`B/Wms.Domain/Entities/Warehouse/WarehouseStorage.cs:420-423`).

**La recepción física no bloquea una entrada con pesaje.** La recepción sigue activa sobre la entrada anulada y aparece en Bodega › Historial (`B/Wms.Application/Warehouse/Queries/GetReceptions/GetReceptionsHandler.cs:39`). La app no tiene cómo anular una recepción. La entrada sin pesaje sí se bloquea si Bodega la recibió (`B/Wms.Application/Weighbridge/Commands/VoidEntry/VoidEntryCommandHandler.cs:39-45`, CHG-08).

**Errores que solo se arreglan anulando.** Una entrada se corrige sin anularla: Báscula mientras el depósito está en Borrador, y Comercio Exterior en cualquier estado menos Anulado (`B/Wms.Domain/Services/EntryCorrectionRules.cs:66-76`). Se corrigen el conductor, la transportadora, el país del vehículo, el documento, el manifiesto, los pesos y los productos (`B/Wms.Application/Weighbridge/Commands/Storage/CorrectEntry/EntryCorrectionCommandBase.cs:20-37`). Cuatro errores no se corrigen:

- el tipo de operación (`DEC-083`);
- la modalidad;
- la forma de pago del cobro de báscula;
- un registro que sobra.

**Filas anuladas en los historiales de Báscula (H-207).** El backend quita Editar, Repesar y Anular, pero deja «Imprimir» si hay tiquete (`B/Wms.Application/Weighbridge/Common/Services/WeighbridgeEntryView.cs:141-149`). El frontend agrega «Ver en pantalla completa» si hay ciclo (`F/features/weighbridge/components/WeighbridgeHistoryActions.vue:37`, `:50`, `:71`). El tiquete se reimprime sin marca de anulado. El legacy ocultaba los anulados a los niveles 2 y 3 (`bodegas-legacy/legacy-analysis/LEGACY_BUSINESS_RULES.md:741-747`).

**Alertas en Pendientes (H-248).** El detalle no muestra si el origen cambió o se anuló: los DTO no traen el dato (`B/Wms.Application/Billing/Common/DTOs/InvoiceTabDtos.cs:154-178`). Los cambios llegan solo como notificación: `WeighingVoided` a Comercio Exterior, `InvoiceToReviewAfterVoid`, `DepositCancelledInvoiceCancelled`, `InvoiceCancelled` y `DepositChangeAffectsInvoice` a Facturación (`B/Wms.Domain/Notifications/NotificationTypeCatalog.cs:39-41`, `:87-95`, `:108-110`). Un borrador que el WMS anula solo no avisa a nadie.

#### c. Problema real

| Hallazgo | Problema real |
|---|---|
| H-205 | **Defecto confirmado.** La política de anulación deja viva la factura de contado pagada, y anular el depósito no toca los cobros de báscula. En los dos casos el cobro nuevo duplica el anterior |
| H-206 | **Regla que falta.** La recepción física no bloquea ni acompaña la anulación de una entrada con pesaje |
| H-207 | **Cambio de alcance menor.** Precisa `DEC-119` D19 |
| H-220 | **Defecto confirmado.** Es el mismo mecanismo de H-205, en la guía |
| H-221, H-236 | **Capacitación.** Las reglas de hoy son coherentes (`AF-208`): falta explicarlas en los diálogos |
| H-222 | **Defecto confirmado y regla que falta.** Anular el depósito no aplica a Báscula la regla de los cobros, y el operario no ve qué va a pasar |
| H-239 | **Regla que falta, que choca con decisión.** Una factura de almacenamiento anulada no tiene salida sin refacturar (`DEC-053`, `DEC-087`) |
| H-248 | **Regla que falta.** No hay alerta en el detalle, y el borrador que el WMS anula solo no avisa a nadie |

#### d. Reglas de negocio y validaciones

1. **Factura sin N.º SIIGO (`AF-203`).** Anular el origen anula su factura no consolidada sin N.º SIIGO, esté en Borrador o pagada de contado. Si tiene pago, el pago también se anula. El cobro nuevo del camión o de la guía se paga con el dinero ya recibido. El WMS lo informa en el diálogo y avisa a Facturación. Vale para el pesaje de entrada, de salida y de solo báscula, la guía y el depósito. Así queda un solo cobro vivo por servicio.
2. **Factura con N.º SIIGO o consolidada (`AF-204`).** El WMS no la anula sola.
   - Antes de confirmar, el operario que anula el origen ve qué facturas quedan para revisión.
   - Facturación recibe un aviso.
   - La factura pasa a Pendientes con una alerta clara de la anulación del origen.
   - Facturación puede anularla desde allí.
   - Si Facturación decide que el cobro sigue siendo válido, la marca como revisada con un motivo obligatorio (`AF-213`). Sale de Pendientes y la alerta queda en su historial.
3. **Anular en un paso (`AF-206`, `AF-211`).** Facturación anula la factura y sus pagos en un solo paso.
   - Con N.º SIIGO, el WMS pide el número de la nota crédito de SIIGO, obligatorio, y lo guarda en el historial de la factura.
   - La de contado sin N.º SIIGO se anula con su pago sin nota crédito.
   - Reemplaza, para estos casos, la regla de anular antes el pago (CHG-22).
4. **Consolidada anulada (`AF-207`).** Al anular una factura consolidada (unida a crédito o grupo de contado), los cobros de las operaciones que siguen vivas vuelven a Pendientes como borradores. El de la operación anulada no vuelve.
5. **Anular el depósito (`AF-205`).** Anular un depósito anula también sus entradas de Báscula y aplica a sus cobros las reglas 1 a 3, con los mismos avisos. Antes de confirmar, el diálogo dice todo lo que va a pasar: entradas, recepciones, salidas en Borrador, stock y facturas.
6. **Entrada ya recibida (`AF-209`, `AF-214`, `AF-215`).** Anular una entrada que Bodega ya recibió también anula su recepción, tenga o no pesaje. Para la entrada sin pesaje, reemplaza el bloqueo de CHG-08.
   - El diálogo lo advierte antes de confirmar.
   - Se liberan las ubicaciones de esa recepción, no las de otro camión.
   - Bodega recibe un aviso.
   - La recepción anulada se conserva con su motivo, su usuario y su fecha.
   - Si el camión se registra otra vez, Bodega lo recibe de nuevo.
   - El cobro del montacargas usado en esa recepción se conserva, porque el servicio se prestó, y lleva la alerta «la recepción se anuló» (regla 10).
7. **Filas anuladas (`AF-210`).** En los historiales de Báscula (Entradas, Salidas y Solo báscula), una fila anulada no tiene menú ⋮, haya o no tiquete. El motivo en rojo y el detalle se ven al expandir la fila.
8. **Salida y guía (`AF-208`).** Se conservan las dos acciones:
   - «Anular guía» devuelve la salida a Borrador para corregirla y emitir otra.
   - «Cancelar salida», solo en Borrador, la deja Cancelada.

   Para cancelar una confirmada, primero se anula la guía. Los diálogos dicen qué pasa con el stock, la guía y su cobro, según las reglas 1 y 2.
9. **«Descartar» (`AF-211`).** Solo para una factura de almacenamiento anulada y sin refacturar. Pide un motivo obligatorio, la saca de Pendientes, deja el período sin cobro y queda en la auditoría. Las demás siguen con «Anular», que ya las saca de Pendientes.
10. **Alertas (`AF-212`).** El detalle de la factura en Pendientes muestra una alerta cuando su origen se anuló o cuando cambió algo que mueve el valor o el destinatario:
    - el peso, corregido o repesado;
    - el cliente, el tipo o el «Facturar a» del depósito;
    - la forma de pago de la guía;
    - la recepción del montacargas, si se anuló (`AF-215`).

    La alerta dice qué cambió, quién, cuándo y con qué motivo, y enlaza al origen. Facturación también recibe un aviso cuando el WMS anula solo un borrador.
11. **Validaciones que se conservan.** Anular sigue pidiendo motivo, de 10 a 500 caracteres (`DEC-124` D7). Ningún registro anulado se borra: queda con motivo, usuario y fecha.

```mermaid
flowchart TD
    A["Se anula el origen: pesaje, guía o depósito"] --> B{"¿La factura es consolidada<br/>o tiene N.º SIIGO?"}
    B -- "No" --> C["El WMS la anula, con su pago si es de contado,<br/>y avisa a Facturación (AF-203)"]
    B -- "Sí" --> D["Queda viva: el diálogo lo informa, aviso a Facturación<br/>y pasa a Pendientes con alerta (AF-204)"]
    D --> E["Facturación la anula en un paso, con sus pagos;<br/>con N.º SIIGO pide la nota crédito (AF-206)"]
    D --> J["O la marca como revisada con motivo:<br/>sale de Pendientes y sigue vigente (AF-213)"]
    E --> F{"¿Era consolidada?"}
    F -- "Sí" --> G["Los cobros de las operaciones vivas<br/>vuelven a Pendientes como borradores (AF-207)"]
    F -- "No" --> H["Sale de Pendientes"]
    C --> I["El cobro nuevo del camión o de la guía<br/>es el único vivo"]
```

#### e. Impacto

- **Módulos.**
  - **Báscula:** diálogo de anular e historiales.
  - **Bodega:** la recepción pasa a tener un estado «Anulada» y se ve en su historial.
  - **Comercio Exterior:** anular un depósito, «Anular guía» y «Cancelar salida».
  - **Facturación:** Pendientes recibe facturas con N.º SIIGO cuyo origen se anuló, más la alerta, «Marcar como revisada», «Descartar» y anular en un paso con la nota crédito. Facturas muestra la nota crédito en el historial.
  - **Notificaciones:** aviso cuando el WMS anula solo un borrador y aviso a Bodega cuando se anula una recepción.
- **Datos en staging (`DEC-106`, datos simulados).** Pueden quedar facturas de contado pagadas cuyo origen ya se anuló, recepciones activas sobre entradas anuladas y cobros de báscula de depósitos anulados. La fase 3 decide si se corrigen (§7).
- **Decisiones vigentes** (detalle en §4):
  - `DEC-121` D11: la política de anulación «no cambia» y ahora cambia, por `AF-203`.
  - `DEC-121` D12: anular un depósito «sin cambio» y ahora cambia, por `AF-205`.
  - `DEC-053`: se precisa con «Descartar».
  - `DEC-087`, `DEC-088` y `DEC-102`: Pendientes recibe facturas con N.º SIIGO por revisar.
  - `DEC-119` D19: se precisa con las filas anuladas sin menú.
  - CHG-22 (`docs/qa/plan-correccion-defectos.md`): se anula en un paso.
  - CHG-08: la entrada sin pesaje ya recibida deja de bloquearse y se anula con su recepción (`AF-214`).
  - No cambian `DEC-083`, `DEC-124` D7, P-F06 D15 ni la respuesta del 2026-11-30 (opción A: las anuladas de otros servicios no entran a Pendientes).
- **Reportes y PDF.**
  - El tiquete anulado ya no se reimprime.
  - Los reportes de facturación deben seguir tratando como anulada la factura anulada en un paso. La fase 3 revisa «Cobros por servicio», «Facturación anual» y el reporte diario de báscula.
- **Roles (`DEC-005`, `DEC-030`).** No hay permisos nuevos. Báscula y Comercio Exterior, al anular una entrada, anulan también la recepción de Bodega, y Bodega recibe el aviso. Facturación anula y descarta. Administración conserva todo.
- **DIAN.**
  - La factura legal es la de SIIGO. Con N.º SIIGO, anularla es emitir una nota crédito en SIIGO, y el WMS solo guarda su número (`AF-206`), como control interno.
  - Como depósito habilitado, los registros anulados (pesaje, recepción y movimientos de inventario) se conservan con su motivo y no se borran, igual que el legacy marcaba «eliminado».
  - Pendiente para el cliente: confirmar que conservar la recepción anulada, sin borrarla, cumple lo que pide la DIAN (§5).

#### f. Requerimientos

**RQ-201 — Anular el origen anula su factura sin N.º SIIGO, también la de contado pagada** (H-205, H-220, H-222, PR-201; `AF-203`)
- Al anular un pesaje (entrada, salida o solo báscula), una guía o un depósito cuya factura no es consolidada ni tiene N.º SIIGO, la factura queda Anulada. Si es de contado pagada, su pago queda anulado.
- El resultado de la anulación la lista en «Facturas anuladas» con número, estado anterior y total, y Facturación recibe un aviso con el origen.
- Después de anular y registrar de nuevo el mismo camión, o de emitir la guía nueva, Pendientes muestra un solo cobro vivo de ese servicio.
- Un borrador a crédito se sigue anulando como hoy y ahora también avisa (RQ-210).

**RQ-202 — Factura con N.º SIIGO o consolidada: informar, avisar y llevarla a Pendientes** (H-205, H-206, H-220, H-222; `AF-204`, `AF-213`)
- Antes de confirmar la anulación del origen, el diálogo lista las facturas que se anulan y las que quedan para revisión, con número, estado y total. El texto «…y su cobro» deja de afirmar lo que no pasa.
- Facturación recibe el aviso «Revise la factura…» como hoy.
- La factura aparece en Pendientes, en la pestaña de su servicio, aunque tenga N.º SIIGO. Su detalle muestra una alerta con el origen anulado (RQ-210).
- Desde ese detalle, Facturación puede anularla (RQ-203) o marcarla como revisada con un motivo obligatorio (`AF-213`). Si la marca como revisada, sale de Pendientes, sigue vigente y la alerta queda en su historial.

**RQ-203 — Anular en un paso, con la nota crédito si tiene N.º SIIGO** (H-205, H-220, H-239; `AF-206`, `AF-211`)
- «Anular» en una factura con pagos recibidos o verificados anula la factura y sus pagos en una sola acción, sin pasar antes por «Anular pago».
- Con N.º SIIGO, el diálogo pide el N.º de la nota crédito de SIIGO, obligatorio, y lo guarda. El historial de la factura lo muestra.
- Una de contado sin N.º SIIGO se anula con su pago sin pedir nota crédito.
- El motivo sigue siendo obligatorio.

**RQ-204 — Consolidada anulada: los cobros vivos vuelven a Pendientes** (H-205, H-220; `AF-207`)
- Al anular una factura unida a crédito o un grupo de contado, cada cobro de una operación no anulada vuelve a Pendientes como borrador de su servicio, listo para «Facturar» o «Consolidar facturas».
- El cobro de la operación anulada no vuelve.
- Ningún cobro queda sin factura ni duplicado.

**RQ-205 — Anular un depósito aplica la regla de Báscula y lo explica antes** (H-222, H-205; `AF-205`)
- Al anular un depósito en Comercio Exterior se anulan sus entradas de Báscula (y sus recepciones, RQ-206), y a sus cobros de báscula se les aplican RQ-201 y RQ-202.
- Antes de confirmar, el diálogo lista lo que va a pasar:
  - las entradas de Báscula que se anulan;
  - las recepciones;
  - las salidas en Borrador que se cancelan;
  - el stock que sale;
  - las facturas que se anulan y las que quedan para revisión.
- Después, el resultado muestra lo mismo que el de Báscula (anuladas y por revisar), no solo un mensaje.

**RQ-206 — Anular una entrada ya recibida anula su recepción** (H-206; `AF-209`, `AF-214`, `AF-215`)
- Si la entrada, con pesaje o sin él (recepción directa), tiene una recepción física activa, el diálogo de anular lo advierte con la fecha de la recepción y el depósito. Ya no se bloquea (CHG-08).
- Al confirmar, la recepción queda Anulada con el motivo, el usuario y la fecha. Se liberan las ubicaciones de esa recepción y no las de otros camiones.
- Bodega recibe un aviso.
- En Bodega › Recepciones › Historial y en Trazabilidad, la recepción sale como Anulada.
- Si el camión se registra otra vez, su entrada nueva aparece en Bodega por recibir.
- El cobro del montacargas de esa recepción sigue vigente, con la alerta de RQ-210.

**RQ-207 — Filas anuladas sin menú en los historiales de Báscula** (H-207; `AF-210`)
- En Entradas, Salidas y Solo báscula, una fila anulada no muestra ⋮, tenga o no tiquete.
- Al expandirla se ve el motivo en rojo y el detalle (`DEC-119` D19).
- No hay forma de reimprimir el tiquete de un pesaje anulado.

**RQ-208 — Diálogos de «Anular guía» y «Cancelar salida» que explican el efecto** (H-221, H-236; `AF-208`)
- «Anular guía» dice que la salida vuelve a Borrador, que el stock vuelve al depósito y qué pasa con el cobro de la guía (RQ-201 o RQ-202).
- «Cancelar salida» dice que la salida no se hará, que se libera lo reservado y que es el estado final.
- En una salida Confirmada, la ayuda indica que primero se anula la guía.

**RQ-209 — «Descartar» una factura de almacenamiento anulada** (H-239; `AF-211`)
- Una factura de almacenamiento Anulada y sin refacturar muestra «Descartar» en Pendientes.
- «Descartar» pide un motivo obligatorio. Al confirmar, la factura sale de Pendientes y el período queda sin cobro.
- Si el depósito no tiene otro motivo para seguir en Pendientes, sale de la lista.
- La acción queda en la auditoría con su motivo.
- Las facturas de báscula, guía y montacargas no tienen «Descartar»: siguen con «Anular» (RQ-203).

**RQ-210 — Alerta en el detalle por anulación o cambio del origen, y aviso por el borrador anulado solo** (H-248, H-205; `AF-204`, `AF-212`, `AF-215`)
- El detalle de Pendientes muestra una alerta cuando el origen de la factura se anuló o cuando cambió alguno de estos datos:
  - el peso, corregido o repesado;
  - el cliente, el tipo o el «Facturar a» del depósito;
  - la forma de pago de la guía;
  - la recepción del montacargas, si se anuló.
- La alerta dice qué cambió, quién, cuándo y con qué motivo, y enlaza al origen.
- Cuando el WMS anula solo un borrador, Facturación recibe un aviso con el número, el total y el origen.

#### g. Pantallas

Ninguna de estas pantallas está en AG-206, así que no requieren diseño previo. Los cambios son:

| Pantalla | Cambio | RQ |
|---|---|---|
| Báscula › historial › Anular | Antes de confirmar: facturas que se anulan y las que quedan para revisión, y la recepción si existe | RQ-201, RQ-202, RQ-206 |
| Báscula › historiales (Entradas, Salidas, Solo báscula) | Fila anulada sin ⋮ | RQ-207 |
| Comercio Exterior › detalle del depósito › Anular | Lista de lo que pasa, antes y después | RQ-205 |
| Comercio Exterior › Salidas › Anular guía, Cancelar salida | Textos que explican el efecto | RQ-208 |
| Bodega › Recepciones › Historial | Estado «Anulada» | RQ-206 |
| Facturación › Pendientes › detalle | Alerta del origen; «Anular» en un paso (con la nota crédito si tiene N.º SIIGO); «Marcar como revisada»; «Descartar» en almacenamiento | RQ-202, RQ-203, RQ-209, RQ-210 |
| Facturación › Facturas › página de la factura | La nota crédito en el historial | RQ-203 |

#### h. Decisiones

`AF-203` a `AF-216` (sección 3). La sección se aprobó el 2026-12-19 (`AF-216`).

#### i. Pendientes

Para el cliente: que la DIAN acepte conservar la recepción anulada sin borrarla (§5). Lo demás quedó resuelto con `AF-213` a `AF-215`.

### 2.2. Báscula

#### a. Alcance

| Hallazgo | Tema |
|---|---|
| H-202 | Manifiesto opcional en exportación e inspección física (choca con `DEC-080`, AF-12) |
| H-203 | La cola abre el original al elegir la duplicada «En atención» (AG-208) |
| H-204 | La «D» junto a la placa en el encabezado de una entrada duplicada (AG-208) |
| H-209 | Columna «Mercancía» de la cola con un máximo de dos líneas |

H-205 a H-207 (anular en Báscula) están en 2.1. H-208 (acciones visibles en los historiales) está en 2.8.

#### b. Hoy

**H-202: manifiesto.** El número y el peso del manifiesto se piden solo con carta porte, en toda modalidad (`DEC-080`, AF-12). Las capas no aplican la regla igual:

| Capa | Qué hace | Cita |
|---|---|---|
| Validador | Número y peso opcionales; el tipo y el número del documento son obligatorios salvo en inspección | `B/Wms.Application/Weighbridge/Commands/Storage/Initiate/InitiateStorageWeighingValidator.cs:40-44`, `:122-129` |
| Registro (backend) | Con tipo `CARTA-PORTE`, los exige sin mirar la modalidad: 400 «El número y el peso del manifiesto son obligatorios con carta porte.» | `B/Wms.Application/Weighbridge/Commands/Storage/Initiate/InitiateStorageWeighingHandler.cs:112-115` |
| Corrección de la entrada | La misma regla | `B/Wms.Application/Weighbridge/Common/Services/EntryCorrectionService.cs:168-170` |
| Confirmación en Comercio Exterior | Los exige en todo camión con carta porte, en cualquier modalidad | `B/Wms.Application/ForeignTrade/Common/Services/DepositConfirmationRequirements.cs:124-133` |
| Formulario de Báscula | Revisa el manifiesto solo fuera de inspección | `F/features/weighbridge/utils/registration-form.ts:129-136`; asterisco en `F/features/weighbridge/components/RegistrationEntrySection.vue:218` |
| «P. Manifiesto» | Muestra el asterisco con carta porte, también en inspección | `F/features/weighbridge/components/RegistrationWeights.vue:89`, `:104` |

En inspección con carta porte, el operario guarda sin el manifiesto y el backend responde 400. El legacy guardaba `nro_manifiestoemp` y `peso_manifiesto` tal como llegaban, sin exigirlos (`L/mod_bascula/registrarentradabascula.php:113-126`).

**H-203: duplicadas en la cola.**
- La fila de la cola se identifica por depósito o servicio (`F/features/weighbridge/utils/queue-display.ts:51-65`). Al hacer clic se envía solo el servicio y el paso, nunca la entrada (`:154-160`). La página toma la primera fila con ese camión y ese servicio (`F/pages/operations/weighbridge/process/[entryLogId].vue:158`).
- En el panel «Camiones en cola», las filas del grupo «En atención» no se pueden elegir (`F/features/weighbridge/components/WeighbridgeQueuePanel.vue:136-145`).
- «Duplicar entrada» no exige que el original esté guardado: basta el tipo Entrada y las secciones del camión completas (`F/pages/operations/weighbridge/process/[entryLogId].vue:328`, `:576-579`; `B/Wms.Application/Weighbridge/Common/Services/PendingDuplicateRules.cs:19-26`).
- El backend decide cuál es la duplicada al guardar: es duplicada si el camión ya tiene otra entrada viva (`InitiateStorageWeighingHandler.cs:195`), y solo así consume la pendiente (`:469-470`).
- **Causa probable, no reproducida:** si el operario guarda primero la duplicada, el backend la registra como original (sin «D», con cobro) y la página del original queda como duplicada. La cola muestra los roles invertidos y abre el registro que el sistema tiene por original.

**H-204: la «D».** La «D» aparece en estos lugares:
- la cola (`F/pages/operations/weighbridge/index.vue:143`);
- el panel (`WeighbridgeQueuePanel.vue:142`, `:156`), pero no en la fila «Entrada sin guardar» de `?duplicar=1` (`:130`);
- Historial › Entradas (`F/pages/operations/weighbridge/history/index.vue:123`);
- Facturación (`F/features/billing/components/InvoiceServiceBlock.vue:48`).

El encabezado del proceso pinta solo la placa, sin el dato de duplicada (`F/features/weighbridge/components/WeighbridgeProcessHeader.vue:138-144`; `F/pages/operations/weighbridge/process/[entryLogId].vue:769`).

**H-209: columna «Mercancía».**
- La cola recibe solo la primera línea, con su peso, cuántas más hay y su cantidad (`B/Wms.Application/Weighbridge/Queries/GetWeighbridgeQueue/GetWeighbridgeQueueHandler.cs:209-218`).
- La celda pinta «Producto (Embalaje · kg) +n» y debajo «Cantidad: n» de esa línea (`queue-display.ts:68-80`; `DEC-119` D10). Las demás líneas no se ven y no hay popup.
- El panel usa el mismo texto (`WeighbridgeQueuePanel.vue:66-67`).

#### c. Problema real

| Hallazgo | Problema real |
|---|---|
| H-202 | **Choca con decisión** (`DEC-080`, AF-12), y además hay un **defecto confirmado**: en inspección con carta porte, el formulario deja guardar y el backend responde 400 |
| H-203 | **Defecto (causa probable, sin reproducir).** Se puede duplicar antes de guardar el original, y eso invierte los roles |
| H-204 | **Cambio de alcance menor:** falta la «D» en el encabezado |
| H-209 | **Cambio de alcance menor:** ajusta `DEC-119` D10 |

#### d. Reglas de negocio y validaciones

1. **Manifiesto (`AF-217`).** En exportación e inspección, el número y el peso del manifiesto son opcionales con cualquier documento: al registrar, al corregir la entrada y al confirmar el depósito en Comercio Exterior. En importación sigue AF-12: son obligatorios con carta porte. El formulario muestra el asterisco solo cuando el dato es obligatorio.
2. **Duplicar (`AF-218`).** «Duplicar entrada» se habilita solo cuando el original ya está guardado. La entrada creada con «Duplicar» es siempre la duplicada («D»).
3. **Abrir desde la cola.** Cada fila de la cola y del panel abre exactamente su registro: la entrada guardada que representa o la duplicada pendiente.
4. **La «D».** Una entrada duplicada lleva la «D» junto a la placa también en el encabezado del proceso y en la fila «Entrada sin guardar» del panel.
5. **Mercancía (`AF-219`).** La celda muestra hasta dos mercancías, cada una con su producto, su embalaje y su cantidad. Si hay más, «+n más» abre un popup con todas las líneas: producto, embalaje, cantidad y peso. Vale para la cola y para el panel «Camiones en cola».

#### e. Impacto

- **Módulos.**
  - Báscula: el registro, la corrección, la cola y el panel.
  - Comercio Exterior: confirmar el depósito ya no exige el manifiesto en exportación e inspección.
- **Reportes y PDF.**
  - El diario de ingresos y el tiquete pueden salir sin número ni peso de manifiesto en exportación e inspección.
  - Con `C-205`, el diario de ingresos ya no lleva pesos (2.7).
  - El tiquete de entrada imprime los pesos según `DEC-120`.
- **Datos en staging.** Sin cambios: la regla solo deja de exigir el dato.
- **Decisiones vigentes.**
  - `DEC-080` (AF-12) se precisa por modalidad.
  - `DEC-119` D10 se ajusta: de una línea a dos, con popup.
  - `DEC-083` y P-F03QA D7–D11 no cambian.
- **Roles.** Sin cambio. Báscula registra y corrige, y Comercio Exterior confirma.
- **DIAN.** Falta saber si la DIAN exige el número de manifiesto en el ingreso de exportación. Lo confirma el cliente (§5). Si lo exige, la regla 1 vuelve a ser obligatoria en exportación.

#### f. Requerimientos

**RQ-211 — Manifiesto opcional en exportación e inspección** (H-202; `AF-217`)
- En exportación o inspección, con cualquier documento (carta porte incluida), una entrada se guarda sin el número y el peso del manifiesto. Lo mismo vale al corregirla y al confirmar el depósito en Comercio Exterior.
- En importación con carta porte, sin el número o sin el peso, el sistema sigue respondiendo «El número y el peso del manifiesto son obligatorios con carta porte.».
- El asterisco de «N.º de manifiesto» y de «P. Manifiesto» aparece solo cuando el dato es obligatorio.
- En inspección con carta porte ya no hay 400 al guardar.

**RQ-212 — Duplicar solo con el original guardado, y abrir el registro elegido** (H-203; `AF-218`)
- Mientras el original no esté guardado, «Duplicar entrada» está deshabilitado y su ayuda explica por qué.
- La entrada creada con «Duplicar» queda como duplicada, con «D», y la original sin «D».
- Al elegir en la cola o en el panel una fila (original, duplicada guardada o duplicada pendiente), se abre ese registro y no otro.

**RQ-213 — «D» en el encabezado de la duplicada** (H-204)
- El encabezado del proceso de una entrada duplicada, guardada o pendiente, muestra la «D» junto a la placa, igual que la cola.
- La fila «Entrada sin guardar» del panel también la muestra.

**RQ-214 — «Mercancía» con dos líneas y popup** (H-209; `AF-219`)
- Con una o dos mercancías, la celda las muestra todas, cada una con su producto, su embalaje y su cantidad.
- Con tres o más, muestra las dos primeras y «+n más». Al hacer clic se abre un popup con todas las líneas: producto, embalaje, cantidad y peso.
- El panel «Camiones en cola» muestra lo mismo.

#### g. Pantallas

| Pantalla | Cambio | RQ |
|---|---|---|
| Báscula › proceso › Registro | Asterisco del manifiesto según la modalidad; «Duplicar entrada» habilitado solo con el original guardado; «D» en el encabezado | RQ-211, RQ-212, RQ-213 |
| Báscula › cola (`/operations/weighbridge`) y panel «Camiones en cola» | Abrir la fila elegida; «Mercancía» en dos líneas con popup | RQ-212, RQ-214 |
| Comercio Exterior › detalle › Confirmar | No exige el manifiesto en exportación e inspección | RQ-211 |

No requieren diseño previo.

#### h. Decisiones

`AF-217` a `AF-220` (sección 3). La sección se aprobó el 2026-12-19 (`AF-220`).

#### i. Pendientes

- Para el cliente: si la DIAN exige el número de manifiesto en el ingreso de exportación (§5).
- Para la fase 3: reproducir H-203 en local para confirmar la causa antes de corregirla (§7).

### 2.3. Bodega

#### a. Alcance

| Hallazgo | Tema |
|---|---|
| H-210 | Firma del conductor opcional en Recepción física y en Ejecutar salida (choca con P-F06 D18) |
| H-211 | La ficha del QR no debe mostrar que la mercancía quedó sobre el vehículo |
| H-212 | Ocultar «Sobre vehículo» en los historiales de Bodega: es control interno |
| H-213 | Un descargue puede tardar hasta una semana (comentario) |
| H-214 | Recepción física y Ejecutar salida, demasiado cargados (PR-204, RV-201, RV-202) |

H-215 (color del botón de montacargas) está en 2.8. El nuevo nombre de la ubicación del sistema (`PATIO-V`) y lo que muestran los inventarios se deciden en 2.5.

#### b. Hoy

**H-210: firma del conductor.**

| Pantalla | v2 | Legacy |
|---|---|---|
| Recepción física | El formulario la exige: «La firma del conductor es requerida.» (`F/features/warehouse/utils/reception-form.ts:17`, `:113`), con asterisco en `F/features/warehouse/components/ReceptionDialog.vue:330`. El backend la acepta vacía y guarda `null` (`B/Wms.Application/Warehouse/Commands/Reception/CreateReceptionCommandHandler.cs:166`) | No había firma digital. El acta de observaciones impresa trae líneas para la firma del conductor, de bodega cubierta y del jefe de bodega (`L/mod_bodegas/imprimirobservacion.php:165-167`) |
| Recepción directa (sin pesaje) | El formulario la exige (`reception-form.ts:201`; asterisco en `F/pages/warehouse/receptions/direct/[entryLogId].vue:348`). El backend la acepta vacía (`B/Wms.Application/Warehouse/Commands/Reception/CreateReceptionWithoutWeighbridgeCommandHandler.cs:170`) | Igual que arriba |
| Ejecutar salida | La exigen el formulario (`F/features/exits/utils/exit-loading.ts:100`; `F/features/exits/contracts/exit.ts:160`; asterisco en `F/features/exits/components/ExitLoadingDialog.vue:291`) y el backend: 400 «La firma del conductor es obligatoria.» (`B/Wms.Application/Exits/Commands/RegisterExitLoadingCommand.cs:56-57`). Es la regla de P-F06 D18 | La guía impresa trae «Firma Entrega» y la firma del conductor o del importador (`L/mod_salidas/verguia.php:785-794`), y la autorización de cargue, «Firma Atoriza» y «Firma Entrega» (`L/mod_salidas/autorizarcargue.php:610-612`) |

Después de guardar:
- El detalle de la recepción muestra la firma en «Firma y fotos». Sin firma ni fotos, dice «Sin firma ni fotos.» (`F/features/warehouse/components/ReceptionDetail.vue:122-133`).
- La trazabilidad dice «n fotos · firmado» o «sin firma», pero sin fotos ni firma solo muestra «—» (`F/features/traceability/utils/truck-file.ts:218-222`). El backend arma el dato desde la firma guardada (`B/Wms.Application/Traceability/GetTraceabilityTruck.cs:300`).
- El detalle de la salida no muestra la firma (`F/features/exits/components/ExitDetail.vue`).

**H-211 y H-212: «Sobre vehículo».**

El dato es `WarehouseStorageEntry.StaysOnVehicle` (`B/Wms.Domain/Entities/Warehouse/WarehouseStorageEntry.cs:38`). Al recibir, la mercancía va a la ubicación del sistema `SOBRE-VEHICULO` (`B/Wms.Domain/Entities/Warehouse/WarehouseLocation.cs:9-10`). Facturación lo usa en la fórmula «Descargada o sobre vehículo» de `DEC-081` (`B/Wms.Application/Billing/Calculators/UnloadedOrOnVehicleFormulaCalculator.cs:43-53`). Comercio Exterior lo puede cambiar después de la recepción, y eso recalcula la factura (`B/Wms.Application/ForeignTrade/Commands/SetEntryStaysOnVehicle/SetEntryStaysOnVehicleCommandHandler.cs:49`).

| Dónde se ve | Qué muestra | Quién lo ve |
|---|---|---|
| Ficha del QR (`/deposito/{n}`) | En «Ubicaciones», el código de cada ubicación con su cantidad, `SOBRE-VEHICULO` incluido (`B/Wms.Application/Warehouse/Queries/GetDepositSheet/GetDepositSheetHandler.cs:275-286`; `F/features/warehouse/components/deposit-sheet/DepositSheetPlacements.vue:23-25`) | Los seis roles (`F/pages/deposito/[numero].vue:31`) |
| Bodega › Recepción › Historial | La etiqueta «Sobre vehículo» en la fila (`F/pages/warehouse/receptions/history.vue:128`). El detalle dice «Queda sobre el vehículo» y marca la ubicación (`ReceptionDetail.vue:39-40`, `:94`) | Administración y Bodega |
| Bodega › Inventario | El código en la columna «Ubicación» (`F/pages/warehouse/inventory/index.vue:79`, `:285`) | Administración y Bodega |
| Comercio Exterior › detalle del depósito, etapa Bodega | El interruptor «Queda sobre el vehículo» (`F/features/foreign-trade/components/DepositWarehouseStage.vue:138-147`). Solo Administración y Comercio Exterior lo cambian (`:62-63`) | Administración y Comercio Exterior |
| Reporte Inventario general | El código de ubicación (`B/Wms.Application/Reports/Queries/GetGeneralInventory/GetGeneralInventoryHandler.cs:138-141`) | Administración, Comercio Exterior, Bodega y Facturación |
| PDF y etiquetas | No lo muestran | — |

El legacy no tenía una ubicación «sobre vehículo». El acta de observaciones tenía la casilla «Descargada» (`L/mod_bodegas/registrarobservaciones.php:306`), que guardaba la cantidad descargada o cero (`:95-102`). El acta impresa decía «Descargar?: SI n» (`L/mod_bodegas/imprimirobservacion.php:151`).

**H-214: los dos modales.**

| Modal | Qué muestra hoy |
|---|---|
| Recepción física (`ReceptionDialog.vue`) | <ul><li>**Encabezado:** «Pendiente», el reloj, la placa, la hora del pesaje y el depósito (`:204-213`).</li><li>**«Información del depósito y manifiesto»:** conductor, transportadora, lo declarado en el manifiesto, el peso físico neto y el stock (`:221-246`), y «Tipo de vehículo» (`:247-260`).</li><li>**«1 · Productos descargados a bodega»:** con unidades de carga, una casilla «Recibida completa» por unidad, todas obligatorias (`:275-284`; `reception-form.ts:101-103`). Sin ellas, el interruptor «Queda sobre el vehículo» (`:288-294`) y por producto la cantidad, precargada con lo declarado (`reception-form.ts:84-92`), y la ubicación, obligatoria salvo sobre el vehículo, con «Capacidad» debajo (`F/features/warehouse/components/ReceptionProductRows.vue:56-94`, `:123`; `reception-form.ts:104-110`). Al final, «Observaciones de la carga» y «Cuadrilla de descargue» (`:306-322`).</li><li>**«2 · Firma del conductor»** y **«3 · Fotos de la mercancía».**</li><li>**Pie:** «Total a recibir» y «Completar recepción», que valida al pulsar (`:353`).</li></ul> |
| Ejecutar salida (`ExitLoadingDialog.vue`) | <ul><li>**Encabezado:** «Listo para despacho» y el número de la salida (`:152-164`).</li><li>**Columna izquierda:** el aviso de la guía vigente con «Ver guía» (o el de inspección, o el error), el aviso de lo ubicado, «Información de la orden» con cliente, vehículo y conductor (`:207-225`), y «Ítems a cargar», con la cantidad cargada vacía y «Cargar todo» (`:226-250`).</li><li>**Columna derecha:** cuadrilla, observaciones, firma y fotos.</li><li>**Pie:** «Total a despachar» y «Ejecutar salida», deshabilitado solo sin guía vigente (`:114`, `:325`).</li></ul> |

En el legacy, la recepción se hacía en pantallas separadas: el acta de observaciones (`L/mod_bodegas/registrarobservaciones.php`) y la asignación a la bodega (`L/mod_bodegas/asignarbodegaproducto.php`).

**H-213:** solo es un comentario de contexto. Se tiene en cuenta en las alertas de atraso (H-201, en 2.8) y en «Sobre vehículo».

#### c. Problema real

| Hallazgo | Problema real |
|---|---|
| H-210 | **Choca con decisión** (P-F06 D18). Además, las capas no coinciden: en la recepción la exige el formulario y no el backend |
| H-211, H-212 | **Regla que falta:** qué pantallas operativas muestran el dato de control interno. No se borra ni cambia el dato |
| H-213 | **Sin requerimiento** (comentario de contexto) |
| H-214 | **Cambio de alcance:** rediseño de los dos modales, con el contenido y los diseños aprobados |

#### d. Reglas de negocio y validaciones

1. **Firma (`AF-221`, `AF-231`).** La firma del conductor es opcional en Recepción física, en la recepción directa (sin pesaje) y en Ejecutar salida, en el formulario y en el backend. Si no se captura, el registro dice que no se hizo firmar: el detalle de la recepción, el detalle de la salida y la trazabilidad dicen «Sin firma».
2. **«Sobre vehículo» (`AF-222`, `AF-253`).** Las pantallas operativas de Bodega no muestran que la mercancía quedó sobre el vehículo: la fila del historial de recepciones va sin la etiqueta.

   La ubicación del sistema pasa a llamarse `PATIO-V` (2.5, `AF-251`, `AF-252`). La ficha del QR la lista como cualquier otra ubicación (`AF-253`). La marca «Queda sobre el vehículo» no cambia y se sigue viendo en el detalle de la recepción, en Comercio Exterior y en Facturación.
3. **Presentación (`AF-223`).** Cada modal es una sola vista con dos pasos numerados: 1 «¿Qué se descargó?» o «¿Qué se cargó?», y 2 «Evidencias». Observación y cuadrilla van plegadas como opcionales. El pie lleva «Cancelar», lo que falta y la acción.
4. **Recepción física (`AF-224`, `AF-225`, `AF-230`).**
   - **Encabezado:** la placa grande, el reloj de espera, y conductor · transportadora · peso neto · depósito.
   - **Paso 1:** el tipo de vehículo (opcional), el interruptor de sobre vehículo y una tarjeta por producto. Cada tarjeta lleva el N.º y el nombre, el embalaje, lo declarado, la cantidad recibida y la ubicación con alta rápida y su capacidad. La cantidad empieza en lo declarado, «−» y «+» la ajustan, y la tarjeta dice si coincide, cuánto falta o cuánto sobra.
   - **Salen:** el peso del manifiesto, el stock y la hora del pesaje.
5. **Unidades de carga (`AF-227`).** Con unidades de carga, el paso 1 lleva una tarjeta por unidad, con su código, sus productos y el interruptor «Recibida completa». Todas son obligatorias y el pie dice cuántas faltan.
6. **Ejecutar salida (`AF-226`).**
   - **Encabezado:** «Despacho · Salida N», la placa y el tipo de vehículo, el sello de la guía con «Descargar» (o el aviso de inspección, o el error de la guía), y conductor y cliente.
   - **Paso 1:** «n productos · n con aviso» y una tarjeta por producto con el nombre, el embalaje, el depósito, el aviso si no tiene ubicación, y la cantidad cargada vacía «de N» con «Todo».
   - **Acción:** «Despachar n sacos · n cajas», en verde.
7. **Acción del pie (`AF-229`).** Queda habilitada, como hoy. Al pulsarla con algo pendiente, marca el campo, y el pie dice qué falta. Ejecutar salida sigue deshabilitada sin guía vigente.
8. **Validaciones que no cambian:**
   - la cantidad no supera lo declarado ni lo de la guía;
   - hace falta al menos un producto con cantidad;
   - la ubicación es obligatoria salvo sobre el vehículo;
   - las fotos son hasta 5;
   - observaciones hasta 500 caracteres en la recepción y 250 en la salida.

#### e. Impacto

- **Módulos.** Bodega (los dos modales, el historial de recepciones y el detalle de la salida), la ficha del QR y la trazabilidad.
- **Datos en staging.** Sin cambios: las recepciones y salidas firmadas siguen igual, y las nuevas pueden quedar sin firma.
- **Decisiones vigentes.**
  - Se enmienda P-F06 D18: la firma deja de ser obligatoria en Ejecutar salida.
  - Sin cambio: `DEC-081` (la fórmula sigue usando el dato) y `DEC-119` (las tarjetas de producto usan «N.º · Nombre», PI-22).
- **Reportes y PDF.** Sin cambio en esta sección. El inventario y el nombre `PATIO-V` se tratan en 2.5.
- **Roles (`DEC-005`, `DEC-030`).** Sin cambio. Bodega recibe y despacha. Solo Administración y Comercio Exterior marcan «sobre vehículo» después de la recepción.
- **DIAN.**
  - Ninguna opción borra ni altera el registro de dónde quedó la mercancía: la marca se conserva y la ubicación solo cambia de nombre (2.5). Falta confirmar con el cliente que la norma permite que la mercancía quede sobre el vehículo (§5).
  - Falta confirmar que la DIAN no exige la firma del conductor en el recibo ni en el despacho (§5).

#### f. Requerimientos

**RQ-215 — Firma del conductor opcional, y «Sin firma» en el registro** (H-210; `AF-221`, `AF-231`)
- Recepción física y la recepción directa (sin pesaje) se completan sin firma: el formulario no la exige y el backend la guarda vacía.
- Ejecutar salida se completa sin firma: el backend ya no responde «La firma del conductor es obligatoria.».
- El detalle de la recepción dice «Sin firma» cuando no hay firma, aunque haya fotos. El detalle de la salida muestra la firma o «Sin firma».
- La trazabilidad dice «sin firma» también cuando no hay fotos.

**RQ-216 — «Sobre vehículo» fuera de las pantallas operativas** (H-211, H-212; `AF-222`, `AF-253`)
- La fila del historial de recepciones de Bodega no lleva la etiqueta «Sobre vehículo».
- La ficha del QR lista la ubicación `PATIO-V` con su cantidad, como las demás (el cambio de nombre es RQ-231, en 2.5).
- El detalle de la recepción, Comercio Exterior, Facturación y «¿Cómo se calculó?» siguen mostrando la marca como hoy.
- El dato guardado no cambia.

**RQ-217 — Recepción física rediseñada** (H-214, PR-204, RV-201; `AF-223`, `AF-224`, `AF-225`, `AF-227`, `AF-229`, `AF-230`)
- El modal se ve como el diseño aprobado (`#artboard-Main`): encabezado con la placa grande, el reloj y la línea de contexto; paso 1 y paso 2 numerados; «+ Observación» y «+ Cuadrilla de descargue» plegados; y el pie con «Cancelar», «Falta: …» y «Completar recepción».
- No se muestran el peso del manifiesto, el stock ni la hora del pesaje.
- La cantidad recibida empieza en lo declarado, y «−» y «+» la cambian de a uno. Debajo dice «✓ Coincide con lo declarado», «Faltan n frente a lo declarado» o «Supera lo declarado en n».
- La ubicación es obligatoria salvo con el interruptor de sobre vehículo activo. Tiene el «+» de alta rápida y muestra la capacidad de la ubicación elegida.
- Con unidades de carga se ve como `#artboard-RecepcionUnidades`: una tarjeta por unidad con «Recibida completa», y el pie dice cuántas faltan.
- «Completar recepción» está habilitado. Si falta algo, el pie lo nombra («Falta: ubicación de …») y al pulsar se marca el campo.

**RQ-218 — Ejecutar salida rediseñada** (H-214, PR-204, RV-202; `AF-223`, `AF-226`, `AF-229`)
- El modal se ve como el diseño aprobado (`#artboard-Salida`): encabezado «Despacho · Salida N», la placa grande con el tipo de vehículo, el sello de la guía con «Descargar» y la línea con conductor y cliente.
- El paso 1 dice «n productos · n con aviso». Cada producto muestra su depósito y, si le falta ubicación, el aviso en su tarjeta.
- La cantidad cargada empieza vacía, dice «de N» y tiene «Todo».
- La acción dice «Despachar n {embalaje} · …» con lo que se va a despachar, en verde. Se deshabilita solo sin guía vigente.

#### g. Pantallas

| Pantalla | Cambio | Diseño | RQ |
|---|---|---|---|
| Bodega › Entradas › Recepción › Recepción física | Rediseño y firma opcional | [Lienzo «Sprint 12 · Rediseños de la fase 2», página «2.3 Bodega»](https://claude.ai/artifact/SiteLmwCoSxYYTw8Yjdz4C): `#artboard-Main` y `#artboard-RecepcionUnidades` (`AF-228`) | RQ-215, RQ-217 |
| Bodega › Salidas › Órdenes de salida › Ejecutar salida | Rediseño y firma opcional | El mismo lienzo, `#artboard-Salida` (`AF-228`) | RQ-215, RQ-218 |
| Bodega › Recepción › Historial | Sin la etiqueta «Sobre vehículo»; «Sin firma» en el detalle | No requiere | RQ-215, RQ-216 |
| Bodega › Entradas › Recepción directa (sin pesaje) | Firma opcional | No requiere | RQ-215 |
| Detalle de la salida | Muestra la firma o «Sin firma» | No requiere | RQ-215 |
| Ficha del QR (`/deposito/{n}`) | Lista `PATIO-V` como las demás ubicaciones | No requiere | RQ-216 |
| Trazabilidad | «sin firma» también sin fotos | No requiere | RQ-215 |

#### h. Decisiones

`AF-221` a `AF-232` (sección 3). La sección se aprobó el 2026-12-19 (`AF-232`). `AF-253` (de la 2.5) cambió la regla 2 y RQ-216.

#### i. Pendientes

- Para el cliente:
  - que la norma permita dejar la mercancía sobre el vehículo, y cómo debe verse esa ubicación en lo que se pone a disposición de la DIAN (§5);
  - que la DIAN no exija la firma del conductor en el recibo ni en el despacho (§5).

### 2.4. Comercio Exterior

#### a. Alcance

| Hallazgo | Tema |
|---|---|
| H-217 | El «Responsable» del PDF del depósito es el último que lo editó (`C-202`) |
| H-219 | Precargar conductor y empresa de transporte en las salidas global y por tiquete (choca con PI-34, `DEC-118`) |
| H-225 | La banda de la etiqueta dice «Inspección física» (choca con `DEC-060`) |
| H-226 | La etiqueta de inspección sale con los amparados en cero (PR-202; choca con `DEC-080`, AF-87) |
| H-227 | La planilla de envío es de la entrada, no del depósito (choca con P-F05QA D21) |
| H-235 | Salidas separadas en pestañas por estado (roza `DEC-111`) |
| H-238 | Alta rápida de ciudad en el formulario de salidas |

Están en otras secciones:
- H-223 (menú «Acciones» del depósito) y H-237 (acciones de las salidas), en 2.8;
- H-224 (cobro de guías consolidadas), en 2.6;
- H-253 (planilla en el Diario de ingresos), en 2.7.

#### b. Hoy

**H-217: «Responsable» del PDF del depósito.**
- Sale de quien autorizó en Vigilancia el ingreso del primer camión, tomado sin orden: el código lo marca «primer entry log». En «Responsable» se imprimen sus iniciales (`B/Wms.Application/ForeignTrade/Common/Services/DepositPdfService.cs:155-162`), y en «RECIBIDO POR», su nombre y su identificación (`:248-249`).
- Lo dibujan los dos formatos:
  - el del cliente (`B/Wms.Application/ForeignTrade/Common/Services/Pdf/V2/V2DepositPdfRenderer.cs:92`, `:332-333`);
  - el legacy (`B/Wms.Application/ForeignTrade/Common/Services/Pdf/LegacyDepositPdfRenderer.cs:242`, `:256-261`).
- El depósito no guarda quién lo editó por última vez, solo la fecha (`B/Wms.Domain/Entities/Warehouse/WarehouseStorage.cs:88`). Los cambios quedan en la auditoría.
- **Legacy:** el responsable era el usuario que registró el depósito (`L/mod_depositos/verdeposito.php:457-460`), y «Modificar depósito» lo reemplazaba por el usuario de la sesión (`L/mod_depositos/modificardeposito.php:57`, `:62`). Es decir, era el último que lo editó.

**H-219: conductor y empresa en las salidas.**
- Al marcar el primer tiquete, se precarga solo el vehículo de su placa (`F/features/exits/components/ExitForm.vue:163-174`). El conductor y la empresa empiezan vacíos (`F/features/exits/utils/exit-form.ts:93-94`).
- El tiquete que llega al formulario no trae conductor ni empresa (`B/Wms.Application/Exits/Common/ExitDtos.cs:189-196`). Los datos sí existen:
  - el conductor del ingreso (`B/Wms.Domain/Entities/Logistics/EntryLog.cs:15`);
  - la empresa de transporte de la entrada (`B/Wms.Domain/Entities/Warehouse/WarehouseStorageEntry.cs:28`).
- `DEC-097` ya precarga el conductor del vehículo en el cobro de la guía. PI-34 (`DEC-118`) pide sugerir, no llenar, un dato deducido.
- **Legacy:** las salidas por tiquete y globales no piden conductor. Solo la lista de pesajes globales lo une desde el pesaje (`L/mod_salidas/listarpesajesglobal.php:57`).

**H-225: la banda de inspección.**

| Lugar | Texto de hoy | Cita |
|---|---|---|
| Etiqueta, formato del cliente | «INSPECCIÓN ADUANERA» | `B/Wms.Application/ForeignTrade/Common/Services/Pdf/V2/V2LabelRenderer.cs:94` |
| Etiqueta, formato legacy | «INSPECCION ADUANERA» | `B/Wms.Application/ForeignTrade/Common/Services/Pdf/LabelStatus.cs:29` |
| PDF del depósito | «INSPECCION ADUANERA», en naranja | `B/Wms.Application/ForeignTrade/Common/Services/DepositPdfRules.cs:37-45` |
| Ficha del QR | «Inspección aduanera» | `F/features/warehouse/utils/deposit-sheet-display.ts:16` |

Es la banda que fijaron `DEC-060` y P-PDFCL D15. El legacy no tenía banda de inspección: la etiqueta usaba una imagen por tipo (`L/mod_depositos/adhesivos.php:514`).

**H-226: «Ampara» en la etiqueta de inspección.**
- La inspección no tiene etapa Amparados (`B/Wms.Application/ForeignTrade/Common/Services/DepositStageRules.cs:89-101`; AF-87).
- En su etiqueta, «Ampara» es lo recibido de cada producto (`B/Wms.Application/ForeignTrade/Common/Services/LabelGenerationService.cs:446-450`), y sin productos sale 0 (`B/Wms.Application/ForeignTrade/Common/Services/Pdf/LabelAmparaTable.cs:23-24`).
- En inspección, Báscula puede registrar el ingreso sin productos (`B/Wms.Application/Weighbridge/Commands/Storage/Initiate/InitiateStorageWeighingValidator.cs:141-145`). Comercio Exterior puede agregarlos al corregir el ingreso, porque la corrección no los exige en inspección y los aplica (`B/Wms.Application/Weighbridge/Common/Services/EntryCorrectionService.cs:172`, `:208`).
- **Legacy:** «Ampara» era la cantidad amparada (`L/mod_depositos/adhesivos.php:299-305`), y no había una etiqueta propia de inspección.

**H-227: la planilla de envío.**
- Es un dato del depósito (`B/Wms.Domain/Entities/Warehouse/WarehouseStorage.cs:43`, `:549-560`).
- **Captura:** CE la registra con «Acciones › Planilla de envío» (`F/features/foreign-trade/components/DepositDetailHeader.vue:76`) y se muestra en el encabezado (`:167`). El backend de Báscula la recibe (`B/Wms.Application/Weighbridge/Commands/Storage/Initiate/InitiateStorageWeighingHandler.cs:334`), pero su formulario no la pide.
- **Diario de ingresos:** lleva una fila por camión, pero repite la planilla del depósito en todas (`B/Wms.Application/Warehouse/Common/Services/DailyIncomingGoodsPdfService.cs:193-203`). Lo mismo hacen el Excel (`F/features/reports/utils/daily-incoming-goods-excel.ts:95`) y la pantalla (`F/pages/reports/daily-incoming-goods.vue:325`).
- **Legacy:** el reporte diario tenía la columna «No. Planilla de Envio» por pesaje, es decir, por vehículo, pero la dejaba vacía (`L/mod_inventario/reportediario.php:354`, `:394`).

**H-235: la lista de salidas.**
- El estado se filtra en su columna (`F/features/exits/components/ExitListTable.vue:96`). Los estados son Borrador, Confirmada, Completada y Cancelada (`F/features/exits/utils/exit-display.ts:30-35`).
- El tablero abre la lista con `?estado=` (`F/pages/foreign-trade/exits/index.vue:38-39`).
- Las listas de depósitos de CE usan una pestaña por estado (`F/features/foreign-trade/components/DepositListTable.vue:206-208`).
- **Legacy:** una sola lista, con búsqueda por placa o factura (`L/mod_salidas/listarsalidas.php:326`).

**H-238: ciudad en la salida.**
- El selector de ciudad no tiene alta rápida (`F/features/exits/components/ExitForm.vue:436-446`); vehículo, conductor y empresa sí la tienen.
- Crear una ciudad exige el permiso de configuración, que tienen Administración, Comercio Exterior y Facturación (`B/Wms.Api/Controllers/v1/CitiesController.cs:43-44`; `B/Wms.Domain/Security/WmsPolicyRoles.cs:122`).
- **Legacy:** la salida elegía la ciudad de destino de la lista (`L/mod_salidas/modificarsalida.php:126`).

#### c. Problema real

| Hallazgo | Problema real |
|---|---|
| H-217 | **Regla que falta** (`C-202`): el responsable debe ser el último que editó el depósito, y hoy no se guarda quién fue |
| H-219 | **Choca con decisión** (PI-34, `DEC-118`): se precisa para la salida |
| H-225 | **Choca con decisión** (`DEC-060`, P-PDFCL D15) |
| H-226 | **Capacitación, con verificación**: ya se pueden registrar los productos en el ingreso de inspección. Falta confirmar que la etiqueta y el saldo salen bien |
| H-227 | **Choca con decisión** (P-F05QA D21) |
| H-235 | **Cambio de alcance menor**; roza `DEC-111` |
| H-238 | **Cambio de alcance menor** |

#### d. Reglas de negocio y validaciones

1. **Responsable (`C-202`, `AF-233`).**
   - Es el último usuario que guardó un cambio del depósito en Comercio Exterior: datos principales, entradas, productos, amparados, levantes, confirmación, prórroga o planilla.
   - Mientras nadie lo edite en CE, es el usuario que registró el depósito en Báscula.
   - «Responsable» lleva sus iniciales, y «RECIBIDO POR», su nombre y su identificación, en los dos formatos del PDF.
   - Los cambios de Báscula, Bodega y Facturación no lo cambian.
2. **Conductor y empresa (`AF-234`).** En una salida global o por tiquete, al marcar el primer tiquete se llenan el vehículo de su placa (como hoy), el conductor de su ingreso y la empresa de transporte de esa entrada. Los tres se pueden cambiar. Si el tiquete no tiene alguno de esos datos, el campo queda vacío.
3. **Banda de inspección (`AF-237`).** Las dos etiquetas y el PDF del depósito dicen «INSPECCIÓN FÍSICA», y la ficha del QR, «Inspección física». El color naranja no cambia.
4. **Ampara en inspección (`AF-235`).** Sin etapa Amparados (AF-87 no cambia). Cuando llega la carta porte, Comercio Exterior registra los productos y sus cantidades en el ingreso, y la etiqueta que se imprime después lleva esas cantidades en «Ampara» y el saldo correspondiente.
5. **Planilla de envío (`AF-236`).**
   - Es un dato de cada entrada (vehículo). Comercio Exterior la registra y la corrige en la etapa Entradas del depósito.
   - Sale «Acciones › Planilla de envío» y su dato del encabezado.
   - El Diario de ingresos muestra la planilla de cada fila.
   - Al migrar, la planilla que hoy tiene el depósito se copia a todas sus entradas.
   - Báscula no la captura.
6. **Pestañas de salidas (`AF-238`).** Comercio Exterior › Salidas tiene una pestaña por estado: Borrador, Confirmada, Completada y Cancelada, cada una con su contador. Sale la columna Estado, y el enlace del tablero abre la pestaña del estado.
7. **Ciudad (H-238).** El selector de ciudad de la salida tiene «+» de alta rápida (PI-22). Abre un modal pequeño con los mismos campos que Configuración › Ciudades, crea la ciudad y la deja elegida.

#### e. Impacto

- **Módulos.**
  - Comercio Exterior: el detalle del depósito, la etapa Entradas, el formulario y la lista de salidas.
  - Bodega y Báscula: la ficha del QR y el registro, que ya no tiene la planilla.
  - Reportes: el Diario de ingresos (H-253 en 2.7).
- **Reportes y PDF.**
  - El PDF del depósito cambia su responsable y su banda.
  - La etiqueta cambia su banda y, en inspección, su «Ampara».
  - El Diario de ingresos, en PDF, Excel y pantalla, toma la planilla de cada entrada.
- **Datos en staging.**
  - La planilla de cada depósito se copia a sus entradas.
  - El responsable se calcula desde la auditoría de CE. En los depósitos sin cambios en CE, sale quien los registró en Báscula.
  - Los PDF y las etiquetas ya impresos no cambian.
- **Decisiones vigentes.**
  - Se enmiendan:
    - `DEC-060` y P-PDFCL D15 (la banda pasa a «INSPECCIÓN FÍSICA»);
    - P-F05QA D21 (la planilla es de la entrada);
    - PI-34 de `DEC-118`, que se precisa: en la salida por tiquete, el conductor y la empresa del ingreso se llenan como el vehículo.
  - Se aplica `DEC-111` sin cambiarla: las pestañas reemplazan la columna Estado.
  - Sin cambio: `DEC-080` (AF-87) y `DEC-097`.
- **Roles.** Sin cambio. Las altas de ciudad siguen siendo de Administración, Comercio Exterior y Facturación, y la salida la usan Administración y Comercio Exterior.
- **DIAN.**
  - El PDF del depósito identifica a quien responde por el registro. El cambio lo alinea con el legacy.
  - La etiqueta de inspección muestra las cantidades del documento de transporte.
  - No se identificó una obligación que cambie.

#### f. Requerimientos

**RQ-219 — Responsable del PDF del depósito: el último que lo editó en CE** (H-217; `C-202`, `AF-233`)
- Si un usuario de Comercio Exterior guarda cualquier cambio del depósito, el PDF que se genera después lleva sus iniciales en «Responsable» y su nombre e identificación en «RECIBIDO POR», en los dos formatos.
- Si nadie lo editó en CE, el PDF lleva al usuario que registró el depósito en Báscula.
- Una corrección de Báscula, una recepción de Bodega o una factura no cambian el responsable.

**RQ-220 — Conductor y empresa precargados en la salida por tiquete y global** (H-219; `AF-234`)
- Al marcar el primer tiquete se llenan el vehículo, el conductor y la empresa de transporte de su ingreso.
- Los tres se pueden cambiar antes de guardar.
- Si el ingreso no tiene conductor o empresa, ese campo queda vacío.
- Cuándo se vuelve a precargar sigue la regla que hoy tiene el vehículo.

**RQ-221 — «INSPECCIÓN FÍSICA» en la banda** (H-225; `AF-237`)
- La etiqueta (en los dos formatos) y el PDF de un depósito de inspección dicen «INSPECCIÓN FÍSICA», en la banda naranja.
- La ficha del QR dice «Inspección física».

**RQ-222 — La etiqueta de inspección con los productos registrados en el ingreso** (H-226, PR-202; `AF-235`)
- Si Comercio Exterior agrega productos con sus cantidades al ingreso de un depósito de inspección, la etiqueta que se imprime después lleva esas cantidades en «Ampara» y un saldo coherente con el stock.
- Vale aunque Bodega ya haya recibido.
- Sin productos, la etiqueta sigue como hoy.

**RQ-223 — Planilla de envío por entrada** (H-227; `AF-236`)
- En la etapa Entradas del depósito, cada entrada tiene su planilla de envío, que Comercio Exterior registra y corrige.
- El menú «Acciones» y el encabezado del depósito ya no tienen la planilla.
- El Diario de ingresos (PDF, Excel y pantalla) muestra en cada fila la planilla de su entrada.
- Tras la migración, las entradas de un depósito que tenía planilla la muestran.

**RQ-224 — Pestañas por estado en las salidas de CE** (H-235; `AF-238`)
- Comercio Exterior › Salidas tiene las pestañas Borrador, Confirmada, Completada y Cancelada, cada una con su contador, y no tiene la columna Estado.
- El enlace del tablero con `?estado=` abre la pestaña de ese estado.

**RQ-225 — Alta rápida de ciudad en la salida** (H-238)
- El selector de ciudad del formulario de salida tiene el «+».
- El «+» abre el alta de ciudad con los campos de Configuración › Ciudades, y al guardarla queda elegida.

#### g. Pantallas

| Pantalla | Cambio | RQ |
|---|---|---|
| CE › detalle del depósito | Sin la planilla en «Acciones» ni en el encabezado; planilla por entrada en la etapa Entradas | RQ-223 |
| PDF del depósito y etiqueta | Responsable, banda e «Ampara» de inspección | RQ-219, RQ-221, RQ-222 |
| Ficha del QR | «Inspección física» | RQ-221 |
| CE › Salidas (lista) | Pestañas por estado | RQ-224 |
| CE › Salidas › formulario | Precarga de conductor y empresa; alta rápida de ciudad | RQ-220, RQ-225 |
| Reportes › Diario de ingresos | Planilla por fila | RQ-223 |

Ninguna requiere un diseño previo: usan patrones aprobados (pestañas de los depósitos, PI-22).

#### h. Decisiones

`AF-233` a `AF-239` (sección 3), y `C-202` de la fase 1. La sección se aprobó el 2026-12-19 (`AF-239`).

#### i. Pendientes

- Para la fase 3: verificar en local el saldo de la etiqueta cuando los productos se agregan después de la recepción (RQ-222, §7).

### 2.5. Inventario y levantes

#### a. Alcance

| Hallazgo | Tema |
|---|---|
| H-229 | Registrar primero solo los números de levante |
| H-230 | Que esos números salgan en el Inventario general («los solicita la DIAN») |
| H-231 | Sugerir esos números al digitar un levante |
| H-232 | Marcar a mano el depósito como nacionalizado (choca con la nota de `DEC-080` del 2026-11-26) |
| H-233 | Nacionalizado automático con los levantes al 100 % (choca con la misma nota) |
| H-234 | Avisar a Báscula cuando el depósito queda nacionalizado |
| H-216 | Inventario de Bodega en una sola vista (PR-205) |
| H-251 | Un solo inventario: la página de Bodega y los dos reportes (PR-205) |

También se resuelve aquí cómo sale en los inventarios la ubicación del sistema «Sobre vehículo» (H-211 y H-212). Su tratamiento en las pantallas de Bodega quedó en la 2.3.

H-254 (buscador del número de depósito en Movimientos por depósito) está en 2.7.

#### b. Hoy

**Inventario de Bodega (`/warehouse/inventory`).**
- Lo usan Administración y Bodega (`F/pages/warehouse/inventory/index.vue:52`), desde Bodega › Inventario (`F/components/layout/menu-model.ts:95`).
- Tiene tres pestañas (`F/pages/warehouse/inventory/index.vue:57-61`):
  - **Existencias:** se elige un depósito y se ven sus productos con la ubicación principal, lo recibido, el saldo, lo reservado y lo disponible (`:76-84`). No muestra el estado aduanero, los levantes ni los pesos. Cada fila tiene «Ubicaciones» y «Registrar novedad» (`:103-106`).
  - **Movimientos:** los de todos los depósitos, con Excel (`:138-177`).
  - **Ubicaciones:** capacidad, «Disponible» (sí o no) y contenido de cada ubicación (`:184-200`).
- Es el patrón de P-F04 D42. `DEC-091` lo pasa a tarjetas en el celular.

**Reportes de inventario.**
- **Inventario general** (`F/pages/reports/general-inventory.vue`), en Reportes › Báscula y Bodega (`F/components/layout/menu-model.ts:154-158`):
  - Para Administración, CE, Bodega y Facturación.
  - Muestra la ubicación (`B/Wms.Application/Reports/Queries/GetGeneralInventory/GetGeneralInventoryHandler.cs:138-142`) y, con «Incluir levantes», los números de levante de cada producto (`:147-151`).
  - Solo se exporta a Excel.
- **Inventario nacionalizado** (`F/pages/reports/nationalized-inventory.vue`), en Reportes › Aduana (`F/components/layout/menu-model.ts:183`):
  - Solo para Administración y CE (`B/Wms.Api/Controllers/v1/NationalizedInventoryReportController.cs:17`).
  - Exporta PDF con firmas (`:42-50`) y Excel.
  - Sin fechas, lista la mercancía de importación con al menos un levante y existencias (`DEC-104`, D4).
  - No muestra ubicaciones.
- **«Inventario sin nacionalizar» del legacy.** `DEC-104` (P3) lo reemplazó por la columna «Por nacionalizar» del general.
- **Legacy:**
  - El reporte general tenía filtro por bodega (`L/mod_inventario/reportegeneral.php:324`) y los levantes de cada producto (`:688`).
  - El informe de mercancías sin nacionalizar (`L/mod_inventario/reportesinnacionalizar.php:52`) iba por depósito, con lo ingresado, la existencia y lo sin nacionalizar. Incluía lo que tuviera saldo y cantidad sin levante (`:307`).

**Levantes.**
- Un levante exige número, aceptación, fecha, cantidad y peso (`B/Wms.Application/ForeignTrade/Commands/RegisterImportRelease/RegisterImportReleaseCommandValidator.cs:17-33`; `B/Wms.Infrastructure/Persistence/Configurations/ForeignTrade/ImportReleaseConfiguration.cs:16-21`).
- No existe nada «provisional». El número lleva un prefijo precargado (`F/features/foreign-trade/components/DepositReleasesStage.vue:127-129`) y se digita sin sugerencias (`F/features/foreign-trade/components/ReleaseEditableRow.vue:235-259`).
- El legacy permitía dejar vacíos el número, la aceptación, las fechas y el peso (`LS/bodegas_schema.sql:597-617`). Aun así, el operario lleva en un Excel los números que todavía no puede registrar (RV-205). Esa hoja se la entrega a la DIAN y con ella Bodega actualiza las etiquetas (`AF-240`).

**Estado aduanero.**
- **Del producto:** tres valores según lo levantado frente a lo ingresado (`B/Wms.Application/ForeignTrade/Common/Services/NationalizationRules.cs:46-54`).
- **Del depósito:** «Nacionalizado» si algún producto tiene un levante (`:61-64`). Es la nota de `DEC-080` del 2026-11-26.
  - Las listas de CE dicen «Nacionalizado» o «Sin nacionalizar» (`F/features/foreign-trade/utils/deposit-display.ts:80-81`).
  - El encabezado del depósito también admite «Parcial» (`F/features/foreign-trade/utils/deposit-display.ts:67-71`; `F/features/foreign-trade/components/DepositDetailHeader.vue:153`).
- **Dónde se usa:**
  - la banda «MERCANCIA NACIONALIZADA» de la etiqueta (`B/Wms.Application/ForeignTrade/Common/Services/LabelGenerationService.cs:109-110`);
  - el estado guardado de la importación (`B/Wms.Domain/Entities/ForeignTrade/ImportWarehouseStorage.cs:102-122`), que usan las estadísticas (`B/Wms.Application/Reports/Queries/GetOperationalStatistics/GetOperationalStatisticsHandler.cs:186-187`);
  - el filtro de Facturación (`B/Wms.Application/Billing/Deposits/GetBillingDepositsQuery.cs:248-256`).
- No hay un campo manual.
- **Salidas:** una salida de importación solo despacha lo que cubren los levantes de cada producto (`B/Wms.Application/Exits/Commands/UpsertExitCommand.cs:233-237`; `B/Wms.Application/ForeignTrade/Common/Services/NationalizationBalance.cs:85-86`).
- **Legacy:** al imprimir la etiqueta, el operario elegía a mano si la mercancía estaba nacionalizada (`L/mod_depositos/adhesivos.php:250-254`).

**Etiqueta.** Imprime en un bloque los levantes de todo el depósito, con su número, aceptación y fechas (`B/Wms.Application/ForeignTrade/Common/Services/Pdf/LabelNationalizationText.cs:26-30`).

**Avisos.**
- Hay 32 tipos (`B/Wms.Domain/Enums/NotificationTypeCode.cs:8-44`), y ninguno avisa cuando un depósito se nacionaliza.
- «Depósito sin nacionalizar» llega a CE en la app y sin correo (`B/Wms.Domain/Notifications/NotificationTypeCatalog.cs:72-74`). Se dispara al retirar un levante (`B/Wms.Application/ForeignTrade/Commands/WithdrawImportRelease/WithdrawImportReleaseCommandHandler.cs:80`).

**Pesos.**
- La única regla de peso por producto es el peso de ingreso (`B/Wms.Application/ForeignTrade/Common/Services/DepositProductWeights.cs:24-31`).
- La etapa Levantes muestra además el peso por nacionalizar (`F/features/foreign-trade/utils/release-quantity.ts:40-41`).

**Ubicación del sistema.**
- Se llama `SOBRE-VEHICULO` / «Sobre vehículo» (`B/Wms.Domain/Entities/Warehouse/WarehouseLocation.cs:9-10`) y se siembra con ese código y ese nombre (`B/Wms.Infrastructure/Persistence/Configurations/Warehouse/WarehouseLocationConfiguration.cs:36-37`).
- Sale en el inventario de Bodega y en el Inventario general.

#### c. Problema real

| Hallazgo | Problema real |
|---|---|
| H-229, H-231 | **Regla que falta.** El número de levante se conoce en la plataforma de la DIAN antes que el resto de datos, y la v2 no deja guardarlo solo |
| H-230 | **Regla que falta.** Esos números deben verse ya en la etiqueta y en el inventario |
| H-232, H-233 | **Choca con decisión** (nota de `DEC-080` del 2026-11-26). Un levante parcial no hace nacionalizado al depósito; lo sabe el operario, por la DIAN |
| H-234 | **Regla que falta** |
| H-216, H-251 | **Cambio de alcance.** Choca con P-F04 D42 (pestañas) y con `DEC-104` (P3 y D4) |
| H-211, H-212 (inventarios) | **Regla que falta.** La ubicación no puede revelar que la mercancía quedó sobre el vehículo (`AF-251`) |

#### d. Reglas de negocio y validaciones

1. **Números de levante (`AF-240`, `AF-244`, `AF-248`, `AF-256`).**
   - En la etapa Levantes, el bloque «Números de levante» deja que CE agregue uno o varios números al depósito, sin ningún otro dato. Cada número lleva el prefijo precargado y se puede quitar.
   - Los números son del depósito, no de un producto. No mueven saldos.
   - No llevan etiqueta: «Por completar» se quitó al aprobar el diseño (`AF-256`).
   - Al digitar el número de un levante en la tabla, se sugieren los del bloque. Cuando se guarda un levante con ese número, el número sale del bloque.
2. **Dónde se ven (`AF-241`, `AF-244`).**
   - En la etiqueta, en el bloque de levantes, con la aceptación y las fechas vacías.
   - En el inventario y en sus exportes, en la columna de levantes de cada producto del depósito, sin marca.
3. **Estado aduanero del depósito (`AF-242`, `AF-243`, `AF-257`).**
   - Tiene dos valores en todas partes: «Nacionalizado» y «Sin nacionalizar».
   - **Nacionalizado:** si CE o Administración activaron el interruptor «Nacionalizado», que va junto al bloque de números, o si todos los productos tienen el saldo por nacionalizar en cero.
   - **Sin nacionalizar:** en cualquier otro caso, aunque tenga levantes.
   - El avance de cada producto, en tres valores, queda solo en la etapa Levantes.
   - El interruptor no cambia lo que se puede despachar: las salidas siguen limitadas por los levantes de cada producto.
   - Usan este estado la etiqueta, las listas y el encabezado de CE, la ficha del QR, Facturación, las estadísticas y el inventario.
4. **Aviso (`AF-245`).**
   - «Depósito nacionalizado» llega por omisión a Báscula, en la app y sin correo, cuando el depósito pasa a nacionalizado, por el interruptor o por el 100 %.
   - Si vuelve a «Sin nacionalizar», «Depósito sin nacionalizar» también le llega a Báscula.
   - Administración puede cambiar los roles y el correo de los dos avisos.
5. **Inventario en una vista (`AF-246`, `AF-247`, `AF-249`, `AF-250`, `AF-254`, `AF-255`, `AF-256`, `AF-258`).** Lo que muestra la página está en RQ-230.
6. **Exportes aduaneros (`AF-259`, `AF-260`).**
   - El nacionalizado lleva los depósitos de importación «Nacionalizado» con saldo, y el no nacionalizado, los «Sin nacionalizar» con saldo. Cada depósito sale en uno solo.
   - Los dos van por depósito, en PDF con firmas y en Excel.
   - Los tres exportes llevan la ubicación de cada mercancía.
7. **Ubicación del sistema (`AF-251`, `AF-252`, `AF-253`).**
   - Pasa a llamarse `PATIO-V`, en el código y en el nombre, en todas las pantallas, reportes, exportes y en la ficha del QR.
   - Sigue siendo del sistema: no se edita ni se borra.
   - La marca «Queda sobre el vehículo» de la entrada no cambia, y la fórmula de `DEC-081` sigue usándola.

```mermaid
stateDiagram-v2
    [*] --> SinNacionalizar
    SinNacionalizar --> Nacionalizado : CE activa el interruptor
    SinNacionalizar --> Nacionalizado : los levantes cubren el 100 %
    Nacionalizado --> SinNacionalizar : se apaga el interruptor y los levantes no cubren el 100 %
    Nacionalizado --> SinNacionalizar : se retira un levante y el interruptor está apagado
    SinNacionalizar : Sin nacionalizar
    Nacionalizado : Nacionalizado (aviso a Báscula)
```

#### e. Impacto

- **Módulos:**
  - Comercio Exterior: la etapa Levantes, las listas y el encabezado.
  - Bodega: sale su entrada de menú y la ficha del QR muestra `PATIO-V`.
  - Reportes: una página nueva y los exportes.
  - Facturación: su filtro.
  - Báscula: el aviso.
  - Administración: Notificaciones y Ubicaciones.
- **Reportes y PDF:**
  - El Inventario general gana PDF y la columna de ubicación ya existente.
  - El nacionalizado cambia qué depósitos incluye y gana la ubicación.
  - Nace el no nacionalizado, con PDF con firmas y Excel.
  - La etiqueta muestra los números sin datos y la banda según el estado nuevo.
- **Datos en staging:**
  - Se renombra la ubicación del sistema.
  - Los depósitos con levantes parciales pasan a «Sin nacionalizar» hasta que CE active el interruptor.
  - Las etiquetas ya impresas no cambian.
- **Decisiones vigentes:**
  - Se reabre la nota de `DEC-080` del 2026-11-26 (estado del depósito).
  - Se reabre `DEC-104`:
    - P3: vuelve un reporte propio de lo sin nacionalizar, como exporte;
    - D4: el nacionalizado se define por el estado del depósito, no por «al menos un levante».
  - Se reemplaza P-F04 D42: ya no hay pestañas en el inventario.
  - Se cambia F04 D4 y D19: la ubicación del sistema se llama `PATIO-V`.
  - `DEC-091` sigue: tarjetas en el celular.
  - `DEC-061` sigue: el lector «Escanear etiqueta».
  - `DEC-081` sigue sin cambio.
  - `DEC-029` sigue: el levante completo es como hoy.
- **Roles (`DEC-005`, `DEC-030`):**
  - El inventario es para Administración, CE, Bodega y Facturación. Bodega no pierde nada: conserva «Ubicaciones» y «Registrar novedad».
  - Bodega y Facturación ganan los exportes aduaneros. Hoy el nacionalizado está bajo la política de Comercio Exterior; ampliarla es un ajuste chico de `WmsPolicyRoles`, como permite `DEC-030`.
  - El interruptor lo usan CE y Administración.
- **DIAN:**
  - La DIAN pide el inventario nacionalizado y el no nacionalizado con las ubicaciones (H-251). Los dos exportes lo cubren.
  - Los números de levante salen de la plataforma de la DIAN y se muestran tal cual.
  - Las salidas siguen respaldadas por levantes completos (`AF-243`).
  - `PATIO-V` no oculta la mercancía: sigue en el inventario, solo con otro nombre. Falta que el cliente confirme que la norma permite dejar la mercancía sobre el vehículo y que el nombre `PATIO-V` es aceptable en lo que se entrega a la DIAN (§5).

#### f. Requerimientos

**RQ-226 — Números de levante sin datos** (H-229, H-231; `AF-240`, `AF-244`, `AF-248`, `AF-256`)
- En la etapa Levantes, CE agrega uno o varios números al depósito con el prefijo precargado, sin ningún otro dato, y los puede quitar.
- Los números no llevan etiqueta y no cambian saldos.
- Al digitar el número de un levante, la tabla sugiere los del bloque.
- Al guardar un levante con uno de esos números, el número sale del bloque.

**RQ-227 — Esos números en la etiqueta y en el inventario** (H-230; `AF-241`, `AF-244`)
- La etiqueta los imprime en el bloque de levantes, con la aceptación y las fechas vacías.
- El inventario y sus exportes los muestran en la columna de levantes de cada producto del depósito, sin marca.

**RQ-228 — Estado aduanero con dos valores e interruptor «Nacionalizado»** (H-232, H-233; `AF-242`, `AF-243`, `AF-257`)
- Junto al bloque de números hay un interruptor «Nacionalizado», que usan CE y Administración.
- Con el interruptor activo, o con todos los productos en saldo por nacionalizar cero, el depósito es «Nacionalizado». En cualquier otro caso es «Sin nacionalizar».
- La etiqueta, las listas y el encabezado de CE, la ficha del QR, el filtro de Facturación, las estadísticas y el inventario muestran esos dos valores.
- La etapa Levantes conserva el avance de cada producto.
- Una salida de importación sigue sin poder despachar más de lo que cubren los levantes, con el interruptor activo o no.

**RQ-229 — Aviso «Depósito nacionalizado» a Báscula** (H-234; `AF-245`)
- Cuando un depósito pasa a «Nacionalizado», por el interruptor o por el 100 %, Báscula recibe el aviso en la app.
- Cuando vuelve a «Sin nacionalizar», Báscula recibe también «Depósito sin nacionalizar».
- Los dos se configuran en Administración › Notificaciones.

**RQ-230 — Inventario en una vista** (H-216, H-251; PR-205; `AF-246`, `AF-247`, `AF-249`, `AF-250`, `AF-254` a `AF-256`, `AF-258`)
- **Menú y roles:**
  - Una sola entrada: Reportes › «Inventario».
  - Salen Bodega › Inventario y Reportes › Aduana › «Inventario nacionalizado».
  - La ven Administración, CE, Bodega y Facturación, con todos los depósitos.
- **Barra:** «Escanear etiqueta», «Ubicaciones» (el panel de hoy, con «Disponible» como sí o no) y «Exportar».
- **Exportar:** el general, el nacionalizado y el no nacionalizado, cada uno en PDF y en Excel, con los filtros aplicados. Los exportan los cuatro roles.
- **Filtros:**
  - En las columnas: Depósito, Producto y Levantes (texto), Estado y Ubicación (lista), y las fechas de ingreso y de levante (rango).
  - En el botón «Filtros»: modalidad, importador, agencia y transportadora.
  - Además, «Solo con saldo», que abre activo, y «Por ubicar».
  - No hay búsqueda general (PI-03). En el celular hay un solo buscador.
- **Fila:** una por producto, con Depósito, Producto (embalaje y fecha de ingreso), Estado («—» fuera de importación), Levantes (el primero y «+n»), Saldo, Peso de ingreso y Ubicación (la principal, «+n» y «n por ubicar»).
  - Lleva el menú ⋮ con «Ubicaciones» y «Registrar novedad», solo para Bodega y Administración.
  - Al pie van los totales.
- **Fila abierta:**
  - las cantidades (recibido, saldo, reservado, disponible y por nacionalizar), con el peso de ingreso y el peso por nacionalizar;
  - dónde está, solo para mostrar;
  - los levantes, con número, aceptación, fecha y cantidad;
  - los tres últimos movimientos, con «Ver todos», que abre Movimientos por depósito.
- **Móvil:** tarjetas con el mismo detalle.
- Se cumple con el diseño aprobado (sección g).

**RQ-231 — La ubicación del sistema se llama `PATIO-V`** (H-211, H-212; `AF-251` a `AF-253`)
- El código y el nombre de la ubicación del sistema son `PATIO-V` en todas las pantallas, reportes, exportes, en la ficha del QR y en el aviso de que no se puede borrar.
- Ninguna pantalla de inventario ni ningún exporte dice «Sobre vehículo».
- Facturación calcula igual que hoy.
- **Precisado el 2026-12-20 (M-219 del plan maestro de implementación del sprint 12):** el código y el nombre de la ubicación del sistema los cambia el usuario cuando quiera en Administración › Ubicaciones; `PATIO-V` es el valor inicial. En ninguna parte de la app sale «sobre el vehículo»: la marca de la entrada y la fórmula de Facturación toman el nombre configurado.

**RQ-232 — Exportes aduaneros: nacionalizado y no nacionalizado** (H-251; `AF-259`, `AF-260`)
- **Nacionalizado:** los depósitos de importación «Nacionalizado» con saldo.
- **No nacionalizado:** los «Sin nacionalizar» con saldo. Ningún depósito sale en los dos.
- **Formato:** los dos van por depósito, con su encabezado (depósito, CPI, intermediario e importador). Por mercancía llevan:
  - embalaje, fecha de ingreso, manifiesto, ingreso y existencia;
  - lo nacionalizado o lo sin nacionalizar;
  - la ubicación con sus cantidades.
- Llevan totales, PDF con firmas y Excel.
- El Inventario general también lleva la ubicación de cada mercancía.

#### g. Pantallas

| Pantalla | Cambio | Diseño | RQ |
|---|---|---|---|
| Reportes › Inventario (escritorio) | Página nueva en una vista | [Inventario](https://claude.ai/artifact/SiteLmwCoSxYYTw8Yjdz4C#artboard-Inventario) | RQ-230, RQ-227 |
| Inventario › Exportar | Tres exportes en PDF y Excel | [Exportar](https://claude.ai/artifact/SiteLmwCoSxYYTw8Yjdz4C#artboard-InventarioExportar) | RQ-230, RQ-232 |
| Inventario › Ubicaciones | El panel de hoy | [Ubicaciones](https://claude.ai/artifact/SiteLmwCoSxYYTw8Yjdz4C#artboard-InventarioUbicaciones) | RQ-230, RQ-231 |
| Inventario (móvil) | Tarjetas | [Móvil](https://claude.ai/artifact/SiteLmwCoSxYYTw8Yjdz4C#artboard-InventarioMovil) | RQ-230 |
| CE › depósito › Levantes | Bloque «Números de levante» con el interruptor | [Levantes CE](https://claude.ai/artifact/SiteLmwCoSxYYTw8Yjdz4C#artboard-LevantesCE) | RQ-226, RQ-228 |
| Etiqueta y ficha del QR | Números sin datos, estado de dos valores y `PATIO-V` | No requiere | RQ-227, RQ-228, RQ-231 |
| Administración › Notificaciones | Aviso nuevo | No requiere | RQ-229 |

Versión aprobada del lienzo: `1797721068-d003` (`AF-256` a `AF-258`).

#### h. Decisiones

`AF-240` a `AF-261` (sección 3). La sección se aprobó el 2026-12-19 (`AF-261`). `AF-253` cambió la 2.3.

#### i. Pendientes

- **Cliente:** confirmar que `PATIO-V` es aceptable en lo que se entrega a la DIAN, junto con el pendiente de la 2.3 sobre la mercancía que queda sobre el vehículo (§5).
- **Fase 3:**
  - Antes del despliegue, CE debe revisar los depósitos con levantes parciales que de verdad están nacionalizados y activar su interruptor. Si no, pasan a «Sin nacionalizar» (§7).
  - Renombrar en staging la ubicación del sistema.

### 2.6. Facturación

#### a. Alcance

| Hallazgo | Tema |
|---|---|
| H-218 | Quitar el tipo de mercancía de Comercio Exterior (choca con `DEC-084` y `DEC-124` D1) |
| H-224 | Guía con varios depósitos: un cobro por guía o uno por depósito (`C-203`, `C-207`; amplía `DEC-080` AF-33) |
| H-240 | Numeración y país de la placa en Cobros por servicio |
| H-241 | Tarifa por tonelada: toneladas enteras (`C-206`) |
| H-242 | Facturación cambia el cliente y el tipo del depósito |
| H-243 | Cliente, «Facturar a» y tipo visibles en Pendientes |
| H-244 | El PDF de la factura consolidada trae un solo servicio |
| H-245 | Importador en la factura |
| H-246 | Agregar y quitar líneas antes del N.º SIIGO (choca con `DEC-021`) |
| H-247 | Pesos en Pendientes › Báscula |
| H-250 | Rediseño del detalle de la factura |

H-249 (acciones de la tabla de facturas) va en 2.8.

#### b. Hoy

**H-218 y H-242: el tipo y el cliente del depósito.**
- **Comercio Exterior:**
  - En «Datos principales» edita el cliente y el tipo de mercancía mientras el depósito está en Borrador o Confirmado (`F/features/foreign-trade/components/DepositMainDataStage.vue:59`, `:235`, `:439`).
  - El tipo solo aparece en esa etapa. No sale en el PDF del depósito, en la etiqueta ni en Báscula.
- **Facturación:**
  - Su API ya cambia los dos datos (`B/Wms.Api/Controllers/v1/BillingDepositsController.cs:47`) en Borrador o Confirmado (`B/Wms.Domain/Entities/Warehouse/WarehouseStorage.cs:484-487`).
  - En pantalla solo tiene «Asignar cliente y tipo» (`F/features/billing/components/PendingAssignmentsDialog.vue:70`), y lista solo los depósitos sin cliente o sin tipo (`B/Wms.Application/Billing/Deposits/GetBillingDepositsQuery.cs:147`).
- **Al cambiar el cliente:**
  - si el depósito tiene una factura en borrador, pasa al cliente nuevo y a su «Facturar a» (`B/Wms.Application/Billing/Common/Services/DepositCustomerBillingChange.cs:68-70`);
  - si la factura ya salió, Facturación debe anularla antes (`B/Wms.Application/Billing/Common/Services/CustomerChangeBillingRules.cs:33-36`).
- **Reglas vigentes:** `DEC-084` dice que el tipo lo asigna CE y que Facturación también puede asignarlo. `DEC-124` D1 lo deja opcional en CE.

**H-243: el panel del depósito en Pendientes › Almacenamiento.**
- «Cliente … · Facturar a …» va en una línea pequeña y atenuada (`F/features/billing/components/PendingDepositPanel.vue:122-127`, `:372-375`).
- El tipo no se muestra, aunque llega al panel (`F/features/billing/contracts/pending-deposit.ts:69`).

**H-245: el importador.**
- El PDF de la factura solo trae «FACTURAR A», con su documento y su teléfono (`B/Wms.Application/Billing/Common/Services/InvoicePdfService.cs:41-46`).
- En almacenamiento, el DETALLE trae la agencia (`B/Wms.Application/Billing/Common/Services/StorageInvoiceDetailFormatter.cs:15-42`).
- La pantalla muestra el cliente y «Facturar a» (`F/features/billing/components/invoice-page/InvoiceDataSection.vue:27-43`).
- Ni el PDF ni la pantalla muestran el importador.
- **Legacy:** no imprimía la factura, porque se hacía en SIIGO. La lista de depósitos por facturar sí mostraba el NIT y el nombre del importador (`L/mod_facturacion/listardepositosfacturar.php:517`).

**H-224: la guía con varios depósitos.**
- Cada guía genera un cobro: una factura con una sola línea de cantidad 1 (`B/Wms.Application/Exits/Common/ExitGuideIssuer.cs:82`, `:112-121`).
- Ese cobro tiene un solo destinatario. Si no se elige uno, es el dueño del primer depósito (`B/Wms.Application/Exits/Common/ExitGuideIssuer.cs:40`, `:110`).
- La tarifa es la del acuerdo solo si todos los depósitos son de un mismo cliente. Si son de varios clientes, se usa la general (`B/Wms.Application/Exits/Common/ExitGuideChargeRules.cs:24`).
- Es la regla «una guía, un cobro» de `DEC-080` AF-33.
- **Legacy:** no cobraba la guía. Solo facturaba la báscula (`L/mod_bascula/facturar.php:71`) y el almacenamiento por depósito.

**H-241: las tarifas por tonelada.**
- El peso se captura en kg.
- Dos fórmulas pasan el peso a toneladas y lo prorratean por saldo (`DEC-093`), sin redondear:
  - la tarifa con mínimo (`B/Wms.Application/Billing/Calculators/WeightRateMinimumFormulaCalculator.cs:38-41`);
  - la de tramos (`B/Wms.Application/Billing/Calculators/TieredFormulaCalculator.cs:63`). Esta no tiene mínimo y cobra tarifa × cantidad (`:46-47`).
- La tarifa por umbral trabaja solo en kg (`B/Wms.Application/Billing/Calculators/WeightThresholdFormulaCalculator.cs:35-37`). Ninguna otra fórmula mezcla unidades.
- Solo el dinero se redondea, a 2 decimales (`B/Wms.Application/Billing/Services/FormulaPricing.cs:64`).
- «¿Cómo se calculó?» muestra el peso en kg (`B/Wms.Application/Billing/Calculators/FormulaExplanation.cs:60`).
- **Legacy:** no pasaba de kg a toneladas (`L/mod_facturacion/listardepositosfacturar.php:690`).

**H-240: Cobros por servicio.**
- La tabla empieza en «N.º SIIGO» (`F/features/billing/components/ServiceChargesTable.vue:54`). No tiene numeración.
- La placa sale sin país en la pantalla (`F/features/billing/components/ServiceChargesTable.vue:75`), en el PDF (`B/Wms.Application/Reports/Pdf/ServiceChargesPdfService.cs:134`) y en el Excel (`F/features/billing/utils/billing-report-export.ts:74`).
- `VehiclePlateTag` ya acepta un país (`F/features/weighbridge/components/VehiclePlateTag.vue:9`). Báscula muestra el nombre del país bajo la placa (`DEC-119` D8).
- El país se elige de un catálogo cerrado de nombres en español (`F/utils/countries.ts:8-27`) y se guarda como texto (`B/Wms.Domain/Entities/Logistics/Vehicle.cs:13`).
- **Legacy:** mostraba la placa con el código de país entre paréntesis (`L/mod_bascula/listarentradas.php:447`).

**H-244: el PDF del grupo de contado.**
- El grupo reparte un N.º SIIGO entre varias facturas (`B/Wms.Application/Billing/Commands/InvoiceGroups/CreateInvoiceGroup.cs:16-21`).
- En «Consolidadas», el grupo es una sola fila, y esa fila es su primera factura (`B/Wms.Application/Billing/Common/Services/InvoiceTabs.cs:176-183`).
- Por eso «Descargar PDF» baja solo esa factura (`F/features/billing/components/InvoiceActionHost.vue:116-117`).
- Solo existe el PDF de una factura (`B/Wms.Api/Controllers/v1/BillingController.cs:474-480`).

**H-246: las líneas de la factura.**
- **En «Facturar»** solo se ajusta el total de cada línea (`F/features/billing/components/InvoiceIssueLinesTable.vue:125-141`), y el backend exige las mismas líneas (`B/Wms.Domain/Entities/Billing/Invoice.cs:467`).
  - En la de contado pagada, las líneas se ven sin edición (`F/features/billing/components/InvoiceIssueDialog.vue:38-39`).
  - En el grupo, todo va en solo lectura (`F/features/billing/components/InvoiceGroupIssueForm.vue:11-12`).
- **Cada línea es de un servicio** del catálogo (`B/Wms.Domain/Entities/Billing/InvoiceItem.cs:14`).
  - Por semilla hay cinco: Báscula, Almacenamiento, Montacargas, Papelería y Guía de salida (`B/Wms.Infrastructure/Persistence/SeedDataExtensions.cs:622-627`).
  - H-255 (2.7) pide que no se creen servicios desde la aplicación.
- **El servicio decide los flujos.**
  - Las pestañas de Facturas cuentan los cuatro servicios de operación (`B/Wms.Application/Billing/Common/Services/InvoiceTabs.cs:80-99`).
  - Cobros por servicio arma sus filas desde las operaciones y suma las líneas del servicio (`B/Wms.Application/Reports/Queries/GetServiceCharges/GetServiceChargesQuery.cs:107-109`).
- **Una línea sin fuente de tarifa** dice «Manual» (`F/features/billing/utils/billing-source-label.ts:20-21`). Es una línea de una operación cuyo valor fijó el operario (`B/Wms.Domain/Entities/Billing/InvoiceItem.cs:33-37`).
- **`DEC-021`:** no se crean facturas a mano. **`DEC-112` D12:** quitó «Agregar cobro del cliente» de «Facturar».
- **Legacy:** tenía un catálogo de cuadrillas, sin cobro (`LS/bodegas_schema.sql:247-254`).

**H-247: Pendientes › Báscula.**
- La fila muestra placa o tiquete, valor, «Facturar a», motivo y fecha, sin pesos (`F/features/billing/components/OtherServicesPendingTab.vue:159-178`; `F/features/billing/contracts/pending.ts:39-56`).
- El panel sí trae bruto, tara y neto (`F/features/billing/components/InvoiceServiceBlock.vue:53-57`).
- El cobro nace con el primer peso (`DEC-122`). Hasta el segundo pesaje, los totales vienen vacíos (`B/Wms.Application/Weighbridge/Common/Services/WeighingTotals.cs:66-67`).

**H-250: el detalle de la factura.**
- Desde 1.200 px son dos columnas (`F/pages/billing/invoices/[id].vue:172`):
  - a la izquierda, las operaciones, el grupo, las líneas, las retenciones y los pagos (`:118-133`);
  - a la derecha, los datos (con el detalle de hasta 1.000 caracteres), el resumen y el historial (`:135-140`).
- La columna derecha queda más larga que la izquierda.
- Una factura de contado que entra a un grupo no recibe fecha (`B/Wms.Domain/Entities/Billing/Invoice.cs:801-819`).

#### c. Problema real

| Hallazgo | Problema real |
|---|---|
| H-218 | **Choca con decisión** (`DEC-084`, `DEC-124` D1) |
| H-224 | **Choca con decisión** (`DEC-080` AF-33), que se amplía (`C-207`) |
| H-240 | **Cambio de alcance menor** |
| H-241 | **Regla que falta** (`C-206`): hoy no hay redondeo de toneladas |
| H-242 | **Cambio de alcance menor**: el API ya lo permite y falta la pantalla |
| H-243 | **Cambio de alcance menor** |
| H-244 | **Defecto confirmado** |
| H-245 | **Cambio de alcance menor** |
| H-246 | **Choca con decisión** (`DEC-021`, que se precisa) |
| H-247 | **Cambio de alcance menor**; el «—» antes del segundo pesaje es la regla de `DEC-122` |
| H-250 | **Cambio de alcance menor** (rediseño) |

#### d. Reglas de negocio y validaciones

1. **El tipo de mercancía (`AF-262`).**
   - Sale de Comercio Exterior por completo: deja de verse y de editarse en «Datos principales».
   - Lo asigna y lo cambia solo Facturación (o Administración), en Pendientes (regla 2).
2. **Cambiar cliente y tipo (`AF-263`).**
   - En el panel del depósito de Pendientes › Almacenamiento, «Cambiar cliente y tipo» abre el diálogo de hoy para cualquier depósito en Borrador o Confirmado.
   - Al cambiar el cliente rigen las reglas de hoy:
     - la factura en borrador pasa al cliente nuevo;
     - la factura que ya salió obliga a anularla antes.
   - Comercio Exterior sigue editando el cliente en «Datos principales».
3. **Franja del panel (`AF-264`).**
   - Al inicio del panel del depósito van Cliente, «Facturar a» y Tipo de mercancía, con rótulo y en texto normal.
   - El dato que falta dice «Sin asignar», en naranja.
   - Facturación tiene ahí «Cambiar» (regla 2).
4. **Importador (`AF-265`).**
   - En el PDF, bajo «FACTURAR A», va «IMPORTADOR:» con el importador de los depósitos de la factura, o «EXPORTADOR:» en exportación.
   - Si los depósitos tienen importadores distintos, van separados por coma.
   - La factura sin depósito, como la de báscula, no lo lleva.
   - El detalle en pantalla lo muestra en la franja de datos (regla 12).
5. **Guía con varios depósitos (`C-203`, `C-207`, `AF-266`, `AF-267`).**
   - Al emitir una guía con dos o más depósitos, el operario elige «Cobro de la guía: una vez por la guía» (por omisión, como hoy) o «uno por cada depósito».
   - **Una vez por la guía:** la regla de hoy.
   - **Uno por cada depósito:**
     - cada depósito genera su cobro, con la tarifa de guía del cliente de ese depósito (su acuerdo o la general);
     - cada cobro va al «Facturar a» de su depósito, como el almacenamiento (`DEC-109`), y se puede cambiar en Pendientes.
6. **Toneladas enteras (`C-206`, `AF-268`, `AF-283`).**
   - En la tarifa con mínimo y en la de tramos, con unidad en toneladas, primero se prorratea el peso del período por saldo (`DEC-093`).
   - Después, las toneladas que se cobran se redondean a enteras, con ,5 hacia arriba: 32,2 t → 32 t; 32,5 t → 33 t.
   - Si el depósito tiene saldo en el período y el redondeo da 0 t, se cobra 1 t. Sin saldo, 0 t.
   - El límite de los tramos se compara con las toneladas ya redondeadas.
   - «¿Cómo se calculó?» muestra los kg y las toneladas redondeadas.
   - La tarifa por umbral (kg) no cambia.
7. **Cobros por servicio (`AF-272`).**
   - La primera columna es «N.º», el número de fila según el orden y los filtros de la vista. Va en pantalla, PDF y Excel.
   - Bajo la placa va el país en siglas ISO de 3 letras: COL, ECU, PER, VEN, etc. «Otro» o sin país no lleva nada.
   - Báscula sigue con el nombre del país (`DEC-119` D8).
8. **PDF del grupo de contado (`AF-282`).**
   - «Descargar PDF» del grupo baja un PDF con su N.º SIIGO, su destinatario y las líneas de todas sus facturas no anuladas.
   - Vale en la fila de «Consolidadas» y en el detalle de cualquiera de sus facturas.
9. **Líneas a mano (`AF-269` a `AF-271`, `AF-274`, `AF-281`).**
   - En «Facturar» de una factura a crédito, antes de poner el N.º SIIGO, «Agregar línea» pide:
     - el servicio: uno de los de la factura, u «Otros servicios»;
     - descripción, cantidad, valor unitario e IVA. El IVA viene del servicio y se puede cambiar.
   - **Otros servicios:** es un servicio nuevo, sembrado con IVA 19 %. Sirve para servicios poco usuales, como una cuadrilla. No se crean otros servicios (H-255).
   - **Quitar:** solo se pueden quitar las líneas agregadas a mano. Las que vienen de una operación no se quitan.
   - **Dónde no hay líneas a mano:** en la de contado pagada ni en el grupo de contado.
   - **Efectos de una línea a mano:**
     - no cambia la pestaña de la factura;
     - no sale en Cobros por servicio;
     - sí sale en el detalle y en el PDF.
   - Anular la factura anula también sus líneas a mano, que no vuelven a Pendientes.
10. **Marcas de la línea (`AF-277`).**
    - La línea de una operación sin fuente de tarifa pasa de «Manual» a «Valor fijado».
    - La línea agregada a mano dice «Agregada a mano», con un lápiz.
11. **Pesos en Pendientes › Báscula (`AF-273`).**
    - La fila tiene las columnas Bruto, Tara y Neto.
    - Sin el segundo pesaje, el peso que falta dice «—», y la fila lleva la etiqueta «Falta 2.º pesaje».
12. **Detalle de la factura (`AF-275`, `AF-276`, `AF-278` a `AF-280`).**
    - **Arriba:** el encabezado de hoy y, debajo, una franja de datos con N.º SIIGO, fecha, vencimiento, cliente, «Facturar a» e importador. La franja no lleva avatar.
    - **En el escritorio, dos zonas:**
      - a la izquierda, en este orden: operaciones, grupo, líneas, retenciones, pagos, «Detalle y observaciones» e historial;
      - a la derecha, el resumen en una columna fija al desplazar, como en «Nueva salida».
    - **Historial:** va al final y plegado, con el número de eventos.
    - **Filas de total:** las de las tablas van en el verde de «Saldo por cobrar».
    - **Celular:** cambian la franja, el resumen (al pie de las líneas) y el historial. Las tablas siguen con desplazamiento lateral (`AF-279`).
    - **Contado en grupo:** la factura no tiene fecha, así que la celda va «—», y el pago se ve y se anula en cada factura, como hoy.

#### e. Impacto

- **Módulos.**
  - Comercio Exterior: «Datos principales» sin el tipo.
  - Salidas: la emisión de la guía.
  - Facturación:
    - Pendientes: el panel del depósito y la pestaña Báscula;
    - «Facturar»;
    - las tarifas por tonelada y «¿Cómo se calculó?»;
    - el detalle y el PDF de la factura, y el PDF del grupo.
  - Reportes: Cobros por servicio.
  - Administración: el catálogo de servicios, con «Otros servicios».
- **Reportes y PDF.**
  - El PDF de la factura lleva el importador.
  - Hay un PDF de grupo nuevo.
  - Cobros por servicio lleva la numeración y el país, y no suma las líneas a mano de «Otros servicios».
- **Datos en staging.**
  - Los tipos ya asignados se conservan.
  - Las guías ya emitidas no cambian.
  - Al aplicarse el redondeo, se recalculan los borradores de almacenamiento con período abierto. Las facturas emitidas no cambian.
  - Se siembra el servicio «Otros servicios».
  - El país de los vehículos importados del legacy puede venir con otro formato que el del catálogo (§7).
- **Decisiones vigentes (§4).**
  - Se enmiendan:
    - `DEC-084` y `DEC-124` D1: el tipo lo asigna solo Facturación;
    - `DEC-080` AF-33: la guía puede generar un cobro por depósito;
    - `DEC-093`: las toneladas se redondean después del prorrateo.
  - Se precisa `DEC-021`: no se crean facturas a mano, pero una factura a crédito admite líneas a mano antes del N.º SIIGO.
  - Se aplican sin cambio:
    - `DEC-112` D12: no se agregan cobros pendientes en «Facturar»;
    - `DEC-119` D8: Báscula sigue con el nombre del país;
    - `DEC-109`, `DEC-115` y `DEC-122`.
- **Roles (`DEC-005`, `DEC-030`).**
  - Comercio Exterior deja de asignar el tipo. El retiro lo decidió el usuario (`AF-262`), a pedido de los operarios (H-218).
  - Cambiar el cliente y el tipo, y agregar líneas, quedan para Facturación y Administración, como el resto de Facturación.
- **DIAN.**
  - La factura electrónica se emite en SIIGO. Las líneas a mano y el importador son control interno y deben coincidir con lo que se emite en SIIGO.
  - El cobro de la guía y el redondeo de toneladas son reglas comerciales.
  - No se identificó una obligación de un depósito habilitado que cambie.

#### f. Requerimientos

**RQ-233 — El tipo de mercancía sale de Comercio Exterior** (H-218; `AF-262`)
- «Datos principales» del depósito no muestra ni pide el tipo de mercancía, en ningún estado.
- Guardar los datos principales no cambia el tipo que el depósito ya tiene.

**RQ-234 — Facturación cambia el cliente y el tipo desde Pendientes** (H-242; `AF-263`)
- En el panel de cualquier depósito en Borrador o Confirmado de Pendientes › Almacenamiento, «Cambiar cliente y tipo» abre el diálogo con los valores actuales y guarda los nuevos.
- Si el depósito tiene una factura en borrador, esa factura pasa al cliente nuevo.
- Si tiene una factura emitida, el cambio de cliente se rechaza con el mensaje de hoy.
- *Precisado el 2026-12-21 por el plan cerrado de f07 (D7 y D12):*
  - *solo impide el cambio la factura del período abierto, si ya está emitida o es consolidada; una emitida de un período anterior no lo impide y conserva su cliente;*
  - *el borrador de un período cerrado también pasa al cliente nuevo y a su «Facturar a», con los valores que ya tenía, sin recalcular.*
- Lo pueden hacer Facturación y Administración.

**RQ-235 — Franja de cliente, «Facturar a» y tipo en Pendientes** (H-243; `AF-264`)
- El panel del depósito empieza con Cliente, Facturar a y Tipo de mercancía, con rótulo y en texto normal.
- Un dato vacío dice «Sin asignar» en naranja.
- La franja tiene «Cambiar» (RQ-234).

**RQ-236 — Importador o exportador en la factura** (H-245; `AF-265`)
- El PDF de una factura con depósitos lleva, bajo «FACTURAR A», «IMPORTADOR:» con el importador de sus depósitos, o «EXPORTADOR:» en exportación. Si son varios, van separados por coma.
- La factura sin depósito no lleva la línea.
- El detalle en pantalla muestra el mismo dato en la franja.

**RQ-237 — Guía con varios depósitos: un cobro por guía o uno por depósito** (H-224; `C-203`, `C-207`, `AF-266`, `AF-267`)
- Al emitir una guía con dos o más depósitos, aparece «Cobro de la guía» con «Una vez por la guía» (elegida por omisión) y «Uno por cada depósito».
- Con «Una vez por la guía», el resultado es igual al de hoy.
- Con «Uno por cada depósito», nace un cobro por depósito, con la tarifa de guía del cliente de ese depósito, destinado a su «Facturar a».
- Cada cobro aparece en Pendientes y se puede facturar por separado o consolidar.
- Con un solo depósito, la opción no aparece.

**RQ-238 — Toneladas enteras en las tarifas por tonelada** (H-241; `C-206`, `AF-268`, `AF-283`)
- Con la tarifa con mínimo o la de tramos en toneladas, las toneladas de cada período se redondean después del prorrateo:
  - 32,2 t → 32 t;
  - 32,5 t → 33 t;
  - 0,4 t con saldo → 1 t;
  - sin saldo → 0 t.
- El límite de los tramos se compara con las toneladas redondeadas.
- «¿Cómo se calculó?» muestra los kg y las toneladas cobradas.
- La tarifa por umbral y las demás fórmulas dan el mismo resultado que hoy.

**RQ-239 — Numeración y país en Cobros por servicio** (H-240; `AF-272`)
- La pantalla, el PDF y el Excel empiezan con «N.º», que va de 1 al número de filas, según el orden y los filtros.
- Bajo la placa va la sigla ISO de 3 letras del país del vehículo. Con «Otro» o sin país, no va nada.

**RQ-240 — PDF del grupo de contado** (H-244; `AF-282`)
- «Descargar PDF» en la fila de un grupo de «Consolidadas», o en el detalle de cualquiera de sus facturas, baja un PDF con:
  - el N.º SIIGO y el destinatario del grupo;
  - las líneas de todas sus facturas no anuladas;
  - el total del grupo.
- Una factura que no está en un grupo baja su PDF, como hoy.

**RQ-241 — Líneas a mano en «Facturar» de crédito** (H-246; `AF-269` a `AF-271`, `AF-274`, `AF-277`, `AF-281`)
- **Agregar.** En «Facturar» de una factura a crédito sin N.º SIIGO, «Agregar línea» pide servicio, descripción, cantidad, valor unitario e IVA.
  - El servicio es uno de los de la factura u «Otros servicios».
  - El IVA viene del servicio y se puede cambiar.
  - Al guardar, la factura suma la línea.
- **Quitar.** Una línea agregada a mano se puede quitar antes del N.º SIIGO. Una línea de una operación no tiene «Quitar».
- **Contado y grupos.** La de contado pagada y el grupo de contado no tienen «Agregar línea».
- **Otros servicios.** Existe por semilla, con IVA 19 %.
  - Una línea de este servicio no cambia la pestaña de la factura.
  - No aparece en Cobros por servicio.
- **Marcas.** En el detalle y en «Facturar», la línea agregada a mano dice «Agregada a mano», y la de una operación sin tarifa, «Valor fijado».

**RQ-242 — Pesos en Pendientes › Báscula** (H-247; `AF-273`)
- La fila tiene Bruto, Tara y Neto.
- Antes del segundo pesaje, el peso que falta dice «—», y la fila lleva «Falta 2.º pesaje».
- *Cambiado el 2026-12-21 por el plan cerrado de f07 (D8 y D27): la lista no suma columnas. Bruto, Tara y Neto dejan de salir con «—» cuando el peso existe, y «Falta 2.º pesaje» va en el panel, junto a los pesos.*

**RQ-243 — Detalle de la factura rediseñado** (H-250; `AF-275`, `AF-276`, `AF-278` a `AF-280`)
- En el escritorio, la página tiene la franja de datos arriba, el contenido a la izquierda y el resumen en una columna a la derecha, fija al desplazar.
- El historial va al final, plegado, con el número de eventos, y se abre con un clic.
- La franja no lleva avatar.
- En el celular, las tablas se desplazan de lado, como hoy.
- La factura de contado en grupo muestra «—» en la fecha.

> - **Agregado el 2026-12-20 (`M-220` del plan maestro de implementación del sprint 12):** `RQ-259`, para que lo que Facturación configura después del alta rápida de un cliente llegue al borrador abierto. Está en el anexo B de `planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md`, en el frente f07; el resto del análisis no cambia.

#### g. Pantallas

| Pantalla | Cambio | RQ | Diseño |
|---|---|---|---|
| CE › «Datos principales» | Sin el tipo | RQ-233 | — |
| Salidas › emisión de la guía | «Cobro de la guía» con dos opciones | RQ-237 | — |
| Pendientes › Almacenamiento › panel | Franja y «Cambiar cliente y tipo» | RQ-234, RQ-235 | — |
| Pendientes › Báscula | Columnas de pesos | RQ-242 | — |
| «Facturar» (crédito) | «Agregar línea» y «Quitar» | RQ-241 | — |
| Detalle de la factura | Rediseño | RQ-236, RQ-243 | [Crédito](https://claude.ai/artifact/SiteLmwCoSxYYTw8Yjdz4C#artboard-FacturaCredito), [Contado en grupo](https://claude.ai/artifact/SiteLmwCoSxYYTw8Yjdz4C#artboard-FacturaContado), [Móvil](https://claude.ai/artifact/SiteLmwCoSxYYTw8Yjdz4C#artboard-FacturaMovil) |
| PDF de la factura y del grupo | Importador; PDF del grupo | RQ-236, RQ-240 | — |
| Reportes › Cobros por servicio | «N.º» y país | RQ-239 | — |

El diseño está en la página «2.6 Factura» del lienzo «Sprint 12 · Rediseños de la fase 2». Versión aprobada del lienzo: `1797724172-aafe` (`AF-277` a `AF-280`). Las demás pantallas usan patrones aprobados: PI-22, la franja del detalle y `VehiclePlateTag`.

#### h. Decisiones

`AF-262` a `AF-284` (sección 3), y `C-203`, `C-206` y `C-207` de la fase 1. La sección se aprobó el 2026-12-19 (`AF-284`).

#### i. Pendientes

- Para la fase 3 (§7):
  - revisar en staging el país de los vehículos importados del legacy y llevarlo al catálogo antes de mostrar las siglas;
  - estimar cuántos borradores de almacenamiento recalcula el redondeo de toneladas.

### 2.7. Reportes, menú y configuración

#### a. Alcance

| Hallazgo | Tema |
|---|---|
| H-228 | «Cliente» en lugar de «Destinatario» en el Diario de salidas |
| H-252 | «Póliza» pasa al grupo «Facturación» del menú (`C-204`) |
| H-253 | Diario de ingresos sin pesos y con la planilla en columna (`C-205`; choca con `DEC-054`) |
| H-254 | Select con buscador para el depósito en Movimientos por depósito |
| H-255 | Sin «Nuevo servicio» en Administración › Servicios |

El inventario en el menú (solo en Reportes, `AF-255`) quedó en la 2.5, y la planilla por entrada (RQ-223), en la 2.4.

#### b. Hoy

**H-228: el Diario de salidas.**
- La columna muestra el cliente del depósito (`B/Wms.Application/Warehouse/Queries/GetDailyOutgoingGoodsReport/GetDailyOutgoingGoodsReportHandler.cs:213`).
- El PDF la llama «Cliente» (`B/Wms.Application/Warehouse/Common/Services/DailyOutgoingGoodsPdfService.cs:198`). La pantalla y el Excel la llaman «Destinatario» (`F/pages/reports/daily-outgoing-goods.vue:428`; `F/features/reports/utils/daily-outgoing-goods-excel.ts:57`).
- **Legacy:** la columna decía «CLIENTE» (`L/mod_inventario/reportediariosalidas.php:376`).

**H-252: «Póliza» en el menú.**
- Está en Reportes › Aduana, para Administración, Comercio Exterior y Facturación (`F/components/layout/menu-model.ts:185`).
- Los reportes del grupo «Facturación» son solo para Administración y Facturación (`F/components/layout/menu-model.ts:195-197`).
- **Legacy:** la póliza estaba en el menú de reportes de inventario (`L/mod_inventario/inicioreportes.php:142`).

**H-253: el Diario de ingresos.**
- La pantalla, el PDF y el Excel tienen «Peso manifiesto Kg» y «Neto báscula Kg», con sus totales:
  - pantalla: `F/pages/reports/daily-incoming-goods.vue:363`, `:368`;
  - PDF: `B/Wms.Application/Warehouse/Common/Services/DailyIncomingGoodsPdfService.cs:187-188`;
  - Excel: `F/features/reports/utils/daily-incoming-goods-excel.ts:99-100`.
- La planilla ya es una columna (`F/features/reports/utils/daily-incoming-goods-excel.ts:95`), pero repite la del depósito en cada fila. La 2.4 la pasa a la entrada (RQ-223).
- `DEC-054` fija el diario «con el manifiesto DIAN y el peso de manifiesto», con las firmas, entre ellas «Recibí conforme DIAN».
- **Legacy:** traía «No. Planilla de Envio» y «PESO Kg», con su total (`L/mod_inventario/reportediario.php:354`, `:358`).

**H-254: Movimientos por depósito.**
- El número de depósito es un campo de texto obligatorio (`F/pages/reports/warehouse-movements.vue:200-202`). El enlace de Comercio Exterior lo llena con `?deposito=` (`F/pages/reports/warehouse-movements.vue:97-99`).
- Ya existe un select de depósitos con búsqueda en el servidor (`F/features/warehouse/components/WarehouseDepositSelect.vue:3-5`). Por omisión trae solo depósitos con existencias (`B/Wms.Api/Controllers/v1/WarehouseController.cs:474`), y es solo para Administración y Bodega (`B/Wms.Domain/Security/WmsPolicyRoles.cs:52`).
- El reporte lo ven Administración, Comercio Exterior y Facturación (`F/components/layout/menu-model.ts:174`).
- **Legacy:** el kardex buscaba el depósito mientras se escribía el número (`L/mod_inventario/kardex.php:185`).

**H-255: los servicios.**
- «Nuevo servicio» crea un servicio (`F/pages/admin/services/index.vue:185`) por el API, con el permiso de configuración (`B/Wms.Api/Controllers/v1/ServiceController.cs:36-37`).
- Los servicios de los flujos existen por semilla (`B/Wms.Infrastructure/Persistence/SeedDataExtensions.cs:622-627`). La 2.6 siembra «Otros servicios» (`AF-274`).

#### c. Problema real

| Hallazgo | Problema real |
|---|---|
| H-228 | **Defecto confirmado** (PI-07): la misma columna tiene dos nombres |
| H-252 | **Cambio de alcance menor** |
| H-253 | **Choca con decisión** (`DEC-054`) |
| H-254 | **Cambio de alcance menor** |
| H-255 | **Cambio de alcance menor** |

#### d. Reglas de negocio y validaciones

1. **Diario de salidas (H-228).** La columna se llama «Cliente» en la pantalla, el PDF y el Excel. El dato no cambia.
2. **«Póliza» (`C-204`, `AF-286`).**
   - Pasa al grupo «Facturación» de Reportes y sale de «Aduana».
   - La siguen viendo Administración, Comercio Exterior y Facturación. Comercio Exterior ve ese grupo solo con «Póliza».
3. **Diario de ingresos (`C-205`, `AF-285`).**
   - No lleva columnas de peso ni totales de peso, ni en pantalla, ni en PDF, ni en Excel.
   - Conserva el manifiesto, el total de vehículos y las firmas.
   - La planilla de envío va en su columna, con la de cada entrada (RQ-223).
4. **Movimientos por depósito (`AF-287`).**
   - El número de depósito se elige en un select con búsqueda.
   - Ofrece todos los depósitos no anulados, también los ya despachados, del más reciente al más antiguo.
   - Se busca por número o por cliente.
   - El enlace con `?deposito=` lo deja elegido y consulta, como hoy.
5. **Servicios (`AF-288`).**
   - Administración › Servicios no tiene «Nuevo servicio».
   - Editar, activar y desactivar siguen como hoy.
   - El API sigue aceptando la creación.

#### e. Impacto

- **Módulos.**
  - Reportes: el Diario de salidas, el Diario de ingresos y Movimientos por depósito.
  - El menú.
  - Administración › Servicios.
- **Reportes y PDF.**
  - El Diario de ingresos pierde las columnas de peso en sus tres salidas.
  - El Diario de salidas cambia el nombre de una columna en la pantalla y el Excel.
- **Datos en staging.** Sin cambios: son textos, columnas, menú y filtros.
- **Decisiones vigentes (§4).**
  - Se enmienda `DEC-054`: el diario de ingresos ya no lleva el peso de manifiesto.
  - Se aplica PI-07 sin cambiarlo.
  - Se actualiza la ubicación de «Póliza» que fijó P-PREQA D24.
- **Roles (`DEC-005`, `DEC-030`).**
  - Sin cambio en «Póliza».
  - El select de Movimientos por depósito debe servir a los tres roles del reporte. El select de hoy es solo de Administración y Bodega (§7).
- **DIAN.**
  - El Diario de ingresos lleva la firma «Recibí conforme DIAN».
  - No se encontró una norma que exija el peso en él, pero queda como pendiente para confirmar con el cliente (§5).

#### f. Requerimientos

**RQ-244 — «Cliente» en el Diario de salidas** (H-228)
- La pantalla, el PDF y el Excel del Diario de salidas tienen la columna «Cliente», con el cliente del depósito.
- No hay columna «Destinatario».

**RQ-245 — «Póliza» en el grupo «Facturación»** (H-252; `C-204`, `AF-286`)
- Reportes › Facturación tiene «Póliza», y Reportes › Aduana ya no la tiene.
- Un usuario de Comercio Exterior ve el grupo «Facturación» con «Póliza», y la abre como hoy.

**RQ-246 — Diario de ingresos sin pesos** (H-253; `C-205`, `AF-285`)
- La pantalla, el PDF y el Excel no tienen «Peso manifiesto Kg», «Neto báscula Kg» ni sus totales.
- Conservan el manifiesto, el total de vehículos y las firmas.
- La planilla de envío va en su columna, por entrada (RQ-223).

**RQ-247 — Depósito con búsqueda en Movimientos por depósito** (H-254; `AF-287`)
- El filtro «Número de depósito» es un select.
  - Al escribir, busca por número o por cliente entre los depósitos no anulados, con o sin existencias.
  - Ordena del más reciente al más antiguo.
- Lo usan Administración, Comercio Exterior y Facturación.
- El enlace con `?deposito={N}` abre el reporte con ese depósito elegido y consultado.

**RQ-248 — Sin «Nuevo servicio»** (H-255; `AF-288`)
- Administración › Servicios no muestra «Nuevo servicio».
- «Editar», «Activar» y «Desactivar» funcionan como hoy.

#### g. Pantallas

| Pantalla | Cambio | RQ |
|---|---|---|
| Reportes › Diario de salidas | Columna «Cliente» | RQ-244 |
| Menú › Reportes | «Póliza» en «Facturación» | RQ-245 |
| Reportes › Diario de ingresos | Sin pesos; planilla por fila | RQ-246 |
| Reportes › Movimientos por depósito | Select con búsqueda | RQ-247 |
| Administración › Servicios | Sin «Nuevo servicio» | RQ-248 |

Ninguna requiere diseño previo: usan patrones aprobados.

#### h. Decisiones

`AF-285` a `AF-289` (sección 3), y `C-204` y `C-205` de la fase 1. La sección se aprobó el 2026-12-19 (`AF-289`).

#### i. Pendientes

- **Para el cliente (§5):** confirmar que la DIAN no pide el peso en el Diario de ingresos.
- **Para la fase 3 (§7):** el select de RQ-247 necesita una fuente de depósitos que puedan consultar Comercio Exterior y Facturación.

### 2.8. Transversales: alertas y acciones visibles

#### a. Alcance

| Hallazgo | Tema |
|---|---|
| H-201 | Los correos de alerta se repiten (PR-203, no aprobada: dos alternativas) |
| H-208 | Dos acciones visibles en los historiales de Báscula (choca con `DEC-119` D19 y P-F03UI D6) |
| H-215 | Otro color para «Finalizar montacargas» en Recepción |
| H-223 | «Confirmar» visible en el detalle del depósito (choca con P-F05 D39) |
| H-237 | Dos acciones visibles en Salidas de CE y «Completar» en los borradores (choca con P-F06 D10 y P-F03UI D6) |
| H-249 | Dos acciones visibles en Facturas y Archivadas (roza `DEC-100` y P-F03UI D6) |

#### b. Hoy

**H-201: los correos de alerta.**
- **Alertas de Bodega:**
  - El job revisa cada 60 s (`B/Wms.Api/BackgroundJobs/WarehouseDelayAlertBackgroundService.cs:16-22`).
  - Hay un reloj por camión en recepción y uno por salida en cargue y en salida de patio.
  - Cada reloj manda un correo en amarillo y otro en rojo, a Bodega y Comercio Exterior (`B/Wms.Domain/Notifications/NotificationTypeCatalog.cs:42-44`).
  - Un depósito con cinco camiones manda diez correos.
- **Control de repetidos:**
  - Hoy se guarda una fila por registro, inicio del reloj y nivel (`B/Wms.Infrastructure/Persistence/Configurations/Warehouse/WarehouseDelayAlertConfiguration.cs:25-27`; `B/Wms.Application/Warehouse/Alerts/WarehouseDelayAlertService.cs:80-111`).
  - Si el reloj vuelve a empezar, se vuelve a avisar. Eso pasa, por ejemplo, al reabrir y confirmar de nuevo una salida (`B/Wms.Domain/Entities/Warehouse/GoodsExit.cs:146-161`) o al cambiar la fecha del pesaje.
- **Cómo se envía:** un solo correo, con todos los destinatarios en «Para» (`B/Wms.Infrastructure/Services/EmailService.cs:162-173`).
- **Otros tipos con correo:**
  - «Semana sin tasa registrada» (`B/Wms.Domain/Notifications/NotificationTypeCatalog.cs:114-116`) no controla repetidos. Sale cada vez que se calcula el almacenamiento de un depósito con la tasa de respaldo: al confirmar, al clasificar, en cada recálculo y en el job (`B/Wms.Application/Billing/Common/Services/StorageBillingNotifier.cs:280-298`).
  - «Factura por vencer» sale una vez por factura (`B/Wms.Application/Billing/Jobs/BillingJobService.cs:308-357`).
  - Los demás salen uno por evento.
- **Resumen diario:** no existe.
- **Legacy:** no mandaba correos.

**AG-203: las acciones de las tablas.**
- **La regla:** con más de tres acciones posibles por tabla, todas van al menú ⋮ (PI-08 y P-F03UI D6; `F/types/app-row-actions.ts:19`; `F/components/app/AppRowActions.vue:41`).
- **Historiales de Báscula (H-208):**
  - Hay seis acciones posibles: Ver en pantalla completa, Editar, Repesar, Cerrar sin repesaje, Imprimir y Anular (`F/features/weighbridge/components/WeighbridgeHistoryActions.vue:36-48`).
  - Todas van en el ⋮ (`DEC-119` D19), así que no se ve ninguna sin abrirlo.
- **Bodega › Recepción (H-215):**
  - Hay tres acciones posibles, y se ven como botones grises de solo ícono: «Completar recepción», «Montacargas» y «Finalizar montacargas» (`F/pages/warehouse/receptions/index.vue:70-74`; `F/components/app/AppRowActions.vue:108-119`).
  - No existe «pausar»: el uso está en curso o terminado (`F/features/warehouse/contracts/forklift.ts:7`).
- **Detalle del depósito en CE (H-223):** a la vista están «Volver» y «Acciones». «Confirmar» es la primera opción del menú, solo en Borrador (`F/features/foreign-trade/components/DepositDetailHeader.vue:71-83`, `:173-184`; P-F05 D39).
- **Salidas de CE (H-237):**
  - Hay ocho acciones posibles: Ver, Editar, Descargar guía, PDF por depósito, Cambiar modo de pago, Anular guía, Reabrir y Cancelar (`F/features/exits/composables/useExitActions.ts:74-90`).
  - Todas van en el ⋮, incluido «Ver».
  - «Completar» no existe.
- **Facturas y Archivadas (H-249):**
  - A la vista está «Pagar ▾», si la factura es pagable (`F/features/billing/components/invoice-table/InvoiceTableRowActions.vue:43-70`; `DEC-100`).
  - En el ⋮ van Facturar, Ver detalle, Asignar o Corregir N.º SIIGO, Editar, Descargar PDF y Anular (`F/features/billing/utils/invoice-action-rules.ts:111-126`).
  - Archivadas usa la misma tabla (`F/pages/billing/invoices/archived.vue:19`).

#### c. Problema real

| Hallazgo | Problema real |
|---|---|
| H-201 | **Regla que falta**: hoy nada evita los correos repetidos cuando el reloj vuelve a empezar, ni los de «Semana sin tasa» |
| H-208 | **Choca con decisión** (`DEC-119` D19, PI-08) |
| H-215 | **Cambio de alcance menor**: ningún plan fija el color |
| H-223 | **Choca con decisión** (P-F05 D39) |
| H-237 | **Choca con decisión** (P-F06 D10, PI-08) |
| H-249 | **Choca con decisión** (`DEC-100`, PI-08) |

#### d. Reglas de negocio y validaciones

1. **Correos de Bodega (`AF-294`).**
   - Cada camión en recepción y cada salida en cargue o en salida de patio manda un solo correo, cuando su reloj llega a rojo.
   - No se repite aunque el reloj vuelva a empezar: al reabrir la salida o al cambiar la fecha del pesaje.
   - La app sigue mostrando el amarillo y el rojo, como hoy.
2. **«Semana sin tasa registrada» (`AF-295`).**
   - Manda un solo correo por cada semana sin tasa, para todos los depósitos que la usan.
   - No vuelve a salir hasta que falte la tasa de otra semana.
   - Los demás tipos siguen como hoy.
3. **Acciones visibles (`AF-290`).**
   - Con más de tres acciones posibles por tabla, la fila muestra sus dos acciones principales según su estado, y el ⋮ con las demás.
   - Con tres o menos, todas se ven, como hoy.
   - Cada pantalla define sus dos principales. Por ahora la regla aplica a los historiales de Báscula, a Salidas y a Facturas. Las demás tablas siguen como hoy hasta que se pida.
4. **Historiales de Báscula (`AF-291`).**
   - A la vista van «Imprimir» y, según el estado, «Cerrar sin repesaje» o «Repesar».
   - Si no aplica ninguna de las dos, solo «Imprimir».
5. **Salidas de CE (`AF-292`).**
   - A la vista va «Ver», y como segunda, «Completar» en Borrador o «Descargar guía» si la salida tiene guía.
   - En todo borrador, «Editar» pasa a llamarse «Completar», con ese tooltip, y lleva a la misma pantalla.
6. **Facturas y Archivadas (`AF-293`).**
   - En Facturas, la primera es «Pagar ▾» si la factura es pagable, y si no, «Ver detalle».
   - La segunda es «Facturar» si la factura espera su N.º SIIGO, y si no, «Descargar PDF».
   - En Archivadas van «Ver detalle» y «Descargar PDF».
7. **Montacargas (`AF-296`).** «Finalizar montacargas» va en naranja (warn), con su ícono, y «Montacargas» sigue gris. En el celular, el botón con texto también va en naranja.
8. **Confirmar el depósito (`AF-297`).** En Borrador, «Confirmar» es un botón principal junto a «Acciones», y sale del menú.

#### e. Impacto

- **Módulos.**
  - Notificaciones: el job de Bodega y el aviso de «Semana sin tasa».
  - Báscula: los tres historiales.
  - Bodega: Recepción.
  - Comercio Exterior: el detalle del depósito y Salidas.
  - Facturación: Facturas y Archivadas.
- **Reportes y PDF.** Sin cambio.
- **Datos en staging.**
  - Las alertas ya enviadas no se reenvían.
  - Para no repetir, el control debe recordar a quién ya se avisó, aunque el reloj vuelva a empezar (§7).
- **Decisiones vigentes (§4).**
  - Se enmiendan:
    - PI-08 y P-F03UI D6, con la regla de las dos acciones principales;
    - `DEC-119` D19 (Báscula);
    - P-F06 D10 (Salidas);
    - `DEC-100` (Facturas);
    - P-F05 D39 (Confirmar).
  - Se precisan P-F04 D35 y D36, sobre un aviso por nivel: el correo sale solo en rojo y una vez por registro.
  - Sin cambio: `DEC-070` (destinatarios por rol).
- **Roles.** Sin cambio: cada acción conserva sus roles.
- **DIAN.** Sin efecto. Son avisos internos y la forma de mostrar las acciones.

#### f. Requerimientos

**RQ-249 — Un correo por registro de Bodega, en rojo** (H-201, PR-203; `AF-294`)
- Un camión en recepción manda un solo correo, cuando su reloj llega a rojo, y lo mismo una salida en cargue o en salida de patio. No manda correo en amarillo.
- Si la salida se reabre y se confirma de nuevo, o si cambia la fecha del pesaje, no sale otro correo para ese registro.
- Las notificaciones de la app muestran el amarillo y el rojo, como hoy.

**RQ-250 — «Semana sin tasa» una vez** (H-201; `AF-295`)
- Cuando una semana no tiene tasa, sale un solo correo de «Semana sin tasa registrada», aunque se calculen varios depósitos o se recalculen.
- Si falta la tasa de otra semana, sale otro correo.

**RQ-251 — Dos acciones principales visibles** (H-208, H-237, H-249; `AF-290` a `AF-293`)
- **Historiales de Báscula:** se ve «Imprimir» y, según el estado, «Cerrar sin repesaje» o «Repesar», además del ⋮ con las demás.
- **Salidas de CE:**
  - Se ve «Ver» y, según el estado, «Completar» (en Borrador) o «Descargar guía» (con guía), además del ⋮.
  - En un borrador no aparece «Editar». «Completar» tiene ese tooltip y abre el formulario.
- **Facturas:** se ven «Pagar ▾» (o «Ver detalle» si no es pagable) y «Facturar» (si espera su N.º SIIGO) o «Descargar PDF», además del ⋮.
- **Archivadas:** se ven «Ver detalle» y «Descargar PDF», además del ⋮.
- Una acción visible no se repite en el ⋮.
- Las demás tablas no cambian.

**RQ-252 — «Finalizar montacargas» en naranja** (H-215; `AF-296`)
- En Bodega › Recepción, una fila con un uso en curso muestra «Finalizar montacargas» en naranja, en el escritorio y en el celular.
- «Montacargas» sigue gris.

**RQ-253 — «Confirmar» visible en el depósito** (H-223; `AF-297`)
- En un depósito en Borrador, el encabezado muestra «Confirmar» como botón principal junto a «Acciones», con los requisitos de hoy.
- El menú «Acciones» ya no tiene «Confirmar».
- En otros estados no aparece.

#### g. Pantallas

| Pantalla | Cambio | RQ |
|---|---|---|
| Báscula › historiales de entradas, salidas y solo báscula | Dos acciones visibles | RQ-251 |
| CE › Salidas | «Ver» y la acción del estado; «Completar» | RQ-251 |
| Facturación › Facturas y Archivadas | Dos acciones visibles | RQ-251 |
| Bodega › Recepción | «Finalizar montacargas» en naranja | RQ-252 |
| CE › detalle del depósito | «Confirmar» visible | RQ-253 |
| Correos | Bodega solo en rojo, una vez; «Semana sin tasa», una vez | RQ-249, RQ-250 |

Ninguna requiere diseño previo: usan `AppRowActions` y los botones del encabezado que ya existen.

#### h. Decisiones

`AF-290` a `AF-298` (sección 3). La sección se aprobó el 2026-12-19 (`AF-298`).

#### i. Pendientes

- **Para la fase 3 (§7):** decidir cómo se recuerda el aviso enviado por registro, porque la clave de hoy incluye el inicio del reloj. Es una decisión técnica, no funcional.

### 2.9. Auditoría e indicadores del negocio

#### a. Alcance

| Hallazgo | Tema |
|---|---|
| H-256 | Rediseñar la auditoría para una persona no técnica. Debe mostrar qué pasó con un depósito o con una entrada de solo báscula, con el motivo y quién lo hizo, con foco en el dinero y en los datos que pueden causar sanciones de la DIAN. Con `C-208`: el volumen, y que solo la vea la administración o un superusuario (choca con `DEC-030`) |
| H-257 | Una vista exclusiva para el dueño y el administrador. Debe mostrar el flujo de dinero, la facturación por cliente y por servicio, la mercancía que más se mueve, el control del personal y lo que proponga el análisis (choca con `DEC-089` y con `DEC-030`) |

#### b. Hoy

**H-256: la auditoría.**
- **Qué se registra.**
  - Al guardar, se agrega una fila por cada alta, cambio o baja de una entidad auditable (`B/Wms.Infrastructure/Persistence/AppDbContext.cs:136-150`, `:189-257`). Hay 69 tipos de registro marcados.
  - Cada fila lleva usuario, acción, tabla, Id del registro, descripción, valor anterior y nuevo, IP y fecha (`B/Wms.Domain/Entities/Administration/AuditLog.cs:8-17`).
  - Nunca se guardan la contraseña ni la firma del conductor (`B/Wms.Infrastructure/Persistence/AuditPayloadBuilder.cs:21-60`).
- **El motivo.** Existe solo si la operación lo describe (`B/Wms.Domain/Contracts/IAuditContext.cs:8-17`).
- **Sin usuario no hay fila** (`B/Wms.Infrastructure/Persistence/AppDbContext.cs:194`), así que los jobs no auditan (`DEC-055`).
- **Volumen.**
  - Lo mayor es la carga del legacy, con un alta por entidad importada (`B/Wms.Application/Administration/LegacyImport/Commands/ImportLegacyFile/ImportLegacyFileCommandHandler.cs:49`).
  - Siguen Báscula, el inventario (movimientos y saldos), la facturación (cada recálculo) y las impresiones.
  - No hay purga (índices en `B/Wms.Infrastructure/Persistence/Configurations/Administration/AuditLogConfiguration.cs:54-60`).
  - No se contaron filas, porque estimarlo exigiría leer una base con datos reales.
- **La página `/admin/audit`.**
  - Es solo de Administración (`F/pages/admin/audit/index.vue:23`; API `AdminOnly`, `B/Wms.Api/Controllers/v1/AdministrationController.cs:108-109`).
  - Sus columnas son Fecha, Usuario, Acción, Tabla, Registro y Descripción. El Excel suma la IP.
  - Filtra por fechas, usuario, acción, tabla y registro (`B/Wms.Application/Administration/Queries/GetAuditLogs/GetAuditLogsQuery.cs:11-19`).
  - No hay vista por depósito: cada fila es una entidad hija, con su propio Id y el nombre técnico de la tabla.
  - Ninguna pantalla enlaza a ella. Está en el menú de Administración (`F/components/layout/menu-model.ts:266-271`).
- **Correcciones de pesos.** Su peso anterior y su motivo se ven solo aquí (`DEC-124` D9).
- **Roles y cuentas.**
  - Hay seis roles y no hay permisos por usuario (`B/Wms.Domain/Enums/SystemRolesCode.cs:3-11`; `DEC-030`).
  - Administración está en todas las políticas y es el único rol de `AdminOnly` (`B/Wms.Domain/Security/WmsPolicyRoles.cs:46-140`).
  - No hay usuario para la DIAN.
  - El administrador inicial lo crea una semilla con los datos de la configuración del servidor (`B/Wms.Api/Common/Identity/BootstrapAdminSeeder.cs:20-30`). Su contraseña es provisional y la app obliga a cambiarla al entrar (`:71`; `F/middleware/auth.global.ts:70-76`).
  - «Olvidé mi contraseña» envía el enlace por correo solo a las cuentas de Administración (`B/Wms.Application/Auth/Commands/RequestPasswordReset/RequestPasswordResetHandler.cs:41-54`; CHG-51).
  - La lista de usuarios y la de roles son de Administración (`B/Wms.Api/Controllers/v1/UserController.cs:33-34`; `B/Wms.Api/Controllers/v1/AdministrationController.cs:37`).
- **Legacy.**
  - Su tabla `auditoria` guarda módulo, registro, usuario, IP, fecha y acción, sin valores (`LS/bodegas_schema.sql:60-71`).
  - Solo la escriben el inicio de sesión (`LS/aut_verifica.inc.php:96-99`) y el alta de clientes (`L/mod_clientes/registrarcliente.php:107`).

**H-257: la vista del dueño.**
- **Estadísticas.** Existe `GET /reports/statistics`, por semana, mes o año (`B/Wms.Api/Controllers/v1/ReportController.cs:21-22`, `:151-159`; `B/Wms.Application/Reports/Common/DTOs/OperationalStatisticsDto.cs:3-55`).
  - El bloque de facturación llega solo a Administración (`B/Wms.Application/Reports/Common/StatisticsVisibility.cs:12-13`).
  - La página está oculta y redirige a `/` (`F/pages/reports/statistics.vue:14-17`; `F/components/layout/menu-model.ts:37-40`).
- **Reportes de facturación.**
  - Facturación anual lista las facturas con N.º SIIGO por mes, sin agregar por cliente (`B/Wms.Api/Controllers/v1/BillingReportsController.cs:65`).
  - Además están Cobros por servicio y Facturación por CPI.
  - Pagos tiene su propio API (`B/Wms.Api/Controllers/v1/BillingController.cs:658`).
- **Actividad por usuario.** Solo con el filtro «Usuario» de la auditoría. No hay agregado.
- **Inicio.**
  - Administración entra a Trazabilidad (`F/utils/role-routes.ts:6-13`).
  - `DEC-089` quitó los tableros por módulo.
  - No hay rol de dueño.
- **Legacy.** Tenía informes de facturación por artículo y por CPI (`L/mod_facturacion/informefacturacion.php:106`; `L/mod_facturacion/informecpi.php:23`), sin un tablero de indicadores.

#### c. Problema real

| Hallazgo | Problema real |
|---|---|
| H-256 | **Cambio de alcance y choca con decisión** (`DEC-030`, `DEC-124` D9). La auditoría registra lo necesario, pero no se puede leer por caso, y registra más de lo que cuenta la historia. El usuario decidió que la vea solo un rol nuevo y oculto, el Auditor (`AF-317` a `AF-319`). Falta saber si la DIAN puede pedir este registro, pero esa es una pregunta legal, no de la app (§5) |
| H-257 | **Cambio de alcance y choca con decisión** (`DEC-089`, `DEC-030`). Los datos existen, repartidos en reportes y en una página oculta, y falta la vista que los junte. Es solo del Auditor |

#### d. Reglas de negocio y validaciones

**El rol Auditor (`AF-317` a `AF-319`).**

1. **Qué ve.**
   - Un rol nuevo, «Auditor», es el único que ve las dos vistas de esta sección: la Auditoría y los Indicadores del negocio.
   - No ve ninguna otra pantalla.
   - Entra a los Indicadores. Su menú tiene solo esas dos vistas, y su barra superior no tiene el buscador por placa.
2. **Nadie más las ve.**
   - Administración pierde la auditoría: el menú, la página y el API.
   - Las pantallas de la operación no aluden a la auditoría: no hay enlaces, botones ni textos que la nombren.
   - Las dos vistas son de conocimiento exclusivo del Auditor.
3. **Cuenta.**
   - Hay un solo usuario Auditor. Lo crea una semilla con los datos de la configuración del servidor, como al administrador inicial, con una contraseña provisional.
   - Al entrar por primera vez debe cambiarla.
   - La restaura con «Olvidé mi contraseña», por correo, igual que Administración.
4. **Oculto.**
   - Ni el usuario ni el rol aparecen en la lista de usuarios, en los selectores de rol ni en los destinatarios de los avisos.
   - Administración no puede editarlo, desactivarlo ni restablecerle la contraseña.
5. **Avisos.** El Auditor no recibe correos. Los avisos siguen llegando a Administración y a los demás roles, como hoy (`DEC-070`).

**Auditoría (H-256).**

6. **Qué se audita (`AF-300`).**
   - Se auditan:
     - los depósitos: entradas, productos, amparados, levantes, cliente y tipo de mercancía;
     - los pesajes;
     - las salidas y las guías;
     - las facturas y los pagos;
     - los terceros, sus acuerdos y sus tarifas.
   - Dejan de auditarse los registros que ya son historia en sí: los movimientos de inventario, las impresiones y la carga del legacy.
   - No se borra nada de lo ya guardado.
   - La lista exacta, entidad por entidad, se cierra en la fase 3 con este criterio.
   - Los jobs siguen sin auditar (`DEC-055`).
7. **Expedientes (`AF-301`, `AF-306`, `AF-316`).** La auditoría se consulta por expediente, de cuatro tipos:
   - **Depósito**, por su número;
   - **Tiquete de solo báscula**, por número o placa;
   - **Tercero**, por nombre o documento;
   - **Usuario**, con un período.

   La búsqueda sugiere mientras se escribe.
8. **Línea de tiempo (`AF-301`, `AF-308`).**
   - Va del registro inicial a hoy: lo más antiguo arriba.
   - El registro inicial muestra los datos con que nació el expediente.
   - Cada evento lleva:
     - la fecha y la hora;
     - el usuario y su rol;
     - qué pasó, en lenguaje simple (por ejemplo, «Corrigió el peso»);
     - qué cambió, campo por campo, con nombres legibles y el antes → después;
     - el motivo, si lo hay.
   - Nunca muestra nombres técnicos de tablas ni Ids.
9. **Dinero y DIAN (`AF-301`, `AF-309`).**
   - Se resaltan los cambios de pesos, cantidades, amparados, levantes, cliente, tipo de mercancía, manifiesto DIAN, valores, facturas y pagos.
   - En el tercero se resaltan sus tarifas, su retención, su plazo de pago y su modelo de tarifa.
   - El filtro «Dinero y DIAN» deja solo esos eventos, con el registro inicial a la vista.
   - Hay también un filtro por usuario y uno por rango de fechas.
10. **Expediente de un usuario (`AF-316`).** Muestra sus cambios en el período, con el mismo formato. Cada evento dice a qué expediente pertenece y enlaza a él.
11. **La tabla técnica de hoy se quita (`AF-302`).** La búsqueda por usuario la cubre el expediente «Usuario».
12. **Enlaces (`AF-314`, `AF-319`).**
    - Cada usuario de los Indicadores abre su expediente en la Auditoría.
    - No hay enlaces desde el depósito ni desde Báscula.
13. **PDF del expediente (`AF-310`).** «Descargar PDF» baja la historia tal como se ve, con el filtro aplicado, la fecha de generación y quién la generó.

**Indicadores del negocio (H-257).**

14. **Página (`AF-304`, `AF-317`).**
    - «Indicadores del negocio» es la página de inicio del Auditor.
    - Reemplaza la página de estadísticas oculta.
    - El inicio de los demás roles no cambia.
15. **Período (`AF-305`, `AF-313`).**
    - Se elige un mes o un año, y cada cifra se compara con el período anterior (▲/▼ y %).
    - Los saldos se calculan al cierre del período, o a hoy si el período está en curso. Son tres: depósitos activos, días promedio en la bodega y cartera.
    - El color de la variación dice si el cambio es bueno o malo. En «Por cobrar» y en la cartera vencida, bajar es bueno.
16. **Dinero y cartera (`AF-305`, `AF-311`).**
    - Muestra lo facturado (facturas con N.º SIIGO), lo cobrado (pagos) y lo que queda por cobrar.
    - La cartera va por antigüedad: al día, 1–30, 31–60, 61–90 y más de 90 días.
    - Compara el contado con el crédito.
    - Una gráfica muestra lo facturado y lo cobrado de los últimos 12 meses, o de los últimos años con «Año».
17. **Clientes y servicios (`AF-305`).** Muestra la facturación por cliente, con los diez que más facturan y el resto, y la facturación por servicio.
18. **Mercancía y operación (`AF-305`, `AF-312`).**
    - Las toneladas que entran y las que salen.
    - La mercancía que más se mueve, por tipo o por producto. Se mide sumando las toneladas que entran y las que salen.
    - Los pesajes, los depósitos activos y los días promedio en la bodega.
19. **Personal y lo nuevo (`AF-305`, `AF-314`).**
    - Por usuario: las operaciones registradas, las correcciones y las anulaciones. La comparación con el período anterior va solo en los totales.
    - Lo que el legacy no cobraba (guías, montacargas y papelería), con su valor y su parte de lo facturado.
20. **Sin enlaces a reportes (`AF-317`).** El Auditor solo ve estas dos vistas, así que los bloques no enlazan a los reportes de la operación.

#### e. Impacto

- **Módulos.**
  - Seguridad: el rol Auditor, su cuenta sembrada y su recuperación por correo.
  - Administración: pierde la auditoría, y la lista de usuarios y los selectores de rol ocultan al Auditor.
  - Las dos vistas nuevas.
- **Reportes y PDF.**
  - Hay un PDF nuevo, el del expediente.
  - El Excel de la auditoría sale con la tabla.
  - Los reportes de hoy no cambian.
- **Secciones anteriores.** Lo que la 2.1 (RQ-209) y la 2.4 dicen que «queda en la auditoría» sigue registrándose, pero ahora solo lo ve el Auditor. Ninguna de esas pantallas lo menciona. No cambia su texto.
- **Datos en staging.**
  - Lo ya auditado se conserva, y las filas de hoy deben ligarse a su expediente para armar la historia (§7).
  - El usuario Auditor se siembra en cada ambiente, con sus datos en la configuración del servidor. No se escriben en ningún documento.
- **Decisiones vigentes (§4).**
  - Se enmiendan:
    - `DEC-030`: un séptimo rol, Auditor, oculto y de solo consulta;
    - `DEC-124` D9: las correcciones de pesos las ve solo el Auditor;
    - `DEC-089`: el Auditor entra a los Indicadores del negocio, un tablero del negocio que no es de un módulo.
  - Se precisan:
    - CHG-51: la recuperación por correo vale también para el Auditor;
    - PI-35: las líneas de tiempo de un expediente van del inicio a hoy.
  - Sin cambio: `DEC-055`, `DEC-054` (sin acceso externo) y `DEC-070`.
- **Roles.** Administración deja de estar en todas las políticas: las dos vistas son solo del Auditor.
- **DIAN.**
  - **Control interno:** la auditoría, los indicadores y quién los ve.
  - **Obligación legal:** si la DIAN puede pedir el registro de cambios, en qué forma y por cuánto tiempo se conserva.
  - Ninguna regla de esta sección borra registros. Si la DIAN los pide, el Auditor puede entregarlos con el PDF del expediente.
  - Cifrar o separar la base, y cualquier retención, dependen de la respuesta del cliente y su asesor (§5).

#### f. Requerimientos

**RQ-254 — Rol Auditor** (H-256, H-257, `C-208`; `AF-317` a `AF-319`)
- **Acceso.**
  - El rol Auditor ve solo la Auditoría y los Indicadores del negocio.
  - Entra a los Indicadores. Su menú tiene solo esas dos vistas, sin buscador por placa.
  - Cualquier otra ruta o API le responde sin acceso.
- **Las dos vistas son solo del Auditor.** Administración y los demás roles no las ven, ni en el menú, ni por ruta, ni por API. Ninguna pantalla de la operación las nombra.
- **Cuenta.**
  - Una semilla crea un único usuario Auditor con los datos de la configuración del servidor y una contraseña provisional.
  - Al primer ingreso, la app lo obliga a cambiarla.
  - «Olvidé mi contraseña» le envía el enlace por correo, como a Administración.
- **Oculto.**
  - El usuario y el rol no aparecen en la lista de usuarios, en los selectores de rol ni en los destinatarios de avisos.
  - Administración no puede editarlo, desactivarlo ni restablecerle la contraseña.
- **Avisos.** El Auditor no recibe correos de avisos.

**RQ-255 — Auditoría por expediente** (H-256, `C-208`; `AF-301`, `AF-302`, `AF-306`, `AF-308`, `AF-309`, `AF-316`)
- **Búsqueda.**
  - El Auditor elige el tipo de expediente: Depósito, Tiquete de solo báscula, Tercero o Usuario.
  - Busca con un campo que sugiere mientras escribe.
- **Línea de tiempo.**
  - Va del registro inicial a hoy, con los datos iniciales arriba.
  - Cada evento muestra fecha y hora, usuario y rol, qué pasó, los campos cambiados con su antes → después y el motivo, si existe.
  - Usa nombres legibles, nunca tablas ni Ids.
- **Resaltado y filtros.**
  - Los cambios de dinero y de datos DIAN van resaltados, según la regla 9.
  - El filtro «Dinero y DIAN» los deja solos, con el registro inicial a la vista.
  - Hay filtros por usuario y por fechas.
- **Tercero.** Muestra los cambios de sus datos, de sus acuerdos y de sus tarifas.
- **Usuario.** Muestra sus cambios en el período, cada uno con el enlace a su expediente.
- **Lo que sale.** La tabla técnica y su Excel.
- **Lo que no hay.** Enlaces a la auditoría desde el depósito, desde Báscula ni desde otra pantalla de la operación.

**RQ-256 — PDF del expediente** (H-256; `AF-310`)
- «Descargar PDF» baja la historia que se ve, con el filtro aplicado, la fecha de generación y el usuario que la generó.

**RQ-257 — Se audita lo que cuenta la historia** (H-256, `C-208`; `AF-300`)
- **Siguen auditándose:**
  - los depósitos, con sus entradas, productos, amparados, levantes, cliente y tipo;
  - los pesajes;
  - las salidas y las guías;
  - las facturas y los pagos;
  - los terceros, con sus acuerdos y sus tarifas.
- **Dejan de auditarse:** los movimientos de inventario, las impresiones y la carga del legacy.
- No se borra lo ya guardado.
- Los jobs siguen sin auditar.

**RQ-258 — Indicadores del negocio** (H-257; `AF-304`, `AF-305`, `AF-311` a `AF-314`, `AF-317`)
- **Página.** «Indicadores del negocio» es el inicio del Auditor y reemplaza la ruta oculta de estadísticas.
- **Período.**
  - Se elige mes o año, y cada cifra se compara con el período anterior, con ▲/▼, % y un color según si el cambio es bueno o malo.
  - Los saldos van al cierre del período, o a hoy si está en curso.
- **Bloques.** Son los cuatro de las reglas 16 a 19: dinero y cartera, clientes y servicios, mercancía y operación, y personal y lo nuevo.
- **Enlaces.**
  - Cada usuario del bloque de personal abre su expediente en la Auditoría.
  - No hay enlaces a otros reportes.
- **Celular.** Los bloques van uno debajo del otro, y las tablas se desplazan de lado.

#### g. Pantallas

| Pantalla | Cambio | RQ | Diseño |
|---|---|---|---|
| Auditor › Indicadores del negocio | Página nueva, inicio del Auditor | RQ-258 | [Escritorio](https://claude.ai/artifact/SiteLmwCoSxYYTw8Yjdz4C#artboard-Indicadores), [Móvil](https://claude.ai/artifact/SiteLmwCoSxYYTw8Yjdz4C#artboard-IndicadoresMovil) |
| Auditor › Auditoría | Expediente por depósito, tiquete, tercero o usuario; sin tabla | RQ-255, RQ-256 | [Depósito](https://claude.ai/artifact/SiteLmwCoSxYYTw8Yjdz4C#artboard-AuditoriaDeposito), [Filtro «Dinero y DIAN»](https://claude.ai/artifact/SiteLmwCoSxYYTw8Yjdz4C#artboard-AuditoriaDineroDian), [Tercero](https://claude.ai/artifact/SiteLmwCoSxYYTw8Yjdz4C#artboard-AuditoriaTercero), [Usuario](https://claude.ai/artifact/SiteLmwCoSxYYTw8Yjdz4C#artboard-AuditoriaUsuario), [Búsqueda](https://claude.ai/artifact/SiteLmwCoSxYYTw8Yjdz4C#artboard-AuditoriaBusqueda) |
| Menú y barra del Auditor | Solo las dos vistas; sin buscador por placa, lector de etiquetas ni notificaciones | RQ-254 | En todos los tableros de la 2.9 |
| Administración › Auditoría | Sale del menú de Administración | RQ-254 | — |
| Administración › Usuarios y selectores de rol | No muestran al Auditor | RQ-254 | — |
| Olvidé mi contraseña | También para el Auditor | RQ-254 | — |

El diseño está en las páginas «2.9 Auditoría» y «2.9 Indicadores» del lienzo «Sprint 12 · Rediseños de la fase 2». Versión aprobada del lienzo: `1797731154-3957` (`AF-315`, `AF-316`, `AF-319`). El diseño quitó también el lector de etiquetas y las notificaciones de la barra del Auditor, que no tiene avisos.

#### h. Decisiones

`AF-299` a `AF-319` (sección 3). `AF-317` a `AF-319` reemplazan a `AF-299` y `AF-303` en quién ve las dos vistas, y a `AF-304` en dónde van: ahora en el menú del Auditor, no en el de Administración. La sección se aprobó el 2026-12-19 (`AF-319`).

#### i. Pendientes

- **Para el cliente y su asesor (§5).** Si la DIAN puede pedir el registro de cambios del sistema, en qué forma (en pantalla, en un archivo o con un usuario propio) y por cuánto tiempo debe conservarse. De la respuesta dependen el resguardo técnico y una posible retención (`AF-299`).
- **Para la fase 3 (§7):**
  - la lista exacta de lo que se audita, entidad por entidad (`AF-300`);
  - cómo se liga cada fila de hoy a su expediente;
  - qué pasa en el expediente con las filas de los registros que dejan de auditarse;
  - de dónde sale cada indicador, sobre todo la cartera por antigüedad, que hoy no existe agregada;
  - qué hacer con la ruta `/reports/statistics`;
  - cómo se excluye la cuenta del Auditor de las listas y de los avisos;
  - qué pasa si el Auditor olvida la contraseña y su correo ya no sirve.

## 3. Decisiones del análisis (AF-2xx)

Todas son del 2026-12-19. «Respuesta del usuario» lleva la opción elegida y, entre comillas, sus palabras cuando escribió algo propio.

| AF | Fecha | Pregunta | Respuesta del usuario | Afecta |
| --- | --- | --- | --- | --- |
| AF-201 | 2026-12-19 | Reparto de los 57 hallazgos en 9 secciones (2.1 AG-201 · 2.2 Báscula · 2.3 Bodega · 2.4 CE · 2.5 AG-202 · 2.6 Facturación con AG-204 · 2.7 Reportes/menú/config · 2.8 Transversales: notificaciones y acciones visibles · 2.9 Auditoría y Admin) | «Aprobar el reparto (Recomendada)» | Estructura del documento |
| AF-202 | 2026-12-19 | ¿H-205, H-220, H-244 salen como corrección urgente a develop? | «Ninguna urgente» | H-205, H-220, H-244; §7 |
| AF-203 | 2026-12-19 | 2.1 · H-205, H-220, PR-201: factura de contado pagada y sin N.º SIIGO cuando se anula su origen (pesaje o guía) | «Anularla con su pago (Recomendada)»: el WMS anula la factura y su pago, lo muestra en el diálogo y avisa a Facturación; el cobro nuevo se paga con el dinero ya recibido. Aprueba PR-201 con ese alcance; cambia InvoiceCancellationPolicy (solo borradores sin pagos) y CHG-22 para este caso | H-205, H-220, PR-201; InvoiceCancellationPolicy; DEC-121 D11 |
| AF-204 | 2026-12-19 | 2.1 · H-205, H-206, H-220, H-222: factura con N.º SIIGO o consolidada cuando se anula su origen | «Revisión con alerta» con cuatro puntos del usuario: «1. Cuando el operario anula la fuente, se le informa tambien de la factura 2. Se envía una alerta a facturación 3. La factura pasa a Pendiente, y en el detalle se muestra de forma clara la alerta de la anulación de la fuente 4. El operario de facturación debe poder anular esa factura, no solo basta con informar.» | H-205, H-206, H-220, H-222, H-248; DEC-121 D11; DEC-087/DEC-088 (qué entra a Pendientes) |
| AF-205 | 2026-12-19 | 2.1 · H-222, H-205: pesajes y cobros de báscula al anular el depósito en CE | «Misma regla que Báscula (Recomendada)» + «Adicional ser claro con el operario al momento de la anulación, lo que sucede cuando se anula un deposito.» | H-222, H-205; WarehouseStorageCancellationService; DEC-121 D12 |
| AF-206 | 2026-12-19 | 2.1 · AF-204 punto 4: cómo anula Facturación una factura con N.º SIIGO cuyo origen se anuló (hoy CHG-22: primero anular el pago) | «Un paso, con nota crédito (Recomendada)»: «Anular» anula factura y pagos y pide el N.º de la nota crédito de SIIGO, obligatorio, que queda en el historial | H-205, H-220, H-222; CHG-22 |
| AF-207 | 2026-12-19 | 2.1 · AF-204: consolidada anulada, ¿qué pasa con los cobros de las operaciones vivas? | «Vuelven a Pendientes (Recomendada)» como borradores; el de la operación anulada no vuelve | H-205, H-220; DEC-109 |
| AF-208 | 2026-12-19 | 2.1 · H-221, H-236: ¿se cancela la salida o solo la guía? | «Como hoy, explicado (Recomendada)»: Anular guía (vuelve a Borrador) y Cancelar salida (solo Borrador) se conservan; los diálogos explican stock, guía y cobro | H-221, H-236; P-F06 D15 |
| AF-209 | 2026-12-19 | 2.1 · H-206: anular una entrada que Bodega ya recibió. Primero el usuario preguntó «¿Que pasa si se anula la entrada de bascula y la recepción queda, que repercusiones tiene ?» y luego «Pero si se bloquea la anulación, ¿que datos datos de la entrada no se pueden editar?»; se respondió con el código | «Anular también la recepción (Recomendada)»: el diálogo advierte; se anulan entrada y recepción, se liberan las ubicaciones de esa recepción y se avisa a Bodega | H-206; CHG-08 |
| AF-210 | 2026-12-19 | 2.1 · H-207: menú en filas anuladas de los historiales de Báscula | «Sin menú (Recomendada)»; precisa DEC-119 D19 | H-207; DEC-119 D19 |
| AF-211 | 2026-12-19 | 2.1 · H-239: «Descartar» en Pendientes | «Solo en almacenamiento (Recomendada)» + «Adicional para las de contado realizar la anulación en un paso, se anula la factura y el pago» | H-239; DEC-053, DEC-087; CHG-22 |
| AF-212 | 2026-12-19 | 2.1 · H-248: qué más lleva alerta en el detalle | «Cambios que mueven el valor (Recomendada)»: peso corregido o repesado, cliente, tipo o «Facturar a» del depósito, forma de pago de la guía; aviso cuando el WMS anula solo un borrador | H-248; DEC-124 D10 |
| AF-213 | 2026-12-19 | 2.1 · pendiente de AF-204: cómo sale de Pendientes una factura con N.º SIIGO cuyo origen se anuló si Facturación decide que sigue válida | «“Marcar como revisada” (Recomendada)»: con motivo obligatorio; sale de Pendientes y la alerta queda en su historial | RQ-202 |
| AF-214 | 2026-12-19 | 2.1 · alcance de AF-209: ¿vale también para la entrada sin pesaje ya recibida (hoy bloqueada, CHG-08)? | «Sí, la misma regla (Recomendada)»: se anula con su recepción; reemplaza CHG-08 | RQ-206; CHG-08 |
| AF-215 | 2026-12-19 | 2.1 · cobro del montacargas de una recepción anulada | «Se conserva, con alerta (Recomendada)»: sigue vigente; su detalle muestra «la recepción se anuló» y Facturación decide | RQ-206, RQ-210 |
| AF-216 | 2026-12-19 | 2.1 · visto bueno de la sección (11 reglas, RQ-201 a RQ-210) | «Aprobar y seguir (Recomendada)» | Sección 2.1 |
| AF-217 | 2026-12-19 | 2.2 · H-202 (choca con DEC-080/AF-12): manifiesto en exportación e inspección | «Opcional en exp. e insp. (Recomendada)»: número y peso opcionales con cualquier documento al registrar, corregir y confirmar en CE; importación sigue AF-12; precisa DEC-080; pendiente DIAN en exportación (cliente) | H-202; DEC-080 (AF-12) |
| AF-218 | 2026-12-19 | 2.2 · H-203: duplicar antes de guardar el original invierte los roles | «Duplicar con original guardado (Recomendada)»: «Duplicar entrada» solo con el original guardado; cada fila abre exactamente su registro | H-203, H-204 |
| AF-219 | 2026-12-19 | 2.2 · H-209: columna «Mercancía» de la cola | «Dos líneas y “+n” (Recomendada)»: hasta dos mercancías con producto, embalaje y cantidad; «+n más» abre popup con todas (producto, embalaje, cantidad, peso); cola y panel; ajusta DEC-119 D10 | H-209; DEC-119 D10 |
| AF-220 | 2026-12-19 | 2.2 · visto bueno de la sección (RQ-211 a RQ-214) | «Aprobar 2.2 (Recomendada)» | Sección 2.2 |
| AF-221 | 2026-12-19 | 2.3 · H-210 (choca con P-F06 D18): firma del conductor en Recepción física y Ejecutar salida | «Opcional en los dos (Recomendada)» + «Pero se guarde en la trazabilidad o en el detalle de la salida del deposito que No se hizo firmar» | H-210; P-F06 D18 |
| AF-222 | 2026-12-19 | 2.3 · H-211, H-212: «Sobre vehículo» en ficha QR e historiales | «Solo en pantallas operativas (Recomendada)»: sin etiqueta en historiales de Bodega ni línea SOBRE-VEHICULO en la ficha; dato intacto en detalle, CE, Facturación y reportes; inventarios DIAN en 2.5 con norma confirmada por el cliente | H-211, H-212 |
| AF-223 | 2026-12-19 | 2.3 · H-214, PR-204: presentación de los modales | «Una vista con dos pasos (Recomendada)» | H-214, PR-204 |
| AF-224 | 2026-12-19 | 2.3 · H-214: contenido de Recepción física | «El contenido de F4 (Recomendada)»: salen peso del manifiesto, stock y hora del pesaje | H-214, RV-201 |
| AF-225 | 2026-12-19 | 2.3 · H-214: cantidad recibida (repreguntada el mismo día porque la primera pregunta describía mal el «hoy») | 1.ª: «Vacía, con «Todo» y −/+ (Recomendada)»; corregida: «Precargada, como hoy (Recomendada)» — empieza con lo declarado, −/+ ajustan, indicador de coincidencia | H-214 |
| AF-226 | 2026-12-19 | 2.3 · H-214: contenido de Ejecutar salida | «El contenido de F4 (Recomendada)» | H-214, RV-202 |
| AF-227 | 2026-12-19 | 2.3 · H-214: recepción con unidades de carga | «Tarjeta por unidad (Recomendada)» | H-214 |
| AF-228 | 2026-12-19 | 2.3 · H-214, PR-204: visto bueno de los diseños (lienzo «Sprint 12 · Rediseños de la fase 2», página «2.3 Bodega») | «Aprobar los diseños (Recomendada)» | H-214, PR-204, RV-201, RV-202 |
| AF-229 | 2026-12-19 | 2.3 · H-214: acción del pie mientras falta algo | «Habilitada, como hoy (Recomendada)»: valida al pulsar; Salida sigue deshabilitada sin guía vigente | H-214 |
| AF-230 | 2026-12-19 | 2.3 · H-214: «Capacidad» bajo la ubicación elegida | «Se conserva (Recomendada)» | H-214 |
| AF-231 | 2026-12-19 | 2.3 · H-210: firma en la recepción directa (sin pesaje) | «Sí, opcional también (Recomendada)» | H-210 |
| AF-232 | 2026-12-19 | 2.3 · visto bueno de la sección (RQ-215 a RQ-218) | «Aprobar y seguir (Recomendada)» | Sección 2.3 |
| AF-233 | 2026-12-19 | 2.4 · H-217 (con C-202): qué cuenta como «editar» para el responsable del PDF | «Lo que se edita en CE (Recomendada)»: último que guardó un cambio en CE; si nadie, quien lo registró en Báscula; «RECIBIDO POR» sigue al mismo usuario | H-217 |
| AF-234 | 2026-12-19 | 2.4 · H-219 (choca con PI-34, DEC-118): precarga de conductor y empresa en salidas global y por tiquete | «Llenos y editables (Recomendada)»: del ingreso del primer tiquete marcado | H-219; PI-34 |
| AF-235 | 2026-12-19 | 2.4 · H-226, PR-202 (choca con DEC-080 AF-87): Ampara en la etiqueta de inspección | «Productos en el ingreso (Recomendada)»: sin reabrir AF-87; verificar saldo en fase 3; capacitación | H-226, PR-202 |
| AF-236 | 2026-12-19 | 2.4 · H-227 (choca con P-F05QA D21): planilla de envío | «Por entrada, en CE (Recomendada)»: etapa Entradas; Diario por fila; la de hoy se copia a las entradas | H-227 |
| AF-237 | 2026-12-19 | 2.4 · H-225 (choca con DEC-060, P-PDFCL D15): dónde cambia la banda a «INSPECCIÓN FÍSICA» | «En los cuatro (Recomendada)»: dos etiquetas, PDF del depósito y ficha del QR; naranja sin cambio | H-225 |
| AF-238 | 2026-12-19 | 2.4 · H-235 (roza DEC-111, P-F06 D10): pestañas de CE › Salidas | «Las cuatro, como depósitos (Recomendada)»: Borrador, Confirmada, Completada y Cancelada con contador; sale la columna Estado | H-235 |
| AF-239 | 2026-12-19 | 2.4 · visto bueno de la sección (RQ-219 a RQ-225) | «Aprobar y seguir (Recomendada)» | Sección 2.4 |
| AF-240 | 2026-12-19 | 2.5 · H-229, H-231: qué es un levante provisional | Respuesta libre: «Actualmente el usuario consulta en la plataforma de la DIAN si ya existen los levantes, por lo regular esos numeros salen antes, en el sistema legacy, no podia registrarlos con el resto de información, sale un error, por lo cual llevaba el excel de inventario donde ponia el numero de levante, si ya aun no se nacionaliza, dejaba la fila en rojo. Este inventario lo solicitaba la DIAN cuando llegaba para saber cual mercancia ya esta nacionalizada, y con esto bodega tambien actualizaba las etiquetas. Lo que se pide es poder agregar esos numeros de levantes sin el resto de información y que esos numeros ya salgan en las etiquetas y en el inventario. despues se completa los levantes como hoy con el saldo y demas. Tambien se pide agregar un switch al momento de agregar esos numero para marcar como nacionalizada o no el deposito, esto solo puedo saber el usuario con lo que consulta la plataforma de la DIAN.» Lectura: lista de números sin el resto de datos, visibles en etiquetas e inventario; el levante completo se registra como hoy; interruptor junto a esa lista | H-229, H-231, H-232 |
| AF-241 | 2026-12-19 | 2.5 · H-230: provisionales en el Inventario general | «Misma columna, sin marca (Recomendada)» | H-230 |
| AF-242 | 2026-12-19 | 2.5 · H-232, H-233: estado «Nacionalizado» | «Dos valores, en todas partes (Recomendada)» + «El Switch de marcar nacionalizado para CE debe estar junto a la opcion de agregar los levantes "Provicionales" que hablamos, es en ese momento que el operario sabe si ya esta o no nacionalizado». Nacionalizado si CE lo marca o si los levantes cubren el 100 %; si no, No nacionalizado. Choca con la nota de DEC-080 del 2026-11-26 | H-232, H-233 |
| AF-243 | 2026-12-19 | 2.5 · H-232: efecto del interruptor en las salidas | «No, solo cambia el estado (Recomendada)»: las salidas siguen limitadas por los levantes de cada producto | H-232 |
| AF-244 | 2026-12-19 | 2.5 · H-229, H-230: el número provisional es del depósito o de un producto | «Del depósito (Recomendada)» + «A pesar que los llamemos "provicionales" (se puede buscar otro nombre) en realidad son los números de levante» | H-229, H-230 |
| AF-245 | 2026-12-19 | 2.5 · H-234: aviso a Báscula | «Báscula, en la app (Recomendada)»: nuevo aviso «Depósito nacionalizado» por omisión a Báscula, en la app y sin correo, al activar el interruptor o llegar al 100 %; «Depósito sin nacionalizar» también llega a Báscula; configurable por Administración | H-234 |
| AF-246 | 2026-12-19 | 2.5 · H-216, H-251: qué reemplaza la vista única (choca con DEC-091 y DEC-104) | «Los tres, con dos exportes (Recomendada)»: una página «Inventario» para Administración, CE, Bodega y Facturación; salen los dos reportes y las pestañas; se exporta «Inventario general» (PDF y Excel) e «Inventario nacionalizado» (PDF con firmas y Excel); ubicar, mover y novedades siguen en Bodega y Administración | H-216, H-251 |
| AF-247 | 2026-12-19 | 2.5 · H-216: variante del diseño (PR-205) | «B · Fila expandible (Recomendada)» | H-216, PR-205 |
| AF-248 | 2026-12-19 | 2.5 · H-229: nombre de los números sin datos | «"Por completar" (Recomendada)»: bloque «Números de levante» en la etapa Levantes; etiqueta «Por completar» hasta registrar su levante; fuera de la etapa, solo el número | H-229 |
| AF-249 | 2026-12-19 | 2.5 · H-216: pestañas Movimientos y Ubicaciones | «Se integran (Recomendada)»: últimos movimientos en el detalle de la fila con «Ver todos» al reporte Movimientos de bodega; botón «Ubicaciones» abre el panel de hoy; sale la lista global de movimientos | H-216 |
| AF-250 | 2026-12-19 | 2.5 · H-251: quién exporta el Inventario nacionalizado | «Los cuatro roles (Recomendada)» | H-251 |
| AF-251 | 2026-12-19 | 2.5 · H-211, H-212: «Sobre vehículo» en el inventario | Respuesta libre: «No se puede mostrar que quedo sobre el vehiculo (SOBRE-VEHICULO) lo mas sencillo es cambiar el nombre SOBRE-VEHICULO -> PATIO-V» | H-211, H-212 |
| AF-252 | 2026-12-19 | 2.5 · H-211, H-212: código y nombre de la ubicación renombrada | «Código y nombre PATIO-V (Recomendada)»: en todas las pantallas, reportes y exportes; sigue siendo del sistema; la fórmula de Facturación no cambia | H-211, H-212 |
| AF-253 | 2026-12-19 | 2.3 (afectada por AF-251) · ficha del QR | «Lista PATIO-V como las demás (Recomendada)»: se actualiza RQ-216; el historial de recepciones sigue sin la etiqueta «Sobre vehículo» | H-211, H-212 |
| AF-254 | 2026-12-19 | 2.5 · H-216: pesos de la vista | «Ingreso y por nacionalizar (Recomendada)»: peso de ingreso en la fila; peso por nacionalizar en el detalle; «—» sin peso | H-216 |
| AF-255 | 2026-12-19 | 2.5 · H-216, H-251: contenido de la página «Inventario» para el diseño | Aprobado con un ajuste: «Solo tengo un ajustes: * Menú: Quitarlo de Bodega, dejarlo solo en reportes.» Contenido: Reportes › «Inventario» (sale de Bodega y sale «Inventario nacionalizado»); cuatro roles; todos los depósitos; barra con Escanear, Ubicaciones y Exportar; filtros; fila por producto; fila expandida; tarjetas en móvil | H-216, H-251 |
| AF-256 | 2026-12-19 | 2.5 · aprobación de los diseños del inventario | «Aprobar con la corrección (Recomendada)» («Disponible» del panel Ubicaciones como Sí o No, como hoy) + en la búsqueda: «Ya hice cambiar el diseño al agente de la sesión. ahi deje comentarios y el agente hizo las modificaciones, apruebo el diseño actual con mis ajustes». Ajustes del usuario en comentarios del lienzo (versión 1797720397-09b2): filtros de texto en las columnas Depósito, Producto y Levantes, sin búsqueda global (PI-03); Modalidad, Importador, Agencia y Transportadora en un botón «Filtros»; tercer exporte «Inventario no nacionalizado» (PDF y Excel); sin la etiqueta «Por completar» (cambia AF-248) | H-216, H-251, H-229 |
| AF-257 | 2026-12-19 | 2.5 · texto del estado aduanero | «"Sin nacionalizar" (Recomendada)»: es el de CE hoy; precisa AF-242 | H-232, H-233 |
| AF-258 | 2026-12-19 | 2.5 · acciones de Bodega en el inventario | «En la fila, como hoy (Recomendada)»: menú ⋮ con «Ubicaciones» y «Registrar novedad», solo Bodega y Administración; «Dónde está» solo muestra | H-216 |
| AF-259 | 2026-12-19 | 2.5 · contenido del exporte «Inventario no nacionalizado» | «Espejo del nacionalizado (Recomendada)»: bloque por depósito, PDF con firmas y Excel, columnas del legacy (reportesinnacionalizar.php); el nacionalizado lleva los depósitos «Nacionalizado» y este, los «Sin nacionalizar» de importación con saldo; reabre DEC-104 P3 | H-251 |
| AF-260 | 2026-12-19 | 2.5 · ubicaciones en los exportes aduaneros | «Sí, en los tres (Recomendada)»: columna «Ubicación» por mercancía en el nacionalizado y el no nacionalizado, como el general | H-251 |
| AF-261 | 2026-12-19 | 2.5 · visto bueno de la sección (RQ-226 a RQ-232) | «Aprobar y seguir (Recomendada)» | Sección 2.5 |
| AF-262 | 2026-12-19 | 2.6 · H-218: quién asigna el tipo de mercancía (choca con DEC-084 y DEC-124 D1) | «Solo Facturación; CE no lo ve»: sale de CE por completo | H-218 |
| AF-263 | 2026-12-19 | 2.6 · H-242: dónde Facturación cambia cliente y tipo | «En Pendientes, cualquier depósito (Recomendada)»: «Cambiar cliente y tipo» en el panel del depósito de Pendientes › Almacenamiento, para depósitos en Borrador o Confirmado, con las reglas de hoy al cambiar el cliente | H-242 |
| AF-264 | 2026-12-19 | 2.6 · H-243: cliente, «Facturar a» y tipo visibles | «Franja arriba del panel (Recomendada)»: Cliente, Facturar a y Tipo de mercancía con rótulo, «Sin asignar» en naranja, con «Cambiar» | H-243 |
| AF-265 | 2026-12-19 | 2.6 · H-245: importador en el PDF de la factura | «Bajo "Facturar a" (Recomendada)»: «IMPORTADOR:» o «EXPORTADOR:» de los depósitos de la factura, separados por coma; sin depósito no sale; también en el detalle en pantalla | H-245 |
| AF-266 | 2026-12-19 | 2.6 · H-224: quién elige un cobro por guía o uno por depósito (amplía DEC-080 AF-33; C-207) | «El operario, al emitir (Recomendada)»: con dos o más depósitos, al emitir «una vez por la guía / uno por cada depósito», por omisión la primera | H-224 |
| AF-267 | 2026-12-19 | 2.6 · H-224: destinatario y tarifa de cada cobro por depósito | «Cada cobro, del suyo (Recomendada)»: tarifa de guía del cliente del depósito (acuerdo o general) y «Facturar a» del depósito (DEC-109), editable en Pendientes | H-224 |
| AF-268 | 2026-12-19 | 2.6 · H-241: momento del redondeo de toneladas (C-206) | «Lo que se cobra (Recomendada)»: se prorratea y luego se redondean las t cobradas por período, en tarifa con mínimo y por tramos; «¿Cómo se calculó?» muestra kg y t redondeadas | H-241 |
| AF-269 | 2026-12-19 | 2.6 · H-246: agregar y quitar líneas (choca con DEC-021 y DEC-112 D12) | Respuesta libre: «La idea es dejar agregar y quitar líneas de una factura, libremente en pendientes antes de agregar el numero siigo, si agrega otra linea, el operario agrega la descripcion, el valor, el iva, etc. y puede quitar tambien una linea» | H-246 |
| AF-270 | 2026-12-19 | 2.6 · H-246: qué pide la línea nueva | «Servicios y datos libres (Recomendada)» + pregunta del usuario: «Pero entonces va en contra de quitar el boton de agregar mas servicios, ¿Que pasarian con los flujos si se agregan otro servicios?» (se responde y precisa en AF-274) | H-246 |
| AF-271 | 2026-12-19 | 2.6 · H-246: quitar una línea | Respuesta libre: «Solo permitir eliminar las lineas agregadas manualmente, las que provienen de un servicio no (Como ahora)» | H-246 |
| AF-272 | 2026-12-19 | 2.6 · H-240: país bajo la placa en el reporte por servicio | «Siglas ISO de 3 letras (Recomendada)»: COL, ECU, PER, VEN…; «Otro» y sin país, nada; solo en este reporte | H-240 |
| AF-273 | 2026-12-19 | 2.6 · H-247: pesos en Pendientes › Báscula | «Bruto, tara y neto (Recomendada)»: tres columnas; sin 2.º pesaje, «—» y etiqueta «Falta 2.º pesaje». *Cambiada el 2026-12-21 por el plan cerrado de f07 (D8): sin columnas nuevas; se corrige el «—» de los pesos que sí existen* | H-247 |
| AF-274 | 2026-12-19 | 2.6 · H-246: servicio de la línea a mano (caso del usuario: «Hay veces que un cliente solicita agregar a la factura un servicio que normalmente no se maneja, por ejemplo el uso de cuadrillas, entonces el operario de facturacion como agrega ese servicio a una factura?») | «"Otros servicios" sembrado (Recomendada)»: servicio nuevo sembrado con IVA 19 % por omisión; la línea a mano usa ese o uno de los servicios de la factura; descripción, cantidad, valor e IVA libres; la factura no cambia de pestaña; no sale en Cobros por servicio; compatible con H-255 | H-246, H-255 |
| AF-275 | 2026-12-19 | 2.6 · H-250: distribución del detalle de la factura | «Franja de datos y una columna (Recomendada)»: franja con N.º SIIGO, fecha, vencimiento, cliente, Facturar a e importador; luego operaciones, líneas con totales al pie (líneas a mano marcadas), retenciones, pagos, detalle y observaciones, historial; sale la columna derecha | H-250 |
| AF-276 | 2026-12-19 | 2.6 · H-250: historial | «Plegado al final (Recomendada)» | H-250 |
| AF-277 | 2026-12-19 | 2.6 · H-246/H-250: cómo se distinguen la línea sin fuente de tarifa y la agregada a mano | «"Manual" pasa a "Valor fijado" (Recomendada)»: la de una operación sin tarifa dice «Valor fijado»; la nueva, «Agregada a mano» con lápiz | H-246, H-250 |
| AF-278 | 2026-12-19 | 2.6 · H-250: pie de las líneas | Respuesta libre: «Ya actualice solicite actualizaciones en el diseño en la sesión con el otro agente». Comentarios en el lienzo: «Esta zona no hace contraste con el fondo»; «Este resumen si lo puedes manejar en una columna a la derecha como en el formulario de salida de deposito»; «Estas lineas de la tabla no contrasta con el fondo»; y en la sesión de diseño, que las filas de total no fueran blancas. Resultado: en escritorio el resumen va en una columna a la derecha, fija al desplazar, como «Nueva salida»; las filas de total de las tablas en el verde de «Saldo por cobrar». Cambia la «sola columna» de AF-275 | H-250 |
| AF-279 | 2026-12-19 | 2.6 · H-250: detalle de la factura en el celular | «Tablas como hoy (Recomendada)»: en el celular cambian la franja y el historial; las tablas siguen con desplazamiento lateral; no se amplía DEC-091 | H-250 |
| AF-280 | 2026-12-19 | 2.6 · H-250: aprobación del diseño | «Apruebo con los ajustes que solicite y como quedo el lienzo final»: sin avatar en la franja; la factura de contado en grupo sin fecha («—», como hoy); el pago en cada factura del grupo, como hoy | H-250 |
| AF-281 | 2026-12-19 | 2.6 · H-246: líneas a mano en la de contado pagada | «Solo en las de crédito (Recomendada)»: agregar y quitar líneas a mano solo en «Facturar» de crédito; la de contado pagada y el grupo, sin cambio de líneas | H-246 |
| AF-282 | 2026-12-19 | 2.6 · H-244: PDF desde el detalle de una factura del grupo | «El PDF del grupo (Recomendada)»: en la fila del grupo y en el detalle de cualquiera de sus facturas | H-244 |
| AF-283 | 2026-12-19 | 2.6 · H-241: períodos con menos de 0,5 t tras el redondeo | «Mínimo 1 t con saldo (Recomendada)»: con saldo en el período y redondeo en 0 t, se cobra 1 t; sin saldo, 0 t | H-241 |
| AF-284 | 2026-12-19 | Visto bueno de la 2.6 Facturación (RQ-233 a RQ-243) | «Aprobar y seguir (Recomendada)» | H-218, H-224, H-240 a H-247, H-250 |
| AF-285 | 2026-12-19 | 2.7 · H-253: pesos en el Diario de ingresos (C-205; choca con DEC-054) | «Sin pesos; DEC-054 cambia (Recomendada)»: salen «Peso manifiesto Kg» y «Neto báscula Kg» y sus totales en pantalla, PDF y Excel; quedan firmas y total de vehículos; pendiente con el cliente: que la DIAN no pida el peso | H-253 |
| AF-286 | 2026-12-19 | 2.7 · H-252: quién ve «Póliza» en el grupo «Facturación» (C-204; DEC-005) | «Los tres roles, como hoy (Recomendada)» | H-252 |
| AF-287 | 2026-12-19 | 2.7 · H-254: depósitos del select de Movimientos por depósito | «Todos, con búsqueda (Recomendada)»: no anulados, también los despachados, del más reciente al más antiguo; busca por número o cliente; ?deposito= lo deja elegido | H-254 |
| AF-288 | 2026-12-19 | 2.7 · H-255: qué se bloquea al quitar «Nuevo servicio» | «Solo el botón»: el API sigue aceptando crear servicios | H-255 |
| AF-289 | 2026-12-19 | Visto bueno de la 2.7 Reportes, menú y configuración (RQ-244 a RQ-248) | «Aprobar y seguir (Recomendada)» | H-228, H-252 a H-255 |
| AF-290 | 2026-12-19 | 2.8 · H-208/H-237/H-249: regla de botones visibles (choca con PI-08, P-F03UI D6, DEC-119 D19, P-F06 D10, DEC-100) | «Nueva regla general (Recomendada)»: con más de tres acciones, la fila muestra las dos principales de su estado y el ⋮ con las demás; cada pantalla define cuáles; con tres o menos, todas visibles; se aplica en estas tres pantallas | H-208, H-237, H-249 |
| AF-291 | 2026-12-19 | 2.8 · H-208: las dos visibles en los historiales de Báscula | «Imprimir y la del pesaje (Recomendada)»: Imprimir y, según el estado, Cerrar sin repesaje o Repesar | H-208 |
| AF-292 | 2026-12-19 | 2.8 · H-237: las dos visibles en Salidas de CE | «Ver y la del estado (Recomendada)»: Ver siempre; Completar en Borrador (reemplaza Editar en todo borrador) o Descargar guía con guía | H-237 |
| AF-293 | 2026-12-19 | 2.8 · H-249: la segunda visible en Facturas y Archivadas | «Facturar o Descargar PDF (Recomendada)»: Facturar si está pendiente de N.º SIIGO, si no Descargar PDF; si no es pagable, la primera es Ver detalle; en Archivadas, Ver detalle y Descargar PDF | H-249 |
| AF-294 | 2026-12-19 | 2.8 · H-201/PR-203: correos de las alertas de Bodega | «Una vez, al llegar a rojo (Recomendada)»: un correo por camión o salida, en rojo, sin repetir si el reloj vuelve a empezar; amarillo y rojo siguen en la app | H-201 |
| AF-295 | 2026-12-19 | 2.8 · H-201: otros tipos de notificación | «Semana sin tasa, una vez (Recomendada)»: un correo por semana sin tasa, para todos los depósitos; los demás tipos, como hoy | H-201 |
| AF-296 | 2026-12-19 | 2.8 · H-215: color de «Finalizar montacargas» | «Naranja (Recomendada)»: warn, mismo ícono; «Montacargas» sigue gris; también en el celular | H-215 |
| AF-297 | 2026-12-19 | 2.8 · H-223: «Confirmar» en el detalle del depósito (choca con P-F05 D39) | «Botón visible, fuera del menú (Recomendada)»: en Borrador, botón principal junto a «Acciones» | H-223 |
| AF-298 | 2026-12-19 | Visto bueno de la 2.8 Transversales (RQ-249 a RQ-253) | «Aprobar y seguir (Recomendada)» | H-201, H-208, H-215, H-223, H-237, H-249 |
| AF-299 | 2026-12-19 | 2.9 · H-256/C-208: acceso a la auditoría (cifrar o base aparte frente a la DIAN) | «Solo Admin y consulta (Recomendada)»: en la app solo Administración, como hoy; no se cifra ni se separa para ocultarla; pendiente para el cliente y su asesor: si la DIAN puede pedir el registro y en qué forma; la fase 3 define el resguardo técnico según la respuesta | H-256 |
| AF-300 | 2026-12-19 | 2.9 · H-256/C-208: qué se audita | «Lo que cuenta la historia (Recomendada)»: depósitos (entradas, productos, amparados, levantes, cliente y tipo), pesajes, salidas y guías, facturas y pagos, terceros y tarifas; dejan de auditarse movimientos de inventario, impresiones y la carga del legacy; no se borra lo guardado; la lista exacta en la fase 3 | H-256 |
| AF-301 | 2026-12-19 | 2.9 · H-256: la vista | «Historia por expediente (Recomendada)»: búsqueda por depósito o tiquete de solo báscula; línea de tiempo con fecha, usuario, rol, cambio legible y motivo; dinero y datos DIAN resaltados y filtrables; enlace «Auditoría» (solo Admin) en el detalle del depósito y el historial de Báscula | H-256 |
| AF-302 | 2026-12-19 | 2.9 · H-256: la tabla general de hoy | «Se quita»: solo queda la vista por expediente | H-256 |
| AF-303 | 2026-12-19 | 2.9 · H-257: con qué rol entra el dueño (DEC-030) | «Administración (Recomendada)»: la vista es solo de Administración; el dueño usa una cuenta de Administración; DEC-030 no cambia | H-257 |
| AF-304 | 2026-12-19 | 2.9 · H-257: dónde va la vista (DEC-089) | «Menú "Indicadores" (Recomendada)»: página «Indicadores del negocio» al inicio del menú de Administración, reemplaza la de estadísticas oculta; Administración sigue entrando a Trazabilidad; DEC-089 se precisa | H-257 |
| AF-305 | 2026-12-19 | 2.9 · H-257: indicadores | Los cuatro grupos: «Dinero y cartera», «Clientes y servicios», «Mercancía y operación», «Personal y lo nuevo»; con período (mes o año) y comparación con el anterior | H-257 |
| AF-306 | 2026-12-19 | 2.9 · H-256: dónde se ven los cambios de terceros y tarifas | «También por tercero (Recomendada)»: la búsqueda del expediente acepta un tercero; su historia muestra sus datos, acuerdos y tarifas | H-256 |
| AF-307 | 2026-12-19 | 2.9 · contenido de la auditoría y de los indicadores, antes del diseño | «Aprobar y diseñar (Recomendada)» | H-256, H-257 |
| AF-308 | 2026-12-19 | 2.9 · H-256: orden de la línea de tiempo (roza PI-35) | «Del inicio a hoy (Recomendada)»: registro inicial arriba; PI-35 se precisa para excluir las líneas de tiempo de un expediente | H-256 |
| AF-309 | 2026-12-19 | 2.9 · H-256: qué cuenta como «Dinero y DIAN» | «El plazo de pago y su modelo (Recomendada)»: además de lo dibujado, el plazo de pago y el modelo de tarifa del tercero; lista exacta en la fase 3 | H-256 |
| AF-310 | 2026-12-19 | 2.9 · H-256: exportar el expediente | «PDF del expediente (Recomendada)»: la historia tal como se ve, con el filtro, la fecha de generación y quién la generó | H-256 |
| AF-311 | 2026-12-19 | 2.9 · H-257: gráfica de facturado y cobrado de 12 meses (añadida por el diseño) | «Se queda (Recomendada)»: en «Dinero y cartera»; con «Año» muestra años | H-257 |
| AF-312 | 2026-12-19 | 2.9 · H-257: medida de «Mercancía que más se mueve» | «Toneladas que entran y salen (Recomendada)» | H-257 |
| AF-313 | 2026-12-19 | 2.9 · H-257: corte de depósitos activos, días promedio y cartera | «Al cierre del período (Recomendada)»: último día del mes o año; período actual, a hoy | H-257 |
| AF-314 | 2026-12-19 | 2.9 · H-257: bloque «Personal» | «Usuario abre la auditoría (Recomendada)»: cada usuario enlaza a la auditoría filtrada por él; comparación solo en totales | H-256, H-257 |
| AF-315 | 2026-12-19 | 2.9 · aprobación del diseño de «2.9 Auditoría» y «2.9 Indicadores» | «Aprobar con estas respuestas (Recomendada)»: con AF-308 a AF-314; registro inicial visible con el filtro; tiquete por número o placa; «Año» compara con el año anterior | H-256, H-257 |
| AF-316 | 2026-12-19 | 2.9 · H-256/H-257: cómo funciona el enlace por usuario (AF-314 frente a AF-302) | «Expediente "Usuario" (Recomendada)»: cuarto tipo de búsqueda; sus cambios en el período, en línea de tiempo, con el expediente de cada uno y su enlace; no vuelve la tabla técnica | H-256, H-257 |
| AF-317 | 2026-12-19 | 2.9 · ajuste del usuario al aprobar la 2.9 (reemplaza AF-299 y AF-303 en quién ve) | «Las dos vistas de indicadores y auditoria solo van a estar visibles para un nuevo rol, este nuevo rol solo puede ver estas dos vistas, el usuario se crea por semilla y se asigna un password provisional, al ingresar lo cambia y para poder restaurar la contraseña lo hace como el admin. este usuario no debe listarse en la lista de usuario de la plataforma, ni tampoco el rol» (reabre DEC-030) | H-256, H-257 |
| AF-318 | 2026-12-19 | 2.9 · nombre del rol nuevo | «Auditor» | H-256, H-257 |
| AF-319 | 2026-12-19 | 2.9 · consecuencias del rol nuevo y aprobación de la sección | «Apruebo y arma el documento (Recomendada). Si, de hecho en las vistas de la operación no debe haber alución a la auditoria. Estas dos vistas son de solo conocimiento del usuario que tiene ese rol. En cuento a las alertas le pueden seguir llegando al admin.» | H-256, H-257 |
| AF-320 | 2026-12-19 | Cierre · commit y push del documento de la fase 2 en `docs` (main) | «Commit y push (Recomendada)»: el documento y su fila en `levantamiento-2026-12/README.md`; sin tocar el plan maestro ni el tablero del sprint | Documento |
| AF-321 | 2026-12-19 | Cierre · agregar DEC-126, las notas a las decisiones que cambian y los patrones PI-08 y PI-35 (§4) | «Sí, agrégalas (Recomendada)» | §4; `contexto/decisiones.md`; `contexto/patrones-de-interfaz.md` |

## 4. Decisiones vigentes que se reabren o precisan

El usuario aprobó cada cambio al aprobar su sección, y el 2026-12-19 aprobó agregar estos textos a `contexto/decisiones.md` y a `contexto/patrones-de-interfaz.md` (`AF-321`).

### 4.1. Decisión nueva

Va en una sección nueva, «10. Levantamiento de diciembre de 2026», con su fila en el índice: `DEC-126…` | Levantamiento de diciembre de 2026.

> **DEC-126 — Análisis funcional de la fase 2 del sprint 12** (2026-12-19). Respuestas del usuario en `levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md` (AF-201 a AF-321, RQ-201 a RQ-258), con los diseños del lienzo «Sprint 12 · Rediseños de la fase 2». Todo lo acordado **se construye** y necesita plan cerrado (`DEC-001`).
> - **Enmienda:**
>   - `DEC-030`: un séptimo rol, «Auditor», oculto y de solo consulta, con una sola cuenta sembrada. Es el único que ve la Auditoría y los Indicadores del negocio (AF-317 a AF-319);
>   - `DEC-054`: el Diario de ingresos no lleva pesos (AF-285);
>   - `DEC-060`: la banda de inspección dice «INSPECCIÓN FÍSICA» (AF-237);
>   - `DEC-080`:
>     - AF-12: el manifiesto es opcional en exportación e inspección (AF-217);
>     - AF-33: el cobro de una guía con varios depósitos puede ser uno por depósito (AF-266, AF-267);
>     - la nota del 2026-11-26: el depósito es «Nacionalizado» por el interruptor de CE o con el 100 % levantado (AF-242, AF-243, AF-257);
>   - `DEC-084` y `DEC-124` D1: el tipo de mercancía lo asigna y lo cambia solo Facturación (AF-262, AF-263);
>   - `DEC-089`: el Auditor entra a los Indicadores del negocio (AF-304, AF-317);
>   - `DEC-093`: las toneladas se redondean a enteras después del prorrateo, con mínimo de 1 t si hay saldo (AF-268, AF-283);
>   - `DEC-100`: Facturas y Archivadas muestran dos acciones (AF-293);
>   - `DEC-104` P3 y D4: hay un exporte de lo no nacionalizado, y lo nacionalizado se define por el estado del depósito (AF-246, AF-259, AF-260);
>   - `DEC-119`:
>     - D10: la mercancía va en dos líneas y «+n más» (AF-219);
>     - D19: las filas anuladas van sin menú (AF-210) y las demás muestran dos acciones (AF-291);
>   - `DEC-121` D11 y D12: anular el origen alcanza a su factura y a sus pagos, y anular el depósito aplica la misma regla a Báscula (AF-203 a AF-206, AF-213);
>   - `DEC-124` D9: las correcciones de pesos las ve solo el Auditor (AF-317).
> - **Precisa:**
>   - `DEC-021`: una factura a crédito admite líneas a mano antes del N.º SIIGO (AF-269 a AF-271, AF-274, AF-281);
>   - `DEC-053`: «Descartar» una factura de almacenamiento anulada (AF-211);
>   - `DEC-087`, `DEC-088` y `DEC-102`: Pendientes recibe las facturas con N.º SIIGO por revisar (AF-204, AF-213);
>   - `DEC-118` (PI-34): la salida por tiquete llena también el conductor y la empresa (AF-234).
> - **Excepciones a `DEC-005`:** Comercio Exterior deja de asignar el tipo (AF-262), y Administración deja de ver la auditoría (AF-317 a AF-319).
> - **También cambia:**
>   - reglas de planes cerrados del sprint 11: P-F03UI D6, P-F04 D4, D19, D35, D36 y D42, P-F05 D39, P-F05QA D21, P-F06 D10 y D18, P-PDFCL D15 y P-PREQA D24;
>   - los cambios CHG-08, CHG-22 y CHG-51;
>   - los patrones PI-08 y PI-35.
> - **Fuente:** el usuario, sección por sección (AF-216, AF-220, AF-232, AF-239, AF-261, AF-284, AF-289, AF-298 y AF-319) y al cierre (AF-321).

### 4.2. Notas para las decisiones vigentes

Cada nota se agrega al final de su decisión, en cursiva, como las enmiendas de hoy.

| Decisión | Cambio | AF | Nota propuesta |
| --- | --- | --- | --- |
| `DEC-021` | Precisa | `AF-269` a `AF-271`, `AF-274`, `AF-281` | *Precisada por `DEC-126` (2026-12-19): no se crean facturas a mano, pero en «Facturar» de una factura a crédito, antes del N.º SIIGO, se agregan y se quitan líneas a mano. El servicio es uno de la factura u «Otros servicios». Las líneas de una operación no se quitan.* |
| `DEC-030` | Enmienda | `AF-317` a `AF-319` | *Enmendada por `DEC-126` (2026-12-19): hay un séptimo rol, «Auditor». Ve solo la Auditoría y los Indicadores del negocio, y nadie más los ve. Tiene una sola cuenta, sembrada con los datos de la configuración del servidor. No aparece en la lista de usuarios ni en los selectores de rol, y Administración no lo administra.* |
| `DEC-053` | Precisa | `AF-211` | *Precisada por `DEC-126` (2026-12-19): una factura de almacenamiento anulada y sin refacturar se puede «Descartar», con motivo obligatorio. Sale de Pendientes y su período queda sin cobro.* |
| `DEC-054` | Enmienda | `AF-285` | *Enmendada por `DEC-126` (2026-12-19): el Diario de ingresos no lleva pesos, ni en pantalla, ni en PDF, ni en Excel.* |
| `DEC-060` | Enmienda | `AF-237` | *Enmendada por `DEC-126` (2026-12-19): la banda de inspección dice «INSPECCIÓN FÍSICA» en las dos etiquetas y en el PDF del depósito, y «Inspección física» en la ficha del QR.* |
| `DEC-080` | Enmienda | `AF-217`, `AF-266`, `AF-267`, `AF-242`, `AF-243`, `AF-257` | *Enmendada por `DEC-126` (2026-12-19).* *(1) AF-12: el número y el peso del manifiesto son obligatorios solo en importación.* *(2) AF-33: al emitir una guía con dos o más depósitos, el operario elige un cobro por la guía o uno por cada depósito.* *(3) Nota del 2026-11-26: el depósito es «Nacionalizado» si CE activó su interruptor o si todos sus productos tienen el saldo por nacionalizar en cero; si no, es «Sin nacionalizar», aunque tenga levantes.* |
| `DEC-084` y `DEC-124` D1 | Enmienda | `AF-262`, `AF-263` | *Enmendada por `DEC-126` (2026-12-19): el tipo de mercancía lo asigna y lo cambia solo Facturación, desde Pendientes, en cualquier depósito en Borrador o Confirmado. Comercio Exterior deja de verlo y de editarlo.* |
| `DEC-087`, `DEC-088` y `DEC-102` | Precisa | `AF-204`, `AF-213` | *Precisada por `DEC-126` (2026-12-19): una factura con N.º SIIGO o consolidada cuyo origen se anuló vuelve a Pendientes con una alerta. Sale de allí al anularla o al marcarla como revisada, con motivo.* |
| `DEC-089` | Enmienda | `AF-304`, `AF-317` | *Enmendada por `DEC-126` (2026-12-19): el rol Auditor entra a «Indicadores del negocio», un tablero del negocio que no es de un módulo. Los demás roles entran como hoy.* |
| `DEC-093` | Enmienda | `AF-268`, `AF-283` | *Enmendada por `DEC-126` (2026-12-19): en las tarifas por tonelada, primero se prorratea el peso por saldo y luego las toneladas se redondean a enteras, con ,5 hacia arriba. Si el depósito tiene saldo y el redondeo da 0 t, se cobra 1 t. Los tramos se comparan con las toneladas redondeadas.* |
| `DEC-100` | Enmienda | `AF-293` | *Enmendada por `DEC-126` (2026-12-19).* *Facturas muestra «Pagar ▾» (o «Ver detalle») y «Facturar» (o «Descargar PDF»).* *Archivadas muestra «Ver detalle» y «Descargar PDF».* *Las demás acciones van en el ⋮.* |
| `DEC-104` | Reabre P3 y D4 | `AF-246`, `AF-259`, `AF-260`, `AF-242` | *Enmendada por `DEC-126` (2026-12-19): el inventario es una sola página con tres exportes: general, nacionalizado y no nacionalizado. Lo nacionalizado se define por el estado del depósito, no por tener al menos un levante.* |
| `DEC-118` | Precisa PI-34 | `AF-234` | *Precisada por `DEC-126` (2026-12-19): en la salida global o por tiquete, el primer tiquete marcado llena el vehículo, el conductor y la empresa de transporte de su ingreso, y los tres se pueden cambiar.* |
| `DEC-119` | Enmienda D10 y D19 | `AF-210`, `AF-219`, `AF-291` | *Enmendada por `DEC-126` (2026-12-19).* *(1) D10: la mercancía va en dos líneas y «+n más» abre todas.* *(2) D19: una fila anulada no tiene ⋮; las demás muestran «Imprimir» y, según el estado, «Cerrar sin repesaje» o «Repesar».* |
| `DEC-121` | Enmienda D11 y D12 | `AF-203` a `AF-206`, `AF-213` | *Enmendada por `DEC-126` (2026-12-19).* *(1) D11: anular el origen anula su factura no consolidada sin N.º SIIGO, con su pago. La factura con N.º SIIGO o consolidada queda para revisión, con alerta, y Facturación la anula en un paso.* *(2) D12: anular el depósito aplica esa regla a sus entradas de Báscula.* |
| `DEC-124` D9 | Enmienda | `AF-317` | *Enmendada por `DEC-126` (2026-12-19): el peso anterior y el motivo de las correcciones los ve solo el rol Auditor, en su Auditoría.* |

### 4.3. Reglas de planes cerrados, cambios y patrones

Los planes cerrados no se editan: la regla nueva vive en `DEC-126` y en este documento. Los patrones PI-08 y PI-35 sí cambian en `contexto/patrones-de-interfaz.md` (`AF-321`).

| Regla | Cambio | AF | Regla nueva |
| --- | --- | --- | --- |
| PI-08 y P-F03UI D6 | Enmienda | `AF-290` | Con más de tres acciones posibles por tabla, la fila muestra sus dos acciones principales según su estado, y el ⋮ con las demás. Hoy aplica a los historiales de Báscula, Salidas y Facturas |
| PI-35 | Precisa | `AF-308` | Las líneas de tiempo de un expediente van del registro inicial a hoy |
| P-F04 D4 y D19 | Enmienda | `AF-251`, `AF-252` | La ubicación del sistema se llama `PATIO-V` |
| P-F04 D35 y D36 | Precisa | `AF-294` | El correo de Bodega sale una vez por registro, en rojo |
| P-F04 D42 | Reemplazada | `AF-246` | El inventario no tiene pestañas |
| P-F05 D39 | Enmienda | `AF-297` | «Confirmar» es un botón visible en Borrador |
| P-F05QA D21 | Enmienda | `AF-236` | La planilla de envío es de cada entrada |
| P-F06 D10 | Enmienda | `AF-292` | Salidas muestra «Ver» y «Completar» o «Descargar guía» |
| P-F06 D18 | Enmienda | `AF-221`, `AF-231` | La firma del conductor es opcional |
| P-PDFCL D15 | Enmienda | `AF-237` | La banda dice «INSPECCIÓN FÍSICA» |
| P-PREQA D24 | Actualiza | `AF-286` | «Póliza» va en el grupo «Facturación» del menú |
| CHG-08 | Reemplazado | `AF-214` | La entrada sin pesaje ya recibida se anula con su recepción |
| CHG-22 | Reemplazado en estos casos | `AF-206` | Facturación anula la factura y sus pagos en un paso |
| CHG-51 | Precisa | `AF-317` | La recuperación por correo vale también para el Auditor |

### 4.4. Lo que no cambia

Se revisaron y siguen igual:
- `DEC-029` (levante completo), `DEC-055` (los jobs no auditan), `DEC-061` (lector de etiquetas), `DEC-070` (avisos por rol), `DEC-081` (fórmula «descargada o sobre vehículo»), `DEC-083`, `DEC-091`, `DEC-097`, `DEC-109`, `DEC-111` (se aplica), `DEC-112` D12, `DEC-115`, `DEC-122`;
- `DEC-080` AF-87;
- `DEC-119` D8;
- `DEC-124` D7;
- P-F03QA D7 a D11;
- P-F06 D15.

## 5. Pendientes abiertos

El usuario resolvió todas las decisiones funcionales. Quedan seis preguntas para el cliente, que las resuelve con su asesor aduanero o con la DIAN. Ninguna regla de este análisis borra registros ni deja de conservar lo que hoy se guarda.

| # | Pendiente | Sección | Quién responde | Qué cambia según la respuesta |
| --- | --- | --- | --- | --- |
| 1 | ¿Acepta la DIAN que la recepción anulada se conserve anulada, sin borrarla? | 2.1 | Cliente o DIAN | Nada, si la acepta. Si no, se revisa RQ-206 |
| 2 | ¿Exige la DIAN el número de manifiesto en el ingreso de exportación? | 2.2 | Cliente o DIAN | RQ-211 vuelve a exigirlo en exportación |
| 3 | ¿Permite la norma dejar la mercancía sobre el vehículo? ¿Cómo debe verse esa ubicación en lo que se entrega a la DIAN, y sirve `PATIO-V`? | 2.3 y 2.5 | Cliente o DIAN | RQ-216 y RQ-231 |
| 4 | ¿Exige la DIAN la firma del conductor en el recibo o en el despacho? | 2.3 | Cliente o DIAN | RQ-215 |
| 5 | ¿Pide la DIAN el peso en el Diario de ingresos? | 2.7 | Cliente o DIAN | RQ-246 |
| 6 | ¿Puede la DIAN pedir el registro de cambios del sistema? ¿En qué forma (en pantalla, en un archivo o con un usuario propio) y por cuánto tiempo se conserva? | 2.9 | Cliente y su asesor | Si hace falta cifrar o separar la auditoría, si hay retención y cómo se entrega (RQ-254, RQ-257) |


## 6. Matriz de cobertura

Ningún elemento de la fase 1 queda sin destino: 57 hallazgos, 5 propuestas, 12 agrupaciones y 11 consideraciones.

### 6.1. Hallazgos (57)

| Hallazgo | Sección | Requerimientos o decisión |
| --- | --- | --- |
| H-201 | 2.8 | RQ-249, RQ-250 |
| H-202 | 2.2 | RQ-211 |
| H-203 | 2.2 | RQ-212 |
| H-204 | 2.2 | RQ-213 |
| H-205 | 2.1 | RQ-201, RQ-202, RQ-203, RQ-204, RQ-205, RQ-210 |
| H-206 | 2.1 | RQ-202, RQ-206 |
| H-207 | 2.1 | RQ-207 |
| H-208 | 2.8 | RQ-251 |
| H-209 | 2.2 | RQ-214 |
| H-210 | 2.3 | RQ-215 |
| H-211 | 2.3, 2.5 | RQ-216, RQ-231 |
| H-212 | 2.3, 2.5 | RQ-216, RQ-231 |
| H-213 | 2.3 | Sin requerimiento (`AF-201`) |
| H-214 | 2.3 | RQ-217, RQ-218 |
| H-215 | 2.8 | RQ-252 |
| H-216 | 2.5 | RQ-230 |
| H-217 | 2.4 | RQ-219 |
| H-218 | 2.6 | RQ-233 |
| H-219 | 2.4 | RQ-220 |
| H-220 | 2.1 | RQ-201, RQ-202, RQ-203, RQ-204 |
| H-221 | 2.1 | RQ-208 |
| H-222 | 2.1 | RQ-201, RQ-202, RQ-205 |
| H-223 | 2.8 | RQ-253 |
| H-224 | 2.6 | RQ-237 |
| H-225 | 2.4 | RQ-221 |
| H-226 | 2.4 | RQ-222 |
| H-227 | 2.4 | RQ-223 |
| H-228 | 2.7 | RQ-244 |
| H-229 | 2.5 | RQ-226 |
| H-230 | 2.5 | RQ-227 |
| H-231 | 2.5 | RQ-226 |
| H-232 | 2.5 | RQ-228 |
| H-233 | 2.5 | RQ-228 |
| H-234 | 2.5 | RQ-229 |
| H-235 | 2.4 | RQ-224 |
| H-236 | 2.1 | RQ-208 |
| H-237 | 2.8 | RQ-251 |
| H-238 | 2.4 | RQ-225 |
| H-239 | 2.1 | RQ-203, RQ-209 |
| H-240 | 2.6 | RQ-239 |
| H-241 | 2.6 | RQ-238 |
| H-242 | 2.6 | RQ-234 |
| H-243 | 2.6 | RQ-235 |
| H-244 | 2.6 | RQ-240 |
| H-245 | 2.6 | RQ-236 |
| H-246 | 2.6 | RQ-241 |
| H-247 | 2.6 | RQ-242 |
| H-248 | 2.1 | RQ-210 |
| H-249 | 2.8 | RQ-251 |
| H-250 | 2.6 | RQ-243 |
| H-251 | 2.5 | RQ-230, RQ-232 |
| H-252 | 2.7 | RQ-245 |
| H-253 | 2.7 | RQ-246 |
| H-254 | 2.7 | RQ-247 |
| H-255 | 2.7 | RQ-248 |
| H-256 | 2.9 | RQ-254, RQ-255, RQ-256, RQ-257 |
| H-257 | 2.9 | RQ-254, RQ-258 |

### 6.2. Propuestas no aprobadas de la fase 1 (5)

| Propuesta | Sección | Qué decidió el usuario | Requerimientos |
| --- | --- | --- | --- |
| PR-201 | 2.1 | Se aprueba con un alcance: la factura sin N.º SIIGO se anula con su origen (`AF-203`). La que tiene N.º SIIGO o es consolidada queda para revisión con alerta (`AF-204`) | RQ-201, RQ-202 |
| PR-202 | 2.4 | No se aprueba como se pidió: no hay etapa Amparados en inspección, y la etiqueta toma los productos registrados en el ingreso (`AF-235`) | RQ-222 |
| PR-203 | 2.8 | Se elige «una sola vez», al llegar a rojo. No hay resumen diario (`AF-294`) | RQ-249 |
| PR-204 | 2.3 | Se aprueba como una vista con dos pasos numerados (`AF-223`), con los diseños aprobados (`AF-228`) | RQ-217, RQ-218 |
| PR-205 | 2.5 | Se elige la variante B, fila expandible (`AF-247`), en una sola página «Inventario» (`AF-246`) | RQ-230 |

### 6.3. Agrupaciones (12)

| Agrupación | Hallazgos | Secciones | Requerimientos |
| --- | --- | --- | --- |
| AG-201 · Anulaciones y cobros dobles | H-205, H-206, H-207, H-220, H-221, H-222, H-236, H-239, H-248 | 2.1 | RQ-201, RQ-202, RQ-203, RQ-204, RQ-205, RQ-206, RQ-207, RQ-208, RQ-209, RQ-210 |
| AG-202 · Inventario, levantes y nacionalización | H-211, H-212, H-216, H-229, H-230, H-231, H-232, H-233, H-234, H-251 | 2.3, 2.5 | RQ-216, RQ-226, RQ-227, RQ-228, RQ-229, RQ-230, RQ-231, RQ-232 |
| AG-203 · Acciones visibles | H-207, H-208, H-215, H-223, H-237, H-249 | 2.1, 2.8 | RQ-207, RQ-251, RQ-252, RQ-253 |
| AG-204 · Cliente, tipo y «Facturar a» | H-218, H-242, H-243, H-245 | 2.6 | RQ-233, RQ-234, RQ-235, RQ-236 |
| AG-205 · Cobro y armado de las facturas | H-224, H-240, H-241, H-244, H-245, H-246, H-247 | 2.6 | RQ-236, RQ-237, RQ-238, RQ-239, RQ-240, RQ-241, RQ-242 |
| AG-206 · Rediseños | H-214, H-216, H-250, H-251, H-256, H-257 | 2.3, 2.5, 2.6, 2.9 | RQ-217, RQ-218, RQ-230, RQ-232, RQ-243, RQ-254, RQ-255, RQ-256, RQ-257, RQ-258 |
| AG-207 · Transporte, documentos y planillas | H-202, H-219, H-227, H-238, H-253 | 2.2, 2.4, 2.7 | RQ-211, RQ-220, RQ-223, RQ-225, RQ-246 |
| AG-208 · Duplicadas en la cola de Báscula | H-203, H-204 | 2.2 | RQ-212, RQ-213 |
| AG-209 · Rótulos y menú | H-225, H-228, H-252, H-255 | 2.4, 2.7 | RQ-221, RQ-244, RQ-245, RQ-248 |
| AG-210 · Notificaciones | H-201, H-234, H-248 | 2.1, 2.5, 2.8 | RQ-210, RQ-229, RQ-249, RQ-250 |
| AG-211 · Evidencias y «sobre vehículo» | H-210, H-211, H-212, H-213 | 2.3, 2.5 | RQ-215, RQ-216, RQ-231 |
| AG-212 · Auditoría y Administración | H-256, H-257 | 2.9 | RQ-254, RQ-255, RQ-256, RQ-257, RQ-258 |

### 6.4. Consideraciones de la fase 1, §9 (11)

| Punto | Dónde se trató |
| --- | --- |
| 1. Choques con decisiones vigentes | En cada sección (c y e). Los cambios aprobados, en §4 |
| 2. Análisis pedidos de forma expresa | 2.1 (H-206, H-220, H-221, H-222, H-236, H-239), 2.3 y 2.5 (H-212), 2.6 (H-241) y 2.5 (H-216) |
| 3. «Sobre vehículo» alimenta la facturación | 2.3 (`AF-222`) y 2.5 (`AF-251` a `AF-253`): se oculta en lo operativo y `DEC-081` sigue usando la marca. RQ-216 y RQ-231 |
| 4. Lo que exige la DIAN | 2.5 (RQ-227, RQ-228 y RQ-232) y los pendientes 3 y 5 de §5 |
| 5. Posibles urgencias | Ninguna (`AF-202`). Los defectos confirmados, en §7.5 |
| 6. Rediseños antes del código | 2.3 (`AF-228`), 2.5 (`AF-256`), 2.6 (`AF-280`) y 2.9 (`AF-315`, `AF-319`). El lienzo, en §0.4 |
| 7. Datos por confirmar en el código | 2.8 (H-201), 2.4 (H-217) y 2.6 (H-224, H-244 y H-247), en «Hoy» de cada sección |
| 8. Puntos con más de una lectura | 2.6 (H-246: `AF-269` a `AF-271`; H-240: `AF-272`), 2.1 (H-236: `AF-208`) y 2.7 (H-253: `AF-285`) |
| 9. Información interna frente a la DIAN | 2.3, 2.5 y 2.9, en «Impacto · DIAN» de cada una, y los pendientes 3 y 6 de §5 |
| 10. Volumen de la auditoría | 2.9 (`AF-300`, RQ-257) |
| 11. Un descargue puede tardar una semana | 2.3 (H-213, sin requerimiento) y 2.8 (alertas de atraso, RQ-249) |

## 7. Consideraciones para la fase 3

Esta sección no es un plan técnico: no ordena, no estima y no prioriza. Reúne lo que la fase 3 necesita tener en cuenta.

### 7.1. Dependencias entre requerimientos

- **Anulaciones (AG-201).**
  - RQ-201 a RQ-210 son un solo bloque.
  - RQ-205 (depósito) y RQ-206 (entrada recibida) aplican las reglas de RQ-201 a RQ-203.
  - RQ-210 (alertas en Pendientes) se alimenta también de los cambios de cliente y tipo de RQ-234.
- **Guía y facturas.**
  - RQ-237 (cobro por depósito) debe convivir con las anulaciones de la guía: RQ-201 a RQ-204 y RQ-208.
  - RQ-241 (líneas a mano) toca el detalle de RQ-243 y la anulación en un paso de RQ-203.
- **Tipo de mercancía.**
  - RQ-233, RQ-234 y RQ-235 van juntos: el tipo sale de Comercio Exterior solo cuando Facturación ya puede asignarlo en Pendientes.
  - RQ-236 (importador) usa la misma franja de datos que RQ-243.
- **Bodega y la DIAN.**
  - RQ-215 a RQ-218 van juntos: la firma opcional y «sobre vehículo» viven en los modales rediseñados.
  - RQ-216 y RQ-231 (`PATIO-V`) se completan entre sí y tocan los exportes de RQ-232 y la ficha del QR.
- **Inventario y levantes.**
  - RQ-228 (estado del depósito) va antes que RQ-229 (aviso) y que RQ-232 (exportes por estado).
  - RQ-226 y RQ-227 alimentan la columna de levantes de RQ-230.
- **PDF y etiquetas del depósito.** RQ-219 (responsable), RQ-221 (banda), RQ-222 (Ampara de inspección) y RQ-223 (planilla) tocan los mismos documentos.
- **Acciones visibles.** RQ-251 en Báscula se combina con RQ-207 (filas anuladas sin menú).
- **Auditoría e indicadores.**
  - RQ-254 (rol Auditor) va antes que RQ-255, RQ-256 y RQ-258.
  - El bloque de personal de RQ-258 usa el expediente de usuario de RQ-255.
  - RQ-257 debe seguir auditando los cambios de CE del depósito, porque RQ-219 los usa para calcular el responsable.

### 7.2. Datos existentes que hay que corregir o migrar

| Sección | Dato | Qué hacer |
| --- | --- | --- |
| 2.1 | Facturas de contado pagadas cuyo origen ya se anuló, recepciones activas sobre entradas anuladas y cobros de báscula de depósitos anulados | Contarlos en staging y decidir si se corrigen |
| 2.4 | Planilla de envío del depósito | Copiarla a todas sus entradas |
| 2.4 | Responsable del PDF del depósito | Calcularlo con los cambios de CE ya registrados. Sin ellos, es quien registró en Báscula |
| 2.5 | Ubicación del sistema | Renombrarla a `PATIO-V` |
| 2.5 | Depósitos con levantes parciales | Pasan a «Sin nacionalizar». Antes del despliegue, CE debe revisar los que ya están nacionalizados y activar su interruptor |
| 2.6 | Servicio «Otros servicios» | Sembrarlo con IVA 19 % |
| 2.6 | Borradores de almacenamiento con período abierto | Recalcularlos con el redondeo de toneladas. Antes, estimar cuántos cambian |
| 2.6 | País de los vehículos importados del legacy | Llevarlo al catálogo antes de mostrar las siglas ISO |
| 2.8 | Avisos de Bodega ya enviados | No se reenvían. El control nuevo debe recordar lo enviado aunque el reloj vuelva a empezar |
| 2.9 | Filas de auditoría de hoy | Se conservan y deben ligarse a su expediente |
| 2.9 | Cuenta del Auditor | Sembrarla en cada ambiente con datos de la configuración del servidor, que no se escriben en ningún documento |

### 7.3. Verificaciones antes de corregir

- **H-203:** reproducir en local la duplicada que toma el lugar del original, para confirmar la causa (2.2).
- **RQ-222:** verificar el saldo de la etiqueta cuando los productos se agregan después de la recepción (2.4).
- **Reportes de facturación:** revisar que «Cobros por servicio», «Facturación anual» y el reporte diario de báscula traten como anulada la factura anulada en un paso (2.1).

### 7.4. Decisiones técnicas que quedan para la fase 3

- **2.5:** ampliar la política de los exportes aduaneros a Bodega y Facturación, con un ajuste chico de `WmsPolicyRoles`.
- **2.7:** dar al select de RQ-247 una fuente de depósitos que puedan consultar Comercio Exterior y Facturación. Hoy el select es de Administración y Bodega, y omite los depósitos sin saldo.
- **2.8:** definir cómo se recuerda el aviso enviado por registro. La clave de hoy incluye el inicio del reloj.
- **2.9:**
  - la lista exacta de lo que se audita;
  - cómo se liga cada fila a su expediente;
  - qué muestra el expediente de los registros que dejan de auditarse;
  - de dónde sale cada indicador, sobre todo la cartera por antigüedad;
  - qué pasa con la ruta `/reports/statistics`;
  - cómo se excluye al Auditor de las listas y de los avisos;
  - qué pasa si el correo del Auditor deja de servir.

### 7.5. Correcciones urgentes y último lote

- **Urgencias:** ninguna (`AF-202`). Si el usuario cambia de opinión, los defectos confirmados son:
  - H-202: inspección con carta porte, que hoy responde 400;
  - H-205, H-220 y H-222: los cobros dobles;
  - H-228: el rótulo del Diario de salidas;
  - H-244: el PDF del grupo de contado.
- **Último lote (P-48, AG-212):** la sección 2.9, RQ-254 a RQ-258.
  - No bloquea al resto: lo demás se puede desplegar sin ella.
  - Depende de las respuestas del pendiente 6 (§5) para el resguardo técnico.

