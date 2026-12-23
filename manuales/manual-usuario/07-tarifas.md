# 7 · Tarifas y acuerdos

Aquí se registra lo pactado con cada cliente: cuánto se le cobra, cada cuánto se le factura y qué retenciones se le descuentan. El sistema usa estos datos para calcular todos los cobros. Los administran Facturación y Administración.

## 7.1 · Clientes y acuerdos
<!-- video: 2.1 -->

**Para qué sirve.** Para consultar las tarifas y las condiciones de un cliente, y saber cuál se le cobra.

**Antes de empezar.** Tenga el nombre o el NIT del cliente.

**Pasos**

1. Abra `Tarifas y acuerdos › Clientes y acuerdos`. Escriba el nombre o el NIT en el filtro de la columna «Cliente».
2. Presione la flecha al comienzo de la fila. Se abren las tarifas del cliente.
3. Para ver las condiciones, presione «Configurar».

![Los clientes y sus condiciones](img/2.1-lista.jpg)

![Las tarifas de un cliente](img/2.1-tarifas.jpg)

![Las condiciones del cliente](img/2.1-configuracion.jpg){ancho=80}

**Qué debe ver.** Cada tarifa dice a qué mercancía se aplica, cómo se cobra y desde cuándo rige. Al abrir la fila se ven las vigentes y las programadas; para ver las anteriores, agregue «Terminada» en el filtro «Vigencia».

| Estado | Qué significa |
| --- | --- |
| «Vigente» | Es la que se cobra hoy. |
| «Programada» | Empieza en una fecha futura. |
| «Terminada» | Ya no se usa. Se conserva como historia. |

**Cómo elige el sistema la tarifa**

| Orden | Dónde busca |
| --- | --- |
| 1 | Las tarifas del cliente que estaban vigentes el día en que empezó el período. |
| 2 | Si el cliente no tiene una que aplique, las tarifas generales del servicio (sección 7.7). |
| 3 | Si tampoco hay, el precio base del servicio. |

Si un cliente tiene varias tarifas que podrían aplicar, se usa la más precisa. Primero cuenta el tipo de mercancía: la tarifa de ese tipo va antes que la de «Todos». Después cuenta la modalidad: la de importación, por ejemplo, va antes que la de «Todas».

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| El cliente no aparece | Agréguelo (sección 7.2). |
| En la columna «Configuración» dice «Sin configuración» | El cliente no tiene condiciones propias y se usan las generales. Presione «Configurar» y regístrelas. |
| Se le cobró con una tarifa que no era | Revise el tipo de mercancía y la modalidad del depósito, y compárelos con los de la tarifa. |

## 7.2 · Agregar un cliente
<!-- video: 2.2 -->

**Para qué sirve.** Para dejar listo un cliente nuevo antes de facturarle.

**Antes de empezar.** Tenga las condiciones pactadas: cada cuánto se factura, los días para pagar, el límite de crédito si lo hay y las retenciones.

**Pasos**

1. En `Tarifas y acuerdos › Clientes y acuerdos`, presione «Agregar cliente».
2. Busque el cliente por nombre o NIT (1). Si no existe, presione el botón «Nuevo tercero», al lado del campo, y regístrelo.
3. Presione «Continuar» (2).
4. Elija el ciclo de facturación. Escriba el plazo de pago y, si lo hay, el límite de crédito.
5. Si la factura va a nombre de otra empresa, elíjala en «Facturar a (general)». Presione «Siguiente».
6. Agregue los importadores o exportadores con los que trabaja y sus retenciones. Guarde cada fila antes de seguir.
7. Presione «Crear cliente».

![Primer paso: buscar el cliente](img/2.2-cliente.jpg){ancho=80}

![Segundo paso: las condiciones](img/2.2-condiciones.jpg){ancho=80}

![Tercer paso: importadores y retenciones](img/2.2-importadores.jpg){ancho=80}

| Dato | Para qué se usa |
| --- | --- |
| Ciclo de facturación | Cuántos días dura cada período de almacenamiento. |
| Plazo de pago | Con él se calcula la fecha de vencimiento. Cero días es de contado. |
| Límite de crédito | Si lo que debe el cliente lo supera, se bloquean sus salidas (sección 6.13). Vacío: sin límite. |
| Facturar a | A nombre de quién sale la factura. Vacío: el mismo cliente. |
| Retenciones | Se proponen en cada factura. Se aplican a quien la pague. |

