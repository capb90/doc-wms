# Plan cerrado — Facturas como tabla con fila expandible (integración de la maqueta)

> **Fecha:** 7 de diciembre de 2026. **Estado:** Aprobado el 2026-12-07 («Apruebo, arranca BE-1»). BE-1 cerrada (BE `d3498c93`). FE-1 cerrada (FE `03e37f4`). FE-2 cerrada (FE `584ab5b`). QA de I hecha el 2026-12-07: QA-FTMD-01 a 10 en PASA, con un ajuste (FE `5785935`); QA del usuario hecha y fusionado en `develop` el 2026-12-07 (BE `2706c969`, FE `99fa34e`) (§8, `DEC-100`).
> **Origen:** hallazgo «Facturación › En `/billing/invoices`» de `D/planes/sprint-11/qa-manual/hallazgos-INT.md`: Facturas pasa a una tabla con fila expandible (maestro-detalle), dividida por pestañas, con las columnas y el detalle de cada servicio, «Pagar» a la vista, el resto en ⋮ y los filtros en la columna; la vista actual no se borra.
> **Maqueta aprobada** el 2026-12-07 («Apruebo la maqueta, arma el plan cerrado de la integración»): FE rama `ac/facturas-tabla-maestro-detalle`, commits `2762cdc` (maqueta) y `367bf96` (revisión del usuario), ruta `/billing/invoices-v2` con datos de ejemplo. Revisión pedida y aplicada: «Entrada de báscula» repartida a lo ancho; saldo en ámbar si debe y en verde si está pagada; en Guía de salida, los depósitos con su información relevante y filtros; en Almacenamiento, sin columna «Tipo de mercancía», con el depósito y sus entradas al expandir y sus filtros; el buscador solo con lo que no tiene filtro de columna y del alto de los chips.
>
> **Respuesta del usuario (2026-12-07):**
> - P1 (ruta y menú): **la tabla queda en el menú.** `/billing/invoices` abre la tabla, también desde los enlaces de vuelta; la vista con panel pasa a `/billing/invoices/panel`, sin entrada en el menú, con un botón «Vista con panel» en la barra de la tabla.
>
> **Base:** BE `develop` `a50a8a61`; FE `develop` `9d1a0a0` (la rama de la maqueta parte de `fee11c3` y se actualiza con `develop` al empezar FE-1); docs `main` `15c2775`.
> **Migración:** ninguna.
> **Rutas:** `B/` = `Backend/wms-api/`, `F/` = `Frontend/wms/`, `D/` = `docs/`.
> **Reglas de interfaz:** PI-01 a PI-08, PI-13, PI-14, PI-32 (`D/contexto/patrones-de-interfaz.md`). Excepción que el usuario pidió en el hallazgo y que este plan mantiene: «Buscar en el detalle» fuera de las columnas (PI-03), para lo que no tiene columna (D11).
> **Cambia:** D13 y D37 de la ronda 2 de F08 (`D/planes/sprint-11/f08-operacion-facturas/plan-cerrado-f2-f08-ajustes-ronda-2-2026-12-01.md`): la lista con panel deja de ser la vista de entrada de Facturas, pero sigue igual en su nueva ruta.

## 1. Estado actual (con su fuente)

**Frontend**
- Facturas es una lista con panel (`AppListDetail`) en `F/app/pages/billing/invoices/index.vue` (244 líneas): pestañas con contador por cobrar, franja `InvoiceListFilters` (buscar, Estado, Fecha, Modalidad, Cliente, Destinatario, Vencimiento, Orden), páginas de 25 que se cargan al desplazar (D40) y ruta `?tab=`, `?status=`, `?id=` (D37, línea 17).
- El menú «Facturas» va a `/billing/invoices` (`F/app/components/layout/menu-model.ts:137`). Vuelven a la lista: `F/app/features/billing/components/invoice-page/InvoicePageHeader.vue:29` y las migas y el enlace de `F/app/pages/billing/invoices/[id].vue:43, 73-74, 96`.
- Las acciones corren en `InvoiceActionHost`. Su tipo `ActionInvoice` (`F/app/features/billing/components/InvoiceActionHost.vue:31-38`) lo cumple una fila de la lista. Las reglas del menú (`F/app/features/billing/utils/invoice-action-rules.ts`) piden `approvedAt` (de contado por facturar, `isPaidCashSaleToIssue`) y los pagos (`hasPayments`, para «Anular»): la fila no trae ninguno de los dos.
- El resumen del depósito de Pendientes ya se lee con `usePendingDepositSummary` (`F/app/features/billing/composables/pending-deposit.queries.ts:29`; contrato `F/app/features/billing/contracts/pending-deposit.ts:62-106`): encabezado, mercancía con saldo, entradas, salidas y terceros con el cliente primero.
- La maqueta aprobada (rama `ac/facturas-tabla-maestro-detalle`): `F/app/pages/billing/invoices-v2/index.vue`, `F/app/features/billing/components/invoice-table/` (`InvoiceTableExpansion`, `InvoiceTableOutsideFilters`, `InvoiceTableRowActions`), `F/app/features/billing/utils/invoice-table.ts` (columnas, filtros de fuera y campos del buscador) e `invoice-table.mock.ts` (datos de ejemplo). `AppDataTable` suma el slot aditivo `subToolbar`.

