# Informe de la fase I — «Consolidar facturas» con unión manual (compuertas, QA en el navegador y documentos)

> **Fecha de corte:** 2026-12-12. **Plan:** `planes/sprint-11/plan-cerrado-consolidacion-manual-2026-12-12.md` (fase I, con D19). **Decisión:** `DEC-115`.
> **Código probado:** rama `ac/ajustes-demo-facturacion`, publicada en los dos repos.
> - **BE `ee4dcf42`:** BE-1, sobre `86df79ec`.
> - **FE `17bf848`:** FE-1 (`0ca773c`), FE-2 (`fbc54bc`) y el ajuste previo de esta fase, sobre `201e14b`.
>
> Referencia «antes»: la columna «Después» de §8 de `informe-qa-consolidar-por-destinatario-2026-12-11.md` (BE `86df79ec`, FE `7b6d432`/`201e14b`).
> **Ambiente:** local, con la base `wmsdb` (Docker, puerto 5433). El API está en `http://localhost:5281` (`Wms.Api`, levantado al empezar esta fase sobre el HEAD de BE; antes no había nada en 5281); el frontend, en `http://localhost:3000` (dev server con HMR, en el HEAD de FE). Navegador a 1440 × 900.
> **Usuario:** `admin` (Administrador local), de los de prueba por rol de `Frontend/wms/README.md`. Sin contraseñas en este documento.
> **Datos:** preparados solo con la app o con el API; ningún SQL a mano y ninguna migración. La báscula QRI120 y el montacargas QRI223 no se facturaron.
> **Evidencias:** `planes/sprint-11/evidencias-consolidacion-manual/`.
> **Sin fusionar en `develop` ni desplegar:** esperan la aprobación del usuario.

## 0. Ajuste previo (pendiente de FE-2)

El mensaje de «Deshacer grupo» decía «… como «Pagada sin N.º SIIGO», con su destinatario. …», y chocaba con la línea nueva de D18 («Los cobros vuelven a Pendientes a nombre de {destinatario}.»). Se quitó «, con su destinatario» en `FB/components/InvoiceGroupBlock.vue`, y `invoice-group.spec.ts` comprueba el texto nuevo (8 de 8). FE `17bf848`.

## 1. Compuertas (suite completa)

| Compuerta | Antes (BE `86df79ec`, FE `201e14b`) | Después (BE `ee4dcf42`, FE `17bf848`) | Resultado |
| --- | --- | --- | --- |
| `dotnet build Wms.sln` | 0 errores (70 avisos en la incremental) | **0 errores** (70 avisos en la incremental, los mismos de paquetes y de pruebas ajenas) | Verde |
| `dotnet test Wms.Tests` | 3868 | **3878 de 3878** | Verde |
| `dotnet test Wms.IntegrationTests` | 1299 | **1303 de 1305** (8 min 34 s). Las 2 fallas son ajenas e intermitentes; al repetir sus dos clases, **14 de 14** | Verde con nota |
| `yarn test` | 1848 en 268 archivos | **1879 de 1879** en 269 archivos, exit 0 | Verde |
| `yarn typecheck` | 0 | **0** `error TS`, exit 0 | Verde |
| `yarn eslint . --ignore-pattern '.claude/**'` | 44 errores, 144 avisos | **44 errores, 144 avisos** (188 problemas, exit 1) | Sin cambio |
| `yarn build` | Exit 0 | **Exit 0** («Build complete!») | Verde |

- **Las pruebas nuevas** son las de las fases:
  - BE: +10 unitarias (`InvoiceConsolidationRule` y las reglas de unir) y +6 de integración (`InvoiceMergeTests` y vecinas).
  - FE: +31 en Vitest y un archivo de specs nuevo, de FE-1, FE-2 y el ajuste previo.
