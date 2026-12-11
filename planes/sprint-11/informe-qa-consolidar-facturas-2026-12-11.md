# Informe de la fase I — «Consolidar facturas» (compuertas, QA en el navegador y documentos)

> **Fecha de corte:** 2026-12-11. **Plan:** `planes/sprint-11/plan-cerrado-consolidar-facturas-2026-12-11.md` (fase I). **Decisión:** `DEC-112`.
> **Código probado:** rama `ac/ajustes-demo-facturacion`, publicada en los dos repos.
> - **BE `88b91787`:** la fase I agrega solo una corrección de prueba (`DEF-F11-041`) sobre `9dfcd0bb` (BE-1).
> - **FE `54eddbe`:** la fase I agrega la corrección de `DEF-F11-042` (`502ce11`) y, tras la decisión del usuario sobre la observación 2, «Observaciones» vacío (`54eddbe`), sobre `4fec897` (FE-3), que va sobre `37c86d4` (FE-2) y `6cee0a2` y `4505343` (FE-1).
>
> Referencia «antes»: las fases I anteriores. El BE, de `informe-qa-ajustes-qa-facturacion-2026-12-10.md` (sobre `c983427f`); el FE, de `informe-qa-ajustes-segunda-qa-facturacion-2026-12-10.md` (sobre `e22168a`).
> **Ambiente:** local, con la base `wmsdb` (Docker, puerto 5433). El API está en `http://localhost:5281` (`Wms.Api`, reiniciado en esta fase sobre el HEAD de BE); el frontend, en `http://localhost:3000` (dev server con HMR, en el HEAD de FE). Navegador a 1440 × 900 y 1280 × 720.
> **Usuario:** `admin` (Administrador local), de los de prueba por rol de `Frontend/wms/README.md`. Sin contraseñas en este documento.
> **Datos:** preparados solo con la app o con el API; ningún SQL a mano y ninguna migración.
> **Evidencias:** `planes/sprint-11/evidencias-consolidar-facturas/`.
> **Sin fusionar en `develop` ni desplegar:** esperan la aprobación del usuario.

## 1. Compuertas (suite completa)

| Compuerta | Antes | Primera corrida (BE `9dfcd0bb`, FE `4fec897`) | Después (BE `88b91787`, FE `502ce11`) | Resultado |
| --- | --- | --- | --- | --- |
| `dotnet build Wms.sln` | 0 errores | 0 errores | **0 errores** (70 avisos, compilación incremental, ninguno nuevo de este plan) | Verde |
| `dotnet test Wms.Tests` | 3847 | 3848 de 3848 | **3848 de 3848** | Verde |
| `dotnet test Wms.IntegrationTests` | 1281 | 1292 de 1293: falla `ConsolidationChargesTests.Cash_BringsOnlyGroupablePaidWithoutNumber` | **1293 de 1293** (8 min 24 s) | Verde |
| `yarn test` | 1730 en 259 archivos | 1787 de 1787 en 265 archivos | **1787 de 1787** en 265 archivos, exit 0, sin errores no manejados | Verde |
| `yarn typecheck` | 0 | 0 `error TS` | **0** `error TS`, exit 0 | Verde |
| `yarn eslint . --ignore-pattern '.claude/**'` | 44 errores, 144 avisos | 44 errores, 144 avisos | **44 errores, 144 avisos** | Sin cambio |
| `yarn build` | Exit 0 | Exit 0 | **Exit 0** | Verde |

- **La integración en rojo** era un problema de aislamiento de la prueba nueva de BE-1, no del producto (`DEF-F11-041`):
  - la prueba revisaba `paymentMethod` en todas las filas de contado de C-CF-01, también en las de `PaymentRulesTests`, que siembran contado pagado sin registro de pago;
  - el contrato admite `paymentMethod` nulo.

  BE `88b91787` limita la aserción a los cobros de la prueba. La corrida filtrada `ConsolidationChargesTests|PaymentRulesTests` da 17 de 17, y la suite completa, 1293 de 1293.
