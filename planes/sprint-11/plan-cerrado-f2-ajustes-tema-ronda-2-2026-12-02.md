# Plan cerrado — Fase 2 · Ajustes del tema, ronda 2: sin buscador, menú claro, superficie de Aura y avatar ámbar

> **Fecha:** 2 de diciembre de 2026. **Estado:** Aprobado por el usuario el 2026-12-02 («Apruebo el plan», con D10). **Ejecutado y cerrado el 2026-12-02:** FE-1 (FE `6de30c2`) quedó fusionada en `fase-2` (FE `3ade083`); la clave `-v3` (FE `753f0d7`, fusión `6195ace`) se sumó a pedido del usuario. Los cambios al hub de §5 están aplicados. Resultados en §7.
> **Origen:** pedido del usuario del 2026-12-02, después de los ajustes del tema (plan `D/planes/sprint-11/plan-cerrado-f2-ajustes-tema-2026-12-02.md`). Son siete ajustes, con una imagen del avatar (imagen 4). Sus respuestas a la ronda de este plan están en D4 y D9. D10 (la barra superior en móvil) lo pidió el usuario antes de aprobar el plan.
> **Base:** FE `fase-2` `96835be`, con un cambio local del usuario sin commit: `showConfigButton: true` en `F/composables/prime/layout.js:69`. Docs `main` `2ff66be`. Rama: `f2/ui-ajustes-tema-2`.
> **Alcance:** solo frontend y solo estilos, tema y menú. Sin cambios de backend, de contrato ni de datos.
> **Rutas:** relativas a `code_workspace/`. Prefijos: `F/` = `Frontend/wms/app/`; `FT/` = `Frontend/wms/test/`; `D/` = `docs/`.

---

## 0. Instrucciones para el ejecutor

1. **Lecturas mínimas:** `Frontend/wms/AGENTS.md`, `D/procesos/flujo-de-trabajo-agentes.md`, los dos planes del tema del 2026-12-02 y este plan completo.
2. **Rama y git:**
   - Crea `f2/ui-ajustes-tema-2` desde `fase-2`, conservando el cambio local del usuario.
   - El commit lleva `showConfigButton: false` (D9). Después del commit, vuelve a poner `true` en la copia de trabajo, sin commit, para que el usuario siga probando.
   - Push de la rama.
   - Con las compuertas en verde, fusiona en `fase-2` con `--no-ff` y haz push. Sin `push --force`.
3. **Líneas citadas:** son de `96835be`. Si el código no coincide con lo que dice este plan, pregunta en un solo mensaje.
4. **Verificación en navegador:** backend local y `yarn dev`, con Admin. Revisa en tema claro y oscuro, a 1440 y 768 px, con captura y los colores calculados.

---

## 1. Decisiones

