# Plan cerrado — Sprint 12 · f09 Alertas y acciones visibles

> **Fecha:** 21 de diciembre de 2026. **Estado:** Aprobado por el usuario el 2026-12-21 («Apruebo el plan»).
> **Origen:** `DEC-126`; plan maestro de implementación (`planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md`, `DEC-127`), fila f09 de §2, choques de §2.1, §7 y M-202, M-203, M-210 y M-221; RQ-249 a RQ-253; AF-290 a AF-298 (`levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md` §2.8); respuestas del usuario a este plan (2026-12-21, D1 a D4).
> **Base:** BE `develop` `410dcf2c` · FE `develop` `5ec4a07a` · docs `main` `3c12159`. Rama: `s12/f09-alertas-acciones` en los dos repos.
> **Partes:** BE · FE · I. **Migraciones:** `AddSentNotificationEmails`. **Lote:** L3 (`v1.0.0-rc.12`), con f07 y f08. Orden de fusión: f07 → f08 → f09; f09 es el último del lote. Tras su fusión se corta `s12/l3-cierre` (M-221), que no es parte de este frente.
> **Rutas:** relativas a `code_workspace/`. Prefijos: `B/` = `Backend/wms-api/`; `F/` = `Frontend/wms/app/`; `FT/` = `Frontend/wms/test/`; `D/` = `docs/`; `A/` = el análisis (`D/levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md`). Las citas `archivo:línea` son de la base de arriba.

---

## 0. Instrucciones para el ejecutor

- **Lecturas mínimas:** `D/README.md`, el `AGENTS.md` de tu repo, `D/procesos/flujo-de-trabajo-agentes.md`, del plan maestro §1, §5 y §6, y de este plan §0, §2, §3 y la fila de tu fase en §9. El resto, por secciones, cuando tu fase lo cite.
- **Cuándo empieza:** cuando f08 esté en `develop`. f07 y f08 tienen plan aprobado, pero su código aún no está en `develop`, y los dos cambian archivos cercanos: antes de editar, pasa §1.7.
- **Rama y git (§5.2 del plan maestro):** `s12/f09-alertas-acciones` sale de `develop`. Al empezar cada fase, `git fetch` y fusiona `develop` en la rama. Nunca `stash`, `reset` ni `push --force`.
- **Citas:** confirma con grep cada `archivo:línea` que use tu fase. Si solo cambió el número de línea, sigue y anótalo en el registro. Si el código cambió de forma de un modo que §1.7 no prevé, **detente y pregunta** con todas las dudas en un solo mensaje.
- **Migraciones:** una sola, con `dotnet ef` y solo contra la base local, después de traer `develop`. No edites a mano la migración ni el snapshot. `dotnet ef migrations has-pending-model-changes` debe salir limpio al cerrar.
- **`DEC-002`:** si un caso borde choca con una Dn, gana la Dn; se aplica y se menciona en una línea.
- **Sin credenciales ni datos de personas reales** en código, pruebas, informes ni commits (`DEC-007`).
- **Staging:** no se toca ni se consulta (S9). El despliegue del L3 lo hace la sesión que orquesta, con el «sí» del usuario.

## 1. Estado actual

### 1.1. Correo de las alertas de Bodega (RQ-249)

| Pieza | Hoy | Cita |
| --- | --- | --- |
| Revisión | Cada minuto arma un candidato por camión en recepción (`RecordId` = la entrada, `WarehouseStorageEntry`) y uno por salida en cargue o en salida de patio (`RecordId` = la salida, `GoodsExit`) | `B/Wms.Application/Warehouse/Alerts/WarehouseDelayAlertService.cs:40-76` |
| No repetir | Una fila por registro, Id, inicio del reloj y nivel en `warehouse_delay_alerts`; avisa solo quien logra insertarla | `WarehouseDelayAlertService.cs:80-143`; `B/Wms.Infrastructure/Persistence/Configurations/Warehouse/WarehouseDelayAlertConfiguration.cs:25-27` |
| Aviso | Amarillo (`Warning`) y rojo (`Error`) llaman al mismo `NotifyAsync`; los dos mandan correo | `WarehouseDelayAlertService.cs:145-157` |
| Reloj nuevo | Si la salida se reabre y se confirma, o si cambia la fecha del pesaje, el inicio es otro: sale otra fila, otro aviso y otro correo | `B/Wms.IntegrationTests/Warehouse/WarehouseDelayAlertServiceTests.cs` (`ReopenedAndConfirmedExit_NewClock_NewAlert`) |
| Tipo | «Atraso de Bodega (amarillo y rojo)», con correo, a Bodega y Comercio Exterior | `B/Wms.Domain/Notifications/NotificationTypeCatalog.cs:46-48` |

Una salida reabierta puede cambiar de tipo y pasar de cargue a salida de patio: el Id es el mismo y el registro vigilado cambia.

### 1.2. Correo de «Semana sin tasa registrada» (RQ-250)

- `NotifyWeekWithoutRateAsync` avisa por depósito cada vez que se calcula con la tasa de respaldo, sin control de repetidos (`B/Wms.Application/Billing/Common/Services/StorageBillingNotifier.cs:280-306`). La llama `NotifyWarningsAsync` (`:330-340`), y a esta, `NotifyBillingWarningsAsync` (`:314-328`).
- `NotifyBillingWarningsAsync` ya recibe `DateOnly? trmDate`. Comprobado: también con la tasa de respaldo es el **día de ingreso en Colombia** (`WarehouseStorage.ApplyTrmDecision`; `StorageBillingService.cs:97`). Con esa fecha se sabe cuál es la semana, sin otra consulta. Hoy no se la pasa a `NotifyWarningsAsync`.
- Llamadores, todos después del commit; ninguno cambia: `OpenMigratedBillingCommand.cs:118`, `DepositClassificationService.cs:110`, `ConfirmStorageDepositHandler.cs:104`, `StorageRecalculationTrigger.cs:263`, `:286`, `:394`, `:421`, `CloseStoragePeriodsHandler.cs:82` y `BillingJobService.cs:266`.
- El lunes y el domingo de una fecha: `WeeklyRateFromTrmRules.MondayOf` y `SundayOf` (`B/Wms.Domain/Services/WeeklyRateFromTrmRules.cs:15`, `:19`).

### 1.3. Cómo se manda un correo de aviso

- `NotificationOrchestrator.NotifyAsync` lee el tipo, junta los usuarios, guarda las notificaciones, avisa en tiempo real y, si el tipo lleva correo, llama a `INotificationService.NotifyAsync` (`B/Wms.Api/Services/NotificationOrchestrator.cs:42-108`; el correo, `:92-102`). El contenido es `NotificationContent` (`B/Wms.Application/Common/Interfaces/NotificationContent.cs:9-14`).
- `NotificationService.NotifyAsync` arma el asunto y el cuerpo, con «Entidad Relacionada» e «ID», y **no dice si el correo salió** (`B/Wms.Infrastructure/Services/NotificationService.cs:518-627`). Vuelve sin error en cuatro casos: notificaciones apagadas (`:527`), sin destinatarios (`:609-615`), falla del SMTP (`:623-626`, solo log) y SMTP sin configurar.
- El último caso lo resuelve `EmailService.SendEmailToMultipleAsync`: sin `Email:SmtpHost`, registra una advertencia y vuelve (`B/Wms.Infrastructure/Services/EmailService.cs:133-181`).
- Implementan `IEmailService`: `EmailService`, `InMemoryEmailService` (`B/Wms.IntegrationTests/Infrastructure/TestDoubles.cs:8-39`) y `CapturingEmailService` (`B/Wms.Tests/Common/WmsCultureTests.cs:174-192`). Llaman a `SendEmailToMultipleAsync`: `NotificationService.cs:617` y `:641`, `AdjustInventoryCommandHandler.cs:180` y `BackupFailureMailer.cs:50`.
- Precedente de inserción sin duplicado: `ON CONFLICT … DO NOTHING` en `B/Wms.Application/Common/Services/DocumentNumberGenerator.cs:24-28`.

