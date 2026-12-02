# Plan cerrado — Fase 2 · Paleta institucional configurable: barra superior, primary, menú y superficies

> **Fecha:** 2 de diciembre de 2026. **Estado:** Aprobado por el usuario el 2026-12-02 («Apruebo el plan»). **Ejecutado y cerrado el 2026-12-02:** FE-1 (FE `3aec293`) quedó fusionada en `fase-2` (FE `39369bf`), y los cambios al hub de §7 están aplicados. Resultados en §8.
> **Origen:** pedido del usuario del 2026-12-02. La gente pasa todo el día en la aplicación, así que el usuario pide una paleta con buen contraste y accesible. La paleta tiene cuatro partes:
>   1. una barra superior institucional en `#0f172a`, con el botón de menú y el badge en ámbar;
>   2. el primary teal de PrimeVue;
>   3. el menú en el mismo `#0f172a`;
>   4. superficies slate sobre un fondo `#f8fafc`.
>
> La barra, el primary y el menú se eligen desde el panel de apariencia, como los demás temas. Las respuestas del usuario a la ronda de este plan están en D1 a D4.
> **Base:** FE `fase-2` `ff735fc`, más tres cambios sin commit del usuario (D16):
> - `F/components/layout/AppConfig.vue`: el preset pasa de Material a Aura;
> - `F/components/layout/AppTopbar.vue`: vuelve el botón del panel;
> - `F/composables/prime/layout.js`: todas las opciones del panel quedan visibles.
>
> Docs `main` `bb2cc10`. Rama: `f2/ui-paleta-institucional`.
> **Alcance:** solo frontend y solo estilos y tema. Sin cambios de backend, de contrato, de datos ni de comportamiento de las pantallas.
> **Rutas:** relativas a `code_workspace/`. Prefijos: `F/` = `Frontend/wms/app/`; `FT/` = `Frontend/wms/test/`; `D/` = `docs/`.

---

## 0. Instrucciones para el ejecutor

1. **Lecturas mínimas:**
   - `Frontend/wms/AGENTS.md`;
   - `D/procesos/flujo-de-trabajo-agentes.md`;
   - este plan completo.
2. **Rama y git:**
   - Crea `f2/ui-paleta-institucional` desde `fase-2` **sin descartar** los tres cambios sin commit del usuario (D16): `git switch -c` los conserva.
   - Al cerrar: commit con el mensaje de §6 (incluye esos tres archivos) y push de la rama.
   - Con las compuertas en verde, fusiona en `fase-2` con `--no-ff` y haz push. Sin `push --force`.
3. **Líneas citadas:** son de `ff735fc` con los cambios del usuario. Si el código no coincide con lo que dice este plan, pregunta en un solo mensaje.
4. **Colores fijos:** los temas de barra y menú son archivos SCSS con valores hexadecimales, como sus hermanos de `F/assets/layout/topbar/themes/`. Todo lo demás va con tokens de PrimeVue (`{surface.N}`, `--p-…`).
5. **Verificación en navegador:** backend local y `yarn dev`, con un usuario Admin.
   - **Pantallas:** un listado con tabla, un formulario con campos deshabilitados, un `SelectButton`, el panel de notificaciones con pendientes, el buscador por placa y el panel de apariencia.
   - **Modos:** tema claro y oscuro.
   - **Evidencia:** captura de cada pantalla y los colores calculados (`getComputedStyle`) de los elementos de §3.

---

## 1. Decisiones

### 1.1 Respuestas del usuario (2026-12-02)

| # | Decisión | Fuente |
| --- | --- | --- |
| D1 | **El color de los botones es teal-700 (`#0f766e`), no teal-600.** Con texto blanco da 5,47:1; teal-600 (`#0d9488`) da 3,74:1 y no llega a AA. <br>• Hover: teal-800. <br>• Activo: teal-900. <br>La paleta es la teal de Aura, cuyo tono 600 es el `#0d9488` que pidió el usuario | Usuario: «teal-700 en botones (Recommended)» |
| D2 | **Menú: el tema `dark` que ya existe.** Con surface `slate`, su fondo es `{surface.900}` = `#0f172a`, el mismo de la barra. No se crea un tema de menú nuevo | Usuario: «Mismo #0f172a del header (Recommended)» |
| D3 | **Superficies: los tokens del usuario, en tema claro** (tabla de D9) | Respuesta del usuario a la pregunta del fondo, con la lista de superficies |
| D4 | **Buscador por placa oscuro y translúcido, solo en la barra institucional.** Los demás temas de barra conservan el panel blanco de hoy | Usuario: «Sí, solo en el tema institucional (Recommended)» |

