# 3 · Báscula

Báscula pesa los camiones, cobra el pesaje y entrega el tiquete. También abre el depósito de la mercancía que entra. Cada camión pasa por estos pasos: registro, cobro, tiquete y, si vuelve a pesarse, repesaje.

## 3.1 · La cola de camiones
<!-- video: 5.1 -->

**Para qué sirve.** Para saber qué camiones esperan en Báscula, qué le falta a cada uno y atenderlos.

**Antes de empezar.** Vigilancia debe haber registrado el ingreso del camión, con un motivo que pase por Báscula.

**Pasos**

1. Abra `Báscula › Proceso de pesaje`. El último camión en llegar queda de primero.
2. Busque el camión por su placa, por la mercancía o por el número de documento.
3. Si el camión está sin iniciar, presione «Atender» y elija la operación. Si ya empezó, presione «Continuar»: el sistema lo lleva al paso que falta.

![Cola con un camión en cada estado](img/5.1-cola.jpg)

**Los estados de la cola**

| Estado | Qué falta |
| --- | --- |
| «Sin iniciar» | Nadie lo ha atendido. |
| «Por pesar» | Se guardó el registro, pero falta el primer peso. |
| «Por cobrar» | Ya tiene el primer peso. Falta el cobro. |
| «Por repesar» | Ya se cobró. Falta el segundo peso. |

**Las tres operaciones**

| Operación | Cuándo se usa |
| --- | --- |
| «Entrada» | El camión trae mercancía para un depósito. Se pesa cargado primero. |
| «Salida» | El camión retira mercancía. Se pesa vacío primero. |
| «Solo pesaje» | El camión solo viene a pesarse. |

![Opciones del botón «Atender»](img/5.1-atender.jpg){ancho=75}

**Qué debe ver.** El registro del camión, con la placa arriba. Desde ahí, el botón «Cola» le permite pasar a otro camión y la flecha («Volver a la cola») lo devuelve a la lista.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| El camión no aparece | Revise que esté en la pestaña «Todos» y sin filtros. Si no está, pregunte a Vigilancia si lo registró y con qué motivo. |
| Eligió la operación equivocada | Antes de guardar, presione «Cambiar tipo». Si ya guardó, anule el registro (sección 3.11) y atienda el camión de nuevo. |
| Salió del registro sin guardar | Lo que escribió se perdió. Vuelva a atender el camión. |

> **Atajos del teclado.** Enter ejecuta el botón principal del paso: guardar, cobrar o finalizar. F2 lo lleva al peso del indicador. Alt+N abre la cola y Alt+K, los camiones por repesar.

## 3.2 · Solo pesaje
<!-- video: 5.2 -->

**Para qué sirve.** Para pesar y cobrar un camión que no deja ni retira mercancía.

**Antes de empezar.** El camión debe estar sobre la báscula. Pregunte el nombre o el documento del conductor.

**Pasos**

1. En la cola, presione «Atender» y elija «Solo pesaje».
2. Revise la empresa y el país. En «Buscar conductor», escriba el nombre o el documento y elíjalo (1). Si es nuevo, créelo con el botón «+».
3. Si el pesaje es para una empresa o una persona registrada, búsquela en «Tercero (nombre o NIT, opcional)».
4. En «P. Indicador (kg)», escriba lo que marca la báscula (2) y presione «Guardar».

![Registro de un solo pesaje, con el conductor y el peso señalados](img/5.2-registro.jpg)

En el cobro:

1. Elija a quién se le cobra. Si el conductor no pide factura a su nombre, use «Consumidor final».
2. Deje «Pago inmediato» y elija «Efectivo» o «Transferencia».
3. Presione «Cobrar».

![Cobro de contado al consumidor final](img/5.2-cobro.jpg){ancho=78}

**Qué debe ver.** «Pesaje registrado», con el número de tiquete. Presione «Imprimir» para entregar el tiquete (1) y «Finalizar» para volver a la cola (2).

![Pesaje registrado, con los botones «Imprimir» y «Finalizar»](img/5.2-tiquete.jpg)

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| Pide confirmar «Guardar sin pesaje» | Falta el peso. Vuelva y escríbalo, o guarde así si lo va a pesar después: el camión queda «Por pesar». |
| El camión va a volver a pesarse | Encienda «Req. 2.º pesaje» antes de guardar. Después del cobro queda «Por repesar». |
| No encuentra al conductor | Búsquelo por el número de documento. Si no está, créelo con el botón «+». |

## 3.3 · Entrada de importación
<!-- video: 5.3 -->

