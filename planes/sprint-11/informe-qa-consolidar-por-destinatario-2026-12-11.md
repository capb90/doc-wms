# Informe de la fase I — «Consolidar facturas» por destinatario (compuertas, QA en el navegador y documentos)

> **Fecha de corte:** 2026-12-11. **Plan:** `planes/sprint-11/plan-cerrado-consolidar-por-destinatario-2026-12-11.md` (fase I). **Decisión:** `DEC-114`.
> **Código probado:** rama `ac/ajustes-demo-facturacion`, publicada en los dos repos. La fase I no cambió código.
> - **BE `64079335`:** BE-1, sobre `0ca6f3a9`.
> - **FE `0f13b50`:** FE-1, sobre `1de777c`.
>
> Referencia «antes»: la columna «Después» de `informe-qa-ajustes-qa-consolidar-facturas-2026-12-11.md` (BE `0ca6f3a9`, FE `1de777c`).
> **Ambiente:** local, con la base `wmsdb` (Docker, puerto 5433). El API está en `http://localhost:5281` (`Wms.Api`, reiniciado al empezar esta fase sobre el HEAD de BE: el proceso anterior corría con un binario previo a BE-1 y no mandaba `billToIsDriver`); el frontend, en `http://localhost:3000` (dev server con HMR, en el HEAD de FE). Navegador a 1440 × 900.
> **Usuario:** `admin` (Administrador local), de los de prueba por rol de `Frontend/wms/README.md`. Sin contraseñas en este documento.
> **Datos:** preparados solo con la app o con el API; ningún SQL a mano y ninguna migración.
> **Evidencias:** `planes/sprint-11/evidencias-consolidar-por-destinatario/`.
> **Sin fusionar en `develop` ni desplegar:** esperan la aprobación del usuario.

## 1. Compuertas (suite completa)

| Compuerta | Antes (BE `0ca6f3a9`, FE `1de777c`) | Después (BE `64079335`, FE `0f13b50`) | Resultado |
| --- | --- | --- | --- |
| `dotnet build Wms.sln` | 0 errores (64 avisos en la incremental) | **0 errores** (70 avisos en la incremental: 128 líneas NU1902/NU1903 de paquetes, 10 CS8631 y 2 CS8602 de pruebas ajenas). Ninguno en los archivos que tocó BE-1 | Verde |
| `dotnet test Wms.Tests` | 3849 | **3859 de 3859** | Verde |
| `dotnet test Wms.IntegrationTests` | 1294 | **1299 de 1299** (8 min 38 s) | Verde |
| `yarn test` | 1815 en 266 archivos | **1830 de 1830** en 266 archivos, exit 0 | Verde |
| `yarn typecheck` | 0 | **0** `error TS`, exit 0 | Verde |
| `yarn eslint . --ignore-pattern '.claude/**'` | 44 errores, 144 avisos | **44 errores, 144 avisos** (188 problemas, exit 1) | Sin cambio |
| `yarn build` | Exit 0 | **Exit 0** («Build complete!») | Verde |

- **Las pruebas nuevas** son las de las fases:
  - BE: +10 unitarias (`InvoiceMergeRulesTests`, 9 nuevas, y la de la clave) y +5 de integración (`InvoiceMergeTests` y `ConsolidationChargesTests`).
  - FE: +15 en Vitest, en las specs de la consolidación, del aviso y de «Facturar».
- **El lint** sale con exit 1 por los 44 errores previos. Los 22 archivos `.ts` y `.vue` que cambió FE-1 (`1de777c..0f13b50`) dan 0 problemas.
- **`yarn build`** corrió al final, con el dev server de 3000 en marcha. El árbol quedó limpio y el dev server siguió sirviendo (200 en `/billing`).
- **`wms-postgres-db`** quedó como estaba. Testcontainers usó su propio contenedor, que se retira solo.

## 2. QA en el navegador (QA-CD-01 a 10)