- **El FE se corrió dos veces.** La primera, sobre `4fec897`. La segunda, sobre `502ce11`, después de corregir `DEF-F11-042`: las cuatro compuertas, juntas, sobre el commit final.
- **El lint** sale con exit 1 por los 44 errores previos. Ninguno es de un archivo de la consolidación ni de `InvoiceIssue*`, y los dos archivos tocados en la fase I (`InvoiceConsolidationDialog.vue` y `invoice-consolidation.spec.ts`) salen limpios.
- **`wms-postgres-db`** quedó como estaba. Testcontainers usó su propio contenedor, que ya se retiró.

## 2. QA en el navegador (QA-CF-01 a 14)

| Caso | Resultado | Qué se vio | Evidencia |
| --- | --- | --- | --- |
| QA-CF-01 | **PASA** | «Consolidar facturas» en las cuatro pestañas de Pendientes, sin «Facturar en grupo». Popover «¿Qué vas a consolidar?», con Almacenamiento (A) y Otros servicios (O), `aria-haspopup="menu"` y `aria-expanded`. El foco va a Otros servicios en Báscula, Guía y Montacargas, y a Almacenamiento en su pestaña. Funcionan ↑ y ↓, `Esc` (devuelve el foco al botón), `Enter`, `A` y `O` | `qa-cf-01-popover-bascula.jpg` |
| QA-CF-02 | **PASA** | «Cliente» trae «Cliente Cobro Ejemplo · 2 depósitos» y «Cliente Ejemplo 1 · 1 depósito», con «NIT 830000002 · Plazo de pago 30 días» debajo. «Depósito» trae «2026BA00001 · QA-ADF-12-DOC · 4 cobros» y «2026BA00002 · CP-5678 · 2 cobros». La tabla trae los 2 montacargas y los 2 períodos de 2026BA00001 | `qa-cf-02-almacenamiento-clientes.jpg`, `qa-cf-02-almacenamiento-depositos.jpg`, `qa-cf-02-03-almacenamiento-tabla-un-periodo.jpg` |
| QA-CF-03 | **PASA** | El segundo período abre desmarcado, con «Un período por factura»; al marcarlo se desmarca el primero. La guía `2026S00014` sale en 2026BA00002 («También del depósito 2026BA00013») y en 2026BA00013 («También del depósito 2026BA00002») | `qa-cf-03-*` |
| QA-CF-04 | **PASA**; la fila con la tasa pendiente, **No verificable** | Chips: Todos · 4, Báscula · 0 y Guía · 0 (atenuados y deshabilitados), Montacargas · 2 y Almacenamiento · 2. Montacargas da «2 de 2» y «Marcados $ 523.600». Con un solo cobro, «Siguiente» se deshabilita. «Todos» vuelve a marcar lo visible. «Fechas» del 20 al 31/12/2026 da «1 de 1» y $ 59.500, con «Siguiente» deshabilitado. «Limpiar» restablece | `qa-cf-04-*` |
| QA-CF-05 | **PASA** (facturada; se halló `DEF-F11-042`) | Período 1 + un montacargas de 2026BA00001. En el paso 2, «Depósito 2026BA00001 · QA-ADF-12-DOC · 2 cobros», destinatario «Importadora Ejemplo 1» con `Select` y «+». Las líneas son el período y el montacargas. Subtotal $ 270.000, IVA $ 51.300 y total $ 321.300. Las retenciones de «Cliente Cobro Ejemplo» van sobre el total unido: fuente 2,5 % − $ 6.750, ReteICA 0,966 % − $ 2.608,2 y ReteIVA 15 % del IVA − $ 7.695. «Neto a recibir $ 304.246,8». Sale **una sola factura, `QA-CF-05`**, en «Consolidadas» (Montacargas + Almacenamiento), y los dos borradores dejan C-CF-01. El modal quedó en «Cargando la factura…» (§3) | `qa-cf-05-almacenamiento-paso-2-1440.jpg`, `qa-cf-05-paso-2-listo-para-facturar.jpg`, `qa-cf-05-consolidadas-una-factura.jpg`, `def-f11-042-modal-cargando-tras-facturar.jpg` |
| QA-CF-06 | **PASA** | Las tarjetas «De contado» y «A crédito» miden 2,25 rem (31,5 px con la raíz de 14 px), con el borde y el fondo primarios suaves en la elegida. Cambiar a «A crédito» limpia el destinatario y lo marcado | `qa-cf-06-07-contado-tabla.jpg`, `qa-cf-06-credito-limpia.jpg` |
| QA-CF-07 | **PASA** (grupo creado y luego deshecho) | «Facturar a» trae Cliente Cobro Ejemplo (8), Cliente Ejemplo 1 (2) y un solo «Consumidor final» (8). No salen los destinatarios con un solo cobro. En el paso 2 de Cliente Ejemplo 1 (guías `2026S00002` y `2026S00008`): destinatario fijo con candado y «Cambiar en el paso 1», «La del cobro más antiguo, 27/11/2026», el aviso de contado ya pagada, las líneas de solo lectura, «Pagado · 2 cobros − $ 50.000» y «Saldo $ 0». «Facturar 2 cobros · $ 50.000» crea el grupo `QA-CF-07`, y el modal se cierra (con la corrección de `DEF-F11-042`) | `qa-cf-07-*` |
| QA-CF-08 | **PASA** | «Cliente Cobro Ejemplo» trae 5 borradores (QAC101 × 2, ABC122 en 2026BA00002 y 2026BA00001, y la guía `2026S00014`), sin períodos. El filtro «Depósitos» con 2026BA00017 deja «2 de 2». Con QAC101 (2026BA00017) y ABC122 (2026BA00002), es decir, dos depósitos: total $ 440.300 y retenciones sobre el total. Sale **una sola factura, `QA-CF-08`**; el modal se cierra y Montacargas baja de 6 a 4 en Pendientes | `qa-cf-08-*` |
| QA-CF-09 | **PASA** | A crédito, de almacenamiento y de contado pagada: encabezado, «Datos de la factura», «Líneas», «Detalle» con su ayuda, la tarjeta del N.º en ámbar con «Obligatorio para facturar», «Neto a recibir» o «Saldo», y el pie con el estado. **«+ Agregar observaciones»** (después de FE `54eddbe`): en «Facturar» del montacargas XAI1204, que trae la observación del sistema, sale plegado; al pulsarlo abre el campo vacío y con el foco. En el paso 2 de la consolidación (2026BA00001, período 2 + ABC122) también sale plegado. No se facturó | `qa-cf-09-12-*`, `qa-cf-09-observaciones-*` |
| QA-CF-10 | **PASA**; la tasa, **No verificable** | Sin N.º: «Falta el N.º SIIGO para poder facturar. Ir al campo», que enfoca `#invoice-issue-number`. Con «Persona no registrada»: «Falta el destinatario para poder facturar. Ir al campo (y 1 más)». Completo: «Listo para facturar. Neto a recibir $ 169.026» y «Facturar» habilitado (no se envió) | `qa-cf-10-*` |
| QA-CF-11 | **PASA** | «Facturar» no tiene «Agregar cobro del cliente», ni «Cobro agregado», ni ningún `data-testid` de la unión | `qa-cf-09-12-facturar-credito-aviso-otros.jpg` |
| QA-CF-12 | **PASA** | Crédito de otro servicio (QAC101): «Cliente Cobro Ejemplo tiene 5 cobros más a crédito de otros servicios.», y el enlace abre Otros servicios a crédito con los 6 marcados. Período: «El depósito 2026BA00001 tiene 2 cobros más a crédito.», y el enlace abre Almacenamiento con el período 1 y los 2 montacargas marcados, y el período 2 en «Un período por factura». Contado (`2026T00022`): «Cliente Cobro Ejemplo tiene 8 cobros pagados sin N.º SIIGO.», y el enlace abre De contado con el destinatario y los 8 | `qa-cf-12-*`, `qa-cf-09-12-*` |
| QA-CF-13 | **PASA** | El modal mide 1050 px en los dos pasos, a 1440 × 900 y a 1280 × 720. A 1280 × 720 el lateral se alcanza entero al desplazar. A 860 px (menos de 64 rem) el lateral va debajo | `qa-cf-13-*` |
| QA-CF-14 | **PASA** | **«Consolidadas»:** la fila expandida de `QA-AQ-06` trae «Servicios · 2», «Pagos» y la franja «Retenciones» (fuente $ 1.250, ReteICA $ 483, ReteIVA $ 712,5; total $ 2.445,5). **El grupo `QA-CF-07`** (Archivadas › Guía de salida) trae el bloque «Factura en grupo», con sus 2 cobros y sus pagos. «Corregir N.º SIIGO» abre con «N.º actual», «N.º nuevo» y «Motivo» (se canceló). «Deshacer grupo», con motivo, da «Grupo QA-CF-07 deshecho: 2 cobros volvieron a Pendientes.». **Refacturar:** `QA-CF-05` se anuló y se refacturó desde Pendientes › Almacenamiento. El borrador nuevo trae las dos líneas ($ 321.300) y abre «Facturar». **«Nueva salida»** con `AppRequirementList`: de 0 de 7 a 7 de 7 | `qa-cf-14-*` |

