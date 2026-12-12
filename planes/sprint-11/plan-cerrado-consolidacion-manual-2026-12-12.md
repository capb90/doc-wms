# Plan cerrado — «Consolidar facturas» con unión manual y destinatario al final

> **Fecha:** 12 de diciembre de 2026.
>
> **Estado:** **aprobado por el usuario el 2026-12-12, con P10 = A** («Sí, con P10 = A»), **y ajustado el mismo día con D19:** en Almacenamiento, una factura es de un solo cliente. El usuario pausó la ejecución para revisar Almacenamiento, decidió D19 («Sí, déjala así») y con eso se reanudó. **Ejecutado completo el 2026-12-12** (BE `ee4dcf42`, FE `17bf848`, docs `d0b91ed`, `DEC-115`): las cuatro fases están cerradas (§5 y §10). **QA del usuario aprobada y rama fusionada en `develop` el 2026-12-12** (BE `76e8b9fd`, FE `693e82b`; §12). **Desplegado en staging el 2026-12-12 como `v1.0.0-rc.1`** (§13).
>
> **Origen:** el análisis `analisis/analisis-consolidacion-manual-2026-12-11.md` (opción B: la propuesta del usuario, con guardas) y las respuestas del usuario del 2026-12-12:
> - P6: «Si se unen depositos de clientes distintos, la factura solo carga la linea, retenciones y plazos el operario las pone manualmente.»
> - «Para servicios: Si todas las selecciones el destinatario es el mismo, se precarga en el paso 2 toda la información que corresponda, sino en el paso 2 se muestra la advertencia y el operario debe llenar los campos que faltan».
> - «Para almacenamiento: Si las selecciones coinciden el cliente y/o destinatario, en el paso 2 de facturar se precargar la información correspondiente, sino coincide no se precarga lo que corresponda, se muestra la advertencia y el operario arma la factura (agrega retenciones y la información que falte).»
> - P1, P3, P4, P5, P7 y P9 no tuvieron objeción: van con la recomendación del análisis (D3 a D8). El usuario aprobó el plan con ellas.
> - Después de aprobar, sobre Almacenamiento: «Que solo se pueda unir facturas del mismo cliente y destinatario; asi si el destinatario pide unir facturas solo se puede del mismo cliente, creo que es lo mejor para el flujo, asi el bloqueo no se toca». Quedó en «un solo cliente», con el destinatario elegido en el paso 2 y la guía compartida con cualquiera de sus clientes (D19).
>
> **Base:** BE `ac/ajustes-demo-facturacion` `86df79ec`; FE `ac/ajustes-demo-facturacion` `201e14b`; docs `main` `e4bc02c`.
>
> **Rama:** la misma, `ac/ajustes-demo-facturacion`. La fusión de toda la rama en `develop` sigue esperando la aprobación del usuario.
>
> **Backend:**
> - cambia la regla de qué se une (D9, D10 y D19);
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
| Con algún período (solo pasa en Almacenamiento) | Si todos los cobros tienen el mismo | **Siempre:** los del cliente del período, como hoy. Con D19 es un solo cliente |
| A crédito, sin período | Si todos tienen el mismo | Si todos tienen el **mismo destinatario:** los de ese destinatario, como hoy |
| De contado | Si todos tienen el mismo | No aplica: de contado no lleva plazo ni retenciones |

- **«Cliente» de un cobro** son sus `customers[]` de C-CF-01. Una guía de depósitos de dos clientes tiene dos. La regla de un solo cliente está en D19.
- **«Mismo destinatario»** es la misma clave `billToKey` (D1 de `DEC-114`). Un cobro sin destinatario nunca coincide.
- **Lo que no se precarga sale vacío:**
  - el destinatario, obligatorio;
  - el plazo de pago, obligatorio;
  - las retenciones, que son opcionales: «Sin retenciones» hasta que la operaria las agregue.
- **Lo que salió vacío no se llena solo** al elegir el destinatario. La operaria lo pone.
- **Lo precargado se comporta como hoy:** el destinatario y las retenciones se pueden cambiar, y el plazo es de solo lectura.
- **Lectura de un caso que el usuario no nombró:** en Almacenamiento, si se marcan solo servicios de depósitos, sin ningún período, rige la fila «A crédito, sin período». Hoy el plazo y las retenciones de un servicio son los de su destinatario, no los del cliente del depósito (§1).

