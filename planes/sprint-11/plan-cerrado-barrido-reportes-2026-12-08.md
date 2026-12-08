# Plan cerrado — Barrido de reportes legacy ↔ v2 (hallazgo 10)

> **Fecha:** 8 de diciembre de 2026. **Estado:** Aprobado el 2026-12-08 (P1 a P6, «Sí, apruebo»). Ejecutado desde el 2026-12-08 («Sí, lanza BE-1»; «Encargate de orquestar las fases con Opus 5.5 Alto»): cada fase corrió en su propia sesión (Opus 5.5, esfuerzo alto), lanzada por la sesión orquestadora. **Cerrado y en `develop` el 2026-12-08** («Sí, fusiona»): BE `c46eec7b`, FE `47f86ad`; `DEC-104`. BE-3 se quitó; la fase OP (P6) no se hizo.
> **Origen:** hallazgo 10 de la demo a Facturación y Comercio Exterior (`D/planes/sprint-11/qa-manual/hllazgos-capacitacion.md`) y su análisis, `D/analisis/analisis-barrido-reportes-legacy-v2-2026-12-08.md` (defectos BR-01 a BR-16, cobertura de 22 reportes del legacy: 19 con par y 3 parciales).
>
> **Respuestas del usuario (2026-12-08):** a la pregunta «¿Apruebas las opciones recomendadas de P1 a P6 para cerrar el plan de corrección?», respondió «Sí, apruebo». Quedan así:
> - P1 (BR-03): «Inventario nacionalizado» sin fechas lista todo lo nacionalizado con existencias, como el legacy; el rango queda para acotar. **Cambia F05 D33** (C-F05-34).
> - P2 (BR-09): el «Reporte de báscula» pasa a un rango de hasta 31 días, con filtros, bruto, tara, neto, repesa, totales y Excel.
> - P3 (BR-13): una columna «Por nacionalizar» en Inventario general (IMP), no un reporte propio.
> - P4 (BR-08): la bodega entra en el export y en la carga de los migrados, antes de la F3 del despliegue final. **Enmienda del 2026-12-08 («Sí, quita BE-3»):** BE-3 se quita porque el legacy no guarda la bodega de ningún depósito vivo; BR-08 se cierra como «el legacy no tiene el dato» y la ubicación de los migrados se registra en la v2 con el flujo de ubicación que ya existe.
> - P5 (BR-07): en Inventario general, los borradores se marcan «Borrador» y, si no tienen importador, muestran el cliente.
> - P6 (BR-10): el resumen por día de Facturación anual es **opcional** y queda fuera del alcance base. Se hace solo si el usuario confirma que Facturación lo usa (fase OP).
>
> **Base:** BE `develop` `a82dff3a`; FE `develop` `2e2944e` (los dos confirmados contra `origin/develop` el 2026-12-08, con los checkouts limpios); docs `main` `49920af`.
> **Migración:** ninguna de esquema. BE-3 iba a cambiar el export del legacy y el importador de depósitos, no el modelo; se quitó el 2026-12-08 y no hay cambios en ninguno de los dos.
> **Rutas:** `B/` = `Backend/wms-api/`, `F/` = `Frontend/wms/`, `D/` = `docs/`, `L/` = `bodegas-legacy/`, `T/` = `db_legacy/trabajo/` (fuera de git; solo los scripts de export, nunca datos).
> **Cambia:** F05 D33 y C-F05-34 (el rango de levantes deja de ser obligatorio, D4); el contrato de `GET weighbridge/reports/daily-billing` crece con el rango (D12, aditivo).

## 1. Estado actual (con su fuente)

