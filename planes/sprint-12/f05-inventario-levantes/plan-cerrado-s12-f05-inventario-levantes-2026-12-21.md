# Plan cerrado — Sprint 12 · f05 Inventario y levantes

> **Fecha:** 21 de diciembre de 2026. **Estado:** Aprobado por el usuario el 2026-12-21.
> **Origen:**
> - `DEC-126`; plan maestro de implementación (`planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md`, `DEC-127`): fila f05 de §2, choques de §2.1, filas 4 y 5 de §3.3, M-202, M-203, M-205, M-215, M-219, S1 y S9, y R6, R9 y R15.
> - RQ-226 a RQ-232 y AF-240 a AF-252 y AF-254 a AF-260 (`levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md` §2.5).
> - Diseños aprobados del lienzo «Sprint 12 · Rediseños de la fase 2», página «2.5 Inventario», versión `1797721068-d003` (`#artboard-Inventario`, `#artboard-InventarioExportar`, `#artboard-InventarioUbicaciones`, `#artboard-InventarioMovil`, `#artboard-LevantesCE`).
> - Respuestas del usuario a este plan (2026-12-21, D1 a D6).
> - **Ajuste de la QA del usuario** (2026-12-21, aprobado): `ajuste-qa-s12-f05-inventario-agrupado-2026-12-21.md`, inventario agrupado por depósito; enmienda D25 y D30 (D44 a D52, fases BE-5, FE-5 e I-3).
>
> **Base:** BE `develop` `d1aa6413` · FE `develop` `1c9ef2b5` (con f01 y f02) · docs `main` `5095b3d`. Rama: `s12/f05-inventario-levantes` en los dos repos.
> **Partes:** BE · FE · I. **Migraciones:** `AddDepositNationalizedSwitch` (BE-1), `AddImportReleaseNumbers` (BE-2) y `SystemLocationPatioV` (BE-4).
> **Lote:** L2 (`v1.0.0-rc.11`), con f03, f04 y f06. Orden de fusión: f03 → f04 → **f05** → f06. f05 empieza cuando f04 esté en `develop`. Nadie del L2 entra a `develop` antes de que el L1 esté en staging como `v1.0.0-rc.10` (M-203).
> **Rutas:** relativas a `code_workspace/`. Prefijos: `B/` = `Backend/wms-api/`; `F/` = `Frontend/wms/app/`; `FT/` = `Frontend/wms/test/`; `D/` = `docs/`; `A/` = el análisis (`D/levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md`). Cada cita `archivo:línea` se confirmó con grep en la base de arriba.

---

## 0. Instrucciones para el ejecutor

- **Lecturas mínimas:**
  - `D/README.md`, el `AGENTS.md` de tu repo y `D/procesos/flujo-de-trabajo-agentes.md`;
  - del plan maestro, §1, §5 y §6;
  - de este plan, §0, §2, §3 y la fila de tu fase en §9.
  - El resto, por secciones, cuando tu fase lo cite.
- **Rama y git (§5.2 del plan maestro):**
  - `s12/f05-inventario-levantes` sale de `develop`. Al empezar cada fase, `git fetch` y fusiona `develop` en la rama.
  - **f05 empieza después de que f04 entre a `develop`** (y con él f03). La primera fase de cada repo parte de ese `develop`, no de la base de arriba.
- **Citas:** antes de editar, confirma con grep cada `archivo:línea` que use tu fase.
  - f03 y f04 cambian código que f05 toca (§1.7, R1 y R2).
  - Si una cita se movió solo de línea, sigue y anótalo en el registro.
  - Si el código cambió de forma, **detente y pregunta** con todas las dudas en un solo mensaje.
- **Migraciones:** solo BE-1, BE-2 y BE-4, con `dotnet ef … --project Wms.Infrastructure --startup-project Wms.Api` y solo contra la base local (`DEC-004`).
  - Nunca a mano: si no sale como esperas, corrige el modelo y regénerala.
  - Antes de generar, trae `develop`: f04 deja una migración y el snapshot es único (R3).
  - Al cerrar la fase, `dotnet ef migrations has-pending-model-changes` limpio.
- **`DEC-002`:** si un caso borde choca con una Dn, gana la Dn; se aplica y se menciona en una línea.
- **Sin credenciales ni datos de personas reales** en código, pruebas, informes ni commits (`DEC-007`). Placas, números de levante y documentos de los casos QA son inventados.
- **Staging:** no se toca. El despliegue del L2 lo hace la sesión que orquesta, con el «sí» del usuario; al terminar deja la ubicación del sistema en `PATIO-V` (§8 del plan maestro).
- **Pruebas que ya fallaban** el 2026-12-21 sin ser de f01 ni de f02: `InvoicePaymentsTests.M7` y dos de `mocks.spec.ts` (fechas de prueba vencidas) y, a veces, `ExitCustomerRequiredTests` (placas aleatorias repetidas). Si siguen fallando, el informe las nombra y no se atribuyen a f05.

## 1. Estado actual

### 1.1. Estado aduanero del depósito (RQ-228)

**La regla.**
- Del producto, tres valores según lo levantado frente a lo ingresado: `NationalizationRules.ProductStatus(entered, released, hasReleases)` (`B/Wms.Application/ForeignTrade/Common/Services/NationalizationRules.cs:46-54`).
- Del depósito, «Nacionalizado» si algún producto tiene levante: `DepositStatus(IEnumerable<bool>)` (`:61-64`). El enum tiene tres valores, `NotNationalized`, `Partial` y `Nationalized` (`:4-9`); el depósito nunca sale `Partial`.
- «Ingresado» es `DepositCoverage.EnteredQuantity`: la suma de las cantidades de las entradas vigentes, o lo declarado si no hay entradas (`B/Wms.Application/ForeignTrade/Common/Services/DepositCoverage.cs:36-39`).
- El tope del levante, en cambio, usa `ReceivedQuantity`, lo recibido por Bodega (`B/Wms.Application/ForeignTrade/Commands/RegisterImportRelease/RegisterImportReleaseCommandHandler.cs:49-55`; `NationalizationBalance.PendingToNationalize` en `NationalizationBalance.cs:34-35`). **Hoy hay dos bases.**

**El estado guardado.**
- `ImportWarehouseStorage.Status` (`ImportLabelsStatus`: `SinNacionalizar`, `Nacionalizado`; `B/Wms.Domain/Entities/ForeignTrade/ImportWarehouseStorage.cs:13`).
- Lo recalcula `RecalculateTotals(releases)` (`:102-111`) con el privado `RecalculateStatus` (`:117-122`): `NationalizedQuantity > 0`.
- Lo llaman el registro (`RegisterImportReleaseCommandHandler.cs:85`), la edición (`UpdateImportRelease…Handler`, `:117`), el retiro (`WithdrawImportReleaseCommandHandler.cs:97-98`) y el importador del legacy (`ReleasesImporter.cs:165`).
- Lo leen solo el retiro (`WithdrawImportReleaseCommandHandler.cs:80`, `:110`) y las estadísticas (`B/Wms.Application/Reports/Queries/GetOperationalStatistics/GetOperationalStatisticsHandler.cs:186-187`).

**Quién usa la regla** (grep de `NationalizationRules.`, `ImportLabelsStatus.`, `NationalizationStatus` y `HasReleases`):

| Uso | Hoy | Cita |
| --- | --- | --- |
| Resumen del depósito de CE (listas, detalle, ficha, trazabilidad) | Producto con `EnteredQuantity` (`:203`, `:204`); depósito con `DepositStatus` (`:258-261`) | `B/Wms.Application/ForeignTrade/Common/Services/DepositOverviewReader.cs` |
| Lista de depósitos de CE | Lee el resumen | `B/Wms.Application/ForeignTrade/Queries/GetDeposits/GetDepositsHandler.cs:210` |
| Detalle del depósito de importación | Lee el resumen | `B/Wms.Application/ForeignTrade/Queries/GetImportDepositDetail/GetImportDepositDetailHandler.cs:220`, `:285`; DTO `ImportDepositDetailDto.cs:110` |
| Ficha del QR | Lee el resumen; producto `:110`, depósito `:144` | `B/Wms.Application/Warehouse/Queries/GetDepositSheet/GetDepositSheetHandler.cs`; `DepositSheetRules.cs:63-67` |
| Trazabilidad | Lee el resumen | `B/Wms.Application/Traceability/GetTraceabilityTruck.cs:560`, `:654`; DTO `TraceabilityDtos.cs:159`, `:170` |
| Lista y contadores de Levantes | `DepositStatus` por «tiene levantes» (`ReleaseDepositRules.cs:41-46`); filtro `:31`, `:38`; contador `Partial` siempre 0 (`:59-64`) | `B/Wms.Application/ForeignTrade/Queries/GetReleases/GetReleasesHandler.cs`; DTO `ReleaseSummaryDto` (`ReleaseDepositRowDto.cs:32`) |
| Lista de Facturación | SQL «tiene levantes» (`:248-256`, `:293`) y `CustomsStatusOf` (`:331-338`) | `B/Wms.Application/Billing/Deposits/GetBillingDepositsQuery.cs`; enum `:27-30` |
| Etiqueta (banda) | `hasReleases = Releases.Count > 0` (`:85`) → `LabelStatusRules.For(Import, hasReleases)` (`:109`) | `B/Wms.Application/ForeignTrade/Common/Services/LabelGenerationService.cs`; `Pdf/LabelStatus.cs:24-37` |
| Estadísticas | Cuentan el estado guardado | `GetOperationalStatisticsHandler.cs:186-187` |
| Etapa Levantes (avance) | `EnteredQuantity` (`DepositOverviewReader.cs:236`); etapa pendiente si `ReleasePercent < 100` o hay diferencia de peso | `B/Wms.Application/ForeignTrade/Common/Services/DepositStageRules.cs:184` |
| Peso por producto | Solo `EntryWeight`, no el estado: **sin cambio** | `DepositProductWeights.cs:54`, `GetReleasesHandler.cs:197` |

**Salidas.** Una salida de importación solo despacha lo que cubren los levantes de cada producto (`B/Wms.Application/Exits/Commands/UpsertExitCommand.cs:233-238`; `ExitAvailability.cs:21-22`, `:34-40`; `NationalizationBalance.cs:85-86`). No miran el estado.

**Frontend.**
- `NATIONALIZATION_LABEL` con tres valores y su tono (`F/features/foreign-trade/utils/deposit-display.ts:67-77`); `customsStatusLabel`/`customsStatusSeverity` (`:80-83`).
- El encabezado usa los tres (`F/features/foreign-trade/components/DepositDetailHeader.vue:151-155`).
- Lista de Levantes: «Sin nacionalizar» manda `NotNationalized` y `Partial` (`F/pages/foreign-trade/releases/index.vue:44-58`); el esquema `nationalizationStatusSchema` tiene tres valores y el resumen trae `partial` (`F/features/foreign-trade/contracts/release.ts:8`, `:84`).
- Ficha: `F/features/warehouse/utils/deposit-sheet-display.ts:12-24`, `:29-31`; `DepositSheetHeader.vue:36-40`; `DepositSheetProducts.vue:36`, `:72-73`.
- Trazabilidad: `F/features/traceability/utils/truck-file.ts:298`, `:434-435`.
- Etapa Levantes: pendiente = ingresado − levantado (`F/features/foreign-trade/utils/release-quantity.ts:32-42`); el peso por nacionalizar = peso de ingreso − peso levantado (`:41`).

### 1.2. Levantes y números (RQ-226, RQ-227)

- Un levante exige número, aceptación, fecha, cantidad y peso (`RegisterImportReleaseCommandValidator.cs:17-33`). El número tiene hasta 100 caracteres y un índice no único (`B/Wms.Infrastructure/Persistence/Configurations/ForeignTrade/ImportReleaseConfiguration.cs:16`, `:39-40`).
- No hay nada «provisional».
- **Duplicados:** `ReleaseDuplicateRules` normaliza con `Trim().ToUpperInvariant()` y responde 409 si el número está en otro depósito, en el mismo producto o empareja mal con la aceptación (`B/Wms.Application/ForeignTrade/Common/Services/ReleaseDuplicateRules.cs:19-73`). La consulta está en `ReleaseDuplicateLookup.cs:12-39`; el registro la llama en `RegisterImportReleaseCommandHandler.cs:58-60`.
- **El prefijo** es solo del frontend: `PrefixedField.ReleaseNumber`, precargado en `F/features/foreign-trade/components/DepositReleasesStage.vue:126-129`. El número se digita sin sugerencias (`F/features/foreign-trade/components/ReleaseEditableRow.vue:236-246`, `v-model` en `:238`; prefijo `:106-108`, `:117-124`; cuerpo `:183`).
- **Etiqueta:**
  - el bloque de levantes sale de `LabelNationalizationText.For(Releases)` (`LabelGenerationService.cs:110`), que devuelve nulo sin levantes (`Pdf/LabelNationalizationText.cs:26-30`; filas `:37-46`);
  - lo pintan `Pdf/V2/V2LabelRenderer.cs:147-148`, `:301-327` y `LegacyImportLabelRenderer.cs:134-150`;
  - «Ampara» sale de los levantes (`LabelGenerationService.cs:99-104`; `LabelAmpara.cs:20-35`) y es de f04.
- **Rutas** (`B/Wms.Api/Controllers/v1/ForeignTradeController.cs`, `[Route("foreign-trade")]`, `ForeignTradeAccess` `:50-51`):
  - `GET imports/{id}` `:95`; `POST imports/{id}/releases` `:164`; `PATCH imports/{id}/releases/{releaseId}` `:196`;
  - `GET imports/{id}/label` `:230`; `GET imports/{id}/entries/{entryId}/label` `:259`; `GET imports/{id}/pdf` `:286`.
  - Retiro: `POST imports/{id}/releases/{releaseId}/withdraw` (`ImportReleaseActionsController.cs:32`).
  - `{id}` es el Id de `ImportWarehouseStorage`.

### 1.3. Avisos (RQ-229)

- `DepositDenationalized` (`B/Wms.Domain/Enums/NotificationTypeCode.cs:23`) en el catálogo: «Depósito sin nacionalizar», evento «Se retira el levante que nacionalizaba un depósito», módulo `ForeignTrade`, roles `[ForeignTrade]`, sin correo (`B/Wms.Domain/Notifications/NotificationTypeCatalog.cs:74-76`).
- Lo dispara solo el retiro, después del guardado, con el mensaje «El depósito {n} quedó sin nacionalizar tras retirar el levante {r}: reimprima la etiqueta.» (`WithdrawImportReleaseCommandHandler.cs:110-141`).
- No hay aviso cuando un depósito se nacionaliza.
- **Semilla:** `NotificationTypeConfiguration.cs:36-45` siembra nombre, evento, módulo y correo desde el catálogo (nombre único, `:28`). `NotificationTypeRoleConfiguration.cs:22-26` siembra los roles. Cambiar el catálogo genera la migración.
- **Pruebas que fijan el catálogo:**
  - `B/Wms.Tests/Notifications/NotificationTypeCatalogTests.cs`: lista esperada `:14-53`, 34 tipos `:59`, 38 roles `:74`, 10 con correo `:75`, 10 de Comercio Exterior `:108`;
  - `NotificationTypeUsageTests` (cada tipo se usa como `NotificationTypeCode.X`);
  - `B/Wms.IntegrationTests/…/NotificationTypesEndpointTests.cs:39`, `:70` y `NotificationTypeTestData.cs`.
- **Frontend:** enum de códigos en `F/features/users/contracts/notification.ts:10-25`; `.length(NOTIFICATION_TYPE_COUNT)` en `F/features/administration/contracts/notification-type.ts:9`, `:21`.
- **Rutas:** `GET` y `PUT administration/notification-types` (`B/Wms.Api/Controllers/v1/NotificationTypesController.cs:19`, `:24`, `:35`).

### 1.4. Las tres páginas de inventario (RQ-230, RQ-232)

**Bodega › Inventario** (`F/pages/warehouse/inventory/index.vue`, 413 líneas):
- roles `:52` (Admin y Bodega); pestañas `:57-61`; Existencias `:76-84` con acciones `:103-106` (`:114-129`); Movimientos `:138-177` con Excel; Ubicaciones `:184-200`;
- «Escanear etiqueta» a `/escanear` (`:266-274`); tarjetas en el celular (`:239`, `:311`, `:348`);
- diálogos `ProductPlacementsDialog` (`:390-395`), `NoveltyFormDialog` (`:397`) y el drawer `LocationContentPanel` (`:378-388`); etiqueta «Sistema» (`:362`);
- usa `GET warehouse/inventory/movements` (`B/Wms.Api/Controllers/v1/WarehouseController.cs:403-410`), `inventory/stock/{id}` (`:447-462`) e `inventory/deposits` (`:468`), con `WarehouseAccess` (`:50-53`).

**Reportes › Inventario general** (`F/pages/reports/general-inventory.vue`):
- roles `:29`; filtros `:47-55`; columnas `:323-375`; totales `:377-387`; Excel `:144-159` con `general-inventory-excel.ts` (`:21-44`); servicio `reports-service.ts:198-212`.
- API `GET reports/general-inventory` y `…/locations` (`B/Wms.Api/Controllers/v1/InventoryReportsController.cs:33-43`, `:51-59`), `InventoryReportAccess`.
- `GetGeneralInventoryHandler.cs`: excluye anulados `:21-23`; con saldo `:25-26`; orden fijo `:102-105`; ubicaciones `:138-142`, `:159-163`; levantado `:144-146`; números `:147-151`, `:187-189`; «Por nacionalizar» `:182-184`; totales `:83-99`. Parámetros en `GetGeneralInventoryQuery.cs:18-33`.

**Reportes › Aduana › Inventario nacionalizado** (`F/pages/reports/nationalized-inventory.vue`):
- roles `:28`; rango `:35-58`; PDF `:65-78`; Excel de 18 columnas `:81-158`; componente `NationalizedInventoryReport.vue`; fuente `nationalized-inventory.source.ts`, listada en `FT/unit/guards/mock-sources.spec.ts:103`.
- API `NationalizedInventoryReportController.cs` con `ForeignTradeAccess` (`:17`): `GET` `:29-37` y PDF `:42-50`. Consulta `GetNationalizedInventoryQuery.cs:32-39`, `:66-85`, `:113-138`.
- `NationalizedInventoryPdfService.cs`: título «INFORME DE MERCANCÍAS NACIONALIZADAS EXISTENTES EN DEPÓSITO» (`:21`), firmas (`:24`), encabezados (`:26-30`), carta horizontal (`:77`), registro en DI (`:182`).

**Menú** (`F/components/layout/menu-model.ts`): Bodega › Inventario `:95`; Reportes › Inventario general `:154-159`; «Inventario nacionalizado» `:183` (Admin y CE); «Póliza» `:185` (f06). La guardia `FT/unit/guards/list-pattern-routes.ts` tiene `/warehouse/inventory` en PATTERN (`:39`) y los dos reportes en OUTSIDE (`:103`, `:105`); `list-pattern.spec.ts:34-44` exige cada ruta del menú en una sola lista. Pruebas del menú: `FT/unit/layout/app-menu.spec.ts` (`:49-63`, `:107-115`, `:143`, `:152-168`, `:186-196`, `:252-263`, `:276-283`), `FT/components/layout/AppMenu.spec.ts:42`, `AppMenuItem.spec.ts:82-91`.

**Lo que se reutiliza.**
- `AppDataTable` (modo servidor, filtros de columna, filas expandibles, `mobileCards`); su exporte propio es un solo botón de Excel (`:520-530`), que aquí no sirve.
- `useColumnFilters`, `AppFilterPopover` (solo lo usa `PendingListFilters.vue`), `DepositTableBlock` (PI-13).
- Movimientos por depósito en `/reports/warehouse-movements?deposito=` (`F/pages/reports/warehouse-movements.vue:99`; enlace en `deposit-sheet-display.ts:92-93`); API `movements-report` con `InventoryReportAccess` (`WarehouseMovementsReportController.cs:35-52`).
- Lo pendiente por ubicar: `B/Wms.Application/Warehouse/Queries/GetProductPlacements/` (`PlacementDtos.cs:3`).
- Los últimos movimientos con tope: `GetDepositSheetHandler.cs:290-303` (`MovementLimit`).
- Ubicaciones: `GET warehouse/locations` con `LocationReadAccess` (Admin, Bodega, CE, Facturación; `B/Wms.Api/Controllers/v1/WarehouseLocationsController.cs:57-58`); contenido `GET warehouse/locations/{id}/placements` con `WarehouseAccess` (`WarehousePlacementsController.cs:100`).

**Políticas** (`B/Wms.Domain/Security/WmsPolicyRoles.cs`): `WarehouseAccess` `:52`, `ForeignTradeAccess` `:55`, `ScaleAccess` `:56`, `InventoryReportAccess` `:108-111` (Admin, Bodega, CE, Facturación), `ConfigurationAccess` `:122` (Admin, CE, Facturación), `LocationReadAccess` `:150-153`. Fijadas en `WmsPolicyRolesTests.cs:37`, `:43`, `:45`; autorización de los controladores en `ControllerAuthorizationTests.cs:48-51`.

### 1.5. Ubicación del sistema (RQ-231, M-219)

