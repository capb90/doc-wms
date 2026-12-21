# Informe de la fase I — f01 Anulaciones y cobros dobles (integración, QA en el navegador y fusión)

> **Fecha de corte:** 2026-12-21. **Plan:** `planes/sprint-12/f01-anulaciones/plan-cerrado-s12-f01-anulaciones-2026-12-20.md` (fase I). **Decisión:** `DEC-126`.
> **Código probado:** rama `s12/f01-anulaciones` de los dos repos. BE: `7c02181f` (sobre `ddd0341c` de BE-5; la fase I solo agrega el `CHANGELOG.md`). FE: `f256de1` (sobre `ab1af78` de FE-3). Fusión en `develop` con `--no-ff`: BE `436a409e`, FE `07ab72bb`, publicadas. Referencia «antes»: `develop` BE `edaeb926`, FE `55b558e`.
> **Ambiente:** local, base `wmsdb` (Docker, puerto 5433) con las tres migraciones de f01 aplicadas. API publicado desde la rama en `http://localhost:5282`; frontend `yarn dev` en `http://localhost:3000` contra ese API. Navegador Chromium (Playwright) a 1440 × 900, `es-CO`.
> **Usuarios:** los de prueba por rol de `Frontend/wms/README.md` (`facturacion`, `bascula`, `c_exterior`, `bodega`, `admin`), cada pantalla con el suyo. Sin contraseñas en este documento.
> **Datos:** inventados, placas `QAF101` a `QAF129`, documentos `QAF1nn-DOC`, notas crédito `NC-QAF-…`, N.º SIIGO `QAF-SIIGO-…`. Clientes y terceros de prueba de la base local («Cliente QA DC Calculo», «Cliente Ejemplo 2/3»).
> **Evidencias:** `planes/sprint-12/f01-anulaciones/evidencias/` (94 capturas, prefijo `qaNNN-`).
> **Fusión:** con la autorización del usuario que transmitió la sesión que orquesta («quiero que termines de hacer la implementación completa de la f01 y la fusiones a develop…»), la fase I fusiona en `develop` sin esperar la QA del usuario. **La QA local del usuario queda pendiente.**

## 1. Compuertas

| Compuerta | Antes | Después (rama) | Resultado |
| --- | --- | --- | --- |
| `dotnet build Wms.sln` | 0 errores (BE-5) | **0 errores** | Verde |
| `dotnet ef migrations has-pending-model-changes` | limpio | «No changes have been made to the model since the last migration.» | Limpio |
| `dotnet test Wms.Tests` (completa) | 4.205 / 4.205 (BE-5) | **4.205 / 4.205** | Verde |
| `dotnet test Wms.IntegrationTests` (completa) | 1.416 / 1.418 (BE-5) | **1.416 / 1.418** (corrida final, 9 min 56 s) | Verde salvo M7 y una intermitente (§1.1) |
| Filtros de BE-1 a BE-5 (unión, §6) | — | Wms.Tests **1.822 / 1.822**; Wms.IntegrationTests **696 / 697** | Verde salvo M7 |
| `yarn test` (completa) | 292 archivos, 2.107 / 2.109 (FE-3) | **293 archivos, 2.108 / 2.110** | Verde salvo las 2 de siempre |
| Guardias `test/unit/guards` | 9 / 51 | **9 / 51** | Verde |
| Specs de FE-1 a FE-3 y los de la fase I | — | **32 archivos / 272 pruebas** | Verde |
| `yarn typecheck` | 0 | **0** `error TS` | Verde |
| `eslint` de los archivos tocados | — | **39 archivos, 0 problemas** | Verde |
| `yarn build` | — | **exit 0** | Verde |

Las 2 pruebas del FE que fallan son las de `test/unit/billing/mocks.spec.ts` (FE-B4, D46, la factura simulada `m7` que vence el 2026-12-19): fallan en `develop` por la fecha y no son de f01.

### 1.1 Pruebas de integración del backend

