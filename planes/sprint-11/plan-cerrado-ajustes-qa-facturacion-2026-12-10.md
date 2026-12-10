# Plan cerrado — Ajustes de la QA de Facturación (pestaña «Consolidadas», rediseños de Facturación y ajustes de Tarifas)

> **Fecha:** 10 de diciembre de 2026. **Estado:** Cerrado con las respuestas del usuario del 2026-12-10 (§9: P1 = B, «Volver al general»; P2 = A, «Solo en Consolidadas»); **aprobado el 2026-12-10** («Sí, lánzalas»): cada fase corre en su propia sesión (Opus 5.5, esfuerzo alto), lanzada por la sesión orquestadora, que registra aquí el cierre de cada fase. Notas de cierre de las fases: `code_workspace/.orquestacion/ajustes-qa-facturacion/` (fuera de git).
>
> **Origen:** los 9 ajustes que el usuario pidió el 2026-12-10, en su QA local de la rama `ac/ajustes-demo-facturacion`, antes de fusionarla en `develop`:
>
> 1. «Consolidadas»: pestaña para las facturas agrupadas de varios servicios, en Facturas, Archivadas y Pagos.
> 2. Rediseño de los filtros de `/billing`.
> 3. Rediseño de los modales «Facturar» y «Facturar en grupo».
> 4. Rediseño de la fila expandida en Facturas y Archivadas.
> 5. Fuera la «Vista con panel» de Facturas: solo queda la tabla.
> 6. «Convertir "Facturar a" generales» es confuso: «si no hay otra forma», volver al general configurable en el alta del cliente.
> 7. Los pasos de los modales van debajo del título, no a la derecha, donde se confunden con el botón de cerrar.
> 8. En el reajuste anual sobra «Marcar todos (N)» si la casilla de la tabla marca todo.
> 9. Rediseño de «Guardar como modelo» en todo modal de tarifa.
>
> **Diseños:** artefacto «Facturación WMS · propuesta» (`https://claude.ai/artifact/FruSTGwHfKUVpqxZrmjrBJ`), con estos tableros:
>
> | Ajuste | Página | Tableros |
> | --- | --- | --- |
> | 2 | 1 | `Main.dc.html` y `FiltrosPopover.dc.html` |
> | 3 | 1 | `FacturarModal.dc.html`, `GrupoModal.dc.html` y `FacturarAlmacenamiento.dc.html` |
> | 4 | 2 | `Artboard-jegf.dc.html` |
> | 9 | 3 | `Artboard-0hpy.dc.html` y `TarifaModeloActivo.dc.html` |
>
> Cada fase los lee con `read_file` del servidor de artefactos (slug `7857b3da-bb5c-45c2-ab91-f332c2e29aa9`). Se toman su disposición y sus textos, con los componentes, tokens y fuentes de la app (PrimeVue, paleta de `DEC-090`, `contexto/patrones-de-interfaz.md`), no con los hex del artefacto. Ningún rediseño cambia campos, reglas ni validaciones.
>
> **Base:** BE `a58ddc14`, FE `89d011e` y docs `5a5a90c`. Los dos repos de código están limpios, en la rama `ac/ajustes-demo-facturacion`.
> **Rama:** la misma, `ac/ajustes-demo-facturacion`. Este plan sigue sobre ella y la fusión en `develop` sigue esperando la aprobación del usuario.
> **Migración:** ninguna.
> **Rutas:** `B/` = `Backend/wms-api/`, `F/` = `Frontend/wms/`, `D/` = `docs/`.
> **Cambia respecto del plan anterior (`planes/sprint-11/plan-cerrado-ajustes-demo-facturacion-2026-12-10.md`):**
> - D7 y D10: la factura o el grupo de varios servicios ya no sale en la pestaña de cada servicio.
> - D22 y D23: vuelve el «Facturar a (general)» configurable y sale la conversión (P1 = B). Esto revierte, en ese punto, la enmienda a `DEC-084` y AF-123 que hizo `DEC-109`.
> - D25: sale «Marcar todos».
> - D27: el bloque «Modelo de tarifa» cambia de forma.
> - D29 y PI-32: los pasos van debajo del título.

## 1. Estado actual (con su fuente)

