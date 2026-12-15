# Informe de la fase I — «¿Cómo se calculó?» en las líneas de almacenamiento (compuertas, QA en el navegador y documentos)

> **Fecha de corte:** 2026-12-15. **Plan:** `planes/sprint-11/plan-cerrado-detalle-calculo-almacenamiento-2026-12-15.md` (fase I). **Decisión:** `DEC-117`.
> **Código probado:** rama `ac/detalle-calculo-almacenamiento`, publicada en los dos repos.
> - **BE `cdd8a948`:** BE-1, sobre `develop` `37e120ee`, con la migración `20261215164417_AddInvoiceItemCalculationDetail`.
> - **FE `c8746a6`:** FE-1 (`6a45045`) y la corrección de `DEF-F11-043` de esta fase, sobre `develop` `c608380`.
>
> Referencia «antes»: las cifras de §1 del informe `informe-qa-consolidacion-manual-2026-12-12.md` (BE `ee4dcf42`, FE `17bf848`), que son las de `develop` salvo lo indicado en §1.
> **Ambiente:** local, con la base `wmsdb` (Docker, puerto 5433). El API está en `http://localhost:5281` (`Wms.Api`, levantado al empezar esta fase sobre el HEAD de BE; antes no había nada en 5281); el frontend, en `http://localhost:3000` (dev server con HMR, en el HEAD de FE; antes no había nada en 3000). Navegador a 1440 × 900.
> **Migración:** `AddInvoiceItemCalculationDetail` aplicada con `dotnet ef database update` **solo en `wmsdb`**. No se tocaron `wms_capacitacion` ni staging. **El despliegue a staging lleva esta migración** (§7).
> **Usuario:** `admin` (Administrador local), de los de prueba por rol de `Frontend/wms/README.md`. Sin contraseñas en este documento.
> **Datos:** preparados solo con la app o con el API; ningún SQL a mano. La báscula QRI120 y el montacargas QRI223 no se facturaron (QRI120 solo se abrió en «Facturar» y se cerró sin guardar).
> **Evidencias:** `planes/sprint-11/evidencias-detalle-calculo-almacenamiento/`.
> **Sin fusionar en `develop` ni desplegar:** esperan la aprobación del usuario.

## 0. Contrato y migración

- **El contrato coincide.** `InvoiceLineCalculationDto` e `InputsDto` (`BA/Billing/Queries/GetInvoiceIssueDraft/InvoiceIssueDraftDto.cs`) y el esquema Zod `lineCalculationSchema` (`FB/contracts/invoice-issue.ts`) coinciden campo por campo: `tariffDate`, `periodStart`, `periodEnd` y `explanation` nulos; las fechas en `aaaa-mm-dd`; `basis` y `source` en el texto de sus enums (`BillingBasis` y `BillingSource`); `parameters`, `products` y `fallbackReasons` siempre listas; `vehicleCount` y `cargoUnitsByType` nulos o con valor. Las respuestas reales del API pasaron el esquema en el navegador.
- **La migración** se aplicó a `wmsdb` (`localhost:5433`). `dotnet ef migrations list` ya no la muestra «(Pending)» y `has-pending-model-changes` sale limpio.

## 1. Compuertas (suite completa)

| Compuerta | Antes (BE `ee4dcf42`, FE `17bf848`) | Después (BE `cdd8a948`, FE `c8746a6`) | Resultado |
| --- | --- | --- | --- |
| `dotnet build Wms.sln` | 0 errores (70 avisos) | **0 errores** (70 avisos, los mismos) | Verde |
| `dotnet ef migrations has-pending-model-changes` | Limpio | **Limpio** | Verde |
| `dotnet test Wms.Tests` | 3878 | **3914 de 3914** | Verde |
| `dotnet test Wms.IntegrationTests` | 1303 de 1305 (2 intermitentes ajenas) | **1309 de 1309** (8 min 41 s) | Verde |
| `yarn test` | 1879 en 269 archivos (en `develop` `c608380`, 1881: ver la nota) | **1907 de 1907** en 271 archivos, exit 0 | Verde |
| `yarn typecheck` | 0 | **0** `error TS`, exit 0 | Verde |
| `yarn eslint . --ignore-pattern '.claude/**'` | 44 errores, 144 avisos | **44 errores, 144 avisos** (188 problemas, exit 1) | Sin cambio |
| `yarn build` | Exit 0 | **Exit 0** («Build complete!») | Verde |