**Para qué sirve.** Para registrar un camión que trae mercancía de importación y tomar su primer peso. Al guardar se crea el depósito.

**Antes de empezar.** Tenga a la mano la carta porte y el manifiesto. El camión debe estar cargado y sobre la báscula.

**Pasos**

1. En la cola, presione «Atender» y elija «Entrada».
2. Revise lo que registró Vigilancia. En «2. Camión y conductor», confirme la empresa (1), busque al conductor (2) y revise el país (3).

![Datos de Vigilancia, del camión y del conductor](img/5.3-camion.jpg)

En «3. Registro de operación»:

1. Revise que esté marcada «Importación». El sistema conserva la modalidad del camión anterior.
2. En «Número de documento», escriba el de la carta porte.
3. En «N.º de manifiesto», escriba el del manifiesto.
4. Busque el producto, revise el embalaje y escriba la cantidad del documento. Para más productos, presione «Agregar producto».

![Documento, manifiesto y mercancía de la importación](img/5.3-documento.jpg)

En «4. Pesaje en báscula (kg)»:

1. En «P. Indicador (kg)», escriba lo que marca la báscula.
2. En «P. Manifiesto (kg)», escriba el peso del documento. El sistema lo usa como peso de la mercancía y calcula la tara.
3. Presione «Guardar», arriba a la derecha.

![Pesos de la entrada](img/5.3-pesos.jpg)

**Qué debe ver.** El aviso de que la entrada queda «Por cobrar» y el paso «Cobro» (sección 3.4). El peso de la mercancía es provisional: el real sale en el repesaje.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| «Escriba el número del manifiesto.» o «Escriba el peso del manifiesto.» | En una importación con carta porte, los dos son obligatorios. |
| «Complete el producto y la cantidad de cada línea.» | Falta un dato en la mercancía. Complételo o quite la línea que sobra. |
| «El peso de la mercancía no puede ser mayor que el peso del indicador.» | Revise los dos pesos: uno está mal escrito. |
| «Elija el depósito del camión o «Es otro documento».» | Ese documento ya tiene un depósito abierto. Vea la sección 3.7. |
| El producto no está en la lista | Créelo con el botón «+» de la línea. Comercio Exterior recibe un aviso para revisarlo. |

## 3.4 · El cobro
<!-- video: 5.4 -->

**Para qué sirve.** Para cobrar el pesaje a quien corresponde y dejar claro si pagó o queda pendiente.

**Antes de empezar.** El camión debe tener el primer peso. Pregunte quién paga y si paga ahora.

**A quién se le puede cobrar**

| Opción | Cuándo se usa |
| --- | --- |
| «Tercero registrado» | Un cliente o empresa que ya está en el sistema. |
| «Conductor del vehículo» | Paga el conductor y quiere la factura a su nombre. |
| «Persona no registrada» | Paga alguien que no está en el sistema. Se piden sus datos. |
| «Consumidor final» | Quien paga no necesita factura a su nombre. |

**Pasos, si paga ahora**

1. Elija a quién se le cobra.
2. Deje «Pago inmediato».
3. Elija «Efectivo» o «Transferencia» y presione «Cobrar».

![Cobro con pago inmediato](img/5.4-inmediato.jpg){ancho=78}

**Pasos, si queda pendiente**

1. En «Tercero registrado», busque el cliente por su nombre o su NIT.
2. Elija «Pendiente por facturar».
3. Presione «Cobrar».

![Cobro que queda pendiente en la cuenta del cliente](img/5.4-pendiente.jpg){ancho=78}

**Qué debe ver.** El aviso «Cobro registrado.» o «Cobro pendiente por facturar.» y el paso «Tiquete». Lo pendiente lo factura después el área de Facturación.

> **El valor no se escribe a mano.** El sistema lo calcula con la tarifa del cliente. Si el valor no es el esperado, revise a quién le está cobrando y avise a Facturación.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| «Registre el primer peso antes de cobrar.» | Presione «Ir al registro», escriba el peso y guarde. |
| Ve un error en el registro | Presione «Editar registro», corríjalo y guarde. Después vuelve al cobro. |
| El cliente no está en la lista | Créelo con el botón «+», con su nombre y su documento. |
| Ya cobró y se equivocó de cliente | Avise a Facturación. |

## 3.5 · Tiquete y repesaje
<!-- video: 5.5 -->

**Para qué sirve.** Para pesar el camión por segunda vez, conocer el peso real de la mercancía y entregar el tiquete.

**Antes de empezar.** El camión debe haber descargado y estar vacío sobre la báscula.

**Pasos**

