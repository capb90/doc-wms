# Guía de pruebas para operarios — WMS Bodegas Asociadas (staging, fase 2)

> **Fecha:** 09/12/2026. Reemplaza la guía del 27/10/2026: staging se recreó con la fase 2 el 08/12/2026 (`DEC-106`, informe `planes/sprints-anteriores/migracion-staging/resultados/informe-despliegue-final-f4-2026-12-08.md`) y se dejó listo el 09/12/2026 (informe de F5).
> **Código en staging:** Backend `develop` `f1b9f98e` (47 migraciones) · Frontend `develop` `2c007c1`.
> **Para quién:** los operarios de Vigilancia, Báscula, Bodega, Comercio Exterior y Facturación, y el administrador que los acompaña.
> **Objetivo:** que cada persona pruebe su trabajo diario en el sistema nuevo, sin ayuda, y anote lo que no funcione o no entienda.
> **Léala con** la nota de cambios `manuales/nota-operarios-fase-2-2026-12-09.md`.

## 1. Cómo entrar

- **Dirección de la aplicación:** <https://app.100-60-89-139.sslip.io>
- **Usuario:** el de su rol, en la tabla de abajo.
- **Contraseña:** se la entrega el administrador en persona. No va en esta guía ni se envía por chat. No la comparta.
- **Primer ingreso:** el sistema **no** le pide cambiarla: las cuentas se crearon así a propósito. Si quiere cambiarla, use **Mi cuenta**.
- **Su menú muestra solo lo de su rol.** Si una cuenta tiene dos o tres roles, ve los menús de todos.

| Rol | Usuario | Qué ve en el menú |
|---|---|---|
| Vigilancia | `operario.vigilancia` | Vigilancia |
| Báscula | `operario.bascula` | Báscula y Vigilancia (tiene los dos roles) |
| Bodega | `operario.bodega` | Bodega |
| Comercio Exterior | `operario.comext` | Comercio Exterior, Báscula y Bodega (tiene los tres roles) |
| Facturación | `operario.facturacion` | Facturación y sus reportes |

Todos ven además **Notificaciones**, **Trazabilidad**, el lector de etiquetas (el ícono del código QR en la barra superior) y **Mi cuenta**.

## 2. Avisos importantes (léalos antes de empezar)

1. **Los datos vienen del sistema anterior, de junio de 2024.** Están los clientes, agencias, transportadoras, vehículos, conductores, productos y los **128 depósitos vivos** con sus levantes. Para las pruebas se simuló un corte el **07/12/2026**: la facturación de los depósitos migrados arranca el **08/12/2026**. **No use estos datos para operar de verdad** ni para responder a clientes.
2. **No hay camiones en planta, pesajes, salidas ni facturas pagadas.** Todo lo que vea de ahí en adelante lo crearon ustedes.
3. **Los datos de Facturación son simulados** (`DEC-106`, D20):
   - los terceros que no tenían número de documento llevan uno inventado que empieza por **`99000…`** (NIT) o **`99900…`** (cédula);
   - las retenciones tienen porcentajes de prueba: retención en la fuente 4 %, ReteICA 0,7 % y ReteIVA 15 %.

   Los datos reales llegan antes de producción. Si ve un número que empieza así, es de prueba.
4. **106 depósitos migrados no tienen cliente o tipo de mercancía.** No empiezan período de almacenamiento hasta que Comercio Exterior o Facturación se los asignen. Facturación ve el aviso arriba de **Pendientes**, con el botón **«Ver depósitos»**.
5. **Un depósito migrado con tarifa «Por vehículo» factura el mínimo** de Importación, $ 257.600 con IVA, y la línea trae una **advertencia**. Ver §9.
6. **La tasa de la semana, los prefijos y los umbrales de alertas** los fijó el administrador en pantalla. La tasa de la semana del 08 al 14/12/2026 es $ 3.487,30. La consulta automática de la TRM está **apagada** en staging.
7. **El Centro de ayuda (`/ayuda`) no tiene videos.** Los videos eran de la versión anterior y se retiraron. La lista de lo desactualizado está en `archivo/videos/videos-desactualizados-fase-2-2026-12-09.md`.
8. **Cuando invente un documento** (carta porte, manifiesto, número de levante, N.º SIIGO, referencia de pago), **use el prefijo `PRAC-`**. Ejemplo: `PRAC-CP-0001`.
9. **Si olvida su contraseña,** pídale al administrador que se la restablezca.

