# 5 · Comercio Exterior

Comercio Exterior completa los depósitos, registra los levantes, emite las guías de salida y vigila los plazos ante la DIAN. Casi todo su trabajo gira alrededor del depósito.

## 5.1 · Los depósitos y sus etapas
<!-- video: 7.1 -->

**Para qué sirve.** Para encontrar un depósito, saber en qué va y qué le falta.

**Antes de empezar.** El depósito se crea solo cuando Báscula registra la entrada del camión. No hay que crearlo a mano.

**Pasos**

1. Abra `Comercio Exterior › Depósitos` y elija la modalidad: «Importación», «Exportación» o «Inspección».
2. Elija la pestaña del estado: «Borrador», «Confirmado», «Cerrado» o «Anulado».
3. Busque con las casillas que están debajo de los títulos: número, placa, documento o tiquete.
4. En un depósito en Borrador, pase el cursor sobre el icono de aviso. Dice qué etapas le faltan.
5. Para ver los camiones sin abrir el depósito, presione la flecha de la fila.
6. Para trabajar en él, presione el botón del ojo, «Ver depósito».

![Un depósito en Borrador, con etapas pendientes](img/7.1-borrador.jpg)

![Camiones y mercancía de un depósito, desde la lista](img/7.1-camiones.jpg)

![Las seis etapas del depósito](img/7.1-etapas.jpg)

**Los estados**

| Estado | Qué significa |
| --- | --- |
| «Borrador» | Faltan datos. Todavía no puede tener salidas. |
| «Confirmado» | Tiene todo en regla. Puede tener levantes y salidas. |
| «Cerrado» | Ya salió toda la mercancía. Se cierra solo. |
| «Anulado» | Se anuló con un motivo. Queda solo para consulta. |

**Las etapas**

| Etapa | Qué se hace |
| --- | --- |
| «Entradas» | Revisar los camiones, sus pesos y sus manifiestos. |
| «Datos principales» | Completar el documento, los terceros y el valor. |
| «Bodega» | Ver lo que contó Bodega y ajustar cantidades. |
| «Amparados» | Escribir lo que ampara el documento, por producto. |
| «Levantes» | Registrar los permisos de la DIAN. Solo en importación. |
| «Salidas» | Ver las salidas del depósito y sus guías. |

**Qué debe ver.** El depósito con sus etapas. Debajo del nombre de cada una dice si está al día o qué le falta.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| El depósito no aparece | Revise la modalidad y la pestaña del estado. Si ya salió toda la mercancía, está en «Cerrado». |
| El camión entró y no hay depósito | Báscula aún no ha registrado la entrada de ese camión. |
| El depósito está en la modalidad equivocada | La modalidad se elige en Báscula. Pida que corrijan la entrada. |

## 5.2 · Completar y confirmar un depósito
<!-- video: 7.2 -->

**Para qué sirve.** Para dejar el depósito en regla. Sin confirmarlo no se puede sacar la mercancía.

**Antes de empezar.** Tenga a la mano el documento comercial, el número del manifiesto de la DIAN y el valor de la mercancía.

**Pasos**

1. Abra el depósito y presione «Confirmar». El sistema muestra qué falta.
2. Presione «Ir a Datos principales».
3. Escriba la «Fecha del documento» y el «N.º de manifiesto DIAN».
4. Elija el cliente, el importador y la agencia de aduanas. Escriba unas letras y seleccione de la lista.
5. Escriba el «Valor CPI», elija la «Moneda» y presione «Guardar».
6. Abra la etapa «Amparados». Escriba la cantidad que ampara el documento para cada producto (1). El saldo debe quedar en cero (2).
7. Presione «Guardar».
8. Presione «Confirmar» otra vez y después «Confirmar depósito».

![Lo que falta para confirmar](img/7.2-requisitos.jpg){ancho=62}

![Datos principales del depósito](img/7.2-datos.jpg)

