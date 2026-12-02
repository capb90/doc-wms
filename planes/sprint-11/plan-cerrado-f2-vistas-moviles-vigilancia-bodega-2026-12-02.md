# Plan cerrado — Fase 2 · Vistas móviles de Vigilancia y Bodega: tarjetas en el celular y app instalable (PWA)

> **Fecha:** 2 de diciembre de 2026. **Estado:** Aprobado por el usuario el 2026-12-02 («Apruebo el plan»), con la alternativa A, la PWA y §8. FE-1 a FE-4 cerradas el 2026-12-02 (§9): plan ejecutado completo, en `fase-2` a la espera de la QA del usuario.
> **Origen:** pedido del usuario del 2026-12-02. Primero para Vigilancia: «el operario va a estar utilizando la app desde un celular […] para registrar una salida debe hacer scroll horizontal al botón, lo que puede conllevar a errores porque no tiene la placa junto». Después, para Bodega: «también debemos aplicar el mismo ajuste, los operarios trabajan en móvil». Las alternativas se compararon en un prototipo, el lienzo «Vistas móviles WMS» (privado del usuario). Eran A (tarjetas), B (columnas fijas) y C (tabla mínima con hoja inferior); también se evaluó una app móvil aparte. El usuario eligió A y sumó la PWA, el 2026-12-02: «Sí, apruebo la opción A y agrega el PWA».
> **Base:** FE `fase-2` `6195ace`. Docs `main` `1cc2c61`. Rama: `f2/ui-vistas-moviles`.
> **Alcance:** solo frontend. Sin cambios de backend, de contrato ni de datos. El escritorio (992 px o más) no cambia, salvo el aviso de versión nueva de la PWA (D15).
> **Rutas:** relativas a `code_workspace/`. Prefijos: `F/` = `Frontend/wms/app/`; `FT/` = `Frontend/wms/test/`; `D/` = `docs/`.

---

## 0. Instrucciones para el ejecutor

1. Lee este plan completo; §1 manda sobre el resto.
2. **Rama:** `f2/ui-vistas-moviles` desde `fase-2`. Si el usuario tiene `showConfigButton: true` sin commit en `F/composables/prime/layout.js`, no lo incluyas en los commits.
3. **Una fase por turno** (§3), con su commit, push y fusión `--no-ff` en `fase-2` (`DEC-081`).
4. **Servidor de desarrollo:** después de cambiar de rama, recarga y vuelve a medir. Si un cambio de `nuxt.config.ts` no aparece, `touch nuxt.config.ts`.

---

## 1. Decisiones

**Lo que se midió (2026-12-02, 375 px, `fase-2` `6195ace`):** las ocho tablas del alcance se desbordan. En un contenedor de 291 px, la tabla mide de 711 px (Salida) a 1056 px (Historial de salidas y Novedades). La columna de acciones empieza entre los 543 y los 1030 px, fuera de la pantalla. Los diálogos ya se adaptan: «Recepción física de mercancía» ocupa los 375 px sin desborde. `AppDetailDrawer` tiene `maxWidth: 100vw` y `AppCrudDialog` tiene `breakpoints`.

**Alternativas evaluadas** (2026-12-02, con el prototipo):

