# Plan cerrado — «Consolidar facturas» con unión manual y destinatario al final

> **Fecha:** 12 de diciembre de 2026.
>
> **Estado:** **aprobado por el usuario el 2026-12-12, con P10 = A** («Sí, con P10 = A»). **En pausa desde el mismo día, antes de lanzar ninguna fase:** el usuario está revisando Almacenamiento a fondo y avisará sus conclusiones, que pueden cambiar este plan. No se ha tocado código.
>
> **Origen:** el análisis `analisis/analisis-consolidacion-manual-2026-12-11.md` (opción B: la propuesta del usuario, con guardas) y las respuestas del usuario del 2026-12-12:
> - P6: «Si se unen depositos de clientes distintos, la factura solo carga la linea, retenciones y plazos el operario las pone manualmente.»
> - «Para servicios: Si todas las selecciones el destinatario es el mismo, se precarga en el paso 2 toda la información que corresponda, sino en el paso 2 se muestra la advertencia y el operario debe llenar los campos que faltan».
> - «Para almacenamiento: Si las selecciones coinciden el cliente y/o destinatario, en el paso 2 de facturar se precargar la información correspondiente, sino coincide no se precarga lo que corresponda, se muestra la advertencia y el operario arma la factura (agrega retenciones y la información que falte).»
> - P1, P3, P4, P5, P7 y P9 no tuvieron objeción: van con la recomendación del análisis (D3 a D8). El usuario aprobó el plan con ellas.
>
> **Base:** BE `ac/ajustes-demo-facturacion` `86df79ec`; FE `ac/ajustes-demo-facturacion` `201e14b`; docs `main` `e4bc02c`.
>
> **Rama:** la misma, `ac/ajustes-demo-facturacion`. La fusión de toda la rama en `develop` sigue esperando la aprobación del usuario.
>
> **Backend:**
> - cambia la regla de qué se une (D9 y D10);
> - C-ADF-02 suma `paymentTermDays` (D11).
>
> **Migración:** ninguna.
>
> **Ejecución:** cada fase en su propia sesión (Opus 5.5, esfuerzo alto), lanzada por la sesión orquestadora, que registra aquí el cierre de cada fase. Las notas de cierre van en `code_workspace/.orquestacion/consolidacion-manual/`, fuera de git.
>
> **Rutas:** `B/` = `Backend/wms-api/`, `BA/` = `B/Wms.Application/`, `F/` = `Frontend/wms/`, `FB/` = `F/app/features/billing/`, `D/` = `docs/`.

## 1. Estado actual (con su fuente)

El detalle está en §3 del análisis. Aquí va lo que este plan cambia.

