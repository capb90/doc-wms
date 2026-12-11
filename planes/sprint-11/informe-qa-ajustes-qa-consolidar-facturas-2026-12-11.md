# Informe de la fase I — Ajustes de la QA de «Consolidar facturas» (compuertas, QA en el navegador y documentos)

> **Fecha de corte:** 2026-12-11. **Plan:** `planes/sprint-11/plan-cerrado-ajustes-qa-consolidar-facturas-2026-12-11.md` (fase I). **Decisión:** `DEC-113`.
> **Código probado:** rama `ac/ajustes-demo-facturacion`, publicada en los dos repos. La fase I no cambió código.
> - **BE `0ca6f3a9`:** BE-1, sobre `88b91787`.
> - **FE `1de777c`:** FE-3, sobre `793c607` (FE-2) y `f21837e` (FE-1), que van sobre `54eddbe`.
>
> Referencia «antes»: la columna «Después» de `informe-qa-consolidar-facturas-2026-12-11.md` (BE `88b91787`, FE `502ce11`).
> **Ambiente:** local, con la base `wmsdb` (Docker, puerto 5433). El API está en `http://localhost:5281` (`Wms.Api`, reiniciado en esta fase sobre el HEAD de BE); el frontend, en `http://localhost:3000` (dev server con HMR, en el HEAD de FE). Navegador a 1440 × 900 y 1280 × 720.
> **Usuario:** `admin` (Administrador local), de los de prueba por rol de `Frontend/wms/README.md`. Sin contraseñas en este documento.
> **Datos:** preparados solo con la app o con el API; ningún SQL a mano y ninguna migración.
> **Evidencias:** `planes/sprint-11/evidencias-ajustes-qa-consolidar-facturas/`.
> **Sin fusionar en `develop` ni desplegar:** esperan la aprobación del usuario.

## 1. Compuertas (suite completa)

| Compuerta | Antes (BE `88b91787`, FE `502ce11`) | Después (BE `0ca6f3a9`, FE `1de777c`) | Resultado |
| --- | --- | --- | --- |
| `dotnet build Wms.sln` | 0 errores (70 avisos) | **0 errores** (64 avisos en la incremental; 245 en una compilación completa desde cero). Ninguno nuevo en lo que tocó este plan | Verde |
| `dotnet test Wms.Tests` | 3848 | **3849 de 3849** | Verde |
| `dotnet test Wms.IntegrationTests` | 1293 | **1294 de 1294** (8 min 25 s) | Verde |
| `yarn test` | 1787 en 265 archivos | **1815 de 1815** en 266 archivos, exit 0 | Verde |
| `yarn typecheck` | 0 | **0** `error TS`, exit 0 | Verde |
| `yarn eslint . --ignore-pattern '.claude/**'` | 44 errores, 144 avisos | **44 errores, 144 avisos** (188 problemas, exit 1) | Sin cambio |
| `yarn build` | Exit 0 | **Exit 0** | Verde |

- **Las pruebas nuevas** son las de las fases:
  - BE: +1 unitaria (`JoinGroup`) y +1 de integración (`InvoiceGroupTests`).
  - FE: +28 en Vitest, con una spec nueva, `AppDataTableFilter.spec.ts`. El apéndice del informe anterior ya contaba 1788 tras `54eddbe`.
- **El lint** sale con exit 1 por los 44 errores previos. Los archivos agregados o cambiados entre `54eddbe` y `1de777c` dan 0 problemas. En Facturación, los errores son solo de `ChangePaymentModeDialog.vue`, que este plan no tocó.
- **`yarn build`** corrió al final, con el dev server de 3000 en marcha. El árbol quedó limpio y el dev server siguió sirviendo.
- **`wms-postgres-db`** quedó como estaba. Testcontainers usó su propio contenedor, que se retira solo.

## 2. QA en el navegador (QA-ACF-01 a 12)

