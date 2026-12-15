# Plan cerrado — «¿Cómo se calculó?» en las líneas de almacenamiento de «Facturar»

> **Fecha:** 15 de diciembre de 2026.
>
> **Estado:** **aprobado por el usuario el 2026-12-15, con P1 = no recalcular** («Sí, apruebo»). El usuario eligió antes la opción A (detalle completo, con migración). **Ejecutado completo el 2026-12-15** (BE `cdd8a948`, FE `c8746a6`, docs `c1effe1`, `DEC-117`): las tres fases están cerradas (§5 y §10). La migración está aplicada solo en la base local. **Fusionado en `develop` y desplegado en staging el 2026-12-15 como `v1.0.0-rc.3`**, con la aprobación del usuario y la migración (§12 y §13).
>
> **Origen:** el pedido del usuario del 2026-12-15: «en el modal de facturar en `/billing?tab=storage` para almacenamiento, en las líneas aparece una columna de "Método de cálculo", necesito que se agregue un botón con el icono de ayuda y abra un modal o drawer con la información de la fórmula que se utilizó y si es posible el cálculo que se aplicó». Ante las dos opciones (A: guardar el detalle al calcular, con migración; B: armarlo con lo que el período ya guarda), respondió «Opción A».
>
> **Base:** BE `develop` `37e120ee`; FE `develop` `c608380`; docs `main` `62fb4db`.
>
> **Rama:** `ac/detalle-calculo-almacenamiento`, en el BE y en el FE, desde `develop`. Pasa a `develop` solo con la QA del usuario.
>
> **Backend:** sí. Una columna nueva en `invoice_items` y un bloque nuevo en C-F08-07.
>
> **Migración:** una, aditiva (`AddInvoiceItemCalculationDetail`), con `dotnet ef` y solo en local.
>
> **Ejecución:** cada fase en su propia sesión (Opus 5.5, esfuerzo alto), lanzada por la sesión orquestadora, que registra aquí el cierre de cada fase. Las notas de cierre van en `code_workspace/.orquestacion/detalle-calculo-almacenamiento/`, fuera de git.
>
> **Rutas:** `B/` = `Backend/wms-api/`, `BA/` = `B/Wms.Application/`, `F/` = `Frontend/wms/`, `FB/` = `F/app/features/billing/`, `D/` = `docs/`.

## 1. Estado actual (con su fuente)

- **La columna «Método cálculo»** (`FB/components/InvoiceIssueLinesTable.vue:69-80`) muestra solo la fuente de la tarifa (`InvoiceItem.Source`): «Acuerdo (nivel 1)», «Tarifa del servicio (nivel 2)», «Precio base (nivel 3)», «Valor mínimo» o «Manual» (`FB/utils/billing-source-label.ts`). Las líneas de los cobros unidos llevan «—».
- **La línea del borrador** (C-F08-07, `GET billing/invoices/{id}/issue-draft`; `BA/Billing/Queries/GetInvoiceIssueDraft/GetInvoiceIssueDraftHandler.cs:82-87`, `InvoiceIssueDraftDto.cs:55-66`) trae id, número, descripción, IVA, base, valor del IVA, total, `isOverridden` y `source`. Nada de la fórmula.
- **El cálculo se hace y se descarta.** `StorageBillingService.ResolveStorageChargesCoreAsync` (`BA/Billing/Common/Services/StorageBillingService.cs:217-261`) arma un `FormulaContext` por grupo (valor CPI prorrateado, cantidad facturable, cantidad recibida, vehículos, unidades de carga por tipo, peso, camiones) y llama a `BillingResolver.CalculateAsync`. `BillingResolution` (`BA/Billing/Services/BillingResolution.cs`) devuelve `ParametersUsed`, `TaxIncluded` y `MinimumApplied`. `StorageCharge` (`StorageCharge.cs:13-27`) conserva solo `UnitRate`, `Quantity`, `Amount`, `FormulaCode`, `Basis`, `Source` y `MinimumApplied`.
- **El período guarda menos todavía.** `StorageBillingPeriod` guarda `FormulaCode`, `Basis`, `Source`, `UnitRate`, `Quantity`, `TotalAmount` y sus productos con el stock al facturar. No guarda `MinimumApplied`, ni los parámetros, ni el valor CPI, la TRM o el peso.
- **El cargo de valor mínimo** (`StorageBillingService.cs:272-337`) junta los productos sin tarifa o cuya regla falló. Los motivos (`fallbackReasons`) van solo a la advertencia del detalle de la factura.
- **Los servicios complementarios** (`StorageBillingService.cs:357-418`) salen en su propia línea. Esa línea **comparte el `StorageBillingPeriodId`** del cargo que la originó (`BuildStorageChargeLines`, `:976-990`). Por eso el detalle no puede leerse del período.
- **La frase «de dónde salió el importe» ya existe,** pero solo en el simulador de fórmulas: `PreviewFormulaHandler.Explain` (`BA/Billing/Queries/PreviewFormula/PreviewFormulaHandler.cs:122-…`) es `private` y recibe el `PreviewFormulaQuery`.
- **El nombre de la fórmula y las etiquetas de sus parámetros** están en `FormulaType` (`Name` y `ParameterSchema[].Label`, en `jsonb`).
- **En el frontend, la «Guía de fórmulas»** (`F/app/features/rates/utils/formula-guide.ts`, `FORMULA_GUIDE`) tiene, por código de fórmula, «cómo cobra» y la expresión. El ⓘ de las filas de tarifa es `FormulaInfoButton.vue`.
- **PI-12:** el detalle de solo lectura va en un drawer, no en un modal sobre un formulario.