| Qué | Hoy | Fuente |
| --- | --- | --- |
| El paso 1 | Obliga a elegir el destinatario y, en Almacenamiento, un depósito. Al cambiar un filtro marca todo lo visible, y lo oculto no entra en la factura | `FB/utils/consolidation.ts:124-129`, `:188-195`, `:326-327`, `:353-356`; `FB/composables/useConsolidationState.ts:74-77`, `:91-97` |
| El destinatario del paso 2 | Va fijo. A crédito se envía `recipient: null`; de contado, el del paso 1 | `FB/components/InvoiceIssueForm.vue:409`, `:458-467`; `FB/components/InvoiceGroupIssueForm.vue:99-106`, `:164-170` |
| El backend al unir | Rechaza el cobro de otro destinatario. Valida la unión antes de asignar el destinatario del request. La regla del período mira cada incluido solo contra la base | `BA/Billing/Common/Services/InvoiceMerge.cs:93-94`, `:444`, `:462-463`; `BA/Billing/Commands/IssueInvoice/IssueInvoiceHandler.cs:62-77` |
| **El plazo de pago** | **No se digita.** El backend calcula el vencimiento con los días del cliente del depósito de la base o, sin él, del destinatario; sin acuerdo, 30 días. El paso 2 solo lo muestra: «Paga a d días» y «Vence el …» | `IssueInvoiceHandler.cs:128-131`; `BA/Billing/Common/Services/BillingService.cs:17`, `:99-108`; `BA/Billing/Queries/GetInvoiceIssueDraft/GetInvoiceIssueDraftHandler.cs:42-47`; `InvoiceIssueForm.vue:246-254`, `:289-291`, `:452` |
| **Las retenciones** | Se precargan del mismo dueño del plazo (sin depósito, solo si el destinatario tiene el rol Cliente). La operaria las edita, las quita y las agrega, y van en el request | `GetInvoiceIssueDraftHandler.cs:49-67`, `:104-116`; `InvoiceIssueForm.vue:180`, `:411`, `:573-580` |
| El cliente del depósito de la factura | Solo lo tienen las facturas de un período. En báscula, guía y montacargas es nulo: su plazo y sus retenciones son los del destinatario | `B/Wms.Domain/Entities/Billing/Invoice.cs:40-45`; `BA/Billing/Common/Services/StorageBillingService.cs:553` |
| La mora | La deuda de una factura cuenta para el cliente del depósito o, sin él, para el destinatario | `BA/Billing/Common/Services/ClientCreditBlockEvaluator.cs:78`; `BA/Billing/Jobs/OverdueSweep.cs:25` |
| C-CF-01 | Cada fila ya trae `deposits[]`, `customers[]` (los clientes del cobro: el de su depósito o el de su documento) y `billTo`. `scope=Storage` trae los cobros de cualquier depósito | `FB/contracts/consolidation.ts`; `BA/Billing/Queries/GetConsolidationCharges/GetConsolidationChargesQuery.cs:165` |
| De contado | El backend no pide el mismo destinatario, y asigna el del request a cada cobro del grupo | `BA/Billing/Common/Services/InvoiceGroupRules.cs:71-86`; `BA/Billing/Commands/InvoiceGroups/CreateInvoiceGroup.cs:99-112` |

## 2. Decisiones

### Respondidas por el usuario el 2026-12-12

**D1 — Qué se precarga en el paso 2 (P6 y sus dos precisiones).** Cada dato se precarga solo si no hay duda de quién es.

| Lo marcado | Destinatario | Plazo de pago y retenciones |
| --- | --- | --- |
| Con algún período (solo pasa en Almacenamiento) | Si todos los cobros tienen el mismo | Si todos los cobros son de **un solo cliente:** los de ese cliente, como hoy |
| A crédito, sin período | Si todos tienen el mismo | Si todos tienen el **mismo destinatario:** los de ese destinatario, como hoy |
| De contado | Si todos tienen el mismo | No aplica: de contado no lleva plazo ni retenciones |

- **«Cliente» de un cobro** son sus `customers[]` de C-CF-01. Se cuentan los clientes distintos entre todos los cobros marcados. Un cobro sin cliente no cuenta, y una guía de depósitos de dos clientes cuenta dos.
- **«Mismo destinatario»** es la misma clave `billToKey` (D1 de `DEC-114`). Un cobro sin destinatario nunca coincide.
- **Lo que no se precarga sale vacío:**
  - el destinatario, obligatorio;
  - el plazo de pago, obligatorio;
  - las retenciones, que son opcionales: «Sin retenciones» hasta que la operaria las agregue.
- **Lo que salió vacío no se llena solo** al elegir el destinatario. La operaria lo pone.
- **Lo precargado se comporta como hoy:** el destinatario y las retenciones se pueden cambiar, y el plazo es de solo lectura.
- **Lectura de un caso que el usuario no nombró:** en Almacenamiento, si se marcan solo servicios de depósitos, sin ningún período, rige la fila «A crédito, sin período». Hoy el plazo y las retenciones de un servicio son los de su destinatario, no los del cliente del depósito (§1).

**D2 — Avisa y no bloquea (P2, confirmada por las precisiones).** Mezclar clientes o destinatarios no impide seguir. El aviso sale en el paso 1 (D12) y en el paso 2 (D16).

### Sin objeción: van con la recomendación del análisis

**D3 — El filtro solo filtra (P1).** Nada sale marcado al abrir. La casilla del encabezado marca o desmarca lo visible. Lo marcado se conserva aunque un filtro lo oculte, y entra en la factura. Vuelve a regir la regla general de `DEC-111` (D5 a D7).

**D4 — Se quedan las dos entradas (P3),** con otro alcance:
- **Almacenamiento:** a crédito; los períodos y los servicios de uno o varios depósitos.
- **Otros servicios:** báscula, guía y montacargas, de contado o a crédito, sin períodos.

