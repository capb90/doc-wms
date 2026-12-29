# 4 · Bodega

Bodega recibe la mercancía que Báscula ya pesó, la ubica, la despacha y deja constancia de las novedades. También registra y cobra el montacargas.

## 4.1 · Recepción de mercancía
<!-- video: 6.1 -->

**Para qué sirve.** Para dejar registrado cuánta mercancía llegó de verdad, dónde quedó y en qué condiciones.

**Antes de empezar.** Báscula debe haber tomado el primer peso del camión. Descargue y cuente la mercancía antes de completar la recepción.

**Pasos**

1. Abra `Bodega › Recepción`. El camión que más tiempo lleva esperando queda de primero.
2. En la fila del camión, presione «Acciones» y elija «Completar recepción».
3. En «Cantidad recibida», escriba lo que contó (1). El campo viene lleno con lo declarado.
4. En «Ubicación en bodega», elija dónde quedó la mercancía (2). Si no existe, créela con el botón «+».
5. Revise el total y presione «Completar recepción» (3).

![Camiones que esperan recepción](img/6.1-cola.jpg)

![Recepción con diez sacos menos de lo declarado](img/6.1-cantidades.jpg){ancho=80}

**Datos opcionales**

| Dato | Cuándo se usa |
| --- | --- |
| «Queda en PATIO-V» | La mercancía se queda sobre el camión. No se pide ubicación. |
| «Firma del conductor» | Como respaldo, sobre todo si faltó mercancía. |
| «Fotos de la mercancía» | Para mostrar daños o faltantes. Hasta cinco, en JPG, PNG o WebP. |
| «Observación» | Para explicar lo que las cantidades no dicen. |
| «Cuadrilla de descargue» | Para saber quién descargó. |

![Firma, fotos y cuadrilla de la recepción](img/6.1-evidencias.jpg){ancho=50}

**Qué debe ver.** El aviso «Recepción completada», con la placa y el depósito. El camión sale de la lista. Si contó menos de lo declarado, Comercio Exterior recibe un aviso.

> **Si recibió menos.** El inventario conserva la cantidad declarada hasta que Comercio Exterior la corrija. Lo que falta aparece «por ubicar».

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| El camión no aparece | Báscula no le ha tomado el primer peso, o ya fue recibido. Búsquelo en el historial (sección 4.8). |
| «Supera lo declarado en…» | No se puede recibir más de lo declarado. Vuelva a contar y, si sobra mercancía, avise a Comercio Exterior para que corrija la entrada. |
| Abajo dice «Falta:» | El texto indica qué dato falta. Complételo y vuelva a presionar el botón. |
| El tiempo está en amarillo o en rojo | La recepción está demorada. Atienda primero ese camión. |

## 4.2 · Recibir unidades de carga
<!-- video: 6.2 -->

**Para qué sirve.** Para recibir mercancía que llega en contenedores, tanqueros o remolques, sin contar producto por producto.

**Antes de empezar.** Comercio Exterior debe haber registrado las unidades en la entrada del camión. Tenga a la vista el número de cada una.

**Pasos**

1. En `Bodega › Recepción`, presione «Acciones» en el camión y elija «Completar recepción».
2. Compare el número de cada tarjeta con el de la unidad. Si coincide, active «Recibida completa» (1).
3. Repita con las demás. Abajo se indica cuántas faltan.
4. Presione «Completar recepción» (2).

![Un contenedor confirmado y otro por confirmar](img/6.2-unidades.jpg){ancho=80}

**Qué debe ver.** El aviso «Recepción completada». La mercancía queda «por ubicar»: dígale al sistema dónde está desde el inventario (sección 4.6).

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| Pide cantidades en lugar de unidades | Comercio Exterior no ha registrado las unidades en la entrada. Pídale que lo haga antes de recibir. |
| Un número no coincide | No complete la recepción. Avise a Comercio Exterior para que lo corrija. |
| «Falta: 1 unidad por confirmar» | Hay que confirmarlas todas. Si una no llegó, avise a Comercio Exterior. |

## 4.3 · Recepción directa
<!-- video: 6.3 -->

**Para qué sirve.** Para recibir mercancía de inspección en un camión que no pasa por báscula. Es una excepción.

**Antes de empezar.** Vigilancia debe haber registrado el ingreso con el motivo «Solo bodega».

