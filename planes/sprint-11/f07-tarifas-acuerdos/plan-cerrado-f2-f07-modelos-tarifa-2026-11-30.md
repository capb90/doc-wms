# Plan cerrado — Fase 2 · F07 Modelos de tarifa, plantilla compacta y «Aplicar tarifa a varios»

> **Fecha:** 30 de noviembre de 2026. **Estado:** Aprobado por el usuario el 2026-11-30 («Apruebo con §10.1»), con los cambios al hub de §10.1, que aplica la integración (§13). En ejecución: partes 1 (backend) y 2 (maquetación) cerradas el 2026-11-30, con el visto bueno del usuario a la maquetación; integración (§13) cerrada y fusionada en `fase-2` el 2026-11-30 (`DEC-086`); carga inicial (§14, T-1 ter) hecha el 2026-11-30, fuera de git. **QA del usuario en local aprobada el 2026-11-30** («Termine mi QA, Apruebo lo implementado»). Estado de cada fase en §8.
> **Origen:**
> - el pedido del usuario del 2026-11-30 al revisar los Excel de la carga inicial (T-1 bis): una plantilla de acuerdos más corta y una opción para aplicar una tarifa a varios clientes (D1 a D10);
> - sus respuestas a la ronda de preguntas de este plan, del mismo día (D11 a D16);
> - `DEC-080`, `DEC-081`, `DEC-084` y `DEC-085`; el plan maestro `planes/sprint-11/plan-maestro-implementacion-fase-2-2026-11-20.md` (M6 a M12, M25, §5, §6 y §7.3);
> - los tres planes de F07 que este ajusta: `P07/` (D37 a D41, D61, C-F07-15 a C-F07-18 y C-F07-37 a C-F07-39), `P07A/` (D11, D12, D15, D29, D30, D46, C-F07A-13 y C-F07A-16 a C-F07A-18, §14) y `P07R/` (D12 a D14, D20, D21, D27, D46, C-F07R-01);
> - `contexto/patrones-de-interfaz.md` (PI-01 a PI-32) y `contexto/convenciones-tecnicas.md` §3.
>
> **Base:** BE `fase-2` `6ba4b52` · FE `fase-2` `c3c79e9` (F01 a F07, sus ajustes para la carga inicial y el rediseño «Clientes y acuerdos», integrados) · docs `main` `3452a3d`. Rama: `f2/f07-modelos-tarifa` en BE y FE, que sale de `fase-2`.
> **Partes:** 0 (contrato, §2) · 1 (backend, dos fases) · 2 (maquetación, dos fases y la revisión del usuario) · 3 (integración en una fase y la carga inicial rehecha, §13 y §14). **Migraciones:** `TariffModels` (BE-1); BE-2 no lleva.
> **Rutas:** relativas a `code_workspace/`. Prefijos: `B/` = `Backend/wms-api/`; `BA/` = `Backend/wms-api/Wms.Application/`; `F/` = `Frontend/wms/app/`; `FT/` = `Frontend/wms/test/`; `D/` = `docs/`; `PM/` = el plan maestro; `PI/` = `D/contexto/patrones-de-interfaz.md`; `P07/` = `D/planes/sprint-11/f07-tarifas-acuerdos/plan-cerrado-f2-f07-tarifas-acuerdos-2026-11-26.md`; `P07A/` = `…/plan-cerrado-f2-f07-ajustes-carga-inicial-2026-11-29.md`; `P07R/` = `…/plan-cerrado-f2-f07-rediseno-clientes-acuerdos-2026-11-29.md`; `P08/` = `D/planes/sprint-11/f08-operacion-facturas/plan-cerrado-f2-f08-operacion-facturas-2026-11-28.md`.

**Cómo leer este plan.** El ejecutor de cada parte lee §0, §1, §2.1 (índice) y la sección de su fase en §8 (o §13 y §14 en la parte 3). Cada fase nombra sus decisiones, sus endpoints (con la ficha de §2.2 y el esquema de §2.3), sus archivos (§3) y sus casos QA (§6). La plantilla nueva está completa en §2.4 y las pantallas en §2.5. El resto se lee solo cuando la fase lo cita. Las líneas citadas son de `fase-2` `6ba4b52` (BE) y `c3c79e9` (FE); cada ejecutor las confirma con `grep` antes de cambiar.

**En una frase.** Cada tarifa distinta se define una sola vez, con un nombre, como **modelo de tarifa**; el Excel la define en una hoja de 11 columnas y la asigna a cada cliente en otra de 5; la aplicación tiene un catálogo de modelos y un botón para aplicar una tarifa a muchos clientes de una vez. Aplicar un modelo **copia** sus valores a la tarifa del cliente: el cálculo de la factura no cambia.

---

## 0. Instrucciones para el ejecutor

1. **Lecturas mínimas:** `D/README.md`; el `AGENTS.md` de tu repo (su sección «Eficiencia de contexto y cierres por fase» rige tu trabajo); `D/procesos/flujo-de-trabajo-agentes.md`; de `PM/`, §1.2, §5 y §6; de este plan, lo que dice «Cómo leer este plan». Maquetación e integración leen además `PI/` completo.
2. **Rama y git** (`PM/` §5.3, `DEC-081`): `f2/f07-modelos-tarifa` en tu repo, desde `fase-2`. Antes de empezar, `git fetch`, `develop` → `fase-2` → tu rama si avanzaron. Commit con el mensaje de §12 y push al cerrar cada fase; fusiones con `--no-ff`, nunca `push --force`. En `docs` (main): `git pull --rebase`, stagea solo tus archivos con un arreglo zsh (`files=(…); git add "${files[@]}"`) y verifica `git diff --cached --name-only` contra la lista en el mismo comando, porque otros agentes comparten el índice.
3. **Confirma con `grep` las líneas citadas** antes de cambiar. Si el código no coincide con lo que dice el plan, detente y pregunta con todas las dudas en un solo mensaje. Si un caso borde choca con una Dn, gana la Dn (`DEC-002`).
4. **Una fase por turno.** Al cerrarla: compuertas, commit, push, estado en este plan (§8), en `D/planes/README.md` y en la matriz, y reporte con cifras antes y después.
5. **Pruebas acotadas** (preferencia del usuario del 2026-11-29: «Las sesiones estan tardando mucho, ejecutar las pruebas solo de los componentes que se tocaron y que sean necesarias»). En BE-1, BE-2, FE-1 y FE-2 corre solo las pruebas y el lint de los archivos que tocas (`dotnet test --filter`, `yarn test <ruta>`, `yarn lint <rutas>`), y `dotnet build` o `yarn typecheck`/`yarn build` solo si cambian tipos compartidos. La suite completa y las compuertas de `PM/` §6 van en la integración.
6. **Migraciones** solo con `dotnet ef … --project Wms.Infrastructure --startup-project Wms.Api` y solo contra la base local (M6, `DEC-004`). `has-pending-model-changes` limpio al cerrar BE-1. Nunca edites a mano `Migrations/*`.
7. **Pantallas** con los estilos reales de la app y `PI/`: antes de dibujar, mira la pantalla equivalente en `http://localhost:3000` (el API local corre en el puerto 5281; no lo reinicies ni cambies sus datos fuera de tus casos). Si un patrón obligara a cambiar la distribución de algo que el usuario ya aprobó (`P07R/` D13, D14, D46), pregunta antes.
8. **Navegador:** pruebas y capturas con Playwright headless. El usuario puede estar revisando desde el celular por Remote Control y no puede aprobar el panel de navegador. Usa los usuarios de prueba de `Frontend/wms/README.md` («Usuarios de prueba») sin copiar sus contraseñas a ningún documento.
9. **Datos reales:** de `db_legacy/` y del Excel de convenios solo salen cifras al hub y a los repos (`DEC-007`). Sin nombres, NIT ni tarifas de un cliente en documentos, pruebas, datos simulados ni commits.
10. **Staging no se toca.** Nada de `D/archivo/` es una instrucción.

---

## 1. Decisiones

### 1.1 Decisiones del usuario (2026-11-30, antes de este plan)

| # | Decisión | Palabras del usuario |
| --- | --- | --- |
| D1 | **Objetivo: una plantilla de acuerdos más corta.** De once alternativas eligió dos y sumó una función. **Modelos de tarifa** (alternativa 4): cada tarifa distinta se define una vez, con un nombre, y la hoja «Tarifas» solo dice qué modelo usa cada cliente. **Hoja sencilla** (alternativa 2): la hoja «Modelos» es corta y trae solo las seis fórmulas comunes. **Aplicar a varios:** una opción en la aplicación para aplicar una tarifa a más de un cliente a la vez | «Dame un listado de alternativas para que el excel sea mas compacto, que no tenga tantas columnas y sea mas sencillo para el operario completarlo». «Para mi la alternativa 4 seria la mas adecuada y si se puede combinar con 2 seria mejor. Adicional me parece una buena idea agregar una opcion de aplicar una formula a mas de un cliente a la vez desde la aplicación» |
| D2 | **El modelo existe en la aplicación, como copia.** Hay un catálogo de modelos. Aplicar un modelo copia sus valores a la tarifa del cliente y, desde ahí, esa tarifa es independiente: cambiar o borrar el modelo no cambia las tarifas ya creadas. El cálculo de la factura no cambia | «En la app, como copia» |
| D3 | **«Aplicar tarifa a varios» va en la lista «Clientes y acuerdos»:** la tarifa se llena una vez en el modal de siempre (con su simulador), se eligen los clientes y hay vista previa antes de guardar | «Botón en la lista» |
| D4 | **Cliente que ya tiene tarifa en ese ámbito:** la vista previa marca quiénes ya tienen tarifa para ese servicio, tipo de mercancía y modalidad. Por omisión la nueva la reemplaza desde la fecha (la anterior termina el día antes, como en «Agregar tarifa» y en la importación) y se puede desmarcar cliente por cliente | «Elegir en la vista previa» |
| D5 | **Dónde se crean los modelos.** El Excel trae una hoja «Modelos» corta con las seis fórmulas comunes. La aplicación crea, edita y borra modelos de cualquier fórmula. Los modelos de las tres fórmulas poco usadas se crean en pantalla y el Excel los usa por su nombre | «Excel los comunes». «Pero la app tambien debe soportar la creación de modelos» |
| D6 | **Toda tarifa del Excel es un modelo,** también la que usa un solo cliente. Hay una sola forma de llenar el Excel: se define en «Modelos» y se asigna en «Tarifas» | «Todo es modelo» |
| D7 | **Menú:** opción nueva «Modelos de tarifa» en «Tarifas y acuerdos», para Facturación | «Tarifas y acuerdos» |
| D8 | **En la carga inicial no se cargan las 28 tarifas iguales a la tarifa base de su modalidad** (importación, exportación o inspección): esos clientes quedan sin tarifa propia en ese ámbito y siguen la base cuando cambie. Las 27 que igualan la base de perecederos o la de «Granos», puestas como tarifa general del cliente, sí se cargan | «Quitar las 28 exactas» |
| D9 | **Esto va antes de F08.** Facturación llena la carga inicial con la plantilla nueva; F08 arranca cuando la integración de este plan esté fusionada en `fase-2` | «Antes de F08» |
| D10 | **Se rehace el borrador de la carga inicial** con la plantilla nueva (§14). Los Excel de T-1 bis no se importaron en ninguna base | Pedido del 2026-11-30 |

### 1.2 Respuestas del usuario a la ronda de preguntas (2026-11-30)

| # | Decisión | Respuesta |
| --- | --- | --- |
| D11 | **La hoja «Modelos» lleva 11 columnas** (§2.4): lo que usan las 104 tarifas comunes del borrador. Las cuatro opciones de esas fórmulas que hoy nadie usa (tipo de vehículo, mínimo por unidad de carga, umbral sin mínimo y prorrateo) toman su valor por omisión y solo se cambian en la aplicación | «11 columnas (Recomendada)» |
| D12 | **«Tarifas base» se parte en dos hojas cortas:** «Precios base» (báscula, guía de salida, papelería y montacargas; 6 columnas) y «Tarifas base» (almacenamiento con un modelo; 4 columnas). Cada hoja tiene un solo tipo de fila. Reemplaza la hoja única de `P07A/` D30 | «Dos hojas cortas (Recomendada)» |
| D13 | **Un modelo del Excel cuyo nombre ya existe con otros valores actualiza el modelo.** La vista previa lo avisa en la fila. Las tarifas ya creadas no cambian (D2); las filas de «Tarifas» y «Tarifas base» de ese archivo usan los valores nuevos | «Actualizar el modelo (Recomendada)» |
| D14 | **Un archivo de la plantilla anterior se rechaza** con un mensaje que manda a descargar la nueva. Queda un solo formato | «Rechazarlo con un mensaje (Recomendada)» |
| D15 | **Los clientes se eligen con casillas y buscador:** tabla de clientes con casilla, búsqueda por nombre o NIT y un filtro «Usa el modelo». Hasta 200 por vez | «Casillas con buscador (Recomendada)» |
| D16 | **Al guardar un modelo que ya usan clientes, la aplicación ofrece aplicarlo:** pregunta si se lleva el cambio a esas tarifas y abre «Aplicar tarifa a varios» con ellas marcadas y su vista previa. Nada cambia sin confirmar | «Ofrecer aplicarlo (Recomendada)» |

### 1.3 Propuestas que el usuario vio y no objetó, confirmadas contra el código

| # | Decisión | Fuente |
| --- | --- | --- |
| D17 | **Qué lleva el modelo y qué la asignación.** El modelo: nombre, servicio, fórmula, sus parámetros, papelería e «IVA incluido»; es decir, las condiciones de la tarifa (`AgreementTariffTerms`, `B/Wms.Domain/Entities/Agreement/Agreement.cs:131-135`) más el servicio, porque la fórmula depende de él (`StorageFormulaRestriction`, `BA/Agreements/Common/AgreementTariffRules.cs:62-63`). La asignación: cliente, tipo de mercancía, modalidad, perecedero y «vigente desde» (`AgreementTariffScope`, `B/Wms.Domain/Entities/Agreement/AgreementTariffTimeline.cs:12-13`). El servicio de un modelo no se cambia después de crearlo | Propuesta del orquestador; código |
| D18 | **«Agregar tarifa» puede partir de un modelo y guardar como modelo.** El formulario de la tarifa (del cliente y de la tarifa base) trae «Partir de un modelo», que precarga servicio, fórmula, parámetros, papelería e «IVA incluido», y «Guardar como modelo» con su nombre. «Aplicar tarifa a varios» usa el mismo formulario (D36) | Propuesta del orquestador |
| D19 | **Sale «Perecedero» de la hoja «Tarifas»** (va vacía en las 111 filas del borrador; el perecedero sale del tipo de mercancía, `P07A/` D15). Se conserva en «Tarifas base», donde la base de perecederos la usa (1 de las 14 filas). El formulario de la aplicación no cambia. Un tipo de mercancía que crea la hoja «Tarifas» nace no perecedero. Para no perder datos, la columna es opcional: el lector la lee si viene (clave `perishable`) y la descarga de un cliente la agrega solo si alguna de sus tarifas la usa | Propuesta del orquestador; cifras del borrador |
| D20 | **Valores por omisión de la plantilla.** «Servicio» vacío en «Modelos» = Almacenamiento (108 de 111 tarifas). «Vigente desde» vacío en «Tarifas» = hoy, día de Colombia; para que importar dos veces el mismo archivo no duplique, una fila sin fecha es «Sin cambios» si la tarifa que rige hoy en ese ámbito ya tiene las mismas condiciones | Propuesta del orquestador; `P07/` D40 («volver a confirmar el mismo archivo da todo "Sin cambios"») |
| D21 | **La tarifa guarda de qué modelo salió, solo como dato** (`AgreementService.SourceTariffModelId`, nulo si no salió de ninguno), para mostrar qué clientes usan cada modelo. No interviene en el cobro | Propuesta del orquestador |

### 1.4 Decisiones del plan

**Catálogo y uso (BE-1)**

