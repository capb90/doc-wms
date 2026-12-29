# Plan cerrado — Video tutoriales y manual de uso (sprint 12)

> **Fecha:** 22 de diciembre de 2026. **Estado:** Aprobado por el usuario el 2026-12-22 («Apruebo el plan»); ejecutado y en staging desde el 2026-12-23 (`v1.0.0-rc.16`).
> **Origen:** el usuario, 2026-12-22: «Necesito actualizar los video tutoriales y el manual de uso» y «Prepara el plan», sobre la propuesta de hacer primero lo de los operarios con la rc.13 y el resto después de la rc.14.
> **Cambio pedido:** 2026-12-22, el usuario pide una sección del manual que compare el sistema anterior con el nuevo (D24 a D27, §4.1).
> **Base:** `v1.0.0-rc.13` (BE `ede1f193`, FE `beb49472`). La entrega B y el repaso de la A usan la `v1.0.0-rc.15` (BE `4fab773c`, FE `e1cc8641`), que incluye la rc.14.
> **Reemplaza,** al ejecutarse, a `archivo/videos/videos-desactualizados-fase-2-2026-12-09.md` y a las dos listas anteriores.
> **Rutas:** relativas a `code_workspace/`. Prefijos: `D/` = `docs/`; `V/` = `Frontend/wms/tools/video-tutoriales/`; `T/` = `video-tutoriales-trabajo/` (fuera de git).

---

## 1. Estado actual

| Pieza | Hoy | Fuente |
| --- | --- | --- |
| Videos | 81, grabados en octubre. La lista del 2026-12-09 da 80 por desactualizados, del todo o en parte, y el 0.3 por revisar. No incluye lo que cambió de la rc.1 a la rc.13 | `D/archivo/videos/videos-desactualizados-fase-2-2026-12-09.md`; `Frontend/wms/CHANGELOG.md` |
| Guiones | 81 guiones de la versión 2.0 (octubre) | `D/videos/guiones/guiones-video-tutoriales.md` |
| Herramientas | Graban, ponen la voz y los subtítulos, montan y publican. Sirven; sus scripts por video apuntan a pantallas anteriores | `V/README.md` |
| Preparación de datos | Hay que rehacerla en gran parte: la rc.13 ya no tiene varias rutas que usa, como las órdenes de cargue, los acuerdos, los impuestos, la llegada a Bodega, y aprobar o enviar facturas | `V/siembra/datos.mjs` contra los controladores de la rc.13 |
| Manual general | PDF de 30 páginas, de julio. No se encontró su fuente editable | `D/manuales/Manual_Usuario_WMS.pdf` |
| Manuales de báscula y facturación | Con aviso de desactualizados desde el 2026-10-23 | `D/manuales/` |
| Centro de ayuda | `/ayuda` funciona, sin videos. El bucket está borrado | `DEC-044`, `DEC-106` |

## 2. Decisiones

### 2.1. Alcance y orden

| # | Decisión | Fuente |
| --- | --- | --- |
| D1 | **Dos entregas.** A: Vigilancia, Báscula, Bodega, Comercio Exterior y Facturación, sobre la rc.13. B: Configuración y administración, Tarifas y acuerdos, e Introducción, sobre la rc.15 | El usuario, 2026-12-22 |
| D2 | **73 videos,** los de §3: 51 en la entrega A y 22 en la B. Se conservan las ocho series y sus números, porque `/ayuda` tiene un icono y un orden para cada una; dentro de cada serie se renumera. Ningún enlace publicado se rompe: hoy no hay videos publicados | `app/features/help/utils/presentation.ts` |
| D3 | **Un solo manual,** con un capítulo por rol, que reemplaza los tres actuales. Índice en §4 | El usuario, 2026-12-22 |
| D4 | **El rol Auditor no aparece** ni en los videos ni en el manual: su cuenta no se muestra en la lista de usuarios ni en los selectores de rol. Tampoco «Auditoría», que sale de Administración con f10 | `DEC-126`; plan de f10, D65 y QA12-F10-027 |
| D5 | **La entrega A se revisa contra la rc.15** antes de publicar: se ensayan sus 51 scripts y se regraba lo que falle o haya cambiado en pantalla | `producir --ensayo` ya existe |

### 2.2. Cómo se graban los videos

| # | Decisión | Fuente |
| --- | --- | --- |
| D6 | Se conserva el método de octubre: voz `es-CO-GonzaloNeural`, 1080p, subtítulos en la franja inferior y `.srt` aparte, y una base limpia por video | `D/videos/guiones/plan-produccion-videos.md` §1 |
| D7 | **Nunca se graba en staging** ni con datos reales. Terceros «Demo», documentos `DEMO-` y placas `VID…`, como en el dataset actual | `DEC-007`; `D/videos/guiones/dataset-grabacion.md` |
| D8 | **Tarifas del dataset:** las de 2026 que tiene staging (báscula $ 26.000, guía $ 12.000 y papelería $ 15.000, con IVA). El dataset ya usaba los importes de staging | `guia-pruebas-operarios.md` §4 |
| D9 | **La narración no dice precios, fechas ni consecutivos completos.** En enero cambian el año de los números (`2026BA…` pasa a `2027BA…`) y puede haber reajuste de tarifas. En pantalla se ve lo que haya | Vigencia de los videos |
| D10 | **La tasa de la semana se registra en la preparación de cada video,** no en la plantilla. Sin ella, a Comercio Exterior y Facturación les sale el bloqueo «Tasa vencida» | `ExchangeRateGuard.vue` |
| D11 | Un video enseña una tarea. Si pasa de 2 minutos, se recorta o se divide | En octubre duraron de 0:37 a 1:52 |
| D12 | Los scripts de octubre se borran con `rm` y se escriben los nuevos con la numeración de §3. Los videos viejos se mueven a `T/archivo-octubre/`; no se borran | Los scripts quedan en el historial de git |

