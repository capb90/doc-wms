# Plan cerrado — «Consolidar facturas» por destinatario

> **Fecha:** 11 de diciembre de 2026.
>
> **Estado:** **aprobado el 2026-12-11** con las respuestas del usuario a P1 y P2 (§9); ejecutado completo el 2026-12-11: BE-1 (BE `64079335`), FE-1 (FE `0f13b50`) e I (docs `55fc8cf`, `DEC-114`). Falta la QA del usuario y su aprobación para fusionar en `develop`. **§11, ajustes de la QA del usuario, aprobado el 2026-12-11** («Solucionalo»); ejecutado completo: BE-2 (BE `86df79ec`), FE-2 (FE `7b6d432`) e I-2 (docs `03ce64e`). Falta la QA del usuario y su aprobación para fusionar en `develop`:
> - P1: «Tanto en "Servicios" o "Almacenamiento" debe ser al destinatario siempre, es a nombre de quien sale la factura y realiza el pago y no siempre es igual que el cliente. Adicional que aparezca en el label del select si es un "Tercero registrado", "Conductor del vehiculo", "Persona no registrada" o "Consumidor final"».
> - P2: «Fijo, como de contado».
> - Cada fase corre en su propia sesión (Opus 5.5, esfuerzo alto), lanzada por la sesión orquestadora, que registra aquí el cierre de cada fase.
> - Las notas de cierre van en `code_workspace/.orquestacion/consolidar-por-destinatario/`, fuera de git.
>
> **Origen:** la QA local del usuario del 2026-12-11, con tres capturas, sobre la rama `ac/ajustes-demo-facturacion`, después del plan `planes/sprint-11/plan-cerrado-ajustes-qa-consolidar-facturas-2026-12-11.md` (`DEC-113`):
> - Las capturas muestran dos borradores a crédito: una báscula de la placa QRI120 y un montacargas de la placa QRI223. Los dos tienen como destinatario «Consumidor Final».
> - El usuario: «Tengo dos servicios que estan como destinatario consumidor Final, pero al consolidar facturas en modalidad servicios, no aparece en clientes, no deberia ser clientes sino el destinatario, tanto en "De contado" o "A creadito" deberia ser Destinatario».
> - La primera versión de este plan (docs `baec49b`) proponía el destinatario solo en Otros servicios. Con P1, el destinatario manda siempre, también en Almacenamiento.
>
> **Base:** BE `0ca6f3a9`, FE `1de777c` y docs `baec49b`. Los dos repos de código están limpios, en la rama `ac/ajustes-demo-facturacion`. El API (5281) y el frontend (3000) siguen corriendo.
>
> **Rama:** la misma, `ac/ajustes-demo-facturacion`. La fusión de toda la rama en `develop` sigue esperando la aprobación del usuario.
>
> **Backend:**
> - cambia la regla de qué se une (D4);
> - C-CF-01 suma un campo (D6).
>
> **Migración:** ninguna.
>
> **Rutas:** `B/` = `Backend/wms-api/`, `F/` = `Frontend/wms/`, `D/` = `docs/`, `FB/` = `F/app/features/billing/`.

## 1. Estado actual (con su fuente)