| Caso | Resultado | Qué se vio | Evidencia |
| --- | --- | --- | --- |
| QA-CD-01 | **PASA** | **Sin facturar, con los datos del usuario:** en Otros servicios a crédito, «Destinatario» ofrece «Consumidor Final · Consumidor final» con «2 cobros». Al elegirlo, la tabla trae la báscula del 08/12 (QRI120) y el montacargas QRI223 de 2026BA00018, los dos marcados, «2 de 2» y $ 90.000. El paso 2 trae las dos líneas, el destinatario fijo y «Facturar $ 90.000»; se cerró sin facturar. **Facturando, con dos borradores nuevos** de «Consumidor Final» (§5): «Consumidor Final» pasa a «4 cobros»; se desmarcaron QRI120 y QRI223, y el paso 2 facturó una sola factura, `QA-CD-01` ($ 119.000, Aprobada, a nombre de Consumidor Final). QRI120 y QRI223 siguen en borrador | `qa-cd-01-02-03-credito-destinatarios-con-tipo.jpg`, `qa-cd-01-paso-1-consumidor-final-qri120-qri223.jpg`, `qa-cd-01-06-paso-2-otros-credito-fijo-sin-facturar.jpg`, `qa-cd-01-consumidor-final-4-solo-los-nuevos-marcados.jpg`, `qa-cd-01-paso-2-dos-nuevos.jpg`, `qa-cd-01-factura-qa-cd-01-facturada.jpg` |
| QA-CD-02 | **PASA** | «Cliente Cobro Ejemplo · Tercero registrado», «NIT 830000002» y «4 cobros»; «Cliente Ejemplo 1 · Tercero registrado», «NIT 820000001» y «2 cobros». El buscador encuentra por documento («820000001») y por nombre («cobro ejem»), y sin resultados dice «Ningún destinatario con ese nombre o documento.» | `qa-cd-01-02-03-credito-destinatarios-con-tipo.jpg`, `qa-cd-02-buscador-por-documento.png`, `qa-cd-02-buscador-por-nombre.png`, `qa-cd-02-buscador-sin-resultados.png` |
| QA-CD-03 | **PASA** | «Conductor Prueba QA · Conductor del vehículo», «Doc. 4040401», 2 cobros: los dos montacargas de QAC101 a nombre del conductor de su camión. «Persona QA No Conductor · Persona no registrada», «Doc. 7070701», 2 cobros: uno de ellos es del camión XAI1204, que maneja Conductor Prueba QA. Con el conductor elegido, el valor dice «Conductor Prueba QA · Conductor del vehículo» y el paso 2, «CC 4040401 · Conductor del vehículo · Paga a 30 días · Cambiar en el paso 1» | `qa-cd-01-02-03-credito-destinatarios-con-tipo.jpg`, `qa-cd-03-conductor-del-vehiculo-paso-1.jpg`, `qa-cd-03-06-conductor-paso-2-fijo.png` |
| QA-CD-04 | **PASA** | «Destinatario» trae Cliente Ejemplo 1, Conductor Prueba QA e Importadora Ejemplo 1, cada uno con su tipo, el documento y «1 depósito». **Cliente Ejemplo 1 › 2026BA00013 · PE000843 (2 cobros):** la tabla trae solo sus dos montacargas ($ 261.800 y $ 59.500); no salen los del mismo depósito a nombre de Persona QA No Conductor ni de Cliente Cobro Ejemplo. Cambiar de destinatario limpia el depósito. **Importadora Ejemplo 1 › 2026BA00001 · QA-ADF-12-DOC (2 cobros):** el período del 23/01/2027 al 06/02/2027 y el montacargas a nombre de Importadora; el montacargas del mismo depósito a nombre de Cliente Cobro Ejemplo no sale. Se facturó una sola factura, `QA-CD-04` ($ 119.000, Aprobada, a nombre de Importadora Ejemplo 1), con un período y las retenciones del acuerdo. El montacargas de Cliente Cobro Ejemplo sigue en borrador | `qa-cd-04-almacenamiento-destinatarios.jpg`, `qa-cd-04-deposito-solo-del-destinatario.jpg`, `qa-cd-04-07-almacenamiento-precarga-destinatario-deposito.jpg`, `qa-cd-04-06-10-paso-2-periodo-y-montacargas.jpg`, `qa-cd-04-10-listo-para-facturar.jpg`, `qa-cd-04-factura-qa-cd-04-facturada.jpg` |
| QA-CD-05 | **PASA** | De contado, el rótulo dice «Destinatario». Las opciones son las de antes, con su tipo: «Cliente Cobro Ejemplo · Tercero registrado» (8 cobros) y «Cliente Ejemplo 1 · Tercero registrado» (2 cobros). Con Cliente Cobro Ejemplo, la tabla trae los mismos 8 cobros, «8 de 8», $ 192.750, como en la fase I anterior. En `wmsdb` de contado solo hay terceros registrados con 2 o más: los otros tipos de contado los cubren las specs | `qa-cd-05-contado-opciones-con-tipo.png`, `qa-cd-05-contado-tabla-sin-cambio.jpg` |
| QA-CD-06 | **PASA** | **Otros servicios a crédito:** «Destinatario» de solo lectura con candado; debajo, «Consumidor final · Paga a 30 días · Cambiar en el paso 1» (sin documento, como de contado). No hay tarjetas de `AppRecipientPicker`. «Cambiar en el paso 1» vuelve al paso 1 y conserva el destinatario y lo marcado. **Almacenamiento:** «Cliente Ejemplo 1» con candado y «NIT 820000001 · Tercero registrado · Paga a 30 días · Cambiar en el paso 1»; en 2026BA00001, «Importadora Ejemplo 1» y «NIT 810000001 · Tercero registrado · Paga a 30 días» | `qa-cd-01-06-paso-2-otros-credito-fijo-sin-facturar.jpg`, `qa-cd-03-06-conductor-paso-2-fijo.png`, `qa-cd-06-almacenamiento-paso-2-fijo.jpg`, `qa-cd-04-06-10-paso-2-periodo-y-montacargas.jpg` |
| QA-CD-07 | **PASA** | **Otros servicios:** «Facturar» de la báscula QRI120 muestra sobre «Líneas» «Consumidor Final tiene 1 cobro más a crédito de otros servicios.» con «Consolidar en una factura», que abre la consolidación en Otros servicios a crédito con «Consumidor Final» y los dos cobros marcados. Se cerró sin facturar. **Almacenamiento:** «Facturar» del período de 2026BA00001 (a nombre de Importadora Ejemplo 1) muestra «El depósito 2026BA00001 tiene 1 cobro más a crédito.»: cuenta el montacargas de Importadora y no el de Cliente Cobro Ejemplo. El enlace abre Almacenamiento con «Importadora Ejemplo 1», el depósito y los 2 cobros marcados | `qa-cd-07-aviso-consumidor-final-qri120.jpg`, `qa-cd-07-enlace-precarga-destinatario-y-dos-cobros.jpg`, `qa-cd-07-aviso-almacenamiento-mismo-destinatario.jpg`, `qa-cd-04-07-almacenamiento-precarga-destinatario-deposito.jpg` |
| QA-CD-08 | **PASA** | Por el API, con cobros creados en esta fase. **C-ADF-01** del montacargas de 2026BA00002 a nombre de Cliente Cobro Ejemplo lista solo los del mismo destinatario (QAC101, el de 2026BA00001 y el de 2026BA00013, de otro cliente), y no el de Persona QA No Conductor. **C-ADF-02** con el de Persona QA No Conductor incluido: 400 «El cobro Montacargas ABC122 es de otro destinatario.». Con `recipient` = Persona QA No Conductor y un incluido de Cliente Cobro Ejemplo: 400 «El cobro Montacargas XAI1204 es de otro destinatario.» (la base es el destinatario del request). Los dos 400 no cambiaron datos. **Mismo destinatario, otro cliente:** con el montacargas de 2026BA00013 (cliente Cliente Ejemplo 1) a nombre de Cliente Cobro Ejemplo, se unió en una sola factura, `QA-CD-08` ($ 119.000, Aprobada) | `qa-cd-08-api-c-adf.txt` |
| QA-CD-09 | **PASA** | En C-CF-01, cada fila trae `billToIsDriver`. Es verdadero solo en los dos montacargas de QAC101 a nombre de Conductor Prueba QA, el conductor de su camión. Es falso para Persona QA No Conductor (con el camión de ese mismo conductor), para «Consumidor Final» y para los terceros registrados | `qa-cd-09-billtoisdriver.txt` |
| QA-CD-10 | **PASA** | Regresión de `DEC-113`: en el paso 2 de 2026BA00001, el pie dice «Falta el N.º SIIGO para poder facturar.» y, con el N.º, «Listo para facturar. Neto a recibir $ 112.684», sin «Ir al campo». La «X» quita ReteICA al instante (neto $ 113.650) y vuelve con «+ Agregar» y 0,966 (neto $ 112.684). El popover se abre junto al ✎ de la retención en la fuente y `Escape` lo cierra. La tarjeta «Resumen» trae sus tres bloques. Filtros en la columna: «Servicio» cuenta Báscula 0 y Guía 0 (deshabilitadas), Montacargas 1 y Almacenamiento 1; Montacargas deja «1 de 1» y saca «Limpiar filtros», que vuelve a «2 de 2». Sin números junto a los títulos | `qa-cd-10-filtro-servicio-en-la-columna.jpg`, `qa-cd-10-filtro-montacargas-limpiar.jpg`, `qa-cd-10-popover-junto-al-lapiz.jpg`, `qa-cd-10-reteica-quitada-y-vuelta-a-agregar.jpg`, `qa-cd-04-10-listo-para-facturar.jpg` |

