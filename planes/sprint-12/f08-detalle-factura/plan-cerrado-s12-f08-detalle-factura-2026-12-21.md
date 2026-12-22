# Plan cerrado — Sprint 12 · f08 La factura

> **Fecha:** 21 de diciembre de 2026. **Estado:** Aprobado por el usuario el 2026-12-21 («Aprobar todo»), con los textos de §15.
> **Origen:** `DEC-126`; plan maestro de implementación (`planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md`, `DEC-127`), fila f08 de §2, choques de §2.1, §3.3, §7 y M-202, M-203, M-205 y M-221; RQ-236, RQ-240, RQ-241 y RQ-243; AF-265, AF-269 a AF-271 y AF-274 a AF-282 (`levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md` §2.6); respuestas del usuario a este plan (2026-12-21, D1 a D6).
> **Base:** BE `develop` `410dcf2c` · FE `develop` `5ec4a07a` · docs `main` `3c12159`. Rama: `s12/f08-detalle-factura` en los dos repos; la crean los agentes de ejecución.
> **Partes:** BE · FE · I. **Migraciones:** una (`AddManualInvoiceLines`: columna y semilla). **Lote:** L3 (`v1.0.0-rc.12`), con f07 y f09. Orden de fusión: f07 → f08 → f09.
> **Rutas:** relativas a `code_workspace/`. Prefijos: `B/` = `Backend/wms-api/`; `BA/` = `Backend/wms-api/Wms.Application/`; `F/` = `Frontend/wms/app/`; `FT/` = `Frontend/wms/test/`; `D/` = `docs/`; `A/` = el análisis. Las citas `archivo:línea` son de la base de arriba, **antes** de f07.

---

## 0. Instrucciones para el ejecutor

- **Lecturas mínimas:** `D/README.md`, el `AGENTS.md` de tu repo, `D/procesos/flujo-de-trabajo-agentes.md`, del plan maestro §1, §5 y §6, y de este plan §0, §2, §3 y la fila de tu fase en §9. El resto, por secciones, cuando tu fase lo cite.
- **Cuándo empieza:** cuando f07 esté en `develop`. Este plan se contrastó con el plan de f07 **aprobado** (docs `8021564`), que aún no se ejecuta: antes de editar, pasa §1.8.
- **Rama y git (§5.2 del plan maestro):** `s12/f08-detalle-factura` sale de `develop`. Al empezar cada fase, `git fetch` y fusiona `develop` en la rama. Nunca `stash`, `reset` ni `push --force`.
- **Citas:** confirma con grep cada `archivo:línea` que use tu fase. Si solo cambió el número de línea, sigue y anótalo en el registro. Si el código cambió de forma de un modo que §1.8 no prevé, **detente y pregunta** con todas las dudas en un solo mensaje.
- **Migraciones:** una sola, con `dotnet ef`, solo contra la base local y después de traer `develop`. No edites a mano la migración ni el snapshot. `dotnet ef migrations has-pending-model-changes` debe salir limpio al cerrar.
- **`DEC-002`:** si un caso borde choca con una Dn, gana la Dn; se aplica y se menciona en una línea.
- **Sin credenciales ni datos de personas reales** en código, pruebas, informes ni commits (`DEC-007`).
- **Staging:** no se toca ni se consulta (S9). El despliegue del L3 lo hace la sesión que orquesta, con el «sí» del usuario.
- **Pruebas que ya fallaban en `develop`:** `InvoicePaymentsTests.M7` y dos de los `mocks.spec.ts` del frontend (fechas vencidas). Nómbralas en el reporte y no las atribuyas a f08. `ExitCustomerRequiredTests` se corrigió en `b08ef1b4`: si falla, investiga.

---

## 1. Estado actual (verificado el 2026-12-21)

### 1.1. RQ-236 · Importador o exportador

| Capa | Hoy | Cita |
| --- | --- | --- |
| PDF | Bajo «FACTURAR A:» van el nombre, el documento y el teléfono. No dice de quién es la mercancía | `BA/Billing/Common/Services/InvoicePdfService.cs:129-162` |
| Detalle | `InvoiceDetailDto` no trae el importador | `BA/Billing/Common/DTOs/InvoiceDto.cs:44`; `BA/Billing/Queries/GetInvoiceById/GetInvoiceByIdHandler.cs` |
| Regla que se reutiliza | `DepositDocumentaryParty.Select`: el importador del depósito o, si no tiene, el exportador. Ya la usa Facturación por CPI, con su rótulo | `BA/Billing/Common/Services/DepositDocumentaryParty.cs:23`; `BA/Reports/Queries/GetDepositBilling/GetDepositBillingHandler.cs:87-88,185-191`; `B/Wms.Application/Reports/Pdf/DepositBillingPdfService.cs:31` |
| Depósitos de una factura | `InvoiceDeposits.ServiceRecordIdsAsync`: los de sus períodos y los de sus guías | `BA/Billing/Common/Services/InvoiceDeposits.cs:13-42` |

**Punto 1 del encargo, resuelto:** el nombre sale de los terceros documentales de cada depósito de la factura, con la regla que ya existe. Una factura consolidada puede tener depósitos de importación y de exportación: van dos líneas, una por tipo (D5).

### 1.2. RQ-240 · PDF del grupo de contado

| Capa | Hoy | Cita |
| --- | --- | --- |
| API | Solo `GET billing/invoices/{id}/pdf`, archivo `factura-{id}.pdf`. El grupo no tiene PDF | `B/Wms.Api/Controllers/v1/BillingController.cs:536-542` |
| Lectura del grupo | `InvoiceGroupReader.DetailAsync` trae N.º, destinatario, cobros con su referencia, fecha y estado, y el total de las no anuladas | `BA/Billing/Common/Services/InvoiceGroupReader.cs:64-122` |
| Pantalla | «Descargar PDF» baja siempre el de la factura, también desde la fila de «Consolidadas», que representa al grupo entero | `F/features/billing/components/InvoiceActionHost.vue:95,124-126`; `F/features/billing/composables/invoice.queries.ts:212-226` |

### 1.3. RQ-241 · Líneas a mano

| Capa | Hoy | Cita |
| --- | --- | --- |
| Dominio | `InvoiceItem` no distingue una línea digitada de una de operación. `Source` nulo significa «sin fuente de tarifa» y la pantalla lo llama «Manual» | `B/Wms.Domain/Entities/Billing/InvoiceItem.cs:26-42`; `F/features/billing/utils/billing-source-label.ts` |
| Totales | `AddItem` y `RemoveItem` recalculan totales y retenciones. Lanzan error si la factura tiene retenciones y no se cargaron | `B/Wms.Domain/Entities/Billing/Invoice.cs:403-440` |
| Emisión | `Issue` exige todas las líneas de la factura, una vez cada una, y ajusta la que llega con otro total | `Invoice.cs:480-530`; `BA/Billing/Commands/IssueInvoice/IssueInvoiceHandler.cs:40-203` |
| Recálculo | Quita las líneas de los períodos abiertos por `StorageBillingPeriodId`. Una línea sin período no se borra, pero quedaría antes de las nuevas | `BA/Billing/Common/Services/StorageBillingService.cs:700-748`; `Invoice.cs:1023` |
| Anular | `InvoiceCancellationPolicy` ya dice que una línea a mano no es una operación. `InvoiceSplitter.Plan` mandaría las líneas sin operación a un borrador propio | `BA/Billing/Common/Services/InvoiceCancellationPolicy.cs:28`; `InvoiceSplitter.cs:40-76` |
| Refacturar | Clona todas las líneas y las empareja por orden | `Invoice.cs:313-360`; `BA/Billing/Commands/ReissueInvoice/ReissueInvoiceCommandHandler.cs:73-76` |
| Unir | Clona las líneas del cobro incluido en la base | `BA/Billing/Common/Services/InvoiceMerge.cs:434-446,568-630` |
| Clasificación | Una línea de servicio desconocido, sin período ni guía, cuenta como **Báscula**: cambiaría la pestaña y saldría en Cobros por servicio | `BA/Billing/Common/Services/InvoiceLineServices.cs:29-40`; `InvoiceTabs.cs:63-68` |
| Pendientes › Depósitos | «Pendiente» suma solo las líneas de cada período. Una línea a mano no entraría | `BA/Billing/Queries/GetPendingDeposits/GetPendingDepositsHandler.cs:124-128`; `PendingDepositReasons.cs:130` |
| Servicio | Hay cinco sembrados. «Otros servicios» no existe | `B/Wms.Infrastructure/Persistence/SeedDataExtensions.cs:31-38,622-633` |
| «Facturar» | La tabla de líneas tiene los espacios `actions` y `notice`. Lo digitado se conserva si cambian las líneas | `F/features/billing/components/InvoiceIssueLinesTable.vue`; `InvoiceIssueForm.vue:293-303,548-594` |

**Dos cosas con el mismo nombre.** La app ya llama «Otros servicios» a los cobros que no son de almacenamiento: la opción de «Consolidar facturas» (`F/features/billing/components/InvoiceConsolidateMenu.vue:32`) y la cola `GET billing/pending/other-services`. El servicio nuevo es otra cosa. No se renombra nada (R4).

### 1.4. Facturación anual

El reporte reparte cada factura por servicio, un renglón por servicio con el mismo número (`BA/Reports/Queries/GetBillingAnnual/GetBillingAnnualHandler.cs:30-73`; `BA/Reports/Common/BillingAnnualAggregator.cs:33-67`). Los grupos van en un solo renglón (`GetBillingAnnualHandler.cs:85-147`). El filtro y el dato usan `InvoiceServiceCategory`, un enum que también usan las pestañas, los pagos y Pendientes. En pantalla: `F/pages/billing/reports/annual.vue:44-50,204` y `F/features/billing/utils/billing-report-export.ts:251-257`.

### 1.5. RQ-243 · Detalle de la factura

`F/pages/billing/invoices/[id].vue:106-145`: encabezado con franja de montos; columna izquierda (operaciones, grupo, líneas, retenciones, pagos) y columna derecha (`InvoiceDataSection`, `InvoiceSummarySection`, «Historial» siempre abierto). La columna derecha no es fija.

| Componente | Quién lo usa | Qué pasa en f08 |
| --- | --- | --- |
| `InvoicePageHeader.vue`, `InvoiceAmountsStrip.vue`, `InvoicePagePayments.vue`, `InvoiceSummarySection.vue` | Solo la página | Se conservan |
| `InvoiceOperationSection.vue` | La página y `InvoiceServiceBlock.vue:43` (Pendientes y Facturas) | Se conserva; el pie verde llega también a esos paneles |
| `InvoiceGroupBlock.vue` | La página e `InvoiceTableExpansion.vue:328` | Se conserva |
| `InvoiceLinesSection.vue`, `InvoiceWithholdingsSection.vue` | Solo la página | Se conservan con cambios |
| `InvoiceTimeline.vue` | Solo la página | Se conserva; los eventos pasan a una función pura |
| `InvoiceDataSection.vue` | Solo la página | **Se borra en la I**; lo reemplazan la franja y «Detalle y observaciones» |

Lo cubren `FT/components/billing/invoice-page.spec.ts` y `recipient-document.spec.ts`, además de los specs de la expansión y de Pendientes.

### 1.6. «Cambiar modo de pago» de la guía (D4)

