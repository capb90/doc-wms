# Informe de la fase I — «Tiquete» del depósito con el diálogo de impresión de Báscula (compuertas, QA en el navegador y documentos)

> **Fecha de corte:** 2026-12-17. **Plan:** `planes/sprint-11/plan-cerrado-dialogo-tiquete-deposito-2026-12-17.md` (fase I, con P1 = A y P2 = B). **Decisión:** `DEC-125`.
> **Código probado:** rama `ac/dialogo-tiquete-deposito`, publicada en los dos repos, sin cambios en esta fase.
> - **BE `81dc75a2`:** BE-1.
> - **FE `7e31ef3`:** FE-1.
>
> Referencia «antes»: `v1.0.0-rc.8` (BE `develop` `a77be50b`, FE `develop` `c714347`), la base del plan. Sus cifras son las de la fase I-2 de `DEC-124` (`planes/sprint-11/informe-qa-ajustes-comentarios-cliente-2026-12-17.md` §1 y §9.1), sobre el mismo código: entre esa fase y la etiqueta solo cambió el `CHANGELOG.md` de cada repo.
> **Ambiente:** local, con la base `wmsdb` (Docker, puerto 5433). El API de la rama en `http://localhost:5298` y el frontend de la rama en `http://localhost:3019` (dev server), con las entradas `wms-api-comentarios` y `wms-frontend-comentarios` de `.claude/launch.json`. Los puertos del usuario (5281/3000, 5296/3016 y 5297/3018) no estaban corriendo y no se tocaron. Navegador integrado a 1440 × 900 y a 375 × 812. **Los dos servidores de esta fase se detuvieron al terminar.**
> **Migraciones:** ninguna en este plan; `has-pending-model-changes` sale limpio. No se tocaron `wms_capacitacion`, `wms_ensayo_df`, `develop` ni staging.
> **Usuarios:** `admin`, `c_exterior` y `bascula` en el navegador, con el formulario de inicio de sesión; `facturacion` y `c_exterior` por el API para el 403/200 de la observación. Sin contraseñas en este documento.
> **Cómo se leyeron los PDF:** en la página se interceptaron `window.open` y la descarga para registrar el tipo y el tamaño del PDF sin abrir pestañas ni el diálogo de impresión del sistema; la consulta (`sections`, `receipt`) se leyó en la red. Después se pidió el mismo PDF por el API, con la misma consulta y el mismo usuario, y se leyó con `pdftotext`; las imágenes `qa-dt-0n-pdf-*.png` son ese PDF rasterizado.
> **Datos:** ubicados con consultas SQL de solo lectura; nada se creó. **Evidencias:** `planes/sprint-11/evidencias-dialogo-tiquete-deposito/` (24 archivos).
> **Sin fusionar en `develop` ni desplegar:** esperan la QA y la aprobación del usuario.

## 1. Compuertas (suite completa)

| Compuerta | Antes (`v1.0.0-rc.8`) | Después (BE `81dc75a2`, FE `7e31ef3`) | Resultado |
| --- | --- | --- | --- |
| `dotnet build Wms.sln` | 0 errores, 244 avisos | **0 errores, 244 avisos** | Verde |
| `dotnet ef migrations has-pending-model-changes` | Limpio | **Limpio** (exit 0) | Verde |
| `dotnet test Wms.Tests` | 4111 de 4111 | **4112 de 4112** (+1, la fila de `TicketObservationAccess` de BE-1) | Verde |
| `dotnet test Wms.IntegrationTests` | 1384 de 1384 | **1384 de 1385** en la corrida completa (+1, la prueba de BE-1, en verde), 9 min 50 s; la única falla es un intermitente anterior (abajo) que pasó 5 de 5 al repetir su clase dos veces | Verde, con un intermitente anterior documentado |
| `yarn test` | 2056 en 285 archivos | **2059 de 2059** en 286 archivos, exit 0 (+3: un caso en `DepositEntriesStage.spec.ts` y el spec nuevo `DepositListExpansion.spec.ts`) | Verde |
| `yarn typecheck` | 0 | **0** `error TS`, exit 0 | Verde |
| `yarn lint` | 394 errores, 559 avisos | **394 errores, 559 avisos** (953 problemas), exit 1 | Sin cambio |
| `yarn build` | Exit 0 | **Exit 0** («Build complete!») | Verde |

