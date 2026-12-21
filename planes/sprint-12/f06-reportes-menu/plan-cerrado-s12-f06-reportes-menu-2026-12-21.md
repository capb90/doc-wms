# Plan cerrado — Sprint 12 · f06 Reportes, menú y configuración

> **Fecha:** 21 de diciembre de 2026. **Estado:** Aprobado por el usuario el 2026-12-21 («Apruebo el plan»). **Ejecutado y fusionado en `develop` el 2026-12-21** (BE `7330baca`, FE `74f5361a`), con la QA del usuario aprobada; sin etiqueta ni despliegue.
> **Origen:** `DEC-126`; plan maestro de implementación (`planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md`, `DEC-127`), fila f06 de §2, choques de §2.1 y M-202, M-203, M-211 y M-217; RQ-244 a RQ-248; AF-285 a AF-289, `C-204` y `C-205` (`levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md` §2.7); respuestas del usuario a este plan (2026-12-21, D1 a D3).
> **Base:** BE `develop` `d1aa6413` · FE `develop` `1c9ef2b5` · docs `main` `5095b3d`. Rama: `s12/f06-reportes-menu` en los dos repos.
> **Partes:** BE · FE · I. **Migraciones:** ninguna. **Lote:** L2 (`v1.0.0-rc.11`), con f03, f04 y f05. Orden de fusión: f03 → f04 → f05 → f06; f06 cierra el lote. Ningún frente del L2 se fusiona en `develop` antes de que el L1 esté en staging como `v1.0.0-rc.10` (M-203; plan maestro §4, regla 6).
> **Rutas:** relativas a `code_workspace/`. Prefijos: `B/` = `Backend/wms-api/`; `F/` = `Frontend/wms/app/`; `FT/` = `Frontend/wms/test/`; `D/` = `docs/`; `A/` = el análisis (`D/levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md`). Cada cita `archivo:línea` se confirmó con grep en la base de arriba.

---

## 0. Instrucciones para el ejecutor

- **Lecturas mínimas:** `D/README.md`, el `AGENTS.md` de tu repo, `D/procesos/flujo-de-trabajo-agentes.md`, del plan maestro §1, §5 y §6, y de este plan §0, §2, §3 y la fila de tu fase en §9. El resto, por secciones, cuando tu fase lo cite.
- **Rama y git (§5.2 del plan maestro):** `s12/f06-reportes-menu` sale de `develop`. Al empezar cada fase, `git fetch` y fusiona `develop` en la rama. **f06 empieza cuando f05 esté en `develop`**: para entonces `develop` ya trae f03, f04 y f05, y la primera fase de cada repo parte de ese `develop`, no de la base de arriba.
- **Citas:** las de este plan son de la base. f04 y f05 cambian antes los mismos archivos (§1.6 y R1 a R3): antes de editar, confirma con grep cada `archivo:línea` que use tu fase. Si una cita solo se movió de línea, sigue y anótalo en el registro. Si el código cambió de forma de un modo que este plan no prevé (§1.6), **detente y pregunta** con todas las dudas en un solo mensaje.
- **Migraciones:** este frente no lleva. Si una fase cree necesitar una, se detiene y pregunta. `dotnet ef migrations has-pending-model-changes` debe seguir limpio.
- **`DEC-002`:** si un caso borde choca con una Dn, gana la Dn; se aplica y se menciona en una línea.
- **Sin credenciales ni datos de personas reales** en código, pruebas, informes ni commits (`DEC-007`). Los números de depósito, clientes y placas de los casos QA son inventados.
- **Staging:** no se toca. El despliegue del L2 lo hace la sesión que orquesta, con el «sí» del usuario.
- **Pruebas que ya fallaban:** al 2026-12-21 fallaban, sin ser de f01 ni de f02, `InvoicePaymentsTests.M7` y dos de `FT/…/mocks.spec.ts` (fechas de prueba vencidas) y, a veces, `ExitCustomerRequiredTests` (placas aleatorias repetidas). Si alguna sale en un filtro de f06, el informe la nombra y no se atribuye al frente.

## 1. Estado actual

### 1.1. Diario de salidas (RQ-244)

| Capa | Hoy | Cita |
| --- | --- | --- |
| Dato | El cliente del depósito (`sr.Customer?.Name`) | `B/Wms.Application/Warehouse/Queries/GetDailyOutgoingGoodsReport/GetDailyOutgoingGoodsReportHandler.cs:213` |
| PDF | Columna «Cliente» | `B/Wms.Application/Warehouse/Common/Services/DailyOutgoingGoodsPdfService.cs:198` |
| Pantalla | Columna «Destinatario» (comentario «15 Destinatario») | `F/pages/reports/daily-outgoing-goods.vue:427-430` |
| Excel | Columna «Destinatario» | `F/features/reports/utils/daily-outgoing-goods-excel.ts:57` |
| Spec | Espera «Destinatario» como última columna | `FT/unit/reports/daily-outgoing-goods-excel.spec.ts:54` |

El filtro de la pantalla ya se llama «Cliente» (`daily-outgoing-goods.vue:31-34`, `:233-235`), igual que el resumen del Excel (`daily-outgoing-goods-excel.ts:28`). El backend no cambia.

### 1.2. «Póliza» en el menú (RQ-245)

- «Póliza» está en Reportes › Aduana, para Administración, Comercio Exterior y Facturación (`F/components/layout/menu-model.ts:184-185`). El grupo «Facturación» tiene tres reportes, solo para Administración y Facturación (`:190-199`).
- `filterMenuByRoles` sube a la sección el único ítem visible de un grupo (ajustes previos a la QA, D26; PI-29) (`menu-model.ts:279-295`). Por eso hoy Facturación ve «Póliza» suelta en Reportes, antes del grupo «Facturación» (`FT/unit/layout/app-menu.spec.ts:105-115`).
- La política del API no cambia: `PolicyReportAccess` (Admin, CE y Facturación) (`B/Wms.Domain/Security/WmsPolicyRoles.cs:113-115`).
- La guardia de rutas del menú lee las rutas con `to:` y comprueba su página (`FT/unit/guards/menu-routes.ts:5-24`); mover el ítem no cambia su ruta (`/reports/policies`).
- Specs que fijan el lugar de hoy: `FT/unit/layout/app-menu.spec.ts:51-63` (CE), `:105-115` (Facturación) y `:258-263` (los grupos de Admin).

### 1.3. Diario de ingresos (RQ-246)

| Capa | Pesos hoy | Cita |
| --- | --- | --- |
| Consulta | Lee `ManifestWeight` y `PhysicalNetWeight` de cada entrada y calcula el neto efectivo con `ManifestDeducedWeightsLookup` (`DEC-057` D12) | `B/Wms.Application/Warehouse/Queries/GetDailyIncomingGoodsReport/GetDailyIncomingGoodsReportHandler.cs:97-98`, `:112-126` |
| Cálculo | Entrada `DailyIncomingTruckInput` con `ManifestWeight`, `PhysicalNetWeight` y `NetSource`; totales por depósito y del informe | `B/Wms.Application/Warehouse/Common/Services/DailyIncomingGoodsReportBuilder.cs:11-29`, `:85-86`, `:110`, `:125-126`, `:142-144` |
| Contrato | Camión: `ManifestWeightKg`, `NetWeightKg`, `NetWeightSource`. Depósito: `TotalManifestWeightKg`, `TotalNetWeightKg`. Informe: `TotalManifestWeightKg`, `TotalNetWeightKg` | `B/Wms.Application/Warehouse/Common/DTOs/DailyIncomingTruckDto.cs:16-23`; `DailyIncomingDepositDto.cs:23-25`; `DailyIncomingGoodsReportDto.cs:16-17` |
| PDF | Columnas «Peso manif. Kg» y «Neto báscula Kg», su subtotal por depósito y «Manif.» y «Neto» en «TOTALES DEL INFORME» | `B/Wms.Application/Warehouse/Common/Services/DailyIncomingGoodsPdfService.cs:100-116`, `:171-172`, `:187-188`, `:207-208`, `:216-221` |
| Pantalla | Dos columnas, y sus valores en el subtotal y en los totales | `F/pages/reports/daily-incoming-goods.vue:363-372`, `:387-394`, `:405-412` |
| Excel | Dos columnas y sus totales | `F/features/reports/utils/daily-incoming-goods-excel.ts:25-26`, `:62-63`, `:99-100`, `:107-108` |
| Tipos | Los seis campos | `F/features/reports/types/daily-incoming-goods.ts:24-26`, `:45-46`, `:57-58` |

