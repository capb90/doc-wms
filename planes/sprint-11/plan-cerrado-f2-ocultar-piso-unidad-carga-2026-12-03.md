# Plan cerrado — Fase 2 · Ocultar el «Mínimo por unidad de carga» en el formulario de tarifas

> **Fecha:** 3 de diciembre de 2026. **Estado:** Aprobado por el usuario el 2026-12-03 («Apruebo el plan»). **Ejecutado y cerrado el 2026-12-03:** FE-1 (FE `d8b99a6`) quedó fusionada en `fase-2` (FE `1f52b9f`); `DEC-092` registrada. Resultados en §6.
> **Origen:** pedido del usuario del 2026-12-03, al preparar la capacitación de facturación: «Plan para ocultarlo». Antes de eso, la revisión de la hoja de convenios (`D/levantamiento_staging/CONVENIO 23-24-25-26.xlsx`) mostró que **ningún convenio pacta un mínimo por contenedor o por tanquero**. Los textos «X CONTENEDOR» y «X Tanquero» de la hoja son tarifas por unidad (`PER_CARGO_UNIT`). Los montos entre paréntesis, «(… TODO INCLUIDO)», son la tarifa más la papelería, no un mínimo. El parámetro nació en el sistema (WMS-32, D31), sin respaldo en la hoja.
> **Base:** FE `fase-2` `7c7c36d`, sin cambios locales. Docs `main` `30280e4`. Rama: `f2/ui-ocultar-piso-unidad-carga`.
> **Alcance:** solo frontend y documentos. Sin cambios de backend, de contrato, de esquema ni de datos. El motor (`StorageMinimumFloor`) sigue igual y cobra el piso si una tarifa ya lo trae.
> **Rutas:** relativas a `code_workspace/`. Prefijos: `F/` = `Frontend/wms/app/`; `FT/` = `Frontend/wms/test/`; `B/` = `Backend/wms-api/`; `D/` = `docs/`.

---

## 0. Instrucciones para el ejecutor

1. **Lecturas mínimas:** `Frontend/wms/AGENTS.md`, `D/procesos/flujo-de-trabajo-agentes.md` y este plan completo.
2. **Rama y git:**
   - Crea `f2/ui-ocultar-piso-unidad-carga` desde `fase-2` y haz push de la rama.
   - Con las compuertas en verde, fusiona en `fase-2` con `--no-ff` y haz push. Sin `push --force`.
   - En `docs` (`main`), commit y push de este plan, del índice y de la decisión.
3. **Líneas citadas:** son de `7c7c36d`. Si el código no coincide con lo que dice este plan, pregunta en un solo mensaje.
4. **Verificación en navegador:** backend local y `yarn dev`, con el rol de Facturación o Admin.

---

## 1. Decisiones