- Las compuertas del frontend se corrieron con el dev server detenido, y las del backend antes de arrancar el API de la rama.
- **El intermitente de integración:** `Wms.IntegrationTests.Warehouse.ForkliftUseTruckTests.StartForkliftUse_WithoutTruck_Rejected` falló al sembrar el camión con `23505: duplicate key value violates unique constraint "idx_vehicle_plate"`. La semilla (`WeighbridgeFlow.SeedTruckAsync` → `OperationalData.RandomPlate`) usa una placa al azar de seis dígitos con el prefijo `QS`, compartida por muchas pruebas en la misma base de la corrida, y chocó con otra. La rama no toca esa prueba ni su semilla (`git diff a77be50b 81dc75a2` solo cambia los cinco archivos de BE-1), y la clase pasó 5 de 5 dos veces seguidas. Es un tercer intermitente, además de los dos conocidos (`WeighbridgeHistoryTests.Exits_HaveTheLegacyColumns` y `ExitGuideChargeTests.GuideServiceInactive_Returns409`, que pasaron en esta corrida). No se arregló (anterior al plan).

## 2. Contrato real

- **CE guarda la observación (D3):** desde el navegador, como `c_exterior`, `PATCH weighbridge/{ciclo}/ticket-observations` → **200** y el PDF → 200 (QA-DT-03); ninguna respuesta 403 en la sesión. Por el API, con `{"observations": null}` sobre el ciclo de QAB501: `c_exterior` → **200**; `facturacion` → **403**, y la observación no cambió.
- **Las secciones del PDF (D6):** solo «Tara» pide `sections=Tare&receipt=false` y el PDF trae «Tara del vehículo» y «PESO DE LA MERCANCÍA», sin el bruto; solo «Entrada» pide `sections=Entry`; con las tres y el recibo, `sections=Entry,Tare,Reweigh&receipt=true`, y el PDF trae «ENTRADA · Peso bruto», «REPESAJE · Peso tara», «Tara del vehículo», el peso de la mercancía y la factura con «Servicio de Báscula $ 26.250». Igual que desde Báscula (`DEC-120`).

## 3. QA en el navegador

### 3.1 Datos

- **Usados** (ubicados con consultas de solo lectura en `wmsdb`):
  - **importación con el repesaje pendiente y con el ciclo completo:** 2026BA00023 (Confirmado): QAB505 · 2026T00044 (solo el bruto; tara calculada 12.000) y QCP501 · 2026T00059 (bruto 30.000 y repesaje 23.333);
  - **importación con el ciclo completo:** 2026BA00019 (QAB501 · 2026T00040) para Admin y 2026BA00021 (QAB503 · 2026T00042) para CE;
  - **exportación:** 2026EXP00002 (Borrador; QF4ZG1 · 2026T00031, solo el primer pesaje);
  - **inspección:** 2026INSP00003 (Borrador; QAF401 · 2026T00018, ciclo completo);
  - **entrada anulada:** ABC121 de 2026BA00001 (anulada, sin ciclo); **entrada sin ciclo:** ABC125 de 2026BA00002 (vigente).
- **Observaciones de prueba:** las cuatro entradas impresas (QAB505, QCP501, QAB501 y QAB503) tenían la observación vacía. QA-DT-02 y QA-DT-03 guardaron un texto de prueba en QAB501 y QAB503; al terminar se borró desde el diálogo de Báscula (imprimiendo con la observación vacía), y la consulta de control devuelve `null` en los cuatro ciclos, **como estaban**.
- **Cambiados por imprimir:** la primera impresión del ciclo quedó marcada en QAB505, QAB501 y QAB503 (QCP501 ya la tenía). Es el comportamiento de siempre (D6). Exportación e Inspección solo abrieron el diálogo y se cerraron sin imprimir.
- **Creados:** ninguno.
- **Sin tocar:** los datos que las fases anteriores dejaron al usuario (2026BA00026, 2026BA00025, 2026BA00030, 2026BA00012 y 2026BA00013).