**D2 — Avisa y no bloquea (P2, confirmada por las precisiones).** Mezclar destinatarios no impide seguir. Mezclar clientes tampoco, salvo en Almacenamiento (D19). El aviso sale en el paso 1 (D12) y en el paso 2 (D16).

**D19 — En Almacenamiento, una factura es de un solo cliente.** La decidió el usuario el 2026-12-12, después de aprobar el plan, para que el bloqueo por mora no se toque.
- **La regla:** todos los cobros marcados tienen un cliente en común. Un cobro sin cliente no cuenta.
- **La guía compartida** entra en la factura de cualquiera de sus clientes. Es la guía de una salida con depósitos de clientes distintos: un solo cobro, que no se puede partir.
- **Dos períodos de clientes distintos no se unen.** Si un importador pide una factura para depósitos de clientes distintos, sale una factura por cliente.
- **El destinatario no se restringe:** se elige en el paso 2 (D1). El usuario propuso «mismo cliente y destinatario». Quedó solo el cliente, porque el período y los servicios de un depósito con «Facturar a» nacen con destinatarios distintos (casos 1 y 4 del análisis).
- **Dónde se exige:**
  - la pantalla, en toda la entrada Almacenamiento, con período o sin él (D12);
  - el backend, cuando la unión lleva un período (D9).
- **Lo que trae:** con un período, el plazo, las retenciones y la deuda son siempre de ese cliente. El caso de P10 deja de presentarse.
- **Otros servicios no cambia:** sigue libre, con avisos. Ahí la deuda cuenta para el destinatario, no para el cliente.

### Sin objeción: van con la recomendación del análisis

**D3 — El filtro solo filtra (P1).** Nada sale marcado al abrir. La casilla del encabezado marca o desmarca lo visible. Lo marcado se conserva aunque un filtro lo oculte, y entra en la factura. Vuelve a regir la regla general de `DEC-111` (D5 a D7).

**D4 — Se quedan las dos entradas (P3),** con otro alcance:
- **Almacenamiento:** a crédito; los períodos y los servicios de uno o varios depósitos de un mismo cliente (D19).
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
- **Con un período, un solo cliente (D19).** Si la base o un incluido es un período, todos los cobros que tienen cliente deben tener uno en común. 400: «Los cobros no son de un mismo cliente: una factura con un período de almacenamiento es de un solo cliente.».
- **Con un período, la base es un período.** Así la factura unida conserva el cliente del depósito, del que salen el plazo, las retenciones y la mora. La pantalla ya lo hace (`consolidationBase`). 400: «La factura base debe ser el período de almacenamiento.».
- **Las candidatas de C-ADF-01** siguen estas mismas reglas.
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
- **Es obligatorio cuando el plazo no tiene un solo dueño** (D1): la unión no lleva período y sus cobros tienen destinatarios distintos. La regla va en una clase pura. 400: «Los cobros tienen destinatarios distintos: indique el plazo de pago.».
- **Las retenciones no cambian:** ya van en el request.
- **La mora no cambia:** la deuda de la factura unida sigue contando para el cliente del depósito de la base o, sin él, para el destinatario. Con D19, una factura con período es de un solo cliente.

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

  Un cobro sin destinatario cuenta como un destinatario más.
- **El bloqueo de Almacenamiento (D19):** si los cobros marcados no tienen un cliente en común, sale una línea igual a los avisos, antes de ellos: «Los cobros marcados no son de un mismo cliente: en Almacenamiento la factura es de un solo cliente.». «Siguiente: facturar» queda deshabilitado hasta que la operaria desmarque los que sobran. Marcar sigue libre: la casilla del encabezado no cambia.
- **Los textos:**
  - el título de Almacenamiento: «Borradores a crédito de depósitos»; los otros dos no cambian;
  - sin filas: «No hay cobros para consolidar.»; con filtros: «Ningún cobro con estos filtros.»; con «Solo marcados»: «Ningún cobro marcado.»;
  - la nota bajo la tabla: «El filtro no marca: la casilla del encabezado marca lo que se ve. Lo marcado se conserva aunque el filtro lo oculte.». En Almacenamiento sigue: «Una factura de Almacenamiento es de un solo cliente. Para juntar servicios de clientes distintos o sin depósito, use «Otros servicios».». En Otros servicios a crédito sigue: «Sin períodos de almacenamiento: esos van en «Almacenamiento».».