| Capa | Hoy | Cita |
| --- | --- | --- |
| API | `PATCH exits/{id}/guide/payment-mode` | `B/Wms.Api/Controllers/v1/ExitsController.cs:246-256` |
| Aplicación | `ChangeExitGuidePaymentModeCommand` y la carpeta `ChangeDispatchGuidePaymentMode/` (comando, handler y validador), con `DispatchGuideInvoicedRule`, `ChangePaymentModeRequest` y `DispatchGuidePaymentModeChangedDto` | `BA/Exits/Commands/ChangeExitGuidePaymentModeCommand.cs`; `BA/ForeignTrade/Commands/ChangeDispatchGuidePaymentMode/`; `BA/ForeignTrade/Common/` |
| Dominio | `DispatchGuide.ChangePaymentMode` | `B/Wms.Domain/Entities/Warehouse/DispatchGuide.cs:181-195` |
| Pantallas | Acción en CE › Salidas y en la etapa «Salidas» del depósito | `F/features/exits/composables/useExitActions.ts:29-337`; `F/pages/foreign-trade/exits/index.vue:15,102`; `F/features/foreign-trade/components/DepositExitsStage.vue:22,114-116,135-136,238-241` |
| Componentes | `ChangePaymentModeDialog.vue`, `PaymentModeSelector.vue` y `types/payment-mode.ts` solo sirven para esto | `F/features/billing/components/`; `F/features/billing/types/` |
| Alerta | `GuidePaymentModeChanged` («Forma de pago de la guía»), creada por f01 | `B/Wms.Domain/Enums/InvoiceAlertKind.cs:23`; `BA/Billing/Common/Services/InvoiceAlertRules.cs:87`; `F/features/billing/contracts/invoice.ts:367` |

Para corregir una guía queda «Anular guía» (`POST exits/{id}/reopen`), que exige la salida en «Confirmada». Una salida **Completada** no se reabre (`ExitStateRules.ReopenBlocker`).

### 1.7. Diseños

Lienzo del levantamiento, página «2.6 Factura»: `FacturaCredito.dc.html`, `FacturaContado.dc.html` y `FacturaMovil.dc.html`. Se leyeron de la versión que sirve hoy el artefacto (`1797853010-452c`), posterior a la aprobada (`1797724172-aafe`), que ya no se puede abrir. No se encontró ninguna diferencia con lo que fijan las AF. Lo que manda está en §2.6.

### 1.8. Lo que se confirma cuando f07 esté en `develop`

| Archivo o tema | Qué hace f07 (plan aprobado, docs `8021564`) | Qué espera f08 |
| --- | --- | --- |
| Snapshot de EF | Migración `AddGuideChargePerDeposit`: `invoice_items.GuideWarehouseStorageId` y `dispatch_guides.ChargeMode` | `AddManualInvoiceLines` se genera encima |
| `InvoiceItem.CloneFor` y `Create*` | `CloneFor` copia `GuideWarehouseStorageId` | `CreateManual` la deja nula; `CloneFor` copia las dos |
| `InvoiceDeposits` | Filtra por `GuideWarehouseStorageId` (f07 D18) | El importador sale de los depósitos **de la factura**, no de los de la guía |
| Una guía con varias facturas (f07 D13) | `DispatchGuide.InvoiceItemId` es solo la primera línea | f08 no busca facturas de guía por ese campo |
| Recálculo al guardar una tarifa (f07 D1, D28 y D29) | Recalcula borradores del período abierto | La línea a mano sobrevive (D14) |
| Borrador que cambia de cliente o de «Facturar a» (f07 D3, D7 y D31) | Cambia el destinatario, no las líneas | Sin choque; se cubre con una prueba |
| `InvoiceOperations`, `InvoiceMerge`, `GetTraceabilityTruck` | Cambian lecturas por depósito | f08 suma la marca en las mismas consultas |
| `InvoiceServiceBlock`, `InvoiceOperationSection`, `InvoiceTableExpansion` | «Falta 2.º pesaje» (`awaitingSecondWeighing`) | El pie verde se aplica sin tocar eso |
| `contracts/invoice-issue.ts` | `calculation.inputs.billedTons` | f08 agrega `isManual`, `serviceName` y `manualLineServices` |
| «Cambiar modo de pago» | f07 D20 no lo toca | f08 lo retira (D40) |

Si la ejecución de f07 cambia alguna de estas filas, este plan se revisa antes de lanzar la suya.

**Contrastado con f07 ya fusionado** (BE `4aa4e3a3`, FE `ada69b6d`, 2026-12-21): todas las filas se cumplen y ninguna Dn cambia. Lo que f07 agregó y f08 debe tener en cuenta:

- `InvoiceCancellationFacts.IsConsolidated` es ahora la única regla de «consolidada» (la usan el cambio de cliente y el de «Facturar a»). Cuenta operaciones: una línea a mano no la cambia (D13).
- `AgreementTariffsChangedHandler` recalcula borradores al guardar una tarifa y pasa por `Invoice.ReplaceStorageLines`, que hoy pone las líneas que quedan **antes** de las nuevas: D14 lo invierte solo para las líneas a mano.
- Lecturas nuevas o movidas que BE-2 suma a su grep (R2): `InvoiceServiceFilters`, `InvoiceMergeLinks`, `TruckInvoiceRules` (Trazabilidad) e `InvoiceWeighingWeights`.
- `ChangeDispatchGuidePaymentMode` y `DispatchGuideInvoicedRule` siguen como los cita §4.1. `EndForkliftUseCommandHandler` y `ForkliftUse.ChangePaymentMode` son del montacargas, no de la guía: D40 no los toca.

---

## 2. Decisiones

### 2.1. Respuestas del usuario (2026-12-21)

| ID | Decisión | Palabras del usuario |
| --- | --- | --- |
| D1 | **La línea a mano se guarda en el momento.** «Agregar línea» y «Quitar» cambian el borrador de una vez. Si se cierra «Facturar», la línea sigue y el total de Pendientes la incluye | «Al guardar la línea (Recomendada)» |
| D2 | **«Refacturar» no trae las líneas a mano.** El borrador nuevo sale solo con las de la operación. Vale también cuando se anula una factura unida y sus cobros vuelven separados | «No las trae (Recomendada)» |
| D3 | **«Agregar línea» también en el paso 2 de «Consolidar facturas» a crédito.** La línea se guarda en el cobro base. Si no se factura, queda en ese cobro y se quita desde su «Facturar» | «Sí, también ahí (Recomendada)» |
| D4 | **Se retira «Cambiar modo de pago» de la guía ya emitida.** Fue la respuesta a qué hacer con la línea a mano si una guía a crédito pasa a contado. Prevalece sobre la corrección del 2026-10-08 (`DEC-019`, D-2) y sobre `DEC-005`, por ser instrucción explícita. La forma de pago se sigue eligiendo al emitir | «Quitar la opcion de cambiar la forma de pago despues de generar la guia,» |
| D5 | **PDF de una consolidada con importación y exportación: dos líneas,** «IMPORTADOR: A, B» y, debajo, «EXPORTADOR: C». En pantalla, los dos rótulos en la misma celda | «Dos líneas, una por tipo (Recomendada)» |
| D6 | **Facturación anual gana el servicio «Otros servicios»** en la tabla, el filtro, el PDF y el Excel. Va ahí **toda** línea a mano, sea cual sea su servicio | «Como «Otros servicios» aparte» |

### 2.2. La línea a mano en el dominio

| ID | Decisión | Fuente |
| --- | --- | --- |
| D7 | **Modelo:** `InvoiceItem.IsManual` (`is_manual`, no nulo, falso por omisión) y la fábrica `InvoiceItem.CreateManual`. Base = cantidad × valor unitario, redondeada a 2 decimales con la mitad hacia arriba; IVA redondeado igual; total = suma. Sin fuente, detalle de cálculo, período, guía ni depósito. `CloneFor` copia la marca. No se deduce de `Source` nulo, que ya significa «sin fuente de tarifa» | AF-269, AF-277; punto 3 del encargo |
| D8 | **Qué borradores la aceptan:** Borrador sin N.º SIIGO, fuera de un grupo y que sí lleva número (ni `IsZeroValue` ni `FiscalNumberNotApplicable`). Un borrador a crédito en $ 0 la acepta; desde ahí pide N.º SIIGO, como ya hace «Facturar» si sube de valor. La de contado cuyo único pago se anuló vuelve a Borrador y se trata como tal | AF-270, AF-274 |
| D9 | **Servicio:** uno de los de las líneas de operación de la factura, u «Otros servicios» si está activo. El API manda la lista; la pantalla no la calcula | AF-269 |
| D10 | **Orden:** la línea nueva va al final. Al quitarla, las demás se renumeran | Diseño |
| D11 | **El total de una línea a mano no se ajusta en «Facturar».** Para cambiarla se quita y se agrega otra: así cantidad × valor unitario siempre cuadra. `Issue` rechaza otro total | AF-271 |
| D12 | **Retenciones:** se calculan sobre toda la factura, con la línea a mano incluida, como ya pasa en una factura unida | `StorageWithholdings.Calculate` |
| D13 | **Anular, partir y refacturar:** la línea a mano se queda en la factura anulada. `InvoiceSplitter.Plan` y `CreateReissueOf` la omiten, y el borrador nuevo se numera desde 1. `InvoiceCancellationPolicy` no cambia | D2; A/ regla 9 |
| D14 | **Recálculo:** conserva la línea a mano y la deja al final, después de las líneas nuevas del período. Las retenciones toman la base nueva | f07 D1 |
| D15 | **Unir a crédito:** la línea a mano de un cobro incluido pasa a la factura unida con su marca. En el paso 2 solo se quitan las del cobro base; las de un incluido se quitan desde su «Facturar» | D3; `DEC-115` |
| D16 | **Clasificación:** ninguna regla de servicio mira las líneas a mano. Rige en las cuatro pestañas, «Consolidadas», Pendientes, los servicios de la factura, el filtro por servicio, Pagos y Cobros por servicio. Una factura con solo líneas a mano se clasifica como una sin líneas | AF-281 |
| D17 | **Cobro propio de las operaciones (`DEC-121`):** las lecturas no filtran la línea a mano. La factura se lee como una «con otras líneas» y la operación sigue mostrando solo lo suyo. Lo único que cambia es el respaldo por código de servicio, que nunca toma una línea a mano | `DEC-121` D6 |
| D18 | **Pendientes › Depósitos:** en un Borrador, las líneas a mano se suman una sola vez, al período más antiguo de la factura. En una anulada por refacturar no se suman, porque el borrador nuevo no las trae. En las demás colas la fila ya usa el total de la factura | D1, D2 |
| D19 | **Facturación por CPI no cambia:** suma las líneas de los períodos del depósito. La línea a mano no es de un depósito y no entra | `DEC-109` D8 |
| D20 | **«Otros servicios» en Tarifas:** sale en «Tarifas de servicios», donde se cambia su IVA. No sale en los selectores de tarifas de acuerdo, modelos, «Aplicar tarifa a varios» ni la plantilla: ahí no tendría efecto. Si se desactiva, deja de ofrecerse en «Agregar línea» | A/ regla 9; H-255 |
| D21 | **Permisos y auditoría:** `BillingAccess`, como el resto de la factura. No se pide motivo (PI-19). El rastro queda en `audit_logs`, con descripción | `DEC-005`; PI-19 |

### 2.3. Facturación anual

| ID | Decisión | Fuente |
| --- | --- | --- |
| D22 | **Enum propio** `BillingAnnualService` (Báscula, Montacargas, Guía de salida, Almacenamiento, Otros servicios). El compartido no se toca, para no abrir una pestaña ni una cola. El parámetro sigue llamándose `serviceCategory` | D6 |
| D23 | **Reparto:** la factura con líneas a mano suma un renglón «Otros servicios» y sigue contando como una. Con ese filtro salen solo esas líneas. Un grupo de contado sigue en un solo renglón, con su servicio o «Varios», y no sale con ese filtro | D6; `DEC-109` |

### 2.4. Importador o exportador

| ID | Decisión | Fuente |
| --- | --- | --- |
| D24 | **De dónde sale:** de los depósitos que la factura cobra por período o por guía, con `DepositDocumentaryParty`. Nombres sin repetir, en orden alfabético y separados por coma. Un depósito sin importador ni exportador no aporta nada | AF-265 |
| D25 | **Sin depósitos** (báscula o montacargas), el PDF no lleva la línea y la celda de la pantalla dice «—» | RQ-236 |

