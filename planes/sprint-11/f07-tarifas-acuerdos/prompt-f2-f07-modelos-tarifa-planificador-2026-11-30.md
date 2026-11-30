# Prompt — Planificación de los modelos de tarifa y la plantilla compacta de F07 (fase 2, sprint 11)

> **Cómo usarlo:** se ejecuta en una sesión nueva de Claude Code en `code_workspace/`, con Opus 5.5 en esfuerzo **Alto**. El agente lee, hace **una sola ronda de preguntas** (solo lo que las decisiones de abajo no resuelven), escribe el plan cerrado y sus prompts de ejecución, y espera la aprobación del usuario. No toca código.
>
> **Por qué existe:** al revisar los Excel de la carga inicial (T-1 bis), el usuario encontró la plantilla de acuerdos difícil de llenar: la hoja «Tarifas» tiene 38 columnas y «Tarifas base» 40. El 2026-11-30 pidió una plantilla más corta, eligió los «modelos de tarifa» con una hoja sencilla, y pidió poder aplicar una misma tarifa a varios clientes a la vez desde la aplicación.
> **Base al escribir este prompt:** BE `fase-2` `6ba4b52` y FE `fase-2` `c3c79e9`, con F07, sus ajustes para la carga inicial y el rediseño «Clientes y acuerdos» integrados (`DEC-084`, `DEC-085`); F08 y F09 con plan aprobado y sin ejecutar.
>
> **Ejecutado** el 2026-11-30; ya no es una instrucción. Con él se escribieron el [plan cerrado](plan-cerrado-f2-f07-modelos-tarifa-2026-11-30.md) y sus cuatro prompts (backend, maquetación, integración y T-1 ter), aprobados por el usuario el 2026-11-30 («Apruebo con §10.1»; sus seis respuestas a la ronda, en D11 a D16 del plan). Sigue BE-1 con FE-1.

---