- **«Siguiente: facturar»** sigue pidiendo 2 o más cobros y, en Almacenamiento, un cliente en común (D19).

**D13 — El menú y el encabezado.**
- **El menú «Consolidar facturas»:** las mismas dos opciones y los mismos atajos. Las descripciones:
  - Almacenamiento: «Períodos y servicios de los depósitos de un cliente, a crédito»;
  - Otros servicios: «Báscula, guía y montacargas, de contado o a crédito».
- **La línea de contexto del paso 1:**
  - Almacenamiento: «A crédito | Períodos y servicios de los depósitos de un cliente»;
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
| A crédito, sin período y con destinatarios distintos | «El plazo de pago y las retenciones se ponen a mano.» |

Con D19 no hay aviso de varios clientes: con un período, la factura es de un solo cliente.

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
| C-ADF-02 (`PATCH billing/invoices/{id}/issue`) | **Aditivo:** `paymentTermDays` (entero de 0 a 365, opcional). Cambia la regla de unir (D9 y D19). Sale un 400 y entran seis (D9, D10 y D11) |
| C-ADF-01 (`GET billing/invoices/{id}/merge-candidates`) | Sin cambio de forma. Las candidatas ya no se filtran por destinatario y siguen las reglas de D9. Queda sin uso en la pantalla |
| C-CF-01, C-ACF-06 y C-F08-07 | Sin cambio |

Sin migración.

## 4. Archivos

| Fase | Archivos (principales) |
| --- | --- |
| BE-1 | **Cambian:**<br>• `BA/Billing/Common/Services/InvoiceMerge.cs`: `RejectReason`, las candidatas y `LoadValidatedAsync` (D9)<br>• `BA/Billing/Commands/IssueInvoice/IssueInvoiceCommand.cs`, `IssueInvoiceValidator.cs` e `IssueInvoiceHandler.cs` (D10 y D11)<br>• `BA/Billing/Common/Services/InvoiceRecipientAssigner.cs` (D10)<br>• `B/Wms.Api/Controllers/v1/BillingController.cs`: el request de «Facturar» (`:341`, `:1022`)<br>**Nuevo:** la regla pura de D1, D11 y D19, en `BA/Billing/Common/Services/`<br>**Pruebas:** `B/Wms.Tests/Billing/InvoiceMergeRulesTests.cs` y las de la regla nueva; `B/Wms.IntegrationTests/Billing/InvoiceMergeTests.cs`; regresión de `ConsolidationChargesTests.cs` e `InvoiceGroupTests.cs` |
| FE-1 | **Cambian:**<br>• `FB/contracts/invoice-issue.ts` (D11)<br>• `FB/components/InvoiceIssueForm.vue` (D14 y D16)<br>• `FB/components/InvoiceGroupIssueForm.vue` (D15 y D16)<br>• `FB/components/InvoiceConsolidationDialog.vue` y `FB/composables/useConsolidationState.ts`: pasan la precarga al paso 2<br>**Nuevo:** `FB/utils/consolidation-preload.ts`, la regla pura de D1 y D19, con su spec<br>**Sale:** `FB/components/InvoiceIssueFixedRecipient.vue`<br>**Specs:** `test/components/billing/invoice-consolidation.spec.ts`, `invoice-issue-merge.spec.ts`, `invoice-issue-dialog.spec.ts` e `invoice-group.spec.ts`; la fuente simulada `test/fixtures/billing/consolidation.mock.ts` |
| FE-2 | **Cambian:**<br>• `FB/utils/consolidation.ts` y `FB/composables/useConsolidationState.ts` (D3, D6, D12 y D19)<br>• `FB/components/ConsolidationChargesStep.vue` (D12)<br>• `FB/components/InvoiceConsolidateMenu.vue` (`:30-31`) e `InvoiceConsolidationDialog.vue` (`:133-149`) (D13)<br>• `FB/utils/consolidation-notice.ts` y `FB/composables/useConsolidationNotice.ts` (D17)<br>• `FB/components/InvoiceGroupBlock.vue` (`:164-172`) (D18)<br>**Specs:** `test/unit/billing/consolidation.spec.ts` y `consolidation-notice.spec.ts`; `test/components/billing/invoice-consolidation.spec.ts` e `invoice-issue-consolidate-notice.spec.ts` |
| I | **Documentos:**<br>• `D/contexto/decisiones.md`: `DEC-115`, con sus marcas en `DEC-109`, `DEC-111`, `DEC-112`, `DEC-113` y `DEC-114` (§7.6 del análisis)<br>• `D/contexto/patrones-de-interfaz.md` (PI-32, «Modal de consolidación»)<br>• `D/contexto/estado.md` y `D/planes/README.md`<br>• el informe `D/planes/sprint-11/informe-qa-consolidacion-manual-2026-12-12.md`, con sus evidencias en `D/planes/sprint-11/evidencias-consolidacion-manual/` |