**Pasos**

1. En `Bodega › Recepción`, presione «Nueva recepción directa».
2. Busque la placa y presione «Recibir» (1).
3. Elija la empresa de transporte y el conductor. Los dos son obligatorios.
4. En «Descripción de la inspección», escriba qué se va a inspeccionar, con diez letras o más. El documento es opcional.
5. Si trae mercancía, presione «Agregar producto», elija el producto y escriba la cantidad declarada.
6. Escriba la «Cantidad descargada» y elija la ubicación. El botón «Copiar» trae la cantidad declarada.
7. Presione «Guardar», arriba a la derecha.

![Camiones que se pueden recibir sin pesaje](img/6.3-elegir.jpg){ancho=72}

![Camión y conductor de la recepción directa](img/6.3-camion.jpg){ancho=72}

![Cantidad descargada y ubicación](img/6.3-fisica.jpg){ancho=72}

**Qué debe ver.** El aviso «Recepción directa registrada», con el número del depósito. El depósito queda en Borrador para que Comercio Exterior lo complete.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| El camión no aparece en la lista | Su motivo de ingreso requiere pesaje, ya salió o ya fue recibido. Revíselo con Vigilancia. |
| «Indique la descripción de la inspección (10 a 500 caracteres).» | Escriba una descripción más completa. |
| «Indique el tipo y el número del documento, o ninguno.» | Complete los dos datos del documento o deje los dos vacíos. |

## 4.4 · Montacargas
<!-- video: 6.4 -->

**Para qué sirve.** Para registrar las horas de uso del montacargas y cobrar el servicio.

**Antes de empezar.** El camión debe estar en planta y tener su primer peso. Anote el horómetro del montacargas antes de empezar.

**Pasos para iniciar el uso**

1. Abra `Bodega › Montacargas` y presione «Registrar uso». También puede hacerlo desde Recepción, con «Acciones» y «Montacargas».
2. Escriba la placa (1), presione «Buscar» y revise el depósito.
3. Escriba el «Horómetro inicial (horas)» (2) y revise el tipo de vehículo.
4. Presione «Iniciar uso» (3).

![Inicio de un uso de montacargas](img/6.4-iniciar.jpg){ancho=62}

**Pasos para finalizar y cobrar**

1. En la pestaña «En curso», presione «Acciones» y elija «Finalizar».
2. Escriba el «Horómetro final». El sistema calcula las horas.
3. Revise el «Valor del servicio (sin IVA)» (1). Viene con la tarifa del tipo de vehículo.
4. Si el cliente necesita factura, active «Requiere factura».
5. Elija a quién se le cobra (2) y presione «Finalizar y cobrar» (3).

![Cobro del montacargas con factura](img/6.4-cobro.jpg)

**Con factura o sin factura**

| «Requiere factura» | Qué pasa |
| --- | --- |
| Activado | Se suma el IVA y el cobro queda pendiente para Facturación. |
| Desactivado | No lleva IVA y se paga de inmediato, en efectivo o por transferencia. |

**Qué debe ver.** El aviso «Montacargas finalizado», con las horas. El uso pasa a la pestaña «Finalizados».

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| La placa «no está en planta con una entrada pesada o recibida» | Revise la placa. Si está bien, el camión todavía no se ha pesado. |
| «Este depósito ya tiene un uso de montacargas en curso.» | Finalice el uso anterior antes de iniciar otro. |
| No acepta el horómetro final | Debe ser mayor que el inicial. |
| El valor del servicio está vacío | Falta la tarifa de ese tipo de vehículo. Avise a Facturación o escriba el valor acordado. |

## 4.5 · Ejecutar una salida
<!-- video: 6.5 -->

**Para qué sirve.** Para cargar un camión según su guía y dejar registrado lo que salió de la bodega.

**Antes de empezar.** Comercio Exterior debe haber confirmado la salida y emitido la guía. Las salidas de inspección no llevan guía.

**Las dos formas de despachar**

| Acción | Cuándo aparece |
| --- | --- |
| «Ejecutar salida» | La mercancía sale de la bodega y se carga en el camión. Después, Báscula lo pesa. |
| «Registrar salida de patio» | La mercancía nunca se bajó del camión con el que entró. No vuelve a pasar por báscula. |

