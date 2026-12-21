# Informe de la fase I — f03 Bodega (integración y QA en el navegador)

> **Fecha de corte:** 2026-12-21. **Plan:** `planes/sprint-12/f03-bodega/plan-cerrado-s12-f03-bodega-2026-12-21.md` (fase I). **Decisión:** `DEC-126`.
> **Código probado:** rama `s12/f03-bodega` de los dos repos. BE: `b6ba1e52` (BE-1; la fase I no cambia el backend). FE: `13f58a4c` y `07732ed1` (O-2, a pedido del usuario), sobre FE-3 `f07b5385`. La rama ya contenía `develop` (BE `d1aa6413`, FE `1c9ef2b5`): no hubo nada que fusionar.
> **Ambiente:** local, según `procesos/verificacion-local.md`. Base `wmsdb` (Docker, puerto 5433) con todas las migraciones de `develop` aplicadas (f03 no trae migraciones; `has-pending-model-changes` limpio). API de la rama en `http://localhost:5281` y frontend `yarn dev` en `http://localhost:3000`, los dos arrancados por esta sesión desde `.claude/launch.json`. Navegador de la app de escritorio a 1440 × 900 y a 375 × 812. Nunca staging.
> **Usuarios:** los de prueba por rol de `Frontend/wms/README.md` (`bodega`, `c_exterior`, `vigilancia`, `admin`). Sin contraseñas en este documento.
> **Datos:** inventados. Placas `QAF301` a `QAF307`, «Conductor Prueba», documentos `9003030n`, posiciones `QF3-01` y `QF3-02`, contenedores `QAU3061` y `QAU3062`. Clientes de prueba de la base local («Cliente QA DC Calculo», «Cliente QA ADF Diez»).
> **Evidencias:** `planes/sprint-12/f03-bodega/evidencias/` (prefijo `qa12-f03-NNN-`; `lado-a-lado-artboard-*.png` para D19; las capturas de maquetación de FE-2 y FE-3, con su `LEEME.md`, en `fe2-maquetacion/` y `fe3-maquetacion/`).
> **Estado:** **QA local del usuario aprobada el 2026-12-21** («QA aprobada»), sobre FE `07732ed1` y BE `b6ba1e52`. **Fusionada en `develop` el 2026-12-21** con la autorización del usuario y el L1 ya como `v1.0.0-rc.10`: BE `8c16768b`, FE `aa015fca` (§10).

## 1. Compuertas

| Compuerta | Antes | Después (rama) | Resultado |
| --- | --- | --- | --- |
| `dotnet build Wms.sln` | 0 errores (BE-1) | **0 errores** | Verde |
| `dotnet ef migrations has-pending-model-changes` | limpio | limpio | Verde |
| `Wms.Tests` con el filtro de BE-1 | 31 / 31 | **31 / 31** | Verde |
| `Wms.IntegrationTests` con el filtro de BE-1 | 80 / 80 | **80 / 80** | Verde |
| Filtro de FE-1 (§6.2) | 34 archivos / 279 (FE-1) | **34 / 288** | Verde |
| Filtro de FE-2 (`test/unit/warehouse test/components/warehouse test/unit/guards`) | 35 / 204 (FE-2) | **35 / 205**; con O-2, **35 / 206** | Verde |
| Filtro de FE-3 (`test/unit/exits test/components/exits test/unit/guards`) | 25 / 214 (FE-3) | **25 / 215** | Verde |
| `yarn test` (completa) | 298 archivos, 2.165 / 2.167 (inicio de la I) | **298 archivos, 2.167 / 2.169** | Verde salvo las 2 conocidas |
| `yarn typecheck` | 0 | **0** `error TS` | Verde |
| `eslint` de los 15 archivos tocados | 0 problemas (en `HEAD`) | **0 problemas** | Verde |
| `yarn build` | — | **exit 0** («Build complete!») | Verde |

- El filtro de FE-1 sube de 279 a 288 porque incluye `test/unit/warehouse` y `test/unit/exits`, donde FE-2 y FE-3 sumaron pruebas.
- Las 2 fallas de la suite completa son las conocidas de `test/unit/billing/mocks.spec.ts` (D46, anular un pago), ajenas a f03. No salieron `InvoicePaymentsTests.M7` ni `ExitCustomerRequiredTests`: el backend se corrió con el filtro de BE-1, que no los incluye.
- Al quitar `.default(null)` (§2), el filtro unido de las fases tenía 4 fallas en los datos simulados (`exits/mocks.spec.ts` ×3, `warehouse/mocks.spec.ts` ×1). Se corrigieron los fixtures y quedaron 33 / 33.

