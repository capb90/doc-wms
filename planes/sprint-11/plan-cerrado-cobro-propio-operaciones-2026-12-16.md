# Plan cerrado — Báscula, montacargas y guías muestran solo su propio cobro, aunque Facturación consolide la factura

> **Fecha:** 16 de diciembre de 2026.
>
> **Estado:** **aprobado por el usuario el 2026-12-16, con P1 = A** («Apruebo con P1 = A»). BE-1, BE-2 e I cerradas. **Ampliado el mismo día a toda la app menos Facturación** (§9), con la fase BE-3 + I-2, también cerrada. **Ejecutado completo; QA del usuario aprobada y fusionado en `develop` el 2026-12-16 (BE `04e4f0bd`); en staging como `v1.0.0-rc.7` el 2026-12-17, con la migración y el relleno.** Fases orquestadas en sesiones; notas en `code_workspace/.orquestacion/cobro-propio-operaciones/` (fuera de git).
>
> **Origen:** hallazgo del usuario en su revisión local del 2026-12-16. En `/operations/weighbridge/history/weighing-only`, el ciclo `6bcc23b7-6aae-4fb1-983e-b5af2876db50` (tiquete `2026T00035`, solo báscula) muestra un cobro de **$ 54.750**, y su tiquete con recibo imprime en el detalle «Servicio de Báscula · $ 29.750» **y** «Guía de Salida 2026S00013 - Salida 2026SM00020 · $ 25.000».
>
> **Regla del usuario (respuestas del 2026-12-16):**
> 1. «La consolidación nace solo en facturación y para ese módulo; en báscula, montacargas y guías de salida se factura solo el servicio correspondiente.»
> 2. «No debe haber retroceso en la consolidación de facturas en facturación»: se mantiene como está implementada (`DEC-109`, `DEC-112` a `DEC-115`), también en Almacenamiento y en los grupos de contado.
> 3. Los datos de prueba de local se dejan como están; la QA se hace con ingresos nuevos.
>
> **Base:** BE `develop` `fc4e2525` (ya con los pesos del tiquete, `v1.0.0-rc.6`); FE `develop` `2f79f11`; docs `main` `02e909e`. Las referencias `archivo:línea` de §1 se tomaron sobre `43cd4b2a`; las de `WeighbridgeTicketPdfService.cs` se movieron con los pesos del tiquete.
>
> **Rama:** `ac/cobro-propio-operaciones`, solo en el BE, desde `develop`. Pasa a `develop` solo con la QA del usuario.
>
> **Backend:** sí, con una migración (dos columnas nulas) y un relleno por endpoint de Admin. El contrato no cambia de forma: cambian los valores. **Frontend:** no (las pantallas pintan lo que da el API).
>
> **Rutas:** `B/` = `Backend/wms-api/`, `BA/` = `B/Wms.Application/`, `F/` = `Frontend/wms/`.

---

## 1. Diagnóstico (con su fuente)

### 1.1 Qué pasó con el ciclo del hallazgo (`wmsdb`)

- La factura `QA-AQ-06` nació con el ciclo el 10/12 a las 14:33 (hora de Colombia), con una sola línea: `BASCULA`, $ 25.000 + IVA = $ 29.750.
- A las 18:30 del mismo día, «Facturar: unir otros cobros del cliente» (`audit_logs`; `DEC-109`, D1 a D8) copió la línea de la guía `2026S00013` a `QA-AQ-06`, repuntó la guía a la copia (`dispatch_guides.invoice_item_id`), eliminó el borrador de la guía y aprobó la factura. Total: subtotal $ 50.000 + IVA $ 4.750 = **$ 54.750**.
- Hoy esa misma unión se hace en «Consolidar facturas» › Otros servicios a crédito (`DEC-112`, `DEC-115`). La unión es correcta para Facturación; el defecto está en cómo la leen los módulos de operación.

### 1.2 Dónde los módulos de operación leen la factura completa