## 3. Defectos

Ninguno. La fase I no abrió fichas ni cambió código. La última ficha sigue siendo `DEF-F11-042`.

## 4. Observaciones para el usuario

No son defectos. Se anotan para que el usuario decida.

**Decisiones de las fases (§10 del plan), revisadas en el navegador:**

1. **«Consumidor Final» con mayúscula** (FE-1, desvío 1), también de contado, como lo trae el API. Al lado sale el tipo «· Consumidor final», en minúscula.
2. **Las ayudas de contado y de Almacenamiento las escribió FE-1** (desvíos 2 y 3): «Los destinatarios con 2 o más cobros pagados sin N.º SIIGO. Los de pago parcial no salen hasta que se paguen completos.» y «Los destinatarios con un depósito de 2 o más borradores a crédito.».
3. **Sale la ayuda dinámica «NIT · Plazo de pago»** de Almacenamiento (FE-1, desvío 3). El documento va en la opción y el plazo, en el paso 2.
4. **El paso 2 a crédito muestra también el plazo** (FE-1, desvío 4): «{documento} · {tipo} · Paga a d días · Cambiar en el paso 1».
5. **El nombre del paso 2 es el de la base** (FE-1, desvío 5), no el de la opción del paso 1.
6. **El aviso de Almacenamiento cuenta con C-CF-01** (FE-1, desvío 6): cuadra siempre con lo que abre el enlace.
7. **Un depósito con cobros de dos destinatarios sale una vez por cada uno** con 2 o más (FE-1). En `wmsdb`, 2026BA00017 tiene 2 de Conductor Prueba QA y 1 de Cliente Cobro Ejemplo: sale solo para el conductor.
8. **Una base sin destinatario no tiene candidatas** y rechaza todo incluido (BE-1). Hoy no hay borradores sin destinatario.
9. **`billToIsDriver` mira un solo conductor por factura** (BE-1), el que precarga «Facturar».
10. **Solo cuenta el número del documento** (BE-1), no su tipo: un `Cc` y un pasaporte con el mismo número son la misma persona.

