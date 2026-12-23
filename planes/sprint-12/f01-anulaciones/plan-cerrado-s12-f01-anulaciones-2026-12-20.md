# Plan cerrado — Sprint 12 · f01 Anulaciones y cobros dobles

> **Fecha:** 20 de diciembre de 2026. **Estado:** Aprobado el 2026-12-20.
> **Origen:** `DEC-126`; plan maestro de implementación (`planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md`, `DEC-127`, M-201 a M-219, S12); RQ-201 a RQ-210; AF-203 a AF-215 (§2.1 de `A/`); respuestas del usuario a la ronda de este plan, el 2026-12-20 (D1 a D8 de §2.1).
> **Base:** BE `develop` `edaeb926` · FE `develop` `55b558e` · docs `main` `b7c5743`. Rama: `s12/f01-anulaciones` en BE y FE.
> **Partes:** BE (5 fases) · FE (3 fases) · I. **Migraciones:** `InvoiceOneStepCancellation` (BE-1), `AddInvoiceAlertsAndDiscard` (BE-2), `AddReceptionVoid` (BE-3). **Lote:** L1 (`v1.0.0-rc.10`).
> **Rutas:** relativas a `code_workspace/`. Prefijos: `B/` = `Backend/wms-api/`; `F/` = `Frontend/wms/app/`; `FT/` = `Frontend/wms/test/`; `D/` = `docs/`; `A/` = `D/levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md`.

---

## 0. Instrucciones para el ejecutor

- **Lecturas mínimas:** `D/README.md`, el `AGENTS.md` de tu repo, `D/procesos/flujo-de-trabajo-agentes.md`; del plan maestro, §1, §5 y §6; de este plan, §0, §2, §3 y la fila de tu fase en §9. El resto, por secciones, cuando tu fase lo cite.
- **Rama y git (§5.2 del plan maestro):** `s12/f01-anulaciones` sale de `develop` en BE y FE. Al empezar una fase: `git fetch` y, si `develop` avanzó, fusiona `develop` en la rama. Commit al cerrar la fase con el mensaje de §13 y push de la rama. Nunca `push --force`, `stash` ni `reset` sobre trabajo ajeno.
- **Migraciones:** solo con `dotnet ef … --project Wms.Infrastructure --startup-project Wms.Api` y solo en la base local (`DEC-004`). Antes de generarla, trae `develop`. Al cerrar, `dotnet ef migrations has-pending-model-changes` limpio y la migración en el mismo commit que el código. Nunca edites a mano `Wms.Infrastructure/Migrations/*`.
- **Citas:** cada `archivo:línea` de este plan se tomó de la base de arriba. Confírmala con grep antes de editar; si el código no coincide, detente y pregunta con todas las dudas en un solo mensaje.
- **`DEC-002`:** si un caso borde choca con una `Dn`, gana la `Dn`; se aplica y se menciona en una línea del cierre.
- **Sin credenciales ni datos de personas reales** (`DEC-007`). Staging solo con el «sí» del usuario (`DEC-006`); este plan no lo toca.
- **Ninguna pantalla alude a la auditoría** (§5.5 del plan maestro): ni textos «queda en la auditoría» ni enlaces.
- **Sin códigos internos visibles** (PI-21): ni «AF-», «DEC-», «RQ-» ni «(Dn)» en textos, avisos o mensajes de error.

---

## 1. Estado actual

### 1.1. La política de anulación

- `InvoiceCancellationPolicy` (`B/Wms.Application/Billing/Common/Services/InvoiceCancellationPolicy.cs`) decide qué factura anula el WMS al anular su origen:
  - `CanAutoCancel` (`:21-24`): solo `Draft`, sin pagado y `!IsConsolidated`.
  - `EnsureCanCancelManually` (`:31-39`, CHG-22): 400 si la factura tiene pagos `Received` o `Verified`.
  - `Apply` (`:57-80`): anula las que puede y devuelve las demás «para revisar». No persiste.
  - `NotifyToReviewAsync` (`:87-119`): aviso `InvoiceToReviewAfterVoid` por factura, «Revise la factura N (estado, total): el WMS no la modificó.».
- **Usos:**
  - `VoidWeighingCommandHandler.cs:108-121` (factura del ciclo y de cada entrada) y `:137-143` (aviso);
  - `ReopenExitCommand.cs:48-65` (la guía vigente) y `:77-83`; calcula `cancelledInvoices` (`:46`, `:60`) pero responde solo `ExitDto` (`:86`);
  - `WarehouseStorageCancellationService.cs:151-170` (períodos abiertos) y `:219-225`;
  - `CancelInvoiceHandler.cs:34` (anulación manual).
- `Invoice.IsConsolidated` (`B/Wms.Domain/Entities/Billing/Invoice.cs:35-38`) es la consolidada vieja del período: hoy nadie la pone en `true` (`StorageBillingService.cs:564-572`); solo la copia `CreateReissueOf` (`Invoice.cs:321`). La pestaña «Consolidadas» usa otra regla: `InvoiceTabs.Consolidated` (`InvoiceTabs.cs:86-99`, líneas de más de un servicio o grupo «Varios»).
- `Invoice.Cancel` (`Invoice.cs:707-726`) lanza 400 con `Paid`. `Invoice.VoidPayment` (`:996-1016`) no deja anular el último pago de una contado con N.º SIIGO (D48 de F08, `:1006-1011`).
- **Consecuencia (H-205, H-220):** una factura de contado pagada nace con un pago `Verified` (`ProcessStoragePaymentHandler.cs:~208-215`; `ExitGuideIssuer.cs:105-141`), así que nunca se anula sola y queda «para revisar». Al registrar de nuevo el camión, la entrada anulada no cuenta como anterior (`DuplicateEntryLookup.cs:21-24`) y la guarda CHG-17 no ve el ciclo anulado (`ProcessStoragePaymentHandler.cs:104-115`): sale otro cobro y quedan dos pagadas.
- **Una contado con N.º SIIGO no se puede anular por ninguna vía:** `CancelInvoice` la bloquea por el pago y `VoidPayment` por D48.

### 1.2. Anulación manual, grupos y uniones

- `PATCH billing/invoices/{id}/cancel` (`B/Wms.Api/Controllers/v1/BillingController.cs:455-464`, `BillingAccess`). Cuerpo `CancelInvoiceRequest(string? Reason)` (`:1046`); validador de 10 a 500 (`CancelInvoiceValidator.cs:11-18`). El handler (`CancelInvoiceHandler.cs:26-62`) rechaza los pagos `Pending`, refresca el estado financiero de `invoice.CustomerId` (`:46-48`, que es el destinatario y no `DepositCustomerId ?? CustomerId` como `ManualInvoicePayment.cs:104-112`) y avisa `InvoiceCancelled` solo si hay períodos (`:56-60`). No describe la auditoría.
- **Unir al facturar** (`PATCH billing/invoices/{id}/issue` con `includeInvoiceIds`; `IssueInvoiceHandler.cs:121-150`): las líneas de los incluidos se clonan en la base (`InvoiceMerge.cs:568-621`, `InvoiceItem.CloneFor`, `InvoiceItem.cs:202-226`), se repuntan los vínculos de cada operación (período `:587-590`, guía `:592-595`, ciclo `:599-602`, entrada `:604-607`, montacargas `:609-612`, ajustes `:615-618`) y los borradores incluidos se borran (`:631-635`). No queda la factura de origen por línea.
- **Grupo de contado** (`InvoiceGroup`; `POST billing/invoice-groups`, `BillingController.cs:385-402`; `Invoice.JoinGroup`, `Invoice.cs:801-821`): cada factura sigue siendo su fila con su pago. «Deshacer grupo» (`DELETE billing/invoice-groups/{id}`, `:432-440`; `DeleteInvoiceGroup.cs:20-40`) saca a todos los miembros con `LeaveGroup` (`Invoice.cs:838-846`) y borra el grupo.
- **Refacturar** (`POST billing/invoices/{id}/reissue`, `InvoiceReissueController.cs:29-38`; `ReissueInvoiceCommandHandler.cs:21-125`): clona todas las líneas de la anulada en un borrador y repunta los vínculos. `DEC-109`: «Una unida ya facturada se corrige anulando y refacturando».

### 1.3. Pendientes de Facturación

- La regla real está en `PendingCoverage.cs`: depósito listable si está Confirmado y activo, o Cerrado (`:40-41`, `:82-84`); período pendiente con factura `Draft` sin N.º o `Cancelled` sin refacturar (`:44-46`, `:87-91`). «Otros servicios»: todo `Draft` fuera de la cola de depósitos (`:122-126`) más `ToNumberQueue` (`PendingQueues.cs:90-97`).
- Rutas: `GET billing/pending-deposits` (`BillingController.cs:903-917`), `GET billing/pending/other-services?category=…` (`:935-944`, `GetOtherServicesPendingQuery.cs:91-170`), `GET billing/pending/counts` (`:924-930`, `GetPendingCountsQuery.cs:37-62`), `GET billing/pending-deposits/{id}/summary` (`:970`).
- Una factura con N.º SIIGO no entra, salvo una de almacenamiento anulada sin refacturar (motivo `Cancelled`, botón «Refacturar», `PendingDepositReasons.cs:52-101`).
- **No hay «Descartar»** ni campo para marcarla (`DEC-053`). `StorageBillingPeriodStatus` solo tiene `Open` y `Closed`.
- **No hay alertas en el detalle:** `InvoiceOperationDto` (`InvoiceTabDtos.cs:150-211`) y `InvoiceDetailDto` (`InvoiceDto.cs:~40-130`) no traen cambios del origen. Los avisos van solo por notificación.
- **Frontend:** `PendingDepositPanel.vue` (encabezado `:106-164`, «Cliente · Facturar a» `:122-127`, datos `:167`) y `OtherServicePanel.vue` (encabezado `:75-129`, cuerpo `:137`); el ítem de la lista de otros servicios en `OtherServicesPendingTab.vue:161-182`. Acciones por `invoiceMenuActions` (`F/features/billing/utils/invoice-action-rules.ts:104-126`); «Anular» visible si no es Pagada ni Anulada y sin pagos efectivos (`:85-97`). `InvoiceActionHost.vue` anula con `ReasonDialog` (`:212-221`, `:126-141`) y anula pagos (`:222-231`). `StorageDraftsDialog.vue:63-67` ofrece «Anular» siempre, sin las reglas.

### 1.4. Página de la factura

- `F/pages/billing/invoices/[id].vue:117-141`: encabezado con banners (`InvoicePageHeader.vue:105-113`, «Anulada el … : motivo»), operaciones, grupo, líneas, retenciones, pagos; a la derecha datos, resumen e «Historial».
- `InvoiceTimeline.vue:10`, `:22-60`: solo cuatro fechas (creada, aprobada, pagada, anulada). El contrato (`F/features/billing/contracts/invoice.ts:346-376`) no trae historial; sí `cancelledAt`, `cancellationReason`, `payments[].voidReason`, `warnings`.

### 1.5. Báscula

- Anular: `POST weighbridge/cycles/{cycleId}/void`, `POST weighbridge/entries/{entryId}/void` y `POST weighbridge/service-records/{id}/void` (`B/Wms.Api/Controllers/v1/WeighbridgeVoidController.cs:36-96`, `ScaleAccess` de clase, `:21`). Respuesta `VoidWeighingResultDto` (`VoidWeighingCommand.cs:25-35`); facturas en `InvoiceCancellationDtos.cs:7`, `:10`. Sin vista previa.
- `WeighbridgeEntryVoider.cs`: bloqueos (`:26-117`), stock fuera (`:119-145`), recorte de ubicaciones LIFO (`:147-149`, `WarehousePlacementService.cs:128-146`), entrada anulada (`:155-157`), depósito anulado si era el último camión (`:162-174`, `CancelAsync(..., checkWeighbridge: false)`).
- `VoidEntryCommandHandler.cs:36-37` delega en `VoidWeighing` si hay ciclo; sin ciclo, **CHG-08** (`:39-45`): 409 si Bodega ya recibió. Con ciclo, nadie mira la recepción.
- Acciones de una fila anulada (`WeighbridgeEntryView.cs:141-149`): todo en falso salvo `CanPrint` (`weighingCount > 0 && hasTicket`). El tiquete (`GET weighbridge/{id}/ticket/pdf`, `WeighbridgeCycleReadController.cs:101-115`; `WeighbridgeTicketPdfService.cs:~31-89`) no rechaza un ciclo anulado.
- **Frontend:** `WeighbridgeEntryDialogs.vue` anula con `ReasonDialog` (`:175-184`), con el texto «Se anulan el pesaje, la mercancía declarada por este camión y su cobro» (`:128`) y el resultado en `CorrectionResultDialog` (`:185-190`, listas `:154-163`; el componente, `F/components/app/CorrectionResultDialog.vue:5-45`, `:81-90`). `WeighbridgeHistoryActions.vue:36-50`: «Ver en pantalla completa» si hay ciclo (`:37`), «Imprimir» con `canPrint` (`:46`); el ⋮ sale si alguna acción es visible (`:50`). La fila anulada va en rojo (`F/pages/operations/weighbridge/history/index.vue:147-155`, `:177-193`) y la expansión muestra el motivo (`WeighbridgeHistoryDetail.vue:97-99`).

### 1.6. Bodega

- `ReceptionLog` (`B/Wms.Domain/Entities/Warehouse/ReceptionLog.cs:11-37`): sin campos de anulación. `Cancel(reason)` (`:124-137`) pone `Cancelled`, `IsActive=false` y pega el motivo en `Comments`; nadie lo llama. `ReceptionStatus.Cancelled` se traduce «Anulada».
- `ReceptionLogProduct` (`ReceptionLogProduct.cs:13-21`) no guarda la ubicación. La ubicación llega en la recepción (`CreateReceptionCommandHandler.cs:136`, `:190-191`, `PlaceUpToPendingAsync`). `WarehouseStorageProductPlacement` es por producto y ubicación (`WarehouseStorageProductPlacement.cs:13-16`).
- Historial `GET warehouse/receptions` (`WarehouseController.cs:88-96`, `WarehouseAccess`): filtro `IsActive && Status in (Completed, Unloaded)` (`GetReceptionsHandler.cs:37-39`), sin mirar la entrada anulada; `ReceptionListItemDto` sin estado (`ReceptionListItemDto.cs:11-32`).
- La cola «por recibir» (`PendingReceptionFilters.cs:20-32`) ignora las recepciones `Cancelled`: anular la recepción devuelve la entrada a la cola si sigue viva.
- `ForkliftUse` (`ForkliftUse.cs:14-41`) no tiene `ReceptionId`: se liga por `ServiceRecordId` y `EntryLogId?`.
- **Frontend:** `F/pages/warehouse/receptions/history.vue:46-67` (columnas), `:124-128` («Sobre vehículo»), `:70` («Ver detalle»), `:146-157` (drawer); contrato `F/features/warehouse/contracts/reception.ts:122-140`, `:161-192` sin estado; `ReceptionDetail.vue:27` (primera sección).
- **Trazabilidad:** `GetTraceabilityTruck.cs:292-301` filtra recepciones activas; `WarehouseClockReader.cs:161-162` omite entradas anuladas; estados `TruckWarehouseStates` (`TraceabilityDtos.cs:105-111`). FE: `F/features/traceability/utils/truck-file.ts:224-256`, contrato `F/features/traceability/contracts/traceability.ts:117`.

### 1.7. Comercio Exterior

- **Anular depósito:** `POST foreign-trade/warehouse-storages/{id}/cancel` (`ForeignTradeController.cs:388-407`, `ForeignTradeAccess`). `WarehouseStorageCancellationService.CancelAsync` (`:51-191`): bloqueos (`:61-86`), salidas en Borrador (`:88-121`), stock (`:123-146`), ubicaciones (`:148-149`), períodos y facturas (`:151-170`), servicio (`:172-174`), depósito (`:176-177`). **No toca** entradas, ciclos, recepciones ni montacargas. Respuesta `CancelWarehouseStorageResponseDto` (`CancelWarehouseStorageCommand.cs:14-21`), sin `ExitsWithRemovedLines`, `RemovedStock` ni `RemovedProductCount` del resultado (`:15-28` del servicio).
- **FE:** `DepositDetailHeader.vue:83` («Anular»); `DepositStageDetail.vue:363-370` (`ReasonDialog`, «El depósito y su stock quedan anulados…») y `:189-204`; el resultado sale solo en toasts.
- **Salidas:** «Anular guía» y «Reabrir salida» llaman `POST exits/{id}/reopen` (`ExitsController.cs:80-88`); «Cancelar salida», `POST exits/{id}/cancel` (`:91-99`; `ExitStateRules.cs:82-90`, solo Borrador y sin pesaje vigente). FE: `useExitActions.ts:59-61`, `:74-90`, textos `REASON_TEXT` (`:139-159`); diálogo en `F/pages/foreign-trade/exits/index.vue:106-114`, `confirmReason` `:227-239`; resultado en toast.

### 1.8. Avisos y reportes

