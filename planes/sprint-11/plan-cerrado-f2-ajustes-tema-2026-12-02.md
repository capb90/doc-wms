# Plan cerrado — Fase 2 · Ajustes del tema: modo oscuro, barra superior con perfil, badges y detalle del depósito

> **Fecha:** 2 de diciembre de 2026. **Estado:** Aprobado por el usuario el 2026-12-02 («Apruebo el plan»). **Ejecutado y cerrado el 2026-12-02:** FE-1 (FE `d7b89e0`) quedó fusionada en `fase-2` (FE `96835be`), y los cambios al hub de §5 están aplicados. Resultados en §7.
> **Origen:** pedido del usuario del 2026-12-02, después de la paleta institucional (`DEC-090`, plan `D/planes/sprint-11/plan-cerrado-f2-paleta-institucional-2026-12-02.md`). Son nueve ajustes, con tres imágenes:
> - imagen 1: el avatar con las iniciales;
> - imagen 2: el encabezado del depósito, blanco en tema oscuro;
> - imagen 3: la barra superior que el usuario quiere.
>
> Sus respuestas a la ronda de este plan están en D9 y D12. D15 (el botón de tema en la barra superior) lo pidió el usuario antes de aprobar el plan.
> **Base:** FE `fase-2` `39369bf` · docs `main` `609609b`. Rama: `f2/ui-ajustes-tema`.
> **Alcance:** solo frontend. Sin cambios de backend, de contrato ni de datos.
> **Rutas:** relativas a `code_workspace/`. Prefijos: `F/` = `Frontend/wms/app/`; `FT/` = `Frontend/wms/test/`; `D/` = `docs/`.

---

## 0. Instrucciones para el ejecutor

1. **Lecturas mínimas:** `Frontend/wms/AGENTS.md`, `D/procesos/flujo-de-trabajo-agentes.md`, el plan de la paleta institucional (§1) y este plan completo.
2. **Rama y git:**
   - Crea `f2/ui-ajustes-tema` desde `fase-2`.
   - Al cerrar: commit con el mensaje de §6 y push de la rama.
   - Con las compuertas en verde, fusiona en `fase-2` con `--no-ff` y haz push. Sin `push --force`.
3. **Líneas citadas:** son de `39369bf`. Si el código no coincide con lo que dice este plan, pregunta en un solo mensaje.
4. **Verificación en navegador:** backend local y `yarn dev`, con tres usuarios:
   - **Admin**, que ve el buscador y el badge de Facturación;
   - un usuario de **Bodega**, que no ve el buscador;
   - uno de **Vigilancia**, que ve el badge de Salida.

   Revisa cada ajuste en tema claro y oscuro, en ancho normal y en 768 px, con captura y los colores calculados (`getComputedStyle`).

---

## 1. Decisiones

### 1.1 Modo oscuro (ajustes 1, 2, 3 y 6)

| # | Decisión | Fuente |
| --- | --- | --- |
| D1 | **Cada modo tiene sus temas predeterminados.** <br>• **Tema claro:** son los de `defaultConfig` (barra `institucional`, menú `dark`, superficie `slate`). <br>• **Tema oscuro:** un objeto nuevo, `darkDefaults`, en `F/composables/prime/layout.js`: barra `dark`, menú `dark`, superficie `neutral`. <br>• **Al cambiar de modo:** se aplican esos tres valores del modo al que se entra. El primary no cambia. <br>• **Elecciones del panel:** duran hasta el siguiente cambio de modo (hoy pasa lo mismo con el menú, `DEC-090` D14). <br>Con `neutral`, la barra `dark` y el menú `dark` quedan en `{surface.900}` = `#171717` | Usuario, ajustes 1 y 2 |
| D2 | **Un solo cambio de modo para toda la aplicación.** Hoy hay dos: <br>• `executeDarkModeToggle` de `F/components/layout/AppConfig.vue:115`; <br>• `toggleDarkMode` de `F/components/layout/AppRightMenu.vue:30`. <br>El segundo pone el menú en `light` y no aplica la superficie: ese es el defecto del ajuste 6. <br>Los dos pasan a usar un `toggleDarkMode()` nuevo que expone `useLayout()`, con la transición `startViewTransition` de hoy. Ese cambio hace lo siguiente: <br>• cambia `darkTheme` y la clase `app-dark`; <br>• aplica D1; <br>• llama a `updateSurfacePalette` con la paleta de la superficie. <br>Las paletas de superficie salen de `AppConfig.vue:38-71` a un módulo `F/composables/prime/palettes.js`, que importan `AppConfig.vue` y `layout.js` | Usuario, ajuste 6 |
| D3 | **La superficie institucional es `slate`** en tema claro, el primer círculo de «Superficie». En tema oscuro es `neutral` (D1). Para que se reconozcan en el panel, sus `title` pasan a «slate (institucional)» y «neutral (institucional, oscuro)» | Usuario, ajuste 3 (pregunta) |
| D4 | **Botón «Restablecer tema institucional»** al final del panel de apariencia (`AppConfig.vue`), con `severity="secondary"`, `outlined` e icono `pi pi-refresh`. <br>• **Qué restablece:** todo el `layoutConfig` a `defaultConfig`, con tema claro, menú estático y el perfil en `start`. Aplica el preset y la superficie, y quita `app-dark` si estaba. <br>• **Dónde se ve:** el panel solo se abre con el engranaje, que D12 oculta. El botón sirve cuando el engranaje se activa para probar combinaciones | Usuario, ajuste 8 |

