# Plan cerrado — Fase 2 · F08 Ajustes de la maquetación, ronda 2 (estados, detalle en página, Pendientes y Facturas como lista con panel, Pagos)

> **Fecha:** 1 de diciembre de 2026. **Estado:** Aprobado por el usuario el 2026-12-01 («Apruebo el plan»), con `DEC-088` y los cambios 1 y 2 de §10 aplicados (el 3, en I-08 (2)). En ejecución.
> **Origen:**
> - la revisión del usuario de los ajustes de la ronda 1 (`PA1/` §7.5), escrita en `D/planes/sprint-11/qa-manual/hallazgos-UA-F08.md` (Generales 1 a 4, Pendientes 1 a 8, Facturas 1 a 3, Pagos 1 y 2, Modal Facturar 1 a 3);
> - las respuestas del orquestador a sus preguntas y las cinco respuestas del usuario del 2026-12-01 (§1.1, D1 a D5);
> - el lienzo «Facturación — PrimeVue» (`https://claude.ai/artifact/VabhmMCYiMJGUJ94QJKn1o`), páginas «Detalle factura en página» (`FacturaPagina-j0gg`), «Pendientes» (`PendientesMD`) y «Facturas» (`FacturasMD-k46d`), mockups del usuario (`PI/` PI-31): mandan en estructura, orden y ubicación de botones; sus colores, medidas y datos no se copian;
> - el plan de F08 (`P08/`) y el de los ajustes de la ronda 1 (`PA1/`), que este plan reemplaza donde §1.5 lo dice.
>
> **Base:** BE `f2/f08-operacion-facturas` `f652bf6` (BE-1 a BE-3 y BE-A) · FE `f2/f08-operacion-facturas` `9ca5bb3` (FE-1 a FE-3 y FE-A1 a FE-A3) · docs `main` `53ea49c`. `fase-2`: BE `9c52348`, FE `e4acd2f`. **Rama:** la misma, `f2/f08-operacion-facturas`, en BE y FE; va **antes de I-08**.
> **Partes:** 0 (contrato, §2) · 1 (backend, dos fases: BE-B1 y BE-B2) · 2 (maquetación, tres fases: FE-B1 a FE-B3) · revisión del usuario · I-08 con los cambios de §7.7. **Migración:** una, `RemoveInvoiceSentState` (BE-B1). **No hace falta un AF nuevo:** `DEC-088` registra la forma nueva de las pantallas y las excepciones a `PI/` (§10).
> **Rutas:** relativas a `code_workspace/`. Prefijos: `B/` = `Backend/wms-api/`; `BA/` = `Backend/wms-api/Wms.Application/`; `BD/` = `Backend/wms-api/Wms.Domain/`; `F/` = `Frontend/wms/app/`; `FT/` = `Frontend/wms/test/`; `D/` = `docs/`; `PI/` = `D/contexto/patrones-de-interfaz.md`; `PM/` = `D/planes/sprint-11/plan-maestro-implementacion-fase-2-2026-11-20.md`; `P08/` = `D/planes/sprint-11/f08-operacion-facturas/plan-cerrado-f2-f08-operacion-facturas-2026-11-28.md`; `PA1/` = `D/planes/sprint-11/f08-operacion-facturas/plan-cerrado-f2-f08-ajustes-maquetacion-2026-11-30.md`; `H/` = `D/planes/sprint-11/qa-manual/hallazgos-UA-F08.md`.

**Cómo leer este plan.** El ejecutor de cada fase lee §0, §1, §2.1 y la sección de su fase en §7. Los IDs llevan la letra R: `C-F08R-nn` y `QA2-F08R-nnn`. Las `Dn` son propias de este plan; reemplazan las de `P08/` y `PA1/` solo donde §1.5 lo dice, y el resto sigue vigente. Las líneas citadas son de la base; cada ejecutor las confirma con `grep` antes de cambiar.

---

## 0. Instrucciones para el ejecutor

Rigen las de `P08/` §0 y `PA1/` §0, con estos cambios:

1. **Rama:** `f2/f08-operacion-facturas` en los dos repos, donde quedó (BE `f652bf6`, FE `9ca5bb3`). Sin `push --force`. La fusión en `fase-2` sigue siendo de I-08 (2).
2. **Una migración**, `RemoveInvoiceSentState`, en BE-B1, con `dotnet ef` y solo contra la base local, en el mismo commit que su código (§4). BE-B2 no lleva migración: si `has-pending-model-changes` no sale limpio al cerrar BE-B2, detente y pregunta.
3. **El lienzo manda en la estructura (PI-31).** Lista con panel, chips de filtro, búsqueda «Buscar en el detalle», pestañas del panel y botones donde el lienzo los pone; con los componentes y tokens del proyecto, tema claro y oscuro. Las excepciones a `PI/` que esto supone son las de D6 a D8 y quedan en `DEC-088`.
4. **Nada de lo que hoy funciona se pierde sin una Dn que lo diga** (`DEC-005`); §1.6 lista qué se conserva, qué se mueve y qué sale.
5. **Pruebas acotadas** a lo tocado en cada fase (preferencia del usuario del 2026-11-29); la suite completa corre en I-08.
6. **Maquetación con simulados** (`P08/` D51): las fuentes nuevas o cambiadas de §2 nacen con su simulada; nada llama al API real.

---

## 1. Decisiones

### 1.1 Respuestas del usuario (2026-12-01)

| # | Decisión | Fuente |
| --- | --- | --- |
| D1 | **Pendientes y Facturas son «lista con panel de detalle»**, como el lienzo: lista a la izquierda con chips de filtro, búsqueda «Buscar en el detalle» y orden; panel de detalle a la derecha de la fila elegida. Salen los filtros por columna en esas dos pantallas | Usuario: «Lista con panel (Recomendada)» |
| D2 | **Seis estados de factura:** Borrador, Aprobada, Pago parcial, Pagada, Vencida y Anulada. Salen **Enviada** (`Sent`) y **Pendiente de aprobación** (`PendingApproval`). «Aprobada» conserva su nombre | Usuario: «Aprobada (Recomendada)»; «Pago parcial, Pagada, Vencida»; `H/` General 1 |
| D3 | **Anular, como hoy:** solo una factura sin pagos, que no esté Pagada ni Anulada (`P08/` D44). Para anular una pagada, primero se anulan sus pagos (D45, §12; hasta el 2026-12-01 no había cómo) | Usuario: «Como hoy (Recomendada)» |
| D4 | **«Editar» de una factura facturada cambia solo las observaciones y el detalle** («ALMACENAMIENTO DE: …»). Valores, destinatario y retenciones no cambian después de facturar; el N.º SIIGO sigue con «Corregir N.º SIIGO» y su motivo (`P08/` D17) | Usuario: «Observaciones y detalle (Recomendada)» |
| D5 | **Una sola lista para lo que falta numerar:** «Otros servicios por facturar» reúne los borradores a crédito y las de contado pagadas sin N.º SIIGO (sale la pestaña «Por numerar»). La fila dice su motivo y su botón: «Facturar» o «Asignar N.º SIIGO» | `H/` Pendientes 2; respuesta del orquestador aceptada («Sí, escríbelo»); lienzo `PendientesMD` (motivos «Borrador a crédito» y «Pagada sin N.º SIIGO») |

### 1.2 Pedido del usuario por pantalla (`H/`)