| # | Decisión | Fuente |
| --- | --- | --- |
| D1 | **Ocultar, no eliminar.** <br>• **Qué sigue igual:** el parámetro `minimumPerCargoUnit` sigue en el esquema sembrado (`B/Wms.Infrastructure/Persistence/SeedDataExtensions.cs:406-479`), en las seis calculadoras, en la vista previa (`PreviewFormulaHandler.cs:138-144`), en el reajuste anual (`TariffAdjustment`) y en la regla de magnitud única (`StorageMagnitudeRules.cs:84`). <br>• **Qué cambia:** solo deja de ofrecerse al crear o editar una tarifa en el frontend. <br>• **Para volver a mostrarlo:** basta con cambiar las constantes de D2 y D4 | Usuario, 2026-12-03, entre «ocultarlo del formulario» y «eliminarlo del todo» |
| D2 | **Cuándo se ve el campo en el formulario** (`F/features/rates/components/TariffParameterForm.vue:58`, computado `shown`). <br>• **Regla:** «Mínimo por unidad de carga» se ve solo si la tarifa abierta ya trae un valor. <br>• **Si el usuario lo borra:** el campo sigue visible hasta cerrar el formulario, para que no desaparezca mientras escribe. <br>• **Si la tarifa se abre vacía:** el campo no aparece nunca en esa edición. <br>• **Implementación:** <br>  – un conjunto que solo crece (`offeredOnce`), alimentado por un `watch` inmediato sobre `model`, para cubrir los valores que llegan después de montar el componente; <br>  – la clave, en una constante exportada de `F/features/rates/utils/formula-form.ts`: `HIDDEN_UNLESS_SET = new Set(["minimumPerCargoUnit"])`, junto a una función pura `isParameterOffered(formula, param, values, offeredOnce)` | Diseño de este plan: así no se pierde el valor de una tarifa que ya lo tiene (las tarifas de QA lo usan, p. ej. la del caso F6-FOR-013) |
| D3 | **Lo que no se borra al guardar.** `parametersForSubmit` (`F/features/rates/utils/formula-parameters.ts:86-101`) recorre el esquema y no la vista, así que un valor oculto que vino de la tarifa se reenvía tal cual. No se cambia. Con D2, además, todo valor existente queda visible | Código citado |
| D4 | **La casilla «El mínimo incluye IVA» sigue al piso en tres fórmulas.** <br>• **Dónde:** `PER_CARGO_UNIT`, `PER_UOM` y `FIXED`. <br>• **Por qué:** esas fórmulas no tienen mínimo propio, y la casilla solo gobierna el piso (`B/Wms.Application/Billing/Calculators/FixedFormulaCalculator.cs:21`, `StorageMinimumFloor.cs:7-12`, `QuotedRate.cs:5-9`). <br>• **Regla:** en esas tres fórmulas, la casilla se ve solo cuando se ve el piso (D2). <br>• **Implementación:** la constante `VAT_FOLLOWS_FLOOR = new Set(["PER_CARGO_UNIT", "PER_UOM", "FIXED"])` en `formula-form.ts`. <br>• **Donde se queda:** en `PERCENTAGE_OF_VALUE`, `PERCENTAGE_OF_VALUE_PRORATED` y `WEIGHT_THRESHOLD`, porque gobierna su «Mínimo a cobrar» | Código citado; sin esto quedaría una casilla que no cambia nada |
| D5 | **«Guía de fórmulas»** (`F/features/rates/utils/formula-guide.ts`). <br>• **Parámetros:** `formulaGuideItems` (`:275-290`) deja fuera `minimumPerCargoUnit` en las seis fórmulas, y `minimumIncludesVat` en las tres de D4. <br>• **Avisos:** sale el primer aviso de `FORMULA_GUIDE_NOTES` (`:296`), el del piso. <br>• **Lo que se queda:** `FORMULA_PARAMETER_HELP` (`:146-185`) conserva los textos, porque el ⓘ los usa cuando el campo se ve (D2) y la prueba «explica cada parámetro de la siembra» (`FT/unit/rates/formula-guide.spec.ts:46`) sigue valiendo | Usuario |
| D6 | **Lo que no cambia:** <br>• el simulador: en `FIXED`, las unidades y los vehículos ya se habilitan solo si hay piso (`formula-parameters.ts:117`); <br>• la lectura de la tarifa y del modelo: `modelParameterRows` (`F/features/rates/utils/tariff-model.ts:164-165`) ya muestra solo los parámetros con valor; <br>• el reajuste anual: su vista previa lista solo los valores que trae cada tarifa; <br>• la plantilla de carga de convenios: no tiene columna para el piso (`B/Wms.Application/Agreements/Import/AgreementTemplateWorkbook.cs`); <br>• el backend completo | Código citado |
| D7 | **Decisión nueva `DEC-092`** en `D/contexto/decisiones.md`: «El "Mínimo por unidad de carga" se oculta en el formulario de tarifas; el motor lo conserva». Recoge D1, D2 y D4, la evidencia de la hoja y cómo volver a mostrarlo. El rango del índice pasa de `DEC-080…091` a `DEC-080…092` | `flujo-de-trabajo-agentes.md` §7 |
| D8 | **Pregunta abierta para Facturación**, que no bloquea el plan: si algún cliente tiene pactado un mínimo por contenedor, por tanquero o por bultos que no esté en la hoja. Si alguno lo tiene, se revierte D2 y D4 con las constantes de D1 | Respuesta del 2026-12-03 en la sesión de preparación de la capacitación |

---

## 2. Archivos que se tocan

| Archivo | Cambio |
| --- | --- |
| `F/features/rates/utils/formula-form.ts` | D2, D4: constantes `HIDDEN_UNLESS_SET` y `VAT_FOLLOWS_FLOOR` y función pura `isParameterOffered` |
| `F/features/rates/components/TariffParameterForm.vue` | D2: `offeredOnce`, el `watch` y el filtro en `shown` (`:58`); el comentario de cabecera menciona la regla |
| `F/features/rates/utils/formula-guide.ts` | D5 |
| `FT/unit/rates/formula-form.spec.ts` | `isParameterOffered`: <br>• vacío → oculto; <br>• con valor → visible; <br>• `offeredOnce` lo mantiene visible tras borrarlo; <br>• la casilla de IVA en `FIXED` sigue al piso; <br>• en `PERCENTAGE_OF_VALUE` la casilla se ve siempre |
| `FT/components/rates/TariffParameterForm.spec.ts` | Ajusta la prueba de `:48` («Porcentaje del valor» agrupa los opcionales), que hoy espera el piso. Suma dos casos: <br>• `FIXED` vacío no muestra «Reglas del mínimo»; <br>• `FIXED` con piso cargado muestra el piso y la casilla, y emite el valor al guardar |
| `FT/unit/rates/formula-guide.spec.ts` | `:88` deja de esperar «Mínimo por unidad de carga ($) (opcional)» y pasa a esperar que no esté. Comprueba que `FIXED` no lista la casilla de IVA |
| `FT/components/rates/FormulaGuideDrawer.spec.ts` | Solo si alguna prueba cuenta los avisos o los parámetros |
| `D/contexto/decisiones.md`; `D/planes/README.md`; este plan | D7 y el estado |