| # | Decisión | Fuente |
| --- | --- | --- |
| D22 | **Entidades.** `TariffModel` (nombre, nombre normalizado, servicio, fórmula, «IVA incluido», servicio de papelería enlazado, fechas) y `TariffModelParameter` (clave, valor, tipo de dato), espejo de `AgreementService` y `AgreementParameter` sin ámbito ni vigencia (`B/Wms.Domain/Entities/Agreement/AgreementService.cs:15-46`, `AgreementParameter.cs:6-29`). `IAuditable`, como ellas. Detalle en §4 | D2, D17 |
| D23 | **Nombre.** Texto libre de 3 a 80 caracteres, único sin distinguir mayúsculas, tildes ni espacios repetidos (la misma comparación de los tipos de mercancía, `P07A/` D12). No hay código ni estado activo o inactivo | D5, D6 |
| D24 | **Validación del modelo:** la misma de una tarifa. Servicio activo, fórmula activa y permitida para el servicio, y parámetros válidos para su esquema y su calculador (`AgreementTariffRules.ResolveFormulaAsync`, `BA/Agreements/Common/AgreementTariffRules.cs:47-71`); papelería con `PaperworkServiceIdAsync` (`:74-84`) | D2 |
| D25 | **Borrar un modelo es definitivo.** Las tarifas que salieron de él quedan como están, con `SourceTariffModelId` en nulo (llave foránea con `SET NULL`). La confirmación dice cuántas tarifas salieron del modelo | D2 |
| D26 | **Cuándo se guarda la referencia.** La tarifa conserva `SourceTariffModelId` solo si, al guardarla, sus condiciones son iguales a las del modelo (servicio, fórmula, parámetros, papelería e «IVA incluido», con la comparación de `AgreementImportRules.SameTerms`, `BA/Agreements/Import/AgreementImportRules.cs:291-330`); si el usuario cambió algún valor después de partir del modelo, queda en nulo. Editar una tarifa o reajustarla (`P07R/` D21) la recalcula con la misma regla. Editar el modelo no toca las tarifas: las que ya no coinciden se cuentan como «con la versión anterior» (`outdatedUsageCount`, `matchesModel`) | D2, D21 |
| D27 | **Qué cuenta como uso:** las tarifas vigentes o programadas con `SourceTariffModelId` = el modelo. Las terminadas no cuentan | D21 |
| D28 | **«Aplicar tarifa a varios» es todo o nada, con destinos.** La petición lleva las condiciones de la tarifa, la fecha y una lista de destinos (cliente y ámbito); así sirve para los dos usos: el mismo ámbito para muchos clientes (D3) y «las tarifas que usan este modelo», cada una con su ámbito (D16). El servidor calcula el resultado de cada destino con la línea de tiempo de siempre (`Agreement.AddTariff`, `B/Wms.Domain/Entities/Agreement/Agreement.cs:40-53`; `AgreementImportRules.AddOutcome`, `:279-285`) y aplica los marcados en una sola transacción: si uno falla, no se guarda nada. Hasta 200 destinos por petición (D15). No recalcula facturas (`DEC-043`, como «Agregar tarifa») | D3, D4, D15, D16 |
| D29 | **Resultado de cada destino.** «Nueva», «Nueva, programada», «Reemplaza desde {fecha}» (cierra la que rige; D4), «Actualiza la del {fecha}» (ya hay una del ámbito que empieza ese día), «Sin cambios» (la tarifa que rige ese día ya tiene las mismas condiciones: «Ya tiene esta tarifa desde el {fecha}.») o error (el tercero no tiene el rol Cliente o no existe). «Sin cambios» y error no se pueden marcar; los demás salen marcados. Si el ámbito tiene otra tarifa programada para después, la nueva rige hasta el día anterior y la vista previa lo dice | D4; `P07/` D23, D40 |
| D30 | **De dónde salen los clientes para elegir:** de la lista «Clientes y acuerdos» (C-F07R-01), con su búsqueda por nombre o NIT y un filtro nuevo `tariffModelId`. Un cliente que aún no está en esa lista se agrega primero con «Agregar cliente» (`P07R/` D20) | D15; `P07R/` D12 |
| D31 | **Permisos.** Todo con `BillingAccess` (Admin y Facturación, `B/Wms.Domain/Security/WmsPolicyRoles.cs:51`), como el resto de «Tarifas y acuerdos». Ningún rol pierde nada (`DEC-005`) | D7; `PM/` §5.6 |

**Plantilla (BE-2)**

| # | Decisión | Fuente |
| --- | --- | --- |
| D32 | **Las seis fórmulas comunes** son una lista fija en código (`SimpleModelSheet.CommonFormulaCodes`): `PERCENTAGE_OF_VALUE_PRORATED`, `WEIGHT_RATE_MINIMUM`, `PER_VEHICLE`, `FIXED`, `PER_CARGO_UNIT` y `PER_UOM` (semilla en `B/Wms.Infrastructure/Persistence/SeedDataExtensions.cs:398-585`). Son 104 de las 111 tarifas del borrador. Cada una usa un subconjunto de las columnas de «Modelos» (tabla de §2.4); una celda llena que la fórmula no usa es error, para que el operario vea la equivocación | D1, D5, D11 |
| D33 | **Fila de definición o fila de referencia.** En «Modelos», una fila con valores define (crea o actualiza, D13) el modelo. Una fila con el nombre y sin ningún valor es una **referencia** a un modelo que ya existe en la aplicación: no lo cambia. Así la hoja lista todos los modelos, también los de las fórmulas poco usadas y los que usan una opción que la hoja no tiene, y la lista desplegable de «Tarifas» los ofrece | D5 |
| D34 | **Un modelo definido en el Excel queda exactamente como dice la hoja:** los parámetros que la hoja no tiene vuelven a su valor por omisión | D11 |
| D35 | **La descarga trae todos los modelos y no pierde tarifas.** «Modelos» lista el catálogo completo: con sus valores si la hoja los puede expresar (fórmula común y sin opciones fuera de la hoja) y como referencia si no. Una tarifa (o tarifa base) sin modelo de origen usa el modelo del catálogo con las mismas condiciones, si lo hay; si no y la hoja la puede expresar, la descarga agrega una fila en «Modelos» con un nombre automático que dice lo que cobra (`TariffModelNaming`, §2.4); si no la puede expresar, la tarifa no sale en la hoja y la hoja «Instrucciones» dice cuántas faltan y por qué. La importación nunca borra tarifas que no vienen (`P07/` D40), así que omitirlas no las afecta | D6; `P07/` D39 |
| D36 | **Orden de aplicación** en la transacción: tipos nuevos, IVA de los servicios, Clientes, Importadores, Facturar a, Retenciones, **Modelos**, Tarifas, Precios base y Tarifas base (precisa `P07A/` D29). El tope de 2.000 filas cuenta todas las hojas de datos | `P07A/` D29 |
| D37 | **Detección de la plantilla anterior** (D14): el archivo no tiene la hoja «Modelos» o su hoja «Tarifas» trae la columna `formula`. Respuesta 400 con el mensaje de §2.2, C-F07M-11 | D14 |

**Pantallas (FE)**

| # | Decisión | Fuente |
| --- | --- | --- |
| D38 | **Ruta y menú.** `/rates/tariff-models`, ítem «Modelos de tarifa» (icono `fa-layer-group`) en el grupo «Tarifas y acuerdos», entre «Clientes y acuerdos» y «Tarifas de servicios» (`F/components/layout/menu-model.ts:167-174`). Miga: «Tarifas y acuerdos › Modelos de tarifa». `requiredRoles: ["Admin", "Billing"]`. Se enlaza en la integración (`PM/` §5.4) | D7; PI-29 |
| D39 | **El cuerpo del formulario de la tarifa se comparte.** Las secciones «A qué se aplica» y «Cómo se cobra» y el simulador salen de `TariffForm.vue` a `TariffFormBody.vue`, sin cambiar su aspecto (`P07R/` D46). Lo usan `TariffForm` (el modal de siempre, que gana el modo `model`) y el paso 1 de `BulkTariffDialog`. No se copia el formulario | D3, D18; PI-24, PI-32 |
| D40 | **Lo nuevo dentro del formulario** (§2.5): «Partir de un modelo» al inicio de «Cómo se cobra»; al final de esa sección, el interruptor «Guardar como modelo» con el campo «Nombre del modelo», siempre visible y habilitado solo con el interruptor (PI-17). En el modo `model`, «Nombre del modelo» va primero y es obligatorio, y «A qué se aplica» trae solo el servicio | D18; PI-17, PI-20 |
| D41 | **«Guardar como modelo» son dos llamadas del frontend:** primero crea el modelo (C-F07M-03) y, si sale bien, guarda la tarifa con `sourceModelId`. Un nombre repetido se muestra en el campo y no guarda nada | D18 |
| D42 | **«Aplicar tarifa a varios» es un modal por pasos** (`BulkTariffDialog`), ancho como el de la tarifa (`AppCrudDialog` `large`, `F/components/app/AppCrudDialog.vue:136`), con la franja de pasos y «Atrás» de «Agregar cliente» (`F/features/rates/components/AddCustomerDialog.vue`): «1 Tarifa — 2 Clientes — 3 Vista previa». Tiene dos entradas: el botón de la lista (D3) y, con un modelo, sus tarifas ya marcadas (D16) | D3, D15, D16; PI-23, PI-32 |
| D43 | **La fila expandida de «Clientes y acuerdos» dice de qué modelo salió la tarifa:** en la segunda línea de la columna «Tarifa» (`P07R/` D14: «fórmula · papelería · IVA»), se suma « · Modelo: {nombre}» cuando la tarifa tiene modelo. No cambia columnas ni distribución | D21; PI-04 |
| D44 | **Excepciones a los patrones:** ninguna. La lista de modelos sigue PI-01 a PI-08; el detalle, PI-12; el modal por pasos, PI-23 (el formulario largo es un paso del modal, no un modal sobre otro) | `PI/` §1 |

### 1.5 Precisión durante la ejecución (2026-11-30)

| # | Decisión | Fuente |
| --- | --- | --- |
| D45 | **Una tarifa por tipo de mercancía igual a la base sí se carga si el cliente tiene una tarifa general distinta (precisa D8).** El cobro busca primero las tarifas del cliente: sin esa fila, el tipo seguiría la tarifa general del cliente y no la base. En el borrador de T-1 ter son 2 de las 28: se cargan, y las otras 26 no | Hallazgo de T-1 ter (§14.2); usuario, 2026-11-30: «Se quedan cargadas» |

### 1.6 Cada decisión en su fase

| Decisión | Fase |
| --- | --- |
| D2, D17, D21 a D27, D31 | BE-1 (catálogo y referencia); FE-1 |
| D3, D4, D15, D16, D28 a D30 | BE-1 (aplicar a varios); FE-2 |
| D1, D5, D6, D11 a D14, D19, D20, D32 a D37 | BE-2; FE-2 (vista previa de la importación) |
| D7, D38 | FE-1 (página); I (menú) |
| D18, D39 a D41, D43 | FE-1 |
| D44 | FE-1 y FE-2 (lista de `PI/` §3) |
| D42 | FE-2 |
| D8, D10, D45 | T-1 ter (§14) |
| D9 | Orden de §8; §10.1 en I |

---

## 2. Contrato (parte 0)

### 2.0 Convenciones

Las de `PM/` §5.1 y `P07/` §2.0: base `/api/v1`, JSON en camelCase, enums como texto, `DateOnly` como `yyyy-MM-dd` en hora de Colombia, `{ data }` y `{ data, pagination }`, errores *ProblemDetails* con `description`. Los parámetros de una fórmula viajan como objeto texto → texto con punto decimal, como en C-F07-16.

### 2.1 Índice

| ID | Endpoint | Estado | Fase |
| --- | --- | --- | --- |
| C-F07M-01 | `GET rates/tariff-models` | Nuevo | BE-1 |
| C-F07M-02 | `GET rates/tariff-models/{id}` | Nuevo | BE-1 |
| C-F07M-03 | `POST rates/tariff-models` | Nuevo | BE-1 |
| C-F07M-04 | `PUT rates/tariff-models/{id}` | Nuevo | BE-1 |
| C-F07M-05 | `DELETE rates/tariff-models/{id}` | Nuevo | BE-1 |
| C-F07M-06 | `POST rates/agreements/bulk-tariff/preview` | Nuevo | BE-1 |
| C-F07M-07 | `POST rates/agreements/bulk-tariff` | Nuevo | BE-1 |
| C-F07M-08 | Tarifas del acuerdo (`GET`, `POST` y `PUT rates/agreements/{customerId}/tariffs…`) | Modificado sobre C-F07-15 a C-F07-17 y C-F07A-13 | BE-1 |
| C-F07M-09 | `GET rates/customers` | Modificado sobre C-F07R-01 | BE-1 |
| C-F07M-10 | `GET rates/agreements/template` | Modificado sobre C-F07A-16 y C-F07R-06 | BE-2 |
| C-F07M-11 | `POST rates/agreements/import/preview` | Modificado sobre C-F07A-17 | BE-2 |
| C-F07M-12 | `POST rates/agreements/import` | Modificado sobre C-F07A-18 | BE-2 |

Sin cambios: retirar una tarifa (C-F07-18), el reajuste anual (C-F07R-02 y C-F07R-03, salvo D26), las tarifas base por fórmula del servicio (C-F07-43 a C-F07-45), el simulador (C-F07-32), la configuración del cliente y la plantilla de terceros.

### 2.2 Fichas

Todas con la política `BillingAccess` (D31).

##### C-F07M-01 · `GET rates/tariff-models` (nuevo)
- **Qué hace:** el catálogo de modelos, paginado (C-F01-00; los selectores piden `all=true`).
- **Filtros:** `name` (contiene, sin mayúsculas ni tildes), `serviceId`, `formulaCode` (uno o varios, con coma). **Orden:** `name` (por omisión, ascendente), `serviceName`, `formulaName`, `usageCount`, `updatedAt`.
- **Respuesta 200:** `pagedSchema(tariffModelSchema)`:

```jsonc
{ "data": [{
  "id": "…", "name": "0,3 % del valor · mín. $ 250.000 + papelería",
  "service": { "id": "…", "code": "ALMACENAMIENTO", "name": "Almacenamiento en Bodega" },
  "formula": { "code": "PERCENTAGE_OF_VALUE_PRORATED", "name": "Porcentaje del valor de la mercancía (prorrateado por saldo)" },
  "parameters": { "percentage": "0.3", "minimum": "250000", "minimumIncludesVat": "true" },
  "paperwork": true, "taxIncluded": false,
  "usageCount": 12, "outdatedUsageCount": 0,
  "createdAt": "2026-12-01T15:04:05+00:00", "updatedAt": null
}], "pagination": { … } }
```

- `usageCount` y `outdatedUsageCount`: D26 y D27. **Errores:** 400 con un `sortField` fuera de la lista.

##### C-F07M-02 · `GET rates/tariff-models/{id}` (nuevo)
- **Respuesta 200:** `dataSchema(tariffModelDetailSchema)`: el modelo de C-F07M-01 más `usages`, ordenado por nombre del cliente:

```jsonc
"usages": [{
  "tariffId": "…", "customer": { "id": "…", "name": "Cliente de ejemplo S.A.S.", "idNumber": "900000001" },
  "merchandiseType": null, "appliesToPerishable": null,
  "operationModality": { "id": "…", "code": "IMP001", "name": "Importación" },
  "validFrom": "2026-01-01", "validUntil": null, "status": "Current", "matchesModel": true
}]
```

- **Errores:** 404 «No existe el modelo de tarifa {id}.».

##### C-F07M-03 · `POST rates/tariff-models` (nuevo)

| Campo | Tipo | Obligatorio | Regla |
| --- | --- | --- | --- |
| `name` | texto | sí | 3 a 80 caracteres, único (D23) |
| `serviceId` | Guid | sí | Servicio activo |
| `formulaCode` | texto | sí | Fórmula activa permitida para el servicio (D24) |
| `parameters` | objeto texto → texto | sí | Los valida el calculador de la fórmula |
| `paperwork` | booleano | sí | Suma la papelería |
| `taxIncluded` | booleano | sí | — |

- **Respuesta 201:** `dataSchema(tariffModelSchema)`.
- **Errores:** 400 «El nombre del modelo debe tener entre 3 y 80 caracteres.» y los de fórmula y parámetros de C-F07-16; 404 «No existe el servicio {id}.», «No existe la fórmula «{código}».»; 409 «Ya existe un modelo con el nombre «{nombre}».».

##### C-F07M-04 · `PUT rates/tariff-models/{id}` (nuevo)
- **Petición:** `name`, `formulaCode`, `parameters`, `paperwork` y `taxIncluded` (reglas de C-F07M-03; el servicio no viaja, D17). **Respuesta 200:** `dataSchema(tariffModelSchema)`, con `usageCount` y `outdatedUsageCount` ya recalculados (la pantalla los usa para D16).
- **Errores:** los de C-F07M-03 que aplican; 404 «No existe el modelo de tarifa {id}.».

##### C-F07M-05 · `DELETE rates/tariff-models/{id}` (nuevo)
- **Qué hace:** D25. **Respuesta 200:** `dataSchema(tariffModelDeleteResultSchema)`: `{ "detachedTariffs": 12 }` (tarifas que quedaron sin referencia, de cualquier estado). **Errores:** 404 como C-F07M-04.

##### C-F07M-06 · `POST rates/agreements/bulk-tariff/preview` (nuevo)
- **Qué hace:** calcula, sin guardar, qué pasaría con cada destino (D28, D29).

| Campo | Tipo | Obligatorio | Regla |
| --- | --- | --- | --- |
| `serviceId`, `formulaCode`, `parameters`, `paperwork`, `taxIncluded`, `validFrom` | como C-F07-16 | sí | Las de C-F07-16 |
| `sourceModelId` | Guid o nulo | no | Si viene, el modelo existe; se guarda en cada tarifa según D26 |
| `targets` | lista | sí | De 1 a 200 |
| `targets[].customerId` | Guid | sí | — |
| `targets[].merchandiseTypeId` | Guid o nulo | no | Nulo = todos; el tipo existe y está activo |
| `targets[].operationModalityId` | Guid o nulo | no | Nulo = todas |
| `targets[].appliesToPerishable` | booleano o nulo | no | Nulo = todos |

