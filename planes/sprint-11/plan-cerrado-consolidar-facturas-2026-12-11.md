# Plan cerrado — «Consolidar facturas» en un solo lugar y el nuevo «Facturar»

> **Fecha:** 11 de diciembre de 2026.
>
> **Estado:** **aprobado el 2026-12-11**.
> - El usuario aprobó el rediseño del lienzo: «Apruebo el plan, el otro plan que se estaba ejecutando, ciérralo para implementar este nuevo».
> - Reemplaza a `sprint-11/plan-cerrado-facturar-compacto-2026-12-10.md`, que se cerró sin su fase I. De ese plan se conserva FE-2 (las retenciones en el lateral, FE `46a3f24`) y se retira FE-1 («Agregar cobro del cliente», FE `c642831`).
> - Cada fase corre en su propia sesión (Opus 5.5, esfuerzo alto), lanzada por la sesión orquestadora, que registra aquí el cierre de cada fase.
> - Las notas de cierre van en `code_workspace/.orquestacion/consolidar-facturas/`, fuera de git.
>
> **Origen:** el usuario, el 2026-12-11: «Siento que el flujo para facturas en grupo, agregar lineas desde facturar esta muy disperso y confuso para el usuario, la idea esque sea autoexplicativo […] Estoy pensando en centralizar la consolidación de facturas en 1 solo lugar y siendo claros cuales son para contado y para credito». Lo ajustó en el lienzo con estos pedidos:
> 1. El botón va donde hoy está «Facturar en grupo» y abre un popover como el de Báscula.
> 2. Hay dos opciones: **Almacenamiento** (el flujo de crédito por depósito) y **Otros servicios** (de contado o a crédito, siempre de un mismo destinatario).
> 3. La forma de pago se elige con tarjetas de radio pequeñas.
> 4. Los filtros de servicio y fecha van sobre la tabla; cambiar de servicio no obliga a desmarcar. Se ven todos los servicios, también «Guía de salida».
> 5. El modal «Facturar», el de la consolidación y el normal, sigue su propuesta de rediseño.
>
> **Diseños:**
> - **Lienzo de la consolidación:** artefacto «Facturar compacto · otros cobros y retenciones» (`https://claude.ai/artifact/T4V46FyGwSxjGT6VZ4FS3k`, slug `d30a1ffa-e712-4f79-b4b9-822fd3e34603`), página «Page 2». Tiene estos tableros:
>   - `FlujoHoy` y `FlujoPropuesto`;
>   - `ConsolidarEntrada`, el botón y el popover;
>   - `ConsolidarCreditoCobros` y `ConsolidarCreditoFacturar`, para Almacenamiento;
>   - `ConsolidarContadoCobros` y `ConsolidarContadoFacturar`, para Otros servicios de contado;
>   - `ConsolidarOtrosCreditoCobros`, para Otros servicios a crédito.
> - **Rediseño de «Facturar»:** artefacto «Rediseño modal Facturar» (`https://claude.ai/artifact/2J7EqUjcqBhgmjigJvmgrc`, slug `0a7ca09c-c7fb-46dd-b9c0-0f772fd18ec9`), tableros `Main` (falta un dato) y `Listo` (listo para facturar).
> - Cada fase los lee con `read_file` del servidor de artefactos.
>   - Se toman la disposición, la jerarquía y los textos (PI-31), con los componentes, tokens y fuentes de la app: PrimeVue, Roboto y la paleta de `DEC-090`. No se usan la letra Inter ni los hex de los tableros.
>   - **Donde un tablero y este plan difieren, manda el plan.** §2.10 lista las diferencias.
>
> **Base:** BE `c983427f`, FE `46a3f24` y docs `68b88bf`. Los dos repos de código están limpios, en la rama `ac/ajustes-demo-facturacion`.
>
> **Rama:** la misma, `ac/ajustes-demo-facturacion`. La fusión de toda la rama en `develop` sigue esperando la aprobación del usuario.
>
> **Migración:** ninguna. **Contrato nuevo:** C-CF-01 (§2.7).
>
> **Rutas:** `B/` = `Backend/wms-api/`, `F/` = `Frontend/wms/`, `D/` = `docs/`. `FB/` = `F/app/features/billing/`.

## 1. Estado actual (con su fuente)

| Tema | Hoy | Fuente |
| --- | --- | --- |
| Entradas a la consolidación | Son tres, cada una en un lugar distinto: <br>• «Facturar en grupo» (contado), solo en las pestañas de otros servicios;<br>• «Agregar cobro del cliente» dentro de «Facturar» (crédito, FE-1);<br>• la consolidada vieja (`IsConsolidated`), que ya no se crea. | `FB/components/OtherServicesPendingTab.vue:124-133,179`; `FB/components/InvoiceIssueLinesTable.vue:142-170`; `B/Wms.Domain/Entities/Billing/Invoice.cs:258-291` |
| Pendientes | `F/app/pages/billing/index.vue` lleva un `KeepAlive` por pestaña. Báscula, Guía y Montacargas usan `OtherServicesPendingTab`; Almacenamiento usa `PendingDepositsTab`, que no pasa el slot `toolbarEnd` de `AppListDetail` | `F/app/pages/billing/index.vue:95-121`; `FB/components/PendingDepositsTab.vue:131`; `F/app/components/app/AppListDetail.vue:87-94,340-352` |
| Unir a crédito al facturar | `PATCH billing/invoices/{id}/issue` con `IncludeInvoiceIds`, en una transacción:<br>• clona las líneas de las incluidas en la factura base y repunta período, guía, ciclo, entrada y montacargas;<br>• borra los borradores vacíos;<br>• emite la factura.<br>Una incluida debe ser:<br>• un borrador a crédito sin N.º, sin pagos y sin grupo;<br>• no una refacturación;<br>• del **mismo cliente**, entendido como que los conjuntos de clientes de sus operaciones se cruzan;<br>• no un período de almacenamiento del mismo depósito de la base;<br>• sin la tasa pendiente. | `B/…/BillingController.cs:320-342,987-997`; `B/…/IssueInvoice/IssueInvoiceHandler.cs:41-157`; `B/…/Common/Services/InvoiceMerge.cs:57-95,98-105,117-221,352-476` |
| Candidatas para unir (C-ADF-01) | `GET billing/invoices/{id}/merge-candidates` devuelve las candidatas de **una** factura base. Cada una trae servicio, referencia, depósitos, «Facturar a», totales, `fromThisDeposit` y líneas | `InvoiceMerge.cs:236-319,480-512` |
| Grupo de contado | `POST billing/invoice-groups` recibe `invoiceIds` (2 o más), `invoiceNumber` y `recipient`. Cada cobro debe estar Pagado (no en pago parcial), sin N.º y ser de Báscula, Guía o Montacargas. Pone el mismo N.º a todos y les asigna el destinatario. **No toca la fecha ni el detalle.** No pide el mismo destinatario | `B/…/InvoiceGroups/CreateInvoiceGroup.cs:21-113`; `InvoiceGroupRules.cs:58-86`; `Invoice.cs:798-810` |
| Pendientes de otros servicios | `GET billing/pending/other-services`, con filtros `category`, `reason`, `customer` y `billTo` por texto, fechas y `search`. No filtra por depósito ni devuelve el cliente ni los depósitos de la fila | `B/…/GetOtherServicesPending/GetOtherServicesPendingQuery.cs:22-76`; `FB/contracts/pending.ts:40-69` |
| La guía de varios depósitos | Es un borrador con **una** línea para toda la guía y un solo destinatario. CE-12 (una línea por depósito) es lo que el esquema permite, no lo que hace el código | `B/Wms.Application/Exits/Common/ExitGuideIssuer.cs:14-19,105-141` |
| «Facturar» | `InvoiceIssueDialog.vue` tiene 735 líneas y usa `AppCrudDialog large`, sin pie:<br>• **Columna principal:** `AppRecipientPicker` (con la fecha en `#beside`), `InvoiceIssueLinesTable` (con «Agregar cobro del cliente») y «Detalle».<br>• **Lateral:** el resumen, el bloque de retenciones (FE-2), «Saldo por cobrar», el N.º SIIGO, «Facturar $ X», «Cancelar», `AppRequirementList` y, fuera del recuadro, «Observaciones». | `FB/components/InvoiceIssueDialog.vue:451-634`; `F/app/components/app/AppRequirementList.vue` |
| «Facturar en grupo» | `InvoiceGroupIssueDialog.vue` (453 líneas):<br>• «Facturar a» con `AppRecipientPicker`;<br>• «Cobros» con filtros en la columna, que conservan lo marcado aunque quede oculto;<br>• un pie fijo con el N.º SIIGO. | `FB/components/InvoiceGroupIssueDialog.vue:79-357`; `FB/utils/invoice-group.ts` |
| Resultado | La factura de más de un servicio y el grupo «Varios» salen solo en «Consolidadas» (`DEC-110`) | `B/…/Common/Services/InvoiceTabs.cs:86-99` |
| Piezas reutilizables | • `AppDialogSteps` en `#headerBottom` de `AppCrudDialog` (PI-32).<br>• `InvoiceRegisterPaymentMenu.vue`, el clon de facturación del menú de Báscula.<br>• `AppOptionCards`, las tarjetas de radio.<br>• `mergedIssueLines` y `mergedLinesInput`. | `F/app/components/app/AppDialogSteps.vue`; `FB/components/InvoiceRegisterPaymentMenu.vue`; `F/app/components/app/AppOptionCards.vue`; `FB/utils/invoice-merge.ts:115-151` |

