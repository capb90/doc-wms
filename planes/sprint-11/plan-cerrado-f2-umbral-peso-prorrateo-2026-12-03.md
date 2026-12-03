# Plan cerrado — Fase 2 · Prorrateo por saldo en «Por umbral de peso (perecederos)»

> **Fecha:** 3 de diciembre de 2026. **Estado:** Aprobado por el usuario el 2026-12-03 («Apruebo el plan»). Ejecutado: BE-1 y FE-1 fusionadas en `fase-2` (§6).
> **Origen:** hallazgo del cotejo de la facturación con el legacy (`analisis/cotejo-facturacion-legacy-v2-2026-12-03.md` §6). El usuario pidió el plan («Sí, prepara el plan») y decidió las dos reglas el 2026-12-03:
> - prorrateo **activo por omisión**;
> - el umbral se compara con el **peso prorrateado**.
>
> **Corrección del hallazgo:** el informe decía «las fórmulas por peso». En el código, «Por tonelada o kilo con mínimo» (`WEIGHT_RATE_MINIMUM`) y «Por tramos» por peso (`TIERED`) **ya prorratean** con «Prorratear por saldo», activo por omisión (F07 D13). La única que cobra el peso completo en cada período es **«Por umbral de peso» (`WEIGHT_THRESHOLD`)**, y las 12 facturas del cotejo son de esa fórmula.
> **Base:** BE `fase-2` `cbd264af`, FE `fase-2` `cfb228d`. Docs `main` `def968e`. Rama en los dos repos: `f2/bill-umbral-peso-prorrateo`.
> **Alcance:**
> - un parámetro nuevo en el esquema de una fórmula, con su migración de semilla;
> - el calculador, la explicación del simulador y las entradas del simulador;
> - en el frontend, solo los textos de la guía de fórmulas.
>
> Sin cambios de contrato del API ni de datos guardados.
> **Rutas:** relativas a `code_workspace/`. Prefijos: `B/` = `Backend/wms-api/`; `BT/` = `Backend/wms-api/Wms.Tests/`; `F/` = `Frontend/wms/app/`; `FT/` = `Frontend/wms/test/`; `D/` = `docs/`.

---

## 0. Instrucciones para el ejecutor

1. **Lecturas mínimas:** `Backend/wms-api/AGENTS.md`, `Frontend/wms/AGENTS.md`, `D/procesos/flujo-de-trabajo-agentes.md` y este plan completo.
2. **Una fase por instrucción del usuario:** BE-1, después FE-1.
3. **Rama y git:**
   - **Crear la rama:** `f2/bill-umbral-peso-prorrateo` desde `fase-2` en el repo de la fase, con push.
   - **Fusionar:** con las compuertas en verde, en `fase-2` con `--no-ff` y push. Sin `push --force`.
   - **Docs:** en `D/` (`main`), commit y push de este plan, del índice, de la decisión y del informe corregido.
4. **Migración:** solo con `dotnet ef migrations add … --project Wms.Infrastructure --startup-project Wms.Api` y `dotnet ef database update` contra la base local. Va en el mismo commit que el código.
5. **Líneas citadas:** son de `cbd264af` y `cfb228d`. Si el código no coincide con lo que dice este plan, pregunta en un solo mensaje.

---

## 1. Decisiones

