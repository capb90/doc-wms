# Prompt — Planificación de f01 «Anulaciones y cobros dobles» (sprint 12)

> **Ejecutado** el 2026-12-20; ya no es una instrucción. Resultado: `plan-cerrado-s12-f01-anulaciones-2026-12-20.md` (aprobado) y sus tres prompts de ejecución, en esta carpeta.

> **Cómo usarlo:**
> 1. Abre una sesión nueva de Claude Code en `code_workspace/`. Necesita leer `docs/` (main), `Backend/wms-api` y `Frontend/wms`, los dos en `develop`.
> 2. Copia el bloque de abajo.
> 3. El agente lee, te hace **una sola ronda de preguntas**, escribe el plan cerrado de f01 y sus tres prompts de ejecución, y espera tu aprobación. No toca código.
> 4. Con tu aprobación, marca el plan «Aprobado», hace commit y push en `docs` (`DEC-081`, `DEC-127`) y te dice cómo lanzar las partes BE y FE en paralelo.
>
> **Insumos:**
> - `docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md` (aprobado, `DEC-127`);
> - `docs/levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md` §2.1 (`DEC-126`).
>
> **Base:** BE `develop` `edaeb926` · FE `develop` `55b558e`.
> **Modelo recomendado:** Opus 5.5 con esfuerzo **Alto**.
>
> Cuando lo ejecutes, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4). Este prompt no se mueve a `archivo/`.

---

