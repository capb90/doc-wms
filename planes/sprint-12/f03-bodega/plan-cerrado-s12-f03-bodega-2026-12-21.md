# Plan cerrado — Sprint 12 · f03 Bodega

> **Fecha:** 21 de diciembre de 2026. **Estado:** Aprobado por el usuario el 2026-12-21.
> **Origen:** `DEC-126`; plan maestro de implementación (`planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md`, `DEC-127`), fila f03 de §2, choques de §2.1, M-202, M-203, M-215, M-216, M-219 y S9; RQ-215 a RQ-218; AF-221 a AF-231 y AF-253 (`levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md` §2.3); diseños aprobados del lienzo «Sprint 12 · Rediseños de la fase 2», página «2.3 Bodega» (`#artboard-Main`, `#artboard-RecepcionUnidades`, `#artboard-Salida`; AF-228); respuesta del usuario a este plan (2026-12-21, D7).
> **Base:** BE `develop` `d1aa6413` · FE `develop` `1c9ef2b5` (con f01 y f02) · docs `main` `758f885`. Rama: `s12/f03-bodega` en los dos repos.
> **Partes:** BE · FE · I. **Migraciones:** ninguna (D3). **Lote:** L2 (`v1.0.0-rc.11`), con f04, f05 y f06. f03 es el primero del lote en fusionarse; nadie del L2 entra a `develop` antes de que el L1 esté en staging como `v1.0.0-rc.10` (M-203; plan maestro §4).
> **Rutas:** relativas a `code_workspace/`. Prefijos: `B/` = `Backend/wms-api/`; `F/` = `Frontend/wms/app/`; `FT/` = `Frontend/wms/test/`; `D/` = `docs/`; `A/` = el análisis (`D/levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md`). Cada cita `archivo:línea` se confirmó con grep en la base de arriba.

---

## 0. Instrucciones para el ejecutor

- **Lecturas mínimas:** `D/README.md`, el `AGENTS.md` de tu repo, `D/procesos/flujo-de-trabajo-agentes.md`, del plan maestro §1, §5 y §6, y de este plan §0, §2, §3 y la fila de tu fase en §9. El resto, por secciones, cuando tu fase lo cite.
- **Rama y git (§5.2 del plan maestro):** `s12/f03-bodega` sale de `develop`. Al empezar cada fase, `git fetch` y fusiona `develop` en la rama. La rama puede avanzar antes de que el L1 esté en staging; **la fusión en `develop` espera a `v1.0.0-rc.10`** (M-203).
- **Citas:** antes de editar, confirma con grep cada `archivo:línea` que use tu fase. Si solo cambió el número de línea, sigue y anótalo en el registro; si el código cambió de forma, **detente y pregunta** con todas las dudas en un solo mensaje.
- **Migraciones:** este frente no lleva (D3). Si una fase cree necesitar una, se detiene y pregunta. `dotnet ef migrations has-pending-model-changes` debe seguir limpio.
- **`DEC-002`:** si un caso borde choca con una Dn, gana la Dn; se aplica y se menciona en una línea.
- **Sin credenciales ni datos de personas reales** en código, pruebas, informes ni commits (`DEC-007`). Las placas, los conductores y los depósitos de los casos QA son inventados.
- **Staging:** no se toca. El despliegue del L2 lo hace la sesión que orquesta, con el «sí» del usuario.

## 1. Estado actual

### 1.1. Firma del conductor (RQ-215, AF-221, AF-231)

| Capa | Hoy | Cita |
| --- | --- | --- |
| Columnas | `signature_driver` es `text` y admite vacío en las dos tablas | `B/Wms.Infrastructure/Persistence/Configurations/Warehouse/GoodsExitConfiguration.cs:23` y `ReceptionLogConfiguration.cs:16` (`.IsRequired(false)`); snapshot `B/Wms.Infrastructure/Migrations/AppDbContextModelSnapshot.cs:5906`, `:6283` (sin `IsRequired`) |
| Entidades | `string? SignatureDriver` | `B/Wms.Domain/Entities/Warehouse/ReceptionLog.cs:14`; `B/Wms.Domain/Entities/Warehouse/GoodsExit.cs:47` |
| Ejecutar salida (`POST exits/{id}/loading`, `WarehouseAccess`) | **400 «La firma del conductor es obligatoria.»** con la firma vacía, antes de buscar la salida; después pasa `request.SignatureDriver!` | `B/Wms.Application/Exits/Commands/RegisterExitLoadingCommand.cs:56-57`, `:113`; ruta en `B/Wms.Api/Controllers/v1/ExitsController.cs:185-193` |
| `GoodsExit.RegisterLoading` | El parámetro `signatureDriver` es `string` (no admite nulo) | `GoodsExit.cs:172`, `:177` |
| Recepción física y directa | El backend ya guarda vacía la firma que llega vacía; el validador no la exige | `B/Wms.Application/Warehouse/Commands/Reception/CreateReceptionCommandHandler.cs:166`; `CreateReceptionWithoutWeighbridgeCommandHandler.cs:170`; `CreateReceptionCommandValidator.cs` |
| Comentarios desactualizados | Dicen «(requerida)» | `B/Wms.Api/Controllers/v1/WarehouseController.cs:536`; `B/Wms.Application/Warehouse/Commands/Reception/README.md:38`, `:59`, `:166` |
| Pruebas que fijan el 400 | Una con id aleatorio que espera el 400 de la firma antes del 404; otra que manda la firma nula | `B/Wms.IntegrationTests/Security/AuthorFromTokenTests.cs:41-56`; `B/Wms.IntegrationTests/Exits/GoodsExitFlowTests.cs:531-532` |
| Formulario de la recepción física | `SIGNATURE_REQUIRED` («La firma del conductor es requerida.») en `validateReception` | `F/features/warehouse/utils/reception-form.ts:17`, `:113`; asterisco en `F/features/warehouse/components/ReceptionDialog.vue:330` |
| Formulario de la recepción directa | El mismo error en `validateDirectReception`; asterisco y etiqueta «Pendiente» | `reception-form.ts:201`; `F/pages/warehouse/receptions/direct/[entryLogId].vue:348-349` |
| Ejecutar salida (FE) | Error de la firma en `loadingErrors` y en el esquema Zod; asterisco | `F/features/exits/utils/exit-loading.ts:100`; `F/features/exits/contracts/exit.ts:161`; `F/features/exits/components/ExitLoadingDialog.vue:276-289` |

**Conclusión:** la firma ya es opcional en la recepción física y en la directa del backend; solo Ejecutar salida la exige. No hace falta migración.

### 1.2. «Sin firma» (RQ-215)

- **Detalle de la recepción:** la sección «Firma y fotos» queda vacía con «Sin firma ni fotos.» solo si no hay ninguna de las dos; con fotos y sin firma no dice nada de la firma (`F/features/warehouse/components/ReceptionDetail.vue:131-142`). El dato llega en `signatureDriver` (`B/Wms.Application/Warehouse/Common/DTOs/ReceptionDetailDto.cs:22`).
- **Detalle de la salida:** el bloque del cargue muestra Cargue, Registró, Cuadrilla, Fotos y Observación, sin la firma (`F/features/exits/components/ExitDetail.vue:199-205`). `ExitLoadingDto` no trae la firma (`B/Wms.Application/Exits/Common/ExitDtos.cs:96-102`; se arma en `B/Wms.Application/Exits/Common/ExitReader.cs:232-240`).
- **Trazabilidad › camión:** el backend ya manda `photos` y `signed` de la recepción y del cargue de cada salida (`B/Wms.Application/Traceability/GetTraceabilityTruck.cs:302-303`, `:378-379`, `:409-410`, `:522-523`; DTO `TraceabilityDtos.cs:135-136`; esquema `F/features/traceability/contracts/traceability.ts:132-133`). La recepción pinta «Fotos y firma» con `photosText`, que da «—» si no hay fotos ni firma (`F/features/traceability/utils/truck-file.ts:218-222`, `:256`). El cargue de la salida no tiene ese campo (`truck-file.ts:264-290`).

### 1.3. La marca «sobre el vehículo» (RQ-216, AF-226, AF-253)

- **Historial de recepciones:** etiqueta «Sobre vehículo» en la celda de la mercancía (`F/pages/warehouse/receptions/history.vue:149`, con su comentario en `:144`). La columna de estado ya muestra «Anulada» (f01, D39).
- **Textos de la marca en Bodega** (los que f03 lleva al helper, D8): interruptor «Queda sobre el vehículo» y pie «Sobre vehículo» (`ReceptionDialog.vue:294`, `:121`); «Ubicación: Sobre vehículo» (`F/features/warehouse/components/ReceptionProductRows.vue:128`); recepción directa (`direct/[entryLogId].vue:308-309`); detalle de la recepción (`ReceptionDetail.vue:48`, `:103`).
- **Textos que no son de f03** (f05 los cambia, M-219): CE (`F/features/foreign-trade/components/DepositWarehouseStage.vue:77`, `:138-147`), tarifas (`F/features/rates/utils/formula-form.ts:119`, `:158`; `formula-guide.ts:92-96`, `:199`), Facturación (`F/features/billing/utils/line-calculation.ts:127`) y Ubicaciones (`F/pages/admin/locations/index.vue:172`).
- **Backend:** con el interruptor, todos los productos van a `WarehouseLocation.OnVehicleId` (`B/Wms.Application/Warehouse/Commands/Reception/ReceptionRules.cs:35-44`). La ficha del QR ya lista esa ubicación como las demás (`GetDepositSheetHandler.cs:275-286`); f03 no la cambia.