### 1.4. Acciones de las tablas (RQ-251)

| Tabla | Hoy | Cita |
| --- | --- | --- |
| Componente común | Con más de tres acciones posibles por tabla, todas al ⋮; sin ninguna visible, no hay ⋮. Dos formas: `inline` (solo icono) y `stacked` (tarjeta del celular, con texto) | `F/components/app/AppRowActions.vue:53-190`; `F/types/app-row-actions.ts:24-34` |
| Historiales de Báscula (Entradas, Salidas y Solo báscula) | Seis acciones, todas en el ⋮. La fila anulada va sin ⋮ (f01, D45). «Repesar» y «Cerrar sin repesaje» nunca salen a la vez | `F/features/weighbridge/components/WeighbridgeHistoryActions.vue:41-55`, `:76`; `B/Wms.Application/Weighbridge/Common/Services/WeighbridgeEntryView.cs:134-151` |
| CE › Salidas | Ocho acciones, todas en el ⋮, incluida «Ver» | `F/features/exits/composables/useExitActions.ts:58-101`; `F/features/exits/components/ExitListTable.vue:132`, `:240`, `:265-269` |
| Facturas y Archivadas | Componente propio: «Pagar ▾» a la vista si hay saldo, y ⋮ con lo demás. La misma página sirve a las dos, con `scope` | `F/features/billing/components/invoice-table/InvoiceTableRowActions.vue:20-83`; `InvoiceTablePage.vue:81`, `:359`; `F/features/billing/utils/invoice-action-rules.ts:82-150` |

- `exitActions` alimenta tres lugares: CE › Salidas, la etapa Salidas del depósito (`F/features/foreign-trade/components/DepositExitsStage.vue:83-86`, `:221`) y el menú del panel de la salida (`F/features/exits/components/ExitDetailDrawer.vue:33-60`). Los tres abren el mismo formulario con «Editar».
- Ninguna de las tablas de RQ-251 tiene tarjetas en el celular (PI-33: solo Vigilancia y Bodega). A 375 px la tabla se desplaza de lado. Facturas y Archivadas fijan la columna de acciones a la derecha (`InvoiceTablePage.vue:213`, `sticky-actions`).
- «Espera su N.º SIIGO» ya es una regla: `isPaidCashSaleToIssue` (`invoice-action-rules.ts:82-89`), la de contado, fiscal, sin número y sin aprobar, Pagada o con Pago parcial.

### 1.5. «Finalizar montacargas» (RQ-252)

Tres acciones, así que se ven como botones: `F/pages/warehouse/receptions/index.vue:70-75`. Ninguna lleva severidad. En la tabla salen grises (`AppRowActions.vue`, `action.severity ?? 'secondary'`); en la tarjeta del celular salen con el color primario, porque ahí se pasa `action.severity` sin valor por omisión. `AppRowAction.severity` ya admite `warn`. Es el único lugar de la app con «Finalizar montacargas».

### 1.6. «Confirmar» en el depósito (RQ-253)

«Confirmar» es la primera opción del menú «Acciones», solo en Borrador (`F/features/foreign-trade/components/DepositDetailHeader.vue:77-78`). A la vista están «Volver» y «Acciones» (`:175-191`). Emite `action` con `"confirm"`, y `DepositStageDetail.vue` abre el diálogo de requisitos.

### 1.7. Lo que se confirma cuando f08 esté en `develop`

Los planes de f07 y f08 se aprobaron el 2026-12-21, el mismo día que este, y aún no se ejecutan. La tabla sale de «Lo que f08 y f09 reciben» (f07) y de «Lo que f09 recibe» (f08). La ejecución puede apartarse de ellos: antes de editar, revisa esas dos secciones y sus registros, y confirma:

| Qué confirmar | Quién lo cambia | Si cambió |
| --- | --- | --- |
| `invoice-action-rules.ts`, `InvoiceTableRowActions.vue` e `InvoiceTablePage.vue` | f08: «Descargar PDF» sigue siendo una sola acción y baja el PDF del grupo si la factura está en un grupo de contado (RQ-240). No agrega acciones al menú. f07 no anuncia cambios | La acción visible es esa misma: aquí solo se cambia dónde se pinta. Si apareciera una acción nueva, entra en el ⋮ |
| La fila de grupo de «Consolidadas» | f08: «Descargar PDF» del grupo | Este plan aplica a filas de factura. La fila de grupo queda como f08 la deje. `ActionInvoice` trae `invoiceGroup`: `InvoiceTableRowActions` sigue emitiendo la fila completa |
| `isPaidCashSaleToIssue` | f08 dice que no cambia | Se usa la regla vigente; no se copia |
| `useExitActions.ts` y `ExitListTable.vue` | f07 dice que no los toca. f08 retira «Cambiar modo de pago» de la guía ya emitida, por decisión del usuario en su ronda de preguntas: `changePaymentMode` y `ChangePaymentModeDialog.vue` dejan de existir | Se espera que ya no estén; f09 no los repone. Las principales no cambian. CE › Salidas queda con siete acciones posibles y sigue en modo menú. Si f08 al final los conserva, van en el ⋮ |
| `StorageBillingNotifier.cs` y sus llamadores | f07 | Si cambió la firma de `NotifyBillingWarningsAsync`, `trmDate` debe seguir llegando. Si no llega, detente |
| `NotificationTypeCatalog.cs` y el snapshot de EF | f07 trae la migración `AddGuideChargePerDeposit`; f08, `AddManualInvoiceLines` | La migración se genera después de traer `develop` |
| `DepositDetailHeader.vue`, `receptions/index.vue`, `WeighbridgeHistoryActions.vue` y `AppRowActions.vue` | Nadie, según el plan maestro §2.1 | Confirmar que siguen igual |

## 2. Decisiones

### 2.1. Respuestas del usuario (2026-12-21)

| # | Tema | Respuesta |
| --- | --- | --- |
| D1 | Qué pasa si el correo único falla (RQ-249, RQ-250) | «Registrar solo lo enviado (Recomendada)». Si falla, no queda registrado: «Semana sin tasa» lo intenta con el siguiente cálculo de esa semana; Bodega no lo reintenta, salvo que el reloj del registro vuelva a empezar. El aviso de la app sale igual |
| D2 | Texto del correo de «Semana sin tasa registrada» (RQ-250) | «Habla de la semana (Recomendada)»: «La semana del 09/03/2026 al 15/03/2026 no tiene tasa de cambio. El almacenamiento de los depósitos que ingresaron esa semana se calcula con la última tasa registrada. Regístrela en Tasas de cambio.» |
| D3 | Nombre del tipo de aviso de Bodega (RQ-249) | «“Atraso de Bodega” (Recomendada)». Su descripción en Administración dice que la app avisa en amarillo y en rojo, y que el correo sale una sola vez, en rojo |
| D4 | Dónde «Editar» pasa a «Completar» (RQ-251) | «En los tres lugares (Recomendada)»: CE › Salidas, la etapa Salidas del depósito y el menú del panel de la salida. Las dos acciones a la vista siguen siendo solo de CE › Salidas |

### 2.2. Correo único (backend)