| # | Decisión | Fuente |
| --- | --- | --- |
| D6 | **El detalle de una factura es una página**, `/billing/invoices/[id]`, como el lienzo `FacturaPagina-j0gg`: breadcrumb «Facturación › Facturas › {servicio} › {título}», «Volver a Facturas», encabezado con el título (`PA1/` D33), el `InvoiceStatusBadge` y el subtítulo «{servicio} · {cliente} · NIT {n} · {n} depósitos», y a la derecha ⋮ «Más acciones». Debajo la franja de montos (`PA1/` D8, con «Vence el» de `PA1/` D34). Dos columnas: a la izquierda «Servicio» (`PA1/` D10, D11, D29), «Líneas» (`PA1/` D12) y «Retenciones»; a la derecha «Datos de la factura» (N.º SIIGO, fecha de la factura, vencimiento, cliente con NIT, «Facturar a» con NIT, observaciones y **detalle**), «Resumen» (subtotal, IVA, total, retenciones, pagado y saldo por cobrar) e «Historial» (`InvoiceTimeline`). Al pie, a todo el ancho, «Pagos ({n})»: Fecha, Método, Referencia, Comprobante, Registrado por y Monto, con «Total pagado». **Sale el drawer** (`InvoiceDetailDrawer`). Excepción a PI-12 (`DEC-088`) | `H/` General 2, Facturas 3; lienzo `FacturaPagina-j0gg` |
| D7 | **Pendientes** (`/billing`; lienzo `PendientesMD`) con **dos pestañas con contador**: «Depósitos por facturar» y «Otros servicios por facturar» (D5). Barra: pestañas a la izquierda; «Exportar» a la derecha. Sobre la lista: «Buscar en el detalle» (D16), chips «Motivo», «Facturar a» y «Orden», el número de resultados y «Limpiar». Pie de la lista: «Mostrando {n} de {N} · ↑ ↓ para moverte». **Sin la línea de ayuda** del encabezado y **sin «Seguimiento en Facturas»** | `H/` Pendientes 2, 3 y 4; lienzo |
| D8 | **Facturas** (`/billing/invoices`; lienzo `FacturasMD-k46d`) **solo muestra facturas facturadas**: Aprobada, Pago parcial, Pagada, Vencida y Anulada, y la de contado pagada sin número. **Los borradores viven solo en Pendientes.** Cuatro pestañas por servicio con contador (D21), «Exportar», «Buscar en el detalle» con el texto de cada servicio (D16) y chips «Estado», «Destinatario», «Vencimiento» y «Orden» | `H/` Facturas 1; lienzo |
| D9 | **Aviso de depósitos sin cliente o sin tipo** en Pendientes, en lugar de la pestaña «Asignar cliente y tipo»: con alguno, un `Message` de una línea arriba de las pestañas, «{n} depósitos sin cliente o tipo. No inician período hasta que Comercio Exterior los asigne; también puedes hacerlo desde aquí.», con el botón «Ver depósitos». El botón abre un diálogo con la lista (depósito, documento comercial, fecha de ingreso y lo que falta: `Tag` «Sin cliente» o «Sin tipo») y, por fila, «Asignar cliente y tipo», que abre el modal de F07 (`DepositClassificationDialog`); al guardar puede abrirse el primer período. Sin depósitos por asignar, no hay aviso. El contador del menú y de las pestañas no los cuenta | `H/` Pendientes 1 (decisión del usuario) |
| D10 | **Un solo botón por depósito** en «Depósitos por facturar», en el panel y en la fila: actúa sobre el **período pendiente más antiguo**, sea un borrador («Facturar») o una anulada sin refacturar («Refacturar»), con «Período {desde – hasta}» debajo. Al terminar, el depósito sigue en la lista si le queda otro período y el botón pasa al siguiente. Salen los botones por período de la tabla interna | `H/` Pendientes 5; lienzo (`btn`, `btnSub`) |
| D11 | **Panel del depósito** (lienzo): encabezado con N.º del depósito, motivo, documento comercial y días en bodega; «Cliente» y «Facturar a» con su NIT; «Pendiente por facturar» destacado y el botón de D10. Datos: «Manifiesto DIAN», «Ingreso · Modalidad», «Tasa de ingreso» y «Valor de la mercancía» (en su moneda y en COP). «Períodos y facturas» (Factura, Período, Fecha límite, Estado y Valor, con la fila «Pendiente por facturar»). Pestañas del panel: **Mercancía** (Producto, Embalaje, Ingresado, Nacionalizado, Por nacionalizar y Existencia, en cantidad y peso, con la fila de total; debajo, «Levantes»), **Entradas · {n}** (Tiquete, Placa, Fecha y Neto en kg), **Salidas · {n}** (Salida · Guía, Placa, Fecha y Despachado) y **Terceros y documentos** (rol, nombre y NIT de cada tercero relacionado; documentos del depósito). Sale «Ver resumen» y su drawer: el panel lo reemplaza | `H/` Pendientes 6; lienzo |
| D12 | **Panel de otro servicio** (lienzo): encabezado con el servicio (`Tag`), la referencia y su detalle (placa, forma de pago y «Entrada duplicada» si aplica), el motivo (D5), el destinatario con NIT, «N.º SIIGO: Pendiente de número», el valor y el botón de D5. Un bloque según el servicio: **Báscula**, «Entrada de báscula» (con «y pago» en la de contado: método, referencia y fecha); **Guía de salida**, «Guía de salida y salida relacionada», con la tabla «Mercancía despachada»; **Montacargas**, «Servicio de montacargas» (placa, tipo de vehículo, horas, fecha y «Requiere factura») | `H/` Pendientes 8; lienzo |
| D13 | **Panel de una factura** en Facturas (lienzo): N.º SIIGO y estado, «Ver página de la factura» (abre D6), la referencia, el destinatario con NIT, «Pendiente {saldo}» destacado, «Registrar pago» (si tiene saldo) y ⋮; «Creada», «Vencimiento», «Total» y «Retenciones»; el bloque del servicio (D11 en almacenamiento, D12 en los demás) y «Pagos · {n}» (Fecha, Método · Referencia, Monto) con el pendiente al pie | `H/` Facturas 2; lienzo |
| D14 | **Acciones de una factura facturada** (menú ⋮ del panel y de la página; reemplaza `P08/` D44 en Facturas): «Ver detalle» (la página), «Registrar pago» y «Pago completo» (con saldo), «Asignar N.º SIIGO» o «Corregir N.º SIIGO» (las reglas de `P08/` D11 y D17), «Editar» (D4, salvo Anulada), «Descargar PDF» y, separada, «Anular» (D3). Sale «Enviar» (D2). En una anulada: «Ver detalle» y «Descargar PDF» | `H/` Facturas 2; lienzo; D2 a D4 |
| D15 | **Acciones de un borrador** (en Pendientes, botón del panel y ⋮ junto a él): «Facturar», «Ver detalle» y, separada, «Anular» (con el motivo de `ReasonDialog`, D3). Anular un borrador de almacenamiento lo deja como «Anulada sin refacturar» en «Depósitos por facturar»; uno de otro servicio sale de las colas (`PA1/` D45) | `H/` Modal Facturar 2 |
| D16 | **«Buscar en el detalle»**, una búsqueda de texto por lista que busca también en los datos relacionados, además de los chips: **Depósitos por facturar**, «placa, tiquete, manifiesto, mercancía, salida, tercero o NIT»; **Otros servicios**, «placa, tiquete, guía, salida, conductor, mercancía o NIT»; **Facturas › Báscula**, «tiquete, placa, conductor, depósito o carta porte»; **› Guía de salida**, «guía, salida, tiquete, placa, depósito, CPI o mercancía»; **› Montacargas**, «placa o tipo de vehículo»; **› Almacenamiento**, «depósito, carta porte, cliente del depósito o período». Cada fila que coincide dice dónde («contiene la coincidencia: {texto}») y, en un depósito, el panel abre la pestaña de esa coincidencia. Excepción a PI-03 (`DEC-088`) | `H/` Pendientes 7 y 8; lienzo (`searchPh`, `match`, `keyTab`) |
| D17 | **Confirmar antes de refacturar:** `ConfirmDialog` «¿Refacturar {factura}?» con «Se creará un borrador nuevo para el período {período} del depósito {depósito} por {valor}, y se abrirá «Facturar».», y los botones «Cancelar» y «Refacturar» | `H/` General 3; lienzo |
| D18 | **Columnas de dinero a la derecha y N.º SIIGO primero** en las tablas de Facturación: el N.º SIIGO (o la factura) es la primera columna; los valores van en las últimas, y el pendiente, el valor a facturar y el saldo, destacados (`font-semibold`). En las listas con panel, el número a la izquierda de la fila y el valor a la derecha. Rige en Pagos, las tablas del panel y de la página, «Facturar» y los tres reportes (`P08/` D48 a D50: solo el orden) | `H/` General 4 |
| D19 | **Pagos** (`/billing/payments`): **pestañas por servicio con su icono** (Báscula, Guía de salida, Montacargas y Almacenamiento), las columnas de hoy en el orden de D18 (Factura · Fecha · Destinatario · Método · Referencia · Comprobante · Monto), sin la columna de acciones: **el N.º de la factura es un enlace** a su página (D6). Siguen los filtros por columna (`P08/` D47; Pagos no es lista con panel) | `H/` Pagos 1 |
| D20 | **«Agregar pago»** en la barra de Pagos (`toolbarEnd`, PI-02): un diálogo que busca la factura por N.º SIIGO o destinatario (`AppSearchSelect` sobre C-F08R-08; solo facturas con saldo: Aprobada, Pago parcial o Vencida), muestra su saldo y sigue con el formulario de pago de hoy (`InvoicePaymentDialog`, con «Pago completo»). Reemplaza «sin Nuevo pago» de `P08/` D2 | `H/` Pagos 2 |
| D21 | **«Facturar» muestra lo que se factura:** el campo **«Detalle»** (`Textarea` de varias líneas, hasta 1000 caracteres, `Invoice.Detail`) va bajo las líneas, precargado con el detalle de la factura («ALMACENAMIENTO DE: {cantidad} {embalaje} {producto}, CARTA PORTE: …, {depósito}, PERIODO: …, AGENCIA: …», el de `BA/Billing/Common/Services/StorageInvoiceDetailFormatter.cs`, como el legacy), editable; «Facturar» lo guarda. Es la regresión que señala el usuario: el detalle existe (CHG-84) pero el borrador (C-F08-07) no lo trae | `H/` Modal Facturar 1; `BD/Entities/Billing/Invoice.cs:64` |
| D22 | **«Facturar» a dos columnas:** a la izquierda el formulario (`PA1/` D1), las líneas (`PA1/` D4), el detalle (D21) y las retenciones (`PA1/` D5); a la derecha, fijos, el resumen vertical (`PA1/` D6) y las observaciones. El diálogo pasa de `wide` a `large` si la columna izquierda queda angosta (verificar a 1280 px) | `H/` Modal Facturar 3 |

### 1.3 Decisiones del plan

Resueltas sin preguntar (`DEC-002`); cada una cita su fuente.

| # | Decisión | Fuente |
| --- | --- | --- |
| D23 | **Quitar los dos estados** (D2): `InvoiceStatus` pierde `Sent` y `PendingApproval`; `Invoice` pierde `SentAt` y `Send()` (`BD/Entities/Billing/Invoice.cs:70`, `:534-548`); `RefreshStatus` deja de elegir entre Enviada y Aprobada (`:646`); sale `PATCH billing/invoices/{id}/send` con `SendInvoice*` (`B/Wms.Api/Controllers/v1/BillingController.cs:294`); se ajustan las listas de estados de `BA/Billing/Jobs/BillingJobService.cs:36`, `:118`, `:309`, `BA/ForeignTrade/Common/Services/DispatchGuideInvoicedRule.cs:27`, `:45`, las estadísticas (`BA/Reports/Queries/GetOperationalStatistics/GetOperationalStatisticsHandler.cs:159`, sale `sentCount`), los rótulos (`InvoiceCancellationPolicy.cs:46-48`, `InvoicePdfService.cs:360-362`, `Invoice.cs:356-358`) y toda condición «Borrador o Pendiente de aprobación», que queda en Borrador (`IssueInvoiceHandler.cs:38`, `InvoiceTabs.cs`, `PendingQueues`, `PendingDepositReasons.cs:52`, `GetPendingDepositsHandler.cs:27`, `StorageBillingNotifier.cs:192`, `GetInvoiceIssueDraftHandler.cs:33`, `Invoice.cs:407`, `:453`, `:563`, `:590`, `:616`). `git grep` de `Sent` y `PendingApproval` en los dos repos antes de cerrar | D2; código |
| D24 | **La migración es la que genera `dotnet ef`** (§4): solo borra la columna `sent_at`, sin `Sql(...)` ni convertidor, y no convierte los estados. Se respetan `DEC-004` y `DEC-006`: las bases locales se recrean y la carga inicial no escribe esos estados; **antes de desplegar en staging** (que ya pide la aprobación del usuario) se revisa si hay facturas en `Sent` o `PendingApproval`. *Corregida durante BE-B1:* la versión aprobada convertía `Sent` → `Approved` y `PendingApproval` → `Draft` con SQL en la migración, lo que choca con `DEC-004` | D2; `DEC-004`; `DEC-006`; respuesta del usuario del 2026-12-01 durante BE-B1: «Solo dotnet ef (Recomendada)» |
| D25 | **El borrador de «Facturar» trae el detalle** (C-F08-07 suma `detail`) y **«Facturar» lo guarda** (C-F08-08 suma `detail`, opcional, hasta 1000 caracteres; sin él, el detalle no cambia). **El detalle se edita en cualquier estado salvo Anulada** (`Invoice.UpdateDetail`, hoy solo Borrador, `BD/Entities/Billing/Invoice.cs:782-795`), como las observaciones; lo usa «Editar» (D4) con `PATCH billing/invoices/{id}` (C-F08R-06), que ya recibe `detail` (`BillingController.cs:170-176`) | D4, D21; código |
| D26 | **Las listas de Facturas excluyen el Borrador** (D8): C-F08-01 a C-F08-04 dejan fuera `Draft`; el filtro `status` ya no lo acepta (400 «El estado Borrador no se lista en Facturas.»). La de contado pagada sin número sí sale (es Pagada) | D8 |
| D27 | **«Otros servicios por facturar» unificada** (D5): C-F08M-02 suma las filas de «Por numerar» (la regla de `PA1/` D38, en `PendingQueues`), con `reason` (`CreditDraft` o `PaidWithoutNumber`) y `action` (`Issue` o `AssignNumber`); el filtro `reason` vuelve (varios). C-F08M-03 se retira. «Desde» y su orden (`PA1/` D39) siguen | D5; `PA1/` D38, D45 |
| D28 | **Contadores** (C-F08M-01): `storageDeposits`, `otherServices` (borradores y por numerar), `assignments` (para el aviso de D9) y `total` = `storageDeposits` + `otherServices`. Salen `toNumber`, `approvedToSend` y `overdue` | D7, D9; `PA1/` D42 |
| D29 | **El período más antiguo manda el botón** (D10): `invoiceToIssue` de C-F08-17 pasa a ser la factura del período pendiente más antiguo por fecha de inicio, sea borrador (`Issue`) o anulada sin refacturar (`Reissue`). Reemplaza `PA1/` D37; el motivo de la fila sigue la regla de `P08/` D9 | D10 |
| D30 | **Datos del panel del depósito** (D11): `GET billing/pending-deposits/{warehouseStorageId}/summary` (C-F08-31) se amplía con `header` (manifiesto DIAN, documento comercial, fecha de ingreso, modalidad, tasa de ingreso, valor de la mercancía en su moneda y en COP), `merchandise` (por producto y embalaje: ingresado, nacionalizado, por nacionalizar, despachado y existencia, en cantidad y peso, con totales), `releases` (los de hoy), `entries` (tiquete, placa, fecha, neto), `exits` (salida, guía, placa, fecha, despachado en cantidad y peso) y `parties` (rol, nombre, NIT). Los datos salen de lo que ya lee el detalle del depósito de Comercio Exterior (`BA/ForeignTrade/…`, `DepositStakeholderRoles`, `ImportWarehouseStorage.ManifestNumber`, `BD/Entities/ForeignTrade/ImportWarehouseStorage.cs:14`); el ejecutor los ubica con `grep` y no duplica reglas | D11; `P08/` D12, D46 |
| D31 | **El panel de otro servicio y el de una factura leen el detalle** (C-F08-06), que ya trae el bloque `operation` por servicio (`P08/` D29) y los pagos; no hay endpoint nuevo para esos paneles | D12, D13; `P08/` D29 |
| D32 | **Búsqueda con coincidencia** (D16): parámetro `search` (texto, contiene, sin mayúsculas ni tildes, 2 a 100 caracteres) en C-F08-17, C-F08M-02 y C-F08-01 a C-F08-04, sobre los campos de D16. Cada fila suma `searchMatch: { area, text } | null`, con `area` en `Header`, `Merchandise`, `Entries`, `Exits`, `Parties`, `Invoice` (la primera coincidencia, en ese orden). Se combina con los chips | D16 |
| D33 | **Chips de Facturas** (D8): «Estado» (varios: Aprobada, Pago parcial, Pagada, Vencida, Anulada; lee `?status=`, `P08/` D57), «Destinatario» (el filtro `recipient` de hoy), «Vencimiento» (`due`: `Overdue` = vencidas, `Next7` = vencen en los próximos 7 días, `Current` = al día; sin valor, cualquiera) y «Orden» (Más recientes, Más antiguas, Mayor saldo, Vencimiento más próximo: `sortField` `date`, `pendingAmount`, `dueDate` en la lista blanca de cada pestaña) | D8; lienzo |
| D34 | **Chips de Pendientes** (D7): «Motivo» (varios; en depósitos los de `P08/` D9, en otros servicios los de D27), «Facturar a» (`billTo`) y «Orden» (Más días, Mayor pendiente, Más recientes) | D7; lienzo |
| D35 | **Contador de las pestañas de Facturas** (D8): las facturas **por cobrar** del servicio (Aprobada, Pago parcial o Vencida con saldo > 0), con `GET billing/invoices/receivable-counts` (C-F08R-07). El paginador sigue dando el total de la lista. Reemplaza `PA1/` D17 y D31 | D8; lienzo (`t.count`) |
| D36 | **`AppListDetail`** (nuevo, `F/components/app/AppListDetail.vue`): la lista con panel del proyecto. Lista con `role="listbox"`, selección con clic y ↑ ↓, fila seleccionada marcada, pie «Mostrando {n} de {N}» con paginador compacto (25 por página, en el servidor); panel con su slot y estado vacío de una línea («Elige un registro para ver su detalle.»). La fila elegida va en `?id=`. Bajo `lg`, el panel se abre a pantalla completa con «Volver». Lo usan Pendientes y Facturas; prueba propia | D1, D7, D8; PI-32 |
| D37 | **Rutas:** `/billing?tab=` lee `deposits` y `other-services`; `to-number` lleva a `other-services` y `assignments` a `deposits` con el diálogo de D9 abierto. `/billing/invoices?id={id}` (los enlaces de `P08/` D57) selecciona la fila en el panel; `?tab=` y `?status=` siguen. `/billing/invoices/[id]` es la página de D6 (reemplaza la vieja `F/pages/billing/invoices/[id].vue`) | D6, D7, D9; `P08/` D57; `PA1/` D36 |
| D38 | **«Agregar pago» busca facturas con saldo** con `GET billing/invoices/payable?search=` (C-F08R-08): N.º SIIGO (empieza por) o destinatario (nombre o NIT, contiene), Aprobada, Pago parcial o Vencida con saldo > 0, hasta 20, con N.º, servicio, destinatario, total y saldo | D20 |
| D39 | **Pagos por pestaña** (D19): la pestaña manda `serviceCategory` (C-F08-14, que ya lo filtra, `P08/` D30); por omisión, Báscula; lee `?tab=`. Los iconos son los de cada módulo en el menú (`F/components/layout/menu-model.ts`). El pago del montacargas sin factura queda en Montacargas con su factura «No aplica», que también enlaza a su página | D19 |

