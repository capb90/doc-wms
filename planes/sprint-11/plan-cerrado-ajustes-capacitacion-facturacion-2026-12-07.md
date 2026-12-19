# Plan cerrado — Ajustes de la capacitación de Facturación y Comercio Exterior

> **Fecha:** 7 de diciembre de 2026. **Estado:** Aprobado el 2026-12-07 («Tu eres el orquestador lanza cada fase en una nueva sesion con opus 5.5 alto»): cada fase corre en su propia sesión (Opus 5.5, esfuerzo alto), lanzada por la sesión orquestadora, que registra aquí el cierre de cada fase. **Ejecutado y en `develop`** el 2026-12-08, con la fase I (BE `a82dff3a`, FE `2e2944e`; `DEC-103`).
> **Origen:** hallazgos de la demo al operario de Facturación y a Comercio Exterior (`D/planes/sprint-11/qa-manual/hllazgos-capacitacion.md`, con el formato del reporte en `qa-manual/formatos-pdf/formato_repore.jpeg`).
>
> **Respuestas del usuario (2026-12-07):**
> - P1 (hallazgos 3 y 7): el «Consecutivo Tiquete» es **la parte numérica del tiquete** (`2026T00021` → 21). No se captura nada nuevo.
> - P2 (hallazgo 6): se agrupan **solo las facturas de contado** pagadas sin N.º SIIGO, a consumidor final o a un destinatario común.
> - P3 (hallazgo 1): el SKU es un **consecutivo que pone el sistema** (`PRD-00001`), editable después en Configuración › Productos.
> - P4 (hallazgo 10): el barrido de reportes va en **un análisis aparte**, después de este plan (§8).
>
> **Base:** BE `develop` `7fefe96e`; FE `develop` `2a3bbfb`; docs `main` `38f9dda`. Los dos repos de código están limpios en `develop`.
> **Migración:** una, `AddInvoiceGroups` (BE-3).
> **Rutas:** `B/` = `Backend/wms-api/`, `F/` = `Frontend/wms/`, `D/` = `docs/`.
> **Cambia:** `DEC-024` y el índice único del N.º SIIGO (los cobros de un grupo comparten número, D20); AF-136 (con la tasa vencida, CE y Facturación no siguen sin registrarla, D11); el alta de productos de CHG-49 (el SKU ya no se escribe, D1).

## 1. Estado actual (con su fuente)

| # | Hallazgo | Hoy | Fuente |
| --- | --- | --- | --- |
| 1 | SKU automático | Cinco altas de producto. Configuración › Productos y el alta rápida de CE piden el SKU, obligatorio. Báscula pone `BAS-` + 8 hexadecimales y la lista de empaque, el código del documento. La importación del legacy usa el alias o `LEG-{id}` | `B/Wms.Application/Products/Commands/CreateProduct/CreateProductValidator.cs:14`; `B/Wms.Application/Weighbridge/Common/Services/WeighbridgeProductResolver.cs:51`; `B/Wms.Application/ForeignTrade/PackingLists/Commands/ImportPackingList/ImportPackingListCommandHandler.cs:106-121`; `F/app/pages/admin/products/index.vue:237`; `F/app/features/foreign-trade/components/ProductQuickDialog.vue:27,53` |
| 2 | Facturas archivadas | Facturas muestra los seis estados menos Borrador, en las cuatro pestañas | `B/Wms.Application/Billing/Common/Services/InvoiceTabs.cs:71-90`; `F/app/pages/billing/invoices/index.vue` |
| 3 | Tiquete y consecutivo | La pestaña Báscula de Facturas tiene una columna «Tiquete» con el número completo (`2026T00021`). El tiquete es año + `T` + 5 dígitos | `F/app/features/billing/utils/invoice-table.ts:101-109`; `B/Wms.Domain/Services/DocumentNumberFormat.cs:14-15` |
| 4 | Tasa de la fecha de ingreso | **Ya funciona así.** La factura del período toma la tasa de la semana de la fecha de ingreso del depósito en Colombia; sin tasa de esa semana, la última anterior con aviso (AF-136); los migrados conservan la del legacy (D7 de F01). Hay pruebas puras; falta una de punta a punta | `B/Wms.Application/Billing/Common/Services/StorageBillingService.cs:855-875`; `B/Wms.Domain/Services/StorageTrmResolver.cs`; `B/Wms.Tests/Billing/StorageTrmResolverTests.cs` |
| 5 | Alerta de tasa | No hay aviso de tasa por vencer ni vencida. Solo los avisos «Semana sin tasa registrada» y «TRM pendiente» cuando una factura ya la usó | `B/Wms.Application/Billing/Common/Services/StorageBillingNotifier.cs:237-305` |
| 6 | Agrupar consumidor final | Cada cobro (tiquete, guía, uso de montacargas) es una factura. «Facturar» numera una a una, y el N.º SIIGO es único (`idx_invoice_number_unique`) | `B/Wms.Infrastructure/Persistence/Configurations/Billing/InvoiceConfiguration.cs:66`; `B/Wms.Application/Billing/Commands/IssueInvoice/IssueInvoiceHandler.cs:67`; `B/Wms.Application/Billing/Commands/AssignInvoiceNumber/AssignInvoiceNumberHandler.cs:31` |
| 7 | Formato del reporte por servicio | Cobros por servicio va en dos bloques (Báscula y Guía: «Contado (pagado)» y «Por cobrar»; Montacargas: «Facturado» y «No facturado»), cada uno con su suma, y el contado con el total por método | `B/Wms.Application/Reports/Queries/GetServiceCharges/ServiceChargesBlocks.cs`; `B/Wms.Application/Reports/Pdf/ServiceChargesPdfService.cs`; `F/app/features/billing/components/ServiceChargesBlock.vue` |
| 8 | Hoy / Ayer en Pendientes | La lista no agrupa. `AppListDetail` ya agrupa con `groupBy` (Notificaciones: «Hoy», «Ayer», mes) | `F/app/components/app/AppListDetail.vue:35,68,111`; `F/app/features/users/utils/notification-display.ts:47-55` |
| 9 | PDF del reporte de báscula | El PDF dice «Cliente». El neto de cada fila y el «Peso Neto Total» salen solo de `PhysicalNetWeight`, que se llena con dos pesajes. El pesaje único de la fase 2 guarda el peso de la mercancía en `MerchandiseWeight` (F01 D21), así que el neto sale vacío y el total en 0 kg (también en la página) | `B/Wms.Application/Weighbridge/Common/Services/DailyBillingPdfService.cs:113,138,171`; `B/Wms.Application/Weighbridge/Common/Services/DailyBillingReportBuilder.cs:105`; `B/Wms.Application/Weighbridge/Queries/GetDailyBillingReport/GetDailyBillingReportHandler.cs:68-72` |
| 9 bis | Mismo defecto en otros dos lugares | El neto de los cobros de báscula (fila expandida de Facturas, página de la factura, Cobros por servicio) y el detalle de Ingresos por agencia usan la regla de dos pesajes, `WeighingTotals.From(pesos)`, y no la del pesaje único que ya usa el detalle del ciclo | `B/Wms.Application/Billing/Common/Services/InvoiceOperations.cs:77`; `B/Wms.Application/Reports/Queries/GetCustomsAgencyEntryDetail/GetCustomsAgencyEntryDetailHandler.cs:77`; `B/Wms.Application/Weighbridge/Queries/GetWeighbridgeCycle/GetWeighbridgeCycleHandler.cs:164` |

