# Plan cerrado — `vue-tsc` como compuerta de tipos del frontend

> **Fecha:** 3 de diciembre de 2026. **Estado:** Ejecutado el 2026-12-03: FE-1 e I cerradas y fusionadas en `develop` (FE `6fc03af`, `DEC-096`; §5). Aprobado por el usuario el 2026-12-03 («Actua como orquestador y lanza las fases en una sesion nueva con Opus 5.5 Alto»), con las recomendaciones de P1 a P3 (§6). Las fases las ejecuta una sesión aparte; la sesión que escribió el plan las orquesta y revisa cada cierre.
> **Origen:** pregunta del usuario del 2026-12-03, durante la fase I de `plan-cerrado-ajustes-capacitacion-bascula-2026-12-03.md`: «¿Se puede agregar vue-tsc para evitar estos errores?». En FE-1 de ese plan, un `watchDebounced` con una tupla `as const` le pasaba al callback las funciones en vez de los valores. Nadie lo vio hasta FE-2, porque el proyecto no tiene `vue-tsc` y los tipos de los `.vue` no se comprueban en ninguna compuerta.
>
> **Base:**
> - **Frontend:** `develop` `b6480b6`.
> - **Docs:** `main` `9c6e337`.
>
> **Backend:** sin cambios. **Migración:** ninguna.
> **Rutas:** relativas a `code_workspace/`. `F/` = `Frontend/wms/`, `D/` = `docs/`.

---

## 0. Instrucciones para el ejecutor

1. **Una fase por instrucción del usuario,** en orden: FE-1 → I. Al cerrar cada fase: commit y push de la rama, estado en §5 y en `D/planes/README.md`, y reporte.
2. **Git** (`DEC-081`, fuera de la fase 2): rama `chore/vue-tsc-compuerta` desde `develop` en `F/`. Vuelve a `develop` con `--no-ff` en la fase I, después de sus compuertas. Los documentos van en `main`.
3. **Worktrees obligatorios mientras dure la capacitación.** El frontend de 3016 corre `nuxt dev` sobre `F/`, así que cada archivo editado ahí llega en caliente a los operarios. Se trabaja en un worktree del scratchpad y en `F/` no se cambia de rama, no se instala y no se compila hasta la fusión de la fase I.
4. **Paquetes:** `vue-tsc` ya se instaló una vez, con permiso del usuario, en el worktree de la medición. Instalarlo en el worktree de FE-1 entra en la aprobación de este plan. Cualquier otro paquete necesita un permiso aparte.
5. **Antes de editar,** confirma con grep las líneas citadas. Si el código no coincide, detente y pregunta con todas las dudas en un solo mensaje. Si un caso borde choca con una `Dn`, gana la `Dn` (`DEC-002`).

---

## 1. Medición (2026-12-03)

**Cómo se midió:** worktree de `F/` en `develop` `b6480b6`, con `vue-tsc` 3.3.14 (con permiso del usuario), TypeScript 5.9.3, Vue 3.5.35 y Nuxt 4.4.6. Se agregó el script `typecheck` = `nuxi typecheck`, que corre `vue-tsc -b --noEmit` sobre los cuatro `tsconfig` que genera Nuxt: `app`, `server`, `shared` y `node`. Todos tienen `strict` y `noUncheckedIndexedAccess`. Tarda unos 11 s.

**Resultado:** código 1, con **85 errores en 17 archivos**: 82 en `.vue` y 3 en `.ts`.

### 1.1 Por causa

| Grupo | Errores | Archivos | Causa |
| --- | --- | --- | --- |
| G1 — `aria-label` hacia una prop requerida `ariaLabel` | 56 | 6 | `vue-tsc` no traduce un atributo que es de HTML (`aria-*`, `data-*`) a la prop en camelCase de un componente. Es su regla (`getShouldCamelize` en `@vue/language-core`); Vue sí lo traduce en ejecución, así que la app funciona. El componente queda sin su prop requerida y el genérico `T` de `AppListDetail` cae a `object`: `dataKey` pasa a `never` y cada propiedad de la fila en los slots da `TS2339`. Son 53 errores en los 5 usos de `AppListDetail` y 3 en `AppDataTable` → `AppDataTableFilter` |
| G2 — Hojas de Excel con filas de distinto tipo | 20 | 2 | `IExportRowsToExcelOptions.sheets` es `IExcelSheetOptions<unknown>[]`. Con `strictFunctionTypes`, una columna `(p: IWarehouseStorageMovementsProduct) => …` no cabe en `(row: unknown) => …`. Son 19 errores en `pages/reports/warehouse-movements.vue` y 1 en `utils/excel-export.ts:162` |
| G3 — Sueltos | 9 | 9 | Uno por archivo; ver §1.3 |