### 2.3. Cómo se hace el manual

| # | Decisión | Fuente |
| --- | --- | --- |
| D13 | **Fuente en Markdown,** un archivo por capítulo en `D/manuales/manual-usuario/`, y `generar_manual.py` arma el PDF con WeasyPrint, como los guiones | `D/videos/guiones/generar_pdf.py` |
| D14 | El PDF conserva su ruta y su nombre: `D/manuales/Manual_Usuario_WMS.pdf` | Referencias existentes |
| D15 | **Las capturas salen de los mismos scripts de los videos,** con una función nueva, `g.captura(nombre)`. Así, video y manual muestran las mismas pantallas y datos | Evita hacer capturas a mano |
| D16 | **Cada tarea lleva lo mismo:** para qué sirve, antes de empezar, pasos numerados, captura, qué debe ver, qué hacer si algo falla y el número del video | Formato único |
| D17 | Lenguaje de operario: trato de usted, frases cortas y los textos exactos de la pantalla entre «». Sin códigos internos (`DEC-`, `CE-7`), que la app tampoco muestra | rc.4 en el `CHANGELOG.md` |
| D18 | Los manuales de báscula y de facturación pasan a `D/archivo/manuales/` al cerrar su capítulo. Los demás documentos de `D/manuales/` no se tocan | Regla del hub: se cambia de carpeta cuando cambia el estado |

**Comparación con el sistema anterior (capítulo 13):**

| # | Decisión | Fuente |
| --- | --- | --- |
| D24 | **El manual cierra con el capítulo «Del sistema anterior al nuevo»:** qué fallaba, cómo se resolvió y qué gana la empresa. Va al final, empieza en página nueva y se entiende sin leer el resto, para poder entregarlo solo a la gerencia | El usuario, 2026-12-22 |
| D25 | **Solo entra lo comprobado** en el código del sistema anterior, en los cotejos o en una decisión, y con su contraparte en la versión que se documenta. Un riesgo del código se escribe como «podía pasar», no como algo que pasó. Lo que el anterior ya hacía bien no se presenta como mejora | Los análisis revisan sobre todo código, no incidentes |
| D26 | **Sin promesas de ahorro en pesos ni en horas:** no hay mediciones. Las cifras que se usan son las del cotejo, con su explicación. Si más adelante se miden tiempos en operación, se agregan | `D/analisis/cotejo-facturacion-legacy-v2-2026-12-03.md` |
| D27 | Lenguaje de negocio y tono respetuoso. **Los puntos débiles de seguridad se nombran en general,** sin decir cómo se aprovechan, porque el manual lo abre cualquier usuario desde `/ayuda`. Sin clientes ni datos reales | `DEC-007` |

### 2.4. Herramientas, ramas y publicación

| # | Decisión | Fuente |
| --- | --- | --- |
| D19 | **Copias de trabajo aparte (`git worktree`) en `T/fuentes/`:** la app y el API en la etiqueta `v1.0.0-rc.13`, y las herramientas en su rama. No se toca la carpeta donde se trabaja f10 | f10 tiene cambios en curso en los dos repos |
| D20 | Rama `s12/videos-manual`, solo en el frontend y desde `develop`. En la entrega A toca únicamente `V/`. Se fusiona en `develop` con `--no-ff` al cerrar cada entrega, con el «sí» del usuario. Los documentos van a `main` del hub | `DEC-127` |
| D21 | **Un comprobador de textos:** cada texto entre «» de los guiones y del manual se busca en el código de la etiqueta. Lo que no aparezca se revisa a mano | Evita nombrar botones que ya no existen |
| D22 | En la entrega B se corrigen los textos viejos de `/ayuda` («órdenes de cargue») y se agrega el enlace **«Manual de uso (PDF)»**, que se sube al mismo bucket. Es el único cambio en la app; llega a staging con el siguiente despliegue | `presentation.ts` |
| D23 | **Se publica una sola vez, al final.** Crear el bucket y su clave lo hace el usuario. Subir los archivos y desplegar piden su autorización en ese momento | `Backend/wms-api/deploy/ayuda/README.md`; regla de staging |

## 3. Lista de videos

«Octubre» dice de qué video anterior sale; «—» es nuevo. Todos llevan guion y script nuevos.

### Entrega A · 51 videos

**Serie 4 · Vigilancia (3)**

| N.º | Título | Qué enseña | Octubre |
| --- | --- | --- | --- |
| 4.1 | Registrar el ingreso | Placa, motivo y observación; vehículo nuevo; «En planta ahora» y «Movimientos de hoy»; aviso de doble ingreso | 4.1 |
| 4.2 | Registrar la salida | Buscar el camión, «Registrar salida» y «Confirmar salida» | 4.2 |
| 4.3 | Historial y correcciones | Etapas «En patio», «En báscula», «En bodega» y «Salió»; filtrar y corregir un ingreso | 4.3, 4.4 |