- **Respuesta 200:** `dataSchema(bulkTariffResultSchema)`:

```jsonc
{ "data": {
  "validFrom": "2027-01-01",
  "items": [{
    "customer": { "id": "…", "name": "Cliente de ejemplo S.A.S.", "idNumber": "900000001" },
    "merchandiseType": null, "appliesToPerishable": null, "operationModality": null,
    "outcome": "Replaces", "message": "Reemplaza desde 01/01/2027",
    "current": { "tariffId": "…", "formula": { "code": "FIXED", "name": "Fijo" }, "parameters": { "rate": "140000" },
                 "paperwork": false, "taxIncluded": true, "validFrom": "2026-01-01" },
    "validUntil": null, "selectable": true
  }],
  "counts": { "new": 3, "replaces": 8, "updates": 0, "unchanged": 1, "errors": 0 },
  "applied": null
} }
```

- `current`: la tarifa del ámbito que rige el día `validFrom` (nulo si no hay). `validUntil`: el día anterior a la siguiente tarifa programada del ámbito, o nulo. `outcome`: `New`, `NewScheduled`, `Replaces`, `Updates`, `Unchanged` o `Error`. Mensajes: los de la importación («Nueva», «Nueva, programada», «Reemplaza desde {dd/mm/aaaa}», «Actualiza la del {dd/mm/aaaa}»; `AgreementImportRules.cs:342-346`), «Ya tiene esta tarifa desde el {dd/mm/aaaa}.» (`Unchanged`), «El tercero {nombre} no tiene el rol Cliente.» y «No existe el cliente {id}.» (`Error`).
- **Errores (400):** «Marque al menos un cliente.»; «Máximo 200 clientes por vez.»; «{nombre} está repetido con el mismo tipo de mercancía y modalidad.»; los de fórmula y parámetros de C-F07-16. **404:** servicio, fórmula, tipo de mercancía y modalidad como C-F07-16; «No existe el modelo de tarifa {id}.».

##### C-F07M-07 · `POST rates/agreements/bulk-tariff` (nuevo)
- **Petición:** la de C-F07M-06, solo con los destinos marcados. **Qué hace:** vuelve a calcular y aplica en una transacción (D28): `New`, `NewScheduled` y `Replaces` agregan la tarifa; `Updates` cambia las condiciones de la que empieza ese día; `Unchanged` no hace nada. Crea el acuerdo del cliente que no tenga.
- **Respuesta 200:** la de C-F07M-06 con el `outcome` final de cada destino y `"applied": { "tariffs": 11, "customers": 11 }`.
- **Errores:** los de C-F07M-06; 409 «Algo cambió desde la vista previa: vuelva a cargarla.» si algún destino resulta `Error` o falla la transacción por una carrera, sin guardar nada.

##### C-F07M-08 · Tarifas del acuerdo (modificado sobre C-F07-15 a C-F07-17 y C-F07A-13)
- **Qué cambia:** la respuesta suma `sourceModel: { id, name } | null`; `POST` y `PUT` aceptan `sourceModelId` (Guid o nulo, opcional), que se guarda según D26; 404 «No existe el modelo de tarifa {id}.». El resto no cambia.

##### C-F07M-09 · `GET rates/customers` (modificado sobre C-F07R-01)
- **Qué cambia:** filtro nuevo `tariffModelId` (Guid): clientes con al menos una tarifa vigente o programada que salió de ese modelo (D27, D30). La respuesta no cambia.

##### C-F07M-10 · `GET rates/agreements/template` (modificado)
- **Qué cambia:** la plantilla nueva de §2.4. Sin `customerId`: catálogos, «Modelos» con todo el catálogo, «Precios base» y «Tarifas base» con lo vigente (D35), y las demás hojas vacías. Con `customerId`: además su configuración, importadores, excepciones, retenciones y sus tarifas vigentes y programadas en «Tarifas», con «Precios base» y «Tarifas base» vacías. Nombres de archivo y errores, los de hoy.

##### C-F07M-11 · `POST rates/agreements/import/preview` (modificado)
- **Qué cambia en la respuesta:** `sheets` suma `models` y `basePrices` (`baseTariffs` cuenta la hoja «Tarifas base» nueva); `rows[].sheet` acepta `Models` y `BasePrices`; `rows[]` suma `modelName` (texto o nulo). En las filas de «Tarifas» y «Tarifas base», `serviceName` y `formulaName` salen del modelo.
- **Error nuevo (400):** «Esta plantilla es de la versión anterior: descargue la plantilla nueva y pase los datos a las hojas «Modelos» y «Tarifas».» (D37). Siguen «Falta la hoja «{hoja}».» y «La hoja «{hoja}» no tiene la columna «{clave}».» para las hojas y columnas de §2.4.
- **Mensajes por fila nuevos.** En «Modelos»: «Nuevo modelo» (`New`); «Actualiza el modelo» o «Actualiza el modelo; {n} tarifas ya creadas no cambian» (`Updates`, D13); «Sin cambios»; y, como error: «Falta «Nombre del modelo».», «Falta «Fórmula».», «Falta «Papelería».», «Falta «IVA incluido».», «El nombre del modelo debe tener entre 3 y 80 caracteres.», «Fila repetida: la fila {n} ya trae el modelo «{nombre}».», «La fórmula «{fórmula}» no se llena en esta hoja: cree el modelo en Tarifas y acuerdos › Modelos de tarifa.», «El modelo «{nombre}» no existe: llene sus valores o créelo en la aplicación.» (referencia a un modelo que no existe), ««{columna}» no aplica a la fórmula «{fórmula}».» (D32), «El modelo «{nombre}» ya existe para {servicio}: el servicio de un modelo no se cambia.», y los de fórmula y parámetros de hoy. En «Tarifas» y «Tarifas base»: «Falta «Modelo».», «El modelo «{nombre}» no existe: defínalo en la hoja «Modelos» o créelo en la aplicación.» y «El modelo «{nombre}» tiene un error en la hoja «Modelos» (fila {n}).». En «Tarifas base» siguen «Fila repetida: la fila {n} ya trae esa tarifa base.» y los del tipo y el perecedero de `P07A/` D29. En «Precios base»: los de «Tarifas base» de hoy para precios y montacargas (`P07A/` C-F07A-17).
- **Pasan a «Modelos»:** los mensajes de las columnas que ya no están en «Tarifas» («Papelería debe ser Sí o No.», «IVA incluido debe ser Sí o No.», «La fórmula «{texto}» no existe.» y los de los parámetros).

##### C-F07M-12 · `POST rates/agreements/import` (modificado)
- **Qué cambia:** `applied` suma `models` y `basePrices`. Orden de aplicación de D36.

### 2.3 Esquemas Zod y tipos

`F/features/rates/contracts/tariff-model.ts` (nuevo):

```ts
import { z } from "zod";
import { dataSchema, dateOnlySchema, dateTimeSchema, guidSchema, listQueryBaseSchema, pagedSchema } from "~/shared/contracts/api";
import { merchandiseTypeRefSchema } from "~/features/administration/contracts/merchandise-type";
import { agreementTariffStatusSchema } from "./agreement";
import { importOutcomeSchema } from "./agreement-import";

const codeNameRefSchema = z.object({ id: guidSchema, code: z.string(), name: z.string() });
const formulaRefSchema = z.object({ code: z.string(), name: z.string() });
const customerRefSchema = z.object({ id: guidSchema, name: z.string(), idNumber: z.string() });
const parametersSchema = z.record(z.string(), z.string());

// ── C-F07M-01 a C-F07M-05 · catálogo de modelos ───────────────────────
export const tariffModelRefSchema = z.object({ id: guidSchema, name: z.string() });
export const tariffModelSchema = z.object({
  id: guidSchema,
  name: z.string(),
  service: codeNameRefSchema,
  formula: formulaRefSchema,
  parameters: parametersSchema,
  paperwork: z.boolean(),
  taxIncluded: z.boolean(),
  usageCount: z.int().min(0),
  outdatedUsageCount: z.int().min(0),
  createdAt: dateTimeSchema,
  updatedAt: dateTimeSchema.nullable(),
});
export const tariffModelUsageSchema = z.object({
  tariffId: guidSchema,
  customer: customerRefSchema,
  merchandiseType: merchandiseTypeRefSchema.nullable(),
  appliesToPerishable: z.boolean().nullable(),
  operationModality: codeNameRefSchema.nullable(),
  validFrom: dateOnlySchema,
  validUntil: dateOnlySchema.nullable(),
  status: agreementTariffStatusSchema,
  matchesModel: z.boolean(),
});
export const tariffModelDetailSchema = tariffModelSchema.extend({ usages: z.array(tariffModelUsageSchema) });
export const tariffModelListQuerySchema = listQueryBaseSchema.extend({
  sortField: z.enum(["name", "serviceName", "formulaName", "usageCount", "updatedAt"]).optional(),
  name: z.string().optional(),
  serviceId: guidSchema.optional(),
  formulaCode: z.string().optional(),
});
export const tariffModelUpdateSchema = z.object({
  name: z.string().trim().min(3, "El nombre debe tener entre 3 y 80 caracteres.").max(80, "El nombre debe tener entre 3 y 80 caracteres."),
  formulaCode: z.string().min(1, "Elija la fórmula."),
  parameters: parametersSchema,
  paperwork: z.boolean(),
  taxIncluded: z.boolean(),
});
export const tariffModelCreateSchema = tariffModelUpdateSchema.extend({ serviceId: guidSchema });
export const tariffModelDeleteResultSchema = z.object({ detachedTariffs: z.int().min(0) });

// ── C-F07M-06 y C-F07M-07 · aplicar una tarifa a varios ───────────────
export const bulkTariffTargetSchema = z.object({
  customerId: guidSchema,
  merchandiseTypeId: guidSchema.nullable(),
  operationModalityId: guidSchema.nullable(),
  appliesToPerishable: z.boolean().nullable(),
});
export const bulkTariffInputSchema = z.object({
  serviceId: guidSchema,
  formulaCode: z.string().min(1, "Elija la fórmula."),
  parameters: parametersSchema,
  paperwork: z.boolean(),
  taxIncluded: z.boolean(),
  validFrom: dateOnlySchema,
  sourceModelId: guidSchema.nullable(),
  targets: z.array(bulkTariffTargetSchema).min(1, "Marque al menos un cliente.").max(200, "Máximo 200 clientes por vez."),
});
export const bulkTariffItemSchema = z.object({
  customer: customerRefSchema,
  merchandiseType: merchandiseTypeRefSchema.nullable(),
  appliesToPerishable: z.boolean().nullable(),
  operationModality: codeNameRefSchema.nullable(),
  outcome: importOutcomeSchema,
  message: z.string(),
  current: z
    .object({
      tariffId: guidSchema,
      formula: formulaRefSchema,
      parameters: parametersSchema,
      paperwork: z.boolean(),
      taxIncluded: z.boolean(),
      validFrom: dateOnlySchema,
    })
    .nullable(),
  validUntil: dateOnlySchema.nullable(),
  selectable: z.boolean(),
});
export const bulkTariffResultSchema = z.object({
  validFrom: dateOnlySchema,
  items: z.array(bulkTariffItemSchema),
  counts: z.object({
    new: z.int().min(0),
    replaces: z.int().min(0),
    updates: z.int().min(0),
    unchanged: z.int().min(0),
    errors: z.int().min(0),
  }),
  applied: z.object({ tariffs: z.int().min(0), customers: z.int().min(0) }).nullable(),
});

export const tariffModelListResponseSchema = pagedSchema(tariffModelSchema);
export const tariffModelResponseSchema = dataSchema(tariffModelSchema);
export const tariffModelDetailResponseSchema = dataSchema(tariffModelDetailSchema);
export const tariffModelDeleteResponseSchema = dataSchema(tariffModelDeleteResultSchema);
export const bulkTariffResponseSchema = dataSchema(bulkTariffResultSchema);

export type TariffModel = z.infer<typeof tariffModelSchema>;
export type TariffModelDetail = z.infer<typeof tariffModelDetailSchema>;
export type TariffModelUsage = z.infer<typeof tariffModelUsageSchema>;
export type TariffModelListQuery = z.infer<typeof tariffModelListQuerySchema>;
export type TariffModelCreate = z.infer<typeof tariffModelCreateSchema>;
export type TariffModelUpdate = z.infer<typeof tariffModelUpdateSchema>;
export type BulkTariffTarget = z.infer<typeof bulkTariffTargetSchema>;
export type BulkTariffInput = z.infer<typeof bulkTariffInputSchema>;
export type BulkTariffItem = z.infer<typeof bulkTariffItemSchema>;
export type BulkTariffResult = z.infer<typeof bulkTariffResultSchema>;
```

Cambios en esquemas que ya existen:

- `F/features/rates/contracts/agreement.ts:11-46` (C-F07M-08): `agreementTariffSchema` suma `sourceModel: tariffModelRefSchema.nullable().default(null)` (con `default` para que la rama del frontend siga leyendo el API de `fase-2` hasta la integración); `agreementTariffUpdateSchema` suma `sourceModelId: guidSchema.nullable().optional()`. Para no cruzar importaciones, `tariffModelRefSchema` se declara en `agreement.ts` y `tariff-model.ts` lo vuelve a exportar.
- `F/features/rates/contracts/customer-agreement.ts` (C-F07M-09): `customerAgreementListQuerySchema` suma `tariffModelId: guidSchema.optional()`.
- `F/features/rates/contracts/agreement-import.ts:10-50` (C-F07M-11 y C-F07M-12): `importSheetSchema` suma `"Models"` y `"BasePrices"`; `agreementImportRowSchema` suma `modelName: z.string().nullable()`; `sheets` suma `models` y `basePrices`; `applied` suma `models` y `basePrices`.

### 2.4 La plantilla nueva, hoja por hoja

Como hoy (`P07/` D38, D61): fila 1 con el rótulo, fila 2 con la clave técnica (oculta y protegida), datos desde la fila 3; el lector ubica las columnas por la clave (`BA/Agreements/Import/AgreementTemplateReader.cs:62-92`) e ignora las columnas que no conoce. Nombres en español con listas desplegables; el lector acepta nombre o código, sin mayúsculas ni tildes.

| Hoja | Columnas | Antes |
| --- | --- | --- |
| Instrucciones | Texto de abajo | Texto |
| Clientes | 6, sin cambios | 6 |
| Importadores | 2, sin cambios | 2 |
| Facturar a | 3, sin cambios | 3 |
| Retenciones | 3, sin cambios | 3 |
| **Modelos** (nueva) | **11** | — |
| **Tarifas** | **5** | 38 |
| **Precios base** (nueva) | **6** | 40 (la hoja «Tarifas base» única) |
| **Tarifas base** | **4** | 40 |
| Catálogos | Listas | Listas |

**Hoja «Modelos»** (clave · rótulo · lista desplegable):

| # | Clave | Rótulo | Lista |
| --- | --- | --- | --- |
| 1 | `modelName` | Nombre del modelo | — |
| 2 | `service` | Servicio (vacío = Almacenamiento) | Servicios activos |
| 3 | `formula` | Fórmula | Las seis comunes |
| 4 | `rate` | Tarifa ($) | — |
| 5 | `percentage` | Porcentaje (%) | — |
| 6 | `weightUnit` | Unidad de peso (Tonelada o Kilo) | Tonelada, Kilo |
| 7 | `cargoUnitTypeCode` | Tipo de unidad de carga | Tipos activos |
| 8 | `minimum` | Mínimo a cobrar ($) | — |
| 9 | `minimumIncludesVat` | El mínimo incluye IVA (Sí o No; vacío = Sí) | Sí, No |
| 10 | `paperwork` | Papelería (Sí o No) | Sí, No |
| 11 | `taxIncluded` | IVA incluido (Sí o No) | Sí, No |

Qué columnas usa cada fórmula (D32); con asterisco, las obligatorias:

| Fórmula | Columnas |
| --- | --- |
| Porcentaje del valor de la mercancía (prorrateado por saldo) | Porcentaje*, Mínimo a cobrar*, El mínimo incluye IVA |
| Por tonelada o kilo con mínimo | Tarifa*, Unidad de peso*, Mínimo a cobrar*, El mínimo incluye IVA |
| Por vehículo | Tarifa* |
| Fijo | Tarifa* |
| Por unidad de carga | Tarifa*, Tipo de unidad de carga* |
| Por cantidad (embalaje) | Tarifa* |

«Fórmula», «Papelería» e «IVA incluido» son obligatorias en toda fila de definición (hoy una celda vacía vale «No»; en «Modelos» se exige escribirla, para que un «IVA incluido» olvidado no cobre de más). La obligatoriedad de cada valor es la del calculador de la fórmula, con sus mensajes de hoy. Números con coma o punto; una celda con formato de porcentaje se lee como el número que muestra (0,3 % → 0,3), como hoy.

**Hoja «Tarifas»:**

