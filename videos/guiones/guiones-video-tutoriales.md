---
titulo: Guiones de Video Tutoriales
subtitulo: Guía de producción para grabar el centro de ayuda del sistema WMS — qué mostrar en pantalla y qué narrar, video por video.
alcance: 8 series · 73 videos cortos
orden: por rol, sobre la v1.0.0-rc.15
incluye: objetivo, rol, requisitos, guion (acción + narración) y cierre de cada video
version: 3.0
fecha: Diciembre de 2026
pie_portada: Complemento del Manual de Usuario del Sistema WMS
---

<!--
Fuente editable de los guiones. Convenciones del archivo:
- `## ` = capítulo o serie. Una serie empieza con «## Serie N · …».
- `### N.M · Título` = guion. Debajo: la línea «**Duración:** … · **Rol:** …», los campos
  «**OBJETIVO** ·», «**GRABA CON** ·», «**REQUISITOS** ·», la tabla de tres columnas y «**Cierre:**».
- Los textos de pantalla van entre «…» tal cual aparecen en el sistema (los revisa `npm run comprobar-textos`).
- La narración no dice precios, fechas ni consecutivos completos.
-->

## Registro de cambios

**Versión 3.0 · diciembre de 2026.** Reemplaza la 2.0 de octubre, que queda en `docs/archivo/videos/guiones-video-tutoriales-v2.md`. La lista completa de los 73 videos, con el video anterior del que sale cada uno, está en `docs/planes/sprint-12/videos-y-manual/plan-cerrado-s12-videos-y-manual-2026-12-22.md` §3. Los 73 se grabaron sobre la v1.0.0-rc.13 y la v1.0.0-rc.15; el 4.3, el 5.10 y el 6.6, de nuevo sobre la v1.0.0-rc.20 (`DEC-132`, `DEC-134`), y el 4.1 y el 7.10, sobre la v1.0.0-rc.21 (`DEC-135`).

## Serie 0 · Introducción

Para todas las personas que usan el sistema. Se ve primero, antes de los videos de cada rol.

### 0.1 · Visión general
**Duración:** 1:00 · **Rol:** Todos

**OBJETIVO** · Conocer el recorrido de la mercancía y qué hace cada rol.
**GRABA CON** · `video.admin` (C1) y `video.bodega` (C4).
**REQUISITOS** · Camiones en distintas etapas.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Diapositiva con el recorrido: Vigilancia, Báscula, Bodega, Comercio Exterior y Facturación. | “Bienvenido al sistema de Bodegas Asociadas. Aquí se registra todo lo que pasa con la mercancía, desde que llega el camión hasta que sale.” |
| 2 | Se destacan Vigilancia, Báscula y Bodega. | “Vigilancia registra la entrada. Báscula pesa el camión y cobra el servicio. Bodega recibe la mercancía y la ubica.” |
| 3 | Se destacan Comercio Exterior, Facturación y, otra vez, Vigilancia. | “Comercio Exterior completa los documentos y hace la guía de salida. Facturación cobra. Y al final, Vigilancia registra que el camión salió.” |
| 4 | Se ve el menú del Administrador. | “Cada quien entra con su propia cuenta y ve su menú. Este es el del administrador, que tiene todo.” |
| 5 | Se ve el menú de Bodega. | “Y este es el de Bodega: solo lo que necesita para su trabajo.” |
| 6 | Señala «Centro de ayuda», en la barra de arriba. | “En el Centro de ayuda están los videos de tu área. Son cortos: míralos en orden.” |

**Cierre:** Ya conoces el recorrido. En el siguiente video vas a entrar al sistema.

### 0.2 · Entrar y manejar la contraseña
**Duración:** 0:55 · **Rol:** Todos

**OBJETIVO** · Entrar por primera vez, cambiar la contraseña y saber qué hacer si se olvida.
**GRABA CON** · Una cuenta nueva (C7), con la contraseña temporal.
**REQUISITOS** · Ninguno.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Escribe el usuario y la contraseña temporal. Señala el botón para verla. | “Escribe el usuario y la contraseña que te dio el administrador. Con este botón puedes ver lo que escribes.” |
| 2 | Pulsa «Iniciar sesión». **Verás:** «Es necesario cambiar su contraseña antes de continuar». | “Presiona Iniciar sesión. La primera vez, el sistema te pide que cambies la contraseña.” |
| 3 | Escribe la contraseña nueva dos veces y pulsa «Cambiar contraseña». | “Escribe una que solo tú conozcas, de ocho caracteres o más, con mayúsculas, minúsculas, números y un símbolo. Confírmala y guarda el cambio.” |
| 4 | Se ve el sistema, con el menú del rol. | “Listo, ya estás adentro. No compartas tu cuenta: todo lo que registras queda con tu nombre.” |
| 5 | Pulsa «Cerrar sesión», confirma y señala «Recuperar contraseña». | “Al terminar tu turno, cierra la sesión. Y si olvidas la contraseña, pídele al administrador que te la cambie. El botón Recuperar contraseña es solo para administradores.” |

**Cierre:** Ya sabes entrar y salir. En el siguiente video vas a conocer la barra superior.

### 0.3 · La barra superior
**Duración:** 0:50 · **Rol:** Todos

**OBJETIVO** · Usar los botones que están siempre arriba.
**GRABA CON** · `video.comext` (C5).
**REQUISITOS** · Un aviso, por lo menos.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Señala los botones de la barra de arriba. | “Estos botones están siempre arriba, en todas las pantallas.” |
| 2 | Pulsa la campana y señala «Ver todas las notificaciones». | “La campana muestra tus avisos. El número dice cuántos no has leído. Presiona uno para ir a lo que pasó.” |
| 3 | Señala «Escanear etiqueta» y «Centro de ayuda». | “Con el lector escaneas la etiqueta de un depósito. Y en el Centro de ayuda están estos videos.” |
| 4 | Pulsa el botón del tema dos veces. | “Si trabajas de noche, cambia a la pantalla oscura. Cansa menos la vista.” |
| 5 | Pulsa «Mi cuenta» y señala «Tipo de menú» y «Cerrar sesión». | “En tu nombre ves tu cuenta y tus roles. También puedes cambiar dónde va el menú y cerrar la sesión.” |

**Cierre:** Ya conoces la barra superior. En el siguiente video vas a usar las tablas.

### 0.4 · Tablas, filtros y «Acciones»
**Duración:** 1:00 · **Rol:** Todos

**OBJETIVO** · Buscar, ordenar y trabajar con cualquier tabla del sistema.
**GRABA CON** · `video.bascula` (C3).
**REQUISITOS** · Tres camiones pesados.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | En una tabla, pulsa el título «Vehículo» y luego «Fecha y hora». | “Todas las tablas funcionan igual. Para ordenar, presiona el título de una columna. Si lo presionas otra vez, cambia el orden.” |
| 2 | Escribe una placa en el filtro de «Vehículo». | “Para buscar, escribe debajo del título. Puedes escribir solo una parte, y usar varios filtros a la vez.” |
| 3 | Pulsa «Limpiar filtros». | “Si no encuentras algo, revisa que no haya un filtro puesto. Con Limpiar filtros vuelves a ver todo.” |
| 4 | Pulsa la flecha al comienzo de una fila. | “La flecha del comienzo abre la fila y muestra más datos.” |
| 5 | Pulsa «Acciones» en una fila. | “Y en Acciones está lo que puedes hacer con ese registro: ver, imprimir, corregir o anular. Cambia según tu rol y el estado.” |
| 6 | Señala el total de registros y «Exportar». | “Abajo ves cuántos registros hay y pasas de página. Con Exportar, los descargas en Excel.” |

**Cierre:** Ya sabes usar cualquier tabla. En el siguiente video vas a escanear una etiqueta.

### 0.5 · Escanear una etiqueta
**Duración:** 0:50 · **Rol:** Todos

**OBJETIVO** · Ver el estado de un depósito con la cámara, sin buscarlo.
**GRABA CON** · `video.bodega` (C4).
**REQUISITOS** · Un depósito con su etiqueta impresa.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Pulsa «Escanear etiqueta». | “Presiona el lector y dale permiso a la cámara. En el celular funciona mejor.” |
| 2 | Apunta la cámara a la etiqueta. **Verás:** la ficha del depósito. | “Apunta al código cuadrado de la etiqueta. El sistema lo reconoce solo y abre la ficha del depósito.” |
| 3 | Señala los productos, las salidas y las ubicaciones. | “Aquí ves qué mercancía es, cuánta queda, qué ha salido y dónde está. No tienes que buscar nada.” |
| 4 | Pulsa «Escanear otra», escribe el número y pulsa «Consultar». | “Para seguir, presiona Escanear otra. Y si la etiqueta está dañada, escribe el número del depósito.” |

**Cierre:** Ya sabes consultar un depósito con su etiqueta. En el siguiente video vas a seguir un camión.

### 0.6 · Trazabilidad
**Duración:** 0:55 · **Rol:** Administrador y Comercio Exterior

**OBJETIVO** · Saber en qué va un camión y qué le falta.
**GRABA CON** · `video.comext` (C5).
**REQUISITOS** · Camiones en distintas etapas.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Entra a `Trazabilidad` y señala el rango y el tipo de operación. | “En Trazabilidad están todos los camiones, con lo que está haciendo cada uno. Puedes ver los de hoy o los del último mes, y elegir el tipo de operación.” |
| 2 | Escribe una placa y elige el camión. | “Busca por placa, depósito, tiquete o guía, y elige el camión.” |
| 3 | Señala el recorrido. | “Arriba está su recorrido. En verde, lo que ya se hizo. En azul, lo que está en curso. En amarillo o en rojo, lo que se está demorando.” |
| 4 | Baja por las secciones. | “Abajo está el detalle de cada etapa: quién la hizo, a qué hora, los pesos y la mercancía.” |
| 5 | Señala el enlace de una sección. | “Y con estos enlaces vas directo al registro, si necesitas revisarlo.” |

**Cierre:** Ya sabes seguir un camión. Continúa con los videos de tu área.

## Serie 1 · Configuración y administración

La graba `video.admin` (C1). Parte de la base de la operación: terceros, productos, ubicaciones y servicios con precio.

### 1.1 · Crear un usuario
**Duración:** 1:00 · **Rol:** Administrador

**OBJETIVO** · Darle a una persona su cuenta y los permisos que necesita.
**GRABA CON** · `video.admin` (C1).
**REQUISITOS** · Ninguno. Crea en cámara la cuenta C7.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Entra a `Administración › Usuarios` y señala «Roles» y «Estado». | “En Usuarios están todas las cuentas, con sus roles y si están activas.” |
| 2 | Pulsa «Nuevo usuario» y llena los datos. | “Presiona Nuevo usuario y escribe los datos de la persona. Con el nombre de usuario va a entrar al sistema.” |
| 3 | En «Roles», elige «Operario báscula» y «Facturación». | “Elige sus roles. El rol decide qué menú ve y qué puede hacer. Si tiene varios, los permisos se suman.” |
| 4 | Escribe la contraseña y confírmala. | “Escribe una contraseña temporal, de ocho caracteres o más, con mayúsculas, minúsculas, números y un símbolo.” |
| 5 | Pulsa «Guardar». **Verás:** «Usuario creado.» | “Guarda y entrégale los datos a esa persona. La primera vez que entre, el sistema le va a pedir que cambie la contraseña.” |

**Cierre:** Ya sabes crear un usuario. En el siguiente video vas a administrar su cuenta.

### 1.2 · Gestionar una cuenta
**Duración:** 1:00 · **Rol:** Administrador

**OBJETIVO** · Cambiar los roles, restablecer la contraseña o quitar el acceso.
**GRABA CON** · `video.admin` (C1).
**REQUISITOS** · Una cuenta con el rol Báscula.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | En `Administración › Usuarios`, abre «Ver detalle» de la cuenta. | “Abre el detalle de la cuenta. Desde aquí cambias sus roles y su contraseña.” |
| 2 | En «Asignar roles», elige «Operario bodega» y pulsa «Asignar». | “Para darle otro permiso, elige el rol y presiona Asignar.” |
| 3 | Pulsa «Quitar» en el rol «Operario báscula» y confirma. | “Para quitarle uno, presiona Quitar y confirma. Siempre debe quedar con un rol, por lo menos.” |
| 4 | Pulsa «Restablecer contraseña», escríbela dos veces y pulsa «Restablecer». | “Si olvidó la contraseña, restablécela y dale la nueva. El sistema le va a pedir que la cambie al entrar.” |
| 5 | Cierra el detalle, elige «Desactivar» y confirma. | “Si la persona ya no trabaja aquí, desactiva la cuenta. No podrá entrar, y todo lo que registró se conserva.” |

**Cierre:** Ya sabes administrar una cuenta. En el siguiente video vas a registrar terceros.

### 1.3 · Terceros
**Duración:** 1:15 · **Rol:** Administrador, Comercio Exterior y Facturación

**OBJETIVO** · Registrar empresas, cargarlas desde Excel y bloquear las salidas de un cliente.
**GRABA CON** · `video.admin` (C1).
**REQUISITOS** · Terceros registrados y una plantilla con dos filas.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Entra a `Configuración › Terceros y transporte › Terceros` y señala «Roles» y «Salidas». | “Los terceros son las empresas con las que trabaja la bodega: clientes, importadores, agencias de aduanas y transportadoras.” |
| 2 | Pulsa «Nuevo tercero», escribe el nombre y el NIT, y elige los roles. | “Presiona Nuevo tercero. Escribe el nombre y el NIT, y elige sus roles. Una empresa puede tener varios.” |
| 3 | Pulsa «Guardar». **Verás:** «Tercero creado.» | “Guarda. Desde ya la puedes elegir en las demás pantallas.” |
| 4 | Pulsa «Importar terceros», señala «Descargar plantilla», elige el archivo y pulsa «Vista previa». | “Si son muchos, impórtalos desde Excel. Descarga la plantilla, llénala, selecciona el archivo y revisa la vista previa.” |
| 5 | Pulsa «Confirmar importación» y luego «Ver terceros». | “Confirma la importación, y quedan registrados.” |
| 6 | Abre el detalle de un cliente, pulsa «Bloquear salidas» y escribe el motivo. **Verás:** «Salidas bloqueadas». | “Si la gerencia pide detener las salidas de un cliente, ábrelo y presiona Bloquear salidas. Escribe el motivo. Sigue bloqueado hasta que alguien lo desbloquee desde aquí mismo.” |

**Cierre:** Ya sabes administrar los terceros. En el siguiente video vas a configurar la mercancía.

### 1.4 · Mercancía
**Duración:** 1:10 · **Rol:** Administrador, Comercio Exterior y Facturación

**OBJETIVO** · Crear los productos y las listas con las que se describe la mercancía.
**GRABA CON** · `video.admin` (C1).
**REQUISITOS** · Productos, embalajes y tipos de mercancía ya creados.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Entra a `Configuración › Mercancía › Productos`, pulsa «Nuevo producto» y escribe el nombre y la descripción. | “En Productos está la mercancía que se recibe. Para agregar una, presiona Nuevo producto y escribe su nombre.” |
| 2 | Elige el «Tipo de embalaje» y pulsa «Guardar». | “Elige el embalaje en el que suele venir y guarda. El sistema le pone el número y el código.” |
| 3 | Entra a `Configuración › Mercancía › Tipos de mercancía`, pulsa «Nuevo tipo», escribe el nombre, enciende «Perecedero» y guarda. | “Los tipos de mercancía se usan para cobrar: un cliente puede tener una tarifa distinta para cada tipo. Enciende Perecedero si se daña con el tiempo.” |
| 4 | Entra a `Configuración › Mercancía › Tipos de embalaje` y crea «Caja». | “Los tipos de embalaje son las unidades en que se cuenta: sacos, cajas, bultos. Se crean igual.” |
| 5 | Entra a `Configuración › Mercancía › Tipos de unidad de carga` y señala uno. | “Y los tipos de unidad de carga son los contenedores, tanqueros y remolques. Casi nunca cambian.” |

**Cierre:** Ya sabes configurar la mercancía. En el siguiente video vas a ver los conductores y los vehículos.

### 1.5 · Conductores, vehículos y motivos
**Duración:** 0:55 · **Rol:** Administrador, Comercio Exterior y Facturación