Se corrió la suite completa tres veces sobre la rama, que no cambió código del backend desde BE-5:

1. **Primera corrida** (salida `-v q`, sin nombres): 1.411 / 1.418.
2. **Segunda corrida, con TRX**, cerca de la medianoche: 1.414 / 1.418. Fallaron:
   - `F08.InvoicePaymentsTests.M7`, la de siempre: la factura sembrada sale `Overdue` por la fecha.
   - `StorageBillingByMerchandiseTypeTests.DefaultCycleIsFifteenDays_QA2F07A024`: esperaba el 21/12 y salió el 20/12.
   - `DraftCorrectionRecalculationTests.ConfirmedMainData_CurrencyToUsd_AssignsWeeklyRateAndRecalculates`.
   - `RatesAgreementsTests.StoragePeriod_ChargesWithTheTariffsOfItsStartDay`.

   Las tres últimas dependen de la hora de la corrida: a las 00:36, corridas solas, pasan en la rama y en `develop` (`edaeb926`, en un worktree temporal). M7 falla en los dos.
3. **Corrida final** (01:00): **1.416 / 1.418**. Fallan M7 y `Logistics.EntryLogListTests.List_FiltersAndSortsInTheServer`, que trajo una fila de más.
   - La prueba filtra por un token aleatorio de 5 dígitos dentro de la placa, y otra placa aleatoria de la misma corrida puede contenerlo: es una colisión de datos de prueba, como las de `RandomPlate`.
   - La clase pasa sola dos veces (6 / 6).
   - f01 no tocó Logistics.

Con los filtros de BE-1 a BE-5 (la unión de §6), solo falla M7.

## 2. Lo que hizo la fase I

**Servicios conectados (§4.2, fila I).** Las fuentes HTTP de facturación (`invoice.http.ts`: anular con `{ reason, creditNoteNumber }`, `reviewAlerts`, `discard`; `invoice-group.http.ts`: anular el grupo), de Báscula (`void.http.ts`: las tres vistas previas), de CE (`deposit.http.ts`: `cancel` y `cancelPreview`) y de Salidas (`exit.http.ts`: `reopen` y `reopenPreview`) llaman al API real. Las consultas invalidan su prefijo después de cada mutación.

**Lo que sobraba, borrado.**
- El texto «…y su cobro» del diálogo de anular el pesaje.
- `EnsureCanCancelManually` y sus pruebas: salieron del backend en BE-1; en la rama no queda ninguna referencia.
- Los avisos (toasts) del depósito anulado. `DepositStageDetail.vue` muestra el resultado en `CorrectionResultDialog` (`voidImpactResultView`).
- `billing/composables/pending-integration.ts`.
- `cancelDepositResultSchema`.

**Defectos de f01 encontrados en la QA y corregidos, cada uno con su prueba:**

| # | Defecto | Causa | Corrección | Prueba |
| --- | --- | --- | --- | --- |
| I-1 | Tras anular un pesaje, la consola mostraba `GET …/void-preview` → 409 con el diálogo aún abierto | La invalidación de `weighbridgeKeys.all` después de anular volvía a pedir la vista previa, que el API ya rechaza | `useInvalidate` de `weighbridge.queries.ts` excluye las consultas `void-preview` | `test/unit/weighbridge/void-preview-invalidation.spec.ts` (nueva): falla sin la corrección (2 llamadas), pasa con ella (1) |
| I-2 | **Bloqueante:** la página de Notificaciones dejaba de cargar («no cumple su esquema») cuando había un aviso nuevo de f01, y el catálogo de Administración rompía su `.length(32)` | `notificationTypeCodeSchema` no tenía `InvoiceAutoCancelledAfterVoid` ni `ReceptionVoided` (BE-1 y BE-3 los agregaron al catálogo, 34 tipos) | Los dos códigos en `users/contracts/notification.ts`; el número de tipos sale del enum; los simulados de Administración suman los dos tipos con los datos del catálogo del backend | `notification-type-mocks.spec.ts` (34 tipos, 38 roles por tipo, módulos) y `NotificationTypesPage.spec.ts` (34 filas): 8 archivos / 52 pruebas en verde |