| # | Decisión | Fuente |
| --- | --- | --- |
| D1 | **Sale el buscador por placa de la barra superior,** el campo visible y la lupa de pantallas angostas (`F/components/layout/AppTopbar.vue`). <br>• **Código que se quita:** `plateSearch`, `onPlateSearch`, `focusSearchInput`, `closeSearchPanel`, `searchInput`, `searchPanelRef` y `canSearchPlates`; también `usePermissions`, `ROLES` y `hasAnyRole` si quedan sin uso. <br>• **Estilos que se quitan:** el bloque `.layout-topbar-search-field` y la regla `.layout-topbar-search-compact` de `F/assets/layout/topbar/_topbar_main.scss`, y las reglas `&.layout-topbar-search` / `.layout-search-panel` del mismo archivo. <br>• **Variables que se quitan:** `--topbar-search-*` de `themes/_topbar_institucional.scss` y `themes/_topbar_dark.scss`. <br>• **Lo que sigue igual:** la búsqueda está en Trazabilidad. La página `/` conserva su lectura de `?plate=`, porque otros enlaces pueden usarla | Usuario, ajuste 1: «no es útil, el usuario puede buscar directamente en trazabilidad» |
| D2 | **Sale la sección «Ayuda» del menú lateral** (`F/components/layout/menu-model.ts:273-278`). <br>• **Acceso:** el centro de ayuda se abre desde el icono de la barra superior, para todos los roles. <br>• **Pruebas:** `FT/unit/layout/app-menu.spec.ts` deja de esperar «Ayuda» en las secciones de cada rol (`:27`, `:46`, `:94`, `:132-142`). <br>• **Guardias:** `/ayuda` sigue en `OUTSIDE` y `TITLE_RULE_EXEMPT` (`FT/unit/guards/list-pattern-routes.ts:92`, `:121`), porque la página no cambia | Usuario, ajuste 2 |
| D3 | **El menú lateral vuelve al tema `light` de PrimeVue en tema claro.** <br>• **Predeterminado:** `defaultConfig.menuTheme` pasa de `dark` a `light` (`F/composables/prime/layout.js`), y eso arrastra a «Restablecer tema institucional» y al regreso desde el oscuro. <br>• **Tema oscuro:** sigue con menú `dark` (`darkDefaults`). <br>• **Guardia:** se ajusta la regla de `FT/unit/layout/layout-themes.spec.ts` que espera `menuTheme: "dark"` | Usuario, ajuste 3 |
| D4 | **La superficie del tema claro vuelve a los tokens de Aura.** <br>• **Qué sale:** los ajustes de `DEC-090` D9 en `Frontend/wms/nuxt.config.ts`: `text`, `content.hoverBackground`, `formField`, `list.option` y `components.datatable`. <br>• **Fondo general:** vuelve a `var(--p-surface-100)` (`F/assets/layout/variables/_light.scss:2`). <br>• **Tarjetas:** sale el borde que se puso porque el fondo era slate-50 (`F/assets/layout/_utils.scss`: `.card`, `.p-card` y la regla de tarjetas anidadas). <br>• **Lo que se queda:** el primary institucional (teal-700) en `MyPreset`, la superficie `slate` en claro y `neutral` en oscuro | Usuario: «Tokens de Aura en claro» |
| D5 | **Avatar con iniciales en ámbar** (imagen 4). En `F/components/layout/AppUserAvatar.vue`, las iniciales pasan de teal-400 a amber-500 (`#f59e0b`, 4,82:1 sobre slate-700). El fondo slate-700 y el borde tenue no cambian | Usuario, ajuste 5 |
| D6 | **Espacio entre la barra superior y el menú:** `padding-top: 1rem` en `.layout-menu-container` (`F/assets/layout/sidebar/_sidebar_vertical.scss:19`). Desde que salió el perfil, la primera sección quedaba pegada a la barra. Los demás tipos de menú (slim, horizontal) no cambian | Usuario, ajuste 6 |
| D7 | **La barra del breadcrumb recupera su alto.** Al quitar «Cerrar sesión», el botón de 2.5rem ya no le daba altura y quedó con `padding: 0.125rem 2rem` (`F/assets/layout/_breadcrumb.scss:5`). Pasa a `padding: 0.75rem 2rem`, y se borra el bloque `.layout-breadcrumb-buttons` (`:27-35`), que ya no se usa | Usuario, ajuste 7 |
| D8 | **Lo que no cambia:** <br>• la barra institucional (`#0f172a`); <br>• el botón de tema, la ayuda, las notificaciones, el perfil y cerrar sesión en la barra; <br>• el modo oscuro de `darkDefaults`; <br>• el detalle del depósito en oscuro | Planes anteriores |
| D10 | **Barra superior de una sola fila bajo 992 px (tablet y móvil).** Hoy, en móvil, notificaciones, perfil, tema y cerrar sesión quedan detrás del botón ⋮ (`layout-topbar-mobile-button`). Al abrirlo, una segunda fila fija tapa el breadcrumb y el inicio del contenido (revisado a 375 px sobre `96835be`). <br>**Qué cambia en `F/assets/layout/_responsive.scss` (bloque `max-width: 991px`) y en `F/components/layout/AppTopbar.vue`:** <br>• **Fila única:** la barra queda en una fila, con `layout-topbar-start` a la izquierda (logo y botón de menú) y los iconos a la derecha. <br>• **Lo que sale:** el botón ⋮ y su desplegable (`onTopbarMenuToggle`, `topbarMenuActive` y la regla `.layout-topbar-menu-active`). <br>• **Iconos que quedan:** tema, ayuda, notificaciones, avatar (abre «Mi cuenta») y cerrar sesión, de 2.5rem con 0.5rem entre ellos. Siguen sin divisor y sin nombre ni correo (`DEC-090` ajustes del tema, D10). <br>• **Bajo 576 px (móvil):** <br>  – el logo pasa a la versión corta (`layout-topbar-logo-slim`, 41 px); <br>  – se oculta el icono de cerrar sesión, que sigue en «Mi cuenta». <br>  A 375 px caben así: logo, botón de menú, tema, ayuda, notificaciones y avatar. <br>• **Panel de notificaciones:** en móvil abre a todo el ancho, con 1rem de margen a los lados, para que no se salga de la pantalla. <br>• **Verificación:** 375, 576, 768 y 991 px, en tema claro y oscuro, con captura de cada ancho | Usuario, 2026-12-02: «asegurar también que en modo responsive, para móviles se mire bien el topbar» |
| D9 | **El engranaje sigue oculto en el código** (`showConfigButton: false`). La copia local del usuario conserva `true` sin commit (§0.2) | Usuario: «Oculto en el commit» |