![Amparados con el saldo en cero](img/7.2-amparados.jpg)

**Qué se pide en cada modalidad**

| Modalidad | Datos obligatorios |
| --- | --- |
| Importación | Fecha del documento, importador, agencia de aduanas, manifiesto DIAN, moneda, valor y amparados sin saldo. |
| Exportación | Los mismos, con el exportador en lugar del importador. |
| Inspección | Descripción de la inspección, moneda y valor. |

> **El cliente.** No es obligatorio para confirmar, pero asígnelo desde el principio. Sin cliente no se cobra el almacenamiento ni se puede emitir la guía.

**Qué debe ver.** El aviso «Depósito confirmado». El depósito pasa a la pestaña «Confirmado».

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| El saldo de amparados no queda en cero | Compare con el documento. Si la cantidad que entró está mal, corríjala primero (sección 5.4). |
| Pide el manifiesto de un camión | Con carta porte, cada camión lleva su manifiesto. Complételo en la etapa «Entradas». |
| El importador no aparece en la lista | No está registrado. Créelo con el botón «+». |
| «La fecha del documento no puede ser futura.» | Revise el día, el mes y el año. |

## 5.3 · Entradas y tickets de ingreso
<!-- video: 7.3 -->

**Para qué sirve.** Para corregir los datos de un camión que ya entró, anotar su planilla de envío o reimprimir su tiquete.

**Antes de empezar.** Tenga el documento con el dato correcto. Los cambios quedan guardados con su usuario.

**Pasos para corregir un ingreso**

1. Abra `Comercio Exterior › Tickets de ingreso`. Hay un renglón por camión.
2. En la fila del camión, presione «Editar».
3. Corrija el dato, por ejemplo el peso del manifiesto (1). La tara no se escribe: el sistema la calcula (2).
4. Presione «Guardar».

![Un renglón por cada camión que entró](img/7.3-tickets.jpg)

![Pesos del ingreso; la tara se calcula sola](img/7.3-pesaje.jpg)

**Pasos para anotar la planilla de envío**

1. Abra el depósito, en la etapa «Entradas».
2. En la fila del camión, presione «Acciones» y elija «Planilla de envío».
3. Escriba el número y presione «Guardar».

![Camiones del depósito, con la planilla en su columna](img/7.3-entradas.jpg)

**Otras acciones del camión**

| Acción | Para qué sirve |
| --- | --- |
| «Editar» | Corregir los datos del ingreso. |
| «Ver pesaje» | Ver los pesos y las capturas de Báscula. |
| «Tarjeta del vehículo» | Imprimir la tarjeta de ese camión. |
| «Tiquete» | Volver a imprimir el tiquete de báscula. |
| «Repartir en unidades» | Indicar qué mercancía viene en cada contenedor, tanquero o remolque. |
| «Agregar de la lista de empaque» | Traer productos de una lista ya cargada (sección 5.11). |

**Qué debe ver.** El aviso «Ingreso corregido» o «Planilla de envío guardada». El depósito toma los datos nuevos.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| «Revise los campos marcados antes de guardar.» | Hay un dato vacío o con error. Está marcado en rojo. |
| «El depósito está anulado: el ingreso no se corrige.» | Un depósito anulado es solo de consulta. |
| Un producto no se puede quitar | Ya tiene levantes o salidas. Hay que retirarlos primero. |
| El camión tiene un icono de aviso junto a la placa | Pase el cursor: dice qué dato le falta. |

## 5.4 · Corregir la mercancía
<!-- video: 7.4 -->

**Para qué sirve.** Para que el inventario diga lo que de verdad llegó, y para agregar o cambiar productos del depósito.

**Antes de empezar.** Cuando Bodega cuenta algo distinto de lo declarado, a usted le llega un aviso en `Notificaciones`, con las dos cantidades. El inventario no cambia solo: hay que corregirlo.

**Pasos para ajustar una cantidad**