## 2. Decisiones

### 2.1 La entrada

**D1 — «Consolidar facturas» reemplaza a «Facturar en grupo»**, en la fila de las pestañas de **las cuatro** pestañas de Pendientes.
- Es `outlined`, `small`, con el ícono `pi pi-clone` y `pi pi-chevron-down` a la derecha. Lleva `aria-haspopup="menu"` y `aria-expanded`.
- En Almacenamiento se agrega el paso del slot `toolbarEnd` en `PendingDepositsTab`.
- Sale `data-testid="pending-group-issue"` y entra `pending-consolidate`.

**D2 — El popover.** `InvoiceConsolidateMenu.vue` es un clon de `InvoiceRegisterPaymentMenu` (Teleport, `role="menu"`, 340 px, alineado a la derecha bajo el botón, y el mismo teclado). Tiene:
- el título «¿Qué vas a consolidar?»;
- **Almacenamiento**: «Un depósito y sus cobros a crédito», atajo `A`, ícono de bodega;
- **Otros servicios**: «Contado o crédito, un destinatario», atajo `O`.

El foco inicial va a Almacenamiento en esa pestaña y a Otros servicios en las demás. Elegir abre el modal (D3) en el paso 1 de la opción.

### 2.2 El modal

**D3 — «Consolidar facturas»** (`InvoiceConsolidationDialog.vue`) usa `AppCrudDialog large` con `:footer="false"`, de ancho fijo en los dos pasos (PI-32).
- **Encabezado:**
  - el título «Consolidar facturas»;
  - debajo, la etiqueta de la opción («Almacenamiento» u «Otros servicios»), con el color de su ícono, y una línea de contexto;
  - `AppDialogSteps` («Cobros», «Facturar») en `#headerBottom`.
- **Pie propio, pegado al borde.** En el paso 1 lleva, a la izquierda, «n cobros marcados · $ X» y, a la derecha, «Cancelar» y «Siguiente: facturar». En el paso 2 lleva el pie de D11.
- «Siguiente: facturar» pide **2 o más cobros marcados**. Un solo cobro se factura con «Facturar» de siempre.
- Volver al paso 1 («Atrás», «Cambiar en el paso 1» o «Cambiar cobros (paso 1)») conserva lo marcado.
- Al cerrar con cambios en el paso 2, no se pregunta nada: la consolidación no guarda nada hasta «Facturar».

**D4 — La tabla de cobros del paso 1, en las dos opciones.**
- **Filtros sobre la tabla, a la derecha del título:**
  - **Chips de servicio**, de una sola elección: «Todos · n» y luego Báscula, Guía de salida, Montacargas y, solo en Almacenamiento, Almacenamiento, con su cantidad. Los servicios sin cobros se ven atenuados («· 0») y deshabilitados.
  - **«Fechas»**, un rango de días sobre la fecha de la operación.
  - **«Depósitos»**, solo en Otros servicios a crédito.
- **Al cambiar un filtro se marcan todos los cobros que quedan a la vista.** Lo marcado es lo marcado **y** visible, así que los ocultos no entran en la factura. Las casillas quitan las excepciones y la del encabezado marca o desmarca lo visible.
- Esto **enmienda `DEC-111` (D5 a D7) para estas dos tablas**: el filtro por columna obligaba a desmarcar y volver a marcar al cambiar de servicio.
- **Columnas:**
  - Almacenamiento: casilla, Servicio (con su ícono), Referencia, Detalle, Fecha y Total.
  - Otros servicios de contado: casilla, Fecha, Servicio, Referencia, Detalle y Valor pagado.
  - Otros servicios a crédito: casilla, Fecha, Servicio, Referencia, Depósito y Total.
- **Pie de la tabla:** «k de n» y «Marcados $ X». Debajo va la nota «Al elegir un servicio o unas fechas se marcan todos los cobros a la vista; los que no se ven no entran en la factura.».
- **Una fila bloqueada por la tasa pendiente** (`rateBlocked`, C-CF-01) sale deshabilitada, con «Tasa de cambio pendiente» y el enlace a Tasas de cambio. No se marca.

### 2.3 Almacenamiento

**D5 — Paso 1: cliente, depósito y sus cobros a crédito.**
- **«Cliente»** es un `Select` con búsqueda de los clientes que tienen algún depósito con 2 o más borradores a crédito. Lleva el contador «n depósitos» y, debajo, «NIT · Plazo de pago d días».
  - El cliente es el del depósito (`ServiceRecord.CustomerId`), no el «Facturar a».
- **«Depósito»** es un `Select` de los depósitos de ese cliente con 2 o más borradores a crédito: «{N.º} · {mercancía}», con el contador «n cobros». Debajo: «Solo depósitos con 2 o más cobros a crédito sin facturar.».
- **La tabla** lleva los borradores a crédito ligados a ese depósito: el período o los períodos y la báscula, la guía y el montacargas del depósito.
- **Un solo período por factura.** Al marcar un período se desmarca el otro período del depósito, si lo hay. La fila desmarcada dice «Un período por factura». Es la regla de hoy al unir: no se une un período del mismo depósito de la base.
- **Una guía de varios depósitos** sale en cada uno de sus depósitos con la marca «También del depósito {N.º}». Si se consolida, entra **completa**, porque es una sola línea.
- Nota bajo la tabla: «Período de almacenamiento y báscula, guía de salida y montacargas del depósito. Para juntar otros servicios sin el período, use «Otros servicios».».

**D6 — Paso 2: «Facturar» (D10) en modo consolidación a crédito.**
- **La factura base** es el período marcado. Si no hay período, es el cobro marcado más antiguo (por fecha, luego por referencia). Las demás van en `includeInvoiceIds`.
- La base conserva su cliente, su cliente del depósito y su período, como hoy.
- **El destinatario** es el de la base (`issue-draft`): el «Facturar a» del depósito, que puede ser el de un importador. Se cambia como en «Facturar» de almacenamiento, con el `Select` y el «+».
- **Las líneas** son las de la base más las de las incluidas (`mergedIssueLines`), con la referencia del cobro debajo y el total editable.
- El encabezado de «Líneas» lleva «Cambiar cobros (paso 1)».
- **Las retenciones** son las del cliente del depósito, calculadas sobre el total unido (R1 a R3 de `invoice-issue-math`).
- **Al facturar:** `PATCH billing/invoices/{base}/issue` con `includeInvoiceIds`. Sale **una sola factura**, que va a «Consolidadas» si tiene más de un servicio (`DEC-110`).

### 2.4 Otros servicios