## 2. Decisiones

### Respondidas por el usuario el 2026-12-15

- **D1 — Detalle completo, guardado al calcular (opción A).** Cada línea de almacenamiento guarda, en el momento del cálculo, la fórmula, los parámetros, los datos de entrada, el resultado y la frase que explica el importe. Lo que se muestra es lo que se cobró, aunque después cambien el acuerdo, la TRM o el stock.

### Propuestas (van con la aprobación del plan)

- **D2 — Dónde se guarda: en la línea (`InvoiceItem.CalculationDetail`), no en el período.** Es una columna `jsonb` nula (`calculation_detail`), como `FormulaType.ParameterSchema`. Va en la línea porque la del servicio complementario comparte el período con el cargo principal (§1). `CloneFor` la copia: al refacturar una anulada y al unir facturas, el detalle viaja con la línea. `Override` no la toca, porque el drawer muestra el valor calculado junto al ajustado. `Update` la deja en nulo, porque una línea editada a mano ya no es la calculada.
- **D3 — Qué guarda** (`LineCalculationDetail`, un registro del dominio, con `Version = 1`):
  - **La regla:** `FormulaCode`, `Basis`, `Source`, `TaxIncluded`, `MinimumApplied`, `Parameters` (los `ParametersUsed`, tal como se aplicaron) y `TariffDate`.
  - **Las entradas:**
    - el valor CPI en pesos del grupo (`CargoValueCop`), y el del depósito en su moneda, con la moneda y la TRM;
    - la cantidad facturable (`Quantity`) y la recibida (`BaseQuantity`);
    - el peso de la mercancía;
    - los vehículos;
    - las unidades de carga por tipo;
    - los camiones descargados y los que quedaron sobre el vehículo.

    Solo las que no son nulas.
  - **El período y los productos:** el inicio y el fin del período, y cada producto con su nombre y su stock al facturar.
  - **El resultado:** `UnitRate`, `Quantity`, `Amount` (la base neta) y `TaxRate`.
  - **La explicación:** `Explanation`, la frase de D4.
  - **Por qué el valor mínimo:** en un cargo de valor mínimo, los motivos (`FallbackReasons`, los mismos de la advertencia D5) y el mínimo con su texto de IVA.
