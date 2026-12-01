# Plan cerrado — Fase 2 · F09 Notificaciones configurables

> **Fecha:** 28 de noviembre de 2026. **Estado:** Aprobado por el usuario el 2026-11-28 («Apruebo», a la pregunta de aprobarlo con los cambios al hub de §10.1), con las respuestas de su ronda en D1 a D8. Los cambios al hub de §10.1 los aplicó I-09 (2) el 2026-12-01. **Ejecutado:** F09 integrada en `fase-2` el 2026-12-01 (BE `8673713`, FE `c3b65db`; §13.4). Revisado contra `fase-2` el 2026-12-01, con F07 y F08 integradas (§14): I-08 está fusionada y F09 se lanza ya (§11).
> **Origen:**
> - `DEC-080` y el análisis funcional `levantamiento-2026-11/fase_2-analisis-funcional-2026-11-19.md` (§3.4 completo; §3.1 y §3.3; AF-133, AF-57, AF-127 y AF-128), con el wireframe `fase_2-mockups/transversales.html` (P-TR-07; P-TR-02 y P-TR-03 como patrón);
> - el plan maestro `planes/sprint-11/plan-maestro-implementacion-fase-2-2026-11-20.md` (M1 a M25, `DEC-081`), en especial M5, M23, §2 (fila de F09 y la de los avisos de §2.2), §3.4, §7.2 y R9;
> - `DEC-070` y el plan de P0 (`planes/sprint-11/plan-cerrado-correos-notificacion-por-rol-2026-11-05.md`, N1 a N12), ya en `develop` y en `fase-2`;
> - AF dueña (1, plan maestro §3.1): AF-133;
> - los avisos de cada feature: F01 D27, D30, D37, D38, D42 y D45; F03 D36; F04 D35 y D36; F05 D17 y D19; F06 D34; F07 D22 y D34 (sin avisos nuevos; retira `AgreementActivationService`); F08 §1.9 y D22 (sin avisos nuevos; cambia el texto de uno) y D56 de su ronda 2 de ajustes (`planes/sprint-11/f08-operacion-facturas/plan-cerrado-f2-f08-ajustes-ronda-2-2026-12-01.md`: el recálculo solo en Borrador, con un título más en el mismo aviso);
> - `contexto/patrones-de-interfaz.md` (PI-01 a PI-32) y `contexto/convenciones-tecnicas.md` §3, §4, §6 y §10;
> - las respuestas del usuario a la ronda de preguntas de este plan (2026-11-28), en D1 a D8.
>
> **Base:** BE `fase-2` `3614e26` · FE `fase-2` `cadd56d` · docs `main` `b64f7a9`, con F07 y F08 integradas (revisión del 2026-12-01, §14; la primera versión se escribió sobre BE `99458e6` y FE `2419856`, con F07 y F08 sin ejecutar). Rama: `f2/f09-notificaciones` en BE y FE, que sale de `fase-2`, con lo que haya en `fase-2` al empezar.
> **Partes:** 0 (contrato, §2) · 1 (backend, dos fases) · 2 (maquetación, dos fases y la revisión del usuario) · 3 (I-09 en dos fases, §13). **Migraciones:** `AddNotificationTypes` (BE-1); BE-2 no lleva.
> **Rutas:** relativas a `code_workspace/`. Prefijos: `B/` = `Backend/wms-api/`; `BA/` = `Backend/wms-api/Wms.Application/`; `F/` = `Frontend/wms/app/`; `FT/` = `Frontend/wms/test/`; `D/` = `docs/`; `A/` = el análisis; `PM/` = el plan maestro; `PI/` = `D/contexto/patrones-de-interfaz.md`; `P0/` = el plan de P0; `P01/` = `D/planes/sprint-11/f01-nucleo/plan-cerrado-f2-f01-nucleo-2026-11-21.md`; `P02/` = `D/planes/sprint-11/f02-base/plan-cerrado-f2-f02-base-2026-11-21.md`; `P04/` = `D/planes/sprint-11/f04-bodega/plan-cerrado-f2-f04-bodega-2026-11-25.md`; `P07/` = `D/planes/sprint-11/f07-tarifas-acuerdos/plan-cerrado-f2-f07-tarifas-acuerdos-2026-11-26.md`; `P08/` = `D/planes/sprint-11/f08-operacion-facturas/plan-cerrado-f2-f08-operacion-facturas-2026-11-28.md`; `PST/` = `D/planes/sprint-11/plan-cerrado-f2-paginas-sin-tarjeta-titulo-2026-11-24.md`.

**Cómo leer este plan.** El ejecutor de cada parte lee §0, §1, §2.1 (índice) y la sección de su fase en §8 (o §13 en la parte 3). Cada fase nombra sus decisiones, sus endpoints (con la ficha de §2.2 y el esquema de §2.3 que le tocan), sus archivos (§3) y sus casos QA (§6). El catálogo de tipos (§1.2) lo leen BE-1 (la semilla), BE-2 (los puntos que avisan) y FE-1 (los datos simulados). El resto se lee solo cuando la fase lo cita. Las líneas citadas son de la base (`3614e26` y `cadd56d`).

---

## 0. Instrucciones para el ejecutor

1. **Lecturas mínimas:** `D/README.md`, el `AGENTS.md` de tu repo (su sección «Eficiencia de contexto y cierres por fase» rige tu trabajo), `D/procesos/flujo-de-trabajo-agentes.md`, `PM/` §1.2, §5 y §6, y de este plan §0, §1, §2.1 y tu fase. El backend lee además `D/contexto/convenciones-tecnicas.md` §4, §6 y §10, y `DEC-070` en `D/contexto/decisiones.md`. El frontend lee `D/contexto/convenciones-tecnicas.md` §3 y `PI/` completo.
2. **Rama y git** (`PM/` §5.3): la rama sale de `fase-2`, que ya tiene I-08 (2026-12-01). `git fetch`; si `develop` avanzó, fusiona `develop` en `fase-2`; crea `f2/f09-notificaciones` desde `fase-2` (o retómala si ya existe) y trabaja ahí. Al cerrar cada fase: commit con el mensaje de §12 y push de la rama. Sin `push --force`. La fusión en `fase-2` la hace I-09, en los dos repos a la vez. El backend de F09 corre sin otra feature en curso en ese repo (`PM/` R9).
3. **Antes de empezar, confirma con `grep` las líneas citadas y vuelve a correr el inventario de §1.3.** En la base, el inventario da 34 llamadas en 25 archivos, todas en §1.2 (revisión del 2026-12-01, §14); `fase-2` puede haber avanzado desde entonces (una corrección traída de `develop`, otro plan). Cada llamada del inventario debe estar en la tabla de §1.2 o en la lista de §1.2.2. Si aparece una llamada que no está, una que cambió de rol o de canal, o falta una que el plan da por existente, **detente y pregunta con todas las dudas en un solo mensaje**: ningún punto queda sin tipo.
4. **Una fase por turno** (`PM/` §6): cierra la fase con sus compuertas, el commit, el push y el estado en §8 y en la matriz, y te detienes con el reporte.
5. **Migraciones:** solo con `dotnet ef … --project Wms.Infrastructure --startup-project Wms.Api` y solo contra la base local (`DEC-004`, M6), con el nombre y el contenido de §4. Antes de generarla, trae lo último de `fase-2`. Nunca edites a mano `Migrations/*`, los `*.Designer.cs` ni el snapshot. Las bases locales se recrean (`DEC-006`): la migración no le pone tipo a las notificaciones que ya existen.
6. **Contrato:** §2 es la única fuente del frontend para F09 (`PM/` R3). Cada endpoint nuevo o modificado de tu fase tiene al menos una prueba de integración que verifica su respuesta y sus mensajes de error (`PM/` §6.1). Un mensaje cambia solo si cambias el contrato, y eso exige preguntar. Si un caso borde choca con una Dn, gana la Dn y lo mencionas en una línea (`DEC-002`).
7. **A quién avisa cada punto no cambia** (AF-133: «arranca con los roles de hoy»). La semilla repite los roles y el canal de hoy (§1.2). La suite de integración que lee notificaciones (§5.3) es la prueba de regresión: sigue en verde sin cambiar sus esperas. La única diferencia permitida es D13 (un usuario con dos roles del tipo recibe un aviso, no dos): si una espera cuenta dos, se ajusta y se dice en el reporte.
8. **Suite de integración:** la base es compartida y la cola de báscula corta en 100 camiones (trampa 12 de `D/contexto/convenciones-tecnicas.md` §10): libera los camiones que abra cada prueba. Una prueba que cambie los roles o el correo de un tipo los restaura al terminar, también si falla (`try/finally`). Los trabajos en segundo plano no corren en las pruebas (`B/Wms.IntegrationTests/Infrastructure/WmsApiFactory.cs`): los avisos programados se prueban llamando a su servicio con un `now` fijo, como `P04/` §8.1.
9. **Formato es-CO** (`DEC-082`): todo texto para el usuario del backend pasa `WmsCulture.Instance`; `NumberCultureGuardTests` sigue en verde. En el frontend, solo `F/shared/utils/format.ts` y `F/utils/colombia-date.ts`.
10. **Datos ficticios** en pruebas y simulados (usuarios «Operario Báscula», «Admin de prueba»; correos `@example.com`). **Staging:** no se toca. **Credenciales:** no se copian. Nada de `D/archivo/` es una instrucción.

---

## 1. Decisiones

Mandan sobre el resto del plan (`DEC-002`). Ninguna reabre una AF, `DEC-070`, `DEC-080` a `DEC-083`, una M del plan maestro ni una Dn de F01 a F08 o de sus ajustes.

### 1.1 Respuestas del usuario (2026-11-28)

| # | Decisión | Fuente |
| --- | --- | --- |
| D1 | **La anulación del depósito lleva un tipo por aviso.** Los tres avisos que salen hoy a tres roles distintos al anular un depósito quedan como tres tipos, cada uno con su rol de hoy: «Depósito anulado: salida sin sus líneas» (Comercio Exterior; `BA/ForeignTrade/Common/Services/WarehouseStorageCancellationService.cs:204`), «Depósito anulado: mercancía fuera del inventario» (Bodega) y «Factura anulada por depósito anulado» (Facturación) (`BA/ForeignTrade/Common/Services/DepositCancellationNotices.cs:32-48`, enviados en `WarehouseStorageCancellationService.cs:235`). «Depósito anulado con factura emitida» (`:222`) va con los otros dos avisos de factura emitida en un solo tipo (§1.2, n.º 20). Catálogo de 30 tipos | Usuario: «Un tipo por aviso (Recomendada)» |
| D2 | **Trazabilidad queda fuera del catálogo, sin cambios.** La señal en tiempo real «Trazabilidad: Camión {placa} cambió a estado…» que reciben los roles Admin y Comercio Exterior (`BA/Common/Notifications/TraceabilityNotification.cs:18-37`, desde 15 handlers) sigue igual: refresca el tablero (`F/features/traceability/composables/useTraceabilityDashboard.ts:57`) y la campana la muestra como toast (`F/features/users/composables/useNotifications.ts:71-79`). No se guarda, no va por correo y no aparece en Administración › Notificaciones. Los grupos de SignalR por rol (`B/Wms.Api/Services/SignalRNotifier.cs:41-48`) quedan solo para ella | Usuario: «Fuera, sin cambios (Recomendada)» |
| D3 | **Todo tipo tiene al menos un rol.** C-F09-02 rechaza un tipo sin roles con 400 «{tipo}: elija al menos un rol.» y la pantalla marca la fila sin enviar. Ningún aviso se pierde en silencio; para callar uno ruidoso, el Admin lo deja solo en Admin. La regla vale también para los críticos («Atraso de Bodega», «Factura próxima a vencer», «Lo cargado difiere de la guía», «Falló el respaldo») | Usuario: «Mínimo un rol (Recomendada)» |
| D4 | **Modelo: tabla y enum de códigos.** Tablas `notification_types` (nombre, evento, módulo, correo; auditada) y `notification_type_roles` (tipo y rol), sembradas con los roles y el canal de hoy; enum `NotificationTypeCode` en el dominio. El orquestador queda con un solo método, `NotifyAsync(tipo, aviso)`: lee los roles y el correo del tipo al enviar, junta los usuarios activos de esos roles sin repetir (D13), con el respaldo de `DEC-070`, y guarda el tipo en la notificación (D18). Sale `NotifyRoleAsync`: el compilador exige un tipo en cada punto (D10 a D12) | Usuario: «Tabla y enum de códigos (Recomendada)»; `B/Wms.Api/Services/NotificationOrchestrator.cs:79-135` |
| D5 | **P-TR-07 guarda en bloque, como Umbrales de alertas.** El Admin edita varias filas; «Guardar» envía las cambiadas en `PUT administration/notification-types` (C-F09-02) y «Descartar cambios» vuelve a lo guardado, como `F/pages/admin/alert-thresholds/index.vue:80-113` (C-F04-02). Los dos botones van a la derecha de la barra de la tabla (PI-02) | Usuario: «En bloque, como Umbrales (Recomendada)»; `transversales.html:124-138` |
| D6 | **Nombres.** La página del Admin es `/admin/notifications` (ítem «Notificaciones» de Administración, AF-128; `P02/` D1); sus endpoints, `administration/notification-types`; los contratos, `F/features/administration/contracts/notification-type.ts` y `F/features/users/contracts/notification.ts`. La página del usuario sigue en `/notifications` | Usuario: «/admin/notifications (Recomendada)» |
| D7 | **`/notifications` con columna «Módulo».** Pestañas «No leídas» (con su contador), «Leídas» y «Todas»; columnas «Notificación» (título y mensaje), «Módulo» y «Fecha», con filtro en cada una; la más nueva primero, también en la campana (D19); «Marcar como leída» de solo icono y «Marcar todas como leídas» en la barra. La notificación guarda su tipo para saber su módulo (D18). El contador solo en «No leídas», como `P08/` D28: contar las leídas no le dice nada al usuario | Usuario: «Con columna Módulo (Recomendada)»; `F/pages/notifications/index.vue:94-131`; `B/Wms.Application/Users/Queries/GetNotifications/GetNotificationsHandler.cs:35` |
| D8 | **Dos fases de backend y dos de maquetación** (§8). BE-1: tipos, semilla y migración, endpoints de Administración, lectura de `/notifications` y el orquestador nuevo. BE-2: los 34 puntos pasan a su tipo, salen los roles fijos y `NotifyRoleAsync`, casos QA por módulo. FE-1: P-TR-07. FE-2: `/notifications`. Después, la revisión del usuario con la sesión simulada (§8.5) e I-09 en dos fases (§13) | Usuario: «2 de backend y 2 de maquetación (Recomendada)» |

### 1.2 Catálogo de tipos (M23, AF-133)

**Un tipo por evento de negocio; los puntos que avisan lo mismo comparten tipo** (M23). La tabla es la semilla de `AddNotificationTypes` (§4) y la fuente de los datos simulados de FE-1: código (`NotificationTypeCode`, en el orden de la tabla), nombre (el rótulo de la fila en P-TR-07; los del wireframe donde los da), módulo (`NotificationModule`), cuándo se envía (el texto `event` de la semilla, tal cual), y los roles y el correo de hoy. El título de cada notificación no cambia: lo sigue poniendo cada punto, como hoy. «Puntos» son las llamadas al orquestador en la base, con el flujo que las dispara entre paréntesis.