**D5 — Una factura con un período sale solo a un tercero registrado (P4),** y el backend lo exige (D10). Sin período, puede salir a un tercero, a una persona no registrada o al consumidor final.

**D6 — Un período por depósito en cada factura (P5).** El backend lo valida entre todos los cobros, no solo contra la base (D9).

**D7 — De contado, cada cobro queda a nombre del destinatario del grupo (P7).** Deshacer el grupo no devuelve el anterior, y su diálogo lo dice (D18).

**D8 — La tabla abre con todos los cobros de la variante, por fecha (P9).**
- **Sin desplazamiento virtual.** Cambia la recomendación del análisis: las filas tienen alto variable (las notas bajo «Referencia») y el desplazamiento virtual de PrimeVue pide un alto fijo.
- Sin filtros en el servidor y sin conteo en staging. Si el volumen real lo pide, es un trabajo aparte (§8).

### El backend

**D9 — La regla de unir (C-ADF-02 y C-ADF-01).**
- **Sale «mismo destinatario»** de `InvoiceMergeRules.RejectReason` y de las candidatas. Sale el 400 «El cobro {referencia} es de otro destinatario.».
- **Un período por depósito, entre todos** los cobros: la base y los incluidos (D6). El 400 es el de hoy: «El período {referencia} es del mismo depósito: factúrelo por separado.».
- **Lo demás no cambia:**
  - solo borradores a crédito sin N.º, sin pagos, sin grupo, que no son de $ 0, «No aplica» ni refacturación;
  - contado y crédito no se mezclan;
  - la tasa pendiente bloquea.

**D10 — El destinatario de la factura unida.**
- Es el `recipient` del request. Si no viene, el de la base.
- **Si la base y los incluidos no tienen todos el mismo destinatario, `recipient` es obligatorio.** 400: «Los cobros tienen destinatarios distintos: indique a nombre de quién sale la factura.».
- **El tercero registrado debe estar relacionado** con la base o con algún incluido, o tener el rol Cliente. Hoy `InvoiceRecipientAssigner` mira solo la base (`BA/Billing/Common/Services/InvoiceRecipientAssigner.cs:46-65`).
- **Con un período,** en la base o en un incluido, el destinatario final debe ser un tercero registrado (D5). 400: «Una factura con un período de almacenamiento sale a nombre de un tercero registrado.». Vale también para «Facturar» de un solo período.

**D11 — `paymentTermDays` en C-ADF-02.**
- Opcional; entero de 0 a 365. El tope es técnico: el acuerdo del cliente solo pide que no sea negativo.
- **Solo al unir.** Sin `includeInvoiceIds`, 400: «El plazo de pago solo se indica al consolidar.».
- **Si viene,** el vencimiento es la fecha de la factura más esos días. Si no viene, se calcula como hoy.
- **Es obligatorio cuando el plazo no tiene un solo dueño,** con la regla de D1 en una clase pura: con un período, más de un cliente entre la base y los incluidos; sin período, destinatarios distintos. 400: «Los cobros son de varios clientes o destinatarios: indique el plazo de pago.».
- **Las retenciones no cambian:** ya van en el request.
- **La mora no cambia** (P10 = A): la deuda de la factura unida sigue contando para el cliente del depósito de la base o, sin él, para el destinatario.

### El paso 1