**La tasa pendiente no se puede verificar en local.** Ningún depósito de `wmsdb` tiene la tasa pendiente, y la tasa de un depósito no se vacía desde la app. Quedan sin ver la fila `rateBlocked` con «Ir a Tasas de cambio» (QA-CF-04, D4) y el estado de la tasa en el pie de «Facturar» (QA-CF-10). Los cubren las specs de FE-1 y FE-2.

## 3. Defectos

| ID | Severidad | Qué pasaba | Corrección | Estado |
| --- | --- | --- | --- | --- |
| [`DEF-F11-041`](../../qa/resultados/defectos/DEF-F11-041.md) | MINOR | La prueba de contado de C-CF-01 revisaba filas de otras pruebas y fallaba en la suite completa de integración | BE `88b91787`: la aserción se limita a los cobros de la prueba | Verificado (1293 de 1293) |
| [`DEF-F11-042`](../../qa/resultados/defectos/DEF-F11-042.md) | MAJOR | Al facturar en «Consolidar facturas», la factura salía, pero el modal se quedaba en «Cargando la factura…». La invalidación vuelve a leer C-CF-01 antes de que el formulario emita; los cobros unidos salen, el formulario se desmonta y su `issued` se pierde. Pasaba en Almacenamiento, en crédito y en contado | FE `502ce11`: el diálogo congela lo que muestra el paso 2 mientras envía. `invoice-consolidation.spec.ts` comprueba ahora que el modal se cierra en los 4 casos que facturan: fallaban sin la corrección y pasan con ella | Verificado (QA-CF-07 y QA-CF-08 en el navegador) |