- 32 tipos de aviso (`B/Wms.Domain/Enums/NotificationTypeCode.cs`, el último `ReweighWithoutWeightChange`); el código se guarda como texto (`NotificationTypeConfiguration.cs:17-19`) y la semilla sale del catálogo (`:36-45`; `NotificationTypeRoleConfiguration.cs:22`). Precedente: `20261215211237_AddReweighWithoutWeightChangeNotificationType`.
- `WeighingVoided` (CE, `NotificationTypeCatalog.cs:39-41`), `DepositCancelledStockRemoved` (Bodega, `:54-56`), `DepositCancelledInvoiceCancelled` e `InvoiceToReviewAfterVoid` (Facturación, `:87-92`), `InvoiceCancelled` (`:93-95`), `DepositChangeAffectsInvoice` (`:108-110`). Ninguno para el borrador que el WMS anula solo, ni para la recepción anulada.
- **Reportes con la factura anulada (S12):**
  - «Cobros por servicio» (`GetServiceChargesQuery.cs:79-81`): excluye `Cancelled`.
  - «Facturación anual» (`GetBillingAnnualHandler.cs:24-29`, `:139-146`; `BillingAnnualAggregator.cs:36-40`): excluye `Cancelled` y los miembros anulados de un grupo.
  - **Reporte diario de báscula** (`GET weighbridge/reports/daily-billing`; `GetDailyBillingReportHandler.cs:41-112`, `DailyBillingReportBuilder.cs:51-93`): **no filtra** el estado de la factura; una anulada sigue sumando.
- Última migración: `20261216235956_AddWeighbridgeInvoiceItemLinks` (52 en `B/Wms.Infrastructure/Migrations`).

### 1.9. Cambios que deberán alertar

- Peso corregido: `EntryCorrectionService.cs:430`, `:447`, `:1069-1078`; `ModifyFirstWeightHandler.cs:69`, `:91`; `ModifySecondWeightHandler.cs:90`, `:115`; `UpdateServiceRecordCommandHandler.cs:256`, `:270`, `:329`. Repesaje: `RecordWeighingHandler.cs:496-560`, `ReweighMerchandiseFollowUp.cs:44-85`.
- Cliente o tipo del depósito: `DepositClassificationService.cs:61-141`, `:164`; `DepositCustomerBillingChange.cs:22-72`.
- «Facturar a»: la configuración del cliente en «Clientes y acuerdos» (`BillToResolver`; `BillToLookup.RecipientForDepositAsync`), que se lee al abrir un período, reasignar o refacturar.
- Forma de pago de la guía: `ChangeDispatchGuidePaymentModeCommandHandler.cs:33-143` (sin aviso).

---

## 2. Decisiones

### 2.1. Respuestas del usuario (ronda del 2026-12-20)

| # | Tema | Decisión | Palabras del usuario |
| --- | --- | --- | --- |
| D1 | Unida anulada sin origen anulado (RQ-204 frente a `DEC-109`) | Una factura unida (crédito) se parte en un borrador por operación viva **solo si alguna de sus operaciones se anuló** (tiene una alerta «Origen anulado», D13). Si Facturación la anula por un error suyo, sin origen anulado, sigue `DEC-109`: queda «Anulada» y se usa «Refacturar», que crea un borrador con todas sus líneas | «Refacturar como hoy (Recomendada)», tras pedir «replanteala» |
| D2 | Qué trae a Pendientes una factura con N.º SIIGO | Las alertas «Origen anulado» y «Recepción del montacargas anulada». Las demás (peso, cliente, tipo, «Facturar a», forma de pago de la guía) se crean solo en facturas sin N.º SIIGO y no anuladas; en una numerada siguen los avisos de hoy | «Origen y montacargas (Recomendada)» |
| D3 | Color de las que vuelven | El ítem de la lista de Pendientes de una factura con una alerta que pide revisión va con **fondo ámbar** (`--p-amber-50`; en oscuro, ámbar al 15 %). El rojo queda para las filas anuladas (§3 de `D/contexto/convenciones-tecnicas.md`, «Fila anulada en una tabla»), para no confundirlas | «adicional poner a estas facturan que vuelven a pendientes un color de fondo en el item de la lista para diferenciarlas puede ser rojo o amarillo» |
| D4 | Alerta de «Facturar a» | Al guardar un cambio de «Facturar a» (general o de un importador) en «Clientes y acuerdos», cada factura de período sin N.º SIIGO de los depósitos de ese cliente (o de ese importador) recibe la alerta. El destinatario de la factura no cambia solo. *Precisada el 2026-12-21 por el plan cerrado de f07 (D3 y D31): un borrador no consolidado, también el de un período cerrado sin facturar, pasa al «Facturar a» nuevo y no recibe la alerta. Las emitidas sin N.º SIIGO no cambian y siguen con la alerta* | «Cambio en Clientes (Recomendada)» |
| D5 | Ubicaciones de la recepción | `ReceptionLogProduct` gana `WarehouseLocationId` (nulo), que se llena desde el despliegue. Al anular la recepción se libera de esa ubicación lo que la recepción puso, sin pasar de lo que hay. Una recepción sin el dato (anterior al despliegue) cae en el recorte de hoy (`TrimToStockAsync`) | «Ubicación en la recepción (Recomendada)» |
| D6 | Factura de un grupo de contado con origen anulado | Anularla es **anular el grupo entero**: nota crédito por el N.º SIIGO del grupo. Los miembros cuya operación se anuló quedan anulados con su pago; los demás salen del grupo y vuelven a Pendientes como pagados sin N.º SIIGO, listos para numerarlos o agruparlos de nuevo (RQ-204). El grupo queda registrado como anulado | «El grupo entero (Recomendada)» |
| D7 | Vista previa de los diálogos | Un `GET` de vista previa por acción, que no escribe nada y usa el mismo planificador puro que la anulación (§3) | «GET de vista previa (Recomendada)» |
| D8 | Fases | 5 de BE y 3 de FE (§9) | «5 BE + 3 FE (Recomendada)» |

### 2.2. La política de anulación (contrato para f07 y f08)

| # | Decisión | Fuente |
| --- | --- | --- |
| D9 | **Contrato de `InvoiceCancellationPolicy`.** Reemplaza `CanAutoCancel(status, amountPaid, isConsolidated)` por `Decide(InvoiceCancellationFacts) → InvoiceCancellationDecision` (`AutoCancel` o `ToReview`), pura y probada en `Wms.Tests`. `InvoiceCancellationFacts(Status, HasFiscalNumber, InGroup, OperationCount, IsConsolidatedLegacy)`: `HasFiscalNumber` = `InvoiceNumber` con texto (una «No aplica» o en cero no lo tiene); `OperationCount` = operaciones distintas que la factura cobra (períodos, ciclos o entradas de báscula, guías, usos de montacargas), contadas por sus vínculos (`InvoiceMergeLinks`, `InvoiceMerge.cs` §2). **`AutoCancel`** si no está anulada, no tiene N.º SIIGO, no está en un grupo, cobra una sola operación y no es la consolidada vieja, **en cualquier estado** (Borrador a crédito o contado pagada). Si no, **`ToReview`**. Una factura ya anulada se ignora | AF-203, AF-204, AF-207; `DEC-121` D11 enmendada por `DEC-126` |
| D10 | **«Consolidada»** en esta política es: en un grupo de contado, o con más de una operación (la unida al facturar), o `IsConsolidated` (la vieja). Una línea a mano que agregue f08 **no** cuenta como otra operación: f08 la anula con la factura | AF-207; `DEC-110` D1; §2.1 del plan maestro (f08) |
| D11 | **`Apply(invoices, facts, by, reason)`** anula las `AutoCancel` con `Invoice.CancelWithPayments` (D16) y devuelve las anuladas (con el estado anterior y el pago anulado) y las `ToReview`. Sigue sin persistir. Lo usan Báscula, la guía, el depósito y, después, f07 (cobro de la guía por depósito) y f08 | AF-203; plan maestro §2.1 |
| D12 | **Lo que queda para revisión** recibe la alerta «Origen anulado» (D13), el aviso `InvoiceToReviewAfterVoid` de hoy, con el mismo texto, y entra a Pendientes (D20). `NotifyToReviewAsync` no cambia de firma | AF-204, RQ-202 |
| D13 | **Alerta «Origen anulado».** La crea la misma transacción que anula el origen, en cada factura `ToReview`: qué se anuló («Pesaje 2026T00035», «Guía G-55», «Depósito 2026BA00010», «Entrada del camión ABC123 en 2026BA00010»), quién, cuándo, el motivo y el enlace (D27). Una factura anulada sola no lleva alerta: lleva el aviso de D15 | AF-204, AF-212, RQ-210 |
| D14 | **Cobro nuevo con el dinero ya recibido.** El WMS no traslada el pago: lo anula con la factura. El diálogo del origen lo dice: «La factura de contado {N.º o «sin número»} y su pago de $ X se anulan: cobre el registro nuevo con ese dinero.». Así queda un solo cobro vivo | AF-203, RQ-201 |
| D15 | **Aviso del borrador o la contado anulada sola** (tipo nuevo `InvoiceAutoCancelledAfterVoid`, Facturación, sin correo): «El WMS anuló la factura {N.º o «sin número»} ({estado anterior}, $ total) porque {origen} se anuló. Motivo: {motivo}.» y, con pago, «También anuló su pago de $ X.». Uno por factura, después del commit; un error se registra y no interrumpe | AF-203, AF-212, RQ-201, RQ-210 |

### 2.3. Anular en un paso, grupo, unida y «Descartar»

| # | Decisión | Fuente |
| --- | --- | --- |
| D16 | **`Invoice.CancelWithPayments(by, reason, creditNoteNumber, now)`** reemplaza el bloqueo: anula los pagos `Received` y `Verified` (`InvoicePayment.Void` con «Factura anulada: {motivo}»), rechaza los `Pending`, reconcilia y deja la factura `Cancelled`, también si estaba `Paid` o era una contado con N.º (sin D48). `Invoice.Cancel` sigue para los demás llamadores | AF-206, AF-211; CHG-22 reemplazado |
| D17 | **`PATCH billing/invoices/{id}/cancel` (C12-F01-01).** Anula en un paso cualquier factura no anulada que no esté en un grupo. Pide `creditNoteNumber` si tiene N.º SIIGO (1 a 50 caracteres, recortado); sin N.º no se pide y, si viene, 400. Motivo de 10 a 500. Refresca el estado financiero de `DepositCustomerId ?? CustomerId` (como `ManualInvoicePayment.cs:104-112`) y describe la auditoría: «Anulación de la factura {N.º}: {motivo}. Nota crédito {n}.». Una factura de un grupo responde 400 «Esta factura es del grupo {N.º}: anule el grupo.». Se va `EnsureCanCancelManually` | AF-206, RQ-203 |
| D18 | **Nota crédito:** columna `credit_note_number` (`varchar(50)`, nula) en `invoices` y en `invoice_groups`. La muestran el banner de anulada y el historial de la factura | AF-206, RQ-203 |
| D19 | **Anular un grupo (C12-F01-02, D6).** `POST billing/invoice-groups/{id}/cancel` con motivo y `creditNoteNumber` (obligatorio: el grupo siempre tiene N.º SIIGO). Los miembros cuya operación se anuló (alerta «Origen anulado») se anulan con `CancelWithPayments` y la nota crédito; los demás hacen `LeaveGroup` y vuelven a Pendientes como pagados sin N.º SIIGO, con su pago. El grupo queda con `cancelled_at`, `cancelled_by_id`, `cancellation_reason` y `credit_note_number`, no se borra, y ya no admite «Deshacer grupo» ni «Corregir N.º» (400 «El grupo está anulado.»). Si ningún miembro tiene el origen anulado, todos vuelven a Pendientes (es anular por un error de Facturación, como D1) | AF-206, AF-207, RQ-204; D6 |
| D20 | **Unida con origen anulado (D1, caso 1).** Al anularla (D17), por cada operación **viva** sale un borrador a crédito sin N.º con sus líneas clonadas (`CloneFor`), sus vínculos repuntados como en `InvoiceMerge.cs:587-618` y el destinatario de la unida; nace en Pendientes. Las líneas de la operación anulada no vuelven. Una línea sin vínculo de operación va al borrador del período si lo hay; si no, a un borrador propio de su servicio. El resultado lista los borradores creados. Sin origen anulado, la unida anulada sigue `DEC-109` (Refacturar) | AF-207, RQ-204; D1 |
| D21 | **«Descartar» (C12-F01-04).** `POST billing/invoices/{id}/discard`, motivo de 10 a 500, solo para una factura de almacenamiento `Cancelled` sin refacturar ni descartar (400 si no). Columnas `discarded_at`, `discarded_by_id` y `discard_reason` en `invoices`. `PendingCoverage.IsPendingPeriod`, `PendingPeriod` y `PendingDepositReasons` la excluyen; el período queda sin cobro (no se reabre). Auditoría «Factura {N.º} descartada: {motivo}.». «Refacturar» rechaza una descartada (409) | AF-211, RQ-209; `DEC-053` precisada |
| D22 | **Reporte diario de báscula.** Las líneas de una factura `Cancelled` no suman en subtotal, IVA, total ni «facturado por tipo»; la fila del ciclo se conserva con su estado. Es la verificación de §7.3 de `A/`, que el código de hoy no cumple (§1.8) | §2.1 e de `A/` («deben seguir tratando como anulada»); S12 |

### 2.4. Alertas y Pendientes

| # | Decisión | Fuente |
| --- | --- | --- |
| D23 | **Tabla `invoice_alerts`** (`InvoiceAlert`, `IAuditable`), una fila por alerta, porque una factura puede tener varias y deben quedar en su historial: `Id`, `InvoiceId`, `Kind`, `SourceType`, `SourceId`, `SourceReference`, `Description`, `ChangedById`, `ChangedAt`, `Reason` (nulo), `ResolvedAt`, `ResolvedById`, `Resolution` (`Reviewed`, `Cancelled`, `Issued`), `ResolutionReason`. Índice por `(InvoiceId, ResolvedAt)` | AF-212, AF-213, RQ-210 |
| D24 | **Tipos (`InvoiceAlertKind`):** `OriginVoided` y `ForkliftReceptionVoided` (piden revisión, D2); `WeightChanged` (corregido o repesado), `DepositCustomerChanged`, `DepositTypeChanged`, `BillToChanged` (D4) y `GuidePaymentModeChanged` (informativas, solo en facturas sin N.º y no anuladas). Una regla pura `InvoiceAlertRules` decide si una factura recibe cada tipo y si pide revisión | AF-212, AF-215; D2, D4 |
| D25 | **Motivo de la alerta:** el que dio quien hizo el cambio; si el flujo no pide motivo (cambio de cliente, forma de pago de la guía, repesaje sin motivo), va vacío y la alerta muestra «Sin motivo». No se agregan motivos obligatorios a esos flujos | RQ-210; PI-19 |
| D26 | **Cierre de las alertas:** «Marcar como revisada» (C12-F01-03) cierra todas las abiertas de la factura con `Reviewed` y su motivo (10 a 500). Facturar o asignar el N.º SIIGO cierra las informativas con `Issued`; anular, todas con `Cancelled`. Una alerta cerrada no se borra | AF-213, RQ-202 |
| D27 | **Enlace al origen.** Facturación (Admin y Billing) puede abrir el ciclo de báscula (`F/pages/operations/weighbridge/cycles/[id].vue`, roles Admin, Scale, Billing, ForeignTrade), pero no el depósito de CE, Salidas ni el historial de Bodega. El enlace va al ciclo cuando el origen es un pesaje; en los demás casos, al bloque de la operación en la página de la factura (`/billing/invoices/{id}`, `InvoiceOperationSection`), que muestra el depósito, la guía o el montacargas. No se abren páginas nuevas a Facturación (`DEC-005` no lo pide) | RQ-210; `DEC-005` |
| D28 | **Pendientes con N.º SIIGO.** Una factura no anulada con una alerta abierta que pide revisión entra a Pendientes **en la pestaña de su servicio**: báscula, guía o montacargas en «Otros servicios»; una de almacenamiento lista su depósito en Almacenamiento **aunque el depósito esté anulado o en otro estado no listable**, con el motivo nuevo `OriginVoided` («Origen anulado»). Una unida o un grupo de varios servicios va a la pestaña del servicio del origen anulado. Sale al anularla o al marcarla revisada. Los contadores la cuentan | AF-204, AF-213, RQ-202; `DEC-087`, `DEC-088`, `DEC-102` precisadas |
| D29 | **Lista de Pendientes:** el ítem con una alerta que pide revisión lleva el fondo ámbar de D3 y un `AppAlertIcon` (`warn`) junto a su referencia, con el tooltip «Origen anulado» o «Recepción anulada»; el ítem con alertas informativas, solo el `AppAlertIcon` con el resumen | D3; PI-04, «Aviso junto a un dato» |
| D30 | **Detalle de Pendientes** (`PendingDepositPanel`, `OtherServicePanel`): tras el encabezado, un `Message` `warn` por alerta abierta: «{Qué cambió}» en negrita; debajo «{Quién} · {fecha y hora} · Motivo: {motivo o «Sin motivo»}» y «Ver origen» (D27). Con una alerta que pide revisión, el menú del panel ofrece «Anular» (en un paso) y «Marcar como revisada» | AF-204, AF-212, RQ-202, RQ-210 |
| D31 | **Diálogo «Anular factura»** (`InvoiceActionHost`): el motivo y, si la factura tiene N.º SIIGO, «N.º de la nota crédito» obligatorio. La segunda línea del encabezado dice el efecto: «Se anulan la factura y sus pagos ($ X).» y, en una unida con origen anulado, «Vuelven a Pendientes los cobros de: {operaciones vivas}.». En un miembro de grupo el diálogo es «Anular el grupo {N.º}», con los miembros que se anulan y los que vuelven (D19). «Anular» deja de ocultarse por tener pagos (`invoice-action-rules.ts:85-97`). `StorageDraftsDialog` usa las mismas reglas | AF-206, RQ-203; PI-20 |
| D32 | **«Descartar»** solo en Pendientes › Almacenamiento, en el panel de un depósito cuya factura del período está anulada sin refacturar, junto a «Refacturar». `ReasonDialog` «Descartar la factura {N.º}», con «El período queda sin cobro y sale de Pendientes.» | AF-211, RQ-209 |
| D33 | **Página de la factura (f01, mínimo; f08 la rediseña):** el banner de anulada suma «Nota crédito {n}»; el «Historial» (`InvoiceTimeline`) suma la nota crédito, «Descartada» con su motivo y cada alerta (creada y cerrada, con quién, cuándo y motivo). Los datos salen del contrato (C12-F01-05), no de la auditoría | RQ-203; AF-213; plan maestro §2.1 (f08) |