### 1.4 Preguntas abiertas

Ninguna. Siguen las de `PA1/` §1.3 que no tocó esta ronda (las dos columnas de Báscula de H-047 y el significado del aviso de almacenamiento); la de «Aprobada» y «Vencida» como colas queda resuelta por D7 y D33: se consultan en Facturas con el chip de estado o de vencimiento.

### 1.5 Qué reemplaza de `P08/` y de `PA1/`

| Decisión | Qué decía | Qué queda |
| --- | --- | --- |
| `P08/` D2 | Pagos sin «Nuevo pago», solo desde la factura | **Reemplazada** por D19, D20: pestañas por servicio y «Agregar pago» |
| `P08/` D6, D39; `PA1/` D7 a D9, D34, D35 | Detalle en drawer con `?id=` | **Reemplazadas** por D6 y D37: página `/billing/invoices/[id]`; `?id=` selecciona la fila. Se conservan la franja de montos, las secciones de `PA1/` D10 a D13, D29 y D33 |
| `P08/` D7, D38; `PA1/` D14 a D17, D30, D31 | Facturas en tabla con filtros por columna; estado como filtro de columna; sin contador | **Reemplazadas** por D1, D8, D16, D33, D35: lista con panel, chips y búsqueda, contador «por cobrar». `secondFilter` (`PA1/` D30) queda en `AppDataTable` para otras tablas |
| `P08/` D12, D46 | «Ver resumen» del depósito en un drawer | **Reemplazadas** por D11 y D30: el panel lo reemplaza, con más datos |
| `P08/` D44 | Acciones de la factura | **Reemplazada** por D14 y D15: sale «Enviar»; «Editar» = observaciones y detalle (D4); los borradores se trabajan desde Pendientes |
| `P08/` D13 | «Facturar» acepta Borrador y Pendiente de aprobación | Solo Borrador (D2, D23) |
| `PA1/` D19, D20, D22 a D25, D44 | Pendientes con cuatro pestañas, línea de ayuda y «Seguimiento en Facturas» | **Reemplazadas** por D5, D7, D9, D27: dos pestañas, aviso para asignar, sin ayuda ni seguimiento; «Exportar» sigue |
| `PA1/` D21, D37 | Botón por período en la tabla interna; el botón sigue a `invoiceToIssue` | **Reemplazadas** por D10 y D29: un botón, el período más antiguo |
| `PA1/` D40 | Pestaña «Asignar cliente y tipo» | **Reemplazada** por D9: el diálogo del aviso usa la misma consulta (C-F08M-04) |
| `PA1/` D42 | Contador del menú con cuatro colas | Dos colas (D28); se sigue invalidando igual |
| `PA1/` D45 | Solo borradores en «Otros servicios por facturar» | **Ampliada** por D5 y D27: borradores y de contado sin número; siguen fuera las anuladas de otros servicios |
| `P08/` D48 a D50 | Columnas de los tres reportes | Solo cambia el orden (D18) |
| `DEC-087` | Pendientes con cuatro colas | La reemplaza `DEC-088` (§10) |

### 1.6 Qué se conserva, qué se mueve y qué sale

| Qué | Destino |
| --- | --- |
| Estados Enviada y Pendiente de aprobación, «Enviar», `SentAt` | Salen (D2, D23, D24) |
| Drawer del detalle (`InvoiceDetailDrawer`) | Sale; su contenido pasa a la página (D6) y al panel (D13) |
| Tablas de Facturas con filtros por columna (`Invoice*Table.vue`, `InvoiceNumberStatusCell`, `InvoiceAmountCell`, `InvoiceRecipientCell`) | Salen de Facturas; el Excel de «Exportar» sigue con una columna por campo |
| Pestañas «Por numerar» y «Asignar cliente y tipo» (`ToNumberPendingTab.vue`, `AssignmentsPendingTab.vue`) | La primera se une a «Otros servicios» (D5); la segunda pasa al diálogo del aviso (D9), con su modal |
| «Seguimiento en Facturas» (`PendingFollowUpLinks.vue`) y la línea de ayuda | Salen (D7) |
| «Ver resumen» (`DepositSummaryDrawer`) y `PendingDepositExpansion` | Salen; el panel del depósito los reemplaza (D11) |
| Regla de depósito pendiente y motivos (`P08/` D9), aviso de tasa pendiente, «Facturar», «Asignar N.º SIIGO», pagos, «Refacturar» | Se conservan |
| `?tab=`, `?status=`, `?id=` | Se conservan con el sentido de D37 |
| Columna de acciones de Pagos | Sale; el N.º de la factura enlaza a su página (D19) |

---

## 2. Contrato (parte 0)

Rigen `P08/` §2.0 y C-F01-00. Política de todos: `BillingAccess` (Admin y Facturación).

### 2.1 Índice

| ID | Endpoint | Cambio | Consume | Fase |
| --- | --- | --- | --- | --- |
| C-F08-01 a C-F08-04 | `GET billing/invoices/{weighbridge,exit-guides,forklift,storage}` | modificado: sin Borrador (D26), `search` y `searchMatch` (D32), `due` y orden (D33) | Facturas | BE-B1 (estados, `due`, orden), BE-B2 (`search`) |
| C-F08-06 | `GET billing/invoices/{id}` | modificado: estados de D2; suma `depositCustomerIdNumber` y `payments[].recordedByName` (D6) | Página, paneles | BE-B1 |
| C-F08-07 | `GET billing/invoices/{id}/issue-draft` | modificado: `detail` (D25) | «Facturar» | BE-B1 |
| C-F08-08 | `PATCH billing/invoices/{id}/issue` | modificado: `detail` (D25); solo Borrador (D23) | «Facturar» | BE-B1 |
| C-F08R-01 | `PATCH billing/invoices/{id}/send` | **retirado** (D23) | — | BE-B1 |
| C-F08R-06 | `PATCH billing/invoices/{id}` | modificado: `detail` en cualquier estado salvo Anulada (D25) | «Editar» | BE-B1 |
| C-F08R-07 | `GET billing/invoices/receivable-counts` | nuevo (D35) | Pestañas de Facturas | BE-B1 |
| C-F08R-08 | `GET billing/invoices/payable` | nuevo (D38) | «Agregar pago» | BE-B1 |
| C-F08M-01 | `GET billing/pending/counts` | modificado (D28) | Menú, pestañas y aviso de Pendientes | BE-B2 |
| C-F08M-02 | `GET billing/pending/other-services` | modificado: une «Por numerar», `reason`, `action`, `search` (D27, D32) | Pendientes › Otros servicios | BE-B2 |
| C-F08M-03 | `GET billing/pending/to-number` | **retirado** (D27) | — | BE-B2 |
| C-F08M-04 | `GET billing/deposits` | sin cambios | Diálogo del aviso (D9) | — |
| C-F08-17 | `GET billing/pending-deposits` | modificado: `invoiceToIssue` (D29), `search` y `searchMatch` (D32) | Pendientes › Depósitos | BE-B2 |
| C-F08-31 | `GET billing/pending-deposits/{warehouseStorageId}/summary` | modificado: datos de D30 | Panel del depósito | BE-B2 |
| C-F08-14 | `GET billing/payments` | sin cambios (`serviceCategory` ya filtra) | Pagos por pestaña | — |
| C-F08-12, C-F08-13 | pagos | sin cambios | «Agregar pago» | — |

### 2.2 Fichas

##### C-F08-01 a C-F08-04 · listas de Facturas (modificadas)
- **Qué cambia:** no devuelven Borrador; `status` acepta `Approved`, `PartiallyPaid`, `Paid`, `Overdue`, `Cancelled` (400 «El estado Borrador no se lista en Facturas.» si llega `Draft`). Nuevos: `search` (D32; campos de D16 por pestaña) y `due` (`Overdue`, `Next7`, `Current`). Orden: suman `dueDate` y `pendingAmount` donde no estén, y la fecha de la pestaña sigue por omisión, desc. Cada fila suma `dueDate` (si no la trae) y `searchMatch`.
- **Precisiones de BE-B1** (respuesta del orquestador del 2026-12-01): `due` solo cuenta las facturas por cobrar (Aprobada, Pago parcial o Vencida con saldo > 0). `Overdue` = Vencida, o con el vencimiento ya pasado. `Next7` = sin vencer, que vence entre ahora y el final del día de Colombia de hoy + 7. `Current` = sin vencer; incluye las de `Next7` y no incluye las Pagadas. Acepta varios valores separados por coma, que se suman; un valor desconocido responde 400 «El valor «{v}» no es válido para due.». `sortField=date` es un alias de la fecha de cada pestaña (`weighedAt`, `issuedAt`, `usedAt`, `periodStart`), además de `dueDate` y `pendingAmount`. Las filas ya traían `dueDate`. `Sent` y `PendingApproval` responden 400 como cualquier valor desconocido.

##### C-F08-06 · `GET billing/invoices/{id}` (modificado)
- Estados de D2; sale `sentAt`. Suma `depositCustomerIdNumber: string | null` (NIT del cliente del depósito, junto a `depositCustomerName`) y `payments[].recordedByName: string | null` (nombre del usuario de `recordedById`). Los dos campos son aditivos y los pidió el orquestador en BE-B1 (`DEC-002`, a partir de D6); FE-B1 ya los tiene en su esquema.

##### C-F08-07 / C-F08-08 · «Facturar» (modificados)
- El borrador suma `"detail": "ALMACENAMIENTO DE: …" | null`. `issue` suma `detail` (opcional, ≤ 1000; 400 «El detalle no puede superar los 1000 caracteres.»). `issue` solo acepta Borrador; el mensaje para otro estado pasa a ser «Solo se facturan facturas en borrador.», porque el anterior nombraba el estado retirado (BE-B1).

##### C-F08R-01 · `PATCH billing/invoices/{id}/send` (retirado)
- Responde 404; `BillingControllerSurfaceTests` impide que vuelva.

##### C-F08R-06 · `PATCH billing/invoices/{id}` (modificado)
- `detail` se acepta en cualquier estado salvo Anulada (400 «No se puede editar el detalle de una factura anulada.»), como `notes`.

##### C-F08R-07 · `GET billing/invoices/receivable-counts` (nuevo)
- **Respuesta 200:** `dataSchema(invoiceReceivableCountsSchema)`: `{ "weighbridge": 3, "exitGuides": 1, "forklift": 0, "storage": 5 }`, facturas Aprobada, Pago parcial o Vencida con saldo > 0 de cada pestaña.