## 5. Fases

| Fase | Qué | Depende de | Cierre |
| --- | --- | --- | --- |
| BE-1 | D5, D6, D9 a D11 y D19 | — | **Cerrada el 2026-12-12** (BE `ee4dcf42`) |
| FE-1 | El paso 2: D1 y D14 a D16, con el campo nuevo de D11, la regla pura de D19 y la línea de contexto del paso 2 (D13) | — (en paralelo con BE-1) | **Cerrada el 2026-12-12** (FE `0ca773c`) |
| FE-2 | El paso 1 y lo demás: D3, D4, D8, D12, D13, D17, D18 y el bloqueo de D19 | FE-1 | **Cerrada el 2026-12-12** (FE `fbc54bc`) |
| I | • Compuertas completas del BE y del FE<br>• reiniciar el API (5281) con BE-1<br>• QA-CM-01 a 14 en el navegador<br>• documentos<br>• deja corriendo el API (5281) y el frontend (3000) | BE-1, FE-1 y FE-2 | **Cerrada el 2026-12-12** (FE `17bf848`, docs `d0b91ed`) |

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
| QA-CM-05 | **Un solo cliente (D19):** al marcar períodos de depósitos de dos clientes sale el bloqueo y «Siguiente: facturar» queda deshabilitado; al desmarcar uno, se habilita. Una guía compartida entra con el período de cualquiera de sus clientes. Por el API, un período con un cobro de otro cliente da 400 |
| QA-CM-06 | **Un período por depósito (D6):** al marcar un segundo período del mismo depósito se desmarca el primero, con «Un período por depósito». Por el API, dos períodos del mismo depósito entre los incluidos dan 400 |
| QA-CM-07 | **Otros servicios a crédito, mismo destinatario:** el destinatario, el plazo y las retenciones salen precargados |
| QA-CM-08 | **Otros servicios a crédito, destinatarios distintos:** el aviso; el destinatario vacío; «Plazo de pago (días)» vacío y obligatorio; «Sin retenciones». Se factura a una persona no registrada. Con el plazo digitado, el vencimiento de la factura es la fecha más esos días |
| QA-CM-09 | **Caso 3:** de contado, las básculas de un día con destinatarios distintos, a «Consumidor final». Sale un grupo, y cada cobro queda a nombre de «Consumidor Final» |
| QA-CM-10 | **De contado, mismo destinatario:** sale precargado y se puede cambiar |
| QA-CM-11 | **El backend (D9 a D11),** por el API: sin `recipient` con destinatarios distintos, 400; sin `paymentTermDays` a crédito sin período con destinatarios distintos, 400; un período incluido con una base que no es un período, 400; un período a una persona no registrada, 400; `paymentTermDays` sin `includeInvoiceIds`, 400; un cobro de otro destinatario ya se une |
| QA-CM-12 | **El aviso de «Facturar» (D17):** un período con cobros del depósito a nombre de otro destinatario los cuenta, y su enlace abre Almacenamiento con el filtro «Depósito» y los cobros marcados |
| QA-CM-13 | **«Deshacer grupo» (D18):** el diálogo dice a nombre de quién vuelven los cobros, y vuelven así a Pendientes |
| QA-CM-14 | **Regresión:** «Facturar» de una sola factura no cambia (destinatario, plazo y retenciones); la tasa pendiente bloquea la fila; contado y crédito no se mezclan; lo de `DEC-113` sigue igual (los avisos al pie, la «X», el popover y el resumen) |

## 7. Riesgos