| N.º | Código | Nombre | Módulo | Cuándo se envía (`event`) | Roles (semilla) | Correo (semilla) | Puntos (base) |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | `WeightModified` | Modificación de peso o repesaje | Báscula | Báscula cambia un peso del ciclo o corrige con motivo el ingreso de un camión ya pesado | Admin | Sí | `BA/Weighbridge/Commands/ModifyFirstWeight/ModifyFirstWeightHandler.cs:88`; `BA/Weighbridge/Commands/ModifySecondWeight/ModifySecondWeightHandler.cs:112`; `BA/Weighbridge/Commands/UpdateServiceRecord/UpdateServiceRecordCommandHandler.cs:297`; `BA/Weighbridge/Common/Services/EntryCorrectionService.cs:1045` (`P01/` D30) |
| 2 | `WeighingDateModified` | Modificación de fecha de pesaje | Báscula | Báscula cambia la fecha de un pesaje | Admin | Sí | `BA/Weighbridge/Commands/ModifyWeighingDate/ModifyWeighingDateHandler.cs:86` |
| 3 | `WeighingVoided` | Pesaje anulado | Báscula | Báscula anula el pesaje o el ingreso de un camión de un depósito | Comercio Exterior | No | `BA/Weighbridge/Common/Services/WeighbridgeEntryVoider.cs:195` (`VoidEntryCommandHandler.cs:74`, `VoidWeighingCommandHandler.cs:132`) |
| 4 | `WarehouseDelay` | Atraso de Bodega (amarillo y rojo) | Bodega | Un reloj de recepción, cargue o salida de patio cruza su umbral amarillo o rojo | Comercio Exterior, Bodega | Sí | `BA/Warehouse/Alerts/WarehouseDelayAlertService.cs:159` (roles fijos en `:31`; trabajo de cada minuto, `P04/` D35 y D36) |
| 5 | `DirectReceptionWithoutWeighbridge` | Recepción directa sin báscula | Bodega | Bodega registra una recepción directa de inspección sin pesaje | Admin | Sí | `BA/Warehouse/Commands/Reception/CreateReceptionWithoutWeighbridgeCommandHandler.cs:347` |
| 6 | `ReceptionDifference` | Diferencia entre lo declarado y lo contado | Bodega | Bodega cuenta distinto de lo declarado, o Comercio Exterior corrige la cantidad frente a lo contado | Comercio Exterior | No | `BA/Warehouse/Commands/Reception/ReceptionDeclaredDifference.cs:171`, con sus dos títulos (`:128`, `:137`) (`CreateReceptionCommandHandler.cs:256`, `CreateReceptionWithoutWeighbridgeCommandHandler.cs:242`, `BA/ForeignTrade/Common/Services/DepositProductEditing.cs:137`) |
| 7 | `WarehouseNovelty` | Novedad en mercancía | Bodega | Se registra o se edita una novedad de bodega | Comercio Exterior | No | `BA/Warehouse/Novelties/Common/WarehouseNoveltyService.cs:53` (`CreateNoveltyCommandHandler.cs:39`, `UpdateNoveltyCommandHandler.cs:33`) |
| 8 | `DepositCancelledStockRemoved` | Depósito anulado: mercancía fuera del inventario | Bodega | Al anular un depósito con mercancía, esta sale del inventario | Bodega | No | `BA/ForeignTrade/Common/Services/WarehouseStorageCancellationService.cs:235` (`DepositCancellationNotices.cs:32`) (D1) |
| 9 | `ImportDepositCreated` | Nuevo depósito de importación | Comercio Exterior | Báscula crea un depósito de importación al registrar o corregir una entrada | Comercio Exterior | No | `BA/Weighbridge/Commands/Storage/Initiate/InitiateStorageWeighingHandler.cs:495`; `BA/Weighbridge/Common/Services/EntryCorrectionService.cs:1025` |
| 10 | `ProductCreatedByWeighbridge` | Producto creado desde Báscula | Comercio Exterior | Báscula crea un producto del catálogo para la línea de un depósito | Comercio Exterior | No | `BA/Weighbridge/Commands/Storage/Initiate/InitiateStorageWeighingHandler.cs:628` |
| 11 | `LateTruck` | Camión tardío en depósito confirmado | Comercio Exterior | Entra un camión a un depósito ya confirmado | Comercio Exterior | Sí | `BA/Billing/Common/Services/StorageRecalculationTrigger.cs:125` (`HandleLateTruckAsync`, desde `InitiateStorageWeighingHandler.cs:519` y `EntryCorrectionService.cs:1011`; `P01/` D27, D45) |
| 12 | `ExitTransportChanged` | Cambio de conductor o placa en salida con guía | Comercio Exterior | Báscula pesa una salida con guía con otro conductor o placa | Comercio Exterior | Sí | `BA/Weighbridge/Common/Services/ExitTransportChangeNotice.cs:27` (`InitiateOutputWeighingHandler.cs:205`, `UpdateServiceRecordCommandHandler.cs:173`; `P01/` D37, D45) |
| 13 | `LoadedDiffersFromGuide` | Lo cargado difiere de la guía | Comercio Exterior | El cargue de Bodega no coincide con la guía de la salida | Comercio Exterior | Sí | `BA/Exits/Commands/RegisterExitLoadingCommand.cs:161` (`P01/` D38, D45) |
| 14 | `DepositDenationalized` | Depósito sin nacionalizar | Comercio Exterior | Se retira el levante que nacionalizaba un depósito | Comercio Exterior | No | `BA/ForeignTrade/Commands/WithdrawImportRelease/WithdrawImportReleaseCommandHandler.cs:125` |
| 15 | `AbandonmentWindow` | Depósitos en ventana de abandono | Comercio Exterior | Cada día a las 07:00, si hay depósitos próximos al abandono o abandonados | Comercio Exterior | No | `BA/ForeignTrade/Jobs/AbandonmentAlertService.cs:62` (trabajo diario) |
| 16 | `PackingListProductsCreated` | Productos creados desde lista de empaque | Comercio Exterior | Una lista de empaque importada crea productos en el catálogo | Comercio Exterior | No | `BA/ForeignTrade/PackingLists/Commands/ImportPackingList/ImportPackingListCommandHandler.cs:129` |
| 17 | `DepositValidationDiscrepancy` | Discrepancia en validación de depósito | Comercio Exterior | La validación de un depósito de importación contra su plantilla encuentra diferencias | Admin | Sí | `BA/ForeignTrade/Commands/ValidateDeposit/ValidateDepositCommandHandler.cs:84` (`POST foreign-trade/imports/{id}/validate`, `B/Wms.Api/Controllers/v1/ForeignTradeController.cs:134`; hoy ninguna pantalla lo llama) |
| 18 | `DepositCancelledExitLines` | Depósito anulado: salida sin sus líneas | Comercio Exterior | Al anular un depósito, una salida pierde las líneas de ese depósito | Comercio Exterior | No | `BA/ForeignTrade/Common/Services/WarehouseStorageCancellationService.cs:204` (D1) |
| 19 | `DepositCancelledInvoiceCancelled` | Factura anulada por depósito anulado | Facturación | Al anular un depósito, el WMS anula su factura de almacenamiento | Facturación | No | `BA/ForeignTrade/Common/Services/WarehouseStorageCancellationService.cs:235` (`DepositCancellationNotices.cs:44`) (D1) |
| 20 | `InvoiceToReviewAfterVoid` | Factura emitida por revisar tras una anulación | Facturación | Se anula una guía, un depósito o un pesaje que ya tenía una factura emitida | Facturación | No | `BA/Billing/Common/Services/InvoiceCancellationPolicy.cs:104`, con tres títulos (`BA/Exits/Commands/ReopenExitCommand.cs:77`, `WarehouseStorageCancellationService.cs:222`, `BA/Weighbridge/Commands/VoidWeighing/VoidWeighingCommandHandler.cs:137`) |
| 21 | `InvoiceCancelled` | Factura de almacenamiento anulada | Facturación | Facturación anula una factura de almacenamiento y sus períodos quedan por refacturar | Facturación | No | `BA/Billing/Commands/CancelInvoice/CancelInvoiceHandler.cs:70` |
| 22 | `StorageBillingFailed` | No se pudo facturar el almacenamiento | Facturación | Falla la facturación de almacenamiento de un depósito | Facturación | No | `BA/Billing/Common/Services/StorageBillingNotifier.cs:31` |
| 23 | `StorageBilledWithWarnings` | Factura de almacenamiento con advertencia | Facturación | La factura de almacenamiento sale con valor mínimo o con la tasa de cambio pendiente | Facturación | No | `BA/Billing/Common/Services/StorageBillingNotifier.cs:65` y `:265` (los dos desde `NotifyBillingWarningsAsync`, `:332`, que también llama `BA/ForeignTrade/Common/Services/DepositClassificationService.cs:105`, de F07; `P08/` D22 ya cambió el texto del segundo) |
| 24 | `StoragePeriodRenewed` | Almacenamiento renovado | Facturación | Un depósito abre un nuevo período de almacenamiento | Facturación | No | `BA/Billing/Common/Services/StorageBillingNotifier.cs:100` |
| 25 | `DepositEntryDateChanged` | Fecha de ingreso del depósito modificada | Facturación | Cambia la fecha de ingreso de un depósito que ya factura | Facturación | No | `BA/Billing/Common/Services/StorageBillingNotifier.cs:144` |
| 26 | `DepositChangeAffectsInvoice` | Cambio del depósito que afecta su factura | Facturación | Un depósito cambia y su factura no se recalcula (ya facturada o anulada), o se descartan valores sobrescritos del borrador | Facturación | No | `BA/Billing/Common/Services/StorageBillingNotifier.cs:230`, con sus tres títulos (`:166`, `:202`, `:213`; `DEC-022`; D28) |
| 27 | `InvoiceDueSoon` | Factura próxima a vencer | Facturación | Cada día, por cada factura que vence en los próximos tres días | Facturación | Sí | `BA/Billing/Jobs/BillingJobService.cs:316` (`B/Wms.Api/BackgroundJobs/InvoiceDueNotificationBackgroundService.cs:47`) |
| 28 | `WeekWithoutRate` | Semana sin tasa registrada | Configuración | Una factura usa la tasa de una semana anterior porque la semana de ingreso no tiene tasa | Comercio Exterior, Facturación | Sí | `BA/Billing/Common/Services/StorageBillingNotifier.cs:305` (bucle de roles en `:301`; `P01/` D42, D45) |
| 29 | `GuideVerificationKeyMissing` | Falta la clave de verificación de guías | Administración | Una guía se imprime con código de barras porque falta la clave del código QR | Admin | No | `BA/ForeignTrade/Common/Services/DispatchGuidePdfService.cs:192` |
| 30 | `BackupFailed` | Falló el respaldo | Administración | Falla un respaldo de la base o de los archivos | Admin | Fijo (D15) | `BA/Administration/Backups/Common/BackupService.cs:290` |

**Conteo:** 30 tipos (Báscula 3, Bodega 5, Comercio Exterior 10, Facturación 9, Configuración 1, Administración 2) para 34 puntos en 25 archivos. Dos tipos tienen dos roles (n.º 4 y 28), así que la semilla lleva 32 filas de roles. Diez tipos van con correo (n.º 1, 2, 4, 5, 11, 12, 13, 17, 27 y 28). La primera versión del plan (BE `99458e6`) contaba 35 llamadas en 26 archivos; la que sobraba (§1.2.2) la borró F07, y `fase-2` `3614e26` tiene las 34.

#### 1.2.1 Módulos

`NotificationModule`, en este orden (el del menú, `P02/` §1.5): `Weighbridge` «Báscula», `Warehouse` «Bodega», `ForeignTrade` «Comercio Exterior», `Billing` «Facturación», `Settings` «Configuración», `Administration` «Administración». El módulo es el del registro del que trata el aviso; un aviso de una salida con guía es de Comercio Exterior aunque lo dispare Báscula o Bodega, como en el wireframe.

#### 1.2.2 Lo que no lleva tipo

| Punto | Por qué |
| --- | --- |
| `AgreementActivationService` («Convenio programado activado», Facturación; estaba en `Wms.Application/Agreements/Services/`) | F07 borró el servicio y su trabajo (`P07/` D22); ya no está en `fase-2` `3614e26` |
| `BA/Common/Notifications/TraceabilityNotification.cs:18-37` (señal de Trazabilidad por SignalR) | D2 |
| `BackupFailureMailer` (correo de fallo del respaldo) | Regla propia, `DEC-070` N4; el tipo n.º 30 configura solo la notificación en la aplicación (D15) |
| Métodos tipados sin llamadores de `B/Wms.Domain/Services/INotificationService.cs:18-93` | `P0/` N8; F09 no los toca (§10) |

### 1.3 Inventario de los puntos que avisan

Lo corre BE-1 y BE-2 al empezar (§0.3) y BE-2 al cerrar. Desde `Backend/wms-api`, en la rama:

```bash
# Llamadas al orquestador fuera de las pruebas y del propio orquestador.
git grep -n -E '\.(NotifyRoleAsync|NotifyUsersAsync)\(' -- Wms.Application Wms.Api ':!Wms.Api/Services/NotificationOrchestrator.cs' | cut -d: -f1,2
# Después de BE-2: cuántas veces aparece cada tipo en el código de la aplicación.
git grep -h -o -E 'NotificationTypeCode\.[A-Za-z]+' -- Wms.Application Wms.Api | sort | uniq -c
```

- **Al empezar BE-1:** la primera orden lista 34 líneas en 25 archivos, las de la columna «Puntos» de §1.2 (así quedó `fase-2` `3614e26`; si `fase-2` avanzó, alguna línea puede moverse). Cada línea se marca con su n.º de tipo; si sobra o falta una, §0.3.
- **Al cerrar BE-2:** la primera orden no lista nada y la segunda lista los 30 códigos, cada uno al menos una vez. Lo vigila también la prueba `NotificationTypeUsageTests` (§5.1).

### 1.4 Cómo cambia el envío (BE-1 y BE-2)