1. En la cola, abra «Por repesar» y presione «Continuar».
2. En «P. Vehículo / Tara (repesaje)», escriba el peso del camión vacío (1).
3. Revise «P. Mercancía (indicador − tara real)» (2). Si es distinto del manifiesto, abajo aparece la diferencia.
4. Presione «Registrar repesaje».

![Repesaje de una entrada, con el peso real de la mercancía](img/5.5-repesaje.jpg){ancho=80}

Para imprimir el tiquete:

1. Presione «Imprimir» y marque lo que debe salir: «Entrada», «Tara» o «Repesaje».
2. Si piden el comprobante del cobro, encienda «Incluir recibo».
3. Presione «Imprimir» y, al terminar, «Finalizar».

![Ventana para elegir qué sale en el tiquete](img/5.5-imprimir.jpg){ancho=28}

**Qué debe ver.** Los avisos «Repesaje registrado.» y «El ciclo quedó completo.» El camión sale de la cola. El tiquete también se puede imprimir antes del repesaje, con los datos que haya hasta ese momento.

![Tiquete impreso](img/5.5-tiquete.jpg){ancho=30}

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| «La tara no puede ser mayor o igual que el peso del indicador.» | Revise el número: el camión vacío pesa menos que cargado. |
| El camión no va a volver a pesarse | Presione «Cerrar sin repesaje». El peso de la mercancía queda como se declaró. |
| Escribió mal el peso y ya lo registró | Use «Modificar pesaje» (sección 3.10). Solo hay un repesaje por camión. |
| No se abre la impresión | Revise que el navegador permita ventanas emergentes para el sistema. |

## 3.6 · Exportación e inspección física
<!-- video: 5.6 -->

**Para qué sirve.** Para registrar un camión que trae mercancía de exportación o que viene a inspección. Los dos son una «Entrada»; cambia lo que se pide.

**Antes de empezar.** Confirme con el conductor o con el documento a cuál de los dos viene.

**Qué se pide en cada modalidad**

| Dato | Importación | Exportación | Inspección física |
| --- | --- | --- | --- |
| Número de documento | Obligatorio | Obligatorio | Opcional |
| Número y peso del manifiesto | Obligatorios con carta porte | Opcionales | Opcionales |
| Mercancía | Obligatoria | Obligatoria | Opcional |
| Descripción de la inspección | No se pide | No se pide | Obligatoria |

**Pasos, en una exportación**

1. En «Modalidad», marque «Exportación».
2. Escriba el número de documento.
3. Busque el producto y escriba la cantidad. Después escriba los pesos y presione «Guardar».

![Registro de una exportación](img/5.6-exportacion.jpg)

**Pasos, en una inspección**

1. En «Modalidad», marque «Inspección física».
2. En «Descripción de la inspección», escriba qué se va a revisar, con diez letras o más. Después escriba el peso y presione «Guardar».

![Registro de una inspección física](img/5.6-inspeccion.jpg)

**Qué debe ver.** El paso «Cobro». De ahí en adelante todo es igual a una importación.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| «Describa la inspección (de 10 a 500 caracteres).» | Escriba una descripción más completa. |
| «Complete el producto y la cantidad de cada línea.» | Complete la línea o quítela con el botón de la caneca. |
| Guardó con la modalidad equivocada | Antes de cobrar, presione «Editar registro» y cámbiela. |

> **Tanqueros y contenedores.** Báscula registra el producto y la cantidad. Las unidades de carga las completa Comercio Exterior en el depósito.

## 3.7 · Varios camiones con el mismo documento
<!-- video: 5.7 -->

**Para qué sirve.** Para que todos los camiones de una misma carta porte queden en un solo depósito.

**Antes de empezar.** Revise que el número del documento sea exactamente el mismo.

**Pasos**

1. Atienda el camión como «Entrada». En «Número de documento», escriba al menos tres caracteres y elija el documento de la lista.
2. En «Depósito», revise la transportadora y las placas que ya llegaron. Marque la tarjeta del depósito. El cliente sale en blanco mientras Comercio Exterior no lo registre.
3. Si el número coincide, pero es otra mercancía, marque «Es otro documento: crear depósito nuevo».

![Depósito abierto con el mismo documento y opción para crear otro](img/5.7-deposito.jpg)

Después escriba el manifiesto, la mercancía y los pesos de este camión, y presione «Guardar».

