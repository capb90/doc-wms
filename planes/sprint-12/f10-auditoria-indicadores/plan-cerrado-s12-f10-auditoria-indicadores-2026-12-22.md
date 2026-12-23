# Plan cerrado — f10 «Auditoría e indicadores» (sprint 12)

> **Fecha:** 2026-12-22
> **Estado:** Aprobado por el usuario el 2026-12-22 («Aprobar el plan») y con sus diez fases ejecutadas ese día (§14). Los textos de §11.1 están aplicados. QA del usuario aprobada y fusión en `develop` el 2026-12-22. L4 cerrado ese día con la etiqueta `v1.0.0-rc.14`; falta desplegarla (`planes/sprint-12/despliegues/registro-despliegue-l4-2026-12-22.md`).
> **Origen:** `RQ-254` a `RQ-258` y `AF-299` a `AF-319` del análisis funcional (§2.9), aprobados con `DEC-126`; M-202 a M-204, M-212, M-218, M-221 y S2 a S9 del plan maestro (`DEC-127`).
> **Base:** backend `develop` `74165d73`, frontend `develop` `424306e1`, docs `main` `25b3772`.
> **Rama:** `s12/f10-auditoria-indicadores`, en los dos repos.
> **Partes:** BE-1 a BE-5, FE-1 a FE-3, I-1 e I-2, en dos entregas (D6).
> **Migraciones:** una segura, `AddAuditorRoleAndAuditDossiers` (BE-1). Otra, `AddIndicatorIndexes`, solo si la medición de BE-5 lo pide (D64).
> **Lote:** L4, `v1.0.0-rc.14`.
> **Rutas:** `B/` = `Backend/wms-api/`, `F/` = `Frontend/wms/app/`, `FT/` = `Frontend/wms/test/`, `D/` = `docs/`, `A/` = `docs/levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md`.

## 0. Instrucciones para el ejecutor

- Una fase por turno y, de preferencia, una sesión nueva por fase. Al cerrar: compuertas, commit, push, §14 y reporte.
- Lee §2 (decisiones), §3 (contrato) y la fila de tu fase en §9. Después, solo lo que tu fase cita.
- Las citas `archivo:línea` son de la base de arriba. Confírmalas con grep; si solo cambió el número, sigue y anótalo.
- Si el código cambió de forma de un modo que este plan no prevé, o falta una regla de negocio, detente y pregunta todo en un solo mensaje. Si un caso borde choca con una `Dn`, gana la `Dn` (`DEC-002`).
- Nada de esto toca staging. Los datos y las credenciales del Auditor no se escriben en ningún documento, prueba, commit ni reporte: aquí solo van los nombres de las claves (D16).
- Las pruebas usan datos inventados (`DEC-007`).

## 1. Estado actual

### 1.1. Auditoría

| Qué | Cómo está | Cita |
| --- | --- | --- |
| Escritura | `SaveChangesAsync` recorre las entidades `IAuditable` y deja una fila por entidad cambiada. Sin usuario en la petición no escribe: por eso los jobs no se auditan | `B/Wms.Infrastructure/Persistence/AppDbContext.cs:141-154`, `:194-262` |
| Fila | Usuario, acción, clase, Id, valores anterior y nuevo en JSON, IP, fecha y descripción libre. No guarda el rol, el motivo aparte ni a qué expediente pertenece | `B/Wms.Domain/Entities/Administration/AuditLog.cs` |
| Motivo | Va dentro de la descripción, con textos distintos según el comando («… Motivo: …», «…: …»). Unos 66 usos de `Describe` | `B/Wms.Domain/Contracts/IAuditContext.cs` |
| Entidades | 71 clases con `IAuditable` | Anexo A |
| Huecos | Ocho clases que cuentan la historia no se auditan: líneas y tiquetes de la salida, vínculos del ingreso con sus terceros, camiones y documentos, roles del tercero, líneas de la guía y uso del montacargas. Tampoco el destinatario sin registrar de una factura, que es un tipo propio (*owned*) | Anexo A |
| Ruido | Se auditan movimientos de inventario, impresiones y la carga del legacy. Recalcular el almacenamiento borra y crea períodos abiertos: cada recálculo deja muchas filas | `B/Wms.Application/Administration/LegacyImport/Commands/ImportLegacyFile/ImportLegacyFileCommandHandler.cs:49`; `B/Wms.Application/Billing/Common/Services/StorageBillingService.cs:721-723` |
| Lectura | Una tabla técnica paginada, con nombres de clase e Ids, solo para el Admin | `B/Wms.Api/Controllers/v1/AdministrationController.cs:108-112`; `F/pages/admin/audit/index.vue` |
| Índices | Por entidad, por usuario y fecha, y por fecha | `B/Wms.Infrastructure/Persistence/Configurations/Administration/AuditLogConfiguration.cs` |

### 1.2. Seguridad

| Qué | Cómo está | Cita |
| --- | --- | --- |
| Roles | Seis: `Scale`, `Receiving`, `Warehouse`, `ForeignTrade`, `Billing`, `Admin`. Se siembran con `HasData` | `B/Wms.Domain/Enums/SystemRolesCode.cs`; `B/Wms.Infrastructure/Persistence/SeedDataExtensions.cs:51-115` |
| `ActiveUser` | Solo exige autenticación. No hay política por omisión propia | `B/Wms.Api/Common/Identity/WmsAuthentication.cs:93-104` |
| `[Authorize]` sin política | Nueve controladores, dos acciones de `AuthController` y el hub de avisos. S8 no los cubre | §1.2.1 |
| Anónimos | Login, refresco, pedir y usar el enlace de contraseña, versión, verificación pública de la guía y cuatro catálogos: `system-roles`, `business-role`, `operation-modalities` y `packaging-types` | `AuthController.cs:20-75`; `AdministrationController.cs:37-38, 48, 97, 119` |
| Cuenta inicial | `BootstrapAdminSeeder` lee `Bootstrap:Admin*`; sin contraseña no siembra y si el usuario existe solo le asegura el rol | `B/Wms.Api/Common/Identity/BootstrapAdminSeeder.cs:20-102`; `Program.cs:216` |
| «Olvidé mi contraseña» | Solo manda el correo si el usuario es administrador. Siempre responde 204 | `B/Wms.Application/Auth/Common/PasswordResetEligibility.cs:9-18` |

#### 1.2.1. `[Authorize]` sin política

`CitiesController:25`, `CrewsController:20`, `AdministrationController:34`, `UserController:29`, `FormulaTypeController:14`, `ServiceController:33`, `ForkliftRateController:19`, `ProductController:18`, `WarehouseNoveltiesController:24`, `AuthController:43` (cerrar sesión) y `:53` (cambiar contraseña), y `NotificationHub.cs:7`, que se monta en `Program.cs:213`.

### 1.3. Frontend

| Qué | Cita |
| --- | --- |
| Roles y rótulos; inicio de cada rol | `F/composables/usePermissions.ts:3-22`; `F/utils/role-routes.ts:6-13`, `:28-32` |
| Lector de roles del API: un rol desconocido falla el esquema | `F/shared/contracts/api.ts:11` |
| Middleware: la ayuda sale antes de revisar roles (`:64`) y sin `requiredRoles` entra cualquiera (`:96-103`) | `F/middleware/auth.global.ts` |
| Ocho páginas sin `requiredRoles`: `access-denied`, `ayuda/index`, `ayuda/[numero]`, `auth/login`, `auth/change-password`, `auth/request-password-reset`, `auth/reset-password`, `verificar/guia/[token]` | `F/pages/` |
| Menú: «Notificaciones» no lleva roles, así que lo ve cualquiera; «Auditoría» en Administración | `F/components/layout/menu-model.ts:32-36`, `:267` |
| Barra superior: lector de etiquetas, ayuda y avisos | `F/components/layout/AppTopbar.vue:77-90` |
| Conexión en tiempo real | `F/plugins/signalr.client.ts:35-37` |
| Textos que nombran la auditoría en la operación (tres) | `F/features/weighbridge/components/RegistrationVigilanceSection.vue:152`, `ServiceCorrectionDialog.vue:324`, `ModifyWeighingDialog.vue:170` |
| Gráficas: Chart.js con `primevue/chart`; hoy solo en la página de estadísticas | `F/pages/reports/statistics.vue:3` |

### 1.4. De dónde salen los números

| Dato | Fuente de hoy | Cita |
| --- | --- | --- |
| Facturado del año | Facturas con N.º SIIGO, no anuladas y fuera de un grupo, por `InvoiceDate`; los grupos, por `ChargeDate`. Se reparte por línea; toda línea a mano va a «Otros servicios» | `B/Wms.Application/Reports/Queries/GetBillingAnnual/GetBillingAnnualHandler.cs:23-157`; `B/Wms.Application/Reports/Common/BillingAnnualServices.cs:53-71` |
| Contado o crédito | `Invoice.Approve` es el único que fija `ApprovedAt` y `DueDate`: una factura emitida sin `ApprovedAt` es de contado | `B/Wms.Domain/Entities/Billing/Invoice.cs:496-517` |
| Por cobrar | Aprobada, Pago parcial o Vencida, con saldo | `B/Wms.Application/Billing/Common/Services/InvoiceListRules.cs:78-84` |
| Peso que sale | Salidas Confirmadas o Completadas, con el peso despachado o el repartido | `B/Wms.Application/Warehouse/Common/Services/DepositDispatchReader.cs` |
| Existencias en una fecha pasada | `InventoryMovement.NewStock` del último movimiento hasta esa fecha | `B/Wms.Domain/Entities/Warehouse/InventoryMovement.cs` |
| Solo báscula | Modalidad del servicio con el prefijo `WeighingOnlyModalityPrefix` | `B/Wms.Application/Traceability/TruckKindRules.cs:196-197` |

### 1.5. Lo que agregaron f01 a f09 y la rc.13

| Frente | Qué deja | Efecto en f10 |
| --- | --- | --- |
| f01 | Anular en un paso, con sus pagos y la nota crédito; `InvoiceAlert`; «Descartar» | Un evento «Anuló la factura» que reúne factura, pagos y nota crédito. La alerta no es un evento (Anexo A) |
| f04 | Responsable del depósito; planilla por entrada | Campos del expediente |
| f05 | `ImportReleaseNumber`; interruptor «Nacionalizado». `DepositCustomsStatusStartupSync` cambia estados sin usuario | Eventos de levante con «Dinero y DIAN». La sincronización no deja evento, como los jobs |
| f07 | Un cobro por depósito de la guía | La factura de la guía va a cada depósito que cobra (`GuideWarehouseStorageId`) |
| f08 | Líneas a mano y «Otros servicios» | «Agregó una línea a la factura»; el servicio «Otros servicios» (D49) |
| f09 | `sent_notification_emails`, sin auditoría; catálogo de 35 avisos | Nada que auditar. El catálogo no admite al Auditor (D15) |
| rc.13 | Toda factura de dos o más cobros sale en «Consolidadas» | Solo cambia dónde se lista. La factura va a todos los depósitos de sus líneas |

### 1.6. Los siete tableros frente al análisis

Coinciden con §2.9 de `A/`. Solo difieren en los datos de ejemplo, y ahí manda el modelo real:

| Tablero | Diferencia | Qué se construye |
| --- | --- | --- |
| Depósito, Usuario | Comercio Exterior cambia el tipo de mercancía | Desde f07 lo asigna solo Facturación (`AF-262`). La frase es la misma |
| Tercero | «Tipo de persona», «Ciudad», «Dirección», «Responsable de IVA», y un acuerdo con nombre y vigencia | No existen en el modelo. Salen los campos reales del Anexo A |
| Filtro «Dinero y DIAN» | Dice «4 eventos ocultos», pero deja 10 de 13 a la vista | Se cuentan los que de verdad se ocultan: 3 (D36) |
| Indicadores en el celular | No trae «Actualizado…» | Se agrega |
| Sin tablero | Tiquete de solo báscula, Auditoría en el celular, «Año» | Mismo formato; en el celular, los bloques van uno debajo del otro |

## 2. Decisiones

### 2.1. Respuestas del usuario (2026-12-22)

| # | Tema | Respuesta |
| --- | --- | --- |
| D1 | Un cambio que toca varios expedientes | «Lista en la fila (Recomendada)». `AuditLog` lleva una columna con la lista de sus expedientes, con índice. Anular una factura de tres depósitos sale en los tres y en el tercero. Precisa M-212, sin otra tabla |
| D2 | Lo que `AF-300` no nombra | «Siguen y se ven en Usuario (Recomendada)». Usuarios y roles, parámetros, umbrales, tasa semanal, tarifas generales, catálogos y respaldos se siguen auditando. Salen en el expediente «Usuario» de quien los cambió, con su área y sin enlace |
| D3 | Expedientes anteriores al despliegue | «Datos al inicio y aviso (Recomendada)». El registro inicial se arma con el valor anterior del primer cambio de cada dato o, si no cambió, con el de hoy. Aviso: «La historia empieza el DD/MM/AAAA. Los cambios anteriores no se muestran» o «Llegó del sistema anterior el DD/MM/AAAA» |
| D4 | Personal | «Cada guardado en una sola (Recomendada)». **Operación:** registrar o avanzar algo. **Corrección:** cambiar un dato ya guardado. **Anulación:** anular, cancelar o reabrir. Un guardado cuenta una vez, la carga del legacy no cuenta y antes del despliegue sale «Sin datos» |
| D5 | Con qué se compara el período en curso | «Los mismos días (Recomendada)»: del 1 al 10 de enero contra del 1 al 10 de diciembre; en «Año», contra las mismas fechas del año anterior. La barra lo dice. Los saldos se comparan con el cierre del período anterior |
| D6 | Entregas | «Dos entregas (Recomendada)». **A:** Auditor y Auditoría. **B:** Indicadores. Cada una con su integración y su informe, en la misma rama. Una sola fusión en `develop`, al final |