| # | Decisión | Fuente |
| --- | --- | --- |
| D9 | **Entidades.** `NotificationType` (`B/Wms.Domain/Entities/Users/NotificationType.cs`, `IAuditable`): `Code` (`NotificationTypeCode`, clave, texto), `Name`, `Event`, `Module` (`NotificationModule`, texto), `SendEmail`, `EmailEditable`, `CreatedAt`, `UpdatedAt` y la colección `Roles`. `NotificationTypeRole` (`IAuditable`): `NotificationTypeCode` y `Role` (`SystemRolesCode`, texto), con clave compuesta; sin llave foránea a los roles de Identity, que no se siembran con `HasData` (`B/Wms.Domain/Entities/Administration/ApplicationRole.cs:8`). El método de dominio `NotificationType.Configure(roles, sendEmail)` aplica D3 y D15 y fija `UpdatedAt`. La semilla sale de una sola clase, `B/Wms.Domain/Notifications/NotificationTypeCatalog.cs`, con las 30 filas de §1.2: la configuración de EF la usa para `HasData` y las pruebas la comparan con el enum | D4; `P04/` D11 y D33 (tabla auditada con semilla, `WarehouseAlertThresholdConfiguration.cs`) |
| D10 | **Orquestador.** `INotificationOrchestrator` (`BA/Common/Interfaces/INotificationOrchestrator.cs`) queda con `Task NotifyAsync(NotificationTypeCode type, NotificationContent content, CancellationToken ct = default)`. `NotificationContent` (`BA/Common/Interfaces/NotificationContent.cs`): `Title`, `Message`, `Level`, `RelatedEntityType`, `RelatedEntityId`; los puntos dejan de pasar `UserId: Guid.Empty`. `NotifyAsync`: (1) lee el tipo con sus roles (`AsNoTracking`); si no existe, lo registra como error en el log y no avisa; (2) toma los usuarios activos de cada rol (`UserManager.GetUsersInRoleAsync`, como hoy en `NotificationOrchestrator.cs:87-90`) y los une sin repetir (D13); (3) sin usuarios activos, aviso en el log y fin (`DEC-070` N3); (4) crea una `Notification` por usuario con el tipo (D18), guarda y la envía por SignalR a cada usuario (`:146-155`); (5) si el tipo lleva correo, lo envía a los correos de esos usuarios (D14), con el respaldo de N2; (6) un error se registra y no rompe la operación que avisa, como hoy (`:131-134`; `P0/` R5). BE-1 agrega `NotifyAsync`; BE-2 borra `NotifyRoleAsync`, `NotifyUsersAsync` (sin llamadores) y el parámetro `sendEmail` | D4; `DEC-070` N1 a N3 y N5 |
| D11 | **Cómo llega cada punto a su tipo.** Cada llamada pasa la constante de su tipo (`NotificationTypeCode.WarehouseDelay`), según §1.2. Los ayudantes con varias variantes no cambian de forma: `InvoiceCancellationPolicy.NotifyToReviewAsync` usa siempre `InvoiceToReviewAfterVoid`; `DepositCancellationNotice` cambia `Role` (`DepositCancellationNotices.cs:9`) por `Type` (`DepositCancelledStockRemoved` y `DepositCancelledInvoiceCancelled`); `ReceptionDeclaredDifference` usa `ReceptionDifference` con sus dos títulos; `StorageBillingNotifier.NotifyRecalculationAsync` usa `DepositChangeAffectsInvoice` con sus tres títulos (D28); `NotifyMinimumValueBillingAsync` y `NotifyTrmPendingAsync` usan `StorageBilledWithWarnings`; `NotifyWeekWithoutRateAsync` usa `WeekWithoutRate` en una sola llamada | D4; §1.2 |
| D12 | **Lo que se borra del código (BE-2).** Los `SystemRolesCode.X.ToString()` de las 34 llamadas; `WarehouseDelayAlertService.NotifiedRoles` (`WarehouseDelayAlertService.cs:31`) y su bucle (`:158`); el bucle de roles de `StorageBillingNotifier.cs:301`; el campo `Role` de `DepositCancellationNotice`; `NotifyRoleAsync`, `NotifyUsersAsync` y `sendEmail` del orquestador; y los comentarios que nombran el rol de destino como regla («Notifica al rol de facturación», `StorageBillingNotifier.cs:13`, y los de cada punto). Los títulos de cada aviso, sus constantes (`WarehouseDelayAlertMessages.Title`, `LateTruckTitle`, `WeekWithoutRateTitle`, `DueNoticeMessage.Title`, `ExitTransportChangeNotice.Title`, `MissingKeyTitle`, `IssuedInvoiceChangedTitle`) y sus mensajes no cambian | M23; §2.2 del plan maestro, fila de avisos |
| D13 | **Un aviso por persona.** Un usuario activo que tiene varios roles del tipo recibe una notificación y un correo, no uno por rol (hoy, con dos roles recibe dos: `P04/` §8.1, nota del aviso). Es la consecuencia de juntar los usuarios del tipo (D4); los roles de cada punto no cambian | D4; `DEC-070` N1 («sin repetir») |
| D14 | **El correo nombra el tipo.** `INotificationService.NotifyRoleAsync` (`B/Wms.Domain/Services/INotificationService.cs:95-114`) pasa a `NotifyAsync(string notificationName, IReadOnlyCollection<string> recipientEmails, string message, NotificationLevel level, Guid relatedEntityId, string entityType, CancellationToken ct)`: el asunto lleva el nombre del tipo en lugar del código del rol (`NotificationEmailFormat.Subject`, `B/Wms.Infrastructure/Services/NotificationEmailFormat.cs:15-16`: «⚠️ [Atraso de Bodega] Recepción de …») y la fila «Rol Destino» del cuerpo (`B/Wms.Infrastructure/Services/NotificationService.cs:579-580`) pasa a «Notificación», con el nombre del tipo. Siguen igual `NotificationRecipients` (`:608`; N2 y N9), `Notifications:Enabled` (`:527`; N5) y el resto del cuerpo | D4; `DEC-070`; `P0/` N6 |
| D15 | **«Falló el respaldo» configura solo la aplicación.** Su correo lo sigue enviando `BackupFailureMailer` con la regla de `DEC-070` N4 (los Admin activos y `Notifications:AdminEmails`, aunque la base esté caída). El tipo n.º 30 nace con `SendEmail = false` y `EmailEditable = false`: sus roles eligen quién ve la notificación en la aplicación, y C-F09-02 rechaza cambiarle el correo con 400 «Falló el respaldo: su correo no se configura.». En P-TR-07 su celda de correo dice «Siempre, a los administradores», sin interruptor | `DEC-070` N4 (no se reabre) |
| D16 | **Avisos programados.** Los trabajos que avisan (`WarehouseDelayAlertBackgroundService` cada minuto, `AbandonmentAlertBackgroundService` a las 07:00, `InvoiceDueNotificationBackgroundService`, `StoragePeriodAutoCloseBackgroundService` con la renovación y sus advertencias, y el respaldo) no cambian de horario ni de regla: solo su llamada pasa a `NotifyAsync` con su tipo. Como el tipo se lee al enviar, un cambio en Administración › Notificaciones rige desde el aviso siguiente, sin reiniciar el API. `WarehouseDelayAlertService` sigue registrando el aviso en `warehouse_delay_alerts` antes de avisar (`P04/` D35), y `AbandonmentAlertService` conserva su control de un aviso por día (`AbandonmentAlertService.cs:53-56`) | `D/contexto/convenciones-tecnicas.md` §6; `P04/` D35 |
| D17 | **SignalR.** Cada notificación sigue llegando al grupo `user:{id}` de su usuario con el método `ReceiveNotification` (`SignalRNotifier.cs:21-28`); el contenido suma `typeCode` y `module` (C-F09-07). La campana y su toast no cambian. Trazabilidad sigue por los grupos de rol (D2) | D2, D4 |
| D18 | **La notificación guarda su tipo.** `Notification.TypeCode` (`NotificationTypeCode?`, `B/Wms.Domain/Entities/Users/Notification.cs`), con llave foránea a `notification_types`. Las notificaciones anteriores a F09 de las bases locales quedan sin tipo (sin módulo); no se convierten (`DEC-006`); staging se recrea en el despliegue final (M17) | D7 |
| D19 | **Lectura de `/notifications`** (C-F09-03): filtros por columna y orden en el servidor (C-F01-00), con `createdAt desc` por omisión. Hoy la lista y la campana salen de la más vieja a la más nueva (`GetNotificationsHandler.cs:35`; la campana pide la página 1 de 15, `useNotifications.ts:36-44`): con el orden nuevo la campana muestra las 15 más recientes. Resuelta sin preguntar (`DEC-002`): la convención pide un orden por defecto declarado y la respuesta de D7 dice «la más nueva primero, también en la campana» | D7; `PM/` §5.1 |
| D20 | **Permisos** (§1.6). C-F09-01 y C-F09-02, `AdminOnly` (AF-127, AF-128), en un controlador nuevo con la ruta `administration`, como `B/Wms.Api/Controllers/v1/AlertThresholdsController.cs:19-21`. Las lecturas de las notificaciones propias siguen en `ActiveUser` con el Id del token (`B/Wms.Api/Controllers/v1/UserController.cs:152-207`). Nadie pierde una función (`DEC-005`): hoy no hay pantalla de tipos | AF-127, AF-128; `DEC-005` |
| D28 | **El aviso de recálculo suma el caso de la factura ya facturada** (revisión del 2026-12-01). Desde D56 de la ronda 2 de F08, `StorageBillingNotifier.NotifyRecalculationAsync` (`StorageBillingNotifier.cs:182-248`) tiene tres títulos: «Depósito con factura ya facturada» (`:166`, la factura no se recalcula y se avisa para anular y refacturar), «Cambio de depósito sin facturar» (`:202`) y «Factura de almacenamiento actualizada» (`:213`, ya solo con valores sobrescritos descartados de un borrador). Siguen siendo una llamada, al mismo rol y sin correo, así que siguen en un tipo (n.º 26), que cambia de código, nombre y evento para decir lo que hoy avisa: `DepositChangeAffectsInvoice`, «Cambio del depósito que afecta su factura». Resuelta sin preguntar (`DEC-002`): M23 agrupa en un tipo los avisos del mismo evento, y D56 de F08 ya está aprobada | M23; F08 ronda 2, D56 |

### 1.5 Pantallas y componentes (FE)

| # | Pantalla | Decisión | Reglas `PI/` |
| --- | --- | --- | --- |
| D21 | **Administración › Notificaciones** (`/admin/notifications`; P-TR-07) | Listado sin tarjeta de título (`AppDataTable` en modo `client`, con los 30 tipos en una página), raíz `.wms-page`, `definePageMeta({ requiredRoles: ["Admin"], breadcrumb: [{ label: "Administración" }, { label: "Notificaciones" }] })`. Columnas del wireframe: «Notificación» (el nombre en negrita y, debajo, el evento pequeño y atenuado; filtro de texto en los dos; orden), «Módulo» (filtro de lista; orden), «Roles que la reciben» (`MultiSelect` con los seis roles en español, `roleLabel` de `F/composables/usePermissions.ts:24`, con chips) y «También por correo» (`ToggleSwitch`; en «Falló el respaldo», el texto «Siempre, a los administradores», D15). Orden inicial: el de §1.2 (por módulo). Sin columna de acciones ni drawer. Barra, a la derecha (`toolbarEnd`): «Limpiar filtros», «Descartar cambios» (`secondary`, `outlined`, deshabilitado sin cambios) y «Guardar» (primaria, con `loading`), como el par de `alert-thresholds/index.vue:110-113`. «Guardar» envía solo las filas cambiadas (D5); una fila sin roles queda con el `MultiSelect` `invalid` y el mensaje de una línea «Elija al menos un rol.» debajo, y no se envía nada (D3). Al guardar, el toast «Notificaciones guardadas.» y la tabla con la respuesta; un error del API, en un `Message` de una línea arriba de la tabla, como Umbrales. Sin párrafos de ayuda | PI-01, PI-02 (sin pestañas: no hay estados), PI-03, PI-04, PI-05, PI-09, PI-20, PI-21 (ningún código del enum a la vista), PI-26, PI-27 (cada campo sin rótulo con `aria-label` y tooltip: «Roles que reciben {nombre}», «Enviar {nombre} también por correo»), PI-29, PI-32 (la tabla como `/admin/cargo-unit-types` y el par Guardar/Descartar de Umbrales) |
| D22 | **Notificaciones** (`/notifications`, todos los roles, sin `requiredRoles` como hoy) | Listado sin tarjeta de título ni la tarjeta del filtro (`AppDataTable` en modo `server`), raíz `.wms-page`, sin `AppPageHeader`. Barra: a la izquierda las pestañas «No leídas» (por omisión, con su contador de C-F09-04 en un `Badge`), «Leídas» y «Todas», como la cola de Báscula (`F/pages/operations/weighbridge/index.vue:118-128`), en `?estado=no-leidas|leidas|todas`; a la derecha «Limpiar filtros» y «Marcar todas como leídas» (`secondary`, `outlined`; deshabilitado sin no leídas). Columnas: «Notificación» (el icono del nivel con su nombre en el tooltip, el título —en negrita si no está leída— y el mensaje debajo, pequeño y atenuado; filtro de texto en título y mensaje), «Módulo» (el rótulo de §1.2.1, «—» sin tipo; filtro de lista) y «Fecha» (`formatColombiaDateTime`; filtro por rango; orden, la más nueva primero). Acción de fila: «Marcar como leída» (`pi pi-check`, solo icono, `small`, `outlined`, con tooltip), visible solo en las no leídas, con `AppRowActions`. La fila no tiene clic (hoy marca como leída al hacer clic, `F/pages/notifications/index.vue:159`; H-004, AF-99). Sin «Exportar» ni drawer: el mensaje ya está en la fila | PI-01, PI-02, PI-03 (contador solo en «No leídas», D7), PI-04, PI-05, PI-07 (no leída: negrita; sin etiqueta de estado), PI-08, PI-09, PI-12 (no aplica: sin detalle), PI-21 (sin `relatedEntityType`), PI-32 (la barra con pestañas de la cola de Báscula) |
| D23 | **Componentes** | F09 no crea componentes compartidos ni cambia los de F02: usa `AppDataTable`, `AppRowActions`, `Tabs` con `Badge`, `MultiSelect`, `ToggleSwitch` y `Message`. La galería `/dev/components` no cambia. Las consultas van en `F/features/administration/composables/notification-type.queries.ts` y `F/features/users/composables/notification.queries.ts`; los rótulos de módulo, en `NOTIFICATION_MODULE_LABELS` (§2.3) | `PM/` R4 |
| D24 | **Texto de Umbrales de alertas** | El párrafo de `F/pages/admin/alert-thresholds/index.vue:180-184` deja de nombrar los roles («…se envía el aviso «Atraso de Bodega» a Comercio Exterior y a Bodega») porque ahora los elige el Admin: queda «…se envía el aviso «Atraso de Bodega».». Los umbrales y sus reglas son de F04 y no cambian | AF-57; `P04/` D36 |
| D25 | **Menú** (I-09) | Administración queda con «Usuarios», «Auditoría», «Notificaciones» (`/admin/notifications`, icono `fa-bell`) y «Umbrales de alertas», en ese orden (AF-128; `F/components/layout/menu-model.ts:210-220`); se borra la parte «Notificaciones llega con F09» del comentario (`:211`). El ítem «Notificaciones» de arriba (`:32-35`, todos los roles) no cambia | AF-127, AF-128; `P02/` §1.5; PI-29 |
| D26 | **Guardias** (I-09) | En `FT/unit/guards/list-pattern-routes.ts`: `/notifications` pasa de `PENDING` (`:76-79`, donde ya es la única ruta) a `PATTERN`, y `/admin/notifications` entra a `PATTERN` (es un listado con `AppDataTable`); `PENDING` queda vacía y `F09` sale de `PENDING_FEATURES` (`:120`); `TITLE_CARD_PENDING` ya está vacía (`:111`, F08). `LIST_DETAIL` (`:71-74`, la lista con panel de `DEC-088`) no se toca. En `FT/unit/guards/mock-sources.spec.ts`: las dos fuentes de F09 entran a `INTEGRATED_SOURCES` y `MAQUETACION_PAGES` queda vacía | `P02/` D3, D14; `PST/` D8 |
| D27 | **`AppPageHeader` se borra con su último uso** (I-09 (2)). En `fase-2` `cadd56d`, `/notifications` es su único uso (`F/pages/notifications/index.vue:2`, `:94-108`); F07 y F08 ya lo sacaron de sus páginas (`P08/` R10). I-09 (2) lo confirma con `git grep -n AppPageHeader -- app test` y borra `F/components/app/AppPageHeader.vue` y `FT/components/app/AppPageHeader.spec.ts`, y la mención en los comentarios de `F/components/app/AppTable.vue:253` y `FT/components/app/AppTable.spec.ts:55`; las guardias de `list-pattern.spec.ts` se quedan, porque impiden que vuelva. Si otra página lo usara, no se borra y se dice en el reporte | `P02/` D3; `PST/` D8; `D/contexto/convenciones-tecnicas.md` §3 |

### 1.6 Permisos por endpoint (`B/Wms.Domain/Security/WmsPolicyRoles.cs`; `PM/` §5.6, `DEC-005`)

| Endpoint | Política | Quién lo llama |
| --- | --- | --- |
| C-F09-01, C-F09-02 | `AdminOnly` (`WmsPolicyRoles.cs:11`, `:47`) | P-TR-07, solo Admin (AF-128) |
| C-F09-03 a C-F09-06 | `ActiveUser`, con el Id de la ruta igual al del token (hoy) | `/notifications` y la campana, todos los roles |
| C-F09-07 | Conexión autenticada al hub (`B/Wms.Api/Hubs/NotificationHub.cs:7`) | La campana, todos los roles |

No se crea ni se cambia ninguna política.

### 1.7 Destino de la AF dueña

| AF | Decisiones | Fase que la construye |
| --- | --- | --- |
| AF-133 (una fila por tipo con roles y «También por correo», con los roles de hoy, incluida «Atraso de Bodega») | D1 a D5, D9 a D17, D21 | BE-1 (tipos, semilla, endpoints, orquestador), BE-2 (todos los puntos por su tipo), FE-1 (P-TR-07), I-09 |

### 1.8 AF que F09 aplica

| AF | Dueña | Qué aplica F09 | Dónde |
| --- | --- | --- | --- |
| AF-57 | F04 | Los destinatarios de «Atraso de Bodega» se configuran como cualquier otro tipo (n.º 4); los umbrales siguen en Umbrales de alertas | D24; §1.2 |
| AF-127 | F02 | Administración solo para Admin; ítem de un nivel | D25 |
| AF-128 | F02 | Solo el Admin configura las notificaciones | D20; §1.6 |
| AF-99 | F02 | Acciones con botones, sin clic en la fila; filtros por columna | D21, D22 |
| AF-129 | F02 | `/notifications` y P-TR-07 con el patrón de listado, sin tarjeta de título | D21, D22, D26 |

---

## 2. Contrato (parte 0)

### 2.0 Convenciones

- Rige C-F01-00 (`PM/` §5.1): base `/api/v1`, JSON en camelCase, enums como texto, fechas ISO 8601 con zona, `DateOnly` como `yyyy-MM-dd` en hora de Colombia, `{ data, pagination }`, `pageSize` de 1 a 50, errores *ProblemDetails* con `description`.
- **Tipo de notificación** (`NotificationTypeCode`): los 30 códigos de §1.2, en ese orden. **Módulo** (`NotificationModule`): los seis de §1.2.1. **Rol** (`SystemRoleCode`): `Scale`, `Receiving`, `Warehouse`, `ForeignTrade`, `Billing`, `Admin` (`F/shared/contracts/api.ts:11`). **Nivel** (`NotificationLevel`): `Info`, `Warning`, `Error`, `Success`, `ActionRequired`, como hoy.
- Los roles de un tipo salen en el orden del enum (`B/Wms.Domain/Enums/SystemRolesCode.cs`).

### 2.1 Índice