| Caso | Resultado | Qué se vio | Evidencia |
| --- | --- | --- | --- |
| QA-ACF-01 | **PASA** (salvo la tasa) | **«Facturar»** de la báscula 2026T00003 (contado pagada): el aviso de D15 sigue sobre «Líneas», con su enlace. «Factura de contado ya pagada: los valores no se modifican.» va al pie, en `invoice-issue-notices`, con `pi-exclamation-circle` ámbar del tamaño del estado, encima de «Falta el N.º SIIGO…». No hay «Ir al campo» ni `-status-go`. **Igual** en el paso 2 a crédito de Almacenamiento y en el paso 2 de contado (`invoice-group-issue-notices`). **El error del API** sale arriba (`.app-crud-dialog__problem`): con el N.º repetido `QA-CF-08`, el paso 2 de contado muestra el 409 «Ya existe una factura con el número 'QA-CF-08'.» y no consume datos | `qa-acf-01-05-09-facturar-contado-pagada-1440.jpg`, `qa-acf-01-09-almacenamiento-paso-2-credito.jpg`, `qa-acf-01-09-contado-paso-2.jpg`, `qa-acf-01-error-api-arriba-contado.jpg` |
| QA-ACF-02 | **PASA** | No hay `invoice-issue-lines-count` ni número en el título de la tabla del paso 1. El pie «k de n» cuadra con la tabla en las tres variantes y con cada filtro | `qa-acf-02-06-08-almacenamiento-paso-1.jpg` |
| QA-ACF-03 | **PASA** | En el borrador a crédito de 2026BA00001, la «X» de ReteICA (`aria-label` «Quitar ReteICA», roja) la quita al instante. «Neto a recibir» pasa de $ 304.246,8 a $ 306.855 y «Total retenciones» a − $ 14.445; el foco va a «Quitar ReteIVA». Se vuelve a agregar con «+ Agregar», 0,966 y `Enter`, y el neto regresa a $ 304.246,8 | `qa-acf-03-x-quita-reteica.jpg` |
| QA-ACF-04 | **PASA** | El popover se abre bajo el ✎ de ReteICA y se mueve, sin cerrarse, al ✎ de la retención en la fuente. «+ Agregar» lo abre bajo sí mismo. `Escape` cierra solo el popover (el modal sigue abierto) y devuelve el foco a «Editar Retención en la fuente». Un clic afuera lo cierra sin guardar | `qa-acf-04-popover-junto-al-lapiz.jpg`, `qa-acf-04-popover-junto-a-agregar.jpg` |
| QA-ACF-05 | **PASA** | «Facturar» y «Consolidar facturas» miden 1.148 px, con el lateral de 336 px, a 1440 × 900 y a 1280 × 720. A 1280, la columna principal mide 732 px. A 860 px el modal mide 817 px y el lateral va debajo (765 px). Otro modal grande («Nuevo modelo», en Modelos de tarifa) sigue en 1.050 px con `app-crud-dialog--large` | `qa-acf-05-facturar-1280.jpg`, `qa-acf-05-contado-paso-2-1280.jpg`, `qa-acf-05-otro-modal-large-sin-cambio-1280.jpg` |
| QA-ACF-06 | **PASA** | **Almacenamiento** (2026BA00001): «Servicio» cuenta Báscula 0 y Guía 0 (deshabilitadas), Montacargas 1 y Almacenamiento 1. Montacargas da «1 de 1» y saca «Limpiar filtros», que regresa a «2 de 2». Con el período desmarcado (1 de 2), escribir «2026» en «Referencia» lo vuelve a marcar (D4 de `DEC-112`). **Cliente con dos depósitos** (preparado en esta fase, §6): al cambiar de 2026BA00002 a 2026BA00001, los filtros se limpian («Todos», «2 de 2»). **A crédito:** el filtro «Depósito» con «PE000» encuentra 2026BA00013 y deja 1 de 1 (la guía 2026S00014); con él, «Servicio» cuenta Báscula 0 y Montacargas 0, Guía 1. Con ABC122 desmarcado (2 de 3), Montacargas da 2 de 2 y Montacargas + Guía, «2 seleccionados» y 3 de 3 (la unión). **De contado** (Cliente Cobro Ejemplo, 8): la fila de filtros trae fecha, servicio y referencia; Báscula 5, Guía 3, Montacargas 0 (deshabilitada). Guía da 3 de 3; el 27/11 da 4 de 4, con Báscula 1 y Guía 3 | `qa-acf-06-almacenamiento-servicio-montacargas.jpg`, `qa-acf-06-07-cliente-con-dos-depositos.jpg`, `qa-acf-06-cambio-de-deposito-reinicia-filtros.jpg`, `qa-acf-06-credito-cantidades-con-deposito.jpg`, `qa-acf-06-credito-servicio-union.jpg`, `qa-acf-06-contado-servicio-guia.jpg`, `qa-acf-06-contado-cantidades-con-fecha.jpg` |
| QA-ACF-07 | **PASA** | «Depósito» de Almacenamiento busca por documento («adf-12») y por N.º («0001»). Con los dos depósitos de Cliente Cobro Ejemplo, «cp-56» encuentra 2026BA00002 · CP-5678 y «00001», 2026BA00001 · QA-ADF-12-DOC. El filtro «Depósito» de Otros servicios a crédito busca por documento | `qa-acf-07-deposito-almacenamiento-por-documento.png`, `qa-acf-07-deposito-almacenamiento-por-numero.png`, `qa-acf-07-dos-depositos-por-documento.png`, `qa-acf-07-dos-depositos-por-numero.png`, `qa-acf-07-filtro-deposito-credito-por-documento.jpg` |
| QA-ACF-08 | **PASA** | La fila del período sigue con «2026BA00001» en «Referencia». En 2026BA00002, la guía 2026S00014 dice «También del depósito 2026BA00013» | `qa-acf-02-06-08-almacenamiento-paso-1.jpg`, `qa-acf-06-08-segundo-deposito-tambien-del-deposito.jpg` |
| QA-ACF-09 | **PASA** | **«Facturar» a crédito** (2026BA00001): los 8 valores caen en el mismo borde derecho; la etiqueta «Acuerdo del cliente», los % en etiquetas grises, «Total retenciones − $ 17.053,2» y «Neto a recibir $ 304.246,8». **Contado pagada:** «Pagos − $ 25.000» y «Saldo $ 0». **Paso 2 de Otros a crédito:** «Total retenciones − $ 19.814,5» y neto $ 362.185,5 ($ 382.000 menos las retenciones). **Paso 2 de contado:** el encabezado «Pagos» con «De contado, sin retenciones», «Pagado · 8 cobros − $ 192.750» y «Saldo $ 0». Las cuentas no cambian | `qa-acf-09-resumen-credito-1440.jpg`, `qa-acf-09-otros-credito-paso-2.jpg`, `qa-acf-01-09-contado-paso-2.jpg` |
| QA-ACF-10 | **PASA** | Ni «Facturar» ni los pasos 2 tienen «+ Agregar observaciones». El paso 2 de contado trae «Detalle», vacío y con tope de 1.000. **Grupo de contado** de Cliente Ejemplo 1 (guías 2026S00002 y 2026S00008, $ 50.000), con N.º `QA-ACF-10` y el detalle escrito con espacios a los lados: el pie dice «Listo para facturar. Saldo $ 0» y, al facturar, el modal se cierra con «Factura QA-ACF-10 en grupo: 2 cobros · $ 50.000.». **En el API**, las dos facturas tienen el mismo `detail`, recortado, y `notes` e `internalNotes` en nulo. **El PDF** de cada cobro imprime «DETALLE:» con el texto y no trae «OBSERVACIONES» ni «Service Record». **«Deshacer grupo»** (Archivadas › Guía de salida, con motivo) da «Grupo QA-ACF-10 deshecho: 2 cobros volvieron a Pendientes.», y «Guía de salida» vuelve de 7 a 9. Los cobros conservan el detalle copiado, como dice D12 | `qa-acf-10-contado-con-detalle-listo.jpg`, `qa-acf-10-12-modal-cierra-al-facturar.jpg`, `qa-acf-10-pdf-cobro-2026S00002-detalle.png`, `qa-acf-10-grupo-en-archivadas.jpg`, `qa-acf-10-12-deshacer-grupo.jpg` |
| QA-ACF-11 | **PASA** | La ayuda de «Detalle» dice el texto de D13 en «Facturar» y en el paso 2 de contado (`invoice-group-issue-detail-help`). El paso 2 a crédito usa el mismo componente de «Facturar» (`invoice-issue-detail-help`) | `qa-acf-11-ayuda-detalle-facturar.png`, `qa-acf-11-ayuda-detalle-contado-paso-2.png` |
| QA-ACF-12 | **PASA** | **«Consolidadas»** lista `QA-AQ-06` y `QA-ADF-02`; la fila expandida trae «Servicios · 2», «Pagos» y «Retenciones». **«Corregir N.º SIIGO»** abre con «N.º actual», «N.º nuevo» y «Motivo» (se canceló). **«Deshacer grupo»** y **el cierre del modal al facturar** (`DEF-F11-042`), en QA-ACF-10. **El aviso de D15**, en QA-ACF-01. **Refacturar:** el borrador refacturado de `QA-CF-05` (2026BA00001) abre «Facturar» con sus dos líneas y $ 321.300; no se volvió a anular nada. **«Nueva salida»** conserva `AppRequirementList` («Para emitir la guía · 0 de 7», con «— ir al campo»); «Conductor — ir al campo» enfoca `exit-driver` | `qa-acf-12-consolidadas.jpg`, `qa-acf-12-corregir-numero-siigo.jpg`, `qa-acf-12-nueva-salida-requisitos.jpg` |