**D7 — Paso 1: forma de pago y destinatario o cliente.**
- **«Forma de pago»:** dos tarjetas de radio pequeñas, «De contado» y «A crédito», de 36 px de alto, en dos columnas. La elegida lleva el borde y el fondo primarios suaves y el radio relleno (`AppOptionCards`, con una variante compacta si no la tiene). **Nunca se mezclan.**
- Al cambiar la forma de pago se limpian el destinatario y lo marcado.
- **De contado:**
  - «Facturar a» es un `Select` de los **destinatarios** que tienen 2 o más cobros pagados sin N.º SIIGO de Báscula, Guía o Montacargas. Salen los de pago parcial.
  - La clave del destinatario es su `CustomerId`. Si no es tercero, es su documento; «Consumidor final» es uno solo.
  - Debajo: «Solo destinatarios con 2 o más cobros pagados sin N.º SIIGO. Los de pago parcial no salen hasta que se paguen completos.».
- **A crédito:**
  - «Cliente» es un `Select` de los clientes que tienen 2 o más borradores a crédito de Báscula, Guía o Montacargas, de cualquier depósito.
  - Un borrador sale para cada cliente de su conjunto de clientes, la misma regla con la que el backend acepta unirlo.
  - Debajo: «NIT · Plazo de pago d días».
- **La tabla** es la de D4.
  - De contado, el título es «Cobros pagados sin N.º SIIGO».
  - A crédito, el título es «Borradores a crédito», con la nota «Sin períodos de almacenamiento: esos van en «Almacenamiento».».

**D8 — Paso 2 de contado: un N.º SIIGO para los cobros marcados.**
- **«Datos de la factura»** muestra:
  - el destinatario fijo, con candado y el enlace «Cambiar en el paso 1»;
  - «Fecha», como texto: «La del cobro más antiguo, {dd/MM/aaaa}», porque el grupo toma esa fecha (`DEC-109` D10).
  - No lleva fecha editable ni «Detalle»: el grupo no los guarda (§1).
- **«Líneas»** son de solo lectura, con el aviso «Factura de contado ya pagada: los valores no se modifican.» y el total.
- **Lateral:**
  - la tarjeta del N.º SIIGO;
  - el Resumen: Subtotal, IVA, Total factura y «Pagos» con «Pagado · n cobros − $ X»;
  - al final, «Saldo» (Total menos lo pagado), que da $ 0.
  - No hay retenciones.
- **Al facturar:** `POST billing/invoice-groups` con los `invoiceIds` marcados, el N.º y el `recipient` del destinatario elegido. Un destinatario que no es tercero va como `unregisteredRecipient`, como hoy en `groupRecipientInput`.
- Sale un grupo, que va a «Consolidadas» si mezcla servicios (`DEC-110`).

**D9 — Paso 2 a crédito.** Es el de D6, con estas diferencias:
- la base es el cobro marcado más antiguo;
- el destinatario se cambia con las tarjetas de «Facturar» de otros servicios (tercero registrado, conductor, persona no registrada o consumidor final), como hoy.

### 2.5 El nuevo «Facturar»

**D10 — «Facturar» sigue el rediseño del usuario.** Vale para el modal normal (crédito, contado pagada y almacenamiento) y para el paso 2 de la consolidación (D6, D8 y D9).
- **Encabezado:**
  - el título «Facturar {depósito o referencia}», en grande;
  - debajo, una línea con el `Tag` de la modalidad, el período o la fecha del cobro, un separador y «Cliente: {nombre}».
  - En la consolidación, el encabezado es el de D3.
- **Columna principal**, en este orden, cada sección con su ícono y su título:
  1. **«Datos de la factura»:**
     - el destinatario (`AppRecipientPicker`, con sus mismos modos), con «NIT · Paga a d días» debajo;
     - a la derecha, «Fecha de la factura», con «Vence el {fecha}» debajo;
     - a dos columnas (1,5 : 1).
     - En una contado pagada, la fecha va sin vencimiento.
  2. **«Líneas»**, la tabla de hoy **sin** «Agregar cobro del cliente» (D12), y el pie «Total de las líneas».
  3. **«Detalle»**, con el botón de ayuda y el texto de hoy (1.000 caracteres). Debajo va «+ Agregar observaciones», que abre el campo «Observaciones» en el sitio. Si el borrador ya trae observaciones, el campo sale abierto.
- **Lateral**, de 340 px y `sticky`:
  - **Tarjeta «N.º SIIGO»:**
    - el campo grande (48 px) con el addon «#»;
    - si se pide y falta, el borde y el fondo ámbar y «Obligatorio para facturar»;
    - si está, «Documento en SIIGO»;
    - en una no fiscal, deshabilitado con «No aplica».
  - **Tarjeta «Resumen»:**
    - Subtotal, «IVA {%}» (o «IVA» si hay varias tasas) y Total factura;
    - a crédito, el bloque de retenciones de FE-2, con «Según el acuerdo de {cliente}»;
    - al final, **«Neto a recibir»** (Total menos retenciones), en grande y en primario.
    - En una contado pagada, en lugar de las retenciones van «Pagos» y «Saldo» (Total menos lo pagado).
- **Pie propio, pegado al borde, a todo el ancho:**
  - **A la izquierda, el estado:**
    - si falta algo: el ícono ámbar, el primer requisito que falta, «Ir al campo» y, si faltan más, «(y n más)»;
    - si no falta nada: el check verde y «Listo para facturar. Neto a recibir $ X».
  - **A la derecha:** «Cancelar» (en la consolidación, «Atrás») y «Facturar $ X» (en el contado consolidado, «Facturar n cobros · $ X»).
- **Requisitos:** son los mismos de hoy, con las mismas claves, el mismo orden y el mismo `goTo`: tasa, destinatario, fecha, N.º, líneas y retenciones. Cambia solo dónde se muestran.
  - **Sale `AppRequirementList` de «Facturar».** «Nueva salida» lo conserva.
  - El requisito de la tasa muestra «Ir a Tasas de cambio» en lugar de «Ir al campo».
  - Las líneas informativas («Factura de $ 0», «contado ya pagada») pasan a avisos de una línea sobre la tabla de «Líneas».
- Esto **enmienda `DEC-111` (D2 y D3) y PI-32** en lo que toca a «Facturar».
- **Lo que no cambia:** el envío (`invoiceIssueSchema`), la vista previa (R1 a R5), el bloqueo por tasa, el 400 y sus mensajes, ni las reglas de la contado pagada, de las retenciones y de la factura de $ 0.

**D11 — El paso 2 de la consolidación usa el mismo cuerpo.** El cuerpo de «Facturar» (las dos columnas, el lateral y el pie) se extrae a `InvoiceIssueForm.vue`, que usan `InvoiceIssueDialog` y el paso 2 de la consolidación a crédito.
- Recibe el borrador base, los `includeInvoiceIds` con sus líneas y un modo (`single` o `consolidation`).
- En el modo `consolidation`:
  - «Cancelar» pasa a ser «Atrás»;
  - «Líneas» lleva «Cambiar cobros (paso 1)».
- El contado consolidado (D8) usa `InvoiceGroupIssueForm.vue`, que tiene el mismo marco: «Datos de la factura», «Líneas», el lateral y el pie.

### 2.6 Lo que sale

**D12 — Sale la unión dentro de «Facturar».**
- Salen el botón «Agregar cobro del cliente», la fila del buscador, el `Tag` «Cobro agregado», el quitar y el pie «n cobros agregados» de `InvoiceIssueLinesTable`, con sus props `mergeable`, `candidates`, `mergeLoading` y `v-model:included`.
- `InvoiceMergePicker.vue` se borra con `rm`.
- El endpoint C-ADF-01 se queda: el aviso de D15 lo usa para contar.

**D13 — `InvoiceGroupIssueDialog.vue` se borra con `rm`**, y con él sale «Facturar en grupo».
- Lo que de `FB/utils/invoice-group.ts` y de `useInvoiceGroupCandidates` quede sin uso se quita.
- `useCreateInvoiceGroupMutation` y los endpoints de grupo se quedan.

### 2.7 Backend: el listado de la consolidación