### 1.4. Recepción física (RQ-217)

- `ReceptionDialog.vue` (413 líneas): encabezado con «Pendiente», reloj y «Vehículo: … • Pesaje: … • Depósito …» (`:203-215`); recuadro de información con conductor, transportadora, declarado, peso físico neto, stock y «Tipo de vehículo» (`:221-263`); productos con unidades de carga (casillas, `:272-284`) o con el interruptor y `ReceptionProductRows` (`:286-300`); observaciones y cuadrilla (`:306-322`); «2 · Firma del conductor *» (`:328-340`); «3 · Fotos» con `PhotoUploader` (`:342-345`); pie con «Cancelar», el resumen y «Completar recepción», habilitado salvo al enviar (`:349-355`). Lo usa `F/pages/warehouse/receptions/index.vue:161`.
- `ReceptionProductRows.vue` (148 líneas) lo comparte la recepción directa (modo «Copiar (N)»): «Cantidad descargada (máx. N)», `InputNumber`, ubicación con «Nueva posición» y «Capacidad».
- Reglas del formulario: `quantityHint` ya da «Coincide», «Faltan n» y «Supera» (`reception-form.ts`); `receptionRowsFor` precarga lo declarado de la entrada; las unidades de carga exigen todas confirmadas (`:103`). Los errores se marcan después del primer intento (`ReceptionDialog.vue:108-111`).
- Contrato: el producto pendiente no trae el N.º (`B/Wms.Application/Warehouse/Common/DTOs/PendingFromWeighbridgeDto.cs:43-51`, armado en `GetPendingFromWeighbridgeHandler.cs:180-188`; `F/features/warehouse/contracts/reception.ts:18-25`); el producto de la unidad de carga tampoco (esquema `F/features/warehouse/contracts/reception-deps.ts:9-35`, con `.loose()` (`B/Wms.Application/Warehouse/Common/DTOs/CargoUnitDto.cs:7-18`, `:56-66`); endpoint `GET warehouse/warehouse-storages/{id}/cargo-units`, `WarehouseController.cs:79`, que CE usa también en `F/features/foreign-trade/services/deposit.http.ts:59`). `Product.Number` existe (`B/Wms.Domain/Entities/Product/Product.cs:17`).

### 1.5. Ejecutar salida (RQ-218)

- `ExitLoadingDialog.vue` (418 líneas, ancho `72rem`): encabezado «Ejecutar salida» + «Listo para despacho» + «Salida N · Complete los datos de la salida» (`:152-164`); mensajes de la guía (vigente con «Ver guía» y «Verificada», inspección, sin guía; `:174-197`); aviso global de lo ubicado (`:199-204`); recuadro «Información de la orden» con cliente, placa, conductor y la tabla de ítems con «Cargar todo» (`:206-246`); a la derecha cuadrilla, observaciones (250), «Firma *» y fotos (`:248-300`); pie «Total a despachar» y «Ejecutar salida» verde, `:disabled="busy || blocked"`, con `blocked` = sin guía vigente (`:114`, `:325`). Lo usa `F/pages/warehouse/exits/index.vue:133`.
- `exit-loading.ts`: filas, `loadAll`, `totalToDispatch`, `rowGuideText`, `placedPercent`, `placementNotice`, `exitGuideGate` y `loadingErrors` (cantidad de 0 a la guía, firma, observaciones). Al ejecutar, si lo cargado difiere de la guía, avisa a CE (`ExitLoadingDialog.vue:134`).
- Contrato: `ExitLineDto` trae depósito, embalaje, cantidad y `placedQuantity`, sin el N.º del producto (`ExitDtos.cs:58-76`; `exit.ts:17-26`); el vehículo trae `vehicleTypeName` y los depósitos el cliente (`exit.ts:48`, `:54-56`).

## 2. Decisiones

