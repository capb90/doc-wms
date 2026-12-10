# Plan cerrado — Ajustes de la QA de Facturación (pestaña «Consolidadas», rediseños de Facturación y ajustes de Tarifas)

> **Fecha:** 10 de diciembre de 2026. **Estado:** Borrador, pendiente de las preguntas P1 y P2 (§9) y de la aprobación del usuario.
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
> - D23: la conversión deja de ser un botón (si P1 = A) o sale (si P1 = B).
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
| D2 | **(P2 = A, recomendada)** La consolidada sale **solo** en «Consolidadas» y deja las pestañas de sus servicios. Cada factura se cuenta una vez. Los reportes no cambian: siguen por línea (D8 del plan anterior) | Ajuste 1; P2 |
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

### Ajuste 6 — «Convertir "Facturar a" generales» (según P1)

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D13 | **Opción A (recomendada): sale el botón y sigue sin general.** Salen el botón, `GeneralBillToConversionDialog` y sus partes del FE (consultas, http, contrato y spec). La conversión se hace **una vez por ambiente**, como paso del despliegue, con el endpoint de Admin que ya existe (`C-ADF-10`): primero la vista previa (`dryRun=true`), luego aplicar, con la aprobación del usuario. `D/procesos/despliegue-staging.md` suma el paso. La importación de una plantilla vieja, además de crear las excepciones, **vacía el general** guardado de ese cliente, de modo que no vuelva ninguno. El resultado: el cliente es el «Facturar a» por omisión, y la excepción va en cada importador o exportador, como decidió P6 | Ajuste 6 («si no hay otra forma»); P6 del plan anterior |
| D13-B | **Opción B: vuelve el general configurable, como en `develop`.** Vuelven:<ul><li>«Facturar a (general)» en el alta, en «Ciclo y pago», en el drawer y en la columna, el filtro y la exportación de la lista;</li><li>`billToStakeholderId` en el `PUT` y en el alta atómica, validado. Todo `PUT` del FE reenvía el general actual, también al guardar una excepción, porque el `PUT` reemplaza la configuración;</li><li>la columna «NIT del Facturar a» de la plantilla, que fija el general.</li></ul>Salen la conversión (FE y BE) y su prueba. Las excepciones por importador siguen encima del general. Los depósitos de inspección vuelven a ir al general | Ajuste 6 |

### Ajustes 7 a 9 — Modales de Tarifas

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D14 | `AppDialogSteps` va **debajo del título** (y del subtítulo), alineado a la izquierda, dentro del encabezado. El slot `headerEnd` de `AppCrudDialog` pasa a `headerBottom`, y lo usan los tres modales. El título del encabezado propio gana un `id` para `aria-labelledby`. PI-32 cambia «a la derecha del título» por «debajo del título» | Ajuste 7 |
| D15 | Sale «Marcar todos (N)» / «Marcar los N del filtro» de `BulkTariffCustomerPicker`, y con él la prop `markAll`. La **casilla del encabezado** marca o desmarca todos los clientes del filtro, en todas las páginas, que es lo que hacía el botón. Está marcada cuando todos lo están. Su nombre accesible lo dice, y se mantienen el tope de 200 y su mensaje. Rige en «Reajuste anual» y en «Aplicar tarifa a varios», que comparten el selector | Ajuste 8 |
| D16 | En `TariffFormBody`, «Modelo de tarifa» deja de ser el paso 3 y queda **al final de «Cómo se cobra»**, después de Papelería e IVA, como un recuadro:<ul><li>**Apagado:** borde punteado, ícono, «Modelo de tarifa», la etiqueta «Opcional», ⓘ, «Guardar como modelo» y el interruptor a la derecha.</li><li>**Encendido:** el recuadro con borde y fondo del primario claro, y aparece «Nombre del modelo» con el nombre propuesto de hoy. Ya no queda un campo deshabilitado.</li></ul>«Partir de un modelo» sigue al inicio de «Cómo se cobra». Rige en todo modal con el formulario: «Agregar/Editar tarifa» del cliente, la tarifa base y «Aplicar tarifa a varios». En modo modelo no sale, como hoy. Validaciones y guardado sin cambio | Ajuste 9 |