## 2. Lo que hizo la fase I

**Conexión con el API real.** El API ya manda `productNumber` (pendientes, unidades de carga y líneas de la salida) y `loading.signatureDriver`. Por eso se quita `.default(null)` de los tres contratos: `app/features/exits/contracts/exit.ts`, `app/features/warehouse/contracts/reception-deps.ts` y `app/features/warehouse/contracts/reception.ts`. Los datos simulados de las pruebas suman esos campos en `null`: `test/fixtures/exits/world.ts`, `test/fixtures/exits/data/exit.ts`, `test/fixtures/exits/exit.mock.ts` y `test/fixtures/warehouse/data/reception.ts`. En la app no queda nada simulado.

**Defectos de f03 corregidos, cada uno con su prueba** (la prueba falla sin la corrección y pasa con ella):

| ID | Defecto | Corrección | Prueba |
| --- | --- | --- | --- |
| I-1 (D11, QA12-F03-013/014) | Con unidades de carga, «Completar recepción» con una unidad sin confirmar marcaba el interruptor, pero el foco se quedaba en el botón. La validación corría dentro de `guard.run`, y el interruptor estaba `:disabled="busy"` | `ReceptionDialog.vue` valida y lleva el foco **antes** de la guardia, como `ExitLoadingDialog.vue` (FE-3) | `ReceptionDialog.spec.ts`: el interruptor no está deshabilitado y tiene el foco |
| I-2 (D16, QA12-F03-002) | En la recepción directa a 1440 px, «Firma del conductor (opcional)» no se partía (`whitespace-nowrap`). La etiqueta «Sin firma» se partía y se salía de la tarjeta | El título puede partirse (`min-w-0`) y la etiqueta no se encoge (`shrink-0 whitespace-nowrap`) | `DirectReceptionPage.spec.ts`: el título no tiene `whitespace-nowrap` y la etiqueta tiene `shrink-0` |
| I-3 (D11, QA12-F03-017; también QA12-F03-011) | El `InputNumber` de PrimeVue entrega el valor al salir del campo. Mientras se escribía, «Despachar n sacos · m cajas», el pie y la ayuda de la recepción («Faltan n…») no cambiaban | `ExitLoadingDialog.vue` y `ReceptionProductCard.vue` también toman el evento `input` del campo | `ExitLoadingDialog.spec.ts` (el botón y el pie cambian con `input`) y `ReceptionProductCard.spec.ts` (la tarjeta entrega el valor con `input`) |

Archivos del commit FE: los 3 contratos, los 4 fixtures, `ReceptionDialog.vue`, `ReceptionProductCard.vue`, `ExitLoadingDialog.vue`, `direct/[entryLogId].vue` y 4 specs (`ReceptionDialog`, `ReceptionProductCard`, `ExitLoadingDialog`, `DirectReceptionPage`).

**O-2, corregida a pedido del usuario** (commit FE `07732ed1`). El detalle de la recepción pasa la URL de las fotos por `resolvePhotoUrl`, como `ExitDetail.vue`. La prueba nueva de `ReceptionDetail.spec.ts` falla sin el cambio (recibe `/uploads/…`) y pasa con él (5 / 5). Con el cambio, el filtro de FE-2 da 35 / 206, el `eslint` de los dos archivos 0 y `yarn typecheck` 0. En el navegador, las dos fotos de QAF301 cargan desde `localhost:5281` (`qa12-f03-004-o2-despues-fotos-cargan.jpg`).

## 3. QA en el navegador (QA12-F03-001 a 020)

Con el API real, a 1440 px salvo QA12-F03-020.

