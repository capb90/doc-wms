# Informe de la fase I — Cobro propio de las operaciones (compuertas, migración, relleno, QA en el navegador y documentos)

> **Fecha de corte:** 2026-12-16. **Plan:** `planes/sprint-11/plan-cerrado-cobro-propio-operaciones-2026-12-16.md` (fase I, con P1 = A). **Decisión:** `DEC-121`.
> **Código probado:** rama `ac/cobro-propio-operaciones`, solo en el BE, publicada.
> - **BE `73a8a467`:** BE-1 (`d9ce8add`, con la migración `20261216235956_AddWeighbridgeInvoiceItemLinks`) y BE-2 (`73a8a467`). Esta fase no cambió código.
> - **FE:** sin cambios; se probó con `develop` `2f79f11`.
>
> Referencia «antes»: las cifras de `develop` (`v1.0.0-rc.6`, `DEC-120`) de `contexto/estado.md`.
> **Ambiente:** local, con la base `wmsdb` (Docker, puerto 5433). La rama corrió en puertos propios: API en `http://localhost:5298` y frontend en `http://localhost:3019` (copia de `develop` `2f79f11` con `git archive`), detenidos al terminar. El API del usuario en `5281` (código de `develop`, anterior a `DEC-120`) y su frontend en `3000` no se tocaron; el de `5281` sirvió de referencia «antes» **sobre la misma `wmsdb`**, solo con lecturas. Navegador a 1440 × 900.
> **Migración:** `AddWeighbridgeInvoiceItemLinks` aplicada en esta fase, **solo en `wmsdb`**. No se tocaron `wms_capacitacion`, `wms_ensayo_df` ni staging. **El despliegue lleva la migración y el relleno, en este orden: `migrate` → relleno con Admin → uso,** cada paso con la aprobación del usuario (§7).
> **Usuarios:** `admin` (el relleno, por el API), `bascula` y `bodega` (los cobros, por el API y en el navegador) y `facturacion` (la consolidación, el pago y la anulación, en el navegador), de los de prueba por rol de `Frontend/wms/README.md`. Sin contraseñas en este documento.
> **Datos:** preparados solo con la app o con el API; ningún SQL que escriba (las consultas a la base fueron de solo lectura, para contar).
> **Evidencias:** `planes/sprint-11/evidencias-cobro-propio-operaciones/`.
> **Sin fusionar en `develop` ni desplegar:** esperan la QA y la aprobación del usuario.

## 0. Migración y relleno (QA-CP-07)

- **Migración:** `dotnet ef database update --project Wms.Infrastructure --startup-project Wms.Api` sobre `wmsdb`. Antes, `migrations list` mostraba `20261216235956_AddWeighbridgeInvoiceItemLinks (Pending)`; después, aplicada. `has-pending-model-changes`: «No changes have been made to the model since the last migration.»
- **Antes del relleno** (conteo de solo lectura): 22 ciclos con factura y 34 entradas con factura de báscula, 0 con línea; 56 facturas de báscula, cada una con **una** línea `BASCULA` (54 con una sola línea y 2 con dos líneas, una de otro servicio).
- **El relleno** (`POST administration/legacy-import/weighbridge-invoice-lines`, como `admin`):

  | Corrida | `linked` | `cyclesLinked` | `entriesLinked` | `alreadySet` | `unmatched` |
  | --- | --- | --- | --- | --- | --- |
  | 1.ª | 56 | 22 | 34 | 0 | 0 |
  | 2.ª | 0 | 0 | 0 | 56 | 0 |

- Con `facturacion`, el endpoint responde 403.
- **Después** (solo lectura): 0 ciclos o entradas con factura y sin línea; 0 líneas que no sean de su factura; 0 líneas que no sean `BASCULA`; 0 facturas de báscula sin línea `BASCULA` (el caso de $ 0 del desvío de BE-2 no existe en `wmsdb`).
- **El hallazgo original:** el ciclo del tiquete `2026T00035` pasa de $ 54.750 a **$ 29.750** en Historial › Solo báscula.
- **QA-CP-07: PASA.**