- **Las pruebas nuevas:**
  - BE: +36 unitarias de BE-1 (`FormulaExplanation`, `StorageCalculationDetails`, `LineCalculationDetail` y la proyección) y +4 de integración (el borrador nuevo trae `calculation`, la línea anterior trae el reducido y la refacturación conserva el detalle).
  - FE: +25 de FE-1 en 2 archivos nuevos (17 unitarias y 8 de componente) y +1 de esta fase (`DEF-F11-043`, en `line-calculation.spec.ts`).
- **La diferencia de 2 en `yarn test`:** el «antes» del brief, 1879, es anterior a `55b8d30` (`DEC-116`), que tocó 3 specs de Pendientes. Entre `develop` y la rama solo cambian los 2 specs nuevos de FE-1 y dos fixtures, así que `develop` da 1906 − 25 = **1881 en 269**. Con FE-1 son 1906, y con esta fase, 1907.
- **Las 2 intermitentes de integración** del informe anterior (`idx_vehicle_plate`) no fallaron esta vez.
- **El lint** sale con exit 1 por los 44 errores previos. Los 9 archivos de FE-1 y los 2 que cambió esta fase dan 0 problemas.
- **`yarn build`** corrió al final, con el dev server de 3000 en marcha; el dev server siguió sirviendo.
- **Testcontainers** usó su propio contenedor; `wms-postgres-db` solo recibió la migración.

## 2. QA en el navegador (QA-DC-01 a 08)

**Capas y teclado:** el drawer queda encima de «Facturar» (z-index 3202 sobre 1101), mide 784 px a 1440 px y no desborda (`scrollWidth` = `clientWidth`). El botón se enfoca con el teclado; `Enter` abre el drawer; el primer `Esc` cierra solo el drawer y devuelve el foco al botón, y el segundo cierra «Facturar». Igual en el paso 2 de «Consolidar facturas».

