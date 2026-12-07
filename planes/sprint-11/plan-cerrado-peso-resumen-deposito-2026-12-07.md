# Plan cerrado — Peso del resumen del depósito de Facturación (C-F08-31)

> **Fecha:** 7 de diciembre de 2026. **Estado:** Aprobado el 2026-12-07 («Sí, A en las tres»). BE-1 cerrada el 2026-12-07 (BE `3c3065f9`); FE-1 cerrada el 2026-12-07 (FE `da1f0b8`); fase I hecha el 2026-12-07 (§8: QA-PRD-01 a 07 PASA, suite completa en verde, `DEC-101`), sin cambios de código. **Cerrado:** QA del usuario hecha y fusionado en `develop` el 2026-12-07 (BE `2706c969`, FE `99fa34e`), junto con Facturas como tabla.
>
> **Respuesta del usuario (2026-12-07):**
> - P1 (depósitos migrados): **A.** El peso del depósito del resumen suma el del legacy, como la facturación (`StorageMerchandiseWeight.Of`); cambia la línea «Pantallas» de `DEC-094` solo para este resumen.
> - P2 (ramas): **A.** Va en las ramas `ac/facturas-tabla-maestro-detalle` (BE y FE), con la QA y la fusión de Facturas como tabla.
> - P3 (total de varios productos): **A.** El total «Ingresó» es el peso del depósito, como Levantes; cada producto, y el saldo y lo despachado del total, «—».
>
> **Origen:** fase I del plan de Facturas como tabla (`D/planes/sprint-11/plan-cerrado-facturas-tabla-maestro-detalle-2026-12-07.md` §8, «“Ingresó” y “Saldo en bodega” en 0 kg»). Es un defecto previo a ese plan: el resumen del depósito (C-F08-31) da 0 kg en lo ingresado, lo despachado, el por nacionalizar, la existencia y el peso de cada salida. Se ve en la fila expandida de Facturas y en el panel del depósito de Pendientes.
> **Base:** BE `ac/facturas-tabla-maestro-detalle` `d3498c93` (sobre `develop` `a50a8a61`); FE `ac/facturas-tabla-maestro-detalle` `5785935` (sobre `develop` `9d1a0a0`); docs `main` `8e2154f`. Las líneas de §1 son de esas ramas.
> **Migración:** ninguna.
> **Rutas:** `B/` = `Backend/wms-api/`, `F/` = `Frontend/wms/`, `D/` = `docs/`.
> **Cambia:** el contrato C-F08-31 (ronda 2 de F08, D30): los pesos de la mercancía y de las salidas pasan a admitir nulo. Si P1 = A, también la línea «Pantallas» de `DEC-094`.

## 1. Estado actual (con su fuente)

**Backend: cómo calcula hoy el resumen**
- El peso ingresado de cada producto es la suma de `WarehouseStorageEntryProduct.NetWeight` de sus líneas, **incluidas las de entradas anuladas** (`B/Wms.Application/Billing/Queries/GetDepositSummary/GetDepositSummaryHandler.cs:76-81`), y entra a `DepositProductInput` con 0 si no hay ninguna (`GetDepositSummaryHandler.cs:87-103`, `GetValueOrDefault` en la línea 97).
- Ningún flujo llena `NetWeight`: `AddEntryProduct` se llama siempre con `netWeight: null` (`B/Wms.Application/Weighbridge/Commands/Storage/Initiate/InitiateStorageWeighingHandler.cs:394`, `B/Wms.Application/Warehouse/Commands/Reception/CreateReceptionWithoutWeighbridgeCommandHandler.cs:195`, `B/Wms.Application/ForeignTrade/Common/Services/DepositProductEditing.cs:281`). En la base local `wmsdb`, las 33 líneas lo tienen vacío.
- Lo demás se calcula en proporción al ingresado: `DepositSummaryMerchandise.ProportionalWeight` da 0 sin peso ingresado (`B/Wms.Application/Billing/Queries/GetDepositSummary/DepositSummaryMerchandise.cs:26-30`); `Row` lo usa para el por nacionalizar, lo despachado y la existencia (`DepositSummaryMerchandise.cs:32-47`); `Totals` suma los pesos (`DepositSummaryMerchandise.cs:49-63`); las salidas, igual, por línea (`GetDepositSummaryHandler.cs:128-144`). El nacionalizado sale bien porque viene de los levantes (`GetDepositSummaryHandler.cs:83-85`).
- El contrato no admite un peso nulo: `QuantityWeightDto(decimal Quantity, decimal Weight)` y `QuantityWeightTotalDto(decimal? Quantity, decimal Weight)` (`B/Wms.Application/Billing/Queries/GetDepositSummary/DepositSummary.cs:43-47`).
- El peso de cada entrada de la lista «Entradas» es otro dato y está bien: el neto efectivo (`DEC-057`) o el físico (`GetDepositSummaryHandler.cs:105-116`). No cambia.