| Alternativa | Resultado | Por qué |
| --- | --- | --- |
| **A · Tarjetas bajo 992 px** | **Elegida** | La placa va junto a la acción y en el texto de la confirmación. Los botones tienen texto y 44 px de alto. Conserva la confirmación en la fila (D29). Sirve igual en Bodega con dos acciones. Se hace una vez en `AppDataTable` |
| B · Columnas fijas (placa y acción) | Descartada | Sigue el desplazamiento horizontal en el centro. La acción queda como ícono pequeño y no caben dos acciones |
| C · Tabla mínima + hoja inferior | Descartada | Exige un componente nuevo (la hoja), oculta los datos tras un toque y cambia el patrón aprobado de confirmar en la fila |
| App móvil aparte (nativa o híbrida) | Descartada por ahora | No hay necesidades nativas documentadas (escáner industrial, trabajo sin conexión, impresión por Bluetooth, push con el teléfono bloqueado). Duplicaría la interfaz. Si aparecen, Capacitor puede empaquetar esta misma app |
| PWA instalable | **Agregada** (D12 a D17) | Ícono en el inicio y pantalla completa a bajo costo, sobre la misma app |

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D1 | **Pantallas del alcance.** <br>• **Vigilancia:** Salida (`F/pages/operations/entries/exits.vue`) e Historial (`F/pages/operations/entries/history.vue`; §8 P1: sí). Ingreso (`F/pages/operations/entries/index.vue`) es un formulario sin tabla: solo se verifica a 375 px. <br>• **Bodega:** <br>  – Recepción (`F/pages/warehouse/receptions/index.vue`) y su Historial (`…/receptions/history.vue`); <br>  – Órdenes de salida (`F/pages/warehouse/exits/index.vue`) y su Historial (`…/exits/history.vue`); <br>  – Montacargas (`F/pages/warehouse/forklift/index.vue`); <br>  – Inventario (`F/pages/warehouse/inventory/index.vue`), con sus pestañas Existencias, Movimientos y Ubicaciones; <br>  – Novedades (`F/pages/warehouse/novelties/index.vue`). <br>• **Fuera del alcance:** los demás módulos. El mecanismo es opcional por tabla (D2), así que otra pantalla puede usarlo después con su propio plan | Usuario, 2026-12-02 |
| D2 | **Un solo mecanismo en `AppDataTable`** (`F/components/app/AppDataTable.vue`), en lugar de una vista por página. <br>• **La prop:** `mobileCards` (booleano, por omisión `false`), aditiva como `expandable` o `stickyActions`. <br>• **Bajo 992 px** (el mismo corte del menú y de la barra superior, `$breakpoint`), una tabla con `mobileCards` se pinta como una lista de tarjetas. Usa `useMediaQuery("(max-width: 991.98px)")` de `@vueuse/core`, como `AppListDetail.vue:92`. <br>• **Lo que comparte con la tabla:** las mismas filas (página, orden y filtros, en `client` y en `server`), el mismo `v-model:state` y los mismos slots (`cell-<campo>`, `actions`, `empty`, `footer`, `filter-<campo>`, `toolbar`, `toolbarEnd`, `globalFilters`). <br>• **Organización:** la lista va en un componente nuevo, `F/components/app/AppDataTableCards.vue`, que `AppDataTable` monta en lugar de `<DataTable>`. <br>• **Lo que no cambia:** sin la prop, o con 992 px o más, la tabla queda igual | PI-32 (un patrón, una forma); `AppListDetail.vue:92` |
| D3 | **Qué muestra cada tarjeta.** Lo dice cada columna con una propiedad nueva de `AppColumn` (`F/types/app-table.ts`), `card`, con cuatro valores: <br>• **`"title"`:** el identificador, arriba a la izquierda, en grande y en negrita (placa, vehículo, producto). Una sola columna por tabla. <br>• **`"badge"`:** el estado o el tiempo, arriba a la derecha (el `Tag` de la celda). Cero o una. <br>• **`"field"`** (por omisión): par «encabezado: valor» en una cuadrícula de dos columnas bajo el título. <br>• **`"more"`:** igual que `field`, pero se ve solo al tocar «Ver más» en la tarjeta. Sirve para las columnas de consulta poco usadas. <br>**Celdas:** cada celda se pinta con su slot `cell-<campo>` o con su `format`, igual que en la tabla. La asignación de cada pantalla está en §2.2 | Diseño de tarjeta de la recomendación al usuario |
| D4 | **Acciones de la tarjeta, al pie y con texto.** `AppRowActions` (`F/components/app/AppRowActions.vue`) recibe una prop nueva, `layout: "inline" \| "stacked"` (por omisión `inline`). <br>• **En `stacked`:** cada acción visible es un botón con ícono y texto, de al menos 2.75rem (44 px) de alto, y los botones ocupan el ancho de la tarjeta. Con más de tres acciones sigue el menú, pero con un botón «Acciones» con texto, no el ⋮ solo (la regla de `MAX_ROW_BUTTONS` no cambia). <br>• **Nombre accesible:** se conserva el actual con el sujeto («Completar recepción: QAI051 · 2026BA00003»). <br>• **Uso:** `AppDataTable` no toca el slot `actions`: cada página pasa `layout` según el modo. El slot recibe una prop nueva, `cards: boolean`, con la que la página elige `stacked` | Usuario: errores por no ver la placa junto al botón; WCAG 2.5.8 (objetivo táctil) |
| D5 | **Filtros en tarjetas.** La fila de filtros de la tabla no existe en tarjetas, así que van en un bloque «Filtros» sobre la lista, con el mismo estado y el mismo «Limpiar filtros»: <br>• **El filtro de la columna `title`** queda siempre a la vista, a todo el ancho (la placa en Vigilancia). Si la página tiene el slot `filter-<campo>`, se usa ese. <br>• **Los demás filtros** van en un bloque plegable «Más filtros», que muestra cuántos hay activos. Uno debajo del otro, a todo el ancho, cada uno con el encabezado de su columna como etiqueta (§8 P2: sí) | PI-01, PI-03 (los mismos filtros) |
| D6 | **Orden en tarjetas.** Si la tabla tiene columnas ordenables, el bloque de filtros suma «Ordenar por»: <br>• un `Select` con las columnas ordenables; <br>• un botón de ícono que invierte el orden, con `aria-label` «Orden ascendente» o «Orden descendente». <br>Escribe en `state.sortField` y `state.sortOrder`, como el clic en el encabezado (§8 P2: sí) | Paridad con la tabla |
| D7 | **Paginación en tarjetas.** El mismo paginador, con una plantilla corta: anterior, «Página n de m» y siguiente. Las tablas sin paginador (Salida) muestran todas las tarjetas | `TABLE_PAGINATOR_TEMPLATE` (`F/shared/utils/table.ts`) |
| D8 | **Salida de Vigilancia, la confirmación dentro de la tarjeta.** Se mantiene lo aprobado (ajustes previos a la QA, D29 a D31): confirmación en la misma fila, sin modal. En tarjetas: <br>• «Registrar salida» va a todo el ancho, al pie de la tarjeta. <br>• Al tocarlo, la tarjeta se resalta con `rowClass` (`exit-row--confirming`, que se aplica también a la tarjeta). Aparecen «Cancelar» y **«Confirmar salida de {placa}»**, con la placa en el texto del botón. <br>• El filtro de placa queda fijo arriba mientras se recorre la lista (`position: sticky`, bajo la barra superior), con `autocapitalize="characters"` y `enterkeyhint="go"`. <br>• `Enter` y `Esc` siguen igual. El aviso de éxito sigue arriba. <br>• En escritorio, el botón de la fila sigue diciendo «Confirmar salida» | Usuario, ajuste de la Salida; `exits.vue` D29 |
| D9 | **Tarjetas en 1 o 2 columnas.** Bajo 576 px, una tarjeta por fila. De 576 a 991 px, dos por fila (tablet), con la cuadrícula de Tailwind (§8 P3: sí) | Uso del ancho en tablet |
| D10 | **Accesibilidad de la lista.** <br>• **Lista:** `<ul role="list">` con el `aria-label` de la tabla. <br>• **Cada tarjeta:** un `<article>` con `aria-labelledby` hacia su título. <br>• **«Ver más»:** con `aria-expanded`. <br>• **Vacío:** el slot `empty` se pinta en lugar de la lista. <br>• **Cargando:** un `ProgressSpinner` con `aria-label` «Cargando». <br>Tema claro y oscuro con los tokens de superficie (`--p-content-background`, `--p-content-border-color`), sin colores fijos | Convenciones §3 «Tema»; guardia CHG-89 |
| D11 | **Lo que no cambia:** <br>• la tabla en escritorio; <br>• los diálogos y paneles (ya se adaptan; se verifican a 375 px en §3); <br>• los permisos y las rutas; <br>• `stickyActions`, que sigue para las tablas sin `mobileCards` (Depósitos de Facturación) | `DEC-005`; medición de §1 |
| D12 | **PWA con `@vite-pwa/nuxt`** (compatible con Nuxt 4; el proyecto usa `nuxt ^4.2.1`). Se registra el módulo en `Frontend/wms/nuxt.config.ts` con: <br>• `registerType: "prompt"` (D15); <br>• el manifiesto de D13; <br>• Workbox según D14. <br>Funciona con `ssr: false` y el `200.html` que sirve Caddy. Con `yarn dev` queda apagada (`devOptions.enabled: false`) | Usuario: «agrega el PWA» |
| D13 | **Manifiesto:** <br>• `name` «WMS Bodegas Asociadas» y `short_name` «WMS»; `lang` `es-CO`; <br>• `start_url` `/`: el middleware ya lleva a cada rol a su inicio (`DEC-089`); <br>• `display` `standalone` y `orientation` `portrait`; <br>• `theme_color` `#0f172a` (la barra superior) y `background_color` `#f1f5f9`; <br>• íconos de 192 y 512 px, y uno `maskable` de 512, en `Frontend/wms/public/pwa/`. Por §8 P4 son **provisionales**: un SVG cuadrado, `public/pwa/icon.svg`, con «BA» en ámbar `#f59e0b` sobre `#0f172a` y esquinas redondeadas. Los PNG (64, 192, 512, `maskable` 512 y `apple-touch-icon` 180) se generan con `@vite-pwa/assets-generator` (`yarn add -D`) y se suben al repo. Cuando llegue el ícono definitivo, se reemplaza el SVG y se regeneran. <br>`app.head` suma `theme-color`, `apple-touch-icon` (180 px) y `apple-mobile-web-app-capable` | Paleta `DEC-090` |
| D14 | **Qué guarda el service worker:** solo la aplicación (el `precache` del build: JS, CSS, fuentes e íconos). <br>• **Datos:** nada del API. Está en otro dominio (`api.*`) y no hay reglas de `runtimeCaching`, así que todo dato viene del servidor. <br>• **Navegación:** `navigateFallback` `/200.html`, el mismo de Caddy, con `navigateFallbackDenylist` para `/api` y `/hubs`. <br>• **Sin conexión:** la app abre y muestra el aviso de conexión que ya existe (`AppConnectionBanner.vue`). No se registra nada sin conexión | Sin trabajo sin conexión documentado (§1, alternativas) |
| D15 | **Versión nueva, con aviso y sin recarga sola.** Al publicar una versión, la app muestra un aviso fijo abajo: «Hay una versión nueva del WMS», con el botón «Actualizar». No recarga por su cuenta, para no perder un formulario a medio llenar. Va en un componente nuevo, `F/components/app/AppUpdateBanner.vue`, montado en `F/app.vue` junto a `AppConnectionBanner`, con `$pwa` del módulo | Riesgo de perder datos con `autoUpdate` |
| D16 | **«Instalar la app» en «Mi cuenta»** (`F/components/layout/AppRightMenu.vue`): <br>• **Android y Chrome:** el botón aparece solo si el navegador lo permite (`beforeinstallprompt`) y la app no está instalada. Abre el diálogo de instalación del sistema. <br>• **iPhone:** iOS no tiene ese evento. Un texto corto: «En Safari: Compartir › Agregar a inicio». <br>• **Escritorio:** se ve igual en el panel, sin otro cambio | Instalación visible para los operarios |
| D17 | **Caché del servidor:** Caddy no manda `Cache-Control`. El navegador revisa el `sw.js` sin su caché (`updateViaCache: "imports"`, el valor por omisión), así que no hace falta tocar el `Caddyfile`. El `staticwebapp.config.json` suma `/sw.js`, `/workbox-*.js` y `/manifest.webmanifest` a `navigationFallback.exclude` | `Backend/wms-api/deploy/staging/Caddyfile`; `Frontend/wms/public/staticwebapp.config.json` |