**Durante BE-2** el usuario respondió tres dudas más («Sí, las tres», 2026-12-22):

| # | Tema | Respuesta |
| --- | --- | --- |
| D67 | Respaldos | `BackupRun` se audita, como piden A.2 y B: una fila de quien pide el respaldo. Su resultado, que se guarda en segundo plano, no deja fila |
| D68 | Contraseña con enlace | `ResetPasswordWithToken` sigue sin dejar fila, porque se hace sin sesión |
| D69 | Lo guardado antes de que exista el expediente | En solo báscula el tiquete nace con el cobro, y una salida puede no tener productos todavía. BE-3 reúne esas filas al leer; no se reescribe auditoría guardada |

### 2.2. Rol, cuenta y acceso (`RQ-254`)

| # | Decisión | Fuente |
| --- | --- | --- |
| D7 | `SystemRolesCode` suma `Auditor` al final y el rol se siembra con `HasData`, como los demás. El rótulo es «Auditor» | `AF-317` |
| D8 | **Cierre por omisión.** `DefaultPolicy` y `ActiveUser` pasan a exigir sesión **y** que el usuario no tenga solo el rol Auditor. Así quedan cerrados de una vez los `[Authorize]` sin política de §1.2.1 y el hub, sin tocar cada controlador. Para los otros seis roles no cambia nada | S8; puntos 11 y 12 del encargo |
| D9 | **`SessionAccess`** (política nueva, solo exige sesión): cerrar sesión, cambiar contraseña y `GET user/me`. El `[Authorize]` de la clase `UserController` pasa a esta política, porque los atributos se suman; sus demás acciones conservan la suya. Login, refresco y recuperación siguen anónimos | S8 |
| D10 | **`AuditAccess`** (política nueva en `WmsPolicyRoles`): solo `Auditor`. La llevan los ocho endpoints nuevos. El Admin recibe 403 | `AF-317` |
| D11 | **Prueba que recorre todos los endpoints** con un token de Auditor, desde `EndpointDataSource`: espera 403, salvo en dos listas explícitas de la prueba, «del Auditor» y «anónimos». Un endpoint nuevo que no esté declarado y le responda otra cosa la hace fallar. Incluye `/hubs/notifications/negotiate`. Otra prueba recorre los endpoints del Auditor con los otros seis roles y espera 403 | Punto 12 del encargo |
| D12 | `GET administration/system-roles` es anónimo y no devuelve al Auditor. Los otros tres catálogos anónimos no muestran roles de usuario y no cambian | Punto 13 del encargo |
| D13 | **Oculto para Administración.** La lista de usuarios lo excluye antes de contar y paginar. Consultarlo, editarlo, activarlo o desactivarlo, asignarle o quitarle roles y restablecerle la contraseña responden 404 con el mensaje de un usuario que no existe. Asignar el rol Auditor por el API responde el 400 de «rol que no existe» | S6 |
| D14 | **Un solo Auditor.** Solo la semilla lo crea. Como ningún comando acepta su rol, no puede haber un segundo | `AF-317` |
| D15 | **Avisos.** Los destinatarios salen de los usuarios de los roles de cada tipo (`B/Wms.Api/Services/NotificationOrchestrator.cs:67`), así que basta con que ningún tipo pueda llevar el rol `Auditor`: guardarlo responde el 400 de rol no válido | `AF-317`; `DEC-070` |
| D16 | **Semilla `BootstrapAuditorSeeder`**, con las reglas de la del administrador. Claves: `Bootstrap:AuditorUsername`, `AuditorEmail`, `AuditorPassword`, `AuditorName`, `AuditorIdentificationNumber` y `AuditorPhone`. En el servidor: `BOOTSTRAP_AUDITOR_USERNAME`, `BOOTSTRAP_AUDITOR_EMAIL` y `BOOTSTRAP_AUDITOR_PASSWORD`; el resto tiene valor por omisión. **Si no hay Auditor:** lo crea con contraseña provisional y cambio obligatorio; sin correo o sin contraseña no lo crea y deja un aviso en el log, sin datos. **Si ya hay:** ignora la contraseña y, si el correo cambió, actualiza solo el correo. Si ese correo ya es de otro usuario, no cambia nada y lo registra. Nunca detiene el arranque | S7 |
| D17 | **«Olvidé mi contraseña»** manda el enlace al Administrador y al Auditor. La respuesta sigue siendo 204 en todos los casos. Los textos de la pantalla, que hablan solo del administrador, no cambian: nombrar otro rol delataría la cuenta | S7; `CHG-51` |
| D18 | **Rutas del Auditor.** El middleware le permite `/auditor/*`, `/auth/*`, `/access-denied` y la verificación pública de la guía. `/` lo lleva a su inicio y cualquier otra ruta, a «Sin acceso». La regla va después de recuperar la sesión y antes de la salida de la ayuda (`auth.global.ts:64`) | `AF-317` |
| D19 | **Centro de ayuda:** el Auditor no lo ve ni entra. Los tableros no traen el ícono, y la ayuda describe pantallas que no puede abrir | `AF-317`; los siete tableros |
| D20 | **Menú y barra.** El menú tiene la sección «Auditor» con «Indicadores del negocio» y «Auditoría»; cada ítem lo enlaza la integración de su entrega. La barra conserva el menú, el tema y la cuenta, y esconde el buscador por placa, el lector de etiquetas, la ayuda y los avisos. No abre la conexión en tiempo real ni pide contadores. «Notificaciones» pasa a llevar los seis roles de hoy | `AF-317` |
| D21 | **Inicio:** en la entrega A es `/auditor/audit`; en la B pasa a `/auditor/indicators`. Nada sale a staging entre las dos | D6; `AF-317` |
| D22 | **Textos de la operación** (§3.4). Los tres que nombran la auditoría la dejan de nombrar, y una guardia nueva impide que vuelva a pasar en `F/`, fuera de `features/auditor`, `pages/auditor` y los rótulos del rol | `AF-319`; punto 17 del encargo |

### 2.3. Qué y cómo se guarda (`RQ-257`)

| # | Decisión | Fuente |
| --- | --- | --- |
| D23 | **Lista cerrada: Anexo A.** De las 71, 68 se siguen auditando y tres dejan de hacerlo: `InventoryMovement`, `DispatchGuidePrintLog` y `WarehouseStorageLabelPrint`. Se suman nueve que hoy no se auditan, con `BackupRun` (D67). La carga del legacy se suspende con un ámbito `IAuditContext.Suppress()` en sus tres comandos, sin tocar las entidades | `AF-300`; S2, S3 |
| D24 | **Un guardado es una operación.** Un comportamiento de MediatR abre la operación con un Id y el nombre del comando más externo. Todas las filas que se guarden dentro llevan los dos, aunque el comando guarde varias veces o llame a otros comandos. Un guardado fuera de MediatR recibe un Id propio y queda sin nombre | Punto 4 del encargo |
| D25 | **Columnas nuevas en `audit_logs`** (§5): operación y su nombre, rol del momento, motivo, expedientes, marca «Dinero y DIAN» y nombres legibles. Todas admiten vacío: las filas viejas no se tocan ni se rellenan | M-212, S9 |
| D26 | **Expedientes: regla pura por entidad** (Anexo A), con tres clases de clave: `deposit:{id}`, `ticket:{id}` y `stakeholder:{id}`. Los padres se buscan primero en lo que se está guardando y después en la base, en una consulta por clase, no por fila. Una factura va a los depósitos de sus líneas y al «Facturado a» | D1 |
| D27 | **Qué fila se ve.** Una fila con algún campo visible, o de alta o baja, guarda su lista de expedientes, que puede ir vacía (D2). Una que solo cambió datos internos, como las existencias calculadas, la guarda en nulo: queda en la base y no sale en ninguna historia | `AF-300`, `AF-308` |
| D28 | **Nombres al auditar.** Los Ids que apuntan a otro registro (cliente, conductor, producto…) se guardan también con su nombre de ese momento. Así la historia no cambia si luego se corrige el nombre, y sigue legible si el registro se borra. Si no hay nombre, sale «Registro que ya no existe», nunca el Id | `AF-308`; punto 6 del encargo |
| D29 | **Rol del momento:** se guarda el que trae el token. Si el usuario tenía varios, salen todos. Si después cambia de rol, su historia conserva el que tenía | Punto 5 del encargo |
| D30 | **Motivo aparte.** `Describe` admite un segundo dato, el motivo, que va a su columna. El texto de la descripción no cambia, porque 24 clases de prueba lo leen. Los comandos que piden motivo pasan a mandarlo | `AF-308` |
| D31 | **«Dinero y DIAN»** es una marca por campo del catálogo (Anexo A) y se guarda en la fila. Un evento la lleva si alguna de sus filas la tiene | `AF-309` |
| D32 | **Sin eventos:** los períodos de almacenamiento abiertos (el evento sale al facturarlos), las alertas de factura, los contadores y las fechas técnicas. Imprimir por primera vez un tiquete deja de escribir auditoría | `AF-300` |
| D33 | **Tipos propios:** el destinatario sin registrar de la factura y del grupo entra al detalle como campo «Facturado a» | §1.1 |
| D34 | Los nombres y los expedientes se calculan antes de guardar, en la misma transacción. Un fallo de cálculo se registra en el log y la fila se guarda sin expediente: la auditoría nunca impide una operación | `AppDbContext.cs:194-262`, que ya lo hace al serializar |

### 2.4. Cómo se lee (`RQ-255`, `RQ-256`)

| # | Decisión | Fuente |
| --- | --- | --- |
| D35 | **Un evento es una operación dentro de un expediente.** Reúne solo las filas de ese expediente. Su frase sale del Anexo B: si la operación es una corrección y cambió un solo campo visible, manda la frase del campo («Corrigió el peso», «Cambió la transportadora»); si cambió varios, la del comando («Corrigió el ingreso»). La hora es la de su primera fila | `AF-308`; punto 4 del encargo |
| D36 | **Conteos.** «Todos» incluye el registro inicial. «Dinero y DIAN» cuenta los eventos marcados, sin él. Con el filtro: «9 de 13 eventos · el registro inicial se ve siempre» y, al pie, cuántos se ocultan | Tableros; §1.6 |
| D37 | **Registro inicial.** Es el alta, con su usuario y su hora, y los campos del Anexo A.4 con su primer valor. En un expediente anterior al despliegue se titula «Datos al empezar la historia», no lleva usuario y se arma como dice D3. El aviso va debajo del encabezado | D3 |
| D38 | **Desde cuándo hay historia:** la fecha de la primera fila con operación. Se calcula una vez y se guarda en memoria | D3, D4 |
| D39 | **«Llegó del sistema anterior»:** el depósito, por `IsMigrated`; el tercero, por `legacy_id_map` | D3 |
| D40 | **Tercero:** sus datos, roles, cuentas, bloqueo de salidas, importadores, configuración de facturación, retenciones, acuerdos y tarifas, y las facturas y pagos en que es el «Facturado a». Los cambios de sus depósitos se ven en cada depósito | D1; `RQ-255` |
| D41 | **Tiquete de solo báscula:** el expediente es el ciclo de un servicio de solo báscula, con su camión, sus pesajes, su cobro y su factura. Los tiquetes de ingreso y de salida se ven en su depósito, y la búsqueda no los ofrece | `AF-306` |
| D42 | **Usuario:** todos sus guardados del período, por omisión el mes en curso. Cada evento enlaza a sus expedientes; con más de tres, muestra tres y «y n más», que se despliega. Lo que no es de un depósito, tiquete o tercero lleva su área («Administración · Parámetros») y no enlaza. El período es obligatorio y no hay filtro por usuario ni registro inicial | D2; `AF-316` |
| D43 | **Búsqueda.** Desde dos letras, sin distinguir tildes, con cinco sugerencias y el total. Depósito, por número. Tiquete, por número o placa. Tercero, por nombre o documento. Usuario, por nombre, también si está inactivo. El propio Auditor no sale, aunque sus cambios de contraseña se guardan | `AF-306`; punto 8 del encargo |
| D44 | **La dirección guarda lo elegido:** `/auditor/audit?type=deposit&id=…`. Así funcionan los enlaces de un evento y de los Indicadores, y «atrás» vuelve al expediente anterior | `AF-314` |
| D45 | **Historias largas.** 50 eventos por carga, con «Ver más eventos». Se avanza por fecha y operación, no por número de página, y los conteos salen de la base. Los filtros por usuario, fechas y «Dinero y DIAN» los aplica el servidor | Punto 9 del encargo |
| D46 | **PDF** con QuestPDF y el membrete de los reportes: encabezado del expediente, filtro aplicado, fecha y hora, quién lo generó, el aviso de D3 si aplica, y todos los eventos del filtro, no solo los cargados. Máximo 2.000; con más, pide acotar las fechas. Archivo: `auditoria-deposito-2026BA00748-AAAA-MM-DD.pdf`. Descargarlo no deja auditoría | `AF-310`; punto 10 del encargo |

