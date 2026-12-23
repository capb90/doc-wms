# 6 · Facturación

Facturación revisa los cobros que nacen de la operación, les pone el número de la factura de SIIGO y registra los pagos. La factura legal se hace en SIIGO; el sistema guarda su número y lleva la cuenta de quién debe.

## 6.1 · Cómo nace y se calcula un cobro
<!-- video: 3.1 -->

**Para qué sirve.** Para entender de dónde sale cada valor antes de facturarlo, y explicárselo al cliente.

**Antes de empezar.** Los valores exactos dependen de las tarifas y de los acuerdos de cada cliente. Los administra Facturación en `Tarifas y acuerdos`.

**Cuándo nace cada cobro**

| Servicio | Nace cuando | Cómo se paga |
| --- | --- | --- |
| Báscula | Se registra el camión, antes de pesarlo | De contado o por facturar |
| Montacargas | Bodega termina el uso | De contado o por facturar |
| Guía de salida | Se confirma la salida | De contado o por facturar |
| Almacenamiento | Se confirma el depósito, y en cada período nuevo | Siempre a crédito |
| Papelería | Con el almacenamiento, si la tarifa del cliente la incluye | Con la misma factura |

Los cobros no se crean a mano. Si falta uno, la operación que lo genera aún no se ha terminado.

**Los períodos del almacenamiento**

El almacenamiento se cobra por adelantado, por períodos. Cuántos días dura cada uno depende del ciclo del cliente.

| Regla | Cómo funciona |
| --- | --- |
| Cuándo empieza el primero | En la fecha de ingreso del depósito, no en la de confirmación. |
| Fecha límite | Tres días después de que termina el período. |
| Cuándo se abre el siguiente | Al día siguiente de la fecha límite, si queda mercancía. Empieza el día después de que terminó el anterior. |
| Qué cobra el primero | Toda la mercancía que ingresó y, si la tarifa la incluye, la papelería. |
| Qué cobran los siguientes | La mercancía que queda en bodega ese día, sin papelería. Si la tarifa es un valor fijo o sobre todo el lote, cobran lo mismo. |
| Cuándo deja de cobrarse | Cuando sale toda la mercancía. El depósito se cierra solo. |

![Un depósito con dos períodos por facturar, cada uno con su fecha límite](img/3.1-periodos.jpg)

> **Ejemplo.** Un cliente con ciclo de 15 días ingresa mercancía el 1 de marzo. El primer período va del 1 al 16 de marzo y su fecha límite es el 19. Si el 20 todavía hay mercancía, el sistema abre el segundo período, que empieza el 17.

**De dónde sale la tarifa**

El sistema busca en este orden y usa la primera que encuentra. La columna «Método cálculo» de la factura dice cuál usó.

| «Método cálculo» | Qué es |
| --- | --- |
| «Acuerdo (nivel 1)» | La tarifa pactada con el cliente del depósito. |
| «Tarifa del servicio (nivel 2)» | La tarifa general, para quien no tiene acuerdo. |
| «Precio base (nivel 3)» | El precio fijo del servicio. |
| «Valor mínimo» | Solo en almacenamiento, cuando no hay ninguna tarifa. Revísela antes de facturar. |

La tarifa es la del cliente del depósito, es decir, de quien responde por el pago. No es la del importador.

**Las fórmulas del almacenamiento**

| Fórmula | Qué cobra |
| --- | --- |
| Porcentaje del valor | Un porcentaje del valor de la mercancía. |
| Porcentaje del valor, según el saldo | El mismo porcentaje, pero solo sobre lo que queda en bodega. |
| Según el valor | Una tarifa hasta cierto valor de la mercancía; por encima, un porcentaje. |
| Por cantidad | Una tarifa por cada caja, bulto o saco. |
| Por unidad de carga | Una tarifa por cada contenedor, tanquero o remolque. |
| Por vehículo | Una tarifa por cada camión. |
| Por tonelada o por kilo | El peso por la tarifa, con un mínimo. |
| Por umbral de peso | Un mínimo si pesa poco; una tarifa por kilo si pesa más. |
| Por tramos | Una tarifa hasta un límite y otra desde ese límite. |
| Descargada o en el vehículo | Un porcentaje de lo que se descargó, más una tarifa por cada camión que se queda cargado. |
| Fijo | El mismo valor siempre. |