**El riesgo de §7, contado en `wmsdb`:** hoy C-CF-01 no tiene ningún período a crédito sin facturar. Pero 4 depósitos facturan el período a un tercero distinto de su cliente: 2026BA00001, 2026BA00002 y 2026BA00003 a Importadora Ejemplo 1, con cliente Cliente Cobro Ejemplo, y 2026BA00015 a Comercial B QA I07, con cliente Cliente A QA I07. El próximo período de esos depósitos no se juntará con sus montacargas o guías a nombre del cliente. Esta fase preparó uno (2026BA00001): el período y un montacargas de Importadora se consolidaron (`QA-CD-04`), y el montacargas de Cliente Cobro Ejemplo quedó aparte.

**Lo que se vio en esta fase:**

11. ~~**El documento se escribe distinto en los dos pasos:**~~ **Resuelta en §11 del plan (D10), ver §8:** en la opción del paso 1, «Doc. 4040401»; en el paso 2, «CC 4040401». Los registrados dicen «NIT …» en los dos.
12. ~~**La báscula sin tiquete sale con «—» en «Referencia»**~~ **Resuelta en §11 del plan (D11), ver §8; la tarjeta de Pendientes no cambia:** de la tabla del paso 1 (QRI120): la placa viene en `referenceDetail` y no se muestra. Así era desde `DEC-113`; en la tarjeta de Pendientes pasa lo mismo.
13. **El aviso dice «1 cobro más»** («Consumidor Final tiene 1 cobro más a crédito de otros servicios.»); el plan escribía «1 más». Es el texto de D15 de `DEC-112`.
14. **En Almacenamiento, con un solo depósito para el destinatario, hay que elegirlo:** el `Select` «Depósito» no se llena solo.

