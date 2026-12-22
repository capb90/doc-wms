# Informe de la fase I — f08 La factura (integración y QA en el navegador)

> **Fecha de corte:** 2026-12-22. **Plan:** `planes/sprint-12/f08-detalle-factura/plan-cerrado-s12-f08-detalle-factura-2026-12-21.md` (fase I). **Decisión:** `DEC-126`.
> **Código probado:** rama `s12/f08-detalle-factura` de los dos repos.
> - BE: `04a2b38e` (fase I, solo el CHANGELOG), sobre `fde620ca`.
> - FE: `08a2fc63` (fase I), sobre `fbdfd490`.
> - La rama ya contenía `develop` (BE `4aa4e3a3`, FE `ada69b6d`): no hubo nada que fusionar.
>
> **Ambiente:** local, según `procesos/verificacion-local.md`. Nunca staging.
> - Base `wmsdb` (Docker, puerto 5433), con `20261222045520_AddManualInvoiceLines` aplicada. La fase I no agrega migraciones.
> - API en `http://localhost:5281` y frontend `yarn dev` en `http://localhost:3000`, los dos arrancados por esta sesión.
> - Navegador de la app de escritorio, a escritorio y a 375 × 812, en claro y en oscuro.
>
> **Usuarios:** los de prueba por rol de `Frontend/wms/README.md`: `facturacion`, `c_exterior` y `bascula` en pantalla; los demás, para sembrar por API. Sin contraseñas en este documento.
> **Datos:** inventados (§7). **Evidencias:** `planes/sprint-12/f08-detalle-factura/evidencias/` (prefijo `qa12-f08-NNN-`).
> **Estado:** los 41 casos en PASA, dos con observación (036 y 041). **Fusionada en `develop`** el 2026-12-22 (BE `14f65da1`, FE `50b169c0`; §9), sin la QA previa del usuario. Sin etiqueta y sin despliegue.
>
> **f08 se fusiona sin la QA previa del usuario, por instrucción suya.** La dio el 2026-12-21 en la sesión que orquesta: «necesito dejar el computador encendido esta noche y que los agentes avancen solos esta mientras duermo, el plan esta escrito y las desiciones estan tomadas, solo quiero que se detengan en caso que haya una decisión a nivel de negocio […] las fases se ejecutan en secuencia, ahorita esta la fase f07 cuando termine y se fusione a develop sigue f08 y posterior f09». El usuario hace su QA después, sobre `develop` (§8).

## 1. Compuertas

Suites completas de los dos repos, corridas después del último cambio de código. «Antes» es el cierre de BE-3 y FE-2.

| Compuerta | Antes | Después (rama) | Resultado |
| --- | --- | --- | --- |
| `dotnet build Wms.sln` | 0 errores, 255 avisos | **0 errores, 255 avisos** | Verde |
| `has-pending-model-changes` | limpio | **limpio** | Verde |
| `Wms.Tests`, completa | 4.526 / 4.526 | **4.526 / 4.526** | Verde |
| `Wms.IntegrationTests`, completa | 1.630 / 1.630 | **1.630 / 1.630** | Verde |
| `yarn test`, completa | 318 archivos / 2.379 | **317 archivos / 2.382** | Verde |
| `yarn typecheck` | 0 | **0** | Verde |
| `yarn lint`, completo | 394 errores y 559 avisos, anteriores a f08 | **394 errores y 555 avisos** | Sin nuevos |
| `eslint` de lo tocado por f08 | 0 | **0** (75 archivos) | Verde |
| `yarn build` | código 0 | **código 0** | Verde |

- **Frontend, 2.379 → 2.382 pruebas:** se fueron 5 con los componentes borrados (3 de `ChangePaymentModeDialog.spec.ts` y 2 de `PaymentModeSelector.spec.ts`) y entraron 8 (4 en `invoice-manual-lines.spec.ts` y 4 en `manual-line-mutations.spec.ts`, nuevo). Por eso hay un archivo menos. La prueba de salidas que cambiaba el modo de pago perdió solo esa parte.
- Los 4 avisos menos de `yarn lint` acompañan a los archivos borrados y editados.
- Las suites se corrieron después de las 02:00: entre las 00:00 y las 00:30 fallan 10 pruebas de integración por el reloj, también en `develop` (registro de BE-1, plan §14).

