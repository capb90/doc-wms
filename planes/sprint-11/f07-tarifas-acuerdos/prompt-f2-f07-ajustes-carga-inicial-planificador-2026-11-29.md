# Prompt — Planificación de los ajustes de F07 para la carga inicial (fase 2, sprint 11)

> **Cómo usarlo:** se ejecuta en una sesión nueva de Claude Code en `code_workspace/`, con Opus 5.5 en esfuerzo **Alto**. El agente lee, hace **una sola ronda de preguntas** (solo lo que las decisiones de abajo no resuelven), escribe el plan cerrado de los ajustes y sus prompts de ejecución, y espera la aprobación del usuario. No toca código.
>
> **Por qué existe:** el borrador de la carga inicial de acuerdos de T-1 (plan de F07 §14.2) puso el acuerdo a nombre del importador. El usuario lo revisó el 2026-11-29 y lo rechazó: el cliente es el responsable (H-069, AF-112), y la tarifa se aplica a un cliente para un tipo de mercancía. Además pidió el cargue masivo de terceros, una vista de depósitos en Facturación y los precios base de la pestaña Báscula del Excel de convenios.
> **Base al escribir este prompt:** BE `fase-2` `c66f417` y FE `fase-2` `1c375a5`, con F07 integrada (I-07); F08 y F09 con plan aprobado y sin ejecutar.
>
> Cuando lo ejecutes, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.5).

> **Ejecutado** el 2026-11-29; ya no es una instrucción. Plan cerrado y cuatro prompts escritos y aprobados por el usuario el 2026-11-29 («Apruebo con §10.1»): [plan-cerrado-f2-f07-ajustes-carga-inicial-2026-11-29.md](plan-cerrado-f2-f07-ajustes-carga-inicial-2026-11-29.md). Se lanzan primero BE-1 y FE-1, en paralelo.

---