## 2. Decisiones

### Hallazgo 1 — SKU automático

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D1 | Ningún alta de producto pide el SKU: lo pone el servidor con la serie **`PRD-00001`**, sin año y sin reinicio. Aplica a Configuración › Productos (`CreateProduct`), al alta rápida de CE (`ProductQuickDialog`, mismo endpoint), al producto nuevo de báscula (reemplaza `BAS-`) y al de la lista de empaque (reemplaza el código del documento; el código sigue guardado en el artículo de la lista, que es con lo que la lista reconoce el producto la próxima vez: `ImportPackingListCommandHandler.cs:43-51`). La importación del legacy y la semilla no cambian. Los SKU existentes (`BAS-`, `LEG-`, alias, los escritos a mano) no cambian | P3; pedido |
| D2 | La serie usa el generador de consecutivos: `DocumentSequenceType.Product` con un formato propio sin año (`PRD-` + 5 dígitos, 6 o más si pasa de 99.999), en la fila `document_sequences` del año 0. Sin migración: `document_type` es texto. Como el generador exige transacción (`DocumentNumberGenerator.cs`), `CreateProduct` abre una. Si el número ya lo tiene otro producto (un SKU corregido a mano), toma el siguiente libre | D1 |
| D3 | `CreateProductCommand.Sku` sale del contrato de creación (C-ACF-01, no aditivo: el frontend deja de mandarlo en la misma entrega; si llega, se ignora). La edición sigue aceptando el SKU, con la unicidad de CHG-49. Configuración › Productos quita el campo del alta y lo deja en la edición; el alta rápida de CE quita «Código (SKU)». El toast del alta dice el SKU asignado: «Producto creado con el SKU PRD-00012.» | P3 |

### Hallazgo 2 — Facturas archivadas

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D4 | **Facturas** muestra solo las por cobrar: Aprobada, Pago parcial y Vencida. Una página nueva, **Archivadas** (`/billing/invoices/archived`, en el menú de Facturación después de Facturas, para Admin y Facturación), muestra las **Pagadas y Anuladas**, con la misma tabla: las cuatro pestañas por servicio, sus columnas, filtros, orden, «Exportar», la fila expandible y el ⋮ con las acciones que hoy da cada estado. El filtro «Estado» de cada página ofrece solo sus estados. Archivadas no tiene contadores en las pestañas ni «Vista con panel» | Pedido |
| D5 | Las cuatro consultas de las pestañas (`GetWeighbridgeInvoices`, `GetExitGuideInvoices`, `GetForkliftInvoices`, `GetStorageInvoices`) aceptan `scope` (C-ACF-02, aditivo): `active` (Aprobada, Pago parcial, Vencida), `archived` (Pagada, Anulada) o sin él, todas como hoy. `status` filtra dentro del alcance. Facturas y su vista con panel mandan `active`; Archivadas, `archived`. Un enlace a Facturas con `?status=Paid` o `Cancelled` lleva a Archivadas con ese estado. La página de una factura pagada o anulada tiene «Archivadas» en la miga | D4 |
| D6 | Una factura de contado pagada que aún espera su N.º SIIGO sale en Archivadas como Pagada, con «Pendiente de número», y en Pendientes, como hoy | D4; `DEC-098` |

### Hallazgos 3 y 7 — Consecutivo del tiquete y reporte por servicio

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D7 | **Consecutivo del tiquete** = el número de 5 dígitos del tiquete, sin ceros a la izquierda y como número (`2026T00021` → 21). Lo calcula `DocumentNumberFormat.TryParseNumber` (nuevo, puro); un tiquete con otro formato da nulo y se muestra «—». Lo traen la fila de la pestaña Báscula de Facturas y la fila del reporte de cobros, en un campo nuevo `ticketConsecutive` (C-ACF-03, aditivo) | P1 |
| D8 | La pestaña Báscula de Facturas (y de Archivadas) separa «Tiquete» (el número completo, con su filtro) y «Consecutivo» (sin filtro ni orden). «Exportar» lleva las dos columnas | Hallazgo 3; D7 |
| D9 | **Cobros por servicio en una sola tabla** (página, PDF y Excel), los cobros en orden de fecha y hora. Columnas de **Báscula**: N.º SIIGO, Tiquete, Consecutivo, Fecha y hora, Modalidad, Placa, Conductor, Neto (kg), Destinatario, Método, Valor crédito, Valor contado. **Guía de salida**: N.º SIIGO, Fecha y hora, Guía, Salida, Depósitos, CPI, Placa, Mercancía, Destinatario, Método, Valor crédito, Valor contado. **Montacargas**: N.º SIIGO, Fecha y hora, Placa, Tipo de vehículo, Horas, Destinatario, Método, IVA, Valor crédito, Valor contado. Un cobro de contado (`ServicePaymentMode.Immediate`) pone su valor en «Valor contado» y su método en «Método»; uno a crédito, en «Valor crédito», con «—» en «Método». En montacargas, el uso que no requiere factura lleva «No aplica» en el N.º SIIGO | Hallazgo 7; formato del operario |
| D10 | Al pie de la tabla, como en el formato: la fila **«Totales:»** con la suma de «Valor crédito» y la de «Valor contado», y la fila **«Total:»** con la suma de las dos. Debajo, en una línea, el contado por método («Efectivo $ … · Transferencia $ …»), que AF-132 pidió para cuadrar el efectivo. El contrato del reporte (C-ACF-04, **no aditivo**) cambia `blocks` por `rows` (cada una con `mode`: `Credit` o `Cash`), `creditTotal`, `cashTotal`, `grandTotal` y `totalsByMethod`; las anuladas siguen fuera. El rango sigue en 31 días como máximo | Hallazgo 7; AF-132 |