| # | Decisión | Fuente |
| --- | --- | --- |
| D5 | **Tabla nueva `sent_notification_emails`** (entidad `SentNotificationEmail`), aparte de `warehouse_delay_alerts`, que no cambia: `id`, `record_type` (`Reception`, `Exit` o `WeekWithoutRate`), `record_key` (texto) y `sent_at`. Índice único `idx_sent_notification_email_unique` en `record_type` y `record_key`. Sin auditoría, como la tabla de alertas | M-210; `DEC-055` |
| D6 | **Clave de Bodega: el registro, no el reloj.** Recepción: `Reception` y el Id de la entrada. Salida: `Exit` y el Id de la salida, tanto en cargue como en salida de patio. Por eso no se repite aunque se reabra, cambie de tipo o cambie la fecha del pesaje. Un camión con dos depósitos tiene dos registros de Bodega y manda dos correos | AF-294; M-210; título de RQ-249 |
| D7 | **Clave de la semana: su lunes** (`yyyy-MM-dd`), de `WeeklyRateFromTrmRules.MondayOf(trmDate)` | AF-295; M-210; `DEC-108` |
| D8 | **Se escribe en `NotificationOrchestrator`**, el único lugar que manda estos correos, y solo si el tipo lleva correo. Orden: reservar la fila, enviar y, si el correo no salió, borrar la reserva. La reserva se borra también ante una excepción o una cancelación, con `CancellationToken.None` | D1; `NotificationOrchestrator.cs:92-102` |
| D9 | **Dos ejecuciones a la vez:** la reserva es `INSERT … ON CONFLICT (record_type, record_key) DO NOTHING`. Solo envía quien insertó una fila. No se usa una transacción abierta durante el envío, porque dejaría una conexión y un bloqueo esperando al servidor de correo | M-210; precedente `DocumentNumberGenerator.cs:24-28` |
| D10 | **Cada aviso dice cómo va su correo.** `NotificationContent` suma la propiedad `Email`, con tres valores: `ByType` (por omisión, como hoy), `None` (sin correo, aunque el tipo lo lleve) y `Once(tipo de registro, clave, mensaje propio)`. Los demás avisos no la fijan y no cambian | AF-295 («Los demás tipos siguen como hoy») |
| D11 | Bodega: el amarillo va con `None` y el rojo con `Once`. La app sigue avisando en amarillo y en rojo, con las filas y reglas de hoy. Un registro que llega directo a rojo manda su correo | AF-294 |
| D12 | **Se sabe si el correo salió.** `IEmailService.SendEmailToMultipleAsync` y `INotificationService.NotifyAsync` devuelven `bool`: verdadero solo si el servidor SMTP aceptó el mensaje. Falso con las notificaciones apagadas, sin destinatarios, con el SMTP sin configurar o si falla. Los otros llamadores no usan el valor y siguen igual | D1; §1.3 |
| D13 | El correo de la semana usa el texto de D2, y su tabla va **sin «Entidad Relacionada» ni «ID»**, que hoy señalan un solo depósito. Para eso, los dos parámetros de `INotificationService.NotifyAsync` admiten nulo. La notificación de la app sigue por depósito, con su texto y su enlace de hoy | D2 |
| D14 | **Si la tasa llega después** (`DEC-108`): el recálculo usa la tasa de la semana, sin advertencia ni correo. Los depósitos de otras semanas que se recalculen con respaldo no repiten el correo de su semana. Si la tasa se borra luego, tampoco sale otro para esa semana. «Sin ninguna tasa» (TRM pendiente) es otro tipo de aviso y no cambia | AF-295 («No vuelve a salir hasta que falte la tasa de otra semana») |
| D15 | Si el Admin apaga el correo del tipo, no se registra nada. Al volver a prenderlo, la semana manda su correo con el siguiente cálculo. Un registro de Bodega que llegó a rojo con el correo apagado no lo manda después, porque su alerta ya existe | D1; F09 de la fase 2, D16 |
| D16 | El tipo `WarehouseDelay` se llama **«Atraso de Bodega»**, con el evento «Un reloj de recepción, cargue o salida de patio cruza su umbral. La app avisa en amarillo y en rojo; el correo sale una sola vez, al llegar a rojo». Los roles y el correo que el Admin haya configurado no cambian | D3 |

### 2.3. Acciones visibles (frontend)

| # | Decisión | Fuente |
| --- | --- | --- |
| D17 | **`AppRowActions` gana una propiedad aditiva, `primary`:** la lista ordenada de claves que pueden ir a la vista. Con más de tres acciones posibles, pinta como botones las **dos primeras visibles** de esa lista (`MAX_PRIMARY_ACTIONS = 2`) y deja el resto en el ⋮. Si no queda ninguna, no hay ⋮. Con tres acciones o menos no tiene efecto. **Sin la propiedad, el componente se comporta igual que hoy:** así se garantiza que las demás tablas no cambian. La alternativa, que cada tabla pinte sus botones, repetiría tooltips, etiquetas y bloqueos en cada una | AF-290; PI-08, PI-09 |
| D18 | Los botones a la vista son los de hoy: `small`, con borde, grises, de solo icono, con tooltip y etiqueta accesible, y respetan `disabledReason`. Con diseño `stacked` llevan texto, junto a «Acciones» | PI-08; f01, D44 |
| D19 | **Báscula:** `primary` = «Imprimir», «Cerrar sin repesaje», «Repesar». Si la fila no puede imprimir ni repesar ni cerrar, queda solo el ⋮. La fila anulada sigue sin acciones | AF-291; f01, D45 |
| D20 | **CE › Salidas:** `primary` = «Ver», «Completar», «Descargar guía». Un Borrador no tiene guía, así que nunca compiten. Una salida con solo «Ver» no muestra ⋮ | AF-292; O-2 de f04 |
| D21 | **«Completar»** reemplaza el nombre «Editar» en la lista común, con el mismo ícono de lápiz y el mismo formulario. En la etapa Salidas y en el panel sigue dentro del ⋮. El título del formulario («Editar salida …») no cambia | D4; AF-292 («lleva a la misma pantalla») |
| D22 | **Facturas:** primera, «Pagar ▾» si hay saldo por cobrar; si no, «Ver detalle». Segunda, «Facturar» si la factura espera su N.º SIIGO; si no, «Descargar PDF». **Archivadas:** siempre «Ver detalle» y «Descargar PDF»; una de contado pagada que espera su N.º SIIGO conserva «Facturar» en el ⋮. Rige en las cinco pestañas, incluida «Consolidadas» | AF-293 |
| D23 | `InvoiceTableRowActions` sigue siendo un componente propio, porque «Pagar ▾» abre un menú y lleva texto. Recibe `scope` y toma sus dos acciones de una función pura nueva, `invoicePrimaryActions(invoice, scope)`, en `invoice-action-rules.ts`. «Ver detalle», «Facturar» y «Descargar PDF» van de solo icono, con tooltip. El ⋮ excluye las que están a la vista y desaparece si queda vacío (la anulada) | AF-290, AF-293; PI-08, PI-09 |
| D24 | «Asignar N.º SIIGO», para una factura ya aprobada sin número, sigue en el ⋮: «espera su N.º SIIGO» es la regla `isPaidCashSaleToIssue`, la que hoy ofrece «Facturar» | AF-293; §1.4; `DEC-002` |
| D25 | **Celular:** Báscula, Salidas y Facturas siguen sin tarjetas. A 375 px la tabla se desplaza de lado con los mismos botones; en Facturas y Archivadas la columna de acciones sigue fija a la derecha | PI-33 |
| D26 | **«Finalizar montacargas»** lleva `severity: "warn"` en la tabla y en la tarjeta, con su ícono de hoy | AF-296 |
| D27 | **«Montacargas»** lleva `severity: "secondary"` explícita: en la tabla ya es gris y así también lo es en la tarjeta, donde hoy sale con el color primario. «Completar recepción» no cambia | AF-296 («“Montacargas” sigue gris»); `DEC-002` |
| D28 | **«Confirmar»:** botón principal con su ícono de hoy, entre «Volver» y «Acciones», solo en Borrador, y fuera del menú. Así «Acciones» queda siempre en el mismo lugar. Emite la misma acción y abre el mismo diálogo de requisitos. Con otra acción en curso se deshabilita, y si la acción en curso es la suya, muestra el indicador de carga. En el celular, los botones pasan a otra línea si no caben | AF-297 |
| D29 | Ninguna acción cambia de roles, y ningún texto alude a la auditoría | §2.8 e de `A/`; AF-319 |

