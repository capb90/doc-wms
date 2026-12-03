# Plan cerrado — Fase 2 · Ajustes finales antes de `develop`: logo BA en el celular, pestañas y lista con detalle en móvil, y columnas del diálogo «Depósitos sin cliente o tipo»

> **Fecha:** 2 de diciembre de 2026. **Estado:** Aprobado por el usuario el 2026-12-02, con las respuestas de §5 (P1 a P5), que ajustan D1, D3, D4, D5 y D6.
> **Origen:** pedido del usuario del 2026-12-02, después de cerrar la QA de F09, con tres capturas desde el celular (Pendientes, Proceso de pesaje y Báscula › Entradas):
> 1. «En la vista para móvil poner el logo SVG de BA, en el topbar en lugar de la imagen que se muestra ahora».
> 2. «En móvil las vistas de báscula que tienen tabs se desbordan y la vista de /billing/invoice el componente no genera scroll vertical, esto se debe ajustar para todas las vistas que estén usando este componente».
> 3. «En la tabla de "Depósitos sin cliente o tipo" de la página "/billing" que se muestra en el modal, agregar las columnas de Terceros (un tercero con NIT por línea), Mercancía, Tickets de entrada relacionados, placas, tipo de depósito y filtros por columna y el estado aduanero del depósito».
>
> **Base:** BE `fase-2` `1eca0e9a`; FE `fase-2` `c1065f6`; docs `main` `907188e`. **Rama:** `f2/ui-ajustes-finales-movil` en BE y FE.
> **Rutas:** `B/` = `Backend/wms-api/`; `F/` = `Frontend/wms/app/`; `FT/` = `Frontend/wms/test/`.

---

## 1. Lo que se midió

- **Logo (punto 1).** Bajo 576 px la barra cambia `AppLogo` por `logo_wms_slim.png` (el montacargas) en `F/components/layout/AppTopbar.vue:55` y `F/assets/layout/topbar/_topbar_main.scss:222-231`. El único SVG con «BA» es el ícono de la PWA, `Frontend/wms/public/pwa/icon.svg` («BA» ámbar `#f59e0b` sobre `#0f172a`, plan de vistas móviles D13).
- **Pestañas (punto 2).** En Proceso de pesaje (`F/pages/operations/weighbridge/index.vue:118-128`) y Báscula › Entradas (`F/pages/operations/weighbridge/history/index.vue:132-139`) las pestañas van en el slot `toolbar` de `AppDataTable`. El grupo de la barra no tiene `min-width: 0` ni `max-width: 100%` fuera del modo tarjetas (`F/components/app/AppDataTable.vue:796-833`): las pestañas empujan el ancho de la tarjeta y de la página (en la captura, la tarjeta termina antes que las pestañas y la miga de pan queda a medio ancho). Inventario ya lo resolvía con su propio CSS (`F/pages/warehouse/inventory/index.vue:400-403`). Las mismas pestañas en la barra están en Montacargas, Pagos, Depósitos de CE (`DepositListTable.vue`) y las demás tablas con `toolbar`.
- **Lista con detalle (punto 2).** `AppListDetail` (`F/components/app/AppListDetail.vue`) lo usan Pendientes (`/billing`), Facturas (`/billing/invoices`), Notificaciones y Trazabilidad (`/`), las cuatro con `layoutFit` (`F/assets/layout/_wms-layout-fit.scss`): la página no se desplaza y solo la lista y el panel tienen `overflow-y: auto`. A 375 × 812 en Pendientes: aviso 99 px + barra + filtros 215 px dejan a la lista **204 px**; en el celular del usuario, con la barra del navegador, menos de dos filas, y el gesto de desplazar sobre el aviso o los filtros no mueve nada.
- **Diálogo (punto 3).** `F/features/billing/components/PendingAssignmentsDialog.vue` pinta un `DataTable` simple con Depósito, Documento comercial, Ingreso y Falta, sin filtros. Lee `GET /billing/deposits` (`B/Wms.Application/Billing/Deposits/GetBillingDepositsQuery.cs`), que ya trae `modality`, `products`, `importer` y `customer` y filtra por número, documento, ingreso, importador, cliente y tipo. No trae placas, tiquetes, todos los terceros ni el estado aduanero. La lista de CE (`B/Wms.Application/ForeignTrade/Queries/GetDeposits/GetDepositsHandler.cs:79-81,182-183`) ya resuelve placas y tiquetes de las entradas no anuladas, y el estado aduanero sale de `NationalizationRules.DepositStatus` (`B/…/ForeignTrade/Common/Services/NationalizationRules.cs:49`): «Nacionalizado» si algún producto tiene levante, solo en importación.

---