Muchas tarifas tienen un mínimo: si la cuenta da menos, se cobra el mínimo. El montacargas tiene su propia fórmula, con una tarifa por tipo de vehículo.

> **Los dólares.** El valor de la mercancía se pasa a pesos con la tasa de cambio de la semana en que ingresó el depósito. Esa tasa no cambia en los períodos siguientes. Vea la sección 6.12.

**Pasos para revisar de dónde sale un valor**

1. En «Pendientes», pestaña «Almacenamiento», abra el depósito. Ahí están sus períodos, con la fecha límite y el valor de cada uno.
2. Presione «Facturar».
3. En la línea, mire el «Método cálculo» y presione el signo de pregunta. Muestra la cuenta completa.
4. Cierre la ventana. Mientras no facture, no cambia nada.

**Qué debe ver.** Un renglón por cada período pendiente, con su valor.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| El depósito no tiene cobro | Revise que esté confirmado y que tenga cliente (sección 6.5). |
| El valor no es el esperado | Revise el «Método cálculo»: si no dice «Acuerdo (nivel 1)», el cliente no tiene acuerdo para ese servicio. |
| Dice «Valor mínimo» | No hay tarifa para ese caso. Créela antes de facturar. |

## 6.2 · Pendientes
<!-- video: 3.2 -->

**Para qué sirve.** Para ver todo lo que falta por facturar. Es la pantalla de trabajo de Facturación.

**Antes de empezar.** No hay que hacer nada: los cobros llegan solos.

**Pasos**

1. Abra `Facturación › Pendientes`.
2. Elija la pestaña del servicio (1): «Báscula», «Guía de salida», «Montacargas» o «Almacenamiento». El número dice cuántos cobros tiene.
3. Presione un cobro de la lista (2). Su detalle sale a la derecha.
4. Lea la etiqueta y el texto que la acompaña (3): dicen por qué está pendiente.
5. Para buscar, escriba el depósito, la placa, el tiquete, el manifiesto o el NIT.
6. Para ver solo una parte, presione «Filtros», elija y presione «Aplicar».
7. Para cambiar qué va primero, use «Orden»: «Más recientes», «Más días» o «Mayor pendiente».

![Cobros de báscula y el detalle de uno](img/3.2-bascula.jpg){ancho=100}

![Un depósito pendiente, con sus períodos](img/3.2-almacenamiento.jpg){ancho=100}

![Los filtros de Pendientes](img/3.2-filtros.jpg){ancho=52}

**Qué significa cada etiqueta**

| Etiqueta | Qué significa | Qué hacer |
| --- | --- | --- |
| «Borrador a crédito» | El servicio quedó por facturar. | Facturarlo (sección 6.4). |
| «Pagada sin N.º SIIGO» | El cliente ya pagó. Falta la factura. | Ponerle el número (sección 6.3). |
| «Período anterior» | El período terminó y sigue sin facturar. | Facturarlo cuanto antes. |
| «Período actual» | El período sigue abierto. | Ya se puede facturar. |
| «Depósito cerrado» | Ya salió toda la mercancía y falta facturar. | Facturarlo. |
| «Anulada» | La factura se anuló y falta hacer la nueva. | Refacturar o descartar (sección 6.11). |
| «Origen anulado» | Se anuló el pesaje o el depósito, pero la factura sigue vigente. | Revisarla (sección 6.11). |

**Qué debe ver.** La lista del servicio, con el valor de cada cobro. En «Almacenamiento», «Período» dice cuántos días lleva abierto el período más antiguo sin facturar; los días que la mercancía lleva en bodega, desde el ingreso, salen en el detalle. En un depósito, abajo del detalle están los terceros, la mercancía, los levantes, las entradas y las salidas.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| Un cobro no aparece | Revise la pestaña del servicio y quite los filtros con «Limpiar filtros». Si ya se facturó, está en Facturas. |
| Un depósito no aparece | Compruebe que esté confirmado y que tenga cliente. Sin cliente no hay cobro. |
| El depósito tiene un aviso de tasa | Falta la tasa de la semana de ingreso. Regístrela (sección 6.12). |

## 6.3 · Facturar un cobro de contado
<!-- video: 3.3 -->

**Para qué sirve.** Para ponerle el N.º SIIGO a un cobro que el cliente ya pagó en Báscula, Bodega o Comercio Exterior.