**La tasa pendiente no se puede verificar en local.** Ningún depósito de `wmsdb` tiene la tasa pendiente, y la tasa de un depósito no se vacía desde la app. Queda sin ver «Ir a Tasas de cambio» en el estado del pie (QA-ACF-01). Lo cubren las specs de FE-1.

## 3. Defectos

Ninguno. La fase I no abrió fichas ni cambió código. La última ficha sigue siendo `DEF-F11-042`.

## 4. Observaciones para el usuario

No son defectos. Se anotan para que el usuario decida.

1. **Sin «Ir al campo», los bordes rojos de los campos que faltan casi no se encienden** (FE-1, desvío 1). Lo que falta se ve en el pie y en la tarjeta ámbar del N.º SIIGO.
2. **«Limpiar filtros»** usa el botón de las tablas de `DEC-111` (`outlined`, con `pi-filter-slash`); en el lienzo era de texto (FE-2, desvío 1).
3. **Un depósito en 0 no se deshabilita** en el filtro «Depósito» (FE-2, desvío 3). En «Servicio» sí.
4. **«Referencia» no distingue mayúsculas ni tildes** (FE-2, desvío 5).
5. **En pantallas bajas la tabla del paso 1 es más corta** (FE-2, desvío 4): `min(22rem, max(12rem, calc(90vh - 31rem)))`.
6. **«Total retenciones» sale solo con retenciones** (FE-3, desvío 1), para no mostrar «− $ 0».
7. **Los valores siguen con `formatCurrency`:** «$ 304.246,8», con un decimal (FE-3, desvío 5). En el paso 2 de contado, «Subtotal» e «IVA» salen con dos («$ 186.403,36» y «$ 6.346,64»).
8. **El recorte del detalle** (BE-1, desvío 1): el grupo recorta los extremos y un detalle en blanco no borra el que había. «Facturar» lo guarda tal cual.
9. **El error del API** del paso 2 de contado sale arriba del formulario. Si el usuario bajó hasta «Detalle», el error queda fuera de la vista.
10. **El error del paso 2 sigue a la vista al volver al paso 1** con «Atrás», porque `AppCrudDialog` lo limpia solo al abrir y al enviar. Es previo a este plan. A 1280 × 720, con el error, el paso 1 de contado desborda el modal por 37 px (`obs-error-del-paso-2-queda-en-paso-1-1280.jpg`).
11. **`Enter` en el buscador de «Depósito»** no elige la opción filtrada; hay que hacer clic. Es el comportamiento de PrimeVue.
12. **En el paso 2 a crédito con tasas de IVA mezcladas,** la fila dice «IVA», sin el %.
13. **Deshacer el grupo deja el detalle copiado** en cada cobro (D12). Si el cobro vuelve a facturarse, se reemplaza.