- **Quién lee los pesos de este contrato:** solo el reporte (pantalla, Excel, tipos y PDF) y sus pruebas: `B/Wms.Tests/Warehouse/DailyIncomingGoodsReportBuilderTests.cs:20-28`, `:133-149` (`Build_Totals_WithNullNet`); `B/Wms.IntegrationTests/Reports/DailyIncomingGoodsTests.cs:146`, `:152`; `B/Wms.Tests/Common/ClientHeaderFooterPdfTests.cs:276` (el informe de prueba `IncomingReport`); `FT/unit/reports/daily-incoming-goods-excel.spec.ts:16-17`, `:34-35`, `:47-51`, `:73`, `:83-84`. Ningún otro DTO, pantalla ni reporte usa estos tipos. `ManifestDeducedWeightsLookup` tiene otros 8 usos, que no cambian.
- **Lo que se conserva:** el manifiesto DIAN del depósito y el manifiesto preimpreso del camión (`DailyIncomingGoodsPdfService.cs:151`, `:179`, `:199`), la cantidad con su subtotal y su total, el total de vehículos (`:118-119`; pantalla `:403`; Excel `:111`) y las tres firmas (`DailyReportSignatures`, `:122`; pantalla `:415-417`; Excel `:113-115`).
- **El reporte es de `ForeignTradeAccess`** (Admin y CE) (`B/Wms.Api/Controllers/v1/ReportController.cs:22`, `:41`, `:63`); la política no cambia.

### 1.4. Movimientos por depósito (RQ-247, M-211)

- El controlador `WarehouseMovementsReportController` (ruta base `warehouse`, `ActiveUser`) tiene el JSON y el PDF del reporte, cada uno con `InventoryReportAccess` (`B/Wms.Api/Controllers/v1/WarehouseMovementsReportController.cs:21-24`, `:35-36`, `:63-64`). `InventoryReportAccess` = Admin, CE, Bodega y Facturación (`WmsPolicyRoles.cs:107-111`).
- El reporte busca el depósito por número exacto, sin mirar su estado (`B/Wms.Application/Warehouse/Queries/GetWarehouseStorageMovements/GetWarehouseStorageMovementsHandler.cs:28-50`): hoy también consulta uno anulado.
- Estados del depósito: `Draft`, `Confirmed`, `Closed`, `Cancelled` (`B/Wms.Domain/Enums/WarehouseStorageStatus.cs`). La paginación del API recorta `pageSize` a 50 (`B/Wms.Common/Wrappers/QueryParametersBase.cs:11`, `:31`).
- La pantalla pide el número en un `InputText` obligatorio, con «Consultar» y «Limpiar filtros» (`F/pages/reports/warehouse-movements.vue:32`, `:70-95`, `:199-207`, `:237-252`). `?deposito=` llena el número y consulta al llegar (`:97-103`). La página la ven Admin, Bodega, CE y Facturación (`:21`); el menú la muestra a Admin, CE y Facturación (`menu-model.ts:170-175`).
- `?deposito=` lo mandan la etapa Bodega del detalle de CE (`F/features/foreign-trade/components/DepositWarehouseStage.vue:103`) y la ficha del QR (`F/features/warehouse/utils/deposit-sheet-display.ts:93`), que también abre Bodega.
- El select de Bodega `WarehouseDepositSelect` lee `GET warehouse/inventory/deposits` (`WarehouseAccess`, Admin y Bodega; trae por omisión solo depósitos con existencias) (`F/features/warehouse/components/WarehouseDepositSelect.vue:3-5`, `:36-44`; `B/Wms.Api/Controllers/v1/WarehouseController.cs:464-488`). Lo usan el inventario de Bodega y Novedades. **No cambia (M-211).** Su forma (búsqueda con `refDebounced` de 300 ms, el elegido se conserva aunque una búsqueda posterior no lo traiga) es el patrón que copia el select nuevo (PI-32).

### 1.5. Administración › Servicios (RQ-248)

- «Nuevo servicio» es el `create-label` de `AppDataTable` (`F/pages/admin/services/index.vue:185`, `:189`); `AppDataTable` pinta el botón solo con `createLabel` (`F/components/app/AppDataTable.vue:501-505`).
- El alta usa `openCreate` (`index.vue:118-122`), `useCreateServiceMutation` (`:114`; `F/features/services/composables/service.queries.ts:35-42`), la rama de alta de `save` (`index.vue:147-149`) y el título y el campo «Código» del diálogo (`:252`, `:257-265`). La fuente declara `create` (`F/features/services/services/service.source.ts:12`; `service.http.ts:11`). Nadie más los usa.
- `serviceUpdateSchema` se deriva de `serviceCreateSchema` (`F/features/services/contracts/service.ts:43-48`), así que el esquema de alta se queda.
- Editar (`index.vue:124-128`, `:130-139`), activar y desactivar (`:153-174`) no cambian. El API sigue aceptando el alta con `ConfigurationAccess` (`B/Wms.Api/Controllers/v1/ServiceController.cs:36-37`) (AF-288).

### 1.6. Lo que dejan f04 y f05 antes de f06

- **f04** (`D/planes/sprint-12/f04-comercio-exterior/plan-cerrado-s12-f04-comercio-exterior-2026-12-21.md`, D16, C12-F04-06): la planilla de envío pasa al camión. `DailyIncomingTruckDto` suma `ShippingFormNumber` y el depósito deja de traerla; el PDF y el Excel la ponen en la fila del camión, en su columna de hoy; la pantalla la quita del encabezado del grupo (`daily-incoming-goods.vue:323-326`) y la pone como columna de la tabla de camiones. f06 parte de eso y quita solo los pesos.
- **f05** (plan en escritura): deja en Reportes una sola entrada «Inventario» y retira `/reports/general-inventory` y `/reports/nationalized-inventory` del menú (plan maestro §2.1 y §5.4). Con eso, Reportes › Aduana pierde «Inventario nacionalizado» y las listas de `app-menu.spec.ts` cambian antes de f06.

## 2. Decisiones

### 2.1. Respuestas del usuario (ronda del 2026-12-21)

| # | Decisión | Palabras del usuario |
| --- | --- | --- |
| D1 | **El menú se aplana como hoy (PI-29).** «Póliza» pasa al grupo «Facturación» de Reportes, y el grupo sigue la regla de un grupo con un solo ítem visible: sin excepción. Comercio Exterior, que solo ve «Póliza» en ese grupo, la ve suelta en Reportes, en el lugar del grupo (al final de la sección); Administración y Facturación la ven dentro del grupo. El segundo criterio de RQ-245 se cumple así: CE ve «Póliza» en Reportes, fuera de «Aduana», y la abre como hoy. PI-29 y `filterMenuByRoles` no cambian | «Aplanar como hoy (PI-29)» (pregunta sobre el choque entre RQ-245 y PI-29) |
| D2 | **Los pesos salen del contrato del Diario de ingresos**, no solo de la vista: salen los seis campos de peso de los tres DTO, las entradas de peso del cálculo y la consulta de los pesajes del handler. El PDF, la pantalla y el Excel quedan sin pesos | «Retirarlos del contrato (Recomendada)» |
| D3 | **«Póliza» va al final del grupo «Facturación»:** «Cobros por servicio», «Facturación por CPI», «Facturación anual» y «Póliza» | «Al final del grupo (Recomendada)» |

