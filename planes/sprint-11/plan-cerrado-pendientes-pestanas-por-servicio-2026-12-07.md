# Plan cerrado — Pendientes de Facturación en pestañas por servicio

> **Fecha:** 7 de diciembre de 2026. **Estado:** Aprobado el 2026-12-07 («Apruebo, arranca BE-1»). BE-1 cerrada el 2026-12-07 (BE `fe4b0f4b`, rama `ac/pendientes-pestanas-por-servicio`, en un worktree del scratchpad). FE-1 cerrada el 2026-12-07 (FE `3dd6558`, misma rama, en un worktree del scratchpad). Fase I hecha el 2026-12-07 («Sí, arranca la fase I»): QA-PPS-01 a 08 PASA (§7), suite completa en verde, `DEC-102`. **Fusionado en `develop`** el 2026-12-07 con el «sí» del usuario («Sí, fusiona»): BE `7fefe96e`, FE `a11e936`.
> **Origen:** pedido del usuario del 2026-12-07: «Dividir en tabs por tipo de servicio. Depósitos por facturar poner el nombre de Almacenamiento y el tab de "Otros servicios por facturar" se divide por cada servicio "Báscula", "Guía de salida", "Montacargas" como en /billing/invoices».
>
> **Respuestas del usuario (2026-12-07):**
> - P1: el texto cortado del pedido («En el detalle de…») se omite; fue un error de tipeo.
> - P2: los borradores de almacenamiento que hoy salen en «Otros servicios» con «Borrador sin cola de depósito» van en la pestaña «Almacenamiento» como **aviso y diálogo** («Sí, aviso y diálogo»).
> - P3: las pestañas van en el **orden de `/billing/invoices`**: Báscula, Guía de salida, Montacargas, Almacenamiento.
>
> **Base:** BE `develop` `a50a8a61`; FE `develop` `9d1a0a0`; docs `main` `4ea5d38`. Ninguno de los archivos de este plan cambia en `ac/facturas-tabla-maestro-detalle`, así que se parte de `develop`.
> **Migración:** ninguna.
> **Rutas:** `B/` = `Backend/wms-api/`, `F/` = `Frontend/wms/`, `D/` = `docs/`.
> **Cambia:** D7 y D37 de `D/planes/sprint-11/f08-operacion-facturas/plan-cerrado-f2-f08-ajustes-ronda-2-2026-12-01.md` (dos colas, «Depósitos por facturar» por omisión, valores de `?tab=`) y D43 de FE-B4 (iconos de las pestañas de Pendientes).

## 1. Estado actual (con su fuente)

- `/billing` tiene dos pestañas, «Depósitos por facturar» (por omisión) y «Otros servicios por facturar» (`F/app/features/billing/utils/pending-queues.ts:19-22`), con icono (`utils/billing-service-icons.ts:18-21`) y contador. La página elige el componente por pestaña dentro de `KeepAlive` (`F/app/pages/billing/index.vue:75-108`). `?tab=` acepta `deposits` y `other-services`; `to-number` lleva a «Otros servicios» y `assignments` a «Depósitos» con el diálogo de asignación abierto (`pending-queues.ts:24-34`).
- «Otros servicios por facturar» (`F/app/features/billing/components/OtherServicesPendingTab.vue`) es una lista con panel de C-F08M-02 (`GET /billing/pending/other-services`). Une Báscula, Guía de salida, Montacargas y, desde D54, los borradores de almacenamiento que no están en «Depósitos por facturar». Cada fila lleva una etiqueta con el servicio.
- C-F08M-02 ya filtra por servicio: `category` acepta `Weighbridge`, `ExitGuide`, `Forklift` y `Almacenamiento`, uno o varios (`B/Wms.Application/Billing/Queries/GetOtherServicesPending/GetOtherServicesPendingQuery.cs:24-25, 87, 116`). El frontend no lo usa.
- **Borrador de almacenamiento sin cola de depósito** (D54, `B/Wms.Application/Billing/Common/Services/PendingCoverage.cs:18-31, 61-79`): todo borrador va a una sola cola. El de almacenamiento va a «Depósitos por facturar» solo si no tiene N.º SIIGO y su período es de un depósito Confirmado y activo, o Cerrado. Si no, cae en «Otros servicios» con el motivo `OrphanDraft`. Pasa cuando el depósito se anula, vuelve a Borrador o se desactiva después de generarse el borrador de su período; cuando el borrador queda sin período; o cuando tiene N.º SIIGO y sigue en Borrador.
- El contador (C-F08M-01, `B/Wms.Application/Billing/Queries/GetPendingCounts/GetPendingCountsQuery.cs`) devuelve `storageDeposits`, `otherServices`, `assignments` y `total` = depósitos + otros servicios. No separa por servicio. El menú usa `total` (`F/app/components/layout/AppMenuBadge.vue:38-41`).
- Las cuatro pestañas de Facturas se reconocen en SQL con `InvoiceTabs.Weighbridge`, `ExitGuide`, `Forklift` y `Storage` (`B/Wms.Application/Billing/Common/Services/InvoiceTabs.cs:24-41`), la misma regla de `InvoiceCategoryResolver` que da `category` en C-F08M-02.
- El aviso de depósitos sin cliente o tipo (`PendingAssignmentsNotice.vue`) y su diálogo (`PendingAssignmentsDialog.vue`, `AppDataTable` en modo `server`) están arriba de las pestañas, para todas.
- Las pestañas de Facturas, con su valor de `?tab=`, rótulo e icono: `weighbridge` «Báscula», `exit-guides` «Guía de salida», `forklift` «Montacargas», `storage` «Almacenamiento» (`F/app/features/billing/utils/invoice-display.ts:12-17`; iconos en `BILLING_SERVICE_ICONS`).