**Backend**
- Las cuatro listas (C-F08-01 a C-F08-04): `GET /billing/invoices/{weighbridge|exit-guides|forklift|storage}` (`B/Wms.Api/Controllers/v1/BillingController.cs:97-145`), con `ApplyTabFilters` (sin Borrador, `status`, `due`, `invoiceNumber`, `recipient`; `B/Wms.Application/Billing/Common/Services/InvoiceTabs.cs:64-80`) y los filtros propios de cada pestaña. Ninguna filtra ni ordena por la fecha de la factura.
- Almacenamiento ya calcula, por depósito, modalidad, tipo de mercancía, moneda, valor y TRM (`B/Wms.Application/Billing/Common/Services/InvoiceOperations.cs:204-276`), pero la fila solo devuelve número, documento, período y fecha límite (`B/Wms.Application/Billing/Queries/GetStorageInvoices/GetStorageInvoicesQuery.cs:154-162`; `StorageDepositPeriodDto`, `B/Wms.Application/Billing/Common/DTOs/InvoiceTabDtos.cs:16-23`).
- Las referencias de depósito de la fila no llevan el id del depósito: `InvoiceDepositRefDto(Number, DocumentNumber)` (`InvoiceTabDtos.cs:10`); tampoco `StorageOperationDepositDto` (`InvoiceTabDtos.cs:135`).
- En Guía de salida, `deposit` busca solo el número del depósito y `document`, el CPI (`B/Wms.Application/Billing/Queries/GetExitGuideInvoices/GetExitGuideInvoicesQuery.cs:28-30`); en Almacenamiento, `deposit` busca número o carta porte.
- El resumen del depósito (C-F08-31, `GET /billing/pending-deposits/{id}/summary`, `BillingController.cs:822`, política `BillingAccess`) trae manifiesto DIAN, fecha de ingreso, modalidad y valor (`B/Wms.Application/Billing/Queries/GetDepositSummary/DepositSummary.cs:23-39`) y las entradas con tiquete, placa, fecha y peso neto (`GetDepositSummaryHandler.cs:105-116`), sin el tipo de mercancía ni la mercancía de cada entrada (las líneas ya se cargan, `GetDepositSummaryHandler.cs:36-37`).
- Facturación lee el catálogo de tipos de mercancía (`GET /administration/merchandise-types`, `B/Wms.Api/Controllers/v1/AdministrationController.cs:207-215`).

## 2. Decisiones

**Ruta, página y fuente**

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D1 | La tabla pasa a `F/app/pages/billing/invoices/index.vue` (a partir de la maqueta `invoices-v2`). La lista con panel de hoy se mueve sin cambios a `F/app/pages/billing/invoices/panel.vue` (ruta `/billing/invoices/panel`; la ruta estática gana a `[id].vue`), con la miga «Facturación › Facturas › Vista con panel». El menú, las migas y «Volver» siguen en `/billing/invoices` | P1 |
| D2 | La barra de la tabla lleva, a la derecha y antes de «Exportar», «Vista con panel» (`secondary`, `outlined`, `small`, icono `pi pi-objects-column`), que abre la otra vista con la misma pestaña (`?tab=`). La vista con panel lleva el inverso, «Vista de tabla». Sale la etiqueta «Maqueta · datos de ejemplo» | P1; PI-02 |
| D3 | Ruta de la tabla: `?tab=` (la pestaña); `?status=` precarga el filtro «Estado» de la columna (el Borrador se ignora); `?id=` abre la página de la factura (`/billing/invoices/{id}`, con `replace`), porque la tabla no tiene panel para elegirla | D37 de la ronda 2 de F08 |
| D4 | La tabla usa `AppDataTable` en modo `server` con paginador (10, 25 o 50 filas, como Pagos), no las páginas que se cargan al desplazar (D40 queda solo para la vista con panel). Fuente: las cuatro listas de hoy con una consulta paginada nueva, `useInvoiceTabPage(tab, query)` en `invoice.queries.ts` (los mismos `LIST_FETCHERS`, `placeholderData` con la página anterior). Contadores por cobrar (C-F08R-07) y «Exportar» (`INVOICE_EXPORT_COLUMNS`, `all=true` con los filtros de la pestaña) como hoy | Maqueta; PI-32 |
| D5 | Se borran `invoices-v2/index.vue` e `invoice-table.mock.ts`. Los componentes de `invoice-table/` y `utils/invoice-table.ts` se quedan y pasan de los tipos de la maqueta (`InvoiceTableRow`) a las filas del contrato (`WeighbridgeInvoiceRow`, `ExitGuideInvoiceRow`, `ForkliftInvoiceRow`, `StorageInvoiceRow`) | Maqueta |