**Serie 5 · Báscula (12)**

| N.º | Título | Qué enseña | Octubre |
| --- | --- | --- | --- |
| 5.1 | La cola de camiones | Pestañas, filtros, «Atender» y «Continuar» | 5.1, 5.10 |
| 5.2 | Solo pesaje | De la cola al tiquete, sin depósito | 5.2 |
| 5.3 | Entrada de importación | Camión, conductor, carta porte, manifiesto, mercancía y primer peso | 5.3 |
| 5.4 | El cobro | A quién se cobra, pago inmediato o pendiente por facturar, y método de pago | 5.4 |
| 5.5 | Tiquete y repesaje | Imprimir por secciones, repesar y ver el neto | 5.5 |
| 5.6 | Exportación e inspección física | Qué cambia en el registro según la modalidad. Sin unidades de carga: el registro de Báscula no las tiene en la rc.13 | 5.6 |
| 5.7 | Varios camiones con el mismo documento | Elegir el depósito abierto o «Es otro documento» | 5.7 |
| 5.8 | Duplicar una entrada | Otra entrada para el mismo camión, después de guardar la primera | 5.8 |
| 5.9 | Salida de mercancía | Peso vacío, cobro, espera del cargue y repesaje | 5.9 |
| 5.10 | Historiales: consultar y corregir | Detalle en la fila, editar, modificar un pesaje y reimprimir | 5.11 |
| 5.11 | Anular un pesaje | Vista previa de lo que arrastra y resultado | 5.11 |
| 5.12 | Reporte de báscula | Rango, totales, PDF y Excel | 5.12 |

**Serie 6 · Bodega (8)**

| N.º | Título | Qué enseña | Octubre |
| --- | --- | --- | --- |
| 6.1 | Recepción de mercancía | Cantidad contada, diferencias, ubicación, fotos y firma opcional | 6.1, 6.2 |
| 6.2 | Recibir unidades de carga | Recibir la unidad completa, sin contar producto por producto | 6.3 |
| 6.3 | Recepción directa | Camión que no pasa por báscula | 6.4 |
| 6.4 | Montacargas | Registrar el uso, finalizar y cobrar | 6.5 |
| 6.5 | Ejecutar una salida | Verificar la guía, cantidad cargada y despacho; salida de patio | 6.6 |
| 6.6 | Inventario y ubicaciones | Reportes › Inventario; ubicar, mover y liberar | 6.7 |
| 6.7 | Novedades de mercancía | Registrar, imprimir y anular | 6.8 |
| 6.8 | Historiales de Bodega | Recepciones y salidas, incluidas las anuladas | 6.9 |

**Serie 7 · Comercio Exterior (14)**

| N.º | Título | Qué enseña | Octubre |
| --- | --- | --- | --- |
| 7.1 | Los depósitos y sus etapas | Listas por modalidad y las etapas del depósito | 7.1 |
| 7.2 | Completar y confirmar un depósito | Datos principales, requisitos que faltan y «Confirmar» | 7.2, 7.3 |
| 7.3 | Entradas y tickets de ingreso | Editar un ingreso, planilla de envío por camión y tiquete | — |
| 7.4 | Corregir la mercancía | Productos del depósito y «Ajustar cantidad» | 7.5, 7.6 |
| 7.5 | Etiquetas y documentos | Etiqueta, tarjeta por vehículo y PDF del depósito | 7.4 |
| 7.6 | Levantes | Números de levante, tabla por mercancía e interruptor «Nacionalizado» | 7.7 |
| 7.7 | Nueva salida por número de depósito | Mercancía, transporte, destino y «Confirmar y emitir guía» | 7.10, 7.12 |
| 7.8 | Salida por tiquete y salida global | Mercancía de camiones que no descargaron | — |
| 7.9 | El cobro de la guía | Una vez o por cada depósito, y destinatario de cada cobro | 7.12 |
| 7.10 | Seguir y corregir salidas | Pestañas por estado, «Completar», reabrir, cancelar y anular la guía | 7.11, 7.13 |
| 7.11 | Listas de empaque | Cargar el archivo y agregar sus artículos a la entrada | 7.9 |
| 7.12 | Abandono y prórrogas | Días que faltan y registro de la prórroga | 7.8 |
| 7.13 | Anular un depósito | Vista previa, bloqueos y resultado | 7.14 |
| 7.14 | Reportes de Comercio Exterior | Diarios, por producto, por agencia, movimientos, abandono y póliza | 7.15 |

**Serie 3 · Facturación (14)**