| # | Defecto o brecha | Hoy | Fuente |
| --- | --- | --- | --- |
| BR-01 | Pesos de Facturación por CPI | Ingreso, despachados y existencias salen siempre en 0 kg, en pantalla, PDF y Excel. El reporte suma `WarehouseStorageEntryProduct.NetWeight`, que ningún flujo llena: los cuatro que llaman a `AddEntryProduct` le pasan `null`. El despachado y las existencias se prorratean de ese 0 | `B/Wms.Application/Reports/Queries/GetDepositBilling/GetDepositBillingHandler.cs:63-66,207-215`; `B/Wms.Application/Warehouse/Commands/Reception/CreateReceptionWithoutWeighbridgeCommandHandler.cs:195`; `B/Wms.Application/Weighbridge/Commands/Storage/Initiate/InitiateStorageWeighingHandler.cs:394`; `B/Wms.Application/ForeignTrade/Common/Services/DepositProductEditing.cs:281`; `B/Wms.Application/Weighbridge/Common/Services/EntryCorrectionService.cs:810` |
| — | La regla de peso que sí funciona | El resumen del depósito saca el peso del depósito con `StorageMerchandiseWeight.Of(entradas vigentes, LegacyMerchandiseWeightKg)` (`DEC-094`) y el de cada producto con `NationalizationRules.EntryWeight(líneas, n.º de productos, peso del depósito)` | `B/Wms.Application/Billing/Queries/GetDepositSummary/GetDepositSummaryHandler.cs:80-110`; `B/Wms.Application/Billing/Common/Services/StorageMerchandiseWeight.cs`; `B/Wms.Application/ForeignTrade/Common/Services/NationalizationRules.cs` |
| BR-02 | Excel de CPI | La fila del total de «Facturas» dice «Pendiente de número»: la fila de totales pasa por la función del N.º. La hoja «Productos» no tiene totales y su encabezado trae solo la carta porte y el importador | `F/app/features/billing/utils/billing-report-export.ts:141-155,170,182` |
| BR-03 | Inventario nacionalizado | El rango de levantes es obligatorio (hasta 366 días) y el FE pone por defecto el mes en curso. En los migrados salen 1 de 71 depósitos con mercancía nacionalizada en bodega. El legacy no filtraba por fecha | `B/Wms.Application/Reports/NationalizedInventory/NationalizedInventoryRange.cs:10-20`; `F/app/pages/reports/nationalized-inventory.vue:29-30`; `L/modulos/mod_inventario/reportenacionalizados.php` |
| BR-04 | PDF del diario de salidas | Sin fila de totales, sin firmas y con el manifiesto, el levante y la aceptación partidos en dos líneas (14 columnas, anchos relativos). El diario de ingresos sí tiene firmas | `B/Wms.Application/Warehouse/Common/Services/DailyOutgoingGoodsPdfService.cs:92-107`; `B/Wms.Application/Warehouse/Common/Services/DailyIncomingGoodsPdfService.cs:124-128` |
| BR-05 | Modalidad del diario de salidas | La consulta no filtra por modalidad: mezcla IMP, EXP e INSP. El legacy tenía un reporte por modalidad | `B/Wms.Application/Warehouse/Queries/GetDailyOutgoingGoodsReport/GetDailyOutgoingGoodsReportQuery.cs:11-15`; `B/Wms.Api/Controllers/v1/ReportController.cs:94-105` |
| BR-06 | Kardex | Sin el peso de ingreso, de las salidas ni de las existencias; sin la tasa del levante ni el total del valor en aduanas. `DeclaredWeightKg` lee `NetDeclaredWeight`, que nunca se llena, y no se muestra | `B/Wms.Application/Warehouse/Queries/GetWarehouseStorageMovements/GetWarehouseStorageMovementsHandler.cs:259`; `B/Wms.Application/Warehouse/Common/DTOs/WarehouseStorageMovementsReportDto.cs:54-73`; `L/modulos/mod_inventario/kardex.php:348-371,530-547` |
| BR-07 | Borradores en Inventario general | Se listan todos los que no están anulados; el importador sale solo del rol IMPORTER. Los borradores sin terceros dejan en blanco Importador, Agencia y Bodega(s), sin marca. El Excel no tiene totales ni el resumen de filtros | `B/Wms.Application/Reports/Queries/GetGeneralInventory/GetGeneralInventoryHandler.cs:23,111-118`; `F/app/pages/reports/general-inventory.vue:116-143,344-350` |
| BR-08 | Bodega de los migrados | 136 de 137 productos migrados sin ubicación: el export no trae la sección del legacy y el importador no la asigna | `T/consultas/v2/11_depositos.sql`; `B/Wms.Application/Administration/LegacyImport/Common/LegacyDepositRowParser.cs:56-120`; `B/Wms.Application/Administration/LegacyImport/Importers/DepositsImporter.cs`; `L/modulos/mod_inventario/reportegeneral.php:619-636` |
| BR-09 | Reporte de báscula | Cubre un solo día (`date`), sin filtros, sin tara ni repesa en columnas propias y sin Excel | `B/Wms.Api/Controllers/v1/WeighbridgeController.cs:902-925`; `B/Wms.Application/Weighbridge/Queries/GetDailyBillingReport/GetDailyBillingReportHandler.cs:21,103`; `B/Wms.Application/Weighbridge/Common/Dtos/DailyBillingReportDto.cs`; `F/app/pages/operations/weighbridge/reports.vue`; `L/modulos/mod_bascula/reporteingresos.php`, `reportecpi.php` |
| BR-10 | Facturación anual por día | Del mes se pasa a la lista de facturas; no hay un resumen por día | `L/modulos/mod_facturacion/informefacturacion.php`; `F/app/pages/billing/reports/annual.vue` |
| BR-11 | Póliza, detalle | Los totales solo traen `FobUsd`; no está el valor de la mercancía del ingreso | `B/Wms.Application/Reports/Common/DTOs/PolicyReportDtos.cs:12,34`; `B/Wms.Application/Reports/Queries/GetPoliciesDetail/GetPoliciesDetailHandler.cs` |
| BR-12 | Salidas a destino de abandono | Lista paginada sin totales, ni en pantalla ni en Excel | `B/Wms.Application/Reports/Queries/GetAbandonmentExits/GetAbandonmentExitsQuery.cs:13`; `F/app/pages/reports/abandonment-exits.vue` |
| BR-13 | Sin nacionalizar | No hay columna ni reporte; ya existe la regla `NationalizationBalance.PendingToNationalize` | `B/Wms.Application/ForeignTrade/Common/Services/NationalizationBalance.cs:34`; `B/Wms.Application/Reports/Common/DTOs/GeneralInventoryRowDto.cs:38-42` |
| BR-16 | PDF de Cobros por servicio | «Consecutivo» se parte en dos líneas (ancho relativo 0,9) | `B/Wms.Application/Reports/Pdf/ServiceChargesPdfService.cs:130` |

## 2. Decisiones

### Pesos (BR-01, BR-06)

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D1 | **Una sola regla de peso por producto del depósito.** Se extrae a un servicio puro y compartido (`DepositProductWeights` o un nombre parecido, en `B/Wms.Application/ForeignTrade/Common/Services/`) la regla de `GetDepositSummaryHandler.cs:80-110`: el peso del depósito es `StorageMerchandiseWeight.Of(entradas vigentes, LegacyMerchandiseWeightKg)`, y el de cada producto es `NationalizationRules.EntryWeight(líneas vigentes, n.º de productos, peso del depósito)`. El resumen del depósito pasa a usarla sin cambiar su resultado. Sin peso conocido queda nulo («—»), no 0 | BR-01; `DEC-094`; D25 de `plan-cerrado-ajustes-capacitacion-facturacion-2026-12-07.md` (mismo patrón que `EffectiveNetWeights`) |
| D2 | **Facturación por CPI** saca el peso de ingreso por producto de D1. El despachado se sigue prorrateando por cantidad (`GetDepositBillingHandler.cs:207-215`), y las existencias son ingreso − despachado. Con peso nulo, las tres columnas muestran «—» y no suman | BR-01 |
| D3 | **Kardex:** (a) el peso de ingreso por producto, de D1; (b) el peso de cada salida (`goods_exits.dispatched_weight`; si es de varios productos, el `allocated_weight` de cada línea) y su total; (c) el peso de las existencias (ingreso − despachado) y del saldo por nacionalizar (ingreso − peso levantado); (d) la tasa de cambio de cada levante (`import_releases.exchange_rate`); (e) el total del valor en aduanas de los levantes. `DeclaredWeightKg` sale del DTO (el FE no lo usa) | BR-06; `L/…/kardex.php` |

### Inventario nacionalizado (BR-03)

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D4 | **El rango de levantes pasa a ser opcional.** Sin fechas, el reporte lista toda la mercancía de importación con al menos un levante y existencias mayores que 0, con todos sus levantes, como el legacy. Con fechas se mantiene lo de hoy (mercancías con algún levante en el rango, máximo 366 días, inicial ≤ final). Si viene una sola fecha, es un 400 con «Indique las dos fechas o ninguna.». El FE abre sin fechas; el subtítulo del PDF y el resumen del Excel dicen «Todos los levantes» cuando no hay rango. **Cambia F05 D33 y C-F05-34**: al cerrar el plan se registra como decisión | P1; `L/…/reportenacionalizados.php` |