| ID | Ruta | Estado | Política | Pantalla | Fase |
| --- | --- | --- | --- | --- | --- |
| C-F09-01 | `GET administration/notification-types` | nuevo | `AdminOnly` | P-TR-07 | BE-1 |
| C-F09-02 | `PUT administration/notification-types` | nuevo | `AdminOnly` | P-TR-07 | BE-1 |
| C-F09-03 | `GET user/{id}/notifications` | modificado: filtros, orden, tipo y módulo | `ActiveUser` (el propio) | `/notifications`, campana | BE-1 |
| C-F09-04 | `GET user/{id}/notifications/unread-count` | sin cambios | `ActiveUser` (el propio) | Contador de «No leídas», campana | — |
| C-F09-05 | `POST user/{userId}/notifications/{notificationId}/read` | sin cambios | `ActiveUser` (el propio) | `/notifications`, campana | — |
| C-F09-06 | `POST user/{id}/notifications/read-all` | sin cambios | `ActiveUser` (el propio) | `/notifications`, campana | — |
| C-F09-07 | SignalR `/hubs/notifications`, evento `ReceiveNotification` | modificado: `typeCode` y `module` | Usuario autenticado | Campana (toast y refresco) | BE-1 |

F09 no consume endpoints de otras features: las opciones de roles son el enum fijo con `ROLE_LABELS`.

### 2.2 Fichas

##### C-F09-01 · `GET administration/notification-types` (nuevo)
- **Política:** `AdminOnly`. Controlador nuevo `B/Wms.Api/Controllers/v1/NotificationTypesController.cs` (ruta `administration`).
- **Petición:** sin parámetros.
- **Respuesta 200:** `dataSchema(z.array(notificationTypeSchema))`, siempre los 30 tipos, en el orden de §1.2:

```jsonc
{ "data": [
  { "code": "WeightModified", "name": "Modificación de peso o repesaje",
    "event": "Báscula cambia un peso del ciclo o corrige con motivo el ingreso de un camión ya pesado",
    "module": "Weighbridge", "roles": ["Admin"], "sendEmail": true, "emailEditable": true, "updatedAt": null },
  { "code": "WarehouseDelay", "name": "Atraso de Bodega (amarillo y rojo)",
    "event": "Un reloj de recepción, cargue o salida de patio cruza su umbral amarillo o rojo",
    "module": "Warehouse", "roles": ["Warehouse", "ForeignTrade"], "sendEmail": true, "emailEditable": true,
    "updatedAt": "2026-12-02T10:15:00-05:00" },
  // …
  { "code": "BackupFailed", "name": "Falló el respaldo", "event": "Falla un respaldo de la base o de los archivos",
    "module": "Administration", "roles": ["Admin"], "sendEmail": false, "emailEditable": false, "updatedAt": null }
] }
```

- **Errores:** 403 sin el rol Admin. **Zod:** `notificationTypesResponseSchema`.

##### C-F09-02 · `PUT administration/notification-types` (nuevo)
- **Política:** `AdminOnly`.
- **Petición:** `notificationTypesUpdateSchema`. Los códigos y los roles llegan como texto y el handler los valida, para responder en español.

| Campo | Tipo | Obligatorio | Regla |
| --- | --- | --- | --- |
| `types` | arreglo de 1 a 30 | Sí | Cada código una sola vez; solo los tipos que cambian (D5) |
| `types[].code` | `NotificationTypeCode` | Sí | Un código de §1.2 |
| `types[].roles` | arreglo de `SystemRoleCode` | Sí | Al menos uno (D3); cada rol una vez |
| `types[].sendEmail` | booleano | Sí | En un tipo con `emailEditable = false`, igual al guardado (D15) |

- **Efecto:** en una transacción, `NotificationType.Configure` en cada tipo enviado: reemplaza sus roles y su correo y fija `updatedAt`; la auditoría genérica guarda los cambios (`IAuditable`). Si un tipo falla, no se guarda ninguno. Rige desde el aviso siguiente (D16).
- **Respuesta 200:** la de C-F09-01, con todos los tipos.
- **Errores** (400, en este orden): «Envíe al menos un tipo de notificación.»; «Cada tipo de notificación va una sola vez.»; «Un tipo de notificación enviado no existe.»; «{nombre}: elija al menos un rol.»; «{nombre}: el rol «{valor}» no es válido.»; «{nombre}: cada rol va una sola vez.»; «{nombre}: su correo no se configura.» ({nombre} = el nombre de §1.2; con «Falló el respaldo» queda «Falló el respaldo: su correo no se configura.»). 403 sin el rol Admin. **Zod:** `notificationTypesUpdateSchema`, `notificationTypesResponseSchema`.
- **Notas para el frontend:** el mensaje llega en `description` (como C-F04-02); la página lo muestra en su `Message` y no marca filas, porque ya validó con el esquema antes de enviar.

##### C-F09-03 · `GET user/{id}/notifications` (modificado)
- **Política:** `ActiveUser`; `id` debe ser el del token (`UserController.cs:158-159`, sin cambios).
- **Qué cambia:** filtros por columna, orden en el servidor (por omisión `createdAt desc`, D19) y dos campos nuevos por fila, `typeCode` y `module` (nulos en las notificaciones sin tipo, D18). `GetNotificationsQuery` (`BA/Users/Queries/GetNotifications/GetNotificationsQuery.cs`) suma los filtros; `GetNotificationsHandler.cs:18-39` los aplica, proyecta el módulo con un `join` a `notification_types` y ordena con `ListSorting` (`B/Wms.Common/Wrappers/ListSorting.cs`).
- **Filtros:** `isRead` (booleano, opcional: la pestaña); `title` (texto: contiene, sin distinguir mayúsculas ni tildes, en el título o en el mensaje, con `ILike` y `Unaccent` como `BA/Administration/Cities/Queries/GetCities/GetCitiesHandler.cs:31`); `module` (uno o varios `NotificationModule` separados por coma, `ListFilters.ParseEnumList`); `createdAtFrom` y `createdAtTo` (`DateOnly`, días de Colombia, `ListFilters`, `B/Wms.Common/Wrappers/ListFilters.cs:33-48`). **Orden:** `sortField` en `createdAt` (por omisión, `desc`), `title` o `module`; desempata por Id. **Paginación:** `pageIndex`, `pageSize` (hasta 50).
- **Respuesta 200:**

```jsonc
{ "data": [
  { "id": "9b2f…", "title": "Atraso de Bodega",
    "message": "Recepción de ABC123 · depósito 2026IMP00042: 1 h 5 min desde el pesaje (umbral rojo: 60 min).",
    "isRead": false, "level": "Error", "relatedEntityType": "WarehouseStorageEntry", "relatedEntityId": "3c1d…",
    "typeCode": "WarehouseDelay", "module": "Warehouse",
    "createdAt": "2026-12-02T10:16:00-05:00", "updatedAt": null }
],
  "pagination": { "pageIndex": 1, "pageSize": 25, "totalCount": 1, "totalPages": 1 } }
```

- **Errores:** 400 «El Id del usuario no es valido» (hoy, `GetNotificationsHandler.cs:15`); 403 con el Id de otro usuario (hoy); 400 «No se puede ordenar por «{campo}».» (`ListSorting.cs:48`); 400 «El orden debe ser asc o desc.»; 400 «La fecha inicial no puede ser posterior a la final.» (`ListFilters.cs:48`); 400 «El valor «{valor}» no es válido para module.» (`ListFilters.cs:68`). **Zod:** `notificationListQuerySchema`, `notificationsResponseSchema`.

##### C-F09-04 · `GET user/{id}/notifications/unread-count` (sin cambios)
- **Política:** `ActiveUser`; `id` debe ser el del token (`UserController.cs:201-202`). **Petición:** sin parámetros.
- **Respuesta 200:** `{ "data": 3 }`. Es el contador de la pestaña «No leídas» y de la campana.
- **Errores:** 403 con el Id de otro usuario (hoy). **Zod:** `unreadCountResponseSchema`.

##### C-F09-05 y C-F09-06 · `POST user/{userId}/notifications/{notificationId}/read` y `POST user/{id}/notifications/read-all` (sin cambios)
- **Política:** `ActiveUser`; el Id de la ruta debe ser el del token (`UserController.cs:173-174`, `:187-188`). **Petición:** sin cuerpo.
- **Respuesta:** 204. **Errores de hoy:** 400 «El Id del usuario no es valido.», 400 «El Id de la notificacion no es valido.», 404 «La notificacion no existe.» (`BA/Users/Commands/MarkAsReadNotification/MarkAsReadNotificationHandler.cs:14-25`); 403 con el Id de otro usuario. **Zod:** no aplica (sin cuerpo en la petición ni en la respuesta).
- **Notas para el frontend:** tras cada una se invalidan la lista, el contador y la campana.

##### C-F09-07 · SignalR `ReceiveNotification` (modificado)
- **Política:** conexión autenticada al hub (`B/Wms.Api/Hubs/NotificationHub.cs:7`); el servidor envía, el cliente no pide nada.
- **Hub:** `/hubs/notifications` (`B/Wms.Api/Program.cs:206`), grupo `user:{id}`. **Errores:** no aplica.
- **Qué cambia:** el objeto (`NotificationDto`, `BA/Users/Queries/GetNotifications/NotificationDto.cs:5-15`, armado en `NotificationOrchestrator.cs:157-168`) suma `typeCode` y `module`, con la forma de una fila de C-F09-03. La señal de Trazabilidad (D2) sigue con `typeCode` y `module` nulos. **Zod:** `notificationSchema` (la campana lo usa con `safeParse` y, si no pasa, solo invalida la lista).

### 2.3 Esquemas Zod y tipos

`F/features/users/contracts/notification.ts` (FE-1 lo crea con los enums, porque P-TR-07 los importa; FE-2 usa el resto):

```ts
import { z } from "zod";
import { dataSchema, dateOnlySchema, dateTimeSchema, guidSchema, listQueryBaseSchema, pagedSchema } from "~/shared/contracts/api";

// DEC-080 (F09, D7, D17 a D19; AF-133) — Notificaciones del usuario (C-F09-03 a C-F09-07; plan cerrado de F09 §2.3).

export const notificationTypeCodeSchema = z.enum([
  "WeightModified", "WeighingDateModified", "WeighingVoided",
  "WarehouseDelay", "DirectReceptionWithoutWeighbridge", "ReceptionDifference", "WarehouseNovelty",
  "DepositCancelledStockRemoved",
  "ImportDepositCreated", "ProductCreatedByWeighbridge", "LateTruck", "ExitTransportChanged", "LoadedDiffersFromGuide",
  "DepositDenationalized", "AbandonmentWindow", "PackingListProductsCreated", "DepositValidationDiscrepancy",
  "DepositCancelledExitLines",
  "DepositCancelledInvoiceCancelled", "InvoiceToReviewAfterVoid", "InvoiceCancelled", "StorageBillingFailed",
  "StorageBilledWithWarnings", "StoragePeriodRenewed", "DepositEntryDateChanged", "DepositChangeAffectsInvoice",
  "InvoiceDueSoon",
  "WeekWithoutRate",
  "GuideVerificationKeyMissing", "BackupFailed",
]);
export const notificationModuleSchema = z.enum(["Weighbridge", "Warehouse", "ForeignTrade", "Billing", "Settings", "Administration"]);
export const notificationLevelSchema = z.enum(["Info", "Warning", "Error", "Success", "ActionRequired"]);

export type NotificationTypeCode = z.infer<typeof notificationTypeCodeSchema>;
export type NotificationModule = z.infer<typeof notificationModuleSchema>;
export type NotificationLevel = z.infer<typeof notificationLevelSchema>;

/** Rótulo de cada módulo (§1.2.1), en el orden del menú. */
export const NOTIFICATION_MODULE_LABELS: Record<NotificationModule, string> = {
  Weighbridge: "Báscula",
  Warehouse: "Bodega",
  ForeignTrade: "Comercio Exterior",
  Billing: "Facturación",
  Settings: "Configuración",
  Administration: "Administración",
};

export const notificationSchema = z.object({
  id: guidSchema,
  title: z.string(),
  message: z.string(),
  isRead: z.boolean(),
  level: notificationLevelSchema,
  relatedEntityType: z.string(),
  relatedEntityId: guidSchema,
  typeCode: notificationTypeCodeSchema.nullable(),
  module: notificationModuleSchema.nullable(),
  createdAt: dateTimeSchema,
  updatedAt: dateTimeSchema.nullable(),
});
export const notificationsResponseSchema = pagedSchema(notificationSchema);
export const unreadCountResponseSchema = dataSchema(z.int().min(0));

export const notificationSortFieldSchema = z.enum(["createdAt", "title", "module"]);
/** Consulta de C-F09-03. `module` se envía separado por coma. */
export const notificationListQuerySchema = listQueryBaseSchema.extend({
  isRead: z.boolean().optional(),
  title: z.string().trim().min(1).optional(),
  module: z.array(notificationModuleSchema).min(1).optional(),
  createdAtFrom: dateOnlySchema.optional(),
  createdAtTo: dateOnlySchema.optional(),
  sortField: notificationSortFieldSchema.optional(),
});

export type Notification = z.infer<typeof notificationSchema>;
export type NotificationListQuery = z.infer<typeof notificationListQuerySchema>;
```

`F/features/administration/contracts/notification-type.ts` (FE-1):

```ts
import { z } from "zod";
import { dataSchema, dateTimeSchema, systemRoleCodeSchema } from "~/shared/contracts/api";
import { notificationModuleSchema, notificationTypeCodeSchema } from "~/features/users/contracts/notification";

// DEC-080 (F09, D3 a D6, D9, D15; AF-133, AF-128) — Tipos de notificación (C-F09-01, C-F09-02; plan cerrado de F09 §2.3).

export const notificationTypeSchema = z.object({
  code: notificationTypeCodeSchema,
  name: z.string().min(1).max(120),
  event: z.string().min(1).max(250),
  module: notificationModuleSchema,
  roles: z.array(systemRoleCodeSchema).min(1),
  sendEmail: z.boolean(),
  emailEditable: z.boolean(),
  updatedAt: dateTimeSchema.nullable(),
});
export const notificationTypesResponseSchema = dataSchema(z.array(notificationTypeSchema).length(30));

export const notificationTypeUpdateSchema = z.object({
  code: notificationTypeCodeSchema,
  roles: z
    .array(systemRoleCodeSchema)
    .min(1, { error: "Elija al menos un rol." })
    .refine((roles) => new Set(roles).size === roles.length, { error: "Cada rol va una sola vez." }),
  sendEmail: z.boolean(),
});
export const notificationTypesUpdateSchema = z.object({
  types: z
    .array(notificationTypeUpdateSchema)
    .min(1, { error: "Envíe al menos un tipo de notificación." })
    .max(30)
    .refine((types) => new Set(types.map((t) => t.code)).size === types.length, {
      error: "Cada tipo de notificación va una sola vez.",
    }),
});

export type NotificationType = z.infer<typeof notificationTypeSchema>;
export type NotificationTypeUpdate = z.infer<typeof notificationTypeUpdateSchema>;
export type NotificationTypesUpdate = z.infer<typeof notificationTypesUpdateSchema>;
```

La regla de D15 (correo no editable) la aplica la página con `emailEditable`: el esquema no conoce el valor guardado.

### 2.4 Pantallas y sus endpoints

| Pantalla | Endpoints |
| --- | --- |
| P-TR-07 · Administración › Notificaciones (`/admin/notifications`) | C-F09-01, C-F09-02 |
| Notificaciones (`/notifications`) | C-F09-03 (lista), C-F09-04 (contador de «No leídas»), C-F09-05 («Marcar como leída»), C-F09-06 («Marcar todas como leídas») |
| Campana (`F/features/users/components/NotificationPanel.vue`, `useNotifications.ts`) | C-F09-03 (página 1 de 15), C-F09-04, C-F09-05, C-F09-06, C-F09-07 |
| Umbrales de alertas (`/admin/alert-thresholds`; solo el texto, D24) | C-F04-01, C-F04-02 (sin cambios) |

---

## 3. Archivos que se tocan

### 3.1 Backend