1. Abra el depósito, en la etapa «Bodega». La columna «Contado» dice lo que contó Bodega.
2. Presione «Ajustar cantidad» y elija el producto.
3. Escriba la cantidad correcta (1) y la explicación, con diez letras o más (2).
4. Presione «Ajustar».

![Aviso de la diferencia, con lo declarado y lo contado](img/7.4-aviso.jpg)

![Ajuste de la cantidad con su explicación](img/7.4-ajuste.jpg){ancho=60}

**Pasos para agregar un producto**

1. Abra la etapa «Amparados» y presione «Agregar producto».
2. Elija el producto, el camión en el que llegó y la cantidad.
3. Presione «Agregar».

![Un producto que no estaba registrado](img/7.4-producto.jpg){ancho=60}

![Productos del depósito; cada fila se puede corregir o quitar](img/7.4-amparados.jpg)

**Qué debe ver.** El aviso «Cantidad ajustada» o «Producto agregado». La explicación queda en el historial de la mercancía.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| No deja quitar o cambiar un producto | Ya tiene levantes o salidas. Retírelos o corríjalos primero. |
| La explicación no se acepta | Debe tener entre 10 y 500 letras. |
| Dice que no hay correo de administrador configurado | Pida al administrador que lo escriba en los parámetros del sistema. |
| Después del ajuste, los amparados no cuadran | Corrija también la cantidad en la etapa «Amparados». |

## 5.5 · Etiquetas y documentos
<!-- video: 7.5 -->

**Para qué sirve.** Para identificar la mercancía en la bodega y entregar el resumen del depósito.

**Antes de empezar.** Permita que el navegador abra ventanas nuevas para esta página. Los documentos se abren en otra pestaña.

**Pasos**

1. En la lista de depósitos, presione el botón de la impresora, «Imprimir etiqueta o PDF».
2. Elija el documento: la etiqueta (1), la tarjeta de un vehículo (2) o el PDF del depósito (3).
3. Imprima desde la pestaña que se abre.

![Los tres documentos del depósito](img/7.5-imprimir.jpg){ancho=60}

![Etiqueta del depósito, con su código QR](img/7.5-etiqueta.jpg){ancho=55}

**Cuál usar**

| Documento | Para qué sirve |
| --- | --- |
| «Etiqueta del depósito» | Se pega en la mercancía. Al escanear su código con el celular se abre la ficha del depósito. |
| «Tarjeta por vehículo» | Muestra solo lo que trajo un camión. |
| «PDF del depósito» | Es el resumen completo, para el cliente o el archivo. |

Los mismos documentos están dentro del depósito, en el botón «Acciones».

**Qué debe ver.** El documento en una pestaña nueva, listo para imprimir.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| No se abre nada | El navegador bloqueó la ventana. Permita las ventanas emergentes para esta página. |
| Solo aparece el PDF | El depósito está anulado. Ya no se imprimen etiquetas ni tarjetas. |

## 5.6 · Levantes
<!-- video: 7.6 -->

**Para qué sirve.** Para registrar el permiso de la DIAN. Sin levante, la mercancía importada no puede salir.

**Antes de empezar.** El depósito debe estar confirmado. Tenga el número del levante, el de la aceptación y el valor en aduanas.

**Pasos**

1. Abra el depósito, en la etapa «Levantes».
2. En «Números de levante», escriba el número y presione «Agregar». Repita si hay varios.
3. En la tabla de la mercancía, elija el levante y escriba el número de aceptación.
4. Revise la fecha y la tasa. La tasa viene puesta con la de la semana.
5. Escriba el valor en aduanas, en dólares.
6. Revise el peso y la cantidad. Vienen con todo el saldo. Si el levante es parcial, escriba el peso (1) y el sistema calcula la cantidad.
7. Presione el botón de guardar (2) o la tecla Enter.
8. Cuando todo el depósito esté nacionalizado, active «Nacionalizado».