- **Una unión a crédito equivocada no se separa.** Anular y refacturar devuelve un solo borrador con todas las líneas (§3.4 del análisis). Lo bajan: nada marcado al abrir, las columnas de cliente y destinatario, los avisos y el paso 2 como revisión.
- **El plazo a mano puede quedar mal digitado.** Queda en el vencimiento de la factura, y de él dependen el estado «Vencida» y la mora. El campo muestra «Vence el …» antes de facturar.
- **Un importador con depósitos de clientes distintos recibe una factura por cliente** (D19). Es el costo de no tocar el bloqueo.
- **La guía compartida va en la factura de uno de sus clientes,** y su deuda cuenta para ese cliente.
- **Se pierde «mismo destinatario» como red de seguridad del backend.** La reemplazan las reglas de D9 a D11.
- **Muchos cobros en la tabla.** C-CF-01 no pagina y la tabla no tiene desplazamiento virtual (D8). El volumen real de staging no se conoce.
- **El destinatario original de cada cobro se reemplaza** al unir o agrupar. De contado, deshacer no lo devuelve (D7).

## 8. Fuera de este plan

- Separar una unión a crédito ya facturada.
- Filtros de C-CF-01 en el servidor, y el conteo de cobros pendientes en staging.
- Unir en una factura con período depósitos de clientes distintos (D19), y que una deuda cuente para varios clientes (P10, opciones B y C).
- Editar el plazo cuando sale precargado, y digitarlo en «Facturar» de una sola factura.
- Unir contado con crédito, y dos períodos de un mismo depósito.
- Devolver a cada cobro su destinatario anterior al deshacer un grupo: pide una migración.

## 9. Preguntas para el usuario

Todas respondidas el 2026-12-12: el usuario aprobó el plan con «Sí, con P10 = A» y después decidió D19 con «Sí, déjala así».

- **P10 — ¿A qué cliente se le cuenta la deuda de una factura que une depósitos de clientes distintos?** Hoy la deuda de una factura con período cuenta para el cliente del depósito de la base, y de ella depende el bloqueo de salidas por mora.
  - **A (elegida): al cliente del período más antiguo, como hoy.** Sin cambio de código. **Con D19 el caso ya no se presenta:** una factura con período es de un solo cliente.
  - B: al destinatario de la factura. Pide que la factura de varios clientes quede sin cliente del depósito. Toca las listas de Facturas, la búsqueda por cliente y la refacturación: necesita su propio análisis.
  - C: a todos los clientes de sus depósitos. Es lo más justo y lo más caro: cambia cómo se calcula la mora en cuatro lugares.
- **P11 — ¿Se restringe Almacenamiento a un solo cliente?** Sí (D19). La pidió el usuario después de aprobar. Se revisaron tres variantes:
  - «mismo cliente y destinatario», la que propuso: descartada, porque vuelve a impedir los casos 1 y 4;
  - **«un solo cliente», con el destinatario en el paso 2: la elegida;**
  - la guía compartida: entra con cualquiera de sus clientes («Sí, déjala así»).
- **Aprobado con el plan, sin objeción:**
  - la lectura de D1, incluido el caso de Almacenamiento sin período;
  - D3 a D8, con la recomendación del análisis;
  - D14: el plazo precargado es de solo lectura, y en el paso 2 de la consolidación no sale «Conductor del vehículo».

## 10. Cierres de las fases

Cada fase registra aquí, al cerrar, lo que fijó y sus desvíos. Las notas completas están en `code_workspace/.orquestacion/consolidacion-manual/`.

### BE-1 — cerrada el 2026-12-12 (BE `ee4dcf42`)

- **Lo que hizo:** D5, D6, D9 a D11 y D19, sin migración. El API de 5281 no se reinició: lo hace la fase I.
- **La regla pura:** `InvoiceConsolidationRule.Evaluate`, en `BA/Billing/Common/Services/InvoiceConsolidationRule.cs`. Dice si hay un cliente en común y si `recipient` y `paymentTermDays` son obligatorios.
- **Los 400 nuevos de C-ADF-02:**

  | Texto | Cuándo |
  | --- | --- |
  | «El plazo de pago debe ser un número de días entre 0 y 365.» | Fuera del rango. Sale en `errors[]`, porque lo da el validador |
  | «El plazo de pago solo se indica al consolidar.» | Viene `paymentTermDays` sin `includeInvoiceIds` |
  | «La factura base debe ser el período de almacenamiento.» | Un incluido es un período y la base no |
  | «Los cobros no son de un mismo cliente: una factura con un período de almacenamiento es de un solo cliente.» | Con un período, los cobros con cliente no tienen uno en común |
  | «Los cobros tienen destinatarios distintos: indique a nombre de quién sale la factura.» | Destinatarios distintos y sin `recipient` |
  | «Los cobros tienen destinatarios distintos: indique el plazo de pago.» | Sin período, destinatarios distintos y sin `paymentTermDays` |
  | «Una factura con un período de almacenamiento sale a nombre de un tercero registrado.» | Con un período, el destinatario final no es un tercero registrado. Vale también sin unir |