---

## 2. Contrato del componente y asignación por pantalla

### 2.1 Contrato

- **`AppColumn<T>.card?: "title" | "badge" | "field" | "more"`** (`F/types/app-table.ts`). Sin valor, `field`.
- **`AppDataTable`:**
  - prop `mobileCards?: boolean` (por omisión `false`);
  - el slot `actions` pasa a recibir `{ row: T; cards: boolean }`.
- **`AppRowActions`:** prop `layout?: "inline" | "stacked"` (por omisión `inline`).
- **`AppDataTableCards`** (nuevo, interno de `AppDataTable`): recibe las filas ya filtradas y ordenadas, las columnas, `dataKey`, `rowClass`, `ariaLabel` y `loading`, y reexpone los slots de celda y de acciones.

### 2.2 Asignación por pantalla

En cada pantalla, `mobileCards` se activa y el slot `actions` pasa `:layout="cards ? 'stacked' : 'inline'"`. Las columnas sin `card` en la tabla son `field`.

| Pantalla | `title` | `badge` | `more` |
| --- | --- | --- | --- |
| Vigilancia · Salida | Placa | En planta | — |
| Vigilancia · Historial | Placa | Estado | Corrección |
| Bodega · Recepción | Vehículo | Tiempo desde el pesaje | — |
| Bodega · Historial de recepciones | Vehículo | Tipo | Tiempo desde el pesaje |
| Bodega · Órdenes de salida | Placas | Tiempo desde la guía | Tiquetes |
| Bodega · Historial de salidas | Placas | Estado | Registro de Bodega, Cuadrilla |
| Bodega · Montacargas | Placa | — | Horómetro inicial |
| Bodega · Inventario · Existencias | Producto | Disponible | Recibido, Reservado |
| Bodega · Inventario · Movimientos (las dos tablas) | Producto | Tipo | Stock anterior, Origen, Motivo, Usuario |
| Bodega · Inventario · Ubicaciones | Código | Disponible | Capacidad |
| Bodega · Novedades | Producto | Tipo | Buena, Dañada, Faltante, Sobrante, Registrada por |

