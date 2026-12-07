# Plan cerrado — Método de pago en tarjetas y «Facturar» para la de contado pagada

> **Fecha:** 7 de diciembre de 2026. **Estado:** Aprobado el 2026-12-07 («Apruebo, arranca BE-1»). En ejecución: BE-1 cerrada el 2026-12-07 (BE `4ea50ad3`, rama `ac/metodo-pago-y-facturar-contado`). FE-1 cerrada el 2026-12-07 (FE `4178bdd`, en un worktree del scratchpad: el checkout principal del frontend tiene un `nuxt dev` en 3000 y el `yarn install` pendiente de D7 de la compuerta de tipos). I (QA y suite completa) cerrada el 2026-12-07. **Fusionado en `develop`** el 2026-12-07 con el «sí» del usuario («Sí, fusiona»): BE `a50a8a61`, FE `fee11c3`.
> **Origen:** pedidos del usuario del 2026-12-07:
> 1. En el formulario de cobro compartido (Báscula, montacargas, guía de salida), el **método de pago** se elige con tarjetas del mismo estilo que «¿A quién se le cobra?».
> 2. En `/billing`, la factura de contado ya pagada (p. ej. de báscula) solo ofrece «Asignar N.º SIIGO». Toda factura, pagada o no, debe pasar por la revisión de Facturación y permitir cambiar el destinatario, porque en ese momento se factura.
>
> **Respuestas del usuario (2026-12-07):**
> - P1: las tarjetas van **solo en el cobro** (`AppChargeForm`). «Registrar pago → Otro valor» y «Cambiar modo de pago» siguen con lista desplegable.
> - P2: en la de contado pagada, **los valores de las líneas quedan fijos**: se ven, no se editan.
> - P3: **siguen fuera** de la revisión las que no van a SIIGO: en $0 (entrada duplicada, tiquete por convenio) y montacargas «No aplica factura».
>
> **Base:** BE `develop` `fc061dbc`; FE `develop` `d2b4f42`; docs `main` `28a93b0`.
> **Migración:** ninguna.
> **Rutas:** `B/` = `Backend/wms-api/`, `F/` = `Frontend/wms/`, `D/` = `docs/`.
> **Cambia:** D5 y D27 de `D/planes/sprint-11/f08-operacion-facturas/plan-cerrado-f2-f08-ajustes-ronda-2-2026-12-01.md` (el botón de la fila «Pagada sin N.º SIIGO» era «Asignar N.º SIIGO») y PI-19 de F08 en lo que toca a la de contado.

## 1. Estado actual (con su fuente)

- El método de pago del cobro es un `Select` (`F/app/components/app/AppChargeForm.vue:180-189`). «¿A quién se le cobra?» son tarjetas con `RadioButton` en `fieldset`, a dos columnas y a una en ≤ 480 px (`F/app/components/app/AppRecipientPicker.vue`, plantilla y estilos `.app-recipient-picker__option*`).
- La de contado nace Borrador y pasa a Pagada al registrar el cobro, sin `ApprovedAt` ni N.º SIIGO (`B/Wms.Domain/Entities/Billing/Invoice.cs:564-584`).
- En «Otros servicios por facturar» esa factura sale con motivo `PaidWithoutNumber` y acción `AssignNumber` (`B/Wms.Application/Billing/Common/Services/PendingQueues.cs:62-73`; `PendingCoverage.cs:76-78`). El botón del panel abre «Asignar N.º SIIGO» (`F/app/features/billing/components/OtherServicePanel.vue:39,102`; `utils/pending-reason.ts:53-54`). En el menú ⋮ de la factura aparece la misma acción (`utils/invoice-action-rules.ts:58-59`).
- «Facturar» (precarga C-F08-07 y envío C-F08-08) solo acepta Borrador: `GetInvoiceIssueDraftHandler.cs:34-35`, `IssueInvoiceHandler.cs:38-39`, `Invoice.Issue` (`Invoice.cs:451-453`). El cambio de destinatario suelto también exige Borrador (`UpdateInvoiceRecipientHandler.cs:23-24`).
- La de contado sin aprobar se reconoce por `ApprovedAt` nulo: lo usan el regreso a Borrador sin pagos (D47, `Invoice.cs:617-621`) y el bloqueo de anular el último pago con número (D48, `Invoice.cs:884-890`; FE `invoice-action-rules.ts:127-136`).