**Qué debe ver.** El aviso «Cliente agregado.» y el cliente en la tabla.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| «Este cliente ya está en la tabla.» | No lo agregue otra vez. Presione «Ver en la tabla» y use «Configurar». |
| No tiene los datos del tercer paso | Presione «Omitir y crear». Los puede agregar después con «Configurar». |
| No deja terminar y pide guardar la fila | Hay un importador o una retención sin guardar. Guarde o cancele esa fila. |

## 7.3 · Agregar una tarifa
<!-- video: 2.3 -->

**Para qué sirve.** Para registrar un precio pactado con un cliente.

**Antes de empezar.** Tenga claro cómo se cobra: un valor fijo, un porcentaje, por peso o por unidad. La sección 7.4 ayuda a escoger la fórmula.

**Pasos**

1. En `Tarifas y acuerdos › Clientes y acuerdos`, abra la fila del cliente y presione «Agregar tarifa».
2. Elija el servicio y la fecha en «Vigente desde».
3. Si la tarifa es solo para un tipo de mercancía, para perecederos o para una modalidad, elíjalo. Si no, deje «Todos» y «Todas».
4. Elija la fórmula y llene sus valores. También puede empezar desde un modelo, en «Partir de un modelo».
5. Encienda «Papelería» si se cobra en el primer período. Encienda «IVA incluido» si los valores que escribió ya lo traen.
6. Escriba un ejemplo en el «Simulador» y compare el resultado con lo pactado.
7. Presione «Guardar tarifa».

![A qué se aplica la tarifa](img/2.3-alcance.jpg)

![La fórmula, sus valores y el simulador](img/2.3-formulario.jpg)

**Qué debe ver.** El aviso «Tarifa agregada.» y la tarifa en la fila del cliente.

> **Desde cuándo rige.** Cada período se cobra con la tarifa vigente el día en que empezó. Si el cliente tiene un período abierto sin facturar, el sistema propone esa fecha en «Vigente desde», para que la tarifa nueva también lo cubra. Lo que ya está facturado no cambia.

**Para corregir o quitar una tarifa,** use el lápiz o la papelera de su fila. Una tarifa vigente que se retira termina hoy y queda en la historia. Una programada se borra.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| El simulador no muestra resultado | Falta un valor de la fórmula o del ejemplo. Los obligatorios llevan asterisco. |
| El resultado no es el que esperaba | Revise si el mínimo ya incluye el IVA y si «IVA incluido» está como lo pactó. |
| La tarifa no se aplicó a un período | Empezó después de que el período se abrió. Revise la fecha de «Vigente desde». |

## 7.4 · Las fórmulas
<!-- video: 2.4 -->

**Para qué sirve.** Para escoger la forma de cobrar que corresponde a cada acuerdo.

**Antes de empezar.** Las fórmulas también están explicadas en el sistema. No hace falta memorizarlas.

**Pasos**

1. En `Tarifas y acuerdos › Clientes y acuerdos`, presione «Guía de fórmulas». El mismo botón está al agregar una tarifa.
2. Abra la fórmula que le interesa. Lea cómo cobra, qué es cada valor y el ejemplo.

![La guía de fórmulas](img/2.4-guia.jpg){ancho=80}

![Una fórmula abierta](img/2.4-formula.jpg){ancho=80}

**Qué debe ver.** Cada fórmula con su cálculo, sus valores y un ejemplo.

**Las doce fórmulas.** Los valores de los ejemplos son inventados y van sin IVA.