## 3. QA en el navegador (QA12-F01-001 a 054)

Los 54 casos pasan. Para preparar los datos se usó el API con el usuario de cada rol, que hace lo mismo que la pantalla: registrar y cobrar en Báscula, confirmar depósitos y salidas, recibir en Bodega, facturar y consolidar. Se verificó en el navegador. Cuando la vista no muestra el dato (estado de un pago, ubicaciones, ciclos), se confirmó por API o por SQL de solo lectura. Las excepciones se dicen en el caso.

| Caso | Resultado | Qué se vio | Evidencia |
| --- | --- | --- | --- |
| 001 | **PASA** | QAF101, cobro de contado sin N.º. «Anular pesaje» desde Báscula › Historial: la factura queda Anulada y el pago, Rechazado. El depósito `2026BA00037` se anula (era su único camión) | `qa001-*` |
| 002 | **PASA** | Salida `2026SM00031` confirmada con guía de contado `2026S00020`. «Anular guía» (CE › Salidas): la factura de la guía queda Anulada con su pago de $ 25.000 | `qa002-037-*` |
| 003 | **PASA** | Depósito `2026EXP00008` (QAF127, a crédito). CE › Anular depósito: el borrador de báscula de $ 26.250 queda Anulado | `qa003-*` |
| 004 | **PASA** | El resultado de 001 lista «Facturas anuladas»: N.º, estado anterior, total y «con su pago» | `qa004-*` |
| 005 | **PASA** | Aviso «El WMS anuló la factura sin número (Pagada, $ 26.250) porque el pesaje 2026T00069 se anuló… También anuló su pago» | `qa005-010-050-*` |
| 006 | **PASA** | QAF101 se registra y se cobra de nuevo (`2026T00090`). Pendientes › Báscula, buscando QAF101: un solo cobro vivo | `qa006-*` |
| 007 | **PASA** | La salida de 002 se confirma de nuevo y emite la guía `2026S00021` (Pagada). En la base, la guía `2026S00020` tiene su factura Anulada y la `2026S00021`, la única viva. En Pendientes › Guías no queda nada de esa salida | `qa007-*` |
| 008 | **PASA** | QAF102 a crédito (borrador). Al anular el pesaje, el borrador queda Anulado y Facturación recibe el aviso | `qa008-*` |
| 009 | **PASA** | QAF103 con N.º `QAF-SIIGO-103`. El diálogo lista «Quedan para revisión de Facturación · QAF-SIIGO-103 · Aprobada · $ 26.250», sin «…y su cobro» | `qa009-*` |
| 010 | **PASA** | «Revise la factura QAF-SIIGO-103…», como hoy | `qa005-010-050-*` |
| 011 | **PASA** | La fila sale con fondo ámbar (`pending-row--review`) y el ícono. El detalle dice «Pesaje 2026T00071 anulado · Usuario Báscula · fecha · Motivo… · Ver origen», y el enlace abre el ciclo | `qa011-*` |
| 012 | **PASA** | «Marcar como revisada» con motivo: sale de Pendientes y sigue Aprobada. El historial dice «Alerta: Pesaje 2026T00071 anulado» y «Alerta revisada…» con usuario y motivo | `qa011-012-*`, `qa012-historial.jpg` |
| 013 | **PASA** | QAF104 con N.º. «Anular» desde Pendientes pide la nota crédito; queda «Factura QAF-SIIGO-104 anulada.» y sale de la lista | `qa013-*` |
| 014 | **PASA** | QAF105 a crédito con un pago verificado de $ 10.000. Un solo paso («Se anulan la factura y sus pagos ($ 10.000)»): factura Anulada, pago Rechazado, sin «Anular pago» antes | `qa014-*` |
| 015 | **PASA** | QAF106 con N.º. Sin la nota crédito no deja («Digite el N.º de la nota crédito de SIIGO.»); con ella, anula. El banner y el historial dicen «Nota crédito NC-QAF-106» | `qa015-*` |
| 016 | **PASA** | QAF107, contado pagada sin N.º: no pide la nota crédito y anula con su pago | `qa016-*` |
| 017 | **PASA** | Motivo «corto»: «El motivo debe tener entre 10 y 500 caracteres.» | `qa017-*` |
| 018 | **PASA** | QAF108, contado pagada con N.º: se anula con `NC-QAF-108` y el pago queda Rechazado | `qa018-*` |
| 019 | **PASA** | Unida `QAF-SIIGO-UNI1` a crédito (período de `2026EXP00003`, báscula de QAF112 y guía `2026S00019`). Se anula el pesaje de QAF112 y luego la factura desde Pendientes: «Vuelven a Pendientes los cobros de: Guía 2026S00019, Depósito 2026EXP00003». Vuelven dos borradores: el del período ($ 198.280, en Almacenamiento con «Facturar») y el de la guía ($ 25.000, en Guía de salida) | `qa019-*` |
| 020 | **PASA** | El cobro de la báscula anulada (QAF112) no vuelve: no está en Pendientes › Báscula | `qa020-*` |
| 021 | **PASA** | En la base, una sola factura viva por operación: la guía `2026S00019` → un borrador; el período → un borrador; QAF111 → su propio borrador; QAF112 → solo la unida anulada | Por SQL de solo lectura |
| 022 | **PASA** | Grupo de contado `QAF-SIIGO-GRP1` con las básculas de QAF116 y QAF117; se anula el pesaje de QAF116. Desde Pendientes, el diálogo «Anular el grupo QAF-SIIGO-GRP1» separa «Se anulan con su pago · Tiquete 2026T00081 QAF116» y «Vuelven a Pendientes como pagados sin N.º SIIGO · Tiquete 2026T00082 QAF117». Resultado: la de QAF116 Anulada con el pago Rechazado; la de QAF117 Pagada, sin N.º y sin grupo | `qa022-*` |
| 023 | **PASA** | Unida `QAF-SIIGO-UNI2` sin origen anulado, anulada desde su página: «Anulada». El aviso dice «use «Refacturar» en la factura anulada»; el depósito `2026EXP00004` sale en Almacenamiento con «Refacturar» | `qa023-*` |
| 024 | **PASA** | Depósito B `2026EXP00005` con QAF118 (recibido) y QAF119, cuyo ciclo es el de QAF120, que llevó carga al depósito vivo `2026EXP00006`. Tras anular: las dos entradas quedan anuladas; el ciclo compartido sigue `Complete` con la entrada de QAF120 viva; el ciclo de QAF118, `Canceled`, y su factura con N.º queda para revisión, según la política. El ciclo compartido se armó por SQL (`warehouse_storage_entries.weighbridge_cycle_id`), como `CancelDepositTests`, porque el flujo de hoy le da a cada documento su propio ciclo | `qa024-*` |
| 025 | **PASA** | La vista previa lista camiones, depósitos, «Bodega recibió este camión el 21/12/2026… la recepción se anula», «Salidas que se cancelan 2026SM00030», «Stock que sale… Arroz: 80», facturas que se anulan (período $ 198.280) y facturas para revisión (`QAF-SIIGO-118`) | `qa024-025-*` |
| 026 | **PASA** | Al confirmar: «Depósito 2026EXP00005 anulado», con los mismos bloques y además «Períodos de almacenamiento cerrados» y «Recepciones anuladas», sin avisos sueltos | `qa024-026-*` |
| 027 | **PASA** | QAF121, ya recibido en A-02. «Anular pesaje» advierte «Bodega recibió este camión el 21/12/2026 en 2026EXP00007: la recepción se anula…» y no bloquea. También lista el montacargas `QAF-SIIGO-MONT1` | `qa027-029-*` |
| 028 | **PASA** | Recepción directa de QAF123 (`2026INSP00009`). La anulación desde Báscula › Historial › Inspección ya no responde 409: anula la recepción y el depósito. En CE, la etapa Entradas no ofrece «Anular pesaje» para una entrada sin ciclo, como dice la regla de la fila (`scaleCycle`) | `qa028-*` |
| 029 | **PASA** | La recepción de QAF121 queda anulada con motivo, usuario y fecha. A-02 conserva los 15 de QAF122 (otro camión) y se liberan los 40 de QAF121 | `qa027-029-*`; ubicación por API |
| 030 | **PASA** | Bodega › Notificaciones: «Recepción anulada · Se anuló la recepción del camión QAF121 en el depósito 2026EXP00007 (21/12/2026): … Se liberaron sus ubicaciones.» | `qa030-*` |
| 031 | **PASA** | Bodega › Historial: la fila en rojo con «Anulada»; el detalle, «Anulada el 21/12/2026 00:37 por Usuario Báscula: …». En Trazabilidad (Administrador, porque Bodega no tiene esa página en el menú), «Bodega · recepción · Anulada» con el motivo | `qa031-*` |
| 032 | **PASA** | QAF121 se registra de nuevo (`2026EXP00010`) y aparece en Bodega › Recepción, por recibir | `qa032-*` |
| 033 | **PASA** | `QAF-SIIGO-MONT1` sigue Aprobada, con la alerta «La recepción del camión QAF121 se anuló», y entra a Pendientes › Montacargas en ámbar | `qa033-*` |
| 034 | **PASA** | Ninguna fila anulada tiene ⋮ en los tres historiales: Entradas (QAF102, 103, 104, 116 con tiquete; QAF123 sin tiquete, Inspección), Salidas (QAF129, salida de Báscula pagada y anulada) y Solo pesaje (`QCP901`, dato de otra QA) | `qa034-*` |
| 035 | **PASA** | La fila expandida abre con «Anulado el … por …: {motivo}» en rojo (`rgb(220, 38, 38)`) y el detalle debajo | `qa035-*` |
| 036 | **PASA** | `GET weighbridge/{ciclo de QAF129}/ticket/pdf` → 409 «El pesaje está anulado: su tiquete no se imprime.» | Por API |
| 037 | **PASA** | «Anular guía»: «La salida 2026SM00031 vuelve a Borrador para corregirla y emitir otra guía. El stock regresa al depósito. … El cobro de la guía 2026S00020 se anula con su pago de $ 25.000: cobre la guía nueva con ese dinero.» | `qa002-037-*` |
| 038 | **PASA** | Salida `2026SM00032` en Borrador: «La salida 2026SM00032 no se hará: se libera lo reservado. Es el estado final y no se puede deshacer.» | `qa038-*` |
| 039 | **PASA** | En la salida confirmada, «Cancelar salida» sale bloqueada con el tooltip «Primero anule la guía.» | `qa039-*` |
| 040 | **PASA** | Depósito `2026EXP00004` (UNI2 anulada): «Refacturar» como acción principal y «Descartar» en el ⋮ | `qa023-040-*` |
| 041 | **PASA** | «Descartar» con motivo: «Factura QAF-SIIGO-UNI2 descartada.» El API la devuelve con `discarded` (quién, cuándo, motivo); el período queda sin cobro | `qa041-042-*` |
| 042 | **PASA** | El depósito sale de Pendientes › Almacenamiento | `qa041-042-*` |
| 043 | **PASA** | El historial de la factura dice «Descartada · Usuario Facturación · Motivo: …» | `qa043-*` |
| 044 | **PASA** | Una factura de báscula anulada solo ofrece «Descargar PDF»; una viva, «Facturar» y «Anular». «Descartar» no existe en báscula | `qa044-*` |
| 045 | **PASA** | QAF128 (borrador a crédito): en CE › depósito › Editar, el peso de la mercancía pasa de 18.000 a 17.500. En Pendientes, el detalle muestra la alerta «Peso corregido» | `qa045-*` |
| 046 | **PASA** | Borrador del período de `2026EXP00003`: se cambia el cliente a «Cliente Ejemplo 2» y luego el tipo a «Granos». El panel muestra dos alertas, una por cambio. El cambio se hizo con `PUT …/main-data`, el mismo que usa la pantalla de CE | `qa046-047-*` |
| 047 | **PASA** | Alta en Clientes y acuerdos de «Cliente Ejemplo 2» con «Facturar a» «Cliente Ejemplo 3» (por API, `POST rates/customers`, el de la pantalla): alerta «Facturar a cambió» en el panel. La factura conserva su destinatario («Cliente Ejemplo 2») | `qa046-047-*` |
| 048 | **PASA** | Guía `2026S00019` en borrador. En CE › Salidas › «Cambiar modo de pago», pasa de Pendiente por facturar a Pago inmediato (efectivo): alerta «Forma de pago de la guía» | `qa048-*` |
| 049 | **PASA** | Cada alerta muestra qué cambió (título en negrita), quién, cuándo, «Motivo: …» o «Sin motivo», y «Ver origen», como fija D30 | `qa045-*`, `qa046-047-*`, `qa048-*` |
| 050 | **PASA** | Aviso «El WMS anuló la factura sin número (Borrador, $ 26.250) porque el pesaje 2026T00070 se anuló. Motivo…» | `qa005-010-050-*` |
| 051 | **PASA** | Reportes › Cobros por servicio (Báscula, 21/12/2026): no aparece ninguna factura anulada (`QAF-SIIGO-104` a `108`); el total es $ 262.500 | `qa051-*` |
| 052 | **PASA** | Reportes › Facturación anual 2026: diciembre no cuenta `QAF-SIIGO-106` ni el grupo `QAF-SIIGO-GRP1` | `qa052-*` |
| 053 | **PASA** | Báscula › Reportes, placa QAF101: dos filas (el ciclo anulado `2026T00069` y el vivo `2026T00090`), «Total facturado $ 26.250». El PDF dice lo mismo | `qa053-*` |
| 054 | **PASA** | En claro y en oscuro, solo la fila con alerta de revisión lleva el fondo ámbar; los borradores sin alerta, no | `qa011-054-*`, `qa054-*` |