### 2.5. Bodega: recepción anulada

| # | Decisión | Fuente |
| --- | --- | --- |
| D34 | **`ReceptionLog`** gana `VoidedAt`, `VoidedById` y `VoidReason`; `Void(by, reason, now)` reemplaza `Cancel` (deja `Cancelled`, `IsActive=false` y no toca `Comments`). Se conserva: no se borra | AF-209, RQ-206; M-213 |
| D35 | **Anular una entrada** (con pesaje, sin pesaje o desde el depósito, D40) anula su recepción activa en la misma transacción: `ReceptionLog.Void`, libera de la ubicación de cada producto de la recepción lo que puso (D5) y recorta con `TrimToStockAsync` solo el exceso que quede. Se quita el bloqueo CHG-08 (`VoidEntryCommandHandler.cs:39-45`). La entrada nueva del mismo camión aparece en «por recibir» sin cambio de código (`PendingReceptionFilters.cs:20-32`) | AF-209, AF-214, RQ-206; CHG-08 reemplazado |
| D36 | **Recepción directa** (sin pesaje): su stock, que entró con la recepción (`CreateReceptionWithoutWeighbridgeCommandHandler.cs:~200-208`), sale con la entrada como hoy sale el declarado (`WeighbridgeEntryVoider.cs:119-145`). El agente de BE-3 lo comprueba con una prueba antes de cambiarlo | AF-214, RQ-206 |
| D37 | **Aviso a Bodega** (tipo nuevo `ReceptionVoided`, Bodega, sin correo): «Se anuló la recepción del camión {placa} en el depósito {N.º} ({fecha de la recepción}): {motivo}. Se liberaron sus ubicaciones.» | AF-209, RQ-206 |
| D38 | **Montacargas de esa recepción:** los usos de montacargas del mismo camión (`EntryLogId`) y servicio se conservan; su factura recibe la alerta `ForkliftReceptionVoided` («La recepción del camión {placa} se anuló») y, si tiene N.º SIIGO, entra a Pendientes (D2, D28) | AF-215, RQ-206, RQ-210 |
| D39 | **Historial de Bodega y Trazabilidad.** `GET warehouse/receptions` lista también las anuladas, con `status` y `voided { at, byName, reason }`; la página suma la columna «Estado» («Recibida» o «Anulada», con filtro) y la fila anulada va en rojo, con el motivo en el tooltip del estado; el drawer abre con un `Message` `error` «Anulada el … por …: motivo». Trazabilidad suma el estado `Voided` («Anulada») y deja de omitir la recepción anulada. f03 quita después la etiqueta «Sobre vehículo» (`history.vue:128`) | RQ-206; plan maestro §2.1 |

### 2.6. Depósito, guía, salida y filas anuladas

| # | Decisión | Fuente |
| --- | --- | --- |
| D40 | **Anular un depósito** (`WarehouseStorageCancellationService.CancelAsync`) anula además sus entradas de Báscula no anuladas (`entry.Void`), sus recepciones (D35) y aplica la política (D9 a D15) a la factura de báscula de cada entrada (`WeighbridgeInvoiceId`). Un ciclo se anula, con su factura (`cycle.InvoiceId`), solo si todas sus entradas quedan anuladas: un camión que trajo mercancía a otro depósito vivo conserva su ciclo y su cobro. Los bloqueos de hoy (`:61-86`) no cambian. Los mismos avisos que Báscula (D15, D12, D37) | AF-205, RQ-205; `DEC-121` D12 enmendada |
| D41 | **Respuesta del depósito anulado (C12-F01-14)** = la de Báscula: entradas, recepciones, salidas canceladas y con líneas quitadas, stock retirado, facturas anuladas y para revisión. El frontend la muestra en `CorrectionResultDialog`, no en toasts | RQ-205 |
| D42 | **Vistas previas (D7, C12-F01-09 a 13 y 15).** Un planificador puro por acción (`VoidImpactPlanner`, en `Wms.Application/Common/Voiding/`) que la anulación y la vista previa comparten: arma la lista de efectos y los bloqueos (los mensajes 409 que impedirían anular). La vista previa responde 200 con los bloqueos en `blockers[]`; el diálogo los muestra y deshabilita «Anular». Mismas políticas que la acción | AF-204, AF-205, AF-209; RQ-202, RQ-205, RQ-206; D7 |
| D43 | **«Anular guía» y «Reabrir salida»** siguen con `POST exits/{id}/reopen`. Su respuesta pasa a `{ exit, cancelledInvoices, invoicesToReview }` (C12-F01-16), y el frontend muestra el resultado en `CorrectionResultDialog` | AF-208, RQ-208 |
| D44 | **Textos de Salidas (RQ-208).** «Anular guía»: «La salida {n} vuelve a Borrador para corregirla y emitir otra guía. El stock regresa al depósito.» y la línea del cobro de la vista previa («El cobro de la guía {G} se anula.», «…se anula con su pago de $ X: cobre la guía nueva con ese dinero.» o «La factura {N.º} queda para revisión de Facturación.»). «Cancelar salida»: «La salida {n} no se hará: se libera lo reservado. Es el estado final y no se puede deshacer.». En una salida Confirmada, «Cancelar salida» se ve deshabilitada con el tooltip «Primero anule la guía.» | AF-208, RQ-208 |
| D45 | **Filas anuladas sin ⋮ (RQ-207).** `WeighbridgeEntryView.Actions` pone `CanPrint=false` en una fila anulada; el tiquete de un ciclo anulado responde 409 «El pesaje está anulado: su tiquete no se imprime.». En los tres historiales, una fila anulada no muestra el ⋮ (tampoco «Ver en pantalla completa»); la expansión sigue con el motivo en rojo (`WeighbridgeHistoryDetail.vue:97-99`) | AF-210, RQ-207; `DEC-119` D19 enmendada |
| D46 | **Diálogo de Báscula (RQ-202, RQ-206).** Se va el texto de `WeighbridgeEntryDialogs.vue:128`. El diálogo abre con la vista previa: entradas y depósitos que se anulan, la recepción («Bodega recibió este camión el {fecha} en {depósito}: la recepción se anula y se liberan sus ubicaciones.»), «Facturas que se anulan» (con su pago, D14) y «Quedan para revisión de Facturación», con N.º, estado y total. Igual en el de CE (depósito) | AF-204, AF-209; RQ-202, RQ-206 |
| D47 | **Resultado común.** `CorrectionResultDialog` suma la lista «Recepciones anuladas» y, en «Facturas anuladas», el pago anulado. Lo usan Báscula, el depósito y Salidas | RQ-201, RQ-205 |

### 2.7. Datos, pendientes y lo que no cambia

| # | Decisión | Fuente |
| --- | --- | --- |
| D48 | Sin relleno ni conteo de datos de staging: las reglas rigen desde el despliegue. Las recepciones anteriores no tienen ubicación (D5) ni campos de anulación; las facturas pagadas con origen ya anulado se quedan como están | M-207, S9 |
| D49 | Pendiente 1 de §5 de `A/`: cerrado (M-213, la DIAN acepta la recepción anulada conservada). RQ-206 queda como está | M-213 |
| D50 | **No cambian:** «Refacturar» de una factura de un solo período, la respuesta de 2026-11-30 (las anuladas de otros servicios no entran a Pendientes: solo entran las que piden revisión y no están anuladas), `DEC-083`, `DEC-124` D7 (motivo de 10 a 500), P-F06 D15, «Deshacer grupo» de un grupo no anulado, los permisos (ningún rol gana ni pierde, `DEC-005`) | §4.4 de `A/` |

### 2.8. Precisiones del contrato durante la ejecución

| # | Decisión | Fuente |
| --- | --- | --- |
| D51 | **Miembros de un grupo con el origen anulado.** Cada `invoiceGroup.charges[]` de C12-F01-05 suma `originVoided` (bool): `true` si ese miembro tiene abierta la alerta «Origen anulado». Lo llena BE-2; hasta entonces sale `false`. El diálogo «Anular el grupo» (D31) lista a un lado los miembros con `originVoided` («Se anulan con su pago») y al otro los demás («Vuelven a Pendientes como pagados sin N.º SIIGO») | D19, D31; pregunta de FE-1 del 2026-12-20, resuelta por la sesión que orquesta |
| D52 | **Depósito en Pendientes por una factura ya emitida.** `invoiceToIssue` apunta a la factura que pide revisión y su `action` suma el valor `Review` (C12-F01-07). Con `Review`, el panel no muestra botón principal («Facturar» o «Refacturar» no aplican): «Anular» y «Marcar como revisada» van en el ⋮ (D30) | D28, D30; ídem |
| D53 | **Operaciones vivas de una unida.** Cada `operations[]` de C12-F01-05 suma `originVoided` (bool): `true` si la operación es el origen de una alerta «Origen anulado» abierta de la factura (para una entrada de depósito, la operación de báscula de esa entrada). Lo llena BE-2. El frontend nombra en el diálogo (D31) las operaciones con `originVoided = false`; no compara textos de `alert.source.reference` | D20, D31; ídem |
| D54 | **Grupo anulado en la página de la factura.** `InvoiceGroupBlock` oculta «Deshacer grupo» y «Corregir N.º SIIGO» si `invoiceGroup.cancelledAt` tiene valor (D19). En FE-1 las mutaciones de C12-F01-01 a 04 se declaran con su firma (la nota crédito incluida) sin tocar `*.http.ts` ni `*.source.ts`; las conecta la I (M-202) | D19; M-202; ídem |
| D55 | **Aviso de la factura que el WMS anula al anular un depósito.** Sigue saliendo con el tipo `DepositCancelledInvoiceCancelled` (Facturación, sin correo), pero con el texto de D15, igual al de Báscula. No se retira el tipo ni se migran avisos existentes: así no hace falta migración en BE-4 y no se tocan datos ni las preferencias de aviso de los usuarios (M-207). «Los mismos avisos que Báscula» de D40 se entiende como el mismo contenido y destinatario | D15, D40; pregunta de BE-4 del 2026-12-20, resuelta por la sesión que orquesta |

---

## 3. Contrato

Ampliaciones de §5.1 del plan maestro: `ProblemDetails` en español; motivos de 10 a 500 caracteres. Las respuestas van envueltas en `ApiResponse<T>` como hoy.

### 3.1. Índice

| ID | Endpoint | Tipo | Fase |
| --- | --- | --- | --- |
| C12-F01-01 | `PATCH billing/invoices/{id}/cancel` | modificado | BE-1 |
| C12-F01-02 | `POST billing/invoice-groups/{id}/cancel` | nuevo | BE-1 |
| C12-F01-03 | `POST billing/invoices/{id}/alerts/review` | nuevo | BE-2 |
| C12-F01-04 | `POST billing/invoices/{id}/discard` | nuevo | BE-2 |
| C12-F01-05 | `GET billing/invoices/{id}` | modificado | BE-1 (nota crédito, grupo) y BE-2 (alertas, descarte) |
| C12-F01-06 | `GET billing/pending/other-services` | modificado | BE-2 |
| C12-F01-07 | `GET billing/pending-deposits`, `GET billing/pending-deposits/{id}/summary` | modificado | BE-2 |
| C12-F01-08 | `GET billing/pending/counts` | modificado | BE-2 |
| C12-F01-09 | `GET weighbridge/cycles/{cycleId}/void-preview` | nuevo | BE-4 |
| C12-F01-10 | `GET weighbridge/entries/{entryId}/void-preview` | nuevo | BE-4 |
| C12-F01-11 | `GET weighbridge/service-records/{id}/void-preview?entryLogId=` | nuevo | BE-4 |
| C12-F01-12 | `POST weighbridge/{cycles\|entries\|service-records}/{id}/void` | modificado | BE-1 (facturas) y BE-3 (recepciones) |
| C12-F01-13 | `GET foreign-trade/warehouse-storages/{id}/cancel-preview` | nuevo | BE-4 |
| C12-F01-14 | `POST foreign-trade/warehouse-storages/{id}/cancel` | modificado | BE-4 |
| C12-F01-15 | `GET exits/{id}/reopen-preview` | nuevo | BE-4 |
| C12-F01-16 | `POST exits/{id}/reopen` | modificado | BE-1 |
| C12-F01-17 | `GET warehouse/receptions`, `GET warehouse/receptions/{id}` | modificado | BE-3 |
| C12-F01-18 | `GET traceability/trucks/{entryLogId}` | modificado | BE-3 |
| C12-F01-19 | `GET weighbridge/{id}/ticket/pdf` y los historiales de Báscula | modificado | BE-5 |
| C12-F01-20 | `GET weighbridge/reports/daily-billing` | modificado | BE-1 |

### 3.2. Fichas

**C12-F01-01 · PATCH billing/invoices/{id}/cancel (modificado)** — `BillingAccess` (Admin, Billing).
- Qué cambia: anula en un paso con sus pagos (D16, D17); nota crédito; unida con origen anulado partida (D20).
- Petición:
  ```jsonc
  { "reason": "Valor mal digitado en SIIGO", "creditNoteNumber": "NC-1234" } // creditNoteNumber: obligatorio con N.º SIIGO; prohibido sin él
  ```
- Respuesta 200: `InvoiceDetailDto` (C12-F01-05) más:
  ```jsonc
  { "...InvoiceDetailDto": "…", "returnedDrafts": [ { "invoiceId": "…", "service": "Guía de salida", "reference": "Guía G-55", "total": 120000 } ] } // vacío salvo D20
  ```
- Errores: 404 «Factura con ID … no encontrada.»; 400 «La factura ya está anulada.»; 400 «Digite el N.º de la nota crédito de SIIGO.»; 400 «Una factura sin N.º SIIGO no lleva nota crédito.»; 400 «El N.º de la nota crédito no puede superar los 50 caracteres.»; 400 «Esta factura es del grupo {N.º}: anule el grupo.»; 400 motivo («El motivo debe tener entre 10 y 500 caracteres.»).

**C12-F01-02 · POST billing/invoice-groups/{id}/cancel (nuevo)** — `BillingAccess`.
- Petición: `{ "reason": "…", "creditNoteNumber": "NC-1300" }` (los dos obligatorios).
- Respuesta 200:
  ```jsonc
  {
    "invoiceGroupId": "…", "invoiceNumber": "FE-200", "creditNoteNumber": "NC-1300",
    "cancelledInvoices": [ { "invoiceId": "…", "reference": "Tiquete 2026T00035", "total": 54750, "paymentVoided": 54750 } ],
    "returnedToPending": [ { "invoiceId": "…", "reference": "Tiquete 2026T00036", "total": 54750 } ]
  }
  ```
- Errores: 404 «El grupo no existe.»; 400 «El grupo está anulado.»; 400 «Digite el N.º de la nota crédito de SIIGO.»; 400 motivo.

**C12-F01-03 · POST billing/invoices/{id}/alerts/review (nuevo)** — `BillingAccess`.
- Petición: `{ "reason": "El cobro de la guía sigue vigente: el camión sí salió" }`.
- Respuesta 200: `InvoiceDetailDto`.
- Errores: 404; 400 «La factura no tiene alertas abiertas.»; 400 «La factura está anulada.»; 400 motivo.

**C12-F01-04 · POST billing/invoices/{id}/discard (nuevo)** — `BillingAccess`.
- Petición: `{ "reason": "El cliente no paga el período: depósito de prueba" }`.
- Respuesta 200: `InvoiceDetailDto`.
- Errores: 404; 400 «Solo se descarta una factura de almacenamiento anulada.»; 409 «La factura ya se refacturó.»; 409 «La factura ya está descartada.»; 400 motivo. «Refacturar» de una descartada: 409 «La factura está descartada.».