- **Desvíos:**
  - el texto del 400 del rango no estaba en el plan;
  - `LoadValidatedAsync` devuelve las facturas con el resultado de la regla, y `RejectReason` ya no recibe el destinatario;
  - el período repetido se mira por los depósitos de las líneas con período: una base que ya trae la guía de otro depósito no bloquea el período de ese depósito;
  - C-ADF-01, con una base que es un período, lista también los cobros sin cliente, porque C-ADF-02 los acepta.
- **Queda igual, fuera del plan:** «Cambiar destinatario» (C-F07-06) no exige un tercero registrado en un período. Ninguna pantalla lo usa.
- **Pruebas:** `Wms.Tests` 3878/3878; `InvoiceMergeTests`, `ConsolidationChargesTests` e `InvoiceGroupTests` 42/42; regresión de `Billing.*` y de las demás clases que facturan, 428/428. Ninguna prueba existente facturaba un período a una persona no registrada.

### FE-1 — cerrada el 2026-12-12 (FE `0ca773c`)

- **Lo que hizo:** D1, D11, D14 a D16, la regla pura de D19 y la línea de contexto del paso 2 (D13). `InvoiceIssueFixedRecipient.vue` salió.
- **La regla pura:** `consolidationPreload(charges, payment)` y `consolidationPreloadNotices`, en `FB/utils/consolidation-preload.ts`. Da los mismos resultados que la del backend con `billToKey`, `customers[].id` e `isStoragePeriod`.
- **El paso 2 recibe los cobros marcados,** no el destinatario del paso 1. El modal ya no lee `state.recipient` ni `state.deposit`.
- **Precisiones:**
  - un tercero registrado precargado y sin tocar se envía como `{ customerId }`; solo la persona no registrada sin tocar va como `recipient: null`;
  - el consumidor final común abre en su tarjeta;
  - «(de {cliente})» sale también con un período y sin destinatario elegido, porque el plazo es del cliente del período;
  - la línea de contexto cuenta los depósitos distintos de todas las filas marcadas.
- **Desvíos:**
  - la simulación de C-ADF-02 de las pruebas ahora sigue D6, D9 a D11 y D19. La de C-ADF-01 sigue filtrando por destinatario: le toca a FE-2;
  - `invoice-issue-dialog.spec.ts` (26 de 29) e `invoice-issue-merge.spec.ts` (2 de 12) ya fallaban en `201e14b`, porque llamaban a la fuente real de consolidación. Quedaron arregladas con la fuente simulada, sin tocar código de la app.
- **Pruebas:** specs de facturación 567/567; `yarn typecheck` sin errores; lint de los archivos tocados sin problemas.

### FE-2 — cerrada el 2026-12-12 (FE `fbc54bc`)

- **Lo que hizo:** D3, D4, D8, D12, D13, D17, D18 y el bloqueo de D19. No tocó el paso 2.
- **El marcado:**
  - nada marcado al abrir, salvo lo que trae la precarga del aviso de «Facturar»;
  - los filtros, «Limpiar filtros» y «Solo marcados» no marcan ni desmarcan;
  - la casilla del encabezado marca lo visible y deja lo oculto como estaba. De cada depósito conserva un solo período: el ya marcado o, si no hay, el más antiguo;
  - todo lo marcado entra en la factura, visible u oculto.
- **El bloqueo de D19:** `canAdvanceConsolidation`, sobre `consolidationPreload` de todo lo marcado. Lo usan el pie del paso 1 y el modal.
- **C-ADF-01 salió del frontend:** la consulta, el contrato, el servicio y la simulación. El aviso de «Facturar» lee solo C-CF-01.
- **Precisiones:**
  - «Solo marcados» muestra todo lo marcado e ignora los filtros, como en `BulkTariffCustomerPicker`. No cuenta como filtro para «Limpiar filtros»;
  - el filtro «Destinatario» tiene la opción «Sin destinatario»;
  - el aviso de «Facturar» de un período usa el primer depósito de la fila;
  - `ReasonDialog.vue`, que es compartido, ganó un `slot` bajo el mensaje para la línea de D18. Sus demás usos no cambian.
