# 8 · Configuración y administración

Aquí se crean las cuentas de las personas y las listas que usan las demás pantallas: terceros, productos, vehículos, ubicaciones y otras. También se decide quién recibe cada aviso.

Las cuentas, los avisos, los umbrales y los parámetros son solo de Administración. Los prefijos los administran Administración y Comercio Exterior. Las demás listas las pueden cambiar también Comercio Exterior y Facturación.

## 8.1 · Crear un usuario
<!-- video: 1.1 -->

**Para qué sirve.** Para que una persona entre al sistema con su propia cuenta y vea solo lo que necesita para su trabajo.

**Antes de empezar.** Tenga el nombre, el número de identificación, el teléfono y el correo de la persona. Decida qué roles necesita.

**Pasos**

1. Abra `Administración › Usuarios` y presione «Nuevo usuario».
2. Escriba los datos. El nombre de usuario es el que la persona escribe para entrar.
3. En «Roles», elija uno o varios.
4. Escriba una contraseña temporal y confírmela. Debe tener ocho caracteres o más, con mayúsculas, minúsculas, números y un símbolo.
5. Presione «Guardar» y entréguele los datos a la persona.

![Las cuentas registradas](img/1.1-lista.jpg)

![Los datos de la cuenta nueva](img/1.1-nuevo.jpg){ancho=62}

| Rol | Para quién es |
| --- | --- |
| Operario vigilancia | Registra la entrada y la salida de los camiones. |
| Operario báscula | Pesa los camiones y cobra el servicio. |
| Operario bodega | Recibe la mercancía, la ubica y la carga. |
| Comercio exterior | Administra los depósitos, los levantes y las guías de salida. |
| Facturación | Factura, registra los pagos y administra las tarifas. |
| Administrador | Usa todas las pantallas anteriores y administra las cuentas. |

**Qué debe ver.** El mensaje «Usuario creado.» y la cuenta en la lista. La primera vez que la persona entre, el sistema le pide cambiar la contraseña.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| No acepta la contraseña | Revise que cumpla las condiciones del paso 4 y que las dos sean iguales. |
| Dice que el usuario o el correo ya existe | Otra cuenta lo está usando. Busque a la persona en la lista: tal vez solo hay que activarla. |

## 8.2 · Cambiar los roles, la contraseña o el acceso
<!-- video: 1.2 -->

**Para qué sirve.** Para mantener la cuenta al día cuando la persona cambia de trabajo, olvida la contraseña o se retira.

**Antes de empezar.** Busque la cuenta en `Administración › Usuarios`.

**Pasos**

1. Presione «Acciones» y «Ver detalle».
2. Para agregar un rol, elíjalo en «Asignar roles» y presione «Asignar». Para quitarlo, presione «Quitar» y confirme.
3. Si olvidó la contraseña, presione «Restablecer contraseña». Escriba la nueva dos veces y presione «Restablecer».
4. Si la persona se retira, presione «Desactivar», deje vacío «Bloqueado hasta» y confirme. Para que vuelva a entrar, presione «Activar» en la misma cuenta.

![El detalle de una cuenta](img/1.2-detalle.jpg){ancho=42}

![Restablecer la contraseña](img/1.2-clave.jpg){ancho=45}

![Desactivar la cuenta](img/1.2-desactivar.jpg){ancho=45}

**Qué debe ver.** Un mensaje que confirma cada cambio. Las cuentas desactivadas siguen en la lista, y todo lo que la persona registró se conserva.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| No deja quitar el rol | La cuenta debe tener por lo menos un rol. Agregue primero el nuevo. |
| No deja desactivar la cuenta | Nadie puede desactivar su propia cuenta, y siempre debe quedar un administrador activo. |
| Puso una fecha en «Bloqueado hasta», ya pasó y la persona no puede entrar | La cuenta no se activa sola. Presione «Activar». |
| La persona cambió de rol y no ve el menú nuevo | Pídale que cierre la sesión y vuelva a entrar. |

## 8.3 · Terceros
<!-- video: 1.3 -->

**Para qué sirve.** Para registrar las empresas con las que trabaja la bodega y para detener las salidas de un cliente cuando la gerencia lo pide.

**Antes de empezar.** Tenga el nombre o la razón social y el número de documento. Si va a importar muchos, tenga los datos en Excel.

**Pasos para registrar uno**

1. Abra `Configuración › Terceros y transporte › Terceros` y presione «Nuevo tercero».
2. Escriba el nombre, el tipo y el número de documento. El correo y el teléfono son opcionales.
3. Elija los roles: una misma empresa puede ser cliente e importador, por ejemplo.
4. Presione «Guardar».

![La lista de terceros](img/1.3-lista.jpg)

![Los datos del tercero](img/1.3-nuevo.jpg){ancho=62}

**Pasos para importar varios**

1. Presione «Importar terceros» y luego «Descargar plantilla».
2. Llene una fila por empresa. Guarde el archivo y selecciónelo en la pantalla.
3. Presione «Vista previa» y revise qué va a pasar con cada fila.
4. Presione «Confirmar importación».