![Un levante parcial de la mercancía](img/7.6-levante.jpg)

![El depósito, marcado como nacionalizado](img/7.6-nacionalizado.jpg)

![Todos los depósitos, con lo nacionalizado y lo que falta](img/7.6-lista.jpg)

> **Si el depósito tiene varios productos.** El sistema calcula el peso y la cantidad cuando el depósito tiene un solo producto. Con varios, escriba usted los dos en cada levante.

**Qué debe ver.** El levante en la tabla y, debajo, lo nacionalizado y el saldo. En `Comercio Exterior › Levantes` están todos los depósitos de importación, con lo que falta de cada uno.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| «El peso a levantar debe ser mayor a cero.» | Escriba el peso del levante. |
| La cantidad supera lo pendiente | No se puede nacionalizar más de lo que entró. Revise los levantes anteriores. |
| «Digite la tasa de cambio para registrar el valor en aduanas.» | La semana no tiene tasa. Escríbala, o pida a Facturación que la registre. |
| El levante quedó mal | Corríjalo o quítelo desde su fila. La cantidad vuelve al saldo. |

## 5.7 · Nueva salida por número de depósito
<!-- video: 7.7 -->

**Para qué sirve.** Para despachar mercancía que está en la bodega y emitir la guía de salida.

**Antes de empezar.** El depósito debe estar confirmado, con cliente y con mercancía nacionalizada. El vehículo y el conductor deben estar registrados.

**Pasos**

1. Abra `Comercio Exterior › Salidas` y presione «Nueva salida».
2. Elija «Por número de depósito» (1).
3. Busque el depósito y selecciónelo (2). Puede agregar varios.
4. Escriba cuánto sale de cada producto (3). Si sale toda, presione «Sacar todo».
5. Elija el vehículo, el conductor y la empresa de transporte.
6. Elija la ciudad de destino. De ella depende cuándo vence la guía.
7. Si el cliente pidió la salida por escrito, adjunte la orden con «+ Agregar orden».
8. Revise el «Resumen» y presione «Confirmar y emitir guía».

![Depósito y cantidad que sale](img/7.7-mercancia.jpg)

![Resumen con todo completo](img/7.7-resumen.jpg){ancho=38}

**Pasos para emitir la guía**

1. Elija quién firma: el importador o el conductor (1).
2. Revise a quién se le cobra. Viene con el cliente del depósito.
3. Elija «Pago inmediato» o «Pendiente por facturar» (2).
4. Presione el botón de emitir la guía (3). El botón dice cuánto se va a cobrar.

![Firma, forma de pago y emisión de la guía](img/7.7-confirmar.jpg)

> **Si le falta un dato.** Presione «Guardar borrador». La salida queda en la pestaña «Borrador» y la mercancía queda reservada.

**Qué debe ver.** El aviso con el número de la salida y el de la guía. La mercancía queda descontada y Bodega ya puede cargar el camión.

> **Para comprobar que una guía es auténtica.** Lea con el celular el código QR de la guía impresa. Se abre una página que dice si está vigente o anulada, con su depósito, su destino y su mercancía. No hace falta tener cuenta. Si la guía se corrigió después de imprimir ese papel, la página lo dice y muestra el dato correcto (sección 5.10).

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| El depósito no aparece en la búsqueda | No está confirmado o ya no tiene mercancía disponible. |
| «El depósito no tiene mercancía nacionalizada.» | Registre el levante primero (sección 5.6). |
| «Asigne el cliente del depósito antes de confirmar.» | Elíjalo en los datos principales del depósito. |
| «El cliente tiene la salida bloqueada…» | Debe más de lo permitido o tiene una factura muy vencida. Hable con Facturación (sección 6.13). |
| «El cliente tiene las salidas bloqueadas.» | Alguien las bloqueó a mano, con un motivo. Está en el detalle del cliente (sección 8.3). |
| Hay menos disponible de lo esperado | Otra salida en Borrador puede tenerlo reservado. Revísela o cancélela. |