## 1. Compuertas (suite completa)

| Compuerta | Antes (`develop`, `DEC-120`) | Después (`73a8a467`) |
| --- | --- | --- |
| `dotnet build Wms.sln --no-incremental` | 0 errores | 0 errores, 244 advertencias (las mismas de BE-2), 14,8 s |
| `dotnet ef migrations has-pending-model-changes` | limpio | limpio |
| `dotnet test Wms.Tests` | 4024 | **4061/4061**, 9 s |
| `dotnet test Wms.IntegrationTests` | 1334 (con un intermitente ajeno) | **1349/1350**, 9 min 5 s |

- **El fallo de integración es intermitente y ajeno al plan:** `ForkliftUseTruckTests.StartForkliftUse_TruckOfAnotherService_Rejected` falló con `23505 duplicate key … idx_vehicle_plate` en `OperationalData.SeedVehicleAsync`: la semilla de la prueba repitió una placa aleatoria. La clase completa, corrida de nuevo, pasa 5/5. No es el intermitente conocido de `DEC-120` (`WeighbridgeHistoryTests.Exits_HaveTheLegacyColumns`).
- Sin cambios en el frontend: no se corrieron sus compuertas.

## 2. QA en el navegador y por el API (QA-CP-01 a 07)

Cada caso se miró en la rama (`5298`) y en `develop` (`5281`) sobre los mismos datos: historial, detalle (`cycles/{id}/detail`), `GET weighbridge/cycles/{id}`, el PDF del tiquete con `receipt=true` y el reporte diario. Los PDF «antes» y «después» quedan en las evidencias.