**Backend: la regla de Comercio Exterior**
- `NationalizationRules.EntryWeight` (`B/Wms.Application/ForeignTrade/Common/Services/NationalizationRules.cs:22-32`): el peso de ingreso de un producto es la suma del peso neto de sus líneas en entradas vigentes; si ninguna lo tiene y el depósito tiene **un solo producto**, el peso de mercancía del depósito; si no, nulo. Regla pura.
- La usan el detalle y el listado del depósito (`B/Wms.Application/ForeignTrade/Common/Services/DepositOverviewReader.cs:105-123` cargan solo entradas y líneas con `VoidedAt == null`; la línea 178 suma `MerchandiseWeight` de las entradas vigentes; las líneas 191-192 llaman a la regla) y Levantes (`B/Wms.Application/ForeignTrade/Queries/GetReleases/GetReleasesHandler.cs:157-165` y `196`).
- El peso de todo el depósito en Levantes: la suma de sus productos si todos lo tienen; si no, el peso de mercancía del depósito (`B/Wms.Application/ForeignTrade/Common/Services/ReleaseDepositRules.cs:41-43`).
- `DepositOverviewReader` no sirve tal cual al resumen: lee en bloque muchas cosas que el resumen no usa y omite los depósitos cuya modalidad no es de Comercio Exterior (`DepositOverviewReader.cs` resumen de la clase; `DepositStageRules.ModalityOf`). Se reutiliza la regla pura, no el lector.

**Backend: el peso con el que factura almacenamiento**
- `StorageMerchandiseWeight.Of` (`B/Wms.Application/Billing/Common/Services/StorageMerchandiseWeight.cs:26-32`): suma el peso de mercancía de las entradas no anuladas más el del legacy (`DEC-094`, `WarehouseStorage.LegacyMerchandiseWeightKg`, `B/Wms.Domain/Entities/Warehouse/WarehouseStorage.cs:82`); nulo si da 0. Lo usa `StorageBillingService` (`B/Wms.Application/Billing/Common/Services/StorageBillingService.cs:108-110`).
- `DEC-094`, «Pantallas»: el peso del legacy no se muestra en ninguna pantalla.

**Frontend**
- Contrato: `quantityWeightSchema` y `totalQuantityWeightSchema` con `weight: z.number()` (`F/app/features/billing/contracts/pending-deposit.ts:56-58`), usados por la mercancía, los totales y las salidas (`pending-deposit.ts:76-91`, `110`). Un peso nulo haría fallar la lectura del resumen.
- Panel de Pendientes: `kgText` y `totalText` con `formatKg` (`F/app/features/billing/components/PendingDepositPanel.vue:76-79`), en la pestaña «Mercancía» (`PendingDepositPanel.vue:253-282`) y en «Salidas» (`PendingDepositPanel.vue:312-314`).
- Fila expandida de Facturas: `quantityWeightText` (`F/app/features/billing/components/invoice-table/InvoiceTableExpansion.vue:101-104`) en el saldo de Guía de salida (línea 236), «Ingresó» y «Saldo en bodega» de Almacenamiento (líneas 271-272) y el saldo de la consolidada (línea 304).
- `formatKg` ya devuelve «—» con un valor nulo (`F/app/shared/utils/format.ts:34-37`). Con el contrato nullable, las dos pantallas muestran «—» sin más cambios de plantilla: «Ingresó 8 · —», y «—» solo en el peso de la pestaña «Mercancía».
- Simulado: `F/test/fixtures/billing/pending-deposit.mock.ts:108-136` arma los pesos a partir de `receivedWeight` numérico. Pruebas: `F/test/components/billing/invoice-table-expansion.spec.ts:42, 149, 170-171` y la pestaña «Mercancía» en `F/test/components/billing/pending-page.spec.ts:163-166`.

