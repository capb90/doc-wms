# Análisis — Barrido de reportes legacy ↔ v2 (hallazgo 10)

> **Fecha:** 8 de diciembre de 2026. **Estado:** análisis terminado. El usuario respondió P1 a P6 el 2026-12-08 («Sí, apruebo» a las opciones recomendadas). El plan de corrección quedó cerrado en `D/planes/sprint-11/plan-cerrado-barrido-reportes-2026-12-08.md` y se **ejecutó y fusionó en `develop` el 2026-12-08** (`DEC-104`; BE `c46eec7b`, FE `47f86ad`): BR-01 a BR-07, BR-09, BR-11 a BR-13 y BR-16 corregidos. BR-08 se cerró como «el legacy no tiene el dato» (BE-3 quitada) y BR-10 (P6, fase OP) queda pendiente de que el usuario confirme que Facturación lo usa. Este análisis no cambió código.
> **Origen:** hallazgo 10 de la demo a Facturación y Comercio Exterior (`D/planes/sprint-11/qa-manual/hllazgos-capacitacion.md`). El usuario pidió revisar que ningún reporte quede vacío por errores, que cada uno muestre al menos lo que mostraba el legacy y que el barrido cubra todos los reportes del legacy. Lo decidió como «análisis aparte primero» (P4 de `D/planes/sprint-11/plan-cerrado-ajustes-capacitacion-facturacion-2026-12-07.md`; el alcance está en su §8).
> **Base:** BE `develop` `a82dff3a`; FE `develop` `2e2944e`; docs `main` `ce3cb1d`.
> **Rutas:** `B/` = `Backend/wms-api/`, `F/` = `Frontend/wms/`, `D/` = `docs/`, `L/` = `bodegas-legacy/`.
> **Sin datos reales:** los ejemplos son datos de QA de `wmsdb` o conteos. De los datos migrados solo se citan conteos.

## 1. Resumen

- **Cobertura.** El legacy tiene **22 reportes en alcance**: importación, exportación, báscula, bodegas, facturación y el portal de las agencias (SIA). **19 tienen par en la v2** y **3 lo tienen solo en parte** (mercancía sin nacionalizar, y los dos reportes del módulo de báscula). Ninguno se quedó sin ningún equivalente. Los reportes de Colmotores quedan fuera porque Colmotores no se migra (§3.3).
- **La v2 tiene 15 páginas de reportes:** 14 en el menú más «Estadísticas», que está oculta. Tres no tienen par en el legacy: «Cobros por servicio», «Reporte de báscula» (diario) y «Estadísticas».
- **Defectos que dejan columnas vacías o en 0 por el modelo, como el neto de D25:**
  - **BR-01 (Alta):** en «Facturación por CPI», los tres pesos (ingreso, despachados y existencias) salen **siempre en 0**, en pantalla, PDF y Excel, con datos de la fase 2 y con migrados. El reporte lee un peso por línea de entrada que ningún flujo escribe.
  - **BR-06 (Media):** el kardex («Movimientos por depósito») no muestra pesos. El DTO trae `declaredWeightKg`, que tampoco se llena nunca.
- **Defectos de formato:**
  - **BR-02:** en el Excel de CPI, la fila de total dice «Pendiente de número».
  - **BR-04:** el PDF del «Diario de salidas» no trae totales ni el bloque de firmas, y parte los números de manifiesto, levante y aceptación en dos líneas.
- **Filtro que esconde datos (BR-03):** «Inventario nacionalizado» exige un rango de fechas de levante y, por defecto, toma el mes en curso. En los datos migrados hay **71 depósitos** con mercancía nacionalizada en bodega, y con el filtro por defecto aparece **1**. El legacy los listaba todos, sin fechas. La regla viene de una decisión de F05 (D33), así que se pregunta antes de cambiarla (§7, P1).
- **Brechas frente al legacy:**
  - el diario de salidas no filtra por modalidad;
  - el kardex no trae los pesos ni la tasa del levante;
  - el reporte de báscula no permite un rango con pesos brutos, taras y repesas;
  - el detalle de «Póliza» no trae el valor de la mercancía ni los totales de cantidades;
  - «Facturación anual» no tiene el desglose por día;
  - varios Excel salen sin la fila de totales que sí muestra la pantalla;
  - «Bodega(s)» sale vacía en todos los depósitos migrados.
- **Plan propuesto (§8):** BE-1 (pesos), BE-2 (diarios, póliza y abandono), FE-1, FE-2 (si se aprueba P2) e I. Cada fase va en su propia sesión, como en los planes cerrados de `sprint-11`.

## 2. Método, bases y límites

