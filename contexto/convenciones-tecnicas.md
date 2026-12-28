# Convenciones técnicas — WMS Bodegas Asociadas

> **Para qué sirve:** stack, arquitectura, permisos, migraciones, pruebas, ambientes y trampas conocidas, para desarrollar o corregir defectos sin romper lo que ya funciona.
> **Fecha de corte:** 2026-10-23. Backend `develop` `35a61b2`, frontend `develop` `c924a8b`. Las rutas son relativas a `code_workspace/`.
> **Idioma:** el código, en inglés; el negocio, la UI, los mensajes de error y la documentación, en español.

## 1. Repositorios y stack

| Repo | Rama | Stack |
| --- | --- | --- |
| `Backend/wms-api` | `develop` (y `main`) | .NET 10 (`net10.0` en todos los proyectos), ASP.NET Core, EF Core 10 con Npgsql (PostgreSQL 18, tablas y columnas en snake_case con EFCore.NamingConventions), MediatR 12 (CQRS), FluentValidation 12, Identity con JWT y refresh tokens, SignalR, QuestPDF, Mapperly, AWSSDK.S3 (respaldos), xUnit 2.9 y Testcontainers |
| `Frontend/wms` | `develop` | Nuxt 4 como SPA (`ssr: false`), Vue 3.5, PrimeVue 4 (plantilla Ultima), Pinia 3, TanStack Vue Query 5, SignalR, VueUse, Tailwind 3, Zod 4, ExcelJS, Chart.js, Vitest 4. Gestor: **Yarn 4** (`packageManager`, `nodeLinker: node-modules`). El `package-lock.json` versionado sobra: no lo uses |
| `docs` | `main` | Este hub de documentación |

`Backend/wms-api/README.md` está desactualizado: dice .NET 8 y solo documenta el ambiente de Azure.

## 2. Backend

| Proyecto | Contenido |
| --- | --- |
| `Wms.Api` | Controladores (`Controllers/v1`), jobs (`BackgroundJobs`), identidad (`Common/Identity`), `Program.cs` |
| `Wms.Application` | Comandos, consultas, handlers, validadores, servicios y DTO por feature. Referencia a `Wms.Infrastructure` |
| `Wms.Domain` | Entidades con métodos de dominio, enums, contratos (`IAuditable`, `IAuditContext`) y la matriz de permisos (`Security/WmsPolicyRoles.cs`) |
| `Wms.Infrastructure` | `AppDbContext`, configuraciones EF, migraciones, servicios externos (DIAN, correo, almacenamiento, respaldos) |
| `Wms.Common` | Excepciones, paginación (`Wrappers`), `ColombiaTime` |
| `Wms.Tests` | xUnit sin base de datos: dominio, validadores y clases puras |
| `Wms.IntegrationTests` | El API completo con `WebApplicationFactory` sobre Postgres en Testcontainers (`Infrastructure/WmsApiFactory.cs`). Necesita Docker |

- **Ids:** los genera el dominio (`Guid.NewGuid()`). Ver la trampa de EF en §10.
- **Errores de negocio:** `BadRequestException`, `ConflictException` y `NotFoundException` (`Wms.Common/Exceptions`), con mensaje en español dirigido al operario. Los estados se muestran traducidos.
- **Autor de una operación:** sale del token con `ClaimsPrincipalExtensions.GetRequiredUserId()`. Nunca del cuerpo de la petición.
- **Fechas de negocio:** con `ColombiaTime` (`Wms.Common/Time/ColombiaTime.cs`, America/Bogota). `DateTimeOffset.UtcNow` solo en `CreatedAt` y `UpdatedAt`. Los PDF y reportes imprimen hora de Colombia.
- **Paginación:** `QueryParametersBase` recorta `pageSize` en silencio a 50. Para traer todo (selects, catálogos) se envía `all=true`; con eso `PageSize` vale `int.MaxValue`, así que no lo uses para reservar memoria ni para aritmética.
- **Auditoría genérica:** toda entidad `IAuditable` registra altas, cambios y bajas en `audit_logs`, con usuario, IP y valores anterior y nuevo; el motivo va por `IAuditContext`. Cada fila lleva su operación, el rol del momento, sus expedientes y los nombres legibles (s12-f10). Una entidad `IAuditable` nueva se agrega a `AuditEntityCatalog`, y un comando nuevo que guarda, a `AuditEventCatalog`: dos guardias lo exigen. Un criterio «queda auditado» se cumple con esto: no crees tablas de auditoría.
- **Cálculo de tarifas:** existe una sola vez (`BillingResolver` y `FormulaPricing.Price`). No lo dupliques en otro servicio.
- **PDF:** QuestPDF. Para comprobar el texto de un PDF en pruebas: `pdftotext -layout`.

## 3. Frontend