## 4. Observaciones para el usuario

No son defectos. Se anotan para que el usuario decida.

1. **La ayuda de «Detalle»** (FE-1, desvío 6) dice «El texto que describe el cobro en la factura; se precarga con el del borrador. Hasta 1.000 caracteres.».
2. **Las observaciones precargadas** (FE-1, desvío 7) traían el texto técnico del borrador, por ejemplo «Servicio de Montacargas - Placa QAC101 - Service Record: {GUID}» o «Factura de almacenamiento - período …». **Decidida por el usuario el 2026-12-11: «Empezar vacío»** (FE `54eddbe`). «Observaciones» empieza vacío y plegado en los dos modos, y sin texto se envía `null`, como antes de FE-1.
3. **«Depósito»** se muestra como «{N.º} · {documento}» (FE-2, desvío 1), porque C-CF-01 no trae la mercancía.
4. **En el aviso de contado, n incluye este cobro** (FE-3, regla 1): «… tiene 8 cobros pagados sin N.º SIIGO.» cuenta el que se está facturando.
5. **Los depósitos sin cliente no salen en Almacenamiento** (FE-2, regla 4). Por ejemplo, 2026BA00017, con montacargas QAC101.
6. **En la consolidación, «Detalle» es solo el del cobro base** (el período, en Almacenamiento).
7. **«Facturar» de un montacargas** dice «Facturar montacargas», sin la placa, con la fecha del borrador (10/12) y no la del uso (07/12). Sale de `ContextLabel`, que usa `CreatedAt` y es previo a este plan.
8. **Medidas en rem.** El popover mide 21,25 rem (297,5 px) y las tarjetas 2,25 rem (31,5 px). El plan dice 340 px y 36 px, que son las mismas medidas con una raíz de 16 px; la app usa 14 px.
9. **El calendario de «Fechas»** no se cierra con un clic fuera, solo con su botón.
10. **Los chips de servicio** no cambian su número con los filtros de fecha o de depósito.
11. **Refacturar una consolidada.** La confirmación dice «… por $ 59.500» (solo el período), pero el borrador nuevo trae todas las líneas ($ 321.300). El texto es previo (`reissue-confirm.ts`). La refacturada no ofrece «Consolidar…», porque una refacturación no se une (`DEC-109`).
12. **«Total que sale · 2 de 1 productos»** en «Nueva salida» se queda viejo al quitar un depósito. Es previo y está fuera de este plan.