## 2. Decisiones

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D1 | **Logo BA bajo 576 px.** La barra muestra el ícono BA (`public/pwa/icon.svg`, el mismo de la app instalada) en lugar de `logo_wms_slim.png`, a 2.25rem (36 px) de alto, con `alt` «Bodegas Asociadas». Se mantiene el corte de 576 px: de 576 a 991 px sigue el logo con letras (`AppLogo`), que cabe. El menú contraído de escritorio (`_sidebar_slim*.scss`) no cambia. El PNG queda en `public/` porque lo usan los menús *slim* de la plantilla | Usuario, punto 1; P1 de §5 |
| D2 | **Pestañas en la barra de cualquier `AppDataTable`.** Los dos grupos de la barra llevan siempre `min-width: 0; max-width: 100%`, y unas `Tabs` dentro del slot `toolbar` toman `max-width: 100%`: la lista de pestañas se desplaza dentro de su franja (el `.p-tablist-content` de PrimeVue ya tiene `overflow-x: auto`) en lugar de ensanchar la página. Va una vez en `AppDataTable.vue` (no por página), y se quita el CSS repetido de Inventario. En escritorio no cambia nada: las pestañas caben | Usuario, punto 2 («todas las vistas»); PI-32 |
| D3 | **`AppListDetail` en celulares y tablets: la página se desplaza.** Solo en un dispositivo táctil y angosto: `(max-width: 1023.98px) and (hover: none) and (pointer: coarse)` (el «modo táctil»). Un computador con mouse **nunca** entra, sea cual sea su resolución o el ancho de la ventana (P5: los equipos de los operarios tienen resoluciones bajas y la vista de escritorio no puede retroceder). En el modo táctil: <br>• `layouts/default.vue` no pone `layout-fit` ni `layout-fit-root`; la página vuelve a desplazarse con el dedo, como las demás. <br>• La tarjeta de `AppListDetail` deja de recortar su alto: la lista crece con sus filas y el detalle con su contenido; sin `overflow-y` propio. <br>• **Desplazamiento infinito:** un centinela al final de la lista con `IntersectionObserver` (raíz = la ventana) emite `load-more` al acercarse (mismo margen de 96 px). En escritorio sigue el `@scroll` de la lista. <br>• **Encabezados pegados de los paneles** (`InvoicePanel`, `PendingDepositPanel`, `OtherServicePanel`, `TruckFilePanel`, `NotificationDetailPanel`): `top: var(--app-list-detail-sticky-top, 0)`; en el modo táctil la variable vale `4rem` (el alto de la barra superior fija), para que «Volver» quede visible bajo la barra. <br>• Al elegir una fila, la ventana vuelve arriba; al volver con «Volver», la fila elegida queda a la vista (`scrollIntoView`, como hoy). <br>• Fuera del modo táctil no cambia nada: D50 y la vista de un panel a la vez de D51 siguen como hoy, también en una ventana de escritorio angosta | Usuario, punto 2; P5; medición de §1 |
| D4 | **Diálogo «Depósitos sin cliente o tipo»: se agregan columnas y filtros por columna** (P4: solo eso; lo usa Facturación en escritorio). Pasa a `AppDataTable` en modo `server`, que es como el proyecto pone filtros por columna (PI-01), sin tarjetas. Columnas, en este orden: <br>1. **Depósito** (número, ordenable, filtro de texto). <br>2. **Tipo** de depósito = la modalidad (P3: Importación, Exportación, Inspección; `MODALITY_LABEL`), filtro de selección múltiple. <br>3. **Ingreso** (fecha y hora, ordenable, filtro de rango). <br>4. **Placas** (una `VehiclePlateTag` por línea), filtro de texto. <br>5. **Tiquetes** (un `Tag` por línea, los de báscula de las entradas no anuladas), filtro de texto. <br>6. **Terceros**: un tercero por línea, «Rol: Nombre · NIT» (D5), filtro de texto por nombre o NIT. <br>7. **Mercancía** (un producto por línea), filtro de texto. <br>8. **Documento comercial** (tipo y número), filtro de texto. <br>9. **Estado aduanero** (`Tag` «Nacionalizado» verde o «Sin nacionalizar» ámbar, `customsStatusLabel` y `customsStatusSeverity`; «No aplica» en exportación e inspección), filtro de selección. <br>10. **Falta** (`Tag` «Sin cliente» / «Sin tipo»), filtro de selección múltiple (`missing`). <br>11. **Acciones**: «Asignar cliente y tipo», igual que hoy. <br>Orden por omisión: ingreso ascendente (el de hoy). Paginación de 10. Sin «Exportar» | Usuario, punto 3; `DepositListTable.vue` (las mismas celdas de CE) |
| D5 | **Terceros del depósito (P2):** solo el importador o el exportador (los roles de `DepositDocumentaryParty.Roles`) y el cliente si ya lo tiene (`ServiceRecord.Customer`). Orden: Importador o Exportador, después Cliente. Sin repetir el mismo tercero con el mismo rol | Usuario, P2 |
| D6 | **Ancho del diálogo:** `width: 96vw` hasta `100rem` (ajuste de la ejecución de FE-2: con `80rem`, a 1366 px no cabían «Falta» ni «Acciones»); la tabla se desplaza en horizontal si no caben y «Acciones» queda fija a la derecha (`stickyActions`). Sin `mobileCards`: en el celular basta el desplazamiento (P4) | Usuario, P4 |
| D7 | **Contrato `GET /billing/deposits` (aditivo; C-F07A-08).** <br>• **Campos nuevos en cada fila:** `vehiclePlates: string[]`, `ticketNumbers: string[]` (entradas no anuladas, sin repetir, en el orden de creación), `parties: { role: "Importer" \| "Exporter" \| "Customer", name: string, idNumber: string }[]` (D5) y `customsStatus: "Nationalized" \| "NotNationalized" \| null` (null fuera de importación). <br>• **Filtros nuevos:** `vehiclePlate`, `ticketNumber`, `party` (nombre o NIT del importador, del exportador o del cliente), `product` (nombre del producto o su descripción) y `customsStatus` (`Nationalized`, `NotNationalized`, separados por coma; un depósito de exportación o inspección no pasa este filtro). Con `ILike`, `Unaccent` y `ListFilters`, como los demás. <br>• **Lo que no cambia:** los campos y filtros de hoy, el permiso del endpoint y el conteo del aviso (`GetPendingCounts`). Sin migración | Usuario, punto 3 |
| D8 | **Estado aduanero en una clase pura.** El filtro y el campo usan la regla de `NationalizationRules.DepositStatus`: importación y algún producto del depósito con levante (`ImportReleases`). La traducción a la consulta va en un método estático reutilizable junto a la consulta, con su prueba en `Wms.IntegrationTests` | Convenciones del backend |