| Qué | Hoy | Fuente |
| --- | --- | --- |
| «Cliente» en Otros servicios a crédito | Lista los clientes del conjunto `customers[]` de cada borrador (C-CF-01), con 2 o más borradores. No mira el destinatario | `FB/utils/consolidation.ts:116-131`; `FB/components/ConsolidationChargesStep.vue:335-346` |
| «Cliente» en Almacenamiento | El cliente del depósito (`deposits[].customerId`), y después «Depósito». Cada depósito es una factura (D5 de `DEC-112`) | `consolidation.ts:77-108`; `ConsolidationChargesStep.vue:209-262` |
| De dónde sale `customers[]` | Los clientes de los vínculos del cobro (el `ServiceRecord` de su depósito o de su documento) y el cliente del depósito. Si no hay ninguno, el cliente registrado al que se factura | `B/Wms.Application/Billing/Common/Services/InvoiceMerge.cs:190-216` |
| **El caso del usuario** | En C-CF-01, Otros servicios a crédito: la báscula QRI120, sin tiquete ni depósito, y el montacargas QRI223, del depósito 2026BA00018, que no tiene cliente. Los dos tienen `billTo` «Consumidor Final» (`FinalConsumer`, NIT 222222222222) y `customers` vacío. Por eso no salen en «Cliente»: «Ningún cliente con 2 o más borradores a crédito.» | Lectura de C-CF-01 en local, 2026-12-11 |
| La regla del backend al unir | Un borrador se une a la base solo si sus `customers[]` se cruzan («mismo cliente», `DEC-109` D1 a D8). Con los dos conjuntos vacíos, no se cruzan: el API respondería «El cobro … es de otro cliente.» | `InvoiceMerge.cs:76-91` (`RejectReason`), `:405` (al facturar, C-ADF-02) y `:260` (las candidatas, C-ADF-01) |
| «Facturar a» en Otros servicios de contado | Ya agrupa por destinatario: la clave es el cliente registrado, o el documento si no está registrado; «Consumidor final» es uno solo. Solo se llama distinto | `consolidation.ts:137-187` (`billToKey`, `cashRecipientOptions`); `ConsolidationChargesStep.vue:296-313` |
| El destinatario en el backend | `Invoice.CustomerId` (registrado) o `Invoice.UnregisteredRecipient` (nombre, tipo y número de documento). «Consumidor Final» es un no registrado con el NIT 222222222222. En `InvoiceRecipientRefDto`, `kind` es `Registered`, `Unregistered`, `FinalConsumer` o `Pending` | `B/Wms.Domain/Entities/Billing/Invoice.cs:39,98`; `InvoiceRecipient.cs:42-49`; `InvoiceRecipientKinds.cs` |
| «Conductor del vehículo» | Se guarda como persona no registrada; `kind` no lo distingue. «Facturar» lo reconoce con el conductor de la operación (báscula, salida de la guía o uso del montacargas) | `F/app/types/app-recipient-picker.ts:4-7`; `B/…/InvoiceOperationDriver.cs` |
| El destinatario de un período | `Invoice.CreateForPeriod` siempre recibe un `customerId`: el período nace con un tercero registrado | `Invoice.cs:258-275`; `StorageBillingService.cs:545` |
| El aviso de D15 en «Facturar» | Almacenamiento: «El depósito {N.º} tiene n cobros más a crédito.» Otros servicios a crédito: «{cliente} tiene n más a crédito de otros servicios.» Los dos cuentan con las candidatas de C-ADF-01 | `FB/utils/consolidation-notice.ts:90-140` |
| El paso 2 a crédito | Monta `InvoiceIssueForm`, y el destinatario se puede cambiar: en Almacenamiento como en «Facturar» de almacenamiento, y en Otros servicios con las tarjetas (D6 y D9 de `DEC-112`). En el paso 2 de contado va fijo, con candado y «Cambiar en el paso 1» | `DEC-112` D6, D8 y D9; `InvoiceGroupIssueForm.vue` |

## 2. Decisiones

### El paso 1: «Destinatario» en las tres variantes

**D1 — La clave del destinatario** es la que ya usa contado (`billToKey`):
- el tercero registrado, por su `customerId`;
- si no está registrado, el documento normalizado, sin espacios y en mayúsculas;
- «Consumidor final» es uno solo.

Un cobro sin destinatario (`Pending`) no tiene clave y no sale (D9).

**D2 — Otros servicios a crédito: «Cliente» pasa a «Destinatario».**
- **Las opciones** son los destinatarios con 2 o más borradores a crédito.
- **Cada opción** lleva el nombre, el tipo (D6), el documento y la cantidad. El buscador busca por nombre y por documento.
- **Los textos:**
  - la ayuda: «Los destinatarios con 2 o más borradores a crédito.»;
  - sin opciones: «Ningún destinatario con 2 o más borradores a crédito.»;
  - sin resultados al buscar: «Ningún destinatario con ese nombre o documento.».
- **El estado:** a crédito se usa `recipientKey`, como de contado, y no `customerId`. Cambiar de forma de pago sigue limpiando el destinatario y lo marcado.

**D3 — Almacenamiento: «Cliente» pasa a «Destinatario», y después «Depósito».**
- **«Destinatario»:** los destinatarios con algún depósito que tenga 2 o más borradores a crédito suyos. Cada opción lleva el tipo (D6), el documento y «n depósitos».
- **«Depósito»:** los depósitos de ese destinatario con 2 o más borradores a crédito suyos, cada uno con «{N.º} · {documento}» y «n cobros». Conserva el buscador por N.º y por documento.
- **La tabla:** los borradores de ese depósito **y** de ese destinatario.
- **Lo que no cambia:** cada depósito sigue siendo una factura, y un período por factura (D5 de `DEC-112`). La regla del período y «También del depósito …» tampoco cambian.

**D4 — Otros servicios de contado: «Facturar a» pasa a «Destinatario».** Cambian el rótulo y la ayuda, y cada opción suma el tipo (D6). La lógica no cambia.

### El backend