| Caso | Resultado | Qué se vio | Evidencia |
| --- | --- | --- | --- |
| 001 | **PASA** | QAF301 (2026EXP00014): recepción física completa sin firma, con 2 fotos, en QF3-02. El formulario no pide la firma. En la base, `signature_driver` queda nulo y hay 2 fotos | `qa12-f03-001-*` |
| 002 | **PASA** (con I-2) | QAF302, «Solo bodega»: la directa sin firma se guardó como 2026INSP00011. Dice «Firma del conductor (opcional)», con la etiqueta gris «Sin firma» dentro de la tarjeta. En la base, firma nula | `qa12-f03-002-*` (antes y después de I-2) |
| 003 | **PASA** | QAF303, salida 2026SM00034, guía 2026S00022 vigente: «Todo», «Despachar 10 cajas» y se ejecutó sin firma. No aparece «La firma del conductor es obligatoria.». Por API, `loading.signatureDriver` es `null` | `qa12-f03-003-*` |
| 004 | **PASA** | El detalle de la recepción de QAF301 dice «Firma y fotos: Sin firma» y lista las 2 fotos. Antes de O-2 las imágenes no cargaban; con O-2 cargan | `qa12-f03-004-*` |
| 005 | **PASA** | 2026SM00034 dice «Firma: Sin firma». 2026SM00035 (cargue con firma registrado por API) muestra la imagen | `qa12-f03-005-*` |
| 006 | **PASA** | Trazabilidad. Recepción de QAF305: «Fotos y firma: Sin fotos · sin firma». Cargue de QAF303 (2026SM00037): «Sin fotos · sin firma». Cargue de QAF307 (2026SM00036, firma dibujada en la pantalla): «Sin fotos · firmado». Con el cargue pendiente, «—» | `qa12-f03-006-*` |
| 007 | **PASA** | El historial no muestra «Sobre vehículo» en la fila de QAF304: «Recibida», como las demás. A 375 px, la página no tiene el texto | `qa12-f03-007-*` |
| 008 | **PASA** | En la ficha QR de 2026EXP00017, «Ubicaciones» lista «Papa · SOBRE-VEHICULO · 40» como las demás (sin cambio de f03) | `qa12-f03-008-*` |
| 009 | **PASA** en el detalle y en CE; **BLOQUEADO** en Facturación y en «¿Cómo se calculó?» | El detalle de la recepción de QAF304 dice «Queda sobre el vehículo: Sí» y «Ubicación: Sobre vehículo». En CE › Bodega, el interruptor está activo y la ubicación es SOBRE-VEHICULO. En la base local no hay ninguna factura con «Camiones sobre el vehículo»; armarla exige cerrar un período de almacenamiento con un modelo por camión. Por código: f03 no toca `app/features/billing` ni `app/pages/billing` (diff contra `develop` vacío), y el rótulo sigue en `line-calculation.ts:127` | `qa12-f03-009-*` |
| 010 | **PASA** | QAF305 con dos productos. Encabezado: título, «Pendiente», reloj y la placa grande. Debajo, «Conductor Prueba · Transportes QA F04 · 18.000 kg neto · Depósito 2026EXP00015». Pasos 1 y 2; «+ Observación» y «+ Cuadrilla de descargue» plegados; pie con «Cancelar», «Falta: …» y «Completar recepción». No muestra el peso del manifiesto, el stock ni la hora del pesaje | `qa12-f03-010-*`, `lado-a-lado-artboard-Main.png` |
| 011 | **PASA** (con I-3) | La cantidad empieza en lo declarado; − y + cambian de uno en uno. La ayuda dice «✓ Coincide con lo declarado», «Faltan 2 frente a lo declarado» o «Supera lo declarado en 1». Con I-3, también mientras se escribe | `qa12-f03-011-*`, `qa12-f03-020-i3-*` |
| 012 | **PASA** | Sin ubicación, el pie dice «Falta: ubicación de …». Con el interruptor, la ubicación queda deshabilitada con «Sobre vehículo», sin asterisco y con el «+» deshabilitado. El «+» crea la posición y la deja elegida. «Capacidad» se ve | `qa12-f03-012-*` |
| 013 | **PASA** (con I-1) | QAF306 con QAU3061 y QAU3062: una tarjeta por unidad con «Recibida completa». Con una confirmada, el pie dice «Falta: 1 unidad por confirmar». Con I-1, al pulsar el foco va al interruptor de QAU3062 | `qa12-f03-013-*`, `lado-a-lado-artboard-RecepcionUnidades.png` |
| 014 | **PASA** | QAF305 con las dos ubicaciones vacías: el botón está habilitado y no se envía. El pie dice «Falta: ubicación de Cebolla y 1 más». Los dos campos quedan marcados, con el foco en el primero. Ningún POST | `qa12-f03-014-*` |
| 015 | **PASA** | QAF307, 2026SM00036, con dos depósitos de clientes distintos: «Despacho · Salida 2026SM00036», «Listo para despacho», placa grande, «Tractomula», «✓ Guía 2026S00024 verificada» con «Descargar». Debajo, «Conductor Prueba · Clientes: Cliente QA DC Calculo, Cliente QA ADF Diez» | `qa12-f03-015-016-*`, `lado-a-lado-artboard-Salida.png` |
| 016 | **PASA** | «2 productos · 1 con aviso». Tarjetas «2 · Cebolla» y «3 · Papa», con «Sacos · Depósito 2026EXP00016» y «Las 10 sacos no tienen ubicación en bodega». El texto de la concordancia es el de FE-3 | `qa12-f03-015-016-*` |
| 017 | **FALLA → PASA** (I-3) | Empieza vacía con «de N». «Todo» pone N. Antes de I-3, al escribir, el botón no cambiaba hasta salir del campo. Con I-3, «Despachar 0 sacos · 7 cajas» se ve mientras se escribe | `qa12-f03-017-i3-antes-*`, `-despues-*` |
| 018 | **PASA** en QAF307; **BLOQUEADO** en QAF308 | En QAF307, sin la cantidad de Cebolla: no envía, el pie dice «Falta: cantidad de Cebolla», el campo queda marcado con «Indique la cantidad cargada.» y el foco va a él. Una salida «sin guía vigente» no se alcanza con datos reales (O-4); el estado lo cubren `ExitLoadingDialog.spec.ts` y la captura de maquetación de FE-3 | `qa12-f03-018-*`, `fe3-maquetacion/fe3-salida-qaf308-sin-guia-1440.jpg` |
| 019 | **PASA** | Pantalla: «Revise: Papa supera lo declarado» (se canceló sin enviar). API, sobre una entrada pendiente que no se modificó: sin ubicación, 400 «Elija la ubicación de Papa.»; con más de lo declarado, 400 «Papa: la cantidad descargada (27) supera lo declarado para este camión…», los mismos de hoy | `qa12-f03-019-*` |
| 020 | **PASA** | A 375 px: recepción con productos y con unidades, Ejecutar salida (2026SM00008, de inspección), historial, detalle de la recepción, detalle de la salida y trazabilidad. Una columna en el mismo orden y el pie en dos filas. Sin desplazamiento horizontal: documento 375 = 375; modales y paneles 373 = 373 y 374 = 374 | `qa12-f03-020-*` |