- `B/Wms.Domain/Entities/Warehouse/WarehouseLocation.cs`:
  - `OnVehicleCode = "SOBRE-VEHICULO"` `:9`, `OnVehicleName = "Sobre vehículo"` `:10`, `OnVehicleId` `:11`;
  - mensaje «La ubicación «Sobre vehículo» es del sistema: no se modifica ni se borra.» `:12-13`;
  - `IsSystem` `:24`; `EnsureEditable` (409) `:77-81`; `Update(name, capacity, aisle, rack, level)` `:83-108`, sin código; `SetAvailability` `:110-115`.
- Configuración: capacidad > 0 salvo el sistema (`WarehouseLocationConfiguration.cs:13`); código 50 y nombre 200 (`:16-17`); código único (`idx_warehouse_location_code_unique`, `:29`); semilla `:33-46`, sembrada por `20261125152641_ReceptionPerEntry.cs:41`.
- Comandos en `B/Wms.Application/Warehouse/Commands/Location/`: crear (409 «Ya existe una ubicación con el código '{code}'.», `:20-26`), editar (sin código), borrar (`EnsureEditable`, `:21`).
- Rutas: `PATCH` y `DELETE warehouse/locations/{id}` con `ConfigurationAccess` (`WarehouseLocationsController.cs:80-81`, `:99-100`).
- **Quién reconoce la ubicación:** por Id, solo `ReceptionRules.cs:44`. Por código, el importador (`B/Wms.Application/Administration/LegacyImport/Importers/LocationsImporter.cs:100-107`, mensaje `:101-102`; además `_byCode` `:120-127` enlaza en silencio un código que ya existe). El resto lee código y nombre de la base.
- **Fórmula:**
  - semilla en `B/Wms.Infrastructure/Persistence/SeedDataExtensions.cs`: Id `5b99753a-a013-4b60-ba27-b620521caf29` `:525`, código `UNLOADED_OR_ON_VEHICLE` `:526`, nombre «Descargada o sobre vehículo» `:527`, parámetro `ratePerVehicle` «Tarifa por vehículo (mercancía sobre el vehículo)» `:531`;
  - tabla `formula_types` (`name`, `parameter_schema` jsonb; `FormulaTypeConfiguration.cs:14-30`), sembrada por `20261128230052_StorageFormulasAndEntryVehicleMark`;
  - calculadora `UnloadedOrOnVehicleFormulaCalculator.cs:15`, con la marca `WarehouseStorageEntry.StaysOnVehicle` (`:38`, `:209`) llevada a `FormulaTruck` (`FormulaContext.cs:41`) en `StorageBillingService.cs:131` y `PreviewFormulaHandler.cs:70`;
  - «¿Cómo se calculó?»: `FormulaExplanation.cs:117-127`, literal «sobre el vehículo» en `:126`, guardado en `LineCalculationDetail.Explanation` (`:46`);
  - el detalle de la línea lee `formulaType.Name` en vivo (`InvoiceLineCalculationProjection.cs:68-75`);
  - API `GET FormulaType` y `GET FormulaType/{code}` (`FormulaTypeController.cs:13`, `:17`, `:25`); vista previa `POST billing/formula-preview` (`BillingPreviewController.cs:61`).
- **Plantilla de acuerdos:** `AgreementTemplateCatalog.cs:67-68` (`FindFormula` por nombre o código, `AgreementImportRules.SameText` `:115`); exporte `AgreementImportService.cs:201`, `AgreementTemplateWorkbook.cs:443`; texto fijo `AgreementTemplateWorkbook.cs:489`.

**Textos visibles con «sobre el vehículo» o «sobre vehículo»** (grep de los dos repos; los comentarios no cuentan):

| Repo | Texto | Cita | Quién |
| --- | --- | --- | --- |
| BE | Nombre y mensaje de la ubicación | `WarehouseLocation.cs:10`, `:12-13` | f05 |
| BE | Nombre de la fórmula y rótulo del parámetro | `SeedDataExtensions.cs:527`, `:531` | f05 |
| BE | «¿Cómo se calculó?» | `FormulaExplanation.cs:126` | f05 |
| BE | Auditoría y motivo de la marca en CE | `SetEntryStaysOnVehicleCommandHandler.cs:49`, `:57` | f05 |
| BE | Motivo del recálculo en la recepción | `CreateReceptionCommandHandler.cs:245` (a `StorageRecalculationTrigger.cs:253`, `:260`, `:276`, `:283`, `:298`, `:384`, `:391`) | f05 |
| BE | Hoja de instrucciones de la plantilla | `AgreementTemplateWorkbook.cs:489` | f05 |
| BE | Mensaje del importador | `LocationsImporter.cs:102` | f05 |
| FE | Helper de la marca de Bodega (lo crea f03, D8 de su plan) | `F/features/warehouse/utils/on-vehicle-text.ts` | f03 lo crea; f05 lo cambia |
| FE | Bodega, hoy (f03 los pasa al helper) | `ReceptionDialog.vue:121`, `:294`; `ReceptionProductRows.vue:128`; `direct/[entryLogId].vue:308-309`; `ReceptionDetail.vue:48`, `:103` | f03 |
| FE | Historial de recepciones | `history.vue:149` | f03 la quita |
| FE | CE › etapa Bodega | `F/features/foreign-trade/components/DepositWarehouseStage.vue:77`, `:138-147` | f05 |
| FE | Tarifas | `F/features/rates/utils/formula-form.ts:119`, `:158`; `formula-guide.ts:92-96`, `:199`; `FormulaSimulator.vue:225` | f05 |
| FE | Facturación | `F/features/billing/utils/line-calculation.ts:127` | f05 |
| FE | Ubicaciones | `F/pages/admin/locations/index.vue:172` | f05 |

`F/features/rates/utils/formula-guide.ts:95` dice «MCIA SOBREVEHICULO»: lo atrapa la guardia (§2, D29). `ReceptionDetail.vue:103` compara con el código `'SOBRE-VEHICULO'`. La página de Ubicaciones deshabilita el código (`:192-193`) y muestra el tooltip del sistema (`:171-175`). El contrato del frontend limita código y nombre a 30 y 100 (`F/features/warehouse/contracts/location.ts:11-19`); el backend, a 50 y 200.

El plan maestro contaba 33 archivos del backend y 17 del frontend (R9). En la base son 32 a 34 del backend sin migraciones, casi todos comentarios, y 15 de la app del frontend. Los textos visibles son los de la tabla.

### 1.6. Guardias que f05 copia

- `B/Wms.Tests/Guards/InternalCodeTextGuardTests.cs`: recorre los literales de cadena con Roslyn en `Wms.Application` y `Wms.Domain` (`:19`), salta `Migrations` (`:84-87`) y exige más de 300 archivos leídos (`:46`).
- `B/Wms.Tests/Common/NumberCultureGuardTests.cs`: lista de excepciones en `:34`.
- `FT/unit/guards/source-guards.spec.ts`: `sourceFiles` `:13`, `withoutComments` `:133-137`, bloque `INTERNAL_CODE` `:189-224`.

### 1.7. Lo que dejan f03 y f04 (planes aprobados el 2026-12-21)

- **f03** (aprobado el 2026-12-21, D8 y D9 de su plan):
  - crea el helper `F/features/warehouse/utils/on-vehicle-text.ts` con el texto de hoy (`ON_VEHICLE_SWITCH_LABEL`, `ON_VEHICLE_LOCATION_LABEL`, `ON_VEHICLE_SWITCH_HINT`), usado por el modal de la recepción, `ReceptionProductRows.vue`, la recepción directa y el detalle;
  - quita la etiqueta del historial;
  - deja `ReceptionDetail.vue:103` comparando por código: lo cambia f05 (R1 de f03).
- **f04** (aprobado el 2026-12-21; D1, D6, D7, D11, D18 y D29 de su plan):
  - columna `ResponsibleUserId` en `warehouse_storages` y el método `WarehouseStorage.RecordForeignTradeEdit(Guid userId)`, que cada comando de CE llama antes de su `SaveChanges`. La lista de f04 ya incluye el registro, la edición y el retiro de levantes. **f05 lo llama en sus comandos nuevos** (D8, D10);
  - la banda «INSPECCIÓN FÍSICA», «Ampara» y la ficha con «Inspección física»;
  - el encabezado del depósito sin planilla de envío;
  - una migración, `AddDepositResponsibleAndEntryShippingForm`.

## 2. Decisiones

### 2.1. Respuestas del usuario (2026-12-21)

| # | Decisión | Fuente |
| --- | --- | --- |
| D1 | **Base del saldo por nacionalizar: lo recibido.**<br>• Saldo por nacionalizar del producto = `ReceivedQuantity` − lo levantado (`NationalizationBalance.PendingToNationalize`), la base del tope del levante.<br>• Un depósito está al 100 % si al menos un producto tiene recibido > 0 y todos tienen saldo por nacionalizar ≤ `NationalizationBalance.Tolerance` (`:28`).<br>• La etapa Levantes, su avance, el estado de cada producto y la diferencia de peso pasan a la misma base: `DepositOverviewReader.cs:203-204`, `:236`, `ReleaseDepositRules.cs:41-46` y, en el frontend, `release-quantity.ts` con `receivedQuantity` (`DepositStorageProductDto.cs:30`).<br>• `DepositCoverage.EnteredQuantity` sigue para lo amparado | «Cantidad del depósito (Recomendada)»; RQ-228 («saldo por nacionalizar cero») |
| D2 | **Estado guardado, un solo cálculo.**<br>• `ImportWarehouseStorage.Status` guarda la regla nueva: «Nacionalizado» si el interruptor está activo o el depósito está al 100 % (D1); si no, «Sin nacionalizar».<br>• La regla es pura: `NationalizationRules.DepositStatus(bool switchOn, IEnumerable<(decimal received, decimal released)>)`.<br>• La aplica un servicio, `DepositCustomsStatusRefresher`, antes del `SaveChanges` de cada comando que cambia levantes, el interruptor o lo recibido (D13), con las entidades en seguimiento. Devuelve la transición.<br>• `RecalculateStatus` sale de la entidad; `RecalculateTotals` solo suma.<br>• Todos los lectores leen la columna: el resumen de CE, la lista de Levantes, Facturación e Inventario filtran en SQL.<br>• Los avisos salen después del guardado, solo si hubo transición (D16) | «Guardado, un solo cálculo (Recomendada)» |
| D3 | **Avisos: se reusa el tipo de hoy.**<br>• `DepositDenationalized` conserva su nombre «Depósito sin nacionalizar». Cambia su evento a «Un depósito vuelve a «Sin nacionalizar»» y sus roles por omisión a CE y Báscula.<br>• Nace `DepositNationalized`, «Depósito nacionalizado», evento «Un depósito pasa a «Nacionalizado»», módulo Comercio Exterior, rol Báscula, sin correo.<br>• Los dos se configuran en Administración › Notificaciones | «Reusar el tipo de hoy (Recomendada)»; RQ-229 |
| D4 | **Las fechas de ingreso y de levante van en el popup «Filtros»**, con rango, junto a modalidad, importador, agencia y transportadora. Las columnas conservan sus filtros de texto y de lista | «En el popup «Filtros» (Recomendada)»; el diseño aprobado no tiene columna de fecha |
| D5 | **El nombre de la fórmula se actualiza al renombrar.**<br>• Al renombrar la ubicación del sistema, en la misma transacción, `formula_types.name` pasa a «Descargada o en {nombre}» y el rótulo de `ratePerVehicle` a «Tarifa por vehículo (mercancía en {nombre})».<br>• La plantilla de acuerdos acepta al importar el nombre vigente, el de hoy («Descargada o sobre vehículo», como alias) y el código.<br>• Los textos ya guardados no se reescriben (S9) | «Se actualiza al renombrar (Recomendada)»; M-219; R9 |
| D6 | **Fases: 4 BE, 4 FE y 2 I**, en el orden de §9 | «4 BE, 4 FE y 2 I (Recomendada)»; R6 |

### 2.2. Estado aduanero (RQ-228)

| # | Decisión | Fuente |
| --- | --- | --- |
| D7 | **Interruptor en el depósito de importación:**<br>• `ImportWarehouseStorage.NationalizedSwitch` (`bool`, por omisión `false`), auditado (`IAuditable`).<br>• Método `SetNationalizedSwitch(bool)`, que devuelve si cambió.<br>• Se activa en depósitos confirmados o cerrados, no anulados; la regla de `ReleaseStateGuard` para registrar levantes (`RegisterImportReleaseCommandHandler.cs:37`), con su mensaje | RQ-228 (1.º); M-209 |
| D8 | **Endpoint `PUT foreign-trade/imports/{id}/nationalized`** (C12-F05-04), con `ForeignTradeAccess` (Admin y CE).<br>• Llama `RecordForeignTradeEdit` (f04 D11) y el refresco (D2).<br>• El mismo valor responde 200 sin escribir nada | RQ-228 («lo usan CE y Administración») |
| D9 | **Estado del depósito con dos valores en todo el API:**<br>• enum nuevo `DepositCustomsStatus { NotNationalized, Nationalized }` para el depósito, con los mismos textos JSON de hoy;<br>• `NationalizationStatus` (tres valores) queda solo para el producto;<br>• el filtro de la lista de Levantes rechaza `Partial` con 400; `ReleaseSummaryDto` pierde `Partial`;<br>• fuera de importación, nulo | RQ-228 (3.º) |
| D10 | **La etapa Levantes conserva el avance de cada producto** (tres valores, D1).<br>• La etapa sigue pendiente bajo el 100 % aunque el interruptor esté activo (`DepositStageRules.cs:184`).<br>• Las filas de la ficha del QR conservan el estado del producto; su encabezado, el del depósito | RQ-228 (4.º); AF-257 |
| D11 | **Las salidas no cambian:** `UpsertExitCommand.cs:233-238` y `ExitAvailability.cs` siguen limitadas por los levantes de cada producto, con el interruptor activo o no. Una prueba lo fija | RQ-228 (5.º); AF-243 |
| D12 | **Banda de la etiqueta:**<br>• sigue el estado guardado: `LabelStatusRules.For(Import, nationalized)` con `Status == Nacionalizado`, en la etiqueta, la tarjeta por vehículo y el PDF v2 del depósito (`LabelGenerationService.cs:85`, `:109`);<br>• «Ampara» no cambia (f04) | RQ-228 (3.º) |
| D13 | **Ganchos del refresco** (D2), al menos:<br>• registrar, editar y retirar un levante; el interruptor;<br>• `ReleasesImporter.cs:165`;<br>• lo que cambia `ReceivedQuantity`: `RecalculateFromEntries` (`WarehouseStorageProduct.cs:148`, `:168`), `ReceiveQuantity` (`:228`), `CorrectReceivedQuantity` (`:~330-356`, desde `AdjustInventoryCommandHandler.cs:127`, `:132`) y `AdjustStock` (`:302`);<br>• los productos que se agregan o quitan (`DepositProductEditing.RecalculateTotals`, `:29`; `UpdateDepositProductCommandHandler`);<br>• la anulación de la recepción de f01.<br>BE-1 saca la lista completa con grep de los que llaman esos métodos (entre ellos `CreateReceptionWithoutWeighbridgeCommandHandler`, `WeighbridgeEntryVoider`, `EntryCorrectionService` e `InitiateStorageWeighingHandler`), la anota en §14 y pone una prueba por gancho | D2 |
| D14 | **Transición de datos sin relleno manual:**<br>• un proceso de arranque idempotente, `DepositCustomsStatusStartupSync` (`B/Wms.Api/BackgroundJobs/`), recalcula el estado de los depósitos de importación cuyo valor guardado no coincide con D2;<br>• escribe con `ExecuteUpdate`, sin auditoría, sin avisos y sin tocar el responsable, y deja en el log cuántos cambió;<br>• así los depósitos con levantes parciales pasan a «Sin nacionalizar» al desplegar (M-205), sin consultas en staging (§7 del plan maestro);<br>• en adelante no encuentra nada que cambiar | M-205; §3.3 fila 5 y §7 del plan maestro |

### 2.3. Números de levante (RQ-226, RQ-227)

| # | Decisión | Fuente |
| --- | --- | --- |
| D15 | **Entidad `ImportReleaseNumber`** (tabla `import_release_numbers`; `IAuditable`):<br>• Id, `ImportWarehouseStorageId` (FK, borrado en cascada), `Number` (100, tal como se digitó) y `NormalizedNumber` (100, `Trim().ToUpperInvariant()`, la regla de `ReleaseDuplicateRules`);<br>• índice único `(import_warehouse_storage_id, normalized_number)` e índice por `normalized_number`;<br>• sin cantidades ni fechas: no cambia saldos ni lleva etiqueta | RQ-226 (1.º y 2.º); AF-240, AF-256 |
| D16 | **Avisos después del guardado, por transición** (D2, D3):<br>• pasar a «Nacionalizado» envía `DepositNationalized` con «El depósito {n} quedó nacionalizado: reimprima la etiqueta.»;<br>• volver a «Sin nacionalizar» envía `DepositDenationalized`: tras un retiro, con el mensaje de hoy; si no, «El depósito {n} quedó sin nacionalizar: reimprima la etiqueta.»;<br>• un solo servicio, `DepositCustomsStatusNotifier`, con el patrón de hoy (`NotifyAsync` después del commit, dentro de try/catch). El retiro deja de notificar por su cuenta | RQ-229 |
| D17 | **Agregar y quitar números** (C12-F05-02, C12-F05-03):<br>• `POST foreign-trade/imports/{id}/release-numbers` y `DELETE foreign-trade/imports/{id}/release-numbers/{numberId}`, con `ForeignTradeAccess`, el estado de D7 y `RecordForeignTradeEdit`;<br>• 409 si el número normalizado ya está en el bloque, ya es de un levante del depósito, o está en otro depósito (levante o bloque);<br>• los dos devuelven el detalle del depósito, como los levantes;<br>• el prefijo lo pone el frontend, como hoy | RQ-226 (1.º) |
| D18 | **Al guardar un levante con un número del bloque, el número sale del bloque** en el mismo guardado, en el registro y en la edición (`RegisterImportReleaseCommandHandler`, `UpdateImportRelease…Handler`).<br>• `ReleaseDuplicateLookup` mira también los bloques de los demás depósitos.<br>• Retirar el levante no devuelve el número al bloque | RQ-226 (4.º) |
| D19 | **La sugerencia al digitar** sale del bloque que ya trae el detalle (`releaseNumbers`).<br>• En la fila del levante, `AutoComplete` con el patrón de `RegistrationEntrySection.vue:197-215`.<br>• Se sugiere y no se llena solo (PI-34). El número sigue libre | RQ-226 (3.º); PI-34 |
| D20 | **Etiqueta:**<br>• `LabelNationalizationText` suma los números del bloque después de los levantes, con aceptación y fechas vacías;<br>• con solo números del bloque, el bloque de levantes sale (no es nulo); el número va tal cual, sin marca;<br>• en v2 y en legacy | RQ-227 (1.º); AF-241 |
| D21 | **Inventario y exportes:** la columna de levantes de cada producto lista los números de sus levantes y, después, los del bloque del depósito, sin marca. El filtro «Levantes» busca en los dos | RQ-227 (2.º); AF-244 |

### 2.4. Inventario (RQ-230, RQ-232)