## 3. Contratos

| N.º | Contrato | Tipo | Fase |
| --- | --- | --- | --- |
| C-AQ-01 | `GET /billing/invoices/consolidated`: los mismos parámetros que las otras pestañas (`scope`, estado, vencimiento, fechas, búsqueda, cliente, página y orden). La fila extiende la base con `services[]` y `references[]` (`{ service, label }` por operación) | Nuevo | BE-1 |
| C-AQ-02 | `GET /billing/invoices/receivable-counts` suma `consolidated` | Compatible | BE-1 |
| C-AQ-03 | Las cuatro pestañas de servicio excluyen las consolidadas (D2) | Cambio de comportamiento | BE-1 |
| C-AQ-04 | `GET /billing/payments?serviceCategory=Consolidada`: nuevo valor; las otras categorías excluyen los pagos de consolidadas | Compatible | BE-1 |
| C-AQ-05 | Opción A: la importación de una plantilla vieja con «NIT del Facturar a» vacía el general del cliente. `C-ADF-10` sigue igual. Opción B: `PUT` de configuración, alta atómica, lecturas y plantilla vuelven a llevar el general, y sale `C-ADF-10` | Cambio de comportamiento | BE-1 |

## 4. Archivos

**BE (BE-1):**
- `B/Wms.Application/Billing/Common/Services/InvoiceTabs.cs`, más un handler nuevo `B/Wms.Application/Billing/Queries/GetConsolidatedInvoices/`. Toca los cuatro `Get*InvoicesQuery.cs`, `GetReceivableCounts/GetReceivableCountsQuery.cs`, `GetPayments/GetPaymentsHandler.cs` y `InvoiceTabDtos.cs`.
- `B/Wms.Api/Controllers/v1/BillingController.cs`, en la ruta nueva.
- **A:** `B/Wms.Application/Agreements/Import/AgreementImportService.cs:715-766`.
- **B:** la lista de la §9 de BE-3 del plan anterior, al revés.
- **Pruebas:**
  - `B/Wms.IntegrationTests/Billing/InvoiceMergeTests.cs:365-451` (cambia `MixedInvoice_ShowsInTheTabOfEachService…`);
  - `InvoiceGroupTests.cs` (el grupo mixto en las listas);
  - `F08/PaymentsListTests.cs`;
  - `AgreementImportTests.cs` (A);
  - las de la §9 de BE-3 (B).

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
- **Componentes:** `F/app/pages/rates/agreements/index.vue`, `F/app/features/rates/components/GeneralBillToConversionDialog.vue` (A: sale), `customer-agreement.queries.ts`, `.http.ts`, `.source.ts` y `contracts/customer-agreement.ts`, `F/app/components/app/AppCrudDialog.vue`, `AppDialogSteps.vue`, `AddCustomerDialog.vue`, `BulkTariffDialog.vue`, `TariffBulkAdjustmentDialog.vue`, `BulkTariffCustomerPicker.vue`, `TariffFormBody.vue`.
- **B:** además `BillingConfigurationFields.vue`, `BillingConfigurationDialog.vue`, `CustomerBillingDrawer.vue`, `utils/billing-configuration.ts`, `contracts/billing-configuration.ts` y `CustomerImportersTable.vue`.
- **Specs:** `GeneralBillToConversionDialog.spec.ts`, `AddCustomerDialog.spec.ts`, `BulkTariffDialog.spec.ts`, `TariffBulkAdjustmentDialog.spec.ts`, `F/test/unit/components/AppDialogSteps.spec.ts`, `AppCrudDialog-escape.spec.ts`, `TariffForm.spec.ts`, y una spec nueva de la casilla del encabezado del selector.

**Docs (fase I):**
- `D/contexto/patrones-de-interfaz.md` (PI-32), `D/contexto/decisiones.md` (`DEC-110`, y las enmiendas a `DEC-109`, D7, D10, D23, D25, D27 y D29).
- `D/procesos/despliegue-staging.md` (A), `D/contexto/estado.md`, `D/planes/README.md` y el informe de QA.

## 5. Fases