### Observaciones (no son defectos de f01)

- **Reporte diario de báscula:** la fila del ciclo anulado se lista sin marca de anulada y suma en los pesos totales; solo el total facturado la excluye, que es lo que pide D22. Si se quiere marcar la fila, queda como propuesta. **Corregida el 2026-12-21** (`wms-api` `a537f601`, `wms-web` `bf0be0b8`): la fila del pesaje o la entrada anulados trae `isVoided`, sale en rojo con «Anulado» en la pantalla y en el PDF (en el Excel, «· Anulado» en el tiquete), y sus pesos ya no suman en bruto, tara ni neto.
- **Página de una factura anulada:** sigue mostrando «Saldo por cobrar» y «Vence el…» de antes de anularla. Es la cabecera de hoy, que f08 rediseña (D33). **Corregida el 2026-12-21** (`wms-web` `bf0be0b8`): la franja de montos de una anulada queda en tres celdas, sin «Saldo por cobrar», «Vence el» ni «% pagado», y el «Resumen» sin «Saldo por cobrar». «Vencimiento» de «Datos de la factura» no cambia.
- **Aviso «Revise la factura…»:** muestra el valor sin `$`. Es el texto de antes de f01. **Corregida el 2026-12-21** (`wms-api` `a537f601`): el total va con «$», como el aviso de D15.
- **Factura unida en Pendientes › Báscula:** `QAF-SIIGO-UNI1` salió en esa pestaña como «Tiquete 2026EXP00003».
- **Valor del pesaje anulado:** la vista previa y el resultado de un pesaje que es parte de una unida muestran solo su parte ($ 26.250 de los $ 249.530). Es lo que diseñó `WeighingVoidOwnTotals`.
- **Detalle de la entrada corregida (045):** en Pendientes, «Pesos (kg)» sigue mostrando el neto del ciclo (18.000), no el peso corregido de la mercancía. Es el bloque de antes de f01.
- **Título del 409 del tiquete:** el problema dice «Recurso duplicado.», el título genérico de los 409. La pantalla no lo muestra, porque la fila anulada no ofrece «Tiquete».
- **Datos de otras sesiones de QA** aparecen en Pendientes y en los reportes de la misma base.

