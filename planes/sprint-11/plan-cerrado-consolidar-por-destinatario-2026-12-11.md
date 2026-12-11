# Plan cerrado — «Consolidar facturas» de otros servicios por destinatario

> **Fecha:** 11 de diciembre de 2026.
>
> **Estado:** **propuesto el 2026-12-11; espera la aprobación del usuario y sus respuestas a P1 y P2 (§9).**
> - Cada fase correrá en su propia sesión (Opus 5.5, esfuerzo alto), lanzada por la sesión orquestadora, que registrará aquí el cierre de cada fase.
> - Las notas de cierre irán en `code_workspace/.orquestacion/consolidar-por-destinatario/`, fuera de git.
>
> **Origen:** la QA local del usuario del 2026-12-11, con tres capturas, sobre la rama `ac/ajustes-demo-facturacion`, después del plan `planes/sprint-11/plan-cerrado-ajustes-qa-consolidar-facturas-2026-12-11.md` (`DEC-113`):
> - Las capturas muestran dos borradores a crédito: una báscula de la placa QRI120 y un montacargas de la placa QRI223. Los dos tienen como destinatario «Consumidor Final».
> - El usuario: «Tengo dos servicios que estan como destinatario consumidor Final, pero al consolidar facturas en modalidad servicios, no aparece en clientes, no deberia ser clientes sino el destinatario, tanto en "De contado" o "A creadito" deberia ser Destinatario».
>
> **Base:** BE `0ca6f3a9`, FE `1de777c` y docs `4acd164`. Los dos repos de código están limpios, en la rama `ac/ajustes-demo-facturacion`. El API (5281) y el frontend (3000) siguen corriendo.
>
> **Rama:** la misma, `ac/ajustes-demo-facturacion`. La fusión de toda la rama en `develop` sigue esperando la aprobación del usuario.
>
> **Backend:** cambia la regla de qué se une (D3). **Contratos:** sin cambios de forma. **Migración:** ninguna.
>
> **Rutas:** `B/` = `Backend/wms-api/`, `F/` = `Frontend/wms/`, `D/` = `docs/`, `FB/` = `F/app/features/billing/`.

## 1. Estado actual (con su fuente)

| Qué | Hoy | Fuente |
| --- | --- | --- |
| «Cliente» en Otros servicios a crédito | Lista los clientes del conjunto `customers[]` de cada borrador (C-CF-01), con 2 o más borradores. No mira el destinatario | `FB/utils/consolidation.ts:116-131`; `FB/components/ConsolidationChargesStep.vue:335-346` |
| De dónde sale `customers[]` | Los clientes de los vínculos del cobro (el `ServiceRecord` de su depósito o de su documento) y el cliente del depósito. Si no hay ninguno, el cliente registrado al que se factura | `B/Wms.Application/Billing/Common/Services/InvoiceMerge.cs:190-216` |
| **El caso del usuario** | En C-CF-01, Otros servicios a crédito: la báscula QRI120, sin tiquete ni depósito, y el montacargas QRI223, del depósito 2026BA00018, que no tiene cliente. Los dos tienen `billTo` «Consumidor Final» (`FinalConsumer`, NIT 222222222222) y `customers` vacío. Por eso no salen en «Cliente»: «Ningún cliente con 2 o más borradores a crédito.» | Lectura de C-CF-01 en local, 2026-12-11 |
| La regla del backend al unir | Un borrador se une a la base solo si sus `customers[]` se cruzan («mismo cliente», `DEC-109` D1 a D8). Con los dos conjuntos vacíos, no se cruzan: el API respondería «El cobro … es de otro cliente.» aunque el frontend los dejara marcar | `InvoiceMerge.cs:76-91` (`RejectReason`), `:405` (al facturar) y `:260` (las candidatas, C-ADF-01) |
| «Facturar a» en Otros servicios de contado | Ya agrupa por destinatario: la clave es el cliente registrado, o el documento si no está registrado; «Consumidor final» es uno solo. Solo se llama distinto | `consolidation.ts:137-187` (`billToKey`, `cashRecipientOptions`); `ConsolidationChargesStep.vue:296-313` |
| El destinatario en el backend | `Invoice.CustomerId` (registrado) o `Invoice.UnregisteredRecipient` (nombre, tipo y número de documento). «Consumidor Final» es un no registrado con el NIT 222222222222 | `B/Wms.Domain/Entities/Billing/Invoice.cs:39,98`; `InvoiceRecipient.cs:42-49` |
| El aviso de D15 en «Facturar» de un borrador a crédito | «{cliente} tiene n más a crédito de otros servicios.» Cuenta las candidatas de C-ADF-01 y elige un cliente de `customers[]`. Para QRI120 y QRI223 no sale | `FB/utils/consolidation-notice.ts:104-140` |
| El paso 2 a crédito de Otros servicios | Monta `InvoiceIssueForm`, y el destinatario se puede cambiar con las tarjetas de «Facturar» (D9 de `DEC-112`). En el paso 2 de contado, el destinatario va fijo, con candado y «Cambiar en el paso 1» | `DEC-112` D8 y D9; `InvoiceGroupIssueForm.vue` |
| Almacenamiento | «Cliente» es el cliente del depósito, y cada depósito es una factura (D5 de `DEC-112`). El usuario habla solo de «modalidad servicios» | `consolidation.ts:77-108` |