**Comprobado:**
- Con la prop escrita en camelCase en los 6 archivos de G1, los 56 errores desaparecen y no aparecen errores ocultos en los slots: quedan 29, los de G2 y G3. Escribirla así en la plantilla da el aviso `vue/attribute-hyphenation`; por eso D2 renombra la prop.
- Con los 12 archivos de FE-1 de los ajustes de la capacitación (`f98d242`), `typecheck` marca 3 errores en `EntryEditForm.vue` (líneas 230 y 235: `Property 'trim' does not exist on type '() => string'`). Es el fallo que se encontró a mano en FE-2. **La compuerta lo habría detenido.**

### 1.2 Por código

| Código | Errores |
| --- | --- |
| `TS2322` (tipo no asignable) | 33 |
| `TS2339` (propiedad inexistente) | 32 |
| `TS2345` (argumento no asignable) | 6 |
| `TS2740` (faltan propiedades) | 6 |
| `TS7053` (índice `any` implícito) | 5 |
| `TS2307`, `TS4104`, `TS2739` | 1 cada uno |

### 1.3 Por archivo

| Archivo (`F/app/` salvo `nuxt.config.ts`) | Errores | Grupo |
| --- | --- | --- |
| `features/billing/components/OtherServicesPendingTab.vue` | 20 | G1 |
| `features/billing/components/PendingDepositsTab.vue` | 19 | G1 |
| `pages/reports/warehouse-movements.vue` | 19 | G2 |
| `pages/notifications/index.vue` | 6 | G1 |
| `pages/billing/invoices/index.vue` | 4 | G1 |
| `pages/index.vue` | 4 | G1 |
| `components/app/AppDataTable.vue` | 3 | G1 |
| `utils/excel-export.ts:162` | 1 | G2 |
| `components/app/AppFilterChip.vue:139` — `tabindex="-1"` es texto y el `Checkbox` de PrimeVue espera número | 1 | G3 |
| `components/app/AppLogo.vue:16` — el import `…svg?component` de `nuxt-svgo` no tiene declaración de tipos | 1 | G3 |
| `components/app/AppSearchSelect.vue:73` — el `ref` de las opciones con genérico `T` se vuelve `UnwrapRefSimple<T>` | 1 | G3 |
| `features/billing/components/ChangePaymentModeDialog.vue:25` — `PAYMENT_METHOD_OPTIONS` es `readonly` y `:options` espera un arreglo mutable | 1 | G3 |
| `features/foreign-trade/components/DepositWarehouseStage.vue:74` — `vehiclePlate` puede ser `null` y `showSuccess` espera `string \| undefined` | 1 | G3 |
| `features/weighbridge/components/WeighbridgeQueuePanel.vue:153` — `aria-expanded` recibe `String(…)` donde se espera un booleano | 1 | G3 |
| `features/weighbridge/composables/useEntryFormMemory.ts:62` — `isEmpty` no estrecha el tipo, así que `null` sigue en la unión | 1 | G3 |
| `pages/dev/components.vue:186` — el ejemplo de la página de desarrollo no tiene los campos nuevos del tipo (`warehouseStorageEntryDate` y otros) | 1 | G3 |
| `nuxt.config.ts:86` — la opción `removeViewBox` de `preset-default` ya no existe en SVGO 4.0.1 (ese ajuste ya no quita el `viewBox`) | 1 | G3 |

**Lectura:** ninguno es un fallo que el usuario vea hoy. G1 es una diferencia entre el compilador de tipos y Vue en ejecución, pero mientras dure deja sin comprobar los slots de las 5 listas con panel. El valor de la compuerta es preventivo, como muestra la prueba con `f98d242`.

### 1.4 Los specs, aparte

Los `tsconfig` de Nuxt solo incluyen `test/nuxt/**`, así que ninguno cubre los 310 `.ts` de `test/components`, `test/unit` y `test/fixtures`. Se sondearon aparte, con un `tsconfig` temporal que extendía el de `app`: **78 errores en 26 archivos**. La mayoría son de tipado de `@vue/test-utils`: `findComponent(…).props("modelValue")` da `never` con componentes de PrimeVue y con los genéricos. Los dos más cargados son `DepositMainDataStage.spec.ts` (20) y `AppDataTable.spec.ts` (15). Vitest los corre igual, porque no comprueba tipos. Ver P2.