- **Las 2 fallas de integración** son `VehicleLabelTests.ExportVehicleLabel_ReturnsPdf_AndRecordsTheTruck` y `NationalizedInventoryReportTests.QA2_F05_032_…`, con `23505 duplicate key … idx_vehicle_plate` en `OperationalData.SeedVehicleAsync`: dos pruebas sembraron la misma placa en la corrida completa. No tocan facturación ni archivos de este plan, y al repetir las dos clases pasan las 14 pruebas. No se abrió ficha: es una prueba frágil previa, no un defecto de la app (§4, observación 12).
- **El lint** sale con exit 1 por los 44 errores previos. Los dos archivos que cambió esta fase dan 0 problemas.
- **`yarn build`** corrió al final, con el dev server de 3000 en marcha. El árbol quedó limpio y el dev server siguió sirviendo (200 en `/billing`).
- **`wms-postgres-db`** quedó como estaba. Testcontainers usó su propio contenedor, que se retira solo.

## 2. QA en el navegador (QA-CM-01 a 14)

**Las columnas caben:** el modal mide 1.148 px y la tabla del paso 1, 1.094 px de ancho, con `scrollWidth` igual a `clientWidth` en Almacenamiento, en Otros servicios de contado y en Otros servicios a crédito. No hay desplazamiento horizontal a 1440 px.