| N.º | Título | Qué enseña | Octubre |
| --- | --- | --- | --- |
| 3.1 | Cómo nace y se calcula un cobro | Contado, almacenamiento por períodos y papelería | 3.3 |
| 3.2 | Pendientes | Pestañas por servicio, estados, filtros y orden | 3.2 |
| 3.3 | Facturar un cobro de contado | N.º SIIGO de un cobro ya pagado | 3.4, 3.7 |
| 3.4 | Facturar almacenamiento | Líneas, «¿Cómo se calculó?», retenciones y vencimiento | 3.5 |
| 3.5 | Cliente y tipo de mercancía | «Cambiar» y depósitos sin cliente o tipo | — |
| 3.6 | Ajustar un valor y agregar líneas | «Valor fijado» y «Agregar línea» | 3.6 |
| 3.7 | Consolidar facturas a crédito | Almacenamiento y otros servicios en una sola factura | — |
| 3.8 | Consolidar cobros de contado | El grupo de cobros pagados y su PDF | — |
| 3.9 | Facturas y Archivadas | Pestañas, «Consolidadas», fila expandida y detalle | — |
| 3.10 | Pagos | Registrar, adjuntar comprobante y anular | 3.8 |
| 3.11 | Anular, refacturar y revisar alertas | Nota crédito, «Refacturar», «Descartar» y «Marcar como revisada» | 3.10, 3.11 |
| 3.12 | La tasa de la semana | Aviso, bloqueo y registro. También para Comercio Exterior | 3.9 |
| 3.13 | Facturas vencidas y bloqueo de salidas | Límite de crédito, mora y qué se bloquea | 3.12 |
| 3.14 | Reportes de Facturación | Cobros por servicio, por CPI, anual y póliza | 3.13 |

### Entrega B · 22 videos

**Serie 1 · Configuración y administración (8)**

| N.º | Título | Qué enseña | Octubre |
| --- | --- | --- | --- |
| 1.1 | Crear un usuario | Alta y roles | 1.1 |
| 1.2 | Gestionar una cuenta | Cambiar roles, restablecer la contraseña y desactivar | 1.2 |
| 1.3 | Terceros | Registrar, importar y bloquear salidas | 1.3 |
| 1.4 | Mercancía | Productos, tipos de mercancía, embalajes y unidades de carga | 1.4, 1.5 |
| 1.5 | Conductores, vehículos y motivos | Alta y corrección | 1.11 |
| 1.6 | Ubicaciones, ciudades y cuadrillas | Alta, importar ciudades y ubicación del sistema | 1.10, 1.12 |
| 1.7 | Prefijos, parámetros y tasa automática | Para qué sirve cada uno | 1.13 |
| 1.8 | Avisos y umbrales de alertas | Quién recibe cada aviso, correo y colores | — |

**Serie 2 · Tarifas y acuerdos (8)**

| N.º | Título | Qué enseña | Octubre |
| --- | --- | --- | --- |
| 2.1 | Clientes y acuerdos | La lista, la ficha y qué tarifa aplica | 2.1, 2.7 |
| 2.2 | Agregar un cliente | Los tres pasos: cliente, condiciones e importadores con retenciones | 3.1 |
| 2.3 | Agregar una tarifa | Fórmula, vigencia y simulador | 2.2, 2.5, 2.9 |
| 2.4 | Las fórmulas | Cuándo usar cada una, con la guía de la app | 2.3, 2.4, 2.6 |
| 2.5 | Modelos de tarifa | Crear un modelo y aplicarlo a varios clientes | — |
| 2.6 | Reajuste anual | Vista previa, un cliente o varios | 2.8 |
| 2.7 | Tarifas de servicios | Precio, IVA, mínimos y montacargas | 1.6, 1.7, 1.8, 1.9, 2.10 |
| 2.8 | Importar tarifas | Plantilla, vista previa y confirmación | — |

**Serie 0 · Introducción (6)**

| N.º | Título | Qué enseña | Octubre |
| --- | --- | --- | --- |
| 0.1 | Visión general | El recorrido del camión y el menú de cada rol | 0.1 |
| 0.2 | Entrar y manejar la contraseña | Iniciar sesión, cambiarla y qué hacer si se olvida | 0.2, 0.3 |
| 0.3 | La barra superior | Avisos, búsqueda por placa, ayuda, tema y Mi cuenta | 0.4 |
| 0.4 | Tablas, filtros y «Acciones» | Lo que funciona igual en toda la app | — |
| 0.5 | Escanear una etiqueta | Lector QR y ficha del depósito | — |
| 0.6 | Trazabilidad | Seguir un camión por etapas | 0.5 |

**Temas que salen:** órdenes de cargue, unidades de medida, activar y desactivar acuerdos, aprobar y enviar facturas, la TRM pendiente de la DIAN y la auditoría.

## 4. Índice del manual

| Cap. | Contenido | Entrega |
| --- | --- | --- |
| 1 | Primeros pasos: qué es el sistema, recorrido de la mercancía, roles, ingreso, barra superior, tablas y «Acciones» | B |
| 2 | Vigilancia | A |
| 3 | Báscula | A |
| 4 | Bodega | A |
| 5 | Comercio Exterior | A |
| 6 | Facturación, con el cálculo de los cobros | A |
| 7 | Tarifas y acuerdos, con las fórmulas y un ejemplo de cada una | B |
| 8 | Configuración y administración | B |
| 9 | Reportes: cuál usar, quién lo ve y dónde está | B |
| 10 | Corregir y anular: qué se puede corregir, quién lo hace y qué arrastra cada anulación | B |
| 11 | Qué hacer si…: mensajes frecuentes y su solución | B |
| 12 | Estados y glosario | B |
| 13 | Del sistema anterior al nuevo: qué fallaba, cómo se resolvió y qué se gana (§4.1) | B |