**Datos (conteos, solo lectura, 2026-12-07)**

| Caso con la regla de Comercio Exterior | `wmsdb` (26 depósitos) | `wms_capacitacion` (131) |
| --- | --- | --- |
| Un producto, con peso de mercancía en sus entradas | 19 | 2 |
| Un producto, sin peso de mercancía | 3 | 0 |
| Varios productos, sin peso por línea | 3 | 1 |
| Sin productos | 1 | 0 |
| Migrado, sin entradas y con peso del legacy (`DEC-094`) | 0 | 128 (123 de un producto, 5 de dos) |

Ejemplos en `wmsdb`: 2026BA00002, un producto y 14.800 kg en sus entradas; 2026BA00013, un producto y 96.050 kg; 2026EXP00001, un producto y 20.000 kg; 2026BA00001, dos productos, una entrada vigente con 17.700 kg y una anulada que sumaría 18.000 kg más.

## 2. Decisiones

**Preguntas para el usuario** (la recomendada va primero)

| N.º | Pregunta | Opciones |
| --- | --- | --- |
| P1 | ¿El depósito migrado del legacy muestra su peso del legacy en el resumen? En capacitación son 128 de 131 depósitos: con la regla de Comercio Exterior sola, todos quedan en «—» | **A (recomendada):** sí. El peso del depósito del resumen es el mismo con el que factura almacenamiento (entradas vigentes + legacy, `StorageMerchandiseWeight.Of`). Los 123 de un producto muestran su peso; los 5 de dos, el total del depósito (P3). Cambia la línea «Pantallas» de `DEC-094` solo para este resumen; Comercio Exterior sigue sin mostrarlo. **B:** no; solo las entradas, como Comercio Exterior; los migrados quedan en «—» |
| P2 | ¿En qué ramas va? | **A (recomendada):** en las de Facturas como tabla (`ac/facturas-tabla-maestro-detalle`, BE y FE), que esperan tu QA: el arreglo entra en esa misma QA y en la misma fusión, y no choca con los cambios de C-FTMD-02 en el mismo handler y el mismo contrato. **B:** ramas propias `ac/peso-resumen-deposito` desde `develop`, que se fusionan después de las de Facturas como tabla (conflicto previsto en `GetDepositSummaryHandler.cs` y `pending-deposit.ts`) |
| P3 | En un depósito de varios productos sin peso por producto, ¿qué muestra el total «Ingresó»? | **A (recomendada):** el peso del depósito, como Levantes (`ReleaseDepositRules.cs:41-43`) y el detalle de Comercio Exterior; cada producto, «—»; el saldo y lo despachado del total, «—», porque no se pueden repartir. **B:** «—» también en el total |