### 2.5. PDF del grupo de contado

| ID | Decisión | Fuente |
| --- | --- | --- |
| D26 | **Endpoint propio:** `GET billing/invoice-groups/{id}/pdf`, archivo `factura-{N.º SIIGO}.pdf`. Reutiliza el encabezado, la tabla y el pie del PDF de la factura | AF-282; punto 2 del encargo |
| D27 | **Contenido:** N.º y destinatario del grupo; las líneas de las facturas no anuladas, con la referencia y la fecha de su cobro debajo, en pequeño; Subtotal, IVA y Total. «IMPORTADOR» o «EXPORTADOR» de sus depósitos. «DETALLE» y «OBSERVACIONES», cada texto distinto una vez. **Sin pagos:** se ven en cada factura. La fecha es la del día en que se creó el grupo. Un grupo anulado sale con «Estado: Anulada» y todas sus líneas | AF-280, AF-282 |
| D28 | **Cuándo baja el del grupo:** siempre que la factura o la fila traiga `invoiceGroup`. «Descargar PDF» sigue siendo la misma acción; no se agrega ninguna al menú | AF-282; aviso a f09 |

### 2.6. El detalle en pantalla

| ID | Decisión | Fuente |
| --- | --- | --- |
| D29 | **Franja de datos** (`InvoiceDataStrip.vue`), debajo del encabezado y a todo el ancho: N.º SIIGO, Fecha de la factura, Vencimiento, Cliente, «Facturar a» e Importador. Cliente y «Facturar a» con su documento debajo. Sin avatar. En contado en grupo, Fecha y Vencimiento «—». La factura que no lleva número conserva el texto de hoy en esa celda | AF-275, AF-278; `FacturaCredito`, `FacturaContado` |
| D30 | **Rótulo de la sexta celda:** «Importador», «Exportador» o los dos, según los datos; sin depósitos, «Importador» y «—» | D5, D25 |
| D31 | **Orden a la izquierda:** operaciones, grupo, líneas, retenciones, pagos, «Detalle y observaciones» e historial | AF-276 |
| D32 | **Resumen fijo a la derecha** desde 1200 px, con `position: sticky; top: 6rem`, como en «Nueva salida» (`F/features/exits/components/ExitForm.vue:560-568`). Por debajo, al pie de las líneas. Hay una sola instancia en el DOM (`useMediaQuery`) | AF-276, AF-279 |
| D33 | **Historial plegado** (`InvoiceHistorySection.vue`): un botón con «Historial», el número de eventos y «Mostrar» u «Ocultar», con `aria-expanded`. El número sale de la misma función que pinta la línea de tiempo (`utils/invoice-timeline.ts`) | AF-278, RQ-243 |
| D34 | **Filas de total en el verde de «Saldo por cobrar»:** fondo `var(--p-highlight-background)` y texto `var(--p-highlight-color)`, que siguen el tema. En mercancía, grupo, retenciones y pagos. La tabla de líneas pierde su pie: los totales están en el resumen | AF-276; `InvoiceAmountsStrip.vue:117-155` |
| D35 | **Celular (375 px):** la franja en dos columnas, con los tres terceros a todo el ancho; el resumen al pie de las líneas; el historial al final con un botón de 48 px. Las tablas van en un contenedor `role="region"` con nombre, `tabindex="0"` y desplazamiento lateral. No se convierten en tarjetas | AF-279; excepción a PI-33 |
| D36 | **Marcas:** «Agregada a mano» con borde, fondo suave y lápiz, y la ayuda «Línea agregada por el operario de facturación»; debajo de la descripción, el servicio. «Valor fijado» reemplaza a «Manual», con la ayuda «Valor fijado por el operario: la operación no tiene fuente de tarifa». Se ven en el detalle, en «Facturar» y en «¿Cómo se calculó?» | AF-277 |
| D37 | **Lo de f01 se conserva:** franja de alerta, tres montos en la anulada y resumen sin saldo | f01 D33 |

### 2.7. «Facturar»

| ID | Decisión | Fuente |
| --- | --- | --- |
| D38 | **«Agregar línea» abre un modal pequeño** (`ManualLineDialog.vue`) sobre «Facturar», con Servicio («Otros servicios» elegido), Descripción, Cantidad (1), Valor unitario e IVA, y la base, el IVA y el total en vivo. Al cambiar de servicio, el IVA toma el suyo; se puede editar. No va como fila editable: «Facturar» ya es un formulario | AF-269; PI-22 |
| D39 | **Dónde está:** el botón, en la cabecera de «Líneas»; en el paso 2 de consolidar, junto a «Cambiar cobros (paso 1)». «Quitar», un icono con nombre en cada línea a mano del borrador, sin confirmación. Ninguno sale en la de contado pagada, en el grupo ni con la factura bloqueada. Lo digitado en «Facturar» se conserva al agregar o quitar | AF-270, AF-274; D3 |

### 2.8. Retiro de «Cambiar modo de pago»

| ID | Decisión | Fuente |
| --- | --- | --- |
| D40 | **Se retira completo:** la acción en CE › Salidas y en la etapa «Salidas», el endpoint, los comandos, su regla y sus pruebas. Para corregir una guía mal emitida: «Anular guía» y emitirla de nuevo, con la salida en «Confirmada» | D4 |
| D41 | **La alerta «Forma de pago de la guía» se conserva** en el enum, el rótulo y el contrato: puede haber alertas ya creadas. Nada nuevo la crea | f01 |

### 2.9. Patrones de interfaz por pantalla

| Pantalla | Reglas |
| --- | --- |
| Detalle de la factura | PI-05, PI-07, PI-08, PI-12 (con la excepción de la página, `DEC-088`), PI-14, PI-15, PI-21, PI-31, PI-35 |
| «Facturar» y «Agregar línea» | PI-08, PI-16, PI-17, PI-19, PI-20, PI-21, PI-22 |
| PDF | PI-30 |
| Facturación anual | PI-32 |
| CE › Salidas y etapa «Salidas» | PI-08 |

La excepción a PI-33 (tarjetas en el celular) la fija AF-279.

---

## 3. Contrato

### 3.1. Índice

| Código | Endpoint | Tipo | Fase |
| --- | --- | --- | --- |
| C12-F08-01 | `POST billing/invoices/{id}/lines` | nuevo | BE-1 |
| C12-F08-02 | `DELETE billing/invoices/{id}/lines/{lineId}` | nuevo | BE-1 |
| C12-F08-03 | `GET billing/invoices/{id}/issue-draft` | modificado | BE-1 |
| C12-F08-04 | `GET` de los cobros de «Consolidar facturas» (C-CF-01) | modificado | BE-1 |
| C12-F08-05 | `PATCH billing/invoices/{id}/issue` | modificado (validación) | BE-1 |
| C12-F08-06 | `GET billing/invoices/{id}` | modificado | BE-1 (`isManual`), BE-3 (importador) |
| C12-F08-07 | `GET billing/invoice-groups/{id}/pdf` | nuevo | BE-3 |
| C12-F08-08 | `GET billing/invoices/{id}/pdf` | modificado | BE-3 |
| C12-F08-09 | `GET reports/billing-annual` y `/pdf` | modificado | BE-2 |
| C12-F08-10 | `PATCH exits/{id}/guide/payment-mode` | **retirado** | BE-3 |

Todos los de `billing` usan `BillingAccess`, la política de la clase. Ninguno nuevo cambia `WmsPolicyRoles`. En el frontend, los campos nuevos son **obligatorios** en Zod, sin `.optional()`: los dos repos salen juntos en el L3 (mismo criterio de f07).

### 3.2. Fichas

**C12-F08-01 · `POST billing/invoices/{id}/lines` (nuevo)**

```jsonc
// Petición
{
  "serviceId": "…",          // de manualLineServices (C12-F08-03)
  "description": "Cuadrilla de descargue", // 1 a 500, sin espacios sobrantes
  "quantity": 2,             // > 0, hasta 2 decimales, máx. 999.999,99
  "unitPrice": 50000,        // > 0, hasta 2 decimales, máx. 9.999.999.999,99
  "taxRate": 19              // 0 a 100, hasta 2 decimales
}
// 200: el issue-draft actualizado (C12-F08-03)
```

| Caso | Código | Mensaje |
| --- | --- | --- |
| La factura no existe | 404 | `Factura con ID {id} no encontrada.` |
| No es Borrador, tiene N.º, está en un grupo o es de contado pagada | 400 | `Solo se agregan o quitan líneas en un borrador a crédito sin N.º SIIGO.` |
| No lleva N.º SIIGO (`IsZeroValue` o `FiscalNumberNotApplicable`) | 400 | `Esta factura no lleva N.º SIIGO: no admite líneas agregadas a mano.` |
| Servicio ajeno o inactivo | 400 | `El servicio debe ser uno de los de la factura u «Otros servicios».` |
| Descripción vacía o larga | 400 | `Digite la descripción, de hasta 500 caracteres.` |
| Cantidad fuera de rango | 400 | `La cantidad debe ser mayor que cero, con hasta 2 decimales.` |
| Valor unitario fuera de rango | 400 | `El valor unitario debe ser mayor que cero, con hasta 2 decimales.` |
| IVA fuera de rango | 400 | `El IVA debe estar entre 0 y 100.` |
| La base redondea a $ 0 | 400 | `El valor de la línea debe ser mayor que cero.` |

**C12-F08-02 · `DELETE billing/invoices/{id}/lines/{lineId}` (nuevo)**

Sin cuerpo. Responde 200 con el `issue-draft` actualizado. Mismos 404 y 400 del estado de la factura, y además:

| Caso | Código | Mensaje |
| --- | --- | --- |
| La línea no es de la factura | 404 | `La línea no existe en esta factura.` |
| La línea es de una operación | 400 | `Solo se quitan las líneas agregadas a mano.` |

**C12-F08-03 · `GET billing/invoices/{id}/issue-draft` (modificado)**

```jsonc
{
  // … lo de hoy
  "lines": [
    { "id": "…", "lineNumber": 3, "description": "Cuadrilla de descargue",
      "taxRate": 19, "subTotal": 100000, "taxAmount": 19000, "total": 119000,
      "isOverridden": false, "source": null, "calculation": null,
      "isManual": true,                 // nuevo
      "serviceName": "Otros servicios"  // nuevo
    }
  ],
  "manualLineServices": [               // nuevo; vacío si la factura no acepta líneas (D8)
    { "serviceId": "…", "code": "OTROS_SERVICIOS", "name": "Otros servicios", "vatPercent": 19 },
    { "serviceId": "…", "code": "ALMACENAMIENTO", "name": "Almacenamiento", "vatPercent": 19 }
  ]
}
```

«Otros servicios» va de primero; los demás, por nombre. La pantalla muestra «Agregar línea» si la lista trae algo.

**C12-F08-04 · Cobros de «Consolidar facturas» (modificado):** cada línea del cobro (`InvoiceMergeCandidateLineDto`) suma `isManual` y `serviceName`.

**C12-F08-05 · `PATCH billing/invoices/{id}/issue` (modificado):** misma petición. Si una línea a mano, propia o de un cobro incluido, llega con otro total: 400 `La línea {n} fue agregada a mano: quítela y agréguela con el valor correcto.`

**C12-F08-06 · `GET billing/invoices/{id}` (modificado)**

```jsonc
{
  // … lo de hoy
  "importers": ["Importadora Andina de Prueba"],   // nuevo; vacío si no hay
  "exporters": [],                                  // nuevo; vacío si no hay
  "items": [ { "…": "…", "isManual": false } ]      // nuevo por línea; serviceName ya viaja
}
```

`category` y `services` no cuentan las líneas a mano (D16).