![Órdenes de salida pendientes](img/6.5-ordenes.jpg)

**Pasos para ejecutar una salida**

1. Abra `Bodega › Órdenes de salida`, busque la placa y presione «Ejecutar salida».
2. Revise que la guía esté verificada (1). Con «Descargar» la puede comparar con la del conductor.
3. En «Cantidad cargada», escriba lo que subió al camión (2). Si es lo mismo de la guía, presione «Todo».
4. Si lo necesita, agregue la firma, las fotos, una observación o la «Cuadrilla que cargó».
5. Presione «Despachar» (3).

![Despacho de una salida por número de depósito](img/6.5-despacho.jpg){ancho=88}

**Pasos para registrar una salida de patio**

1. En la fila, presione «Registrar salida de patio».
2. Revise la placa, la guía y el tiquete (1).
3. Presione «Registrar salida de patio» (2). La fecha y la hora se toman solas.

![Salida de patio con su guía vigente](img/6.5-patio.jpg){ancho=62}

**Qué debe ver.** El aviso de que la salida quedó ejecutada o completada. La orden sale de la lista y la mercancía deja de ocupar su ubicación.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| La salida no aparece | Comercio Exterior no la ha confirmado. |
| «Sin guía de salida vigente.» | Comercio Exterior debe emitir la guía. No cargue el camión sin ella. |
| No deja cargar más de lo que dice la guía | Cargue solo esa cantidad. Si debe salir más, Comercio Exterior corrige la guía con «Editar guía» (sección 5.10) y usted ve la cantidad nueva. |
| Cargó menos de lo que dice la guía | Escriba lo que cargó de verdad. Comercio Exterior recibe un aviso y corrige la guía. |
| Comercio Exterior bajó una cantidad de una guía que usted ya cargó | La mercancía que volvió queda «Por ubicar». Baje la carga y asígnele su ubicación (sección 4.6). |
| Dice que las unidades «no tienen ubicación en bodega» | Es un aviso: puede despachar. Revise que esté sacando la mercancía correcta. |

## 4.6 · Inventario y ubicaciones
<!-- video: 6.6 -->

**Para qué sirve.** Para saber qué mercancía hay, dónde está y mantener las ubicaciones al día.

**Antes de empezar.** La mercancía debe estar recibida. Para ubicarla, tenga claro en qué posición física quedó.

**Pasos para consultar**

1. Abra `Reportes › Inventario`. La mercancía sale agrupada por depósito.
2. Filtre en cada columna: depósito, producto, estado, levantes, saldo o ubicación. Al entrar sale todo, también lo que ya no tiene saldo; elija «Con saldo» en la columna Saldo para ver solo lo que queda.
3. Presione la flecha de una fila para ver las cantidades, dónde está, los levantes y los últimos movimientos.

![Inventario agrupado por depósito](img/6.6-inventario.jpg)

![Detalle de un producto del inventario](img/6.6-detalle.jpg)

**Pasos para ubicar mercancía**

1. En la columna Ubicación, marque «Por ubicar» para ver solo la mercancía sin sitio. En el celular, «Por ubicar» está arriba.
2. En la fila, presione «Acciones» y elija «Ubicaciones».
3. Presione «Ubicar», elija la ubicación (1) y escriba la cantidad (2).
4. Presione «Ubicar» de nuevo (3).

![Ubicar mercancía pendiente](img/6.6-ubicar.jpg){ancho=80}

**Mover y liberar**

| Acción | Qué hace |
| --- | --- |
| «Mover» | Pasa la mercancía, toda o una parte, a otra ubicación. |
| «Liberar» | La saca de la ubicación. Vuelve a quedar «por ubicar». |

Las dos están en «Acciones», al lado de cada ubicación. Ninguna cambia la cantidad del inventario.

**Para ver qué hay en cada sitio.** Presione «Ubicaciones», arriba a la derecha, y después el ojo («Ver contenido»).

![Ubicaciones con su capacidad](img/6.6-ubicaciones.jpg){ancho=62}