---

## 3. Fases

| Fase | Repo | Qué | Archivos | Pruebas | Criterio de salida |
| --- | --- | --- | --- | --- | --- |
| **BE-1** | BE | Contrato de D7 y D8 | `B/Wms.Application/Billing/Deposits/GetBillingDepositsQuery.cs` | `B/Wms.IntegrationTests/Billing/BillingDepositsTests.cs`: placas, tiquetes (sin anuladas), terceros con cliente, estado aduanero (con y sin levante; null en exportación) y cada filtro nuevo | `dotnet build` limpio; `Wms.Tests` y `Wms.IntegrationTests` en verde; sin cambios de modelo (`has-pending-model-changes` limpio) |
| **FE-1** | FE | D1, D2 y D3 | `F/components/layout/AppTopbar.vue`, `F/assets/layout/topbar/_topbar_main.scss`, `F/components/app/AppDataTable.vue`, `F/pages/warehouse/inventory/index.vue`, `F/layouts/default.vue`, `F/assets/layout/_wms-layout-fit.scss`, `F/components/app/AppListDetail.vue` y los cinco paneles de D3 | Specs de `AppListDetail` (centinela y `load-more` en modo angosto; `layout-fit` solo en ancho) y de la barra; las existentes en verde | A 375 px: logo BA; Proceso de pesaje, Entradas, Montacargas e Inventario sin desborde (`scrollWidth` = 375); en modo táctil, Pendientes, Facturas, Notificaciones y Trazabilidad se desplazan y cargan la página siguiente al bajar; con mouse, a 1366 × 768, 1280 × 720 y 800 px de ancho, igual que hoy |
| **FE-2** | FE | D4 a D6 sobre el contrato de BE-1 | `F/features/billing/contracts/billing-deposit.ts`, `F/features/billing/components/PendingAssignmentsDialog.vue` | Spec del diálogo: columnas, filtros que llegan a la consulta, «No aplica» | Diálogo con las columnas y filtros de D4 a 1366 × 768 y 1440 px; al asignar, la fila sale y el aviso baja |
| **I** | BE y FE | Fusión `--no-ff` de `f2/ui-ajustes-finales-movil` en `fase-2` y push | — | Compuertas completas (§5 del flujo): `dotnet test`, `yarn build`, `yarn test`, `yarn lint` (sin más errores que en `c1065f6`) | Las dos ramas en `fase-2`; el usuario hace la QA y, con su visto bueno, `fase-2` pasa a `develop` (M8, M25) |