### 2.2. Diario de salidas (RQ-244)

| # | Decisión | Fuente |
| --- | --- | --- |
| D4 | **«Cliente» en la pantalla y el Excel.** La columna `customerName` se rotula «Cliente» en la tabla (y su comentario) y en el Excel. El dato, el PDF y el backend no cambian. No queda ninguna columna «Destinatario» | RQ-244; `A/` §2.7 d regla 1; PI-07 |

### 2.3. Menú (RQ-245)

| # | Decisión | Fuente |
| --- | --- | --- |
| D5 | **El ítem se mueve sin cambiar ruta ni roles:** sale de Aduana (`menu-model.ts:184-185`) y entra al final del grupo «Facturación» (D3) con `roles: ["Admin", "ForeignTrade", "Billing"]`. El grupo «Facturación» no declara roles: cada ítem conserva los suyos. Resultado por rol (sobre el menú que deje f05): Admin ve «Facturación» con cuatro ítems y «Aduana» sin «Póliza»; Facturación ve el grupo «Facturación» con sus cuatro ítems y ya no ve «Póliza» suelta ni el grupo «Aduana»; CE ve «Póliza» suelta al final de Reportes (D1) y «Aduana» sin ella | RQ-245; AF-286 («los tres roles, como hoy»); D1, D3; P-PREQA D24 actualizada por `DEC-126` |
| D6 | **Lo que f06 deja en el menú para f10:** solo cambia la sección Reportes. f10 toca después la sección Administración («Auditoría», `menu-model.ts:271`) y el menú del Auditor; f06 no le deja nada pendiente ni una marca nueva en el modelo | Plan maestro §2.1 (fila de `menu-model.ts`) |

### 2.4. Diario de ingresos (RQ-246)

| # | Decisión | Fuente |
| --- | --- | --- |
| D7 | **Backend (D2):** salen `ManifestWeightKg`, `NetWeightKg` y `NetWeightSource` del camión, `TotalManifestWeightKg` y `TotalNetWeightKg` del depósito y del informe; salen `ManifestWeight`, `PhysicalNetWeight` y `NetSource` de `DailyIncomingTruckInput`; el handler deja de leer los dos pesos de la entrada y de llamar a `ManifestDeducedWeightsLookup`. Se conservan los demás campos, entre ellos la cantidad (`Quantity`, `TotalQuantity`), el total de vehículos y la planilla del camión de f04 | RQ-246; AF-285; M-217; D2 |
| D8 | **PDF:** la tabla de camiones pierde «Peso manif. Kg» y «Neto báscula Kg» (sus anchos pasan a las columnas relativas); el subtotal del depósito queda con «Subtotal (n vehículos)» y la cantidad; «TOTALES DEL INFORME» queda con «Cant.»; siguen el manifiesto DIAN y el CPI del encabezado del depósito, el manifiesto preimpreso del camión, la planilla del camión (f04), «Total vehículos» y las firmas | RQ-246 (los tres criterios); `A/` §2.7 d regla 3; `DEC-054` enmendada |
| D9 | **Pantalla y Excel:** salen las dos columnas, los dos valores del subtotal de cada depósito y los dos de los totales; quedan la cantidad, «Total vehículos», la columna «Planilla» de f04 y las tres firmas. Los tipos del frontend pierden los seis campos | RQ-246; D2 |
| D10 | **Si la DIAN llegara a pedir el peso** (pendiente 5 de §5 de `A/`, cerrado por M-217 con «No lo pide»), habría que volver a calcularlo en el handler y en el contrato: no se deja nada preparado | M-217; plantilla §10 del plan maestro |

### 2.5. Movimientos por depósito (RQ-247, M-211)

| # | Decisión | Fuente |
| --- | --- | --- |
| D11 | **Endpoint propio** `GET warehouse/movements-report/deposits` en `WarehouseMovementsReportController`, con `InventoryReportAccess` (Admin, CE, Bodega y Facturación; sin cambio de la matriz). Bodega entra porque la página la declara y la ficha del QR la enlaza (§1.4): nadie pierde acceso (`DEC-005`) | M-211; RQ-247 (tercer criterio); `DEC-030` |
| D12 | **Qué depósitos ofrece:** no anulados (`Status != Cancelled`): Borrador, Confirmado y Cerrado, con o sin existencias. Sin filtro por `IsActive`, de modalidad ni de cliente. *Enmendada el 2026-12-21 (fase I): decía «activos (`IsActive`) y no anulados», pero `WarehouseStorage.Close` desactiva el depósito y los despachados también se consultan* | RQ-247 (primer criterio); AF-287 («no anulados, también los despachados») |
| D13 | **Búsqueda:** el término (`search`, recortado; vacío = sin filtro) se busca sin distinguir mayúsculas, como «contiene», en el número del depósito **o** en el nombre del cliente del depósito (`ServiceRecord.Customer.Name`), como hoy busca `GetInventoryDepositsHandler` | RQ-247; AF-287 («busca por número o cliente») |
| D14 | **Orden y paginación:** del más reciente al más antiguo por fecha de creación del depósito (`CreatedAt` descendente, y número descendente si empatan). Paginado con `pageIndex` y `pageSize` (por omisión 20, máximo 50, `QueryParametersBase`). El frontend pide siempre la primera página de 20 con el término escrito; no usa `all` | RQ-247 (segundo criterio); trampa 5 (`pageSize`) |
| D15 | **Qué trae cada depósito:** Id, número, nombre del cliente (`null` sin cliente, en un Borrador) y estado (`Draft`, `Confirmed` o `Closed`). Es todo lo que el select necesita para pintar la opción y su marca de Borrador | Lección de f01 (§2.8 de su plan): el contrato trae cada dato que la pantalla usa |
| D16 | **El select de la pantalla:** un componente nuevo del reporte, `MovementsDepositSelect.vue`, copia del patrón de `WarehouseDepositSelect` (PI-32): `Select` con `filter`, búsqueda en el servidor con 300 ms de espera, `showClear`, y el elegido se conserva aunque una búsqueda posterior no lo traiga. Cada opción en dos líneas: el número arriba y debajo, en texto pequeño atenuado, el cliente («Sin cliente» si no hay) y, en un Borrador, «· Borrador» (PI-22). Rótulo «Número de depósito *» (el de hoy), marcador «Buscar por número o cliente» y el mismo texto en el buscador. El valor es el **número** del depósito, porque el reporte se consulta por número | RQ-247; PI-22, PI-32; `WarehouseDepositSelect.vue:36-60` |
| D17 | **La consulta sigue como hoy:** elegir un depósito no consulta solo; «Consultar» usa el depósito elegido y las fechas. «Consultar» se habilita con un depósito elegido. «Limpiar filtros» vacía el select. El estado inicial dice «Elija un depósito para consultar movimientos.» | `warehouse-movements.vue:70-95`, `:237-252`, `:257-260`; RQ-247 |
| D18 | **`?deposito={N}`:** la página deja `N` elegido y consulta al llegar, como hoy. La opción elegida se muestra con el número aunque la búsqueda no la traiga (un depósito anulado, que el select no ofrece pero el reporte sí consulta, como hoy) y, si el endpoint la trae con el término `N`, con su cliente | RQ-247 (cuarto criterio); `warehouse-movements.vue:97-103`; `GetWarehouseStorageMovementsHandler.cs:46-50` |

### 2.6. Administración › Servicios (RQ-248)