### 3.2 Casos

| Caso | Resultado | Qué se vio | Evidencia |
| --- | --- | --- | --- |
| QA-DT-01 | PASA | Como `admin`, Importación › 2026BA00023 › Entradas › ⋮ › «Tiquete» de QAB505 (repesaje pendiente): abre «Imprimir tiquete · QAB505 · 2026T00044» con «Entrada (bruto 32.000)» y «Tara (calculada 12.000)» marcadas, «Repesaje (pendiente)» deshabilitada, «Incluir recibo ($ 23.000)» apagado y «Observación (opcional)» vacía, como en Báscula. Solo «Tara» → `sections=Tare&receipt=false`, «Tiquete listo para imprimir.» y un PDF con solo la sección de la tara. QCP501 (ciclo completo) llega con las tres secciones; con «Incluir recibo» → `receipt=true` y el PDF trae el recibo. A 375 px el diálogo mide 356 px y no desborda | `qa-dt-01-dialogo-repesaje-pendiente.jpg`, `qa-dt-01-solo-tara.png`, `qa-dt-01-pdf-solo-tara.png`, `qa-dt-01-ciclo-completo-con-recibo.png`, `qa-dt-01-pdf-con-recibo.png`, `qa-dt-01-celular-dialogo.jpg` |
| QA-DT-02 | PASA | Como `admin`, desde el detalle de 2026BA00019, «Tiquete» de QAB501 con la observación «QA-DT-02 observacion desde el deposito (Admin)»: `PATCH` 200, el PDF la trae en «OBSERVACIONES» y quedó guardada en el ciclo. Como `bascula`, Báscula › Entradas › ⋮ › «Imprimir» de QAB501 la precarga | `qa-dt-02-admin-escribe-observacion.png`, `qa-dt-02-pdf-con-observacion.png`, `qa-dt-02-bascula-ve-observacion-admin.jpg` |
| QA-DT-03 | PASA | Como `c_exterior`, el menú de QAB503 (2026BA00021) trae «Tiquete» (sin «Repesar» ni «Anular pesaje», que son de Báscula). Con «QA-DT-03 observacion de Comercio Exterior»: `PATCH` **200**, PDF 200, «Tiquete listo para imprimir.», sin ninguna respuesta 403 ni errores en la consola; el PDF trae la observación. Como `bascula`, «Imprimir» de QAB503 en el historial la precarga | `qa-dt-03-ce-menu-tiquete.jpg`, `qa-dt-03-ce-escribe-observacion.png`, `qa-dt-03-ce-tiquete-listo.jpg`, `qa-dt-03-pdf-con-observacion-ce.png`, `qa-dt-03-bascula-ve-observacion-ce.jpg` |
| QA-DT-04 | PASA | Como `c_exterior`, el botón «Tiquete: {placa} · {depósito}» de la fila expandida abre el mismo diálogo, uno solo en la página: **Importación** (2026BA00023, QAB505: Entrada y Tara marcadas, Repesaje deshabilitada; solo «Entrada» → `sections=Entry`, PDF de 46.504 bytes); **Exportación** (2026EXP00002, QF4ZG1: solo «Entrada (bruto 20.000)»; Tara y Repesaje «(pendiente)», deshabilitadas); **Inspección** (2026INSP00003, QAF401: las tres secciones, recibo $ 25.000). A 375 px, en Inspección, el diálogo mide 356 px. Exportación e Inspección se cerraron sin imprimir | `qa-dt-04-importacion-fila-expandida.jpg`, `qa-dt-04-importacion-fila-expandida-dialogo.jpg`, `qa-dt-04-exportacion-fila-expandida-dialogo.jpg`, `qa-dt-04-inspeccion-fila-expandida-dialogo.jpg`, `qa-dt-04-celular-inspeccion-dialogo.jpg` |
| QA-DT-05 | PASA | Como `bascula`: en Báscula › Entradas, ⋮ › «Imprimir» abre el diálogo de siempre (QAB503 y QAB501), y Báscula sigue guardando la observación (al borrarla e imprimir, `PATCH` 200 y la base queda en `null`). En el paso Tiquete de QAB503 (`process/…?paso=tiquete`), «Imprimir» abre el mismo diálogo (se cerró sin imprimir). Como `c_exterior`: la entrada anulada ABC121 (2026BA00001) no ofrece ninguna acción, tampoco «Tiquete»; la entrada sin ciclo ABC125 (2026BA00002) ofrece «Editar», «Tarjeta del vehículo» y «Agregar de la lista de empaque», sin «Tiquete», y en la fila expandida solo tiene la tarjeta | `qa-dt-05-historial-menu-imprimir.jpg`, `qa-dt-05-paso-tiquete-dialogo.jpg`, `qa-dt-05-entrada-anulada-sin-tiquete.jpg`, `qa-dt-05-entrada-sin-ciclo-sin-tiquete.jpg`, `qa-dt-05-fila-expandida-sin-ciclo-sin-tiquete.jpg` |