**Commits sugeridos:**
- BE-1: `feat(billing): placas, tiquetes, terceros y estado aduanero en los depósitos sin cliente o tipo, con sus filtros (DEC-080)`
- FE-1: `fix(ui): logo BA en el celular, pestañas de la barra sin desborde y lista con detalle que se desplaza en móvil (DEC-080)`
- FE-2: `feat(billing): columnas y filtros por columna en «Depósitos sin cliente o tipo» (DEC-080)`

**Riesgos:**
- D3 cambia el alto de cuatro pantallas en el modo táctil. Se verifican las cuatro a 375 y 768 px con emulación táctil, y sin ella (mouse) a 1366 × 768, 1280 × 720 y 800 px, donde nada debe cambiar.
- D2 también corre en escritorio, pero solo se nota si las pestañas no caben (hoy ensanchan la página); con resoluciones bajas, en lugar de desbordar se desplazan dentro de su franja.
- Las pestañas *scrollable* de PrimeVue miden su contenido al montar: si una página cambia de ancho con el menú, la franja puede quedar sin flechas; se acepta (el desplazamiento con el dedo sigue).

---

## 4. Lo que no cambia

- Escritorio, con cualquier resolución o ancho de ventana: la lista con detalle sigue sin desplazar la página (D50, D51).
- Permisos, rutas, el aviso de Pendientes y su conteo.
- La PWA y su ícono.

---

## 5. Respuestas del usuario (2026-12-02)

- **P1 · Logo:** sí, el SVG de BA (`public/pwa/icon.svg`).
- **P2 · Terceros:** «Solo el Importador/Exportador y el cliente si lo tiene».
- **P3 · Tipo de depósito:** «es la modalidad».
- **P4 · Diálogo:** «Solo es agregar las columnas; en vista móvil está bien el scroll, esta pantalla la usa Facturación desde el navegador de escritorio».
- **P5 · Lista con detalle:** «No puede haber retroceso en cuanto a la vista de escritorio. Esto solo se debe implementar para móviles […] los computadores de los operarios tienen resoluciones bajas, por eso se debe limitar este ajuste a celulares o tablets».

## 6. Estado de las fases

| Fase | Estado | Commit |
| --- | --- | --- |
| BE-1 | Cerrada el 2026-12-02: `Wms.Tests` 3.455 en verde (+6), `Wms.IntegrationTests` 1.180 en verde (+1), sin cambios de modelo | BE `4460fade`, `177cece7` (prueba del filtro de tiquete) |
| FE-1 | Cerrada el 2026-12-02: `yarn test` 1.390 pruebas (219 archivos) en verde, 8 nuevas; `yarn lint` 62 errores y 151 avisos sin contar `.claude/worktrees/` (cero en los 14 archivos tocados y nuevos, que antes tenían 2 avisos); `yarn build` con código 0 (antes hubo que correr `yarn install`: faltaba `barcode-detector` en `node_modules`, sin cambio del lockfile). Verificado en el navegador: a 375 px táctil, logo BA, ancho 375 en Proceso de pesaje, Entradas, Salidas, Solo báscula, Montacargas, Inventario, Pagos, Importaciones, Pendientes, Facturas, Notificaciones y Trazabilidad; Facturas carga la página siguiente al bajar (25 → 26); el encabezado del detalle queda a 56 px, bajo la barra. Con mouse a 1366 × 768 y 800 × 700, `layout-fit` y la lista con su propio desplazamiento, como antes. Ajuste de la ejecución: en el modo táctil la tarjeta, la lista y el panel llevan `overflow-x: clip` (la caja «Pendiente por facturar» ya era más ancha que el panel a 375 px; antes la recortaba el desplazamiento del panel). Evidencias en `evidencias-ajustes-finales-movil/` | FE `d009206` |
| FE-2 | Cerrada el 2026-12-02: `yarn test` 1.393 pruebas (220 archivos) en verde, 3 nuevas; `yarn lint` 62 errores y 151 avisos sin contar `.claude/worktrees/` (igual que FE-1; cero en los 6 archivos tocados y nuevos); `yarn build` con código 0. Verificado contra el API de BE-1 (5293/3013, aparte del 5281) con el usuario de Facturación a 1366 × 768: columnas con datos reales, filtro de placa (`abc125` → 2026BA00002), `customsStatus=Nationalized`, tercero por NIT, «No aplica» en exportación e inspección y 400 con `Partial`. Ajuste de la ejecución (D6): con `80rem` no cabían «Falta» ni «Acciones» a 1366 px; ahora 96vw hasta 100rem, «Terceros» con 13rem mínimo y `stickyActions` (la tabla se desplaza 82 px a lo ancho con «Acciones» a la vista). Evidencias `fe2-*` | FE `ffd0f47` |
| I | Pendiente | — |