**C12-F08-07 · `GET billing/invoice-groups/{id}/pdf` (nuevo):** `application/pdf`, `factura-{N.º SIIGO}.pdf`; un carácter que no sirva en un nombre de archivo se cambia por «-». 404: `Grupo de facturas con ID {id} no encontrado.`

**C12-F08-08 · `GET billing/invoices/{id}/pdf` (modificado):** suma «IMPORTADOR: …», «EXPORTADOR: …» o las dos, bajo «FACTURAR A:», después del teléfono. Las líneas a mano salen en la tabla como cualquier otra.

**C12-F08-09 · `GET reports/billing-annual` y `/pdf` (modificado):** `serviceCategory`, en la petición, en el informe y en cada renglón, pasa a `Bascula | Montacargas | GuiaSalida | Almacenamiento | OtrosServicios`. Nulo sigue siendo «Todos» en el informe y «Varios» en el renglón de un grupo.

**C12-F08-10 · `PATCH exits/{id}/guide/payment-mode` (retirado):** responde 404 de ruta. El método de `POST exits/{id}/confirm` no cambia.

### 3.3. Tipos del frontend

```ts
// contracts/invoice-issue.ts
export const manualLineServiceSchema = z.object({
  serviceId: z.string().uuid(),
  code: z.string(),
  name: z.string(),
  vatPercent: z.number(),
});
// invoiceIssueLineSchema e invoiceMergeCandidateLineSchema: + isManual: z.boolean(), serviceName: z.string().nullable()
// invoiceIssueDraftSchema: + manualLineServices: z.array(manualLineServiceSchema)
export const manualLineInputSchema = z.object({
  serviceId: z.string().uuid(),
  description: z.string().trim().min(1).max(500),
  quantity: z.number().positive(),
  unitPrice: z.number().positive(),
  taxRate: z.number().min(0).max(100),
});
// contracts/invoice.ts: invoiceDetailSchema + importers/exporters: z.array(z.string()); invoiceItemSchema + isManual: z.boolean()
// contracts/billing-report.ts
export const billingAnnualServiceSchema = z.enum(["Bascula", "Montacargas", "GuiaSalida", "Almacenamiento", "OtrosServicios"]);
```

---

## 4. Archivos que se tocan

### 4.1. Backend

**BE-1 · La línea a mano y su vida**

| Archivo | Cambio |
| --- | --- |
| `B/Wms.Domain/Entities/Billing/InvoiceItem.cs` | `IsManual`, `CreateManual`, copia en `CloneFor` |
| `B/Wms.Domain/Entities/Billing/Invoice.cs` | `AddManualLine`, `RemoveManualLine` (reglas de D8, D10); `Issue` rechaza otro total; `CreateReissueOf` las omite y numera desde 1; `ReplaceStorageLines` las deja al final |
| `B/Wms.Infrastructure/Persistence/Configurations/Billing/InvoiceItemConfiguration.cs` | Columna `is_manual`, `HasDefaultValue(false)` |
| `B/Wms.Infrastructure/Persistence/SeedDataExtensions.cs` | `ServiceIds.OtrosServicios` y su fila |
| `B/Wms.Infrastructure/Migrations/` | `AddManualInvoiceLines`, generada |
| `BA/Billing/Commands/AddManualInvoiceLine/`, `RemoveManualInvoiceLine/` | Nuevos: comando, validador y handler. Cargan `Items` y `Withholdings` antes de recalcular (trampa 11 de convenciones) y agregan la entidad nueva con `Set.Add` (trampa 10); `auditContext.Describe(…)` |
| `BA/Billing/Common/Services/ManualLineRules.cs` | Nuevo, puro: qué borrador la acepta, qué servicios se ofrecen y sus mensajes |
| `B/Wms.Api/Controllers/v1/BillingController.cs` | C12-F08-01 y 02 |
| `BA/Billing/Queries/GetInvoiceIssueDraft/` | `isManual`, `serviceName`, `manualLineServices` |
| `BA/Billing/Common/Services/InvoiceMerge.cs` | `LinesAsync` y su DTO con la marca y el servicio; la copia la conserva |
| `BA/Billing/Common/Services/InvoiceSplitter.cs` | `Plan` omite las líneas a mano |
| `BA/Billing/Commands/ReissueInvoice/ReissueInvoiceCommandHandler.cs:73-76` | El emparejamiento las omite en los dos lados |
| `BA/Billing/Queries/GetInvoiceById/GetInvoiceByIdHandler.cs`, `InvoiceDto.cs` | `isManual` por línea |

**BE-2 · Quién lee las líneas**

| Archivo | Cambio |
| --- | --- |
| `BA/Billing/Common/Services/InvoiceTabs.cs` | Todas las reglas por línea suman `!it.IsManual`; «sin líneas» pasa a «sin líneas de operación» (D16) |
| `BA/Billing/Common/Services/InvoiceLineServices.cs` | `LineOf`, `ForInvoicesAsync` y sus llamadores (`InvoiceMerge.cs:373`, `InvoiceTabs.cs:387`, `GetConsolidatedInvoicesQuery.cs:153`, `GetConsolidationChargesQuery.cs:188`, `GetPaymentsHandler.cs:129`, `GetPayableInvoicesQuery.cs:120`) |
| Llamadores de `InvoiceCategoryResolver.Resolve` | `GetInvoiceByIdHandler.cs:89,105`, `GetInvoiceIssueDraftHandler.cs:42`, `InvoiceSplitter.cs:71`, `GetBillingAnnualHandler.cs:127` pasan solo códigos de operación |
| `BA/Billing/Queries/GetInvoices/GetInvoicesHandler.cs:87`; `GetPaymentsHandler.cs:69-73`; `GetPayableInvoicesQuery.cs:89-93`; `InvoiceMerge.cs:213,323-324`; `PendingQueues.cs:100`; `PendingServiceRows.cs:40-42`; `GetPendingCountsQuery.cs:50-56` | Omiten las líneas a mano al clasificar |
| `BA/Reports/Queries/GetServiceCharges/GetServiceChargesQuery.cs:107-118` | Omite las líneas a mano |
| `BA/Billing/Queries/GetPendingDeposits/` | D18 |
| `BA/Billing/Common/Services/OperationCharge.cs`, `OperationInvoiceShare.cs`, `InvoiceOperationLinks.cs:46,75-79,217-255`; `WeighbridgeOperationCharge.cs:20-26`; `WeighbridgeEntryReader.cs:187-200`; `WeighingVoidOwnTotals.cs:46-54`; `GetTraceabilityTruck.cs:750-757`; `BackfillWeighbridgeInvoiceLinesCommand.cs:67-71` | La marca llega al respaldo por código (D17) |
| `B/Wms.Domain/Enums/BillingAnnualService.cs` | Nuevo |
| `BA/Reports/Queries/GetBillingAnnual/`, `BA/Reports/Common/BillingAnnualAggregator.cs`, `DTOs/BillingReportDtos.cs`, `BA/Reports/Pdf/BillingAnnualPdfService.cs`, `B/Wms.Api/Controllers/v1/BillingReportsController.cs:62-89` | D22, D23 |
| `BA/Agreements/Import/AgreementImportService.cs:320-324` | El catálogo de la plantilla no ofrece «Otros servicios» |

**BE-3 · Importador, PDF y guía**

| Archivo | Cambio |
| --- | --- |
| `BA/Billing/Common/Services/InvoiceDocumentaryParties.cs` | Nuevo: regla pura (sin repetir, orden, por tipo) y lector desde `InvoiceDeposits` y `DepositDocumentaryParty` |
| `GetInvoiceByIdHandler.cs`, `InvoiceDto.cs` | `importers`, `exporters` |
| `BA/Billing/Common/Services/InvoicePdfService.cs` | Línea del importador; `GenerateInvoiceGroupPdfAsync`; la tabla admite una segunda línea pequeña por renglón |
| `BillingController.cs` | C12-F08-07 |
| **Se borran con `rm`** | `BA/Exits/Commands/ChangeExitGuidePaymentModeCommand.cs`; carpeta `BA/ForeignTrade/Commands/ChangeDispatchGuidePaymentMode/`; `BA/ForeignTrade/Common/DTOs/ChangePaymentModeRequest.cs` y `DispatchGuidePaymentModeChangedDto.cs`; `BA/ForeignTrade/Common/Services/DispatchGuideInvoicedRule.cs`; `B/Wms.IntegrationTests/ForeignTrade/GuidePaymentModeChangeTests.cs`; `B/Wms.Tests/ForeignTrade/DispatchGuideInvoicedRuleTests.cs`. Antes de cada uno, grep de sus usos |
| `ExitsController.cs:246-256`; `ForeignTradeController.cs:7,40`; `DispatchGuide.cs:176-195` | Sale el endpoint, los `using` sin uso y `ChangePaymentMode` |

### 4.2. Frontend

**FE-1 · El detalle** (maquetación, sin datos simulados; M-202)

| Archivo | Cambio |
| --- | --- |
| `F/pages/billing/invoices/[id].vue` | Franja, orden, resumen fijo e historial plegado (D29 a D35) |
| `F/features/billing/components/invoice-page/InvoiceDataStrip.vue`, `InvoiceTextSection.vue`, `InvoiceHistorySection.vue` | Nuevos |
| `F/features/billing/utils/invoice-timeline.ts` | Nuevo: los eventos, sacados de `InvoiceTimeline.vue` |
| `F/features/billing/components/InvoiceTimeline.vue` | Pinta los eventos de la función |
| `F/features/billing/components/InvoiceLineOriginTag.vue` | Nuevo: «Agregada a mano» o la marca de la fuente (D36) |
| `F/features/billing/utils/billing-source-label.ts` | «Manual» → «Valor fijado», con su ayuda |
| `InvoiceLinesSection.vue`, `InvoiceOperationSection.vue`, `InvoiceGroupBlock.vue`, `InvoiceWithholdingsSection.vue`, `invoice-page/InvoicePagePayments.vue`, `invoice-page/InvoiceSummarySection.vue` | Marcas, servicio bajo la descripción, pies en verde, contenedor desplazable |
| `F/features/billing/contracts/invoice.ts` | C12-F08-06 |

**FE-2 · «Facturar», PDF, anual y Salidas**

| Archivo | Cambio |
| --- | --- |
| `F/features/billing/components/ManualLineDialog.vue` | Nuevo (D38) |
| `F/features/billing/utils/manual-line.ts` | Nuevo, puro: base, IVA y total como el API |
| `InvoiceIssueLinesTable.vue`, `InvoiceIssueForm.vue`, `InvoiceIssueDialog.vue`, `InvoiceConsolidationDialog.vue`, `InvoiceGroupIssueForm.vue`, `InvoiceLineCalculationDrawer.vue:43` | Botón, «Quitar», marca, total de solo lectura (D11, D36, D39). Las acciones salen como eventos; la I las conecta |
| `F/features/billing/utils/invoice-merge.ts`, `contracts/invoice-issue.ts`, `contracts/consolidation.ts` | C12-F08-03 y 04 |
| `F/features/billing/components/InvoiceActionHost.vue` | `ActionInvoice` con `invoiceGroup`; elige qué PDF baja y su nombre (D28) |
| `F/pages/billing/reports/annual.vue`, `utils/billing-report-export.ts`, `contracts/billing-report.ts`, `utils/invoice-display.ts` | Servicio «Otros servicios» |
| `F/features/rates/composables/catalog.queries.ts:58` | `useRatesServices` omite `OTROS_SERVICIOS`; «Tarifas de servicios» usa otra consulta y lo conserva (D20) |
| `F/features/exits/composables/useExitActions.ts`, `F/pages/foreign-trade/exits/index.vue`, `F/features/foreign-trade/components/DepositExitsStage.vue`, comentario de `contracts/billing-recipient.ts:30` | Sale «Cambiar modo de pago» |

