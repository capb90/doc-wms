# Análisis — «Consolidar facturas» con unión manual y destinatario al final

> **Fecha:** 11 de diciembre de 2026. **Estado:** análisis terminado. **El usuario respondió P6 y precisó la precarga del paso 2 el 2026-12-12 (§13).** El plan cerrado `planes/sprint-11/plan-cerrado-consolidacion-manual-2026-12-12.md` quedó aprobado el 2026-12-12, con P10 = A, y ajustado el mismo día: en Almacenamiento, una factura es de un solo cliente (§13).
>
> **Origen:** el usuario, 2026-12-11. Agrupar por destinatario (`DEC-114`) impide uniones que la operaria de Facturación hace a diario, por ejemplo el período y el montacargas de un mismo depósito. El usuario propone que la unión sea manual y que el destinatario se elija al final, en «Facturar».
>
> **Base:** BE `ac/ajustes-demo-facturacion` `86df79ec`; FE `ac/ajustes-demo-facturacion` `201e14b`; docs `main` `7dc5231`.
>
> **Rutas:** `B/` = `Backend/wms-api/`, `BA/` = `B/Wms.Application/`, `F/` = `Frontend/wms/`, `FB/` = `F/app/features/billing/`, `D/` = `docs/`, `L/` = `bodegas-legacy/`.
>
> **Sin datos reales:** los ejemplos son datos de QA de la base local, leídos por el API, o conteos. No se consultó `db_legacy/`.

## 1. Resumen

- **El problema es real y tiene dos causas distintas.**
  - **El destinatario no lo pone Facturación.** El del período lo calcula el sistema con el «Facturar a» del cliente. El de la báscula, la guía y el montacargas lo elige quien registra el cobro (Báscula, Comercio Exterior o Bodega), con el cliente por defecto. Como `DEC-114` une solo cobros del mismo destinatario, basta que el cliente tenga un «Facturar a» para que el período y sus servicios no se junten.
  - **La pantalla perdió una unión que el backend sí permite.** Desde `DEC-112`, Almacenamiento admite un solo depósito y Otros servicios no trae períodos. Unir períodos de varios depósitos (caso 5) no tiene dónde hacerse, aunque `DEC-109` lo dejó previsto «al facturar».
- **De los cinco casos de la operaria, hoy ninguno se cubre completo.** Los casos 1 a 4 funcionan solo cuando todos los cobros ya tienen el mismo destinatario. El caso 5 no se puede hacer.
- **De contado, el backend ya trabaja como propone el usuario.** `POST billing/invoice-groups` recibe el destinatario y lo pone en cada cobro del grupo; no exige que coincidan. La restricción está solo en la pantalla.
- **En el legacy, el destinatario del almacenamiento se escribía al facturar,** con el importador por defecto. No existía ninguna unión de cobros: se hacían en SIIGO y se anotaba el número registro por registro.
- **Recomendación: la propuesta del usuario, con guardas (opción B, §8).** Selección libre con filtros en la columna, destinatario en el paso 2, nada marcado al abrir, avisos cuando se mezclan clientes o destinatarios, y las reglas duras que no cambian. No pide migración.
- **El riesgo que queda:** a crédito, una unión equivocada no se separa. Anular y refacturar devuelve un solo borrador con todas las líneas (§3.4).

## 2. Método y límites

- **Código:** se leyó el estado de las dos ramas, sin tocarlas. Cada afirmación lleva su archivo y su línea.
- **Legacy:** el código PHP de `L/` y sus análisis. Las citas clave se comprobaron en el archivo.
- **Datos locales:** solo lecturas por el API (`http://localhost:5281`) con el usuario de Facturación, el 2026-12-11: C-CF-01 en sus tres variantes, los conteos de Pendientes, y las listas de facturas de almacenamiento y consolidadas. **No se facturó ni se unió nada;** QRI120 y QRI223 siguen como estaban.
- **Pantalla:** se abrió el paso 1 de «Consolidar facturas» › Otros servicios en `localhost:3000`, a 1440×900, y se cerró sin cambios.
- **Lo que no se hizo:** SQL, migraciones, staging, ni consultas a `db_legacy/`. Por eso no hay volúmenes reales de cobros pendientes (§7.4, «Muchos cobros»).

## 3. Estado actual (con su fuente)

### 3.1 Quién pone el destinatario de cada cobro

| Cobro | Quién lo pone | Valor por defecto | Fuente |
| --- | --- | --- | --- |
| Período de almacenamiento | El sistema, al abrir el período. El recálculo no lo cambia | La excepción del importador o exportador; si no hay, el «Facturar a» general; si no hay, el cliente. Siempre un tercero registrado | `BA/Billing/Common/Services/StorageBillingService.cs:537-553`; `BillToLookup.cs:49-58`; `BillToResolver.cs:13-22`; `B/Wms.Domain/Entities/Billing/Invoice.cs:258-275` |
| Montacargas | Quien termina el uso, en Bodega | El cliente del uso | `BA/Warehouse/Commands/Forklift/EndForkliftUseCommandHandler.cs:112-134` |
| Guía de salida | Quien emite la guía, en Comercio Exterior | El cliente del primer depósito de la guía | `BA/Exits/Common/ExitGuideIssuer.cs:110-116` |
| Báscula | El operario de báscula | El cliente del documento, si lo tiene | `BA/Weighbridge/Commands/Storage/StartPendingBilling/StartStoragePendingBillingHandler.cs:83-95` |

- Los tres cobros de servicio usan `BillingRecipientFactory.CreateInvoice` (`BA/Billing/Common/Services/BillingRecipientFactory.cs:59-97`): tercero registrado, persona no registrada o consumidor final.
- **Facturación solo cambia el destinatario dentro de «Facturar»** de una sola factura (`BA/Billing/Commands/IssueInvoice/IssueInvoiceHandler.cs:75-77`).
- Existe `PATCH billing/invoices/{id}/recipient` (C-F07-06; `B/Wms.Api/Controllers/v1/BillingController.cs:254`), que cambia el destinatario de un borrador sin facturarlo. **Ninguna pantalla lo usa:** `useChangeRecipientMutation` (`FB/composables/invoice.queries.ts:153-154`) no tiene llamadas.

### 3.2 Qué deja unir el backend

**A crédito (C-ADF-02, `PATCH billing/invoices/{id}/issue` con `includeInvoiceIds`).**