| # | Decisión | Fuente |
| --- | --- | --- |
| D19 | **Sin «Nuevo servicio»:** la tabla pierde `create-label` y `@create`; la página pierde `openCreate`, la mutación y la rama de alta de `save`. El diálogo queda solo para editar: título «Editar servicio», «Código» deshabilitado con la ayuda «El código no se cambia.». Editar, activar y desactivar no cambian | RQ-248; AF-288 |
| D20 | **Lo que queda sin uso se borra en la I:** `useCreateServiceMutation` (`service.queries.ts:35-42`) y `create` de la fuente (`service.source.ts:12`, `service.http.ts:11`). `serviceCreateSchema` y el tipo `ServiceCreate` se quedan si algo los sigue usando (`serviceUpdateSchema` deriva del esquema); si el tipo `ServiceCreate` queda sin uso, también sale. El backend no cambia: `POST service` sigue respondiendo 201 (AF-288) | AF-288; plan maestro §5.1 («la I borra lo que el frente retira») |

### 2.7. Partes, fases y datos

| # | Decisión | Fuente |
| --- | --- | --- |
| D21 | **Una fase por parte:** BE-1, FE-1 e I. La parte BE es pequeña (un endpoint de lectura y el contrato del Diario de ingresos) y la FE también (cinco pantallas con cambios acotados): partirlas no ahorra nada y suma cierres. Las tres partes existen porque las dos tienen trabajo (plan maestro §5.1) | Prompt del planificador, punto 6; M-202 |
| D22 | **Sin migraciones, sin datos y sin cambios de permisos.** El endpoint nuevo usa una política que ya existe; el Diario de ingresos deja de calcular pesos sin tocar lo guardado | Plan maestro §7 (f06: «Nada»); D11 |
| D23 | **Patrones de interfaz:** f06 no agrega ni cambia ninguna regla de `D/contexto/patrones-de-interfaz.md` (D1) | D1 |

### 2.8. Patrones de interfaz por pantalla

| Pantalla | Reglas que aplica | Excepciones |
| --- | --- | --- |
| Reportes › Diario de salidas | PI-04 (sin columnas que repitan), PI-07 (un nombre por dato), PI-21 | Ninguna |
| Menú › Reportes | PI-29 (grupos por tema; un grupo con un solo ítem visible no se muestra como grupo) | Ninguna (D1) |
| Reportes › Diario de ingresos | PI-04, PI-30 (es-CO; encabezado y pie del cliente en el PDF) | Ninguna |
| Reportes › Movimientos por depósito | PI-22 (opción con su línea secundaria), PI-32 (copia del select de Bodega), PI-20, PI-21 | Ninguna. La tarjeta de filtros de hoy se queda: el reporte no se rediseña |
| Administración › Servicios | PI-02, PI-09 (sin acciones que el rol no usa) | Ninguna |

## 3. Contrato

### 3.1. Índice

| ID | Endpoint | Cambio | Fase |
| --- | --- | --- | --- |
| C12-F06-01 | `GET warehouse/movements-report/deposits` | Nuevo (D11 a D15) | BE-1 |
| C12-F06-02 | `GET reports/daily-incoming-goods` | Modificado: salen los pesos (D2, D7) | BE-1 |
| C12-F06-03 | `GET reports/daily-incoming-goods/pdf` | Modificado: sin columnas ni totales de peso (D8) | BE-1 |

`GET reports/daily-outgoing-goods`, `GET reports/policies`, `GET warehouse/movements-report` y `POST service` no cambian.

### 3.2. Fichas

**C12-F06-01 · GET warehouse/movements-report/deposits (nuevo)**
- **Política:** `InventoryReportAccess` (Admin, CE, Bodega y Facturación), como las otras dos acciones del controlador.
- **Qué hace:** lista los depósitos que se pueden elegir en Movimientos por depósito (D12), con búsqueda por número o cliente (D13), del más reciente al más antiguo (D14).
- **Petición:** `?search=<texto>&pageIndex=1&pageSize=20`. Los tres opcionales. `search` vacío o solo espacios = sin filtro. `pageSize` por omisión 20, recortado a 50.
- **Respuesta:**
  ```jsonc
  {
    "succeeded": true,
    "data": [
      {
        "warehouseStorageId": "…",
        "warehouseStorageNumber": "2026BA00123",
        "customerName": "Cliente de prueba S.A.S.", // null sin cliente (Borrador)
        "status": "Closed"                           // "Draft" | "Confirmed" | "Closed"
      }
    ],
    "pagination": { "pageIndex": 1, "pageSize": 20, "totalCount": 312, "totalPages": 16 }
  }
  ```
  La envoltura es la de los listados paginados de hoy (`ApiResponse.Success(items, pagination)`, como `WarehouseController.cs:486-487`).
- **Filtros, orden y paginación:** `Status != Cancelled` (Borrador, Confirmado y Cerrado), sin exigir `IsActive` (enmienda del 2026-12-21: `WarehouseStorage.Close` desactiva el depósito y los despachados también se consultan; RQ-247, AF-287); `search` en `WarehouseStorageNumber` o `ServiceRecord.Customer.Name`, sin distinguir mayúsculas («contiene»); orden `CreatedAt` descendente y `WarehouseStorageNumber` descendente; paginado en el servidor.
- **Errores:** 401 sin sesión; 403 con un rol fuera de la política (Báscula, Vigilancia). Sin errores de negocio.

**C12-F06-02 · GET reports/daily-incoming-goods (modificado)**
- **Política:** `ForeignTradeAccess` (sin cambio; `ReportController.cs:22`).
- **Qué cambia:** salen `manifestWeightKg`, `netWeightKg` y `netWeightSource` de cada camión; `totalManifestWeightKg` y `totalNetWeightKg` de cada depósito y del informe. La petición, los demás campos y los errores no cambian. La planilla es la del camión, como la deja f04 (C12-F04-06).
- **Respuesta (forma, después de f04 y f06):**
  ```jsonc
  {
    "dateFrom": "2026-12-01", "dateTo": "2026-12-01", "operationModalityCode": "IMP", "generatedAt": "…",
    "totalVehicles": 2, "totalQuantity": 400,
    "deposits": [{
      "warehouseStorageId": "…", "warehouseStorageNumber": "2026BA00123", "modalityCode": "IMP",
      "customsAgencyName": "…", "importerName": "…", "dianManifestNumber": "…",
      "commercialDocumentTypeCode": "CP", "commercialDocumentNumber": "…",
      "totalVehicles": 2, "totalQuantity": 400,
      "trucks": [{
        "warehouseStorageEntryId": "…", "preprintedManifestNumber": "…", "vehiclePlate": "QAF601",
        "entryDateTime": "…", "weighbridgeTicketNumber": "…",
        "shippingFormNumber": "…",              // f04 (D16)
        "carrierCompanyName": "…", "packagingTypeNames": "Sacos", "quantity": 200, "productNames": "…"
      }]
    }]
  }
  ```

**C12-F06-03 · GET reports/daily-incoming-goods/pdf (modificado)**
- **Política y petición:** sin cambio.
- **Qué cambia:** el PDF de D8. El nombre del archivo y los errores no cambian.

### 3.3. Esquemas Zod y tipos (frontend)

En `F/features/reports/contracts/movements-report-deposit.ts` (nuevo):

```ts
import { z } from "zod";
import { pagedSchema } from "~/shared/contracts/api";

/** RQ-247 (M-211) — Un depósito del select de Movimientos por depósito (C12-F06-01). */
export const movementsReportDepositSchema = z.object({
  warehouseStorageId: z.string(),
  warehouseStorageNumber: z.string(),
  customerName: z.string().nullable(),
  status: z.enum(["Draft", "Confirmed", "Closed"]),
});
export const movementsReportDepositsSchema = pagedSchema(movementsReportDepositSchema);

export const movementsReportDepositQuerySchema = z.object({
  search: z.string().optional(),
  pageIndex: z.int().min(1).optional(),
  pageSize: z.int().min(1).max(50).optional(),
});

export type MovementsReportDeposit = z.infer<typeof movementsReportDepositSchema>;
export type MovementsReportDepositQuery = z.infer<typeof movementsReportDepositQuerySchema>;
```