### 1.2 Barra superior institucional

| # | Decisión | Fuente |
| --- | --- | --- |
| D5 | **Tema nuevo `institucional`** en `F/assets/layout/topbar/themes/_topbar_institucional.scss`, registrado con `@use` en `F/assets/layout/topbar/_topbar.scss`, antes de `_topbar_main`. Sus valores: <br>• `--topbar-bg` y `--topbar-start-bg`: `#0f172a`; <br>• `--topbar-menu-button-bg`: `#f59e0b`; <br>• `--topbar-menu-button-hover-bg`: `#d97706`; <br>• `--topbar-menu-button-text-color`: `#0f172a`; <br>• `--topbar-item-text-color`: `#cbd5e1`, para los iconos; <br>• `--topbar-item-hover-bg`: `rgba(255,255,255,.10)`. <br>Al pasar el cursor, el icono pasa a `#f8fafc` con una regla dentro del mismo archivo | Pedido del usuario |
| D6 | **Buscador (D4) con variables nuevas** en el bloque `.layout-search-panel` de `F/assets/layout/topbar/_topbar_main.scss:156-184`. <br>• Variables: `--topbar-search-panel-bg`, `--topbar-search-field-bg`, `--topbar-search-field-border`, `--topbar-search-text-color`, `--topbar-search-placeholder-color` y `--topbar-search-icon-color`. <br>• Cada `var()` lleva como respaldo el valor de hoy (`var(--surface-overlay)`, `transparent`, `0 none`, `var(--text-color)`…), así que los demás temas no cambian. <br>• Valores del tema institucional: panel `#0f172a`; campo `rgba(255,255,255,.08)` con borde `1px solid rgba(255,255,255,.15)` y esquinas redondeadas; texto `#f8fafc`; placeholder `#94a3b8`; iconos y botón de cerrar `#cbd5e1` | D4 |
| D7 | **Badge de notificaciones en ámbar con texto oscuro, solo en la barra institucional.** <br>• Color: `#f59e0b` y texto `#0f172a`. <br>• Cómo: una regla con alcance en `_topbar_institucional.scss` sobre el `.p-badge` del `OverlayBadge` de `F/features/users/components/NotificationPanel.vue:72-79`. <br>• Lo que no cambia: el componente conserva `severity="danger"`, y en los demás temas el badge sigue rojo. <br>• De los dos ámbar que propuso el usuario, se toma `#f59e0b`, el mismo del botón de menú | Pedido del usuario |
| D8 | **Entra al panel:** se agrega `{ name: 'institucional', color: '#0f172a' }` al principio de `topbarThemes` (`F/components/layout/AppConfig.vue:88`) | Pedido del usuario: «configurables desde el panel» |

### 1.3 Primary y superficies

