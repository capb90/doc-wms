# Plan cerrado — Fase 2 · QR en las etiquetas v2 y ficha del depósito para consultarla desde el celular

> **Fecha:** 2 de diciembre de 2026. **Estado:** Aprobado el 2026-12-02 («Apruebo el plan»); ejecutado e integrado en `fase-2` el 2026-12-02 (BE-1 `b8d960ab`, fusión `70e2a08a`; BE-2 `a78ee4ad`, fusión `d16c4d25`; FE-1 `2dccf7b`, fusión `39d2ba1`; FE-2 `74c021a`, fusión `d30864d`; I, con la corrección del título, FE `612affd`, fusión `bb468bf`). Ajustes de la QA del usuario del 2026-12-02 (§9: D2, D10 y D13), fusionados en `fase-2` (BE `654d00b3`, fusión `1eca0e9a`; FE `1d720b8`, fusión `c1065f6`). QA del usuario aprobada el 2026-12-02 («queda aprobado»): QA-QR-014 a 017 en PASA.
> **Origen:** pedido del usuario del 2026-12-02: «incorporar un lector QR y poner un QR en las etiquetas de CE que se pegan en la mercancía, la idea es que el operario pueda leer el QR y ver la información actualizada, para corroborar el estado aduanero, las cantidades, los movimientos, salidas, levantes, etc.». La evaluación se entregó el mismo día con cuatro recomendaciones. El usuario aprobó la 1 (consulta solo con sesión) y la 2 (lector dentro de la app) sin cambios, y comentó las otras dos: «Solo las de versión 2 V2 para todos los tipos de depósito y las de vehículo abra la misma ficha ya filtrada por ese camión» (D3, D4 y D8) y «Por el momento solo es consultas, pero nombrar qué acciones se podrían ejecutar para una implementación futura» (D16 y §7).
> **Base:** BE `fase-2` `8265af92`; FE `fase-2` `6195ace`; docs `main` `438cae9`. **Ramas:** `f2/qr-etiquetas` en los dos repos.
> **Alcance:** backend (una consulta nueva y el QR en las cuatro etiquetas v2) y frontend (la ficha del depósito y el lector). Sin migración ni parámetros nuevos. El formato legacy de las etiquetas no cambia.
> **Rutas:** relativas a `code_workspace/`. Prefijos: `B/` = `Backend/wms-api/`; `BA/` = `Backend/wms-api/Wms.Application/`; `BT/` = `Backend/wms-api/Wms.Tests/`; `BI/` = `Backend/wms-api/Wms.IntegrationTests/`; `F/` = `Frontend/wms/app/`; `FT/` = `Frontend/wms/test/`; `D/` = `docs/`.

---

## 0. Instrucciones para el ejecutor

1. Lee este plan completo. §1 manda sobre el resto.
2. **Ramas:** `f2/qr-etiquetas`, creada desde `fase-2` en cada repo. El frontend arranca **después** de que el plan de vistas móviles (`D/planes/sprint-11/plan-cerrado-f2-vistas-moviles-vigilancia-bodega-2026-12-02.md`) tenga su FE-1 fusionada en `fase-2` (hecho: FE `d61488a`): la ficha usa `mobileCards` de `AppDataTable` (D10). Si FE-4 de ese plan (la PWA) ya está fusionada, aplica también D15.
3. **Una fase por turno** (§3), con su commit, su push y su fusión `--no-ff` en `fase-2` (`DEC-081`). El backend (BE-1, BE-2) y el frontend (FE-1, FE-2) pueden ir en paralelo, porque el contrato de §2 está cerrado. FE-1 se integra contra el API real, sin datos simulados.
4. **Sin staging:** el despliegue sigue siendo el único del final (`DEC-081`).

---

## 1. Decisiones

**Lo que ya existe** (revisado el 2026-12-02 sobre las bases de arriba):