**C12-F01-05 · GET billing/invoices/{id} (modificado)** — sin cambio de política. Suma:
```jsonc
{
  "creditNoteNumber": "NC-1234",                // nulo si no hay
  "discarded": { "at": "2026-12-21T10:00:00-05:00", "byName": "…", "reason": "…" }, // nulo
  "alerts": [ {
    "id": "…", "kind": "OriginVoided",          // OriginVoided | ForkliftReceptionVoided | WeightChanged | DepositCustomerChanged | DepositTypeChanged | BillToChanged | GuidePaymentModeChanged
    "needsReview": true,
    "title": "Pesaje 2026T00035 anulado",
    "description": "El pesaje del camión ABC123 se anuló en Báscula.",
    "changedByName": "…", "changedAt": "…", "reason": "Camión registrado dos veces", // reason nulo = «Sin motivo»
    "source": { "type": "WeighbridgeCycle", "id": "…", "reference": "2026T00035" }, // type: WeighbridgeCycle | WarehouseStorage | WarehouseStorageEntry | DispatchGuide | ReceptionLog | Customer
    "resolution": null                           // { "kind": "Reviewed"|"Issued"|"Cancelled", "at", "byName", "reason" }
  } ],
  "invoiceGroup": { "…": "…", "cancelledAt": null, "creditNoteNumber": null,
                    "charges": [ { "…": "…", "originVoided": false } ] },   // D51
  "operations": [ { "kind": "Weighbridge", "…": "…", "originVoided": true } ] // D53
}
```

**C12-F01-06 · GET billing/pending/other-services (modificado)** — cada fila suma `needsReview` (bool), `alertCount` (int) y `alertSummary` (texto de la primera alerta abierta, nulo sin alertas). Entran las facturas con N.º SIIGO de D28. El orden, los filtros y la paginación no cambian.

**C12-F01-07 · GET billing/pending-deposits y …/{id}/summary (modificado)** — un depósito con una factura que pide revisión sale aunque no sea listable, con el motivo `OriginVoided`; la fila y el resumen suman `needsReview` y `alertCount`. `invoiceToIssue.action` admite `Issue`, `Reissue` y `Review` (D52): `Review` cuando la factura que trae el depósito ya está emitida y pide revisión. Una factura descartada no cuenta como pendiente.

**C12-F01-08 · GET billing/pending/counts (modificado)** — los contadores de cada pestaña cuentan las facturas de D28; `storageDeposits` cuenta el depósito de D28 una vez.

**C12-F01-09 · GET weighbridge/cycles/{cycleId}/void-preview (nuevo)** — `ScaleAccess`. Respuesta `VoidImpactDto`:
```jsonc
{
  "blockers": [ "El tiquete 2026T00035 está en la salida S-12: reábrala y cancélela primero." ],
  "entries": [ { "warehouseStorageNumber": "2026BA00010", "vehiclePlate": "ABC123", "ticketNumber": "2026T00035" } ],
  "depositsToCancel": [ "2026BA00010" ],
  "receptions": [ { "receptionId": "…", "receivedAt": "…", "warehouseStorageNumber": "2026BA00010", "vehiclePlate": "ABC123" } ],
  "exitsToCancel": [ { "exitId": "…", "number": "S-12" } ],
  "exitsLosingLines": [ { "exitId": "…", "number": "S-13" } ],
  "stock": [ { "product": "345 · Arroz", "quantity": 120, "unit": "Bultos" } ],
  "invoicesToCancel": [ { "invoiceId": "…", "invoiceNumber": null, "status": "Paid", "total": 54750, "paymentToVoid": 54750 } ],
  "invoicesToReview": [ { "invoiceId": "…", "invoiceNumber": "FE-100", "status": "Approved", "total": 900000 } ],
  "forkliftChargesWithAlert": [ { "invoiceId": "…", "invoiceNumber": "FE-101", "total": 35000 } ]
}
```
Errores: 404 «El pesaje no existe.»; 409 «El pesaje ya está anulado.».

**C12-F01-10 · GET weighbridge/entries/{entryId}/void-preview** y **C12-F01-11 · GET weighbridge/service-records/{id}/void-preview?entryLogId=** — `ScaleAccess`; mismo `VoidImpactDto`; mismos 404 y 409 que su anulación.

**C12-F01-12 · POST …/void (modificado)** — `VoidWeighingResultDto` suma `voidedReceptions` (`[{ receptionId, warehouseStorageNumber, vehiclePlate, receivedAt }]`) y, en cada `cancelledInvoices`, `previousStatus` y `paymentVoided`. Ya no responde 409 por la recepción (CHG-08).

**C12-F01-13 · GET foreign-trade/warehouse-storages/{id}/cancel-preview (nuevo)** — `ForeignTradeAccess`; `VoidImpactDto`. 404 «El depósito no existe.»; los bloqueos de `:61-86` van en `blockers`.

**C12-F01-14 · POST foreign-trade/warehouse-storages/{id}/cancel (modificado)** — la respuesta pasa a `VoidImpactResultDto`: los campos de `VoidImpactDto` sin `blockers`, con `cancelledInvoices` en lugar de `invoicesToCancel`, más `warehouseStorageId`, `status`, `closedPeriods` y `removedOrderItems`. Errores sin cambio.

**C12-F01-15 · GET exits/{id}/reopen-preview (nuevo)** — `ForeignTradeAccess`; `{ "guideNumber": "G-55", "stock": [...], "invoicesToCancel": [...], "invoicesToReview": [...], "blockers": [...] }`.

**C12-F01-16 · POST exits/{id}/reopen (modificado)** — respuesta `{ "exit": ExitDto, "cancelledInvoices": [...], "invoicesToReview": [...] }`.

**C12-F01-17 · GET warehouse/receptions y …/{id} (modificado)** — `WarehouseAccess`. Lista también las `Cancelled`. Cada fila y el detalle suman `status` (`Received` | `Voided`) y `voided` (`{ at, byName, reason }`, nulo). Filtro nuevo `status`.

**C12-F01-18 · GET traceability/trucks/{entryLogId} (modificado)** — `TruckWarehouseDto.State` admite `Voided`, con la fecha y el motivo de la anulación de la recepción.

**C12-F01-19 · GET weighbridge/{id}/ticket/pdf (modificado)** — 409 «El pesaje está anulado: su tiquete no se imprime.». Los historiales (`GetHistoryEntries`, `GetHistoryExits`, `GetHistoryWeighingOnly`) y el detalle dan `canPrint: false` en una fila anulada.

**C12-F01-20 · GET weighbridge/reports/daily-billing (modificado)** — `ScaleAccess`; D22. El PDF del reporte sigue las mismas cifras.

### 3.3. Esquemas Zod y tipos (frontend)

| Archivo | Qué |
| --- | --- |
| `F/shared/contracts/void-impact.ts` (nuevo) | `voidImpactSchema`, `voidImpactResultSchema` y sus tipos (C12-F01-09 a 15) |
| `F/features/weighbridge/contracts/void.ts` | `voidResultSchema` + `voidedReceptions`, `previousStatus`, `paymentVoided` (C12-F01-12) |
| `F/features/billing/contracts/invoice.ts` | `invoiceAlertSchema`, `creditNoteNumber`, `discarded`, `alerts`, grupo anulado (C12-F01-05); `invoiceCancelSchema` (`:381`) + `creditNoteNumber`; `returnedDrafts` |
| `F/features/billing/contracts/invoice-group.ts` | `invoiceGroupCancelSchema` y su resultado (C12-F01-02) |
| `F/features/billing/contracts/pending.ts`, `pending-deposit.ts` | `needsReview`, `alertCount`, `alertSummary`, motivo `OriginVoided` (C12-F01-06 a 08) |
| `F/features/warehouse/contracts/reception.ts` | `status`, `voided` (C12-F01-17) |
| `F/features/traceability/contracts/traceability.ts:117` | `Voided` (C12-F01-18) |
| `F/features/exits/contracts/exit.ts` | `exitReopenResultSchema` (C12-F01-16) |

---

## 4. Archivos que se tocan

### 4.1. Backend

| Fase | Archivo | Qué |
| --- | --- | --- |
| BE-1 | `Wms.Application/Billing/Common/Services/InvoiceCancellationPolicy.cs` | D9 a D15: `Decide`, `InvoiceCancellationFacts` (con su carga por lote), `Apply` con `CancelWithPayments`, alerta «Origen anulado» (la entidad nace en BE-2: en BE-1 `Apply` devuelve las `ToReview` y el llamador crea la alerta en BE-2), aviso de D15; se va `EnsureCanCancelManually` |
| BE-1 | `Wms.Domain/Entities/Billing/Invoice.cs` | `CancelWithPayments`, `CreditNoteNumber` (D16, D18) |
| BE-1 | `Wms.Domain/Entities/Billing/InvoiceGroup.cs` | campos de anulación y `Cancel` (D19) |
| BE-1 | `Wms.Application/Billing/Commands/CancelInvoice/*` | D17, D20; validador con la nota crédito |
| BE-1 | `Wms.Application/Billing/Commands/InvoiceGroups/CancelInvoiceGroup.cs` (nuevo); `DeleteInvoiceGroup.cs`, `CorrectInvoiceGroupNumber` | D19 |
| BE-1 | `Wms.Application/Billing/Common/Services/InvoiceSplitter.cs` (nuevo) | D20, con `CloneFor` y los repuntes de `InvoiceMerge.cs:587-618` |
| BE-1 | `Wms.Api/Controllers/v1/BillingController.cs:455-464`, `:1046` | C12-F01-01, C12-F01-02 |
| BE-1 | `VoidWeighingCommandHandler.cs`, `ReopenExitCommand.cs`, `WarehouseStorageCancellationService.cs` | la política nueva; `ReopenExit` devuelve C12-F01-16 |
| BE-1 | `Wms.Application/Weighbridge/Queries/GetDailyBillingReport/*`, `DailyBillingReportBuilder.cs:51-93` | D22 |
| BE-1 | `Wms.Domain/Enums/NotificationTypeCode.cs`, `Wms.Domain/Notifications/NotificationTypeCatalog.cs` | `InvoiceAutoCancelledAfterVoid` |
| BE-2 | `Wms.Domain/Entities/Billing/InvoiceAlert.cs` (nuevo), `Wms.Domain/Enums/InvoiceAlertKind.cs` (nuevo); configuración EF | D23, D24 |
| BE-2 | `Wms.Application/Billing/Common/Services/InvoiceAlertRules.cs` (nuevo), `InvoiceAlertWriter.cs` (nuevo) | D24 a D26 |
| BE-2 | Ganchos: `EntryCorrectionService.cs`, `ModifyFirstWeightHandler.cs`, `ModifySecondWeightHandler.cs`, `UpdateServiceRecordCommandHandler.cs`, `RecordWeighingHandler.cs:496-560`, `DepositClassificationService.cs:164`, el guardado de «Facturar a» de «Clientes y acuerdos», `ChangeDispatchGuidePaymentModeCommandHandler.cs`, y los tres llamadores de `Apply` (alerta «Origen anulado») | D4, D13, D24 |
| BE-2 | `PendingCoverage.cs`, `PendingDepositReasons.cs`, `GetOtherServicesPendingQuery.cs`, `GetPendingDepositsHandler.cs`, `GetDepositSummaryHandler`, `GetPendingCountsQuery.cs` | D21, D28 |
| BE-2 | `Wms.Application/Billing/Commands/ReviewInvoiceAlerts/*` (nuevo), `DiscardInvoice/*` (nuevo); `ReissueInvoiceCommandHandler.cs` (rechaza descartada); `IssueInvoiceHandler.cs` y `AssignInvoiceNumberHandler.cs` (cierran las informativas) | D21, D26 |
| BE-2 | `GetInvoiceByIdHandler.cs`, `InvoiceDto.cs` | C12-F01-05 |
| BE-3 | `Wms.Domain/Entities/Warehouse/ReceptionLog.cs:124-137`, `ReceptionLogProduct.cs` | D34, D5 |
| BE-3 | `CreateReceptionCommandHandler.cs:136`, `:190-191` | guarda la ubicación (D5) |
| BE-3 | `WeighbridgeEntryVoider.cs`, `VoidEntryCommandHandler.cs:39-45`, `WarehousePlacementService.cs` (`ReleaseReceptionAsync`, nuevo) | D35, D36 |
| BE-3 | `GetReceptionsHandler.cs:37-39`, `GetReceptionByIdHandler`, `ReceptionListItemDto.cs`; `GetTraceabilityTruck.cs:292-301`, `WarehouseClockReader.cs:161-162`, `TraceabilityDtos.cs:105-111` | D39 |
| BE-3 | Aviso `ReceptionVoided`; alerta `ForkliftReceptionVoided` | D37, D38 |
| BE-4 | `Wms.Application/Common/Voiding/VoidImpactPlanner.cs` (nuevo), `VoidImpactDto.cs` (nuevo) | D42 |
| BE-4 | `WarehouseStorageCancellationService.cs`, `CancelWarehouseStorageCommand.cs:14-21`, `CancelWarehouseStorageHandler.cs` | D40, D41 |
| BE-4 | `WeighbridgeVoidController.cs`, `ForeignTradeController.cs:388-407`, `ExitsController.cs:80-88` | C12-F01-09 a 11, 13, 15 |
| BE-5 | `WeighbridgeEntryView.cs:141-149`, `WeighbridgeTicketPdfService.cs`, `WeighbridgeCycleReadController.cs:101-115` | D45 |
| BE-5 | Textos que arma el backend en los avisos y resultados (revisión final de PI-21 y §5.5) | — |

### 4.2. Frontend

| Fase | Archivo | Qué |
| --- | --- | --- |
| FE-1 | `F/features/billing/components/PendingDepositPanel.vue:164-167`, `OtherServicePanel.vue:129-137` | banner de alertas (D30), «Marcar como revisada», «Descartar» (D32) |
| FE-1 | `F/features/billing/components/InvoiceAlertBanner.vue` (nuevo) | D30 |
| FE-1 | `F/features/billing/components/OtherServicesPendingTab.vue:161-182`, `PendingDepositsTab.vue` (ítems) | D29, fondo ámbar (D3) |
| FE-1 | `F/features/billing/components/InvoiceActionHost.vue:126-141`, `:212-221` | D31: nota crédito, grupo, unida |
| FE-1 | `F/features/billing/utils/invoice-action-rules.ts:85-126`; `StorageDraftsDialog.vue:63-67` | D31 |
| FE-1 | `F/features/billing/components/InvoiceTimeline.vue`, `InvoicePageHeader.vue:105-113` | D33 |
| FE-1 | `F/features/billing/components/InvoiceGroupBlock.vue` | D54 |
| FE-1 | Contratos de facturación de §3.3 (con D51 a D53) | — |
| FE-2 | `F/features/weighbridge/components/WeighbridgeEntryDialogs.vue:117-190` | D46 (vista previa en el diálogo) |
| FE-2 | `F/components/app/VoidImpactList.vue` (nuevo) | la lista de efectos de la vista previa, compartida |
| FE-2 | `F/components/app/CorrectionResultDialog.vue` | D47 |
| FE-2 | `F/features/weighbridge/components/WeighbridgeHistoryActions.vue:36-50` | D45 |
| FE-2 | `F/features/foreign-trade/components/DepositStageDetail.vue:189-204`, `:363-370` | D41, D46 |
| FE-2 | `F/features/exits/composables/useExitActions.ts:74-90`, `:139-159`; `F/pages/foreign-trade/exits/index.vue:106-114`, `:227-239` | D43, D44 |
| FE-2 | Contratos de §3.3 (void-impact, void, exit) | — |
| FE-3 | `F/pages/warehouse/receptions/history.vue:46-157`; `F/features/warehouse/components/ReceptionDetail.vue:27` | D39 |
| FE-3 | `F/features/traceability/utils/truck-file.ts:224-256` | D39 |
| FE-3 | Contratos de recepción y trazabilidad | — |
| I | `*.http.ts`, `*.source.ts` y composables de las consultas; invalidación de `['billing']`, `['weighbridge']`, `['warehouse']`, `['foreign-trade']`, `['exits']` | conecta lo maquetado |

### 4.3. Docs

| Fase | Archivo | Qué |
| --- | --- | --- |
| Cada fase | este plan, §14 | registro de ejecución |
| I | `D/planes/sprint-12/f01-anulaciones/informe-qa-s12-f01-anulaciones-AAAA-MM-DD.md`, `evidencias/` | informe y capturas |
| — | `D/contexto/estado.md`, `D/contexto/decisiones.md`, `D/planes/sprint-12/README.md` | no los toca ningún agente de f01: los actualiza la sesión que orquesta |

---

## 5. Esquema y migraciones

