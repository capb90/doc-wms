# Prompt — Planificación de f06 «Reportes, menú y configuración» (sprint 12)

> **Ejecutado** el 2026-12-21; ya no es una instrucción. Plan cerrado aprobado: `planes/sprint-12/f06-reportes-menu/plan-cerrado-s12-f06-reportes-menu-2026-12-21.md`.
>
> **Cómo usarlo:**
> 1. Abre una sesión nueva de Claude Code en `code_workspace/`. Necesita leer `docs/` (main), `Backend/wms-api` y `Frontend/wms`, los dos en `develop`.
> 2. Copia el bloque de abajo.
> 3. El agente lee, te hace **una sola ronda de preguntas**, escribe el plan cerrado de f06 y sus prompts de ejecución, y espera tu aprobación. No toca código.
> 4. Con tu aprobación, marca el plan «Aprobado», hace commit y push en `docs` (`DEC-081`, `DEC-127`) y te dice cómo lanzar las partes BE y FE en paralelo cuando f05 esté en `develop`.
>
> **Insumos:**
> - `docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md` (aprobado, `DEC-127`);
> - `docs/levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md` §2.7 (`DEC-126`).
>
> **Base:** BE `develop` `d1aa6413` · FE `develop` `1c9ef2b5`, con f01 y f02 ya fusionados. Se planifica en paralelo con f03, f04 y f05; f06 se ejecuta después de que f05 entre a `develop` y cierra el lote 2.
> **Modelo recomendado:** Opus 5.5 con esfuerzo **Alto**.
>
> Cuando lo ejecutes, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4). Este prompt no se mueve a `archivo/`.

---