**Antes de empezar.** Haga la factura en SIIGO y tenga su número.

**Pasos**

1. En «Pendientes», abra la pestaña del servicio y elija un cobro «Pagada sin N.º SIIGO».
2. Presione «Facturar».
3. Revise el destinatario (1). Cámbielo si el cliente pidió la factura a nombre de otro.
4. Escriba el «N.º SIIGO» (2).
5. Presione el botón para facturar (3).

![Facturar un cobro que ya está pagado](img/3.3-ventana.jpg){ancho=100}

**Qué debe ver.** El aviso de que la factura quedó facturada. Como ya está pagada, pasa a `Facturación › Archivadas`.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| No deja cambiar el valor | Es correcto: el dinero ya se recibió. Si el valor está mal, se corrige desde la operación que lo cobró. |
| Escribió mal el número | En Archivadas, abra «Acciones» de la factura y elija «Corregir N.º SIIGO». |
| Son varios cobros en una sola factura de SIIGO | No los facture uno por uno. Consolídelos (sección 6.8). |

## 6.4 · Facturar almacenamiento
<!-- video: 3.4 -->

**Para qué sirve.** Para revisar el cobro de un período y emitir su factura. Los cobros a crédito de báscula, guía y montacargas se facturan igual.

**Antes de empezar.** Tenga el número de la factura de SIIGO. Compruebe que el cliente y el tipo de mercancía estén bien (sección 6.5).

**Pasos**

1. En «Pendientes», pestaña «Almacenamiento», abra el depósito y presione «Facturar». Con varios períodos pendientes, se factura primero el más antiguo.
2. Revise el destinatario (1) y la fecha de la factura (2). El vencimiento se calcula con el plazo de pago del cliente.
3. Para ver de dónde sale el valor, presione el signo de pregunta de la línea (3).
4. Revise las retenciones (4). Vienen de las condiciones del cliente; puede corregirlas, quitarlas o agregar otra, solo para esta factura.
5. Escriba el «N.º SIIGO» (5).
6. Presione el botón para facturar (6).

![La factura de un período de almacenamiento](img/3.4-ventana.jpg){ancho=100}

![«¿Cómo se calculó?»: la fórmula, los datos y la cuenta](img/3.4-calculo.jpg){ancho=62}

**Qué debe ver.** El aviso de que quedó facturada. La factura pasa a `Facturación › Facturas` con el estado «Aprobada». Si el depósito tiene otro período por facturar, sigue en Pendientes.

**Las retenciones**

| Retención | Sobre qué se calcula |
| --- | --- |
| Retención en la fuente | El subtotal, sin IVA. |
| ReteICA | El subtotal, sin IVA. |
| ReteIVA | El valor del IVA. |

El «Neto a recibir» es el total menos las retenciones. Es lo que el cliente va a pagar.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| La línea dice «Valor mínimo» | El cliente no tiene tarifa. Cree la tarifa en Clientes y acuerdos; el borrador se vuelve a calcular. |
| La fecha no se puede elegir | No puede ser futura ni anterior a la creación del cobro. |
| El depósito cambió después de facturar | La factura no se corrige sola. Anúlela y vuelva a facturar (sección 6.11). |

## 6.5 · Cliente y tipo de mercancía
<!-- video: 3.5 -->

**Para qué sirve.** Para que cada depósito se cobre con la tarifa correcta.

**Antes de empezar.** El tipo de mercancía lo asigna solo Facturación. El cliente lo pone Comercio Exterior, y Facturación también lo puede corregir. Si falta el cliente, el almacenamiento no se cobra. Si falta el tipo, se cobra con la tarifa general.

**Pasos para completar los que faltan**

1. En «Pendientes», busque el aviso amarillo de arriba y presione «Ver depósitos».
2. En la fila del depósito, presione «Asignar».
3. Elija el cliente y el «Tipo de mercancía», y presione «Guardar».

![Depósitos a los que les falta el tipo de mercancía](img/3.5-sin-tipo.jpg)

![Asignar el tipo de mercancía](img/3.5-asignar.jpg){ancho=55}

**Pasos para corregir uno**

1. Abra el depósito en la pestaña «Almacenamiento».
2. Presione «Cambiar» (1).
3. Elija el cliente o el tipo correcto y presione «Guardar».