| Caso | Resultado | Evidencia |
| --- | --- | --- |
| **QA-CP-01** — solo báscula a crédito (`QCP101`, tiquete `2026T00052`, $ 26.250) y la guía a crédito `2026S00015` ($ 29.750), consolidadas en «Consolidar facturas» › Otros servicios a crédito como `QA-CP-01` ($ 56.000) | **PASA.** Facturación muestra `QA-CP-01` con las dos líneas y $ 56.000, como antes (D1). En `develop`: historial, detalle y cobro en $ 56.000, las dos líneas en el ciclo y el recibo imprime guía y báscula con «VALOR TOTAL $ 56.000». En la rama: $ 26.250 en todo, solo «Servicio de Báscula», `amountPaid` 0 y sin pagos; el recibo imprime solo la báscula, $ 26.250 y «FACTURA QA-CP-01». Anulada `QA-CP-01`, la rama sigue en $ 26.250 «Anulada» y `develop` en $ 56.000 | `qa-cp-01-consolidar-bascula-y-guia.jpg`, `qa-cp-01-03-facturacion-consolidadas-sin-cambio.jpg`, `qa-cp-01-02-historial-solo-bascula-valor-propio.jpg`, `qa-cp-01-05-detalle-qcp101-anulada-valor-propio.jpg`, `qa-cp-01-tiquete-recibo-develop-antes.pdf`, `qa-cp-01-tiquete-recibo-rama-despues.pdf` |
| **QA-CP-02** — dos tiquetes a crédito (`QCP201` `2026T00053`, $ 26.250; `QCP202` `2026T00054`, con el valor cambiado a $ 31.500) consolidados como `QA-CP-02` ($ 57.750) | **PASA.** `develop` muestra $ 57.750 en los dos. La rama: `2026T00053` $ 26.250 y `2026T00054` $ 31.500 en historial, detalle y recibo; el modal de impresión dice «Incluir recibo ($ 31.500)» | `qa-cp-02-modal-imprimir-recibo-propio-qcp202.jpg` |
| **QA-CP-03** — período del depósito `2026BA00024` ($ 178.500) + báscula de entrada `QCP301` `2026T00058` ($ 26.250) + montacargas a crédito ($ 59.500), consolidados en Almacenamiento como `QA-CP-03` ($ 264.250, retención 2,5 %) | **PASA.** El tiquete de entrada: `develop` $ 264.250 (también `entries[].invoiceTotal`), la rama $ 26.250. «Pagado» del montacargas: sin pagos, $ 0 en los dos; tras un abono de $ 100.000, `develop` $ 100.000 y la rama **$ 0** (P1 = A); con la factura Pagada, `develop` $ 258.625 (lo pagado de toda la factura) y la rama **$ 59.500** (su línea). El montacargas de contado ($ 50.000) sale igual en los dos | `qa-cp-03-montacargas-pagado-propio.jpg` |
| **QA-CP-04** — reporte diario de facturación de báscula del 2026-12-16 (API y PDF) | **PASA.** `develop`: subtotal $ 509.750, IVA $ 52.000, total $ 561.750 (Ingreso $ 316.750, Salida $ 52.500, Solo pesaje $ 192.500), con las filas `2026T00052` en $ 56.000, `T00053` y `T00054` en $ 57.750 y `T00058` en $ 264.250. La rama: $ 280.000 / $ 14.000 / $ 294.000 (Ingreso $ 78.750, Salida $ 52.500, Solo pesaje $ 162.750), con `T00052` $ 26.250, `T00053` $ 26.250, `T00054` $ 31.500 y `T00058` $ 26.250: la guía y el período no entran y cada tiquete de `QA-CP-02` cuenta su línea una vez. En pantalla, con `2026T00059` del caso 05, 12 filas y $ 320.250. El Excel sale del mismo DTO y no se descargó | `qa-cp-04-reporte-diario-bascula-solo-lineas-propias.jpg` |
| **QA-CP-05** — anular y refacturar | **PASA, sobre otra factura.** `QA-CP-01` no se puede refacturar: el API responde 400 «La factura QA-CP-01 no tiene períodos de almacenamiento; genere de nuevo el cobro desde su operación.» y la pantalla solo ofrece «Refacturar» en Pendientes › Almacenamiento (regla anterior, sin cambio; §4). Se probó con `QA-CP-05` (período de `2026BA00023` $ 178.500 + báscula `QCP501` `2026T00059` $ 26.250 = $ 204.750): anulada y refacturada como `QA-CP-05R`, la entrada pasa a la línea copiada; la rama muestra $ 26.250 con «N.º QA-CP-05R» en el tiquete y el historial, y `develop` $ 204.750 | `qa-cp-05-tiquete-recibo-refacturada-rama.pdf` |
| **QA-CP-06** — facturas no consolidadas | **PASA, salvo la variante de $ 0 por acuerdo (No verificable en local).** Báscula de contado (`QCP601` `2026T00055` y `QCP603` `2026T00057`), a crédito sola (`QCP602` `2026T00056`, borrador), el $ 0 de una entrada duplicada (`DUP123`, `2026T00016`) y el montacargas de contado: valores y texto del recibo iguales en `develop` y en la rama, en historial, detalle, recibo, reporte y «Pagado». No hay en `wmsdb` un acuerdo vigente de báscula en $ 0 (los de «Cliente A QA I07» vencieron el 28 y el 30 de noviembre), así que esa variante queda en la prueba `AgreementZeroWeighbridgeTests` | — |
| **QA-CP-07** — relleno | **PASA** (§0) | — |

- **Guías (D9):** sin valores de la factura en pantalla; no se probaron aparte en el navegador; las fija la prueba de BE-2.

## 3. Defectos

Ninguno. No se abrió ficha `DEF-F11-050`.

## 4. Observaciones para el usuario