- La regla es `InvoiceMergeRules.RejectReason` (`BA/Billing/Common/Services/InvoiceMerge.cs:78-98`). Rechaza, en este orden: el mismo cobro, uno de contado, uno que no es borrador a crédito, una refacturación, **uno de otro destinatario** (`:93-94`) y un período del mismo depósito que la base (`:95-96`).
- Borrador a crédito es: en Borrador, sin N.º SIIGO, que no es «No aplica» ni de $ 0, sin pagos y sin grupo (`InvoiceMerge.cs:65-71` y `:101-108`).
- `InvoiceMerger.LoadValidatedAsync` (`InvoiceMerge.cs:412-474`) compara cada cobro incluido con el destinatario del request, si viene, o con el del borrador base (`:444`, `:462`). Un período con la tasa pendiente también se rechaza (`:468-470`).
- **`IssueInvoiceHandler` valida la unión antes de asignar el destinatario del request** (`IssueInvoiceHandler.cs:62-73` y después `:75-77`). El request puede cambiar el destinatario de la base, pero cada cobro incluido ya debe tener ese mismo destinatario. No sirve para «elegir al final».
- **Un hueco:** la regla del período mira cada incluido contra la base, no los incluidos entre sí (`InvoiceMerge.cs:445`, `:463`). Dos períodos de un mismo depósito, distinto del de la base, pasarían. Hoy lo evita solo la pantalla (`FB/utils/consolidation.ts:313-323`).

**Las candidatas (C-ADF-01, `GET billing/invoices/{id}/merge-candidates`).** Solo las del mismo destinatario que el borrador (`InvoiceMerge.cs:308-312`) y, de almacenamiento, solo los períodos de otros depósitos (`:343`).

**De contado (C-ACF-06, `POST billing/invoice-groups`).**

- `InvoiceGroupRules.Check` (`BA/Billing/Common/Services/InvoiceGroupRules.cs:71-86`) pide: 2 o más cobros, sin repetir, sin grupo, de contado pagados sin N.º SIIGO (`:58-64`) y de Báscula, Guía o Montacargas. **No pide el mismo destinatario.**
- El grupo recibe el destinatario en el request y lo asigna al grupo y a **cada** cobro (`BA/Billing/Commands/InvoiceGroups/CreateInvoiceGroup.cs:99-112`).
- **Deshacer el grupo no devuelve el destinatario anterior.** `Invoice.LeaveGroup` quita el número y el grupo, y conserva el destinatario que puso el grupo (`Invoice.cs:838-846`; `DeleteInvoiceGroup.cs:27-32`). Hoy no se nota, porque el grupo se arma con cobros que ya tienen ese destinatario.

**El destinatario de una factura con período.** El backend no exige que sea un tercero registrado (`IssueInvoiceValidator.cs:26-34`; `InvoiceRecipientAssigner.cs:26-38`; `Invoice.cs:150-161`). Lo exige solo la pantalla (`FB/components/InvoiceIssueForm.vue:193`).

**C-CF-01 (`GET billing/consolidation/charges`).** Sin paginar. A crédito trae los borradores que se pueden unir; de contado, los que caben en un grupo (`BA/Billing/Queries/GetConsolidationCharges/GetConsolidationChargesQuery.cs:140-145`). `scope=Storage` trae los cobros ligados a algún depósito, con sus períodos; `scope=OtherServices` trae todo menos los períodos (`:165`). Cada fila ya trae `deposits[]` con su cliente, `customers[]`, `billTo` y `billToIsDriver`.

### 3.3 Qué deja unir la pantalla

- **El paso 1 obliga a elegir primero el destinatario,** en las tres variantes. Solo salen los destinatarios con 2 o más cobros (`FB/utils/consolidation.ts:124-125`; en Almacenamiento, `:146-178`). La tabla está vacía hasta elegirlo (`FB/composables/useConsolidationState.ts:74-77`; `FB/components/ConsolidationChargesStep.vue:135-143`).
- **Almacenamiento admite un solo depósito:** la tabla trae los borradores de ese depósito y de ese destinatario (`consolidation.ts:188-195`).
- **Al cambiar un filtro se marca todo lo visible,** y lo que no se ve no entra en la factura (`useConsolidationState.ts:91-97`; `consolidation.ts:326-327`, `:353-356`).
- **En el paso 2 el destinatario va fijo.** A crédito se envía `recipient: null` (`InvoiceIssueForm.vue:409`, `:458-467`). De contado se envía el del paso 1 (`FB/components/InvoiceGroupIssueForm.vue:99-106`, `:164-168`).
- **El aviso de D15 de «Facturar»** cuenta por destinatario (`FB/utils/consolidation-notice.ts:77-140`).
- **Lo que se ve hoy** (`localhost:3000`, Otros servicios): el `Tag` de la opción y la línea de contexto bajo el título; los pasos «Cobros» y «Facturar»; «Forma de pago» en dos tarjetas y, a su derecha, el `Select` «Destinatario»; la tabla con las columnas Fecha, Servicio, Referencia, Detalle y «Valor pagado», con su fila de filtros; «0 de 0» y «Marcados $ 0»; y el pie con «n cobros marcados · $ X», «Cancelar» y «Siguiente: facturar».

### 3.4 Qué pasa después de unir

- **A crédito, unir y facturar son una sola transacción.** Las líneas se clonan en la base, sus vínculos se repuntan y los borradores vacíos se eliminan (`InvoiceMerge.cs:480-541`; `IssueInvoiceHandler.cs:96-126`). No existe un estado «unida sin facturar».
- **Una unión equivocada no se separa.** Se corrige anulando y refacturando (`DEC-109`, D1 a D8). La refacturación clona **todas** las líneas (`Invoice.cs:299-340`) y no es candidata a unirse (`InvoiceMerge.cs:91-92`, `:108`). El resultado es otra vez un solo borrador con todo.
- **El plazo, las retenciones y la mora siguen a la base.** Los tres usan el cliente del depósito de la base o, si no tiene, el destinatario (`IssueInvoiceHandler.cs:128-131`; `BA/Billing/Queries/GetInvoiceIssueDraft/GetInvoiceIssueDraftHandler.cs:42-55`, `:104-118`; `BA/Billing/Common/Services/ClientCreditBlockEvaluator.cs:78`). Una factura que une depósitos de dos clientes carga todo el saldo al cliente de la base.
- **Los reportes suman por línea** (`DEC-109`), así que una factura de varios depósitos o servicios no los descuadra.

