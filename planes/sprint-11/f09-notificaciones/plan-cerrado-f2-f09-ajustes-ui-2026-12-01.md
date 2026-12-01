# Plan cerrado — Fase 2 · F09 · Ajustes de UI de Notificaciones (revisión del usuario)

> **Fecha:** 1 de diciembre de 2026. **Estado:** Aprobado por el usuario el 2026-12-01 («Aprobar y lanzar»); fases AUI-BE y AUI-FE lanzadas ese día.
> **Origen:** la revisión del usuario de la maquetación de F09 (plan de F09 §8.5), el 2026-12-01: «Solo tengo un cambio, en el diseño de las notificaciones», con su mockup en el lienzo «WMS Bodegas · Análisis de color», página «Notificaciones», artboard «Notificaciones · rediseño» (`https://claude.ai/artifact/QwFB7Da3pdouCCAA95Abvi`). Administración › Notificaciones (P-TR-07) no cambia. Las respuestas del usuario a la ronda de este plan (2026-12-01) están en D1 a D4.
> **Base:** BE `f2/f09-notificaciones` `1999163` (BE-2) · FE `f2/f09-notificaciones` `e9d9803` (FE-2) · docs `main` `99af830`. Plan de F09: `planes/sprint-11/f09-notificaciones/plan-cerrado-f2-f09-notificaciones-2026-11-28.md` (`P09/`).
> **Partes:** AUI-BE (backend) y AUI-FE (maquetación), en paralelo, una por repo, en `f2/f09-notificaciones`; después, la revisión del usuario con la sesión simulada y, con su visto bueno, I-09. **Migraciones:** ninguna.
> **Rutas:** relativas a `code_workspace/`. Prefijos `B/`, `BA/`, `F/`, `FT/`, `D/` y `PI/` como en `P09/`.

**Cómo leer este plan.** Manda sobre `P09/` en lo que cambia (D22 y D7 de `P09/`, y las fichas C-F09-03 a C-F09-07); lo demás de `P09/` sigue igual. El ejecutor lee §1, §2 y su fase en §4.

---

## 1. Decisiones

### 1.1 Respuestas del usuario (2026-12-01)

| # | Decisión | Fuente |
| --- | --- | --- |
| D1 | **`/notifications` es una lista con panel de detalle con `AppListDetail`** (`F/components/app/AppListDetail.vue`, `DEC-088`), el mismo componente de Facturas y Pendientes (PI-32): carga más filas al bajar, se navega con ↑ ↓, la fila elegida va en `?id=` y bajo 1024 px se ve un panel a la vez. El pie es el del componente («Mostrando {n} de {N}»), no el paginador del mockup | Usuario: «AppListDetail (Recomendada)»; mockup |
| D2 | **El panel muestra lo que ya guarda la notificación**, sin datos sueltos por aviso: el nivel, el módulo, el título, la fecha y hora, el mensaje completo y una lista con «Tipo», «Módulo», «Recibida» y «Estado» («Leída» o «No leída»). Los 34 puntos que avisan no cambian | Usuario: «Lo que ya existe (Recomendada)» |
| D3 | **Filtros del mockup.** Búsqueda por texto (en el título y el mensaje), pestañas «Todas», «No leídas» y «Leídas» con su contador y chips por nivel («Todos los tipos», «Errores», «Advertencias», «Información») con su contador. Sale el filtro por módulo de la página (el backend lo conserva). Se suma «Marcar como no leída». Para eso, un ajuste corto del backend: filtro por nivel, contadores y desmarcar (§2). «Acción requerida» cuenta como Advertencia y «Éxito» como Información | Usuario: «Sí, como el mockup (Recomendada)» |
| D4 | **Sin botón de «Preferencias de notificación»**: no hay preferencias por usuario; quién recibe cada aviso lo elige el Admin en Administración › Notificaciones (AF-133; PI-09) | Usuario: «Se quita (Recomendada)» |

### 1.2 Resueltas sin preguntar (`DEC-002`; el mockup manda, PI-31)