| Fase | Migración | Contenido esperado |
| --- | --- | --- |
| BE-1 | `InvoiceOneStepCancellation` | `invoices.credit_note_number varchar(50) null`; `invoice_groups.cancelled_at timestamptz null`, `cancelled_by_id uuid null` (FK a usuarios, `Restrict`), `cancellation_reason varchar(500) null`, `credit_note_number varchar(50) null`; fila `InvoiceAutoCancelledAfterVoid` en `notification_types` y su rol Billing en `notification_type_roles` (semilla del catálogo) |
| BE-2 | `AddInvoiceAlertsAndDiscard` | tabla `invoice_alerts` (D23: `kind varchar(40)`, `source_type varchar(40)`, `source_reference varchar(100)`, `description varchar(500)`, `reason varchar(500) null`, `resolution varchar(20) null`, `resolution_reason varchar(500) null`; FK `invoice_id` en cascada; FK de usuarios `Restrict`; índice `(invoice_id, resolved_at)`); `invoices.discarded_at timestamptz null`, `discarded_by_id uuid null`, `discard_reason varchar(500) null` |
| BE-3 | `AddReceptionVoid` | `reception_logs.voided_at timestamptz null`, `voided_by_id uuid null`, `void_reason varchar(500) null`; `reception_log_products.warehouse_location_id uuid null` (FK `Restrict` a `warehouse_locations`); fila `ReceptionVoided` en `notification_types` con el rol Warehouse |

- Los enums se guardan como texto, como `NotificationTypeCode`.
- Actualiza el comentario de `NotificationTypeConfiguration.cs:9` («30 filas») a la cifra real.
- **Importador del legacy** (§7 del plan maestro): ninguna de estas columnas viene del legacy; no cambia.

---

## 6. Pruebas

| Fase | Proyecto | Prueba | Escenario |
| --- | --- | --- | --- |
| BE-1 | `Wms.Tests` | `Billing/InvoiceCancellationPolicyTests.cs` (reescrita) | Borrador a crédito, contado pagada sin N.º, «No aplica», con N.º, en grupo, dos operaciones, consolidada vieja, ya anulada |
| BE-1 | `Wms.Tests` | `Billing/InvoiceCancelWithPaymentsTests.cs` (nueva) | Pagos efectivos anulados, pendientes rechazados, `Paid` y contado con N.º se anulan, saldo y estado |
| BE-1 | `Wms.Tests` | `Billing/InvoiceSplitterTests.cs` (nueva) | Un borrador por operación viva; la anulada no vuelve; línea sin vínculo |
| BE-1 | `Wms.IntegrationTests` | `Billing/CancelInvoiceOneStepTests.cs` (nueva) | Con N.º pide nota crédito; sin N.º la rechaza; contado pagada con N.º se anula; miembro de grupo → 400; unida con origen anulado vuelve partida; sin origen anulado queda para Refacturar; estado financiero del cliente del depósito |
| BE-1 | `Wms.IntegrationTests` | `Billing/CancelInvoiceGroupTests.cs` (nueva) | D19: anulados y devueltos; «Deshacer» y «Corregir N.º» de un grupo anulado → 400 |
| BE-1 | `Wms.IntegrationTests` | `Weighbridge/VoidByEntryTests.cs`, `Exits/GoodsExitFlowTests.cs` (ampliadas) | Pesaje de contado: factura y pago anulados, aviso `InvoiceAutoCancelledAfterVoid`; registrar de nuevo deja un solo cobro vivo; guía de contado al reabrir; respuesta de reabrir |
| BE-1 | `Wms.IntegrationTests` | `Weighbridge/DailyBillingReportTests.cs` (nueva o ampliada) | La factura anulada no suma (D22) |
| BE-2 | `Wms.Tests` | `Billing/InvoiceAlertRulesTests.cs`, `Billing/PendingCoverageTests.cs` (ampliada) | Tipos y revisión (D2, D24); entra a Pendientes con N.º y alerta de revisión; descartada fuera |
| BE-2 | `Wms.IntegrationTests` | `Billing/InvoiceAlertsTests.cs` (nueva) | Origen anulado crea alerta y la trae a Pendientes; «Marcar como revisada» la saca; cada gancho informativo (peso, cliente, tipo, «Facturar a», forma de pago) crea su alerta solo sin N.º; facturar cierra las informativas |
| BE-2 | `Wms.IntegrationTests` | `Billing/DiscardInvoiceTests.cs` (nueva) | D21 y el depósito que sale de Pendientes |
| BE-3 | `Wms.Tests` | `Domain/Warehouse/ReceptionLogTests.cs`, `Warehouse/PendingReceptionFiltersTests.cs` | `Void` y la cola |
| BE-3 | `Wms.IntegrationTests` | `Warehouse/ReceptionVoidTests.cs` (nueva) | Entrada con pesaje y directa: recepción anulada, ubicaciones de esa recepción liberadas y las de otro camión intactas, aviso a Bodega, entrada nueva por recibir, montacargas con alerta; historial y trazabilidad |
| BE-4 | `Wms.Tests` | `Common/VoidImpactPlannerTests.cs` (nueva) | Lista y bloqueos por acción |
| BE-4 | `Wms.IntegrationTests` | `ForeignTrade/CancelDepositTests.cs` (nueva), vistas previas | Entradas, ciclos (compartido con otro depósito), recepciones y facturas; la vista previa coincide con el resultado |
| BE-5 | `Wms.Tests` | `Weighbridge/WeighbridgeEntryViewTests.cs` | `CanPrint` falso en anulada |
| BE-5 | `Wms.IntegrationTests` | `Weighbridge/WeighbridgeHistoryTests.cs` | Tiquete anulado → 409 |
| FE-1 | Vitest | `FT/components/billing/pending-page.spec.ts`, `invoice-page.spec.ts`, `FT/unit/billing/invoice-action-rules.spec.ts`; `InvoiceAlertBanner.spec.ts` y `InvoiceActionHost.spec.ts` (nuevas) | Banner, fondo ámbar, acciones, nota crédito obligatoria con N.º, grupo, «Descartar», historial |
| FE-2 | Vitest | `FT/components/weighbridge/WeighbridgeHistoryActions.spec.ts`, `WeighbridgeHistoryPages.spec.ts`, `FT/unit/exits/useExitActions.spec.ts`; `VoidImpactList.spec.ts` y `CorrectionResultDialog.spec.ts` (nuevas) | Sin ⋮ en anulada; vista previa con bloqueos; textos de Salidas; resultado |
| FE-3 | Vitest | `FT/unit/traceability/truck-file.spec.ts`; `receptions-history.spec.ts` (nueva) | Estado «Anulada», fila roja, banner |

**Filtros por fase (§6.1 del plan maestro):**
- BE-1: `--filter "FullyQualifiedName~Billing|FullyQualifiedName~VoidByEntry|FullyQualifiedName~VoidOpenCycle|FullyQualifiedName~GoodsExitFlow|FullyQualifiedName~DailyBilling|FullyQualifiedName~DepositCancellation"`.
- BE-2: `--filter "FullyQualifiedName~Billing|FullyQualifiedName~EntryCorrection|FullyQualifiedName~Pending"`.
- BE-3: `--filter "FullyQualifiedName~Reception|FullyQualifiedName~Traceability|FullyQualifiedName~VoidByEntry|FullyQualifiedName~Forklift"`.
- BE-4: `--filter "FullyQualifiedName~Void|FullyQualifiedName~CancelDeposit|FullyQualifiedName~DepositSheet|FullyQualifiedName~GoodsExitFlow"`.
- BE-5: `--filter "FullyQualifiedName~WeighbridgeEntryView|FullyQualifiedName~WeighbridgeHistory|FullyQualifiedName~Ticket"`.
- FE: los specs de la fila y `yarn test test/unit/guards`.

---

## 7. Casos QA

Se pasan en la I, en local, contra el backend real y en el navegador (1440 px). Verificación: P = pantalla, A = API.

| ID | Criterio | Precondición | Pasos | Resultado esperado | Ver. |
| --- | --- | --- | --- | --- | --- |
| QA12-F01-001 | RQ-201 c1 · pesaje con contado pagada | Entrada de báscula cobrada de contado, sin N.º | Báscula › historial › Anular | La factura queda Anulada y su pago anulado | A, P |
| QA12-F01-002 | RQ-201 c1 · guía de contado | Salida Confirmada con guía de contado | «Anular guía» | La factura de la guía y su pago, anulados | A, P |
| QA12-F01-003 | RQ-201 c1 · depósito | Depósito con entrada cobrada a crédito | CE › Anular depósito | La factura de báscula de la entrada, anulada | A, P |
| QA12-F01-004 | RQ-201 c2 | Caso 001 | Ver el resultado | «Facturas anuladas» con N.º, estado anterior, total y el pago | P |
| QA12-F01-005 | RQ-201 c2 · aviso | Caso 001 | Entrar como Facturación › Notificaciones | Aviso «El WMS anuló la factura…» con el origen | P |
| QA12-F01-006 | RQ-201 c3 | Caso 001 | Registrar de nuevo el mismo camión y cobrar | Pendientes › Báscula muestra un solo cobro vivo de ese camión | P |
| QA12-F01-007 | RQ-201 c3 · guía | Caso 002 | Confirmar la salida y emitir la guía nueva | Un solo cobro vivo de la guía | P |
| QA12-F01-008 | RQ-201 c4 | Entrada a crédito (borrador) | Anular el pesaje | Borrador anulado y aviso a Facturación | A, P |
| QA12-F01-009 | RQ-202 c1 | Entrada cuya factura tiene N.º SIIGO | Abrir «Anular» en Báscula | El diálogo lista «Quedan para revisión de Facturación» con N.º, estado y total, sin «…y su cobro» | P |
| QA12-F01-010 | RQ-202 c2 | Caso 009 confirmado | Notificaciones de Facturación | «Revise la factura…» como hoy | P |
| QA12-F01-011 | RQ-202 c3 | Caso 009 | Pendientes › Báscula | La factura sale con fondo ámbar y `AppAlertIcon`; el detalle muestra la alerta con quién, cuándo, motivo y «Ver origen» (abre el ciclo) | P |
| QA12-F01-012 | RQ-202 c4 · revisada | Caso 011 | «Marcar como revisada» con motivo | Sale de Pendientes, sigue vigente y la alerta queda en el historial de la factura | P |
| QA12-F01-013 | RQ-202 c4 · anular | Otro caso como 011 | «Anular» desde el detalle | Pide nota crédito; anula factura y pagos; sale de Pendientes | P |
| QA12-F01-014 | RQ-203 c1 | Factura a crédito con pago verificado | «Anular» | Un solo paso: factura y pagos anulados, sin «Anular pago» antes | A, P |
| QA12-F01-015 | RQ-203 c2 | Factura con N.º SIIGO | «Anular» sin nota crédito; luego con ella | Primero no deja; después anula y el historial y el banner muestran «Nota crédito …» | P |
| QA12-F01-016 | RQ-203 c3 | Contado pagada sin N.º | «Anular» | Anula con su pago, sin pedir nota crédito | P |
| QA12-F01-017 | RQ-203 c4 | Cualquiera | «Anular» con motivo de 5 caracteres | No deja: el motivo es de 10 a 500 | P |
| QA12-F01-018 | RQ-203 · contado con N.º | Contado pagada con N.º SIIGO | «Anular» con nota crédito | Se anula (hoy no se podía) | A, P |
| QA12-F01-019 | RQ-204 c1 · unida | Unida a crédito con período, báscula y guía; se anula el pesaje | Anular la unida en Pendientes | Vuelven dos borradores (período y guía) listos para «Facturar» o «Consolidar facturas» | P |
| QA12-F01-020 | RQ-204 c2 | Caso 019 | Revisar Pendientes › Báscula | El cobro de la báscula anulada no vuelve | P |
| QA12-F01-021 | RQ-204 c3 | Caso 019 | Revisar los vínculos | Cada operación viva tiene un solo cobro; ninguno sin factura ni duplicado | A |
| QA12-F01-022 | RQ-204 · grupo | Grupo de contado de dos báscula; se anula un pesaje | Anular desde Pendientes | Diálogo «Anular el grupo …»; la del pesaje anulado queda anulada con su pago; la otra vuelve como pagada sin N.º | P |
| QA12-F01-023 | RQ-204 · sin origen (D1) | Unida sin origen anulado | Anularla | Queda «Anulada» con «Refacturar» como hoy | P |
| QA12-F01-024 | RQ-205 c1 | Depósito con dos entradas, una de un camión que trajo carga a otro depósito vivo | CE › Anular depósito | Sus entradas anuladas; el ciclo compartido sigue vivo con su cobro; el otro ciclo, anulado con su cobro según la política | A, P |
| QA12-F01-025 | RQ-205 c2 | Depósito con recepción, salida en Borrador, stock y facturas | Abrir «Anular» | El diálogo lista entradas, recepciones, salidas a cancelar, stock y facturas (anuladas y para revisión) | P |
| QA12-F01-026 | RQ-205 c3 | Caso 025 confirmado | Ver el resultado | Diálogo de resultado como el de Báscula, sin toasts | P |
| QA12-F01-027 | RQ-206 c1 | Entrada con pesaje ya recibida | Abrir «Anular» | Advierte la recepción con fecha y depósito; no bloquea | P |
| QA12-F01-028 | RQ-206 c1 · sin pesaje | Recepción directa | Anular su entrada | Ya no responde 409 (CHG-08) | A, P |
| QA12-F01-029 | RQ-206 c2 | Caso 027, con otro camión ubicado en la misma ubicación | Confirmar | Recepción Anulada con motivo, usuario y fecha; se libera lo de esa recepción y lo del otro camión queda | A, P |
| QA12-F01-030 | RQ-206 c3 | Caso 029 | Notificaciones de Bodega | Aviso de la recepción anulada | P |
| QA12-F01-031 | RQ-206 c4 | Caso 029 | Bodega › Historial y Trazabilidad | La recepción sale «Anulada» | P |
| QA12-F01-032 | RQ-206 c5 | Caso 029 | Registrar de nuevo el camión | Su entrada nueva aparece en Bodega › por recibir | P |
| QA12-F01-033 | RQ-206 c6 | Caso 029 con montacargas | Pendientes › Montacargas | El cobro sigue vigente con la alerta «La recepción del camión … se anuló» (con N.º, entra a Pendientes) | P |
| QA12-F01-034 | RQ-207 c1 | Filas anuladas con y sin tiquete en los tres historiales | Abrir cada historial | Ninguna fila anulada tiene ⋮ | P |
| QA12-F01-035 | RQ-207 c2 | Caso 034 | Expandir la fila | Motivo en rojo y el detalle | P |
| QA12-F01-036 | RQ-207 c3 | Ciclo anulado | Pedir su tiquete por API | 409 «El pesaje está anulado…» | A |
| QA12-F01-037 | RQ-208 c1 | Salida Confirmada con guía | «Anular guía» | El texto dice Borrador, stock y qué pasa con el cobro | P |
| QA12-F01-038 | RQ-208 c2 | Salida en Borrador | «Cancelar salida» | El texto dice que no se hará, que se libera lo reservado y que es final | P |
| QA12-F01-039 | RQ-208 c3 | Salida Confirmada | Abrir el menú | «Cancelar salida» deshabilitada con «Primero anule la guía.» | P |
| QA12-F01-040 | RQ-209 c1 | Factura de almacenamiento anulada sin refacturar | Pendientes › Almacenamiento › panel | «Descartar» junto a «Refacturar» | P |
| QA12-F01-041 | RQ-209 c2 | Caso 040 | «Descartar» con motivo | La factura sale de Pendientes y el período queda sin cobro | A, P |
| QA12-F01-042 | RQ-209 c3 | Depósito sin otro motivo | Caso 041 | El depósito sale de la lista | P |
| QA12-F01-043 | RQ-209 c4 | Caso 041 | Historial de la factura | «Descartada» con el motivo | P |
| QA12-F01-044 | RQ-209 c5 | Factura de báscula anulada | Buscar «Descartar» | No existe; solo «Anular» en las vivas | P |
| QA12-F01-045 | RQ-210 c1 · peso | Borrador de báscula; corregir el peso en CE | Pendientes › detalle | Alerta «Peso corregido» | P |
| QA12-F01-046 | RQ-210 c1 · cliente y tipo | Borrador de período; cambiar el cliente y luego el tipo | Pendientes › Almacenamiento › panel | Dos alertas | P |
| QA12-F01-047 | RQ-210 c1 · «Facturar a» | Borrador de período; cambiar «Facturar a» en «Clientes y acuerdos» | Panel del depósito | Alerta «Facturar a cambió»; la factura conserva su destinatario | P |
| QA12-F01-048 | RQ-210 c1 · guía | Borrador de guía; cambiar su forma de pago | Panel | Alerta «Forma de pago de la guía» | P |
| QA12-F01-049 | RQ-210 c2 | Cualquiera de 045 a 048 | Leer la alerta | Qué cambió, quién, cuándo, motivo («Sin motivo» si no hay) y el enlace | P |
| QA12-F01-050 | RQ-210 c3 | Caso 008 | Notificaciones | Aviso con número, total y origen | P |
| QA12-F01-051 | S12 · Cobros por servicio | Factura anulada en un paso (caso 014) | Reportes › Cobros por servicio | No suma la anulada | P |
| QA12-F01-052 | S12 · Facturación anual | Caso 015 y caso 022 | Reportes › Facturación anual | No cuenta la anulada ni el grupo anulado | P |
| QA12-F01-053 | S12 · Reporte diario de báscula | Caso 001 | Báscula › reporte diario y su PDF | La factura anulada no suma (D22) | P |
| QA12-F01-054 | D3 | Caso 011 y un borrador sin alerta | Pendientes | Solo el de la alerta tiene fondo ámbar, en claro y en oscuro | P |