Los tipos del Diario de ingresos siguen como interfaces en `F/features/reports/types/daily-incoming-goods.ts` (no se pasan a Zod en este frente): pierden los seis campos de peso (D9).

## 4. Archivos que se tocan

### 4.1. Backend

| Archivo | Qué | Fase |
| --- | --- | --- |
| `B/Wms.Application/Warehouse/Queries/SearchMovementsReportDeposits/` (nuevo): `SearchMovementsReportDepositsQuery.cs` (hereda `QueryParametersBase`, con `Search`), `SearchMovementsReportDepositsHandler.cs`, `MovementsReportDepositDto.cs` | C12-F06-01 (D12 a D15) | BE-1 |
| `B/Wms.Api/Controllers/v1/WarehouseMovementsReportController.cs:24-83` | Acción `GET movements-report/deposits` con `InventoryReportAccess` y su documentación XML | BE-1 |
| `B/Wms.Application/Warehouse/Common/DTOs/DailyIncomingTruckDto.cs:16-23`, `DailyIncomingDepositDto.cs:23-25`, `DailyIncomingGoodsReportDto.cs:16-17` | Salen los campos de peso (D7) | BE-1 |
| `B/Wms.Application/Warehouse/Common/Services/DailyIncomingGoodsReportBuilder.cs:11-29`, `:85-86`, `:110`, `:125-126`, `:142-144` | Salen las entradas de peso y sus totales (D7) | BE-1 |
| `B/Wms.Application/Warehouse/Queries/GetDailyIncomingGoodsReport/GetDailyIncomingGoodsReportHandler.cs:97-98`, `:112-126` | Deja de leer los pesos y de llamar a `ManifestDeducedWeightsLookup` (D7) | BE-1 |
| `B/Wms.Application/Warehouse/Common/Services/DailyIncomingGoodsPdfService.cs:100-116`, `:130`, `:171-172`, `:187-188`, `:207-208`, `:216-221`, `FormatKg` (`:250-251`, si queda sin uso) | D8 | BE-1 |
| Pruebas de §6 | Nuevas y ajustadas | BE-1 |

No se tocan `WmsPolicyRoles.cs`, `ReportController.cs`, `ServiceController.cs`, `WarehouseController.cs` ni el reporte de movimientos (`GetWarehouseStorageMovementsHandler.cs`).

### 4.2. Frontend

| Archivo | Qué | Fase |
| --- | --- | --- |
| `F/pages/reports/daily-outgoing-goods.vue:427-430` | «Cliente» (D4) | FE-1 |
| `F/features/reports/utils/daily-outgoing-goods-excel.ts:57` | «Cliente» (D4) | FE-1 |
| `F/components/layout/menu-model.ts:182-198` | «Póliza» al final del grupo «Facturación», con sus roles y su comentario (D3, D5) | FE-1 |
| `F/features/reports/types/daily-incoming-goods.ts:24-26`, `:45-46`, `:57-58` | Sin los campos de peso (D9) | FE-1 |
| `F/features/reports/utils/daily-incoming-goods-excel.ts:25-26`, `:62-63`, `:99-100`, `:107-108` | Sin las columnas ni los totales de peso (D9) | FE-1 |
| `F/pages/reports/daily-incoming-goods.vue:363-372`, `:387-394`, `:405-412` | Sin las columnas ni los valores de peso del subtotal y de los totales (D9) | FE-1 |
| `F/features/reports/contracts/movements-report-deposit.ts` (nuevo) | §3.3 | FE-1 |
| `F/features/reports/composables/movements-report-deposits.queries.ts` (nuevo) | `useMovementsReportDeposits(query)` declarada con su firma y su clave de consulta; la llamada HTTP la escribe la I (M-202) | FE-1 |
| `F/features/reports/components/MovementsDepositSelect.vue` (nuevo) | D16, D18 | FE-1 |
| `F/pages/reports/warehouse-movements.vue:32`, `:69-103`, `:199-207`, `:237-252`, `:257-260` | El select en lugar del `InputText`; D17 y D18 | FE-1 |
| `F/pages/admin/services/index.vue:114`, `:118-122`, `:143-151`, `:185`, `:189`, `:252`, `:257-265` | D19 | FE-1 |
| `F/features/reports/services/movements-report-deposits.source.ts` y `.http.ts` (nuevos, o dentro de `reports-service.ts` si la I prefiere el patrón de ese archivo) | La llamada a C12-F06-01 con `movementsReportDepositsSchema` | I |
| `F/features/services/composables/service.queries.ts:35-42`, `F/features/services/services/service.source.ts:12`, `service.http.ts:11` (y `ServiceCreate` si queda sin uso) | D20 | I |
| Specs de §6 | Nuevos y ajustados | FE-1, I |

### 4.3. Docs (fase I)

- `D/planes/sprint-12/f06-reportes-menu/informe-qa-s12-f06-reportes-menu-AAAA-MM-DD.md` y `evidencias/`.
- Este plan: registro de ejecución (§14).
- No se tocan el plan maestro del sprint, su `README.md`, `contexto/estado.md`, `contexto/decisiones.md` ni `contexto/patrones-de-interfaz.md`: los actualiza la sesión que orquesta al fusionar. No hay decisión nueva: todo es `DEC-126` y `DEC-127` (la enmienda de `DEC-054` ya está escrita).

## 5. Esquema y migraciones

Ninguna. No cambian entidades ni configuraciones EF. `dotnet ef migrations has-pending-model-changes` debe salir limpio al cerrar BE-1.

## 6. Pruebas

| Proyecto | Prueba (nueva o ajustada) | Escenario | Fase |
| --- | --- | --- | --- |
| `Wms.IntegrationTests` | `Reports/MovementsReportDepositsTests` (nueva) | Siembra un depósito en Borrador sin cliente, uno Confirmado, uno Cerrado sin existencias y uno Anulado. Sin término: trae los tres no anulados, del más reciente al más antiguo, con `customerName` (`null` en el Borrador) y `status`. Con parte del número: solo ese. Con parte del nombre del cliente, en otras mayúsculas: los de ese cliente. `pageSize=2`: dos filas y `totalCount` correcto; `pageSize=80` se recorta a 50. El anulado nunca sale | BE-1 |
| `Wms.IntegrationTests` | `MovementsReportDepositsTests` (política) | 200 con Admin, CE, Bodega y Facturación; 403 con Báscula y Vigilancia; 401 sin token | BE-1 |
| `Wms.Tests` | `DailyIncomingGoodsReportBuilderTests` (ajustada) | `Truck(...)` sin pesos (`:20-28`); `Build_Totals_WithNullNet` (`:133-149`) pasa a `Build_Totals_CountVehiclesAndQuantity`: el total de vehículos y la cantidad por depósito y del informe, sin pesos. Las demás pruebas siguen | BE-1 |
| `Wms.IntegrationTests` | `Reports/DailyIncomingGoodsTests` (ajustada) | Salen las aserciones de `:146` y `:152`; `Report_TwoTrucksOnDifferentDays_…` (`:127`) comprueba además que el JSON del camión, del depósito y del informe no tiene ninguna propiedad de peso; el PDF se sigue generando (`:171`) | BE-1 |
| `Wms.Tests` | `Common/ClientHeaderFooterPdfTests` (ajustada) | `IncomingReport` (`:276`) sin pesos; el PDF del Diario de ingresos sigue generándose con su encabezado y su pie (`:135`, `:232`) | BE-1 |
| Vitest | `FT/unit/reports/daily-outgoing-goods-excel.spec.ts` (ajustado) | La última columna es «Cliente» (`:54`) y ninguna se llama «Destinatario» | FE-1 |
| Vitest | `FT/unit/reports/daily-incoming-goods-excel.spec.ts` (ajustado) | Sin las dos columnas de peso ni sus totales; la fila de totales lleva la cantidad; siguen el total de vehículos y las tres firmas (`:77`) | FE-1 |
| Vitest | `FT/unit/layout/app-menu.spec.ts` (ajustado) | Admin: «Facturación» con «Póliza» al final y «Aduana» sin ella (`:258-263`); Facturación: el grupo con cuatro ítems y sin «Póliza» suelta (`:105-115`); CE: «Póliza» suelta al final de Reportes y «Aduana» sin ella (`:51-63`). Las listas parten de lo que dejó f05 | FE-1 |
| Vitest | `FT/components/reports/MovementsDepositSelect.spec.ts` (nuevo) | Con objetos de prueba propios (sin datos simulados en la app): la opción en dos líneas con «Sin cliente» y «· Borrador»; el elegido se conserva aunque la búsqueda siguiente no lo traiga; un valor inicial que no está en la lista se muestra con su número | FE-1 |
| Vitest | `FT/components/reports/WarehouseMovementsPage.spec.ts` (nuevo) | «Consultar» deshabilitado sin depósito; con `?deposito=N`, el select queda en `N` y se consulta; «Limpiar filtros» vacía el select. Con el composable del select sustituido en el spec | FE-1 |
| Vitest | `FT/components/administration/ServicesPage.spec.ts` (nuevo) | La tabla no tiene «Nuevo servicio»; el detalle sigue con «Editar» | FE-1 |
| Vitest | Guardias `FT/unit/guards/` (`menu-routes`, `source-guards`, `list-pattern`, `mock-sources` y las demás) | Siempre | FE-1, I |