### 2.4. Tamaño y fases

| # | Decisión | Fuente |
| --- | --- | --- |
| D30 | Tres fases: BE-1, FE-1 e I. BE-1 y FE-1 corren a la vez, porque no comparten contrato: los datos de las pantallas ya llegan. Unirlas en una sola sesión sería más lento y mezclaría los dos repos | Plan maestro §5; punto 6 del encargo |

**Reglas de interfaz que se repasan:** PI-04, PI-08, PI-09, PI-10, PI-20, PI-21, PI-32 y PI-33 (`D/contexto/patrones-de-interfaz.md`).

## 3. Contrato

### 3.1. Índice

| Código | Qué | Cambio |
| --- | --- | --- |
| C12-F09-01 | `GET administration/notification-types` | Sin cambio de forma. La fila `WarehouseDelay` trae el nombre y el evento de D16 |
| C12-F09-02 | Correo «Atraso de Bodega» | Solo en rojo, una vez por registro |
| C12-F09-03 | Correo «Semana sin tasa registrada» | Uno por semana, con el texto de D2 |

No hay endpoints nuevos, modificados ni retirados, y ninguna política cambia.

### 3.2. Fichas

**C12-F09-02.** Asunto: `❌ [Atraso de Bodega] Recepción de {placa} · depósito {n}: … (umbral rojo: … min)`. El cuerpo es el de hoy. Destinatarios: los de su tipo (`DEC-070`).

**C12-F09-03.** Asunto: `⚠️ [Semana sin tasa registrada] La semana del {dd/MM/yyyy} al {dd/MM/yyyy} no tiene tasa de cambio`. Cuerpo: el texto completo de D2 y la tabla con «Notificación», «Nivel» y «Fecha y Hora». Destinatarios: los de su tipo.

**Contrato interno del backend:**

```csharp
// Wms.Domain/Enums/SentEmailRecordType.cs
public enum SentEmailRecordType { Reception, Exit, WeekWithoutRate }

// Wms.Application/Common/Interfaces/NotificationEmail.cs
public sealed record NotificationEmail
{
    public static NotificationEmail ByType { get; }   // por omisión: lo que diga el tipo, como hoy
    public static NotificationEmail None { get; }     // sin correo
    public static NotificationEmail Once(SentEmailRecordType recordType, string recordKey, string? message = null);
    // Con mensaje propio, el correo va sin «Entidad Relacionada» ni «ID» (D13).
}

// NotificationContent suma: public NotificationEmail Email { get; init; } = NotificationEmail.ByType;

// Wms.Application/Notifications/SentNotificationEmailRegistry.cs
Task<Guid?> TryReserveAsync(SentEmailRecordType recordType, string recordKey, CancellationToken ct); // nulo: ya existe
Task ReleaseAsync(Guid id);                                                                       // sin cancelación

// IEmailService.SendEmailToMultipleAsync  → Task<bool>
// INotificationService.NotifyAsync        → Task<bool>, con Guid? relatedEntityId y string? entityType
```

### 3.3. Contrato del frontend

```ts
// app/types/app-row-actions.ts
export const MAX_PRIMARY_ACTIONS = 2;

// AppRowActions.vue
primary?: readonly K[];   // en orden; solo cuenta con la tabla en modo menú

// app/features/billing/utils/invoice-action-rules.ts
export type InvoicePrimaryScope = "active" | "archived";   // o el InvoiceScope que ya existe
export const invoicePrimaryActions = (invoice: InvoiceForRules, scope: InvoicePrimaryScope): InvoiceAction[];
// active:   [recordPayment | view, issue (isPaidCashSaleToIssue) | downloadPdf]
// archived: [view, downloadPdf]
```

No cambian esquemas Zod.

## 4. Archivos que se tocan

### 4.1. Backend (BE-1)

| Archivo | Cambio |
| --- | --- |
| `B/Wms.Domain/Enums/SentEmailRecordType.cs` | Nuevo |
| `B/Wms.Domain/Entities/Users/SentNotificationEmail.cs` | Nuevo (D5) |
| `B/Wms.Infrastructure/Persistence/Configurations/Users/SentNotificationEmailConfiguration.cs` | Nuevo, con el patrón de `WarehouseDelayAlertConfiguration.cs` |
| `B/Wms.Infrastructure/Persistence/AppDbContext.cs:71` | `DbSet<SentNotificationEmail>` |
| `B/Wms.Infrastructure/Migrations/` | `AddSentNotificationEmails`, generada |
| `B/Wms.Application/Common/Interfaces/NotificationEmail.cs` | Nuevo (D10) |
| `B/Wms.Application/Common/Interfaces/NotificationContent.cs` | Propiedad `Email` |
| `B/Wms.Application/Notifications/SentNotificationEmailRegistry.cs` | Nuevo (D8, D9), registrado en `B/Wms.Application/DependencyInjection.cs` |
| `B/Wms.Api/Services/NotificationOrchestrator.cs:92-102` | Reservar, enviar y liberar |
| `B/Wms.Domain/Services/IEmailService.cs:26`, `B/Wms.Domain/Services/INotificationService.cs:93-114` | `Task<bool>`; entidad que admite nulo; el ejemplo del comentario de `:100` |
| `B/Wms.Infrastructure/Services/EmailService.cs:133-181`, `NotificationService.cs:518-627` | Devuelven si salió; sin las dos filas cuando no hay entidad |
| `B/Wms.Application/Warehouse/Alerts/WarehouseDelayAlertService.cs:145-157` | `Email` según el nivel (D11) |
| `B/Wms.Application/Billing/Common/Services/StorageBillingNotifier.cs:280-340` | Pasar `trmDate` a los dos métodos internos; `Once` con la semana; función pura con el texto de D2 |
| `B/Wms.Domain/Notifications/NotificationTypeCatalog.cs:46-47` | Nombre y evento (D16) |
| `B/Wms.IntegrationTests/Infrastructure/TestDoubles.cs`, `B/Wms.Tests/Common/WmsCultureTests.cs` | Los dobles devuelven `true` |

`DelayAlertPlanner`, `WarehouseDelayAlertMessages`, `WarehouseClockReader` y `warehouse_delay_alerts` no cambian.

### 4.2. Frontend (FE-1)

| Archivo | Cambio |
| --- | --- |
| `F/types/app-row-actions.ts` | `MAX_PRIMARY_ACTIONS` y su comentario |
| `F/components/app/AppRowActions.vue` | `primary` (D17, D18) en `inline` y en `stacked`; el menú sale de las visibles menos las principales |
| `F/features/weighbridge/components/WeighbridgeHistoryActions.vue:76` | `primary` de D19; comentario del encabezado |
| `F/features/exits/composables/useExitActions.ts:60` | «Completar» (D21) |
| `F/features/exits/components/ExitListTable.vue:240`, `:265` | `primary` de D20; el comentario del ancho |
| `F/features/billing/utils/invoice-action-rules.ts` | `invoicePrimaryActions` (D22, D23) |
| `F/features/billing/components/invoice-table/InvoiceTableRowActions.vue` | `scope`, las dos principales, el ⋮ sin ellas y el ancho mínimo de la celda |
| `F/features/billing/components/invoice-table/InvoiceTablePage.vue:359` | Pasa `scope` |
| `F/pages/warehouse/receptions/index.vue:73-74` | Severidades de D26 y D27 |
| `F/features/foreign-trade/components/DepositDetailHeader.vue:77-78`, `:175-191` | «Confirmar» fuera del menú y a la vista (D28); comentario del encabezado |
| `F/pages/dev/components.vue:542-546` | Un ejemplo con dos principales |