---

## 3. Fases

Cuatro fases, en orden, una por turno. Cada una cierra con las compuertas de §5, su commit, push y fusión en `fase-2`.

### FE-1 · Mecanismo (`AppDataTable`, `AppDataTableCards`, `AppRowActions`)

- D2 a D7, D9 y D10. Ninguna página activa `mobileCards` en esta fase.
- **Galería:** la tabla de ejemplo de `/dev/components` activa `mobileCards` para revisar el patrón (PI-32).
- **Pruebas** (`FT/unit/components/AppDataTable.spec.ts` y `AppRowActions.spec.ts`), con `useMediaQuery` simulado:
  - sin `mobileCards`, o en escritorio, se pinta `<DataTable>` como hoy;
  - en tarjetas: título, badge, campos y «Ver más» según `card`, una tarjeta por fila;
  - el slot `actions` recibe `cards: true`;
  - el filtro del título y «Más filtros» escriben en el estado, y «Limpiar filtros» los borra;
  - «Ordenar por» escribe `sortField` y `sortOrder`;
  - `rowClass` llega a la tarjeta;
  - `stacked` pinta los botones con texto y el menú con «Acciones».
- **Criterio de salida:** compuertas en verde y la galería revisada a 375, 576 y 768 px, en claro y oscuro.

### FE-2 · Vigilancia

- **Salida (D8)** y, según P1, **Historial**: se activan `mobileCards` y la asignación de §2.2.
- **Pruebas:** hoy no hay prueba de página de la Salida; se crea `FT/components/entries/exits-page.spec.ts`. En tarjetas: la confirmación muestra «Confirmar salida de {placa}» y la tarjeta queda resaltada; `Enter` con una sola tarjeta pide la confirmación y un segundo `Enter` la registra.
- **Criterio de salida:**
  - a 375 px, registrar la salida de un camión sin desplazarse a lo ancho y viendo la placa en el botón;
  - Ingreso se ve completo a 375 px;
  - escritorio sin cambios.

### FE-3 · Bodega