### Hallazgos 4 y 5 — Tasa de cambio

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D11 | **Hallazgo 4, verificación:** sin cambio de código. Se agrega una prueba de integración: un depósito en USD con ingreso en la semana A y tasas registradas para A y B, facturado en la semana B, factura con la tasa de A; si después se corrige la fecha de ingreso a la semana B (`DEC-012`), un borrador se recalcula con la de B. Y un caso de QA en el navegador (QA-ACF-06) | Pedido; AF-85 |
| D12 | **Estado de la tasa** (C-ACF-05, nuevo): `GET settings/exchange-rates/status`, con la política `ExchangeRateAccess` (Admin, CE, Facturación). Devuelve el día de hoy en Colombia, la tasa que cubre hoy (desde, hasta, valor) o nula, la fecha desde la que falta tasa y el estado, que decide una regla pura nueva (`ExchangeRateStatusRules`): **`Expired`** si ninguna tasa cubre hoy (también sin ninguna registrada); **`ExpiringSoon`** si la que cubre hoy termina hoy o mañana y ninguna cubre el día siguiente a su «hasta»; **`Ok`** en otro caso | Hallazgo 5 |
| D13 | **Aviso previo (`ExpiringSoon`):** a quien tenga el rol de **Comercio Exterior o Facturación**, en toda página del diseño por omisión, una franja `warn` arriba del contenido: «La tasa de cambio vence el {hasta}. Registre la de la semana siguiente.», con «Registrar tasa» (abre el formulario de D15) y una X que la oculta hasta el día siguiente en ese equipo | Hallazgo 5 |
| D14 | **Tasa vencida (`Expired`):** a esos mismos usuarios, un diálogo que **no se cierra** (sin X, sin Esc, sin clic afuera) sobre cualquier página: «La tasa de cambio está vencida desde el {fecha}. Regístrela para continuar.», con el formulario de D15 y, abajo, «Cerrar sesión», para quien no tenga el dato. Al registrarla, el diálogo se cierra y se refrescan las consultas de tasas. Quien solo es Admin no ve ni la franja ni el diálogo. El estado se consulta al entrar, al volver a la pestaña y cada 30 minutos, para el cambio de día | Hallazgo 5 («no dejar seguir») |
| D15 | El formulario es el de Configuración › Tasas de cambio (`POST settings/exchange-rates`, C-F01-11, sin cambios) con «Desde» = `missingFrom` de C-ACF-05, el primer día sin tasa (*enmienda del orquestador, 2026-12-07, tras FE-2: con una tasa futura ya registrada, «el día siguiente al último hasta» caía después de ella y el diálogo de D14 no se cerraba nunca*); «Hasta» no pasa del día anterior a la siguiente tasa registrada, «Hasta» = «Desde» + 6 días y el valor vacío; las fechas se pueden cambiar y rigen las reglas de siempre (1 a 7 días, sin cruces) | AF-86 |

### Hallazgo 6 — Facturar en grupo

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D16 | **Qué se agrupa:** dos o más facturas del mismo servicio (Báscula, Guía de salida o Montacargas) y del mismo día de cobro en Colombia, todas de contado, pagadas, sin N.º SIIGO y no «No aplica» (el motivo «Pagada sin N.º SIIGO» de Pendientes, `PendingCoverage.OtherServiceReason`), y que no estén en otro grupo. Regla pura `InvoiceGroupRules`, con sus mensajes en español | P2; hallazgo 6 |
| D17 | **Modelo:** entidad nueva `InvoiceGroup` (tabla `invoice_groups`, `IAuditable`): N.º SIIGO (único), servicio, día de cobro, destinatario (los mismos campos que la factura: tercero, persona no registrada o consumidor final), quién y cuándo. `Invoice.InvoiceGroupId` (nulo). Cada factura del grupo guarda el mismo N.º SIIGO y el destinatario del grupo, así que los listados, los reportes y las reglas que leen `InvoiceNumber` (como `DispatchGuideInvoicedRule`) no cambian. El total del grupo se calcula: la suma de sus facturas no anuladas. Migración `AddInvoiceGroups` con `dotnet ef` | D16 |
| D18 | **Facturar en grupo** (C-ACF-06): `POST billing/invoice-groups` con las facturas, el N.º SIIGO y el destinatario. Valida D16 y que el número no lo tenga otra factura ni otro grupo; pone el número y el destinatario en cada una, como «Facturar» de contado (`DEC-098`: cambia el destinatario, las líneas no cambian, sin aprobar). 400 si no cumple D16, 409 si el número existe | D16, D17 |
| D19 | **Corregir y deshacer:** `PUT billing/invoice-groups/{id}/number` (C-ACF-07) cambia el número de todo el grupo, con motivo obligatorio, como la corrección de `DEC-024`. `DELETE billing/invoice-groups/{id}` (C-ACF-08), con motivo, deshace el grupo: sus facturas vuelven a «Pagada sin N.º SIIGO» en Pendientes, conservan el destinatario y el grupo queda en la auditoría. En una factura del grupo, «Corregir N.º SIIGO» no se ofrece y su ayuda dice «Corrija el número desde el grupo». Anular una factura del grupo sigue igual: queda en el grupo y deja de sumar | `DEC-024`; D17 |
| D20 | **Unicidad:** `idx_invoice_number_unique` pasa a filtrado (`WHERE invoice_group_id IS NULL`) y `invoice_groups` lleva su propio índice único. `AssignInvoiceNumberHandler`, `IssueInvoiceHandler` y los comandos de grupo validan el número contra las facturas sueltas y contra los grupos | D17 |
| D21 | **Pantalla:** en Pendientes, en las pestañas Báscula, Guía de salida y Montacargas, un botón **«Facturar en grupo»** en la barra de la lista abre el diálogo `InvoiceGroupIssueDialog`: «Día» (por omisión, el más antiguo con dos o más candidatas), «Facturar a» con tarjetas (`AppOptionCards`): Consumidor final (por omisión), Tercero registrado o Persona no registrada; la lista de las facturas de contado sin número de ese día (de C-F08M-02 con `category`, motivo y fecha, `all=true`), con casillas: vienen marcadas las que ya van a ese destinatario y se puede marcar o desmarcar cualquiera; el total de las marcadas; «N.º SIIGO»; y «Facturar {n} cobros · {total}». Al terminar, las filas salen de Pendientes y bajan los contadores | Hallazgo 6 («se hace por día») |
| D22 | **Cómo se ve:** en Facturas y Archivadas, el N.º SIIGO de una factura del grupo lleva un icono de grupo con la ayuda «Facturada en grupo: {n} cobros · {total}». La fila expandida y la página de la factura muestran el bloque «Factura en grupo»: número, día, destinatario, total y sus cobros (con enlace), con «Corregir N.º SIIGO» y «Deshacer grupo». Cobros por servicio muestra cada cobro con el número del grupo. Facturación anual (`GetBillingAnnualHandler.cs:24-58`) cuenta y lista **un renglón por grupo** (número, fecha, destinatario, servicio y el total del grupo), porque en SIIGO es una sola factura | D17 |

### Hallazgo 8 — Hoy / Ayer en Pendientes

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D23 | En Pendientes, pestañas Báscula, Guía de salida y Montacargas, la lista se agrupa por la fecha de la fila (`date`): **«Hoy»**, **«Ayer»** y, para los días anteriores, uno por día con su fecha, «Jueves 03/12/2026». Se prefiere un grupo por día a uno solo de «Anteriores» porque Facturación consolida por día (D21). Los grupos siguen el chip «Orden» (por omisión, el más antiguo primero, así que «Hoy» queda al final). Almacenamiento no cambia. Se usa el `groupBy` de `AppListDetail` con un ayudante nuevo de Facturación; el día en Colombia sale de la utilidad que hoy usa Notificaciones, que se mueve a `F/app/utils/colombia-date.ts` | Hallazgo 8 |