## 2. Decisiones

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D1 | Pendientes pasa de dos pestañas a cuatro, en el orden de Facturas: **Báscula**, **Guía de salida**, **Montacargas** y **Almacenamiento**. Cada una con el icono de su servicio (`BILLING_SERVICE_ICONS`) y su contador. La de omisión es la primera, Báscula, como en Facturas | Pedido; P3 |
| D2 | `?tab=` usa los valores de Facturas: `weighbridge`, `exit-guides`, `forklift`, `storage`. Los valores retirados se reescriben: `deposits` → `storage`; `other-services` y `to-number` → `weighbridge`; `assignments` → `storage` con el diálogo de asignación abierto. `/billing/pending-deposits` redirige a `/billing?tab=storage` y `/billing/deposits` sigue en `?tab=assignments`. Al cambiar de pestaña se suelta `?id=`, como hoy | D1; D37 de la ronda 2 |
| D3 | **Báscula, Guía de salida y Montacargas** son la lista con panel de hoy (`OtherServicesPendingTab`) con un servicio fijo: la consulta manda `category` (`Weighbridge`, `ExitGuide` o `Forklift`) además de los filtros de la pestaña. Cada pestaña guarda sus propios filtros y su fila elegida (una instancia por pestaña dentro de `KeepAlive`). La fila ya no muestra la etiqueta del servicio, porque la pestaña lo dice; el panel (`OtherServicePanel`) no cambia. Los chips («Motivo», «Fecha», «Modalidad», «Cliente», «Facturar a», «Orden») y la búsqueda siguen iguales. El rótulo de la lista y el mensaje vacío nombran el servicio: «Báscula por facturar», «No hay servicios de báscula por facturar con estos filtros.» (y lo mismo con guía de salida y montacargas). «Exportar» baja solo ese servicio, con archivo `bascula-por-facturar`, `guia-de-salida-por-facturar` o `montacargas-por-facturar` y sin la columna «Servicio» | Pedido; C-F08M-02 ya acepta `category` |
| D4 | **Almacenamiento** es la lista de depósitos de hoy (`PendingDepositsTab`), sin cambios en la lista ni en el panel. Solo cambia el rótulo de la pestaña: «Almacenamiento» en lugar de «Depósitos por facturar» | Pedido |
| D5 | Con la pestaña Almacenamiento elegida, arriba de las pestañas y debajo del aviso de asignación, sale un aviso nuevo cuando hay borradores de almacenamiento sin cola de depósito: «**{n} borradores de almacenamiento sin depósito por facturar.** Su depósito se anuló, se desactivó o volvió a borrador, o el borrador quedó sin período o ya tiene N.º SIIGO.» Lleva el botón «Ver borradores», que abre el diálogo de D6. Con uno: «1 borrador de almacenamiento…». Sin ninguno, no hay aviso. Mismo estilo que el aviso de asignación (`Message` `warn`, botón `outlined`). El aviso de asignación sigue arriba de las pestañas en las cuatro, como hoy | P2 |
| D6 | **Diálogo «Borradores de almacenamiento sin depósito por facturar»:** `AppDataTable` en modo `server` sobre C-F08M-02 con `category=Almacenamiento`, paginador de 10, ordenado por «Desde» (el más antiguo primero). Columnas: «Depósitos» (`reference`), «Período» (`referenceDetail`), «Facturar a» (nombre y NIT, `BillingPartyLines`), «Fecha» (`date`), «Desde» (`since`, con los días), «Valor» y «Acciones», fija a la derecha. Acciones: «Facturar» a la vista y un menú ⋮ con «Ver factura» (lleva a `/billing/invoices/{id}`) y «Anular». «Facturar» y «Anular» leen el detalle de la factura (C-F08-06) y usan `InvoiceActionHost`, como el panel. Al terminar, la fila sale de la lista y el aviso baja, porque las consultas van bajo `['billing']`. El diálogo usa el 96 % del ancho, hasta 80rem | P2; mismo patrón que `PendingAssignmentsDialog` |
| D7 | **Contador por servicio (C-PPS-01, aditivo):** `GET /billing/pending/counts` suma cuatro campos a los de hoy: `weighbridge`, `exitGuides`, `forklift` (las filas de «Otros servicios» de cada servicio, borradores y de contado sin N.º SIIGO) y `storageDrafts` (los borradores de almacenamiento de «Otros servicios»). Se calculan con las mismas consultas de hoy (`PendingCoverage.OtherServiceDrafts` y `PendingQueues.ToNumberQueue`) más el filtro de `InvoiceTabs`. Se cumple `otherServices = weighbridge + exitGuides + forklift + storageDrafts`. `storageDeposits`, `otherServices`, `assignments` y `total` no cambian, así que el contador del menú tampoco | D1, D5 |
| D8 | Contador de cada pestaña: Báscula `weighbridge`, Guía de salida `exitGuides`, Montacargas `forklift`, Almacenamiento `storageDeposits`. Los borradores de D5 tienen su número en el aviso y no suman al de la pestaña, como el aviso de asignación. Por eso la suma de las cuatro pestañas puede quedar por debajo del contador del menú, y la diferencia son esos borradores | D7 |
| D9 | La fila de un borrador `OrphanDraft` que no es de almacenamiento (un «No aplica» o un borrador con N.º SIIGO de báscula, guía o montacargas) sale en la pestaña de su servicio, con su motivo de hoy | D3 |