| # | Decisión | Fuente |
| --- | --- | --- |
| D1 | **Firma opcional en Ejecutar salida.** Se quita el 400 de `RegisterExitLoadingCommand.cs:56-57`; una firma vacía o en blanco se guarda como `null` (como la recepción, `CreateReceptionCommandHandler.cs:166`). `GoodsExit.RegisterLoading` recibe `string? signatureDriver`. Las demás validaciones del cargue no cambian | RQ-215 (2.º); AF-221; M-216 |
| D2 | **Recepción física y directa: el backend no cambia de regla** (ya guarda vacía la firma). Se corrigen los comentarios que dicen «requerida» (§1.1) y se agregan pruebas que lo fijan | RQ-215 (1.º); AF-231 |
| D3 | **Sin migración.** Las dos columnas `signature_driver` ya admiten vacío en la configuración y en el snapshot (§1.1). Responde la pregunta de §7 del plan maestro | Plan maestro §7 (f03) |
| D4 | **La salida devuelve su firma.** `ExitLoadingDto` suma al final `string? SignatureDriver` (la imagen en data URL, como `ReceptionDetailDto.SignatureDriver`), en `GET exits/{id}` y en la respuesta de `POST exits/{id}/loading`. Las listas de salidas no la traen | RQ-215 (4.º): «muestra la firma o «Sin firma»» |
| D5 | **Detalle de la recepción:** «Firma y fotos» muestra la firma o el texto «Sin firma», y las fotos o «Sin fotos». Sin las dos, sigue el vacío «Sin firma ni fotos.» | RQ-215 (3.º) |
| D6 | **Detalle de la salida:** el bloque del cargue suma «Firma»: la imagen (como en la recepción) o «Sin firma» | RQ-215 (4.º); AF-221 |
| D7 | **Trazabilidad, en la recepción y en el cargue de la salida.** «Fotos y firma» dice «n fotos · firmado» o «n fotos · sin firma» (con 0, «Sin fotos · sin firma») en cuanto la recepción o el cargue se hicieron (o la recepción se anuló); «—» solo mientras están pendientes. El cargue de la salida suma ese campo; la salida de patio no (no lleva firma). Solo frontend: el contrato ya trae `photos` y `signed`. **Respuesta del usuario (2026-12-21):** «Sí, en las dos (Recomendada)» | RQ-215 (5.º); AF-221 («que se guarde en la trazabilidad o en el detalle de la salida del depósito que no se hizo firmar») |
| D8 | **Un solo helper de la marca:** `F/features/warehouse/utils/on-vehicle-text.ts` con el texto de hoy: `ON_VEHICLE_SWITCH_LABEL` = «Queda sobre el vehículo», `ON_VEHICLE_LOCATION_LABEL` = «Sobre vehículo» y `ON_VEHICLE_SWITCH_HINT` = «Activo: la ubicación de todos los productos es «Sobre vehículo».». Lo usan el modal de la recepción física, `ReceptionProductRows.vue`, la recepción directa y el detalle de la recepción. Ningún otro archivo de Bodega escribe la marca. f05 cambia este helper y los textos de §1.3 que no son de f03 (M-219). El interruptor del diseño dice «La mercancía queda sobre el vehículo»; se usa el texto de hoy porque f05 lo reemplaza en el mismo lote | Plan maestro §2.1; M-219; prompt del planificador |
| D9 | **Historial sin la etiqueta.** Se quita la etiqueta de `history.vue:149` y se ajusta el comentario de `:144`. `staysOnVehicle` sigue en el contrato y el dato no cambia; el detalle, CE, Facturación y «¿Cómo se calculó?» conservan la marca | RQ-216; AF-226; S9 |
| D10 | **Validaciones que no cambian** (`A/` §2.3 d, regla 8): al menos un producto con cantidad mayor que cero; no superar lo declarado del camión; ubicación obligatoria salvo con el interruptor; todas las unidades de carga confirmadas; cantidad cargada de 0 a la de la guía; observaciones (500 en la recepción, 250 en la salida); hasta 5 fotos. Solo sale la firma. Los mensajes del backend no cambian | `A/` §2.3 d; AF-229 |
| D11 | **Pie de los dos modales (AF-229).** La acción queda habilitada (salvo al enviar y, en la salida, sin guía vigente). El pie dice en vivo lo primero que falta, con «y n más» si hay más: «Falta: cantidad de {producto}», «Falta: ubicación de {producto}», «Falta: n unidad(es) por confirmar», y para lo que no es un faltante, «Revise: {producto} supera lo declarado». Sin faltantes, el resumen corto («Total a recibir: n» con las ubicaciones, o nada en la salida). Al pulsar con faltantes no se envía nada: se marcan los campos (borde rojo y el mensaje debajo, como hoy) y se lleva la vista al primero | RQ-217 (último criterio); RQ-218 (último); AF-229 |
| D12 | **Recepción física como `#artboard-Main`.** Ancho 840 px. Encabezado: título, «Pendiente» y el reloj; la placa en `VehiclePlateTag size="large"`; una línea «conductor · transportadora · n kg neto · Depósito N» (sin el dato que falte). Sin el recuadro de información: ni peso del manifiesto, ni stock, ni hora del pesaje. **Paso 1 «¿Qué se descargó?»:** «Tipo de vehículo (opcional)» y el interruptor; una tarjeta por producto (componente nuevo `ReceptionProductCard.vue`) con «N.º · Nombre», el embalaje en etiqueta y «Declarado: n»; dos columnas: «Cantidad recibida *» con − y + de uno en uno (se puede escribir), que empieza en lo declarado y lleva la ayuda de `quantityHint` («✓ Coincide con lo declarado», «Faltan n frente a lo declarado», «Supera lo declarado en n»), y «Ubicación en bodega *» con el select, el «+» de alta rápida (nombre accesible «Nueva posición para {producto}») y «Capacidad: n kg». **Paso 2 «Evidencias (opcional)»:** dos recuadros punteados, «Firma del conductor · Capturar» (abre el panel de firma de hoy; con firma, la imagen y «Limpiar») y «Fotos de la mercancía · n / 5» (el `PhotoUploader` de hoy). Debajo, «+ Observación» y «+ Cuadrilla de descargue»: botones de texto que abren su campo, que ya no se cierra | RQ-217; AF-222 a AF-227, AF-230 |
| D13 | **Con el interruptor activo, la ubicación no desaparece** (PI-17): el select queda deshabilitado con el texto del helper, sin asterisco, y el «+» deshabilitado; la «Capacidad» no se muestra | PI-17; `ReceptionRules.cs:35-44` |
| D14 | **Con unidades de carga, como `#artboard-RecepcionUnidades`:** sin el interruptor; una tarjeta por unidad con «{Tipo} {placa}», la línea de sus productos («N.º · Nombre · cantidad Embalaje», separados por coma) y el interruptor «Recibida completa» (PI-26, nombre por `aria-labelledby`). Reemplaza las casillas. El pie dice «Falta: n unidad(es) por confirmar» | RQ-217 (unidades); AF-227 |
| D15 | **Ejecutar salida como `#artboard-Salida`.** Ancho 1008 px. Encabezado «Despacho · Salida N» con «Listo para despacho»; la placa en `VehiclePlateTag size="large"` con el tipo de vehículo; a la derecha, con guía vigente, la etiqueta verde «✓ Guía N verificada» y el botón «Descargar» (la acción de «Ver guía» de hoy); en inspección y sin guía, los mensajes de hoy en ese lugar. Línea «conductor · Clientes: A, B» («Cliente:» con uno; sin clientes, sin esa parte). **Paso 1 «¿Qué se cargó?»** con «n productos · n con aviso» a la derecha (sin avisos, solo «n productos»); una tarjeta por línea con «N.º · Nombre», «{Embalaje} · Depósito N», «Cantidad cargada *» vacía con «de N» y el botón «Todo»; si lo ubicado es menor que la cantidad, el aviso: «Las {n} {embalaje} no tienen ubicación en bodega» (nada ubicado) o «{n} de {m} {embalaje} no tienen ubicación en bodega» (parcial). Se quitan el aviso global de lo ubicado, el recuadro «Información de la orden» y «Cargar todo». **Paso 2 «Evidencias (opcional)»** como en la recepción; «+ Observación» y «+ Cuadrilla que cargó». **Pie:** «Cancelar», el estado de D11 y el botón verde «Despachar {resumen}»: lo cargado sumado por embalaje en el orden de las líneas, «300 sacos · 0 cajas» (el nombre del embalaje en minúscula; sin embalaje, «unidades»). Se deshabilita solo al enviar o sin guía vigente. El aviso de «difiere de la guía» después de ejecutar no cambia | RQ-218; AF-228, AF-229 |
| D16 | **Recepción directa:** solo la firma opcional (sin asterisco, «Firma del conductor (opcional)», etiqueta «Capturada» o «Sin firma» en gris) y los textos del helper. No se rediseña | AF-231; RQ-215 (1.º) |
| D17 | **El N.º del producto en el contrato.** `productNumber` (`int?`) se suma al final de `PendingReceptionProductDto`, `CargoUnitProductDto` y `ExitLineDto`, de `Product.Number`. Las tarjetas lo muestran con `productOptionLabel` («N.º · Nombre»; sin N.º, el nombre) | PI-22; `DEC-119`; diseños de 2.3 |
| D18 | **Responsive:** a 375 px los dos modales ocupan la pantalla (como hoy), las dos columnas de cada tarjeta pasan a una en el mismo orden (cantidad, luego ubicación), los recuadros de evidencias se apilan y el pie se parte en dos filas (el estado arriba, los botones abajo), sin desplazamiento horizontal | §6.3 del plan maestro; PI-14 |
| D19 | **Cómo compara la I con el diseño:** abre cada artboard con la herramienta de artifacts (solo lectura) y la pantalla real a 1440 px; revisa la lista de elementos de §7.1 (orden, textos, jerarquía y estados) y adjunta las dos capturas lado a lado en `evidencias/`. A 375 px, D18. Los colores y tamaños salen del tema de la app (`patrones-de-interfaz.md`), no del lienzo | Plan maestro §6.3; feedback del usuario sobre diseños con los estilos de la app |
| D20 | **Sin cambios de permisos ni de roles** | `DEC-005` |
| D21 | **Sin datos:** las recepciones y salidas ya firmadas siguen igual; las sin firma quedan como «Sin firma» | S9 |

### 2.1. Patrones de interfaz por pantalla

| Pantalla | Reglas que aplica | Excepciones |
| --- | --- | --- |
| Bodega › Recepción › Recepción física (con y sin unidades) | PI-06 (placa grande), PI-17 (D13), PI-20, PI-21, PI-22 (D17), PI-26 (interruptores), PI-30 (números es-CO), PI-32 (mismo pie y evidencias que la salida) | Ninguna |
| Bodega › Salidas › Ejecutar salida | PI-06, PI-20, PI-21, PI-22, PI-30, PI-32 | Ninguna |
| Bodega › Recepción › Historial | PI-05 (sin la etiqueta), PI-20 | Ninguna |
| Recepción directa | PI-17, PI-20, PI-26 | Ninguna |
| Detalle de la recepción y detalle de la salida | PI-20, PI-32 (la firma igual en los dos) | Ninguna |
| Trazabilidad › camión | PI-20 | Ninguna |

## 3. Contrato

### 3.1. Índice

| ID | Endpoint | Cambio |
| --- | --- | --- |
| C12-F03-01 | `POST exits/{id}/loading` | Modificado, comportamiento: sin firma ya no responde 400; guarda `null` (D1) |
| C12-F03-02 | `GET exits/{id}` (y la respuesta de C12-F03-01) | Modificado, aditivo: `loading.signatureDriver` (D4) y `lines[].productNumber` (D17) |
| C12-F03-03 | `GET warehouse/pending-from-weighbridge` (`WarehouseController.cs:247`) | Modificado, aditivo: `products[].productNumber` (D17) |
| C12-F03-04 | `GET warehouse/warehouse-storages/{id}/cargo-units` (y el de CE que usa el mismo DTO) | Modificado, aditivo: `products[].productNumber` (D17) |
| C12-F03-05 | `POST warehouse/receptions` y `POST warehouse/receptions/without-weighbridge` (`WarehouseController.cs:177`, `:200`) | Sin cambio de forma ni de regla; se fija con pruebas que la firma vacía se acepta y el detalle devuelve `signatureDriver: null` (D2) |

Ninguno cambia de política.

### 3.2. Fichas

**C12-F03-01 · POST exits/{id}/loading (modificado)**
- **Política:** `WarehouseAccess` (sin cambio).
- **Petición:** sin cambio; `signatureDriver` puede ser `null`, vacío o faltar.
- **Respuesta:** la de hoy (`exitLoadingResultSchema`), con C12-F03-02.
- **Errores:** los de hoy menos «La firma del conductor es obligatoria.». Con un id que no existe, 404.

**C12-F03-02 · GET exits/{id} (modificado)**
```jsonc
{
  // … sin cambio …
  "lines": [{ "id": "…", "productName": "Arroz blanco", "productNumber": 101 /* nuevo, null sin N.º */, "packaging": "Sacos", "quantity": 300, "placedQuantity": 300 /* … */ }],
  "loading": { "loadedAt": "…", "loadedByName": "…", "crewId": null, "crewName": null, "observations": null, "photoCount": 0,
               "signatureDriver": null /* nuevo: data URL de la imagen o null */ }
}
```

**C12-F03-03 · pendientes de recepción (modificado)** — cada `products[]` suma `"productNumber": 101` (o `null`).

**C12-F03-04 · unidades de carga (modificado)** — cada `products[]` suma `"productNumber": 101` (o `null`), al final del registro posicional.

### 3.3. Esquemas Zod y tipos