### Diario de salidas (BR-04, BR-05)

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D5 | `GET reports/daily-outgoing-goods` y su PDF aceptan `operationModalityCode` (IMP, EXP o INSP; opcional, sin él todos, como hoy). El FE tiene el selector de modalidad del diario de ingresos, con IMP por defecto. Fuera de IMP, la pantalla, el PDF y el Excel no muestran «Levante» ni «Aceptación DIAN» | BR-05; `L/…/reportediariosalidasexp.php` |
| D6 | El PDF del diario de salidas trae la fila de totales («Totales (n filas)» y la suma de la cantidad), las tres firmas del diario de ingresos («Jefe de Bodega», «Recibí conforme DIAN», «Firma Funcionario», con el mismo `SignatureCell`) y anchos fijos que dejan el manifiesto, el levante y la aceptación en una sola línea. La pantalla muestra el total de la cantidad junto al conteo de filas | BR-04; `L/…/reportediariosalidas.php` |

### Excel y totales (BR-02, BR-07, BR-11, BR-12, BR-16)

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D7 | **Excel de CPI:** la fila de totales de «Facturas» dice «Total» en la primera columna (no pasa por la función del N.º); «Productos» tiene su fila de totales; el resumen del encabezado agrega el manifiesto, el ingreso, la tasa, el valor de la mercancía y la agencia, como el PDF | BR-02 |
| D8 | **Excel de Inventario general:** la fila de totales de la API (`totals`) y el resumen de los filtros aplicados | BR-07 |
| D9 | **Póliza, detalle:** cada fila trae el valor de la mercancía del ingreso (`cargoValueUsd`, de `warehouse_storages.cargo_value`, en la moneda del depósito, con su `currency`), y los totales agregan el ingreso, lo nacionalizado, lo despachado, las existencias y el número de levantes. Pantalla y Excel los muestran. Los rótulos de FOB y CIF siguen `DEC-029` | BR-11; `L/…/reportepolizadetalle.php` |
| D10 | **Salidas a destino de abandono:** la API trae `totals` con la suma de la cantidad (`ReportResult`, como Inventario general); pantalla y Excel la muestran | BR-12; `L/…/reporteabandonos.php` |
| D11 | **PDF de Cobros por servicio:** «Consecutivo» con un ancho mínimo que no lo parta | BR-16 |

### Inventario general (BR-07, BR-13)

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D12 | **Columna «Por nacionalizar»** en las filas de importación, con `NationalizationBalance.PendingToNationalize(recibido, levantado)`, y su total. En EXP e INSP va vacía («—») y no suma. Pantalla y Excel. No hay reporte propio | P3; `L/…/reportesinnacionalizar.php` |
| D13 | **Borradores:** cada fila trae `storageStatus`; un borrador muestra la etiqueta «Borrador» junto al número del depósito (en el Excel, «(Borrador)» en la misma celda). Si no hay importador, la columna muestra el cliente del servicio (`service_records.customer_id`) con la marca «(cliente)»; si tampoco hay cliente, «—» | P5 |

### Reporte de báscula (BR-09)

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D14 | `GET weighbridge/reports/daily-billing` (y `/pdf`) acepta `from` y `to` (hasta **31 días**, como Cobros por servicio; inicial ≤ final). `date` sigue valiendo y equivale a `from = to = date`. Filtros opcionales: modalidad, cliente (destinatario), placa y N.º de documento comercial (CPI), que cubre `L/…/reportecpi.php` | P2 |
| D15 | Cada fila agrega la fecha (además de la hora), el peso bruto, la tara, el neto (regla `EffectiveNetWeights` de D25) y la repesa (el peso de la repesa, o «—»), y los totales de bruto, tara, neto, subtotal, IVA y total. La página tiene «Desde / Hasta», los filtros, «Exportar Excel» y el PDF. El título del PDF dice el rango. El menú y los roles no cambian | P2; `L/…/reporteingresos.php` |

### Migración (BR-08)

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D16 | **Descartada el 2026-12-08** («Sí, quita BE-3»): el legacy no guarda la bodega de ningún depósito vivo (§5, fila BE-3). Lo que decía: el export `T/consultas/v2/11_depositos.sql` agrega una **columna 24 opcional, `secciones`**, con las secciones activas de cada producto del depósito y sus unidades (`productodetalle_x_seccion` → `seccion`, como `L/…/reportegeneral.php:621-630`), en el formato que fije BE-3 (por ejemplo `id_seccion:unidades|…`). El importador de depósitos la lee: la sección con más unidades es la ubicación principal (`WarehouseStorageProduct.WarehouseLocationId`), y las demás quedan como asignaciones (`warehouse_storage_product_placements`, con su cantidad). Las secciones se resuelven con la correspondencia de `Locations` (`04_ubicaciones`). Un CSV de 23 columnas sigue valiendo, sin ubicación, como D10 del despliegue final. Debe estar antes de la F3 del despliegue final | P4; `D/planes/sprint-11/despliegue-final/plan-cerrado-despliegue-final-fase-2-2026-12-03.md` D10 y paso 2 de F3 |

### Opcional (BR-10)

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D17 | **Solo si el usuario confirma que Facturación lo usa:** en Facturación anual, el bloque de cada mes trae un resumen por día (día, número de facturas y total), en pantalla, PDF y Excel. Sin esa confirmación, la fase OP no se lanza y el plan se cierra sin ella | P6; `L/…/informefacturacion.php` |

## 3. Contratos