## 5. Desvíos

1. **Tres cambios en la fase I,** cada uno con su prueba: BE `88b91787` (`DEF-F11-041`), FE `502ce11` (`DEF-F11-042`) y FE `54eddbe` («Observaciones» vacío, por decisión del usuario sobre la observación 2).
2. **QA-CF-05 se repitió, en la práctica, con QA-CF-08 y QA-CF-07** para ver el cierre del modal con la corrección. Los tres usan el mismo `InvoiceConsolidationDialog`, y QA-CF-08 sigue el mismo camino a crédito (`InvoiceIssueForm` en modo `consolidation`). No se facturó otra vez en Almacenamiento, para dejar el depósito al usuario.
3. **QA-CF-07 agrupó a «Cliente Ejemplo 1» (2 cobros)** en lugar de los 8 de «Cliente Cobro Ejemplo». Luego el grupo se deshizo (QA-CF-14), así que esos cobros vuelven a estar disponibles.
4. **Refacturar usó la factura `QA-CF-05`,** que se anuló para eso: solo se refactura una anulada con períodos de almacenamiento.
5. **La QA se hizo con la sesión `admin`,** que ya estaba abierta en el navegador, y no con `facturacion`.
6. **«Nueva salida» con 2026BA00003** falló con «se despacha por unidad de carga: indique la unidad de cada producto». Es un dato previo; se usó 2026BA00013.

## 6. Datos de prueba que quedan en `wmsdb`

Todo se creó con la app o con el API. Las referencias sirven para encontrarlos en Pendientes y en Facturas.

- **Para repetir Almacenamiento** (2026BA00001, «Cliente Cobro Ejemplo»):
  - el período 2 (08/01/2027 – 22/01/2027, $ 59.500);
  - el montacargas ABC122 de 2026BA00001 ($ 261.800);
  - el **borrador refacturado** de `QA-CF-05` (período 1 + montacargas, $ 321.300), que se factura solo, porque una refacturación no se une.
  - Los períodos se abrieron con `POST billing/storage-periods/close` de 2026BA00001.
- **Para repetir Otros servicios a crédito:**
  - de «Cliente Cobro Ejemplo»: QAC101 del 10/12 ($ 95.200), ABC122 de 2026BA00001 y la guía `2026S00014`;
  - de «Cliente Ejemplo 1»: el montacargas XAI1204 de 2026BA00013 ($ 261.800) y la misma guía.
  - Los montacargas ABC122 y XAI1204 se crearon con `POST warehouse/forklift-uses/start` y `…/end`, con la observación «QA-CF fase I».