![La vista previa de la importación](img/1.3-previa.jpg)

**Pasos para bloquear las salidas de un cliente**

1. Abra el detalle del cliente y presione «Bloquear salidas».
2. Escriba el motivo y confirme.
3. Cuando se resuelva, abra otra vez el detalle y presione «Desbloquear salidas».

![El motivo del bloqueo](img/1.3-bloquear.jpg){ancho=60}

**Qué debe ver.** La empresa en la lista, lista para elegirla en las demás pantallas. Un cliente bloqueado muestra «Salidas bloqueadas»: su mercancía puede seguir entrando, pero no puede salir.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| Dice que el documento ya existe | La empresa ya está registrada. Búsquela por el número y agréguele el rol que falta. |
| Una fila de la importación tiene error | Lea el mensaje de la fila, corrija el Excel y cárguelo de nuevo. |
| Un cliente no puede sacar la mercancía y aquí no aparece bloqueado | Debe más que su límite de crédito o tiene una factura muy vencida. Puede sacarla cuando Facturación registre el pago (sección 6.13). |

## 8.4 · Productos y mercancía
<!-- video: 1.4 -->

**Para qué sirve.** Para mantener las listas con las que se describe la mercancía en la báscula, en la bodega y en los depósitos.

**Antes de empezar.** Busque primero en la lista, para no crear dos veces lo mismo con otro nombre.

**Pasos**

1. Abra `Configuración › Mercancía › Productos` y presione «Nuevo producto».
2. Escriba el nombre y la descripción, y elija el tipo de embalaje en el que suele venir.
3. Presione «Guardar». El sistema le asigna el número y el código.

![La lista de productos](img/1.4-productos.jpg)

![Un producto nuevo](img/1.4-producto.jpg){ancho=55}

Las otras listas de `Configuración › Mercancía` se llenan de la misma manera:

| Lista | Para qué se usa |
| --- | --- |
| «Tipos de mercancía» | Sirven para cobrar: un cliente puede tener una tarifa distinta para cada tipo. Encienda «Perecedero» si la mercancía se daña con el tiempo. |
| «Tipos de embalaje» | Son las unidades en que se cuenta la mercancía: sacos, cajas, bultos. |
| «Tipos de unidad de carga» | Son los contenedores, tanqueros y remolques. Casi nunca cambian. |

![Un tipo de mercancía perecedera](img/1.4-tipo.jpg){ancho=60}

![Los tipos de unidad de carga](img/1.4-unidades.jpg)

**Qué debe ver.** El mensaje de confirmación con el número y el código del producto. Desde ese momento se puede elegir en las demás pantallas.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| El embalaje no está en la lista | Presione «Crear tipo de embalaje», al lado del campo, y regístrelo sin salir de la ventana. |
| El mismo producto está dos veces | Use siempre uno solo y edite el nombre del otro para que nadie lo elija por error. |

## 8.5 · Conductores, vehículos y motivos de ingreso
<!-- video: 1.5 -->

**Para qué sirve.** Para corregir los datos de los conductores y los vehículos, y para definir los motivos que elige Vigilancia.

**Antes de empezar.** Tenga el documento del conductor o la placa del vehículo.

**Pasos**

1. Abra `Configuración › Terceros y transporte › Conductores`. Para agregar uno, presione «Nuevo conductor». Para corregirlo, presione «Acciones» y «Editar».
2. Abra `Configuración › Terceros y transporte › Vehículos`. Presione «Nuevo vehículo» y escriba la placa, la empresa de transporte y el tipo.
3. Abra `Configuración › Operación › Motivos de ingreso`. Presione «Nuevo motivo», escriba la descripción y decida si «Requiere pesaje».

![Los conductores registrados](img/1.5-conductores.jpg)

![Un conductor nuevo](img/1.5-conductor.jpg){ancho=42}

![Un vehículo nuevo](img/1.5-vehiculo.jpg){ancho=42}

![Un motivo de ingreso](img/1.5-motivo.jpg){ancho=42}

**Qué debe ver.** El dato corregido en todas las pantallas donde aparece. Un motivo con «Requiere pesaje» manda el camión a la báscula; sin él, el camión no aparece en la lista por pesar.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| Dice que el documento o la placa ya existe | Ya está registrado. Búsquelo y edítelo. |
| El montacargas se cobra con otra tarifa | Revise el tipo del vehículo: de él depende el precio. |

## 8.6 · Ubicaciones, ciudades y cuadrillas
<!-- video: 1.6 -->

**Para qué sirve.** Para definir los lugares donde se guarda la mercancía, los destinos de las guías y los grupos que descargan.

**Antes de empezar.** Tenga el código que está escrito en cada estante. Para las ciudades, tenga el archivo si va a importarlas.

**Pasos**

1. Abra `Configuración › Operación › Ubicaciones` y presione «Nueva ubicación». Escriba el código, el nombre y la capacidad. Presione «Guardar».
2. Abra `Configuración › Terceros y transporte › Ciudades`. Presione «Nueva ciudad» para agregar una.
3. Para agregar muchas ciudades, presione «Importar» y elija el archivo. El país va con tres letras: COL para Colombia, ECU para Ecuador. Presione «Simular» para ver cuántas se crean y, si está bien, «Importar».
4. Abra `Configuración › Operación › Cuadrillas`, presione «Nueva cuadrilla» y escriba el nombre.