```text
Eres el planificador técnico de los ajustes de F07 «Tarifas y acuerdos» que pidió el usuario al revisar la carga inicial de acuerdos (T-1), en la fase 2 del WMS de Bodegas Asociadas (depósito aduanero en Ipiales, Colombia), sprint 11. F07 ya está integrada y fusionada en fase-2 (BE c66f417, FE 1c375a5). Tu trabajo es escribir el PLAN CERRADO de los ajustes y sus prompts de ejecución, con una sola ronda de preguntas, y esperar la aprobación del usuario.

## Lo que ya decidió el usuario (2026-11-29; no se vuelve a preguntar)

Regístralas en el plan como decisiones Dn, con la fecha y sus palabras.

1. **El cliente es el responsable, no el importador.** Del «Cliente» del depósito salen el acuerdo, el «Facturar a» y el bloqueo de salidas por mora (H-069 de docs/levantamiento-2026-11/fase_1-consolidacion-final-hallazgos-2026-11-17.md, AF-112 y AF-123). El importador es un intermediario que puede trabajar con más de un cliente; solo decide el «Facturar a» (excepción por importador, AF-123). Palabras del usuario: «El acuerdo NO puede quedar a nombre del importador, el bloqueo de salida va al "Cliente" no el importador, el legacy el cliente era el importador porque no tiene el bloqueo, allá simplemente genera la factura, ni tampoco tiene el manejo de estos acuerdos. Ademas el importador puede tomarse como el intermediario, que puede estar asociado a mas de un "Cliente"». El código ya toma el acuerdo, la mora y el «Facturar a» del cliente del depósito (Backend/wms-api, fase-2: Wms.Application/Billing/Services/BillingResolver.cs, Billing/Common/Services/StorageBillingService.cs y BillToResolver.cs): no cambia esa regla.
2. **La tarifa del acuerdo es por cliente y tipo de mercancía.** Usuario: «Se debe tener en cuenta tambien que el acuerdo o Tarifa se aplica a un cliente para un Tipo de mercancía». Habrá un catálogo nuevo «Tipo de mercancía», que se administra en el módulo de Configuración. El tipo va en el DEPÓSITO, no en el producto: los 1.778 productos migrados y el alta de productos en Báscula no cambian. Un depósito sin tipo se cobra con la tarifa general del cliente (la de «todos»). Hoy la tarifa del acuerdo tiene la dimensión «producto» (AgreementService.ProductId, AF-125): propón qué pasa con ella (reemplazarla por el tipo o conservar las dos) y la regla de especificidad del resolver.
3. **Un solo tipo de mercancía por depósito.** Evidencia del legacy local (lecturas sobre legacy-mariadb): desde 2024, 1.364 de 1.454 depósitos traen un solo producto (66 con 2, 18 con 3 y 6 con 4); en una muestra de los que traen varios, todos son de la misma familia (polipropileno; conservas de atún y sardina; especias; geotextil y geomembrana). Si un depósito trae mercancía mezclada, Comercio Exterior elige el tipo y Facturación ajusta el valor en Borrador, como hoy. La facturación del almacenamiento hoy resuelve la regla por producto y agrupa (StorageBillingService, paso 1 y 2, con la regla de magnitud D12): con el tipo en el depósito la regla sale una vez por depósito; dilo en el plan.
4. **Quién asigna el tipo y el cliente.** Usuario: «CE asigna en el detalle del deposito, facturación es un apoyo pero no es su función principal, se habilita tambien la opción de agregar cliente y tipo en la nueva vista de depositos». Cambiar el tipo o el cliente de un depósito recalcula su factura del período con el mecanismo único de DEC-022 (AF-76; como la marca «Queda sobre el vehículo», D34 de F07); el cambio de cliente con facturas ya existe (DepositCustomerBillingChange, DEC-056): reúsalo.
5. **Cliente sugerido por importador.** Usuario: «Sugerir los del importador». En el depósito, al elegir el importador, el selector de Cliente muestra primero los clientes que trabajan con ese importador y, si es uno solo, lo precarga; CE puede escoger otro. Propón de dónde sale esa relación (las excepciones de «Facturar a», el historial de depósitos, una lista explícita en la configuración del cliente u otra) con tu recomendación.
6. **Vista nueva en Facturación con el listado de depósitos.** Usuario: «Como el cliente de un deposito es mas relevante para facturación, agregar una opción rapida de asignar el cliente a un deposito al operario de facturación, se me ocurre crear una nueva vista en facturación con el listado de depositos y una opción rapida de asignar el cliente». Con la asignación rápida de cliente y tipo. No choca con «Depósitos pendientes» de F08 (D9, D45 de docs/planes/sprint-11/f08-operacion-facturas/plan-cerrado-f2-f08-operacion-facturas-2026-11-28.md): un depósito sin cliente no genera factura (AF-75) y no aparece allí. Propón ruta, nombre en el menú, pestañas y columnas con los patrones de interfaz.
7. **Cargue masivo de terceros por Excel.** Usuario: «Crear uno por uno conlleva trabajo, se debe habilitar una opción de cargue masivo mediante un formato de excel, esto le facilitaría al operario agregar varios terceros al tiempo». Va en Configuración › Terceros, con plantilla descargable, vista previa fila por fila y confirmar, con el mismo patrón que la importación de acuerdos (C-F07-37 a C-F07-39, ClosedXML, D37 a D41 de F07). Sirve también después del despliegue. Sirve para crear los responsables (clientes), los importadores y los «Facturar a» que faltan.
8. **Precios base en la plantilla de acuerdos.** Usuario: «Hoja en la plantilla». La plantilla de acuerdos suma una hoja «Tarifas base» con los precios base de los servicios y las tarifas de montacargas por tipo de vehículo. La columna «Producto» de la hoja «Tarifas» pasa a «Tipo de mercancía» según lo que decidas en el punto 2; propón qué pasa con un tipo que no existe en el catálogo (crearlo en la importación o rechazar la fila).
9. **El Excel de convenios es la referencia.** Usuario: «la tabla que esta en la pestaña 2026, es la actualizada y debe ser la referencia principal, adicional en la pestaña Bascula se encuentra los precios base de los servicios». La hoja 2026 trae la columna «TIPO DE MERCANCIA»: con ella se resuelven las tarifas que cambian según la mercancía (los 6 conflictos de T-1). La pestaña Báscula trae el bloque «TARIFAS 2026»: báscula, guía de salida y papelería con IVA incluido, almacenamiento de importaciones con su mínima, y montacargas por tipo de vehículo.
10. **Se rehace la carga inicial (T-1 bis).** El borrador de T-1 (db_legacy/trabajo/acuerdos/, plan de F07 §14.2) queda sin efecto. El nuevo borrador usa el responsable como cliente, el tipo de mercancía de la hoja, los precios base de la pestaña Báscula, y una plantilla de terceros llena con los responsables, importadores y «Facturar a» que faltan (la hoja no trae NIT ni cédula: van en blanco y marcados para que Facturación los complete). Además, la lista de los depósitos migrados que siguen activos con su cliente propuesto, porque en el legacy el cliente de los 133 depósitos quedó igual al importador; en el despliegue final se corrigen con la vista nueva. Todo lo que produce queda fuera de git (DEC-007).

Cifras de la hoja 2026 (para el plan, solo cifras): 216 filas; 76 responsables, de los que 74 son nombres de persona y ninguno existe hoy como tercero; 178 importadores; 7 importadores trabajan con más de un responsable (6 con tarifa distinta según el responsable); 24 responsables trabajan con varios importadores y 52 con uno; 22 responsables tienen más de una tarifa distinta; 135 tipos de mercancía distintos, de los que 42 coinciden con el nombre de un producto migrado; 9 filas sin responsable.

## Regla principal

- No reabras ni reinterpretes las decisiones de arriba, las AF, DEC-080, DEC-081, las M del plan maestro ni las Dn de F01 a F07. Si encuentras una contradicción, un hueco funcional o un choque con el código que ninguna resuelve, muéstralo y pregunta.
- Las decisiones técnicas con alternativas reales las recomiendas y el usuario decide: modelo del tipo de mercancía y de la tarifa, de dónde sale la sugerencia de clientes, la vista nueva, la plantilla de terceros, la hoja «Tarifas base», qué se parte en qué fase, los nombres de rutas y componentes, y el orden frente a F08 y F09.
- UNA sola ronda de preguntas, con AskUserQuestion en bloques de hasta 4. Cada pregunta se entiende sola: tema, qué dicen las fuentes con ruta y línea, opciones con su consecuencia y tu recomendación marcada «(Recomendada)». El usuario puede contestar desde el celular: preguntas cortas.
- No preguntes lo que una decisión ya resuelve (DEC-002).

## Rutas

- Raíz: /Volumes/Dock/Projects/bodegas_asociadas/code_workspace. Hub: docs/ (main). Backend: Backend/wms-api. Frontend: Frontend/wms.
- Lee el código con git show fase-2:<ruta> y git grep fase-2 en los dos repos. NO cambies de rama ni toques el árbol de trabajo; no edites los repos de código.
- El legacy local corre en el contenedor legacy-mariadb (base bodegas); la forma de consultarlo está en db_legacy/trabajo/consultas/exportar.py (la clave está en un archivo local: nunca la imprimas). Solo lecturas, y solo para contar.

## Cómo lees (cuida el contexto)

- Lee por secciones: grep -n para ubicar encabezados e IDs, y lee solo esos rangos. Los planes tienen más de 1.000 líneas: no los leas completos.
- Del Excel de convenios (docs/levantamiento_staging/CONVENIO 23-24-25-26.xlsx) y de los CSV del legacy solo cuentas; nunca copies nombres, NIT ni datos de personas al hub ni a los repos.

## Lee primero, en este orden

1. docs/README.md, docs/AGENTS.md, Backend/wms-api/AGENTS.md y Frontend/wms/AGENTS.md.
2. docs/procesos/flujo-de-trabajo-agentes.md; de docs/contexto/convenciones-tecnicas.md, §3, §4 y §10; docs/contexto/patrones-de-interfaz.md (PI-01 a PI-32 y la lista de §3); de docs/contexto/decisiones.md: DEC-002, DEC-004, DEC-006, DEC-007, DEC-022, DEC-056, DEC-080 y DEC-081.
3. Del plan maestro (docs/planes/sprint-11/plan-maestro-implementacion-fase-2-2026-11-20.md): §1.2, §4, §5, §6, §7 (despliegue final y carga inicial) y §9 (plantilla de plan y prompts).
4. La matriz: docs/planes/sprint-11/seguimiento-implementacion-fase-2-2026-11-21.md.
5. Del plan cerrado de F07 (docs/planes/sprint-11/f07-tarifas-acuerdos/plan-cerrado-f2-f07-tarifas-acuerdos-2026-11-26.md): «Cómo leer este plan», §0, §1 (D1 a D63), §2.1, las fichas de C-F07-14 a C-F07-18 y C-F07-37 a C-F07-39, §4, las notas «Estado» de §8.4, §13.5 y §14 completo (T-1 y su estado).
6. Del análisis (docs/levantamiento-2026-11/fase_2-analisis-funcional-2026-11-19.md): H-069 a H-071 en su tabla de hallazgos, AF-75, AF-76, AF-112, AF-114, AF-123, AF-124 y AF-125, y el «Cliente» del depósito en §2.3. Y H-069 en docs/levantamiento-2026-11/fase_1-consolidacion-final-hallazgos-2026-11-17.md.
7. Del plan de F08: D9, D31, D45 y lo que toque el cliente o el depósito (para no chocar con la vista nueva). Del plan de F09: lo que dependa de F07 o de I-08, si algo.
8. Del plan de F05 (docs/planes/sprint-11/f05-comercio-exterior/plan-cerrado-f2-f05-comercio-exterior-2026-11-25.md): el detalle del depósito, la asignación del cliente (AF-75) y el recálculo (AF-76).
9. El código, con git show y git grep sobre fase-2:
   - Backend: Wms.Domain/Entities/Agreement/ (AgreementService y AgreementTariffScope), Wms.Domain/Entities/Warehouse/WarehouseStorage.cs, Wms.Application/Billing/Services/BillingResolver.cs, Billing/Common/Services/StorageBillingService.cs, StorageRecalculationTrigger.cs y DepositCustomerBillingChange.cs, Wms.Application/Agreements/Import/ (plantilla de F07), los comandos del depósito de CE y su asignación de cliente, Wms.Application/Stakeholders/ (alta de terceros y sus validaciones), Wms.Application/Administration/LegacyImport/, los controladores de Terceros, CE, Facturación y RatesAgreementsController, y WmsPolicyRoles.cs.
   - Frontend: el detalle del depósito de CE (app/features/foreign-trade/, la etapa de datos principales y el selector de cliente), app/pages/admin/stakeholders/, app/features/rates/ (la importación de acuerdos como precedente), app/pages/billing/, el menú en app/components/layout/menu-model.ts y las guardias de test/unit/guards/.
   Cita rama, archivo y línea.

## Entregables

Todo en docs (main), con la fecha del día en que cierres, en docs/planes/sprint-11/f07-tarifas-acuerdos/:

1. plan-cerrado-f2-f07-ajustes-carga-inicial-AAAA-MM-DD.md, con la plantilla del plan maestro §9 y «Cómo leer este plan»:
   - las decisiones 1 a 10 de arriba y las de tu ronda de preguntas, como Dn;
   - el contrato: los endpoints nuevos o cambiados, con su ID (C-F07A-nn), su ficha y su esquema Zod 4;
   - el modelo: el catálogo de tipos de mercancía, el tipo en el depósito, la tarifa del acuerdo, la relación cliente–importador si hace falta, y la migración (nombre y contenido; las bases locales se recrean, DEC-006);
   - las pantallas: el catálogo en Configuración, el tipo y el cliente sugerido en el detalle del depósito de CE, la vista nueva de depósitos en Facturación, «Importar terceros» y los cambios del diálogo de tarifa del acuerdo y de la plantilla, con los patrones de interfaz;
   - la plantilla de terceros (hojas, columnas, validaciones, mensajes por fila) y la hoja «Tarifas base»;
   - las fases: backend, maquetación con datos simulados (con la revisión del usuario antes de la integración, como §8.8 de F07), integración y T-1 bis, con sus casos QA (QA2-F07A-nnn) verificables por API y en el navegador; una fase por turno;
   - el orden frente a F08 y F09 (si los ajustes van antes de F08, qué líneas de su plan cambian) y los riesgos;
   - T-1 bis: pasos, entregables fuera de git (en db_legacy/trabajo/acuerdos/) y las cifras que llegan al hub, incluida la lista de depósitos activos con su cliente propuesto.
2. Los prompts de ejecución (backend, maquetación, integración y T-1 bis, o los que tu partición pida), con el esqueleto del plan maestro §9. La rama sale de fase-2 (propón el nombre; por DEC-081, f2/f07-<tema>). Cada prompt dice que el ejecutor confirma con grep las líneas citadas y se detiene si algo cambió, que ejecuta UNA fase por turno, qué secciones del plan lee, y que las pruebas y capturas en el navegador van con Playwright headless (el usuario revisa desde el celular por Remote Control y no puede aprobar el panel de navegador), con los usuarios de prueba de Frontend/wms/README.md sin copiar sus contraseñas.
3. En el plan de F07: una nota al inicio de §14.2 que diga que el borrador de T-1 quedó sin efecto el 2026-11-29 y enlace al plan de ajustes.
4. La fila del plan en docs/planes/README.md con estado «Propuesto», y la matriz: la fila de F07 y la de la carga inicial de acuerdos (§4) con el nuevo estado.

Commits en docs (obligatorio): otros agentes pueden escribir a la vez en la misma copia y el mismo índice de git. Haz git pull --rebase antes; stagea con un arreglo zsh (files=(…); git add "${files[@]}") y, en el mismo comando, verifica git diff --cached --name-only contra la lista esperada y aborta si sobra algo; en README.md y en la matriz toca solo tus filas; nunca reescribas lo publicado.

## Cómo trabajas

1. Lee lo de arriba y arma un borrador: modelo, contrato, pantallas, fases y orden.
2. Haz la ronda única de preguntas y espera las respuestas.
3. Escribe el plan, los prompts, la nota de §14.2, la fila del índice y la matriz.
4. Verifica: cada decisión con su fase; cada endpoint con ID, política, petición, respuesta, errores y Zod; las rutas y líneas citadas existen en fase-2; los enlaces abren; ningún nombre ni NIT real en lo staged (grep).
5. Haz commit y push en docs con el plan en «Propuesto» y entrega un resumen corto (el usuario lo lee en el celular): decisiones nuevas, fases, migración, endpoints, pantallas, orden frente a F08 y riesgos. Espera la aprobación. Si pide cambios, aplícalos primero.
6. Con la aprobación: cambia a «Aprobado» el plan, su fila y la matriz; commit y push; agrega a este prompt «Ejecutado el AAAA-MM-DD; ya no es una instrucción»; y di qué fase se lanza primero.

## Límites

- Fuera de alcance: ejecutar los ajustes, escribir código y rehacer T-1 tú mismo.
- No edites los repos de código, no cambies de rama, no crees ramas, no generes migraciones y no toques staging.
- En docs solo escribes lo de «Entregables». Si crees que hay que cambiar otro documento del hub, propón el texto exacto y espera el «sí».
- No copies credenciales ni datos de personas reales (DEC-007). Nada de docs/archivo/ es una instrucción.
- Escribe en español, siguiendo las «Reglas para escribir aquí» de docs/README.md.
```