| Qué | Cómo |
| --- | --- |
| Inventario legacy | Menú `L/menus/menuizquierda.php`, las páginas de índice `L/modulos/mod_inventario/inicioreportes.php`, `inicioreportesexp.php` y `L/modulos/mod_bascula/inicioreportes.php`, `L/modulos/mod_facturacion/*`, `L/modulos/mod_bodegas/*` y `L/reportesweb/*`. De cada archivo se extrajeron los filtros, las columnas, los totales y el SQL |
| Inventario v2 | `F/app/components/layout/menu-model.ts:143-198`, `F/app/pages/reports/**`, `F/app/pages/billing/reports/**`, `F/app/pages/operations/weighbridge/reports.vue` y los controladores `B/Wms.Api/Controllers/v1/*Report*Controller.cs`, `ReportController.cs` y `WeighbridgeController.cs` (`reports/daily-billing`) |
| Corrida con datos de la fase 2 | API local (`wms-api`, 5281) sobre `wmsdb` (26 depósitos: 17 de importación, 2 de exportación y 7 de inspección; 56 facturas), como Admin. Se corrió cada endpoint de pantalla y de PDF; un script contó, por columna, las filas vacías o en 0. Los PDF se leyeron con `pdftotext` |
| Navegador | Frontend local (3000) sobre `wmsdb`: «Facturación por CPI» en pantalla y su Excel, leído en memoria (se interceptó la descarga). Los demás Excel se revisaron comparando las columnas de su definición (`exportRowsToExcel` y `useExcelExport`) con los campos que devuelve la API |
| Datos migrados | `wms_migracion` está en la migración `20261026183022` y **no sube a `develop`**: `20261124122502_ReplaceLoadingOrderWithGoodsExit` falla por la FK `fk_dispatch_guides_goods_exits_goods_exit_id` (§6). Se usó entonces una copia local de `wms_capacitacion` (`wms_barrido_cap`: carga del legacy v5 de `backupBodegas.sql`, 128 depósitos migrados), con `AddInvoiceGroups` aplicada con `dotnet ef`. No se pudo levantar un segundo API sobre esa copia, porque `.claude/launch.json` es de otra sesión. Los reportes se revisaron entonces con SQL sobre las columnas que lee cada handler |
| Al cerrar | Servidores apagados. Quedan la copia `wms_barrido_cap` (local, borrable) y `wms_migracion` sin tocar |

**Límite:** con datos migrados no se generaron pantallas, PDF ni Excel. Las conclusiones sobre migrados salen de los datos que lee cada reporte, y en todos los casos coinciden con lo que se vio en `wmsdb`.

## 3. Inventario y cobertura

### 3.1 Tabla legacy ↔ v2

«Par» quiere decir que la v2 tiene un reporte con el mismo propósito; las brechas de cada uno están en §5.

| # | Reporte legacy | Archivo `L/` | Reporte v2 (ruta · endpoint) | Cobertura | Defectos y brechas |
| --- | --- | --- | --- | --- | --- |
| 1 | Movimiento de depósito (kardex), importación | `modulos/mod_inventario/kardex.php` | Movimientos por depósito · `/reports/warehouse-movements` · `GET warehouse/movements-report` (+ `/pdf`) | Par | BR-06 |
| 2 | Informe diario de ingresos (importación) | `mod_inventario/reportediario.php` | Diario de ingresos · `/reports/daily-incoming-goods` · `GET reports/daily-incoming-goods` (+ `/pdf`) | Par | — |
| 3 | Informe diario de salidas (importación) | `mod_inventario/reportediariosalidas.php` | Diario de salidas · `/reports/daily-outgoing-goods` · `GET reports/daily-outgoing-goods` (+ `/pdf`) | Par | BR-04, BR-05 |
| 4 | Informe general y saldos (importación) | `mod_inventario/reportegeneral.php` | Inventario general · `/reports/general-inventory` · `GET reports/general-inventory` | Par | BR-07, BR-08 |
| 5 | Mercancía nacionalizada | `mod_inventario/reportenacionalizados.php` | Inventario nacionalizado · `/reports/nationalized-inventory` · `GET reports/nationalized-inventory` (+ `/pdf`) | Par | BR-03 |
| 6 | Mercancía sin nacionalizar | `mod_inventario/reportesinnacionalizar.php` | — (Inventario general trae «Entran» y «Nalzdos.», pero no el saldo por nacionalizar; Mercancía en abandono trae «Por nacionalizar» solo de los vencidos) | **Parcial** | BR-13 |
| 7 | Depósitos para prórroga | `mod_inventario/reporteprorrogas.php` | Mercancía en abandono · `/reports/abandonment-candidates` | Par | — |
| 8 | Salidas en abandono | `mod_inventario/reporteabandonos.php` | Salidas a destino de abandono · `/reports/abandonment-exits` | Par | BR-12 |
| 9 | Informe de póliza (por mes) | `mod_inventario/reportepoliza.php` | Póliza · `/reports/policies` · `GET reports/policies` | Par | — |
| 10 | Póliza, detalle del mes | `mod_inventario/reportepolizadetalle.php` | Póliza, detalle · `GET reports/policies/detail` | Par | BR-11 |
| 11 | Ingreso de productos por importador | `mod_inventario/reporteingresoproductocliente.php` | Ingresos por producto · `/reports/incoming-by-product` | Par | — |
| 12 | Movimiento de depósito (exportación) | `mod_inventario/kardexexp.php` | Movimientos por depósito (detecta la modalidad) | Par | BR-06 |
| 13 | Diario de ingresos (exportación) | `mod_inventario/reportediarioexp.php` | Diario de ingresos, modalidad EXP | Par | — |
| 14 | Diario de salidas (exportación) | `mod_inventario/reportediariosalidasexp.php` | Diario de salidas, sin filtro de modalidad: mezcla IMP, EXP e INSP | Par | BR-05 |
| 15 | Informe general y saldos (exportación) | `mod_inventario/reportegeneralexp.php` | Inventario general, modalidad EXP | Par | BR-07 |
| 16 | Báscula: reporte por CPI, factura o remesa | `modulos/mod_bascula/reportecpi.php` | — (los pesajes de un documento están en la ficha del depósito, en el detalle de Ingresos por agencia y en el Diario de ingresos, pero no hay un reporte por documento) | **Parcial** | BR-09 |
| 17 | Báscula: reporte general de ingresos | `mod_bascula/reporteingresos.php` | Reporte de báscula (un solo día) · `/operations/weighbridge/reports`; Cobros por servicio › Báscula (hasta 31 días); Báscula › Entradas (historial con filtros y Excel, fuera del menú Reportes) | **Parcial** | BR-09 |
| 18 | Bodegas: reporte general (por bodega) | `modulos/mod_bodegas/reportegeneral.php` | Inventario general con el filtro «Ubicación» | Par | BR-08 |
| 19 | Informe por CPI | `modulos/mod_facturacion/informecpi.php` | Facturación por CPI · `/billing/reports/deposit-billing` · `GET reports/deposit-billing` (+ `/pdf`) | Par | **BR-01**, BR-02 |
| 20 | Informe de facturación (año → mes → día) | `mod_facturacion/informefacturacion.php` | Facturación anual · `/billing/reports/annual` · `GET reports/billing-annual` (+ `/pdf`) | Par | BR-10 |
| 21 | Portal SIA: ingresos activos | `reportesweb/reportesias.php` | Ingresos por agencia · `/reports/customs-agency-entries` | Par (consulta interna; la v2 no tiene portal para las agencias) | — |
| 22 | Portal SIA: detalle del ingreso | `reportesweb/reportesiasdetalle.php` | Detalle de Ingresos por agencia · `GET reports/customs-agency-entries/{id}` | Par | — |