**Columnas, filtros y orden** (los de la maqueta; el nombre entre paréntesis es el parámetro del contrato)

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D6 | Columnas comunes: «N.º SIIGO» (`invoiceNumber`, orden); «Creación · Vencimiento» con «Creada» y «Vence» en dos líneas, la fecha vencida en rojo; filtro de rango por la fecha de la factura (`invoiceDateFrom`/`invoiceDateTo`, nuevo) y, debajo, «Vencimiento» (`due`); orden `invoiceDate` (nuevo); «Destinatario» nombre y NIT (`recipient`); «Valor · Saldo» (orden `pendingAmount`); «Estado» (`status`, varios, sin Borrador) | Hallazgo; maqueta |
| D7 | «Creada» y su filtro usan la fecha de la factura: `invoiceDate` (D15 de F08) o, sin ella, el día de `createdAt` en Colombia. El orden por omisión de las cuatro pestañas es `invoiceDate` descendente | Maqueta (columna «Creada») |
| D8 | Por pestaña: **Báscula** «Tiquete» (`ticketNumber`) y «Placa» (`vehiclePlate`, `VehiclePlateTag` con la «D»). **Guía de salida** «Salida · Guía» (`exitNumber` y `guideNumber`), «Fecha de salida» (`issuedAtFrom`/`To`, orden `issuedAt`), «Placa · Tiquete» (`vehiclePlate` y `ticketNumber`), «Depósito» con su CPI (`deposit`, que también busca el CPI, D17). **Montacargas** «N.º SIIGO» con «No aplica», «Placa», «Tipo de vehículo» (`vehicleType`), «Horas» (orden `hours`), «Fecha del servicio» (`usedAtFrom`/`To`, orden `usedAt`). **Almacenamiento** «Depósito» con su carta porte (`deposit`; con «+N depósitos» en la consolidada), «Modalidad» (`modalityType`), «Período · Fecha límite» (`periodFrom`/`To`, orden `periodStart`), «Valor mercancía» (dólares, pesos y TRM en tres líneas; «TRM pendiente» en rojo) | Hallazgo; revisión de la maqueta (sin «Tipo de mercancía») |
| D9 | El saldo de «Valor · Saldo» va en ámbar (`--p-orange-600`, en oscuro `-400`) si es mayor que cero y en verde (`--p-green-600`/`-400`) si está en cero; en la anulada, atenuado | Revisión de la maqueta, punto 2 |
| D10 | Filtros sin columna, en la franja entre las pestañas y la tabla (`InvoiceTableOutsideFilters`, en el slot `subToolbar`): Báscula «Fecha» (`weighedAtFrom`/`To`), «Modalidad» y «Cliente»; Guía de salida «Modalidad», «Cliente» y «Fecha de ingreso» (nuevo); Montacargas «Modalidad» y «Cliente»; Almacenamiento «Cliente» (`depositCustomer`), «Tipo de mercancía» (nuevo) y «Fecha de ingreso» (nuevo). Con alguno, «{n} resultados» y «Limpiar» a la derecha. El chip «Orden» sale: el orden va en los encabezados (D6 a D8) | Hallazgo, punto 3; revisión, puntos 3 y 4 |
| D11 | «Buscar en el detalle» va en la franja, del alto de los chips, sin la línea de ayuda, y solo nombra lo que no tiene filtro de columna: Báscula «conductor, depósito o carta porte»; Guía de salida «mercancía o manifiesto DIAN»; Almacenamiento «placa, tiquete o manifiesto DIAN»; Montacargas sin buscador. El backend conserva los campos de hoy (la vista con panel los sigue usando) y suma los nuevos (D16) | Revisión de la maqueta, punto 5 |
| D12 | «Tipo de mercancía» ofrece el catálogo activo (`GET /administration/merchandise-types?isActive=true`) más «Sin tipo»; manda los id separados por coma y `none` para «Sin tipo» | Revisión, punto 4; D55 de F07 |

**Acciones y fila expandida**

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D13 | «Acciones»: «Pagar» (con borde, `small`) cuando la factura se puede pagar, que abre `InvoiceRegisterPaymentMenu`; el resto en ⋮ con `invoiceMenuActions` sin «Registrar pago». Columna fija a la derecha (`stickyActions`). Cada acción va a `InvoiceActionHost` con la fila (cumple `ActionInvoice`); «Ver detalle» abre la página. Tras una acción, el `invalidate` de hoy refresca la página de la tabla y la fila expandida | Hallazgo, puntos 1 y 2 |
| D14 | Para que el menú de la fila aplique las reglas de hoy sin leer el detalle, la fila suma `approvedAt` y `hasPayments` (algún pago recibido o verificado). `InvoiceForRules` acepta `hasPayments` como alternativa a `payments`; la regla «Anular» no cambia | `invoice-action-rules.ts`; evita una lectura por fila |
| D15 | La fila expandida lee, al abrirse, el detalle de la factura (C-F08-06, `useInvoiceDetail`: retenciones, pagos, cliente del depósito y operación) y, en Guía de salida y Almacenamiento, el resumen de cada depósito (C-F08-31, `usePendingDepositSummary`). Mientras carga, `Skeleton` como Levantes; si falla, un `Message` de una línea. Contenido, el de la maqueta: encabezado con las retenciones y su total (y el cliente del depósito en Almacenamiento); Báscula «Entrada de báscula» (seis datos en partes iguales); Guía «Depósitos» (depósito y CPI, modalidad, cliente con NIT, fecha de ingreso, manifiesto DIAN, tipo de mercancía y saldo en bodega) y «Mercancía despachada» con su total; Almacenamiento «Depósito» (o la tabla «Depósitos» de la consolidada, con período y valor) y «Entradas del depósito» (fecha, placa, tiquete, mercancía, cantidad y peso neto, con los totales); y «Pagos» con «Anular pago», lo pagado y el pendiente | Maqueta aprobada; PI-13, PI-14 |
| D16 | En el resumen, el cliente es el primero de `parties` (ya viene primero); «Ingresó» y «Saldo en bodega» salen de `merchandiseTotals.received` y `merchandiseTotals.stock` (cantidad y kg). La fecha de cada entrada es el día (el resumen no trae la hora; la maqueta mostraba fecha y hora) | C-F08-31 |