- Rutas en `app/pages`. Lógica por dominio en `app/features/<dominio>/` (services, composables, types, components).
- API base: `NUXT_PUBLIC_API_BASE` (local `http://localhost:5281/api/v1`). Centro de ayuda: `NUXT_PUBLIC_AYUDA_BASE_URL`.
- **Permisos:**
  - Cada página declara `definePageMeta({ requiredRoles: [...] })`, que valida `app/middleware/auth.global.ts`.
  - El menú se filtra por roles en `app/components/layout/AppMenu.vue`.
  - Los roles se leen con `usePermissions` y `ROLES` **con import explícito** (`import { usePermissions, ROLES } from "~/composables/usePermissions"`), no con auto-import.
- Tras cada mutación, invalida el prefijo de la consulta (`['billing']`, `['foreign-trade']`…).
- Búsquedas con `watchDebounced`.
- Textos en español. Números y monedas solo con las utilidades de `app/shared/utils/format.ts` (`formatNumber`, `formatKg`, `formatCurrency`), y las fechas con las de `app/utils/colombia-date.ts` (`formatColombiaDate`, `formatColombiaTime`, `formatColombiaDateTime`). `<InputNumber>` siempre con `locale="es-CO"`.
- **Campos de fecha:** siempre `AppDatePicker` (`app/components/app/AppDatePicker.ts`), nunca `DatePicker` (`DEC-133`). Lleva las mismas propiedades, con `date-format="dd/mm/yy"` y, si tiene hora, `show-time hour-format="24"`. No uses `:manual-input="false"`, salvo en un período por semana, mes o año. En las pruebas, `typeDate` (`test/fixtures/typed-date.ts`) escribe como el operario. Guardia: `test/unit/guards/date-picker.spec.ts`. Al subir PrimeVue, corre `test/components/app/AppDatePicker.spec.ts`: el componente reemplaza métodos internos.
- **Formato numérico es-CO** (`DEC-082`; plan `planes/sprint-11/plan-cerrado-f2-separadores-numericos-2026-11-26.md`, D5 a D10). Todo número que el sistema muestra, imprime o escribe sale con coma decimal y punto de miles (`1.234,56`):
  - **Decimales:** COP sin decimales (`$ 28.560`); otras monedas (USD, FOB, CIF) y tarifas con centavos, siempre 2 (`US$ 1.234,50`); pesos (kg), cantidades, porcentajes y TRM, hasta 2 sin ceros de relleno (`12.000`, `640,13`). Un dato con otra precisión la declara al llamar a la utilidad (`minimumFractionDigits` / `maximumFractionDigits`). Los Excel siguen como números, con los formatos `#,##0` y `#,##0.00` (`app/utils/excel-export.ts`).
  - **Campos:** el plugin `app/plugins/inputnumber-decimal-point.client.ts` hace que el `.` también sea decimal en todo `InputNumber`, sin tocar los componentes: la tecla `.` (también la del teclado numérico) escribe `,`, y el campo decide si admite decimales; al pegar, un solo `.` con 1 o 2 dígitos después (`640.5`) se toma como decimal y con 3 (`1.234`) como miles. En un campo sin decimales, pegar un número con decimal no pega nada. Su prueba: `test/components/plugins/inputnumber-decimal-point.spec.ts`. Un `InputNumber` nuevo no necesita nada más que `locale="es-CO"`.
  - **Backend:** la cultura es `WmsCulture.Instance` (`Wms.Common/Formatting/WmsCulture.cs`), la única `CultureInfo("es-CO")` del código. Todo texto para el usuario (PDF, correos, auditoría, mensajes de error) la pasa de forma explícita: `ToString(formato, WmsCulture.Instance)` o `string.Create(WmsCulture.Instance, $"…")`. Las cantidades usan `QuantityDisplay.Quantity` (`#,##0.##`). Los `0.####` conservan sus hasta 4 decimales, sin punto de miles. No cambies la cultura por omisión del proceso (`CultureInfo.DefaultThreadCurrentCulture`): un `decimal.Parse` sin cultura leería `1.5` como 15. La lectura de datos (fórmulas, CSV del legacy) sigue con `InvariantCulture`, y las plantillas de `ILogger` no cambian.
  - **Guardia del backend:** `Wms.Tests/Common/NumberCultureGuardTests.cs` recorre `Wms.Common`, `Wms.Domain`, `Wms.Application`, `Wms.Infrastructure` y `Wms.Api` (sin `Migrations`) y falla con `"es-CO"` fuera de `WmsCulture.cs`, con un `ToString` de formato numérico sin cultura y con una interpolación `{x:N2}`, `{x:C}`, `{x:#…}` o `{x:0…}` fuera de `string.Create(WmsCulture.Instance, …)`. Como las del frontend, si falla se corrige el código, no la guardia.
