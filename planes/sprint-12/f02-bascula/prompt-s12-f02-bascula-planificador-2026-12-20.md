# Prompt — Planificación de f02 «Báscula» (sprint 12)

> **Ejecutado** el 2026-12-20; ya no es una instrucción. Resultado: `plan-cerrado-s12-f02-bascula-2026-12-20.md` (aprobado) y sus tres prompts de ejecución, en esta carpeta.

> **Cómo usarlo:**
> 1. Abre una sesión nueva de Claude Code en `code_workspace/`. Necesita leer `docs/` (main), `Backend/wms-api` y `Frontend/wms`, los dos en `develop`.
> 2. Copia el bloque de abajo.
> 3. El agente lee, te hace **una sola ronda de preguntas**, escribe el plan cerrado de f02 y sus tres prompts de ejecución, y espera tu aprobación. No toca código.
> 4. Con tu aprobación, marca el plan «Aprobado», hace commit y push en `docs` (`DEC-081`, `DEC-127`) y te dice cómo lanzar las partes BE y FE en paralelo.
>
> **Insumos:**
> - `docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md` (aprobado, `DEC-127`);
> - `docs/levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md` §2.2 (`DEC-126`).
>
> **Base:** BE `develop` `edaeb926` · FE `develop` `55b558e`. Se planifica en paralelo con f01; f02 se ejecuta después de que f01 entre a `develop`.
> **Modelo recomendado:** Opus 5.5 con esfuerzo **Alto**.
>
> Cuando lo ejecutes, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4). Este prompt no se mueve a `archivo/`.

---