| Código | Endpoint | Cambio | ¿Aditivo? |
| --- | --- | --- | --- |
| C-BR-01 | `GET reports/deposit-billing` (y PDF) | Los pesos de `products` son nulos cuando no hay peso (hoy 0) | Sí en la forma; cambia el valor (de 0 a nulo o al peso real) |
| C-BR-02 | `GET warehouse/movements-report` (y PDF) | Por producto: `receivedWeightKg`, `dispatchedWeightKg`, `currentWeightKg` y `pendingWeightKg`; por levante: `exchangeRate`; por salida: `weightKg`; en `totals`: los pesos y `releasesValueUsd`. Sale `declaredWeightKg` | Sí, salvo la salida de `declaredWeightKg` (el FE no lo usa) |
| C-BR-03 | `GET reports/nationalized-inventory` (y PDF) | `releaseDateFrom` y `releaseDateTo` opcionales (las dos o ninguna); la respuesta los trae nulos sin rango | Sí |
| C-BR-04 | `GET reports/daily-outgoing-goods` (y PDF) | `operationModalityCode` opcional; la respuesta trae la modalidad aplicada y `totalQuantity` | Sí |
| C-BR-05 | `GET reports/policies/detail` | En las filas, `cargoValue` y `currency`; en `totals`, `receivedQuantity`, `nationalizedQuantity`, `dispatchedQuantity`, `currentStock` y `releaseCount` | Sí |
| C-BR-06 | `GET reports/abandonment-exits` | `totals` con `quantity`, junto a la página | Sí, si `ReportResult` serializa como la página más `totals`. BE-2 lo confirma y, si no, lo marca como no aditivo para que FE-1 lo tome en la misma entrega |
| C-BR-07 | `GET reports/general-inventory` | En las filas, `pendingToNationalize` (nulo fuera de IMP), `storageStatus` y `customerName`; en `totals`, `pendingToNationalize` | Sí |
| C-BR-08 | `GET weighbridge/reports/daily-billing` (y PDF) | `from`, `to`, `operationModalityCode`, `customerId`, `vehiclePlate` y `documentNumber` opcionales (`date` sigue); por fila, `grossWeight`, `tareWeight`, `reweighWeight` y la fecha; totales de pesos | Sí |
| C-BR-09 (OP) | `GET reports/billing-annual` (y PDF) | Por mes, `days` (día, número de facturas, total) | Sí |

Los nombres exactos de los campos los fija BE siguiendo a los vecinos, y quedan en el reporte de cierre de cada fase.

## 4. Archivos

**BE-1 (pesos y nacionalizado: D1 a D4):**
- `B/Wms.Application/ForeignTrade/Common/Services/` (servicio nuevo de D1); `B/Wms.Application/Billing/Queries/GetDepositSummary/GetDepositSummaryHandler.cs` (usa D1).
- `B/Wms.Application/Reports/Queries/GetDepositBilling/GetDepositBillingHandler.cs`; `B/Wms.Application/Reports/Common/DTOs/BillingReportDtos.cs` (`DepositBillingProductDto`); el PDF de CPI.
- `B/Wms.Application/Warehouse/Queries/GetWarehouseStorageMovements/GetWarehouseStorageMovementsHandler.cs`, `B/Wms.Application/Warehouse/Common/Services/KardexAggregator.cs`, `B/Wms.Application/Warehouse/Common/DTOs/WarehouseStorageMovementsReportDto.cs` y el PDF del kardex.
- `B/Wms.Application/Reports/NationalizedInventory/NationalizedInventoryRange.cs`, `GetNationalizedInventoryQuery.cs` (handler), `NationalizedInventoryPdfService.cs`; `B/Wms.Api/Controllers/v1/NationalizedInventoryReportController.cs`.
- Pruebas: `Wms.Tests` (regla D1: un producto, varios, migrado con `LegacyMerchandiseWeightKg`, sin peso; rango opcional) y `Wms.IntegrationTests` (CPI y kardex con pesos; nacionalizado sin rango).

**BE-2 (diarios, póliza, abandono, inventario general y PDF de cobros: D5, D6, D9 a D13 en la API):**
- `B/Wms.Application/Warehouse/Queries/GetDailyOutgoingGoodsReport/*`, `B/Wms.Application/Warehouse/Common/DTOs/DailyOutgoingGoodsReportRowDto.cs` (y el DTO del reporte), `B/Wms.Application/Warehouse/Common/Services/DailyOutgoingGoodsPdfService.cs`, `B/Wms.Api/Controllers/v1/ReportController.cs`.
- `B/Wms.Application/Reports/Queries/GetPoliciesDetail/*`, `B/Wms.Application/Reports/Common/DTOs/PolicyReportDtos.cs`.
- `B/Wms.Application/Reports/Queries/GetAbandonmentExits/*`.
- `B/Wms.Application/Reports/Queries/GetGeneralInventory/GetGeneralInventoryHandler.cs`, `B/Wms.Application/Reports/Common/DTOs/GeneralInventoryRowDto.cs`.
- `B/Wms.Application/Reports/Pdf/ServiceChargesPdfService.cs` (D11).
- Pruebas: los handlers tocados y los PDF (texto con totales y firmas).

**BE-3 (bodega de los migrados: D16), quitada el 2026-12-08:**
- `T/consultas/v2/11_depositos.sql` (la columna 24; fuera de git: el cambio del script se describe en el cierre de la fase, sin datos).
- `B/Wms.Application/Administration/LegacyImport/Common/LegacyDepositRowParser.cs`, `B/Wms.Application/Administration/LegacyImport/Importers/DepositsImporter.cs`.
- Pruebas: el parser (23 y 24 columnas, formato inválido) y el importador (principal y asignaciones).
- Si el formato del CSV cambia, se anota en el plan del despliegue final (D10 y paso 2 de F3).

**BE-4 (reporte de báscula: D14, D15, API):**
- `B/Wms.Api/Controllers/v1/WeighbridgeController.cs:902-925`, `B/Wms.Application/Weighbridge/Queries/GetDailyBillingReport/*`, `B/Wms.Application/Weighbridge/Common/Services/DailyBillingReportBuilder.cs`, `DailyBillingPdfService.cs`, `B/Wms.Application/Weighbridge/Common/Dtos/DailyBillingReportDto.cs`.
- Pruebas: el rango (tope y orden), los filtros, los totales y que `date` siga respondiendo igual.

**FE-1 (D2, D3, D4, D5 a D10, D12, D13 en pantalla, PDF y Excel; depende de BE-1 y BE-2):**
- `F/app/pages/billing/reports/deposit-billing.vue`, `F/app/features/billing/utils/billing-report-export.ts` y su contrato.
- `F/app/pages/reports/warehouse-movements.vue`, `F/app/features/reports/utils/kardex-movements.ts`, `F/app/features/reports/types/index.ts`.
- `F/app/pages/reports/nationalized-inventory.vue`, `F/app/features/reports/contracts/nationalized-inventory.ts`, `F/app/features/reports/services/nationalized-inventory.http.ts` y `nationalized-inventory.source.ts`.
- `F/app/pages/reports/daily-outgoing-goods.vue`, `F/app/features/reports/types/daily-outgoing-goods.ts`.
- `F/app/pages/reports/policies.vue`, `F/app/features/reports/types/policies.ts`.
- `F/app/pages/reports/abandonment-exits.vue`, `F/app/features/reports/types/abandonment-reports.ts`.
- `F/app/pages/reports/general-inventory.vue`, `F/app/features/reports/types/general-inventory.ts`, `F/app/features/reports/services/reports-service.ts`.
- Specs de cada página o util tocada.