**Contrato del backend (BE-1, todo aditivo)**

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D17 | **C-FTMD-01, las cuatro listas:** `invoiceDateFrom`/`invoiceDateTo` (en `ApplyTabFilters`, con D7) y la columna de orden `invoiceDate`, que pasa a ser el orden por omisión (D7); la fila suma `approvedAt` y `hasPayments` (D14). `InvoiceDepositRefDto` suma `warehouseStorageId`. **Guía de salida:** `entryDateFrom`/`entryDateTo` (algún depósito de la guía con `WarehouseStorage.EntryDate` en el rango, día en Colombia); `deposit` busca número o CPI. **Almacenamiento:** `StorageDepositPeriodDto` y `StorageOperationDepositDto` suman `warehouseStorageId`; la fila suma por depósito `modalityName`, `merchandiseTypeName`, `currency`, `cargoValue`, `trm` y `trmPending` (ya calculados en `InvoiceOperations.StorageAsync`); filtros `merchandiseType` (id del catálogo y `none`, D12) y `entryDateFrom`/`entryDateTo`. Los filtros y el orden de hoy no cambian | D6 a D12 |
| D18 | **Búsqueda (D11):** Guía de salida suma el manifiesto DIAN de sus depósitos (`ImportWarehouseStorage.ManifestNumber`); Almacenamiento suma la placa y el tiquete de las entradas vigentes de sus depósitos y el manifiesto DIAN. `searchMatch` no cambia para los campos de hoy; para los nuevos, el área `Entries` (placa y tiquete) y `Header` (manifiesto) | D11 |
| D19 | **C-FTMD-02, resumen del depósito (C-F08-31):** el encabezado suma `merchandiseTypeName`; cada entrada suma `merchandise: [{ productName, packagingName, quantity }]`, de sus líneas (la cantidad declarada, nula si la línea no la tiene). Lo demás no cambia (Pendientes lo sigue usando igual) | D15 |
| D20 | El esquema del frontend de los cambios de D17 y D19 se actualiza en `contracts/invoice.ts` y `contracts/pending-deposit.ts`, con sus simulados (los guardas de simulados lo exigen) | Guardas de `F/test/unit/guards/` |

## 3. Contratos

**C-FTMD-01 — Listas de Facturas (extiende C-F08-01 a C-F08-04)**

```
GET /billing/invoices/{weighbridge|exit-guides|forklift|storage}
  + invoiceDateFrom, invoiceDateTo: yyyy-MM-dd           (las cuatro; D7)
  + sortField=invoiceDate                                 (las cuatro; orden por omisión, desc)
  + entryDateFrom, entryDateTo: yyyy-MM-dd               (exit-guides, storage)
  + merchandiseType: "<guid>,<guid>,none"                (storage)
  ~ deposit: número o CPI                                (exit-guides)
fila (todas)        + approvedAt: string | null, hasPayments: boolean
depositRef          + warehouseStorageId: guid           (weighbridge.deposits, exit-guides.deposits)
storage.deposits[]  + warehouseStorageId, modalityName, merchandiseTypeName, currency, cargoValue, trm, trmPending
```

**C-FTMD-02 — Resumen del depósito (extiende C-F08-31)**

```
GET /billing/pending-deposits/{warehouseStorageId}/summary
header      + merchandiseTypeName: string | null
entries[]   + merchandise: [{ productName: string, packagingName: string | null, quantity: number | null }]
```

Errores: un `merchandiseType` que no es guid ni `none`, o una fecha inválida, responden 400 con el mensaje de los filtros de lista de hoy (`ListFilters`).

## 4. Archivos

**Backend (BE-1):**
- `B/Wms.Application/Billing/Common/DTOs/InvoiceTabDtos.cs`: D17 (`warehouseStorageId`, campos de almacenamiento, `approvedAt`, `hasPayments`).
- `B/Wms.Application/Billing/Common/Services/InvoiceTabs.cs`: rango `invoiceDate` en `ApplyTabFilters`; `Core` y `Fill` con `approvedAt` y `hasPayments`.
- `B/Wms.Application/Billing/Common/Services/InvoiceOperations.cs`: `warehouseStorageId` en guía y almacenamiento.
- `B/Wms.Application/Billing/Common/Services/InvoiceTabSearch.cs` y `DetailSearch.cs` si hace falta: D18.
- `B/Wms.Application/Billing/Queries/Get{Weighbridge,ExitGuide,Forklift,Storage}Invoices/*Query.cs`: parámetros, orden `invoiceDate` y filtros de D17; búsqueda de D18.
- `B/Wms.Application/Billing/Queries/GetDepositSummary/DepositSummary.cs` y `GetDepositSummaryHandler.cs`: D19.
- `B/Wms.Api/Controllers/v1/BillingController.cs`: solo si los parámetros nuevos no llegan por `[FromQuery]` del objeto de consulta.
- Pruebas: `B/Wms.IntegrationTests/Billing/F08/InvoiceTabListsTests.cs` (rango y orden por fecha de la factura en las cuatro; `approvedAt` y `hasPayments`; `entryDate` y `deposit` por CPI en guía; `merchandiseType` con id y `none`, `entryDate` y campos nuevos de almacenamiento; búsqueda por manifiesto, placa y tiquete de entrada; 400 por `merchandiseType` inválido); `PendingDepositsTests.cs` (tipo de mercancía y mercancía por entrada del resumen).