**Migración en una base nueva** (PostgreSQL 18 desechable, ya eliminado): las 61 migraciones aplican y queda «Otros servicios», 19 %, activo. Al bajar a `AddGuideChargePerDeposit` el servicio desaparece, y al volver a subir reaparece.

## 2. Lo que hizo la fase I

**Servicios conectados (FE).** Agregar y quitar una línea, en «Facturar» y en el paso 2 de «Consolidar facturas» (sobre el cobro base), y el PDF del grupo. Las dos mutaciones invalidan los datos de Facturación. Lo digitado y las marcas se conservan. Facturación anual usa el tipo definitivo del servicio. Ocho pruebas nuevas.

**Código borrado,** después de comprobar con grep que nadie más lo usaba:

- `app/shared/http/pending-integration.ts`;
- `ChangePaymentModeDialog.vue`, `PaymentModeSelector.vue` y `types/payment-mode.ts`, con las dos pruebas de los componentes;
- `invoice-page/InvoiceDataSection.vue`;
- `changePaymentMode`, `useChangeGuidePaymentModeMutation`, `guidePaymentModeSchema`, `GuidePaymentMode`, su simulación y su prueba.

Se conservan `GuidePaymentModeChanged` (D41) y el modo de pago del montacargas.

**CHANGELOG.** Las líneas de f08 están en `[Unreleased]` de los dos repos, en la rama.

**No se encontraron defectos de f08.** El código del backend no cambió en esta fase.

## 3. Para el despliegue

- **Los dos repos salen juntos:** los esquemas del frontend exigen los campos nuevos del API, y el API ya no tiene la ruta de «Cambiar modo de pago».
- **Lleva la migración** `AddManualInvoiceLines`. Falla antes de arrancar si la base ya tiene un servicio con el código `OTROS_SERVICIOS` (R3 del plan).

## 4. QA en el navegador (QA12-F08-001 a 041)

Con el API real, a escritorio salvo donde se dice. Se abrieron los PDF y los Excel y se leyó su contenido.