Los modales de QA12-F03-020 se abrieron sobre camiones y salidas de otras pruebas (QAI051, ABC121, 2026SM00008) y se cerraron sin guardar.

## 4. Comparación con el lienzo (D19, §7.1)

Los artboards de «2.3 Bodega» (`project/Main.dc.html`, `RecepcionUnidades.dc.html` y `Salida.dc.html`) se leyeron con la herramienta de artifacts, solo lectura y sin editarlos. Se renderizaron con Playwright, sin sus scripts, y se pusieron al lado de la pantalla real:

- **`#artboard-Main`** (`lado-a-lado-artboard-Main.png`): coincide en orden, textos, jerarquía y estados. Única diferencia, por D8: el interruptor dice «Queda sobre el vehículo» (texto del helper) en lugar de «La mercancía queda sobre el vehículo». Los colores salen del tema de la app, no del lienzo (D19); por ejemplo, el número del paso.
- **`#artboard-RecepcionUnidades`** (`lado-a-lado-artboard-RecepcionUnidades.png`): coincide. Las tarjetas de unidad dicen «Contenedor {placa}», la línea de productos e «Recibida completa». En la línea de un producto sin embalaje sale solo «N.º · Nombre · cantidad», que es correcto.
- **`#artboard-Salida`** (`lado-a-lado-artboard-Salida.png`): coincide en orden, textos y estados.

## 5. Lista de revisión de `patrones-de-interfaz.md` §3 (pantallas de §2.1)

