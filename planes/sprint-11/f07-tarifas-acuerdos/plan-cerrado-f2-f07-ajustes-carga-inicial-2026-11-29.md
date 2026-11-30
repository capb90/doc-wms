# Plan cerrado — Fase 2 · F07 Ajustes para la carga inicial (cliente responsable, tipo de mercancía y cargues)

> **Fecha:** 29 de noviembre de 2026. **Estado:** Aprobado por el usuario el 2026-11-29 («Apruebo con §10.1»), con los cambios al hub de §10.1, que aplica I (2). Precisado el mismo día, antes de ejecutar, con el análisis final (D39 a D47 en §1.9; «Sí, actualiza el plan») y con sus respuestas a las cuatro preguntas abiertas (D48 y D49; §1.10) y a la del alcance de las hojas anteriores (D50).
> **Origen:**
> - el análisis final del 2026-11-29, que contrastó el plan con las pestañas «2026», «Bascula» y «EXPO» del Excel de convenios, el legacy y el código de `fase-2` (D39 a D47), y las respuestas del usuario a sus preguntas, con el tarifario `levantamiento_staging/NUEVAS TARIFAS 2026.xlsx` (D48, D49);
> - la revisión del borrador de T-1 por el usuario (2026-11-29), que lo rechazó porque ponía el acuerdo a nombre del importador, y sus diez decisiones del mismo día (D1 a D10);
> - las respuestas del usuario a la ronda de preguntas de este plan (2026-11-29), en D11 a D18;
> - `DEC-080` (AF-75, AF-76, AF-112, AF-114, AF-123, AF-125; H-069 a H-071), `DEC-081`, `DEC-022`, `DEC-056` y el plan maestro (`planes/sprint-11/plan-maestro-implementacion-fase-2-2026-11-20.md`, M6 a M25, §5 a §7 y §9);
> - el plan cerrado de F07 (`planes/sprint-11/f07-tarifas-acuerdos/plan-cerrado-f2-f07-tarifas-acuerdos-2026-11-26.md`), integrado en `fase-2`, y el de F05 (D15, D17 a D19; C-F05-05 a C-F05-10);
> - `contexto/patrones-de-interfaz.md` (PI-01 a PI-32) y `contexto/convenciones-tecnicas.md` §3.
>
> **Base:** BE `fase-2` `c66f417` · FE `fase-2` `1c375a5` (F01 a F07 integradas) · docs `main` `c09f610`. Rama: `f2/f07-ajustes-carga-inicial` en BE y FE, que sale de `fase-2`.
> **Partes:** 0 (contrato, §2) · 1 (backend, tres fases) · 2 (maquetación, dos fases y la revisión del usuario) · 3 (integración en dos fases y T-1 bis, §13 y §14). **Migraciones:** `MerchandiseTypeTariffs` (BE-1) y `CustomerImporterLinks` (BE-2); BE-3 no lleva.
> **Rutas:** relativas a `code_workspace/`. Prefijos: `B/` = `Backend/wms-api/`; `F/` = `Frontend/wms/app/`; `FT/` = `Frontend/wms/test/`; `D/` = `docs/`; `A/` = `D/levantamiento-2026-11/fase_2-analisis-funcional-2026-11-19.md`; `PM/` = el plan maestro; `P05/` = `D/planes/sprint-11/f05-comercio-exterior/plan-cerrado-f2-f05-comercio-exterior-2026-11-25.md`; `P07/` = el plan cerrado de F07; `P08/` = `D/planes/sprint-11/f08-operacion-facturas/plan-cerrado-f2-f08-operacion-facturas-2026-11-28.md`; `PI/` = `D/contexto/patrones-de-interfaz.md`.

**Cómo leer este plan.** El ejecutor de cada parte lee §0, §1, §2.1 (índice) y la sección de su fase en §8 (o §13 y §14 en la parte 3). Cada fase nombra sus decisiones, sus endpoints (ficha en §2.2 y esquema en §2.3), sus archivos (§3) y sus casos QA (§6). El resto se lee solo cuando la fase lo cita. Las líneas citadas son de `fase-2` `c66f417` y `1c375a5`; si `fase-2` avanzó, cada ejecutor las confirma con `grep` antes de cambiar. Los IDs de este plan llevan la letra A: `C-F07A-nn` y `QA2-F07A-nnn`; las decisiones `Dn` son propias de este plan y no reemplazan las de `P07/`, salvo donde lo dicen.

---

## 0. Instrucciones para el ejecutor

1. **Lecturas mínimas:** `D/README.md`, el `AGENTS.md` de tu repo (su sección «Eficiencia de contexto y cierres por fase» rige tu trabajo), `D/procesos/flujo-de-trabajo-agentes.md`, `PM/` §1.2, §5 y §6, y de este plan §0, §1, §2.1 y tu fase. El frontend lee además `D/contexto/convenciones-tecnicas.md` §3 y `PI/`.
2. **Rama y git** (`PM/` §5.3): `git fetch`; si `develop` avanzó, fusiona `develop` en `fase-2`; crea `f2/f07-ajustes-carga-inicial` desde `fase-2` (o retómala si ya existe) y trabaja ahí. Al cerrar cada fase: commit con el mensaje de §12 y push de la rama. Sin `push --force`. La fusión en `fase-2` la hace la integración (§13), en los dos repos a la vez.
3. **Antes de empezar, confirma las líneas citadas** con `grep`. Si una ruta, una firma o un comportamiento cambió, detente y pregunta con todas las dudas en un solo mensaje.
4. **Una fase por turno** (`PM/` §6): cierra la fase con sus compuertas, el commit, el push y el estado en §8 y en la matriz, y te detienes con el reporte.
5. **Migraciones:** solo con `dotnet ef … --project Wms.Infrastructure --startup-project Wms.Api` y solo contra la base local (`DEC-004`, M6), con el nombre y el contenido de §4. Antes de generarla, trae lo último de `fase-2`. Nunca edites a mano `Migrations/*`, los `*.Designer.cs` ni el snapshot. Las bases locales se recrean (`DEC-006`): ninguna migración convierte datos; las columnas de producto de las tarifas se borran sin conversión.
6. **Contrato:** §2 es la única fuente del frontend para estos ajustes. Cada endpoint nuevo o modificado de tu fase tiene al menos una prueba de integración que verifica su respuesta y sus mensajes de error (`PM/` §6.1). Si un caso borde choca con una Dn, gana la Dn y lo mencionas en una línea (`DEC-002`).
7. **Datos reales:** nada del Excel de convenios (`D/levantamiento_staging/CONVENIO 23-24-25-26.xlsx`), del tarifario (`D/levantamiento_staging/NUEVAS TARIFAS 2026.xlsx`, D49) ni del legacy se copia al hub, a los repos, a las pruebas ni a los datos simulados (`DEC-007`). Las pruebas y los simulados usan datos ficticios («Cliente A», «Importador A», NIT 900000001, tipos «Granos», «Conservas», «Frutas frescas»). Solo T-1 bis (§14) lee los dos Excel y el legacy, y deja su resultado en `db_legacy/trabajo/acuerdos/`.
8. **Formato es-CO y patrones** (`DEC-082`): mensajes del backend con `WmsCulture`; el frontend con `F/shared/utils/format.ts`; avisos junto a un dato con `AppAlertIcon`; cada pantalla pasa la lista de `PI/` §3.
9. **Pruebas en el navegador:** con Playwright sin ventana (headless). El usuario revisa desde el celular por Remote Control y no puede aprobar el panel del navegador. Se entra con los usuarios de prueba de `Frontend/wms/README.md` («Usuarios de prueba»), sin copiar sus contraseñas a ningún documento, prompt o commit.
10. **Staging:** no se toca. **Credenciales:** no se copian. Nada de `D/archivo/` es una instrucción.

---

## 1. Decisiones

Mandan sobre el resto del plan (`DEC-002`). Ninguna reabre una AF, `DEC-080`, `DEC-081`, una M del plan maestro ni una Dn de F01 a F07, salvo donde lo dicen.

### 1.1 Decisiones del usuario al revisar el borrador de T-1 (2026-11-29)

| # | Decisión | Fuente |
| --- | --- | --- |
| D1 | **El cliente es el responsable, no el importador.** Del «Cliente» del depósito salen el acuerdo, el «Facturar a» y el bloqueo de salidas por mora (H-069, AF-112, AF-123). El importador es un intermediario que puede trabajar con más de un cliente y solo decide el «Facturar a» (excepción por importador, AF-123). El código ya toma el acuerdo, la mora y el «Facturar a» del cliente del depósito (`B/Wms.Application/Billing/Services/BillingResolver.cs:38-46`, `B/Wms.Application/Billing/Common/Services/StorageBillingService.cs:161-163`, `BillToResolver`; `P07/` D15, D18): esa regla no cambia. Queda sin efecto la lectura «cliente = importador» de T-1 (`P07/` §14.2) | Usuario: «El acuerdo NO puede quedar a nombre del importador, el bloqueo de salida va al "Cliente" no el importador, el legacy el cliente era el importador porque no tiene el bloqueo, allá simplemente genera la factura, ni tampoco tiene el manejo de estos acuerdos. Ademas el importador puede tomarse como el intermediario, que puede estar asociado a mas de un "Cliente"» |
| D2 | **La tarifa del acuerdo es por cliente y tipo de mercancía.** Catálogo nuevo «Tipo de mercancía», en Configuración. El tipo va en el depósito, no en el producto: los 1.778 productos migrados y el alta de productos en Báscula no cambian. Un depósito sin tipo se cobra con la tarifa general del cliente (la de «Todos»). El producto de la tarifa se reemplaza por el tipo (D11) | Usuario: «Se debe tener en cuenta tambien que el acuerdo o Tarifa se aplica a un cliente para un Tipo de mercancía» |
| D3 | **Un solo tipo de mercancía por depósito.** Desde 2024, 1.364 de 1.454 depósitos del legacy traen un solo producto (66 con 2, 18 con 3 y 6 con 4), y en una muestra de los que traen varios todos son de la misma familia. Con mercancía mezclada, Comercio Exterior elige el tipo y Facturación ajusta el valor en Borrador, como hoy. El cobro del almacenamiento resuelve hoy la regla por producto y agrupa (`StorageBillingService.cs:150-176`, pasos 1 y 2, con la magnitud única de D12 en `:181-191`): con el tipo en el depósito, la regla sale una vez por depósito (D24) | Usuario, en el prompt del planificador (2026-11-29); lecturas del legacy local |
| D4 | **CE asigna el tipo y el cliente en el detalle del depósito; Facturación apoya desde su vista nueva.** Cambiar el tipo o el cliente recalcula la factura del período con el mecanismo único de `DEC-022` (AF-76, como la marca «Queda sobre el vehículo», `P07/` D34); el cambio de cliente con facturas sigue `DEC-056` con `DepositCustomerBillingChange`, que se reúsa (D27) | Usuario: «CE asigna en el detalle del deposito, facturación es un apoyo pero no es su función principal, se habilita tambien la opción de agregar cliente y tipo en la nueva vista de depositos» |
| D5 | **Cliente sugerido por importador.** En el depósito, al elegir el importador, el selector de Cliente muestra primero los clientes que trabajan con ese importador y, si es uno solo, lo precarga; CE puede escoger otro. La relación sale de D13 y la sugerencia, de D26 | Usuario: «Sugerir los del importador» |
| D6 | **Vista nueva en Facturación con el listado de depósitos**, con la asignación rápida de cliente y tipo (D16, D34). No choca con «Depósitos pendientes» de F08 (`P08/` D9, D45): un depósito sin cliente no genera factura (AF-75) y no aparece allí | Usuario: «Como el cliente de un deposito es mas relevante para facturación, agregar una opción rapida de asignar el cliente a un deposito al operario de facturación, se me ocurre crear una nueva vista en facturación con el listado de depositos y una opción rapida de asignar el cliente» |
| D7 | **Cargue masivo de terceros por Excel**, en Configuración › Terceros, con plantilla descargable, vista previa fila por fila y confirmar, con el mismo patrón que la importación de acuerdos (`P07/` C-F07-37 a C-F07-39, D37 a D41, ClosedXML). Sirve también después del despliegue y para crear los responsables (clientes), los importadores y los «Facturar a» que faltan (D18, D28, D35) | Usuario: «Crear uno por uno conlleva trabajo, se debe habilitar una opción de cargue masivo mediante un formato de excel, esto le facilitaría al operario agregar varios terceros al tiempo» |
| D8 | **Precios base en la plantilla de acuerdos:** hoja nueva «Tarifas base» con los precios base de los servicios y las tarifas de montacargas por tipo de vehículo (alcance en D17 y D30). La columna «Producto» de la hoja «Tarifas» pasa a «Tipo de mercancía» (D11, D29) | Usuario: «Hoja en la plantilla» |
| D9 | **El Excel de convenios es la referencia.** La hoja 2026 es la actualizada y trae la columna «TIPO DE MERCANCIA», con la que se resuelven las tarifas que cambian según la mercancía (los 6 conflictos de T-1). La pestaña «Bascula» trae el bloque «TARIFAS 2026»: báscula, guía de salida y papelería con IVA incluido, almacenamiento de importaciones con su mínima, y montacargas por tipo de vehículo (Tractomula, Dobletroque, Sencillo, Turbo y Guacal o Estiba) | Usuario: «la tabla que esta en la pestaña 2026, es la actualizada y debe ser la referencia principal, adicional en la pestaña Bascula se encuentra los precios base de los servicios» |
| D10 | **Se rehace la carga inicial (T-1 bis, §14).** El borrador de T-1 (`db_legacy/trabajo/acuerdos/`, `P07/` §14.2) queda sin efecto. El nuevo usa el responsable como cliente, el tipo de mercancía de la hoja, los precios base de la pestaña «Bascula» y una plantilla de terceros llena con los responsables, importadores y «Facturar a» que faltan (sin NIT ni cédula: van en blanco y marcados para que Facturación los complete); además, la lista de los depósitos migrados activos con su cliente propuesto (en el legacy el cliente de los 133 depósitos quedó igual al importador), que en el despliegue final se corrigen con la vista nueva. Todo queda fuera de git (`DEC-007`) | Usuario, en el prompt del planificador (2026-11-29) |

**Cifras de la hoja 2026** (solo cifras): 216 filas; 76 responsables, de los que 74 son nombres de persona y ninguno existe hoy como tercero; 178 importadores; 7 importadores trabajan con más de un responsable (6 con tarifa distinta según el responsable); 24 responsables trabajan con varios importadores y 52 con uno; 22 responsables tienen más de una tarifa distinta; 135 tipos de mercancía distintos (42 coinciden con el nombre de un producto migrado), y 14 filas traen un tipo que dice «perecederos» (8 textos); 9 filas sin responsable.

### 1.2 Respuestas del usuario a la ronda de preguntas (2026-11-29)

| # | Decisión | Fuente |
| --- | --- | --- |
| D11 | **El tipo reemplaza al producto en las tarifas.** La tarifa del acuerdo (`AgreementService.ProductId`, `B/Wms.Domain/Entities/Agreement/AgreementService.cs:22`) y la tarifa base (`ServicePricingRule.ProductId`, `B/Wms.Domain/Entities/Service/ServicePricingRule.cs:20`) cambian el producto por el tipo de mercancía: el ámbito queda servicio, tipo (o todos), modalidad (o todas) y perecedero (sí, no o todos). Precisa AF-125 («basta con la mercancía»), que ahora es el tipo. El alta de productos y los productos del depósito no cambian | Usuario: «Reemplazar por el tipo (Recomendada)» |
| D12 | **Un tipo que no existe se crea al importar la plantilla de acuerdos.** La vista previa lo anuncia en la fila («Nueva; crea el tipo «{nombre}»») y se crea al confirmar; el nombre se compara sin mayúsculas, tildes ni espacios repetidos, para no duplicar | Usuario: «Crearlo al importar (Recomendada)» |
| D13 | **La relación cliente–importador es una lista que se llena sola.** Cada cliente tiene su lista de importadores con los que trabaja, en su configuración de facturación. Se suma sola al guardar un depósito con cliente e importador, se carga con la plantilla de acuerdos (hoja «Importadores» y las excepciones de «Facturar a») y Facturación la edita (D25, D36) | Usuario: «Lista que se llena sola (Recomendada)» |
| D14 | **Estos ajustes van antes de F08.** F08 arranca cuando la integración de estos ajustes esté fusionada en `fase-2`; su plan cambia en lo que lista §10.1 | Usuario: «Antes de F08 (Recomendada)» |
| D15 | **El perecedero sale del tipo de mercancía.** Hoy ninguna pantalla marca un depósito como perecedero: el interruptor «Flujo perecederos» estaba en la sección «Pesaje y observaciones» de Báscula, que AF-10 quitó (`A/`:2014); `ServiceRecord.IsPerishable` sigue y el cobro lo lee (`StorageBillingService.cs:163`), así que una tarifa con «Perecedero: Sí» nunca aplica. El catálogo lleva «Perecedero» (sí o no) por tipo; el depósito es perecedero, para el cobro, si su tipo lo es. La tarifa conserva su dimensión «Perecedero» (sí, no o todos): una tarifa con «Perecedero: Sí» y tipo «Todos» aplica a todos los tipos perecederos. «Perecederos» no es un tipo | Usuario, a su pregunta «¿PERECEDEROS sería también un tipo?» y «Pero en el diseño actual donde se marca si es perecedero o no el deposito?», con el hallazgo de arriba: «Del tipo de mercancía (Recomendada)» |
| D16 | **La vista nueva usa pestañas y un modal.** Pestañas «Sin cliente», «Sin tipo» y «Todos», con contador; «Asignar cliente y tipo» abre un modal chico con Cliente (con los sugeridos) y Tipo de mercancía (D34) | Usuario: «Pestañas y modal (Recomendada)» |
| D17 | **La hoja «Tarifas base» carga todo el bloque 2026:** precios base (Báscula, Guía de salida, Papelería), montacargas por tipo de vehículo y la tarifa base de almacenamiento por fórmula (el % del valor CPI con su mínima) (D30) | Usuario: «Todo el bloque 2026 (Recomendada)» |
| D18 | **La plantilla de terceros suma roles a uno que existe.** Una fila con un número de documento nuevo crea el tercero; con uno que ya existe solo agrega los roles que le falten, sin cambiar el nombre ni el tipo de documento y sin quitar roles. La vista previa dice qué hará cada fila (D28) | Usuario: «Suma los roles (Recomendada)» |

### 1.3 Modelo y cobro (BE-1)