**D14 — C-CF-01: `GET billing/consolidation/charges?scope=Storage|OtherServices&payment=Credit|Cash`.**
- Es una consulta nueva (`GetConsolidationChargesQuery`), sin paginar, con el permiso de Pendientes (Admin y Billing).
- **Fuentes:**
  - `payment=Credit` usa el conjunto `CreditDraft` de `InvoiceMergeRules`, el mismo con el que se une hoy.
  - `payment=Cash` usa los cobros que caben en un grupo (`InvoiceGroupRules`): pagados sin N.º, no en pago parcial, de Báscula, Guía o Montacargas.
  - `scope=Storage` admite solo `payment=Credit` y devuelve los borradores ligados a algún depósito.
  - `scope=OtherServices` excluye los borradores con línea de período.
- **Cada fila** lleva:
  - `invoiceId`, `service`, `services[]`, `reference`, `referenceDetail` y `date` (la de la operación);
  - `isStoragePeriod` y, si es período, `periodStart` y `periodEnd`;
  - `deposits[]` (`warehouseStorageId`, `number`, `documentNumber`, `customerId` y `customerName`);
  - `customers[]` (`id`, `name` e `idNumber`), el conjunto de clientes de `InvoiceMergeLinks`;
  - `billTo` (`kind`, `customerId`, `name` e `idNumber`);
  - `subTotal`, `taxAmount`, `total` y `paymentMethod` (de contado);
  - `rateBlocked` (la tasa pendiente de uno de sus depósitos);
  - `lines[]`, con la forma de `InvoiceMergeCandidateLineDto`.
- **Reutiliza** `InvoiceMergeLinks.LoadAsync` para los depósitos y los clientes, y no repite la regla. Las listas de opciones («Cliente», «Depósito», «Facturar a») se arman en el frontend con estas filas.
- **No cambian** `IssueInvoice`, `CreateInvoiceGroup` ni sus reglas. Que el contado sea de un mismo destinatario lo garantiza la lista: el grupo de hoy ya asigna un destinatario a todos.

### 2.8 El aviso en «Facturar» de un solo cobro

**D15 — Un aviso sobre «Líneas»** (informativo, con borde primario suave) cuando el cobro se puede consolidar.
- **Período de almacenamiento:** hay candidatas de C-ADF-01 con `fromThisDeposit`. Dice «El depósito {N.º} tiene n cobros más a crédito.» y «Consolidar el depósito en una factura →», que abre Almacenamiento con el cliente, el depósito y el período marcados.
- **Borrador a crédito de otro servicio:** hay candidatas de C-ADF-01 de Báscula, Guía o Montacargas. Dice «{Cliente} tiene n cobros más a crédito de otros servicios.» y «Consolidar en una factura →», que abre Otros servicios a crédito con el cliente y este cobro marcados.
- **Contado pagada sin N.º:** C-CF-01 de contado tiene otros cobros del mismo destinatario. Dice «{Destinatario} tiene n cobros pagados sin N.º SIIGO.» y «Consolidar en una factura →», que abre Otros servicios de contado.
- Al seguir el enlace se cierra «Facturar» sin guardar y se abre la consolidación en el paso 1, con todos los filtros en «Todos».

### 2.9 Documentos

**D16 — `DEC-112`:**
- «Consolidar facturas» es el único lugar para juntar cobros: Almacenamiento (un depósito, a crédito) y Otros servicios (de contado o a crédito, sin mezclar, de un destinatario o cliente).
- Salen «Facturar en grupo» y la unión dentro de «Facturar».
- «Facturar» sigue el rediseño del usuario, con el estado en el pie.
- Enmienda:
  - `DEC-109` D1 a D10, en dónde se une y se agrupa (no en qué se une ni en las reglas);
  - `DEC-110` D8 y D9, los modales;
  - `DEC-111` D2 y D3 en «Facturar», y D5 a D7 para las tablas de la consolidación.
- **PI-32:** cambian el párrafo de «Modales con lateral o pie fijo» y el de los requisitos. Se agrega el patrón «modal de consolidación».

### 2.10 Diferencias con los tableros (manda el plan)

| Tablero | En el tablero | En el plan | Por qué |
| --- | --- | --- | --- |
| `ConsolidarCreditoCobros`, `ConsolidarOtrosCreditoCobros` | «Facturar a» | «Cliente» | A crédito se une por cliente (§1). El «Facturar a» se ve y se cambia en el paso 2 |
| `ConsolidarCreditoFacturar` | Destinatario fijo con candado | `Select` con «+», como en «Facturar» de almacenamiento | El destinatario de un depósito puede ser el de un importador (`DEC-110` D13 a D15) |
| `ConsolidarContadoFacturar` | «Fecha de la factura» y «Detalle» editables | Fecha como texto y sin «Detalle» | El grupo no guarda fecha ni detalle (`CreateInvoiceGroup`) |
| Todos | Letra Inter y hex propios | Roboto, tokens y PrimeVue | PI-31 |

## 3. Archivos

| Fase | Archivos (principales) |
| --- | --- |
| BE-1 | **Nuevos:**<br>• `B/Wms.Application/Billing/Queries/GetConsolidationCharges/GetConsolidationChargesQuery.cs` (la consulta, su manejador, sus DTO y su validador)<br>• `B/Wms.IntegrationTests/Billing/ConsolidationChargesTests.cs`<br>**Cambian:**<br>• `B/Wms.Api/Controllers/v1/BillingController.cs` (la ruta)<br>• `B/Wms.Tests/Api/BillingControllerSurfaceTests.cs`<br>• `InvoiceMerge.cs`, solo si hace falta exponer `InvoiceMergeLinks` o el conjunto `CreditDraft` |
| FE-1 | **Nuevo:** `FB/components/InvoiceIssueForm.vue` (el cuerpo de D10).<br>**Cambian:**<br>• `InvoiceIssueDialog.vue`, que pasa a ser el marco<br>• `InvoiceIssueLinesTable.vue` (D12)<br>• `InvoiceWithholdingsEditor.vue` (solo su ubicación en la tarjeta)<br>• `FB/utils/invoice-merge.ts` (salen las funciones del buscador)<br>**Se borra:** `InvoiceMergePicker.vue`.<br>**Specs:**<br>• `invoice-issue-dialog.spec.ts`, reescrita para el pie y las tarjetas<br>• `invoice-issue-merge.spec.ts`, que se borra o queda solo con lo que sigue (retenciones a crédito, tipo de documento)<br>• `test/unit/billing/invoice-merge.spec.ts` |
| FE-2 | **Nuevos:**<br>• `FB/contracts/consolidation.ts`, `FB/services/consolidation.http.ts` (y su `.source.ts`) y `FB/composables/consolidation.queries.ts` (C-CF-01)<br>• `FB/utils/consolidation.ts` (opciones, marcado por filtro, la base, un período por factura)<br>• `InvoiceConsolidateMenu.vue`, `InvoiceConsolidationDialog.vue`, `ConsolidationChargesStep.vue` (el paso 1 de las dos opciones) e `InvoiceGroupIssueForm.vue`<br>**Cambian:** `OtherServicesPendingTab.vue` y `PendingDepositsTab.vue` (D1, con el slot `toolbarEnd`).<br>**Se borra:** `InvoiceGroupIssueDialog.vue` (D13).<br>**Specs nuevas:** `test/components/billing/invoice-consolidation.spec.ts` y `test/unit/billing/consolidation.spec.ts`.<br>**Cambian:** `invoice-group.spec.ts` (sale lo del diálogo y quedan el grupo en la factura y el ícono) y `pending-page.spec.ts` (el botón en las cuatro pestañas).<br>**Fixtures:** `test/fixtures/billing/consolidation.mock.ts`. |
| FE-3 | **Cambian:** `InvoiceIssueForm.vue` (el aviso de D15) e `InvoiceConsolidationDialog.vue` (abrir con datos precargados), más su enlace desde `InvoiceActionHost.vue` y las pestañas.<br>**Specs:** las de FE-1 y FE-2 que toquen el aviso. |
| I | **Documentos:**<br>• `D/contexto/decisiones.md` (`DEC-112` y las enmiendas)<br>• `D/contexto/patrones-de-interfaz.md` (PI-32)<br>• `D/contexto/estado.md`, `D/planes/README.md`, este plan y el informe `D/planes/sprint-11/informe-qa-consolidar-facturas-2026-12-11.md`<br>**Evidencias:** `D/planes/sprint-11/evidencias-consolidar-facturas/`. |