| Fase | Archivo (base) | Cambio | Decisión |
| --- | --- | --- | --- |
| BE-1 | `B/Wms.Domain/Enums/NotificationTypeCode.cs`, `NotificationModule.cs` (nuevos) | Los 30 códigos y los 6 módulos, en el orden de §1.2 y §1.2.1 | D4, D9 |
| BE-1 | `B/Wms.Domain/Entities/Users/NotificationType.cs`, `NotificationTypeRole.cs` (nuevos) | Entidades `IAuditable`; `Configure(roles, sendEmail)` con D3 y D15 | D9 |
| BE-1 | `B/Wms.Domain/Notifications/NotificationTypeCatalog.cs` (nuevo) | Las 30 filas de §1.2 (código, nombre, evento, módulo, roles, correo, correo editable) | D9 |
| BE-1 | `B/Wms.Domain/Entities/Users/Notification.cs:5-49` | `TypeCode` (`NotificationTypeCode?`); `CreateNotificationParams` suma `TypeCode` | D18 |
| BE-1 | `B/Wms.Infrastructure/Persistence/Configurations/Users/NotificationTypeConfiguration.cs`, `NotificationTypeRoleConfiguration.cs` (nuevos); `NotificationConfiguration.cs:7-60`; `B/Wms.Infrastructure/Persistence/AppDbContext.cs:71` | Tablas, índices, llave foránea de `notifications.type_code` y `HasData` desde el catálogo; `DbSet` nuevos | D9, D18; §4 |
| BE-1 | `B/Wms.Application/Common/Interfaces/INotificationOrchestrator.cs`; `NotificationContent.cs` (nuevo) | Suma `NotifyAsync(type, content, ct)` | D10 |
| BE-1 | `B/Wms.Application/Notifications/NotificationAudience.cs` (nuevo, regla pura) | Une los usuarios de los roles sin repetir, solo activos, y saca sus correos | D10, D13 |
| BE-1 | `B/Wms.Api/Services/NotificationOrchestrator.cs:11-168` | `NotifyAsync` (D10); `MapToDto` con `typeCode` y `module` (D17). `NotifyRoleAsync` sigue hasta BE-2 | D10, D17 |
| BE-1 | `B/Wms.Domain/Services/INotificationService.cs:95-114`; `B/Wms.Infrastructure/Services/NotificationService.cs:518-627`; `NotificationEmailFormat.cs:15-16` | `NotifyRoleAsync` pasa a `NotifyAsync(notificationName, …)`; asunto y cuerpo con el nombre (D14). El `NotifyRoleAsync` viejo del orquestador le pasa el código del rol hasta BE-2 | D14 |
| BE-1 | `B/Wms.Api/Controllers/v1/NotificationTypesController.cs` y `Requests/NotificationTypesRequest.cs` (nuevos); `BA/Notifications/Queries/GetNotificationTypes/`, `BA/Notifications/Commands/UpdateNotificationTypes/` (nuevos); `BA/Notifications/NotificationTypeUpdateRules.cs` (nuevo, regla pura con los mensajes de C-F09-02) | C-F09-01, C-F09-02 | D3, D5, D15, D20 |
| BE-1 | `BA/Users/Queries/GetNotifications/GetNotificationsQuery.cs`, `GetNotificationsHandler.cs:18-39`, `NotificationDto.cs:5-15` | C-F09-03: filtros, orden, `typeCode` y `module` | D19 |
| BE-2 | Los 25 archivos de la columna «Puntos» de §1.2 | Cada llamada pasa a `NotifyAsync(NotificationTypeCode.X, new NotificationContent(…))` | D11 |
| BE-2 | `BA/Warehouse/Alerts/WarehouseDelayAlertService.cs:31`, `:149-160`; `BA/Billing/Common/Services/StorageBillingNotifier.cs:13`, `:293-324`; `BA/ForeignTrade/Common/Services/DepositCancellationNotices.cs:8-10`, `:32`, `:44`; `BA/Billing/Common/Services/InvoiceCancellationPolicy.cs:88-122` | Fuera los roles fijos y los bucles por rol (D12) | D11, D12 |
| BE-2 | `BA/Common/Interfaces/INotificationOrchestrator.cs`; `B/Wms.Api/Services/NotificationOrchestrator.cs:33-135` | Se borran `NotifyRoleAsync`, `NotifyUsersAsync` y `sendEmail` | D10, D12 |

No se tocan: `WmsPolicyRoles.cs` (§1.6), `TraceabilityNotification.cs` ni `SignalRNotifier.cs` (D2), `BackupFailureMailer` (D15), los métodos tipados de `INotificationService` (§1.2.2), `NotificationRecipients.cs` (N9).

### 3.2 Frontend

| Fase | Archivo (base) | Cambio | Decisión |
| --- | --- | --- | --- |
| FE-1 | `F/features/users/contracts/notification.ts` (nuevo) | §2.3 completo | D7, D17 |
| FE-1 | `F/features/administration/contracts/notification-type.ts`, `services/notification-type.source.ts`, `mocks/notification-type.mock.ts`, `mocks/data/notification-type.ts`, `composables/notification-type.queries.ts` (nuevos) | Contrato, fuente intercambiable (`PM/` §5.2) y los 30 tipos de §1.2 como datos simulados; el PUT simulado valida con el esquema y responde con `mockProblem` los errores de C-F09-02 | D4 a D6, D15 |
| FE-1 | `F/pages/admin/notifications/index.vue` (nuevo) | P-TR-07 (D21), sin enlazar en el menú | D21 |
| FE-1 | `F/pages/admin/alert-thresholds/index.vue:180-184` | Texto sin los roles | D24 |
| FE-1 | `FT/unit/guards/mock-sources.spec.ts:38` | `MAQUETACION_PAGES` suma `app/pages/admin/notifications/index.vue` | `PM/` §6.2 |
| FE-2 | `F/features/users/services/notification.source.ts`, `mocks/notification.mock.ts`, `mocks/data/notification.ts`, `composables/notification.queries.ts` (nuevos) | Lista con filtros, orden y paginación en memoria (`F/shared/mocks/`), contador, marcar y marcar todas, para el usuario de la sesión simulada | D7, D19, D22 |
| FE-2 | `F/pages/notifications/index.vue:1-240` | Se reescribe en su ruta (M11) con D22; sale `AppPageHeader`, la tarjeta del filtro y el clic en la fila | D22 |
| FE-2 | `FT/unit/guards/mock-sources.spec.ts:38` | `MAQUETACION_PAGES` suma `app/pages/notifications/index.vue` | `PM/` §6.2 |
| I-09 (1) | `F/features/administration/services/notification-type.http.ts`, `F/features/users/services/notification.http.ts` (nuevos) | Fuentes reales con `~/shared/http/contract-api`; `module` unido por coma | §13.1 |
| I-09 (1) | `F/features/users/composables/useNotifications.ts:36-153`, `F/features/users/components/NotificationPanel.vue` | La campana pasa a `notification.queries.ts` (mismas claves de consulta que la página) y valida C-F09-07 con `notificationSchema` | D17, D19 |
| I-09 (1) | `F/features/users/composables/useNotificationsPage.ts`; `F/features/users/services/user-service.ts:75-94`, `:106-109`; `F/features/users/types/notification.ts`; `F/features/users/types/requests.ts:36-40` | Se borran si ya nadie los importa (trampa 7) | §13.1 |
| I-09 (2) | `F/components/layout/menu-model.ts:210-220`; `FT/unit/guards/list-pattern-routes.ts`; `FT/unit/guards/mock-sources.spec.ts` | D25, D26 | D25, D26 |
| I-09 (2) | `F/components/app/AppPageHeader.vue`, `FT/components/app/AppPageHeader.spec.ts`; comentarios de `F/components/app/AppTable.vue:253` y `FT/components/app/AppTable.spec.ts:55` | D27 | D27 |

### 3.3 Docs

- Este plan (estado por fase), `D/planes/README.md` y la matriz `D/planes/sprint-11/seguimiento-implementacion-fase-2-2026-11-21.md`, en cada fase.
- I-09 (2): `D/qa/casos-qa2-f09-notificaciones-AAAA-MM-DD.md`, el hito en `D/contexto/estado.md` y los cambios de §10.1 que el usuario apruebe.

---

## 4. Esquema y migraciones

**`AddNotificationTypes`** (BE-1), generada con `dotnet ef` sobre lo último de `fase-2`, con este contenido esperado (nombres de columna en snake_case por la convención de `AppDbContext`):

1. **Tabla `notification_types`:** `code` (texto hasta 60, clave primaria: el nombre del enum), `name` (hasta 120, obligatorio, índice único `idx_notification_type_name_unique`), `event` (hasta 250, obligatorio), `module` (texto hasta 30, obligatorio), `send_email` y `email_editable` (booleanos, obligatorios), `created_at` (obligatorio) y `updated_at` (nulo), `timestamp with time zone`.
2. **Tabla `notification_type_roles`:** `notification_type_code` (texto hasta 60, llave foránea a `notification_types.code` con borrado en cascada) y `role` (texto hasta 20); clave primaria compuesta por los dos.
3. **Semilla (`HasData`, desde `NotificationTypeCatalog`):** las 30 filas de §1.2 con `created_at` fijo (2026-11-28 00:00 UTC) y `updated_at` nulo, y sus 32 filas de roles. «Falló el respaldo» con `send_email = false` y `email_editable = false`; los demás con `email_editable = true`.
4. **`notifications`:** columna nueva `type_code` (texto hasta 60, nula), llave foránea a `notification_types.code` (borrado restringido) con su índice. Las filas que ya existen quedan con nulo (D18).

`has-pending-model-changes` limpio al cerrar BE-1 y BE-2. BE-2 no lleva migración.

---

## 5. Pruebas

### 5.1 `Wms.Tests` (reglas puras)

| Prueba | Escenario | Fase |
| --- | --- | --- |
| `NotificationTypeCatalogTests` (nueva) | 30 tipos; cada miembro de `NotificationTypeCode` una vez, en el orden de §1.2; nombres únicos; cada tipo con al menos un rol y sin roles repetidos; solo `BackupFailed` con `EmailEditable = false`; los roles y el correo de cada tipo, escritos a mano en la prueba, iguales a §1.2 | BE-1 |
| `NotificationAudienceTests` (nueva) | Usuarios de dos roles unidos sin repetir; un inactivo fuera; correos sin repetir sin distinguir mayúsculas; sin usuarios, vacío | BE-1 |
| `NotificationTypeUpdateRulesTests` (nueva) | Cada mensaje de C-F09-02, en su orden | BE-1 |
| `NotificationEmailFormatTests` (ajustada) | El asunto lleva el nombre del tipo: «⚠️ [Atraso de Bodega] Recepción de ABC123 · depósito …» | BE-1 |
| `NotificationTypeUsageTests` (nueva, guardia de código) | Recorre `Wms.Application` y `Wms.Api`: ninguna llamada a `NotifyRoleAsync(` ni `NotifyUsersAsync(`; cada miembro de `NotificationTypeCode` aparece al menos una vez como `NotificationTypeCode.X` fuera del catálogo. Si falla, se corrige el código, no la guardia | BE-2 |

### 5.2 `Wms.IntegrationTests` (endpoints, EF y avisos)

| Prueba | Escenario | Fase |
| --- | --- | --- |
| `Notifications/NotificationTypesEndpointTests.cs` (nueva) | C-F09-01 y C-F09-02: respuesta, cada error, 403 de un usuario de Comercio Exterior, auditoría en `audit_logs` y que un error no guarda nada | BE-1 |
| `Notifications/NotificationOrchestratorByTypeTests.cs` (nueva) | `NotifyAsync` desde un *scope* del `WmsApiFactory`: roles del tipo, unión sin repetir (D13), inactivos fuera, `TypeCode` guardado, correo según el tipo, respaldo de N2, nada sin usuarios (N3), nada con `Notifications:Enabled=false` (N5); configura `Notifications:*` con `WithWebHostBuilder` como `RoleEmailRecipientsTests.cs:112-115` | BE-1 |
| `Notifications/UserNotificationsListTests.cs` (nueva) | C-F09-03: cada filtro, el orden por omisión, cada error, 403 con otro Id, `typeCode` y `module` nulos en una notificación sin tipo | BE-1 |
| `Notifications/NotificationTypeRoutingTests.cs` (nueva) | Los casos por módulo QA2-F09-011 a 021: cambiar los roles y el correo de un tipo con C-F09-02 y comprobar quién recibe el aviso y el correo (`InMemoryEmailService`); restaura el tipo al terminar | BE-2 |
| `Notifications/RoleEmailRecipientsTests.cs` (ajustada) | Las mismas cuatro esperas de P0, ahora a través del tipo `WeightModified` | BE-2 |

### 5.3 Regresión: lo que ya lee notificaciones

Siguen en verde sin cambiar sus esperas (§0.7): `Administration/BackupConcurrencyTests.cs`, `BackupFailureEmailTests.cs`; `Billing/DepletedInGraceRenewalTests.cs`, `DepositClassificationTests.cs`, `DueNoticeJobTests.cs`, `ManualPeriodCloseTests.cs`, `MerchandiseWeightBillingTests.cs`, `StorageLinkedServiceFallbackTests.cs`, `StorageRecalculationDispatchTests.cs`, `StorageTariffResolutionTests.cs`, `WeeklyRateBillingTests.cs`; `Exits/GoodsExitFlowTests.cs`; `ForeignTrade/DepositDetailStagesTests.cs`, `DispatchGuideVerificationTests.cs`, `DraftCorrectionRecalculationTests.cs`, `ProductCorrectionNoticeTests.cs`; `Notifications/ForeignTradeNotificationTests.cs`; `Warehouse/ReceptionPerEntryTests.cs`, `ReceptionShortageTests.cs`, `WarehouseDelayAlertServiceTests.cs`; `Weighbridge/EntryCorrectionTests.cs`, `EntryPerDocumentTests.cs`, `OutputInitiationTests.cs`, `ServiceRecordCorrectionTests.cs`; y en `Wms.Tests`, `Reports/TraceabilityNotificationTests.cs` (D2). `Billing/ScheduledAgreementActivationTests.cs` lo borró F07 con su servicio (`P07/` D22).

### 5.4 Vitest

| Prueba | Escenario | Fase |
| --- | --- | --- |
| `FT/unit/administration/notification-type-mocks.spec.ts` (nueva) | Los 30 tipos simulados pasan `notificationTypesResponseSchema` y repiten §1.2 (códigos, roles y correo) | FE-1 |
| `FT/components/administration/NotificationTypesPage.spec.ts` (nueva; las pruebas de página van en `FT/components/<dominio>/`, como `FT/components/warehouse/NoveltiesPage.spec.ts`) | Editar roles y correo marca cambios; «Descartar cambios» vuelve; una fila sin roles muestra «Elija al menos un rol.» y no envía; «Guardar» envía solo las filas cambiadas; «Falló el respaldo» sin interruptor; los rótulos en español | FE-1 |
| `FT/unit/users/notification-mocks.spec.ts` (nueva) | Las notificaciones simuladas pasan `notificationsResponseSchema`; la fuente simulada filtra, ordena y pagina con las reglas de C-F09-03 | FE-2 |
| `FT/components/users/NotificationsPage.spec.ts` (nueva) | Pestañas con el contador en «No leídas»; columnas; «Marcar como leída» solo en no leídas; «Marcar todas como leídas» deshabilitado sin no leídas; la fila sin clic | FE-2 |
| `FT/components/users/NotificationPanel.spec.ts` (nueva o ajustada) | La campana con la fuente real: lista de la más nueva a la más vieja, y un `ReceiveNotification` con `typeCode` y `module` invalida la lista y muestra el toast | I-09 (1) |
| Guardias (`FT/unit/guards/`) | `list-pattern`, `mock-sources` y las de `source-guards` en verde con D26 | FE-1, FE-2, I-09 (2) |

---

## 6. Casos QA

### 6.1 Parte 1 (API)