![El cliente, a quién se factura y el tipo de mercancía](img/3.5-cambiar.jpg)

**Qué debe ver.** El aviso «Guardado». El cobro que está en Borrador se calcula otra vez, con la tarifa que corresponde.

> **«Facturar a».** Es quien recibe la factura. Casi siempre es el mismo cliente. Si otro paga por él, se configura en Clientes y acuerdos.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| No sale el botón «Cambiar» | El sistema muestra ahí mismo la razón. Lo usual es que el período ya esté facturado: anule la factura primero. |
| El cliente no está en la lista | No está registrado. Créelo con el botón «+». |

## 6.6 · Ajustar un valor y agregar líneas
<!-- video: 3.6 -->

**Para qué sirve.** Para cobrar un valor distinto al calculado, o sumar un cobro adicional en la misma factura.

**Antes de empezar.** Solo se puede antes de facturar, y en cobros a crédito.

**Pasos para ajustar un valor**

1. En «Facturar», escriba el nuevo valor en «Total con IVA» de la línea (1).
2. Pase el cursor por el icono azul: muestra el valor calculado.

**Pasos para agregar una línea**

1. Presione «Agregar línea» (2).
2. Elija el servicio, describa el cobro y escriba la cantidad y el «Valor unitario», sin IVA.
3. Revise el «Total con IVA» y presione «Agregar».
4. Si se equivocó, quite la línea con la equis (3).

![Una línea ajustada y otra agregada a mano](img/3.6-ventana.jpg){ancho=100}

![Agregar una línea](img/3.6-linea.jpg){ancho=52}

**Qué debe ver.** El resumen con el total nuevo. La línea queda marcada «Agregada a mano».

**Las marcas de una línea**

| Marca | Qué significa |
| --- | --- |
| Acuerdo, tarifa o precio base | El sistema calculó el valor con una tarifa. |
| «Valor fijado» | El valor quedó definido cuando se prestó el servicio, como en báscula y montacargas. |
| «Agregada a mano» | La agregó Facturación. |

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| No deja quitar una línea | Solo se quitan las que se agregaron a mano. Para no cobrar una calculada, ajuste su valor. |
| No sale «Agregar línea» | El cobro ya está pagado de contado. Ese valor no cambia. |

## 6.7 · Consolidar facturas a crédito
<!-- video: 3.7 -->

**Para qué sirve.** Para unir varios cobros a crédito en una sola factura.

**Antes de empezar.** Tenga el número de la factura de SIIGO.

**Pasos**

1. En «Pendientes», presione «Consolidar facturas».
2. Elija «Almacenamiento», para unir lo que deben los depósitos de un cliente, u «Otros servicios», para unir báscula, guías y montacargas.
3. En «Otros servicios», elija «A crédito».
4. Marque los cobros (1). Abajo ve cuántos lleva y cuánto suman (2).
5. Presione «Siguiente: facturar» (3).
6. Revise el destinatario, la fecha, las líneas y las retenciones.
7. Escriba el «N.º SIIGO» y presione el botón para facturar.

![Paso 1: elegir los cobros](img/3.7-cobros.jpg){ancho=100}

![Paso 2: revisar y facturar](img/3.7-facturar.jpg){ancho=100}

**Qué se puede unir**

| Regla | Detalle |
| --- | --- |
| Almacenamiento | Todo debe ser de un mismo cliente: los períodos y los demás cobros a crédito de sus depósitos. Un período por depósito en cada factura. |
| Otros servicios | Báscula, guías y montacargas, aunque sean de clientes distintos. |
| Contado y crédito | Nunca se mezclan. |
| Destinatarios distintos | Elija a nombre de quién va la factura. El sistema puede pedirle el plazo de pago. |

**Qué debe ver.** La factura en `Facturación › Facturas`, pestaña «Consolidadas». Toda factura de dos o más cobros queda ahí.

![La factura consolidada, con sus depósitos](img/3.7-consolidada.jpg)

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| Dice que los cobros no son de un mismo cliente | En «Almacenamiento» la factura es de un solo cliente. Quite los de otros, o use «Otros servicios» si no son períodos. |
| Falta un período del depósito | Se factura un período a la vez, empezando por el más antiguo. |

## 6.8 · Consolidar cobros de contado
<!-- video: 3.8 -->