| # | Decisión | Fuente |
| --- | --- | --- |
| D19 | **Catálogo «Tipo de mercancía»** (`MerchandiseType`, `B/Wms.Domain/Entities/Administration/MerchandiseType.cs`, tabla `merchandise_types`): `Name` (2 a 100 caracteres, único sin distinguir mayúsculas, tildes ni espacios repetidos, con la columna `normalized_name`), `IsPerishable` (D15), `IsActive`, `CreatedAt`, `UpdatedAt`; auditable con el rótulo «Tipo de mercancía». Sin semilla: los tipos llegan por el catálogo o la plantilla (D12). Se desactiva en cualquier momento; se borra solo si ningún depósito ni tarifa lo usa (409). Un tipo inactivo no se puede asignar ni usar en una tarifa nueva, y lo ya asignado sigue cobrando. Endpoints en `AdministrationController`, como los tipos de unidad de carga (`B/Wms.Api/Controllers/v1/AdministrationController.cs:163-200`) | D2, D12, D15; patrón de `CargoUnitType` |
| D20 | **El tipo en el depósito:** `WarehouseStorage.MerchandiseTypeId` (nulo, FK `Restrict`, índice). Es opcional para confirmar (como el cliente, AF-75) y se edita en Borrador y Confirmado (`P05/` D18). Lo cambian C-F07A-05 (CE) y C-F07A-09 (Facturación). `DraftCorrectionBillingRules.ChangedBillingFields` suma el campo «tipo de mercancía», así que cambiarlo recalcula la factura del período una sola vez, después del commit (`P05/` D19, `DEC-022`). El tipo no cambia el número ni el estado del depósito | D3, D4; `P05/` D18, D19 |
| D21 | **Perecedero para el cobro.** `StorageBillingService` pasa al resolver el `IsPerishable` del tipo del depósito, o nulo si no tiene tipo (`:161-163` hoy pasa `storage.ServiceRecord.IsPerishable`). Con nulo, el resolver solo ve tarifas con «Perecedero: Todos» (la regla de hoy para un contexto sin dimensión, `B/Wms.Application/Billing/Services/RuleSpecificity.cs:53-59`). `ServiceRecord.IsPerishable` no se toca ni se borra (fuera de alcance, §10) | D15 |
| D22 | **Ámbito de la tarifa.** `AgreementService` y `ServicePricingRule` cambian `ProductId` y su navegación por `MerchandiseTypeId` y `MerchandiseType`; `AgreementTariffScope` (`B/Wms.Domain/Entities/Agreement/AgreementTariffTimeline.cs:9`) cambia su campo de producto por el tipo. La línea de tiempo de `P07/` D23 no cambia; el índice único de las tarifas del acuerdo se rehace con el tipo (§4). Las tarifas por fórmula de «Tarifas de servicios» (C-F07-43 a C-F07-47) llevan el tipo en el mismo lugar. Mensajes: «No existe el producto {id}.» pasa a «No existe el tipo de mercancía {id}.», y se suma 400 «El tipo de mercancía «{nombre}» está inactivo.» en altas y ediciones | D11 |
| D23 | **Resolver.** `IBillingResolver.ResolveRuleAsync` y `ResolveAsync` cambian `productId` por `merchandiseTypeId` (`BillingResolver.cs:23-31`, `:113-121`). `RuleSpecificity.Select` (`RuleSpecificity.cs:24-77`) conserva su escalera con el tipo en lugar del producto: tipo + modalidad → tipo con modalidad «Todas» → tipo «Todos» con modalidad → ambos «Todos», y antes, las dos pasadas de perecedero (exacta, luego «Todos»). La guía (`B/Wms.Application/ForeignTrade/Common/Services/ForeignTradeService.cs:40`) y el montacargas (`B/Wms.Application/Warehouse/Common/Services/ForkliftService.cs:86`) cambian `a.ProductId == null` por `a.MerchandiseTypeId == null`. Báscula sigue sin dimensión (`B/Wms.Application/Weighbridge/Common/Services/WeighbridgeService.cs:80-81`). *Precisada por D42: el tipo va antes que el perecedero* | D11, D15 |
| D24 | **Cobro del almacenamiento, una regla por depósito.** En `StorageBillingService.cs:150-176`, el paso 1 resuelve la regla una sola vez, con el tipo y el perecedero del depósito (D21), y el paso 2 deja un solo grupo con todos los productos con stock; si la regla falla por una regla de negocio, todos van al cargo de respaldo (D4 del cobro de hoy) con su motivo. La magnitud única (D12 del cobro, `:181-191`) ya no puede fallar con una sola regla: se conserva sin cambios. El cargo sigue guardando sus productos y la etiqueta de la línea con sus nombres (`:887-917`). El simulador (C-F07-32, `B/Wms.Application/Billing/Queries/CalculateBillingPreview/CalculateBillingPreviewQuery.cs:8`) cambia `productId` por `merchandiseTypeId` (C-F07A-15) | D3, D11 |

### 1.4 Depósito, relación cliente–importador y vista de Facturación (BE-2)

| # | Decisión | Fuente |
| --- | --- | --- |
| D25 | **Relación cliente–importador** (`CustomerImporter`, tabla `customer_importers`: cliente, importador, origen `Manual` · `Deposit` · `Import`, `created_at`; única por cliente e importador; auditable con el rótulo «Importador del cliente»). Se suma sola, con origen `Deposit`, al guardar un depósito que queda con cliente e importador (C-F07A-05 y C-F07A-09), si el par no existe; con origen `Import`, al confirmar la plantilla de acuerdos (hoja «Importadores» y excepciones de «Facturar a», D29); y con origen `Manual`, desde P-FAC-11 (C-F07A-11). Quitar un par solo quita la sugerencia: no toca depósitos, excepciones ni facturas. El cliente debe tener el rol Cliente y el importador el rol Importador. *Precisada por D39 (importador o exportador) y D41 (el mismo tercero como cliente e importador)* *Precisada (2026-11-30, `DEC-085`) por D19 de el plan del rediseño de «Clientes y acuerdos» (`plan-cerrado-f2-f07-rediseno-clientes-acuerdos-2026-11-29.md`): «Quitar» un importador borra la relación y también su excepción de «Facturar a».* | D5, D13; AF-123 |
| D26 | **Sugerencia en el selector de Cliente.** `GET stakeholder` (C-F01-25; `B/Wms.Application/Stakeholders/Queries/GetStakeholders/GetStakeholdersQuery.cs:8-22`) suma `importerId`: con él, los terceros de la lista que tienen ese importador en su relación van primero, con `worksWithImporter: true`, y el resto sigue en el orden de hoy con `false` (sin `importerId`, el campo no viaja). En el detalle del depósito y en el modal de Facturación, el selector muestra la línea secundaria «Trabaja con {importador}» en los sugeridos; al elegir o cambiar el importador, si el cliente está vacío y la primera página trae exactamente un sugerido (el primero con `true` y el segundo con `false` o sin segundo), lo precarga. Nunca cambia un cliente ya elegido | D5, D13 |
| D27 | **Una sola regla para asignar cliente y tipo.** La parte del cliente de `UpdateDepositMainDataHandler` (`B/Wms.Application/ForeignTrade/Commands/UpdateDepositMainData/UpdateDepositMainDataHandler.cs:130`, `:150-166`, `:299-346`: rol Cliente, «con período abierto no se deja vacío», `DEC-056` con `DepositCustomerBillingChange`, apertura tardía del primer período de `P05/` D17 y el aviso de advertencias) pasa a un servicio propio, `DepositClassificationService` (`B/Wms.Application/ForeignTrade/Common/Services/`), que también aplica el tipo (D20) y suma la relación (D25). Lo usan C-F07A-05 y C-F07A-09, con el mismo recálculo después del commit (`P05/` D19). Los mensajes de error de hoy no cambian | D4; `P05/` D17, D19; `DEC-056` |
| D28 | **Vista de depósitos de Facturación** (C-F07A-08 y C-F07A-09, `BillingAccess`, en un controlador nuevo `BillingDepositsController`). Lista los depósitos en Borrador y Confirmado de las tres modalidades, con filtros por columna y `missing` (`Customer` o `MerchandiseType`) para las pestañas. La asignación solo cambia cliente y tipo; cualquier otro dato se corrige en CE | D6, D16 |

### 1.5 Plantillas (BE-3; la columna de tipo de la hoja «Tarifas», en BE-1)

| # | Decisión | Fuente |
| --- | --- | --- |
| D29 | **Cambios a la plantilla de acuerdos** (`B/Wms.Application/Agreements/Import/`, `P07/` D37 a D41 y C-F07-37 a C-F07-39). **Hoja «Tarifas» (BE-1):** «Producto (SKU o nombre; vacío = todos)» `product` (`AgreementTemplateLayout.cs:34`, `:71`) pasa a «Tipo de mercancía (vacío = todos)» `merchandiseType`. El tipo se busca por nombre normalizado; si no existe, la fila queda válida y crea el tipo al confirmar (D12), con `IsPerishable` = el «Perecedero» de la fila (Sí → perecedero; No o vacío → no). Si el tipo existe y la fila dice «Perecedero: Sí» con un tipo no perecedero (o «No» con uno perecedero), la fila es error. Un tipo inactivo es error. Salen los mensajes del producto (`AgreementImportRules.cs:362-363`). **Hoja nueva «Importadores» (BE-3):** «NIT del cliente» `customerNit` · «NIT del importador» `importerNit`; crea el par (D25, origen `Import`) o «Sin cambios»; no borra pares. **Hoja nueva «Tarifas base» (BE-3):** D30. **Hoja «Facturar a»:** cada excepción suma también el par cliente–importador. **Orden de aplicación** en la transacción: tipos nuevos, IVA de los servicios (D46), Clientes, Importadores, Facturar a, Retenciones, Tarifas, Tarifas base. Las hojas «Importadores» y «Facturar a» aceptan el NIT de un importador o de un exportador (D39). El tope de 2.000 filas cuenta todas las hojas de datos. La plantilla vacía (sin `customerId`) trae «Tarifas base» llena con lo vigente, para que importarla sin cambios dé «Sin cambios»; la de un cliente trae además sus importadores y deja «Tarifas base» vacía *Las hojas «Tarifas» y «Tarifas base» cambiaron con los modelos de tarifa (`DEC-086`; plan de modelos, D12, D19 y §2.4).* | D8, D11, D12, D13, D15, D17 |
| D30 | **Hoja «Tarifas base».** Columnas: «Servicio» `service` · «Tipo de vehículo (solo Montacargas)» `vehicleType` · «Tipo de mercancía (vacío = todos)» `merchandiseType` · «Perecedero (Sí, No o vacío)» `perishable` · «Modalidad (vacío = todas)» `modality` · «Fórmula (vacío = precio base)» `formula` · «Precio» `price` · «IVA del servicio (%) (vacío = no cambia)» `vatPercent` (D46) · una columna por clave de parámetro, como «Tarifas» · «Papelería (Sí o No)» `paperwork` · «IVA incluido (Sí o No)» `taxIncluded` · «Vigente desde (dd/mm/aaaa)» `validFrom`. **Tres clases de fila:** (a) **Montacargas** con tipo de vehículo y precio, sin fórmula → la tarifa por tipo de vehículo (`ForkliftRate`, la regla de C-F07-52); la tarifa se guarda sin IVA (`P07/` D19): con «IVA incluido: Sí», precio ÷ (1 + IVA del servicio), a 2 decimales `AwayFromZero`; «Vigente desde» no aplica. (b) **Otro servicio sin fórmula** con precio → precio base con vigencia (`ServicePrice`, `DEC-055`, la regla de C-F07-10) desde «Vigente desde» (obligatoria), neto como en (a); el mismo servicio y día con otro precio es «Actualiza», igual es «Sin cambios». (c) **Con fórmula** → tarifa base por fórmula (`ServicePricingRule`, `P07/` D26, sin vigencia) por ámbito (servicio, tipo, modalidad, perecedero): con una activa del mismo ámbito, «Actualiza la tarifa base» (fórmula, parámetros, papelería e «IVA incluido») o «Sin cambios»; si no, «Nueva»; «Vigente desde» no aplica. Tipo, modalidad y perecedero solo en (c); tipo de vehículo solo en (a). Los tipos nuevos se crean como en D29 *Las hojas «Tarifas» y «Tarifas base» cambiaron con los modelos de tarifa (`DEC-086`; plan de modelos, D12, D19 y §2.4).* | D8, D9, D17 |
| D31 | **Plantilla de terceros** (`B/Wms.Application/Stakeholders/Import/`, con ClosedXML como D37 de F07: `StakeholderTemplateWorkbook`, `StakeholderTemplateReader` y la regla pura `StakeholderImportRules`). Hojas «Instrucciones», «Terceros» y «Catálogos». Fila 1 rótulo, fila 2 clave técnica oculta y protegida, datos desde la fila 3 (como `P07/` D38 y D61). Columnas de «Terceros»: «Nombre o razón social» `name` · «Tipo de documento (NIT, RUT, CC, Pasaporte o RUC)» `idType` · «Número de documento» `idNumber` · «Cliente (Sí o No)» `customer` · «Importador» `importer` · «Exportador» `exporter` · «Agencia de aduanas» `customsAgency` · «Empresa de transporte» `transportCompany` · «UAP (Sí o No)» `isUap`. Listas desplegables para el tipo de documento y los Sí/No. **Reglas:** nombre de 3 caracteres o más; tipo de documento del catálogo (`IdentificationType`); número sin puntos, espacios ni dígito de verificación, como lo lee la plantilla de acuerdos; al menos un rol. **Qué hace cada fila (D18):** número que no existe → crea el tercero con sus roles (`New` «Nuevo»); número que existe → suma los roles que falten (`AddsRoles` «Suma {roles}») o nada (`Unchanged` «Sin cambios»); si el nombre del archivo es distinto del guardado, el mensaje lo dice («… · en el sistema: {nombre}») y no lo cambia; «UAP» solo cuenta al crear. Dos filas con el mismo número: error en la segunda. Una fila con error no frena las demás; se aplica en una transacción. Límites: `.xlsx`, hasta 5 MB y 2.000 filas | D7, D18; `B/Wms.Application/Stakeholders/Commands/CreateStakeholder/CreateStakeholderValidator.cs:10-21` |

### 1.6 Pantallas (FE)

| # | Decisión | PI |
| --- | --- | --- |
| D32 | **Tipos de mercancía** (`/admin/merchandise-types`; menú Configuración, después de «Productos», para Admin, CE y Facturación, como `ConfigurationAccess`). Listado `AppDataTable` en modo `client` (`all`), como Tipos de unidad de carga (`F/pages/admin/cargo-unit-types/index.vue`): Nombre ↕ (filtro), Perecedero (Sí/No, filtro), Estado (filtro) y Acciones (✎ «Editar», activar o desactivar, 🗑 «Eliminar» con `separator`; menú ⋮ si pasan de tres). Barra: «+ Nuevo tipo» a la derecha. Alta y edición en un modal chico: Nombre y el interruptor «Perecedero» | PI-01 a PI-04, PI-08, PI-26, PI-32 |
| D33 | **Detalle del depósito de CE** (etapa «Datos principales», `F/features/foreign-trade/components/DepositMainDataStage.vue`; pantalla integrada: la cambia la integración, como `P07/` D50). (1) Sección nueva «Mercancía» (icono `pi pi-box`) entre «Terceros» (`:303-333`) y «Pesos y valor CPI» (`:335`), con «Tipo de mercancía» (`AppSearchSelect` sobre C-F07A-01, línea secundaria «Perecedero» cuando lo es, «+» de alta rápida que abre el modal de D32 y lo deja elegido). (2) El selector «Cliente» (`:150`, `:308-322`) pide los clientes con el importador del formulario (C-F07A-07), muestra «Trabaja con {importador}» en los sugeridos y precarga según D26 al cambiar el importador. El texto de ayuda del cliente no cambia. En una exportación, el selector pide los clientes con el exportador del formulario y la línea dice «Trabaja con {exportador}» (D39); en una inspección no hay sugerencia. «Guardar» envía `merchandiseTypeId` (C-F07A-05) | PI-16, PI-17, PI-22, PI-24 |
| D34 | **Depósitos** (`/billing/deposits`; menú Facturación: Dashboard, Facturas, Depósitos, Depósitos pendientes y Pagos; Admin y Facturación). Listado `AppDataTable` en modo `server`. Barra: a la izquierda las pestañas «Sin cliente» (por omisión), «Sin tipo» y «Todos», con su contador (el `totalCount` de C-F07A-08 con su `missing`, como `P07/` D57); a la derecha «Limpiar filtros» y «Exportar». Columnas: N.º depósito ↕, Modalidad, Ingreso ↕ (fecha, filtro con rango), Documento (tipo y número en dos líneas, PI-05), Importador / exportador (nombre y NIT; el exportador en una exportación, D39), Cliente (nombre y NIT; «Sin cliente» atenuado), Tipo de mercancía («Sin tipo» atenuado; «Perecedero» pequeño y atenuado debajo), Productos (una línea por producto, hasta tres y «+{n} más»), Valor CPI ↕ (en su moneda), Estado (Borrador o Confirmado) y Acciones («Asignar cliente y tipo», `pi pi-user-edit`, botón de solo icono con tooltip). Filtros por columna en número, modalidad, ingreso, documento, importador, cliente, tipo y estado. **Modal «Asignar cliente y tipo»** (`DepositClassificationDialog`, sobre `AppCrudDialog` con `subtitle`, `P07/` D58): encabezado con «Depósito {N} · {importador}» en la segunda línea; «Cliente» (`AppSearchSelect` con la sugerencia de D26 y «+» de alta rápida, C-F01-141) y «Tipo de mercancía» (como D33); pie «Cancelar» y «Guardar». Al guardar, un aviso de una línea: «Guardado.», «Guardado · factura del período recalculada.» o «Guardado · se abrió el primer período.»; los 409 de `DEC-056` se muestran como error | PI-01 a PI-05, PI-07, PI-08, PI-20, PI-22, PI-32 |
| D35 | **Importar terceros** (`/admin/stakeholders/import`; página que no es listado, copia de `/rates/agreements/import`, P-FAC-14, `P07/` D46). Pasos «1 Cargar archivo», «2 Vista previa» y «3 Confirmar»; zona para soltar el archivo (PI-25) y «Descargar plantilla»; vista previa en tabla con Fila, Nombre, Documento (tipo y número en dos líneas), Roles, Resultado (etiqueta: verde «Nuevo», azul «Suma roles», gris «Sin cambios», rojo «Error» con su mensaje), con filtro por resultado; pie «{n} filas válidas · {m} con error (no se cargan)», «Cancelar» y «Confirmar importación»; el paso 3 muestra lo aplicado. La barra de `/admin/stakeholders` suma «Importar terceros» a la derecha, junto a «+ Nuevo tercero», para Admin, CE y Facturación | PI-01, PI-02, PI-20, PI-25, PI-32 |
| D36 | **Importadores del cliente en P-FAC-11** (`/billing/configurations/[customerId]`): sección nueva «Importadores y exportadores» (D39) después de «Excepciones por importador», con tabla Importador o exportador (nombre y NIT), Origen («Manual», «Depósito» o «Plantilla») y Acciones (🗑 «Quitar», solo icono con tooltip), y «+ Agregar» en el slot de acciones, que abre un modal con el selector «Importador o exportador», que busca los dos roles; el selector de las excepciones de «Facturar a» (`F/features/rates/composables/catalog.queries.ts:36`) busca igual y cambia su rótulo. Agregar y quitar guardan al momento (C-F07A-11, C-F07A-12), como las retenciones de un «Facturar a» (`P07/` D43) *Precisada (2026-11-30, `DEC-085`) por D19 de el plan del rediseño de «Clientes y acuerdos» (`plan-cerrado-f2-f07-rediseno-clientes-acuerdos-2026-11-29.md`): la página del cliente se retiró; «Importadores y exportadores» y las excepciones son una sola tabla en el drawer de configuración, con la columna «Facturar a».* | PI-13, PI-20, PI-22, PI-27 |
| D37 | **Tarifas por tipo en Tarifas y acuerdos.** `TariffDialog` (`F/features/rates/components/TariffDialog.vue:37`, `:78`, `:106`, `:173`, `:218-222`) cambia «Producto» por «Tipo de mercancía» (selector de los tipos activos, «Todos» = vacío), en modo acuerdo y en modo tarifa base. `/rates/agreements/[customerId]` y el drawer de `/rates/services` cambian la columna y el filtro «Producto» por «Tipo de mercancía». El simulador de «Agregar tarifa» no cambia: llama a `billing/formula-preview`, que no lleva producto ni tipo (corregido al revisar BE-1; C-F07A-15 va en `billing/preview`, que hoy no usa ninguna pantalla). P-FAC-14 (`/rates/agreements/import`) cambia la columna «Producto» por «Tipo de mercancía», suma las hojas «Importadores» y «Tarifas base» al filtro de hoja y muestra el aviso de tipo creado del mensaje | PI-04, PI-17, PI-32 |
| D38 | **Dominio y datos simulados** (M12). El catálogo de tipos va en `F/features/administration/` (`contracts/merchandise-type.ts`, `services/merchandise-type.source.ts`, `mocks/`), la importación de terceros en `F/features/stakeholders/` (`contracts/stakeholder-import.ts` y su fuente), la vista de depósitos en `F/features/billing/` (`contracts/billing-deposit.ts`, `services/billing-deposit.source.ts`, `components/DepositClassificationDialog.vue`) y los importadores del cliente en `F/features/rates/` (`contracts/customer-importer.ts`). La maquetación usa la sesión simulada (`NUXT_PUBLIC_MOCK_SESSION=true`, `?roles=Admin,Billing` o `?roles=Admin,ForeignTrade`). Las páginas nuevas entran a `PATTERN` o a `OUTSIDE` de `FT/unit/guards/list-pattern-routes.ts` desde la maquetación | M12; `P07/` D51 |

### 1.7 Permisos por endpoint (`B/Wms.Domain/Security/WmsPolicyRoles.cs`; `PM/` §5.6, `DEC-005`)

Ninguna política nueva.

| Endpoints | Política | Quién lo usa |
| --- | --- | --- |
| C-F07A-01 | `[Authorize]` (como `GET administration/cargo-unit-types`) | CE (detalle), Facturación (vista y tarifas), Configuración |
| C-F07A-02 a C-F07A-04 | `ConfigurationAccess` (Admin, CE, Facturación; `WmsPolicyRoles.cs:115`) | Configuración › Tipos de mercancía; alta rápida en CE y Facturación |
| C-F07A-05, C-F07A-06 | `ForeignTradeAccess` (las de hoy) | Detalle del depósito |
| C-F07A-07 | la de hoy (`ActiveUser`) | Selectores de cliente |
| C-F07A-08 a C-F07A-12 | `BillingAccess` | Depósitos de Facturación; P-FAC-11 |
| C-F07A-13 a C-F07A-18 | las de hoy (`P07/` §1.7) | Tarifas y acuerdos |
| C-F07A-19 a C-F07A-21 | `StakeholderConfigurationAccess` (Admin, CE, Facturación; `WmsPolicyRoles.cs:128`) | Configuración › Terceros |