| # | Decisión | Fuente |
| --- | --- | --- |
| D5 | **Pestaña por omisión: «Todas»**, primera de las tres, como el mockup (reemplaza «No leídas» por omisión de `P09/` D22). Van en la barra de la tarjeta, a la izquierda (slot `toolbar`, PI-02), con su contador en un `Badge`, como Facturas; en `?estado=no-leidas|leidas` (la de omisión no se escribe) | Mockup; PI-02, PI-32 |
| D6 | **Barra y franja de filtros.** A la derecha de la barra (`toolbarEnd`), «Marcar todas como leídas» (`secondary`, `outlined`, deshabilitado sin no leídas). En la franja de filtros (slot `filters`), la búsqueda de una línea «Buscar por texto, placa o usuario…» (con espera, `watchDebounced`) y, con el rótulo «TIPO», los cuatro chips de una sola elección como los dibuja el mockup: botón redondeado con su punto de color, su rótulo y su contador, el elegido relleno (`aria-pressed`). No es `AppFilterChip` (ese abre un menú): el mockup los quiere a la vista. Sin «Exportar» | Mockup; PI-02, PI-09, PI-31 |
| D7 | **La fila** (slot `item`): a la izquierda el icono del nivel en su recuadro de color; al centro el título (en negrita si no está leída) con la etiqueta del nivel, el mensaje en una línea con puntos suspensivos y debajo el módulo (el rótulo de `P09/` §1.2.1; «—» sin tipo); a la derecha la hora (si es de hoy) o el día y el mes, y el punto azul si no está leída. **Grupos por fecha:** la primera fila de cada grupo lleva encima la franja «HOY», «AYER» o «{MES} {AÑO}» en versales; sin el conteo del grupo, porque la lista carga por partes. Colores de nivel con los tonos de la app (Error rojo, Advertencia ámbar, Información azul), claro y oscuro | Mockup; PI-05, PI-07, PI-31 |
| D8 | **Elegir una fila la marca como leída** (C-F09-05), como el mockup; los contadores y la campana se refrescan. Elegir es la interacción de la lista con panel (`role="listbox"`), no un clic que dispara otra acción; la fila no tiene más acciones (sale «Marcar como leída» de la fila) | Mockup; `DEC-088` |
| D9 | **El panel** (slot `panel`, encabezado pegado arriba): el icono del nivel, su etiqueta y el módulo; el título (`h2`); «{fecha} · {hora}»; el mensaje completo; la lista `dt`/`dd` de D2 («Tipo» con el nombre del tipo de `P09/` §1.2, «—» sin tipo); y el botón «Marcar como no leída» (o «Marcar como leída», si se desmarcó), al pie del panel como el mockup. Sin otras acciones (el mockup no dibuja ninguna) | Mockup; D2 |
| D10 | **Fuera de alcance:** el encabezado, el menú lateral y la paleta (marino y ámbar) del mockup son del trabajo de color del mismo lienzo, no de F09: `/notifications` usa el marco y los tokens que tenga la app | Pedido del usuario («solo tengo un cambio, en el diseño de las notificaciones») |

---

## 2. Contrato (cambia sobre `P09/` §2)

| ID | Ruta | Cambio | Política |
| --- | --- | --- | --- |
| C-F09-03 | `GET user/{id}/notifications` | **Modificado:** filtro nuevo `severity` (`Error`, `Warning`, `Info`; uno o varios separados por coma, D3: `Warning` incluye `ActionRequired` y `Info` incluye `Success`); cada fila suma `typeName` (el nombre del tipo, nulo sin tipo). `title` sigue buscando en el título y el mensaje; `module`, el orden y la paginación no cambian. Error nuevo: 400 «El valor «{valor}» no es válido para severity.» | `ActiveUser` (el propio) |
| C-F09-08 | `GET user/{id}/notifications/counts` | **Nuevo.** Parámetros: `title` (la búsqueda) e `isRead` (la pestaña). Respuesta: `{ "data": { "all": 42, "unread": 7, "read": 35, "severity": { "Error": 3, "Warning": 10, "Info": 29 } } }`: `all`, `unread` y `read` con `title` (sin `isRead` ni nivel); `severity` con `title` e `isRead`. Errores: 400 «El Id del usuario no es valido»; 403 con el Id de otro usuario | `ActiveUser` (el propio) |
| C-F09-09 | `POST user/{userId}/notifications/{notificationId}/unread` | **Nuevo.** Desmarca la notificación (`IsRead = false`, `UpdatedAt`). 204. Errores como C-F09-05: 400 «El Id del usuario no es valido.», 400 «El Id de la notificacion no es valido.», 404 «La notificacion no existe.»; 403 con el Id de otro usuario | `ActiveUser` (el propio) |
| C-F09-04 | `GET user/{id}/notifications/unread-count` | Sin cambios: lo sigue usando la campana | `ActiveUser` |