**D12 — La tabla libre.**
- **Salen los `Select` «Destinatario» y «Depósito».** En Otros servicios se quedan las tarjetas «Forma de pago».
- **La tabla trae todas las filas** de C-CF-01 de la variante, en el orden del API.
- **Columnas,** cada una con su filtro en la fila de filtros (`AppDataTableFilter`):

  | Variante | Columnas |
  | --- | --- |
  | Almacenamiento | Casilla · Depósito · Cliente · Servicio · Referencia · Destinatario · Fecha · Total |
  | Otros servicios | Casilla · Fecha · Servicio · Referencia · Depósito · Cliente · Destinatario · «Valor pagado» (de contado) o «Total» |

  - **«Depósito»:** el N.º en `font-mono`; varios, separados por coma; «—» sin depósito. El filtro es el de hoy (varias opciones, con buscador por N.º y por documento), ahora en las tres variantes.
  - **«Cliente»:** los nombres de `customers[]`; «—» sin cliente. Filtro de varias opciones con buscador por nombre y por documento.
  - **«Destinatario»:** el nombre y, debajo, el tipo en texto pequeño atenuado, con los textos de `RECIPIENT_MODE_LABELS`; «Sin destinatario» si no tiene. Filtro de varias opciones con buscador por nombre y por documento.
  - **«Referencia»:** como hoy. Debajo, en texto pequeño, lo que hoy va en «Detalle»: el período, el tipo de vehículo del montacargas o la placa. Siguen «Tasa de cambio pendiente» y la nota del período, que pasa a decir «Un período por depósito».
  - **Salen** la columna «Detalle» y «También del depósito …»: la columna «Depósito» ya los lista todos.
  - «Servicio» y «Fecha» no cambian.
- **Sobre la tabla,** a la derecha del título: «Solo marcados» (el `ToggleSwitch` de `F/app/features/rates/components/BulkTariffCustomerPicker.vue:153`) y «Limpiar filtros» cuando hay alguno.
- **El marcado (D3):**
  - cambiar un filtro, «Limpiar filtros» o «Solo marcados» no marca ni desmarca nada;
  - la casilla del encabezado marca o desmarca lo visible que se puede marcar, y conserva lo marcado que el filtro oculta;
  - cambiar la forma de pago limpia los filtros y lo marcado, como hoy;
  - al marcar un período se desmarca el otro período del mismo depósito, esté a la vista o no (D6).
- **Los contadores:**
  - el pie de la tabla: «k de n», los marcados a la vista entre las filas a la vista, y «Marcados $ X», de todos los marcados;
  - el pie del paso: «n cobros marcados · $ X» y, si hay marcados ocultos, «(m fuera del filtro)».
- **Los avisos (D2),** encima del resumen del pie, cada uno en una línea de texto pequeño con el ícono ámbar de `DEC-113`:

  | Cuándo | Texto |
  | --- | --- |
  | Destinatarios distintos, de contado o con algún período | «Los cobros marcados tienen n destinatarios: en el paso 2 se elige a nombre de quién sale la factura.» |
  | Destinatarios distintos, a crédito y sin período | «Los cobros marcados tienen n destinatarios: en el paso 2 se eligen el destinatario, el plazo de pago y las retenciones.» |
  | Con algún período y más de un cliente | «Los cobros marcados son de n clientes: en el paso 2 se ponen el plazo de pago y las retenciones.» |

  Un cobro sin destinatario cuenta como un destinatario más.
- **Los textos:**
  - el título de Almacenamiento: «Borradores a crédito de depósitos»; los otros dos no cambian;
  - sin filas: «No hay cobros para consolidar.»; con filtros: «Ningún cobro con estos filtros.»; con «Solo marcados»: «Ningún cobro marcado.»;
  - la nota bajo la tabla: «El filtro no marca: la casilla del encabezado marca lo que se ve. Lo marcado se conserva aunque el filtro lo oculte.». En Almacenamiento sigue: «Para juntar servicios sin depósito, use «Otros servicios».». En Otros servicios a crédito sigue: «Sin períodos de almacenamiento: esos van en «Almacenamiento».».
- **«Siguiente: facturar»** sigue pidiendo 2 o más cobros.

**D13 — El menú y el encabezado.**
- **El menú «Consolidar facturas»:** las mismas dos opciones y los mismos atajos. Las descripciones:
  - Almacenamiento: «Períodos y servicios de depósitos, a crédito»;
  - Otros servicios: «Báscula, guía y montacargas, de contado o a crédito».
- **La línea de contexto del paso 1:**
  - Almacenamiento: «A crédito | Períodos y servicios de uno o varios depósitos»;
  - Otros servicios: «Una factura para varios cobros | De contado o a crédito, sin mezclar».
- **La del paso 2:** «A crédito · n cobros» (en Almacenamiento suma «· Depósito {N.º}» o «· n depósitos») o «De contado · n cobros pagados». Ya no dice «Destinatario: …»: ahora es un campo del formulario.

### El paso 2

