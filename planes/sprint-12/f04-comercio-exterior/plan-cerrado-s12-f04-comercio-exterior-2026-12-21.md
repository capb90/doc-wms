# Plan cerrado — Sprint 12 · f04 Comercio Exterior

> **Fecha:** 21 de diciembre de 2026. **Estado:** Aprobado por el usuario el 2026-12-21.
> **Origen:** `DEC-126`; plan maestro de implementación (`planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md`, `DEC-127`), fila f04 de §2, choques de §2.1, filas 2 y 3 de §3.3, M-202, M-203, M-209, S9, S10 y S12, y Q1 de §12; RQ-219 a RQ-225; AF-233 a AF-238 y `C-202` (`levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md` §2.4); respuestas del usuario a este plan (2026-12-21, D1 a D5).
> **Base:** BE `develop` `d1aa6413` · FE `develop` `1c9ef2b5` (con f01 y f02) · docs `main` `758f885`. Rama: `s12/f04-comercio-exterior` en los dos repos.
> **Partes:** BE · FE · I. **Migración:** `AddDepositResponsibleAndEntryShippingForm` (BE-2). **Lote:** L2 (`v1.0.0-rc.11`), con f03, f05 y f06. Orden de fusión del lote: f03 → f04 → f05 → f06; nadie del L2 entra a `develop` antes de que el L1 esté en staging como `v1.0.0-rc.10` (M-203; plan maestro §4, regla 6).
> **Rutas:** relativas a `code_workspace/`. Prefijos: `B/` = `Backend/wms-api/`; `F/` = `Frontend/wms/app/`; `FT/` = `Frontend/wms/test/`; `D/` = `docs/`; `A/` = el análisis (`D/levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md`). Cada cita `archivo:línea` se confirmó con grep en la base de arriba.

---

## 0. Instrucciones para el ejecutor

- **Lecturas mínimas:** `D/README.md`, el `AGENTS.md` de tu repo, `D/procesos/flujo-de-trabajo-agentes.md`, del plan maestro §1, §5 y §6, y de este plan §0, §2, §3 y la fila de tu fase en §9. El resto, por secciones, cuando tu fase lo cite.
- **Rama y git (§5.2 del plan maestro):** `s12/f04-comercio-exterior` sale de `develop`. Al empezar cada fase, `git fetch` y fusiona `develop` en la rama. **f04 empieza cuando f03 «Bodega» esté en `develop`**: la primera fase de cada repo parte de ese `develop`, no de la base de arriba. Si f03 no está en `develop`, detente y avisa.
- **Citas:** antes de editar, confirma con grep cada `archivo:línea` que use tu fase. f03 toca Bodega, las unidades de carga y la recepción directa (§10, R1). Si una cita solo se movió de línea, sigue y anótalo en el registro (§14); si el código cambió de forma, **detente y pregunta** con todas las dudas en un solo mensaje.
- **Migraciones:** una sola, en BE-2, generada y aplicada con `dotnet ef … --project Wms.Infrastructure --startup-project Wms.Api`, solo contra la base local. Las migraciones viven en `B/Wms.Infrastructure/Migrations/` (la última de la base: `20261221032131_AddReceptionVoid`). Antes de generarla, trae `develop`; si otro frente fusionó una migración después, quita la tuya y regénérala con `dotnet ef`, nunca a mano (§5.2 del plan maestro). `has-pending-model-changes` limpio al cerrar cada fase de BE.
- **`DEC-002`:** si un caso borde choca con una Dn, gana la Dn; se aplica y se menciona en una línea.
- **Sin credenciales ni datos de personas reales** en código, pruebas, informes ni commits (`DEC-007`). Placas, documentos y planillas de los casos QA son inventados.
- **Staging:** no se toca. El despliegue del L2 lo hace la sesión que orquesta, con el «sí» del usuario.
- **Pruebas que ya fallaban** al 2026-12-21 y no son de f04: `InvoicePaymentsTests.M7` y dos de `mocks.spec.ts` (fechas de prueba vencidas) y, a veces, `ExitCustomerRequiredTests` (placas aleatorias repetidas). Si siguen fallando, el informe las nombra y no se atribuyen al frente.

## 1. Estado actual

### 1.1. Responsable del PDF (RQ-219)

- El PDF toma al usuario que **autorizó en Vigilancia** el primer registro de ingreso del servicio, sin orden: `serviceRecord.EntryLogs.FirstOrDefault()?.EntryAuthorizedBy` (`B/Wms.Application/ForeignTrade/Common/Services/DepositPdfService.cs:155-163`). Pasa las iniciales y `DepositPdfResponsible(Name, IdentificationNumber)` al modelo (`:247-250`).
- Lo dibujan los dos formatos: el v2 (`B/Wms.Application/ForeignTrade/Common/Services/Pdf/V2/V2DepositPdfRenderer.cs:92` «Responsable», `:332-333` «Recibido por») y el legacy (`B/Wms.Application/ForeignTrade/Common/Services/Pdf/LegacyDepositPdfRenderer.cs:242`, `:256-261`).
- El depósito no guarda quién lo editó: solo `UpdatedAt` (`B/Wms.Domain/Entities/Warehouse/WarehouseStorage.cs:88`). No tiene ningún `CreatedById`.
- **Dónde nace un depósito** (`WarehouseStorage.CreateForStorage`, `WarehouseStorage.cs:114`): el registro de Báscula (`B/Wms.Application/Weighbridge/Commands/Storage/Initiate/InitiateStorageWeighingHandler.cs:333-339`, con `currentUserId` en `:171`; `POST weighbridge/storage/register` delega en él, `RegisterStorageEntryHandler.cs:95`); la corrección de una entrada que la pasa a otro documento (`B/Wms.Application/Weighbridge/Common/Services/EntryCorrectionService.cs:954-961`, Báscula o CE); y la recepción directa de Bodega (`B/Wms.Application/Warehouse/Commands/Reception/CreateReceptionWithoutWeighbridgeCommandHandler.cs:141-145`). El importador del legacy no usa esa fábrica y sus depósitos no tienen registros de ingreso.
- El usuario autenticado se lee con `CurrentUser.RequiredId(httpContextAccessor)` (`B/Wms.Application/Common/Identity/CurrentUser.cs:12-13`) o `User.GetRequiredUserId()`.
- **Comandos de CE que guardan un cambio del depósito** (todos con `ForeignTradeAccess`, Admin y CE, salvo donde se dice): datos principales (`UpdateDepositMainData`, `PUT foreign-trade/warehouse-storages/{id}/main-data`, `B/Wms.Api/Controllers/v1/ForeignTradeController.cs:328`); fecha de ingreso (`CorrectDepositEntryDate`, `PATCH warehouse-storages/{id}/entry-date`, política `DepositEntryDateAccess` con Admin, Báscula y CE, `B/Wms.Api/Controllers/v1/DepositEntryDateController.cs:16`, `:28`; en el frontend solo la llama «Datos principales» de CE, `F/features/foreign-trade/components/DepositMainDataStage.vue:314-328`); «Editar ingreso» (`CorrectEntryByForeignTrade`, `PUT foreign-trade/entries/{entryId}`, `B/Wms.Api/Controllers/v1/EntryCorrectionController.cs:86-87`, que usa el servicio único con `EntryCorrectionActor.ForeignTrade`, `B/Wms.Application/ForeignTrade/Commands/CorrectEntry/CorrectEntryByForeignTradeHandler.cs:29-30`); «Queda en el vehículo» (`SetEntryStaysOnVehicle`, `ForeignTradeController.cs:453`); unidades de carga (`CorrectCargoUnit`, `:486`; `SetCargoUnitBreakdown`, `B/Wms.Api/Controllers/v1/DepositCompletionController.cs:79`); lista de empaque (`AssociatePackingListItems`, `POST foreign-trade/deposits/{id}/entries/{entryId}/packing-list-items`, `B/Wms.Api/Controllers/v1/PackingListsController.cs:154`); productos (`AddDepositProduct` `:510`, `UpdateDepositProduct` `:538`, `RemoveDepositProduct` `:568`, `ChangeDepositLineProduct` `DepositCompletionController.cs:53`); amparados (`UpdateCoveredQuantities`, `:342`); levantes (`RegisterImportRelease` `:164`, `UpdateImportRelease` `:196`, `WithdrawImportRelease` `B/Wms.Api/Controllers/v1/ImportReleaseActionsController.cs:32`); confirmación (`ConfirmStorageDeposit`, `:352`); prórroga (`RegisterStorageExtension`, `POST foreign-trade/imports/{id}/extension`, `B/Wms.Api/Controllers/v1/AbandonmentController.cs:33`); validación con plantilla (`ValidateDeposit`, `:136`, que agrega observaciones; ninguna pantalla la llama hoy); planilla (`UpdateShippingFormNumber`, `:371`). Anular es `CancelWarehouseStorage` (`:404`). `UpdateNationalizationStatus` es una carpeta vacía (`B/Wms.Application/ForeignTrade/Commands/UpdateNationalizationStatus/`): el interruptor lo crea f05.

### 1.2. Planilla de envío (RQ-223)

- Es del depósito: `WarehouseStorage.ShippingFormNumber` (`WarehouseStorage.cs:43`; EF `HasMaxLength(255)`, `B/Wms.Infrastructure/Persistence/Configurations/Warehouse/WarehouseStorageConfiguration.cs:30`). `UpdateShippingFormNumber` (`WarehouseStorage.cs:556-575`): editable en Borrador, Confirmado y Cerrado; en Anulado, 400 «No se puede editar la planilla de envío de un depósito anulado.»; vacío = null; más de 100 caracteres, 400 «El número de planilla no puede exceder 100 caracteres.»; recorta espacios. Pruebas: `B/Wms.Tests/Domain/Warehouse/WarehouseStorageShippingFormTests.cs`.
- **CE:** `PATCH foreign-trade/warehouse-storages/{id}/shipping-form-number` (`ForeignTradeController.cs:371-382`, petición `:921`; comando en `B/Wms.Application/ForeignTrade/Commands/UpdateShippingFormNumber/`). En la pantalla: «Acciones › Planilla de envío» (`F/features/foreign-trade/components/DepositDetailHeader.vue:76`), su texto en el encabezado (`:167`) y el diálogo (`F/features/foreign-trade/components/DepositStageDetail.vue:169-180`, `:252`, `:357-370`); servicio `F/features/foreign-trade/services/deposit.http.ts:55-57`, `deposit.source.ts:52`; contrato `F/features/foreign-trade/contracts/deposit-misc.ts:54-57`, `:105`; el detalle lo trae en `F/features/foreign-trade/contracts/deposit.ts:152` (backend: `ImportDepositDetailDto.cs:28`, `ExportDepositDetailDto.cs:33`, `InspectionDepositDetailDto.cs:33`, llenos en `GetImportDepositDetailHandler.cs:234`, `GetExportDepositDetailHandler.cs:154`, `GetInspectionDepositDetailHandler.cs:151`).
- **Báscula:** su pantalla ya no la pide, pero los dos requests la aceptan opcional (`B/Wms.Application/Weighbridge/Common/Dtos/Requests/InitiateStorageWeighingRequest.cs:39`, `RegisterStorageEntryRequest.cs:41`), pasan por los comandos (`InitiateStorageWeighingCommand.cs:51`, `RegisterStorageEntryCommand.cs:49`; `B/Wms.Api/Controllers/v1/WeighbridgeController.cs:212`, `:276`) y la guardan en el depósito al crearlo (`InitiateStorageWeighingHandler.cs:338`). El tipo del frontend la declara sin usarla (`F/features/weighbridge/types/requests.ts:126`). Pruebas que la nombran: `B/Wms.Tests/Weighbridge/RegisterStorageEntryValidatorTests.cs:47`, `InitiateStorageWeighingValidatorTests.cs:42`.
- **Diario de ingresos:** una fila por camión, con la planilla del depósito repetida: entrada `DailyIncomingDepositInput.ShippingFormNumber` (`B/Wms.Application/Warehouse/Common/Services/DailyIncomingGoodsReportBuilder.cs:46`), DTO del depósito (`:122`; `B/Wms.Application/Warehouse/Common/DTOs/DailyIncomingDepositDto.cs:20`), consulta (`B/Wms.Application/Warehouse/Queries/GetDailyIncomingGoodsReport/GetDailyIncomingGoodsReportHandler.cs:85`), PDF (columna `B/Wms.Application/Warehouse/Common/Services/DailyIncomingGoodsPdfService.cs:167`, encabezado `:183`, celda `:203`), Excel (`F/features/reports/utils/daily-incoming-goods-excel.ts:21`, `:58`, `:95`), tipo (`F/features/reports/types/daily-incoming-goods.ts:42`) y pantalla, que la pinta en el encabezado del grupo (`F/pages/reports/daily-incoming-goods.vue:325-326`). El camión (`B/Wms.Application/Warehouse/Common/DTOs/DailyIncomingTruckDto.cs`) no la tiene.
- **Etapa Entradas:** `F/features/foreign-trade/components/DepositEntriesStage.vue` (tabla de camiones con acciones en el ⋮, `:82-100`); la fila viene de `GET foreign-trade/warehouse-storages/{id}/entries` (`ForeignTradeController.cs:435`; `B/Wms.Application/ForeignTrade/Common/Services/DepositStorageEntryReader.cs:94-136`). `CanEdit` = entrada no anulada y depósito no anulado (`:41-42`). Contrato `F/features/foreign-trade/contracts/deposit-entry.ts:83-102`.
- El importador del legacy no importa la planilla (plan maestro §7).