| Caso | Resultado | Qué se vio | Evidencia |
| --- | --- | --- | --- |
| 001 | **PASA** | QAF08-014: «IMPORTADOR: Importadora Andina QA F08» bajo «FACTURAR A:», en el PDF y en la franja | — (PDF) |
| 002 | **PASA** | QAF08-002: «EXPORTADOR: Exportadora Sur QA F08» | — (PDF) |
| 003 | **PASA** | QAF08-003, tres depósitos: «Comercial Frontera QA F08, Importadora Andina QA F08» en el PDF y en la celda | `003-*` |
| 004 | **PASA** | QAF08-018: dos líneas en el PDF y los dos rótulos en la celda | `004-*` |
| 005 | **PASA** | QAF08-005, báscula: el PDF no lleva la línea y la celda dice «—» | — (PDF y pantalla) |
| 006 | **PASA** | Guía 2026S00038, un cobro por depósito: cada PDF nombra solo a su importador | — (PDF) |
| 007 | **PASA** | Grupo QAF08-GL, 26 cobros, desde su fila en «Consolidadas»: `factura-QAF08-GL.pdf`, dos páginas, con todas las líneas y el total | `007-*` |
| 008 | **PASA** | Grupo QAF08-G3: el mismo PDF desde el detalle de dos de sus tres facturas | — (PDF) |
| 009 | **PASA** | QAF08-GB, anulado con sus facturas: «Estado: Anulada» y todas las líneas | — (PDF) |
| 010 | **PASA** | 2026T00116, contado suelta: el PDF de siempre, con su pago | — (PDF) |
| 011 | **PASA** | 2 × $ 50.000 al 19 %: suma $ 119.000, con «Agregada a mano» y el servicio | `013-*`, `014-*` |
| 012 | **PASA** | Al cerrar y volver a abrir, la línea sigue; «Pendiente» subió $ 119.000 | — (pantalla) |
| 013 | **PASA** | Solo los servicios de la factura y «Otros servicios»; el IVA toma el del servicio y se edita | `013-*` |
| 014 | **PASA** | Número, detalle y valor ajustado se conservan al agregar y al quitar | `014-*` |
| 015 | **PASA** | Solo la línea a mano tiene «Quitar», y el total baja | — (pantalla) |
| 016 | **PASA** | El total no se edita; por API, 400 con el mensaje | — (pantalla y API) |
| 017 | **PASA** | «Facturar» de contado sin «Agregar línea»; por API, 400 en la suelta y en el grupo | `017-*` |
| 018 | **PASA** | QAF08-018 trae la línea agregada en el paso 2 | `018-*` |
| 019 | **PASA** | La línea queda en el cobro base; la del incluido no tiene «Quitar» | `018-*` |
| 020 | **PASA** | QAF08-020 sale solo en Montacargas | `020-*` |
| 021 | **PASA** | Cobros por servicio: $ 238.000, sin los $ 47.600 de la línea a mano, en pantalla, PDF y Excel | — (archivos) |
| 022 | **PASA** | «Otros servicios», 19 %, en Tarifas de servicios. No sale en «Agregar tarifa» (el plan lo llama «Nueva tarifa») ni en la plantilla | — (pantalla y Excel) |
| 023 | **PASA** | «Agregada a mano» y «Valor fijado» en el detalle y en «Facturar». «¿Cómo se calculó?» es solo de las líneas con cálculo: la línea a mano no lo ofrece | `020-*`, `023-*` |
| 024 | **PASA** | QAF08-024 anulada conserva la línea; Pendientes no la recibe | — (pantalla) |
| 025 | **PASA** | El borrador nuevo sale sin ella y se numera desde 1 | — (pantalla y API) |
| 026 | **PASA** | Al anular QAF08-018, 2026BA00090 y 2026EXP00026 vuelven separados, con $ 83.300 y $ 95.200, sin líneas a mano | — (API) |
| 027 | **PASA** | Con una tarifa nueva, 2026BA00094 se recalculó y la línea a mano sigue al final | `027-*` |
| 028 | **PASA** | Tiquete 2026T00115: Báscula y Trazabilidad dicen $ 26.250; la factura, $ 61.950 | `028-*` (Trazabilidad, por API) |
| 029 | **PASA** | Las retenciones subieron con la base nueva | `014-*` |
| 030 | **PASA** | «Otros servicios»: 4 facturas y $ 357.000, en pantalla, PDF y Excel. Sin filtro, un renglón más con el mismo número y la factura contada una vez | `030-*` |
| 031 | **PASA** | Facturación por CPI de QAF08-031: $ 130.900, sin la línea a mano | — (pantalla y Excel) |
| 032 | **PASA** | Franja arriba, contenido a la izquierda y resumen fijo al desplazar | `032-034-*` |
| 033 | **PASA** | «Historial», 6 y plegado; abre y cierra con clic, Enter y Espacio | `033-*` |
| 034 | **PASA** | Seis celdas, sin avatar, con documento en Cliente y «Facturar a» | `032-034-*` |
| 035 | **PASA** | A 375 px, resumen al pie de las líneas e historial al final. Las tablas se desplazan; la página, no | `035-*` |
| 036 | **PASA, con observación** | Fecha y Vencimiento «—» y el pago a la vista. Ese pago **no** se puede anular (O-1) | `036-*` |
| 037 | **PASA** | El mismo verde en mercancía, grupo, retenciones y pagos, en claro y en oscuro | `003-*`, `037-*` |
| 038 | **PASA** | Anulada: tres montos y resumen sin saldo. Con alerta abierta, la franja sigue | `038-*`, `003-*` |
| 039 | **PASA** | Sin «Cambiar modo de pago», a crédito y de contado, en Salidas y en la etapa «Salidas»; lo demás sigue | `039-*` |
| 040 | **PASA** | 2026SM00050: anulada la guía a crédito 2026S00035, la nueva 2026S00040 salió de contado y pagada | — (pantalla y API) |
| 041 | **PASA, con observación** | «Forma de pago de la guía» se lee en el historial. Es informativa y no ofrece «Marcar como revisada», igual que en `develop`; su cierre al facturar lo cubre la prueba de integración de BE-3 | — (pantalla) |