- **Guardias de código fuente** en `test/unit/guards/`: prohíben `toLocale*`, `es-ES`, `new Intl.*` fuera de las utilidades y botones sin `label`, `aria-label` o `title`. Un `yarn test` en rojo por una guardia es un defecto real.
- Errores del API: `app/utils/api-error.ts` y `api-error-notifier.ts`. Envíos dobles: `useSubmitGuard`.
- **Drawer de detalle** (`DEC-080`; plan `planes/sprint-11/f02-base/plan-cerrado-f2-f02-ajustes-qa-2026-11-24.md`, D3, D5 y D6; D3 derogada por `planes/sprint-11/f03-bascula/plan-cerrado-f2-f03-ajustes-qa-2026-11-24.md`, D12). Todo detalle de un registro sobre un listado usa `AppDetailDrawer` con secciones `AppDetailSection`; la galería `/dev/components` muestra el patrón:
  - **Encabezado:** `icon` (PrimeIcons), `title`, `status` (`activeStatus()` de `app/types/app-detail.ts`, o la etiqueta que haga de estado) y `subtitle` en una línea, con los datos clave separados por «·». Ampliar y cerrar los pinta el componente.
  - **Acciones del registro** (`actions`): van en el encabezado con `AppActionsMenu`, el mismo botón «Acciones» de las tablas; una sola va directa con su nombre. El drawer no lleva pie y, sin acciones, no hay botón. Nunca un botón de acción suelto dentro de una sección para editar el registro.
  - **Secciones:** una `AppDetailSection` por bloque, con `title` e `icon`; `count` para listas; la acción de la sección («Agregar») en el slot `actions`; `flush` para una tabla `DataTable size="small"`; `empty`, `empty-text` y el slot `empty-action` para el estado vacío; los diálogos de la sección en el slot `dialogs`. Los datos van en pares `dt`/`dd` dentro de `.app-detail-grid`.
  - **Botones de solo icono:** para controles y para las filas de las tablas que cumplen la regla de solo icono (PI-08), no para las acciones de un drawer o un encabezado. Controles: ampliar y cerrar el drawer, «Guardar» y «Cancelar» de una fila en edición, quitar una línea de un formulario. Siempre con `v-tooltip.top` y su `aria-label`.
- **Tablas de listado** (`DEC-080`; plan `planes/sprint-11/f03-bascula/plan-cerrado-f2-f03-ajustes-ui-2026-11-24.md`, D5 y D6; `plan-cerrado-f2-f03-ajustes-qa-2026-11-24.md`, D17). Se suman a las del drawer:
  - **Acciones de la fila:** siempre `AppRowActions` (`app/components/app/AppRowActions.vue`, tipos en `app/types/app-row-actions.ts`), que pinta el botón «Acciones» o la acción única (`AppActionsMenu`), o los botones de solo icono.
    - **Solo icono:** lo decide `isIconOnlyTable`, con todas las acciones posibles de la tabla: tres o menos (`MAX_ICON_ACTIONS`), todas con `pi-eye`, `pi-pencil`, `pi-trash` o `pi-print` (`ICON_ONLY_ACTION_ICONS`) y ninguna con `advances`. Cuenta el icono, no el nombre; el tooltip dice el nombre completo. `direct` lo fuerza en las excepciones de PI-08. La tarjeta del celular sigue con texto.
    - **Con el mouse:** `AppActionsMenu` abre el menú a los 150 ms y lo cierra a los 250 ms (`app/utils/hover-menu.ts`), uno a la vez y sin mover el foco. La flecha de `AppSplitActions` sigue con clic.
    - La página pasa todas las acciones posibles, con `visible` según la fila, y un `subject` que nombra el registro.
    - `advances` marca la que hace avanzar el registro (primera, en verde) y `severity: "danger"`, la que anula o elimina (última, en rojo). El componente pone los divisores.
    - `shortLabel` acorta el texto del botón cuando la acción va sola; `disabledReason` la muestra bloqueada con su motivo.
    - «Ver detalle», «Editar», «Eliminar» y «Activar o Desactivar» de los catálogos salen de `app/utils/row-action-items.ts`.
  - **Filtros** (`DEC-111`, D7 del plan `planes/sprint-11/plan-cerrado-ajustes-segunda-qa-facturacion-2026-12-10.md`): en la columna, no en una búsqueda global, en **toda tabla**, también la de un modal o la de una fila expandida.
    - Van en la fila de filtros de la tabla (`filterDisplay="row"`), con los controles de `AppDataTableFilter`: el texto espera 300 ms, las listas rigen al momento y el rango, cuando está completo. Con algún filtro activo sale «Limpiar filtros».
    - Encima de la tabla queda solo lo que no tiene columna. Ejemplos: «Usa el modelo» y «Solo marcados» del selector de clientes de Tarifas, el importador que fija los artículos de la lista de empaque y el depósito que fija Existencias.
    - Quedan fuera los reportes con criterios y «Consultar», y las listas de `DEC-088` (Pendientes, Notificaciones y Trazabilidad).
    - Los estados de una cola o de una lista corta pueden ir en pestañas (`Tabs`) con su contador en el slot `toolbar`.
    - **Una tabla que no es `AppDataTable`** (con casillas, agrupada o paginada en el servidor) usa `useColumnFilters(specs, initial)` (`app/composables/useColumnFilters.ts`): da `inputs` (lo que muestran los controles en el slot `#filter` de cada `Column`), `applied` (lo que filtra), `update`, `active`, `clear` y `dtFilters` (el `filters` sin valor que PrimeVue exige con `filterDisplay="row"`). Los tiempos son los de `AppDataTable`. Ejemplos: «Cobros» de «Facturar en grupo», «Incluir otros cobros del cliente», `BulkTariffCustomerPicker`, `EntryPackingListDialog` y `CustomerTariffsBlock`.
    - **Con casillas, lo marcado no se pierde al filtrar:** `mergeVisibleSelection(selected, visible, picked)` (`app/shared/utils/table.ts`) une lo que PrimeVue entrega entre las filas visibles con lo marcado que el filtro oculta. El contador cuenta lo oculto, y la acción (facturar, agregar) también lo toma. Cada tabla con casillas lleva una spec de eso.
  - **Fila expandible** (F05, D34): un maestro-detalle usa `AppDataTable` con `expandable`, `v-model:expandedRows` y el slot `expansion`; las acciones van solo en la fila principal (AF-99).
  - **Galería:** `/dev/components` muestra `AppRowActions` con «Acciones», con una sola acción y de solo icono.