## 4. Cómo lo hacía el legacy

El legacy tenía dos facturaciones que no se tocaban.

- **Báscula: la factura era el tiquete.**
  - Había una factura por pesaje (tablas `factura` y `detallefactura`).
  - El destinatario se decidía **al registrar el pesaje**, en «Facturar a:». Por defecto era el conductor y se podía cambiar por un cliente (`L/modulos/mod_bascula/registrarentrada.php:534-551`).
  - Al facturar se copiaba del recibo y no se podía cambiar (`L/modulos/mod_bascula/facturar.php:71-72`).
  - La única unión eran los pesajes de un mismo camión con varios documentos: entraban en la misma factura como líneas de $ 0 (`facturar.php:81-90`; RN-057 en `L/legacy-analysis/LEGACY_BUSINESS_RULES.md:568-576`).
- **Almacenamiento: se anotaba una factura hecha en SIIGO.**
  - Había un registro por período y por depósito (tabla `facturaciigo`, `L/bodegas_schema.sql:469-486`), con un botón «Facturar» por período (`L/modulos/mod_facturacion/listardepositosfacturar.php:460`).
  - **El destinatario se escribía al facturar:** un texto libre, con el nombre del importador por defecto (`L/modulos/mod_facturacion/facturarciigo.php:108-113`, `:284`).
  - No había líneas de servicios ni facturas de varios depósitos.
- **Guía, montacargas y descargue:** el código no los factura.
- **El número de SIIGO** se digitaba por tiquete (`L/modulos/mod_bascula/factusiigoticket.php:61-62`) o por período. `nro_facturaciigo` no tiene índice único. **Inferencia, sin verificar con datos:** una misma factura de SIIGO pudo anotarse en varios períodos o tiquetes.
- **No existían** el «consumidor final», la factura diaria de báscula ni una factura consolidada. «Consolidada» y «global» eran tipos de salida de mercancía.

**Lo que deja para este análisis:**

- Los casos 1 a 5 no tienen antecedente en el sistema legacy. Se hacían en SIIGO, y el sistema solo guardaba el número.
- En almacenamiento, la costumbre de la operaria es la que propone el usuario: el destinatario se decide al facturar.
- No aparecieron otros casos de unión, fuera de los pesajes del mismo camión. En la v2 ese caso ya nace resuelto: la entrada duplicada sale en una factura de $ 0, pagada (`StartStoragePendingBillingHandler.cs:78-80`).

## 5. Los datos locales

Lecturas del 2026-12-11 por el API. Los nombres son de QA.

| Qué | Resultado |
| --- | --- |
| Pendientes | 22 cobros de otros servicios (7 de báscula, 6 de guía y 9 de montacargas). **Ningún borrador de almacenamiento** pendiente |
| C-CF-01, de contado | 12 cobros (6 de báscula y 6 de guía), de 4 destinatarios: 8, 2, 1 y 1. Ninguno es «Consumidor Final». Los 2 cobros de los destinatarios con uno solo no se pueden agrupar con nada |
| C-CF-01, Otros servicios a crédito | 10 borradores (1 de báscula y 9 de montacargas), de 5 destinatarios con 2 cada uno: «Consumidor Final» (QRI120 y QRI223), dos terceros, un conductor y una persona no registrada |
| C-CF-01, Almacenamiento | 9 borradores, todos de montacargas, de 5 depósitos. Sin períodos |
| Facturas de almacenamiento, en la lista de Facturas | 10, con 2 anuladas. Los períodos de 2026BA00001, 0002 y 0003 salieron a Importadora Ejemplo 1, y el de 2026BA00015 a Comercial B QA I07. En los cuatro, el cliente del depósito es otro |
| Consolidadas | 10: 8 facturas unidas a crédito y 2 grupos de contado, los dos a «Consumidor Final» |

Lo que muestran:

- **El caso 4 fallará en el próximo período de 2026BA00001.** Su montacargas pendiente (placa ABC122) está a nombre del cliente del depósito, y sus períodos salen al «Facturar a». No se juntarán.
- **El mismo depósito puede tener tres destinatarios.** En 2026BA00002, el período va al «Facturar a», la guía al cliente y el montacargas pendiente a una persona no registrada.
- **Unir por destinatario ya mezcla clientes.** Los dos montacargas de la persona no registrada son de depósitos de clientes distintos (2026BA00002 y 2026BA00013), y hoy se unen.
- **El caso 3 no se puede armar con estos datos.** El 27/11/2026 hay 5 guías de contado, de 2 destinatarios, y ninguna está a «Consumidor Final».
- **El caso 5 ya se hizo antes de `DEC-112`.** La factura QA-ADF-04 tiene los períodos de dos depósitos (2026BA00001 y 2026EXP00001); por su número, es de la QA de `DEC-109`, cuando «Facturar» tenía «Incluir otros cobros del cliente».

## 6. Los casos de la operaria

«Con la propuesta» supone la opción B de §7.

### Caso 1 — Una sola factura con el depósito y todos sus servicios

- **Hoy:** Almacenamiento › «Destinatario» › «Depósito», y la tabla marca el período y los servicios. Sirve solo si los servicios tienen el mismo destinatario que el período.
- **Qué lo impide:**
  - la tabla trae solo los cobros de ese destinatario (`consolidation.ts:188-195`);
  - el backend rechaza al de otro destinatario (`InvoiceMerge.cs:93-94`, `:462`);
  - el destinatario del período es el «Facturar a» y el de los servicios es, por defecto, el cliente (§3.1);
  - no hay pantalla para cambiar antes el destinatario de un servicio (§3.1).
- **Con la propuesta:** Almacenamiento, filtro «Depósito», casilla del encabezado y «Siguiente». En el paso 2 el destinatario sale precargado con el del período y se puede cambiar.
- **Lo que no cambia:** los servicios del depósito que se pagaron de contado no entran, porque contado y crédito no se mezclan.

### Caso 2 — Una sola factura con báscula y guía, u otros servicios

- **Hoy:** Otros servicios, de contado o a crédito, si los cobros tienen el mismo destinatario.
- **Qué lo impide, si los destinatarios son distintos:**
  - a crédito, la pantalla (`consolidation.ts:124-129`) y el backend (`InvoiceMerge.cs:93-94`);
  - de contado, solo la pantalla, porque el backend no lo exige (`InvoiceGroupRules.cs:71-86`);
  - un destinatario con un solo cobro ni siquiera sale en la lista (`consolidation.ts:124-125`).