## 3. Cómo reportar un problema

Cada vez que algo falle, se vea raro o no sepa qué hacer, anote:

| Dato | Ejemplo |
|---|---|
| **Pantalla** (el título o el menú) | Báscula → Proceso de pesaje |
| **Hora** | 10:35 |
| **Usuario** | `operario.bascula` |
| **Qué hizo** | Escogí el camión y di clic en «Guardar» |
| **Qué esperaba** | Que pasara al cobro |
| **Qué pasó** | Salió el mensaje «…» y no avanzó |
| **Captura de pantalla** | Adjúntela si puede |

Envíe el reporte **por WhatsApp al responsable de las pruebas**. Las dudas que ya tenemos para ustedes están en `planes/sprints-anteriores/migracion-staging/resultados/preguntas-operarios-fase-2-2026-12-09.md`: si sabe la respuesta de alguna, dígala.

## 4. Tarifas vigentes en staging (2026)

- **Báscula:** $ 26.000 con IVA ($ 21.848,74 + $ 4.151,26).
- **Guía de salida:** $ 12.000 con IVA ($ 10.084,03 + $ 1.915,97).
- **Papelería, software y comunicaciones:** $ 15.000 con IVA, en la factura de almacenamiento de cada período.
- **Montacargas** (valor base, sin IVA): tractomula $ 220.000, doble troque $ 150.000, sencillo $ 140.000, turbo $ 110.000 y guacal o estiba $ 40.000.
- **Almacenamiento:**
  - Importación: 0,3 % del valor de la mercancía, con mínimo de $ 257.600 + papelería;
  - Exportación y Depósito por Inspección: $ 168.000 por vehículo;
  - perecederos: $ 4.700 por tonelada, con mínimo de $ 55.000;
  - granos: $ 15 por kilo; tanqueros: $ 291.200.

  Los clientes con acuerdo tienen su propia tarifa.

---

## 5. Vigilancia (`operario.vigilancia`)

**Su trabajo:** registrar la entrada y la salida de los camiones. **Usted abre las pruebas de todos:** cada camión que registre es el que usarán Báscula, Bodega y Comercio Exterior.

### Paso a paso

1. **Registre los camiones de los demás.** En **Vigilancia → Ingreso**, escriba la **placa** de un vehículo migrado, escoja el **motivo** y, si quiere, una observación **«PRÁCTICA vigilancia»**. Registre al menos:
   - un camión con motivo **«Solo bascula»**;
   - un camión con motivo **«Descargue mercancia importacion»**;
   - un camión con motivo **«Cargue mercancia importacion»**, para una salida.
   - **Debería ver:** el mensaje verde «… ingresó a las …», el camión en **«Movimientos de hoy»** y en **«En planta ahora»**.
2. **Pruebe el bloqueo de doble ingreso.** Intente registrar otra vez una placa que ya está en planta.
   - **Debería ver:** un aviso de que el vehículo ya tiene un ingreso abierto.
3. **Registre un vehículo nuevo** con una placa inventada que empiece por `PRAC`, por ejemplo **PRAC01**.
4. **Registre la salida.** En **Vigilancia → Salida**, busque el camión, use **«Registrar salida»** y luego **«Confirmar salida»**.
   - **Debería ver:** que el camión sale de la lista y aparece en **Vigilancia → Historial**.

### Para explorar por su cuenta
- **Historial:** filtre por fecha y por placa.
- **Salida** con el filtro de días en planta.
- **Corrección de un ingreso** (placa o motivo) mientras el camión no tenga servicio en báscula.