- **D4 — Una sola frase para el simulador y el almacenamiento.** `Explain` sale de `PreviewFormulaHandler` a una clase pura, `BA/Billing/Calculators/FormulaExplanation.cs`. Recibe el código de la fórmula, los parámetros, el `FormulaContext`, `TaxIncluded` y el resultado (`GrossTotal`, `MinimumApplied`). El simulador la usa sin cambiar ninguna frase: sus pruebas son la regresión. El valor mínimo y el servicio complementario de respaldo tienen su propia frase, del tipo «Se cobró el valor mínimo de {modalidad} ({valor} {IVA}) porque {motivos}.».
- **D5 — Qué líneas lo llevan:** las del cargo de almacenamiento, también la de valor mínimo, y las de los servicios complementarios, que crea `BuildStorageChargeLines` en la apertura, la renovación y el recálculo del período. Las demás líneas (báscula, guía, montacargas, manuales y migradas) quedan en nulo y no muestran el botón.
- **D6 — Líneas que ya existen.** Una línea de almacenamiento sin detalle guardado, pero con período y con el servicio de almacenamiento, recibe un **detalle reducido** armado con el período: fórmula, base, fuente, cantidad × tarifa unitaria, el período y sus productos con su stock, más `Partial = true`. No se recalcula ningún borrador para llenarlo (P1). Una línea de servicio complementario sin detalle no muestra el botón.
- **D7 — El contrato (C-F08-07, aditivo).** Cada línea suma `calculation`: nulo o un objeto con lo de D3. Además lleva:
  - `formulaName`: el nombre de la fórmula, de `FormulaType`; «Valor mínimo» para `MINIMUM_VALUE` y «Precio base» para `BASE_PRICE`;
  - `parameters`: una lista `{ key, label, value }`, con la etiqueta de `ParameterSchema`, la clave si no hay etiqueta, y el valor de enumeración en su texto (`EnumLabels`);
  - `partial`: el booleano de D6.

  El handler resuelve los nombres y las etiquetas con **una** consulta a `FormulaTypes`, por los códigos de las líneas.
- **D8 — El botón.** En «Método cálculo», a la derecha del `Tag`, va un botón de solo icono `pi pi-question-circle`, del tamaño de `AppAlertIcon` y en azul, como `FormulaInfoButton`. Lleva el tooltip «¿Cómo se calculó?» y el nombre accesible «Cómo se calculó la línea n». Sale solo si la línea trae `calculation`. Es un componente nuevo, `FB/components/InvoiceLineCalculationButton.vue`. No usa `FormulaInfoButton`, porque ese abre la guía de tarifas y lleva otro ícono.
- **D9 — El drawer (PI-12).** Es `AppDetailDrawer` de solo lectura, sin menú ni pie, sobre el modal «Facturar»: `FB/components/InvoiceLineCalculationDrawer.vue`. Lleva el título «¿Cómo se calculó?» y, de subtítulo, la descripción de la línea. Sus secciones son `AppDetailSection`:
  1. **«Fórmula»:** el nombre; la fuente de la tarifa con el `Tag` de la columna; «Cómo cobra» y «Cálculo» (la expresión), de `FORMULA_GUIDE`. Si la fórmula no tiene entrada en la guía, solo el nombre.
  2. **«Parámetros de la tarifa»:** una tabla compacta «Parámetro · Valor», con los valores en es-CO (moneda, % y número con `format.ts`). No sale en el valor mínimo ni en el detalle reducido.
  3. **«Datos del depósito»:**
     - el período (desde y hasta);
     - los productos con su stock al facturar;
     - y, si existen: el valor CPI (en su moneda, con la TRM y en pesos), el peso, los vehículos, las unidades de carga por tipo y los camiones.
  4. **«Cálculo aplicado»:**
     - la frase de D4, en un bloque destacado;
     - las filas «Cantidad × tarifa unitaria = Base», «IVA (n %)» y «Total con IVA»;
     - si se aplicó un mínimo, el `Tag` «Mínimo aplicado»;
     - si es de valor mínimo, «Por qué el valor mínimo», con los motivos en lista;
     - si la línea tiene ajuste, «Valor ajustado» junto al calculado. Si está ajustada en el modal sin facturar, sale el valor digitado; si ya venía ajustada, el total de la línea.
  5. **El detalle reducido (D6):** una nota `info`, «Esta línea se calculó antes de que se guardara el detalle: se muestran la fórmula, el período y la tarifa, sin los parámetros ni los datos de entrada.».
- **D10 — Dónde aparece:** solo en «Facturar» (`InvoiceIssueLinesTable`): el de una factura, el de almacenamiento y el paso 2 de «Consolidar facturas». Las líneas de los cobros unidos (`origin`) siguen con «—». La guía `formula-guide.ts` se importa desde `features/rates`, como ya lo hace Facturación con otros contratos.

## 3. Contratos