Nadie pierde una función: los endpoints de hoy solo cambian su forma (producto por tipo) y sus consumidores son las pantallas de F07 que cambia este plan.

### 1.8 Cada decisión en su fase

| Decisiones | Fases |
| --- | --- |
| D1 (regla sin cambio de código), D9, D10 | T-1 bis |
| D2, D3, D11, D15, D19, D21 a D24 | BE-1; FE-1 (catálogo), FE-2 (tarifas); I (1) |
| D12 | BE-1; FE-2 (vista previa); T-1 bis |
| D4, D20, D27 | BE-1 (modelo), BE-2; I (1) (detalle de CE) |
| D5, D13, D25, D26 | BE-2, BE-3 (hoja «Importadores»); FE-2; I (1) |
| D6, D16, D28, D34 | BE-2; FE-2; I (1), I (2) (menú) |
| D7, D18, D31, D35 | BE-3; FE-1; I (1) |
| D8, D17, D29, D30 | BE-1 (columna de tipo), BE-3; FE-2; T-1 bis |
| D14 | Orden de §11; §10.1 en I (2) |
| D32, D33, D36, D37, D38 | FE-1, FE-2, I (1), I (2) |
| D39 | BE-2 (relación, «Facturar a», sugerencia), BE-3 (hojas «Importadores» y «Facturar a»); FE-2 (P-FAC-11 y la vista de depósitos); I (1) (detalle de CE); T-1 bis (pestaña «EXPO») |
| D41 | BE-2; T-1 bis |
| D42 | BE-1 |
| D46 | BE-3; FE-2 (vista previa); T-1 bis |
| D40, D43, D44, D45, D49, D50, D51 | T-1 bis |
| D48 | BE-1 |
| D47 | §7; el plan del despliegue final (`PM/` §7.3) |

### 1.9 Decisiones del análisis final (2026-11-29, antes de ejecutar)

Recomendaciones del análisis final que el usuario mandó registrar («Sí, actualiza el plan»). Precisan D23, D25, D29 y D30 de este plan y D15 de `P07/`; no reabren ninguna AF.

**Cifras del análisis** (solo cifras): con cliente = responsable, la hoja 2026 trae 174 pares responsable–tipo y solo uno con dos tarifas, que son la misma escrita de dos formas; 54 de los 76 responsables tienen una sola tarifa y 22 varias; la columna «TIPO DE MERCANCIA» trae la modalidad en 12 filas, el tipo de vehículo en 8 (3 responsables), varios tipos en una celda en 19 y «Varios» o vacío en 10; 8 filas sin responsable traen importador y se facturan a él; en 123 filas la razón social en factura es el importador y en 91 es otra. La pestaña «EXPO» trae 45 filas (intermediario, exportador y razón social en factura). En el legacy, 1.023 de 1.056 clientes facturan cada 15 días (24 cada 30, 6 cada 360 y 3 cada 180). El bloque «TARIFAS 2026» de la pestaña «Bascula» solo trae el almacenamiento de importaciones.

| # | Decisión | Fuente |
| --- | --- | --- |
| D39 | **La relación y el «Facturar a» por excepción valen para el importador o el exportador.** El tercero documental del depósito es el importador en importación y el exportador en exportación; la inspección no tiene (sin sugerencia, y su factura va al «Facturar a» general). **Backend:** `CustomerImporter` (D25) acepta un tercero con el rol Importador o Exportador, y se suma sola también al guardar una exportación con cliente y exportador; `BillToLookup.DepositImporterIdAsync` (`B/Wms.Application/Billing/Common/Services/BillToLookup.cs:35-41`) devuelve el importador del depósito o, si no tiene, el exportador, y `BillToCandidates` (`B/Wms.Application/Billing/Common/Services/BillToCandidates.cs:36-41`) lee igual; la excepción de «Facturar a» acepta los dos roles en `UpsertBillingConfigurationHandler` (`B/Wms.Application/Billing/Commands/UpsertBillingConfiguration/UpsertBillingConfigurationHandler.cs:46`, `:70-71`) y en la hoja «Facturar a» de la plantilla (`B/Wms.Application/Agreements/Import/AgreementImportService.cs:287`, `:432`), igual que la hoja «Importadores» (D29). El mensaje «El tercero {nombre} no tiene el rol Importador.» pasa a «El tercero {nombre} no tiene el rol Importador ni Exportador.» en C-F07-03, C-F07A-11 y la plantilla (`AgreementImportRules.cs:358`). **Contrato:** en C-F07A-07, `importerId` recibe el importador o el exportador del depósito y `businessRolCode` acepta varios códigos separados por coma. **Pantallas:** en el detalle de CE, el selector «Cliente» envía el exportador en una exportación (D33); en P-FAC-11, la sección de D36 se llama «Importadores y exportadores», y su selector y el de las excepciones buscan los dos roles (`F/features/rates/composables/catalog.queries.ts:36`) con el rótulo «Importador o exportador»; en la vista de D34 la columna se rotula «Importador / exportador». Los nombres técnicos no cambian (`customer_importers`, `importerId`, `importer`, hoja «Importadores») | Análisis final: la pestaña «EXPO» no estaba en el plan; `BillToLookup.cs:35-41` solo lee el rol Importador |
| D40 | **La tarifa que cambia con el tipo de vehículo se carga con dos tipos de mercancía.** Las 8 filas que dicen «… TRACTOMULA» y «… SENCILLO» salen como dos tipos («{mercancía} · tractomula» y «{mercancía} · sencillo»), cada uno con su tarifa. No hay dimensión de tipo de vehículo en el almacenamiento. CE elige el tipo según el camión; un depósito con camiones de los dos tipos se ajusta en Borrador (D3) | Análisis final |
| D41 | **Un cliente puede ser su propio importador.** `CustomerImporter` acepta el par con el mismo tercero como cliente e importador (o exportador), si tiene los dos roles. En T-1 bis, una fila sin responsable y con importador sale con cliente = importador: el tercero suma el rol Cliente (D18) y el par va a «Importadores» | Análisis final: 8 filas sin responsable |
| D42 | **El tipo va antes que el perecedero en la escalera (precisa D23).** `RuleSpecificity.Select` recorre primero las tarifas del tipo del depósito (tipo + modalidad y tipo con modalidad «Todas») y después las de tipo «Todos» (con modalidad y con modalidad «Todas»); dentro de cada grupo conserva las dos pasadas de perecedero (exacta y luego «Todos»). Así, la tarifa de un tipo perecedero con «Perecedero» vacío le gana a la general «Perecedero: Sí» del mismo cliente o de la base. Es un cálculo de la escalera: nada se copia a la tarifa, y cambiar «Perecedero» en el tipo no deja tarifas huérfanas. Sin tipo en el contexto (báscula, guía, montacargas) la escalera queda como hoy | Análisis final; `B/Wms.Application/Billing/Services/RuleSpecificity.cs:38-73` |
| D43 | **El ciclo del responsable sale del legacy, y sin dato es 15.** En T-1 bis, el ciclo de cada responsable es el del legacy (`dias_facturacion`) de sus importadores; si no coinciden, el más repetido, con la fila marcada; si ninguno existe en el legacy, 15 días, marcado. Los días de pago van en 0, marcados. Reemplaza el «30 y 0» de §14.1 paso 5. El ciclo por omisión del sistema también pasa a 15 (D48) | Análisis final: 1.023 de 1.056 clientes del legacy facturan cada 15 días |
| D44 | **La tarifa más repetida del responsable es su tarifa general.** En T-1 bis, el responsable con una sola tarifa la lleva con tipo «Todos»; el que tiene varias lleva la más repetida como general y las demás por tipo (hasta 38 filas); con empate ninguna es general, todas van por tipo y la fila se marca. Solo se crean los tipos que llevan tarifa propia | Análisis final |
| D45 | **Cómo se lee «TIPO DE MERCANCIA» en T-1 bis.** Un texto de modalidad («EXPORTACION», «INSPECCION», «IMPORTACIONES») va a la columna «Modalidad» y no crea un tipo; «EXPORTACION / INSPECCION» son dos filas, una por modalidad; si además trae una mercancía, manda la modalidad. Varios tipos en una celda («A / B») son una fila por tipo con la misma tarifa. «VARIOS» y vacío son «Todos». «TANQUEROS» es un tipo. El tipo de vehículo sigue D40 y «PERECEDEROS», D15 | Análisis final |
| D46 | **La hoja «Tarifas base» carga también el IVA del servicio (precisa D30).** Columna nueva «IVA del servicio (%) (vacío = no cambia)» `vatPercent`, después de «Precio». Si viene, fija el IVA del servicio (`Service.VatPercent`, la regla de C-F07-09) antes de calcular los netos de todo el archivo; vale en cualquier clase de fila; dos filas del mismo servicio con IVA distinto son error en la segunda. La plantilla vacía trae el IVA vigente en cada fila, para que reimportarla dé «Sin cambios». Hoy la semilla deja Papelería y Guía de salida en 0 % (`P07/` D19) y el Excel las trae «Incluido IVA»: llevan IVA del 19 % (P1 de §1.10) y la carga inicial lo fija con esta columna | Análisis final; `B/Wms.Infrastructure/Persistence/SeedDataExtensions.cs:600-601` |
| D47 | **En el despliegue final, el cliente y el tipo se asignan antes de abrir la facturación de los migrados.** Orden del paso 4 de `PM/` §7.3: plantilla de terceros, plantilla de acuerdos, asignación del cliente responsable y del tipo a los depósitos migrados activos y, al final, la apertura de su facturación (C-F6-04, `OpenMigratedBillingCommand`). Así la factura nace con el acuerdo del responsable. Asignarlos después también funciona (`DEC-056` deja pasar la factura en Borrador), pero recalcula cada depósito *Antes de la plantilla de acuerdos se crean en pantalla los modelos de las fórmulas poco usadas (plan de modelos, §7).* | Análisis final; `B/Wms.Application/Administration/LegacyImport/Commands/OpenMigratedBilling/OpenMigratedBillingCommand.cs:28-32` |
| D48 | **El ciclo por omisión pasa de 30 a 15 días (cambia `P07/` D14 en ese punto).** `BillingCycleCatalog.DefaultCycle` (`B/Wms.Application/Billing/Common/Services/BillingCycleCatalog.cs:26`) pasa de `Days30` a `Days15`: un cliente sin configuración de facturación abre sus períodos de 15 días (`StorageBillingService.cs:447`, `:604`; `BillingService.cs:87`; `StoragePeriodCalculator.cs:62`). El agente confirma los usos con `git grep DefaultCycle` y ajusta los comentarios y las pruebas que suponen 30. Un período ya abierto conserva su fin; los siguientes cuentan 15. Los días de pago por omisión (30, `ApproveInvoiceHandler.cs:32`) no cambian. Si P-FAC-11 propone un ciclo al crear la configuración, propone «Quincenal (15)» | Usuario, a P4: «Pasa a 15 días (Recomendada)» |
| D49 | **Las tarifas base 2026 salen del bloque «TARIFAS 2026» y del tarifario `D/levantamiento_staging/NUEVAS TARIFAS 2026.xlsx`** (precisa D9 y D17). Se lee su Hoja1, columna «REDONDEADO 2026», con valores que ya incluyen el IVA del 19 %; las hojas 2 y 3 son escenarios anteriores y no se leen. La hoja «Tarifas base» de T-1 bis lleva: (1) Báscula, Guía de salida y Papelería, con «IVA incluido: Sí» e «IVA del servicio (%)» 19 (D46); (2) Montacargas por tipo de vehículo; (3) Almacenamiento con modalidad Importación: % del valor CPI con la mínima de importación y papelería; (4) Almacenamiento con modalidad Exportación y con modalidad Inspección: por vehículo, IVA incluido y sin papelería (la línea de exportación del tarifario, que en 2025 era la tarifa por vehículo «todo incluido»); la de Inspección va marcada para que Facturación la confirme, porque el tarifario solo nombra la exportación; (5) Almacenamiento con «Perecedero: Sí», tipo «Todos» y modalidad Importación: por tonelada con la mínima de perecederos y papelería; (6) Almacenamiento con el tipo «Granos» y modalidad Importación: por kilo, sin mínimo, con papelería; (7) Almacenamiento con el tipo «Tanqueros» y modalidad Importación: por tanquero (unidad de carga), con papelería. Las bases de (5) a (7) van con modalidad Importación para que una exportación cobre siempre por vehículo. «Granos» y «Tanqueros» son tipos del catálogo: T-1 bis agrupa bajo ellos las mercancías que la hoja 2026 cobra por kilo y por tanquero, y deja la agrupación para que Facturación la revise (R2). Las demás líneas del tarifario son tarifas de clientes: T-1 bis solo las usa para verificar los valores de la hoja 2026 y lista las diferencias en el informe | Usuario, a P1: «Si el precio dice (Incluido IVA), el valor ya incluye el impuesto IVA de 19%»; a P2: «En este excel se complementa las tarifas»; a P3: «Si, revisa este excel» |
| D50 | **Las hojas 2025 y anteriores solo sirven para proponer el cliente de un depósito activo.** Las tarifas, los acuerdos y los «Facturar a» salen solo de la hoja 2026 (D9): las tarifas de 2025 y anteriores están desactualizadas y no se cargan. Cuando el importador de un depósito migrado activo no está en la hoja 2026, T-1 bis busca su responsable en la hoja 2025 y, si no está, en la 2023-2024 y en la 2022, y lo deja en la lista como «propuesto de {año}», para que Facturación lo confirme. Ese responsable entra a la plantilla de terceros como Cliente, a «Clientes» con su ciclo (D43) y a «Importadores» con su par, todo marcado, y sin filas en «Tarifas»: cobra con la tarifa base hasta que tenga acuerdo. Un depósito cuyo importador no está en ninguna hoja queda «sin propuesta». **Cifras de un cruce aproximado por nombre:** de 128 depósitos del legacy con saldo, el importador de 56 está en la hoja 2026, el de 12 solo en la 2025, el de 3 solo en las de 2022 a 2024 y el de 57 en ninguna; 44 importadores y 24 responsables de la hoja 2025 no están en la 2026 | Usuario, a «¿se está teniendo en cuenta clientes y tarifas del 2025 o anteriores?»: «Sí, agrégalo» |
| D51 | **Un valor de la hoja 2026 que el tarifario trae con IVA se lee con IVA incluido, aunque el texto no lo diga.** Hallazgo de T-1 bis: en unas 47 filas de la hoja 2026 (perecederos por tonelada, granos por kilo, enlatados por caja y algunas tarifas por vehículo y por tanquero), el texto no dice «IVA incluido» y el borrador leía el valor como neto, pero el tarifario (D49) trae ese mismo valor como total con IVA: cargarlas así cobraría un 19 % de más. En el borrador, una tarifa de cliente cuyo valor coincide con el «REDONDEADO 2026» de una línea del tarifario va con «IVA incluido: Sí» y marcada «IVA incluido según el tarifario: confirmar». Si la fórmula mezcla ese valor con un porcentaje que el texto trae «+ IVA» (como «Descargada o sobre vehículo»), el valor se pasa a neto (÷ 1,19, a 2 decimales) y la tarifa sigue con «IVA incluido: No», marcada. Un valor que no está en el tarifario se lee como dice su texto. El mínimo y la papelería no cambian | Usuario, a la revisión de T-1 bis: «Sí, corrígelo» |

### 1.10 Preguntas del análisis final y sus respuestas

Respondidas por el usuario el 2026-11-29. No queda ninguna abierta.

| # | Pregunta | Respuesta | Queda en |
| --- | --- | --- | --- |
| P1 | ¿Papelería y Guía de salida llevan IVA del 19 %? | Sí: un precio «Incluido IVA» ya trae el 19 % | D46, D49 |
| P2 | ¿Cuál es la tarifa base 2026 del almacenamiento de exportaciones e inspecciones? | La del tarifario `NUEVAS TARIFAS 2026.xlsx` | D49 |
| P3 | ¿Granos, tanqueros y perecederos siguen con tarifa base en 2026? | Sí, con los valores del tarifario | D49 |
| P4 | ¿El ciclo por omisión del sistema pasa de 30 a 15 días? | Sí | D48 |

**Queda por confirmar con Facturación** (en el borrador de T-1 bis, marcado): que la inspección use la base por vehículo de la exportación (D49) y la agrupación de mercancías bajo «Granos» y «Tanqueros».

**Pendientes ya conocidos que siguen abiertos** (los decide Facturación con el informe de T-1 bis): los 9 textos de tarifa sin fórmula (11 filas); los porcentajes de las retenciones; los números de documento de los responsables, de los importadores que no existen en el legacy y de las razones sociales en factura; las 9 filas que piden facturar a la salida, de inmediato o en una sola factura (no hay ciclo «bajo demanda», `P07/` D14); el «+ báscula» en $0, que aplica cuando Báscula elige al responsable como tercero que paga. Las 52 filas que piden mostrar el importador en la factura se verifican en F08.

---

## 2. Contrato (parte 0)

### 2.0 Convenciones

Rigen `P07/` §2.0 y C-F01-00: base `/api/v1`, camelCase, enums como texto, `DateOnly` como `yyyy-MM-dd`, `{ data, pagination }`, `pageSize` de 1 a 50 con `all=true`, orden con `sortField` y `sortOrder`, filtros por columna (texto: contiene, sin mayúsculas ni tildes; enums separados por coma), errores *ProblemDetails* con `description` y `errors[]`.

### 2.1 Índice

| ID | Endpoint | Cambio | Política | Consume | Fase |
| --- | --- | --- | --- | --- | --- |
| **A · Tipos de mercancía** |  |  |  |  |  |
| C-F07A-01 | `GET administration/merchandise-types` | nuevo | autenticado | Catálogo, selectores | BE-1 |
| C-F07A-02 | `POST administration/merchandise-types` | nuevo | `ConfigurationAccess` | Catálogo, alta rápida | BE-1 |
| C-F07A-03 | `PATCH administration/merchandise-types/{id}` | nuevo | `ConfigurationAccess` | Catálogo | BE-1 |
| C-F07A-04 | `DELETE administration/merchandise-types/{id}` | nuevo | `ConfigurationAccess` | Catálogo | BE-1 |
| **B · Depósito y selector de cliente** |  |  |  |  |  |
| C-F07A-05 | `PUT foreign-trade/warehouse-storages/{id}/main-data` | modificado (sobre C-F05-10): `merchandiseTypeId`; regla (D27, D25) | `ForeignTradeAccess` | Detalle de CE | BE-2 |
| C-F07A-06 | `GET foreign-trade/{imports\|exports\|inspections}/{id}` (detalle) | modificado (sobre C-F05-05 a C-F05-07): `merchandiseType` | `ForeignTradeAccess` | Detalle de CE | BE-2 |
| C-F07A-07 | `GET stakeholder` | modificado (sobre C-F01-25): `importerId` y `worksWithImporter`; `businessRolCode` con varios códigos (D39) | `ActiveUser` | Selectores de cliente; selector «Importador o exportador» | BE-2 |
| **C · Facturación** |  |  |  |  |  |
| C-F07A-08 | `GET billing/deposits` | nuevo | `BillingAccess` | Depósitos | BE-2 |
| C-F07A-09 | `PATCH billing/deposits/{warehouseStorageId}/classification` | nuevo | `BillingAccess` | Modal «Asignar cliente y tipo» | BE-2 |
| C-F07A-10 | `GET billing/configurations/{customerId}/importers` | nuevo | `BillingAccess` | P-FAC-11 | BE-2 |
| C-F07A-11 | `POST billing/configurations/{customerId}/importers` | nuevo | `BillingAccess` | P-FAC-11 | BE-2 |
| C-F07A-12 | `DELETE billing/configurations/{customerId}/importers/{importerId}` | nuevo | `BillingAccess` | P-FAC-11 | BE-2 |
| **D · Tarifas** |  |  |  |  |  |
| C-F07A-13 | `GET`, `POST` y `PUT rates/agreements/{customerId}/tariffs…` | modificado (sobre C-F07-15 a C-F07-17): tipo en lugar de producto | `BillingAccess` | P-FAC-12, P-FAC-13 | BE-1 |
| C-F07A-14 | `GET`, `POST` y `PUT service/{id}/pricing-rules…` | modificado (sobre C-F07-43 a C-F07-45): tipo en lugar de producto | las de hoy | Tarifas de servicios | BE-1 |
| C-F07A-15 | `POST billing/preview` | modificado: `merchandiseTypeId` en lugar de `productId` (`billing/formula-preview`, C-F07-32, no cambia) | `ActiveUser` | Ninguna pantalla hoy | BE-1 |
| C-F07A-16 | `GET rates/agreements/template` | modificado (sobre C-F07-37): tipo (BE-1); «Importadores» y «Tarifas base» (BE-3) | `BillingAccess` | Acuerdos, P-FAC-14 | BE-1, BE-3 |
| C-F07A-17 | `POST rates/agreements/import/preview` | modificado (sobre C-F07-38) | `BillingAccess` | P-FAC-14 | BE-1, BE-3 |
| C-F07A-18 | `POST rates/agreements/import` | modificado (sobre C-F07-39) | `BillingAccess` | P-FAC-14 | BE-1, BE-3 |
| **E · Terceros** |  |  |  |  |  |
| C-F07A-19 | `GET stakeholder/import/template` | nuevo | `StakeholderConfigurationAccess` | Importar terceros | BE-3 |
| C-F07A-20 | `POST stakeholder/import/preview` | nuevo | `StakeholderConfigurationAccess` | Importar terceros | BE-3 |
| C-F07A-21 | `POST stakeholder/import` | nuevo | `StakeholderConfigurationAccess` | Importar terceros | BE-3 |