- **Trazabilidad del camión** (`GetTraceabilityTruck`): sigue mostrando el total de cada factura, también de una consolidada. Está fuera de Báscula y Montacargas (desvío de BE-2); **lo decide el usuario**.
- **Una consolidada de Otros servicios no se refactura:** la refacturación es solo de períodos de almacenamiento (regla anterior). Por eso QA-CP-05 se hizo sobre una consolidada de almacenamiento.
- **«Pagado» con abonos (P1 = A):** con la factura `QA-CP-03` en «Pago parcial», el montacargas muestra $ 0. Es el riesgo aceptado en el plan (§5).
- **Totales distintos entre módulos:** en una consolidada, Báscula y Montacargas muestran menos que Facturación; el N.º de la factura lleva a la factura completa.
- **La referencia «antes» (`5281`) es anterior a `DEC-120`:** su tiquete aún dice «Tara (real)» y «Peso manifiesto»; solo se compararon el recibo y los valores.
- **`QCP603` no salió en $ 0:** se quiso usar para el $ 0 por acuerdo, pero sin acuerdo vigente quedó como un contado normal; vale como otro contado.
- **Prueba intermitente:** la placa aleatoria de `OperationalData.SeedVehicleAsync` puede repetirse (§1).

## 5. Datos de prueba que quedan en `wmsdb`

Todos con la transportadora «Transportes Ejemplo 1», Colombia, Tractomula, observación de la entrada «QA cobro propio de las operaciones» y 31.250 kg brutos. Se buscan por placa en Báscula › Historial y por N.º en Facturación.

| Placa | Operación | Tiquete | Factura |
| --- | --- | --- | --- |
| `QCP101` | Solo báscula a crédito, «Cliente A QA I07» | `2026T00052` | `QA-CP-01` (con la guía `2026S00015`), **Anulada** |
| `QCP201`, `QCP202` | Solo báscula a crédito, «Cliente Ejemplo 1» | `2026T00053`, `2026T00054` | `QA-CP-02`, aprobada |
| `QCP301` | Entrada al depósito `2026BA00024` (documento `CP-QAAB-506`), crédito a «Comercial B QA I07»; montacargas a crédito (Turbo, $ 59.500) y de contado (Sencillo, $ 50.000) | `2026T00058` | `QA-CP-03`, **Pagada** (abono de $ 100.000 y pago del resto) |
| `QCP501` | Entrada al depósito `2026BA00023` (documento `CP-QAAB-505`) | `2026T00059` | `QA-CP-05` anulada → `QA-CP-05R`, aprobada |
| `QCP601`, `QCP603` | Solo báscula de contado | `2026T00055`, `2026T00057` | de contado |
| `QCP602` | Solo báscula a crédito sola | `2026T00056` | borrador en Pendientes (sin consolidar) |

## 6. Documentos

- `contexto/decisiones.md`: `DEC-121`, con las marcas «*(enmendado por `DEC-121` …)*» en F03 C-F03-35 (`planes/sprint-11/f03-bascula/plan-cerrado-f2-f03-bascula-2026-11-24.md`) y en F04 D28 (`planes/sprint-11/f04-bodega/plan-cerrado-f2-f04-bodega-2026-11-25.md`). La consolidación (`DEC-109`, `DEC-112` a `DEC-115`) no se enmienda.
- `contexto/estado.md`: el hito del 2026-12-16 y el pendiente 21.
- Este informe y sus evidencias.
- §8 del plan y `planes/README.md` no se tocaron (los cierra la sesión que orquesta).

## 7. Lo que le queda por probar al usuario

- En local, con la rama (API en un puerto suyo, migración ya aplicada en `wmsdb`): mirar `QCP101`, `QCP201`/`QCP202`, `QCP301` y `QCP501` en Báscula › Historial, su detalle y el tiquete con recibo, y el montacargas de `QCP301` en Bodega › Montacargas › Finalizados.
- El tiquete con recibo impreso en la impresora térmica real.
- Decidir la trazabilidad del camión (§4).
- **Despliegue** (cada paso con su aprobación): fusionar `ac/cobro-propio-operaciones` en `develop`; en staging, `migrate` (`AddWeighbridgeInvoiceItemLinks`) → el relleno `POST administration/legacy-import/weighbridge-invoice-lines` con una sesión de Admin, anotando `linked` y `unmatched` (staging puede tener consolidadas viejas con báscula) → uso. Solo backend; el frontend no cambia.