| Ajuste | Hoy | Fuente |
| --- | --- | --- |
| 1 | Las pestañas de Facturas y Archivadas son cuatro y cada una tiene su endpoint: `GET /billing/invoices/weighbridge\|exit-guides\|forklift\|storage`. Una factura sale en la pestaña de **cada** servicio del que tenga una línea. El grupo de contado sale una vez por pestaña, con la factura miembro de esa pestaña y el total del grupo. Los contadores vienen de `GET /billing/invoices/receivable-counts` y ya no suman el total de facturas. Pagos filtra por `serviceCategory`, también por línea. El grupo mixto nunca lleva el ícono «Varios servicios» en su fila, y Pagos descarta `services` en su esquema Zod | `B/Wms.Application/Billing/Common/Services/InvoiceTabs.cs:30-85`; los cuatro handlers `B/Wms.Application/Billing/Queries/Get*Invoices/`; `GetReceivableCountsQuery.cs:27-43`; `GetPayments/GetPaymentsHandler.cs:103-125`; `F/app/features/billing/components/invoice-table/InvoiceTablePage.vue:206-225`; `F/app/features/billing/utils/invoice-display.ts:13-22`; `F/app/pages/billing/payments/index.vue:41-53`; `F/app/features/billing/contracts/payment.ts:25-42` |
| 2 | `PendingListFilters` pone en una fila la búsqueda, Motivo, Fecha, Modalidad, Cliente, Facturar a, Orden, el conteo y «Limpiar». «Facturar en grupo» va en el `#toolbarEnd` de la pestaña y «Exportar» es el botón propio de `AppListDetail`. Los filtros no van en la URL | `F/app/features/billing/components/PendingListFilters.vue:100-126`; `usePendingListState.ts`; `OtherServicesPendingTab.vue:112-129`; `F/app/components/app/AppListDetail.vue:342-343` |
| 3 | Un solo `InvoiceIssueDialog` (612 líneas, `large`) sirve para crédito, contado y almacenamiento, en una columna con pie. `InvoiceGroupIssueDialog` (341 líneas) pone el N.º SIIGO arriba | `F/app/features/billing/components/InvoiceIssueDialog.vue:361-513`; `InvoiceGroupIssueDialog.vue:157-284` |
| 4 | `InvoiceTableExpansion` (540 líneas) muestra arriba las retenciones como etiquetas y el «Cliente del depósito», luego `InvoiceGroupBlock` si hay grupo, un bloque abierto por operación y los pagos | `F/app/features/billing/components/invoice-table/InvoiceTableExpansion.vue:169-470` |
| 5 | «Vista con panel» lleva a la ruta `/billing/invoices/panel` (no está en el menú ni guarda preferencia). Su código es exclusivo y además no pinta las facturas de varios servicios (un solo bloque) | `InvoiceTablePage.vue:226-236`; `F/app/pages/billing/invoices/panel.vue`; `InvoicePanel.vue:164` |
| 6 | El botón (solo Admin) abre una vista previa y aplica `POST billing/configurations/general-bill-to/convert`. El general ya no se ve ni se edita, pero **sigue rigiendo**: `BillToResolver` usa excepción → general → cliente. Staging aún tiene sus generales sin convertir (59 clientes al cargar). La importación de una plantilla vieja crea las excepciones, pero no vacía un general guardado | `F/app/pages/rates/agreements/index.vue:165-168, 270-279, 326`; `F/app/features/rates/components/GeneralBillToConversionDialog.vue`; `B/Wms.Application/Billing/Commands/ConvertGeneralBillTo/`; `B/Wms.Application/Billing/Common/Services/BillToResolver.cs:13-22`; `AgreementImportService.cs:622-673, 715-766`; §9 BE-3, desvío 4, del plan anterior |
| 7 | `AppDialogSteps` va en el slot `headerEnd` de `AppCrudDialog`, con `ml-auto`, justo a la izquierda de la X de PrimeVue. El título del encabezado propio no tiene `id`, así que `aria-labelledby` apunta a un elemento que no existe | `F/app/components/app/AppCrudDialog.vue:181-192`; `AppDialogSteps.vue`; lo usan `AddCustomerDialog`, `BulkTariffDialog` y `TariffBulkAdjustmentDialog` |
| 8 | `BulkTariffCustomerPicker` (compartido por «Reajuste anual» y «Aplicar tarifa a varios») tiene el botón «Marcar todos (N)» / «Marcar los N del filtro», que trae **todos** los del filtro. La casilla del encabezado solo marca la página de 10. Ninguno de los dos tiene prueba | `F/app/features/rates/components/BulkTariffCustomerPicker.vue:76-95, 126-137, 160-163` |
| 9 | En `TariffFormBody`, «Modelo de tarifa» es el paso 3 opcional, con el interruptor y «Nombre del modelo» (deshabilitado si está apagado) en una fila. «Partir de un modelo» ya está al inicio de «Cómo se cobra». El formulario se usa en «Agregar/Editar tarifa» del cliente, en la tarifa base y en «Aplicar tarifa a varios». En modo modelo el bloque no sale | `F/app/features/rates/components/TariffFormBody.vue:356-482`; `TariffForm.vue:238`; `CustomerTariffsBlock.vue:206`; `F/app/pages/rates/services/index.vue:506`; `BulkTariffDialog.vue:355` |

## 2. Decisiones

### Ajuste 1 — Pestaña «Consolidadas»

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D1 | **Consolidada** es: (a) la factura con líneas de **más de un servicio**, que puede ser la unida al facturar o la consolidada vieja con línea de guía; o (b) el grupo de contado con servicio «Varios» (`InvoiceGroup.Service` nulo). La consolidada vieja de solo almacenamiento (varios depósitos) y el grupo de un solo servicio siguen en su pestaña | Ajuste 1 («con diferentes servicios») |
| D2 | La consolidada sale **solo** en «Consolidadas» y deja las pestañas de sus servicios. Cada factura se cuenta una vez. Los reportes no cambian: siguen por línea (D8 del plan anterior) | Ajuste 1; P2 |
| D3 | «Consolidadas» es la quinta pestaña, al final, en Facturas y en Archivadas, con su contador en Facturas. **Columnas:** N.º SIIGO con el ícono «Varios servicios», «Creada» y «Vence», Servicios (una etiqueta por servicio), Referencias (una línea por operación: «Depósito …», «Guía …», «Tiquete …», «Montacargas …»), Destinatario, Valor y saldo, Estado, Acciones. **Filtros:** los comunes de las otras pestañas (búsqueda, estado, vencimiento, fecha de la factura y cliente). El grupo es una fila con el total del grupo, como hoy. La fila expandida es la de D11 | Ajuste 1 |
| D4 | **Pagos** gana la pestaña «Consolidadas» (`serviceCategory=Consolidada`) con los pagos de las consolidadas. Las pestañas de servicio las excluyen. El esquema de la fila declara `services` | Ajuste 1 |
| D5 | **Backend:** una regla reutilizable en `InvoiceTabs` (p. ej. `MultiService`, sin chocar con `Invoice.IsConsolidated`) traducible a SQL. La usan el endpoint nuevo, los cuatro handlers de servicio (que la excluyen), `receivable-counts` y `GetPayments`. El resumen de `InvoiceTabs.cs:12-17` se corrige. Sin migración: si la regla no se puede traducir sin una columna nueva, la fase se detiene y lo reporta | D1 a D4 |