## 5.8 · Salida por tiquete y salida global
<!-- video: 7.8 -->

**Para qué sirve.** Para despachar camiones que entraron, hicieron sus trámites y se van con la misma mercancía, sin descargar.

**Antes de empezar.** La mercancía debe estar registrada sobre el vehículo, y el depósito confirmado y nacionalizado.

**Cuál elegir**

| Tipo de salida | Cuándo se usa |
| --- | --- |
| «Por tiquete de entrada» | Sale un solo camión. |
| «Global» | Salen dos o más camiones del mismo depósito, con una sola guía. |
| «Por número de depósito» | La mercancía está en la bodega (sección 5.7). |

**Pasos**

1. En `Comercio Exterior › Salidas`, presione «Nueva salida».
2. Elija «Por tiquete de entrada» o «Global».
3. Elija el depósito. Aparecen los tiquetes con que entraron los camiones.
4. Marque el tiquete del camión que sale (1). En una salida global, marque dos o más.
5. Revise la mercancía (2). La cantidad viene con lo que trajo cada camión.
6. Revise el vehículo y el conductor. Vienen con los del tiquete.
7. Elija la ciudad de destino y presione «Confirmar y emitir guía».

![Salida de un solo camión, por su tiquete](img/7.8-tiquete.jpg)

![Salida global de dos camiones; el primero ya está en otra salida](img/7.8-global.jpg)

**Qué debe ver.** La guía emitida. Estos camiones no vuelven a báscula: Bodega registra la salida de patio (sección 4.5).

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| Un tiquete no se puede marcar | Ya está en otra salida. Pase el cursor sobre el icono: dice en cuál. |
| «La salida global lleva dos o más tiquetes.» | Marque otro tiquete, o use «Por tiquete de entrada». |
| El depósito no aparece | No está confirmado o no tiene mercancía disponible. |

## 5.9 · El cobro de la guía
<!-- video: 7.9 -->

**Para qué sirve.** Para decidir si una guía con varios depósitos se cobra una sola vez o por cada depósito, y a quién.

**Antes de empezar.** Pregunte al cliente cómo quiere el cobro. La salida debe tener dos o más depósitos; con uno solo hay un solo cobro.

**Pasos**

1. En la salida, presione «Confirmar y emitir guía» y elija quién firma.
2. Elija «Una vez por la guía» o «Uno por cada depósito» (1).
3. Para cambiar a quién se le cobra un depósito, presione «Cambiar destinatario» (2).
4. Elija el destinatario y presione «Aplicar». Para cambiarlos todos a la vez, use «Cambiar el destinatario de todos».
5. Elija la forma de pago (3). Es la misma para todos los cobros.
6. Presione el botón de emitir la guía.

![Cambio del destinatario de un depósito](img/7.9-destinatario.jpg){ancho=62}

![Un cobro por cada depósito](img/7.9-cobro.jpg)

**Qué cambia**

| Opción | Qué pasa |
| --- | --- |
| «Una vez por la guía» | Un solo cobro, a un solo destinatario. |
| «Uno por cada depósito» | Un cobro por depósito, al cliente de cada uno o a quien usted elija. |

**Qué debe ver.** Una sola guía, con los cobros que eligió. En la lista, la acción «PDF por depósito (ZIP)» descarga una copia para cada cliente.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| No aparece la opción de cobrar por depósito | La salida tiene un solo depósito. |
| No deja elegir al importador como firmante | Pase el cursor sobre la opción: dice por qué. Pasa, por ejemplo, cuando los depósitos son de importadores distintos. Elija al conductor. |
| «Asigne el cliente del depósito antes de confirmar.» | Un depósito no tiene cliente. Elíjalo en sus datos principales. |
| Se cobró a quien no era | Anule la guía y emítala de nuevo (sección 5.10). |