### 1.3. Banda de inspección (RQ-221)

| Lugar | Hoy | Cita |
| --- | --- | --- |
| Etiqueta y tarjeta, formato legacy; banda del PDF v2 del depósito (vía `DepositPdfRules.Band`) | `InspectionText = "INSPECCION ADUANERA"` | `B/Wms.Application/ForeignTrade/Common/Services/Pdf/LabelStatus.cs:29`; `DepositPdfRules.cs:37-45` |
| Etiqueta, tarjeta y PDF del depósito, formato v2 | `BandText`: «INSPECCIÓN ADUANERA» | `B/Wms.Application/ForeignTrade/Common/Services/Pdf/V2/V2LabelRenderer.cs:94`; lo usa `V2DepositPdfRenderer.cs:118-123` |
| Ficha del QR | «Inspección aduanera» | `F/features/warehouse/utils/deposit-sheet-display.ts:16` |
| PDF del depósito, formato legacy | No lleva banda | `LegacyDepositPdfRenderer.cs` |

La convención vigente: el v2 lleva tildes y el legacy no (`V2LabelRenderer.cs:85-87`; D8 y D15 de los formatos v2). Pruebas que fijan el texto: `B/Wms.Tests/ForeignTrade/PdfV2DocumentTests.cs:38`, `PdfV2LabelTests.cs:89`, `PdfDataRulesTests.cs:25`.

### 1.4. «Ampara» de la etiqueta de inspección (RQ-222)

- Inspección y exportación imprimen «Ampara» = `ReceivedQuantity` de cada producto (`ReceivedAmpara`, `B/Wms.Application/ForeignTrade/Common/Services/LabelGenerationService.cs:446-450`; inspección en `:190`, `:262`) y «Saldo» = `CurrentStock` (`B/Wms.Application/ForeignTrade/Common/Services/Pdf/LabelAmparaTable.cs:21-34`); sin productos, la fila «N/A» con 0 (`:23-24`).
- CE agrega productos al corregir el ingreso de inspección (`EntryCorrectionService.cs:172`, `:208`, según `A/` §2.4 b). `WarehouseStorageProduct` sube `ReceivedQuantity` y `CurrentStock` con la diferencia de lo declarado (`B/Wms.Domain/Entities/Warehouse/WarehouseStorageProduct.cs:145-170`) y con la recepción (`:225-235`).
- **Sin verificar (S12):** si, cuando Bodega ya recibió, agregar o cambiar productos en el ingreso deja «Ampara» y «Saldo» coherentes (sin contar dos veces ni quedar en cero).

### 1.5. CE › Salidas (RQ-220, RQ-224, RQ-225)

- **Lista:** `F/features/exits/components/ExitListTable.vue`, la usa solo `F/pages/foreign-trade/exits/index.vue:102`. «Estado» es una columna con filtro (`ExitListTable.vue:92-100`) y su etiqueta lleva el tooltip de lo que falta y, en la cancelada, la fecha y el motivo (`:82-90`, `:168-176`; `F/features/exits/utils/exit-display.ts:144`). La página lee `?estado=borrador|confirmada` (`index.vue:37-39`) y lo pasa como `statusFilter` (`ExitListTable.vue:44-64`); hoy ninguna pantalla enlaza Salidas con `?estado=` (el tablero de CE salió con `DEC-089`). Estados: Borrador, Confirmada, Completada y Cancelada (`exit-display.ts:30-35`). El API `GET exits` (`B/Wms.Api/Controllers/v1/ExitsController.cs:27-36`, `ExitAccess`: Admin, CE, Bodega y Báscula, `B/Wms.Domain/Security/WmsPolicyRoles.cs:169-172`) filtra por columna (`B/Wms.Application/Exits/Queries/GetExitsQuery.cs:14-37`) y no trae conteos. Bodega usa la misma lista en `F/pages/warehouse/exits/index.vue:48` e `history.vue:57`, y CE en `F/features/foreign-trade/components/DepositExitsStage.vue:54`.
- **Patrón de las pestañas:** `F/features/foreign-trade/components/DepositListTable.vue:46-71` (Borrador por omisión y `?estado=` en la URL), sin contadores; los contadores con endpoint propio, como Facturas (`useInvoiceReceivableCounts`, `F/features/billing/composables/invoice.queries.ts:61-66`).
- **Precarga:** al marcar el primer tiquete se busca el vehículo de su placa (`F/features/exits/components/ExitForm.vue:163-174`); conductor y empresa empiezan vacíos (`F/features/exits/utils/exit-form.ts:93-94`). `GET exits/entry-tickets` (`ExitsController.cs:144-150`; `B/Wms.Application/Exits/Queries/ExitQueries.cs:140-180`; DTO `B/Wms.Application/Exits/Common/ExitDtos.cs:189-196`; contrato `F/features/exits/contracts/exit.ts:182-186`) no trae conductor ni empresa. Los datos existen: `EntryLog.DriverId` (`B/Wms.Domain/Entities/Logistics/EntryLog.cs:14`) y `WarehouseStorageEntry.CarrierCompanyId` (`B/Wms.Domain/Entities/Warehouse/WarehouseStorageEntry.cs:28`). Los selectores de conductor y empresa son `AppSearchSelect` con «+» en `F/features/exits/components/ExitTransportSection.vue:37-38`, `:111-130`.
- **Ciudad:** `AppSearchSelect` sin «+» (`ExitForm.vue:436-446`). Crear una ciudad es `POST administration/cities` con `ConfigurationAccess` (Admin, CE y Facturación; `B/Wms.Api/Controllers/v1/CitiesController.cs:43-44`; `WmsPolicyRoles.cs:122`). El formulario de Configuración › Ciudades: Nombre (35), País (3, «COL»), Departamento (20), Días de tránsito (0 a 99) y «Destino de abandono» (`F/pages/admin/cities/index.vue:101-104`, `:120-135`, `:191-225`), con `useCreateCityMutation`.

## 2. Decisiones

### 2.1. Respuestas del usuario (ronda del 2026-12-21)

| # | Decisión | Palabras del usuario |
| --- | --- | --- |
| D1 | **El responsable se escribe con una llamada explícita en cada handler.** Método del dominio `WarehouseStorage.RecordForeignTradeEdit(Guid userId)`, que cada comando de CE de D7 llama antes de su `SaveChanges`, en el mismo guardado; una prueba de integración por endpoint. f05 lo llama igual en sus comandos nuevos | «Llamada en cada handler (Recomendada)» |
| D2 | **Anular el depósito no cambia el responsable.** Rige la lista cerrada de AF-233 | «No lo cambia (Recomendada)» |
| D3 | **La planilla por entrada se registra en la fila.** La tabla de la etapa Entradas suma la columna «Planilla» y el ⋮ de la fila la acción «Planilla de envío», que abre el diálogo pequeño de hoy, con un endpoint propio (C12-F04-01). No pasa por «Editar ingreso» ni recalcula nada | «Columna y acción en la fila (Recomendada)» |
| D4 | **CE › Salidas abre en Borrador**, como los depósitos, y guarda la pestaña en `?estado=borrador|confirmada|completada|cancelada` | «Borrador, como depósitos (Recomendada)» |
| D5 | **Los contadores salen de un endpoint propio con los filtros de la lista**: `GET exits/status-counts` recibe los mismos filtros de columna (sin el de estado) y devuelve el total por estado; el contador coincide con lo que muestra cada pestaña | «Endpoint con los filtros (Recomendada)» |

### 2.2. Responsable del PDF (RQ-219, M-209)

| # | Decisión | Fuente |
| --- | --- | --- |
| D6 | **Columna `ResponsibleUserId`** (`Guid?`, FK a los usuarios con `OnDelete(Restrict)`, índice) en `warehouse_storages`, con su navegación `ResponsibleUser`. `RecordForeignTradeEdit(userId)` la pone y toca `UpdatedAt`. Al crear el depósito, `CreateForStorage` recibe el usuario que lo registra y la llena | M-209; D1 |
| D7 | **Lo escriben, con el usuario del token** (Admin o CE, `ForeignTradeAccess`), estos comandos y solo estos: `UpdateDepositMainData`, `CorrectDepositEntryDate`, `CorrectEntryByForeignTrade` (dentro de `EntryCorrectionService` solo con `EntryCorrectionActor.ForeignTrade`; si la entrada pasa a otro depósito, en los dos), `SetEntryStaysOnVehicle`, `CorrectCargoUnit`, `SetCargoUnitBreakdown`, `AssociatePackingListItems`, `AddDepositProduct`, `UpdateDepositProduct`, `RemoveDepositProduct`, `ChangeDepositLineProduct`, `UpdateCoveredQuantities`, `RegisterImportRelease`, `UpdateImportRelease`, `WithdrawImportRelease`, `ConfirmStorageDeposit`, `RegisterStorageExtension`, `ValidateDeposit` y el comando nuevo de la planilla (C12-F04-01). Un comando que responde sin cambios (por ejemplo, la misma planilla) no lo escribe | RQ-219; AF-233 (datos principales, entradas, productos, amparados, levantes, confirmación, prórroga, planilla); M-209 |
| D8 | **No lo tocan:** anular (D2); las correcciones de Báscula (`PUT weighbridge/entries/{entryId}` con `EntryCorrectionActor.Scale`, repesar, modificar pesaje, anular pesaje), Vigilancia, las recepciones de Bodega, las salidas y guías, Facturación (asignar cliente y tipo, facturas) y los procesos en segundo plano. `CorrectDepositEntryDate` lo escribe siempre: su única pantalla es «Datos principales» de CE | RQ-219 (tercer criterio); M-209 |
| D9 | **Al crear el depósito** la llenan el registro de Báscula (`currentUserId`), la corrección que lo crea al pasar una entrada a otro documento (el usuario de la corrección, Báscula o CE) y la recepción directa de Bodega (su usuario: es quien lo registró). El importador del legacy la deja vacía | M-209 («Báscula al crear el depósito»); RQ-219 (segundo criterio) |
| D10 | **El PDF solo lee la columna**, en los dos formatos: «Responsable» con sus iniciales y «RECIBIDO POR» con su nombre e identificación, con la regla de iniciales de hoy. **Sin dato** (depósitos anteriores al despliegue o migrados), cae en lo de hoy: quien autorizó en Vigilancia el primer ingreso, ahora ordenado por `DateTimeEntry` para que sea siempre el mismo. No depende de la auditoría. Sin relleno (S9) | M-209; S9; plan maestro §3.3 fila 3 |
| D11 | **Mecanismo para f05:** f05 llama `RecordForeignTradeEdit` en sus comandos de CE (números de levante e interruptor «Nacionalizado») con el mismo patrón y su prueba de integración. El método y la lista de D7 quedan documentados en el comentario del método | Prompt del planificador, punto 1; D1 |