### Hallazgo 9 — Reporte de báscula y neto

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D24 | En el PDF del reporte de báscula, la columna «Cliente» pasa a **«Destinatario»** (la página ya lo dice) | Hallazgo 9 |
| D25 | **Neto efectivo**, una sola regla para los cuatro lugares de §1 (9 y 9 bis): el neto de un camión (entrada de depósito) es el que ya muestra el detalle del ciclo, su neto efectivo (`ManifestDeducedWeights`: dos pesajes, o el peso de mercancía con un solo pesaje); el de un ciclo sin entradas (Solo báscula, Salida) sale de `WeighingTotals.From(pesajes, completo, …)` (CHG-76: con un solo pesaje, ese peso). Lo usan el reporte diario de báscula (filas, «Peso Neto Total» de la página y del PDF), `InvoiceOperations` (Facturas, página de la factura y Cobros por servicio) y el detalle de Ingresos por agencia. Sin peso conocido, «—», y no suma | Hallazgo 9; F01 D21; DEC-057 D12 |

## 3. Contratos

| Código | Endpoint | Cambio | ¿Aditivo? |
| --- | --- | --- | --- |
| C-ACF-01 | `POST product` (`ProductController`) | Sin `sku`; la respuesta trae el asignado | No (el FE deja de mandarlo en la misma entrega) |
| C-ACF-02 | `GET billing/invoices/{weighbridge,exit-guides,forklift,storage}` | `scope=active\|archived` | Sí |
| C-ACF-03 | Fila de Báscula de Facturas y fila del reporte de cobros | `ticketConsecutive` (entero, nulo) | Sí |
| C-ACF-04 | `GET reports/service-charges` y su PDF | `rows` con `mode`, `creditTotal`, `cashTotal`, `grandTotal`, `totalsByMethod`; salen `blocks` | No |
| C-ACF-05 | `GET settings/exchange-rates/status` | Nuevo (D12) | Sí |
| C-ACF-06 a 08 | `POST`, `PUT …/number` y `DELETE billing/invoice-groups` | Nuevos (D18, D19) | Sí |
| C-ACF-09 | Detalle y filas de factura | `invoiceGroup` (id, número, día, cobros, total) o nulo | Sí |

Los nombres exactos de rutas y campos los fija BE siguiendo los vecinos (`BillingController`, `SettingsController`, `BillingReportsController`) y quedan en el reporte de cierre de cada fase.

## 4. Archivos

**BE-1 (reportes y neto: D7, D9, D10, D24, D25):**
- `B/Wms.Domain/Services/DocumentNumberFormat.cs` (`TryParseNumber`).
- `B/Wms.Application/Weighbridge/Common/Services/WeighingTotals.cs` o una regla nueva al lado (neto efectivo de D25), `DailyBillingReportBuilder.cs`, `DailyBillingPdfService.cs`, `B/Wms.Application/Weighbridge/Queries/GetDailyBillingReport/GetDailyBillingReportHandler.cs`.
- `B/Wms.Application/Billing/Common/Services/InvoiceOperations.cs`; la fila de Báscula de Facturas (`GetWeighbridgeInvoices`, C-ACF-03).
- `B/Wms.Application/Reports/Queries/GetCustomsAgencyEntryDetail/GetCustomsAgencyEntryDetailHandler.cs`.
- `B/Wms.Application/Reports/Common/DTOs/ServiceChargesDtos.cs`, `Queries/GetServiceCharges/*` (sale `ServiceChargesBlocks`, entra la regla de modo y totales), `Pdf/ServiceChargesPdfService.cs`.
- Pruebas: `Wms.Tests` (`TryParseNumber`, neto efectivo, totales de C-ACF-04, reporte diario) y `Wms.IntegrationTests` (reporte diario y de cobros con un pesaje único y con dos; Ingresos por agencia).

**BE-2 (SKU, archivadas y tasa: D1 a D3, D5, D11, D12):**
- `B/Wms.Domain/Enums/DocumentSequenceType.cs`, `DocumentNumberFormat.cs`, `B/Wms.Application/Common/Services/DocumentNumberGenerator.cs` (serie sin año).
- `B/Wms.Application/Products/Commands/CreateProduct/*`, `WeighbridgeProductResolver.cs`, `ImportPackingListCommandHandler.cs`.
- `B/Wms.Application/Billing/Common/Services/InvoiceTabs.cs` (alcance) y las cuatro consultas de pestaña.
- `B/Wms.Domain/Services/ExchangeRateStatusRules.cs` (nuevo), `B/Wms.Application/Settings/ExchangeRates/WeeklyExchangeRates.cs`, `B/Wms.Api/Controllers/v1/SettingsController.cs`.
- Pruebas: reglas de estado de la tasa y de la serie; las cuatro altas de producto que cambian; alcance de las pestañas; la de punta a punta de D11.

**BE-3 (grupos: D16 a D20, D22 del lado del API):**
- `B/Wms.Domain/Entities/Billing/InvoiceGroup.cs` (nuevo), `Invoice.cs`; `B/Wms.Infrastructure/Persistence/Configurations/Billing/*`; migración `AddInvoiceGroups`.
- `B/Wms.Application/Billing/Commands/InvoiceGroups/*` (nuevos), `AssignInvoiceNumberHandler.cs`, `IssueInvoiceHandler.cs`, `InvoiceGroupRules` (puro).
- Detalle y filas de factura (C-ACF-09); `GetBillingAnnualHandler.cs` y su PDF (un renglón por grupo).
- Pruebas: `InvoiceGroupRules`; integración de crear, corregir, deshacer, número repetido, anular un miembro, reporte anual y cobros.

**FE-1 (Facturas, Pendientes y reportes: D4 a D10, D23):**
- `F/app/pages/billing/invoices/index.vue` (alcance), página nueva `F/app/pages/billing/invoices/archived.vue`, `F/app/components/layout/menu-model.ts`, `F/app/features/billing/utils/invoice-table.ts`, `invoice-display.ts`, `invoice-export.ts`, contratos y simulados.
- `F/app/pages/billing/reports/service-charges.vue`, `ServiceChargesBlock.vue` (pasa a tabla única), `billing-report-export.ts`, contrato `billing-report.ts`.
- `OtherServicesPendingTab.vue` (`groupBy`), ayudante de grupo por día, `F/app/utils/colombia-date.ts`, `notification-display.ts`.

**FE-2 (SKU y tasa: D3, D13 a D15):**
- `F/app/pages/admin/products/index.vue`, `ProductQuickDialog.vue`, contratos de productos.
- `F/app/features/settings/components/ExchangeRateGuard.vue` (nuevo: franja y diálogo), su consulta, `F/app/layouts/default.vue`.

**FE-3 (grupos: D19, D21, D22):**
- `F/app/features/billing/components/InvoiceGroupIssueDialog.vue` (nuevo), `OtherServicesPendingTab.vue` (botón), fila expandida e `invoice-page` (bloque «Factura en grupo»), `InvoiceActionHost.vue` y `invoice-action-rules.ts` (acciones del grupo), contratos.

**I:** este plan, `D/planes/README.md`, `D/contexto/decisiones.md` (`DEC-103`), `D/contexto/estado.md`, casos de QA en §6.

## 5. Fases