## 5. Datos de prueba que quedan en `wmsdb`

Todo se creó con la app o con el API: usos de montacargas con «Requiere factura» (`POST warehouse/forklift-uses/start` y `…/end`, con el destinatario en `billing`, $ 50.000 + IVA = $ 59.500, la observación «QA-CD fase I …») y el cierre del período abierto de 2026BA00001 (`POST billing/storage-periods/close`, que abrió el período del 23/01/2027 al 06/02/2027 con su borrador a nombre de Importadora Ejemplo 1). Los camiones son los de usos anteriores del mismo depósito.

- **El caso del usuario, sin facturar:** la báscula QRI120 y el montacargas QRI223 (2026BA00018), de «Consumidor Final», $ 45.000 cada uno.
- **Tercero registrado con 2 borradores a crédito:**
  - Cliente Ejemplo 1: XAI1204 ($ 261.800) y el nuevo de 2026BA00013 ($ 59.500). Sale en Otros servicios a crédito y en Almacenamiento (2026BA00013 · PE000843, 2 cobros).
  - Cliente Cobro Ejemplo: QAC101 de 2026BA00017 ($ 95.200) y el nuevo de 2026BA00001 ($ 59.500), en Otros servicios a crédito.
- **«Conductor del vehículo»:** Conductor Prueba QA (Doc. 4040401), con 2 montacargas de QAC101 en 2026BA00017. Sale en Otros servicios a crédito y en Almacenamiento.
- **«Persona no registrada»:** Persona QA No Conductor (Doc. 7070701), con un montacargas en 2026BA00013 y otro en 2026BA00002.
- **De contado, sin cambios:** Cliente Cobro Ejemplo (8 cobros pagados sin N.º) y Cliente Ejemplo 1 (2).
- **Facturas de esta fase, aprobadas:**
  - `QA-CD-01`: dos montacargas de 2026BA00017 a nombre de Consumidor Final, $ 119.000;
  - `QA-CD-04`: el período del 23/01/2027 y un montacargas de 2026BA00001 a nombre de Importadora Ejemplo 1, $ 119.000, con retenciones;
  - `QA-CD-08`: dos montacargas a nombre de Cliente Cobro Ejemplo, de 2026BA00002 y 2026BA00013, $ 119.000.

## 6. Documentos

- **`contexto/decisiones.md`:** nueva `DEC-114`. Quedan marcadas «enmendado por `DEC-114`» estas viñetas:
  - de `DEC-109`: «Unir cobros a crédito (D1 a D8)»;
  - de `DEC-112`: «Almacenamiento (D5 y D6)», «Otros servicios (D7 a D9)», «Lo que sale (D12 y D13)», «C-CF-01 (D14)» y «El aviso en "Facturar" (D15)»;
  - de `DEC-113`: «Los avisos en un solo lugar (D1)» y «Filtros en la columna en el paso 1 (D7 y D8)».
- **`contexto/patrones-de-interfaz.md`, PI-32, «Modal de consolidación»:** «Destinatario» (y después «Depósito» en Almacenamiento), cada opción con «{nombre} · {tipo}», el documento y la cantidad; el destinatario fijo con candado en los dos pasos 2 (`InvoiceIssueFixedRecipient`); la fuente, en la columna de origen.
- **`contexto/convenciones-tecnicas.md`:** sin cambios. No describe C-CF-01 ni la regla de unir.
- **`contexto/estado.md`:** el hito del 2026-12-11 y el pendiente 16 con `DEC-114`.
- La sesión orquestadora registra §5 y §10 del plan y `planes/README.md`.