### 2.3. Planilla de envío (RQ-223, AF-236)

| # | Decisión | Fuente |
| --- | --- | --- |
| D12 | **Columna `ShippingFormNumber`** (`string?`, 100) en `warehouse_storage_entries`. Método `WarehouseStorageEntry.UpdateShippingFormNumber(string?, WarehouseStorageStatus)` con las reglas de hoy: entrada anulada → 400 «No se puede editar la planilla de envío de una entrada anulada.»; depósito anulado → 400 «No se puede editar la planilla de envío de un depósito anulado.»; vacío o espacios = null; recorta; más de 100 → 400 «El número de planilla no puede exceder 100 caracteres.». Editable en Borrador, Confirmado y Cerrado, con guías emitidas | AF-236; reglas de `WarehouseStorage.cs:556-575` |
| D13 | **CE la registra en la fila** (D3) con C12-F04-01; la fila de Entradas trae `shippingFormNumber` (C12-F04-03). La acción sale si `canEdit` (entrada y depósito no anulados, la regla de hoy) | D3; `DepositStorageEntryReader.cs:41-42` |
| D14 | **Sale la planilla del depósito de la interfaz y del API:** «Acciones › Planilla de envío» y su texto del encabezado; el diálogo del depósito pasa a la fila; se retira `PATCH foreign-trade/warehouse-storages/{id}/shipping-form-number` (404, C12-F04-02) con su comando, su método del dominio y sus pruebas; los tres detalles dejan de traer `shippingFormNumber` (C12-F04-04). **La columna `warehouse_storages.shipping_form_number` se conserva** sin uso: no se borra ni se copia (S10) | AF-236; RQ-223 (segundo criterio); S10; Q1 de §12 |
| D15 | **Báscula deja de recibirla:** sale `ShippingFormNumber` de `InitiateStorageWeighingRequest`, `RegisterStorageEntryRequest`, sus comandos, el controlador y el parámetro `shippingFormNumber` de `CreateForStorage`, y del tipo del frontend (`requests.ts:126`). Un cliente viejo que la mande no recibe error: el campo desconocido se ignora | AF-236 («Báscula no la captura»); prompt del planificador, punto 2 |
| D16 | **El Diario de ingresos toma la planilla de cada entrada:** el camión (`DailyIncomingTruckDto`) suma `ShippingFormNumber`; el grupo del depósito deja de traerla. PDF y Excel la ponen en la fila del camión, en la columna de hoy; la pantalla la muestra como columna de la tabla de camiones y la quita del encabezado del grupo. Sin respaldo en la del depósito (S10). Los pesos siguen: los quita f06 (RQ-246) | RQ-223 (tercer criterio); S10; plan maestro §2.1 |
| D17 | **El cuarto criterio de RQ-223 no se construye** (tras la migración, las entradas no muestran la planilla que tenía el depósito) | S10; Q1 de §12 |

### 2.4. Etiqueta y banda (RQ-221, RQ-222)

| # | Decisión | Fuente |
| --- | --- | --- |
| D18 | **Banda:** legacy «INSPECCION FISICA» (`LabelStatusRules.InspectionText`; sin tildes, como todos los textos del legacy); v2 «INSPECCIÓN FÍSICA» (`V2LabelRenderer.BandText`); con eso cambian la etiqueta, la tarjeta por vehículo y el PDF v2 del depósito. Naranja sin cambio. El PDF legacy del depósito sigue sin banda (nunca la tuvo). La ficha del QR dice «Inspección física» | RQ-221; AF-237; `DEC-060` enmendada por `DEC-126`; convención v2/legacy (`V2LabelRenderer.cs:85-87`) |
| D19 | **S12 antes de corregir (BE-1):** una prueba de integración con un depósito de inspección registrado sin productos, recibido por Bodega, al que CE agrega después productos con cantidades por «Editar ingreso»; se imprime la etiqueta (v2 y legacy) y se espera «Ampara» = lo agregado y «Saldo» = el stock del producto, sin contar dos veces lo recibido. Se anota el resultado en §14. **Si sale así, RQ-222 no lleva cambio de código** y la prueba queda como regresión. **Si no, el agente se detiene y pregunta** con la causa encontrada, antes de corregir | S12; `A/` §7.3; AF-235 |
| D20 | **Sin productos la etiqueta sigue como hoy** (fila «N/A» con 0). No se crea etapa Amparados en inspección (AF-87 no cambia) | RQ-222 (tercer criterio); AF-235 |

### 2.5. Salidas (RQ-220, RQ-224, RQ-225)

| # | Decisión | Fuente |
| --- | --- | --- |
| D21 | **Pestañas** Borrador, Confirmada, Completada y Cancelada en la barra de la tabla (slot `toolbar`), con su contador en un `Badge`, como Facturas; sale la columna «Estado» y su filtro. El tooltip que tenía la etiqueta del estado (lo que falta; en la cancelada, fecha y motivo) pasa a un `AppAlertIcon` junto al número de la salida (en la cancelada, `danger`). El Excel «Salidas» exporta la pestaña abierta con sus filtros y conserva la columna «Estado» | RQ-224; AF-238; PI-02, PI-03, PI-04; D4, D5 |
| D22 | **`?estado=`**: `borrador`, `confirmada`, `completada` y `cancelada`; uno desconocido o ninguno abre Borrador (D4). Cambiar de pestaña reescribe `?estado=` como `DepositListTable`. La página deja de pasar `statusFilter`: la tabla lee la URL | RQ-224 (segundo criterio); D4 |
| D23 | **Contadores** (D5): `GET exits/status-counts` con los mismos filtros de `GET exits` salvo `status`, y la misma política (`ExitAccess`). Se piden de nuevo al cambiar un filtro y tras cada acción que cambia una salida (se invalida el prefijo de salidas). La lista de Bodega y la etapa Salidas del depósito no cambian | D5; PI-03 |
| D24 | **Precarga:** `GET exits/entry-tickets` suma `driverId`, `driverName`, `carrierCompanyId` y `carrierCompanyName` del ingreso de cada tiquete (aditivo). Al marcar el primer tiquete (la regla de hoy del vehículo, `before === 0`), el formulario pone el vehículo de su placa, el conductor y la empresa; si el tiquete no trae alguno, ese campo no se toca. Los tres se pueden cambiar. Es un llenado, no una sugerencia: `DEC-126` precisa PI-34 para la salida | RQ-220; AF-234; `DEC-118` precisada por `DEC-126` |
| D25 | **Alta rápida de ciudad:** el selector de ciudad suma el «+» (`quick-create` de `AppSearchSelect`), que abre un modal pequeño con los campos de Configuración › Ciudades (Nombre, País, Departamento, Días de tránsito, Destino de abandono), con el texto buscado en Nombre; crea con `POST administration/cities` y deja la ciudad elegida. Los campos se sacan a un componente compartido (`CityFormFields.vue`) que usan la página de Ciudades y el modal (PI-32). Sin cambio de permisos: Admin y CE, los roles de la salida, tienen `ConfigurationAccess` | RQ-225; PI-22, PI-32; `DEC-005` |

### 2.6. Generales

| # | Decisión | Fuente |
| --- | --- | --- |
| D26 | **Sin cambios de permisos.** Los endpoints nuevos usan políticas que ya existen (`ForeignTradeAccess`, `ExitAccess`) | `DEC-005`, `DEC-030` |
| D27 | **Sin textos de auditoría ni códigos internos** en lo nuevo (PI-21; plan maestro §5.5) | `AF-319`; PI-21 |
| D28 | **Importador del legacy:** no cambia; no importa la planilla y el responsable queda vacío en los migrados (D9, D10) | Plan maestro §7 |
| D29 | **Lo que deja f04 a otros frentes:** f05 parte de la columna y el método del responsable (D11), del texto de la banda de inspección y de la ficha con «Inspección física», y del encabezado sin planilla; f05 cambia la banda de importación, el estado de dos valores, «Nacionalizado» y `PATIO-V`. f06 parte del Diario con la planilla por fila y quita los pesos (RQ-246). f07 agrega el cobro por depósito en `ExitConfirmDialog.vue`, que f04 no toca. f09 saca las dos acciones visibles en `useExitActions.ts` (que f04 no toca; las acciones de la fila no cambian) y «Confirmar» del encabezado (f04 solo quita la planilla de «Acciones») | Plan maestro §2.1 |

### 2.7. Patrones de interfaz por pantalla

| Pantalla | Reglas que aplica | Excepciones |
| --- | --- | --- |
| CE › detalle › encabezado | PI-09 (sin la acción de la planilla), PI-20 | Ninguna |
| CE › detalle › Entradas | PI-04 (columna «Planilla» con «—» sin dato), PI-08, PI-10 (la acción en el ⋮ de la fila), PI-20 (diálogo de una línea con la placa en el encabezado), PI-21 | Ninguna |
| Ficha del QR | PI-21 | Ninguna |
| Reportes › Diario de ingresos | PI-04, PI-30 | Ninguna |
| CE › Salidas (lista) | PI-01, PI-02, PI-03 (pestañas con contador), PI-04 (sin «Estado», el detalle en `AppAlertIcon`), PI-06, PI-08, PI-35 | Ninguna |
| CE › Salidas › formulario | PI-22 (alta rápida de ciudad), PI-32 (mismos campos que Ciudades); PI-34 precisada por `DEC-126` para conductor y empresa | Ninguna |

## 3. Contrato

Ampliaciones de §5.1 del plan maestro: `ProblemDetails` en español. Las respuestas van envueltas en `ApiResponse<T>` como hoy.

### 3.1. Índice

| ID | Endpoint | Tipo | Fase |
| --- | --- | --- | --- |
| C12-F04-01 | `PATCH foreign-trade/warehouse-storages/{warehouseStorageId}/entries/{entryId}/shipping-form-number` | nuevo | BE-2 |
| C12-F04-02 | `PATCH foreign-trade/warehouse-storages/{id}/shipping-form-number` | retirado | BE-2 |
| C12-F04-03 | `GET foreign-trade/warehouse-storages/{warehouseStorageId}/entries` | modificado, aditivo | BE-2 |
| C12-F04-04 | `GET foreign-trade/imports/{id}`, `exports/{id}`, `inspections/{id}` | modificado: sale `shippingFormNumber` | BE-2 |
| C12-F04-05 | `POST weighbridge/storage/initiate` y `POST weighbridge/storage/register` | modificado: sale `shippingFormNumber` de la petición | BE-2 |
| C12-F04-06 | `GET reports/daily-incoming-goods` y `GET reports/daily-incoming-goods/pdf` | modificado | BE-2 |
| C12-F04-07 | `GET foreign-trade/{imports|exports|inspections}/{id}/pdf` | comportamiento: responsable | BE-2 |
| C12-F04-08 | Los comandos de CE de D7 | comportamiento: escriben el responsable | BE-2 |
| C12-F04-09 | `GET foreign-trade/{exports|inspections}/{id}/label`, `…/entries/{entryId}/label` y `…/pdf` | comportamiento: banda | BE-1 |
| C12-F04-10 | `GET exits/entry-tickets` | modificado, aditivo | BE-3 |
| C12-F04-11 | `GET exits/status-counts` | nuevo | BE-3 |

`POST administration/cities` no cambia.

### 3.2. Fichas