**OBJETIVO** · Registrar y corregir conductores, vehículos y motivos de ingreso.
**GRABA CON** · `video.admin` (C1).
**REQUISITOS** · Dos conductores y dos vehículos registrados.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Entra a `Configuración › Terceros y transporte › Conductores`, pulsa «Nuevo conductor», llena los datos y guarda. | “Casi siempre, los conductores se registran en la operación. También los puedes crear aquí, con su nombre y su documento.” |
| 2 | Pulsa «Editar» en un conductor, cambia el teléfono y guarda. | “Si un dato quedó mal, edítalo. La corrección se ve en todo el sistema.” |
| 3 | Entra a `Configuración › Terceros y transporte › Vehículos`, pulsa «Nuevo vehículo», llena los datos y guarda. | “Con los vehículos es igual: la placa, la empresa de transporte y el tipo. El tipo importa, porque de él depende la tarifa del montacargas.” |
| 4 | Entra a `Configuración › Operación › Motivos de ingreso`, pulsa «Nuevo motivo», señala «Requiere pesaje» y guarda. | “Los motivos son los que Vigilancia elige cuando llega un camión. Enciende Requiere pesaje si ese camión debe pasar por la báscula.” |

**Cierre:** Ya sabes administrar estas listas. En el siguiente video vas a ver las ubicaciones, las ciudades y las cuadrillas.

### 1.6 · Ubicaciones, ciudades y cuadrillas
**Duración:** 1:10 · **Rol:** Administrador, Comercio Exterior y Facturación

**OBJETIVO** · Crear los lugares de la bodega, los destinos y los grupos de trabajo.
**GRABA CON** · `video.admin` (C1).
**REQUISITOS** · Un archivo con ciudades.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Entra a `Configuración › Operación › Ubicaciones`, pulsa «Nueva ubicación», llena los datos y guarda. | “Las ubicaciones son los lugares donde se guarda la mercancía. Ponles un código corto, que se lea fácil en el estante, y su capacidad.” |
| 2 | Señala la etiqueta «Del sistema». | “Esta es especial: es para la mercancía que se queda en el camión. Le puedes cambiar el nombre, pero no se borra.” |
| 3 | Entra a `Configuración › Terceros y transporte › Ciudades`, pulsa «Importar», elige el archivo y pulsa «Simular». | “Las ciudades son los destinos de las guías. Si tienes un archivo, impórtalo. Con Simular ves cuántas se crean, sin guardar nada.” |
| 4 | Pulsa «Importar». **Verás:** las ciudades, con sus «Días de tránsito». | “Si está bien, importa. Los días de tránsito dicen cuánto tarda el viaje a cada una.” |
| 5 | Entra a `Configuración › Operación › Cuadrillas`, pulsa «Nueva cuadrilla», escribe el nombre y guarda. | “Y las cuadrillas son los grupos que descargan. Bodega elige una en cada recepción.” |

**Cierre:** Ya sabes configurar la bodega. En el siguiente video vas a ver los ajustes generales.

### 1.7 · Prefijos, parámetros y tasa automática
**Duración:** 1:05 · **Rol:** Administrador

**OBJETIVO** · Conocer los ajustes generales y saber cuándo cambiarlos.
**GRABA CON** · `video.admin` (C1).
**REQUISITOS** · Ninguno.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Entra a `Configuración › Generales › Prefijos` y señala «Prefijo» y «Ejemplo al digitar». | “Un prefijo son los primeros números de un campo, los que siempre se repiten. El sistema los escribe solo.” |
| 2 | Pulsa «Editar», escribe el prefijo, señala el ejemplo y guarda. | “Edita el que cambió, revisa cómo queda y guarda. Si lo dejas vacío, el campo queda sin prefijo.” |
| 3 | Entra a `Configuración › Generales › Tasas de cambio` y señala «Consulta automática». | “En Tasas de cambio, enciende la consulta automática para que el sistema registre solo la tasa de cada semana. Si alguna semana no la encuentra, regístrala tú, como siempre.” |
| 4 | Entra a `Configuración › Generales › Parámetros` y señala «Descripción». | “Los parámetros controlan cómo funciona el sistema: los datos de la empresa, el formato de los documentos y algunos límites. Lee la descripción antes de cambiar uno.” |
| 5 | Pulsa «Editar» en un parámetro, señala «Valor» y guarda. | “Por ejemplo, este dice cuántos días puede estar vencida una factura antes de bloquear las salidas del cliente. El cambio funciona desde que guardas.” |

**Cierre:** Ya conoces los ajustes generales. En el siguiente video vas a decidir quién recibe cada aviso.

### 1.8 · Avisos y umbrales de alertas
**Duración:** 1:00 · **Rol:** Administrador

**OBJETIVO** · Decidir quién recibe cada aviso y cuándo una demora se pone en color.
**GRABA CON** · `video.admin` (C1).
**REQUISITOS** · Ninguno.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Entra a `Administración › Notificaciones` y señala «Roles que la reciben» y «También por correo». | “Aquí están todos los avisos del sistema, los roles que los reciben y si también llegan por correo.” |
| 2 | Agrega un rol a un aviso. | “Para que otro rol reciba un aviso, agrégalo en su lista. Para que deje de recibirlo, quítalo.” |
| 3 | Enciende el correo y pulsa «Guardar». | “Si es importante, enciende el correo. Al final, guarda los cambios.” |
| 4 | Entra a `Administración › Umbrales de alertas` y señala «Cuenta desde». | “En Umbrales de alertas decides cuándo una demora se pone en amarillo y cuándo en rojo. Cada una cuenta desde un momento distinto.” |
| 5 | Escribe los minutos de la recepción y los días de la permanencia en planta. | “Para Bodega, escribe los minutos. Para los camiones en planta, los días.” |
| 6 | Pulsa «Guardar». **Verás:** «Umbrales guardados.» | “Guarda. Si dejas un campo vacío, esa demora no se marca.” |

**Cierre:** Ya sabes configurar los avisos. Con esto terminas la serie de Configuración y administración.

## Serie 2 · Tarifas y acuerdos

La graba `video.facturacion` (C6); Administración ve lo mismo. Parte de cuatro clientes con condiciones y tarifas distintas, y uno registrado sin configurar.

### 2.1 · Clientes y acuerdos
**Duración:** 1:15 · **Rol:** Facturación y Administrador

**OBJETIVO** · Encontrar las tarifas y las condiciones de un cliente, y saber cuál se le cobra.
**GRABA CON** · `video.facturacion` (C6).
**REQUISITOS** · Un cliente con tarifas vigentes y una programada, y otro sin tarifas propias.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Entra a `Tarifas y acuerdos › Clientes y acuerdos` y señala las columnas. | “En Clientes y acuerdos está lo pactado con cada cliente: sus importadores, cada cuánto se le factura, cuántos días tiene para pagar y su límite de crédito.” |
| 2 | Abre la fila de un cliente. **Verás:** sus tarifas, con «Tipo de mercancía», «Modalidad» y «Tarifa». | “Abre la fila para ver sus tarifas. Cada una dice a qué mercancía se aplica y cómo se cobra.” |
| 3 | Señala las etiquetas «Vigente» y «Programada». | “Vigente es la que se cobra hoy. Programada, la que empieza más adelante.” |
| 4 | Muestra una diapositiva con el orden en que se busca la tarifa. | “Al calcular un cobro, el sistema busca primero la tarifa del cliente. Si no tiene, usa la tarifa del servicio, y si tampoco hay, el precio base. Una tarifa para un tipo de mercancía va antes que una para todos.” |
| 5 | Abre un cliente sin tarifas. **Verás:** «Sin tarifas propias: se cobra con las tarifas generales.» | “Si un cliente no tiene tarifas propias, el sistema te lo dice, y se le cobra con las generales.” |
| 6 | Pulsa «Configurar» en la fila del cliente. **Verás:** «Ciclo y pago», «Importadores y exportadores» y «Retenciones». | “En Configurar están las condiciones: el ciclo y el pago, los importadores con los que trabaja y las retenciones que se le descuentan.” |

**Cierre:** Ya sabes dónde está lo pactado con cada cliente. En el siguiente video vas a agregar uno.

### 2.2 · Agregar un cliente
**Duración:** 1:10 · **Rol:** Facturación y Administrador

**OBJETIVO** · Dejar listo un cliente para facturarle.
**GRABA CON** · `video.facturacion` (C6).
**REQUISITOS** · Un cliente registrado en Terceros y sin configurar.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | En `Tarifas y acuerdos › Clientes y acuerdos`, pulsa «Agregar cliente», busca el cliente y señala «Nuevo tercero». | “Presiona Agregar cliente y búscalo por su nombre o su NIT. Si todavía no existe, regístralo aquí mismo, con el botón más.” |
| 2 | Pulsa «Continuar» y elige el ciclo de facturación. | “En el segundo paso van las condiciones. El ciclo dice cada cuánto se cobra un período de almacenamiento.” |
| 3 | Escribe el plazo de pago y el límite de crédito, y señala «Facturar a (general)». | “Escribe los días que tiene para pagar y, si lo hay, su límite de crédito. Facturar a se usa cuando la factura va a nombre de otra empresa.” |
| 4 | Pulsa «Siguiente», agrega un importador y guárdalo. | “El tercer paso es opcional. Agrega los importadores con los que trabaja este cliente.” |
| 5 | En «Retenciones», pulsa «Agregar», elige la retención, escribe el porcentaje y guárdala. | “Y las retenciones, con su porcentaje. Se definen una sola vez, y el sistema las propone en cada factura.” |
| 6 | Pulsa «Crear cliente». **Verás:** «Cliente agregado.» y el cliente en la tabla. | “Presiona Crear cliente. Queda en la tabla, listo para agregarle sus tarifas.” |

**Cierre:** Ya sabes agregar un cliente. En el siguiente video le vas a poner una tarifa.

### 2.3 · Agregar una tarifa
**Duración:** 1:15 · **Rol:** Facturación y Administrador

**OBJETIVO** · Registrar lo pactado con un cliente y probarlo antes de guardar.
**GRABA CON** · `video.facturacion` (C6).
**REQUISITOS** · Un cliente con condiciones y sin tarifas propias.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Abre la fila del cliente, pulsa «Agregar tarifa» y señala «Servicio» y «Vigente desde». | “Abre el cliente y presiona Agregar tarifa. Elige el servicio y desde qué día rige.” |
| 2 | Señala «Tipo de mercancía», «Perecedero» y «Modalidad». | “Aquí decides a qué se aplica. Si la dejas para todos los tipos y todas las modalidades, sirve para cualquier depósito del cliente.” |
| 3 | En «Cómo se cobra», elige la fórmula y escribe el porcentaje y el mínimo. | “Luego, cómo se cobra. Elige la fórmula y llena sus valores. En esta, un porcentaje del valor de la mercancía que queda en la bodega, con un mínimo.” |
| 4 | Enciende «Papelería» y señala «IVA incluido». | “Enciende Papelería si se cobra en el primer período. IVA incluido es para cuando los valores que escribiste ya lo traen.” |
| 5 | En el «Simulador», escribe un valor de mercancía. **Verás:** el cobro calculado. | “Antes de guardar, prueba en el simulador. Escribe un ejemplo y revisa que el resultado sea el que pactaste.” |
| 6 | Pulsa «Guardar tarifa». **Verás:** «Tarifa agregada.» | “Guarda la tarifa. Desde ese día, el sistema la usa en los cobros de este cliente.” |

**Cierre:** Ya sabes agregar una tarifa. En el siguiente video vas a conocer las fórmulas.

### 2.4 · Las fórmulas
**Duración:** 1:20 · **Rol:** Facturación y Administrador

**OBJETIVO** · Escoger la fórmula que corresponde a cada acuerdo.
**GRABA CON** · `video.facturacion` (C6).
**REQUISITOS** · Ninguno.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | En `Tarifas y acuerdos › Clientes y acuerdos`, pulsa «Guía de fórmulas». | “Una fórmula es la manera de calcular un cobro. Hay doce, y todas están explicadas en la Guía de fórmulas.” |
| 2 | Muestra una diapositiva con las fórmulas por cantidad. | “Las más sencillas cobran por lo que se mueve: un valor fijo, o una tarifa por cada contenedor, por cada caja o por cada vehículo.” |
| 3 | Muestra una diapositiva con las fórmulas por valor. | “Otras cobran un porcentaje del valor de la mercancía: del lote completo, o solo de lo que queda en la bodega. Según el valor, una tarifa hasta un límite y un porcentaje de ahí en adelante.” |
| 4 | Muestra una diapositiva con las fórmulas por peso. | “Otras cobran por peso: por tonelada o por kilo con un mínimo, desde cierto peso para los perecederos, o por tramos, con dos tarifas.” |
| 5 | Muestra una diapositiva con los casos especiales. | “Y hay dos para casos especiales: una separa la mercancía descargada de la que se queda en el camión, y la otra cobra el montacargas según el tipo de vehículo.” |
| 6 | Vuelve a la guía, abre una fórmula y señala «Ejemplo». | “En la guía, abre la que necesites. Verás cómo cobra, qué significa cada valor y un ejemplo con números.” |

**Cierre:** Ya sabes escoger una fórmula. En el siguiente video vas a usar una misma tarifa con varios clientes.

### 2.5 · Modelos de tarifa
**Duración:** 1:15 · **Rol:** Facturación y Administrador

**OBJETIVO** · Guardar una forma de cobrar y aplicarla a varios clientes a la vez.
**GRABA CON** · `video.facturacion` (C6).
**REQUISITOS** · Dos clientes sin tarifas propias.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Entra a `Tarifas y acuerdos › Modelos de tarifa`, pulsa «Nuevo modelo» y escribe el nombre. | “Si varios clientes pagan lo mismo, crea un modelo. Presiona Nuevo modelo y ponle un nombre que reconozcas.” |
| 2 | Elige la fórmula, escribe sus valores y pulsa «Guardar modelo». | “Elige la fórmula, llena sus valores y guarda. El modelo todavía no le cobra a nadie.” |
| 3 | Pulsa «Aplicar a varios clientes», señala «Vigente desde» y pulsa «Continuar». | “Para usarlo, elige Aplicar a varios clientes. Revisa desde qué día rige y continúa.” |
| 4 | Marca dos clientes y pulsa «Continuar». | “Marca los clientes.” |
| 5 | Señala «Qué pasa» y pulsa «Aplicar a 2 clientes». | “Antes de aplicar, la vista previa te dice qué pasa con cada uno: si la tarifa es nueva o si reemplaza la que tenía. Si estás de acuerdo, aplica.” |
| 6 | Pulsa «Ver» en el modelo. **Verás:** «Clientes que lo usan». | “En el modelo queda la lista de los clientes que lo usan. Si un día lo cambias, el sistema te pregunta si también actualizas sus tarifas.” |

**Cierre:** Ya sabes usar los modelos. En el siguiente video vas a hacer el reajuste anual.

### 2.6 · Reajuste anual
**Duración:** 1:15 · **Rol:** Facturación y Administrador

**OBJETIVO** · Subir las tarifas de un cliente o de varios desde una fecha.
**GRABA CON** · `video.facturacion` (C6).
**REQUISITOS** · Tres clientes con tarifas propias.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Abre la fila de un cliente, pulsa «Reajuste anual» y escribe el porcentaje. | “Para subir las tarifas de un cliente, abre su fila y presiona Reajuste anual. Escribe el porcentaje de aumento.” |
| 2 | Señala «Rige desde» y elige el redondeo. | “Revisa desde qué día rige. El sistema propone el primero de enero. Si quieres, redondea los valores.” |
| 3 | Señala el valor nuevo y la casilla de una tarifa. | “Abajo ves el valor actual y el nuevo. Puedes corregir uno a mano, o quitar la marca de una tarifa que no va a subir.” |
| 4 | Pulsa «Programar». **Verás:** las tarifas en «Programada». | “Presiona Programar. Las tarifas nuevas quedan programadas, y las de hoy siguen hasta el día anterior.” |
| 5 | Pulsa «Reajuste anual» en la barra de la tabla, marca dos clientes, pulsa «Continuar» y escribe el porcentaje. | “Para varios clientes, usa el botón Reajuste anual de arriba. Márcalos, continúa y escribe el porcentaje.” |
| 6 | Pulsa «Continuar», revisa el resumen y pulsa «Programar». | “Revisa el resumen y programa. Si el valor de una tarifa es un porcentaje, ese porcentaje no cambia: solo suben los valores en pesos.” |

**Cierre:** Ya sabes hacer el reajuste anual. En el siguiente video vas a ver las tarifas de los servicios.

### 2.7 · Tarifas de servicios
**Duración:** 1:20 · **Rol:** Facturación y Administrador