En alguna captura un aviso sale a medio desvanecer: es la animación, detenida al capturar.

**Lo que ninguna fase había visto contra el API real:**

- **Tasa pendiente** (2026BA00095): «Facturar» esconde «Agregar línea» y enlaza a Tasas de cambio (`extra-tasa-pendiente`).
- **Tema oscuro, con el botón de la app:** detalle, «Facturar», «Agregar línea», «Consolidar facturas» y Facturación anual, legibles.
- **«Total mercancía» en Pendientes:** no sale en el uso normal, porque sus paneles no muestran una factura de varios depósitos. Se vio en el detalle.
- **CE › Salidas a 375 px y «Consolidar facturas» a 375 px:** sin desborde de la página.
- **PDF de un grupo con un montacargas** (QAF08-GM): correcto. Hubo que armarlo con una escritura en la base (§7), porque un montacargas de contado nace como «no lleva número» y no entra a un grupo.
- **Dos clics seguidos en «Agregar»:** una sola línea.
- **Valor enorme, grupo anulado sin facturas y refacturación:** O-2, O-3 y O-4.

## 5. Lista de revisión de `patrones-de-interfaz.md` §3, con datos reales

El resultado es el mismo que dejaron FE-1 y FE-2. Los puntos que no están no aplican o no cambian.

| Pantalla | Cumple | Excepción aprobada |
| --- | --- | --- |
| Detalle de la factura | 3 a 8, 13, 17, 22 a 24 | 11: página propia; 25: las tablas se desplazan de lado (D35) |
| «Facturar», «Agregar línea» y «Consolidar facturas» | 7, 8, 10, 14 a 18, 22 a 24 | 17 bis: el IVA toma el del servicio (D38) |
| Facturación anual | 8, 17, 22 a 24 | — |
| CE › Salidas y etapa «Salidas» | 7 a 9, 22 a 24 | — |

## 6. Observaciones

Ninguna impide fusionar.

**De f08, para que el usuario las conozca:**

- **O-1. El pago único de una factura de grupo no se anula desde el detalle (036).** El plan dice «se anula ahí». La app lo impide con «No se puede anular el único pago de una factura de contado que ya tiene N.º SIIGO.», una regla anterior a f08 (`DEC-080`). Se dejó la regla.
- **O-2. Un valor enorme en una línea no se guarda y el mensaje no explica por qué.** Con 999.999,99 × $ 9.999.999.999 la base rechaza el total; el modal conserva lo digitado. En local sale un texto técnico en inglés. Según el código, fuera de desarrollo dice «No se pudo guardar el cambio. Verifique los datos e intente de nuevo.»; no se probó. Un tope por línea sería una regla nueva (`extra-valor-enorme`).
- **O-3. El PDF de un grupo anulado sin facturas sale sin líneas y en $ 0,00.** Solo pasa si se pide por API: ese grupo no está en ninguna lista y la pantalla no ofrece «Descargar PDF».
- **O-4. Una factura anulada y ya refacturada no nombra importador.** La celda dice «—», Servicio dice «Sin datos de la operación.» y su PDF no lleva la línea, porque la operación pasó a la factura nueva. La nueva sí lo nombra.

**Anteriores a f08; no se tocaron:**

- **O-5.** En Pendientes a 375 px, el recuadro «Pendiente por facturar» recorta la línea del período (O-2 del informe de f07).
- **O-6.** Un grupo de un solo servicio sale en la pestaña de ese servicio y no en «Consolidadas».

## 7. Ambiente y datos que deja la fase