**Regla del peso** (con las recomendadas)

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D1 | El resumen solo cuenta las entradas vigentes (`VoidedAt == null`) y sus líneas para el peso, como Comercio Exterior. Las cantidades no cambian | Propuesta de la fase I; `DepositOverviewReader.cs:105-123` |
| D2 | **Peso del depósito:** `StorageMerchandiseWeight.Of(pesos de mercancía de las entradas vigentes, LegacyMerchandiseWeightKg).Kg` (P1 = A; con P1 = B, sin el del legacy). Es el peso con el que factura almacenamiento, y nulo si da 0 | P1; `StorageMerchandiseWeight.cs:26-32` |
| D3 | **Peso ingresado de cada producto:** `NationalizationRules.EntryWeight(pesos netos de sus líneas vigentes, n.º de productos del depósito, peso del depósito de D2)`. Se llama a la regla de Comercio Exterior; no se copia | Propuesta de la fase I; `NationalizationRules.cs:22-32` |
| D4 | **Peso del total del depósito:** la suma de sus productos si todos tienen peso; si no, el peso del depósito (D2). Para no duplicar la línea de Levantes, se extrae a `NationalizationRules.DepositEntryWeight(pesos de los productos, peso del depósito)`, y `ReleaseDepositRules.Evaluate` pasa a usarla (mismo resultado). Con P3 = B, el total es nulo si falta alguno | P3; `ReleaseDepositRules.cs:41-43` |
| D5 | **Pesos derivados:** `ProportionalWeight` devuelve nulo si el ingresado del producto es nulo, y 0 si es conocido pero la cantidad ingresada es 0 (como hoy). En la fila: por nacionalizar, despachado y existencia nulos con el ingresado nulo. En los totales: por nacionalizar, despachado y existencia se suman si todos los productos tienen peso; si no, nulos. Nacionalizado, como hoy (de los levantes, siempre conocido) | Propuesta de la fase I («—» en lugar de «0 kg») |
| D6 | **Salidas:** el peso despachado de una salida es la suma de sus líneas en proporción; nulo si alguna línea es de un producto sin peso | D5 |
| D7 | Sin productos, los totales quedan en 0, como hoy (`DepositSummaryMerchandise.cs:65-66`); la pestaña dice «Sin mercancía» | Comportamiento actual |
| D8 | **Frontend:** el contrato admite el peso nulo (C-PRD-01). Las dos pantallas lo muestran «—» con `formatKg`, sin cambiar sus plantillas: «Ingresó 8 · —» en la fila expandida y «—» en la línea del peso del panel de Pendientes. No hay texto nuevo ni aviso | `format.ts:34-37`; PI de cifras sin dato |
| D9 | No cambian: el peso neto de cada entrada («Entradas», `DEC-057`), los levantes, Comercio Exterior, Levantes ni la facturación | Alcance |

## 3. Contrato

**C-PRD-01 — Resumen del depósito (modifica C-F08-31 y C-FTMD-02)**

```
GET /billing/pending-deposits/{warehouseStorageId}/summary
merchandise[].{received|nationalized|pendingNationalization|dispatched|stock}
    ~ weight: number | null        (nulo = peso desconocido; nationalized nunca es nulo)
merchandiseTotals.{received|nationalized|pendingNationalization|dispatched|stock}
    ~ weight: number | null
exits[].dispatched
    ~ weight: number | null
```

Lo demás no cambia. El cambio no es aditivo: un frontend con el contrato de hoy rechaza un peso nulo. BE y FE se fusionan juntos (§7).

## 4. Archivos

**Backend (BE-1):**
- `B/Wms.Application/Billing/Queries/GetDepositSummary/GetDepositSummaryHandler.cs`: D1 a D3 y D6 (entradas vigentes, peso del depósito, regla por producto, salidas).
- `B/Wms.Application/Billing/Queries/GetDepositSummary/DepositSummaryMerchandise.cs`: `DepositProductInput.ReceivedWeight` nullable; `ProportionalWeight`, `Row` y `Totals` con D4, D5 y D7 (`Totals` recibe el peso del depósito).
- `B/Wms.Application/Billing/Queries/GetDepositSummary/DepositSummary.cs`: `Weight` nullable en `QuantityWeightDto` y `QuantityWeightTotalDto`.
- `B/Wms.Application/ForeignTrade/Common/Services/NationalizationRules.cs` (`DepositEntryWeight`, D4) y `ReleaseDepositRules.cs` (la usa).
- Pruebas: `B/Wms.Tests/Billing/Services/DetailSearchTests.cs` (los casos de `DepositSummaryMerchandise`: peso nulo en fila, totales con un producto sin peso, total con el peso del depósito, cero sin productos); `B/Wms.Tests/ForeignTrade/NationalizationRulesTests.cs` (`DepositEntryWeight`); `ReleaseDepositRulesTests.cs` sigue en verde sin cambios; `B/Wms.IntegrationTests/Billing/F08/PendingDepositsTests.cs` (el resumen da el peso de mercancía de la entrada de la semilla en «Ingresó» y su proporción en el saldo y la salida; una entrada anulada no cuenta; un depósito de dos productos sin peso da nulo por producto y el del depósito en el total; con P1 = A, un depósito con `LegacyMerchandiseWeightKg` y sin entradas da ese peso). Las aserciones de hoy que leen el peso con `GetDecimal()` se ajustan a la semilla.