Las otras tablas que usan `AppRowActions` no se tocan. Los comentarios que dicen «Editar» para esta acción (`F/pages/foreign-trade/exits/index.vue:12`, `DepositExitsStage.vue:7`) se ponen al día.

### 4.3. Documentación

El plan, los prompts, el informe de QA y sus evidencias, en esta carpeta. Los cambios que pide el hub están en §11.1 y se hacen solo con el «sí» del usuario.

## 5. Esquema y migraciones

Una migración, `AddSentNotificationEmails`, generada en BE-1 después de traer `develop`. Contenido esperado:

- `CreateTable sent_notification_emails`: `id uuid` (PK), `record_type varchar(30)` no nulo, `record_key varchar(40)` no nulo, `sent_at timestamptz` no nulo.
- `CreateIndex idx_sent_notification_email_unique`, único, en `record_type` y `record_key`.
- `UpdateData notification_types` de `WarehouseDelay`: **solo** `name` y `event`. Si aparecen `send_email`, los roles u otro tipo, detente: pisaría lo que configuró el Admin.

Se aplica en local con `dotnet ef`. En staging la aplica el `migrate` del L3.

## 6. Pruebas

### 6.1. BE-1

| Proyecto | Prueba | Escenario |
| --- | --- | --- |
| `Wms.Tests` | Texto y clave de la semana (nueva) | Lunes, domingo y mitad de semana dan el mismo lunes; el texto es el de D2, con fechas `dd/MM/yyyy` |
| `Wms.Tests` | `EmailService` sin `Email:SmtpHost` (nueva) | Devuelve falso, sin red |
| `Wms.Tests` | `NotificationService.NotifyAsync` (nueva) | Verdadero si el doble envía; falso apagado, sin destinatarios y si el doble falla; sin entidad, el cuerpo no trae «Entidad Relacionada» ni «ID» |
| `Wms.Tests` | `NotificationEmailFormatTests`, `NotificationTypeUpdateRulesTests`, `NotificationTypeCatalogTests` (ajustadas) | Nombre nuevo |
| `Wms.IntegrationTests` | `WarehouseDelayAlertServiceTests` (ampliada) | Amarillo: aviso sin correo. Rojo: un correo y una fila. Directo a rojo: un correo. Dos vueltas: uno |
| `Wms.IntegrationTests` | Ídem (nueva) | Salida en rojo, reabierta y confirmada, otra vez en rojo: segundo aviso en la app y ningún correo más. Lo mismo si el inicio del reloj de la recepción cambia |
| `Wms.IntegrationTests` | Ídem (nueva) | Transición: con las filas amarilla y roja ya en `warehouse_delay_alerts` y el registro de correos vacío, no hay aviso, correo ni fila |
| `Wms.IntegrationTests` | Registro de correos (nueva) | Dos ámbitos a la vez con la misma clave: un correo y una fila. Con el correo fallando (`FailSubjectPrefix`): aviso en la app, sin fila, y el siguiente intento sí envía. Con el tipo sin correo: sin fila |
| `Wms.IntegrationTests` | `NotificationTypeRoutingTests` `QA2-F09-013` (ajustada, `:120-150`) | Hoy espera el correo en amarillo a los 35 min: pasa a rojo, a los 65 |
| `Wms.IntegrationTests` | `QA2-F09-019` (ajustada, `:330-348`) y nuevas | Dos depósitos de la misma semana y un recálculo: un correo, buscado por el texto de la semana, y un aviso por depósito. Otra semana: otro correo. Registrar la tasa y recalcular: ninguno más |
| `Wms.IntegrationTests` | `NotificationTypesEndpointTests:142` (ajustada) | Nombre nuevo |

Filtros:

```bash
dotnet test Wms.Tests --filter "FullyQualifiedName~Notifications|FullyQualifiedName~Alerts|FullyQualifiedName~WmsCultureTests|FullyQualifiedName~NumberCultureGuardTests|FullyQualifiedName~StorageTrmResolverTests"
```

```bash
dotnet test Wms.IntegrationTests --filter "FullyQualifiedName~Notifications|FullyQualifiedName~WarehouseDelayAlert|FullyQualifiedName~WeeklyRate|FullyQualifiedName~DepositClassification|FullyQualifiedName~StorageRecalculation|FullyQualifiedName~ManualPeriodClose|FullyQualifiedName~DraftCorrectionRecalculation|FullyQualifiedName~Backup|FullyQualifiedName~AdjustInventory"
```

Las pruebas de la semana comparten base: cada una usa fechas propias (`QA2-F09-019` usa marzo de 2096; `WeeklyRateBillingTests`, diciembre de 2095 y enero de 2096).

### 6.2. FE-1

| Spec | Escenario |
| --- | --- |
| `FT/unit/components/AppRowActions.spec.ts` | Casos nuevos: dos principales y el ⋮ sin ellas; la tercera visible de la lista va al ⋮; ⋮ ausente si no queda ninguna; ninguna principal visible; `disabledReason` en una principal; `stacked`; con tres acciones, `primary` no cambia nada. **Los casos de hoy no se editan**: prueban que las demás tablas no cambian |
| `FT/components/weighbridge/WeighbridgeHistoryActions.spec.ts`, `WeighbridgeHistoryPages.spec.ts:246-262` | D19, en las tres páginas; la anulada, sin acciones |
| `FT/unit/exits/useExitActions.spec.ts`, `FT/components/exits/ExitListTable.spec.ts:195-215`, `FT/components/foreign-trade/DepositExitsStage.spec.ts` | D20 y D21; en la etapa, «Completar» dentro del ⋮ |
| `FT/unit/billing/invoice-action-rules.spec.ts`, `FT/components/billing/invoice-table-row-actions.spec.ts`, `FT/components/billing/invoices-archived-page.spec.ts` | D22 a D24: con saldo; Pago parcial de contado sin número; sin saldo; Archivadas pagada que espera número; anulada sin ⋮ |
| `FT/components/warehouse/warehouse-mobile-cards.spec.ts` | D26 y D27, en tabla y en tarjeta |
| `FT/components/foreign-trade/DepositDetailHeader.spec.ts` | D28: Borrador, otros estados y acción en curso |
| `FT/unit/administration/notification-type-mocks.spec.ts:100`, `FT/components/administration/NotificationTypesPage.spec.ts:78-80`, `FT/fixtures/administration/data/notification-type.ts:24` | Nombre y evento de D16 |
| `FT/components/dev/ComponentsGallery.spec.ts` | Ejemplo nuevo |

```bash
yarn test test/unit/guards test/unit/components/AppRowActions.spec.ts test/unit/components/AppDataTable.spec.ts test/components/weighbridge test/unit/exits test/components/exits test/components/foreign-trade/DepositExitsStage.spec.ts test/components/foreign-trade/DepositDetailHeader.spec.ts test/unit/billing test/components/billing test/components/warehouse/warehouse-mobile-cards.spec.ts test/unit/administration/notification-type-mocks.spec.ts test/components/administration/NotificationTypesPage.spec.ts test/components/dev/ComponentsGallery.spec.ts
```