| # | Decisión | Fuente |
| --- | --- | --- |
| D1 | **«Por umbral de peso» lleva «Prorratear por saldo»** (`prorated`), como las otras fórmulas por peso (F07 D13). <br>• **Activo:** el peso del período = peso de mercancía del depósito × saldo ÷ ingresado, acotado a [0, 1] (`FormulaProration.Fraction`, `B/Wms.Application/Billing/Calculators/FormulaProration.cs`). <br>• **Inactivo:** el peso completo, como hoy. <br>• **Primer período:** saldo = ingresado, así que cobra igual que hoy. <br>• **Sin saldo o sin ingresado:** no prorratea (fracción 1). Es el caso del simulador sin esos datos. | Usuario, 2026-12-03 |
| D2 | **Por omisión, activo** (`DefaultValue = "true"`, y `FormulaParameterReader.Prorated` ya devuelve `true` sin el parámetro). <br>• Las tarifas que ya existan con esta fórmula prorratean sin editarlas. <br>• En la carga de acuerdos de 2026 (T-1 ter) ningún modelo la usa: los perecederos van como «Por tonelada o kilo con mínimo», que ya prorratea. | Usuario: «Activo (Recomendado)» |
| D3 | **El umbral se compara con el peso prorrateado.** Si el saldo deja el peso del período por debajo del umbral, se cobra el mínimo. Si no, peso prorrateado × tarifa por kg. El piso por unidad de carga (`StorageMinimumFloor`) sigue igual, después. | Usuario: «Peso prorrateado (Recomendado)» |
| D4 | **Backend:** <br>• **Semilla:** en `B/Wms.Infrastructure/Persistence/SeedDataExtensions.cs:469-481`, el esquema de `WEIGHT_THRESHOLD` suma, al final, la misma línea de `prorated` de `WEIGHT_RATE_MINIMUM` (`:552`): «Prorratear por saldo», `UiHint = "boolean"`, `DefaultValue = "true"`, no obligatorio. <br>• **Migración:** `AddWeightThresholdProrated`, que solo actualiza el JSON del esquema sembrado. <br>• **Calculador** (`B/Wms.Application/Billing/Calculators/WeightThresholdFormulaCalculator.cs:25-53`): `weight = MerchandiseWeightKg × FormulaProration.Fraction(FormulaParameterReader.Prorated(parameters), context)`, y con ese peso la comparación de D3. `ValidateParameters` (`:55`) valida `prorated` con `FormulaParameterReader.Prorated`. Se actualiza el resumen (`:7-11`). <br>• **Explicación del simulador** (`B/Wms.Application/Billing/Queries/PreviewFormula/PreviewFormulaHandler.cs:257-269`): el texto «Se cobró … por kg sobre …» muestra el peso prorrateado y agrega `ProrationText` (`:233-239`), como «Por tonelada o kilo con mínimo». El del mínimo dice «por debajo de {umbral}», igual que hoy. <br>• **Entradas del simulador** (`B/Wms.Application/FormulaTypes/Common/FormulaSimulatorInputs.cs:38`): `[MerchandiseWeightKg, Quantity, BaseQuantity]`. <br>• **Resumen de `StorageMerchandiseWeight`** (`B/Wms.Application/Billing/Common/Services/StorageMerchandiseWeight.cs:3-7`): una línea que diga que el peso es el del depósito y que las fórmulas con «Prorratear por saldo» lo multiplican por saldo ÷ ingresado. <br>• **`StorageBillingService`:** no cambia; ya pasa `Quantity` = cantidad facturable y `BaseQuantity` = recibido del grupo (`B/Wms.Application/Billing/Common/Services/StorageBillingService.cs:200-218`) | Código citado |
| D5 | **Frontend: solo textos.** El formulario y el simulador ya leen el esquema: la casilla aparece sola, y las cantidades del simulador se habilitan con `prorated` (`F/features/rates/utils/formula-parameters.ts:112-114`). En `F/features/rates/utils/formula-guide.ts`: <br>• **`WEIGHT_THRESHOLD`, cómo cobra** (`:75-82`): «Por el peso de la mercancía del período (prorrateado por saldo, salvo que se desmarque): por debajo del umbral, el mínimo; desde el umbral, la tarifa por cada kilo». La expresión dice «peso del período». El ejemplo suma una renovación con la mitad del saldo. <br>• **`WEIGHT_THRESHOLD`, parámetros** (`:182-188`): `prorated: PRORATED_WEIGHT`, como `WEIGHT_RATE_MINIMUM` (`:219`). <br>• **`tariff-summary.ts`:** no cambia, porque tampoco muestra el prorrateo de las otras fórmulas por peso | Código citado |
| D6 | **Decisión nueva `DEC-093`** en `D/contexto/decisiones.md`: «"Por umbral de peso (perecederos)" prorratea el peso por saldo, activo por omisión, y compara el umbral con el peso prorrateado» (2026-12-03), con la referencia a F07 D13 y a este plan | Flujo de trabajo |
| D7 | **Corregir el informe del cotejo** (`D/analisis/cotejo-facturacion-legacy-v2-2026-12-03.md`): <br>• **§1, punto 4, y §6, hallazgo 2:** solo «Por umbral de peso» cobra el peso completo; las otras dos fórmulas por peso ya prorratean. <br>• **Seguimiento:** el hallazgo 2 remite a `DEC-093` y a este plan | Revisión del código |

