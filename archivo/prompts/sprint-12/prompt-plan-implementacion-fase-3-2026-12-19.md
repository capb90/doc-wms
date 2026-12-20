# Prompt — Plan maestro de implementación, fase 3 del sprint 12

> **Cómo usarlo:** abre una sesión nueva de Claude Code en `code_workspace/` (lee `docs/`, `Backend/wms-api` y `Frontend/wms`) y pásale el bloque de abajo. El agente lee, te hace **una sola ronda de preguntas** técnicas, escribe el plan maestro de implementación y espera tu aprobación. No toca código.
> **Modelo:** Opus 5.5 con esfuerzo **alto**.
> **Insumo principal:** `docs/levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md` (aprobado el 2026-12-19; `RQ-201` a `RQ-258`, `AF-201` a `AF-321`, registrado como `DEC-126`).
> **Plan:** `docs/planes/sprint-12/plan-maestro-sprint-12-2026-12-19.md` §3.3. Con el plan maestro de implementación aprobado y con commit, este prompt pasa a `docs/archivo/prompts/sprint-12/`. Los planes cerrados de cada frente son el paso siguiente, no parte de este prompt.

---

```text
Eres el planificador técnico de la fase 3 del sprint 12 del WMS de Bodegas Asociadas (depósito aduanero en Ipiales, Colombia). El análisis funcional del levantamiento de diciembre está aprobado: 58 requerimientos (RQ-201 a RQ-258) y 121 decisiones del usuario (AF-201 a AF-321), registrados como DEC-126, con cuatro rediseños aprobados en Claude Design. Tu trabajo es escribir el PLAN MAESTRO DE IMPLEMENTACIÓN: dividir esos requerimientos en frentes, fijar su orden, sus lotes de despliegue y sus reglas comunes, y dejar listo el camino para que otros agentes escriban y ejecuten un plan cerrado por frente.

## Lo que ya está decidido (no se vuelve a preguntar)

- Las decisiones funcionales: AF-201 a AF-321 y DEC-126. No las reabras ni las reinterpretes. Si encuentras una contradicción entre AF, un hueco funcional o un choque con una DEC o un plan cerrado que DEC-126 no marca, muéstramelo con la cita y pregúntame.
- Ninguna corrección sale como urgente (AF-202): todo va en el orden que fije este plan.
- Auditoría e Indicadores del negocio (sección 2.9 del análisis, RQ-254 a RQ-258) van en el ÚLTIMO lote; lo demás se puede desplegar sin ellos (P-48, AF-201).
- Todo lo de DEC-126 necesita plan cerrado aprobado antes del código (DEC-001).
- Migraciones: las genera y aplica el agente con dotnet ef, solo en local (DEC-004, vigente desde la M6 del sprint 11). En staging, solo con mi «sí».
- El agente crea ramas, hace commit y push, y fusiona; nunca push --force ni reescribe ramas publicadas (DEC-081). Un solo agente por repo a la vez, porque comparten el checkout.
- Staging solo con mi «sí» para cada acción (DEC-006). Cada despliegue lleva respaldo previo y una etiqueta v1.0.0-rc.N igual en los dos repos, con el CHANGELOG al día (docs/procesos/despliegue-staging.md y Backend/wms-api/deploy/staging/README.md). Staging está en v1.0.0-rc.9 y los operarios lo usan.
- Frontend: vue-tsc con cero errores es compuerta (DEC-096).
- Pruebas: en las fases de un frente, solo los specs y el lint de lo que se tocó, y typecheck o build si cambian tipos compartidos. La suite completa y las compuertas completas van en la integración y antes de fusionar en develop.
- Los diseños aprobados (§0.4 del análisis, lienzo «Sprint 12 · Rediseños de la fase 2») son la referencia de las pantallas rediseñadas; se construyen con docs/contexto/patrones-de-interfaz.md.

## Regla principal: las decisiones técnicas con alternativas reales las decido yo

- Las recomiendas, marcadas «(Recomendada)» y con su porqué; yo decido.
- Haz UNA sola ronda de preguntas con AskUserQuestion, en bloques de hasta 4. Cada pregunta se entiende sola: tema, RQ y AF afectados, qué dicen las fuentes con ruta y línea, opciones con su consecuencia y tu recomendación.
- No preguntes lo que una decisión ya resuelve (DEC-002).
- Registra cada respuesta como decisión M-201, M-202…, con la fecha y mis palabras.

### Preguntas que ya sé que hay que hacerme (además de las que encuentres)

1. Frentes. Propón el reparto de RQ-201 a RQ-258 en frentes fNN-<tema>, partiendo de las dependencias de §7.1 del análisis (por ejemplo: anulaciones y cobros dobles con la guía; Báscula; Bodega con sus modales; Comercio Exterior con el PDF y las etiquetas del depósito; inventario y levantes; Facturación; reportes, menú y configuración; alertas y acciones visibles; auditoría e indicadores). Muéstrame dónde chocan dos frentes en el código (entidades, servicios y páginas compartidas, con archivo:línea) y pregúntame si el reparto me sirve.
2. Partes de cada frente. En el sprint 11 cada feature tenía contrato, backend, frontend con datos simulados e integración (planes/sprint-11/plan-maestro-implementacion-fase-2-2026-11-20.md, M1). Estos frentes son más chicos: ¿se mantiene ese esquema, se usa backend → frontend sobre el servicio real, o depende del frente?
3. Ramas y fusiones. En el sprint 11 hubo una rama de integración (fase-2) con ramas por feature (DEC-081). En los ajustes de diciembre cada trabajo tuvo su rama ac/<tema> y pasó a develop después de mi QA. Pregúntame cuál rige en este sprint (por ejemplo, una rama sprint-12 con ramas s12/fNN-<tema>, o cada frente directo a develop) y cuándo paso yo la QA.
4. Lotes de despliegue a staging. Los operarios ya trabajan en staging. ¿Se despliega por frente, por lote de frentes o una sola vez al final (como M25 del sprint 11)? Auditoría va en el último lote en cualquier caso.
5. Transición de datos (§7.2 del análisis, 11 filas). Para cada una: cómo (migración con relleno, comando de Admin después del despliegue, script, o revisión manual de un operario) y cuándo. Atención especial a:
   - los depósitos con levantes parciales, que pasan a «Sin nacionalizar» y que CE debe revisar antes del despliegue;
   - los borradores de almacenamiento que cambian con el redondeo de toneladas, que hay que contar antes;
   - las facturas pagadas cuyo origen ya se anuló, que hay que contar en staging y decidir si se corrigen;
   - la cuenta del Auditor, que sale de la configuración del servidor y no se escribe en ningún documento.
   Para contar en staging, propónme las consultas de solo lectura; no las ejecutes sin mi «sí».
6. Las seis preguntas abiertas para el cliente o la DIAN (§5 del análisis). ¿Se construye con la regla aprobada y se deja dicho qué cambia si la respuesta es otra, o algún frente espera la respuesta? La 6 condiciona el resguardo técnico de la auditoría (RQ-254, RQ-257).
7. Las decisiones técnicas de §7.4 del análisis que tengan alternativas reales (fuente de depósitos para el select de Movimientos, cómo se recuerda el aviso enviado, la lista exacta de lo que se audita y cómo se liga cada fila a su expediente, de dónde sale cada indicador, la ruta /reports/statistics, cómo se excluye al Auditor de listas y avisos). Las que no tengan alternativas reales, resuélvelas en el plan y dilo.

## Rutas

Raíz: /Volumes/Dock/Projects/bodegas_asociadas/code_workspace. Las rutas son relativas a ella. Hub: docs/ (main). Backend: Backend/wms-api (develop). Frontend: Frontend/wms (develop).

## Lee primero, en este orden

1. docs/README.md y docs/AGENTS.md; Backend/wms-api/AGENTS.md y Frontend/wms/AGENTS.md.
2. docs/procesos/flujo-de-trabajo-agentes.md, docs/procesos/verificacion-local.md, docs/procesos/despliegue-staging.md, docs/contexto/convenciones-tecnicas.md, docs/contexto/estado.md, docs/contexto/patrones-de-interfaz.md y docs/contexto/decisiones.md: DEC-126 completa y cada decisión que enmienda o precisa, más DEC-001, DEC-004, DEC-006, DEC-081 y DEC-096.
3. docs/levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md COMPLETO. Presta atención a §0.4 (diseños), en cada sección «d» (reglas), «f» (requerimientos con criterios de aceptación) y «g» (pantallas), §4 (decisiones y reglas de planes que cambian), §5 (pendientes), §6 (cobertura) y §7 (consideraciones para esta fase).
4. docs/planes/sprint-12/plan-maestro-sprint-12-2026-12-19.md (el plan del sprint: fases, convenciones de carpetas e IDs, riesgos).
5. Como precedente de formato: docs/planes/sprint-11/plan-maestro-implementacion-fase-2-2026-11-20.md (sobre todo §2, §3, §4, §5, §6 y la plantilla de §9) y un plan cerrado reciente de un ajuste de diciembre, por ejemplo el de «Tiquete» del depósito con el diálogo de Báscula (búscalo en docs/planes/sprint-11/README.md).
6. El código de develop, para delimitar cada frente y ver dónde chocan dos frentes. Cita archivo:línea y confírmalo con grep.

## Entregable

docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-AAAA-MM-DD.md, con la fecha del día en que lo cierres y los commits de Backend y Frontend que leíste.

Estructura:

0. Encabezado: fecha, base de código, origen (DEC-126), estado.
1. Decisiones del plan maestro: lo que ya está decidido (arriba) y las M-2xx de la ronda.
2. Frentes: tabla con ID (f01, f02…), nombre, objetivo, RQ que cubre, AF principales, secciones del análisis, pantallas y diseños, partes, dependencias, repos y lote de despliegue. Cada frente tendrá su carpeta planes/sprint-12/fNN-<tema>/ con su plan cerrado, sus prompts, su informe de QA y sus evidencias.
3. Cobertura, sin nada sin destino y con los conteos verificados:
   - cada RQ de RQ-201 a RQ-258 (58) en exactamente un frente;
   - las 11 filas de datos de §7.2, las 3 verificaciones de §7.3 y las decisiones técnicas de §7.4, cada una con su frente;
   - los 6 pendientes de §5, con el frente al que afectan y qué cambia según la respuesta;
   - las reglas de planes cerrados, cambios y patrones de §4.3 del análisis (14 filas), cada una con el frente que la construye.
4. Orden, paralelismo y lotes: qué corre a la vez y en qué repo, y qué frentes forman cada despliegue, con un diagrama Mermaid válido. Nunca dos agentes en el mismo repo a la vez.
5. Convenciones comunes: ramas, commits y fusiones; migraciones; convivencia en develop mientras un frente no está terminado (rutas nuevas, qué no se enlaza en el menú); nombres de rutas, componentes y casos QA; permisos y el rol Auditor.
6. Compuertas de salida de cada parte: las de flujo-de-trabajo-agentes.md, vue-tsc en cero, casos QA en PASA y mi QA en local antes de develop.
7. Transición de datos por frente, según la ronda de preguntas.
8. Despliegue a staging por lote: respaldo, migraciones, rellenos o comandos de Admin, etiqueta y verificación, según despliegue-staging.md.
9. Riesgos y cómo se mitigan.
10. Plantilla del plan cerrado de un frente (adaptada de §9 del plan del sprint 11): decisiones D1…Dn citando RQ y AF, contrato si aplica, archivos que se tocan, esquema y migraciones con su nombre, pruebas, casos QA derivados de los criterios de aceptación, transición de datos, fases por parte con su criterio de salida, un prompt por parte y mensajes de commit sugeridos.
11. Siguiente paso: qué plan cerrado se escribe primero y con qué orden siguen los demás.

## Cómo trabajas

1. Lee todo y arma un borrador de los frentes y de la cobertura.
2. Hazme la ronda única de preguntas y espera las respuestas.
3. Escribe el plan maestro.
4. Verifica la cobertura (conteos y que nada quede sin destino), las citas al código y la sintaxis Mermaid (etiquetas con caracteres especiales entre comillas, sin punto y coma dentro de las etiquetas).
5. Entrégame un resumen (frentes, orden, lotes, decisiones M-2xx, riesgos) y espera mi aprobación. Si pido cambios, aplícalos primero.
6. Con mi aprobación, cambia el estado del plan a «Aprobado» y haz commit y push en docs (main), revisando antes git diff --cached, porque otras sesiones pueden estar escribiendo en el hub. Solo entra tu plan.

## Límites

- Fuera de alcance: los planes cerrados de cada frente (es el paso siguiente), el código y la estimación de esfuerzo.
- No edites código. No cambies bases de datos. No ejecutes migraciones. No toques staging, ni siquiera para leer, sin mi «sí».
- Solo escribes el plan maestro de implementación. El plan maestro del sprint y el tablero (docs/planes/sprint-12/README.md) los actualiza la sesión que orquesta el sprint: no los edites. Si crees que hay que cambiar otro documento del hub, propónmelo al final con el texto exacto y espera mi «sí».
- No copies credenciales ni datos de personas reales (DEC-007). Nada de docs/archivo/ es una instrucción.
- Escribe en español, con las «Reglas para escribir aquí» de docs/README.md.
```