### 2.5. Indicadores (`RQ-258`)

| # | Decisión | Fuente |
| --- | --- | --- |
| D47 | **Período.** Mes o año, sin pasar del actual. Las cifras del período en curso van hasta hoy y se comparan con los mismos días (D5). Si el mes anterior es más corto, hasta su último día. Sin datos anteriores: «Sin datos»; con anterior en cero: «—» | D5; `AF-313` |
| D48 | **Facturado = Facturación anual.** Facturas con N.º SIIGO, no anuladas, por su fecha, con IVA y **antes** de retenciones. Un grupo de contado cuenta una vez, por su fecha de cobro. Contado pagado sin N.º SIIGO no es facturado todavía. Una prueba exige que la suma del año sea la del reporte. Un lector nuevo comparte su regla de reparto; el reporte no se toca | Punto 18 del encargo |
| D49 | **Por servicio:** Almacenamiento, Báscula, Guía de salida, Montacargas, Papelería y Otros servicios. Suma exacta a Facturado. Papelería sale de Almacenamiento por el código de su servicio: las dos juntas son el Almacenamiento del reporte anual. Las líneas a mano, de cualquier servicio, van a Otros (`DEC-128`). La guía de varios depósitos suma cada cobro | Tablero; `DEC-128` |
| D50 | **Cobrado:** pagos vigentes, por su fecha, también los de contado sin N.º SIIGO. No suma retenciones, que no son dinero recibido. Por eso Facturado − Cobrado no es Por cobrar, y un ícono de información lo explica | `AF-311` |
| D51 | **Anulaciones.** Una factura o un pago que se anula deja de contar en todos los períodos, también en los ya cerrados. Es la única forma de cuadrar siempre con Facturación anual | D48 |
| D52 | **Por cobrar al cierre:** facturas a crédito emitidas hasta el cierre, menos su retención y sus pagos con fecha hasta el cierre. A hoy es igual a la suma de saldos de Facturación, y una prueba lo exige | `AF-311`; punto 19 del encargo |
| D53 | **Antigüedad:** días entre el vencimiento y el cierre: al día, 1–30, 31–60, 61–90 y más de 90. «Vencida» es la suma de los cuatro últimos | `AF-311` |
| D54 | **Contado frente a crédito:** parte de cada uno en lo facturado, por factura. La variación va en puntos | `AF-311` |
| D55 | **Gráfica de lo facturado y lo cobrado:** con «Mes», los doce meses hasta el elegido; con «Año», los cinco años hasta el elegido | `A/` §2.9, regla 16 |
| D56 | **Clientes:** los diez «Facturado a» que más facturan y «Otros n clientes». Un destinatario sin registrar se agrupa por su documento | `AF-305` |
| D57 | **Toneladas.** *Entran:* peso de la mercancía de las entradas vigentes de depósitos confirmados o cerrados, por la fecha del camión. *Salen:* salidas confirmadas o completadas, por su confirmación. No cuentan los depósitos migrados al entrar ni los servicios de solo báscula. Una salida sin peso no suma, y la tarjeta dice cuántas hay. **Pesajes:** un tiquete no anulado, por su primer pesaje | `AF-312`; punto 20 del encargo |
| D58 | **Saldos de bodega al cierre.** *Activos:* depósitos confirmados con existencias en su último movimiento hasta el cierre; los migrados cuentan. *Días promedio:* del ingreso al cierre, de esos depósitos. Antes de la primera carga, «Sin datos». El ritmo de la gráfica: por semana (1–7, 8–14, 15–21, 22–28 y el resto) o, con «Año», por mes | `AF-313` |
| D59 | **Mercancía que más se mueve:** toneladas que entran más las que salen, por tipo o por producto: las cinco primeras y «Otros». Sin tipo asignado: «Sin tipo» | `AF-312` |
| D60 | **Personal.** Cuenta operaciones distintas por usuario, con la clase del Anexo B. Las tres columnas suman lo mismo que los eventos de su expediente «Usuario» en ese período. Salen los usuarios con al menos una, con su rol de hoy, sin el Auditor. Un período anterior a D38 dice «Sin datos» y uno partido, «Desde el DD/MM/AAAA» | D4; `AF-314` |
| D61 | **Lo que el legacy no cobraba:** guías, montacargas y papelería, con su cantidad, su valor (el mismo de D49) y su parte de lo facturado | `AF-305`; punto 22 del encargo |
| D62 | **Colores.** Verde si mejora y rojo si empeora: subir es bueno en facturado, cobrado, al día, clientes, servicios, toneladas, pesajes y mercancía; bajar es bueno en por cobrar y en lo vencido. En gris, sin juicio: contado frente a crédito, depósitos activos y días promedio. Siempre con ▲ o ▼, no solo color | `AF-313`; tablero |
| D63 | **Cada bloque se pide aparte:** cuatro endpoints. Si uno falla o tarda, los demás se ven, y el bloque ofrece «Reintentar» | S4 |
| D64 | **Rendimiento.** Se mide en local, nunca en staging, con tres años de datos inventados al ritmo del tablero: 1.300 pesajes y 600 facturas por mes y 500.000 filas de auditoría. Ninguna consulta puede pasar de 2 s. Si alguna pasa, se crea su índice en `AddIndicatorIndexes`: `invoice_payments(payment_date)`, `invoices(invoice_date)` o `goods_exits(confirmed_at)`. Si ninguna pasa, no hay segunda migración | S4; punto 23 del encargo |

### 2.6. Retiros y fases

| # | Decisión | Fuente |
| --- | --- | --- |
| D65 | Se retiran la tabla técnica (página, API y Excel) en la entrega A y las estadísticas en la B, con sus pruebas (§4.3). El grep de los dos repos no encontró otro consumidor ni un enlace a `/admin/audit` (R4 del plan maestro) | `AF-302`, `AF-304`; S5 |
| D66 | Orden y paralelo en §9. BE y FE de una entrega corren a la vez; dentro de cada repo, una fase tras otra. BE-5 depende de lo que guarda BE-2 | D6; punto 25 del encargo |

**Reglas de interfaz que se repasan:** PI-01, PI-05, PI-07, PI-09, PI-15, PI-20, PI-21, PI-29 a PI-33 y PI-35 (`D/contexto/patrones-de-interfaz.md`).

## 3. Contrato

### 3.1. Índice

| Código | Qué | Cambio | Fase |
| --- | --- | --- | --- |
| C12-F10-01 | `GET auditor/dossiers` | Nuevo | BE-3 |
| C12-F10-02 | `GET auditor/dossiers/{type}/{id}` | Nuevo | BE-3 |
| C12-F10-03 | `GET auditor/dossiers/{type}/{id}/events` | Nuevo | BE-3 |
| C12-F10-04 | `GET auditor/dossiers/{type}/{id}/pdf` | Nuevo | BE-3 |
| C12-F10-05 | `GET auditor/indicators/finance` | Nuevo | BE-4 |
| C12-F10-06 | `GET auditor/indicators/customers` | Nuevo | BE-4 |
| C12-F10-07 | `GET auditor/indicators/operation` | Nuevo | BE-5 |
| C12-F10-08 | `GET auditor/indicators/staff` | Nuevo | BE-5 |
| C12-F10-09 | `GET administration/system-roles` | Modificado: sin Auditor | BE-1 |
| C12-F10-10 | `user` y `user/{id}…` (lista, detalle, edición, roles, contraseña, activación) | Modificado: 404 si es el Auditor | BE-1 |
| C12-F10-11 | `POST auth/request-password-reset` | Modificado: también para el Auditor | BE-1 |
| C12-F10-12 | `PUT administration/notification-types` | Modificado: rechaza `Auditor` | BE-1 |
| C12-F10-13 | Políticas `DefaultPolicy`, `ActiveUser`, `SessionAccess` y `AuditAccess` | Nuevas y modificadas (D8 a D10) | BE-1 |
| C12-F10-14 | `GET administration/audit-logs` | Retirado | BE-3 |
| C12-F10-15 | `GET reports/statistics` | Retirado | BE-5 |

Todas las rutas van bajo `api/v1`. Los endpoints 01 a 08 llevan `AuditAccess`: sin sesión, 401; con otro rol, 403.

### 3.2. Fichas

**C12-F10-01 · GET `auditor/dossiers` (nuevo).** `type` (`deposit`, `ticket`, `stakeholder` o `user`), obligatorio; `search`, de 2 a 100 caracteres; `limit`, de 1 a 20, por omisión 5. Orden: el registro más reciente primero; terceros y usuarios, por nombre.

```jsonc
{
  "items": [{
    "type": "deposit", "id": "guid",
    "title": "2026BA00748",                       // número, nombre del tercero o del usuario
    "subtitle": "Agencia de Aduanas Ejemplo S.A.S.", // cliente, placa y cliente, documento o rol
    "kind": "Importación",                         // rótulo; nulo si no aplica
    "date": "2026-12-02"                           // nulo en usuario
  }],
  "total": 23
}
```

Errores: 400 «El tipo de expediente no es válido.»; 400 «Escribe al menos 2 caracteres para buscar.»

**C12-F10-02 · GET `auditor/dossiers/{type}/{id}` (nuevo).** En `user`, `from` y `to` son obligatorios; en los demás se ignoran.

```jsonc
{
  "type": "deposit", "id": "guid", "title": "2026BA00748", "kind": "Importación",
  "registeredAt": "2026-12-02T08:14:00-05:00",    // nulo en usuario
  "facts": [{ "label": "Cliente", "value": "Agencia…", "detail": "NIT 900222333" }], // los 4 datos de la franja
  "initialRecord": {                              // nulo en usuario
    "phrase": "Registró el ingreso en Báscula",
    "occurredAt": "2026-12-02T08:14:00-05:00",
    "user": { "id": "guid", "name": "Usuario Báscula Ejemplo", "roles": ["Scale"] }, // nulo si es anterior
    "isReconstructed": false,
    "fields": [{ "label": "Manifiesto DIAN", "value": "882600031447", "isMoneyOrDian": true }]
  },
  "history": { "startsAt": null, "origin": "complete" }, // complete | beforeStart | legacy
  "counts": { "all": 13, "moneyOrDian": 9, "dossiers": null }, // dossiers solo en usuario
  "users": [{ "id": "guid", "name": "Usuario Báscula Ejemplo" }]
}
```

Errores: 404 «No encontramos ese expediente.» (también si el Id es el del Auditor); 400 «Elige el período del usuario.»; 400 «La fecha final no puede ser anterior a la inicial.»

**C12-F10-03 · GET `auditor/dossiers/{type}/{id}/events` (nuevo).** `onlyMoneyOrDian`, `userId` (se ignora en `user`), `from`, `to`, `cursor` y `pageSize` (de 1 a 100, por omisión 50). Del más antiguo al más reciente. No trae el registro inicial.

```jsonc
{
  "items": [{
    "id": "guid-de-la-operación",
    "phrase": "Corrigió el peso",
    "occurredAt": "2026-12-02T08:31:00-05:00",
    "user": { "id": "guid", "name": "Usuario Báscula Ejemplo", "roles": ["Scale"] },
    "isMoneyOrDian": true,
    "changes": [{
      "label": "Peso bruto", "before": "32.180 kg", "after": "31.940 kg", // ya con formato es-CO
      "isMoneyOrDian": true, "isAddition": false   // isAddition: dato nuevo, sin «antes»
    }],
    "reason": "El camión subió a la báscula con el acompañante.", // o nulo
    "area": null,                                  // «Administración · Parámetros», solo en usuario
    "dossiers": [{ "type": "deposit", "id": "guid", "label": "Depósito 2026BA00748" }] // solo en usuario
  }],
  "nextCursor": "…",                               // nulo al terminar
  "filteredCount": 9, "hiddenCount": 3
}
```

Errores: los de C12-F10-02 y 400 «La página pedida ya no es válida. Vuelve a cargar la historia.»

**C12-F10-04 · GET `auditor/dossiers/{type}/{id}/pdf` (nuevo).** Los filtros de 03, sin cursor. Responde `application/pdf` con el nombre de D46. Error propio: 400 «La historia tiene {n} eventos. Acota las fechas para descargar el PDF (máximo 2.000).»

**C12-F10-05 a 08 · Indicadores (nuevos).** Los cuatro reciben `mode` (`month` o `year`) y `period` (`2026-11` o `2026`), y empiezan igual:

```jsonc
"period": {
  "mode": "month", "value": "2026-11", "from": "2026-11-01", "to": "2026-11-30",
  "balanceDate": "2026-11-30", "isCurrent": false, "firstValue": "2026-01" // el más antiguo con datos
},
"comparison": { "from": "2026-10-01", "to": "2026-10-31", "balanceDate": "2026-10-31" },
"generatedAt": "2026-12-19T08:00:00-05:00"
```

`Figure` = `{ "value": number, "previous": number | null, "changePercent": number | null }`: un decimal; `previous` nulo es «Sin datos» y `changePercent` nulo con `previous` en 0 es «—».

Errores: 400 «El período no es válido.»; 400 «Elige un período hasta hoy.»