**C12-F04-01 · PATCH foreign-trade/warehouse-storages/{warehouseStorageId}/entries/{entryId}/shipping-form-number (nuevo)**
- **Política:** `ForeignTradeAccess` (clase del controlador).
- **Qué hace:** guarda la planilla de la entrada (D12) y, si cambió, escribe el responsable (D7) y deja una fila de auditoría genérica (la entidad es `IAuditable`).
- **Petición:**
  ```jsonc
  { "shippingFormNumber": "PL-2026-0001" } // null o "" la borra
  ```
- **Respuesta:**
  ```jsonc
  { "warehouseStorageEntryId": "…", "shippingFormNumber": "PL-2026-0001" }
  ```
- **Errores:**
  - 404 «La entrada no existe.» — la entrada no existe o no es de ese depósito.
  - 400 «No se puede editar la planilla de envío de una entrada anulada.»
  - 400 «No se puede editar la planilla de envío de un depósito anulado.»
  - 400 «El número de planilla no puede exceder 100 caracteres.» (también en el validador).

**C12-F04-02 · PATCH foreign-trade/warehouse-storages/{id}/shipping-form-number (retirado)**
- Responde 404. Se suma a `RetiredDepositEndpointsTests` (`B/Wms.IntegrationTests/ForeignTrade/RetiredDepositEndpointsTests.cs:31`).

**C12-F04-03 · GET foreign-trade/warehouse-storages/{warehouseStorageId}/entries (modificado, aditivo)**
- Cada fila suma `"shippingFormNumber": "PL-2026-0001" | null`. Lo demás sin cambio (`canEdit` decide la acción, D13).

**C12-F04-04 · Detalles de importación, exportación e inspección (modificado)**
- Sale `shippingFormNumber` de `ImportDepositDetailDto`, `ExportDepositDetailDto` e `InspectionDepositDetailDto`. Lo demás sin cambio.

**C12-F04-05 · POST weighbridge/storage/initiate y POST weighbridge/storage/register (modificado)**
- Sale `shippingFormNumber` de la petición. Si un cliente lo manda, se ignora (sin 400). Respuesta y errores sin cambio.

**C12-F04-06 · Diario de ingresos (modificado)**
- **Política:** sin cambio.
- **Respuesta:** cada camión suma `shippingFormNumber`; el depósito deja de traerlo.
  ```jsonc
  {
    "deposits": [{
      "warehouseStorageNumber": "…",
      // sin "shippingFormNumber"
      "trucks": [{ "vehiclePlate": "QAF401", "weighbridgeTicketNumber": "…", "shippingFormNumber": "PL-2026-0001", /* … */ }]
    }]
  }
  ```
- **PDF:** la columna «Planilla envío» toma la del camión.

**C12-F04-07 · PDF del depósito (comportamiento)**
- «Responsable» y «RECIBIDO POR» salen de `ResponsibleUser`; sin dato, de quien autorizó en Vigilancia el primer ingreso por fecha (D10). Sin cambio de ruta ni de forma.

**C12-F04-08 · Comandos de CE (comportamiento)**
- Los de D7 escriben `ResponsibleUserId` con el usuario del token. Sin cambio de forma. Anular (D2) y los de D8, no.

**C12-F04-09 · Etiquetas y PDF de inspección (comportamiento)**
- La banda dice «INSPECCION FISICA» en el legacy y «INSPECCIÓN FÍSICA» en el v2 (D18). «Ampara» según D19 y D20.

**C12-F04-10 · GET exits/entry-tickets (modificado, aditivo)**
- **Política:** `ForeignTradeAccess` (sin cambio).
- **Respuesta (un tiquete):**
  ```jsonc
  {
    "warehouseStorageEntryId": "…", "ticketNumber": "…", "licensePlate": "QAF402", "entryDate": "…",
    "products": [/* … */], "activeExitNumber": null,
    // Nuevos (D24): del ingreso del tiquete; null sin dato
    "driverId": "…", "driverName": "Nombre Apellido",
    "carrierCompanyId": "…", "carrierCompanyName": "Transportes QA"
  }
  ```

**C12-F04-11 · GET exits/status-counts (nuevo)**
- **Política:** `ExitAccess` (la de `GET exits`).
- **Petición:** los mismos parámetros de filtro de `GET exits` (`number`, `createdAtFrom`, `createdAtTo`, `type`, `depositNumber`, `licensePlate`, `guideNumber`, `warehouseStorageId`, `ticketNumber`, `depositOrProduct`, `crew`, `attendedByWarehouse`, `warehouseRecordAtFrom`, `warehouseRecordAtTo`, `missing`, `warehouseLevel`), sin `status`, sin orden ni paginación. Si llega `status`, se ignora.
- **Respuesta:**
  ```jsonc
  { "draft": 3, "confirmed": 5, "completed": 120, "cancelled": 7 }
  ```
- **Errores:** 400 con los mensajes de hoy de los filtros (`ListFilters`), por ejemplo un `type` inválido.
- **Regla:** los filtros se aplican con el mismo código que `GET exits` (se extraen a un método compartido), así el total de cada estado coincide con `pagination.totalCount` de la lista con ese estado.

### 3.3. Esquemas Zod y tipos (frontend)

- `F/features/foreign-trade/contracts/deposit-entry.ts`, en `depositEntryRowSchema`: `shippingFormNumber: z.string().nullable().default(null)`.
- `F/features/foreign-trade/contracts/deposit-misc.ts`: `entryShippingFormNumberResultSchema = z.object({ warehouseStorageEntryId: z.string(), shippingFormNumber: z.string().nullable() })`; la entrada reutiliza `shippingFormNumberSchema` (`:54`); sale `shippingFormNumberResultSchema` del depósito (`:55-57`) si queda sin uso.
- `F/features/foreign-trade/contracts/deposit.ts:152`: sale `shippingFormNumber`.
- `F/features/reports/types/daily-incoming-goods.ts`: el camión suma `shippingFormNumber?: string | null`; sale el del depósito (`:42`).
- `F/features/exits/contracts/exit.ts`, en `entryTicketSchema` (`:182`): `driverId`, `driverName`, `carrierCompanyId`, `carrierCompanyName`, cada uno `z.string().nullable().default(null)`.
- `F/features/exits/contracts/exit.ts`: `exitStatusCountsSchema = z.object({ draft: z.number().int(), confirmed: z.number().int(), completed: z.number().int(), cancelled: z.number().int() })` y su tipo `ExitStatusCounts`.
- `F/features/weighbridge/types/requests.ts:126`: sale `shippingFormNumber`.

## 4. Archivos que se tocan

### 4.1. Backend

| Archivo | Qué | Fase |
| --- | --- | --- |
| `B/Wms.IntegrationTests/ForeignTrade/` (prueba nueva de la etiqueta de inspección) | D19, primero | BE-1 |
| `B/Wms.Application/ForeignTrade/Common/Services/Pdf/LabelStatus.cs:29` | «INSPECCION FISICA» | BE-1 |
| `B/Wms.Application/ForeignTrade/Common/Services/Pdf/V2/V2LabelRenderer.cs:94` | «INSPECCIÓN FÍSICA» | BE-1 |
| `B/Wms.Application/ForeignTrade/Common/Services/DepositPdfRules.cs:37` | Comentario | BE-1 |
| `B/Wms.Tests/ForeignTrade/PdfV2DocumentTests.cs:38`, `PdfV2LabelTests.cs:89`, `PdfDataRulesTests.cs:25` | Textos nuevos | BE-1 |
| `B/Wms.Application/ForeignTrade/Common/Services/LabelGenerationService.cs:446-450` | Solo si D19 lo pide y el usuario lo aprueba | BE-1 |
| `B/Wms.Domain/Entities/Warehouse/WarehouseStorage.cs:43`, `:88`, `:114-140`, `:556-575` | `ResponsibleUserId` y `ResponsibleUser`, `RecordForeignTradeEdit`, parámetro del responsable en `CreateForStorage` (sale `shippingFormNumber`); se borra `UpdateShippingFormNumber` (la propiedad se queda, D14) | BE-2 |
| `B/Wms.Domain/Entities/Warehouse/WarehouseStorageEntry.cs` | `ShippingFormNumber` y `UpdateShippingFormNumber` (D12) | BE-2 |
| `B/Wms.Infrastructure/Persistence/Configurations/Warehouse/WarehouseStorageConfiguration.cs:30-40` y `WarehouseStorageEntryConfiguration.cs` | FK e índice del responsable; `shipping_form_number` de la entrada (100) | BE-2 |
| `B/Wms.Infrastructure/Migrations/<fecha>_AddDepositResponsibleAndEntryShippingForm.cs` | Generada con `dotnet ef` | BE-2 |
| Handlers de D7 (`B/Wms.Application/ForeignTrade/Commands/*/…Handler.cs`, `B/Wms.Application/ForeignTrade/PackingLists/Commands/AssociatePackingListItems/AssociatePackingListItemsCommandHandler.cs`, `B/Wms.Application/Weighbridge/Common/Services/EntryCorrectionService.cs`) | `RecordForeignTradeEdit(userId)` antes del guardado | BE-2 |
| `InitiateStorageWeighingHandler.cs:333-339`, `EntryCorrectionService.cs:954-961`, `CreateReceptionWithoutWeighbridgeCommandHandler.cs:141-145` | Responsable al crear (D9) | BE-2 |
| `B/Wms.Application/ForeignTrade/Common/Services/DepositPdfService.cs:155-163`, `:247-250` y su consulta | Lee `ResponsibleUser` (con `Include`); respaldo de D10 | BE-2 |
| `B/Wms.Application/ForeignTrade/Commands/UpdateEntryShippingFormNumber/` (nuevo: comando, validador, handler) y `ForeignTradeController.cs` (ruta nueva) | C12-F04-01 | BE-2 |
| `B/Wms.Application/ForeignTrade/Commands/UpdateShippingFormNumber/` (se borra con `rm`), `ForeignTradeController.cs:371-382`, `:921` | C12-F04-02 | BE-2 |
| `B/Wms.Tests/Domain/Warehouse/WarehouseStorageShippingFormTests.cs` | Se reescribe para la entrada (`WarehouseStorageEntryShippingFormTests`) | BE-2 |
| `DepositStorageEntryReader.cs:94-136` y su DTO | `ShippingFormNumber` (C12-F04-03) | BE-2 |
| `ImportDepositDetailDto.cs:28`, `ExportDepositDetailDto.cs:33`, `InspectionDepositDetailDto.cs:33` y sus handlers (`:234`, `:154`, `:151`) | Sale el campo (C12-F04-04) | BE-2 |
| `InitiateStorageWeighingRequest.cs:39`, `RegisterStorageEntryRequest.cs:41`, `InitiateStorageWeighingCommand.cs:51`, `RegisterStorageEntryCommand.cs:49`, `RegisterStorageEntryHandler.cs:95`, `InitiateStorageWeighingHandler.cs:338`, `WeighbridgeController.cs:212`, `:276`; `RegisterStorageEntryValidatorTests.cs:47`, `InitiateStorageWeighingValidatorTests.cs:42` | D15 | BE-2 |
| `DailyIncomingGoodsReportBuilder.cs:14-26`, `:46`, `:122`, `:132-147`; `DailyIncomingDepositDto.cs:20`; `DailyIncomingTruckDto.cs`; `GetDailyIncomingGoodsReportHandler.cs:85-90`; `DailyIncomingGoodsPdfService.cs:203` | D16 | BE-2 |
| `B/Wms.Application/Exits/Common/ExitDtos.cs:189-196`; `B/Wms.Application/Exits/Queries/ExitQueries.cs:148-180` | C12-F04-10 | BE-3 |
| `B/Wms.Application/Exits/Queries/GetExitsQuery.cs` (filtros a un método compartido) y `GetExitStatusCountsQuery.cs` (nuevo); `ExitsController.cs` | C12-F04-11 | BE-3 |
| Pruebas de §6 | Nuevas y ajustadas | BE-1 a BE-3 |

### 4.2. Frontend

