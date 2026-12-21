# Prompt — Planificación de f03 «Bodega» (sprint 12)

> **Ejecutado** el 2026-12-21; ya no es una instrucción.

> **Cómo usarlo:**
> 1. Abre una sesión nueva de Claude Code en `code_workspace/`. Necesita leer `docs/` (main), `Backend/wms-api` y `Frontend/wms`, los dos en `develop`.
> 2. Copia el bloque de abajo.
> 3. El agente lee, te hace **una sola ronda de preguntas**, escribe el plan cerrado de f03 y sus prompts de ejecución, y espera tu aprobación. No toca código.
> 4. Con tu aprobación, marca el plan «Aprobado», hace commit y push en `docs` (`DEC-081`, `DEC-127`) y te dice cómo lanzar las partes BE y FE en paralelo.
>
> **Insumos:**
> - `docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md` (aprobado, `DEC-127`);
> - `docs/levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md` §2.3 (`DEC-126`);
> - el lienzo «Sprint 12 · Rediseños de la fase 2», página «2.3 Bodega» (`AF-228`).
>
> **Base:** BE `develop` `d1aa6413` · FE `develop` `1c9ef2b5`, con f01 y f02 ya fusionados. Se planifica en paralelo con f04, f05 y f06; f03 es el primero del lote 2 en ejecutarse.
> **Modelo recomendado:** Opus 5.5 con esfuerzo **Alto**.
>
> Cuando lo ejecutes, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4). Este prompt no se mueve a `archivo/`.

---