### 2.2 Fichas

#### Grupo A — Tipos de mercancía (BE-1)

##### C-F07A-01 · `GET administration/merchandise-types` (nuevo)
- **Política:** autenticado. **Petición:** `isActive` (booleano, opcional), `search` (texto, opcional: contiene en el nombre, sin mayúsculas ni tildes). **Qué hace:** la lista completa, ordenada por nombre (como C-F01-33; sin paginación).
- **Respuesta 200:** `dataSchema(z.array(merchandiseTypeSchema))`: `[{ "id", "name": "Granos", "isPerishable": false, "isActive": true, "inUse": true, "createdAt", "updatedAt": null }]` (`inUse`: algún depósito o tarifa lo usa).

##### C-F07A-02 · `POST administration/merchandise-types` (nuevo)
- **Política:** `ConfigurationAccess`. **Petición:** `name` (2 a 100), `isPerishable` (booleano). **Respuesta 201:** `dataSchema(merchandiseTypeSchema)`.
- **Errores:** 400 «El nombre es requerido.», «El nombre debe tener entre 2 y 100 caracteres.»; 409 «Ya existe el tipo de mercancía «{nombre}».» (comparación normalizada, D19).

##### C-F07A-03 · `PATCH administration/merchandise-types/{id}` (nuevo)
- **Política:** `ConfigurationAccess`. **Petición:** `name`, `isPerishable`, `isActive` (todos obligatorios). **Respuesta 200:** `dataSchema(merchandiseTypeSchema)`. Cambiar `isPerishable` no recalcula facturas: rige desde el siguiente cálculo.
- **Errores:** los de C-F07A-02; 404 «No existe el tipo de mercancía {id}.».

##### C-F07A-04 · `DELETE administration/merchandise-types/{id}` (nuevo)
- **Política:** `ConfigurationAccess`. **Respuesta 200:** sin datos. **Errores:** 404 como C-F07A-03; 409 «El tipo de mercancía «{nombre}» está en uso: desactívelo en lugar de eliminarlo.».

#### Grupo B — Depósito y selector de cliente (BE-2)

##### C-F07A-05 · `PUT foreign-trade/warehouse-storages/{id}/main-data` (modificado sobre C-F05-10)
- **Qué cambia:** la petición (`depositMainDataSchema`, `P05/` §2.2) suma `merchandiseTypeId` (guid o nulo, opcional: tipo activo; nulo lo quita). El cliente y el tipo se aplican con `DepositClassificationService` (D27); el tipo cuenta para el recálculo (D20) y el par cliente–importador se suma (D25). La respuesta no cambia (`billingRecalculated`, `billingPeriodOpened`, `warnings`).
- **Errores nuevos:** 404 «No existe el tipo de mercancía {id}.»; 400 «El tipo de mercancía «{nombre}» está inactivo.» (si se asigna uno inactivo que el depósito no tenía).

##### C-F07A-06 · Detalle del depósito (modificado sobre C-F05-05 a C-F05-07)
- **Qué cambia:** `depositDetailSchema` (`F/features/foreign-trade/contracts/deposit.ts:122-135`) suma `merchandiseType: { id, name, isPerishable } | null`.

##### C-F07A-07 · `GET stakeholder` (modificado sobre C-F01-25)
- **Qué cambia:** `importerId` (guid, opcional). Con él, los terceros relacionados con ese importador (D25) van primero, y cada fila trae `worksWithImporter` (booleano). Sin él, el campo no viaja y el orden es el de hoy. `importerId` recibe el importador del depósito o, en una exportación, su exportador (D39). `businessRolCode` acepta varios códigos separados por coma (`IMPORTER,EXPORTER`): trae los terceros con cualquiera de ellos; con un solo código responde como hoy. Los demás filtros y la paginación no cambian.
- **Errores:** 400 «El importador {id} no es válido.» si no es un guid.

#### Grupo C — Facturación (BE-2)

##### C-F07A-08 · `GET billing/deposits` (nuevo)
- **Política:** `BillingAccess`. **Qué hace:** los depósitos en Borrador y Confirmado (importación, exportación e inspección). `importer` trae el importador o, en una exportación, el exportador (D39); el filtro `importer` busca en los dos.
- **Filtros:** `missing` (`Customer` · `MerchandiseType`), `warehouseStorageNumber`, `modality` (`Import,Export,Inspection`), `entryDateFrom` y `entryDateTo`, `document` (tipo o número), `importer` (nombre o NIT), `customer` (nombre o NIT), `merchandiseType` (nombre), `status` (`Draft,Confirmed`). **Orden:** `entryDate` (por defecto, desc), `warehouseStorageNumber`, `cargoValue`. **Paginación:** C-F01-00.
- **Respuesta 200:** `pagedSchema(billingDepositSchema)`:

```jsonc
{ "data": [{
  "warehouseStorageId": "…", "warehouseStorageNumber": "2026BA00012", "modality": "Import",
  "status": "Confirmed", "entryDate": "2026-11-20T14:05:00-05:00",
  "documentTypeName": "Carta porte", "documentNumber": "CP-1001",
  "importer": { "id": "…", "name": "Importador A", "idNumber": "900000010" },
  "customer": null,
  "merchandiseType": { "id": "…", "name": "Granos", "isPerishable": false },
  "products": ["Maíz amarillo"], "cargoValue": 120000000, "currency": "COP"
}], "pagination": { … } }
```

- **Errores:** los de C-F01-00.

##### C-F07A-09 · `PATCH billing/deposits/{warehouseStorageId}/classification` (nuevo)
- **Política:** `BillingAccess`. **Petición:** `customerId` (guid o nulo) y `merchandiseTypeId` (guid o nulo), los dos obligatorios en el cuerpo (nulo quita). **Qué hace:** D27, en una transacción, y después del commit el recálculo o la apertura del primer período, como C-F05-10.
- **Respuesta 200:** `dataSchema(depositEditResultSchema)` (la de C-F05-10: `warehouseStorageId`, `status`, `billingRecalculated`, `billingPeriodOpened`, `warnings`).
- **Errores:** 404 «El depósito no existe.»; 409 «El depósito {N} está {estado}: ya no se edita.» (`P05/` D18); los de cliente de hoy (`DepositMainDataRules`: rol Cliente, «con período abierto no se deja vacío», `DEC-056`); los de tipo de C-F07A-05.

##### C-F07A-10 · `GET billing/configurations/{customerId}/importers` (nuevo)
- **Política:** `BillingAccess`. **Respuesta 200:** `dataSchema(z.array(customerImporterSchema))`: `[{ "importer": { "id", "name", "idNumber" }, "source": "Deposit", "createdAt" }]`, ordenada por nombre. **Errores:** 404 «No existe el cliente {id}.».

##### C-F07A-11 · `POST billing/configurations/{customerId}/importers` (nuevo)
- **Política:** `BillingAccess`. **Petición:** `importerId`. **Respuesta 201:** `dataSchema(customerImporterSchema)` con `source: "Manual"`.
- **Errores:** 404 «No existe el cliente {id}.», «No existe el importador {id}.»; 400 «El tercero {nombre} no tiene el rol Cliente.», «El tercero {nombre} no tiene el rol Importador ni Exportador.» (D39); 409 «El importador ya está en la lista del cliente.». El mismo tercero como cliente e importador se acepta si tiene los dos roles (D41).

##### C-F07A-12 · `DELETE billing/configurations/{customerId}/importers/{importerId}` (nuevo)
- **Política:** `BillingAccess`. **Respuesta 200:** sin datos. **Errores:** 404 «El importador no está en la lista del cliente.».

#### Grupo D — Tarifas (BE-1; las hojas nuevas, BE-3)

##### C-F07A-13 · Tarifas del acuerdo (modificado sobre C-F07-15 a C-F07-17)
- **Qué cambia:** en la respuesta, `product` pasa a `merchandiseType: { id, name, isPerishable } | null`; en la petición de C-F07-16, `productId` pasa a `merchandiseTypeId`; en el filtro, `productName` pasa a `merchandiseTypeName`, y en el orden, `productName` a `merchandiseTypeName`. Errores: «No existe el producto {id}.» pasa a «No existe el tipo de mercancía {id}.»; se suma 400 «El tipo de mercancía «{nombre}» está inactivo.»; el 409 de C-F07-16 dice «Ya hay una tarifa de {servicio} con ese tipo de mercancía, modalidad y perecedero desde el {dd/mm/aaaa}.».

##### C-F07A-14 · Tarifas base por fórmula (modificado sobre C-F07-43 a C-F07-45)
- **Qué cambia:** igual que C-F07A-13 en `ServicePricingRuleDto` y `ServicePricingRuleRequest` (`B/Wms.Application/Services/Common/Dtos/`): `productId` y `productName` pasan a `merchandiseTypeId` y `merchandiseType`.

##### C-F07A-15 · `POST billing/preview` (modificado; corregido al revisar BE-1: `billing/formula-preview`, C-F07-32, no lleva producto ni tipo y no cambia)
- **Qué cambia:** `productId` pasa a `merchandiseTypeId`. El resto de la petición y la respuesta no cambian.

##### C-F07A-16 · `GET rates/agreements/template` (modificado sobre C-F07-37)
- **Qué cambia:** «Tarifas» con «Tipo de mercancía (vacío = todos)» `merchandiseType` en lugar de `product` (BE-1); hojas nuevas «Importadores» y «Tarifas base» con las columnas de D29 y D30, incluida «IVA del servicio (%)» (D46) (BE-3); «Catálogos» suma los tipos de mercancía (con «Perecedero») y los tipos de vehículo del montacargas (BE-3). Contenido de cada descarga según D29.
- *Las hojas «Tarifas» y «Tarifas base» cambiaron con los modelos de tarifa (`DEC-086`; plan de modelos, D12, D19 y §2.4).*

##### C-F07A-17 · `POST rates/agreements/import/preview` (modificado sobre C-F07-38)
- **Qué cambia:** `sheets` suma `importers` y `baseTariffs` (BE-3); `rows[].sheet` acepta `Importers` y `BaseTariffs`; `rows[].product` pasa a `merchandiseType` (texto o nulo); se suma `rows[].createsMerchandiseType` (nombre del tipo que crea la fila, o nulo). Las filas de «Importadores» y «Tarifas base» usan los `outcome` de hoy (`New`, `NewScheduled`, `Replaces`, `Updates`, `Unchanged`, `Error`).
- **Mensajes por fila nuevos:** «Nueva; crea el tipo «{nombre}»» (y «Nueva, programada; crea el tipo…»); «El tipo de mercancía «{texto}» está inactivo.»; «El tipo «{nombre}» no es perecedero: quite «Perecedero» o márquelo en Configuración.»; «El tipo «{nombre}» es perecedero: deje «Perecedero» en Sí o vacío.»; en «Importadores», «Falta «NIT del importador».» y «Fila repetida: la fila {n} ya trae ese importador para ese cliente.»; en «Tarifas base», «El tipo de vehículo «{texto}» no existe.», «El tipo de vehículo solo aplica a Montacargas.», «Falta el precio.», «El precio debe ser mayor o igual a 0.», «Falta «Vigente desde».» (solo precios base), «El tipo de mercancía, la modalidad y el perecedero solo aplican con fórmula.», «Fila repetida: la fila {n} ya trae esa tarifa base.», «El IVA debe estar entre 0 y 100 %.», «La fila {n} ya trae otro IVA para {servicio}.» (D46); en «Importadores» y «Facturar a», «El tercero {nit} no tiene el rol Importador ni Exportador.» (D39). Una fila de «Tarifas base» que solo cambia el IVA del servicio es `Updates` con el mensaje «Actualiza el IVA de {servicio} a {n} %». Salen «El producto «{texto}» no existe.» y «El producto «{texto}» es ambiguo: use el SKU.».
- *Las hojas «Tarifas» y «Tarifas base» cambiaron con los modelos de tarifa (`DEC-086`; plan de modelos, D12, D19 y §2.4).*

##### C-F07A-18 · `POST rates/agreements/import` (modificado sobre C-F07-39)
- **Qué cambia:** `applied` suma `importers`, `baseTariffs`, `merchandiseTypesCreated` y `servicesVatUpdated` (D46). Orden de aplicación de D29.
- *Las hojas «Tarifas» y «Tarifas base» cambiaron con los modelos de tarifa (`DEC-086`; plan de modelos, D12, D19 y §2.4).*

#### Grupo E — Terceros (BE-3)

##### C-F07A-19 · `GET stakeholder/import/template` (nuevo)
- **Política:** `StakeholderConfigurationAccess`. **Respuesta 200:** el archivo, con `Content-Disposition: attachment; filename="plantilla-terceros.xlsx"`. Columnas en D31. **Zod:** no aplica (la fuente devuelve un `Blob`).

##### C-F07A-20 · `POST stakeholder/import/preview` (nuevo)
- **Política:** `StakeholderConfigurationAccess`. **Petición:** `multipart/form-data` con `file`. **Qué hace:** lee y valida sin guardar (D31).
- **Respuesta 200:** `dataSchema(stakeholderImportResultSchema)`:

```jsonc
{ "data": {
  "fileName": "terceros.xlsx", "rowCount": 3,
  "rows": [
    { "row": 3, "name": "Cliente Nuevo", "idType": "Cc", "idNumber": "1000000001", "roles": ["CUSTOMER"],
      "outcome": "New", "message": "Nuevo" },
    { "row": 4, "name": "Importador A", "idType": "Nit", "idNumber": "900000010", "roles": ["IMPORTER", "CUSTOMER"],
      "outcome": "AddsRoles", "message": "Suma Cliente" },
    { "row": 5, "name": "Sin documento", "idType": "Nit", "idNumber": null, "roles": ["CUSTOMER"],
      "outcome": "Error", "message": "Falta «Número de documento»." }
  ],
  "validCount": 2, "errorCount": 1, "unchangedCount": 0, "applied": null
} }
```

- **Errores (400):** los de archivo de C-F07-38 («Adjunte el archivo de la plantilla (.xlsx).», «El archivo debe ser .xlsx.», «El archivo supera 5 MB.», «Falta la hoja «Terceros».», «La hoja «Terceros» no tiene la columna «{clave}».», «La plantilla tiene más de 2.000 filas: divídala en varios archivos.»).
- **Mensajes por fila (`Error`):** «Falta «Nombre o razón social».»; «El nombre debe tener mínimo 3 caracteres.»; «El tipo de documento «{texto}» no existe: use NIT, RUT, CC, Pasaporte o RUC.»; «Falta «Número de documento».»; «Marque al menos un rol.»; «{columna} debe ser Sí o No.»; «Fila repetida: la fila {n} ya trae ese número de documento.». Mensajes de éxito: «Nuevo», «Suma {roles}» (rótulos separados por coma), «Sin cambios», y en las dos últimas « · en el sistema: {nombre}» si el nombre es distinto.

##### C-F07A-21 · `POST stakeholder/import` (nuevo)
- **Política:** `StakeholderConfigurationAccess`. **Petición:** la de C-F07A-20. **Qué hace:** vuelve a leer y validar y aplica las filas válidas en una transacción. **Respuesta 200:** la de C-F07A-20 con `"applied": { "created": 1, "rolesAdded": 1 }`. **Errores:** los de C-F07A-20; 409 «Otra persona cambió los terceros mientras importaba: vuelva a cargar la vista previa.» si la transacción falla por una carrera, sin guardar nada.

### 2.3 Esquemas Zod y tipos

```ts
// F/features/administration/contracts/merchandise-type.ts (C-F07A-01 a C-F07A-04)
import { z } from "zod";
import { dataSchema, dateTimeSchema, guidSchema } from "~/shared/contracts/api";

export const merchandiseTypeSchema = z.object({
  id: guidSchema,
  name: z.string(),
  isPerishable: z.boolean(),
  isActive: z.boolean(),
  inUse: z.boolean(),
  createdAt: dateTimeSchema,
  updatedAt: dateTimeSchema.nullable(),
});
export const merchandiseTypeRefSchema = merchandiseTypeSchema.pick({ id: true, name: true, isPerishable: true });
export const merchandiseTypeCreateSchema = z.object({
  name: z.string().trim().min(2, "El nombre debe tener entre 2 y 100 caracteres.").max(100, "El nombre debe tener entre 2 y 100 caracteres."),
  isPerishable: z.boolean(),
});
export const merchandiseTypeUpdateSchema = merchandiseTypeCreateSchema.extend({ isActive: z.boolean() });
export const merchandiseTypeListResponseSchema = dataSchema(z.array(merchandiseTypeSchema));
export type MerchandiseType = z.infer<typeof merchandiseTypeSchema>;
export type MerchandiseTypeRef = z.infer<typeof merchandiseTypeRefSchema>;

// F/features/foreign-trade/contracts/deposit-edit.ts (C-F07A-05): depositMainDataSchema suma
//   merchandiseTypeId: guidSchema.nullable(),
// F/features/foreign-trade/contracts/deposit.ts (C-F07A-06): depositDetailSchema suma
//   merchandiseType: merchandiseTypeRefSchema.nullable(),

// F/features/stakeholders/contracts/stakeholder.ts (C-F07A-07): stakeholderSchema suma
//   worksWithImporter: z.boolean().optional(),

// F/features/billing/contracts/billing-deposit.ts (C-F07A-08, C-F07A-09)
import { dateTimeSchema, listQueryBaseSchema, pagedSchema } from "~/shared/contracts/api";
export const billingDepositPartySchema = z.object({ id: guidSchema, name: z.string(), idNumber: z.string() });
export const billingDepositSchema = z.object({
  warehouseStorageId: guidSchema,
  warehouseStorageNumber: z.string(),
  modality: z.enum(["Import", "Export", "Inspection"]),
  status: z.enum(["Draft", "Confirmed"]),
  entryDate: dateTimeSchema.nullable(),
  documentTypeName: z.string().nullable(),
  documentNumber: z.string().nullable(),
  importer: billingDepositPartySchema.nullable(),
  customer: billingDepositPartySchema.nullable(),
  merchandiseType: merchandiseTypeRefSchema.nullable(),
  products: z.array(z.string()),
  cargoValue: z.number().nullable(),
  currency: z.enum(["COP", "USD"]).nullable(),
});
export const billingDepositListQuerySchema = listQueryBaseSchema.extend({
  sortField: z.enum(["entryDate", "warehouseStorageNumber", "cargoValue"]).optional(),
  missing: z.enum(["Customer", "MerchandiseType"]).optional(),
  warehouseStorageNumber: z.string().optional(),
  modality: z.string().optional(), // coma
  entryDateFrom: z.string().optional(),
  entryDateTo: z.string().optional(),
  document: z.string().optional(),
  importer: z.string().optional(),
  customer: z.string().optional(),
  merchandiseType: z.string().optional(),
  status: z.string().optional(), // coma
});
export const depositClassificationRequestSchema = z.object({
  customerId: guidSchema.nullable(),
  merchandiseTypeId: guidSchema.nullable(),
});
export const billingDepositPageSchema = pagedSchema(billingDepositSchema);
export type BillingDeposit = z.infer<typeof billingDepositSchema>;
// La respuesta de C-F07A-09 es depositEditResultSchema (F/features/foreign-trade/contracts/deposit-edit.ts).

// F/features/rates/contracts/customer-importer.ts (C-F07A-10 a C-F07A-12)
export const customerImporterSourceSchema = z.enum(["Manual", "Deposit", "Import"]);
export const customerImporterSchema = z.object({
  importer: z.object({ id: guidSchema, name: z.string(), idNumber: z.string() }),
  source: customerImporterSourceSchema,
  createdAt: dateTimeSchema,
});
export const customerImporterCreateSchema = z.object({ importerId: guidSchema });

// F/features/rates/contracts/agreement.ts (C-F07A-13): en agreementTariffSchema,
//   product → merchandiseType: merchandiseTypeRefSchema.nullable(),
// en agreementTariffCreateSchema, productId → merchandiseTypeId: guidSchema.nullable(),
// en agreementTariffListQuerySchema, productName → merchandiseTypeName (filtro y sortField).
// F/features/rates/contracts/service-rates.ts (C-F07A-14): lo mismo en la regla base.
// El simulador (F/features/rates/services/formula.http.ts, billing/formula-preview) no cambia: no lleva producto ni tipo.

// F/features/rates/contracts/agreement-import.ts (C-F07A-17, C-F07A-18): cambios
//   sheet: z.enum(["Clients", "BillTo", "Withholdings", "Tariffs", "Importers", "BaseTariffs"]),
//   product → merchandiseType: z.string().nullable(),
//   createsMerchandiseType: z.string().nullable(),
//   sheets: suma importers y baseTariffs (z.int().min(0));
//   applied: suma importers, baseTariffs, merchandiseTypesCreated y servicesVatUpdated (z.int().min(0)).

// F/features/stakeholders/contracts/stakeholder-import.ts (C-F07A-20, C-F07A-21)
export const stakeholderImportOutcomeSchema = z.enum(["New", "AddsRoles", "Unchanged", "Error"]);
export const stakeholderImportRowSchema = z.object({
  row: z.int().min(3),
  name: z.string().nullable(),
  idType: z.string().nullable(),
  idNumber: z.string().nullable(),
  roles: z.array(z.enum(["CUSTOMER", "IMPORTER", "EXPORTER", "CUSTOMS_AGENCY", "TRANSPORT_COMPANY"])),
  outcome: stakeholderImportOutcomeSchema,
  message: z.string(),
});
export const stakeholderImportResultSchema = z.object({
  fileName: z.string(),
  rowCount: z.int().min(0),
  rows: z.array(stakeholderImportRowSchema),
  validCount: z.int().min(0),
  errorCount: z.int().min(0),
  unchangedCount: z.int().min(0),
  applied: z.object({ created: z.int().min(0), rolesAdded: z.int().min(0) }).nullable(),
});
export type StakeholderImportResult = z.infer<typeof stakeholderImportResultSchema>;
```