**OBJETIVO** · Cambiar el precio general de un servicio.
**GRABA CON** · `video.facturacion` (C6).
**REQUISITOS** · Servicios con precio y tarifas del montacargas.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Entra a `Tarifas y acuerdos › Tarifas de servicios` y señala «IVA (%)» y «Precio base vigente». | “Aquí están los precios generales: los que se cobran cuando el cliente no tiene una tarifa propia. Cada servicio muestra su IVA y su precio de hoy.” |
| 2 | En la báscula, pulsa «Ver tarifas», luego «Nuevo precio», y escribe el precio. **Verás:** «Precio + IVA». | “Para cambiar un precio, abre el servicio y presiona Nuevo precio. Escríbelo sin IVA: el sistema te muestra el total.” |
| 3 | Señala «Vigente desde», pulsa «Guardar precio» y señala la tabla de precios. | “Revisa desde cuándo rige y guarda. El precio anterior se cierra solo y queda en la historia.” |
| 4 | Abre el montacargas, pulsa «Editar» en un tipo de vehículo, escribe la tarifa y guarda. | “El montacargas tiene una tarifa por tipo de vehículo. Edita la que cambió.” |
| 5 | Abre el almacenamiento y señala «Tarifas por fórmula» y «Mínimos por modalidad». | “Y el almacenamiento general se cobra por fórmula, con un mínimo según la modalidad: importación, exportación o nacional.” |

**Cierre:** Ya sabes cambiar los precios generales. En el siguiente video vas a cargar varias tarifas desde Excel.

### 2.8 · Importar tarifas
**Duración:** 1:10 · **Rol:** Facturación y Administrador

**OBJETIVO** · Cargar clientes y tarifas desde un archivo de Excel.
**GRABA CON** · `video.facturacion` (C6).
**REQUISITOS** · La plantilla diligenciada, con una fila equivocada.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | En `Tarifas y acuerdos › Clientes y acuerdos`, pulsa «Descargar plantilla». | “Si tienes que cargar muchos clientes, hazlo con Excel. Primero, descarga la plantilla.” |
| 2 | Muestra una diapositiva con las hojas «Clientes», «Modelos» y «Tarifas». | “La plantilla tiene varias hojas; llena solo las que necesites. En Clientes van las condiciones. En Modelos, cada forma de cobrar. Y en Tarifas, qué modelo usa cada cliente.” |
| 3 | Pulsa «Importar plantilla», elige el archivo y pulsa «Vista previa». | “Con el archivo listo, presiona Importar plantilla, selecciónalo y pide la vista previa. Todavía no se guarda nada.” |
| 4 | Señala una fila «Nueva» y una con «Error». | “Revisa cada fila. Las nuevas se van a crear. Las que tienen error dicen qué corregir, y no se cargan.” |
| 5 | Pulsa «Confirmar importación». **Verás:** el resumen de lo aplicado. | “Presiona Confirmar importación. Se cargan las filas correctas. Las otras las corriges en el archivo y lo importas de nuevo.” |

**Cierre:** Ya sabes cargar tarifas desde Excel. Con esto terminas la serie de Tarifas y acuerdos.

## Serie 3 · Facturación

La graba `video.facturacion` (C6). Parte de una base con tarifa y condiciones para dos clientes, y con cobros de los cuatro servicios.

### 3.1 · Cómo nace y se calcula un cobro
**Duración:** 1:11 · **Rol:** Facturación

**OBJETIVO** · Entender de dónde sale cada cobro, cuándo queda de contado o a crédito y cómo se cobra el almacenamiento.
**GRABA CON** · `video.facturacion` (C6).
**REQUISITOS** · Un depósito con dos períodos por facturar y un pesaje pagado de contado.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Muestra una diapositiva con los cuatro servicios y destácalos uno por uno. | “Los cobros nacen solos, con la operación. La báscula cobra al registrar el camión; el montacargas, al terminar el uso; la guía, al confirmar la salida; y el almacenamiento, al confirmar el depósito.” |
| 2 | En «Pendientes», pestaña «Báscula», señala un «Borrador a crédito» y un «Pagada sin N.º SIIGO». | “Báscula, guía y montacargas pueden pagarse de contado o quedar por facturar. Los dos llegan aquí, a Pendientes.” |
| 3 | En «Almacenamiento», abre un depósito y señala «Períodos y facturas». | “El almacenamiento siempre es a crédito, y se cobra por períodos, por adelantado.” |
| 4 | Señala las columnas «Período» y «Fecha límite». | “Cada período tiene una fecha límite. Si después de esa fecha queda mercancía en la bodega, el sistema abre el período siguiente, con su propio cobro.” |
| 5 | Pulsa «Facturar» y señala las dos líneas. | “El primer período cobra toda la mercancía que ingresó y, si la tarifa la incluye, la papelería. Los siguientes no llevan papelería y se calculan con la mercancía que queda en bodega.” |
| 6 | Señala la columna «Método cálculo» y cierra. | “Aquí ves de dónde sale la tarifa: primero, del acuerdo del cliente; si no tiene, de la tarifa del servicio; y si tampoco hay, del precio base.” |

**Cierre:** Ya sabes de dónde sale cada cobro. En el siguiente video vas a recorrer Pendientes.

### 3.2 · Pendientes
**Duración:** 1:19 · **Rol:** Facturación

**OBJETIVO** · Encontrar lo que falta por facturar y entender por qué está ahí.
**GRABA CON** · `video.facturacion` (C6).
**REQUISITOS** · Cobros pendientes de los cuatro servicios.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Entra a `Facturación › Pendientes` y señala las pestañas. | “Pendientes reúne lo que falta por facturar. Hay una pestaña por servicio, y el número te dice cuántos cobros tiene cada una.” |
| 2 | En «Báscula», abre un tiquete a crédito. **Verás:** «Borrador a crédito» y su explicación. | “Elige un cobro de la lista. A la derecha ves su detalle y, debajo de la etiqueta, por qué está pendiente. Este es a crédito y falta facturarlo.” |
| 3 | Abre un tiquete de contado. **Verás:** «Pagada sin N.º SIIGO». | “Y este el cliente ya lo pagó, pero todavía no tiene número de SIIGO.” |
| 4 | En «Almacenamiento», abre un depósito y señala la etiqueta «Período anterior». | “En Almacenamiento, período anterior quiere decir que el período ya terminó y sigue sin facturar. Período actual, que sigue abierto; también se puede facturar.” |
| 5 | Baja a las pestañas del depósito y abre «Mercancía» y «Salidas». | “Más abajo están los terceros, la mercancía, los levantes, las entradas y las salidas del depósito, para revisar sin cambiar de pantalla.” |
| 6 | Busca por la placa del camión. | “Puedes buscar por número de depósito, placa, tiquete, manifiesto o NIT.” |
| 7 | Borra la búsqueda, abre «Filtros», elige un «Motivo» y pulsa «Aplicar». Luego, «Limpiar filtros». | “Con Filtros acotas por motivo, fecha, modalidad o cliente. Aplica, y cuando termines, limpia los filtros.” |
| 8 | Abre «Orden» y elige «Mayor pendiente». | “Y con Orden decides qué va primero: lo más reciente, lo que lleva más días o lo de mayor valor.” |

**Cierre:** Ya sabes encontrar lo que falta por facturar. En el siguiente video vas a facturar un cobro de contado.

### 3.3 · Facturar un cobro de contado
**Duración:** 0:51 · **Rol:** Facturación

**OBJETIVO** · Ponerle el N.º SIIGO a un cobro que el cliente ya pagó.
**GRABA CON** · `video.facturacion` (C6).
**REQUISITOS** · Un pesaje pagado en Báscula, sin N.º SIIGO.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | En «Pendientes», pestaña «Báscula», abre el cobro «Pagada sin N.º SIIGO». | “El cliente ya pagó este cobro en la báscula. Solo falta su factura de SIIGO.” |
| 2 | Pulsa «Facturar» y señala el resumen, con lo pagado y el saldo. | “Presiona Facturar. El valor no se cambia, porque ya se recibió el dinero; por eso el saldo está en cero.” |
| 3 | Revisa «Tercero». | “Revisa a nombre de quién va. Si el cliente pidió la factura a nombre de otro, cámbialo aquí.” |
| 4 | Escribe el N.º SIIGO y pulsa el botón de facturar. | “Escribe el número de la factura que hiciste en SIIGO y factura.” |
| 5 | Entra a `Facturación › Archivadas`. **Verás:** la factura «Pagada». | “El cobro sale de Pendientes. Como ya está pagada, la factura queda en Archivadas.” |
| 6 | En «Acciones» de la fila, señala «Corregir N.º SIIGO» y «Descargar PDF». | “Si te equivocaste en el número, corrígelo desde sus acciones. Ahí también descargas el PDF.” |

**Cierre:** Ya sabes facturar un cobro de contado. En el siguiente video vas a facturar almacenamiento.

### 3.4 · Facturar almacenamiento
**Duración:** 1:05 · **Rol:** Facturación

**OBJETIVO** · Revisar el cálculo, las retenciones y el vencimiento, y emitir la factura de un período.
**GRABA CON** · `video.facturacion` (C6).
**REQUISITOS** · Un depósito por facturar, de un cliente con tarifa, plazo de pago y retenciones.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | En «Pendientes», pestaña «Almacenamiento», abre el depósito y pulsa «Facturar». | “Abre el depósito y presiona Facturar. Si tiene varios períodos pendientes, se factura primero el más antiguo.” |
| 2 | Señala «Destinatario», «Fecha de la factura» y «Vence el». | “Revisa el destinatario y la fecha. El vencimiento sale solo, con el plazo de pago del cliente.” |
| 3 | En la primera línea, pulsa el botón de ayuda. **Verás:** el panel «¿Cómo se calculó?». | “¿De dónde sale el valor? Presiona el signo de pregunta. Aquí están la fórmula, los datos de la tarifa y los del depósito.” |
| 4 | Baja hasta «Cálculo aplicado» y cierra el panel. | “Y abajo, la cuenta completa, paso a paso. Es lo que le explicas al cliente si pregunta.” |
| 5 | Señala «Retenciones» y el botón «Agregar». | “Las retenciones vienen de las condiciones del cliente. Puedes corregirlas, quitarlas o agregar otra, solo para esta factura.” |
| 6 | Señala «Neto a recibir» y escribe el N.º SIIGO. | “El neto a recibir es lo que el cliente te va a pagar. Escribe el número de SIIGO.” |
| 7 | Pulsa el botón de facturar. **Verás:** el aviso y el depósito con el período siguiente. | “Y factura. El depósito queda con el período siguiente por facturar.” |

**Cierre:** Ya sabes facturar almacenamiento. En el siguiente video vas a corregir el cliente y el tipo de mercancía.

### 3.5 · Cliente y tipo de mercancía
**Duración:** 0:55 · **Rol:** Facturación

**OBJETIVO** · Asignar el tipo de mercancía y corregir el cliente al que se le cobra un depósito.
**GRABA CON** · `video.facturacion` (C6).
**REQUISITOS** · Un depósito confirmado sin tipo de mercancía y otro con su cobro en Pendientes.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | En «Pendientes», señala el aviso amarillo de arriba. | “El almacenamiento se cobra con la tarifa del cliente, que puede cambiar según el tipo de mercancía. Sin cliente, no se cobra. Sin tipo, se cobra con la tarifa general. Este aviso te dice cuántos depósitos están así.” |
| 2 | Pulsa «Ver depósitos» y señala la columna con lo que falta. | “Presiona Ver depósitos. Aquí ves cuáles son y qué le falta a cada uno.” |
| 3 | En el depósito, pulsa «Asignar», elige el «Tipo de mercancía» y guarda. | “Asigna el tipo y guarda. El tipo de mercancía lo pones tú, desde Facturación.” |
| 4 | Cierra la ventana y abre el depósito en «Almacenamiento». **Verás:** su tipo de mercancía. | “El sistema vuelve a calcular el cobro con ese dato, y el aviso desaparece.” |
| 5 | Abre otro depósito y pulsa «Cambiar». | “Si el cliente o el tipo de otro depósito están mal, ábrelo y presiona Cambiar.” |
| 6 | Elige otro cliente y guarda. **Verás:** el nuevo valor. | “Elige el correcto y guarda. El cobro se calcula otra vez, con la tarifa del nuevo cliente.” |

**Cierre:** Ya sabes corregir a quién y cómo se le cobra. En el siguiente video vas a ajustar un valor y a agregar líneas.

### 3.6 · Ajustar un valor y agregar líneas
**Duración:** 1:02 · **Rol:** Facturación

**OBJETIVO** · Cambiar el valor de una línea y cobrar algo adicional en la misma factura.
**GRABA CON** · `video.facturacion` (C6).
**REQUISITOS** · Un depósito y un uso de montacargas por facturar.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Abre «Facturar» de un depósito y cambia el «Total con IVA» de la primera línea. | “Si acordaste otro valor con el cliente, cambia el total de la línea. El total incluye el IVA; el sistema separa la base.” |
| 2 | Señala el icono azul junto al valor. | “El icono azul te recuerda el valor calculado. El cambio queda como un ajuste en la factura.” |
| 3 | Pulsa «Agregar línea» y llena los datos. | “Para cobrar algo adicional, presiona Agregar línea. Elige el servicio, describe el cobro y escribe la cantidad y el valor unitario, sin IVA.” |
| 4 | Señala el total y pulsa «Agregar». **Verás:** la línea «Agregada a mano». | “Revisa el total y agrégala. La línea queda marcada como agregada a mano.” |
| 5 | Señala el botón «Quitar la línea» y el resumen. | “El resumen se actualiza. Si te arrepientes, quita la línea con la equis. Las que calculó el sistema no se quitan.” |
| 6 | Cierra, entra a «Montacargas» y abre «Facturar». **Verás:** «Valor fijado». | “En báscula y montacargas verás la marca Valor fijado: el valor quedó definido cuando se prestó el servicio.” |

**Cierre:** Ya sabes ajustar una factura antes de emitirla. En el siguiente video vas a unir varios cobros en una sola factura.

### 3.7 · Consolidar facturas a crédito
**Duración:** 1:05 · **Rol:** Facturación

**OBJETIVO** · Unir los cobros a crédito de un cliente en una sola factura.
**GRABA CON** · `video.facturacion` (C6).
**REQUISITOS** · Dos depósitos del mismo cliente por facturar.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | En «Pendientes», abre «Consolidar facturas» y señala las dos opciones. | “Con Consolidar facturas unes varios cobros en una sola factura. Almacenamiento junta lo que deben los depósitos de un cliente. Otros servicios es para báscula, guía y montacargas.” |
| 2 | Elige «Almacenamiento». | “Vamos con Almacenamiento. La lista trae los períodos y los demás cobros a crédito de esos depósitos.” |
| 3 | Marca un período de cada depósito y señala el resumen de abajo. | “Marca los cobros. Todos deben ser del mismo cliente, y de cada depósito entra un solo período. Abajo ves cuánto suman.” |
| 4 | Pulsa «Siguiente: facturar». | “Sigue al segundo paso.” |
| 5 | Señala las líneas y el destinatario. | “Aquí están las líneas de los dos cobros. Puedes ajustar valores y agregar líneas, igual que en una factura normal.” |
| 6 | Escribe el N.º SIIGO y factura. | “Escribe el número de SIIGO y factura.” |
| 7 | Entra a «Facturas» y abre la pestaña «Consolidadas». **Verás:** la factura con sus dos depósitos. | “Toda factura que une dos o más cobros queda en la pestaña Consolidadas.” |

**Cierre:** Ya sabes unir cobros a crédito. En el siguiente video vas a unir cobros que ya están pagados.

### 3.8 · Consolidar cobros de contado
**Duración:** 1:00 · **Rol:** Facturación

**OBJETIVO** · Ponerle un solo N.º SIIGO a varios cobros que ya están pagados.
**GRABA CON** · `video.facturacion` (C6).
**REQUISITOS** · Dos pesajes pagados de contado, sin N.º SIIGO.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | En «Consolidar facturas», elige «Otros servicios». | “Un cliente pagó varios servicios y quiere una sola factura. Abre Consolidar facturas y elige Otros servicios.” |
| 2 | Señala «De contado» y «A crédito». | “Deja De contado para ver los cobros ya pagados. Los de contado y los de crédito nunca se mezclan.” |
| 3 | Marca los dos cobros y pulsa «Siguiente: facturar». | “Marca los cobros y sigue.” |
| 4 | Señala el tercero y la fecha. | “Elige a nombre de quién va la factura. La fecha es la del cobro más antiguo, y el saldo queda en cero.” |
| 5 | Escribe el N.º SIIGO y factura. | “Escribe el número de SIIGO y factura. Los cobros quedan en un grupo, con el mismo número.” |
| 6 | Entra a «Archivadas», pestaña «Consolidadas», y abre la fila. | “La encuentras en Archivadas, en Consolidadas. Al abrir la fila ves cada cobro del grupo.” |
| 7 | En «Acciones», pulsa «Descargar PDF» y muestra el PDF. | “Y el PDF sale con todos los cobros juntos.” |