---

## 6. Báscula (`operario.bascula`)

**Su trabajo:** tomar el camión de la cola, registrar los documentos y las cantidades, cobrar y pesar. Su cuenta también tiene Vigilancia.

### Paso a paso

**A. Solo pesaje**
1. Entre a **Báscula → Proceso de pesaje**.
   - **Debería ver:** la cola con las pestañas **Todos, Sin iniciar, Por pesar, Por cobrar y Por repesar**.
2. En el camión de «Solo bascula», use **«Atender» → «Solo pesaje»**.
3. **Cobro:** escoja a quién se cobra (tercero registrado, conductor del vehículo, persona no registrada o consumidor final), el modo (**Pago inmediato** o **Pendiente por facturar**) y el método (efectivo o transferencia).
   - **Debería ver:** $ 26.000.
4. Registre el peso e imprima el **tiquete**.
   - **Debería ver:** un tiquete `2026T…`.

**B. Importación nueva (entrada)**
1. En el camión de «Descargue mercancia importacion», use **«Atender» → «Entrada»**.
2. **Registro:**
   - transportadora, país y conductor (búsquelo por nombre o documento; si no existe, créelo con **«+»**);
   - el documento: carta porte **`PRAC-CP-0001`** y el **manifiesto** `PRAC-MAN-0001`;
   - la mercancía, la cantidad, el **P. indicador** y el **P. manifiesto**.
3. **Cobre** la báscula.
   - **Debería ver:** un depósito nuevo `2026BA…` en Borrador y que Comercio Exterior recibe el aviso.
4. **Repesaje:** cuando el camión vuelva vacío, en la pestaña **Por repesar** use **«Continuar»** y registre la tara.
   - **Debería ver:** «El ciclo quedó completo» y el neto de la mercancía.

**C. Salida**
1. Cuando Comercio Exterior haya emitido la salida con su guía (§8, paso 4), en el camión de «Cargue mercancia importacion» use **«Atender» → «Salida»**.
   - **Debería ver:** en el bloque «Salida de mercancía» la salida `2026SM…` con su guía `2026S…`.
2. Registre el **peso del vehículo vacío** y cobre.
3. Cuando Bodega cargue, registre el **repesaje** con el camión cargado.

### Para explorar por su cuenta
- **Editar un ciclo completo** y cambiar un peso, con motivo: le llega un correo al administrador («Modificación de peso o repesaje»).
- **Un segundo camión con la misma carta porte** `PRAC-CP-0001`.
- **Exportación** o **Depósito por inspección**, con una carta porte `PRAC-…`.
- **Entradas, Salidas y Solo báscula** (historiales) y el **reporte de báscula**.

---

## 7. Bodega (`operario.bodega`)

**Su trabajo:** recibir la mercancía, registrar el montacargas, ejecutar las salidas y revisar el inventario.

### Paso a paso

1. **Recepción.** En **Bodega → Entradas → Recepción**, abra el depósito nuevo (`2026BA…`, carta porte `PRAC-CP-0001`).
   - Registre la **cantidad contada**, la **ubicación**, una observación y la **firma**.
   - **Debería ver:** la recepción guardada. Si lo contado difiere de lo declarado, Comercio Exterior recibe un aviso.
2. **Montacargas.** En **Bodega → Montacargas**, registre un uso para ese depósito con su horómetro inicial y final, y abra el cobro.
   - **Debería ver:** la tarifa del tipo de vehículo; para tractomula, $ 220.000.
3. **Salida.** En **Bodega → Salidas → Órdenes de salida**, abra la salida que emitió Comercio Exterior (icono de la columna «Acciones»).
   - **Debería ver:** «Guía de salida … vigente. Verifíquela con el conductor antes de iniciar.» y el stock disponible.
   - Use **«Cargar todo»** o escriba la cantidad, capture la **firma del conductor** y use **«Ejecutar salida»**.
   - **Debería ver:** «Salida … ejecutada · N cargado».