- **Aviso junto a un dato** (`DEC-080`; plan `planes/sprint-11/f05-comercio-exterior/plan-cerrado-f2-f05-ajustes-ui-2026-11-26.md`, D4). Un aviso junto a un dato es un `AppAlertIcon` con tooltip, no una etiqueta ni un mensaje.
  - **Componente:** `app/components/app/AppAlertIcon.vue`, con `text` (el tooltip y el `aria-label`) y `severity`: `warn` (ámbar, por omisión), `danger` (rojo) o `info` (azul). Es enfocable y el tooltip también se abre con el teclado.
  - **Dónde va:** a la derecha del dato que acompaña (el N.º de depósito con etapas pendientes, la placa con datos pendientes, el peso con diferencia). Una fila anulada también: `AppAlertIcon` (`danger`) junto a su dato principal, con la fecha de la anulación en el tooltip, sin la etiqueta «Anulada» (D34).
  - **Fila anulada en una tabla:** el fondo de la fila va en rojo tenue (`--p-red-50`; en tema oscuro, rojo al 15 %), como el historial de Báscula (AF-23). La regla de CSS necesita más especificidad que las filas alternas de `app/assets/layout/_wms-datatable.scss` (D36).
  - **Qué no es un aviso** (plan `planes/sprint-11/plan-cerrado-f2-alert-icon-f01-f04-2026-11-26.md`, D2): un estado en su propia columna o en su campo («Estado», «Corregido», «Tipo»; también «Anulada» en la columna «Estado» de los historiales de Báscula, P1); un valor que es el dato («Por ubicar» en lugar de la ubicación, el tiempo en planta, los relojes de Bodega); el estado del registro en el encabezado del drawer o del modal; los mensajes de una sección o de un formulario (validaciones, avisos de un paso, estados vacíos, confirmaciones y el aviso del registro anulado al inicio de un drawer). Esos siguen como etiqueta o mensaje.
  - **Guardia:** `test/unit/guards/source-guards.spec.ts` («guardia: aviso junto a un dato») rechaza un `<i class="pi pi-exclamation-…">` con `v-tooltip` fuera de `AppAlertIcon.vue`.
  - **Adopción:** F05 lo usa desde sus ajustes de UI y F01 a F04 desde el plan `planes/sprint-11/plan-cerrado-f2-alert-icon-f01-f04-2026-11-26.md`. Las fases siguientes (F06 a F09) lo aplican al hacer sus pantallas.
- **Páginas que no son listados** (`DEC-080`; plan `planes/sprint-11/plan-cerrado-f2-paginas-sin-tarjeta-titulo-2026-11-24.md`, D1, D2, D5, D6 y D8). Tableros, formularios de operación y reportes no llevan la tarjeta de título (`AppPageHeader`), como los listados:
  - **Título:** nada visible en su lugar; el breadcrumb nombra la página. La página pone un `<h1 class="sr-only">` con su título para los lectores de pantalla y conserva su raíz `.wms-page`.
  - **Subtítulo:** se elimina, salvo que explique una regla del reporte; esa regla va como texto atenuado (`text-sm text-muted-color`) al pie de la tarjeta de filtros.
  - **Acciones de un reporte** («Exportar Excel», «Descargar PDF»): en la fila de botones de la tarjeta de filtros, a la derecha (`ml-auto`), después de «Consultar» o «Generar», con su `severity`, `loading` y `disabled`.
  - **Acciones de una página sin tarjeta propia donde ponerlas:** en una barra sin tarjeta arriba del contenido, alineada a la derecha (`flex flex-wrap items-center justify-end gap-2`).
  - **Guardia:** `test/unit/guards/list-pattern.spec.ts` exige que ninguna ruta de `OUTSIDE` use `AppPageHeader`, salvo las de `TITLE_CARD_PENDING` (con la fase que la rehace; vacía desde F08), y que tengan un `<h1`. Una página nueva que no sea listado entra a `OUTSIDE` y cumple la regla desde el principio. `AppPageHeader` se borró en F09, con su último uso (`/notifications`).