- Las siete pantallas de D1, con la asignación de §2.2.
- **Criterio de salida:** a 375 px, en cada pantalla, la acción principal de una fila se toca sin desplazarse a lo ancho y abre su diálogo o panel completo. Las acciones son:
  - Completar recepción, Montacargas y Finalizar montacargas;
  - Ver detalle de los historiales;
  - las acciones de Órdenes de salida;
  - Finalizar y Ver detalle en Montacargas;
  - Ubicaciones y Registrar novedad en Inventario;
  - Editar, Imprimir y Anular en Novedades.
  
  Se revisa también a 768 px y en escritorio, en claro y oscuro.

### FE-4 · PWA (D12 a D17)

- **Dependencia:** `@vite-pwa/nuxt` con `yarn add -D`, en una versión compatible con Nuxt 4.
- **Archivos:** el módulo en `nuxt.config.ts`, los íconos en `public/pwa/`, `AppUpdateBanner.vue`, «Instalar la app» en `AppRightMenu.vue` y `staticwebapp.config.json`.
- **Pruebas:**
  - una guardia en `FT/unit/` que lee la configuración del módulo: sin `runtimeCaching` del API, `registerType: "prompt"`, `navigateFallback: "/200.html"` y los íconos del manifiesto en disco;
  - en `AppUpdateBanner` y «Instalar la app», con el módulo simulado: el aviso sale solo con una versión nueva y «Actualizar» llama a `updateServiceWorker`; el botón de instalar sale solo con `beforeinstallprompt`.
- **Verificación con `yarn build` y `yarn preview`:**
  - el manifiesto y el service worker se registran (en Application, sin errores);
  - Chrome ofrece instalar;
  - la app instalada abre a pantalla completa en el inicio del rol;
  - con una segunda compilación aparece el aviso de versión nueva;
  - sin conexión, abre y muestra el aviso de conexión;
  - las llamadas al API no salen del service worker.
- **Criterio de salida:** compuertas en verde y la instalación revisada en el navegador. La prueba en un celular real queda para la QA del usuario en staging, que ya tiene HTTPS.

---

## 4. Riesgos

- **Dos maquetas de la misma lista.** Una celda puede verse bien en la tabla y apretada en la tarjeta. Se mitiga con la revisión de cada pantalla a 375 px y con `more` para lo poco usado.
- **Celdas con anchos fijos.** Hay celdas que suponen el ancho de su columna (las de `stickyActions`, por ejemplo). En la tarjeta, cada valor ocupa su celda de la cuadrícula, con `min-width: 0` y cortes de línea.
- **`useMediaQuery` en las pruebas.** Happy DOM no tiene `matchMedia` real: se simula en cada prueba que lo necesite.
- **Una versión vieja en caché.** Un service worker mal configurado puede dejar a un operario con una versión vieja. D15 y D17 lo cubren, y el aviso de versión nueva se prueba en FE-4.
- **Sesión y datos.** El token sigue en `localStorage`, como hoy. El service worker no guarda respuestas del API (D14), así que no quedan datos de clientes en la caché del teléfono.
- **Rendimiento con listas largas.** Salida no pagina (32 camiones hoy); las tarjetas pesan poco. No se virtualiza.

---

## 5. Compuertas de cada fase

- `yarn build`: código 0. Si cambia `app/components.d.ts` por la generación, se restaura.
- `yarn test`: en verde. Base: 211 archivos / 1318 pruebas.
- `yarn lint`: 275 errores o menos (base 275 / 415 avisos), sin errores en archivos nuevos.
- Verificación en el navegador con capturas a 375 px de cada pantalla de la fase.

---

## 6. Cambios al hub al cerrar

- **`D/contexto/decisiones.md`:** una decisión nueva, «Vistas móviles: tarjetas bajo 992 px en Vigilancia y Bodega, y app instalable (PWA)», con las alternativas descartadas, D1 a D5, D8 y D12 a D16.
- **`D/contexto/patrones-de-interfaz.md`:** una regla nueva, PI-33. Las listas que se usan en el celular activan `mobileCards`, y cada columna dice su papel en la tarjeta (`card`). Las acciones de la tarjeta llevan texto y miden 44 px de alto o más.
- **`D/contexto/convenciones-tecnicas.md` §3:** `mobileCards`, `card` y `layout` de `AppRowActions`; y la PWA: el service worker no guarda datos del API, y una versión nueva se ofrece con aviso, sin recarga automática.
- **`D/planes/README.md`:** el estado de este plan.

---

## 7. Mensajes de commit

- **FE-1:** `feat(ui): tarjetas en el celular para AppDataTable (mobileCards) y acciones con texto en AppRowActions`
- **FE-2:** `feat(vigilancia): Salida e Historial en tarjetas en el celular, con la placa en la confirmación de salida`
- **FE-3:** `feat(bodega): recepción, salidas, montacargas, inventario y novedades en tarjetas en el celular`
- **FE-4:** `feat(pwa): app instalable con aviso de versión nueva, sin caché de datos del API`

---

## 8. Preguntas para el usuario (respondidas el 2026-12-02)