| # | Clave | Rótulo | Lista |
| --- | --- | --- | --- |
| 1 | `customerNit` | NIT del cliente | — |
| 2 | `merchandiseType` | Tipo de mercancía (vacío = todos) | Tipos activos; acepta uno nuevo, que se crea (`P07A/` D12) |
| 3 | `modality` | Modalidad (vacío = todas) | Modalidades |
| 4 | `model` | Modelo | Los nombres de la hoja «Modelos» (`Modelos!A3:A2002`) |
| 5 | `validFrom` | Vigente desde (dd/mm/aaaa; vacío = hoy) | — |

Opcional, D19: `perishable` «Perecedero (Sí, No o vacío)».

**Hoja «Precios base»** (las clases (a) y (b) de `P07A/` D30, con sus reglas de hoy):

| # | Clave | Rótulo |
| --- | --- | --- |
| 1 | `service` | Servicio |
| 2 | `forkliftVehicleType` | Tipo de vehículo (solo Montacargas) |
| 3 | `price` | Precio |
| 4 | `taxIncluded` | IVA incluido (Sí o No) |
| 5 | `vatPercent` | IVA del servicio (%) (vacío = no cambia) |
| 6 | `validFrom` | Vigente desde (dd/mm/aaaa) |

Una fila de Montacargas con tipo de vehículo y precio es la tarifa por tipo de vehículo («Vigente desde» no aplica). Una fila de otro servicio con precio es el precio base con vigencia. Una fila con el servicio y solo «IVA del servicio (%)» cambia el IVA de ese servicio, también el de Almacenamiento (`P07A/` D46).

**Hoja «Tarifas base»** (la clase (c) de `P07A/` D30: la tarifa base por fórmula, sin vigencia):

| # | Clave | Rótulo |
| --- | --- | --- |
| 1 | `model` | Modelo |
| 2 | `merchandiseType` | Tipo de mercancía (vacío = todos) |
| 3 | `modality` | Modalidad (vacío = todas) |
| 4 | `perishable` | Perecedero (Sí, No o vacío) |

El servicio sale del modelo. Con una tarifa base activa del mismo ámbito: «Actualiza la tarifa base» o «Sin cambios»; si no, «Nueva» (como hoy).

**Hoja «Catálogos»:** servicios con su IVA, modalidades, tipos de mercancía (con «Perecedero»), tipos de unidad de carga, tipos de vehículo del montacargas, ciclos, y la tabla «Fórmula · Columnas que se llenan» de arriba. Sale la tabla de parámetros de todas las fórmulas.

**Nombre automático de un modelo** (`TariffModelNaming`, D35; el mismo criterio nombra los modelos del borrador, §14): lo que cobra, en es-CO. «{porcentaje} % del valor · mín. {mínimo}», «{tarifa} por tonelada · mín. {mínimo}» (o «por kilo»), «{tarifa} por vehículo», «{tarifa} fijo», «{tarifa} por {tipo de unidad de carga}», «{tarifa} por unidad»; después « + papelería» y « · IVA incluido» si aplican; y, antes, «{servicio}: » si no es Almacenamiento. Si el nombre ya es de otro modelo con otras condiciones, suma « (2)», « (3)»… Nunca lleva el nombre de un cliente.

**Texto de la hoja «Instrucciones»** (literal; el ejecutor conserva los párrafos de hoy para «Clientes», «Importadores», «Facturar a» y «Retenciones»):

```text
CÓMO LLENAR ESTA PLANTILLA

1. Las tarifas se llenan en dos pasos.
   - En la hoja «Modelos» escriba cada tarifa distinta UNA sola vez y póngale un nombre que diga lo que cobra.
     Ejemplo: «0,3 % del valor · mín. $ 250.000 + papelería».
   - En la hoja «Tarifas» escriba una fila por cliente y elija su modelo en la lista.
   Si veinte clientes tienen la misma tarifa, es un solo modelo y veinte filas en «Tarifas».

2. Hoja «Modelos»: elija la fórmula y llene solo las columnas de esa fórmula.
   - Porcentaje del valor: Porcentaje y Mínimo a cobrar.
   - Por tonelada o kilo con mínimo: Tarifa, Unidad de peso y Mínimo a cobrar.
   - Por vehículo, Fijo o Por cantidad: Tarifa.
   - Por unidad de carga: Tarifa y Tipo de unidad de carga.
   Papelería e IVA incluido se escriben siempre, con Sí o No. Si deja el Servicio vacío, es Almacenamiento.

3. Las fórmulas «Descargada o sobre vehículo», «Por tramos» y «Según el valor», y las opciones poco usadas de las
   demás, se crean en la aplicación: Tarifas y acuerdos › Modelos de tarifa. Aquí salen con su nombre y sin
   valores: puede elegirlas en «Tarifas», pero no las llene.

4. Hoja «Tarifas»: NIT del cliente, tipo de mercancía (vacío = todos), modalidad (vacío = todas), modelo y desde
   qué día rige (vacío = hoy). La tarifa nueva reemplaza a la anterior desde esa fecha.

5. Hoja «Precios base»: báscula, guía de salida, papelería y montacargas por tipo de vehículo.
   Hoja «Tarifas base»: la tarifa de almacenamiento para quien no tiene tarifa propia; lleva un modelo.

6. Si un cliente cobra igual que la tarifa base, no le ponga tarifa: seguirá la base cuando cambie.

7. Cambiar un modelo aquí no cambia las tarifas que ya tienen los clientes. Para cambiarlas, vuelva a ponerlas en
   «Tarifas» con la fecha nueva, o use «Aplicar tarifa a varios» en la aplicación.

8. Suba el archivo en Tarifas y acuerdos › Clientes y acuerdos › Importar plantilla. Primero verá qué hará cada
   fila; nada se guarda hasta que confirme. Una fila con error no se carga y no frena las demás.
```

Con tarifas que la hoja no puede expresar (D35), la descarga agrega al final: «{n} tarifas de este archivo no salen en «Tarifas» porque no tienen modelo: guárdelas como modelo en la aplicación.».

### 2.5 Pantallas y sus endpoints

| Pantalla | Endpoints |
| --- | --- |
| «Modelos de tarifa» (lista, alta, edición, borrado y detalle) | C-F07M-01 a C-F07M-05; C-F07-32 (simulador); catálogos de hoy |
| «Agregar tarifa» y «Editar tarifa» (cliente y tarifa base) | C-F07M-01 (`all=true`), C-F07M-03, C-F07M-08; C-F07-43 a C-F07-45 |
| «Aplicar tarifa a varios» | C-F07M-09, C-F07M-02 (entrada por modelo), C-F07M-06, C-F07M-07; C-F07M-01 y C-F07M-03 por el formulario |
| «Importar plantilla» | C-F07M-10 a C-F07M-12 |
| Fila expandida de «Clientes y acuerdos» | C-F07M-08 (`sourceModel`) |

**«Modelos de tarifa»** (`F/pages/rates/tariff-models/index.vue`; PI-01 a PI-05, PI-08, PI-12). La tabla es la página (`AppDataTable`), como «Clientes y acuerdos».

- **Columnas:** Modelo (nombre) ↕ · Servicio ↕ · Tarifa (el resumen de `F/features/rates/utils/tariff-summary.ts:24` y, debajo, «fórmula · papelería · IVA incluido», atenuado, como la fila expandida de `P07R/` D14) · Clientes (el número de tarifas que lo usan ↕; con tarifas en la versión anterior, un `AppAlertIcon` `warn`: «{n} con la versión anterior del modelo») · Actualizado ↕ · Acciones.
- **Filtros por columna:** nombre, servicio (lista) y fórmula (lista, en la columna «Tarifa»). Sin pestañas ni búsqueda global.
- **Barra:** «+ Nuevo modelo» (acción primaria) y, a la derecha, «Guía de fórmulas» (`FormulaGuideDrawer`), «Limpiar filtros» y «Exportar».
- **Acciones de la fila:** son cuatro, así que van en el menú ⋮ de `AppRowActions`: «Ver», «Editar», «Aplicar a varios clientes» y «Eliminar» (`danger`, con separador).
- **Alta y edición:** `TariffForm` en modo `model` (D39, D40): título «Nuevo modelo» o «Editar modelo»; «Nombre del modelo» primero; el servicio (fijo al editar); «Cómo se cobra» con la fórmula, sus parámetros, papelería e IVA incluido; el simulador a la derecha; pie «Cancelar» / «Guardar modelo». Sin «Partir de un modelo» ni «Guardar como modelo».
- **Después de guardar una edición con `usageCount` > 0** (D16): confirmación «Modelo guardado. {n} tarifas de clientes siguen con la versión anterior. ¿Aplicar el cambio ahora?», con «Ahora no» y «Aplicar a esas tarifas», que abre `BulkTariffDialog` por la entrada del modelo.
- **Detalle** (`TariffModelDrawer`, con `AppDetailDrawer`; PI-12): encabezado con el nombre y, de subtítulo, «{servicio} · {fórmula}»; menú «Acciones» con «Editar», «Aplicar a varios clientes» y «Eliminar»; sin pie. Secciones: «Cómo cobra» (fórmula con su ⓘ de la guía, cada parámetro con su rótulo y valor, papelería e IVA incluido, en `.app-detail-grid`) y «Clientes que lo usan» (`count`; tabla `size="small"`, `flush`: Cliente (nombre y NIT) · Tipo de mercancía · Modalidad · Vigencia con su etiqueta «Vigente» o «Programada»; un `AppAlertIcon` `warn` junto al cliente si `matchesModel` es falso: «Tiene la versión anterior del modelo»; el nombre enlaza a `/rates/agreements?customer={id}`, `P07R/` D27). Vacío: «Ningún cliente usa este modelo.».
- **Eliminar:** confirmación «¿Eliminar el modelo «{nombre}»?» y, si tiene uso, «{n} tarifas salieron de este modelo y no cambian.».

**«Agregar tarifa» y «Editar tarifa»** (`TariffForm` en los modos `agreement` y `base`, con `TariffFormBody`; D39 a D41). Solo cambia «Cómo se cobra»:

- Primero, «Partir de un modelo» (`Select` con filtro y «Ninguno»; cada opción muestra el nombre y, debajo, su resumen; solo modelos que la fórmula del servicio permite). Elegir uno carga servicio (en el modo `agreement`, si la tarifa es nueva), fórmula, parámetros, papelería e IVA incluido; todo sigue editable. Si después se cambia un valor, bajo el campo queda en una línea «Modificada: ya no es igual al modelo.».
- Al final, tras «Papelería» e «IVA incluido»: el interruptor «Guardar como modelo» y, al lado, «Nombre del modelo» (D40), con el nombre automático propuesto al encender el interruptor.

**«Aplicar tarifa a varios»** (`BulkTariffDialog`; D3, D4, D15, D16, D42). Botón «Aplicar tarifa a varios» en la barra de «Clientes y acuerdos», a la derecha, antes de «Guía de fórmulas» (`F/pages/rates/agreements/index.vue:213-233`). Título «Aplicar tarifa a varios»; en la segunda línea del encabezado, el paso.

- **Paso 1, «Tarifa»:** `TariffFormBody` completo, con «A qué se aplica» (servicio, vigente desde, tipo de mercancía, perecedero y modalidad) y «Cómo se cobra» (con «Partir de un modelo» y «Guardar como modelo»), y el simulador. «Continuar» valida como «Guardar tarifa».
- **Paso 2, «Clientes»:** tabla compacta con casilla (como la del reajuste anual, `F/features/rates/components/TariffAdjustmentDialog.vue`): Cliente (nombre y NIT) · Importadores · Tarifas vigentes. Arriba, en una línea: buscador por nombre o NIT, el filtro «Usa el modelo» (lista de modelos), «Solo marcados» y «Marcar los {n} del filtro». La selección se conserva al buscar y al cambiar de página. Pie: «{n} clientes marcados» y «Continuar» (deshabilitado sin marcados; con más de 200, «Máximo 200 clientes por vez.»).
- **Paso 3, «Vista previa»:** franja de una línea con los conteos (PI-15): «{a} nuevas · {b} reemplazan · {c} sin cambios · {d} con error». Tabla: casilla · Cliente · Tarifa actual (resumen y «desde {fecha}», o «Sin tarifa propia») · Qué pasa (etiqueta con el tono de la importación y el mensaje; si `validUntil` viene, «Rige hasta {fecha}: hay otra programada.»). «Sin cambios» y error salen sin casilla. Botón «Aplicar a {n} clientes». Al terminar: aviso «Tarifa aplicada a {n} clientes.», se cierra y la lista se refresca.
- **Entrada por un modelo** (D16 y la acción «Aplicar a varios clientes» del modelo cuando tiene uso): título «Aplicar el modelo a sus tarifas» y, de subtítulo, el nombre del modelo. Paso 1: el resumen del modelo de solo lectura y «Rige desde». Paso 2: «Tarifas que usan el modelo» (Cliente · Tipo de mercancía · Modalidad · Vigencia), todas marcadas, cada una con su ámbito. Paso 3: la misma vista previa, con el tipo y la modalidad bajo el cliente. Desde un modelo sin uso, «Aplicar a varios clientes» abre la entrada normal con el modelo ya cargado en el paso 1.

**«Importar plantilla»** (`F/pages/rates/agreements/import.vue`, `AgreementImportPreview.vue`): las hojas «Modelos» y «Precios base» en el resumen y en la tabla (`IMPORT_SHEET_LABELS`, `importSheetsText` e `importAppliedText` de `F/features/rates/utils/agreement-import.ts:7-61`); la columna «Fórmula» pasa a «Modelo» (el nombre del modelo; en la hoja «Modelos», la fórmula debajo, atenuada). El rechazo de la plantilla anterior (D14) se muestra como error de la zona de carga, con «Descargar plantilla» al lado.

**Fila expandida de «Clientes y acuerdos»** (`CustomerTariffsBlock.vue`): D43.

---

## 3. Archivos que se tocan

### 3.1 Backend

| Archivo | Qué |
| --- | --- |
| `B/Wms.Domain/Entities/Agreement/TariffModel.cs`, `TariffModelParameter.cs` (nuevos) | D22 |
| `B/Wms.Domain/Entities/Agreement/AgreementService.cs:15-46`, `:73-80` | `SourceTariffModelId` y su navegación; se fija al crear y en `UpdateTerms` (D26) |
| `B/Wms.Domain/Entities/Agreement/Agreement.cs:131-141` | `AgreementTariffTerms` suma `SourceTariffModelId` (nulo por omisión, para no tocar los demás llamadores) |
| `B/Wms.Infrastructure/Persistence/Configurations/Agreement/` | `TariffModelConfiguration.cs` y `TariffModelParameterConfiguration.cs` (nuevos); `AgreementServiceConfiguration.cs:12-75` suma la llave foránea |
| `B/Wms.Infrastructure/Persistence/AppDbContext.cs:58-65` | `DbSet<TariffModel>` |
| `B/Wms.Infrastructure/Migrations/` | `TariffModels`, generada con `dotnet ef` (§4) |
| `BA/TariffModels/` (nuevo) | Consultas, comandos, validadores y DTO de C-F07M-01 a C-F07M-05; reglas puras `TariffModelRules` (nombre, comparación de condiciones, uso) |
| `BA/Agreements/Commands/BulkTariff/` (nuevo) | C-F07M-06 y C-F07M-07; regla pura `BulkTariffPlanner` (resultado por destino, D29) |
| `BA/Agreements/Commands/AddAgreementTariff/` (`AddAgreementTariffCommand.cs:10-19`, `AddAgreementTariffHandler.cs:20-60`), `UpdateAgreementTariff/`, `ApplyTariffAdjustment/` | `sourceModelId` y D26 |
| `BA/Agreements/Common/AgreementDtos.cs`, `AgreementTariffRules.cs:95-123` | `SourceModel` en el DTO y su `Include` |
| `BA/Agreements/Queries/GetRatesCustomers/GetRatesCustomersQuery.cs:12-28` y su manejador | Filtro `tariffModelId` (C-F07M-09) |
| `B/Wms.Api/Controllers/v1/RatesTariffModelsController.cs` (nuevo) | `rates/tariff-models`, `BillingAccess` |
| `B/Wms.Api/Controllers/v1/RatesAgreementsController.cs:22-24`, `:75-95` | Acciones `bulk-tariff/preview` y `bulk-tariff` |
| `BA/Agreements/Import/AgreementTemplateLayout.cs:89-131` | Hojas y columnas de §2.4: `Models`, `Tariffs` corta, `BasePrices`, `BaseTariffs` corta; `DataSheets` |
| `BA/Agreements/Import/SimpleModelSheet.cs`, `TariffModelNaming.cs` (nuevos) | D32 a D35: fórmulas comunes, columnas por fórmula, si un modelo se puede expresar, nombre automático |
| `BA/Agreements/Import/AgreementTemplateCatalog.cs:94-138` | Salen las columnas de parámetros por fórmula; quedan los catálogos |
| `BA/Agreements/Import/AgreementTemplateWorkbook.cs:77-205`, `:267-376`, `:376-524` | Escritura de las hojas nuevas, listas desplegables, «Catálogos» e «Instrucciones» |
| `BA/Agreements/Import/AgreementTemplateReader.cs:8-43` | `AgreementTemplateFile` con `Models` y `BasePrices`; detección de la plantilla anterior antes de exigir hojas (D37) |
| `BA/Agreements/Import/AgreementImportService.cs:45-205` (descarga), `:273-330` (orquestación), `:618-811` (tarifas y parámetros), `:849-1136` (tarifas base) | D35 y D36: importar modelos, resolver el modelo de cada fila, partir la base en dos hojas |
| `BA/Agreements/Import/AgreementImportRules.cs:63-65`, `:342-410` | Mensajes nuevos de C-F07M-11 |
| `BA/Agreements/Import/AgreementImportDtos.cs:4-59`, `BaseTariffRules.cs:8-16` | Hojas, `ModelName`, conteos |