## 2. Decisiones

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D1 | En `AppChargeForm`, «Método de pago» pasa de `Select` a un grupo de tarjetas con `RadioButton`, con el aspecto de «¿A quién se le cobra?»: `fieldset` con `legend` «Método de pago», «Efectivo» y «Transferencia» a dos columnas (una en ≤ 480 px), la elegida con borde y fondo de realce. Sigue visible solo con «Pago inmediato» y conserva `defaultPaymentMethod`. «Modo de pago» (`SelectButton`) no cambia | Pedido 1; P1 |
| D2 | El estilo de tarjeta se saca a un componente común, `F/app/components/app/AppOptionCards.vue` (opciones, `v-model`, `legend`, `name`, `disabled`, ids con prefijo), y lo usan `AppRecipientPicker` y `AppChargeForm`. El marcado y los estilos de las tarjetas del destinatario quedan iguales a los de hoy | D1; evita dos copias del mismo CSS |
| D3 | «Registrar pago → Otro valor» (`InvoicePaymentDialog`) y «Cambiar modo de pago» (`ChangePaymentModeDialog`) no cambian | P1 |
| D4 | **De contado por facturar:** factura fiscal, sin N.º SIIGO, sin `ApprovedAt`, en Pagada o Pago parcial. Es la que hoy sale como `PaidWithoutNumber` (la regla `IsToNumber` más `ApprovedAt` nulo). Las de $0 y montacargas «No aplica» quedan fuera, como hoy | Pedido 2; P3 |
| D5 | La de contado por facturar se factura con **«Facturar»**, el mismo diálogo de los borradores. En Pendientes su fila sigue con el motivo «Pagada sin N.º SIIGO», pero su botón pasa a «Facturar» (`action: Issue`). En el menú ⋮ de la factura sale «Asignar N.º SIIGO» para ella y entra «Facturar». «Corregir N.º SIIGO» sigue igual para las que ya tienen número | Pedido 2; cambia D5 y D27 de la ronda 2 de F08 |
| D6 | En «Facturar» de una de contado se editan: destinatario («¿A quién se factura?», con las mismas tarjetas que el borrador, DEC-097), N.º SIIGO (obligatorio), fecha de la factura (entre la creación y hoy, D15 de F08), detalle y observaciones. Las líneas se ven con sus valores, sin edición. No hay retenciones (no son de almacenamiento). Un aviso de una línea arriba de las líneas: «Factura de contado ya pagada: los valores no se modifican». El botón dice «Facturar {total}» | Pedido 2; P2 |
| D7 | Al facturar una de contado no cambian el estado, los pagos, los totales ni el vencimiento, y `ApprovedAt` sigue nulo: así D47 y D48 se mantienen sin tocar. La factura sale de Pendientes porque ya tiene N.º SIIGO. La auditoría registra «Facturar», como en el borrador | D4; `Invoice.cs:617-621, 884-890` |
| D8 | El backend extiende C-F08-07 y C-F08-08 en lugar de crear endpoints: <br>• la precarga acepta Borrador o de contado por facturar y suma `isPaidCashSale: bool` al DTO;<br>• el envío, con una de contado, exige las líneas sin cambios y sin retenciones (400 «Las líneas de una factura de contado ya pagada no se modifican.»), exige el número y aplica destinatario (`InvoiceRecipientAssigner`, la misma regla de C-F07-06), número, fecha, observaciones y detalle con un método de dominio nuevo, `Invoice.IssuePaidCashSale(...)`, que no aprueba. Cualquier otro estado responde el 400 de hoy, con texto nuevo: «Solo se facturan borradores o facturas de contado sin N.º SIIGO.» | D5 a D7 |
| D9 | La acción `AssignNumber` y el diálogo «Asignar N.º SIIGO» quedan en el código, sin uso desde Pendientes ni desde el menú para la de contado, y siguen sirviendo a `PATCH` de número (C-F08) por compatibilidad. No se borran en este plan | Alcance mínimo |

## 3. Archivos