| Pantalla | Cumple | No aplica | No cumple |
| --- | --- | --- | --- |
| Recepción física (con y sin unidades) | 5 (placa grande), 8, 10, 14, 15 (con la marca, la ubicación sigue a la vista y deshabilitada, D13), 16, 17, 18 (alta rápida en su modal; «N.º · Nombre»), 20, 22, 23 (pie y evidencias iguales a los de la salida), 24 | 1 a 4, 6, 6 bis, 7, 9, 11 a 13, 17 bis, 19, 21, 25 | — |
| Ejecutar salida | 5, 8, 10, 14, 15, 16, 17, 18, 22, 23, 24 | 1 a 4, 6, 6 bis, 7, 9, 11 a 13, 17 bis, 19, 20, 21, 25 | — |
| Recepción › Historial | 1 a 6 bis (sin la etiqueta «Sobre vehículo», PI-05), 17, 22, 24, 25 (tarjetas a 375 px) | lo demás | — |
| Recepción directa | 17, 20, 22, 24; 15 como hoy por D16 | lo demás | 5: la placa va en texto en la barra (anterior a f03, O-1) |
| Detalle de la recepción y de la salida | 11, 17, 22, 23 (la firma igual en los dos), 24; 5 en el de la salida | lo demás | 5 en el de la recepción: placa en texto (anterior a f03, O-1) |
| Trazabilidad › camión | 17, 22, 24 | lo demás | — |

## 6. Grep de la marca (D8)

`grep -rn "Sobre vehículo\|sobre el vehículo" app/features/warehouse app/pages/warehouse`: fuera de comentarios, el texto de la marca solo está en `app/features/warehouse/utils/on-vehicle-text.ts`. Los demás aciertos son comentarios: `contracts/location.ts:5`, `utils/reception-form.ts:13` y `:200`, `ReceptionProductRows.vue:5`, `ReceptionDetail.vue:5` y `direct/[entryLogId].vue:9`.

## 7. Observaciones (no son defectos de f03)

- **O-1. Placa en texto, sin `VehiclePlateTag`,** en el detalle de la recepción y en la barra de la recepción directa. Es anterior a f03 y no se corrige aquí.
- **O-2. Fotos rotas en el detalle de la recepción.** `ReceptionDetail.vue:148-149` usa `photo.url` tal como llega (`/uploads/...`, relativa) y no pasa por `resolvePhotoUrl`, como sí lo hace `ExitDetail.vue:163`. Con el frontend de desarrollo, la URL apunta a `localhost:3000` y devuelve HTML (el API sí sirve la imagen en `:5281`). En staging el API tiene su propio host (`deploy/staging/Caddyfile`), así que es probable que también falle allí. Viene de F04 (`57221228`), antes de f03. **Corregida** a pedido del usuario en `07732ed1` (§2).
- **O-3. Textos «Revise» del pie de la salida.** «Revise: observaciones (máx. 250 caracteres)» sigue sin alcanzarse: el `maxlength` lo impide. «Revise: cantidad de {producto}» ahora sí se ve, por I-3, mientras se escribe una cantidad mayor que la de la guía; el botón dice entretanto lo escrito («Despachar 99 estibas» con «de 10»). Al salir del campo, también al pulsar «Despachar», el `InputNumber` la topa (`:max`) y el texto desaparece. Es la regla de D10 y no hace falta cambiarla (`evidencias/obs-o3-revise-cantidad-mientras-se-escribe.jpg`).
- **O-4. «Sin guía vigente» no se alcanza con datos reales.** `exitGuideGate` da `missing` solo si la guía está anulada, y anular la guía (reabrir la salida) la devuelve a Borrador, que Bodega no lista. El estado se cubre con la spec y la captura de FE-3.
- **O-5. Capacidad del alta rápida.** Con la herramienta del navegador que inserta el texto de una vez, «20000» se guardó como 20. Tecleado de verdad se guarda 20.000 kg. No es un defecto; la posición `QF3-01` quedó con capacidad 20 como dato de prueba. `LocationQuickDialog.vue` no lo tocó f03.
- **O-6. El cargue sale en trazabilidad solo si la salida se carga con el ingreso abierto** (`TruckKindRules.cs:68`). 2026SM00034 y 2026SM00035 se ejecutaron antes de registrar el ingreso de QAF303 y QAF307, así que no salen en su expediente. Es la regla de antes, no de f03.
- **O-7. La ubicación del sistema se ve con su código «SOBRE-VEHICULO»** en CE › Bodega, en la ficha QR y en la trazabilidad («Ubicación de origen»). Esos textos son de f05 (M-219, R1).
- **O-8. Datos:** la placa QAF307 tiene dos salidas (2026SM00035, con firma por API, y 2026SM00036, ejecutada en la pantalla).