| Fórmula | Cuándo usarla | Ejemplo |
| --- | --- | --- |
| Fijo | Se cobra lo mismo siempre. | Tarifa de $ 90.000: se cobran $ 90.000. |
| Por unidad de carga | Un valor por cada contenedor o tanquero. | $ 250.000 por contenedor, con 2 contenedores: $ 500.000. |
| Por cantidad (embalaje) | Un valor por cada caja o bulto. | $ 1.500 por caja, con 120 cajas: $ 180.000. |
| Por vehículo | Un valor por cada camión. | $ 35.000 por vehículo, con 3 vehículos: $ 105.000. |
| Porcentaje del valor de la mercancía (lote completo) | Un porcentaje de todo lo que ingresó, aunque ya haya salido una parte. | 0,3 % de $ 20.000.000 da $ 60.000. Con un mínimo de $ 150.000, se cobran $ 150.000. |
| Porcentaje del valor de la mercancía (prorrateado por saldo) | Un porcentaje de lo que todavía está en la bodega. | Un lote de $ 50.000.000 con 400 de 1.000 unidades en bodega vale $ 20.000.000. El 0,4 % son $ 80.000. |
| Según el valor | Una tarifa hasta un límite, y un porcentaje si lo pasa. | Límite de $ 30.000.000: con $ 25.000.000 se cobran $ 90.000 fijos; con $ 50.000.000, el 0,2 %, que son $ 100.000. |
| Por tonelada o kilo con mínimo | Por peso, con un valor mínimo. | $ 8.000 por tonelada, con 13 toneladas: $ 104.000. |
| Por umbral de peso (perecederos) | Un mínimo si pesa poco, y tanto por kilo si pesa más. | Desde 1.000 kg, a $ 60 el kilo: 2.500 kg son $ 150.000. Con 800 kg se cobra el mínimo de $ 70.000. |
| Por tramos | Dos tarifas, según el peso o el número de vehículos. | Hasta 10 toneladas, a $ 9.000; después, a $ 7.000. Con 15 toneladas, todo a la segunda tarifa: $ 105.000. |
| Descargada o en PATIO-V | Una parte se descarga y otra se queda en el camión. | Lo descargado vale $ 40.000.000: el 0,3 % son $ 120.000. Más un camión en PATIO-V, a $ 40.000: $ 160.000. |
| Por tipo de vehículo (montacargas) | Solo para el montacargas. | La tractomula paga $ 120.000. |

> **Las toneladas se cobran enteras.** 12.500 kg se cobran como 13 toneladas, y 15.200 kg como 15.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| Ninguna fórmula calza con lo pactado | Pruebe con «Por tramos» o «Según el valor», que combinan dos reglas. Si tampoco sirven, avise a Administración. |
| No sabe si el porcentaje va sobre el lote o sobre el saldo | Pregunte si el cliente paga menos cuando saca mercancía. Si paga menos, es prorrateado por saldo. |

## 7.5 · Modelos de tarifa
<!-- video: 2.5 -->

**Para qué sirve.** Para guardar una forma de cobrar con un nombre y usarla con varios clientes.

**Antes de empezar.** Crear o cambiar un modelo no le cobra a nadie. Solo cuenta cuando se aplica a un cliente.

**Pasos para crear un modelo**

1. Abra `Tarifas y acuerdos › Modelos de tarifa` y presione «Nuevo modelo».
2. Escriba un nombre que se reconozca. Elija el servicio y la fórmula, y llene sus valores.
3. Presione «Guardar modelo».

![Un modelo nuevo](img/2.5-nuevo.jpg)

**Pasos para aplicarlo a varios clientes**

1. En la fila del modelo, elija «Aplicar a varios clientes».
2. Revise la fecha en «Vigente desde» y presione «Continuar».
3. Marque los clientes y presione «Continuar».
4. Revise la columna «Qué pasa». Quite la marca de los que no quiera cambiar.
5. Presione el botón «Aplicar».

![Los clientes marcados](img/2.5-clientes.jpg)

![La vista previa, antes de aplicar](img/2.5-previa.jpg)

**Qué debe ver.** El aviso con el número de clientes. En el modelo, con «Ver», aparece la lista «Clientes que lo usan».

![El modelo y sus clientes](img/2.5-detalle.jpg){ancho=55}

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| Cambió el modelo y los clientes siguen igual | Al guardar, el sistema pregunta si también actualiza sus tarifas. Si respondió «Ahora no», use «Aplicar a varios clientes». |
| La tarifa del cliente dice que viene de un modelo, pero tiene otros valores | Se cambió después a mano, o el modelo cambió y no se aplicó. |
| Elimina un modelo que tiene clientes | Las tarifas de esos clientes no cambian. Solo dejan de estar unidas al modelo. |

## 7.6 · Reajuste anual
<!-- video: 2.6 -->

**Para qué sirve.** Para subir las tarifas de uno o de varios clientes desde una fecha.

**Antes de empezar.** Tenga el porcentaje aprobado. El reajuste sube los valores en pesos: tarifas y mínimos. Los porcentajes sobre el valor de la mercancía no cambian.

**Pasos para un cliente**

1. En `Tarifas y acuerdos › Clientes y acuerdos`, abra la fila del cliente y presione «Reajuste anual».
2. Escriba el porcentaje. Revise la fecha en «Rige desde» y, si quiere, elija el redondeo.
3. Revise el valor nuevo de cada tarifa. Puede corregirlo a mano o quitar la marca de la que no va a subir.
4. Presione «Programar».

![El reajuste de un cliente](img/2.6-cliente.jpg)

**Pasos para varios clientes**

1. Presione «Reajuste anual» arriba de la tabla.
2. Marque los clientes y presione «Continuar».
3. Escriba el porcentaje, revise los valores y presione «Continuar».
4. Revise el resumen y presione «Programar».