| ID | Regla de origen | Precondición | Pasos | Resultado esperado | Verificación |
| --- | --- | --- | --- | --- | --- |
| QA2-F09-001 | AF-133; D9, §1.2 | Base recién migrada | C-F09-01 como Admin; como Comercio Exterior | Admin: 30 tipos en el orden de §1.2, con los roles, el correo y `emailEditable` de la semilla, `updatedAt` nulo. CE: 403 | API (BE-1) |
| QA2-F09-002 | AF-133; D5 | — | C-F09-02 con `WeightModified` → `["Scale","Admin"]` y `sendEmail: true`; C-F09-01; leer `audit_logs` | 200 con la lista; el tipo con los dos roles (en el orden del enum) y `updatedAt`; la auditoría guarda el cambio | API (BE-1) |
| QA2-F09-003 | D3, D15; C-F09-02 | — | C-F09-02 con: lista vacía; un código dos veces; un código que no existe; `roles: []`; un rol «Supervisor»; un rol repetido; `BackupFailed` con `sendEmail: true`; y un lote con un tipo válido y otro sin roles | 400 con cada mensaje de la ficha, en su orden; en el lote, nada guardado | API (BE-1) |
| QA2-F09-004 | D10, D13, D18 | Tipo `WeightModified` con Admin y Báscula; un usuario con los dos roles, uno de Báscula inactivo, un Admin | `NotifyAsync(WeightModified, …)` desde un *scope* | Una notificación por usuario activo (el de dos roles recibe una), ninguna al inactivo; todas con `type_code = WeightModified` | API (BE-1, prueba de integración) |
| QA2-F09-005 | D14; `DEC-070` N2, N3, N5 | Lo de 004 con correos `@example.com` | `NotifyAsync` con el tipo con correo; sin correo; con los usuarios sin correo y `Notifications:AdminEmails` lleno; con los roles sin usuarios activos; con `Notifications:Enabled=false` | Un correo a los tres correos sin repetir, con «[Modificación de peso o repesaje]» en el asunto y «Notificación» en el cuerpo; sin correo; a la lista; nada; nada | API (BE-1) |
| QA2-F09-006 | D19; C-F09-03 | Usuario con notificaciones de tres módulos, leídas y no, de dos días, y una sin tipo | C-F09-03 sin filtros; con `isRead=false`; `title` con y sin tilde; `module=Warehouse,Billing`; rango de fechas; `sortField=title&sortOrder=asc`; `sortField=level`; `createdAtFrom` > `To`; `module=Foo`; con el Id de otro usuario | La más nueva primero, con `typeCode` y `module` (nulos en la sin tipo); cada filtro como dice la ficha; los 400 de la ficha; 403 | API (BE-1) |
| QA2-F09-007 | D17; C-F09-07 | — | Prueba del armado del `NotificationDto` que manda el orquestador | Lleva `typeCode` y `module` del tipo | API (BE-1, prueba unitaria o de integración) |
| QA2-F09-008 | §4 | — | `dotnet ef migrations has-pending-model-changes`; `NotificationTypeCatalogTests` | Limpio; el catálogo, el enum y §1.2 coinciden | API (BE-1) |
| QA2-F09-011 | AF-133 (H-078); n.º 1 | Usuarios de prueba Admin y Báscula con correo | Modificar el primer peso de un ciclo con la semilla; después C-F09-02 con `WeightModified` → Admin y Báscula; modificar otra vez | Primero: notificación y correo solo al Admin. Después: también a Báscula. Se restaura | API (BE-2) |
| QA2-F09-012 | n.º 3 | Depósito con un camión pesado | Anular el pesaje con la semilla; después `WeighingVoided` → Báscula con correo; anular otro | Primero: CE, sin correo. Después: Báscula, con correo; CE no. Se restaura | API (BE-2) |
| QA2-F09-013 | AF-57; n.º 4; D13, D16 | Umbrales de recepción bajos; una entrada pesada sin recibir; un usuario con CE y Bodega | `WarehouseDelayAlertService.RunOnceAsync(now)` con la semilla; después `WarehouseDelay` → Bodega sin correo, otra entrada y otra vuelta | Primero: CE y Bodega con correo; el usuario con los dos roles, una notificación y un correo. Después: solo Bodega, sin correo, desde esa vuelta. Se restaura | API (BE-2) |
| QA2-F09-014 | n.º 6 | Una entrada con lo declarado | Recepción con diferencia con la semilla; después `ReceptionDifference` → CE y Bodega, y una corrección de CE de la cantidad | CE; después CE y Bodega, con el título de la corrección. Se restaura | API (BE-2) |
| QA2-F09-015 | n.º 11 | Importación confirmada | Báscula registra un camión tardío con la semilla; después `LateTruck` → CE y Facturación | CE con correo; después también Facturación con correo. Se restaura | API (BE-2) |
| QA2-F09-016 | n.º 12 y 13 | Salida con guía emitida | Báscula pesa con otra placa; Bodega carga menos que la guía; después `ExitTransportChanged` → CE y Admin sin correo | CE con correo en los dos; después, el primero a CE y Admin sin correo, el segundo igual que antes. Se restaura | API (BE-2) |
| QA2-F09-017 | D1; n.º 8, 18, 19, 20 | Depósito con una salida en Borrador, mercancía en inventario y factura emitida | Anular el depósito con la semilla; repetir con otro depósito tras `DepositCancelledStockRemoved` → CE | CE «Depósito anulado»; Bodega «…mercancía fuera del inventario»; Facturación la factura anulada o «Depósito anulado con factura emitida», según el caso. Después, el de la mercancía llega a CE y no a Bodega. Se restaura | API (BE-2) |
| QA2-F09-018 | n.º 27; D16 | Factura aprobada que vence en dos días | `BillingJobService.NotifyUpcomingDueDatesAsync`; después `InvoiceDueSoon` sin correo y otra factura | Facturación con correo; después sin correo | API (BE-2) |
| QA2-F09-019 | n.º 28; D13 | Depósito cuya semana de ingreso no tiene tasa; un usuario con CE y Facturación | Facturar el período | CE y Facturación con correo; el usuario con los dos roles, uno solo | API (BE-2) |
| QA2-F09-020 | n.º 23 | Un depósito que factura con valor mínimo y otro con la TRM pendiente | `StorageBilledWithWarnings` → Facturación y Admin; facturar los dos | Admin recibe los dos avisos, cada uno con su título de hoy | API (BE-2) |
| QA2-F09-021 | D15; n.º 30 | Un destino de respaldo que falla | `BackupFailed` → Admin y Bodega; correr el respaldo | La notificación a Admin y Bodega; el correo de fallo, como hoy, a los Admin y a la lista (N4) | API (BE-2) |
| QA2-F09-022 | D12; §1.3 | — | Las dos órdenes de §1.3; `NotificationTypeUsageTests` | Ninguna llamada a `NotifyRoleAsync`; los 30 códigos en uso | API (BE-2) |
| QA2-F09-023 | §0.7 | — | Suite completa de integración | Verde, con las esperas de §5.3 sin cambiar (o las de D13, dichas en el reporte) | API (BE-2) |
| QA2-F09-024 | D2 | — | Una recepción cambia la etapa de un camión | La señal de Trazabilidad sigue llegando a los grupos Admin y CE, sin guardarse | API (BE-2) |
| QA2-F09-025 | D28; n.º 26 | Depósito con su factura del período ya facturada | Cambiarle el tipo de mercancía (F07) con la semilla; después `DepositChangeAffectsInvoice` → Facturación y Comercio Exterior | Facturación recibe «Depósito con factura ya facturada» y la factura no cambia; después también CE. Se restaura | API (BE-2) |

### 6.2 Integración I-09 (navegador)

| ID | Regla de origen | Precondición | Pasos | Resultado esperado | Verificación |
| --- | --- | --- | --- | --- | --- |
| QA2-F09-031 | AF-127, AF-128; D25 | Usuarios de prueba por rol | Abrir el menú como Admin y como CE; ir a `/admin/notifications` como CE | Admin ve Administración › Usuarios, Auditoría, Notificaciones, Umbrales de alertas; CE no ve Administración y la ruta lo saca | Pantalla (I-09 (2)) |
| QA2-F09-032 | AF-133; D21 | Admin | Abrir `/admin/notifications`; filtrar por «peso» y por módulo «Bodega»; ordenar por nombre | Los 30 tipos con nombre y evento, módulo, roles en chips y el interruptor; los filtros y el orden funcionan; ningún código a la vista | Pantalla (I-09 (1)) |
| QA2-F09-033 | AF-133 (H-078); D5 | Admin y un usuario de Báscula | Poner Báscula en «Modificación de peso o repesaje» y guardar; como Báscula, modificar un peso | Toast «Notificaciones guardadas.»; al recargar sigue; el usuario de Báscula recibe el toast y la fila en `/notifications`. Se restaura | Pantalla y API (I-09 (1)) |
| QA2-F09-034 | D3 | Admin | Quitar todos los roles a «Atraso de Bodega» y guardar; «Descartar cambios» | La fila marcada con «Elija al menos un rol.», nada enviado; descartar vuelve a CE y Bodega | Pantalla (I-09 (1)) |
| QA2-F09-035 | D15; PI-26 | Admin | Ver «Falló el respaldo»; hacer clic junto al interruptor de otra fila sin tocarlo | «Siempre, a los administradores», sin interruptor; el interruptor solo cambia al pulsarlo | Pantalla (I-09 (1)) |
| QA2-F09-036 | D22; AF-129 | Usuario con notificaciones leídas y no leídas | Abrir `/notifications` | Sin tarjeta de título; pestañas con el contador en «No leídas» (igual al de la campana); columnas Notificación, Módulo y Fecha; la más nueva primero | Pantalla (I-09 (1)) |
| QA2-F09-037 | D22; AF-99 | Lo de 036 | Filtrar por texto, por módulo y por rango; «Marcar como leída» en una; «Marcar todas como leídas»; hacer clic en una fila | Filtros como en C-F09-03; la marcada pasa a «Leídas» y bajan el contador y la campana; todas pasan; el clic en la fila no hace nada | Pantalla (I-09 (1)) |
| QA2-F09-038 | D7, D18 | Admin con avisos de Báscula, Bodega y Facturación | Filtrar «Módulo» en Facturación | Solo las de Facturación; las anteriores a F09, con «—», salen solo sin el filtro | Pantalla (I-09 (1)) |
| QA2-F09-039 | D19; C-F09-07 | Dos sesiones: Admin y Báscula | Báscula modifica un peso; Admin abre la campana | Toast en vivo; la campana muestra primero la más nueva; «Ver todas las notificaciones» abre `/notifications` | Pantalla (I-09 (1)) |
| QA2-F09-040 | D24 | Admin | Abrir Umbrales de alertas | El texto ya no nombra los roles | Pantalla (I-09 (1)) |
| QA2-F09-041 | D26, D27 | — | `yarn test` (guardias); `git grep AppPageHeader`; `git grep` de lo borrado en §13.1 | `/notifications` y `/admin/notifications` en `PATTERN`; `PENDING` y `MAQUETACION_PAGES` vacías; `AppPageHeader` borrado (o el motivo en el reporte); sin usos de lo borrado | Código (I-09 (2)) |
| QA2-F09-042 | `PI/` §3 | — | La lista de revisión de `PI/` §3 en las dos pantallas, en tema claro y oscuro | Cada punto con «cumple», «no aplica» o la Dn | Pantalla (I-09 (2)) |
| QA2-F09-043 | AF-57; D16 | Umbral de recepción bajo; Admin quita el correo de «Atraso de Bodega» | Esperar una vuelta del trabajo con una entrada atrasada | CE y Bodega reciben la notificación sin correo, sin reiniciar el API. Se restaura | Pantalla y API (I-09 (2)) |

---

## 7. Transición de datos

Lo de F09 en `PM/` §7.2: **semilla con un tipo por evento, con los roles y el canal de hoy** (M23). Lo hace la migración `AddNotificationTypes` con `HasData` (§4): en una base local recreada o migrada, Administración › Notificaciones arranca igual a §1.2, y en el despliegue final (M25) staging se recrea y arranca igual (M17). Las notificaciones que ya existen en una base local quedan sin tipo (D18), sin conversión (`DEC-006`). Si el usuario cambia roles en su base local durante sus pruebas, el despliegue final no los lleva: arranca con la semilla, y el Admin los vuelve a elegir en staging si quiere. El plan del despliegue final (`PM/` §7.3) lo anota en sus datos de arranque.

---

## 8. Fases por parte

La parte 1 (backend) y la parte 2 (maquetación) corren en paralelo, una por repo (M10), y cierran por separado. Cada fase cierra con las compuertas de `PM/` §6.1 o §6.2, sus casos QA, commit y push de `f2/f09-notificaciones`, el estado aquí y en la matriz, y el reporte (una fase por turno, `PM/` §6).

| Fase | Parte | Contenido | Criterio de salida | Estado |
| --- | --- | --- | --- | --- |
| BE-1 | 1 | Tipos, semilla y migración `AddNotificationTypes`; C-F09-01 y C-F09-02; C-F09-03; el orquestador por tipo y el correo con el nombre | QA2-F09-001 a 008 en PASA por API; compuertas de `PM/` §6.1 | Hecha el 2026-12-01 (BE `59a9f7a`; §8.1) |
| BE-2 | 1 | Los 34 puntos pasan a su tipo; salen los roles fijos y `NotifyRoleAsync` | QA2-F09-011 a 025 en PASA por API | Hecha el 2026-12-01 (BE `1999163`; §8.2) |
| FE-1 | 2 | Contratos, fuente simulada y P-TR-07; texto de Umbrales | Compuertas de `PM/` §6.2; lista de `PI/` §3 en P-TR-07 | Hecha el 2026-12-01 (FE `a9df87d`; §8.3) |
| FE-2 | 2 | `/notifications` con el patrón | Igual, en `/notifications` | Hecha el 2026-12-01 (FE `e9d9803`; §8.4) |
| Revisión | 2 | Revisión del usuario con la sesión simulada (§8.5) | Visto bueno o plan de ajustes ejecutado | El usuario pidió rediseñar `/notifications` con su mockup: [plan-cerrado-f2-f09-ajustes-ui-2026-12-01.md](plan-cerrado-f2-f09-ajustes-ui-2026-12-01.md), ejecutado (BE `a86f1ff`, FE `6509d8c`). Visto bueno del usuario el 2026-12-01 («Aprobado»): sigue I-09, que aplica ese plan (manda sobre D7, D22 y las fichas C-F09-03 a C-F09-07; suma C-F09-08 y C-F09-09) |
| I-09 (1) | 3 | Fuentes http, campana y casos en el navegador | QA2-F09-032 a 040 en PASA | Hecha el 2026-12-01 (BE `00de0e4`, FE `022d17f`; §13.4) |
| I-09 (2) | 3 | Menú, guardias, borrado de `AppPageHeader`, docs y fusión | QA2-F09-031, 041 a 043 en PASA; fusión en `fase-2` | Hecha el 2026-12-01 (FE `ddb9d77`; BE sin cambios); fusionada en `fase-2` (BE `8673713`, FE `c3b65db`; §13.4) |

### 8.1 Backend, fase 1 — Tipos, configuración, lectura y orquestador

- **Decisiones:** D3 a D7, D9, D10, D13 a D20.
- **Endpoints:** C-F09-01, C-F09-02, C-F09-03 y C-F09-07 (fichas §2.2; esquemas de §2.3 para comparar nombres).
- **Archivos:** §3.1, «BE-1». **Migración:** `AddNotificationTypes` (§4).
- **Pruebas:** las de BE-1 en §5.1 y §5.2.
- **Casos QA:** QA2-F09-001 a 008.
- **Notas:** antes de empezar, el inventario de §1.3 (§0.3). La semilla es la de §1.2 tal cual: si al correr el inventario un punto avisa a otro rol o con otro canal que lo que dice §1.2, detente. El `NotifyRoleAsync` viejo sigue funcionando en esta fase (los puntos no se tocan) y pasa el código del rol como nombre en el correo, como hoy. `NotificationAudience` es una clase pura; el orquestador solo junta los datos (`UserManager`, `AppDbContext`) y llama a la regla.
- **Estado:** Hecha el 2026-12-01 (BE `59a9f7a`, rama `f2/f09-notificaciones` desde `fase-2` `3614e26`; `develop` ya estaba en `fase-2`). Inventario de §1.3 al empezar y al cerrar: 34 llamadas en 25 archivos, las líneas, los roles y el correo de §1.2 sin diferencias. Migración `AddNotificationTypes` generada con `dotnet ef` y aplicada en la base local, con el contenido de §4 (30 tipos, 32 filas de roles, «Falló el respaldo» con `send_email` y `email_editable` en falso); `has-pending-model-changes` limpio. Endpoints C-F09-01, C-F09-02 y C-F09-03, y `ReceiveNotification` con `typeCode` y `module` (C-F09-07). `NotifyAsync(tipo, contenido)` lee el tipo en cada aviso y llama a `NotificationAudience`; `INotificationService.NotifyAsync(notificationName, …)` pone el nombre en el asunto y en la fila «Notificación» del cuerpo. Pruebas: `Wms.Tests` `NotificationTypeCatalogTests`, `NotificationAudienceTests`, `NotificationTypeUpdateRulesTests`, `NotificationTypeConfigureTests`, `NotificationDtoMappingTests` (QA2-F09-007) y una más en `NotificationEmailFormatTests`; `Wms.IntegrationTests` `NotificationTypesEndpointTests` (5), `NotificationOrchestratorByTypeTests` (6) y `UserNotificationsListTests` (5), con `NotificationTypeTestData.ResetNotificationTypesAsync` para dejar la semilla al empezar y al terminar cada prueba. Compuertas: `dotnet build Wms.sln` sin errores; `Wms.Tests` 3273 → 3298 y `Wms.IntegrationTests` 1120 → 1136, todas en verde; la regresión de §5.3 sin cambiar ninguna espera (D13 no movió ninguna). QA2-F09-001 a 008 en PASA por API. Notas para BE-2 e I-09: (1) el asunto lleva el nombre completo del tipo («[Atraso de Bodega (amarillo y rojo)]», no «[Atraso de Bodega]» como el ejemplo de D14); (2) hasta BE-2, los avisos que siguen por `NotifyRoleAsync` guardan la notificación sin tipo (`typeCode` y `module` nulos) y su correo nombra el rol; (3) el 400 «El Id del usuario no es valido» de C-F09-03 no se alcanza por el API, porque el controlador responde 403 antes si el Id no es el del token; (4) en C-F09-02 un `sendEmail` ausente se toma como `false` (el contrato no tiene mensaje para ese caso; el frontend siempre lo envía); (5) `NotificationTypeRoutingTests` de BE-2 puede reutilizar `ResetNotificationTypesAsync` para restaurar los tipos.