- **Con la propuesta:** la tabla trae todos los cobros de esa forma de pago. La operaria filtra por fecha, depósito, cliente o placa, marca y elige el destinatario en el paso 2.

### Caso 3 — Todo lo de báscula de un día a consumidor final (y lo mismo con las guías)

- **Hoy:** Otros servicios › «De contado» › «Destinatario» = «Consumidor Final», con los filtros «Servicio» y «Fecha». Entran solo los tiquetes que ya nacieron a nombre de «Consumidor Final». Los del conductor, de una persona o de un cliente quedan fuera.
- **Qué lo impide:** solo la pantalla. El paso 1 agrupa por destinatario y el paso 2 lo deja fijo (`InvoiceGroupIssueForm.vue:99-106`). El backend ya asigna a cada cobro el destinatario que reciba (`CreateInvoiceGroup.cs:99-112`).
- **Con la propuesta:** «De contado», filtro «Servicio» = Báscula, filtro «Fecha» = el día, casilla del encabezado, «Siguiente» y la tarjeta «Consumidor final».
- **Consecuencia que hay que aceptar:** cada tiquete del grupo queda a nombre de «Consumidor Final», también en su PDF, y deshacer el grupo no devuelve el destinatario anterior (§3.2; P7).

### Caso 4 — Almacenamiento con descargue de montacargas

- **Hoy:** como el caso 1. Falla cada vez que el cliente tiene «Facturar a», general o del importador: el montacargas nace a nombre del cliente (`EndForkliftUseCommandHandler.cs:112-134`) y el período a nombre del «Facturar a».
- **Qué lo impide:** lo mismo que en el caso 1. En la base local le pasará a 2026BA00001 (§5).
- **Con la propuesta:** igual que el caso 1.

### Caso 5 — Varios períodos de distintos depósitos en una sola factura

- **Hoy: no se puede.**
- **Qué lo impide:** solo la pantalla.
  - Almacenamiento admite un depósito (`ConsolidationChargesStep.vue:269-309`; `consolidation.ts:188-195`; D5 de `DEC-112` y D3 de `DEC-114`).
  - Otros servicios no trae períodos (`GetConsolidationChargesQuery.cs:165`).
  - «Incluir otros cobros del cliente» salió de «Facturar» con `DEC-112`.
  - El backend sí lo permite, si el destinatario coincide: un período de otro depósito es candidato (`InvoiceMerge.cs:95-96`, `:343`).
- **Es una regresión frente a lo decidido:** D12 de `DEC-109` retiró la preferencia «Consolidada» porque unir períodos de varios depósitos quedaba «al facturar» (`StorageBillingService.cs:541-543`).
- **Con la propuesta:** Almacenamiento, filtro «Servicio» = Almacenamiento (y «Cliente», si ayuda), marcar los períodos y «Siguiente». Sigue un período por depósito (P5).

### Caso 6 — Otros casos que salieron

| Caso | Hoy | Con la propuesta |
| --- | --- | --- |
| **6a.** Un cobro suelto: su destinatario no tiene otro cobro | No sale en ninguna lista | Sale en la tabla y se une con lo que la operaria marque |
| **6b.** Varios depósitos de un cliente, con sus períodos y sus servicios, en una factura | No: un depósito por factura | Sí |
| **6c.** Un mismo pagador para depósitos de clientes distintos (el importador que es «Facturar a» de varios clientes, `DEC-084`) | Solo depósito por depósito | Sí, con el aviso de varios clientes (P2) |
| **6d.** Un cobro sin destinatario (`Pending`) | No sale (D9 de `DEC-114`) | Puede entrar, porque el destinatario se elige al final. En la base local no hay ninguno |
| **6e.** Dos períodos del mismo depósito en una factura | No | No, salvo que el usuario decida otra cosa (P5) |
| **6f.** Un cobro de contado y uno a crédito del mismo camión o depósito | No | No: contado y crédito no se mezclan (D3 de `DEC-109`) |
| **6g.** Una báscula a crédito sin depósito («solo báscula») junto a un período | No | No, si se quedan las dos entradas: Almacenamiento trae solo cobros ligados a un depósito (P3) |
| **6h.** Una guía de varios depósitos | Entra completa, porque es una sola línea | Igual |
| **6i.** Una refacturación, una factura de $ 0 o una «No aplica» | No se unen | Igual |

## 7. Las opciones

### 7.1 Opción U — La propuesta del usuario, tal como está escrita

La operaria escoge libremente qué une, con filtros para buscar, y elige el destinatario en «Facturar».

- **Cubre** los casos 1 a 4. El caso 5 depende de que la tabla de Almacenamiento admita varios depósitos; la propuesta dice «escoge los servicios libremente» y no lo precisa.
- **Lo que deja sin definir:**
  - si el filtro sigue marcando todo lo visible;
  - qué pasa cuando lo marcado mezcla clientes o destinatarios;
  - qué destinatario sale por defecto en el paso 2;
  - a quién puede salir una factura con período.
- Si el filtro siguiera marcando lo visible, **la tabla abriría con todos los cobros de todos los clientes marcados.** A crédito, eso no se deshace.

### 7.2 Opción A — Seguir por destinatario y dejar cambiar el destinatario de un cobro en el paso 1

`DEC-114` se queda. El paso 1 gana una acción para traer cobros de otro destinatario y pasarlos al elegido, con C-F07-06.

- **Cubre** los casos 1 a 4, con más pasos. **No cubre el caso 5** sin sumar, aparte, los varios depósitos.
- **A favor:** el backend conserva «mismo destinatario» como red de seguridad, y cada borrador queda con un destinatario coherente.
- **En contra:**
  - **El cambio de destinatario se guarda de inmediato.** Si la operaria cancela la consolidación, los cobros ya quedaron a nombre de otro.
  - Para traer cobros de otro destinatario hace falta una tabla de todos los cobros: es la tabla libre de la opción U, más un paso.
  - El caso 3 pide cambiar el destinatario tiquete por tiquete, o una acción masiva nueva.
  - Es un concepto más difícil de explicar: «primero cámbialo, después aparece».

### 7.3 Opción B — La propuesta del usuario, con guardas

Es la opción U con lo que le falta. «Atajos» son los filtros en la columna más la casilla del encabezado: marcar todo un depósito o todo un destinatario toma dos clics.