## 4. Lista de revisión de `patrones-de-interfaz.md` §3 (pantallas que tocó f01)

Pantallas: Pendientes (pestañas y detalle), diálogo de anular factura y grupo, página de la factura, los tres historiales de Báscula y su fila expandida, los diálogos de vista previa y de resultado (Báscula, depósito de CE, Salidas), Salidas de CE, Bodega › Historial y su detalle, Trazabilidad y Notificaciones.

| Punto | Resultado |
| --- | --- |
| 1–6 bis (página y tabla) | Cumple. f01 no agrega columnas ni filtros. El estado «Anulada» es un `Tag` en la columna de estado que ya existía; las placas, en `VehiclePlateTag`; el orden no cambia |
| 7 (botones y ⋮) | Cumple: las acciones nuevas («Marcar como revisada», «Descartar», «Anular») van en el ⋮ |
| 8 (ninguna acción vacía o sin función) | Cumple: las filas anuladas no tienen ⋮ (D45); en la factura de báscula anulada no aparece «Descartar»; «Cancelar salida» de una confirmada sale bloqueada con su motivo, como los demás bloqueos (D47) |
| 9–10 | Cumple: ninguna acción secundaria navega ni borra lo digitado; «Ver origen» es un enlace |
| 11 (detalle en drawer; historiales de Báscula en la fila expandible) | Cumple: el banner de la recepción va en el drawer de Bodega; el motivo de la anulación, en la fila expandida (`DEC-119`) |
| 12–13 | No aplica |
| 14–16 (formularios y motivos) | Cumple: el motivo solo donde la regla lo pide (anular, revisar, descartar); la nota crédito solo con N.º SIIGO (D32); «Cambiar modo de pago» no pide motivo y la alerta dice «Sin motivo» |
| 17 (sin avisos explicativos, sin códigos internos) | Cumple: el contexto va en el encabezado del modal («Anular depósito 2026EXP00005», «Anular el grupo QAF-SIIGO-GRP1»); una línea por bloque; ningún código interno a la vista, y la auditoría no se menciona (§5.5) |
| 17 bis, 18–21 | No aplica: no hay datos deducidos, altas rápidas, ediciones de entidades nuevas, interruptores ni cobros |
| 22 (números es-CO, PDF) | Cumple: montos con `formatCurrency`; el PDF del reporte diario conserva el encabezado y el pie del cliente |
| 23 (mockup, patrón aprobado) | Cumple: el resultado del depósito usa `CorrectionResultDialog`, el mismo de Báscula; las alertas, `Message` `warn` (D30) |
| 24 (convenciones y guardias) | Cumple: guardias 9 / 51 en verde |
| 25 (celular) | No aplica: Facturación y CE no trabajan en el celular |

## 5. Pendientes

- **QA local del usuario:** pendiente. La fusión en `develop` se hizo sin ella, por la autorización transmitida por la sesión que orquesta.
- `F08.InvoicePaymentsTests.M7` (BE) y las 2 de `mocks.spec.ts` (FE, `m7`) siguen fallando por la fecha de los datos sembrados, antes y después de f01.
- Las observaciones de §3 quedan como candidatas para otra ronda; ninguna bloquea f01. Las tres primeras se corrigieron el 2026-12-21 a pedido del usuario (`wms-api` `a537f601`, `wms-web` `bf0be0b8`) y se fusionaron en `develop` el mismo día (`wms-api` `a5199d02`, `wms-web` `6d612ff1`).