- `F/features/exits/contracts/exit.ts`: `exitLineSchema` suma `productNumber: z.int().nullable()`; el objeto `loading` suma `signatureDriver: z.string().nullable()`; `exitLoadingSchema.signatureDriver` pasa a `z.string().nullable()`.
- `F/features/warehouse/contracts/reception.ts`: `pendingReceptionProductSchema` suma `productNumber: z.int().nullable()`; los productos de `receptionCargoUnitSchema` (`F/features/warehouse/contracts/reception-deps.ts:23-33`) igual.
- Mientras la I no conecte el API real, la FE trata `productNumber` con `.nullable().default(null)` para no romper con el backend de `develop`; la I deja el esquema final sin `default` si el backend ya lo manda (M-202).

## 4. Archivos que se tocan

### 4.1. Backend (BE-1)

| Archivo | Qué |
| --- | --- |
| `B/Wms.Application/Exits/Commands/RegisterExitLoadingCommand.cs:56-57`, `:113` | D1 |
| `B/Wms.Domain/Entities/Warehouse/GoodsExit.cs:172` | `string? signatureDriver` (D1) |
| `B/Wms.Application/Exits/Common/ExitDtos.cs:58-76`, `:96-102` | `ProductNumber` en `ExitLineDto`; `SignatureDriver` al final de `ExitLoadingDto` (D4, D17) |
| `B/Wms.Application/Exits/Common/ExitReader.cs:198-214`, `:232-240` | Llena los dos campos |
| `B/Wms.Application/Warehouse/Common/DTOs/PendingFromWeighbridgeDto.cs:43-51` y `GetPendingFromWeighbridgeHandler.cs:180-188` | `ProductNumber` (D17) |
| `B/Wms.Application/Warehouse/Common/DTOs/CargoUnitDto.cs:7-18`, `:56-66` | `ProductNumber` al final (D17) |
| `B/Wms.Api/Controllers/v1/WarehouseController.cs:536`; `B/Wms.Application/Warehouse/Commands/Reception/README.md:38`, `:59`, `:166` | Comentarios: la firma es opcional (D2) |
| `B/Wms.IntegrationTests/Security/AuthorFromTokenTests.cs:41-56` | Pasa a `ExitLoading_IgnoresCompletedByInBody`: con un id inexistente y `completedBy` en el cuerpo responde 404, no el 400 de la firma |
| `B/Wms.IntegrationTests/Exits/GoodsExitFlowTests.cs:531-532` | Se quita la aserción del 400 de la firma (la cubre la prueba nueva) |
| Pruebas de §6 | Nuevas |

### 4.2. Frontend

| Archivo | Qué | Fase |
| --- | --- | --- |
| `F/features/warehouse/utils/on-vehicle-text.ts` (nuevo) | D8 | FE-1 |
| `F/features/warehouse/utils/reception-form.ts:17`, `:113`, `:201` | Sin `SIGNATURE_REQUIRED` (D1, D16) | FE-1 |
| `F/features/exits/utils/exit-loading.ts:90-100` y `toExitLoading` | Sin el error de la firma; `signature: string \| null` | FE-1 |
| `F/features/exits/contracts/exit.ts:17-26`, `:60-63`, `:161` | §3.3 | FE-1 |
| `F/features/warehouse/contracts/reception.ts:18-25` y `reception-deps.ts:23-33` | §3.3 | FE-1 |
| `F/pages/warehouse/receptions/history.vue:144`, `:149` | D9 | FE-1 |
| `F/pages/warehouse/receptions/direct/[entryLogId].vue:308-309`, `:346-366` | D16 y el helper | FE-1 |
| `F/features/warehouse/components/ReceptionProductRows.vue:128` | El helper | FE-1 |
| `F/features/warehouse/components/ReceptionDetail.vue:48`, `:103`, `:131-142` | El helper y D5 | FE-1 |
| `F/features/exits/components/ExitDetail.vue:199-205` | D6 | FE-1 |
| `F/features/traceability/utils/truck-file.ts:218-222`, `:256`, `:264-290` | D7 | FE-1 |
| `F/features/warehouse/components/ReceptionDialog.vue` | D11 a D14; la firma y las fotos pasan a «Evidencias» | FE-2 |
| `F/features/warehouse/components/ReceptionProductCard.vue` (nuevo) | Tarjeta de producto (D12, D13) | FE-2 |
| `F/features/warehouse/utils/reception-form.ts` | Texto del pie de D11 (`receptionPendingText`) y faltantes por producto | FE-2 |
| `F/features/warehouse/components/EvidenceTiles.vue` (nuevo) | Los dos recuadros de evidencias (firma y fotos), que usan los dos modales (PI-32). Si una guardia de `FT/unit/guards/` no deja importarlo desde `F/features/exits`, va en `F/components/` | FE-2 |
| `F/features/exits/components/ExitLoadingDialog.vue` | D11, D15 | FE-3 |
| `F/features/exits/utils/exit-loading.ts` | Aviso por línea, resumen «Despachar …», texto del pie; se borran `placedPercent`, `placementNotice`, `rowGuideText` y `totalToDispatch` si quedan sin uso | FE-3 |
| Specs de §6 | Nuevos y ajustados | FE-1 a FE-3 |

### 4.3. Docs (fase I)

- `D/planes/sprint-12/f03-bodega/informe-qa-s12-f03-bodega-AAAA-MM-DD.md` y `evidencias/`.
- Este plan: registro de ejecución (§14).
- No se tocan el plan maestro, su `README.md`, `contexto/estado.md` ni `contexto/decisiones.md`: los actualiza la sesión que orquesta. No hay decisión nueva ni regla de patrones nueva.

## 5. Esquema y migraciones

Ninguna (D3). `dotnet ef migrations has-pending-model-changes` debe salir limpio al cerrar BE-1.

## 6. Pruebas

| Proyecto | Prueba (nueva o ajustada) | Escenario | Fase |
| --- | --- | --- | --- |
| `Wms.IntegrationTests` | `GoodsExitFlowTests.Loading_WithoutSignature_StoresNull` (nueva) | Cargue con `signatureDriver: null` → 200; `GET exits/{id}` trae `loading.signatureDriver` nulo. Con firma → la trae | BE-1 |
| `Wms.IntegrationTests` | `GoodsExitFlowTests.Loading_LessThanGuide_FlagsAndNotifies_AndErrors` (ajustada, `:508`) | Sin la aserción del 400 de la firma; lo demás igual | BE-1 |
| `Wms.IntegrationTests` | `AuthorFromTokenTests.ExitLoading_IgnoresCompletedByInBody` (ajustada, `:41`) | 404 con id inexistente | BE-1 |
| `Wms.IntegrationTests` | `ExitDetailReadsTests` (nueva) | `lines[].productNumber` con el N.º del producto y `null` sin N.º | BE-1 |
| `Wms.IntegrationTests` | `ReceptionPerEntryTests` y `DirectReceptionTests` (nuevas) | Recepción física y directa sin firma → 201; el detalle trae `signatureDriver` nulo | BE-1 |
| `Wms.IntegrationTests` | `ReceptionPerEntryTests` y `CargoUnitReceptionTests` (nuevas) | `productNumber` en los pendientes y en las unidades de carga | BE-1 |
| `Wms.Tests` | Guardias `NotificationTypeUsageTests` y `NumberCultureGuardTests` | Siguen verdes | BE-1 |
| Vitest | `FT/unit/warehouse/on-vehicle-text.spec.ts` (nuevo) | Los tres textos de D8 | FE-1 |
| Vitest | `FT/unit/warehouse/reception-form.spec.ts` (ajustado) | Física y directa sin firma: sin error; lo demás igual | FE-1 |
| Vitest | `FT/unit/exits/exit-loading.spec.ts` (ajustado) | Sin firma: sin error; el cuerpo lleva `signatureDriver: null` | FE-1 |
| Vitest | `FT/components/warehouse/receptions-history.spec.ts` (ajustado) | Una fila con `staysOnVehicle` no muestra la etiqueta | FE-1 |
| Vitest | `FT/components/warehouse/ReceptionDetail.spec.ts` (nuevo; hoy el detalle solo se prueba dentro de `receptions-history.spec.ts`) y `FT/components/exits/ExitDetail.spec.ts` (ajustado) | «Sin firma» con fotos; la firma o «Sin firma» en la salida | FE-1 |
| Vitest | `FT/unit/traceability/truck-file.spec.ts` (ajustado) | D7: recepción recibida sin fotos ni firma → «Sin fotos · sin firma»; pendiente → «—»; cargue hecho con firma → «n fotos · firmado»; salida de patio sin el campo | FE-1 |
| Vitest | `FT/components/warehouse/DirectReceptionTruckSection.spec.ts` y la página directa (ajustados) | Sin asterisco; «Sin firma» | FE-1 |
| Vitest | `FT/components/warehouse/ReceptionDialog.spec.ts` (reescrito) | D11 a D14: encabezado y línea; sin recuadro de información; tarjeta con «N.º · Nombre», cantidad precargada, −/+ y las tres ayudas; ubicación deshabilitada con el interruptor; unidades con «Recibida completa»; pie «Falta: …» y «y n más»; pulsar con faltantes marca y no envía; sin firma se envía | FE-2 |
| Vitest | `FT/components/warehouse/ReceptionProductCard.spec.ts` (nuevo) | La tarjeta sola | FE-2 |
| Vitest | `FT/components/warehouse/quick-create-d28.spec.ts`, `warehouse-mobile-cards.spec.ts` (ajustados si tocan el modal) | El «+» de alta rápida desde la tarjeta | FE-2 |
| Vitest | `FT/components/exits/ExitLoadingDialog.spec.ts` (reescrito) y `FT/unit/exits/exit-loading.spec.ts` | D15: encabezado, sello de la guía y «Descargar»; «n productos · n con aviso»; avisos total y parcial; «Todo»; «Despachar 300 sacos · 0 cajas»; deshabilitado solo sin guía vigente; pie «Falta: cantidad de …»; sin firma se envía | FE-3 |
| Vitest | `FT/components/exits/WarehouseExitsPage.spec.ts` (ajustado si hace falta) | Abre el modal nuevo | FE-3 |
| Vitest | Guardias `FT/unit/guards/` | Siempre, en cada fase FE | FE-1 a FE-3, I |