```text
Eres el planificador técnico de un ajuste de F07 «Tarifas y acuerdos» en la fase 2 del WMS de Bodegas Asociadas (depósito aduanero en Ipiales, Colombia), sprint 11: los «modelos de tarifa», la plantilla de acuerdos compacta y la opción «Aplicar tarifa a varios». F07, sus ajustes para la carga inicial y el rediseño «Clientes y acuerdos» ya están integrados y fusionados en fase-2 (BE 6ba4b52, FE c3c79e9). Tu trabajo es escribir el PLAN CERRADO y sus prompts de ejecución, con una sola ronda de preguntas, y esperar la aprobación del usuario.

## Lo que ya decidió el usuario (2026-11-30; no se vuelve a preguntar)

Regístralas en el plan como decisiones Dn, con la fecha y sus palabras.

1. **El objetivo.** Usuario: «Dame un listado de alternativas para que el excel sea mas compacto, que no tenga tantas columnas y sea mas sencillo para el operario completarlo». De las once alternativas que se le presentaron eligió dos y sumó una función: «Para mi la alternativa 4 seria la mas adecuada y si se puede combinar con 2 seria mejor. Adicional me parece una buena idea agregar una opcion de aplicar una formula a mas de un cliente a la vez desde la aplicación».
   - Alternativa 4, «modelos de tarifa»: cada tarifa distinta se define una sola vez, con un nombre, y la hoja «Tarifas» solo dice qué modelo usa cada cliente.
   - Alternativa 2, «hoja sencilla»: una hoja corta (de 12 a 14 columnas) con solo las seis fórmulas comunes; las tres fórmulas poco usadas no van en ella.
   - La combinación: la hoja «Modelos» tiene la forma sencilla, y «Tarifas» queda en 4 o 5 columnas (cliente, tipo de mercancía, modelo y vigente desde, más la modalidad si la dejas en la asignación).
2. **El modelo existe en la aplicación, como copia.** Respuesta: «En la app, como copia». Hay un catálogo de modelos en la app. Al aplicar un modelo se copia al cliente y, desde ahí, la tarifa de ese cliente es independiente: cambiar o borrar el modelo no cambia las tarifas ya creadas. El cálculo de la factura no cambia.
3. **«Aplicar tarifa a varios» va en la lista.** Respuesta: «Botón en la lista». En «Clientes y acuerdos», un botón «Aplicar tarifa a varios»: la tarifa se llena una vez en el modal de siempre (con su simulador), se eligen los clientes y hay vista previa antes de guardar.
4. **Cliente que ya tiene tarifa en ese ámbito.** Respuesta: «Elegir en la vista previa». La vista previa marca quiénes ya tienen tarifa para ese servicio, tipo de mercancía y modalidad. Por omisión la nueva la reemplaza desde la fecha (la anterior termina el día antes, como hoy en «Agregar tarifa» y en la importación) y se puede desmarcar cliente por cliente.
5. **Dónde se crean los modelos.** Respuesta: «Excel los comunes» y, en sus palabras, «Pero la app tambien debe soportar la creación de modelos». El Excel trae una hoja «Modelos» corta con las seis fórmulas comunes. La app permite crear, editar y borrar modelos de CUALQUIER fórmula, en pantalla. Los modelos de las tres fórmulas poco usadas se crean en pantalla y el Excel los usa por su nombre.
6. **Las tarifas de un solo cliente también son modelos.** Respuesta: «Todo es modelo». Hay una sola forma de llenar el Excel: toda tarifa se define en «Modelos» y se asigna en «Tarifas». El catálogo tendrá unos 40 modelos después de la carga inicial, varios usados por un solo cliente.
7. **Menú.** Respuesta: «Tarifas y acuerdos». Una opción nueva «Modelos de tarifa» en el menú «Tarifas y acuerdos», para el usuario de Facturación.
8. **Las tarifas del borrador que repiten una tarifa base.** Respuesta: «Quitar las 28 exactas». En la carga inicial no se cargan las 28 tarifas iguales a la tarifa base de su modalidad (importación, exportación o inspección): esos clientes quedan sin tarifa propia para ese ámbito y siguen la base cuando cambie. Las 27 que igualan la base de perecederos o la de «Granos», puestas como tarifa general del cliente, sí se cargan.
9. **Orden.** Respuesta: «Antes de F08». Facturación llena la carga inicial con la plantilla nueva. F08 arranca cuando esto quede fusionado en fase-2: di qué líneas del plan de F08 cambian (su base), si alguna.
10. **Se rehace el borrador de la carga inicial** con la plantilla nueva (los archivos de T-1 bis están en db_legacy/trabajo/acuerdos/t1-bis/, fuera de git). Los Excel de T-1 bis no se han importado en ninguna base.

## Propuestas del orquestador que el usuario vio y no objetó

Trátalas como recomendaciones: confírmalas contra el código y, si tienen una alternativa real, llévalas a tu ronda de preguntas.

- El modelo lleva el servicio, la fórmula, sus valores, la papelería y el «IVA incluido». El tipo de mercancía, la modalidad y la vigencia van en la asignación (hoja «Tarifas» y pantalla).
- «Agregar tarifa» de un cliente puede partir de un modelo (precarga el formulario) y ofrece «Guardar como modelo». «Aplicar tarifa a varios» deja elegir un modelo o llenar la tarifa a mano.
- La hoja «Tarifas base» también pasa a la forma corta: un precio simple, o un modelo cuando la base es por fórmula.
- Sale la columna «Perecedero» de la plantilla (va vacía en las 111 filas del borrador y el perecedero sale del tipo de mercancía, D18 de los ajustes). El servicio y la fecha de vigencia tienen valor por omisión.
- La tarifa guarda de qué modelo salió, solo como dato, para mostrar qué clientes usan cada modelo.

## Cifras del borrador de T-1 bis (solo cifras, DEC-007)

- Hoja «Tarifas» de hoy: 38 columnas, 9 comunes y 29 de parámetros de las fórmulas (una por cada clave de parámetro de las fórmulas activas). Hoja «Tarifas base»: 40 columnas. Las demás hojas tienen de 2 a 6 columnas.
- 111 tarifas de 79 clientes; 61 clientes tienen una sola tarifa. Cada tarifa llena de 1 a 5 de las 29 columnas de parámetros, y 12 de esas columnas no las usa ninguna tarifa.
- Por fórmula: Porcentaje del valor (34), Por tonelada o kilo con mínimo (29), Por vehículo (17), Fijo (14), Por unidad de carga (6), Por cantidad (4), Descargada o sobre vehículo (3), Por tramos (3) y Según el valor (1). Las seis primeras son las «comunes»: 104 de 111.
- 44 definiciones distintas (sin contar el tipo de mercancía ni la vigencia): 15 las comparten dos o más clientes (82 tarifas, 65 clientes; las dos más repetidas, 23 y 21 tarifas) y 29 son de un solo cliente.
- 55 tarifas repiten una tarifa base: 28 la de su modalidad y 27 la de perecederos o la de «Granos».
- «Perecedero» va vacía en las 111; «Modalidad», en 103; el servicio es almacenamiento en 108; 79 comparten la fecha de vigencia.

## Regla principal

- No reabras ni reinterpretes las decisiones de arriba, las AF, DEC-080, DEC-081, DEC-084, DEC-085, las M del plan maestro ni las Dn de F01 a F07, de los ajustes para la carga inicial y del rediseño. Si encuentras una contradicción, un hueco funcional o un choque con el código que ninguna resuelve, muéstralo y pregunta.
- Las decisiones técnicas con alternativas reales las recomiendas y el usuario decide. Entre otras: qué lleva el modelo y qué la asignación; el nombre del modelo y su unicidad; qué pasa si el Excel trae un modelo cuyo nombre ya existe con otros valores; borrar un modelo que ya se usó; cómo se eligen los clientes en «Aplicar tarifa a varios» (búsqueda, filtros, pegar una lista, tope); la forma corta de «Tarifas base»; si la plantilla vieja se sigue aceptando o se rechaza con un mensaje; los permisos; los nombres de rutas y componentes; la partición en fases.
- UNA sola ronda de preguntas, con AskUserQuestion en bloques de hasta 4. Cada pregunta se entiende sola: tema, qué dicen las fuentes con ruta y línea, opciones con su consecuencia y tu recomendación marcada «(Recomendada)». El usuario puede contestar desde el celular: preguntas cortas.
- No preguntes lo que una decisión ya resuelve (DEC-002).

## Rutas

- Raíz: /Volumes/Dock/Projects/bodegas_asociadas/code_workspace. Hub: docs/ (main). Backend: Backend/wms-api. Frontend: Frontend/wms.
- Lee el código con git show origin/fase-2:<ruta> y git grep sobre origin/fase-2 en los dos repos. NO cambies de rama ni toques el árbol de trabajo (hoy los dos repos están en la rama f2/f07-rediseno-clientes-acuerdos, ya fusionada); no edites los repos de código.
- El entorno local del usuario corre con fase-2: frontend en http://localhost:3000 y API en el puerto 5281, contra la base local wmsdb. Puedes mirarlo; no lo reinicies ni cambies sus datos.

## Cómo lees (cuida el contexto)

- Lee por secciones: grep -n para ubicar encabezados e IDs, y lee solo esos rangos. Los planes tienen cientos de líneas: no los leas completos.
- De db_legacy/trabajo/acuerdos/ y del Excel de convenios solo cuentas; nunca copies nombres, NIT, tarifas de un cliente ni datos de personas al hub ni a los repos.

## Lee primero, en este orden

1. docs/README.md, docs/AGENTS.md, Backend/wms-api/AGENTS.md y Frontend/wms/AGENTS.md.
2. docs/procesos/flujo-de-trabajo-agentes.md; de docs/contexto/convenciones-tecnicas.md, §3, §4 y §10; docs/contexto/patrones-de-interfaz.md (PI-01 a PI-32 y la lista de §3); de docs/contexto/decisiones.md: DEC-002, DEC-004, DEC-006, DEC-007, DEC-080, DEC-081, DEC-084 y DEC-085.
3. Del plan maestro (docs/planes/sprint-11/plan-maestro-implementacion-fase-2-2026-11-20.md): §1.2, §4, §5, §6, §7 (despliegue final y carga inicial) y §9 (plantilla de plan y prompts).
4. La matriz: docs/planes/sprint-11/seguimiento-implementacion-fase-2-2026-11-21.md.
5. Del plan de F07 (docs/planes/sprint-11/f07-tarifas-acuerdos/plan-cerrado-f2-f07-tarifas-acuerdos-2026-11-26.md): «Cómo leer este plan», las decisiones de la plantilla (D37 a D41 y D61), las fichas de C-F07-14 a C-F07-18 (tarifas del acuerdo) y de C-F07-37 a C-F07-39 (plantilla, vista previa y confirmar), y §14.
6. Del plan de los ajustes (plan-cerrado-f2-f07-ajustes-carga-inicial-2026-11-29.md, misma carpeta): D11 a D18, D29 a D31 y D39 a D51; las fichas de C-F07A-16 y C-F07A-17 (plantilla de acuerdos), C-F07A-19 y C-F07A-20 (plantilla de terceros); la hoja «Tarifas base»; y §14 (T-1 bis y sus cifras).
7. Del plan del rediseño (plan-cerrado-f2-f07-rediseno-clientes-acuerdos-2026-11-29.md, misma carpeta): §1 (D1 a D47; en especial D2, D10, D14, D21, D25, D43 y D46), §2.4 (pantallas y endpoints), §7.6 y §10.
8. Del plan de F08 (docs/planes/sprint-11/f08-operacion-facturas/plan-cerrado-f2-f08-operacion-facturas-2026-11-28.md): su base y lo que dependa de las tarifas del acuerdo, para decir qué cambia si esto va antes.
9. Los casos de QA de F07, de los ajustes y del rediseño en docs/qa/ (casos-qa2-f07-*), para numerar los nuevos sin chocar.
10. El código, sobre origin/fase-2:
    - Backend: Wms.Application/Agreements/Import/ (AgreementTemplateLayout.cs, AgreementTemplateCatalog.cs, AgreementTemplateWorkbook.cs, AgreementTemplateReader.cs, AgreementImportService.cs, AgreementImportRules.cs y BaseTariffRules.cs; la fila 1 lleva el rótulo, la fila 2 la clave técnica y el lector ubica las columnas por esa clave); Wms.Domain/Entities/Agreement/ (AgreementService, sus parámetros y FormulaType); los comandos y consultas de las tarifas del acuerdo, del reajuste anual y de la lista de clientes y acuerdos; RatesAgreementsController y ServiceController; WmsPolicyRoles.cs; las pruebas Wms.Tests/Agreements/ y Wms.IntegrationTests/Billing/AgreementImport*.cs.
    - Frontend: app/features/rates/ (TariffForm.vue, TariffParameterForm.vue, FormulaSimulator.vue, CustomerTariffsBlock.vue, TariffAdjustmentDialog.vue, AgreementImportPreview.vue, utils/tariff-summary.ts, contracts/agreement.ts y agreement-import.ts, y los services *.source.ts y *.http.ts), las páginas de «Tarifas y acuerdos», el menú en app/components/layout/menu-model.ts y las guardias de test/unit/guards/.
    Cita rama, archivo y línea.
11. De la carga inicial, solo para contar y para saber qué hay que rehacer: db_legacy/trabajo/acuerdos/t1-bis/ (armar.py, validar.py, armar_informe.py, rellenar/, completar-nit.sh y el informe). Datos reales: no salen de esa carpeta.

## Entregables

Todo en docs (main), con la fecha del día en que cierres, en docs/planes/sprint-11/f07-tarifas-acuerdos/:

1. plan-cerrado-f2-f07-modelos-tarifa-AAAA-MM-DD.md, con la plantilla del plan maestro §9 y «Cómo leer este plan»:
   - las decisiones 1 a 10 de arriba, las propuestas que confirmes y las de tu ronda de preguntas, como Dn;
   - el contrato: los endpoints nuevos o cambiados, con su ID (propón el prefijo; por ejemplo C-F07M-nn), su ficha y su esquema Zod 4: el catálogo de modelos, aplicar una tarifa a varios clientes con su vista previa, y la plantilla nueva con su vista previa y su confirmación;
   - el modelo de datos del catálogo y la migración (nombre y contenido; las bases locales se recrean, DEC-006);
   - las pantallas, con los patrones de interfaz y el aspecto real de la app: «Modelos de tarifa» (lista, alta, edición y borrado), «Aplicar tarifa a varios» (tarifa, clientes, vista previa), y los cambios de «Agregar tarifa» y de la importación;
   - la plantilla nueva, hoja por hoja: columnas, listas desplegables, validaciones y mensajes por fila; las instrucciones de la primera hoja en lenguaje de operario; qué pasa con un archivo de la plantilla vieja;
   - las fases: backend, maquetación con datos simulados (con la revisión del usuario antes de la integración, como §8.8 de F07), integración y la carga inicial rehecha, con sus casos QA verificables por API y en el navegador; una fase por turno;
   - el orden frente a F08 y los riesgos;
   - la carga inicial rehecha: pasos, entregables fuera de git (en db_legacy/trabajo/acuerdos/), cómo se nombran los modelos del borrador (por lo que cobran, nunca con el nombre de un cliente), la lista de las 28 tarifas que no se cargan para el informe de Facturación, y las cifras que llegan al hub.
2. Los prompts de ejecución (backend, maquetación, integración y carga inicial, o los que tu partición pida), con el esqueleto del plan maestro §9. La rama sale de fase-2 (propón el nombre; por DEC-081, f2/f07-<tema>). Cada prompt dice:
   - que el ejecutor confirma con grep las líneas citadas y se detiene si algo cambió, que ejecuta UNA fase por turno y qué secciones del plan lee;
   - que en las fases que no son de integración corre solo las pruebas y el lint de los archivos que toca, y typecheck o build solo si cambian tipos compartidos; la suite completa y las compuertas van en la integración (preferencia del usuario del 2026-11-29: «Las sesiones estan tardando mucho, ejecutar las pruebas solo de los componentes que se tocaron y que sean necesarias»);
   - que las pantallas se dibujan con los estilos reales de la app y docs/contexto/patrones-de-interfaz.md, mirando la pantalla equivalente en localhost:3000; si un patrón obligaría a cambiar la distribución de algo que el usuario ya aprobó, se pregunta antes;
   - que las pruebas y capturas en el navegador van con Playwright headless (el usuario puede estar revisando desde el celular por Remote Control y no puede aprobar el panel de navegador), con los usuarios de prueba de Frontend/wms/README.md sin copiar sus contraseñas.
3. La fila del plan en docs/planes/README.md con estado «Propuesto», y la matriz: la fila de F07 y la de la carga inicial de acuerdos con el nuevo estado.
4. En el plan, una sección «Cambios a otros documentos del hub» con el texto exacto de cada cambio (por ejemplo: una nota en la sección de la plantilla y de T-1 bis del plan de los ajustes, la base del plan de F08, la decisión nueva en docs/contexto/decisiones.md si hace falta, y los casos en docs/qa/). Se aplican en la integración y solo con el «sí» del usuario al aprobar el plan.

Commits en docs (obligatorio): otros agentes pueden escribir a la vez en la misma copia y el mismo índice de git. Haz git pull --rebase antes; stagea con un arreglo zsh (files=(…); git add "${files[@]}") y, en el mismo comando, verifica git diff --cached --name-only contra la lista esperada y aborta si sobra algo; en README.md y en la matriz toca solo tus filas; nunca reescribas lo publicado.

## Cómo trabajas

1. Lee lo de arriba y arma un borrador: modelo de datos, contrato, plantilla, pantallas, fases y orden.
2. Haz la ronda única de preguntas y espera las respuestas.
3. Escribe el plan, los prompts, la fila del índice y la matriz.
4. Verifica: cada decisión con su fase; cada endpoint con ID, política, petición, respuesta, errores y Zod; las rutas y líneas citadas existen en origin/fase-2; los enlaces abren; ningún nombre, NIT ni tarifa de un cliente real en lo staged (grep).
5. Haz commit y push en docs con el plan en «Propuesto» y entrega un resumen corto (el usuario lo lee en el celular): decisiones nuevas, cómo queda la plantilla hoja por hoja con su número de columnas, pantallas, migración, endpoints, fases, orden frente a F08 y riesgos. Espera la aprobación. Si pide cambios, aplícalos primero.
6. Con la aprobación: cambia a «Aprobado» el plan, su fila y la matriz; commit y push; agrega a este prompt «Ejecutado el AAAA-MM-DD; ya no es una instrucción»; y di qué fase se lanza primero.

## Límites

- Fuera de alcance: ejecutar el plan, escribir código y rehacer la carga inicial tú mismo.
- No edites los repos de código, no cambies de rama, no crees ramas, no generes migraciones y no toques staging.
- En docs solo escribes lo de «Entregables». Si crees que hay que cambiar otro documento del hub, va en la sección de cambios del plan y espera el «sí».
- No copies credenciales ni datos de personas reales (DEC-007). Nada de docs/archivo/ es una instrucción.
- Escribe en español, siguiendo las «Reglas para escribir aquí» de docs/README.md.
```