### Ajuste 2 — Filtros de Pendientes (`/billing`)

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D6 | **Barra.** La búsqueda (flexible, hasta unos 40 rem) y el botón «Filtros», que lleva un contador de filtros activos, van en una fila. **Popover.** Motivo, Fecha, Modalidad, Cliente y «Facturar a» pasan a un popover (PrimeVue `Popover`). Lleva «Limpiar todo» en el encabezado y «Cancelar» y «Aplicar» al pie: los cambios rigen al «Aplicar». **Chips.** Debajo de la barra, «Filtrando por» muestra un chip por filtro activo («Nombre: valor», con ✕) y el botón «Limpiar filtros». **Orden** pasa a la cabecera de la lista, como botón «Orden: Más días» con menú. **Botones.** «Facturar en grupo» (solo en Báscula, Guía y Montacargas, como hoy) y «Exportar» suben a la fila de pestañas, a la derecha. **Conteo.** «Mostrando n de N» va al pie de la lista. La búsqueda sigue en vivo (300 ms) y los filtros siguen fuera de la URL | Ajuste 2; `Main.dc.html`, `FiltrosPopover.dc.html` |
| D7 | El popover y los chips son un componente reutilizable de `F/app/components/app/`. PI-32 anota que Pendientes usa la barra con popover. Las demás listas con panel no cambian (§8) | PI-32 |

### Ajuste 3 — Modales «Facturar» y «Facturar en grupo»

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D8 | `InvoiceIssueDialog` (crédito, contado y almacenamiento) toma `FacturarModal` y `FacturarAlmacenamiento`, a **dos columnas**: la principal y un lateral de unos 21 rem.<br>**Encabezado:** «Facturar» con la etiqueta del servicio y la fecha del cobro. En almacenamiento lleva el depósito, la modalidad y el período.<br>**Columna principal:**<ul><li>«¿A quién se factura?» con sus tarjetas de hoy. Almacenamiento lleva solo «Destinatario».</li><li>El tercero y la fecha de la factura van en una fila. El NIT y el plazo van bajo el tercero; «Vence el …» va bajo la fecha.</li><li>Las secciones «Líneas», «Incluir otros cobros del cliente», «Retenciones» y «Detalle» llevan su ícono, título y contador fuera de la tarjeta, y su acción a la derecha («Seleccionar todos», «Agregar retención»).</li><li>El aviso de $ 0 va dentro de «Líneas».</li></ul>**Lateral:**<ul><li>Subtotal, IVA, «Total factura», Retenciones y «Saldo por cobrar».</li><li>El N.º SIIGO, con la regla de hoy: en la no fiscal, deshabilitado con «No aplica».</li><li>«Facturar $ X» y «Cancelar». El diálogo ya no tiene pie.</li><li>Observaciones, debajo.</li></ul>La venta de contado pagada conserva sus líneas de solo lectura y su aviso. Por debajo de unos 64 rem, el lateral pasa debajo. Se conservan los `data-testid` | Ajuste 3 |
| D9 | `InvoiceGroupIssueDialog` toma `GrupoModal`. Subtítulo: «Cobros de contado pagados sin N.º SIIGO». Tres partes:<ol><li>«Facturar a», con las tarjetas y el aviso de hoy.</li><li>«Cobros»: una sección con encabezado y la ayuda «Vienen marcados los que ya van a este destinatario.». Adentro van los filtros (Día, Servicio y Destinatario) y la tabla con la casilla del encabezado.</li><li>Un pie fijo: «N.º SIIGO» a la izquierda (sale de arriba); a la derecha, «n cobros marcados» y el total, «Cancelar» y «Facturar n cobros · $ X».</li></ol> | Ajuste 3 |

### Ajuste 4 — Fila expandida de Facturas y Archivadas

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D10 | `InvoiceTableExpansion` toma `Artboard-jegf`, en este orden:<ol><li>**«Servicios»**, con su contador. Cada operación es una tarjeta plegable. Su encabezado lleva el ícono, el servicio y lo básico:<ul><li>Almacenamiento: depósito, documento comercial, período, kilos ingresados y número de entradas.</li><li>Guía: N.º de guía, depósito y mercancía con cantidad.</li><li>Báscula: tiquete, placa y peso neto.</li><li>Montacargas: placa, horas, fecha y hora.</li></ul>El cuerpo es el bloque de hoy, con sus tablas.</li><li>**«Pagos»**, a todo el ancho, con «Pagado» y «Pendiente» al pie.</li><li>Al final, la franja **«Retenciones»**: cada una con su % y su valor, y el total. A la derecha va «Cliente del depósito». La nota del artefacto la llama «de encabezado», pero el tablero la pone al final: rige el tablero.</li></ol>`InvoiceGroupBlock` se queda antes de «Servicios», con el mismo estilo de tarjeta | Ajuste 4 |
| D11 | Con **varios** servicios, las tarjetas vienen cerradas. Con **uno**, viene abierta, para no sumar un clic en el caso común. Rige en todas las pestañas, «Consolidadas» incluida | Ajuste 4 |

### Ajuste 5 — Sin «Vista con panel»

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D12 | Salen el botón «Vista con panel» y la ruta `/billing/invoices/panel`, con el código que solo usa ella: `F/app/pages/billing/invoices/panel.vue`, `InvoicePanel.vue`, `InvoiceListRow.vue`, `InvoiceListFilters.vue`, `useInvoiceTab` / `invoiceKeys.list` y lo exclusivo de `F/app/features/billing/utils/invoice-list.ts` (lista en §4). También salen sus specs y las menciones en `layout-fit.spec.ts` y `list-pattern-routes.ts`. Antes de borrar, se confirma con `grep`. Sin redirección: la ruta no estaba en el menú | Ajuste 5 |