### 2.4 Pantallas y sus endpoints

| Pantalla | Ruta | Endpoints | Fase FE | Integración |
| --- | --- | --- | --- | --- |
| Tipos de mercancía | `/admin/merchandise-types` | C-F07A-01 a C-F07A-04 | FE-1 | I (1) |
| Importar terceros | `/admin/stakeholders/import` (y el botón en `/admin/stakeholders`) | C-F07A-19 a C-F07A-21 | FE-1 | I (1) |
| Depósitos de Facturación | `/billing/deposits` | C-F07A-01, C-F07A-07 a C-F07A-09, C-F01-141 | FE-2 | I (1) |
| Configuración de facturación del cliente | `/billing/configurations/[customerId]` | C-F07A-10 a C-F07A-12 | FE-2 | I (1) |
| Acuerdo del cliente, «Agregar tarifa», Tarifas de servicios, Importar plantilla | `/rates/agreements/[customerId]`, `/rates/services`, `/rates/agreements/import` | C-F07A-13 a C-F07A-18 | FE-2 | I (1) |
| Detalle del depósito de CE (etapa «Datos principales») | `/foreign-trade/{imports\|exports\|inspections}/[id]` | C-F07A-01, C-F07A-05 a C-F07A-07 | — (integrada, D33) | I (1) |

---

## 3. Archivos que se tocan

### 3.1 Backend

| Fase | Archivos |
| --- | --- |
| BE-1 | Nuevos: `Wms.Domain/Entities/Administration/MerchandiseType.cs`, su configuración EF, `Wms.Application/Administration/MerchandiseTypes/` (consulta, tres comandos, validadores, DTO, `MerchandiseTypeNames` con la normalización), endpoints en `Wms.Api/Controllers/v1/AdministrationController.cs`. Cambian: `Wms.Domain/Entities/Warehouse/WarehouseStorage.cs` (`MerchandiseTypeId` y su método `SetMerchandiseType`), `Wms.Domain/Entities/Agreement/AgreementService.cs`, `AgreementTariffTimeline.cs` (`AgreementTariffScope`), `Wms.Domain/Entities/Service/ServicePricingRule.cs`, sus configuraciones EF, `Wms.Application/Agreements/` (comandos, `AgreementDtos.cs`, `AgreementTariffLoader.cs`, `AgreementTariffRules.cs`, consultas), `Wms.Application/Agreements/Import/` (columna de tipo, creación de tipos, mensajes), `Wms.Application/Services/` (las nueve rutas de reglas base de `git grep ProductId`), `Wms.Application/Billing/Services/IBillingResolver.cs`, `BillingResolver.cs`, `RuleSpecificity.cs`, `StorageBillingService.cs`, `Billing/Queries/CalculateBillingPreview/`, `ForeignTradeService.cs:40`, `ForkliftService.cs:86`, `Billing/Common/Services/BillingCycleCatalog.cs` (ciclo por omisión, D48), el rótulo de auditoría del tipo y la migración `MerchandiseTypeTariffs` |
| BE-2 | Nuevos: `Wms.Domain/Entities/Billing/CustomerImporter.cs` (o en `Stakeholder/`), su configuración EF, `Wms.Application/ForeignTrade/Common/Services/DepositClassificationService.cs`, `Wms.Application/Billing/Deposits/` (consulta y comando), `Wms.Application/Billing/CustomerImporters/`, `Wms.Api/Controllers/v1/BillingDepositsController.cs` y los tres endpoints de importadores en `BillingController`. Cambian: `UpdateDepositMainDataHandler.cs` (usa el servicio), `DepositMainDataRules.cs` y `DraftCorrectionBillingRules` (campo de tipo), los tres detalles de CE (`GetImportDepositDetailHandler`, `GetExportDepositDetailHandler`, `GetInspectionDepositDetailHandler`), `GetStakeholdersQuery.cs` y su handler (`importerId` y varios códigos de rol), `BillToLookup.cs`, `BillToCandidates.cs` y `UpsertBillingConfigurationHandler.cs` (importador o exportador, D39), el rótulo de auditoría de la relación y la migración `CustomerImporterLinks` |
| BE-3 | Nuevos: `Wms.Application/Stakeholders/Import/` (D31) y los tres endpoints en `StakeholderController`. Cambian: `Wms.Application/Agreements/Import/` (hojas «Importadores» y «Tarifas base», catálogos, orden de aplicación; los dos roles en «Importadores» y «Facturar a», D39; la columna «IVA del servicio (%)», D46) |

### 3.2 Frontend

| Fase | Archivos |
| --- | --- |
| FE-1 | Nuevos: `app/pages/admin/merchandise-types/index.vue`, `app/features/administration/contracts/merchandise-type.ts`, su fuente y `mocks/`, `MerchandiseTypeDialog.vue` (alta y edición, reusado por la alta rápida); `app/pages/admin/stakeholders/import.vue`, `app/features/stakeholders/contracts/stakeholder-import.ts`, su fuente y `mocks/`. Cambian: `app/pages/admin/stakeholders/index.vue` (botón «Importar terceros»), `FT/unit/guards/list-pattern-routes.ts` |
| FE-2 | Nuevos: `app/pages/billing/deposits/index.vue`, `app/features/billing/contracts/billing-deposit.ts`, su fuente y `mocks/`, `DepositClassificationDialog.vue`, `app/features/rates/contracts/customer-importer.ts`, su fuente y `mocks/`, `CustomerImportersSection.vue`. Cambian: `app/pages/billing/configurations/[customerId].vue`, `app/features/rates/composables/catalog.queries.ts` (búsqueda con los dos roles, D39), `TariffDialog.vue`, `app/pages/rates/agreements/[customerId].vue`, el drawer de `app/pages/rates/services/index.vue`, `app/pages/rates/agreements/import.vue`, los contratos de `app/features/rates/contracts/` y `FT/fixtures/rates/` |
| I (1) | Fuentes `*.http.ts` nuevas y las de `rates` que cambian; `DepositMainDataStage.vue` (D33) y su prueba; el selector de cliente con `importerId` |
| I (2) | `app/components/layout/menu-model.ts` (Configuración `:177-194`, Facturación `:118-127`) y su prueba; guardias; borrado de `mocks/` de los cuatro dominios |

### 3.3 Docs

Este plan y sus prompts; la nota de `P07/` §14.2; la fila de `D/planes/README.md`; la matriz. Con el «sí» del usuario, lo de §10.1 (la integración lo aplica en I (2)).

---

## 4. Esquema y migraciones

| Fase | Migración | Contenido esperado, en orden |
| --- | --- | --- |
| BE-1 | `MerchandiseTypeTariffs` | 1) Tabla `merchandise_types` (`id`, `name` varchar(100), `normalized_name` varchar(100) con índice único, `is_perishable` boolean, `is_active` boolean, `created_at`, `updated_at`). 2) `warehouse_storages.merchandise_type_id` (uuid, nulo, FK `Restrict`, índice). 3) `agreement_services`: sale `product_id` (con su FK e índice) y entra `merchandise_type_id` (uuid, nulo, FK `Restrict`); el índice único de `P07/` §4 BE-2 se rehace con `merchandise_type_id` en lugar de `product_id`, con `NULLS NOT DISTINCT`. 4) `service_pricing_rules`: sale `product_id` y entra `merchandise_type_id` (uuid, nulo, FK `Restrict`, índice). Sin conversión de datos (`DEC-006`) |
| BE-2 | `CustomerImporterLinks` | Tabla `customer_importers` (`id`, `customer_id` FK `Cascade`, `importer_id` FK `Restrict`, `source` texto, `created_at`, `updated_at`), índice único (`customer_id`, `importer_id`) e índice por `importer_id` |
| BE-3 | ninguna | — |

`dotnet ef migrations has-pending-model-changes` limpio al cerrar cada fase.

---

## 5. Pruebas

| Proyecto | Prueba (nueva o ajustada) | Escenario |
| --- | --- | --- |
| `Wms.Tests` | `MerchandiseTypeNamesTests` | Normalización: mayúsculas, tildes y espacios repetidos dan el mismo nombre |
| `Wms.Tests` | `RuleSpecificityTests`, `RuleSpecificityModalityTests` (ajustadas) | La escalera con el tipo; las dos pasadas de perecedero dentro de cada grupo; la tarifa del tipo le gana a la general «Perecedero: Sí» (D42); sin tipo y sin perecedero, solo «Todos» |
| `Wms.Tests` | `AgreementTariffTimelineTests` (ajustada) | El ámbito con el tipo |
| `Wms.Tests` | `AgreementImportRulesTests`, `AgreementTemplateWorkbookTests` (ajustadas y nuevas) | Tipo nuevo, tipo inactivo, perecedero contradictorio, hojas «Importadores» y «Tarifas base», las tres clases de fila y el neto del IVA |
| `Wms.Tests` | `StakeholderImportRulesTests`, `StakeholderTemplateWorkbookTests` | D31: crear, sumar roles, sin cambios, nombre distinto, errores |
| `Wms.Tests` | `DraftCorrectionBillingRulesTests` (ajustada) | El tipo cuenta como campo del cobro |
| `Wms.Tests`, `Wms.IntegrationTests` | Las que suponen el ciclo por omisión de 30 días (`git grep -n "Days30\|DefaultCycle" -- Wms.Tests Wms.IntegrationTests`), ajustadas | Sin configuración, el período cuenta 15 días (D48) |
| `Wms.IntegrationTests` | `MerchandiseTypeTests` | C-F07A-01 a C-F07A-04 con sus errores |
| `Wms.IntegrationTests` | `StorageBillingByMerchandiseTypeTests` | Una regla por depósito; tarifa del tipo frente a la general; perecedero del tipo; sin tipo, la general |
| `Wms.IntegrationTests` | Las de acuerdos, tarifas base, simulador y plantilla de F07 (ajustadas) | C-F07A-13 a C-F07A-18 |
| `Wms.IntegrationTests` | `DepositClassificationTests` | C-F07A-05 y C-F07A-09: apertura tardía, recálculo, `DEC-056`, relación sumada |
| `Wms.IntegrationTests` | `BillingDepositsTests`, `CustomerImporterTests`, `StakeholderSuggestionTests` | C-F07A-07, C-F07A-08, C-F07A-10 a C-F07A-12; el exportador en la relación, la sugerencia y la excepción de «Facturar a» (D39); el mismo tercero como cliente e importador (D41) |
| `Wms.Tests` | `BillToResolverTests` (ajustada) y la lectura del tercero documental | Importación con importador; exportación con exportador; inspección sin ninguno (D39) |
| `Wms.IntegrationTests` | `StakeholderImportTests` | C-F07A-19 a C-F07A-21 (la prueba descarga la plantilla y la llena con ClosedXML) |
| Vitest | `FT/unit/administration/merchandise-types.spec.ts`, `FT/unit/stakeholders/stakeholder-import.spec.ts`, `FT/unit/billing/billing-deposits.spec.ts`, `FT/unit/rates/customer-importers.spec.ts` | Datos simulados contra su esquema; reglas de la sugerencia (precarga solo con un sugerido) |
| Vitest | `DepositClassificationDialog.spec.ts`, `TariffDialog.spec.ts` (ajustada), `DepositMainDataStage.spec.ts` (I (1)) | Modal, tipo en el diálogo de tarifa, sección «Mercancía» y precarga del cliente |

---

## 6. Casos QA

### 6.1 Parte 1 (API)

| ID | Regla | Precondición | Pasos | Resultado esperado | Verificación |
| --- | --- | --- | --- | --- | --- |
| QA2-F07A-001 | D19 | — | C-F07A-02 «Granos» y luego «granos» | 201; 409 «Ya existe el tipo de mercancía «granos».» | API (BE-1) |
| QA2-F07A-002 | D19 | Tipo usado por una tarifa | C-F07A-04; C-F07A-03 con `isActive: false` | 409 «… está en uso: desactívelo…»; 200 inactivo | API (BE-1) |
| QA2-F07A-003 | D11, D22 | Cliente A sin acuerdo | C-F07-16 con `merchandiseTypeId` de «Granos» y con un tipo inactivo | 201 con `merchandiseType`; 400 «… está inactivo.» | API (BE-1) |
| QA2-F07A-004 | D2, D23, D24 | Cliente A con tarifa general (todos) 0,3 % y tarifa «Granos» fija $100.000; depósito confirmado de Cliente A con dos productos | Cobro del período con el depósito sin tipo y luego con «Granos» | Sin tipo: un solo cargo con la general; con «Granos»: un solo cargo de $100.000 + IVA con los dos productos | API (BE-1) |
| QA2-F07A-005 | D15, D21 | Tarifa base «Perecedero: Sí» por tonelada y tarifa base general; tipo «Frutas frescas» perecedero | Cobro de un depósito con «Frutas frescas» y de otro con «Granos» | El primero con la de perecederos; el segundo con la general | API (BE-1) |
| QA2-F07A-006 | D29 | Plantilla vacía | Importar «Tarifas» con un tipo nuevo «Conservas» y otro existente | Vista previa «Nueva; crea el tipo «Conservas»»; al confirmar, el tipo existe y la tarifa lo usa; `merchandiseTypesCreated: 1` | API (BE-1) |
| QA2-F07A-007 | D29 | «Granos» no perecedero | Fila con «Granos» y «Perecedero: Sí» | Error «El tipo «Granos» no es perecedero…» | API (BE-1) |
| QA2-F07A-008 | D24 | — | C-F07A-15 con `merchandiseTypeId` | 200 con el cálculo de la tarifa del tipo | API (BE-1) |
| QA2-F07A-009 | D20, D27 | Importación confirmada sin cliente, ingreso hace 20 días | C-F07A-05 con cliente, importador y tipo | 200 `billingPeriodOpened: true`; par cliente–importador con origen `Deposit` | API (BE-2) |
| QA2-F07A-010 | D20, `DEC-022` | Depósito con factura en Borrador y otro con factura aprobada | C-F07A-09 cambia el tipo en cada uno | Borrador: recalculada; aprobada: la misma factura con total nuevo y aviso a Facturación | API (BE-2) |
| QA2-F07A-011 | D4, `DEC-056` | Depósito con factura aprobada | C-F07A-09 cambia el cliente | 409 con el mensaje de `DEC-056` de hoy | API (BE-2) |
| QA2-F07A-012 | D26 | Importador A relacionado con Cliente A y Cliente B; Importador B con Cliente C | C-F07A-07 `businessRolCode=CUSTOMER&importerId=A`, y con B | A: Cliente A y B primero con `worksWithImporter: true`; B: solo Cliente C con `true` | API (BE-2) |
| QA2-F07A-013 | D28 | Depósitos con y sin cliente o tipo; uno cerrado | C-F07A-08 con `missing=Customer`, `missing=MerchandiseType` y sin `missing` | Cada pestaña con los suyos y su `totalCount`; el cerrado no aparece | API (BE-2) |
| QA2-F07A-014 | D25, D36 | Cliente A | C-F07A-11 con un importador, otra vez el mismo, con un tercero sin rol Importador; C-F07A-12 | 201; 409; 400; 200 y la lista sin él | API (BE-2) |
| QA2-F07A-015 | D29 | — | Plantilla con «Importadores» (un par nuevo y uno existente) y «Facturar a» con una excepción | «Nueva» y «Sin cambios»; la excepción suma el par | API (BE-3) |
| QA2-F07A-016 | D30 | IVA de Báscula 19 % y de Montacargas 19 % | «Tarifas base»: Báscula $26.000 con IVA desde 01/01/2026; Montacargas «Sencillo» $140.000 sin IVA; Almacenamiento Importación con fórmula del % y mínimo | Precio base de Báscula $21.848,74; tarifa de Sencillo $140.000; tarifa base de Almacenamiento «Nueva»; reimportar todo da «Sin cambios» | API (BE-3) |
| QA2-F07A-017 | D30 | — | Filas mal formadas de «Tarifas base» (tipo de vehículo en Báscula, tipo de mercancía sin fórmula, precio base sin fecha) | Error con su mensaje en cada una; las válidas se aplican | API (BE-3) |
| QA2-F07A-018 | D31, D18 | Importador A existe con el rol Importador | Plantilla de terceros: uno nuevo (CC), Importador A con «Cliente: Sí» y nombre distinto, uno sin número, dos con el mismo número | «Nuevo»; «Suma Cliente · en el sistema: Importador A»; error; error en la segunda | API (BE-3) |
| QA2-F07A-019 | D31 | — | Confirmar el archivo de 018 dos veces | Primera: `created: 1`, `rolesAdded: 1`; segunda: todo «Sin cambios» | API (BE-3) |
| QA2-F07A-020 | D42 | Cliente A con tarifa general «Perecedero: Sí» por tonelada y tarifa de «Frutas frescas» (tipo perecedero, «Perecedero» vacío) fija $100.000 | Cobro de un depósito de Cliente A con «Frutas frescas» y de otro con un tipo perecedero sin tarifa propia | El primero con la fija de $100.000; el segundo con la general de perecederos | API (BE-1) |
| QA2-F07A-024 | D48 | Cliente A sin configuración de facturación; importación confirmada con ingreso hoy | Confirmar con Cliente A y leer el período abierto | El período va del ingreso al día 15 (ingreso + 15); con una configuración de 30 días, al día 30 | API (BE-1) |
| QA2-F07A-021 | D39 | Cliente A con «Facturar a» general Cliente B y una excepción Exportador A → Exportador A; exportación confirmada de Cliente A con Exportador A | C-F07-03 con la excepción; cobro del período; C-F07A-07 con `importerId` = Exportador A; C-F07A-11 con un tercero sin ninguno de los dos roles | La excepción se guarda; la factura va a Exportador A; Cliente A primero con `worksWithImporter: true`; 400 «… no tiene el rol Importador ni Exportador.» | API (BE-2) |
| QA2-F07A-022 | D41 | Importador A con los roles Cliente e Importador | C-F07A-11 con Importador A como cliente y como importador; C-F07A-05 de una importación con los dos iguales | 201; el par queda con origen `Manual` y el depósito se guarda sin duplicarlo | API (BE-2) |
| QA2-F07A-023 | D46 | Papelería con IVA 0 % | «Tarifas base»: Papelería $15.000 con «IVA incluido: Sí» e «IVA del servicio (%)» 19; otra fila de Papelería con 5; reimportar la primera | IVA de Papelería 19 % y precio base $12.605,04; error «La fila {n} ya trae otro IVA para Papelería.»; la reimportación da «Sin cambios»; `servicesVatUpdated: 1` | API (BE-3) |