| # | Decisión | Fuente |
| --- | --- | --- |
| D9 | **Tokens de superficie en tema claro.** Van en `MyPreset` (`Frontend/wms/nuxt.config.ts:6`), en `semantic.colorScheme.light`. Son referencias `{surface.N}`, así que sirven con cualquier surface del panel. El tema oscuro no cambia. <br>• **Fondo general:** `--surface-ground` pasa a `var(--p-surface-50)` (`F/assets/layout/variables/_light.scss:2`). <br>• **Tarjetas, modales y paneles:** `content.background` sigue en `{surface.0}`. <br>• **Hover:** `content.hoverBackground` y `list.option.focusBackground` pasan a `{surface.200}`, de `{surface.100}`; cubre filas, opciones de select y navegación. <br>• **Bordes de campos:** `formField.borderColor` pasa a `{surface.200}`, de `{surface.300}`; `formField.hoverBorderColor` pasa a `{surface.300}`, de `{surface.400}`. `content.borderColor` ya es `{surface.200}`. <br>• **Campos deshabilitados:** `formField.disabledBackground` pasa a `{surface.100}`, de `{surface.200}`. El `SelectButton` inactivo ya usa `{surface.100}`. <br>• **Encabezados de tabla:** fondo `{surface.100}` (`components.datatable.headerCell.background`). <br>• **Divisores internos de tabla:** `{surface.100}` (`components.datatable.bodyCell.borderColor`). <br>• **Texto principal:** `text.color` y `formField.color` pasan a `{surface.900}`, de `{surface.700}`; `text.hoverColor` pasa a `{surface.950}`. <br>• **Texto secundario:** `text.mutedColor` sigue en `{surface.500}`. <br>• **Placeholder:** `formField.placeholderColor` pasa a `{surface.400}`, de `{surface.500}`. <br>• **Surface predeterminada:** `slate`, ya en el panel | D3 |
| D10 | **Tarjetas con borde.** `.card` (`F/assets/layout/_utils.scss:1`) y `.p-card` (en `F/assets/styles.scss`) suman `border: 1px solid var(--p-content-border-color)`. Hace falta porque la tarjeta blanca sobre `#f8fafc` da 1,05:1 y casi no se distingue. <br>Una `.card` dentro de otra `.card` o `.p-card` queda sin borde, para no duplicarlo; incluye la de `F/assets/styles.scss:261` | D3 («Surface Border … tarjetas») |
| D11 | **Primary `institucional`** en `primaryColors` (`F/components/layout/AppConfig.vue:23`), después de `noir`. <br>• **Paleta:** `Aura.primitive.teal`. <br>• **Rama propia en `getPresetExt()`, tema claro:** `primary.color` `{primary.700}`, `hoverColor` `{primary.800}`, `activeColor` `{primary.900}`, `contrastColor` `#ffffff`. El resaltado es el `color-mix` de hoy sobre `{primary.color}`, con `color` `{primary.800}` y `focusColor` `{primary.900}`. <br>• **Tema oscuro:** igual que los demás colores (`{primary.400}`). <br>• **Muestra del panel:** se pinta con el tono 700. <br>• **Lo que no cambia:** la opción `teal` de hoy, con el tono 500 en los botones | D1 |
| D12 | **Base de `nuxt.config.ts`:** `MyPreset.semantic.primary` pasa de `{blue.*}` a `{teal.*}`, con el `colorScheme.light.primary` de D11. Así la primera pintura, antes de que `AppConfig` aplique la preferencia guardada, ya sale en teal y no parpadea en azul | D11 |

### 1.4 Predeterminados, menú y panel

| # | Decisión | Fuente |
| --- | --- | --- |
| D13 | **La paleta institucional es la predeterminada.** En `F/composables/prime/layout.js:5`, `defaultConfig` queda así: `primary: 'institucional'`, `surface: 'slate'`, `menuTheme: 'dark'`, `topbarTheme: 'institucional'`. <br>La clave de `localStorage` pasa a `wms-layout-config-v2` (`:3`). Así todos los usuarios arrancan una vez con la paleta nueva; después, lo que elijan en el panel se guarda como hoy | Pedido del usuario |
| D14 | **El cambio claro u oscuro deja de imponer el menú claro.** Hoy `executeDarkModeToggle` (`F/components/layout/AppConfig.vue:113`) pone el menú en `light` al volver al tema claro, y eso borraría D2. <br>• Al entrar al oscuro, el menú pasa a `dark`, como hoy. <br>• Al volver al claro, toma el `menuTheme` de `defaultConfig`. Para eso, `layout.js` exporta `defaultConfig` | D2 |
| D15 | **Botón del panel con nombre accesible.** El `<button class="app-config-button">` que el usuario volvió a mostrar (`F/components/layout/AppTopbar.vue:75-79`) no tiene nombre, y eso rompe la guardia CHG-89 (`FT/unit/guards/source-guards.spec.ts:114`). Suma `type="button"`, `aria-label="Configuración de apariencia"` y `v-tooltip.bottom="'Configuración de apariencia'"`, como sus vecinos | Guardia CHG-89 |
| D16 | **Los cambios sin commit del usuario entran tal cual:** <br>• Aura en lugar de Material en `AppConfig.vue`; <br>• el botón del panel en `AppTopbar.vue`; <br>• `canSelect*: true` en `layout.js`. <br>Todas las opciones del panel quedan visibles para todos los roles | Cambios del usuario en el árbol de trabajo |
| D17 | **Guardia de temas:** una prueba nueva `FT/unit/layout/layout-themes.spec.ts` comprueba dos cosas: <br>• cada nombre de `topbarThemes` y de `menuThemes` en `AppConfig.vue` tiene su archivo `_topbar_<nombre>.scss` o `_menu_<nombre>.scss` y su `@use`; <br>• `defaultConfig` nombra un primary, una surface, un menú y una barra que existen en el panel | Que una opción del panel no quede sin estilos |

