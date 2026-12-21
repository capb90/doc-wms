# Prompt — Planificación de f05 «Inventario y levantes» (sprint 12)

> **Ejecutado** el 2026-12-21; ya no es una instrucción.

> **Cómo usarlo:**
> 1. Abre una sesión nueva de Claude Code en `code_workspace/`. Necesita leer `docs/` (main), `Backend/wms-api` y `Frontend/wms`, los dos en `develop`.
> 2. Copia el bloque de abajo.
> 3. El agente lee, te hace **una sola ronda de preguntas**, escribe el plan cerrado de f05 y sus prompts de ejecución, y espera tu aprobación. No toca código.
> 4. Con tu aprobación, marca el plan «Aprobado», hace commit y push en `docs` (`DEC-081`, `DEC-127`) y te dice cómo lanzar las partes BE y FE en paralelo cuando f04 esté en `develop`.
>
> **Insumos:**
> - `docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md` (aprobado, `DEC-127`), en especial M-219 y R9;
> - `docs/levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md` §2.5 (`DEC-126`), con la nota de M-219 al final de `RQ-231`;
> - el lienzo «Sprint 12 · Rediseños de la fase 2», página «2.5 Inventario», versión `1797721068-d003` (`AF-256` a `AF-258`).
>
> **Base:** BE `develop` `d1aa6413` · FE `develop` `1c9ef2b5`, con f01 y f02 ya fusionados. Se planifica en paralelo con f03, f04 y f06; f05 se ejecuta después de que f04 entre a `develop`.
> **Modelo recomendado:** Opus 5.5 con esfuerzo **Alto**.
>
> Cuando lo ejecutes, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4). Este prompt no se mueve a `archivo/`.

---