| Caso | Resultado | Qué se vio | Evidencia |
| --- | --- | --- | --- |
| QA-DC-01 | **PASA** | 2026BA00006 (Cliente QA DC Calculo), acuerdo `PERCENTAGE_OF_VALUE`. El ⓘ va a la derecha del `Tag` «Acuerdo (nivel 1)» de la línea «Almacenamiento (mínimo aplicado)» y de la papelería. «Datos del depósito»: «US$ 450,00», «TRM 4.101» y «Valor CPI en pesos $ 1.845.450», con ARROZ EN CAJA: 400. Con 0,5 % y mínimo de $ 184.000 con IVA incluido: «1 × $ 154.621,85 = $ 154.621,85», IVA $ 29.378,15 y total $ 184.000, iguales a la línea. Con 12 % y sin mínimo: «Se cobró 12 % del valor de la mercancía.», base $ 222.930,36, IVA $ 42.356,77 y total $ 265.287,13, iguales a la línea | `qa-dc-07-facturar-boton-en-metodo-calculo.jpg`, `qa-dc-01-facturar-almacenamiento-y-papeleria.jpg`, `qa-dc-01-02-porcentaje-cpi-trm-minimo-arriba.jpg`, `qa-dc-01-porcentaje-cpi-sin-minimo.jpg` |
| QA-DC-02 | **PASA** | Con el valor CPI bajo, el `Tag` «Mínimo aplicado» y la frase «Se aplicó el mínimo a cobrar ($ 184.000 IVA incluido).». Parámetros: «Porcentaje 0,5 %», «Mínimo a cobrar $ 184.000» y «El mínimo incluye IVA: Sí» | `qa-dc-01-02-porcentaje-cpi-trm-minimo-calculo.jpg` |
| QA-DC-03 | **PASA** | El período del 12/01/2027 de 2026BA00013 (Cliente Ejemplo 1, sin tarifa), abierto al cerrar el anterior: «Valor mínimo» con el detalle completo, «Por qué el valor mínimo» con el motivo «sin convenio, tarifa base ni precio base», sin «Parámetros de la tarifa». Se vio en el paso 2 de «Consolidar facturas», sin facturar | `qa-dc-03-valor-minimo-con-motivo.jpg` |
| QA-DC-04 | **PASA** (unidad de carga, no verificable en local) | Recalculando el período de 2026BA00006 con otra tarifa. **Por cantidad (`PER_UOM`, $ 150):** «Cantidad facturable 400», «Se cobró $ 150 por cada unidad (400,00).» y «400 × $ 150 = $ 60.000». **Por peso (`WEIGHT_RATE_MINIMUM`, $ 4.800 por tonelada, mínimo $ 55.000):** «Unidad de peso: Tonelada», «Prorratear por saldo: No», «Peso de la mercancía 26.001 kg» y «Se cobró $ 4.800 por tonelada sobre 26.001 kg.»; IVA $ 23.712,91 y total $ 148.517,71, iguales a la línea. **Unidad de carga:** ningún depósito local tiene unidades de carga registradas, y prepararlas por la app pide otro ingreso | `qa-dc-04-por-cantidad-per-uom.jpg`, `qa-dc-04-por-peso-con-minimo.jpg` |
| QA-DC-05 | **PASA** | La papelería (servicio complementario) tiene su propio botón y su detalle: «Precio base (nivel 3)», el parámetro «basePrice: $ 12.000», «Se cobró el precio base de $ 12.000 por cada unidad (1,00).», sin productos, distinto del cargo principal | `qa-dc-05-papeleria-su-propio-detalle.jpg` |
| QA-DC-06 | **PASA** (tras `DEF-F11-043`) | **Digitado:** con 190.000 en la línea, el drawer muestra «Total con IVA $ 184.000» y «Valor ajustado $ 190.000 — Digitado en «Facturar»: queda como ajuste al facturar.» (en «Facturar» y en el paso 2 de la consolidación). **Ya ajustada:** el borrador refacturado de un período cerrado trae la línea en $ 190.000; antes de la corrección el drawer no mostraba el ajuste; ahora, «Valor ajustado $ 190.000 — La línea ya venía ajustada.» | `qa-dc-06-ajuste-digitado-en-el-modal.jpg`, `qa-dc-06-08-refacturado-ya-venia-ajustada.jpg` |
| QA-DC-07 | **PASA** | **Reducido:** el período del 09/03/2027 de 2026BA00001 (de antes de la migración) muestra la nota `info`, la fórmula, el período, los productos (Arroz 8, Cebolla 2) y «1 × $ 50.000», sin parámetros. El reducido de valor mínimo (2026BA00013, período del 27/12/2026) igual. **Sin botón:** la báscula QRI120 (fuente «Manual»), el montacargas y la línea unida del paso 2 de la consolidación («—») | `qa-dc-07-reducido-sobre-facturar.jpg`, `qa-dc-07-reducido-valor-minimo.jpg`, `qa-dc-07-bascula-manual-sin-boton.jpg`, `qa-dc-07-08-consolidacion-paso-2-unida-sin-boton.jpg` |
| QA-DC-08 | **PASA** | **Simulador:** en Tarifas, editar la tarifa de Cliente QA DC Calculo (cancelado sin guardar) da las mismas frases e importes que el drawer, con 12 % y con 0,5 % («Mínimo aplicado»). `PreviewFormulaHandlerTests` y `StorageFormulasBillingTests` no cambiaron respecto a `develop` y pasan. **Consolidar:** el período de 2026BA00006 y el montacargas UGV869 en «Consolidar facturas» › Almacenamiento: las líneas del período conservan su botón y su detalle; salió `QA-DC-08` ($ 466.080). **Refacturar:** anulada y refacturada, el borrador conserva el detalle; como el período seguía abierto, se recalculó después del commit (la línea volvió a $ 184.000, con un detalle nuevo). Con el período ya cerrado, `QA-DC-08B` (ajustada a $ 190.000 en «Facturar»), anulada y refacturada, conserva los importes y el detalle (ver QA-DC-06). **«Facturar» factura igual:** las dos salieron sin error | `qa-dc-08-simulador-misma-frase-sin-minimo.jpg`, `qa-dc-08-simulador-misma-frase-minimo.jpg`, `qa-dc-08-consolidacion-paso-2-con-detalle.jpg` |