4. **Inventario.** En **Bodega → Inventario**, busque el depósito y compare el saldo antes y después.

### Para explorar por su cuenta
- **Novedades**, los **historiales** de recepción y de salidas, y el **inventario general**.
- **El lector de etiquetas** (icono QR de la barra): escanee la etiqueta impresa de un depósito y abra su ficha.

---

## 8. Comercio Exterior (`operario.comext`)

**Su trabajo:** ser dueño del depósito: completarlo, confirmarlo, imprimir sus documentos, registrar levantes y emitir las salidas con su guía. Su cuenta también tiene Báscula y Bodega.

### Paso a paso

1. **Depósito nuevo.** En **Comercio Exterior → Depósitos → Importación**, abra el `2026BA…` (carta porte `PRAC-CP-0001`). El depósito tiene seis etapas: **Entradas, Datos principales, Bodega, Amparados, Levantes y Salidas**.
   - En **Datos principales**, complete la fecha del documento, el **manifiesto DIAN** y su fecha, el **cliente**, el **tipo de mercancía**, el **importador**, la **agencia de aduanas** y el valor. Use **«Guardar»**.
   - En **Acciones**, use **«Confirmar»**. Si falta algo, el sistema lo dice.
   - **Debería ver:** el estado «Confirmado» y que Facturación ve su período de almacenamiento en Borrador.
2. **Documentos.** En **Acciones**: **«Imprimir etiqueta del depósito»**, **«Imprimir tarjeta por vehículo»** y **«Descargar PDF del depósito»**.
3. **Levante.** En la etapa **Levantes**, complete el número de levante y de aceptación (el sistema propone el prefijo), la fecha, el valor en aduanas en USD, la cantidad y el peso. La tasa es la de la semana.
   - **Debería ver:** al cubrir toda la cantidad, el depósito pasa a «Nacionalizado».
4. **Salida con guía.** En **Comercio Exterior → Salidas → «Nueva salida»**:
   - el tipo (**por tiquete de entrada**, **global** o **por número de depósito**);
   - el depósito y la cantidad que sale (**«Sacar todo»** saca el saldo);
   - el vehículo de «Cargue mercancia importacion», el conductor y la ciudad de destino;
   - la orden del cliente es opcional; las observaciones se imprimen en la guía.

   Use **«Confirmar y emitir guía»**, revise el cobro de la guía y quién la firma, y confirme.
   - **Debería ver:** la salida `2026SM…` «Confirmada» y la guía `2026S…` con su cobro de $ 12.000.

### Para explorar por su cuenta
- Un depósito migrado **nacionalizado y con saldo**: una salida por una parte del saldo.
- **Abandono y prórrogas**, **Levantes**, **Listas de empaque** y los **reportes de Aduana**.
- **Planilla de envío** y **Anular** desde Acciones (en un depósito de práctica).

---

## 9. Facturación (`operario.facturacion`)

**Su trabajo:** revisar lo pendiente por facturar, digitar el N.º SIIGO al facturar y registrar los pagos.

### Paso a paso

1. **Pendientes.** En **Facturación → Pendientes**, revise las cuatro pestañas: **Báscula**, **Guía de salida**, **Montacargas** y **Almacenamiento**. Cada registro muestra su estado, por ejemplo «Pagada sin N.º SIIGO» o «Período en curso».
2. **Facturar un cobro de contado.** Abra un tiquete o una guía «Pagada sin N.º SIIGO» y use **«Facturar»**. Escriba el N.º SIIGO **`PRAC-FE-0001`** y una observación.
   - **Debería ver:** «Factura PRAC-FE-0001 facturada.» y que el registro sale de Pendientes. Los valores de una factura de contado ya pagada no se modifican.
3. **Almacenamiento del depósito nuevo.** En la pestaña **Almacenamiento**, abra el `2026BA…`.
   - **Debería ver:** el período en Borrador, con la línea de almacenamiento y la de papelería.