**Cobertura: 19 con par y 3 parciales de 22.** Ningún reporte del legacy queda sin ningún equivalente.

### 3.2 Reportes v2 sin par en el legacy

| Reporte v2 | Nota |
| --- | --- |
| Cobros por servicio (`/billing/reports/service-charges`, F08 y C-ACF-04) | Nuevo. Báscula, Montacargas y Guía de salida, en rangos de hasta 31 días. Almacenamiento queda fuera a propósito (`ServiceChargesTable.IsChargeService`) |
| Reporte de báscula (`GET weighbridge/reports/daily-billing`) | Facturación diaria de báscula. Es lo más cercano al reporte 17, pero cubre un solo día |
| Estadísticas (`/reports/statistics`) | Oculta desde el 2026-10-06 (`menu-model.ts:39`). Responde con datos |

### 3.3 Fuera de alcance

- **Colmotores** (no se migra, `D/planes/sprints-anteriores/paridad-legacy/plan-backend-paridad-legacy.md` §A.3):
  - en `mod_inventario/`: `reportegeneralvehiculos.php`, `reportepatioexterno.php`, `reportegeneralcolmotores.php`, `reportedetalladocolmotores.php` y `reportevines.php`;
  - `modulos/mod_colmotores/comparacionarchivo.php`;
  - el portal `L/reportesweb/` para `tipo_acceso ≤ 2` (`entrada.php:3-4`): almacenamiento, vines, voltajes, entregas, inventario, novedades, ocupación del patio, etc.
- **Copias viejas:** `reportenacionalizados_ante.php`, `reportesinnacionalizar_ante.php` y `mod_inventario/Copias/`.
- **No son reportes:**
  - `mod_bodegas/reportebodegas.php` (es «Liberar bodega», una acción);
  - `mod_bodegas/reporteocupacionbodegas.php` (el archivo está vacío);
  - `reportes/reporteexcel.php` (el mecanismo de exportación);
  - las consultas operativas («Cobros pendientes», «Depósitos por facturar» y «Facturas emitidas»), que ya tienen su pantalla en la v2.

## 4. Corrida

Columnas: **P** = pantalla (o API), **PDF**, **X** = Excel. «✓» = salió con datos y sin columnas vacías por errores; «—» = el reporte no tiene ese formato. Los vacíos que son de los datos (por ejemplo, un camión que entró sin báscula no tiene neto) no cuentan como defecto.