- Los servidores que arrancó esta sesión quedan detenidos, y los camiones de prueba, con salida.
- En `wmsdb` quedan, todos inventados:
  - terceros «QA F08»: Cliente Uno, Dos y Retenciones, Importadora Andina, Comercial Frontera, Exportadora Sur y Agencia;
  - depósitos 2026BA00086 a 2026BA00095 (88 y 89 anulados), 2026EXP00026 y 2026EXP00027;
  - salidas 2026SM00050 a 54, guías 2026S00035 a 40 y tiquetes desde 2026T00114, con placas `QAF8xx` y `QAG1xx`;
  - facturas QAF08-002, 003, 005, 006A, 006B, 014, 018 (anulada), 020, 024 (anulada) y 031, y los grupos QAF08-G3, GL, GM, GA y GB (los dos últimos, anulados).
- **Una escritura por SQL:** `fiscal_number_not_applicable = false` en la factura de contado de un montacargas, para armar el grupo QAF08-GM. Todo lo demás se creó por la app o por su API.

## 8. QA local del usuario, sobre `develop`

Con `wmsdb`, los dos repos en `develop` y los usuarios de prueba por rol. Salvo donde se dice, como `facturacion`.

1. **Detalle de la factura (032 a 038).** Facturas › Almacenamiento, abra QAF08-014: franja de datos, resumen fijo al bajar, totales en verde e «Historial» plegado. Repita en oscuro y en el celular. En Archivadas, abra QAF08-018, anulada.
2. **Agregar y quitar una línea (011 a 016).** Pendientes, 2026BA00094 › «Facturar» › «Agregar línea». Cierre sin facturar y vuelva a abrir: la línea sigue. Quítela.
3. **Línea en «Consolidar facturas» (018, 019).** Una dos cobros de almacenamiento del mismo cliente y agregue una línea en el paso 2.
4. **Contado sin líneas (017).** Pendientes › Báscula, 2026T00116 › «Facturar»: no sale «Agregar línea».
5. **PDF con importador (001 a 005).** Descargue QAF08-003, con dos importadores, y QAF08-005, de báscula y sin la línea.
6. **PDF del grupo (007, 008).** Archivadas › Consolidadas, QAF08-GL › «Descargar PDF». Después, el de una factura de QAF08-G3 desde su detalle.
7. **Anular y refacturar (024, 025).** Anule una factura de almacenamiento con línea a mano y refactúrela: el borrador nuevo sale sin ella.
8. **Facturación anual (030).** Reportes › Facturación › Facturación anual, 2026, con «Otros servicios»; también PDF y Excel.
9. **Guía sin «Cambiar modo de pago» (039, 040), como `c_exterior`.** Comercio Exterior › Salidas › Confirmada: el menú de 2026SM00054 no lo trae. «Anular guía» y confirme de nuevo, de contado.

## 9. Cierre

**Fusionada en `develop` el 2026-12-22,** con `--no-ff` y push, sin la QA previa del usuario (encabezado):

| Repo | Fusión | Rama |
| --- | --- | --- |
| Backend | `14f65da1` | `04a2b38e` |
| Frontend | `50b169c0` | `08a2fc63` |

- **Antes de fusionar,** la sesión que orquesta f08 repitió las suites completas sobre la rama: `Wms.Tests` 4.526, `Wms.IntegrationTests` 1.630, `yarn test` 2.382 y `yarn typecheck` en 0.
- **`develop` después de fusionar:** el árbol de cada repo es idéntico al de la rama probada, porque `develop` no traía nada nuevo. Por eso no se repitieron las suites ni la QA.
- **Documentos:** los textos de §15 del plan quedaron aplicados en `contexto/decisiones.md` (`DEC-128`) y en `contexto/contexto-negocio-wms-para-ia.md`. El prompt de la I quedó marcado «Ejecutado».

**Pendiente:** la QA del usuario (§8), sobre `develop`. La rama `s12/f08-detalle-factura` se conserva en los dos repos. Sin etiqueta ni despliegue: los hace el cierre del L3.