| Archivo | Qué | Fase |
| --- | --- | --- |
| `F/features/foreign-trade/components/DepositDetailHeader.vue:76`, `:167` y su comentario `:6` | Sin «Planilla de envío» en «Acciones» ni en el encabezado | FE-1 |
| `F/features/foreign-trade/components/DepositStageDetail.vue:169-180`, `:252`, `:357-370` | Sale el diálogo del depósito | FE-1 |
| `F/features/foreign-trade/components/EntryShippingFormDialog.vue` (nuevo) | Diálogo pequeño de la entrada: «Planilla de envío» con la placa en la segunda línea del encabezado, «Número de la planilla» (100) y «Guardar» | FE-1 |
| `F/features/foreign-trade/components/DepositEntriesStage.vue` | Columna «Planilla» (después de «Tiquete»; «—» sin dato) y acción «Planilla de envío» (`pi pi-send`) en el ⋮ si `canEdit` | FE-1 |
| `F/features/foreign-trade/contracts/deposit-entry.ts`, `deposit-misc.ts`, `deposit.ts:152` | §3.3 | FE-1 |
| `F/features/foreign-trade/services/deposit.source.ts:52`, `deposit.http.ts:55-57` | Firma de `updateEntryShippingFormNumber(warehouseStorageId, entryId, value)` declarada; sale la del depósito. La llamada HTTP la escribe la I | FE-1 |
| `F/features/warehouse/utils/deposit-sheet-display.ts:16` | «Inspección física» | FE-1 |
| `F/features/reports/types/daily-incoming-goods.ts:42`, `F/features/reports/utils/daily-incoming-goods-excel.ts:21`, `:58`, `:95` | Planilla del camión | FE-1 |
| `F/pages/reports/daily-incoming-goods.vue:325-326` y la tabla de camiones | Sale del encabezado del grupo; columna «Planilla» en la fila | FE-1 |
| `F/features/weighbridge/types/requests.ts:126` | Sale el campo (D15) | FE-1 |
| `F/features/exits/components/ExitListTable.vue` | Pestañas con contador (D21, D22), sin «Estado»; `AppAlertIcon` junto al número | FE-2 |
| `F/pages/foreign-trade/exits/index.vue:37-39`, `:102` | Sale `statusFilter` (D22) | FE-2 |
| `F/features/exits/contracts/exit.ts:182-186` y `exitStatusCountsSchema` | §3.3 | FE-2 |
| `F/features/exits/composables/exits.queries.ts` y su fuente | `useExitStatusCounts(query)` declarado con su firma; lo conecta la I | FE-2 |
| `F/features/exits/components/ExitForm.vue:163-174`, `:436-446` | Precarga de conductor y empresa (D24); «+» de la ciudad (D25) | FE-2 |
| `F/features/administration/components/CityFormFields.vue` (nuevo), `CityQuickCreateDialog.vue` (nuevo) y `F/pages/admin/cities/index.vue:191-225` | Campos compartidos y modal (D25) | FE-2 |
| Specs de §6 | Nuevos y ajustados | FE-1, FE-2 |

### 4.3. Docs (fase I)

- `D/planes/sprint-12/f04-comercio-exterior/informe-qa-s12-f04-comercio-exterior-AAAA-MM-DD.md` y `evidencias/`.
- Este plan: registro de ejecución (§14).
- No se tocan el plan maestro, el `README.md` del sprint, `contexto/estado.md` ni `contexto/decisiones.md`: los actualiza la sesión que orquesta al fusionar (no hay decisión nueva: todo es `DEC-126` y `DEC-127`).

## 5. Esquema y migraciones

**`AddDepositResponsibleAndEntryShippingForm`** (BE-2), generada y aplicada en local con `dotnet ef`:

- `warehouse_storages.responsible_user_id` (uuid, nulo), FK a la tabla de usuarios con `ON DELETE RESTRICT`, índice `ix_warehouse_storages_responsible_user_id` (el nombre que genere EF).
- `warehouse_storage_entries.shipping_form_number` (`varchar(100)`, nulo).
- No toca `warehouse_storages.shipping_form_number` (D14) ni datos (S9). Sin semillas.

## 6. Pruebas

| Proyecto | Prueba (nueva o ajustada) | Escenario | Fase |
| --- | --- | --- | --- |
| `Wms.IntegrationTests` | `InspectionLabelAmparaTests.ProductsAddedAfterReception_LabelShowsThemAndStock` (nueva, D19) | Depósito de inspección sin productos → recepción de Bodega → CE agrega dos productos con cantidades por «Editar ingreso» → etiqueta v2 y legacy: «Ampara» = lo agregado, «Saldo» = stock, sin doble conteo. Sin productos: «N/A» y 0 | BE-1 |
| `Wms.Tests` | `PdfV2DocumentTests`, `PdfV2LabelTests`, `PdfDataRulesTests` (ajustadas) | Los textos de D18 | BE-1 |
| `Wms.IntegrationTests` | `VehicleLabelTests`, `ReleaseAndLabelStateTests` (correr) | Sin regresión de las etiquetas | BE-1 |
| `Wms.Tests` | `WarehouseStorageResponsibleTests` (nueva) | `RecordForeignTradeEdit` pone el usuario y `UpdatedAt`; `CreateForStorage` guarda el creador | BE-2 |
| `Wms.Tests` | `DepositPdfResponsibleTests` o la regla pura del respaldo (nueva) | Con responsable → ese usuario; sin él → el primer ingreso por fecha; sin ingresos → vacío | BE-2 |
| `Wms.IntegrationTests` | `DepositResponsibleTests` (nueva) | Un caso por comando de D7 (CE escribe; Admin también); Báscula corrige la entrada → no cambia; anular → no cambia; recepción → no cambia; depósito nuevo de Báscula → el operario de Báscula; PDF v2 y legacy con las iniciales y el nombre del responsable | BE-2 |
| `Wms.Tests` | `WarehouseStorageEntryShippingFormTests` (reescrita desde `WarehouseStorageShippingFormTests`) | Reglas de D12 | BE-2 |
| `Wms.IntegrationTests` | `EntryShippingFormTests` (nueva) | C12-F04-01: 200, borrar, 404, entrada anulada, depósito anulado, 101 caracteres, otro depósito; la fila de C12-F04-03 la trae; escribe el responsable | BE-2 |
| `Wms.IntegrationTests` | `RetiredDepositEndpointsTests` (ajustada) | C12-F04-02 → 404 | BE-2 |
| `Wms.IntegrationTests` | `DepositQueriesTests` o `GetImportDepositDetailHandlerTests` (ajustadas) | Los detalles sin `shippingFormNumber` | BE-2 |
| `Wms.IntegrationTests` y `Wms.Tests` | `EntryPerDocumentTests`, `RegisterStorageEntryValidatorTests`, `InitiateStorageWeighingValidatorTests` (ajustadas) | Registrar sin el campo; con el campo en el JSON, 201 y nada guardado | BE-2 |
| `Wms.Tests` | `DailyIncomingGoodsReportBuilderTests` (ajustada, `:56`) | La planilla por camión; dos camiones con planillas distintas | BE-2 |
| `Wms.IntegrationTests` | `DailyIncomingGoodsTests` (ajustada) | JSON con la planilla por camión; el PDF se genera | BE-2 |
| `Wms.IntegrationTests` | `EntryTicketsEndpointTests` (ajustada) | Conductor y empresa del ingreso; `null` sin dato | BE-3 |
| `Wms.IntegrationTests` | `ExitStatusCountsTests` (nueva) | Conteos por estado; con un filtro (placa o depósito) coinciden con `totalCount` de `GET exits` con ese estado; `status` se ignora; 400 con un `type` inválido; 403 sin `ExitAccess` | BE-3 |
| `Wms.IntegrationTests` | `ExitListReadsTests` (correr) | La lista no cambia | BE-3 |
| Vitest | `FT/components/foreign-trade/DepositDetailHeader.spec.ts` (ajustado) | Sin «Planilla de envío» ni su texto | FE-1 |
| Vitest | `FT/components/foreign-trade/DepositEntriesStage.spec.ts` (ajustado) | Columna «Planilla»; la acción sale con `canEdit` y no en la anulada | FE-1 |
| Vitest | `FT/components/foreign-trade/EntryShippingFormDialog.spec.ts` (nuevo) | Abre con el valor, recorta, máximo 100, emite el guardado | FE-1 |
| Vitest | `FT/unit/reports/daily-incoming-goods-excel.spec.ts` (ajustado) | La planilla por fila | FE-1 |
| Vitest | Spec de `deposit-sheet-display` (nuevo o ajustado) | «Inspección física» | FE-1 |
| Vitest | `FT/components/exits/ExitListTable.spec.ts` (ajustado) | Cuatro pestañas con contador, Borrador por omisión, `?estado=` en los dos sentidos, sin «Estado», `AppAlertIcon` con lo que falta y con la cancelación | FE-2 |
| Vitest | `FT/components/exits/ExitForm.spec.ts`, `FT/unit/exits/exit-form.spec.ts` (ajustados) | Primer tiquete: vehículo, conductor y empresa; sin dato no toca el campo; el segundo tiquete no cambia nada; «+» de la ciudad la deja elegida | FE-2 |
| Vitest | `FT/components/administration/CityQuickCreateDialog.spec.ts` (nuevo) | Campos de Ciudades, nombre con el texto buscado, emite la ciudad creada | FE-2 |
| Vitest | Guardias `FT/unit/guards/` | Siempre | FE-1, FE-2, I |

**Filtros de cada fase (§6.1 y §6.2 del plan maestro):**
- BE-1: `dotnet test Wms.Tests --filter "FullyQualifiedName~PdfV2|FullyQualifiedName~PdfDataRules|FullyQualifiedName~LabelAmpara"` y `dotnet test Wms.IntegrationTests --filter "FullyQualifiedName~InspectionLabelAmpara|FullyQualifiedName~VehicleLabel|FullyQualifiedName~ReleaseAndLabelState|FullyQualifiedName~PdfFormatParameter"`.
- BE-2: `dotnet test Wms.Tests --filter "FullyQualifiedName~Responsible|FullyQualifiedName~ShippingForm|FullyQualifiedName~DailyIncoming|FullyQualifiedName~InitiateStorageWeighing|FullyQualifiedName~RegisterStorageEntry|FullyQualifiedName~Deposit"` y `dotnet test Wms.IntegrationTests --filter "FullyQualifiedName~ForeignTrade|FullyQualifiedName~DailyIncoming|FullyQualifiedName~EntryPerDocument|FullyQualifiedName~EntryCorrection|FullyQualifiedName~PackingList|FullyQualifiedName~Reception"`.
- BE-3: `dotnet test Wms.IntegrationTests --filter "FullyQualifiedName~Exits|FullyQualifiedName~EntryTickets|FullyQualifiedName~ExitStatusCounts"`.
- FE-1: `yarn test test/components/foreign-trade test/unit/reports test/unit/warehouse test/unit/guards`.
- FE-2: `yarn test test/components/exits test/unit/exits test/components/administration test/unit/guards`.
- I: los filtros de las cinco fases, más `yarn typecheck`, `yarn lint` de lo tocado y `yarn build` (cambian contratos compartidos).

## 7. Casos QA

Datos inventados: placas `QAF401` a `QAF412`, documentos `CP-F04-…`, planillas `PL-F04-…`. Ambiente local (`D/procesos/verificacion-local.md`), con Báscula, Bodega, CE, Facturación y Admin. Con `DEPOSIT_PDF_FORMAT` y `LABEL_FORMAT` en `LEGACY` y en `V2` donde se indica.