## 4. Fases

| Fase | Qué | Depende de | Cierre |
| --- | --- | --- | --- |
| BE-1 | D14 (C-CF-01) y sus pruebas | — | **Cerrada el 2026-12-11** (BE `9dfcd0bb`). Pasan 70 de 70 en `Wms.Tests` (superficie del controlador y reglas de unir y de agrupar) y 30 de 30 de integración (las 12 nuevas de `ConsolidationChargesTests`, `InvoiceMergeTests` e `InvoiceGroupTests`); `dotnet build` sin advertencias nuevas. Sin migración. Detalle en §8 |
| FE-1 | D10, D11 (el cuerpo `InvoiceIssueForm`) y D12 | — | **Cerrada el 2026-12-11** (FE `6cee0a2` y `4505343`). Pasan las 121 pruebas de 16 specs acotadas; `yarn typecheck` 0 y lint de lo tocado sin errores ni avisos. Sin revisión en el navegador: Facturación no tiene modo simulado y BE-1 cambiaba el API; queda para la fase I. Detalle en §8 |
| FE-2 | D1 a D9, D11 (el paso 2) y D13 | BE-1 y FE-1 | **Cerrada el 2026-12-11** (FE `37c86d4`). Pasan las 233 pruebas de 27 specs acotadas (13 del modal y 17 de las reglas, nuevas); `yarn typecheck` 0 y lint de lo tocado sin errores. Revisada en el navegador a 1440×900 y 1280×720 sin facturar: Otros servicios de contado y a crédito, en los dos pasos. Almacenamiento con filas no se pudo ver, porque la base local no tiene un depósito con cliente y 2 o más cobros a crédito; queda para la fase I. Detalle en §8 |
| FE-3 | D15 | FE-2 | **Cerrada el 2026-12-11** (FE `4fec897`). Pasan las 266 pruebas de 31 specs acotadas (23 nuevas); `yarn typecheck` 0 y lint de lo tocado sin errores. Revisada en el navegador a 1440×900 y 1280×720 sin facturar: el aviso a crédito de otros servicios y el de contado, desde Pendientes y desde el detalle de la factura. El aviso de un período no se pudo ver, porque faltan datos en local; queda para la fase I. Detalle en §8 |
| I | • Compuertas completas del BE y del FE (§5 de `procesos/flujo-de-trabajo-agentes.md`)<br>• QA-CF-01 a 14 en el navegador<br>• documentos (D16)<br>• deja corriendo el API (5281) y el frontend (3000) | FE-3 | **Cerrada el 2026-12-11** (BE `88b91787`, FE `502ce11` y `54eddbe`, docs `9c144c0` y `7f3de98`). Compuertas: `Wms.Tests` 3848/3848, `Wms.IntegrationTests` 1293/1293, `yarn test` 1788/1788 tras `54eddbe`, `yarn typecheck` 0, lint 44 errores y 144 avisos (sin cambio), `yarn build` correcto. QA-CF-01 a 14 en PASA; la tasa pendiente (04 y 10) no se puede verificar en local y la cubren specs. «Observaciones» empieza vacío por decisión del usuario (FE `54eddbe`). `DEF-F11-041` y `DEF-F11-042` verificados. `DEC-112`; informe `sprint-11/informe-qa-consolidar-facturas-2026-12-11.md`. Quedan corriendo el API (5281) y el frontend (3000). La fusión en `develop` espera la aprobación del usuario. Detalle en §8 |

- **BE-1 y FE-1 corren a la vez**, en sesiones distintas: tocan repos distintos y ninguna necesita a la otra.
- FE-2, FE-3 e I van en orden.
- Cada fase corre solo las pruebas y el lint de lo que toca, más `yarn typecheck` en el frontend y `dotnet build` en el backend. La suite completa va en la fase I.
- Cada fase hace commit en `ac/ajustes-demo-facturacion` de su repo y `push` a `origin`.
- Cada fase deja su nota de cierre en `code_workspace/.orquestacion/consolidar-facturas/` y registra en §8 lo que fijó y sus desvíos.

## 5. QA (local, navegador)

Los datos se preparan solo con la app o con el API, nunca con SQL a mano. Sirven los borradores a crédito de «Cliente Cobro Ejemplo» de la segunda QA. Lo que falte se crea en la app: un período, cobros de báscula, guía y montacargas a crédito y de contado, y una guía de dos depósitos.

| Caso | Qué se verifica |
| --- | --- |
| QA-CF-01 | **El botón y el popover:**<br>• «Consolidar facturas» sale en las cuatro pestañas y no queda «Facturar en grupo».<br>• El popover tiene sus dos opciones, con el foco según la pestaña.<br>• Funcionan `A`, `O`, las flechas, `Enter` y `Esc`. |
| QA-CF-02 | **Almacenamiento, paso 1:**<br>• «Cliente» solo trae clientes con un depósito de 2 o más borradores.<br>• «Depósito» trae los de ese cliente, con su contador.<br>• La tabla trae el período y los cobros del depósito. |
| QA-CF-03 | **Un período por factura:** al marcar el segundo período se desmarca el primero, con su texto. **La guía de dos depósitos** sale en los dos, con «También del depósito …». |
| QA-CF-04 | **Filtros:**<br>• Los chips muestran todos los servicios, con los vacíos atenuados.<br>• Elegir un servicio o unas fechas marca lo visible, y los ocultos no cuentan en «k de n» ni en el total.<br>• «Siguiente» exige 2 o más. |
| QA-CF-05 | **Almacenamiento, paso 2 y facturar:**<br>• La base es el período y las líneas son las de todos los cobros.<br>• Las retenciones del cliente del depósito se calculan sobre el total unido.<br>• Sale una sola factura con un N.º SIIGO, en «Consolidadas» si tiene varios servicios.<br>• Los borradores unidos dejan Pendientes. |
| QA-CF-06 | **Otros servicios, forma de pago:** las tarjetas de radio se ven compactas, y cambiar la forma de pago limpia el destinatario y lo marcado. |
| QA-CF-07 | **Otros servicios de contado:**<br>• «Facturar a» trae solo destinatarios con 2 o más pagados sin N.º, sin pago parcial; «Consumidor final» es uno.<br>• En el paso 2, la fecha es la del cobro más antiguo, las líneas son de solo lectura y el saldo da $ 0.<br>• Facturar crea el grupo con un N.º SIIGO. |
| QA-CF-08 | **Otros servicios a crédito:**<br>• La tabla trae los borradores de báscula, guía y montacargas del cliente, de varios depósitos, con el filtro «Depósitos» y sin períodos.<br>• Facturar deja una sola factura. |
| QA-CF-09 | **El nuevo «Facturar» normal**, a crédito, de contado pagada y de almacenamiento:<br>• encabezado, «Datos de la factura», «Líneas», «Detalle» y «+ Agregar observaciones»;<br>• las tarjetas N.º SIIGO y Resumen, con «Neto a recibir» o «Saldo»;<br>• el pie con el estado. |
| QA-CF-10 | **El estado del pie:**<br>• Sin N.º, dice «Falta el N.º SIIGO…» y «Ir al campo» enfoca el campo.<br>• Con dos faltantes, dice «(y 1 más)».<br>• Con la tasa pendiente, dice «Ir a Tasas de cambio».<br>• Completo, dice «Listo para facturar. Neto a recibir $ X» y habilita «Facturar». |
| QA-CF-11 | **«Facturar» ya no une:** no hay «Agregar cobro del cliente» ni filas de cobros agregados. |
| QA-CF-12 | **El aviso (D15)** en un período, en un borrador de otro servicio y en una contado pagada. Su enlace abre la consolidación precargada con el cobro marcado. |
| QA-CF-13 | **A 1440×900 y 1280×720:** los dos pasos tienen el mismo ancho, el lateral se alcanza entero y, por debajo de 64 rem, el lateral va debajo. |
| QA-CF-14 | **Regresión:**<br>• «Consolidadas», la fila expandida de un grupo, «Deshacer grupo» y «Corregir N.º SIIGO» de un grupo;<br>• refacturar;<br>• la franja «Retenciones»;<br>• «Nueva salida» con `AppRequirementList`. |