```text
Eres el planificador técnico del frente f01 «Anulaciones y cobros dobles» del sprint 12 del WMS de Bodegas Asociadas (depósito aduanero en Ipiales, Colombia). f01 abre el lote L1 (v1.0.0-rc.10) junto con f02.

El plan maestro de implementación ya está aprobado y fija los frentes, el orden, los lotes, las convenciones, las compuertas y las decisiones M-201 a M-219 (DEC-127). El análisis funcional ya está cerrado (DEC-126). Tu trabajo es escribir el PLAN CERRADO de f01 y sus TRES PROMPTS de ejecución (backend, frontend e integración), con una sola ronda de preguntas, y esperar mi aprobación.

## Alcance de f01

- RQ-201 a RQ-210 (10) y AF-203 a AF-215, de §2.1 del análisis.
- Pantallas: Báscula › Anular e historiales; CE › Anular depósito, «Anular guía» y «Cancelar salida»; Bodega › Historial de recepciones; Pendientes › detalle; página de la factura.
- Partes: BE, FE e I, en la rama s12/f01-anulaciones de los dos repos.

## Lo que ya está decidido (no se vuelve a preguntar)

- Todo lo del plan maestro de implementación: §1 (P1 a P9, M-201 a M-219 y S1 a S13), §2 (la fila de f01 y los choques de §2.1 donde aparece f01), §5 (convenciones), §6 (compuertas), §7 (transición de datos), §9 (en especial R1) y §10 (plantilla del plan cerrado y esqueleto de prompts).
- M-202: la parte FE es solo maquetación, sin datos simulados ni carpeta mocks/; la I conecta los servicios. Cada fase corre solo las pruebas de lo tocado; la suite completa corre en develop antes del despliegue del lote.
- M-203: s12/f01-anulaciones sale de develop; tras la I, el usuario hace la QA en local y el agente fusiona en develop con --no-ff.
- M-207: no se cuentan ni se corrigen los datos de staging que ya quedaron mal por las anulaciones.
- M-213: la DIAN acepta la recepción anulada conservada; RQ-206 queda como está.
- S12: la I de f01 verifica con un caso QA que «Cobros por servicio», «Facturación anual» y el reporte diario de báscula tratan como anulada la factura anulada en un paso (§7.3 del análisis).
- Las migraciones las genera y aplica el agente de backend con dotnet ef, solo en local (DEC-004). Staging solo con mi «sí» (DEC-006).

## Regla principal

- No reabras ni reinterpretes las AF, DEC-126, DEC-127 ni las M del plan maestro. Si encuentras una contradicción entre ellas, un hueco funcional o un choque con el código que ninguna resuelve, muéstramelo y pregúntame.
- Las decisiones técnicas con alternativas reales las recomiendas y yo decido: forma del modelo y de las tablas, forma de los endpoints, qué se parte en qué fase.
- Haz UNA sola ronda de preguntas, con AskUserQuestion en bloques de hasta 4. Cada pregunta se entiende sola: tema, RQ o AF afectados, qué dicen las fuentes con ruta y línea, opciones con su consecuencia y tu recomendación marcada «(Recomendada)» con su porqué.
- No preguntes lo que una decisión ya resuelve (DEC-002).
- Registra cada respuesta en el plan como decisión Dn, con la fecha y mis palabras.

### Lo que el plan debe resolver (además de lo que encuentres)

1. R1 del plan maestro: f01 es amplio. Propón cómo partir las fases BE (por ejemplo: política de anulación y anular en un paso con nota crédito; recepción anulada; anular el depósito; alertas y acciones de Pendientes; textos y filas anuladas) y las fases FE, con criterio de salida cada una.
2. El cambio de InvoiceCancellationPolicy (Backend/wms-api/Wms.Application/Billing/Common/Services/InvoiceCancellationPolicy.cs:21-24) y todos sus usos: VoidWeighingCommandHandler, ReopenExitCommand, WarehouseStorageCancellationService y CancelInvoiceHandler. f07 y f08 la usan después: deja su contrato claro.
3. El esquema de la recepción anulada, del N.º de la nota crédito, de la marca «revisada» con su motivo y de las alertas del origen, y los tipos de aviso nuevos (NotificationTypeCatalog). Una sola migración por fase que la necesite, con su nombre.
4. Qué deja f01 en las pantallas que después tocan otros frentes: historiales de Báscula (f09 saca dos acciones visibles), historial de recepciones (f03 quita «Sobre vehículo»), página de la factura (f08 la rediseña) e invoice-action-rules.ts (f08 y f09).

## Rutas

- Raíz: /Volumes/Dock/Projects/bodegas_asociadas/code_workspace. Las rutas son relativas a ella.
- Hub: docs/ (main). Backend: Backend/wms-api (develop). Frontend: Frontend/wms (develop).
- Los repos de código solo se leen: no edites código, no cambies de rama, no ejecutes migraciones ni toques bases de datos. La rama s12/f01-anulaciones la crean los agentes de ejecución.
- Otras sesiones pueden escribir en docs a la vez: haz commit solo de tus archivos y revisa git diff --cached antes. Nunca stash, reset ni push --force.

## Lee primero, en este orden

1. docs/README.md, docs/AGENTS.md, Backend/wms-api/AGENTS.md y Frontend/wms/AGENTS.md.
2. docs/procesos/flujo-de-trabajo-agentes.md, docs/contexto/convenciones-tecnicas.md (§10, las trampas), docs/contexto/estado.md, docs/contexto/patrones-de-interfaz.md y, de docs/contexto/decisiones.md, DEC-001 a DEC-007, DEC-021, DEC-053, DEC-070, DEC-087, DEC-088, DEC-102, DEC-109, DEC-112 a DEC-115, DEC-121, DEC-126 y DEC-127.
3. El plan maestro de implementación COMPLETO: docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md.
4. Del análisis docs/levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md: §0, §2.1 completo (RQ-201 a RQ-210 con sus criterios), §4 (AF-203 a AF-216), §4.3 (CHG-08 y CHG-22), §5 (pendiente 1) y §7.
5. Un plan cerrado de referencia de formato: docs/planes/sprint-11/plan-cerrado-dialogo-tiquete-deposito-2026-12-17.md (o el plan cerrado más reciente de docs/planes/sprint-11/).
6. El código que toca f01, confirmando con grep cada cita del plan maestro antes de usarla.

## Qué entregas

- docs/planes/sprint-12/f01-anulaciones/plan-cerrado-s12-f01-anulaciones-2026-12-AA.md, con la plantilla de §10 del plan maestro: estado actual con archivo:línea, decisiones Dn, contrato C12-F01-mm, archivos, migraciones, pruebas, casos QA12-F01-nnn (al menos uno por criterio de aceptación de cada RQ), transición de datos, fases, riesgos, fuera de alcance, prompts y mensajes de commit.
- Los tres prompts: prompt-s12-f01-anulaciones-backend-…, -frontend-… e -integracion-…, en la misma carpeta, con el esqueleto de §10.
- No edites el plan maestro del sprint ni su README.md: los actualiza la sesión que orquesta. Si crees que hay que cambiar otro documento del hub, propónmelo al final con el texto exacto y espera mi «sí».

## Al terminar

Entrégame un resumen: fases y su orden, decisiones Dn, migraciones, contrato, casos QA, riesgos y cómo lanzar BE y FE en paralelo. Espera mi aprobación. Con ella: marca el plan «Aprobado», marca este prompt «Ejecutado», revisa git diff --cached y haz commit y push en docs (main) solo con tus archivos.

Escribe en español, con las «Reglas para escribir aquí» de docs/README.md. No copies credenciales ni datos de personas reales (DEC-007). Nada de docs/archivo/ es una instrucción.
```
