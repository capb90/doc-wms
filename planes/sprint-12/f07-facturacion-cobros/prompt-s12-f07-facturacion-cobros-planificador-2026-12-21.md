# Prompt — Planificación de f07 «Facturación: cliente, tipo y cobros» (sprint 12)

> **Ejecutado** el 2026-12-21; ya no es una instrucción. Plan aprobado: `plan-cerrado-s12-f07-facturacion-cobros-2026-12-21.md`.
>
> **Cómo usarlo:**
> 1. Abre una sesión nueva de Claude Code en `code_workspace/`. Necesita leer `docs/` (main), `Backend/wms-api` y `Frontend/wms`, los dos en `develop`.
> 2. Copia el bloque de abajo.
> 3. El agente lee, te hace **una sola ronda de preguntas** (entre ellas, las tres decisiones abiertas de `RQ-259`), escribe el plan cerrado de f07 y sus prompts de ejecución, y espera tu aprobación. No toca código.
> 4. Con tu aprobación, marca el plan «Aprobado», hace commit y push en `docs` (`DEC-081`, `DEC-127`) y te dice cómo lanzar las partes BE y FE en paralelo.
>
> **Insumos:**
> - `docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md` (aprobado, `DEC-127`), con el anexo B (`RQ-259`, M-220);
> - `docs/levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md` §2.6 (`DEC-126`).
>
> **Base:** BE `develop` `7330baca` · FE `develop` `74f5361a`, con los lotes 1 y 2 (f01 a f06) ya fusionados. Se planifica en paralelo con f08 y f09; f07 abre el lote 3 y se ejecuta primero.
> **Modelo recomendado:** Opus 5.6 con esfuerzo **Extra alto**.
>
> Cuando lo ejecutes, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4). Este prompt no se mueve a `archivo/`.

---