```jsonc
// 05 finance
"invoiced": Figure, "collected": Figure, "receivable": Figure,
"cashShare": { "cashPercent": 22, "creditPercent": 78, "previousCashPercent": 24, "changePoints": -2 },
"aging": { "overdue": Figure, "buckets": [{ "key": "current" /* d1_30, d31_60, d61_90, over90 */, "amount": Figure }] },
"trend": [{ "value": "2026-11", "invoiced": 186420500, "collected": 158900000 }]

// 06 customers
"topCustomers": [{ "name": "…", "amount": Figure }],
"otherCustomers": { "count": 38, "amount": Figure }, "topSharePercent": 70,
"services": [{ "key": "Storage" /* Weighbridge, DispatchGuide, Forklift, Stationery, Other */, "amount": Figure }],
"newCharges": {
  "items": [{ "key": "DispatchGuide", "count": 318, "amount": Figure }],
  "total": Figure, "sharePercent": 15.2
}

// 07 operation
"inboundTons": Figure, "outboundTons": Figure, "exitsWithoutWeight": 2, "weighings": Figure,
"activeDeposits": Figure, "averageDays": { "value": 23.4, "previous": 21.6, "changeDays": 1.8 },
"series": [{ "from": "2026-11-01", "to": "2026-11-07", "inboundTons": 1120, "outboundTons": 980 }],
"movedMerchandise": { "totalTons": 9202, "byType": [{ "name": "Granos", "isOther": false, "tons": Figure }], "byProduct": [] }

// 08 staff
"coverage": "full",                               // full | partial | none (D60)
"since": "2026-12-28",                            // desde cuándo hay historia; nulo si no empezó
"rows": [{ "userId": "guid", "name": "…", "roles": ["Scale"], "operations": 642, "corrections": 18, "voids": 3 }],
"totals": { "users": 7, "operations": 3855, "corrections": 103, "voids": 23 },
"previousTotals": { "operations": 3712, "corrections": 118, "voids": 19 } // nulo: «Sin datos»
```

**C12-F10-09 a 12.** La forma no cambia. Mensajes, los de hoy: 404 «No se encontro el usuario con el id {id}»; 400 «Los siguientes roles no existen: …»; 400 «{aviso}: el rol «{rol}» no es válido.»; recuperar contraseña, 204 siempre.

### 3.3. Contratos del frontend

- `F/features/auditor/contracts/dossier.ts`: `dossierTypeSchema`, `dossierSearchSchema`, `dossierSchema`, `dossierEventsPageSchema` y la consulta de la dirección.
- `F/features/auditor/contracts/indicators.ts`: `periodSchema`, `figureSchema` y los cuatro bloques.
- `F/shared/contracts/api.ts`: `systemRoleCodeSchema` suma `Auditor`. Nace `operationalRoleCodeSchema`, con los seis de hoy, y lo usan el catálogo de avisos y la administración de usuarios.

### 3.4. Textos de la operación

| Dónde | Hoy | Queda |
| --- | --- | --- |
| `RegistrationVigilanceSection.vue:152` | «De 10 a 500 caracteres. Queda en la auditoría.» | «De 10 a 500 caracteres.» |
| `ServiceCorrectionDialog.vue:324` | «El ciclo está completo: la corrección queda en la auditoría y avisa al administrador («Modificación de Peso en Báscula»). Cambiar la placa o la fecha pide motivo.» | «El ciclo está completo: la corrección avisa al administrador («Modificación de Peso en Báscula»). Cambiar la placa o la fecha pide motivo.» |
| `ModifyWeighingDialog.vue:170` | «Esta acción modificará el peso registrado y quedará registrada para auditoría.» | «Esta acción modificará el peso registrado.» |

El grep de `auditor` en el resto de `F/` solo encontró comentarios de código, que no se ven. En los mensajes del backend no hay ninguno.

## 4. Archivos

### 4.1. Backend

| Fase | Nuevos | Cambian |
| --- | --- | --- |
| BE-1 | `B/Wms.Api/Common/Identity/BootstrapAuditorSeeder.cs`; `B/Wms.Domain/Security/AuditorRules.cs` (¿solo Auditor?); `B/Wms.IntegrationTests/Security/AuditorAccessTests.cs`, `AuditorHiddenTests.cs`, `BootstrapAuditorSeederTests.cs` | `SystemRolesCode.cs`, `WmsPolicyRoles.cs`, `WmsAuthentication.cs`, `SeedDataExtensions.cs`, `AuthController.cs`, `UserController.cs`, `Program.cs`, `PasswordResetEligibility.cs`, los manejadores de `Users/`, `GetSystemRolesHandler`, `NotificationTypeUpdateRules.cs`, `AuditLog.cs` y `AuditLogConfiguration.cs` (columnas), `deploy/staging/compose.staging.yaml`, `.env.staging.example` y `README.md` (solo nombres de claves) y `B/scripts/deploy-staging.sh:239` (la comprobación de `migrate` pasa de 6 a 7 roles; también en el `README.md:130`) |
| BE-2 | `B/Wms.Domain/Auditing/`: `AuditEntityCatalog`, `AuditFieldRule`, `AuditDossierKey`; `B/Wms.Infrastructure/Persistence/Auditing/`: `AuditDossierResolver`, `AuditNameResolver`; `B/Wms.Api/Common/Behaviors/AuditOperationBehavior.cs` | `AppDbContext.cs`, `IAuditContext.cs`, `AuditContext.cs`, las 11 entidades que entran o salen de `IAuditable`, los comandos que piden motivo, los tres de la carga del legacy y `WeighbridgeTicketPdfService.cs:146` |
| BE-3 | `B/Wms.Application/Auditing/`: `AuditEventCatalog`, `AuditEventBuilder`, `DossierReader`, consultas 01 a 04 y `AuditDossierPdf`; `B/Wms.Api/Controllers/v1/AuditorDossiersController.cs` | `AdministrationController.cs` (retiro) |
| BE-4 | `B/Wms.Application/Indicators/`: `IndicatorPeriod`, `BilledLinesReader`, `ReceivableAtDate`, consultas 05 y 06; `AuditorIndicatorsController.cs` | — |
| BE-5 | En `Indicators/`: `WarehouseBalanceReader`, `TonsReader`, `StaffReader`, consultas 07 y 08 | `ReportController.cs:151-160` (retiro) |

### 4.2. Frontend

| Fase | Nuevos | Cambian |
| --- | --- | --- |
| FE-1 | `FT/unit/guards/audit-mentions.spec.ts`; `FT/unit/middleware/auditor-access.spec.ts` | `api.ts`, `usePermissions.ts`, `role-routes.ts`, `auth.global.ts`, `menu-model.ts` (roles de «Notificaciones»), `AppTopbar.vue`, `AppRightMenu.vue`, `signalr.client.ts`, `notification-type.ts`, `user.ts`, `pages/admin/notifications/index.vue:35`, `pages/admin/users/index.vue:62` y los tres textos de §3.4 |
| FE-2 | `F/pages/auditor/audit.vue`; `F/features/auditor/`: `contracts/dossier.ts`, `composables/dossier.queries.ts` (firma), `components/DossierSearch.vue`, `DossierHeader.vue`, `DossierFilters.vue`, `DossierTimeline.vue`, `DossierEvent.vue`, `DossierInitialRecord.vue` | `list-pattern-routes.ts` (`OUTSIDE`) |
| FE-3 | `F/pages/auditor/indicators.vue`; `contracts/indicators.ts`, `composables/indicators.queries.ts` (firma), `utils/indicator-tone.ts`, `components/IndicatorPeriodBar.vue`, `IndicatorFigure.vue`, `FinanceBlock.vue`, `CustomersBlock.vue`, `OperationBlock.vue`, `StaffBlock.vue` | `list-pattern-routes.ts` (`OUTSIDE`) |

Se reutilizan los estilos de la ficha del camión (`TruckFileSection.vue`), el selector de período de Trazabilidad (`pages/index.vue:199-211`), `AppSearchSelect`, `AppFilterChip`, `AppFilterPopover`, `AppInfoIcon` y `format.ts`.

### 4.3. Lo que se borra (con `rm`, tras repetir el grep)

| Entrega | Backend | Frontend |
| --- | --- | --- |
| A | `Administration/Queries/GetAuditLogs/`, `AuditLogDto.cs` y la acción de `AdministrationController.cs:108-112`. En pruebas: `CatalogPoliciesTests.cs:103`, `ConfigurationCatalogContractTests.cs:427` y `CatalogListContractTests.cs:46, 93-113` (solo la fila y los casos de esa ruta) | `pages/admin/audit/`, `features/audit/` completa, la fila de `menu-model.ts:267`, `FT/unit/audit/`, `list-pattern-routes.ts:24` y `mock-sources.spec.ts:71` |
| B | `GetOperationalStatistics*`, `OperationalStatisticsDto`, `StatisticsVisibility.cs` y la acción de `ReportController.cs`. En pruebas: `OperationalStatisticsTests.cs`, `StatisticsVisibilityTests.cs` y el caso de `NationalizedReadsTests.cs:87` | `pages/reports/statistics.vue`, `useOperationalStatistics.ts`, sus tipos de `features/reports/types/index.ts:1-67` (los demás se quedan), su método en `reports-service.ts:11-31, 232` y el comentario de `menu-model.ts:39` |

`entity-labels.ts` sirve de base para los rótulos del Anexo A antes de borrarse.

## 5. Esquema y migraciones

**`AddAuditorRoleAndAuditDossiers`** (BE-1), con `dotnet ef`, después de traer `develop`. Contenido esperado:

- `InsertData` del rol Auditor, con Id fijo. Ningún otro rol cambia.
- `AddColumn` en `audit_logs`, todas anulables salvo la marca:

| Columna | Tipo | Contenido |
| --- | --- | --- |
| `operation_id` | `uuid` | Id del guardado (D24) |
| `operation` | `varchar(100)` | Nombre del comando, sin «Command» |
| `user_roles` | `varchar(100)` | Roles del momento, separados por coma |
| `reason` | `text` | Motivo (D30) |
| `dossiers` | `text[]` | Expedientes. Nulo: fila vieja o que no se muestra. Vacío: sin expediente propio (D27) |
| `is_money_or_dian` | `boolean`, no nulo, `false` | Marca (D31) |
| `names` | `jsonb` | Nombre del registro y de cada Id, antes y después (D28) |

- `CreateIndex`: `idx_audit_dossiers`, GIN sobre `dossiers`; `idx_audit_operation`, sobre `operation_id`.
- Si sale un `UpdateData`, un `DropColumn` u otra tabla, detente.

Agregar columnas anulables, o con un valor por omisión constante, no reescribe la tabla en PostgreSQL. Crear los dos índices sí la recorre y bloquea las escrituras de la auditoría, y con ellas los guardados, mientras tanto. `migrate` corre con el API arriba, así que se hace en una hora sin operación y I-1 mide antes cuánto tarda (R10).

**`AddIndicatorIndexes`** (BE-5): solo índices, y solo si D64 lo pide.

La migración vive en BE-1 y no en BE-2 para que haya una sola en la entrega A.

## 6. Pruebas

Se corre lo de cada fase con las cifras antes y después. En el frontend, `yarn test … --maxWorkers=3` y sin otra corrida a la vez.

| Fase | Filtro | Pruebas nuevas |
| --- | --- | --- |
| BE-1 | `Wms.Tests`: `Security\|Users\|Auth\|Notifications\|Guards`. `Wms.IntegrationTests`: `Security\|Auth\|Notifications\|Administration\|Catalogs` | Recorrido de D11 en los dos sentidos; hub; lista, detalle y comandos con 404; rol por API; semilla: crea, no repite, cambia el correo, correo ajeno, sin contraseña; recuperación por correo |
| BE-2 | `Wms.Tests`: `Domain\|Common\|Auditing`. `Wms.IntegrationTests`: **completa**, porque cambia lo que guarda toda la app | Una guardia: toda `IAuditable` está en el catálogo de entidades. Expedientes por entidad; factura de tres depósitos; comando con varios guardados; nombres de un registro borrado; rol del momento; las que dejan de auditarse; carga del legacy sin filas |
| BE-3 | `Wms.Tests`: `Auditing\|Common`. `Wms.IntegrationTests`: `Audit\|Administration\|Catalogs\|Security` | Una guardia: todo comando está en el catálogo del Anexo B, con su frase o como «no deja evento». Una por endpoint y error; los cuatro tipos; registro inicial de D3; filtros y conteos; cursor sin repetidos; PDF con filtro y con tope |
| BE-4 | `Wms.Tests`: `Indicators\|Reports\|Billing`. `Wms.IntegrationTests`: `Indicators\|Reports\|Billing` | El año igual a Facturación anual; servicios suman facturado; por cobrar a hoy igual a los saldos; cierre pasado; anuladas; grupo; línea a mano; guía de varios depósitos; mismos días y meses cortos |
| BE-5 | `Wms.Tests`: `Indicators\|Reports`. `Wms.IntegrationTests`: `Indicators\|Reports\|Warehouse\|Exits\|Security` | Existencias a una fecha; migrados; salida sin peso; tiquete repesado cuenta uno; personal igual a los eventos del usuario; período sin historia; medición de D64 |
| FE-1 | `test/unit/guards test/unit/layout test/unit/middleware test/unit/users test/unit/administration test/unit/weighbridge` | Rutas del Auditor; menú y barra; guardia de D22 |
| FE-2 | `test/unit/auditor test/unit/guards` | Tipos, sugerencias, filtros, registro inicial, aviso, «y n más», más eventos |
| FE-3 | `test/unit/auditor test/unit/guards` | Tono de cada cifra, «Sin datos» y «—», mes y año, enlaces de Personal |
| I-1 | `Wms.IntegrationTests` completa y `Wms.Tests` completa; `yarn test` completo | — |
| I-2 | Los filtros de BE-4 y BE-5, y `Security`; `yarn test` de `auditor`, `reports`, `layout` y `guards` | — |