**I · Conexión y retiro**

- `invoice.source.ts` / `invoice.http.ts` / `invoice.queries.ts`: `addLine`, `removeLine` y `groupPdf`, con sus invalidaciones: `issue-draft`, detalle, listas, Pendientes y sus conteos, y los cobros de «Consolidar facturas».
- **Se borran con `rm`** (trampa 7 de convenciones: antes, grep de cada uno en `app/` y `test/`): `invoice-page/InvoiceDataSection.vue`; `ChangePaymentModeDialog.vue`; `PaymentModeSelector.vue`; `F/features/billing/types/payment-mode.ts`; `FT/components/billing/ChangePaymentModeDialog.spec.ts`; `FT/components/billing/PaymentModeSelector.spec.ts`.
- Salen también `changePaymentMode` de `exit.source.ts:53`, `exit.http.ts:42` y `exits.queries.ts:112`, y `guidePaymentModeSchema` de `exits/contracts/exit.ts:179,240`, si ya nadie los usa.

### 4.3. Documentación

- `CHANGELOG` de los dos repos, `[Unreleased]`, al fusionar.
- El informe de QA y sus evidencias, en esta carpeta.
- Los cambios a otros documentos del hub están en §15, aprobados por el usuario. Los aplica la I al fusionar f08.

---

## 5. Esquema y migraciones

Una migración, `AddManualInvoiceLines`, generada en BE-1 sobre el `develop` que ya trae `AddGuideChargePerDeposit`:

| Cambio | Detalle |
| --- | --- |
| `invoice_items.is_manual` | `boolean NOT NULL DEFAULT false`. Ninguna línea existente se marca |
| `services` | Fila sembrada: código `OTROS_SERVICIOS`, nombre «Otros servicios», IVA 19 %, activa |

- `Down` borra la columna y la fila. Si ya hay líneas con ese servicio, la llave foránea lo impide: es lo esperado.
- `services.code` tiene índice único. Si alguien ya creó ese código, la migración falla antes de arrancar el API y no queda a medias (R3).
- El `migrate` es el del L3 (plan maestro §7).

---

## 6. Pruebas

| Proyecto | Prueba | Escenario | Fase |
| --- | --- | --- | --- |
| Wms.Tests | `Billing/ManualLineTests` (nueva) | `CreateManual`: redondeos, IVA 0, base en $ 0; agregar y quitar recalcula totales y retenciones; numeración | BE-1 |
| Wms.Tests | `Billing/ManualLineRulesTests` (nueva) | Qué borrador la acepta; servicios ofrecidos y su orden; «Otros servicios» inactivo | BE-1 |
| Wms.Tests | `InvoiceSplitterTests`, `InvoiceCancellationPolicyTests`, `InvoiceMergeRulesTests` | Partir omite la línea a mano; la política no cambia; unir la conserva | BE-1 |
| Wms.IntegrationTests | `Billing/ManualInvoiceLinesTests` (nueva) | C12-F08-01 a 05: agregar, quitar, cada error, 403, anular, refacturar, partir, unir, recalcular, cambiar de cliente y total distinto al emitir | BE-1 |
| Wms.IntegrationTests | `ServiceVatTests`, `InvoiceMergeTests`, `CancelInvoiceOneStepTests`, `F08/InvoiceIssueTests`, `F08/InvoicePaidCashIssueTests`, `F08/InvoiceRecalculationWithholdingsTests`, `ConsolidationChargesTests` | Regresión y campos nuevos | BE-1 |
| Wms.Tests | `InvoiceLineServicesTests`, `ConsolidatedTabRulesTests`, `OperationChargeTests`, `OperationInvoiceShareTests`, `Services/PendingQueuesTests`, `Services/PendingCoverageTests`, `Reports/BillingAnnualAggregatorTests`, `Reports/ServiceChargesTableTests` | Una línea a mano no clasifica, no entra al respaldo y va a «Otros servicios» en el anual | BE-2 |
| Wms.IntegrationTests | `Billing/ManualInvoiceLinesReadsTests` (nueva) | La factura con línea a mano: misma pestaña, mismos servicios, no sale en Cobros por servicio, suma en Pendientes, no cambia el total de la báscula ni el del CPI, y «Otros servicios» en el anual con y sin filtro | BE-2 |
| Wms.IntegrationTests | `F08/InvoiceTabListsTests`, `InvoiceTableListsTests`, `ServiceChargesReportTests`, `BillingReportsTests`, `PendingDepositsTests`, `PendingQueuesTests`, `PaymentsListTests`; `AgreementImportTests` | Regresión | BE-2 |
| Wms.Tests | `Billing/InvoiceDocumentaryPartiesTests` (nueva) | Uno, varios, repetidos, los dos tipos, ninguno | BE-3 |
| Wms.Tests | `Common/ClientHeaderFooterPdfTests`, `Billing/DepositDocumentaryPartyTests`, `Billing/InvoiceAlertRulesTests` | Regresión; el rótulo de la alerta sigue | BE-3 |
| Wms.IntegrationTests | `Billing/InvoicePartiesAndGroupPdfTests` (nueva) | Importador en el detalle y en el PDF (texto extraído); guía por depósito; PDF del grupo con una anulada; grupo anulado; 404 y nombre de archivo | BE-3 |
| Wms.IntegrationTests | `InvoiceGroupTests`, `CancelInvoiceGroupTests` | Regresión | BE-3 |
| Wms.IntegrationTests | `Exits/ExitGuidesEndpointTests.cs:44`, `Exits/GoodsExitFlowTests.cs:737-753`, `Billing/InvoiceAlertsTests.cs:301-323` | Se ajustan: la guía a crédito se emite así al confirmar; la ruta retirada da 404; la alerta se prueba por el lector, no por el cambio | BE-3 |
| Vitest | `components/billing/invoice-page.spec.ts` | Se reescribe: seis celdas sin avatar, orden, un solo resumen, historial plegado que se abre, «—» en el grupo, anulada sin saldo | FE-1 |
| Vitest | `unit/billing/invoice-timeline.spec.ts` (nuevo), `billing-source-label.spec.ts`, `components/billing/recipient-document.spec.ts`, `invoice-table-expansion.spec.ts`, `invoice-group.spec.ts`, `pending-page.spec.ts` | Eventos y número; «Valor fijado»; pies en verde | FE-1 |
| Vitest | `unit/billing/manual-line.spec.ts`, `components/billing/ManualLineDialog.spec.ts` (nuevos) | Totales en vivo, IVA del servicio, validaciones | FE-2 |
| Vitest | `components/billing/invoice-issue-dialog.spec.ts`, `invoice-issue-merge.spec.ts`, `invoice-consolidation.spec.ts`, `invoice-line-calculation.spec.ts`, `InvoiceActionHost.spec.ts`; `unit/billing/invoice-merge.spec.ts`, `billing-report-export.spec.ts`, `mocks.spec.ts` | Agregar y quitar, dónde no salen, lo digitado se conserva, qué PDF baja, «Otros servicios» | FE-2 |
| Vitest | `unit/exits/useExitActions.spec.ts`, `components/exits/ExitListTable.spec.ts`, `unit/exits/mocks.spec.ts`; `unit/rates/service-rates.spec.ts`, `components/rates/TariffForm.spec.ts`, `BulkTariffDialog.spec.ts` | Sin «Cambiar modo de pago»; los selectores no ofrecen «Otros servicios» | FE-2 |
| Vitest | Guardias `unit/guards/` | Siempre | FE-1, FE-2, I |

**Simulación obligada:** un spec nuevo que monte «Facturar» o «¿Cómo se calculó?» simula `Frontend/wms/app/features/warehouse/services/location.source.ts` (FE `9a57ffa4`).

**Filtros de cada fase**

- BE-1: `dotnet test Wms.Tests --nologo -v q --filter "FullyQualifiedName~Billing"`; `dotnet test Wms.IntegrationTests --nologo -v q --filter "FullyQualifiedName~ManualInvoiceLines|FullyQualifiedName~ServiceVat|FullyQualifiedName~InvoiceMerge|FullyQualifiedName~CancelInvoice|FullyQualifiedName~InvoiceIssue|FullyQualifiedName~InvoicePaidCash|FullyQualifiedName~InvoiceRecalculation|FullyQualifiedName~ConsolidationCharges"`.
- BE-2: `dotnet test Wms.Tests --nologo -v q`; `dotnet test Wms.IntegrationTests --nologo -v q --filter "FullyQualifiedName~ManualInvoiceLines|FullyQualifiedName~Billing.F08|FullyQualifiedName~AgreementImport|FullyQualifiedName~Weighbridge|FullyQualifiedName~Traceability"`.
- BE-3: `dotnet test Wms.Tests --nologo -v q`; `dotnet test Wms.IntegrationTests --nologo -v q --filter "FullyQualifiedName~InvoiceParties|FullyQualifiedName~InvoiceGroup|FullyQualifiedName~InvoiceAlerts|FullyQualifiedName~Exits|FullyQualifiedName~ForeignTrade"`.
- FE-1: `yarn test test/components/billing test/unit/billing test/unit/guards`.
- FE-2: `yarn test test/components/billing test/unit/billing test/components/exits test/unit/exits test/components/rates test/unit/rates test/unit/guards`.
- I: los de las cinco fases y las suites completas `Wms.IntegrationTests/Billing/`, `test/components/billing/` y `test/unit/billing/`.

---

## 7. Casos de QA

Datos inventados. Cada caso se revisa a 1440 px; los de pantalla, también a 375 px.