**Cierre:** Ya sabes consolidar cobros de contado. En el siguiente video vas a consultar las facturas.

### 3.9 · Facturas y Archivadas
**Duración:** 0:54 · **Rol:** Facturación

**OBJETIVO** · Encontrar una factura, ver su detalle y saber en qué lista queda.
**GRABA CON** · `video.facturacion` (C6).
**REQUISITOS** · Facturas de almacenamiento aprobada, con pago parcial y vencida, y una pagada.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Entra a `Facturación › Facturas` y señala las pestañas. | “En Facturas están las que faltan por cobrar, separadas por servicio.” |
| 2 | En «Almacenamiento», señala «Valor · Saldo» y «Estado». | “De cada una ves cuánto vale, cuánto falta por pagar y su estado: aprobada, con pago parcial o vencida.” |
| 3 | En el filtro de «Estado», elige «Vencida» y luego limpia. | “Debajo de cada título hay un filtro. Por ejemplo, para ver solo las vencidas.” |
| 4 | Abre la fila de una factura. **Verás:** servicios, pagos y retenciones. | “Con la flecha abres la fila: los servicios que cobra, los pagos y las retenciones.” |
| 5 | En «Acciones», pulsa «Ver detalle» y recorre la página. | “Ver detalle abre la factura completa: el total, lo pagado, las líneas y el historial.” |
| 6 | Entra a `Facturación › Archivadas`. | “Cuando una factura se paga o se anula, pasa a Archivadas. La tabla es la misma.” |

**Cierre:** Ya sabes consultar tus facturas. En el siguiente video vas a registrar pagos.

### 3.10 · Pagos
**Duración:** 1:03 · **Rol:** Facturación

**OBJETIVO** · Registrar pagos completos o parciales, adjuntar el comprobante y anular un pago equivocado.
**GRABA CON** · `video.facturacion` (C6).
**REQUISITOS** · Dos facturas de almacenamiento por cobrar.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | En «Facturas», pestaña «Almacenamiento», pulsa «Pagar» en la primera factura. | “Para registrar un pago, busca la factura y presiona Pagar. Si te pagaron todo, elige efectivo o transferencia, y listo.” |
| 2 | Elige «Otro valor». | “Si es un abono, o si tienes el comprobante, elige Otro valor.” |
| 3 | Escribe el monto, elige el método y escribe la referencia. | “Escribe cuánto pagó, la fecha, el método y la referencia.” |
| 4 | Adjunta el comprobante y registra el pago. | “Adjunta el comprobante y registra. La factura queda con pago parcial y te muestra el saldo.” |
| 5 | En la segunda factura, pulsa «Pagar» y elige «Pago completo por transferencia». **Verás:** la factura sale de la lista. | “Con un pago completo, la factura queda pagada y pasa a Archivadas.” |
| 6 | Entra a `Facturación › Pagos` y abre «Almacenamiento». | “En Pagos están todos los pagos, con su comprobante. También puedes registrar uno desde aquí, con Agregar pago.” |
| 7 | Abre la factura desde su número y, en «Pagos», pulsa «Anular pago». Escribe el motivo y confirma. | “Si un pago quedó mal, abre la factura y anúlalo, con el motivo. El saldo vuelve a subir, y el pago queda tachado, para que haya registro.” |

**Cierre:** Ya sabes registrar y anular pagos. En el siguiente video vas a anular y a refacturar.

### 3.11 · Anular, refacturar y revisar alertas
**Duración:** 1:09 · **Rol:** Facturación

**OBJETIVO** · Anular una factura con su nota crédito, volver a facturar el período y atender una alerta.
**GRABA CON** · `video.facturacion` (C6).
**REQUISITOS** · Dos facturas de almacenamiento emitidas y una de báscula cuyo pesaje se anuló.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | En «Facturas», pestaña «Almacenamiento», elige «Anular» en «Acciones». | “Si una factura quedó mal, anúlala desde sus acciones.” |
| 2 | Escribe el N.º de la nota crédito y el motivo, y pulsa «Anular». | “Haz primero la nota crédito en SIIGO, y escribe aquí su número y el motivo.” |
| 3 | Vuelve a «Pendientes», pestaña «Almacenamiento». **Verás:** el depósito con «Anulada». | “El período vuelve a Pendientes, con la etiqueta Anulada, porque falta cobrarlo de nuevo.” |
| 4 | Pulsa «Refacturar» y confirma. **Verás:** la ventana de facturar con el borrador nuevo. | “Presiona Refacturar y confirma. El sistema crea un borrador nuevo con el mismo cobro, para que corrijas y factures.” |
| 5 | Cierra. En otro depósito anulado, abre las acciones y elige «Descartar». Escribe el motivo y confirma. | “Si ese período ya no se va a cobrar, elige Descartar en vez de refacturar. Sale de Pendientes, con el motivo.” |
| 6 | En la pestaña «Báscula», abre el cobro con «Origen anulado». | “A veces anulan un pesaje que ya tenía factura. El sistema no toca una factura con número de SIIGO: te avisa.” |
| 7 | En sus acciones, elige «Marcar como revisada», escribe el motivo y confirma. | “Revisa el caso. Si la factura se queda como está, márcala como revisada. Si no, anúlala.” |

**Cierre:** Ya sabes corregir una factura emitida. En el siguiente video vas a registrar la tasa de la semana.

### 3.12 · La tasa de la semana
**Duración:** 1:00 · **Rol:** Facturación y Comercio Exterior

**OBJETIVO** · Registrar la tasa de cambio cuando el sistema la pide y saber dónde se corrige.
**GRABA CON** · `video.facturacion` (C6) y `video.comext` (C5).
**REQUISITOS** · Una tasa que vence hoy, sin la de la semana siguiente.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | En «Pendientes», señala el aviso de la tasa. | “El valor de la mercancía está en dólares. Por eso el sistema necesita la tasa de cambio de cada semana. Este aviso sale cuando la tasa está por vencer.” |
| 2 | Pulsa «Registrar tasa». **Verás:** las fechas de la semana siguiente ya puestas. | “Presiona Registrar tasa. Las fechas ya vienen puestas: es la semana siguiente.” |
| 3 | Escribe la tasa y pulsa «Registrar». | “Escribe la tasa y registra. El aviso desaparece.” |
| 4 | Entra con la cuenta de Comercio Exterior, con la tasa ya vencida. **Verás:** la ventana «Tasa de cambio vencida». | “Si nadie la registra y se vence, el sistema se detiene para Facturación y para Comercio Exterior. Cualquiera de los dos la puede registrar.” |
| 5 | Escribe la tasa y pulsa «Registrar». | “Escríbela, registra, y todos siguen trabajando.” |
| 6 | Entra a `Configuración › Generales › Tasas de cambio` y señala «Consulta automática» y «Editar». | “En Tasas de cambio está el historial. Con la consulta automática encendida, el sistema busca la tasa oficial por ti. Y si una quedó mal, la editas.” |

**Cierre:** Ya sabes mantener la tasa al día. En el siguiente video vas a ver qué pasa con las facturas vencidas.

### 3.13 · Facturas vencidas y bloqueo de salidas
**Duración:** 1:00 · **Rol:** Facturación y Comercio Exterior

**OBJETIVO** · Saber cuándo se bloquean las salidas de un cliente y cómo se levanta el bloqueo.
**GRABA CON** · `video.facturacion` (C6) y `video.comext` (C5).
**REQUISITOS** · Un cliente con una factura vencida hace más de treinta días y una salida en Borrador.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | En «Facturas», pestaña «Almacenamiento», señala la factura «Vencida». | “Una factura se vence cuando pasa su fecha de pago y todavía tiene saldo.” |
| 2 | Entra a `Tarifas y acuerdos › Clientes y acuerdos`, pulsa «Configurar» en el cliente y señala «Plazo de pago» y «Límite de crédito». | “El plazo de pago y el límite de crédito de cada cliente están en Clientes y acuerdos. El límite es opcional.” |
| 3 | Muestra una diapositiva con los dos motivos de bloqueo. | “Las salidas de un cliente se bloquean por dos motivos: si su saldo por cobrar pasa el límite de crédito, o si tiene una factura muy vencida.” |
| 4 | Entra con Comercio Exterior, abre la salida e intenta confirmarla. **Verás:** el mensaje del bloqueo. | “A Comercio Exterior le sale este mensaje al confirmar la salida, con la razón. Todo lo demás sigue funcionando: solo se detiene la salida.” |
| 5 | Vuelve a Facturación y registra el pago completo de la factura. | “Para levantar el bloqueo, registra el pago del cliente.” |
| 6 | Entra de nuevo con Comercio Exterior y confirma la salida. **Verás:** la salida confirmada. | “Y la salida se confirma de inmediato. No hay que desbloquear nada a mano.” |

**Cierre:** Ya sabes cómo funciona el bloqueo. En el siguiente video vas a sacar los reportes de Facturación.

### 3.14 · Reportes de Facturación
**Duración:** 0:49 · **Rol:** Facturación

**OBJETIVO** · Sacar los cobros de un servicio, la historia de un depósito, la facturación del año y el informe de póliza.
**GRABA CON** · `video.facturacion` (C6).
**REQUISITOS** · Facturas emitidas, cobros de báscula y un depósito con levante.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Entra a `Reportes › Facturación › Cobros por servicio`, elige «Báscula» y pulsa «Consultar». | “Cobros por servicio lista los cobros de báscula, guía, montacargas o almacenamiento, entre dos fechas.” |
| 2 | Señala «Exportar Excel» y «Descargar PDF». | “Lo descargas en Excel o en PDF.” |
| 3 | Entra a «Facturación por CPI», escribe el número del depósito y consulta. | “Facturación por C P I cuenta la historia de un depósito: la mercancía, las salidas y todas sus facturas. Búscalo por su número.” |
| 4 | Entra a «Facturación anual», consulta y abre un mes. | “Facturación anual suma las facturas de cada mes. Abre un mes para ver cuáles son.” |
| 5 | Entra a «Póliza», consulta y abre el detalle de un mes. | “Y Póliza muestra, mes por mes, el valor en aduanas de los levantes, para el informe de la aseguradora. Con el nombre del mes abres su detalle.” |

**Cierre:** Ya conoces todo el trabajo de Facturación, de la operación al reporte.

## Serie 4 · Vigilancia

Ingreso y salida de vehículos en portería.

### 4.1 · Registrar el ingreso
**Duración:** 1:24 · **Rol:** Operario vigilancia

**OBJETIVO** · Registrar la entrada de un camión con su placa y su motivo.
**GRABA CON** · `video.vigilancia` (C2).
**REQUISITOS** · Dos camiones en planta (VID107 y VID102). VID101 sin registrar: se crea en cámara.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Abre `Vigilancia › Ingreso`. **Verás:** «Registrar ingreso» a la izquierda; a la derecha, «En planta ahora» y «Movimientos de hoy». | “En este video vas a registrar la entrada de un camión. A la derecha ves cuántos vehículos hay en planta y los ingresos de hoy.” |
| 2 | Escribe «vid 101» en «Placa». **Verás:** que queda VID101. | “Escribe la placa. El sistema quita los espacios y la pasa a mayúsculas. Si el camión viene por primera vez, se crea solo.” |
| 3 | En «Motivo de ingreso» escribe «descargue» y elige «Descargue mercancia importacion». | “Elige el motivo. Puedes escribir unas letras para encontrarlo más rápido. El motivo decide a dónde sigue el camión: a Báscula o directo a Bodega.” |
| 4 | En «Observaciones» escribe Carta porte DEMO-CP-0001. | “Las observaciones son opcionales. Sirven para dejar un dato útil, como la carta porte o un sello roto.” |
| 5 | Señala «Fecha y hora de ingreso», arriba a la derecha. Escribe una hora anterior y pulsa «Usar la hora actual». | “La hora se pone sola. Pero si anotaste el camión en papel, escribe aquí la hora en que llegó. Con Usar la hora actual, el campo vuelve a la de este momento.” |
| 6 | Pulsa «Registrar ingreso». **Verás:** el aviso verde con la placa y la hora, y un vehículo más en «En planta ahora». | “Presiona Registrar ingreso. El aviso verde confirma la placa y la hora. El camión ya cuenta como uno más en planta.” |
| 7 | Escribe VID102. **Verás:** «No se puede abrir otro ingreso.» y «Registrar su salida». | “Si el camión ya está en planta, el sistema avisa y no deja abrir otro ingreso. Primero hay que registrar su salida, y desde aquí mismo puedes ir a hacerlo.” |
| 8 | Pulsa «Limpiar». **Verás:** el formulario vacío y los atajos «Enter» y «Esc». | “Limpiar borra el formulario. También puedes usar el teclado: Enter registra y Escape limpia.” |

**Cierre:** El ingreso quedó registrado. En el siguiente video vas a registrar la salida.

### 4.2 · Registrar la salida
**Duración:** 1:09 · **Rol:** Operario vigilancia

**OBJETIVO** · Registrar la salida de un camión y saber qué hacer cuando el sistema no la permite.
**GRABA CON** · `video.vigilancia` (C2).
**REQUISITOS** · Cuatro camiones en planta: VID104 (cuatro días), VID107, VID102 (con un pesaje de báscula sin terminar) y VID101. Límites de tiempo en planta: amarillo a los 3 días y rojo a los 7.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Abre `Vigilancia › Salida`. **Verás:** los camiones en planta, con el tiempo que lleva cada uno en «En planta»; el de VID104, en color. | “En este video vas a registrar la salida de un camión. Aquí están todos los que siguen en planta y el tiempo que llevan. Si el tiempo sale en color, el camión se ha demorado más de lo normal.” |
| 2 | Escribe «vid107» en el filtro «Placa». **Verás:** solo VID107. | “Escribe la placa para encontrar el camión. Puedes usar minúsculas.” |
| 3 | Pulsa «Registrar salida». **Verás:** la fila resaltada con «Cancelar» y «Confirmar salida». | “Presiona Registrar salida. El sistema te pide confirmar en la misma fila. Revisa que la placa sea la correcta.” |
| 4 | Pulsa «Confirmar salida». **Verás:** el aviso verde con la hora y el tiempo en planta; VID107 sale de la lista. | “Presiona Confirmar salida. El aviso muestra la hora y cuánto tiempo estuvo el camión, que ya no aparece en la lista.” |
| 5 | Escribe «vid102» y pulsa Enter dos veces. **Verás:** el aviso de que el camión tiene un pesaje de báscula sin terminar. | “También puedes usar el teclado: Enter para pedir la salida y Enter para confirmarla. Este camión no puede salir, porque tiene un pesaje sin terminar. Báscula debe terminarlo o anularlo primero.” |
| 6 | Pulsa «Cancelar» y escribe «vid999». **Verás:** «no tiene un ingreso abierto» y el enlace «Registrar ingreso →». | “Si la placa no tiene un ingreso abierto, el sistema te avisa. Verifica que esté bien escrita y, si el camión apenas llega, registra su ingreso.” |

**Cierre:** La salida quedó registrada. En el siguiente video vas a consultar el historial y a corregir un ingreso.

### 4.3 · Historial y correcciones
**Duración:** 1:15 · **Rol:** Operario vigilancia