**FE-2 (D14, D15; depende de BE-4 y de FE-1):**
- `F/app/pages/operations/weighbridge/reports.vue`, `F/app/features/weighbridge/composables/useDailyBillingReport.ts` y sus tipos.

**OP (D17; solo si se confirma P6):** `B/Wms.Application/Reports/Queries/GetBillingAnnual/*` y su PDF; `F/app/pages/billing/reports/annual.vue` y `billing-report-export.ts`.

**I:** este plan, `D/planes/README.md`, `D/contexto/decisiones.md` (decisión nueva por D4, que cambia F05 D33), `D/contexto/estado.md`, el análisis (estado) y los casos de §6.

## 5. Fases

| Fase | Qué | Depende de | Criterio de salida |
| --- | --- | --- | --- |
| BE-1 | D1 a D4 | — | `dotnet build` sin errores; pruebas de Reports, Billing, Warehouse y ForeignTrade en verde; modelo sin cambios (`has-pending-model-changes` limpio). En la API local sobre `wmsdb`, el CPI de un depósito con camiones pesados trae pesos distintos de 0. **Cerrada** el 2026-12-08 (BE `02206b3a`, rama `ac/barrido-reportes` desde `develop` `a82dff3a`): `dotnet build` sin errores; `Wms.Tests` 3623 → 3635 y `Wms.IntegrationTests` 1223 → 1227, todo en verde; `has-pending-model-changes` limpio, sin migración. API local sobre `wmsdb`: el CPI de un depósito de un producto trae ingreso, despachado y existencias con valor (igual en el PDF); el kardex trae el peso de ingreso, la tasa de cada levante y el total del valor en aduanas; el nacionalizado sin fechas responde y con una sola fecha da 400 «Indique las dos fechas o ninguna.». Desvíos: en un depósito de varios productos sin neto por línea, D1 deja el peso de cada producto nulo («—»); el peso despachado del kardex es nulo si alguna salida no tiene peso o si las salidas no cubren lo despachado (migrados); el saldo por nacionalizar no tiene tope en 0 (D3); cada línea de salida del kardex suma `weightKg` (aditivo); el PDF sin rango se llama `inventario-nacionalizado-todos.pdf`; el asunto del commit no sigue el estilo `feat(…)` y no se reescribe. Contratos en §9 |
| BE-2 | D5, D6, D9 a D13 (API) | BE-1 (misma rama) | Ídem. PDF del diario de salidas verificado con `pdftotext`: totales, firmas y números sin partir. **Cerrada** el 2026-12-08 (BE `55659ec9`): `dotnet build` sin errores; `Wms.Tests` 3635 → 3657 y `Wms.IntegrationTests` 1227 → 1230, todo en verde; modelo sin cambios. API local sobre `wmsdb`: el diario de salidas por modalidad suma igual que sin filtro (IMP + EXP + INSP) y da 400 con una modalidad inválida; su PDF, revisado con `pdftotext`, trae «Totales (n filas)», las tres firmas y los números de 15 dígitos en una línea, y sin «Levante» ni «Aceptación DIAN» en EXP e INSP; Póliza trae sus totales; abandono responde `{ items, totals }`; Inventario general trae borradores, «Por nacionalizar» (nulo con EXP) y cliente; «Consecutivo» de Cobros en una línea. **C-BR-06 no es aditivo:** `data` pasa de lista a `{ items, totals }`, así que FE-1 va en la misma fusión (ya era así, §7). Desvíos: los totales de Póliza cuentan cada producto una vez aunque tenga varios levantes en el mes, como el legacy (FE-1 usa `totals`, no suma filas); sin total de `cargoValue` (monedas mezcladas); un valor inválido de modalidad es 400 «La modalidad debe ser IMP, EXP o INSP.»; las firmas pasan a un componente compartido, `DailyReportSignatures`. Fuera del plan y sin tocar: «Tipo doc.» del PDF del diario parte «CARTA-PORTE» (ya pasaba). Contratos en §9 |
| BE-3 | D16 | BE-2 (misma rama) | Ídem, más la simulación y la carga del CSV nuevo en una base aparte (copia de `wms_capacitacion` o `wms_ensayo_df`), con «Bodega(s)» llena en Inventario general para los migrados. **Debe cerrar antes de la F3 del despliegue final**. **Detenida** el 2026-12-08 antes de tocar código (rama sin cambios en `55659ec9`): el legacy no guarda la bodega de ningún depósito vivo. `productodetalle_x_seccion` tiene 284 filas, todas en estado «libre», de un solo día de 2013 y sin enlace a ningún depósito; ninguna de las 133 filas del export vigente tiene sección, y el esquema no tiene otra columna de ubicación. La columna 24 saldría vacía y «Bodega(s)» no se llenaría; en el legacy también sale vacía. Además, el export vigente es `T/consultas/v5/11_depositos.sql` (23 columnas), no el de `v2`. **Quitada** el 2026-12-08 por el usuario («Sí, quita BE-3»), de las tres opciones (hacer igual el mecanismo, quitarla u otra fuente): BR-08 se cierra como «el legacy no tiene el dato» y la ubicación de los migrados se registra en la v2 con el flujo de ubicación. El export, el importador y el plan del despliegue final no cambian. Evidencia, solo con conteos, en la nota de la sesión `br-be3-bloqueo-d16-sin-datos.md` |
| BE-4 | D14, D15 (API) | BE-2 (misma rama; BE-3 se quitó) | Ídem, más las pruebas de Weighbridge. **Cerrada** el 2026-12-08 (BE `958610c7`, desde `55659ec9`): `dotnet build` sin errores; `Wms.Tests` 3657 → 3695 y `Wms.IntegrationTests` 1230 → 1233, todo en verde; modelo sin cambios. API local sobre `wmsdb` (24/11 al 07/12): las cuatro modalidades suman los ciclos y el total del rango; Σ neto de las filas = `totalNetWeight`; placa, documento y cliente filtran bien; `date=D` devuelve el mismo JSON que `from=D&to=D`; los 400 salen con su mensaje. PDF por rango revisado con `pdftotext`: título con el rango, filtros, columnas Bruto, Tara, Neto y Repesa, y «Totales (n filas)» igual a la API; el PDF de un día no cambia. Contrato aditivo, salvo que la llamada sin ningún parámetro pasa a 400 (antes daba un reporte vacío). Desvíos: la repesa es el segundo pesaje del ciclo, como el «REPESAJE» del tiquete y el historial (F03), así que en un ciclo de dos pesajes repite un peso de la fila; bruto y tara son los del camión con la regla `WeighingTotals` del reporte y un camión con varios depósitos cuenta una vez en los totales; el filtro de modalidad acepta también OTH (Solo Pesaje); el cliente es el destinatario de la factura; placa y documento buscan por contenido; `date` con rango da 400; en el PDF, Bruto y Tara reemplazan «1er Peso» y «2do Peso» (siguen en la API) y los nulos salen «—». Contrato en §9 |
| FE-1 | D2 a D10, D12, D13 (FE) | BE-1 y BE-2 | Specs de reportes y de Facturación en verde; `yarn typecheck` 0; `eslint` de lo tocado 0. **Cerrada** el 2026-12-08 (FE `14e72cf`, rama `ac/barrido-reportes` desde `develop` `2e2944e`): Vitest 237 → 240 archivos y 1562 → 1575 pruebas, en verde; `yarn typecheck` 0; `eslint` de los 32 archivos tocados 0; `yarn lint` 57 → 56 errores (sin `.claude/worktrees/`); `yarn build` con código 0. Pantallas revisadas en `wms-frontend-mock` con respuestas armadas según C-BR-01 a C-BR-07, sin API real (BE-3 corría en el checkout del backend): la revisión contra el API de la rama, los Excel y los PDF quedan para I. Desvíos: la fila de totales de Inventario general tenía `colspan` 8 con 9 columnas y los totales salían corridos (pasa a 9); los Excel del diario de salidas, de la póliza y del inventario general pasan a utils propios con specs, y el del kardex a `kardex-movements.ts`; se tocó `NationalizedInventoryReport.vue`, fuera de §4, para «Todos los levantes»; con varios productos, «Despachos» del Excel del kardex lleva una columna de peso por producto; el selector de modalidad del diario de salidas no tiene «Todas», como el de ingresos |
| FE-2 | D14, D15 (FE) | BE-4 y FE-1 | Ídem. **Cerrada** el 2026-12-08 (FE `8430d79`, desde `14e72cf`): Vitest 240 → 241 archivos y 1575 → 1593 pruebas, en verde; `yarn typecheck` 0; `eslint` de los 7 archivos tocados 0 (se corrigieron 4 errores previos de `weighbridge-service.ts`); `yarn build` con código 0. QA-BR-13 en el navegador contra el API de la rama sobre `wmsdb`, como Báscula: una semana sin filtros, modalidad con placa, un cliente con el buscador y una semana con repesas, con los totales de pantalla iguales a los del API; un rango de 32 días muestra «El reporte admite hasta 31 días.» y deshabilita consultar y exportar; el PDF sale con el mismo rango y filtros (sus totales cuadran con la pantalla) y el Excel trae el rango, los filtros, 15 columnas y la fila de totales. Desvíos: el API deja el texto útil del 400 en `errors[].description` y la página muestra ese detalle; se tocó `weighbridge-service.ts`, fuera de §4, porque es el que llama al API; pantalla y Excel suman «Documento» y «Factura». Para I: el filtro por documento no se probó en el navegador (sí en specs y en el API) |
| OP (opcional) | D17 | FE-1; solo con la confirmación de P6 | Ídem en BE y FE |
| I | QA local en navegador, suite completa, docs y fusión | Todas las anteriores que se lancen | Casos de §6 en PASA sobre `wmsdb` y sobre una base con migrados (copia de `wms_capacitacion`, con su API aparte); `dotnet test` completo; `yarn build`, `yarn test`, `yarn typecheck` y `yarn lint` (igual o menos errores que `develop`); fusión `--no-ff` a `develop` con la aprobación del usuario **Cerrada** el 2026-12-08. Suite en la rama: `dotnet build` sin errores; `Wms.Tests` 3695 → 3698 (3 pruebas nuevas de la corrección) y `Wms.IntegrationTests` 1233, todo en verde; `has-pending-model-changes` limpio; `yarn test` 241 archivos y 1593 pruebas en verde; `yarn typecheck` 0; `yarn lint` 52 errores (`develop`: 57; sin `.claude/worktrees/`); `yarn build` código 0. QA en el navegador, con pantalla, PDF (`pdftotext`) y Excel leídos: sobre `wmsdb`: QA-BR-01, 03 a 09 y 11 a 14 en PASA; sobre `wms_barrido_cap`: QA-BR-02, QA-BR-06 (71 depósitos sin fechas en pantalla, PDF y Excel; 58 con un semestre) y los pesos del kardex de un migrado, en PASA. QA-BR-12 se probó marcando de forma temporal una ciudad como destino de abandono, que luego se revirtió. Corrección: la columna «Tasa» (D3) partía en dos líneas los números de levante y de aceptación en el PDF del kardex (BE `00fabd36`, `ReleaseColumnWeights`, con su prueba). Aceptado por el usuario al aprobar («Sí, fusiona»): CPI prorratea el peso despachado y el kardex usa el peso real con «—»; celdas vacías en los Excel para los pesos desconocidos; y la repesa es el segundo pesaje. Entorno: el API sobre migrados se levantó con el script de `.claude/scripts/` desde el shell, porque el lanzador no lo ejecuta desde `/Volumes`; el `admin` de la copia tomó el hash del de `wmsdb`. Fusión `--no-ff` en `develop` el 2026-12-08: BE `c46eec7b` (desde `00fabd36`) y FE `47f86ad` (desde `8430d79`) |