### 1.2 Menú lateral (ajustes 4 y 9)

| # | Decisión | Fuente |
| --- | --- | --- |
| D5 | **Los contadores del menú van en `secondary`.** El de Pendientes de Facturación pasa de `warn` a `secondary` (`F/components/layout/AppMenuBadge.vue:45`), igual que el de Salida de Vigilancia. Reemplaza el ámbar de los ajustes de F08 (D18) | Usuario, ajuste 4 |
| D6 | **El perfil sale del menú lateral.** `AppSidebar.vue` deja de montar `AppMenuProfile`, y `AppMenuProfile.vue` se borra con `rm`. <br>Los roles siguen visibles en «Mi cuenta» (`AppRightMenu.vue`), que ya los muestra. «Perfil del menú» sale del panel (`canSelectMenuProfile: false` en `layout.js`) | Usuario, ajuste 9 |
| D7 | **Sin «Cerrar sesión» en la barra del breadcrumb.** Se quita el botón de `F/components/layout/AppBreadcrumb.vue:80`, con su `confirmLogout` y sus imports si quedan sin uso. Cerrar sesión queda en la barra superior (D10) y en «Mi cuenta» | Usuario, ajuste 9 |

### 1.3 Barra superior (ajustes 5 y 9, imagen 3)

| # | Decisión | Fuente |
| --- | --- | --- |
| D8 | **Orden de la barra, de izquierda a derecha:** <br>• lo de hoy en `layout-topbar-start` (logo y botón de menú); <br>• el buscador (D9); <br>• cambio de tema (D15); <br>• ayuda; <br>• notificaciones; <br>• un divisor vertical (1px `rgba(255,255,255,.15)`, 1,5rem de alto); <br>• el perfil (D10); <br>• cerrar sesión (D10). <br>Sale el icono de usuario («Mi cuenta», `AppTopbar.vue:86-90`), porque el perfil ocupa su lugar | Imagen 3 |
| D9 | **Buscador por placa siempre visible**, a la izquierda de `layout-topbar-end`. <br>• **Medidas:** crece hasta 36rem, con alto de 2.5rem. <br>• **Estilo:** icono de lupa dentro del campo, fondo y borde de las variables `--topbar-search-*` (`DEC-090` D6). <br>• **Funcionamiento:** el de hoy. Placeholder «Buscar por placa…»; con Enter busca la placa y lleva a Trazabilidad (`navigateTo({ path: '/', query: { plate } })`, `AppTopbar.vue:29-35`) y limpia el campo. <br>• **Roles:** solo Admin y Comercio Exterior (`canSearchPlates`, `:14`). <br>• **Lo que sale:** el panel que se abría con la lupa (`:64-74`). <br>• **Bajo 992 px:** vuelve la lupa con el panel de hoy, porque no hay espacio | Usuario: «Campo visible. Se sigue buscando por placa y redirige a la trazabilidad, solo es visible para los roles de Admin y CE» |
| D10 | **Perfil en la barra.** Es un botón con nombre accesible «Mi cuenta» que abre «Mi cuenta» (`layoutState.rightMenuActive = true`). Lleva: <br>• **Avatar (ajuste 5, imagen 1):** círculo de 2.5rem, fondo slate-700 (`#334155`), borde 1px `rgba(255,255,255,.15)`, iniciales en teal-400 (`#2dd4bf`, 5,56:1) con peso 600. <br>• **Iniciales:** la primera letra de las dos primeras palabras del nombre; si el nombre es una sola palabra, sus dos primeras letras («Administrador» → «AD»). <br>• **Textos a la derecha del avatar:** el nombre (`#f8fafc`, peso 600) y, debajo, el correo (`#94a3b8`, `text-sm`). Sin correo, va el primer rol. Los datos salen de `userStore.currentUser` y `authStore`, como en `AppRightMenu.vue:20-28`. <br>• **Cerrar sesión:** icono `pi pi-sign-out` con nombre accesible «Cerrar sesión», que abre la confirmación de hoy (`useAppConfirm`, la misma de `AppRightMenu.vue`). <br>• **Bajo 992 px:** solo el avatar y el icono de cerrar sesión. <br>• **Componente:** el avatar es `F/components/layout/AppUserAvatar.vue`, que también usa «Mi cuenta» en lugar de su `Avatar` con colores fijos (`AppRightMenu.vue:64-70`) | Usuario, ajustes 5 y 9; imágenes 1 y 3 |
| D11 | **Colores de la barra en tema oscuro.** La barra `dark` usa `--p-surface-*`. Para que el buscador, el divisor y los textos del perfil se lean, `_topbar_dark.scss` define los mismos `--topbar-search-*` que la institucional. El divisor y los textos usan `--topbar-item-text-color` y variables nuevas `--topbar-profile-name-color` y `--topbar-profile-meta-color`, que también define `_topbar_institucional.scss`. Cada `var()` lleva respaldo, así los demás temas no se rompen | D1 |
| D12 | **El engranaje del panel se oculta.** Un `configOptions.showConfigButton: false` nuevo en `layout.js` oculta los tres engranajes: <br>• el de la barra (`AppTopbar.vue:75-79`); <br>• el de móvil (`:52`); <br>• el flotante de las páginas públicas y de inicio de sesión (`AppConfig.vue`, `simple`). <br>Para probar combinaciones de nuevo, basta con ponerlo en `true` | Usuario: «la configuración de tema "el engranaje" se oculta, solo lo activé para probar combinaciones de colores» |
| D15 | **Botón de tema en la barra superior,** antes de la ayuda y con el mismo estilo de los demás iconos. <br>• **Icono:** `pi pi-moon` en tema claro y `pi pi-sun` en tema oscuro; muestra el modo al que se pasa. <br>• **Nombre accesible y tooltip:** «Cambiar a tema oscuro» o «Cambiar a tema claro», según el modo. <br>• **Acción:** llama a `toggleDarkMode()` de `useLayout()` (D2), así que aplica los temas de cada modo de D1. <br>• **Quién lo ve:** todos los roles. <br>• **Bajo 992 px:** queda visible, porque ocupa lo mismo que los demás iconos. <br>«Mi cuenta» conserva su interruptor de tema; los dos usan el mismo cambio y siempre muestran el mismo estado | Usuario, 2026-12-02: «Agregar un botón de cambio de tema oscuro directo desde el topBar» |