**Regla pura** `NotificationSeverity.Of(NotificationLevel)` (`BA/Users/Common/NotificationSeverity.cs`): `Error` → `Error`; `Warning` y `ActionRequired` → `Warning`; `Info` y `Success` → `Info`. La usan el filtro y los contadores (como `IN` de niveles en SQL, no en memoria).

**Esquemas** (`F/features/users/contracts/notification.ts`, se suman a los de `P09/` §2.3):

```ts
export const notificationSeveritySchema = z.enum(["Error", "Warning", "Info"]);
export type NotificationSeverity = z.infer<typeof notificationSeveritySchema>;

// notificationSchema suma:
//   typeName: z.string().nullable(),
// notificationListQuerySchema suma:
//   severity: z.array(notificationSeveritySchema).min(1).optional(),   // se envía separado por coma

export const notificationCountsQuerySchema = z.object({
  title: z.string().trim().min(1).optional(),
  isRead: z.boolean().optional(),
});
export const notificationCountsSchema = z.object({
  all: z.int().min(0),
  unread: z.int().min(0),
  read: z.int().min(0),
  severity: z.object({ Error: z.int().min(0), Warning: z.int().min(0), Info: z.int().min(0) }),
});
export const notificationCountsResponseSchema = dataSchema(notificationCountsSchema);
export type NotificationCounts = z.infer<typeof notificationCountsSchema>;

/** D3 — Nivel de la notificación → grupo de los chips. */
export const SEVERITY_OF_LEVEL: Record<NotificationLevel, NotificationSeverity> = {
  Error: "Error", Warning: "Warning", ActionRequired: "Warning", Info: "Info", Success: "Info",
};
```

---

## 3. Casos QA

| ID | Origen | Precondición | Pasos | Resultado esperado | Verificación |
| --- | --- | --- | --- | --- | --- |
| QA2-F09AU-001 | D3; C-F09-03 | Usuario con avisos de los cinco niveles | C-F09-03 con `severity=Warning`; con `severity=Error,Info`; con `severity=Foo` | Warning trae también los de Acción requerida; el segundo, Error, Info y Éxito; 400 con el mensaje de la ficha. Cada fila con `typeName` (nulo sin tipo) | API (AUI-BE) |
| QA2-F09AU-002 | D3; C-F09-08 | Lo de 001, con leídas y no leídas | C-F09-08 sin parámetros; con `title`; con `isRead=false`; con el Id de otro usuario | Los cinco conteos cuadran con C-F09-03 con los mismos filtros; 403 | API (AUI-BE) |
| QA2-F09AU-003 | D3; C-F09-09 | Una notificación leída | C-F09-09; C-F09-04; con un Id inexistente; con el Id de otro usuario | 204 y vuelve a no leída (el contador sube); 404 «La notificacion no existe.»; 403 | API (AUI-BE) |
| QA2-F09AU-004 | D1, D5, D6 | Sesión simulada, `?roles=Admin` | Abrir `/notifications` | Lista con panel: pestañas Todas (elegida), No leídas y Leídas con contadores a la izquierda de la barra; «Marcar todas como leídas» a la derecha; búsqueda y chips «TIPO» con contadores en la franja; sin «Preferencias» ni «Exportar»; sin tarjeta de título | Pantalla (AUI-FE) |
| QA2-F09AU-005 | D7, D8 | Lo de 004 | Recorrer la lista con ↑ ↓; elegir una no leída | Grupos «HOY», «AYER» y por mes; fila con icono, título, etiqueta de nivel, mensaje, módulo, hora y punto azul; al elegirla pasa a leída, bajan el contador de «No leídas» y el de su chip, y el detalle va en `?id=` | Pantalla (AUI-FE) |
| QA2-F09AU-006 | D2, D9 | Lo de 005 | Ver el panel; «Marcar como no leída»; un aviso sin tipo | Panel con nivel, módulo, título, fecha y hora, mensaje y Tipo, Módulo, Recibida y Estado; al desmarcar vuelve el punto azul y suben los contadores; sin tipo, «—» | Pantalla (AUI-FE) |
| QA2-F09AU-007 | D3, D6 | Lo de 004 | Buscar «ABC123»; elegir el chip «Errores»; cambiar de pestaña | La lista y los contadores siguen la búsqueda; el chip filtra por nivel y los contadores de los chips siguen la pestaña | Pantalla (AUI-FE) |
| QA2-F09AU-008 | D1 | Ventana de 900 px | Abrir `/notifications` y elegir una fila | Un panel a la vez, con «Volver» en el detalle | Pantalla (AUI-FE) |
| QA2-F09AU-009 | `PI/` §3 | — | La lista de revisión en `/notifications`, en tema claro y oscuro | Cada punto con «cumple», «no aplica» o la Dn (D1, D6 y D8 son las excepciones a PI-03, PI-08 y PI-13 que aprueba este plan, como `DEC-088` en Facturación) | Pantalla (AUI-FE) |

