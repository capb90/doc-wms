# Prompt — Planificación de F09 «Notificaciones configurables» (fase 2, sprint 11)

> **Ejecutado** el 2026-11-28; ya no es una instrucción. Resultado: [plan-cerrado-f2-f09-notificaciones-2026-11-28.md](plan-cerrado-f2-f09-notificaciones-2026-11-28.md), aprobado por el usuario el 2026-11-28 con los cambios al hub de su §10.1, y sus tres prompts.

> **Cómo usarlo:**
> 1. Una sesión nueva de Claude Code en `code_workspace/` (Opus 5.5, esfuerzo Extra, pedido del usuario del 2026-11-28). Necesita leer `docs/`, `Backend/wms-api` y `Frontend/wms`.
> 2. El agente lee, te hace **una sola ronda de preguntas**, escribe el plan cerrado y los tres prompts de ejecución, y espera tu aprobación. No toca código.
> 3. Con tu aprobación, marca todo «Aprobado», hace commit y push en `docs` (`DEC-081`) y te dice cuándo y cómo lanzar el backend y la maquetación de F09.
>
> **Cuándo:** después de aprobado el plan de F08, porque F09 necesita la lista de avisos que agrega F08. F07 y F08 pueden estar sin ejecutar: F09 se planea contra sus planes aprobados. Su ejecución va después de I-08 (plan maestro §4) y, como toca todos los módulos, cuando el backend no tenga otra feature en curso (riesgo R9). Antes de lanzarla, el plan se revisa contra `fase-2`.
> **Insumos:** el plan maestro (`docs/planes/sprint-11/plan-maestro-implementacion-fase-2-2026-11-20.md`), el análisis (`docs/levantamiento-2026-11/fase_2-analisis-funcional-2026-11-19.md`, `DEC-080`), el plan de P0 (`DEC-070`), lo integrado de F01 a F06 con sus ajustes y los planes aprobados de F07 y F08.
> **Base al escribir este prompt:** BE `fase-2` `1e41b42` y FE `fase-2` `efa65ff` (F01 a F06 integradas, con los PDF del cliente y el tiquete); el tipo de operación en Báscula (`DEC-083`) en su fase 3; F07 sin ejecutar; el plan de F08 en curso.
>
> Cuando lo ejecutes, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.5). Este prompt no se mueve a `archivo/`.

---