## 5.10 · Seguir y corregir salidas
<!-- video: 7.10 -->

**Para qué sirve.** Para saber en qué va cada salida y corregirla si hubo un error.

**Antes de empezar.** Decida si corrige o anula. «Editar guía» conserva el número y el cobro: úsela casi siempre. «Anular guía» es para cuando el vehículo no va a salir, o para cambiar lo que «Editar guía» no permite.

**Los estados**

| Estado | Qué significa |
| --- | --- |
| «Borrador» | Falta confirmarla. |
| «Confirmada» | Ya se confirmó. Espera el cargue, el pesaje o la salida de patio. |
| «Completada» | Ya se cargó y se pesó, o se registró su salida de patio. |
| «Cancelada» | No se hizo. La mercancía volvió a quedar disponible. |

**Pasos para corregir una guía sin anularla**

Sirve con la salida «Confirmada» o «Completada», aunque el camión ya se haya ido.

1. Abra `Comercio Exterior › Salidas` y busque la salida. El icono de aviso dice qué le falta a cada una de las confirmadas.
2. En la fila, presione «Acciones» y elija «Editar guía».
3. Cambie lo que esté mal (1): productos y cantidades, vehículo, conductor, empresa de transporte, ciudad o dirección de destino, u observaciones.
4. Revise la lista «Cambios» (2). El motivo es opcional.
5. Presione «Guardar corrección» (3) y después «Descargar guía», para entregar el papel nuevo.

![Corrección de una guía, con el cambio de cantidad](img/7.10-editar-guia.jpg)

| Dato | Qué pasa al corregir |
| --- | --- |
| La mercancía | Lo que baja vuelve al depósito, y lo que sube se descuenta. |
| El cobro | No cambia. |
| El pesaje | No cambia. Si el camión se volvió a pesar, Báscula corrige el peso (sección 3.10). |
| El vencimiento | Se vuelve a calcular si cambia la ciudad. |

> **Si el papel viejo ya se fue con el camión.** Sigue sirviendo. Al leer su código QR aparece «GUÍA VIGENTE · CORREGIDA», con la fecha y hora de la corrección, lo que dice el papel y el dato correcto. El conductor, la empresa de transporte, la dirección y las observaciones solo aparecen como «Corregido». Si las guías se imprimen con código de barras, no hay página que consultar: entregue el papel nuevo.

![Lo que ve quien lee el código QR del papel anterior](img/7.10-qr-corregida.jpg){ancho=70}

> **Lo que no se cambia así.** El tipo de salida, los depósitos, los tiquetes, la orden del cliente, la fecha de salida, quién firma y el cobro. Para eso, anule la guía y emita otra. Un depósito de la guía tampoco puede quedar sin mercancía.

**Pasos para anular una guía**

Se puede mientras el camión no haya salido por Vigilancia. Si ya se cargó, avise primero a Bodega.

1. Abra `Comercio Exterior › Salidas`, en la pestaña «Confirmada» o «Completada».
2. En la fila, presione «Acciones» y elija «Anular guía».
3. Lea lo que se va a devolver y qué cobro se anula (1).
4. Escriba el motivo (2) y presione «Anular guía». La salida vuelve a «Borrador».
5. En «Borrador», presione «Acciones» y elija «Completar». Corrija y emita otra guía.

![Salidas confirmadas, con lo que falta de cada una](img/7.10-confirmadas.jpg)

![Lo que se revierte al anular una guía](img/7.10-anular-guia.jpg){ancho=62}

**Pasos para cancelar una salida**

1. En «Borrador», presione «Acciones» y elija «Cancelar salida».
2. Escriba el motivo y confirme. No se puede deshacer.

![Acciones de una salida en Borrador](img/7.10-borrador.jpg)

> **Salidas de inspección.** No llevan guía. Para corregirlas, la acción se llama «Reabrir salida».