- Cada capítulo de rol sigue el orden de su serie de videos y empieza en página nueva, para poder imprimirlo solo.
- Para el capítulo 6 se aprovecha `capacitacion/guia-facturacion-wms.html`, contrastada con la rc.13.
- Los capítulos 9 a 13 se van armando durante la entrega A y se cierran en la B.

### 4.1. Capítulo 13 · Del sistema anterior al nuevo

**Partes:** resumen de una página; tabla «Antes / Ahora / Qué se gana» por área; capacidades nuevas; lo que cambió de forma; y cómo se comprobó.

**Defectos comprobados que entran en la tabla.** `L/` = `bodegas-legacy/`.

| Área | Antes | Ahora | Qué se gana | Respaldo del «antes» |
| --- | --- | --- | --- | --- |
| Facturación | El valor de cada factura se escribía a mano | Se calcula con la tarifa del cliente; si se cambia, queda registrado | Cobros iguales a lo pactado | `L/modulos/mod_facturacion/facturarciigo.php:291` |
| Facturación | Abrir la lista de depósitos por facturar borraba y volvía a crear los períodos sin facturar | Un proceso diario abre los períodos; consultar no cambia nada | Períodos estables | `…/listardepositosfacturar.php:326` |
| Facturación | Anular vaciaba el número, la fecha y el detalle, sin pedir motivo | La factura anulada se conserva, con su motivo, y se puede refacturar | Historia completa | `…/eliminarfactura.php:57` |
| Tarifas | Convenios en texto libre | 12 fórmulas con vigencia, simulador y reajuste anual | Una sola fuente para cobrar | `capacitacion/guia-facturacion-wms.html` |
| Datos | Una operación guardaba en varias tablas por separado; un corte podía dejarla a medias | Se guarda todo o no se guarda nada | Información completa | Ninguna transacción en el código propio de `L/`; RISK-004 |
| Numeración | El número de salida era «el último más uno»; dos personas a la vez podían recibir el mismo | El sistema reserva cada número | Sin números repetidos | `L/modulos/mod_salidas/registrarsalida.php:409-414` |
| Inventario | Varios límites de cantidad se revisaban solo en la pantalla | El servidor valida saldo y cantidad nacionalizada | No sale más de lo disponible | RISK-005; RN-034 y RN-036 |
| Control | No quedaba el valor anterior de cada cambio | Quedan el valor anterior, el nuevo, quién y cuándo | Se puede aclarar una diferencia | RISK-024; guía de Facturación |
| Accesos | No todas las páginas revisaban el permiso | Cada rol ve y hace solo lo suyo, y el servidor lo comprueba | Menos riesgo | RISK-001 a RISK-003 (en general, D27) |
| Portería | Bitácora manual | Ingreso y salida en pantalla, con la etapa de cada camión | Se sabe qué hay en planta | `D/contexto/contexto-negocio-wms-para-ia.md` |
| Uso | Los errores salían como mensajes técnicos y detenían la página; no se adaptaba al celular | Mensajes claros; Vigilancia y Bodega se usan en el celular | Menos llamadas a soporte | `die()` con el error de la base en 412 archivos de `L/`; ninguna página define `viewport` |

**La cifra del cotejo.** De 2.486 facturas de almacenamiento, 1.080 se pudieron comparar con el convenio escrito, y 433 (40 %) se apartaban más de un 5 %. En 142 de esas, el valor era una cifra digitada que se repetía. El manual aclara que **no equivale a dinero perdido**: también influyen mínimos de convenios anteriores y acuerdos que la hoja no recogía. En la prueba completa del sistema nuevo, las 12 facturas de cuatro depósitos dieron el valor esperado.

**Capacidades nuevas:** trazabilidad del camión por etapas, etiquetas con QR, guía verificable con QR, avisos por rol, alertas de demora en Bodega, montacargas con cobro, pagos y retenciones, bloqueo de salidas por mora, consolidación de facturas y tasa semanal automática.

**Lo que cambió de forma,** para que nadie lo busque: Colmotores no se migró y no hay portal para las agencias de aduanas; esa consulta la hace Comercio Exterior en «Ingresos por agencia».

**No se presentan como mejora,** porque el anterior también los tenía: control de abandono y prórrogas, levantes sin número repetido, listas de empaque, motivo al eliminar una salida y los ciclos de facturación.

**Al redactar:** cada fila se vuelve a comprobar contra la rc.15. La guía de Facturación no se copia tal cual: por ejemplo, dice que la mora bloquea báscula y montacargas, y desde `DEC-109` solo bloquea salidas.

## 5. Archivos