### 1.4 Detalle del depósito en tema oscuro (ajuste 7, imagen 2)

| # | Decisión | Fuente |
| --- | --- | --- |
| D13 | **El bloque de datos del encabezado se oscurece en tema oscuro** (`F/features/foreign-trade/components/DepositDetailHeader.vue:296`). <br>• Fondo: `.app-dark &` con `var(--p-surface-800)`. <br>• Textos de saldo: el verde y el rojo pasan a `--p-green-400` y `--p-red-400` (`:381` y `:385`), porque los tonos 700 no se leen sobre fondo oscuro. <br>Así queda en tema claro y en tema oscuro: <br>• **Claro:** bloque tintado y cajas de Cantidades y Pesos en el fondo de contenido. <br>• **Oscuro:** bloque en surface-800 y cajas en surface-900 | Usuario, ajuste 7 |
| D14 | **El paso a paso de etapas del depósito** (`F/features/foreign-trade/components/DepositStageStepper.vue:102-145`) también tiene colores solo para tema claro. Suma sus `.app-dark` con estos valores: <br>• **Icono de paso:** `--p-surface-800`. <br>• **Paso hecho:** fondo `color-mix(in srgb, var(--p-green-500), transparent 80%)` y texto `--p-green-400`. <br>• **Leyendas:** la de aviso en `--p-amber-400` y la de atraso en `--p-red-400` | D13 (misma pantalla) |