| Fase | Qué | Criterio de salida |
| --- | --- | --- |
| BE-1 | D7, D9, D10, D24, D25 | `dotnet build` sin errores; pruebas de Billing, Reports y Weighbridge en verde; modelo sin cambios. **Cerrada** el 2026-12-07 (BE `aa19b730`, rama `ac/ajustes-capacitacion-facturacion`): `dotnet build` sin errores; `Wms.Tests` 3528 → 3556 y `Wms.IntegrationTests` 1198 → 1201, todo en verde; modelo sin cambios. Regla nueva `EffectiveNetWeights`; `ServiceChargesTable` reemplaza a `ServiceChargesBlocks`. Desvíos: un contado cuyo único pago se anuló va en «Valor crédito» (regla de I-08 (2), así el total por método cuadra con `cashTotal`); en `InvoiceOperations` el bruto y la tara también siguen la regla del pesaje único (CHG-76). Contratos en §9 |
| BE-2 | D1 a D3, D5, D11, D12 | Ídem, más Products, Settings y ForeignTrade; modelo sin cambios. **Cerrada** el 2026-12-07 (BE `f46a0d08`): `dotnet build` sin errores; `Wms.Tests` 3556 → 3600 y `Wms.IntegrationTests` 1201 → 1217, todo en verde; modelo sin cambios. D11 verificada sin cambio de código (`EntryWeekRateEndToEndTests`: factura con la tasa de la semana de ingreso; al corregir la fecha a otra semana, el Borrador se recalcula con la suya). Desvíos: C-ACF-05 suma `lastToDate` (para precargar «Desde», D15); sin ninguna tasa, `Expired` con `missingFrom` = hoy; la vista previa de la lista de empaque ya no consume números de la serie (el SKU se asigna al crear en firme). Contratos en §9 |
| BE-3 | D16 a D20, D22 (API) | Ídem; migración `AddInvoiceGroups` aplicada en `wmsdb` y `has-pending-model-changes` limpio. **Cerrada** el 2026-12-07 (BE `c867f2db`): `dotnet build` sin errores; `Wms.Tests` 3600 → 3623 y `Wms.IntegrationTests` 1217 → 1222, todo en verde; modelo sin cambios pendientes; migración `20261208020909_AddInvoiceGroups` aplicada en `wmsdb`. Desvíos: los tres cobros de báscula que reciben el N.º SIIGO al cobrar (`ProcessWeighingOnly`, `ProcessStorage` y `ProcessOutput` `PaymentHandler`) también validan contra los grupos (`InvoiceNumberGuard`); «Corregir N.º SIIGO» sobre un miembro responde 400 «Corrija el número desde el grupo.» (el API no expone acciones; FE-3 la oculta con `invoiceGroup`); agrupar no fija `invoiceDate` (el día es `chargeDate`); entran también las de contado en Pago parcial que Pendientes lista como «Pagada sin N.º SIIGO»; el anual omite un grupo con todas sus facturas anuladas. **Defecto previo encontrado, fuera de este plan:** un cobro de contado con IVA que no divide exacto (45.000 al 19 %) queda en Borrador con el pago completo, porque `InvoiceItem.Create` no redondea el total de la línea; Pendientes lo muestra como «Borrador a crédito» y no se puede agrupar. Contratos en §9 |
| FE-1 | D4 a D10, D23 (depende de BE-1 y BE-2) | Specs de Facturación, reportes y guardias en verde; `yarn typecheck` sin errores; `eslint` de lo tocado sin errores. **Cerrada** el 2026-12-07 (FE `f991d7b`, rama `ac/ajustes-capacitacion-facturacion` desde `develop` `2a3bbfb`): suite completa 1480 → 1502 pruebas (229 → 232 archivos) en verde; `yarn typecheck` 0 → 0; `eslint` de lo tocado 0 → 0. Facturas y Archivadas comparten `InvoiceTablePage.vue`; `ServiceChargesBlock.vue` pasa a `ServiceChargesTable.vue`; el día de Colombia, en `app/utils/colombia-date.ts`. Desvíos: `exportRowsToExcel` acepta varias filas de totales (en el Excel, «Total:» va en la columna «Valor contado»); un `?status=` mixto se queda en Facturas; con el orden «Mayor pendiente» Pendientes no agrupa por día; la lista ordena por `since` y agrupa por `date` (revisar en I que un día no salga partido). **Sin vista en el navegador** (el arranque del API pedía aprobación en la app): queda para I |
| FE-2 | D3, D13 a D15 (depende de BE-2) | Ídem, más productos, configuración y layout. **Cerrada** el 2026-12-07 (FE `dc55f19`): suite completa 1502 → 1530 pruebas (232 → 235 archivos) en verde; `yarn typecheck` 0 → 0; `eslint` de los 23 archivos tocados 0 → 0. `ExchangeRateGuard` en `app/layouts/default.vue`; el formulario de la tasa pasa a `features/settings` (`ExchangeRateFormFields`, `exchange-rate-form.ts`) y lo comparte la página; `AppCrudDialog` admite `closable` en falso. Pendiente para FE-3: «Desde» = `missingFrom` (enmienda de D15). **Sin vista en el navegador** (la sesión no podía agregar entradas a `.claude/launch.json`): QA-ACF-01, 07 y 08 quedan para I. El mensaje del commit quedó sin línea en blanco tras el asunto; no se reescribe |
| FE-3 | D19, D21, D22 (depende de BE-3) | Ídem. **Cerrada** el 2026-12-07 (FE `d4d8d97`): suite completa 1530 → 1561 pruebas (235 → 237 archivos) en verde; `yarn typecheck` 0 → 0; `eslint` de los 35 archivos tocados 0 → 0; `yarn build` con código 0. «Facturar en grupo» en Pendientes (`InvoiceGroupIssueDialog`), icono `InvoiceGroupIcon` en Facturas y Archivadas, bloque `InvoiceGroupBlock` en la fila expandida y en la página de la factura (corregir con `InvoiceGroupNumberDialog`, deshacer con motivo y confirmación), «Corregir N.º SIIGO» propio oculto en un miembro, anual con una fila por grupo y la columna «Cobros» en el Excel. Enmienda de D15 hecha en `ExchangeRateGuard`: «Desde» = `missingFrom` y «Hasta» = «Desde» + 6, sin pasar del día anterior a la siguiente tasa (lista con `fromDateFrom` y `pageSize: 1`; el formulario espera esa consulta). Notas: «Tercero registrado» usa la búsqueda general de terceros (`AppRecipientPicker`), no `InvoiceRecipientSelect`, que está atado a una factura; la preselección cuenta como consumidor final también a una persona no registrada con el NIT 222222222222; el total del bloque es `group.total` del API y las anuladas salen tachadas con «No suma»; `DELETE billing/invoice-groups/{id}` lleva `{reason}` en el cuerpo, así que `useApi.deleteFor` y `contractApi.deleteFor` aceptan un cuerpo opcional. **Sin vista en el navegador** (la aprobación para levantar el API por Remote Control no llegó): QA-ACF-10 a 12 quedan para I; no se crearon grupos en `wmsdb` |
| I | QA local en navegador, suite completa, docs y fusión | Casos de §6 en PASA; `dotnet test` completo; `yarn build`, `yarn test`, `yarn typecheck` y `yarn lint` (igual o menos errores que `develop`); fusión `--no-ff` a `develop` con tu aprobación. **Cerrada** el 2026-12-08. **Suite en la rama, antes de la corrección:** cifras iguales a las de BE-3 y FE-3. BE: `dotnet build` sin errores; `Wms.Tests` 3623 y `Wms.IntegrationTests` 1222 en verde; `has-pending-model-changes` limpio. FE: `yarn test` 237 archivos y 1561 pruebas en verde; `yarn typecheck` 0 errores; `yarn build` con código 0; `yarn lint` 57 errores y 150 avisos, igual que `develop` `2a3bbfb` (sin contar `.claude/worktrees/`, copias sin seguimiento de otras sesiones). **Navegador** (`wmsdb`, como Facturación): QA-ACF-10, 11 (número repetido, 409) y 12 (corregir y deshacer) en PASA; el grupo de prueba se deshizo y sus tres cobros conservan el destinatario del grupo, «Consumidor Final» (D19); la franja de D13 sale para Facturación. **Desvío (corrección de D23):** los días de Pendientes salían partidos y fuera de orden, porque la lista se ordenaba por `since` y se agrupaba por `date`. Ahora `sortField=date` ordena por el día y, dentro del día, por `since` (BE `4cbea0cf`), y «Más días» y «Más recientes» piden `date` (FE `95b00d7`); `since` no cambia. Verificado en el navegador: el 25/11 en un solo grupo, el 29/11 antes del 02/12 y «Más recientes» invierte los dos niveles. **Después de la corrección:** `Wms.Tests` 3623 y `Wms.IntegrationTests` 1223 (+1, el orden por día); `yarn test` 237 archivos y 1562 pruebas (+1); `yarn typecheck` 0; `eslint` de lo tocado 0; `yarn lint` 57 errores y 150 avisos. **Fusión** `--no-ff` en `develop` con la aprobación del usuario, sin conflictos: BE `a82dff3a`, FE `2e2944e`; la rama se conserva. Migración `AddInvoiceGroups` solo en `wmsdb`. **Pendientes:** el barrido de reportes (§8) y el defecto previo de BE-3 (`InvoiceItem.Create` no redondea), en `contexto/estado.md` §4 |