| Ruta | Cambio |
| --- | --- |
| `V/config.mjs`, `V/ambiente/` | Rutas de la app, el API, el `.env` y los guiones por variable, para trabajar desde `T/fuentes/`; versión visible en el pie |
| `V/siembra/` | Preparación de datos rehecha con las rutas de la rc.13; `tasaSemana()` común |
| `V/grabador/grabador.mjs` | `captura()` y los ajustes al menú «Acciones», las filas expandibles y los modales por pasos |
| `V/comprobar-textos.mjs` | Nuevo (D21) |
| `V/videos/*.mjs`, `V/titulos.json`, `V/pronunciacion.json`, `V/README.md` | Nuevos o al día |
| `D/videos/guiones/guiones-video-tutoriales.md`, `dataset-grabacion.md`, `inventario-cambios-guiones.md`, `generar_pdf.py` y el PDF | Versión 3.0 |
| `D/manuales/manual-usuario/` | Nuevo: capítulos, `img/` y `generar_manual.py` |
| `D/manuales/Manual_Usuario_WMS.pdf` | Regenerado |
| `Frontend/wms/app/features/help/` | Solo entrega B: textos y enlace al manual (D22), con su prueba |

Sin migraciones, sin cambios en el API y sin cambios de datos en staging.

## 6. Fases

Cada fase entrega los guiones, los videos y el capítulo de su módulo. El usuario los revisa y se corrige antes de cerrarla.

| Fase | Contenido | Sale cuando | Estado |
| --- | --- | --- | --- |
| V0 | Copias de trabajo, build de la rc.13, base de datos, preparación común, captura y comprobador. **Muestra:** el video 4.1 y su sección del manual en PDF | El usuario aprueba el aspecto de la muestra | Cerrada: el usuario aprobó la muestra el 2026-12-22 |
| V1 | Vigilancia (2 más) y capítulo 2 | §7 y revisión del usuario | Cerrada: aprobada por el usuario el 2026-12-22 |
| V2 | Báscula (12) y capítulo 3 | Ídem | Aprobada por el usuario el 2026-12-22 |
| V3 | Bodega (8) y capítulo 4 | Ídem | Aprobada por el usuario el 2026-12-22 |
| V4 | Comercio Exterior (14) y capítulo 5 | Ídem | Hecha y aprobada por el usuario el 2026-12-22 |
| V5 | Facturación (14) y capítulo 6; cierre de la entrega A | Ídem, y fusión autorizada | Hecha y aprobada por el usuario el 2026-12-22; entrega A fusionada en `develop` ese día (FE `521a1747`) |
| V6 | Con la rc.15 lista: ensayo de los 51 y regrabación de lo que cambió | Los 51 pasan sobre la rc.15 | Hecha el 2026-12-23 |
| V7 | Tarifas (8), Configuración y administración (8), y capítulos 7 y 8 | Ídem V1 | Hecha y aprobada por el usuario el 2026-12-23 |
| V8 | Introducción (6), capítulos 1 y 9 a 13, PDF completo y cambio en `/ayuda`; cierre de la entrega B | Ídem, y fusión autorizada | Hecha y aprobada por el usuario el 2026-12-23. Entrega B fusionada en `develop` (FE `f5aca704`) |
| V9 | Publicación: bucket (usuario), subida, despliegue y prueba de `/ayuda` | Un video y el manual abren desde staging | Hecha el 2026-12-23: archivos subidos y `v1.0.0-rc.16` en staging, con autorización del usuario |

V1 a V5 van en ese orden porque cada módulo usa los datos que prepara el anterior.

## 7. Control de calidad

**Por video:**
1. `producir` termina sin errores: cada texto del guion apareció en pantalla.
2. Hoja de revisión con un fotograma por paso: sin mensajes de error, sin textos en inglés y sin datos reales.
3. La narración coincide con lo que se ve y con los subtítulos.

**Por capítulo:**
1. El comprobador de textos no deja pendientes sin revisar.
2. Cada tarea trae sus siete partes (D16) y las capturas se leen en el PDF impreso en carta.
3. Las reglas de negocio se contrastan con `D/contexto/decisiones.md` y el código de la etiqueta, no con los manuales viejos.

**Si aparece un defecto de la app:** se registra como `DEF-*`, se informa y no se corrige en este frente. El video muestra el comportamiento real o espera la corrección, según decida el usuario.

**Capítulo 13:** cada «antes» tiene su respaldo, cada «ahora» se ve en la versión documentada, y el usuario lo aprueba antes de entregarlo al cliente.

## 8. Riesgos

| # | Riesgo | Qué se hace |
| --- | --- | --- |
| R1 | f10 u otro ajuste cambia pantallas ya grabadas | D5: ensayo completo sobre la rc.15 y regrabación de lo afectado |
| R2 | f10 usa la misma máquina, Docker y puertos | Copias aparte (D19), bases `wms_grabacion*` y puertos propios; si están ocupados, 5292 y 3092 |
| R3 | La preparación de datos cuesta más de lo previsto, sobre todo en Facturación | V0 deja la base común; cada fase agrega lo de su módulo |
| R4 | Cambio de año en medio de la grabación | D9: la narración no dice números ni fechas |
| R5 | La clave de Azure está configurada, pero no se ha probado desde octubre | Se prueba en V0. Si falla, el usuario la renueva; los guiones, los ensayos y el manual siguen |
| R6 | Las capturas hacen pesado el repo de documentos | JPEG de calidad 85 y a lo sumo 15 MB en total |
| R7 | El cliente lee la comparación como una acusación o como dinero perdido | D25 a D27, y revisión del usuario antes de entregarla |

## 9. Fuera de alcance

- Corregir defectos o cambiar pantallas de la app, salvo D22.
- Videos o capítulo para el Auditor.
- Los reportes impresos del cliente y los correos.
- Traducir, grabar con voz humana o publicar en YouTube.
- Videos en el celular.