### 8.2 Backend, fase 2 — Todos los avisos por su tipo

- **Decisiones:** D1, D2, D11, D12, D16, D28.
- **Endpoints:** ninguno nuevo; el comportamiento de C-F09-02 se prueba con cada módulo.
- **Archivos:** §3.1, «BE-2». **Migración:** ninguna; `has-pending-model-changes` limpio.
- **Pruebas:** `NotificationTypeUsageTests`, `NotificationTypeRoutingTests`, `RoleEmailRecipientsTests` ajustada y la regresión de §5.3.
- **Casos QA:** QA2-F09-011 a 025.
- **Notas:** cambia los puntos por módulo y corre las pruebas de ese módulo antes del siguiente. Ningún título ni mensaje cambia. Al cerrar, las dos órdenes de §1.3 con el resultado esperado van en el reporte.
- **Estado:** Hecha el 2026-12-01 (BE `1999163`, rama `f2/f09-notificaciones` sobre BE-1 `59a9f7a`; `develop` y `fase-2` sin cambios desde BE-1). Inventario de §1.3 al empezar: 34 llamadas en 25 archivos, las de §1.2, sin diferencias. Los 34 puntos llaman a `NotifyAsync(NotificationTypeCode.X, new NotificationContent(…))` con su tipo de §1.2 (D11): `WarehouseDelayAlertService` sin `NotifiedRoles` ni su bucle, `NotifyWeekWithoutRateAsync` en una sola llamada, `DepositCancellationNotice` con `Type` en lugar de `Role`; los títulos y los mensajes no cambian. Salen `NotifyRoleAsync`, `NotifyUsersAsync` y `sendEmail` de `INotificationOrchestrator` y del orquestador, y los comentarios que nombraban el rol de destino (D12). Sin migración; `has-pending-model-changes` limpio. Inventario al cerrar: la primera orden de §1.3 no lista nada y la segunda lista los 30 códigos. Pruebas: `Wms.Tests` `NotificationTypeUsageTests` (2, guardia de código) y `DepositCancellationNoticesTests` ajustada al tipo; `Wms.IntegrationTests` `NotificationTypeRoutingTests` (13: QA2-F09-011 a 021, 024 y 025, cada una con la semilla y después con el tipo cambiado por C-F09-02, y la semilla restaurada al terminar) y `RoleEmailRecipientsTests` ajustada (las cuatro esperas de P0, ahora por `WeightModified`, con el tipo guardado y su nombre en el asunto). Compuertas: `dotnet build Wms.sln` sin errores; `Wms.Tests` 3298 → 3300 y `Wms.IntegrationTests` 1136 → 1149, todas en verde; la regresión de §5.3 sin cambiar ninguna espera (D13 no movió ninguna). QA2-F09-011 a 025 en PASA por API. Notas para I-09: (1) QA2-F09-012 se prueba con la anulación de la entrada (C-F03-37), que avisa por el mismo punto que la del pesaje (`WeighbridgeEntryVoider`); (2) en QA2-F09-017 la salida es consolidada con otro depósito: una salida de un solo depósito se cancela entera al anularlo (F3-08) y no lleva el aviso «Depósito anulado»; (3) QA2-F09-024 se prueba con un `IRealtimeNotifier` que registra las señales: la de Trazabilidad sigue yendo a los grupos Admin y Comercio Exterior, sin tipo y sin guardarse; (4) desde BE-2 toda notificación nueva lleva su tipo y su módulo, y todo correo, el nombre del tipo; las anteriores de la base local siguen sin tipo (D18).

### 8.3 Maquetación, fase 1 — Administración › Notificaciones

- **Decisiones:** D3, D5, D6, D15, D21, D23, D24.
- **Endpoints:** C-F09-01 y C-F09-02 (fichas §2.2 para los mensajes; esquemas §2.3, que se copian tal cual).
- **Archivos:** §3.2, «FE-1».
- **Pruebas:** las de FE-1 en §5.4.
- **Pantalla:** P-TR-07 (`D/levantamiento-2026-11/fase_2-mockups/transversales.html:124-138`) con D21 y su lista del wireframe, captura en el informe y la lista de `PI/` §3.
- **Notas:** la fuente simulada guarda en memoria lo que se envía, para que «Guardar» y recargar muestren el cambio dentro de la sesión. Ninguna ruta nueva en el menú.
- **Estado:** Hecha el 2026-12-01 (FE `a9df87d`, rama `f2/f09-notificaciones` desde `fase-2` `cadd56d`; `develop` ya estaba en `fase-2`). Contratos de §2.3 copiados tal cual (`notification.ts` completo y `notification-type.ts`); fuente simulada con los 30 tipos de §1.2 (32 filas de roles, diez con correo) y los mensajes de C-F09-02 en su orden, que guarda en memoria mientras la pestaña esté abierta; `/admin/notifications` con D21, en `MAQUETACION_PAGES` y sin enlazar en el menú; el párrafo de Umbrales sin los roles (D24). Pruebas de §5.4: `notification-type-mocks.spec.ts` (5) y `NotificationTypesPage.spec.ts` (7). Compuertas: `yarn build` 0; `yarn test` 1230 → 1242 (200 → 202 archivos), en verde; `yarn lint` 284 → 284 errores (71 → 71 sin la copia vieja de `.claude/worktrees/` que `eslint .` también recorre), ninguno en archivos nuevos. Probada con la sesión simulada: Admin ve los 30 tipos, filtra por texto y por módulo, guarda (toast «Notificaciones guardadas.», los roles quedan en el orden del enum y se conservan al volver a la página) y una fila sin roles queda marcada sin enviar; Comercio Exterior recibe «Acceso denegado». Lista de `PI/` §3 pasada sin excepciones nuevas. Para FE-2 e I-09: «Guardar» se deshabilita sin cambios (no hay filas que enviar y C-F09-02 rechaza la lista vacía); el error de una fila sin roles sale al pulsar «Guardar», como en Umbrales; el orden de la barra es el de `AppDataTable` («Descartar cambios», «Guardar» y luego «Limpiar filtros», que aparece solo con filtros); el tema oscuro queda para QA2-F09-042.

### 8.4 Maquetación, fase 2 — Notificaciones del usuario

- **Decisiones:** D7, D19, D22, D23.
- **Endpoints:** C-F09-03 a C-F09-06 (fichas §2.2; esquemas §2.3).
- **Archivos:** §3.2, «FE-2».
- **Pruebas:** las de FE-2 en §5.4.
- **Pantalla:** `/notifications` con D22, captura y la lista de `PI/` §3. No tiene wireframe propio: sigue P-TR-02 (`transversales.html:44-58`) y la barra con pestañas de la cola de Báscula.
- **Notas:** la campana no se toca en esta fase (la sesión simulada la apaga, `useNotifications.ts:45-56`): pasa a la fuente nueva en I-09 (1). La página usa los datos simulados para el usuario de la sesión simulada, con avisos de varios módulos, leídos y no leídos, y uno sin tipo.
- **Estado:** Hecha el 2026-12-01 (FE `e9d9803`, rama `f2/f09-notificaciones`, sobre FE-1 `a9df87d`; `develop` y `fase-2` sin cambios desde FE-1). `/notifications` reescrita en su ruta con D22: `AppDataTable` en modo `server`, sin `AppPageHeader` ni la tarjeta del filtro; pestañas «No leídas» (por omisión, con el contador de C-F09-04 en un `Badge`), «Leídas» y «Todas» en `?estado=` (la de omisión no se escribe en la URL, como `?estado=` de la cola de Báscula); «Marcar todas como leídas» a la derecha, deshabilitado sin no leídas; columnas «Notificación» (icono del nivel con su nombre en el tooltip, título en negrita si no está leída y el mensaje debajo), «Módulo» (filtro de varios módulos, «—» sin tipo) y «Fecha» (rango), con orden en las tres y `createdAt desc` al abrir; «Marcar como leída» con `AppRowActions` solo en las no leídas; la fila sin clic; sin «Exportar» ni drawer. Fuente intercambiable `notification.source.ts` (lista, contador y las dos marcas, siempre con el Id del usuario), simulada con las reglas de C-F09-03 en memoria y 28 avisos ficticios de los seis módulos (10 no leídos, uno sin tipo, D18); consultas en `notification.queries.ts` bajo el prefijo `['notifications']`, que también invalidan el contador de la campana de hoy. La página entra a `MAQUETACION_PAGES`; menú, campana y guardias de listado sin cambios. Pruebas de §5.4: `notification-mocks.spec.ts` (8) y `NotificationsPage.spec.ts` (6). Compuertas: `yarn build` 0; `yarn test` 1242 → 1256 (202 → 204 archivos), en verde; `yarn lint` 284 → 284 errores (433 → 432 avisos), ninguno en archivos nuevos. Probada con la sesión simulada con `?roles=Admin` y `?roles=ForeignTrade`: pestañas y contador, marcar una y todas, filtro de texto sin tildes, de módulos y orden; lista de `PI/` §3 pasada sin excepciones nuevas (la única, la de D7). Para I-09: (1) la sesión simulada no consulta el usuario al API, así que `MOCK_SESSION_USER` (`F/shared/mocks/session.ts`) suma un `id` ficticio y `useNotificationUserId` lo usa solo con la sesión simulada; (2) la fuente http une `module` con coma (la consulta lo lleva como lista); (3) las consultas invalidan además `['notifications-unread-count']`, la clave de la campana de hoy, que sobra cuando la campana pase a `notification.queries.ts`; (4) la columna «Acciones» se ve vacía en «Leídas» (`AppDataTable` la pinta siempre que la página da el slot); (5) en la sesión simulada el menú sigue pidiendo `billing/pending/counts` al API (error de CORS en la consola, de F08, no de esta página).

### 8.5 Revisión del usuario (después de FE-2)

Con FE-1 y FE-2 cerradas y con push, el usuario revisa las pantallas en `yarn dev` con la sesión simulada antes de I-09: `/admin/notifications` con `?roles=Admin`, y `/notifications` con `?roles=Admin` y con `?roles=ForeignTrade`. Si pide ajustes, van en un plan de ajustes de la maquetación y se ejecutan en `f2/f09-notificaciones` antes de I-09. El agente de maquetación, al cerrar FE-2, le dice al usuario qué rutas abrir y con qué roles.

---

## 9. Riesgos

| # | Riesgo | Mitigación |
| --- | --- | --- |
| R1 | `fase-2` avanza después de la revisión del 2026-12-01 y agrega, mueve o quita un aviso | Inventario de §1.3 al empezar cada fase de backend (§0.3), con parada si algo no coincide; la guardia `NotificationTypeUsageTests` |
| R2 | El backend de F09 toca 25 archivos de todos los módulos (`PM/` R9) | Va cuando el backend no tiene otra feature en curso (§0.2); BE-2 cambia por módulo y corre sus pruebas antes de seguir |
| R3 | Un punto deja de avisar a quien avisaba | La semilla repite §1.2; la regresión de §5.3 y los casos 011 a 024; el compilador exige un tipo en cada llamada |
| R4 | D13 cambia cuántos avisos recibe un usuario con dos roles | Es el efecto buscado; la prueba que contaba dos se ajusta y se dice en el reporte (§0.7) |
| R5 | El Admin suma roles y llegan más correos | Es su decisión en P-TR-07; `Notifications:Enabled=false` sigue apagando todo el correo (N5) |
| R6 | Leer el tipo en cada aviso (el trabajo de Bodega corre cada minuto) | Una consulta `AsNoTracking` a una tabla de 30 filas; sin caché, para que un cambio rija en el aviso siguiente (D16) |
| R7 | Dos Admin guardan a la vez | Gana el último por tipo; la auditoría guarda los dos |
| R8 | El contenido de SignalR cambia | Los campos nuevos son nulos donde no aplican; la campana valida con `safeParse` y solo invalida si no pasa (C-F09-07) |
| R9 | `AppPageHeader` vuelve a tener otro uso antes de I-09 | Confirmado el 2026-12-01 que solo lo usa `/notifications`; I-09 (2) lo comprueba otra vez con `git grep` y no lo borra si hay otro uso (D27) |
| R10 | La campana cambia de orden (la más nueva primero) | Es lo que pidió el usuario (D7, D19); QA2-F09-039 |
| R11 | «Discrepancia en validación de depósito» no tiene pantalla que la dispare | Se prueba por API (el endpoint existe, `ForeignTradeController.cs:133`); su tipo queda configurable como los demás |
| R12 | Videos, manuales y guía de operarios no hablan de Administración › Notificaciones | Lista en el despliegue final (`PM/` R13) |

---

## 10. Fuera de alcance

- Preferencias de cada usuario (qué avisos recibe o por qué canal): ni AF-133 ni `P0/` las piden (`A/` §3.4).
- Avisos nuevos (por ejemplo, uno de factura vencida, que hoy no existe) y cambios en los títulos o mensajes de los avisos.
- Avisos por WhatsApp o por otro canal.
- La señal de Trazabilidad (D2), los métodos tipados sin llamadores de `INotificationService` y el correo de fallo del respaldo (`DEC-070` N4).
- Los umbrales de Bodega y sus reglas (F04): F09 solo configura quién recibe sus avisos.
- Borrar `AppTable` (`F/components/app/AppTable.vue`), que no tiene usos en `app/` desde F07 y F08: F09 solo corrige su comentario (D27).
- Staging, el despliegue final (se planea mientras corre F09, `PM/` §7.3) y estimar esfuerzo.

### 10.1 Cambios al hub (aprobados con el plan el 2026-11-28; los aplica I-09 (2))

1. **`D/contexto/convenciones-tecnicas.md` §6**, el párrafo «**Destinatarios de los avisos por correo**» pasa a:

   > **Destinatarios de los avisos** (`DEC-070`; plan de F09): cada aviso tiene un tipo de notificación (`NotificationTypeCode`, tabla `notification_types`) con sus roles y su correo, que el Admin configura en Administración › Notificaciones (AF-133). `NotificationOrchestrator.NotifyAsync(tipo, aviso)` toma los usuarios activos de los roles del tipo, sin repetir: una notificación en la aplicación y, si el tipo lleva correo, un correo por persona (`NotificationRecipients`, en `Wms.Infrastructure/Services/`). `Notifications:AdminEmails` es solo respaldo, para cuando ninguno tiene correo; sin usuarios activos no se envía nada. Un aviso nuevo suma su código al enum y su fila a `NotificationTypeCatalog`, con migración. El correo de fallo del respaldo y los métodos tipados sin llamadores de `INotificationService` siguen con su regla propia.

   Y en la tabla de trabajos, la fila de `WarehouseDelayAlertService` dice «avisa «Atraso de Bodega» a los roles de su tipo (de inicio, CE y Bodega)» en lugar de «avisa «Atraso de Bodega» a CE y Bodega».