| ID | Criterio | Precondición | Pasos | Resultado esperado | Verificación |
| --- | --- | --- | --- | --- | --- |
| QA12-F08-001 | RQ-236 PDF | Factura de almacenamiento de un depósito de importación | Descargar PDF | «IMPORTADOR: {nombre}» bajo «FACTURAR A:» | PDF |
| QA12-F08-002 | RQ-236 exportación | Factura de un depósito de exportación | Descargar PDF | «EXPORTADOR: {nombre}» | PDF |
| QA12-F08-003 | RQ-236 varios; D24 | Factura unida con tres depósitos de dos importadores | Descargar PDF y ver el detalle | Dos nombres, por coma y sin repetir, en los dos sitios | PDF y pantalla |
| QA12-F08-004 | D5 | Factura unida con un depósito de importación y uno de exportación | Igual | Dos líneas en el PDF; los dos rótulos en la celda | PDF y pantalla |
| QA12-F08-005 | RQ-236 sin depósito | Factura de báscula | Igual | El PDF no lleva la línea; la celda dice «—» | PDF y pantalla |
| QA12-F08-006 | RQ-236 con f07 | Guía con «Uno por cada depósito», dos depósitos de importadores distintos | PDF de cada factura | Cada una nombra solo a su importador | PDF |
| QA12-F08-007 | RQ-240 fila | Grupo de contado con tres cobros en «Consolidadas» | «Descargar PDF» de la fila | N.º y destinatario del grupo, las líneas de los tres y el total; archivo `factura-{N.º}.pdf` | PDF |
| QA12-F08-008 | RQ-240 detalle | El mismo grupo | «Descargar PDF» en el detalle de cada factura | El mismo PDF | PDF |
| QA12-F08-009 | RQ-240 anulada; D27 | Grupo con todas sus facturas anuladas | Descargar | «Estado: Anulada» y todas las líneas | PDF |
| QA12-F08-010 | RQ-240 sin grupo | Factura de contado suelta | Descargar | El PDF de la factura, como hoy, con sus pagos | PDF |
| QA12-F08-011 | RQ-241 agregar; D1 | Borrador de almacenamiento | «Facturar» → «Agregar línea», «Otros servicios», 2 × 50.000, IVA 19 % | La tabla y el total suman $ 119.000; «Agregada a mano» y el servicio | Pantalla y API |
| QA12-F08-012 | D1 | La anterior, sin facturar | Cerrar «Facturar» y volver a abrir | La línea sigue; «Pendiente» del depósito subió $ 119.000 | Pantalla |
| QA12-F08-013 | RQ-241 servicio e IVA | Borrador con almacenamiento | Abrir «Agregar línea» y cambiar de servicio | Solo los servicios de la factura y «Otros servicios»; el IVA toma el del servicio y se edita | Pantalla |
| QA12-F08-014 | D39 | «Facturar» con número, detalle y un valor ajustado | Agregar y quitar una línea | Lo digitado se conserva | Pantalla |
| QA12-F08-015 | RQ-241 quitar | Borrador con una línea a mano y dos de operación | Revisar y quitar | Solo la línea a mano tiene «Quitar»; el total baja | Pantalla |
| QA12-F08-016 | D11 | Línea a mano en «Facturar» | Intentar cambiar su total | No es editable; por API, 400 con el mensaje | Pantalla y API |
| QA12-F08-017 | RQ-241 contado y grupos | Contado pagada sin número; grupo de contado | Abrir «Facturar» | Sin «Agregar línea»; por API, 400 | Pantalla y API |
| QA12-F08-018 | D3 | «Consolidar facturas» a crédito, paso 2 | Agregar una línea y facturar | La factura unida la trae | Pantalla |
| QA12-F08-019 | D3, D15 | Igual, con otra línea a mano en un cobro incluido | Volver al paso 1 y salir | La línea queda en el cobro base; la del incluido no tiene «Quitar» en el paso 2 | Pantalla |
| QA12-F08-020 | RQ-241 pestaña; D16 | Factura de montacargas con línea de «Otros servicios», facturada | Facturas y filtros | Sale solo en Montacargas; no en Báscula ni en «Consolidadas» | Pantalla |
| QA12-F08-021 | RQ-241 Cobros por servicio | La anterior | Cobros por servicio, pantalla, PDF y Excel | La línea a mano no sale | Archivos |
| QA12-F08-022 | RQ-241 semilla | Base recién migrada | Tarifas de servicios | «Otros servicios», 19 %; no sale en «Nueva tarifa» ni en la plantilla | Pantalla y Excel |
| QA12-F08-023 | RQ-241 marcas | Factura con línea a mano y una de operación sin tarifa | Detalle, «Facturar» y «¿Cómo se calculó?» | «Agregada a mano» con lápiz; «Valor fijado» | Pantalla |
| QA12-F08-024 | A/ regla 9; D13 | Factura facturada con línea a mano | Anular | La línea queda en la anulada; Pendientes no la recibe | Pantalla |
| QA12-F08-025 | D2 | La anterior | Refacturar | El borrador nuevo no la trae y se numera desde 1 | Pantalla |
| QA12-F08-026 | D2 | Factura unida con línea a mano | Anular | Los cobros vuelven separados, sin ella | Pantalla |
| QA12-F08-027 | D14 | Borrador del período abierto con línea a mano | Guardar una tarifa nueva del cliente (f07) | Los valores se recalculan; la línea a mano sigue, al final | Pantalla |
| QA12-F08-028 | D17 | Báscula a crédito con línea a mano | Báscula, historial y Trazabilidad | El total de la báscula no cambia | Pantalla |
| QA12-F08-029 | D12 | Borrador con retenciones | Agregar una línea | Las retenciones suben con la base nueva | Pantalla |
| QA12-F08-030 | D6, D23 | La factura de QA12-F08-020 | Facturación anual sin filtro y con «Otros servicios»; PDF y Excel | Un renglón más con el mismo número; el mes la cuenta una vez; con el filtro, solo esas líneas | Archivos |
| QA12-F08-031 | D19 | Factura de almacenamiento con línea a mano | Facturación por CPI | El total es el de los períodos, sin la línea a mano | Pantalla |
| QA12-F08-032 | RQ-243 escritorio | Factura a crédito larga | Abrir y desplazar | Franja arriba, contenido a la izquierda, resumen fijo a la derecha | Capturas |
| QA12-F08-033 | RQ-243 historial | Factura con seis eventos | Ver el final y hacer clic | «Historial», 6 y plegado; se abre y se cierra, también con teclado | Pantalla |
| QA12-F08-034 | RQ-243 franja | Factura a crédito | Ver la franja | Seis celdas, sin avatar, con documento en Cliente y «Facturar a» | Captura |
| QA12-F08-035 | RQ-243 celular; D35 | 375 px | Recorrer la página | Franja en dos columnas, resumen al pie de las líneas, historial al final; las tablas se desplazan de lado y la página no | Capturas |
| QA12-F08-036 | RQ-243 contado en grupo | Factura de un grupo | Abrir | Fecha y Vencimiento «—»; el pago se ve y se anula ahí | Pantalla |
| QA12-F08-037 | D34 | Temas claro y oscuro | Ver los pies de las tablas | El mismo verde de «Saldo por cobrar», legible en los dos | Capturas |
| QA12-F08-038 | D37 | Factura anulada, y otra con alerta abierta | Abrir | Tres montos y sin saldo; la franja de alerta sigue | Pantalla |
| QA12-F08-039 | D4, D40 | Guía vigente, a crédito y de contado | CE › Salidas y etapa «Salidas» | No sale «Cambiar modo de pago»; lo demás sigue | Pantalla |
| QA12-F08-040 | D40 | Salida Confirmada con guía a crédito | «Anular guía» y confirmar de contado | La guía nueva sale de contado, pagada | Pantalla |
| QA12-F08-041 | D41 | Factura con una alerta vieja «Forma de pago de la guía» | Abrir el detalle | Se lee y se cierra como hoy | Pantalla |

---

## 8. Transición de datos

- Ninguna línea existente se marca «Agregada a mano». Las que hoy dicen «Manual» pasan a decir «Valor fijado» solo por el rótulo.
- «Otros servicios» llega con la migración. No hay relleno ni conteo en staging (S9, M-205).
- Las guías cuyo modo de pago ya se cambió quedan como están, y sus alertas también.
- El reporte anual no cambia para años sin líneas a mano.

---

## 9. Fases

| Fase | Parte | Contenido | Criterio de salida | Estado |
| --- | --- | --- | --- | --- |
| BE-1 | BE | La línea a mano: modelo, migración, semilla, agregar y quitar, emitir, unir, partir, refacturar y recalcular (C12-F08-01 a 05 y `isManual` de 06; D1 a D3, D7 a D15, D21) | §6.1 del plan maestro con los filtros de BE-1; migración aplicada en local, con `Up` y `Down` probados; `has-pending-model-changes` limpio; commit y push | Cerrada (2026-12-22) |
| BE-2 | BE | Quién lee las líneas: pestañas, Pendientes, Pagos, Cobros por servicio, cobro propio, Facturación anual y plantilla (C12-F08-09; D6, D16 a D20, D22, D23) | §6.1 con los filtros de BE-2; suite completa de `Wms.Tests`; `has-pending-model-changes` limpio; commit y push | Cerrada (2026-12-22) |
| BE-3 | BE | Importador, PDF de la factura y del grupo, y retiro de «Cambiar modo de pago» (C12-F08-06 a 08 y 10; D4, D5, D24 a D27, D40, D41) | §6.1 con los filtros de BE-3; suite completa de `Wms.Tests`; `has-pending-model-changes` limpio; commit y push | Cerrada (2026-12-22) |
| FE-1 | FE | El detalle rediseñado y las marcas (D29 a D37) | §6.2; lista de revisión de `patrones-de-interfaz.md` §3; `yarn build`; commit y push | Cerrada (2026-12-22) |
| FE-2 | FE | «Facturar» con líneas a mano, qué PDF baja, Facturación anual, selectores de Tarifas y Salidas sin «Cambiar modo de pago» (D3, D4, D6, D11, D20, D28, D36, D38 a D40) | §6.2; lista de revisión en cada pantalla; `yarn build`; commit y push | Cerrada (2026-12-22) |
| I | BE, FE, docs | Trae `develop`; conecta los servicios; borra lo que quedó sin uso; corre todos los filtros y las suites de Facturación; QA12-F08-001 a 041 en el navegador, a 1440 y 375 px; informe con evidencias; se detiene para la QA del usuario; con su visto bueno, `[Unreleased]` y fusión `--no-ff` | §6.3 | Cerrada y fusionada en `develop` (2026-12-22), sin la QA previa del usuario |

**Por qué se parte así.** En el backend, BE-1 y BE-2 separan «cómo vive la línea» de «quién la lee»: la segunda toca más de veinte lecturas y conviene revisarla sola. BE-3 no depende de ellas, pero va al final para no abrir dos sesiones sobre los mismos archivos. En el frontend, FE-1 es el rediseño y FE-2, lo demás.

**Orden:** BE-1 → BE-2 → BE-3 y FE-1 → FE-2. Los dos repos corren **a la vez** cuando f07 esté en `develop`: el contrato de §3 está cerrado y ninguno espera al otro. La I empieza con las cinco cerradas.

---

## 10. Riesgos y choques

| ID | Riesgo | Qué se hace |
| --- | --- | --- |
| R1 | **f07 cambia al ejecutarse** | §1.8 antes de editar; si no cuadra, el ejecutor se detiene |
| R2 | **Una lectura que no omite la línea a mano** la pondría en Báscula | BE-2 repasa la lista de §4.1 con grep de `Service.Code` e `Items.Any`; `ManualInvoiceLinesReadsTests` cubre cada pantalla |
| R3 | El código `OTROS_SERVICIOS` ya existe en la base de destino | La migración falla antes de arrancar; hay respaldo previo. S9 impide consultarlo en staging: la sesión que despliega lo sabe |
| R4 | «Otros servicios» nombra dos cosas en la app (§1.3) | No se renombra. Si confunde al usuario en la QA, se decide aparte |
| R5 | **Una guía de una salida ya Completada** no se puede corregir desde CE: antes se cambiaba su modo de pago, y «Anular guía» exige «Confirmada» | Es consecuencia de D4. Facturación conserva sus acciones sobre la factura («Facturar», «Registrar pago», anular). El usuario lo aprobó con el aviso a la vista (2026-12-21) |
| R6 | «Facturar» abierto en dos pestañas: una agrega una línea y la otra emite con la lista vieja | `Issue` responde «Las líneas no corresponden a la factura.»; la pantalla vuelve a leer el borrador |
| R7 | En «Tarifas de servicios», «Otros servicios» también acepta un precio base, que nadie usa | Solo su IVA tiene efecto; no se cambia esa pantalla |
| R8 | **Facturación por CPI y el total de la factura no coinciden** si hay una línea a mano | D19; el usuario lo aprobó con el aviso a la vista (2026-12-21) |
| R9 | El pie verde llega a Pendientes y a Facturas, porque comparten `InvoiceOperationSection` e `InvoiceGroupBlock` | Es lo que pide AF-276 («las filas de total de las tablas»); QA12-F08-037 mira las tres pantallas |

**Choques con otros frentes**

| Frente | Qué se cruza | Regla |
| --- | --- | --- |
| f01 (en `develop`) | Anulación, partición, alertas y detalle | Se conservan sus reglas; f08 solo omite la línea a mano |
| f07 | §1.8 | f08 empieza después |
| f09 | `InvoiceActionHost`, `useExitActions` y snapshot de EF | f09 empieza después; recibe la lista de abajo |

---

## 11. Fuera de alcance

- Crear facturas a mano o más servicios (H-255).
- Editar una línea a mano: se quita y se agrega.
- Líneas a mano en contado o en grupos.
- Pagos en el PDF del grupo.
- Las acciones visibles de Facturas y Salidas (f09).
- Corregir la guía de una salida Completada (R5).
- Renombrar «Otros servicios» de «Consolidar facturas» o de Pendientes.
- Los guiones de video que mencionan «Cambiar modo de pago» (`D/videos/guiones/guiones-video-tutoriales.md:1216`, entre otros).
- Contar, corregir o rellenar datos de staging (M-205 a M-207).