4. **El depósito «Por vehículo».** Busque el **2024BA00091** y abra **«Facturar»** (no hace falta facturarlo).
   - **Debería ver:** la línea «Almacenamiento (valor mínimo)» por $ 257.600 y, en el detalle, la **advertencia**: no hay precio configurado para la mercancía y se facturó el mínimo de Importación. Si no corresponde, el valor se corrige a mano en cada período.
5. **Depósitos sin tipo.** En el aviso de arriba, use **«Ver depósitos»**, escoja uno y asígnele el tipo de mercancía.
   - **Debería ver:** «Guardado · factura del período recalculada», el contador baja de 106 a 105 y el depósito aparece en Almacenamiento con su período en Borrador.
6. **Pago.** En **Facturación → Pagos**, registre un pago por transferencia con referencia `PRAC-PAGO-0001` a una factura a crédito.

### Para explorar por su cuenta
- **Facturar en grupo** desde Báscula o Guía de salida.
- **Facturas** y **Archivadas**; las **retenciones** de un cliente con datos simulados.
- **Clientes y acuerdos**, **Modelos de tarifa** y **Tarifas de servicios** (solo mirar).
- Los reportes **Cobros por servicio**, **Facturación por CPI** y **Facturación anual**.

---

## 10. Medición de tiempo en báscula (PRF-002)

**Qué se mide:** cuánto tarda el operario de báscula en registrar un camión. El sistema anterior lo hacía en unos **30 segundos**.

**Criterio:** registro en báscula en **30 s o menos**.

**Quién:** el operario de báscula (`operario.bascula`), con el responsable de las pruebas, que toma el tiempo.

**Escenario:** **un camión del propio operario:** `operario.bascula` también tiene Vigilancia, así que registra él mismo el ingreso del camión que va a medir, con un **vehículo migrado** y motivo «Descargue mercancia importacion». Los terceros y el producto deben existir en el sistema.

**Cómo medir:**
1. **Ensayo:** el operario practica primero con otro camión para conocer la pantalla.
2. **F3-REG-024 · tiempo del registro:** el cronómetro arranca al usar **«Atender» → «Entrada»** en la cola y para al **guardar** el registro mínimo (documento, manifiesto, terceros y un producto con cantidades). Use la carta porte `PRAC-CP-PRF1`.
3. **F3-PES-015 · tiempo hasta el primer peso:** la misma medición, pero el cronómetro para cuando **queda registrado el primer peso** (incluye el cobro).
4. **Repeticiones:** si se puede, repita con otro camión que registre él mismo, con la carta porte `PRAC-CP-PRF2`.

| Intento | Fecha y hora | Camión | Carta porte | F3-REG-024: hasta guardar (s) | F3-PES-015: hasta el primer peso (s) | ¿≤ 30 s? | Clics o pasos que estorbaron |
|---|---|---|---|---|---|---|---|
| 1 | | | PRAC-CP-PRF1 | | | | |
| 2 | | | PRAC-CP-PRF2 | | | | |
| 3 | | | | | | | |

Entregue la tabla al responsable de las pruebas para el informe.

---

## 10 bis. Ajustes de la demo a Facturación (desde la versión 1.0.0-rc.1)

> Rige desde el próximo despliegue (`DEC-109` y `DEC-110`); la versión se ve en el pie de la página. Cambios explicados en la nota `manuales/nota-operarios-fase-2-2026-12-09.md`.

**Facturación (`operario.facturacion`)**
1. **Unir cobros.** En **Pendientes → Almacenamiento**, abra «Facturar» de un período de un cliente que tenga además una guía o un montacargas a crédito. En **«Incluir otros cobros del cliente»**, marque la guía y el montacargas.
   - **Debería ver:** una sola factura con todas las líneas y sus retenciones; las unidas salen de Pendientes; en **Facturas** es una fila, en la pestaña **«Consolidadas»**.