**Para qué sirve.** Para ponerle un solo N.º SIIGO a varios cobros que ya están pagados.

**Antes de empezar.** Haga una sola factura en SIIGO por la suma de los cobros.

**Pasos**

1. En «Pendientes», presione «Consolidar facturas» y elija «Otros servicios».
2. Deje «De contado» (1).
3. Marque los cobros (2) y presione «Siguiente: facturar» (3).
4. Elija a nombre de quién va la factura.
5. Escriba el «N.º SIIGO» y presione el botón para facturar.

![Cobros pagados que se van a unir](img/3.8-cobros.jpg){ancho=100}

![El número de SIIGO del grupo](img/3.8-facturar.jpg){ancho=100}

**Qué debe ver.** El grupo en `Facturación › Archivadas`, pestaña «Consolidadas», con el saldo en cero. La fecha es la del cobro más antiguo.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| El número quedó mal | Corríjalo desde el grupo. Cambia en todos sus cobros a la vez. |
| Se incluyó un cobro que no era | Abra la factura y presione «Deshacer grupo». Los cobros vuelven a Pendientes. |

## 6.9 · Facturas y Archivadas
<!-- video: 3.9 -->

**Para qué sirve.** Para consultar cualquier factura: cuánto vale, cuánto falta por pagar y qué cobra.

**Antes de empezar.** La factura ya debe tener N.º SIIGO. Las que no lo tienen están en Pendientes.

**Pasos**

1. Abra `Facturación › Facturas`. Ahí están las que faltan por cobrar.
2. Elija la pestaña del servicio, o «Consolidadas».
3. Use las casillas de los títulos para filtrar: número, fechas, destinatario o estado.
4. Presione la flecha de una fila para ver sus servicios, pagos y retenciones.
5. En «Acciones», elija «Ver detalle» para abrir la factura completa.
6. Para ver las pagadas y las anuladas, abra `Facturación › Archivadas`.

![Facturas de almacenamiento por cobrar](img/3.9-lista.jpg)

![Una factura abierta desde la lista](img/3.9-fila.jpg){ancho=100}

![El detalle completo de una factura](img/3.9-detalle.jpg){ancho=100}

**Los estados**

| Estado | Qué significa | Dónde está |
| --- | --- | --- |
| «Borrador» | Falta facturarla. | Pendientes |
| «Aprobada» | Tiene número y no se ha pagado. | Facturas |
| «Pago parcial» | Tiene abonos, pero queda saldo. | Facturas |
| «Vencida» | Pasó la fecha de pago y queda saldo. | Facturas |
| «Pagada» | No debe nada. | Archivadas |
| «Anulada» | Se anuló con un motivo. | Archivadas |

**Las acciones de una factura**

| Acción | Para qué sirve |
| --- | --- |
| «Ver detalle» | Abrir la factura completa, con su historial. |
| «Corregir N.º SIIGO» | Cambiar un número mal escrito. |
| «Editar» | Corregir el detalle y las observaciones. |
| «Descargar PDF» | Bajar la copia de la factura. |
| «Anular» | Dejarla sin efecto (sección 6.11). |

**Qué debe ver.** La factura con su valor, su saldo y su estado.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| La factura no está en la pestaña del servicio | Si une dos o más cobros, está en «Consolidadas». Si ya se pagó, está en Archivadas. |

## 6.10 · Pagos
<!-- video: 3.10 -->

**Para qué sirve.** Para registrar lo que paga el cliente y saber cuánto debe.

**Antes de empezar.** La factura debe tener N.º SIIGO. Si tiene el comprobante, téngalo en JPG, PNG, WEBP o PDF, de hasta 5 MB.

**Pasos si pagó todo**

1. En «Facturas», busque la factura y presione «Pagar».
2. Elija «Pago completo en efectivo» o «Pago completo por transferencia». El pago queda registrado de inmediato.

![Las formas de registrar un pago](img/3.10-pagar.jpg)

**Pasos si es un abono, o si tiene comprobante**

1. Presione «Pagar» y elija «Otro valor».
2. Escriba el monto, la fecha, el método y la referencia.
3. Presione «Seleccionar archivo» y elija el comprobante.
4. Presione el botón para registrar el pago.

![Un abono con su comprobante](img/3.10-otro-valor.jpg){ancho=60}

