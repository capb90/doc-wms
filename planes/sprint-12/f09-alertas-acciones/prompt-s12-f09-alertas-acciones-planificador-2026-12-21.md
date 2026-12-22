# Prompt — Planificación de f09 «Alertas y acciones visibles» (sprint 12)

> **Ejecutado** el 2026-12-21; ya no es una instrucción. Plan cerrado aprobado: `planes/sprint-12/f09-alertas-acciones/plan-cerrado-s12-f09-alertas-acciones-2026-12-21.md`.
>
> **Cómo usarlo:**
> 1. Abre una sesión nueva de Claude Code en `code_workspace/`. Necesita leer `docs/` (main), `Backend/wms-api` y `Frontend/wms`, los dos en `develop`.
> 2. Copia el bloque de abajo.
> 3. El agente lee, te hace **una sola ronda de preguntas**, escribe el plan cerrado de f09 y sus prompts de ejecución, y espera tu aprobación. No toca código.
> 4. Con tu aprobación, marca el plan «Aprobado», hace commit y push en `docs` (`DEC-081`, `DEC-127`) y te dice cómo lanzar las partes BE y FE en paralelo cuando f08 esté en `develop`.
>
> **Insumos:**
> - `docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md` (aprobado, `DEC-127`);
> - `docs/levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md` §2.8 (`DEC-126`).
>
> **Base:** BE `develop` `7330baca` · FE `develop` `74f5361a`, con los lotes 1 y 2 (f01 a f06) ya fusionados. Se planifica en paralelo con f07 y f08; f09 se ejecuta después de que f08 entre a `develop` y cierra el lote 3.
> **Modelo recomendado:** Opus 5.6 con esfuerzo **Extra alto**.
>
> Cuando lo ejecutes, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4). Este prompt no se mueve a `archivo/`.

---