| ID | Criterio de origen | Precondición | Pasos | Resultado esperado | Verificación |
| --- | --- | --- | --- | --- | --- |
| QA12-F04-001 | `A/` §2.4 f, RQ-219 (1.º); AF-233 | Depósito de importación registrado por Báscula (usuario B) | CE (usuario C) cambia las observaciones en «Datos principales»; descargar el PDF en LEGACY y en V2 | «Responsable» con las iniciales de C y «RECIBIDO POR» con su nombre e identificación, en los dos | Pantalla y API |
| QA12-F04-002 | RQ-219 (1.º) | El de 001 | CE con otro usuario (C2) agrega un levante; Admin confirma otro depósito | El PDF del primero lleva a C2; el del confirmado, a Admin | API |
| QA12-F04-003 | RQ-219 (2.º) | Depósito nuevo registrado por Báscula (B), sin cambios de CE | Descargar el PDF | Lleva a B (no a quien autorizó en Vigilancia) | API |
| QA12-F04-004 | RQ-219 (3.º) | El de 001 con responsable C | Báscula corrige un peso de la entrada; Bodega recibe; Facturación asigna el tipo; CE anula otro depósito | El PDF sigue con C; el del anulado conserva su responsable de antes | API |
| QA12-F04-005 | RQ-219; D10 | Un depósito creado antes de aplicar la migración (o con la columna vacía) | Descargar el PDF | Lleva a quien autorizó en Vigilancia el primer ingreso, como antes | API |
| QA12-F04-006 | `A/` §2.4 f, RQ-220 (1.º); AF-234 | Depósito con dos tiquetes cuyos ingresos tienen conductor y empresa | CE › Nueva salida por tiquete; marcar el primer tiquete | Vehículo, conductor y empresa llenos con los de ese ingreso | Pantalla |
| QA12-F04-007 | RQ-220 (2.º y 4.º) | El de 006 | Cambiar el conductor y la empresa; marcar el segundo tiquete; desmarcar todos y marcar otro | Los cambios se conservan al marcar el segundo; al volver a marcar desde cero se precarga otra vez, como el vehículo | Pantalla |
| QA12-F04-008 | RQ-220 (3.º) | Tiquete cuyo ingreso no tiene conductor | Salida global; marcar ese tiquete primero | El conductor queda vacío; el vehículo y la empresa se llenan | Pantalla |
| QA12-F04-009 | `A/` §2.4 f, RQ-221 (1.º); AF-237 | Depósito de inspección | Imprimir la etiqueta y la tarjeta por vehículo, y el PDF, en LEGACY y en V2 | Banda naranja «INSPECCION FISICA» (legacy) e «INSPECCIÓN FÍSICA» (v2) en las etiquetas y en el PDF v2 | API |
| QA12-F04-010 | RQ-221 (2.º) | El de 009 | Escanear la etiqueta y abrir la ficha del QR | Dice «Inspección física» | Pantalla |
| QA12-F04-011 | `A/` §2.4 f, RQ-222 (1.º); AF-235 | Depósito de inspección registrado sin productos | CE agrega dos productos con cantidades en «Editar ingreso»; imprimir la etiqueta | «Ampara» con esas cantidades y «Saldo» igual al stock de cada producto | API |
| QA12-F04-012 | RQ-222 (2.º) | Inspección sin productos, ya recibida por Bodega | CE agrega los productos; imprimir la etiqueta | «Ampara» y «Saldo» coherentes, sin doble conteo | API |
| QA12-F04-013 | RQ-222 (3.º) | Inspección sin productos | Imprimir la etiqueta | Como hoy: la fila «N/A» con 0 | API |
| QA12-F04-014 | `A/` §2.4 f, RQ-223 (1.º); AF-236 | Depósito con dos camiones | CE › Entradas: «Planilla de envío» del primero `PL-F04-1`, del segundo `PL-F04-2`; corregir la primera; borrarla | La columna «Planilla» muestra cada una; corregir y borrar funcionan; en un camión anulado no sale la acción; por API, 400 con los mensajes de C12-F04-01 | Pantalla y API |
| QA12-F04-015 | RQ-223 (2.º) | Cualquier depósito | Abrir «Acciones» y ver el encabezado | Sin «Planilla de envío» ni su texto; `PATCH …/shipping-form-number` del depósito da 404 | Pantalla y API |
| QA12-F04-016 | RQ-223 (3.º) | Los camiones de 014 con fecha en el rango | Reportes › Diario de ingresos: pantalla, PDF y Excel | Cada fila con la planilla de su camión; el encabezado del grupo ya no la trae | Pantalla y API |
| QA12-F04-017 | AF-236 («Báscula no la captura»); D15 | Báscula | Registrar una entrada; por API, mandar `shippingFormNumber` | Se registra; la planilla no queda en ninguna parte | Pantalla y API |
| QA12-F04-018 | `A/` §2.4 f, RQ-224 (1.º); AF-238 | Salidas en los cuatro estados | CE › Salidas | Abre en Borrador; cuatro pestañas con su contador; sin columna «Estado»; filtrar por placa cambia los contadores y coinciden con las filas de cada pestaña | Pantalla y API |
| QA12-F04-019 | RQ-224 (2.º) | El de 018 | Abrir `/foreign-trade/exits?estado=confirmada`, `?estado=completada`, `?estado=cancelada` y uno inválido | Abre esa pestaña; el inválido, Borrador; cambiar de pestaña cambia `?estado=` | Pantalla |
| QA12-F04-020 | RQ-224; D21 | Una salida en Borrador de Báscula y una cancelada | Ver sus filas | El ícono junto al número dice lo que falta; en la cancelada, la fecha y el motivo | Pantalla |
| QA12-F04-021 | `A/` §2.4 f, RQ-225 (1.º y 2.º) | CE › Nueva salida | En «Ciudad», «+» con un nombre nuevo; completar y guardar | El modal trae los campos de Ciudades con el nombre escrito; la ciudad queda elegida y sale en Configuración › Ciudades | Pantalla |
| QA12-F04-022 | §6.3 del plan maestro | Lo anterior | CE › Salidas y el detalle del depósito a 375 px | Sin desbordes; las pestañas se desplazan | Pantalla |

## 8. Transición de datos

Plan maestro §3.3 filas 2 y 3 y §7: la migración agrega dos columnas vacías. No se copia la planilla del depósito a las entradas (S10, D17) ni se rellena el responsable (S9, D10): los depósitos sin dato caen en quien autorizó en Vigilancia el primer ingreso. Los PDF y etiquetas ya impresos no cambian. Se aplica con el `migrate` del L2.

## 9. Fases

BE-1 y FE-1 empiezan en paralelo cuando f03 esté en `develop`. BE-2 sigue a BE-1 y BE-3 a BE-2; FE-2 sigue a FE-1, cada una en su repo. La I entra cuando cerraron las cinco.

| Fase | Parte | Contenido | Criterio de salida | Estado |
| --- | --- | --- | --- | --- |
| BE-1 | BE | **Primero D19:** la prueba de la etiqueta de inspección sobre el código de `develop`, sin corregir, y su resultado en §14. Si no sale como dice D19, el agente se detiene y pregunta. Después, D18 (banda) con sus pruebas | Verificación anotada; §6.1 con los filtros de BE-1; commit y push | Completada el 2026-12-21 (BE `d83af7e5`) |
| BE-2 | BE | D1, D6 a D17 y la migración: responsable (columna, método, creación, comandos de D7, PDF) y planilla por entrada (C12-F04-01 a 06), con las pruebas de BE-2 | §6.1 con los filtros de BE-2; migración generada y aplicada en local; `has-pending-model-changes` limpio; cada endpoint de §3 con su prueba de integración; commit y push | Completada el 2026-12-21 (BE `a24eee10`) |
| BE-3 | BE | D23 y D24: C12-F04-10 y C12-F04-11, con sus pruebas | §6.1 con los filtros de BE-3; commit y push | Completada el 2026-12-21 (BE `80c0bf3f`) |
| FE-1 | FE | CE › detalle (D3, D13, D14), ficha del QR (D18), Diario de ingresos (D16) y el tipo de Báscula (D15), con los contratos de §3.3 que tocan y sus specs. Sin datos simulados; la llamada HTTP de la planilla, declarada | §6.2; lista de revisión de `patrones-de-interfaz.md` §3 en el encabezado, Entradas, el diálogo, la ficha y el Diario; commit y push | Completada el 2026-12-21 (FE `a00f83e0`) |
| FE-2 | FE | CE › Salidas (D21, D22), contadores declarados (D23), precarga (D24) y alta de ciudad (D25), con sus specs | §6.2; lista de revisión en la lista, el formulario y el modal; commit y push | Completada el 2026-12-21 (FE `97c43a62`) |
| I | BE, FE, docs | Trae `develop` en los dos repos; conecta la planilla de la entrada, los contadores y el contrato nuevo de los tiquetes con el API real; corre los filtros de las cinco fases, `yarn typecheck`, `yarn lint` de lo tocado y `yarn build`; QA12-F04-001 a 022 en el navegador a 1440 px y a 375 px; lista de revisión otra vez; informe de QA con evidencias; se detiene para la QA del usuario. Con su visto bueno: `CHANGELOG.md` `[Unreleased]` en los dos repos y fusión en `develop` con `--no-ff`, después de f03 y con el L1 en staging | Casos en PASA; cifras antes y después; QA del usuario; fusión | Hecha (2026-12-21): QA del usuario aprobada; fusionada en `develop` (BE `82b70eb5`, FE `3e625799`) con el L1 etiquetado sin desplegar, por decisión del usuario |

## 10. Riesgos

| # | Riesgo | Mitigación |
| --- | --- | --- |
| R1 | **Choque con f03** (se fusiona antes). f03 toca la recepción directa (`CreateReceptionWithoutWeighbridgeCommandHandler.cs`), las unidades de carga que usa CE y la ficha (que no cambia) | Cada fase trae `develop` con f03 y confirma las citas de §4. Si f03 cambió la forma de la recepción directa, de `DepositEntriesStage.vue` o de los handlers de unidades de carga, el ejecutor se detiene y pregunta |
| R2 | **Un comando de CE sin la llamada** (D1) | La lista cerrada de D7 y una prueba de integración por comando. f05 suma los suyos con el mismo patrón (D11) |
| R3 | **D19 da otra causa** (S12) | El agente se detiene y pregunta antes de corregir |
| R4 | **Migración y snapshot** con f05 (también cambia `WarehouseStorage`) | f04 se fusiona antes; f05 trae `develop` y genera la suya después (§5.2 del plan maestro). Si `develop` trae una migración nueva antes de BE-2, se regenera con `dotnet ef` |
| R5 | **Contadores que no coinciden** con la pestaña | D23 extrae los filtros a un método que usan la lista y los conteos; `ExitStatusCountsTests` los compara |
| R6 | **Un frontend viejo en caché** durante el despliegue llama al endpoint retirado de la planilla del depósito | Responde 404 con el mensaje genérico; el L2 se despliega con el frontend nuevo en la misma ventana |
| R7 | **El responsable en el respaldo** (D10) cambia para algún depósito viejo con varios ingresos, porque ahora se ordena | Solo pasa si el primer ingreso de la base no era el más antiguo; es el comportamiento que pide RQ-219 para «quien lo registró» |
| R8 | **Los pesos del Diario** siguen hasta f06 | f04 solo cambia la planilla; f06 quita los pesos después (plan maestro §2.1) |

## 11. Fuera de alcance

- La banda de importación, el estado de dos valores, el interruptor «Nacionalizado», los números de levante y `PATIO-V` en la etiqueta, la ficha y el encabezado (f05).
- Los pesos del Diario de ingresos (f06, RQ-246).
- El cobro por depósito en la emisión de la guía (f07, `ExitConfirmDialog.vue`).
- Las dos acciones visibles de Salidas y «Confirmar» del encabezado (f09, RQ-251 y RQ-253).
- La auditoría del responsable y el expediente (f10).
- Copiar la planilla del depósito a las entradas (S10) y rellenar el responsable (S9).
- La banda en el PDF legacy del depósito (D18).
- Corregir datos de staging (M-205 a M-207).

## 12. Prompts por parte