**Orquestación:** una sesión por fase. Dos carriles, uno por repo, una fase a la vez en cada uno: BE-1 → BE-2 → BE-3 y, cuando BE-2 cierra, FE-1 → FE-2 → FE-3 (FE-3 espera también a BE-3). I va al final. Las sesiones de fase no editan `docs/`: el orquestador verifica cada cierre y lo registra en este plan y en `planes/README.md`.

**Ramas:** `ac/ajustes-capacitacion-facturacion` desde `develop`, en BE y FE; los dos checkouts están limpios en `develop`, así que se trabaja en ellos. Commit al cerrar cada fase y push de la rama. Una fase por turno. La fusión en `develop` espera tu QA. Si llegan antes otros cambios a `develop` en los mismos archivos, la rama se actualiza desde `develop` antes de I.

## 6. QA (local, navegador)

| Caso | Pasos | Esperado |
| --- | --- | --- |
| QA-ACF-01 | Crear un producto en Configuración, en el alta rápida de CE, en báscula y con una lista de empaque | Ninguna pide SKU; cada uno sale con `PRD-` seguido del consecutivo; el SKU se puede corregir en la edición |
| QA-ACF-02 | Abrir Facturas y Archivadas | Facturas solo con Aprobada, Pago parcial y Vencida; Archivadas solo con Pagada y Anulada, con sus pestañas, filtros, exportar y fila expandible |
| QA-ACF-03 | Pestaña Báscula de Facturas y su Excel | «Tiquete» `2026T00021` y «Consecutivo» 21 en columnas separadas |
| QA-ACF-04 | Cobros por servicio de Báscula, un día con contado y crédito, en pantalla, PDF y Excel | Una sola tabla con las columnas de D9, «Totales:» con crédito y contado, «Total:» con la suma y la línea por método; neto con valor en los de pesaje único |
| QA-ACF-05 | Lo mismo en Guía de salida y Montacargas | Sus columnas de D9 y los mismos totales |
| QA-ACF-06 | Depósito en USD con ingreso en una semana anterior y tasas de las dos semanas; facturarlo hoy | La factura usa la tasa de la semana de ingreso; el panel muestra esa tasa |
| QA-ACF-07 | Dejar la última tasa terminando mañana y entrar como CE y como Facturación | La franja de D13; la X la oculta hasta el otro día; como solo Admin no sale |
| QA-ACF-08 | Dejar sin tasa el día de hoy y entrar como CE y como Facturación | El diálogo de D14 no se cierra; al registrar la tasa se cierra y la app sigue; «Cerrar sesión» funciona |
| QA-ACF-09 | Pendientes › Báscula con cobros de hoy, ayer y de días anteriores | Grupos «Hoy», «Ayer» y uno por día anterior, en el orden del chip |
| QA-ACF-10 | «Facturar en grupo» con 9 cobros a consumidor final de un día y uno al conductor | Un grupo con un N.º SIIGO para los 9 y la suma de sus valores; el del conductor queda en Pendientes y se factura aparte; el reporte de cobros muestra los 9 con el mismo número |
| QA-ACF-11 | Intentar agrupar cobros de dos días, de otro servicio, uno a crédito o con un número ya usado | Mensaje de D16 o 409 de D18, sin cambios |
| QA-ACF-12 | Corregir el número del grupo y luego deshacerlo; anular un cobro de otro grupo | El número cambia en todos con motivo; al deshacer vuelven a Pendientes; la anulada deja de sumar al total del grupo; Facturación anual muestra un renglón por grupo |
| QA-ACF-13 | Reporte de báscula del día (página y PDF) con pesajes únicos, de dos pesajes, Solo báscula y Salida | Columna «Destinatario»; neto en cada fila con peso conocido; «Peso Neto Total» igual a su suma |

## 7. Riesgos

- **Diálogo que bloquea (D14):** si nadie tiene la tasa a primera hora, CE y Facturación no trabajan hasta registrarla. Por eso el aviso previo de D13 sale dos días antes, el diálogo ofrece «Cerrar sesión» y Admin no se bloquea. Si hace falta más margen, el número de días de D12 es una constante.
- **N.º SIIGO repetido entre facturas (D20):** el índice filtrado deja que solo las del mismo grupo compartan número; cualquier otro camino que asigne número debe validar contra los grupos. Se buscan todos con `grep` de `InvoiceNumber` en los comandos de BE-3.
- **Contratos no aditivos (C-ACF-01 y C-ACF-04):** el FE y el API de esta rama van juntos; un frontend viejo contra el API nuevo rompe el alta de productos y la página de cobros. El despliegue final lleva los dos.
- **Neto (D25):** cambia lo que muestran Facturas, Cobros por servicio e Ingresos por agencia en los cobros de pesaje único (de «—» a un valor). Es la corrección, pero conviene cotejar un día real en QA-ACF-04 y 13.
- **SKU (D2):** un SKU escrito a mano con forma `PRD-` hace saltar la serie; no hay choque, solo un hueco.

## 8. Fuera de este plan