### 6.2 Integración (navegador)

| ID | Regla | Precondición | Pasos | Resultado esperado | Verificación |
| --- | --- | --- | --- | --- | --- |
| QA2-F07A-041 | D32 | Usuario de Facturación | Configuración › Tipos de mercancía: crear, editar, desactivar | El listado con su barra y filtros; el modal con «Perecedero» | Pantalla (I (1)) |
| QA2-F07A-042 | D33, D26 | Importación en Borrador sin cliente; Importador A con un solo cliente relacionado | En CE, elegir Importador A; luego crear un tipo con «+» y guardar | El cliente se precarga y muestra «Trabaja con Importador A»; el tipo queda elegido y guardado | Pantalla (I (1)) |
| QA2-F07A-043 | D34 | Depósitos sin cliente y sin tipo | Facturación › Depósitos: pestañas, filtros, «Asignar cliente y tipo» | Contadores correctos; el modal precarga el sugerido; al guardar, el depósito sale de «Sin cliente» y el aviso dice si recalculó o abrió el período | Pantalla (I (1)) |
| QA2-F07A-044 | D36 | Cliente A con un importador | P-FAC-11: agregar y quitar importadores | La sección muestra el origen y guarda al momento | Pantalla (I (1)) |
| QA2-F07A-045 | D37 | — | «Agregar tarifa» en un acuerdo y en una tarifa base; filtro por tipo | «Tipo de mercancía» en lugar de «Producto»; el simulador calcula | Pantalla (I (1)) |
| QA2-F07A-046 | D29, D30, D37 | — | Importar plantilla con las hojas nuevas | La vista previa muestra «Importadores», «Tarifas base» y el tipo creado | Pantalla (I (1)) |
| QA2-F07A-047 | D35 | Usuario de CE | Configuración › Terceros › «Importar terceros»: cargar, vista previa, confirmar | Pasos, resultados por fila, filtro y lo aplicado | Pantalla (I (1)) |
| QA2-F07A-049 | D39 | Exportación en Borrador sin cliente; Exportador A con un solo cliente relacionado | En CE, elegir Exportador A y guardar; en P-FAC-11 del cliente, agregar un exportador y una excepción de «Facturar a» por exportador | El cliente se precarga con «Trabaja con Exportador A»; la sección «Importadores y exportadores» lo lista; la excepción se guarda | Pantalla (I (1)) |
| QA2-F07A-048 | D34, D32 | Usuarios de Facturación, CE y Bodega | Recorrer el menú | Facturación: Dashboard, Facturas, Depósitos, Depósitos pendientes y Pagos; Configuración con «Tipos de mercancía» (Admin, CE, Facturación); Bodega sin ellos y por URL «acceso denegado» | Pantalla (I (2)) |

Al cerrar la integración se copian a `D/qa/casos-qa2-f07-tarifas-acuerdos-2026-11-28.md`, en una sección nueva «Ajustes para la carga inicial», con su resultado.

---

## 7. Transición de datos

- **Bases locales:** se recrean (`DEC-006`); las tarifas de prueba con producto desaparecen con la migración.
- **Despliegue final (`PM/` §7.3):** staging se recrea y se carga desde el legacy (M17). Los depósitos migrados llegan con cliente = importador y sin tipo; en el paso 4 de §7.3, con la lista de T-1 bis, Facturación o CE asignan el cliente responsable y el tipo con la vista nueva, antes de aprobar facturas (`DEC-056` deja cambiar el cliente con la factura en Borrador). El importador del legacy (`DepositsImporter`) no cambia.
- **Orden de carga en el paso 4 (D47):** plantilla de terceros (C-F07A-21); plantilla de acuerdos (C-F07A-18, que fija el IVA de los servicios y crea los tipos); asignación del cliente responsable y del tipo a los depósitos activos; y, al final, la apertura de la facturación de los migrados (C-F6-04). El plan del despliegue final (`PM/` §7.3) toma este orden.

---

## 8. Fases por parte

| Fase | Parte | Contenido | Criterio de salida | Estado |
| --- | --- | --- | --- | --- |
| BE-1 | 1 | Tipos de mercancía, tipo en el depósito, tarifas por tipo, resolver y cobro, simulador y columna de tipo de la plantilla | QA2-F07A-001 a 008, 020 y 024 en PASA; migración `MerchandiseTypeTariffs` | Hecha el 2026-11-29 (BE `f366c6f`) |
| BE-2 | 1 | Asignación de cliente y tipo (CE y Facturación), relación cliente–importador, sugerencia y vista de depósitos | QA2-F07A-009 a 014, 021 y 022 en PASA; migración `CustomerImporterLinks` | Hecha el 2026-11-29 (BE `96ca18c`) |
| BE-3 | 1 | Hojas «Importadores» y «Tarifas base»; plantilla e importación de terceros | QA2-F07A-015 a 019 y 023 en PASA | Hecha el 2026-11-29 (BE `fe5ccb3`) |
| FE-1 | 2 | Tipos de mercancía e Importar terceros, con datos simulados | Compuertas de `PM/` §6.2 y la lista de `PI/` §3 | Hecha el 2026-11-29 (FE `7699e55`) |
| FE-2 | 2 | Depósitos de Facturación con su modal, importadores en P-FAC-11, tarifas por tipo y la vista previa de la plantilla, con datos simulados | Igual | Hecha el 2026-11-29 (FE `60fe577`) |
| Revisión | 2 | El usuario revisa la maquetación en local (§8.6) | Su visto bueno | Visto bueno del usuario el 2026-11-29, sin ajustes |
| I (1) | 3 | Fuentes http, detalle de CE, casos en el navegador | QA2-F07A-041 a 047 y 049 en PASA | Hecha el 2026-11-29 (FE `1889452`; BE sin cambios, `fe5ccb3`) |
| I (2) | 3 | Menú, guardias, borrado de `mocks/`, §10.1, docs y fusión | QA2-F07A-048 en PASA; fusión en `fase-2` | Hecha el 2026-11-29 (FE `1a36fdc`; BE sin cambios, `fe5ccb3`); fusionada en `fase-2` (BE `582bb7f`, FE `17cb51f`) |
| T-1 bis | 3 | Nueva carga inicial, fuera de git (§14) | Entregables y cifras de §14.2 | Hecha el 2026-11-29, sin código (sobre `fase-2` BE `582bb7f`); entregables fuera de git en `db_legacy/trabajo/acuerdos/t1-bis/`; cifras en §14.2 |

Las partes 1 y 2 corren en paralelo, una en cada repo (M10). La integración entra cuando las dos terminan y el usuario dio su visto bueno a la maquetación.

### 8.1 Backend, fase 1 — Tipo de mercancía y tarifas por tipo

- **Decisiones:** D2, D3, D11, D12, D15, D19 a D24, D42, D48, y la parte «Tarifas» de D29.
- **Endpoints:** C-F07A-01 a C-F07A-04, C-F07A-13 a C-F07A-15, y C-F07A-16 a C-F07A-18 solo en la columna de tipo y la creación de tipos.
- **Archivos:** §3.1, fila BE-1. **Migración:** `MerchandiseTypeTariffs` (§4).
- **Pruebas:** §5, las de tipos, especificidad, línea de tiempo, plantilla (columna) y cobro. **Casos:** QA2-F07A-001 a 008, 020 y 024.
- **Notas:** `git grep -n "ProductId" fase-2 -- 'Wms.Application/Agreements/*.cs' 'Wms.Application/Services/*.cs'` lista los usos de las tarifas (3 y 9 archivos en la base); los de `WarehouseStorageProduct.ProductId` y del alta de productos no se tocan. El tipo del depósito se guarda en esta fase con el método del dominio, pero sus endpoints de escritura son de BE-2.
- **Estado:** Hecha el 2026-11-29 (BE `f366c6f`, rama `f2/f07-ajustes-carga-inicial`, desde `fase-2` `c66f417`). QA2-F07A-001 a 008, 020 y 024 en PASA (`Wms.IntegrationTests`: `MerchandiseTypeTests`, `StorageBillingByMerchandiseTypeTests` y `AgreementImportTests`). `Wms.Tests` 2898 → 2919 y `Wms.IntegrationTests` 1001 → 1014, todas en verde; `has-pending-model-changes` limpio; migración `MerchandiseTypeTariffs` generada con `dotnet ef` y aplicada en la base local. Notas para BE-2, BE-3, FE e I:
  - **C-F07A-15 va en `POST billing/preview`**, no en `billing/formula-preview`: D24 cita `CalculateBillingPreviewQuery`, que es el de `billing/preview` y el único que resuelve tarifas; `formula-preview` (C-F07-32) no tiene producto ni tipo y no cambia (`DEC-002`). Con `merchandiseTypeId`, el simulador usa el perecedero del tipo (D21); un tipo que no existe da 404 «No existe el tipo de mercancía {id}.». Hoy ninguna pantalla llama a `billing/preview`.
  - **Migración:** EF proponía renombrar `product_id` a `merchandise_type_id`, lo que dejaba los ids de producto en la columna nueva y rompía la FK. Para que salga y entre sin conversión (§4), la columna nueva de `agreement_services` y de `service_pricing_rules` lleva un comentario; así EF genera `DropColumn` y `AddColumn`. El índice único de las tarifas del acuerdo se rehace con `NULLS NOT DISTINCT`.
  - **Contrato:** `applied` de C-F07A-18 es un objeto propio (`clients`, `billTo`, `withholdings`, `tariffs`, `merchandiseTypesCreated`); `sheets` no cambia en BE-1, y BE-3 suma `importers`, `baseTariffs` y `servicesVatUpdated`. `rows[].product` pasa a `merchandiseType` y se suma `createsMerchandiseType`. La regla base (C-F07A-14) devuelve `merchandiseTypeId` y `merchandiseType { id, name, isPerishable }`.
  - **Mensajes sumados que el plan no fijaba:** el PATCH de C-F07A-03 sin `isPerishable` o sin `isActive` responde 400 «Indique si el tipo es perecedero.» o «Indique si el tipo está activo.»; en la plantilla, un tipo nuevo de menos de 2 o más de 100 caracteres da «El tipo de mercancía «{texto}» debe tener entre 2 y 100 caracteres.»; la tarifa base repetida dice «… con el mismo tipo de mercancía, modalidad y tipo de carga (perecedero).».
  - **Tipo inactivo:** al editar una tarifa base que ya tenía un tipo inactivo, se conserva; un tipo nuevo para la tarifa debe estar activo (D19).
  - **Cobro:** `ServiceRecord.IsPerishable` ya no cuenta para el almacenamiento (D21). Se retiró la prueba `DepletedChargeClosedInTheWindow_IsNotBilledAgain`, que armaba dos cargos con tarifas por producto en un mismo depósito, algo que D24 ya no permite.
  - **Para BE-2:** el campo «tipo de mercancía» de `DraftCorrectionBillingRules.ChangedBillingFields` (D20) queda para BE-2, junto con los endpoints que escriben el tipo. **Para I:** el rótulo de auditoría «Tipo de mercancía» (`MerchandiseType`) va en `F/features/audit/utils/entity-labels.ts`; el backend solo marca la entidad como `IAuditable`.

### 8.2 Backend, fase 2 — Asignación, relación cliente–importador y vista de Facturación

- **Decisiones:** D4, D5, D13, D20, D25 a D28, D39, D41.
- **Endpoints:** C-F07A-05 a C-F07A-12.
- **Archivos:** §3.1, fila BE-2. **Migración:** `CustomerImporterLinks` (§4).
- **Casos:** QA2-F07A-009 a 014, 021 y 022.
- **Notas:** `DepositClassificationService` sale de `UpdateDepositMainDataHandler` sin cambiar sus mensajes ni su orden (transacción, apertura tardía, recálculo después del commit); las pruebas de F05 de C-F05-10 siguen en verde sin cambios.
- **Estado:** Hecha el 2026-11-29 (BE `96ca18c`, rama `f2/f07-ajustes-carga-inicial`, sobre BE-1 `f366c6f`; `develop` y `fase-2` sin cambios nuevos). QA2-F07A-009 a 014, 021 y 022 en PASA (`Wms.IntegrationTests`: `DepositClassificationTests`, `CustomerImporterTests`, `StakeholderSuggestionTests` y `BillingDepositsTests`). `Wms.Tests` 2919 → 2933 y `Wms.IntegrationTests` 1014 → 1027, todas en verde al cerrar (en la base, `GuidePaymentModeChangeTests.ToImmediate_WithoutPaymentMethod_Returns400` falló una vez en la suite completa y pasa sola: intermitente, ajena a BE-2); las pruebas de F05 de C-F05-10 siguen sin cambios; `has-pending-model-changes` limpio; migración `CustomerImporterLinks` generada con `dotnet ef` y aplicada en la base local. Notas para BE-3, FE-2 e I:
  - **C-F07A-05:** `merchandiseTypeId` es opcional: si no viaja, el tipo no cambia; nulo lo quita. Así la pantalla de hoy y las pruebas de F05, que no lo envían, no borran el tipo que asignó Facturación. Un tipo inactivo que el depósito ya tenía se conserva al guardar (D19). El par cliente–importador se suma con el importador del formulario (o el exportador en una exportación, D39) en cada guardado si falta; si ya existe conserva su origen.
  - **C-F07A-09:** sin `customerId` o sin `merchandiseTypeId` en el cuerpo responde 400 «Indique el cliente del depósito (nulo lo quita).» o «Indique el tipo de mercancía del depósito (nulo lo quita).» (mensajes que el plan no fijaba). Un cliente que no existe da 404 «El tercero no existe.», como C-F05-10. El 409 de un depósito Cerrado o Anulado va antes que esas validaciones.
  - **C-F07A-08:** `status` solo acepta `Draft` y `Confirmed` (otro valor, 400 «El valor «{valor}» no es válido para status.»); `missing` acepta los dos valores separados por coma (los dos faltan). `products` trae el nombre de cada producto en el orden de alta.
  - **C-F07A-07:** el orden pedido (`sortField`, `sortOrder`) rige dentro de cada grupo (sugeridos y resto); `ListSorting.ApplyThen` lo hace. `importerId` vacío equivale a no enviarlo.
  - **C-F07A-10:** un tercero que existe sin el rol Cliente responde su lista (vacía); el 404 es solo si no existe.
  - **D39:** `DepositDocumentaryParty` (regla pura) da el tercero documental (importador o, si no hay, exportador) y el mensaje «… no tiene el rol Importador ni Exportador.», que ya usan C-F07-03 y C-F07A-11. **Para BE-3:** la hoja «Facturar a» de la plantilla (`AgreementImportService.cs`, `AgreementImportRules.cs:358`) sigue con el rol Importador; BE-3 la cambia con la regla de `DepositDocumentaryParty` y suma los pares con `CustomerImporterLinks.EnsureAsync(…, CustomerImporterSource.Import, …)`.
  - **Para I:** el rótulo de auditoría «Importador del cliente» (`CustomerImporter`) va en `F/features/audit/utils/entity-labels.ts`; el backend solo marca la entidad como `IAuditable`. El detalle de CE trae `merchandiseType` (C-F07A-06) en los tres tipos de depósito.

### 8.3 Backend, fase 3 — Plantillas

- **Decisiones:** D7, D8, D17, D18, D29 (hojas nuevas), D30, D31, D39 (los dos roles en «Importadores» y «Facturar a»), D46.
- **Endpoints:** C-F07A-16 a C-F07A-21.
- **Archivos:** §3.1, fila BE-3. **Migración:** ninguna.
- **Casos:** QA2-F07A-015 a 019 y 023. Las pruebas arman sus `.xlsx` con ClosedXML y datos ficticios.
- **Estado:** Hecha el 2026-11-29 (BE `fe5ccb3`, rama `f2/f07-ajustes-carga-inicial`, sobre BE-2 `96ca18c`; `develop` y `fase-2` sin cambios nuevos). QA2-F07A-015 a 019 y 023 en PASA (`Wms.IntegrationTests`: `AgreementImportBaseTariffsTests` y `StakeholderImportTests`; `Wms.Tests`: `BaseTariffRulesTests`, `StakeholderImportRulesTests` y `AgreementTemplateWorkbookTests`). `Wms.Tests` 2933 → 2976 y `Wms.IntegrationTests` 1027 → 1035, todas en verde; `has-pending-model-changes` limpio; sin migración. Con BE-3 cierra la parte 1. Notas para I y T-1 bis:
  - **Clave del tipo de vehículo:** la columna «Tipo de vehículo (solo Montacargas)» de «Tarifas base» lleva la clave `forkliftVehicleType`, no `vehicleType` (D30): `vehicleType` ya es la clave del parámetro de la fórmula «Por vehículo», que tiene su propia columna en la misma hoja. El rótulo es el de D30. El tipo de vehículo se lee por su rótulo o su nombre técnico, sin mayúsculas, tildes ni signos, y acepta «Dobletroque» y «Guacal o Estiba».
  - **Lectura de «Tarifas base»:** se valida toda la hoja primero; el IVA del servicio (D46) se fija con las filas válidas antes de los netos, y las filas se aplican al final del orden de D29. Los netos van a 2 decimales `AwayFromZero` también sin «IVA incluido» (las columnas guardan 2). «Vigente desde» se ignora en las filas de montacargas y de fórmula. La fila que cambia el IVA y además cambia su tarifa dice «{mensaje} · actualiza el IVA de {servicio} a {n} %». El precio base que ya tiene otro precio activo (vigente o programado) da `Replaces` «Reemplaza desde {fecha}»; sin ninguno, «Nueva» o «Nueva, programada».
  - **Mensajes sumados que el plan no fijaba:** «Falta «Tipo de vehículo».» (Montacargas sin fórmula ni tipo de vehículo), «El tipo de vehículo no aplica con fórmula.», «Actualiza la tarifa de {vehículo}», «Actualiza la tarifa base», y en terceros «Falta «Tipo de documento».» y «El nombre debe tener máximo 255 caracteres.».
  - **Plantilla vacía:** «Tarifas base» trae las tarifas del montacargas, los precios base vigentes y programados de los demás servicios activos y las tarifas base activas por fórmula, con el IVA vigente; deja fuera las de fórmula, tipo o modalidad inactivos (no se podrían volver a importar). El Montacargas no lleva precio base en la hoja: sin fórmula, su fila es la tarifa por tipo de vehículo. Las listas del tipo de mercancía no son estrictas (D12).
  - **Plantilla de terceros:** el tercero que ya existe se busca por número, sin importar el tipo de documento (con dos, el NIT primero); `roles` de cada fila son los que marca la fila, en el orden de las columnas; `idType` va con el nombre del enum (`Nit`, `Cc`…) o, si no existe, el texto de la celda. «Importadores» no exige que el importador esté activo, como C-F07A-11.
  - **Pruebas:** las de «Tarifas base» usan servicios ficticios propios y un tipo de mercancía propio para no cambiar los servicios sembrados de la base compartida; la tarifa del Sencillo se restaura al terminar. Las pruebas de F07 que descargan la plantilla vacía le quitan «Tarifas base» para contar solo sus filas.

### 8.4 Maquetación, fase 1 — Configuración