**D14 — A crédito (`InvoiceIssueForm`, modo `consolidation`).**
- **El destinatario.** Sale el campo fijo con candado. Vuelve el destinatario de «Facturar» de una sola factura:
  - **con un período:** el `Select` «Destinatario» de terceros con el «+» (`InvoiceRecipientSelect`), sobre la factura base;
  - **sin período:** las tarjetas de `AppRecipientPicker` «Tercero registrado», «Persona no registrada» y «Consumidor final»;
  - **sin «Conductor del vehículo»:** C-CF-01 no dice quién es el conductor de cada cobro. Un conductor entra como persona no registrada; si es el destinatario común, sale precargado con sus datos;
  - **precargado (D1):** abre con el destinatario común, como «Facturar» abre con el del borrador;
  - **sin precarga:** abre en «Tercero registrado», vacío, con «Buscar por nombre o NIT…». El documento no sale hasta elegir.
- **El plazo de pago.**
  - **Precargado:** como hoy. «{documento} · Paga a d días» bajo el destinatario, con «(de {cliente})» si los días son de otro, y «Vence el …» bajo la fecha.
  - **Sin precarga:** el campo «Plazo de pago (días)», bajo «Fecha de la factura». Es un `InputNumber` entero de 0 a 365, obligatorio, que empieza vacío. Su ayuda dice «Vence el dd/mm/aaaa» cuando hay fecha y plazo. Bajo el destinatario queda solo el documento.
- **Las retenciones.**
  - **Precargadas:** como hoy, con la etiqueta «Acuerdo del cliente».
  - **Sin precarga:** «Sin retenciones», sin la etiqueta. «+ Agregar» funciona igual.
- **Los requisitos del pie:** se suma `term`, después de `date`: «Falta el **plazo de pago** para poder facturar.». Cuenta solo si el plazo no está precargado. Sin destinatario elegido sale el de hoy: «Falta el **destinatario** para poder facturar.».
- **El envío (C-ADF-02):**
  - `recipient` lleva el destinatario elegido. Va `null` solo si el precargado es una persona no registrada y la operaria no la tocó (P9 de «Facturar»: la persona del borrador queda como está);
  - `paymentTermDays` va siempre: el precargado o el digitado. Así el vencimiento guardado es el que vio la operaria.
- **No cambian** «Líneas», «Detalle», la tarjeta «N.º SIIGO», el resumen, «Atrás» ni «Cambiar cobros (paso 1)».
- **«Facturar» de una sola factura no cambia.**

**D15 — De contado (`InvoiceGroupIssueForm`).**
- Sale el campo fijo. Van las tres tarjetas de `AppRecipientPicker`, con «¿A quién se factura?» y `InvoiceRecipientSelect` en «Tercero registrado», sobre el cobro marcado más antiguo.
- **La precarga (D1):** el tercero queda elegido; el consumidor final abre en su tarjeta; la persona abre en «Persona no registrada» con su nombre, tipo y número. El tipo del documento sale de `billTo.idType` o, si falta, del detalle del cobro, como hoy.
- Bajo el destinatario: el documento y «n cobros pagados».
- **El requisito:** «Falta el **destinatario** para poder facturar.».
- C-ACF-06 no cambia.

**D16 — Los avisos del paso 2 (D2),** en el pie, encima del estado, con el ícono ámbar:

| Cuándo | Texto |
| --- | --- |
| Destinatarios distintos, a crédito | «Los cobros tienen n destinatarios: la factura sale a nombre del que se elija aquí.» |
| Destinatarios distintos, de contado | «Los cobros tienen n destinatarios: cada cobro queda a nombre del que se elija aquí.» |
| Con algún período y más de un cliente | «Los cobros son de n clientes: el plazo de pago y las retenciones se ponen a mano. La deuda cuenta para {cliente del depósito de la base}.» |
| A crédito, sin período y con destinatarios distintos | «El plazo de pago y las retenciones se ponen a mano.» |

La segunda frase del tercer aviso sale de P10 = A: la deuda cuenta para el cliente del período más antiguo.

### El aviso de «Facturar» y «Deshacer grupo»