---

## 2. Archivos que se tocan

| Archivo | Fase | Decisión |
| --- | --- | --- |
| `B/Wms.Infrastructure/Persistence/SeedDataExtensions.cs` y la migración nueva (con su `Designer` y el snapshot, generados) | BE-1 | D4 |
| `B/Wms.Application/Billing/Calculators/WeightThresholdFormulaCalculator.cs` | BE-1 | D1, D3, D4 |
| `B/Wms.Application/Billing/Queries/PreviewFormula/PreviewFormulaHandler.cs` | BE-1 | D4 |
| `B/Wms.Application/FormulaTypes/Common/FormulaSimulatorInputs.cs` | BE-1 | D4 |
| `B/Wms.Application/Billing/Common/Services/StorageMerchandiseWeight.cs` (solo el resumen) | BE-1 | D4 |
| `BT/Billing/Calculators/WeightThresholdFormulaCalculatorTests.cs`, `BT/Billing/Queries/PreviewFormulaHandlerTests.cs` y `BT/Agreements/TariffAdjustmentTests.cs:26` | BE-1 | §3 |
| `F/features/rates/utils/formula-guide.ts` y `FT/unit/rates/formula-guide.spec.ts` | FE-1 | D5 |
| `D/contexto/decisiones.md`, `D/analisis/cotejo-facturacion-legacy-v2-2026-12-03.md`, `D/planes/README.md`, este plan | BE-1 y FE-1 | D6, D7 |

---

## 3. Fase BE-1 · Backend

**Orden:**
1. Rama (§0.3).
2. **Pruebas primero**, en `BT/Billing/Calculators/WeightThresholdFormulaCalculatorTests.cs`. Umbral 12.000 kg, mínimo $50.000 con IVA y $2,5/kg:
   - primer período, 20.000 kg con saldo = ingresado: 20.000 × 2,5;
   - renovación con saldo 60 %: 12.000 kg, se cobra por kilo (12.000 × 2,5 = $30.000, sin mínimo);
   - renovación con saldo 50 %: 10.000 kg, se cobra el mínimo (D3);
   - con `prorated = "false"`: el peso completo, como hoy;
   - sin el parámetro: prorratea (D2);
   - `prorated` con un valor que no es booleano: error de validación;
   - sin `Quantity` o sin `BaseQuantity`: el peso completo.
3. Calculador, simulador y entradas del simulador (D4). Las pruebas de la explicación, en `BT/Billing/Queries/PreviewFormulaHandlerTests.cs`, verifican:
   - el peso prorrateado;
   - el texto «, prorrateado por saldo (50 %)».
4. Semilla y migración (D4). Después, `dotnet ef migrations has-pending-model-changes`, que debe salir limpio.
5. **Pruebas del esquema:**
   - `FormulaSchemaCalculatorParityTests` en verde: compara el esquema con el calculador.
   - En `BT/Agreements/TariffAdjustmentTests.cs:26`, `prorated` se suma a las claves que el ajuste de tarifas no toca, como en `WEIGHT_RATE_MINIMUM` (`:30`).