- Backend: `planes/sprint-12/f04-comercio-exterior/prompt-s12-f04-comercio-exterior-backend-2026-12-21.md`.
- Frontend (maquetación): `planes/sprint-12/f04-comercio-exterior/prompt-s12-f04-comercio-exterior-frontend-2026-12-21.md`.
- Integración: `planes/sprint-12/f04-comercio-exterior/prompt-s12-f04-comercio-exterior-integracion-2026-12-21.md`.

**Cómo lanzarlas:** cuando f03 esté en `develop`, una sesión con el prompt de backend («Ejecuta BE-1») y otra con el de frontend («Ejecuta FE-1»), a la vez, cada una en su repo. Al cerrar, una sesión nueva por fase: BE-2 y BE-3 en serie, FE-2. Cuando cierren las cinco, una sesión con el prompt de integración. La fusión espera a que el L1 esté en staging como `v1.0.0-rc.10`.

## 13. Mensajes de commit sugeridos

- BE-1: `feat(comercio-exterior): «INSPECCIÓN FÍSICA» en la banda y verificación del Ampara de inspección (DEC-126, s12-f04, BE-1)`
- BE-2: `feat(comercio-exterior): responsable del PDF y planilla de envío por entrada (DEC-126, s12-f04, BE-2)`
- BE-3: `feat(salidas): conductor y empresa de los tiquetes y contadores por estado (DEC-126, s12-f04, BE-3)`
- FE-1: `feat(comercio-exterior): planilla por entrada, «Inspección física» y planilla en el Diario de ingresos (DEC-126, s12-f04, FE-1)`
- FE-2: `feat(salidas): pestañas por estado, precarga de conductor y empresa y alta rápida de ciudad (DEC-126, s12-f04, FE-2)`
- I (código, si lo hay): `fix(comercio-exterior): integración de f04 (DEC-126, s12-f04, I)`
- I (docs): `docs(sprint-12): informe de QA de f04 «Comercio Exterior»`
- Fusión: `Merge branch 's12/f04-comercio-exterior' into develop`

## 14. Registro de ejecución