**Orquestación:** una sesión por fase, lanzada por la sesión orquestadora, que verifica cada cierre y lo registra en este plan y en `planes/README.md`. Las sesiones de fase no editan `docs/`. Dos carriles, uno por repo, una fase a la vez en cada uno:
- BE: BE-1 → BE-2 → BE-4 (BE-3 se quitó el 2026-12-08).
- FE: FE-1 empieza cuando cierra BE-2; FE-2, cuando cierran BE-4 y FE-1.
- OP, solo si el usuario confirma P6, después de FE-1.
- I va al final.
- ~~Si la F3 del despliegue final se acerca antes de que llegue el turno de BE-3, BE-3 puede ir primero: no depende de BE-1 ni de BE-2.~~ Ya no aplica: BE-3 se quitó.

**Ramas:** `ac/barrido-reportes` desde `develop` (BE `a82dff3a`, FE `2e2944e`), en BE y FE. Hoy los dos checkouts están limpios en `develop`. Commit al cerrar cada fase y push de la rama. La fusión en `develop` espera la QA del usuario (`DEC-081`). Si antes llegan a `develop` otros cambios en los mismos archivos, la rama se actualiza desde `develop` al empezar la fase siguiente.

**Base de migrados para la QA:** `wms_migracion` no sube a `develop` (falla `ReplaceLoadingOrderWithGoodsExit`, análisis §6). Se usa una copia de `wms_capacitacion` (carga v5) con su API aparte, en una configuración de `.claude/launch.json` que agrega la sesión dueña de la carpeta.

