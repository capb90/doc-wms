# Prompt — Planificación de f10 «Auditoría e indicadores» (sprint 12)

> **Ejecutado** el 2026-12-22; ya no es una instrucción. Plan cerrado aprobado: `planes/sprint-12/f10-auditoria-indicadores/plan-cerrado-s12-f10-auditoria-indicadores-2026-12-22.md`.
>
> **Cómo usarlo:**
> 1. Abre una sesión nueva de Claude Code en `code_workspace/`. Necesita leer `docs/` (main), `Backend/wms-api` y `Frontend/wms`, los dos en `develop`.
> 2. Copia el bloque de abajo.
> 3. El agente lee, te hace **una sola ronda de preguntas**, escribe el plan cerrado de f10 y sus prompts de ejecución, y espera tu aprobación. No toca código.
> 4. Con tu aprobación, marca el plan «Aprobado», hace commit y push en `docs` (`DEC-081`, `DEC-127`) y te dice cómo lanzar las partes BE y FE en paralelo.
>
> **Insumos:**
> - `docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md` (aprobado, `DEC-127`);
> - `docs/levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md` §2.9 (`DEC-126`);
> - el lienzo «Sprint 12 · Rediseños de la fase 2», páginas «2.9 Auditoría» y «2.9 Indicadores», versión aprobada `1797731154-3957`.
>
> **Base:** BE `develop` `74165d73` · FE `develop` `424306e1`, con f01 a f09 y los ajustes de la `v1.0.0-rc.13`. f10 es el único frente del lote 4 (`v1.0.0-rc.14`) y el último del sprint.
> **Modelo recomendado:** Opus 5.6 con esfuerzo **Extra alto**.
>
> Cuando lo ejecutes, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4). Este prompt no se mueve a `archivo/`.

---

