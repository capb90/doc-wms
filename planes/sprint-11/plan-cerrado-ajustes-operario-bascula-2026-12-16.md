# Plan cerrado — Orden «más reciente primero», país y cantidad en Báscula, documento en dos líneas, N.º de producto del legacy y detalle de la entrada en la fila

> **Fecha:** 16 de diciembre de 2026.
>
> **Estado:** **aprobado por el usuario el 2026-12-16**, con las opciones recomendadas en P1 a P5 (todas A) y **P6 = A**, así que entra la fase FE-4 (§7). En ejecución (§9).
>
> **Origen:** el pedido del usuario del 2026-12-16, con seis ajustes que pidió el operario de báscula:
> 1. Que las tablas abran ordenadas del registro más nuevo al más antiguo, como ejemplo la de `/operations/weighbridge`, y que se aplique a todas las tablas de la aplicación.
> 2. En `/operations/weighbridge`, la nacionalidad (país) del vehículo en la misma columna de la placa, si la tiene registrada; y en `/operations/weighbridge/history`, también en la placa, en una línea nueva con texto pequeño.
> 3. En la columna «Mercancía» de `/operations/weighbridge`, la cantidad en una línea nueva.
> 4. En `/operations/weighbridge`, en la columna «Documento», el tipo y el número en una línea cada uno, el tipo abajo.
> 5. Conservar la numeración de los productos del legacy para buscarlos en los selectores y filtros: los operarios los conocen por ese número.
> 6. Un diseño de cómo quedaría el detalle de una entrada en `/operations/weighbridge/history` con fila expandible en lugar del drawer.
>
> El diseño del punto 6 está en el lienzo «Báscula · Entradas con detalle en la fila» (https://claude.ai/artifact/SgS4pdBJ1zNBuVQtuWsFQ7). Tres comentarios del usuario del 2026-12-16 lo ajustaron: el pesaje como en el drawer, los bloques sin huecos y sin «Registró». D19 describe la versión aprobada (versión del lienzo `1797449184-a961`).
>
> **Base:** BE `develop` `74fb1323`; FE `develop` `2f913d3`; docs `main` `1999faf`.
>
> **Rama:** `ac/ajustes-operario-bascula`, en el BE y en el FE, desde `develop`. Pasa a `develop` solo con la QA del usuario.
>
> **Backend:** sí. Contratos aditivos. **Migración:** una, `AddProductNumber` (BE-2). El despliegue a staging lleva `migrate` y el relleno de los números (D13), los dos con la aprobación del usuario.
>
> **Ejecución:** cada fase en su propia sesión (Opus 5.5, esfuerzo alto), lanzada por la sesión orquestadora, que registra aquí el cierre de cada fase. Notas de cierre en `code_workspace/.orquestacion/ajustes-operario-bascula/`, fuera de git. Pruebas acotadas a lo tocado en cada fase; la suite completa, en la fase I.
>
> **Rutas:** `B/` = `Backend/wms-api/`, `BA/` = `B/Wms.Application/`, `F/` = `Frontend/wms/`, `FW/` = `F/app/features/weighbridge/`, `D/` = `docs/`.

---

## 1. Estado actual (con su fuente)

### 1.1 Orden de las tablas (punto 1)

Barrido de las 147 tablas de la SPA (sin `app/pages/dev/`): 55 con `AppDataTable`, 86 con `DataTable` de PrimeVue y 6 `<table>` propias.

- **Cómo se ordena hoy.** `AppDataTable` guarda el orden en su estado (`createTableState({ sortField, sortOrder })`, `F/app/types/app-table.ts:70-99`). En modo `server` lo manda al API y, sin `sortField`, rige el orden por defecto del BE (`ListSorting<T>`, `B/Wms.Common/Wrappers/ListSorting.cs:12-128`). En modo `client` ordena en el navegador, pero solo si `sortField` es el de una columna (`F/app/components/app/AppDataTable.vue:361-379`): un orden sobre un campo que no es columna se ignora. Las tablas de PrimeVue y las propias muestran el orden del API.
- **No hay una regla general.** Hay decisiones puntuales: H-007/AF-25 (los historiales de Báscula, del más reciente al más antiguo), Facturas como tabla (la más reciente primero), `DEC-116` (Pendientes, «Más recientes»), Vigilancia y el historial de Bodega. `DEC-115` fija el paso 1 de «Consolidar facturas» «en el orden del API».
- **La cola de Báscula, el ejemplo del operario, va al revés:** el camión más antiguo arriba (`BA/Weighbridge/Queries/GetWeighbridgeQueue/GetWeighbridgeQueueHandler.cs:61-64`, con el tope de 100 camiones; en el FE, modo `client` sin orden, `F/app/pages/operations/weighbridge/index.vue:67`). El mismo API alimenta el panel de la cola del registro (`FW/components/WeighbridgeQueuePanel.vue`).

| Grupo | Tablas | Qué son |
| --- | --- | --- |
| A. Ya van del más reciente al más antiguo | 29 | Los tres historiales de Báscula, Vigilancia, depósitos de CE, salidas, levantes, tiquetes de entrada, recepciones y salidas de Bodega, novedades, montacargas, movimientos, pagos, facturas, auditoría, conductores, tasas de cambio, y las secciones de la ficha del depósito con fecha. Seis dependen del orden del BE y no muestran la flecha: Vigilancia › Historial (`F/app/pages/operations/entries/history.vue:219`), los tres historiales de Báscula, Conductores y Tasas de cambio |
| B1. Con fecha, ascendentes sin una razón escrita | 24 | La cola de Báscula; «Asignar cliente y tipo» de Pendientes (`F/app/features/billing/components/PendingAssignmentsDialog.vue:35`, pide `entryDate asc`); los camiones y las recepciones del depósito (`F/app/features/foreign-trade/components/DepositEntriesStage.vue:162`, `DepositWarehouseStage.vue:117`, `DepositListExpansion.vue:107`; API en `BA/ForeignTrade/Queries/GetWarehouseStorageEntries/GetWarehouseStorageEntriesHandler.cs:18`); entradas y levantes de la ficha del depósito (`F/app/features/warehouse/components/deposit-sheet/DepositSheetEntries.vue:27`, `DepositSheetReleases.vue:28`); los pagos y los cobros del grupo de una factura (`F/app/features/billing/components/invoice-table/InvoiceTableExpansion.vue:100` y `:290`, `invoice-page/InvoicePagePayments.vue:31`, `InvoiceGroupBlock.vue:45`); **y 14 de reportes** (reporte diario de báscula, abandono, inventario general, pólizas, inventario nacionalizado, facturación por depósito, cobros por servicio, anual, ingreso y salida diaria de mercancía, ingresos por agencia) |
| B2. Ascendentes a propósito (colas de trabajo o urgencia) | 6 | Bodega «Por recibir» («la más atrasada arriba», `F/app/pages/warehouse/receptions/index.vue:7`) y «Por cargar» («el reloj más viejo arriba», `F/app/pages/warehouse/exits/index.vue:5`); el aviso de Almacenamiento de Pendientes («el más antiguo primero», `F/app/features/billing/components/StorageDraftsDialog.vue:5`); el paso 1 de «Consolidar facturas» (`DEC-115`); Abandono y el reporte de candidatos a abandono (por urgencia) |
| C. «Más reciente» no aplica | 88 | Catálogos alfabéticos o por código (24: productos, terceros, usuarios, vehículos, ciudades, tarifas…) y tablas de detalle, formulario o cálculo (64: líneas de factura, retenciones, tarifas agrupadas con `rowGroupMode`, el kárdex con saldo corrido, los meses del reporte anual, las vistas previas de importación) |

### 1.2 País del vehículo (punto 2)

- El país es un texto del vehículo (`Vehicle.Country`, `B/Wms.Domain/Entities/Logistics/Vehicle.cs:13`), con los nombres de `F/app/utils/countries.ts` («Colombia», «Ecuador»…). Báscula lo pide en «Camión y conductor» (`FW/components/RegistrationTruckSection.vue:163-176`); los vehículos migrados pueden no tenerlo.
- El lector de entradas ya lo trae (`WeighbridgeTruckSnapshot.VehicleCountry`, `BA/Weighbridge/Common/Services/WeighbridgeEntryReader.cs:9-19`), pero la fila de la cola no lo expone (`BA/Weighbridge/Common/Dtos/WeighbridgeQueueItemDto.cs`) ni lo lee para los camiones «Sin iniciar» (`BareTruck`, `GetWeighbridgeQueueHandler.cs:75-80`). La fila del historial tampoco (`BA/Weighbridge/Queries/GetHistoryEntries/HistoryEntryRowDto.cs`; proyección en `GetHistoryEntriesHandler.cs:37-50`).
- La placa se pinta con `FW/components/VehiclePlateTag.vue` (PI-06) en la cola (`F/app/pages/operations/weighbridge/index.vue:122-124`) y en los historiales (`F/app/pages/operations/weighbridge/history/index.vue:110-112`, y sus pares `exits.vue` y `weighing-only.vue`).

### 1.3 Cantidad en «Mercancía» de la cola (punto 3)

La celda es un solo texto: «{producto} ({embalaje} · {peso}) +n» de la primera línea (`FW/utils/queue-display.ts:67-72`). El DTO lleva nombre, embalaje, peso y cuántas líneas más (`WeighbridgeQueueMerchandiseDto`, `WeighbridgeQueueItemDto.cs:65`; armado en `GetWeighbridgeQueueHandler.cs:202-210`). La cantidad ya está en la línea del lector (`WeighbridgeMerchandiseLine.Quantity`, `WeighbridgeEntryReader.cs:22`).

### 1.4 «Documento» de la cola (punto 4)

Hoy es una línea, «{tipo} · {número}» (`FW/utils/queue-display.ts:74-80`, D17 del plan de tipo de operación). En el historial de entradas ya va en dos líneas, pero con el tipo arriba en texto pequeño y el número abajo (`F/app/pages/operations/weighbridge/history/index.vue:126-132`). PI-05 pide «tipo y número de documento en dos líneas», sin fijar cuál va arriba.

### 1.5 Número de producto del legacy (punto 5)

- **El número que conocen los operarios** es casi seguro el «#» del «Diccionario de Productos» del legacy: `producto.id_producto`, un autoincremento (`bodegas-legacy/bodegas_schema.sql:1010-1021`). El diccionario es el selector que abren 16 módulos (báscula, ingresos, listas de empaque…), lo muestra en su primera columna y lo busca (`bodegas-legacy/modulos/mod_productos/listarproductos.php:36`, `:109-112`; `bodegas-legacy/includes/tablas/tablas-ajax.php:62-72`). En el volcado cargado hay 1.778 productos, del 1 al 1.779; producción tendría unos 384 más (el volcado de septiembre marca `AUTO_INCREMENT=2164`).
- **En la v2 el número se conservó a medias.** `Product` no tiene un campo para él (`B/Wms.Domain/Entities/Product/Product.cs:9-11`). El importador pone de SKU el alias del legacy o `LEG-{id_producto}` y une los productos de nombre repetido (`BA/Administration/LegacyImport/Importers/ProductsImporter.cs:49-50`, `:77-85`). En staging: 1.639 creados, **138 números unidos a otro producto** y 1 error (`D/planes/sprints-anteriores/migracion-staging/resultados/informe-despliegue-final-f3-2026-12-08.md:81`, `:96`). Todos los números quedan en `legacy_id_map` (Entity `Products`; `BA/Administration/LegacyImport/Common/LegacyIdMapService.cs:42-48`), que nada expone. Los productos creados en la v2 llevan `PRD-00001…` (`DEC-103`; `BA/Products/Common/ProductSkuSeries.cs`).
- **La búsqueda no sirve para el número.** `GET /product` busca el término «contiene» en nombre, SKU y descripción y ordena por nombre (`BA/Products/Queries/GetAllProducts/GetAllProductHandler.cs:17`, `:28-36`). Con «345» trae `LEG-345`, `LEG-1345`, `LEG-3450…`, `PRD-00345`, sin mostrar el número. Los unidos y los de alias no salen.
- **Selectores de producto:** `AppSearchSelect` con tres ayudantes casi iguales (`FW/composables/useCatalogSearch.ts:52-54`, `F/app/features/foreign-trade/composables/catalog.queries.ts:79-90`, `F/app/features/warehouse/composables/useWarehouseCatalogSearch.ts:53-55`), usados en Báscula (`FW/components/RegistrationGoodsLines.vue:104-119`), CE (`F/app/features/foreign-trade/components/EntryEditForm.vue:617-629`, `DepositProductDialog.vue:160-171`) y Bodega (`F/app/features/warehouse/components/DirectReceptionGoodsSection.vue:100-115`); `Select` con filtro en el cliente en dos reportes (`F/app/pages/reports/incoming-by-product.vue:138-148`, `general-inventory.vue:237-247`) y en Novedades (`F/app/pages/warehouse/novelties/index.vue:272-284`).
- **Filtros «Producto/Mercancía» de las tablas** (en el servidor, por nombre y descripción): `BA/ForeignTrade/Queries/GetDeposits/GetDepositsHandler.cs:69-74`, `GetEntryTickets/GetEntryTicketsHandler.cs:47-52`, `BA/Weighbridge/Queries/GetHistoryExits/GetHistoryExitsHandler.cs:35-40`, `BA/Warehouse/Queries/GetReceptions/GetReceptionsHandler.cs:40-46`, `GetInventoryMovements/GetInventoryMovementsHandler.cs:75-80`, `BA/Warehouse/Novelties/Queries/GetNovelties/GetNoveltiesHandler.cs:50`, `BA/Billing/Deposits/GetBillingDepositsQuery.cs:234-238`, Levantes (`F/app/pages/foreign-trade/releases/index.vue:105-110`) y `BA/Exits/Queries/GetExitGuidesQuery.cs:120`. La cola de Báscula filtra en el cliente sobre el texto de la mercancía.
- **Precedente:** los depósitos guardan su número del legacy en un campo propio (`WarehouseStorage.LegacyNumber`, `B/Wms.Domain/Entities/Warehouse/WarehouseStorage.cs:71`).

### 1.6 Detalle de la entrada en el historial (punto 6)

«Ver detalle» del menú de la fila abre `AppDetailDrawer` con `WeighbridgeEntryDetail` (`F/app/pages/operations/weighbridge/history/index.vue:155-171`; `FW/components/WeighbridgeEntryDetail.vue`): «1. Datos del vehículo y entrada», «2. Pesaje en báscula (kg)» con las cuatro tarjetas y «Pesajes del ciclo», «Tickets asociados» y «Factura y cobro». El drawer guarda `?id=` en la URL; nada de la app enlaza a esa URL. Es la regla PI-12 («el detalle de solo lectura va en un drawer»); la fila expandible es PI-13 (maestro-detalle, bloques `DepositTableBlock`, acciones solo en la fila), como Levantes.

---

## 2. Decisiones

### Punto 1 — Orden

- **D1. Regla general.** Toda tabla cuyos registros tengan fecha o consecutivo abre con el más reciente primero. En `AppDataTable` el orden va en el estado (`createTableState({ sortField, sortOrder: "desc" })`) para que se vea la flecha en la columna y el operario pueda cambiarlo. Quedan fuera:
  - los catálogos (orden alfabético o por código);
  - las tablas de detalle, formulario o cálculo de un documento;
  - las que llevan saldo corrido (kárdex) o filas agrupadas (`rowGroupMode`), que dependen del orden cronológico;
  - las colas de trabajo de otros roles (D6) y los reportes (D5).

  Se escribe como **PI-35** en `D/contexto/patrones-de-interfaz.md` y en `DEC-119`.
- **D2. Cola de Báscula.** Abre con el más reciente primero, con el orden por defecto en la columna «Espera» ascendente (`createTableState({ pageSize: 25, sortField: "waitingMinutes", sortOrder: "asc" })`, `F/app/pages/operations/weighbridge/index.vue:67`). El orden del API no cambia: así el tope de 100 sigue dejando fuera los más nuevos de un dato sucio, y el panel de la cola del registro queda igual. Las entradas de un mismo camión y sus duplicadas pendientes tienen la misma espera; el orden estable las deja juntas y en el orden de hoy.
- **D3. Flecha visible** en las tablas del grupo A que dependen del orden del BE: Vigilancia › Historial y los tres historiales de Báscula (`dateTimeEntry desc`) y Tasas de cambio (`fromDate desc`), si su columna es ordenable. Conductores no la lleva: su orden es por `createdAt`, que no es columna.
- **D4. Grupo B1 sin los reportes** (las 10 tablas de §1.1): más reciente primero.
  - «Asignar cliente y tipo»: `entryDate desc` en su estado.
  - Las demás, en el FE, con una utilidad común `newestFirst(rows, key)` en `F/app/shared/utils/table.ts`, sin tocar el orden del API, que usan también PDF, Excel y otras pantallas.
  - Si la fase encuentra en una de ellas un saldo corrido o una numeración por orden («Camión 1, 2…»), la deja como está y lo informa.
- **D5. Reportes (P2 = A):** no cambian. Son documentos que se compararon con los del legacy (`DEC-104`) y salen igual en pantalla, Excel y PDF.
- **D6. Colas de otros roles (P1 = A):** las 6 de B2 no cambian.
- **D7. Excel.** En modo `server`, el Excel sigue el orden de la tabla (reutiliza la consulta). Las tablas que cambian en modo `client` no exportan. La fase lo comprueba en cada tabla que toca.

### Punto 2 — País bajo la placa

- **D8.** `VehiclePlateTag` recibe `country?: string | null`. Con país, debajo de la etiqueta va una línea en texto pequeño atenuado (`text-xs text-muted-color`) con el país tal como está registrado («Ecuador»). Sin país no se pinta nada (ni «—»). Lo usan la cola y los tres historiales: Entradas, Salidas y Solo báscula (P4 = A).
- **D9.** Contratos aditivos:
  - `WeighbridgeQueueItemDto.VehicleCountry`: el del lector; en «Sin iniciar» y en la duplicada pendiente, `BareTruck` suma `e.Vehicle.Country`.
  - `HistoryEntryRowDto.VehicleCountry`: `e.EntryLog.Vehicle.Country`. Por P4 = A, también `HistoryExitRowDto` y `HistoryWeighingOnlyRowDto` (el lector ya trae el país: `entry.Truck.VehicleCountry`).
  - El filtro de la columna sigue siendo solo por placa.
  - El Excel de los tres historiales suma «País» después de «Vehículo» (P4 = A).

### Punto 3 — Cantidad en «Mercancía»

- **D10.** `WeighbridgeQueueMerchandiseDto` suma `Quantity` (decimal, nula sin dato): la cantidad de la primera línea, la del producto que se ve. La celda pasa a dos líneas: arriba, el texto de hoy; abajo, en texto pequeño atenuado, «Cantidad: 400» (formato es-CO), solo si hay cantidad. Con varias líneas («+n») es la cantidad de la primera, igual que el peso. La duplicada pendiente sigue con «Duplicada pendiente». El filtro de la columna no cambia.

### Punto 4 — «Documento» en dos líneas

- **D11.** En la cola, «Documento» va en dos líneas: arriba el número (`font-mono`), abajo el tipo en texto pequeño atenuado. Sin tipo (salidas), solo el número; sin número, «—». El filtro sigue buscando en el tipo y en el número.
- **D12 (P3 = A).** El historial adopta el mismo orden (número arriba, tipo abajo) en «Doc. entrada» de Entradas y en la columna equivalente de Salidas y Solo báscula, si la tienen. PI-05 se precisa: «el número arriba y el tipo abajo, en texto pequeño».

### Punto 5 — N.º de producto del legacy

- **D13. Campo propio.** El producto gana **«N.º»** (`Product.Number`, entero). Es el «#» del Diccionario de Productos del legacy (`id_producto`). Lleva índice único filtrado a no nulo (`idx_product_number`). El SKU no cambia (`DEC-103`). Migración `AddProductNumber` (columna nula: la llena el relleno).
- **D14. Relleno de las bases ya cargadas** (staging y las locales). Es un comando de Administración idempotente, `POST administration/legacy-import/product-numbers`, como `ReconcileDepositsCommand`:
  1. A cada producto con filas en `legacy_id_map` (Entity `Products`) le pone el **menor** `LegacyId` numérico. En los 138 unidos, el producto queda con su número más bajo, y los demás se siguen encontrando (D16).
  2. A los que quedan sin número (la semilla y los `PRD-`), en orden de creación, les pone máximo + 1.
  3. Solo llena vacíos. Devuelve un informe con los conteos.
  - El importador (`ProductsImporter`) pone el número al crear, y al unir si el producto no lo tiene, para el corte real.
- **D15. Productos nuevos** (Configuración, alta rápida de CE, Báscula y lista de empaque): N.º = máximo + 1, en la transacción del alta. El índice único es la guardia, con reintento como en `ProductSkuSeries`. No se edita a mano. El aviso del alta dice el número asignado.
- **D16. Búsqueda.**
  - En `GET /product`, un término de solo dígitos trae primero el producto con ese N.º y los que lo tienen como número unido en `legacy_id_map`; después, lo que coincida por nombre o descripción. El SKU no se busca con un término de solo dígitos, para que «345» no traiga `LEG-1345` ni `PRD-00345`.
  - Configuración › Productos suma el filtro `number` (igual exacto) y el orden `number` en la lista blanca.
  - La regla va en una clase pura (`ProductNumberSearch`, en `BA/Products/Common/`), con sus pruebas en `Wms.Tests`.
- **D17. Filtros de las tablas.** En los filtros «Producto/Mercancía» de §1.5, un término de solo dígitos también coincide por N.º exacto, con la misma expresión de D16. En la cola de Báscula (filtro en el cliente), el DTO de mercancía suma `ProductNumber` y el texto filtrable lo incluye.
- **D18. Dónde se ve (P5 = A).**
  - En los selectores de producto, la opción dice «345 · Arroz», con su segunda línea de hoy (embalaje o SKU). Son los tres ayudantes de `AppSearchSelect` y los `Select` de los dos reportes y de Novedades, con `filter-fields` que incluye el número.
  - Configuración › Productos suma la columna «N.º», primera, ordenable y con filtro.
  - `ProductDto` suma `number`.

### Punto 6 — Detalle en la fila (P6 = A)

- **D19.** En los tres historiales de Báscula (Entradas y, por P4 = A, Salidas y Solo báscula) sale el drawer. La primera columna expande la fila, como en Levantes, y se pueden abrir varias. La fila abierta sigue el lienzo aprobado: bloques `DepositTableBlock` **sin huecos**, en este orden:
  - **Primera línea:** «Entrada» y «Tiquete y factura», lado a lado (1,2 : 1) y de la misma altura.
    - «Entrada» lleva en la franja «Ingresó el {fecha} a las {hora}». En el cuerpo: motivo, modalidad, empresa y tipo, depósito con su estado y cliente; «Cliente» ocupa las dos columnas que quedan. **Sin «Registró»**, por comentario del usuario.
    - «Tiquete y factura» lleva en la franja el estado del cobro. En el cuerpo: tiquete, valor cobrado, peso declarado, factura y a quién se facturó, con la nota del cobro si la hay.
  - **«Mercancía»**, a todo el ancho: tabla de líneas (producto, embalaje, cantidad, peso) con su fila de total.
  - **«Pesaje en báscula (kg)»**, a todo el ancho, **igual que en el drawer**: las tarjetas de `detailWeightCards` en una sola fila (cuatro en entradas, tres en salida y solo báscula), con el rótulo y la leyenda arriba, y el valor y la fecha al pie. Debajo, «Pesajes del ciclo» con `detailWeighingRows`: Pesaje · Tipo · Peso (kg) · Fecha y hora, con el peso corregido tachado a la derecha y el motivo en el tooltip *(enmendado por `DEC-124`, 2026-12-17: sale el peso tachado: solo el vigente)*. Sale el pie «P. Mercancía» del primer lienzo. El aviso del manifiesto (`manifestExceedsText`) va como en el drawer.
  - Una entrada anulada abre con su motivo arriba, en rojo.
  - El detalle se carga al expandir, con las consultas de hoy (C-F03-25/26). En salida y solo báscula, los bloques se adaptan a sus datos (salida o tercero en lugar de depósito y cliente).
  - Lo que el lienzo muestra y el detalle no trae, sale. Hoy es solo «Pago»: no se agrega al detalle.
- **D20.** Las acciones quedan solo en el menú ⋮ de la fila (PI-13). Sale «Ver detalle» y entra «Ver en pantalla completa» (`cycles/[id]`). Sale el `?id=` del historial (nadie enlaza a él). Los historiales de Báscula quedan como excepción documentada de PI-12.

---

## 3. Contratos (aditivos)

| Contrato | Cambio |
| --- | --- |
| C-F03-21 cola (`WeighbridgeQueueItemDto`) | `vehicleCountry: string \| null`; `merchandise.quantity: number \| null`; `merchandise.productNumber: number \| null` (BE-2) |
| C-F03-22 historial de entradas (`HistoryEntryRowDto`) | `vehicleCountry: string \| null` |
| C-F03-23 y C-F03-24 (salidas y solo báscula) | `vehicleCountry: string \| null` (P4 = A) |
| `ProductDto` (`GET /product`, `GET /product/{id}`) | `number: number \| null`; `GET /product` acepta `number` (filtro exacto) y `sortField=number` |
| Nuevo: `POST administration/legacy-import/product-numbers` | Solo Admin. Respuesta: `{ fromLegacy, fromNextNumber, alreadySet, skipped }` |

Los esquemas Zod del FE suman los campos con `.nullable()`.

---

## 4. Fases

| Fase | Repo | Qué | Depende de | Puede ir a la vez con |
| --- | --- | --- | --- | --- |
| BE-1 | BE | D9 y D10: país y cantidad en la cola y en el historial; pruebas de integración de la cola y del historial con los campos nuevos | — | FE-1 |
| FE-1 | FE | D2, D3 (solo los historiales de Báscula), D8, D10, D11 y D12: la cola y los historiales de Báscula; specs de `VehiclePlateTag`, `queue-display` y de las páginas | Contrato de §3 (no espera el código de BE-1) | BE-1 |
| FE-2 | FE | D1, D3 (Vigilancia y Tasas de cambio), D4 a D7: el orden en el resto de la app; `newestFirst` con su spec; ajustar los specs que fijan órdenes | FE-1 cerrada (misma rama) | BE-2 |
| BE-2 | BE | D13 a D17: migración `AddProductNumber`, comando de relleno, importador, altas, búsqueda y filtros; pruebas en `Wms.Tests` (`ProductNumberSearch`, regla del relleno) e integración (relleno idempotente con unidos, alta con número, búsqueda numérica, un filtro de tabla) | BE-1 cerrada (misma rama) | FE-2 |
| FE-3 | FE | D17 (cola) y D18: selectores, Configuración › Productos, reportes y Novedades | BE-2 y FE-2 cerradas | — |
| FE-4 | FE | D19 y D20 (P6 = A), en los tres historiales | FE-3 cerrada | — |
| I | BE, FE, docs | Suite completa y compuertas; relleno en la base local; QA-OB-01 a 10 en el navegador; `DEC-119`, PI-35 y la precisión de PI-05 y PI-12; estado y planes | Todas | — |

Criterio de salida de cada fase: sus pruebas y el lint de lo tocado en verde; `yarn typecheck` sin errores si cambian tipos compartidos; en BE-2, `dotnet ef migrations has-pending-model-changes` limpio y la migración en el mismo commit; commit y push de la rama.

---

## 5. Casos de QA (fase I)

| Caso | Qué se verifica |
| --- | --- |
| QA-OB-01 | La cola abre con el camión más reciente arriba y la flecha en «Espera»; las duplicadas pendientes siguen junto a su camión; las pestañas de estado conservan el orden |
| QA-OB-02 | Historiales de Báscula y de Vigilancia con la flecha en «Fecha y hora» descendente; el Excel sigue el orden |
| QA-OB-03 | Las tablas de D4 (camiones y recepciones del depósito, ficha, pagos y cobros de una factura, «Asignar cliente y tipo») van del más reciente al más antiguo; los catálogos, el kárdex y las colas de otros roles y los reportes quedan como estaban |
| QA-OB-04 | País bajo la placa en la cola y en el historial; nada debajo si el vehículo no tiene país; «País» en el Excel de Entradas |
| QA-OB-05 | «Mercancía» de la cola con «Cantidad: n» en la segunda línea; con varias líneas, la de la primera |
| QA-OB-06 | «Documento» de la cola con el número arriba y el tipo abajo; una salida, solo el número; el filtro busca por tipo y por número (y en los historiales) |
| QA-OB-07 | El relleno en la base local: los productos del legacy quedan con su número (los unidos, con el menor); los `PRD-` y la semilla, con máximo + 1; repetirlo no cambia nada |
| QA-OB-08 | Un producto nuevo desde Báscula y desde Configuración toma el siguiente número |
| QA-OB-09 | En el selector de mercancía de Báscula, «345» trae primero el N.º 345 (y el producto que absorbió ese número); la opción muestra «345 · {nombre}»; los filtros «Mercancía» de la cola, Depósitos e Historial › Salidas encuentran por número |
| QA-OB-10 | En los tres historiales, la fila expandida muestra los bloques de D19 sin huecos y el pesaje como en el drawer; una anulada, su motivo; las acciones del menú siguen funcionando y «Ver en pantalla completa» abre el ciclo |

---

## 6. Riesgos

- **Relleno en staging (D14).** Es una escritura de datos: se corre con la aprobación del usuario después del `migrate`, con el respaldo previo del runbook. Es idempotente.
- **Corte real.** El volcado nuevo traerá productos que la v2 no tiene (hasta ~2.163). El importador ya pondrá su número (D14). Un producto creado en la v2 antes del corte con un número que el legacy también usa no choca, porque staging se recrea en el corte. Si alguna vez se cargara sobre una base con productos propios, el importador debe unir por número antes que por nombre: BE-2 lo deja así.
- **Specs con órdenes fijos.** FE-2 cambia órdenes que fijan varios specs y fixtures; los ajusta sin tocar las guardias.
- **Lectura del ejemplo.** Se toma la cola como la tabla que el operario quiere cambiar (hoy va del más antiguo al más reciente); los historiales ya están como pide.

---

## 7. Preguntas para el usuario

**Respuesta del usuario (2026-12-16):** «Apruebo el plan con las recomendadas y P6 = A»: P1 = A, P2 = A, P3 = A, P4 = A, P5 = A y P6 = A. Antes, tres comentarios suyos en el lienzo ajustaron el detalle (D19).

- **P1 — Colas de otros roles** (Bodega «Por recibir» y «Por cargar», Abandono, el aviso de Almacenamiento y el paso 1 de «Consolidar facturas»): hoy ponen arriba lo más atrasado o lo más urgente, a propósito.
  - **A (recomendada):** quedan como están.
  - **B:** también el más reciente primero.
- **P2 — Reportes** (14 tablas de reportes con fecha):
  - **A (recomendada):** no cambian. Son documentos cotejados con el legacy y salen igual en Excel y PDF.
  - **B:** el más reciente primero, en pantalla y en Excel.
- **P3 — Documento en el historial:**
  - **A (recomendada):** el historial también pasa a número arriba y tipo abajo, igual que la cola.
  - **B:** solo la cola. El historial queda con el tipo arriba.
- **P4 — Salidas y Solo báscula del historial:**
  - **A (recomendada):** reciben también el país bajo la placa y, si se aprueba el punto 6, la fila expandible.
  - **B:** solo Entradas.
- **P5 — N.º de producto:** se confirma que es el «#» del Diccionario de Productos del legacy y que los productos nuevos siguen la numeración.
  - **A (recomendada):** el número se ve en los selectores («345 · Arroz») y en Configuración › Productos, y los filtros lo aceptan.
  - **B:** además, en las celdas de producto de las tablas.
- **P6 — Diseño del punto 6:**
  - **A:** se aprueba el lienzo y entra la fase FE-4 (D19, D20).
  - **B:** ajustes al lienzo antes de planificarlo.
  - **C:** se queda el drawer.
  - Si se quieren «Registró» y «Pago» en el detalle, se agregan al detalle en BE-1.

---

## 8. Mensajes de commit sugeridos

- BE-1: `feat(bascula): país del vehículo y cantidad de la mercancía en la cola y el historial (BE-1, ajustes del operario de báscula)`
- FE-1: `feat(bascula): cola del más reciente al más antiguo, país bajo la placa, cantidad y documento en dos líneas (FE-1, ajustes del operario de báscula)`
- FE-2: `feat(tablas): el registro más reciente primero en las tablas con fecha (FE-2, ajustes del operario de báscula)`
- BE-2: `feat(productos): N.º de producto del legacy, relleno, numeración de los nuevos y búsqueda por número (BE-2, ajustes del operario de báscula)`
- FE-3: `feat(productos): N.º en los selectores, en Configuración y en los filtros (FE-3, ajustes del operario de báscula)`
- FE-4: `feat(bascula): detalle de la entrada en la fila expandible del historial (FE-4, ajustes del operario de báscula)`

---

## 9. Registro de ejecución

| Fase | Estado | Commit | Notas |
| --- | --- | --- | --- |
| BE-1 | **Cerrada el 2026-12-16** | BE `bfc37798` | `vehicleCountry` en la cola (también «Sin iniciar» y la duplicada pendiente) y en los tres historiales; `merchandise.quantity` de la primera línea. Sin migración. 207 pruebas de `Wms.IntegrationTests.Weighbridge.*` en verde. Desvío menor: el país de Entradas sale de `entry.Truck.VehicleCountry` (la misma columna) |
| FE-1 | **Cerrada el 2026-12-16** | FE `5b5b5e5` | La cola abre por «Espera» y los tres historiales con la flecha en «Fecha y hora»; país bajo la placa y «País» en el Excel; «Cantidad: n»; documento con el número arriba. Desvíos: los campos nuevos con `.nullable().default(null)`; «Espera» ordenaba por el texto y ahora por los minutos; en «Doc. entrada», sin número y con tipo, el tipo queda bajo «—»; el Excel de Salidas y Solo báscula pasó a `history-display.ts`. 241 pruebas de Báscula y guardias, lint y `typecheck` en verde |
| FE-2 | **Cerrada el 2026-12-16** | FE `66183ce` | `newestFirst` en `app/shared/utils/table.ts` (copia estable, vacíos al final, acepta una función como llave); las 10 tablas de D4 del más reciente al más antiguo, sin excepciones (ninguna con saldo corrido ni numeración); flecha visible en Vigilancia › Historial y Tasas de cambio, cuyo Excel sigue el orden. Las otras 10 no exportan. Efecto a mirar en la QA: las tarjetas «Servicios» de una factura en grupo también van del cobro más reciente. 857 pruebas, lint y `typecheck` en verde |
| BE-2 | **Cerrada el 2026-12-16** | BE `67fb1965` | Migración `AddProductNumber` (aplicada en local). `Product.Number` con `idx_product_number`; relleno `POST administration/legacy-import/product-numbers` (Admin, sin cuerpo, idempotente; no se corrió); altas con máximo + 1; importador por número primero; búsqueda numérica exacta primero y sin SKU; los nueve filtros «Producto/Mercancía» por número; `merchandise.productNumber` y `ProductDto.number`. Reglas fijadas: «0345» busca el 345, un número que no cabe en un entero solo busca por texto. **Despliegue:** `migrate`, luego el relleno, luego el uso (un alta previa tomaría el 1). 2.332 unitarias y 552 de integración de lo tocado en verde |
| FE-3 | **Cerrada el 2026-12-16** | FE `bec395c` | Utilidad única del rótulo «345 · Nombre» (`app/features/products/utils/product-label.ts`; el N.º con `String(n)`, sin miles) en los selectores de Báscula, Bodega y CE y en los dos reportes; «N.º» en Configuración › Productos (primera, orden en el servidor, filtro exacto, Excel); el filtro «Mercancía» de la cola acepta el N.º exacto (campo `filterMatch` de las columnas, sumado con «o»); el aviso del alta dice el N.º. **Sin número:** «Ajustar cantidad» del depósito y «Nueva novedad», porque sus opciones salen del depósito y ese API no trae el número. Un texto en el filtro «N.º» manda `number=0` (lista vacía). 454 pruebas, lint y `typecheck` en verde |
| FE-4 | **Cerrada el 2026-12-16** | FE `94f5169` | El detalle va en la fila expandible de los tres historiales, con un componente compartido de bloques sin huecos. El pesaje salió del drawer a `WeighbridgeWeighingSummary.vue`, que comparten la fila y `cycles/[id]`. Salieron el drawer, `useHistoryDrawer.ts` y `?id=`/`?camion=`. En el menú, «Ver detalle» pasó a ser «Ver en pantalla completa» (solo con ciclo). Después de una acción se vuelven a leer la lista y las filas abiertas. **No se muestra** (el detalle no lo trae): «Pago», el peso por línea en «Mercancía», el color del estado del cobro (llega como texto: gris) y las notas del cobro del lienzo. **Decidido donde el plan callaba:** el primer bloque se llama «Entrada» también en Salidas y Solo báscula; «Entrada» no repite conductor, país, documento ni manifiesto (están en la fila); «Valor cobrado» toma el del tiquete o, sin tiquete, el total del cobro. 292 pruebas de Báscula, lint y `typecheck` en verde |
| I | **Cerrada el 2026-12-16** | BE `c139446a`, FE `6853876` y `915d555`, docs `6f8bb20` | Compuertas: `Wms.Tests` 3964 → 4011, `Wms.IntegrationTests` 1315 → 1333, `yarn test` 1929 → 2002, `typecheck` 0, `build` correcto, lint 44 errores (los mismos), sin cambios de modelo pendientes. Relleno en `wmsdb` (sin productos del legacy: numeró los 15 del 1 al 15; la segunda corrida no cambió nada). QA-OB-01 a 10 PASA; QA-OB-03, la columna «N.º» de Configuración y el Excel se comprobaron por el código, el API y las pruebas, no en pantalla. Defectos corregidos: `DEF-F11-046` (fixtures sin N.º), `DEF-F11-047` (la fila expandida se cortaba a 1440), `DEF-F11-048` («Cantidad» a la izquierda) y `DEF-F11-049` (MAJOR: BE-2 dejó sin filtro «Mercancía» a Báscula › Salidas). `DEC-119`, PI-35 y ajustes a PI-05, PI-06 y PI-12. Informe: `informe-qa-ajustes-operario-bascula-2026-12-16.md`. **Falta la QA del usuario**; luego, la fusión en `develop` y el despliegue (`migrate`, el relleno y el uso, con su aprobación) |
| QA del usuario (1) | **Hecho el 2026-12-16** | FE `bd2fdd7` | Dos pedidos del usuario. **La pantalla completa del ciclo** (`cycles/[id]`) ocupaba 64rem y el encabezado todo el ancho: el cuerpo ya ocupa el ancho del encabezado, con las tarjetas del pesaje en una fila (`inlineWeights`); el drawer del depósito sigue en 2×2. **La columna «Repesa»** sale de Historial › Entradas y Salidas, con su filtro; el dato va en el bloque «Entrada» del detalle en la fila («Sí» con dos pesajes o más en el ciclo, como la columna): seis campos en entradas (depósito, «Repesa», cliente en la segunda línea; «Cliente» ya no ocupa dos columnas) y cuatro en salidas. El Excel conserva «Repesa». Specs de Báscula (211), lint de lo tocado y `typecheck` en verde; sin verificar en el navegador del panel, que quedó sin sesión |
| Fusión y despliegue | **Hecho el 2026-12-16** | BE `43cd4b2a`, FE `16e7f42` (`v1.0.0-rc.5`) | QA del usuario aprobada («Listo apruebo el QA, fusiona a develop y despliega en staging»). Fusionado en `develop` (BE `463b70ee`, FE `b361cab`), CHANGELOG y etiqueta `v1.0.0-rc.5`. En staging: respaldo `03540b76`, `migrate` (51 de 51), `up`, el relleno antes de publicar el frontend (1639 del legacy, 1 con el siguiente; la segunda corrida no cambió nada), frontend y `smoke` OK. Verificado: el pie y `GET /version` dicen `1.0.0-rc.5`, los conteos no cambian, los números van del 1 al 1780, y el historial de Entradas abre sin «Repesa» y con el detalle en la fila. Detalle en `contexto/estado.md` §3 |