| Caso | Resultado | Qué se vio | Evidencia |
| --- | --- | --- | --- |
| QA-CM-01 | **PASA** | El menú trae los textos de D13. Almacenamiento abre sin nada marcado, «0 de 19». El filtro «Depósito» (2026BA00001) no marca: «0 de 4». La casilla del encabezado marca lo visible y deja un período del depósito, con «Un período por depósito». Al cambiar el filtro, lo marcado se conserva: «3 cobros marcados · $ 178.500 (3 fuera del filtro)». «Solo marcados» muestra los 3 aunque haya filtro | `qa-cm-00-menu-d13.jpg`, `qa-cm-01-02-almacenamiento-abre-sin-marcar-ocho-columnas.jpg`, `qa-cm-01-filtro-deposito-no-marca.jpg`, `qa-cm-01-06-encabezado-marca-lo-visible-un-periodo.jpg`, `qa-cm-01-marcado-fuera-del-filtro.jpg`, `qa-cm-01-solo-marcados.jpg` |
| QA-CM-02 | **PASA** | Las ocho columnas en Almacenamiento, de contado y a crédito, con «Depósito», «Cliente» y «Destinatario» y sus filtros. El filtro «Destinatario» de contado lista destinatarios con un solo cobro (Importador QA Cobro Bascula, QA Conductor Guia Salida y, antes del grupo, Persona QA CM Contado), con su tipo y documento, y sus filas salen en la tabla | `qa-cm-01-02-almacenamiento-abre-sin-marcar-ocho-columnas.jpg`, `qa-cm-02-contado-ocho-columnas.jpg`, `qa-cm-02-filtro-destinatario-con-un-cobro.jpg` |
| QA-CM-03 | **PASA** | **Casos 1 y 4:** el período del 22/02/2027 de 2026BA00001 (a Importadora Ejemplo 1) y el montacargas M1 del mismo depósito (a Cliente Cobro Ejemplo). Paso 1: aviso de 2 destinatarios. Paso 2: «Destinatario» vacío, con su aviso; «Paga a 30 días (de Cliente Cobro Ejemplo)» y las retenciones del acuerdo del cliente, precargadas. Se eligió Importadora Ejemplo 1 y salió una sola factura, `QA-CM-03` ($ 119.000, Aprobada, a Importadora Ejemplo 1, cliente del depósito Cliente Cobro Ejemplo, vence el 11/01/2027, con Retefuente, ReteICA y ReteIVA) | `qa-cm-03-paso-2-destinatario-vacio-plazo-del-cliente.jpg`, `qa-cm-03-paso-2-importadora-listo.jpg` |
| QA-CM-04 | **PASA** | **Caso 5:** los períodos de 2026BA00003 (09/01/2027) y de 2026BA00001 (07/02/2027), los dos de Cliente Cobro Ejemplo y a Importadora Ejemplo 1. Todo precargado: destinatario, plazo y retenciones; la línea de contexto dice «A crédito · 2 cobros · 2 depósitos». Salió `QA-CM-04` ($ 119.000, base el período de 2026BA00003, con las mismas retenciones) | `qa-cm-04-paso-2-todo-precargado-dos-depositos.jpg` |
| QA-CM-05 | **PASA** (la guía compartida, no verificable en local) | Al marcar los períodos de 2026BA00015 (Cliente A QA I07) y de 2026BA00013 (Cliente Ejemplo 1) sale, antes de los avisos, «Los cobros marcados no son de un mismo cliente: en Almacenamiento la factura es de un solo cliente.», y «Siguiente: facturar» queda deshabilitado; al desmarcar uno se habilita. Por el API, un período con un cobro de otro cliente da 400 «Los cobros no son de un mismo cliente: …». La base local no tiene ninguna guía con depósitos de dos clientes (C-CF-01 no trae filas con más de un cliente); la cubren las pruebas de `InvoiceConsolidationRule` y de `consolidation-preload` | `qa-cm-05-bloqueo-dos-clientes.jpg`, `qa-cm-05-06-11-api-rechazos.txt` |
| QA-CM-06 | **PASA** | Con el período del 07/02/2027 de 2026BA00001 marcado, marcar el del 22/02/2027 desmarca el primero, con «Un período por depósito». Por el API, dos períodos del mismo depósito dan 400 «El período Almacenamiento 2026BA00001 es del mismo depósito: factúrelo por separado.» | `qa-cm-06-segundo-periodo-desmarca-el-primero.jpg`, `qa-cm-05-06-11-api-rechazos.txt` |
| QA-CM-07 | **PASA** | A crédito, mismo destinatario, sin facturar: los dos montacargas de Conductor Prueba QA salen precargados como «Persona no registrada», «CC 4040401 · Paga a 30 días»; los dos de Cliente Ejemplo 1, como tercero, «NIT 820000001 · Paga a 30 días», con «Acuerdo del cliente» y «Sin retenciones» (no tiene retenciones en su acuerdo). El «Tipo» de la persona precargada sale vacío: es lo mismo que hace «Facturar» de una sola factura (§4, observación 9) | `qa-cm-07-credito-mismo-destinatario-persona-precargada.jpg`, `qa-cm-07-credito-mismo-destinatario-tercero-precargado.jpg` |
| QA-CM-08 | **PASA** | M4 (Persona QA CM Contado, 2026BA00002) y M3 (Consumidor Final, 2026BA00017). Paso 1: «… en el paso 2 se eligen el destinatario, el plazo de pago y las retenciones.». Paso 2: destinatario vacío, «Plazo de pago (días)» vacío y obligatorio, «Sin retenciones» y los avisos «Los cobros tienen 2 destinatarios: la factura sale a nombre del que se elija aquí.» y «El plazo de pago y las retenciones se ponen a mano.». Se facturó a una persona no registrada (Persona QA CM08, CC) con 17 días: la ayuda dijo «Vence el 29/12/2026» y el API guarda `dueDate` 2026-12-30T04:59:59Z (fin del 29/12/2026 en Colombia), dos líneas, `QA-CM-08` por $ 119.000. El borrador unido ya no existe (404) | `qa-cm-08-paso-1-credito-dos-destinatarios.jpg`, `qa-cm-08-paso-2-vacio-plazo-a-mano.jpg`, `qa-cm-08-paso-2-persona-plazo-17.jpg`, `qa-cm-08-api-factura-vence.txt` |
| QA-CM-09 | **PASA** | **Caso 3:** de contado, las básculas 2026T00038 (Persona QA CM Contado) y 2026T00039 (Cliente Ejemplo 1) del 12/12/2026. Paso 2: las tres tarjetas, vacías, y «Los cobros tienen 2 destinatarios: cada cobro queda a nombre del que se elija aquí.». Se eligió «Consumidor final» y salió el grupo; las dos facturas quedaron a nombre de Consumidor Final | `qa-cm-09-paso-1-contado-dos-destinatarios.jpg`, `qa-cm-09-paso-2-contado-destinatario-vacio.jpg` |
| QA-CM-10 | **PASA** | De contado, los dos cobros de Cliente Ejemplo 1 (guías 2026S00002 y 2026S00008): el paso 2 abre en «Tercero registrado» con Cliente Ejemplo 1 elegido, «NIT 820000001 · 2 cobros pagados». Se cambió a «Consumidor final» sin problema. Se cerró sin facturar | `qa-cm-10-contado-mismo-destinatario-precargado.jpg` |
| QA-CM-11 | **PASA** | Por el API (C-ADF-02): sin `recipient` con destinatarios distintos, 400; sin `paymentTermDays` a crédito sin período con destinatarios distintos, 400; un período incluido con una base que no es período, 400; un período a una persona no registrada, solo y al unir, 400; `paymentTermDays` sin `includeInvoiceIds`, 400; 366 y −1, 400 en `errors[]`. Todos con los textos de §10 del plan. «Un cobro de otro destinatario ya se une»: lo muestran `QA-CM-03` y `QA-CM-08` | `qa-cm-05-06-11-api-rechazos.txt`, `qa-cm-08-api-factura-vence.txt` |
| QA-CM-12 | **PASA** | Se cerró otra vez el período de 2026BA00001 (borrador del 09/03/2027, a Importadora Ejemplo 1). Su «Facturar» dice «El depósito 2026BA00001 tiene 1 cobro más a crédito.»: cuenta el montacargas del 11/12/2026 a Cliente Cobro Ejemplo, de otro destinatario. El enlace abre Almacenamiento con el filtro «Depósito» en 2026BA00001 y los dos cobros marcados, «2 de 2», $ 119.000, con el aviso de 2 destinatarios. Se cerró sin facturar | `qa-cm-12-aviso-un-cobro-mas-otro-destinatario.jpg`, `qa-cm-12-enlace-abre-almacenamiento-filtrado-y-marcado.jpg` |
| QA-CM-13 | **PASA** | «Deshacer grupo» del grupo de QA-CM-09: el mensaje ya no dice «con su destinatario» y suma «Los cobros vuelven a Pendientes a nombre de Consumidor Final.». Con el motivo «QA-CM-13: prueba de deshacer el grupo», los dos cobros volvieron a Pendientes de contado a nombre de Consumidor Final | `qa-cm-13-deshacer-grupo-a-nombre-de.jpg` |
| QA-CM-14 | **PASA** (la tasa pendiente, no verificable en local) | «Facturar» de un período (2026BA00001): «Destinatario» con «+», «NIT 810000001 · Paga a 30 días (de Cliente Cobro Ejemplo)», «Vence el 11/01/2027», retenciones del acuerdo con ✎ y «X», el resumen de Stitch y el estado al pie. «Facturar» de un montacargas a Persona QA No Conductor: las cuatro tarjetas (con «Conductor del vehículo»), «CC 7070701 · Paga a 30 días» y el aviso «Persona QA No Conductor tiene 1 cobro más a crédito de otros servicios.». Por el API, unir un borrador a crédito con un cobro de contado da 400 «Contado y crédito no se mezclan: el cobro Báscula 2026T00038 es de contado.». C-CF-01 no trae hoy ninguna fila con `rateBlocked` en local | `qa-cm-14-facturar-suelto-persona-tipo-vacio-igual.jpg`, `qa-cm-12-aviso-un-cobro-mas-otro-destinatario.jpg`, `qa-cm-05-06-11-api-rechazos.txt` |