| Pieza | Dónde | Uso en este plan |
| --- | --- | --- |
| QR de la guía con QRCoder (PNG, corrección M, 10 px por módulo) | `BA/ForeignTrade/Common/Services/GuideQrCode.cs` | Mismo generador, con corrección Q (D5) |
| Enlace del QR: `{Frontend:BaseUrl}/{ruta}/{token}` | `BA/ForeignTrade/Common/Services/DispatchGuideVerificationOptions.cs:39`; `DispatchGuidePdfService.cs:151` | Misma base `Frontend:BaseUrl` (D4) |
| Página pública de la guía y su exclusión en el middleware | `F/pages/verificar/guia/[token].vue`; `F/middleware/auth.global.ts:21` | **No** se copia: la ficha exige sesión (D2) |
| Etiquetas v2: importación, exportación, inspección y tarjeta por vehículo | `BA/ForeignTrade/Common/Services/Pdf/V2/V2LabelRenderer.cs:29-82`; elección del dibujo en `LabelGenerationService.cs:497-516` | Llevan el QR (D3) |
| Bloque derecho del encabezado de la etiqueta («DEPÓSITO NO.», número y Code 128) | `V2DocumentHeader.ClientNumberWithBarcode` (`…/Pdf/V2/V2DocumentHeader.cs:18`), usado solo por la etiqueta (`V2LabelRenderer.cs:128`) | El QR va a su lado (D5) |
| Code 128 con el número del depósito en todas las etiquetas | `LabelGenerationService.cs:91, 172, 255, 376` | El lector también lo lee (D11): sirve con las etiquetas ya impresas |
| Número de depósito único | índice `idx_warehouse_storage_number_unique` (`B/Wms.Infrastructure/Persistence/Configurations/Warehouse/WarehouseStorageConfiguration.cs:83`) | Llave de la ficha (D4) |
| Consultas que ya traen los datos | `GetStockByWarehouseStorage`, `GetWarehouseStorageMovements`, `GetProductPlacements` (`BA/Warehouse/Queries/`); `GetExitsQuery` con filtro `WarehouseStorageId` (`BA/Exits/Queries/GetExitsQuery.cs:25, 105`); `GetImportDepositDetail`, `GetExportDepositDetail` y `GetInspectionDepositDetail` (`BA/ForeignTrade/Queries/`); `AbandonmentCalculator` | Fuentes de la ficha (D7) |
| Permiso de los reportes de inventario: Admin, CE, Bodega y Facturación | `WmsPolicyRoles.InventoryReportAccess` (`BT/Security/WmsPolicyRolesTests.cs:31`) | Permiso de la ficha (D2) |
| Impresiones de la etiqueta, con fecha y número | `WarehouseStorageLabelPrint` (`B/Wms.Domain/Entities/ForeignTrade/WarehouseStorageLabelPrint.cs`); `LabelPrintNumber` | Aviso de etiqueta desactualizada (D9) |
| Tras iniciar sesión, cada rol va a su inicio, sin volver a la página pedida | `F/features/auth/composables/useLogin.ts:21`; `F/middleware/auth.global.ts:44` | Se agrega la vuelta, solo para la ficha (D12) |

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D1 | **Qué se construye.** <br>• Un **QR** en las cuatro etiquetas v2 (D3). Abre la **ficha del depósito** con los datos del momento. <br>• La **ficha del depósito**: una página de solo consulta, pensada para el celular (D6 a D10). <br>• Un **lector dentro de la app**, «Escanear etiqueta», que lee el QR y también el Code 128 (D11). <br>• **Sin acciones** en la ficha. Las que podrían venir después están en D16 y §7 | Usuario, 2026-12-02 |
| D2 | **Ajustada por la QA del usuario (§9): la ficha la ve cualquier usuario con sesión.** **Solo con sesión.** La ficha no es pública, a diferencia de la verificación de la guía (`DEC-060`). <br>• *Por qué:* la etiqueta está pegada en la mercancía y la puede escanear cualquiera (conductores, clientes, terceros), y las cantidades, el cliente, los levantes y los movimientos son información comercial. <br>• **Permiso:** la política existente `InventoryReportAccess` (Admin, Comercio Exterior, Bodega y Facturación). No se crea una política nueva. Vigilancia y Báscula no la ven. No se quita nada a ningún rol (`DEC-005`). <br>• **Otro rol con sesión:** el API responde 403 y la ruta lleva a `/access-denied`, como hoy. <br>• **Sin rate limit propio:** el API ya exige sesión | Recomendación 1 de la evaluación, aprobada sin cambios |
| D3 | **Qué etiquetas llevan el QR: solo las v2, de todos los tipos de depósito.** <br>• etiqueta del depósito de importación (`V2LabelRenderer.Render(ImportLabelData)`); <br>• etiqueta de exportación y de inspección (`Render(DepositLabelData)`); <br>• tarjeta por vehículo de los tres tipos (`Render(VehicleLabelData)`). <br>Los renderizadores legacy (`Legacy*LabelRenderer.cs`) **no cambian**, y su PDF sale idéntico. Con `LABEL_FORMAT` en `LEGACY` no se imprime QR. El QR se genera solo si el formato es `V2`. | Usuario, 2026-12-02: «Solo las de versión 2 V2 para todos los tipos de depósito» |
| D4 | **Qué lleva el QR.** Un enlace absoluto, sin firma ni token, porque la ficha exige sesión (D2): <br>• **etiqueta del depósito:** `{Frontend:BaseUrl}/deposito/{número}`; <br>• **tarjeta por vehículo:** `{Frontend:BaseUrl}/deposito/{número}?camion={warehouseStorageEntryId}` (D8). <br>**Reglas:** <br>• el número va con `Uri.EscapeDataString`; <br>• `Frontend:BaseUrl` es la misma configuración del QR de la guía, con el mismo valor por omisión (`http://localhost:3000`); <br>• **nada se guarda en la base**, así que el QR cubre también los depósitos que ya existen; <br>• el QR no cambia con las cantidades, así que un cambio de saldo no obliga a reimprimir por el QR (la etiqueta se sigue reimprimiendo por su texto, como hoy). <br>**Dónde se arma:** una clase pura nueva, `DepositSheetLink` (`BA/ForeignTrade/Common/Services/DepositSheetLink.cs`), con `Path = "deposito"` y `Url(string frontendBaseUrl, string number, Guid? entryId)` | `DispatchGuideVerificationOptions.VerificationUrl`; índice único del número |
| D5 | **Cómo se dibuja el QR.** <br>• **Generador:** `DepositSheetQrCode.Generate(string url)` (`BA/ForeignTrade/Common/Services/DepositSheetQrCode.cs`), con QRCoder `PngByteQRCode`, **corrección Q** (aguanta más suciedad y dobleces que la M de la guía) y 10 px por módulo. Si falla, devuelve un arreglo vacío, con el contrato de `GuideQrCode`. `GuideQrCode` no cambia. <br>• **Lugar:** en el encabezado, a la izquierda del bloque «DEPÓSITO NO.», un cuadrado de **72 pt (2,54 cm)** alineado arriba, separado 9 pt del bloque. Debajo, en 6,5 pt y en `ClientPdfStyle.ClientLabel`, la leyenda «Escanee para ver el estado actual». <br>• **Componente:** un método nuevo, `V2DocumentHeader.ClientNumberWithBarcodeAndQr(container, caption, number, barcode, qr)`. `ClientNumberWithBarcode` se conserva: sin QR, el resultado es el mismo dibujo de hoy. <br>• **Sin QR** (arreglo vacío): la etiqueta sale como hoy, sin el cuadrado y sin la leyenda. <br>• **Datos:** `ImportLabelData`, `DepositLabelData` y `VehicleLabelData` suman `byte[] QrCode` (por omisión `[]`). Los legacy no lo leen. <br>• **Medida final:** se valida en la QA del usuario, con la etiqueta impresa en la impresora real. Si 72 pt no se lee a la distancia del operario, se ajusta sin reabrir el plan, entre 72 y 96 pt | Riesgo de impresión de la evaluación |
| D6 | **La consulta de la ficha.** <br>• **Endpoint:** `GET /deposit-sheets/{warehouseStorageNumber}?entryId={guid}`, en un controlador nuevo, `DepositSheetsController` (`B/Wms.Api/Controllers/v1/DepositSheetsController.cs`), con `[Authorize(Policy = "InventoryReportAccess")]`. <br>• **Consulta:** `GetDepositSheetQuery(string Number, Guid? EntryId)` en `BA/Warehouse/Queries/GetDepositSheet/`. <br>• **Número:** se busca sin distinguir mayúsculas y sin espacios a los lados. <br>• **Errores:** un número inexistente responde 404 «No existe un depósito con el número {número}.». Un `entryId` que no es de ese depósito, o que está anulado, responde 404 «El camión no pertenece al depósito {número}.». <br>• **Depósitos anulados:** se muestran, marcados (D7, encabezado). <br>• **Solo lectura:** `AsNoTracking`, sin escribir auditoría. <br>• **Contrato:** §2 | Patrón de `GetStockByWarehouseStorage` |
| D7 | **Qué muestra la ficha**, de arriba abajo, con las reglas de cálculo que ya usa el sistema. La ficha no inventa ninguna regla: si un valor no coincide con la pantalla de origen, la fuente manda. <br>1. **Encabezado:** <br>  – número y modalidad (Importación, Exportación o Inspección); <br>  – estado del depósito, con sus textos de hoy; <br>  – **estado aduanero:** en importación, «Nacionalizado» o «Sin nacionalizar» (nota de `DEC-080` del 2026-11-26); en exportación e inspección, el texto de su banda («Mercancía para exportación», «Inspección aduanera»); <br>  – cliente, documento principal (`LabelDocumentLine`), fecha de ingreso y días en bodega; <br>  – **solo en importación:** prórroga (registrada o no) y fecha de abandono (`AbandonmentCalculator`), con aviso si faltan 10 días o menos, como la alerta de hoy. <br>  – **Anulado:** una franja roja «Depósito anulado el {fecha}: {motivo}» sobre todo lo demás. <br>2. **Aviso de etiqueta** (D9). <br>3. **Productos:** por cada uno, la mercancía, el embalaje, el estado aduanero del producto (en importación: Sin nacionalizar, Parcial o Nacionalizado), y las cantidades ingresada, levantada (solo en importación), despachada, reservada en salidas en Borrador (`DEC-081`) y **disponible**. El disponible es el mismo número de Bodega › Inventario › Existencias (`GetStockByWarehouseStorage`). <br>4. **Levantes** (solo en importación): por levante, el número de aceptación y su fecha, el número de levante y su fecha, y los productos con su cantidad. Son los mismos datos de la tabla de nacionalización de la etiqueta v2. <br>5. **Salidas:** por salida, el número de guía (o «Borrador»), la fecha, el estado (con las anuladas), las placas y las cantidades por producto (`GetExitsQuery` con `WarehouseStorageId`). <br>6. **Camiones de ingreso:** placa, fecha de ingreso y cantidad declarada por producto, sin las entradas anuladas. <br>7. **Ubicaciones:** por producto, el código de cada ubicación con su cantidad (`GetProductPlacements`). <br>8. **Movimientos:** los últimos 20 (`GetWarehouseStorageMovements`), con fecha, tipo, producto, cantidad y stock resultante (`NewStock` de `InventoryMovementDto`), y el enlace «Ver todos» (D10). <br>9. **Novedades:** cuántas hay por tipo, con las 5 últimas (fecha, tipo, producto, cantidad). **Solo para los roles de `NoveltyReadAccess`** (Admin, Bodega y CE). Para Facturación, el API devuelve `novelties: null` y la sección no sale, así que nadie gana acceso a algo que hoy no ve. <br>**Sin datos de personas** en los documentos y en los casos de QA (`DEC-007`). La ficha muestra el nombre del cliente, como las demás pantallas | Usuario: «estado aduanero, las cantidades, los movimientos, salidas, levantes, etc.» |
| D8 | **La tarjeta por vehículo abre la misma ficha, filtrada por ese camión** (`?camion={entryId}`). <br>• **Encabezado:** una ficha con el filtro, «Camión {placa} · ingresó el {fecha}», y el botón «Ver todo el depósito», que quita el filtro. <br>• **Productos:** suma la columna «Ingresó en este camión» y solo lista los productos que trajo. Los demás valores son del depósito. <br>• **Camiones de ingreso:** solo ese camión. <br>• **Levantes, salidas, ubicaciones, movimientos y novedades:** son del depósito y no se reparten por camión. Su título lleva «del depósito», para que nadie los lea como del camión. <br>• **El filtro solo cambia lo que se ve:** el API devuelve los mismos datos más el bloque `vehicle` (§2) | Usuario, 2026-12-02: «las de vehículo abra la misma ficha ya filtrada por ese camión» |
| D9 | **Aviso de etiqueta desactualizada.** Compara la última impresión de la **etiqueta del depósito** (`WarehouseStorageLabelPrint` sin `WarehouseStorageEntryId`, acción de impresión, no de descarga) con el último movimiento de stock del depósito: <br>• **sin impresiones:** «La etiqueta de este depósito no se ha impreso.»; <br>• **movimientos después de la impresión:** «Hubo movimientos después de la última impresión de la etiqueta ({fecha}, Impresión # {n}). Las cantidades impresas pueden no coincidir: pida a Comercio Exterior reimprimirla.»; <br>• **sin movimientos posteriores:** sin aviso. <br>No guarda nada y no necesita migración. No compara cantidades impresas, porque la impresión no las guarda | Evaluación; `WarehouseStorageLabelPrint` sin cantidades |
| D10 | **Ajustada por la QA del usuario (§9): una sola columna y todos los roles.** **La página de la ficha:** `F/pages/deposito/[numero].vue`. <br>• **Pantalla:** el layout `default`, con `requiredRoles: ["Admin", "Warehouse", "ForeignTrade", "Billing"]` y el encabezado de página de los listados (`patrones-de-interfaz.md`). En el celular, una columna; desde 992 px, dos (encabezado y productos a la izquierda, el resto a la derecha). <br>• **Secciones:** cada una en una tarjeta con título. Los estados, con `Tag` y la severidad que ya usa cada pantalla. Los números, en es-CO (`DEC-082`). <br>• **Tablas** (productos, salidas, movimientos): `AppDataTable` con `mobileCards`, según el plan de vistas móviles. <br>• **Botones:** <br>  – «Escanear otra» (a `/escanear`) y «Actualizar» (vuelve a consultar). <br>  – **Solo para Admin y CE:** «Abrir en Comercio Exterior», que lleva al detalle del depósito (`/foreign-trade/{imports|exports|inspections}/{depositId}`). <br>  – **«Ver todos» de Movimientos:** lleva a `/reports/warehouse-movements?deposito={número}`. Esa página aprende a leer `deposito` de la URL y a consultar con él. <br>• **Datos frescos:** TanStack Query vuelve a consultar al volver a la pestaña, como el resto de la app, y no guarda nada sin conexión (D15). <br>• **Errores:** el 404 muestra el mensaje del API con «Escanear otra». Sin conexión sale el aviso de siempre (`AppConnectionBanner`). <br>• **Diseño:** sigue `D/contexto/patrones-de-interfaz.md` y el aspecto real de la app | Patrones de interfaz; plan de vistas móviles D2 |
| D11 | **El lector dentro de la app:** la página `F/pages/escanear.vue`, «Escanear etiqueta». <br>• **Librería:** `barcode-detector` (ponyfill sobre `zxing-wasm`), con `yarn add`. Se usa siempre el ponyfill, no la API del navegador, para que Android y iPhone se comporten igual. Formatos: `qr_code` y `code_128`. <br>• **El `.wasm` se sirve desde la propia app,** no desde una CDN: se importa con `?url` y se pasa a `prepareZXingModule` (`locateFile`). Así no sale ninguna petición a terceros. El ejecutor confirma la API exacta de la versión que instale. <br>• **Cámara:** `getUserMedia` con `facingMode: "environment"`, en un `<video>` a todo el ancho con un recuadro guía. Lee cada 250 ms y se apaga al salir de la página o al leer un código. <br>• **Linterna:** botón «Linterna» si la cámara la ofrece (`torch` en las capacidades de la pista); si no, no aparece. <br>• **Al leer:** el celular vibra (`navigator.vibrate(100)` si existe) y la página navega a la ficha. <br>• **Qué hace con lo leído:** una función pura, `resolveScannedCode(text)` (`F/features/warehouse/utils/scanned-code.ts`): <br>  – una URL con la ruta `/deposito/{número}` (con o sin `?camion=`) → esa ruta, **sea cual sea el dominio**. Así, las etiquetas impresas siguen sirviendo si el dominio cambia, y el lector nunca abre un sitio externo; <br>  – un texto sin `/` ni espacios (el Code 128) → `/deposito/{texto}`; <br>  – otra cosa → «Este código no es de una etiqueta del WMS.», y sigue leyendo. <br>• **Sin cámara** (permiso negado, sin HTTPS o sin dispositivo): el mensaje «No se pudo usar la cámara. Revise el permiso de la cámara para este sitio en el navegador.». <br>• **Siempre visible:** el campo «Número de depósito» con «Consultar», para cuando la etiqueta está dañada | Recomendación 2 de la evaluación, aprobada; Code 128 de las etiquetas ya impresas |
| D12 | **Escanear con la cámara del celular, sin sesión.** El QR abre el navegador en `/deposito/…`. Sin sesión, el middleware lleva a `/auth/login?redirect=/deposito/…`, y tras iniciar sesión, `useLogin` vuelve a esa ruta en lugar del inicio del rol. <br>• **Seguridad:** la vuelta **solo** acepta rutas internas que empiezan por `/deposito/` (sin `//`, sin esquema). Cualquier otro `redirect` se ignora. Las demás rutas siguen como hoy. <br>• **Excepciones:** si el usuario debe cambiar la contraseña, va primero a cambiarla, como hoy, y el `redirect` se pierde. Si su rol no tiene la ficha, llega a `/access-denied` | `F/middleware/auth.global.ts:44`; `F/features/auth/composables/useLogin.ts:21` |
| D13 | **Ajustada por la QA del usuario (§9): en la barra superior y en Inventario, fuera del menú.** **Dónde aparece «Escanear etiqueta»:** <br>• en el menú de **Bodega**, como primer elemento, con el ícono `fa-qrcode`; <br>• en el menú de **Comercio Exterior**, junto a los depósitos; <br>• como botón en la barra de **Bodega › Inventario**. <br>Facturación no tiene entrada en el menú, pero abre la ficha desde el QR o con la URL. La página `/escanear` usa los mismos roles de la ficha. `role-routes` y el inicio de cada rol (`DEC-089`) no cambian | Los operarios de Bodega trabajan en el celular (plan de vistas móviles) |
| D14 | **Pruebas en el celular.** La cámara del navegador exige HTTPS, salvo en `localhost`. <br>• **En local:** se prueba con la cámara del computador en `http://localhost:3000`, y con una etiqueta impresa o en pantalla. <br>• **En un celular real:** en la QA del usuario, con el despliegue final o con un túnel HTTPS que él apruebe. El agente no expone el servidor local por su cuenta. <br>• **Staging** ya tiene HTTPS (`Frontend__BaseUrl` en `B/deploy/staging/compose.staging.yaml:56`) | `DEC-006` |
| D15 | **Convivencia con la PWA** (plan de vistas móviles, D14): el service worker no guarda datos del API, así que la ficha siempre muestra los datos del servidor. El `.wasm` del lector **no** entra al `precache`: se descarga la primera vez que se abre «Escanear etiqueta». Si FE-4 de ese plan ya está fusionada, se verifica que `globPatterns` no incluya `*.wasm`; si no lo está, se deja la nota para su ejecutor | Plan de vistas móviles D14 |
| D16 | **Solo consulta en esta versión.** La ficha no ejecuta acciones. Las que podrían venir después, cada una con su propio plan, están en §7 | Usuario, 2026-12-02: «Por el momento solo es consultas» |
| D17 | **Decisión nueva: `DEC-061`**, «QR de la etiqueta v2 y ficha del depósito», en el bloque de documentos impresos de `D/contexto/decisiones.md`. Su texto está en §6. La registra la fase I | Numeración libre en el bloque `DEC-060…069` |

---

## 2. Contrato del API

`GET /deposit-sheets/{warehouseStorageNumber}?entryId={guid}` → `ApiResponse<DepositSheetDto>`; 404 (D6); 403 para los roles fuera de `InventoryReportAccess`.

```text
DepositSheetDto
  warehouseStorageId: guid
  depositId: guid                      id de la modalidad (para «Abrir en Comercio Exterior»)
  number: string
  modality: "Import" | "Export" | "Inspection"
  status: string                       el WarehouseStorageStatus de hoy
  customsStatus: "Nationalized" | "NotNationalized" | "Export" | "Inspection"
  customerName: string | null
  documentLine: { label: string, value: string } | null
  entryDate: datetimeoffset | null
  daysInStorage: int | null
  cancellation: { at: datetimeoffset, reason: string | null } | null
  abandonment: { hasExtension: bool, abandonmentDate: date, daysRemaining: int, status: "EnPlazo" | "EnAlerta" | "EnAbandono" } | null   solo importación, en el universo de abandono (BE-1)
  labelNotice: { kind: "NeverPrinted" | "MovementsAfterPrint", lastPrintAt: datetimeoffset | null, printNumber: int | null } | null
  vehicle: { entryId: guid, plate: string, entryDate: datetimeoffset | null } | null   solo con entryId
  products: [{
    warehouseStorageProductId: guid, productName: string, packagingName: string | null,
    customsStatus: "NotNationalized" | "Partial" | "Nationalized" | null,          null fuera de importación
    entered: decimal, released: decimal | null, dispatched: decimal, reserved: decimal, available: decimal,
    enteredInVehicle: decimal | null                                               solo con entryId
  }]
  releases: [{ acceptanceNumber, acceptanceDate, releaseNumber, releaseDate, lines: [{ productName, quantity }] }]   vacío fuera de importación
  exits: [{ exitId, exitNumber, guideNumber: string | null, date, status: string, plates: string, lines: [{ productName, quantity }] }]   date = confirmación o, en Borrador, creación; del más nuevo al más viejo
  entries: [{ entryId, plate, entryDate, lines: [{ productName, declaredQuantity }] }]   solo el camión con entryId
  placements: [{ productName, locations: [{ code, quantity }] }]
  movements: [{ date, type: string, sourceType: string, productName, quantity, newStock }]          los últimos 20, del más nuevo al más viejo
  novelties: { countsByType: [{ type, count }], latest: [{ date, type, productName, quantity, damagedQuantity, missingQuantity, surplusQuantity }] } | null   null sin NoveltyReadAccess; sin las anuladas
```

- **Cantidades** con `decimal` y fechas en `DateTimeOffset`, como el resto del contrato.
- **Precisiones de BE-1** (2026-12-02), sin cambiar ninguna decisión:
  - `abandonment` trae los días que faltan y el estado de `AbandonmentCalculator` en lugar del booleano `alert`, y solo sale en el universo de abandono (`AbandonmentReader`: Borrador o Confirmado con mercancía sin nacionalizar). La ficha avisa con `EnAlerta` y `EnAbandono`.
  - `dispatched` es lo despachado por guías vigentes (`DepositOverviewReader`), el mismo número del detalle de Comercio Exterior.
  - `labelNotice` es nulo en un depósito anulado: ya no se reimprime su etiqueta.
  - Se suman `exitNumber`, `sourceType` y las cantidades dañada, faltante y sobrante de la novedad, que la ficha puede mostrar.
- **Frontend:** el esquema Zod en `F/features/warehouse/contracts/deposit-sheet.ts` y el servicio en `F/features/warehouse/services/deposit-sheet.http.ts`, con el patrón de `inventory.http.ts`.

---

## 3. Fases

| Fase | Repo | Contenido | Depende de |
| --- | --- | --- | --- |
| BE-1 | BE | Consulta y endpoint de la ficha (D2, D6 a D9) | — |
| BE-2 | BE | QR en las cuatro etiquetas v2 (D3 a D5) | — |
| FE-1 | FE | Ficha del depósito, vuelta tras el login y «Ver todos» (D8, D10, D12) | BE-1; FE-1 de vistas móviles |
| FE-2 | FE | Lector «Escanear etiqueta» y entradas del menú (D11, D13, D15) | FE-1 |
| I | BE, FE y docs | Integración, QA local y documentos (D17, §5 y §6) | Todas |

### BE-1 · Consulta de la ficha

> **Estado:** cerrada el 2026-12-02 (BE `b8d960ab`, fusión en `fase-2` `70e2a08a`). `Wms.Tests` 3.411 → 3.435 y `Wms.IntegrationTests` 1.171 → 1.178, en verde; `has-pending-model-changes` limpio. Revisada contra la base local (depósito de importación con 2 levantes y 5 salidas: 1.920 ingresado − 985 despachado − 133 reservado = 802 disponible; filtro por camión; 403 a Vigilancia; sin novedades para Facturación; 404 con su mensaje). Las precisiones del contrato están en §2.

- **Archivos:** `DepositSheetsController.cs`, `GetDepositSheet/` (consulta, manejador y DTO) y el registro del controlador en `ControllerAuthorizationTests` (`BT/Security/ControllerAuthorizationTests.cs`), con `InventoryReportAccess`.
- **Reutilización:** el manejador reutiliza los cálculos existentes (D7). Si un cálculo vive dentro de otro manejador, se extrae a un servicio o una clase pura compartida, **sin cambiar** su resultado. Las pruebas existentes de ese manejador deben seguir en verde.
- **Pruebas en `BT/`:**
  - el aviso de etiqueta (D9), como clase pura, con sus tres casos;
  - el armado del filtro por camión (D8).
- **Pruebas en `BI/`:**
  - 404 por número y por camión ajeno;
  - 403 para Vigilancia y Báscula;
  - `novelties` en `null` para Facturación;
  - el depósito anulado trae `cancellation`;
  - el disponible coincide con `GetStockByWarehouseStorage` en un depósito con una salida en Borrador y otra confirmada;
  - con `entryId`, `enteredInVehicle` y `entries` solo de ese camión.
- **Criterio de salida:** compuertas de §4 y la respuesta revisada por Swagger contra un depósito de importación con levantes y salidas de la base local.

### BE-2 · QR en las etiquetas v2

> **Estado:** cerrada el 2026-12-02 (BE `a78ee4ad`, fusión en `fase-2` `d16c4d25`). `Wms.Tests` 3.435 → 3.449 y `Wms.IntegrationTests` 1.178 → 1.178 (la prueba de formatos ahora cuenta el QR), en verde; `has-pending-model-changes` limpio. Las seis etiquetas v2 de la base local (depósito y tarjeta de importación, exportación e inspección) salen en una página, con la leyenda bajo el QR, y su QR abre la URL esperada: evidencias en `evidencias-qr-etiquetas/`. Dos ajustes de la verificación, sin cambiar decisiones: (1) la leyenda no se puede buscar en los bytes del PDF, porque la fuente va en subconjunto; las pruebas cuentan la imagen cuadrada del QR y las páginas, y la leyenda se revisó con `pdftotext`; (2) el QR se leyó con `BarcodeDetector` en el navegador integrado, no con un celular; la lectura con un celular real queda para la QA del usuario. Legacy: ningún dibujo legacy cambió, y una prueba confirma que el legacy sale igual con QR y sin él.

- **Archivos:** `DepositSheetLink.cs`, `DepositSheetQrCode.cs`, `V2DocumentHeader.ClientNumberWithBarcodeAndQr`, `V2LabelRenderer.cs` (los tres `Render` y `Compose`), los tres registros de datos de la etiqueta y `LabelGenerationService.cs` (genera el QR solo con el formato `V2`, con `Frontend:BaseUrl` de `IConfiguration`, como `DispatchGuidePdfService`).
- **Pruebas en `BT/`:**
  - `DepositSheetLink`: con y sin `entryId`, con «/» al final de la base y con el número escapado;
  - `DepositSheetQrCode`: devuelve un PNG; con una entrada inválida, un arreglo vacío;
  - las cuatro etiquetas v2 dibujan una imagen más que antes, y la leyenda está en el texto del PDF (`PdfV2DocumentTests`);
  - **legacy idéntico:** los PDF legacy de las cuatro etiquetas salen byte a byte iguales a los de la base, con el arnés de los planes de formatos (`D/qa/casos-qa2-formatos-pdf-cliente-2026-11-28.md`).
- **Criterio de salida:** compuertas de §4. Las cuatro etiquetas v2 se generan en local con `LABEL_FORMAT` en `V2`, y su QR se lee con un celular desde la pantalla y abre la URL esperada. Las imágenes van en `D/planes/sprint-11/evidencias-qr-etiquetas/`.

### FE-1 · Ficha del depósito

> **Estado:** cerrada el 2026-12-02 (FE `2dccf7b`, fusión en `fase-2` `39d2ba1`). `yarn test` 215 → 216 archivos y 1.350 → 1.365 pruebas, en verde; `yarn lint` 62 errores y 150 avisos antes y después, cero en los archivos nuevos y en los tocados; `yarn build` con código 0. Revisada contra el API real a 375, 768 y 1280 px, en claro y oscuro, con 2026BA00013 y 2026BA00015 (importación; este con el filtro por camión), 2026EXP00002 (exportación) y 2026INSP00007 (inspección): sin desbordes ni errores de consola. Sin sesión, `/deposito/{número}?camion=…` pidió el login y volvió a la ficha filtrada. Ajustes de la ejecución, sin cambiar decisiones: (1) **encabezado:** la tarjeta del depósito (número, modalidad, estado y estado aduanero) hace de encabezado de la página, con un `h1` para lectores de pantalla y la barra de acciones a la derecha, como las fichas de detalle de la app, en lugar del `AppPageHeader` de los listados; (2) **«Escanear otra»** no sale hasta FE-2, porque `/escanear` aún no existe; la página la muestra sola cuando la ruta exista, también junto al 404; (3) **columnas agrupadas (PI-05):** las cantidades del producto en una columna «Cantidades», con «Disponible» aparte, y el número de la salida con su guía y su fecha en una; así las tablas caben en las dos columnas a 1280 px; la línea «Guía» solo sale si la salida tiene guía; (4) la guardia de fuentes exige `deposit-sheet.source.ts` junto al `.http.ts`, registrado como integrado; (5) un camión sin mercancía declarada muestra «—»; (6) `reports/warehouse-movements.vue` no cambió: ya leía `deposito` de la URL (F05, D41).

- **Archivos:**
  - `F/pages/deposito/[numero].vue`, con sus componentes de sección en `F/features/warehouse/components/deposit-sheet/`;
  - el contrato y el servicio de §2;
  - la vuelta tras el login (D12) en `F/middleware/auth.global.ts` y `F/features/auth/composables/useLogin.ts`, con la validación en una función pura, `safeDepositRedirect(value)`, en `F/utils/route-path.ts`;
  - `F/pages/reports/warehouse-movements.vue`, que lee `deposito` de la URL.
- **Pruebas en `FT/`:**
  - `safeDepositRedirect` acepta `/deposito/X` y `/deposito/X?camion=Y`, y rechaza `//evil`, `https://…`, `/billing` y el vacío;
  - la página pinta las secciones según la modalidad (sin levantes fuera de importación) y la franja de anulado;
  - el filtro por camión muestra «Ver todo el depósito» y los títulos «del depósito»;
  - Novedades no sale con `null`;
  - el 404 muestra el mensaje del API;
  - «Abrir en Comercio Exterior» solo sale para Admin y CE.
- **Criterio de salida:** compuertas de §4. La ficha se revisa a 375, 768 y 1280 px, en claro y oscuro, con un depósito de importación, uno de exportación y uno de inspección. Sin sesión, `/deposito/{número}` pide el login y vuelve a la ficha.

### FE-2 · Lector

> **Estado:** cerrada el 2026-12-02 (FE `74c021a`, fusión en `fase-2` `d30864d`). `yarn test` 216 → 218 archivos y 1.365 → 1.379 pruebas, en verde; `yarn lint` 62 errores y 150 avisos antes y después, cero en los archivos nuevos y en los tocados; `yarn build` con código 0. `barcode-detector` 3.2.5; el `.wasm` sale como asset propio (`_nuxt/zxing_reader.*.wasm`, 946 KB) y `sw.js` no lo incluye (D15, con su prueba en la guardia de la PWA). **Verificación:** el navegador integrado bloquea la cámara, así que el mensaje de D11 se vio con el bloqueo real; para la lectura, `getUserMedia` se reemplazó en la página por el `captureStream` de un `canvas` con la imagen, y el lector recorrió su camino completo (video, ponyfill, `.wasm` local, navegación): la tarjeta v2 abrió `/deposito/2026BA00015?camion=…` y la etiqueta v2 `/deposito/2026BA00015`, aunque su QR trae `localhost:3000` (el lector ignora el dominio); un Code 128 de 2026BA00013 abrió su ficha; un QR ajeno mostró el aviso con la cámara encendida, y al salir de la página la cámara se apagó. Las peticiones al cargar el lector fueron solo a la app (ninguna a jsDelivr). **Queda para la QA del usuario:** la lectura con una cámara real (la del computador en `localhost` o un celular, D14) y con el Code 128 de una etiqueta legacy impresa: el Code 128 de la prueba se generó con el escritor de `zxing-wasm`; las etiquetas v2 solo llevan el QR. Ajustes de la ejecución, sin cambiar decisiones: (1) `zxing-wasm` va como dependencia directa, fijada a 3.1.8 (la versión exacta que pide `barcode-detector`), porque de ahí sale el `import … ?url` del `.wasm`; sin el `locateFile`, la librería lo bajaría de jsDelivr; (2) si el `.wasm` no carga, sale «No se pudo cargar el lector de códigos.», aparte del mensaje de la cámara; (3) el campo manual usa la misma `resolveScannedCode` (también acepta pegar la URL) y, con un texto con espacios, pide «Escriba el número del depósito, sin espacios.»; el API busca el número sin distinguir mayúsculas; (4) el botón de Inventario va en la barra de Existencias; con el usuario de CE de la prueba no se vio en pantalla (CE no tiene Inventario), y lo cubre una prueba sobre la página; (5) «Escanear otra» de la ficha ya sale siempre; (6) `/escanear` entra en `OUTSIDE` de la guardia de listados, con su `<h1>` y sin `AppPageHeader`.

- **Archivos:**
  - `F/pages/escanear.vue` y `F/features/warehouse/utils/scanned-code.ts`;
  - un composable `F/features/warehouse/composables/useBarcodeScanner.ts`, que maneja la cámara, la lectura, la linterna y la limpieza al salir;
  - el menú (`F/components/layout/menu-model.ts`) y el botón en Inventario;
  - la dependencia `barcode-detector`.
- **Pruebas en `FT/`:**
  - `resolveScannedCode`, con: la URL con otro dominio, la URL con `?camion=`, el Code 128, una URL ajena y texto vacío;
  - la página, con el composable simulado: sin cámara muestra el mensaje y el campo manual; un código válido navega; uno ajeno muestra el aviso;
  - el menú: «Escanear etiqueta» para Bodega y CE, y no para Facturación.
- **Criterio de salida:**
  - compuertas de §4;
  - en `localhost`, con la cámara del computador, el lector lee el QR de una etiqueta v2 y el Code 128 de una legacy, y abre la ficha correcta;
  - la consola del navegador no muestra peticiones a dominios externos al cargar el lector.

### I · Integración

> **Estado:** cerrada el 2026-12-02, sin código: las ramas ya estaban fusionadas y `fase-2` tiene el mismo contenido que `f2/qr-etiquetas` en los dos repos (BE `d16c4d25`, FE `d30864d`). Compuertas sobre esa punta: `dotnet build Wms.sln` sin errores; `Wms.Tests` 3.449 y `Wms.IntegrationTests` 1.178, en verde; `has-pending-model-changes` limpio; `yarn test` 218 archivos y 1.379 pruebas, en verde; `yarn lint` 62 errores y 150 avisos (igual que antes del plan); `yarn build` con código 0. D15 verificada (el `.wasm` fuera de `sw.js`). Casos en `D/qa/casos-qa2-qr-etiquetas-2026-12-02.md`: QA-QR-001 a 013 en PASA; 014 a 017, para la QA del usuario. §6 aplicado: `DEC-061`, el glosario, `estado.md` (hito y pendiente 12, el dominio definitivo) y `planes/README.md`. Observación menor de la QA local, corregida a pedido del usuario: con el número escrito en minúsculas, el título de la pestaña y el `<h1>` oculto lo repetían tal como se escribió; ahora usan el número del depósito que trae el API (FE `612affd`, fusión en `fase-2` `bb468bf`; `yarn test` 1.379 → 1.380, lint igual, build con código 0; verificado en el navegador con `/deposito/2026ba00013`).

- Fusiona las ramas en `fase-2`. Si el plan de vistas móviles ya fusionó su FE-4 (PWA), verifica D15.
- **Casos QA** `QA-QR-001` y siguientes, en `D/qa/casos-qa2-qr-etiquetas-2026-12-02.md`: uno por decisión verificable (D2 a D13). Se ejecutan en local y quedan en PASA. Los que necesitan un celular real o la impresora quedan «para la QA del usuario».
- Aplica §6 en el hub.

---

## 4. Compuertas de cada fase

Las de `D/procesos/flujo-de-trabajo-agentes.md` §5, con pruebas acotadas a lo tocado en cada fase y la suite completa en la integración:

- `dotnet build Wms.sln` sin errores; `dotnet test` en verde (`Wms.Tests` y `Wms.IntegrationTests`).
- `yarn build` con código 0; `yarn test` en verde; `yarn lint` con igual o menos errores, y cero en los archivos nuevos.
- Sin migración: `dotnet ef migrations has-pending-model-changes` limpio.
- Cifras de pruebas y de lint, antes y después, en el cierre de cada fase.

---

## 5. Riesgos

| Riesgo | Mitigación |
| --- | --- |
| El QR no se lee en la etiqueta impresa (tamaño, tinta, polvo, dobleces) | Corrección Q y 72 pt (D5). Prueba con la impresora real en la QA del usuario, con ajuste hasta 96 pt sin reabrir el plan |
| **Cambia el dominio del frontend** (hoy staging usa un dominio `sslip.io` con la IP): los QR ya impresos dejarían de abrir con la cámara del celular | El lector de la app ignora el dominio (D11), así que esas etiquetas siguen sirviendo desde la app. **Antes de imprimir etiquetas v2 en producción hay que fijar el dominio definitivo** (va a §6, como pendiente en `estado.md`) |
| Mala señal en la bodega | La ficha necesita conexión (D15). Muestra el aviso de conexión de siempre, y «Actualizar» reintenta |
| El navegador del celular no da la cámara (permiso negado o navegador viejo) | El mensaje de D11 y el campo manual, siempre visible |
| El `.wasm` del lector pesa (~1 MB) | Se carga solo al abrir «Escanear etiqueta» (D11, D15) |
| La ficha muestra cifras distintas a las de su pantalla de origen | D7 obliga a reutilizar los cálculos, y BE-1 compara el disponible con Existencias |
| Se suma alcance a la fase 2 antes del despliegue único | Ramas propias y fases cortas; no bloquea la QA de F01 a F09 |

---

## 6. Cambios al hub (los aplica la fase I)

- **`D/contexto/decisiones.md`**, en el bloque de documentos impresos, después de `DEC-060`: <br>**DEC-061 — QR de la etiqueta v2 y ficha del depósito** (2026-12-02, pedido del usuario). <br>• Las etiquetas v2 (importación, exportación, inspección y tarjeta por vehículo) llevan un QR con `{Frontend:BaseUrl}/deposito/{número}`; la tarjeta suma `?camion={entrada}`. El legacy no lleva QR. <br>• El QR abre la ficha del depósito: solo consulta, **con sesión**, para los roles de `InventoryReportAccess`. Novedades, solo para los de `NoveltyReadAccess`. <br>• El lector «Escanear etiqueta» de la app lee el QR y el Code 128, sin importar el dominio. <br>• Las acciones desde la ficha quedan para planes futuros (§7 del plan). <br>• Fuente: este plan.
- **`D/contexto/contexto-negocio-wms-para-ia.md`**, fila «Etiqueta» del glosario: «La v2 lleva un QR que abre la ficha del depósito (`DEC-061`)».
- **`D/contexto/estado.md`:** la fila del trabajo, y el pendiente «fijar el dominio definitivo antes de imprimir etiquetas v2 con QR en producción».
- **`D/planes/README.md`:** el estado de este plan.

---

## 7. Acciones futuras desde la ficha (no se construyen ahora)

Cada una necesita su propio plan y pasaría por los permisos de hoy del rol que la ejecute:

| Acción | Quién | Para qué |
| --- | --- | --- |
| **Registrar una novedad** (avería, faltante, sobrante) con el depósito ya elegido | Bodega, CE | Reportar en el sitio, con foto desde el celular |
| **Ubicar o mover la mercancía:** asignar o cambiar la ubicación de un producto | Bodega | Mantener las ubicaciones al día en el momento del movimiento |
| **Verificar el cargue de una orden de salida:** escanear cada etiqueta al cargar y avisar si el depósito no es de la orden o si no tiene saldo nacionalizado | Bodega | Evitar cargar el depósito equivocado o mercancía sin levante |
| **Completar la recepción** del camión desde la tarjeta por vehículo | Bodega | Menos pasos en la recepción |
| **Conteo físico (inventario cíclico):** registrar lo contado y compararlo con el disponible | Bodega | Detectar diferencias sin parar la operación |
| **Pedir la reimpresión de la etiqueta** cuando sale el aviso de D9, con una notificación a CE (F09) | Bodega | Etiquetas siempre al día |
| **Registrar la verificación:** quién escaneó, cuándo y qué vio | Todos | Trazabilidad de las revisiones físicas |
| **Escanear en Vigilancia** la guía o la etiqueta en la salida del camión | Vigilancia | Cotejar la carga con la guía en la puerta |
| **Consulta sin conexión** con la última ficha vista | Bodega | Zonas sin señal (exige revisar D14 del plan de vistas móviles) |

---

## 8. Preguntas abiertas

Ninguna. Las cuatro recomendaciones de la evaluación quedaron resueltas por el usuario el 2026-12-02. La medida final del QR se valida en su QA (D5).

## 9. Ajustes de la QA del usuario (2026-12-02)

En su primera revisión en local, el usuario pidió tres cambios y respondió las preguntas que abrían. Mandan sobre D2, D10 y D13; el resto del plan no cambia.

| # | Pedido del usuario | Qué cambia | Dónde |
| --- | --- | --- | --- |
| A1 | «La vista en el navegador se ve así, debería ser una sola columna» | **D10:** la ficha va en una sola columna en todos los tamaños, en este orden: encabezado, aviso de etiqueta, productos, levantes, salidas, camiones, ubicaciones, movimientos y novedades. Sale la cuadrícula de dos columnas desde 992 px | `F/pages/deposito/[numero].vue` |
| A2 | «Ficha para todos» (a la pregunta de quién ve la ficha) | **D2:** la ficha la ve **cualquier usuario con sesión** (política `ActiveUser`), también Vigilancia y Báscula. Las novedades siguen solo para `NoveltyReadAccess` (Admin, Bodega y CE): para los demás roles, `novelties: null`. Sin sesión, 401. Nadie pierde una función (`DEC-005`). `/deposito/{número}` y `/escanear` declaran los seis roles | `B/Wms.Api/Controllers/v1/DepositSheetsController.cs`; las dos páginas |
| A3 | «En el menú dejar el Escanear código en el topbar y quitarlo del menú principal, la idea es que cualquier usuario logeado pueda usarlo» | **D13:** «Escanear etiqueta» sale del menú de Bodega y del de CE y pasa a la **barra superior**, con el ícono `pi-qrcode`, para cualquier usuario con sesión. El botón de Bodega › Inventario se queda (el usuario: «Se queda») | `F/components/layout/AppTopbar.vue`, `F/components/layout/menu-model.ts` |
| — | «Abrir en Comercio Exterior», solo para CE | El usuario eligió «CE y Administrador», que es lo que ya hacía D10: **sin cambio** | — |

**Pruebas:** `DepositSheetTests.GateAndScale_SeeSheetWithoutNovelties` y `WithoutSession_IsUnauthorized`; `ControllerAuthorizationTests.DepositSheetsController_ClassPolicy_IsActiveUser`; en el frontend, `app-menu.spec.ts` (sin `/escanear` en el menú para ningún rol; el enlace de la barra superior; los seis roles en las dos páginas) y `DepositSheetPage.spec.ts` (una columna; Vigilancia y Báscula sin novedades ni «Abrir en Comercio Exterior»). `/escanear` sale de `OUTSIDE` en `list-pattern-routes.ts`, porque ya no es una ruta del menú.