---

## 2. Archivos que se tocan

| Archivo | Cambio |
| --- | --- |
| `F/components/layout/AppTopbar.vue` | D1, D10 |
| `F/assets/layout/topbar/_topbar_main.scss`; `themes/_topbar_institucional.scss`; `themes/_topbar_dark.scss` | D1 |
| `F/components/layout/menu-model.ts`; `FT/unit/layout/app-menu.spec.ts` | D2 |
| `F/composables/prime/layout.js`; `FT/unit/layout/layout-themes.spec.ts` | D3, D9 |
| `Frontend/wms/nuxt.config.ts`; `F/assets/layout/variables/_light.scss`; `F/assets/layout/_utils.scss` | D4 |
| `F/components/layout/AppUserAvatar.vue` | D5 |
| `F/assets/layout/sidebar/_sidebar_vertical.scss` | D6 |
| `F/assets/layout/_breadcrumb.scss` | D7 |
| `F/assets/layout/_responsive.scss`; `F/features/users/components/NotificationPanel.vue` (solo el ancho del panel en móvil) | D10 |

---

## 3. Fase única · FE-1

**Orden:**
1. Rama (§0.2).
2. D1 y D2.
3. D3 y D4.
4. D5 a D7.
5. D10.
6. Pruebas.
7. Verificación en navegador.
8. Compuertas.

**Criterio de salida:**
- **Compuertas:** `yarn build` con código 0; `yarn test` en verde; `yarn lint` con 276 errores o menos y cero en los archivos tocados que no los tenían. Se informan las cifras antes y después.
- **Tema claro, en el navegador:**
  - menú blanco con el ítem activo en teal claro;
  - fondo `rgb(241,245,249)` y tarjetas sin borde;
  - texto `#334155`, borde de campos `#cbd5e1` y encabezados de tabla blancos.
- **Barra superior:**
  - sin buscador;
  - avatar con iniciales `rgb(245,158,11)`;
  - breadcrumb con alto propio;
  - menú separado de la barra.
- **Menú lateral:** sin la sección «Ayuda». El icono de la barra abre `/ayuda`.
- **Tema oscuro:** barra y menú `#171717`, como antes. Al volver al claro, el menú queda `light`.
- **Móvil (D10):**
  - a 375 px, la barra es una sola fila con logo corto, botón de menú, tema, ayuda, notificaciones y avatar;
  - sin botón ⋮;
  - el breadcrumb no queda tapado;
  - el panel de notificaciones entra en la pantalla.

  Se revisa a 375, 576, 768 y 991 px.

---

## 4. Riesgos