**D5 — Se une solo con el mismo destinatario (P1).**
- En la regla de unir, «mismo cliente» se reemplaza por «mismo destinatario», con la clave de D1 calculada en el backend: `CustomerId`, o el número de documento de `UnregisteredRecipient` normalizado.
- **Vale en los dos lugares que usan la regla:**
  - al facturar con cobros incluidos (C-ADF-02, `IssueInvoice` con `includeInvoiceIds`);
  - en las candidatas (C-ADF-01).
- **Vale para Almacenamiento y para Otros servicios.**
- **El destinatario de la base** es aquel a cuyo nombre sale la factura: en C-ADF-02, el `recipient` del request si viene (hoy `IssueInvoice` valida la unión antes de asignarlo); si no, el del borrador. En C-ADF-01, el del borrador.
- **El mensaje del 400:** «El cobro {referencia} es de otro destinatario.».
- **Las demás reglas no cambian:**
  - solo borradores a crédito sin N.º, sin pagos, sin grupo y que no sean refacturación;
  - contado y crédito no se mezclan;
  - un período por depósito;
  - la tasa pendiente bloquea.
- **`customers[]` de C-CF-01 sigue igual.** El frontend deja de usarlo para agrupar.

**D6 — El tipo del destinatario, en la etiqueta del select (P1).**
- **Cada opción** de «Destinatario» (D2, D3 y D4), y el valor elegido, muestra el tipo junto al nombre:
  - «Tercero registrado»: `Registered`;
  - «Consumidor final»: `FinalConsumer`, o el NIT 222222222222;
  - «Conductor del vehículo»: una persona no registrada que es el conductor de la operación del cobro;
  - «Persona no registrada»: las demás.
- **C-CF-01 suma `billToIsDriver`,** un campo booleano por fila. Es verdadero si el destinatario es una persona no registrada con el mismo documento que el conductor de la operación (`InvoiceOperationDriver`: la báscula, la salida de la guía o el uso del montacargas). Se carga por lote, sin consultas N+1. Almacenamiento no tiene conductor.
- **Una persona con varios cobros** sale como «Conductor del vehículo» si es el conductor de alguno de ellos.

### El paso 2 y el aviso

**D7 — En el paso 2 a crédito, el destinatario va fijo (P2).**
- Va con candado y «Cambiar en el paso 1», como en el paso 2 de contado, en Almacenamiento y en Otros servicios.
- La factura sale a nombre del destinatario elegido en el paso 1, que es el de la base, con el tipo de documento y el plazo de pago de la base.

**D8 — El aviso de D15 en «Facturar» cuenta por destinatario.**
- **Almacenamiento:** «El depósito {N.º} tiene n cobros más a crédito.» cuenta solo los del mismo destinatario.
- **Otros servicios a crédito:** «{destinatario} tiene n más a crédito de otros servicios.».
- Con D5, las candidatas de C-ADF-01 ya vienen por destinatario.
- **La precarga** lleva `recipientKey`, el depósito si aplica y los cobros marcados.
- El aviso de contado no cambia.

**D9 — Un cobro sin destinatario (`Pending`) no sale en la consolidación,** como ya pasa de contado. Los períodos siempre tienen uno. En la base local no hay borradores a crédito sin destinatario.

## 3. Contratos

- **C-CF-01, cambio aditivo:** `billToIsDriver` (booleano) en cada fila (D6).
- **C-ADF-01 y C-ADF-02** no cambian de forma. Cambian la regla de qué se une (D5) y el mensaje del 400.
- **Sin migración.**

## 4. Archivos

| Fase | Archivos (principales) |
| --- | --- |
| BE-1 | **Cambian:**<br>• `B/Wms.Application/Billing/Common/Services/InvoiceMerge.cs`: `InvoiceMergeRules.RejectReason` y su mensaje, `InvoiceMergeLink` con la clave del destinatario, las candidatas y la validación al facturar (D5)<br>• `B/Wms.Application/Billing/Queries/GetConsolidationCharges/` y, si hace falta, `InvoiceOperationDriver.cs` (D6)<br>**Pruebas:** `B/Wms.Tests/Billing/InvoiceMergeRulesTests.cs`, `B/Wms.IntegrationTests/Billing/InvoiceMergeTests.cs` y `ConsolidationChargesTests.cs` |
| FE-1 | **Cambian:**<br>• `FB/contracts/consolidation.ts` (D6)<br>• `FB/utils/consolidation.ts` y `FB/composables/useConsolidationState.ts` (D1 a D4 y D6)<br>• `FB/components/ConsolidationChargesStep.vue` (D2 a D4 y D6)<br>• `FB/utils/consolidation-notice.ts` y su composable (D8)<br>• `FB/components/InvoiceConsolidationDialog.vue` e `InvoiceIssueForm.vue` (D7)<br>• la fuente simulada de C-CF-01 y de C-ADF-01 y 02<br>**Specs:** `invoice-consolidation.spec.ts`, `test/unit/billing/consolidation.spec.ts`, `invoice-issue-consolidate-notice.spec.ts`, `invoice-issue-merge.spec.ts` y las del aviso |
| I | **Documentos:**<br>• `D/contexto/decisiones.md` (`DEC-114`, con sus enmiendas a `DEC-109`, `DEC-112` y `DEC-113`)<br>• `D/contexto/estado.md`<br>• el informe `D/planes/sprint-11/informe-qa-consolidar-por-destinatario-2026-12-11.md`, con sus evidencias en `D/planes/sprint-11/evidencias-consolidar-por-destinatario/` |