**OBJETIVO** · Consultar los ingresos, saber en qué área está cada camión y corregir un dato mal registrado.
**GRABA CON** · `video.vigilancia` (C2).
**REQUISITOS** · Cuatro ingresos, uno en cada estado: VID190 (en patio, con la placa mal escrita), VID102 (en báscula), VID109 (en bodega) y VID107 (salió).

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Abre `Vigilancia › Historial`. **Verás:** los ingresos con su placa, motivo, estado, ingreso y salida. | “En este video vas a consultar el historial y a corregir un ingreso. Aquí quedan todos los camiones, con su hora de ingreso y de salida.” |
| 2 | Señala los estados «En patio», «En báscula», «En bodega» y «Salió». | “El estado te dice dónde va el camión. En patio, todavía no lo ha atendido nadie. En báscula y en bodega, ya lo atendió esa área. Salió, ya no está en planta.” |
| 3 | Escribe VID190 en el filtro de «Placa». **Verás:** solo ese ingreso. | “Este camión quedó con la placa mal escrita. Búscalo con el filtro de la columna Placa.” |
| 4 | En la columna «Acciones», pulsa el lápiz («Corregir»). | “En la columna Acciones, presiona el lápiz para corregirlo.” |
| 5 | Cambia la placa a VID110 y señala «Motivo de la corrección (opcional)». **Verás:** en «Cambios», el dato anterior y el nuevo. | “Escribe la placa correcta. Abajo ves el dato anterior y el nuevo. Explicar por qué la corriges es opcional: si lo dejas vacío, el sistema anota qué dato cambió. Así también corriges el motivo y la hora de ingreso.” |
| 6 | Pulsa «Guardar corrección» y luego «Limpiar filtros». **Verás:** el aviso «Ingreso corregido.» y la marca «Corregido». | “Presiona Guardar corrección. Al limpiar los filtros, el ingreso aparece con la placa correcta y la marca Corregido.” |
| 7 | Pulsa el ojo («Ver detalle»). **Verás:** «Última corrección», con la fecha y quién la hizo. | “El ojo abre el detalle del ingreso. Ahí queda la fecha de la última corrección y quién la hizo.” |

**Cierre:** Ya sabes consultar el historial y corregir un ingreso. Con esto terminas la serie de Vigilancia.

## Serie 5 · Báscula

Registro, cobro, tiquete y repesaje de los camiones.

### 5.1 · La cola de camiones
**Duración:** 1:14 · **Rol:** Operario báscula

**OBJETIVO** · Encontrar un camión en la cola, saber qué le falta y empezar o continuar su registro.
**GRABA CON** · `video.bascula` (C3).
**REQUISITOS** · Cinco camiones en la cola: VID102 y VID105 sin iniciar, PVD1001 por pesar, VID101 por cobrar y VID106 por repesar.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Abre `Báscula › Proceso de pesaje`. **Verás:** los camiones que esperan, con su estado y el tiempo de espera. | “En este video vas a conocer la cola de Báscula. Aquí aparecen los camiones que registró Vigilancia y que todavía tienen algo pendiente. El último en llegar queda de primero.” |
| 2 | Señala las pestañas «Sin iniciar», «Por pesar», «Por cobrar» y «Por repesar». | “Las pestañas dicen qué falta. Sin iniciar: nadie lo ha atendido. Por pesar: falta el primer peso. Por cobrar: ya se pesó y falta el cobro. Por repesar: falta el segundo peso.” |
| 3 | Pulsa «Por cobrar». **Verás:** solo VID101, con su mercancía, su documento y sus pesos. | “Al abrir una pestaña ves solo esos camiones, con su mercancía, su documento y sus pesos.” |
| 4 | Vuelve a «Todos» y escribe «vid105» en el filtro de «Placa». | “Para encontrar un camión, escribe su placa. También puedes buscar por la mercancía o por el documento.” |
| 5 | Pulsa «Atender». **Verás:** las opciones «Entrada», «Salida» y «Solo pesaje». | “Atender abre un camión nuevo. El sistema pregunta qué vas a registrar: una entrada, una salida o solo un pesaje.” |
| 6 | Cierra el menú, borra el filtro y pulsa «Continuar» en VID101. **Verás:** el paso «Cobro». | “En los camiones que ya empezaste, el botón dice Continuar. Te lleva directo al paso que falta.” |
| 7 | Pulsa «Cola» y luego vuelve con la flecha. **Verás:** el panel «Camiones en cola». | “Mientras atiendes un camión, el botón Cola te deja pasar a otro. La flecha te devuelve a la lista.” |

**Cierre:** Ya sabes usar la cola. En el siguiente video vas a registrar un solo pesaje.

### 5.2 · Solo pesaje
**Duración:** 1:11 · **Rol:** Operario báscula

**OBJETIVO** · Pesar y cobrar un camión que no deja ni retira mercancía.
**GRABA CON** · `video.bascula` (C3).
**REQUISITOS** · VID102 en la cola, sin iniciar, y su conductor en el catálogo.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | En la fila de VID102, pulsa «Atender» y elige «Solo pesaje». | “En este video vas a registrar un solo pesaje: un camión que viene a pesarse, sin dejar ni retirar mercancía. Presiona Atender y elige Solo pesaje.” |
| 2 | En «Buscar conductor» escribe «mario» y elígelo. | “La empresa y el país ya vienen con la placa, porque este camión había estado aquí. Busca al conductor por su nombre o su documento. Si es nuevo, créalo con el botón del más.” |
| 3 | Señala «Tercero (nombre o NIT, opcional)» y «Req. 2.º pesaje», apagado. | “El tercero es opcional. El segundo pesaje viene apagado: enciéndelo solo si el camión va a volver a pesarse.” |
| 4 | Escribe 18450 en «P. Indicador» y pulsa «Guardar». **Verás:** el paso «Cobro». | “Escribe el peso que marca el indicador y presiona Guardar.” |
| 5 | Elige «Consumidor final», deja «Pago inmediato» y «Efectivo», y pulsa «Cobrar». | “Elige a quién se le cobra y cómo paga. En este caso es el consumidor final y paga en efectivo. Presiona Cobrar.” |
| 6 | Pulsa «Imprimir» y confirma en la ventana. **Verás:** el tiquete. | “El pesaje quedó registrado. Presiona Imprimir, revisa lo que va a salir y confirma. Este es el tiquete que le entregas al conductor.” |
| 7 | Pulsa «Finalizar». **Verás:** la cola sin VID102. | “Presiona Finalizar. El camión ya no está en la cola y puede salir.” |

**Cierre:** El pesaje quedó registrado y cobrado. En el siguiente video vas a registrar una entrada de importación.

### 5.3 · Entrada de importación
**Duración:** 1:19 · **Rol:** Operario báscula

**OBJETIVO** · Registrar un camión que trae mercancía de importación y tomar su primer peso.
**GRABA CON** · `video.bascula` (C3).
**REQUISITOS** · VID101 en la cola, sin iniciar, y su conductor en el catálogo.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | En la fila de VID101, pulsa «Atender» y elige «Entrada». **Verás:** el registro, en cuatro partes. | “En este video vas a registrar un camión con mercancía de importación. Presiona Atender y elige Entrada. El registro tiene cuatro partes y se llena de arriba hacia abajo.” |
| 2 | Señala «1. Vigilancia»; en «Buscar conductor» escribe «luis» y elígelo. | “La primera parte ya la llenó Vigilancia. En la segunda, revisa la empresa y el país, y busca al conductor.” |
| 3 | Con «Importación» marcada, escribe DEMO-CP-0001 en «Número de documento» y MAN-DEMO-0001 en «N.º de manifiesto». | “En la tercera, deja marcada Importación. Escribe el número de la carta porte y el del manifiesto. En una importación, los dos son obligatorios.” |
| 4 | Busca «cebolla», elige el producto y escribe 600 en «Cantidad». | “Busca el producto. El embalaje sale solo, y lo puedes cambiar. Escribe la cantidad que dice el documento. Si trae más mercancía, presiona Agregar producto.” |
| 5 | Escribe 34500 en «P. Indicador» y 28000 en «P. Manifiesto». **Verás:** la tara calculada y el peso de la mercancía. | “En la cuarta parte van los pesos. Escribe lo que marca el indicador y el peso del manifiesto. El sistema toma ese peso para la mercancía y calcula la tara.” |
| 6 | Señala «Req. 2.º pesaje», encendido. | “El segundo pesaje viene encendido, porque el camión se vuelve a pesar cuando descarga.” |
| 7 | Pulsa «Guardar». **Verás:** el aviso de que la entrada queda «Por cobrar» y el paso «Cobro». | “Presiona Guardar. El camión queda por cobrar y el sistema te lleva al cobro. Con esta entrada también se creó el depósito.” |

**Cierre:** La entrada quedó registrada. En el siguiente video vas a cobrarla.

### 5.4 · El cobro
**Duración:** 1:11 · **Rol:** Operario báscula

**OBJETIVO** · Elegir a quién se le cobra el pesaje y si paga ahora o queda pendiente.
**GRABA CON** · `video.bascula` (C3).
**REQUISITOS** · VID101 registrado con su primer peso (video 5.3), «Por cobrar».

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | En la fila de VID101, pulsa «Continuar». **Verás:** el paso «Cobro». | “En este video vas a cobrar un pesaje. El cobro se hace después del primer peso. Busca el camión que está por cobrar y presiona Continuar.” |
| 2 | Señala el resumen de «Registro» y «Editar registro». | “Arriba tienes el resumen de lo que registraste. Si algo está mal, corrígelo con Editar registro antes de cobrar.” |
| 3 | Señala las cuatro opciones de «¿A quién se le cobra?». | “Primero elige a quién se le cobra: a un tercero registrado, al conductor, a una persona que no está en el sistema o al consumidor final.” |
| 4 | Con «Tercero registrado», escribe «andina» en «Tercero» y elige el cliente. | “Este pesaje lo paga el cliente. Búscalo por su nombre o su NIT.” |
| 5 | Señala «Pago inmediato» y sus opciones «Efectivo» y «Transferencia». | “Si paga en este momento, deja Pago inmediato y elige efectivo o transferencia. La factura queda pagada de una vez.” |
| 6 | Elige «Pendiente por facturar». **Verás:** el texto que explica que el valor queda en la cuenta del destinatario. | “Si el cliente paga después, elige Pendiente por facturar. El valor queda en su cuenta y Facturación lo incluye en su próxima factura.” |
| 7 | Señala el total y pulsa «Cobrar». **Verás:** el aviso «Cobro pendiente por facturar.» y el paso «Tiquete». | “El valor lo calcula el sistema con la tarifa del cliente. Revísalo y presiona Cobrar. Listo: ya puedes imprimir el tiquete.” |

**Cierre:** El pesaje quedó cobrado. En el siguiente video vas a repesar el camión y a imprimir su tiquete.

### 5.5 · Tiquete y repesaje
**Duración:** 1:11 · **Rol:** Operario báscula

**OBJETIVO** · Tomar el segundo peso del camión, ver el peso real de la mercancía e imprimir el tiquete.
**GRABA CON** · `video.bascula` (C3).
**REQUISITOS** · VID101 cobrado y descargado en Bodega, «Por repesar».

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Pulsa «Por repesar» y, en la fila de VID101, «Continuar». | “En este video vas a repesar un camión que ya descargó y a imprimir su tiquete. Abre la pestaña Por repesar y presiona Continuar.” |
| 2 | Señala «P. Indicador (bruto)» y escribe 6700 en «P. Vehículo / Tara (repesaje)». | “Aquí está el primer peso, cuando el camión llegó cargado. Ahora escribe lo que pesa vacío.” |
| 3 | Señala «P. Mercancía (indicador − tara real)». **Verás:** el peso real y la diferencia con el manifiesto. | “El sistema resta los dos pesos y te da el peso real de la mercancía. Si es distinto del manifiesto, abajo te muestra la diferencia.” |
| 4 | Pulsa «Registrar repesaje». **Verás:** los avisos «Repesaje registrado.» y «El ciclo quedó completo.» | “Presiona Registrar repesaje. Es uno solo por camión y no tiene otro cobro.” |
| 5 | Pulsa «Imprimir». **Verás:** las casillas «Entrada», «Tara» y «Repesaje», y «Incluir recibo». | “Presiona Imprimir y marca lo que debe salir: la entrada, la tara y el repesaje. Si el conductor pide el comprobante del cobro, enciende Incluir recibo.” |
| 6 | Pulsa «Imprimir» en la ventana. **Verás:** el tiquete con sus secciones. | “Este es el tiquete, con cada peso y su hora. También puedes imprimirlo antes del repesaje. En ese caso sale con los datos que haya hasta ese momento.” |
| 7 | Pulsa «Finalizar». **Verás:** la cola sin VID101. | “Presiona Finalizar para volver a la cola. El camión ya terminó en Báscula.” |

**Cierre:** El camión quedó repesado y con su tiquete. En el siguiente video vas a registrar una exportación y una inspección.

### 5.6 · Exportación e inspección física
**Duración:** 1:13 · **Rol:** Operario báscula

**OBJETIVO** · Saber qué cambia en el registro cuando el camión trae una exportación o viene a inspección.
**GRABA CON** · `video.bascula` (C3).
**REQUISITOS** · PVD1001 y VID104 en la cola, sin iniciar, y sus conductores en el catálogo.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Atiende PVD1001 como «Entrada» y elige el conductor. | “En este video vas a ver qué cambia cuando el camión trae una exportación o viene a inspección. Los dos se registran como una entrada.” |
| 2 | Marca «Exportación». **Verás:** que «N.º de manifiesto» ya no es obligatorio. | “Para la primera, marca Exportación. El manifiesto deja de ser obligatorio. El documento y la mercancía sí se piden.” |
| 3 | Escribe el documento, la mercancía y los pesos, y pulsa «Guardar». | “Llena el documento, la mercancía y los pesos, como en una importación, y presiona Guardar.” |
| 4 | Vuelve a la cola, atiende VID104 como «Entrada» y marca «Inspección física». | “Vuelve a la cola. Este otro camión viene a inspección. También es una entrada, pero aquí marcas Inspección física.” |
| 5 | Escribe la «Descripción de la inspección». **Verás:** que el documento, el manifiesto y la mercancía no son obligatorios. | “Aquí lo obligatorio es la descripción. Escribe qué se va a inspeccionar, con diez letras o más. El documento, el manifiesto y la mercancía son opcionales.” |
| 6 | Escribe el peso y pulsa «Guardar». **Verás:** el paso «Cobro». | “Escribe el peso y guarda. De aquí en adelante se cobra, se imprime y se repesa como cualquier otra entrada.” |

**Cierre:** Ya sabes registrar una exportación y una inspección. En el siguiente video vas a sumar otro camión a un depósito.

### 5.7 · Varios camiones con el mismo documento
**Duración:** 1:09 · **Rol:** Operario báscula

**OBJETIVO** · Sumar un camión al depósito que ya abrió otro con el mismo documento.
**GRABA CON** · `video.bascula` (C3).
**REQUISITOS** · VID101 ya registrado con DEMO-CP-0001 (abrió el depósito) y VID105 en la cola, sin iniciar.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Atiende VID105 como «Entrada» y elige el conductor. | “A veces una misma carta porte llega en varios camiones. En este video vas a sumar el segundo camión al depósito que abrió el primero. Regístralo como una entrada.” |
| 2 | Escribe «demo-cp» en «Número de documento» y elige DEMO-CP-0001. | “Escribe el número del documento. Desde la tercera letra, el sistema sugiere los que ya tienen un depósito abierto. Elige el tuyo.” |
| 3 | En «Depósito», señala los datos de la tarjeta y márcala. | “Aparece el depósito, con la transportadora y las placas que ya llegaron. Revisa que sea el correcto y márcalo.” |
| 4 | Señala «Es otro documento: crear depósito nuevo». | “Si solo coincide el número, pero es otra mercancía, marca Es otro documento. El sistema crea un depósito aparte.” |
| 5 | Escribe el manifiesto, la mercancía y los pesos de este camión. | “Escribe el manifiesto, la mercancía y los pesos de este camión. Cada camión lleva los suyos.” |
| 6 | Pulsa «Guardar». **Verás:** el paso «Cobro». | “Presiona Guardar. El camión quedó en el mismo depósito, con su propio tiquete y su propio cobro.” |

**Cierre:** Los dos camiones quedaron en el mismo depósito. En el siguiente video vas a registrar dos documentos de un mismo camión.

### 5.8 · Duplicar una entrada
**Duración:** 1:08 · **Rol:** Operario báscula

**OBJETIVO** · Registrar un camión que trae mercancía de dos documentos.
**GRABA CON** · `video.bascula` (C3).
**REQUISITOS** · VID106 registrado con el primer documento (DEMO-CP-0004), «Por cobrar».

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | En la fila de VID106, pulsa «Continuar» y luego «Editar registro». | “Si un camión trae mercancía de dos documentos, se registran dos entradas. Este ya tiene guardada la primera. Ábrelo y presiona Editar registro.” |
| 2 | Pulsa «Duplicar entrada». **Verás:** el aviso de que se agregó a la cola. | “Presiona Duplicar entrada. Este botón solo funciona cuando la primera ya está guardada.” |
| 3 | Vuelve a la cola. **Verás:** otra fila de VID106 con una «D» y «Duplicada pendiente». | “En la cola aparece otra fila del mismo camión, marcada con una D. Presiona Atender.” |
| 4 | Pulsa «Atender» y señala «Descartar duplicada». **Verás:** las secciones 1 y 2 ya llenas. | “El camión y el conductor ya vienen copiados. Si la creaste por error, quítala con Descartar duplicada.” |
| 5 | Escribe el segundo documento, su mercancía y sus pesos, y pulsa «Guardar». | “Llena el segundo documento, con su mercancía y sus pesos, y presiona Guardar.” |
| 6 | Señala el aviso del cobro y pulsa «Cobrar $ 0». **Verás:** el paso «Tiquete». | “El camión se cobra una sola vez, en la primera entrada. Por eso el cobro de la copia es de cero pesos. Confírmalo para que tenga su tiquete.” |