---

## 2. Archivos que se tocan

| Archivo | Cambio |
| --- | --- |
| `F/composables/prime/layout.js` | `darkDefaults`, `toggleDarkMode()`, `canSelectMenuProfile: false`, `showConfigButton: false` (D1, D2, D6, D12) |
| `F/composables/prime/palettes.js` (nuevo) | Paletas de superficie (D2) |
| `F/components/layout/AppConfig.vue` | Usa `palettes.js` y `toggleDarkMode()`; títulos de D3; botón de D4; engranaje `simple` según D12 |
| `F/components/layout/AppRightMenu.vue` | Usa `toggleDarkMode()` (D2) y `AppUserAvatar` (D10) |
| `F/components/layout/AppTopbar.vue` | D8 a D10, D12 y D15 |
| `F/components/layout/AppUserAvatar.vue` (nuevo) | Avatar con iniciales (D10) |
| `F/components/layout/AppSidebar.vue`; `F/components/layout/AppMenuProfile.vue` (se borra) | D6 |
| `F/components/layout/AppBreadcrumb.vue` | D7 |
| `F/components/layout/AppMenuBadge.vue` | D5 |
| `F/assets/layout/topbar/_topbar_main.scss`; `themes/_topbar_institucional.scss`; `themes/_topbar_dark.scss`; `F/assets/layout/_responsive.scss` | Buscador visible, divisor y perfil (D9 a D11); bajo 992 px (D9, D10) |
| `F/assets/layout/_menuprofile.scss` | Se borra si solo lo usa `AppMenuProfile` (comprobar con grep) (D6) |
| `F/features/foreign-trade/components/DepositDetailHeader.vue`; `DepositStageStepper.vue` | D13, D14 |
| `FT/unit/layout/layout-themes.spec.ts` | Suma dos reglas: `darkDefaults` nombra opciones que existen, y `defaultConfig` sigue siendo el institucional |
| `FT/unit/layout/user-initials.spec.ts` (nuevo) | Las iniciales de D10 («Administrador» → «AD», «Administrador local» → «AL», nombre vacío → «U») |

Las iniciales se calculan en una función pura, `userInitials(name)`, en `F/shared/utils/user-initials.ts`, que se prueba aparte.

---

## 3. Fase única · FE-1

**Orden:**
1. Rama (§0.2).
2. D1, D2 y D12.
3. D3 a D5.
4. D6 y D7.
5. D8 a D11 y D15.
6. D13 y D14.
7. Pruebas.
8. Verificación en navegador (§0.4).
9. Compuertas.

**Criterio de salida:**
- **Compuertas:** `yarn build` con código 0; `yarn test` en verde; `yarn lint` con 279 errores o menos y cero en los archivos nuevos. Se informan las cifras antes y después.
- **Ida y vuelta al oscuro desde «Mi cuenta» y desde el panel:**
  - en el oscuro, barra y menú en `#171717` y fondo de la superficie `neutral`;
  - al volver al claro, barra y menú en `#0f172a` y superficie `slate`.
- **Barra superior:**
  - igual a la imagen 3 para Admin;
  - sin buscador para Bodega y Vigilancia;
  - la placa lleva a Trazabilidad;
  - el perfil abre «Mi cuenta»;
  - cerrar sesión pide confirmación;
  - el botón de tema cambia el modo y su icono, y queda sincronizado con el interruptor de «Mi cuenta».