| Reporte v2 | P | PDF | X | `wmsdb` (fase 2) | Migrados (`wms_barrido_cap`, por SQL) |
| --- | --- | --- | --- | --- | --- |
| Inventario general | ✓ | — | sin totales | 27 filas. Importador, agencia y «Bodega(s)» vacíos en 20, 22 y 22: son depósitos en borrador, que aún no tienen terceros ni ubicación (BR-07) | 136 de 137 productos sin ubicación → «Bodega(s)» vacía en todos (BR-08) |
| Diario de ingresos | ✓ | ✓ (subtotales, totales y firmas) | ✓ | 8 camiones; 3 sin tiquete ni neto: recepciones sin báscula (dato) | Los migrados no tienen camiones (solo saldos, P13): no aparecen, como se espera |
| Diario de salidas | ✓ | **BR-04** | ✓ (con totales) | 12 filas. Las 4 de EXP e INSP salen sin manifiesto, levante ni aceptación (es correcto), pero se mezclan con las de importación (BR-05) | Sin salidas migradas (P13) |
| Ingresos por producto | ✓ | — | ✓ | 5 filas con el importador; 2 sin embalaje (dato de QA) | — |
| Ingresos por agencia (y detalle) | ✓ | — | ✓ | 2 ingresos; detalle con 3 pesajes y 5 salidas | Los migrados no traen pesajes ni salidas en el detalle (P13) |
| Movimientos por depósito | ✓ | ✓ | ✓ | Cantidades y levantes bien; ningún peso de ingreso, despacho ni existencias (BR-06). 2 de 4 salidas sin tiquete (salieron sin pesaje) | Un movimiento `MigrationOpening` por producto; levantes migrados con valor y peso (109 de 109); la tabla de salidas sale vacía aunque el total despachado tiene valor (P13) |
| Inventario nacionalizado | ✓ | ✓ (firmas) | ✓ | 3 depósitos en el rango; 1 de 4 levantes sin valor en aduanas (dato) | **71 depósitos** con mercancía nacionalizada en bodega; **1** con el rango por defecto (BR-03) |
| Póliza (mes y detalle) | ✓ | — | ✓ | Valor UAP en 0 todo el año: no hay terceros UAP en `wmsdb` (dato). Detalle sin totales de cantidades (BR-11) | 44 terceros UAP migrados (el legacy tiene 44 en el CSV): la división UAP / no UAP funciona |
| Mercancía en abandono | ✓ | — | ✓ | 0 filas: los depósitos tienen menos de un mes (es correcto) | 128 depósitos con saldo y más de 30 días: este reporte los mostrará |
| Salidas a destino de abandono | ✓ | — | sin totales | 0 filas (dato) | — |
| Cobros por servicio | ✓ | ✓ (encabezado «Consecutivo» partido en dos líneas, BR-16) | ✓ | Báscula: 32 filas; 5 sin neto (sin pesaje). Montacargas: 4; Guía: 10 | Los cobros migrados son borradores sin N.º SIIGO y no entran (es correcto) |
| Facturación por CPI | **0 kg** | **0 kg** | **0 kg; total mal rotulado** | Los pesos salen en 0 en todos los depósitos (BR-01). En el Excel, la fila del total dice «Pendiente de número» (BR-02) | 0 de 5 líneas de entrada con peso; 128 depósitos con `legacy_merchandise_weight_kg` que el reporte no usa (BR-01) |
| Facturación anual | ✓ | ✓ | ✓ | 18 facturas en 2 meses; 2 en $0 (son de valor cero, es correcto) | Sin facturas con N.º en los migrados (es correcto) |
| Reporte de báscula (diario) | ✓ | ✓ | — | 1 ciclo el 07/12, con «2.º peso» «—» (un solo pesaje, es correcto) | — |
| Estadísticas (oculta) | ✓ | — | — | Responde | — |

**Datos históricos (P13):** la migración trae los maestros y **los saldos vivos**, no la historia (`plan-backend-paridad-legacy.md` §C.6). Por eso:

- los diarios, las salidas del kardex, las facturas de CPI y la Facturación anual de antes del corte salen vacíos para los migrados, a propósito;
- para esos períodos, la consulta sigue siendo el legacy.

No es un defecto, pero conviene que el usuario lo sepa: puede leerse como «información vacía».

## 5. Defectos y brechas por reporte

Severidad: **Alta** = el reporte muestra un dato falso o vacío por error; **Media** = falta algo que el legacy mostraba y que se usa; **Baja** = forma o comodidad.

### BR-01 (Alta) — Facturación por CPI: los pesos salen siempre en 0

- **Qué se ve:** «Ingreso peso», «Despachados peso» y «Existencias peso» en 0 kg, en pantalla, PDF y Excel. Se vio en el navegador con el depósito de QA `2026BA00013`, que tiene 1.920 unidades recibidas en 3 camiones pesados.
- **Causa:**
  - `B/Wms.Application/Reports/Queries/GetDepositBilling/GetDepositBillingHandler.cs:63-66` suma `WarehouseStorageEntryProduct.NetWeight`;
  - ningún flujo llena ese campo: todos los que llaman a `WarehouseStorageEntry.AddEntryProduct` le pasan `netWeight: null`:
    - `B/Wms.Application/Warehouse/Commands/Reception/CreateReceptionWithoutWeighbridgeCommandHandler.cs:195`;
    - `B/Wms.Application/Weighbridge/Commands/Storage/Initiate/InitiateStorageWeighingHandler.cs:394`;
    - `B/Wms.Application/ForeignTrade/Common/Services/DepositProductEditing.cs:281`;
    - `B/Wms.Application/Weighbridge/Common/Services/EntryCorrectionService.cs:810`;
  - el despachado y las existencias se prorratean a partir de ese 0 (`:207-215`);
  - en los datos: `wmsdb` tiene 0 de 33 líneas con peso y los migrados, 0 de 5.