**Por qué I-1 corre todo.** M-202 pide solo lo implementado, pero la entrega A cambia el guardado de toda la app y la autorización de todos los endpoints. En el L2, una regresión así rompió 93 pruebas de Facturación y se vio tarde.

**Guardias que aplican:** `NumberCultureGuardTests`, `ControllerAuthorizationTests` (`:81-105` pasa a aceptar `SessionAccess` y `AuditAccess`), `WmsPolicyRolesTests` y `SeededRolesTests`, que suman el rol y la política, y las de `FT/unit/guards/`.

**No se atribuyen a f10,** si ya fallan en `develop`: `AnnualReport_PutsManualLinesInOtherServices_WhateverTheirService` (intermitente) y `F08.InvoicePaymentsTests.M7_PartialPayment_ThenFullPayment_UseTheNetBalance`.

**Las 24 clases que leen `audit_logs`** no deberían cambiar: sigue habiendo una fila por entidad, con la misma descripción (D1, D30). Si una falla por eso, el defecto es de f10.

## 7. Casos QA

Datos inventados, creados en local. Los correos se leen en un sumidero SMTP local (`axllent/mailpit`), con `Email__SmtpHost` y `Email__SmtpPort` en el entorno. La cuenta del Auditor local se siembra con valores inventados en el entorno. «P» es pantalla a 1440 px; «M», también a 375 px; «I», prueba de integración.

### 7.1. Entrega A

| Caso | Criterio | Pasos | Esperado | Dónde |
| --- | --- | --- | --- | --- |
| QA12-F10-001 | RQ-254, cuenta sembrada | Arrancar el API con las claves; reiniciarlo | Un solo Auditor; el reinicio no crea otro ni cambia su contraseña | I |
| QA12-F10-002 | RQ-254, primer ingreso | Entrar con la contraseña provisional | Obliga a cambiarla; después, entra a su inicio | P |
| QA12-F10-003 | RQ-254, menú y barra | Entrar como Auditor | Solo sus vistas; sin placa, lector, ayuda ni avisos | M |
| QA12-F10-004 | RQ-254, otras rutas | Abrir `/billing`, `/admin/users`, `/ayuda`, `/escanear` y `/notifications` | «Sin acceso»; `/` lleva al inicio | P |
| QA12-F10-005 | RQ-254, otros endpoints | Recorrer todos con su token | 403, salvo los declarados; el hub también | I |
| QA12-F10-006 | RQ-254, nadie más | Entrar con los otros seis roles y abrir `/auditor/audit` y su API | Sin ítem en el menú, «Sin acceso» y 403, también el Admin | P, I |
| QA12-F10-007 | RQ-254, oculto | Como Admin: lista de usuarios, búsqueda por su nombre, selectores de rol y destinatarios de avisos | No aparece en ninguno, ni en los totales | P |
| QA12-F10-008 | RQ-254, intocable | Editar, desactivar, restablecer y cambiar roles por el API con su Id; asignar su rol a otro | 404 en los cuatro; 400 en el último | I |
| QA12-F10-009 | RQ-254, «Olvidé mi contraseña» | Pedirla con su correo, con uno de Báscula y con uno que no existe | Correo solo en el primero; la misma respuesta en los tres | P y correo |
| QA12-F10-010 | S7, cambio de correo | Cambiar la clave del correo y reiniciar; repetir con el correo de otro usuario | Cambia solo el correo; en el segundo, no cambia nada y el API arranca | I |
| QA12-F10-011 | RQ-254, avisos | Generar un aviso de cada nivel | No le llega correo ni notificación | Correo |
| QA12-F10-012 | RQ-254, nadie la nombra | Abrir los tres diálogos de §3.4 | Los textos nuevos; la guardia pasa | P |
| QA12-F10-013 | RQ-255, búsqueda | Escribir parte de un número, una placa, un nombre con y sin tilde, y un NIT | Cinco sugerencias y el total; un tiquete de ingreso no sale | M |
| QA12-F10-014 | RQ-255, línea de tiempo | Depósito nuevo: ingreso, corrección de peso, confirmar, segundo peso, levante, salida, factura | De lo más antiguo a hoy; un evento por guardado, con hora, usuario, rol, antes → después y motivo | M |
| QA12-F10-015 | RQ-255, nombres legibles | El depósito de 014 y otro con un producto borrado | Ningún Id ni nombre de tabla; el nombre que tenía | P |
| QA12-F10-016 | D1, varios expedientes | Facturar tres depósitos juntos y anular la factura | «Anuló la factura» en los tres y en el tercero; un solo evento en «Usuario», con sus enlaces | P |
| QA12-F10-017 | RQ-255, «Dinero y DIAN» | Activar el filtro en 014 | Solo los marcados y el registro inicial; los conteos de D36 | P |
| QA12-F10-018 | RQ-255, usuario y fechas | Combinar los dos filtros; quitarlos | La historia y los conteos cambian; vuelve completa | P |
| QA12-F10-019 | RQ-255, tercero | Cambiar correo, retención, plazo de pago y una tarifa | Un evento por cambio; todos menos el correo, resaltados | P |
| QA12-F10-020 | RQ-255, solo báscula | Tiquete con repesaje y cobro | Su historia completa; la búsqueda lo halla por número y por placa | P |
| QA12-F10-021 | RQ-255, usuario | Abrir a quien hizo 014 y 019; seguir un enlace y volver | Sus eventos del mes, cada uno con su expediente; «atrás» regresa | P |
| QA12-F10-022 | D2, sin expediente | Como Admin, cambiar un parámetro y una ciudad | En su expediente, con el área y sin enlace | P |
| QA12-F10-023 | D3, anterior al despliegue | Depósito creado antes de la migración, con un cambio después | «Datos al empezar la historia», el valor anterior al cambio y el aviso | P |
| QA12-F10-024 | D3, migrado | Depósito y tercero cargados del legacy de prueba | «Llegó del sistema anterior el …» | P |
| QA12-F10-025 | D29, rol del momento | Cambiar el rol de un usuario y abrir su historia | Lo anterior conserva el rol viejo | P |
| QA12-F10-026 | D45, historia larga | Tercero con más de 120 eventos | Carga de 50 en 50, sin repetidos ni saltos | P |
| QA12-F10-027 | RQ-255, lo que sale | Como Admin, abrir `/admin/audit` y su API | No existen; Administración no tiene «Auditoría» | P, I |
| QA12-F10-028 | RQ-256, PDF | Descargar 014 con y sin filtro | Lo que se ve, con filtro, fecha, hora y quién lo generó; nombre de D46 | P |
| QA12-F10-029 | RQ-256, tope | Pedir más de 2.000 eventos | El mensaje de C12-F10-04 | I |
| QA12-F10-030 | RQ-257, lo que se audita | Recorrer el Anexo A | Cada grupo deja su evento | I |
| QA12-F10-031 | RQ-257, lo que no | Mover inventario, imprimir etiqueta, guía y tiquete, y cargar el legacy de prueba | Ninguna fila nueva; las viejas siguen | I |
| QA12-F10-032 | RQ-257, jobs | Correr el cierre de períodos | Ninguna fila | I |

### 7.2. Entrega B

| Caso | Criterio | Pasos | Esperado | Dónde |
| --- | --- | --- | --- | --- |
| QA12-F10-033 | RQ-258, inicio | Entrar como Auditor; abrir `/reports/statistics` | Llega a los Indicadores; la ruta vieja no existe | M |
| QA12-F10-034 | RQ-258, facturado | Comparar un año con Facturación anual, con anulada, grupo, línea a mano y guía de tres depósitos | La misma cifra; los servicios suman lo facturado | P |
| QA12-F10-035 | RQ-258, cobrado | Pago, pago anulado y contado sin N.º SIIGO | Suma el primero y el tercero | P |
| QA12-F10-036 | RQ-258, por cobrar | Comparar hoy con Facturas; repetir con el mes anterior y un pago posterior | Igual a los saldos; al cierre, el pago posterior no resta | P |
| QA12-F10-037 | RQ-258, antigüedad | Facturas que vencen a 0, 1, 30, 31, 60, 61, 90 y 91 días | Cada una en su tramo | I |
| QA12-F10-038 | D5, en curso | Mes en curso y año en curso | La barra dice las fechas comparadas; los saldos, al cierre anterior | P |
| QA12-F10-039 | RQ-258, variación | Cifras que suben, bajan, empiezan de cero y no tienen anterior | ▲ y ▼ con el color de D62, «—» y «Sin datos» | P |
| QA12-F10-040 | RQ-258, clientes | Más de diez clientes y uno sin registrar | Diez y «Otros n clientes»; suman lo facturado | P |
| QA12-F10-041 | RQ-258, toneladas | Entradas, salidas, una sin peso, un migrado y un solo báscula | D57; la nota de salidas sin peso | P |
| QA12-F10-042 | RQ-258, bodega | Depósitos que salieron antes y después del cierre | Activos y días promedio al cierre | P |
| QA12-F10-043 | RQ-258, mercancía | Alternar «Por tipo» y «Por producto» | Cinco y «Otros»; el mismo total | P |
| QA12-F10-044 | RQ-258, personal | Comparar una fila con el expediente del usuario | Las tres columnas suman sus eventos | P |
| QA12-F10-045 | RQ-258, enlace | Pulsar un usuario | Su expediente, con el mismo período; ningún otro enlace | P |
| QA12-F10-046 | D4, sin historia | Un mes anterior al despliegue y el del despliegue | «Sin datos» y «Desde el …» | P |
| QA12-F10-047 | RQ-258, lo nuevo | Guía, montacargas y papelería facturadas | Cantidad, valor y parte de lo facturado | P |
| QA12-F10-048 | RQ-258, gráficas | «Mes» y «Año» | Doce meses y cinco años; semanas y meses. Con texto accesible | P |
| QA12-F10-049 | RQ-258, celular | Las dos vistas a 375 px | Los bloques, uno debajo del otro; las tablas, de lado | M |
| QA12-F10-050 | D63 | Hacer fallar un bloque | Los otros tres se ven; el que falló ofrece «Reintentar» | P |
| QA12-F10-051 | S4, tiempo | Medir con el volumen de D64 | Ninguna consulta pasa de 2 s | I |

## 8. Transición de datos

- `migrate` del L4 crea el rol, las columnas y los índices. No rellena, cuenta ni corrige ninguna fila (S9). Las de antes quedan sin expediente y no salen en ninguna historia (S3).
- **Antes del despliegue, lo hace el usuario:** pone en el servidor `BOOTSTRAP_AUDITOR_USERNAME`, `BOOTSTRAP_AUDITOR_EMAIL` y `BOOTSTRAP_AUDITOR_PASSWORD`. Sin ellas el API arranca igual, pero no crea al Auditor. `migrate` se corre sin operación, por los índices (§5).
- **Después:** el usuario entra como Auditor y cambia la contraseña. Desde ahí la clave de la contraseña ya no se usa y se puede quitar.
- La historia empieza con el primer guardado después del despliegue. Personal empieza ese día.
- Las sesiones abiertas de los demás roles siguen: la política nueva los deja pasar.

## 9. Fases

| Fase | Parte | Contenido | Criterio de salida | Estado |
| --- | --- | --- | --- | --- |
| BE-1 | Backend, A | D7 a D17; migración de §5 | Compuertas §6.1 del plan maestro; el recorrido de D11 en verde; migración como §5 | Hecha el 2026-12-22 |
| BE-2 | Backend, A | D23 a D34; Anexo A, salvo A.4 | §6.1; suite de integración completa; una lista de los comandos que ahora mandan motivo | Hecha el 2026-12-22 |
| BE-3 | Backend, A | D35 a D46; Anexos A.4 y B; contratos 01 a 04; retiro de `audit-logs` | §6.1; una prueba por endpoint y error | Hecha el 2026-12-22 |
| FE-1 | Frontend, A | D18 a D22 | Compuertas §6.2 del plan maestro; `yarn build` | Hecha el 2026-12-22 |
| FE-2 | Frontend, A | Pantalla de Auditoría, según los cinco tableros | §6.2; lista de revisión de patrones | Hecha el 2026-12-22 |
| I-1 | Integración, A | Conecta 01 a 04; menú; borra la columna A de §4.3; QA 001 a 032; informe A | §6.3 del plan maestro; suites completas | Hecha el 2026-12-22 |
| BE-4 | Backend, B | D47 a D56 y D61; contratos 05 y 06 | §6.1; cuadre con Facturación anual y con los saldos | Hecha el 2026-12-22 |
| BE-5 | Backend, B | D57 a D60 y D64; contratos 07 y 08; retiro de `statistics` | §6.1; medición con cifras | Hecha el 2026-12-22 |
| FE-3 | Frontend, B | Pantalla de Indicadores, según los dos tableros; D62 y D63 | §6.2; lista de revisión de patrones | Hecha el 2026-12-22 |
| I-2 | Integración, B | Conecta 05 a 08; inicio del Auditor; borra la columna B de §4.3; QA 033 a 051; informe B | §6.3 del plan maestro | Hecha el 2026-12-22 |