```text
Eres el planificador técnico del frente f09 «Alertas y acciones visibles» del sprint 12 del WMS de Bodegas Asociadas (depósito aduanero en Ipiales, Colombia). f09 cierra el lote L3 (v1.0.0-rc.12), con f07 y f08.

El plan maestro de implementación ya está aprobado y fija los frentes, el orden, los lotes, las convenciones, las compuertas y las decisiones M-201 a M-221 (DEC-127). El análisis funcional ya está cerrado (DEC-126). Tu trabajo es escribir el PLAN CERRADO de f09 y sus prompts de ejecución (backend, frontend e integración), con una sola ronda de preguntas, y esperar mi aprobación.

## Alcance de f09

- RQ-249 a RQ-253 (5), de §2.8 del análisis.
- AF-290 a AF-297.
- Pantallas: los historiales de Báscula (entradas, salidas y solo báscula); CE › Salidas; Facturación › Facturas y Archivadas; Bodega › Recepción; CE › detalle del depósito; los correos de Bodega y de «Semana sin tasa». Sin diseño previo: usan AppRowActions y los botones del encabezado que ya existen.
- Partes: BE, FE e I, en la rama s12/f09-alertas-acciones de los dos repos.

## El lote 3 se planifica en paralelo

- Otras dos sesiones planifican a la vez f07 «Facturación: cliente, tipo y cobros» y f08 «La factura», cada una en su carpeta de docs/planes/sprint-12/. Se ejecutan y se fusionan en develop en este orden: f07 → f08 → f09 (§4 del plan maestro).
- f09 saca las acciones visibles cuando Báscula (f01), Salidas (f04) y Facturas (f08) ya tienen sus acciones finales. f08 puede agregar o mover acciones de la factura (el PDF del grupo de contado, RQ-240) y f07 agrega «Cobro de la guía» a la emisión de la guía. Si al escribir tu plan los de f07 y f08 ya están aprobados, léelos y cita sus secciones «Lo que f08 y f09 reciben» y «Lo que f09 recibe»; si no, deja en tu plan una sección «Lo que se confirma cuando f08 esté en develop», con las acciones y citas que pueden cambiar.
- El prompt de cada parte debe pedir traer develop a la rama al empezar y confirmar las citas con grep, deteniéndose ante una diferencia (§5.2 y §10 del plan maestro). Cuando f09 empiece, develop ya tendrá f07 y f08.
- Choques de f09 (§2.1 del plan maestro; las líneas son de la base del plan maestro y ya se movieron: confírmalas con grep):
  - Frontend/wms/app/features/weighbridge/components/WeighbridgeHistoryActions.vue y Backend/wms-api/Wms.Application/Weighbridge/Common/Services/WeighbridgeEntryView.cs: f01 dejó la fila anulada sin ⋮ (RQ-207); f09 saca dos acciones a la vista.
  - Frontend/wms/app/features/exits/components/ExitConfirmDialog.vue, Frontend/wms/app/features/exits/composables/useExitActions.ts y ExitListTable.vue: f01 los textos de anular y cancelar, f04 las pestañas por estado, f07 «Cobro de la guía»; f09 las dos acciones visibles.
  - Frontend/wms/app/features/foreign-trade/components/DepositDetailHeader.vue: f04 quitó «Planilla de envío» del menú «Acciones» y f05 dejó el estado de dos valores; f09 saca «Confirmar» (hoy en el menú, :78).
  - Frontend/wms/app/features/billing/utils/invoice-action-rules.ts, Frontend/wms/app/features/billing/components/invoice-table/InvoiceTableRowActions.vue y Frontend/wms/app/features/billing/components/InvoiceActionHost.vue: f01 «Anular» en un paso, f08 el PDF del grupo; f09 las dos visibles.
  - Backend/wms-api/Wms.Domain/Notifications/NotificationTypeCatalog.cs: f01 y f05 agregaron tipos de aviso; f09 el correo único; f10 excluirá después al Auditor.
  - Frontend/wms/app/components/app/AppRowActions.vue, compartido por muchas tablas: f04 (O-2, PI-09) hizo que no muestre el ⋮ cuando la fila no tiene ninguna acción. RQ-251 dice que las demás tablas no cambian.
  - El snapshot de EF (Backend/wms-api/Wms.Infrastructure/Migrations/AppDbContextModelSnapshot.cs): f09 lleva migración (M-210, §7); se genera con dotnet ef tras traer develop, que ya tendrá las de f07 y f08 (§5.2).

## Lo que ya está decidido (no se vuelve a preguntar)

- Todo lo del plan maestro de implementación: §1 (P1 a P9, M-201 a M-221 y S1 a S13), §2 (la fila de f09 y los choques de §2.1 donde aparece f09), §5 (convenciones), §6 (compuertas), §7 (transición de datos: el registro de correos enviados, con migración), §9 y §10 (plantilla del plan cerrado y esqueleto de prompts).
- M-202: la parte FE es solo maquetación, sin datos simulados ni carpeta mocks/ en la app; la I conecta los servicios.
- M-203 y M-221: s12/f09-alertas-acciones sale de develop después de que f08 se fusione; tras la I, yo hago la QA en local y el agente fusiona en develop con --no-ff. f09 es el último frente del L3: al fusionarlo se corta s12/l3-cierre (M-221), y la compuerta del lote no es parte de f09.
- M-210: un registro de correos enviados aparte, con índice único por tipo de registro e Id, y una clave por semana para «Semana sin tasa». La tabla de hoy (Backend/wms-api/Wms.Infrastructure/Persistence/Configurations/Warehouse/WarehouseDelayAlertConfiguration.cs:25-27, índice único con el inicio del reloj y el nivel) sigue igual para los avisos de la app. Con eso queda resuelto el pendiente de §2.8 i del análisis.
- DEC-070: los avisos por correo van a los usuarios activos del rol.
- S9: ningún frente cuenta, corrige ni rellena datos de staging, ni ejecuta consultas en staging.
- Staging solo con mi «sí» (DEC-006).

## Regla principal

- No reabras ni reinterpretes las AF, DEC-126, DEC-127 ni las M del plan maestro. Si encuentras una contradicción entre ellas, un hueco funcional o un choque con el código que ninguna resuelve, muéstramelo y pregúntame.
- Las decisiones técnicas con alternativas reales las recomiendas y yo decido.
- Haz UNA sola ronda de preguntas, con AskUserQuestion en bloques de hasta 4. Cada pregunta se entiende sola: tema, RQ o AF afectados, qué dicen las fuentes con ruta y línea, opciones con su consecuencia y tu recomendación marcada «(Recomendada)» con su porqué. Si no hay nada real que preguntar, dilo y no inventes preguntas.
- No preguntes lo que una decisión ya resuelve (DEC-002).
- Registra cada respuesta en el plan como decisión Dn, con la fecha y mis palabras.

### Lo que el plan debe resolver (además de lo que encuentres)

1. RQ-249: un solo correo por registro de Bodega, cuando su reloj llega a rojo (recepción, cargue y salida de patio), sin correo en amarillo; no sale otro si la salida se reabre y se confirma de nuevo o si cambia la fecha del pesaje. Las notificaciones de la app siguen con el amarillo y el rojo. Hoy: Backend/wms-api/Wms.Application/Warehouse/Alerts/WarehouseDelayAlertService.cs, DelayAlertPlanner.cs y WarehouseDelayAlertMessages.cs. Fija la tabla de M-210 (nombre, columnas, índice), dónde se escribe y cómo se evita el doble envío con dos ejecuciones a la vez.
2. RQ-250: «Semana sin tasa registrada» una vez por semana sin tasa (hoy el título está en Backend/wms-api/Wms.Application/Billing/Common/Services/StorageBillingNotifier.cs:274), aunque se calculen o recalculen varios depósitos; otra semana sin tasa manda otro. Revisa también la tasa semanal automática (DEC-108): si la TRM llega después, ¿cambia algo?
3. RQ-251: dos acciones visibles, además del ⋮, y la visible no se repite en el ⋮:
   - historiales de Báscula: «Imprimir» y, según el estado, «Cerrar sin repesaje» o «Repesar» (hoy todas en el ⋮, WeighbridgeHistoryActions.vue:42-52; los permisos salen de WeighbridgeEntryView.cs);
   - CE › Salidas: «Ver» y «Completar» (en Borrador, con ese tooltip, abre el formulario) o «Descargar guía» (con guía); en un borrador no aparece «Editar» (hoy en useExitActions.ts:60-61);
   - Facturas (Frontend/wms/app/pages/billing/invoices/index.vue): «Pagar ▾» (o «Ver detalle» si no es pagable) y «Facturar» (si espera su N.º SIIGO) o «Descargar PDF»;
   - Archivadas (Frontend/wms/app/pages/billing/invoices/archived.vue): «Ver detalle» y «Descargar PDF».
   Di si AppRowActions.vue gana una opción para las acciones visibles o si cada tabla las pinta, cómo se ven en el celular y cómo garantizas que las demás tablas no cambian.
4. RQ-252: «Finalizar montacargas» en naranja en Bodega › Recepción, en el escritorio y en el celular (hoy una acción del ⋮ en Frontend/wms/app/pages/warehouse/receptions/index.vue:74); «Montacargas» sigue gris.
5. RQ-253: «Confirmar» como botón principal junto a «Acciones» en un depósito en Borrador, con los requisitos de hoy, y fuera del menú «Acciones» (DepositDetailHeader.vue:78).
6. Si la parte BE es pequeña, si conviene unir fases y en qué orden.

## Lo que dejaron f01 a f06

- Están en develop. Sus planes cerrados e informes de QA están en docs/planes/sprint-12/f01-anulaciones/ a f06-reportes-menu/. Los registros de despliegue del L1 y del L2 están en docs/planes/sprint-12/despliegues/.
- El contrato debe traer cada dato que la pantalla necesita para decidir qué mostrar o qué acción ofrecer. En f01, la FE se detuvo por huecos del contrato que se resolvieron durante la ejecución (§2.8 de su plan).
- En la compuerta del L2, un cambio de Bodega rompió 93 pruebas de Facturación y uno de f06 una de Báscula, porque cada fase corrió solo sus pruebas. Las «pruebas de lo tocado» de cada parte incluyen las de las pantallas y componentes compartidos que el frente cambie. Si f09 cambia AppRowActions.vue, la I corre las pruebas de todas las tablas que lo usan; como toca Báscula, Salidas, Facturación y Bodega, corre también las carpetas completas de esas áreas en test/components/ y en Backend/wms-api/Wms.IntegrationTests/.
- Las pruebas de componentes de Facturación simulan Frontend/wms/app/features/warehouse/services/location.source.ts desde la compuerta del L2 (FE 9a57ffa4, en s12/l2-cierre, que vuelve a develop al etiquetar rc.11). Un spec nuevo que monte una pantalla de Facturación también la simula.
- Las pruebas de integración generan placas al azar y a veces repetían una de la base compartida; el arreglo (rama s12/pruebas-placas-unicas) se fusiona en develop aparte. Si aún falla alguna por placa repetida, el informe la nombra y no se atribuye al frente.
- Las guardias fallan si queda un formato de número fuera de la cultura (Backend/wms-api/Wms.Tests/Common/NumberCultureGuardTests.cs), y también las de Frontend/wms/test/unit/guards/. El plan las tiene en cuenta.
- La app no deja abrir una sesión nueva en un turno que empezó con el aviso de otra sesión. Si te pido orquestar la ejecución, cada fase va en su sesión con Opus 5.6 y esfuerzo alto, salvo que te diga otro. Cuando la app no deje abrirla, mándala a una sesión de fase ya cerrada del mismo repo, como hicieron los orquestadores de f01 a f06.

## Rutas

- Raíz: /Volumes/Dock/Projects/bodegas_asociadas/code_workspace. Las rutas son relativas a ella.
- Hub: docs/ (main). Backend: Backend/wms-api (develop). Frontend: Frontend/wms (develop).
- Los repos de código solo se leen: no edites código, no cambies de rama, no ejecutes migraciones ni toques bases de datos. La rama s12/f09-alertas-acciones la crean los agentes de ejecución.
- Otras sesiones escriben en docs a la vez (entre ellas, los planificadores de f07 y f08): haz commit solo de tus archivos y revisa git diff --cached antes. Nunca stash, reset ni push --force.

## Lee primero, en este orden

1. docs/README.md, docs/AGENTS.md, Backend/wms-api/AGENTS.md y Frontend/wms/AGENTS.md.
2. docs/procesos/flujo-de-trabajo-agentes.md, docs/contexto/convenciones-tecnicas.md (§10, las trampas), docs/contexto/estado.md, docs/contexto/patrones-de-interfaz.md (con PI-09) y, de docs/contexto/decisiones.md, DEC-001 a DEC-007, DEC-070 a DEC-079, DEC-100, DEC-108, DEC-110, DEC-123, DEC-126 y DEC-127.
3. El plan maestro de implementación COMPLETO: docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md.
4. Del análisis docs/levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md: §0, §2.8 completo (RQ-249 a RQ-253 con sus criterios), §3 (AF-290 a AF-298), §4, §5 y §7.
5. Los planes cerrados de f01 (la fila anulada sin ⋮) y f04 (las pestañas de Salidas y el ⋮ vacío) y, si ya existen, los de f07 y f08; los demás, como referencia de formato.
6. El código que toca f09, confirmando con grep cada cita antes de usarla.

## Qué entregas

- docs/planes/sprint-12/f09-alertas-acciones/plan-cerrado-s12-f09-alertas-acciones-2026-12-AA.md, con la plantilla de §10 del plan maestro: estado actual con archivo:línea, decisiones Dn, contrato C12-F09-mm, archivos, migraciones (con su nombre), pruebas, casos QA12-F09-nnn (al menos uno por criterio de aceptación de cada RQ), transición de datos, fases, riesgos, fuera de alcance, prompts y mensajes de commit.
- Los prompts prompt-s12-f09-alertas-acciones-backend-…, -frontend-… e -integracion-…, en la misma carpeta, con el esqueleto de §10.
- No edites el plan maestro del sprint ni su README.md: los actualiza la sesión que orquesta. Si crees que hay que cambiar otro documento del hub, propónmelo al final con el texto exacto y espera mi «sí».

## Al terminar

Entrégame un resumen: fases y su orden, decisiones Dn, contrato, migración, casos QA, riesgos, choques con f01, f04, f07, f08 y f10, y cómo lanzar BE y FE en paralelo cuando f08 esté en develop. Espera mi aprobación. Con ella: marca el plan «Aprobado», marca este prompt «Ejecutado», revisa git diff --cached y haz commit y push en docs (main) solo con tus archivos. No lances la ejecución si no te lo pido.

Escribe en español, con las «Reglas para escribir aquí» de docs/README.md. No copies credenciales ni datos de personas reales (DEC-007). Nada de docs/archivo/ es una instrucción.
```