| N.º | Pregunta | Respuesta |
| --- | --- | --- |
| P1 | ¿El Historial de Vigilancia también pasa a tarjetas? | Sí (D1) |
| P2 | ¿Filtros y orden en el celular? | La placa o el identificador siempre visible, «Más filtros» plegable y «Ordenar por» (D5, D6) |
| P3 | ¿Tablets de 576 a 991 px? | Tarjetas en dos columnas (D9) |
| P4 | ¿Ícono de la app? | Uno provisional en SVG, «BA» en ámbar sobre `#0f172a`, hasta que llegue el definitivo (D13) |

## 9. Cierre de fases

### FE-1 · cerrada el 2026-12-02

- **Commits** en `f2/ui-vistas-moviles`: `af076e3` (código) y `5bb4040` (prueba de «Limpiar filtros» en tarjetas). Fusiones en `fase-2`: `d61488a` y `7122ad4`.
- **Compuertas** (base: `fase-2` en `6195ace`):

  | Compuerta | Antes | Después |
  | --- | --- | --- |
  | `yarn test` | 211 archivos, 1318 pruebas | 211 archivos, 1326 pruebas, todas en verde |
  | `yarn lint` | 275 errores, 415 avisos | 275 errores, 415 avisos; ninguno en archivos nuevos |
  | `yarn build` | exit 0 | exit 0 |

- **Cambios:**
  - `AppDataTable`: prop `mobileCards` con `useMediaQuery("(max-width: 991.98px)")`, el bloque «Filtros» (filtro del título a la vista, «Más filtros · n», «Ordenar por» con el botón de dirección), el paginador compacto y el slot `actions` con `cards`. En tarjetas, la barra vacía no se pinta.
  - `AppDataTableCards.vue` (nuevo): `ul role="list"`, `article` con `aria-labelledby`, título, insignia, `dl` en dos columnas, «Ver más» con `aria-expanded` y `aria-controls`, «Cargando» con `role="status"` y el slot `empty`. Una columna bajo 576 px y dos de 576 a 991 px.
  - `AppDataTableFilter.vue` (nuevo): el control de filtro, compartido por la fila de filtros de la tabla y el bloque de las tarjetas, para no duplicarlo. La tabla de escritorio pinta lo mismo (las 22 pruebas anteriores siguen en verde).
  - `AppColumn.card` (`title`, `badge`, `field`, `more`) en `app-table.ts`.
  - `AppRowActions`: prop `layout` (`inline` o `stacked`). La tarjeta provee `stacked` con `ROW_ACTIONS_LAYOUT_KEY`, así que las páginas con `AppRowActions` no tienen que pasarlo en FE-3. Los botones apilados miden 44 px fijos, porque la raíz del WMS es de 14 px y `2.75rem` daba 38,5 px.
  - Galería `/dev/components`: sección «Tabla en tarjetas en el celular» con filtros, orden, paginador y acciones.
- **Revisión en el navegador:**
  - 375 px en claro: una columna, sin desplazamiento horizontal; el filtro de placa aplica y aparece «Limpiar filtros».
  - 576 px y 768 px en oscuro: dos columnas y botones de 44 px.
  - 1024 px: la tabla de siempre, con botones de solo icono.
- **Pendientes:** FE-2 (Vigilancia), FE-3 (Bodega) y FE-4 (PWA), cada una en su turno. Los cambios al hub de §6 (DEC, PI-33 y `convenciones-tecnicas.md`) se hacen al cerrar la última fase.

### FE-2 · cerrada el 2026-12-02

- **Commit** en `f2/ui-vistas-moviles`: `ecf118d`. Fusión en `fase-2`: `fe8bc17`.
- **Compuertas** (base: cierre de FE-1):

  | Compuerta | Antes | Después |
  | --- | --- | --- |
  | `yarn test` | 211 archivos, 1326 pruebas | 212 archivos, 1331 pruebas, todas en verde |
  | `yarn lint` | 275 errores, 415 avisos | 275 errores, 415 avisos; ninguno en archivos nuevos |
  | `yarn build` | exit 0 | exit 0 |

- **Cambios:**
  - **Salida** (`exits.vue`, D8):
    - `mobileCards`, con la placa como `title` y «En planta» como `badge`.
    - En tarjeta, «Registrar salida» va a todo el ancho (44 px). Al tocarlo, la tarjeta se resalta (`exit-row--confirming`, con el borde primario) y aparecen «Confirmar salida de {placa}» (48 px, con el foco) y «Cancelar», este con el fondo de la tarjeta para que se vea su borde sobre el resaltado.
    - El bloque de filtros queda fijo a 56 px (bajo la barra superior) por debajo de 992 px. El campo de placa mide 44 px y tiene `autocapitalize="characters"` y `enterkeyhint="go"`; los dos atributos también aplican en escritorio, sin efecto visible.
    - `Enter` y `Esc` no cambian. En escritorio sigue «Confirmar salida».
  - **Historial** (`history.vue`): `mobileCards`, con la placa como `title`, Estado como `badge` y Corrección como `more`. Las acciones pasan `layout` según `cards` (§2.2); el menú se abre con «Acciones» con texto.
  - **Prueba nueva:** `FT/components/entries/exits-page.spec.ts`, con cinco casos:
    - tarjetas y atributos del filtro;
    - confirmación con la placa, foco y «Cancelar»;
    - registro;
    - `Enter`, `Esc` y `Enter` dos veces con una sola tarjeta;
    - escritorio.