- **Es el mismo tipo de defecto que D25:** el peso cambió de lugar en el modelo (la mercancía de cada entrada y, en los migrados, `LegacyMerchandiseWeightKg`, `DEC-094`) y el reporte se quedó leyendo el lugar viejo.
- **El legacy:** `informecpi.php` muestra «CANT. | PESO» en ingreso, despachados y existencias.
- **Corrección:** usar la regla que ya tiene el resumen del depósito: `B/Wms.Application/Billing/Queries/GetDepositSummary/GetDepositSummaryHandler.cs:80-88`.
  - El peso del depósito sale de `StorageMerchandiseWeight.Of(entradas vigentes, LegacyMerchandiseWeightKg)`.
  - El peso de cada producto es «el neto de sus líneas vigentes o, con un solo producto, el peso del depósito» (D3).
  - Conviene sacarla a un servicio compartido, para que CPI, el resumen del depósito y el kardex (BR-06) usen la misma regla, como se hizo con `EffectiveNetWeights` en D25.

### BR-02 (Media) — Facturación por CPI, Excel: total mal rotulado y sin totales de mercancía

- **Qué se ve:**
  - en la hoja «Facturas», la fila del total dice «Pendiente de número» en vez de «Total»;
  - la hoja «Productos» no trae la fila TOTAL que sí tienen la pantalla y el PDF;
  - el encabezado de la hoja trae solo la carta porte y el importador, y no el manifiesto, el ingreso, la tasa, el valor de la mercancía ni la agencia.
- **Causa:** `F/app/features/billing/utils/billing-report-export.ts:170` arma el N.º con `i.invoiceNumber ?? "Pendiente de número"`, y la fila de totales (`:182`, `{ total }`) pasa por esa misma función. A la hoja de productos (`:141-155`) no se le pasa `totals`.
- **Corrección:** poner el rótulo «Total» en la fila de totales (como hace el Excel del diario de salidas, `F/app/pages/reports/daily-outgoing-goods.vue:183-187`), agregar los totales de productos y completar el `filtersSummary`.

### BR-03 (Media; decisión del usuario) — Inventario nacionalizado: el rango por defecto esconde casi todo

- **Qué se ve:** con el rango por defecto (el mes en curso) solo salen los depósitos con un levante de este mes. En los migrados, 71 depósitos tienen mercancía nacionalizada con existencias y sale 1.
- **Causa:** es lo que decidió F05 D33 (`D/planes/sprint-11/f05-comercio-exterior/plan-cerrado-f2-f05-comercio-exterior-2026-11-25.md:88`, C-F05-34: rango obligatorio, por defecto el mes en curso).
  - `B/Wms.Application/Reports/NationalizedInventory/NationalizedInventoryRange.cs:13` lo exige.
  - `F/app/pages/reports/nationalized-inventory.vue:29-30` pone el mes.
- **El legacy:** `reportenacionalizados.php` no tiene filtro de fechas: lista toda la mercancía nacionalizada que sigue en bodega.
- **Propuesta:** el rango pasa a ser opcional. Sin rango, el reporte lista todo lo nacionalizado con existencias, como el legacy; con rango, se mantiene lo de hoy. Cambia D33, así que va como pregunta (P1).

### BR-04 (Media) — Diario de salidas, PDF: sin totales, sin firmas y con números partidos

- **Qué se ve:**
  - no trae la fila de totales (el legacy tenía «Totales: cantidad», y el Excel de la v2 también la tiene);
  - no trae el bloque «Jefe de Bodega · Recibí conforme DIAN · Firma Funcionario», que sí tienen el legacy (`reportediariosalidas.php`) y el diario de ingresos de la v2;
  - el manifiesto, el levante y la aceptación se parten en dos líneas.
- **Causa:** `B/Wms.Application/Warehouse/Common/Services/DailyOutgoingGoodsPdfService.cs:92-107`: 14 columnas en carta horizontal, con anchos relativos de 1,0 a 1,1 para números de 15 dígitos, y sin pie de totales ni firmas. El del ingreso sí las tiene (`DailyIncomingGoodsPdfService.cs:126-128`).
- **Corrección:** agregar la fila de totales (filas y cantidad), las tres firmas como en el diario de ingresos y anchos fijos para los números del documento.

### BR-05 (Media) — Diario de salidas: no se puede filtrar por modalidad

- **Qué se ve:** el reporte mezcla importación, exportación e inspección. Las filas de EXP e INSP salen, como es correcto, sin manifiesto, levante ni aceptación, lo que en un reporte de importación parece información vacía.
- **Causa:** `B/Wms.Application/Warehouse/Queries/GetDailyOutgoingGoodsReport/GetDailyOutgoingGoodsReportQuery.cs:11` no tiene `OperationModalityCode`. El diario de ingresos sí lo tiene.
- **El legacy:** tiene dos reportes, `reportediariosalidas.php` (importación) y `reportediariosalidasexp.php` (exportación, sin las columnas de levante).
- **Corrección:** agregar el parámetro opcional `operationModalityCode` (contrato aditivo), con IMP por defecto en el FE como el diario de ingresos, y ocultar «Levante» y «Aceptación» fuera de IMP.