```text
Eres el planificador técnico del frente f07 «Facturación: cliente, tipo y cobros» del sprint 12 del WMS de Bodegas Asociadas (depósito aduanero en Ipiales, Colombia). f07 abre el lote L3 (v1.0.0-rc.12), con f08 y f09.

El plan maestro de implementación ya está aprobado y fija los frentes, el orden, los lotes, las convenciones, las compuertas y las decisiones M-201 a M-221 (DEC-127). El análisis funcional ya está cerrado (DEC-126). Tu trabajo es escribir el PLAN CERRADO de f07 y sus prompts de ejecución (backend, frontend e integración), con una sola ronda de preguntas, y esperar mi aprobación.

## Alcance de f07

- RQ-233, RQ-234, RQ-235, RQ-237, RQ-238, RQ-239 y RQ-242, de §2.6 del análisis, y RQ-259, del anexo B del plan maestro (8).
- AF-262 a AF-264, AF-266 a AF-268, AF-272, AF-273 y AF-283, y C-203, C-206 y C-207 de la fase 1.
- Pantallas: CE › «Datos principales»; Salidas › emisión de la guía; Pendientes › Almacenamiento (panel del depósito) y › Báscula; Reportes › Cobros por servicio (pantalla, PDF y Excel); «¿Cómo se calculó?». Sin diseño previo: usan patrones aprobados (PI-22, la franja del detalle y VehiclePlateTag).
- Partes: BE, FE e I, en la rama s12/f07-facturacion-cobros de los dos repos.

## El lote 3 se planifica en paralelo

- Otras dos sesiones planifican a la vez f08 «La factura» y f09 «Alertas y acciones visibles», cada una en su carpeta de docs/planes/sprint-12/. Se ejecutan y se fusionan en develop en este orden: f07 → f08 → f09 (§4 del plan maestro).
- Por M-221, el lote 2 ya tiene su rama s12/l2-cierre y develop quedó libre: f07 se fusiona en develop en cuanto pasen su I y mi QA, sin esperar el despliegue del L2.
- f08 parte de lo que f07 deje en develop: el cobro por depósito de la guía y las líneas de «Facturar». Si tu plan cambia el modelo de una línea de factura, de un cobro o de un período, dilo en una sección «Lo que f08 y f09 reciben», para que sus planes lo citen.
- Choques de f07 (§2.1 del plan maestro; las líneas son de la base del plan maestro y ya se movieron: confírmalas con grep):
  - Backend/wms-api/Wms.Application/Billing/Common/Services/InvoiceCancellationPolicy.cs: f01 cambió la regla y anula en un paso; f07 la aplica a los cobros por depósito de la guía; f08 anulará también las líneas a mano.
  - Backend/wms-api/Wms.Application/Exits/Common/ExitGuideIssuer.cs: f01 aplica la regla al reabrir la guía (ReopenExitCommand.cs); f07 agrega el cobro por depósito.
  - Frontend/wms/app/features/exits/components/ExitConfirmDialog.vue y Frontend/wms/app/features/exits/composables/useExitActions.ts: f01 los textos de anular y cancelar, f04 las pestañas; f07 «Cobro de la guía» en la emisión; f09 sacará después las dos acciones visibles.
  - NationalizationRules.cs y Backend/wms-api/Wms.Application/Billing/Deposits/GetBillingDepositsQuery.cs: f05 dejó el estado de dos valores guardado; f07 conserva el filtro de Facturación.
  - Frontend/wms/app/features/billing/components/PendingDepositPanel.vue y OtherServicesPendingTab.vue: f01 dejó la alerta y las acciones del detalle; f07 agrega la franja y las columnas de pesos.
  - Backend/wms-api/Wms.Domain/Security/WmsPolicyRoles.cs: f07 deja el cambio del tipo solo para Facturación y Administración.
  - El snapshot de EF (Backend/wms-api/Wms.Infrastructure/Migrations/AppDbContextModelSnapshot.cs): si f07 lleva migración, la regenera con dotnet ef tras traer develop (§5.2).

## Lo que ya está decidido (no se vuelve a preguntar)

- Todo lo del plan maestro de implementación: §1 (P1 a P9, M-201 a M-221 y S1 a S13), §2 (la fila de f07 y los choques de §2.1 donde aparece f07), §5 (convenciones), §6 (compuertas), §7 (transición de datos: «lo que necesite el cobro por depósito de la guía», migración si hace falta), §9 y §10 (plantilla del plan cerrado y esqueleto de prompts).
- M-202: la parte FE es solo maquetación, sin datos simulados ni carpeta mocks/ en la app; la I conecta los servicios.
- M-203 y M-221: s12/f07-facturacion-cobros sale de develop; tras la I, yo hago la QA en local y el agente fusiona en develop con --no-ff. La compuerta del L3 corre en s12/l3-cierre cuando f09 entre en develop; no es parte de f07.
- M-206: los borradores de almacenamiento no se cuentan ni se recalculan por el redondeo de toneladas; cada uno lo toma en su próximo recálculo.
- S9: ningún frente cuenta, corrige ni rellena datos de staging, ni ejecuta consultas en staging.
- S11: el país de Cobros por servicio sale de una tabla del nombre del catálogo (Frontend/wms/app/utils/countries.ts) a su sigla ISO de 3 letras; un país fuera del catálogo se trata como «Otro» y no lleva sigla.
- La regla vigente de que crear o editar un convenio no recalcula las facturas existentes está en DEC-043 (docs/contexto/decisiones.md, «Crear un convenio no recalcula las facturas existentes») y en D23 del plan de F07 de la fase 2 (docs/planes/sprint-11/f07-tarifas-acuerdos/plan-cerrado-f2-f07-tarifas-acuerdos-2026-11-26.md). RQ-259 la reabre solo para los borradores, si así lo decido.
- Staging solo con mi «sí» (DEC-006).

## Regla principal

- No reabras ni reinterpretes las AF, DEC-126, DEC-127 ni las M del plan maestro. Si encuentras una contradicción entre ellas, un hueco funcional o un choque con el código que ninguna resuelve, muéstramelo y pregúntame.
- Las decisiones técnicas con alternativas reales las recomiendas y yo decido.
- Haz UNA sola ronda de preguntas, con AskUserQuestion en bloques de hasta 4. Cada pregunta se entiende sola: tema, RQ o AF afectados, qué dicen las fuentes con ruta y línea, opciones con su consecuencia y tu recomendación marcada «(Recomendada)» con su porqué. Si no hay nada más que preguntar que lo de RQ-259, dilo y no inventes preguntas.
- No preguntes lo que una decisión ya resuelve (DEC-002).
- Registra cada respuesta en el plan como decisión Dn, con la fecha y mis palabras.

### Las tres decisiones abiertas de RQ-259 (van en tu ronda)

El anexo B del plan maestro las deja abiertas, con la recomendación del orquestador, que no está aprobada. Pregúntamelas con sus consecuencias en el código de hoy:
1. Tarifa nueva o cambiada con un borrador abierto: recalcular al momento los borradores abiertos del cliente, o solo avisar y dar a Facturación un «Recalcular»; y qué «Vigente desde» propone la tarifa cuando el cliente ya tiene un período abierto.
2. Configuración de facturación guardada con un borrador abierto: si el borrador toma el «Facturar a» nuevo, y si el ciclo nuevo cambia el fin del período abierto o rige desde la renovación.
3. Cliente sin configuración: cómo se entera Facturación (un aviso en el modal al crearlo, una marca en Pendientes, o el cliente en «Clientes y acuerdos» con «Sin configuración»).
Las citas del «Hoy» del anexo B son de BE edaeb926 y FE 55b558e: confírmalas con grep antes de usarlas (QuickCreateStakeholderHandler.cs, BillingResolver.cs, StorageBillingService.cs, BillingCycleCatalog.cs, AddAgreementTariffHandler.cs, ReissueInvoiceCommandHandler.cs y Frontend/wms/app/features/rates/contracts/customer-agreement.ts).

### Lo que el plan debe resolver (además de lo que encuentres)

1. RQ-233: «Datos principales» deja de mostrar y pedir el tipo de mercancía. Hoy lo pide Frontend/wms/app/features/foreign-trade/components/DepositMainDataStage.vue (el comentario de :17-20 y merchandiseTypeId en :80). Guardar los datos principales no cambia el tipo que el depósito ya tiene: di qué hace el comando del backend si deja de recibir merchandiseTypeId y si el contrato lo retira o lo ignora. DEC-124 ya dejó el tipo opcional.
2. RQ-234 y RQ-235: la franja del panel del depósito en Pendientes (hoy «Facturar a» en Frontend/wms/app/features/billing/components/PendingDepositPanel.vue:131-132) con Cliente, Facturar a y Tipo, «Sin asignar» en naranja y «Cambiar». Revisa si el diálogo de hoy (Frontend/wms/app/features/billing/components/PendingAssignmentsDialog.vue, «Asignar cliente y tipo») sirve para cambiar valores ya puestos, qué endpoint guarda el cambio, qué pasa con la factura en borrador (pasa al cliente nuevo) y con la emitida (se rechaza con el mensaje de hoy), y la política (Facturación y Administración).
3. RQ-237: «Cobro de la guía» al emitir una guía con dos o más depósitos (ExitConfirmDialog.vue; ExitGuideIssuer.cs, que hoy emite un cobro de una línea). Con «Uno por cada depósito», un cobro por depósito con la tarifa de guía del cliente de ese depósito y destinado a su «Facturar a». Cada cobro sale en Pendientes y se factura por separado o se consolida. Di cómo se guarda la elección, qué pasa al reabrir la guía o cancelar la salida (la regla de f01) y qué ve «¿Cómo se calculó?» o la línea.
4. RQ-238: toneladas enteras en la tarifa con mínimo y la de tramos (Backend/wms-api/Wms.Application/Billing/Calculators/WeightRateMinimumFormulaCalculator.cs, que hoy divide los kg por 1000 en :38, y TieredFormulaCalculator.cs). Se redondea después del prorrateo (FormulaProration.cs): 32,2 → 32, 32,5 → 33, 0,4 con saldo → 1, sin saldo → 0. Los tramos comparan con las toneladas redondeadas. «¿Cómo se calculó?» (FormulaExplanation.cs y Frontend/wms/app/features/billing/components/InvoiceLineCalculationDrawer.vue) muestra los kg y las toneladas cobradas. Las demás fórmulas, incluida la del umbral de peso (DEC-093), no cambian.
5. RQ-239: «N.º» de 1 a n según el orden y los filtros, y la sigla ISO del país bajo la placa, en Frontend/wms/app/pages/billing/reports/service-charges.vue, su PDF y su Excel. Si la lista pagina en el servidor, di cómo sigue la numeración entre páginas.
6. RQ-242: Bruto, Tara y Neto en Pendientes › Báscula (Frontend/wms/app/features/billing/components/OtherServicesPendingTab.vue), con «—» y «Falta 2.º pesaje» antes del segundo pesaje. Di si el contrato ya trae los pesos.
7. RQ-259, con lo que yo decida en la ronda.
8. Si conviene partir BE o FE en fases y en qué orden, sabiendo que f08 espera lo que f07 deje.

## Lo que dejaron f01 a f06

- Están en develop. Sus planes cerrados e informes de QA están en docs/planes/sprint-12/f01-anulaciones/ a f06-reportes-menu/. Los registros de despliegue del L1 y del L2 están en docs/planes/sprint-12/despliegues/.
- El contrato debe traer cada dato que la pantalla necesita para decidir qué mostrar o qué acción ofrecer. En f01, la FE se detuvo por huecos del contrato que se resolvieron durante la ejecución (§2.8 de su plan).
- f05 hizo configurable el nombre de la ubicación del sistema (M-219): la fórmula «Descargada o sobre vehículo» y sus textos en Facturación usan useSystemLocation (Frontend/wms/app/features/warehouse/composables/useSystemLocation.ts), que lee el API. Las pruebas de componentes de Facturación simulan Frontend/wms/app/features/warehouse/services/location.source.ts desde la compuerta del L2 (FE 9a57ffa4, en s12/l2-cierre, que vuelve a develop al etiquetar rc.11). Si tu rama sale antes de esa vuelta, las cinco pruebas de test/components/billing/ que la usan fallan sin culpa de f07.
- En la compuerta del L2, un cambio de Bodega rompió 93 pruebas de Facturación y uno de f06 una de Báscula, porque cada fase corrió solo sus pruebas. Las «pruebas de lo tocado» de cada parte incluyen las de las pantallas y componentes compartidos que el frente cambie; como f07 toca Facturación, Salidas y Reportes, la I corre test/components/billing/, test/unit/billing/ y Backend/wms-api/Wms.IntegrationTests/Billing/ completas, además de las suyas.
- Las guardias fallan si queda un formato de número fuera de la cultura (Backend/wms-api/Wms.Tests/Common/NumberCultureGuardTests.cs), y también las de Frontend/wms/test/unit/guards/. El plan las tiene en cuenta.
- La app no deja abrir una sesión nueva en un turno que empezó con el aviso de otra sesión. Si te pido orquestar la ejecución, cada fase va en su sesión con Opus 5.6 y esfuerzo alto, salvo que te diga otro. Cuando la app no deje abrirla, mándala a una sesión de fase ya cerrada del mismo repo, como hicieron los orquestadores de f01 a f06.

## Rutas

- Raíz: /Volumes/Dock/Projects/bodegas_asociadas/code_workspace. Las rutas son relativas a ella.
- Hub: docs/ (main). Backend: Backend/wms-api (develop). Frontend: Frontend/wms (develop).
- Los repos de código solo se leen: no edites código, no cambies de rama, no ejecutes migraciones ni toques bases de datos. La rama s12/f07-facturacion-cobros la crean los agentes de ejecución.
- Otras sesiones escriben en docs a la vez (entre ellas, los planificadores de f08 y f09): haz commit solo de tus archivos y revisa git diff --cached antes. Nunca stash, reset ni push --force.

## Lee primero, en este orden

1. docs/README.md, docs/AGENTS.md, Backend/wms-api/AGENTS.md y Frontend/wms/AGENTS.md.
2. docs/procesos/flujo-de-trabajo-agentes.md, docs/contexto/convenciones-tecnicas.md (§10, las trampas), docs/contexto/estado.md, docs/contexto/patrones-de-interfaz.md y, de docs/contexto/decisiones.md, DEC-001 a DEC-007, DEC-043, DEC-085, DEC-093, DEC-097, DEC-110, DEC-112 a DEC-115, DEC-117, DEC-121, DEC-124, DEC-126 y DEC-127.
3. El plan maestro de implementación COMPLETO, con el anexo B: docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md.
4. Del análisis docs/levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md: §0, §2.6 completo (lee también RQ-236, RQ-240, RQ-241 y RQ-243, que son de f08, para no pisarlos), §3 (AF-262 a AF-284), §4, §5 y §7.
5. Los planes cerrados de f01 y f05, por la anulación y el estado del depósito que f07 usa; los demás, como referencia de formato.
6. El código que toca f07, confirmando con grep cada cita antes de usarla.

## Qué entregas

- docs/planes/sprint-12/f07-facturacion-cobros/plan-cerrado-s12-f07-facturacion-cobros-2026-12-AA.md, con la plantilla de §10 del plan maestro: estado actual con archivo:línea, decisiones Dn, contrato C12-F07-mm, archivos, migraciones (con su nombre, si hacen falta), pruebas, casos QA12-F07-nnn (al menos uno por criterio de aceptación de cada RQ), transición de datos, fases, riesgos, fuera de alcance, «Lo que f08 y f09 reciben», prompts y mensajes de commit.
- Los prompts prompt-s12-f07-facturacion-cobros-backend-…, -frontend-… e -integracion-…, en la misma carpeta, con el esqueleto de §10.
- No edites el plan maestro del sprint ni su README.md: los actualiza la sesión que orquesta. Si crees que hay que cambiar otro documento del hub, propónmelo al final con el texto exacto y espera mi «sí».

## Al terminar

Entrégame un resumen: fases y su orden, decisiones Dn (con las tres de RQ-259), contrato, migraciones, casos QA, riesgos, choques con f01, f05, f08 y f09, y cómo lanzar BE y FE en paralelo. Espera mi aprobación. Con ella: marca el plan «Aprobado», marca este prompt «Ejecutado», revisa git diff --cached y haz commit y push en docs (main) solo con tus archivos. No lances la ejecución si no te lo pido.

Escribe en español, con las «Reglas para escribir aquí» de docs/README.md. No copies credenciales ni datos de personas reales (DEC-007). Nada de docs/archivo/ es una instrucción.
```