**Filtros de cada fase (§6.1 y §6.2 del plan maestro):**
- BE-1: `dotnet test Wms.Tests --filter "FullyQualifiedName~NotificationTypeUsage|FullyQualifiedName~NumberCultureGuard"` y `dotnet test Wms.IntegrationTests --filter "FullyQualifiedName~GoodsExitFlow|FullyQualifiedName~AuthorFromToken|FullyQualifiedName~ExitDetailReads|FullyQualifiedName~ReceptionPerEntry|FullyQualifiedName~DirectReception|FullyQualifiedName~CargoUnitReception"`.
- FE-1: `yarn test test/unit/warehouse test/unit/exits test/unit/traceability test/components/warehouse/receptions-history.spec.ts test/components/warehouse/DirectReceptionTruckSection.spec.ts test/components/warehouse/ReceptionDetail.spec.ts test/components/exits/ExitDetail.spec.ts test/unit/guards`.
- FE-2: `yarn test test/unit/warehouse test/components/warehouse test/unit/guards`.
- FE-3: `yarn test test/unit/exits test/components/exits test/unit/guards`.
- I: los filtros de las cuatro fases, más `yarn typecheck`, `yarn lint` de lo tocado y `yarn build` (cambian tipos compartidos de salidas y recepción).

Fallas conocidas que no son de f03 (al 2026-12-21): `InvoicePaymentsTests.M7` y dos de `mocks.spec.ts` (fechas de prueba vencidas), y a veces `ExitCustomerRequiredTests` (placas aleatorias repetidas). Si siguen, el informe las nombra y no se atribuyen al frente.

## 7. Casos QA

Datos inventados: placas `QAF301` a `QAF308`, conductores «Conductor Prueba», depósitos creados en local. Ambiente local (`D/procesos/verificacion-local.md`), con Báscula, CE y Bodega.

| ID | Criterio de origen | Precondición | Pasos | Resultado esperado | Verificación |
| --- | --- | --- | --- | --- | --- |
| QA12-F03-001 | RQ-215 (1.º, física); AF-221 | Camión `QAF301` pesado, pendiente en Bodega | Recepción física completa sin capturar firma; «Completar recepción» | Se guarda; el formulario no pide firma | Pantalla y API |
| QA12-F03-002 | RQ-215 (1.º, directa); AF-231 | Una entrada sin pesaje (`QAF302`) | Recepción directa sin firma; «Guardar» | Se guarda; «Firma del conductor (opcional)», etiqueta «Sin firma» | Pantalla y API |
| QA12-F03-003 | RQ-215 (2.º) | Salida con guía vigente (`QAF303`) | Ejecutar salida sin firma | Se ejecuta; ningún «La firma del conductor es obligatoria.» | Pantalla y API |
| QA12-F03-004 | RQ-215 (3.º) | Recepción de QA12-F03-001 con 2 fotos y sin firma | Abrir su detalle | «Firma y fotos» dice «Sin firma» y muestra las fotos | Pantalla |
| QA12-F03-005 | RQ-215 (4.º) | Salida de QA12-F03-003 y otra con firma | Abrir el detalle de cada una | La primera dice «Firma: Sin firma»; la segunda muestra la imagen | Pantalla |
| QA12-F03-006 | RQ-215 (5.º); D7 | Camiones de QA12-F03-001 (sin fotos ni firma) y QA12-F03-003 | Trazabilidad › camión | Recepción: «Fotos y firma: Sin fotos · sin firma»; cargue: «Sin fotos · sin firma» (o «n fotos · firmado» con firma); una recepción pendiente sigue con «—» | Pantalla |
| QA12-F03-007 | RQ-216 (1.º); AF-226 | Recepción con el interruptor activo (`QAF304`) | Bodega › Recepción › Historial | La fila no lleva «Sobre vehículo»; el estado y lo demás igual | Pantalla |
| QA12-F03-008 | RQ-216 (2.º); AF-253 | Depósito de `QAF304` | Abrir la ficha del QR | La ubicación del sistema sale en la lista como las demás (sin cambio de f03) | Pantalla |
| QA12-F03-009 | RQ-216 (3.º y 4.º) | `QAF304` | Ver su detalle de recepción, CE › etapa Bodega, Facturación y «¿Cómo se calculó?» | La marca sigue en los cuatro con el texto de hoy; el dato no cambió | Pantalla |
| QA12-F03-010 | RQ-217 (1.º y 2.º); D12 | Camión `QAF305` con dos productos | Abrir la recepción física a 1440 px | Encabezado con la placa grande, el reloj y «conductor · transportadora · n kg neto · Depósito N»; pasos 1 y 2; «+ Observación» y «+ Cuadrilla de descargue» plegados; pie «Cancelar», «Falta: …», «Completar recepción». Sin peso del manifiesto, stock ni hora del pesaje. Coincide con `#artboard-Main` (§7.1) | Pantalla |
| QA12-F03-011 | RQ-217 (3.º) | `QAF305` | Pulsar −, + y escribir en la cantidad | Empieza en lo declarado; cambia de uno en uno; la ayuda dice «✓ Coincide con lo declarado», «Faltan n frente a lo declarado» o «Supera lo declarado en n» | Pantalla |
| QA12-F03-012 | RQ-217 (4.º); D13 | `QAF305` | Dejar un producto sin ubicación; activar y desactivar el interruptor; crear una posición con «+» | Sin ubicación, el pie dice «Falta: ubicación de …»; con el interruptor, la ubicación queda deshabilitada con «Sobre vehículo» y no se exige; «+» crea la posición y la deja elegida; «Capacidad» se ve | Pantalla y API |
| QA12-F03-013 | RQ-217 (5.º); D14 | Camión `QAF306` con dos unidades de carga | Abrir la recepción y confirmar una sola | Tarjetas por unidad con «Recibida completa»; el pie dice «Falta: 1 unidad por confirmar»; coincide con `#artboard-RecepcionUnidades` | Pantalla |
| QA12-F03-014 | RQ-217 (6.º); AF-229; D11 | `QAF305` con dos faltantes | Pulsar «Completar recepción» | El botón estaba habilitado; no se envía; el pie dice «Falta: … y 1 más»; los dos campos quedan marcados y la vista va al primero | Pantalla |
| QA12-F03-015 | RQ-218 (1.º); D15 | Salida con dos depósitos de clientes distintos y guía vigente (`QAF307`) | Abrir Ejecutar salida a 1440 px | «Despacho · Salida N», placa grande y tipo de vehículo, «✓ Guía N verificada» con «Descargar», «conductor · Clientes: A, B»; coincide con `#artboard-Salida` (§7.1) | Pantalla |
| QA12-F03-016 | RQ-218 (2.º y 3.º) | `QAF307` con una línea sin ubicar del todo | Ver el paso 1 | «2 productos · 1 con aviso»; cada tarjeta con «N.º · Nombre», «Embalaje · Depósito N» y el aviso de lo no ubicado | Pantalla |
| QA12-F03-017 | RQ-218 (4.º) | `QAF307` | Cantidad vacía; «Todo» en una línea; escribir en otra | Empieza vacía con «de N»; «Todo» pone N; el botón dice «Despachar n sacos · m cajas» y cambia en vivo | Pantalla |
| QA12-F03-018 | RQ-218 (5.º); AF-229 | `QAF307` sin una cantidad; otra salida sin guía vigente (`QAF308`) | Pulsar «Despachar…» en `QAF307`; abrir `QAF308` | En `QAF307` no se envía, el pie dice «Falta: cantidad de …» y marca el campo; en `QAF308` la acción está deshabilitada con el mensaje de la guía | Pantalla |
| QA12-F03-019 | D10 | `QAF305` | Cantidad mayor que lo declarado del camión; por API, recepción sin ubicación | El pie dice «Revise: … supera lo declarado»; el API responde los mismos 400 de hoy | Pantalla y API |
| QA12-F03-020 | §6.3 del plan maestro; D18 | Los dos modales, el historial, los detalles y la trazabilidad | A 375 px | Una columna en el mismo orden; el pie en dos filas; sin desplazamiento horizontal | Pantalla |