- **Hallazgo 10, barrido de reportes (P4):** va en un análisis propio, `D/analisis/analisis-barrido-reportes-legacy-v2-AAAA-MM-DD.md`. Parte del mapeo de la paridad (`D/planes/sprints-anteriores/paridad-legacy/plan-backend-paridad-legacy.md` §C.5) y de los 15 reportes del menú; corre cada uno sobre datos migrados y de la fase 2, busca columnas vacías por cambios del modelo (como D25) y compara con lo que mostraba el legacy, sin copiar datos reales al informe. Su resultado es la lista de defectos y brechas, y después, su plan de corrección. El defecto del neto de §1 (9 bis) ya queda corregido aquí.

## 9. Contratos fijados en las fases

**BE-1** (BE `aa19b730`):

JSON en camelCase y enums como texto (`JsonStringEnumConverter`).

### C-ACF-03 (aditivo) — `ticketConsecutive`

- `GET billing/invoices/weighbridge`: cada fila (`WeighbridgeInvoiceRowDto`) trae `ticketConsecutive` (entero o `null`), al lado de `ticketNumber`.
- `GET reports/service-charges` (Báscula): cada fila de `rows` trae `ticketConsecutive`.
- Regla: `DocumentNumberFormat.TryParseNumber(Ticket, ticketNumber)` → la parte numérica (`2026T00021` → `21`); otro formato → `null` (el FE muestra «—»).

```json
{ "ticketNumber": "2026T00021", "ticketConsecutive": 21, "netWeightKg": 13700 }
```

### C-ACF-04 (no aditivo) — `GET reports/service-charges` y `…/pdf`

Sale `blocks` (y `ServiceChargeBlockKind`). Entra:

```json
{
  "service": "Bascula",
  "from": "2026-12-07",
  "to": "2026-12-07",
  "generatedAt": "2026-12-07T15:00:00-05:00",
  "rows": [
    {
      "chargedAt": "2026-12-07T08:10:00-05:00",
      "invoiceNumber": "FE-1234",
      "fiscalNumberNotApplicable": false,
      "recipientName": "Consumidor Final",
      "mode": "Cash",
      "paymentMethod": "Cash",
      "vehiclePlate": "ABC123",
      "total": 45000,
      "ticketNumber": "2026T00021",
      "ticketConsecutive": 21,
      "modalityName": "Importación",
      "driverName": "Conductor QA",
      "netWeightKg": 13700,
      "guideNumber": null,
      "exitNumber": null,
      "vehicleTypeLabel": null,
      "hours": null,
      "subTotal": null,
      "taxAmount": null
    }
  ],
  "creditTotal": 45000,
  "cashTotal": 90000,
  "grandTotal": 135000,
  "totalsByMethod": [
    { "method": "Cash", "label": "Efectivo", "total": 45000 },
    { "method": "BankTransfer", "label": "Transferencia", "total": 45000 }
  ]
}
```

- `mode`: `Cash` → el `total` va en «Valor contado» y `paymentMethod` en «Método»; `Credit` → en «Valor crédito», con `paymentMethod: null` («—»).
- `Cash` = operación de contado (`ServicePaymentMode.Immediate`) **con un pago efectivo**; un contado cuyo único pago se anuló (Borrador, I-08 (2)) va como `Credit`.
- Filas en orden de `chargedAt`; anuladas fuera. `grandTotal = creditTotal + cashTotal`. `totalsByMethod` solo suma el contado.
- Guía: `deposits`, `documents`, `merchandise` (se omiten fuera de la guía). Montacargas: `subTotal`, `taxAmount` (la columna «IVA» es `taxAmount`), `hours`, `vehicleTypeLabel`; el uso sin factura trae `fiscalNumberNotApplicable: true` («No aplica»).
- PDF: columnas de D9 por servicio, filas «Totales:» (crédito, contado) y «Total:» (suma), y debajo la línea «Efectivo $ … · Transferencia $ …».

### D25 — Neto efectivo

`netWeightKg` (filas de Facturas › Báscula, `operation` del detalle de la factura, cobros) y `netWeight`/`totalNetWeight` del reporte diario usan `EffectiveNetWeights`: camión = neto efectivo del detalle del ciclo (dos pesajes o la mercancía con un pesaje); ciclo sin entradas = `WeighingTotals.From(pesajes, completo, …)`. Sin peso → `null`, y no suma.

**BE-2** (BE `f46a0d08`):

Rama `ac/ajustes-capacitacion-facturacion` de `Backend/wms-api`. JSON en camelCase, enums como texto, fechas `DateOnly` como `"yyyy-MM-dd"`. Respuestas envueltas en `ApiResponse` (`{ "data": … }`) como siempre.

### C-ACF-01 (no aditivo) — `POST product`

Cuerpo: `name` (obligatorio, ≥ 3), `description`, `packaging`, `packagingTypeId`. **Sin `sku`**: si llega, se ignora (no da 400). 201 con el `ProductDto`; `sku` es el asignado de la serie `PRD-00001` (5 dígitos; 6 o más al pasar de 99.999). 409 solo por nombre repetido («Ya existe un producto con el nombre '…'.»). La edición `PATCH product/{id}` sigue aceptando `sku` con su unicidad (409 «Ya existe un producto con el SKU '…'.»).

```json
{
  "id": "0b8f6a8e-6f0e-4a5e-9d55-0f3f7b1c2a11",
  "name": "Cebolla roja",
  "sku": "PRD-00012",
  "description": null,
  "packaging": null,
  "packagingTypeId": null,
  "packagingTypeName": null,
  "isActive": true,
  "createdFromWeighbridge": false,
  "createdAt": "2026-12-07T15:00:00+00:00",
  "updatedAt": null
}
```

Toast de D3: «Producto creado con el SKU {data.sku}.». El producto rápido de báscula (`POST weighbridge/products`), el de la descripción libre y el de la lista de empaque también salen con `PRD-…` (antes `BAS-…` y el código).

### C-ACF-02 (aditivo) — `scope` en `GET billing/invoices/{weighbridge,exit-guides,forklift,storage}`

- `scope=active` → Aprobada, Pago parcial, Vencida (Facturas y su vista con panel).
- `scope=archived` → Pagada, Anulada (Archivadas).
- Sin `scope` → todas menos Borrador, como hoy.
- `status` filtra dentro del alcance (`scope=active&status=Paid` → vacío). Sin distinguir mayúsculas.
- Otro valor → 400 «El valor «x» no es válido para scope: use active o archived.».
- Filas y paginación sin cambios.

### C-ACF-05 (nuevo) — `GET settings/exchange-rates/status`

Política `ExchangeRateAccess` (Admin, Comercio Exterior, Facturación); los demás roles reciben 403, así que el FE solo lo consulta para esos tres. Campos:

- `today`: hoy en Colombia.
- `status`: `Ok` | `ExpiringSoon` | `Expired` (regla `ExchangeRateStatusRules`).
- `currentRate`: la tasa que cubre hoy (`id`, `fromDate`, `toDate`, `rate`) o `null`.
- `missingFrom`: primer día sin tasa. `Expired` → el día siguiente a la última tasa anterior a hoy, o hoy si no hay ninguna anterior; `ExpiringSoon` → `currentRate.toDate + 1`; `Ok` → `null`.
- `lastToDate`: el último «hasta» registrado (puede ser futuro), o `null` sin tasas. D15 precarga «Desde» = `lastToDate + 1` (sin tasas: hoy) y «Hasta» = «Desde» + 6.