En I-09 (1), los casos de `P09/` §6.2 sobre `/notifications` (QA2-F09-036 a 039) se pasan con esta forma: pestaña por omisión «Todas», búsqueda y chips en lugar de los filtros por columna, y elegir la fila en lugar de «Marcar como leída» en la fila.

---

## 4. Fases

| Fase | Repo | Contenido | Criterio de salida | Estado |
| --- | --- | --- | --- | --- |
| AUI-BE | BE `f2/f09-notificaciones` | `NotificationSeverity` (regla pura y su prueba), `severity` y `typeName` en C-F09-03, C-F09-08 y C-F09-09, con una prueba de integración por endpoint | QA2-F09AU-001 a 003 en PASA por API; compuertas de `PM/` §6.1 (sin migración; `has-pending-model-changes` limpio) | Hecha el 2026-12-01 (BE `a86f1ff`, sobre BE-2 `1999163`; `develop` y `fase-2` sin cambios): `NotificationSeverity` (`BA/Users/Common/NotificationSeverity.cs`: `Of`, `LevelsOf` y `ParseLevels`, con el grupo como el enum `NotificationSeverityGroup`) y sus 14 pruebas en `NotificationSeverityTests`; `severity` y `typeName` en C-F09-03; C-F09-08 (`GetNotificationCounts`) y C-F09-09 (`MarkAsUnreadNotification`, `Notification.MarkAsUnread()`), con la misma comprobación del Id del token. La lista y los contadores comparten los filtros (`NotificationQueryFilters`: pestaña, texto y niveles como `IN` en SQL), así que los conteos cuadran con la lista. El backend no tiene el nivel «Éxito» (`NotificationLevel`: `Info`, `Warning`, `Error` y `ActionRequired`; `Success` solo está en el contrato del frontend), así que `Info` cubre solo `Info` y `severity=ActionRequired` es un 400. Sin migración: `has-pending-model-changes` limpio. QA2-F09AU-001 a 003 en PASA por API (tres pruebas nuevas en `UserNotificationsListTests`). Compuertas: `dotnet build` 0 errores; `Wms.Tests` 3300 → 3314 y `Wms.IntegrationTests` 1149 → 1152, en verde. Para I-09: el contenido de `ReceiveNotification` (`NotificationOrchestrator.MapToDto`) lleva `typeName` nulo, porque esta fase no tocó el orquestador; la campana no lo usa |
| AUI-FE | FE `f2/f09-notificaciones` | Contratos de §2, la fuente simulada (filtro por nivel, contadores y desmarcar con las reglas de §2) y `/notifications` reescrita con `AppListDetail` (D1, D5 a D9) | QA2-F09AU-004 a 009 en PASA con la sesión simulada; compuertas de `PM/` §6.2; captura y la lista de `PI/` §3 | Hecha el 2026-12-01 (FE `6509d8c`, sobre FE-2 `e9d9803`; `develop` y `fase-2` sin cambios): `/notifications` con `AppListDetail` y `layoutFit` (D1 a D9); contratos de §2, fuente simulada con `severity`, C-F09-08 y C-F09-09, y datos de los cinco niveles con fechas relativas a hoy (siempre hay de hoy, de ayer y de meses anteriores). `AppListDetail` suma `groupBy` (la franja del grupo) y `useInfiniteList`, `enabled`, sin cambiar Facturación. Por R1, la guardia `layout-fit.spec.ts` (D50 de F08) suma `/notifications` (`DEC-002`). Elegir con clic o ↑ ↓ marca como leída; la fila que la lista elige sola al volver a leerla (D51 de F08) no se marca. QA2-F09AU-004 a 009 en PASA con la sesión simulada (`?roles=Admin` y `?roles=ForeignTrade`, claro y oscuro, 1440 y 900 px), sin llamadas al API; lista de `PI/` §3 sin excepciones nuevas fuera de las de QA2-F09AU-009. Compuertas: `yarn build` 0; `yarn test` 1256 → 1264 (204 archivos), en verde; `yarn lint` 284 → 284 errores (432 → 432 avisos), ninguno en archivos tocados. Para I-09: la fuente http une `severity` con coma; `notificationKeys.lists` se marca vieja sin volver a leerse al marcar una (R2) |
| Revisión | — | El usuario revisa `/notifications` con la sesión simulada (`?roles=Admin` y `?roles=ForeignTrade`) | Visto bueno | Visto bueno del usuario el 2026-12-01 («Aprobado»): sigue I-09 |