### 3.2 Frontend

| Archivo | Qué |
| --- | --- |
| `F/features/rates/contracts/tariff-model.ts` (nuevo); `agreement.ts:11-46`, `customer-agreement.ts`, `agreement-import.ts:10-50` | §2.3 |
| `F/features/rates/services/tariff-model.source.ts`, `bulk-tariff.source.ts` (nuevos), con sus `mocks/` en la maquetación y sus `*.http.ts` en la integración | `PM/` §5.2. `bulk-tariff.source.ts` incluye `customers(query)`, que en la integración llama a C-F07M-09 |
| `F/features/rates/services/agreement-import.source.ts` | Vuelve a la simulada en FE-2 y a la real en la integración, como en los ajustes (`FT/unit/guards/mock-sources.spec.ts:40-44`) |
| `F/features/rates/composables/tariff-model.queries.ts` (nuevo) | Consultas y mutaciones; invalidan el prefijo de `ratesKeys` |
| `F/features/rates/components/TariffFormBody.vue` (nuevo), `TariffForm.vue:49-63`, `:229-284` | D39 a D41 |
| `F/features/rates/components/TariffModelDrawer.vue`, `BulkTariffDialog.vue`, `BulkTariffCustomerPicker.vue`, `BulkTariffPreviewTable.vue` (nuevos) | §2.5 |
| `F/features/rates/utils/tariff-model.ts` (nuevo) | Nombre propuesto, comparación con el modelo, destinos de una selección |
| `F/pages/rates/tariff-models/index.vue` (nuevo) | Lista |
| `F/pages/rates/agreements/index.vue:204-233`, `:293-296` | Botón y diálogo de «Aplicar tarifa a varios» |
| `F/features/rates/components/CustomerTariffsBlock.vue` | D43 |
| `F/pages/rates/agreements/import.vue`, `F/features/rates/components/AgreementImportPreview.vue`, `F/features/rates/utils/agreement-import.ts:7-61` | Hojas nuevas y rechazo de la anterior |
| `F/components/layout/menu-model.ts:167-174` | Ítem «Modelos de tarifa» (integración) |
| `FT/unit/guards/list-pattern-routes.ts:53-56`, `FT/unit/guards/mock-sources.spec.ts:32`, `:46-77` | La ruta nueva; `MAQUETACION_PAGES` en la maquetación e `INTEGRATED_SOURCES` en la integración |
| `FT/` | Pruebas de §5 |

### 3.3 Docs

Este plan, sus cuatro prompts, `D/planes/README.md`, la matriz y, en la integración, los cambios de §10.1 y los casos en `D/qa/casos-qa2-f07-tarifas-acuerdos-2026-11-28.md`.

---

## 4. Esquema y migraciones

Una migración, `TariffModels` (BE-1), generada y aplicada por el agente con `dotnet ef` en local, después de `20261129171837_CustomerImporterLinks`. Las bases locales se recrean (`DEC-006`): sin conversión de datos.

1. Tabla `tariff_models`: `id` (el dominio lo genera, `ValueGeneratedNever`), `name` (80), `normalized_name` (80), `service_id`, `formula_type_id`, `tax_included` (por omisión falso), `linked_service_id` (nulo), `created_at`, `updated_at` (nulo). Índice único en `normalized_name` (`idx_tariff_model_normalized_name_unique`). Llaves foráneas a servicio, fórmula y servicio enlazado con `Restrict`, como `agreement_services`.
2. Tabla `tariff_model_parameters`: `id` (`ValueGeneratedNever`), `tariff_model_id`, `key` (64), `value`, `data_type` (texto, 16). Índice único (`tariff_model_id`, `key`). Llave foránea al modelo con `Cascade`.
3. Columna `agreement_services.source_tariff_model_id` (nula), con índice y llave foránea a `tariff_models` con `SetNull`.

Sin semilla: el catálogo arranca vacío y lo llenan la plantilla y la pantalla. `ServicePricingRule` no cambia (la tarifa base no guarda su modelo; la descarga lo encuentra por sus condiciones, D35).

---

## 5. Pruebas

| Proyecto | Prueba | Escenario |
| --- | --- | --- |
| `Wms.Tests` | `Agreements/TariffModelRulesTests.cs` (nueva) | Nombre: largo y unicidad normalizada; condiciones iguales o distintas al modelo (parámetros por omisión, decimales); uso y «versión anterior» |
| `Wms.Tests` | `Agreements/BulkTariffPlannerTests.cs` (nueva) | Cada resultado de D29: sin tarifa, reemplaza, misma fecha, mismas condiciones, programada posterior (`validUntil`), destino repetido |
| `Wms.Tests` | `Agreements/SimpleModelSheetTests.cs`, `TariffModelNamingTests.cs` (nuevas) | Columnas por fórmula, celda que no aplica, modelo que la hoja puede o no expresar; nombres de las seis fórmulas, sufijos y repetidos |
| `Wms.Tests` | `Agreements/AgreementImportRulesTests.cs`, `AgreementTemplateWorkbookTests.cs`, `BaseTariffRulesTests.cs` (ajustadas) | Hojas y columnas de §2.4, listas desplegables, fila 2 oculta, mensajes nuevos |
| `Wms.IntegrationTests` | `Billing/TariffModelsTests.cs` (nueva) | C-F07M-01 a C-F07M-05: respuestas, filtros, orden, 400, 404 y 409; borrar deja las tarifas sin referencia |
| `Wms.IntegrationTests` | `Billing/BulkTariffTests.cs` (nueva) | C-F07M-06 y C-F07M-07: vista previa y aplicar; todo o nada; 409 si algo cambió; tope de 200 |
| `Wms.IntegrationTests` | `Billing/RatesAgreementsTests.cs`, `RatesCustomersTests.cs`, `TariffAdjustmentEndpointTests.cs` (ajustadas) | `sourceModel` y D26; filtro `tariffModelId` |
| `Wms.IntegrationTests` | `Billing/AgreementImportTests.cs`, `AgreementImportBaseTariffsTests.cs` (ajustadas a la plantilla nueva) | C-F07M-10 a C-F07M-12: modelos nuevos, actualizados y de referencia; tarifas por modelo; «vigente desde» vacío; plantilla anterior rechazada; descargar e importar sin cambios da «Sin cambios»; precios base y tarifas base |
| Vitest | `test/unit/rates/tariff-model.spec.ts` (nueva) | Datos simulados contra sus esquemas Zod; utilidades de `tariff-model.ts` |
| Vitest | `test/components/rates/TariffForm.spec.ts` y `CustomerTariffsBlock.spec.ts` (ajustadas); `TariffModelDrawer.spec.ts` y `BulkTariffDialog.spec.ts` (nuevas) | «Partir de un modelo», «Guardar como modelo», modo `model` y D43; detalle y uso; los tres pasos y las dos entradas |
| Vitest | `test/components/rates/AgreementImportPreview.spec.ts` (nueva) y `test/unit/rates/agreement-import.spec.ts` (nueva) | Hojas nuevas, columna «Modelo» y textos del resumen |
| Vitest | `test/unit/guards/` | Las guardias de siempre, con la ruta y las fuentes nuevas |

Los datos simulados que las pruebas siguen usando después de la integración viven en `test/fixtures/rates/`, como los de hoy.

---

## 6. Casos QA

Datos ficticios. «API» se verifica con una prueba de integración o con `curl` contra el API local; «Pantalla», en el navegador con Playwright headless.

### 6.1 Parte 1 (API)

| ID | Regla | Precondición | Pasos | Resultado esperado | Verif. |
| --- | --- | --- | --- | --- | --- |
| QA2-F07M-001 | D22, D24 | — | `POST rates/tariff-models` con «Porcentaje del valor», 0,3 % y mínimo | 201; el modelo sale en C-F07M-01 con `usageCount` 0 | API |
| QA2-F07M-002 | D23 | El modelo de 001 | `POST` con el mismo nombre en mayúsculas y con tilde | 409 «Ya existe un modelo con el nombre…» | API |
| QA2-F07M-003 | D24 | — | `POST` con una fórmula de Almacenamiento y el servicio Báscula; y con un parámetro inválido | 400 con los mensajes de C-F07-16 | API |
| QA2-F07M-004 | D5 | — | `POST` con «Por tramos» y con «Según el valor» | 201: la aplicación crea modelos de cualquier fórmula | API |
| QA2-F07M-005 | D26 | Modelo M; cliente A | `POST …/tariffs` de A con `sourceModelId` = M y las condiciones de M; otra con un valor cambiado | La primera responde `sourceModel` = M; la segunda, `sourceModel` nulo | API |
| QA2-F07M-006 | D27 | 005 | `GET rates/tariff-models/{M}` | `usages` con la tarifa de A, `matchesModel` verdadero, `usageCount` 1 | API |
| QA2-F07M-007 | D2, D26 | 005 | `PUT` de M con otro mínimo; `GET` de la tarifa de A | La tarifa de A no cambia; M responde `outdatedUsageCount` 1 | API |
| QA2-F07M-008 | D25 | 005 | `DELETE` de M | 200 con `detachedTariffs` 1; la tarifa de A sigue igual, con `sourceModel` nulo | API |
| QA2-F07M-009 | D17 | Modelo M | `PUT` de M: el servicio no viaja; cambia la fórmula | 200; el servicio es el mismo | API |
| QA2-F07M-010 | D28, D29 | Tres clientes: A sin tarifa, B con tarifa general vigente, C con la misma tarifa que se va a aplicar | `POST bulk-tariff/preview` con ámbito general | A «Nueva»; B «Reemplaza desde…» con `current`; C «Sin cambios», `selectable` falso; `counts` correctos; nada guardado | API |
| QA2-F07M-011 | D4, D28 | 010 | `POST bulk-tariff` con A y B | 200, `applied.tariffs` 2; la tarifa anterior de B termina el día antes | API |
| QA2-F07M-012 | D29 | B con una tarifa programada posterior en el ámbito | Vista previa con una fecha anterior a esa | `validUntil` = el día anterior a la programada | API |
| QA2-F07M-013 | D29 | D es un tercero sin el rol Cliente | Vista previa con D | `Error` «…no tiene el rol Cliente.», `selectable` falso | API |
| QA2-F07M-014 | D28 | 013 | `POST bulk-tariff` incluyendo a D | 409 «Algo cambió desde la vista previa…»; ninguna tarifa guardada | API |
| QA2-F07M-015 | D15 | — | Vista previa con 201 destinos; con ninguno; con un destino repetido | 400 con cada mensaje | API |
| QA2-F07M-016 | D16, D28 | M usado por A (general) y por B (un tipo de mercancía); M editado | Vista previa con `sourceModelId` = M y un destino por tarifa, cada uno con su ámbito | Cada destino «Reemplaza» en su propio ámbito | API |
| QA2-F07M-017 | D30 | 016 | `GET rates/customers?tariffModelId={M}` | Solo A y B | API |
| QA2-F07M-018 | D26 | Tarifa de A con modelo | Reajuste anual de A (C-F07R-03) | Las tarifas nuevas salen con `sourceModel` nulo | API |
| QA2-F07M-019 | D11, D12 | — | `GET rates/agreements/template` | Hojas de §2.4 con 6, 2, 3, 3, 11, 5, 6 y 4 columnas; fila 2 oculta; listas desplegables | API |
| QA2-F07M-020 | D6, D13 | Plantilla con un modelo nuevo y dos clientes que lo usan | Vista previa y confirmar | Modelos 1 «Nuevo modelo»; Tarifas 2 «Nueva», con `serviceName` y `formulaName` del modelo; las tarifas guardan su modelo | API |
| QA2-F07M-021 | P07/ D40 | 020 | Volver a importar el mismo archivo | Todo «Sin cambios» | API |
| QA2-F07M-022 | D13 | 020 | El mismo modelo con otro mínimo y una fila de «Tarifas» con fecha nueva | Modelos «Actualiza el modelo; 2 tarifas ya creadas no cambian»; la fila de «Tarifas» reemplaza con el valor nuevo; el otro cliente sigue con el anterior | API |
| QA2-F07M-023 | D32 | — | Modelo «Por vehículo» con «Porcentaje» lleno; modelo sin «Papelería» | Error «…no aplica a la fórmula…»; error «Falta «Papelería».» | API |
| QA2-F07M-024 | D33 | Un modelo «Por tramos» creado en la aplicación | Fila de referencia (nombre sin valores) y una fila de «Tarifas» que lo usa | Modelos «Sin cambios»; Tarifas «Nueva» con «Por tramos» | API |
| QA2-F07M-025 | D33 | — | Referencia a un modelo que no existe; «Tarifas» con un modelo que no está en la hoja ni en la aplicación; fórmula poco usada con nombre nuevo | Los tres mensajes de C-F07M-11; las filas de «Tarifas» que dependen de un modelo con error, con «…tiene un error en la hoja «Modelos»…» | API |
| QA2-F07M-026 | D20 | Cliente con una tarifa general vigente | «Tarifas» con el mismo modelo y sin fecha; con otro modelo y sin fecha | «Sin cambios»; «Reemplaza desde {hoy}» | API |
| QA2-F07M-027 | D19 | — | «Tarifas» con un tipo de mercancía nuevo; archivo con la columna opcional `perishable` | Crea el tipo, no perecedero; la columna se lee | API |
| QA2-F07M-028 | D14, D37 | Un archivo de la plantilla anterior | Vista previa | 400 «Esta plantilla es de la versión anterior…» | API |
| QA2-F07M-029 | D12 | — | «Precios base»: báscula con precio e IVA; montacargas por tipo de vehículo; Almacenamiento solo con IVA | Precio base con vigencia, tarifa de montacargas y «Actualiza el IVA de…», con las reglas de hoy | API |
| QA2-F07M-030 | D12 | Un modelo «Porcentaje del valor» | «Tarifas base» con el modelo y modalidad Importación; otra con «Perecedero: Sí» | «Nueva» las dos; importar otra vez, «Sin cambios»; cambiar el modelo, «Actualiza la tarifa base» | API |
| QA2-F07M-031 | D35 | Un cliente con una tarifa de modelo, una sin modelo de fórmula común y una sin modelo de «Por tramos» | `GET template?customerId=` | «Tarifas» con dos filas; «Modelos» con el catálogo más una fila con nombre automático; «Instrucciones» avisa de 1 tarifa que no sale | API |
| QA2-F07M-032 | D35 | 031 | Importar ese archivo sin tocarlo | El modelo automático «Nuevo modelo»; las tarifas «Sin cambios»; la tarifa de «Por tramos» sigue vigente | API |
| QA2-F07M-033 | D36 | — | Un archivo con las ocho hojas llenas y un error en un modelo | Se aplica todo lo válido en una transacción; `applied` con `models` y `basePrices` | API |
| QA2-F07M-034 | D31 | Usuario de Bodega | Cualquier endpoint de §2.1 | 403 | API |

### 6.2 Integración (navegador)