**D17 — El aviso de consolidar en «Facturar» de un solo cobro (D15 de `DEC-112`).**
- **En un período:** «El depósito {N.º} tiene n cobros más a crédito.» cuenta los borradores a crédito del depósito, de cualquier destinatario, sin sus otros períodos. El enlace abre Almacenamiento con el filtro «Depósito» puesto, y el período y esos cobros marcados.
- **En otro servicio, a crédito o de contado:** sigue contando por el destinatario del cobro, con los textos de hoy. El enlace abre Otros servicios con el filtro «Destinatario» puesto y esos cobros marcados.
- Sale solo si quedarían 2 o más cobros marcados, como hoy.
- Lee C-CF-01 directamente y deja de leer C-ADF-01.
- **La precarga** (`IConsolidationPreset`) lleva la opción, la forma de pago, los filtros y los cobros marcados. Salen `recipientKey` y `warehouseStorageId`. Es lo único que abre la tabla con cobros marcados.

**D18 — «Deshacer grupo»** suma una línea a su diálogo: «Los cobros vuelven a Pendientes a nombre de {destinatario del grupo}.» (D7).

## 3. Contratos

| Contrato | Cambio |
| --- | --- |
| C-ADF-02 (`PATCH billing/invoices/{id}/issue`) | **Aditivo:** `paymentTermDays` (entero de 0 a 365, opcional). Cambia la regla de unir (D9). Sale un 400 y entran cuatro (D10 y D11) |
| C-ADF-01 (`GET billing/invoices/{id}/merge-candidates`) | Sin cambio de forma. Las candidatas ya no se filtran por destinatario. Queda sin uso en la pantalla |
| C-CF-01, C-ACF-06 y C-F08-07 | Sin cambio |

Sin migración.

## 4. Archivos

| Fase | Archivos (principales) |
| --- | --- |
| BE-1 | **Cambian:**<br>• `BA/Billing/Common/Services/InvoiceMerge.cs`: `RejectReason`, las candidatas y `LoadValidatedAsync` (D9)<br>• `BA/Billing/Commands/IssueInvoice/IssueInvoiceCommand.cs`, `IssueInvoiceValidator.cs` e `IssueInvoiceHandler.cs` (D10 y D11)<br>• `BA/Billing/Common/Services/InvoiceRecipientAssigner.cs` (D10)<br>• `B/Wms.Api/Controllers/v1/BillingController.cs`: el request de «Facturar» (`:341`, `:1022`)<br>**Nuevo:** la regla pura de D1 y D11, en `BA/Billing/Common/Services/`<br>**Pruebas:** `B/Wms.Tests/Billing/InvoiceMergeRulesTests.cs` y las de la regla nueva; `B/Wms.IntegrationTests/Billing/InvoiceMergeTests.cs`; regresión de `ConsolidationChargesTests.cs` e `InvoiceGroupTests.cs` |
| FE-1 | **Cambian:**<br>• `FB/contracts/invoice-issue.ts` (D11)<br>• `FB/components/InvoiceIssueForm.vue` (D14 y D16)<br>• `FB/components/InvoiceGroupIssueForm.vue` (D15 y D16)<br>• `FB/components/InvoiceConsolidationDialog.vue` y `FB/composables/useConsolidationState.ts`: pasan la precarga al paso 2<br>**Nuevo:** `FB/utils/consolidation-preload.ts`, la regla pura de D1, con su spec<br>**Sale:** `FB/components/InvoiceIssueFixedRecipient.vue`<br>**Specs:** `test/components/billing/invoice-consolidation.spec.ts`, `invoice-issue-merge.spec.ts`, `invoice-issue-dialog.spec.ts` e `invoice-group.spec.ts`; la fuente simulada `test/fixtures/billing/consolidation.mock.ts` |
| FE-2 | **Cambian:**<br>• `FB/utils/consolidation.ts` y `FB/composables/useConsolidationState.ts` (D3, D6 y D12)<br>• `FB/components/ConsolidationChargesStep.vue` (D12)<br>• `FB/components/InvoiceConsolidateMenu.vue` (`:30-31`) e `InvoiceConsolidationDialog.vue` (`:133-149`) (D13)<br>• `FB/utils/consolidation-notice.ts` y `FB/composables/useConsolidationNotice.ts` (D17)<br>• `FB/components/InvoiceGroupBlock.vue` (`:164-172`) (D18)<br>**Specs:** `test/unit/billing/consolidation.spec.ts` y `consolidation-notice.spec.ts`; `test/components/billing/invoice-consolidation.spec.ts` e `invoice-issue-consolidate-notice.spec.ts` |
| I | **Documentos:**<br>• `D/contexto/decisiones.md`: `DEC-115`, con sus marcas en `DEC-109`, `DEC-111`, `DEC-112`, `DEC-113` y `DEC-114` (§7.6 del análisis)<br>• `D/contexto/patrones-de-interfaz.md` (PI-32, «Modal de consolidación»)<br>• `D/contexto/estado.md` y `D/planes/README.md`<br>• el informe `D/planes/sprint-11/informe-qa-consolidacion-manual-2026-12-12.md`, con sus evidencias en `D/planes/sprint-11/evidencias-consolidacion-manual/` |