## 3. Defectos

Ninguno. La fase I no abrió fichas; su único cambio de código es el ajuste previo de §0. La última ficha sigue siendo `DEF-F11-042`.

## 4. Observaciones para el usuario

No son defectos. Se anotan para que el usuario decida.

**Decisiones de las fases (§10 del plan), revisadas en el navegador:**

1. **El texto del 400 del rango** («El plazo de pago debe ser un número de días entre 0 y 365.») no estaba en el plan (BE-1). Sale en `errors[]`, porque lo da el validador; la pantalla no lo deja pasar, porque el campo va de 0 a 365.
2. **C-ADF-01, con un período de base, lista también los cobros sin cliente** (BE-1). Ninguna pantalla lo usa ya.
3. **«Cambiar destinatario» (C-F07-06) no exige un tercero registrado en un período** (BE-1). Ninguna pantalla lo usa.
4. **Un tercero precargado y sin tocar se envía como `{ customerId }`** (FE-1). Solo la persona no registrada sin tocar va como `recipient: null`.
5. **El consumidor final común abre en su tarjeta** (FE-1). No se vio en el navegador: lo cubren las specs de FE-1.
6. **«(de {cliente})» sale con un período aunque no haya destinatario elegido** (FE-1), como en QA-CM-03: el plazo es del cliente del período.
7. **La línea de contexto cuenta los depósitos distintos de todas las filas** (FE-1): «2 depósitos» en QA-CM-04.
8. **«Solo marcados» ignora los filtros y no cuenta para «Limpiar filtros»; el filtro «Destinatario» tiene «Sin destinatario»; la casilla del encabezado deja un período por depósito; el aviso de «Facturar» de un período usa el primer depósito de la fila** (FE-2). Todo se vio así.