| ID | Regla | Pasos | Resultado esperado |
| --- | --- | --- | --- |
| QA2-F07M-040 | D7, D38 | Entrar como Facturación; abrir el menú «Tarifas y acuerdos» | «Modelos de tarifa» entre «Clientes y acuerdos» y «Tarifas de servicios»; un rol sin acceso no lo ve ni entra por la URL |
| QA2-F07M-041 | §2.5 | «+ Nuevo modelo»: nombre, fórmula «Por tonelada o kilo con mínimo», valores; guardar | El simulador responde; el modelo sale en la lista con su resumen y «0» clientes |
| QA2-F07M-042 | D5 | Crear un modelo «Por tramos» | Se guarda; la lista lo muestra |
| QA2-F07M-043 | D23 | Crear otro con el mismo nombre | El error sale en el campo; nada se guarda |
| QA2-F07M-044 | D18 | En un cliente, «Agregar tarifa» › «Partir de un modelo»; guardar | Los campos se cargan; la fila expandida dice « · Modelo: {nombre}»; el modelo cuenta 1 cliente |
| QA2-F07M-045 | D18, D26 | Partir de un modelo, cambiar el mínimo y guardar | Se ve «Modificada: ya no es igual al modelo.»; la tarifa queda sin modelo |
| QA2-F07M-046 | D18, D41 | «Agregar tarifa» con valores nuevos y «Guardar como modelo» | Crea el modelo y la tarifa; con un nombre repetido, el error sale en «Nombre del modelo» y no se guarda nada |
| QA2-F07M-047 | D18 | En «Tarifas de servicios», «Agregar tarifa» base partiendo de un modelo | La tarifa base se guarda con los valores del modelo |
| QA2-F07M-048 | D3, D15 | «Aplicar tarifa a varios»: llenar la tarifa, buscar por NIT, marcar tres clientes en dos búsquedas | La selección se conserva; «3 clientes marcados» |
| QA2-F07M-049 | D4 | Paso 3 con un cliente sin tarifa, uno con tarifa y uno con la misma | «Nueva», «Reemplaza desde…» con la tarifa actual, y «Sin cambios» sin casilla; los conteos de la franja coinciden |
| QA2-F07M-050 | D4 | Desmarcar el que reemplaza; «Aplicar a 1 clientes» | Solo ese cliente recibe la tarifa; el otro conserva la suya |
| QA2-F07M-051 | D15 | Filtro «Usa el modelo» y «Marcar los {n} del filtro» | Marca solo los clientes de ese modelo |
| QA2-F07M-052 | D16 | Editar un modelo que usan dos clientes; «Aplicar a esas tarifas»; confirmar | Abre con las dos tarifas marcadas, cada una con su tipo y modalidad; después, las dos tienen la versión nueva y el modelo ya no muestra el aviso |
| QA2-F07M-053 | D16 | Editar otro modelo usado y elegir «Ahora no» | Las tarifas no cambian; la lista muestra «{n} con la versión anterior del modelo» |
| QA2-F07M-054 | D25 | Eliminar un modelo usado | La confirmación dice cuántas tarifas salieron de él; las tarifas siguen y ya no dicen « · Modelo…» |
| QA2-F07M-055 | §2.5 | «Ver» un modelo | Drawer con «Cómo cobra» y «Clientes que lo usan»; el cliente enlaza a su fila en «Clientes y acuerdos» |
| QA2-F07M-056 | D11, D12 | «Descargar plantilla» y abrirla | Las hojas y columnas de §2.4; «Instrucciones» con el texto nuevo |
| QA2-F07M-057 | D6, D13 | Llenar un modelo y dos tarifas; «Importar plantilla»; confirmar | La vista previa muestra «Modelos (1)» y «Tarifas (2)» con la columna «Modelo»; al confirmar, las tarifas salen en los clientes y el modelo en el catálogo |
| QA2-F07M-058 | D14 | Subir un archivo de la plantilla anterior | El mensaje de la versión anterior, con «Descargar plantilla» |
| QA2-F07M-059 | `PI/` §3 | Pasar la lista de revisión en «Modelos de tarifa», su drawer, el formulario y «Aplicar tarifa a varios», en tema claro y oscuro | Cada punto en «cumple» o «no aplica» |
| QA2-F07M-060 | D2 | Con las tarifas creadas en 044 y 050, simular un cobro del cliente (`billing/preview`) antes y después de editar su modelo | El cobro no cambia |

---

## 7. Transición de datos

- **Bases locales:** se recrean (`DEC-006`). El catálogo de modelos arranca vacío.
- **Staging:** no se toca; recibe todo en el despliegue final (M25).
- **Carga inicial de acuerdos** (`PM/` §7.2, fila de F07): se rehace con la plantilla nueva (§14, T-1 ter). En el despliegue final, el orden de `P07A/` D47 gana un paso: plantilla de terceros, **modelos de las fórmulas poco usadas creados en pantalla**, plantilla de acuerdos, asignación del cliente y del tipo a los depósitos migrados y apertura de su facturación (§10.1).

---

## 8. Fases por parte

Backend y frontend van en paralelo, con un agente por repo a la vez (M10): BE-1 con FE-1 y BE-2 con FE-2. Una fase por turno.

| Fase | Parte | Contenido | Criterio de salida | Estado |
| --- | --- | --- | --- | --- |
| BE-1 | 1 | Catálogo de modelos, referencia en la tarifa, «Aplicar tarifa a varios» y el filtro de la lista: C-F07M-01 a C-F07M-09; migración `TariffModels` | Pruebas nuevas y ajustadas de §5 para esta fase en verde; `has-pending-model-changes` limpio; QA2-F07M-001 a 018 y 034 en PASA | Hecha el 2026-11-30 (BE `eb682fe`, rama `f2/f07-modelos-tarifa`): QA2-F07M-001 a 018 y 034 en PASA; `has-pending-model-changes` limpio; notas en §8.1 |
| BE-2 | 1 | Plantilla nueva: C-F07M-10 a C-F07M-12 | Pruebas de la plantilla en verde; QA2-F07M-019 a 033 en PASA; sin migración | Hecha el 2026-11-30 (BE `1a95a65`, rama `f2/f07-modelos-tarifa`): QA2-F07M-019 a 033 en PASA; sin migración y `has-pending-model-changes` limpio; notas en §8.2 |
| FE-1 | 2 | Contrato y fuentes simuladas; «Modelos de tarifa» (lista, formulario en modo `model`, drawer, borrado); `TariffFormBody`; «Partir de un modelo» y «Guardar como modelo»; D43 | Sus pruebas de Vitest y el lint de lo tocado en verde; sin llamadas reales en lo nuevo; lista de `PI/` §3 con una captura por pantalla | Hecha el 2026-11-30 (FE `8a20286`, rama `f2/f07-modelos-tarifa`): Vitest de lo tocado 158 en verde; lint de lo tocado sin errores; lista de `PI/` §3 pasada, con capturas fuera del repo; notas en §8.3 |
| FE-2 | 2 | «Aplicar tarifa a varios» (las dos entradas, D16 incluida) y la importación con las hojas nuevas y el rechazo de la anterior | Lo mismo que FE-1 | Hecha el 2026-11-30 (FE `c460cd5`, rama `f2/f07-modelos-tarifa`): Vitest de lo tocado 182 en verde; lint de lo tocado sin errores; lista de `PI/` §3 pasada, con capturas fuera del repo; notas en §8.4 |
| Revisión | 2 | El usuario revisa la maquetación (§8.5) | Su visto bueno; sus cambios, como Dn nuevas con la fecha | Visto bueno del usuario el 2026-11-30 («Visto bueno, integra»), sin cambios, sobre FE `c460cd5`, después de revisar las capturas y la maquetación en local |
| I | 3 | Integración (§13) | Compuertas de `PM/` §6.3 en los dos repos; QA2-F07M-040 a 060 en PASA; fusión en `fase-2` | Hecha el 2026-11-30 (BE `db344c1`, FE `9f3168a`; fusión en `fase-2`: BE `9c52348`, FE `e4acd2f`): QA2-F07M-040 a 060 en PASA; compuertas completas en verde; `DEC-086` y los cambios de §10.1 aplicados; detalle en §13.1 |
| T-1 ter | 3 | Carga inicial rehecha (§14) | Entregables fuera de git; cifras en §14.2 | Hecha el 2026-11-30 sobre `fase-2` (BE `9c52348`), sin cambios de código ni de ramas: 41 modelos, 85 tarifas que se cargan y 26 iguales a la base que no; vistas previas sin confirmar; cifras en §14.2 |

### 8.1 Backend, fase 1 — Catálogo, referencia y «Aplicar tarifa a varios»

Decisiones: D2, D17, D21 a D31. Contrato: C-F07M-01 a C-F07M-09. Archivos: §3.1 hasta `RatesAgreementsController.cs`. Migración: §4.

1. Entidades, configuraciones y migración `TariffModels`.
2. `BA/TariffModels/`: las reglas puras primero (`TariffModelRules`), con sus pruebas; después consultas, comandos y el controlador.
3. `sourceModelId` en alta y edición de la tarifa y en el reajuste (D26); `sourceModel` en el DTO.
4. `BulkTariffPlanner` (puro) y los dos comandos; reúsa `AgreementTariffRules.ResolveFormulaAsync` y la línea de tiempo del dominio, sin copiar reglas.
5. Filtro `tariffModelId` en `GetRatesCustomers`.

**Estado:** hecha el 2026-11-30, BE `eb682fe` sobre `fase-2` `6ba4b52`. Migración `20261130130644_TariffModels`, generada con `dotnet ef` y aplicada a `wmsdb` local; `has-pending-model-changes` limpio. Pruebas acotadas: `Wms.Tests` (`Agreements` y `ControllerAuthorizationTests`) 235 en verde, con `TariffModelRulesTests` y `BulkTariffPlannerTests` nuevas; `Wms.IntegrationTests` 11 nuevas (`TariffModelsTests`, `BulkTariffTests`) y 49 de las clases vecinas (`RatesAgreementsTests`, `RatesCustomersTests`, `TariffAdjustmentEndpointTests`, `AgreementImport*`) en verde; `dotnet build Wms.sln` sin errores. La suite completa queda para la integración.

**Notas para FE e I:**

- Los casos de la referencia y del uso (QA2-F07M-005 a 009, 017 y 018) quedaron en `Billing/TariffModelsTests.cs`, no en `RatesAgreementsTests`, `RatesCustomersTests` ni `TariffAdjustmentEndpointTests` (§5): esas clases no cambiaron y siguen en verde.
- C-F07M-06 y 07: `outcome` llega como `New`, `NewScheduled`, `Replaces`, `Updates`, `Unchanged` o `Error`; `counts.new` suma `New` y `NewScheduled`. Un destino cuyo cliente no existe trae `customer` con `name` e `idNumber` vacíos (`""`) y el mensaje «No existe el cliente {id}.».
- C-F07M-07 acepta destinos «Sin cambios» y los ignora (`applied` no los cuenta); un destino que resulta error da el 409 «Algo cambió desde la vista previa: vuelva a cargarla.», igual que una carrera.
- «Marque al menos un cliente.», «Máximo 200 clientes por vez.» y «El nombre del modelo debe tener entre 3 y 80 caracteres.» salen del validador (en `errors[]` del ProblemDetails); «{nombre} está repetido…», los 404 y los 409, en `description`.
- C-F07M-08, `PUT`: sin `sourceModelId`, la tarifa se compara con el modelo que ya tenía (D26); un `null` explícito no la desliga si sigue igual al modelo. `POST` sin `sourceModelId` guarda la tarifa sin modelo.
- C-F07M-01: `updatedAt` es nulo hasta la primera edición. El catálogo se filtra en la base y se ordena y pagina en memoria (es corto y `usageCount` sale de comparar condiciones), con desempate por `id`; en orden ascendente por `updatedAt`, los nulos van primero.
- Para BE-2: la importación sigue llamando a `AddTariff`/`UpdateTariff` sin `SourceTariffModelId`, así que hoy una fila «Actualiza» de la plantilla deja la tarifa sin modelo. BE-2 lo resuelve al leer el modelo de cada fila (D26).
- El contenedor local `wms-postgres-db` estaba detenido (Docker se reinició); se volvió a levantar para aplicar la migración. El API local no estaba corriendo y no se tocó.

### 8.2 Backend, fase 2 — Plantilla nueva

Decisiones: D5, D6, D11 a D14, D19, D20, D32 a D37. Contrato: C-F07M-10 a C-F07M-12 y §2.4. Archivos: los de `BA/Agreements/Import/` en §3.1. Sin migración.

1. `SimpleModelSheet` y `TariffModelNaming` (puros), con sus pruebas.
2. `AgreementTemplateLayout`, `AgreementTemplateWorkbook` (hojas, listas, «Catálogos», «Instrucciones» con el texto literal de §2.4) y la descarga (D35).
3. `AgreementTemplateReader` (hojas nuevas y D37) y `AgreementImportService`: modelos antes que tarifas (D36), fila de definición o de referencia (D33, D34), «vigente desde» vacío (D20), `perishable` opcional (D19), y la base partida en «Precios base» y «Tarifas base» (D12) con las reglas de hoy de `BaseTariffRules`.
4. Las tarifas que importa la plantilla guardan su modelo (D26).

**Estado:** hecha el 2026-11-30, BE `1a95a65` sobre BE-1 (`eb682fe`). Sin migración; `has-pending-model-changes` limpio. Pruebas acotadas: `Wms.Tests` (`Agreements`, `NumberCultureGuardTests`, `StakeholderImport*` y `ControllerAuthorizationTests`) 295 en verde, con `SimpleModelSheetTests` y `TariffModelNamingTests` nuevas y `AgreementTemplateWorkbookTests` y `BaseTariffRulesTests` ajustadas; `Wms.IntegrationTests` 73 en verde: `AgreementImportModelsTests` nueva (QA2-F07M-019 a 033, salvo 029, que quedó en `AgreementImportBaseTariffsTests`), `AgreementImportTests` y `AgreementImportBaseTariffsTests` ajustadas a la plantilla nueva, y las vecinas (`TariffModelsTests`, `BulkTariffTests`, `RatesAgreementsTests`, `RatesCustomersTests`, `TariffAdjustmentEndpointTests`, `StakeholderImport*`) sin cambios; `dotnet build Wms.sln` sin errores. La suite completa queda para la integración.

**Notas para FE, I y T-1 ter:**

- **Contrato (C-F07M-11 y 12):** `sheet` suma `Models` y `BasePrices`; `rows[].modelName` viene en «Modelos», «Tarifas» y «Tarifas base» (nulo en las demás); `sheets` y `applied` suman `models` y `basePrices`. En «Tarifas» sin fecha (D20), `validFrom` de la fila es hoy. «Modelos» cuenta en `applied.models` las filas «Nuevo modelo» y «Actualiza el modelo».
- **Mensajes:** los literales de §2.2, con dos precisiones de gramática: con 1 tarifa, «Actualiza el modelo; 1 tarifa ya creada no cambia», y el aviso de «Instrucciones», «1 tarifa de este archivo no sale en «Tarifas» porque no tiene modelo: guárdela como modelo en la aplicación.». Con 0 tarifas, solo «Actualiza el modelo». Los parámetros obligatorios que faltan dan el mensaje de hoy del validador («El parámetro requerido 'rate' no fue proporcionado.»).
- **«Precios base» (D12):** una fila con el servicio y solo «IVA del servicio (%)» es la clase nueva `Vat` («Actualiza el IVA de {servicio} a {n} %» o «Sin cambios»). La descarga vacía suma una fila así por cada servicio activo que no tiene otra fila (p. ej. Almacenamiento), para no perder su IVA, que antes salía en las filas de fórmula. Salen los mensajes «El tipo de vehículo no aplica con fórmula.» y «El tipo de mercancía, la modalidad y el perecedero solo aplican con fórmula.»: esas columnas ya no están en la hoja.
- **Descarga (D35):** «Modelos» lista todo el catálogo por nombre (definición o referencia). Una tarifa usa su modelo de origen solo si todavía tiene sus condiciones; si no (o sin modelo), el primero del catálogo con sus mismas condiciones o uno automático. Las tarifas base que la hoja no puede expresar tampoco salen y tienen su propio aviso en «Instrucciones» («{n} tarifas base no salen en «Tarifas base» porque no tienen modelo…»), además del de §2.4. La lista de modelos de «Tarifas» y «Tarifas base» (`Modelos!A3:A2002`) no es estricta, porque también vale un modelo de la aplicación que no está en la hoja (D33).
- **Importación:** una fila «Sin cambios» no liga la tarifa al modelo (no la toca); por eso una tarifa sin modelo que se reimporta sigue sin modelo, y la siguiente descarga vuelve a encontrar el modelo por sus condiciones. Un nombre de «Modelos» que coincide con uno de la aplicación con otras mayúsculas o tildes lo actualiza y le pone el nombre de la hoja.
- **Para T-1 ter:** los modelos automáticos de la descarga usan `TariffModelNaming` («0,3 % del valor · mín. $ 250.000 + papelería», «$ 25.000 por tonelada · mín. $ 120.000», «Servicio de Báscula: $ 26.000 fijo · IVA incluido»…, con « (2)» si el nombre ya es de otro modelo); el borrador puede usar el mismo criterio. El IVA de Almacenamiento va en «Precios base» con una fila de solo IVA. «Perecedero» en «Tarifas» es opcional: la descarga de un cliente la agrega solo si alguna tarifa la usa; un archivo armado a mano la puede traer con la clave `perishable`.

### 8.3 Maquetación, fase 1 — Modelos de tarifa y el formulario

Decisiones: D7, D18, D38 a D41, D43, D44. Pantallas: §2.5 («Modelos de tarifa», «Agregar tarifa» y la fila expandida). Datos simulados con la fuente intercambiable (`PM/` §5.2); la página nueva entra a `MAQUETACION_PAGES` y no se enlaza en el menú.

1. `contracts/tariff-model.ts` y los cambios de §2.3; `tariff-model.source.ts` con su simulada y sus datos ficticios (unos 12 modelos de las nueve fórmulas, con y sin uso, alguno con versión anterior).
2. Extraer `TariffFormBody` de `TariffForm` sin cambiar su aspecto: primero la extracción con las pruebas de hoy en verde, después lo nuevo.
3. Modo `model`, «Partir de un modelo» y «Guardar como modelo».
4. La página, el drawer y el borrado; D43 en `CustomerTariffsBlock`.