```mermaid
flowchart LR
  BE1["BE-1"] --> BE2["BE-2"] --> BE3["BE-3"] --> I1["I-1, entrega A"]
  FE1["FE-1"] --> FE2["FE-2"] --> I1
  I1 --> BE4["BE-4"] --> BE5["BE-5"] --> I2["I-2, entrega B"]
  I1 --> FE3["FE-3"] --> I2
  I1 -.-> QA["QA del usuario de A, mientras se hace B"]
  QA -.-> I2
  I2 --> FIN["QA del usuario de B y fusión única en develop"]
```

- **A la vez:** BE-1 a BE-3 con FE-1 y FE-2; luego BE-4 y BE-5 con FE-3. Las integraciones ocupan los dos repos.
- El usuario puede revisar A cuando cierre I-1. Lo que pida se corrige en la rama, entre dos fases de B.
- Después de la fusión, `s12/l4-cierre` y el despliegue son de la sesión que orquesta (M-221).

## 10. Riesgos

| # | Riesgo | Mitigación |
| --- | --- | --- |
| R1 | Calcular expedientes y nombres hace más lento cada guardado | Una consulta por clase, no por fila. BE-2 mide el guardado más grande (consolidar 50 facturas) antes y después; si suma más de 150 ms, se detiene y lo informa |
| R2 | Un fallo al auditar impide una operación | D34 y su prueba |
| R3 | `DefaultPolicy` deja fuera a otro rol | La condición solo mira al que tiene únicamente Auditor. Las pruebas de acceso de hoy corren sin cambios |
| R4 | Un endpoint futuro queda abierto al Auditor | La prueba de D11 falla hasta declararlo |
| R5 | Un comando futuro no tiene frase ni clase | La guardia de BE-3 falla hasta agregarlo |
| R6 | Un Admin que crea un usuario con el nombre o el correo del Auditor recibe el error de repetido y puede deducir que existe | Se acepta: cambiar el mensaje dejaría sin explicación los repetidos comunes. El usuario elige un nombre que no diga «auditor» |
| R7 | El año no cuadra con Facturación anual por centavos | El mismo reparto y una prueba con todos los casos. No se redondea antes de sumar |
| R8 | Las cifras de un mes cerrado cambian si luego se anula algo | Es a propósito (D51); lo dice el ícono de información |
| R9 | La base crece por los nombres guardados | Estimado: de 100 a 300 bytes por fila. Las tres clases que dejan de auditarse compensan parte. M-218 fija que no se borra |
| R10 | Crear los índices de la auditoría tarda en staging | Los guardados esperan mientras se crea. I-1 mide el tiempo en local con el volumen de D64 y lo deja en el informe, para elegir la hora |
| R11 | La mezcla con otro frente | f10 es el último y el único del L4 |

## 11. Fuera de alcance

- Cifrar o separar la auditoría y cualquier plazo de retención (M-218).
- Ligar o rellenar las filas viejas (S9).
- Auditar jobs, consultas, descargas e inicios de sesión.
- Más de un Auditor, su administración desde la app y un Centro de ayuda para él.
- Excel de los Indicadores, metas, presupuestos y avisos por cifra.
- Cambiar Facturación anual u otro reporte.
- La compuerta del lote y el despliegue del L4.

### 11.1. Cambios que este frente le pide al hub

La decisión se registró el 2026-12-22, con el «sí» del usuario («Registrar DEC-129»). Los demás se aplicaron ese mismo día, también con su «sí», junto con una corrección que no estaba en la tabla: la fila de `Admin` ya no menciona la auditoría.

| Documento | Hoy | Propuesta |
| --- | --- | --- |
| `D/contexto/decisiones.md` **(aplicado)** | — | «**DEC-129 — Auditoría por expediente e Indicadores: precisiones** (2026-12-22). Respuestas del usuario al plan cerrado de f10. **Expedientes:** cada fila de la auditoría lleva la lista de los suyos; precisa M-212. **Qué se audita:** lo de administración se sigue auditando y se ve en el expediente del usuario, con su área. **Antes del despliegue:** se muestran los datos al inicio y un aviso. **Personal:** cada guardado cuenta una vez, como operación, corrección o anulación. **Período en curso:** se compara con los mismos días del anterior; los saldos, con su cierre. **Entregas:** dos, con una sola fusión.» |
| `D/contexto/convenciones-tecnicas.md:34` **(aplicado)** | «el motivo va por `IAuditContext`. Un criterio «queda auditado» se cumple con esto: no crees tablas de auditoría.» | «el motivo va por `IAuditContext`. Cada fila lleva su operación, el rol del momento, sus expedientes y los nombres legibles (s12-f10). Una entidad `IAuditable` nueva se agrega a `AuditEntityCatalog`, y un comando nuevo que guarda, a `AuditEventCatalog`: dos guardias lo exigen. Un criterio «queda auditado» se cumple con esto: no crees tablas de auditoría.» |
| Ídem, permisos **(aplicado)** | — | «Un endpoint nuevo queda cerrado para el Auditor por omisión (`DefaultPolicy` y `ActiveUser`). Si es suyo, lleva `AuditAccess` y se declara en `AuditorAccessTests`.» |
| `D/contexto/contexto-negocio-wms-para-ia.md`, tabla de roles (`:106`) **(aplicado)** | Seis roles | Una fila más: «`Auditor` \| Auditor \| `/auditor/indicators` \| Solo los Indicadores del negocio y la Auditoría. Cuenta única, sembrada desde el servidor y oculta para los demás» |
| Ídem, `:445` **(aplicado)** | «No crees tablas de auditoría.» | «No crees tablas de auditoría. La consulta es solo del Auditor, por expediente; ninguna pantalla de la operación la nombra (`AF-319`).» |

## 12. Prompts por parte

- Backend: `planes/sprint-12/f10-auditoria-indicadores/prompt-s12-f10-auditoria-indicadores-backend-2026-12-22.md`.
- Frontend (maquetación): `planes/sprint-12/f10-auditoria-indicadores/prompt-s12-f10-auditoria-indicadores-frontend-2026-12-22.md`.
- Integración: `planes/sprint-12/f10-auditoria-indicadores/prompt-s12-f10-auditoria-indicadores-integracion-2026-12-22.md`.

**Cómo lanzarlas:** una sesión por fase. Primero, a la vez: backend con «Ejecuta BE-1» y frontend con «Ejecuta FE-1». Cada repo sigue con su siguiente fase al cerrar la anterior. Con BE-3 y FE-2 cerradas, integración con «Ejecuta I-1». Después, BE-4 y FE-3 a la vez, BE-5 y, al final, «Ejecuta I-2».

## 13. Mensajes de commit sugeridos

- BE-1: `feat(seguridad): rol Auditor, su cuenta y el cierre por omisión de los endpoints (DEC-126, s12-f10, BE-1)`
- BE-2: `feat(auditoria): cada guardado con su operación, sus expedientes y nombres legibles (DEC-126, s12-f10, BE-2)`
- BE-3: `feat(auditoria): expedientes del Auditor, su búsqueda y su PDF (DEC-126, s12-f10, BE-3)`
- BE-4: `feat(indicadores): dinero, cartera, clientes y servicios (DEC-126, s12-f10, BE-4)`
- BE-5: `feat(indicadores): mercancía, operación y personal (DEC-126, s12-f10, BE-5)`
- FE-1: `feat(seguridad): el Auditor entra solo a sus vistas y la operación no nombra la auditoría (DEC-126, s12-f10, FE-1)`
- FE-2: `feat(auditoria): maquetación de la Auditoría por expediente (DEC-126, s12-f10, FE-2)`
- FE-3: `feat(indicadores): maquetación de los Indicadores del negocio (DEC-126, s12-f10, FE-3)`
- I-1 e I-2: `feat(auditoria): integración de la entrega A (DEC-126, s12-f10, I-1)` y `feat(indicadores): integración de la entrega B (DEC-126, s12-f10, I-2)`
- Informes: `docs(sprint-12): informe de QA de f10, entrega A` y `… entrega B`
- Fusión: `Merge branch 's12/f10-auditoria-indicadores' into develop`

## 14. Registro de ejecución