6. Compuertas, commit, push y fusión.
7. **Docs:** D6 y D7, la fila en `D/planes/README.md` y el estado de BE-1 en §6.

**Compuertas:**
- `dotnet build Wms.sln` sin errores.
- `dotnet test Wms.Tests` en verde, con el número de pruebas antes y después.
- `dotnet test Wms.IntegrationTests` en verde, con el número de pruebas antes y después. Incluye `MerchandiseWeightBillingTests`.
- `dotnet ef migrations has-pending-model-changes` limpio y la migración aplicada en la base local `wmsdb`.

**Verificación en el API local** (5281, después de reiniciarlo):
- `GET /api/v1/FormulaType`: `WEIGHT_THRESHOLD` trae `prorated`.
- `POST /api/v1/billing/formula-preview` con `WEIGHT_THRESHOLD`, 75.110 kg, `quantity` 993 y `baseQuantity` 1.493: cobra sobre 49.956 kg, con «prorrateado por saldo (66,5104 %)». Es el caso del cotejo.

**Commit BE (sugerido):** `feat(billing): prorratear por saldo el peso de «Por umbral de peso» (DEC-093, DEC-080)`. Fusión: `merge: prorrateo por saldo en «Por umbral de peso» en fase-2 (DEC-093, DEC-081)`.

**Riesgos:**
- Una tarifa existente con esta fórmula cambia de valor en sus renovaciones sin editarla. Es lo decidido (D2). En la carga de 2026 no hay ninguna.
- Un borrador de renovación abierto se recalcula con el peso prorrateado si se recalcula después del cambio. Es lo esperado.

**Criterio de salida:** compuertas en verde, la verificación en el API, la fusión en `fase-2` y `DEC-093` registrada.

---

## 4. Fase FE-1 · Guía de fórmulas

**Orden:**
1. Rama (§0.3).
2. `formula-guide.ts` y su prueba (D5).
3. Compuertas, verificación en el navegador, commit, push y fusión.
4. Estado de FE-1 en §6.

**Verificación en el navegador** (Tarifas y acuerdos, con el API local de BE-1):
- **Formulario:** una tarifa nueva «Por umbral de peso» muestra «Prorratear por saldo» marcada.
- **Simulador:** con la casilla marcada, habilita la cantidad y lo ingresado. Con 75.110 kg, 993 y 1.493, el resultado coincide con la verificación de BE-1.
- **Guía de fórmulas:** «Por umbral de peso» trae el texto, el ejemplo y el parámetro nuevos.
- **Capturas:** a 1440 px, en tema claro.

**Compuertas:**
- `yarn build` con código 0.
- `yarn test` en verde, con el número de pruebas antes y después.
- `yarn lint` con igual o menos errores que en `cfb228d` y cero en las líneas tocadas.

**Commit FE (sugerido):** `docs(rates): «Por umbral de peso» prorratea por saldo en la guía de fórmulas (DEC-093, DEC-080)`. Fusión: `merge: guía de «Por umbral de peso» con prorrateo en fase-2 (DEC-093, DEC-081)`.

**Criterio de salida:** compuertas en verde, las tres verificaciones del navegador con captura y la fusión en `fase-2`.

---

## 5. Fuera de este plan

- **Cambiar de fórmula a los perecederos:** las tarifas que ya usan «Por tonelada o kilo con mínimo» se quedan como están.
- **Repartir el peso por producto con el peso declarado** (`WarehouseStorageProduct.GrossDeclaredWeight`): la fracción sigue siendo de cantidades (saldo ÷ ingresado), como en las otras fórmulas.
- **La guía de capacitación de facturación:** es un artefacto aparte, fuera de los repos. Su ficha «Por umbral de peso» se actualiza en la misma sesión, una vez fusionado FE-1.
- **Desplegar en staging:** pide la aprobación del usuario.

---

## 6. Estado