## 5. Desvíos

1. **La QA se hizo con la sesión `admin`,** que ya estaba abierta en el navegador, y no con `facturacion`.
2. **El cliente con dos depósitos** se preparó con un uso de montacargas en 2026BA00002, no con un depósito nuevo: Cliente Cobro Ejemplo ya era el cliente de 2026BA00002, y con ese borrador a crédito el depósito pasa a tener 2 cobros en Almacenamiento.
3. **Refacturar se verificó sobre el borrador que dejó la fase I anterior** (`QA-CF-05`), sin anular otra factura, para dejar a crédito el depósito 2026BA00001 al usuario.
4. **El PDF se leyó desde la página.** El navegador integrado no muestra PDFs: se pidió con la sesión abierta y se pasó a texto con `pdftotext` en local. Un primer intento de abrirlo en el navegador lanzó una descarga; si apareció un diálogo para guardar, se puede cancelar.
5. **`yarn build` corrió al final,** después de la QA, para no tocar el `.nuxt` del dev server mientras se probaba.

## 6. Datos de prueba que quedan en `wmsdb`

Todo se creó con la app o con el API. Las referencias sirven para encontrarlos en Pendientes y en Facturas.

- **Nuevo en esta fase:** el uso de montacargas ABC122 en 2026BA00002 (Cliente Cobro Ejemplo), registrado en Bodega › Montacargas con el horómetro 100 a 101, la observación «QA-ACF fase I» y «Requiere factura». Deja un borrador a crédito de $ 261.800 ($ 220.000 + IVA 19 % $ 41.800).
- **Almacenamiento, cliente con dos depósitos** (Cliente Cobro Ejemplo):
  - 2026BA00001: el período 2 (08/01/2027 – 22/01/2027, $ 59.500) y el montacargas ABC122 ($ 261.800);
  - 2026BA00002: el montacargas ABC122 nuevo y la guía de dos depósitos `2026S00014` ($ 25.000).