Cada fase corre en su propia sesión (Opus 5.5, esfuerzo alto), en orden, sobre la misma rama. Cada una corre las pruebas acotadas de lo que toca; la suite completa va en la fase I. Al cerrar, hace commit y push, y deja su nota en `code_workspace/.orquestacion/ajustes-qa-facturacion/`.

| Fase | Alcance | Depende de | Cierre |
| --- | --- | --- | --- |
| BE-1 | D1 a D5 y la parte BE de D13 (o D13-B) | — | C-AQ-01 a 05 con pruebas de integración |
| FE-1 | Facturas, Archivadas y Pagos: D3, D4, D10, D11 y D12 | BE-1 | Specs y `vue-tsc` en verde |
| FE-2 | Pendientes y modales: D6 a D9 | FE-1 | Specs y `vue-tsc` en verde |
| FE-3 | Tarifas: D13 (FE), D14, D15 y D16 | FE-2 | Specs y `vue-tsc` en verde |
| I | Compuertas completas (`D/procesos/flujo-de-trabajo-agentes.md` §5), QA-AQ-01 a 15 en el navegador, documentos (`DEC-110`) y la fusión de toda la rama en `develop`, solo con la aprobación del usuario | FE-3 | Todo en PASA |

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
| QA-AQ-12 | **A:** «Clientes y acuerdos» no tiene el botón de conversión. La conversión por API en local, con vista previa y aplicar. Importar una plantilla vieja con «NIT del Facturar a» deja las excepciones y el general vacío. **B:** el general en el alta, en «Ciclo y pago» y en la lista, y una factura de almacenamiento que va al general |
| QA-AQ-13 | Los pasos van debajo del título en «Agregar cliente», «Aplicar tarifa a varios» y «Reajuste anual». Escape cierra solo el modal de arriba |
| QA-AQ-14 | En «Reajuste anual» y en «Aplicar tarifa a varios», la casilla del encabezado:<ul><li>marca todos los del filtro (más de una página) y los desmarca;</li><li>sin filtro y con más de 200, muestra el mensaje y deja «Continuar» deshabilitado.</li></ul>No queda el botón «Marcar todos» |
| QA-AQ-15 | «Modelo de tarifa», apagado y encendido, en tres modales: «Agregar tarifa» del cliente, la tarifa base y «Aplicar tarifa a varios». Guardar como modelo crea el modelo; un nombre repetido lleva al campo |

## 7. Riesgos

- **D2 cambia una regla recién aprobada (D7).** Si P2 = B, la pestaña solo agrupa: las consolidadas siguen además en sus servicios. Las pruebas de D7 cambian en cualquier caso.
- **La regla «más de un servicio» en SQL.** Se compone de las reglas por línea que ya existen. D5 detiene la fase si hace falta una columna.
- **`InvoiceIssueDialog` es grande y lo cubren tres specs.** El rediseño mueve marcado, no lógica. Se conservan los `data-testid` y `invoice-issue-math.ts` no cambia.
- **Opción A.** Hasta que se corra la conversión en staging, los generales de staging siguen rigiendo sin verse, como hoy. El paso va en el próximo despliegue, con aprobación.
- **Opción B.** Vuelve a acoplar el `PUT` al general: cada guardado del FE tiene que reenviarlo, o se borra.

## 8. Fuera de este plan

- La barra con popover en las otras listas con panel.
- El rediseño de la página de la factura (`/billing/invoices/[id]`).
- El despliegue a staging y la primera etiqueta `v1.0.0-rc.1`.
- La conversión en staging (A): va con el despliegue, con la aprobación del usuario.

## 9. Preguntas

- **P1 (ajuste 6).** El botón hace una limpieza de una sola vez. Copia el «Facturar a» general de cada cliente a sus importadores o exportadores, como excepción, y deja vacío el general. Esto hace falta porque el general ya no se ve en pantalla, pero sigue rigiendo en las facturas. ¿Opción A (recomendada: sale el botón, la limpieza se corre una vez en cada despliegue y no vuelve ningún general) u opción B (vuelve el general configurable en el alta y en «Ciclo y pago», como antes)?
- **P2 (ajuste 1).** ¿La factura de varios servicios sale solo en «Consolidadas» (A, recomendada) o también en la pestaña de cada uno de sus servicios (B)?