![El reajuste de varios clientes](img/2.6-varios.jpg)

**Qué debe ver.** Las tarifas nuevas quedan como «Programada». Las de hoy siguen vigentes hasta el día anterior.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| Una tarifa no se puede marcar | Ya tiene otra programada desde esa fecha o después. Retire la programada si quiere rehacer el reajuste. |
| Se equivocó en el porcentaje | Mientras no llegue la fecha, retire las tarifas programadas de cada cliente y haga el reajuste otra vez. |
| También debe subir los precios generales | El reajuste solo cambia tarifas de clientes. Los generales se cambian en la sección 7.7. |

## 7.7 · Tarifas de servicios
<!-- video: 2.7 -->

**Para qué sirve.** Para cambiar los precios generales: los que se cobran cuando el cliente no tiene una tarifa propia.

**Antes de empezar.** Un cambio aquí afecta a todos los clientes que no tienen tarifa propia. Los precios base se escriben sin IVA.

**Pasos para cambiar un precio**

1. Abra `Tarifas y acuerdos › Tarifas de servicios`.
2. En el servicio, presione «Ver tarifas» y luego «Nuevo precio».
3. Escriba el precio. En «Precio + IVA» aparece el total.
4. Revise «Vigente desde» y presione «Guardar precio».

![Los servicios y sus precios](img/2.7-lista.jpg)

![Un precio nuevo](img/2.7-precio.jpg){ancho=80}

**Otros servicios**

| Servicio | Qué se cambia |
| --- | --- |
| Montacargas | Una tarifa por cada tipo de vehículo. Presione «Editar» en la que cambió. |
| Almacenamiento | «Tarifas por fórmula», como las de un cliente, y «Mínimos por modalidad». |
| Cualquiera | El porcentaje de IVA, con «Editar IVA». |

![Las tarifas del montacargas](img/2.7-montacargas.jpg){ancho=42}

![El almacenamiento general](img/2.7-almacenamiento.jpg){ancho=42}

**Qué debe ver.** El precio nuevo como vigente, o programado si empieza después. El anterior queda en la lista, cerrado.

![La historia de precios](img/2.7-historial.jpg){ancho=80}

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| Aparece un aviso de «Pendiente de precio» | El servicio no tiene precio vigente. Agregue uno. |
| Escribió mal un precio que ya rige | Agregue un precio nuevo con el valor correcto. |
| Escribió mal un precio programado | Edítelo o elimínelo antes de que empiece. |

## 7.8 · Importar tarifas desde Excel
<!-- video: 2.8 -->

**Para qué sirve.** Para cargar o actualizar muchos clientes y tarifas de una vez.

**Antes de empezar.** Los clientes y los importadores deben existir en Terceros. La plantilla los identifica por el NIT.

**Pasos**

1. En `Tarifas y acuerdos › Clientes y acuerdos`, presione «Descargar plantilla».
2. Llene solo las hojas que necesite. No cambie los títulos de las columnas ni los nombres de las hojas.
3. Presione «Importar plantilla» y elija el archivo.
4. Presione «Vista previa» (1). Todavía no se guarda nada.
5. Revise las filas. Las que dicen «Error» explican qué corregir.
6. Presione «Confirmar importación».

![Elegir el archivo](img/2.8-cargar.jpg)

![La vista previa](img/2.8-previa.jpg)

| Hoja | Qué lleva |
| --- | --- |
| Clientes | Ciclo, días de pago, límite de crédito y a quién se factura |
| Importadores | Con qué importadores trabaja cada cliente |
| Facturar a | Cuándo la factura de un importador va a nombre de otra empresa |
| Retenciones | Las retenciones de cada cliente |
| Modelos | Cada forma de cobrar, con un nombre |
| Tarifas | Qué modelo usa cada cliente, para qué mercancía y desde cuándo |
| Precios base | Báscula, guía de salida, papelería y montacargas |
| Tarifas base | Las tarifas generales de almacenamiento |

**Qué debe ver.** El resumen de lo aplicado, hoja por hoja.

![El resultado de la importación](img/2.8-aplicado.jpg)

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| Una fila sale con «Error» | Las demás se cargan. Corrija esa fila en el archivo e impórtelo de nuevo: las que ya se cargaron salen «Sin cambios». |
| Dice que la plantilla es de la versión anterior | Descargue la plantilla nueva y pase los datos. |
| El botón «Confirmar importación» está apagado | No hay nada nuevo para cargar. |