```text
Eres el planificador técnico del frente f03 «Bodega» del sprint 12 del WMS de Bodegas Asociadas (depósito aduanero en Ipiales, Colombia). f03 abre el lote L2 (v1.0.0-rc.11), con f04, f05 y f06.

El plan maestro de implementación ya está aprobado y fija los frentes, el orden, los lotes, las convenciones, las compuertas y las decisiones M-201 a M-220 (DEC-127). El análisis funcional ya está cerrado (DEC-126). Tu trabajo es escribir el PLAN CERRADO de f03 y sus prompts de ejecución (backend, frontend e integración), con una sola ronda de preguntas, y esperar mi aprobación.

## Alcance de f03

- RQ-215 a RQ-218 (4), y AF-221 a AF-231 y AF-253, de §2.3 del análisis.
- Pantallas: Recepción física (#artboard-Main y #artboard-RecepcionUnidades), Ejecutar salida (#artboard-Salida), Bodega › Recepción › Historial, recepción directa (sin pesaje), detalle de la salida, ficha del QR y trazabilidad.
- Partes: BE, FE e I, en la rama s12/f03-bodega de los dos repos.

## El lote 2 se planifica en paralelo

- Otras tres sesiones planifican a la vez f04 «Comercio Exterior», f05 «Inventario y levantes» y f06 «Reportes, menú y configuración», cada una en su carpeta de docs/planes/sprint-12/. Se ejecutan y se fusionan en develop en este orden: f03 → f04 → f05 → f06 (§4 del plan maestro).
- Ningún frente del lote 2 se fusiona en develop antes de que el lote 1 esté en staging como v1.0.0-rc.10 (M-203; §4, regla 6). f03 puede trabajar antes en su rama.
- Choques de f03 (§2.1 del plan maestro):
  - f05 hace configurable el nombre de la ubicación del sistema y cambia todos los textos de la marca (M-219). f03 escribe el texto de la marca y del interruptor de los modales en UN SOLO helper del frontend, con el texto de hoy, para que f05 lo cambie en un solo lugar.
  - La ficha del QR la tocan también f04 («Inspección física») y f05 (el estado y el nombre). f03 no cambia su lista de ubicaciones.
  - f09 pone «Finalizar montacargas» en naranja en Bodega › Recepción (RQ-252). f03 no lo planifica.
- Tu plan cita el código de la base. El prompt de cada parte debe pedir traer develop a la rama al empezar y confirmar las citas con grep, deteniéndose ante una diferencia (§5.2 y §10 del plan maestro).

## Lo que ya está decidido (no se vuelve a preguntar)

- Todo lo del plan maestro de implementación: §1 (P1 a P9, M-201 a M-220 y S1 a S13), §2 (la fila de f03 y los choques de §2.1 donde aparece f03), §5 (convenciones), §6 (compuertas), §7 (transición de datos), §9 (en especial R6 y R9) y §10 (plantilla del plan cerrado y esqueleto de prompts).
- M-202: la parte FE es solo maquetación, sin datos simulados ni carpeta mocks/; la I conecta los servicios. Cada fase corre solo las pruebas de lo tocado.
- M-203: s12/f03-bodega sale de develop; tras la I, el usuario hace la QA en local y el agente fusiona en develop con --no-ff.
- M-216: la DIAN no exige la firma del conductor; RQ-215 queda como está.
- M-215 y M-219: f05 hace configurable el nombre de la ubicación del sistema, que empieza como PATIO-V. Mientras tanto, la marca sigue visible donde lo dice RQ-216 (detalle de la recepción, CE, Facturación y «¿Cómo se calculó?»), con el texto de hoy, y la fila del historial va sin la etiqueta.
- S9: f03 no rellena datos; las recepciones y salidas ya firmadas siguen igual.
- Las migraciones, si hicieran falta, las genera y aplica el agente de backend con dotnet ef, solo en local (DEC-004). Staging solo con mi «sí» (DEC-006).

## Regla principal

- No reabras ni reinterpretes las AF, DEC-126, DEC-127 ni las M del plan maestro. Si encuentras una contradicción entre ellas, un hueco funcional o un choque con el código que ninguna resuelve, muéstramelo y pregúntame.
- Las decisiones técnicas con alternativas reales las recomiendas y yo decido.
- Haz UNA sola ronda de preguntas, con AskUserQuestion en bloques de hasta 4. Cada pregunta se entiende sola: tema, RQ o AF afectados, qué dicen las fuentes con ruta y línea, opciones con su consecuencia y tu recomendación marcada «(Recomendada)» con su porqué. Si no hay nada real que preguntar, dilo y no inventes preguntas.
- No preguntes lo que una decisión ya resuelve (DEC-002).
- Registra cada respuesta en el plan como decisión Dn, con la fecha y mis palabras.

### Lo que el plan debe resolver (además de lo que encuentres)

1. La firma opcional en el backend. Hoy Ejecutar salida responde «La firma del conductor es obligatoria.» (Backend/wms-api/Wms.Application/Exits/Commands/RegisterExitLoadingCommand.cs:57); revisa también la recepción física y la directa. Las columnas de firma ya admiten vacío (Wms.Domain/Entities/Warehouse/ReceptionLog.cs:14 y GoodsExit.cs:47): confirma si f03 necesita migración, como pide §7 del plan maestro.
2. «Sin firma» en el detalle de la recepción (aunque haya fotos), en el detalle de la salida y en la trazabilidad (también sin fotos): de dónde sale el dato y qué devuelve el contrato.
3. Cómo partir la FE por pantalla (R6): Recepción física con y sin unidades de carga (Frontend/wms/app/features/warehouse/components/ReceptionDialog.vue y ReceptionProductRows.vue), Ejecutar salida (Frontend/wms/app/features/exits/components/ExitLoadingDialog.vue) y lo demás (historial, detalles, recepción directa y trazabilidad). Cada fase con su criterio de salida.
4. El helper único de la marca (choque con f05) y la fila del historial sin la etiqueta (Frontend/wms/app/pages/warehouse/receptions/history.vue:149, que ya tiene el estado «Anulada» de f01).
5. Las validaciones que no cambian (§2.3 d, regla 8) y el pie de AF-229: la acción queda habilitada, nombra lo que falta y marca el campo; Ejecutar salida se deshabilita solo sin guía vigente. La ubicación con la marca ya la resuelve Backend/wms-api/Wms.Application/Warehouse/Commands/Reception/ReceptionRules.cs:35-44.
6. Cómo compara la I cada modal con el diseño aprobado, a 1440 y a 375 px.

## Lo que dejaron f01 y f02

- Están en develop. Sus planes cerrados e informes de QA están en docs/planes/sprint-12/f01-anulaciones/ y f02-bascula/.
- El contrato debe traer cada dato que la pantalla necesita para decidir qué mostrar o qué acción ofrecer. En f01, la FE se detuvo por huecos del contrato que se resolvieron durante la ejecución (§2.8 de su plan).
- Las guardias fallan si queda un tipo de aviso sin uso o un formato de número fuera de la cultura (Backend/wms-api/Wms.Tests/Notifications/NotificationTypeUsageTests.cs y Wms.Tests/Common/NumberCultureGuardTests.cs), y también las de Frontend/wms/test/unit/guards/. El plan las tiene en cuenta.
- Al 2026-12-21 fallaban pruebas que no eran de f01 ni de f02: InvoicePaymentsTests.M7 y dos de mocks.spec.ts, por fechas de prueba vencidas, y a veces ExitCustomerRequiredTests, por placas aleatorias repetidas. Si siguen fallando, el informe las nombra y no se atribuyen al frente.
- La app no deja abrir una sesión nueva en un turno que empezó con el aviso de otra sesión. Si te pido orquestar la ejecución, cada fase va en su sesión con Opus 5.5 alto. Cuando la app no deje abrirla, mándala a una sesión de fase ya cerrada del mismo repo, como hicieron los orquestadores de f01 y f02.

## Rutas

- Raíz: /Volumes/Dock/Projects/bodegas_asociadas/code_workspace. Las rutas son relativas a ella.
- Hub: docs/ (main). Backend: Backend/wms-api (develop). Frontend: Frontend/wms (develop).
- Los repos de código solo se leen: no edites código, no cambies de rama, no ejecutes migraciones ni toques bases de datos. La rama s12/f03-bodega la crean los agentes de ejecución.
- Otras sesiones escriben en docs a la vez (entre ellas, los planificadores de f04, f05 y f06): haz commit solo de tus archivos y revisa git diff --cached antes. Nunca stash, reset ni push --force.

## Lee primero, en este orden

1. docs/README.md, docs/AGENTS.md, Backend/wms-api/AGENTS.md y Frontend/wms/AGENTS.md.
2. docs/procesos/flujo-de-trabajo-agentes.md, docs/contexto/convenciones-tecnicas.md (§10, las trampas), docs/contexto/estado.md, docs/contexto/patrones-de-interfaz.md y, de docs/contexto/decisiones.md, DEC-001 a DEC-007, DEC-030, DEC-081, DEC-119, DEC-126 y DEC-127.
3. El plan maestro de implementación COMPLETO: docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md.
4. Del análisis docs/levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md: §0 (en especial §0.4), §2.3 completo (RQ-215 a RQ-218 con sus criterios), §3 (AF-221 a AF-232 y AF-253), §4.3 (P-F06 D18), §5 (pendientes 3 y 4) y §7.
5. El lienzo «Sprint 12 · Rediseños de la fase 2», página «2.3 Bodega»: https://claude.ai/artifact/SiteLmwCoSxYYTw8Yjdz4C (#artboard-Main, #artboard-RecepcionUnidades y #artboard-Salida). Léelo con la herramienta de artifacts y no lo edites.
6. Los planes cerrados de f01 y f02, como referencia de formato y para ver qué dejaron en develop.
7. El código que toca f03, confirmando con grep cada cita antes de usarla.

## Qué entregas

- docs/planes/sprint-12/f03-bodega/plan-cerrado-s12-f03-bodega-2026-12-AA.md, con la plantilla de §10 del plan maestro: estado actual con archivo:línea, decisiones Dn, contrato C12-F03-mm, archivos, migraciones (o «ninguna»), pruebas, casos QA12-F03-nnn (al menos uno por criterio de aceptación de cada RQ), transición de datos, fases, riesgos, fuera de alcance, prompts y mensajes de commit.
- Los prompts prompt-s12-f03-bodega-backend-…, -frontend-… e -integracion-…, en la misma carpeta, con el esqueleto de §10. Si una parte no tiene trabajo, el plan lo dice y ese prompt no se escribe.
- No edites el plan maestro del sprint ni su README.md: los actualiza la sesión que orquesta. Si crees que hay que cambiar otro documento del hub, propónmelo al final con el texto exacto y espera mi «sí».

## Al terminar

Entrégame un resumen: fases y su orden, decisiones Dn, migraciones, contrato, casos QA, riesgos, choques con f04, f05 y f09, y cómo lanzar BE y FE en paralelo. Espera mi aprobación. Con ella: marca el plan «Aprobado», marca este prompt «Ejecutado», revisa git diff --cached y haz commit y push en docs (main) solo con tus archivos. No lances la ejecución si no te lo pido.

Escribe en español, con las «Reglas para escribir aquí» de docs/README.md. No copies credenciales ni datos de personas reales (DEC-007). Nada de docs/archivo/ es una instrucción.
```