## 3. Archivos

**Backend (BE-1):**
- `B/Wms.Application/Billing/Queries/GetPendingCounts/GetPendingCountsQuery.cs`: `PendingCountsDto` con `Weighbridge`, `ExitGuides`, `Forklift` y `StorageDrafts` (D7); se actualiza el comentario.
- Pruebas: `B/Wms.IntegrationTests/Billing/F08/PendingQueuesTests.cs` (o una clase nueva en la misma carpeta) con un borrador de cada servicio, una de contado sin número, un borrador de almacenamiento de depósito listable y otro de depósito anulado: cada campo de D7 es igual a `totalRecords` de C-F08M-02 con su `category`, se cumple la suma de D7, y `storageDeposits` y `total` no cambian.

**Frontend (FE-1, depende de BE-1):**
- `F/app/features/billing/contracts/pending.ts` (campos de D7) y `F/test/fixtures/billing/pending.mock.ts` (contador simulado por servicio).
- `F/app/features/billing/utils/pending-queues.ts`: `PendingQueueTab` con los cuatro valores, `PENDING_QUEUE_TABS` (rótulo, `countKey`, servicio de la cola), reescritura de los retirados (D2).
- `F/app/features/billing/utils/billing-service-icons.ts`: `PENDING_TAB_ICONS` desde `BILLING_SERVICE_ICONS` (D1).
- `F/app/features/billing/composables/usePendingListState.ts` y `utils/modality-filter.ts`, `utils/search-match.ts`, `utils/pending-reason.ts`: sus claves por lista siguen siendo `deposits` y `other-services` (es el tipo de lista, no la pestaña); solo cambia lo que el filtro necesite para sumar `category`.
- `F/app/features/billing/components/OtherServicesPendingTab.vue`: prop `category` (D3: consulta, rótulos, exportación, sin etiqueta de servicio en la fila).
- `F/app/features/billing/components/StorageDraftsNotice.vue` y `StorageDraftsDialog.vue` (nuevos, D5 y D6).
- `F/app/pages/billing/index.vue` (D1, D2, D5, D8) y `F/app/pages/billing/pending-deposits/index.vue` (redirección de D2).
- Pruebas: `test/unit/billing/pending-queues.spec.ts`, `test/components/billing/pending-page.spec.ts` (pestañas, orden, contadores, `?tab=` y retirados, aviso solo en Almacenamiento), `test/components/billing/invoices-list-page.spec.ts` (expectativa de `PENDING_TAB_ICONS`), `test/components/billing/StorageDraftsDialog.spec.ts` (nuevo), `test/unit/billing/mocks.spec.ts` y las guardias de simulados si cambia el contrato.