##### C-F08R-08 · `GET billing/invoices/payable` (nuevo)
- **Petición:** `search` (obligatorio, 1 a 50 caracteres). **Respuesta 200:** `{ data: [{ "invoiceId": "…", "invoiceNumber": "FE-10240", "serviceCategory": "Bascula", "recipient": { "kind": "Registered", … }, "total": 125368, "pendingAmount": 125368, "status": "Approved", "dueDate": "2026-12-27" }] }`, hasta 20, por N.º. **Errores:** 400 si falta `search`.

##### C-F08M-01 · `GET billing/pending/counts` (modificado)
- `{ "storageDeposits": 9, "otherServices": 6, "assignments": 3, "total": 15 }` (D28).

##### C-F08M-02 · `GET billing/pending/other-services` (modificado)
- **Filtros:** los de hoy más `reason` (`CreditDraft`, `PaidWithoutNumber`; varios) y `search` (D32). **Fila:** la de hoy más `"reason": "CreditDraft" | "PaidWithoutNumber"`, `"action": "Issue" | "AssignNumber"`, `"paymentMethod": "Cash" | null` (en la de contado) y `searchMatch`. **Orden:** `since` asc por omisión.

##### C-F08M-03 · `GET billing/pending/to-number` (retirado)
- Responde 404.

##### C-F08-17 · `GET billing/pending-deposits` (modificado)
- `invoiceToIssue` sigue D29; suma `search` y `searchMatch` (D32). El resto como hoy.

##### C-F08-31 · resumen del depósito (modificado)
- **Respuesta 200** (D30): `{ "header": { "warehouseStorageNumber": "2026BA00012", "commercialDocument": { "type": "Carta porte", "number": "4420" }, "manifestNumber": "…", "entryDate": "2026-11-06", "modality": "Importación", "entryRate": 4120.35, "merchandiseValue": 18500, "currency": "USD", "merchandiseValueCop": 76226475 }, "merchandise": [{ "product": "…", "packaging": "…", "received": { "quantity": 400, "weight": 12000 }, "nationalized": {…}, "pendingNationalization": {…}, "dispatched": {…}, "stock": {…} }], "merchandiseTotals": {…}, "releases": [ … como hoy … ], "entries": [{ "ticketNumber": "T-48211", "vehiclePlate": "ABC123", "date": "2026-11-06", "netWeight": 12000 }], "exits": [{ "exitNumber": "2026SM00011", "guideNumber": "G-2210", "vehiclePlate": "XYZ987", "date": "2026-11-20", "dispatched": { "quantity": 100, "weight": 3000 } }], "parties": [{ "role": "Agencia de aduanas", "name": "…", "idNumber": "…" }] }`. **Errores:** los de hoy (404 si no existe).

### 2.3 Esquemas Zod

En `F/features/billing/contracts/`: `invoiceStatusSchema` pierde `Sent` y `PendingApproval` (en `invoice.ts`, con `InvoiceStatusBadge`, filtros y reglas); `invoiceIssueDraftSchema` e `invoiceIssueRequestSchema` suman `detail`; `invoiceReceivableCountsSchema` y `payableInvoiceSchema` (nuevos, `invoice.ts`); `searchMatchSchema = z.object({ area: z.enum(["Header","Merchandise","Entries","Exits","Parties","Invoice"]), text: z.string() }).nullable()`, que suman las filas de las cuatro listas, de otros servicios y de depósitos; en `pending.ts`, `pendingCountsSchema` con las llaves de D28, `otherServicePendingRowSchema` con `reason`, `action` y `paymentMethod`, y salen los esquemas de «Por numerar»; en `pending-deposit.ts`, el resumen de D30 (`depositSummarySchema` ampliado).

---

## 3. Archivos que se tocan

### 3.1 Backend

| Fase | Archivos |
| --- | --- |
| BE-B1 | `BD/Enums/InvoiceStatus.cs`; `BD/Entities/Billing/Invoice.cs` (D23, D25); `B/Wms.Infrastructure/Persistence/Configurations/Billing/InvoiceConfiguration.cs:55` (sale `SentAt`); migración `RemoveInvoiceSentState` (§4); se borra `BA/Billing/Commands/SendInvoice/*`; los archivos de D23; `BA/Billing/Queries/GetInvoiceIssueDraft/*` y `BA/Billing/Commands/IssueInvoice/*` (`detail`); `BA/Billing/Commands/UpdateInvoice/*` (D25); `BA/Billing/Queries/Get{Weighbridge,ExitGuide,Forklift,Storage}Invoices/*` (sin Borrador, `due`, orden); `BA/Billing/Queries/GetReceivableCounts/*` y `GetPayableInvoices/*` (nuevos); `B/Wms.Api/Controllers/v1/BillingController.cs` (sale `send`; rutas nuevas antes de `invoices/{id:guid}`); pruebas |
| BE-B2 | `BA/Billing/Common/Services/PendingQueues.cs` y `BA/Billing/Queries/GetOtherServicesPending/*` (D27); se borra `GetToNumberPending/*`; `GetPendingCounts/*` (D28); `GetPendingDeposits/*` (D29, `search`); `GetDepositSummary/*` (D30); un servicio puro de búsqueda con coincidencia, `BA/Billing/Common/Services/DetailSearch.cs` (D32), que usan las seis listas; `search` en las cuatro de Facturas; controlador (sale `to-number`); pruebas |

### 3.2 Frontend

| Fase | Archivos |
| --- | --- |
| FE-B1 | `F/pages/billing/invoices/[id].vue` (reescrita, D6) con componentes en `F/features/billing/components/invoice-page/` (encabezado, «Datos de la factura», «Resumen», pagos), que reúsan `InvoiceAmountsStrip`, `InvoiceOperationSection`, `InvoiceLinesSection`, `InvoiceWithholdingsSection`, `InvoiceTimeline`; `InvoiceIssueDialog.vue` (D21, D22) e `InvoiceDetailEditDialog.vue` (nuevo, «Editar», D4; reemplaza `InvoiceNotesDialog` si cubre lo mismo); `ConfirmReissueDialog` o `useConfirm` (D17); `utils/invoice-action-rules.ts` (D14, D15; sale «Enviar»); `contracts/invoice.ts` e `invoice-issue.ts` (§2.3); `InvoiceStatusBadge.vue` (D2); los simulados de facturas (sin Enviada ni Pendiente de aprobación; con `detail`) |
| FE-B2 | `F/components/app/AppListDetail.vue` (nuevo, D36) con su prueba; `F/pages/billing/index.vue` (D7, D9, D37); `PendingDepositsTab.vue` y `OtherServicesPendingTab.vue` reescritos como lista con panel; `PendingDepositPanel.vue` y `OtherServicePanel.vue` (nuevos, D10 a D12); `PendingAssignmentsNotice.vue` y `PendingAssignmentsDialog.vue` (nuevos, D9, con la consulta de `AssignmentsPendingTab`); salen `ToNumberPendingTab.vue`, `AssignmentsPendingTab.vue`, `PendingFollowUpLinks.vue`, `PendingDepositExpansion.vue`, `DepositSummaryDrawer.vue`; `contracts/pending.ts`, `pending-deposit.ts`, `services/pending.source.ts` y `pending-deposit.source.ts` con sus simulados (D27 a D30, búsqueda); `utils/pending-reason.ts` |
| FE-B3 | `F/pages/billing/invoices/index.vue` (D8, D13, D33, D35, D37) con `InvoiceListRow.vue` e `InvoicePanel.vue` (nuevos); salen `InvoiceDetailDrawer.vue` y las cuatro `Invoice*Table.vue` con sus celdas (si nada más las usa, tras `git grep`); `F/pages/billing/payments/index.vue` (D19, D39) con `PaymentAddDialog.vue` (nuevo, D20, D38); `services/invoice.source.ts` y `payment.source.ts` con sus simulados (`receivableCounts`, `payable`, `search`, `due`); el orden de columnas de D18 en los tres reportes (`F/pages/billing/reports/*`) |
| Todas | `FT/unit/guards/mock-sources.spec.ts` (`MAQUETACION_PAGES`: suma `/billing/invoices/[id]` y `/billing/payments` si pasan a simulado); `FT/unit/guards/list-pattern-routes.ts` (Pendientes y Facturas como excepción de D1, con `DEC-088`); `FT/unit/billing/mocks.spec.ts` |

### 3.3 Docs

Este plan (estado de cada fase), `PA1/` §7.5 (remite aquí), `D/planes/README.md`, la matriz de seguimiento y, al aprobarse, `DEC-088` en `D/contexto/decisiones.md` y la fila de F08 en `PI/` §4 (§10).

---

## 4. Esquema y migraciones

**`RemoveInvoiceSentState`** (BE-B1, después de la última migración de `fase-2`, con `dotnet ef migrations add`; D24, corregida con la respuesta del usuario del 2026-12-01, «Solo dotnet ef (Recomendada)»): solo `DROP COLUMN sent_at`, tal como la genera `dotnet ef`, sin `Sql(...)` (`DEC-004`). No convierte estados: las bases locales se recrean (`DEC-006`), la carga inicial no escribe `Sent` ni `PendingApproval`, y antes de desplegar en staging se revisa si hay facturas en esos estados (un valor que el enum ya no tiene hace fallar la lectura de esa factura). El `Down` vuelve a crear la columna (nula). El estado es texto (`InvoiceConfiguration.cs:33`): no hay restricción que cambiar. `has-pending-model-changes` limpio al cerrar BE-B1 y BE-B2.

---

## 5. Pruebas

- **Backend (acotadas):** `Invoice` sin `Sent` (`RefreshStatus`: sin pagos y sin vencer → Aprobada); `UpdateDetail` en Aprobada sí y en Anulada no; `issue` guarda `detail`; listas sin Borrador y el 400 de `status=Draft`; `due` (los tres valores); `receivable-counts` y `payable`; `PendingQueues` unida (borrador a crédito, contado sin número, montacargas «No aplica», anulada de otro servicio, almacenamiento); `DetailSearch` (cada área y el orden de la coincidencia); `invoiceToIssue` con un borrador y una anulada más antigua; el resumen ampliado; la superficie (`send` y `to-number` retirados). Integración: una por endpoint nuevo o modificado.
- **Frontend (acotadas):** `AppListDetail` (selección, ↑ ↓, `?id=`, paginador, panel vacío, pantalla angosta); `invoice-action-rules` (D14, D15); la página (secciones y acciones); «Facturar» con el detalle; el aviso y su diálogo; la búsqueda con su coincidencia y la pestaña que abre; Pagos por pestaña y «Agregar pago»; `mocks.spec.ts` (los simulados pasan sus esquemas, sin estados retirados).

---

## 6. Casos QA

### 6.1 API (BE-B1 y BE-B2)

| ID | Regla | Precondición | Pasos | Resultado esperado |
| --- | --- | --- | --- | --- |
| QA2-F08R-001 | D2, D23, D24 | Base local migrada | `GET billing/invoices/{id}` de una facturada sin pagos; `PATCH …/send` | `status: Approved`; `send` 404 |
| QA2-F08R-002 | D25, D21 | Un borrador de almacenamiento | `GET …/issue-draft`; `issue` con `detail` editado | El borrador trae `detail` «ALMACENAMIENTO DE: …»; la factura guarda el editado |
| QA2-F08R-003 | D4, D25 | Una Aprobada y una Anulada | `PATCH billing/invoices/{id}` con `detail` | 200 en la Aprobada; 400 en la Anulada |
| QA2-F08R-004 | D26, D33 | Borrador, Aprobada, Vencida y una que vence en 5 días, de báscula | `GET billing/invoices/weighbridge`; con `status=Draft`; con `due=Next7`; con `sortField=pendingAmount` | Sin el borrador; 400; solo la que vence en 5 días; orden por saldo |
| QA2-F08R-005 | D35 | Las de 004 | `GET billing/invoices/receivable-counts` | `weighbridge` cuenta Aprobada y Vencida, no el borrador |
| QA2-F08R-006 | D38 | Una Aprobada FE-10240 y una Pagada FE-10241 | `GET billing/invoices/payable?search=FE-1024` | Solo FE-10240, con su saldo |
| QA2-F08R-011 | D5, D27 | Borrador de báscula a crédito, báscula de contado pagada sin número, montacargas «No aplica», anulada de guía | `GET billing/pending/other-services`; con `reason=PaidWithoutNumber` | Las dos primeras, con su `reason` y `action`; luego solo la de contado |
| QA2-F08R-012 | D28 | Las de 011 y depósitos por facturar y por asignar | `GET billing/pending/counts` | `total` = depósitos + otros; `assignments` aparte |
| QA2-F08R-013 | D10, D29 | Depósito con una anulada (período 1) y un borrador (período 2) | `GET billing/pending-deposits` | `invoiceToIssue` = la anulada, `Reissue` |
| QA2-F08R-014 | D16, D32 | Depósito con la entrada de placa ABC123 | `GET billing/pending-deposits?search=abc123` | El depósito, con `searchMatch.area: Entries` |
| QA2-F08R-015 | D30 | Depósito con entradas, salidas, levantes y terceros | `GET …/summary` | `header`, `merchandise` con totales, `entries`, `exits`, `parties` y `releases` |
| QA2-F08R-016 | D27 | — | `GET billing/pending/to-number` | 404 |