## 5. Fases

| Fase | Qué | Depende de | Cierre |
| --- | --- | --- | --- |
| BE-1 | D5 y D6 (C-CF-01) | — | **Cerrada el 2026-12-11** (BE `64079335`) |
| FE-1 | D1 a D4 y D6 a D9 | — (en paralelo con BE-1) | **Cerrada el 2026-12-11** (FE `0f13b50`) |
| I | • Compuertas completas del BE y del FE<br>• reiniciar el API (5281) con BE-1<br>• QA-CD-01 a 10 en el navegador<br>• documentos<br>• deja corriendo el API (5281) y el frontend (3000) | BE-1 y FE-1 | **Cerrada el 2026-12-11, salvo la fusión** (docs `55fc8cf`, `DEC-114`; sin cambios de código) |

- **BE-1 y FE-1 corren a la vez,** porque tocan repos distintos. FE-1 programa contra el contrato de este plan y lo prueba con la fuente simulada.
- **Las pruebas:** cada fase corre solo las de lo que toca, el lint, `yarn typecheck` y `dotnet build`. La suite completa va en la fase I.

## 6. QA (local, navegador)

Los datos se preparan solo con la app o con el API, nunca con SQL.

| Caso | Qué se verifica |
| --- | --- |
| QA-CD-01 | **Consumidor final a crédito (D2, D5 y D6):** en Otros servicios a crédito, «Destinatario» ofrece «Consumidor Final», con su tipo y «2», para QRI120 y QRI223. Se marcan los dos, se pasa al paso 2 y se factura una sola factura. Va al final, porque consume los datos |
| QA-CD-02 | **Un tercero registrado (D2 y D6):** sale con «Tercero registrado», su nombre y su documento. El buscador encuentra por nombre y por documento |
| QA-CD-03 | **El conductor (D6):** un cobro cuyo destinatario es el conductor del vehículo sale como «Conductor del vehículo», y una persona que no lo es, como «Persona no registrada». Si en local no hay datos, se preparan con la app |
| QA-CD-04 | **Almacenamiento (D3):** «Destinatario», luego «Depósito», y la tabla trae solo los borradores de ese depósito y de ese destinatario. Consolidar un depósito sigue funcionando, con un período por factura |
| QA-CD-05 | **De contado (D4):** el rótulo dice «Destinatario», cada opción trae su tipo, y las opciones y la tabla no cambian |
| QA-CD-06 | **El paso 2 a crédito (D7):** en Almacenamiento y en Otros servicios, el destinatario va fijo, con candado y «Cambiar en el paso 1» |
| QA-CD-07 | **El aviso (D8):** «Facturar» de QRI120 muestra «Consumidor Final tiene 1 más a crédito de otros servicios.» y abre la consolidación con el destinatario y los dos cobros marcados. El aviso de Almacenamiento cuenta solo los del mismo destinatario |
| QA-CD-08 | **El backend (D5):** un borrador de otro destinatario incluido a mano en C-ADF-02 da 400 con «El cobro … es de otro destinatario.». Uno del mismo destinatario pero de otro cliente se une |
| QA-CD-09 | **C-CF-01 (D6):** `billToIsDriver` viene en cada fila, verdadero solo para el conductor de la operación |
| QA-CD-10 | **Regresión** de `DEC-113`: los avisos al pie, los filtros en la columna, la «X», el popover y el resumen |

## 7. Riesgos

- **Unir por destinatario junta cobros de distintos clientes** si se facturan al mismo destinatario. Es lo que pide el usuario (P1). Con «Consumidor final», puede juntar cobros de personas distintas en una sola factura, como ya pasa de contado.
- **Almacenamiento cambia de filtro.** Un depósito cuyos cobros van a destinatarios distintos se consolida por partes: una factura por destinatario.
- **Un borrador sin destinatario** no sale en la consolidación (D9). Hoy no hay ninguno.
- **`billToIsDriver` cuesta una consulta por lote más** en C-CF-01, por la báscula, la guía y el montacargas.

## 8. Fuera de este plan