**Docs (I):** este plan, `D/planes/README.md`, `D/contexto/decisiones.md` (`DEC-102`; `DEC-101` lo tomó el plan del peso del resumen), `D/contexto/estado.md`.

## 4. Fases

| Fase | Qué | Criterio de salida |
| --- | --- | --- |
| BE-1 | D7 | `dotnet build` sin errores; pruebas de Billing de `Wms.Tests` y `Wms.IntegrationTests` en verde (suite completa en I); `has-pending-model-changes` limpio. **Cerrada** el 2026-12-07 (BE `fe4b0f4b`): `dotnet build` sin errores; Billing en `Wms.Tests` 928 en verde (sin cambios) y en `Wms.IntegrationTests` 303 en verde, con `Counts_ByService_MatchEachCategoryOfTheList` nueva en `PendingQueuesTests` (cada campo de D7 igual a `totalCount` de C-F08M-02 con su `category`, suma igual a `otherServices`, `total` sin cambio); modelo sin cambios |
| FE-1 | D1 a D6, D8, D9 | Specs de Facturación, componentes tocados y guardias en verde; `yarn typecheck` sin errores; `eslint` de los archivos tocados sin errores. **Cerrada** el 2026-12-07 (FE `3dd6558`): `test/unit/billing`, `test/components/billing`, `test/unit/guards` y `test/unit/components` en verde (48 archivos, 338 pruebas; dos casos nuevos en `pending-page.spec.ts`: las cuatro pestañas con sus contadores y el aviso con su diálogo y «Facturar»); `yarn typecheck` 0 errores; `eslint` de los 15 archivos tocados sin errores ni avisos. Vista en local con la API de BE-1 (5298) y el frontend de la rama (3019) sobre `wmsdb`: Báscula 23, Guía de salida 10, Montacargas 0, Almacenamiento 2 y el menú en 35, la suma (no hay borradores de almacenamiento sin cola en esa base, así que el aviso no sale; queda para QA-PPS-05 y 06). En lugar de `StorageDraftsDialog.spec.ts` aparte, el diálogo se prueba en `pending-page.spec.ts`. La lista del diálogo usa su propia clave de consulta (`pendingKeys.storageDrafts`), bajo `['billing']` |
| I | QA local en navegador, suite completa, docs y fusión | Casos de §5 en PASA; `yarn build`, `yarn test`, `yarn lint` (igual o menos errores que `develop`), `dotnet test` completo; fusión `--no-ff` a `develop` con tu aprobación |

**Ramas:** `ac/pendientes-pestanas-por-servicio` desde `develop`, en BE y FE. El checkout principal de los dos repos está en `ac/facturas-tabla-maestro-detalle`, sin fusionar y con su QA pendiente, así que el trabajo va en un worktree aparte (como FE-1 del plan de método de pago). Commit al cerrar cada fase y push de la rama. La fusión en `develop` espera tu QA. Si Facturas como tabla se fusiona antes, esta rama se actualiza desde `develop` sin conflictos esperados: no comparten archivos.