## 10. Lo que hace el usuario

| Cuándo | Qué |
| --- | --- |
| Al cerrar V0 | Aprobar el aspecto de la muestra |
| Al cerrar V1 a V5, V7 y V8 | Revisar los videos y el capítulo |
| Al cerrar cada entrega | Autorizar la fusión en `develop` |
| En V9 | Crear el bucket (1 USD al mes según la guía de octubre; confirmar el precio), guardar su clave en `Frontend/wms/.env` y autorizar la subida y el despliegue |

## 11. Registro de ejecución

| Fase | Fecha | Commits | Notas |
| --- | --- | --- | --- |
| V0 | 2026-12-22 | FE `s12/videos-manual`; docs, este commit | Video 4.1 (1:15, con voz) y su sección del manual (`T/salida/entregables/` y `T/salida/muestra-manual-vigilancia.pdf`). Herramientas adaptadas a la rc.13, con la siembra común nueva, las capturas del manual y el comprobador de textos. Los guiones pasan a la versión 3.0; la 2.0 queda en `D/archivo/videos/`. `Manual_Usuario_WMS.pdf` y el PDF de guiones no se reemplazan todavía |
| V1 | 2026-12-22 | FE `s12/videos-manual`; docs, este commit | Videos 4.2 y 4.3, y capítulo 2 completo (`T/salida/manual-capitulo-2-vigilancia.pdf`). La sección 2.1 corrige un dato de la muestra: en el Historial se corrige con el lápiz, no con un menú «Acciones». Hallazgo: `DEF-F11-050` (Vigilancia deja salir un camión pesado y sin cobrar), sin corregir en este frente |
| V2 | 2026-12-22 | FE `s12/videos-manual`; docs, este commit | Videos 5.1 a 5.12 y capítulo 3 completo (`T/salida/manual-capitulo-3-bascula.pdf`). El 5.6 va sin unidades de carga: en la rc.13 no se registran en Báscula. El manual viejo de báscula pasó a `D/archivo/manuales/` (D18). Hallazgo: `DEF-F11-051` (la nota del repesaje menciona un motivo que ya no se pide), sin corregir en este frente |
| V3 | 2026-12-22 | FE `s12/videos-manual`; docs, este commit | Videos 6.1 a 6.8 y capítulo 4 completo (`T/salida/manual-capitulo-4-bodega.pdf`). En el 6.8 solo se ven anuladas las recepciones: el historial de Salidas de Bodega no muestra las salidas canceladas. Hallazgo: `DEF-F11-052` (una recepción anulada muestra una diferencia que no hubo), sin corregir en este frente |
| V4 | 2026-12-22 | FE `s12/videos-manual`; docs, este commit | Videos 7.1 a 7.14 y capítulo 5 completo (`T/salida/manual-capitulo-5-comercio-exterior.pdf`). La siembra usa los formatos de impresión de staging (`V2`, con QR). Hallazgos: `DEF-F11-053` («Ingresos por producto» no traía resultados), `DEF-F11-054` («Ajustar cantidad» guardaba, pero decía que falló) y `DEF-F11-055` («Contado» mostraba lo declarado), corregidos ese día por pedido del usuario en `s12/ajustes-defectos-053-055` (FE `18bebd9c`, BE `4ebcad30`), aparte de este frente, y fusionados en `develop` el mismo día (FE `c15e5346`, BE `6f96aebe`), sin staging. El 7.4 y el 7.14 se grabaron con esa corrección sobre la rc.13: no deben publicarse antes de que llegue a la versión que use el cliente |
| V5 | 2026-12-22 | FE `s12/videos-manual`; docs, este commit | Videos 3.1 a 3.14 y capítulo 6 completo (`T/salida/manual-capitulo-6-facturacion.pdf`). Con ellos están los 51 videos de la entrega A. El manual viejo de Facturación pasó a `D/archivo/manuales/` (D18). El 3.1 y la sección 6.1 explican los períodos y las fórmulas según el código, no según los avisos de pantalla. Hallazgos: `DEF-F11-056` (el aviso de depósitos sin tipo dice que no inician período, y sí lo inician) y `DEF-F11-057` («días en bodega» cuenta los días del período abierto), triviales y sin corregir en este frente. El aviso del 056 se ve en el 3.5, pero la narración no lo repite: si se corrige, hay que regrabar ese video. Con la aprobación del usuario, la entrega A (`s12/videos-manual`) quedó fusionada en `develop` el mismo día (FE `521a1747`), sin publicar videos |
| V6 | 2026-12-23 | FE `s12/videos-manual`; docs, este commit | Los 51 videos de la entrega A pasan el ensayo sobre la `v1.0.0-rc.15`. Cambió el contenido de 12 y se regrabaron: 3.1, 3.2, 3.4, 3.5, 3.6, 3.7, 3.11 y 3.12 (la lista de Almacenamiento dice «Período: N días»), 5.5 y 5.9 (la nota del repesaje), 5.10 y 6.8 (una recepción anulada ya no muestra diferencia). Se cambiaron sus capturas y los textos de las secciones 6.2 y 6.5. También se corrigió la 6.13: el bloqueo por cartera es automático, pero hay otro que se pone a mano (sección 8.3). El usuario pidió encadenar V7 y V8 sin esperar («cuando termines V6, sigue con V7»; «cuando termines V7, sigue con V8») |
| V7 | 2026-12-23 | FE `s12/videos-manual`; docs, este commit | Videos 2.1 a 2.8 y 1.1 a 1.8, sobre la `v1.0.0-rc.15`, con los capítulos 7 (`T/salida/manual-capitulo-7-tarifas.pdf`) y 8 (`T/salida/manual-capitulo-8-configuracion-administracion.pdf`). Las plantillas de Excel de los videos 1.3 y 2.8 se descargan del sistema y se llenan con datos de ejemplo. Hallazgo: `DEF-F11-059` («Bloqueado hasta» no reactiva la cuenta cuando pasa la fecha), sin corregir en este frente; la sección 8.2 explica qué hacer |
| V8 | 2026-12-23 | FE `s12/videos-manual` (`eaf5359d`); docs, este commit | Videos 0.1 a 0.6 y capítulos 1 y 9 a 13. Con ellos están los 73 videos (77 min, 385 MB) y el manual completo: `D/manuales/Manual_Usuario_WMS.pdf`, 197 páginas, que reemplaza el de julio. PDF de guiones regenerado. D22 hecho y probado en local con el catálogo completo: 73 videos disponibles, búsqueda, reproducción, enlace «Manual de uso (PDF)» y vista de celular. Las tres listas de videos desactualizados pasan a `D/archivo/videos/`. Aprobada por el usuario el 2026-12-23 y fusionada en `develop` ese día (FE `f5aca704`), sin publicar ni desplegar |
| Ajuste previo a V9 | 2026-12-23 | FE `931a632d`, en `develop` el mismo día (`28afca50`); docs `0236d6b` | Decisión del usuario: la Ayuda publica el manual **sin el capítulo 13**, porque se abre sin iniciar sesión y ese capítulo es para la gerencia. `generar_manual.py --publico` deja el PDF (193 páginas) en `T/salida/Manual_Usuario_WMS_publico.pdf`, fuera de git, y `npm run catalogo` toma ese. El completo sigue en `D/manuales/Manual_Usuario_WMS.pdf` |
| V9 · subida | 2026-12-23 | BE `7c0bb847` en `s12/ayuda-region`; FE `5decd51f` en `s12/videos-manual`; docs, este commit | Bucket `wms-ayuda-videos` creado por el usuario en `us-east-2` (en `us-east-1` Lightsail respondía «Bucket is not ready yet»). Con su autorización se subieron 148 archivos (395 MB): 73 videos, 73 subtítulos, el manual sin el capítulo 13 y el catálogo. Comprobado sin clave: los 148 responden con su tipo, tamaño y huella, se puede adelantar un video, y listar o escribir da 403. Las guías quedan con la región nueva |
| V9 · despliegue | 2026-12-23 | BE `d09d78b1`, FE `636edcd0` (`v1.0.0-rc.16`); docs, este commit | `/ayuda` en staging con los 73 videos y el manual sin el capítulo 13. Registro: `planes/sprint-12/despliegues/registro-despliegue-rc16-2026-12-23.md`. **Con esto termina el plan** |
| Repaso de la rc.20 | 2026-12-28 | FE `0b1f8ba8` en `ac/ayuda-rc20`; docs, este commit | A pedido del usuario. Regrabados sobre la `v1.0.0-rc.20` el 4.3 y el 5.10 (motivo opcional, `DEC-132`) y el 6.6 (Inventario sin filtros, `DEC-134`), con sus tres capturas. El 5.10 no estaba en la lista: decía que el sistema pide un motivo. Otros 26 videos que pasan por pantallas cambiadas se ensayaron sobre la rc.20, y sus capturas no cambian. Manual completo y público (195 páginas) y PDF de guiones regenerados. Publicado el 2026-12-28 con la aprobación del usuario: 8 archivos (23,4 MB) en el bucket; los tres videos, el manual y el catálogo se descargaron de la dirección pública y son idénticos a los locales. Rama fusionada en `develop` (FE `91e92802`). Sin redesplegar |
| Repaso de la rc.21 | 2026-12-29 | FE `f64d6390` en `ac/ayuda-rc21`; docs, este commit | A pedido del usuario (`DEC-135`). Regrabados sobre la `v1.0.0-rc.21` el 4.1 (hora de llegada escrita a mano, 1:24) y el 7.10 («Editar guía» y lo que ve quien lee el QR del papel anterior, 1:36), con sus capturas y tres nuevas: `4.1-hora`, `7.10-editar-guia` y `7.10-qr-corregida`. El ambiente de grabación emite ahora la guía con QR, como en staging. Otros seis videos que pasan por esas pantallas (3.13, 4.3, 6.5, 7.7, 7.8 y 7.9) se ensayaron sobre la rc.21, y sus capturas no cambian. Manual completo (202 páginas) y público (198), y PDF de guiones, regenerados. Publicado el 2026-12-29 con la aprobación del usuario: 6 archivos (21,1 MB) en el bucket, descargados de la dirección pública e idénticos a los locales; los dos videos y el manual se ven en `/ayuda` de staging. Rama fusionada en `develop` (FE `2153defd`). Sin redesplegar |