- Juntar varios depósitos del mismo destinatario en una factura de Almacenamiento: sigue un depósito por factura (D3).
- La observación 11 del informe de «Consolidar facturas» y las observaciones de `DEC-113`.

## 9. Preguntas para el usuario

- **P1 (D3 a D6), respondida el 2026-12-11:** el destinatario siempre, en Otros servicios y en Almacenamiento, y su tipo en la etiqueta del select.
- **P2 (D7), respondida el 2026-12-11:** fijo, como de contado.

## 10. Cierres de las fases

Cada fase registra aquí, al cerrar, lo que fijó y sus desvíos.

### BE-1 — cerrada el 2026-12-11 (BE `64079335`)

- **La clave del destinatario** (`InvoiceRecipientKey`, en `InvoiceMerge.cs`):
  - `customer:{id}` para el tercero registrado;
  - `document:{DOCUMENTO}` para el no registrado, sin espacios y en mayúsculas; «Consumidor Final» queda en una sola clave;
  - `null` sin destinatario.
  - Se lee en `InvoiceMergeLinks.LoadAsync`, sin consultas por factura. No se expone en el API.
- **La regla de unir** pasa a «mismo destinatario» en C-ADF-01 y en C-ADF-02.
  - En C-ADF-02, la base es el `recipient` del request si viene (`InvoiceRecipientKey.ForRequest`; `LoadValidatedAsync` recibe `issuedRecipientKey`); si no, el borrador.
  - El 400: «El cobro {referencia} es de otro destinatario.» (`InvoiceMergeRules.OtherRecipient`).
  - `customers[]` no cambia.
- **`billToIsDriver` en C-CF-01,** al nivel de la fila, siempre presente. Es verdadero solo para un no registrado, que no es «Consumidor Final», fuera de un período, con el documento del conductor de la operación. El conductor se carga por lote con `InvoiceOperationDriver.ForInvoicesAsync`.
- **Desvíos:**
  - `ForInvoiceAsync`, la versión de una factura de «Facturar», llama a la versión por lote, para que la regla quede en un solo lugar;
  - `ForRequest` en lugar de una sobrecarga de `Of`, que era ambigua con `null`.
- **Lo que eligió, por conservador:**
  - una base sin destinatario no tiene candidatas y rechaza todo incluido;
  - `billToIsDriver` mira un solo conductor por factura, el que precarga «Facturar»;
  - solo cuenta el número del documento, no su tipo.
- **Pruebas:**
  - `Wms.Tests`: 3859 de 3859;
  - `InvoiceMergeTests` y `ConsolidationChargesTests`: 29 de 29;
  - las de `IssueInvoice` y del conductor: 32 de 32;
  - `dotnet build` sin advertencias nuevas;
  - sin migración.

### FE-1 — cerrada el 2026-12-11 (FE `0f13b50`)

- **«Destinatario» en las tres variantes,** agrupado con `billToKey`:
  - `consolidationRecipientOptions` y `consolidationRecipientRows` reemplazan a las funciones de contado y de crédito por cliente;
  - en Almacenamiento, `storageRecipientOptions`, `storageDepositOptions(rows, recipientKey)` y `storageDepositRows(rows, depósito, recipientKey)`;
  - el estado y la precarga usan `recipientKey`; salen `customerId` y `useConsolidationCustomerTerm`.
- **El tipo:** `RECIPIENT_MODE_LABELS` pasó a `app/types/app-recipient-picker.ts` y lo comparten el picker y la consolidación.
  - Cada opción y el valor dicen «{nombre} · {tipo}», con el tipo en texto pequeño atenuado.
  - El documento va debajo, y la cantidad, en el `Tag`.
- **El paso 2 a crédito:** el destinatario va fijo, con `InvoiceIssueFixedRecipient.vue`, que comparte con el de contado (sin cambios a la vista).
  - Al facturar envía `recipient: null`.
  - «Facturar» de una sola factura no cambia.
- **El aviso:** cuenta con C-CF-01 por la clave del borrador y precarga `recipientKey`.
- **`data-testid`:** `consolidation-customer*` pasa a `consolidation-recipient*`. Hay nuevos: `consolidation-recipient-type`, `consolidation-recipient-option-type` y `invoice-issue-fixed-*`.
- **Desvíos:**
  1. El nombre del consumidor final es «Consumidor Final», también de contado, como lo trae el API.
  2. La ayuda de contado: «Los destinatarios con 2 o más cobros pagados sin N.º SIIGO. Los de pago parcial no salen hasta que se paguen completos.».
  3. La ayuda de Almacenamiento: «Los destinatarios con un depósito de 2 o más borradores a crédito.». Sale la ayuda dinámica «NIT · Plazo de pago».
  4. El paso 2 a crédito muestra también el plazo: «{documento} · {tipo} · Paga a d días · Cambiar en el paso 1».
  5. El nombre del paso 2 es el de la base, porque la factura sale a su nombre.
  6. El aviso de Almacenamiento cuenta con C-CF-01 (el depósito y el mismo destinatario) y no con C-ADF-01, para que cuadre con lo que abre el enlace.
  7. En el simulado, el período del 2026BA00012 va a otro tercero: las specs de Almacenamiento lo pasan a Cliente A, y una spec nueva comprueba que sin eso no se juntan.