### 6.2 Navegador (I-08)

| ID | Regla | Pasos | Resultado esperado |
| --- | --- | --- | --- |
| QA2-F08R-021 | D6, D14 | Abrir una factura desde Facturas («Ver página de la factura») y desde Pagos (el N.º) | La página con breadcrumb, franja, dos columnas y pagos al pie; ⋮ sin «Enviar» |
| QA2-F08R-022 | D21, D22 | «Facturar» un período de almacenamiento; editar el detalle | Dos columnas; el detalle precargado como el legacy; queda guardado y sale en el PDF |
| QA2-F08R-023 | D7, D9 | Entrar a Pendientes con depósitos sin cliente; «Ver depósitos»; asignar uno | Dos pestañas; el aviso; el modal de F07; el depósito sale del diálogo |
| QA2-F08R-024 | D10, D11, D17 | Elegir un depósito con una anulada y un borrador; «Refacturar»; luego «Facturar» | Un botón; confirmación antes de refacturar; al terminar, el botón pasa al período siguiente |
| QA2-F08R-025 | D11, D16 | Buscar una placa de una entrada | El depósito con «contiene la coincidencia»; el panel abre «Entradas» |
| QA2-F08R-026 | D5, D12 | «Otros servicios»: una de contado y un borrador | «Asignar N.º SIIGO» y «Facturar»; el bloque de cada servicio |
| QA2-F08R-027 | D8, D13, D33, D35 | Facturas: cambiar de pestaña, chips Estado y Vencimiento, buscar | Sin borradores; contador por cobrar; el panel con «Registrar pago» |
| QA2-F08R-028 | D19, D20 | Pagos: pestañas; «Agregar pago» con un N.º SIIGO | Pestañas con icono; sin acciones; el pago queda en la factura y baja su saldo |
| QA2-F08R-029 | D18 | Recorrer Pagos, la página y los reportes | N.º primero, valores al final, saldo destacado |

QA2-F08M-011 a 019 de `PA1/` §6.2 se leen con este plan: 013 en la página (D6), 014 en la lista con panel (D8), 015 a 019 con dos pestañas, el aviso y sin seguimiento.

---

## 7. Fases

| Fase | Contenido | Criterio de salida | Estado |
| --- | --- | --- | --- |
| BE-B1 | Estados, detalle, «Editar», listas de Facturas sin Borrador, `due`, orden, contadores por cobrar, «Agregar pago»; migración | QA2-F08R-001 a 006 en PASA por API; compuertas de `PM/` §6.1 (acotadas) | Hecha el 2026-12-01 (BE `16c1db0`; §7.1) |
| BE-B2 | Pendientes unida, contadores, botón del período más antiguo, búsqueda con coincidencia, resumen ampliado | QA2-F08R-011 a 016 en PASA por API; igual | Hecha el 2026-12-01 (BE `c63c460`; §7.2) |
| FE-B1 | Página del detalle, «Facturar», «Editar», confirmación de refacturar, acciones y estados | Compuertas de `PM/` §6.2 (acotadas); lista de `PI/` §3 | Hecha el 2026-12-01 (FE `49b8ff4`; §7.3) |
| FE-B2 | `AppListDetail`, Pendientes con dos pestañas, paneles, aviso y búsqueda | Igual | Hecha el 2026-12-01 (FE `3c12192` y `905ccf1`; §7.4) |
| FE-B3 | Facturas como lista con panel, Pagos con pestañas y «Agregar pago», orden de columnas | Igual | Hecha el 2026-12-01 (FE `079588a`; §7.5) |
| Revisión | Revisión del usuario con la sesión simulada | Visto bueno | Hecha el 2026-12-01 con seis ajustes más: §12 (BE-B3 y FE-B4) |

BE-B1 y FE-B1 pueden correr en paralelo (el frontend copia el contrato de §2). Después, BE-B2 con FE-B2, y FE-B3 al final.

### 7.1 BE-B1 — Estados, detalle y listas de Facturas
- **Decisiones:** D2 a D4, D23 a D26, D33, D35, D38. **Endpoints:** C-F08-01 a C-F08-04 (sin `search`), C-F08-06 a C-F08-08, C-F08R-01, C-F08R-06 a C-F08R-08. **Migración:** `RemoveInvoiceSentState`.
- **Commit:** `feat(facturacion): seis estados de factura, detalle al facturar y editable, Facturas sin borradores (DEC-080, DEC-088, F08)`.
- **Estado:** hecha el 2026-12-01 (BE `16c1db0`, rama `f2/f08-operacion-facturas`, sobre `f652bf6`, con push).
  - **Qué quedó:** `InvoiceStatus` con seis estados. Salen `SentAt`, `Send()`, `SendInvoice*`, `PATCH invoices/{id}/send` y `sentCount` de las estadísticas; las condiciones «Borrador o Pendiente de aprobación» quedan en Borrador. `issue-draft` trae `detail` e `issue` lo guarda; `Invoice.UpdateDetail` acepta cualquier estado salvo Anulada. Las pestañas de Facturas usan `InvoiceTabs.ApplyTabFilters`: sin Borrador, `due` y los estados de `InvoiceListRules`, una clase pura. Las colas de Pendientes siguen con `ApplyCommonFilters`, que no excluye el Borrador. `GET invoices/receivable-counts` (`GetReceivableCounts`) y `GET invoices/payable` (`GetPayableInvoices`) van antes de `invoices/{id:guid}`. C-F08-06 suma `depositCustomerIdNumber` y `payments[].recordedByName`.
  - **Migración:** `RemoveInvoiceSentState`, como la genera `dotnet ef`: solo `DROP COLUMN sent_at` (D24 corregida, respuesta del usuario). Aplicada en la base local; `has-pending-model-changes` limpio.
  - **Compuertas (acotadas):** `dotnet build Wms.sln` sin errores. `Wms.Tests` 3152 → 3176, todas en verde (nuevas: `InvoiceRound2RulesTests` e `InvoiceListRulesTests`; la superficie suma `send` retirado y las dos rutas nuevas). `Wms.IntegrationTests` de Facturación, reportes y superficie: 299 → 304, todas en verde. En la base, 5 de esas 299 fallaron en la corrida conjunta y pasaron al correrlas aisladas. Nueva: `F08.InvoiceRound2Tests`, una prueba por endpoint nuevo o modificado. `InvoiceTabListsTests` se ajustó a D26: la consolidada se aprueba antes de listarse y el montacargas a crédito aparece en Facturas solo después de «Facturar». QA2-F08R-001 a 006 en PASA por API, con esas pruebas sobre HTTP y Postgres migrado, como en BE-A. `git grep` de `Sent` y `PendingApproval` limpio en el backend; solo queda la guardia de `BillingControllerSurfaceTests`, que comprueba que `SendInvoice` no vuelva. La suite completa corre en I-08.
  - **Precisiones del contrato** (ya en las fichas de §2.2): `serviceCategory` de C-F08R-08 usa `InvoiceServiceCategory` (`Bascula`, `GuiaSalida`, `Montacargas`, `Almacenamiento`), como Pagos; `due` cuenta solo las facturas por cobrar; `sortField=date` es un alias de la fecha de cada pestaña; el mensaje de `issue` para otro estado es «Solo se facturan facturas en borrador.». Validaciones de `payable`: sin `search`, 400 «Digite el N.º SIIGO o el destinatario a buscar.»; con más de 50 caracteres, 400 «La búsqueda no puede superar 50 caracteres.». `dueDate` va como fecha (`yyyy-MM-dd`, día de Colombia).
  - **Para FE-B3 e I-08:** `PATCH invoices/{id}` con `detail` en una Anulada responde 400 «No se puede editar el detalle de una factura anulada.». `status=Sent` o `status=PendingApproval` responden 400 como cualquier valor desconocido. El montacargas a crédito («Requiere factura») nace en Borrador y vive en Pendientes hasta «Facturar»; el «No aplica» nace Pagado y sigue en Facturas. `GET reports/statistics` ya no trae `sentCount`: `F/features/reports/types/index.ts:36` y `F/pages/reports/statistics.vue:111` lo leen y se ajustan en I-08 (1).
  - **Para staging (D24):** antes de desplegar, revisar si hay facturas en `Sent` o `PendingApproval`; un valor que el enum ya no tiene hace fallar la lectura de esa factura.

### 7.2 BE-B2 — Pendientes y búsqueda
- **Decisiones:** D5, D10, D16, D27 a D30, D32. **Endpoints:** C-F08M-01 a C-F08M-03, C-F08-17, C-F08-31 y `search` en C-F08-01 a C-F08-04.
- **Commit:** `feat(facturacion): pendientes en dos colas, búsqueda en el detalle y resumen del depósito ampliado (DEC-080, DEC-088, F08)`.
- **Estado:** hecha el 2026-12-01 (BE `c63c460`, rama `f2/f08-operacion-facturas`, sobre `16c1db0`, con push). Sin migración: `has-pending-model-changes` limpio.
  - **Qué quedó:** `PendingQueues.ReasonOf` y `ActionFor` (reglas puras); C-F08M-02 une `OtherServices` y `ToNumberQueue` con `reason`, `action`, `paymentMethod` (método del primer pago en la de contado; `null` en el borrador), el filtro `reason` (varios) y `search`; se borra `GetToNumberPending` y sale `GET pending/to-number` (404; la superficie lo vigila). C-F08M-01 devuelve `{ storageDeposits, otherServices, assignments, total }`. `PendingDepositReasons.Evaluate` toma el período pendiente más antiguo por inicio (D29). `DetailSearch` (puro) normaliza el término, compara sin mayúsculas ni tildes y elige la primera coincidencia por área; lo usan `PendingDepositSearch` (depósitos, en memoria, con los datos relacionados leídos en lote), `PendingServiceRows.SearchCandidates` (otros servicios) e `InvoiceTabSearch` (Facturas, que filtran en SQL con `unaccent` + `ILIKE` sobre los mismos campos). C-F08-31 se reescribe con la forma de §2.2 y lee lo de Comercio Exterior: terceros con `DepositDetailStakeholdersBuilder`, neto de las entradas con `ManifestDeducedWeightsLookup` (DEC-057), salidas con `DepositDispatchReader`, mercancía con `NationalizationBalance` (en `DepositSummaryMerchandise`, puro) y el valor en COP con `DepositCargoValueCop`, que ahora comparte la ficha por CPI (antes era privado en `GetDepositBillingHandler`).
  - **Compuertas (acotadas):** `dotnet build Wms.sln` sin errores (sin advertencias nuevas en lo tocado). `Wms.Tests` 3176 → 3216, todas en verde (nueva `DetailSearchTests`; `PendingQueuesTests`, `PendingDepositReasonsTests` y la superficie ajustadas a D27 y D29). `Wms.IntegrationTests` de Facturación y reportes (filtro `Billing|Reports`): 302 → 304, todas en verde; el «antes» se deduce de los cambios (sale la prueba de «Por numerar», entran `ToNumber_IsRetired`, la búsqueda de depósitos y el resumen), no de una corrida. `search` se prueba en las pruebas de cada pestaña (`InvoiceTabListsTests`). QA2-F08R-011 a 016 en PASA por API con esas pruebas sobre HTTP y Postgres migrado. En 011, la anulada es de báscula y no de guía: la regla de la cola no mira el servicio (`PendingQueuesTests` la cubre en su parte pura). La suite completa corre en I-08.
  - **Precisiones del contrato:** `search` se recorta; vacío = sin búsqueda; 1 o más de 100 caracteres → 400 «La búsqueda debe tener entre 2 y 100 caracteres.». `searchMatch` es `null` sin búsqueda. Áreas por lista: depósitos, `Header` (N.º, documento comercial, manifiesto DIAN), `Merchandise` (producto, embalaje), `Entries` (tiquete y placa de las entradas vigentes), `Exits` (salida, guía, tiquete y placa de las salidas confirmadas o completadas), `Parties` (nombre y NIT del cliente y los terceros), `Invoice` (nombre y NIT del «Facturar a» de los períodos pendientes); otros servicios, `Header` (la operación: tiquete, placa, conductor, guía, salida), `Merchandise` (la de la guía), `Invoice` (NIT del destinatario); Facturas › Báscula y › Montacargas, solo `Header` (en Montacargas, la placa y el rótulo del tipo de vehículo); › Guía, `Header` y `Merchandise`; › Almacenamiento, `Header` (depósito, carta porte), `Parties` (cliente del depósito, nombre o NIT) e `Invoice` (período: el término como fecha `dd/MM/yyyy`, `d/M/yyyy` o `yyyy-MM-dd` coincide con el período que la contiene; `text` = «dd/MM/yyyy – dd/MM/yyyy»). En depósitos, `reasonCounts` se cuenta con la búsqueda aplicada. C-F08-31 suma `warehouseStorageId`; `merchandiseTotals.*.quantity` es `null` si los productos tienen embalajes distintos (CHG-69); el peso siempre se suma; `entries[].date` y `exits[].date` son fechas de Colombia. El peso despachado y el por nacionalizar son proporcionales a la cantidad (la regla de la ficha por CPI); el nacionalizado, el de los levantes.
  - **Para FE-B2:** salieron del resumen `totalEntries`, `totalQuantity`, `totalWeight`, `productBreakdown`, `dispatches` y `totalCurrentStock`; solo los leían `DepositSummaryDrawer` y `DepositSummaryDialog` (este último sin uso), que salen en I-08 (2). La pestaña «Documentos» de D11 no tiene datos en C-F08-31 (D30 no los pide): el documento comercial va en `header`. El contrato detallado está también en la nota `be-b2-contrato-para-fe.md` de la carpeta compartida de la sesión.
  - **Para FE-B3:** `search` y `searchMatch` en las cuatro pestañas como arriba; los chips (`status`, `due`, `recipient`, orden) se combinan con `search`.
  - **Para I-08:** `pending.http.ts` sin `to-number` y con `reason`, `action`, `paymentMethod` y `searchMatch`; `pendingCountsSchema` con las cuatro llaves; el resumen de C-F08-31 con la forma nueva. `GET pending/counts` ya no trae `toNumber`, `approvedToSend` ni `overdue`: el contador del menú usa `total`.