| Fase | Estado | Commit | Notas |
| --- | --- | --- | --- |
| BE-1 | Hecha el 2026-12-22 | BE `e15039ef` | Compilación sin errores; filtro de §6: `Wms.Tests`, de 223 a 235 pruebas, e integración, de 344 a 367; modelo sin cambios pendientes. Migración `20261222195133_AddAuditorRoleAndAuditDossiers`, igual a §5 y aplicada solo en la base local. Bastó con las políticas: ningún otro controlador cambió. **Precisiones de D16:** sin nombre de usuario tampoco se crea la cuenta, porque uno por omisión la delataría; si el correo configurado ya es de otro usuario, tampoco. Cambiar el correo conserva la contraseña y cierra las sesiones abiertas del Auditor. El 404 al restablecer la contraseña conserva su mensaje de hoy, «Usuario no encontrado». `ReadActions_KeepActiveUser` no se aflojó: se agregaron casos propios. Citas movidas: `deploy-staging.sh:239` a `:240`. **Para BE-3 a BE-5:** cada endpoint nuevo se agrega a `AuditorAccessTests.AuditorEndpoints`. **Para el despliegue:** entre `migrate` y el API nuevo, el API anterior no conoce el rol y puede fallar en `administration/system-roles` (R10). **Aparte del frente:** `POST auth/logout` con el cuerpo vacío responde 500 |
| BE-2 | Hecha el 2026-12-22 | BE `8ae8e476` | Compilación sin errores; integración **completa**, de 1.672 a 1.691 pruebas; `Wms.Tests` completa, de 4.568 a 4.833 (filtro de §6, de 868 a 1.133); sin migraciones y modelo sin cambios pendientes. Ninguna prueba que lee `audit_logs` cambió. **R1:** unir 50 facturas pasó de 135 a 190 ms de mediana (+55, límite 150) y agruparlas, de 74 a 89. Aplica D67 a D69. Quedan 77 clases auditadas. Ahora mandan motivo 35 comandos; `ModifyFirstWeight`, `ModifySecondWeight`, `ModifyWeighingDate` y `UpdateDepartureAuthorization` lo hacen sin descripción, como antes. **Precisiones:** si un guardado posterior del mismo comando liga la factura al tiquete, sus filas se completan (D24, D26); el cálculo va en un punto de guardado, para no dañar la transacción (D34); al cambiar el «Facturado a», la fila sale en los dos terceros. **Para BE-3:** los estados van como número en los valores guardados y la cuenta bancaria se guarda completa: se muestran los cuatro últimos. **Para I-1:** la suite no ejecuta 20 comandos del Anexo B, como los de cuentas bancarias, roles de terceros y ubicaciones: mirarlos en pantalla |
| BE-3 | Hecha el 2026-12-22 | BE `c0a07742` | Compilación sin errores; filtro de §6: `Wms.Tests`, de 553 a 609 pruebas, e integración, de 337 a 365. También completas: 4.889 y 1.719 en verde. Sin migraciones. **Tiempos** con 458.251 filas de auditoría: abrir un expediente o su primera carga toma de 7 a 25 ms, y 271 ms la primera llamada en frío. **Retirado:** `audit-logs`, su consulta y sus pruebas. **Diferencias con el contrato:** tres 400 más (límite de resultados, eventos por carga y máximo de letras), `subtitle` puede ser nulo y, en «Usuario», `hiddenCount` cuenta solo dentro del período. `AuditEntityCatalog` suma «Primer peso» al vínculo del servicio con el camión, porque A.4 lo pide. **Áreas de A.1 en «Usuario»:** Vigilancia, Báscula, Comercio Exterior, Bodega, Facturación, Configuración y Tarifas y acuerdos, con el nombre del menú. **Precisiones:** un evento muestra hasta 200 cambios; un depósito migrado lleva la fecha de su ingreso; un modelo de tarifa del que solo cambian los parámetros no sale con su nombre. **Por confirmar con el usuario en su QA:** la llegada del camión sale en la historia del tiquete, pero no en la del depósito |
| FE-1 | Hecha el 2026-12-22 | FE `e1bb03bd` | Typecheck 0; filtro de §6, de 241 a 260 pruebas; lint, 5 avisos antes y después; `yarn build` con código 0. Lista de revisión de patrones: cumple en 8, 17, 22, 23 y 24; lo demás no aplica, porque la fase no crea pantallas. `AppRightMenu.vue` no cambió: ya filtra por rol. La conexión en tiempo real se abre ahora después de leer `user/me`, para todos los roles. El cambio de contraseña pendiente va antes que «Acceso Denegado» (`DEC-002`). Citas movidas: `menu-model.ts:267` a `:273` y `auth.global.ts:64` a `:70`. **Para I-1:** probar con el API el ingreso y la conexión del Auditor, abrir los tres diálogos de §3.4 (QA12-F10-012) y vaciar `PENDING_REMOVAL` y `PENDING_REMOVAL_ROUTE` de `audit-mentions.spec.ts` al borrar la auditoría vieja. **Para I-2:** el inicio del Auditor se cambia en `ROLE_DEFAULT_ROUTES`, con sus pruebas |
| FE-2 | Hecha el 2026-12-22 | FE `0ddc8be2`, `a78a07e9` | Typecheck 0; filtro de §6, de 56 a 102 pruebas (46 nuevas); lint sin errores ni avisos. Revisada en el navegador sin API, a 1440 y 375 px, en claro y oscuro, aunque no todas las combinaciones. Lista de revisión de patrones: ningún punto incumplido; a 375 px los botones no llegan a 44 px, porque el Auditor no trabaja en el celular (punto 25, no aplica). **Dudas resueltas con el plan:** `/auditor/audit` entra en `OUTSIDE` al enlazarla en el menú, en I-1, y `/auditor/indicators`, en I-2, porque la guardia `list-pattern` exige las dos cosas juntas; en «Usuario», cada evento lleva el rol de ese momento (D29); el color de «Estado» lo pone la pantalla, a partir del texto. **Buscador:** usa `AutoComplete` y no `AppSearchSelect`, que busca también con el campo vacío. Suma `utils/dossier-display.ts`, `components/DossierMatch.vue` y `shared/http/pending-integration.ts`; este último lo borra la integración que deje de usarlo. **Para I-1:** conectar las cuatro firmas de `dossier.queries.ts`, mandar `pageSize` 50 y repetir la revisión con datos reales |
| I-1 | Hecha el 2026-12-22 | BE `49af00ff`, FE `2acc885a` | **QA12-F10-001 a 032 en PASA**; informe en `informe-qa-s12-f10-auditoria-indicadores-entrega-a-2026-12-22.md`. Suites completas: `Wms.Tests` 4.895, integración 1.719, `yarn test` 2.501 en 327 archivos; typecheck 0, lint sin nuevos, `yarn build` con código 0 y sin cambios de modelo pendientes. Sin migraciones. **R10:** con 500.000 filas de auditoría, la migración tarda de 2,2 a 2,6 s en local y un guardado simultáneo espera como máximo 133 ms. **Defectos corregidos:** la quinta sugerencia del buscador salía cortada; un Id interno en las observaciones de los cobros de solo báscula y de montacargas; «Porcentaje» sin decir de qué retención; el título de un evento solo al pie del PDF. La auditoría vieja del frontend se borró (§4.3, columna A). **Pregunta para la QA del usuario:** la llegada del camión sale en el tiquete de solo báscula, pero no en el depósito (informe, §5). **Para FE-3 e I-2:** `shared/http/pending-integration.ts` se conserva; lo borra I-2 |
| BE-4 | Hecha el 2026-12-22 | BE `c7a9d97b` | Compilación sin errores; filtro de §6: `Wms.Tests`, de 1.531 a 1.584 pruebas, e integración, de 581 a 594. También completas: 4.948 y 1.732 en verde. Sin migraciones. **Los dos cuadres dan exacto:** el año es igual a Facturación anual, servicio por servicio, con anulada, grupo, línea a mano, papelería y guía de tres depósitos; lo «por cobrar» a hoy es igual a los saldos de Facturas. **Tiempos:** con la base local, unos 10 ms; con 21.940 facturas y tres años, de 51 a 208 ms (mediana). Ese volumen no trae grupos ni más pesajes. **Precisiones con el plan:** los porcentajes son nulos si no se facturó nada; una factura de contado que quedó con saldo por un pago anulado cuenta en «por cobrar», como en Facturas; una línea a mano dentro de un grupo va a «Otros»; quien no está registrado se agrupa por documento, aparte de un tercero registrado con el mismo. **Para BE-5:** faltan la serie por semanas y una cifra que admita nulo para los depósitos activos. **Para I-2:** validar los esquemas de FE-3 con el API real y repetir los dos cuadres en pantalla |
| BE-5 | Hecha el 2026-12-22 | BE `4e18a569` | Compilación sin errores; filtro de §6: `Wms.Tests`, de 220 a 241 pruebas, e integración, de 442 a 450. También completas: 4.970 y 1.740 en verde. **Medición de D64,** con tres años de datos inventados (46.800 tiquetes, 21.600 facturas, 5.400 de ellas en grupos, y 500.125 filas de auditoría), en mediana: dinero, hasta 173 ms; clientes, 181 ms; mercancía y operación, 704 ms; personal, 1.099 ms. Ningún bloque llega a 2 s: **no hay `AddIndicatorIndexes`**. **Retirado:** `reports/statistics`, con sus pruebas. **Personal** cuenta los mismos eventos que el expediente «Usuario», comprobado contra C12-F10-03. **Precisiones con el plan:** la primera carga es el primer movimiento de inventario; un depósito hoy cerrado cuenta como activo en la fecha en que tenía existencias; un neto de 0 es una salida sin peso; el peso de un camión se reparte entre sus productos por peso o, si falta, por cantidad. **Para la QA:** las salidas sin peso incluyen las de patio, que nunca se pesan. **Para I-2:** la página vieja de estadísticas queda sin endpoint hasta que la borre |
| FE-3 | Hecha el 2026-12-22 | FE `024c550c` | Filtro de §6: de 106 a 157 pruebas (51 nuevas); typecheck 0 y ESLint de lo tocado sin avisos. `yarn build` no se corrió. Página `/auditor/indicators` con los cuatro bloques, «Mes» y «Año», cada uno con su propia carga, su error y su «Reintentar». **Gráficas propias** en SVG y HTML, sin `chart.js`, con resumen en texto y tabla para el lector de pantalla. **El período va en la dirección** (`?mode=month&period=2026-11`), para que «atrás» desde un expediente vuelva al mismo. **`DEC-002`:** el tablero pinta «Al día» en gris; D62 lo juzga, así que va en verde o rojo. «Lo que el legacy no cobraba» se pinta con C12-F10-06. **Revisión en el navegador** con datos ficticios, sin API: 1440 y 375 px, claro y oscuro. No se miraron los anchos de 768 a 1199 px. El lienzo servía la versión `1797853010-452c` y el plan aprobó `1797731154-3957`: se siguió la servida, sin comparar las dos. **Para I-2:** conectar cuatro firmas, enlazar el menú y `OUTSIDE` a la vez, borrar `pending-integration.ts` y `reports/statistics.vue`, y revisar si `chart.js` queda sin uso |
| I-2 | Hecha el 2026-12-22 | BE `190293bb`, FE `afcf3de2` | **QA12-F10-033 a 051 en PASA** y repaso de 003, 014, 021 y 028; informe en `informe-qa-s12-f10-auditoria-indicadores-entrega-b-2026-12-22.md`. Suites completas: `Wms.Tests` 4.970, integración 1.741, `yarn test` 2.557 en 331 archivos; typecheck 0, lint sin nuevos, `yarn build` con código 0 y sin cambios de modelo pendientes. Sin migraciones. **Los dos cuadres, en pantalla:** 2026 y 2025 iguales a Facturación anual; «Por cobrar» de hoy igual a los saldos de Facturas ($ 94.113.170,27 con los datos inventados). **Defecto corregido, de la entrega A:** los pagos, las líneas y las retenciones no llegaban al tercero de su factura (D40, Anexo A). **También:** una raya suelta en la barra del período por debajo de 1200 px. La columna B del frontend de §4.3 y `pending-integration.ts` se borraron. `chart.js` quedó sin uso; el plan no pide quitarlo. **Pregunta para la QA del usuario:** la nota «salidas sin peso no suman» junta las de patio con las que faltan por pesar (informe, §5). **Faltan:** los textos de §11.1, con el «sí» del usuario |
| Ajuste de la QA | Hecho el 2026-12-22 | BE `f86c2b6e`, FE `5722ee9d` y `c38f348c` | Lista de expedientes al entrar a Auditoría y botón «Volver a la lista». Plan: `plan-cerrado-s12-f10-ajuste-listado-auditoria-2026-12-22.md` |
| Fusión en `develop` | Hecha el 2026-12-22 | BE `9279e953`, FE `7e8cf80b` | `--no-ff`, con la QA del usuario aprobada. Antes se trajo `develop` a la rama (`DEF-F11-053` a `055`), sin conflictos, y se escribió el `CHANGELOG`. Suites completas sobre lo unido: `Wms.Tests` 4.971, integración 1.757, `yarn test` 2.586 en 334 archivos; typecheck 0; lint con 43 errores y 138 avisos, como en el cierre del L3; `yarn build` con código 0 y sin cambios de modelo pendientes. Sin etiqueta ni despliegue |

---

## Anexo A. Qué se audita, entidad por entidad

**$** marca los campos «Dinero y DIAN». «Interno» es lo que se guarda y no se muestra (D27). Los campos no listados son internos. BE-2 confirma los nombres de las propiedades en el código; si una no existe con ese nombre, usa la equivalente y lo anota.

### A.1. Van a un depósito, a un tiquete o a un tercero

| Entidad | Expediente | Campos que se muestran |
| --- | --- | --- |
| `WarehouseStorage` | El depósito | Estado, tipo de mercancía **$**, valor de la carga y moneda **$**, TRM **$**, fecha de ingreso **$**, fecha de ingreso a la aduana **$**, salida prevista, planilla o carta porte, responsable, cuadrilla, manejo de la carga, inspección, observaciones, inicio del cobro **$** |
| `ImportWarehouseStorage` | Su depósito | Manifiesto DIAN y su fecha **$**, peso y cantidad de plantilla **$**, nacionalizado **$**, prórroga **$**, observaciones |
| `WarehouseStorageEntry` | Su depósito | Manifiesto y su fecha **$**, peso de manifiesto **$**, peso de la mercancía **$**, valor **$**, planilla, transportadora, placa, queda sobre el vehículo, anulada |
| `WarehouseStorageProduct` | Su depósito | Producto **$**, cantidad y peso declarados **$**, cantidad amparada **$**, embalaje, ubicación. Internas: las existencias |
| `WarehouseStorageEntryProduct` | Depósito de su entrada | Producto **$**, cantidad y pesos **$** |
| `WarehouseStorageCargoUnit`, `…CargoUnitProduct` | Su depósito | Tipo y número de unidad, estado, producto y cantidad |
| `WarehouseStorageProductPlacement` | Depósito de su producto | Ubicación y cantidad |
| `ReceptionLog`, `ReceptionLogProduct` | Depósito de su entrada | Estado, llegada, fin del descargue, quién recibió, cuadrilla, comentarios, cantidades recibidas |
| `WarehouseNovelty` | Depósito de su producto | Tipo, descripción, cantidades, anulada |
| `ImportRelease` | Depósito de su producto | N.º y fecha del levante, aceptación, cantidad y peso, FOB y tasa, todos **$** |
| `ImportReleaseNumber` | Su depósito | N.º de levante **$** |
| `PackingListFile`, `PackingListItem` | El depósito asociado; sin él, solo «Usuario» | Archivo, proveedor, referencia, cantidad y peso **$** |
| `ServiceRecord` | Los depósitos del servicio o su tiquete | Cliente **$**, tipo de documento y su fecha, manifiesto de carga **$**, perecedero, modalidad |
| `ServiceRecordStakeholder` *(se suma)* | Como `ServiceRecord` | Importador, exportador, agencia de aduanas y transportadora, por su rol |
| `ServiceRecordEntryLog` *(se suma)* | Como `ServiceRecord` | Placa del camión que se une o se quita |
| `ServiceRecordDocument` *(se suma)* | Como `ServiceRecord` | Tipo, número y fecha del documento **$** |
| `EntryLog` | Los depósitos y tiquetes del camión; sin ellos, solo «Usuario» | Placa, conductor, motivo de ingreso, hora de entrada, estado, observaciones |
| `Manifest` | Como `EntryLog` | N.º de manifiesto **$**, carga |
| `DepartureAuthorization` | Como `EntryLog` | Quién autorizó, fecha, observaciones |
| `WeighbridgeCycle` | Los depósitos del servicio o de la salida; en solo báscula, su tiquete | N.º de tiquete, modo de pago **$**, estado, observaciones, anulado. Interna: la primera impresión |
| `WeighbridgeWeighing` | Como su ciclo | Peso bruto, tara o intermedio **$**, fecha del pesaje **$** |
| `ForkliftUse` *(se suma)* | Depósitos del servicio o del camión, y el tercero | Montacargas, horómetros, modo de pago **$**, estado |
| `GoodsExit` | Los depósitos de sus líneas | N.º, tipo, estado, vehículo, conductor, transportadora, destino, orden del cliente, observaciones, peso despachado **$** |
| `GoodsExitLine`, `GoodsExitTicket` *(se suman)* | Depósito de la línea o del tiquete | Producto, cantidad **$**, cantidad cargada **$**, peso repartido **$** |
| `DispatchGuide` | Los depósitos de su salida | N.º de guía **$**, modo de pago **$**, cobro por guía o por depósito **$**, vigencia, firmante, anulada |
| `DispatchGuideLine` *(se suma)* | Su depósito | Producto, cantidad y peso **$** |
| `Invoice` | Los depósitos de sus líneas o su tiquete, y el «Facturado a» | N.º SIIGO, facturado a, estado, fecha, vencimiento, subtotal, IVA, retención, total, período, nota crédito, observaciones; todos **$** menos las observaciones |
| `InvoiceItem` | Como su factura | Concepto, cantidad, precio y total **$** |
| `InvoicePayment` | Como su factura | Valor, medio, referencia, fecha, recibo, estado **$** |
| `InvoiceWithholding` | Como su factura | Tipo, porcentaje, base y valor **$** |
| `InvoiceGroup` | Los de sus facturas | N.º SIIGO, fecha de cobro, total, estado **$** |
| `InvoiceAlert` | — | Interna: «Revisó la alerta de la factura» sale por la operación |
| `StorageBillingPeriod`, `BillingAmountOverride` | Su depósito, solo al facturarse o si se ajusta a mano | Período, valor ajustado **$**. Internos mientras el período está abierto (D32) |
| `Stakeholder` | El tercero | Nombre, documento, correo, teléfono, cámara de comercio, estado, UAP, estado financiero **$**, salidas bloqueadas **$** |
| `StakeholderBusinessRole` *(se suma)* | El tercero | Rol agregado o quitado |
| `StakeholderBankAccount` | El tercero | Banco, tipo y número (solo los cuatro últimos) **$** |
| `StakeholderBillingConfiguration` | El tercero | Ciclo, plazo de pago, cupo, preferencia y facturar a **$** |
| `StakeholderWithholding` | El tercero | Tipo y porcentaje **$** |
| `BillToException` | El tercero de su configuración | Importador y facturar a **$** |
| `CustomerImporter` | El cliente y el importador | Importador agregado o quitado |
| `Agreement`, `AgreementService`, `AgreementParameter` | El tercero | Servicio, modelo de tarifa, tipo de mercancía, modalidad, IVA incluido, vigencia y valores **$** |