| # | Decisión | Fuente |
| --- | --- | --- |
| D22 | **Una página, `/reports/inventory`**, para Admin, CE, Bodega y Facturación.<br>• En el menú, «Inventario» queda en Reportes › «Báscula y Bodega», donde estaba el general (`menu-model.ts:154-159`).<br>• Salen `:95` y `:183`.<br>• Se borran `F/pages/warehouse/inventory/index.vue`, `F/pages/reports/general-inventory.vue` y `F/pages/reports/nationalized-inventory.vue`, sin redirección.<br>• `/reports/inventory` va a PATTERN en `list-pattern-routes.ts`; las tres rutas viejas salen | RQ-230 (menú); §5.4 del plan maestro; P-F04 D42 reemplazada |
| D23 | **Lo huérfano se borra después de un grep de quién lo importa** (trampa 7):<br>• `NationalizedInventoryReport.vue`, `nationalized-inventory.source.ts` (y su fila en `mock-sources.spec.ts:103`), `general-inventory-excel.ts`, `useGeneralInventory`, `useReportLocations`, `useInventoryMovements`, `fetchAllInventoryMovements` y `useInventoryLocations`.<br>• Sus pruebas y objetos de prueba se borran o se ajustan: `FT/unit/reports/general-inventory-excel.spec.ts`, `FT/unit/reports/mocks.spec.ts`, `FT/unit/warehouse/inventory-mocks.spec.ts` y `FT/fixtures/reports/nationalized-inventory.mock.ts`.<br>• `LocationContentPanel`, `ProductPlacementsDialog` y `NoveltyFormDialog` se reutilizan.<br>• En el backend, `warehouse/inventory/*` sigue | Trampa 7 de `convenciones-tecnicas.md` §10 |
| D24 | **Filtros en el servidor** (`GET reports/inventory`, C12-F05-08):<br>• en las columnas, Depósito (texto), Producto (texto: nombre o N.º), Levantes (texto), Estado (lista: «Nacionalizado», «Sin nacionalizar») y Ubicación (lista);<br>• en el popup «Filtros», lo de D4;<br>• en la barra, «Solo con saldo» (abre activo) y «Por ubicar»;<br>• en el celular, un solo buscador (`search`: depósito, producto o levante);<br>• orden por omisión: N.º de depósito, del más reciente al más antiguo (PI-35); orden por lista blanca | RQ-230 (filtros); §5.1 del plan maestro; PI-03, PI-35 |
| D25 | **Fila** (una por producto):<br>• Depósito; Producto con embalaje y «Ingreso {fecha}»; Estado («—» fuera de importación); Levantes (el primero y «+n»); Saldo; Peso de ingreso; Ubicación (la principal, «+n» y «n por ubicar»);<br>• ⋮ con «Ubicaciones» y «Registrar novedad», solo para Bodega y Admin;<br>• fila de totales (PI-14) con Saldo y Peso de ingreso;<br>• en la barra, «n productos · n depósitos»;<br>• «Por ubicar» = saldo − lo ubicado, sin bajar de 0, con la regla de `GetProductPlacements` | RQ-230 (fila); diseño `#artboard-Inventario` |
| D26 | **Fila abierta** (`GET reports/inventory/products/{id}`, C12-F05-09), con `DepositTableBlock` (PI-13):<br>• cantidades: recibido, saldo, reservado, disponible y por nacionalizar, con el peso de ingreso y el peso por nacionalizar (peso de ingreso − peso levantado, `release-quantity.ts:41`);<br>• «Dónde está», solo para mostrar, con «Por ubicar»;<br>• levantes con número, aceptación, fecha y cantidad, y los números del bloque con «—»;<br>• los tres últimos movimientos (`MovementLimit`) y «Ver todos» a `/reports/warehouse-movements?deposito={número}` | RQ-230 (fila abierta); diseño |
| D27 | **Barra:**<br>• «Escanear etiqueta» a `/escanear` (`DEC-061`);<br>• «Ubicaciones»: el panel de hoy con Ubicación, Capacidad, «Disponible» (Sí o No) y la etiqueta «Sistema». Usa `GET warehouse/locations`. «Ver contenido», solo para Bodega y Admin (`WarehouseAccess`);<br>• «Exportar» (D28) | RQ-230 (barra); diseño `#artboard-InventarioUbicaciones` |
| D28 | **Exportes, con los filtros aplicados y para los cuatro roles** (`InventoryReportAccess`, S1):<br>• **General:** PDF del API (`GET reports/inventory/pdf?kind=general`) y Excel del frontend con `GET reports/inventory?all=true`. Lleva la ubicación de cada mercancía.<br>• **Nacionalizado y no nacionalizado:** PDF con firmas del API (`kind=nationalized|not-nationalized`) y Excel del frontend con `GET reports/inventory/customs` (C12-F05-10).<br>• Solo importación y solo productos con saldo; el depósito entra por su estado guardado, así que ninguno sale en los dos. Los demás filtros se aplican.<br>• **Formato aduanero:** por depósito, con encabezado (depósito, CPI, intermediario, importador). Por mercancía: embalaje, fecha de ingreso, manifiesto, ingreso, existencia, lo nacionalizado o lo sin nacionalizar, y la ubicación con sus cantidades. Totales y firmas «Jefe de Bodega» y «Recibí conforme» (las de hoy, `NationalizedInventoryPdfService.cs:24`). Carta horizontal, encabezado y pie del cliente (PI-30).<br>• Títulos: «INFORME DE MERCANCÍAS NACIONALIZADAS EXISTENTES EN DEPÓSITO» (el de hoy), «INFORME DE MERCANCÍAS SIN NACIONALIZAR EXISTENTES EN DEPÓSITO» e «INVENTARIO GENERAL DE MERCANCÍAS».<br>• El PDF nacionalizado deja de listar los levantes debajo de cada mercancía: el formato de RQ-232 no los lleva (R7) | RQ-230 (exportar); RQ-232; S1; AF-259, AF-260 |
| D29 | **Se retiran** `GET reports/general-inventory`, `GET reports/general-inventory/locations`, `GET reports/nationalized-inventory` y su `/pdf` (404), con sus handlers, DTO y pruebas.<br>• `NationalizedInventoryPdfService` pasa a `CustomsInventoryPdfService` (con `kind`).<br>• La política de los nuevos es `InventoryReportAccess`; `ControllerAuthorizationTests` se ajusta | S1; §5.4 del plan maestro |
| D30 | **Móvil** (`mobileCards`, PI-33), según `#artboard-InventarioMovil`:<br>• tarjetas con el mismo detalle de la fila abierta;<br>• arriba, «Exportar», «Escanear», «Ubicaciones», el buscador (D24) y «Más filtros» (el mismo popup) | RQ-230 (móvil); `DEC-091` |

### 2.5. Ubicación del sistema (RQ-231, M-219)

| # | Decisión | Fuente |
| --- | --- | --- |
| D31 | **Renombrar es solo de la ubicación del sistema:**<br>• `WarehouseLocation.RenameSystem(code, name)` cambia código y nombre;<br>• el `PATCH warehouse/locations/{id}` acepta `code` opcional (C12-F05-14):<br>&nbsp;&nbsp;– en la ubicación del sistema, solo `code` y `name`; capacidad, pasillo, estante o nivel distintos de los de hoy → 409 «La ubicación «{nombre}» es del sistema: solo se cambian su código y su nombre.»;<br>&nbsp;&nbsp;– en otra ubicación, un `code` distinto → 400 «El código de una ubicación no se cambia.»;<br>• código repetido → 409 con el mensaje de la creación; la misma normalización que la creación;<br>• borrar o cambiar «Disponible» del sistema → 409 «La ubicación «{nombre}» es del sistema: no se borra ni se desactiva.»;<br>• política `ConfigurationAccess` (Admin, CE y Facturación), la de hoy | M-219; RQ-231 (4.º) |
| D32 | **Semilla y migración, una sola vez:**<br>• las constantes de `WarehouseLocation` pasan a valores iniciales `PATIO-V` / `PATIO-V`, usados solo por la semilla;<br>• `SystemLocationPatioV` actualiza la fila sembrada y la de la fórmula;<br>• ninguna migración posterior vuelve a sembrarlas (§3.3, fila 4, del plan maestro). La semilla lleva un comentario que lo dice;<br>• el sistema reconoce la ubicación por `OnVehicleId` | M-219; §3.3 fila 4 |
| D33 | **Textos con el nombre configurado.**<br>• Clase pura `SystemLocationTexts` (`B/Wms.Application/Warehouse/Common/Services/`):<br>&nbsp;&nbsp;– `FormulaName(n)` = «Descargada o en {n}»;<br>&nbsp;&nbsp;– `RatePerVehicleLabel(n)` = «Tarifa por vehículo (mercancía en {n})»;<br>&nbsp;&nbsp;– `MarkLabel(n)` = «Queda en {n}»;<br>&nbsp;&nbsp;– `TrucksText(k, n)` = «{k} camión(es) en {n}»;<br>&nbsp;&nbsp;– los mensajes de D31.<br>• Un lector, `ISystemLocationReader` (por Id, en la petición), da el nombre a `FormulaExplanation` (por `FormulaContext`, desde `StorageBillingService` y `PreviewFormulaHandler`), a la auditoría y al motivo de la marca, a la hoja de la plantilla (que toma el nombre vigente de la fórmula) y al importador | M-219 |
| D34 | **Renombrar reescribe la fórmula** (D5) en la misma transacción: `formula_types.name` y el `label` de `ratePerVehicle` en `parameter_schema`, con `SystemLocationTexts`. La semilla usa las mismas funciones con `PATIO-V` | D5 |
| D35 | **Importadores:**<br>• el de ubicaciones lee el código vigente de la fila del sistema, rechaza esa fila con «el código «{código}» es de la ubicación del sistema «{nombre}»: la fila no se importa.» y saca la fila del sistema de `_byCode`;<br>• la plantilla de acuerdos acepta el nombre vigente, el alias «Descargada o sobre vehículo» y el código | R9; D5 |
| D36 | **Endpoint `GET warehouse/system-location`** (C12-F05-15), `ActiveUser`: `{ id, code, name }`.<br>• El frontend lo lee con `useSystemLocation()` (`F/features/warehouse/composables/`) y lo invalida al renombrar.<br>• La línea de la recepción suma `warehouseLocationIsSystem` (C12-F05-16, `B/Wms.Application/Warehouse/Common/Mappers/ReceptionProjection.cs`), y `ReceptionDetail.vue:103` deja de comparar el código | M-219; R1 de f03 |
| D37 | **Frontend, todos los textos con el nombre:**<br>• el helper de f03 pasa a funciones con el nombre: «Queda en {nombre}», «{nombre}», «Activo: la ubicación de todos los productos es «{nombre}».»;<br>• CE › etapa Bodega usa el helper;<br>• Tarifas: «Por camión: a los que se descargan, un porcentaje del valor CPI que llevan; a los que quedan en {nombre}, una tarifa por vehículo…»; `ratePerVehicle` «Tarifa por camión en {nombre}»; el simulador «En {nombre}»; la hoja de ejemplo «… / MCIA EN {nombre}»;<br>• Facturación «Camiones en {nombre}»;<br>• Ubicaciones: el tooltip del sistema «Ubicación del sistema: solo se cambian su código y su nombre.»;<br>• la fila del sistema tiene «Editar» (código y nombre; lo demás deshabilitado) y no tiene «Eliminar» ni el interruptor «Disponible» | M-219; RQ-231 |
| D38 | **Guardias:**<br>• `B/Wms.Tests/Guards/OnVehicleTextGuardTests.cs`: los literales de `Wms.Application`, `Wms.Domain`, `Wms.Infrastructure` (sin `Migrations`) y `Wms.Api`, con la regex `/sobre\s*(el\s+)?veh[ií]culo/i`. Una sola excepción: el alias de D35;<br>• `FT/unit/guards/source-guards.spec.ts`: la misma regex sobre `app/` sin comentarios | R9 |
| D39 | **La marca y su cobro no cambian:** `StaysOnVehicle`, la calculadora y el código `UNLOADED_OR_ON_VEHICLE` siguen. Facturación calcula igual que hoy | RQ-231 (3.º); AF-116, AF-120 |

### 2.6. Generales

| # | Decisión | Fuente |
| --- | --- | --- |
| D40 | **Permisos:** solo S1. Los reportes nuevos usan `InventoryReportAccess`. Nada se afloja ni se quita a otro rol (`DEC-005`): Bodega conserva «Ubicaciones» y «Registrar novedad» en la fila | S1; `DEC-030` |
| D41 | **Sin códigos internos ni textos de auditoría** en lo nuevo (PI-21). Números y PDF en es-CO (PI-30) | PI-21, PI-30 |
| D42 | **Importador del legacy:** `ReleasesImporter` llama el refresco (D13). El bloque de números no se importa: no existe en el legacy | §7 del plan maestro |
| D43 | **Lo que deja f05 a otros frentes:**<br>• f06 parte del menú con «Inventario» en Reportes y sin «Inventario nacionalizado», y mueve «Póliza» (`:185`);<br>• f07 conserva el filtro de Facturación, que ya lee la columna;<br>• f10 reemplaza las estadísticas, que cuentan la columna con la regla nueva, y arma el menú del Auditor | §2.1 del plan maestro |

### 2.7. Patrones de interfaz por pantalla

| Pantalla | Reglas | Excepciones |
| --- | --- | --- |
| Reportes › Inventario (escritorio) | PI-01, PI-02, PI-03, PI-04, PI-05, PI-07, PI-08, PI-13, PI-14, PI-21, PI-30, PI-32, PI-35 | **PI-03:** las fechas van en el popup «Filtros», no en una columna (D4, decisión del usuario). «Modalidad», «Importador», «Agencia» y «Transportadora» también van en el popup, como dibuja el diseño aprobado |
| Inventario › Exportar y › Ubicaciones | PI-12, PI-20, PI-30 | Ninguna |
| Inventario (móvil) | PI-33 | Un solo buscador, como dice RQ-230 |
| CE › depósito › Levantes | PI-16, PI-17, PI-20, PI-26 (interruptor), PI-27, PI-34 (sugerencia) | Ninguna |
| CE › listas, encabezado, ficha y trazabilidad | PI-07 (un estado, el del depósito) | Ninguna |
| Administración › Ubicaciones | PI-09, PI-17, PI-20 | Ninguna |
| Tarifas, Facturación y Bodega (textos) | PI-20, PI-21 | Ninguna |

## 3. Contrato

### 3.1. Índice

| ID | Endpoint | Cambio |
| --- | --- | --- |
| C12-F05-01 | `GET foreign-trade/imports/{id}` | Aditivo: `releaseNumbers`, `nationalizedSwitch`, `canEditReleaseNumbers`; `nationalizationStatus` con dos valores; los productos con su avance sobre lo recibido (D1) |
| C12-F05-02 | `POST foreign-trade/imports/{id}/release-numbers` | Nuevo (D17) |
| C12-F05-03 | `DELETE foreign-trade/imports/{id}/release-numbers/{numberId}` | Nuevo (D17) |
| C12-F05-04 | `PUT foreign-trade/imports/{id}/nationalized` | Nuevo (D8) |
| C12-F05-05 | `POST imports/{id}/releases`, `PATCH imports/{id}/releases/{releaseId}`, `POST imports/{id}/releases/{releaseId}/withdraw` | Comportamiento: refresco, número fuera del bloque, duplicados contra los bloques, avisos (D2, D16, D18) |
| C12-F05-06 | `GET foreign-trade/deposits`, `GET foreign-trade/releases` y `/summary`, `GET deposit-sheets/{warehouseStorageNumber}`, `GET traceability/trucks/{entryLogId}`, `GET billing/deposits`, `GET reports/statistics` | Estado del depósito con dos valores, leído de la columna; `Partial` fuera del filtro y del resumen (D9) |
| C12-F05-07 | `GET foreign-trade/imports/{id}/label`, `…/entries/{entryId}/label`, `…/pdf` | Comportamiento: banda por el estado guardado; bloque con los números (D12, D20) |
| C12-F05-08 | `GET reports/inventory` | Nuevo (D24, D25) |
| C12-F05-09 | `GET reports/inventory/products/{warehouseStorageProductId}` | Nuevo (D26) |
| C12-F05-10 | `GET reports/inventory/customs` | Nuevo (D28) |
| C12-F05-11 | `GET reports/inventory/pdf` | Nuevo (D28) |
| C12-F05-12 | `GET reports/general-inventory`, `…/locations`, `GET reports/nationalized-inventory`, `…/pdf` | Retirados: 404 (D29) |
| C12-F05-13 | `GET` y `PUT administration/notification-types` | 35 tipos (con f01); `DepositNationalized` nuevo; roles por omisión de `DepositDenationalized` (D3) |
| C12-F05-14 | `PATCH` y `DELETE warehouse/locations/{id}` | Comportamiento: renombrar el sistema; mensajes (D31) |
| C12-F05-15 | `GET warehouse/system-location` | Nuevo (D36) |
| C12-F05-16 | `GET warehouse/receptions/{id}` | Aditivo: `warehouseLocationIsSystem` en cada línea (D36) |
| C12-F05-17 | `GET FormulaType`, `GET FormulaType/{code}`, `POST billing/formula-preview` | Comportamiento: nombre, rótulo y explicación con el nombre configurado (D33, D34) |

### 3.2. Fichas

**C12-F05-01 · GET foreign-trade/imports/{id} (modificado)**
- **Política:** `ForeignTradeAccess` (sin cambio).
- **Respuesta (lo que cambia):**
  ```jsonc
  {
    // … lo de hoy …
    "nationalizationStatus": "NotNationalized", // del depósito: "NotNationalized" | "Nationalized" (D9)
    "nationalizedSwitch": false,                 // D7
    "canEditReleaseNumbers": true,               // D7: confirmado o cerrado y no anulado; vale para el bloque y el interruptor
    "releaseNumbers": [                          // D15; en orden de creación
      { "id": "…", "number": "IMP-20261221-001" }
    ],
    "products": [
      {
        // … lo de hoy …
        "receivedQuantity": 300,                // ya existe (DepositStorageProductDto.cs:30); base del avance (D1)
        "nationalizationStatus": "Partial"      // del producto: tres valores, sobre lo recibido (D1, D10)
      }
    ]
  }
  ```

**C12-F05-02 · POST foreign-trade/imports/{id}/release-numbers (nuevo)**
- **Política:** `ForeignTradeAccess`. Llama `RecordForeignTradeEdit`.
- **Petición:** `{ "number": "IMP-20261221-001" }` (obligatorio, hasta 100 caracteres, sin espacios a los lados).
- **Respuesta 200:** el detalle de C12-F05-01.
- **Errores:**
  - 400 «El número de levante es obligatorio.» o «El número de levante no puede tener más de 100 caracteres.»;
  - 400 el mensaje de `ReleaseStateGuard` (depósito en Borrador o anulado);
  - 404 «El depósito de importación no existe.»;
  - 409 «El número de levante {n} ya está en la lista del depósito.»;
  - 409 «El número de levante {n} ya está registrado en un levante de este depósito.»;
  - 409 «El número de levante {n} ya está en el depósito {m}.» (levante o lista de otro depósito).

**C12-F05-03 · DELETE foreign-trade/imports/{id}/release-numbers/{numberId} (nuevo)**
- **Política:** `ForeignTradeAccess`. Llama `RecordForeignTradeEdit`.
- **Respuesta 200:** el detalle.
- **Errores:** 400 por el estado (D7); 404 «El número de levante no existe en este depósito.».

**C12-F05-04 · PUT foreign-trade/imports/{id}/nationalized (nuevo)**
- **Política:** `ForeignTradeAccess`. Llama `RecordForeignTradeEdit` solo si cambia.
- **Petición:** `{ "nationalized": true }`.
- **Respuesta 200:** el detalle, con `nationalizationStatus` recalculado.
- **Errores:** 400 por el estado (D7); 404.
- **Efecto:** si el estado cambia, aviso después del guardado (D16).

**C12-F05-05 · Levantes (comportamiento)**
- Registrar y editar: el número normalizado sale del bloque del depósito en el mismo guardado (D18); el duplicado mira también los bloques de otros depósitos (409 «El número de levante {n} ya está en el depósito {m}.»).
- Los tres: refresco del estado (D2) y aviso por transición (D16). El retiro conserva su mensaje.
- Sin cambio de forma ni de política.

**C12-F05-06 · Lecturas del estado (comportamiento)**
- El estado del depósito sale de la columna (D2) con dos valores; fuera de importación, nulo.
- `GET foreign-trade/releases?nationalizationStatus=Partial` → 400 (el mensaje de `ListFilters.ParseEnumList`).
- `GET foreign-trade/releases/summary`:
  ```jsonc
  { "total": 12, "notNationalized": 7, "nationalized": 5, "withWeightDifference": 1 } // sale "partial" (D9)
  ```
- `GET billing/deposits?customsStatus=…` filtra por la columna en SQL; los valores no cambian.

**C12-F05-07 · Etiqueta y PDF del depósito (comportamiento)**
- La banda de importación: «MERCANCIA NACIONALIZADA» (legacy) o la de v2 si `Status == Nacionalizado`; si no, «SIN NACIONALIZAR» (`LabelStatus.cs:24-37`).
- El bloque de levantes suma los números del bloque con aceptación y fechas vacías; sale aunque no haya levantes (D20).

**C12-F05-08 · GET reports/inventory (nuevo)**
- **Política:** `InventoryReportAccess` (Admin, Bodega, CE, Facturación).
- **Petición (query):**
  ```jsonc
  {
    "pageIndex": 1, "pageSize": 20, "all": false,
    "sortField": "warehouseStorageNumber", "sortOrder": "desc", // lista blanca: warehouseStorageNumber, entryDate, productName, currentStock, entryWeightKg
    "warehouseStorageNumber": "2026IMP", "product": "cebolla", "releaseNumber": "IMP-2026",
    "customsStatus": "Nationalized,NotNationalized",        // lista
    "warehouseLocationIds": "…,…",                           // lista; incluye la del sistema
    "withBalance": true,                                      // «Solo con saldo»; por omisión true
    "pendingPlacement": false,                                // «Por ubicar»
    "operationModalityCode": "IMP", "importerId": "…", "customsAgencyId": "…", "transportCompanyId": "…",
    "entryDateFrom": "2026-12-01", "entryDateTo": "2026-12-21",   // D4
    "releaseDateFrom": null, "releaseDateTo": null,               // D4: productos con un levante en el rango
    "search": null                                                // solo el celular (D24)
  }
  ```
- **Respuesta 200:**
  ```jsonc
  {
    "items": [
      {
        "warehouseStorageId": "…", "importWarehouseStorageId": "…", // nulo fuera de importación
        "warehouseStorageNumber": "2026IMP00123", "warehouseStorageProductId": "…",
        "productNumber": 345, "productName": "Cebolla", "packagingName": "Sacos",
        "entryDate": "2026-12-10T08:30:00-05:00", "operationModalityCode": "IMP",
        "customsStatus": "Nationalized",            // nulo fuera de importación («—»)
        "releaseNumbers": ["IMP-1", "IMP-2"],        // D21: levantes y luego el bloque
        "currentStock": 300, "entryWeightKg": 15000, // nulo si no se conoce
        "mainLocation": { "code": "A-03", "quantity": 180 }, // nulo sin ubicación
        "otherLocationsCount": 1, "pendingPlacementQuantity": 20,
        "canManage": true                            // Bodega o Admin: muestra el ⋮ (D25)
      }
    ],
    "pageIndex": 1, "totalPages": 4, "totalCount": 71,
    "totals": { "products": 71, "deposits": 23, "currentStock": 18250, "entryWeightKg": 912400 }
  }
  ```