- **Tema** (`DEC-090`; plan `planes/sprint-11/plan-cerrado-f2-paleta-institucional-2026-12-02.md`, D9, D13 y D17):
  - **Temas de barra y menú:** cada uno es un archivo `app/assets/layout/topbar/themes/_topbar_<nombre>.scss` o `app/assets/layout/sidebar/themes/_menu_<nombre>.scss`, registrado con `@use` en `_topbar.scss` o `_sidebar.scss` y listado en `topbarThemes` o `menuThemes` de `app/components/layout/AppConfig.vue`. La guardia `test/unit/layout/layout-themes.spec.ts` lo exige.
  - **Tokens de superficie:** el tema claro usa los de Aura; en `MyPreset` (`nuxt.config.ts`) solo vive el primary (y su `highlight`). Si un token vuelve al preset, se escribe como referencia `{surface.N}`, sin colores fijos, para que sirva con cualquier superficie del panel (ronda 2 de ajustes del tema, D4).
  - **Cambio de modo:** pasa siempre por `toggleDarkMode()` de `useLayout()`, nunca por un cambio local de `app-dark`. Al entrar a un modo se aplican sus temas predeterminados: `defaultConfig` en claro y `darkDefaults` en oscuro (barra, menú y superficie). Las paletas de superficie viven en `app/composables/prime/palettes.js`.
  - **Colores solo de tema claro:** un estilo con alcance que use `--p-surface-50`, `--p-surface-100` o los tonos 100 y 700 de un color necesita su regla `.app-dark .x` (no `:global(.app-dark) .x`, guardia R6).
  - **Predeterminados:** van en `defaultConfig` (`app/composables/prime/layout.js`). Si cambian y deben llegar a todos los usuarios, se sube el sufijo de la clave de `localStorage`.
- **Vistas móviles** (`DEC-091`; plan `planes/sprint-11/plan-cerrado-f2-vistas-moviles-vigilancia-bodega-2026-12-02.md`, D2 a D10 y §2):
  - **Tarjetas:** `AppDataTable` con `mobileCards` se pinta bajo 992 px como tarjetas (`AppDataTableCards`), con las mismas filas, el mismo `v-model:state` y los mismos slots que la tabla. Sin la prop, o en escritorio, la tabla no cambia.
  - **Papel de cada columna:** `AppColumn.card`: `title` (el identificador; por omisión, la primera columna), `badge` (arriba a la derecha, con su encabezado), `field` (por omisión) o `more` (tras «Ver más»).
  - **Acciones:** el slot `actions` recibe `cards`, y la página pasa `:layout="cards ? 'stacked' : 'inline'"` a `AppRowActions`: botones con texto, de 44 px o más, con el nombre accesible del registro («Completar recepción: QAI051 · 2026BA00003»).
  - **Barra en tarjetas:** el filtro del título siempre visible, «Más filtros · n» plegable, «Ordenar por» con su dirección y un paginador corto. Una columna bajo 576 px; dos de 576 a 991 px.
  - **Pruebas:** `useMediaQuery` se simula con `vi.hoisted` (`useMediaQuery: () => ({ value: media.narrow })`).
  - **`stickyActions`** sigue para las tablas sin `mobileCards`.
- **PWA** (`DEC-091`; mismo plan, D12 a D17):
  - **Módulo y configuración:** `@vite-pwa/nuxt` 1.x, porque la 2.x pide Nuxt 4.7 y rolldown. La configuración vive en `pwa.config.ts` y la guardia `test/unit/guards/pwa-config.spec.ts` la revisa.
  - **Qué guarda el service worker:** solo la aplicación: JS, CSS, fuentes, íconos y `200.html`, el único HTML. Nada del API, así que no hay `runtimeCaching`. Las navegaciones caen en `/200.html`, que existe solo con `yarn generate` (`nuxt build` no lo produce).
  - **Versión nueva:** con aviso (`AppUpdateBanner`), sin recarga automática; el service worker se revisa cada hora.
  - **Instalar:** «Instalar la app» en «Mi cuenta» (`AppInstallApp`, con `usePwa`).
  - **Íconos:** salen de `public/pwa/icon.svg` con `yarn pwa-assets`.
  - **Desarrollo:** con `yarn dev`, apagada.
  - **Prueba local:** sirve la salida de `yarn generate` con `yarn preview`. El API local solo acepta `localhost:3000`, así que en otro puerto no hay sesión. Al terminar, desregistra el service worker de ese origen.