**Qué debe ver.** Si corrigió la guía, la misma salida con la marca «Corregida» junto al número de la guía. Si la anuló o la canceló, la salida en «Borrador» o «Cancelada» y la mercancía de vuelta en el depósito.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| «Primero anule la guía.» | Una salida con guía no se cancela directamente. Anule la guía y después cancele. |
| No se puede anular la guía | El mensaje dice qué lo impide y qué hacer primero. Si el camión ya salió, use «Editar guía». |
| «Otra persona corrigió la guía…» | Presione «Recargar la guía» y haga su cambio sobre los datos actuales. |
| El cobro ya tiene factura | El sistema avisa si la factura queda para revisión. Hable con Facturación. |

## 5.11 · Listas de empaque
<!-- video: 7.11 -->

**Para qué sirve.** Para no escribir a mano los productos cuando el proveedor envía la lista en un archivo.

**Antes de empezar.** El archivo debe ser CSV. Si el proveedor lo envía en Excel, ábralo y guárdelo como CSV. El depósito debe tener el mismo importador que la lista.

**Pasos para cargar la lista**

1. Abra `Comercio Exterior › Listas de empaque` y presione «Cargar lista de empaque».
2. Elija el proveedor y el importador. Si el proveedor es nuevo, créelo con el botón «+».
3. Seleccione el archivo e indique cuántas filas de títulos tiene en «Filas de encabezado».
4. Presione «Simular». Todavía no se guarda nada.
5. Revise las filas con error y los productos nuevos.
6. Presione «Importar».

![Resultado de la simulación, antes de importar](img/7.11-simulacion.jpg){ancho=72}

**Columnas del archivo, en este orden**

| Columna | Qué lleva |
| --- | --- |
| Código | El código del artículo. |
| Nombre | La descripción del artículo. |
| Bultos | Cuántos bultos llegan. |
| Unidades por bulto | Cuántas unidades trae cada bulto. |
| Peso neto | El peso neto total, en kilos. |

**Pasos para pasar los artículos a un camión**

1. Abra el depósito, en la etapa «Entradas».
2. En la fila del camión, presione «Acciones» y elija «Agregar de la lista de empaque».
3. Marque los artículos que trajo ese camión.
4. Escriba el motivo y presione «Agregar».

![Artículos que llegaron en este camión](img/7.11-agregar.jpg){ancho=80}

**Qué debe ver.** El aviso «Lista cargada» y, después, los productos en la etapa «Amparados». Un artículo asociado a un camión no se puede usar otra vez.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| La simulación marca filas con error | Corrija esas filas en el archivo y vuelva a simular. |
| «El importador no tiene artículos activos.» | No hay listas cargadas para el importador del depósito, o ya se usaron todas. |
| La acción no aparece en el camión | El depósito no es de importación o ya no admite cambios. |

## 5.12 · Abandono y prórrogas
<!-- video: 7.12 -->

**Para qué sirve.** Para nacionalizar la mercancía antes de que se venza el plazo de la DIAN.

**Antes de empezar.** Para registrar una prórroga, la DIAN ya debe haberla autorizado.

**Pasos**

1. Abra `Comercio Exterior › Abandono y prórrogas`. La lista empieza con los depósitos «En alerta».
2. Para ver todos, incluidos los vencidos, presione «Limpiar filtros».
3. Revise «Días / plazo» y «Faltan». Con diez días o menos, el número sale en rojo.
4. Si hay autorización, presione «Prórroga» en la fila del depósito.
5. Escriba en la nota el número de la autorización.
6. Presione «Registrar prórroga». No se puede deshacer.

![Depósitos por vencer y vencidos](img/7.12-lista.jpg)

![Registro de la prórroga](img/7.12-prorroga.jpg){ancho=58}

**Los estados del plazo**

| Estado | Qué significa |
| --- | --- |
| «En plazo» | Todavía hay tiempo. |
| «En alerta» | El plazo está por vencerse. |
| «En abandono» | El plazo ya pasó. |