## 6. QA (local, navegador)

| Caso | Pasos | Esperado |
| --- | --- | --- |
| QA-BR-01 | CPI de un depósito con 3 camiones pesados, en pantalla, PDF y Excel | Pesos de ingreso, despachados y existencias distintos de 0, iguales al resumen del depósito en Facturación |
| QA-BR-02 | CPI de un migrado | El peso de ingreso es el del legacy (`LegacyMerchandiseWeightKg`) |
| QA-BR-03 | CPI de un depósito con varios productos sin peso por línea | «—» en los pesos, sin 0 |
| QA-BR-04 | Excel de CPI | «Facturas» cierra con «Total»; «Productos» con su fila de totales; el encabezado con el manifiesto, el ingreso, la tasa, el valor y la agencia |
| QA-BR-05 | Kardex de un depósito con salidas pesadas y dos levantes | Peso de ingreso, de cada salida, de las existencias y por nacionalizar; tasa de cada levante; total del valor en aduanas; igual en el PDF y el Excel |
| QA-BR-06 | Inventario nacionalizado sin fechas, sobre los migrados | Salen todos los depósitos con mercancía nacionalizada y existencias; con un rango, solo los de levantes en el rango; con una sola fecha, el mensaje de D4 |
| QA-BR-07 | Diario de salidas en IMP y en EXP | Cada uno con sus filas; en EXP no salen «Levante» ni «Aceptación DIAN» |
| QA-BR-08 | PDF del diario de salidas | Fila de totales, las tres firmas, y el manifiesto, el levante y la aceptación en una línea |
| QA-BR-09 | Inventario general con borradores y con importación y exportación | «Borrador» en los borradores; el cliente marcado si no hay importador; «Por nacionalizar» en IMP y «—» en EXP; Excel con totales y filtros |
| QA-BR-10 | Inventario general sobre los migrados (después de BE-3) | «Bodega(s)» llena; el filtro por ubicación los encuentra. **Sale del plan con BE-3** (el legacy no tiene el dato) |
| QA-BR-11 | Póliza, detalle de un mes | El valor de la mercancía por fila y los totales de cantidades y levantes, en pantalla y Excel |
| QA-BR-12 | Salidas a destino de abandono con datos | La suma de la cantidad en pantalla y Excel |
| QA-BR-13 | Reporte de báscula de una semana, con y sin filtros, en pantalla, PDF y Excel | Bruto, tara, neto y repesa por fila; totales que cuadran con el historial de báscula; un rango de 32 días da el mensaje del tope; con una sola fecha responde como hoy |
| QA-BR-14 | PDF de Cobros por servicio › Báscula | «Consecutivo» en una línea |
| QA-BR-15 (OP) | Facturación anual con P6 confirmada | Resumen por día en cada mes, en pantalla, PDF y Excel |

## 7. Riesgos

- **D1 cambia lo que se ve en CPI y en el kardex** (de 0 a un peso o a «—»). Es la corrección. No cambia ningún cobro: la facturación ya usa `StorageMerchandiseWeight`. Conviene cotejar un depósito real en QA-BR-01.
- **D4 cambia una decisión de F05 (D33):** sin rango, el reporte puede ser largo (los 71 migrados con nacionalizados y existencias). Se pagina en pantalla; el PDF y el Excel van completos.
- **D16 toca la carga del despliegue final:** el CSV con 24 columnas se ensaya en una base aparte antes de F3. Las secciones sin correspondencia en `Locations` se reportan como aviso de fila, no como error, para no rechazar el depósito. **Ya no aplica:** BE-3 se quitó el 2026-12-08.
- **C-BR-06:** si `ReportResult` no conserva la forma de la página, el cambio no es aditivo y FE-1 debe ir en la misma entrega (las dos fases van en la misma fusión).
- **D14:** un rango de 31 días con todos los ciclos puede pesar; el tope y los filtros lo acotan.

## 8. Fuera de este plan

- **Historia anterior al corte (P13):** los migrados no traen camiones, salidas ni facturas viejas. Los diarios, las salidas del kardex y las facturas de CPI de antes del corte se siguen consultando en el legacy.
- **Portal externo para las agencias** (el legacy tenía `L/reportesweb/` con acceso para la SIA): «Ingresos por agencia» sigue siendo una consulta interna.
- **Colmotores** y sus reportes (no se migra).
- **El resumen por día de Facturación anual (D17)**, si el usuario no confirma P6.
- **Recrear `wms_migracion`** con la carga v5: es un tema de entorno local, no de reportes.
- **La bodega de los migrados (BR-08, BE-3):** se quitó el 2026-12-08 porque el legacy no guarda la ubicación de ningún depósito vivo; en el legacy «Bodega(s)» también sale vacía. La ubicación se registra en la v2 con el flujo de ubicación cuando se necesite.

## 9. Contratos fijados por las fases

### BE-1 (C-BR-01 a C-BR-03, BE `02206b3a`)

Nombres en camelCase, como salen en `data` de `ApiResponse`. Pesos en kg; «nulo» es `null` en el JSON y «—» en los PDF.

**Regla común (D1), `DepositProductWeights`** (`B/Wms.Application/ForeignTrade/Common/Services/`): el peso del depósito es la suma del peso de mercancía de las entradas vigentes más `LegacyMerchandiseWeightKg` (nulo si da 0). El peso de ingreso de un producto es la suma del neto de sus líneas vigentes; si ninguna tiene neto y el depósito tiene un solo producto, es el peso del depósito; si no, nulo. Hoy ninguna línea trae neto: un depósito de un producto toma el peso del depósito y uno de varios queda nulo por producto. La usan el resumen del depósito (sin cambios en su resultado), CPI y el kardex.

**C-BR-01, `GET reports/deposit-billing` (y PDF):** en `products[]`, `receivedWeightKg`, `dispatchedWeightKg` y `currentWeightKg` pasan a `number | null`. El despachado es `round(recibido × cantidad despachada ÷ cantidad recibida, 2)`, nulo si el recibido es nulo; existencias = recibido − despachado. La API no trae totales de pesos: el PDF suma solo los conocidos y pone «—» si no hay ninguno; FE-1 hace lo mismo en pantalla y Excel.