## 3. Defectos

- **[DEF-F11-043](../../qa/resultados/defectos/DEF-F11-043.md)** (MINOR, Verificado): en el borrador refacturado de un período cerrado, la línea trae el total ajustado, pero el drawer mostraba el calculado sin «Valor ajustado». `InvoiceItem.CloneFor` copia la línea con la sobrescritura aplicada y sin la marca (F3-10), y el FE solo miraba `isOverridden`. Corregido en FE `c8746a6`: también cuenta como ya ajustada la línea que difiere del calculado en un peso o más. Sin cambio de contrato ni de backend; repetido QA-DC-06 y QA-DC-08.

## 4. Observaciones para el usuario

No son defectos. Se anotan para que el usuario decida.

1. ~~**«basePrice»:**~~ **Resuelta en BE `08acf326`** (§8): ahora sale «Precio base». Antes: el parámetro del precio base sale con la clave en inglés, porque `BASE_PRICE` no tiene `ParameterSchema` y D7 usa la clave si no hay etiqueta. Se recomienda «Precio base», pero es una regla de texto que no está decidida.
2. ~~**La frase del valor mínimo**~~ **Resuelta en BE `08acf326`** (§8): «Se cobró el valor mínimo de {modalidad}: $ X IVA incluido|más IVA. Motivo: …». Antes: («Se cobró el valor mínimo de … ($0,00 más IVA) porque sin convenio, tarifa base ni precio base.») se lee forzada en español, y `$0,00` no tiene el formato de la app (`$ 0`). Sale de la plantilla de D4, con el motivo de D5 y el texto de `StorageMinimumCharge.AmountText`. Cambiarla es una decisión de texto.
3. **Importes con un solo decimal** («$ 124.804,8») en la tabla de «Facturar» y en el drawer: es el formato previo de esos montos.
4. **El drawer trae el botón «Ver el detalle en pantalla completa»** de `AppDetailDrawer`. No estaba en el plan; lo da el componente.
5. **Refacturar un período abierto recalcula la línea** después del commit (`ReissueInvoiceCommandHandler`), así que el ajuste de la anulada no pasa al borrador nuevo; en un período cerrado sí pasa, sin la marca. Así era antes de este plan; el detalle sigue a cada caso.
6. **Después de facturar, la consola muestra un 400** de `GET billing/invoices/{id}/issue-draft` («Solo se facturan borradores o facturas de contado sin N.º SIIGO.»): es la nueva lectura del borrador ya facturado (ya anotado en el informe de la consolidación manual, observación 11). No se ve en pantalla.
7. **Al cerrar el período de 2026BA00002** salió `FIXED` por acuerdo ($ 50.000) y no valor mínimo: por eso el caso de valor mínimo se tomó de 2026BA00013.
8. **El período de $ 0 se puede marcar en la consolidación** y **«Retenciones de el cliente»** en el árbol de accesibilidad: previos, ya anotados en el informe anterior.

## 5. Datos de prueba que quedan en `wmsdb`

Todo se creó con la app o con el API:

- **El cliente:** «Cliente QA DC Calculo» (NIT 900117001, roles Cliente e Importador), con `POST Stakeholder/quick`; su configuración de facturación (quincenal, 30 días) y una tarifa de ALMACENAMIENTO `PERCENTAGE_OF_VALUE` (0,5 %, mínimo $ 184.000 con IVA incluido, con papelería, desde el 01/11/2026).
- **El depósito 2026BA00006** (antes un borrador sin cliente; USD 450, 26.001 kg, 400 cajas de ARROZ EN CAJA, placa UGV869): datos principales (cliente e importador QA DC, agencia «Agencia QA I05», manifiesto «DIAN-QA-DC-01», tipo de mercancía Granos), amparados y confirmado. Su período del 24/11/2026 al 09/12/2026 se recalculó varias veces cambiando la tarifa y el valor CPI (`PUT foreign-trade/warehouse-storages/{id}/main-data`), y después se cerró.
- **Un montacargas** de UGV869 para 2026BA00006, con «Requiere factura» ($ 220.000 + IVA = $ 261.800, observación «QA-DC fase I M1»).
- **Cierres de período** (`POST billing/storage-periods/close`) de 2026BA00002, 2026BA00013 y 2026BA00006, que abren el período siguiente con su borrador.
- **Facturas de esta fase, las dos anuladas:** `QA-DC-08` (consolidada: el período de 2026BA00006 y el montacargas UGV869, $ 466.080) y `QA-DC-08B` (el borrador refacturado de la anterior, con la línea de almacenamiento ajustada a $ 190.000).

**Para la QA del usuario, sin facturar:**

- **Completo con «Mínimo aplicado»:** 2026BA00006, período del 10/12/2026 al 25/12/2026, una sola línea de almacenamiento de $ 184.000 con el detalle completo (la papelería va solo en el primer período).
- **Ya ajustada:** 2026BA00006, el borrador refacturado de `QA-DC-08B` (período del 24/11/2026 al 09/12/2026, cerrado): la línea de almacenamiento en $ 190.000 con «La línea ya venía ajustada.», la papelería con su detalle y el montacargas UGV869 unido. Es el que abre «Facturar» del depósito (el más antiguo).
- **Valor mínimo completo:** 2026BA00013 (Cliente Ejemplo 1). Tiene tres borradores de valor mínimo de $ 0 (§8):
  - el del período del 28/01/2027 al 12/02/2027, con la frase nueva;
  - el del 12/01/2027 al 27/01/2027, con la frase anterior;
  - el del 27/12/2026, reducido.

  «Facturar» del depósito abre primero el más antiguo, el del 27/12/2026 («1 de 3»).
- **Reducidos:** 2026BA00001 (período del 09/03/2027, `FIXED`) y 2026BA00015 (período del 29/12/2026); también el borrador del 27/12/2026 de 2026BA00013.
- **QRI120 y QRI223,** sin facturar.

## 6. Documentos

- **`contexto/decisiones.md`:** nueva `DEC-117` (D1 a D10, P1, los desvíos aceptados de §10 y la precisión de la fase I). No enmienda ninguna decisión anterior.
- **`contexto/patrones-de-interfaz.md`, PI-32, «Modales con lateral y pie propio»:** el ⓘ de «Método cálculo», el drawer «¿Cómo se calculó?» con sus secciones, el detalle reducido y `Esc` sobre el modal; la fuente, en la columna de origen.
- **`contexto/estado.md`:** el hito del 2026-12-15 y el pendiente 17 (la fusión y el despliegue con migración).
- **`qa/resultados/defectos/`:** `DEF-F11-043.md` y su fila en `INDICE.md`.
- La sesión orquestadora registra §5 y §10 del plan y `planes/README.md`.

## 7. Lo que le queda por probar al usuario

- **Su QA en local,** sobre los datos de §5. El API (5281) y el frontend (3000) quedan corriendo en el HEAD de la rama.
  - El ⓘ y el drawer en «Facturar» de 2026BA00006: el borrador ya ajustado y, después de facturarlo, el período siguiente con «Mínimo aplicado».
  - El valor mínimo de 2026BA00013 y los reducidos de 2026BA00001 y 2026BA00015.
  - `Esc` con el drawer abierto sobre «Facturar» y sobre el paso 2 de «Consolidar facturas».
  - Su caso con QRI120 y QRI223, que no llevan botón.
- **Las observaciones de §4.** La 1 y la 2 quedaron resueltas con el ajuste de textos (§8).
- **La fusión en `develop` y el despliegue,** con su aprobación. **El despliegue a staging lleva la migración `AddInvoiceItemCalculationDetail`** (una columna `jsonb` nula en `invoice_items`): hay que correr `migrate` y tomar el respaldo previo. En staging, las líneas que ya existen mostrarán el detalle reducido, y las nuevas, el completo.