### BR-06 (Media) — Movimientos por depósito (kardex): sin pesos ni tasa del levante

- **Qué falta frente a `kardex.php`:**
  - el peso del ingreso, del saldo por nacionalizar, de lo despachado (de la repesa de la salida) y de las existencias;
  - la tasa de cambio de cada levante («TsaLvte»);
  - el total del valor en aduanas de los levantes («Total CIF»).
- **Causa:**
  - `B/Wms.Application/Warehouse/Queries/GetWarehouseStorageMovements/GetWarehouseStorageMovementsHandler.cs:259` toma `DeclaredWeightKg = sp.NetDeclaredWeight`, que nunca se llena (0 de 28 productos en `wmsdb` y 0 de 137 en los migrados). Tampoco se muestra.
  - `KardexDispatchDto` (`B/Wms.Application/Warehouse/Common/DTOs/WarehouseStorageMovementsReportDto.cs:65-73`) no tiene peso, aunque la salida sí lo guarda (`goods_exits.dispatched_weight`, `goods_exit_lines.allocated_weight`).
  - `KardexReleaseDto` (`:54-61`) trae `FobUsd`, pero no la tasa (`import_releases.exchange_rate`).
- **Corrección:**
  - el peso de ingreso por producto, con la regla compartida de BR-01;
  - el peso de cada salida y su total;
  - la tasa del levante;
  - el total del valor en aduanas;
  - y retirar `DeclaredWeightKg`, o llenarlo con la regla.
  - Contrato aditivo.

### BR-07 (Baja) — Inventario general: borradores sin datos y Excel sin totales

- **Qué se ve:**
  - En `wmsdb`, 19 de los 24 depósitos con saldo están en borrador, y 15 de esos no tienen terceros: Importador, Agencia y Bodega(s) salen en blanco, sin indicar que son borradores.
  - El Excel no trae la fila de totales (la pantalla sí, `general-inventory.vue:344-350`) ni el resumen de los filtros.
- **Causa:**
  - el handler incluye todo lo que no está anulado (`B/Wms.Application/Reports/Queries/GetGeneralInventory/GetGeneralInventoryHandler.cs:23`);
  - el importador sale solo del rol IMPORTER (`:111-114`);
  - el export no pasa `totals` ni `filtersSummary` (`F/app/pages/reports/general-inventory.vue:116-143`).
- **Corrección:** marcar el estado («Borrador») en la fila, mostrar el cliente si no hay importador (P5) y completar el Excel.

### BR-08 (Media; migración) — «Bodega(s)» vacía en todos los depósitos migrados

- **Qué se ve:** en los migrados, 136 de 137 productos no tienen ubicación ni asignaciones, así que «Bodega(s)» queda vacía y el filtro por ubicación no devuelve migrados. El legacy los muestra y filtra por bodega (`reportegeneral.php:619-634`, desde `productodetalleseccion`).
- **Causa:** el export `db_legacy/trabajo/consultas/v2/11_depositos.sql` (y su CSV de 23 columnas) no trae la bodega, y el importador de depósitos no asigna ubicación. Las 9 ubicaciones del legacy sí se cargan (`04_ubicaciones.csv`).
- **Corrección:** agregar al export la bodega principal de cada producto y que el importador la asigne a `WarehouseStorageProduct.WarehouseLocationId`. Toca la carga del despliegue final (`D/planes/sprint-11/despliegue-final/plan-cerrado-despliegue-final-fase-2-2026-12-03.md`), por eso va como pregunta (P4).

### BR-09 (Media; decisión del usuario) — Báscula: no hay un reporte por rango con los pesos del legacy

- **El legacy:**
  - `reporteingresos.php` filtra por rango, cliente, transportadora, modalidad, placa y país, más «en ceros», «no impresos» y «por cobrar»;
  - muestra tiquete, factura SIIGO, fecha, modalidad, vehículo, conductor, peso bruto, neto, tara, repesa, número de impresiones, pago, cambio y subtotal, con los totales de cada columna;
  - `reportecpi.php` lista los pesajes de un documento (fecha, tiquete, placa, cantidad y peso del manifiesto, con totales).
- **La v2:** reparte esto entre tres sitios, y en ninguno hay pesos brutos, taras y repesas con totales en un rango:
  - el «Reporte de báscula», que cubre un solo día (`GetDailyBillingReportQuery(DateOnly Date)`);
  - «Cobros por servicio › Báscula», hasta 31 días, con neto y valores, pero sin bruto, tara ni repesa;
  - «Báscula › Entradas», con filtros, pesos y Excel, pero sin totales y fuera del menú Reportes.
- **Propuesta:** que el «Reporte de báscula» acepte un rango (con un tope) y los filtros de modalidad, cliente y placa, que muestre el bruto, la tara, el neto y la repesa con totales, y que tenga Excel. Si basta con el historial y Cobros por servicio, se cierra sin cambios (P2).