**Filtros de cada fase (§6.1 y §6.2 del plan maestro):**
- BE-1: `dotnet test Wms.Tests --filter "FullyQualifiedName~DailyIncomingGoods|FullyQualifiedName~ClientHeaderFooterPdf"` y `dotnet test Wms.IntegrationTests --filter "FullyQualifiedName~MovementsReportDeposits|FullyQualifiedName~DailyIncomingGoods|FullyQualifiedName~EntryDateReports|FullyQualifiedName~DepositWeightsReports|FullyQualifiedName~ReadsWithoutUom"` (las tres últimas llaman a los reportes de movimientos o de ingresos).
- FE-1: `yarn test test/unit/reports test/unit/layout test/components/layout test/components/reports test/components/administration/ServicesPage.spec.ts test/unit/guards`.
- I: los filtros de BE-1 y FE-1, más los specs de `F/features/services` si los hay, `yarn typecheck`, `yarn lint` de lo tocado y `yarn build` (cambian tipos de los reportes y del menú).

## 7. Casos QA

Datos inventados: depósitos `QA-F06-…` creados en local (Borrador sin cliente, Confirmado, Cerrado sin existencias y Anulado), un cliente de prueba «Cliente QA F06» y placas `QAF601` a `QAF604`. Ambiente local (`D/procesos/verificacion-local.md`), con Admin, CE, Facturación, Bodega y Báscula.

| ID | Criterio de origen | Precondición | Pasos | Resultado esperado | Verificación |
| --- | --- | --- | --- | --- | --- |
| QA12-F06-001 | `A/` §2.7 f, RQ-244 (1.º y 2.º) | Una salida completada del día | CE › Reportes › Diario de salidas, consultar el día | La columna se llama «Cliente» y trae el cliente del depósito; no hay columna «Destinatario» | Pantalla |
| QA12-F06-002 | RQ-244 (1.º y 2.º) | Lo de 001 | Exportar el Excel y descargar el PDF | Los dos con «Cliente» y el cliente del depósito; ninguno con «Destinatario» | Pantalla (archivos) |
| QA12-F06-003 | `A/` §2.7 f, RQ-245 (1.º); D3, D5 | Sesión de Admin | Abrir el menú › Reportes | «Facturación» con «Cobros por servicio», «Facturación por CPI», «Facturación anual» y «Póliza», en ese orden; «Aduana» sin «Póliza» | Pantalla |
| QA12-F06-004 | RQ-245 (1.º y 2.º); D5 | Sesión de Facturación | Menú › Reportes; abrir «Póliza» | El grupo «Facturación» con los cuatro, «Póliza» al final; sin «Póliza» suelta ni grupo «Aduana»; la página abre como hoy | Pantalla |
| QA12-F06-005 | RQ-245 (2.º); D1 | Sesión de CE | Menú › Reportes; abrir «Póliza» | «Póliza» suelta al final de Reportes (sin grupo, D1); «Aduana» sin ella; la página de la póliza abre y consulta como hoy | Pantalla |
| QA12-F06-006 | `A/` §2.7 f, RQ-246 (1.º y 2.º) | Dos camiones de un depósito de importación ingresados el mismo día, con manifiesto y pesos | CE › Diario de ingresos, consultar el día | Sin «Peso manifiesto Kg» ni «Neto báscula Kg»; el subtotal del depósito y los totales sin pesos, con la cantidad; el encabezado con «Manifiesto DIAN», la fila con «Manif. preimpreso», «Total vehículos» y las tres firmas | Pantalla |
| QA12-F06-007 | RQ-246 (1.º y 2.º) | Lo de 006 | Descargar el PDF | Sin columnas de peso ni pesos en el subtotal y en «TOTALES DEL INFORME»; con el manifiesto DIAN, el manifiesto preimpreso, «Total vehículos», las firmas y el encabezado y el pie del cliente | Pantalla (archivo) |
| QA12-F06-008 | RQ-246 (1.º y 2.º) | Lo de 006 | Exportar el Excel | Sin las dos columnas de peso; la fila de totales con la cantidad; al pie «Total vehículos» y las tres firmas | Pantalla (archivo) |
| QA12-F06-009 | RQ-246; D2, D7 | Lo de 006 | `GET reports/daily-incoming-goods` del día | El JSON no trae `manifestWeightKg`, `netWeightKg`, `netWeightSource`, `totalManifestWeightKg` ni `totalNetWeightKg` | API |
| QA12-F06-010 | RQ-246 (3.º); RQ-223 (f04) | Los dos camiones con planillas distintas en sus entradas (f04) | Ver la pantalla, el PDF y el Excel del día | Cada fila con la planilla de su entrada, en su columna, en las tres salidas | Pantalla y archivos |
| QA12-F06-011 | `A/` §2.7 f, RQ-247 (1.º); D12 | Los cuatro depósitos `QA-F06-…` | CE › Movimientos por depósito: abrir el select y escribir parte del número de cada uno | Salen el Borrador (con «· Borrador» y «Sin cliente»), el Confirmado y el Cerrado sin existencias; el Anulado no sale | Pantalla y API |
| QA12-F06-012 | RQ-247 (1.º); D13 | Depósitos de «Cliente QA F06» | Escribir parte del nombre del cliente en minúsculas | Salen sus depósitos no anulados | Pantalla |
| QA12-F06-013 | RQ-247 (2.º); D14 | Varios depósitos | Abrir el select sin escribir | Los 20 más recientes, del más reciente al más antiguo | Pantalla y API |
| QA12-F06-014 | RQ-247 (3.º); D11 | Sesiones de Facturación, Bodega y Báscula | Facturación y Bodega usan el select y consultan; Báscula llama `GET warehouse/movements-report/deposits` | Facturación y Bodega consultan; Báscula recibe 403 | Pantalla y API |
| QA12-F06-015 | RQ-247 (4.º); D18 | Depósito Confirmado con movimientos | Desde CE › detalle › etapa Bodega, «Movimientos»; después, desde la ficha del QR | El reporte abre con ese depósito elegido en el select y consultado, en los dos casos | Pantalla |
| QA12-F06-016 | RQ-247; D17 | Lo de 015 | Elegir otro depósito y fechas, «Consultar»; luego «Limpiar filtros» | Consulta el elegido con las fechas; «Limpiar filtros» vacía el select y vuelve al estado inicial; sin depósito, «Consultar» deshabilitado | Pantalla |
| QA12-F06-017 | `A/` §2.7 f, RQ-248 (1.º) | Sesión de Admin | Configuración › Operación › Servicios | La barra no tiene «Nuevo servicio» | Pantalla |
| QA12-F06-018 | RQ-248 (2.º); AF-288 | Lo de 017 | «Editar» un servicio y guardar; «Desactivar» y «Activar» otro; por API, `POST service` con un código nuevo de prueba | Editar, activar y desactivar como hoy; el API responde 201 | Pantalla y API |
| QA12-F06-019 | §6.3 del plan maestro | Lo de 011 | Movimientos por depósito a 375 px | El select y su lista caben en la pantalla, sin desbordes | Pantalla |