**Lo que se vio en esta fase:**

9. **El «Tipo» de la persona precargada sale vacío** en el paso 2 (QA-CM-07): «Nombre completo» y «Número» vienen llenos, el «Tipo» muestra el marcador «Tipo» y la ayuda debajo sí dice «CC 4040401». «Facturar» de una sola factura hace lo mismo (QA-CM-14, Persona QA No Conductor), así que no es de este plan: la persona del borrador se envía como está (P9 de «Facturar»), sin leer el campo. Si la operaria cambia el nombre o el número, tiene que elegir el tipo.
10. **La factura de $ 0 se puede marcar en Almacenamiento:** el período de $ 0 de 2026BA00013 (Cliente Ejemplo 1) sale en la tabla porque C-CF-01 lo trae con `isZeroValue` en falso. Así era antes de este plan. Unirlo daría una factura con una línea en $ 0.
11. **Después de facturar, la consola muestra un 400** de `GET billing/invoices/{id}/issue-draft` («Solo se facturan borradores o facturas de contado sin N.º SIIGO.»): es la nueva lectura del borrador que ya se facturó. No se ve en pantalla. Mientras el modal se cierra, la línea de contexto parpadea «A crédito · 0 cobros».
12. **Dos pruebas de integración ajenas comparten una placa** (§1): fallan a veces en la suite completa con `idx_vehicle_plate`. Conviene que `OperationalData.SeedVehicleAsync` genere placas únicas.
13. **El alto del modal cambia con las filas** del paso 1: con pocas filas se encoge.
14. **«Retenciones de el cliente»:** el nombre accesible del grupo de retenciones de un borrador sin cliente dice «de el» (se ve en el árbol de accesibilidad de «Facturar» de un montacargas a una persona). Es previo.

## 5. Datos de prueba que quedan en `wmsdb`

Todo se creó con la app o con el API:
- cierres de período (`POST billing/storage-periods/close`), que abren el período siguiente con su borrador;
- usos de montacargas con «Requiere factura» (`POST warehouse/forklift-uses/start` y `…/end`, $ 50.000 + IVA = $ 59.500, la observación «QA-CM fase I M1» a «M5»);
- dos básculas de contado de solo peso (`POST weighbridge/weighing-only/initiate` y `…/process-payment`, $ 26.250 cada una).

**Para la QA del usuario, sin facturar:**
- **Su caso:** QRI120 y QRI223 de «Consumidor Final», $ 45.000 cada uno, en Otros servicios a crédito.
- **Un depósito con «Facturar a» (casos 1 y 4):** 2026BA00001 tiene el período del 09/03/2027 al 23/03/2027 en borrador, a nombre de Importadora Ejemplo 1 ($ 59.500, cliente Cliente Cobro Ejemplo), y un montacargas a crédito del 11/12/2026 (ABC122) a nombre de Cliente Cobro Ejemplo ($ 59.500). Sirve para Almacenamiento y para el aviso de «Facturar» del período.
- **El bloqueo de un solo cliente:** los períodos en borrador de 2026BA00015 (Cliente A QA I07, a Comercial B QA I07, $ 72.000), de 2026BA00013 (Cliente Ejemplo 1, $ 0) y de 2026BA00001 (Cliente Cobro Ejemplo).
- **Borradores a crédito de otros servicios, de destinatarios distintos:** Conductor Prueba QA (2 montacargas de QAC101 en 2026BA00017), Persona QA No Conductor (2: 2026BA00002 y 2026BA00013), Cliente Ejemplo 1 (4 montacargas de XAI1204 en 2026BA00013, dos de ellos de esta fase), Cliente Cobro Ejemplo (QAC101 de 2026BA00017 y el de 2026BA00001) y Consumidor Final (QRI120 y QRI223).
- **Cobros de contado pagados sin N.º, de destinatarios distintos:** Cliente Cobro Ejemplo (8), Cliente Ejemplo 1 (2), Consumidor Final (2026T00038 y 2026T00039, que vuelven del grupo deshecho), Importador QA Cobro Bascula (1) y QA Conductor Guia Salida (1).