- **Decisiones:** D32, D35, D38. **Endpoints simulados:** C-F07A-01 a C-F07A-04, C-F07A-19 a C-F07A-21.
- **Pantallas:** `/admin/merchandise-types` (listado, `PATTERN`) y `/admin/stakeholders/import` (`OUTSIDE`, con `<h1 class="sr-only">`), y el botón en `/admin/stakeholders`. El modal de tipo queda listo para la alta rápida de D33 y D34.
- **Estado:** Hecha el 2026-11-29: FE `7699e55` en `f2/f07-ajustes-carga-inicial`, desde `fase-2` `1c375a5` (`develop` sin cambios), con push. `/admin/merchandise-types` (D32: Nombre, Perecedero y Estado; «Editar», «Activar» o «Desactivar» y «Eliminar» en la fila; «+ Nuevo tipo» a la derecha de la barra) y `/admin/stakeholders/import` (D35: cargar, vista previa y confirmar, copia de P-FAC-14), con datos simulados de C-F07A-01 a C-F07A-04 y C-F07A-19 a C-F07A-21 en `F/features/administration/` y `F/features/stakeholders/`, validados con los esquemas de §2.3 (`FT/unit/administration/merchandise-types.spec.ts`, `FT/unit/stakeholders/stakeholder-import.spec.ts`); «Importar terceros» en `/admin/stakeholders`. Ninguna ruta en el menú. `yarn test` 950 → 963 (164 → 166 archivos) en verde, lint 301 → 301 errores (ninguno en archivos nuevos), build 0; lista de `PI/` §3 pasada en las tres pantallas, en Playwright sin ventana. Cambios frente al plan:
  - Las dos páginas van en `MAQUETACION_PAGES` (`FT/unit/guards/mock-sources.spec.ts`) y no en `PATTERN` ni `OUTSIDE`: la guardia `list-pattern.spec.ts` («ninguna entrada de las listas sobra») rechaza una ruta que no está en el menú, como pasó en F04 y F07. I (2) pone `/admin/merchandise-types` en `PATTERN` al enlazarla. `/admin/stakeholders/import` no va al menú y queda fuera de las listas, como `/rates/agreements/import`; cumple igual la regla de las páginas sin tarjeta (`<h1 class="sr-only">`, `.wms-page`, sin `AppPageHeader`).
  - «+ Nuevo tercero» pasa de la izquierda a la derecha de la barra de `/admin/stakeholders`, junto a «Importar terceros» (D35, PI-02); «+ Nuevo tipo» también va a la derecha (D32), a diferencia de Tipos de unidad de carga, que la deja a la izquierda (gana la Dn, `DEC-002`).
  - «Eliminar» solo aparece en un tipo sin uso (`inUse: false`; PI-09); la fuente simulada conserva el 409 de C-F07A-04.
- **Notas para FE-2 e I (1):**
  - `MerchandiseTypeDialog` (`F/features/administration/components/`) es la alta rápida de D33 y D34: se abre con `v-model:visible` e `initial-name` (el texto del selector), guarda con las mutaciones del catálogo y emite `saved(tipo, "created")` para dejarlo elegido. Las consultas usan la clave `['merchandise-types']` (`merchandise-type.queries.ts`), que los selectores de tipo deben compartir para ver el tipo nuevo.
  - I (1) escribe `merchandise-type.http.ts` y `stakeholder-import.http.ts` y cambia la línea activa de sus `*.source.ts`; la descarga de la plantilla toma el nombre de `Content-Disposition` y, sin él, `plantilla-terceros.xlsx`. La confirmación invalida `['stakeholders']`.
  - La vista previa de terceros muestra la etiqueta del resultado (D35) y, debajo, el resto del mensaje del API (los roles que suma, « · en el sistema: {nombre}» o el error); depende de que el mensaje empiece por «Nuevo», «Sin cambios» o «Suma …», como dice C-F07A-20.

### 8.5 Maquetación, fase 2 — Facturación y tarifas

- **Decisiones:** D16, D26 (en el modal), D34, D36, D37, D38, D39 (rótulos y búsqueda con los dos roles), D46 (la vista previa muestra la fila que actualiza el IVA). **Endpoints simulados:** C-F07A-07 a C-F07A-18.
- **Pantallas:** `/billing/deposits` (listado, `PATTERN`) con `DepositClassificationDialog`; la sección «Importadores» de P-FAC-11; `TariffDialog`, el acuerdo del cliente, el drawer de Tarifas de servicios y P-FAC-14 con el tipo y las hojas nuevas. Los datos de prueba de `FT/fixtures/rates/` cambian el producto por el tipo.
- **Estado:** Hecha el 2026-11-29: FE `60fe577` en `f2/f07-ajustes-carga-inicial` (sobre FE-1 `7699e55`; `develop` y `fase-2` sin cambios), con push. `/billing/deposits` (D16, D34, D39: pestañas «Sin cliente», «Sin tipo» y «Todos» con contador; filtros por columna; «Importador / exportador»; «Asignar cliente y tipo» con `DepositClassificationDialog`, la precarga de D26 y las altas rápidas de cliente y de tipo; «Exportar»); «Importadores y exportadores» en P-FAC-11 (D36, D39), con el selector de las excepciones rotulado «Importador o exportador» y buscando `IMPORTER,EXPORTER`; el tipo de mercancía en los contratos de `rates`, `TariffDialog`, el acuerdo del cliente y el drawer de Tarifas de servicios (D37); P-FAC-14 con la columna de tipo, el tipo que se crea y las hojas nuevas, y la fila del IVA de D46. Datos simulados de C-F07A-07 a C-F07A-12 y C-F07A-16 a C-F07A-18 validados con los esquemas de §2.3 (`FT/unit/billing/billing-deposits.spec.ts`, `FT/unit/rates/customer-importers.spec.ts`, `FT/components/billing/DepositClassificationDialog.spec.ts`; `TariffDialog` y los textos de la plantilla, ajustados). Ninguna ruta en el menú. `yarn test` 963 → 986 (166 → 169 archivos) en verde, lint 301 → 301 errores (ninguno en archivos tocados), build 0; lista de `PI/` §3 pasada en las cinco pantallas, en Playwright sin ventana (P-FAC-11, el acuerdo y el drawer, con las llamadas al API interceptadas). Cambios frente al plan:
  - **Qué se simula (gana D38, `DEC-002`).** Las fuentes nuevas (`billing-deposit.source.ts` y `customer-importer.source.ts`) son simuladas y llevan también C-F07A-07 (los clientes con `importerId` y `worksWithImporter`, y los candidatos «Importador o exportador») y la alta rápida de C-F01-141, para no llamar al API. C-F07A-13 y C-F07A-14 solo cambian el contrato: sus fuentes siguen integradas (`agreement.http.ts`, `service-rate.http.ts`, genéricas) y ya hablan la forma de BE-1. `agreement-import.source.ts` vuelve a la simulada (sale de `INTEGRATED_SOURCES`; la real queda importada y reexportada, como exige la guardia) porque las hojas nuevas son de BE-3; I (1) la devuelve.
  - **Guardias:** las tres páginas con simulados (`/billing/deposits`, P-FAC-11 y P-FAC-14) van en `MAQUETACION_PAGES`, como FE-1; `/billing/deposits` no entra a `PATTERN` hasta que I (2) la enlace.
  - **P-FAC-11:** el bloque «Importadores y exportadores» va dentro de «Facturar a», justo después de «Excepciones por importador» (D36), sin título de sección propio, para no repetir el de su franja. La columna «Importador» de las excepciones no cambia (D36 solo cambia el rótulo del selector).
  - **`TariffDialog`:** «Tipo de mercancía» es un `Select` con búsqueda sobre el catálogo (corto), con «Todos» y los activos; al editar muestra el tipo de la tarifa aunque esté inactivo.
  - **P-FAC-14:** el tipo que crea la fila lleva un `AppAlertIcon` informativo junto al nombre, además del mensaje en el resultado.
- **Notas para la revisión (§8.6) y para I (1):**
  - Con la sesión simulada se ven completas `/billing/deposits` y P-FAC-14. P-FAC-11, el acuerdo del cliente y Tarifas de servicios llaman al API: se revisan con un usuario real y el backend de la rama (BE-1 da el tipo; la búsqueda con dos roles es de BE-2). Los tipos del selector de `TariffDialog` salen del catálogo simulado de FE-1, así que guardar una tarifa con un tipo contra el API da 404 hasta I (1).
  - I (1) escribe `billing-deposit.http.ts` (`GET billing/deposits`, `PATCH …/classification`; los clientes con `GET stakeholder` y `businessRolCode=CUSTOMER`, `importerId`; la alta rápida con la de terceros) y `customer-importer.http.ts` (C-F07A-10 a C-F07A-12; los candidatos con `GET stakeholder`, `businessRolCode=IMPORTER,EXPORTER`, `isActive`), vuelve `agreement-import.source.ts` a `agreementImportHttpSource` y a `INTEGRATED_SOURCES`, y pasa los simulados que usan las pruebas a `FT/fixtures/` antes de borrar `mocks/` de `billing` y `rates`. La asignación invalida `['billing']` y `['foreign-trade']`; los importadores del cliente, `['billing', 'configurations', id, 'importers']`.

### 8.6 Revisión del usuario (después de FE-2)

El agente de maquetación deja la rama con push y le dice al usuario qué abrir en local (rutas y roles de la sesión simulada). Sus ajustes se registran aquí como Dn con la fecha y se aplican antes de la integración, como `P07/` §8.8.

**Estado:** visto bueno del usuario el 2026-11-29 («Visto bueno»), sin ajustes. Revisó en local FE `60fe577`, con el frontend y el API de la rama `f2/f07-ajustes-carga-inicial`. La integración puede arrancar.

---

## 9. Riesgos

| # | Riesgo | Mitigación |
| --- | --- | --- |
| R1 | Cambiar producto por tipo en el resolver rompe muchas pruebas de F07 y del cobro | BE-1 ajusta las pruebas en la misma fase y corre la suite completa al cerrar; los casos de F07 (QA2-F07-001 a 053) siguen en verde con el tipo |
| R2 | Los tipos creados al importar se duplican por variantes («conserva de atún» y «conservas de atun») | Comparación normalizada (D19); T-1 bis propone una lista normalizada para que Facturación la revise antes de importar; un tipo sobrante se desactiva |
| R3 | En el despliegue final, cambiar el cliente de los 133 depósitos migrados choca con `DEC-056` si alguna factura ya se aprobó | Se asignan en el paso 4, antes de aprobar facturas (§7); la lista de T-1 bis marca los que no tienen propuesta |
| R4 | Los «Facturar a» que no son cliente ni importador necesitan un rol para crearse | T-1 bis los propone con el rol Cliente y los marca para revisar; Facturación decide antes de importar |
| R5 | F08 se planeó sin la vista nueva ni el tipo | §10.1 lista sus cambios; sus ejecutores confirman con `grep` al empezar (`P08/` §0.3) |
| R6 | F09 vuelve a correr su inventario de avisos | Estos ajustes no agregan avisos: usan el de recálculo y el de advertencias de hoy |
| R7 | `ServiceRecord.IsPerishable` queda sin uso en el cobro | Se conserva (§10); si sobra, se decide aparte |
| R9 | La base de inspección y la agrupación bajo «Granos» y «Tanqueros» son lecturas del tarifario sin confirmar (D49) | El borrador de T-1 bis las marca y el informe las lista; Facturación las confirma antes de importar |
| R10 | El ciclo por omisión de 15 días (D48) cambia pruebas de F07 que suponen 30 | BE-1 las ajusta en la misma fase y corre la suite completa al cerrar |
| R8 | Otros agentes escriben en `docs` a la vez | Commits con la lista de archivos verificada (`git diff --cached --name-only`) |

---

## 10. Fuera de alcance

- Volver a poner el «Flujo perecederos» de Báscula (AF-10) o borrar `ServiceRecord.IsPerishable`.
- Asignar el tipo en el importador del legacy (`DepositsImporter`): la lista de T-1 bis lo propone y se asigna en la vista nueva.
- Fusionar tipos duplicados desde la pantalla.
- Contactos y cuentas bancarias en la plantilla de terceros.
- Cambiar la forma de «Depósitos pendientes» de F08.

### 10.1 Cambios a otros documentos del hub (aprobados por el usuario el 2026-11-29, «Apruebo con §10.1»; los aplica I (2))

1. **`P08/` §13.2, línea del menú:** «Facturación queda con Dashboard, Facturas, Depósitos pendientes y Pagos (D2)» → «Facturación queda con Dashboard, Facturas, Depósitos (de los ajustes de F07, D34), Depósitos pendientes y Pagos (D2)».
2. **`P08/` QA2-F08-057, resultado esperado:** «Facturación: Dashboard, Facturas, Depósitos pendientes y Pagos» → «Facturación: Dashboard, Facturas, Depósitos, Depósitos pendientes y Pagos».
3. **`P08/` encabezado, «Base»:** sumar «La rama sale de `fase-2` cuando estén fusionados I-07 y los ajustes de F07 para la carga inicial (`f07-tarifas-acuerdos/plan-cerrado-f2-f07-ajustes-carga-inicial-2026-11-29.md`)».
4. **`D/contexto/decisiones.md`, nueva `DEC-084` (2026-11-29):** «**Cliente responsable y tarifa por tipo de mercancía.** El cliente del depósito es el responsable, no el importador; el importador es un intermediario que puede trabajar con varios clientes y solo decide el «Facturar a» (AF-123); en una exportación ese papel lo cumple el exportador. La tarifa del acuerdo y la base son por tipo de mercancía (catálogo en Configuración), no por producto; el tipo va en el depósito, uno por depósito, y lo asigna CE (Facturación también, desde «Depósitos»). El depósito es perecedero, para el cobro, si su tipo lo es. Precisa AF-112 y AF-125. Plan: `planes/sprint-11/f07-tarifas-acuerdos/plan-cerrado-f2-f07-ajustes-carga-inicial-2026-11-29.md`.»
5. **`D/contexto/convenciones-tecnicas.md` §4, tabla de políticas:** ninguna fila nueva (no hay políticas nuevas).
6. **`P07/` D14, nota al final** (sumado el 2026-11-29 con la respuesta del usuario a P4): «*Precisada por los ajustes de F07 (D48): sin configuración, el ciclo por omisión es `Days15`.*»

---

## 11. Prompts por parte

- Backend (BE-1 a BE-3): [prompt-f2-f07-ajustes-carga-inicial-backend-2026-11-29.md](prompt-f2-f07-ajustes-carga-inicial-backend-2026-11-29.md)
- Maquetación (FE-1, FE-2 y la revisión): [prompt-f2-f07-ajustes-carga-inicial-maquetacion-2026-11-29.md](prompt-f2-f07-ajustes-carga-inicial-maquetacion-2026-11-29.md)
- Integración (I (1) e I (2)): [prompt-f2-f07-ajustes-carga-inicial-integracion-2026-11-29.md](prompt-f2-f07-ajustes-carga-inicial-integracion-2026-11-29.md)
- T-1 bis: [prompt-f2-f07-ajustes-carga-inicial-t1-bis-2026-11-29.md](prompt-f2-f07-ajustes-carga-inicial-t1-bis-2026-11-29.md)

**Orden de lanzamiento:** BE-1 y FE-1 a la vez; BE-2 y FE-2; BE-3 (mientras el usuario revisa la maquetación); I (1) e I (2); T-1 bis. Después, F08 (D14).

---

## 12. Mensajes de commit sugeridos

- BE-1: `feat(tarifas): tipo de mercancía en el depósito y tarifas por tipo; una regla por depósito (DEC-080, F07 ajustes)`
- BE-2: `feat(facturacion): asignación de cliente y tipo, relación cliente–importador y vista de depósitos (DEC-080, F07 ajustes)`
- BE-3: `feat(terceros): plantilla de terceros e importación; hojas Importadores y Tarifas base (DEC-080, F07 ajustes)`
- FE-1: `feat(configuracion): tipos de mercancía e importar terceros con datos simulados (DEC-080, F07 ajustes)`
- FE-2: `feat(facturacion): depósitos con asignación de cliente y tipo, importadores del cliente y tarifas por tipo con datos simulados (DEC-080, F07 ajustes)`
- I (1): `feat(f07): ajustes de carga inicial integrados con el API; tipo y cliente sugerido en CE (DEC-080, F07 ajustes)`
- I (2): `feat(f07): menú, guardias y retiro de simulados de los ajustes de carga inicial (DEC-080, F07 ajustes)`

---

## 13. Integración (parte 3)

### 13.1 I (1) — Fuentes http, detalle de CE y casos

- Escribe las fuentes `*.http.ts` de los cuatro dominios y cambia su línea activa; las de `rates` que ya existen cambian el producto por el tipo.
- Cambia el detalle del depósito de CE (D33): sección «Mercancía», selector de cliente con `importerId` (el exportador en una exportación, D39), `merchandiseTypeId` al guardar, con su prueba.
- Pasa QA2-F07A-041 a 047 y 049 en el navegador con Playwright sin ventana, contra el API de la rama, con los usuarios de prueba de `Frontend/wms/README.md`, y la lista de `PI/` §3 sobre cada pantalla.

### 13.2 I (2) — Menú, guardias, retiro y fusión

- Menú (`menu-model.ts`): «Tipos de mercancía» en Configuración después de «Productos»; «Depósitos» en Facturación después de «Facturas». Pruebas del menú.
- Guardias: las rutas nuevas en `PATTERN` u `OUTSIDE`; `MAQUETACION_PAGES` vacía; `mocks/` de los cuatro dominios borrados (datos de prueba a `FT/fixtures/`).
- Aplica §10.1 (aprobado el 2026-11-29); copia los casos a `D/qa/` (§6).
- Pasa QA2-F07A-048, corre las compuertas de `PM/` §6.3 y fusiona con `--no-ff` en `fase-2` en los dos repos, con push.

### 13.3 Estado

**I (1): hecha el 2026-11-29.** FE `1889452` en `f2/f07-ajustes-carga-inicial` (sobre FE-2 `60fe577`), con push; el backend no cambió (`fe5ccb3`). `develop` y `fase-2` no avanzaron en ningún repo. QA2-F07A-041 a 047 y 049 en PASA en el navegador (Playwright sin ventana, API y frontend de la rama, usuarios de prueba de Facturación y de CE, datos ficticios); evidencias fuera de git, en la carpeta de notas de la sesión (`f07-ajustes-i1/`). Compuertas de `PM/` §6.3 salvo las de I (2): `Wms.Tests` 2976 → 2976 y `Wms.IntegrationTests` 1035 → 1035; `has-pending-model-changes` limpio; `yarn test` 986 → 992 (169 → 170 archivos) en verde; lint 301 → 301 errores (ninguno en archivos tocados); build 0.

- **Fuentes:** `merchandise-type.http.ts`, `stakeholder-import.http.ts`, `billing-deposit.http.ts` (los clientes con `GET stakeholder` e `importerId`, la alta con `stakeholder/quick`) y `customer-importer.http.ts` (los candidatos con `businessRolCode=IMPORTER,EXPORTER` e `isActive`), con su línea activa; `agreement-import.source.ts` vuelve a `agreementImportHttpSource`. `agreement.http.ts` y `service-rate.http.ts` ya hablaban el tipo desde FE-2; `F/features/rates/composables/catalog.queries.ts` deja de buscar productos (D37).
- **Detalle de CE (D33, D26, D39):** `DepositMainDataStage.vue` suma la sección «Mercancía» (`pi pi-box`) entre «Terceros» y «Pesos y valor CPI», con «Tipo de mercancía» (los activos, «Perecedero» en la línea secundaria, «+» con `MerchandiseTypeDialog`, que lo deja elegido). El selector «Cliente» pide los clientes con el tercero documental (el importador; el exportador en una exportación; ninguno en una inspección), muestra «NIT … · Trabaja con {tercero}» en los sugeridos y precarga el único sugerido al elegir o cambiar ese tercero con el cliente vacío (también tras su alta rápida); nunca cambia un cliente elegido ni precarga al abrir el depósito. «Guardar» envía `merchandiseTypeId`. Contratos: `depositDetailSchema` suma `merchandiseType` y `depositMainDataSchema`, `merchandiseTypeId` (opcional). Prueba: `FT/components/foreign-trade/DepositMainDataStage.spec.ts` (6 casos).
- **Notas de §8.1 a §8.5 aplicadas:** rótulos de auditoría «Tipo de mercancía» (`MerchandiseType`) e «Importador del cliente» (`CustomerImporter`) en `F/features/audit/utils/entity-labels.ts`, con su prueba; la descarga de terceros toma el nombre de `Content-Disposition` (`plantilla-terceros.xlsx`); la confirmación invalida `['stakeholders']`; la asignación invalida `['billing']` y `['foreign-trade']`; C-F07A-15 no cambia el simulador, que calcula con `formula-preview`; `forkliftVehicleType` no lo usa ninguna pantalla (la vista previa no muestra columnas por clave); la plantilla de acuerdos vuelve a la fuente real.
- **Casos:** 041 (crear Granos, Conservas y Frutas frescas; 409 del duplicado; editar; desactivar y activar; filtro por nombre). 042 (importación en Borrador sin cliente: al elegir Importador A se precarga Cliente A, con «Trabaja con Importador A»; el tipo «Hortalizas», creado con «+», queda elegido y guardado, y el API lo devuelve). 043 (contadores 15, 22 y 23 iguales a los del API; filtro por importador; el modal precarga Cliente A; «Guardado.» y el depósito sale de «Sin cliente»; en un confirmado con factura, «Guardado · factura del período recalculada.»). 044 (agregar y quitar en P-FAC-11, con su origen y el 409 del duplicado; guarda al momento). 045 («Tipo de mercancía» en lugar de «Producto» en el acuerdo y en la tarifa base; el simulador calcula; filtro por tipo). 046 (la vista previa muestra «Importadores», «Tarifas base» y «Nueva; crea el tipo «Frutas secas»»; el filtro de hoja trae las dos hojas nuevas; confirmar aplica 1 tarifa, 1 importador y 1 tipo). 047 (CE: pasos, «Nuevo», «Suma roles», «Sin cambios» y «Error», filtro por resultado, lo aplicado y el tercero nuevo en Terceros). 049 (exportación en Borrador: Exportador A precarga Cliente B, con «Trabaja con Exportador A»; en P-FAC-11 la sección lista los exportadores y la excepción de «Facturar a» por exportador se guarda).
- **Lista de `PI/` §3** en las ocho pantallas, en el navegador y con datos reales: Tipos de mercancía, Importar terceros, Depósitos de Facturación y su modal, P-FAC-11, el acuerdo del cliente con «Agregar tarifa», Tarifas de servicios, P-FAC-14 y el detalle de CE. Cumplen los puntos que aplican; la sección «Mercancía» sigue el patrón de las demás secciones de la etapa (14, 15, 17 y 18). No aplican 5, 12, 13 y 21. El 22 (menú) de las rutas nuevas queda para I (2).
- **Cambios frente al plan:** (1) las cinco fuentes, también la de la plantilla de acuerdos, no entran todavía a `INTEGRATED_SOURCES`: la guardia exige que su simulada ya no exista y las pruebas aún la usan; entran en I (2) al borrar `mocks/`. (2) `DepositClassificationDialog.spec.ts` y la prueba nueva fijan las fuentes simuladas con `vi.mock`, como las pruebas de F05. (3) En la prueba nueva el `QueryClient` usa `networkMode: "always"`, porque happy-dom no anuncia red.
- **Observaciones fuera de alcance:** (a) P-FAC-11 de un cliente sin configuración muestra el aviso global «No encontrado», aunque la página abre bien el formulario vacío (código de I-07 que esta rama no tocó: `useBillingConfiguration` toma el 404, pero el aviso del API ya salió). (b) En la vista de depósitos, con nombres largos, la tabla pasa unos píxeles del ancho a 1440 px y se desplaza en horizontal.
- **Datos que deja la QA en la base local** (ficticios): los terceros Cliente A, Cliente B, Importador A, Importador C, Exportador A y Exportador B; los tipos Granos, Conservas, Frutas frescas, Hortalizas y Frutas secas; la configuración y una tarifa de Cliente B; sus pares; y la exportación `2026EXP00002`, creada en Báscula sobre un ingreso abierto que no tenía operación. Lo compartido se devolvió por API: la tarifa base de prueba de Almacenamiento se borró, y los depósitos `2026BA00011`, `2026BA00012` y `2026BA00015` volvieron a su cliente, importador y tipo de antes.