**Qué debe ver.** El aviso «Prórroga registrada». El plazo pasa de 30 a 60 días.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| El botón «Prórroga» no aparece en la fila | El depósito ya tiene una. Solo se registra una vez. |
| El depósito no aparece | Presione «Limpiar filtros». Si sigue sin aparecer, ya se nacionalizó todo o no es de importación. |
| Dice «Vencido hace» y un número de días | El plazo pasó. Consulte con la agencia de aduanas qué procede. |

## 5.13 · Anular un depósito
<!-- video: 7.13 -->

**Para qué sirve.** Para dejar sin efecto un depósito creado por error. No se borra: queda para consulta.

**Antes de empezar.** Si solo hay un dato mal, corríjalo; no anule. Si el depósito tiene salidas confirmadas, anúlelas primero.

**Pasos**

1. Abra el depósito, presione «Acciones» y elija «Anular».
2. Lea la lista de lo que se va a anular (1): camiones, recepción, inventario y cobros.
3. Escriba el motivo, con diez letras o más (2).
4. Presione «Anular depósito».

![Lo que se anula con el depósito](img/7.13-vista-previa.jpg){ancho=62}

![Un depósito que no se puede anular, y por qué](img/7.13-bloqueo.jpg){ancho=62}

![Resultado de la anulación](img/7.13-resultado.jpg){ancho=62}

**Qué debe ver.** El resultado, con lo que hizo el sistema. El depósito pasa a la pestaña «Anulado».

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| Dice que tiene una salida confirmada | Anule la guía y cancele la salida (sección 5.10). Después anule el depósito. |
| Dice que un camión aún está en báscula | Pida a Báscula que termine o anule ese pesaje. |
| Una factura quedó para revisión | Avise a Facturación. Ellos deciden qué hacer con ella. |

## 5.14 · Reportes de Comercio Exterior
<!-- video: 7.14 -->

**Para qué sirve.** Para responder preguntas de la DIAN, del cliente o de la aseguradora.

**Antes de empezar.** Tenga claro el período o el depósito que necesita.

**Cuál usar**

| Reporte | Qué responde |
| --- | --- |
| «Diario de ingresos» | Qué camiones entraron. Es el que se firma con la DIAN. |
| «Diario de salidas» | Qué mercancía se despachó, con su guía y su levante. |
| «Ingresos por producto» | Cuánto trajo un importador entre dos fechas. |
| «Ingresos por agencia» | Qué depósitos maneja una agencia de aduanas. |
| «Movimientos por depósito» | La historia completa de un depósito. |
| «Mercancía en abandono» | Qué mercancía ya pasó el plazo. |
| «Salidas a destino de abandono» | Qué mercancía salió hacia un destino de abandono. |
| «Póliza» | El valor en aduanas de cada mes, para la aseguradora. |

**Pasos**

1. Abra `Reportes` y elija el reporte. Los de ingresos y salidas están en `Reportes › Ingresos y salidas`; los de abandono, en `Reportes › Aduana`.
2. Elija las fechas, el depósito o el tercero.
3. Presione «Generar informe» o «Consultar».
4. Para guardarlo, presione «Descargar PDF» o «Exportar Excel».

![Diario de ingresos](img/7.14-diario-ingresos.jpg)

![Historia completa de un depósito](img/7.14-movimientos.jpg)

![Póliza: valor en aduanas de cada mes](img/7.14-poliza.jpg)

En «Póliza», haga clic en un mes para ver el detalle.

**Qué debe ver.** Los resultados debajo de los filtros.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| No hay resultados | Amplíe las fechas y revise el tercero o el depósito. |
| Un mes de «Póliza» sale en cero | Los levantes de ese mes no tienen valor en aduanas. Complételos en el depósito. |
| Una salida no está en el diario de salidas | El camión aún no se ha ido. Solo aparece lo despachado. |