- **Nada marcado al abrir.** El filtro solo filtra. La casilla del encabezado marca o desmarca lo visible. Lo marcado se conserva aunque un filtro lo oculte, y «Solo marcados» lo muestra (P1).
- **Columnas «Depósito», «Cliente» y «Destinatario»** en la tabla, con su filtro. Hoy la tabla no dice de quién es cada cobro, porque el `Select` de arriba lo fija.
- **Almacenamiento admite varios depósitos** (caso 5).
- **Avisos, no bloqueos,** cuando lo marcado es de varios clientes o tiene varios destinatarios, en los dos pasos (P2).
- **El destinatario en el paso 2,** precargado solo cuando no hay duda (P4 y P8).
- **Las reglas duras no cambian** (§7.5).

### 7.4 Comparación

**Casos y pasos.** Los pasos son aproximados: las acciones del paso 1 hasta «Siguiente», más la elección del destinatario si no sale precargado. El caso 1 supone tres servicios y el caso 4, uno.

| Caso | Hoy (`DEC-114`) | U | A | B |
| --- | --- | --- | --- | --- |
| 1. Depósito con sus servicios | 3, y solo si el destinatario coincide | 3 | Unos 8, con cambios guardados | 3 |
| 2. Báscula y guía | 3, y solo si coincide | 3 a 4 | 5 o más | 3 a 4 |
| 3. Báscula del día a consumidor final | Solo los que ya son de «Consumidor Final» | 5 | Un cambio por tiquete | 5 |
| 4. Período y montacargas | Como el 1 | 3 | Unos 6 | 3 |
| 5. Períodos de varios depósitos | No | Sin precisar | No | 3 más uno por período |
| 6a a 6d | No | Sí | En parte | Sí |

**Riesgos.**

| Riesgo | U | A | B |
| --- | --- | --- | --- |
| **Unir por error.** A crédito no se separa (§3.4); de contado el grupo se deshace | Alto si el filtro marca lo visible: todo empieza marcado | Bajo al unir, pero deja cambios de destinatario guardados aunque se cancele | Medio. Lo bajan: nada marcado al abrir, los avisos, las columnas de cliente y destinatario, y el paso 2 como revisión, con las líneas por cobro |
| **Mezclar clientes.** El saldo, el plazo y las retenciones son los del cliente de la base (§3.4) | Sin aviso | Ya pasa hoy con una persona no registrada (§5) | Con aviso en los dos pasos |
| **Muchos cobros en la tabla.** C-CF-01 no pagina | Toda la lista, sin acotar | Como hoy, más la lista para traer otros | Toda la lista, con filtros en cada columna, «Solo marcados» y desplazamiento virtual. El volumen real no se conoce (P9) |
| **Se pierde el destinatario original** | Sí: el del cobro unido o agrupado se reemplaza | Sí, y antes de facturar | Sí. De contado, deshacer no lo devuelve (P7) |
| **Cambio de reglas en el backend** | Sale «mismo destinatario» | Ninguno | Sale «mismo destinatario»; entran dos validaciones (§7.5) |

### 7.5 Reglas que conviene mantener aunque la unión sea libre

| Regla | Dónde está hoy | Con la opción B |
| --- | --- | --- |
| Contado y crédito no se mezclan | Backend (`InvoiceMerge.cs:87-88`; `InvoiceGroupRules.cs:58-64`) | Igual. Es de estructura: los de contado son facturas pagadas que comparten un número; los de crédito son borradores que se funden en uno |
| Solo borradores a crédito sin N.º, sin pagos, sin grupo, que no son de $ 0, «No aplica» ni refacturación | Backend (`InvoiceMerge.cs:65-71`, `:91-92`) | Igual |
| De contado: solo pagados completos, sin N.º, sin grupo, de Báscula, Guía o Montacargas | Backend (`InvoiceGroupRules.cs:58-86`) | Igual |
| La tasa pendiente bloquea | Backend (`InvoiceMerge.cs:468-470`; `IssueInvoiceHandler.cs:45-49`) y la fila deshabilitada | Igual |
| Un período por depósito en cada factura | Backend, solo contra la base; el resto, en la pantalla (§3.2) | Igual, y el backend la valida entre todos los cobros (P5) |
| Una factura con período sale a un tercero registrado | Solo la pantalla (`InvoiceIssueForm.vue:193`) | Igual, y el backend la exige (P4) |
| 2 o más cobros | Pantalla; de contado, también el backend | Igual |
| El tercero registrado debe estar relacionado con la factura o tener el rol Cliente | Backend (`InvoiceRecipientAssigner.cs:46-65`), antes de unir | Igual, pero evaluada sobre la base y los incluidos |
| Un solo destinatario por factura | Por diseño | Igual: se elige una vez, en el paso 2 |
| El plazo y las retenciones son los del cliente del depósito de la base | Backend (§3.4) | **Cambia con la respuesta a P6 (§13):** se precargan solo si no hay duda de quién son; si no, la operaria los pone a mano |

### 7.6 Impacto de la opción B

**Contratos.**

| Contrato | Cambio |
| --- | --- |
| C-CF-01 | **Sin cambio de forma.** Ya trae el cliente, los depósitos y el destinatario de cada fila. Los filtros en el servidor serían aditivos y solo si el volumen lo pide (P9) |
| C-ADF-01 | **Cambia la regla:** las candidatas dejan de filtrarse por destinatario. La pantalla solo lo usa para el aviso de D15, que puede leer C-CF-01 directamente |
| C-ADF-02 | **Misma forma.** Sale el 400 «El cobro … es de otro destinatario.». El `recipient` del request pasa a ser el de la factura unida. Entran dos 400 nuevos: dos períodos del mismo depósito entre los cobros, y una factura con período a nombre de alguien que no es un tercero registrado |
| C-ACF-06 | **Sin cambio.** Ya recibe el destinatario y lo asigna a cada cobro |

**Decisiones.**