### Ajuste 6 — Vuelve el «Facturar a (general)» (P1 = B)

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D13 | **Vuelve el general configurable, como en `develop`.** El «Facturar a (general)» vuelve a:<ul><li>el paso 2 de «Agregar cliente», con su placeholder «El mismo cliente», «+» (`StakeholderQuickDialog`, rol Cliente) y el texto del paso 3: «Sin «Facturar a», la factura va al general o, si no hay, al cliente»;</li><li>«Ciclo y pago» y el drawer;</li><li>la columna, el filtro y la exportación de «Clientes y acuerdos».</li></ul>El orden de `BillToResolver` no cambia: excepción del importador, luego el general, luego el cliente. En `CustomerImportersTable`, el placeholder del «Facturar a» vacío dice «El general: {nombre}» si hay general y «El cliente» si no. Los depósitos de inspección vuelven a ir al general | P1 = B («Volver al general») |
| D14 | **Backend.**<ul><li>El `PUT` de la configuración y el alta atómica (`C-ADF-08`) vuelven a aceptar `billToStakeholderId`, validado como en `develop` (que exista y esté activo).</li><li>La lectura de la configuración y la lista de clientes vuelven a llevar `billTo`, con el filtro `billToName`.</li><li>El `PUT` sigue sin tocar la preferencia retirada (D12 del plan anterior).</li><li>Como el `PUT` reemplaza la configuración, todo guardado del FE reenvía el general actual, también al guardar una excepción de importador (`upsertFromConfiguration`, como en `develop`).</li><li>La plantilla de acuerdos vuelve a llevar «NIT del Facturar a» en «Clientes», y la importación lo guarda como general, ya sin convertirlo en excepciones.</li><li>«Preferencia» no vuelve.</li></ul> | P1 = B |
| D15 | **Sale la conversión.** Salen el botón, `GeneralBillToConversionDialog` y sus consultas, http, contrato y spec (FE), y el endpoint `C-ADF-10`, la carpeta `ConvertGeneralBillTo`, `ClearGeneralBillTo` (si queda sin uso) y `GeneralBillToConversionTests` (BE). En staging no hay nada que convertir: sus generales vuelven a verse y a editarse. Los dos clientes que la fase I anterior convirtió en `wmsdb` (local) quedan sin general y con sus excepciones; son datos de prueba | P1 = B |

### Ajustes 7 a 9 — Modales de Tarifas

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D16 | `AppDialogSteps` va **debajo del título** (y del subtítulo), alineado a la izquierda, dentro del encabezado. El slot `headerEnd` de `AppCrudDialog` pasa a `headerBottom`, y lo usan los tres modales. El título del encabezado propio gana un `id` para `aria-labelledby`. PI-32 cambia «a la derecha del título» por «debajo del título» | Ajuste 7 |
| D17 | Sale «Marcar todos (N)» / «Marcar los N del filtro» de `BulkTariffCustomerPicker`, y con él la prop `markAll`. La **casilla del encabezado** marca o desmarca todos los clientes del filtro, en todas las páginas, que es lo que hacía el botón. Está marcada cuando todos lo están. Su nombre accesible lo dice, y se mantienen el tope de 200 y su mensaje. Rige en «Reajuste anual» y en «Aplicar tarifa a varios», que comparten el selector | Ajuste 8 |
| D18 | En `TariffFormBody`, «Modelo de tarifa» deja de ser el paso 3 y queda **al final de «Cómo se cobra»**, después de Papelería e IVA, como un recuadro:<ul><li>**Apagado:** borde punteado, ícono, «Modelo de tarifa», la etiqueta «Opcional», ⓘ, «Guardar como modelo» y el interruptor a la derecha.</li><li>**Encendido:** el recuadro con borde y fondo del primario claro, y aparece «Nombre del modelo» con el nombre propuesto de hoy. Ya no queda un campo deshabilitado.</li></ul>«Partir de un modelo» sigue al inicio de «Cómo se cobra». Rige en todo modal con el formulario: «Agregar/Editar tarifa» del cliente, la tarifa base y «Aplicar tarifa a varios». En modo modelo no sale, como hoy. Validaciones y guardado sin cambio | Ajuste 9 |

## 3. Contratos

| N.º | Contrato | Tipo | Fase |
| --- | --- | --- | --- |
| C-AQ-01 | `GET /billing/invoices/consolidated`: los mismos parámetros que las otras pestañas (`scope`, estado, vencimiento, fechas, búsqueda, cliente, página y orden). La fila extiende la base con `services[]` y `references[]` (`{ service, label }` por operación) | Nuevo | BE-1 |
| C-AQ-02 | `GET /billing/invoices/receivable-counts` suma `consolidated` | Compatible | BE-1 |
| C-AQ-03 | Las cuatro pestañas de servicio excluyen las consolidadas (D2) | Cambio de comportamiento | BE-1 |
| C-AQ-04 | `GET /billing/payments?serviceCategory=Consolidada`: nuevo valor; las otras categorías excluyen los pagos de consolidadas | Compatible | BE-1 |
| C-AQ-05 | El `PUT` de la configuración (`C-ADF-09`), el alta atómica (`C-ADF-08`), la lectura de la configuración, la lista de clientes (con `billToName`) y la plantilla (`C-ADF-14`) vuelven a llevar el general, como en `develop` (D14). Sale `C-ADF-10` (D15) | Cambio de comportamiento | BE-1 |

## 4. Archivos

**BE (BE-1):**
- `B/Wms.Application/Billing/Common/Services/InvoiceTabs.cs`, más un handler nuevo `B/Wms.Application/Billing/Queries/GetConsolidatedInvoices/`. Toca los cuatro `Get*InvoicesQuery.cs`, `GetReceivableCounts/GetReceivableCountsQuery.cs`, `GetPayments/GetPaymentsHandler.cs` y `InvoiceTabDtos.cs`.
- `B/Wms.Api/Controllers/v1/BillingController.cs`, en la ruta nueva.
- **General (D14 y D15):**
  - `BillingController.cs` (`UpsertBillingConfigurationRequest` y la acción de la conversión, que sale);
  - `B/Wms.Application/Billing/Commands/UpsertBillingConfiguration/` (comando, handler y validador);
  - `Billing/Common/DTOs/BillingConfigurationDto.cs` y `Billing/Common/Services/BillingConfigurationReader.cs`;
  - `B/Wms.Application/Agreements/Queries/GetRatesCustomers/` (DTO, consulta y handler);
  - `RatesCustomersController.cs` y `Agreements/Commands/CreateRatesCustomer/`;
  - `Agreements/Import/AgreementTemplateLayout.cs`, `AgreementTemplateWorkbook.cs`, `AgreementImportRules.cs` y `AgreementImportService.cs` (`ConvertGeneralBillToAsync` sale);
  - `Billing/Commands/ConvertGeneralBillTo/` (sale) y `StakeholderBillingConfiguration.ClearGeneralBillTo` (sale si queda sin uso).