## 5. Fases

| Fase | Qué | Depende de | Cierre |
| --- | --- | --- | --- |
| BE-1 | D5, D6 y D9 a D11 | — | Pendiente |
| FE-1 | El paso 2: D1 y D14 a D16, con el campo nuevo de D11 | — (en paralelo con BE-1) | Pendiente |
| FE-2 | El paso 1 y lo demás: D3, D4, D8, D12, D13, D17 y D18 | FE-1 | Pendiente |
| I | • Compuertas completas del BE y del FE<br>• reiniciar el API (5281) con BE-1<br>• QA-CM-01 a 14 en el navegador<br>• documentos<br>• deja corriendo el API (5281) y el frontend (3000) | BE-1, FE-1 y FE-2 | Pendiente |

- **Por qué el paso 2 va primero.** Con el paso 1 de hoy, todo llega al paso 2 con el mismo destinatario, así que FE-1 deja la pantalla funcionando igual, con el destinatario precargado y editable. FE-2 abre la tabla y con ella aparecen los casos mezclados. Ninguna fase deja la pantalla a medias.
- **BE-1 y FE-1 corren a la vez,** porque tocan repos distintos. FE-1 programa contra el contrato de §3 y lo prueba con la fuente simulada.
- **Las pruebas:** cada fase corre solo las de lo que toca, el lint, `yarn typecheck` y `dotnet build`. La suite completa va en la fase I.

## 6. QA (local, navegador)

Los datos se preparan solo con la app o con el API, nunca con SQL. Hoy la base local no tiene períodos en Borrador: hay que prepararlos. **QRI120 y QRI223 no se tocan:** son de la QA del usuario.

| Caso | Qué se verifica |
| --- | --- |
| QA-CM-01 | **El paso 1 (D3 y D12):** abre sin nada marcado; un filtro no marca; la casilla del encabezado marca lo visible; lo marcado se conserva al cambiar el filtro y cuenta en el pie, con «(m fuera del filtro)»; «Solo marcados» lo muestra |
| QA-CM-02 | **Las columnas (D12):** «Depósito», «Cliente» y «Destinatario» salen con su filtro en las tres variantes; un cobro cuyo destinatario no tiene otro cobro sale en la tabla |
| QA-CM-03 | **Casos 1 y 4:** el período y el montacargas de un depósito cuyo cliente tiene «Facturar a». En el paso 2 el destinatario sale vacío, con su aviso; el plazo y las retenciones, precargados con los del cliente. Se elige el «Facturar a» y sale una sola factura |
| QA-CM-04 | **Caso 5, un cliente:** períodos de dos depósitos del mismo cliente y del mismo destinatario. Todo sale precargado y sale una sola factura |
| QA-CM-05 | **P6:** períodos de depósitos de dos clientes. Salen los dos avisos; «Plazo de pago (días)» vacío y obligatorio; «Sin retenciones». Con el plazo digitado, el vencimiento de la factura es la fecha más esos días |
| QA-CM-06 | **Un período por depósito (D6):** al marcar un segundo período del mismo depósito se desmarca el primero, con «Un período por depósito». Por el API, dos períodos del mismo depósito entre los incluidos dan 400 |
| QA-CM-07 | **Otros servicios a crédito, mismo destinatario:** el destinatario, el plazo y las retenciones salen precargados |
| QA-CM-08 | **Otros servicios a crédito, destinatarios distintos:** el aviso; el destinatario vacío; el plazo y las retenciones a mano. Se factura a una persona no registrada |
| QA-CM-09 | **Caso 3:** de contado, las básculas de un día con destinatarios distintos, a «Consumidor final». Sale un grupo, y cada cobro queda a nombre de «Consumidor Final» |
| QA-CM-10 | **De contado, mismo destinatario:** sale precargado y se puede cambiar |
| QA-CM-11 | **El backend (D9 a D11),** por el API: sin `recipient` con destinatarios distintos, 400; sin `paymentTermDays` con clientes distintos, 400; un período a una persona no registrada, 400; `paymentTermDays` sin `includeInvoiceIds`, 400; un cobro de otro destinatario ya se une |
| QA-CM-12 | **El aviso de «Facturar» (D17):** un período con cobros del depósito a nombre de otro destinatario los cuenta, y su enlace abre Almacenamiento con el filtro «Depósito» y los cobros marcados |
| QA-CM-13 | **«Deshacer grupo» (D18):** el diálogo dice a nombre de quién vuelven los cobros, y vuelven así a Pendientes |
| QA-CM-14 | **Regresión:** «Facturar» de una sola factura no cambia (destinatario, plazo y retenciones); la tasa pendiente bloquea la fila; contado y crédito no se mezclan; lo de `DEC-113` sigue igual (los avisos al pie, la «X», el popover y el resumen) |