- **Errores:** 400 por un orden o un filtro de lista no válido.

**C12-F05-09 · GET reports/inventory/products/{warehouseStorageProductId} (nuevo)**
- **Política:** `InventoryReportAccess`.
- **Respuesta 200:**
  ```jsonc
  {
    "receivedQuantity": 400, "currentStock": 300, "reservedQuantity": 0, "availableQuantity": 300,
    "pendingToNationalize": 100,  // nulo fuera de importación
    "entryWeightKg": 15000, "pendingWeightKg": 3750, // D26; nulos si no se conocen
    "placements": [ { "code": "A-03", "quantity": 180 }, { "code": "PATIO-V", "quantity": 100 } ],
    "pendingPlacementQuantity": 20,
    "releases": [
      { "number": "IMP-1", "acceptanceNumber": "ACE-1", "releaseDate": "2026-12-12", "quantity": 300 },
      { "number": "IMP-9", "acceptanceNumber": null, "releaseDate": null, "quantity": null } // del bloque
    ],
    "lastMovements": [ { "date": "…", "type": "Salida", "quantity": 100, "reference": "…" } ], // hasta 3
    "warehouseStorageNumber": "2026IMP00123" // para «Ver todos»
  }
  ```
- **Errores:** 404 «El producto del depósito no existe.».

**C12-F05-10 · GET reports/inventory/customs (nuevo)**
- **Política:** `InventoryReportAccess`.
- **Petición:** `kind=nationalized|not-nationalized` (obligatorio) y los filtros de C12-F05-08, salvo paginación y `withBalance` (siempre con saldo).
- **Respuesta 200:**
  ```jsonc
  {
    "deposits": [
      {
        "warehouseStorageNumber": "2026IMP00123", "cargoManifestNumber": "CPI-…",
        "customsAgencyName": "…", "importerName": "…",
        "products": [
          {
            "productName": "Cebolla", "packagingName": "Sacos", "entryDate": "2026-12-10",
            "manifestNumber": "…", "receivedQuantity": 400, "currentStock": 300,
            "customsQuantity": 300, // nacionalizado o sin nacionalizar, según kind
            "locations": [ { "code": "A-03", "quantity": 180 } ], "pendingPlacementQuantity": 20
          }
        ],
        "totals": { "receivedQuantity": 400, "currentStock": 300, "customsQuantity": 300 }
      }
    ],
    "totals": { "receivedQuantity": 400, "currentStock": 300, "customsQuantity": 300 }
  }
  ```
- **Errores:** 400 «El tipo de exporte no es válido.».

**C12-F05-11 · GET reports/inventory/pdf (nuevo)**
- **Política:** `InventoryReportAccess`.
- **Petición:** `kind=general|nationalized|not-nationalized` y los filtros (el general respeta `withBalance`).
- **Respuesta 200:** `application/pdf`, nombre `inventario-general.pdf`, `inventario-nacionalizado.pdf` o `inventario-sin-nacionalizar.pdf` (D28).

**C12-F05-12 · Retirados**
- `GET reports/general-inventory`, `GET reports/general-inventory/locations`, `GET reports/nationalized-inventory` y `GET reports/nationalized-inventory/pdf` → 404.

**C12-F05-13 · administration/notification-types**
- 35 filas (34 de hoy + `DepositNationalized`).
- `DepositDenationalized`: evento nuevo, roles por omisión CE y Báscula. `DepositNationalized`: rol Báscula, sin correo.
- El ejecutor recuenta con `develop`: si f03 o f04 sumaron tipos, las cifras se corren.

**C12-F05-14 · PATCH y DELETE warehouse/locations/{id} (comportamiento)**
- **Política:** `ConfigurationAccess` (sin cambio).
- **Petición del PATCH:** la de hoy más `"code": "PATIO-V"` (opcional).
- **Errores nuevos:** los de D31 (400 y 409).
- **Efecto:** en la ubicación del sistema, renombra la fórmula en la misma transacción (D34).

**C12-F05-15 · GET warehouse/system-location (nuevo)**
- **Política:** `ActiveUser`.
- **Respuesta 200:** `{ "id": "f04b0001-5ab0-4e00-9000-000000000001", "code": "PATIO-V", "name": "PATIO-V" }`.

**C12-F05-16 · GET warehouse/receptions/{id} (aditivo)**
- Cada línea suma `"warehouseLocationIsSystem": true|false` (`WarehouseController.cs:120`).

**C12-F05-17 · Fórmulas (comportamiento)**
- `name` y el `label` de `ratePerVehicle` salen de la base y siguen el nombre configurado (D34).
- La explicación de `POST billing/formula-preview` y la de las facturas nuevas dicen «… por {k} camión(es) en {nombre}.» (D33).

### 3.3. Esquemas Zod y tipos

- `F/features/foreign-trade/contracts/release.ts`:
  - `depositCustomsStatusSchema = z.enum(["NotNationalized", "Nationalized"])` para el depósito;
  - `nationalizationStatusSchema` (tres) queda para el producto;
  - el resumen pierde `partial`.
- `F/features/foreign-trade/contracts/deposit.ts`: `nationalizedSwitch`, `canEditReleaseNumbers`, `releaseNumbers` (`{ id, number }[]`) y el estado del depósito con dos valores (`:82`, `:119`, `:161`, `:171-172`).
- Deposit sheet (`deposit-sheet.ts:9-10`, `:21`, `:51`) y trazabilidad (`traceability.ts:155`, `:179`): el estado del depósito con dos valores.
- `F/features/users/contracts/notification.ts:10-25`: suma `DepositNationalized`. `NOTIFICATION_TYPE_COUNT` pasa a 35 (o lo que dé el recuento).
- `F/features/reports/contracts/inventory.ts` (nuevo): fila, totales, fila abierta y exporte aduanero de C12-F05-08 a 10.
- `F/features/warehouse/contracts/location.ts`: `code` en la petición de edición; `systemLocationSchema`. La línea de la recepción suma `warehouseLocationIsSystem`.

## 4. Archivos que se tocan

### 4.1. Backend

| Archivo | Qué | Fase |
| --- | --- | --- |
| `B/Wms.Application/ForeignTrade/Common/Services/NationalizationRules.cs` | `DepositStatus` nueva (D2); `DepositCustomsStatus` (D9) | BE-1 |
| `B/Wms.Application/ForeignTrade/Common/Services/DepositCustomsStatusRefresher.cs`, `DepositCustomsStatusNotifier.cs` (nuevos) | D2, D16 | BE-1 |
| `B/Wms.Domain/Entities/ForeignTrade/ImportWarehouseStorage.cs`; su configuración | `NationalizedSwitch`, `ApplyCustomsStatus`; sale `RecalculateStatus` | BE-1 |
| `B/Wms.Application/ForeignTrade/Commands/SetDepositNationalized/` (nuevo); `ForeignTradeController.cs` | D8 | BE-1 |
| Ganchos de D13 (registro, edición y retiro de levantes, `ReleasesImporter`, recepciones, correcciones, ajustes, productos, anulación de la recepción) | Llamar el refresco y el aviso | BE-1 |
| `DepositOverviewReader.cs`, `ReleaseDepositRules.cs`, `GetReleasesHandler.cs`, `ReleaseDepositRowDto.cs`, `GetBillingDepositsQuery.cs`, `GetImportDepositDetailHandler.cs`, `ImportDepositDetailDto.cs`, `DepositSheetRules.cs`, `TraceabilityDtos.cs`, `DepositStageRules.cs` | D1, D2, D9, D10 | BE-1 |
| `LabelGenerationService.cs:85`, `:109`; `Pdf/LabelStatus.cs` | D12 | BE-1 |
| `B/Wms.Api/BackgroundJobs/DepositCustomsStatusStartupSync.cs` (nuevo) y su registro | D14 | BE-1 |
| `NotificationTypeCode.cs`, `NotificationTypeCatalog.cs` (y su comentario de resumen `:19-27`) | D3 | BE-1 |
| `B/Wms.Domain/Entities/ForeignTrade/ImportReleaseNumber.cs` (nuevo), su configuración y `AppDbContext` | D15 | BE-2 |
| `B/Wms.Application/ForeignTrade/Commands/AddReleaseNumber/`, `RemoveReleaseNumber/` (nuevos); `ForeignTradeController.cs` | D17 | BE-2 |
| `RegisterImportReleaseCommandHandler.cs`, `UpdateImportRelease…Handler`, `ReleaseDuplicateRules.cs`, `ReleaseDuplicateLookup.cs` | D18 | BE-2 |
| `Pdf/LabelNationalizationText.cs`; `V2LabelRenderer.cs:301-327`; `LegacyImportLabelRenderer.cs:134-150` | D20 | BE-2 |
| `B/Wms.Api/Controllers/v1/InventoryReportsController.cs`; `B/Wms.Application/Reports/Queries/GetInventory/` (nuevo; parte de `GetGeneralInventory`), `GetInventoryProduct/`, `GetCustomsInventory/` | D24 a D28 | BE-3 |
| `CustomsInventoryPdfService.cs` (desde `NationalizedInventoryPdfService.cs`); `InventoryPdfService.cs` (general, nuevo); su registro en DI | D28 | BE-3 |
| Borrar `NationalizedInventoryReportController.cs`, `GetNationalizedInventoryQuery.cs`, `GetGeneralInventory*` y sus DTO | D29 | BE-3 |
| `WarehouseLocation.cs`, su configuración; `Commands/Location/` (editar y borrar) | D31, D32 | BE-4 |
| `SystemLocationTexts.cs`, `ISystemLocationReader` (nuevos); `FormulaContext.cs`, `FormulaExplanation.cs:117-127`; `StorageBillingService.cs:131`; `PreviewFormulaHandler.cs:70` | D33 | BE-4 |
| `SeedDataExtensions.cs:525-531` | D32, D34 | BE-4 |
| `SetEntryStaysOnVehicleCommandHandler.cs:49`, `:57`; `CreateReceptionCommandHandler.cs:245`; `AgreementTemplateWorkbook.cs:489`; `AgreementTemplateCatalog.cs:67-68`; `LocationsImporter.cs:100-127` | D33, D35 | BE-4 |
| `WarehouseLocationsController.cs` (`system-location`); `ReceptionProjection.cs` y el DTO de la línea | D36 | BE-4 |

### 4.2. Frontend

| Archivo | Qué | Fase |
| --- | --- | --- |
| `F/features/foreign-trade/components/DepositReleasesStage.vue` y un componente nuevo `ReleaseNumbersBlock.vue` | Bloque «Números de levante (n)» con el interruptor, las fichas con ✕ y el campo con prefijo y «Agregar» (`#artboard-LevantesCE`) | FE-1 |
| `ReleaseEditableRow.vue:236-246` | Sugerencia (D19) | FE-1 |
| `F/features/foreign-trade/utils/release-quantity.ts` y sus usos | Base de lo recibido (D1) | FE-1 |
| `deposit-display.ts:67-83`; `DepositDetailHeader.vue:151-155`; `DepositListTable.vue:114-124`, `:174`, `:266-271`; `pages/foreign-trade/releases/index.vue:44-58`, `:82-86`, `:122`, `:153`, `:219-220` | Dos valores; el filtro sin `Partial` | FE-1 |
| Ficha (`deposit-sheet-display.ts:12-24`, `DepositSheetHeader.vue:36-40`); trazabilidad (`truck-file.ts:298`, `:434-435`) | Dos valores en el depósito | FE-1 |
| Contratos de §3.3 (`release.ts`, `deposit.ts`, `deposit-sheet.ts`, `traceability.ts`, `notification.ts`, `notification-type.ts`) y sus objetos de prueba (`FT/fixtures/administration/data/notification-type.ts`, `FT/fixtures/users/data/notification.ts`, `FT/unit/administration/notification-type-mocks.spec.ts`) | §3.3 | FE-1 |
| `F/pages/reports/inventory.vue` (nueva); `F/features/reports/components/Inventory*.vue` (tabla, fila abierta, popup de filtros, panel de ubicaciones); `F/features/reports/contracts/inventory.ts`; servicio y consultas | D22 a D27 | FE-2 |
| `F/components/layout/menu-model.ts:95`, `:154-159`, `:183`; `FT/unit/guards/list-pattern-routes.ts:39`, `:103`, `:105`; pruebas del menú | D22 | FE-2 |
| Borrar las tres páginas y lo huérfano de D23 | D23 | FE-2 |
| `F/features/reports/components/InventoryExportMenu.vue` (nuevo); `F/features/reports/utils/inventory-excel.ts` (nuevo, ExcelJS) | D28 | FE-3 |
| `F/pages/reports/inventory.vue` (móvil) | D30 | FE-3 |
| `F/features/warehouse/utils/on-vehicle-text.ts` (de f03); `F/features/warehouse/composables/useSystemLocation.ts` (nuevo) | D36, D37 | FE-4 |
| `DepositWarehouseStage.vue:77`, `:138-147`; `formula-form.ts:119`, `:151-160`; `formula-guide.ts:92-96`, `:199`; `FormulaSimulator.vue:225`; `line-calculation.ts:127`; `ReceptionDetail.vue:103` | D37 | FE-4 |
| `F/pages/admin/locations/index.vue:171-175`, `:192-193` | D37 | FE-4 |
| `FT/unit/guards/source-guards.spec.ts` | D38 | FE-4 |

### 4.3. Docs (fases I)

- Informe `D/planes/sprint-12/f05-inventario-levantes/informe-qa-s12-f05-inventario-levantes-AAAA-MM-DD.md` y `evidencias/`.
- §14 de este plan.
- `CHANGELOG.md` `[Unreleased]` de los dos repos, con la QA del usuario.

## 5. Esquema y migraciones

| Migración | Fase | Qué genera `dotnet ef` |
| --- | --- | --- |
| `AddDepositNationalizedSwitch` | BE-1 | Columna `nationalized_switch` (`boolean`, no nula, por omisión `false`) en `import_warehouse_storages`; `InsertData` de `DepositNationalized` en `notification_types` y de los roles (`DepositNationalized`, `Scale`) y (`DepositDenationalized`, `Scale`) en `notification_type_roles`; `UpdateData` del evento de `DepositDenationalized` |
| `AddImportReleaseNumbers` | BE-2 | Tabla `import_release_numbers` con sus índices (D15) |
| `SystemLocationPatioV` | BE-4 | `UpdateData` de la fila `f04b0001-…` de `warehouse_locations` (código y nombre `PATIO-V`) y de la fila `5b99753a-…` de `formula_types` (`name` y `parameter_schema`) |

- El estado guardado de los depósitos que ya existen lo corrige el arranque (D14), no la migración.
- Cada fase trae `develop` antes de generar la suya (f04 deja `AddDepositResponsibleAndEntryShippingForm`).

## 6. Pruebas

| Proyecto | Prueba (nueva o ajustada) | Escenario | Fase |
| --- | --- | --- | --- |
| `Wms.Tests` | `NationalizationRulesTests` (nuevas) | Interruptor activo → «Nacionalizado»; 100 % sobre lo recibido → «Nacionalizado»; parcial → «Sin nacionalizar»; recibido 0 en todos → «Sin nacionalizar»; tolerancia | BE-1 |
| `Wms.Tests` | `DepositCustomsStatusRefresherTests` (nuevas) | Transiciones con entidades en seguimiento (levante agregado antes de guardar) | BE-1 |
| `Wms.Tests` | `NotificationTypeCatalogTests`, `NotificationTypeUsageTests` (ajustadas) | 35 tipos; roles; Comercio Exterior; cada tipo se usa | BE-1 |
| `Wms.Tests` | Las del resumen, la etapa y Levantes (`DepositStageRulesTests`, `ReleaseDepositRules…`) | Base de lo recibido | BE-1 |
| `Wms.IntegrationTests` | `DepositNationalizedSwitchTests` (nueva) | `PUT …/nationalized`: 200, mismo valor sin cambios, 400 en Borrador y anulado, 403 para Bodega y Facturación, responsable escrito, aviso a Báscula | BE-1 |
| `Wms.IntegrationTests` | Una por gancho de D13 | El estado cambia y el aviso sale por transición; ninguno sin transición | BE-1 |
| `Wms.IntegrationTests` | `ExitAfterSwitchTests` (nueva) | Con el interruptor activo, la salida no pasa de lo levantado (D11) | BE-1 |
| `Wms.IntegrationTests` | `DepositCustomsStatusStartupSyncTests` (nueva) | Un depósito con levante parcial guardado «Nacionalizado» queda «Sin nacionalizar»; sin avisos ni auditoría; la segunda corrida no cambia nada | BE-1 |
| `Wms.IntegrationTests` | Lecturas de C12-F05-06 (ajustadas) | Dos valores en las listas, la ficha, la trazabilidad, Facturación y estadísticas; `Partial` → 400 | BE-1 |
| `Wms.Tests` | `PdfV2LabelTests`, `PdfDataRulesTests` (ajustadas) | Banda por el estado guardado (D12) | BE-1 |
| `Wms.Tests` | `ReleaseDuplicateRulesTests` (ajustadas), `ReleaseNumberRulesTests` (nueva) | Normalización; los tres 409 de D17 | BE-2 |
| `Wms.IntegrationTests` | `ReleaseNumbersTests` (nueva) | Agregar y quitar; 409; un levante con un número del bloque lo saca; retirar no lo devuelve; el número de otro bloque choca al registrar | BE-2 |
| `Wms.Tests` | `LabelNationalizationTextTests` (ajustada) | Números sin datos; bloque solo con números | BE-2 |
| `Wms.IntegrationTests` | `InventoryReportTests` (nueva; reemplaza `NationalizedInventoryReportTests` y `GeneralInventoryQueryValidatorTests`) | Filtros (cada uno), orden, `withBalance`, `pendingPlacement`, totales, `canManage`, fila abierta, exporte aduanero (ningún depósito en los dos), PDF de los tres tipos, 403 sin rol, 404 en las rutas viejas | BE-3 |
| `Wms.Tests` | `ClientHeaderFooterPdfTests.cs:204-234`, `ReportTotalsAndColumnsTests`, `ControllerAuthorizationTests.cs:48-51` (ajustadas) | Los PDF nuevos con encabezado y pie; políticas | BE-3 |
| `Wms.Tests` | `SystemLocationTextsTests`, `WarehouseLocationTests` (nuevas y ajustadas) | Renombrar el sistema; 400 y 409 de D31; textos | BE-4 |
| `Wms.IntegrationTests` | `SystemLocationRenameTests` (nueva) | Renombrar por Facturación (200) y por Bodega (403); la fórmula cambia en la misma transacción; la explicación nueva; el importador de ubicaciones con el código nuevo; la plantilla acepta el nombre nuevo, el alias y el código | BE-4 |
| `Wms.Tests` | `OnVehicleTextGuardTests` (nueva) | Ningún literal con la regex salvo el alias | BE-4 |
| Vitest | `ReleaseNumbersBlock.spec.ts` (nueva), `ReleaseEditableRow.spec.ts`, `DepositDetailHeader.spec.ts`, `deposit-display.spec.ts`, `release-quantity.spec.ts`, specs de la lista de Levantes y de la ficha (ajustadas) | Bloque, interruptor, sugerencia, dos valores, base de lo recibido | FE-1 |
| Vitest | `FT/components/reports/inventory.spec.ts` (nueva), `app-menu.spec.ts`, `AppMenu.spec.ts`, `AppMenuItem.spec.ts`, `list-pattern.spec.ts` (ajustadas) | Columnas, filtros, popup, fila abierta, ⋮ por rol, panel de ubicaciones, menú | FE-2 |
| Vitest | `inventory-excel.spec.ts`, `InventoryExportMenu.spec.ts` (nuevas) | Columnas de los tres Excel; los filtros llegan al PDF; tarjetas | FE-3 |
| Vitest | `on-vehicle-text.spec.ts`, `useSystemLocation.spec.ts`, `admin-locations.spec.ts`, `source-guards.spec.ts` | Textos con el nombre; fila del sistema; guardia | FE-4 |

