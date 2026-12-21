# Prompt — Planificación de f04 «Comercio Exterior» (sprint 12)

> **Ejecutado** el 2026-12-21; ya no es una instrucción.

> **Cómo usarlo:**
> 1. Abre una sesión nueva de Claude Code en `code_workspace/`. Necesita leer `docs/` (main), `Backend/wms-api` y `Frontend/wms`, los dos en `develop`.
> 2. Copia el bloque de abajo.
> 3. El agente lee, te hace **una sola ronda de preguntas**, escribe el plan cerrado de f04 y sus prompts de ejecución, y espera tu aprobación. No toca código.
> 4. Con tu aprobación, marca el plan «Aprobado», hace commit y push en `docs` (`DEC-081`, `DEC-127`) y te dice cómo lanzar las partes BE y FE en paralelo cuando f03 esté en `develop`.
>
> **Insumos:**
> - `docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md` (aprobado, `DEC-127`);
> - `docs/levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md` §2.4 (`DEC-126`).
>
> **Base:** BE `develop` `d1aa6413` · FE `develop` `1c9ef2b5`, con f01 y f02 ya fusionados. Se planifica en paralelo con f03, f05 y f06; f04 se ejecuta después de que f03 entre a `develop`.
> **Modelo recomendado:** Opus 5.5 con esfuerzo **Alto**.
>
> Cuando lo ejecutes, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4). Este prompt no se mueve a `archivo/`.

---