| Contrato | Cambio |
| --- | --- |
| C-F08-07 (`GET billing/invoices/{id}/issue-draft`) | **Aditivo:** `lines[].calculation`, nulo o `{ formulaCode, formulaName, basis, source, taxIncluded, minimumApplied, partial, tariffDate, parameters: [{ key, label, value }], inputs: { cargoValueCop, cargoValue, currency, trm, quantity, baseQuantity, merchandiseWeightKg, vehicleCount, cargoUnitsByType: [{ type, count }], unloadedTrucks, onVehicleTrucks }, periodStart, periodEnd, products: [{ name, stock }], unitRate, quantity, amount, taxRate, explanation, fallbackReasons: [] }` (D3, D6 y D7). Los campos de `inputs` que no aplican van nulos |
| C-F08-09 (`PATCH …/issue`), C-ADF-01 y el detalle de la factura | Sin cambio |

**Migración** `AddInvoiceItemCalculationDetail`: `invoice_items.calculation_detail jsonb NULL`. No llena nada, y su `Down` quita la columna.

## 4. Archivos

| Fase | Archivos (principales) |
| --- | --- |
| BE-1 | **Nuevos:**<br>• `B/Wms.Domain/Billing/LineCalculationDetail.cs` (D3)<br>• `BA/Billing/Calculators/FormulaExplanation.cs` (D4)<br>• `BA/Billing/Common/Services/StorageCalculationDetails.cs`: arma el detalle del cargo, del valor mínimo, del complementario y el reducido (D3, D5 y D6); regla pura<br>• la migración<br>**Cambian:**<br>• `B/Wms.Domain/Entities/Billing/InvoiceItem.cs`: `CalculationDetail`, `Create`, `CloneFor` y `Update` (D2)<br>• `B/Wms.Infrastructure/Persistence/Configurations/Billing/InvoiceItemConfiguration.cs` (`jsonb`)<br>• `BA/Billing/Queries/PreviewFormula/PreviewFormulaHandler.cs` (usa `FormulaExplanation`)<br>• `BA/Billing/Common/Services/StorageCharge.cs` (`StorageCharge` y `StorageLinkedCharge` llevan su detalle)<br>• `BA/Billing/Common/Services/StorageBillingService.cs` (`:217-261`, `:272-337`, `:357-418`, `BuildStorageChargeLines`)<br>• `BA/Billing/Queries/GetInvoiceIssueDraft/InvoiceIssueDraftDto.cs` y `GetInvoiceIssueDraftHandler.cs` (D7)<br>**Pruebas:**<br>• `B/Wms.Tests/Billing/FormulaExplanationTests.cs` y `StorageCalculationDetailsTests.cs`<br>• regresión de las del simulador (`PreviewFormula*`) y de `StorageBillingService*`<br>• en `B/Wms.IntegrationTests/Billing/`: el borrador de un período nuevo trae `calculation`; la línea de un período anterior trae el reducido; refacturar conserva el detalle |
| FE-1 | **Cambian:**<br>• `FB/contracts/invoice-issue.ts` (`invoiceIssueLineSchema` suma `calculation`)<br>• `FB/utils/invoice-merge.ts`, si el tipo de la fila lo pide<br>• `FB/components/InvoiceIssueLinesTable.vue` (D8; pasa a la fila el total digitado)<br>**Nuevos:**<br>• `FB/components/InvoiceLineCalculationButton.vue` e `InvoiceLineCalculationDrawer.vue` (D8 y D9)<br>• `FB/utils/line-calculation.ts`: las filas de «Datos del depósito» y el formato de los parámetros; regla pura<br>**Specs:**<br>• `test/unit/billing/line-calculation.spec.ts`<br>• `test/components/billing/invoice-line-calculation.spec.ts`<br>• la fuente simulada del borrador, con una línea con detalle, una reducida y una sin detalle<br>• regresión de `invoice-issue-dialog.spec.ts` |
| I | **Documentos:**<br>• `D/contexto/decisiones.md`: `DEC-117`<br>• `D/contexto/patrones-de-interfaz.md` (PI-32: el ⓘ de «Método cálculo» y su drawer)<br>• `D/contexto/estado.md` y `D/planes/README.md`<br>• el informe `D/planes/sprint-11/informe-qa-detalle-calculo-almacenamiento-2026-12-15.md`, con sus evidencias |

## 5. Fases