## 7. Lo que le queda por probar al usuario

- **Su QA en local,** sobre los datos de §5. El API (5281) y el frontend (3000) quedan corriendo en el HEAD de la rama.
  - Su caso: en «Consolidar facturas» › Otros servicios › A crédito, «Consumidor Final» con QRI120 y QRI223, y facturarlos en una sola factura.
  - El tipo en cada opción, también «Conductor del vehículo» y «Persona no registrada».
  - Almacenamiento: «Destinatario» y después «Depósito», con 2026BA00013.
  - El destinatario fijo en los pasos 2 a crédito.
  - El aviso de «Facturar» de QRI120.
- **Las observaciones de §4,** sobre todo el riesgo de §7 en los depósitos con «Facturar a».
- **La fusión en `develop` y el despliegue,** con su aprobación. La rama trae `DEC-109` a `DEC-114`.

## 8. Ajustes de la QA del usuario (§11 del plan, D10 y D11): fase I-2

> **Fecha:** 2026-12-11. **Código probado:** BE `86df79ec` (BE-2, sobre `64079335`) y FE `7b6d432` (FE-2, sobre `0f13b50`), en la misma rama. La fase I-2 no cambió código.
> **El API (5281)** corría con un binario anterior a BE-2 (sin `idType`): se detuvo y se arrancó de nuevo sobre el HEAD de BE con `preview_start` `wms-api`. Swagger muestra `idType` en `InvoiceRecipientRefDto`. **El frontend (3000)** es el dev server con HMR, en el HEAD de FE.
> Mismo ambiente, usuario y reglas de datos que en §1 a §5. Navegador a 1440 × 900. Sin SQL y sin migración. QRI120 y QRI223 siguen sin facturar.

### 8.1 Compuertas (suite completa)

| Compuerta | Antes (fase I: BE `64079335`, FE `0f13b50`) | Después (BE `86df79ec`, FE `7b6d432`) | Resultado |
| --- | --- | --- | --- |
| `dotnet build Wms.sln` | 0 errores (70 avisos) | **0 errores**, 70 avisos (56 NU1902, 72 NU1903 de paquetes; 10 CS8631 y 2 CS8602 de pruebas ajenas). Ninguno en los archivos de BE-2 | Verde |
| `dotnet test Wms.Tests` | 3859 | **3868 de 3868** (+9: `InvoiceRecipientKindsTests`) | Verde |
| `dotnet test Wms.IntegrationTests` | 1299 | **1299 de 1299** (8 min 38 s). BE-2 sumó aserciones a pruebas que ya existían, no pruebas nuevas | Verde |
| `yarn test` | 1830 en 266 archivos | **1848 de 1848** en 268 archivos (+18, dos specs nuevas de FE-2) | Verde |
| `yarn typecheck` | 0 | **0**, exit 0 | Verde |
| `yarn eslint . --ignore-pattern '.claude/**'` | 44 errores, 144 avisos | **44 errores, 144 avisos** (exit 1 por los previos). Los 22 archivos de FE-2 dan 0 | Sin cambio |
| `yarn build` | Exit 0 | **Exit 0** («Build complete!»), con el dev server de 3000 en marcha; el árbol quedó limpio y 3000 sigue en 200 | Verde |

- **La prueba intermitente de BE-2** (63 de 64 una vez, sin identificar): en la suite completa no falló ninguna. Además se corrieron dos veces más las 8 clases que usan `InvoiceRecipientRefDto`, con registro TRX: **64 de 64 en las dos** (33 s cada una). No se pudo identificar porque no volvió a fallar en ninguna de las tres corridas; queda anotada como intermitente sin evidencia nueva.
- **`wms-postgres-db`** quedó como estaba. Testcontainers usó sus propios contenedores, que se retiran solos.

### 8.2 QA en el navegador (QA-CD-11 y 12)