| Lugar | Qué lee hoy | Fuente (develop) |
| --- | --- | --- |
| Tiquete de báscula, recibo | todas las líneas de la factura y su total | `BA/Weighbridge/Common/Services/WeighbridgeTicketPdfService.cs:183, :254` (`BuildTicketDocument`) |
| Historial de báscula, columna «Valor», y detalle («Total cobrado», «Cobro») | `ChargedAmount => Invoice?.Total` y `Billing.totalCharged = invoice.Total` | `BA/Weighbridge/Common/Services/WeighbridgeEntryReader.cs:82, :149, :168`; `BA/Weighbridge/Queries/GetWeighbridgeDetail/GetWeighbridgeDetailHandler.cs:153` |
| `GET weighbridge/{id}`, `GET weighbridge/cycles/{id}` y `GET weighbridge/{id}/invoice` | totales, todas las líneas y todos los pagos | `BA/Weighbridge/Queries/GetWeighbridgeCycle/GetWeighbridgeCycleHandler.cs:150, :190-215`; `BA/Weighbridge/Queries/GetInvoiceByWeighbridgeCycle/GetInvoiceByWeighbridgeCycleHandler.cs:50-75` |
| Reporte diario de facturación de báscula | subtotal, IVA y total de cada factura, y «facturado por tipo» con el total | `BA/Weighbridge/Common/Services/DailyBillingReportBuilder.cs:28-60, :125-131` |
| Montacargas, «Pagado» (lista, detalle y diálogo) | `Invoice.AmountPaid` de toda la factura | `BA/Warehouse/Common/Services/ForkliftUseReader.cs:88, :117` |
| Guías de salida | no muestran valores de la factura: solo su `InvoiceId` (`BA/Exits/Common/ExitReader.cs:226`, `BA/Exits/Queries/GetExitGuidesQuery.cs:145`); el PDF de la guía no lleva recibo | sin cambio |

En el frontend, `F/app/features/weighbridge/utils/history-display.ts`, `WeighbridgeHistoryDetail.vue`, `WeighbridgeEntryDetail.vue`, `WeighbridgeTicketStep.vue` y `ticket-print.ts` pintan `chargedAmount` y `totalCharged` tal como llegan; `F/app/features/warehouse/components/ForkliftUseDetail.vue` y `F/app/pages/warehouse/forklift/index.vue`, `paidAmount`.

### 1.3 El vínculo de cada operación con su línea

- La guía (`DispatchGuide.InvoiceItemId`) y el montacargas (`ForkliftUse.InvoiceItemId`) ya apuntan a **su línea**, y la unión y la refacturación las repuntan (`BA/Billing/Common/Services/InvoiceMerge.cs:592-610`, `BA/Billing/Commands/ReissueInvoice/ReissueInvoiceCommandHandler.cs:84-91`).
- La báscula apunta solo **a la factura**: `WeighbridgeCycle.InvoiceId` (solo báscula y salida, `AssignCycleInvoice`) y `WarehouseStorageEntry.WeighbridgeInvoiceId` (cada entrada, `RegisterPaidInvoice`); la unión y la refacturación repuntan la factura (`InvoiceMerge.cs:600, :605`; `ReissueInvoiceCommandHandler.cs:97, :103`). Hoy cada factura de báscula nace con **una** línea `BASCULA` (54 de 54 en `wmsdb`), pero si Facturación une dos tiquetes en una factura, no hay forma de saber qué línea es de cuál.

### 1.4 Lo que no está afectado

- **Anular un pesaje** (`InvoiceCancellationPolicy`): la unión solo ocurre al facturar, así que una factura unida nunca está en Borrador; el WMS no la anula y solo avisa para revisarla.
- **Reportes de Facturación** (cobros por servicio, por depósito, anual): ya suman por línea (`DEC-109`).
- **Grupos de contado** (`DEC-109` D9, `DEC-112`): cada cobro sigue siendo su propia factura con el N.º SIIGO compartido; el tiquete ya muestra solo lo suyo.

## 2. Decisiones