**Frontend (FE-1 y FE-2, dependen de BE-1):**
- `F/app/pages/billing/invoices/index.vue` (la tabla, D1 a D4), `F/app/pages/billing/invoices/panel.vue` (la vista de hoy movida, con «Vista de tabla»); se borran `F/app/pages/billing/invoices-v2/index.vue` y `F/app/features/billing/utils/invoice-table.mock.ts` (D5).
- `F/app/features/billing/utils/invoice-table.ts` (columnas con los parámetros del contrato, consulta de la tabla con la franja, D6 a D12), `components/invoice-table/InvoiceTableOutsideFilters.vue` (D10 a D12), `InvoiceTableRowActions.vue` (D13), `InvoiceTableExpansion.vue` (D15, D16).
- `F/app/features/billing/composables/invoice.queries.ts` (`useInvoiceTabPage`, D4); `utils/invoice-action-rules.ts` (`hasPayments`, D14); `contracts/invoice.ts`, `contracts/pending-deposit.ts` y sus simulados (D20).
- Pruebas: `F/test/unit/billing/invoice-table.spec.ts` (nuevo: columnas por pestaña, parámetros de la consulta con columnas y franja, campos del buscador), `invoice-action-rules.spec.ts` (`hasPayments`), `F/test/components/billing/invoice-table-expansion.spec.ts` (nuevo: bloques por pestaña, carga y error), `invoice-table-row-actions.spec.ts` (nuevo: «Pagar» y ⋮), y las pruebas de la página de Facturas de hoy pasan a la ruta `panel` (mismos casos). Si la guardia de rutas de listados (`F/test/unit/guards/list-pattern-routes.ts`) nombra `/billing/invoices`, se actualiza con la ruta nueva.

**Docs (I):** este plan, `D/planes/README.md`, `D/contexto/decisiones.md` (`DEC-100`), `D/contexto/estado.md`, y una línea en `D/planes/sprint-11/qa-manual/hallazgos-INT.md` con el estado del hallazgo.

## 5. Fases

| Fase | Qué | Criterio de salida |
| --- | --- | --- |
| BE-1 | D17 a D19 (C-FTMD-01 y C-FTMD-02) | `dotnet build` sin errores; pruebas de Billing de `Wms.Tests` y `Wms.IntegrationTests` en verde (las nuevas de §4 incluidas); `has-pending-model-changes` limpio. **Cerrada** el 2026-12-07 (BE `d3498c93`, rama `ac/facturas-tabla-maestro-detalle` con push): `dotnet build` sin errores; `Wms.Tests` 3518 → 3522 y `Wms.IntegrationTests` 1192 → 1195, en verde; `has-pending-model-changes` limpio. Pruebas nuevas: `InvoiceTableListsTests` (3), el resumen en `PendingDepositsTests`, `ListSortingTests`, `InvoiceListRulesTests` (2) y `DetailSearchTests`. Notas: el orden por fecha de la factura desempata dentro del día por la hora de creación (`ListSorting` admite un segundo criterio por columna); el día de creación en Colombia se calcula en SQL como UTC − 5 h (Colombia no tiene horario de verano); la cantidad de cada línea de la entrada es nula si no se declaró (D19) |
| FE-1 | Rama actualizada con `develop`; D1 a D14 y D20: rutas, tabla con datos reales, columnas, filtros, orden, franja, acciones y contratos | Specs y lint de lo tocado en verde; `yarn typecheck` sin errores; la tabla de las cuatro pestañas se ve en local con el API de la rama. **Cerrada** el 2026-12-07 (FE `03e37f4`, rama `ac/facturas-tabla-maestro-detalle` con push; `develop` `9d1a0a0` fusionado sin conflictos): `yarn typecheck` sin errores; specs de Facturación, componentes de Facturación y guardias en verde (38 archivos, 272 pruebas; nuevas `invoice-table.spec.ts` y `invoice-table-row-actions.spec.ts`, dos casos de `hasPayments` en `invoice-action-rules.spec.ts`; la página de hoy pasa a `panel`); lint sin errores en lo tocado; en local, las cuatro pestañas con datos reales, «Tipo de mercancía» con «Sin tipo» (`merchandiseType=none`), la fila expandida y el paso entre las dos vistas con la misma pestaña. Notas: el API de 5281 corría sin BE-1 (400 con `sortField=invoiceDate`) y se reinició desde el checkout del backend; la guardia de rutas saca `/billing/invoices` de `LIST_DETAIL` y `layoutFit` pasa a `panel.vue`; «Tipo de mercancía» lee el catálogo completo (`useMerchandiseTypeList`) y filtra los activos en el navegador, como Tarifas; la fila expandida muestra solo lo que trae la fila (Almacenamiento: total de retenciones, cliente, depósitos con modalidad, tipo, período y valor; Guía: depósitos y mercancía; Báscula: la entrada), sin pagos ni resúmenes, que son de FE-2 |
| FE-2 | D15 y D16: la fila expandida con el detalle y los resúmenes de depósito | Specs y lint de lo tocado en verde; `yarn typecheck` sin errores. **Cerrada** el 2026-12-07 (FE `584ab5b`, rama `ac/facturas-tabla-maestro-detalle` con push): `yarn typecheck` sin errores; specs de Facturación, componentes de Facturación y guardias en verde (38 → 39 archivos, 272 → 278 pruebas; nueva `invoice-table-expansion.spec.ts` con Báscula, Guía, Almacenamiento, consolidada, carga y error); lint sin errores en lo tocado; en local con el API de la rama, una fila de cada pestaña en claro y oscuro, «Anular pago» abre el diálogo de `InvoiceActionHost` y el `invalidate` de `['billing']` vuelve a leer el detalle y los resúmenes de la fila abierta. Notas: los resúmenes de varios depósitos se leen con `usePendingDepositSummaries` (`useQueries` con la clave y la lectura de `usePendingDepositSummary`, misma caché); el depósito de almacenamiento muestra ocho datos en dos filas de cuatro (depósito, ingreso, manifiesto, tipo, período, valor, «Ingresó» y saldo); cada entrada es una fila con sus líneas de mercancía apiladas, y el total de la cantidad sale «—» si una línea no la declaró o los embalajes son distintos (como CHG-69); la base local no tiene una factura de almacenamiento consolidada (7 facturas de un depósito), así que la consolidada se vio con un montaje en el navegador (un segundo depósito real sumado a la fila en la caché) y queda para la QA de I |
| I | QA local en navegador (§6), suite completa, docs y fusión | Casos de §6 en PASA; `yarn build`, `yarn test`, `yarn lint` (igual o menos errores que `develop`), `dotnet test` completo; fusión `--no-ff` a `develop` con tu aprobación. **QA hecha** el 2026-12-07 (§8): QA-FTMD-01 a 10 en PASA; un defecto del plan corregido (celda fija de «Acciones» transparente en la fila que sigue a una expandida; FE `5785935` con prueba); `yarn test` 1447 → 1476 en verde, `yarn typecheck` sin errores, `yarn lint` 57 errores como `develop`, `yarn build` correcto; `Wms.Tests` 3522 e `IntegrationTests` 1195 en verde; `DEC-100` registrada. «Ingresó» y saldo en 0 kg: preexistente, con causa y propuesta en §8. **Falta** la QA del usuario y la fusión en `develop` |