## 2. Decisiones

**D1 — En Otros servicios a crédito, «Cliente» pasa a «Destinatario».**
- **Las opciones** son los destinatarios (`billTo` de C-CF-01) con 2 o más borradores a crédito. Se usa la misma clave de contado (`billToKey`):
  - el cliente registrado;
  - si no está registrado, el documento normalizado;
  - «Consumidor final» es uno solo.
- **Cada opción** lleva el nombre, el documento y la cantidad, y el buscador busca por nombre y por documento, como «Facturar a» de contado.
- **Los textos:**
  - el rótulo «Destinatario»;
  - la ayuda «Los destinatarios con 2 o más borradores a crédito.»;
  - sin opciones, «Ningún destinatario con 2 o más borradores a crédito.»;
  - sin resultados al buscar, «Ningún destinatario con ese nombre o documento.».
- **El estado:** a crédito se usa `recipientKey`, como de contado, y no `customerId`. Cambiar de forma de pago sigue limpiando el destinatario y lo marcado.
- **No cambian:** la tabla «Borradores a crédito», sus filtros en la columna (también «Depósito») y el marcado de D4 de `DEC-112`.

**D2 — En Otros servicios de contado, «Facturar a» pasa a «Destinatario».** Cambian solo el rótulo y la ayuda; la lógica no cambia.

**D3 — El backend une por cliente o por destinatario (P1).**
- Un borrador a crédito se une a la base si es del mismo cliente, como hoy, **o** del mismo destinatario.
- **La clave del destinatario** es la de D1, calculada en el backend: `CustomerId` si es registrado; si no, el número de documento de `UnregisteredRecipient` normalizado (sin espacios, en mayúsculas). «Consumidor Final» cae en una sola clave por su NIT. Un borrador sin destinatario no tiene clave.
- **Vale en los dos lugares que usan la regla:** al facturar con cobros incluidos (`IssueInvoice` con `includeInvoiceIds`) y en las candidatas (C-ADF-01).
- **El mensaje,** si no es ni del mismo cliente ni del mismo destinatario: «El cobro {referencia} no es del mismo cliente ni del mismo destinatario.».
- **Almacenamiento no cambia en la práctica:** sus cobros son del mismo depósito y, por eso, del mismo cliente.
- **Las demás reglas no cambian:** solo borradores a crédito sin N.º, sin pagos, sin grupo y que no sean refacturación; contado y crédito no se mezclan; un período por depósito; y la tasa pendiente bloquea.

**D4 — El destinatario en el paso 2 a crédito de Otros servicios (P2).** Opción A, recomendada:
- va fijo, con candado y «Cambiar en el paso 1», como en el paso 2 de contado;
- la factura sale a nombre del destinatario elegido en el paso 1, que es el de la base;
- el tipo de documento y el plazo de pago son los de la base.

**D5 — El aviso de D15 en «Facturar» de un borrador a crédito de otros servicios cuenta por destinatario.**
- Se calcula con las filas de C-CF-01 y la clave de D1, como el aviso de contado.
- **El texto:** «{destinatario} tiene n más a crédito de otros servicios.», con el enlace «Consolidar en una factura».
- **La precarga** lleva `recipientKey` y los cobros marcados.
- El aviso de Almacenamiento no cambia.

**D6 — Almacenamiento no cambia:** «Cliente» sigue siendo el cliente del depósito.

**D7 — Un borrador sin destinatario no sale en Otros servicios a crédito,** como ya pasa de contado. En la base local no hay ninguno: todos los borradores a crédito de otros servicios tienen destinatario.

## 3. Contratos

- **C-CF-01, C-ADF-01 y C-ADF-02** (`IssueInvoice` con `includeInvoiceIds`) no cambian de forma. Cambia la regla de qué se une (D3) y el mensaje del 400.
- **Sin migración.**

## 4. Archivos

