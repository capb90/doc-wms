# Prompt — Planificación de f08 «La factura» (sprint 12)

> **Ejecutado** el 2026-12-21; ya no es una instrucción. Plan aprobado: `plan-cerrado-s12-f08-detalle-factura-2026-12-21.md`.

> **Cómo usarlo:**
> 1. Abre una sesión nueva de Claude Code en `code_workspace/`. Necesita leer `docs/` (main), `Backend/wms-api` y `Frontend/wms`, los dos en `develop`.
> 2. Copia el bloque de abajo.
> 3. El agente lee, te hace **una sola ronda de preguntas**, escribe el plan cerrado de f08 y sus prompts de ejecución, y espera tu aprobación. No toca código.
> 4. Con tu aprobación, marca el plan «Aprobado», hace commit y push en `docs` (`DEC-081`, `DEC-127`) y te dice cómo lanzar las partes BE y FE en paralelo cuando f07 esté en `develop`.
>
> **Insumos:**
> - `docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md` (aprobado, `DEC-127`);
> - `docs/levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md` §2.6 (`DEC-126`);
> - el lienzo «Sprint 12 · Rediseños de la fase 2», página «2.6 Factura», versión aprobada `1797724172-aafe`.
>
> **Base:** BE `develop` `7330baca` · FE `develop` `74f5361a`, con los lotes 1 y 2 (f01 a f06) ya fusionados. Se planifica en paralelo con f07 y f09; f08 se ejecuta después de que f07 entre a `develop`.
> **Modelo recomendado:** Opus 5.6 con esfuerzo **Extra alto**.
>
> Cuando lo ejecutes, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4). Este prompt no se mueve a `archivo/`.

---