- **Lo que eligió:** un depósito con cobros de dos destinatarios sale una vez por cada uno con 2 o más.
- **Pruebas:**
  - `yarn typecheck`: 0;
  - ESLint de los 22 archivos tocados: 0;
  - `test/components/billing`, `test/unit/billing` y `test/unit/guards`: 452 de 452;
  - `AppRecipientPicker.spec.ts`: 8 de 8.
- **Mientras el API (5281) no corra con BE-1,** la consolidación local no carga, porque el esquema exige `billToIsDriver`.

### I — cerrada el 2026-12-11, salvo la fusión (docs `55fc8cf`)

- **Sin cambios de código.** El backend sigue en `64079335` y el frontend en `0f13b50`.
- **Compuertas, antes y después:**

  | Compuerta | Antes | Después |
  | --- | --- | --- |
  | `dotnet build` | 0 errores | 0 errores (70 avisos, ninguno de BE-1) |
  | `Wms.Tests` | 3849 | 3859 de 3859 |
  | `Wms.IntegrationTests` | 1294 | 1299 de 1299 |
  | `yarn test` | 1815 | 1830 de 1830 |
  | `yarn typecheck` | 0 | 0 |
  | lint | 44 errores, 144 avisos | sin cambio; los 22 archivos de FE-1 dan 0 |
  | `yarn build` | exit 0 | exit 0 |

- **QA-CD-01 a 10 pasan,** a 1440×900; 08 y 09 se probaron por el API. **Sin defectos:** la última ficha sigue siendo `DEF-F11-042`.
- **QRI120 y QRI223 quedan sin facturar** para la QA del usuario.
  - Se facturaron, con datos creados por el API, `QA-CD-01` (dos borradores nuevos de «Consumidor Final»), `QA-CD-04` (2026BA00001 con su período) y `QA-CD-08`.
  - Quedan además dos terceros registrados con 2 borradores a crédito, un «Conductor del vehículo» (Conductor Prueba QA) y una «Persona no registrada».
- **Documentos:** `DEC-114`, con sus marcas en `DEC-109`, `DEC-112` y `DEC-113`; PI-32; `estado.md`; y el informe `informe-qa-consolidar-por-destinatario-2026-12-11.md`, con 29 evidencias.
- **Observaciones para el usuario** (informe, §4):
  - **El riesgo de §7:** 2026BA00001, 0002, 0003 y 0015 facturan el período a un tercero distinto de su cliente. Su próximo período no se juntará con los cobros a nombre del cliente.
  - El documento se escribe «Doc. 4040401» en el paso 1 y «CC 4040401» en el paso 2.
  - La báscula sin tiquete (QRI120) sale con «—» en «Referencia». Ya pasaba antes.
  - Con un solo depósito, «Depósito» no se elige solo.
- **Servidores:** el API en 5281 (PID 41096, BE `64079335`) y el frontend en 3000 (PID 6407, FE `0f13b50`).

## 11. Ajustes de la QA del usuario (2026-12-11)

> **Aprobación:** el usuario pidió los dos ajustes con «Solucionalo», sobre dos observaciones del informe de la fase I.
>
> **Base:** BE `64079335`, FE `0f13b50` y docs `6d17fae`, en la misma rama, `ac/ajustes-demo-facturacion`.
>
> **Migración:** ninguna.

### Lo que se ajusta

**D10 — El documento del destinatario se escribe igual en todas partes.**
- **Hoy:**
  - en el paso 1, «Conductor Prueba QA» sale con «Doc. 4040401», y en el paso 2, con «CC 4040401»;
  - un tercero registrado sale siempre con «NIT», aunque su documento sea otro.
- **La causa:** `InvoiceRecipientRefDto` (`billTo` de C-CF-01 y el destinatario de las listas de Pendientes, de los grupos, del detalle de la factura y de los cobros por pagar) trae el número pero no el tipo. El frontend (`recipientDocumentLabel`) cae en «Doc.» para una persona y en «NIT» para un tercero.
- **El ajuste:** `InvoiceRecipientRefDto` suma `idType`, nulo si no se conoce (cambio aditivo):
  - el `IdType` del tercero, si es registrado;
  - el de `UnregisteredRecipient`, si no lo es;
  - `Nit` para «Consumidor Final»;
  - nulo sin destinatario.