- **D1 — La consolidación no cambia.** Facturación sigue uniendo y agrupando como hoy (Almacenamiento, Otros servicios a crédito y grupos de contado). La regla vive en los módulos de operación.
- **D2 — Cada operación ve solo su cobro.** Báscula (tiquete de entrada, de salida y de solo báscula) y montacargas muestran **sus líneas** de la factura, con el N.º y el estado de la factura. «Valor», «Total cobrado» y «VALOR TOTAL» del recibo = suma del total de sus líneas; subtotal e IVA, los de sus líneas. Con una factura que solo tiene sus líneas, todo sale igual que hoy.
- **D3 — Vínculo por línea para la báscula**, como la guía y el montacargas: `WeighbridgeCycle.InvoiceItemId` (ciclo sin depósito) y `WarehouseStorageEntry.WeighbridgeInvoiceItemId` (cada entrada), nulos, con llave a `invoice_items` (`Restrict`, como la guía). Los vínculos a la factura se conservan (los usan muchas consultas). Se llenan al crear la línea (`Start*PendingBilling` y `Process*Payment` de solo báscula, salida y depósito, y `WeighbridgeZeroInvoice`) y se repuntan con el mapa de líneas en la unión (`CloneAndRelinkAsync`) y en la refacturación (`ReissueInvoiceCommandHandler`). Migración `AddWeighbridgeInvoiceItemLinks` con `dotnet ef`.
- **D4 — Relleno de lo existente** por endpoint de Admin, idempotente, como el de números de producto: `POST administration/legacy-import/weighbridge-invoice-lines`. Cada ciclo o entrada con factura y sin línea toma la línea `BASCULA` de su factura cuando es la única operación de báscula de esa factura. Si la factura tiene varias (tiquetes unidos), se emparejan por orden de creación de la operación y número de línea. Responde cuántos llenó y cuántos dejó sin emparejar.
- **D5 — Sin vínculo** (un relleno que no emparejó): las líneas de la operación son las de servicio `BASCULA` de su factura. Nunca se muestran líneas de otro servicio.
- **D6 — «Pagado» y pagos en una factura consolidada** (según P1). Con P1 = A: si la factura tiene solo las líneas de la operación, «Pagado» es el de la factura, como hoy; si tiene otras, «Pagado» = el total de sus líneas cuando la factura está Pagada y $ 0 en otro caso, con el estado de la factura al lado. Los pagos de una factura consolidada no se listan en los endpoints de báscula: son de Facturación.
- **D7 — La regla vive en código puro y probado:** `OperationCharge` (en `BA/Billing/Common/Services/`) recibe el estado, lo pagado y las líneas de la factura, y las líneas de la operación, y devuelve las líneas, el subtotal, el IVA, el total, lo pagado y si la factura está consolidada. Lectores, endpoints, tiquete y reporte solo la llaman.
- **D8 — Reporte diario de facturación de báscula:** cada fila y los totales suman las líneas de su ciclo o entrada, no la factura; «facturado por tipo», igual. Una factura con dos tiquetes cuenta las líneas de cada uno una vez.
- **D9 — Guías sin cambio de código:** ya se ligan por línea y sus pantallas no muestran valores de la factura. Se fija con una prueba.

## 3. Fases

| Fase | Repo | Qué |
| --- | --- | --- |
| BE-1 | BE | D3 y D4: entidades, configuración EF, migración `AddWeighbridgeInvoiceItemLinks`, llenado al crear la línea, repunte en la unión y la refacturación, endpoint del relleno; D7 (`OperationCharge`) con sus pruebas unitarias |
| BE-2 | BE | D2, D5, D6, D8 y D9: tiquete, `WeighbridgeEntryReader`, los tres endpoints de báscula, reporte diario y `ForkliftUseReader`; pruebas unitarias y de integración (factura consolidada de báscula + guía, dos tiquetes unidos, refacturación, montacargas antes y después del pago) |
| I | BE, docs | Suite completa (`Wms.Tests` y `Wms.IntegrationTests`), `has-pending-model-changes` limpio; relleno en `wmsdb`; QA-CP-01 a 07 en local con ingresos nuevos; `DEC-121`; estado y este plan |

Una fase por sesión, encadenadas (`DEC-081`). Criterio de salida de cada fase: pruebas de lo tocado en verde; commit y push de la rama.

## 4. Casos de QA (fase I, en local con ingresos nuevos)