- **AUI-BE:** archivos `BA/Users/Queries/GetNotifications/` (consulta, handler y `NotificationDto` con `TypeName`, por la navegación `Notification.Type` que BE-1 ya usa para el módulo: `GetNotificationsHandler.cs:45`, `:60`), `BA/Users/Queries/GetNotificationCounts/` (nuevo), `BA/Users/Commands/MarkAsUnreadNotification/` (nuevo), `B/Wms.Domain/Entities/Users/Notification.cs` (`MarkAsUnread()`), `B/Wms.Api/Controllers/v1/UserController.cs` (las dos rutas nuevas, con la misma comprobación del Id del token). Pruebas: `NotificationSeverityTests` (`Wms.Tests`) y casos nuevos en `Wms.IntegrationTests/Notifications/UserNotificationsListTests.cs`. Mensaje de commit: `feat(notificaciones): filtro por nivel, contadores y desmarcar en las notificaciones del usuario (DEC-080, F09)`.
- **AUI-FE:** archivos `F/features/users/contracts/notification.ts`, `services/notification.source.ts`, `mocks/notification.mock.ts`, `mocks/data/notification.ts` (que siga habiendo de los cinco niveles, de hoy, de ayer y de meses anteriores, y uno sin tipo), `composables/notification.queries.ts`, `F/pages/notifications/index.vue` y sus pruebas (`FT/unit/users/notification-mocks.spec.ts`, `FT/components/users/NotificationsPage.spec.ts`). La campana no se toca (I-09). Mensaje: `feat(notificaciones): Notificaciones como lista con panel, búsqueda y chips por nivel, como el mockup del usuario (DEC-080, F09)`.
- Cada fase: commit y push de su rama, su estado aquí y en la matriz, y el reporte.

---

## 5. Riesgos

| # | Riesgo | Mitigación |
| --- | --- | --- |
| R1 | `AppListDetail` se pensó para Facturación (altura de página, `layoutFit`) | Se usa tal cual (PI-32); si necesita una prop, se agrega sin cambiar a Facturas y se prueba |
| R2 | Marcar como leída al elegir cambia el contador mientras el usuario recorre la lista | La fila elegida no sale de la lista en «Todas»; en «No leídas», la lista conserva la fila hasta la relectura, como Facturas (D51 de su ronda 2) |
| R3 | Los contadores de los chips y las pestañas dependen de filtros distintos | La regla está en la ficha C-F09-08 y la prueba QA2-F09AU-002 |