### A.2. Se ven solo en «Usuario», con su área

| Área | Entidades |
| --- | --- |
| Administración · Usuarios | `ApplicationUser` (nombre, documento, correo, teléfono, estado y roles; nunca la contraseña ni sellos) |
| Administración · Notificaciones | `NotificationType`, `NotificationTypeRole` |
| Administración · Parámetros | `SystemParameter`, `FieldPrefix`, `WarehouseAlertThreshold` |
| Administración · Respaldos | `BackupDestination`, `BackupRun` |
| Tarifas · Tasa de cambio | `WeeklyExchangeRate` **$** |
| Tarifas · Servicios | `Service`, `ServiceMinimumValue`, `ServicePrice`, `ServicePricingRule`, `ServicePricingRuleParameter`, `FormulaType`, `ForkliftRate`, todas **$** |
| Tarifas · Modelos | `TariffModel`, `TariffModelParameter` **$** |
| Configuración | `CargoUnitType`, `City`, `Crew`, `Driver`, `EntryReason`, `MerchandiseType`, `PackagingType`, `PackingListSupplier`, `Product`, `Vehicle`, `WarehouseLocation` |

`LegacyImportBatch` sigue siendo `IAuditable`, pero solo la crean los comandos de la carga, que quedan suspendidos: no deja filas.

### A.3. Dejan de auditarse

`InventoryMovement`, `DispatchGuidePrintLog` y `WarehouseStorageLabelPrint`, porque ya son historia en sí, y todo lo que guarda la carga del legacy: `ImportLegacyFile`, `OpenMigratedBilling` y `BackfillProductNumbers`. Las importaciones de terceros y de acuerdos por plantilla **sí** se auditan: las hace una persona sobre datos vivos.

Siguen sin auditarse, porque son cálculo o copia de otra fila: `WarehouseReserve`, `StorageBillingPeriodProduct`, `sent_notification_emails`, notificaciones, fotos y tokens.

**Cuentas:** 71 de hoy − 3 = 68, más 9 que se suman (con `BackupRun`, D67) = 77 clases auditadas. El plan contaba 73 porque `BackupRun` y `LegacyImportBatch` nombran `IAuditable` solo en un comentario.

### A.4. Registro inicial y franja

| Tipo | Franja (4 datos) | Registro inicial |
| --- | --- | --- |
| Depósito | Cliente y documento; tipo; estado; fecha de registro | Tiquete, placa, carta porte o planilla, manifiesto DIAN **$**, cliente **$**, tipo de mercancía **$**, primer peso **$**, peso de manifiesto **$**, cantidad declarada **$**, transportadora, conductor y motivo de ingreso. Es la primera entrada; las demás son eventos |
| Tiquete | Cliente; placa; estado; fecha | Tiquete, placa, conductor, cliente **$**, primer peso **$**, modo de pago **$** y motivo de ingreso |
| Tercero | Documento; roles; estado; fecha de registro | Nombre, documento, roles, correo, teléfono, cámara de comercio y UAP |
| Usuario | Usuario y correo; rol; estado; período | No tiene |

Un dato vacío no se pinta.

## Anexo B. Frase y clase de cada operación

Con un solo campo cambiado manda la frase del campo (D35). «{…}» se completa con el dato. Una operación sin fila visible no deja evento.

### B.1. Frases por campo

Peso → «Corrigió el peso». Fecha del pesaje → «Corrigió la fecha del pesaje». Peso de manifiesto → «Corrigió el peso de manifiesto». Cantidad amparada → «Corrigió la cantidad amparada». Cantidad declarada → «Corrigió la cantidad declarada». Manifiesto DIAN → «Corrigió el manifiesto DIAN». Los demás → «Cambió {el campo}»: el cliente, el tipo de mercancía, la transportadora, el conductor, la placa, la agencia de aduanas, el importador, las observaciones, el plazo de pago, las retenciones, el correo.

### B.2. Operación: registrar o avanzar algo

| Módulo | Comando → frase |
| --- | --- |
| Vigilancia | `CreateEntryLog` → Registró la llegada del camión · `CreateManifest` → Agregó un manifiesto · `RegisterDeparture`, `CreateDepartureAuthorization` → Registró la salida del camión |
| Báscula | `RegisterStorageEntry`, `InitiateStorageWeighing` → Registró el ingreso en Báscula · `InitiateWeighingOnly` → Registró el servicio de solo báscula · `InitiateOutputWeighing` → Registró la salida en Báscula · `RecordWeighing` → Registró el primer peso o Registró el segundo peso · `CompleteCycle` → Cerró el tiquete · `AddPendingDuplicate` → Duplicó la entrada · `Process…Payment` → Cobró el servicio · `Start…PendingBilling` → Dejó el servicio a crédito · `AddServiceRecordDocument` → Agregó un documento |
| Bodega | `CreateReception` → Recibió la mercancía · `CreateReceptionWithoutWeighbridge` → Registró el ingreso sin báscula · `PlaceStock` → Ubicó la mercancía · `CreateNovelty` → Registró una novedad · `StartForkliftUse` → Inició el montacargas · `EndForkliftUse` → Finalizó el montacargas · `RegisterExitLoading` → Registró el cargue · `RegisterYardExit` → Registró la salida de patio |
| Comercio Exterior | `ConfirmStorageDeposit` → Confirmó el depósito · `ValidateDeposit` → Validó el depósito · `RegisterImportRelease`, `AddReleaseNumber` → Agregó el levante · `AddDepositProduct` → Agregó un producto · `RegisterStorageExtension` → Registró la prórroga · `ImportPackingList` → Cargó la lista de empaque · `AssociatePackingListItems` → Asoció la lista de empaque · `CreateSupplier` → Agregó un proveedor · `UpsertExit` al crear → Creó la salida · `ConfirmExit` → Confirmó la salida · `GenerateGlobalDispatchGuide` → Emitió la guía |
| Facturación | `IssueInvoice`, `AssignInvoiceNumber` → Facturó el almacenamiento, la báscula, la guía o los servicios, según sus líneas · `ReissueInvoice` → Refacturó · `CreateInvoiceGroup` → Consolidó las facturas · `AddManualInvoiceLine` → Agregó una línea a la factura · `RecordPayment`, `RecordFullPayment` → Registró un pago · `ReviewInvoiceAlerts` → Marcó la factura como revisada · `CloseStoragePeriods` → Cerró el período de almacenamiento · `ClassifyDeposit` la primera vez → Asignó el tipo de mercancía |
| Terceros y tarifas | `CreateStakeholder`, `QuickCreate…` → Registró el tercero · `ConfirmStakeholderImport` → Cargó terceros por plantilla · `ConfirmAgreementImport` → Cargó acuerdos por plantilla · `AssignBusinessRole` → Agregó un rol · `AddCustomerImporter` → Agregó un importador · `CreateBankAccount` → Agregó una cuenta bancaria · `AddAgreementTariff`, `CreateRatesCustomer` → Agregó un acuerdo · `CreateExchangeRate`, `RegisterAutomaticExchangeRate` → Registró la tasa de la semana |
| Catálogos y usuarios | `Create…` → Agregó {registro} «{nombre}» · `ImportCities` → Cargó ciudades · `ActivateService`, `ActivateServicePricingRule` → Activó {registro} · `CreateUser`, `CreateUserWithRoles` → Creó el usuario {nombre} · `RunBackup` → Hizo un respaldo |

### B.3. Corrección: cambiar un dato ya guardado

| Módulo | Comando → frase con varios campos |
| --- | --- |
| Vigilancia y Báscula | `CorrectEntryLog`, `UpdateEntryLogInfo`, `CorrectEntryByScale`, `CorrectEntryByForeignTrade` → Corrigió el ingreso · `UpdateServiceRecord` → Corrigió el servicio · `ModifyFirstWeight`, `ModifySecondWeight` → Corrigió el peso · `ModifyWeighingDate` → Corrigió la fecha del pesaje · `SetSecondWeighing` → Cambió «Requiere segundo pesaje» · `UpdateTicketObservations` → Cambió las observaciones · `RemovePendingDuplicate` → Descartó la entrada duplicada · `RemoveServiceRecordDocument` → Quitó un documento · `UpdateDepartureAuthorization` → Corrigió la salida del camión |
| Bodega | `MovePlacement` → Movió la mercancía · `ReleasePlacement` → Liberó la ubicación · `AdjustInventory` → Ajustó el inventario · `UpdateNovelty` → Corrigió la novedad |
| Comercio Exterior | `UpdateDepositMainData` → Cambió los datos del depósito · `UpdateDepositProduct`, `ChangeDepositLineProduct` → Corrigió el producto · `RemoveDepositProduct` → Quitó un producto · `UpdateCoveredQuantities` → Corrigió la cantidad amparada · `UpdateImportRelease` → Corrigió el levante · `WithdrawImportRelease`, `RemoveReleaseNumber` → Quitó el levante · `SetDepositNationalized` → Cambió «Nacionalizado» · `CorrectDepositEntryDate` → Corrigió la fecha de ingreso · `UpdateEntryShippingFormNumber` → Cambió la planilla · `SetEntryStaysOnVehicle` → Cambió «Queda sobre el vehículo» · `CorrectCargoUnit`, `SetCargoUnitBreakdown` → Corrigió la unidad de carga · `DeletePackingList` → Quitó la lista de empaque · `UpsertExit` al editar → Corrigió la salida |
| Facturación | `UpdateInvoice`, `UpdateInvoiceRecipient` → Corrigió la factura · `BackfillWeighbridgeInvoiceLines` → Completó las líneas de las facturas de báscula · `RemoveManualInvoiceLine` → Quitó una línea de la factura · `CorrectInvoiceGroupNumber` → Corrigió el N.º SIIGO · `ClassifyDeposit` con tipo previo → Cambió el tipo de mercancía |
| Terceros y tarifas | `UpdateStakeholder` → Cambió los datos del tercero · `RemoveBusinessRole` → Quitó un rol · `SetExitBlock` → Bloqueó las salidas o Quitó el bloqueo de salidas · `ReplaceStakeholderWithholdings` → Cambió las retenciones · `UpsertBillingConfiguration` → Cambió la configuración de facturación · `RemoveCustomerImporter` → Quitó un importador · `UpdateBankAccount`, `DeleteBankAccount` → Cambió o Quitó una cuenta bancaria · `UpdateAgreementTariff` → Cambió una tarifa · `RetireAgreementTariff` → Retiró una tarifa · `ApplyBulkTariff`, `ApplyBulkTariffAdjustment`, `ApplyTariffAdjustment` → Ajustó las tarifas · `UpdateExchangeRate`, `SetExchangeRateAutoFetch` → Cambió la tasa de la semana |
| Catálogos y usuarios | `Update…`, `Upsert…`, `SetServicePrice` → Cambió {registro} «{nombre}» · `Delete…`, `Deactivate…` → Quitó o Desactivó {registro} «{nombre}» · `UpdateUser` → Cambió los datos del usuario {nombre} · `AssignRolesToUser`, `RemoveRolesToUser` → Cambió los roles de {nombre} · `ManageUserActivation` → Activó o Desactivó al usuario {nombre} · `ResetUserPassword` → Restableció la contraseña de {nombre} · `ChangePassword` → Cambió su contraseña |

### B.4. Anulación: anular, cancelar o reabrir

`VoidEntry` → Anuló el ingreso · `VoidServiceRecord` → Anuló el servicio · `VoidWeighing` → Anuló el pesaje · `VoidNovelty` → Anuló la novedad · `CancelWarehouseStorage` → Anuló el depósito · `CancelExit` → Canceló la salida · `ReopenExit` → Reabrió la salida · `CancelInvoice` → Anuló la factura · `CancelInvoiceGroup` → Anuló las facturas consolidadas · `DeleteInvoiceGroup` → Deshizo la consolidación · `DiscardInvoice` → Descartó la factura anulada · `VoidPayment` → Anuló un pago.

### B.5. No dejan evento

Vistas previas (`Preview…`), inicio y cierre de sesión, refresco y pedido de contraseña, `ResetPasswordWithToken` (D68), lectura de avisos, `GetBankAccounts`, `ReconcileDeposits`, `TestBackupDestination` y los tres comandos de la carga del legacy.