---

## 8. Transición de datos

- Las tres migraciones de §5 se aplican con el `migrate` del L1. Las semillas de los dos tipos de aviso entran con ellas.
- **Sin conteo ni corrección** (M-207, D48): las facturas pagadas con origen ya anulado, las recepciones activas sobre entradas anuladas y los cobros de báscula de depósitos anulados se quedan como están. Las recepciones de antes no tienen ubicación (D5) y, si se anulan, usan el recorte de hoy.
- Ninguna fase corre consultas en staging.

---

## 9. Fases

BE y FE corren en paralelo, cada una en su repo y en su orden; la I va cuando cerraron las dos. Cada fase cierra con las compuertas de §6 del plan maestro, commit y push.

| Fase | Parte | Contenido | Criterio de salida | Estado |
| --- | --- | --- | --- | --- |
| BE-1 | BE | Política nueva y anular en un paso: D9 a D22 (sin la entidad de alertas: `Apply` devuelve las `ToReview`); C12-F01-01, 02, 12 (facturas), 16 y 20; migración `InvoiceOneStepCancellation`; aviso `InvoiceAutoCancelledAfterVoid` | Pruebas de BE-1 en verde con su filtro; migración aplicada en local; `has-pending-model-changes` limpio | Cerrada (2026-12-20) |
| BE-2 | BE | Alertas, Pendientes, «Marcar como revisada» y «Descartar»: D2, D4, D13, D21, D23 a D28; C12-F01-03 a 08; migración `AddInvoiceAlertsAndDiscard` | Ídem; cada gancho con su prueba | Cerrada (2026-12-20) |
| BE-3 | BE | Recepción anulada: D5, D34 a D39; C12-F01-12 (recepciones), 17 y 18; migración `AddReceptionVoid`; aviso `ReceptionVoided`; alerta del montacargas | Ídem; prueba de las ubicaciones de otro camión | Cerrada (2026-12-20) |
| BE-4 | BE | Anular el depósito con Báscula y vistas previas: D40 a D42; C12-F01-09 a 11, 13 a 15 | Ídem; la vista previa coincide con el resultado en cada acción | Cerrada (2026-12-20) |
| BE-5 | BE | Filas anuladas y tiquete: D45; C12-F01-19; revisión de los textos del backend (PI-21, §5.5) | Ídem | Cerrada (2026-12-21) |
| FE-1 | FE | Facturación: D3, D29 a D33; contratos de facturación | `yarn typecheck` en cero; specs de FE-1 y guardias; lista de `patrones-de-interfaz.md` §3 en Pendientes, el diálogo de anular y la página de la factura | Cerrada (2026-12-20) |
| FE-2 | FE | Diálogos de anular con vista previa y resultado (Báscula, CE, Salidas) y filas anuladas sin ⋮: D44 a D47; contratos | Ídem | Cerrada (2026-12-20) |
| FE-3 | FE | Bodega › Historial, detalle de la recepción y Trazabilidad: D39; contratos | Ídem | Cerrada (2026-12-20) |
| I | BE, FE, docs | Conecta los servicios, borra lo que sobra (texto de `:128`, `EnsureCanCancelManually` y sus pruebas, toasts del depósito), pasa QA12-F01-001 a 054 y la lista de revisión en el navegador, informe y evidencias; con el visto bueno del usuario, `CHANGELOG.md` y fusión en `develop` con `--no-ff` | Casos en PASA; compuertas de §6.3 del plan maestro | Cerrada (2026-12-21); fusionada en `develop`; QA local del usuario pendiente |

**Orden dentro de cada parte:** BE-1 → BE-5; FE-1 → FE-3. FE no depende de BE (maqueta contra §3); la I sí depende de los dos.

---

## 10. Riesgos

| # | Riesgo | Mitigación |
| --- | --- | --- |
| R1 | Partir una unida (D20) deja un cobro sin factura o duplicado | `InvoiceSplitterTests` y QA12-F01-021: cada operación viva con un solo vínculo vivo; una transacción |
| R2 | La vista previa dice algo distinto de lo que hace la anulación | D42: un solo planificador; una prueba por acción compara vista previa y resultado |
| R3 | Anular el depósito anula el ciclo de un camión que también descargó en otro depósito | D40: solo si todas sus entradas quedan anuladas; QA12-F01-024 |
| R4 | Las alertas informativas llenan Pendientes | D2: solo las de revisión traen facturas numeradas; las informativas viven en borradores y se cierran al facturar |
| R5 | Una contado anulada sola con pago deja al cajero sin saber qué cobrar | D14: el diálogo dice que el pago se anula y que el registro nuevo se cobra con ese dinero |
| R6 | `Invoice.CancelWithPayments` salta D48 y CHG-22 sin querer en otros flujos | Solo lo llaman la política y C12-F01-01/02; `Invoice.Cancel` y `VoidPayment` no cambian |
| R7 | El reporte diario de báscula cambia cifras ya vistas por los operarios | Es lo que pide §2.1 e de `A/`; QA12-F01-053; el registro del despliegue del L1 lo dice |
| R8 | La recepción anterior al despliegue, sin ubicación, recorta lo de otro camión | D5 y D48: riesgo aceptado para los datos de prueba |
| R9 | f07 y f08 cambian la política después | D9 a D11 fijan el contrato; f08 trata las líneas a mano como parte de la factura (D10) |
| R10 | f09 y f03 tocan las mismas pantallas | Plan maestro §2.1: f01 deja la fila anulada sin ⋮ (f09 saca dos acciones de las vivas) y el estado «Anulada» en el historial (f03 quita «Sobre vehículo») |

---

## 11. Fuera de alcance

- Las dos acciones visibles de los historiales, Salidas y Facturas (f09, RQ-251), y el rediseño de la página de la factura (f08, RQ-243).
- El cobro por depósito de la guía (f07, RQ-237); f07 usa el contrato de D9 a D11.
- Las líneas a mano (f08, RQ-241); f08 las anula con la factura (D10).
- «Sobre vehículo» en el historial de recepciones (f03, RQ-216).
- El tipo de mercancía que solo cambia Facturación (f07, RQ-233 a RQ-235); la alerta de tipo de D24 vale con el flujo que exista.
- Corregir datos de staging (M-207).
- `GET billing/payments` sigue listando pagos anulados con su motivo, como hoy.
- «Deshacer grupo» borra también el N.º de los miembros anulados de un grupo no anulado (`DeleteInvoiceGroup.cs:20-40`): se anota como seguimiento, no se corrige aquí.

---

## 12. Prompts por parte

- Backend: `planes/sprint-12/f01-anulaciones/prompt-s12-f01-anulaciones-backend-2026-12-20.md`.
- Frontend: `planes/sprint-12/f01-anulaciones/prompt-s12-f01-anulaciones-frontend-2026-12-20.md`.
- Integración: `planes/sprint-12/f01-anulaciones/prompt-s12-f01-anulaciones-integracion-2026-12-20.md`.

---

## 13. Mensajes de commit sugeridos

```text
BE-1  feat(billing): anular en un paso con nota crédito y política de anulación nueva (DEC-126, s12-f01)
BE-2  feat(billing): alertas del origen, Pendientes con revisión y «Descartar» (DEC-126, s12-f01)
BE-3  feat(warehouse): la recepción se anula con su entrada y libera sus ubicaciones (DEC-126, s12-f01)
BE-4  feat(foreign-trade): anular el depósito anula sus entradas de báscula; vistas previas de anulación (DEC-126, s12-f01)
BE-5  feat(weighbridge): filas anuladas sin tiquete ni acciones (DEC-126, s12-f01)
FE-1  feat(billing): alertas, anular en un paso, revisada y descartar en Pendientes (maquetación) (DEC-126, s12-f01)
FE-2  feat(weighbridge): diálogos de anular con vista previa y filas anuladas sin menú (maquetación) (DEC-126, s12-f01)
FE-3  feat(warehouse): recepciones anuladas en el historial y en trazabilidad (maquetación) (DEC-126, s12-f01)
I     feat: integración de f01 anulaciones y cobros dobles (DEC-126, s12-f01)
docs  docs(sprint-12): f01 — <fase> cerrada
```

Los commits de código terminan con la línea de coautoría que indique la sesión.

---

## 14. Registro de ejecución