### 7.1. Lista de comparación con el diseño (D19)

- **`#artboard-Main`:** título, «Pendiente», reloj; placa grande; línea de contexto; paso 1 numerado «¿Qué se descargó?»; «Tipo de vehículo (opcional)»; interruptor (texto del helper); tarjeta con «N.º · Nombre», etiqueta del embalaje y «Declarado: n»; «Cantidad recibida *» con −/+ y la ayuda; «Ubicación en bodega *» con select, «+» y «Capacidad»; paso 2 «Evidencias (opcional)» con dos recuadros; «+ Observación», «+ Cuadrilla de descargue»; pie con «Cancelar», «Falta: …» con icono de aviso y «Completar recepción ✓».
- **`#artboard-RecepcionUnidades`:** lo mismo sin interruptor ni tarjetas de producto; tarjetas de unidad con «{Tipo} {placa}», línea de productos e interruptor «Recibida completa»; «Falta: n unidad por confirmar».
- **`#artboard-Salida`:** «Despacho · Salida N» y «Listo para despacho»; placa grande y tipo de vehículo; sello verde de la guía con «Descargar»; línea «conductor · Clientes: …»; paso 1 «¿Qué se cargó?» con el conteo a la derecha; tarjetas con «Cantidad cargada *», «de N» y «Todo»; aviso de lo no ubicado; paso 2; «+ Observación», «+ Cuadrilla que cargó»; pie con «Falta: …» y el botón verde «Despachar … ✓».

## 8. Transición de datos

No aplica (D3, D21; S9). Las firmas guardadas siguen; lo que no tiene firma se muestra «Sin firma».

## 9. Fases

BE-1 y FE-1 empiezan en paralelo. FE-2 sigue a FE-1 y FE-3 a FE-2 (el mismo repo, y FE-3 reutiliza el pie y las evidencias de FE-2). La I entra cuando cerraron las cuatro.

| Fase | Parte | Contenido | Criterio de salida | Estado |
| --- | --- | --- | --- | --- |
| BE-1 | BE | D1, D2, D4, D17 y las pruebas de §6 | §6.1 del plan maestro con los filtros de BE-1; cada endpoint de §3 con su prueba de integración; `has-pending-model-changes` limpio; commit y push | Hecha (2026-12-21, BE `b6ba1e52`) |
| FE-1 | FE | §3.3; D5 a D9 y D16: el helper, la firma opcional en los tres formularios, el historial, los dos detalles, la trazabilidad y la recepción directa | §6.2; lista de revisión de `patrones-de-interfaz.md` §3 en el historial, los detalles, la directa y la trazabilidad; ningún texto de la marca fuera del helper en `F/features/warehouse` y `F/pages/warehouse` (grep); commit y push | Hecha (2026-12-21, FE `4ff8d640`) |
| FE-2 | FE | Recepción física con y sin unidades: D10 a D14 y D18 | §6.2; lista de revisión en el modal; captura a 1440 y 375 px en el registro; commit y push | Hecha (2026-12-21, FE `601bf79b`) |
| FE-3 | FE | Ejecutar salida: D10, D11, D15 y D18 | §6.2; lista de revisión en el modal; captura a 1440 y 375 px en el registro; commit y push | Hecha (2026-12-21, FE `f07b5385`) |
| I | BE, FE, docs | Trae `develop` a la rama en los dos repos; conecta lo que falte contra el API real (§3, sin `default` en el esquema si ya llega); corre los filtros de las cuatro fases, `yarn typecheck`, `yarn lint` de lo tocado y `yarn build`; QA12-F03-001 a 020 en el navegador a 1440 y 375 px, con §7.1; lista de revisión otra vez; informe de QA con evidencias; se detiene para la QA del usuario. Con su visto bueno y el L1 en staging: CHANGELOG y fusión en `develop` con `--no-ff` | Informe con todos los casos en PASA (o lo que falle, explicado); QA del usuario aprobada; fusión hecha | Hecha (2026-12-21): QA del usuario aprobada; fusionada en `develop` (BE `8c16768b`, FE `aa015fca`) |

## 10. Riesgos

| # | Riesgo | Mitigación |
| --- | --- | --- |
| R1 | **Choque con f05** (M-219): f05 cambia el nombre de la ubicación del sistema y todos los textos de la marca | D8: en Bodega, la marca vive solo en el helper; FE-1 lo comprueba con grep. Los textos de CE, tarifas, Facturación y Ubicaciones (§1.3) son de f05. `ReceptionDetail.vue:103` compara con el código `SOBRE-VEHICULO`: f03 no lo cambia; f05 decide si lo reemplaza por `isSystem` |
| R2 | **Choque con f04**: la ficha del QR y el endpoint de unidades de carga que usa CE | f03 no toca la ficha. `productNumber` en `CargoUnitProductDto` es aditivo al final y el esquema de CE lo ignora (Zod quita lo desconocido) |
| R3 | **Choque con f09**: «Finalizar montacargas» en naranja en Bodega › Recepción (RQ-252) | f03 no toca esa acción ni la tabla de pendientes; solo el modal |
| R4 | **Choque con f01**: el historial de recepciones (estado «Anulada») y el detalle anulado | f03 solo quita la etiqueta de `history.vue:149`; no toca la columna de estado ni el aviso de anulada |
| R5 | El modal es grande y se rehace (R6 del plan maestro) | Tres fases FE por pantalla; `ReceptionProductRows` queda para la directa y la tarjeta es un componente nuevo; los specs se reescriben antes de cerrar cada fase |
| R6 | Pruebas de hoy que fijan el 400 de la firma | §4.1 y §6: se ajustan sin borrar aserciones de otras reglas |
| R7 | Nombres de embalaje del catálogo en plural («Sacos») en el botón con 1 («Despachar 1 sacos») | Se acepta (D15): son valores del catálogo; un singular inventado sería peor. Si el usuario lo pide en la QA, es un ajuste de texto |
| R8 | La firma en `GET exits/{id}` hace más pesada la respuesta | Solo el detalle la trae (no las listas), como la recepción; una imagen pequeña |
| R9 | Fallas conocidas que no son de f03 (§6) | Se nombran en el informe y no se atribuyen al frente |

## 11. Fuera de alcance

- El nombre configurable de la ubicación del sistema (`PATIO-V`), el cambio de los textos de la marca y la guardia de «sobre el vehículo» (f05, M-215, M-219, R9 del plan maestro).
- La ficha del QR: su lista, «Inspección física» y el estado (f04 y f05).
- «Finalizar montacargas» en naranja (f09, RQ-252).
- El interruptor de CE «Queda sobre el vehículo» (`DepositWarehouseStage.vue`).
- Rediseñar la recepción directa (AF-231 solo pide la firma opcional).
- Corregir datos de staging (S9).

## 12. Prompts por parte

- Backend: `planes/sprint-12/f03-bodega/prompt-s12-f03-bodega-backend-2026-12-21.md`.
- Frontend (maquetación): `planes/sprint-12/f03-bodega/prompt-s12-f03-bodega-frontend-2026-12-21.md`.
- Integración: `planes/sprint-12/f03-bodega/prompt-s12-f03-bodega-integracion-2026-12-21.md`.

**Cómo lanzarlas:** una sesión con el prompt de backend («Ejecuta BE-1») y otra con el de frontend («Ejecuta FE-1»), a la vez, cada una en su repo. Al cerrar FE-1, una sesión nueva con «Ejecuta FE-2» y después otra con «Ejecuta FE-3». Cuando cierren las cuatro, una sesión con el prompt de integración. La fusión en `develop` espera a que el L1 esté en staging (`v1.0.0-rc.10`).

## 13. Mensajes de commit sugeridos

- BE-1: `feat(bodega): firma del conductor opcional en el cargue y N.º del producto en recepción y salida (DEC-126, s12-f03, BE-1)`
- FE-1: `feat(bodega): firma opcional, «Sin firma» en detalles y trazabilidad, historial sin «Sobre vehículo» (DEC-126, s12-f03, FE-1)`
- FE-2: `feat(bodega): recepción física rediseñada (DEC-126, s12-f03, FE-2)`
- FE-3: `feat(bodega): Ejecutar salida rediseñada (DEC-126, s12-f03, FE-3)`
- I (código, si lo hay): `fix(bodega): integración de f03 (DEC-126, s12-f03, I)`
- I (docs): `docs(sprint-12): informe de QA de f03 «Bodega»`
- Fusión: `Merge branch 's12/f03-bodega' into develop`

## 14. Registro de ejecución