| Caso | Qué se verifica |
| --- | --- |
| QA-CP-01 | Solo báscula a crédito y una guía a crédito, consolidadas en «Consolidar facturas» › Otros servicios: la factura de Facturación trae las dos líneas (sin cambio); el historial de solo báscula y su detalle muestran solo el valor de la báscula; el tiquete con recibo imprime solo «Servicio de Báscula», su total y el N.º de la factura |
| QA-CP-02 | Dos tiquetes de báscula consolidados en una factura: cada tiquete, su fila del historial y su detalle muestran solo su línea |
| QA-CP-03 | Período de almacenamiento consolidado con la báscula de entrada y un montacargas del depósito: el tiquete de entrada muestra solo la báscula; el montacargas, su valor y «Pagado» según D6 antes y después de pagar la factura |
| QA-CP-04 | Reporte diario de facturación de báscula del día de QA-CP-01 y 02: suma solo las líneas de báscula; la guía no entra |
| QA-CP-05 | Anular y refacturar la factura de QA-CP-01: el tiquete sigue mostrando solo su línea, ahora con el N.º de la refacturada |
| QA-CP-06 | Facturas no consolidadas (báscula de contado, a crédito sola y en $ 0 por acuerdo; montacargas de contado): tiquete, historial, detalle, reporte y «Pagado» iguales a hoy |
| QA-CP-07 | Relleno en `wmsdb`: cuántos ciclos y entradas quedan con su línea y cuántos sin emparejar; una segunda llamada no cambia nada |

## 5. Riesgos

- ~~**Choque con `ac/pesos-tiquete-bascula`**~~ Resuelto: los pesos del tiquete (`DEC-120`) ya están en `develop` (`55659ca5`, `v1.0.0-rc.6`) y esta rama sale de ahí.
- **Llave `Restrict` a la línea:** un borrado de líneas o de facturas que no repunte antes el ciclo o la entrada falla. La unión ya repunta antes de eliminar los borradores (`CloneAndRelinkAsync` y luego `RemoveEmptied`); el recálculo del almacenamiento solo borra líneas con período (`StorageBillingService.cs:695-715`).
- **Staging:** `migrate` y el relleno van con el despliegue y piden la aprobación del usuario. No se revisó si staging ya tiene facturas consolidadas con báscula; el relleno lo reporta.
- **Totales distintos entre módulos:** en una factura consolidada, Báscula y Montacargas muestran menos que Facturación. Es lo pedido; el N.º de la factura permite buscarla completa en Facturación.
- **«Pagado» en una factura consolidada con pago parcial** (P1 = A): el montacargas muestra $ 0 aunque la factura tenga abonos, porque un abono no se asigna a una línea.

## 6. Preguntas para el usuario

**Respuesta del usuario (2026-12-16):** «Apruebo con P1 = A».

- **P1 — «Pagado» del montacargas (y lo pagado en los endpoints de báscula) cuando la factura está consolidada:**
  - **A (recomendada):** el total de su línea si la factura está Pagada; $ 0 si no, con el estado de la factura («Pendiente», «Pago parcial») al lado.
  - **B:** lo pagado de la factura repartido en proporción al valor de cada línea.
  - **C:** sin valor («—») en una factura consolidada; solo el estado de la factura.

## 7. Mensajes de commit sugeridos

- BE-1: `feat(facturacion): la báscula se liga a su línea de la factura, con relleno de lo existente (BE-1, cobro propio de las operaciones)`
- BE-2: `fix(operaciones): báscula y montacargas muestran solo su cobro aunque la factura esté consolidada (BE-2, cobro propio de las operaciones)`

## 8. Registro de ejecución