## 5. QA (local, navegador)

| Caso | Pasos | Esperado |
| --- | --- | --- |
| QA-PPS-01 | Abrir `/billing` | Cuatro pestañas: Báscula, Guía de salida, Montacargas, Almacenamiento, con el icono de Facturas y su contador; abre en Báscula |
| QA-PPS-02 | Recorrer Báscula, Guía de salida y Montacargas | Cada lista trae solo su servicio, sin la etiqueta del servicio en la fila; el contador de cada pestaña es igual a su número de filas; el panel y «Facturar» funcionan como hoy |
| QA-PPS-03 | Filtrar en Báscula, pasar a Guía y volver | Cada pestaña guarda sus filtros; `?tab=` cambia y `?id=` se suelta |
| QA-PPS-04 | «Exportar» en Montacargas | Archivo `montacargas-por-facturar` solo con montacargas |
| QA-PPS-05 | Pestaña Almacenamiento | La lista de depósitos de hoy; con un depósito anulado que tenía borrador, el aviso de D5 con su número; en las otras pestañas no sale |
| QA-PPS-06 | «Ver borradores» → «Facturar» de un borrador | El diálogo de D6 con sus columnas; «Facturar» abre el diálogo de siempre; al facturar, la fila sale y el aviso baja |
| QA-PPS-07 | URLs viejas: `?tab=deposits`, `?tab=other-services`, `?tab=to-number`, `?tab=assignments`, `/billing/pending-deposits`, `/billing/deposits` | Llevan a Almacenamiento, Báscula, Báscula, Almacenamiento con el diálogo de asignación, Almacenamiento y Almacenamiento con el diálogo |
| QA-PPS-08 | Contador del menú | El mismo número de hoy (`total`) |

## 6. Riesgos

- **Contadores distintos:** la suma de las pestañas no da el número del menú cuando hay borradores de D5 (D8). Es intencional: el menú avisa de todo lo pendiente y el aviso de Almacenamiento lo muestra.
- **Cuatro consultas de lista:** con `KeepAlive`, cada pestaña visitada mantiene su consulta. Solo se pide la de la pestaña abierta; las demás se piden al visitarlas.
- **Enlaces externos a `?tab=`:** solo `pending-deposits` y `deposits` en el frontend; los retirados se reescriben (D2).

## 7. Resultado de la fase I (2026-12-07)

**Entorno:** copia `wmsdb_pps` de `wmsdb` (en el mismo contenedor; `wmsdb` no se tocó), API de la rama en 5298 (`wms-api-pps`, script `iniciar-api-pps.sh` del scratchpad) y frontend de la rama en 3019 (`wms-frontend-pps`), con el usuario de Facturación. En la copia no había borradores de almacenamiento sin cola de depósito, y la app no los produce: anular un depósito anula también sus borradores, y el borrador de período pendiente que había era de $0 (no lleva N.º SIIGO). Para QA-PPS-05 y 06 se creó en la copia un borrador de almacenamiento sin período (caso D54 «sin período», 120.000 + IVA), con los mismos métodos de dominio de la semilla de las pruebas F08 (`Invoice.CreateForPeriod` y `InvoiceItem.Create`, script `qa-pps-seed/seed.cs` del scratchpad, que solo corre contra `wmsdb_pps`). Evidencias en `evidencias-pendientes-pestanas-por-servicio/`.