- La versión de `develop` de cada archivo es la referencia (`git diff develop...HEAD`).
- **Pruebas:**
  - `B/Wms.IntegrationTests/Billing/InvoiceMergeTests.cs:365-451` (cambia `MixedInvoice_ShowsInTheTabOfEachService…`);
  - `InvoiceGroupTests.cs` (el grupo mixto en las listas);
  - `F08/PaymentsListTests.cs`;
  - las del general: `BillingConfigurationTests.cs`, `RatesCustomersTests.cs`, `RatesCustomerCreateTests.cs`, `AgreementImportTests.cs`, `AgreementImportRulesTests.cs`, `AgreementTemplateWorkbookTests.cs` y `BillToInvoiceTests.cs` (vuelve a sembrar con el `PUT`);
  - `GeneralBillToConversionTests.cs` sale.

**FE-1:**
- **Pestañas:** `F/app/features/billing/components/invoice-table/InvoiceTablePage.vue`, `InvoiceTableExpansion.vue`, `F/app/features/billing/utils/invoice-display.ts` (`INVOICE_TABS`), `invoice-table.ts`, `invoice-list.ts` (`RECEIVABLE_COUNT_KEYS`).
- **Consultas y contratos:** `F/app/features/billing/composables/invoice.queries.ts`, `services/invoice.http.ts`, `contracts/invoice.ts`, `contracts/payment.ts`, `F/app/pages/billing/payments/index.vue`.
- **Grupo y bloques:** `InvoiceGroupBlock.vue`, `DepositTableBlock` (si cambia).
- **Se borran:** `F/app/pages/billing/invoices/panel.vue`, `InvoicePanel.vue`, `InvoiceListRow.vue`, `InvoiceListFilters.vue`, y en `invoice-list.ts`: `InvoiceDue`, `INVOICE_DUE_OPTIONS`, `InvoiceOrder`, `INVOICE_ORDER_OPTIONS`, `invoiceOrderSort`, `INVOICE_SEARCH_PLACEHOLDERS/HELP`, `invoiceRowReference`, `InvoiceListFilters`, `emptyInvoiceListFilters`, `hasInvoiceListFilters`, `INVOICE_DATE_PARAMS`, `INVOICE_CUSTOMER_PARAM` e `invoiceListQuery`. También lo que quede sin uso en `search-match.ts`.
- **Specs:** `F/test/components/billing/invoices-archived-page.spec.ts`, `invoice-table-expansion.spec.ts`, `payments-page.spec.ts`, `invoices-list-page.spec.ts` (sale), `F/test/unit/billing/invoice-list.spec.ts`, `invoice-table.spec.ts`, `layout-fit.spec.ts`, `F/test/unit/guards/list-pattern-routes.ts`, `F/test/fixtures/billing/invoice.mock.ts` (`ofCategory` y conteos).

**FE-2:**
- **Pendientes:** `F/app/pages/billing/index.vue`, `F/app/features/billing/components/PendingListFilters.vue`, `OtherServicesPendingTab.vue`, `PendingDepositsTab.vue`, `composables/usePendingListState.ts`, `F/app/components/app/AppListDetail.vue` (para sacar «Exportar» a la fila de pestañas), y un componente nuevo de popover y chips en `F/app/components/app/`.
- **Modales:** `InvoiceIssueDialog.vue`, `InvoiceIssueLinesTable.vue`, `InvoiceMergeSection.vue`, `InvoiceWithholdingsEditor.vue`, `InvoiceGroupIssueDialog.vue`.
- **Specs:** `F/test/components/billing/pending-page.spec.ts`, `invoice-issue-dialog.spec.ts`, `invoice-issue-merge.spec.ts`, `invoice-group.spec.ts`.

**FE-3:**
- **Componentes:** `F/app/pages/rates/agreements/index.vue`, `F/app/features/rates/components/GeneralBillToConversionDialog.vue` (sale), `customer-agreement.queries.ts`, `.http.ts`, `.source.ts` y `contracts/customer-agreement.ts`, `F/app/components/app/AppCrudDialog.vue`, `AppDialogSteps.vue`, `AddCustomerDialog.vue`, `BulkTariffDialog.vue`, `TariffBulkAdjustmentDialog.vue`, `BulkTariffCustomerPicker.vue`, `TariffFormBody.vue`.
- **General:** `BillingConfigurationFields.vue`, `BillingConfigurationDialog.vue`, `CustomerBillingDrawer.vue`, `utils/billing-configuration.ts`, `contracts/billing-configuration.ts` y `CustomerImportersTable.vue`.
- **Specs:** `GeneralBillToConversionDialog.spec.ts`, `AddCustomerDialog.spec.ts`, `BulkTariffDialog.spec.ts`, `TariffBulkAdjustmentDialog.spec.ts`, `F/test/unit/components/AppDialogSteps.spec.ts`, `AppCrudDialog-escape.spec.ts`, `TariffForm.spec.ts`, y una spec nueva de la casilla del encabezado del selector.

**Docs (fase I):**
- `D/contexto/patrones-de-interfaz.md` (PI-32), `D/contexto/decisiones.md` (`DEC-110`, y las enmiendas a `DEC-109`, `DEC-084`, D7, D10, D22, D23, D25, D27 y D29).
- `D/contexto/estado.md`, `D/planes/README.md` y el informe de QA.

## 5. Fases

Cada fase corre en su propia sesión (Opus 5.5, esfuerzo alto), en orden, sobre la misma rama. Cada una corre las pruebas acotadas de lo que toca; la suite completa va en la fase I. Al cerrar, hace commit y push, y deja su nota en `code_workspace/.orquestacion/ajustes-qa-facturacion/`.