| Fase | Estado | Commit | Notas |
| --- | --- | --- | --- |
| BE-1 | Cerrada el 2026-12-16 | BE `d9ce8add` | Migración `20261216235956_AddWeighbridgeInvoiceItemLinks` sin aplicar (la aplica I). Firmas de dominio con la línea (`AssignCycleInvoice`, `RegisterPaidInvoice`, `ReassignInvoice`, `AssignWeighbridgeInvoice`); `OperationCharge.Resolve`/`ResolveForLine`; relleno con `WeighbridgeInvoiceLineMatcher` (`linked`, `cyclesLinked`, `entriesLinked`, `alreadySet`, `unmatched`). Seis desvíos conservadores: en el relleno solo se ofrecen las líneas libres; la entrada se ordena por la fecha de su ciclo; no se filtran anuladas; si la línea vieja no está en el mapa, el vínculo queda nulo. `Wms.Tests` 4047/4047; integración de Weighbridge, Billing, ForeignTrade, Exits, Warehouse y Administration 927/927; `has-pending-model-changes` limpio |
| BE-2 | Cerrada el 2026-12-16 | BE `73a8a467` | `WeighbridgeOperationCharge` sobre `OperationCharge` en el tiquete, `WeighbridgeEntryReader` (líneas en una segunda consulta), los tres endpoints del ciclo (consolidada: `Payments` vacío y `AmountPaid` según D6), el reporte diario (cada línea una vez) y `ForkliftUseReader`; guías con su prueba (D9). Sin migración ni cambio de forma del contrato. Desvíos: el PDF se verifica en unitarias y, en integración, por la altura de la página (el repo no lee texto de PDF); `GetTraceabilityTruck` sigue con el total de cada factura (fuera de Báscula y Montacargas: para el usuario); una factura de báscula vieja sin línea `BASCULA` daría $ 0 (I la cuenta); la refacturación, solo en la QA. El helper de `DailyBillingReportTests` pasa a sumar las líneas propias (D8), con las mismas aserciones. `Wms.Tests` 4061/4061; integración de 7 namespaces 958/958 |
| I | Cerrada el 2026-12-16 | docs `f0e44b5`; BE sin cambios (`73a8a467`) | `DEC-121`; informe `informe-qa-cobro-propio-operaciones-2026-12-16.md` con 10 evidencias. Migración aplicada y relleno corrido **solo en `wmsdb`** (56 ligadas: 22 ciclos y 34 entradas; 0 sin emparejar; la 2.ª corrida, 56 ya ligadas; 403 para Facturación). El ciclo del hallazgo pasa de $ 54.750 a $ 29.750. Compuertas: `Wms.Tests` 4024 → 4061; `Wms.IntegrationTests` 1334 → 1349/1350, con un intermitente ajeno (placa aleatoria repetida en la semilla de montacargas; 5/5 al repetir). QA-CP-01 a 07 en PASA, sin defectos; QA-CP-05 sobre `QA-CP-05` → `QA-CP-05R` (una consolidada de Otros servicios no se refactura, regla anterior); el $ 0 por acuerdo de QA-CP-06, No verificable en local. Para el usuario: su QA con las placas `QCP*` y decidir si la trazabilidad del camión (`GetTraceabilityTruck`) sigue la misma regla. Sin fusionar en `develop` ni desplegar |
| BE-3 + I-2 | Cerrada el 2026-12-16 | BE `6750617e`; docs `1e7b0ae` | §9: D10 (expediente del camión: total de las líneas del camión y sus servicios como concepto; `QCP202` pasa de $ 57.750 a $ 31.500) y D11 (anular un pesaje: total propio en «Para revisión de Facturación»; el aviso a Facturación conserva el de la factura; `InvoiceCancellationPolicy` sin cambio), con la regla pura `OperationInvoiceShare`. Sin migración ni cambio de forma del contrato. Compuertas: `Wms.Tests` 4061 → 4072; `Wms.IntegrationTests` 1349/1350 → 1352/1352. QA-CP-08 y 09 en PASA (`QCP202`, `QCP301`, `QCP901`, `QCP902`; factura `QA-CP-09` armada por el API). `DEC-121` ampliada. Sin fusionar en `develop` ni desplegar |
| Fusión en `develop` | **Hecha el 2026-12-16** | BE `04e4f0bd` (fusión `--no-ff` de `ac/cobro-propio-operaciones`) | QA del usuario aprobada («QA aprobada, fusiona en develop»). El árbol es el de `6750617e`, que pasó las compuertas completas; sobre `develop`: build sin errores, `Wms.Tests` 4072/4072, `has-pending-model-changes` limpio. Frontend sin cambios. Falta el despliegue a staging (`migrate` → relleno con Admin → uso), con la aprobación del usuario |
| Despliegue | **Hecho el 2026-12-17** | BE `cc93fa69`, FE `0ab286c` (CHANGELOG, etiqueta `v1.0.0-rc.7`) | Con la aprobación del usuario («Despliega a staging la rama develop, con los ultimos ajsutes realizados»), junto con `DEC-121`, `DEC-122` y `DEC-123`. Migración `AddWeighbridgeInvoiceItemLinks` aplicada (52) y relleno `POST administration/legacy-import/weighbridge-invoice-lines` con el Admin, entre `up` y `frontend`: `linked` 2 (`cyclesLinked` 0, `entriesLinked` 2), `unmatched` 0; la segunda corrida, `alreadySet` 2. Respaldo previo `53be4a76`; `smoke` OK; conteos iguales antes y después (pendientes 133, facturas 133, depósitos 106) |

## 9. Ampliación del 2026-12-16: toda la app menos Facturación