**Estado:** hecha el 2026-11-30, FE `8a20286` sobre `fase-2` `c3c79e9`. La extracción de `TariffFormBody` fue primero y sola: las 13 pruebas de `TariffForm` y `CustomerTariffsBlock` en verde y las capturas de «Agregar tarifa» y «Editar tarifa» antes y después idénticas (R2). Pruebas acotadas: `test/components/rates`, `test/unit/rates` y `test/unit/guards`, 29 archivos y 158 pruebas en verde (nuevas: `tariff-model.spec.ts`, `TariffModelDrawer.spec.ts`; ajustadas: `TariffForm.spec.ts` y `CustomerTariffsBlock.spec.ts`); `yarn eslint` de lo tocado sin errores ni avisos; `tsc` de los `.ts` sin errores nuevos. La suite completa y `yarn build` quedan para la integración. Lista de `PI/` §3 pasada en las cinco pantallas (lista, drawer, modal del modelo, «Agregar tarifa» y la fila expandida): cumple, con la salvedad de la nota sobre «Aplicar a varios clientes». Capturas en tema claro y oscuro, fuera del repo, con Playwright headless y el API simulado (el entorno local del usuario estaba apagado y no se tocó).

**Notas para FE-2 e I:**

- **Enganche de «Aplicar tarifa a varios»:** `applyToCustomers(model)` de `F/pages/rates/tariff-models/index.vue` lo llaman la acción de la fila, la del drawer y «Aplicar a esas tarifas» de la confirmación de D16; hoy muestra un aviso y FE-2 lo cambia por `BulkTariffDialog` (entrada por el modelo). `TariffFormBody` queda listo para su paso 1: `v-model:form` (`TariffFormValues`, `F/features/rates/utils/tariff-form.ts`), `v-model:guide-visible` y `validate()` / `setModelNameError()` por `ref`.
- **`agreement-import.ts` (§2.3) queda para FE-2,** con la pantalla de importación: sumar las hojas al enum hoy rompería la importación integrada y sus `Record<ImportSheet, …>`.
- `AgreementTariff` es el tipo de entrada del esquema (`z.input`): `sourceModel` es opcional para las tarifas que arma la pantalla (la regla base); el esquema lo lee con `default(null)` mientras el API de `fase-2` no lo manda.
- **«Partir de un modelo» con el servicio fijo** (editar, tarifa base) ofrece solo los modelos de ese servicio: el modelo incluye el servicio (D17) y uno de otro nunca quedaría igual (D26), así que gana la Dn sobre «solo modelos que la fórmula del servicio permite» (`DEC-002`). En una tarifa nueva del cliente ofrece todos y carga el servicio del modelo, buscado por código.
- **D16** se ofrece cuando el modelo guardado tiene tarifas con la versión anterior (`outdatedUsageCount` > 0); si solo cambió el nombre, sale «Modelo guardado.».
- La tarifa manda `sourceModelId` con el modelo elegido mientras siga igual a él y `null` si se modificó; con «Guardar como modelo», el Id del modelo recién creado. Coincide con la nota de BE-1 sobre C-F07M-08.
- La simulada del catálogo busca el servicio y la fórmula en las fuentes ya integradas (C-F07-08 y C-F07-31) y casa los modelos ficticios por código de servicio. La integración escribe `tariff-model.http.ts` y borra `F/features/rates/mocks/`.
- Para I: el nombre repetido o inválido va al campo si el error trae `errors[].code` igual a `name` o es un 409; comprobar con el API real cómo llega el `code` del validador (BE-1: «El nombre del modelo debe tener entre 3 y 80 caracteres.» sale en `errors[]`).

### 8.4 Maquetación, fase 2 — «Aplicar tarifa a varios» y la importación

Decisiones: D3, D4, D15, D16, D42. Pantallas: §2.5 («Aplicar tarifa a varios» e «Importar plantilla»).

1. `bulk-tariff.source.ts` con su simulada (clientes, vista previa y aplicar, con todos los resultados de D29).
2. `BulkTariffDialog` con sus tres pasos y sus dos entradas; el botón en «Clientes y acuerdos»; D16 en la página de modelos.
3. `agreement-import.source.ts` vuelve a la simulada con las hojas nuevas; vista previa y rechazo de la plantilla anterior.

**Estado:** hecha el 2026-11-30, FE `c460cd5` sobre FE-1 (`8a20286`). Pruebas acotadas: `test/components/rates`, `test/unit/rates`, `test/unit/guards` y `AppCrudDialog.spec.ts`, 34 archivos y 182 pruebas en verde (nuevas: `bulk-tariff.spec.ts`, `agreement-import.spec.ts`, `BulkTariffDialog.spec.ts` y `AgreementImportPreview.spec.ts`; las de la plantilla salieron de `customer-importers.spec.ts` y `service-rates.spec.ts` a `agreement-import.spec.ts`); `yarn eslint` de lo tocado sin errores ni avisos; `tsc` de los `.ts` sin errores nuevos. La suite completa y `yarn build` quedan para la integración. Lista de `PI/` §3 pasada en «Aplicar tarifa a varios» (las dos entradas, los tres pasos) y en «Importar plantilla»: cumple. Capturas en tema claro y oscuro, fuera del repo, con Playwright headless y el API simulado (el entorno local del usuario estaba apagado y no se tocó).

**Notas para la revisión e I:**

- **Simulada de «Aplicar tarifa a varios»:** 14 clientes ficticios; los cinco primeros son los que usan los modelos de FE-1, con sus mismas tarifas. Con el modelo «Importación 0,3 %…» y la modalidad Importación salen todos los resultados de D29: «Sin cambios» (Uno, Ocho), «Reemplaza desde…» (Tres, Seis, Once), «Nueva» con «Rige hasta…» (Cuatro, Nueve), «Nueva» (los demás) y el error del tercero sin el rol Cliente (Siete). Lo aplicado se ve en la siguiente vista previa y en el uso del modelo (el aviso de la versión anterior se va); recargar la página lo reinicia.
- **«Guardar como modelo» en el paso 1** crea el modelo al pulsar «Aplicar» (D41), no al pasar de paso; un nombre repetido vuelve al paso 1 con el error en el campo y no aplica nada. Un 409 al aplicar vuelve a cargar la vista previa y muestra el mensaje arriba del modal.
- **Entrada por un modelo:** el botón dice «Aplicar a {n} tarifas», porque cada fila es una tarifa con su ámbito (D16); en la entrada normal, «Aplicar a {n} clientes». La franja de conteos suma «· {n} actualizan» solo si hay.
- `AppCrudDialog` suma `submitDisabled` («Continuar» sin clientes marcados, D15); sin él se ve como siempre.
- **Importación:** la simulada volvió a `F/features/rates/mocks/agreement-import.mock.ts` (sale de `INTEGRATED_SOURCES`; la real sigue exportada junto a la fuente). Para D37 abre el libro con `exceljs`: sin la hoja «Modelos», o con la columna `formula` en «Tarifas», responde el 400 de la plantilla anterior; un archivo que no se abre como libro (el de la descarga simulada) pasa a la vista previa. «Descargar plantilla» junto al error descarga la plantilla vacía.
- **Para I:** escribir `bulk-tariff.http.ts` (`customers` → C-F07M-09, `preview` → C-F07M-06, `apply` → C-F07M-07) y devolver `agreement-import.source.ts` a la real; sumar las dos a `INTEGRATED_SOURCES`; llevar `agreement-import.mock.ts`, `bulk-tariff.mock.ts` y sus datos a `FT/fixtures/rates/` (los usan `agreement-import.spec.ts`, `AgreementImportPreview.spec.ts` y `bulk-tariff.spec.ts`) y borrar `F/features/rates/mocks/`. `recordTariffModelUsages` (en la simulada del catálogo) solo existe para la maquetación.

### 8.5 Revisión del usuario (después de FE-2)

Como `P07/` §8.8. El agente de maquetación deja la rama lista y le entrega al usuario las capturas (Playwright headless) de cada pantalla en tema claro y oscuro, y la lista de `PI/` §3. El usuario revisa en local, en la rama `f2/f07-modelos-tarifa` del frontend, con datos simulados. Sus cambios se registran como Dn nuevas con la fecha y se aplican antes de la integración. La integración no empieza sin su visto bueno.

---

## 9. Riesgos

| # | Riesgo | Mitigación |
| --- | --- | --- |
| R1 | El operario cree que cambiar un modelo cambia las tarifas de los clientes | D16 lo ofrece al guardar; la lista y el drawer marcan las tarifas «con la versión anterior»; el punto 7 de «Instrucciones» lo dice |
| R2 | Extraer `TariffFormBody` rompe el modal que el usuario aprobó en cinco vueltas (`P07R/` D46) | La extracción va primero y sola, con las pruebas de hoy en verde y una captura antes y después (§8.3, paso 2) |
| R3 | «Aplicar a varios» reemplaza por error la tarifa de muchos clientes | Vista previa obligatoria con la tarifa actual de cada uno, casilla por cliente (D4), todo o nada (D28) y tope de 200; la tarifa anterior no se borra, termina el día antes, y la nueva se puede retirar |
| R4 | La plantilla nueva deja de poder expresar una tarifa que existe | D33 y D35: referencia para lo que la hoja no expresa y aviso en «Instrucciones»; la importación nunca borra tarifas |
| R5 | Importar el mismo archivo otro día duplica tarifas por el «vigente desde» vacío | D20: sin fecha es «Sin cambios» si la que rige ya es igual (QA2-F07M-026) |
| R6 | Un modelo de fórmula poco usada falta en la base al importar | La fila de referencia da un error claro en el modelo y en sus tarifas (QA2-F07M-025); el orden del despliegue final lo pone antes (§7) |
| R7 | El catálogo se llena de modelos casi iguales por nombres automáticos | El nombre automático solo sale en la descarga de tarifas sin modelo (D35); el alta en pantalla y la plantilla rechazan nombres repetidos |
| R8 | Dos agentes en el mismo repo | BE-1 y BE-2 van una tras otra, y FE-1 y FE-2 también (M10); F08 no arranca hasta la fusión (D9) |
| R9 | Datos reales en pruebas o datos simulados | Datos ficticios; el ejecutor pasa un `grep` de los NIT y nombres del borrador sobre lo staged antes de cada commit (§0.9) |

---

## 10. Fuera de alcance

- Enlace vivo entre modelo y tarifas (que editar el modelo cambie las tarifas solo): el usuario eligió copia (D2).
- Modelos con tipo de mercancía, modalidad o vigencia (D17).
- Cambios al cálculo de la factura, al simulador, a las fórmulas o a sus parámetros.
- La plantilla de terceros y las hojas «Clientes», «Importadores», «Facturar a» y «Retenciones».
- Importar los Excel en staging o en la base local del usuario: T-1 ter solo valida en la base de ensayo.
- Guardar en la tarifa base (`ServicePricingRule`) el modelo del que salió.
- F08 y F09.

### 10.1 Cambios a otros documentos del hub (aprobados por el usuario el 2026-11-30, «Apruebo con §10.1»; los aplica la integración)

| Documento | Cambio (texto exacto) |
| --- | --- |
| `D/contexto/decisiones.md` | Después de `DEC-085`: «**DEC-086 — Modelos de tarifa, plantilla compacta y «Aplicar tarifa a varios»** (2026-11-30). Cada tarifa distinta se define una vez, con un nombre, como modelo de tarifa (catálogo en «Tarifas y acuerdos › Modelos de tarifa», de cualquier fórmula). Aplicar un modelo copia sus valores a la tarifa del cliente: editar o borrar el modelo no cambia las tarifas ya creadas, y el cobro no cambia. La plantilla de acuerdos define las tarifas en la hoja «Modelos» (11 columnas, las seis fórmulas comunes) y las asigna en «Tarifas» (5 columnas); toda tarifa del Excel es un modelo; «Tarifas base» se parte en «Precios base» y «Tarifas base»; la plantilla anterior se rechaza. «Aplicar tarifa a varios», en «Clientes y acuerdos», lleva una tarifa a muchos clientes con vista previa. En la carga inicial no se cargan las tarifas iguales a la base de su modalidad. Fuente: el usuario, 2026-11-30. Plan: `planes/sprint-11/f07-tarifas-acuerdos/plan-cerrado-f2-f07-modelos-tarifa-2026-11-30.md`.» |
| `P07/` | Nota al final de D38, D40, D41 y D61 y de las fichas C-F07-37 a C-F07-39: «La forma de la plantilla cambió con los modelos de tarifa (`DEC-086`; plan de modelos, §2.4).» |
| `P07A/` | Nota al final de D29 y D30 y de C-F07A-16 a C-F07A-18: «Las hojas «Tarifas» y «Tarifas base» cambiaron con los modelos de tarifa (`DEC-086`; plan de modelos, D12, D19 y §2.4).» Y al inicio de §14: «El borrador de la plantilla de acuerdos de T-1 bis queda reemplazado por el de T-1 ter (plan de modelos, §14); la plantilla de terceros y las listas de depósitos de T-1 bis siguen vigentes.» En D47, al final: «Antes de la plantilla de acuerdos se crean en pantalla los modelos de las fórmulas poco usadas (plan de modelos, §7).» |
| `P07R/` | Nota al final de D14: «La segunda línea de «Tarifa» suma el modelo del que salió la tarifa (plan de modelos, D43).» |
| `P08/` | En el encabezado, «Base»: «La rama sale de `fase-2` con los modelos de tarifa ya integrados (`DEC-086`; plan de modelos, D9).» En §0.3, al final: «Los modelos de tarifa no cambian ninguna decisión ni endpoint de este plan: el cobro lee la tarifa del acuerdo como antes. Se mueven líneas de `FT/unit/guards/list-pattern-routes.ts` y `FT/unit/guards/mock-sources.spec.ts` (una ruta y dos fuentes nuevas), y la migración `InvoiceIssueAndWithholdings` se genera después de `TariffModels`.» |
| `PM/` §7.3, paso 4 | Después de «acuerdos cargados con la plantilla (AF-114)»: «, con los modelos de las fórmulas poco usadas creados antes en pantalla (`DEC-086`)» |
| `D/contexto/contexto-negocio-wms-para-ia.md` | En el glosario: «**Modelo de tarifa:** una tarifa con nombre (servicio, fórmula, valores, papelería e IVA incluido) que se define una vez y se copia a la tarifa de cada cliente que la usa (`DEC-086`).» |
| `D/qa/casos-qa2-f07-tarifas-acuerdos-2026-11-28.md` | Sección nueva «4. Modelos de tarifa», con QA2-F07M-001 a 034 (por API) y 040 a 060 (navegador), copiados de §6 con su resultado |
| `D/planes/README.md`, la matriz y `D/contexto/estado.md` | El estado al cerrar cada parte |

---

## 11. Prompts por parte

| Parte | Prompt |
| --- | --- |
| 1, backend (BE-1 y BE-2) | [prompt-f2-f07-modelos-tarifa-backend-2026-11-30.md](prompt-f2-f07-modelos-tarifa-backend-2026-11-30.md) |
| 2, maquetación (FE-1, FE-2 y la revisión) | [prompt-f2-f07-modelos-tarifa-maquetacion-2026-11-30.md](prompt-f2-f07-modelos-tarifa-maquetacion-2026-11-30.md) |
| 3, integración (I) | [prompt-f2-f07-modelos-tarifa-integracion-2026-11-30.md](prompt-f2-f07-modelos-tarifa-integracion-2026-11-30.md) |
| 3, carga inicial (T-1 ter) | [prompt-f2-f07-modelos-tarifa-t1-ter-2026-11-30.md](prompt-f2-f07-modelos-tarifa-t1-ter-2026-11-30.md) |

Planificador: [prompt-f2-f07-modelos-tarifa-planificador-2026-11-30.md](prompt-f2-f07-modelos-tarifa-planificador-2026-11-30.md).

**Orden de lanzamiento:** BE-1 y FE-1 a la vez (repos distintos); después BE-2 y FE-2; la revisión del usuario; I; T-1 ter. F08 arranca después de I (D9); T-1 ter no bloquea a F08.

---

## 12. Mensajes de commit sugeridos

| Fase | Repo | Mensaje |
| --- | --- | --- |
| BE-1 | BE | `feat(rates): modelos de tarifa y aplicar tarifa a varios clientes (DEC-080, F07)` |
| BE-2 | BE | `feat(rates): plantilla de acuerdos compacta con hoja de modelos (DEC-080, F07)` |
| FE-1 | FE | `feat(rates): maquetación de modelos de tarifa y tarifa a partir de un modelo (DEC-080, F07)` |
| FE-2 | FE | `feat(rates): maquetación de aplicar tarifa a varios y plantilla compacta (DEC-080, F07)` |
| I | BE y FE | `feat(rates): integración de modelos de tarifa (DEC-086, F07)` |
| Cada fase | docs | `docs(f07): modelos de tarifa, <fase> (sprint 11)` |

---

## 13. Integración (parte 3)