**Ruido conocido:** `vue-tsc` imprime un aviso `ERR_PACKAGE_PATH_NOT_EXPORTED` porque Nuxt 4.4.6 pide el plugin `vue-router/volar/sfc-route-blocks` y vue-router 4.6.4 no lo exporta. No es un error y no cambia el código de salida.

---

## 2. Decisiones

### D1 — Cero errores, sin línea base (P1)

FE-1 corrige los 85 errores y la compuerta exige `yarn typecheck` con código 0. No hay archivo de línea base.

**Por qué:**
- Son pocos y casi todos mecánicos: dos causas explican 76 de 85.
- Una línea base por archivo necesita un script que compare cifras, envejece y deja los errores donde están.
- El lint ya funciona con «igual o menos»; para los tipos, cero es igual de barato de vigilar y más claro.

### D2 — G1: las props `ariaLabel` requeridas pasan a otro nombre

- **`AppListDetail`:** `ariaLabel` → `listLabel`. Sigue requerida y sigue saliendo como `aria-label` del `listbox`. Sus 5 usos pasan de `aria-label="…"` a `list-label="…"`: `pages/index.vue`, `pages/notifications/index.vue`, `pages/billing/invoices/index.vue`, `PendingDepositsTab.vue` y `OtherServicesPendingTab.vue`.
- **`AppDataTableFilter`:** `ariaLabel` → `filterLabel`, con sus 3 usos en `AppDataTable.vue`.
- **`test/components/app/AppListDetail.spec.ts`:** monta con `listLabel`, y la aserción del `aria-label` del `listbox` no cambia.

Las props `ariaLabel` opcionales de `AppDataTable`, `AppDataTableCards` y `WeighbridgeOperationTypeMenu` se quedan. En ejecución funcionan, y `vue-tsc` no se queja de ellas porque toma el atributo como atributo de HTML.

**Descartado:**
- Escribir `ariaLabel` en la plantilla: da el aviso `vue/attribute-hyphenation`.
- Quitar la prop y dejar que `aria-label` caiga por `$attrs`: el `listbox` no es la raíz de `AppListDetail`.

### D3 — G2: un ayudante para las hojas de tipos distintos

`utils/excel-export.ts` exporta `excelSheet = <T>(sheet: IExcelSheetOptions<T>): IExcelSheetOptions<unknown>`, que hace la única conversión de tipo. `warehouse-movements.vue` envuelve con él sus tres hojas: «Productos», levantes y salidas. Así cada columna se comprueba contra el tipo de su hoja. La línea 162 usa el mismo ayudante para la hoja única.

`billing-report-export.ts` no da error porque sus columnas no declaran el tipo de la fila. No se toca.

### D4 — G3: un arreglo por error, sin cambio de comportamiento

| Archivo | Arreglo |
| --- | --- |
| `AppFilterChip.vue` | `:tabindex="-1"` |
| `AppLogo.vue` | Declaración `declare module "*.svg?component"` en `app/types/svg-component.d.ts`, que exporta un `DefineComponent` |
| `AppSearchSelect.vue` | El `ref` de las opciones se tipa como `Ref<T[]>` |
| `ChangePaymentModeDialog.vue` | `:options="[...PAYMENT_METHOD_OPTIONS]"`, o la constante sin `readonly` si nadie más depende de eso |
| `DepositWarehouseStage.vue` | `entry.vehiclePlate ?? undefined` |
| `WeighbridgeQueuePanel.vue` | `aria-expanded` recibe el booleano |
| `useEntryFormMemory.ts` | `isEmpty` como guarda de tipo (`value is null \| undefined \| ""`) |
| `pages/dev/components.vue` | El ejemplo completa los campos que faltan |
| `nuxt.config.ts` | `"preset-default"` sin `overrides`. En SVGO 4 el `viewBox` ya se conserva; se comprueba que el logo sale igual (QA-TC-04) |

### D5 — Cómo queda la compuerta