- **Revisión en el navegador:**
  - **375 px:**
    - Salida: confirmación en la tarjeta y filtro fijo al recorrer la lista, sin desplazamiento horizontal. No se confirmó ninguna salida real.
    - Historial: «Acciones» de 44 px con su menú dentro de la pantalla, y «Página 1 de 5» → «Página 2 de 5» en modo servidor.
    - Ingreso: completo, sin desborde.
  - **768 px en oscuro:** Salida en dos columnas.
  - **1024 px:** tabla con «Confirmar salida» en la fila.
- **Observación para la QA:** el aviso de éxito («{placa} salió a las…») sigue arriba, como pide D8. Si el operario confirma una tarjeta de más abajo, el aviso queda fuera de la vista hasta que suba. Lo compensa que la lista se limpia y la tarjeta desaparece. Si la QA lo pide, se puede llevar el aviso a la vista; eso necesita una decisión.

### FE-3 · cerrada el 2026-12-02

- **Commit** en `f2/ui-vistas-moviles`: `15c5f26`. Fusión en `fase-2`: `b5bc5e7`.
- **Compuertas** (base: cierre de FE-2):

  | Compuerta | Antes | Después |
  | --- | --- | --- |
  | `yarn test` | 212 archivos, 1331 pruebas | 213 archivos, 1335 pruebas, todas en verde |
  | `yarn lint` | 275 errores, 415 avisos | 275 errores, 415 avisos; ninguno en archivos tocados |
  | `yarn build` | exit 0 | exit 0 |

- **Cambios:**
  - **Las siete pantallas de D1** (Recepción y su Historial, Órdenes de salida y su Historial, Montacargas, Inventario con sus tres pestañas, Novedades): `mobileCards`, los papeles de §2.2 y `layout` según `cards` en `AppRowActions`.
  - **Encabezado en la insignia** (`AppDataTableCards`): la insignia lleva encima, en pequeño, el encabezado de su columna, como las etiquetas de los campos. Sin él, «Disponible» de Existencias era un número suelto y el de Ubicaciones un «Sí» sin contexto. Aplica a todas las tarjetas, incluida la Salida de Vigilancia (FE-2); las pruebas leen el valor en `.app-data-card__badge-value`.
  - **Novedades:** la anulada lleva el rojo tenue también en la tarjeta (`:has(.novelty-row-voided)`), en claro y oscuro.
  - **Inventario:** a 375 px, las tres pestañas medían 388 px y ensanchaban el documento a 416 px. Ahora las pestañas tienen `scrollable` y la barra de `AppDataTable` en tarjetas no pasa del ancho (`min-width: 0`). En escritorio no cambia: no aparecen botones de desplazamiento.
  - **Prueba nueva:** `FT/components/warehouse/warehouse-mobile-cards.spec.ts`, con cuatro casos:
    - Recepción: título, insignia y «Completar recepción», que abre su diálogo;
    - Novedades: título, insignia, «Ver más», tres acciones con texto y «Anular», que abre su diálogo;
    - la anulada con su marca en la tarjeta;
    - escritorio en tabla.
- **Alcance:** §2.2 nombraba «Movimientos (las dos tablas)», pero en Inventario hay una sola. La otra tabla de movimientos está en `F/pages/reports/warehouse-movements.vue` (Informes), fuera del alcance de D1. Gana D1 (`DEC-002`): solo se cambió la de Inventario.
- **Revisión en el navegador:**
  - **A 375 px, sin desplazamiento horizontal en ninguna pantalla.** Cada acción abrió su diálogo o panel a todo el ancho, sin desborde interno, y se cerró sin guardar:
    - Completar recepción y Montacargas;
    - Ver detalle de los dos historiales;
    - Ejecutar salida y Registrar salida de patio;
    - Finalizar y Ver detalle en Montacargas;
    - Ubicaciones y Registrar novedad en Existencias, y Ver contenido en Ubicaciones;
    - Editar y Anular en Novedades.
  - **Sin probar en el navegador:**
    - «Imprimir» de Novedades, porque genera el reporte; usa el mismo manejador que en escritorio.
    - «Finalizar montacargas» de Recepción, porque no había una recepción con montacargas en curso; la acción y su diálogo son los de escritorio.
  - **768 px en oscuro:** Novedades en dos columnas, con las anuladas marcadas.
  - **1024 px en claro:** Inventario en tabla, con las pestañas como antes.
- **Pendiente:** FE-4 (PWA). Al cerrarla se hacen los cambios al hub de §6 (DEC, PI-33 y `convenciones-tecnicas.md`).

### FE-4 · cerrada el 2026-12-02