## 6. Riesgos

- **La base de la unión a crédito.**
  - Si el backend rechaza una incluida, responde 400 y el paso 2 vuelve a leer C-CF-01. Puede pasar por un cliente que no se cruza o por la tasa.
  - El mensaje del 400 sale en el diálogo y la fila queda marcada para quitarla.
- **Una guía de varios clientes.** Puede salir para un cliente cuyo depósito no es el de la base. El backend la acepta solo si los conjuntos de clientes se cruzan; si no, es el 400 anterior.
- **Volumen de C-CF-01 sin paginar.** Lo acotan los pendientes vivos, unas decenas por cliente. Si BE-1 mide más de 1.000 filas en local, pagina por cliente y lo reporta.
- **Extraer `InvoiceIssueForm`** puede romper las pruebas de «Facturar». FE-1 las mueve primero y luego cambia la vista.
- **El frontend tiene HMR.** El usuario ve los cambios de cada fase si tiene Pendientes abierto.

## 7. Fuera de este plan

- Cambiar las reglas de unir y de agrupar en el backend.
- Una línea por depósito en la guía (CE-12).
- Guardar la fecha y el detalle en un grupo de contado.
- La fusión en `develop`, el despliegue a staging y la etiqueta.

## 8. Contratos fijados en las fases

Cada fase registra aquí, al cerrar, lo que fijó y sus desvíos.

### BE-1 (BE `9dfcd0bb`, 2026-12-11)

Nota de cierre: `code_workspace/.orquestacion/consolidar-facturas/be-1-cierre.md`. Trae el contrato completo y un ejemplo en JSON.

- **C-CF-01:** `GET /api/v1/billing/consolidation/charges?scope={scope}&payment={payment}`.
  - Permiso `BillingAccess` (Admin y Billing), el de Pendientes. Sin paginar: `{ "data": [ … ] }`.
  - `scope` (`Storage` u `OtherServices`) y `payment` (`Credit` o `Cash`) son obligatorios y no distinguen mayúsculas.
  - **Qué trae cada combinación:**
    - `Storage` y `Credit`: los borradores `CreditDraft` con `deposits` no vacío.
    - `OtherServices` y `Credit`: los `CreditDraft` que no son período, con o sin depósito.
    - `OtherServices` y `Cash`: los cobros que cumplen `InvoiceGroupRules.IsGroupable` y son de Báscula, Guía de salida o Montacargas.
    - `Storage` y `Cash`: 400.
  - **Orden:** `date`, luego `service` en el orden del enum (`Bascula`, `Montacargas`, `GuiaSalida`, `Almacenamiento`), luego `reference` y luego `invoiceId`.
  - **La fila** lleva los campos de D14:
    - las fechas como `aaaa-MM-dd` y los enums como texto;
    - `deposits` ordenados por `number`, con el cliente del depósito, que puede ser nulo;
    - `customers` ordenados por nombre;
    - `paymentMethod`: de contado, el del primer pago; a crédito, nulo.
  - **Errores 400** con la forma de `WmsErrorProblemDetails`. El texto va en `errors[].description`, con el código `Scope` o `Payment`:
    - `scope` ausente o inválido;
    - `payment` ausente o inválido;
    - `Storage` con `Cash`: «Almacenamiento se consolida solo a crédito: use payment=Credit.».
  - 401 sin sesión y 403 para un rol fuera de Admin y Billing.
- **Archivos compartidos, sin cambio de resultado:**
  - `InvoiceMergeCandidates.LinesAsync` se extrajo de `ListAsync`.
  - El predicado de la tasa pendiente de `InvoiceTrmGuard` pasó a una expresión compartida, con `InvoicesWithPendingTrmAsync` por lote.
  - `IssueInvoice` y `InvoiceMerger` siguen con `FindDepositWithPendingTrmAsync`, que genera el mismo SQL.
- **Desvíos y reglas que el plan no decidía** (se eligió lo más conservador):
  1. Un `scope` o un `payment` ausente o inválido da 400 con mensaje. El plan solo pedía el 400 de Almacenamiento de contado.
  2. El cliente del depósito se lee aparte, por lote. No cambian `InvoiceMergeLinks` ni `InvoiceDepositRefDto`, que comparten otros contratos.
  3. Para excluirlo de Otros servicios, «período» es una línea de período o un servicio de fila `Almacenamiento`.
  4. `rateBlocked` es la verificación que bloquea «Facturar», que solo mira los períodos. Una guía o un montacargas de un depósito en dólares sin tasa salen sin bloqueo, como hoy al facturar.
  5. El método de pago de contado es el del primer pago, como en Pendientes.
- **Volumen:** la base local tiene 5 borradores a crédito y 20 cobros de contado. No se pagina.
- **Pruebas:** `ConsolidationChargesTests` cubre 12 casos, todos los de la tarea, más el 403 de Comercio Exterior. Corrieron con Testcontainers; `wms-postgres-db` quedó sin cambios.

### FE-1 (FE `6cee0a2` y `4505343`, 2026-12-11)

Nota de cierre: `code_workspace/.orquestacion/consolidar-facturas/fe-1-cierre.md`. Trae la API completa de `InvoiceIssueForm`.

- **`InvoiceIssueForm.vue`** (nuevo) va en el slot por omisión de un `AppCrudDialog` `large` con `:footer="false"`.
  - **Props:**
    - `draft`, obligatoria: el borrador base, C-F08-07;
    - `detail`: C-F08-06, o nulo;
    - `included`: `IssueIncludedCharge[]`, en el orden del envío;
    - `mode`: `single` o `consolidation`;
    - `busy`.
  - **Emits:**
    - `cancel` y `back`;
    - `change-charges`;
    - `issued`, con un `InvoiceDetail`;
    - `included-rejected`, ante un 400 con cobros incluidos. El error se relanza: el mensaje sale arriba del formulario y el diálogo sigue abierto.
  - **Expone `submit()`**, que el marco llama desde el `@submit` de `AppCrudDialog`. No tiene slots.
  - **Consultas:** hace `useIssueWithholdingTypes`, `useIssueInvoiceMutation` y la búsqueda de destinatarios. Recibe el borrador y el detalle por props, y no lee candidatas.
  - Sus ids son fijos, así que no caben dos formularios en la misma página.
  - El aviso «… facturada.» sale del formulario.
- **`IssueIncludedCharge`**, en `utils/invoice-merge.ts`, es `Pick<InvoiceMergeCandidate, "invoiceId" | "service" | "reference" | "date" | "lines">`. Las filas de C-CF-01 entran sin adaptar.
- **`InvoiceIssueDialog.vue`** queda como el marco:
  - el diálogo y el encabezado: «Facturar {depósito o referencia}», la modalidad, el período y «Cliente: …»;
  - el borrador y el detalle.
- **`InvoiceIssueLinesTable.vue`** queda sin la unión (D12). Tiene dos slots nuevos: `actions` y `notice`.
- **Lo que salió:**
  - `InvoiceMergePicker.vue`, con `rm`;
  - las funciones del buscador en `utils/invoice-merge.ts`;
  - `AppRequirementList`, de «Facturar».
- **Lo que se queda:** `mergedIssueLines`, `mergedLinesInput`, `mergeCandidateReference` y `useInvoiceMergeCandidates`, este último para FE-3.
- **`data-testid` nuevos:**
  - `invoice-issue-form`, con `data-mode`;
  - `invoice-issue-back` e `invoice-issue-change-charges`;
  - `invoice-issue-number-card` y `-number-hint`;
  - `invoice-issue-footer`;
  - `invoice-issue-status`, con `data-missing`, y `-status-text`, `-go` y `-more`;
  - `invoice-issue-net` e `invoice-issue-balance`.