2. **`D/contexto/convenciones-tecnicas.md` §3**, «Páginas que no son listados», viñeta «Guardia»: al final, «`AppPageHeader` se borró en F09, con su último uso (`/notifications`).» Solo si D27 lo borró.
3. **`D/contexto/decisiones.md`**, al final de `DEC-070`, una viñeta nueva:

   > - **Precisada por F09** (2026-11-28; `planes/sprint-11/f09-notificaciones/plan-cerrado-f2-f09-notificaciones-2026-11-28.md`, D3, D4 y D13): el rol destino de cada aviso sale de su tipo de notificación, que el Admin configura en Administración › Notificaciones (AF-133); un tipo tiene al menos un rol, y un usuario que tiene varios roles del tipo recibe un solo aviso y un solo correo.

---

## 11. Prompts por parte

- Parte 1 (backend): [prompt-f2-f09-notificaciones-backend-2026-11-28.md](prompt-f2-f09-notificaciones-backend-2026-11-28.md), rama `f2/f09-notificaciones` del backend.
- Parte 2 (maquetación): [prompt-f2-f09-notificaciones-maquetacion-2026-11-28.md](prompt-f2-f09-notificaciones-maquetacion-2026-11-28.md), rama `f2/f09-notificaciones` del frontend.
- Parte 3 (I-09): [prompt-f2-f09-notificaciones-integracion-2026-11-28.md](prompt-f2-f09-notificaciones-integracion-2026-11-28.md), las dos ramas.
- Planificador: [prompt-f2-f09-notificaciones-planificador-2026-11-28.md](prompt-f2-f09-notificaciones-planificador-2026-11-28.md).

I-08 está fusionada en `fase-2` desde el 2026-12-01: las partes 1 y 2 se lanzan ya, en paralelo, cada una en su repo; I-09, después de la revisión del usuario (§8.5).

---

## 12. Mensajes de commit sugeridos

Cada uno termina con la línea de coautoría que indique la sesión.

- BE-1: `feat(notificaciones): tipos de notificación con roles y correo configurables, semilla con los de hoy y lectura filtrada (DEC-080, F09)`
- BE-2: `feat(notificaciones): todos los avisos salen por su tipo; se retiran los roles fijos del código (DEC-080, F09)`
- FE-1: `feat(administracion): maqueta de Administración › Notificaciones (DEC-080, F09)`
- FE-2: `feat(notificaciones): maqueta de Notificaciones con el patrón de listado (DEC-080, F09)`
- I-09 (1): `feat(notificaciones): tipos de notificación, notificaciones del usuario y campana contra el API (DEC-080, F09, I-09)`
- I-09 (2): `feat(notificaciones): menú de Administración, guardias y retiro de AppPageHeader (DEC-080, F09, I-09)`
- Fusión: `merge: F09 «Notificaciones configurables» en fase-2 (DEC-080, DEC-081)`

---

## 13. Integración I-09 (parte 3)

I-09 ocupa los dos repos, en `f2/f09-notificaciones`, después de la revisión del usuario (§8.5). Dos fases, una por turno. El backend no debería cambiar en I-09; si un caso lo exige, el cambio va con su prueba y se dice en el reporte.

### 13.1 I-09 (1) — Fuentes http, campana y casos en el navegador

- **Fuentes http** (`PM/` §5.2, con `~/shared/http/contract-api`): `F/features/administration/services/notification-type.http.ts` (C-F09-01, C-F09-02) y `F/features/users/services/notification.http.ts` (C-F09-03 a C-F09-06; `module` unido por coma). Cada `*.source.ts` cambia su línea activa; sus simuladas pasan a `FT/fixtures/administration/` y `FT/fixtures/users/` (como I-04 e I-05) y las pruebas las inyectan con `vi.mock`; las dos fuentes entran a `INTEGRATED_SOURCES` y sus páginas salen de `MAQUETACION_PAGES` (`FT/unit/guards/mock-sources.spec.ts`).
- **Campana:** `useNotifications.ts` y `NotificationPanel.vue` pasan a `notification.queries.ts` (las mismas claves que la página, así una mutación refresca las dos) y validan C-F09-07 con `notificationSchema` (D17). El toast no cambia.
- **Se borra** (cada uno después de `git grep` de quién lo importa, trampa 7): `F/features/users/composables/useNotificationsPage.ts`; los métodos de notificaciones de `F/features/users/services/user-service.ts` (`:75-94` y su retorno `:106-109`); `F/features/users/types/notification.ts` y `IGetNotificationsQuery` (`F/features/users/types/requests.ts:36-40`) si ya nadie los usa.
- **Casos QA:** QA2-F09-032 a 040 en el navegador, contra el backend local de la rama, con usuarios de prueba por rol (sus contraseñas no se copian).
- **Lista de revisión** de `PI/` §3 en las dos pantallas, en el navegador.
- **Commit y push** de los dos repos.

### 13.2 I-09 (2) — Menú, guardias, borrado, docs y fusión

- **Menú** (D25): `F/components/layout/menu-model.ts:195-203`.
- **Guardias** (D26): `/notifications` y `/admin/notifications` en `PATTERN`; `PENDING` vacía y, si F07 y F08 ya sacaron los suyos, `PENDING_FEATURES` vacía; `MAQUETACION_PAGES` vacía.
- **`AppPageHeader`** (D27), con `git grep` antes.
- **Casos QA:** QA2-F09-031 y 041 a 043; QA2-F09-042 es la lista de `PI/` §3 en las dos pantallas, en tema claro y oscuro.
- **Docs:** los casos QA de §6 se copian con su resultado a `D/qa/casos-qa2-f09-notificaciones-AAAA-MM-DD.md` (formato de `D/qa/casos-qa2-f06-salidas-2026-11-27.md`); el hito en `D/contexto/estado.md`; los cambios al hub de §10.1, solo los que el usuario apruebe; el estado en este plan, `D/planes/README.md` y la matriz (§2.2 y §2.3).
- **Fusión** de `f2/f09-notificaciones` en `fase-2` en los dos repos, con `--no-ff`, y push.
- **Aviso al usuario** (`PM/` §6.4): con I-09 en `fase-2`, F01 a F09 están integradas y la implementación de la fase 2 está completa para sus pruebas en local. El agente le dice qué probar de F09 (Administración › Notificaciones y `/notifications`) y le recuerda los pasos siguientes: sus pruebas sobre `fase-2`, con su visto bueno la fusión de `fase-2` en `develop`, y el despliegue final con su «sí» (M25).

### 13.3 Criterio de salida

- Las compuertas de `PM/` §6.3 en los dos repos.
- QA2-F09-031 a 043 en PASA en el navegador, y QA2-F09-001 a 025 siguen en PASA (la suite de integración en verde).
- Ningún import de `mocks/` de F09 fuera de las pruebas; las carpetas `mocks/` de F09, borradas.
- `git grep` sin usos de lo borrado.

### 13.4 Estado

- **I-09 (1): hecha el 2026-12-01** (BE `00de0e4` sobre AUI-BE `a86f1ff`; FE `022d17f` sobre AUI-FE `6509d8c`; `develop` y `fase-2` sin cambios desde la base, así que no hubo fusión previa). Inventario de §1.3 al empezar: la primera orden no lista nada y la segunda, los 30 códigos.
  - **Fuentes http:** `notification-type.http.ts` (C-F09-01, C-F09-02) y `notification.http.ts` (C-F09-03 a C-F09-06, y C-F09-08 y C-F09-09 del plan de ajustes, con `module` y `severity` separados por coma), con `~/shared/http/contract-api`; las dos `*.source.ts` en la real; sus simuladas en `FT/fixtures/administration/` y `FT/fixtures/users/`, inyectadas con `vi.mock`; las carpetas `mocks/` de las dos features, borradas; las dos fuentes en `INTEGRATED_SOURCES` y `MAQUETACION_PAGES` vacía.
  - **Campana (D17, D19):** `useNotifications.ts` usa `notification.queries.ts` (`useBellNotifications`, clave `['notifications', 'bell', id]`, las 15 más recientes; el contador y las marcas de la página), así una marca en una refresca la otra; `ReceiveNotification` se valida con `notificationSchema` y, si no pasa, solo refresca. La sesión simulada no consulta notificaciones (sale el `id` ficticio de `MOCK_SESSION_USER` que usó FE-2).
  - **Borrado** (cada uno tras `git grep`): `useNotificationsPage.ts`, `F/features/users/types/notification.ts`, `IGetNotificationsQuery`, los métodos de notificaciones de `user-service.ts` y la clave `['notifications-unread-count']`.
  - **Cambio del backend** (§13: lo exigió QA2-F09-039): SignalR usaba el protocolo JSON por omisión y mandaba `level`, `typeCode` y `module` como números, así que la campana no habría pasado el esquema ni mostrado el toast. `B/Wms.Api/Program.cs` suma `AddJsonProtocol` con `JsonStringEnumConverter` (enums como texto, como C-F01-00); prueba `RealtimeNotificationPayloadTests`. Trazabilidad no cambia (solo lee `relatedEntityType`).
  - **Casos en el navegador** (API de la rama en 5281, usuarios de prueba Admin y Báscula): QA2-F09-032 a 040 en PASA; 036 a 039 con la forma del plan de ajustes (§3, última nota): pestaña «Todas», búsqueda y chips, elegir la fila para marcarla, «Marcar como no leída», y el módulo en la fila y en el panel («—» sin tipo) en lugar del filtro por módulo. En 033 y 039 el peso lo modificó Báscula por el API (C-F03 `first-weight-modify`) con el navegador en la sesión que recibe: toast en vivo, la fila en `/notifications`, la campana con la más nueva primero y «Ver todas las notificaciones». Restaurados al terminar: «Modificación de peso o repesaje» solo con Administrador y con correo, y el peso del ciclo de prueba. Evidencias en `evidencias-i09-1/`.
  - **Lista de `PI/` §3** en las dos pantallas, con datos reales, en tema claro y oscuro: sin excepciones nuevas. En `/notifications`, las de QA2-F09AU-009 (D1, D6 y D8 del plan de ajustes); el ítem de menú (punto 22) es de I-09 (2).
  - **Compuertas:** `dotnet build Wms.sln` sin errores; `Wms.Tests` 3314 → 3314 y `Wms.IntegrationTests` 1152 → 1153, en verde (dos corridas anteriores dieron una falla intermitente distinta cada vez, `NotificationTypeRoutingTests.LateTruck_…` y `GuideManifestTests.DepositWithTrucks_…`, que pasan solas; la tercera, completa en verde); `yarn build` 0; `yarn test` 1264 → 1264 (204 archivos), en verde; `yarn lint` 284 → 279 errores (432 → 432 avisos), ninguno en archivos nuevos.
  - **Para I-09 (2):** `typeName` sigue nulo en `ReceiveNotification` (`NotificationOrchestrator.MapToDto`; la campana no lo usa). En tema oscuro, el menú lateral con `menuTheme: light` no se lee: es el marco de la app, no F09.
- **I-09 (2): hecha el 2026-12-01** (FE `ddb9d77` sobre I-09 (1) `022d17f`; el backend no cambió: sigue en `00de0e4`; `develop` y `fase-2` sin cambios desde la base, así que no hubo fusión previa). Inventario de §1.3 sin cambios desde I-09 (1) (el backend no se tocó).
  - **Menú (D25):** Administración con «Usuarios», «Auditoría», «Notificaciones» (`/admin/notifications`, `fa-bell`) y «Umbrales de alertas»; comentario de `menu-model.ts` al día; la prueba del menú (`app-menu.spec.ts`) espera el ítem nuevo.
  - **Guardias (D26):** `/admin/notifications` y `/notifications` en `PATTERN`; `PENDING` y `PENDING_FEATURES` vacías (F03 ya no tenía pendientes); `MAQUETACION_PAGES` ya estaba vacía. Por D1 del plan de ajustes (`DEC-002`), `/notifications` entra también a `LIST_DETAIL` (lista con panel): D26 decía que no se tocaba, pero la guardia de `PATTERN` pide `AppDataTable` salvo en esa lista; su motivo nombra el plan de ajustes.
  - **`AppPageHeader` (D27):** `git grep` sin usos en `app/` (solo los comentarios de `AppTable.vue` y `AppTable.spec.ts`, y el README del frontend): se borraron `AppPageHeader.vue` y `AppPageHeader.spec.ts`; los comentarios y el README (que además nombraba la guardia vieja `page-header.spec.ts`) quedan al día; las guardias de `list-pattern.spec.ts` se quedan.
  - **Casos en el navegador** (API de la rama en 5281, usuarios de prueba Admin y Comercio Exterior): QA2-F09-031, 041, 042 y 043 en PASA. En 043, Admin apagó el correo de «Atraso de Bodega» en la pantalla y puso el umbral de recepción en 1 y 2 min; la vuelta siguiente, sin reiniciar el API, avisó siete recepciones abiertas en rojo a cada usuario activo de CE y de Bodega (el de los dos roles, siete: D13), con el tipo sin correo. Restaurados: umbrales vacíos y el correo del tipo encendido. Evidencias en `evidencias-i09-2/`.
  - **Lista de `PI/` §3** en las dos pantallas, con datos reales, en claro y oscuro: sin excepciones nuevas (las de `/notifications` son D1, D6 y D8 del plan de ajustes); el detalle punto por punto, en la nota 2 de `D/qa/casos-qa2-f09-notificaciones-2026-12-01.md`.
  - **Compuertas:** `dotnet build Wms.sln` sin errores; `Wms.Tests` 3314 → 3314 y `Wms.IntegrationTests` 1153 → 1153, en verde; `yarn build` 0; `yarn test` 1264 → 1260 (204 → 203 archivos; salen las cuatro pruebas de `AppPageHeader`), en verde; `yarn lint` 279 → 279 errores (432 → 432 avisos), ninguno en archivos tocados.
  - **Docs:** casos en `D/qa/casos-qa2-f09-notificaciones-2026-12-01.md` (con los del plan de ajustes); hito en `D/contexto/estado.md`; los tres cambios al hub de §10.1 (`convenciones-tecnicas.md` §6 y §3, y `DEC-070` en `decisiones.md`); prompt de integración «Ejecutado»; estado aquí, en `D/planes/README.md` y en la matriz.
  - **Fusión** de `f2/f09-notificaciones` en `fase-2` con `--no-ff` y push, en los dos repos: BE `8673713`, FE `c3b65db`. Con I-09 en `fase-2`, F01 a F09 están integradas (`PM/` §6.4).

---

## 14. Revisión contra `fase-2` (2026-12-01)

Con F07 (y su rediseño, `DEC-084` a `DEC-086`) y F08 (con sus dos rondas de ajustes, `DEC-087` y `DEC-088`) integradas en `fase-2` (BE `3614e26`, FE `cadd56d`), pedido del usuario: «F08 terminó, actualiza el plan para iniciar con la ejecución de las fases».

- **Inventario (§1.3):** 34 llamadas en 25 archivos, todas con su tipo de §1.2. F07 borró `AgreementActivationService` (§1.2.2), como estaba previsto. Ninguna llamada nueva: el único llamador nuevo de un ayudante es `DepositClassificationService.cs:105` (F07, tipo de mercancía), que usa `NotifyBillingWarningsAsync` y cae en los tipos n.º 23 y 28. Ningún rol ni canal cambió.
- **Títulos:** F08 D22 ya cambió el final del aviso de TRM pendiente («…antes de facturar.»), y D56 de su ronda 2 sumó «Depósito con factura ya facturada» al aviso de recálculo: el tipo n.º 26 pasa a `DepositChangeAffectsInvoice` (D28) y su caso QA es QA2-F09-025.
- **Líneas remapeadas** a la base nueva: §1.2 (n.º 5, 6, 11, 17, 20, 22 a 28), D11, D12, D25 a D27, §1.6, §2.2 (C-F09-07), §3.1, §3.2.
- **Frontend:** `/notifications` es el único uso de `AppPageHeader` (D27); `PENDING` solo tiene `/notifications`, `PENDING_FEATURES` es `["F03", "F09"]` y `TITLE_CARD_PENDING` está vacía (D26); hay una lista nueva, `LIST_DETAIL` (`DEC-088`), que F09 no toca. Las excepciones de `DEC-088` (lista con panel, chips, detalle en página) valen solo en Facturación: las dos pantallas de F09 siguen D21 y D22. `AppTable` quedó sin usos (§10).
- **Pruebas de regresión (§5.3):** suma `Billing/DepositClassificationTests.cs`; `ScheduledAgreementActivationTests.cs` ya no existe.
- **Sin cambios:** el orquestador, `INotificationService`, `NotificationService`, la entidad `Notification`, los endpoints de notificaciones del usuario, la campana, `/notifications`, Umbrales de alertas y los trabajos que avisan (salvo el de convenios, que se fue). Las decisiones D1 a D27 siguen igual.