## 7. Riesgos

- **Una unión a crédito equivocada no se separa.** Anular y refacturar devuelve un solo borrador con todas las líneas (§3.4 del análisis). Lo bajan: nada marcado al abrir, las columnas de cliente y destinatario, los avisos y el paso 2 como revisión.
- **El plazo a mano puede quedar mal digitado.** Queda en el vencimiento de la factura, y de él dependen el estado «Vencida» y la mora. El campo muestra «Vence el …» antes de facturar.
- **La mora de una factura de varios clientes cuenta solo para uno** (P10).
- **Se pierde «mismo destinatario» como red de seguridad del backend.** La reemplazan las reglas de D9 a D11.
- **Muchos cobros en la tabla.** C-CF-01 no pagina y la tabla no tiene desplazamiento virtual (D8). El volumen real de staging no se conoce.
- **El destinatario original de cada cobro se reemplaza** al unir o agrupar. De contado, deshacer no lo devuelve (D7).

## 8. Fuera de este plan

- Separar una unión a crédito ya facturada.
- Filtros de C-CF-01 en el servidor, y el conteo de cobros pendientes en staging.
- Que la deuda de una factura de varios clientes cuente para todos ellos (P10, opción C).
- Editar el plazo cuando sale precargado, y digitarlo en «Facturar» de una sola factura.
- Unir contado con crédito, y dos períodos de un mismo depósito.
- Devolver a cada cobro su destinatario anterior al deshacer un grupo: pide una migración.

## 9. Preguntas para el usuario

Todas respondidas el 2026-12-12: el usuario aprobó el plan con «Sí, con P10 = A».

- **P10 — ¿A qué cliente se le cuenta la deuda de una factura que une depósitos de clientes distintos?** Hoy la deuda de una factura con período cuenta para el cliente del depósito de la base, y de ella depende el bloqueo de salidas por mora.
  - **A (elegida): al cliente del período más antiguo, como hoy.** Sin cambio de código. El aviso del paso 2 lo dice (D16).
  - B: al destinatario de la factura. Pide que la factura de varios clientes quede sin cliente del depósito. Toca las listas de Facturas, la búsqueda por cliente y la refacturación: necesita su propio análisis.
  - C: a todos los clientes de sus depósitos. Es lo más justo y lo más caro: cambia cómo se calcula la mora en cuatro lugares.
- **Aprobado con el plan, sin objeción:**
  - la lectura de D1, incluido el caso de Almacenamiento sin período;
  - D3 a D8, con la recomendación del análisis;
  - D14: el plazo precargado es de solo lectura, y en el paso 2 de la consolidación no sale «Conductor del vehículo».

## 10. Cierres de las fases

Cada fase registra aquí, al cerrar, lo que fijó y sus desvíos.