| Fase | Archivos (principales) |
| --- | --- |
| BE-1 | **Cambian:**<br>• `B/Wms.Application/Billing/Common/Services/InvoiceMerge.cs`: `InvoiceMergeRules.RejectReason`, el mensaje, `InvoiceMergeLink` con la clave del destinatario, y las candidatas y la validación al facturar<br>**Pruebas:** `B/Wms.Tests/…/InvoiceMergeRulesTests.cs` y `B/Wms.IntegrationTests/Billing/InvoiceMergeTests.cs` y `ConsolidationChargesTests.cs` |
| FE-1 | **Cambian:**<br>• `FB/utils/consolidation.ts` (D1)<br>• `FB/composables/useConsolidationState.ts` (D1)<br>• `FB/components/ConsolidationChargesStep.vue` (D1 y D2)<br>• `FB/utils/consolidation-notice.ts` y su composable (D5)<br>• `FB/components/InvoiceConsolidationDialog.vue` e `InvoiceIssueForm.vue` (D4, según P2)<br>**Specs:** `invoice-consolidation.spec.ts`, `test/unit/billing/consolidation.spec.ts`, `invoice-issue-consolidate-notice.spec.ts` y las del aviso |
| I | **Documentos:**<br>• `D/contexto/decisiones.md` (`DEC-114`, con sus enmiendas a `DEC-109`, `DEC-112` y `DEC-113`)<br>• `D/contexto/estado.md`<br>• el informe `D/planes/sprint-11/informe-qa-consolidar-por-destinatario-2026-12-11.md`, con sus evidencias |

## 5. Fases

| Fase | Qué | Depende de | Cierre |
| --- | --- | --- | --- |
| BE-1 | D3 | — | Pendiente |
| FE-1 | D1, D2, D4, D5 y D7 | — (en paralelo con BE-1) | Pendiente |
| I | • Compuertas completas del BE y del FE<br>• reiniciar el API (5281) con BE-1<br>• QA-CD-01 a 08 en el navegador<br>• documentos<br>• deja corriendo el API (5281) y el frontend (3000) | BE-1 y FE-1 | Pendiente |

- **BE-1 y FE-1 corren a la vez,** porque tocan repos distintos. FE-1 programa contra la regla nueva y la prueba con la fuente simulada.
- **Las pruebas:** cada fase corre solo las de lo que toca, el lint, `yarn typecheck` y `dotnet build`. La suite completa va en la fase I.

## 6. QA (local, navegador)

Los datos se preparan solo con la app o con el API, nunca con SQL.

| Caso | Qué se verifica |
| --- | --- |
| QA-CD-01 | **Consumidor final a crédito (D1 y D3):** en Otros servicios a crédito, «Destinatario» ofrece «Consumidor Final · 2», con QRI120 y QRI223. Se marcan los dos, se pasa al paso 2 y se factura una sola factura. Va al final, porque consume los datos |
| QA-CD-02 | **Un destinatario registrado (D1):** un cliente registrado con 2 o más borradores a crédito sale con su nombre y documento. El buscador encuentra por nombre y por documento |
| QA-CD-03 | **De contado (D2):** el rótulo dice «Destinatario», y las opciones y la tabla no cambian |
| QA-CD-04 | **El paso 2 a crédito (D4):** el destinatario sigue P2 |
| QA-CD-05 | **El aviso (D5):** «Facturar» de QRI120 muestra «Consumidor Final tiene 1 más a crédito de otros servicios.» y abre la consolidación con el destinatario y los dos cobros marcados |
| QA-CD-06 | **El backend (D3):** un borrador de otro cliente y de otro destinatario incluido a mano en `IssueInvoice` da 400 con el mensaje nuevo. Uno del mismo destinatario pero de otro cliente se une |
| QA-CD-07 | **Almacenamiento (D6):** «Cliente» y «Depósito» como antes, y consolidar un depósito sigue funcionando |
| QA-CD-08 | **Regresión** de `DEC-113`: los avisos al pie, los filtros en la columna, la «X», el popover y el resumen |

## 7. Riesgos

- **Unir por destinatario junta cobros de distintos clientes** si se facturan al mismo destinatario. Es lo que pide el usuario. Con «Consumidor final», puede juntar cobros de personas distintas en una sola factura, como ya pasa de contado.
- **El backend queda más permisivo que la pantalla:** acepta también «mismo cliente, otro destinatario», que el paso 1 ya no ofrece. Solo se llega ahí con el API. Si se quiere estricto, ver P1, opción B.
- **Un borrador sin destinatario** deja de verse en Otros servicios a crédito (D7). Hoy no hay ninguno.

## 8. Fuera de este plan

- Almacenamiento (D6).
- La observación 11 del informe de «Consolidar facturas» y las observaciones de `DEC-113`.

## 9. Preguntas para el usuario

- **P1 (D3), la regla del backend:**
  - **Opción A, recomendada:** se une si es del mismo cliente **o** del mismo destinatario. No cambia ningún contrato y Almacenamiento sigue igual.
  - **Opción B:** en Otros servicios, solo por destinatario; en Almacenamiento, solo por cliente. Es más estricta, pero el frontend tiene que decirle al API qué opción es, con un campo nuevo en C-ADF-02.
- **P2 (D4), el destinatario en el paso 2 a crédito:**
  - **Opción A, recomendada:** fijo, con candado y «Cambiar en el paso 1», como de contado.
  - **Opción B:** se puede cambiar, como hoy.

## 10. Cierres de las fases

Cada fase registra aquí, al cerrar, lo que fijó y sus desvíos.