- **`F/package.json`:** `vue-tsc` `^3.3.14` en `devDependencies` (el `yarn.lock` fija la versión) y el script `"typecheck": "nuxi typecheck"`.
- **`F/AGENTS.md`, en «Comandos»:** `yarn typecheck`, con cero errores. Se anota el aviso de `vue-router/volar` como ruido conocido.
- **`D/procesos/flujo-de-trabajo-agentes.md` §5:** «En el frontend, `yarn typecheck` sin errores».
- **`D/planes/sprint-11/plan-maestro-implementacion-fase-2-2026-11-20.md` §6.2:** la misma línea, para los planes que citan esas compuertas.
- **`D/contexto/decisiones.md`:** decisión nueva con el siguiente número libre. Los tipos del frontend se comprueban con `vue-tsc` y la compuerta es cero errores.

**Descartado:**
- `typescript.typeCheck` en `nuxt.config.ts`: correría dentro de `nuxt dev` (también en el 3016 de la capacitación) y alargaría `yarn build`.
- Un hook de git: el proyecto no usa hooks ni CI, y las compuertas las corre el agente al cerrar cada fase.

### D6 — Los specs, fuera por ahora (P2)

La compuerta cubre la app, los módulos y `nuxt.config.ts`, como `nuxi typecheck` por omisión. Los 78 errores de los specs (§1.4) quedan para un plan propio, si el usuario lo pide.

### D7 — El checkout principal y la capacitación (P3)

La fusión de la fase I actualiza `F/` en `develop`, como en `DEC-095`, y los archivos tocados llegan en caliente a 3016. `nuxt dev` no carga `vue-tsc`, así que el 3016 sigue igual sin reinstalar. El `yarn install` en `F/` (su `postinstall` corre `nuxt prepare`, que regenera `.nuxt/` debajo de `nuxt dev`) se hace al terminar la capacitación. Hasta entonces, `yarn typecheck` se corre en los worktrees.

---

## 3. Fases

### FE-1 — `vue-tsc`, script y los 85 errores

1. Worktree desde `develop` y `yarn install --immutable`. Luego `yarn add -D vue-tsc@^3.3.14` y el script `typecheck` (D5).
2. G1 (D2), G2 (D3) y G3 (D4).
3. `F/AGENTS.md` (D5).

**Salida:**
- `yarn typecheck` con código 0.
- Vitest de los specs tocados o cercanos en verde: `test/components/app`, `test/unit/components`, los specs de `excel-export`, `warehouse-movements` y Facturación, y `test/unit/guards`.
- `eslint` de los archivos tocados sin errores.

### I — Integración y fusión

1. **Compuertas completas, base `develop` → rama:**
   - `yarn test`;
   - `yarn lint` con igual o menos que 62 errores y 151 avisos;
   - `yarn build` con código 0;
   - `yarn typecheck`: 85 errores → 0.
2. **QA en navegador** con el frontend del worktree en 3018 y el API de `wmsdb`. Nada se escribe en `wms_capacitacion`.

   | Caso | Qué se comprueba |
   | --- | --- |
   | QA-TC-01 | Las 5 listas con panel (Trazabilidad, Notificaciones, Facturas, Depósitos por facturar y Otros servicios por facturar) cargan, eligen fila y su `listbox` lleva el `aria-label` de antes |
   | QA-TC-02 | Los filtros de una tabla con `AppDataTable` (columna y tarjetas) llevan su `aria-label` |
   | QA-TC-03 | El Excel de movimientos por depósito sale con sus tres hojas y las mismas columnas (spec de `buildExcelWorkbook` o descarga) |
   | QA-TC-04 | El logo de la barra superior y del menú se ve igual y conserva su `viewBox` |
   | QA-TC-05 | El selector con búsqueda (`AppSearchSelect`) carga más páginas al desplazarse; el cambio de modo de pago abre con sus opciones |
3. **Docs:**
   - `D/procesos/flujo-de-trabajo-agentes.md` §5 y plan maestro §6.2 (D5);
   - decisión nueva en `D/contexto/decisiones.md`;
   - estado en §5 y en `D/planes/README.md`;
   - `D/contexto/estado.md`.
4. **Fusión** `--no-ff` en `develop` y push. Aviso de una línea a la capacitación, por los archivos que llegan en caliente a 3016; `yarn install` en `F/` según D7.

---

## 4. Riesgos