**Filtros por fase:**
- BE-1: `dotnet test Wms.Tests --filter "FullyQualifiedName~Nationalization|FullyQualifiedName~NotificationType|FullyQualifiedName~DepositStage|FullyQualifiedName~ReleaseDeposit|FullyQualifiedName~Label"` y `dotnet test Wms.IntegrationTests --filter "FullyQualifiedName~Nationalized|FullyQualifiedName~CustomsStatus|FullyQualifiedName~Release|FullyQualifiedName~Exit|FullyQualifiedName~Billing|FullyQualifiedName~DepositSheet|FullyQualifiedName~Traceability|FullyQualifiedName~Notification"`.
- BE-2: `--filter "FullyQualifiedName~Release|FullyQualifiedName~Label"` en los dos proyectos.
- BE-3: `--filter "FullyQualifiedName~Inventory|FullyQualifiedName~Pdf|FullyQualifiedName~ControllerAuthorization|FullyQualifiedName~ReportTotals"`.
- BE-4: `--filter "FullyQualifiedName~Location|FullyQualifiedName~Formula|FullyQualifiedName~Agreement|FullyQualifiedName~Guard|FullyQualifiedName~StaysOnVehicle|FullyQualifiedName~Reception"`.
- FE-1: `yarn test test/unit/foreign-trade test/components/foreign-trade test/unit/administration test/unit/warehouse test/unit/traceability test/unit/guards`.
- FE-2 y FE-3: `yarn test test/components/reports test/unit/reports test/unit/layout test/components/layout test/unit/guards`.
- FE-4: `yarn test test/unit/warehouse test/components/warehouse test/unit/rates test/components/rates test/unit/billing test/unit/administration test/unit/guards`.
- Si una ruta no existe, el ejecutor usa la más cercana y la anota.

## 7. Casos QA

Datos inventados: placas `QAF501` a `QAF512`, números de levante `IMP-QA-…`, documentos `CP-F05-…`. Ambiente local (`D/procesos/verificacion-local.md`), con Báscula, Bodega, CE, Facturación y Admin. A 1440 px y, donde se dice, a 375 px.

| ID | Criterio de origen | Precondición | Pasos | Resultado esperado | Verificación |
| --- | --- | --- | --- | --- | --- |
| QA12-F05-001 | RQ-226 (1.º) | Depósito de importación confirmado | CE agrega dos números en «Números de levante» y quita uno | El bloque muestra «Números de levante (1)»; el prefijo viene precargado; nada más se pide | Pantalla y API |
| QA12-F05-002 | RQ-226 (2.º) | El de 001 | Mirar saldos, avance y etiquetas | Los saldos y el avance no cambian; el número no lleva etiqueta ni marca | Pantalla |
| QA12-F05-003 | RQ-226 (3.º) | Número `IMP-QA-001` en el bloque | En la fila de un levante nuevo, digitar `IMP-QA` | Se sugiere `IMP-QA-001`; no se llena solo | Pantalla |
| QA12-F05-004 | RQ-226 (4.º) | El de 003 | Guardar el levante con `IMP-QA-001` | El número sale del bloque; retirar el levante no lo devuelve | Pantalla y API |
| QA12-F05-005 | D17 | Número en el bloque del depósito A | Agregarlo en el depósito B; registrar un levante con él en B | 409 con «ya está en el depósito A» en los dos | API |
| QA12-F05-006 | RQ-227 (1.º) | Depósito con un levante y dos números en el bloque; otro solo con números | Imprimir la etiqueta (v2 y legacy) | El bloque lista los números con la aceptación y las fechas vacías; en el segundo depósito el bloque sale | PDF |
| QA12-F05-007 | RQ-227 (2.º) | El de 006 | Abrir Inventario, su fila abierta y sus exportes | La columna «Levantes» muestra los números sin marca; el filtro «Levantes» los encuentra | Pantalla, PDF y Excel |
| QA12-F05-008 | RQ-228 (1.º) | Depósito confirmado | Entrar como CE, como Admin y como Facturación | CE y Admin ven el interruptor «Nacionalizado» junto al bloque; `PUT …/nationalized` con Facturación o Bodega → 403 | Pantalla y API |
| QA12-F05-009 | RQ-228 (2.º) | Depósito con levante parcial | Activar el interruptor | El depósito pasa a «Nacionalizado»; al desactivarlo vuelve a «Sin nacionalizar» | Pantalla |
| QA12-F05-010 | RQ-228 (2.º); D1 | Depósito sin interruptor | Registrar levantes hasta cubrir todo lo recibido | Pasa a «Nacionalizado» al 100 %; con un levante parcial queda «Sin nacionalizar» | Pantalla y API |
| QA12-F05-011 | RQ-228 (3.º) | Un depósito de cada estado | Revisar la etiqueta, las listas y el encabezado de CE, la ficha del QR, el filtro de Facturación, las estadísticas e Inventario | Dos valores en todos; ningún «Parcial» de depósito; la lista de Levantes no ofrece «Parcial» | Pantalla y PDF |
| QA12-F05-012 | RQ-228 (4.º) | Depósito con el interruptor activo y un producto al 50 % | Abrir la etapa Levantes | Cada producto conserva su avance; la etapa sigue pendiente | Pantalla |
| QA12-F05-013 | RQ-228 (5.º); AF-243 | El de 012 | Crear una salida por más de lo levantado | No deja: el tope son los levantes del producto | Pantalla y API |
| QA12-F05-014 | RQ-229 (1.º) | Usuario de Báscula conectado | Nacionalizar un depósito por el interruptor y otro por el 100 % | Báscula recibe «Depósito nacionalizado» en la app las dos veces, sin correo | Pantalla |
| QA12-F05-015 | RQ-229 (2.º) | Depósitos de 014 | Desactivar el interruptor; retirar el levante que completaba el 100 % | Báscula (y CE) reciben «Depósito sin nacionalizar» | Pantalla |
| QA12-F05-016 | RQ-229 (3.º) | Admin | Administración › Notificaciones | Los dos tipos se ven y se configuran (roles y correo); quitar Báscula de uno deja de avisarle | Pantalla |
| QA12-F05-017 | RQ-230 (menú y roles) | Los cuatro roles y Báscula | Abrir el menú; entrar a las rutas viejas | Una sola entrada «Inventario» en Reportes; sin Bodega › Inventario ni «Inventario nacionalizado»; los cuatro roles ven todos los depósitos; Báscula no la ve; las rutas viejas no existen | Pantalla |
| QA12-F05-018 | RQ-230 (barra) | Inventario | Pulsar «Escanear etiqueta» y «Ubicaciones» | El lector abre; el panel muestra Ubicación, Capacidad, «Disponible» Sí/No y «Sistema» en `PATIO-V`; «Ver contenido» solo para Bodega y Admin | Pantalla |
| QA12-F05-019 | RQ-230 (exportar) | Un filtro aplicado (importador) | Cada rol descarga los seis exportes | Los seis respetan el filtro; los cuatro roles pueden | PDF y Excel |
| QA12-F05-020 | RQ-230 (filtros de columna) | Datos variados | Filtrar por Depósito, Producto, Levantes, Estado y Ubicación | Cada filtro actúa en el servidor; sin búsqueda general | Pantalla y API |
| QA12-F05-021 | RQ-230 (popup); D4 | — | «Filtros»: modalidad, importador, agencia, transportadora, fecha de ingreso y de levante; «Limpiar filtros» | Se aplican al elegir; «Filtros (n)» cuenta los activos | Pantalla |
| QA12-F05-022 | RQ-230 («Solo con saldo», «Por ubicar») | Un producto sin saldo y otro por ubicar | Abrir; apagar «Solo con saldo»; activar «Por ubicar» | Abre con saldo; sin él aparece el producto sin saldo; «Por ubicar» deja solo lo que falta ubicar | Pantalla |
| QA12-F05-023 | RQ-230 (fila) | Producto de importación y otro de exportación | Mirar las filas | Depósito; producto con embalaje e «Ingreso {fecha}»; Estado («—» en exportación); Levantes con «+n»; Saldo; Peso de ingreso; Ubicación con «+n» y «n por ubicar» | Pantalla |
| QA12-F05-024 | RQ-230 (⋮) | — | Entrar como Bodega, Admin, CE y Facturación | El ⋮ con «Ubicaciones» y «Registrar novedad» solo para Bodega y Admin; los dos funcionan | Pantalla |
| QA12-F05-025 | RQ-230 (totales) | Filtro con varios depósitos | Mirar el pie y la barra | Totales de Saldo y Peso de ingreso del filtro completo; «n productos · n depósitos» | Pantalla |
| QA12-F05-026 | RQ-230 (fila abierta) | Producto con ubicaciones, levantes, números y movimientos | Abrir la fila | Cantidades (recibido, saldo, reservado, disponible, por nacionalizar) con los dos pesos; «Dónde está» con «Por ubicar»; levantes y números con «—»; tres movimientos | Pantalla |
| QA12-F05-027 | RQ-230 («Ver todos») | El de 026 | Pulsar «Ver todos» | Abre Movimientos por depósito con ese depósito | Pantalla |
| QA12-F05-028 | RQ-230 (móvil) | 375 px | Abrir Inventario, buscar y abrir una tarjeta | Tarjetas con el mismo detalle; un solo buscador; «Más filtros» abre el popup; «Exportar», «Escanear» y «Ubicaciones» | Pantalla |
| QA12-F05-029 | RQ-230 (diseño) | 1440 px | Comparar con `#artboard-Inventario`, `-Exportar`, `-Ubicaciones` y `-Movil` | Cumple con el diseño aprobado | Capturas |
| QA12-F05-030 | RQ-231 (1.º) | Base recién migrada | Recorrer pantallas, reportes, exportes, la ficha del QR e intentar borrar la ubicación del sistema | Código y nombre `PATIO-V` en todos; el aviso de que no se borra dice `PATIO-V` | Pantalla, PDF y Excel |
| QA12-F05-031 | RQ-231 (2.º) | — | Buscar «sobre el vehículo» y «sobre vehículo» en Inventario y sus exportes | No aparece | Pantalla, PDF y Excel |
| QA12-F05-032 | RQ-231 (3.º); D39 | Depósito con la fórmula «Descargada o en PATIO-V» y un camión con la marca | Facturar el período | Mismo importe que antes de f05; «¿Cómo se calculó?» dice «… en PATIO-V» | Pantalla |
| QA12-F05-033 | M-219 | Admin | Renombrar la ubicación del sistema a `PATIO-Q`; buscarla en Recepción (el interruptor y el detalle), CE (etapa Bodega), Inventario (columna, panel, exportes), la ficha del QR y Tarifas (nombre de la fórmula, parámetro, guía y simulador), y en «¿Cómo se calculó?» y la plantilla de acuerdos; volver a `PATIO-V` | Todos dicen `PATIO-Q`; en ninguna parte sale «sobre el vehículo»; los textos ya guardados no cambian; al terminar, `PATIO-V` | Pantalla, PDF y Excel |
| QA12-F05-034 | M-219 (permisos) | Facturación y Bodega | Renombrar el sistema; intentar borrarlo o marcarlo no disponible; cambiar el código de otra ubicación | Facturación puede renombrar (Bodega no ve la página); borrar y desactivar → 409; otra ubicación → 400 | Pantalla y API |
| QA12-F05-035 | D5, D35 | Plantilla con «Descargada o sobre vehículo» y otra con «Descargada o en PATIO-V» | Importar las dos | Las dos se aceptan | Pantalla |
| QA12-F05-036 | R9, D35 | Archivo de ubicaciones del legacy con `PATIO-V` y con `SOBRE-VEHICULO` | Importar | La fila `PATIO-V` se rechaza con el mensaje de D35; `SOBRE-VEHICULO` entra como una ubicación más | Pantalla |
| QA12-F05-037 | RQ-232 (1.º) | Depósitos «Nacionalizado» y «Sin nacionalizar» con saldo | Exportar el nacionalizado | Solo los «Nacionalizado» de importación con saldo | PDF y Excel |
| QA12-F05-038 | RQ-232 (2.º) | Los de 037 | Exportar el no nacionalizado | Solo los «Sin nacionalizar»; ningún depósito sale en los dos | PDF y Excel |
| QA12-F05-039 | RQ-232 (formato) | Los de 037 | Revisar los dos | Por depósito con encabezado (depósito, CPI, intermediario, importador); por mercancía embalaje, fecha de ingreso, manifiesto, ingreso, existencia, lo nacionalizado o sin nacionalizar y la ubicación con cantidades; totales; firmas en el PDF | PDF y Excel |
| QA12-F05-040 | RQ-232 (4.º) | — | Exportar el general | Lleva la ubicación de cada mercancía | PDF y Excel |
| QA12-F05-041 | S1 | Bodega y Facturación | Descargar el nacionalizado; pedir las rutas viejas | Pueden; las viejas → 404 | API |
| QA12-F05-042 | M-205; D14 | Base con un depósito de levante parcial guardado «Nacionalizado» antes de f05 | Arrancar el API | Queda «Sin nacionalizar» sin avisos ni auditoría; reiniciar no cambia nada | Pantalla, API y log |

## 8. Transición de datos

- **Esquema y semilla:** las tres migraciones de §5, en el `migrate` del L2.
- **Estado de los depósitos que ya existen:** el arranque (D14) los recalcula una vez con la regla nueva. Los de levantes parciales pasan a «Sin nacionalizar» (M-205). No se cuentan ni se revisan en staging.
- **Ubicación del sistema:** pasa a `PATIO-V` con la migración (§3.3, fila 4). Desde ahí la cambia el usuario.
- **Fórmula:** su nombre y su rótulo pasan a «… en PATIO-V» con la migración y siguen al nombre configurado.
- **Textos guardados** (auditoría, avisos enviados, explicaciones de facturas ya calculadas): no se reescriben (S9).
- **Etiquetas ya impresas:** no cambian.
- **Avisos:** `DepositDenationalized` suma Báscula a sus roles. Si un administrador ya la había agregado, la migración choca (R4).

## 9. Fases

BE y FE avanzan en paralelo, una fase por sesión, cada una en su repo: BE-1 ‖ FE-1, BE-2 ‖ FE-2, BE-3 ‖ FE-3, BE-4 ‖ FE-4. Dentro de cada repo, en orden. Las dos I entran cuando cerraron las ocho, una detrás de la otra.

| Fase | Parte | Contenido | Criterio de salida | Estado |
| --- | --- | --- | --- | --- |
| BE-1 | BE | Estado, interruptor y avisos: D1 a D3, D7 a D14, D16; migración `AddDepositNationalizedSwitch`; pruebas de BE-1 de §6. Primero la lista de ganchos de D13, anotada en §14 | §6.1 del plan maestro con los filtros de BE-1; una prueba por gancho; C12-F05-01 (sin `releaseNumbers`), 04, 05, 06, 07 (banda) y 13 con su prueba de integración; `has-pending-model-changes` limpio; commit y push | Hecha (BE `26600b55`) |
| BE-2 | BE | Números de levante: D15, D17, D18, D20, D21; migración `AddImportReleaseNumbers` | §6.1 con los filtros de BE-2; C12-F05-01 completo, 02, 03, 05 y 07 (bloque) con su prueba; commit y push | Hecha (BE `fa8c5d8f`) |
| BE-3 | BE | Inventario y exportes: D22 (API), D24 a D29, S1 | §6.1 con los filtros de BE-3; C12-F05-08 a 12 con su prueba; commit y push | Hecha (BE `dbfdefe2`) |
| BE-4 | BE | M-219: D31 a D36, D38 (BE), D39; migración `SystemLocationPatioV` | §6.1 con los filtros de BE-4; guardia en verde; C12-F05-14 a 17 con su prueba; commit y push | Hecha (BE `e9331959`) |
| FE-1 | FE | CE: D1 (FE), D9, D10, D19; el bloque y el interruptor; dos valores en listas, encabezado, ficha y trazabilidad; el filtro de Levantes; los contratos de §3.3 de CE y avisos | §6.2 del plan maestro; lista de revisión de `patrones-de-interfaz.md` §3 en la etapa Levantes y el encabezado; commit y push | Hecha (FE `a0ce1b1d`) |
| FE-2 | FE | Reportes › Inventario de escritorio: D22 a D27; menú y borrados (D23) | §6.2; lista de revisión en la página; grep de los huérfanos sin resultados; commit y push | Hecha (FE `89226028`) |
| FE-3 | FE | Exportar y móvil: D28 (Excel y descarga de PDF) y D30 | §6.2; lista de revisión en el menú «Exportar» y las tarjetas; commit y push | Hecha (FE `043b063e`) |
| FE-4 | FE | M-219: D36 (FE), D37 y D38 (FE) | §6.2; guardia en verde; ningún texto de la regex en `app/`; commit y push | Hecha (FE `23c1d276`) |
| I-1 | BE, FE, docs | Trae `develop`; conecta CE, avisos y M-219 contra el API real; corre los filtros de BE-1, BE-2, BE-4, FE-1 y FE-4, `yarn typecheck`, `yarn lint` de lo tocado y `yarn build`; QA12-F05-001 a 016, 030 a 036 y 042 | Esos casos en PASA; cifras antes y después; registro en §14; commit y push | Hecha (FE `21c1d02e`) |
| I-2 | BE, FE, docs | Conecta Inventario y exportes; QA12-F05-017 a 029 y 037 a 041 a 1440 y 375 px; repite 011 y 033 sobre Inventario; lista de revisión otra vez; informe de QA con evidencias; **se detiene para la QA del usuario**. Con su visto bueno: `CHANGELOG.md` `[Unreleased]` en los dos repos y fusión en `develop` con `--no-ff`, después de f04 y con el L1 en staging como `rc.10` | Los 42 casos en PASA; QA del usuario; fusión | Hecha; QA del usuario aprobada y fusionada en `develop` el 2026-12-21 (BE `60c6a367`, FE `ee08d76d`) |

## 10. Riesgos

| # | Riesgo | Mitigación |
| --- | --- | --- |
| R1 | **Choque con f03:** el helper de la marca y los modales de recepción | f05 parte de `develop` con f03; FE-4 cambia el helper, no lo recrea. Si f03 lo nombró distinto o dejó textos fuera de él, FE-4 se detiene y pregunta |
| R2 | **Choque con f04:** etiqueta, ficha, encabezado, `WarehouseStorage` y el responsable | f05 parte de `develop` con f04. Las fases confirman con grep `LabelGenerationService.cs`, `V2LabelRenderer.cs`, `DepositDetailHeader.vue`, `deposit-sheet-display.ts` y `RecordForeignTradeEdit`; si cambiaron de forma, se detienen y preguntan |
| R3 | **Migraciones y snapshot** con f04 (y luego f07 a f10) | Cada fase BE trae `develop` antes de generar. Si `develop` trae una migración nueva después de generar la suya, la regenera con `dotnet ef` |
| R4 | `InsertData` del rol Báscula en `DepositDenationalized` choca si un administrador ya lo agregó | Antes del `migrate` del L2, la sesión que despliega revisa en el respaldo (no en staging) si existe la fila; si existe, avisa al usuario antes de seguir |
| R5 | Código `PATIO-V` ya usado por otra ubicación en staging | El índice único hace fallar la migración. Misma revisión en el respaldo antes del `migrate`; si existe, el usuario decide el código inicial |
| R6 | **Un frente posterior vuelve a sembrar la fórmula o la ubicación** (f07 u f08 tocan `SeedDataExtensions.cs`) y regresa el nombre a `PATIO-V` | D32: comentario en la semilla; la prueba `SystemLocationRenameTests` lo cubre; f07 y f08 lo leen en su plan (§2.1 del plan maestro) |
| R7 | El PDF nacionalizado deja de listar los levantes debajo de cada mercancía | Lo pide el formato de RQ-232; los números siguen en Inventario y en el general (RQ-227) |
| R8 | El refresco no ve un levante agregado antes de guardar si consulta la base | D2 y D13: trabaja con las entidades en seguimiento; `DepositCustomsStatusRefresherTests` lo fija |
| R9 | Un gancho que cambia lo recibido sin refrescar deja el estado viejo | D13: lista por grep y una prueba por gancho; el arranque (D14) corrige lo que quede en cada despliegue |
| R10 | La base del 100 % cambia de lo ingresado a lo recibido (D1): un depósito con lo recibido menor que lo ingresado se ve al 100 % antes que hoy | Decisión del usuario; el tope del levante ya usaba lo recibido |
| R11 | Los conteos del plan maestro (R9: 33 y 17 archivos) no coinciden | §1.5 tiene la lista real; las guardias deciden |
| R12 | `formula-guide.ts:95` reproduce la hoja del legacy («MCIA SOBREVEHICULO») | D37: el ejemplo pasa a «MCIA EN {nombre}»; la guardia lo atrapa |
| R13 | La DIAN no permite dejar mercancía sobre el vehículo (M-215, R15 del plan maestro) | Decisión del cliente; el nombre lo cambia el usuario |

## 11. Fuera de alcance

- La banda de inspección, «Ampara», la ficha con «Inspección física» y el responsable (f04).
- Los modales de recepción, la firma y el historial de recepciones (f03).
- «Póliza» y el resto del menú de Reportes (f06); el menú del Auditor y las estadísticas (f10).
- El filtro y el tipo de Facturación (f07), salvo que lean la columna.
- Retirar `warehouse/inventory/*` del API y redirigir las rutas viejas.
- Reescribir textos guardados (S9) o datos de staging (§7 del plan maestro).
- Igualar los topes de código y nombre de las ubicaciones entre el frontend (30 y 100) y el backend (50 y 200).

## 12. Prompts por parte

- Backend: `planes/sprint-12/f05-inventario-levantes/prompt-s12-f05-inventario-levantes-backend-2026-12-21.md`.
- Frontend (maquetación): `planes/sprint-12/f05-inventario-levantes/prompt-s12-f05-inventario-levantes-frontend-2026-12-21.md`.
- Integración: `planes/sprint-12/f05-inventario-levantes/prompt-s12-f05-inventario-levantes-integracion-2026-12-21.md`.