**C-BR-02, `GET warehouse/movements-report` (y PDF):** sale `products[].declaredWeightKg`. Nuevos, todos `number | null`:
- `products[]`: `receivedWeightKg` (D1), `dispatchedWeightKg` (suma de las líneas de sus salidas; nulo si alguna no tiene peso o si las salidas no cubren `dispatchedQuantity`; 0 sin despachos), `currentWeightKg` y `pendingWeightKg` (recibido − peso levantado; nulo fuera de importación; sin tope en 0).
- `releases[]`: `exchangeRate`.
- `dispatches[]`: `weightKg`, y cada línea (`KardexDispatchLineDto`) suma `weightKg` (el `dispatched_weight` si la salida es de un solo producto; si no, el `allocated_weight` de la línea).
- `totals`: `receivedWeightKg`, `nationalizedWeightKg`, `pendingWeightKg`, `dispatchedWeightKg`, `currentWeightKg` y `releasesValueUsd` (suma de `fobUsd`, «Total valor en aduanas»).

**C-BR-03, `GET reports/nationalized-inventory` (y PDF):** `releaseDateFrom` y `releaseDateTo` opcionales, las dos o ninguna; con una sola, 400 «Indique las dos fechas o ninguna.». Sin rango lista la mercancía de importación de depósitos no anulados con al menos un levante y existencias mayores que 0, con todos sus levantes; con rango, igual que antes. La respuesta trae las dos fechas nulas sin rango. El PDF dice «Todos los levantes» y se llama `inventario-nacionalizado-todos.pdf`; el Excel de FE-1 usa el mismo rótulo.

### BE-2 (C-BR-04 a C-BR-07, BE `55659ec9`)

**C-BR-04, `GET reports/daily-outgoing-goods` (y PDF), aditivo:** `operationModalityCode` opcional (`IMP`, `EXP` o `INSP`; filtra por la modalidad del depósito de cada línea); un valor inválido da 400 «La modalidad debe ser IMP, EXP o INSP.». La respuesta suma `operationModalityCode` (nulo = todas) y `totalQuantity`. El PDF quita «Levante» y «Aceptación DIAN» con EXP o INSP, muestra la modalidad si se filtró, la fila «Totales (n filas)» y las tres firmas, y da ancho fijo al manifiesto, al levante y a la aceptación. FE-1: selector con IMP por defecto, las mismas columnas ocultas en pantalla y Excel, y `totalQuantity` junto al conteo.

**C-BR-05, `GET reports/policies/detail`, aditivo:** por fila, `cargoValue` (`number | null`, se repite en las filas del mismo depósito) y `currency`. En `totals`, además de `fobUsd`: `receivedQuantity`, `nationalizedQuantity`, `dispatchedQuantity` y `currentStock` de todo el filtro, con cada producto una sola vez, y `releaseCount` (= número de filas). Sin total de `cargoValue`. FE-1 usa `totals` y no suma las filas.

**C-BR-06, `GET reports/abandonment-exits`, no aditivo:** `data` pasa de la lista a `{ items, totals: { quantity } }`, con `pagination` al lado; `items[]` no cambia y `totals.quantity` es de todo el filtro. FE-1 cambia `getAbandonmentExits` (`reports-service.ts`), `useAbandonmentReports.ts`, `abandonment-exits.vue` y su Excel, y va en la misma fusión.

**C-BR-07, `GET reports/general-inventory`, aditivo:** por fila, `pendingToNationalize` (`number | null`, nulo fuera de importación, sin tope en 0), `storageStatus` (`Draft`, `Confirmed` o `Closed`) y `customerName` (solo cuando no hay importador). En `totals`, `pendingToNationalize` (nulo si el filtro no tiene productos de importación). FE-1: «Borrador» junto al depósito («(Borrador)» en el Excel) y el cliente con la marca «(cliente)» en la columna del importador.

**D11:** «Consecutivo» del PDF de Cobros por servicio con ancho fijo, sin cambio de contrato.

### BE-4 (C-BR-08, BE `958610c7`)

**`GET weighbridge/reports/daily-billing` (y `/pdf`):**
- Parámetros: `date` (un día, igual que `from = to = date`) o `from` y `to` juntos (días de Colombia, hasta 31 contando los dos); opcionales `operationModalityCode` (`IMP`, `EXP`, `INSP` u `OTH`), `customerId` (destinatario de la factura de la fila), `vehiclePlate` y `documentNumber` (los dos por contenido, sin mayúsculas). Modalidad y placa filtran ciclos; cliente y documento filtran filas.
- Errores 400: «Elija la fecha inicial y la final del reporte.» (sin fechas), «Indique la fecha o el rango (desde y hasta), no los dos.», «La fecha final no puede ser anterior a la inicial.», «El reporte admite hasta 31 días.», «La modalidad debe ser IMP, EXP, INSP u OTH.» y «El cliente seleccionado no es válido.».
- Respuesta, solo campos nuevos: en la raíz, `from`, `to` (`date` sigue y es igual a `from`), los filtros aplicados (`operationModalityCode`, `customerId`, `customerName`, `vehiclePlate`, `documentNumber`, nulos sin filtro), `totalGrossWeight` y `totalTareWeight` (cada ciclo una vez). Por fila, `date`, `grossWeight`, `tareWeight` y `reweighWeight` (`number | null`; la repesa es el segundo pesaje del ciclo) y `documentNumber`. Los totales que ya había no cambian (`totalNetWeight`, `totalSubTotal`, `totalTax`, `totalInvoiced`, conteos de ciclos). Filas en orden de `createdAt`.
- PDF: con un día, el título y el archivo de antes; con varios, «REPORTE DE FACTURACIÓN DE BÁSCULA», «Del … al …» y `reporte-facturacion-<from>-a-<to>.pdf`; línea de filtros; columnas Fecha, Hora, Ticket, Placa, Destinatario, Tipo, Factura, Bruto, Tara, Neto, Repesa, Subtotal, IVA y Total; fila «Totales (n filas)» y «Peso Bruto Total» y «Tara Total» en el bloque de totales.
- FE-2: «Desde / Hasta» (hoy por omisión) y `from`/`to` en vez de `date`; los filtros; las columnas nuevas; los totales de la API sin sumar filas; el Excel con las mismas columnas, la fila de totales y el rango y los filtros en el encabezado; los 400 se muestran tal cual.