**I (2): hecha el 2026-11-29.** FE `1a36fdc` en `f2/f07-ajustes-carga-inicial` (sobre I (1) `1889452`), con push; el backend no cambió (`fe5ccb3`). `develop` y `fase-2` no avanzaron en ningún repo. Fusión con `--no-ff` en `fase-2` y push: BE `582bb7f`, FE `17cb51f`. `fase-2` no pasa a `develop` (M8, M25). Compuertas de `PM/` §6.3 sobre el código final: `dotnet build` sin errores; `Wms.Tests` 2976 → 2976 y `Wms.IntegrationTests` 1035 → 1035, en verde; `has-pending-model-changes` limpio; `yarn test` 992 → 993 (170 → 170 archivos) en verde; lint 301 → 301 errores (ninguno en archivos tocados); build 0; ninguna carpeta `mocks/` en `F/features/` ni un import de ellas fuera de las pruebas.

- **Menú** (`F/components/layout/menu-model.ts`): «Depósitos» (`/billing/deposits`, icono `fa-box-archive`) en Facturación después de «Facturas», y «Tipos de mercancía» (`/admin/merchandise-types`, `fa-shapes`) en Configuración después de «Productos». Prueba nueva en `FT/unit/layout/app-menu.spec.ts` (orden y roles: Admin, CE y Facturación ven «Tipos de mercancía»; Admin y Facturación, «Depósitos»; Bodega, Vigilancia y Báscula, ninguna) y la de Facturación con «Depósitos».
- **Guardias:** `/admin/merchandise-types` y `/billing/deposits` en `PATTERN` de `FT/unit/guards/list-pattern-routes.ts`; `MAQUETACION_PAGES` vacía; las cinco fuentes (`merchandise-type`, `stakeholder-import`, `billing-deposit`, `customer-importer` y `agreement-import`) en `INTEGRATED_SOURCES` (`FT/unit/guards/mock-sources.spec.ts`).
- **Simulados:** borrados los `mocks/` de `administration`, `stakeholders`, `billing` y `rates`; las cuatro simuladas y sus datos que usan las pruebas pasan a `FT/fixtures/<dominio>/` (con sus imports por `~/features/…`), y las seis pruebas que las usaban (`merchandise-types`, `stakeholder-import`, `billing-deposits`, `customer-importers`, `DepositClassificationDialog` y `DepositMainDataStage`) las toman de ahí. Los comentarios de las cinco fuentes lo dicen.
- **§10.1 aplicado:** los puntos 1 a 3 en `P08/` (línea del menú de §13.2, QA2-F08-057 y la «Base» del encabezado), `DEC-084` en `D/contexto/decisiones.md`, ningún cambio en `D/contexto/convenciones-tecnicas.md` §4 (punto 5) y la nota a D14 de `P07/`. Los textos citados coincidían.
- **Casos:** QA2-F07A-001 a 024 y 041 a 049, con su resultado, en `D/qa/casos-qa2-f07-tarifas-acuerdos-2026-11-28.md` §3 «Ajustes para la carga inicial». QA2-F07A-048 en PASA en el navegador (Playwright sin ventana, API 5281 y frontend 3000 de la rama, usuarios de prueba de Facturación, CE, Bodega y Admin): Facturación ve Dashboard, Facturas, Depósitos, Depósitos pendientes y Pagos, y «Tipos de mercancía» después de «Productos»; CE ve «Tipos de mercancía» y por URL `/billing/deposits` llega a «Acceso Denegado»; Bodega no ve ninguna y por URL las dos van a «Acceso Denegado»; Admin ve las dos. Evidencias fuera de git, en la carpeta de notas de la sesión (`f07-ajustes-i2/`). Lista de `PI/` §3, punto 22 (menú de un nivel), cumple en las dos rutas.
- **Cambios frente al plan:** (1) `/admin/stakeholders/import` no entra a `PATTERN` ni a `OUTSIDE`: esas listas solo admiten rutas del menú (la guardia rechaza las que no lo están), y la página se abre desde «Importar terceros» de `/admin/stakeholders`, como `/rates/agreements/import`. (2) Los íconos del menú no estaban en el plan: se eligieron unos que no repiten el de su sección.
- **Pendiente:** T-1 bis (§14). Siguen las dos observaciones fuera de alcance de I (1) (el aviso «No encontrado» de P-FAC-11 sin configuración y el ancho de la tabla de depósitos), sin tocar.
- **Observaciones de I (1) corregidas el 2026-11-29**, a pedido del usuario («Sí, corrígelas»): FE `6f749c7` en `f2/f07-ajustes-carga-inicial`, fusionado en `fase-2` (`9fc7f04`), con push; el backend no cambió. (a) P-FAC-11 de un cliente sin configuración ya no muestra el aviso «No encontrado»: el 404 esperado de C-F07-02 se reclama (`claimApiError`) en `F/features/rates/composables/rates.queries.ts`, con su prueba (`FT/unit/rates/billing-configuration-query.spec.ts`); un tercero que no existe sigue avisando. (b) En Depósitos de Facturación, «Acciones» queda fija a la derecha al desplazar la tabla (propiedad opcional `stickyActions` de `AppDataTable`, que solo usa esta pantalla, con su prueba) y el mínimo de sus filtros baja de 7rem a 6rem (4,5rem los de lista): a 1440 px el desborde pasa de 88 px a 16 px, con todas las columnas a la vista; a ese ancho, la ayuda de los filtros «Documento» y «Cliente» se ve recortada. Verificado en el navegador a 1440 px y a 1280 px contra el API de la rama. `yarn test` 993 → 997 en verde, lint 301 → 301 errores (ninguno en archivos tocados), build 0.

---

## 14. Carga inicial de acuerdos otra vez (T-1 bis, después de I (2))

*El borrador de la plantilla de acuerdos de T-1 bis queda reemplazado por el de T-1 ter (plan de modelos, §14); la plantilla de terceros y las listas de depósitos de T-1 bis siguen vigentes.*

D10, con las reglas de D39 a D46 y D49 a D51 (§1.9). La corre un agente en un turno propio, con el backend local de `fase-2` ya con estos ajustes. **Todo lo que produce queda fuera de git**, en `db_legacy/trabajo/acuerdos/t1-bis/` (`DEC-007`); al hub solo llegan cifras. Reúsa lo que sirva de T-1 (la tabla de traducción de textos, los scripts), sin su lectura «cliente = importador».

### 14.1 Pasos

1. **Base de ensayo:** `wmsdb_t1_acuerdos` recreada con las migraciones de `fase-2` y la importación completa del legacy (los 12 CSV con `db_legacy/trabajo/staging-limpio/cargar-legacy.sh`), como T-1. `wmsdb` y el API de `:5281` no se tocan.
2. **Plantilla de terceros** (C-F07A-19), llena con: los 76 responsables como Cliente (tipo de documento CC si es un nombre de persona, NIT si es una empresa); los importadores de la hoja que no existen en el legacy, como Importador; las razones sociales en factura que no existen como tercero, como Cliente, marcadas para revisar (R4). El número de documento va en blanco; una columna extra al final, «Clave del borrador (no se importa)», lleva una clave (`T-001`…) y otra, «Revisar», el motivo. Un tercero que ya existe en el legacy y además es responsable sale con su número y suma el rol (D18). El importador de una fila sin responsable sale como Cliente e Importador (D41). Los responsables que solo salen de las hojas anteriores para un depósito activo entran como Cliente, marcados «propuesto de {año}» (D50). De la pestaña «EXPO»: los intermediarios como Cliente, los exportadores como Exportador y las razones sociales en factura que no existan, como Cliente y marcadas (D39).
3. **Completar NIT:** un script fuera de git (`completar-nit`) que, cuando Facturación llene los números en la plantilla de terceros, los copia por clave a la plantilla de acuerdos.
4. **Tipos de mercancía:** la lista de los 135 tipos de la hoja, normalizada (mayúsculas, tildes, espacios, plurales simples), con una propuesta de agrupación y la marca de perecedero de los 8 textos que dicen «perecederos» (D15: «Perecederos» sola no es un tipo; la fila va con «Perecedero: Sí» y el tipo que siga, o vacío). La columna se lee con D45 (modalidad, varios tipos en una celda, «Varios» y «Tanqueros») y D40 (dos tipos cuando la tarifa cambia con el tipo de vehículo); solo entran a la lista los tipos que llevan tarifa propia (D44).
5. **Plantilla de acuerdos** (C-F07A-16): «Clientes» por responsable (cliente = responsable, D1; el importador en las filas sin responsable, D41; el intermediario en la pestaña «EXPO», D39), con el ciclo que diga la hoja o, si no lo dice, el del legacy de sus importadores y 15 días sin dato, y los días de pago en 0, marcados (D43); «Importadores» con cada par responsable–importador de la hoja y cada par intermediario–exportador de «EXPO» (D39); «Facturar a» con la razón social en factura de cada par: general si es la misma en todas las filas del responsable, excepción por importador si cambia (AF-123), y lo mismo por exportador con la pestaña «EXPO», que no trae tarifas (D39); «Retenciones» como T-1, sin porcentaje; «Tarifas» con la traducción de T-1: la tarifa más repetida del responsable como general y las demás con el tipo o la modalidad de la columna «TIPO DE MERCANCIA» (D44, D45, D40), con lo que se resuelven los 6 conflictos de T-1; «Tarifas base» con el bloque «TARIFAS 2026» de la pestaña «Bascula» y el tarifario `NUEVAS TARIFAS 2026.xlsx`, con las siete clases de fila de D49 e «IVA del servicio (%)» 19 en Báscula, Guía de salida y Papelería (D17, D30, D46); la base de inspección va marcada. Las tarifas de clientes del tarifario se cruzan con las de la hoja 2026 y las diferencias van al informe.
6. **Depósitos activos con cliente propuesto:** los 133 depósitos migrados activos, con su importador, el cliente propuesto (el responsable de la hoja para ese importador: uno → propuesto; varios → «elegir» con la lista; ninguno en la hoja 2026 → el de la hoja 2025 o de las anteriores, como «propuesto de {año}» (D50); en ninguna hoja → «sin propuesta») y el tipo propuesto (por el nombre del producto, cuando coincide con un tipo de la lista).
7. **Validación:** en la base de ensayo, la vista previa de terceros (C-F07A-20) con una copia que lleva números provisionales, para validar el resto de la fila; y la de acuerdos (C-F07A-17) con la misma copia. Cuenta los resultados por tipo y por hoja. No confirma nada.
8. **Entrega:** en `db_legacy/trabajo/acuerdos/t1-bis/`: `borrador-terceros-2026.xlsx`, `borrador-acuerdos-2026.xlsx`, `tipos-de-mercancia-propuestos.csv`, `depositos-activos-cliente-propuesto.csv`, el informe y los scripts. El informe lista además las filas marcadas (ciclo, empates de D44, base de inspección, agrupación bajo «Granos» y «Tanqueros»), las diferencias con el tarifario y los pendientes conocidos de §1.10. En §14.2, solo cifras.

### 14.2 Estado

**T-1 bis: hecha el 2026-11-29.** Sobre `fase-2` (BE `582bb7f`, con la fusión de I (2); la copia de trabajo en `f2/f07-ajustes-carga-inicial` `fe5ccb3`, con el mismo árbol), sin cambios de código ni de ramas. Todo lo producido queda fuera de git, en `db_legacy/trabajo/acuerdos/t1-bis/` (`DEC-007`): `borrador-terceros-2026.xlsx`, `borrador-acuerdos-2026.xlsx`, `tipos-de-mercancia-propuestos.csv`, `depositos-activos-cliente-propuesto.csv`, el informe (`informe-t1-bis-carga-inicial-2026.md`), `completar-nit.sh` (paso 3) y los scripts (reúsan la traducción y la lectura de T-1). Aquí, solo cifras. **Parte 3 cerrada.**

- **Base de ensayo:** `wmsdb_t1_acuerdos`, recreada con `dotnet ef` (borrada y con las migraciones de `fase-2`) y la importación completa del legacy (12 CSV v4 con `cargar-legacy.sh`: hashes 12 de 12, cada firme igual a su simulación, conciliación de los 133 registros en Ok). API propio en `:5284`, apagado al terminar; `wmsdb` y el API de `:5281` no se tocaron. No se confirmó ninguna importación. La base queda.
- **Terceros** (C-F07A-19): 260 filas, 236 nuevas con el número en blanco y 24 de terceros que ya existen (con su número). Roles marcados: Cliente 128, Importador 104, Exportador 46. Clientes del borrador: 103 (76 responsables de la hoja 2026, 8 importadores de filas sin responsable por D41, 16 intermediarios de «EXPO» por D39 y 3 responsables que solo salen de hojas anteriores por D50). **Vista previa** (C-F07A-20) con números provisionales: 260 válidas (236 «Nuevo», 20 «Suma roles», 4 «Sin cambios») y 0 errores; tal cual, los 236 nuevos dan «Falta «Número de documento».».
- **Tipos de mercancía:** 136 textos distintos (sin el vacío) y 133 después de normalizar; 8 dicen «perecederos». Entran al catálogo 29 tipos: los que llevan tarifa propia (D44), 6 de ellos por tipo de vehículo (D40), con «Granos» y «Tanqueros» (D49); ninguno perecedero, porque las mercancías perecederas son la tarifa general de su cliente.
- **Plantilla de acuerdos, filas por hoja:** Clientes 103, Importadores 250, Facturar a 117, Retenciones 47 (sin porcentaje), Tarifas 111 y Tarifas base 14 (las siete clases de D49: 3 precios base con «IVA del servicio» 19, 5 de montacargas, 1 de importación, 2 de exportación e inspección, 1 de perecederos, 1 de «Granos» y 1 de «Tanqueros»; el bloque «TARIFAS 2026» y el tarifario coinciden en los 9 valores comunes).
- **«Facturar a»:** 59 generales y 117 excepciones por importador o exportador. **Pares:** 199 cliente–importador y 51 cliente–exportador (10 con el mismo tercero como cliente e importador).
- **Ciclo por cliente (D43):** de la hoja 5, del legacy de sus importadores 47 y sin dato (15 días) 51; 55 marcados; los días de pago en 0 en los 103, marcados.
- **Tarifas:** 71 generales, 37 por tipo o modalidad y 3 de Báscula $0; 8 clientes con empate (D44, marcados); 0 ámbitos en conflicto (los 6 conflictos de T-1 quedan resueltos por tipo o por tipo de vehículo). **Textos:** 58; traducidos 49 y no traducidos 9 (11 filas), por los mismos motivos de T-1. Además, 2 filas cuya modalidad viene en la columna del importador y no en «TIPO DE MERCANCIA» quedan fuera de «Tarifas» (no encajan en D45) y van al informe.
- **Retenciones:** 47 (30 Retención en la fuente, 14 ReteICA y 3 ReteIVA), sin porcentaje.
- **Vista previa de acuerdos** (C-F07A-17): con los números provisionales, 38 válidas y 604 con error: 560 «El NIT … no existe» y 44 «no tiene el rol Cliente», todos porque la plantilla de terceros no se confirmó. Con una copia que cambia cada tercero nuevo por un tercero migrado que el borrador no usa (solo para validar el resto de la fila): 598 válidas (Tarifas 111 y Tarifas base 14 «Nueva», Importadores 220, Facturar a 112, Retenciones 47 y Clientes 94) y 44 con error, todos «no tiene el rol Cliente» de terceros a los que la plantilla de terceros suma ese rol; crea 29 tipos.
- **Tarifario (D49):** de sus 26 líneas de clientes, 24 tienen un texto de la hoja 2026 con el mismo valor y 2 no; en 6 de ellas y en 3 líneas de la base, el texto de la hoja no dice «IVA incluido» y el tarifario trae ese valor con IVA. **Corregido con D51** (2026-11-29): 10 textos (44 filas de la hoja) pasan a «IVA incluido: Sí» y 2 (3 filas), cuya fórmula mezcla el valor con un porcentaje «+ IVA», pasan el valor a neto; en el borrador cambian 40 tarifas (37 y 3), marcadas en «Revisar». Ninguna tarifa general ni empate de D44 cambia, y las cifras de las tarifas y de las vistas previas siguen iguales (corridas otra vez sobre el borrador corregido). El informe ya no deja diferencias de IVA sin explicar.
- **Depósitos migrados activos:** 128 (los 133 registros del legacy; 5 son un segundo producto del mismo depósito). Cliente propuesto de la hoja 2026: 56, y 1 para elegir; «propuesto de 2025»: 46, y 9 para elegir; «propuesto de 2023-2024»: 2, y 1 para elegir; de 2022: 0; sin propuesta: 13. Con tipo propuesto: 22. Frente al cruce aproximado de D50, 43 depósitos más salen de la hoja 2025: son de un solo importador, que esa hoja escribe sin un espacio.
- **Lecturas aplicadas** (`DEC-002`): la tarifa general lleva la modalidad cuando todas sus filas traen la misma; un importador que es un texto de relleno («VARIOS», «EXPORTACIONES»…) no es un tercero y la fila va sin par; «/ EXPORTADOR» en la celda del importador lo hace exportador.
- **Lo que completa o confirma Facturación** antes del despliegue final (`PM/` §7.3, en el orden de D47): los números de documento de los 236 terceros nuevos (revisando antes los marcados como posible tercero del legacy) y luego `completar-nit.sh`; los porcentajes de las 47 retenciones; el ciclo, los días de pago y la preferencia marcados; la base de inspección por vehículo; si el montacargas va con IVA incluido (el bloque no lo dice: va como neto); la agrupación bajo «Granos» y «Tanqueros»; crear los tipos perecederos que quiera cobrar con la base de perecederos; el cliente de los 72 depósitos propuestos de hojas anteriores, para elegir o sin propuesta; los 8 empates, las 13 filas fuera de «Tarifas» y las diferencias con el tarifario; y los pendientes conocidos de §1.10.