**Cómo lanzarlas:**
1. Cuando f04 esté en `develop`, una sesión con el prompt de backend («Ejecuta BE-1») y otra con el de frontend («Ejecuta FE-1»), a la vez, cada una en su repo, con Opus 5.5 alto.
2. Al cerrar cada una, una sesión nueva por fase: BE-2 ‖ FE-2, BE-3 ‖ FE-3, BE-4 ‖ FE-4.
3. Cuando cierren las ocho, una sesión con el prompt de integración («Ejecuta I-1») y, al cerrarla, otra («Ejecuta I-2»).
4. La fusión en `develop` espera la QA del usuario, f04 en `develop` y el L1 en staging como `rc.10`.

## 13. Mensajes de commit sugeridos

- BE-1: `feat(comercio-exterior): estado aduanero de dos valores con interruptor «Nacionalizado» y avisos a Báscula (DEC-126, s12-f05, BE-1)`
- BE-2: `feat(comercio-exterior): números de levante sin datos en el depósito y en la etiqueta (DEC-126, s12-f05, BE-2)`
- BE-3: `feat(reportes): inventario en una vista con tres exportes (DEC-126, s12-f05, BE-3)`
- BE-4: `feat(bodega): ubicación del sistema con nombre configurable, PATIO-V al inicio (DEC-126, s12-f05, BE-4)`
- FE-1: `feat(comercio-exterior): bloque de números de levante, interruptor y estado de dos valores (DEC-126, s12-f05, FE-1)`
- FE-2: `feat(reportes): Reportes › Inventario en una vista (DEC-126, s12-f05, FE-2)`
- FE-3: `feat(reportes): exportes del inventario y vista móvil (DEC-126, s12-f05, FE-3)`
- FE-4: `feat(bodega): textos de la ubicación del sistema con el nombre configurado (DEC-126, s12-f05, FE-4)`
- I-1 e I-2 (código, si lo hay): `fix(inventario): integración de f05 (DEC-126, s12-f05, I-n)`
- I-2 (docs): `docs(sprint-12): informe de QA de f05 «Inventario y levantes»`
- Fusión: `Merge branch 's12/f05-inventario-levantes' into develop`

## 14. Registro de ejecución