**Cierre:** El camión quedó con sus dos documentos y un solo cobro. En el siguiente video vas a pesar una salida de mercancía.

### 5.9 · Salida de mercancía
**Duración:** 1:11 · **Rol:** Operario báscula

**OBJETIVO** · Pesar un camión que retira mercancía: vacío al llegar y cargado al salir.
**GRABA CON** · `video.bascula` (C3).
**REQUISITOS** · VID108 en la cola, sin iniciar, con una salida confirmada por Comercio Exterior y su guía.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | En la fila de VID108, pulsa «Atender» y elige «Salida». | “En este video vas a pesar un camión que viene a retirar mercancía. Se pesa vacío al llegar y cargado al salir. Presiona Atender y elige Salida.” |
| 2 | Elige el conductor y señala la tabla de «3. Salida de mercancía». | “Busca al conductor. Abajo aparece la salida que preparó Comercio Exterior para esta placa, con el depósito, la mercancía y la guía.” |
| 3 | Escribe 8200 en «P. Indicador» y pulsa «Guardar». | “Escribe el peso del camión vacío y presiona Guardar.” |
| 4 | Elige «Pendiente por facturar», pulsa «Cobrar» y luego «Finalizar». **Verás:** VID108 «Por repesar». | “Cobra el pesaje como en una entrada y presiona Finalizar. El camión sigue a Bodega para el cargue y queda por repesar.” |
| 5 | Pulsa «Continuar» y escribe 22500 en «P. Al salir (bruto, repesaje)». | “Cuando regresa cargado, presiona Continuar y escribe el nuevo peso. El sistema resta el camión vacío y te da el peso de la mercancía que sale.” |
| 6 | Pulsa «Registrar repesaje». **Verás:** el aviso «El ciclo quedó completo.» | “Presiona Registrar repesaje. Si es una importación sin guía, el sistema no deja cerrar el pesaje: Comercio Exterior debe confirmar la salida primero.” |
| 7 | Pulsa «Finalizar». **Verás:** la cola sin VID108. | “Imprime el tiquete si lo necesitas y presiona Finalizar. Vigilancia ya puede registrar la salida del camión.” |

**Cierre:** La salida quedó pesada. En el siguiente video vas a consultar los historiales y a corregir un registro.

### 5.10 · Historiales: consultar y corregir
**Duración:** 1:16 · **Rol:** Operario báscula

**OBJETIVO** · Encontrar un pesaje anterior, ver su detalle, imprimirlo de nuevo y corregirlo.
**GRABA CON** · `video.bascula` (C3).
**REQUISITOS** · VID101 con su entrada completa y VID102 con un solo pesaje cobrado.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Abre `Báscula › Entradas`. **Verás:** las pestañas «Importación», «Exportación» e «Inspección». | “Báscula tiene tres historiales: Entradas, Salidas y Solo báscula. En Entradas, las pestañas separan las importaciones, las exportaciones y las inspecciones.” |
| 2 | Abre la flecha de la fila de VID101. **Verás:** el depósito, el cobro, la mercancía y los pesos. | “Busca por placa, conductor, documento o tiquete. La flecha de la fila abre el detalle: el depósito, el cobro, la mercancía y los pesos.” |
| 3 | Pulsa «Acciones». **Verás:** «Imprimir», «Ver en pantalla completa», «Editar» y «Anular». | “En Acciones puedes imprimir otra vez el tiquete, editar el registro o anularlo.” |
| 4 | Elige «Ver en pantalla completa» y baja hasta «Correcciones». | “Para corregir un peso, abre la pantalla completa y baja hasta Correcciones.” |
| 5 | En el segundo pesaje, pulsa «Modificar pesaje», escribe 6700 y confirma. | “Presiona Modificar pesaje y escribe el peso correcto. El sistema te muestra la diferencia. Confirma el cambio: queda registrado quién lo hizo.” |
| 6 | Abre `Báscula › Solo báscula` y, en «Acciones» de VID102, elige «Editar». | “En Salidas y en Solo báscula, Editar abre esta ventana. Aquí corriges la placa, el conductor o los pesos.” |
| 7 | Elige el «Tercero» y pulsa «Guardar corrección». | “A este pesaje le faltaba el tercero. Búscalo y guarda la corrección. Si el pesaje ya terminó y cambias la placa o la fecha, puedes escribir el motivo, pero es opcional.” |

**Cierre:** Ya sabes consultar y corregir los pesajes. En el siguiente video vas a anular uno.

### 5.11 · Anular un pesaje
**Duración:** 1:05 · **Rol:** Operario báscula

**OBJETIVO** · Anular un pesaje y entender qué se anula con él.
**GRABA CON** · `video.bascula` (C3).
**REQUISITOS** · VID101 con su entrada completa y recibida en Bodega; su depósito, en Borrador.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Abre `Báscula › Entradas`; en «Acciones» de VID101, elige «Anular». | “En este video vas a anular un pesaje. Hazlo solo si todo el registro está mal. Si es un dato, es mejor corregirlo. En Acciones, elige Anular.” |
| 2 | Señala la lista de lo que se anula. **Verás:** el camión, el depósito, la recepción de Bodega, la mercancía y las facturas. | “Antes de anular, el sistema te muestra todo lo que se va con el pesaje: el depósito, lo que recibió Bodega y las facturas. Léelo completo, porque no se puede deshacer.” |
| 3 | Escribe el «Motivo». | “Escribe por qué lo anulas, con diez letras o más.” |
| 4 | Pulsa «Anular pesaje». **Verás:** «Pesaje anulado», con el resultado. | “Presiona Anular pesaje. Esta ventana te confirma lo que se anuló. Si una factura ya se había registrado en SIIGO, queda para que Facturación la revise.” |
| 5 | Pulsa «Cerrar». **Verás:** la fila en rojo, con el estado «Anulado» y sin «Acciones». | “El pesaje sigue en el historial, en rojo, pero ya no se puede cambiar.” |
| 6 | Abre la flecha de la fila. **Verás:** quién lo anuló, cuándo y por qué. | “En el detalle queda quién lo anuló y el motivo. Si la mercancía ya salió, el sistema no deja anular y te dice qué hay que resolver primero.” |

**Cierre:** El pesaje quedó anulado. En el siguiente video vas a sacar el reporte de Báscula.

### 5.12 · Reporte de báscula
**Duración:** 1:04 · **Rol:** Operario báscula

**OBJETIVO** · Consultar los pesajes de un período y sacar el reporte en PDF o en Excel.
**GRABA CON** · `video.bascula` (C3).
**REQUISITOS** · Cinco pesajes de hoy: dos entradas de importación, una salida, un solo pesaje y una entrada anulada.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Abre `Reportes › Reporte de báscula`. **Verás:** los pesajes de hoy. | “El reporte de Báscula resume los pesajes de un día o de varios. Está en el menú Reportes. Al abrirlo, muestra los de hoy.” |
| 2 | Señala «Desde», «Hasta» y los filtros; elige «Importación» en «Modalidad» y pulsa «Consultar». | “Elige las fechas. Puedes consultar hasta treinta y un días. También puedes filtrar por modalidad, cliente, placa o documento. Después presiona Consultar.” |
| 3 | Pulsa «Limpiar» y señala las tarjetas de totales. | “Limpiar quita los filtros. Arriba tienes los totales: cuántas operaciones hubo, el peso neto y el valor de los cobros.” |
| 4 | Señala «Detalle de Operaciones» y la fila «Anulado». | “En el detalle hay una fila por cada pesaje. Los anulados salen en rojo: cuentan como operación, pero no suman ni peso ni valor.” |
| 5 | Pulsa «Descargar PDF». **Verás:** el reporte en una hoja. | “Con Descargar PDF tienes el reporte listo para imprimir o enviar.” |
| 6 | Pulsa «Exportar Excel». | “Y con Exportar Excel, los mismos datos en una hoja de cálculo. Los dos respetan los filtros que tengas puestos.” |

**Cierre:** Ya sabes sacar el reporte. Con esto terminas la serie de Báscula.

## Serie 6 · Bodega

Recepción, montacargas, despachos, inventario y novedades de la mercancía.

### 6.1 · Recepción de mercancía
**Duración:** 1:09 · **Rol:** Operario bodega

**OBJETIVO** · Recibir la mercancía de un camión pesado: contarla, decir dónde queda y dejar las evidencias.
**GRABA CON** · `video.bodega` (C4).
**REQUISITOS** · VID101 y VID105 pesados en Báscula y sin recibir; VID101, con 600 sacos declarados y más tiempo de espera.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Entra a `Bodega › Recepción`. **Verás:** los camiones pesados que faltan por recibir. | “Aquí están los camiones que Báscula ya pesó y que faltan por recibir. El que más tiempo lleva está de primero. Si se demora mucho, el tiempo cambia a amarillo y después a rojo.” |
| 2 | En «Acciones» de VID101, elige «Completar recepción». | “Cuando termines de descargar, abre Acciones y elige Completar recepción.” |
| 3 | Cambia la «Cantidad recibida» a 590. **Verás:** «Faltan 10 frente a lo declarado». | “La cantidad viene con lo que se declaró. Escribe lo que contaste de verdad. Si faltó mercancía, el sistema te lo muestra y le avisa a Comercio Exterior.” |
| 4 | Elige la «Ubicación en bodega». | “Elige dónde quedó la mercancía. Si se queda sobre el camión, usa el interruptor del patio, y no te pide ubicación.” |
| 5 | Toma la «Firma del conductor» y agrega dos fotos. | “La firma del conductor y las fotos son opcionales. Te sirven de respaldo cuando algo llega incompleto o dañado.” |
| 6 | Agrega la «Cuadrilla de descargue». | “También puedes agregar una observación y la cuadrilla que descargó.” |
| 7 | Pulsa «Completar recepción». **Verás:** el aviso de recepción completada. | “Revisa el total y presiona Completar recepción. El camión sale de la lista y la mercancía queda ubicada en el inventario.” |

**Cierre:** La mercancía quedó recibida. En el siguiente video vas a recibir contenedores completos.

### 6.2 · Recibir unidades de carga
**Duración:** 0:58 · **Rol:** Operario bodega

**OBJETIVO** · Recibir un camión cuya mercancía viene en contenedores, sin contar producto por producto.
**GRABA CON** · `video.bodega` (C4).
**REQUISITOS** · VID105 pesado, con dos contenedores que Comercio Exterior ya registró en la entrada.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | En `Bodega › Recepción`, señala VID105. | “Hay camiones que traen la mercancía en contenedores, tanqueros o remolques. Comercio Exterior los registra en la entrada, y tú los recibes completos.” |
| 2 | En «Acciones», elige «Completar recepción». **Verás:** una tarjeta por contenedor, con lo que trae. | “Abre la recepción. En lugar de cantidades, ves una tarjeta por cada contenedor, con su número y lo que trae.” |
| 3 | Compara el número y activa «Recibida completa» en el primero. **Verás:** «Falta: 1 unidad por confirmar». | “Compara el número con el del contenedor. Si es el mismo, activa Recibida completa. Abajo, el sistema te dice cuántas unidades faltan.” |
| 4 | Activa «Recibida completa» en el segundo. | “Haz lo mismo con los demás. Tienes que confirmarlos todos para poder terminar.” |
| 5 | Pulsa «Completar recepción». | “Agrega la firma o las fotos si las necesitas, y presiona Completar recepción. Si un número no coincide, no la completes: avísale primero a Comercio Exterior.” |

**Cierre:** Los contenedores quedaron recibidos. En el siguiente video vas a recibir un camión que no pasó por báscula.

### 6.3 · Recepción directa
**Duración:** 1:04 · **Rol:** Operario bodega

**OBJETIVO** · Recibir mercancía para inspección de un camión que no pasa por báscula.
**GRABA CON** · `video.bodega` (C4).
**REQUISITOS** · VID109 en planta con el motivo «Solo bodega»; su conductor y su transportadora, en el catálogo.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | En `Bodega › Recepción`, pulsa «Nueva recepción directa». | “La recepción directa es para los camiones que entran con el motivo Solo bodega y no pasan por báscula. Es una excepción: úsala solo en esos casos.” |
| 2 | En la fila de VID109, pulsa «Recibir». | “Aquí aparecen los camiones que puedes recibir así. Busca la placa y presiona Recibir.” |
| 3 | Elige la transportadora y el conductor. | “Primero, la transportadora y el conductor. Los dos son obligatorios.” |
| 4 | Escribe la «Descripción de la inspección». | “La modalidad siempre es inspección. Escribe qué se va a inspeccionar. El documento es opcional.” |
| 5 | Pulsa «Agregar producto», elige el producto y escribe la cantidad declarada. | “Si trae mercancía, agrega el producto y la cantidad declarada.” |
| 6 | Escribe la cantidad descargada y elige la ubicación. | “Después dices cuánto se descargó y dónde quedó. El botón Copiar trae la cantidad declarada.” |
| 7 | Pulsa «Guardar». **Verás:** «Recepción directa registrada». | “Presiona Guardar. El sistema crea un depósito de inspección en borrador, y Comercio Exterior lo completa.” |

**Cierre:** El camión quedó recibido sin pasar por báscula. En el siguiente video vas a registrar el montacargas.

### 6.4 · Montacargas
**Duración:** 1:12 · **Rol:** Operario bodega

**OBJETIVO** · Registrar el uso del montacargas, finalizarlo y cobrarlo.
**GRABA CON** · `video.bodega` (C4).
**REQUISITOS** · VID101 en planta y pesado; tarifas del montacargas creadas.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Entra a `Bodega › Montacargas`. **Verás:** las pestañas «En curso» y «Finalizados». | “En Montacargas llevas los usos en curso y los finalizados. También lo puedes iniciar desde la fila del camión, en Recepción.” |
| 2 | Pulsa «Registrar uso», escribe la placa y pulsa «Buscar». | “Presiona Registrar uso y busca la placa. El camión tiene que estar en planta y ya pesado. El sistema te muestra su depósito.” |
| 3 | Escribe el «Horómetro inicial (horas)», revisa el tipo de vehículo y pulsa «Iniciar uso». | “Escribe el horómetro inicial, revisa el tipo de vehículo y presiona Iniciar uso.” |
| 4 | Al terminar, en «Acciones», elige «Finalizar» y escribe el horómetro final. | “Cuando termine el trabajo, abre Acciones y elige Finalizar. Escribe el horómetro final: el sistema calcula las horas.” |
| 5 | Señala «Valor del servicio (sin IVA)» y activa «Requiere factura». | “El valor llega con la tarifa del tipo de vehículo. Si el cliente necesita factura, activa Requiere factura: se suma el IVA y queda pendiente para Facturación. Si no, el pago se recibe ahí mismo.” |
| 6 | Busca el tercero y pulsa «Finalizar y cobrar». | “Elige a quién se le cobra. Si es un cliente registrado, búscalo por nombre o por NIT. Después presiona Finalizar y cobrar.” |
| 7 | Abre la pestaña «Finalizados». | “El uso pasa a Finalizados, con sus horas y su cobro.” |

**Cierre:** El montacargas quedó registrado y cobrado. En el siguiente video vas a despachar mercancía.

### 6.5 · Ejecutar una salida
**Duración:** 1:11 · **Rol:** Operario bodega