- **Prioridades de DEC-090:** el hover y los encabezados de tabla vuelven a slate-100 y blanco. Era lo que había antes de `DEC-090`, así que no hay efecto nuevo sobre las filas resaltadas.
- **Menú blanco con barra `#0f172a`:** es la combinación que el usuario eligió. El contraste del texto del menú `light` es 10,3:1.

---

## 5. Cambios al hub al cerrar

- **`D/contexto/decisiones.md`:** una segunda adenda a `DEC-090` con D1 a D5 y D10.
- **`D/contexto/convenciones-tecnicas.md` §3, viñeta «Tema»:** la línea de los tokens de superficie pasa a decir que el tema claro usa los de Aura, y que solo el primary vive en `MyPreset`.
- **`D/planes/README.md`:** el estado de este plan.

---

## 6. Mensaje de commit

```
feat(tema): sin buscador en la barra, menú claro, superficie de Aura en tema claro, avatar ámbar y barra superior de una fila en móvil (DEC-090)
```

---

## 7. Cierre de FE-1 (2026-12-02)

**Compuertas:**
- `yarn build`: código 0.
- `yarn test`: 211 archivos / 1318 pruebas, en verde antes y después.
- `yarn lint`: 276 errores → 275 y 419 avisos → 415. Baja porque salió `focusSearchInput` (su `any`) y el marcado del buscador. Sin errores en los archivos tocados.

**Verificación en navegador** (Admin, `localhost:3000`):
- **Tema claro (1024 px):**
  - menú `rgb(255,255,255)` con el ítem activo en `rgb(19,78,74)` sobre `rgb(240,253,250)`;
  - fondo `rgb(241,245,249)` y tarjetas sin borde;
  - texto `#334155`, borde de campos `rgb(203,213,225)` y encabezados de tabla `rgb(255,255,255)`.
- **Barra superior:** sin buscador; avatar con iniciales `rgb(245,158,11)`; breadcrumb de 35 px con `padding` 0.75rem 2rem; menú con 1rem arriba.
- **Menú lateral:** sin «Centro de ayuda»; el icono de la barra abre `/ayuda`.
- **Tema oscuro:** barra y menú `rgb(23,23,23)`, fondo `rgb(10,10,10)`. Al volver al claro, el menú queda `layout-menu-light`.
- **Móvil (D10):**
  - **375 px:** una fila de 56 px con logo corto, botón de menú, tema, ayuda, notificaciones y avatar. Sin ⋮ ni cerrar sesión, y el breadcrumb queda a la vista. El panel de notificaciones va de 14 a 361 px (1rem por lado). El menú lateral abre sobre la página. Revisado también en oscuro.
  - **576 px:** logo completo y cerrar sesión visible.
  - **768 y 991 px:** una fila, solo el avatar del perfil y sin desborde horizontal.

**Ajustes de ejecución, sin cambio de alcance:**
- **D2:** `/ayuda` sale también de `OUTSIDE` y de `TITLE_RULE_EXEMPT` (`FT/unit/guards/list-pattern-routes.ts`). La guardia `list-pattern.spec.ts` exige que las rutas de esas listas estén en el menú, así que el «sigue en `OUTSIDE`» de D2 chocaba con D2; ganó D2. `TITLE_RULE_EXEMPT` queda vacía.
- **D10:** el panel de notificaciones toma el ancho en móvil con clases de Tailwind en el `Popover` (`max-sm:!left-4 max-sm:!right-4`, sin flecha), porque PrimeVue lo posiciona con estilo en línea. También salió `.app-config-mobile-button` (`_config.scss`, `_responsive.scss`), que solo usaba la fila de móvil.
- **D3, configuración guardada:** al cierre, quien ya tuviera `wms-layout-config-v2` con `menuTheme: "dark"` seguía con el menú oscuro. El usuario pidió subir la clave (2026-12-02, «Yes, bump to v3»): `LAYOUT_STORAGE_KEY` pasa a `wms-layout-config-v3` (FE `753f0d7`, fusión `6195ace`). Verificado: con `-v2` en `dark` y `-v3` vacía, el menú arranca `light`. Compuertas de nuevo: build 0, 211 / 1318 en verde, lint 275 errores.