- **Desvíos:**
  1. «Datos de la factura» lleva ícono y título, como pide el plan. El tablero no los lleva.
  2. Las secciones conservan la medida de `InvoiceIssueSection` (PI-32), no la del tablero.
  3. «Total de las líneas» va en el pie de la tarjeta de la tabla, no en un `tfoot`.
  4. Con la tasa pendiente, el pie muestra el mensaje del bloqueo, que nombra el depósito.
  5. **Los textos del pie por requisito** los escribió la fase, porque el tablero solo trae el del N.º:
     - «Falta el destinatario…»;
     - «Falta la fecha de la factura…»;
     - «Falta el N.º SIIGO…»;
     - «Los valores de las líneas deben ser mayores que cero.»;
     - «Las retenciones deben ser menores que el total.».

     Sin faltantes, el pie dice «Listo para facturar.» con «Neto a recibir $ X», o con «Saldo $ X» en una contado pagada.
  6. **La ayuda de «Detalle»** es un tooltip escrito en la fase. Lo revisa la fase I. No lleva la ayuda de «Observaciones» del tablero, que el plan no pide.
  7. **Las observaciones** se precargaban del detalle, y el campo salía abierto si las había. Antes se enviaba `null`. **Revertido el 2026-12-11** por decisión del usuario («Empezar vacío»; FE `54eddbe`): ver la fase I.
  8. **En el título**, la primera letra de la cabeza va en minúscula: «Facturar depósito …», «Facturar tiquete …».
  9. **La tarjeta N.º SIIGO:**
     - el placeholder es «Número SIIGO»;
     - en una no fiscal, va deshabilitada con «No aplica»;
     - el ámbar usa `--p-amber-*`, y `p-invalid` manda sobre el ámbar.
  10. **Las retenciones** llevan la línea de arriba continua y «Según el acuerdo de {cliente}». Por eso cambió una aserción de `invoice-withholdings-editor.spec.ts`.
  11. **Los avisos de $ 0 y de contado pagada** son un `Message` informativo en el slot `notice` de «Líneas».
- **Pruebas:**
  - `invoice-issue-dialog.spec.ts`, reescrita: 28 pruebas;
  - `invoice-issue-merge.spec.ts`: 7 pruebas, 5 de ellas del modo `consolidation`;
  - `test/unit/billing/invoice-merge.spec.ts`: 4 pruebas;
  - y las specs que importan lo tocado.

  QA-CF-09, 10, 11 y 13 se ven en la fase I.

### FE-2 (FE `37c86d4`, 2026-12-11)

Nota de cierre: `code_workspace/.orquestacion/consolidar-facturas/fe-2-cierre.md`. Trae los `data-testid` y la API para FE-3.

- **C-CF-01 en el frontend:**
  - `contracts/consolidation.ts`;
  - `services/consolidation.http.ts` y `.source.ts`, con la fuente real activa;
  - `composables/consolidation.queries.ts`;
  - la simulada, en `test/fixtures/billing/consolidation.mock.ts`.

  Al facturar o agrupar se invalida `['billing']`.
- **Las reglas del paso 1 y la base**, en `utils/consolidation.ts`. El estado del modal, que se conserva entre los pasos, está en `composables/useConsolidationState.ts`.
- **Los componentes:**
  - `InvoiceConsolidateEntry.vue`, nuevo y no nombrado en el plan. Junta el botón, el popover y el modal, y lo montan las cuatro pestañas en `#toolbarEnd`, con `initial="storage"` u `initial="otherServices"`;
  - `InvoiceConsolidateMenu.vue` (D2);
  - `InvoiceConsolidationDialog.vue` (D3);
  - `ConsolidationChargesStep.vue` (D4, D5 y D7);
  - `InvoiceGroupIssueForm.vue` (D8).
- **Las piezas del marco** se extrajeron de `InvoiceIssueForm` y las usan los dos formularios (D11):
  - `InvoiceIssueLayout`;
  - `InvoiceIssueSideCard`;
  - `InvoiceIssueNumberCard`;
  - `InvoiceIssueSummaryCard`;
  - `InvoiceIssueFooter`;
  - `InvoiceIssueStatus`.

  `InvoiceIssueForm` conserva sus ids, sus `data-testid` y su comportamiento, y sus specs de FE-1 siguen en verde sin cambios.
- **`AppOptionCards`** tiene la prop `compact`, de 36 px. El aspecto por omisión no cambia.
- **`open(preset)`**, en `InvoiceConsolidateEntry` o en `InvoiceConsolidationDialog`, abre el modal en el paso 1 con:
  - la opción;
  - la forma de pago: sin ella, «Cash»;
  - `customerId`;
  - `recipientKey`, que viene de `billToKey`: `customer:{id}`, `document:{documento}` o `final-consumer`;
  - `warehouseStorageId`;
  - `markedIds`. Se aplican cuando llegan las filas; sin ellos, se marca todo lo visible.

  **No admite** abrir en el paso 2 ni precargar los filtros. El modal emite `issued` (crédito) o `grouped` (contado).
- **Lo que salió (D13):**
  - `InvoiceGroupIssueDialog.vue`, con `rm`, y `pending-group-issue`;
  - de `utils/invoice-group.ts`, las reglas que solo usaba el diálogo;
  - `useInvoiceGroupCandidates` e `invoiceGroupKeys`.

  Se quedan las mutaciones de grupo y todo lo que usa «Consolidadas».
- **Desvíos:**
  1. **«Depósito»** se muestra como «{N.º} · {documento}», no como «{N.º} · {mercancía}», porque C-CF-01 no trae la mercancía y el contrato no se cambió.
  2. **El plazo bajo «Cliente»** sale de la configuración de facturación del cliente (C-F07-02). Sin configuración, solo sale el NIT.
  3. **El pie propio** lleva `bottom: -1.25rem` para quedar pegado al borde. Con el cuerpo desplazado asomaban filas debajo. Venía de FE-1 y el arreglo también corrige «Facturar».
  4. **El paso 2 de contado** dice «Pagado · n cobros» y «Facturar n cobros · $ X», como el plan. El tablero dice otra cosa.
  5. **Los íconos** son de PrimeIcons, con los tokens violeta y naranja.
- **Reglas que el plan no decidía** (se eligió lo más conservador):
  1. «Otros servicios» abre en «De contado».
  2. Nunca se elige solo un cliente, depósito o destinatario, aunque sea la única opción.
  3. Un cobro de contado con `billTo.kind = "Pending"` no tiene clave y no sale.
  4. Los depósitos sin cliente no salen en Almacenamiento, porque D5 parte del cliente del depósito.
  5. **El tipo de documento de una persona de contado** sale de `recipientIdType` del detalle (C-F08-06) del primer cobro marcado. Si no llega:
     - el pie dice «Falta el tipo de documento del destinatario…»;
     - no se envía.
  6. Si un 400 de los incluidos deja menos de 2 cobros marcados, el modal vuelve al paso 1.
- **Pruebas:**
  - **Specs:** `invoice-consolidation.spec.ts` (13 pruebas) y `consolidation.spec.ts` (17), más las de FE-1, sus importadores y las guardias.
  - **La guardia `watch-sources`** marcó una fuente de `watch`. Se corrigió el código, no la guardia.
  - **En el navegador** se usaron un API (5293, en el HEAD de BE-1) y un frontend (3013) aparte, ya detenidos. El API de 5281 corre desde antes de BE-1 y no tiene C-CF-01.
  - **Dos defectos** corregidos en la revisión: «Total con IVA» vacío en el paso 2 de contado, y el pie de arriba.

### FE-3 (FE `4fec897`, 2026-12-11)

Nota de cierre: `code_workspace/.orquestacion/consolidar-facturas/fe-3-cierre.md`. Trae los datos que necesita la fase I para QA-CF-12.

- **Archivos nuevos:**
  - `utils/consolidation-notice.ts`: el caso, las candidatas que cuentan, el texto y el preset;
  - `composables/useConsolidationNotice.ts`: las consultas y el aviso, más `provideConsolidationOpener` e `injectConsolidationOpener`.