Un spec nuevo que monte una pantalla de Facturación simula `F/features/warehouse/services/location.source.ts` (FE `9a57ffa4`).

### 6.3. Integración

`AppRowActions` lo usan unas 30 pantallas, así que la I corre las carpetas completas:

```bash
yarn test test/unit test/components/weighbridge test/components/exits test/components/billing test/components/warehouse test/components/foreign-trade test/components/entries test/components/rates test/components/reports test/components/administration test/components/dev test/components/layout
```

```bash
dotnet test Wms.IntegrationTests --filter "FullyQualifiedName~Weighbridge|FullyQualifiedName~Exits|FullyQualifiedName~Billing|FullyQualifiedName~Warehouse|FullyQualifiedName~Notifications|FullyQualifiedName~ForeignTrade"
```

La suite completa va en la compuerta del lote (plan maestro §6.5).

## 7. Casos QA

Datos inventados, creados en local. Los correos se leen en un sumidero SMTP local (`axllent/mailpit`, SMTP 1025), como en la ronda del 2026-10-25 (`D/qa/resultados/PRE-informe-2026-10-25.md:19`): `Email__SmtpHost=localhost` y `Email__SmtpPort=1025` en el entorno del API local, sin tocar `appsettings`.

| Caso | Criterio | Datos | Pasos | Esperado | Dónde |
| --- | --- | --- | --- | --- | --- |
| QA12-F09-001 | RQ-249, sin correo en amarillo | Umbral de recepción 1 y 3 min; camión pesado | Esperar al amarillo | Aviso en la app; ningún correo; ninguna fila en `sent_notification_emails` | Pantalla, correo y base local |
| QA12-F09-002 | RQ-249, un correo en rojo | El mismo camión | Esperar al rojo y dos vueltas más | Un correo «[Atraso de Bodega]», un aviso rojo y una fila `Reception` | Ídem |
| QA12-F09-003 | RQ-249, cargue | Salida por depósito confirmada; umbrales de cargue | Llegar a rojo | Un correo y una fila `Exit` | Ídem |
| QA12-F09-004 | RQ-249, salida de patio | Salida global confirmada; umbrales de patio | Llegar a rojo | Un correo y una fila `Exit` | Ídem |
| QA12-F09-005 | RQ-249, no se repite al reabrir | Salida de 003 | Anular la guía o reabrir, confirmar otra vez y llegar a rojo | Otro aviso en la app; ningún correo más | Ídem |
| QA12-F09-006 | RQ-249, no se repite al cambiar la fecha del pesaje | Camión de 002, sin recibir | Cambiar la fecha del pesaje y llegar a rojo | Otro aviso en la app; ningún correo más | Ídem |
| QA12-F09-007 | Plan maestro §7: lo que ya estaba en rojo no reavisa | Registro en rojo con sus filas en `warehouse_delay_alerts` y el registro de correos vacío | Correr la revisión | Sin aviso, correo ni fila | Prueba de integración |
| QA12-F09-008 | D1, el correo falla | Sumidero apagado; semana sin tasa | Calcular un depósito; prender el sumidero; recalcular | Primero, aviso sin fila; después, un correo y una fila | Correo y base local |
| QA12-F09-009 | M-210, dos ejecuciones a la vez | — | Dos ámbitos con la misma clave | Un correo y una fila | Prueba de integración |
| QA12-F09-010 | RQ-250, uno por semana | Semana sin tasa; dos depósitos que ingresaron esa semana | Confirmar los dos y recalcular uno | Un solo correo, con el texto de D2, sin «ID»; un aviso por depósito en la app | Pantalla y correo |
| QA12-F09-011 | RQ-250, otra semana | Otra semana sin tasa | Confirmar un depósito de esa semana | Otro correo, con sus fechas | Correo |
| QA12-F09-012 | D14, la tasa llega después | Semana de 010 | Registrar la tasa | Los borradores se recalculan con ella; ningún correo de semana sin tasa | Pantalla y correo |
| QA12-F09-013 | D3 | Admin | Abrir Administración › Notificaciones; cambiar un rol y guardar | «Atraso de Bodega» con su descripción; guarda como hoy | Pantalla |
| QA12-F09-014 | RQ-251, Báscula | Por repesar, Completada con un pesaje, Completada con dos y Anulada | Los tres historiales | «Imprimir» y «Cerrar sin repesaje»; «Imprimir» y «Repesar»; solo «Imprimir»; sin acciones. Ninguna repetida en el ⋮ | Pantalla, 1440 y 375 px |
| QA12-F09-015 | RQ-251, Salidas | Borrador, Confirmada con guía, Completada, Cancelada y Confirmada sin guía | CE › Salidas | «Ver» y «Completar»; «Ver» y «Descargar guía» (dos estados); solo «Ver», sin ⋮; «Ver» y ⋮ | Pantalla, 1440 y 375 px |
| QA12-F09-016 | RQ-251, «Completar» | Borrador creado en Báscula y otro reabierto | Pulsar «Completar» en la tabla, en la etapa Salidas y en el panel | Tooltip «Completar»; abre el formulario de hoy; no hay «Editar» en ninguno de los tres | Pantalla |
| QA12-F09-017 | RQ-251, Facturas | Aprobada con saldo; contado con pago parcial sin número | Facturación › Facturas, en las cinco pestañas | «Pagar ▾» y «Descargar PDF»; «Pagar ▾» y «Facturar»; el ⋮ sin ellas | Pantalla, 1440 y 375 px |
| QA12-F09-018 | RQ-251, Archivadas | Pagada, contado pagada sin número y anulada | Facturación › Archivadas | «Ver detalle» y «Descargar PDF» en las tres; la segunda, con «Facturar» en el ⋮; la anulada, sin ⋮ si no le queda otra acción | Pantalla, 1440 y 375 px |
| QA12-F09-019 | RQ-251, las demás tablas no cambian | — | Levantes, Ingresos, Tarifas, Reportes › Inventario, etapa Salidas del depósito y Bodega › Salidas | Igual que antes de f09 | Pantalla y specs de la I |
| QA12-F09-020 | RQ-252 | Camión con un uso de montacargas en curso y otro sin uso | Bodega › Recepción | «Finalizar montacargas» en naranja; «Montacargas» gris; los dos abren su diálogo | Pantalla, 1440 y 375 px |
| QA12-F09-021 | RQ-253, Borrador | Depósito en Borrador con requisitos pendientes y otro completo | Pulsar «Confirmar» | Botón principal junto a «Acciones»; el diálogo de requisitos de hoy; el menú no lo tiene; el completo se confirma y el botón desaparece | Pantalla, 1440 y 375 px |
| QA12-F09-022 | RQ-253, otros estados | Depósitos Confirmado, Cerrado y Anulado | Abrir el detalle | Sin «Confirmar» | Pantalla |

## 8. Transición de datos

- `migrate` del L3 crea la tabla vacía y cambia el nombre y el evento del tipo. No se rellena, cuenta ni corrige nada en staging (S9).
- Un registro que ya estaba en rojo antes del despliegue no vuelve a avisar: su fila de `warehouse_delay_alerts` ya existe. Lo prueba QA12-F09-007.
- **Lo que sí puede pasar, una sola vez por registro:** si a un registro avisado antes del despliegue se le reinicia el reloj después y llega otra vez a rojo, manda un correo, porque el registro nuevo no lo conoce. Lo mismo con una semana sin tasa ya avisada: el primer cálculo después del despliegue manda su correo. Se acepta; evitarlo exigiría rellenar datos, y el plan maestro fija que el registro nace vacío.

## 9. Fases