**Pasos para anular un pago**

1. Abra el detalle de la factura y baje a «Pagos».
2. Presione el botón para anular el pago, escriba el motivo y confirme.

![Anular un pago, con su motivo](img/3.10-anular.jpg){ancho=55}

**Qué debe ver.** El aviso del pago registrado. Con un abono, la factura queda en «Pago parcial». Con el pago completo, pasa a Archivadas.

**Consultar los pagos.** `Facturación › Pagos` lista todos los pagos por servicio, con su comprobante. Desde ahí también se registran, con «Agregar pago» (1).

![Todos los pagos](img/3.10-lista.jpg)

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| No deja escribir el monto | No puede ser mayor que el saldo. |
| El cliente pagó varias facturas con una transferencia | Registre un pago en cada factura, con la misma referencia. |
| Se registró en la factura equivocada | Anule ese pago y regístrelo en la correcta. |

## 6.11 · Anular, refacturar y revisar alertas
<!-- video: 3.11 -->

**Para qué sirve.** Para corregir una factura que ya tiene número. Una factura emitida no se edita: se anula y se hace otra.

**Antes de empezar.** Haga la nota crédito en SIIGO y tenga su número.

**Pasos para anular**

1. En «Facturas», abra «Acciones» y elija «Anular».
2. Escriba el «N.º de la nota crédito» y el motivo.
3. Presione «Anular».

![Anular con la nota crédito](img/3.11-anular.jpg){ancho=55}

**Pasos para refacturar**

1. En «Pendientes», pestaña «Almacenamiento», abra el depósito con la etiqueta «Anulada».
2. Presione «Refacturar» (1) y confirme.
3. Corrija lo que estaba mal y facture (sección 6.4).

![El período anulado vuelve a Pendientes](img/3.11-anulada.jpg)

![Confirmar la factura nueva](img/3.11-refacturar.jpg){ancho=55}

**Pasos si el período no se va a cobrar**

1. En Pendientes, abra las acciones del depósito y elija «Descartar».
2. Escriba el motivo y confirme. El período sale de Pendientes y queda sin cobro.

![Descartar un período anulado](img/3.11-descartar.jpg){ancho=55}

**Pasos para atender una alerta**

El sistema avisa cuando cambia o se anula la operación de una factura. No toca las que ya tienen N.º SIIGO.

1. En «Pendientes», abra el cobro con la etiqueta «Origen anulado».
2. Lea la alerta. «Ver origen» lo lleva a la operación.
3. Si la factura se conserva, elija «Marcar como revisada» en sus acciones y escriba el motivo.
4. Si no, anúlela.

![Una factura cuyo pesaje se anuló](img/3.11-alerta.jpg)

**Qué debe ver.** La factura anulada en Archivadas, con el número de su nota crédito.

**Qué pasa cuando se anula una operación**

| La factura | Qué hace el sistema |
| --- | --- |
| No tiene N.º SIIGO y cobra una sola operación | La anula sola. |
| Tiene N.º SIIGO, o cobra varias operaciones | La deja igual y crea una alerta para que usted la revise. |

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| No sale «Refacturar» | Solo se refacturan los períodos de almacenamiento, y una sola vez por factura anulada. |
| Se descartó por error | El sistema no lo deshace. Consulte con el administrador antes de seguir. |

## 6.12 · La tasa de la semana
<!-- video: 3.12 -->

**Para qué sirve.** Para pasar a pesos el valor de la mercancía. El sistema necesita una tasa por semana.

**Antes de empezar.** La puede registrar Facturación o Comercio Exterior.

**Pasos**

1. Cuando salga el aviso amarillo, presione «Registrar tasa».
2. Revise las fechas. Ya vienen con la semana siguiente.
3. Escriba la tasa y presione «Registrar».

![El aviso, cuando la tasa está por vencer](img/3.12-aviso.jpg)

**Si la tasa se vence.** Sale la ventana «Tasa de cambio vencida» y no se puede seguir hasta registrarla. Solo detiene a Facturación y a Comercio Exterior; Vigilancia, Báscula y Bodega siguen trabajando.

![La ventana que sale cuando la tasa se vence](img/3.12-vencida.jpg){ancho=60}