| Decisión | Qué se enmienda o se revierte |
| --- | --- |
| `DEC-114` | **Se revierten** D2 a D5 (agrupar y unir por destinatario), D7 (el destinatario fijo en el paso 2) y D8 (el aviso por destinatario). **Se enmienda** D9: un cobro sin destinatario puede entrar. **Se quedan** D1 (la clave del destinatario, ahora para los avisos y la precarga), D6 (el tipo del destinatario, ahora en la columna) y D10 a D12 |
| `DEC-112` | **Se enmiendan** D4 (el filtro ya no marca lo visible), D5 (Almacenamiento admite varios depósitos, sin `Select` obligatorio), D6 a D9 (el destinatario se elige en el paso 2; de contado deja de ir fijo), D12 y D13 (las reglas del backend cambian otra vez) y D15 (qué cuenta el aviso). **Se quedan** el modal de dos pasos, las dos entradas (si P3 lo confirma), C-CF-01 y el nuevo «Facturar» |
| `DEC-113` | **Se enmienda** D7 y D8 en un punto: sigue la fila de filtros en la columna, pero el filtro ya no marca; se suman las columnas «Depósito», «Cliente» y «Destinatario». **Se queda** lo demás, incluido el «Detalle» del grupo |
| `DEC-111` | La tabla de la consolidación **vuelve a la regla general** de D5 a D7: lo marcado se conserva aunque el filtro lo oculte, con «Solo marcados» sobre la tabla |
| `DEC-109` | D1 a D8 quedan sin «mismo cliente» ni «mismo destinatario»: une lo que la operaria marque, dentro de las reglas de §7.5. **Se quedan** D2 (un período solo de otro depósito), D3 (contado y crédito), D5 (la unida conserva el cliente y el período de la base, y no se deshace) y D9 y D10 (el grupo de contado) |

**Migraciones.** Ninguna. Haría falta una sola si el usuario quiere que deshacer un grupo devuelva a cada cobro su destinatario anterior (P7).

**El aviso de D15 en «Facturar».** Hoy cuenta los cobros del mismo destinatario. Con la unión libre:

- **En un período:** «El depósito {N.º} tiene n cobros más a crédito.» cuenta todos los del depósito, de cualquier destinatario. El enlace abre Almacenamiento con el filtro «Depósito» puesto y esos cobros marcados.
- **En otro servicio, a crédito o de contado:** puede seguir contando por el destinatario del cobro, que sigue siendo una buena pista. El enlace abre la tabla con el filtro «Destinatario» puesto, y la operaria lo quita si quiere sumar otros.
- Es la única precarga que marca cobros: el alcance lo fija el cobro desde el que se abrió.

## 8. Recomendación

**La opción B: la propuesta del usuario, con guardas.**

- **Cubre los cinco casos** y los que salieron del análisis, con la menor cantidad de pasos.
- **Sigue cómo trabaja la operaria:** arma en el WMS la misma factura que hace en SIIGO, y en almacenamiento el destinatario siempre se decidió al facturar (§4).
- **De contado no hay nada que inventar:** el backend ya une sin mirar el destinatario y lo asigna al final.
- **La opción A cuesta más y cubre menos.** Necesita la misma tabla libre, guarda cambios aunque se cancele y deja el caso 5 por fuera.
- **La opción U a secas es riesgosa** por lo que no define, sobre todo el marcado.
- **El precio de B es perder «mismo destinatario» como red de seguridad.** Esa red ya dejaba mezclar clientes (§5) y es la que impide los casos de la operaria. La reemplazan: nada marcado al abrir, los avisos, las columnas nuevas, el paso 2 como revisión y las reglas duras de §7.5.

**Lo que B no resuelve:** una unión a crédito equivocada sigue sin poder separarse (§3.4). Si el usuario quiere una forma de separarla, es un trabajo aparte.

## 9. Preguntas para el usuario

Cada una lleva la recomendación.

- **P1 — ¿El filtro marca lo visible, o solo filtra?**
  **Recomendación: solo filtra.** La tabla abre sin nada marcado. La casilla del encabezado marca o desmarca lo visible. Lo marcado se conserva aunque un filtro lo oculte, el pie lo cuenta y «Solo marcados» lo muestra. Con la tabla libre, marcar al filtrar dejaría marcado todo al abrir.
- **P2 — Si lo marcado es de varios clientes o tiene varios destinatarios, ¿bloquea o avisa?**
  **Recomendación: avisa, en los dos pasos, y no bloquea.** El caso 3 mezcla clientes por naturaleza, y un mismo pagador puede tener depósitos de varios clientes. La opción más estricta sería pedir, solo a crédito, una confirmación expresa cuando hay más de un cliente.
- **P3 — ¿Se quedan las dos entradas, Almacenamiento y Otros servicios?**
  **Recomendación: sí, con otro alcance.** Almacenamiento: a crédito, los períodos y los servicios de uno o varios depósitos. Otros servicios: báscula, guía y montacargas, de contado o a crédito, sin períodos. Coinciden con las dos tareas de la operaria y con las pestañas de Pendientes. La alternativa es una sola entrada con «De contado» y «A crédito», donde el crédito incluye los períodos; es más simple, pero cambia el menú, las precargas y más pruebas. Con las dos entradas, una báscula a crédito sin depósito no puede ir junto a un período (caso 6g).
- **P4 — ¿A quién puede salir una factura que lleva un período?**
  **Recomendación: solo a un tercero registrado, como hoy en «Facturar»,** precargado con el destinatario del período base, y que el backend lo exija. Una factura sin período puede salir a los cuatro tipos: tercero registrado, conductor del vehículo, persona no registrada o consumidor final.
- **P5 — ¿Dos períodos del mismo depósito pueden ir en una factura?**
  **Recomendación: no, se mantiene la regla de hoy,** y el backend la valida entre todos los cobros marcados. Si la operaria necesita facturar juntos dos períodos seguidos de un depósito, es un cambio aparte.
- **P6 — En una factura que une depósitos de clientes distintos, ¿de quién son el plazo de pago y las retenciones?**
  **Recomendación: los del cliente del depósito de la base, como hoy.** La base es el período más antiguo. El paso 2 ya dice de quién son las retenciones y deja editarlas. El saldo de esa factura cuenta para la mora de ese cliente.
  **Respondida el 2026-12-12, distinto de la recomendación (§13):** la factura carga solo las líneas, y la operaria pone a mano el plazo y las retenciones.
- **P7 — De contado, ¿está bien que cada cobro del grupo quede a nombre del destinatario del grupo, y que deshacer el grupo no devuelva el anterior?**
  **Recomendación: sí.** Es lo que pide el caso 3, y el destinatario se vuelve a elegir al agrupar de nuevo. «Deshacer grupo» lo diría en su diálogo. Guardar el destinatario anterior para devolverlo pide una migración.