- **En el frontend:** todo lugar que muestra el documento de un `InvoiceRecipientRefDto` pasa su `idType` a `recipientDocumentLabel` y `recipientDocumentText`. Quedan, por ejemplo, «CC 4040401» y «NIT 900000001», con la abreviatura de `IDENTIFICATION_TYPE_SHORT`.
- **El rótulo de respaldo** («NIT» o «Doc.») queda solo para cuando el tipo no se conoce.
- **El nombre del valor** sigue el del API para los otros DTO con tipo de documento: el nombre del enum `IdentificationType`, como `InvoiceIssueDriverDto.IdType`.

**D11 — La báscula sin tiquete muestra su placa en «Referencia».**
- **Hoy:** QRI120 sale con «—» en «Referencia» del paso 1 de «Consolidar facturas». La báscula sin tiquete no tiene `reference`, y su placa viene en `referenceDetail`. A crédito no hay columna «Detalle» que la muestre.
- **El ajuste**, en el frontend:
  - si una fila de Báscula o de Guía no trae `reference` y sí trae placa en `referenceDetail`, la celda «Referencia» muestra la placa con `VehiclePlateTag`, como el montacargas;
  - en las variantes con «Detalle» (Almacenamiento y contado), la placa no se repite en «Detalle», que queda en «—»;
  - la etiqueta accesible de la casilla de la fila (`rowLabel`) usa también la placa;
  - el filtro «Referencia» ya busca en `referenceDetail`: no cambia.
- **Revisa también** si otro lugar de «Consolidar facturas» o de «Facturar» muestra «—» por la misma causa: el aviso, el encabezado o las líneas del paso 2.

### Fases

| Fase | Qué | Depende de | Cierre |
| --- | --- | --- | --- |
| BE-2 | D10 en el backend: `idType` en `InvoiceRecipientRefDto`, en todos los lugares que lo arman (`InvoiceTabs`, `InvoiceGroupReader`, `GetInvoiceByIdHandler`, `GetPayableInvoicesQuery` y los que haya) | — | **Cerrada el 2026-12-11** (BE `86df79ec`) |
| FE-2 | • D10 en el frontend: el esquema `invoiceRecipientRefSchema` con `idType` opcional y nulo, y su uso donde se muestra el documento<br>• D11 | — (en paralelo con BE-2) | **Cerrada el 2026-12-11** (FE `7b6d432`) |
| I-2 | • Compuertas completas<br>• reiniciar el API (5281)<br>• QA-CD-11 y 12 y la regresión de QA-CD-01 a 07 en el navegador<br>• la enmienda de `DEC-114`<br>• el informe | BE-2 y FE-2 | **Cerrada el 2026-12-11, salvo la fusión** (docs `03ce64e`; sin cambios de código) |

### QA

| Caso | Qué se verifica |
| --- | --- |
| QA-CD-11 | **El documento (D10):** «Conductor Prueba QA» sale «CC 4040401» en el paso 1 y en el paso 2. Un tercero registrado sale con su tipo real. «Consumidor Final» sigue sin documento en la opción. Lo mismo en la fila expandida de Pendientes y en un grupo |
| QA-CD-12 | **La placa (D11):** QRI120 muestra su placa en «Referencia» del paso 1, a crédito. En Almacenamiento y en contado, la placa de una báscula sin tiquete no se repite en «Detalle» |

### Cierres de §11

**BE-2 — cerrada el 2026-12-11 (BE `86df79ec`)**
- `InvoiceRecipientRefDto(…, string? IdType = null)`. La regla está en `InvoiceRecipientKinds.IdTypeOf`:
  - el tipo del tercero o de la persona;
  - `Nit` para «Consumidor Final»;
  - nulo sin destinatario.
- **Se llena en:** `InvoiceTabs`, `InvoiceGroupReader`, `GetInvoiceByIdHandler` y `GetPayableInvoicesQuery`, sin consultas nuevas por fila.
- **Llega a:** C-CF-01, Pendientes, `merge-candidates`, las pestañas de Facturas, el detalle de la factura, los grupos y los cobros por pagar. Ningún lugar queda nulo, salvo sin destinatario.
- **Pruebas:**
  - unitarias, 68 de 68;
  - integración de las 8 clases que usan el DTO, 64 de 64 en tres corridas;
  - una primera corrida dio 63 de 64, con una falla que no se repitió ni se identificó. I-2 la vigila en la suite completa.