**Qué debe ver.** El paso «Cobro». El camión queda en el depósito que eligió, con su propio tiquete y su propio cobro.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| No aparece ningún depósito | El documento no tiene uno abierto en los últimos tres meses. Al guardar se crea uno nuevo. |
| El depósito sale con un candado | Ya no recibe camiones. Al guardar se crea uno nuevo. |
| Sumó el camión al depósito equivocado | Avise a Comercio Exterior antes de que Bodega lo reciba. Si hace falta, anule el pesaje (sección 3.11). |

## 3.8 · Duplicar una entrada
<!-- video: 5.8 -->

**Para qué sirve.** Para registrar un camión que trae mercancía de dos documentos. Cada documento lleva su propia entrada, pero el camión se cobra una sola vez.

**Antes de empezar.** Guarde la entrada del primer documento.

**Pasos**

1. Abra la primera entrada. Si ya está en el cobro, presione «Editar registro».
2. Presione «Duplicar entrada».

![Botón «Duplicar entrada», disponible después de guardar](img/5.8-boton.jpg)

En la cola:

1. Busque la fila marcada con una «D», que dice «Duplicada pendiente», y presione «Atender».
2. El camión y el conductor ya vienen copiados. Escriba el segundo documento, su mercancía y sus pesos, y presione «Guardar».
3. Elija a quién se le cobra y presione «Cobrar». El valor es de $ 0.

![Entrada duplicada en la cola](img/5.8-cola.jpg)

**Qué debe ver.** El paso «Tiquete» de la segunda entrada. Termine también el cobro de la primera: es la que lleva el valor.

![Cobro en cero de la entrada duplicada](img/5.8-cobro-cero.jpg){ancho=78}

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| «Duplicar entrada» está deshabilitado | Falta guardar la primera entrada. |
| La creó por error | Ábrala y presione «Descartar duplicada». |
| Salió sin guardar | La copia sigue en la cola, sin lo que había escrito. Ábrala y llénela de nuevo. |

## 3.9 · Salida de mercancía
<!-- video: 5.9 -->

**Para qué sirve.** Para pesar un camión que retira mercancía: vacío al llegar y cargado al salir.

**Antes de empezar.** Confirme que Comercio Exterior ya preparó la salida. El camión debe estar vacío.

**Pasos, al llegar**

1. En la cola, presione «Atender» y elija «Salida». Busque al conductor.
2. Revise la salida de la placa: el depósito, la mercancía y la guía. Si hay más de una, marque la que corresponde.
3. En «P. Indicador (kg)», escriba el peso del camión vacío y presione «Guardar».
4. Cobre el pesaje (sección 3.4) y presione «Finalizar». El camión sigue a Bodega para el cargue.

![Salida preparada por Comercio Exterior para la placa](img/5.9-registro.jpg)

**Pasos, al salir**

1. En «Por repesar», presione «Continuar» y escriba el peso del camión cargado.
2. Revise el peso de la mercancía y presione «Registrar repesaje».

![Repesaje de una salida, con el peso de la mercancía](img/5.9-repesaje.jpg)

**Qué debe ver.** El aviso «El ciclo quedó completo.» Imprima el tiquete si lo necesita y presione «Finalizar». Vigilancia ya puede registrar la salida.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| Dice que «Se creará una salida en Borrador» | Comercio Exterior no ha preparado la salida de esa placa. Puede guardar y pesar; ellos la completan después. |
| No deja cerrar el pesaje: la salida es de importación y no tiene guía de salida vigente | Avise a Comercio Exterior. Debe confirmar la salida; después registre el repesaje. |
| La salida que aparece no es la correcta | No guarde. Avise a Comercio Exterior. |

## 3.10 · Historiales: consultar y corregir
<!-- video: 5.10 -->

**Para qué sirve.** Para encontrar un pesaje anterior, imprimirlo otra vez o corregir un dato.

**Antes de empezar.** Si va a corregir, tenga a la mano el dato correcto.

**Pasos, para consultar**

1. Abra `Báscula › Entradas`, `Báscula › Salidas` o `Báscula › Solo báscula`. En Entradas, elija la pestaña de la modalidad.
2. Busque por fecha, placa, conductor, documento o tiquete.
3. Presione la flecha de la fila para ver el depósito, el cobro, la mercancía y los pesos. Con «Exportar» lleva la lista a Excel.

![Detalle de una entrada en el historial](img/5.10-detalle.jpg){ancho=62}

En «Acciones» están las opciones de cada pesaje. Aparecen solo las que se pueden usar en ese momento.

![Opciones del botón «Acciones»](img/5.10-acciones.jpg)

**Pasos, para corregir un peso**