- **Patrones de interfaz de la QA manual** (`DEC-080`; pedido del usuario del 2026-11-28): `contexto/patrones-de-interfaz.md` reúne en reglas (PI-01 a PI-33) lo que el usuario pidió corregir en el diseño de F01 a F06, con una lista de revisión. Rige el plan, la maquetación y la integración de toda pantalla nueva o rediseñada desde F07; el agente de maquetación la pasa al cerrar cada fase y la integración, en el navegador.

## 4. Permisos

**Roles del sistema** (`SystemRolesCode`): `Receiving` (Vigilancia), `Scale` (Báscula), `Warehouse` (Bodega), `ForeignTrade` (Comercio exterior), `Billing` (Facturación) y `Admin`. Un usuario puede tener varios.

**Políticas** (`Wms.Domain/Security/WmsPolicyRoles.cs`; `Wms.Api/Common/Identity/WmsAuthentication.cs` solo las registra):

| Política | Roles |
| --- | --- |
| `AdminOnly` | Admin |
| `WarehouseAccess` | Admin, Warehouse |
| `BillingAccess` | Admin, Billing |
| `ForeignTradeAccess` | Admin, ForeignTrade |
| `ScaleAccess` | Admin, Scale |
| `WeighingCorrectionAccess` | Admin, Scale, Billing |
| `OperationalAccess` | Admin, Warehouse, Receiving, Scale |
| `EntryCorrectionAccess` | Admin, Receiving |
| `DepositEntryDateAccess` | Admin, Scale, ForeignTrade |
| `ExitBlockAccess` | Admin, ForeignTrade, Billing (marca «sin salidas» del tercero, `PATCH stakeholder/{id}/exit-block`) |
| `GateAccess` | Admin, Receiving |
| `EntryLogReadAccess` | Admin, Receiving, Warehouse (leer un ingreso de Vigilancia, `GET entry-logs/{id}` en `EntryLogReadController`; lo usa la recepción directa de Bodega, F04 I-04) |
| `StakeholderAccess` | Admin, ForeignTrade |
| `TransportCatalogAccess` | Admin, Receiving, Scale, ForeignTrade |
| `DriverCatalogAccess` | Admin, Receiving, Scale, ForeignTrade, Warehouse |
| `NoveltyReadAccess` | Admin, Warehouse, ForeignTrade |
| `NoveltyWriteAccess` | Admin, Warehouse, ForeignTrade (registrar, editar y anular novedades; CE lo hace desde la etapa Bodega del depósito, F05 I-05 (1)) |
| `InventoryReportAccess` | Admin, ForeignTrade, Warehouse, Billing |
| `PolicyReportAccess` | Admin, ForeignTrade, Billing (el informe de póliza, `GET reports/policies` y su detalle; F08, AF-111) |
| `LocationCreateAccess` | Admin, ForeignTrade, Billing, Warehouse (crear una ubicación desde la recepción de Bodega, `POST warehouse/locations`; editar y borrar siguen en `ConfigurationAccess`) |
| `ActiveUser` | Cualquier usuario autenticado y activo |

**Convención:** los permisos se aflojan **por endpoint**, no por controlador.

- Lecturas y catálogos que usan los flujos operativos → `ActiveUser`.
- Escrituras operativas → `OperationalAccess` o la política específica.
- Configuración de tarifas y de facturación → restringida.
- Un endpoint nuevo queda cerrado para el Auditor por omisión (`DefaultPolicy` y `ActiveUser`). Si es suyo, lleva `AuditAccess` y se declara en `AuditorAccessTests`.

Los `[Authorize]` de ASP.NET se suman (AND): para aflojar una acción de un controlador restringido hay que moverla a otro controlador. Así nacieron, entre otros:

- `WeighbridgeCatalogController`, `WeighbridgeSharedController` y `WeighbridgeCycleReadController`.
- `BillingPreviewController`, `WarehouseMovementsReportController`, `InventoryReportsController` y `WarehouseNoveltiesController`.
- `DriverController` y `VehicleController`.
- `EntryLogReadController` (F04, I-04).

`InventoryAdjustmentController` (ajuste CE-7) usa `ForeignTradeAccess`: el ajuste es de Comercio Exterior, no de Bodega.

**Sesión:** el token deja de valer en cuanto el usuario se desactiva, cambia de roles o de contraseña, o cierra sesión. Lo controlan `IUserSessionGuard` y el claim `sstamp`, con caché de 15 s. Tras cambiar políticas, reinicia el API: se registran al arrancar.

**Antes de restringir** una política o una página, lista qué pantallas llaman al endpoint y con qué roles. Ningún rol puede perder una función que usa (`DEC-005`).

## 5. Migraciones EF