**FE-2 — cerrada el 2026-12-11 (FE `7b6d432`)**
- **D10:** el esquema acepta `idType`, que puede faltar o venir nulo. Lo usan:
  - las opciones de «Destinatario»;
  - los dos pasos 2;
  - «Facturar a» de Pendientes y el panel de otros servicios;
  - los borradores de almacenamiento, antes con «NIT» fijo;
  - el grupo y «Agregar pago»;
  - la tabla y la página de la factura.

  Donde ya se leía el tipo del detalle, ese va primero.
- **D11:** la placa de una báscula o guía sin tiquete va en «Referencia» y en la etiqueta de la casilla. «Detalle» queda en «—».
- **Desvío:** el origen de las líneas incluidas del paso 2 (`mergeCandidateReference`) decía «Báscula · fecha». Ahora dice «QRI120 · fecha». `IssueIncludedCharge` suma `referenceDetail`, opcional.
- **Observación:** el valor elegido de «Destinatario» sigue sin el documento, por el diseño de FE-1. El documento va en cada opción.
- **Pruebas:**
  - `yarn typecheck`: 0;
  - ESLint de los 22 archivos: limpio;
  - specs de facturación: 478 de 478.

**I-2 — cerrada el 2026-12-11, salvo la fusión (docs `03ce64e`)**
- **Sin cambios de código.**
- **El API de 5281:** reiniciado en BE `86df79ec` (PID 46221). El frontend de 3000 sigue en FE `7b6d432` (PID 6407).
- **Compuertas, antes y después:**

  | Compuerta | Antes | Después |
  | --- | --- | --- |
  | `dotnet build` | 0 errores (70 avisos) | sin cambio |
  | `Wms.Tests` | 3859 | 3868 de 3868 |
  | `Wms.IntegrationTests` | 1299 | 1299 de 1299 |
  | `yarn test` | 1830 en 266 | 1848 de 1848 en 268 |
  | `yarn typecheck` | 0 | 0 |
  | lint | 44 errores, 144 avisos | sin cambio; los archivos de FE-2 dan 0 |
  | `yarn build` | exit 0 | exit 0 |

  La prueba intermitente de BE-2 no volvió a fallar, en la suite completa ni en dos corridas más.
- **QA:** QA-CD-11, QA-CD-12 y la regresión de QA-CD-01 a 07 pasan. **Sin defectos.** QRI120 y QRI223 siguen sin facturar.
- **Documentos:** D10 y D11 en `DEC-114`; §8 del informe; `estado.md`.
- **Observaciones:**
  - en `wmsdb` ningún tercero registrado tiene otro tipo que NIT;
  - QRI120 siempre es la base, así que su placa en el origen de las líneas solo la cubren las specs;
  - la tarjeta de QRI120 en Pendientes sigue con «—» como título, fuera de D11.

### D12 — La placa en el título de la tarjeta de Pendientes (2026-12-11)

- **El pedido:** el usuario respondió «Si, ponla» a la observación 3 de I-2: la tarjeta de QRI120, una báscula sin tiquete, sale en Pendientes con «—» como título.
- **El ajuste**, solo en el frontend:
  - en Pendientes, la tarjeta y el detalle de un cobro de Báscula o de Guía sin tiquete usan la placa (`referenceDetail` o su equivalente) como título, con `VehiclePlateTag` donde ya se usa para las placas;
  - «Tiquete» sigue en «—»;
  - se revisan los demás lugares de Pendientes y de Facturas con el mismo «—» por la misma causa.
- **La fase:** FE-3, con QA en el navegador en la misma sesión (QA-CD-13) y pruebas acotadas. La suite completa va en la fase I del plan siguiente.
- **FE-3 — cerrada el 2026-12-11 (FE `201e14b`).**
  - `pendingPlateReference` (`pending-queues.ts`) da la placa de una báscula o guía sin tiquete. La usan el título de la tarjeta de Pendientes (`OtherServicesPendingTab.vue`) y el del panel (`OtherServicePanel.vue`), con `VehiclePlateTag`. «Tiquete» sigue en «—».
  - **Desvío:** la línea de debajo del panel ya no repite la placa, por la regla de D11.
  - **Revisados sin cambio:**
    - Facturas ya mostraba la placa en su columna;
    - Consolidadas no muestra ni la placa ni «—», y mostrarla exigiría tocar el backend;
    - el bloque del grupo lleva la placa en «Detalle».
  - **Pruebas:** specs 22 de 22, con un caso de QRI120; `typecheck` 0; lint de los 5 archivos, limpio. La suite completa va en la fase I del plan siguiente.
  - **QA-CD-13 pasa,** a 1440×900. Las capturas están en `evidencias-consolidar-por-destinatario/qa-cd-13-*.png`. QRI120 y QRI223 siguen sin facturar.