```text
Eres el planificador técnico del frente f10 «Auditoría e indicadores» del sprint 12 del WMS de Bodegas Asociadas (depósito aduanero en Ipiales, Colombia). f10 es el único frente del lote L4 (v1.0.0-rc.14) y cierra el sprint.

El plan maestro de implementación ya está aprobado y fija los frentes, el orden, los lotes, las convenciones, las compuertas y las decisiones M-201 a M-221 (DEC-127). El análisis funcional ya está cerrado (DEC-126). Tu trabajo es escribir el PLAN CERRADO de f10 y sus prompts de ejecución (backend, frontend e integración), con una sola ronda de preguntas, y esperar mi aprobación.

## Alcance de f10

- RQ-254 a RQ-258 (5), de §2.9 del análisis.
- AF-299 a AF-319. AF-317 a AF-319 reemplazan a AF-299 y AF-303 (quién ve las dos vistas) y a AF-304 (dónde van).
- Pantallas: Auditor › Indicadores del negocio (/auditor/indicators, su inicio) y Auditor › Auditoría (/auditor/audit), nuevas; el menú y la barra del Auditor; Administración › Auditoría (/admin/audit) y /reports/statistics, que se retiran; Administración › Usuarios y los selectores de rol; «Olvidé mi contraseña».
- Diseños aprobados (AF-315, AF-316 y AF-319), en el lienzo «Sprint 12 · Rediseños de la fase 2», versión 1797731154-3957: https://claude.ai/artifact/SiteLmwCoSxYYTw8Yjdz4C con #artboard-Indicadores, #artboard-IndicadoresMovil, #artboard-AuditoriaDeposito, #artboard-AuditoriaDineroDian, #artboard-AuditoriaTercero, #artboard-AuditoriaUsuario y #artboard-AuditoriaBusqueda. El lienzo siguió cambiando después (el 2026-12-22 iba en 1797853010-452c): comprueba que esos siete tableros digan lo mismo que §2.9 del análisis y, si algo difiere, muéstramelo. Se construyen con docs/contexto/patrones-de-interfaz.md y el aspecto real de la app, no con un estilo propio.
- Partes: BE, FE e I, en la rama s12/f10-auditoria-indicadores de los dos repos.

## Lo que ya está decidido (no se vuelve a preguntar)

- Todo lo del plan maestro de implementación: §1 (P1 a P9, M-201 a M-221 y S1 a S13), §2 (la fila de f10 y los choques de §2.1 donde aparece f10), §5 (convenciones; §5.4 las rutas y §5.5 los permisos y el rol Auditor), §6 (compuertas), §7 (transición de datos), §8 (fila L4), §9 (R3 y R4) y §10 (plantilla del plan cerrado y esqueleto de prompts).
- M-202: la parte FE es solo maquetación, sin datos simulados ni carpeta mocks/ en la app; la I conecta los servicios.
- M-203 y M-221: s12/f10-auditoria-indicadores sale de develop; tras la I, yo hago la QA en local y el agente fusiona en develop con --no-ff. Al fusionarlo se corta s12/l4-cierre; la compuerta del lote (S13) no es parte de f10.
- M-212: columnas nuevas en AuditLog con el tipo y el Id del expediente, con índice, que se llenan al auditar con una regla pura por entidad. Las filas anteriores al despliegue quedan sin expediente.
- M-218: la DIAN no pide el registro de cambios. Se conserva completo, sin plazo de retención. Cifrarlo va en un plan aparte, después de f10.
- S2 a S9: la lista exacta la cierra tu plan (S2); los registros que dejan de auditarse no muestran nada nuevo y lo guardado no se borra (S3); los indicadores son consultas en vivo, sin tabla de resumen (S4); /reports/statistics se retira en el FE y en el BE (S5); cómo se excluye al Auditor (S6); la semilla y el correo del Auditor (S7); ActiveUser rechaza al Auditor (S8); ningún frente cuenta, corrige ni rellena datos de staging, ni ejecuta consultas en staging (S9).
- DEC-055: los jobs siguen sin auditar. DEC-070: los avisos por correo van a los usuarios activos del rol; el Auditor no recibe ninguno.
- PI-35, precisado por DEC-126: la línea de tiempo de un expediente va del inicio a hoy.
- PI-08, enmendado el 2026-12-22: las acciones de una fila van en el botón «Acciones», no en dos a la vista; una sola acción va directa con su nombre.
- La etiqueta del L4 es v1.0.0-rc.14.
- Staging solo con mi «sí» (DEC-006).

## Regla principal

- No reabras ni reinterpretes las AF, DEC-126, DEC-127, DEC-128 ni las M del plan maestro. Si encuentras una contradicción entre ellas, un hueco funcional o un choque con el código que ninguna resuelve, muéstramelo y pregúntame.
- Las decisiones técnicas con alternativas reales las recomiendas y yo decido.
- Haz UNA sola ronda de preguntas, con AskUserQuestion en bloques de hasta 4. Cada pregunta se entiende sola: tema, RQ o AF afectados, qué dicen las fuentes con ruta y línea, opciones con su consecuencia y tu recomendación marcada «(Recomendada)» con su porqué. Si no hay nada real que preguntar, dilo y no inventes preguntas.
- No preguntes lo que una decisión ya resuelve (DEC-002).
- Registra cada respuesta en el plan como decisión Dn, con la fecha y mis palabras.

### Lo que el plan debe resolver (además de lo que encuentres)

Las citas son de la base (BE 74165d73, FE 424306e1), comprobadas el 2026-12-22. Las del plan maestro y las del análisis son anteriores a f01 a f09: confírmalas con grep.

**Auditoría (RQ-255 y RQ-257)**

1. La lista exacta de lo que se audita (S2), entidad por entidad. Hoy 73 archivos de Backend/wms-api/Wms.Domain/Entities implementan IAuditable (el análisis contó 69). Por cada una di: se audita o no, a qué expediente pertenece, con qué nombre legible sale, qué campos se muestran y cuáles son «Dinero y DIAN» (AF-309). AF-300 no nombra los catálogos, los usuarios y sus roles, los parámetros, los umbrales, los respaldos ni las tasas: di qué propones para ellos y pregúntamelo si ninguna fuente lo resuelve. Dejan de auditarse los movimientos de inventario (InventoryMovement), las impresiones (DispatchGuidePrintLog, WarehouseStorageLabelPrint) y la carga del legacy (LegacyImport, que hoy audita un alta por entidad importada).
2. Lo que agregaron f01 a f09 y la rc.13: la nota crédito y las anulaciones en cadena (f01), los números de levante (f05, ImportReleaseNumber), las líneas a mano y «Otros servicios» (f08, DEC-128), un cobro por cada depósito de la guía (f07), el destinatario por depósito y «Consolidadas» por cobros (DEC-110, enmendada el 2026-12-22). sent_notification_emails va sin auditoría (plan cerrado de f09).
3. Cómo se liga cada fila a su expediente (M-212) cuando pertenece a más de uno: una factura consolidada con varios depósitos, una guía con varios depósitos, un grupo de contado con varios tiquetes, una factura que además es del tercero. M-212 fija columnas con un tipo y un Id. Di si basta, con ejemplos; si no basta, muéstramelo como contradicción, con las alternativas y su costo.
4. Un paso del usuario guarda varias filas, una por entidad (Backend/wms-api/Wms.Infrastructure/Persistence/AppDbContext.cs:141-154 y :194-262). El diseño muestra un evento por paso. Di cómo se agrupan (por ejemplo, un Id de operación) y qué frase sale en cada uno («Corrigió el peso»).
5. El rol del usuario en cada evento: AuditLog no lo guarda (Backend/wms-api/Wms.Domain/Entities/Administration/AuditLog.cs). Di si es el de ese momento o el de hoy.
6. «Nunca muestra tablas ni Ids»: los valores anterior y nuevo guardan Ids de cliente, tipo, ubicación y demás. Di si el nombre se resuelve al auditar o al leer, y qué se ve si el registro ya no existe.
7. El registro inicial y la historia de los expedientes anteriores al despliegue. Sus filas quedan sin expediente (M-212) y los depósitos migrados del legacy nacieron en la carga. Di qué ve el Auditor al abrir uno de esos depósitos y qué se le explica en pantalla.
8. La búsqueda con sugerencias de los cuatro tipos (depósito por número; tiquete de solo báscula por número o placa; tercero por nombre o documento; usuario con período), con endpoints propios, porque el Auditor no puede usar los de la operación. En el expediente «Usuario», cada evento enlaza al suyo (AF-316); di qué enlace lleva el que no pertenece a ninguno de los otros tres.
9. Paginación o carga por partes de una historia larga, los filtros (usuario, fechas, «Dinero y DIAN» con el registro inicial siempre a la vista) y sus índices.

**PDF del expediente (RQ-256)**

10. Contenido, formato (con los PDF de hoy de QuestPDF), límite de tamaño y nombre del archivo; lleva el filtro aplicado, la fecha de generación y quién lo generó.

**Rol Auditor (RQ-254)**

11. Lo que S8 no cubre. S8 cierra ActiveUser (Backend/wms-api/Wms.Api/Common/Identity/WmsAuthentication.cs:102-103), que hoy usan 21 atributos en 14 controladores. Hay además acciones con [Authorize] sin política, que cualquier usuario con sesión puede llamar: las lecturas de ciudades, tripulaciones, tipos de fórmula, servicios (5), tipos de vehículo de montacargas, productos (2), unidades de carga y tipos de mercancía, y el canal de avisos (/hubs/notifications). Propón cómo se cierran para el Auditor sin cambiar nada para los demás roles, y qué conserva: iniciar y cerrar sesión, renovar el token, cambiar y recuperar la contraseña, y su perfil.
12. La prueba que recorre todos los endpoints con un token de Auditor y espera 403, salvo los suyos (S8 y R3): cómo se arma para que un endpoint nuevo la haga fallar si nadie lo declaró.
13. Endpoints anónimos que muestran roles: GET system-roles (Backend/wms-api/Wms.Api/Controllers/v1/AdministrationController.cs:41) no pide sesión y lista los roles. El Auditor no puede salir ahí.
14. S6 completo: la lista de usuarios (GetUsersHandler), los selectores, quienes reciben avisos, el catálogo de tipos de aviso y los comandos de Administración sobre usuarios (404 si el destino es el Auditor). Incluye asignar el rol por API y crear un segundo Auditor.
15. La semilla (S7), con las reglas de BootstrapAdminSeeder: qué claves de configuración usa, con nombres y sin valores; qué pasa si faltan; y qué pasa si el correo cambió. «Olvidé mi contraseña» hoy solo atiende a Administración (RequestPasswordResetHandler y PasswordResetEligibility). La respuesta sigue sin revelar si la cuenta existe (CHG-51).
16. El frontend: el rol en systemRoleCodeSchema (Frontend/wms/app/shared/contracts/api.ts:11), su inicio (Frontend/wms/app/utils/role-routes.ts), el middleware que lo limita a sus dos rutas (Frontend/wms/app/middleware/auth.global.ts), y el menú y la barra sin buscador por placa, lector de etiquetas ni notificaciones. Ocho páginas no declaran requiredRoles: acceso denegado, las dos de ayuda, las cuatro de sesión y la verificación pública de la guía. Di qué pasa con el Centro de ayuda para el Auditor.
17. «Ninguna pantalla de la operación nombra la auditoría» (RQ-254, AF-319). Hoy la nombran tres textos visibles de Báscula: Frontend/wms/app/features/weighbridge/components/RegistrationVigilanceSection.vue:152 («Queda en la auditoría.»), ServiceCorrectionDialog.vue:324 y ModifyWeighingDialog.vue:170. Propón el texto nuevo de cada uno y busca otros.

**Indicadores (RQ-258)**

18. De dónde sale cada cifra y su fórmula exacta (S4), con un ejemplo. Lo facturado debe cuadrar con Facturación anual (Backend/wms-api/Wms.Application/Reports/Common/BillingAnnualAggregator.cs y BillingAnnualServices.cs) o el plan dice por qué no. Resuelve, al menos: IVA y retenciones; facturas anuladas y refacturadas; pagos anulados; el grupo de contado, que lleva un solo N.º SIIGO; las líneas a mano, que van en «Otros servicios»; un cobro por depósito de la guía; y contado frente a crédito.
19. La cartera por antigüedad al cierre de un período pasado, con el vencimiento de cada factura y la fecha de cada pago.
20. Toneladas que entran y salen, mercancía que más se mueve (AF-312), pesajes, depósitos activos y días promedio en la bodega: de qué dato sale cada uno, y qué pasa con los depósitos migrados del legacy.
21. Personal: qué cuenta como operación, corrección y anulación, y desde cuándo hay datos. La carga del legacy dejó filas de auditoría de quien la corrió: di cómo no inflan sus cifras.
22. «Lo que el legacy no cobraba»: guías, montacargas y papelería, con su valor y su parte de lo facturado.
23. Si algún indicador necesita índice (S4: más de 2 s), y cómo se mide sin tocar staging.

**Lo que se retira**

24. /admin/audit con su API (GET administration/audit-logs), su Excel y Frontend/wms/app/features/audit/; y /reports/statistics con GetOperationalStatistics, StatisticsVisibility, useOperationalStatistics y sus tipos. Lista con grep quién los usa, incluidas las pruebas que los citan (entre ellas CatalogPoliciesTests, CatalogListContractTests, ConfigurationCatalogContractTests, OperationalStatisticsTests, NationalizedReadsTests, StatisticsVisibilityTests, test/unit/guards/list-pattern-routes.ts y mock-sources.spec.ts), y di qué pasa con cada una. R4: comprueba que ninguna pantalla enlace a /admin/audit.

**Forma del trabajo**

25. f10 es grande. Di en cuántas fases va cada parte, cuáles corren en paralelo y si conviene dividir el frente en dos entregas (Auditor y Auditoría; Indicadores) dentro de la misma rama.

## Lo que dejaron f01 a f09

- Están en develop y en staging (v1.0.0-rc.11, rc.12 y rc.13). Sus planes cerrados e informes de QA están en docs/planes/sprint-12/f01-anulaciones/ a f09-alertas-acciones/, y los registros de despliegue en docs/planes/sprint-12/despliegues/. Lee en ellos qué escribe cada uno en la auditoría (los motivos y descripciones de IAuditContext) y lo que digan que queda para f10.
- El contrato debe traer cada dato que la pantalla necesita para decidir qué mostrar o qué acción ofrecer. En f01, la FE se detuvo por huecos del contrato que se resolvieron durante la ejecución (§2.8 de su plan).
- En la compuerta del L2, un cambio de Bodega rompió 93 pruebas de Facturación, porque cada fase corrió solo sus pruebas. f10 toca la escritura de la auditoría de toda la app y la autorización de todos los endpoints: di qué carpetas de pruebas completas corre la I, además de las suyas.
- Muchas pruebas de integración leen AuditLogs directamente. Si cambias qué se audita, búscalas y di cuáles cambian.
- Las guardias fallan si queda un formato de número fuera de la cultura (Backend/wms-api/Wms.Tests/Common/NumberCultureGuardTests.cs), y también las de Frontend/wms/test/unit/guards/. ControllerAuthorizationTests fija las políticas de los controladores. El plan las tiene en cuenta.
- Las pruebas del frontend fallan por tiempo si corren junto con las de integración del backend y el equipo se sobrecarga. En la rc.13 pasaron con --maxWorkers=3 en cada una de tres partes, sin nada más en marcha.
- La prueba AnnualReport_PutsManualLinesInOtherServices_WhateverTheirService falla a veces porque el PDF parte en dos renglones un número al azar hecho solo de dígitos (registro de la rc.13, §2). No se atribuye al frente.
- La app no deja abrir una sesión nueva en un turno que empezó con el aviso de otra sesión. Si te pido orquestar la ejecución, cada fase va en su sesión con Opus 5.6 y esfuerzo alto, salvo que te diga otro. Cuando la app no deje abrirla, déjame la propuesta para que yo la inicie.

## Rutas

- Raíz: /Volumes/Dock/Projects/bodegas_asociadas/code_workspace. Las rutas son relativas a ella.
- Hub: docs/ (main). Backend: Backend/wms-api (develop). Frontend: Frontend/wms (develop).
- Los repos de código solo se leen: no edites código, no cambies de rama, no ejecutes migraciones ni toques bases de datos ni staging, y no crees etiquetas. La rama s12/f10-auditoria-indicadores la crean los agentes de ejecución.
- No leas ni copies .env, .env.deploy ni .env.staging. Los datos y las credenciales del Auditor no van en ningún documento: los pongo yo en el servidor (S7).
- Otras sesiones escriben en docs a la vez: haz commit solo de tus archivos y revisa git diff --cached antes. Nunca stash, reset ni push --force.

## Lee primero, en este orden

1. docs/README.md, docs/AGENTS.md, Backend/wms-api/AGENTS.md y Frontend/wms/AGENTS.md.
2. docs/procesos/flujo-de-trabajo-agentes.md, docs/contexto/convenciones-tecnicas.md (§10, las trampas), docs/contexto/estado.md, docs/contexto/patrones-de-interfaz.md (con PI-08, PI-09 y PI-35) y, de docs/contexto/decisiones.md, DEC-001 a DEC-007, DEC-030, DEC-043, DEC-054, DEC-055, DEC-070, DEC-089, DEC-109, DEC-110, DEC-121, DEC-124 y DEC-126 a DEC-128, con sus enmiendas. DEC-043, PI-22, RQ-234, RQ-242 y los correos de avisos cambiaron el 2026-12-22 (docs 3913773): léelos de main.
3. El plan maestro de implementación COMPLETO: docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md.
4. Del análisis docs/levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md: §0, §2.9 completo (RQ-254 a RQ-258 con sus criterios), §3 (AF-299 a AF-319), §4, §5 y §7.
5. Los siete tableros de «2.9 Auditoría» y «2.9 Indicadores» del lienzo.
6. Los planes cerrados de f01 y f05 a f09 (lo que auditan y lo que dejan a f10); los demás, como referencia de formato.
7. El código que toca f10, confirmando con grep cada cita antes de usarla.

## Qué entregas

- docs/planes/sprint-12/f10-auditoria-indicadores/plan-cerrado-s12-f10-auditoria-indicadores-2026-12-AA.md, con la plantilla de §10 del plan maestro: estado actual con archivo:línea, decisiones Dn, contrato C12-F10-mm, archivos, migraciones (con su nombre), pruebas, casos QA12-F10-nnn (al menos uno por criterio de aceptación de cada RQ), transición de datos, fases, riesgos, fuera de alcance, prompts y mensajes de commit. La lista de lo que se audita va completa, en una tabla o en un anexo del plan.
- Los prompts prompt-s12-f10-auditoria-indicadores-backend-…, -frontend-… e -integracion-…, en la misma carpeta, con el esqueleto de §10.
- No edites el plan maestro del sprint, su README.md ni el tablero: los actualiza la sesión que orquesta. Si crees que hay que cambiar otro documento del hub, propónmelo al final con el texto exacto y espera mi «sí».

## Al terminar

Entrégame un resumen: fases y su orden, decisiones Dn, contrato, migración, casos QA, riesgos, lo que debo poner en el servidor antes del despliegue (solo los nombres de las claves) y cómo lanzar BE y FE en paralelo. Espera mi aprobación. Con ella: marca el plan «Aprobado», marca este prompt «Ejecutado», revisa git diff --cached y haz commit y push en docs (main) solo con tus archivos. Di el commit, mis decisiones y lo que quede abierto: esa información vuelve a la sesión que orquesta el sprint. No lances la ejecución si no te lo pido.

Escribe en español, con las «Reglas para escribir aquí» de docs/README.md. No copies credenciales ni datos de personas reales (DEC-007). Nada de docs/archivo/ es una instrucción.
```