**Backend (BE-1):**
- `B/Wms.Domain/Entities/Billing/Invoice.cs`: `IsPaidCashSaleToIssue` (regla D4) e `IssuePaidCashSale(...)` (D7, con las validaciones de número, fecha, notas y detalle de `Issue`).
- `B/Wms.Application/Billing/Common/Services/PendingQueues.cs`: `ActionFor` devuelve `Issue` para todos los motivos; se actualiza el comentario de D27.
- `B/Wms.Application/Billing/Common/Services/InvoiceIssueMessages.cs`: textos de D8.
- `B/Wms.Application/Billing/Queries/GetInvoiceIssueDraft/GetInvoiceIssueDraftHandler.cs` y `InvoiceIssueDraftDto.cs`: D8 (precarga e `isPaidCashSale`).
- `B/Wms.Application/Billing/Commands/IssueInvoice/IssueInvoiceHandler.cs`: rama de contado (D8); la guarda de la tasa (D22) se mantiene.
- Pruebas: `B/Wms.Tests/Domain/Billing/` (regla D4 e `IssuePaidCashSale`: estado, `ApprovedAt`, totales y pagos intactos, número obligatorio, fecha fuera de rango), `B/Wms.Tests/Billing/Services/PendingQueuesTests.cs` (`ActionFor`), `B/Wms.IntegrationTests/Billing/F08/` (precarga y envío de una báscula de contado con cambio a persona no registrada; líneas cambiadas → 400; Aprobada → 400; la fila sale de Pendientes).

**Frontend (FE-1, depende de BE-1):**
- `F/app/components/app/AppOptionCards.vue` (nuevo, D2) y `F/app/components/app/AppRecipientPicker.vue` (lo usa).
- `F/app/components/app/AppChargeForm.vue` (D1).
- `F/app/features/billing/contracts/invoice-issue.ts` y su simulado (`isPaidCashSale`).
- `F/app/features/billing/components/InvoiceIssueDialog.vue` (D6: aviso, líneas con `disabled`, número obligatorio).
- `F/app/features/billing/utils/invoice-action-rules.ts` (D5: `issue` también para la de contado por facturar; `assignNumber` no para ella). Necesita `approvedAt` en `InvoiceForRules` (ya está en `InvoiceDetail`).
- `F/app/features/billing/utils/pending-reason.ts` y `components/OtherServicePanel.vue` (botón «Facturar» siempre).
- Pruebas: `test/unit/components/AppChargeForm.spec.ts`, `AppRecipientPicker.spec.ts`, `AppOptionCards.spec.ts` (nuevo), `test/unit/billing/invoice-action-rules.spec.ts`, `pending-reason.spec.ts`, `test/components/billing/invoice-issue-dialog.spec.ts`, y los guardas de simulados si cambia el contrato.

**Docs (I):** este plan, `D/planes/README.md`, `D/contexto/decisiones.md` (`DEC-098`), `D/contexto/estado.md`.

## 4. Fases