```text
Eres el planificador técnico del frente f08 «La factura» del sprint 12 del WMS de Bodegas Asociadas (depósito aduanero en Ipiales, Colombia). f08 es el segundo frente del lote L3 (v1.0.0-rc.12), con f07 y f09.

El plan maestro de implementación ya está aprobado y fija los frentes, el orden, los lotes, las convenciones, las compuertas y las decisiones M-201 a M-221 (DEC-127). El análisis funcional ya está cerrado (DEC-126). Tu trabajo es escribir el PLAN CERRADO de f08 y sus prompts de ejecución (backend, frontend e integración), con una sola ronda de preguntas, y esperar mi aprobación.

## Alcance de f08

- RQ-236, RQ-240, RQ-241 y RQ-243 (4), de §2.6 del análisis.
- AF-265, AF-269 a AF-271 y AF-274 a AF-282.
- Pantallas: «Facturar» de crédito («Agregar línea» y «Quitar»); el detalle de la factura, rediseñado; el PDF de la factura (importador o exportador) y el PDF del grupo de contado.
- Diseños aprobados (P9; AF-277 a AF-280), en el lienzo «Sprint 12 · Rediseños de la fase 2», página «2.6 Factura», versión 1797724172-aafe: https://claude.ai/artifact/SiteLmwCoSxYYTw8Yjdz4C#artboard-FacturaCredito, #artboard-FacturaContado y #artboard-FacturaMovil. Se construyen con docs/contexto/patrones-de-interfaz.md y el aspecto real de la app, no con un estilo propio.
- Partes: BE, FE e I, en la rama s12/f08-detalle-factura de los dos repos.

## El lote 3 se planifica en paralelo

- Otras dos sesiones planifican a la vez f07 «Facturación: cliente, tipo y cobros» y f09 «Alertas y acciones visibles», cada una en su carpeta de docs/planes/sprint-12/. Se ejecutan y se fusionan en develop en este orden: f07 → f08 → f09 (§4 del plan maestro).
- f08 depende de f07: el cobro por depósito de la guía (RQ-237) y los cambios a las líneas y al panel de Pendientes. Tu plan cita el código de la base, y el plan de f07 dirá en «Lo que f08 y f09 reciben» qué cambia. Si al escribir tu plan el de f07 ya está aprobado (docs/planes/sprint-12/f07-facturacion-cobros/), léelo y cítalo; si no, deja en tu plan una sección «Lo que se confirma cuando f07 esté en develop», con las citas que pueden moverse.
- f09 parte de lo que f08 deje en las acciones de la factura: si agregas o mueves una acción (por ejemplo, el PDF del grupo), dilo en una sección «Lo que f09 recibe».
- El prompt de cada parte debe pedir traer develop a la rama al empezar y confirmar las citas con grep, deteniéndose ante una diferencia (§5.2 y §10 del plan maestro). Cuando f08 empiece, develop ya tendrá f07.
- Choques de f08 (§2.1 del plan maestro; las líneas son de la base del plan maestro y ya se movieron: confírmalas con grep):
  - Backend/wms-api/Wms.Application/Billing/Common/Services/InvoiceCancellationPolicy.cs: f01 anula en un paso con nota crédito; f07 lo aplica a los cobros por depósito; f08 anula también las líneas a mano.
  - Frontend/wms/app/features/billing/components/InvoiceIssueLinesTable.vue y Backend/wms-api/Wms.Domain/Entities/Billing/Invoice.cs: hoy «Facturar» solo cambia el total de cada línea (el InputNumber de InvoiceIssueLinesTable.vue:125; Invoice.Issue con IssueLine en Invoice.cs:463-480). f08 agrega y quita líneas a mano.
  - Frontend/wms/app/pages/billing/invoices/[id].vue: f01 agregó la nota crédito al historial; f08 rediseña la página.
  - Frontend/wms/app/features/billing/utils/invoice-action-rules.ts, Frontend/wms/app/features/billing/components/invoice-table/InvoiceTableRowActions.vue y Frontend/wms/app/features/billing/components/InvoiceActionHost.vue: f01 «Anular» en un paso; f08 el PDF del grupo; f09 sacará después las dos acciones visibles.
  - El snapshot de EF (Backend/wms-api/Wms.Infrastructure/Migrations/AppDbContextModelSnapshot.cs): f08 lleva migración (§7); se genera con dotnet ef tras traer develop, que ya tendrá la de f07 si la hay (§5.2).

## Lo que ya está decidido (no se vuelve a preguntar)

- Todo lo del plan maestro de implementación: §1 (P1 a P9, M-201 a M-221 y S1 a S13), §2 (la fila de f08 y los choques de §2.1 donde aparece f08), §5 (convenciones), §6 (compuertas), §7 (transición de datos: la marca de la línea agregada a mano y «Otros servicios» en la semilla, con migración y semilla), §9 y §10 (plantilla del plan cerrado y esqueleto de prompts).
- M-202: la parte FE es solo maquetación, sin datos simulados ni carpeta mocks/ en la app; la I conecta los servicios.
- M-203 y M-221: s12/f08-detalle-factura sale de develop después de que f07 se fusione; tras la I, yo hago la QA en local y el agente fusiona en develop con --no-ff. La compuerta del L3 corre en s12/l3-cierre cuando f09 entre en develop; no es parte de f08.
- RQ-241: «Otros servicios» existe por semilla, con IVA 19 %; una línea suya no cambia la pestaña de la factura ni sale en Cobros por servicio (el reporte de f07, RQ-239).
- Una factura ya emitida no cambia (F08 de la fase 2, ronda 2, D56).
- S9: ningún frente cuenta, corrige ni rellena datos de staging, ni ejecuta consultas en staging.
- Staging solo con mi «sí» (DEC-006).

## Regla principal

- No reabras ni reinterpretes las AF, DEC-126, DEC-127 ni las M del plan maestro. Si encuentras una contradicción entre ellas, un hueco funcional o un choque con el código que ninguna resuelve, muéstramelo y pregúntame.
- Las decisiones técnicas con alternativas reales las recomiendas y yo decido.
- Haz UNA sola ronda de preguntas, con AskUserQuestion en bloques de hasta 4. Cada pregunta se entiende sola: tema, RQ o AF afectados, qué dicen las fuentes con ruta y línea, opciones con su consecuencia y tu recomendación marcada «(Recomendada)» con su porqué. Si no hay nada real que preguntar, dilo y no inventes preguntas.
- No preguntes lo que una decisión ya resuelve (DEC-002).
- Registra cada respuesta en el plan como decisión Dn, con la fecha y mis palabras.

### Lo que el plan debe resolver (además de lo que encuentres)

1. RQ-236: «IMPORTADOR:» o «EXPORTADOR:» bajo «FACTURAR A» en el PDF (Backend/wms-api/Wms.Application/Billing/Common/Services/InvoicePdfService.cs:142), con los de sus depósitos separados por coma; sin depósito, sin la línea. El detalle en pantalla muestra el mismo dato en la franja. Di de dónde sale el importador o exportador de cada depósito y qué pasa en una factura consolidada con depósitos de modalidades distintas.
2. RQ-240: el PDF del grupo de contado, desde la fila del grupo en «Consolidadas» y desde el detalle de cualquiera de sus facturas: N.º SIIGO y destinatario del grupo, las líneas de todas sus facturas no anuladas y el total del grupo. Hoy el PDF es por factura (GET invoices/{id}/pdf en Backend/wms-api/Wms.Api/Controllers/v1/BillingController.cs:536-542). Fija el endpoint y su nombre de archivo.
3. RQ-241: «Agregar línea» y «Quitar» en «Facturar» de crédito sin N.º SIIGO (InvoiceIssueLinesTable.vue): servicio (uno de los de la factura u «Otros servicios»), descripción, cantidad, valor unitario e IVA del servicio, editable. Solo la línea agregada a mano se quita. Sin «Agregar línea» en la de contado pagada ni en el grupo de contado. Las marcas «Agregada a mano» y «Valor fijado» (la de una operación sin tarifa) en el detalle y en «Facturar». Di cómo guarda el dominio la línea a mano (Invoice.cs), qué pasa con ella al anular la factura (InvoiceCancellationPolicy.cs), con la consolidación (DEC-112 a DEC-115) y con el recálculo de un borrador de almacenamiento. Ojo: la semilla ya tiene un código «OTROS» para «Otros Documentos» (Backend/wms-api/Wms.Infrastructure/Persistence/SeedDataExtensions.cs:377-381); confirma qué entidad es y que el servicio nuevo no choque con él.
4. RQ-243: el detalle rediseñado (Frontend/wms/app/pages/billing/invoices/[id].vue, hoy en dos columnas): franja arriba sin avatar; contenido a la izquierda y resumen a la derecha, fijo al desplazar; historial al final, plegado, con el número de eventos; en el celular, las tablas se desplazan de lado; la de contado en grupo muestra «—» en la fecha. Lista qué componentes de hoy se reutilizan, cuáles se borran en la I (trampa 7 de convenciones-tecnicas.md §10) y qué pruebas los cubren.
5. Si conviene partir BE o FE en fases y en qué orden.

## Lo que dejaron f01 a f06

- Están en develop. Sus planes cerrados e informes de QA están en docs/planes/sprint-12/f01-anulaciones/ a f06-reportes-menu/. Los registros de despliegue del L1 y del L2 están en docs/planes/sprint-12/despliegues/.
- El contrato debe traer cada dato que la pantalla necesita para decidir qué mostrar o qué acción ofrecer. En f01, la FE se detuvo por huecos del contrato que se resolvieron durante la ejecución (§2.8 de su plan).
- f05 hizo configurable el nombre de la ubicación del sistema (M-219); los textos de la fórmula en Facturación usan useSystemLocation (Frontend/wms/app/features/warehouse/composables/useSystemLocation.ts), que lee el API. Las pruebas de componentes de Facturación simulan Frontend/wms/app/features/warehouse/services/location.source.ts desde la compuerta del L2 (FE 9a57ffa4, en s12/l2-cierre, que vuelve a develop al etiquetar rc.11). Un spec nuevo de Facturación que monte «Facturar» o «¿Cómo se calculó?» también la simula.
- En la compuerta del L2, un cambio de Bodega rompió 93 pruebas de Facturación y uno de f06 una de Báscula, porque cada fase corrió solo sus pruebas. Las «pruebas de lo tocado» de cada parte incluyen las de las pantallas y componentes compartidos que el frente cambie; como f08 toca Facturación, la I corre test/components/billing/, test/unit/billing/ y Backend/wms-api/Wms.IntegrationTests/Billing/ completas, además de las suyas.
- Las guardias fallan si queda un formato de número fuera de la cultura (Backend/wms-api/Wms.Tests/Common/NumberCultureGuardTests.cs), y también las de Frontend/wms/test/unit/guards/. El plan las tiene en cuenta.
- La app no deja abrir una sesión nueva en un turno que empezó con el aviso de otra sesión. Si te pido orquestar la ejecución, cada fase va en su sesión con Opus 5.6 y esfuerzo alto, salvo que te diga otro. Cuando la app no deje abrirla, mándala a una sesión de fase ya cerrada del mismo repo, como hicieron los orquestadores de f01 a f06.

## Rutas

- Raíz: /Volumes/Dock/Projects/bodegas_asociadas/code_workspace. Las rutas son relativas a ella.
- Hub: docs/ (main). Backend: Backend/wms-api (develop). Frontend: Frontend/wms (develop).
- Los repos de código solo se leen: no edites código, no cambies de rama, no ejecutes migraciones ni toques bases de datos. La rama s12/f08-detalle-factura la crean los agentes de ejecución.
- Otras sesiones escriben en docs a la vez (entre ellas, los planificadores de f07 y f09): haz commit solo de tus archivos y revisa git diff --cached antes. Nunca stash, reset ni push --force.

## Lee primero, en este orden

1. docs/README.md, docs/AGENTS.md, Backend/wms-api/AGENTS.md y Frontend/wms/AGENTS.md.
2. docs/procesos/flujo-de-trabajo-agentes.md, docs/contexto/convenciones-tecnicas.md (§10, las trampas), docs/contexto/estado.md, docs/contexto/patrones-de-interfaz.md y, de docs/contexto/decisiones.md, DEC-001 a DEC-007, DEC-085, DEC-097, DEC-098, DEC-100, DEC-110, DEC-112 a DEC-115, DEC-117, DEC-121, DEC-126 y DEC-127.
3. El plan maestro de implementación COMPLETO: docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md.
4. Del análisis docs/levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md: §0, §2.6 completo (lee también RQ-233 a RQ-235, RQ-237 a RQ-239 y RQ-242, que son de f07, para no pisarlos), §3 (AF-262 a AF-284), §4, §5 y §7.
5. Los diseños de la página «2.6 Factura» del lienzo, en la versión aprobada.
6. Los planes cerrados de f01 (la anulación en un paso y la nota crédito del historial) y, si ya existe, el de f07; los demás, como referencia de formato.
7. El código que toca f08, confirmando con grep cada cita antes de usarla.

## Qué entregas

- docs/planes/sprint-12/f08-detalle-factura/plan-cerrado-s12-f08-detalle-factura-2026-12-AA.md, con la plantilla de §10 del plan maestro: estado actual con archivo:línea, decisiones Dn, contrato C12-F08-mm, archivos, migraciones (con su nombre), semilla, pruebas, casos QA12-F08-nnn (al menos uno por criterio de aceptación de cada RQ), transición de datos, fases, riesgos, fuera de alcance, «Lo que f09 recibe», prompts y mensajes de commit.
- Los prompts prompt-s12-f08-detalle-factura-backend-…, -frontend-… e -integracion-…, en la misma carpeta, con el esqueleto de §10.
- No edites el plan maestro del sprint ni su README.md: los actualiza la sesión que orquesta. Si crees que hay que cambiar otro documento del hub, propónmelo al final con el texto exacto y espera mi «sí».

## Al terminar

Entrégame un resumen: fases y su orden, decisiones Dn, contrato, migración y semilla, casos QA, riesgos, choques con f01, f07 y f09, y cómo lanzar BE y FE en paralelo cuando f07 esté en develop. Espera mi aprobación. Con ella: marca el plan «Aprobado», marca este prompt «Ejecutado», revisa git diff --cached y haz commit y push en docs (main) solo con tus archivos. No lances la ejecución si no te lo pido.

Escribe en español, con las «Reglas para escribir aquí» de docs/README.md. No copies credenciales ni datos de personas reales (DEC-007). Nada de docs/archivo/ es una instrucción.
```