---

## 2. Contrastes (WCAG 2.1, calculados con las paletas de Aura y los `.scss`)

| Elemento | Colores | Contraste | Mínimo |
| --- | --- | --- | --- |
| Iconos de la barra | `#cbd5e1` / `#0f172a` | 12,0:1 | 3:1 |
| Icono al pasar el cursor | `#f8fafc` / `#0f172a` | 17,1:1 | 3:1 |
| Botón de menú | `#0f172a` / `#f59e0b` | 8,3:1 | 4,5:1 |
| Placeholder del buscador | `#94a3b8` / campo `rgba(255,255,255,.08)` sobre `#0f172a` | 5,3:1 | 4,5:1 |
| Texto del buscador | `#f8fafc` / campo | 13,0:1 | 4,5:1 |
| Botón primary | blanco / teal-700 `#0f766e` | 5,47:1 | 4,5:1 |
| Subítems del menú | blanco al 87 % / `#0f172a` | 13,6:1 | 4,5:1 |
| Texto principal | slate-900 / blanco | 17,9:1 | 4,5:1 |
| Texto secundario | slate-500 / blanco · sobre `#f8fafc` | 4,76:1 · 4,55:1 | 4,5:1 |
| **Placeholder de los campos** | slate-400 / blanco | **2,56:1** | 4,5:1 (recomendado) |
| **Borde de los campos** | slate-200 / blanco | **1,23:1** | 3:1 (1.4.11) |

Los dos últimos no llegan al mínimo. Son los valores que pidió el usuario (D3); hoy tampoco llegan (slate-500 y slate-300). Quedan registrados como riesgo (§5), sin cambiarlos.

---

## 3. Archivos que se tocan

| Archivo | Cambio |
| --- | --- |
| `F/assets/layout/topbar/themes/_topbar_institucional.scss` (nuevo) | D5, D6 (valores), D7 |
| `F/assets/layout/topbar/_topbar.scss` | `@use` del tema nuevo (D5) |
| `F/assets/layout/topbar/_topbar_main.scss:156-184` | Variables del buscador con respaldo (D6) |
| `F/assets/layout/variables/_light.scss:2` | Fondo general `surface-50` (D9) |
| `F/assets/layout/_utils.scss:1`; `F/assets/styles.scss` | Borde de tarjetas (D10) |
| `Frontend/wms/nuxt.config.ts:6-22` | Primary teal y tokens de superficie (D9, D12) |
| `F/components/layout/AppConfig.vue` | `institucional` en `primaryColors` y `topbarThemes`; rama de `getPresetExt()`; cambio claro u oscuro (D8, D11, D14, D16) |
| `F/composables/prime/layout.js` | `defaultConfig` exportado, clave `-v2` (D13, D16) |
| `F/components/layout/AppTopbar.vue:75-79` | Nombre accesible del botón del panel (D15, D16) |
| `FT/unit/layout/layout-themes.spec.ts` (nuevo) | D17 |

---

## 4. Fase única · FE-1

**Orden:**
1. Rama (§0.2).
2. D5 a D8.
3. D9 a D12.
4. D13 a D15.
5. D17.
6. Verificación en navegador (§0.5).
7. Compuertas.

**Criterio de salida:**
- **Compuertas:** `yarn build` con código 0; `yarn test` en verde, con la guardia CHG-89 incluida; `yarn lint` con igual o menos errores que en `ff735fc` y cero en los archivos nuevos. Se informan las cifras antes y después.
- **Primera carga:** con `localStorage` vacío, la aplicación abre con barra `#0f172a`, menú `#0f172a`, botones `#0f766e` y fondo `#f8fafc`, sin parpadeo azul.
- **Panel de apariencia:** se puede volver a cualquier otro tema de barra, menú o primary, y la elección sobrevive a una recarga.
- **Ida y vuelta al oscuro:** pasar del tema claro al oscuro y volver deja el menú en `dark`.
- **Otros temas de barra:** con cualquier otro tema, el buscador y el badge se ven como hoy.
- **Colores calculados:** los de §2 coinciden en el navegador.