- **Menú y breadcrumb:** el menú no muestra el perfil y el breadcrumb no muestra «Cerrar sesión».
- **Contadores del menú:** los dos con el mismo estilo `secondary`.
- **Detalle de un depósito en tema oscuro:** sin bloques blancos y con los saldos legibles.
- **Panel de apariencia:** sin engranaje visible. Con `showConfigButton: true`, el panel abre y «Restablecer tema institucional» deja todo en el predeterminado.

---

## 4. Riesgos

- **Elecciones del panel en tema oscuro (D1):** se pierden al cambiar de modo. Es el mismo comportamiento que hoy tiene el menú. Guardar una configuración por modo sería otro cambio.
- **Ancho de la barra:** el buscador más el perfil con correo necesitan espacio. Entre 992 y 1200 px, el nombre y el correo se truncan con puntos suspensivos y el buscador se encoge, con un ancho mínimo de 12rem.
- **Badge de Facturación (D5):** al pasar a `secondary` deja de llamar la atención en ámbar. Es lo que pidió el usuario.

---

## 5. Cambios al hub al cerrar

- **`D/contexto/decisiones.md`:** una adenda a `DEC-090` con D1, D5, D6, D8 a D10, D12 y D15.
- **`D/contexto/convenciones-tecnicas.md` §3, viñeta «Tema»:** dos reglas nuevas:
  - el cambio de modo pasa por `toggleDarkMode()` de `useLayout()`;
  - cada modo tiene sus valores predeterminados (`defaultConfig` y `darkDefaults`).
- **`D/planes/README.md`:** el estado de este plan.

---

## 6. Mensaje de commit

```
feat(tema): modo oscuro con barra dark y superficie neutral, perfil en la barra superior y contadores del menú uniformes (DEC-090)
```

---

## 7. Cierre de FE-1 (2026-12-02)

**Compuertas:**
- `yarn build`: código 0.
- `yarn test`: 210 archivos / 1314 pruebas → 211 / 1318, en verde.
- `yarn lint`: 279 errores → 276 y 430 avisos → 419. Bajan porque se borró `AppMenuProfile.vue`. No hay errores en los archivos nuevos.

**Verificación en navegador** (Admin, `localhost:3000`, 1440 y 768 px):
- **Barra superior:** igual a la imagen 3.
  - Avatar «AL» con fondo `rgb(51,65,85)` y texto `rgb(45,212,191)`.
  - Nombre `rgb(248,250,252)` y correo `rgb(148,163,184)`.
  - Campo `rgba(255,255,255,.08)` con borde `.15`.
  - La placa `QFSLH0` lleva a Trazabilidad y el campo se limpia.
  - Cerrar sesión pide confirmación.
- **Botón de tema:**
  - **Al oscuro:** barra y menú `rgb(23,23,23)` (`neutral` 900) y fondo `rgb(10,10,10)`.
  - **Al claro desde «Mi cuenta»:** barra y menú `rgb(15,23,42)`, fondo `rgb(248,250,252)` y superficie `slate`. Antes, el menú quedaba blanco.
- **Contadores del menú:** los dos en `p-badge-secondary`.
- **Menú y breadcrumb:** sin perfil en el menú ni «Cerrar sesión» en el breadcrumb.
- **Detalle del depósito en tema oscuro:** bloque `rgb(38,38,38)` y saldos y pasos hechos `rgb(74,222,128)`.
- **A 768 px:** lupa con panel, solo el avatar y sin divisor.
- **Restablecer:** con el engranaje activado temporalmente, «Restablecer tema institucional» llevó oscuro + indigo + barra amarilla al predeterminado. Después, el engranaje volvió a ocultarse.

**Sin verificar en navegador:** el buscador oculto para Bodega y Vigilancia. Cerrar la sesión del Admin cortaba la del usuario. La condición `canSearchPlates` no cambió.

**Ajustes de ejecución, sin cambio de alcance:**
- **D14:** el paso actual repite su color en tema oscuro, porque si no la regla `.app-dark` del icono lo tapaba.
- **D13 y D14:** las reglas de tema oscuro se escriben `.app-dark .x` y no `:global(.app-dark) .x`, por la guardia R6 (`scoped-global-selector.spec.ts`).
- **Efecto en la base local:** durante la verificación, un clic de más imprimió la etiqueta del depósito `2026BA00014`. Ahora figura «Etiqueta impresa 1 vez».