**Frontend (FE-1, depende de BE-1):**
- `F/app/features/billing/contracts/pending-deposit.ts`: `weight` nullable en `quantityWeightSchema` y `totalQuantityWeightSchema` (D8).
- `F/app/features/billing/components/PendingDepositPanel.vue` e `invoice-table/InvoiceTableExpansion.vue`: solo si `yarn typecheck` pide ajustar un tipo; las plantillas no cambian (D8).
- `F/test/fixtures/billing/pending-deposit.mock.ts`: un producto del simulado sin peso (`receivedWeight: null`) que da pesos nulos, como el backend.
- Pruebas: `F/test/components/billing/invoice-table-expansion.spec.ts` («Ingresó 120 · —» y saldo con «—» si el peso es nulo); `F/test/components/billing/pending-page.spec.ts` (pestaña «Mercancía» de un depósito sin peso: «—» en la fila y en el total).

**Docs (I):** este plan, `D/planes/README.md`, `D/contexto/decisiones.md` (`DEC-101`: regla del peso del resumen y, con P1 = A, el cambio a «Pantallas» de `DEC-094`), `D/contexto/estado.md` y una línea en §8 del plan de Facturas como tabla que apunte aquí.

## 5. Fases

| Fase | Qué | Criterio de salida |
| --- | --- | --- |
| BE-1 | D1 a D7 y D9 (C-PRD-01) | `dotnet build Wms.sln` sin errores; pruebas de Billing y de ForeignTrade de `Wms.Tests` y `Wms.IntegrationTests` en verde (las nuevas de §4 incluidas); `has-pending-model-changes` limpio. Commit y push de la rama de P2. **Cerrada el 2026-12-07** (BE `3c3065f9` en `ac/facturas-tabla-maestro-detalle`, con push): build sin errores; `Wms.Tests` 3522 → 3528 y `Wms.IntegrationTests` 1195 → 1197, completas y en verde; `has-pending-model-changes` limpio; `ReleaseDepositRulesTests` sin cambios. Notas: la semilla de `SeedExitDepositAsync` no trae peso de mercancía, y la prueba lo pone (12.000 kg); el caso del legacy se prueba anulando la entrada y poniendo `LegacyMerchandiseWeightKg` en la base, sin una migración del legacy; la suma «si todos se conocen» de D5 y D6 queda en `DepositSummaryMerchandise.SumIfAllKnown`; una línea de salida de un producto ajeno al depósito sigue contando 0, como antes. El API de 5281 no se reinició: la QA de §6 lo pide |
| FE-1 | D8 | Specs de Facturación, componentes de Facturación y guardias en verde; lint sin errores en lo tocado; `yarn typecheck` sin errores. Commit y push de la rama de P2. **Cerrada el 2026-12-07** (FE `da1f0b8` en `ac/facturas-tabla-maestro-detalle`, con push): specs de Facturación, componentes de Facturación y guardias 39 archivos y 280 pruebas en verde (2 nuevas); `eslint` sin errores en los 5 archivos tocados; `yarn typecheck` 0 errores. Solo cambió el contrato (`pending-deposit.ts`); el panel y la fila expandida no pidieron ajustes de tipo. Notas: el simulado deja sin peso el producto de 2026BE00010 (exportación, sin levantes ni salidas); como no tiene un peso del depósito aparte, su total «Ingresó» con un producto sin peso queda nulo (D4 se prueba en BE-1); el nacionalizado del simulado sigue en 0 kg, nunca nulo. La comprobación en el navegador queda para la fase I: el API de 5281 sigue con el código anterior a BE-1, porque no se pudo detener desde la sesión |
| I | QA local en navegador (§6), suite completa y docs | Casos de §6 en PASA; `yarn test`, `yarn typecheck`, `yarn lint` (igual o menos errores que `develop`), `yarn build`, `dotnet test` completo. Con P2 = A, la fusión en `develop` va con la de Facturas como tabla, tras tu QA; con P2 = B, después de ella. **Hecha el 2026-12-07** (§8): QA-PRD-01 a 07 PASA, sin defectos ni cambios de código; los depósitos que no están en Pendientes ni tienen facturas (2026BA00001, 2026BA00009) se vieron con la respuesta real del API redirigida en el navegador, y el peso del legacy con un valor puesto y quitado en `wmsdb`. `yarn test` 1476 → 1478, `yarn typecheck` sin errores, `yarn lint` 57 errores como `develop`, `yarn build` correcto; `Wms.Tests` 3528 e `IntegrationTests` 1197 en verde; `DEC-101` registrada. **Falta** la QA del usuario y la fusión en `develop` con la de Facturas como tabla |