Textos: D13 «La tasa de cambio vence el {currentRate.toDate}…»; D14 «…está vencida desde el {missingFrom}…».

`Ok`:
```json
{
  "today": "2026-12-07",
  "status": "Ok",
  "currentRate": { "id": "6c1e…", "fromDate": "2026-12-07", "toDate": "2026-12-13", "rate": 4050.00 },
  "missingFrom": null,
  "lastToDate": "2026-12-13"
}
```

`ExpiringSoon` (la de hoy termina hoy o mañana y ninguna cubre el día siguiente):
```json
{
  "today": "2026-12-07",
  "status": "ExpiringSoon",
  "currentRate": { "id": "6c1e…", "fromDate": "2026-12-02", "toDate": "2026-12-08", "rate": 4050.00 },
  "missingFrom": "2026-12-09",
  "lastToDate": "2026-12-08"
}
```

`Expired` (ninguna cubre hoy; también sin ninguna registrada, con `missingFrom` = hoy y `lastToDate` = null):
```json
{
  "today": "2026-12-07",
  "status": "Expired",
  "currentRate": null,
  "missingFrom": "2026-12-01",
  "lastToDate": "2026-11-30"
}
```

**BE-3** (BE `c867f2db`):

Rama `ac/ajustes-capacitacion-facturacion` de `Backend/wms-api`. JSON en camelCase, enums como texto, `DateOnly` como `"yyyy-MM-dd"`, respuestas en `ApiResponse` (`{ "data": … }`), errores como ProblemDetails (`description`). Política `BillingAccess` (la de `BillingController`). Migración `AddInvoiceGroups`.

### C-ACF-06 — `POST billing/invoice-groups`

Cuerpo (el destinatario como «Facturar»: exactamente uno; el consumidor final va como persona no registrada con `Consumidor Final` / `Nit` / `222222222222`):

```json
{
  "invoiceIds": ["9b0d…", "3c4e…"],
  "invoiceNumber": "FE-2041",
  "recipient": { "unregisteredRecipient": { "name": "Consumidor Final", "idType": "Nit", "idNumber": "222222222222" } }
}
```

o `"recipient": { "customerId": "6f1a…" }`.

200 con `InvoiceGroupDto`:

```json
{
  "id": "a1f3…",
  "invoiceNumber": "FE-2041",
  "service": "Bascula",
  "chargeDate": "2026-12-07",
  "chargeCount": 2,
  "total": 95200.00,
  "recipient": { "kind": "FinalConsumer", "customerId": null, "name": "Consumidor Final", "idNumber": "222222222222" },
  "createdAt": "2026-12-07T21:14:21.58+00:00",
  "createdById": "0c2d…",
  "createdByName": "Facturación QA",
  "charges": [
    { "invoiceId": "9b0d…", "reference": "2026T00021", "referenceDetail": "ABC123", "chargedAt": "2026-12-07T13:10:00+00:00", "status": "Paid", "total": 47600.00 },
    { "invoiceId": "3c4e…", "reference": "2026T00022", "referenceDetail": "XYZ987", "chargedAt": "2026-12-07T14:02:00+00:00", "status": "Paid", "total": 47600.00 }
  ]
}
```

- `service`: `Bascula` | `GuiaSalida` | `Montacargas`. `chargeDate`: el `date` de la fila de Pendientes (día de la operación en Colombia).
- `reference`/`referenceDetail`: los de Pendientes (tiquete y placa; guía y placa; placa y tipo de vehículo). Sin pesaje aún, `reference` es nulo.
- `charges`: todas las facturas, también las anuladas (`status: "Cancelled"`, no suman); `chargeCount` y `total` solo las no anuladas.
- 400 (en este orden): «Seleccione dos o más cobros para facturar en grupo.» · «Un cobro está repetido en la selección.» · «El cobro {ref} ya está en otro grupo.» · «Solo se agrupan cobros de contado pagados sin N.º SIIGO: el cobro {ref} no lo es.» · «Los cobros deben ser del mismo servicio.» · «Los cobros deben ser del mismo día.» (`{ref}` = referencia o «seleccionado» si no tiene). Sin destinatario: «Seleccione a quién se factura.» (error de validación).
- 404 si una factura no existe. 409 «Ya existe una factura con el número 'FE-2041'.» si lo tiene otra factura u otro grupo.
- Efecto: cada factura toma el número y el destinatario; líneas, pagos, estado, aprobación y `invoiceDate` no cambian. Salen de Pendientes.

### C-ACF-07 — `PUT billing/invoice-groups/{id}/number`

```json
{ "invoiceNumber": "FE-2042", "reason": "Número digitado mal en SIIGO" }
```

200 con `InvoiceGroupDto` (el número nuevo; cambia en todas sus facturas, también las anuladas). 400 «El número nuevo es igual al actual.» · «Digite el motivo, de 10 a 500 caracteres.» 404 si no existe. 409 «Ya existe una factura con el número '…'.».

### C-ACF-08 — `DELETE billing/invoice-groups/{id}` (motivo en el cuerpo)

```json
{ "reason": "Se agruparon cobros de otro cliente" }
```

200:

```json
{ "releasedInvoiceIds": ["9b0d…", "3c4e…"] }
```

400 «Digite el motivo, de 10 a 500 caracteres.»; 404 si no existe. Las facturas quedan sin número y vuelven a «Pagada sin N.º SIIGO» en Pendientes, con el destinatario del grupo. El grupo se borra y queda en `audit_logs` (Create y Delete con el motivo).

### C-ACF-09 — `invoiceGroup`

Filas de `GET billing/invoices/{weighbridge,exit-guides,forklift,storage}` (`InvoiceGroupSummaryDto` o `null`):

```json
"invoiceGroup": { "id": "a1f3…", "invoiceNumber": "FE-2041", "service": "Bascula", "chargeDate": "2026-12-07", "chargeCount": 9, "total": 428400.00 }
```

Detalle `GET billing/invoices/{id}`: `invoiceGroup` = el `InvoiceGroupDto` completo de C-ACF-06, o `null`.

- `PATCH billing/invoices/{id}/number` en una factura del grupo → 400 «Corrija el número desde el grupo.» (el API no expone acciones: FE-3 oculta «Corregir N.º SIIGO» si `invoiceGroup != null`).

### D22 — Facturación anual

`GET reports/billing-annual` (y su PDF): un renglón por grupo. Cada `invoices[]` del mes trae dos campos nuevos: `invoiceGroupId` (nulo en las sueltas) y `chargeCount` (1 en las sueltas). En el renglón del grupo: `invoiceNumber` del grupo, `effectiveDate` = `chargeDate`, `billedTo` = destinatario del grupo, `serviceCategory` = servicio, `total` = suma de las no anuladas, `invoiceId` = la primera no anulada (para el enlace). Un grupo con todas sus facturas anuladas no sale.

Cobros por servicio (`reports/service-charges`) no cambia: cada cobro trae el número del grupo en `invoiceNumber`.