## Lo que f09 recibe

- **«Descargar PDF» sigue siendo una sola acción,** con la misma clave (`downloadPdf`). `InvoiceActionHost` decide si baja el de la factura o el del grupo. f08 no agrega acciones al menú de la factura ni a la fila de «Consolidadas».
- `ActionInvoice` trae `invoiceGroup`. Un componente nuevo que lance acciones debe pasarlo.
- **«Cambiar modo de pago» ya no existe:** ni en `ExitActionKey` ni en `GuideActionKey`. Las demás acciones de Salidas no cambian.
- `isPaidCashSaleToIssue` no cambia.
- El snapshot de EF trae `AddManualInvoiceLines`: f09 genera su migración sobre ese `develop`.

---

## 12. Prompts por parte

- Backend: `planes/sprint-12/f08-detalle-factura/prompt-s12-f08-detalle-factura-backend-2026-12-21.md`.
- Frontend: `planes/sprint-12/f08-detalle-factura/prompt-s12-f08-detalle-factura-frontend-2026-12-21.md`.
- Integración: `planes/sprint-12/f08-detalle-factura/prompt-s12-f08-detalle-factura-integracion-2026-12-21.md`.

**Cómo lanzarlas:** cuando f07 esté en `develop`, una sesión con el prompt de backend («Ejecuta BE-1») y otra con el de frontend («Ejecuta FE-1»), a la vez, cada una en su repo (Opus 5.6, esfuerzo alto). Al cerrar cada fase, una sesión nueva con el mismo prompt y la fase siguiente: BE-2 y BE-3; FE-2. No se esperan entre repos. Cuando cierren las cinco, una sesión con el prompt de integración («Ejecuta la I»).

## 13. Mensajes de commit sugeridos

- BE-1: `feat(facturación): líneas agregadas a mano en el borrador y servicio «Otros servicios» (DEC-126, s12-f08, BE-1)`
- BE-2: `feat(facturación): la línea a mano no cambia pestañas ni reportes, y «Otros servicios» en Facturación anual (DEC-126, s12-f08, BE-2)`
- BE-3: `feat(facturación): importador en la factura, PDF del grupo de contado y guía sin cambio de modo de pago (DEC-126, s12-f08, BE-3)`
- FE-1: `feat(facturación): detalle de la factura con franja de datos, resumen fijo e historial plegado (DEC-126, s12-f08, FE-1)`
- FE-2: `feat(facturación): «Agregar línea» en «Facturar», PDF del grupo y salidas sin «Cambiar modo de pago» (DEC-126, s12-f08, FE-2)`
- I (código): `feat(facturación): integración de f08 (DEC-126, s12-f08, I)`
- I (docs): `docs(sprint-12): informe de QA de f08 «La factura»`
- Fusión: `Merge branch 's12/f08-detalle-factura' into develop`

## 14. Registro de ejecución

**Instrucción del usuario para esta ejecución (2026-12-21, en la sesión que orquesta):** «necesito dejar el computador encendido esta noche y que los agentes avancen solos esta mientras duermo, el plan esta escrito y las desiciones estan tomadas, solo quiero que se detengan en caso que haya una decisión a nivel de negocio». Por eso las fases van una tras otra sin esperar al usuario, y la I fusiona en `develop` con todas las compuertas en verde, incluida la suite completa de los dos repos, sin su QA previa. El usuario hace la QA después, sobre `develop`.