```text
Eres el planificador técnico del frente f06 «Reportes, menú y configuración» del sprint 12 del WMS de Bodegas Asociadas (depósito aduanero en Ipiales, Colombia). f06 cierra el lote L2 (v1.0.0-rc.11), con f03, f04 y f05.

El plan maestro de implementación ya está aprobado y fija los frentes, el orden, los lotes, las convenciones, las compuertas y las decisiones M-201 a M-220 (DEC-127). El análisis funcional ya está cerrado (DEC-126). Tu trabajo es escribir el PLAN CERRADO de f06 y sus prompts de ejecución (backend, frontend e integración), con una sola ronda de preguntas, y esperar mi aprobación.

## Alcance de f06

- RQ-244 a RQ-248 (5), AF-285 a AF-288, C-204 y C-205, de §2.7 del análisis.
- Pantallas: Reportes › Diario de salidas, el menú, Reportes › Diario de ingresos, Reportes › Movimientos por depósito y Administración › Servicios. Sin diseño previo: usan patrones aprobados.
- Partes: BE, FE e I, en la rama s12/f06-reportes-menu de los dos repos. Si una parte no tiene trabajo, el plan lo dice.

## El lote 2 se planifica en paralelo

- Otras tres sesiones planifican a la vez f03 «Bodega», f04 «Comercio Exterior» y f05 «Inventario y levantes», cada una en su carpeta de docs/planes/sprint-12/. Se ejecutan y se fusionan en develop en este orden: f03 → f04 → f05 → f06 (§4 del plan maestro).
- Ningún frente del lote 2 se fusiona en develop antes de que el lote 1 esté en staging como v1.0.0-rc.10 (M-203; §4, regla 6).
- Choques de f06 (§2.1 del plan maestro):
  - Diario de ingresos: f04 agrega antes la planilla de envío por fila (RQ-223). f06 quita los pesos y conserva esa columna.
  - Menú (Frontend/wms/app/components/layout/menu-model.ts): f05 deja antes una sola entrada «Inventario» en Reportes y retira las páginas viejas. f06 mueve «Póliza» y f10 toca después el menú del Auditor.
- Tu plan cita el código de la base. El prompt de cada parte debe pedir traer develop a la rama al empezar y confirmar las citas con grep, deteniéndose ante una diferencia (§5.2 y §10 del plan maestro). Cuando f06 empiece, develop ya tendrá f03, f04 y f05.

## Lo que ya está decidido (no se vuelve a preguntar)

- Todo lo del plan maestro de implementación: §1 (P1 a P9, M-201 a M-220 y S1 a S13), §2 (la fila de f06 y los choques de §2.1 donde aparece f06), §5 (convenciones), §6 (compuertas), §7 (transición de datos: f06 no lleva datos), §9 y §10 (plantilla del plan cerrado y esqueleto de prompts).
- M-202: la parte FE es solo maquetación, sin datos simulados ni carpeta mocks/; la I conecta los servicios. Cada fase corre solo las pruebas de lo tocado.
- M-203: s12/f06-reportes-menu sale de develop; tras la I, el usuario hace la QA en local y el agente fusiona en develop con --no-ff.
- M-211: el select de Movimientos por depósito usa un endpoint de búsqueda propio en WarehouseMovementsReportController, con InventoryReportAccess. El select de Bodega no cambia.
- M-217: la DIAN no pide el peso en el Diario de ingresos; RQ-246 queda como está.
- AF-288: Administración › Servicios no muestra «Nuevo servicio», pero el API sigue aceptando la creación.
- La compuerta del lote 2 (§6.5 del plan maestro) corre en develop después de que f06 se fusione; no es parte de f06.
- Staging solo con mi «sí» (DEC-006).

## Regla principal

- No reabras ni reinterpretes las AF, DEC-126, DEC-127 ni las M del plan maestro. Si encuentras una contradicción entre ellas, un hueco funcional o un choque con el código que ninguna resuelve, muéstramelo y pregúntame.
- Las decisiones técnicas con alternativas reales las recomiendas y yo decido.
- Haz UNA sola ronda de preguntas, con AskUserQuestion en bloques de hasta 4. Cada pregunta se entiende sola: tema, RQ o AF afectados, qué dicen las fuentes con ruta y línea, opciones con su consecuencia y tu recomendación marcada «(Recomendada)» con su porqué. Si no hay nada real que preguntar, dilo y no inventes preguntas.
- No preguntes lo que una decisión ya resuelve (DEC-002).
- Registra cada respuesta en el plan como decisión Dn, con la fecha y mis palabras.

### Lo que el plan debe resolver (además de lo que encuentres)

1. El endpoint de M-211 (RQ-247): ruta, búsqueda por número o por cliente, solo depósitos no anulados (también los despachados), del más reciente al más antiguo, y paginación. Hoy el controlador (Backend/wms-api/Wms.Api/Controllers/v1/WarehouseMovementsReportController.cs) tiene sus acciones con InventoryReportAccess (:35-36 y :63-64). En la pantalla (Frontend/wms/app/pages/reports/warehouse-movements.vue), el enlace con ?deposito= sigue dejando el depósito elegido y consultado (:97-99).
2. El Diario de ingresos sin pesos (RQ-246), en PDF (Backend/wms-api/Wms.Application/Warehouse/Common/Services/DailyIncomingGoodsPdfService.cs, columnas y totales de peso), Excel (Frontend/wms/app/features/reports/utils/daily-incoming-goods-excel.ts) y pantalla (Frontend/wms/app/pages/reports/daily-incoming-goods.vue). Conserva el manifiesto, el total de vehículos, las firmas y la planilla por fila de f04. Si el contrato del reporte deja de enviar los pesos, dilo y lista quién más los lee.
3. «Cliente» en el Diario de salidas (RQ-244). El PDF ya dice «Cliente» (Backend/wms-api/Wms.Application/Warehouse/Common/Services/DailyOutgoingGoodsPdfService.cs:198). Faltan la pantalla (Frontend/wms/app/pages/reports/daily-outgoing-goods.vue:428) y el Excel (Frontend/wms/app/features/reports/utils/daily-outgoing-goods-excel.ts:57).
4. «Póliza» en el grupo «Facturación» de Reportes (RQ-245; hoy en «Aduana», menu-model.ts:185). Un usuario de Comercio Exterior debe ver el grupo «Facturación» solo con «Póliza». Revisa cómo filtra el menú los grupos por rol y la guardia de rutas del menú (Frontend/wms/test/unit/guards/menu-routes.ts).
5. Sin «Nuevo servicio» (RQ-248): hoy en Frontend/wms/app/pages/admin/services/index.vue:185. Editar, activar y desactivar siguen igual.
6. Si la parte BE es pequeña, si conviene unir fases y qué deja f06 en el menú para f10.

## Lo que dejaron f01 y f02

- Están en develop. Sus planes cerrados e informes de QA están en docs/planes/sprint-12/f01-anulaciones/ y f02-bascula/.
- El contrato debe traer cada dato que la pantalla necesita para decidir qué mostrar o qué acción ofrecer. En f01, la FE se detuvo por huecos del contrato que se resolvieron durante la ejecución (§2.8 de su plan).
- Las guardias fallan si queda un formato de número fuera de la cultura (Backend/wms-api/Wms.Tests/Common/NumberCultureGuardTests.cs), y también las de Frontend/wms/test/unit/guards/. El plan las tiene en cuenta.
- Al 2026-12-21 fallaban pruebas que no eran de f01 ni de f02: InvoicePaymentsTests.M7 y dos de mocks.spec.ts, por fechas de prueba vencidas, y a veces ExitCustomerRequiredTests, por placas aleatorias repetidas. Si siguen fallando, el informe las nombra y no se atribuyen al frente.
- La app no deja abrir una sesión nueva en un turno que empezó con el aviso de otra sesión. Si te pido orquestar la ejecución, cada fase va en su sesión con Opus 5.5 alto. Cuando la app no deje abrirla, mándala a una sesión de fase ya cerrada del mismo repo, como hicieron los orquestadores de f01 y f02.

## Rutas

- Raíz: /Volumes/Dock/Projects/bodegas_asociadas/code_workspace. Las rutas son relativas a ella.
- Hub: docs/ (main). Backend: Backend/wms-api (develop). Frontend: Frontend/wms (develop).
- Los repos de código solo se leen: no edites código, no cambies de rama, no ejecutes migraciones ni toques bases de datos. La rama s12/f06-reportes-menu la crean los agentes de ejecución.
- Otras sesiones escriben en docs a la vez (entre ellas, los planificadores de f03, f04 y f05): haz commit solo de tus archivos y revisa git diff --cached antes. Nunca stash, reset ni push --force.

## Lee primero, en este orden

1. docs/README.md, docs/AGENTS.md, Backend/wms-api/AGENTS.md y Frontend/wms/AGENTS.md.
2. docs/procesos/flujo-de-trabajo-agentes.md, docs/contexto/convenciones-tecnicas.md (§10, las trampas), docs/contexto/estado.md, docs/contexto/patrones-de-interfaz.md y, de docs/contexto/decisiones.md, DEC-001 a DEC-007, DEC-030, DEC-054, DEC-104, DEC-126 y DEC-127.
3. El plan maestro de implementación COMPLETO: docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md.
4. Del análisis docs/levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md: §0, §2.7 completo (RQ-244 a RQ-248 con sus criterios), §2.4 (RQ-223, la planilla por entrada), §3 (AF-285 a AF-289), §4.2 (la nota de DEC-054), §4.3 (P-PREQA D24), §5 (pendiente 5) y §7.
5. Los planes cerrados de f01 y f02, como referencia de formato y para ver qué dejaron en develop.
6. El código que toca f06, confirmando con grep cada cita antes de usarla.

## Qué entregas

- docs/planes/sprint-12/f06-reportes-menu/plan-cerrado-s12-f06-reportes-menu-2026-12-AA.md, con la plantilla de §10 del plan maestro: estado actual con archivo:línea, decisiones Dn, contrato C12-F06-mm, archivos, migraciones («ninguna», salvo que encuentres lo contrario), pruebas, casos QA12-F06-nnn (al menos uno por criterio de aceptación de cada RQ), transición de datos, fases, riesgos, fuera de alcance, prompts y mensajes de commit.
- Los prompts prompt-s12-f06-reportes-menu-backend-…, -frontend-… e -integracion-…, en la misma carpeta, con el esqueleto de §10. Si una parte no tiene trabajo, el plan lo dice y ese prompt no se escribe.
- No edites el plan maestro del sprint ni su README.md: los actualiza la sesión que orquesta. Si crees que hay que cambiar otro documento del hub, propónmelo al final con el texto exacto y espera mi «sí».

## Al terminar

Entrégame un resumen: fases y su orden, decisiones Dn, contrato, casos QA, riesgos, choques con f04, f05 y f10, y cómo lanzar BE y FE en paralelo cuando f05 esté en develop. Espera mi aprobación. Con ella: marca el plan «Aprobado», marca este prompt «Ejecutado», revisa git diff --cached y haz commit y push en docs (main) solo con tus archivos. No lances la ejecución si no te lo pido.

Escribe en español, con las «Reglas para escribir aquí» de docs/README.md. No copies credenciales ni datos de personas reales (DEC-007). Nada de docs/archivo/ es una instrucción.
```