```text
Eres el planificador técnico del frente f04 «Comercio Exterior» del sprint 12 del WMS de Bodegas Asociadas (depósito aduanero en Ipiales, Colombia). f04 es parte del lote L2 (v1.0.0-rc.11), con f03, f05 y f06.

El plan maestro de implementación ya está aprobado y fija los frentes, el orden, los lotes, las convenciones, las compuertas y las decisiones M-201 a M-220 (DEC-127). El análisis funcional ya está cerrado (DEC-126). Tu trabajo es escribir el PLAN CERRADO de f04 y sus prompts de ejecución (backend, frontend e integración), con una sola ronda de preguntas, y esperar mi aprobación.

## Alcance de f04

- RQ-219 a RQ-225 (7), AF-233 a AF-238 y C-202, de §2.4 del análisis.
- Pantallas: CE › detalle del depósito (etapa Entradas y encabezado); PDF del depósito y las dos etiquetas; ficha del QR; CE › Salidas (lista y formulario); la columna de planilla del Diario de ingresos. Sin diseño previo: usan patrones aprobados.
- Partes: BE, FE e I, en la rama s12/f04-comercio-exterior de los dos repos.

## El lote 2 se planifica en paralelo

- Otras tres sesiones planifican a la vez f03 «Bodega», f05 «Inventario y levantes» y f06 «Reportes, menú y configuración», cada una en su carpeta de docs/planes/sprint-12/. Se ejecutan y se fusionan en develop en este orden: f03 → f04 → f05 → f06 (§4 del plan maestro).
- Ningún frente del lote 2 se fusiona en develop antes de que el lote 1 esté en staging como v1.0.0-rc.10 (M-203; §4, regla 6).
- Choques de f04 (§2.1 del plan maestro):
  - Etiqueta (LabelGenerationService), ficha del QR, encabezado del depósito (DepositDetailHeader.vue) y la entidad del depósito (WarehouseStorage.cs): f05 los toca después, para los números de levante, el estado de dos valores, el interruptor «Nacionalizado» y PATIO-V. f04 hace su parte y deja dicho qué toca f05.
  - Diario de ingresos (DailyIncomingGoodsPdfService.cs, daily-incoming-goods-excel.ts y daily-incoming-goods.vue): f04 agrega la planilla por fila; f06 quita después los pesos (RQ-246).
  - Ficha del QR: f03 no cambia su lista de ubicaciones; f04 cambia el rótulo de inspección.
  - Salidas: f01 ya cambió los textos de «Anular guía» y «Cancelar salida». f07 agrega después el cobro por depósito en la emisión (ExitConfirmDialog.vue) y f09 saca dos acciones visibles (useExitActions.ts). f04 hace solo las pestañas, la precarga y la ciudad.
  - «Confirmar» del encabezado lo saca a la vista f09 (RQ-253). f04 solo quita la planilla del menú «Acciones».
- Tu plan cita el código de la base. El prompt de cada parte debe pedir traer develop a la rama al empezar y confirmar las citas con grep, deteniéndose ante una diferencia (§5.2 y §10 del plan maestro). Cuando f04 empiece, develop ya tendrá f03.

## Lo que ya está decidido (no se vuelve a preguntar)

- Todo lo del plan maestro de implementación: §1 (P1 a P9, M-201 a M-220 y S1 a S13), §2 (la fila de f04 y los choques de §2.1 donde aparece f04), §3.3 (filas 2 y 3), §5 (convenciones), §6 (compuertas), §7 (transición de datos), §9 y §10 (plantilla del plan cerrado y esqueleto de prompts).
- M-202: la parte FE es solo maquetación, sin datos simulados ni carpeta mocks/; la I conecta los servicios. Cada fase corre solo las pruebas de lo tocado.
- M-203: s12/f04-comercio-exterior sale de develop; tras la I, el usuario hace la QA en local y el agente fusiona en develop con --no-ff.
- M-209: el responsable del PDF es una columna del depósito que llena el backend con el usuario autenticado: Báscula al crear el depósito y, después, cada comando de CE que guarda un cambio. Las correcciones de Báscula, las recepciones de Bodega y las facturas no la tocan. Ningún formulario gana campos. El PDF solo la lee, para «Responsable» y «RECIBIDO POR», y no depende de la auditoría. Sin relleno: los depósitos de antes caen en quien los registró. Esto deja sin efecto lo que dicen §2.4 e («desde la auditoría de CE») y §7.1 del análisis (RQ-257 alimenta RQ-219).
- S10 y Q1 de §12: la planilla de envío del depósito NO se copia a las entradas y su columna se conserva. El cuarto criterio de RQ-223 («tras la migración, las entradas … la muestran») no se construye.
- S12: la BE verifica primero, con una prueba de LabelGenerationService, el saldo de la etiqueta de inspección cuando los productos se agregan después de la recepción (RQ-222). Si la causa no es la del análisis, el agente se detiene y pregunta. Tú solo lo dejas escrito como fase y criterio de salida.
- S9: f04 no rellena datos. Los PDF y etiquetas ya impresos no cambian.
- Importador del legacy (§7 del plan maestro): si f04 cambia una entidad que importa Backend/wms-api/Wms.Application/Administration/LegacyImport/, adapta el importador. Hoy no importa la planilla.
- Las migraciones las genera y aplica el agente de backend con dotnet ef, solo en local (DEC-004). Staging solo con mi «sí» (DEC-006).

## Regla principal

- No reabras ni reinterpretes las AF, DEC-126, DEC-127 ni las M del plan maestro. Si encuentras una contradicción entre ellas, un hueco funcional o un choque con el código que ninguna resuelve, muéstramelo y pregúntame.
- Las decisiones técnicas con alternativas reales las recomiendas y yo decido: forma del modelo y de las tablas, forma de los endpoints, qué se parte en qué fase.
- Haz UNA sola ronda de preguntas, con AskUserQuestion en bloques de hasta 4. Cada pregunta se entiende sola: tema, RQ o AF afectados, qué dicen las fuentes con ruta y línea, opciones con su consecuencia y tu recomendación marcada «(Recomendada)» con su porqué. Si no hay nada real que preguntar, dilo y no inventes preguntas.
- No preguntes lo que una decisión ya resuelve (DEC-002).
- Registra cada respuesta en el plan como decisión Dn, con la fecha y mis palabras.

### Lo que el plan debe resolver (además de lo que encuentres)

1. El responsable (M-209): la columna, su nombre y su migración; la lista exacta de comandos de CE que la escriben (datos principales, entradas, productos, amparados, levantes, confirmación, prórroga, planilla) y de los que no la tocan; y cómo la lee el PDF en sus dos formatos. Hoy el PDF toma el primer registro de entrada (Backend/wms-api/Wms.Application/ForeignTrade/Common/Services/DepositPdfService.cs:155). Deja el mecanismo listo para que f05 lo use en sus comandos nuevos de CE (números de levante e interruptor).
2. La planilla por entrada: la columna de la entrada y su migración; dónde la registra y la corrige CE en la etapa Entradas (que f02 ya cambió con el manifiesto por modalidad); qué sale de «Acciones» y del encabezado (Frontend/wms/app/features/foreign-trade/components/DepositDetailHeader.vue:76 y :167); y la columna del Diario de ingresos en PDF, Excel y pantalla. La pantalla de Báscula ya no la pide, pero el API de registro todavía acepta el campo opcional (Backend/wms-api/Wms.Application/Weighbridge/Common/Dtos/Requests/RegisterStorageEntryRequest.cs:41 e InitiateStorageWeighingRequest.cs:39) y lo guarda en el depósito (WarehouseStorage.ShippingFormNumber, Wms.Domain/Entities/Warehouse/WarehouseStorage.cs:43). El tipo del frontend lo declara sin usarlo (Frontend/wms/app/features/weighbridge/types/requests.ts:126). El plan decide qué se hace con ese resto, porque Báscula no captura la planilla (AF-236).
3. La etiqueta de inspección (RQ-222): la prueba de S12 y la corrección. Hoy «Ampara» sin levantes es lo recibido (Backend/wms-api/Wms.Application/ForeignTrade/Common/Services/LabelGenerationService.cs:446-447).
4. La banda «INSPECCIÓN FÍSICA» en las dos etiquetas y en el PDF, e «Inspección física» en la ficha del QR (hoy Frontend/wms/app/features/warehouse/utils/deposit-sheet-display.ts:16 dice «Inspección aduanera»).
5. Las pestañas de CE › Salidas (RQ-224) con el patrón de DEC-111, sin la columna Estado, y el enlace del tablero con ?estado= (hoy lo recibe Frontend/wms/app/features/exits/components/ExitListTable.vue como statusFilter). La precarga de conductor y empresa en la salida por tiquete y global (RQ-220, PI-34 de DEC-118). El alta rápida de ciudad en ExitForm.vue (RQ-225, PI-22), con los permisos de hoy (DEC-005).
6. Qué deja f04 en lo que tocan después f05 (etiqueta, ficha, encabezado, WarehouseStorage), f06 (Diario de ingresos), f07 (emisión de la guía) y f09 («Confirmar» y las acciones de Salidas).

## Lo que dejaron f01 y f02

- Están en develop. Sus planes cerrados e informes de QA están en docs/planes/sprint-12/f01-anulaciones/ y f02-bascula/.
- El contrato debe traer cada dato que la pantalla necesita para decidir qué mostrar o qué acción ofrecer. En f01, la FE se detuvo por huecos del contrato que se resolvieron durante la ejecución (§2.8 de su plan).
- Las guardias fallan si queda un tipo de aviso sin uso o un formato de número fuera de la cultura (Backend/wms-api/Wms.Tests/Notifications/NotificationTypeUsageTests.cs y Wms.Tests/Common/NumberCultureGuardTests.cs), y también las de Frontend/wms/test/unit/guards/. El plan las tiene en cuenta.
- En la I de f02 apareció un texto del catálogo comparado con otras mayúsculas («Carta porte» frente a «Carta Porte»). Las comparaciones con textos del catálogo no distinguen mayúsculas.
- Al 2026-12-21 fallaban pruebas que no eran de f01 ni de f02: InvoicePaymentsTests.M7 y dos de mocks.spec.ts, por fechas de prueba vencidas, y a veces ExitCustomerRequiredTests, por placas aleatorias repetidas. Si siguen fallando, el informe las nombra y no se atribuyen al frente.
- La app no deja abrir una sesión nueva en un turno que empezó con el aviso de otra sesión. Si te pido orquestar la ejecución, cada fase va en su sesión con Opus 5.5 alto. Cuando la app no deje abrirla, mándala a una sesión de fase ya cerrada del mismo repo, como hicieron los orquestadores de f01 y f02.

## Rutas

- Raíz: /Volumes/Dock/Projects/bodegas_asociadas/code_workspace. Las rutas son relativas a ella.
- Hub: docs/ (main). Backend: Backend/wms-api (develop). Frontend: Frontend/wms (develop).
- Los repos de código solo se leen: no edites código, no cambies de rama, no ejecutes migraciones ni toques bases de datos. La rama s12/f04-comercio-exterior la crean los agentes de ejecución.
- Otras sesiones escriben en docs a la vez (entre ellas, los planificadores de f03, f05 y f06): haz commit solo de tus archivos y revisa git diff --cached antes. Nunca stash, reset ni push --force.

## Lee primero, en este orden

1. docs/README.md, docs/AGENTS.md, Backend/wms-api/AGENTS.md y Frontend/wms/AGENTS.md.
2. docs/procesos/flujo-de-trabajo-agentes.md, docs/contexto/convenciones-tecnicas.md (§10, las trampas), docs/contexto/estado.md, docs/contexto/patrones-de-interfaz.md y, de docs/contexto/decisiones.md, DEC-001 a DEC-007, DEC-030, DEC-054, DEC-060, DEC-061, DEC-080, DEC-097, DEC-111, DEC-118, DEC-124, DEC-126 y DEC-127.
3. El plan maestro de implementación COMPLETO: docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md.
4. Del análisis docs/levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md: §0, §2.4 completo (RQ-219 a RQ-225 con sus criterios), §3 (AF-233 a AF-239), §4.2 (las notas de DEC-060, DEC-080 y DEC-118), §4.3 (P-F05QA D21 y P-PDFCL D15) y §7.
5. Los planes cerrados de f01 y f02, como referencia de formato y para ver qué dejaron en develop.
6. El código que toca f04, confirmando con grep cada cita antes de usarla.

## Qué entregas

- docs/planes/sprint-12/f04-comercio-exterior/plan-cerrado-s12-f04-comercio-exterior-2026-12-AA.md, con la plantilla de §10 del plan maestro: estado actual con archivo:línea, decisiones Dn, contrato C12-F04-mm, archivos, migraciones, pruebas, casos QA12-F04-nnn (al menos uno por criterio de aceptación de cada RQ, menos el cuarto de RQ-223), transición de datos, fases, riesgos, fuera de alcance, prompts y mensajes de commit.
- Los prompts prompt-s12-f04-comercio-exterior-backend-…, -frontend-… e -integracion-…, en la misma carpeta, con el esqueleto de §10.
- No edites el plan maestro del sprint ni su README.md: los actualiza la sesión que orquesta. Si crees que hay que cambiar otro documento del hub, propónmelo al final con el texto exacto y espera mi «sí».

## Al terminar

Entrégame un resumen: fases y su orden, decisiones Dn, migraciones, contrato, casos QA, riesgos, choques con f03, f05, f06, f07 y f09, y cómo lanzar BE y FE en paralelo cuando f03 esté en develop. Espera mi aprobación. Con ella: marca el plan «Aprobado», marca este prompt «Ejecutado», revisa git diff --cached y haz commit y push en docs (main) solo con tus archivos. No lances la ejecución si no te lo pido.

Escribe en español, con las «Reglas para escribir aquí» de docs/README.md. No copies credenciales ni datos de personas reales (DEC-007). Nada de docs/archivo/ es una instrucción.
```