1. En «Acciones», elija «Ver en pantalla completa» y baje hasta «Correcciones».
2. Presione «Modificar pesaje» y escriba el peso correcto (1).
3. Revise la diferencia y presione «Confirmar Modificación» (2).

![Ventana para modificar un pesaje](img/5.10-modificar.jpg){ancho=38}

**Para corregir otros datos,** elija «Editar» en «Acciones»:

- En una entrada se abre el registro, con todos sus datos.
- En una salida o un solo pesaje se abre una ventana con la placa, el conductor, la fecha y los pesos. Cambie el dato (1) y presione «Guardar corrección» (2).

![Corrección de un solo pesaje](img/5.10-corregir.jpg){ancho=42}

**Qué debe ver.** El dato corregido en el historial. El sistema guarda quién hizo el cambio y cuándo.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| No aparece «Editar» en una entrada | Comercio Exterior ya confirmó el depósito. Pídale a esa área el cambio. |
| Sale «Motivo de la corrección (opcional)» | Pasa si el pesaje ya terminó y cambió la placa o la fecha. Puede dejarlo vacío: el sistema anota qué dato cambió. |
| No aparece «Acciones» | El pesaje está anulado y ya no se puede cambiar. |
| Dice que la tara no puede ser mayor que el peso bruto | Revise el peso nuevo: el camión vacío pesa menos que cargado. |

## 3.11 · Anular un pesaje
<!-- video: 5.11 -->

**Para qué sirve.** Para dejar sin efecto un pesaje que se registró por error. Si solo hay un dato mal, corríjalo (sección 3.10).

**Antes de empezar.** Avise a Comercio Exterior y a Bodega si el camión ya tiene un depósito o una recepción. **Una anulación no se puede deshacer.**

**Pasos**

1. En el historial, busque el pesaje, presione «Acciones» y elija «Anular».
2. Lea todo lo que se anula con el pesaje. Escriba el motivo, con diez letras o más (1).
3. Presione «Anular pesaje» (2).

![Lo que se anula con el pesaje, y el motivo](img/5.11-motivo.jpg){ancho=48}

**Qué se anula con el pesaje**

| Qué | Qué pasa |
| --- | --- |
| El camión | Sale del depósito. |
| El depósito | Se anula si era su único camión. |
| La recepción de Bodega | Se anula y se liberan las ubicaciones. |
| Las facturas del pesaje | Se anulan con su pago. Las que ya tienen número de SIIGO o hacen parte de una consolidada quedan para que Facturación las revise. |
| Una salida de mercancía | No se anula: queda sin pesaje y se puede volver a pesar. |

**Qué debe ver.** La ventana «Pesaje anulado», con el resultado. En el historial, la fila queda en rojo y, en su detalle, quién lo anuló y por qué.

![Pesaje anulado en el historial](img/5.11-anulado.jpg)

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| Sale un aviso rojo que empieza por «No se puede anular el pesaje» | La mercancía ya está en una salida o tiene levantes. El aviso dice cuál: Comercio Exterior debe resolverlo primero. |
| «Anular pesaje» está deshabilitado | Falta el motivo, o es muy corto. |
| Anuló el pesaje equivocado | No se puede deshacer. Si el camión sigue en planta, vuelve a la cola como «Sin iniciar»: atiéndalo de nuevo. |

## 3.12 · Reporte de báscula
<!-- video: 5.12 -->

**Para qué sirve.** Para saber cuántos pesajes hubo en un período, su peso neto y el valor de los cobros.

**Antes de empezar.** Defina las fechas. Cada consulta admite hasta 31 días.

**Pasos**

1. Abra `Reportes › Reporte de báscula` y elija las fechas en «Desde» y «Hasta».
2. Si lo necesita, filtre por modalidad, cliente, placa o número de documento.
3. Presione «Consultar».
4. Para guardarlo o imprimirlo, presione «Descargar PDF» o «Exportar Excel». Los dos respetan los filtros.

![Reporte de báscula con sus filtros, totales y detalle](img/5.12-reporte.jpg)

**Qué debe ver.** Los totales arriba y, debajo, «Detalle de Operaciones», con una fila por cada pesaje. Los anulados salen en rojo: cuentan en «Total Operaciones», pero no suman ni peso ni valor.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| «Descargar PDF» y «Exportar Excel» están deshabilitados | No hay pesajes con esos filtros. Presione «Limpiar» o cambie las fechas. |
| No acepta las fechas | Revise que «Desde» no sea posterior a «Hasta» y que no pasen de 31 días. |
| El total no coincide con la caja | «Total Facturado» incluye lo pendiente por facturar, que todavía no se ha pagado. |