```text
Eres el planificador técnico del frente f02 «Báscula» del sprint 12 del WMS de Bodegas Asociadas (depósito aduanero en Ipiales, Colombia). f02 cierra el lote L1 (v1.0.0-rc.10) junto con f01.

El plan maestro de implementación ya está aprobado y fija los frentes, el orden, los lotes, las convenciones, las compuertas y las decisiones M-201 a M-219 (DEC-127). El análisis funcional ya está cerrado (DEC-126). Tu trabajo es escribir el PLAN CERRADO de f02 y sus TRES PROMPTS de ejecución (backend, frontend e integración), con una sola ronda de preguntas, y esperar mi aprobación.

## Alcance de f02

- RQ-211 a RQ-214 (4) y AF-217 a AF-219, de §2.2 del análisis.
- Pantallas: Báscula › Registro, cola y panel; CE › Confirmar (el manifiesto opcional). Sin diseño previo.
- Partes: BE, FE e I, en la rama s12/f02-bascula de los dos repos.

## Paralelo con f01

- Otra sesión planifica f01 «Anulaciones y cobros dobles» (RQ-201 a RQ-210) al mismo tiempo, en docs/planes/sprint-12/f01-anulaciones/. f01 se ejecuta y se fusiona en develop ANTES que f02 (M-203).
- f01 cambia los historiales de Báscula: la fila anulada queda sin menú (RQ-207; WeighbridgeHistoryActions.vue y WeighbridgeEntryView.cs). f02 no planifica esos cambios: si tu plan toca esos archivos, dilo en una nota de choque y deja que el ejecutor de f02 parta de lo que f01 deje en develop.
- Tu plan cita el código de la base de arriba. El prompt de cada parte debe pedir traer develop a la rama al empezar y confirmar con grep las citas, deteniéndose ante una diferencia (plan maestro §5.2 y §10).

## Lo que ya está decidido (no se vuelve a preguntar)

- Todo lo del plan maestro de implementación: §1 (P1 a P9, M-201 a M-219 y S1 a S13), §2 (la fila de f02), §5 (convenciones), §6 (compuertas), §7 (transición de datos: f02 no lleva datos), §9 y §10 (plantilla del plan cerrado y esqueleto de prompts).
- M-202: la parte FE es solo maquetación, sin datos simulados ni carpeta mocks/; la I conecta los servicios. Cada fase corre solo las pruebas de lo tocado; la suite completa corre en develop antes del despliegue del lote.
- M-203: s12/f02-bascula sale de develop; tras la I, el usuario hace la QA en local y el agente fusiona en develop con --no-ff.
- M-214: la DIAN no exige el manifiesto en exportación; RQ-211 queda opcional en exportación e inspección.
- S12: la primera fase de BE reproduce H-203 en local (la duplicada que toma el lugar del original) antes de corregir. Si la causa no es la del análisis, el agente se detiene y pregunta. Tú solo lo dejas escrito como fase y criterio de salida; no lo reproduces.
- Las migraciones, si hicieran falta, las genera y aplica el agente de backend con dotnet ef, solo en local (DEC-004). Staging solo con mi «sí» (DEC-006).

## Regla principal

- No reabras ni reinterpretes las AF, DEC-126, DEC-127 ni las M del plan maestro. Si encuentras una contradicción entre ellas, un hueco funcional o un choque con el código que ninguna resuelve, muéstramelo y pregúntame.
- Las decisiones técnicas con alternativas reales las recomiendas y yo decido.
- Haz UNA sola ronda de preguntas, con AskUserQuestion en bloques de hasta 4. Cada pregunta se entiende sola: tema, RQ o AF afectados, qué dicen las fuentes con ruta y línea, opciones con su consecuencia y tu recomendación marcada «(Recomendada)» con su porqué. Si no hay nada real que preguntar, dilo y no inventes preguntas.
- No preguntes lo que una decisión ya resuelve (DEC-002).
- Registra cada respuesta en el plan como decisión Dn, con la fecha y mis palabras.

## Rutas

- Raíz: /Volumes/Dock/Projects/bodegas_asociadas/code_workspace. Las rutas son relativas a ella.
- Hub: docs/ (main). Backend: Backend/wms-api (develop). Frontend: Frontend/wms (develop).
- Los repos de código solo se leen: no edites código, no cambies de rama, no ejecutes migraciones ni toques bases de datos. La rama s12/f02-bascula la crean los agentes de ejecución.
- Otras sesiones escriben en docs a la vez (entre ellas, el planificador de f01): haz commit solo de tus archivos y revisa git diff --cached antes. Nunca stash, reset ni push --force.

## Lee primero, en este orden

1. docs/README.md, docs/AGENTS.md, Backend/wms-api/AGENTS.md y Frontend/wms/AGENTS.md.
2. docs/procesos/flujo-de-trabajo-agentes.md, docs/contexto/convenciones-tecnicas.md (§10, las trampas), docs/contexto/estado.md, docs/contexto/patrones-de-interfaz.md y, de docs/contexto/decisiones.md, DEC-001 a DEC-007, DEC-080, DEC-083, DEC-119, DEC-120, DEC-122, DEC-124, DEC-126 y DEC-127.
3. El plan maestro de implementación COMPLETO: docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md.
4. Del análisis docs/levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md: §0, §2.2 completo (RQ-211 a RQ-214 con sus criterios), §4 (AF-217 a AF-220), §5 (pendiente 2) y §7.
5. Un plan cerrado de referencia de formato: docs/planes/sprint-11/plan-cerrado-dialogo-tiquete-deposito-2026-12-17.md.
6. El código que toca f02, confirmando con grep cada cita antes de usarla.

## Qué entregas

- docs/planes/sprint-12/f02-bascula/plan-cerrado-s12-f02-bascula-2026-12-AA.md, con la plantilla de §10 del plan maestro: estado actual con archivo:línea, decisiones Dn, contrato C12-F02-mm, archivos, migraciones (o «ninguna»), pruebas, casos QA12-F02-nnn (al menos uno por criterio de aceptación de cada RQ), transición de datos, fases, riesgos, fuera de alcance, prompts y mensajes de commit.
- Los tres prompts: prompt-s12-f02-bascula-backend-…, -frontend-… e -integracion-…, en la misma carpeta, con el esqueleto de §10. Si una parte no tiene trabajo, el plan lo dice y ese prompt no se escribe.
- No edites el plan maestro del sprint ni su README.md: los actualiza la sesión que orquesta. Si crees que hay que cambiar otro documento del hub, propónmelo al final con el texto exacto y espera mi «sí».

## Al terminar

Entrégame un resumen: fases y su orden, decisiones Dn, migraciones, contrato, casos QA, riesgos, choques con f01 y cómo lanzar BE y FE en paralelo cuando f01 esté en develop. Espera mi aprobación. Con ella: marca el plan «Aprobado», marca este prompt «Ejecutado», revisa git diff --cached y haz commit y push en docs (main) solo con tus archivos.

Escribe en español, con las «Reglas para escribir aquí» de docs/README.md. No copies credenciales ni datos de personas reales (DEC-007). Nada de docs/archivo/ es una instrucción.
```