### 7.3 FE-B1 — Página del detalle y «Facturar»
- **Decisiones:** D2 a D4, D6, D14, D15, D17, D21, D22. **Commit:** `feat(facturacion): detalle de factura en página, detalle editable al facturar y confirmación de refacturar (DEC-080, F08)`.
- **Estado:** hecha el 2026-12-01 (FE `49b8ff4`, rama `f2/f08-operacion-facturas`, con push), con datos simulados.
  - **Qué quedó:** `/billing/invoices/[id]` reescrita como el lienzo (migas con `usePageBreadcrumb`, encabezado con ⋮ «Más acciones», franja de montos, dos columnas y «Pagos» con «Registrado por»), en `MAQUETACION_PAGES`; seis estados y sin «Enviar» en contrato, etiquetas, reglas y simulados; `invoice-action-rules.ts` con D14 y D15 (`invoiceMenuActions`); `InvoiceActionHost` reúne los diálogos; «Facturar» con «Detalle» y a dos columnas en `large` (a 1280 px la columna izquierda mide 740 px y las líneas caben); «Editar» = `InvoiceDetailEditDialog` (sale `InvoiceNotesDialog`); la confirmación de D17 en «Depósitos por facturar» (`utils/reissue-confirm.ts`). Contrato C-F08-06 con `depositCustomerIdNumber` y `payments[].recordedByName` (decisión del orquestador del 2026-12-01, pedida también a BE-B1), «—» si son nulos.
  - **Compuertas (acotadas):** Vitest de Facturación y guardias 194 → 203 en verde (37 archivos); eslint de lo tocado sin errores (5 avisos previos de `AppBreadcrumb.vue`); `yarn build` código 0. Lista de `PI/` §3 pasada en la página, «Facturar», «Editar» y la confirmación: sin excepciones nuevas (PI-12, la de `DEC-088`). Capturas en claro y oscuro fuera de git, en la carpeta de notas de la sesión.
  - **Para FE-B2:** el botón del panel del depósito (D10) confirma con `reissueConfirmFor` y `reissueConfirmText` antes de refacturar, como `PendingDepositsTab.vue`; las acciones del borrador (D15) salen de `invoiceMenuActions(factura)` y se abren con `InvoiceActionHost` (`view` lo decide quien lo usa); `pendingPeriodAction` solo da «Facturar» en Borrador.
  - **Para FE-B3:** el panel de la factura (D13) usa `invoiceMenuActions(factura)` con «Ver detalle» → `router.push('/billing/invoices/{id}')` y `InvoiceActionHost`; hoy Facturas ya navega a la página desde la fila y desde el drawer, que solo queda para `?id=`. El simulado de las cuatro listas todavía devuelve borradores (D26 en el simulado es de FE-B3). Salen con el drawer `InvoicePaymentsSection.vue` y el uso de `INVOICE_STATUS_OPTIONS` con seis estados.
  - **Para I-08:** `invoice.http.ts` sin `send`; `detail` en C-F08-07/08 y C-F08R-06, y los dos campos nuevos de C-F08-06, del backend de BE-B1; la página sale de `MAQUETACION_PAGES`; `InvoiceStatusBadge` ya lee el contrato nuevo (`CorrectionResultDialog` le pasa textos y cae al rótulo tal cual); `InvoiceTimeline` ya no recibe `sentAt`; lo legado con `Sent` (`types/invoice.ts`, `billing-service.ts`, `useInvoiceActions.ts`, `InvoiceActionsDialog.vue`, `DepositInvoiceHistoryTable.vue`, `invoice-action-rules-legacy.ts`) se borra en I-08 (2).

### 7.4 FE-B2 — Pendientes como lista con panel
- **Decisiones:** D1, D5, D7, D9 a D12, D16, D34, D36, D37. **Commit:** `feat(facturacion): Pendientes como lista con panel, aviso de depósitos sin asignar y búsqueda en el detalle (DEC-080, DEC-088, F08)`.
- **Estado:** hecha el 2026-12-01 (FE `3c12192`, sobre `49b8ff4`, y `905ccf1`, que la alinea con el contrato real de BE-B2; rama `f2/f08-operacion-facturas`, con push), con datos simulados.
  - **Qué quedó:** `F/components/app/AppListDetail.vue` (D36: `listbox` con clic y ↑ ↓ / Inicio / Fin, fila marcada, `?id=` leído y escrito, pie «Mostrando {n} de {N} · ↑ ↓ para moverte», paginador compacto de 25 en el servidor, panel vacío de una línea y, bajo `lg`, panel a pantalla completa con «Volver») y `AppFilterChip.vue` (chip «{rótulo}: {valor}» con `Popover`: varias opciones, una o texto). `/billing` con dos pestañas con contador y «Exportar» (D7), sin ayuda ni seguimiento; `PendingListFilters.vue` (búsqueda de D16 y chips «Motivo», «Facturar a» y «Orden» de D34, con «{n} resultados» y «Limpiar»); `usePendingListState` (espera de 300 ms, página 1 al filtrar). `PendingDepositPanel.vue` (D10, D11: un botón sobre el período más antiguo con «Período …» y «1 de n», ⋮ con `invoiceMenuActions` sin «Facturar» (D15), franja de datos, «Períodos y facturas» con el período del botón marcado y su total, pestañas Mercancía con Levantes, Entradas, Salidas y Terceros y documentos; la coincidencia abre su pestaña y la marca con un punto). `OtherServicePanel.vue` (D12: lee C-F08-06; «Facturar» o «Asignar N.º SIIGO»; «Entrada de báscula», «… y pago», «Guía de salida y salida relacionada» con «Mercancía despachada», «Servicio de montacargas»). `PendingAssignmentsNotice.vue` y `PendingAssignmentsDialog.vue` (D9, con `useBillingDeposits` y el modal de F07). D37: `?tab=to-number` → «Otros servicios»; `?tab=assignments` → «Depósitos» con el diálogo abierto; `?id=` se suelta al cambiar de pestaña. Contratos: `searchMatchSchema` en `contracts/invoice.ts`; C-F08M-01, C-F08M-02, C-F08-17 y C-F08-31 con la forma real de BE-B2 (§7.2). Simulados: `mocks/detail-search.ts` (`applyDetailSearch`, como `DetailSearch`), «Otros servicios» unida, contadores de D28, D29 y el resumen nuevo. Salen `ToNumberPendingTab`, `AssignmentsPendingTab`, `PendingFollowUpLinks`, `PendingDepositExpansion` (con su prueba), `DepositSummaryDrawer` y `pendingPeriodAction`, tras `git grep`.
  - **Compuertas (acotadas):** Vitest de Facturación, guardias y `AppListDetail` 203 → 219 en verde (38 archivos; sale la prueba de la fila expandida (3) y entran `AppListDetail.spec.ts` (7), `pending-page.spec.ts` (7) y 7 casos en las de motivos, colas y simulados); eslint de lo tocado sin errores; `yarn build` código 0. Lista de `PI/` §3 pasada en las dos pestañas, los dos paneles y el aviso con su diálogo: sin excepciones nuevas (las de `DEC-088`); detalle por punto y capturas (claro, oscuro y 375 px) en la carpeta de notas de la sesión (`fe-b2-revision-pi.md`, `fe-b2-capturas/`).
  - **Diferencias con el lienzo para la revisión del usuario:** el botón del período va solo en el panel, como el lienzo (D10 dice «en el panel y en la fila»; un botón dentro de una opción del `listbox` choca con el teclado); sin la franja de cinco indicadores de la pestaña Mercancía (D11 no la pide y repetiría la fila de total); el «Aviso» de la fila es el `AppAlertIcon` de la tasa; la coincidencia dice «Contiene la coincidencia en {área}: {texto}» (D16); el chip «Facturar a» es de texto, como el filtro `billTo`.
  - **Para FE-B3:** reusar `AppListDetail` (`v-model:selected`, `v-model:page-index`, slots `toolbar`, `filters`, `item`, `panel`; `?id=` ya cumple D37), `AppFilterChip`, `searchMatchSchema`, `utils/search-match.ts` (`searchMatchText`, `searchParam`; el área `Invoice` se lee «la factura») y `applyDetailSearch` de `mocks/detail-search.ts` para `search` en el simulado de Facturas. En las pestañas de la barra, la regla `flex: 1 1 auto` de `pages/billing/index.vue` evita las flechas de la `TabList` por un desborde subpíxel. `class="text-right"` de `Column` no alinea la celda (el tema le gana): los paneles lo refuerzan con una regla local (D18).
  - **Para I-08:** `pending.http.ts` con la forma de §7.2 (los esquemas ya la tienen); el aviso y su diálogo ya usan la fuente real de los depósitos sin asignar; `/billing` sale de `MAQUETACION_PAGES` y pasa a `PATTERN` con `DEC-088`; sin uso que borrar en I-08 (2): `DepositSummaryDialog.vue`, `useDepositSummary.ts`, `types/deposit-summary.ts` y `PendingDepositsFilters.vue` (huérfano desde FE-A3). `text-right` en las celdas de `DataTable` falla en toda la app: conviene una regla global.