- **P8 — Sin período y con cobros de varios destinatarios, ¿qué destinatario sale en el paso 2?**
  **Recomendación: ninguno; el campo sale vacío y es obligatorio.** Si todos los cobros marcados tienen el mismo, sale ese. El buscador de terceros ofrece primero los destinatarios y los clientes de los cobros marcados.
- **P9 — ¿La tabla abre con todos los cobros, o con un filtro puesto?**
  **Recomendación: con todos, por fecha, y con desplazamiento virtual.** Antes de cerrar el plan conviene un conteo de solo lectura en staging de los cobros pendientes por variante, que necesita la aprobación del usuario. Si son muchos, C-CF-01 ganaría filtros en el servidor.

## 10. Las pantallas de la opción B

Siguen PI-32 («Modal de consolidación» y «Modales con lateral y pie propio») y lo que hoy se ve en `localhost:3000`. No cambian el marco, los pasos, el ancho `xlarge` ni los pies.

**El menú «Consolidar facturas».** Las mismas dos opciones y los mismos atajos. Cambian las descripciones:

- Almacenamiento: «Períodos y servicios de depósitos, a crédito»;
- Otros servicios: «Báscula, guía y montacargas, de contado o a crédito».

**Paso 1, Almacenamiento.**

- Salen los `Select` «Destinatario» y «Depósito» de arriba.
- Sobre la tabla, a la derecha del título «Borradores a crédito de depósitos», van «Solo marcados», que es lo único sin columna, y «Limpiar filtros» cuando hay alguno.
- **Columnas,** cada una con su filtro en la fila de filtros (`AppDataTableFilter`):
  - la casilla; la del encabezado marca o desmarca lo visible;
  - «Depósito»: el N.º en `font-mono`; filtro de varias opciones con buscador por N.º y por documento;
  - «Cliente»: filtro con buscador;
  - «Servicio»: `MultiSelect` con la cantidad de cada opción, como hoy;
  - «Referencia»: texto. Debajo siguen el período, «También del depósito …», «Un período por depósito» (hoy dice «Un período por factura») y «Tasa de cambio pendiente»;
  - «Destinatario»: «{nombre}» y el tipo en texto pequeño atenuado, con los textos de `RECIPIENT_MODE_LABELS`; filtro con buscador por nombre y por documento;
  - «Fecha»: rango;
  - «Total».
- El pie de la tabla sigue con «k de n» y «Marcados $ X».
- **El pie del paso** lleva «n cobros marcados · $ X». Encima, en una línea pequeña con el `pi-exclamation-circle` ámbar de `DEC-113`:
  - «Los cobros marcados tienen n destinatarios. En el paso 2 eliges a nombre de quién sale la factura.»;
  - «Los cobros marcados son de n clientes.».
- La nota bajo la tabla pasa a: «El filtro no marca: usa la casilla del encabezado para marcar lo que ves. Lo marcado se conserva aunque lo ocultes.».

**Paso 1, Otros servicios.**

- Se quedan las tarjetas «Forma de pago». Sale el `Select` «Destinatario» de su derecha.
- La tabla lleva: la casilla, «Fecha», «Servicio», «Referencia» (con la placa), «Depósito», «Cliente», «Destinatario» y «Valor pagado» o «Total». «Detalle» se funde en «Referencia» para dar lugar a las columnas nuevas.
- Lo demás, como en Almacenamiento.

**Paso 2, a crédito** (`InvoiceIssueForm`, modo `consolidation`).

- En «Datos de la factura», el campo fijo con candado se reemplaza por lo que ya usa «Facturar» de una sola factura:
  - con un período, el `Select` «Destinatario» de terceros con el «+»;
  - sin período, las tarjetas de `AppRecipientPicker`. «Conductor del vehículo» sale solo si todos los cobros marcados tienen el mismo conductor.
- Debajo sigue «{documento} · Paga a d días», con «(de {cliente})» cuando el plazo es de otro.
- «Líneas» no cambia: cada cobro incluido lleva su referencia, y «Cambiar cobros (paso 1)» sigue en el encabezado.
- En el pie, encima del estado, se repiten los avisos de varios clientes y de varios destinatarios. El estado dice «Falta el destinatario para poder facturar.» si el campo está vacío.

**Paso 2, de contado** (`InvoiceGroupIssueForm`). El campo fijo se reemplaza por las tarjetas de `AppRecipientPicker`, con la misma precarga. Lo demás no cambia.

**«Deshacer grupo».** Su diálogo suma una línea: «Los cobros vuelven a Pendientes a nombre de {destinatario del grupo}.» (P7).

## 11. Fases de un plan cerrado futuro

Es un esbozo. El plan cerrado ya está escrito, con las respuestas de §13 y otro reparto de las fases del frontend: `planes/sprint-11/plan-cerrado-consolidacion-manual-2026-12-12.md`.

| Fase | Qué | Archivos principales |
| --- | --- | --- |
| **BE-1** | • Sale «mismo destinatario» de la regla y de las candidatas<br>• El destinatario del request es el de la factura unida, y la relación del tercero se evalúa sobre la base y los incluidos<br>• Un período por depósito entre todos los cobros (P5)<br>• Tercero registrado si hay un período (P4)<br>• Sin migración | `BA/Billing/Common/Services/InvoiceMerge.cs`<br>`BA/Billing/Commands/IssueInvoice/IssueInvoiceHandler.cs`<br>`BA/Billing/Common/Services/InvoiceRecipientAssigner.cs`<br>`BA/Billing/Queries/GetConsolidationCharges/GetConsolidationChargesQuery.cs`, solo si P9 pide filtros<br>Pruebas: `B/Wms.Tests/Billing/InvoiceMergeRulesTests.cs`, `B/Wms.IntegrationTests/Billing/InvoiceMergeTests.cs`, `ConsolidationChargesTests.cs` e `InvoiceGroupTests.cs` |
| **FE-1** | El paso 1: la tabla libre, las columnas y los filtros nuevos, el marcado (P1), «Solo marcados», los avisos (P2), varios depósitos y los textos del menú | `FB/utils/consolidation.ts`<br>`FB/composables/useConsolidationState.ts`<br>`FB/components/ConsolidationChargesStep.vue`<br>`FB/components/InvoiceConsolidateMenu.vue`<br>La fuente simulada de C-CF-01 y sus specs |
| **FE-2** | El paso 2 y el aviso: el destinatario editable a crédito y de contado con su precarga (P4 y P8), los avisos en el pie, el aviso de D15 y la línea de «Deshacer grupo» (P7) | `FB/components/InvoiceIssueForm.vue`<br>`FB/components/InvoiceGroupIssueForm.vue`<br>`FB/components/InvoiceConsolidationDialog.vue`<br>`FB/components/InvoiceIssueFixedRecipient.vue`, que sale<br>`FB/utils/consolidation-notice.ts` y su composable<br>`F/app/components/app/AppRecipientPicker.vue`, si hace falta ocultar una tarjeta<br>Sus specs |
| **I** | • Las compuertas completas del BE y del FE<br>• La QA en el navegador de los casos 1 a 6<br>• Los documentos | `D/contexto/decisiones.md` (una decisión nueva, con sus marcas en `DEC-109`, `DEC-111`, `DEC-112`, `DEC-113` y `DEC-114`)<br>`D/contexto/patrones-de-interfaz.md` (PI-32)<br>`D/contexto/estado.md` y `D/planes/README.md`<br>El informe de QA |