| Fase | Estado | Commit | Notas |
| --- | --- | --- | --- |
| BE-1 | Hecha (2026-12-21) | BE `26600b55` | Rama `s12/f05-inventario-levantes` desde BE `develop` `82b70eb5`. **Hecho:** `NationalizedSwitch` y estado guardado con la regla de D2 (`NationalizationRules.DepositStatus`, `DepositCustomsStatus` de dos valores); `DepositCustomsStatusRefresher` (entidades en seguimiento, R8) y `DepositCustomsStatusNotifier` (después del commit, en try/catch) en los 12 ganchos de abajo; C12-F05-04 `PUT imports/{id}/nationalized` (`SetDepositNationalizedCommand`, `ForeignTradeAccess`, `RecordForeignTradeEdit` solo si cambia); C12-F05-01 con `nationalizedSwitch`, `canEditReleaseNumbers` y el estado de dos valores (sin `releaseNumbers`, que es de BE-2); lecturas de C12-F05-06 desde la columna (Levantes con `Partial` → 400 y resumen sin `partial`, filtro en SQL; lista de depósitos, ficha, trazabilidad, Facturación y estadísticas); base de lo recibido en el estado del producto, la diferencia de peso y el avance de la etapa (D1, D10); banda por el estado guardado en la etiqueta y la tarjeta por vehículo (`LabelStatusRules.ForImport`, D12); `DepositNationalized` (35 tipos) y roles de `DepositDenationalized` (Báscula y CE, D3); el retiro deja de avisar por su cuenta y conserva su mensaje (D16); `DepositCustomsStatusStartupSync` (D14, `ExecuteUpdate`, sin auditoría ni avisos); migración `AddDepositNationalizedSwitch` (columna, tipo nuevo, roles y evento; coincide con §5). **Pruebas nuevas:** `DepositNationalizedSwitchTests` (11), `DepositCustomsStatusHookTests` (12: una por gancho; G4 lo cubren las del interruptor), `DepositCustomsStatusRefresherTests` (3), `DepositCustomsStatusStartupSyncTests`, `ExitAfterSwitchTests` (D11: 409 «nacionalizado disponible»), `NationalizedLabelBandTests`, `NationalizedReadsTests`; ajustadas `ReleaseDepositsEndpointTests`, `BillingDepositsTests` (el depósito nacionalizado ahora con el interruptor), `DepositSheetTests`, `DepositDetailStagesTests`, `NotificationTypesEndpointTests` y en `Wms.Tests` las de reglas, catálogo, banda y `ReleaseStateGuardTests`. **Cifras:** filtro BE-1 de `Wms.Tests` antes 246, después 249; `Wms.Tests` completo antes 4241, después 4257; filtro BE-1 de `Wms.IntegrationTests` antes 653, después 683; `Wms.IntegrationTests` completo antes 1466, después 1496 (antes en `develop` `82b70eb5`); todo en verde, `dotnet build` sin errores, `has-pending-model-changes` limpio. Una corrida del filtro de integración tuvo una falla intermitente en `ReleaseDepositsEndpointTests.QA2_F05_031_Summary…` que no se repitió (pasó sola dos veces, en la suite completa y en la corrida siguiente del filtro, 683/683); sin causa identificada. `InvoicePaymentsTests.M7` y `ExitCustomerRequiredTests` no fallaron esta vez. **DEC-002:** D7 pide confirmados o cerrados, pero `EnsureCanRegister` rechaza Cerrado: `ReleaseStateGuard.EnsureCanEditCustomsData` admite Confirmado y Cerrado y usa los mensajes del registro en Borrador y anulado. **Desvíos de §6:** `DepositCustomsStatusRefresherTests` va en `Wms.IntegrationTests` (depende de EF; `Wms.Tests` no tiene proveedor). G7 sale de la lista (abajo). **Observación para FE/I:** en Levantes (vista 2) solo el estado y la diferencia de peso pasan a lo recibido; `enteredQuantity`, el % y el saldo de la fila siguen sobre lo ingresado, como cita el plan. **Citas movidas** (solo de línea): las de G1 a G3 anotadas abajo. |
| BE-2 | Hecha (2026-12-21) | BE `fa8c5d8f` | Rama `s12/f05-inventario-levantes` sobre BE-1 (`26600b55`); `develop` (`82b70eb5`) ya estaba incluido, sin nada que fusionar. **Hecho:** entidad `ImportReleaseNumber` (`import_release_numbers`, `IAuditable`; número tal como se digitó y recortado, `NormalizedNumber` con la regla de `ReleaseDuplicateRules`, que ahora la toma de la entidad; índice único por depósito y número normalizado, y otro por número normalizado; borrado en cascada) y `ImportWarehouseStorage.ReleaseNumbers` (D15); C12-F05-02 `POST imports/{id}/release-numbers` y C12-F05-03 `DELETE imports/{id}/release-numbers/{numberId}` (`AddReleaseNumberCommand`, `RemoveReleaseNumberCommand`; `ForeignTradeAccess`, el estado de D7 con `ReleaseStateGuard.EnsureCanEditCustomsData`, `RecordForeignTradeEdit`, devuelven el detalle; los tres 409 y los 400 y 404 con los mensajes literales de §3.2; no tocan el estado aduanero) (D17); el índice único queda en `ConstraintNames`/`UniqueViolationMessages` como respaldo 409 ante carreras; C12-F05-01 completo con `releaseNumbers` en orden de creación; registro y edición de levantes sacan del bloque el número normalizado en el mismo guardado (`ReleaseNumberBlock.TakeAsync`) y el duplicado mira los bloques de los demás depósitos (409 «… ya está en el depósito {m}.»); retirar no lo devuelve (D18); `LabelNationalizationText.For(releases, blockNumbers)`: los números del bloque van después de los levantes, tal cual, con aceptación y fechas vacías, y con solo números el bloque sale; en la etiqueta y en la tarjeta por vehículo, v2 y legacy, sin cambios en los dibujos (D20); D21 en el inventario general de hoy (`GetGeneralInventoryHandler`, la base de BE-3): los números de los levantes y después los del bloque, sin repetir, con la regla pura `ReleaseNumberRules.Combine`. **D1 en Levantes (vista 2), pedido por el orquestador:** la cantidad, el % y el saldo de cada fila pasan a lo recibido (`ReleaseDepositRules`; `ReleaseProductInput` pierde lo ingresado y el lector deja de leerlo). El campo `enteredQuantity` conserva su nombre en el contrato y ahora trae lo recibido; **para FE/I:** la columna «Cantidad ingresada» de la lista y de su Excel muestra lo recibido. Migración `AddImportReleaseNumbers` (tabla e índices; coincide con §5), aplicada en la base local. **Pruebas nuevas:** `ReleaseNumbersTests` (19: agregar y quitar con responsable y sin cambio de estado; Admin; 403 de Bodega, Facturación y Báscula; 400 vacío y de más de 100; 400 en Borrador y anulado; 404; los tres 409; el levante registrado o editado saca el número y el retiro no lo devuelve; el número de otro bloque choca al registrar; etiquetas legacy y v2 con solo bloque y con levantes y bloque; D21 en el inventario general; D1 en la lista de Levantes con lo recibido bajado por un ajuste), `ReleaseNumberRulesTests` (10); ajustadas `ReleaseDuplicateRulesTests` (+3), `ReleaseDepositRulesTests` (+2, lo recibido) y `PdfDataRulesTests` (+3, el bloque en la etiqueta). **Cifras:** filtro BE-2 de `Wms.Tests` antes 284, después 301; `Wms.Tests` completo antes 4257, después 4275; filtro BE-2 de `Wms.IntegrationTests` antes 70, después 89; `Wms.IntegrationTests` completo antes 1496, después 1515 (antes en BE `26600b55`); todo en verde, `dotnet build` sin errores, `has-pending-model-changes` limpio. `ReleaseDepositsEndpointTests.QA2_F05_031_Summary…` no falló en ninguna corrida de BE-2. **DEC-002:** con solo números del bloque, el legacy dice «N Aceptacion: N/A» (no hay aceptaciones) y lista los números sin fecha en «Levantes»; el registro de un levante con el número de un levante de otro depósito conserva su mensaje de hoy («… ya está registrado en el depósito {m}.») y el del bloque de otro depósito usa el de §3.2. **Para BE-3:** el filtro «Levantes» de `GET reports/inventory` busca también en `import_release_numbers` y la columna usa `ReleaseNumberRules.Combine` (D21). **Citas:** las de BE-2 en §1.2 y §4.1 estaban bien; `V2LabelRenderer.cs:301-327` y `LegacyImportLabelRenderer.cs:134-150` no cambian porque pintan lo que da `LabelNationalizationText`. |
| BE-3 | Hecha (2026-12-21) | BE `dbfdefe2` | Rama `s12/f05-inventario-levantes` sobre BE-2 (`fa8c5d8f`); `develop` (`82b70eb5`) ya estaba incluido, sin nada que fusionar. **Hecho:** `InventoryReportsController` con C12-F05-08 `GET reports/inventory`, C12-F05-09 `GET reports/inventory/products/{id}`, C12-F05-10 `GET reports/inventory/customs?kind=nationalized|not-nationalized` y C12-F05-11 `GET reports/inventory/pdf?kind=general|nationalized|not-nationalized`, los cuatro con `InventoryReportAccess` (Administración, CE, Bodega y Facturación; S1); `incoming-by-product` no cambia. Las consultas (`GetInventory`, `GetInventoryProduct`, `GetCustomsInventory`, `GetInventoryPdf`) leen con `InventoryReportReader` (filtros en SQL, totales del filtro completo, página y detalle por lotes) y las reglas puras van en `InventoryReportRules` y `ParsedInventoryFilters`. Filtros: depósito, producto (nombre, descripción sin tildes o número), «Levantes» (levantes y bloque, `import_release_numbers`; pendiente de BE-2), estado aduanero guardado, ubicaciones (posiciones con cantidad > 0), modalidad, importador, agencia, transportadora (camiones no anulados), fecha de ingreso, fecha de levante, búsqueda única, «Solo con saldo» (`withBalance`, por defecto sí) y «Por ubicar» (saldo − ubicado > 0). Orden por lista blanca: `warehouseStorageNumber` (por defecto, descendente), `entryDate`, `productName`, `currentStock`, `entryWeightKg`; otro campo da 400. La columna Levantes usa `ReleaseNumberRules.Combine` (D21). El peso de ingreso de la fila y su total salen de la misma regla (`NationalizationRules.EntryWeight` y `StorageMerchandiseWeight`; el total, con la expresión SQL equivalente, comprobada por prueba). `canManage` es verdadero solo para Bodega y Administración. Fila abierta: recibido, saldo, reservado, disponible, «Por nacionalizar» y peso pendiente (solo IMP), ubicaciones con «Por ubicar», levantes y después los números del bloque (sin aceptación, fecha ni cantidad) y los 3 últimos movimientos; 404 «El producto del depósito no existe.». Exporte aduanero: solo IMP con saldo y estado guardado, por depósito (número descendente) con CPI, intermediario e importador; «Nacionalizado» = todo lo levantado y «Sin nacionalizar» = recibido − levantado (`NationalizationBalance.PendingToNationalize`); ningún depósito sale en los dos. PDF (D28): `CustomsInventoryPdfService` (desde `NationalizedInventoryPdfService`, `git mv`) con los títulos de D28, el resumen de filtros y la hora en el encabezado, las columnas Mercancía, Embalaje, Fecha de ingreso, Manifiesto, Ingreso, Existencia, Nacionalizado/Sin nacionalizar y Ubicación, totales por depósito y generales, y las firmas «Jefe de Bodega» y «Recibí conforme» (ya no lista los levantes); `InventoryPdfService` nuevo para el general (respeta «Solo con saldo»), con cada ubicación y su cantidad y «Por ubicar: n». Nombres: `inventario-general.pdf`, `inventario-nacionalizado.pdf`, `inventario-sin-nacionalizar.pdf`. **Retirados (D29, C12-F05-12),** tras grep sin usos en `Frontend/wms/app`, `test`, `scripts` ni `deploy`: `reports/general-inventory`, `reports/general-inventory/locations`, `reports/nationalized-inventory` y `…/pdf` (`NationalizedInventoryReportController`, `GetNationalizedInventoryQuery`, `NationalizedInventoryDto`, `NationalizedInventoryRange`, `GetGeneralInventory*`, `GeneralInventoryRowDto`), con sus pruebas `NationalizedInventoryRangeTests`, `GeneralInventoryQueryValidatorTests` y `NationalizedInventoryReportTests` (QA2-F05-034, el PDF de movimientos, pasa a `InventoryReportTests`) y `ReportTotalsAndColumnsTests.GeneralInventory_…`. `CatalogWriteAuthorizationTests` pasa a `reports/inventory`, y `Billing_GetReportLocations` a `warehouse/locations` (la fuente que usa el FE). **Ubicaciones en el exporte general:** el PDF general lista cada ubicación con su cantidad, así que cada fila de C12-F05-08 suma, aditivo, `locations: [{ code, quantity }]` (la principal primero y las demás por código; las posiciones con cantidad > 0). **Para la I:** el Excel general de FE-3 puede usar `locations` para poner cada ubicación con su cantidad, como los aduaneros. **Diferencias con §3.3 que ajusta la I:** (1) la lista llega como `data: { items, totals }` con la paginación en `pagination: { pageIndex, pageSize, totalCount, totalPages }` del envoltorio, no dentro de la página; (2) `customsStatus` y `warehouseLocationIds` se envían separados por comas en un solo parámetro (`customsStatus=Nationalized,NotNationalized`), no repetidos; (3) `operationModalityCode` trae el prefijo `IMP`/`EXP`/`INSP`; (4) en la fila, `entryDate` es fecha y hora (como `dateTimeSchema`) y en el aduanero es fecha (`dateOnlySchema`); (5) `lastMovements[].type` viene en español («Entrada», «Salida», «Ajuste») y `reference` es el origen en español («Recepción», «Salida de mercancía», «Ajuste de inventario»…); (6) el filtro de Ubicación mira las posiciones con cantidad, no la ubicación principal sin posición; (7) la principal es la del producto si tiene cantidad y si no, la de más cantidad. **Pruebas nuevas:** `InventoryReportRulesTests` (Wms.Tests: ubicaciones, modalidad, tipos de exporte, cantidades aduaneras, peso pendiente, movimientos, filtros y sus 400, resumen de filtros, cantidades es-CO, textos de los PDF; conserva el rótulo del PDF de movimientos), `InventoryReportTests` (Wms.IntegrationTests, 21: columnas, ubicaciones y totales; cada filtro, orden y `withBalance`; los 400; `canManage` por rol; fila abierta y 404; aduanero en un solo tipo y 400; los tres PDF y 400; cuatro roles 200, Báscula y Recepción 403; las cuatro rutas retiradas 404; QA2-F05-034); ajustadas `ClientHeaderFooterPdfTests` (encabezados y páginas de los tres PDF), `ControllerAuthorizationTests` y `ReleaseNumbersTests` (D21 en `reports/inventory`, y el filtro «Levantes» encuentra el levante y el bloque). **Cifras:** filtro BE-3 de `Wms.Tests` antes 245, después 273; `Wms.Tests` completo antes 4275, después 4303; filtro BE-3 de `Wms.IntegrationTests` antes 67, después 79; `Wms.IntegrationTests` completo antes 1515, después 1527 (1526 en verde; `ReleaseNumbersTests.OtherRoles_Return403(Scale)`, de BE-2 y sin nada de BE-3, falló una vez en la suite completa y pasó sola, 19 de 19: intermitente); `dotnet build Wms.sln` sin errores; `has-pending-model-changes` limpio; sin migraciones. **DEC-002:** «Ingreso» del aduanero es lo recibido (D1), no lo declarado; «Sin nacionalizar» usa la regla compartida sin recortar a 0, como Levantes, si lo levantado supera lo recibido. |
| BE-4 | Hecha (2026-12-21) | BE `e9331959` | Rama `s12/f05-inventario-levantes` sobre BE-3 (`dbfdefe2`); `develop` (`82b70eb5`) ya estaba incluido, sin nada que fusionar. **Inventario previo (grep del backend sin `Migrations`, regex de D38):** literales en 7 archivos, 10 líneas: `WarehouseLocation.cs:10`, `:13`; `SeedDataExtensions.cs:527`, `:531`; `FormulaExplanation.cs:126`; `SetEntryStaysOnVehicleCommandHandler.cs:55`, `:63` (el plan decía `:49`, `:57`); `CreateReceptionCommandHandler.cs:245`; `AgreementTemplateWorkbook.cs:489`; `LocationsImporter.cs:102` (con la constante `SOBRE-VEHICULO` en `:107`). El resto, unas 45 líneas, eran comentarios. Fuera de `src`, `ExitDetailReadsTests.cs:109` buscaba la ubicación por código: pasa a buscarla por Id. **Después:** un solo literal, el alias de D35 (`AgreementTemplateCatalog.UnloadedOrOnVehicleAlias`); quedan 32 líneas de comentarios, que la guardia no mira. **Hecho:** `WarehouseLocation`: `InitialSystemCode` e `InitialSystemName` = `PATIO-V` (solo para la semilla; salen `OnVehicleCode`, `OnVehicleName` y `SystemLocationMessage`), `RenameSystem(code, name)` (recorta como la creación; 400 vacío o de más de 50 y 200), `EnsureSystemChangeIsCodeAndName` (capacidad, pasillo, estante o nivel distintos → 409 «La ubicación «{nombre}» es del sistema: solo se cambian su código y su nombre.»; vacío y nulo son lo mismo; desactivar → 409 «… no se borra ni se desactiva.»), `EnsureDeletable` y `SetAvailability` con ese 409 (el mismo valor no cambia nada); `Update` de la del sistema da el 409 de «solo código y nombre». C12-F05-14: `PATCH warehouse/locations/{id}` con `code` opcional: en la del sistema renombra, código repetido → 409 «Ya existe una ubicación con el código '{code}'.» (el de la creación) y reescribe en la misma transacción `formula_types.name` y el rótulo de `ratePerVehicle` (`FormulaType.Rename`, que reemplaza el esquema por una copia porque la columna jsonb no se compara por contenido); en otra ubicación, un `code` distinto → 400 «El código de una ubicación no se cambia.» y el mismo código se acepta. `DELETE` de la del sistema → 409 «… no se borra ni se desactiva.». `ConfigurationAccess` sin cambio. C12-F05-15: `GET warehouse/system-location` (`ActiveUser`) → `{ id, code, name }` desde `ISystemLocationReader` (por `OnVehicleId`, una lectura por petición). C12-F05-16: `warehouseLocationIsSystem` en cada línea de la recepción, por el Id de la ubicación del producto. C12-F05-17 y D33: `SystemLocationTexts` (`FormulaName`, `RatePerVehicleLabel`, `MarkLabel`, `TrucksText`, los mensajes de D31 y el de D35); `FormulaContext.SystemLocationName`, que llenan `StorageBillingService` y `PreviewFormulaHandler` (los dos solo leen la base si la regla es `UNLOADED_OR_ON_VEHICLE`): «… por {k} camión(es) en {nombre}.»; la auditoría y el motivo del recálculo de la marca dicen «Queda en {nombre}» (CE y recepción). La semilla usa las mismas funciones con `PATIO-V` y lleva el comentario de D32 en la ubicación y en la fórmula. D35: el importador de ubicaciones lee código y nombre vigentes en `PrepareAsync`, rechaza esa fila con «el código «{código}» es de la ubicación del sistema «{nombre}»: la fila no se importa.» y saca la del sistema de `_byCode` (`SOBRE-VEHICULO` entra como una ubicación más); la plantilla de acuerdos acepta el nombre vigente, el alias «Descargada o sobre vehículo» y el código, y el punto 3 de «Instrucciones» lleva el nombre vigente de la fórmula. D39: `StaysOnVehicle`, la calculadora y el código no cambian. Migración `SystemLocationPatioV` (dos `UpdateData`: la fila `f04b0001-…` a `PATIO-V`/`PATIO-V` y la `5b99753a-…` con `name` y `parameter_schema`; coincide con §5), aplicada en la base local. **Pruebas nuevas:** `SystemLocationTextsTests` (11), `WarehouseLocationTests` (15: renombrar, 400, 409 con el nombre vigente, otra ubicación, `FormulaType.Rename`), `OnVehicleTextGuardTests` (11: el recorrido de los cuatro proyectos, más de 300 archivos, con el alias como única excepción, y el analizador), `SystemLocationRenameTests` (10: `GET` para Báscula, Bodega y Facturación; renombrar por Facturación cambia la fórmula, el rótulo y la explicación del simulador y vuelve a `PATIO-V`; 403 de Bodega y Báscula; código repetido 409 sin cambios; nombre vacío 400; importador con el código vigente y con `SOBRE-VEHICULO`; plantilla con el nombre nuevo, el alias, el código y uno que no existe); ajustadas `WarehouseLocationSystemTests` (los 409 y el 400 de D31, el importador con `PATIO-V`), `ReceptionPerEntryTests` (`warehouseLocationIsSystem`), `StorageFormulasBillingTests` (nombre, rótulo y explicación con `PATIO-V`), `EntryStaysOnVehicleTests` (auditoría «Queda en PATIO-V»), `ExitDetailReadsTests` (por Id), `FormulaExplanationTests`, `PreviewFormulaHandlerTests` (+2), `AgreementTemplateWorkbookTests` (+1) y `StorageFormulaRestrictionTests`. **Cifras:** filtro BE-4 de `Wms.Tests` antes 696, después 736; `Wms.Tests` completo antes 4303, después 4343; filtro BE-4 de `Wms.IntegrationTests` antes 198, después 209; `Wms.IntegrationTests` completo antes 1527, después 1538 (1537 en verde: `EntryLogListTests.List_FiltersAndSortsInTheServer`, de Logística y sin nada de f05, falló una vez y pasó sola, 6 de 6; usa un número aleatorio de 5 cifras como parte de la placa en la base compartida, el mismo tipo de choque que `ExitCustomerRequiredTests`); `dotnet build Wms.sln` sin errores; `has-pending-model-changes` limpio. `ReleaseDepositsEndpointTests.QA2_F05_031_Summary…`, `ReleaseNumbersTests.OtherRoles_Return403(Scale)`, `InvoicePaymentsTests.M7` y `ExitCustomerRequiredTests` no fallaron en ninguna corrida de BE-4. **Desvío de §4.1 y D33:** `SystemLocationTexts` va en `Wms.Domain/Entities/Warehouse/`, no en `Wms.Application/Warehouse/Common/Services/`: la semilla (`Wms.Infrastructure`) y la entidad la usan y `Wms.Infrastructure` no referencia `Wms.Application`. `ISystemLocationReader` sí va en `Wms.Application/Warehouse/Common/Services/`. La guardia también mira los literales de los registros (`logger.Log…`); hoy no hay ninguno con la regex. **Para la I (frente a FE-4):** (1) el modal del sistema puede mandar capacidad, pasillo, estante y nivel como están, y `isAvailable` igual al de hoy: no da error (vacío = nulo); (2) el 409 de código repetido repite el código tal como llegó, como la creación; (3) los textos guardados antes (explicaciones de facturas, auditoría) no cambian (S9); (4) los topes siguen en 50 y 200 en el backend (fuera de alcance igualarlos). Sin diferencias con C12-F05-15 ni C12-F05-16. **Citas movidas** (solo de línea): `SetEntryStaysOnVehicleCommandHandler.cs:49`, `:57` → `:55`, `:63`; las demás estaban bien. |
| FE-1 | Hecha (2026-12-21) | FE `a0ce1b1d` | Rama `s12/f05-inventario-levantes` desde FE `develop` `3e625799`. **Hecho:** `ReleaseNumbersBlock.vue` (interruptor «Nacionalizado» que solo cambia al pulsarlo, fichas con ✕, campo con prefijo y «Agregar»; deshabilitado en Borrador o anulado) arriba de la etapa Levantes, también en la vista compacta; sugerencia D19 con `AutoComplete` en `ReleaseEditableRow` (no se llena sola); base de lo recibido (`receivedQuantity`) en saldo, avance, «Ingreso» y diferencia de peso (D1); `depositCustomsStatusSchema` de dos valores en encabezado, listas, Levantes (filtro sin `Partial`, resumen sin `partial`, Excel), ficha y trazabilidad, y el producto con tres (D9, D10); `DepositNationalized` (35 tipos). **Para la I:** C12-F05-02 a 04 quedan declaradas en `release.http.ts` con `pendingIntegration()` (`app/shared/http/pending-integration.ts`, 501); el esquema del detalle trae `.default()` en `nationalizedSwitch`, `canEditReleaseNumbers` y `releaseNumbers` para el API de hoy: la I conecta las llamadas y quita los `default` (M-202). Sin revisión en navegador: no hay API local con f05 y M-202 no admite datos simulados en la app; queda para la I (§6.3). **Citas movidas** (solo de línea, sin cambio de forma): `releases/index.vue:44-58`→`:45-59` y `:82-86`→`:81-87`; `truck-file.ts:298`→`:302` y `:434-435`→`:439`; `deposit-sheet-display.ts:29-31`→`:32-34`. La ficha y su encabezado ya tenían dos valores (sin cambio de código); `truck-file.ts` y `DepositListTable.vue` solo cambian por el tipo. Lienzo: la versión servida es `1797853010-452c`, no `1797721068-d003`. **DEC-002:** «Ingreso» conserva la etiqueta del diseño y muestra lo recibido (D1); D19 con `AutoComplete` y no con `AppSuggestionHint` (PI-34 se cumple); el slug `parcial` de la URL lleva a «Sin nacionalizar»; el bloque también va en la vista compacta; `deposit.ts:119` es el estado del producto y sigue con tres valores (D10). **Cifras:** filtro FE-1 de §6 antes 53 archivos / 388 pruebas, después 54 / 400, en verde; `yarn test` completo 302 / 2207 en verde; `yarn typecheck` 0 errores; `yarn lint` de los 28 archivos tocados 0 errores (nuevos en 0); `yarn build` sin errores; guardias en verde. **`patrones-de-interfaz.md` §3:** 1-2 cumple (filtro en la columna de Levantes); 6 PI-07 cumple (un estado, dos valores, ámbar y verde); 7 PI-08 cumple (✕ solo icono con tooltip, «Agregar» pequeño contorneado); 8 PI-09 cumple; 9 cumple; 12 PI-13 cumple (`DepositTableBlock`); 14 PI-16 cumple; 15 PI-17 cumple (deshabilitado en Borrador, no oculto); 17 PI-20/21 cumple; 17bis PI-34 cumple (D19); 20 PI-26/27 cumple; 22 PI-30 cumple; 23 PI-31/32 sigue `#artboard-LevantesCE`; 24 guardias en verde; 3-5, 6bis, 10, 11, 13, 16, 18, 19, 21 y celular no aplican. |
| FE-2 | Hecha (2026-12-21) | FE `89226028` | Rama `s12/f05-inventario-levantes` sobre FE-1 (`a0ce1b1d`; `develop` `3e625799` ya incluido). **Hecho:** `pages/reports/inventory.vue` con `AppDataTable` en modo servidor: filtros de columna Depósito, Producto, Estado, Levantes y Ubicación; del depósito más reciente al más antiguo (PI-35); «Solo con saldo» activo al abrir y «Por ubicar»; popup «Filtros» con modalidad, importador, agencia, transportadora y las fechas de ingreso y de levante, con contador y «Limpiar filtros»; «n productos · n depósitos»; «Escanear etiqueta» y «Ubicaciones» a la derecha; fila de totales (PI-14). Fila abierta `InventoryRowDetail`: franja de cantidades, «Dónde está» con «Por ubicar», Levantes solo en importación (con Nacionalizado y Por nacionalizar) y últimos movimientos con «Ver todos». ⋮ con «Ubicaciones» y «Registrar novedad» solo para Bodega y Administración (`ProductPlacementsDialog` y `NoveltyFormDialog` reutilizados; al cerrarlos se invalida `['reports','inventory']`). Panel `InventoryLocationsPanel`: capacidad, Disponible Sí/No, «Sistema», pantalla completa del drawer y «Ver contenido» (`LocationContentPanel`) solo para Bodega y Administración. Contratos de §3.3 en `contracts/inventory.ts`, también los del exporte para FE-3. Menú (D22): «Inventario» en Reportes › Báscula y Bodega; salen Bodega › Inventario, «Inventario general» e «Inventario nacionalizado»; `/reports/inventory` en PATTERN. **Borrados (D23), cada uno tras un grep sin otros importadores:** las tres páginas; `NationalizedInventoryReport.vue`, `nationalized-inventory.source.ts` y `.http.ts`, `nationalized-inventory.queries.ts`, `contracts/nationalized-inventory.ts`, `general-inventory-excel.ts`, `useGeneralInventory`, `useReportLocations`, `types/general-inventory.ts` y `getGeneralInventory` y `getGeneralInventoryLocations` de `reports-service.ts`; `useInventoryMovements`, `fetchAllInventoryMovements` y `useInventoryLocations` de `warehouse/composables/inventory.queries.ts`; la fila de `mock-sources.spec.ts`; `general-inventory-excel.spec.ts`, `mocks.spec.ts` (solo tenía el nacionalizado) y `fixtures/reports/nationalized-inventory.mock.ts`. `inventory-mocks.spec.ts` no cambia: no usa nada borrado (`inventorySource.movements` sigue en la fuente). El grep final de los huérfanos solo encuentra los README históricos de `warehouse/`, que ya llevan su aviso de vigencia. **Aditivos compartidos:** `AppDataTable` con `footerCells` y `AppColumn.align` (no tenía fila de totales); `AppRowActions` con `forceMenu` (D25 pide ⋮ con dos acciones). **Para la I:** C12-F05-08 y 09 quedan en `inventory-report.http.ts` con `pendingIntegration()`; la tabla muestra el 501 en su vacío. El panel y el filtro de Ubicación usan la fuente real `useLocationList` (`GET warehouse/locations`, ya integrada y abierta a los cuatro roles), sin `pendingIntegration`. Los selectores del popup usan `useStakeholders` (API real, como el Inventario general): queda por comprobar en la I que Bodega no reciba 403 (trampa 4). Sin revisión en navegador, por lo mismo que FE-1. **Lienzo (página 2.5, versión servida `1797853010-452c`) frente al plan:** las fechas van en el popup por D4, no en los filtros de Producto y Levantes como en el lienzo (ni en su artboard `InventarioFiltros`, que no estaba en la versión aprobada); «Disponible» va con Sí/No por D27 y QA-018, no con «Disponible»/«No disponible»; «Últimos movimientos» lleva Tipo, Cantidad, Fecha y Referencia de C12-F05-09, no las siete columnas del lienzo (saldo antes y después, origen, usuario): si se quieren, BE-3 y la I amplían el contrato. «Exportar» y las tarjetas del celular quedan para FE-3. **DEC-002:** §6.2 del plan maestro («ninguna ruta nueva en el menú») y su §5.3 (la I borra) chocan con D22, D23 y §9 de este plan: gana el plan cerrado, como pidió el orquestador. **Citas:** `menu-model.ts:95`, `:154-159`, `:183` y `list-pattern-routes.ts:39`, `:103`, `:105` estaban bien. **Cifras:** filtro FE-2 de §6 antes 23 archivos / 113 pruebas, después 23 / 116 (salen 2 specs; entran `components/reports/inventory.spec.ts` y `unit/reports/inventory-display.spec.ts`), en verde; `yarn test` completo 302 / 2210 en verde (FE-1: 302 / 2207); `yarn typecheck` 0 errores; `yarn lint` de los 23 archivos tocados 0 errores; `yarn build` sin errores; guardias en verde. **`patrones-de-interfaz.md` §3:** 1 cumple (sin tarjetas; título, botones y popup en la barra de la tabla); 2 cumple con D4 y D24 (filtros en la columna y fechas en el popup; el estado es filtro de columna, sin pestañas); 3 cumple; 4 cumple (producto con embalaje e ingreso, ubicación con «+n» y «por ubicar»); 5 no aplica; 6 cumple (estado aduanero de dos valores); 6 bis cumple (depósito descendente con la flecha); 7 cumple con D25 (⋮ con dos acciones); 8 cumple (sin «Exportar» hasta FE-3; ⋮ y «Ver contenido» solo para quien los usa); 9 cumple; 10 cumple; 11 cumple (panel de ubicaciones en drawer); 12 cumple (fila abierta con bloques y su total); 13 cumple (franja de cantidades); 14 a 21 no aplican; 22 cumple (un nivel; números con `format.ts`); 23 cumple, salvo lo anotado del lienzo; 24 cumple (guardias en verde); 25 en FE-3 (D30). |
| FE-3 | Hecha (2026-12-21) | FE `043b063e` | Rama `s12/f05-inventario-levantes` sobre FE-2 (`89226028`); `develop` no avanzó (`3e625799`, ya incluido). **Hecho:** `InventoryExportMenu.vue`: «Exportar» a la derecha de «Ubicaciones», con un menú de tres grupos («Inventario general», «Inventario nacionalizado», «Inventario no nacionalizado»), cada uno con PDF («con firmas» en los aduaneros) y Excel; cada ítem lleva el nombre accesible completo («PDF con firmas del inventario nacionalizado») y el pie dice «Con los filtros aplicados: …» en una línea. `useInventoryExport` corre uno a la vez: el PDF se descarga con el nombre de C12-F05-11; el Excel general pide `GET reports/inventory` con `all: true` y el orden de la tabla; los aduaneros, C12-F05-10. Todos llevan los filtros de la tabla sin paginación ni orden, y los aduaneros, sin `withBalance`; sin productos, avisa y no descarga. `utils/inventory-excel.ts` (ExcelJS por `excel-export.ts`): el general, una fila por producto con todos sus levantes (D21), estado, saldo, peso y la ubicación (la principal con su cantidad, cuántas más y lo que falta por ubicar), con la fila de totales; los aduaneros, en formato plano por mercancía con el depósito, CPI, intermediario e importador repetidos, embalaje, fecha de ingreso, manifiesto, ingreso, existencia, «Nacionalizado» o «Sin nacionalizar», cada ubicación con su cantidad y «Por ubicar», los totales y las firmas «Jefe de Bodega» y «Recibí conforme»; títulos de D28 y los filtros en la fila 2. **Celular (D30):** por debajo de 992 px, tarjetas con el producto de título, «depósito · embalaje · fecha» debajo, el estado arriba a la derecha y Levantes, Saldo, Peso de ingreso y Ubicación; arriba «Exportar», «Escanear etiqueta» y «Ubicaciones», el buscador único (`search`, 300 ms, sin los filtros de columna), «Más filtros» (el mismo popup), «Solo con saldo», «Por ubicar» y el conteo; «Ver detalle» abre en la tarjeta la fila abierta compacta (`InventoryRowDetail` con `compact`: Cantidades en dos columnas, Dónde está, Levantes y Últimos movimientos con «Ver todos») y, para Bodega y Administración, «Ubicaciones» y «Registrar novedad» con texto. Blancos táctiles de 44 px fijos (la raíz es de 14 px: `2.75rem` no llega). **Aditivos compartidos:** `AppDataTable` con `cardExpansion` (el slot `expansion` recibe `cards`) y `AppDataTableCards` con `expandable`, `isExpanded` y `toggle`; sin la prop, nada cambia (solo `/dev/components` combinaba tarjetas y fila expandible). `InventoryFiltersPopover` con `label`; los terceros del popup pasan a `useInventoryStakeholders`, que también da los nombres del resumen de filtros. **Para la I:** C12-F05-10 (`customs`) y 11 (`pdf`, como `Blob`) quedan en `inventory-report.http.ts` con `pendingIntegration()`; hoy el menú muestra «No se pudo exportar el inventario.» con el 501. **Pendiente de decidir en BE-3 o la I:** el Excel general lleva la ubicación principal, cuántas más y lo que falta por ubicar, porque C12-F05-08 no trae la lista de ubicaciones de la fila; si se quiere cada ubicación con su cantidad (como en los aduaneros), hay que ampliar el contrato. **Revisión en navegador** con `wms-dev-maquetacion` (sesión simulada, sin API), a 1440 y 375 px: el menú y sus nombres, `aria-expanded`, el aviso del 501, el popup «Más filtros» dentro de la pantalla, 44 px en «Exportar», sus opciones y los botones de arriba, y sin desplazamiento a lo ancho. Las tarjetas con datos solo se probaron en Vitest (M-202); quedan para la I. **Lienzo (versión servida `1797853010-452c`) frente al plan:** el menú sigue `#artboard-InventarioExportar`. En `#artboard-InventarioMovil`, los últimos movimientos llevan saldo antes y después y el usuario, que C12-F05-09 no trae (como en FE-2); el resto se sigue. Sin casos de `DEC-002`. **Cifras:** filtro FE-3 de §6 antes 23 archivos / 116 pruebas, después 25 / 131 (entran `components/reports/InventoryExportMenu.spec.ts` y `unit/reports/inventory-excel.spec.ts`; `components/reports/inventory.spec.ts` suma «Exportar» y cuatro casos del celular), en verde; `AppDataTable`, tarjetas y `components/app` 30 / 198 en verde; `yarn test` completo 302 / 2210 → 304 / 2225 en verde; `yarn typecheck` 0 errores; `yarn lint` de los 15 archivos tocados 0 errores; `yarn build` sin errores; guardias en verde. **`patrones-de-interfaz.md` §3 (menú «Exportar» y tarjetas):** 1 cumple («Exportar» en la barra, a la derecha; en el celular, junto al título); 2 cumple con D24 (en el celular, un solo buscador, la excepción de §2.7); 3 cumple (la tarjeta lleva los cuatro datos de la fila); 4 cumple; 5 no aplica; 6 cumple (un estado, arriba a la derecha); 6 bis cumple (mismo orden; el Excel general sale en el orden de la tabla); 7 cumple (botón `small` con borde y menú); 8 cumple (cada opción exporta; las acciones de la tarjeta, solo Bodega y Administración); 9 cumple; 10 cumple (exportar no navega ni borra filtros); 11 no aplica; 12 cumple (el mismo detalle de la fila abierta, en secciones); 13 cumple (Cantidades compactas); 14 a 16 no aplican; 17 cumple (el pie del menú en una línea, sin códigos internos); 17 bis no aplica; 18 a 21 no aplican; 22 cumple (Excel con formatos numéricos y ubicaciones en es-CO; el PDF lo arma el API con encabezado y pie, BE-3); 23 cumple, salvo lo anotado del lienzo; 24 cumple (guardias en verde); 25 cumple (tarjetas con el papel de cada columna y acciones con texto de 44 px). |
| FE-4 | Hecha (2026-12-21) | FE `23c1d276` | Rama `s12/f05-inventario-levantes` sobre FE-3 (`043b063e`); `develop` no avanzó (`3e625799`, ya incluido). **Inventario previo (grep de `app/` en `043b063e`, regex de D38 más `SOBRE-VEHICULO`):** textos visibles en 7 archivos, 21 líneas: `rates/utils/formula-form.ts:119`, `:158`; `rates/utils/formula-guide.ts:92`, `:93`, `:94`, `:95` («MCIA SOBREVEHICULO»), `:96`, `:199`; `rates/components/FormulaSimulator.vue:225`; `foreign-trade/components/DepositWarehouseStage.vue:77`, `:138`, `:141`, `:145`, `:147`; `warehouse/utils/on-vehicle-text.ts:8`, `:11` (el helper de f03, con sus tres constantes; lo usaban `ReceptionDialog.vue`, `ReceptionProductRows.vue`, `ReceptionProductCard.vue`, `ReceptionDetail.vue` y `direct/[entryLogId].vue`); `billing/utils/line-calculation.ts:127`; `pages/admin/locations/index.vue:172`. La comparación por código, en `ReceptionDetail.vue:107`. Comentarios: 12 líneas en 10 archivos (`deposit-entry.ts:89`, `DepositWarehouseStage.vue:13`, `:15`, `deposit.source.ts:64`, `warehouse/contracts/location.ts:5`, `reception-form.ts:13`, `:200`, `ReceptionProductRows.vue:5`, `ReceptionDetail.vue:5`, `FormulaSimulator.vue:15`, `admin/locations/index.vue:9`, `direct/[entryLogId].vue:9`). **Después:** 0 en `app/`, también en los comentarios; la guardia, sin excepciones. **Hecho:** `useSystemLocation()` (`warehouse/composables/useSystemLocation.ts`) con la clave `['locations', 'system']`: la edición de una ubicación invalida `['locations']` y la vuelve a leer en toda la app (D36); `meta.handlesErrors`, sin aviso si falla. `on-vehicle-text.ts` pasa a funciones con el nombre (`onVehicleSwitchLabel` «Queda en {nombre}», `onVehicleLocationLabel` «{nombre}», `onVehicleSwitchHint` «Activo: la ubicación de todos los productos es «{nombre}».» y `systemLocationPlace`); Bodega (modal, filas, tarjeta, recepción directa y detalle) y CE › etapa Bodega (rótulo, tooltip, `aria-label` y aviso) las usan. Tarifas: `parameterView`, `shortParameterLabel` («Tarifa por camión en {nombre}»), `parameterHelp`, `parameterTip`, `formulaGuideItems` y `modelParameterRows` reciben el nombre; `FORMULA_GUIDE` y `FORMULA_PARAMETER_HELP` pasan a `formulaGuide(nombre)`, `formulaGuideEntry(código, nombre)` y `formulaParameterHelp(nombre)`; el simulador dice «En {nombre}». Facturación: `depositRows(…, nombre)` «Camiones en {nombre}», y el drawer «¿Cómo se calculó?» lee la guía con el nombre. `ReceptionDetail.vue` reconoce la línea por `warehouseLocationIsSystem` (C12-F05-16). Ubicaciones (D37): la fila del sistema lleva «Del sistema» con el tooltip «Ubicación del sistema: solo se cambian su código y su nombre.» y «Editar», sin «Eliminar»; su modal deja código y nombre (`systemLocationUpdateSchema`), deshabilita pasillo, estante, nivel y capacidad, no trae «Disponible» y envía esos valores como están, sin `isAvailable`; una ubicación normal no cambia (el código no se envía). Contratos de §3.3: `locationUpdateSchema.code` opcional y `systemLocationSchema`. Guardia D38 en `source-guards.spec.ts` (regex `/sobre\s*(el\s+)?veh[ií]culo/i` sobre `app/` sin comentarios, más de 300 archivos). Los objetos de prueba que imitan al API pasan a `PATIO-V` (catálogo, recepciones, historial, fórmula y modelo de tarifa, vista previa). **Mientras carga o si la lectura falla** (hoy siempre, por el 501): `name` es `null` y los textos dicen «Queda en la ubicación del sistema», «Ubicación del sistema», «Activo: todos los productos quedan en la ubicación del sistema.», «Tarifa por camión en la ubicación del sistema», «En la ubicación del sistema», «Camiones en la ubicación del sistema» y, en la hoja de ejemplo, «MCIA EN LA UBICACIÓN DEL SISTEMA»; nunca un nombre viejo ni «sobre el vehículo». **Para la I:** conectar `locationHttpSource.systemLocation` con `GET /warehouse/system-location` y `systemLocationSchema` (hoy `pendingIntegration()`); quitar el `.default(false)` de `warehouseLocationIsSystem` en `receptionProductLineSchema` (mientras tanto el detalle no marca la línea del sistema y muestra su código como texto); comprobar en el navegador que renombrar cambia los textos sin recargar y que los 400 y 409 de D31 salen en el modal. El nombre de la fórmula, el rótulo de `ratePerVehicle` en «Parámetros de la tarifa» de Facturación y la explicación vienen del API (C12-F05-17, BE-4): el frontend no los escribe. Sin revisión en navegador: no hay API local con f05 y M-202 no admite datos simulados en la app; queda para la I (§6.3). **Citas:** `ReceptionDetail.vue:103`→`:107` (solo de línea); f03 dejó el helper con los nombres de §1.7 y una quinta pantalla que lo usa (`ReceptionProductCard.vue:14`), sin cambio de forma; `formula-form.ts:151-160`→`:158`; el resto estaba bien. **DEC-002:** la hoja de ejemplo lleva el nombre en mayúsculas («MCIA EN PATIO-V»), como el resto del texto de la hoja; PI-17 frente a D37: la fila del sistema no trae «Disponible» en su modal porque D37 lo pide. **Desvíos de §6:** `admin-locations.spec.ts` va en `test/components/administration/` (no existía la ruta del plan) y su carpeta se suma al filtro; los specs que montan componentes de Tarifas, Bodega, CE y Facturación sin vue-query mockean `useSystemLocation`, también `test/components/billing/invoice-line-calculation.spec.ts`, que está fuera del filtro de FE-4. **Cifras:** filtro FE-4 de §6 (más `test/components/administration` y `DepositWarehouseStage.spec.ts`) antes 99 archivos / 697 pruebas, después 101 / 712 (entran `useSystemLocation.spec.ts` y `admin-locations.spec.ts`), en verde; guardias 9 / 53 en verde; `yarn test` completo 304 / 2225 → 306 / 2240 en verde; `yarn typecheck` 0 errores; `yarn lint` de los 60 archivos tocados 0 errores; `yarn build` sin errores. **`patrones-de-interfaz.md` §3:** Administración › Ubicaciones: 1 a 6 bis no cambian; 7 cumple («Editar» y «Eliminar» `small` con borde, de solo icono con tooltip); 8 cumple con PI-09 (la fila del sistema no lleva «Eliminar», que no puede usar); 9 a 13 no aplican; 14 cumple; 15 cumple con D37 (en el modal del sistema los campos que no se cambian siguen a la vista y deshabilitados; solo «Disponible» no sale, por D37); 16 cumple; 17 cumple (tooltip de una línea, sin códigos internos); 18 a 21 no aplican; 22 cumple; 23 sin mockup para esta pantalla; 24 cumple (guardias en verde); 25 no aplica. Tarifas, Facturación, Bodega y CE (textos): 17 cumple (PI-20 y PI-21: textos cortos con el nombre, sin códigos internos); 24 cumple; el resto no cambia en esta fase. |
| I-1 | Hecha (2026-12-21) | FE `21c1d02e`; BE sin cambios (`e9331959`) | Ramas `s12/f05-inventario-levantes` en los dos repos; `origin/develop` sin commits nuevos (BE `82b70eb5`, FE `3e625799`), nada que fusionar; las tres migraciones de f05 aplicadas en `wmsdb`. **Conectado (FE):** `releaseHttpSource.addReleaseNumber`, `removeReleaseNumber` y `setNationalized` con C12-F05-02 a 04 y `depositDetailSchema`; `locationHttpSource.systemLocation` con `GET /warehouse/system-location` y `systemLocationSchema` (C12-F05-15); `warehouseLocationIsSystem` obligatorio en `receptionProductLineSchema` (C12-F05-16). Ningún `pendingIntegration()` queda en CE, avisos ni M-219 (el de `inventory-report.http.ts` es de I-2). **Desvío:** `nationalizedSwitch`, `canEditReleaseNumbers` y `releaseNumbers` pasan de `.default()` a `.optional()`, no a obligatorios: `depositDetailSchema` también lee el detalle de exportación e inspección, que no los traen; `ReleaseNumbersBlock.vue` y `DepositReleasesStage.vue` usan `?? []` y `?? false`. **QA en navegador (1440 px, datos inventados QAF501 a QAF508, depósitos 2026BA00056 a 2026BA00062; evidencias en `evidencias/`, respuestas del API en `evidencias/qa12-f05-i1-api.md`):** 001 PASA (dos números, se quita uno, contador 1 y el prefijo se repone); 002 PASA (saldos sin cambio, sin rótulo); 003 PASA (sugiere sin autollenar); 004 PASA (el número sale del bloque al usarlo en un levante y el retiro no lo devuelve); 005 PASA por API (409 con «imp-qa-005 » en el bloque y en un levante de otro depósito); 006 PASA (etiquetas V2 y legacy de 2026BA00057 y 2026BA00061; `LABEL_FORMAT` vuelve a V2); 007 PASA en el API (filtro, fila y PDF general con los números del bloque; pantalla y Excel del Inventario en I-2); 008 PASA (CE y Admin ven el interruptor; Facturación, Bodega y Báscula → 403); 009 PASA (encender → «Nacionalizado», apagar → «Sin nacionalizar»); 010 PASA (60 → sigue «Sin nacionalizar»; 60 + 40 = 100 → «Nacionalizado»); 011 PASA (Levantes con dos valores en el filtro; `nationalizationStatus=Partial` → 400; ficha del QR y base con dos valores; el Inventario se repite en I-2); 012 PASA (interruptor activo y etapa «Levantes parciales» al 50 %); 013 PASA por API (salida de 60 → 409 con nacionalizado 50; la de 50 se aceptó y se anuló, 2026SM00039); 014 PASA (por el interruptor y por el 100 %: «Depósito nacionalizado» solo a Báscula); 015 PASA (apagar el interruptor y retirar IMP-QA-010B: «Depósito sin nacionalizar» a Báscula y CE, con el levante en el texto); 016 PASA por API (los dos tipos en `administration/notification-types`; sin roles → 400 «elija al menos un rol», así que «quitar Báscula» se probó cambiándola por CE: el aviso llegó solo a CE; se restauró `["Scale"]`); 042 PASA (2026BA00003 puesto a mano en Nacionalizado con 5/17: al arrancar «1 depósitos … corregido», vuelve a «Sin nacionalizar» sin auditoría ni avisos; segundo arranque, 0; primer arranque de la rama, 4); 030 PASA en base y API (PATIO-V en ubicaciones, fórmula, ficha y `reports/inventory`; `DELETE` → 409 con «PATIO-V»; pantalla, PDF y Excel del Inventario en I-2); 031 PASA en API y guardias (pantalla y exportes del Inventario en I-2); 032 PASA con reserva: el simulador (`billing/formula-preview`, el mismo `FormulaExplanation`) da 243.000 / 289.170 con PATIO-Q y con PATIO-V y dice «… por 1 camión en PATIO-V»; no hay en local un depósito cuya tarifa resuelva a esta fórmula (2026BA00062, de Cliente A QA I07 con la marca, toma la regla «Fijo» del acuerdo), así que el período facturado lo cubre `StorageFormulasBillingTests` (BE-4, en verde); 033 PASA (Facturación renombra a PATIO-Q; sin recargar: guía de fórmulas «Descargada o en PATIO-Q», CE › Bodega «Queda en PATIO-Q» y columna; API: recepción `PATIO-Q` con `warehouseLocationIsSystem`, ficha del QR, `parameter_schema` y punto 3 de la plantilla; de vuelta en PATIO-V, CE cambia sin recargar; Inventario en I-2); 034 PASA (Facturación renombra; el 409 de código repetido sale dentro del modal; desactivar y borrar → 409; código de otra ubicación → 400; Bodega → 403); 035 PASA por vista previa (el alias y el nombre vigente se leen como la fórmula, con el mensaje «no se llena en esta hoja»; el control «… PATIO-Z» da «no existe»; nada se confirmó); 036 PASA en simulación por API (la fila de bodega `PATIO-V` se rechaza con el mensaje de D35; `SOBRE-VEHICULO` entra; no hay pantalla de carga del legacy). **La ubicación del sistema quedó en `PATIO-V`/`PATIO-V`**, la fórmula «Descargada o en PATIO-V», los avisos con sus roles y `LABEL_FORMAT` en V2. **Cifras (antes → después):** `Wms.Tests` filtro BE-1 249 → 254, BE-2 301 → 302, BE-4 736 → 736; `Wms.IntegrationTests` filtro BE-1 683 → 697, BE-2 89 → 88 (BE-3 rehízo pruebas del inventario que entraban por «Release»; I-1 no toca el backend), BE-4 209 → 209; todo en verde; `dotnet build Wms.sln` 0 errores. FE-1 54 / 400 → 55 / 407; FE-4 101 / 712 (con `DepositWarehouseStage.spec.ts`) → 100 / 710 con el filtro de §6 más `test/components/administration`; en verde; `yarn typecheck` 0 errores; `yarn lint` de los 6 archivos tocados 0 errores; `yarn build` sin errores. **Pruebas intermitentes:** `ReleaseDepositsEndpointTests.QA2_F05_031_Summary…` y `ReleaseNumbersTests.OtherRoles_Return403(Scale)` siembran con `F05ReleaseScenario.ConfirmedImportAsync` → `BillingScenario.InitiateConfirmableDepositAsync`, que da a cada depósito un vehículo `OperationalData.RandomPlate("QF")` (6 cifras, 900.000 valores) contra el índice único `idx_vehicle_plate` en la base compartida de la colección. Medido en la corrida del filtro BE-1 de integración: al menos 422 placas QF en una sola corrida, unos 9 % de probabilidad de choque; en la suite completa, estimadas cerca de 900, unos 35 %. La prueba que siembra la placa repetida falla y pasa sola. La causa es la infraestructura de pruebas de 2026-10 (`c1c0b391`), no f05, que solo suma depósitos; los números de levante usan GUID y no chocan. No se corrige aquí; arreglo propuesto: `RandomPlate` único por proceso (contador o conjunto). `EntryLogListTests.List_FiltersAndSortsInTheServer` es anterior a f05, con el mismo tipo de choque (5 cifras aleatorias en la placa), y tampoco se corrige aquí. **Observaciones para la QA del usuario:** (1) por D1, la lista de Levantes trae lo recibido en `enteredQuantity` y la columna «Cantidad ingresada» (y su Excel) conserva ese rótulo: decide el usuario si se renombra; (2) los 409 de la ubicación del sistema llegan con el título genérico «Recurso duplicado.» y el modal muestra la descripción, que es la correcta; (3) el 400 de D31 no se alcanza desde el modal (el formulario limita a 30 y 100 y no manda el código de una ubicación normal). **Datos de QA en `wmsdb`:** depósitos 2026BA00056 a 2026BA00062 (QAF501 a QAF506 y QAF508), salida 2026SM00039 anulada; para el 032 se cerró por SQL un momento la regla «Fijo» del acuerdo de Cliente A QA I07 (`valid_until`) y se devolvió a `null`. Sin staging. |
| I-2 | Hecha (2026-12-21); QA del usuario aprobada el 2026-12-21 | FE `f210b648`; ajuste BE `249e35f4`, FE `74bda297`; CHANGELOG BE `82a55723`, FE `4aa2d211` | QA12-F05-017 a 029 y 037 a 041 en PASA (informe, 42/42). Tras la QA, el ajuste «agrupado por depósito» (BE-5, FE-5, I-3) y su enmienda retirada (FE-6, I-4). El usuario aprobó la QA con la fila de grupo, sin rayado. CHANGELOG `[Unreleased]` en los dos repos. Fusión `--no-ff` en `develop` el 2026-12-21 (BE `60c6a367`, FE `ee08d76d`), por decisión del usuario sin esperar el despliegue del L1 (v1.0.0-rc.10 etiquetado, no desplegado): «Fusionar ya». Suite completa del frontend antes de fusionar: 307 archivos y 2262 pruebas. Sin etiqueta ni despliegue |
| BE-5 (ajuste) | Hecha (2026-12-21) | BE `c48642e5` | Ajuste de la QA (`ajuste-qa-s12-f05-inventario-agrupado-2026-12-21.md`, D47 y D49): `data.groups` en C12-F05-08, con las reglas puras `InventoryReportRules.DepositReleaseNumbers` y `Groups`. La respuesta pasa a `InventoryListDto`. El PDF general llama sin grupos (`GetInventoryPdfQuery.cs`, fuera de §4 del ajuste). BE-3: unitarias 273 → 276, integración 79 → 83 |
| FE-5 (ajuste) | Hecha (2026-12-21) | FE `c333f193` | D44 a D48 y D50 a D52. **Técnica:** filas de grupo intercaladas en las filas de `DataTable` (`rowGroupMode="subheader"` no se alinea con las columnas), con un `Paginator` aparte solo con grupos. La celda del número lleva `role="rowheader"` porque PrimeVue no deja `th`. «(continúa)» se resuelve con `firstGroupContinues`. En oscuro, el fondo es un tono entre `surface-700` y `surface-800`. Specs de FE-2/FE-3: 166 → 183 |
| I-3 (ajuste) | Hecha (2026-12-21); QA del usuario aprobada el 2026-12-21 | BE `249e35f4`, FE `2e97d2ae` | QA12-F05-043 a 050 y la regresión 017 a 021, 025 y 037 en PASA (informe §7). Dos correcciones: el 500 al ordenar por peso (defecto de BE-3) y las tarjetas agrupadas (fecha repetida y «Los del depósito»). Suite FE 2262, `Wms.Tests` 4346. La fusión sigue como en I-2 |
| FE-6 e I-4 (enmienda 1 del ajuste) | Hechas y retiradas (2026-12-21): el usuario rechazó el diseño y eligió volver a la fila de grupo (ajuste §11); reversión en FE `fd6857a1` y, a su pedido, la fila del depósito con color y los productos en blanco, sin rayado (FE `74bda297`); QA del usuario aprobada el 2026-12-21 | FE `a042bd07`, revertido | Enmienda §10 del ajuste: celdas combinadas por depósito (rowspan) en vez de fila de grupo. P3 = A y P4 = A. QA12-F05-043 a 051 en PASA (informe §8). Backend sin cambios |