**OBJETIVO** · Cargar un camión según su guía y registrar una salida de patio.
**GRABA CON** · `video.bodega` (C4).
**REQUISITOS** · Dos salidas confirmadas por Comercio Exterior, con guía: una por número de depósito para VID108 y otra por tiquete de entrada.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Entra a `Bodega › Órdenes de salida`. **Verás:** las salidas confirmadas que faltan por despachar. | “En Órdenes de salida están los despachos que Comercio Exterior ya confirmó. Cada uno tiene su camión, la mercancía y el número de la guía.” |
| 2 | En la salida de VID108, pulsa «Ejecutar salida». **Verás:** la guía verificada. | “Busca el camión y presiona Ejecutar salida. Arriba el sistema confirma que la guía está vigente. Puedes descargarla para compararla con la del conductor.” |
| 3 | Señala «de 300» y pulsa «Todo». | “Escribe la cantidad que cargaste. Si es la misma de la guía, presiona Todo. No puedes cargar más. Si cargas menos, el sistema le avisa a Comercio Exterior.” |
| 4 | Agrega la «Cuadrilla que cargó». | “Puedes agregar la firma, las fotos y la cuadrilla que cargó.” |
| 5 | Pulsa «Despachar». **Verás:** el aviso de salida ejecutada. | “Presiona Despachar. La mercancía sale de su ubicación, y el camión pasa a pesarse en Báscula.” |
| 6 | En la otra salida, pulsa «Registrar salida de patio». | “Cuando la mercancía nunca se bajó del camión, la acción se llama Registrar salida de patio. Revisa la placa, la guía y el tiquete.” |
| 7 | Pulsa «Registrar salida de patio». | “Confírmala, y la salida queda completa. Esta no vuelve a pasar por báscula.” |

**Cierre:** Los dos camiones quedaron despachados. En el siguiente video vas a consultar el inventario.

### 6.6 · Inventario y ubicaciones
**Duración:** 0:59 · **Rol:** Operario bodega

**OBJETIVO** · Encontrar mercancía en el inventario y ubicarla, moverla o liberarla.
**GRABA CON** · `video.bodega` (C4).
**REQUISITOS** · VID101 recibido con 600 sacos en A01-R01-N01; VID105 recibido con 80 llantas y parte de ellas sin ubicar.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Abre `Reportes › Inventario`. **Verás:** la mercancía agrupada por depósito. | “El inventario está en el menú Reportes. Muestra la mercancía de cada depósito: cuánta hay y dónde está.” |
| 2 | Abre la flecha de la fila de cebolla. **Verás:** las cantidades, dónde está y los últimos movimientos. | “La flecha de la fila abre el detalle: las cantidades, las ubicaciones y los últimos movimientos.” |
| 3 | En la columna Ubicación, marca «Por ubicar» y elige «Ubicaciones» en «Acciones» de las llantas. | “Con Por ubicar ves solo la mercancía que no tiene sitio. En Acciones, elige Ubicaciones.” |
| 4 | Pulsa «Ubicar», elige la ubicación y confirma. | “Presiona Ubicar, elige la ubicación y la cantidad, y confirma.” |
| 5 | En «Acciones» de la ubicación, elige «Mover», indica el destino y la cantidad. | “Si cambias la mercancía de sitio, usa Mover: dices hacia dónde va y cuánta. Liberar es distinto: la saca de la ubicación, y vuelve a quedar por ubicar.” |
| 6 | Cierra la ventana y pulsa «Ubicaciones» en la barra. **Verás:** las ubicaciones con su capacidad y el ojo («Ver contenido»). | “Y el botón Ubicaciones, arriba, te muestra todos los sitios de la bodega. Con el ojo ves qué hay en cada uno.” |

**Cierre:** Ya sabes encontrar y ubicar la mercancía. En el siguiente video vas a registrar una novedad.

### 6.7 · Novedades de mercancía
**Duración:** 1:09 · **Rol:** Operario bodega

**OBJETIVO** · Registrar una novedad de la mercancía, imprimir su reporte y anularla si fue un error.
**GRABA CON** · `video.bodega` (C4).
**REQUISITOS** · VID101 recibido con 600 sacos en inventario.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Entra a `Bodega › Novedades` y pulsa «Nueva novedad». | “Una novedad deja constancia de lo que le pasa a la mercancía: algo dañado, un faltante o una inspección. Presiona Nueva novedad.” |
| 2 | Elige el depósito y el producto, y pulsa «Continuar». | “Elige el depósito y el producto, y continúa.” |
| 3 | Escribe la «Descripción». | “Revisa la fecha y el tipo de novedad. En la descripción cuenta qué pasó, con detalle.” |
| 4 | Escribe 15 en «Dañada». **Verás:** la cantidad buena, ajustada. | “Después, las cantidades. Escribe cuánta está dañada o cuánta falta, y el sistema calcula la buena.” |
| 5 | Pulsa «Registrar novedad». **Verás:** el aviso de novedad registrada. | “Presiona Registrar novedad. Comercio Exterior recibe un aviso. La novedad no cambia las cantidades del inventario.” |
| 6 | En «Acciones», elige «Imprimir». **Verás:** el reporte. | “En Acciones, Imprimir genera el reporte para el cliente.” |
| 7 | En «Acciones», elige «Anular» y escribe el motivo. | “Si te equivocaste, puedes editarla o anularla con un motivo. Para verla otra vez, marca Incluir anuladas.” |

**Cierre:** Ya sabes registrar novedades. En el siguiente video vas a consultar los historiales de Bodega.

### 6.8 · Historiales de Bodega
**Duración:** 0:55 · **Rol:** Operario bodega

**OBJETIVO** · Consultar lo que Bodega ya recibió y ya despachó.
**GRABA CON** · `video.bodega` (C4).
**REQUISITOS** · Cuatro recepciones: una con diferencia, una completa, una directa y una anulada; y una salida despachada.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Abre `Bodega › Historial`, en Entradas. **Verás:** las recepciones terminadas. | “Bodega tiene dos historiales. El de Entradas guarda todas las recepciones, las de báscula y las directas.” |
| 2 | Señala el icono de la fila de VID101. **Verás:** lo contado difiere de lo declarado. | “Este icono señala que lo contado fue distinto de lo declarado.” |
| 3 | En esa fila, pulsa el ojo («Ver detalle»). | “El botón del ojo abre el detalle: quién recibió, la cuadrilla, las cantidades y las evidencias.” |
| 4 | Señala la fila anulada. | “Las recepciones anuladas salen en rojo. Se anulan cuando Báscula anula el pesaje del camión. Pasa el cursor sobre el estado para ver el motivo.” |
| 5 | Abre `Bodega › Historial`, en Salidas. | “El historial de Salidas guarda los despachos, con lo que cargaste y la cuadrilla.” |
| 6 | Señala el estado y pulsa el ojo («Ver»). | “El estado te dice si la salida ya terminó o si le falta el pesaje en Báscula. Y con el ojo abres todos sus datos.” |

**Cierre:** Ya sabes consultar lo recibido y lo despachado. Con esto terminas la serie de Bodega.

## Serie 7 · Comercio Exterior

Depósitos, levantes, salidas y guías, listas de empaque, abandono y reportes.

### 7.1 · Los depósitos y sus etapas
**Duración:** 1:14 · **Rol:** Comercio Exterior

**OBJETIVO** · Encontrar un depósito y saber en qué etapa va y qué le falta.
**GRABA CON** · `video.comext` (C5).
**REQUISITOS** · Dos depósitos de importación (uno en Borrador y otro Confirmado), uno de exportación y uno de inspección.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Entra a `Comercio Exterior › Depósitos › Importación`. **Verás:** las pestañas «Borrador», «Confirmado», «Cerrado» y «Anulado». | “Cada carga que llega a la bodega vive en un depósito. Se crea solo, cuando Báscula registra el camión. Aquí están los de importación, separados por estado.” |
| 2 | Señala el icono de la fila en Borrador. **Verás:** las etapas pendientes. | “Un depósito nuevo queda en Borrador. Pasa el cursor sobre este icono y te dice qué etapas le faltan.” |
| 3 | Pulsa la pestaña «Confirmado» y abre la flecha de la fila. **Verás:** los pesajes y la mercancía. | “En Confirmado están los que ya tienen todo en regla. La flecha de la fila muestra sus camiones, los pesos y la mercancía.” |
| 4 | En la fila, pulsa el ojo («Ver depósito»). | “Para trabajar en un depósito, ábrelo con el botón del ojo.” |
| 5 | Recorre las seis etapas de la barra. **Verás:** cada una con su estado. | “Arriba están las seis etapas: Entradas, Datos principales, Bodega, Amparados, Levantes y Salidas. Cada una te dice si está al día o qué le falta. Haz clic en una para abrirla.” |
| 6 | Señala el resumen. **Verás:** el cliente, la mercancía y los saldos. | “El resumen se queda siempre a la vista: placas, cliente, documentos, y si las cantidades cuadran.” |
| 7 | Abre `Comercio Exterior › Depósitos › Exportación` y luego `Comercio Exterior › Depósitos › Inspección`. | “Los depósitos de exportación y de inspección tienen su propia lista y se manejan igual. Solo cambia que no llevan levantes.” |

**Cierre:** Ya sabes encontrar un depósito y leer sus etapas. En el siguiente video vas a completarlo y confirmarlo.

### 7.2 · Completar y confirmar un depósito
**Duración:** 1:09 · **Rol:** Comercio Exterior

**OBJETIVO** · Llenar los datos que faltan y confirmar el depósito.
**GRABA CON** · `video.comext` (C5).
**REQUISITOS** · Depósito de VID101 en Borrador, con la mercancía recibida y sin datos principales.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Abre el depósito y pulsa «Confirmar». **Verás:** la lista de lo que falta. | “Un depósito se confirma cuando tiene todos sus datos. Presiona Confirmar, y el sistema te dice exactamente qué falta.” |
| 2 | Pulsa «Ir a Datos principales». | “Cada requisito tiene un botón que te lleva a completarlo. Vamos a los datos principales.” |
| 3 | Escribe la «Fecha del documento» y el «N.º de manifiesto DIAN». | “El documento ya viene de Báscula. Escribe su fecha y el número del manifiesto de la DIAN.” |
| 4 | Elige el cliente, el importador y la agencia de aduanas. | “Elige el cliente, el importador y la agencia de aduanas. Escribe unas letras y selecciona de la lista.” |
| 5 | Escribe el «Valor CPI», elige la «Moneda» y pulsa «Guardar». **Verás:** el aviso de datos guardados. | “Escribe el valor de la mercancía, elige la moneda y guarda.” |
| 6 | En «Amparados», escribe 600 y pulsa «Guardar». **Verás:** el saldo en cero. | “Ahora, la etapa Amparados. Escribe la cantidad que ampara el documento. Debe ser igual a la que entró, para que el saldo quede en cero. Guarda.” |
| 7 | Pulsa «Confirmar» y «Confirmar depósito». **Verás:** el depósito en Confirmado. | “Presiona Confirmar otra vez. Ya cumple los requisitos. Confirma el depósito, y queda listo para sus levantes y sus salidas.” |

**Cierre:** El depósito quedó confirmado. En el siguiente video vas a revisar las entradas de sus camiones.

### 7.3 · Entradas y tickets de ingreso
**Duración:** 1:03 · **Rol:** Comercio Exterior

**OBJETIVO** · Corregir los datos de un ingreso, anotar la planilla de envío y reimprimir el tiquete.
**GRABA CON** · `video.comext` (C5).
**REQUISITOS** · Un depósito con dos camiones, VID101 y VID105.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Entra a `Comercio Exterior › Tickets de ingreso`. **Verás:** un renglón por camión. | “En Tickets de ingreso hay un renglón por cada camión que entró, con su tiquete, sus pesos y su depósito.” |
| 2 | En la fila de VID105, pulsa «Editar». **Verás:** los datos del ingreso por secciones. | “Si un dato quedó mal, presiona Editar. Se abre todo lo que registró Báscula, por secciones.” |
| 3 | Corrige el «N.º de manifiesto» y el «P. manifiesto (kg)». | “Corrige lo que haga falta. Aquí cambiamos el número y el peso del manifiesto. La tara no se escribe: el sistema la calcula.” |
| 4 | Pulsa «Guardar». **Verás:** el aviso «Ingreso corregido». | “Presiona Guardar. El depósito toma los datos nuevos.” |
| 5 | Abre el depósito, en Entradas. En «Acciones» de VID105, elige «Planilla de envío». | “En la etapa Entradas del depósito están todos sus camiones. En Acciones, Planilla de envío guarda el número que trae cada camión.” |
| 6 | Escribe el número y pulsa «Guardar». **Verás:** la planilla en la fila. | “Escribe el número y guarda. Sale en la columna Planilla y en el diario de ingresos.” |
| 7 | En «Acciones», elige «Tiquete» y pulsa «Imprimir». **Verás:** el tiquete de báscula. | “Desde aquí también puedes volver a imprimir el tiquete de báscula, sin pedírselo al operario.” |

**Cierre:** Ya sabes corregir un ingreso. En el siguiente video vas a corregir la mercancía del depósito.

### 7.4 · Corregir la mercancía
**Duración:** 1:06 · **Rol:** Comercio Exterior

**OBJETIVO** · Ajustar la cantidad recibida y corregir los productos del depósito.
**GRABA CON** · `video.comext` (C5).
**REQUISITOS** · Depósito de VID101 en Borrador: 600 sacos declarados y 590 recibidos en Bodega.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | En `Notificaciones`, abre el aviso de la diferencia. **Verás:** 600 declarados y 590 contados. | “Bodega contó diez sacos menos de los declarados, y te llega este aviso. El inventario no cambia solo: lo corriges tú.” |
| 2 | Abre el depósito, en «Bodega». **Verás:** 590 en «Contado». Pulsa «Ajustar cantidad» y elige el producto. | “Abre el depósito y ve a la etapa Bodega. Ahí ves lo contado. Presiona Ajustar cantidad y elige el producto.” |
| 3 | Escribe 590 y la observación. | “Escribe la cantidad que de verdad se recibió y explica por qué. Esa explicación queda en el historial de la mercancía.” |
| 4 | Pulsa «Ajustar». **Verás:** el aviso «Cantidad ajustada» y el inventario en 590. | “Presiona Ajustar. El inventario pasa de seiscientos a quinientos noventa.” |
| 5 | Abre «Amparados» y pulsa «Agregar producto». | “Si llegó un producto que nadie registró, ve a Amparados y presiona Agregar producto.” |
| 6 | Elige el producto, el camión y la cantidad, y pulsa «Agregar». **Verás:** el aviso «Producto agregado». | “Elige el producto, el camión en el que llegó y la cantidad. Presiona Agregar.” |
| 7 | Señala las acciones de una fila. | “En cada fila puedes corregir el producto o quitarlo con un motivo. Todo esto se puede mientras la mercancía no tenga levantes ni salidas.” |

**Cierre:** La mercancía del depósito quedó corregida. En el siguiente video vas a imprimir sus documentos.

### 7.5 · Etiquetas y documentos
**Duración:** 1:00 · **Rol:** Comercio Exterior

**OBJETIVO** · Imprimir la etiqueta, la tarjeta de cada camión y el PDF del depósito.
**GRABA CON** · `video.comext` (C5).
**REQUISITOS** · Un depósito confirmado con dos camiones, VID101 y VID105.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | En la lista de importación, pulsa la impresora («Imprimir etiqueta o PDF»). **Verás:** los tres documentos. | “Un depósito tiene tres documentos. Los encuentras juntos con el botón de la impresora, en la fila del depósito.” |
| 2 | Imprime la etiqueta del depósito. **Verás:** los datos y el código QR. | “La etiqueta identifica la mercancía en la bodega. Trae el número del depósito, sus datos y un código QR.” |
| 3 | Señala el QR. | “Al escanear ese código con el celular, cualquier usuario abre la ficha del depósito.” |
| 4 | Imprime la tarjeta de VID105. **Verás:** los datos de ese camión. | “La tarjeta por vehículo muestra solo lo que trajo ese camión. Se imprime una por cada uno.” |
| 5 | Descarga el PDF del depósito. | “El PDF del depósito es el resumen completo: documentos, terceros, camiones y mercancía. Sirve para el cliente o para el archivo.” |
| 6 | Abre el depósito y su menú «Acciones». **Verás:** los mismos documentos. | “Dentro del depósito, el botón Acciones tiene los mismos tres documentos.” |

**Cierre:** Ya sabes imprimir los documentos de un depósito. En el siguiente video vas a registrar levantes.

### 7.6 · Levantes
**Duración:** 1:14 · **Rol:** Comercio Exterior