| Fase | Estado | Commit | Notas |
| --- | --- | --- | --- |
| BE-1 | Completada el 2026-12-21 | BE `d83af7e5` (rama `s12/f04-comercio-exterior`, desde `develop` `8c16768b`, con f03) | **D19 (S12), sobre el código sin corregir:** `InspectionLabelAmparaTests.ProductsAddedAfterReception_LabelShowsThemAndStock` pasa sin cambios. Inspección registrada sin productos (con primer peso, que la recepción exige), recibida por Bodega sin líneas; CE agrega Granos 12 y Enlatados 7 por «Editar ingreso»: cada línea queda con declarado = recibido = stock (12/12/12 y 7/7/7); la tabla de la etiqueta da «Ampara» 12 y 7 y «Saldo» 12 y 7, sin doble conteo; sin productos, «N/A» con 0. Etiqueta y tarjeta por vehículo de inspección en LEGACY y V2: 200 y PDF. La tabla se arma con las piezas públicas del servicio (`LabelAmparaTable.From` con el Ampara sin levantes) sobre la base, porque el texto del PDF va en glifos. **RQ-222 no lleva cambio de código**; la prueba queda como regresión y `LabelGenerationService.cs` no se tocó. **D18:** `LabelStatus.cs:29` «INSPECCION FISICA», `V2LabelRenderer.cs:94` «INSPECCIÓN FÍSICA», comentario de `DepositPdfRules.cs:37` y las tres pruebas de `Wms.Tests`. Citas de §4.1 de BE-1 confirmadas con grep en `develop` `8c16768b`, sin movimientos. **Cifras** (filtros de §6): `Wms.Tests` 87/87 antes y después; `Wms.IntegrationTests` 13/13 antes de D18 (12 existentes y la nueva) y 13/13 después. `dotnet build Wms.sln` 0 errores; `has-pending-model-changes` limpio; sin migración. |
| BE-2 | Completada el 2026-12-21 | BE `a24eee10` (rama `s12/f04-comercio-exterior`, sobre BE-1 `d83af7e5`; `develop` sin cambios desde `8c16768b`) | **Citas de §4.1 de BE-2** confirmadas con grep antes de tocar código, sin movimientos ni cambios de forma (`WarehouseStorage.cs:43`, `:88`, `:114`, `:556-575`, `InitiateStorageWeighingHandler.cs:171`, `:333-339`, `EntryCorrectionService.cs:954-961`, `CreateReceptionWithoutWeighbridgeCommandHandler.cs:141-145`, `ForeignTradeController.cs:371-382`, `:921`, `DepositPdfService.cs:155-163`, `:247-250` y las de D15 y D16). **Responsable (D1, D6 a D10):** `WarehouseStorage.ResponsibleUserId` y `ResponsibleUser` (FK a `users`, `Restrict`, con índice), `RecordForeignTradeEdit(userId)` y `CreateForStorage(…, responsibleUserId)` (sale `shippingFormNumber`; se borra `UpdateShippingFormNumber` y la propiedad del depósito se queda sin uso, D14). Los 19 comandos de D7 la llaman con el usuario del token (`CurrentUser.RequiredId` o el `UserId` que el controlador ya saca de `GetRequiredUserId()`); `CorrectEntryByForeignTrade` solo con actor CE y en los dos depósitos si la entrada se movió; los que responden sin cambios no escriben (`SetEntryStaysOnVehicle`, la planilla igual). Báscula, la recepción y anular no la tocan (D8). Al crear: el operario de Báscula en `InitiateStorageWeighing` y en el depósito nuevo de `EntryCorrectionService`, el usuario de Bodega en la recepción directa (D9). PDF: `DepositPdfResponsibleRules` (regla pura: el responsable o, sin él, quien autorizó el primer ingreso por fecha; iniciales como antes) con `Include(ResponsibleUser)`, en LEGACY y V2. **Planilla por entrada (D11 a D17):** `WarehouseStorageEntry.ShippingFormNumber` (100) y `UpdateShippingFormNumber` con las reglas de D12; comando `UpdateEntryShippingFormNumber` (validador, 404 «La entrada no existe.» si la entrada no es del depósito, auditoría genérica) en C12-F04-01; se borra `UpdateShippingFormNumber/` con `rm` y su ruta responde 404 (C12-F04-02); la fila de entradas la trae (C12-F04-03); sale de los tres detalles (C12-F04-04) y de las peticiones de Báscula, que ignora el campo si llega (C12-F04-05); el Diario la lleva en el camión y no en el depósito, en pantalla y en el PDF (C12-F04-06). **Migración** `20261221145849_AddDepositResponsibleAndEntryShippingForm` con `dotnet ef`, aplicada en la base local; no copia datos ni borra `warehouse_storages.shipping_form_number` (S9, S10). **DEC-002:** (1) «Datos principales» y «Corregir fecha de ingreso» escriben el responsable en cada guardado aceptado: no hay detección de «sin cambios» en esos comandos; (2) anular el depósito anula sus entradas y D12 revisa primero la entrada, así que por HTTP el depósito anulado responde «…de una entrada anulada.»; el mensaje del depósito anulado lo cubre `WarehouseStorageEntryShippingFormTests`; (3) para probar el PDF sin leer glifos, `DepositPdfService` expone `BuildDepositPdfDataAsync` (los datos) y `GenerateDepositPdfAsync` lo envuelve sin cambio de contrato. **Pruebas nuevas:** `WarehouseStorageEntryShippingFormTests` (reemplaza `WarehouseStorageShippingFormTests`), `WarehouseStorageResponsibleTests`, `DepositPdfResponsibleTests` (Wms.Tests); `DepositResponsibleTests` (un caso por comando de D7, Admin, D8, D9, PDF en los dos formatos y el respaldo) y `EntryShippingFormTests` (Wms.IntegrationTests); ajustadas `RetiredDepositEndpointsTests`, `GetImportDepositDetailHandlerTests`, `EntryPerDocumentTests` (registro con el campo → 201 y nada guardado; detalles de exportación e inspección sin el campo), `DailyIncomingGoodsTests`, `DailyIncomingGoodsReportBuilderTests` y los validadores de Báscula. **Cifras** (filtros de §6.1 de BE-2): `Wms.Tests` 531/531 antes → 544/544 después; `Wms.IntegrationTests` 243/243 antes → 274/274 después. `dotnet build Wms.sln` 0 errores (sin avisos nuevos en lo tocado); `has-pending-model-changes` limpio. |
| BE-3 | Completada el 2026-12-21 | BE `80c0bf3f` (rama `s12/f04-comercio-exterior`, sobre BE-2 `a24eee10`; `develop` sin cambios desde `8c16768b`) | **Citas de §4.1 de BE-3** confirmadas con grep, sin cambios de forma; se movieron de línea `ExitDtos.cs:189-196` (hoy `:193-201`) y `GetExitsQuery.cs:14-37` (hoy `:14-39`); `ExitQueries.cs:140-180` y `ExitsController.cs:144-150` en su lugar. **C12-F04-10 (D24):** `EntryTicketDto` suma `DriverId`, `DriverName` («Nombre Apellido», como `ExitReader`), `CarrierCompanyId` y `CarrierCompanyName`, leídos de `EntryLog.Driver` y `WarehouseStorageEntry.CarrierCompany` del ingreso; `null` sin dato. Política sin cambio. **C12-F04-11 (D23):** `GET exits/status-counts` con `ExitAccess` y `GetExitStatusCountsQuery` (los filtros de la lista sin `status`, que no se enlaza: si llega, se ignora; sin orden ni paginación); responde `{ draft, confirmed, completed, cancelled }` con un `GROUP BY` del estado. Los filtros salen de `GetExitsQueryHandler` a `ExitListFilter` (`Parse` valida en el orden de siempre, con el estado solo para la lista; `Apply` filtra, con el reloj de Bodega), y los dos lo declaran con `IExitListFilters`: la lista no cambia de forma ni de mensajes. **Pruebas:** `ExitStatusCountsTests` (nueva: conteos de un depósito propio con Borrador, Confirmada y Cancelada, y una por tiquete Completada; cada contador igual a `totalCount` de `GET exits` con ese estado por depósito, placa, número de depósito, filtros combinados y sin filtros; `status` ignorado, también uno inválido; 400 con `type` inválido y con el rango de fechas invertido; 200 para Admin, Bodega y Báscula y 403 para Facturación) y `EntryTicketsEndpointTests.ExitEntryTickets_BringDriverAndCarrierOfTheEntry_NullWithoutData` (nueva en la clase que nombra §6). `ExitListReadsTests` y `GoodsExitFlowTests` corren sin cambios. **Cifras** (filtro de §6 de BE-3): `Wms.IntegrationTests` 68/68 antes y 71/71 después (3 nuevas). `Wms.Tests` sin cambios en esta fase: filtro `Exit` 192/192. `dotnet build Wms.sln` 0 errores; `has-pending-model-changes` limpio; sin migración. |
| FE-1 | Completada el 2026-12-21 | FE `a00f83e0` (rama `s12/f04-comercio-exterior`, nueva desde `develop` `aa015fca`, con f03) | **Citas de §4.2 de FE-1** confirmadas con grep en `aa015fca`: ninguna se movió de línea ni cambió de forma (`DepositEntriesStage.vue:82-100`, `DepositDetailHeader.vue:6`, `:76`, `:167`, `DepositStageDetail.vue:169-180`, `:252`, `:357-370`, `deposit.source.ts:52`, `deposit.http.ts:55-57`, `deposit-misc.ts:54-57`, `:105`, `deposit.ts:152`, `deposit-sheet-display.ts:16`, `daily-incoming-goods.ts:42`, `daily-incoming-goods-excel.ts:21`, `:58`, `:95`, `daily-incoming-goods.vue:325-326`, `requests.ts:126`). **Hecho:** Entradas con la columna «Planilla» (después de «Tiquete», «—» sin dato) y «Planilla de envío» (`pi pi-send`) en el ⋮ si `canEdit`, que abre `EntryShippingFormDialog.vue` (nuevo: placa con `VehiclePlateTag` en la segunda línea del encabezado, «Número de la planilla» con 100 y «Guardar»; recorta, vacío = `null`) y guarda con `useForeignTradeMutation` (invalida `['foreign-trade']`); encabezado y detalle sin la planilla (acción, texto, diálogo y su mutación; sale `"shipping"` de `DepositHeaderAction`); contratos de §3.3 (`depositEntryRowSchema.shippingFormNumber`, `entryShippingFormNumberResultSchema`, sale `shippingFormNumberResultSchema` y su tipo, sale `shippingFormNumber` del detalle); ficha del QR «Inspección física»; Diario con la planilla del camión en pantalla (columna «Planilla») y Excel, fuera del encabezado del grupo; sale `shippingFormNumber` de `requests.ts`. **M-202:** `updateEntryShippingFormNumber(warehouseStorageId, entryId, value)` queda en `IDepositSource` y en `deposit.http.ts` responde con `pendingIntegration` (`F/shared/http/pending-integration.ts`, nuevo, 501 «Esta acción se conecta en la integración.»); la I escribe el `PATCH` de C12-F04-01 y borra el archivo si nadie más lo usa. Los fixtures de `FT/fixtures/foreign-trade/` (fuente simulada de los specs) pasan la planilla del depósito a la entrada. Sin cambio de roles ni de menú. **DEC-002 (PI-20):** el diálogo de la entrada no lleva la línea de ayuda «Déjelo vacío para quitarlo.» del diálogo del depósito. **Lista de revisión §3:** encabezado — 8 cumple (PI-09, sin la acción), 17 cumple, resto no aplica; Entradas — 3 cumple (columna sin ancho), 7 cumple (en el ⋮; la tabla pasa de tres), 8 cumple (solo con `canEdit`), 9 cumple (PI-10, en la fila), 17 cumple, 24 cumple (guardias en verde), 5 no aplica a lo nuevo (la placa de la fila sigue como estaba; §2.7 no cita PI-06), resto no aplica; diálogo — 5 cumple (`VehiclePlateTag`), 14 a 17 cumplen (sin tarjetas, sin campos condicionales, sin motivo, sin avisos, contexto en el encabezado), resto no aplica; ficha del QR — 17 cumple (PI-21), resto no aplica; Diario — 3 cumple (una columna en la fila, sale del encabezado), 22 cumple (es-CO sin cambio; el PDF es de BE-2), 5 no aplica (placa como estaba; §2.7 cita PI-04 y PI-30), resto no aplica. **Cifras:** filtro de FE-1 (`test/components/foreign-trade test/unit/reports test/unit/warehouse test/unit/guards`) 43 archivos / 248 pruebas antes → 45 / 261 después, todo en verde (nuevos `EntryShippingFormDialog.spec.ts` y `deposit-sheet-display.spec.ts`; +1 en `DepositDetailHeader`, +3 en `DepositEntriesStage`, +1 en el Excel del Diario); `test/unit/foreign-trade` (fixtures tocados) 9 / 101 antes y después; `yarn typecheck` 0 errores antes y después; `yarn lint` de los 24 archivos tocados 0 errores y 0 avisos antes y después; `yarn build` código 0. Sin navegador: la maquetación no tiene datos (M-202) y el API local estaba abajo; lo pasa la I. |
| FE-2 | Completada el 2026-12-21 | FE `97c43a62` (rama `s12/f04-comercio-exterior`, sobre FE-1 `a00f83e0`; `develop` sin cambios desde `aa015fca`) | **Citas de §4.2 de FE-2** confirmadas con grep: sin cambio de forma; se movieron de línea `ExitForm.vue:163-174` (hoy `:164-175`), `exit.ts:182-186` (hoy `:185-189`) y `exit-form.ts:93-94` (hoy `:95-96`); `ExitListTable.vue:92-100`, `:82-90`, `:168-176`, `:44-64`, `index.vue:37-39`, `:102`, `ExitForm.vue:436-446` y `cities/index.vue:101-104`, `:120-135`, `:191-225` en su lugar. **Hecho:** CE › Salidas con las pestañas Borrador, Confirmada, Completada y Cancelada en el slot `toolbar`, cada una con su contador en un `Badge` (`formatNumber`; el de la pestaña abierta en primario), Borrador por omisión y `?estado=borrador|confirmada|completada|cancelada` en los dos sentidos, como `DepositListTable` (uno desconocido abre Borrador); sale la columna «Estado» y su filtro; lo que falta y, en la cancelada, la fecha y el motivo van en un `AppAlertIcon` junto al número (`danger` en la cancelada; la fila cancelada sigue en rojo tenue); el Excel «Salidas» exporta la pestaña abierta con sus filtros, conserva «Estado» y lleva la pestaña en el título; la página deja de pasar `statusFilter`. Contratos de §3.3: `entryTicketSchema` con `driverId`, `driverName`, `carrierCompanyId` y `carrierCompanyName`; `exitStatusCountsSchema`, `ExitStatusCounts` y `exitStatusCountsQuerySchema` (los filtros de la lista sin estado, orden ni paginación). Precarga: `transportFromTicket` (`exit-form.ts`) llena conductor y empresa con el primer tiquete (`before === 0`), junto al vehículo de su placa; un dato que el tiquete no trae deja el campo como estaba. Ciudad: «+» en el selector (`quick-create`, «Crear ciudad») que abre `CityQuickCreateDialog.vue` (nuevo: «Nueva ciudad», «Crear», el texto buscado en «Nombre») y deja la ciudad elegida; `CityFormFields.vue` (nuevo) con Nombre, País, Departamento, Días de tránsito y Destino de abandono, que usa también Configuración › Ciudades (sin «Activa», que queda en la página); `F/features/administration/utils/city-form.ts` (nuevo) con los valores iniciales y la petición en mayúsculas, compartidos por los dos. **M-202:** `exitSource.statusCounts(query)` queda en `IExitSource` y en `exit.http.ts` responde con `pendingIntegration`; `useExitStatusCounts(query)` (clave `['exits', 'status-counts', query]`, bajo el prefijo que invalidan las mutaciones de salidas) la llama. Sin integrar, la consulta falla sin aviso y las pestañas salen sin contador. La I escribe el `GET exits/status-counts` con `exitStatusCountsSchema` y borra `pending-integration.ts` si nadie más lo usa. Los fixtures de `FT/fixtures/exits/` simulan los contadores, el conductor y la empresa de dos tiquetes y el alta de la ciudad. Sin cambio de roles ni de menú; la lista de Bodega y la etapa Salidas del depósito no cambian; `ExitConfirmDialog.vue` y `useExitActions.ts` sin tocar. **Lista de revisión §3:** lista de Salidas — 1 cumple (pestañas a la izquierda; «Exportar» y «+ Nueva salida» a la derecha), 2 cumple (filtros en la columna; estados en pestañas con contador), 3 cumple (sin «Estado»; anchos automáticos salvo expandir y acciones), 5 cumple (`VehiclePlateTag` en «Placas» con filtro), 6 cumple (el estado lo da la pestaña), 6 bis cumple (`createdAt` descendente), 7 a 12 sin cambio (cumplen; las dos acciones visibles son de f09), 22 cumple (contadores con `formatNumber`), 23 cumple (copia `DepositListTable` y las pestañas de Facturas), 24 cumple (guardias en verde), resto no aplica (25: CE no trabaja en el celular; los 375 px de QA12-F04-022 los pasa la I); formulario — 14 a 17 cumplen (sin tarjetas, campos ni avisos nuevos), 17 bis: excepción de D24 (llenado, no sugerencia; `DEC-126` precisa PI-34 para la salida), 18 cumple (alta en modal), 23 cumple (el «+» como vehículo, conductor y empresa), resto no aplica; modal de la ciudad — 14 a 16 cumplen, 17: la ayuda del país y la línea de «Destino de abandono» se conservan porque D25 y PI-32 piden los mismos campos que Ciudades (`DEC-002`), 18 y 19 cumplen (misma distribución que Ciudades), 22 cumple (`InputNumber` es-CO), 23 cumple (copia `PackagingQuickDialog`), resto no aplica. **Cifras:** filtro de FE-2 (`test/components/exits test/unit/exits test/components/administration test/unit/guards`) 27 archivos / 228 pruebas antes → 28 / 237 después, todo en verde (nuevo `CityQuickCreateDialog.spec.ts`; `ExitListTable.spec.ts` de 8 a 11, con pestañas, contadores con y sin filtro y `?estado=` en los dos sentidos; +2 en `ExitForm.spec.ts`; +1 en `exit-form.spec.ts`); `DepositExitsStage.spec.ts` y `ComponentsGallery.spec.ts` (usan los fixtures tocados) 2 / 7 antes y después; `yarn typecheck` 0 errores antes y después; `yarn lint` de los 19 archivos tocados 0 errores y 0 avisos antes (15 existentes) y después; `yarn build` código 0. Sin navegador: la maquetación no tiene datos (M-202); lo pasa la I. |
| I | Hecha (2026-12-21) | FE `8e15b7e6` (integración), `137496b3` (O-1) y `b593d37e` (O-2) en `s12/f04-comercio-exterior`, sobre FE-2 `97c43a62`; BE sin cambios de código en la I (`80c0bf3f`); CHANGELOG BE `cf52a5e4`, FE `8743ea29`; fusión en `develop` con `--no-ff`: BE `82b70eb5`, FE `3e625799`; informe docs `17817c6`, `00e6164` y `6451e33` | Informe: `informe-qa-s12-f04-comercio-exterior-2026-12-21.md`, con evidencias en `evidencias/`. QA12-F04-001 a 022 en PASA a 1440 y 375 px; lista de revisión sin fallas. **Hecho:** planilla de la entrada, contadores de Salidas y conductor y empresa de los tiquetes contra el API real; `pending-integration.ts` borrado. **O-1** (la planilla se partía en el guion; `whitespace-nowrap` en Entradas y el Diario) y **O-2** (⋮ vacío en la entrada anulada; `AppRowActions.vue`, compartido, ya no muestra el botón sin acciones visibles, PI-09), corregidas a pedido del usuario. O-3 queda como nota (no hay forma de crear un ingreso sin conductor en la app). **Compuertas de la I:** `dotnet build` sin errores; `Wms.Tests` 780 / 780 e `Wms.IntegrationTests` 339 / 339 con los filtros de las tres fases BE; migraciones aplicadas en local y `has-pending-model-changes` limpio; filtros de FE-1 y FE-2 548 / 548; `yarn typecheck` 0; `eslint` de lo tocado 0; `yarn build` código 0. Tras O-2, `yarn test` completo 2.194 / 2.194. **QA del usuario aprobada el 2026-12-21** («QA aprobada, fusiona»). **Fusión con el L1 etiquetado pero sin desplegar:** el prompt pedía el L1 en staging como `v1.0.0-rc.10`; el registro del despliegue del L1 lo da pendiente. El usuario decidió fusionar sin esperarlo, como con f03 («Fusiona ya, como f03»): el L1 se despliega desde su etiqueta (BE `a7222c08`, FE `1e1b2aae`), no desde la punta de `develop`. `develop` no traía nada nuevo (la rama ya lo contenía; sin migraciones posteriores a `AddDepositResponsibleAndEntryShippingForm`). La fusión se hizo en worktrees temporales de `develop`, sin cambiar de rama los checkouts; el árbol fusionado es idéntico a la rama. **Humo en `develop`:** `dotnet build` sin errores; `Wms.Tests` 4.241 / 4.241; integración de f04 (planilla, responsable, contadores, tiquetes, etiqueta de inspección) 43 / 43; FE `test/components/foreign-trade`, `AppRowActions`, `test/unit/exits`, `test/unit/reports` y guardias 40 archivos / 285 en verde; `yarn typecheck` 0. Sin etiqueta ni despliegue. |