## 4. Defectos

Ninguno en el código del plan. No se tocó código en esta fase.

## 5. Observaciones (sin cambio; para el usuario)

1. **Una entrada anulada muestra el ⋮ con el menú vacío.** En la etapa Entradas, la fila anulada (ABC121 de 2026BA00001) conserva su botón de acciones, pero al abrirlo no hay opciones: ninguna acción es visible para una entrada anulada sin ciclo (la regla `actionsFor` es la misma en `v1.0.0-rc.8`). Es anterior al plan.
2. **El tercer intermitente de integración** (§1): la placa al azar de `RandomPlate` puede repetirse entre pruebas de la misma corrida. Si molesta, se arregla con placas únicas en la semilla, en un plan aparte.
3. **Imprimir desde el depósito también marca la primera impresión del ciclo** y guarda la observación para Báscula (D3 y D6). Es lo que decidió el plan; queda dicho para la capacitación de CE.

## 6. Documentos

- **`contexto/decisiones.md`:** nueva `DEC-125`, con D1 a D6 (P1 = A y P2 = B), los desvíos aceptados de BE-1 y FE-1 y las cifras de esta fase.
- **Marcas de enmienda «*(enmendado por `DEC-125` …)*»:**
  - `planes/sprint-11/f03-bascula/plan-cerrado-f2-f03-bascula-2026-11-24.md`: D33 (el modal también desde el depósito), la fila y la ficha de C-F03-36 (`TicketObservationAccess`) y la nota para I-03 sobre el 403 de CE;
  - `planes/sprint-11/f05-comercio-exterior/plan-cerrado-f2-f05-comercio-exterior-2026-11-25.md`: D4 (el tiquete de la fila expandida) y D40 (el «Tiquete» de la etapa Entradas).
  - Los informes de QA anteriores y `qa/resultados/F9-anexo-matriz-api.md` (matriz de la campaña QA) no se reescribieron.
- **`contexto/estado.md`:** el hito del 2026-12-17, con la rama sin fusionar ni desplegar.
- La sesión orquestadora registra §9 del plan y `planes/README.md`.

## 7. Lo que le queda por probar al usuario

- **Su QA en local** con la rama `ac/dialogo-tiquete-deposito` en los dos repos (las entradas `wms-api-comentarios` y `wms-frontend-comentarios` de `.claude/launch.json`, puertos 5298 y 3019). Esta fase no dejó nada corriendo.
  - **Detalle del depósito:** «Tiquete» de una entrada con el repesaje pendiente (p. ej. QAB505 de 2026BA00023) y de una con el ciclo completo; elegir secciones, el recibo y la observación, e imprimir.
  - **Con un usuario de CE:** escribir una observación, imprimir y verla en Báscula. Si quiere dejar los datos como estaban, borrarla después (desde el diálogo, imprimiendo con la observación vacía).
  - **La tabla de depósitos:** el «Tiquete» de la fila expandida en Importación, Exportación e Inspección.
- **Decidir sobre las observaciones de §5** si alguna le estorba. Ninguna es de este plan.

## 8. Despliegue

Sin migraciones ni contratos nuevos. El backend (BE-1) y el frontend (FE-1) van juntos: sin BE-1, CE recibiría 403 al imprimir desde el diálogo. Va a `develop` y a staging, como `v1.0.0-rc.9`, solo con la aprobación del usuario.