El servicio de prueba de QA12-F06-018 se desactiva al terminar; staging no se toca.

## 8. Transición de datos

No aplica (plan maestro §7: f06 «Nada»). Los pesos siguen guardados en las entradas; solo el Diario de ingresos deja de calcularlos y mostrarlos.

## 9. Fases

BE-1 y FE-1 empiezan en paralelo cuando f05 esté en `develop`, cada una en su repo. La I entra cuando cerraron las dos.

| Fase | Parte | Contenido | Criterio de salida | Estado |
| --- | --- | --- | --- | --- |
| BE-1 | BE | C12-F06-01 (D11 a D15) y C12-F06-02 y 03 (D2, D7, D8), con las pruebas de BE-1 de §6. Antes de editar el Diario de ingresos, confirma lo que dejó f04 (§1.6): la planilla en el camión | §6.1 del plan maestro con los filtros de BE-1; cada endpoint del contrato con su prueba de integración; `has-pending-model-changes` limpio; commit y push | Hecha (2026-12-21) |
| FE-1 | FE | D4 (Diario de salidas), D3 y D5 (menú, sobre el menú que dejó f05), D9 (Diario de ingresos, sobre lo que dejó f04), §3.3, D16 a D18 (select y página, con el composable declarado sin la llamada HTTP) y D19 (Servicios), con los specs de FE-1 | §6.2 del plan maestro; lista de revisión de `patrones-de-interfaz.md` §3 en las cinco pantallas; ninguna ruta nueva en el menú (no hay rutas nuevas); commit y push | Hecha (FE `50181e01`) |
| I | BE, FE, docs | Trae `develop` a la rama en los dos repos; escribe la llamada de C12-F06-01 y conecta el select; borra lo de D20; corre los filtros de BE-1 y FE-1, `yarn typecheck`, `yarn lint` de lo tocado y `yarn build`; QA12-F06-001 a 019 en el navegador, a 1440 px y a 375 px donde lo pide el caso; lista de revisión otra vez; informe de QA con evidencias; se detiene para la QA del usuario. Con su visto bueno: `CHANGELOG.md` `[Unreleased]` en los dos repos y fusión en `develop` con `--no-ff`, después de f05 y con el L1 ya en staging | Casos en PASA; cifras antes y después; QA del usuario; fusión | Hecha (2026-12-21); fusión BE `7330baca`, FE `74f5361a` |

## 10. Riesgos

| # | Riesgo | Mitigación |
| --- | --- | --- |
| R1 | **Choque con f04** en el Diario de ingresos: f04 mueve la planilla al camión en los mismos DTO, builder, handler, PDF, Excel, tipos y pantalla (f04 D16, C12-F04-06) | f06 empieza con f04 en `develop` y solo quita pesos. BE-1 y FE-1 confirman con grep la forma que dejó f04; si la planilla no quedó por camión o la tabla del PDF cambió de columnas, se detienen y preguntan (§0) |
| R2 | **Choque con f05** en el menú: f05 retira «Inventario general» e «Inventario nacionalizado» y deja «Inventario» en Reportes; las listas de `app-menu.spec.ts` cambian antes de f06 | FE-1 parte del `menu-model.ts` y del spec que dejó f05 y solo mueve «Póliza» (D5). Si f05 cambió los grupos de Reportes de un modo que deja otro resultado por rol del que dice D5, FE-1 se detiene y pregunta |
| R3 | **f10** toca después el menú (Auditor y Administración) | f06 solo toca la sección Reportes (D6); no hay archivo compartido más allá de `menu-model.ts` y su spec, que f10 toma de `develop` |
| R4 | Durante el despliegue del L2, un frontend viejo en caché lee pesos que el API ya no manda | Los dos repos salen juntos en `v1.0.0-rc.11`; la pantalla vieja mostraría las celdas de peso vacías hasta recargar. Aceptado: es un reporte de consulta |
| R5 | Miles de depósitos en el select | Búsqueda y paginación en el servidor, 20 por página (D14); el usuario escribe para acotar, como en el select de Bodega |
| R6 | CE ve «Póliza» suelta y no dentro de un grupo «Facturación» (D1) | Decisión del usuario (D1). Si después se quiere el grupo, es una marca en el grupo del modelo del menú y una excepción escrita en PI-29 |
| R7 | Pruebas que ya fallaban en la base (§0) | El informe las nombra; no se atribuyen a f06 |
| R8 | Quitar la llamada a `ManifestDeducedWeightsLookup` del handler afecta a otros reportes | Solo se quita la llamada del handler del Diario de ingresos; la clase y sus otros 8 usos no cambian. El filtro de BE-1 corre `DepositWeightsReports` y `EntryDateReports` |

## 11. Fuera de alcance

- La planilla de envío por entrada (f04, RQ-223) y el inventario en una vista con sus rutas (f05).
- El menú del Auditor y la salida de «Auditoría» de Administración (f10).
- El rediseño de las páginas de reportes (tarjeta de filtros, placas en `VehiclePlateTag` en el Diario de ingresos): no lo pide ningún RQ.
- El select de Bodega `WarehouseDepositSelect` y su endpoint (M-211).
- El endpoint `POST service`, que sigue aceptando el alta (AF-288).
- Corregir datos de staging (M-205 a M-207).

## 12. Prompts por parte

- Backend: `planes/sprint-12/f06-reportes-menu/prompt-s12-f06-reportes-menu-backend-2026-12-21.md`.
- Frontend (maquetación): `planes/sprint-12/f06-reportes-menu/prompt-s12-f06-reportes-menu-frontend-2026-12-21.md`.
- Integración: `planes/sprint-12/f06-reportes-menu/prompt-s12-f06-reportes-menu-integracion-2026-12-21.md`.

**Cómo lanzarlas:** cuando f05 esté en `develop`, una sesión con el prompt de backend («Ejecuta BE-1») y otra con el de frontend («Ejecuta FE-1»), a la vez, cada una en su repo (Opus 5.5, esfuerzo alto). Cuando cierren las dos, una sesión con el prompt de integración («Ejecuta la I»).

## 13. Mensajes de commit sugeridos

- BE-1: `feat(reportes): depósitos con búsqueda para Movimientos por depósito y Diario de ingresos sin pesos (DEC-126, s12-f06, BE-1)`
- FE-1: `feat(reportes): «Cliente» en el Diario de salidas, «Póliza» en Facturación, Diario de ingresos sin pesos, select de depósito y Servicios sin alta (DEC-126, s12-f06, FE-1)`
- I (código, si lo hay): `feat(reportes): integración de f06 (DEC-126, s12-f06, I)`
- I (docs): `docs(sprint-12): informe de QA de f06 «Reportes, menú y configuración»`
- Fusión: `Merge branch 's12/f06-reportes-menu' into develop`

## 14. Registro de ejecución