| Fase | Parte | Contenido | Criterio de salida | Estado |
| --- | --- | --- | --- | --- |
| BE-1 | Backend | D5 a D16; migración; pruebas de §6.1 | Compuertas §6.1 del plan maestro; contenido de la migración como §5; `has-pending-model-changes` limpio | Cerrada (2026-12-22) |
| FE-1 | Frontend, maquetación | D17 a D29; specs de §6.2 | Compuertas §6.2 del plan maestro; `yarn build`, porque cambian tipos compartidos; lista de revisión en Báscula, Salidas, Facturas, Archivadas, Recepción y detalle del depósito | Cerrada (2026-12-22) |
| I | Integración | Filtros de §6.3; casos QA; informe; después, la QA del usuario y la fusión | Compuertas §6.3 y §6.4 del plan maestro | Cerrada (2026-12-22), fusionada en `develop`; falta la QA del usuario |

BE-1 y FE-1 pueden correr a la vez cuando f08 esté en `develop`. La I empieza con las dos cerradas. No hay servicios por conectar ni archivos por retirar: la I se dedica a comprobar.

## 10. Riesgos

| # | Riesgo | Mitigación |
| --- | --- | --- |
| R1 | f07 o f08 cambian las acciones de la factura o de la salida de un modo no previsto | §1.7; si no cuadra, el ejecutor se detiene |
| R2 | `AppRowActions` lo usan unas 30 pantallas | La propiedad es aditiva, los casos de hoy de su spec no se editan y la I corre las carpetas completas |
| R3 | El proceso se cae entre reservar y enviar: queda la fila y ese correo no sale | Se acepta: es una ventana de segundos. El aviso de la app ya está guardado |
| R4 | Dos ejecuciones a la vez y falla la que envía: la otra ya se saltó el correo | La semana lo intenta con el siguiente cálculo; Bodega no reintenta (D1) |
| R5 | Una columna más ancha hace que Facturas se desplace de lado a 1440 px | FE-1 la mide. Primero se reduce la separación entre botones. Si aun así se desplaza, no se quita ninguna columna: se informa en el cierre y lo decide el usuario |
| R6 | La semilla pisa la configuración del Admin | La migración solo debe tocar `name` y `event` (§5) |
| R7 | Una tasa registrada a mano que no empieza en lunes: el correo habla de lunes a domingo, aunque parte de esa semana tenga tasa | Se acepta: la tasa automática va de lunes a domingo (`DEC-108`) y la app sigue diciendo qué tasa usó cada depósito |
| R8 | Pruebas que contaban con el correo en amarillo o con el correo por depósito | Están en §6.1. Otra que falle por lo mismo se ajusta; si falla por otra causa, el ejecutor se detiene |

**Choques con otros frentes**

| Frente | Dónde | Cómo se resuelve |
| --- | --- | --- |
| f01 | Fila anulada sin ⋮, acciones bloqueadas con motivo, «Anular», «Marcar como revisada» | Se conservan; todas van en el ⋮ |
| f04 | Pestañas de Salidas; el ⋮ que no sale vacío; encabezado del depósito sin planilla | f09 usa la misma regla del ⋮ y parte de ese encabezado |
| f07 | Snapshot de EF (`AddGuideChargePerDeposit`) y llamadores de los avisos de almacenamiento; no toca `useExitActions.ts` | §1.7 |
| f08 | PDF del grupo de contado en «Descargar PDF», retiro de «Cambiar modo de pago» y snapshot de EF | §1.7 |
| f10 | Excluye al Auditor del catálogo de avisos y audita los correos de otra forma | f10 parte del catálogo que deja f09. `sent_notification_emails` va sin auditoría |

## 11. Fuera de alcance

- Tarjetas móviles en Báscula, Salidas o Facturas; dos acciones a la vista en otras tablas.
- Reintentos de correo, resumen diario y limpieza del registro de correos (crece una fila por registro en rojo y una por semana).
- Cambiar destinatarios o umbrales, o el correo de otros tipos de aviso.
- El título «Editar salida …» del formulario.
- La compuerta y el despliegue del L3.

### 11.1. Cambios que este frente le pide al hub

No se hacen en este plan. Se proponen al usuario con el texto exacto y se aplican con su «sí», al cerrar la I:

| Documento | Hoy | Propuesta |
| --- | --- | --- |
| `D/contexto/convenciones-tecnicas.md`, «Más de tres acciones» | «si una tabla puede tener más de tres acciones por fila, todas van al menú «Acciones» (⋮) de `AppRowActions`» | «si una tabla puede tener más de tres acciones por fila, van al menú «Acciones» (⋮) de `AppRowActions`. Con la propiedad `primary` (lista ordenada de claves), las dos primeras visibles van a la vista y no se repiten en el ⋮ (PI-08; s12-f09, D17). Hoy la usan los historiales de Báscula y CE › Salidas; Facturas y Archivadas siguen la misma regla con `invoicePrimaryActions`» |
| Ídem, «Galería» | «muestra `AppRowActions` con tres y con cinco acciones» | «muestra `AppRowActions` con tres acciones, con cinco y con dos a la vista» |
| Ídem, fila `WarehouseDelayAlertBackgroundService` | «un aviso por nivel y por reloj (`warehouse_delay_alerts`)» | «un aviso en la app por nivel y por reloj (`warehouse_delay_alerts`), y un solo correo por registro, al llegar a rojo (`sent_notification_emails`)» |
| Ídem, «Destinatarios de los avisos» | — | Agregar: «Un aviso puede ir sin correo o mandarlo una sola vez por registro (`NotificationContent.Email`: `None` u `Once`); el registro guarda solo los correos que salieron (s12-f09, D8)» |
| `D/contexto/patrones-de-interfaz.md` §3, punto 7 | «y el menú ⋮ si la tabla pasa de tres?» | «y, si la tabla pasa de tres, el menú ⋮, con las dos principales a la vista donde rige?» |

## 12. Prompts por parte

- Backend: `planes/sprint-12/f09-alertas-acciones/prompt-s12-f09-alertas-acciones-backend-2026-12-21.md`.
- Frontend (maquetación): `planes/sprint-12/f09-alertas-acciones/prompt-s12-f09-alertas-acciones-frontend-2026-12-21.md`.
- Integración: `planes/sprint-12/f09-alertas-acciones/prompt-s12-f09-alertas-acciones-integracion-2026-12-21.md`.

**Cómo lanzarlas:** cuando f08 esté en `develop`, una sesión con el prompt de backend («Ejecuta BE-1») y otra con el de frontend («Ejecuta FE-1»), a la vez, cada una en su repo. Cuando cierren las dos, una sesión con el prompt de integración («Ejecuta la I»).

## 13. Mensajes de commit sugeridos

- BE-1: `feat(avisos): un correo por registro de Bodega en rojo y uno por semana sin tasa (DEC-126, s12-f09, BE-1)`
- FE-1: `feat(ui): dos acciones a la vista, «Completar», montacargas en naranja y «Confirmar» en el depósito (DEC-126, s12-f09, FE-1)`
- I (código, si lo hay): `feat(ui): integración de f09 (DEC-126, s12-f09, I)`
- I (docs): `docs(sprint-12): informe de QA de f09 «Alertas y acciones visibles»`
- Fusión: `Merge branch 's12/f09-alertas-acciones' into develop`

## 14. Registro de ejecución