### 7.5 FE-B3 — Facturas y Pagos
- **Decisiones:** D8, D13, D18 a D20, D33, D35, D37 a D39. **Commit:** `feat(facturacion): Facturas como lista con panel y Pagos por servicio con agregar pago (DEC-080, DEC-088, F08)`.
- **Estado:** hecha el 2026-12-01 (FE `079588a`, sobre `905ccf1`, rama `f2/f08-operacion-facturas`, con push), con datos simulados.
  - **Qué quedó:** `/billing/invoices` sobre `AppListDetail`, sin borradores: cuatro pestañas con el contador por cobrar (C-F08R-07, `useInvoiceReceivableCounts`), «Exportar», `InvoiceListFilters.vue` (búsqueda con el texto de cada pestaña y chips «Estado» sin Borrador, «Destinatario», «Vencimiento» y «Orden»; cada pestaña guarda sus filtros; la búsqueda y el destinatario esperan 300 ms), `InvoiceListRow.vue` (N.º y pendiente; destinatario · referencia y estado; «Vence {fecha}» en rojo si está vencida; la coincidencia) e `InvoicePanel.vue` (D13: N.º, estado, «Ver página de la factura», referencia, destinatario y, en almacenamiento, el cliente del depósito; «Pendiente» con «Registrar pago» y el ⋮ de `invoiceMenuActions` sin repetir el botón; franja «Creada · Vencimiento · Total · Retenciones»; el bloque del servicio; «Pagos · {n}» con «Pendiente» al pie). `InvoiceServiceBlock.vue` reúne los bloques de D12 (los saca de `OtherServicePanel`) y usa `InvoiceOperationSection` en almacenamiento. D37: `?tab=`, `?status=` (sin Borrador) e `?id=` (sin `?tab=`, abre la pestaña de la factura). `/billing/payments`: pestañas por servicio con el icono de su módulo (`fas`: `weight-scale`, `right-from-bracket`, `dolly`, `warehouse`), `serviceCategory` por pestaña y `?tab=`, columnas Factura · Fecha · Destinatario · Método · Referencia · Comprobante · Monto, el N.º como enlace a `/billing/invoices/{id}` (también «No aplica») y `PaymentAddDialog.vue` (D20, D38: `AppSearchSelect` sobre `payable`, resumen con el saldo, «Registrar pago» o «Pago completo» que abren `InvoicePaymentDialog`). Utilidades puras en `utils/invoice-list.ts`. Contrato: `searchMatch` en las cuatro filas, `search` y `due` en las consultas, `invoiceReceivableCountsSchema` y `payableInvoiceSchema`. Simulado: sin Borrador (400 con `status=Draft`), `due` como §7.1, `search` con las áreas de §7.2 (el período de almacenamiento con `fallback` en `applyDetailSearch`), orden `date`/`dueDate`/`pendingAmount`, `receivableCounts` y `payable`. D18: N.º primero y valores al final en los cobros por servicio y en las facturas del reporte por CPI (pantalla y Excel), en el Excel de Facturas, y la alineación a la derecha en las tablas de la página. Salen, tras `git grep`: `InvoiceDetailDrawer`, `InvoicePaymentsSection`, las cuatro `Invoice*Table.vue`, `InvoiceNumberStatusCell`, `InvoiceAmountCell`, `InvoiceRecipientCell`, `utils/invoice-columns.ts`, `invoiceRowActions` y `useInvoiceModalityOptions` (con su prueba de tablas).
  - **Defectos corregidos en la fase:** al cambiar de pestaña, `keepPreviousData` pintaba las filas de la anterior con la referencia de la nueva (ahora solo dentro de la misma pestaña; prueba de regresión); `AppListDetail` reescribía la ruta sin `?tab=` al soltar la fila; a 375 px las pestañas de Pagos desbordaban la página.
  - **Compuertas (acotadas):** Vitest de Facturación, guardias y `AppListDetail` 219 → 233 en verde (40 archivos; sale `invoice-tab-tables.spec.ts` (5) y un caso de `invoiceRowActions`; entran `invoice-list.spec.ts` (10), `invoices-list-page.spec.ts` (7) y `payments-page.spec.ts` (3)). La corrida conjunta termina con 2 rechazos no manejados que Vitest atribuye a `invoice-issue-dialog.spec.ts` (FE-B1; su `afterEach` vacía el `body` sin desmontar); no salen al correr ese archivo solo ni con `test/components/billing`. eslint de lo tocado sin errores; `yarn build` código 0. Lista de `PI/` §3 pasada en Facturas, Pagos, los reportes y la página: sin excepciones nuevas (las de `DEC-088`); detalle por punto, diferencias con el lienzo y capturas (claro, oscuro y 375 px) en la carpeta de notas de la sesión (`fe-b3-revision-pi.md`, `fe-b3-capturas/`).
  - **Diferencias con el lienzo para la revisión del usuario:** «Registrar pago» no se repite en el ⋮; «Pagos» sin «Retenciones» en su encabezado (está en la franja); el bloque de almacenamiento es la sección «Servicio» de la página, con el cliente del depósito en el encabezado; el contador de la pestaña es el de por cobrar (D35); `?id=` de una factura fuera de la página actual abre su pestaña con el panel vacío; en el reporte por CPI, «#» va después del N.º.
  - **Para I-08:** `invoice.http.ts` con `search`, `due`, `receivable-counts` y `payable` (la fuente ya tiene `receivableCounts()` y `payable(search)`); `/billing/invoices` y `/billing/payments` salen de `MAQUETACION_PAGES` y pasan a `PATTERN` con `DEC-088`; la fuente simulada aún tiene `modalities()` sin uso (salió el filtro «Modalidad» con la tabla); conviene desmontar los diálogos en el `afterEach` de `invoice-issue-dialog.spec.ts`; y una regla global para `text-right` en las celdas de `DataTable` (Facturas, Pendientes y la página la refuerzan con reglas locales).

### 7.6 Revisión del usuario
Con FE-B1 a FE-B3 cerradas y con push, el usuario revisa con `yarn dev` y `?roles=Admin,Billing`: `/billing` (las dos pestañas, los paneles, el aviso y la búsqueda), `/billing/invoices` (lista con panel), `/billing/invoices/{id}` (la página), «Facturar» y `/billing/payments`.

### 7.7 Cambios a I-08 (`P08/` §13; `PA1/` §7.6)
- **I-08 (1):** fuentes http de lo nuevo y lo cambiado (C-F08R-06 a 08, `search`, `due`, el resumen ampliado); `pending.http.ts` sin `to-number`; `invoice.http.ts` sin `send` ni `to-invoice-counts`; QA2-F08R-021 a 029 en el navegador.
- **I-08 (2):** menú de `PA1/` D18 con el contador `total` de D28; se borran `SendInvoice` en el frontend, el drawer, las tablas de Facturas sin uso, `DepositSummaryDrawer`, `PendingDepositExpansion` y las pestañas retiradas, cada archivo tras `git grep`; `DEC-088` en las guardias.

---

## 8. Riesgos

| # | Riesgo | Mitigación |
| --- | --- | --- |
| R1 | Quitar dos valores del enum rompe a quien lea `Sent` o `PendingApproval` (reportes, PDF, el trabajo de mora, el frontend) | D23 lista los lugares; `git grep` en los dos repos antes de cerrar BE-B1 y FE-B1; la migración convierte lo que haya (D24) |
| R2 | La búsqueda en el detalle sobre entradas, salidas y terceros es lenta en listas grandes | `DetailSearch` filtra con `EXISTS` sobre las tablas relacionadas, después de los chips y con la paginación del servidor; mínimo 2 caracteres |
| R3 | La lista con panel se queda corta en pantallas angostas | `AppListDetail` abre el panel a pantalla completa bajo `lg` (D36); verificación a 1280 px y a 375 px |
| R4 | Facturas sin borradores deja sin «Cambiar destinatario» ni «Anular» al borrador | Se hacen desde Pendientes: el destinatario en «Facturar» y «Anular» en el ⋮ del panel (D15) |
| R5 | Editar el detalle de una factura facturada cambia lo impreso | Lo pidió el usuario (D4); queda en la auditoría, como las observaciones |

---

## 9. Fuera de alcance

- Las reglas de dinero, los pagos, «Refacturar» y los reportes: no cambian (salvo el orden de columnas de D18).
- Anular una factura con pagos (D3).
- Colas para Aprobada o Vencida: se consultan en Facturas (D33).

---

## 10. Cambios a otros documentos del hub (se aplican al aprobarse este plan)

1. **`D/contexto/decisiones.md`**, después de `DEC-087`: «**DEC-088 — Facturación: seis estados, detalle en página y listas con panel** (2026-12-01). La factura tiene seis estados: Borrador, Aprobada, Pago parcial, Pagada, Vencida y Anulada; salen Enviada y Pendiente de aprobación. Pendientes, la pantalla de inicio de Facturación, queda con dos colas (depósitos por facturar y otros servicios por facturar, que une los borradores a crédito y las de contado sin N.º SIIGO) y un aviso para los depósitos sin cliente o tipo; Facturas muestra solo facturas facturadas. Las dos son una lista con panel de detalle, con chips de filtro y búsqueda en el detalle, y el detalle de una factura es una página. Son excepciones aprobadas a PI-03 (búsqueda global y chips en lugar de filtros por columna), PI-12 (detalle en página) y PI-13 (panel en lugar de fila expandible), solo en Facturación. Reemplaza `DEC-087` en el número de colas. Fuente: el usuario, 2026-12-01 (`planes/sprint-11/qa-manual/hallazgos-UA-F08.md`). Plan: `planes/sprint-11/f08-operacion-facturas/plan-cerrado-f2-f08-ajustes-ronda-2-2026-12-01.md`.»
2. **`D/contexto/decisiones.md`**, en `DEC-087`: al final, «*Las colas pasaron a dos con `DEC-088`.*»
3. **`PI/` §4**, fila de F08 (en I-08 (2), junto con `PA1/` §10 (2)): las excepciones aprobadas de F08 son las de `DEC-088` (PI-03, PI-12, PI-13 en Pendientes y Facturas) y D18 de este plan (orden de las columnas de dinero en Facturación).

---

## 11. Estado

Propuesto y aprobado el 2026-12-01 («Apruebo el plan»). `DEC-088` agregada a `contexto/decisiones.md` y la nota en `DEC-087`. Fases en §7.

---

## 12. Ajustes de la revisión del usuario (2026-12-01)

La revisión de §7.6 pidió seis ajustes más, con una captura de la página del detalle (los pagos se salen del contenedor) y un mockup nuevo de esa página, el lienzo «Detalle de factura — PrimeVue Aura» (`https://claude.ai/artifact/EMGBBH5kCcoLjqk6zPeAF4`, artboard `Main`), que manda en su estructura (PI-31). Dos respuestas del usuario cierran sus dudas (D41 y D45). Van antes de I-08, en la misma rama, en dos fases que pueden correr en paralelo: **BE-B3** (anular un pago) y **FE-B4** (el resto). Sin migración.

### 12.1 Decisiones

| # | Decisión | Fuente |
| --- | --- | --- |
| D40 | **Lista con altura mínima y desplazamiento infinito** en Pendientes y Facturas: `AppListDetail` (D36) ocupa el alto disponible de la ventana, con un mínimo de 32rem; la lista de la izquierda tiene su propio desplazamiento vertical y carga la página siguiente (25) al llegar al final, con un indicador de carga de una línea; el panel de la derecha se queda fijo a la vista. Sale el paginador; el pie sigue «Mostrando {n} de {N} · ↑ ↓ para moverte» y ↑ ↓ siguen la selección hacia lo que se va cargando. Reemplaza el paginador de D36 | Usuario, ajuste 1 |
| D41 | **Destinatario y cliente en dos líneas** en cada fila de las dos listas: «Facturar a {nombre}» con «NIT {n}» y «Cliente {nombre}» con «NIT {n}». Sin cliente del depósito (Báscula, Guía y Montacargas), solo la línea del destinatario. Si el cliente es el mismo destinatario, las dos líneas igual (el usuario pidió ver los dos) | Usuario, ajuste 2; `DEC-002` en el caso sin cliente |
| D42 | **Página del detalle con el encabezado del detalle de depósito de CE** (`F/features/foreign-trade/components/DepositDetailHeader.vue`): una tarjeta con el título («Factura {N.º}» o los de `PA1/` D33) y el `InvoiceStatusBadge`; debajo «{servicio} · {facturar a} · NIT {n} · {n} depósitos»; a la derecha «Volver» y el menú «Acciones» (D44), como en CE; dentro de la tarjeta, el aviso de una línea cuando corresponde («Esta factura está en borrador y aún no tiene número SIIGO.»; el de tasa pendiente) y la franja de montos con **«{n} % pagado»** y su barra de progreso. Debajo, **dos columnas**: a la izquierda «Servicio», «Líneas», «Retenciones» y **«Pagos» (dentro de la columna, ya no a todo el ancho, que es lo que se salía del contenedor)**; a la derecha «Datos de la factura» (con las iniciales del cliente y del «Facturar a» junto a su nombre, como el lienzo), «Resumen» e «Historial». Reemplaza la forma de D6; el contenido de cada sección no cambia | Usuario, ajuste 3; lienzo `Detalle de factura — PrimeVue Aura` |
| D43 | **Iconos en las pestañas** de Pendientes y Facturas, como Pagos (D39): Facturas, el icono de cada servicio que ya usa Pagos; Pendientes, «Depósitos por facturar» con el de almacenamiento y «Otros servicios por facturar» con un icono de lista de servicios (`fa-layer-group`). Una sola constante de iconos por servicio en `F/features/billing/utils/`, que usan las tres pantallas | Usuario, ajuste 4 |
| D44 | **Una línea de ayuda bajo «Buscar en el detalle»**, en texto pequeño atenuado, que dice dónde busca: Depósitos por facturar, «Busca también en las entradas, salidas, mercancía, terceros y documentos de cada depósito.»; Otros servicios, «Busca también en la entrada de báscula, la guía y su salida, el montacargas y el destinatario.»; Facturas, «Busca también en los datos del servicio de cada factura: {los campos de D16 de la pestaña}.». Es una excepción acotada a «sin línea de ayuda» de D7: solo bajo la búsqueda | Usuario, ajuste 5 |
| D45 | **«Registrar pago» abre un menú** (como el tipo de operación de la cola de Báscula, `F/features/weighbridge/components/WeighbridgeOperationTypeMenu.vue`) con **«Pago completo en efectivo»**, **«Pago completo por transferencia»** y **«Otro valor»**. Los dos primeros registran al instante el saldo por cobrar (C-F08-12, con el método, fecha de hoy y sin referencia) y avisan con un `Toast` «Pago de {valor} registrado en {método}.»; «Otro valor» abre el modal de hoy (`InvoicePaymentDialog`). **Sale «Pago completo» del menú ⋮** (D14). Rige en el panel de Facturas y en la página (su menú «Acciones» lleva el mismo grupo bajo «Registrar pago»); en «Agregar pago» de Pagos (D20) sigue el modal | Usuario, ajuste 6 y «Un ítem por método (Recomendada)» |
| D46 | **Anular un pago** (corrige D3: hasta hoy no había cómo reversar un pago). En la tabla de pagos de la página y del panel, por fila, «Anular pago» (botón de solo icono `danger` con tooltip) abre `ReasonDialog` (motivo de 10 a 500 caracteres). El pago queda **anulado, no se borra**: estado `Rejected` con el motivo en `RejectionReason` (ya existen en `InvoicePayment`, `BD/Entities/Billing/InvoicePayment.cs:13`, `:24`; sin migración). La factura recalcula su saldo y su estado (`RefreshStatus`, con los pagos efectivos) y el estado financiero del cliente del depósito (`P08/` D53); la auditoría lleva «Anulación de pago: {motivo}». En la tabla, el pago anulado se ve atenuado con un `Tag` «Anulado» y su motivo en el tooltip, y no suma. Pagos (`/billing/payments`) lo muestra con el mismo `Tag`. No se anula un pago de una factura Anulada ni uno ya anulado | Usuario: «Sí, anular pago (Recomendada)» |
| D47 | **Al anular el único pago de una de contado** (Báscula o Guía, nacida Pagada sin aprobación), `RefreshStatus` ya la devuelve a Borrador (`BD/Entities/Billing/Invoice.cs`, regla «De contado … sin pagos efectivos → Borrador»): sale de Facturas y aparece en Pendientes › Otros servicios como borrador a crédito. Se conserva esa regla; el `Toast` lo dice: «Pago anulado. La factura volvió a Pendientes.» | `DEC-002`; código |