| Fase | Estado | Commits |
| --- | --- | --- |
| BE-1 | Ejecutada y fusionada en `fase-2` el 2026-12-03 | BE `74ccb0eb` (rama `f2/bill-umbral-peso-prorrateo`); fusión `4933a281` |
| FE-1 | Ejecutada y fusionada en `fase-2` el 2026-12-03 | FE `6a847ad` (rama `f2/bill-umbral-peso-prorrateo`); fusión `88d4c08` |

---

## 7. Resultados de BE-1

- **Pruebas unitarias:** `Wms.Tests` pasó de 3.455 a 3.467, todas en verde. Son 12 nuevas: 9 del calculador y 3 de la explicación del simulador. Además se ajustó la de claves de `TariffAdjustmentTests`.
- **Pruebas de integración:** `Wms.IntegrationTests`, 1.180 de 1.181. La que falló, `SettingsContractTests.ExchangeRate_List_SortsByToDate`, pasa sola: depende de las tasas de cambio que otras pruebas dejan en la base compartida. Llegó con la fusión de tasas de cambio (`cbd264af`) y no la toca este cambio. Queda como hallazgo aparte.
- **Migración:** `AddWeightThresholdProrated` solo hace `UpdateData` del esquema de `WEIGHT_THRESHOLD`. Está aplicada en `wmsdb` local y `has-pending-model-changes` sale limpio.
- **API local (5281):**
  - `GET FormulaType` trae `prorated` (por omisión `true`), y el simulador de la fórmula pide `merchandiseWeightKg`, `quantity` y `baseQuantity`.
  - El caso del cotejo (75.110 kg, saldo 993 de 1.493, umbral 12.000 kg, $2,5/kg) da $124.889,87 netos, $148.618,95 con IVA, con la explicación «Se cobró $ 3 por kg sobre 49.956 kg, prorrateado por saldo (66,5104 %)». Antes daba $223.452,25.
- **Observación fuera del plan:** la explicación redondea la tarifa por kilo a pesos enteros («$ 3» por $2,5), igual que antes del cambio. El importe sí usa $2,5.

---

## 8. Resultados de FE-1

- **Cambios:**
  - En `formula-guide.ts`, la entrada «Por umbral de peso» trae el prorrateo en «Cómo cobra», el «peso del período» en el cálculo y la renovación en el ejemplo.
  - La ayuda del parámetro `prorated` añade que el umbral se compara con el peso prorrateado.
  - El ⓘ del formulario muestra solo la primera frase, como todos los parámetros (D47 de F07). El texto completo está en la guía.
  - **Fuera de la lista del §2:** el fixture `FT/fixtures/rates/data/formula-types.ts` copia la semilla del backend. Se le añadieron las entradas `quantity` y `baseQuantity` y el parámetro `prorated`, que la prueba nueva necesita.
- **Pruebas:** `yarn test` pasó de 1.399 a 1.400, todas en verde (220 archivos). La nueva comprueba el texto, el ejemplo y la ayuda del parámetro.
- **Compilación y lint:** `yarn build` terminó con código 0. `yarn lint` da 413 errores y 566 avisos, igual que en `cfb228d`, y ninguno en los archivos tocados.
- **Navegador** (localhost:3000 con el API 5281, a 1440 px, tema claro; capturas en `evidencias-umbral-peso-prorrateo/`):
  - **Formulario:** un modelo nuevo «Por umbral de peso» muestra «Prorratear por saldo» encendido. El simulador pide peso, saldo e ingresado.
  - **Simulador:** con 12.000 kg de umbral, $ 50.000 de mínimo, $ 2,5 por kg, 75.110 kg, saldo 993 e ingresado 1.493, da $ 124.889,87 de subtotal y $ 148.618,95 en total. Es lo mismo que en BE-1 (`fe1-01-modelo-y-simulador.jpg`).
  - **Guía de fórmulas:** la entrada trae el texto, el ejemplo de la renovación y el parámetro nuevos (`fe1-02-guia-de-formulas.jpg`).
  - El modelo de prueba no se guardó.