### BR-10 (Baja) — Facturación anual: sin desglose por día

`informefacturacion.php` pasa del mes al día (número de facturas y total del día). La v2 pasa del mes a la lista de facturas. Se puede agregar un resumen por día en el bloque del mes (P6).

### BR-11 (Baja) — Póliza, detalle: sin valor de la mercancía ni totales de cantidades

- **El legacy** (`reportepolizadetalle.php`) trae «Val. M/cia. (FOB)» del ingreso y los totales de entran, valor de la mercancía, nacionalizados, número de levantes, CIF, salen y saldo.
- **La v2** trae solo el total de `fobUsd` (`B/Wms.Application/Reports/Common/DTOs/PolicyReportDtos.cs:34`) y no trae el valor de la mercancía (`warehouse_storages.cargo_value`).
- **Corrección:** contrato aditivo. Los nombres de FOB y CIF siguen `DEC-029`.

### BR-12 (Baja) — Salidas a destino de abandono: sin totales

El legacy (`reporteabandonos.php`) cierra con «Totales: cantidad». La v2 no tiene totales ni en pantalla ni en Excel (`F/app/pages/reports/abandonment-exits.vue`).

### BR-13 (Baja; decisión del usuario) — Mercancía sin nacionalizar

`reportesinnacionalizar.php` lista, por depósito, el ingreso, las existencias y lo que falta por nacionalizar. En la v2 hay que restar a mano en Inventario general. Hay dos opciones: una columna «Por nacionalizar» en Inventario general (solo en IMP) o un reporte propio (P3).

### BR-16 (Baja) — Cobros por servicio, PDF: encabezado partido

En el PDF de Báscula, el rótulo «Consecutivo» se parte en dos líneas («Consecuti / vo»). Se corrige con un ancho mínimo o un rótulo corto («Consec.»).

## 6. Observaciones fuera de los reportes

- **`wms_migracion` no sube a `develop`:** `20261124122502_ReplaceLoadingOrderWithGoodsExit` falla con la FK `fk_dispatch_guides_goods_exits_goods_exit_id` sobre guías migradas en octubre.
  - Al despliegue final no le afecta, porque staging se recrea vacío (D5 del plan del despliegue final).
  - Sí le afecta a cualquiera que quiera reutilizar esa base local: hay que recrearla con la carga v5, como `wms_capacitacion`.
- **Copia local:** `wms_barrido_cap` queda en el contenedor y se puede borrar. `wms_migracion` no se tocó.
- **Los vacíos de los datos de QA no son defectos.** En `wmsdb` no hay terceros UAP, hay productos sin embalaje y hay recepciones sin báscula. En los migrados sí hay 44 UAP.

## 7. Preguntas para el usuario (respondidas)

> **Respondidas el 2026-12-08:** a «¿Apruebas las opciones recomendadas de P1 a P6 para cerrar el plan de corrección?», el usuario respondió «Sí, apruebo». Rige la opción recomendada de cada una (P6 queda como fase opcional). Ver `D/planes/sprint-11/plan-cerrado-barrido-reportes-2026-12-08.md`.

| # | Pregunta | Opción recomendada (aprobada) |
| --- | --- | --- |
| P1 | Inventario nacionalizado (BR-03): ¿el rango de levantes pasa a ser opcional y, sin rango, el reporte lista todo lo nacionalizado con existencias, como el legacy? Cambia F05 D33 | Sí: sin fechas por defecto, y con rango cuando se quiera acotar |
| P2 | Báscula (BR-09): ¿amplío el «Reporte de báscula» a un rango con filtros, pesos (bruto, tara, neto y repesa) y totales, con Excel, o basta con Báscula › Entradas y Cobros por servicio? | Ampliarlo (fase FE-2), con un tope de 31 días como Cobros por servicio |
| P3 | Sin nacionalizar (BR-13): ¿una columna «Por nacionalizar» en Inventario general (IMP) o un reporte propio? | La columna en Inventario general |
| P4 | Bodega de los migrados (BR-08): ¿agrego la bodega al export y a la carga del despliegue final? | Sí, antes de F3 del despliegue final |
| P5 | Borradores en Inventario general (BR-07): ¿se marcan como «Borrador» y, sin importador, se muestra el cliente? | Sí |
| P6 | Facturación anual (BR-10): ¿agrego el resumen por día dentro de cada mes? | Opcional; solo si Facturación lo usa |

## 8. Propuesta de plan de corrección (superada por el plan cerrado)

> **Superada:** el plan aprobado es `D/planes/sprint-11/plan-cerrado-barrido-reportes-2026-12-08.md`, que reordena las decisiones y las fases. Esta sección queda como registro de la propuesta.

> Sigue el formato de los planes cerrados de `D/planes/sprint-11/`. Al aprobarlo se convierte en `D/planes/sprint-11/plan-cerrado-barrido-reportes-AAAA-MM-DD.md`, con las respuestas de §7. Hay una rama por repo (`ac/barrido-reportes` desde `develop`), cada fase en su propia sesión, y la fusión `--no-ff` a `develop` con la aprobación del usuario (`DEC-081`). Sin migraciones de esquema.