| Fase | Estado | Commit | Notas |
| --- | --- | --- | --- |
| BE-1 | Cerrada (2026-12-22) | BE `f2e9107c` | **Compuertas:** `dotnet build` 0 errores, 255 avisos antes y después; `Wms.Tests` con el filtro de §6.1 157 → 173 y completa 4.526 → 4.542; `Wms.IntegrationTests` con el filtro de §6.1 108 → 121; suite completa de integración 1.630 → 1.643; todas en verde (4.526 y 1.630 son las del cierre de f08, no se repitieron antes de empezar). Migración `20261222075543_AddSentNotificationEmails` aplicada en `wmsdb` local, con `Up`, `Down` y `Up` otra vez; su contenido es el de §5: la tabla, el índice único y solo `name` y `event` de `WarehouseDelay`. `has-pending-model-changes` limpio. **Citas:** las de §1.1 a §1.3 y §4.1 siguen vigentes, sin cambio de forma. **Precisiones:** (1) la inserción de la reserva no recibe el token de cancelación: se revisa antes de insertar, porque cortarla a la mitad podría dejar una reserva que nadie borra (D8). (2) `NotificationEmail` expone su forma en `NotificationEmailMode` (`ByType`, `None`, `Once`), que §3.2 no nombraba. (3) Con la tasa de respaldo `trmDate` siempre llega; si algún día llegara nulo, el correo iría como diga el tipo, porque no se sabría la semana. (4) `SentNotificationEmail` no tiene fábrica: la única que escribe la fila es la inserción de `SentNotificationEmailRegistry`. (5) El asunto se corta a los 100 caracteres, como hoy: en las salidas, el umbral puede quedar solo en el cuerpo. **Pruebas:** nuevas `WeekWithoutRateEmailTests`, `EmailServiceTests`, `NotificationServiceEmailTests` y `SentNotificationEmailTests`; ampliadas `WarehouseDelayAlertServiceTests`, `NotificationTypeRoutingTests` y `NotificationTypeCatalogTests`. Fechas propias de la semana sin tasa: mayo y julio de 2096. **Sin ver:** ningún correo se miró en un cliente ni salió por SMTP; eso es de la I, con el sumidero de §7. **Queda como estaba:** el ajuste de cantidad de Bodega dice que avisó al administrador aunque el SMTP no esté configurado (`AdjustInventoryCommandHandler`, no usa el valor nuevo; D12) |
| FE-1 | Cerrada (2026-12-22) | FE `2b127441` | **Compuertas:** `yarn typecheck` 0 → 0 errores; `yarn test` con las rutas de §6.2 994 → 1020 pruebas, todas en verde (109 → 109 archivos); suite completa 2382 → 2408, en verde (317 archivos); eslint de los 28 archivos tocados sin errores ni avisos, antes y después; `yarn lint` 394 → 394 errores y 555 → 555 avisos; `yarn build` código 0. **R5, ancho a 1440 px con el menú lateral abierto (1118 px visibles), con datos de prueba:** la columna de acciones pasa de 124 a 152 px en Facturas y a 109 px en Archivadas, con la separación entre botones reducida a 0,25rem solo en esas dos tablas. Las cinco pestañas de las dos páginas caben. Con nombres largos solo se desplaza «Guía de salida» de Facturas: 16 px con valores de cinco cifras y 34 px con valores de siete (con esos, antes ya se desplazaba 6 px). La columna de acciones está fija a la derecha, así que los botones siempre se alcanzan. No se quitó ninguna columna: decide el usuario, con la medida de la I sobre datos reales. **Fuera de R5, también por decidir:** en los historiales de Báscula la columna de acciones pasa de 68 a 116 px y no está fija (el «antes» se midió ocultando los botones nuevos). A 1440 px con el menú abierto, Entradas (pestaña Importación) ya se desplazaba 67 px y ahora 114, así que los botones quedan casi fuera de la vista hasta desplazar; Salidas cabía y ahora se desplaza 41 px; Solo báscula cabe. Con el menú lateral plegado las tres caben. Se arregla con `sticky-actions`, como en Facturas; no se hizo porque D25 solo la pide en Facturas y Archivadas. CE › Salidas cabe. **Precisiones:** (1) `invoicePrimaryActions` pasa por `canDo`: una acción que no aplica no sale (PI-09). (2) El ancho mínimo de la celda de Facturas se quita y el ⋮ se alinea a la derecha con `flex`; con el mínimo fijo la tabla se pasaba 1 px. (3) `primary` cuenta siempre que las acciones van en el menú, también con `forceMenu`; ninguna tabla usa las dos. (4) Citas corridas una línea, como `useExitActions.ts:59`; ninguna cambió de contenido. (5) `/dev/components` suma el ejemplo de `primary`. **Lista de revisión (`patrones-de-interfaz.md` §3), a 1440 y 375 px:** tres historiales de Báscula, CE › Salidas, Facturas y Archivadas: cumplen 1 a 10, 17 y 22 a 24, con lo dicho del ancho en Báscula; 11, Báscula en la fila expandida (`DEC-119`) y Salidas en el drawer; 25, D25. Bodega › Recepción: cumple 1 a 10, 17 y 22 a 25. Detalle del depósito: cumple 8 a 10, 17 y 22 a 24; «Confirmar» es botón principal por D28; a 375 px «Acciones» baja a la segunda línea. En todas, 12 a 16, 17 bis y 18 a 21 no aplican o no cambian. **Cómo se miró:** servidor local con la sesión simulada y los datos de prueba servidos desde el navegador, sin API real; en oscuro, con la clase del tema puesta a mano, Facturas, Recepción y el detalle del depósito. **Sin ver en el navegador:** los diálogos de «Imprimir» y «Finalizar montacargas», porque sus consultas no estaban en los datos de prueba (el de «Imprimir» lo cubre `WeighbridgeHistoryPages.spec.ts`; el código que abre el segundo no cambió), y la etapa «Salidas» del depósito (con prueba). **Para la I:** medir los anchos con datos reales y abrir esos dos diálogos. Quedan comentarios de código que aún dicen «Editar» para el formulario de la salida (`ExitForm.vue`, `ExitFormSummary.vue`, `ExitDepositsSection.vue`, `exit-form.ts`, `exits.queries.ts` y `exits/[id]/edit.vue`) |
| I | Cerrada (2026-12-22), fusionada en `develop`; falta la QA del usuario | Fusión: BE `0bea3989`, FE `eb2b2e18`. `CHANGELOG.md`: BE `5c8e1d66`, FE `f494cb28`. Informe: docs `4252268` | **Informe:** `informe-qa-s12-f09-alertas-acciones-2026-12-22.md`, en esta carpeta. **Código probado:** BE `f2e9107c` y FE `2b127441`, que ya contenían `develop`; la I no cambió código ni encontró defectos de f09. **Compuertas, suites completas:** `dotnet build` 0 errores y 255 avisos; `has-pending-model-changes` limpio; `Wms.Tests` 4.542; `Wms.IntegrationTests` 1.643; `yarn test` 2.408 en 317 archivos; `yarn typecheck` 0; `yarn lint` 394 errores y 555 avisos, los de antes; `yarn build` código 0. **QA:** 22 casos en PASA; 007 y 009, por prueba de integración; en 017, la factura de contado con pago parcial y sin número se vio con la respuesta del API cambiada en el navegador, porque no se encontró cómo crearla por la app. **R5, con datos locales:** a 1440 px con el menú abierto solo se desplaza «Guía de salida» de Facturas, 8 px, y los botones siguen a la vista. **Báscula, menú abierto:** Importación se desplaza 79 px, Exportación e Inspección 114 y Salidas 47; con el menú plegado cabe todo. **Por decidir (usuario):** `sticky-actions` en los historiales de Báscula, que deja los botones a la vista y tapa «Estado» hasta desplazar, y los cinco cambios de §11.1. **Sin la QA previa del usuario,** por instrucción suya del 2026-12-21: la hace sobre `develop` (§8 del informe) |