2. **Retenciones en una guía a crédito.** Facture una guía a crédito sola: las retenciones vienen cargadas; quite una.
   - **Debería ver:** el total baja en esa retención.
3. **Grupo de contado.** En **Pendientes**, use **«Facturar en grupo»** con una báscula y una guía de contado pagadas de días distintos; pruebe el filtro por día.
   - **Debería ver:** una sola fila en **Archivadas** con el total del grupo.
4. **Papelería.** Abra el período de un depósito nuevo y el de una renovación.
   - **Debería ver:** la papelería solo en el primero.
5. **Clientes y acuerdos.** Use **«Agregar cliente»**: tres pasos, con el «Facturar a» general en el segundo y un importador con su «Facturar a» en el tercero. Abra el ⚙ de un cliente y cambie el «Facturar a» de un importador en la tabla.
   - **Debería ver:** el general en la columna «Facturar a» de la lista; ninguna «Preferencia de factura».

**Comercio Exterior y Bodega**
1. **Bloqueo de salidas.** Con un cliente que supere su límite de crédito, cree una salida de su depósito.
   - **Debería ver:** el aviso en «Nueva salida»; al confirmar, el mensaje con el motivo. Los cobros de báscula de ese cliente sí pasan.
2. **Altas rápidas.** En la recepción directa (Bodega), cree un producto y su embalaje con «+»; en las ubicaciones del producto, cree una ubicación.

---

## 11. Para el administrador: volver a empezar

El respaldo **«listo para operarios fase 2»** es el punto de restauración para repetir las pruebas desde cero (`DEC-106`, D16):
- base: **`/opt/wms/backups/2026/12/wms_20261208_190803_e69a583e.dump`** (SHA-256 `bed83e1c…71bd`);
- archivos: **`uploads_20261208_190803_e69a583e.tar.gz`**, vacío;
- corrida `e69a583e` del 08/12/2026 a las 19:08.

El respaldo es de antes de la migración 47 (`AddWeeklyRateAutoFetch`): **después de restaurarlo hay que correr `deploy-staging.sh migrate`** para volver a 47. Así se hizo el 09/12/2026 (informe de F5).

Restaurarlo **borra todo lo que hicieron los operarios después**, incluidas las contraseñas que hayan cambiado: vuelven a las del respaldo. Restaurar requiere la aprobación del responsable de staging.

Pasos, siguiendo `Backend/wms-api/deploy/staging/README.md` («Restauración»):

1. **Respaldo previo** de lo que hay (Administración → Respaldos), por si hiciera falta volver.
2. **Detenga el API:** `cd /opt/wms/deploy && docker compose -f compose.staging.yaml stop wms-api`.
3. **Restaure la base** (la carpeta de respaldos pide `sudo`):
   ```bash
   sudo cat /opt/wms/backups/2026/12/wms_20261208_190803_e69a583e.dump \
     | docker exec -i wms-staging-postgres-1 sh -c 'pg_restore --clean --if-exists --no-owner -U "$POSTGRES_USER" -d "$POSTGRES_DB"'
   ```
4. **Migre**, desde el equipo del administrador: `bash scripts/deploy-staging.sh migrate` en `Backend/wms-api` (debe decir «Migraciones aplicadas: 47»).
5. **Archivos subidos:** el tar de `e69a583e` está vacío. Si los operarios subieron fotos o soportes, mueva el contenido de `/opt/wms/data/uploads` a otra carpeta, sin borrarlo.
6. **Arranque el API:** `docker compose -f compose.staging.yaml start wms-api`. Revise el log y corra `bash scripts/deploy-staging.sh smoke`.
7. **Compruebe los conteos** con `db_legacy/trabajo/despliegue-final/herramienta/conteos-referencia.sql`, en solo lectura, contra `db_legacy/trabajo/despliegue-final/evidencias/staging/f5/restauracion-conteos-referencia.txt`.

**Una contraseña olvidada sin restaurar nada:** Administración → Usuarios → el usuario → restablecer contraseña.