| Caso | Resultado | Qué se vio | Evidencia |
| --- | --- | --- | --- |
| QA-CD-11 | **PASA** | **El documento con su tipo (D10).** **Paso 1, Otros servicios a crédito:** «Conductor Prueba QA · Conductor del vehículo» con «CC 4040401», «Persona QA No Conductor · Persona no registrada» con «CC 7070701» (antes «Doc.»), los terceros con «NIT 830000002» y «NIT 820000001», y «Consumidor Final · Consumidor final» sin documento. El buscador encuentra por «4040401». **Paso 2 a crédito:** «CC 4040401 · Conductor del vehículo · Paga a 30 días · Cambiar en el paso 1»: ahora coinciden los dos pasos. **Almacenamiento:** «Conductor Prueba QA», «CC 4040401», y el mismo pie en el paso 2 de 2026BA00017. **De contado:** las mismas opciones de QA-CD-05 con «NIT …», y en el paso 2, «NIT 820000001 · 2 cobros pagados de este destinatario». **Pendientes:** la tarjeta dice «Facturar a Conductor Prueba QA CC 4040401» y el detalle, «Destinatario Conductor Prueba QA CC 4040401»; QRI120, «NIT 222222222222». **Facturas (Archivadas, Báscula):** «Comprador Prueba QA · CC 900000777» y «Consumidor Final · NIT 222222222222». **Página de la factura** QA-MPFC-0001: el encabezado «Báscula · Comprador Prueba QA · CC 900000777» y «Facturar a … CC 900000777». **Grupo** (QA-AQ-02): «Facturado a Consumidor Final · NIT 222222222222». **Por el API:** todos los `billTo` de C-CF-01 y todos los `recipient` de las cinco pestañas de Facturas traen `idType` («Nit» para los registrados y «Consumidor Final», «Cc» para las personas); ninguno nulo | `qa-cd-11-paso-1-credito-opciones-con-tipo.jpg`, `qa-cd-11-paso-1-conductor-elegido.jpg`, `qa-cd-11-paso-2-credito-cc-4040401.jpg`, `qa-cd-11-almacenamiento-opciones-con-tipo.jpg`, `qa-cd-11-almacenamiento-paso-2-cc-4040401.jpg`, `qa-cd-11-contado-opciones-con-tipo.jpg`, `qa-cd-11-paso-2-contado-nit.jpg`, `qa-cd-11-pendientes-facturar-a-cc-4040401.jpg`, `qa-cd-11-tabla-facturas-cc-y-nit.jpg`, `qa-cd-11-pagina-factura-cc.jpg`, `qa-cd-11-grupo-nit.jpg`, `qa-cd-11-regresion-02-buscador-por-documento-cc.jpg` |
| QA-CD-12 | **PASA** | **La placa en «Referencia» (D11).** En Otros servicios a crédito, con «Consumidor Final», la báscula del 08/12/2026 muestra **QRI120** en «Referencia» con la etiqueta de placa, como el montacargas QRI223; antes decía «—». La casilla dice «Marcar Báscula QRI120 del 08/12/2026». El enlace del aviso de «Facturar» de QRI120 abre la misma tabla con la placa. **El paso 2:** QRI120 es la base (su referencia es nula y el orden la pone primero), así que sus líneas van sin origen, como toda base; la línea incluida dice «QRI223 · 08/12/2026». **«Detalle» en «—»** (Almacenamiento y contado) y **la placa en el origen de una línea incluida**: en `wmsdb` no hay otra báscula ni guía sin tiquete, así que solo lo cubren las specs de FE-2 (`invoice-consolidation.spec.ts`, `invoice-merge.spec.ts`). Con referencia, la placa sigue en «Detalle» de contado (2026S00002 · PUB010) | `qa-cd-12-paso-1-credito-qri120-en-referencia.jpg`, `qa-cd-12-paso-2-credito-qri120-base-qri223-incluido.jpg`, `qa-cd-12-regresion-07-precarga-qri120-en-referencia.jpg` |

### 8.3 Regresión de QA-CD-01 a 07