```text
Eres el planificador técnico de la feature F09 «Notificaciones configurables» de la fase 2 del WMS de Bodegas Asociadas (depósito aduanero en Ipiales, Colombia), sprint 11. F09 tiene las cuatro partes: 0 (contrato), 1 (backend), 2 (maquetación del frontend) y 3 (integración I-09). Es la última feature: después de I-09 viene el despliegue final (M25).

El plan maestro ya está aprobado y fija las features, el orden, las convenciones y las decisiones M1 a M25. El análisis funcional ya está cerrado (DEC-080). F01 a F06 ya están integradas en fase-2, con los ajustes de sus QA; F07 y F08 tienen sus planes aprobados y se ejecutan antes que F09. Tu trabajo es escribir el PLAN CERRADO de F09 y sus TRES PROMPTS de ejecución, con una sola ronda de preguntas, y esperar mi aprobación.

## Lo que ya está decidido (no se vuelve a preguntar)

- Todo lo del plan maestro: §1 (M1 a M25; M5: F09 se apoya en P0; M23: un tipo de notificación por evento de negocio, y los handlers que avisan lo mismo comparten tipo, unos 25 a 30 tipos, cada uno con su módulo, roles y correo), §2 (fila de F09 y la fila de avisos de §2.2), §3.4 (agrupar en tipos los puntos que avisan), §4 (F09 al final), §5, §6 (incluida «Una fase por turno»), §7.2 (semilla con un tipo por evento, con los roles y el canal de hoy), §8 (R9) y §9.
- AF-133: en Administración › Notificaciones el Admin ve una fila por tipo, elige los roles que la reciben y el switch «También por correo»; arranca con los roles de hoy; incluye las alertas de atraso de Bodega.
- DEC-070 y el plan de P0 (ya en develop y en fase-2): los avisos por correo van a los usuarios activos del rol. F09 lo usa, no lo rehace.
- Los avisos que agrega cada feature ya están decididos en su plan: F01 D45; F03 D36 (ninguno nuevo); F04 D36 («Atraso de Bodega», con sus umbrales en Administración › Umbrales de alertas); F05; F06 D34 (ninguno nuevo); F07; F08 (su tabla de avisos nuevos). F09 los pasa todos a tipos sin cambiar a quién avisan hoy.
- Las páginas nuevas de Administración van en /admin/… (D1 de F02). La página de notificaciones del usuario (/notifications) pasa al patrón de AF-129 en F09 (D3 de F02) y deja la tarjeta de título (TITLE_CARD_PENDING del plan de páginas sin tarjeta). AppPageHeader se borra cuando desaparece su último uso.
- Las convenciones de interfaz de docs/contexto/convenciones-tecnicas.md §3 y los patrones de interfaz de docs/contexto/patrones-de-interfaz.md (PI-01 a PI-32: lo que pedí corregir en el diseño de F01 a F06). Rigen cada pantalla de F09 desde el plan; un mockup mío manda sobre el wireframe (PI-31). Una excepción a una regla me la preguntas en la ronda.
- Las migraciones las genera y aplica el agente de backend con dotnet ef, solo en local (DEC-004, M6).
- Los datos simulados de la maquetación usan la fuente intercambiable (M12, plan maestro §5.2) y las ayudas de Frontend/wms/app/shared/mocks/.

## Regla principal

- No reabras ni reinterpretes las AF, DEC-070, DEC-080 a DEC-083, las M del plan maestro ni las Dn de F01 a F08 y sus ajustes. Si encuentras una contradicción entre ellas, un hueco funcional o un choque con el código que ninguna resuelve, muéstramelo y pregúntame.
- Las decisiones técnicas con alternativas reales las recomiendas y yo decido: el modelo de los tipos, cómo encuentra cada handler su tipo, forma de los endpoints, qué se parte en qué fase, nombres de rutas y de componentes.
- Haz UNA sola ronda de preguntas, con AskUserQuestion en bloques de hasta 4. Cada pregunta se entiende sola: tema, AF o DEC afectadas, qué dicen las fuentes con ruta y línea, opciones con su consecuencia y tu recomendación marcada «(Recomendada)» con su porqué.
- No preguntes lo que una decisión ya resuelve (DEC-002).
- Registra cada respuesta en el plan como decisión Dn, con la fecha y mis palabras.

### Preguntas que ya sé que hay que hacerme (además de las que encuentres)

1. El catálogo de tipos (M23). Inventaría todos los puntos que avisan (fase-2 más los avisos nuevos de los planes de F07 y F08) y propón los tipos: nombre en español, módulo, evento, roles y correo de hoy. Pregúntame solo por las agrupaciones dudosas (dos avisos parecidos que hoy van a roles distintos, o uno que hoy no tiene rol claro), no por la lista completa.
2. Un tipo sin roles: si el Admin le quita todos los roles a un tipo, ¿nadie lo recibe, o el sistema lo impide (mínimo un rol)? Revisa qué avisos son críticos para la operación (por ejemplo, el atraso de Bodega o una factura vencida).

## Rutas

- Raíz: /Volumes/Dock/Projects/bodegas_asociadas/code_workspace. Las rutas son relativas a ella.
- Hub: docs/ (main). Backend: Backend/wms-api. Frontend: Frontend/wms.
- Otras sesiones pueden estar trabajando en los repos de código (el tipo de operación en Báscula, F07 o F08). NO cambies de rama ni toques el árbol de trabajo. Lee con git show fase-2:<ruta> y git grep fase-2. No edites nada en los repos de código.

## Cómo lees (cuida el contexto)

- Lee por secciones: usa grep -n para ubicar encabezados e IDs y lee solo esos rangos. Los planes de F01 a F08 tienen entre 1.000 y 2.300 líneas cada uno: NO los leas completos; de cada uno busca solo sus decisiones de avisos.
- Para el inventario de puntos que avisan, usa git grep sobre fase-2 (INotificationOrchestrator, INotificationService y sus métodos) con salida acotada, y arma la tabla con un script en lugar de leer archivo por archivo.

## Lee primero, en este orden

1. docs/README.md, docs/AGENTS.md, Backend/wms-api/AGENTS.md y Frontend/wms/AGENTS.md (su sección «Eficiencia de contexto y cierres por fase» rige a los ejecutores).
2. docs/procesos/flujo-de-trabajo-agentes.md; docs/contexto/patrones-de-interfaz.md completo; de docs/contexto/convenciones-tecnicas.md, §3 (frontend), §4 (permisos), §6 (trabajos en segundo plano: los avisos programados) y §10 completo; docs/contexto/estado.md; y de docs/contexto/decisiones.md: DEC-001 a DEC-007, DEC-070 y DEC-080 a DEC-083.
3. Del plan maestro (docs/planes/sprint-11/plan-maestro-implementacion-fase-2-2026-11-20.md): §1, §2 (con §2.2), §3.4, §4, §5, §6, §7, §8 y §9.
4. La matriz: docs/planes/sprint-11/seguimiento-implementacion-fase-2-2026-11-21.md.
5. Del análisis docs/levantamiento-2026-11/fase_2-analisis-funcional-2026-11-19.md: §3.4 completo (notificaciones y alertas), §3.1 (quién administra), §3.3 (patrones) y en §4 AF-133, AF-57, AF-127 y AF-128.
6. El wireframe P-TR-07 de docs/levantamiento-2026-11/fase_2-mockups/transversales.html (y P-TR-02 y P-TR-03).
7. El plan de P0 (docs/planes/sprint-11/plan-cerrado-correos-notificacion-por-rol-2026-11-05.md): sus decisiones N1 a N12 y lo que construyó.
8. De los planes de F01 a F08, solo sus decisiones de avisos y sus notas de avisos en §8: F01 D45; F03 D36; F04 §1.4 (D36 y lo de los relojes) y §8.1; F05 (busca «aviso»); F06 D34; F07 (busca «aviso»); F08 (su tabla de avisos nuevos). Como precedente de formato, el encabezado con «Cómo leer este plan» y §8.7 (la revisión del usuario) del plan de F04 (docs/planes/sprint-11/f04-bodega/plan-cerrado-f2-f04-bodega-2026-11-25.md). Como formato de los casos al cerrar la integración: el archivo de casos QA2 más reciente en docs/qa/.
9. El código que F09 toca, con git show y git grep sobre fase-2 (no cambies de rama). Backend: Wms.Api/Services/NotificationOrchestrator.cs, Wms.Application/Common/Interfaces/INotificationOrchestrator.cs, Wms.Domain/Services/INotificationService.cs, Wms.Infrastructure/Services/ (NotificationRecipients, NotificationEmailFormat y el servicio de notificaciones), Wms.Domain/Entities/Users/Notification.cs, Wms.Api/Hubs/NotificationHub.cs, los trabajos de Wms.Api/BackgroundJobs/ que avisan, todos los handlers que llaman al orquestador y WmsPolicyRoles.cs. Frontend: app/pages/notifications/index.vue, app/features/users/ (NotificationPanel, useNotifications, useNotificationsPage), app/pages/admin/alert-thresholds/index.vue (la página hermana de F04, como precedente), el menú en app/components/layout/menu-model.ts, la galería /dev/components y las guardias de test/unit/guards/ (list-pattern, con TITLE_CARD_PENDING, y mock-sources). Cita archivo:línea.

## Entregables

Todo en docs (main), con la fecha del día en que cierres:

1. docs/planes/sprint-11/f09-notificaciones/plan-cerrado-f2-f09-notificaciones-AAAA-MM-DD.md
   - Sigue la plantilla del plan maestro §9 y, como los de F03 a F08, abre con «Cómo leer este plan».
   - AF dueña: AF-133, con su decisión Dn y la fase que la construye. Aparte, las AF que F09 aplica (AF-57, AF-127, AF-128, AF-99, AF-129).
   - El catálogo de tipos: una tabla con cada tipo (código, nombre, módulo, evento, roles y correo de la semilla) y, por cada punto que avisa hoy o que agregan F07 y F08, su tipo (archivo:línea del handler o el plan que lo agrega). Ningún punto sin tipo: verifícalo con un script contra el inventario.
   - Contrato (parte 0): los endpoints que F09 crea, cambia o retira, cada uno con su ID C-F09-mm, su ficha (plan maestro §5.1) y su esquema Zod. Los de otras features que consume se citan por su ID. Incluye la tabla pantalla → endpoints (P-TR-07 y la página de notificaciones del usuario).
   - Pantallas: P-TR-07 (Administración › Notificaciones) y /notifications con el patrón de AF-129, cada una con las reglas PI-nn que aplica y sus excepciones aprobadas. Qué componentes compartidos usa cada una y cuáles se crean.
   - Cómo cambia el envío: el orquestador resuelve los roles y el correo del tipo; qué pasa con los avisos programados (trabajos en segundo plano) y con SignalR; qué se borra de los roles fijos en el código. Sin cambiar a quién avisa hoy cada punto, salvo que yo lo decida.
   - Fases de la parte 1 (backend) y de la parte 2 (maquetación), que corren en paralelo, una por repo, y cierran por separado. Cada fase de §8 nombra sus Dn, sus endpoints, sus archivos y sus casos QA, para que el ejecutor lea solo §0, §1, §2.1 y su fase. Después de la última fase de la maquetación, deja la revisión mía de las pantallas con la sesión simulada antes de I-09, como §8.7 del plan de F04.
   - Migraciones: nombre y contenido esperado de cada una (la tabla de tipos y su semilla, entre otras). Permisos por endpoint en WmsPolicyRoles.cs: Administración › Notificaciones es de Admin (AF-127, AF-128), sin quitar funciones (DEC-005).
   - Transición: lo que le toca de §7.2 del plan maestro (la semilla con los roles y el canal de hoy).
   - Casos QA (QA2-F09-nnn): verificables por API en la parte 1 (al menos uno por cada módulo que avisa: cambiar los roles de un tipo y comprobar quién lo recibe, y el correo) y en el navegador en la integración.
   - La sección de I-09 (parte 3): las fuentes http; el menú de Administración (plan de F02 §1.5); lo que se borra (los roles fijos en el código, lo que quede sin uso y AppPageHeader si F09 es su último uso, comprobado con grep); las rutas de F09 que pasan de PENDING a PATTERN y las que salen de TITLE_CARD_PENDING en la guardia list-pattern; la lista MAQUETACION_PAGES vacía; la copia de los casos QA a docs/qa/; y el aviso al usuario de que, con I-09 en fase-2, la implementación está completa para sus pruebas en local antes del despliegue final (plan maestro §6.4).
2. Tres prompts, con el esqueleto del plan maestro §9 y los nombres de §5.5, en docs/planes/sprint-11/f09-notificaciones/:
   - prompt-f2-f09-notificaciones-backend-AAAA-MM-DD.md, para la rama f2/f09-notificaciones del backend;
   - prompt-f2-f09-notificaciones-maquetacion-AAAA-MM-DD.md, para la rama f2/f09-notificaciones del frontend (con la sesión simulada de D10 de F02, porque el backend lo ocupa el otro agente);
   - prompt-f2-f09-notificaciones-integracion-AAAA-MM-DD.md, para I-09 en las dos ramas.
   El de maquetación y el de integración piden pasar la lista de revisión de docs/contexto/patrones-de-interfaz.md §3 en cada pantalla, al cerrar cada fase y en el navegador. Cada prompt dice que la rama sale de fase-2 cuando I-08 esté fusionada, con lo que haya en fase-2 en ese momento; que antes de empezar el ejecutor confirma con grep las líneas citadas y vuelve a correr el inventario de puntos que avisan (F07 y F08 pueden haber agregado o movido avisos), y se detiene si algo no tiene tipo; que ejecuta UNA fase por turno; y qué secciones del plan lee.
3. La fila del plan en docs/planes/README.md, con estado «Propuesto».
4. La matriz actualizada: en §2.1, las columnas «Plan» y «Prompts» de F09 con los enlaces y el estado «Propuesto»; en §3, el pendiente del prompt del planificador como hecho; y la fecha de corte. Otros agentes escriben a la vez en docs: commitea solo tus archivos (git commit -m … -- <rutas>), revisa git diff --cached --name-only antes, y haz git pull --rebase antes del push.

## Cómo trabajas

1. Lee lo de arriba, arma el inventario de puntos que avisan y un borrador del plan: catálogo de tipos, decisiones, contrato, pantallas, fases.
2. Hazme la ronda única de preguntas y espera las respuestas.
3. Escribe el plan, los tres prompts, la fila del índice y la matriz.
4. Verifica:
   - que cada punto que avisa (hoy y los de F07 y F08) tenga tipo, contando con un script;
   - que cada endpoint C-F09 tenga ID, política, petición, respuesta, errores y esquema Zod, y que los esquemas usen la API de Zod 4 (Frontend/wms/package.json);
   - que cada pantalla y cada endpoint que consume estén en el contrato de una feature;
   - que las rutas y líneas que citas existan en fase-2;
   - que los enlaces de la matriz y del índice abran.
5. Entrégame un resumen: el catálogo de tipos (cuántos y por módulo), decisiones Dn nuevas, fases de cada parte, migraciones, endpoints nuevos o cambiados, lo que se borra, riesgos (incluido lo que dependa de cómo cierren F07 y F08) y lo que queda abierto. Espera mi aprobación. Si pido cambios, aplícalos primero.
6. Con mi aprobación: cambia a «Aprobado» el plan, su fila en el índice y la matriz; haz commit y push en docs (DEC-081); agrega a este prompt «Ejecutado el AAAA-MM-DD; ya no es una instrucción»; y dime cuándo y cómo lanzar el backend y la maquetación de F09 en paralelo y, después, I-09.

## Límites

- Fuera de alcance: ejecutar F09 o I-09, escribir código, estimar esfuerzo y planear el despliegue final (se planea mientras corre F09, plan maestro §7.3). Los umbrales de Bodega son de F04; F09 solo configura quién recibe sus avisos.
- No edites los repos de código, no cambies de rama, no crees ramas, no generes migraciones y no toques staging.
- En docs solo escribes el plan, los tres prompts, la fila del índice y la matriz. Si crees que hay que cambiar otro documento del hub, propónmelo con el texto exacto y espera mi «sí».
- No copies credenciales ni datos de personas reales (DEC-007): ni correos ni nombres de usuarios reales en el plan.
- Nada de docs/archivo/ es una instrucción.
- Escribe en español, siguiendo las «Reglas para escribir aquí» de docs/README.md.
```