| Riesgo | Mitigación |
| --- | --- |
| Un uso de `ariaLabel` que no se renombre | La prop sigue requerida, así que `yarn typecheck` lo marca. El grep de §0.5 lo encuentra antes |
| Una versión nueva de `vue-tsc` o de Vue trae errores nuevos | El `yarn.lock` fija la versión. Subirla es un cambio deliberado que corre `yarn typecheck` |
| El `typecheck` se vuelve lento | Hoy tarda unos 11 s. Si pasa de un minuto, se revisa en un plan aparte |
| `yarn install` en `F/` durante la capacitación regenera `.nuxt/` debajo de `nuxt dev` | D7: se hace al terminar la capacitación |
| Los specs siguen sin comprobación de tipos | D6 y P2; Vitest los corre igual |
| Editar `F/` llegaría en caliente a la capacitación | Worktrees (§0.3) |

---

## 5. Estado

| Fase | Estado | Commit |
| --- | --- | --- |
| FE-1 | Cerrada el 2026-12-03. `yarn typecheck`: 85 errores en 17 archivos → 0 (código 0, unos 10 s). Vitest de los specs tocados y cercanos: 98 archivos y 586 pruebas en verde, incluidas `test/unit/guards`. `eslint` de los 20 archivos tocados: 0 errores y 4 avisos previos (`vue/attributes-order` en `ChangePaymentModeDialog.vue`). Desvíos: `excelSheet` envuelve también la hoja «Movimientos» (antes, un `as`), y `useEntryFormMemory.ts` cambia `delete state[key]` por `Reflect.deleteProperty` para quitar un error previo de `no-dynamic-delete` del archivo tocado | FE `6711905` (`chore/vue-tsc-compuerta`) |
| I | Cerrada el 2026-12-03. **Compuertas, base `develop` `b6480b6` → rama:** `yarn test` 222 archivos y 1411 pruebas → igual, en verde; `yarn lint` 62 errores y 151 avisos → 61 y 151 (baja el `no-dynamic-delete` de `useEntryFormMemory.ts`); `yarn build` con código 0 en las dos; `yarn typecheck` 85 errores → 0. `yarn test` da a ratos un «Unhandled Error» de un temporizador que corre tras desmontar el entorno (`document`/`HTMLElement is not defined`), con todas las pruebas en verde: es previo, salió también en la base (1 de 7 corridas; en la rama, 3 de 8), cada vez en un spec distinto y ninguno tocado. **QA en navegador** (frontend del worktree en 3018 y API de `develop` `72d97bb3` en 5297, sobre `wmsdb`; nada en `wms_capacitacion`, 5296 ni 3016): QA-TC-01 a 05 PASA. Las 5 listas cargan, eligen fila y su `listbox` lleva «Camiones», «Notificaciones», «Facturas», «Depósitos por facturar» y «Otros servicios por facturar»; los filtros llevan «Filtrar por …» en columnas y en tarjetas; el Excel de 2026BA00010 sale con «Productos», «Levantes», «Despachos» y «Movimientos» (la cuarta, de CHG-78, ya existía) y sus columnas; el logo conserva `viewBox="0 0 315 50.87"` y su trazado es idéntico en los builds de base y rama; el selector pasa de 20 a 26 de 26 al desplazarse y elige una opción de la segunda página; el cambio de modo de pago abre con Efectivo y Transferencia. Nada se guardó. Evidencias en `evidencias-vue-tsc-compuerta/`. **Docs:** `DEC-096`, flujo §5, plan maestro §6.2 y `contexto/estado.md`. **Fusión** `--no-ff` en `develop` y push; sin `yarn install` en `Frontend/wms` (D7). El 3016 recargó `nuxt.config.ts` en el mismo proceso y siguió respondiendo | FE `6fc03af` en `develop`; docs de este cierre |

---

## 6. Preguntas y respuestas del usuario (2026-12-03)

El usuario aprobó el plan con las tres recomendaciones al pedir que se lanzaran las fases.

| # | Pregunta | Respuesta (la recomendación) | Dónde |
| --- | --- | --- | --- |
| P1 | ¿Se corrigen los 85 errores y la compuerta exige cero, o se deja una línea base que no puede crecer, como el lint? | Cero errores: dos causas explican 76 de los 85 | D1 |
| P2 | ¿Los specs entran ahora en la compuerta (78 errores más en 26 archivos, casi todos de tipado de `@vue/test-utils`) o quedan para después? | Después, en un plan propio | D6 |
| P3 | ¿Cuándo se hace el `yarn install` en `F/`, el checkout del 3016? | Al terminar la capacitación. La otra opción es al fusionar, avisando | D7 |