### 8.1 Decisiones que fijaría el plan

| D | Qué | De |
| --- | --- | --- |
| D1 | Una sola regla de peso por producto del depósito: la de `GetDepositSummaryHandler`. Pasa a un servicio compartido (`DepositProductWeights`) y la usan CPI, el resumen y el kardex | BR-01, BR-06 |
| D2 | CPI: los pesos de ingreso, despachados y existencias salen de D1; el despachado se sigue prorrateando por cantidad (`:207-215`) | BR-01 |
| D3 | Kardex: el peso de ingreso por producto, el de cada salida (`dispatched_weight` / `allocated_weight`) y sus totales, la tasa de cada levante y el total del valor en aduanas; `DeclaredWeightKg` se retira | BR-06 |
| D4 | Diario de salidas: `operationModalityCode` opcional (IMP por defecto en el FE); sin «Levante» ni «Aceptación» fuera de IMP | BR-05 |
| D5 | PDF del diario de salidas: la fila de totales, las tres firmas y anchos fijos para los números del documento | BR-04 |
| D6 | Excel: rótulo «Total» en la fila de totales de CPI, totales en la hoja de productos de CPI, en Inventario general y en Salidas a destino de abandono, y el resumen de filtros en Inventario general | BR-02, BR-07, BR-12 |
| D7 | Póliza, detalle: el valor de la mercancía y los totales de cantidades y levantes | BR-11 |
| D8 a D12 | Según P1 a P5 | BR-03, BR-09, BR-13, BR-08, BR-07 |

### 8.2 Fases

| Fase | Qué | Criterio de salida |
| --- | --- | --- |
| BE-1 | D1, D2, D3 (y P1 si se aprueba) | `dotnet build` sin errores; pruebas de Reports, Billing y Warehouse en verde, con casos de un producto, de varios productos y de un migrado (`LegacyMerchandiseWeightKg`); modelo sin cambios |
| BE-2 | D4, D5, D7 (y P3 y P5 en la API si se aprueban) | Ídem. El PDF del diario de salidas, verificado con `pdftotext`: totales, firmas y números sin partir |
| BE-3 (si se aprueba P4) | La bodega en el export `11_depositos` y en el importador de depósitos | Simulación y carga en una base aparte (como `wms_ensayo_df`), con «Bodega(s)» llena en Inventario general |
| FE-1 (depende de BE-1 y BE-2) | D6, las columnas nuevas del kardex y de Póliza, el selector de modalidad del diario de salidas, P1, P3 y P5 en pantalla | Specs de reportes y de Facturación en verde; `yarn typecheck` 0; `eslint` de lo tocado 0 |
| FE-2 (si se aprueba P2) | Reporte de báscula por rango, con filtros, pesos, totales y Excel (con su parte de API) | Ídem, más `dotnet build` y las pruebas de Weighbridge |
| I | QA local en navegador sobre `wmsdb` y sobre una base con migrados, suite completa, docs y fusión | Casos de §8.3 en PASA; `dotnet test` completo; `yarn build`, `yarn test`, `yarn typecheck` y `yarn lint` (igual o menos errores que `develop`); fusión con la aprobación del usuario |

### 8.3 Casos de QA (borrador)

| Caso | Qué se verifica |
| --- | --- |
| QA-BR-01 | CPI de un depósito con 3 camiones pesados: los pesos de ingreso, despachados y existencias son distintos de 0 en pantalla, PDF y Excel, y cuadran con el resumen del depósito en Facturación |
| QA-BR-02 | CPI de un migrado: el peso de ingreso es el del legacy |
| QA-BR-03 | Excel de CPI: la hoja Facturas cierra con «Total»; la hoja Productos trae su fila de totales |
| QA-BR-04 | Kardex de un depósito con salidas pesadas: el peso por salida y los totales; la tasa de cada levante |
| QA-BR-05 | Diario de salidas IMP y EXP por separado; en EXP no salen las columnas de levante |
| QA-BR-06 | PDF del diario de salidas: los totales, las firmas y el manifiesto, el levante y la aceptación en una sola línea |
| QA-BR-07 | Inventario nacionalizado sin fechas (si P1): lista los migrados nacionalizados con existencias |
| QA-BR-08 | Inventario general: los borradores marcados; Excel con totales y filtros |
| QA-BR-09 | Póliza, detalle: el valor de la mercancía y los totales |
| QA-BR-10 | Salidas a destino de abandono: los totales en pantalla y en Excel |
| QA-BR-11 (si P2) | Reporte de báscula de una semana: los pesos y totales cuadran con el historial |

### 8.4 Riesgos

- **D1 cambia el peso que se ve en CPI**, que hoy dice 0. No cambia ningún cobro: la facturación ya usa `StorageMerchandiseWeight`.
- **El contrato del kardex crece** (aditivo). Si se retira `DeclaredWeightKg`, se revisa que el FE no lo use (hoy no lo usa).
- **P4 toca la carga del despliegue final:** se ensaya en una base aparte antes de F3.