**El historial.** Está en `Configuración › Tasas de cambio`; en Comercio Exterior, en `Configuración › Generales › Tasas de cambio`. Con «Consulta automática» encendida, el sistema busca la tasa oficial y la registra. Con «Nueva tasa» la registra usted.

![Historial de tasas](img/3.12-historial.jpg)

**Qué debe ver.** El aviso «Tasa registrada.».

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| Registró una tasa equivocada | En Tasas de cambio, presione «Editar». Las facturas en Borrador se recalculan; las ya emitidas y los levantes registrados no cambian. |
| La consulta automática no trajo la tasa | Regístrela a mano. |

## 6.13 · Facturas vencidas y bloqueo de salidas
<!-- video: 3.13 -->

**Para qué sirve.** Para saber cuándo un cliente no puede sacar mercancía, y cómo se arregla.

**Antes de empezar.** Este bloqueo lo pone el sistema solo, y lo quita solo. Hay otro que se pone a mano: está en la sección 8.3.

**Cuándo se bloquea**

| Motivo | Detalle |
| --- | --- |
| Límite de crédito | Lo que el cliente debe supera su límite. Si no tiene límite, este motivo no aplica. |
| Factura muy vencida | Tiene una factura vencida hace más de 30 días. El administrador puede cambiar ese número. |

El bloqueo solo impide confirmar salidas. El cliente puede seguir ingresando mercancía, y todo lo demás funciona igual.

**Pasos para revisar un cliente**

1. En «Facturas», filtre por el destinatario y por el estado «Vencida».
2. En `Tarifas y acuerdos › Clientes y acuerdos`, presione «Configurar» en la fila del cliente. Revise «Plazo de pago» y «Límite de crédito».

![Una factura vencida](img/3.13-vencida.jpg)

![El plazo y el límite de crédito del cliente](img/3.13-condiciones.jpg){ancho=62}

**Pasos para levantar el bloqueo**

1. Registre el pago del cliente (sección 6.10).
2. Avise a Comercio Exterior para que confirme la salida de nuevo.

![Lo que ve Comercio Exterior cuando hay bloqueo](img/3.13-bloqueo.jpg){ancho=100}

**Qué debe ver.** Con el pago registrado, la salida se confirma sin hacer nada más.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| Pagó y sigue bloqueado | Revise si tiene otra factura vencida o si todavía supera el límite. El mensaje dice cuál es la razón. |
| No debe nada y sigue bloqueado | Alguien bloqueó sus salidas a mano. Lea el motivo en el detalle del cliente y, si ya se resolvió, presione «Desbloquear salidas» (sección 8.3). |
| La gerencia autoriza la salida sin pago | El bloqueo no se salta. Suba el límite de crédito del cliente, si ese es el motivo. |

## 6.14 · Reportes de Facturación
<!-- video: 3.14 -->

**Para qué sirve.** Para entregar cuentas, resolver reclamos y preparar los informes del mes.

**Antes de empezar.** Tenga a mano las fechas, el año o el número del depósito que va a consultar.

**Pasos**

1. Abra `Reportes › Facturación` y elija el reporte.
2. Escriba los datos que pide y presione «Consultar».
3. Descárguelo con «Exportar Excel» o «Descargar PDF».

**Qué muestra cada uno**

| Reporte | Para qué sirve | Qué pide |
| --- | --- | --- |
| «Cobros por servicio» | Los cobros de un servicio, uno por renglón. | Servicio y fechas |
| «Facturación por CPI» | La historia de un depósito: mercancía, salidas y facturas. | N.º de depósito o CPI |
| «Facturación anual» | Cuánto se facturó cada mes. Al abrir un mes, sus facturas. | Año y servicio |
| «Póliza» | El valor en aduanas de los levantes de cada mes, para la aseguradora. Solo en Excel. | Año |

![Cobros por servicio](img/3.14-servicio.jpg){ancho=100}

![Facturación por CPI](img/3.14-cpi.jpg){ancho=100}

![Facturación anual, con un mes abierto](img/3.14-anual.jpg)

![Informe de póliza](img/3.14-poliza.jpg)

**Qué debe ver.** La tabla con los datos y sus totales.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| Facturación anual no trae una factura | Solo suma las que ya tienen N.º SIIGO. |
| No encuentra el depósito | Escriba el número completo, tal como sale en Pendientes. |
| El botón para descargar está apagado | Presione «Consultar» primero. |