**Facturas de esta fase, aprobadas:**
- `QA-CM-03`: el período del 22/02/2027 y el montacargas M1 de 2026BA00001, a Importadora Ejemplo 1, $ 119.000, con retenciones;
- `QA-CM-04`: los períodos de 2026BA00003 (09/01/2027) y de 2026BA00001 (07/02/2027), a Importadora Ejemplo 1, $ 119.000, con retenciones;
- `QA-CM-08`: los montacargas M4 (2026BA00002) y M3 (2026BA00017), a Persona QA CM08, a 17 días, $ 119.000.

**El grupo de QA-CM-09** (`QA-CM-09`, 2026T00038 y 2026T00039 a Consumidor Final) se deshizo en QA-CM-13; los cobros quedaron a nombre de Consumidor Final.

## 6. Documentos

- **`contexto/decisiones.md`:** nueva `DEC-115`. Quedan marcadas «enmendado por `DEC-115`» estas viñetas:
  - de `DEC-109`: «Unir cobros a crédito (D1 a D8)»;
  - de `DEC-111`: «Filtros en la columna (D5 a D7)»;
  - de `DEC-112`: «Un solo lugar (D1 a D4)», «Almacenamiento (D5 y D6)», «Otros servicios (D7 a D9)», «Lo que sale (D12 y D13)» y «El aviso en "Facturar" (D15)»;
  - de `DEC-113`: «Filtros en la columna en el paso 1 (D7 y D8)»;
  - de `DEC-114`: las de D1 y D9, D2, D3, D4, D5, D6, D7 y D8, D8 (el aviso) y el riesgo aceptado.
- **`contexto/patrones-de-interfaz.md`, PI-32, «Modal de consolidación»:** la tabla libre con sus columnas y filtros, «Solo marcados», el filtro que no marca, los avisos y el bloqueo del pie del paso 1, y el destinatario editable y «Plazo de pago (días)» en el paso 2; sale `InvoiceIssueFixedRecipient`; la fuente, en la columna de origen.
- **`contexto/convenciones-tecnicas.md`:** sin cambios.
- **`contexto/estado.md`:** el hito del 2026-12-12 y el pendiente 16 con `DEC-115`.
- La sesión orquestadora registra §5 y §10 del plan y `planes/README.md`.

## 7. Lo que le queda por probar al usuario

- **Su QA en local,** sobre los datos de §5. El API (5281) y el frontend (3000) quedan corriendo en el HEAD de la rama.
  - Almacenamiento: marcar libremente, filtrar sin que se marque nada, «Solo marcados» y el bloqueo con períodos de dos clientes.
  - Los casos 1 y 4 con 2026BA00001: el período y el montacargas a nombre del cliente, en una sola factura al «Facturar a» o al cliente.
  - Otros servicios a crédito con destinatarios distintos: el plazo a mano y su vencimiento, y las retenciones agregadas a mano.
  - De contado con destinatarios distintos, y «Deshacer grupo».
  - Su caso con QRI120 y QRI223.
- **Las observaciones de §4,** sobre todo la 9 (el «Tipo» vacío de la persona) y la 10 (el período de $ 0).
- **La fusión en `develop` y el despliegue,** con su aprobación. La rama trae `DEC-109` a `DEC-115`.