- **El borrador a crédito con retenciones sin facturar:** el refacturado de `QA-CF-05` (2026BA00001, $ 321.300, con fuente, ReteICA y ReteIVA del acuerdo).
- **Otros servicios a crédito:** los de la fase I anterior (QAC101, ABC122, XAI1204 y la guía `2026S00014`) y el montacargas nuevo.
- **Otros servicios de contado, sin agrupar:** Cliente Cobro Ejemplo (8 cobros pagados sin N.º), Cliente Ejemplo 1 (las guías `2026S00002` y `2026S00008`, otra vez sin N.º tras «Deshacer grupo», con el detalle de QA-ACF-10) y Consumidor final (8).
- **El grupo `QA-ACF-10`:** creado y deshecho. No quedan facturas nuevas emitidas.

## 7. Documentos

- **`contexto/decisiones.md`:** nueva `DEC-113`. Quedan marcadas «enmendado por `DEC-113`» estas viñetas:
  - de `DEC-112`: «Un solo lugar» (los filtros del paso 1 y el ancho), «Otros servicios» (el filtro «Depósito» y el «Detalle» del paso 2 de contado) y «El nuevo "Facturar"» (los avisos, el estado sin «Ir al campo», solo «Detalle» con su ayuda, el resumen y el ancho). La enmienda «Empezar vacío» queda sin efecto, porque «Observaciones» sale del formulario;
  - de `DEC-111`: los filtros en la columna (D5 a D7), que vuelven a regir en la consolidación.
- **`contexto/patrones-de-interfaz.md`, PI-32:**
  - «Modales con lateral y pie propio»: el tamaño `xlarge`, el lateral de 24 rem, solo «Detalle», la tarjeta «Resumen» de tres bloques en una grilla de tres columnas y el popover junto a su botón;
  - el «Modal de consolidación»: `xlarge` y los filtros en la columna;
  - el estado del pie sin «Ir al campo» y los avisos en el pie;
  - la fuente, en la columna de origen.
- **`contexto/estado.md`:** el hito del 2026-12-11 y el pendiente 16 con `DEC-113`.
- §5 y §10 del plan y `planes/README.md` los registra la sesión orquestadora.

## 8. Lo que le queda por probar al usuario

- **Su QA en local** sobre los datos de §6. El API (5281) y el frontend (3000) quedan corriendo en el HEAD de la rama.
  - Los avisos en el pie y el estado sin «Ir al campo», en «Facturar» y en los dos pasos 2.
  - La «X» y el popover de las retenciones, y la tarjeta «Resumen».
  - Los filtros en la columna, con el cliente de dos depósitos.
  - Un grupo de contado con «Detalle» y su PDF.
- **La tasa pendiente** (QA-ACF-01), si tiene un depósito en dólares sin tasa.
- **Las observaciones de §4.**
- **La fusión en `develop` y el despliegue,** con su aprobación. La rama trae `DEC-109` a `DEC-113`.