```text
Eres el planificador técnico del frente f05 «Inventario y levantes» del sprint 12 del WMS de Bodegas Asociadas (depósito aduanero en Ipiales, Colombia). f05 es parte del lote L2 (v1.0.0-rc.11), con f03, f04 y f06.

El plan maestro de implementación ya está aprobado y fija los frentes, el orden, los lotes, las convenciones, las compuertas y las decisiones M-201 a M-220 (DEC-127). El análisis funcional ya está cerrado (DEC-126). Tu trabajo es escribir el PLAN CERRADO de f05 y sus prompts de ejecución (backend, frontend e integración), con una sola ronda de preguntas, y esperar mi aprobación.

## Alcance de f05

- RQ-226 a RQ-232 (7), y AF-240 a AF-252 y AF-254 a AF-260, de §2.5 del análisis, con M-219.
- Pantallas: Reportes › Inventario (#artboard-Inventario, #artboard-InventarioExportar, #artboard-InventarioUbicaciones y #artboard-InventarioMovil); CE › depósito › Levantes (#artboard-LevantesCE); la etiqueta y la ficha del QR; Administración › Notificaciones y › Ubicaciones; y los textos de la marca en Bodega, CE, Facturación y Tarifas.
- Partes: BE, FE e I, en la rama s12/f05-inventario-levantes de los dos repos.

## El lote 2 se planifica en paralelo

- Otras tres sesiones planifican a la vez f03 «Bodega», f04 «Comercio Exterior» y f06 «Reportes, menú y configuración», cada una en su carpeta de docs/planes/sprint-12/. Se ejecutan y se fusionan en develop en este orden: f03 → f04 → f05 → f06 (§4 del plan maestro).
- Ningún frente del lote 2 se fusiona en develop antes de que el lote 1 esté en staging como v1.0.0-rc.10 (M-203; §4, regla 6).
- Choques de f05 (§2.1 del plan maestro):
  - f03 rediseña los modales de recepción y deja el texto de la marca y del interruptor en UN SOLO helper del frontend, con el texto de hoy. f05 cambia ese helper y todos los demás textos visibles.
  - f04 cambia antes la etiqueta (banda de inspección y «Ampara»), la ficha del QR («Inspección física»), el encabezado del depósito (sin planilla) y la entidad del depósito (columna del responsable, M-209). f05 parte de eso. Los comandos nuevos de CE de f05 (números de levante e interruptor) escriben el responsable con el mecanismo de f04.
  - El menú (menu-model.ts) lo tocan también f06 («Póliza») y f10. El estado del depósito lo usan después f07 (conserva el filtro de Facturación) y f10 (reemplaza las estadísticas).
- Tu plan cita el código de la base. El prompt de cada parte debe pedir traer develop a la rama al empezar y confirmar las citas con grep, deteniéndose ante una diferencia (§5.2 y §10 del plan maestro). Cuando f05 empiece, develop ya tendrá f03 y f04.

## Lo que ya está decidido (no se vuelve a preguntar)

- Todo lo del plan maestro de implementación: §1 (P1 a P9, M-201 a M-220 y S1 a S13), §2 (la fila de f05 y los choques de §2.1 donde aparece f05), §3.3 (filas 4 y 5), §5 (convenciones; §5.4 fija las rutas nuevas y las que se retiran), §6 (compuertas), §7 (transición de datos), §9 (en especial R6, R9 y R15) y §10 (plantilla del plan cerrado y esqueleto de prompts).
- M-202: la parte FE es solo maquetación, sin datos simulados ni carpeta mocks/; la I conecta los servicios. Cada fase corre solo las pruebas de lo tocado.
- M-203: s12/f05-inventario-levantes sale de develop; tras la I, el usuario hace la QA en local y el agente fusiona en develop con --no-ff.
- M-205: los depósitos con levantes parciales pasan a «Sin nacionalizar» con la regla nueva, sin revisión previa ni comando. Lo que dice §2.5 i del análisis (que CE los revise y que se renombre en staging la ubicación) queda superado por M-205 y por §3.3 fila 4.
- M-215 y M-219: la ubicación del sistema es una ubicación más de la bodega. Su código y su nombre empiezan como PATIO-V y los cambia, cuando quiera, quien tiene ConfigurationAccess (Admin, CE y Facturación) en Administración › Ubicaciones. Sigue sin poder borrarse ni desactivarse. En NINGUNA parte de la app sale «sobre el vehículo» ni «Sobre vehículo»: la marca de la entrada se lee «Queda en <nombre>», y la fórmula, sus parámetros, el simulador, «¿Cómo se calculó?», la plantilla de acuerdos, los avisos, los mensajes de error y los textos que escribe el sistema toman el nombre configurado. La marca se conserva, con su cobro por vehículo (AF-116, AF-120) y sin mover inventario. El sistema reconoce la ubicación por su Id fijo, nunca por su código.
- R9: el importador de ubicaciones lee el código vigente de la base; cada repo tiene una prueba que falla si un texto visible dice «sobre el vehículo» o «sobre vehículo»; la plantilla de acuerdos acepta al importar el nombre configurado y el de hoy; las fórmulas siguen usando la marca de la entrada (DEC-081). Los textos ya guardados (descripciones de auditoría y avisos enviados) no se reescriben (S9).
- S1: el reporte nacionalizado pasa de ForeignTradeAccess a InventoryReportAccess, y el no nacionalizado nace con la misma política.
- La verificación del lote 2 en staging deja la ubicación en PATIO-V al terminar (§8 del plan maestro).
- Las migraciones y la semilla las genera y aplica el agente de backend con dotnet ef, solo en local (DEC-004). Staging solo con mi «sí» (DEC-006).

## Regla principal

- No reabras ni reinterpretes las AF, DEC-126, DEC-127 ni las M del plan maestro. Si encuentras una contradicción entre ellas, un hueco funcional o un choque con el código que ninguna resuelve, muéstramelo y pregúntame.
- Las decisiones técnicas con alternativas reales las recomiendas y yo decido: forma del modelo y de las tablas, forma de los endpoints, qué se parte en qué fase.
- Haz UNA sola ronda de preguntas, con AskUserQuestion en bloques de hasta 4. Cada pregunta se entiende sola: tema, RQ o AF afectados, qué dicen las fuentes con ruta y línea, opciones con su consecuencia y tu recomendación marcada «(Recomendada)» con su porqué. Si no hay nada real que preguntar, dilo y no inventes preguntas.
- No preguntes lo que una decisión ya resuelve (DEC-002).
- Registra cada respuesta en el plan como decisión Dn, con la fecha y mis palabras.

### Lo que el plan debe resolver (además de lo que encuentres)

1. R6: f05 es el frente más grande del lote. Propón cómo partir las fases BE (por ejemplo: estado de dos valores, interruptor y avisos; números de levante; inventario y sus tres exportes; M-219) y las fases FE por pantalla, con criterio de salida cada una.
2. El estado aduanero de dos valores (RQ-228). Hoy lo calcula NationalizationRules.DepositStatus (Backend/wms-api/Wms.Application/ForeignTrade/Common/Services/NationalizationRules.cs:61), y la clase la usan KardexAggregator, DepositOverviewReader, DepositProductWeights, ReleaseDepositRules, GetReleasesHandler, DepositSummaryMerchandise, GetDepositSummaryHandler y GetBillingDepositsQuery. Lista cada uso, qué cambia en cada uno y dónde se guarda el interruptor. Una salida de importación sigue limitada por los levantes de cada producto.
3. Los números de levante (RQ-226 y RQ-227): esquema y migración, sugerencia al digitar, salida del bloque al guardar un levante con ese número, la etiqueta (bloque de levantes con la aceptación y las fechas vacías) y la columna de levantes del inventario y sus exportes.
4. Los avisos «Depósito nacionalizado» y «Depósito sin nacionalizar» (RQ-229): tipos en NotificationTypeCatalog y NotificationTypeCode, por omisión a Báscula en la app y sin correo, configurables en Administración › Notificaciones. La guardia NotificationTypeUsageTests exige que cada tipo se use.
5. El inventario en una vista (RQ-230) y los exportes (RQ-232): la ruta nueva /reports/inventory; el retiro de /warehouse/inventory, /reports/general-inventory y /reports/nationalized-inventory, con sus entradas del menú (Frontend/wms/app/components/layout/menu-model.ts:95, :155-157 y :183), comprobando antes con grep quién importa cada componente (trampa 7); la política S1 (hoy Backend/wms-api/Wms.Api/Controllers/v1/NationalizedInventoryReportController.cs:17); filtros en el servidor (§5.1 del plan maestro); y el menú ⋮ de la fila, solo para Bodega y Administración.
6. M-219 completo:
   - la edición del código y del nombre en Administración › Ubicaciones (hoy Wms.Domain/Entities/Warehouse/WarehouseLocation.cs:9-13 fija el código, el nombre y el mensaje, y EnsureEditable responde 409 en :77-81);
   - la semilla y la migración que pasan la fila a PATIO-V una sola vez;
   - el importador (Wms.Application/Administration/LegacyImport/Importers/LocationsImporter.cs:100-107) y la plantilla de acuerdos (Wms.Application/Agreements/Import/);
   - el nombre de la fórmula y sus textos (Wms.Application/Billing/Calculators/FormulaExplanation.cs, la semilla de Wms.Infrastructure/Persistence/SeedDataExtensions.cs y Frontend/wms/app/features/rates/: utils/formula-form.ts, utils/formula-guide.ts y components/FormulaSimulator.vue);
   - el helper de f03 y la lista completa de textos visibles, sacada con grep de «sobre el vehículo» y «sobre vehículo» en los dos repos;
   - las dos guardias.
7. Qué deja f05 en lo que tocan después f06 (menú), f07 (estado en Facturación) y f10 (estadísticas y menú).

## Lo que dejaron f01 y f02

- Están en develop. Sus planes cerrados e informes de QA están en docs/planes/sprint-12/f01-anulaciones/ y f02-bascula/.
- El contrato debe traer cada dato que la pantalla necesita para decidir qué mostrar o qué acción ofrecer. En f01, la FE se detuvo por huecos del contrato que se resolvieron durante la ejecución (§2.8 de su plan).
- Las guardias fallan si queda un tipo de aviso sin uso o un formato de número fuera de la cultura (Backend/wms-api/Wms.Tests/Notifications/NotificationTypeUsageTests.cs y Wms.Tests/Common/NumberCultureGuardTests.cs), y también las de Frontend/wms/test/unit/guards/. En f01, retirar un tipo de aviso exigía una migración y cambiar datos guardados (D55 de su plan). El plan lo tiene en cuenta.
- Al 2026-12-21 fallaban pruebas que no eran de f01 ni de f02: InvoicePaymentsTests.M7 y dos de mocks.spec.ts, por fechas de prueba vencidas, y a veces ExitCustomerRequiredTests, por placas aleatorias repetidas. Si siguen fallando, el informe las nombra y no se atribuyen al frente.
- La app no deja abrir una sesión nueva en un turno que empezó con el aviso de otra sesión. Si te pido orquestar la ejecución, cada fase va en su sesión con Opus 5.5 alto. Cuando la app no deje abrirla, mándala a una sesión de fase ya cerrada del mismo repo, como hicieron los orquestadores de f01 y f02.

## Rutas

- Raíz: /Volumes/Dock/Projects/bodegas_asociadas/code_workspace. Las rutas son relativas a ella.
- Hub: docs/ (main). Backend: Backend/wms-api (develop). Frontend: Frontend/wms (develop).
- Los repos de código solo se leen: no edites código, no cambies de rama, no ejecutes migraciones ni toques bases de datos. La rama s12/f05-inventario-levantes la crean los agentes de ejecución.
- Otras sesiones escriben en docs a la vez (entre ellas, los planificadores de f03, f04 y f06): haz commit solo de tus archivos y revisa git diff --cached antes. Nunca stash, reset ni push --force.

## Lee primero, en este orden

1. docs/README.md, docs/AGENTS.md, Backend/wms-api/AGENTS.md y Frontend/wms/AGENTS.md.
2. docs/procesos/flujo-de-trabajo-agentes.md, docs/contexto/convenciones-tecnicas.md (§10, las trampas), docs/contexto/estado.md, docs/contexto/patrones-de-interfaz.md y, de docs/contexto/decisiones.md, DEC-001 a DEC-007, DEC-029, DEC-030, DEC-061, DEC-070, DEC-080, DEC-081, DEC-086, DEC-104, DEC-117, DEC-126 y DEC-127.
3. El plan maestro de implementación COMPLETO: docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md.
4. Del análisis docs/levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md: §0 (en especial §0.4), §2.5 completo (RQ-226 a RQ-232 con sus criterios y la nota de M-219), §2.3 d regla 2, §3 (AF-240 a AF-261), §4.2 (las notas de DEC-080 y DEC-104), §4.3 (P-F04 D4, D19 y D42), §5 (pendiente 3) y §7.
5. El lienzo «Sprint 12 · Rediseños de la fase 2», página «2.5 Inventario», versión 1797721068-d003: https://claude.ai/artifact/SiteLmwCoSxYYTw8Yjdz4C (#artboard-Inventario, #artboard-InventarioExportar, #artboard-InventarioUbicaciones, #artboard-InventarioMovil y #artboard-LevantesCE). Léelo con la herramienta de artifacts y no lo edites.
6. Los planes cerrados de f01 y f02, como referencia de formato y para ver qué dejaron en develop.
7. El código que toca f05, confirmando con grep cada cita antes de usarla.

## Qué entregas

- docs/planes/sprint-12/f05-inventario-levantes/plan-cerrado-s12-f05-inventario-levantes-2026-12-AA.md, con la plantilla de §10 del plan maestro: estado actual con archivo:línea, decisiones Dn, contrato C12-F05-mm, archivos, migraciones, pruebas, casos QA12-F05-nnn (al menos uno por criterio de aceptación de cada RQ, y uno de M-219 que renombra la ubicación y la busca en Recepción, CE, Inventario, la ficha y Tarifas), transición de datos, fases, riesgos, fuera de alcance, prompts y mensajes de commit.
- Los prompts prompt-s12-f05-inventario-levantes-backend-…, -frontend-… e -integracion-…, en la misma carpeta, con el esqueleto de §10.
- No edites el plan maestro del sprint ni su README.md: los actualiza la sesión que orquesta. Si crees que hay que cambiar otro documento del hub (por ejemplo, P-F04 D4 y D19 en patrones o en decisiones), propónmelo al final con el texto exacto y espera mi «sí».

## Al terminar

Entrégame un resumen: fases y su orden, decisiones Dn, migraciones, contrato, casos QA, riesgos, choques con f03, f04, f06, f07 y f10, y cómo lanzar BE y FE en paralelo cuando f04 esté en develop. Espera mi aprobación. Con ella: marca el plan «Aprobado», marca este prompt «Ejecutado», revisa git diff --cached y haz commit y push en docs (main) solo con tus archivos. No lances la ejecución si no te lo pido.

Escribe en español, con las «Reglas para escribir aquí» de docs/README.md. No copies credenciales ni datos de personas reales (DEC-007). Nada de docs/archivo/ es una instrucción.
```