| Fase | Estado | Commit | Notas |
| --- | --- | --- | --- |
| Plan | Aprobado el 2026-12-20 | — | Ronda única de preguntas el 2026-12-20 (D1 a D8); aprobado por el usuario el 2026-12-20 («Sí, apruébalo»), con D3 (ámbar) y D27 (enlace al origen) tal como están |
| BE-1 | Cerrada el 2026-12-20 | `wms-api` `a1ec058a` (rama `s12/f01-anulaciones`) | **Cifras (antes → después), filtro de BE-1:** Wms.Tests 1.198 → 1.221, todas en verde; Wms.IntegrationTests 485 → 495, 484 → 494 en verde. La única que falla, antes y después, es `F08.InvoicePaymentsTests.M7_PartialPayment_ThenFullPayment_UseTheNetBalance`, que falla en `develop` por la fecha (la factura sembrada sale `Overdue` y la prueba espera `PartiallyPaid`); no es de la fase. Al cierre, suites completas: Wms.Tests 4.135 / 4.135; Wms.IntegrationTests 1.394 / 1.395 (la misma M7). `dotnet build Wms.sln` 0 errores; `has-pending-model-changes` limpio. **Migración** `20261221015557_InvoiceOneStepCancellation`, aplicada en la base local: `invoices.credit_note_number`; `invoice_groups.cancelled_at`, `cancelled_by_id` (FK a usuarios, `Restrict`), `cancellation_reason`, `credit_note_number`; filas de `notification_types` y `notification_type_roles` para `InvoiceAutoCancelledAfterVoid` (Facturación, sin correo). **Hecho:** D9 a D15 en `InvoiceCancellationPolicy` como regla pura (`Decide`, `Apply`, `ApplyAsync`), llamada al anular un pesaje, reabrir una salida y anular un depósito; D16 `Invoice.CancelWithPayments` (solo la llaman la política y C12-F01-01/02); D17 y D18 C12-F01-01 en un paso con nota crédito; D19 C12-F01-02 «Anular grupo»; D20 `InvoiceSplitter` (la unida con un origen anulado devuelve sus cobros vivos como borradores, `returnedDrafts`); D22 el reporte diario de báscula no suma la anulada; C12-F01-12 (facturas), 16 y 20 con `CancelledInvoiceDto.previousStatus` y `paymentVoided`, `ReopenExitResultDto`; C12-F01-05 (parte BE-1): `creditNoteNumber` en el detalle y `cancelledAt`, `cancellationReason`, `creditNoteNumber` en `invoiceGroup`; aviso `InvoiceAutoCancelledAfterVoid` con «También anuló su pago de $ X.». Pruebas nuevas: `InvoiceCancelWithPaymentsTests`, `InvoiceSplitterTests`, `CancelInvoiceOneStepTests`, `CancelInvoiceGroupTests`; reescrita `InvoiceCancellationPolicyTests`; ampliadas `VoidByEntryTests`, `GoodsExitFlowTests`, `DailyBillingReportTests` y `DailyBillingReportBuilderTests`; ajustadas a la política nueva `VoidOpenCycleTests`, `PaymentRulesTests` (reemplaza la de CHG-22), `PaymentVoidTests`, `InvoiceMergeTests`, `DepositBillingReissueTests` y las del catálogo de avisos (33 filas). **Decisiones al ejecutar (DEC-002):** sin la entidad de alertas (BE-2), el origen anulado de D19 y D20 se detecta por el estado de la operación (depósito anulado, ciclo o entradas anuladas, guía anulada); `Decide` tiene un tercer valor, `Ignore`, para la ya anulada; `EnsureCanCancelManually` se borra en BE-1 porque D17 la reemplaza (la fila de la I la listaba); «Refacturar» responde 409 «Los cobros de la factura {N.º} ya volvieron a Pendientes: no se refactura.» si la unida se partió (no está en §3); el depósito conserva su aviso `DepositCancelledInvoiceCancelled`, con la frase del pago, hasta unificarlo con D15 en BE-4 (D40); `invoiceGroup` suma `cancellationReason`. **Incidencias:** durante la fase se sobrescribió por error `Wms.Application/Billing/Common/Services/InvoiceOperations.cs` (de F08) y se restauró de `HEAD` sin cambios; el código nuevo va en `InvoiceOperationLinks.cs`. Se arrancó el contenedor local `wms-postgres-db` para aplicar la migración. **Pendiente para BE-2 y la I:** `originVoided` de D51 y D53 (hoy no sale), alertas «Origen anulado» en vez de `InvoiceToReviewAfterVoid`; la I conecta C12-F01-01 y 02 en el frontend. Fuera de la fase: la fecha del seed de M7 |
| BE-2 | Cerrada el 2026-12-20 | `wms-api` `d1b166b0` (rama `s12/f01-anulaciones`) | **Cifras (antes → después), filtro de BE-2:** Wms.Tests 1.315 → 1.350, todas en verde; Wms.IntegrationTests 497 → 509, 496 → 508 en verde. La única que falla, antes y después, es `F08.InvoicePaymentsTests.M7_PartialPayment_ThenFullPayment_UseTheNetBalance` (la fecha del seed, falla en `develop`; no es de la fase). `dotnet build Wms.sln` 0 errores; `has-pending-model-changes` limpio. **Migración** `20261221030001_AddInvoiceAlertsAndDiscard`, aplicada en la base local: tabla `invoice_alerts` (D23, FK a la factura en cascada, a usuarios `Restrict`, índice `idx_invoice_alert_invoice_resolved` sobre `(invoice_id, resolved_at)`); `invoices.discarded_at`, `discarded_by_id`, `discard_reason`. **Hecho:** entidad `InvoiceAlert` (IAuditable) y enums `InvoiceAlertKind`, `InvoiceAlertSourceType`, `InvoiceAlertResolution`; reglas puras en `InvoiceAlertRules` (D2 `Applies`, D24 `NeedsReview`, D26 `ClosesOnIssue`, título, pestaña de Pendientes, resumen, cambios de «Facturar a») y escritura en la misma transacción con `InvoiceAlertWriter`. D13 «Origen anulado» al anular un pesaje, reabrir una salida y anular un depósito (reemplaza la detección por estado de BE-1; `operations[].originVoided` de D53 y `charges[].originVoided` de D51 salen de las alertas abiertas). Ganchos informativos (D24, D25), solo sin N.º SIIGO: «Peso corregido» (corrección de entrada, primer y segundo peso, corrección del servicio de báscula, repesaje de ciclo cerrado), «Cliente del depósito» y «Tipo de mercancía» (`DepositClassificationService`), «Facturar a» (D4: PUT de configuración, alta en Clientes y acuerdos e importación de la plantilla) y «Forma de pago de la guía». D26: facturar (crédito y contado pagada) y asignar el N.º cierran las informativas con `Issued`; anular cierra todas con `Cancelled`. C12-F01-03 `POST billing/invoices/{id}/alerts/review` y C12-F01-04 `POST billing/invoices/{id}/discard` (D21; «Refacturar» rechaza la descartada con 409). C12-F01-05 `alerts` y `discarded` en el detalle. D28 y D52 (C12-F01-06 a 08): la factura con N.º y alerta de revisión vuelve a Pendientes (Almacenamiento si el origen es su depósito, aunque esté anulado, con `invoiceToIssue.action = Review`; si no, «Otros servicios» en la pestaña de su servicio), con `needsReview`, `alertCount` y, en otros servicios, `alertSummary`; los conteos la suman; la descartada sale. Pruebas nuevas: `InvoiceAlertRulesTests`, `InvoiceAlertsTests` (9), `DiscardInvoiceTests` (2); ampliadas `PendingDepositReasonsTests`, `PendingCoverageTests`, `AgreementImportTests` (importación) y `EntryCorrectionTests` (peso de la mercancía). **Decisiones al ejecutar (DEC-002):** `OtherServicePendingReason` suma el valor `OriginVoided` para la fila de revisión de «Otros servicios» (la I lo agrega al esquema del frontend, `otherServiceReasonSchema`); «Peso corregido» alcanza también la factura de período sin N.º de los depósitos de la entrada, porque el almacenamiento se cobra por peso; «Cliente del depósito» solo cuando el depósito ya tenía cliente (la primera asignación no es un cambio); D4 se aplica literal: un cambio del «Facturar a» general alerta todos los depósitos del cliente y el de un importador solo los suyos, en los tres puntos donde se guarda; la razón de la alerta es la que dio el usuario o vacía (D25), nunca un texto por defecto; la acción `Review` solo cuando el destino ya tiene N.º (un borrador con alerta de revisión conserva `Issue`); facturar la de contado pagada también cierra las informativas (camino aparte en `IssueInvoiceHandler`). **Pendiente para la I:** `OriginVoided` en el esquema de motivos de «Otros servicios» del frontend. Fuera de la fase: la fecha del seed de M7 |
| BE-3 | Cerrada el 2026-12-20 | `wms-api` `acdfd670` (rama `s12/f01-anulaciones`) | **Cifras (antes → después), filtro de BE-3:** Wms.Tests 263 → 273, todas en verde; Wms.IntegrationTests 105 → 108, todas en verde (antes de tocar código corrió además la prueba de D36). Extra: Wms.Tests `~Notification` 55 / 55; Wms.IntegrationTests `~Notification|~Void|~CancelDeposit|~DepositCancellation` 81 / 81. Al cierre, suites completas: Wms.Tests 4.179 / 4.180; Wms.IntegrationTests 1.409 / 1.410 (la de siempre, `F08.InvoicePaymentsTests.M7`, por la fecha del seed; no es de la fase). La de Wms.Tests que falla es `Common.NumberCultureGuardTests.Backend_FormatsNumbersOnlyWithWmsCulture`: `{…:N0}` fuera de `string.Create(WmsCulture.Instance, …)` en `ModifyFirstWeightHandler.cs:96`, `ModifySecondWeightHandler.cs:118` y `RecordWeighingHandler.cs:573`, líneas que entraron con BE-2 (`d1b166b0`, por `git blame`); no se tocó. `dotnet build Wms.sln` 0 errores; `has-pending-model-changes` limpio. **D36, sobre el código sin cambios:** pasa. Llamando a `WeighbridgeEntryVoider.VoidEntryAsync` (el endpoint daba 409 por CHG-08), el stock de la recepción directa queda en 0, sin ubicaciones, con un movimiento `WeighingVoid` por lo declarado; esa prueba se reemplazó por la del endpoint (`DirectReceptionTests.DirectReception_IsVoidedWithItsEntry`). **Migración** `20261221032131_AddReceptionVoid`, aplicada en la base local: `reception_logs.voided_at`, `voided_by_id` (FK a usuarios, `Restrict`), `void_reason varchar(500)`; `reception_log_products.warehouse_location_id` (FK `Restrict` a `warehouse_locations`); fila `ReceptionVoided` en `notification_types` con el rol Warehouse. **Hecho:** D34 `ReceptionLog.Void` (reemplaza `Cancel`; 409 si ya está anulada, 400 sin motivo; no toca `Comments`). D5: la línea de la recepción guarda su ubicación, con pesaje y directa. D35 y D36: `ReceptionVoider` (nuevo, `Warehouse/Common/Services`, para reutilizar en D40 de BE-4) anula la recepción activa de la entrada, libera con `WarehousePlacementService` solo lo que puso (`ReceptionVoidRules.PlanRelease`: por producto y ubicación, el mínimo entre lo descargado y lo que queda ubicado) y lo llama `WeighbridgeEntryVoider` antes de bajar el stock; `VoidEntryCommandHandler` pierde el bloqueo CHG-08. C12-F01-12: `voidedReceptions` (`receptionId`, `warehouseStorageNumber`, `vehiclePlate`, `receivedAt`) en ciclos y entradas; `[]` en registros de servicio. D37: aviso `ReceptionVoided` a Bodega, sin correo, después del commit, con el texto de D37. D38: alerta `ForkliftReceptionVoided` con `InvoiceAlertWriter` en las facturas del montacargas del mismo camión y servicio; los usos se conservan. D39 y C12-F01-17: `status` (`Received` | `Voided`) y `voided: { at, byName, reason }` en la fila y en el detalle; el historial incluye las anuladas y filtra por `status` (lista; un valor desconocido da 400). C12-F01-18: tarjeta de Bodega con `state: "Voided"` y `voided: { at, reason }`. **Pruebas nuevas:** `Wms.Tests/Warehouse/ReceptionVoidRulesTests.cs`; `ReceptionLogTests` (+4); `Wms.IntegrationTests/Warehouse/ReceptionVoidTests.cs` (dos camiones en el mismo depósito y la misma ubicación: se anula el ciclo del primero y queda solo lo del segundo, aviso, alerta del montacargas, entrada nueva por recibir, filtro; recepción directa en historial, detalle y Trazabilidad; `status` desconocido). **Citas:** coinciden, salvo que `ReceptionDto.Status` del detalle era `ReceptionStatus` y ahora es `Received` | `Voided`. **DEC-002:** la ubicación se guarda también en la recepción directa (`CreateReceptionWithoutWeighbridgeCommandHandler`), que §4 no cita y D35 incluye; `WarehouseClockReader.cs` no cambia: Trazabilidad lee la recepción anulada aparte y la suma a `warehouse` en cualquier tipo de camión (el C-F04-05 de CE no gana `Voided`); `voided` de C12-F01-18 sale como `{ at, reason }`, la forma que FE-3 dejó; si ya quedaba menos ubicado que lo descargado, se libera solo lo que hay (D5). **Pendiente para BE-4:** `ReceptionVoider.VoidForEntryAsync` y `NotifyAsync` para D40. **Pendiente para la I:** comprobar contra el FE `voidedReceptions`, `status` y `voided` (FE-2 y FE-3 los esperan obligatorios); la QA en el navegador. Fuera de la fase: `NumberCultureGuardTests` (de BE-2) y `M7` |
| BE-4 | Cerrada el 2026-12-20 | `wms-api` `45e2f9ef` (rama `s12/f01-anulaciones`) | **Cifras (antes → después), filtro de BE-4:** Wms.Tests 115 → 137, todas en verde; Wms.IntegrationTests 84 → 91, todas en verde. Extra: Wms.Tests `~NotificationType|~NumberCultureGuard|~DepositCancellation|~InvoiceCancellation` (con el filtro) 209 / 209; Wms.IntegrationTests `~CancelDeposit|~NotificationTypeRouting` 16 / 16. Al cierre, suites completas: Wms.Tests 4.202 / 4.202; Wms.IntegrationTests 1.416 / 1.417 (la de siempre, `F08.InvoicePaymentsTests.M7`, por la fecha del seed; no es de la fase). En una de las tres corridas completas falló además `GoodsExitFlowTests.Confirm_IssuesGuideAndDiscountsStock`, que pasó en las otras dos y en dos corridas de su clase: intermitente, sin el mensaje (salida `-v q`). Antes de D55: Wms.Tests 4.201 / 4.202 (la guardia `NotificationTypeUsageTests`, que D55 resolvió). `dotnet build Wms.sln` 0 errores; `has-pending-model-changes` limpio; sin migración. **Defecto de BE-2 corregido primero:** los tres `{…:N0}` de `ModifyFirstWeightHandler.cs:96`, `ModifySecondWeightHandler.cs:118` y `RecordWeighingHandler.cs:573` van dentro de `string.Create(WmsCulture.Instance, …)`; `NumberCultureGuardTests` en verde. **Hecho:** D42 `VoidImpactPlanner` (nuevo, `Wms.Application/Common/Voiding/`), puro, con `VoidImpactReader` (lee los hechos rastreados, así respeta lo no guardado de la misma transacción), `VoidImpactFacts` y `VoidImpactDto` (`VoidImpactDto`, `VoidImpactResultDto`, `ExitReopenPreviewDto`, con la forma de `void-impact.ts` de FE-2). La acción lanza el primer bloqueo con su código (400 o 409) y la vista previa lo lista en `blockers`; los mensajes salen de las mismas reglas, extraídas a funciones puras: `WeighingVoidGuard.*Blocker`, `TicketInExitMessage`, `CargoUnitInExitMessage`, `WarehouseStorage.CancelBlocker`, `ExitStateRules.ReopenBlocker`; textos sin cambio. Lo usan `WarehouseStorageCancellationService` (bloqueos y efectos), `VoidWeighingCommandHandler`, `VoidEntryCommandHandler` (sin ciclo) y `ReopenExitCommandHandler` (bloqueos). D40: anular el depósito anula sus entradas vivas (`entry.Void`) y sus recepciones con `ReceptionVoider.VoidForEntryAsync` (libera ubicaciones antes de bajar el stock), aplica la política a la factura de báscula de cada entrada y anula el ciclo (con `cycle.InvoiceId`) solo si todas sus entradas vivas caen con el depósito; una sola `ApplyAsync` con las alertas `OriginVoided` de cada origen (depósito, entrada, ciclo). Avisos: D12 sin cambio, D15 con el tipo `DepositCancelledInvoiceCancelled` (D55), D37 con `ReceptionVoider.NotifyAsync`; `DepositCancellationNotices` ya no arma el aviso de la factura. D41 y C12-F01-14: la respuesta es `VoidImpactResultDto`; `CancelWarehouseStorageResponseDto` se borra. C12-F01-09 a 11: `GET weighbridge/cycles/{id}/void-preview`, `entries/{id}/void-preview`, `service-records/{id}/void-preview?entryLogId=` (`ScaleAccess`; mismos 404 y 409 que la acción; el del ciclo usa los totales propios de la acción, movidos a `WeighingVoidOwnTotals`). C12-F01-13: `GET foreign-trade/warehouse-storages/{id}/cancel-preview` (`ForeignTradeAccess`; 404 «El depósito no existe.»). C12-F01-15: `GET exits/{id}/reopen-preview` (`ForeignTradeAccess`; 404 «La salida no existe.»). **Pruebas nuevas:** `Wms.Tests/Common/VoidImpactPlannerTests.cs` (bloqueos y efectos por acción); `Wms.IntegrationTests/ForeignTrade/CancelDepositTests.cs` (depósito con dos camiones, uno en el ciclo de otro depósito: vista previa = resultado, entradas, recepciones, ciclo propio y su factura anulados, ciclo compartido y depósito B intactos, avisos; ya anulado; camión en báscula; 404 y 403); `Wms.IntegrationTests/Weighbridge/VoidPreviewTests.cs` (ciclo = entrada = resultado; servicio de solo báscula; 404, 409 y 403); `GoodsExitFlowTests.ReopenPreview_MatchesTheReopen_ThenBlocks`. Ajustadas: `DepositCancellationNoticesTests` y `NotificationTypeRoutingTests` (el aviso de la factura con el texto de D15). **Citas:** coinciden; `WarehouseStorageCancellationService` corrido por BE-2 (bloqueos en `:61-86`). **DEC-002:** el depósito cerrado o ya anulado también es bloqueo de la vista previa (400 en la acción); las entradas anuladas con el depósito no borran sus unidades de carga ni miran las guardas de su mercancía (sale todo el stock); el producto de la lista es «{SKU} · {nombre}» y la unidad, el empaque o «Unidades»; en la vista previa de un pesaje, lo que queda en el depósito que se anula se calcula como stock actual menos lo que sale con el camión; la vista previa de un registro de servicio sin ciclo devuelve listas vacías; en Báscula la acción sigue ejecutando sus efectos con el código de hoy (el planificador le da los bloqueos), en el depósito ejecuta lo planeado (entradas, ciclos, salidas); en el ingreso la factura de báscula va en la entrada (cobro propio, DEC-121), así que el ciclo de un ingreso no trae factura propia. **Pendiente para la I:** conectar las vistas previas y `VoidImpactResultDto` en el FE; la QA en el navegador. Fuera de la fase: `M7` |
| BE-5 | Cerrada el 2026-12-21 | `wms-api` `ddd0341c` (rama `s12/f01-anulaciones`) | **Cifras (antes → después), filtro de BE-5:** Wms.Tests 153 → 156, todas en verde; Wms.IntegrationTests 50 → 51, todas en verde. Al cierre, suites completas: Wms.Tests 4.205 / 4.205; Wms.IntegrationTests 1.416 / 1.418. Fallan `F08.InvoicePaymentsTests.M7` (la de siempre, por la fecha del seed) y `ExitCustomerRequiredTests.InspectionWithoutCustomer_Returns409_AndWithCustomer_Confirms`, con 23505 en `idx_vehicle_plate` al sembrar el vehículo (`BillingScenario.InitiateConfirmableDepositAsync`, `RandomPlate("QF")`: dos placas aleatorias iguales en la misma corrida). Es de los datos de prueba, no de f01: la clase pasa sola y con `GoodsExitFlowTests` (35 / 35). `GoodsExitFlowTests.Confirm_IssuesGuideAndDiscountsStock`, intermitente en BE-4, no se repitió en esta corrida (con `verbosity=normal`) ni en la tercera de BE-4, así que no quedó su mensaje. Como siembra la placa aleatoria `QE`, la causa más probable es la misma colisión; no se pudo comprobar. Las pruebas de f01 que crea son de BE-4 (`ReopenPreview_…`) y usan sus propios depósitos y salidas. `dotnet build Wms.sln` 0 errores; `has-pending-model-changes` limpio; sin migración. **Hecho:** D45 y C12-F01-19: `WeighbridgeEntryView.Actions` da `CanPrint=false` en una fila anulada, así que los tres historiales y el detalle devuelven `canPrint: false`. `WeighbridgeTicketPdfService.GenerateTicketPdfAsync` responde 409 «El pesaje está anulado: su tiquete no se imprime.» (después del 404 y antes de las secciones); el `409` del controlador lo documenta. **Revisión de textos (PI-21; plan maestro §5.5):** en los 100 archivos de código que f01 cambió (Api, Application, Domain, Infrastructure, sin migraciones) ningún literal trae códigos internos (AF-, DEC-, RQ-, PI-, C12-, C-F, CHG-, `(Dn)`, `Dn`) ni alude a la auditoría. Los mensajes literales de §3 están en el código tal cual; «Factura con ID … no encontrada.» con el id en el lugar del «…». **Pruebas:** `WeighbridgeEntryViewTests.Voided_CannotPrint` (3 categorías); `WeighbridgeHistoryTests`: la fila de ingreso anulada con `canPrint: false` en la lista y en el detalle y el PDF en 409, y `WeighingOnly_Voided_CannotPrintTheTicket` (imprime, se anula y luego `canPrint: false` en la lista y el detalle, y 409). **Citas:** coinciden (`WeighbridgeEntryView.cs:141-149`, `WeighbridgeCycleReadController.cs:101-115`). **DEC-002:** el 409 del tiquete anulado va antes de validar las secciones; la fila de salida anulada se cubre con la prueba de `Actions` (la misma regla para las tres listas), sin prueba de integración propia. **Pendiente para la I:** el FE de FE-2 oculta el ⋮ de la fila anulada; comprobarlo en el navegador. Fuera de la fase: `M7` y la colisión de placas aleatorias de los datos de prueba |
| FE-1 | Cerrada el 2026-12-20 | `wms-web` `f82d793` (rama `s12/f01-anulaciones`) | **Cifras (antes → después):** `yarn typecheck` 0 → 0 errores; specs de FE-1 y guardias 12 archivos / 95 pruebas → 18 / 137, en verde (nuevas: `InvoiceAlertBanner.spec.ts`, `InvoiceActionHost.spec.ts`, `FT/unit/billing/invoice-cancellation.spec.ts`; ampliadas: `pending-page`, `invoice-page`, `invoice-action-rules`, `pending-reason`, `invoice-group`, `invoice-table-row-actions`, `mocks`); guardias 9 / 51 → 9 / 51; `eslint` de los 35 archivos tocados, 0 problemas; suite completa al cierre 289 archivos, 2.080 de 2.082 (las 2 que fallan son de `mocks.spec.ts`, D46 de FE-B4, por la fecha: `m7` vence el 2026-12-19; no son de la fase); `yarn build` no aplica (sin tipos compartidos ni configuración). **Hecho:** D3 (fondo ámbar de la fila que pide revisión, distinto del rojo de la anulada), D29 (ícono con texto junto a la referencia), D30 (`InvoiceAlertBanner`), D31 (`InvoiceCancelDialog`: nota crédito solo con N.º SIIGO, efecto con los pagos, unida con lo que vuelve por `originVoided`, «Anular el grupo» con sus dos lados), D32 («Descartar» en el ⋮ del depósito), D33 (nota crédito en el aviso de la anulada; historial con el descarte y las alertas), D51 a D54 (contratos ampliados; `Review` sin botón principal; `InvoiceGroupBlock` sin acciones si el grupo está anulado; mutaciones de C12-F01-01 a 04 declaradas, sin `*.http.ts` ni `*.source.ts`). Sin datos simulados en `app/` (M-202). **DEC-002:** el botón principal de `OtherServicePanel` se oculta si la acción ya no aplica a la factura (`canDo`), como D52; «Borradores de almacenamiento» avisa «La factura ya está anulada.» en vez de abrir la acción; el simulado de pruebas de Pendientes cuenta `OriginVoided` en `reasonCounts`. **Lista de `patrones-de-interfaz.md` §3:** Pendientes: 1, 2, 4, 5 (sin placas nuevas), 6 (ámbar de D3), 7, 9, 10, 15, 22, 23 (fondo con el patrón de resaltar filas), 24 (`AppAlertIcon` junto a la referencia) cumple; 8 cumple con «Marcar como revisada» y «Descartar» declaradas, la I las conecta (D54); 16 cumple, el motivo lo exigen D26 y D32; 17 cumple, el aviso del origen es de una línea por alerta, sin códigos; 3, 6 bis (cola por urgencia), 11 a 14, 17 bis, 18 a 21 y 25 (Facturación en escritorio) no aplica. Diálogo de anular: 14, 16 (motivo de D16), 17 (el efecto en el encabezado), 22 y 23 (los miembros del grupo como en `InvoiceGroupBlock`, con el detalle aparte) cumple; 15: la nota crédito sale según el N.º SIIGO de la factura, no por otro campo (D17); el resto no aplica. Página de la factura: 11 (acciones en «Acciones»), 13, 17, 22, 23 y 24 cumple; el resto no aplica. **Pendiente para la I:** conectar C12-F01-01 a 04 en `*.http.ts` y `*.source.ts` (`cancel` con `creditNoteNumber`, anular el grupo, «Marcar como revisada», «Descartar»; hoy responden «Esta acción se conecta en la integración.»); leer `returnedDrafts` y el resultado del grupo para el aviso; hasta BE-2 el API real no manda los campos nuevos obligatorios (`needsReview`, `alertCount`, `alertSummary`, `alerts`, `creditNoteNumber`, `discarded`, `originVoided`, `cancelledAt`), así que Pendientes y el detalle no pasan el esquema contra el API sin BE-2. Fuera de la fase: las fechas del seed de `m7` en `mocks.spec.ts` |
| FE-2 | Cerrada el 2026-12-20 | `wms-web` `ef87e14` (rama `s12/f01-anulaciones`) | **Cifras (antes → después):** `yarn typecheck` 0 → 0 errores; specs de FE-2 y guardias 12 archivos / 81 pruebas → 16 / 112, en verde (nuevas: `FT/components/app/VoidImpactList.spec.ts`, `FT/components/app/CorrectionResultDialog.spec.ts`; ampliadas: `WeighbridgeHistoryActions`, `WeighbridgeHistoryPages`, `useExitActions`, y por los componentes compartidos `ExitListTable` y `AppRowActions`); guardias 9 / 51 → 9 / 51; `eslint` de los 30 archivos `.ts`/`.vue` tocados, 0 problemas; suite completa al cierre 289 archivos / 2.082 pruebas → 291 / 2.102, 2.100 en verde (las 2 que fallan son las de `mocks.spec.ts`, `m7` por la fecha, que ya fallaban antes de f01); `yarn build` código 0. **Hecho:** contratos de §3.3: `F/shared/contracts/void-impact.ts` (nuevo: `voidImpactSchema`, `voidImpactResultSchema`, `exitReopenPreviewSchema`, `cancelledInvoiceSchema`, `invoiceToReviewSchema`), `voidResultSchema` con `voidedReceptions` y las facturas anuladas con `total`, `previousStatus` y `paymentVoided` (C12-F01-12, con la forma de `CancelledInvoiceDto` de BE-1), `exitReopenResultSchema` (C12-F01-16, la respuesta que BE-1 ya cambió). `VoidImpactList` (nuevo, compartido): bloqueos, camiones con `VehiclePlateTag`, depósitos, la recepción con el texto de D46, salidas, stock, facturas que se anulan con la frase del pago de D14, «Quedan para revisión de Facturación» y los montacargas; en Salidas, una línea por cobro de la guía (D44). `ReasonDialog` suma `blocked` (D42: con bloqueos o mientras se lee la vista previa, «Anular» se deshabilita). D46: Báscula (`WeighbridgeEntryDialogs`) y el depósito de CE abren con la vista previa; se quitó el texto «…y su cobro» de `:128`. D47: `CorrectionResultDialog` suma «Recepciones anuladas» y, en «Facturas anuladas», el total y el pago anulado. D45: `WeighbridgeHistoryActions` no muestra el ⋮ en una fila `Voided` (tampoco «Ver en pantalla completa»); la expansión sigue. D43 y D44: `ExitReasonDialogs` (nuevo) junta los diálogos de Salidas con la vista previa y el resultado, y lo usan Salidas de CE y la etapa Salidas del depósito; textos nuevos de «Anular guía» y «Cancelar salida»; «Cancelar salida» de una Confirmada con guía se ve deshabilitada con «Primero anule la guía.» (`AppRowAction.disabledReason` y `AppDetailAction.disabledReason`: en el menú, clase `app-menu-item--blocked` y `aria-disabled`, sin `p-disabled` para que salga el tooltip). D41: el resultado del depósito anulado va en `CorrectionResultDialog` con `voidImpactResultView`. Vistas previas declaradas sin servicio (M-202): `useVoidPreview` (C12-F01-10 y 11), `useDepositCancelPreview` (13) y `useExitReopenPreview` (15) responden «Esta acción se conecta en la integración.»; el diálogo muestra «No se pudo cargar lo que se anula. …» y deja anular (la acción valida en el servidor). Sin datos simulados en `app/`. **Citas:** `index.vue:227-239` es `confirmReason`, que vive en `useExitActions.ts:227-239` (misma forma, otro archivo); las demás coinciden. **DEC-002:** «Cancelar salida» bloqueada solo en la Confirmada con guía (la inspección Confirmada sin guía sigue con «Reabrir» y sin «Cancelar», porque el tooltip habla de la guía); el texto de la operación sin cobro de Báscula pierde «con el motivo en la auditoría» (§5.5 del plan maestro); los diálogos de Salidas pasan a un componente para que la etapa Salidas del depósito tenga la misma vista previa. **Lista de `patrones-de-interfaz.md` §3:** Historiales de Báscula: 1 a 6 bis sin cambio (cumple como antes), 7 y 9 cumple (⋮ solo en filas vivas), 8 cumple (D45: la anulada no ofrece acciones), 11 cumple (detalle en la fila expandida, `DEC-119`), 24 cumple; el resto no aplica. Diálogo de anular de Báscula y de CE: 5 (placas con `VehiclePlateTag`), 15 (las listas salen según la vista previa, sin campos que aparezcan), 16 (motivo, lo exige la anulación), 17 (una línea por efecto, sin códigos ni auditoría), 22 (montos y cantidades es-CO, fechas con `colombia-date`), 23 (mismo patrón en los tres módulos) y 24 (`Message` del bloqueo) cumple; el resto no aplica. Resultado (`CorrectionResultDialog`): 5, 17, 22 y 23 cumple; el resto no aplica. Salidas (tabla, drawer y diálogos): 7 (8 acciones en el ⋮; «Cancelar salida» bloqueada con su tooltip), 8, 10, 16, 17, 22 y 23 cumple; el resto no aplica. **Pendiente para la I:** conectar C12-F01-10, 11, 13 y 15 (`*.http.ts`, `*.source.ts`) en los tres `use…Preview`; `exit.http.ts` `reopen` sigue parseando `exitSchema` y con el backend de BE-1 ya no pasa (responde `{ exit, cancelledInvoices, invoicesToReview }`): la I lo pasa a `exitReopenResultSchema` y llama `runner.showReopenResult` en lugar del aviso; el depósito anulado sigue con los avisos de hoy hasta que la I lea C12-F01-14 y asigne `cancelResult` con `voidImpactResultView`; `voidedReceptions` es obligatorio en `voidResultSchema` y llega con BE-3 (antes, el resultado de Báscula no pasa el esquema contra el API); la QA en el navegador con datos reales. Fuera de la fase: las fechas del seed de `m7` en `mocks.spec.ts` |
| FE-3 | Cerrada el 2026-12-20 | `wms-web` `ab1af78` (rama `s12/f01-anulaciones`) | **Cifras (antes → después):** `yarn typecheck` 0 → 0 errores; specs de FE-3 y guardias 10 archivos / 66 pruebas → 11 / 73, en verde (nueva: `FT/components/warehouse/receptions-history.spec.ts`; ampliada: `FT/unit/traceability/truck-file.spec.ts`); con los demás specs de Bodega y Trazabilidad, 32 / 197 → 33 / 204; guardias 9 / 51 → 9 / 51; `eslint` de los 10 archivos tocados, 0 problemas; suite completa al cierre 291 archivos / 2.102 pruebas → 292 / 2.109, 2.107 en verde (las 2 que fallan son las de `mocks.spec.ts`, `m7` por la fecha, que ya fallaban antes de f01); `yarn build` no aplica (sin tipos compartidos ni configuración). **Hecho:** contratos de §3.3: `reception.ts` suma `receptionStatusSchema` (`Received` | `Voided`), `receptionVoidedSchema` (`{ at, byName, reason }`), `status` y `voided` en la fila y en el detalle, y el filtro `status` (lista, como `kind`) (C12-F01-17); `traceability.ts:117` suma `Voided` y la tarjeta de Bodega, `voided` (`{ at, reason }`, nulo) (C12-F01-18). Bodega › Entradas › Historial (`history.vue`): columna «Estado» («Recibida» en verde o «Anulada» en rojo, con filtro), el motivo en el tooltip del estado, la fila anulada en rojo con el patrón del historial de Báscula (claro y oscuro) y el drawer con el estado «Anulada». `ReceptionDetail` abre con el `Message` `error` «Anulada el {fecha y hora} por {quién}: {motivo}» (sin quién, sin «por»). Trazabilidad (`truck-file.ts`): «Bodega · recepción» anulada con el estado «Anulada» en `danger`, «Anulada {fecha}» en el campo «Estado» y la nota «Motivo: …». «Sobre vehículo» no se tocó (f03). Sin datos simulados en `app/`: los fixtures de pruebas (`FT/fixtures/warehouse/…`, `FT/fixtures/traceability/truck-files.ts`) suman los campos nuevos. **Citas:** todas coinciden (`history.vue:46-67`, `:70`, `:124-128`, `:146-157`; `ReceptionDetail.vue:27`; `reception.ts:122-140`, `:161-192`; `truck-file.ts:224-256`; `traceability.ts:117`). **DEC-002:** C12-F01-18 no nombra los campos de «la fecha y el motivo»: se modelan como `voided: { at, reason }`, la forma de C12-F01-17 sin `byName` (si el API manda `byName`, Zod lo ignora); BE-3 debe emitir ese nombre o la I ajusta el esquema. **Lista de `patrones-de-interfaz.md` §3:** Historial de recepciones: 1, 2 (el estado es un filtro de su columna, como «Tipo»; la página no tiene pestañas), 3 (la columna nueva sin ancho fijo; las demás quedan como estaban), 5, 6 (un solo estado, con el tono de la app: «Anulada» en rojo como en Báscula), 6 bis (sigue la más reciente arriba), 7, 8, 11 (drawer con el aviso al inicio), 17 (aviso de una línea, sin códigos ni auditoría), 22 (fecha con `colombia-date`), 23 (fila roja y tooltip del motivo como el historial de Báscula), 24 (la fila anulada con la regla de §3 «Fila anulada en una tabla»; el aviso del drawer es un mensaje, no un `AppAlertIcon`) y 25 (en el celular, «Estado» sale en la tarjeta como campo) cumple; 4, 9, 10, 12 a 16, 17 bis y 18 a 21 no aplica. Detalle de la recepción: 11, 17, 22 y 24 cumple; el resto no aplica. Trazabilidad (expediente): 6, 17, 22 y 23 (el mismo patrón de sección, nota y tono) cumple; el resto no aplica. **Pendiente para la I:** el historial, el detalle y el expediente no pasan el esquema contra el API hasta BE-3 (`status` y `voided` son obligatorios); comprobar el nombre de `voided` de C12-F01-18 con lo que emita BE-3; la QA en el navegador (QA12-F01-031) con datos reales, también a 375 px. No se verificó en el navegador en esta fase: sin BE-3 la pantalla no tiene datos que mostrar. Fuera de la fase: las fechas del seed de `m7` en `mocks.spec.ts` |
| I | Cerrada el 2026-12-21; fusionada en `develop` | `wms-api` `7c02181f`, `wms-web` `f256de1` (rama `s12/f01-anulaciones`); fusión `--no-ff` en `develop`: `wms-api` `436a409e`, `wms-web` `07ab72bb` | **Fusión sin la QA del usuario:** la autorizó el usuario a través de la sesión que orquesta («quiero que termines de hacer la implementación completa de la f01 y la fusiones a develop para que otro agente ejecute la implementación de f02»); **la QA local del usuario queda pendiente**. **Cifras (antes → después):** Wms.Tests 4.205 / 4.205 → 4.205 / 4.205 (sin cambios de código en el BE); Wms.IntegrationTests 1.416 / 1.418 → 1.416 / 1.418 en la corrida final (fallan `F08.InvoicePaymentsTests.M7`, por la fecha del seed, y `Logistics.EntryLogListTests.List_FiltersAndSortsInTheServer`, colisión del token aleatorio de la placa, que pasa sola dos veces; en una corrida anterior, cerca de la medianoche, fallaron además tres pruebas que dependen de la hora y que a las 00:36 pasan en la rama y en `develop`); filtros de BE-1 a BE-5 (unión): Wms.Tests 1.822 / 1.822, Wms.IntegrationTests 696 / 697 (M7); `dotnet build` 0 errores; `has-pending-model-changes` limpio. FE: `yarn test` 292 archivos, 2.107 / 2.109 → 293, 2.108 / 2.110 (las 2 de `mocks.spec.ts`, `m7`, por la fecha); guardias 9 / 51 → 9 / 51; specs de las fases y de I 32 / 272; `yarn typecheck` 0 → 0; `eslint` de 39 archivos tocados, 0 problemas; `yarn build` código 0. **Hecho:** servicios conectados (facturación, grupo, alertas, descartar, vistas previas de Báscula, anular depósito y reabrir salida); borrado lo que sobraba («…y su cobro», avisos del depósito, `pending-integration.ts`; `EnsureCanCancelManually` ya salió en BE-1). **Defectos de f01 corregidos con su prueba:** I-1, la vista previa de anular se volvía a pedir tras anular (409), corregido en `weighbridge.queries.ts` con `void-preview-invalidation.spec.ts`; I-2 (bloqueante), Notificaciones fallaba con los avisos nuevos (`InvoiceAutoCancelledAfterVoid`, `ReceptionVoided` faltaban en el contrato; catálogo de 34 tipos). **QA:** QA12-F01-001 a 054 en PASA en el navegador a 1440 px con datos QAF101–QAF129; lista de `patrones-de-interfaz.md` §3 cumplida; informe `informe-qa-s12-f01-anulaciones-2026-12-21.md`, evidencias en `evidencias/` (94 capturas). Datos preparados por SQL: el ciclo compartido del caso 024, como `CancelDepositTests`. CHANGELOG `[Unreleased]` en los dos repos. Sin etiqueta ni despliegue |
| Obs. QA | Cerrada el 2026-12-21; fusionada en `develop` el 2026-12-21 con el «sí» del usuario (`wms-api` `a5199d02`, `wms-web` `6d612ff1`) | `wms-api` `a537f601`, `wms-web` `bf0be0b8` (rama `s12/f01-anulaciones`, en worktrees aparte de los checkouts de f02) | A pedido del usuario, las tres primeras observaciones de §3 del informe de QA. **Reporte diario de báscula:** `DailyBillingItemDto.isVoided` (pesaje o entrada anulados); bruto, tara y neto no suman las filas anuladas (el total facturado sigue con D22); la pantalla pinta la fila en rojo (AF-23, como el historial) con el `Tag` «Anulado» junto al tiquete, el PDF en rojo claro con «Anulado» bajo el tiquete y el Excel con «· Anulado» en el tiquete. **Página de la factura anulada:** la franja de montos queda en tres celdas, sin «Saldo por cobrar», «Vence el» ni «% pagado», y el «Resumen» sin «Saldo por cobrar». **Aviso «Revise la factura…»:** el total con «$» (`InvoiceCancellationPolicy.ToReviewMessage`, pura). **Pruebas acotadas:** Wms.Tests `~DailyBilling|~InvoiceCancellationPolicy|~NumberCultureGuard` 109 / 109 y `~ClientHeaderFooterPdf|~DailyBilling` 82 / 82 (nuevas: `Build_VoidedCycle_RowIsMarked_AndItsWeightsDoNotSum`, `Build_VoidedEntry_OnlyItsRowIsMarked_AndItsNetDoesNotSum`, `ToReviewMessage_*`; el PDF de 80 filas suma filas anuladas); Wms.IntegrationTests `~DailyBillingReport|~VoidByEntry|~NotificationTypeRouting|~OperationOwnChargeAppWide` 28 / 28 y `DailyBillingReportTests` 7 / 7 (nueva: `DailyReport_VoidedCycle_RowIsMarked_AndItsWeightsDoNotSum`); FE `daily-billing-report.spec.ts` e `invoice-page.spec.ts` 33 / 33 (nuevas: la fila anulada del Excel y la anulada sin saldo), guardias y menú 67 / 67, `nuxi typecheck` 0, `eslint` de los 8 archivos 0. En el navegador (1211 px, base local): el reporte del 21/12/2026 marca las 11 filas anuladas de la QA. Sin migraciones. `develop` queda con el mismo árbol que la rama probada. **QA del usuario:** hecha, según confirmó el 2026-12-23 |