**Pedido del usuario (2026-12-16), al responder sobre la trazabilidad:** «Sí, en trazabilidad y en general en toda la app menos en facturación siguen esa regla». No hay decisión nueva de negocio: es la misma regla de D2, extendida a los módulos que no son Facturación.

### 9.1 Barrido (backend en `73a8a467`, frontend en `develop` `2f79f11`)

| Lugar | Hoy | ¿Se ve en la app? | Qué se hace |
| --- | --- | --- | --- |
| Trazabilidad › expediente del camión › «Facturas» (solo Admin, D16 de su plan): `Wms.Application/Traceability/GetTraceabilityTruck.cs:636-695` (`InvoicesAsync`), `F/app/features/traceability/utils/truck-file.ts:470-500` | una fila por factura con `Total` de la factura completa y un solo concepto | Sí | D10 |
| Báscula › anular un pesaje › «Para revisión de Facturación» y «Facturas anuladas»: `VoidWeighingCommandHandler.cs:105-160` → `InvoiceCancellationPolicy.Apply`; `F/app/components/app/CorrectionResultDialog.vue:81-90` | el total de la factura completa | Sí | D11 |
| Comercio Exterior › anular un depósito (`WarehouseStorageCancellationService`) | devuelve los totales de las facturas, pero la pantalla solo muestra cuántas (`DepositStageDetail.vue:204-205`) | No | Sin cambio (D12) |
| Guías › cambiar la forma de pago (`ChangeDispatchGuidePaymentModeCommandHandler.cs:136-141`) | devuelve los totales de las facturas; ninguna pantalla los muestra, y una factura ya facturada (toda consolidada lo está) no deja cambiar la forma de pago | No | Sin cambio (D12) |
| Salidas › reabrir (`ReopenExitCommand.cs:47-77`) | solo avisa a Facturación | No | Sin cambio (D12) |
| Avisos «Revise la factura…» (`InvoiceCancellationPolicy.NotifyToReviewAsync`, `DepositCancellationNotices`) | el total de la factura | Sí, a Facturación | Sin cambio: son de Facturación |
| Reportes de facturación (cobros por servicio, por depósito, anual) | ya suman por línea (`DEC-109`) | — | Sin cambio |
| Reportes › estadísticas (`GetOperationalStatisticsHandler.cs:143-178`) | total facturado del período, sin repartir por servicio | — | Sin cambio: no atribuye a ninguna operación |

### 9.2 Decisiones

- **D10 — Trazabilidad del camión.** «Facturas» sigue con una fila por factura (el conteo y el estado de la sección no cambian), pero:
  - el «Total» es la suma de las líneas de **las operaciones de ese camión** en la factura: la báscula de sus ciclos y entradas (su línea, o D5), su montacargas, sus guías y los períodos de sus depósitos;
  - el «Concepto» nombra los servicios del camión en esa factura, separados por coma si son varios.

  Una factura sin consolidar sale igual que hoy.
- **D11 — Anular un pesaje.** En la respuesta de Báscula (`invoicesToReview[].total`, `cancelledInvoices[].total`), el total es el de las líneas de las operaciones anuladas en esa factura. El aviso a Facturación conserva el total de la factura.
- **D12 — Sin cambio** en lo que no se ve en la app y en lo que es de Facturación (§9.1). Si una pantalla llega a mostrar esos totales, sigue D2.

### 9.3 Fase

| Fase | Repo | Qué |
| --- | --- | --- |
| BE-3 + I-2 | BE, docs | D10 y D11 con sus pruebas (unitarias e integración con una factura consolidada armada por el flujo real); compuertas del backend; QA-CP-08 y 09 en local; `DEC-121` ampliada; informe y estado |

Por el tamaño, las dos partes corren en una sesión. Sin migración ni cambio de forma del contrato; el frontend no cambia.

| Caso | Qué se verifica |
| --- | --- |
| QA-CP-08 | Expediente del camión de una placa con factura consolidada (`QCP101`, `QCP202` o `QCP301`), como Admin: el total de cada factura es el de sus operaciones y el concepto nombra sus servicios. Un camión con facturas propias, igual que hoy |
| QA-CP-09 | Anular un pesaje cuya factura está consolidada y facturada: «Para revisión de Facturación» muestra el total de su línea; el aviso a Facturación, el de la factura |

- BE-3: `fix(trazabilidad): el expediente del camión y la anulación de un pesaje muestran solo el cobro propio (BE-3, cobro propio de las operaciones)`