**Qué debe ver.** El aviso «Mercancía ubicada», «Mercancía movida» o «Posición liberada», y las cantidades de la ventana actualizadas.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| No encuentra un depósito | Presione «Limpiar filtros» y revise también el botón «Filtros». |
| No acepta la cantidad | No puede pasar del máximo que se indica debajo del campo. |
| «La ubicación de destino debe ser distinta de la de origen.» | Elija otra ubicación. |
| La cantidad del inventario está mal | Bodega no la cambia. Avise a Comercio Exterior y registre una novedad (sección 4.7). |

> **Con la etiqueta.** «Escanear etiqueta» abre la cámara para leer el código QR del depósito y ver su ficha.

## 4.7 · Novedades de mercancía
<!-- video: 6.7 -->

**Para qué sirve.** Para dejar constancia de daños, faltantes, sobrantes o inspecciones, con un reporte que se puede entregar.

**Antes de empezar.** Cuente la mercancía afectada y tome las fotos, si las necesita.

**Pasos**

1. Abra `Bodega › Novedades` y presione «Nueva novedad».
2. Elija el depósito y el producto, y presione «Continuar».
3. Revise las fechas y elija el «Tipo de novedad» (1).
4. En «Descripción», cuente qué pasó (2).
5. Escriba la cantidad «Dañada» (3), «Faltante» o «Sobrante». El sistema calcula la «Buena».
6. Presione «Registrar novedad» (4).

![Novedad con quince sacos dañados](img/6.7-registrar.jpg)

**Qué debe ver.** El aviso «Novedad registrada» y la novedad en la lista. Comercio Exterior recibe un aviso.

**Después de registrarla,** en «Acciones» puede:

| Acción | Qué hace |
| --- | --- |
| «Editar» | Corrige los datos de la novedad. |
| «Imprimir» | Genera el reporte en PDF. |
| «Anular» | La deja sin efecto. Pide un motivo de diez letras o más, y el reporte queda con la marca «ANULADA». |

![Novedad anulada, con «Incluir anuladas» marcado](img/6.7-anulada.jpg)

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| «Cantidades sin cuadrar» | La buena, la dañada y la faltante no suman el total. Corríjalas o presione «Guardar» si es correcto así. |
| No encuentra una novedad anulada | Marque «Incluir anuladas». |
| Quiere adjuntar las fotos | La novedad no guarda archivos. En «Registro fotográfico», escriba la carpeta o los números de las fotos. |

> **La novedad no cambia el inventario.** Si hay que corregir una cantidad, lo hace Comercio Exterior.

## 4.8 · Historiales de Bodega
<!-- video: 6.8 -->

**Para qué sirve.** Para consultar lo que ya se recibió y lo que ya se despachó.

**Antes de empezar.** Tenga a la mano un dato para buscar: la placa, el depósito o la fecha.

**Pasos para las recepciones**

1. En el menú, abra «Entradas» y elija «Historial».
2. Filtre por fecha, placa, depósito, cliente, producto, tipo o estado.
3. Presione el ojo («Ver detalle») para ver quién recibió, la cuadrilla, las cantidades, la firma y las fotos.

![Recepciones: directa, anulada, completa y con diferencia](img/6.8-recepciones.jpg)

![Detalle de una recepción con diferencia](img/6.8-detalle.jpg){ancho=58}

**Pasos para las salidas**

1. En el menú, abra «Salidas» y elija «Historial».
2. Filtre por fecha, placa, depósito, guía, cuadrilla o estado.
3. Presione el ojo («Ver») para abrir los datos de la salida. Con «Exportar» la lista pasa a una hoja de cálculo.

![Historial de salidas](img/6.8-salidas.jpg)

**Qué debe ver.** Los registros que coinciden con los filtros. Estas señales ayudan a leerlos:

| Señal | Qué significa |
| --- | --- |
| Icono amarillo junto a la mercancía | Lo contado fue distinto de lo declarado. |
| Fila roja y «Anulada» | Báscula anuló el pesaje de ese camión. Pase el cursor sobre el estado para ver el motivo. |
| «Confirmada · falta pesaje» | Bodega ya cargó el camión y falta que Báscula lo pese. |
| «Completada» | La salida terminó. |

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| Una salida no aparece | Todavía no se ha despachado: búsquela en «Órdenes de salida». Las canceladas no salen aquí; las consulta Comercio Exterior. |
| Una recepción quedó mal | Desde Bodega no se corrige. Avise a Comercio Exterior o a Báscula, según lo que esté mal. |