| Fase | Qué | Criterio de salida |
| --- | --- | --- |
| BE-1 | D4, D7, D8 y `ActionFor` | `dotnet build` sin errores; `Wms.Tests` y `Wms.IntegrationTests` en verde (pruebas acotadas a Billing durante la fase, suite completa en I); `has-pending-model-changes` limpio. **Cerrada** el 2026-12-07 (BE `4ea50ad3`): Billing en `Wms.Tests` 928 en verde, en `Wms.IntegrationTests` 343 en verde (2 nuevas en `InvoicePaidCashIssueTests`); modelo sin cambios. Además de lo listado, `AssignCustomer` y `AssignUnregisteredRecipient` aceptan la de contado por facturar (D6); las validaciones de número, fecha, notas y detalle de `Issue` pasan a `ValidateIssueData`, compartida con `IssuePaidCashSale` |
| FE-1 | D1, D2, D5, D6 | Specs y lint de lo tocado en verde; `yarn typecheck` sin errores. **Cerrada** el 2026-12-07 (FE `4178bdd`): `test/unit/billing`, `test/unit/components` y `test/components` en verde (29 + 92 archivos; 241 y 458 pruebas, con `AppOptionCards.spec.ts` nueva y dos casos nuevos de «Facturar» de contado); `yarn typecheck` 0 → 0; `eslint` de los 15 archivos tocados sin errores ni avisos. `OtherServicePanel.vue` no cambió: su botón ya sigue a `action`, que el backend manda siempre `Issue`. El resumen de «Facturar» de contado suma «Pagado» y toma el saldo del detalle (C-F08-06), porque la vista previa no conoce los pagos |
| I | QA local en navegador, suite completa, docs y fusión | Casos de §5 en PASA; `yarn build`, `yarn test`, `yarn lint` (igual o menos errores), `dotnet test` completo; fusión `--no-ff` a `develop` con tu aprobación. **QA y suite cerradas** el 2026-12-07, en local sobre `wmsdb` (API 5297 y frontend 3018 de la rama). QA-MPFC-01 a 07 **PASA**; evidencias en `evidencias-metodo-pago-y-facturar-contado/`:<br>• 01: cobro de Báscula de QAC101 con «Transferencia» (tiquete 2026T00032); la factura sale en Pendientes con `PaidWithoutNumber`, `BankTransfer` y `Issue`;<br>• 02: tarjetas en el montacargas y en la guía 2026SM00016; una columna a 375 px sin desborde; con «Pendiente por facturar» no salen (ambos cancelados sin cobrar);<br>• 03: fila «Pagada sin N.º SIIGO» con «Facturar»; el diálogo muestra el aviso, la línea sin edición, sin plazo ni vencimiento, «Pagado» − $29.750 y saldo $0;<br>• 04: a persona no registrada de prueba, con N.º SIIGO `QA-MPFC-0001`: por API queda Pagada, `approvedAt` nulo, mismo pago por transferencia y el nuevo destinatario; sale de Pendientes;<br>• 05: en «Facturas», el menú ⋮ de 2026T00031 ofrece «Facturar» y no «Asignar N.º SIIGO»; el de `QA-MPFC-0001`, «Corregir N.º SIIGO» y no «Facturar»;<br>• 06: el borrador a crédito 2026S00005 abre «Facturar» como antes (plazo 30 días, vencimiento, línea editable, sin aviso); cancelado sin facturar;<br>• 07: por API, ninguna de las 33 filas de Pendientes vale $0, y ninguna factura en $0 (incluida «No aplica» 2026T00025) entra a la cola.<br>Riesgo de D2: las tarjetas del destinatario revisadas en tema oscuro (`riesgo-d2-tarjetas-destinatario-oscuro.png`).<br>Suite: BE `dotnet build` sin errores, `Wms.Tests` 3518 y `Wms.IntegrationTests` 1192 en verde. FE `yarn test` 226 archivos y 1447 pruebas en verde; `yarn typecheck` 0 errores; `yarn build` correcto; `yarn lint` 207 problemas (57 errores, 150 avisos), igual que `develop` `d2b4f42` |

**Ramas:** `ac/metodo-pago-y-facturar-contado` desde `develop`, en BE y FE (como el plan de destinatarios). Commit al cerrar cada fase y push de la rama. La fusión en `develop` espera tu QA.

## 5. QA (local, navegador)

| Caso | Pasos | Esperado |
| --- | --- | --- |
| QA-MPFC-01 | Cobro de Báscula con «Pago inmediato» | «Método de pago» en dos tarjetas con el estilo de «¿A quién se le cobra?»; «Efectivo» marcada; al elegir «Transferencia» el cobro se guarda con ese método |
| QA-MPFC-02 | Cobro del montacargas y de la guía de salida; ventana de 375 px | Mismas tarjetas; una columna en móvil; con «Pendiente por facturar» no aparecen |
| QA-MPFC-03 | `/billing` → «Otros servicios»: báscula de contado pagada | Motivo «Pagada sin N.º SIIGO» y botón «Facturar»; abre «Facturar» con el aviso de D6 y las líneas sin edición |
| QA-MPFC-04 | En QA-MPFC-03, cambiar el destinatario a persona no registrada, poner N.º SIIGO y facturar | La factura queda Pagada, con el nuevo destinatario y el número, mismos pagos y total; sale de Pendientes |
| QA-MPFC-05 | Menú ⋮ de una de contado sin número en «Facturas» | Ofrece «Facturar», no «Asignar N.º SIIGO»; con número, «Corregir N.º SIIGO» |
| QA-MPFC-06 | Borrador a crédito de báscula | «Facturar» igual que hoy: líneas editables, aprueba con vencimiento |
| QA-MPFC-07 | Cobro en $0 y montacargas «No aplica» | No entran a Pendientes, como hoy |

## 6. Riesgos

- **Cambiar el destinatario de una ya pagada:** el recibo impreso en Báscula conserva el destinatario original; la factura SIIGO sale con el nuevo. Es lo que pide el usuario (en Facturación se factura).
- **`AppRecipientPicker` refactorizado (D2):** sus pruebas y las de «Facturar» y la guía cubren las tarjetas; se comparan capturas antes y después en claro y oscuro.
- **Simulados del frontend:** el campo nuevo del contrato rompe los guardas si no se actualiza el simulado; va en FE-1.