- **Pendiente para la fase I:**
  - comprobar en el navegador que las ocho columnas caben a 1440 px sin desplazamiento horizontal. La fase lo calculó (unos 990 px de mínimos en un modal de 1312 px) pero no lo vio;
  - el mensaje de «Deshacer grupo» conserva «con su destinatario», que choca con la línea nueva de D18. La fase I lo quita.
- **Pruebas:** specs de facturación 452/452; `yarn typecheck` sin errores; lint de los 22 archivos tocados sin problemas.

### I — cerrada el 2026-12-12 (FE `17bf848`, docs `d0b91ed`)

- **El ajuste previo:** el mensaje de «Deshacer grupo» ya no dice «con su destinatario» (FE `17bf848`). El backend no cambió: sigue en `ee4dcf42`.
- **Compuertas:**

  | Compuerta | Antes | Después |
  | --- | --- | --- |
  | `dotnet build Wms.sln` | 0 errores | 0 errores |
  | `Wms.Tests` | 3868 | 3878 de 3878 |
  | `Wms.IntegrationTests` | 1299 | 1303 de 1305 |
  | `yarn test` | 1848 en 268 archivos | 1879 de 1879, en 269 |
  | `yarn typecheck` | 0 errores | 0 errores |
  | `yarn eslint` | 44 errores, 144 avisos | Sin cambio |
  | `yarn build` | Exit 0 | Exit 0 |

  - Las 2 pruebas de integración que fallaron no son de este plan: `VehicleLabelTests` y `NationalizedInventoryReportTests` siembran la misma placa y chocan a veces en `idx_vehicle_plate`. Repetidas sus dos clases, pasan 14 de 14. No se abrió ficha.
- **QA:** QA-CM-01 a QA-CM-14 pasan, a 1440×900. Sin defectos: la última ficha sigue siendo `DEF-F11-042`.
  - Las ocho columnas caben a 1440 px sin desplazamiento horizontal, en Almacenamiento, de contado y a crédito.
  - Se facturaron `QA-CM-03`, `QA-CM-04` y `QA-CM-08`. `QA-CM-08` vence el 29/12/2026, con el plazo digitado de 17 días.
  - El grupo de QA-CM-09 se armó y se deshizo en QA-CM-13.
  - **No verificable en local:** la guía compartida de dos clientes (QA-CM-05) y la tasa pendiente (QA-CM-14), porque `wmsdb` no tiene ninguna. Las cubren las pruebas automáticas.
- **Documentos (docs `d0b91ed`):** `DEC-115`, con sus marcas de enmienda en `DEC-109`, `DEC-111`, `DEC-112`, `DEC-113` y `DEC-114`; PI-32; `estado.md`; el informe `informe-qa-consolidacion-manual-2026-12-12.md` y 27 evidencias.
- **Revisión de la sesión orquestadora, en la app local:** el paso 1 de Otros servicios abre sin nada marcado y sin los `Select`, con las ocho columnas sin desplazamiento horizontal a 1440 px, de contado y a crédito. QRI120 y QRI223 siguen sin facturar.
- **Observaciones para el usuario** (informe §4). No son defectos:
  - el «Tipo» del documento de una persona precargada sale vacío en el paso 2. «Facturar» de una sola factura hace lo mismo;
  - el período de $ 0 de 2026BA00013 se puede marcar en Almacenamiento. Así era antes de este plan;
  - mientras se factura, la línea de contexto del paso 2 parpadea «A crédito · 0 cobros». Ya pasaba antes de este plan;
  - las decisiones de BE-1, FE-1 y FE-2 de este apartado, sin cambio.
- **Lo que quedó corriendo:** el API en 5281 (BE `ee4dcf42`) y el frontend en 3000 (FE `17bf848`).
- **Lo que falta:** la QA del usuario y su aprobación para fusionar `ac/ajustes-demo-facturacion` en `develop`.

## 11. Ajustes de la QA del usuario