- **BE-1 y FE-1 pueden correr a la vez,** porque tocan repos distintos. FE-2 va después de FE-1, porque comparten `consolidation.ts`.
- **La QA necesita períodos en Borrador,** y hoy la base local no tiene ninguno (§5). Se preparan con la app o con el API, nunca con SQL.

## 12. Fuera de este análisis

- **Separar una unión a crédito ya facturada.** Hoy no se puede (§3.4).
- **Alinear el destinatario por defecto al crear el cobro,** por ejemplo que el montacargas de un depósito nazca a nombre del «Facturar a». Reduciría los casos 1 y 4, pero no resuelve el 3 ni el 5, y cambia una regla de otras áreas.
- **Unir contado con crédito** y **dos períodos de un mismo depósito.**
- **El volumen real de cobros pendientes** en staging (P9).

## 13. Respuestas del usuario (2026-12-12)

El usuario respondió P6 y precisó qué se precarga en el paso 2. Las demás preguntas no tuvieron objeción: el plan cerrado las toma con la recomendación de §9 y las deja a la vista para su aprobación.

**Lo que dijo:**

- **P6:** «Si se unen depositos de clientes distintos, la factura solo carga la linea, retenciones y plazos el operario las pone manualmente.»
- **Servicios:** «Si todas las selecciones el destinatario es el mismo, se precarga en el paso 2 toda la información que corresponda, sino en el paso 2 se muestra la advertencia y el operario debe llenar los campos que faltan».
- **Almacenamiento:** «Si las selecciones coinciden el cliente y/o destinatario, en el paso 2 de facturar se precargar la información correspondiente, sino coincide no se precarga lo que corresponda, se muestra la advertencia y el operario arma la factura (agrega retenciones y la información que falte).»

**Lo que cambia frente a §7 a §11:**

- **P6 ya no es «los del cliente de la base».** Cada dato del paso 2 se precarga solo si no hay duda de quién es:

  | Lo marcado | Destinatario | Plazo de pago y retenciones |
  | --- | --- | --- |
  | Con algún período | Si todos los cobros tienen el mismo | Si todos los cobros son de un solo cliente: los de ese cliente |
  | A crédito, sin período | Si todos tienen el mismo | Si todos tienen el mismo destinatario: los de ese destinatario, como hoy |
  | De contado | Si todos tienen el mismo | No aplica |

- **P2 y P8 quedan respondidas** como se recomendó: avisa y no bloquea, y lo que no coincide sale vacío.
- **P4 cambia en un punto.** Una factura con período sigue saliendo solo a un tercero registrado, pero el destinatario ya no se precarga con el del período: se precarga solo si todos los cobros marcados tienen el mismo.
- **El plazo hoy no se puede digitar.**
  - El backend calcula el vencimiento con los días del cliente del depósito de la base o, sin él, del destinatario (`BA/Billing/Commands/IssueInvoice/IssueInvoiceHandler.cs:128-131`).
  - El paso 2 solo lo muestra (`FB/components/InvoiceIssueForm.vue:246-254`, `:452`).
  - Ponerlo a mano pide un campo nuevo en el paso 2 y un campo nuevo en C-ADF-02. Sigue sin migración: la factura ya guarda su vencimiento.
- **Las retenciones ya se editan en el paso 2** y van en el request (`InvoiceIssueForm.vue:411`, `:573-580`). Basta con no precargarlas.
- **Queda una pregunta nueva, la mora.** La deuda de una factura cuenta para el cliente del depósito de la base (`BA/Billing/Common/Services/ClientCreditBlockEvaluator.cs:78`). En una factura de depósitos de clientes distintos, contaría solo para uno. Fue P10 en el plan cerrado, y el usuario eligió A el 2026-12-12: cuenta para el cliente del período más antiguo, como hoy.
- **P9 se ajusta:** sin desplazamiento virtual. Las filas de la tabla tienen alto variable y el de PrimeVue pide un alto fijo.

**Después de aprobar el plan (2026-12-12): un solo cliente en Almacenamiento.**

- **El usuario confirmó el caso 6c:** un importador que es el destinatario puede pedir una sola factura para depósitos de clientes distintos. También, dos depósitos de un mismo cliente pueden tener un «Facturar a» distinto.
- **Propuso:** «Que solo se pueda unir facturas del mismo cliente y destinatario; asi si el destinatario pide unir facturas solo se puede del mismo cliente, creo que es lo mejor para el flujo, asi el bloqueo no se toca».
- **Quedó en «un solo cliente»** (D19 del plan cerrado):
  - «mismo destinatario» se descartó como bloqueo, porque vuelve a impedir los casos 1 y 4: el período nace a nombre del «Facturar a» y el montacargas a nombre del cliente;
  - el destinatario se sigue eligiendo en el paso 2;
  - la guía de una salida con depósitos de clientes distintos entra en la factura de cualquiera de sus clientes («Sí, déjala así»);
  - al importador con depósitos de clientes distintos le sale una factura por cliente.
- **Lo que cambia frente a lo de arriba:** con un período, el plazo, las retenciones y la deuda son siempre de un solo cliente. El plazo a mano queda solo para una factura a crédito sin período con destinatarios distintos, y el caso de P10 deja de presentarse.
- **Quién elige el destinatario de esa guía:** el operario de Comercio Exterior, al confirmar la salida. Con depósitos de varios clientes, la pantalla no preselecciona a nadie (`BA/Exits/Common/ExitGuideChargeRules.cs:18-29`; `F/app/features/exits/components/ExitConfirmDialog.vue:273`).