| Fase | Alcance | Depende de | Cierre |
| --- | --- | --- | --- |
| BE-1 | D1 a D5, D14 y la parte BE de D15 | — | **Cerrada el 2026-12-10** (BE `4a1608a4`, sin migración). Pruebas acotadas en verde: `Wms.Tests` 119 + 5 (nueva `ConsolidatedTabRulesTests`); `IntegrationTests` 85 de 86 en el primer lote y 64 de 64 en el segundo, ya con la QA036 corregida. Contratos en §10 |
| FE-1 | Facturas, Archivadas y Pagos: D3, D4, D10, D11 y D12 | BE-1 | **Cerrada el 2026-12-10** (FE `c71392a`; 28 archivos y 285 tests de specs acotadas en verde, lint de lo tocado limpio, `yarn typecheck` en 0). Sin revisión en el navegador; queda para la fase I. Detalle en §10 |
| FE-2 | Pendientes y modales: D6 a D9 | FE-1 | **Cerrada el 2026-12-10** (FE `64e1e88`). Specs acotadas: 22 archivos y 178 tests en verde. `yarn typecheck` en 0 y lint de lo tocado limpio. Revisada en el navegador a 1440 y 820 px, sin emitir facturas. Detalle en §10 |
| FE-3 | Tarifas: D13, la parte FE de D15, D16, D17 y D18 | FE-2 | **Cerrada el 2026-12-10** (FE `029498a`). Specs acotadas: 10 archivos y 64 tests; barrido de Tarifas y guardias: 39 archivos y 223 tests. `yarn typecheck` en 0 y lint de lo tocado limpio. Revisada en el navegador sin guardar. Detalle en §10 |
| I | Compuertas completas (`D/procesos/flujo-de-trabajo-agentes.md` §5), QA-AQ-01 a 15 en el navegador, documentos (`DEC-110`) y la fusión de toda la rama en `develop`, solo con la aprobación del usuario | FE-3 | **Cerrada, salvo la fusión, el 2026-12-10** (BE `c983427f`, FE `2151570` y `7ec12a5`). Compuertas completas en verde: `Wms.Tests` 3847, `IntegrationTests` 1281, sin cambios de modelo, `yarn test` 1704, `typecheck` 0, `build` correcto, lint 44 errores (igual). QA-AQ-01 a 15 en PASA. `DEF-F11-037` y `DEF-F11-038` corregidos. Informe `planes/sprint-11/informe-qa-ajustes-qa-facturacion-2026-12-10.md`. La fusión espera la aprobación del usuario. Detalle en §10 |

## 6. QA (local, navegador)

Los datos se preparan con la app o con la API, **nunca con SQL a mano** (la fase I anterior lo hizo; no se repite).

| N.º | Caso |
| --- | --- |
| QA-AQ-01 | Una factura unida (almacenamiento, guía y montacargas) sale solo en «Consolidadas» de Facturas, con su contador, y ya no sale en Almacenamiento |
| QA-AQ-02 | Un grupo de contado mixto sale una vez en «Consolidadas» (Facturas o Archivadas, según su estado), con el total del grupo. Uno de un solo servicio sigue en su pestaña |
| QA-AQ-03 | Pagos: el pago de una consolidada sale en «Consolidadas» y no en las otras pestañas |
| QA-AQ-04 | Pendientes, el recorrido de filtros:<ol><li>Abrir «Filtros», cambiar dos filtros y «Aplicar».</li><li>Ver los dos chips y el contador del botón.</li><li>Quitar un chip; luego «Limpiar filtros».</li><li>En el popover, «Cancelar» no cambia nada.</li></ol> |
| QA-AQ-05 | Pendientes, el resto de la barra:<ul><li>«Orden» en la cabecera de la lista.</li><li>«Facturar en grupo» y «Exportar» en la fila de pestañas («Facturar en grupo» no sale en Almacenamiento).</li><li>«Mostrando n de N» al pie.</li></ul> |
| QA-AQ-06 | «Facturar» a crédito de báscula, uniendo una guía y con retenciones: la disposición en dos columnas, los totales del lateral, y la factura que se emite |
| QA-AQ-07 | «Facturar» de almacenamiento: con valor y en $ 0 (con el aviso dentro de «Líneas»). El N.º SIIGO sigue la regla de hoy |
| QA-AQ-08 | «Facturar» de una venta de contado pagada: líneas de solo lectura y su aviso |
| QA-AQ-09 | «Facturar en grupo»: 1, 2 y 3, el pie fijo con el total y la casilla del encabezado. Facturar un grupo mixto |
| QA-AQ-10 | Fila expandida de una consolidada (tarjetas cerradas que se abren) y de una de un servicio (abierta). «Pagos» y la franja de «Retenciones» con el «Cliente del depósito» |
| QA-AQ-11 | Facturas ya no ofrece «Vista con panel». La ruta `/billing/invoices/panel` no existe |
| QA-AQ-12 | «Clientes y acuerdos» sin el botón de conversión. El general en el alta (con «+»), en «Ciclo y pago», en el drawer y en la lista (columna, filtro y exportación). Guardar una excepción de importador no borra el general. Una factura de almacenamiento va a la excepción del importador si la hay, si no al general, si no al cliente. La plantilla generada trae «NIT del Facturar a» y la importación lo guarda |
| QA-AQ-13 | Los pasos van debajo del título en «Agregar cliente», «Aplicar tarifa a varios» y «Reajuste anual». Escape cierra solo el modal de arriba |
| QA-AQ-14 | En «Reajuste anual» y en «Aplicar tarifa a varios», la casilla del encabezado:<ul><li>marca todos los del filtro (más de una página) y los desmarca;</li><li>sin filtro y con más de 200, muestra el mensaje y deja «Continuar» deshabilitado.</li></ul>No queda el botón «Marcar todos» |
| QA-AQ-15 | «Modelo de tarifa», apagado y encendido, en tres modales: «Agregar tarifa» del cliente, la tarifa base y «Aplicar tarifa a varios». Guardar como modelo crea el modelo; un nombre repetido lleva al campo |

## 7. Riesgos