- Las genera y aplica **el agente**, solo con `dotnet ef`, solo en la base local (`DEC-004`). Comandos en `procesos/verificacion-local.md` §4.
- **Nunca se editan a mano** los archivos generados de `Wms.Infrastructure/Migrations/`. Tampoco hay SQL manual contra ninguna base.
- **El historial se consolidó** el 2026-10-01 en `20261001193201_InitialParityLegacy`: las bases con la cadena anterior se recrean, no se actualizan. Desde entonces hay 15 migraciones más; la última es `20261025152149_RelaxServicePriceActiveIndex` (las cinco del plan de brechas P1: `AddStakeholderExitBlock`, `FixAgreementActiveStakeholderIndex`, `AddWarehouseStorageLegacyYear`, `AddGuideCodeTypeParameter` y esa, de la fase 12c).
- Staging se actualiza con un script idempotente (`dotnet ef migrations script --idempotent`) que aplica `deploy-staging.sh migrate`, con aprobación del usuario.
- `Directory.Build.props` fija `BaseOutputPath` por un fallo de `dotnet ef` en macOS. `dotnet-ef` se instala global.
- Una columna nueva `NOT NULL` en una tabla con `HasData` **no lleva** `HasDefaultValue`.

## 6. Jobs en segundo plano (`Wms.Api/BackgroundJobs`)

| Job | Qué hace |
| --- | --- |
| `OverdueDetectionBackgroundService` | Marca facturas vencidas y recalcula el estado financiero de los clientes (cada 24 h) |
| `InvoicePaymentReconciliationBackgroundService` | Conciliación diaria de pagos. Reemplazó a `DailyChargeConsolidation` |
| `StoragePeriodAutoCloseBackgroundService` | Cierra períodos de almacenamiento vencidos y renueva los de depósitos con stock (programación dinámica) |
| `InvoiceDueNotificationBackgroundService` | Avisa de facturas próximas a vencer |
| `AbandonmentAlertBackgroundService` | Alerta de depósitos próximos al abandono (07:00 Colombia) |
| `DatabaseBackupBackgroundService` | Respaldo diario de base y archivos (02:00 Colombia, si `Backups:Enabled`); el primero exitoso del mes queda como mensual. Si falla, envía el correo de fallo a los Admin activos y a `Notifications:AdminEmails` |
| `WarehouseDelayAlertBackgroundService` | Relojes de Bodega: cada minuto (`WarehouseAlerts:IntervalSeconds`) avisa «Atraso de Bodega» a los roles de su tipo (de inicio, CE y Bodega) al cruzar el umbral amarillo o rojo de la recepción, el cargue o la salida de patio; un aviso en la app por nivel y por reloj (`warehouse_delay_alerts`), y un solo correo por registro, al llegar a rojo (`sent_notification_emails`) |

`AgreementActivationBackgroundService` se retiró en F07 de la fase 2: las tarifas del acuerdo tienen vigencia propia y no hay convenios que activar (plan de F07, D22).

`Wms.IntegrationTests` retira los jobs y sustituye por dobles el correo, la TRM y los respaldos.

**Destinatarios de los avisos** (`DEC-070`; plan de F09): cada aviso tiene un tipo de notificación (`NotificationTypeCode`, tabla `notification_types`) con sus roles y su correo, que el Admin configura en Administración › Notificaciones (AF-133). `NotificationOrchestrator.NotifyAsync(tipo, aviso)` toma los usuarios activos de los roles del tipo, sin repetir: una notificación en la aplicación y, si el tipo lleva correo, un correo por persona (`NotificationRecipients`, en `Wms.Infrastructure/Services/`). `Notifications:AdminEmails` es solo respaldo, para cuando ninguno tiene correo; sin usuarios activos no se envía nada. Un aviso puede ir sin correo o mandarlo una sola vez por registro (`NotificationContent.Email`: `None` u `Once`); el registro guarda solo los correos que salieron (s12-f09, D8). Un aviso nuevo suma su código al enum y su fila a `NotificationTypeCatalog`, con migración. El correo de fallo del respaldo y los métodos tipados sin llamadores de `INotificationService` siguen con su regla propia.

## 7. Pruebas y compuertas

| Comando | Desde |
| --- | --- |
| `dotnet build Wms.sln` | `Backend/wms-api` |
| `dotnet test Wms.Tests` | `Backend/wms-api` |
| `dotnet test Wms.IntegrationTests` (Docker) | `Backend/wms-api` |
| `dotnet test --filter Category!=Integration` (sin Docker) | `Backend/wms-api` |
| `yarn test`, `yarn lint`, `yarn build`, `yarn dev` | `Frontend/wms` |

- **Reglas puras:** se extraen a clases puras y se prueban en `Wms.Tests`.
- **Lo que depende de EF, índices o transacciones:** se prueba en `Wms.IntegrationTests`.
- **`yarn lint`:** tiene errores heredados. La regla es no subir la cifra de la fase anterior y no tener ninguno en archivos nuevos.

### Versión y etiquetas (`DEC-109`, D30 y D31)