### 2026-12-12 — «Fecha de la factura» en el paso 2 de contado (FE `b5473c0`)

- **Lo que dijo el usuario,** sobre «Fecha · La del cobro más antiguo, 12/12/2026»: «Esa fecha que sale ahi no se sabe cual es, ser mas especifico».
- **Lo que cambió:**
  - el rótulo pasa de «Fecha» a «Fecha de la factura», como en el paso 2 a crédito;
  - la fecha va sola, y debajo una ayuda dice de dónde sale:
    - con todos los cobros del mismo día: «Los 2 cobros son de ese día.»;
    - con días distintos: «Es la del cobro más antiguo. Los cobros van del 10/12/2026 al 12/12/2026.».
- **La regla no cambia:** el grupo sigue tomando la fecha del cobro más antiguo (`DEC-109` D10) y no se edita.
- **Pruebas:** specs de facturación y guardias, 502 de 502; `yarn typecheck` sin errores; lint de los 4 archivos tocados sin problemas. Visto en la app local con los dos casos, sin facturar.

## 12. Fusión en `develop`

- **Aprobación:** el usuario, el 2026-12-12, al terminar su QA en local: «Listo apaga los servidores y fusiona a develop, apruebo».
- **Lo que se fusionó:** la rama `ac/ajustes-demo-facturacion` en `develop` de los dos repos, con `--no-ff` y push. Trae `DEC-109` a `DEC-115`.

  | Repo | Rama | `develop` |
  | --- | --- | --- |
  | `Backend/wms-api` | `ee4dcf42` | `76e8b9fd` |
  | `Frontend/wms` | `b5473c0` | `693e82b` |

- **Sin conflictos:** `develop` no tenía commits propios desde que salió la rama. El resultado es idéntico a la rama probada.
- **Compuertas:**
  - **Frontend, sobre `b5473c0`:** `yarn test` 1880 de 1880, `yarn typecheck` sin errores, `yarn build` correcto y lint en 44 errores y 144 avisos, sin cambio.
  - **Backend:** las de la fase I sobre `ee4dcf42` (§10). Ya en `develop`, `dotnet build` sin errores y `Wms.Tests` 3878 de 3878. La suite de integración no se repitió: el código es el mismo.
- **Los servidores locales** (5281 y 3000) quedaron apagados. Los dos repos quedan en `develop`.
- **Lo que falta:** el despliegue a staging, con la aprobación del usuario. Lleva la migración `FlexibleGroupsAndExitBlock` y la etiqueta `v1.0.0-rc.1` (`contexto/estado.md`, pendiente 16).

## 13. Despliegue a staging

- **Aprobación:** el usuario, el 2026-12-12: «Sí, despliega».
- **Versión:** `v1.0.0-rc.1`, la primera con etiqueta. Trae toda la rama: `DEC-109` a `DEC-115`.
- **Preparación, sin tocar el servidor:**
  - el `CHANGELOG.md` de cada repo pasó `[Unreleased]` a `1.0.0-rc.1`. Solo describía el primer plan de la rama y se puso al día con el resultado de las siete decisiones (BE `4ada5d52`, FE `4ff5fcc`);
  - etiqueta anotada `v1.0.0-rc.1` en esos dos commits de `develop`, con push;
  - `staging.sql` regenerado, con 48 migraciones.
- **Despliegue, de 14:01 a 14:04 (hora de Colombia):**
  1. respaldo manual: corrida `61a9e0ee`, `Succeeded`, `wms_20261212_140102_61a9e0ee.dump` en `local-staging`. Lo lanzó la sesión del Admin, que abrió el usuario;
  2. `backend`: imagen cargada en el servidor;
  3. `migrate`: 48 de 48 y 6 roles;
  4. `up`: solo se recreó `wms-api`;
  5. `frontend`.
- **Verificación:** `smoke` OK; `GET /api/v1/version` responde `1.0.0-rc.1`; el pie dice «v1.0.0-rc.1»; los conteos de Pendientes, Facturas y depósitos no cambiaron; «Consolidar facturas» › Almacenamiento abre con 129 borradores y nada marcado. No se guardó nada.
- **Lo que no se probó en staging:** unir y facturar. Staging no tiene borradores de otros servicios a crédito y tiene un solo cobro de contado pagado sin N.º. Queda para la prueba de Facturación.
- **Registro completo:** `contexto/estado.md` §3.