### 12.2 Contrato

| ID | Endpoint | Cambio | Fase |
| --- | --- | --- | --- |
| C-F08R-09 | `POST billing/invoices/{invoiceId}/payments/{paymentId}/void` | nuevo (D46) | BE-B3 |
| C-F08-06 | `GET billing/invoices/{id}` | `payments[]` suma `status` (`Verified` o `Rejected`) y `voidReason` (el `RejectionReason`), si no los trae | BE-B3 |
| C-F08-14 | `GET billing/payments` | la fila suma `status` y `voidReason`, si no los trae | BE-B3 |
| C-F08-04 | `GET billing/invoices/storage` | la fila (`StorageInvoiceRowDto`) suma `depositCustomerIdNumber: string \| null`, el NIT del cliente del depósito, como en C-F08-06 (D41; ajuste del orquestador, `DEC-002`) | BE-B3 |
| C-F08-12 | `POST billing/invoices/{invoiceId}/payments/full` | sin cambios: el frontend lo llama sin modal (D45) | — |

**C-F08R-09 · anular un pago.** **Petición:** `{ "reason": "Pago registrado por error." }`. **Respuesta 200:** el detalle de la factura (`InvoiceDetailDto`, como `issue`). **Errores:** 404 si la factura o el pago no existen o el pago no es de esa factura; 400 «El motivo debe tener entre 10 y 500 caracteres.»; 400 «El pago ya está anulado.»; 400 «No se pueden anular pagos de una factura anulada.». **Zod:** `paymentVoidRequestSchema`; `invoicePaymentSchema` suma `status` y `voidReason`.

### 12.3 Archivos

- **BE-B3:** `BD/Entities/Billing/InvoicePayment.cs` (`Void(reason)`, que acepta un pago verificado, a diferencia de `Reject`); `BA/Billing/Commands/VoidPayment/*` (nuevo: valida, anula, `RefreshStatus` con los pagos efectivos, refresca el estado financiero del cliente del depósito como `RecordPaymentHandler`, auditoría); `GetInvoiceById` y `GetPayments` (`status`, `voidReason`); `BillingController.cs` (ruta nueva); pruebas.
- **FE-B4:** `F/components/app/AppListDetail.vue` (D40) y su prueba; las filas de `PendingDepositsTab.vue`, `OtherServicesPendingTab.vue` e `InvoiceListRow.vue` (D41); `F/pages/billing/invoices/[id].vue` y sus componentes (D42); `utils/billing-service-icons.ts` (nuevo, D43) y las pestañas de `/billing`, `/billing/invoices` y `/billing/payments`; los filtros de las dos listas (D44); `InvoiceRegisterPaymentMenu.vue` (nuevo, D45), `invoice-action-rules.ts` (sale «Pago completo» del ⋮); la tabla de pagos de la página y del panel con «Anular pago» (D46) y `contracts/invoice.ts` (§12.2); el `Tag` «Anulado» en Pagos; los simulados (anular un pago recalcula la factura simulada, D47).

### 12.4 Casos QA

| ID | Regla | Pasos | Resultado esperado | Fase |
| --- | --- | --- | --- | --- |
| QA2-F08R-031 | D46 | C-F08R-09 sobre un pago verificado de una Aprobada con dos pagos | 200; el pago `Rejected` con su motivo; el saldo sube; la factura pasa a Pago parcial | API (BE-B3) |
| QA2-F08R-032 | D46 | C-F08R-09 otra vez sobre el mismo pago; con motivo de 5 caracteres; sobre un pago de una Anulada | 400 con cada mensaje | API (BE-B3) |
| QA2-F08R-033 | D47 | C-F08R-09 sobre el único pago de una báscula de contado | La factura en Borrador; aparece en C-F08M-02 como borrador a crédito | API (BE-B3) |
| QA2-F08R-041 | D40, D41, D43, D44 | Recorrer Pendientes y Facturas con muchas filas | Altura mínima; la lista desplaza sola y carga más al final; dos líneas de destinatario y cliente; iconos en las pestañas; la ayuda bajo la búsqueda | Navegador (FE-B4 e I-08) |
| QA2-F08R-042 | D42 | Abrir la página de una consolidada y de una de báscula, en claro y oscuro, a 1280 y 375 px | Encabezado como CE con «Volver» y «Acciones», «% pagado», pagos dentro de su columna, nada se sale del contenedor | Navegador |
| QA2-F08R-043 | D45 | En el panel de Facturas: «Registrar pago» › «Pago completo en efectivo»; en otra, «Otro valor» | El primero registra sin modal y avisa; el segundo abre el modal; el ⋮ ya no tiene «Pago completo» | Navegador |
| QA2-F08R-044 | D46, D47 | Anular un pago en la página; anular el de una de contado | El pago atenuado con «Anulado»; saldo y estado al día; la de contado vuelve a Pendientes | Navegador |

### 12.5 Fases

| Fase | Contenido | Criterio de salida | Estado |
| --- | --- | --- | --- |
| BE-B3 | Anular un pago (C-F08R-09) y `status` y `voidReason` en el detalle y en Pagos; `depositCustomerIdNumber` en la fila de Almacenamiento (C-F08-04, D41) | QA2-F08R-031 a 033 en PASA por API; compuertas acotadas; sin migración | Hecha el 2026-12-01 (BE `edacf67` y `5d27d4f`; abajo) |
| FE-B4 | D40 a D47 en la maqueta | Compuertas acotadas; lista de `PI/` §3; capturas de las dos listas y de la página (claro, oscuro, 375 px) | Pendiente |
| Revisión | Revisión del usuario de los seis ajustes | Visto bueno | Pendiente |

- **BE-B3**, commit: `feat(facturacion): anular un pago con motivo; el saldo y el estado se recalculan (DEC-080, F08)`.
  - **Estado de BE-B3:** hecha el 2026-12-01 (BE `edacf67` y `5d27d4f`, rama `f2/f08-operacion-facturas`, sobre `c63c460`, con push). Sin migración: `has-pending-model-changes` limpio.
    - **Qué quedó:** `InvoicePayment.Void(reason)` (acepta un pago verificado; si ya está `Rejected`, 400) e `InvoicePayment.IsEffectiveStatus` (recibido o verificado, la regla que ya usaban la conciliación diaria y el cambio de modo de la guía). `Invoice.VoidPayment(paymentId, reason, now)` comprueba que el pago sea de la factura (404) y que la factura no esté Anulada, anula y llama a `ReconcilePayments` con `Invoice.EffectivePaidAmount()`, que termina en `RefreshStatus` (D47 sale de su regla «de contado sin pagos efectivos → Borrador», sin cambios). `VoidPaymentHandler` (transacción serializable, como `ManualInvoicePayment.RecordAsync`) guarda con la auditoría «Anulación de pago: {motivo}» y refresca el estado financiero del cliente del depósito (el destinatario en las demás) con `ManualInvoicePayment.RefreshPayerFinancialStatusAsync`, extraído de `RecordAsync` y que ahora usan los dos. La conciliación diaria (`BillingJobService.EffectivePaid`) usa `EffectivePaidAmount`. Mensajes en `Wms.Domain/Billing/PaymentVoidMessages.cs`.
    - **Compuertas (acotadas):** `dotnet build Wms.sln` sin errores (sin advertencias nuevas). `Wms.Tests` 3216 → 3236, todas en verde (nuevas: `PaymentVoidRulesTests`, `VoidPaymentValidatorTests` y la ruta en `BillingControllerSurfaceTests`). `Wms.IntegrationTests` de Facturación y del cambio de modo de la guía (filtro `Billing|GuidePaymentModeChangeTests`): 321 en verde, con las 4 nuevas de `F08.PaymentVoidTests` (el «antes», 317, se deduce). QA2-F08R-031 a 033 en PASA por API con esas pruebas sobre HTTP y Postgres migrado; una cuarta prueba cubre D53: anular el pago de una vencida vuelve a bloquear al Cliente A.
    - **Precisiones del contrato:** el motivo se recorta antes de medirse y de guardarse. Los 400 de validación («El motivo debe tener entre 10 y 500 caracteres.», también sin `reason`) llegan en `errors[]`, como los de los demás validadores; «El pago ya está anulado.» y «No se pueden anular pagos de una factura anulada.» llegan en `description`. Si el pago ya está anulado y la factura también, gana el de la factura anulada. 404 si la factura no existe, si el pago no existe o si es de otra factura. `voidReason` es el `rejectionReason` solo cuando `status` es `Rejected` (nulo en los demás); `rejectionReason` se conserva. `status` ya venía en C-F08-06 y C-F08-14; en datos viejos puede traer `Pending` o `Received`. Pagos (C-F08-14) no filtra por estado: lista también los anulados.
    - **Ajuste del orquestador (D41, `DEC-002`; BE `5d27d4f`, commit `feat(facturacion): NIT del cliente del depósito en la fila de Facturas › Almacenamiento (DEC-080, F08)`):** la fila de C-F08-04 suma `depositCustomerIdNumber: string | null` (nulo sin cliente del depósito), leído del mismo núcleo que ya traía `depositCustomerName`. `InvoiceTabListsTests` (la consolidada, QA2-F08-024) lo comprueba contra el NIT del Cliente A; `InvoiceTabListsTests` e `InvoiceRound2Tests`: 10 en verde.
    - **Para FE-B4:** la respuesta de C-F08R-09 es el `InvoiceDetailDto` completo (como `issue`): basta reemplazar el detalle en caché e invalidar las listas de Facturas, Pendientes y Pagos y sus contadores. Tras anular, la factura puede pasar a Pago parcial, Aprobada o Vencida; la de contado sin aprobar que se queda sin pagos vuelve a Borrador (D47) y aparece en `pending/other-services` con `reason: CreditDraft`. Un pago anulado no suma en `amountPaid` ni baja el `pendingAmount`.
    - **Para I-08:** C-F08R-09 en `invoice.http.ts` y `voidReason` en `invoicePaymentSchema` y en la fila de Pagos. Dos casos borde para la revisión, sin cambio en el código porque ninguna Dn los pide: (1) una de contado que ya tenía N.º SIIGO y vuelve a Borrador no aparece en Pendientes (la cola exige borrador sin número) ni en Facturas (sin borradores), así que queda fuera de las dos listas; (2) `RefreshStatus` no borra `paidDate` al dejar de estar Pagada (igual que el cambio de modo de la guía); si se vuelve a pagar, se conserva la fecha del primer pago completo.
- **FE-B4**, commit: `feat(facturacion): listas con desplazamiento infinito, página del detalle como CE, registrar pago con menú y anular pago (DEC-080, DEC-088, F08)`.
- **I-08 (1)** suma C-F08R-09 a `invoice.http.ts` y QA2-F08R-041 a 044 en el navegador.