| Fase | Qué | Depende de | Cierre |
| --- | --- | --- | --- |
| BE-1 | D2 a D7 y la migración | — | **Cerrada el 2026-12-15** (BE `cdd8a948`) |
| FE-1 | D8 a D10, contra el contrato de §3 y la fuente simulada | — (en paralelo con BE-1) | **Cerrada el 2026-12-15** (FE `6a45045`) |
| I | • Compuertas completas del BE y del FE<br>• aplicar la migración en local y reiniciar el API (5281)<br>• QA-DC-01 a 08 en el navegador<br>• documentos | BE-1 y FE-1 | **Cerrada el 2026-12-15** (FE `c8746a6`, docs `c1effe1`) |

- **BE-1 y FE-1 corren a la vez,** porque tocan repos distintos.
- **Las pruebas:** cada fase corre solo las de lo que toca, el lint, `yarn typecheck` y `dotnet build`, y BE-1 además `dotnet ef migrations has-pending-model-changes`. La suite completa va en la fase I.

## 6. QA (local, navegador)

Los datos se preparan solo con la app o con el API, nunca con SQL. Los períodos nuevos salen de un depósito nuevo o de la renovación. **QRI120 y QRI223 no se tocan:** son de la QA del usuario.

| Caso | Qué se verifica |
| --- | --- |
| QA-DC-01 | **Porcentaje del valor CPI (acuerdo):** el ⓘ en «Método cálculo» abre el drawer con la fórmula, los parámetros (%, mínimo y su IVA), el valor CPI con su TRM, la frase y «Cantidad × tarifa = Base», el IVA y el total. Los valores coinciden con la línea |
| QA-DC-02 | **Mínimo aplicado:** con un valor CPI bajo, sale el `Tag` «Mínimo aplicado» y la frase del mínimo |
| QA-DC-03 | **Valor mínimo (fallback):** un depósito sin tarifa muestra «Valor mínimo» y «Por qué el valor mínimo», con el motivo |
| QA-DC-04 | **Otras fórmulas:** una por cantidad (`PER_UOM`) y una por peso o por unidad de carga muestran sus datos de entrada (cantidad, peso o unidades por tipo) |
| QA-DC-05 | **Servicio complementario:** su línea tiene su propio botón y su propio detalle, distinto del cargo principal |
| QA-DC-06 | **Ajuste:** se cambia el total en el modal y el drawer muestra el calculado y el digitado; en una línea ya ajustada, el calculado y el ajustado |
| QA-DC-07 | **Línea anterior:** un borrador de antes de la migración muestra el detalle reducido con su nota. Una línea manual, de báscula o de un cobro unido no lleva botón |
| QA-DC-08 | **Regresión:** el simulador de fórmulas da las mismas frases; refacturar una anulada y consolidar conservan el detalle; «Facturar» factura igual. Teclado: el botón se enfoca, `Enter` abre el drawer y `Esc` lo cierra sin cerrar «Facturar» |

## 7. Riesgos

- **El drawer sobre el modal.** `AppDetailDrawer` se abre sobre un `AppCrudDialog`. Hay que comprobar el orden de las capas y que `Esc` cierre solo el drawer (QA-DC-08).
- **Tamaño de la columna.** Cada línea de almacenamiento guarda un JSON de unos cientos de bytes. Son pocas líneas por período.
- **Una frase distinta del cálculo.** Si una fórmula nueva se agrega sin su frase, sale la genérica («Se aplicó la tarifa de la fórmula.»). La tabla de parámetros y «Cantidad × tarifa» la respaldan.
- **El detalle es una foto.** Si se corrige la TRM o el stock, el detalle cambia solo cuando el período se recalcula (`DEC-022`). Es lo esperado: muestra lo que se cobró.

## 8. Fuera de este plan

- El botón en el detalle de la factura (Facturas) y en la página «Períodos de almacenamiento».
- El detalle de báscula, guía y montacargas.
- Recalcular los borradores que ya existen para llenarles el detalle (P1).

## 9. Preguntas para el usuario

Respondida el 2026-12-15: el usuario aprobó el plan con P1 = no recalcular.

- **P1 — ¿Se recalculan los borradores de almacenamiento que ya existen para que tengan el detalle completo?** Recomendación: **no.** Recalcular puede cambiar importes y descarta los ajustes de las líneas (`DiscardedOverrides`). Esas líneas muestran el detalle reducido (D6), y las nuevas, las renovaciones y los recálculos normales ya salen con el detalle completo.