### BE-1 · Ganchos del refresco (D13), por grep del 2026-12-21

Base: BE `develop` `82b70eb5` (con f03 y f04). Grep de `RecalculateTotals(`, `RecalculateFromEntries(`, `ReceiveQuantity(`, `CorrectReceivedQuantity(`, `AdjustStock(`, `AddProduct(`, `RemoveProduct(`, `DepositProductEditing.RecalculateTotals` y de quién usa `WeighbridgeEntryVoider`, `ReceptionVoider` y `EntryCorrectionService`. Cada gancho llama `DepositCustomsStatusRefresher` antes del último `SaveChanges` y `DepositCustomsStatusNotifier` después del commit.

| # | Gancho (comando) | Qué cambia | Dónde se llama hoy |
| --- | --- | --- | --- |
| G1 | `RegisterImportReleaseCommandHandler` | Levante nuevo | `RecalculateTotals` `:88` (el plan decía `:85`) |
| G2 | `UpdateImportReleaseCommandHandler` | Cantidad del levante | `RecalculateTotals` `:120` (decía `:117`) |
| G3 | `WithdrawImportReleaseCommandHandler` | Levante borrado; deja de notificar por su cuenta (D16) | `RecalculateTotals` `:101` (decía `:97-98`) |
| G4 | `SetDepositNationalizedCommandHandler` (nuevo) | Interruptor (D8) | — |
| G5 | `ReleasesImporter` | Levantes del legacy; sin avisos ni responsable (importador) | `RecalculateTotals` `:165` |
| G6 | `AdjustInventoryCommandHandler` | Lo recibido (CE-7) | `CorrectReceivedQuantity` `:127`, `:132` |
| G8 | `InitiateStorageWeighingHandler` (y `RegisterStorageEntryHandler`, que lo envía) | Producto nuevo y lo recibido (entrada adicional en un depósito existente) | `AddProduct` `:389`, `ReceiveQuantity` `:667` |
| G9 | `AddDepositProductCommandHandler` y `AssociatePackingListItemsCommandHandler` | Producto nuevo y lo recibido | `DepositProductEditing.AddToEntryAsync` → `RecalculateTotals` `:306` |
| G10 | `UpdateDepositProductCommandHandler` | Lo recibido | `DepositProductEditing.RecalculateTotals` `:54` |
| G11 | `RemoveDepositProductCommandHandler` | Producto quitado | `storage.RemoveProduct` `:68` |
| G12 | `EntryCorrectionService.CorrectAsync` (`CorrectEntryByScaleHandler`, `CorrectEntryByForeignTradeHandler`) | Lo recibido, productos agregados o quitados y el traslado de la entrada a otro depósito (los dos depósitos) | `RecalculateTotals` `:753`, `RecalculateFromEntries` `:892-893`, `AddProduct` `:865` |
| G13 | `WeighbridgeEntryVoider.VoidEntryAsync` (`VoidEntryCommandHandler`, `VoidWeighingCommandHandler`), con la anulación de la recepción de f01 (`ReceptionVoider`) | Lo recibido baja con el camión anulado | `RecalculateTotals` `:139`; `ReceptionVoider` `:127` |

**Sin gancho, comprobado:**
- `WarehouseStorageProduct.AdjustStock` (`:302`): no tiene llamadores y no cambia `ReceivedQuantity`.
- `VoidStock` (anulación del depósito, `WarehouseStorageCancellationService.cs:170`): no cambia lo recibido ni los levantes.
- `ChangeDepositLineProductCommandHandler` y `SetCargoUnitBreakdownCommandHandler`: no cambian lo recibido ni el conjunto de productos.
- `UpdateServiceRecordCommandHandler`: no toca productos del depósito.
- G7 (retirado al revisar el código): `CreateReceptionWithoutWeighbridgeCommandHandler` (`AddProduct` `:151`, `ReceiveQuantity` `:204`) siempre crea un depósito de inspección nuevo, sin depósito de importación: no hay estado aduanero que refrescar.
- `DepositsImporter` (`CreateMigrated`): crea los depósitos del legacy antes de los levantes; los corrige G5 y el arranque (D14).