- **Para repetir Otros servicios de contado:** Cliente Cobro Ejemplo (8 cobros pagados sin N.º), Cliente Ejemplo 1 (las guías `2026S00002` y `2026S00008`, otra vez sin N.º tras «Deshacer grupo») y Consumidor final (8).
- **La guía de dos depósitos `2026S00014`:** salida `2026SM00021`, creada con «Nueva salida» (1 saco de 2026BA00002 y 1 de 2026BA00013, vehículo ABC122), a crédito, $ 25.000.
- **Facturas emitidas en esta fase:**
  - `QA-CF-05`: anulada y refacturada.
  - `QA-CF-08`: montacargas QAC101 + ABC122, $ 440.300, en la pestaña Montacargas.
  - El grupo `QA-CF-07`: deshecho.

## 7. Documentos

- **`contexto/decisiones.md`:** nueva `DEC-112`. Quedan marcadas «enmendado por `DEC-112`» estas viñetas:
  - de `DEC-109`: unir cobros (D1 a D8) y el grupo de contado (D9 y D10);
  - de `DEC-110`: los modales de Facturación (D8 y D9);
  - de `DEC-111`: los filtros en la columna (D5 a D7) y los requisitos de «Facturar» (D2 y D3).
- **`contexto/patrones-de-interfaz.md`, PI-32:**
  - «Modales con lateral y pie propio» (el nuevo «Facturar»);
  - los requisitos: `AppRequirementList` queda en «Nueva salida», y en «Facturar» los requisitos pasan al estado del pie;
  - el patrón nuevo «Modal de consolidación»;
  - la fuente, en la columna de origen.
- **`contexto/estado.md`:** el hito del 2026-12-11, y el pendiente 16 con `DEC-112`.
- **`qa/resultados/defectos/`:** las fichas `DEF-F11-041` y `DEF-F11-042` y sus filas en `INDICE.md`.
- §4 y §8 del plan y `planes/README.md` los registra la sesión orquestadora.

## 8. Lo que le queda por probar al usuario

- **Su QA en local** sobre los datos de §6. El API (5281) y el frontend (3000) quedan corriendo en el HEAD de la rama.
  - Almacenamiento: el período 2 con el montacargas ABC122.
  - Otros servicios: a crédito y de contado.
  - El cierre del modal al facturar.
- **La tasa pendiente** (QA-CF-04 y QA-CF-10), si tiene un depósito en dólares sin tasa.
- **Las observaciones de §4.** La 2 ya la decidió el usuario («Empezar vacío», FE `54eddbe`).
- **La fusión en `develop` y el despliegue,** con su aprobación. La rama trae `DEC-109` a `DEC-112`.

## Apéndice — «Observaciones» vacío (2026-12-11)

El usuario decidió la observación 2: «Empezar vacío».
- **FE `54eddbe`:** `InvoiceIssueForm.vue` ya no precarga las observaciones del borrador, ni al abrir ni cuando llega el detalle. El campo empieza vacío y plegado en los modos `single` y `consolidation`, y sin texto se envía `null`.
- **Specs:** en `invoice-issue-dialog.spec.ts`, la prueba de la precarga pasa a «con observaciones en el borrador, el campo sale plegado y vacío, y se envía `notes: null`». En `invoice-issue-merge.spec.ts` se agrega la misma prueba para el modo `consolidation`.
- **Pruebas:**
  - las specs tocadas, `invoice-consolidation`, `invoice-issue-consolidate-notice` y `test/unit/guards/`: 110 de 110 en 13 archivos;
  - `yarn test`: **1788 de 1788** en 265 archivos, exit 0 (antes 1787);
  - `yarn typecheck`: 0;
  - el lint de los 3 archivos tocados, sin errores ni avisos.
- **Navegador** (3000 contra 5281, sin facturar): QA-CF-09 pasa en «+ Agregar observaciones» (§2). Evidencias: `qa-cf-09-observaciones-plegadas-vacias.jpg`, `qa-cf-09-observaciones-abiertas-vacias.jpg` y `qa-cf-09-observaciones-plegadas-consolidacion.jpg`.