- **`InvoiceIssueForm`:**
  - lleva el aviso en el slot `notice` de «Líneas», solo en el modo `single`;
  - emite `consolidate`, con el preset.
- **`InvoiceIssueDialog`** desmonta el formulario (`handingOff`), cierra sin guardar y reemite `consolidate`.
- **`open(preset)` de FE-2** no cambió: alcanzó para todo D15.
- **Los casos y sus consultas:**
  - **El caso** lo decide `consolidationNoticeKind(draft)`: `storage`, `otherCredit` o `cash`.
  - **Sin aviso ni consultas:** con la tasa pendiente, en una no fiscal y en una de $ 0.
  - **Los casos a crédito:**
    - leen C-ADF-01;
    - solo si hay candidatas, leen C-CF-01 de su opción, para armar el preset y comprobar que el paso 1 lo ofrece.
  - **El caso `cash`** lee solo C-CF-01 de contado.
  - Mientras cargan, o si fallan, no hay aviso, y el aviso nunca bloquea.
  - C-CF-01 comparte la clave de caché con el modal.
- **El preset** marca lo que el paso 1 marcaría a mano (D4), con este cobro siempre marcado:
  - **`storage`:**
    - el depósito del período que Almacenamiento ofrece;
    - el cliente de ese depósito;
    - los cobros del depósito sin los otros períodos.
  - **`otherCredit`:** el cliente se elige así:
    1. el del encabezado de «Facturar» por id, que es `depositCustomerId` o, sin depósito, el cliente de la factura;
    2. si no coincide, por nombre;
    3. si tampoco, el único cliente válido del cobro.

    Si queda más de uno y ninguno es el de «Facturar», no hay aviso.
  - **`cash`:** `billToKey` de la fila, con todos los cobros de esa clave.
- **El modal de cada lugar:**
  - **En Pendientes,** el enlace abre el modal de la pestaña, que se pasa con `provideConsolidationOpener`. En Almacenamiento, también desde el «Facturar» propio del panel.
  - **En Facturas, en el detalle de la factura y en «Borradores de almacenamiento»,** `InvoiceActionHost` monta un modal propio la primera vez que hace falta.
  - En cada lugar hay un solo modal de consolidación.
- **`data-testid` nuevos:**
  - `invoice-issue-consolidate`, con `data-kind`;
  - `invoice-issue-consolidate-text`;
  - `invoice-issue-consolidate-link`;
  - `invoice-issue-handoff`.
- **Desvíos:**
  1. El dueño del modal se pasa con `provide` e `inject`. Así no hay que subir un evento por cada página, y `InvoiceActionHost` no cambia su API.
  2. El «→» de D15 es el ícono `pi-arrow-right` del botón de enlace.
- **Reglas que el plan no decidía** (se eligió lo más conservador):
  1. **En el caso `cash`, n es el total de cobros pagados sin N.º del destinatario, con este incluido,** porque el texto de D15 no dice «más». En los casos a crédito, n son los otros, de C-ADF-01. Contar solo los otros es un cambio de una línea en `cashConsolidationNotice`.
  2. **El aviso sale solo si el enlace dejaría 2 o más cobros marcados, con este entre ellos.** Así nunca lleva a un paso 1 donde no se puede seguir.
  3. **El cobro tiene que estar en C-CF-01.** Así quedan fuera los que no se unen ni se agrupan.
- **Pruebas:**
  - las specs nuevas `invoice-issue-consolidate-notice.spec.ts` (12 pruebas) y `consolidation-notice.spec.ts` (11);
  - una prueba nueva en `pending-page.spec.ts`;
  - las de FE-1, FE-2 y las guardias.
- **Revisión en el navegador:** se hizo en 5293 y 3013, que ya se detuvieron.
  - **Se vio:**
    - el aviso del montacargas QAC101 a crédito y su enlace;
    - el de la báscula 2026T00022 de contado;
    - el enlace desde el detalle de la factura;
    - la ausencia del aviso en el período 2026BA00001.
  - **No se vio:** el aviso de un período con más cobros, porque faltan datos, ni el enlace desde Facturas ni desde «Borradores de almacenamiento».

### I (BE `88b91787`, FE `502ce11`, docs `9c144c0`, 2026-12-11)

Nota de cierre: `code_workspace/.orquestacion/consolidar-facturas/i-cierre.md`. Informe: `sprint-11/informe-qa-consolidar-facturas-2026-12-11.md`, con sus evidencias en `sprint-11/evidencias-consolidar-facturas/`.

- **Compuertas** (antes → después, sobre los commits finales):

  | Compuerta | Antes | Después |
  | --- | --- | --- |
  | `dotnet build Wms.sln` | 0 errores | 0 errores |
  | `Wms.Tests` | 3847 | 3848/3848 |
  | `Wms.IntegrationTests` | 1281 | 1293/1293 |
  | `yarn test` | 1730 en 259 archivos | 1787/1787 en 265 archivos |
  | `yarn typecheck` | 0 | 0 |
  | lint, sin `.claude/**` | 44 errores y 144 avisos | Igual; ninguno en archivos de este plan |
  | `yarn build` | Exit 0 | Exit 0 |

- **QA:** QA-CF-01 a 14 en PASA.
  - **No verificables en local**, cubiertos por specs:
    - la fila y el pie con la tasa pendiente (04 y 10), porque no hay ningún depósito en dólares sin tasa;
    - «+ Agregar observaciones» plegado (09), porque todos los borradores traen observaciones.
  - **Lo que facturaron los casos:**
    - QA-CF-05: una sola factura en «Consolidadas», que después se anuló y se refacturó para QA-CF-14;
    - QA-CF-07: un grupo de contado, que después se deshizo;
    - QA-CF-08: una sola factura a crédito con cobros de dos depósitos.
- **Defectos**, los dos verificados:
  - **`DEF-F11-042` (MAJOR).** El modal se quedaba en «Cargando la factura…» después de facturar, a crédito y de contado.
    - **Causa:** la invalidación de `['billing']` volvía a leer C-CF-01 y desmontaba el formulario antes de que emitiera `issued`.
    - **Corrección:** el diálogo congela lo que muestra el paso 2 mientras envía (FE `502ce11`).
  - **`DEF-F11-041` (MINOR).** La prueba de contado de BE-1 no estaba aislada y fallaba con la suite completa (BE `88b91787`). Solo tocó la prueba.
- **Documentos:**
  - `DEC-112`, con sus enmiendas a `DEC-109`, `DEC-110` y `DEC-111`;
  - PI-32: los modales con pie fijo, los requisitos y el modal de consolidación;
  - `contexto/estado.md`;
  - las fichas `DEF-F11-041` y `DEF-F11-042`, con su fila en el índice.
- **Servidores:** quedan corriendo el API en 5281, reiniciado en el HEAD de BE, y el frontend en 3000.
- **Observaciones para el usuario:** son 12, en §4 del informe. Dos piden decisión:
  - las observaciones precargadas (FE-1, desvío 7) traen texto técnico con un identificador interno, que se guardaría en la factura;
  - al refacturar una consolidada, la confirmación muestra solo el valor del período. Ese texto ya existía antes de este plan.
- **Decisión del usuario sobre la observación 2 (2026-12-11):** «Empezar vacío» (FE `54eddbe`, docs `7f3de98`).
  - **El cambio:** «Observaciones» de «Facturar» empieza vacío y plegado, con «+ Agregar observaciones», aunque el borrador las traiga. Sin texto se envía `null`, como antes de FE-1.
  - **Dónde rige:** en los dos modos, el de «Facturar» y el de la consolidación.
  - **Qué enmienda:** el punto de D10 «Si el borrador ya trae observaciones, el campo sale abierto». Queda anotado en `DEC-112`.
  - **Pruebas:** `yarn test` 1788/1788, `yarn typecheck` 0 y lint de lo tocado sin errores.
  - **QA-CF-09:** la parte de «+ Agregar observaciones» plegado pasó a PASA en el navegador, con sus evidencias en `evidencias-consolidar-facturas/qa-cf-09-observaciones-*`.