---

## 5. Riesgos

- **Contraste de los campos (§2):** el placeholder en slate-400 y el borde en slate-200 no llegan al mínimo. Es una decisión del usuario (D3); si en la QA cuesta ver los campos vacíos, el ajuste es volver a slate-500 y slate-300 en D9.
- **El menú depende de la surface:** el menú `dark` toma `{surface.900}`. Si alguien elige otra surface en el panel, el menú deja de ser idéntico a la barra (D2).
- **Hover más oscuro en todas partes (D9):** el hover en slate-200 afecta las filas resaltadas por `DEC-080` (`_wms-datatable.scss` y D38 de las tablas), las filas anuladas (`--p-red-50`) y el resaltado de la fila activa. La verificación revisa que se sigan distinguiendo.
- **Tarjetas anidadas (D10):** si alguna pantalla anida tarjetas de otra forma, puede quedar un borde doble. Se revisa en las pantallas de §0.5 y en el detalle de un depósito (`app-detail-card`).

---

## 6. Mensaje de commit

```
feat(tema): paleta institucional configurable: barra y menú #0f172a, primary teal-700 y superficies slate (DEC-090)
```

---

## 7. Cambios al hub al cerrar

- **`D/contexto/decisiones.md`:** `DEC-090`, «Paleta institucional», con D1, D2, D9, D10 y D13.
- **`D/contexto/convenciones-tecnicas.md` §3:** una viñeta «Tema». Dice dos cosas:
  - los temas de barra y menú son archivos SCSS registrados con `@use` y listados en `AppConfig.vue` (D17);
  - los tokens de superficie viven en `MyPreset` y se escriben con `{surface.N}`, sin colores fijos.
- **`D/planes/README.md`:** el estado de este plan.

---

## 8. Cierre de FE-1 (2026-12-02)

**Compuertas:**
- `yarn build`: código 0.
- `yarn test`: 209 archivos / 1311 pruebas en `ff735fc` → 210 / 1314, en verde. Con los cambios sin commit del usuario fallaba la guardia CHG-89; D15 la corrige.
- `yarn lint`: 279 errores → 279 y 430 avisos → 430, sin errores en los archivos nuevos.

**Verificación en navegador** (usuario Admin, `localhost:3000`):
- **Primera carga, `localStorage` vacío:** barra y menú `rgb(15,23,42)`, botón de menú `rgb(245,158,11)` con texto `rgb(15,23,42)`, iconos `rgb(203,213,225)`, `--p-primary-color` `#0f766e`, fondo `rgb(248,250,252)`, texto `#0f172a`. Tarjetas con borde `rgb(226,232,240)`, encabezados y divisores de tabla `rgb(241,245,249)`, borde de campos y hover `#e2e8f0`, placeholder `#94a3b8`.
- **Buscador:** panel `rgb(15,23,42)`, campo `rgba(255,255,255,.08)` con borde `.15` (`.45` con foco), texto `rgb(248,250,252)` y placeholder `rgb(148,163,184)`.
- **Badge:** `rgb(245,158,11)` con texto `rgb(15,23,42)`.
- **Barra amarilla:** el buscador vuelve al panel blanco sin borde.
- **Ida y vuelta al oscuro:** en el oscuro, los encabezados de tabla salen en `rgb(15,23,42)`, como en Aura; al volver al claro, el menú queda en `dark`.
- **Persistencia:** elegir `indigo` en el panel sobrevive a una recarga.

**Ajustes de ejecución, sin cambio de alcance:**
- **D14:** `defaultConfig` se entrega por el retorno de `useLayout()` y no como un `export` suelto, para no agregar un nombre global al auto-import.
- **D10:**
  - la regla de `.p-card` va en `_utils.scss`, junto a `.card`;
  - `.app-detail-card__body .card` (`F/assets/styles.scss:261`) no cambia: `app-detail-card` es una `<section>`, no una tarjeta, y su borde ya estaba puesto a propósito.
- **D6:** se agregó `--topbar-search-field-focus-border-color`. Sin ella, el borde del campo no cambiaba con el foco y el campo quedaba sin indicador de foco.