**Mensajes sugeridos:** `fix(billing): peso del resumen del depósito con la regla de Comercio Exterior (plan del peso del resumen, BE-1)` y `fix(billing): peso nulo del resumen del depósito como «—» (plan del peso del resumen, FE-1)`.

**Ramas:** según P2. El checkout principal del frontend tiene el `nuxt dev` de 3000 en `ac/facturas-tabla-maestro-detalle`; con P2 = B, las fases trabajan en un worktree del scratchpad.

## 6. QA (local, navegador)

Sobre `wmsdb`, con el API de la rama en 5281 (reiniciado tras BE-1) y `nuxt dev` en 3000. Los kilos esperados son los de la base local del 2026-12-07.

| Caso | Pasos | Esperado |
| --- | --- | --- |
| QA-PRD-01 | Pendientes → 2026BA00002 → «Mercancía»; y la fila expandida de una factura de almacenamiento de ese depósito | Ingresado 14.800 kg; existencia 3.700 kg (2 de 8); «Ingresó 8 · 14.800 kg» y «Saldo en bodega 2 · 3.700 kg»; el mismo «Entrada» que el detalle de Comercio Exterior |
| QA-PRD-02 | 2026BA00013 en Pendientes | Ingresado 96.050 kg, igual que Comercio Exterior |
| QA-PRD-03 | La fila expandida de una guía de salida de 2026EXP00001 | Saldo con su peso proporcional, no «0 kg»; la salida con su peso despachado |
| QA-PRD-04 | 2026BA00001 (dos productos y una entrada anulada) en Pendientes | Cada producto con «—» en el peso; el total «Ingresó» 17.700 kg, sin la entrada anulada (P3 = A); saldo y despachado del total con «—» |
| QA-PRD-05 | Un depósito de un producto sin peso de mercancía (2026BA00009 o 2026EXP00002) | «—» en todos los pesos, ninguno en «0 kg»; el nacionalizado, si hay levantes, con su peso |
| QA-PRD-06 | Con P1 = A, un depósito migrado: en `wms_capacitacion` (5296/3016) o con `LegacyMerchandiseWeightKg` puesto en un depósito de prueba de `wmsdb` | «Ingresó» con el peso del legacy y la existencia en proporción |
| QA-PRD-07 | Tema oscuro y ventana de 1280 px en el panel y en la fila expandida | «—» alineado a la derecha como los números; sin cambios de ancho |

## 7. Riesgos