## 8. Ajuste de textos (BE `08acf326`)

**El cambio.** El usuario aprobó los dos textos de las observaciones 1 y 2 de §4. Los aplicó la sesión orquestadora en BE `08acf326`, sobre `cdd8a948`, en la misma rama:
- el parámetro `basePrice` se lee «Precio base»;
- la frase del valor mínimo pasa a ser «Se cobró el valor mínimo de {modalidad}: $ X IVA incluido|más IVA. Motivo: …» («Motivos: a; b» si hay varios);
- sin mínimo activo: «Se cobró en $ 0. Motivo: …»;
- el servicio complementario de respaldo sin mínimo: «Se cobró en $ 0: {servicio} no tiene valor mínimo activo para {modalidad}. Motivo: …».

**El ambiente.** El API de 5281 se reinició en `08acf326` (PID 30068). El frontend de 3000 sigue en FE `c8746a6` (PID 30052): la app lo había detenido junto con el API al terminar la fase I, y se volvió a arrancar sin cambios de código.

**Lo verificado en local**, con el navegador a 1440 × 900 y sin facturar nada:
- **«Precio base».** La papelería de 2026BA00006, en el borrador refacturado del 24/11/2026, muestra el parámetro «Precio base · $ 12.000» en el drawer y en el API. La etiqueta se arma al leer el detalle (D7), así que no hizo falta recalcular. Evidencia: `ajuste-textos-precio-base.jpg`.
- **La frase del valor mínimo.**
  - El borrador del 12/01/2027 de 2026BA00013 guardaba la frase anterior, y no había un recálculo limpio de ese período abierto: corregir los datos principales dejaría manual su valor CPI calculado, y reclasificarlo solo recalcula si cambian el cliente o el tipo de mercancía. Por eso se cerró el período, como en la fase I (`POST billing/storage-periods/close`, solo en `wmsdb`).
  - El cierre abrió el período del 28/01/2027 al 12/02/2027 (borrador `e05e0d7b`). Su drawer, visto en el paso 2 de «Consolidar facturas» junto con un montacargas XAI1204 y cerrado sin facturar, dice «Se cobró el valor mínimo de Importación: $ 0 más IVA. Motivo: sin convenio, tarifa base ni precio base.», con «$ 0» en el formato de la app, y lleva «Por qué el valor mínimo». Evidencia: `ajuste-textos-valor-minimo-frase-nueva.jpg`.
  - El mínimo de Importación está configurado en $ 0, así que sale la frase del mínimo («$ 0 más IVA») y no la de «sin mínimo activo». Las otras dos frases nuevas no se pudieron preparar en local: no hay un depósito sin mínimo activo para su modalidad ni un servicio complementario de respaldo sin mínimo. Las cubren las pruebas de BE.

**El borrador del 12/01/2027 conserva la frase anterior a propósito.** El detalle es una foto del cálculo (D1) y no se recalcula para cambiarle un texto (P1). Ahora está cerrado, con «…($0,00 más IVA) porque sin convenio, tarifa base ni precio base.». En staging pasará lo mismo: las líneas calculadas antes del despliegue de `08acf326` conservan su frase.

**Qué abre primero «Facturar».** «Facturar» de 2026BA00013 abre el borrador más antiguo, el del 27/12/2026 al 11/01/2027 («1 de 3»), que es reducido. Le siguen el del 12/01/2027, con la frase anterior, y el del 28/01/2027, con la nueva. Para ver la frase nueva sin facturar los anteriores, se puede usar el paso 2 de «Consolidar facturas».

**Una observación nueva, que no es de este ajuste.** El «Detalle» de la factura (la advertencia del valor mínimo del borrador) sigue diciendo «… no existe un precio configurado ni acuerdo vigente para … mínimo de Importación ($0,00 más IVA) …». Sale de `StorageMinimumCharge.AmountText` (`StorageBillingService.cs:299` y `:440`), que el ajuste no tocó. Si el usuario quiere el mismo formato «$ 0», es otro cambio de texto.