**OBJETIVO** · Registrar los levantes de un depósito y marcarlo como nacionalizado.
**GRABA CON** · `video.comext` (C5).
**REQUISITOS** · Un depósito confirmado con 600 sacos de cebolla, sin levantes.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Abre el depósito, en «Levantes». **Verás:** los números de levante y una tabla por mercancía. | “El levante es el permiso de la DIAN para retirar la mercancía. Sin él, una importación no puede salir. Se registra en la etapa Levantes.” |
| 2 | Escribe el número y pulsa «Agregar». | “Primero agrega el número del levante. Si hay varios, agrégalos todos: después los eliges de la lista.” |
| 3 | En la tabla de la cebolla, completa el levante, la aceptación y el valor en aduanas. | “Cada mercancía tiene su tabla. En la fila nueva escribe el levante, la aceptación y el valor en aduanas. La tasa ya viene puesta.” |
| 4 | Cambia el peso a 14.000. **Verás:** la cantidad en 300. | “La cantidad y el peso vienen con todo el saldo. Si el levante es parcial, escribe el peso, y el sistema calcula la cantidad.” |
| 5 | Guarda y registra el segundo levante con lo que falta. **Verás:** el saldo en cero. | “Guarda con este botón o con la tecla Enter. Lo que falta queda propuesto en la fila siguiente, para el otro levante.” |
| 6 | Activa «Nacionalizado». **Verás:** el estado del depósito. | “Si todo el depósito ya está nacionalizado, activa este interruptor. El estado del depósito cambia de inmediato.” |
| 7 | Entra a `Comercio Exterior › Levantes`. | “Y en Levantes, en el menú, ves todos los depósitos de importación con lo que ya se nacionalizó y lo que falta.” |

**Cierre:** Ya sabes registrar levantes. En el siguiente video vas a crear una salida.

### 7.7 · Nueva salida por número de depósito
**Duración:** 1:13 · **Rol:** Comercio Exterior

**OBJETIVO** · Crear la salida de una mercancía y emitir su guía.
**GRABA CON** · `video.comext` (C5).
**REQUISITOS** · Depósito de VID101 confirmado y nacionalizado, con 600 sacos. El vehículo VID108, su conductor y la ciudad de destino, ya creados.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Entra a `Comercio Exterior › Salidas`, pulsa «Nueva salida» y elige «Por número de depósito». | “Para despachar mercancía de la bodega, entra a Salidas y presiona Nueva salida. Elige Por número de depósito.” |
| 2 | Busca el depósito y agrégalo. | “Busca el depósito por su número, su documento o su cliente. Solo salen los confirmados con mercancía disponible. Puedes agregar varios.” |
| 3 | En «Mercancía», escribe 300. **Verás:** el nuevo saldo. | “Escribe cuánto sale de cada producto. El sistema calcula el nuevo saldo. Si sale toda, presiona Sacar todo.” |
| 4 | Elige el vehículo, el conductor y la empresa de transporte. | “Elige el vehículo, el conductor y la empresa de transporte.” |
| 5 | Elige la ciudad de destino. **Verás:** los días de vigencia de la guía. | “Elige la ciudad de destino. De ella depende hasta cuándo es válida la guía.” |
| 6 | Pulsa «Confirmar y emitir guía». Elige quién firma. | “Cuando el resumen esté completo, presiona Confirmar y emitir guía. Revisa los datos y di quién firma: el importador o el conductor.” |
| 7 | Elige «Pendiente por facturar» y emite la guía. **Verás:** el aviso con el número de la guía. | “Escoge si la guía se paga ahora o se factura después, y emítela. La mercancía queda descontada, y Bodega ya puede cargar el camión.” |

**Cierre:** La guía quedó emitida. En el siguiente video vas a sacar la mercancía de camiones que no descargaron.

### 7.8 · Salida por tiquete y salida global
**Duración:** 1:11 · **Rol:** Comercio Exterior

**OBJETIVO** · Despachar mercancía que nunca se bajó del camión.
**GRABA CON** · `video.comext` (C5).
**REQUISITOS** · Un depósito confirmado y nacionalizado con tres camiones que no descargaron: VID101, VID103 y VID105.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | En «Nueva salida», señala los tres tipos. | “A veces el camión entra, hace sus trámites y sale con la misma mercancía, sin descargar. Para eso hay dos tipos de salida.” |
| 2 | Elige «Por tiquete de entrada» y el depósito. **Verás:** los tiquetes del depósito. | “Por tiquete de entrada sirve para un solo camión. Elige el depósito, y aparecen los tiquetes con que entraron los camiones.” |
| 3 | Marca el tiquete de VID101. **Verás:** la mercancía de ese camión. | “Marca el tiquete del camión que se va. El sistema trae su mercancía con la cantidad, el vehículo y el conductor con los que entró.” |
| 4 | Elige la ciudad y pulsa «Guardar borrador». **Verás:** el aviso de salida guardada. | “Elige la ciudad y guarda. Queda en Borrador, y la puedes confirmar después.” |
| 5 | Crea otra salida, de tipo «Global», del mismo depósito. **Verás:** el tiquete de VID101, ya ocupado. | “La salida Global junta varios camiones del mismo depósito en una sola guía. El tiquete que ya está en otra salida no se puede marcar.” |
| 6 | Marca los otros dos tiquetes. **Verás:** la mercancía sumada. | “Marca dos o más tiquetes. La mercancía de todos se suma sola.” |
| 7 | Señala «Confirmar y emitir guía». | “Lo demás es igual: destino, confirmar y emitir la guía. Estos camiones no vuelven a pasar por báscula. Bodega solo registra la salida de patio.” |

**Cierre:** Ya conoces los tres tipos de salida. En el siguiente video vas a ver cómo se cobra la guía.

### 7.9 · El cobro de la guía
**Duración:** 1:04 · **Rol:** Comercio Exterior

**OBJETIVO** · Decidir si la guía se cobra una vez o por cada depósito, y a quién.
**GRABA CON** · `video.comext` (C5).
**REQUISITOS** · Una salida en Borrador con dos depósitos de clientes distintos.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | En «Acciones» de la salida, elige «Completar» y pulsa «Confirmar y emitir guía». | “Esta salida lleva mercancía de dos depósitos, con clientes distintos. Al confirmarla, decides cómo se cobra la guía.” |
| 2 | Elige quién firma y señala «Una vez por la guía». | “Una vez por la guía hace un solo cobro, a un solo destinatario.” |
| 3 | Elige «Uno por cada depósito». **Verás:** un renglón por depósito. | “Uno por cada depósito hace un cobro por cada uno. Cada cobro va al cliente de su depósito.” |
| 4 | En el segundo depósito, pulsa «Cambiar destinatario». | “Si un cobro va a nombre de otra persona, presiona Cambiar destinatario.” |
| 5 | Elige otro tercero y pulsa «Aplicar». **Verás:** el renglón marcado como «Cambiado». | “Elige a quién se le factura: un tercero, el conductor, una persona no registrada o el consumidor final. Aplica. El valor no cambia.” |
| 6 | Elige «Pendiente por facturar» y emite la guía. | “Escoge la forma de pago, que es la misma para todos, y emite la guía.” |
| 7 | Cierra la ficha de la salida y, en «Confirmada», abre su fila. **Verás:** su guía y, en «Acciones», «PDF por depósito (ZIP)». | “Sigue siendo una sola guía. En sus acciones, con PDF por depósito descargas una copia para cada cliente.” |

**Cierre:** Ya sabes repartir el cobro de una guía. En el siguiente video vas a seguir y corregir las salidas.

### 7.10 · Seguir y corregir salidas
**Duración:** 1:36 · **Rol:** Comercio Exterior

**OBJETIVO** · Saber en qué va cada salida y corregirla o cancelarla.
**GRABA CON** · `video.comext` (C5).
**REQUISITOS** · Una salida en Borrador para VID110, una confirmada con guía para VID108 y una de inspección confirmada.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Entra a `Comercio Exterior › Salidas`. **Verás:** las pestañas por estado. | “Las salidas están separadas por estado: en Borrador, las que faltan por confirmar. En Confirmada, las que esperan a Bodega o a Báscula.” |
| 2 | En «Confirmada», señala el icono de VID108. | “Este icono te dice qué le falta a cada una: el cargue, el pesaje o la salida de patio.” |
| 3 | En «Acciones» de VID108, elige «Editar guía» y baja la cantidad a 280. **Verás:** el cambio en «Cambios». | “Si la guía tiene un dato mal, corrígela con Editar guía, aunque el camión ya se haya ido. Aquí cambias la cantidad, y a la derecha ves lo que cambió.” |
| 4 | Pulsa «Guardar corrección». **Verás:** el aviso con «Descargar guía». | “Guarda la corrección. La guía conserva su número y su cobro, y el inventario se ajusta solo. Descárgala y entrega el papel nuevo.” |
| 5 | Abre la página del QR del papel anterior. **Verás:** «GUÍA VIGENTE · CORREGIDA» y la tabla con «Dice el papel» y «Dato correcto». | “Si el papel viejo ya se fue con el camión, sigue sirviendo. Quien lea su código QR ve que la guía se corrigió, qué dice el papel y cuál es el dato correcto.” |
| 6 | En «Acciones» de VID108, elige «Anular guía». **Verás:** lo que se revierte. | “Anula la guía solo si el vehículo no va a salir. Antes de aceptar, el sistema muestra qué se devuelve y qué cobro se anula.” |
| 7 | Escribe el motivo y pulsa «Anular guía». **Verás:** la salida de nuevo en Borrador. | “Escribe el motivo y confirma. La salida vuelve a Borrador y la mercancía regresa al depósito.” |
| 8 | En la salida de inspección, señala «Reabrir salida». | “Las salidas de inspección no llevan guía. Para corregirlas, la acción se llama Reabrir salida, y funciona igual.” |
| 9 | En «Borrador», abre «Acciones» de VID108 y señala «Completar». | “En Borrador, la acción Completar abre la salida para corregirla y emitir otra guía.” |
| 10 | En VID110, elige «Cancelar salida» y escribe el motivo. | “Y si la salida ya no se va a hacer, cancélala con un motivo. Eso libera la mercancía, y no se puede deshacer.” |

**Cierre:** Ya sabes seguir y corregir una salida. En el siguiente video vas a cargar una lista de empaque.

### 7.11 · Listas de empaque
**Duración:** 1:08 · **Rol:** Comercio Exterior

**OBJETIVO** · Cargar la lista de empaque del proveedor y pasar sus artículos a un camión.
**GRABA CON** · `video.comext` (C5).
**REQUISITOS** · Depósito de VID101 en Borrador, con su importador. El archivo de la lista de empaque, con tres artículos.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Entra a `Comercio Exterior › Listas de empaque` y pulsa «Cargar lista de empaque». | “Cuando el proveedor envía la lista de empaque en un archivo, no tienes que escribir los productos uno por uno. Presiona Cargar lista de empaque.” |
| 2 | Elige el proveedor y el importador. | “Elige el proveedor y el importador. Si el proveedor es nuevo, lo creas aquí mismo.” |
| 3 | Selecciona el archivo y pulsa «Simular». **Verás:** las filas válidas y los productos nuevos. | “Selecciona el archivo y presiona Simular. Todavía no se guarda nada: el sistema revisa las filas y te dice cuáles tienen errores y qué productos se van a crear.” |
| 4 | Pulsa «Importar». **Verás:** el aviso con el número de artículos. | “Si todo está bien, presiona Importar.” |
| 5 | Abre el depósito, en «Entradas», y elige «Agregar de la lista de empaque». | “Ahora ve al depósito. En la fila del camión, abre Acciones y elige Agregar de la lista de empaque.” |
| 6 | Marca dos artículos, escribe el motivo y pulsa «Agregar 2». | “Marca los artículos que trajo ese camión, escribe el motivo y agrégalos.” |
| 7 | Abre «Amparados». **Verás:** los productos agregados. | “Los productos quedan en el depósito con sus cantidades. En la lista de empaque salen como asociados, y no se pueden usar dos veces.” |

**Cierre:** Ya sabes usar una lista de empaque. En el siguiente video vas a controlar el abandono.

### 7.12 · Abandono y prórrogas
**Duración:** 0:58 · **Rol:** Comercio Exterior

**OBJETIVO** · Saber cuántos días le quedan a un depósito y registrar su prórroga.
**GRABA CON** · `video.comext` (C5).
**REQUISITOS** · Tres depósitos con mercancía sin nacionalizar: uno de 5 días, uno de 24 y uno de 34.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Entra a `Comercio Exterior › Abandono y prórrogas`. **Verás:** los depósitos en alerta. | “La mercancía importada tiene un plazo para nacionalizarse. Si se vence, queda en abandono. Aquí ves primero los que están en alerta.” |
| 2 | Señala «Días / plazo» y «Faltan». | “Cada depósito muestra los días que lleva y los que faltan. Cuando faltan diez o menos, el número sale en rojo.” |
| 3 | Pulsa «Limpiar filtros» y señala el depósito vencido. **Verás:** cuántos días hace que venció. | “Con Limpiar filtros aparecen todos. Si el plazo ya pasó, dice hace cuántos días venció.” |
| 4 | En el depósito de 24 días, pulsa «Prórroga». | “Cuando la DIAN autoriza una prórroga, regístrala. Busca el depósito y presiona Prórroga.” |
| 5 | Escribe la nota. | “Escribe una nota con el número de la autorización. Ten cuidado: esta acción no se puede deshacer.” |
| 6 | Pulsa «Registrar prórroga». **Verás:** el nuevo plazo. | “Confirma. El plazo pasa de treinta a sesenta días, y los días que faltan se vuelven a contar.” |

**Cierre:** Ya sabes vigilar el abandono. En el siguiente video vas a anular un depósito.

### 7.13 · Anular un depósito
**Duración:** 0:59 · **Rol:** Comercio Exterior

**OBJETIVO** · Anular un depósito creado por error y entender cuándo no se puede.
**GRABA CON** · `video.comext` (C5).
**REQUISITOS** · El depósito de VID101 con una salida confirmada, y el de VID103 confirmado y sin salidas.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Abre el depósito de VID101 y, en «Acciones», elige «Anular». **Verás:** el bloqueo. | “Anular un depósito deshace todo lo que se hizo con él. Por eso, el sistema primero revisa si se puede.” |
| 2 | Señala el mensaje de bloqueo. | “Este depósito ya tiene una salida confirmada. El sistema explica por qué no se puede anular y qué hay que hacer primero, y no deja continuar.” |
| 3 | Cierra y abre el depósito de VID103. En «Acciones», elige «Anular». **Verás:** la vista previa. | “Este otro sí se puede. Antes de aceptar, lee la lista: los camiones que salen del depósito, la recepción, el inventario y los cobros que se anulan.” |
| 4 | Escribe el motivo. | “Escribe el motivo con claridad. Queda guardado con tu usuario.” |
| 5 | Pulsa «Anular depósito». **Verás:** el resultado. | “Presiona Anular depósito. El sistema te muestra lo que hizo, y si quedó alguna factura para revisión de Facturación.” |
| 6 | Vuelve a la lista, en la pestaña «Anulado». | “El depósito no desaparece: queda en la pestaña Anulado, solo para consulta.” |

**Cierre:** Ya sabes anular un depósito. En el siguiente video vas a conocer los reportes.

### 7.14 · Reportes de Comercio Exterior
**Duración:** 1:12 · **Rol:** Comercio Exterior

**OBJETIVO** · Saber qué reporte usar para cada pregunta.
**GRABA CON** · `video.comext` (C5).
**REQUISITOS** · Ingresos, levantes con valor en aduanas y una salida despachada, de hoy; un depósito con más de 30 días.

| # | En pantalla (lo que haces) | Narración sugerida (lo que dices) |
|---|---|---|
| 1 | Abre `Reportes › Ingresos y salidas › Diario de ingresos` y genera el informe. | “El Diario de ingresos muestra los camiones que entraron, agrupados por depósito. Elige las fechas y presiona Generar informe. Es el que se firma con la DIAN.” |
| 2 | Abre `Reportes › Ingresos y salidas › Diario de salidas` y genera el informe. | “El Diario de salidas hace lo mismo con la mercancía despachada, con su guía y su levante. Los dos se descargan en PDF o en Excel.” |
| 3 | Abre `Reportes › Ingresos y salidas › Ingresos por producto` y consulta. | “Ingresos por producto suma lo que trajo un importador entre dos fechas.” |
| 4 | Abre `Reportes › Ingresos y salidas › Ingresos por agencia` y consulta. | “Ingresos por agencia muestra los depósitos de una agencia de aduanas.” |
| 5 | Abre `Reportes › Ingresos y salidas › Movimientos por depósito`. | “Movimientos por depósito cuenta la historia completa de uno solo: entradas, levantes, despachos y saldos.” |
| 6 | Abre `Reportes › Aduana › Mercancía en abandono`. | “En Aduana está la mercancía que ya pasó el plazo, y la que salió hacia un destino de abandono.” |
| 7 | Abre `Reportes › Póliza` y consulta. | “Y Póliza suma el valor en aduanas de cada mes, para reportarlo a la aseguradora. Haz clic en un mes para ver el detalle.” |

**Cierre:** Ya sabes dónde buscar cada dato. Con esto terminas la serie de Comercio Exterior.