**Ramas:** BE `ac/facturas-tabla-maestro-detalle` desde `develop`; FE sigue en `ac/facturas-tabla-maestro-detalle` (la de la maqueta), actualizada con `develop` al empezar FE-1. Commit al cerrar cada fase y push de la rama. La fusión en `develop` espera tu QA. El checkout principal del frontend tiene el `nuxt dev` de 3000: si hace falta otra rama a la vez, las fases trabajan en un worktree del scratchpad, como en el plan de método de pago.

## 6. QA (local, navegador)

| Caso | Pasos | Esperado |
| --- | --- | --- |
| QA-FTMD-01 | Menú «Facturas»; «Vista con panel» y «Vista de tabla»; «Volver» desde la página de una factura | El menú abre la tabla; los botones cambian de vista con la misma pestaña; «Volver» llega a la tabla en la pestaña de la factura |
| QA-FTMD-02 | Las cuatro pestañas con datos reales | Columnas de D6 y D8 con una línea por valor; contador por cobrar en cada pestaña; paginador; «Acciones» fija al desplazar a lo ancho |
| QA-FTMD-03 | Filtros de columna y de la franja en cada pestaña; «Limpiar filtros» y «Limpiar» | Cada filtro reduce las filas según su campo; «Creación» por la fecha de la factura; «Vencimiento» como el chip de hoy; «Tipo de mercancía» con «Sin tipo»; «Fecha de ingreso» por el ingreso del depósito |
| QA-FTMD-04 | Orden por los encabezados | Por omisión, la factura más reciente primero; ordena por N.º SIIGO, fecha, saldo y las fechas y horas de cada pestaña |
| QA-FTMD-05 | «Buscar en el detalle» | Mismo alto que los chips; Báscula por conductor; Guía por mercancía y manifiesto; Almacenamiento por placa o tiquete de una entrada; Montacargas sin buscador |
| QA-FTMD-06 | «Pagar» → «Pago completo en efectivo» en una factura con saldo | El pago se registra; la fila pasa a «Pagada», el saldo a verde en cero y desaparece «Pagar» |
| QA-FTMD-07 | Menú ⋮ de una de contado sin N.º SIIGO, de una con pagos y de una anulada | Las mismas acciones que el panel de hoy («Facturar», sin «Anular» si tiene pagos, «Ver detalle» y «Descargar PDF» en la anulada) |
| QA-FTMD-08 | Expandir una de cada pestaña y una consolidada de almacenamiento | Bloques de D15 con datos reales; retenciones y cliente del depósito en el encabezado; totales al pie; «Anular pago» como hoy |
| QA-FTMD-09 | Tema oscuro y ventana de 1280 px | Colores de saldo y estados legibles; la fila expandida del ancho visible |
| QA-FTMD-10 | `/billing/invoices/panel` | La vista con panel funciona como hoy (filtros, panel, acciones, `?id=`) |

## 7. Riesgos

- **Rendimiento de la fila expandida:** cada depósito pide su resumen; una guía o una consolidada con muchos depósitos hace varias lecturas. Se piden solo al abrir la fila y quedan en caché de la consulta; si una factura pasa de cinco depósitos, se revisa en I.
- **Filtros nuevos sobre los depósitos de la factura (D17):** van por las líneas y sus períodos o guías, con `EXISTS`; se revisan los planes de consulta en la base local con la carga del legacy antes de cerrar BE-1.
- **Dos vistas sobre las mismas acciones:** las dos usan `InvoiceActionHost` y las mismas reglas; un cambio futuro en las acciones se prueba en las dos.
- **Ancho:** Guía de salida y Almacenamiento se desplazan a lo ancho a 1440 px con el menú abierto (visto en la maqueta); «Acciones» queda fija y la fila expandida toma el ancho visible.

## 8. Resultados de la QA (fase I)

QA en local el 2026-12-07 sobre `wmsdb` (Docker, 5433), con el API de la rama en 5281 (BE `d3498c93`) y `nuxt dev` en 3000 (FE de la rama), como Administrador. Evidencias en `evidencias-facturas-tabla-maestro-detalle/` (prefijo `qa-NN-`). Las acciones que cambian datos se hicieron sobre facturas de prueba locales y se revirtieron donde aplica.