| Fase | Estado | Commit | Notas |
| --- | --- | --- | --- |
| BE-1 | Cerrada (2026-12-22) | BE `5237cf62`, `74df973d` | **Compuertas:** `dotnet build` 0 errores, 255 avisos antes y después; `Wms.Tests` con el filtro Billing 1.312 → 1.342 y completo 4.467 → 4.497; `Wms.IntegrationTests` con el filtro de BE-1 70 → 84; suite completa de integración 1.618 de 1.618 (sin medida previa); todas en verde. Migración `20261222045520_AddManualInvoiceLines` aplicada en `wmsdb` local, con `Up`, `Down` y `Up` otra vez; `has-pending-model-changes` limpio. **Precisiones:** (1) los límites y mensajes viven en `Wms.Domain/Billing/ManualLineMessages.cs`, porque el dominio también los usa, y la regla de estado (D8) en `Invoice.ManualLinesBlocker()`; `ManualLineRules` la envuelve y arma la lista de servicios (D9). (2) Agregar y quitar bloquean la fila de la factura (`InvoiceLock`, `FOR UPDATE`, como `EntryLogLock`): sin token de concurrencia, un doble clic dejaba el total sin una de las dos líneas. (3) La validación de los datos va antes que la búsqueda: datos inválidos sobre una factura inexistente dan 400, no 404. (4) Los servicios inactivos no se ofrecen, tampoco los de las líneas de operación. (5) `InvoiceOperationLine` suma `IsManual` desde esta fase porque `InvoiceSplitter.Plan` lo necesita; la exclusión en `AttachUnlinkedWeighbridgeLines` (D17) sigue en BE-2. (6) La descripción de la auditoría es «Línea agregada a mano: …» y «Línea agregada a mano quitada: …». **Pruebas y reloj:** entre las 00:00 y las 00:30 fallan 10 pruebas de integración que siembran el ingreso 30 minutos atrás y comparan con «hoy»; a las 00:32 pasan todas. Cinco de ellas se repitieron en una copia limpia de `develop` y fallan igual. **Para BE-2:** hasta esa fase, una línea a mano sí cambia la categoría, las pestañas, los servicios y el reporte por servicio, y «Otros servicios» entra al catálogo de la plantilla de tarifas (`AgreementImportService.LoadCatalogAsync`). **Para FE-2 y la I:** con la tasa pendiente, `manualLineServices` llega lleno (D8 no la nombra): la pantalla esconde «Agregar línea» por el bloqueo (D39). La línea del `issue-draft` no trae el código del servicio, solo `serviceName`, como dice C12-F08-03. «Refacturar» exige períodos de almacenamiento (regla anterior a f08): D13 se prueba con un borrador de almacenamiento |
| BE-2 | Cerrada (2026-12-22) | BE `a0da5175` | **Compuertas:** `dotnet build` 0 errores, 255 avisos antes y después; `Wms.Tests` completa 4.497 → 4.523; `Wms.IntegrationTests` con el filtro de BE-2 414 → 422; suite completa de integración 1.618 → 1.626; todas en verde. `has-pending-model-changes` limpio; sin migración. **Lecturas (R2).** *Omiten la línea a mano:* `InvoiceTabs` (las nueve reglas), `InvoiceLineServices` (`Of`, `LineOf`, `Split`, `ForInvoicesAsync`), `InvoiceCategoryResolver.Resolve`, el servicio de Pagos y de «Registrar pago», los dos filtros de servicio de `GET billing/invoices`, el respaldo por código de `OperationCharge` y `OperationInvoiceShare`, `AttachUnlinkedWeighbridgeLines` y el relleno de líneas de báscula. Pendientes, Consolidadas, contadores, «Consolidar facturas», Cobros por servicio y Trazabilidad se corrigen a través de esas. *La cuentan a propósito:* `ForkliftUseReader` y el cobro de la báscula, para leer la factura como consolidada (D17), y `ItemCount` de la lista general. *Sin cambio, porque buscan por período, guía o depósito y la línea a mano no los tiene:* `InvoiceServiceFilters`, `InvoiceMergeLinks`, `TruckInvoiceRules`, `InvoiceWeighingWeights`, `InvoiceOperations`, `InvoiceReferences`, `InvoiceDeposits`, `InvoiceOperationDriver`, `GetDepositBillingHandler` (D19), `VoidImpactReader`, `ReopenExitCommand` y las listas de guías y de almacenamiento. **Precisiones:** (1) §4.1 no nombraba el filtro `serviceId` de `GET billing/invoices`; cae en D16 y se aplicó. (2) `IsManual` es obligatorio en `InvoiceLineServiceKey`, `OperationChargeLine` y `OperationInvoiceLine`: quien arme una línea tiene que decir si es a mano. (3) D18: el período más antiguo se busca entre todos los de la factura, también los de otro depósito; con la misma fecha, el de menor id. La suma entra en el pendiente del depósito y en el «Total» de ese período (`PendingDepositManualLines`). (4) El reparto, el filtro y los rótulos del anual viven en `Reports/Common/BillingAnnualServices.cs`; una factura con solo líneas a mano sale solo en «Otros servicios», sin un renglón de $ 0 en Báscula. (5) Las citas de §4.1 siguen vigentes; solo cambiaron números de línea. **Quedan como estaban:** un `serviceCategory` desconocido en Facturación anual da 200 con todos los servicios, aunque el comentario del API dice 400 (`SuppressModelStateInvalidFilter`, anterior a f08; C12-F08-09 no fija ese error). El aviso de valor mínimo busca «(mínimo aplicado)» en la descripción: una línea a mano escrita con ese texto lo activaría. **Sin ver:** el PDF anual se comprobó por código 200 y firma `%PDF`, no a la vista; nada se miró en el navegador. **Para BE-3:** `InvoiceCategoryResolver.Resolve(invoice)` ya no recibe los códigos y pide `Items → Service` cargados. **Para la I:** `BillingAnnualService` coincide con el esquema de FE-2; en Pendientes › Depósitos, el período más antiguo muestra su valor más las líneas a mano |
| BE-3 | Cerrada (2026-12-22) | BE `fde620ca` | **Compuertas:** `dotnet build` 0 errores, 255 avisos antes y después; `Wms.Tests` completa 4.523 → 4.526 (13 nuevas, 10 borradas); `Wms.IntegrationTests` con el filtro de BE-3 339 → 343 (7 nuevas, 3 borradas); suite completa de integración 1.626 → 1.630; todas en verde. `has-pending-model-changes` limpio; sin migración. **Pruebas borradas (D40):** de integración, las 3 de `GuidePaymentModeChangeTests` (crédito ↔ contado de una guía de dos clientes con sus pagos y el 409 tras facturar; 409 con N.º SIIGO; 400 sin método de pago); unitarias, los 9 casos de `DispatchGuideInvoicedRuleTests` y `RevertCashCollection_RejectsAVerifiedPayment`. Las tres pruebas de §6 se ajustaron: la guía a crédito se emite así al confirmar, la ruta retirada da 404 y la alerta de antes (D41) se siembra, se lee en el detalle y se cierra al facturar. **Precisiones:** (1) se borraron además dos piezas que §4.1 no nombraba y que solo usaba el cambio de modo de pago: `DispatchGuideInvoiceDto` e `InvoicePayment.RevertCashCollection`. `ForkliftUse.ChangePaymentMode` sigue: es del montacargas. (2) Un depósito con los dos roles cuenta por su importador (regla de `DepositDocumentaryParty`). Dos terceros con el mismo nombre salen una vez. (3) Debajo de cada línea del PDF del grupo va «Tiquete …», «Guía …» o «Montacargas …» y la fecha del cobro en Colombia; sin referencia, «Cobro · fecha». (4) El total del PDF del grupo es la suma de las facturas que imprime; en un grupo anulado, la de todas las que siguen en él. **Al anular el grupo (f01), las facturas cuyo servicio no se anuló salen del grupo y vuelven a Pendientes: el PDF del grupo anulado ya no las trae**, y si ninguna se quedó, saldría sin líneas y en $ 0,00 (leído en el código, sin prueba). (5) En el nombre del archivo pasan a «-» los caracteres que Windows no admite. (6) Una factura anulada cuya línea perdió su período al refacturar (DEF-F7-007) no nombra importador: `InvoiceDeposits` ya no llega al depósito. (7) `Wms.IntegrationTests/Infrastructure/PdfText.cs`, nuevo, lee el texto de los PDF sin paquetes; el PDF anual de BE-2 ahora también se comprueba por su texto. **PDF mirados (texto e imagen, datos inventados):** factura con importador y una línea a mano, con importadores y exportador, de báscula sin depósito, de un cobro del grupo con sus pagos, grupo con una anulada, grupo anulado y Facturación anual con «Otros servicios», con y sin filtro. **Para la I:** `importers` y `exporters` llegan siempre como listas, vacías sin depósitos; el PDF del grupo trae el nombre del archivo en `Content-Disposition`. `PATCH exits/{id}/guide/payment-mode` ya da 404: hay que quitar `changePaymentMode` del frontend a la vez |
| FE-1 | Cerrada (2026-12-22) | FE `0eac9f82` | **Compuertas:** `yarn typecheck` 0 errores (sin medida previa); `yarn test test/components/billing test/unit/billing test/unit/guards` 573 → 587 pruebas, todas en verde (59 → 60 archivos); eslint de lo tocado sin errores ni avisos; `yarn build` código 0. **Precisiones:** (1) `serviceName` entra también en `invoiceItemSchema` (nulo permitido): el API ya lo enviaba y D36 lo necesita. (2) D37 y QA12-F08-038 piden que la franja de alerta siga, pero la página solo mostraba las alertas en el historial, que ahora va plegado: se monta `InvoiceAlertBanner` en el encabezado; «Ver origen» no sale ahí si lleva a la misma página (PI-09). (3) La franja va a todo el ancho, encima de las dos columnas (D29), aunque el lienzo la dibuja dentro de la izquierda. (4) El grupo no tenía fila de total: se agrega «Total del grupo» (D34) y se conserva el dato «Total» de arriba. (5) «Total pagado» pasa a la izquierda, como los demás pies: a la derecha, en el celular quedaba fuera de la vista. (6) Entre 768 y 1199 px la franja va en tres columnas; el plan no fijaba ese ancho. (7) El servicio bajo la descripción sale solo en las líneas a mano, como en el lienzo. **Lista de revisión (`patrones-de-interfaz.md` §3), a 1440 y 375 px, claro y oscuro, en el detalle, Pendientes y Facturas:** cumple 3 a 8, 13, 17 y 22 a 24; 12 cumple en Facturas; 6 bis cumple en Pagos (el historial es detalle y va de la creación a hoy); 11, página propia ya aprobada (D29 a D33); 25 no aplica, las tablas se desplazan de lado (D35, AF-279); 1, 2, 9, 10, 14 a 16, 17 bis y 18 a 21 no aplican o no cambian. **Cómo se miró:** servidor local con la sesión simulada y las fuentes de prueba cargadas desde el navegador, sin API real. «Total mercancía» en Pendientes solo se vio con un borrador inventado: con los datos de prueba ese panel no muestra una factura de varios depósitos. **Para FE-2 y la I:** hasta BE-1 y BE-3 el detalle falla contra el API real, porque `isManual`, `importers` y `exporters` son obligatorios en Zod; «Valor fijado» ya sale en «Facturar» y en «¿Cómo se calculó?» por `billingSourceTag`, y su ayuda la pone FE-2 (`InvoiceLineOriginTag` sirve para las dos marcas); `InvoiceDataSection.vue` quedó sin uso y lo borra la I, que debe confirmar entonces `app/components.d.ts` regenerado, sin `Avatar` |
| FE-2 | Cerrada (2026-12-22) | FE `fbdfd490` | **Compuertas:** `yarn typecheck` 0 → 0 errores; `yarn test` con las rutas de facturación, salidas, tarifas y guardias 968 → 1010 pruebas, todas en verde (108 → 112 archivos); suite completa 2337 → 2379, en verde (314 → 318 archivos); `yarn lint` 394 → 394 errores y 559 → 559 avisos; eslint de lo tocado sin errores ni avisos; `yarn build` código 0. **Precisiones:** (1) «Agregar línea» y «Quitar» son los eventos `add-line` y `remove-line` de `InvoiceIssueForm`, declarados como props `onAddLine` y `onRemoveLine` para esperar la respuesta: el modal no se cierra si falla, y «Quitar» muestra el error en un aviso y devuelve el foco al botón. (2) Hasta la I, los dos marcos y `downloadInvoiceGroupPdf` responden «Esta acción se conecta en la integración.» (`app/shared/http/pending-integration.ts`, el recurso de f04 y f05; M-202). Así no se finge un guardado, pero **el PDF de una factura de grupo no baja en esta rama hasta la I**. (3) En el paso 2 de «Consolidar facturas» solo se quitan las líneas a mano del cobro base; las de los demás cobros salen sin «Quitar». (4) «Facturar» queda deshabilitado mientras se quita una línea. (5) El tipo de la consulta anual se amplía en `billing-report.queries.ts` (`BillingAnnualQuery`), porque `*.source.ts` no se toca en esta fase. (6) Las pruebas de agregar y quitar van en un spec nuevo, `invoice-manual-lines.spec.ts`, y se suma `billing-annual-page.spec.ts`. (7) «Modo de pago» sigue como dato en la tabla «Guías» de la fila expandida: D4 retira la acción. **Lista de revisión (`patrones-de-interfaz.md` §3):** cumple 7 a 10, 13, 14, 16 a 18, 22 a 24; 15 cumple en «Agregar línea» (los campos son fijos); 17 bis, el IVA que toma el del servicio es D7 y D9; 1 a 6 bis, 11, 12, 19 a 21 y 25 no aplican o no cambian. **Cómo se miró:** servidor local con la sesión simulada y las fuentes de prueba cargadas desde el navegador, sin API real. A 1440 y 375 px: «Facturar» y «Agregar línea», el paso 2 de «Consolidar facturas», la Facturación anual y CE › Salidas. Solo a 1440 px: la etapa «Salidas» (en `/dev/components`, leyendo su menú) y «Nuevo modelo» de Tarifas. En oscuro solo se miraron «Facturar» y «Agregar línea», con la clase del tema puesta a mano. **Sin ver en el navegador:** «Agregar tarifa» y la tarifa por lotes (con pruebas), el cajón «¿Cómo se calculó?» con una línea a mano (con pruebas) y una fila «Otros servicios» en la Facturación anual, que los datos de prueba no traen (la consulta con ese filtro sí se comprobó). **Para la I:** conectar C12-F08-03 y C12-F08-04 en `InvoiceIssueDialog.vue` (sobre `props.invoiceId`) e `InvoiceConsolidationDialog.vue` (sobre `baseId`), y C12-F08-07 en `downloadInvoiceGroupPdf` (`invoice.queries.ts`); pasar `BillingAnnualService` a `IBillingAnnualQuery` y quitar `annualSourceQuery`; borrar `pending-integration.ts`, `ChangePaymentModeDialog.vue`, `PaymentModeSelector.vue`, `types/payment-mode.ts`, sus dos specs, `useChangeGuidePaymentModeMutation`, `changePaymentMode` (`exit.source.ts` y `exit.http.ts`), `guidePaymentModeSchema` con su tipo, su uso en `test/fixtures/exits/exit.mock.ts` y la prueba «cambia el modo de pago» de `test/unit/exits/mocks.spec.ts`. Se conserva `GuidePaymentModeChanged` (D41). El build quita `Avatar` de `app/components.d.ts`: no se incluyó en el commit |
| I | Cerrada y fusionada en `develop` (2026-12-22) | BE `04a2b38e` (solo CHANGELOG), FE `08a2fc63`; fusión: BE `14f65da1`, FE `50b169c0` | **Informe:** `planes/sprint-12/f08-detalle-factura/informe-qa-s12-f08-detalle-factura-2026-12-22.md`. **Compuertas, suites completas:** `dotnet build` 0 errores, 255 avisos; `Wms.Tests` 4.526 → 4.526; `Wms.IntegrationTests` 1.630 → 1.630; `has-pending-model-changes` limpio; `yarn test` 2.379 → 2.382 (318 → 317 archivos: 5 pruebas borradas con sus componentes y 8 nuevas); `yarn typecheck` 0; `yarn lint` 394 → 394 errores y 559 → 555 avisos; eslint de lo tocado 0; `yarn build` código 0. Migración probada en una base nueva (`Up`, `Down`, `Up`). **QA12-F08-001 a 041:** todos en PASA; 036 y 041, con observación. Sin defectos de f08. **Precisiones:** (1) 036: el pago único de una factura de grupo no se anula desde el detalle; lo impide una regla anterior (`DEC-080`) y se dejó. (2) Un valor que desborda la base no se guarda y conserva lo digitado; no se agregó un tope, porque sería una regla nueva. (3) El PDF de un grupo anulado sin facturas sale en $ 0,00 solo por API; la pantalla no lo ofrece. (4) Las líneas del CHANGELOG van en la rama, antes de la fusión, por indicación de la sesión que orquesta. **Fusión:** `--no-ff` en `develop` de los dos repos, sin la QA previa del usuario, por su instrucción del 2026-12-21. Antes de fusionar, la sesión que orquesta f08 repitió las suites completas (4.526, 1.630 y 2.382, en verde) y `yarn typecheck` (0); el árbol de `develop` es idéntico al de la rama probada. §15 aplicado como `DEC-128`. **Falta:** la QA del usuario sobre `develop` (informe, §8) |

---

## 15. Cambios propuestos a otros documentos

**Aprobados por el usuario el 2026-12-21** («Aprobar todo»). Describen la app con f08, así que la I los aplica cuando f08 se fusione en `develop`, no antes. El número de la decisión es el siguiente libre ese día.

**Aplicados el 2026-12-22,** al fusionar f08, como `DEC-128`.

**`contexto/decisiones.md`, decisión nueva al final:**

> **DEC-NNN — La factura: líneas a mano, PDF del grupo y guía sin cambio de modo de pago** (fecha de la fusión). Respuestas del usuario del 2026-12-21 al plan cerrado de f08 (`planes/sprint-12/f08-detalle-factura/plan-cerrado-s12-f08-detalle-factura-2026-12-21.md`, D1 a D6). Enmienda `DEC-019` en D-2, `DEC-098` y `DEC-121` en D12 (el modo de pago de una guía ya emitida) y precisa `DEC-109` (el reparto por servicio de Facturación anual).
> - **Líneas a mano:** se guardan en el borrador al agregarlas o quitarlas, también en el paso 2 de «Consolidar facturas» a crédito. No cambian la pestaña de la factura ni salen en Cobros por servicio. Al anular quedan en la anulada, y «Refacturar» no las trae.
> - **Facturación anual:** toda línea a mano va al servicio «Otros servicios». Facturación por CPI no la suma.
> - **Importador o exportador:** en el PDF y en el detalle; con los dos tipos, una línea por tipo.
> - **Guía:** su modo de pago se elige al emitirla y no se cambia después. Para corregirlo se anula la guía y se emite de nuevo, con la salida en «Confirmada».
> - **Fuente:** el usuario, el 2026-12-21.

**`contexto/decisiones.md:81`** (`DEC-019`, D-2), agregar al final de la línea: «Enmendada por `DEC-NNN`: desde el sprint 12, el modo de pago de una guía emitida no se cambia.»

**`contexto/decisiones.md:482`** (`DEC-098`), la última frase queda: «“Registrar pago → Otro valor” sigue con lista desplegable. (“Cambiar modo de pago” se retiró con `DEC-NNN`.)»

**`contexto/decisiones.md:847`** (`DEC-121`, D12), agregar al final: «Cambiar la forma de pago de una guía se retiró con `DEC-NNN`.»

**`contexto/contexto-negocio-wms-para-ia.md:181`**, el paréntesis queda: «(servicio `GUIA_SALIDA`, que se cobra; su modo de pago se elige al emitirla y no se cambia después)».

**`contexto/contexto-negocio-wms-para-ia.md:420`**, la línea queda: «- crear guías.»