| Fase | Estado | Commit | Notas |
| --- | --- | --- | --- |
| BE-1 | Hecha (2026-12-21) | BE `dbb67e43` | Rama `s12/f06-reportes-menu` nueva, desde `develop` `60c6a367` (con f03, f04 y f05). **Hecho:** C12-F06-01 `GET warehouse/movements-report/deposits` (consulta en `SearchMovementsReportDeposits/`); C12-F06-02 y 03: los seis campos de peso, las entradas del builder y la llamada a `ManifestDeducedWeightsLookup` salen del Diario de ingresos, y el PDF queda sin columnas ni totales de peso. **Citas:** f04 dejó la planilla en el camión, como preveía §1.6; solo se movieron líneas (`DailyIncomingTruckDto.cs:18-25`, `DailyIncomingDepositDto.cs:22-24`, builder `:86-87`, `:111`, `:125-126`, `:143-145`, handler `:96-97`, `:113-127`, PDF `:249`). `InventoryReportTests` de f05 usa `movements-report/pdf`, que no cambia. **Pruebas, filtros de §6:** unitarias 30 → 32; integración 8 → 19, sin fallas ni intermitentes; aparte, `InventoryReportTests` (f05) 22 de 22. Nuevas: `MovementsReportDepositsTests` (11) y `ClientHeaderFooterPdfTests.DailyIncoming_WithRows_Renders` (2, no estaba en §6: el informe de prueba existente no tenía camiones; por eso `IncomingReport` no necesitó cambios). Texto del PDF revisado con `pdftotext`: sin pesos en IMP y EXP. `dotnet build` sin errores; sin migraciones. **Para la I:** la respuesta real es `{ data, pagination }`, sin el `succeeded` del ejemplo de §3.2: es la envoltura de todos los listados y la que valida `pagedSchema`. El endpoint solo lee `search`, `pageIndex` y `pageSize`; ignora `all` y el orden. |
| FE-1 | Hecha (2026-12-21) | FE `50181e01` | Rama `s12/f06-reportes-menu` desde FE `develop` `ee08d76d` (con f03, f04 y f05). **Hecho:** «Cliente» en la pantalla y el Excel del Diario de salidas (D4); «Póliza» al final de Reportes › Facturación, con sus tres roles (D3, D5): suelta al final de Reportes para CE (D1); Diario de ingresos sin pesos en tipos, pantalla y Excel, con la cantidad, «Total vehículos», la planilla por camión de f04 y las firmas (D9); `contracts/movements-report-deposit.ts` (§3.3); `MovementsDepositSelect.vue` (D16) y la página de Movimientos por depósito con D17 y D18; Servicios solo edita (D19). `WarehouseDepositSelect` no cambia (M-211). **R1 y R2:** f04 y f05 dejaron lo que prevé §1.6; sin preguntas. **Enlaces a `?deposito=`:** son tres, todos con el número del depósito: la etapa Bodega de CE (`DepositWarehouseStage.vue:110`), la ficha del QR (`DepositSheetMovements.vue:47`) y, desde f05, «Ver todos» de la fila de Reportes › Inventario (`InventoryRowDetail.vue:108`, `:195`). D18 sirve a los tres; en QA12-F06-015 conviene probar también el de Inventario. **Select:** el número que llega de fuera se busca en una segunda consulta (la misma función con `enabled`), para mostrarlo con su cliente; si no lo trae (un anulado), sale solo el número. Al cerrar la lista se borra la búsqueda. **Para la I:** (1) `movements-report-deposits.queries.ts` usa `pendingIntegration()` (`app/shared/http/pending-integration.ts`, 501): reemplazarlo por la llamada a C12-F06-01 con `movementsReportDepositsSchema`, en un `*.source.ts` y `*.http.ts` nuevos (la guardia `mock-sources` no deja llamar al API desde `*.queries.ts`; la fuente se suma a `INTEGRATED_SOURCES`), sin cambiar la firma `(query, { enabled })`; (2) borrar lo de D20: `useCreateServiceMutation`, `create` en `service.source.ts:12` y `service.http.ts:11`, y el tipo `ServiceCreate`, que queda sin otro uso (`serviceCreateSchema` se queda: de él deriva `serviceUpdateSchema`); (3) tras (1), `pending-integration.ts` queda sin uso en `app/`, pero lo importan dos specs de f05 (`inventory.spec.ts` e `InventoryExportMenu.spec.ts`): se borra solo si se ajustan. Hasta la I, el select abre sin depósitos. **Citas movidas** (solo de línea): `menu-model.ts:184-185`→`:179-180` y `:190-199`→`:184-194`; `daily-incoming-goods.ts:24-26`→`:26-28`, `:45-46`→`:46-47` y `:57-58`→`:58-59`; `daily-incoming-goods-excel.ts:25-26`→`:28-29`, `:62-63`→`:65-66`, `:99-100`→`:102-103` y `:107-108`→`:110-111`; `DepositWarehouseStage.vue:103`→`:110`; `deposit-sheet-display.ts:93`→`:96`. **Pruebas:** filtro de FE-1, antes 148 en 26 archivos y después 160 en 29, todas en verde; nuevos `MovementsDepositSelect.spec.ts` (5), `WarehouseMovementsPage.spec.ts` (3) y `ServicesPage.spec.ts` (3). `yarn typecheck` 0 errores; `yarn lint` de lo tocado 0 → 0; `yarn build` con código 0. Los dos fallos conocidos de `mocks.spec.ts` (§0) no están en este filtro. **Navegador** (sesión simulada, sin API; los datos del select, puestos solo en la caché del navegador): `?deposito=` deja el número elegido y consulta; la lista cabe a 375 px y toma el ancho del campo a 1440 px; el menú de Admin y la barra de Servicios, como D5 y D19. El Diario de ingresos y el de salidas con datos quedan para la I. **Lista de revisión** (`patrones-de-interfaz.md` §3). *Diario de salidas:* 3, 6 bis (reporte, sin cambio), 17, 22 y 24 cumplen. *Menú:* 22 cumple (D1). *Diario de ingresos:* 3, 6 bis, 12 (subtotal), 17, 22 y 24 cumplen; 5 queda como estaba (la placa sin `VehiclePlateTag`, fuera de alcance por §11). *Movimientos por depósito:* 10, 15, 16, 17, 18 (dos líneas, PI-22), 22, 23 (copia de `WarehouseDepositSelect`) y 24 cumplen; 1, la tarjeta de filtros se queda (§2.8). *Servicios:* 1, 2, 3, 6, 7, 8, 11, 17 y 24 cumplen; 6 bis no aplica (catálogo). Los demás puntos no aplican a ninguna de las cinco. **DEC-002:** el rótulo del elegido lleva también «· Borrador», como su opción (D16). |
| I | Hecha (2026-12-21); QA del usuario aprobada el 2026-12-21 | BE `775b77a2`, FE `3744516a`; CHANGELOG BE `caf7ee79`, FE `1f910449`; fusión BE `7330baca`, FE `74f5361a` | Informe: `informe-qa-s12-f06-reportes-menu-2026-12-21.md`. **Rama:** `develop` no traía nada nuevo. **Hecho:** el select consulta C12-F06-01 por `movements-report-deposits.source.ts` y `.http.ts`; se borró lo de D20 y también `pending-integration.ts`, con los dos specs de f05 ajustados. **Defecto de BE-1 corregido:** el endpoint filtraba por `IsActive` y cerrar un depósito lo desactiva, así que los despachados no salían; ahora solo excluye los anulados y la prueba siembra `IsActive` como el dominio. **D12** dice «activos y no anulados»: se siguió su propia lista (Borrador, Confirmado y Cerrado) y RQ-247 (`DEC-002`); D12 y la ficha de C12-F06-01 quedan enmendadas. **Cifras:** unitarias 32 → 32; integración 19 → 19; Vitest 160 en 29 archivos → 165 en 30 (se sumó `test/unit/services`); `typecheck`, `eslint` y `build` en verde; modelo sin cambios pendientes. **QA12-F06-001 a 019:** PASA. **Cierre:** fusión `--no-ff` en `develop` por decisión del usuario, sin esperar el despliegue del L1 («QA aprobada, fusiona»). `develop` no se había movido; tras la fusión, `dotnet build` y `yarn typecheck` con 0 errores. Sin etiqueta ni despliegue. |