## 10. Cierres de las fases

### BE-1 — cerrada el 2026-12-15 (BE `cdd8a948`)

- **Migración:** `20261215164417_AddInvoiceItemCalculationDetail` (`invoice_items.calculation_detail jsonb NULL`), en el mismo commit. No se aplicó a la base local. `has-pending-model-changes` sale limpio.
- **La entidad y la frase:**
  - `InvoiceItem.CalculationDetail` (`LineCalculationDetail`, `Version = 1`): `CloneFor` lo copia, `Override` lo conserva y `Update` lo borra;
  - `FormulaExplanation`, sacada de `PreviewFormulaHandler` sin cambiar ninguna frase del simulador.
- **El armado y el contrato:**
  - `StorageCalculationDetails` arma el detalle del cargo, del valor mínimo, del complementario (resuelto o de respaldo) y el reducido;
  - `InvoiceLineCalculationProjection` arma `formulaName` y las etiquetas de los parámetros, con una sola consulta a `FormulaTypes`;
  - ningún importe ni ninguna descripción de línea cambió.
- **El contrato coincide con FE-1:** las fechas, en `aaaa-mm-dd` o nulas; `explanation`, nula en el reducido; `parameters`, `products` y `fallbackReasons`, siempre listas; `cargoUnitsByType`, lista o nulo.
- **Desvíos aceptados:**
  - `BillingResolution` suma `GrossTotal`, para la frase del piso por unidad de carga;
  - una frase para `BASE_PRICE`;
  - la proyección del contrato, en una clase pura aparte;
  - en el reducido, `explanation` y `tariffDate` van nulos;
  - cada fórmula guarda solo las entradas que usa su calculador.
- **Pruebas:**
  - `dotnet build`, sin errores ni avisos nuevos;
  - `Wms.Tests`: 3914 de 3914, con 36 nuevas;
  - `LineCalculationDetailTests`: 4 de 4;
  - regresión de integración (`Billing.*`, recálculo, refacturación y forma de pago): 408 de 408.

### FE-1 — cerrada el 2026-12-15 (FE `6a45045`)

- **Esquema y regla:**
  - `invoiceIssueLineSchema.calculation` (`lineCalculationSchema`, nulo u opcional), con la forma de §3;
  - la regla pura `FB/utils/line-calculation.ts`.
- **Componentes:**
  - el botón `InvoiceLineCalculationButton` (`pi pi-question-circle`, «¿Cómo se calculó?»), a la derecha del `Tag`, solo con `calculation` y no en un cobro unido;
  - el drawer `InvoiceLineCalculationDrawer` (`AppDetailDrawer`, `width="lg"`), con una sola instancia por tabla. `Esc` cierra solo el drawer, con `pushEscapeDialog`.
- **Pruebas:** 17 unitarias y 8 de componente nuevas. Con la regresión de «Facturar», la unión, `mocks.spec.ts` y las guardias, 170 de 170. `yarn typecheck` sin errores; lint sin problemas en los 9 archivos tocados.
- **Desvíos aceptados:**
  - la app ya no tiene modo simulado de Facturación (desde I-08): los casos simulados los usan solo los specs;
  - «Datos del depósito» suma «Cantidad facturable» y «Cantidad recibida»;
  - `true`/`false` salen «Sí»/«No»;
  - el valor CPI va en tres filas;
  - `tariffDate`, `basis` y `taxIncluded` no se muestran;
  - el valor calculado sale de `amount` del detalle.
- **Para la fase I:**
  - comparar el esquema con el DTO de BE-1: nulabilidad de `tariffDate`, del período y de `explanation`, y `tariffDate` en `aaaa-mm-dd`;
  - comprobar en el navegador las capas y `Esc`;
  - comprobar que el drawer y la línea coincidan.

### I — cerrada el 2026-12-15 (FE `c8746a6`, docs `c1effe1`)

- **Migración:** `AddInvoiceItemCalculationDetail` aplicada solo en la base local `wmsdb`. El despliegue a staging la lleva.
- **Compuertas, antes → después:**

  | Compuerta | Antes | Después |
  | --- | --- | --- |
  | `Wms.Tests` | 3878 | 3914 de 3914 |
  | `Wms.IntegrationTests` | 1303 de 1305 | 1309 de 1309 |
  | `yarn test` | 1881 en `develop` | 1907 en 271 archivos |
  | `yarn typecheck` | 0 | 0 |
  | `yarn build` | exit 0 | exit 0 |
  | lint | 44 errores, 144 avisos | sin cambio |