- **Contrato no aditivo:** un frontend sin FE-1 frente a un backend con BE-1 falla al leer el resumen de un depósito sin peso («No se pudo cargar…» en el panel y en la fila). BE-1 y FE-1 se fusionan juntos; en staging se despliegan juntos.
- **Dos pesos distintos en la misma vista:** «Ingresó» es el peso de mercancía (el de Comercio Exterior y la facturación); la columna «Peso neto» de «Entradas» es el neto efectivo o físico (`DEC-057`). Pueden diferir (repesaje, manifiesto). Ya era así en Comercio Exterior; no se unifican aquí.
- **La regla depende del respaldo:** como ninguna línea tiene peso, todo sale del peso del depósito, y los de varios productos quedan con «—» por producto. Si un flujo futuro llena `NetWeight` por línea, la regla ya lo prefiere, igual que Comercio Exterior.
- **Peso del legacy (P1 = A):** el resumen mostraría un peso que Comercio Exterior no muestra para el mismo depósito migrado. Queda escrito en `DEC-101`.
- **Cambio en Levantes (D4):** la extracción de `DepositEntryWeight` toca `ReleaseDepositRules`; sus pruebas de hoy deben quedar iguales, sin editarlas.

## 8. Resultados de la QA (fase I)

QA en local el 2026-12-07 sobre `wmsdb` (Docker, 5433), con el API de la rama en 5281 (BE `3c3065f9`, arrancado tras BE-1) y `nuxt dev` en 3000 (FE `da1f0b8`), como Administrador. Evidencias en `evidencias-peso-resumen-deposito/` (prefijo `qa-NN-`).

**Cómo se vieron los depósitos que no están en Pendientes.** En `wmsdb`, «Depósitos por facturar» lista solo 2026EXP00001 y 2026INSP00001 (los demás no tienen cliente o tipo de mercancía), y el panel no abre un depósito que no esté en la lista (`?id=` lo ignora). 2026BA00002 y 2026BA00013 se vieron en la fila expandida de sus facturas de almacenamiento. 2026BA00001 y 2026BA00009 no tienen facturas ni están pendientes: se vieron con la respuesta real del API para ese depósito, redirigida en el navegador desde la petición del resumen del depósito que la pantalla abría (2026EXP00001 en Pendientes; 2026BA00002 en la fila de la factura 234234, con el `warehouseStorageId` de la respuesta igualado al de la fila). El código y la base no cambiaron para eso. En esas capturas el título del panel sigue siendo el de la fila de la lista (2026EXP00001); el cuerpo, el manifiesto y las entradas son los del depósito redirigido.