![Las ubicaciones de la bodega](img/1.6-ubicaciones.jpg)

![Una ubicación nueva](img/1.6-ubicacion.jpg){ancho=48}

![La simulación de las ciudades](img/1.6-ciudades.jpg){ancho=50}

![Una cuadrilla nueva](img/1.6-cuadrilla.jpg){ancho=45}

**Qué debe ver.** Las ubicaciones en la lista. La que dice «Del sistema» es para la mercancía que se queda en el vehículo: puede cambiarle el código y el nombre, pero no borrarla.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| No deja borrar una ubicación | Tiene mercancía o movimientos. Mueva la mercancía y deje de usarla. |
| La simulación dice que hay filas con error | Corrija esas filas en el archivo y simule otra vez. Mientras simula no se guarda nada. |

## 8.7 · Prefijos, tasa automática y parámetros
<!-- video: 1.7 -->

**Para qué sirve.** Para ajustar cómo trabaja el sistema en general. Son datos que casi nunca cambian.

**Antes de empezar.** Confirme el valor nuevo con la gerencia: estos cambios afectan a todos.

**Pasos**

1. Abra `Configuración › Generales › Prefijos` y presione «Editar» en el que cambió. Escriba los primeros números, revise el ejemplo y presione «Guardar». Si lo deja vacío, el campo queda sin prefijo.
2. Abra `Configuración › Generales › Tasas de cambio`. Encienda «Consulta automática» si quiere que el sistema registre solo la tasa de cada semana.
3. Abra `Configuración › Generales › Parámetros`. Lea la descripción, presione «Editar», cambie el valor y presione «Guardar».

![Los prefijos](img/1.7-prefijos.jpg)

![Cambiar un prefijo](img/1.7-prefijo.jpg){ancho=45}

![La consulta automática de la tasa](img/1.7-tasas.jpg)

![Los parámetros](img/1.7-parametros.jpg)

![Cambiar un parámetro](img/1.7-parametro.jpg){ancho=36}

| Grupo de parámetros | Qué controla |
| --- | --- |
| Datos de la empresa | El nombre, el NIT, la dirección, la ciudad, los teléfonos y el correo que salen en los documentos impresos. |
| Formatos | Cómo se imprimen el depósito, la guía de salida y la etiqueta, y qué código lleva la guía. |
| Bloqueo de salidas | Cuántos días puede estar vencida una factura antes de bloquear las salidas del cliente. |
| Correo de inventario | A quién se le avisa cuando se corrige una cantidad del inventario. |

**Qué debe ver.** Un mensaje que confirma el cambio. Funciona desde ese momento; los documentos ya guardados no cambian.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| El sistema no registró la tasa de la semana | Regístrela a mano en `Configuración › Generales › Tasas de cambio`. |
| No recuerda el valor anterior de un parámetro | Anótelo siempre antes de cambiarlo. |

## 8.8 · Avisos y umbrales de alertas
<!-- video: 1.8 -->

**Para qué sirve.** Para que cada aviso le llegue a quien lo puede resolver, y para que las demoras se vean a tiempo.

**Antes de empezar.** Decida con cada área qué avisos necesita y desde cuántos minutos una demora es grave.

**Pasos para los avisos**

1. Abra `Administración › Notificaciones` y busque el aviso.
2. En «Roles que la reciben», agregue o quite roles.
3. Encienda «También por correo» si es importante.
4. Presione «Guardar».

![Los avisos del sistema](img/1.8-avisos.jpg)

![Un aviso con sus roles](img/1.8-aviso.jpg)

**Pasos para los umbrales**

1. Abra `Administración › Umbrales de alertas`.
2. Escriba desde cuándo la demora se pone en amarillo y desde cuándo en rojo. Las de Bodega van en minutos; la permanencia en planta, en días.
3. Presione «Guardar».

![Los umbrales de alertas](img/1.8-umbrales.jpg)

| Demora | Desde cuándo cuenta |
| --- | --- |
| «Recepción» | Desde que el camión se pesa hasta que Bodega recibe la mercancía. |
| «Cargue» | Desde que se hace la guía hasta que Bodega carga el camión. |
| «Salida de patio» | Desde que se hace la guía, cuando la mercancía sale del patio. |
| «Permanencia en planta» | Desde que Vigilancia registra el ingreso del camión. |

**Qué debe ver.** El mensaje «Notificaciones guardadas.» o «Umbrales guardados.». Cuando Bodega se demora más de lo permitido, la fila cambia de color y se envía el aviso «Atraso de Bodega». La permanencia en planta solo cambia de color.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| Una persona no recibe el aviso | Revise que su rol esté en la lista del aviso y que su cuenta esté activa. |
| No llega el correo | Revise que «También por correo» esté encendido y que el correo de la cuenta esté bien escrito. |
| Una demora no cambia de color | El umbral está vacío. Escriba los minutos o los días. |