- **Commit** en `f2/ui-vistas-moviles`: `988e5aa`. Fusión en `fase-2`: `a81f501`.
- **Compuertas** (base: cierre de FE-3):

  | Compuerta | Antes | Después |
  | --- | --- | --- |
  | `yarn test` | 213 archivos, 1335 pruebas | 215 archivos, 1350 pruebas, todas en verde |
  | `yarn lint` | 275 errores, 415 avisos | 275 errores, 415 avisos; ninguno en archivos nuevos |
  | `yarn build` | exit 0 | exit 0; `yarn generate`, exit 0, con un precache de 488 entradas y 8,4 MB |

- **Cambios:**
  - **Configuración:** `@vite-pwa/nuxt` y `@vite-pwa/assets-generator` (`yarn add -D`). La configuración del módulo va en `Frontend/wms/pwa.config.ts`, importada por `nuxt.config.ts`, para que la guardia la lea sin cargar Nuxt.
  - **`app.head`:** el manifiesto, `theme-color`, `apple-touch-icon`, `apple-mobile-web-app-capable`, `mobile-web-app-capable` y `apple-mobile-web-app-title`.
  - **Íconos provisionales** en `public/pwa/`: `icon.svg` y sus PNG de 64, 192 y 512, el `maskable` de 512 y el de Apple de 180. Se generan con `yarn pwa-assets` (`pwa-assets.config.ts`); el relleno del `maskable` y del de Apple es `#0f172a`.
  - **`AppUpdateBanner`** (D15), montado en `F/app.vue`.
  - **`AppInstallApp`** (D16) en «Mi cuenta», con el composable `usePwa`.
  - **`staticwebapp.config.json`** (D17).
  - **Pruebas nuevas:**
    - la guardia `FT/unit/guards/pwa-config.spec.ts`, con ocho casos;
    - `FT/components/app/pwa-prompts.spec.ts`, con siete casos: el aviso solo con una versión nueva; «Actualizar» llama a `updateServiceWorker(true)`; sin el módulo no sale nada; instalar solo con `beforeinstallprompt`; nada si ya está instalada; la indicación en el iPhone.
- **Ajustes de ejecución** (ninguno cambia una decisión):
  - **Versión del módulo:** `@vite-pwa/nuxt` es la 1.1.1. La 2.x pide Nuxt 4.7 y rolldown, y el proyecto tiene Nuxt 4.4.6 con Vite 7.
  - **Precache (D14):**
    - De los HTML, solo `200.html`. `yarn generate` deja el mismo cascarón SPA de 600 KB en cada una de sus 81 rutas, y guardarlos todos sumaba 48 MB.
    - Sin la transformación de URL del módulo (`manifestTransforms: []`), que guardaba `200.html` como `/200`. Con ella, el respaldo `/200.html` no estaría en el precache y el service worker no se instalaría.
    - El límite por archivo sube a 3 MiB, porque el fragmento de entrada de la app mide 2,4 MB.
    - Sin `demo/` ni `layout/` de la plantilla, que suman 23 MB.
    - Resultado: 488 entradas y 8,4 MB, que se descargan al instalar (Caddy las comprime).
  - **Manifiesto en el HTML:** va en `app.head`, y así queda en `200.html`, en lugar de `<NuxtPwaManifest>`. El componente no se monta cuando la app cae en la página de error, y el navegador debe encontrar el manifiesto siempre.
  - **Revisión del service worker cada hora** (D15): `periodicSyncForUpdates: 3600`. Una pestaña abierta toda la jornada no navega, y sin esto el aviso no llegaría.
  - **Verificación con `yarn generate` y `yarn preview`,** no con `yarn build`: staging publica con `generate`, y `nuxt build` no produce `200.html`.
- **Revisión en el navegador** (`yarn generate` y `yarn preview` en `localhost:3030`):
  - el manifiesto enlazado y el service worker activo, sin errores, con 488 entradas y `200.html`;
  - una segunda compilación queda en espera y sale «Hay una versión nueva del WMS»; «Actualizar» la activó y recargó;
  - con el servidor detenido, una ruta profunda abre desde el precache;
  - la caché solo tiene entradas del propio sitio, ninguna del API, y el service worker registra una sola ruta (la navegación);
  - en `yarn dev` no hay service worker;
  - **«Mi cuenta» a 375 px, con sesión:** «Instalar la app» sale al simular `beforeinstallprompt`, abre la instalación una vez y se oculta;
  - el aviso de versión nueva a 375 px, en claro y en oscuro, sin desborde.

  Al terminar se desregistró el service worker de `localhost:3030`.
- **Sin probar aquí (quedan para la QA del usuario en staging, con un celular real):**
  - **El ofrecimiento de instalación de Chrome:** el navegador integrado no emite `beforeinstallprompt`; se simuló.
  - **La app instalada a pantalla completa en el inicio del rol:** el API local solo acepta `localhost:3000`, ocupado por un `yarn dev`, así que no hubo sesión en la vista previa.
  - **El aviso de conexión sin red:** la pantalla de ingreso no llama al API.
- **Hub (§6):**
  - `DEC-091` en `contexto/decisiones.md`;
  - PI-33 en `contexto/patrones-de-interfaz.md` (§2.6 y la pregunta 25 de la lista);
  - «Vistas móviles» y «PWA» en `contexto/convenciones-tecnicas.md` §3;
  - el estado en `planes/README.md`.