## 8. Ambiente y datos que deja la fase

- API `http://localhost:5281` y frontend `http://localhost:3000` arrancados por esta sesión (preview `wms-api` y `wms-frontend`). Siguen corriendo para la QA del usuario.
- En `wmsdb` quedan:
  - las recepciones de QAF301, QAF304, QAF305 y QAF306;
  - la directa de QAF302 (2026INSP00011);
  - los depósitos 2026EXP00014 a 2026EXP00017, confirmados en CE;
  - las salidas 2026SM00034 a 2026SM00037 (2026SM00034, 35 y 37 cargadas; 2026SM00036 cargada desde la pantalla con firma);
  - los ingresos de QAF303 y QAF307, en portería;
  - las posiciones `QF3-01` y `QF3-02`.
- Nada de esto está en staging.

## 9. QA local del usuario

Con el frontend en `http://localhost:3000` y los usuarios de prueba por rol. Para repetir un caso sobre un camión nuevo, se crea uno pesado y cobrado desde Vigilancia y Báscula, como siempre.

1. **Recepción física sin firma (001, 010 a 014, 019).** Como `bodega`: Bodega › Entradas › Recepción › «Completar recepción» de un camión con dos productos.
   - Mire el encabezado.
   - Use −/+ y escriba en la cantidad: la ayuda cambia mientras escribe.
   - Deje una ubicación vacía y pulse «Completar recepción»: no envía, marca el campo y le da el foco.
   - Active «Queda sobre el vehículo»: la ubicación queda deshabilitada.
   - Cree una posición con «+».
   - Complete sin firma.

   Con un camión de unidades de carga, confirme solo una unidad y pulse: el foco va a la otra.
2. **Directa sin firma (002).** Como `bodega`: «Nueva recepción directa» de una entrada «Solo bodega». La firma dice «(opcional)» y la etiqueta «Sin firma» queda dentro de la tarjeta. Guarde sin firma.
3. **Ejecutar salida (003, 015 a 018).** Como `c_exterior`, cree y confirme una salida con dos depósitos de clientes distintos. Luego, como `bodega`: Bodega › Salidas › Órdenes de salida › «Ejecutar salida».
   - Mire el encabezado, la guía y «Clientes: A, B».
   - Escriba una cantidad: el botón «Despachar …» cambia mientras escribe.
   - Pulse con una cantidad vacía: no envía y marca el campo.
   - Despache sin firma.
4. **Detalles y trazabilidad (004 a 006).**
   - Bodega › Entradas › Historial › detalle: «Sin firma».
   - Bodega › Salidas › Historial › detalle: «Firma: Sin firma» o la imagen.
   - Trazabilidad del camión: «Sin fotos · sin firma» o «n fotos · firmado».
5. **La marca (007 a 009).**
   - En el historial de recepciones, la fila de un camión recibido «sobre el vehículo» no lleva la etiqueta.
   - En su detalle, en CE › Bodega y en la ficha QR del depósito, la marca sigue igual.
6. **Celular (020).** Lo mismo a 375 px: una columna, el pie en dos filas y sin desplazamiento horizontal.

## 10. Cierre

- La QA local del usuario (§9): **aprobada el 2026-12-21**, sobre FE `07732ed1` y BE `b6ba1e52`.
- El 2026-12-21 el usuario autorizó la fusión («Listo, fusiona en develop»). El L1 ya estaba etiquetado `v1.0.0-rc.10` (BE `a7222c08`, FE `1e1b2aae`, igual a `origin/develop`).
- `origin/develop` se trajo a `s12/f03-bodega` sin conflictos (BE `91a8cede`, FE `6f0f9b34`). Solo traía el CHANGELOG de rc.10 y ajustes de pruebas de facturación y reportes.
- Compuertas sobre el resultado: `dotnet build` 0 errores; `Wms.Tests` con el filtro de BE-1 31 / 31 y `Wms.IntegrationTests` 80 / 80; filtros FE-1 34 / 289, FE-2 35 / 206 y FE-3 25 / 215; `yarn typecheck` 0; `yarn build` código 0.
- CHANGELOG `[Unreleased]` en los dos repos: BE `8c7b834f`, FE `271d53ad`.
- `merge --no-ff` de `s12/f03-bodega` en `develop`, con push: BE `8c16768b`, FE `aa015fca`. Sin etiqueta ni despliegue.