---

## 3. Fase única · FE-1

**Orden:**
1. Rama (§0.2).
2. `formula-form.ts` y su prueba unitaria (D2, D4).
3. `TariffParameterForm.vue` y su prueba de componente (D2, D3).
4. `formula-guide.ts` y su prueba (D5).
5. Compuertas, verificación en navegador, commit, push y fusión.
6. Documentos (D7) y estado.

**Verificación en navegador** (Clientes y acuerdos › una tarifa de Almacenamiento):
- Nueva tarifa con «Tarifa fija», «Por cantidad (embalaje)» y «Porcentaje del valor (prorrateado)»: no aparece «Mínimo por unidad de carga». En las dos primeras tampoco aparece «Reglas del mínimo». En la tercera sigue «El mínimo incluye IVA».
- Una tarifa local que ya traiga `minimumPerCargoUnit` (si no hay, crearla antes del cambio desde `fase-2`): el campo y la casilla se ven con su valor. Al guardar sin tocar nada, el valor sigue en la tarifa.
- Guía de fórmulas: ninguna fórmula lista el piso, y el aviso del piso no está.
- Capturas a 1440 px en tema claro.

**Compuertas:**
- `yarn build` con código 0.
- `yarn test` en verde, con el número de pruebas antes y después.
- `yarn lint` con igual o menos errores que en `7c7c36d` y cero errores en las líneas tocadas.

**Commit FE (sugerido):** `feat(rates): ocultar el mínimo por unidad de carga en el formulario de tarifas (DEC-092, DEC-080)`. Fusión: `merge: ocultar el mínimo por unidad de carga en fase-2 (DEC-092, DEC-081)`.

**Riesgos:**
- Una tarifa con piso que se edita sigue mostrándolo. Es lo esperado (D2), no un defecto.
- Si Facturación confirma un cliente con ese mínimo (D8), se revierte con las constantes de D1.

**Criterio de salida:** compuertas en verde, las tres verificaciones del navegador con captura, la fusión en `fase-2` y `DEC-092` registrada.

---

## 4. Fuera de este plan

- Quitar el parámetro del backend, de la semilla y de los datos. Se reevalúa con la respuesta de D8.
- La guía de capacitación de facturación (artefacto aparte, fuera de los repos). Se actualiza en la misma sesión, una vez fusionado el cambio, para decir que el campo ya no se ofrece.

---

## 5. Estado

| Fase | Estado | Commits |
| --- | --- | --- |
| FE-1 | Ejecutado y fusionado en `fase-2` el 2026-12-03 | FE `d8b99a6` (rama `f2/ui-ocultar-piso-unidad-carga`); fusión `1f52b9f` |

---

## 6. Resultados de FE-1

**Compuertas** (base `7c7c36d` → final `d8b99a6`):

| Compuerta | Antes | Después |
| --- | --- | --- |
| `yarn test` | 1393 pruebas en verde | 1399 en 220 archivos, en verde (+6: 3 de `isParameterOffered` y 3 del componente) |
| `yarn lint` | 979 problemas (413 errores, 566 avisos) | 979 (413, 566); ninguno en las líneas tocadas |
| `yarn build` | — | Código 0 |

**Verificación en navegador** (local, Admin, 1440 px, tema oscuro, que era el elegido en la sesión; capturas en `evidencias-ocultar-piso-unidad-carga/`):
- **Tarifa sin piso** («Fijo», cliente de prueba): solo «Tarifa», sin «Reglas del mínimo». Al pasarla a «Por cantidad (embalaje)» sigue igual (`01-fija-sin-piso.jpg`).
- **«Porcentaje del valor (prorrateado)»:** «No cobrar mínimo desde el valor» y «El mínimo incluye IVA», sin el piso (`03-porcentaje-prorrateado.jpg`).
- **Tarifa que ya trae el piso** («Fijo» con `minimumPerCargoUnit` 0): se ven el piso y la casilla (`02-fija-con-piso-existente.jpg`). Al guardarla sin cambios, la base conserva el valor.
- **Guía de fórmulas:** no menciona el piso en ninguna parte; «Fijo», «Por unidad de carga» y «Por cantidad» no listan la casilla de IVA (`04-guia-de-formulas.jpg`).
- **Consola:** sin errores nuevos (un 401 de la carga inicial, antes de renovar la sesión).

**Datos locales:** tres tarifas de cliente traen el piso (todas «Fijo»); ninguna tarifa base ni ningún modelo lo trae.