| Caso | Resultado | Evidencia y notas |
| --- | --- | --- |
| QA-FTMD-01 | PASA | El menú abre la tabla; «Vista con panel» y «Vista de tabla» conservan `?tab=`; `?tab=storage&id=…` en la tabla lleva a la página de la factura (`replace`); «Volver» llega a `/billing/invoices?tab=storage`. `qa-01-menu-abre-tabla-bascula.jpg` |
| QA-FTMD-02 | PASA (tras el ajuste de abajo) | Las cuatro pestañas con las columnas de D6 y D8; contadores por cobrar (Báscula 2, Guía 0, Montacargas 1, Almacenamiento 1 → 2 con la consolidada); paginador de 10 (Báscula, 4 páginas); «Acciones» fija (`position: sticky; right: 0`). `qa-02-*.jpg` |
| QA-FTMD-03 | PASA | En la interfaz: Placa, Creación (`invoiceDateFrom/To`), Estado, Vencimiento (las opciones del chip: Vencidas, Vencen en 7 días, Al día), Modalidad en la franja con «Limpiar», Cliente (filtra el cliente del servicio, no el destinatario), Depósito por CPI en Guía y «Sin tipo» en Almacenamiento (`merchandiseType=none`). Por el API, contra la base: fecha de ingreso, N.º de salida y de guía, emisión, tiquete, placa, manifiesto, mercancía, período, cliente del depósito, tipo de vehículo y uso del montacargas; un tipo inválido da 400 con su mensaje. `qa-03-*.jpg` |
| QA-FTMD-04 | PASA | Por omisión `sortField=invoiceDate` descendente en las cuatro pestañas; orden por N.º SIIGO, saldo, fecha, emisión, período, pesaje, horas y uso; asc/desc en «Valor · Saldo» desde el encabezado. El N.º SIIGO ordena por la intercalación de la base (preexistente) |
| QA-FTMD-05 | PASA | El buscador mide 32,9 px y los chips 32,8 px; Báscula encuentra por conductor sin tildes; Guía por mercancía y manifiesto y Almacenamiento por placa o tiquete de una entrada (por el API); Montacargas sin buscador. `qa-05-bascula-buscar-conductor.jpg` |
| QA-FTMD-06 | PASA | «Pagar» → «Pago completo en efectivo» en una factura de báscula de prueba ($ 25.000): toast, contador 2 → 1, fila «Pagada», saldo verde en $ 0 y sin «Pagar». El pago de prueba se anuló después en QA-FTMD-08. `qa-06-*.jpg` |
| QA-FTMD-07 | PASA | Mismo ⋮ que el panel: la de contado sin N.º SIIGO ofrece «Facturar»; la que tiene pagos, «Corregir N.º SIIGO» y sin «Anular»; la anulada, solo «Ver detalle» y «Descargar PDF»; una aprobada sin pagos, con «Anular». `?status=Cancelled` precarga el filtro. `qa-07-*` (tabla y panel) |
| QA-FTMD-08 | PASA | Consolidada generada por flujos reales (abajo). Expandidas: la consolidada (retenciones y total, cliente del depósito, «Depósitos» 2 y «Entradas de los depósitos» 3 con su total, pagos), una de Almacenamiento de un depósito, una Guía de dos depósitos (depósitos y mercancía despachada), Báscula (entrada y pagos) y Montacargas. «Anular pago» abre el diálogo de hoy; la fila vuelve a «Aprobada» con saldo ámbar y «Pagar», y la expansión se refresca. `qa-08-*.jpg` |
| QA-FTMD-09 | PASA (tras el ajuste de abajo) | En oscuro, saldo pagado `--p-green-400` y por cobrar `--p-orange-400`; a 1280 px la fila expandida mide 926 px en un contenedor visible de 943 px. `qa-09-*` |
| QA-FTMD-10 | PASA | `/billing/invoices/panel?tab=storage` con filtros, panel, `?id=` y ⋮ como antes. `qa-10-vista-panel-almacenamiento-id.jpg` |

**Consolidada de almacenamiento (QA-FTMD-08).** La base no tenía ninguna, así que se generó con flujos reales, sin tocar código ni la base a mano: (1) en «Clientes y acuerdos», el cliente de cobro de prueba pasó a preferencia «Consolidada»; (2) `POST /api/v1/billing/storage-periods/close` (el endpoint del cierre de períodos, sin pantalla; la misma renovación del job) sobre dos depósitos de ese cliente, que abrió un borrador consolidado con dos líneas (sin tarifa configurada, valor mínimo $ 0); (3) «Acciones → Facturar» en la página de la factura, con valores de línea de prueba y N.º SIIGO de prueba `QA-FTMD-CONS-01`: Aprobada, total $ 178.500, retenciones $ 9.474, saldo $ 169.026; (4) la preferencia del cliente volvió a «Por servicio». La factura queda en la base local como dato de prueba.

**Defecto del plan, corregido (FE `5785935`).** A 1280 y 1440 px, con una fila expandida, la celda fija de «Acciones» de la fila siguiente quedaba transparente (la regla D40 de `AppDataTable` le ponía `transparent` a la fila sin raya desfasada por la expansión), y al desplazar a lo ancho se veía el texto que pasaba por debajo de ⋮ y «Pagar». Ahora hereda el fondo de su fila (`inherit`), en claro y en oscuro; prueba nueva en `AppDataTable.spec.ts`. Antes: `qa-09-antes-celda-acciones-transparente-1280.png`; después: `qa-02-guia-acciones-fija-desplazada.jpg` y `qa-09-oscuro-1280-corregido.jpg`.