| Fase | Estado | Commit | Notas |
| --- | --- | --- | --- |
| BE-1 | Hecha (2026-12-21) | BE `b6ba1e52` (`s12/f03-bodega`, desde `develop` `d1aa6413`) | D1, D2, D4 y D17 con el contrato de §3. Citas de §4.1 confirmadas con grep, sin desfases de línea. Compuertas: `dotnet build Wms.sln` sin errores; `Wms.Tests` con el filtro de BE-1, 31/31 antes y después; `Wms.IntegrationTests` con el filtro de BE-1, 74/74 antes y 80/80 después (seis nuevas: `GoodsExitFlowTests.Loading_WithoutSignature_StoresNull`, `ExitDetailReadsTests.ProductNumber_FromTheProduct_NullWithoutNumber`, `ReceptionPerEntryTests.Receive_WithoutSignature_Returns201_DetailWithoutSignature` y `.Pending_ProductNumber_FromTheProduct_NullWithoutNumber`, `DirectReceptionTests.CreateWithoutWeighbridge_WithoutSignature_Returns201_DetailWithoutSignature`, `CargoUnitReceptionTests.CargoUnits_ProductNumber_FromTheProduct`); `has-pending-model-changes` limpio (D3). Ajustadas: `AuthorFromTokenTests.ExitLoading_IgnoresCompletedByInBody` (404) y `GoodsExitFlowTests.Loading_LessThanGuide_FlagsAndNotifies_AndErrors` (sin la aserción del 400). `GoodsExit.RegisterLoading` normaliza también la firma en blanco a nula. Las pruebas de N.º crean un producto propio (no tocan «Granos»); la de unidades de carga compara con el N.º guardado del producto. Sin fallas conocidas en el filtro |
| FE-1 | Hecha (2026-12-21) | FE `4ff8d640` (`s12/f03-bodega`, desde `develop` `1c9ef2b5`) | §3.3 (con `.nullable().default(null)`), D5 a D9 y D16. Citas de §4.2 confirmadas con grep; único desfase: el asterisco de la firma en `ExitLoadingDialog.vue` estaba en `:291` (no en `:276-289`). **Compuertas:** `yarn typecheck` 0 errores; filtro de FE-1 32 archivos / 264 pruebas antes y 34 / 279 después (nuevos `on-vehicle-text.spec.ts` y `ReceptionDetail.spec.ts`), más `DirectReceptionPage.spec.ts` (nuevo, 3), `ReceptionDialog.spec.ts`, `ExitLoadingDialog.spec.ts`, `WarehouseExitsPage.spec.ts`, la galería y `DepositExitsStage.spec.ts` en verde; las dos fallas conocidas de `mocks.spec.ts` no salieron en esta corrida; `yarn lint` de los 27 archivos tocados sin errores nuevos (siguen los 2 `import/no-duplicates` de `GalleryExitsStage.vue:13,16`, que ya estaban en `develop`); `yarn build` código 0. Grep de la marca: fuera de comentarios, solo `on-vehicle-text.ts`. **Tocado además, para cumplir FE-1:** `ReceptionDialog.vue` y `ExitLoadingDialog.vue` solo pierden el asterisco y el error de la firma y usan el helper (su rediseño sigue en FE-2 y FE-3); `loadingErrors` ya no recibe la firma; el simulador de pruebas `FT/fixtures/warehouse/reception.mock.ts` deja de responder 400 sin firma (D2); la galería `/dev/components` suma `productNumber` y `signatureDriver` nulos (typecheck). En la directa, el interruptor pasa de `<label for>` a `aria-labelledby` (PI-26). «Sin fotos.» pasa a «Sin fotos» (D5). Con 0 fotos y firma, la trazabilidad dice «Sin fotos · firmado» (lectura de D7). **Lista de `patrones-de-interfaz.md` §3:** historial: 1 a 6 bis, 17, 22 y 24 cumplen; lo demás no aplica. Detalle de la recepción y de la salida: 11, 17, 22, 23 (la firma igual en los dos, PI-32) y 24 cumplen; 5 no cumple en el de la recepción (placa en texto, `ReceptionDetail.vue:57`, de antes y fuera de f03). Directa: 17, 20, 22 y 24 cumplen; 15 queda como hoy por D16 (con el interruptor la ubicación se reemplaza por «Ubicación: Sobre vehículo»; `DEC-002` frente a PI-17 de §2.1); 5 no cumple (placa en texto en la barra, de antes). Trazabilidad: 17, 22 y 24 cumplen; lo demás no aplica. Sin verificación en el navegador (la hace la I) |
| FE-2 | Hecha (2026-12-21) | FE `601bf79b` (`s12/f03-bodega`, sobre FE-1 `4ff8d640`; `develop` ya estaba fusionado) | D10 a D14 y D18. **Citas:** las de `ReceptionDialog.vue` se corrieron una línea por FE-1 (encabezado `:204-216`, firma `:328-341`, pie `:350-356`); el formulario y `reception-form.ts` no cambiaron de forma. **Hecho:** `ReceptionDialog.vue` rehecho como `#artboard-Main` y `#artboard-RecepcionUnidades` (ancho 52,5 rem = 840 px; placa en `VehiclePlateTag size="large"`; línea «conductor · transportadora · n kg neto · Depósito N» sin el dato que falte; sin el recuadro de información, «Solo cantidades mayores que cero» ni la ayuda del tipo de vehículo); tarjeta nueva `ReceptionProductCard.vue` (−/+ propios con nombre accesible «Restar uno a {producto}» y «Sumar uno a {producto}», porque los del `InputNumber` son `aria-hidden`); `EvidenceTiles.vue` (firma con «Capturar» y, con firma, la imagen y «Limpiar»; fotos «n / 5» que abre debajo el `PhotoUploader` de siempre, que queda a la vista mientras haya fotos) en `F/features/warehouse/components/` (Salidas ya importa de ahí y ninguna guardia lo impide); «+ Observación» (el campo pasa a llamarse «Observaciones») y «+ Cuadrilla de descargue». **Pie (D11):** `receptionPendingItems`, `pendingStatus` y `receptionPendingText` en `reception-form.ts`, con las reglas de `validateReception` (D10) salvo el tope de fotos; primero lo que falta y después «Revise: … supera lo declarado», en el orden de las filas; «Falta: cantidad de {primer producto}» solo si ningún producto tiene cantidad (una cantidad 0 sigue siendo válida en un producto, D10); con unidades, «Falta: n unidad(es) por confirmar» y, sin faltantes, «Unidades confirmadas: n de m». Al pulsar con faltantes no envía, marca los campos (también los interruptores de las unidades y la cantidad del primer producto) y lleva la vista y el foco al primero. **Tocado además, para FE-3 (PI-32):** `FormStepHeading.vue` (título numerado del paso) y `PendingFooterStatus.vue` (estado del pie), en `F/features/warehouse/components/`; `PhotoUploader.vue` suma la opción `compact` (sin su título ni contador; por omisión igual que hoy). `IReceptionProductRow` suma `productNumber` opcional; `ReceptionProductRows.vue` queda solo para la directa, sin cambios. **Compuertas:** `yarn typecheck` 0 errores; filtro de FE-2 (`test/unit/warehouse test/components/warehouse test/unit/guards`) 34 archivos / 187 pruebas antes y 35 / 204 después (`ReceptionDialog.spec.ts` reescrito con 9; `ReceptionProductCard.spec.ts` nuevo con 6; `reception-form.spec.ts` suma 6); `quick-create-d28.spec.ts` y `warehouse-mobile-cards.spec.ts` no necesitaron cambios (el primero es de la directa; el segundo solo abre el modal); las fallas conocidas de `mocks.spec.ts` no salieron; `yarn lint` de los 10 archivos tocados: 1 error y 2 avisos, los mismos que ya tenía `PhotoUploader.vue` (`onRemove` sin uso en `:90`), 0 en los archivos nuevos; `yarn build` no se corrió (FE-2 no cambia esquemas ni tipos compartidos). Grep de la marca: fuera de comentarios, solo `on-vehicle-text.ts`. **Navegador (D19):** a 1440 y 375 px con el servidor de maquetación (sesión simulada, sin API) y respuestas del API inventadas inyectadas desde la consola del navegador solo para la captura (placas `QAF305` y `QAF306`, «Conductor Prueba»); nada simulado en la app (M-202). Lista de §7.1: `#artboard-Main` y `#artboard-RecepcionUnidades` coinciden en orden, textos y estados, salvo el rótulo del interruptor, que usa el texto del helper por D8. Pulsar con un faltante marcó la ubicación, puso el foco en ella y no envió; con la marca, las ubicaciones quedaron deshabilitadas con «Sobre vehículo»; a 375 px una columna, el pie en dos filas y sin desplazamiento horizontal (`scrollWidth` = 373 = `clientWidth`). Tres capturas (`fe2-recepcion-productos-1440.jpg`, `fe2-recepcion-productos-375.jpg`, `fe2-recepcion-unidades-1440.jpg`) entregadas a la sesión que orquesta para que la I las pase a `evidencias/`; esta fase solo hace commit de este plan en docs. **Lista de `patrones-de-interfaz.md` §3 en el modal:** 5 (placa grande), 8, 10, 14, 15 (la ubicación no desaparece con la marca, D13; observación y cuadrilla se abren solo a pedido del usuario, D12), 16, 17 (sin avisos explicativos; el contexto en el encabezado), 18 (alta rápida de la posición en su modal; productos «N.º · Nombre»), 20 (interruptores con `aria-labelledby`; el rótulo no los cambia), 22 (es-CO), 23 (sigue el diseño; pie y evidencias compartidos con la salida) y 24 cumplen; 17 bis no aplica (el tipo de vehículo es el guardado del vehículo, como hoy); 1 a 4, 6, 6 bis, 7, 9, 11 a 13, 19, 21 y 25 no aplican (es un modal, no una lista). Sin casos de `DEC-002` |
| FE-3 | Hecha (2026-12-21) | FE `f07b5385` (`s12/f03-bodega`, sobre FE-2 `601bf79b`; `develop` ya estaba fusionado) | D10, D11, D15 y D18. **Citas:** las de `ExitLoadingDialog.vue` se corrieron una línea por FE-1 (guía `:175-198`, aviso de lo ubicado `:200-205`, recuadro de la orden `:207-253`, columna derecha `:257-308`, `:disabled` del botón en `:324`); `exit-loading.ts` y el contrato no cambiaron de forma. **Hecho:** `ExitLoadingDialog.vue` rehecho como `#artboard-Salida` (ancho 63 rem = 1008 px): «Despacho · Salida N» con «Listo para despacho»; la placa en `VehiclePlateTag size="large"` con el tipo de vehículo; a la derecha, con guía vigente, la etiqueta verde «Guía N verificada» y «Descargar» (la acción de «Ver guía», nombre accesible «Descargar guía N»); en inspección y sin guía, los mensajes de hoy en ese lugar (`size="small"`); la línea «conductor · Cliente: A» o «Clientes: A, B» (sin clientes, solo el conductor). Paso 1 «¿Qué se cargó?» con «n productos · n con aviso» (`FormStepHeading`, slot `end`); una tarjeta por línea con «N.º · Nombre» (`productOptionLabel`), «{Embalaje} · Depósito N» (sin embalaje, solo el depósito), «Cantidad cargada *» vacía con «de N» y «Todo» (nombre accesible «Cargar todo de {producto}»), y el aviso de lo no ubicado en ámbar. Salen el aviso global del porcentaje, «Información de la orden» y «Cargar todo». Paso 2 con `EvidenceTiles`; «+ Observación» (el campo se llama «Observaciones», 250) y «+ Cuadrilla que cargó». Pie con las clases de `ReceptionDialog.vue` copiadas como `.exit-loading-footer*`, `PendingFooterStatus` sin resumen (D11) y el botón verde «Despachar {resumen}», deshabilitado solo al enviar o sin guía vigente. El aviso de «difiere de la guía» y el de éxito («Salida N ejecutada · n cargado.») no cambian. **Reglas puras (`exit-loading.ts`):** `ILoadingRow` suma `productName` y `packaging`, y `productText` pasa a «N.º · Nombre»; nuevas `rowPlacementNotice`, `loadingCountText`, `dispatchSummary`, `dispatchLabel` y `loadingPendingItems` (con las reglas de `loadingErrors`, D10: primero «Falta: cantidad de {producto}» en el orden de las líneas y después «Revise: cantidad de {producto}» si la cantidad es negativa o supera la guía, y «Revise: observaciones (máx. 250 caracteres)»; los dos «Revise» no se alcanzan desde la pantalla, porque el `InputNumber` y el `maxlength` ya los topan). Se borran `placedPercent`, `placementNotice` y `rowGuideText`; `totalToDispatch` se queda para el aviso de éxito. El estado del pie sale de `pendingStatus` de `reception-form.ts` (PI-32). Embalajes del catálogo en minúscula y agrupados sin distinguir mayúsculas («Sacos» y «sacos» suman juntos); R7 se acepta como dice el plan. **Foco (D11):** la validación corre antes de la guardia de envío: dentro de ella los campos quedan deshabilitados (`:disabled="busy"`) y no reciben el foco. `ReceptionDialog.vue` (FE-2) valida dentro de `guard.run` con los campos también deshabilitados; si la I ve que el foco no llega al primer faltante de la recepción, el arreglo es el mismo. **Compuertas:** `yarn typecheck` 0 errores; filtro de FE-3 (`test/unit/exits test/components/exits test/unit/guards`) 25 archivos / 209 pruebas antes y 25 / 214 después (`ExitLoadingDialog.spec.ts` reescrito con 10: encabezado, guía y «Descargar», conteo y aviso, «Clientes: A, B», «Todo» y el botón en vivo, sin firma se envía, pulsar con faltante marca, no envía y lleva el foco, firma y observación en el cuerpo, sin guía deshabilitado, inspección; `exit-loading.spec.ts` con el aviso total y parcial, el conteo, «Despachar …» y los pendientes); `WarehouseExitsPage.spec.ts` no necesitó cambios; sin fallas conocidas en el filtro; `yarn lint` de los 4 archivos tocados, 0 problemas; `yarn build` no se corrió (FE-3 no cambia esquemas ni tipos compartidos). **Navegador (D19):** a 1440 y 375 px con el servidor de maquetación (sesión simulada, sin API) y respuestas del API inventadas inyectadas desde la consola solo para la captura (salidas con placas `QAF307`, dos clientes y guía vigente, y `QAF308`, sin guía; «Conductor Prueba»), retiradas al terminar; nada simulado en la app (M-202). Lista de §7.1 de `#artboard-Salida`: coincide en orden, textos y estados. «Despachar» con una cantidad vacía no envió, marcó el campo con «Indique la cantidad cargada.» y le dio el foco; en `QAF308` el botón quedó deshabilitado con el mensaje de la guía; a 375 px el modal ocupa la pantalla, una columna, las evidencias apiladas, el pie en dos filas y sin desplazamiento horizontal (`scrollWidth` = 373 = `clientWidth`). Cinco capturas (`fe3-salida-qaf307-1440.jpg`, `fe3-salida-qaf307-faltante-1440.jpg`, `fe3-salida-qaf308-sin-guia-1440.jpg`, `fe3-salida-qaf307-375.jpg`, `fe3-salida-qaf307-375-evidencias.jpg`) entregadas a la sesión que orquesta para que la I las pase a `evidencias/`. **Lista de `patrones-de-interfaz.md` §3 en el modal:** 5 (placa grande), 8, 10, 14, 15 (ningún campo aparece por otro dato; observación y cuadrilla se abren solo a pedido, D15), 16, 17 (sin avisos explicativos; el contexto en el encabezado), 18 (productos «N.º · Nombre»), 22 (es-CO), 23 (sigue el diseño; pie y evidencias compartidos con la recepción física, PI-32) y 24 cumplen; 17 bis, 20 (no hay interruptores) y 21 no aplican; 1 a 4, 6, 6 bis, 7, 9, 11 a 13, 19 y 25 no aplican (es un modal, no una lista). Sin casos de `DEC-002` |
| I | Hecha (2026-12-21) | FE `13f58a4c` y `07732ed1` (`s12/f03-bodega`, sobre FE-3 `f07b5385`); BE `b6ba1e52` (sin cambios de código en la I); CHANGELOG BE `8c7b834f`, FE `271d53ad`; fusión en `develop` con `--no-ff`: BE `8c16768b`, FE `aa015fca`; informe docs `32c99ed` y `ecc0a2e` | Informe: `informe-qa-s12-f03-bodega-2026-12-21.md`, con evidencias en `evidencias/`. Los 20 casos pasan; QA12-F03-009 (Facturación y «¿Cómo se calculó?») y QA12-F03-018 (QAF308, sin guía vigente) quedan en parte BLOQUEADOS por falta de datos reales. **Hecho:** contratos contra el API real sin `.default(null)` y fixtures ajustados; I-1 (foco en la unidad de carga sin confirmar, D11); I-2 (etiqueta «Sin firma» dentro de la tarjeta en la directa, D16); I-3 (cantidad tomada mientras se escribe en los dos modales, D11); O-2 (fotos del detalle de la recepción con `resolvePhotoUrl`, a pedido del usuario). **Compuertas:** filtros FE-1 34 / 288, FE-2 35 / 206, FE-3 25 / 215; `yarn test` 2.167 / 2.169 (las 2 conocidas de `billing/mocks.spec.ts`); `yarn typecheck` 0; `eslint` de lo tocado 0; `yarn build` código 0; BE con el filtro de BE-1 31 / 31 y 80 / 80. **QA del usuario aprobada el 2026-12-21** («QA aprobada»). **Fusión** con la autorización del usuario («Listo, fusiona en develop», 2026-12-21) y el L1 ya etiquetado `v1.0.0-rc.10` (BE `a7222c08`, FE `1e1b2aae`): `origin/develop` se trajo a la rama sin conflictos (BE `91a8cede`, FE `6f0f9b34`; solo CHANGELOG y pruebas de facturación y reportes). Compuertas sobre el resultado: `dotnet build` 0 errores; filtro de BE-1 31 / 31 y 80 / 80; filtros FE-1 34 / 289, FE-2 35 / 206, FE-3 25 / 215; `yarn typecheck` 0; `yarn build` código 0. CHANGELOG `[Unreleased]` en los dos repos; `merge --no-ff` en `develop` y push. Sin etiqueta ni despliegue. Prompt de integración marcado como ejecutado |