- **D2 cambia una regla recién aprobada (D7).** Si P2 = B, la pestaña solo agrupa: las consolidadas siguen además en sus servicios. Las pruebas de D7 cambian en cualquier caso.
- **La regla «más de un servicio» en SQL.** Se compone de las reglas por línea que ya existen. D5 detiene la fase si hace falta una columna.
- **`InvoiceIssueDialog` es grande y lo cubren tres specs.** El rediseño mueve marcado, no lógica. Se conservan los `data-testid` y `invoice-issue-math.ts` no cambia.
- **El general y el `PUT`.** El `PUT` reemplaza la configuración: cada guardado del FE tiene que reenviar el general, o se borra (D14). Lo cubre una prueba de integración: guardar una excepción conserva el general.

## 8. Fuera de este plan

- La barra con popover en las otras listas con panel.
- El rediseño de la página de la factura (`/billing/invoices/[id]`).
- El despliegue a staging y la primera etiqueta `v1.0.0-rc.1`.

## 9. Preguntas

Respondidas por el usuario el 2026-12-10:

- **P1 (ajuste 6).** Se le explicó que el botón hace una limpieza de una sola vez: copia el general de cada cliente a sus importadores como excepción y lo vacía, porque el general ya no se veía pero seguía rigiendo. Opciones: A, quitar el botón y correr la limpieza en cada despliegue (recomendada); B, volver al general configurable. **Respuesta: B, «Volver al general»** (D13 a D15).
- **P2 (ajuste 1).** ¿La factura de varios servicios sale solo en «Consolidadas» o también en la pestaña de cada servicio? **Respuesta: «Solo en Consolidadas»** (D2).

## 10. Contratos fijados en las fases

### BE-1 (BE `4a1608a4`, 2026-12-10)

**C-AQ-01 — `GET /api/v1/billing/invoices/consolidated`.**
- **Parámetros:** los mismos de las otras pestañas: `invoiceNumber`, `recipient`, `status`, `due`, `scope`, `search`, `customer`, `invoiceDateFrom`, `invoiceDateTo`, `pageIndex`, `pageSize`, `all`, `sortField` y `sortOrder`.
- **Fila:** una por N.º SIIGO (el grupo, con su total), con la base de las pestañas más:
  - `services[]`: `Bascula`, `Montacargas`, `GuiaSalida` o `Almacenamiento`;
  - `references[]`: `{ service, label }`, con `label` «Tiquete n.º», «Montacargas placa» (o la fecha, si no hay placa), «Guía n.º» o «Depósito n.º».
- **Grupo:** `services` y `references` son la unión de sus miembros no anulados.
- **Búsqueda:** tiquete, placa, guía y depósito.

**C-AQ-02.** `receivable-counts` devuelve `{ weighbridge, exitGuides, forklift, storage, consolidated }`. Las cuatro de servicio excluyen las consolidadas, igual que sus listas (C-AQ-03).

**C-AQ-04.** `GET /api/v1/billing/payments?serviceCategory=Consolidada`:
- el valor no distingue mayúsculas y se combina con otros por coma;
- un valor desconocido da 400;
- las demás categorías excluyen las consolidadas;
- el `serviceCategory` de cada pago no cambia.

**C-AQ-05.**
- **Configuración:** `GET billing/configurations/{id}` trae `billTo: { id, name, idNumber }`, siempre el efectivo (el mismo cliente si no hay general).
- **`PUT` y alta atómica:** aceptan `billToStakeholderId`, con las validaciones de `develop`: 404 si no existe; 400 si está inactivo y es distinto del cliente; si es el mismo cliente, se guarda null.
- **Lista de clientes:** `agreements/rates/customers` trae `billTo | null` y el filtro `billToName`.
- **Plantilla:** «Clientes» vuelve a tener «NIT del Facturar a» (5 columnas). Vacía o igual al cliente, se guarda sin general.
- **Conversión:** salió `POST billing/configurations/general-bill-to/convert`.

**Desvíos aceptados:**
1. La unión de servicios y referencias en el grupo, y la búsqueda de «Consolidadas» (descritas arriba).
2. Un montacargas sin placa se referencia por su fecha de inicio.
3. `Consolidada` se interpreta en `InvoiceTabs` sin sumar un valor al enum `InvoiceServiceCategory`.
4. Las pruebas de Pagos con `Consolidada` quedaron en `InvoiceGroupTests`.
5. `AgreementImportService.CustomerContentAsync` volvió a incluir `BillToStakeholder`, como en `develop`, para exportar el general en la plantilla.

### FE-1 (FE `c71392a`, 2026-12-10)

**Qué quedó.**
- **«Consolidadas»** va al final en Facturas y Archivadas, con su contador en Facturas, y lee `GET /billing/invoices/consolidated`.
  - Columnas: N.º con «Varios servicios», creación y vencimiento, un `Tag` por servicio, una referencia por línea, destinatario, valor y saldo, estado y acciones. El Excel tiene sus propias columnas.
  - Filtros: la búsqueda en el detalle y el cliente, sin modalidad.
- **Pagos** tiene «Consolidadas» (`serviceCategory=Consolidada`), y la fila de pago lleva el ícono «Varios servicios».
- **La fila expandida**, de arriba abajo: el grupo, «Servicios» (con `InvoiceServiceCard.vue` plegable), «Pagos» y la franja de retenciones con el cliente del depósito.
- **La vista con panel** salió: `panel.vue`, `InvoicePanel.vue`, `InvoiceListRow.vue`, `InvoiceListFilters.vue`, su spec y el código que solo usaba ella.

**Desvíos aceptados.**
1. `INVOICE_PAGE_TABS` (tipo `InvoicePageTab`) en lugar de cambiar `INVOICE_TABS`, porque Pendientes usa ese y no tiene cola de consolidadas.
2. La miga y «Volver» de la página de una consolidada llevan a «Consolidadas» (`invoicePageTabOf`).
3. La compuerta de `DEC-096` es `yarn typecheck`: `vue-tsc --noEmit` desde la raíz no comprueba nada, porque el `tsconfig` raíz solo tiene referencias.
4. La pestaña usa el ícono `pi pi-th-large`.
5. Testids: sale `invoice-expansion-header` y su contenido pasa a `invoice-expansion-withholdings`. Hay testids nuevos para la pestaña, las referencias y las tarjetas.
6. Las tarjetas plegadas usan `v-show`.