En un turno, con BE-2 y FE-2 cerradas y el visto bueno del usuario a la maquetación (§8.5).

1. **Ramas:** `fase-2` → `f2/f07-modelos-tarifa` en los dos repos. Base local recreada con la migración `TariffModels`.
2. **Fuentes reales:** `tariff-model.http.ts` y `bulk-tariff.http.ts` (nuevas); `agreement-import.source.ts` vuelve a `agreement-import.http.ts`; las tres pasan a `INTEGRATED_SOURCES`; se borra `mocks/` de la feature (los datos simulados que usan las pruebas pasan a `test/fixtures/`, como en los ajustes). `sourceModel` deja el `default` del esquema solo si el API ya lo envía siempre.
3. **Menú y guardias:** el ítem «Modelos de tarifa» (D38); la ruta en `list-pattern-routes.ts`; `MAQUETACION_PAGES` vacía.
4. **Compuertas de `PM/` §6.3** en los dos repos, con la suite completa y las cifras antes y después.
5. **Casos QA2-F07M-040 a 060** en el navegador (Playwright headless) contra el backend real, y la lista de `PI/` §3 otra vez con datos reales.
6. **Docs:** los cambios de §10.1 (aprobados con el plan el 2026-11-30), los casos en `D/qa/`, el estado en este plan, `D/planes/README.md`, la matriz y `D/contexto/estado.md`.
7. **Fusión** de `f2/f07-modelos-tarifa` en `fase-2` con `--no-ff` en los dos repos, y push. El agente le dice al usuario qué puede probar en local y que F08 ya puede arrancar.

### 13.1 Estado

Cerrada el 2026-11-30 (BE `db344c1` y FE `9f3168a` en la rama `f2/f07-modelos-tarifa`; fusionada en `fase-2`: BE `9c52348`, FE `e4acd2f`; docs en `main`, commit «docs(f07): modelos de tarifa, integración (sprint 11)»). `develop` y `fase-2` no habían avanzado: no hubo nada que traer. La base local `wmsdb` ya tenía la migración `TariffModels` (BE-1) y no se recreó, para no borrar los datos del usuario; `has-pending-model-changes` limpio.

- **Frontend:** `tariff-model.http.ts` (C-F07M-01 a C-F07M-05) y `bulk-tariff.http.ts` (C-F07M-09, C-F07M-06 y C-F07M-07) nuevas; `agreement-import.source.ts` vuelve a `agreement-import.http.ts`; las tres entran a `INTEGRATED_SOURCES` y `MAQUETACION_PAGES` queda vacía. `F/features/rates/mocks/` se borró: las tres simuladas y sus datos pasan a `FT/fixtures/rates/` para `tariff-model.spec.ts`, `bulk-tariff.spec.ts`, `agreement-import.spec.ts` y `AgreementImportPreview.spec.ts`. Menú: «Modelos de tarifa» (`fa-layer-group`) entre «Clientes y acuerdos» y «Tarifas de servicios» (D38), con la ruta en `list-pattern-routes.ts` y la prueba del menú por rol al día. `sourceModel` deja el `default` del esquema, porque el API lo manda siempre (nulo o con el modelo); la regla base que arma la pantalla lo pone en nulo.
- **Nota «Para I» de §8.3 (el `code` del validador):** el 400 del nombre llega en `errors[]` con `code` «Request.Name», no «name». `modelNameFieldError` (`F/features/rates/utils/tariff-model.ts`) acepta los dos, y lo usan `TariffForm` y `BulkTariffDialog`; el 409 del nombre repetido sigue yendo al campo.
- **Backend:** sin cambios de código. `AgreementImportBaseTariffsTests.BasePricesAndBaseTariffs_ThenUnchanged_QA2F07A016_QA2F07M029` pasaba sola y fallaba en la suite completa (esperaba 4 filas y salían 8): al rehacer la plantilla vacía se quedaba con todas las filas de montacargas, y otras pruebas dejan en la base compartida tarifas de otros tipos de vehículo. Se acotó la prueba a la fila del Sencillo (BE `db344c1`); el código no cambió.
- **Compuertas** (antes = la rama en BE `1a95a65` y FE `c460cd5`; después = BE `db344c1` y FE `9f3168a`, cada una en una copia limpia): `dotnet build Wms.sln` 0 errores (antes y después); `Wms.Tests` 3068 → 3068; `Wms.IntegrationTests` 1069 de 1070 (la prueba de arriba, en tres corridas) → 1070 de 1070; `has-pending-model-changes` limpio; `yarn test` 1085 → 1086 en verde (187 archivos; entra la prueba de `modelNameFieldError`); `yarn lint` 88 errores y 187 avisos → 88 y 187, ninguno en lo tocado; `yarn build` código 0 (antes y después).
- **QA2-F07M-040 a 060 en PASA** en el navegador (Playwright sin ventana) contra el API de 5281 y el frontend de 3000 de la rama, con los usuarios de Facturación y Bodega, y datos ficticios creados para la QA, que quedan en la base local: los clientes «Cliente QA Modelos 01» a «05» (NIT 9007770xx), el importador «Importador QA Modelos 06», el tipo «QA Tipo Modelos» (con una tarifa base de Almacenamiento), y los modelos «QA Modelo …» con sus tarifas. Resultados en `D/qa/casos-qa2-f07-tarifas-acuerdos-2026-11-28.md` §4. Capturas fuera de git, en la carpeta de notas de la sesión. Dos precisiones: en QA2-F07M-060 se simuló el cobro con la tarifa de 044 y con una vigente del modelo de 050, porque la de 050 rige desde mañana; en QA2-F07M-052 las dos tarifas (de dos clientes, con ámbitos distintos) se armaron por API antes de editar el modelo en pantalla.
- **Lista de `PI/` §3 con datos reales** (lista de modelos, drawer, modal del modelo, «Agregar tarifa» con «Partir de un modelo» y «Guardar como modelo», fila expandida y «Aplicar tarifa a varios» con sus dos entradas; tema claro y oscuro): 1 a 4, 6, 7, 9 a 11, 13 a 20, 23 y 24 cumplen; 5, 12 y 21 no aplican; 8 cumple (la salvedad de FE-1 se cerró en FE-2); 22 cumple (el menú enlaza la página, de un nivel; números y fechas es-CO; sin PDF). Sin desviaciones de las Dn.

---

## 14. Carga inicial rehecha (T-1 ter, después de I)

D8 y D10. La corre un agente en un turno propio, con el backend local de `fase-2` ya con este plan. **Todo lo que produce queda fuera de git**, en `db_legacy/trabajo/acuerdos/t1-ter/` (`DEC-007`); al hub solo llegan cifras. Parte de lo que dejó T-1 bis en `db_legacy/trabajo/acuerdos/t1-bis/` (`armar.py`, `validar.py`, `armar_informe.py`, `rellenar/`, `completar-nit.sh`, `filas-acuerdos.json`, el informe), sin volver a leer el Excel de convenios salvo que haga falta.

### 14.1 Pasos

1. **Base de ensayo:** `wmsdb_t1_acuerdos`, recreada con las migraciones de `fase-2` y la importación completa del legacy, con su API propio en otro puerto, como T-1 bis (`P07A/` §14.1, paso 1). `wmsdb` y el API de `:5281` no se tocan.
2. **Modelos.** Las 111 tarifas del borrador de T-1 bis se agrupan por sus condiciones (servicio, fórmula, parámetros, papelería e IVA incluido): cada grupo es un modelo (D6). El nombre dice lo que cobra, con el criterio de `TariffModelNaming` (§2.4), y **nunca lleva el nombre de un cliente**; si la revisión de T-1 bis dejó una marca en esa tarifa («IVA incluido según el tarifario: confirmar», por ejemplo), la marca pasa a la columna «Revisar» de la fila del modelo.
3. **Las 28 que no se cargan** (D8): una tarifa del borrador cuyas condiciones son iguales a las de la tarifa base de su modalidad (importación, exportación o inspección) no va a «Tarifas». Las que igualan la base de perecederos o la de «Granos» sí van. El informe lista las 28 por la clave del borrador del cliente, con su modalidad y lo que cobra la base, para que Facturación sepa quién queda con la base.
4. **Modelos de las fórmulas poco usadas** (7 tarifas: «Descargada o sobre vehículo» 3, «Por tramos» 3 y «Según el valor» 1): el agente los crea en la base de ensayo con C-F07M-03, desde un archivo `modelos-en-pantalla.json`, y en la hoja «Modelos» van como referencia (D33). El informe trae cada uno con sus valores, para crearlos en pantalla en el despliegue final (§7).
5. **Plantilla de acuerdos nueva:** se descarga vacía de la base de ensayo (C-F07M-10) y se llena. «Clientes», «Importadores», «Facturar a» y «Retenciones» pasan como están en el borrador de T-1 bis. «Modelos», del paso 2. «Tarifas», una fila por tarifa que sí se carga, con cliente, tipo de mercancía, modalidad, modelo y la fecha que ya tenía. «Precios base», las 8 filas de precios y montacargas de la hoja «Tarifas base» de T-1 bis. «Tarifas base», sus 6 filas por fórmula, cada una con su modelo (si coincide con el de un cliente, es el mismo modelo). Las columnas «Clave del borrador (no se importa)» y «Revisar» siguen al final de cada hoja; el lector las ignora.
6. **`completar-nit.sh`** se ajusta a las hojas nuevas.
7. **Validación:** en la base de ensayo, la vista previa (C-F07M-11) con los números provisionales y con la copia de sustitutos, como T-1 bis (`P07A/` §14.1, paso 7). Cuenta los resultados por hoja. No confirma nada.
8. **Entrega**, en `db_legacy/trabajo/acuerdos/t1-ter/`: `borrador-acuerdos-2026.xlsx`, `modelos-en-pantalla.json`, `tarifas-iguales-a-la-base.csv`, `informe-t1-ter-carga-inicial-2026.md` y los scripts. El borrador de terceros y las listas de depósitos de T-1 bis no cambian y se quedan donde están.

### 14.2 Estado

**T-1 ter: hecha el 2026-11-30.** Sobre `fase-2` (BE `9c52348`; la copia de trabajo en `f2/f07-modelos-tarifa` `db344c1`, con el mismo árbol), sin cambios de código, ramas ni migraciones. Todo lo producido queda fuera de git, en `db_legacy/trabajo/acuerdos/t1-ter/` (`DEC-007`): `borrador-acuerdos-2026.xlsx`, `modelos-en-pantalla.json`, `tarifas-iguales-a-la-base.csv`, `informe-t1-ter-carga-inicial-2026.md`, `completar-nit.sh` (paso 6) y los scripts (`armar.py`, `crear_modelos.py`, `validar.py`, `armar_informe.py`; reúsan `rellenar/` y la lógica de T-1 bis). Aquí, solo cifras. **Parte 3 cerrada.**

- **Base de ensayo:** `wmsdb_t1_acuerdos`, recreada con `dotnet ef` (borrada y con las migraciones de `fase-2`, hasta `20261130130644_TariffModels`) y la importación completa del legacy (12 CSV v4 con `cargar-legacy.sh`: hashes 12 de 12, cada firme igual a su simulación, conciliación de los 133 registros en Ok). API propio en `:5285`, compilado desde una copia del árbol fuera del repo y apagado al terminar; `wmsdb` y el API de `:5281` no se tocaron. No se confirmó ninguna importación. La base queda, con los 4 modelos del paso 4.
- **Modelos (pasos 2 y 4):** 41: 37 definidos en la hoja «Modelos» y 4 de referencia (D33), creados en la base de ensayo con C-F07M-03 (4 respuestas 201) y listados en `modelos-en-pantalla.json` para crearlos en pantalla en el despliegue final. Por fórmula: porcentaje del valor 5, por tonelada o kilo 4, por vehículo 10, fijo 10, por unidad de carga 6, por cantidad 2, descargada o sobre vehículo 2, por tramos 1 y según el valor 1. Por servicio: Almacenamiento 40 y Báscula 1. Compartidos por dos o más clientes 14, de un solo cliente 26 y solo de la tarifa base 1; 5 los usa la tarifa base (4 de ellos también clientes). Nombres con el criterio de `TariffModelNaming` (los 4 de referencia, con el mismo criterio de «lo que cobra»), ninguno con el nombre de un cliente ni con « (2)»; 11 llevan una marca en «Revisar» (IVA incluido según el tarifario, D51; valor pasado a neto; Báscula en $ 0).
- **Condiciones distintas** en las 111 tarifas del borrador, con la comparación de la importación (servicio, fórmula, parámetros, papelería e IVA incluido): 40, 14 de ellas compartidas (las cifras de partida decían 44 y 15). Con la de «Tanqueros» de la tarifa base, que ningún cliente usa, son los 41 modelos.
- **Tarifas (pasos 3 y 5):** de las 111, 28 son iguales a la tarifa base de su modalidad (23 sin modalidad, comparadas con la de importación; 3 de exportación; 2 de inspección; 5 de ellas por tipo de mercancía). **No se cargan 26.** **2 se cargan, marcadas** (`DEC-002`): son tarifas por tipo de mercancía de un cliente que además tiene una tarifa general distinta; como el cobro busca primero las tarifas del cliente (`RuleSpecificity`), sin ellas ese tipo seguiría la general del cliente y no la base, que es lo que D8 busca. El usuario lo confirmó el 2026-11-30 («Se quedan cargadas», D45). **Se cargan 85:** 55 generales y 30 por tipo o modalidad; 78 en las seis fórmulas comunes y 7 en las poco usadas. Clientes con tarifa propia: 65 de 79; **14 quedan sin tarifa propia**. De las 26, 18 son generales sin modalidad; en 15 de esos clientes no hay otra fila de exportación o inspección, así que esas modalidades seguirán su base (anotado en el informe).
- **Plantilla nueva, filas por hoja:** Clientes 103, Importadores 250, Facturar a 117, Retenciones 47 (como T-1 bis), Modelos 41, Tarifas 85, Precios base 10 (los 3 precios base y las 5 tarifas de montacargas de T-1 bis, más 2 filas de solo IVA, Almacenamiento y Montacargas, con el 19 % que trae la plantilla vacía) y Tarifas base 6; 659 en total. «Clave del borrador» o «Nombre», «Usos», «Clase» y «Revisar» al final de cada hoja. Tipos de mercancía que crea: 26 (T-1 bis: 29; 3 ya no, porque su única tarifa era igual a la base).
- **`completar-nit.sh` (paso 6):** apunta a la plantilla de terceros de T-1 bis y al borrador nuevo; las hojas sin NIT («Modelos», «Precios base», «Tarifas base») no se tocan, y al final comprueba que no quede ninguna clave. Probado con la copia de números provisionales: 868 celdas con número, 0 claves pendientes.
- **Vistas previas (paso 7, C-F07M-11; terceros, C-F07A-20):** terceros con números provisionales, 260 válidas (236 «Nuevo», 20 «Suma roles», 4 «Sin cambios») y 0 errores. Acuerdos con los números provisionales: 65 válidas y 594 con error, todos «El NIT … no existe» (550) o «no tiene el rol Cliente» (44), porque la plantilla de terceros no se confirmó. **Acuerdos con sustitutos: 615 válidas y 44 con error**, todos «no tiene el rol Cliente» (los mismos 44 de T-1 bis); Modelos 37 «Nuevo modelo» y 4 «Sin cambios», Tarifas 85 «Nueva», Precios base 8 «Nueva» y 2 «Sin cambios», Tarifas base 6 «Nueva», Clientes 94 «Actualiza», Importadores 220, Facturar a 112 y Retenciones 47 «Nueva». El borrador tal cual (con las claves) se reconoce como plantilla nueva (200, sin el rechazo de D37). Ningún error fuera de los esperados de T-1 bis; ninguna fila del borrador dejó de encajar en la plantilla nueva.
- **Lo que completa o confirma Facturación** antes del despliegue final (§7): los números de documento de los 236 terceros nuevos y luego `completar-nit.sh`; los porcentajes de las 47 retenciones; crear en pantalla los 4 modelos de referencia con su nombre exacto; las filas marcadas (Clientes 103, Importadores 11, Retenciones 47, Modelos 11, Tarifas 17 —15 empates de D44 y las 2 iguales que se cargan—, Precios base 7 y Tarifas base 3); las 26 tarifas que no se cargan y los 14 clientes que quedan con la base; y lo que sigue pendiente de T-1 bis (§14.2 de `P07A/`: textos sin fórmula, base de inspección, IVA del montacargas, «Granos» y «Tanqueros», tipos perecederos, cliente de los depósitos de hojas anteriores y los pendientes conocidos).

**Cifras de partida** (borrador de T-1 bis): 111 tarifas de 79 clientes en una hoja de 38 columnas, con 9 fórmulas (104 tarifas en las seis comunes); 44 condiciones distintas, 15 compartidas por dos o más clientes y 29 de un solo cliente; 55 tarifas repiten una tarifa base, 28 la de su modalidad; «Tarifas base», 14 filas en 40 columnas (3 precios base, 5 de montacargas y 6 por fórmula). Con D8 quedan 83 tarifas por cargar.