- **QA-DC-01 a 08:** pasan en el navegador a 1440×900. La fórmula por unidad de carga queda «No verificable en local»: ningún depósito local tiene unidades de carga. Lo demás que se comprobó:
  - el drawer coincide con la línea en todas las fórmulas probadas;
  - queda encima de «Facturar», y `Esc` lo cierra solo a él, también en «Consolidar facturas»;
  - el simulador da las mismas frases;
  - consolidar y refacturar conservan el detalle.
- **DEF-F11-043 (MINOR, corregido y verificado, FE `c8746a6`):** al refacturar una anulada de un período cerrado, la línea conserva el total ajustado pero no la marca, y el drawer no mostraba «Valor ajustado». Ahora también cuenta como ajustada la línea cuyo total difiere del calculado en un peso o más. Quedó anotado en `DEC-117`.
- **Textos por decidir del usuario** (informe §4):
  - el parámetro del precio base sale «basePrice»;
  - la frase del valor mínimo se lee forzada y lleva `$0,00`.
- **Informe:** `sprint-11/informe-qa-detalle-calculo-almacenamiento-2026-12-15.md`, con sus evidencias y los datos para la QA del usuario (2026BA00006, 2026BA00013, 2026BA00001 y 2026BA00015).
- **Quedan corriendo:** el API en 5281 y el frontend en 3000.

## 11. Ajustes de la QA del usuario

### 2026-12-15 — los dos textos de la observación del informe (BE `08acf326`, docs `6c5a048`)

- **Lo que pidió el usuario:** «Sí, aplícalos».
- **Los textos nuevos:**
  - el parámetro `basePrice` se lee «Precio base»;
  - la frase del valor mínimo pasa a «Se cobró el valor mínimo de {modalidad}: $ X IVA incluido|más IVA. Motivo: …» («Motivos: …» si hay varios), con el formato de pesos de la app;
  - sin mínimo activo: «Se cobró en $ 0. Motivo: …».
- **Pruebas:** 42 de 42 unitarias y 4 de 4 de integración de las clases tocadas.
- **Verificado en local:**
  - «Precio base», en el drawer de la papelería de 2026BA00006;
  - la frase nueva, en el borrador del período del 28/01/2027 de 2026BA00013, abierto al cerrar el del 12/01/2027. Ese borrador conserva la frase anterior: el detalle es una foto del cálculo (D1).
- **Sin verificar en local:** las frases sin mínimo activo, porque no hay ningún caso local. Quedan cubiertas por las pruebas.
- **Fuera de este ajuste:** el «Detalle» de la factura sigue mostrando «($0,00 más IVA)» en la advertencia del valor mínimo (`StorageMinimumCharge.AmountText`). Es otro texto; queda a decisión del usuario.

## 12. Fusión en `develop`

- **Qué la autorizó:** la aprobación del usuario del 2026-12-15, «Fusiona el develop y despliega en staging».
- **Las fusiones:** BE `70d7825b` y FE `9c7c653` (`--no-ff` de `ac/detalle-calculo-almacenamiento`). `develop` no había avanzado desde la base, así que el árbol fusionado es el mismo que se verificó en la fase I y en el ajuste de textos.
- **El CHANGELOG `1.0.0-rc.3`:** BE `7bba7222` y FE `11a41bf`, con la etiqueta anotada `v1.0.0-rc.3` en los dos repos.

## 13. Despliegue a staging

- **Cuándo:** el 2026-12-15, de 13:21 a 13:30 (hora de Colombia), como **`v1.0.0-rc.3`**.
- **Respaldo previo:** corrida `a006f068`, `Succeeded`.
- **El orden:** imagen del backend, `migrate` (`AddInvoiceItemCalculationDetail`; 49 migraciones aplicadas), `up` y frontend.
- **Verificación:**
  - `smoke` OK, y `GET /version` responde `1.0.0-rc.3`, igual que el pie;
  - los conteos de Pendientes (131) y de Facturas (131) no cambiaron;
  - los borradores de almacenamiento traen el detalle reducido en la línea del cargo y `null` en la papelería (D6).
- **Detalle:** `contexto/estado.md` §3.