### FE-2 (FE `64e1e88`, 2026-12-10)

**Qué quedó.**
- **Pendientes:** la búsqueda y «Filtros» van en una fila.
  - El popover reúsable `app/components/app/AppFilterPopover.vue` (tipos en `app/types/app-filter-popover.ts`) lleva «Limpiar todo», «Cancelar» y «Aplicar».
  - Los chips de «Filtrando por» van con «Limpiar filtros».
  - «Orden: …» está en la cabecera de la lista y «Mostrando n de N» al pie.
- **«Facturar»:** a dos columnas, con `InvoiceIssueSection` y el lateral de totales, N.º SIIGO, botón y Observaciones. El lateral baja por debajo de 64 rem de ventana.
- **«Facturar en grupo»:** en tres partes, con el pie fijo.

**Desvíos aceptados.**
1. `AppListDetail` no cambió: «Exportar» y «Facturar en grupo» ya iban en la fila de pestañas.
2. El encabezado de «Facturar» no lleva el `Tag` del servicio: la referencia del subtítulo ya lo nombra.
3. «Incluir otros cobros» pasa después de «Líneas», como en el tablero.
4. Cliente y «Facturar a» se aplican con «Aplicar», sin la espera de 300 ms.
5. `AppCrudDialog` gana la prop `footer` (por omisión `true`) y pasa `close` al slot. `AppRecipientPicker` gana los slots opcionales `afterMode` y `beside`.
6. Los chips de `AppFilterChip` ya no salen en Pendientes y salen `pending-result-count` y `pending-clear`; hay testids nuevos.
7. Se registró una tasa de cambio de prueba en la base local para que el modal de tasa vencida no bloqueara `/billing`.

**Defecto previo, para la fase I.** En «Facturar en grupo», la segunda apertura en la misma visita deja «0 cobros marcados». `watch(visible)` vacía `selectedIds` y la preselección no vuelve a correr porque su clave no cambia. Arreglo sugerido: al abrir, `selectedIds = preselectedGroupIds(rows, target)`.

### FE-3 (FE `029498a`, 2026-12-10)

**Qué quedó.**
- **Vuelve el general:**
  - contratos con `billTo` y `billToStakeholderId`, y el filtro `billToName`;
  - `generalBillToOf(config)` trata como «sin general» el `billTo` igual al cliente;
  - `upsertFromConfiguration` reenvía el general en todo guardado, también en el de una excepción;
  - el campo, con «El mismo cliente» y «+», en «Agregar cliente» (paso 2) y en «Editar ciclo y pago»;
  - el drawer;
  - en la lista, la columna con su filtro y su exportación;
  - «El general: {nombre}» o «El cliente» en `CustomerImportersTable`.

  Salió la conversión completa (botón, diálogo, consultas, http, contrato y spec).
- **Los pasos** van en el slot `headerBottom` de `AppCrudDialog`, debajo del título. El título lleva el `id` de `aria-labelledby` y la X queda arriba.
- **La casilla del encabezado** de `BulkTariffCustomerPicker` marca todo el filtro. Salen el botón y `markAll`, y hay una spec nueva.
- **«Modelo de tarifa»** es un recuadro al final de «Cómo se cobra».

**Desvíos aceptados.**
1. «n importadores con otro pagador» vuelve bajo la columna «Facturar a», como en `develop`.
2. El general vacío del formulario es `null`, no el id del cliente, para que se vea el placeholder.
3. `billTo` del detalle es `.nullable()` por tolerancia.
4. «Cómo se cobra» se marca hecha solo si el nombre del modelo es válido.
5. Testids: `bulk-tariff-check-page` pasa a `bulk-tariff-check-all`; salen `bulk-tariff-mark-filter`; entra `app-crud-dialog-header-bottom`.
6. Con «Solo marcados», la casilla actúa sobre los marcados de la búsqueda.

**Sin probar en el navegador, para la fase I:**
- guardar una excepción con un general puesto;
- el alta completa con general;
- la plantilla.

### Fase I (BE `c983427f`, FE `2151570` y `7ec12a5`, 2026-12-10)

**Qué quedó.**
- **Compuertas completas en verde** sobre el código final. La cifra de lint excluye `.claude/worktrees/`. `vue-tsc --noEmit` desde la raíz no comprueba nada: la compuerta de `DEC-096` es `yarn typecheck`.
- **QA-AQ-01 a 15 en PASA** en el navegador local, con datos preparados por la app o por la API.
- **Dos defectos corregidos:**
  - `DEF-F11-037`: «Facturar en grupo» vuelve a marcar los cobros del destinatario al abrirse otra vez;
  - `DEF-F11-038`: «Consolidadas» toma el tiquete de la entrada del depósito, en las referencias y en la búsqueda.
- **Specs del tope de 200** en «Aplicar tarifa a varios» y «Reajuste anual».
- **Documentos:** `DEC-110`, PI-32, el estado y el runbook de despliegue, ya sin la conversión.

**Desvíos aceptados.**
1. En QA-AQ-12, el general y el cliente como destinatarios de la factura de almacenamiento no se vieron con un depósito nuevo: el destinatario se fija al crear el borrador. Los cubre `BillToInvoiceTests`; la excepción sí se vio con datos.
2. Se corrigieron la nota a los operarios, la guía de pruebas y el runbook de despliegue, que nombraban la conversión o decían que no había general.

**Fusión propuesta** (no ejecutada; en cada repo):

```bash
git checkout develop && git pull --ff-only origin develop && git merge --no-ff ac/ajustes-demo-facturacion -m "Fusiona ac/ajustes-demo-facturacion: ajustes de la demo a Facturación y de su QA (DEC-109, DEC-110)" && git push origin develop
```