| Caso | Resultado | Evidencia y notas |
| --- | --- | --- |
| QA-PRD-01 | PASA | Fila expandida de la factura de almacenamiento 234234 (2026BA00002): «Ingresó 8 · 14.800 kg» y «Saldo en bodega 2 · 3.700 kg». Comercio Exterior, «Entrada 14.800» kg; Levantes, «8 · 14.800,00 kg». Por el API: despachado 6 · 11.100 kg; salidas 5.550, 1.850, 1.850 y 1.850 kg. `qa-01-facturas-almacenamiento-ba00002.jpg`, `qa-01-comercio-exterior-ba00002.jpg`, `qa-01-02-levantes-ba00002-ba00013.jpg`. No está en Pendientes (arriba) |
| QA-PRD-02 | PASA | Fila expandida de la factura 234234234 (2026BA00013): «Ingresó 1.920 · 96.050 kg», «Saldo en bodega 935 · 46.774,35 kg». Comercio Exterior, «Entrada 96.050»; Levantes, «1.920 · 96.050,00 kg». `qa-02-facturas-almacenamiento-ba00013.jpg`, `qa-02-comercio-exterior-ba00013.png`. No está en Pendientes |
| QA-PRD-03 | PASA | Fila expandida de la guía 2026S00009 (salida 2026SM00013, 2026EXP00001): «Saldo en bodega 2 · 2.000 kg». En Pendientes, «Mercancía» con «Ingresado 20 · 20.000 kg» y existencia «2 · 2.000 kg» (nacionalizado y por nacionalizar en «—» por ser exportación, como antes); «Salidas» con 5.000, 12.000 y 1.000 kg. `qa-03-*.jpg` |
| QA-PRD-04 | PASA | 2026BA00001 (respuesta real redirigida): en el panel, «—» en el peso de cada producto (Arroz 8, Cebolla 2), total «Ingresado 17.700 kg» sin la entrada anulada, por nacionalizar y existencia del total en «—», nacionalizado «0 kg». En la fila expandida de Facturas, «Ingresó 17.700 kg» y «Saldo en bodega —». `qa-04-*` |
| QA-PRD-05 | PASA | 2026BA00009, un producto sin peso de mercancía (respuesta real redirigida): en el panel, «5 · —» en ingresado, por nacionalizar y existencia, y en sus totales; en la fila expandida, «Ingresó 5 · —» y «Saldo en bodega 5 · —». Ningún peso en «0 kg» salvo el nacionalizado («0 · 0 kg»: sin levantes, D5 lo deja conocido). `qa-05-*` |
| QA-PRD-06 | PASA | `LegacyMerchandiseWeightKg` = 5.000 puesto un momento en 2026EXP00001 de `wmsdb` (`UPDATE` directo) y quitado después (vuelve a nulo; ningún depósito de `wmsdb` queda con peso del legacy). Pendientes: «Ingresado 20 · 25.000 kg» (20.000 de entradas + 5.000) y existencia «2 · 2.500 kg»; por el API, despachado 22.500 kg y salidas 6.250, 15.000 y 1.250 kg. Tras revertir, 20.000 kg. `qa-06-pendientes-exp00001-con-peso-legacy.jpg`. No se usó `wms_capacitacion` |
| QA-PRD-07 | PASA | Tema oscuro a 1280 px. Panel (2026BA00001): los «—» de peso con `text-align: right` y `align-items: flex-end`, como los números; la tabla mide 601 px en su contenedor de 601 px. Fila expandida (2026BA00009): «5 · —»; la página mide 1265 px de ancho en 1280, sin desplazamiento horizontal. `qa-04-07-pendientes-ba00001-oscuro-1280.jpg`, `qa-05-07-facturas-fila-ba00009-oscuro-1280.jpg` |

Sin defectos del plan; no hubo correcciones de código en la fase I.

**Observaciones (no bloquean; para la QA del usuario):**
- Con los datos de `wmsdb`, el usuario no puede ver en Pendientes los depósitos de varios productos ni los sin peso: no están por facturar. Para verlos sin redirección haría falta asignarles cliente y tipo de mercancía en Comercio Exterior, lo que abre su período.
- En la fila expandida de 2026BA00009, el pie de «Entradas del depósito» dice «Peso neto 0 kg» porque su entrada no tiene peso neto ni físico. Es el peso de «Entradas» (`DEC-057`), que D9 deja igual.

**Suite completa (rama `ac/facturas-tabla-maestro-detalle`).**

| Compuerta | Antes (cierre de Facturas como tabla, fase I) | Ahora (BE `3c3065f9`, FE `da1f0b8`) |
| --- | --- | --- |
| FE `yarn test` | 229 archivos, 1476 pruebas en verde | 229 archivos, 1478 pruebas en verde |
| FE `yarn typecheck` | sin errores | sin errores (solo el aviso conocido de `vue-router/volar`) |
| FE `yarn lint` | 207 problemas (57 errores, 150 avisos); `develop` 57 errores | 207 problemas (57 errores, 150 avisos) |
| FE `yarn build` | correcto | correcto |
| BE `dotnet build Wms.sln` | sin errores (34 avisos) | sin errores (34 avisos) |
| BE `Wms.Tests` | 3522 en verde | 3528 en verde |
| BE `Wms.IntegrationTests` | 1195 en verde | 1197 en verde (7 min 45 s) |

La suite del frontend corrió en un worktree del scratchpad sobre FE `da1f0b8`, para no tocar el `nuxt dev` de 3000. **Falta:** la QA del usuario en local, junto con la de Facturas como tabla, y con su aprobación la fusión `--no-ff` de las dos ramas en `develop` (BE y FE juntos: el contrato C-PRD-01 no es aditivo).