**Observaciones menores (no bloquean; para la QA del usuario):**
- «+1 depósitos» en plural cuando sobra un depósito (debería decir «+1 depósito»). **Corregido** (FE `7d5805b`, rama `ac/facturas-tabla-ajustes-menores`).
- En la fila de una consolidada, «Valor mercancía» muestra solo el del primer depósito. **Corregido** (FE `7d5805b`): la suma ya incluía todos los depósitos, pero con uno en pesos y otro en dólares solo se veía el monto en dólares. Ahora va un monto por moneda, «Total COP» cuando hay más de una y la TRM solo si es una sola.
- En Guía y Montacargas, a 1440 px con el menú abierto, «Estado» queda bajo «Acciones» hasta desplazar a lo ancho (esperado, §7 «Ancho»). **Corregido** (FE `7d5805b`): filtros de la tabla de 5.5rem, placeholder «Vence», y el número pendiente, el destinatario, la fecha de salida y el período pueden partirse en dos líneas. Guía, Montacargas y Báscula caben a 1440 px con el menú abierto. Almacenamiento sigue desbordando unos 125 px, porque tiene más columnas con montos. Los tres ajustes, fusionados en develop el 2026-12-07 (FE `a802594`). Para Almacenamiento, a pedido del usuario, «Modalidad» pasó dentro de «Depósito» («Depósito · Modalidad», con su filtro debajo del de depósito). Con eso, las cuatro pestañas caben a 1440 px con el menú abierto (FE, rama `ac/facturas-almacenamiento-modalidad-en-deposito`; pendiente de fusión).
- Los filtros de la franja se conservan por pestaña al cambiar de pestaña.

**«Ingresó» y «Saldo en bodega» en 0 kg (preexistente, no se corrige aquí).** En la fila expandida de Almacenamiento y Guía (y en el detalle del depósito de Pendientes, que usa el mismo resumen), el depósito 2026BA00002 muestra «Ingresó 8 · 0 kg» y «Saldo 2 · 0 kg», aunque sus entradas suman 14.800 kg; 2026BA00013 muestra «935 · 0 kg» con tres entradas de 32.020, 32.020 y 32.010 kg; 2026EXP00001, «20 · 0 kg».
- **Causa:** `GetDepositSummaryHandler` (`B/Wms.Application/Billing/Queries/GetDepositSummary/GetDepositSummaryHandler.cs:76-81`) toma el peso ingresado de cada producto como la suma de `WarehouseStorageEntryProduct.NetWeight` de sus líneas. Ningún flujo de la aplicación llena ese campo: `AddEntryProduct` se llama siempre con `netWeight: null` (Báscula, recepción sin báscula, edición de productos) y `UpdateNetWeight` no se usa; en `wmsdb` las 33 líneas lo tienen nulo. Con el ingresado en 0, `DepositSummaryMerchandise` deja en 0 el despachado, el por nacionalizar y la existencia (son proporcionales al ingresado), y también el peso de cada salida. El nacionalizado sí sale (14.000 kg en BA00002) porque viene de los levantes.
- **Comercio Exterior no tiene el problema:** el detalle del depósito muestra «Entrada 14.800» kg para BA00002 (`qa-0kg-comercio-exterior-ba00002-14800kg.jpg`) porque `DepositOverviewReader` y Levantes usan `NationalizationRules.EntryWeight`: la suma de las líneas y, si ninguna tiene peso y el depósito tiene un solo producto, el peso de mercancía de sus entradas vigentes (`MerchandiseWeight`). Además, el resumen de Facturación no excluye las entradas anuladas en ese cálculo, y Comercio Exterior sí.
- **Propuesta:** que el resumen del depósito use la misma regla que Comercio Exterior: `NationalizationRules.EntryWeight` por producto, con las líneas de entradas vigentes (`VoidedAt == null`) y el `MerchandiseWeight` de las entradas como respaldo para el depósito de un solo producto. Con eso BA00002 daría 14.800 kg ingresados y, por proporción, 3.700 kg de saldo; BA00013, 96.050 kg. Cuando el peso siga sin conocerse (varios productos sin peso por línea), mostrar «—» en lugar de «0 kg». Es un cambio de backend con sus pruebas, para un plan aparte; lo decide el usuario.
- **Corregido** por `planes/sprint-11/plan-cerrado-peso-resumen-deposito-2026-12-07.md` (`DEC-101`), en estas mismas ramas (BE `3c3065f9`, FE `da1f0b8`); su QA y su fusión van con las de este plan.

**Suite completa (rama `ac/facturas-tabla-maestro-detalle`, contra `develop`).**

| Compuerta | `develop` | Rama |
| --- | --- | --- |
| FE `yarn test` | 226 archivos, 1447 pruebas en verde | 229 archivos, 1476 pruebas en verde |
| FE `yarn typecheck` | sin errores | sin errores (solo el aviso conocido de `vue-router/volar`) |
| FE `yarn lint` | 207 problemas (57 errores, 150 avisos) | 207 problemas (57 errores, 150 avisos); sin errores en lo tocado |
| FE `yarn build` | correcto | correcto |
| BE `dotnet build Wms.sln` | — | sin errores (34 avisos) |
| BE `Wms.Tests` | 3518 (antes de BE-1) | 3522 en verde |
| BE `Wms.IntegrationTests` | 1192 (antes de BE-1) | 1195 en verde (7 min 24 s) |

La suite del frontend corrió sobre FE `5785935` en un worktree del scratchpad (la de `develop` sobre `9d1a0a0`), para no tocar el `nuxt dev` de 3000; la del backend, sobre BE `d3498c93` (I no cambió el backend). **Falta:** la QA del usuario en local y, con su aprobación, la fusión `--no-ff` de las dos ramas en `develop`.