| Caso | Resultado | Qué se vio |
| --- | --- | --- |
| QA-CD-01 | **PASA** | «Consumidor Final · Consumidor final», «2 cobros»: QRI120 y QRI223, «2 de 2», $ 90.000. El paso 2 abre con el destinatario fijo y «Facturar $ 90.000»; se volvió atrás y se cerró **sin facturar** |
| QA-CD-02 | **PASA** | Los terceros registrados con su tipo y «NIT …»; el buscador encuentra por documento |
| QA-CD-03 | **PASA** | «Conductor del vehículo» y «Persona no registrada», ahora con «CC» |
| QA-CD-04 | **PASA** | Almacenamiento: «Destinatario» (Cliente Ejemplo 1 y Conductor Prueba QA, «1 depósito») y después «Depósito» (2026BA00017 · CP-F0402, «2 cobros»); la tabla trae solo los dos montacargas del conductor. Importadora Ejemplo 1 ya no sale, porque su depósito se facturó en `QA-CD-04` |
| QA-CD-05 | **PASA** | De contado, las mismas opciones (8 y 2 cobros) con su tipo; con Cliente Ejemplo 1, dos guías con su placa en «Detalle» |
| QA-CD-06 | **PASA** | El destinatario fijo con candado y «Cambiar en el paso 1» en los dos pasos 2 a crédito |
| QA-CD-07 | **PASA** | «Facturar» de QRI120: «Consumidor Final tiene 1 cobro más a crédito de otros servicios.»; el enlace abre la consolidación con «Consumidor Final» y los dos cobros marcados. Se cerró sin facturar |

Evidencia de la regresión, además de las de QA-CD-11 y 12: `qa-cd-11-12-regresion-07-aviso-qri120.jpg`.

### 8.4 Defectos

Ninguno. La fase I-2 no abrió fichas ni cambió código. La última ficha sigue siendo `DEF-F11-042`.

### 8.5 Observaciones

1. **No hay en `wmsdb` un tercero registrado con un tipo distinto de NIT** que tenga cobros o facturas: el «tipo real» de un registrado se vio solo como «NIT». Los otros tipos los cubren las pruebas de integración de BE-2 (un tercero cambiado a «Rut» en C-CF-01 y a «Pasaporte» en Pendientes) y las specs de FE-2.
2. **QRI120 siempre es la base** de su consolidación: con la misma fecha, la referencia nula va primero. Por eso, con los datos del usuario, la placa no se ve en el origen de las líneas del paso 2 (la base no lleva origen); sí en «Referencia» del paso 1.
3. **La tarjeta de QRI120 en Pendientes sigue con «—» como título** (y «Tiquete —» en el detalle): queda fuera de D11, que se limitó a «Consolidar facturas» y «Facturar». Si el usuario la quiere con la placa, es un ajuste aparte. Evidencia: `qa-cd-12-pendientes-tarjeta-qri120-sin-cambio.jpg`.
4. **El valor elegido de «Destinatario» del paso 1** no muestra el documento, solo el nombre y el tipo (diseño de D6, FE-2 lo dejó así). El documento va en cada opción y en el paso 2.
5. **«Consumidor Final» sale con «Nit»** aunque el dato guardado diga otra cosa (D10, BE-2).

### 8.6 Documentos

- **`contexto/decisiones.md`:** `DEC-114` suma D10 (`idType` en `InvoiceRecipientRefDto`, cambio aditivo de los contratos que lo usan) y D11 (la placa en «Referencia»), y su «Fuente» suma la aprobación de §11 y los commits BE `86df79ec` y FE `7b6d432`.
- **`contexto/estado.md`:** el hito del 2026-12-11 suma §11.
- La sesión orquestadora registra §11 del plan y `planes/README.md`.

### 8.7 Lo que le queda por probar al usuario

- **El documento con su tipo:** en «Consolidar facturas» › Otros servicios › A crédito, «Conductor Prueba QA» con «CC 4040401» en la opción y en el paso 2; lo mismo en Almacenamiento (2026BA00017).
- **La placa:** QRI120 en «Referencia», al elegir «Consumidor Final» o al seguir el aviso de «Facturar» de QRI120.
- **Su caso:** facturar QRI120 y QRI223 en una sola factura, que sigue pendiente.
- **Las observaciones de §8.5,** sobre todo la tarjeta de Pendientes (3).
- **Después:** con su aprobación, la fusión de la rama en `develop`, que trae `DEC-109` a `DEC-114`.