| Caso | Resultado |
| --- | --- |
| QA-PPS-01 | **PASA.** Cuatro pestañas Báscula 23, Guía de salida 10, Montacargas 0, Almacenamiento 2, con los iconos de Facturas; abre en Báscula. Por API, cada contador es igual al `totalCount` de C-F08M-02 con su `category` (23, 10, 0 y 1 en `storageDrafts`), y `otherServices` 34 = 23 + 10 + 0 + 1 |
| QA-PPS-02 | **PASA.** Guía de salida: «Mostrando 10 de 10», solo guías y sin la etiqueta del servicio; el panel y «Facturar» abren como antes (cancelado sin facturar) |
| QA-PPS-03 | **PASA.** La búsqueda «2026T00009» en Báscula se conserva al ir a Guía (vacía) y volver; `?tab=` cambia y `?id=` se suelta |
| QA-PPS-04 | **PASA, con un cambio de caso.** Montacargas no tiene filas en la copia: «Exportar» avisa «No hay datos para exportar», como antes. Se probó con Guía de salida: `guia-de-salida-por-facturar_20261207.xlsx`, título «Guía de salida por facturar», sin la columna «Servicio», 10 guías y ningún tiquete |
| QA-PPS-05 | **PASA.** En Almacenamiento, el aviso «1 borrador de almacenamiento sin depósito por facturar.» con «Ver borradores»; no sale en las otras pestañas |
| QA-PPS-06 | **PASA.** El diálogo con Depósitos («—», sin período), Período, Facturar a con NIT, Fecha, Desde con los días, Valor $142.800 y «Facturar» con ⋮ («Ver factura», «Anular»). «Facturar» abrió el diálogo de siempre, con las retenciones del cliente; con N.º `QA-PPS-0001` quedó facturada: la fila salió, el aviso desapareció y el menú bajó de 36 a 35 |
| QA-PPS-07 | **PASA.** `?tab=deposits` → `storage`; `other-services` y `to-number` → `weighbridge`; `assignments` → `storage` con el diálogo de asignación; `/billing/pending-deposits` → `?tab=storage`; `/billing/deposits` → `?tab=storage` con el diálogo |
| QA-PPS-08 | **PASA.** El menú sigue en `total`: 36 con el borrador (35 de las pestañas + 1 del aviso) y 35 después de facturarlo |

**Suite completa:** BE `dotnet build` sin errores; `Wms.Tests` 3518 y `Wms.IntegrationTests` 1193 en verde (1192 de `develop` más la nueva de BE-1). FE `yarn test` 226 archivos y 1449 pruebas en verde (1447 de `develop` más las dos nuevas de FE-1); `yarn typecheck` 0 errores; `yarn build` correcto; `yarn lint` 207 problemas (57 errores, 150 avisos), igual que `develop` `9d1a0a0`.

**Fusión (2026-12-07):** `--no-ff` sobre `develop`, que ya traía Facturas como tabla y el peso del resumen (BE `2706c969`, FE `99fa34e`), sin conflictos de texto. Un choque de semántica: la prueba C-PRD-01 de `pending-page.spec.ts` (plan del peso) montaba `/billing` sin `?tab=` esperando Depósitos; ahora abre Báscula, así que monta `?tab=storage` (en el mismo commit de la fusión). Después de fusionar: BE `dotnet build` sin errores, Billing de `Wms.Tests` 936 y de `Wms.IntegrationTests` 308 en verde; FE `yarn typecheck` 0 errores, `yarn test` 229 archivos y 1480 pruebas en verde, `yarn lint` 207 problemas (57 errores, 150 avisos), igual que antes.

**Ajuste posterior (2026-12-07, pedido del usuario):** Pendientes ya no lleva la línea de ayuda bajo la búsqueda (sale la excepción de FE-B4, D44) y el `placeholder` dice, por pestaña, lo que busca el backend en ese servicio (`PendingServiceRows.SearchCandidates`; en Almacenamiento, la búsqueda de los depósitos): Báscula «Buscar por tiquete, placa, conductor, destinatario o NIT»; Guía de salida «… guía, salida, tiquete, placa, mercancía, destinatario o NIT»; Montacargas «… placa, destinatario o NIT»; Almacenamiento «… depósito, placa, tiquete, manifiesto, documento comercial, mercancía, salida, guía, tercero o NIT». El campo toma el ancho de su texto (los chips pasan a la línea siguiente) y lleva `title`. Facturas no cambia. Rama `ac/pendientes-placeholder-busqueda` (FE `7da9555`), fusionada en `develop` el 2026-12-07 (FE `2a3bbfb`): `yarn test` 229 archivos y 1480 pruebas en verde, `yarn typecheck` 0 errores, eslint sin problemas en los archivos tocados; revisado en el navegador a 1440 px (el texto cabe entero en las cuatro pestañas).

Observación sin cambio: con un borrador abierto, Escape cierra el menú ⋮ y también el diálogo de borradores (comportamiento de PrimeVue con el diálogo modal).