- **SemVer, con el mismo número en BE y FE:** `1.0.0-rc.N` mientras solo haya staging; `1.0.0` al salir a producción; después, MINOR por funciones nuevas y PATCH por correcciones.
- **Dónde vive:** BE en `<Version>` de `Backend/wms-api/Directory.Build.props`; FE en `version` de `Frontend/wms/package.json`. El build los sobrescribe: el BE con `/p:Version`, `/p:SourceRevisionId` y `/p:BuildDate`; el FE con `NUXT_PUBLIC_APP_VERSION`, `NUXT_PUBLIC_BUILD_SHA` y `NUXT_PUBLIC_BUILD_DATE`. Sin ellas, el FE muestra la de `package.json` con el commit «dev».
- **Dónde se ve:** el pie de la aplicación («v1.0.0-rc.1», con un tooltip del commit y la fecha de la aplicación y del API) y `GET /api/v1/version`, anónimo.
- **Etiquetas:** una anotada `vX.Y.Z` en el commit de `develop` que se despliega, en los dos repos (`git tag -a v1.0.0-rc.1 -m "v1.0.0-rc.1"`). Nunca una ligera: `deploy-staging.sh` solo acepta anotadas y exige que las dos coincidan.
- **`CHANGELOG.md`** en la raíz de cada repo, con el formato de Keep a Changelog: lo nuevo va en `[Unreleased]`, con la DEC que lo decide, y pasa a `[X.Y.Z] — fecha` al etiquetar.

## 8. Ambientes

- **Local:** API en `http://localhost:5281`; Postgres en el contenedor `wms-postgres-db` (puerto 5433). Las bases locales y sus usos están en `procesos/verificacion-local.md` §1.
- **Staging (AWS Lightsail):** frontend `https://app.100-60-89-139.sslip.io`, API `https://api.100-60-89-139.sslip.io/api/v1`. Runbook: `Backend/wms-api/deploy/staging/README.md`. Resumen: `procesos/despliegue-staging.md`.
- **Azure `test`:** pendiente de baja (`Backend/wms-api/infra/`, Terraform).
- **Usuarios de prueba por rol:** `Frontend/wms/README.md`. Credenciales de staging: `contexto/mapa-de-fuentes.md` §6. **No copies contraseñas a ningún documento.**

## 9. Datos y bases

- Las bases locales de prueba se recrean: nada de backfills ni conversiones de datos históricos.
- Staging tiene **datos migrados del legacy**. No se recrea ni se restaura sin un «sí» explícito del usuario, y no se escribe con SQL.
- Los datos reales del legacy solo viven en `db_legacy/trabajo/`, fuera de git.

## 10. Trampas conocidas

1. **`PERCENTAGE_OF_VALUE` no se multiplica por el stock.** Si marcas la fórmula prorrateada como «por cantidad», reintroduces el doble conteo.
2. **Esquema de parámetros y calculador pueden divergir.** El esquema sembrado de una fórmula y su calculador ya divergieron una vez (`PER_UOM`). Cotéjalos al tocar un calculador.
3. **IVA y retenciones.** El IVA es un porcentaje del servicio (`Service.VatPercent`, 0 = sin IVA) que aplica a todas sus tarifas; cada línea de factura guarda su tasa. Las retenciones (Retefuente, ReteICA y ReteIVA) son del tercero que paga, no del servicio: se configuran en su configuración de facturación, solo aplican a las facturas de almacenamiento y restan del saldo por cobrar, nunca se suman como IVA (F07, D3, D19 y D52 a D55).
4. **Un 403 de un rol operativo** suele venir de un servicio compartido que otro módulo importa (`app/features/weighbridge`, `app/features/entries`), no de una llamada directa del módulo.
5. **`all=true`.** `pageSize > 50` se recorta sin avisar.
6. **Pantallas retiradas.** Antes de mejorar una pantalla, comprueba que una ronda anterior no la retiró. Pasó con la creación manual de facturas: su pantalla, `BillingPreviewPanel.vue` y `GetStorageInvoiceDraft` se eliminaron, y `Wms.Tests/Api/BillingControllerSurfaceTests.cs` impide que vuelvan.
7. **Componente y padre.** Verifica el componente y también quién lo instancia: las props declaradas no dicen qué le pasa el padre.
8. **Carencias del modelo.** No conviertas una carencia del modelo de datos en una prohibición de negocio.
9. **Nombres engañosos.** `ServiceRecord.CargoManifestNumber` es la carta porte, no el manifiesto.
10. **EF y Ids del dominio.** Una entidad nueva que EF descubre por la navegación de un padre rastreado queda `Modified` y el guardado falla con `DbUpdateConcurrencyException`. Usa `Set.Add(...)` o `ValueGeneratedNever()`.
11. **Navegaciones sin `Include`.** Un DTO en memoria con `AsNoTracking` que lee una navegación sin `Include` revienta (varios casos con `UnitMeasure.Name`).
12. **Suite de integración y cola de báscula.** La suite comparte base y la cola de báscula corta en 100 camiones: libera los camiones que abra una prueba.
13. **Mayúsculas en `/Volumes/Dock`.** El volumen distingue mayúsculas: `app/features/Administration` y `administration` conviven.
