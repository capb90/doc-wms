# 2 · Vigilancia

Vigilancia registra la entrada y la salida de los vehículos. Con ese registro el camión aparece en Báscula o en Bodega, y todos saben qué hay en planta.

## 2.1 · Registrar el ingreso
<!-- video: 4.1 -->

**Para qué sirve.** Para dejar constancia de que un vehículo entró y enviarlo al área que lo atiende.

**Antes de empezar.** Tenga a la vista la placa y pregunte a qué viene el camión.

**Pasos**

1. Abra `Vigilancia › Ingreso`. En «Placa», escriba la placa. No importa si usa minúsculas o espacios: el sistema la corrige.
2. En «Motivo de ingreso», elija el motivo. Puede escribir unas letras para encontrarlo más rápido.
3. Si hace falta, escriba un dato útil en «Observaciones», como la carta porte o un sello roto. Este campo es opcional.
4. Presione «Registrar ingreso» o la tecla Enter.

> **Si anotó el ingreso en papel.** Arriba a la derecha está «Fecha y hora de ingreso». Mientras no la toque, es la hora actual. Para registrar un camión que llegó antes, escriba su hora real, por ejemplo 28/12/2026 10:53, y registre. Si se arrepiente, presione «Usar la hora actual». Después de cada registro, el campo vuelve solo a la hora actual.

![Hora de ingreso escrita a mano, con «Usar la hora actual»](img/4.1-hora.jpg){ancho=45}

![Formulario «Registrar ingreso» con los cuatro pasos señalados](img/4.1-formulario.jpg)

> **Tenga en cuenta.** El motivo decide el camino del camión. Los motivos de cargue, descargue y «Solo Bascula» lo envían a la cola de Báscula; «Solo bodega» y «Otro» no pasan por Báscula.

**Qué debe ver.** Un aviso verde con la placa y la hora del ingreso (1). El vehículo se suma en «En planta ahora» (2) y aparece en «Movimientos de hoy». La hora es la actual o la que usted escribió.

![Aviso del ingreso registrado y total de vehículos en planta](img/4.1-registrado.jpg)

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| Dice que el vehículo ya está en planta y «No se puede abrir otro ingreso.» | Falta registrar su salida anterior. Presione «Registrar su salida» y luego registre el ingreso nuevo. |
| «Registrar ingreso» está deshabilitado | Falta la placa (mínimo tres caracteres) o el motivo. |
| No acepta la hora que escribió | No puede ser futura ni anterior a la última salida de ese mismo camión. Revise la fecha y la hora. |
| Se equivocó de placa, de motivo o de hora y ya registró | En `Vigilancia › Historial`, busque el ingreso y presione el lápiz («Corregir»). Vea la sección 2.3. |
| Quiere empezar de nuevo | Presione «Limpiar» o la tecla Esc. |

![Aviso cuando el vehículo ya tiene un ingreso abierto](img/4.1-ingreso-abierto.jpg)

## 2.2 · Registrar la salida
<!-- video: 4.2 -->

**Para qué sirve.** Para dejar constancia de que el camión se fue. Mientras no se registre, el vehículo sigue «en planta» y no puede volver a ingresar.

**Antes de empezar.** Confirme la placa del camión que está en la puerta.

**Pasos**

1. Abra `Vigilancia › Salida`. Escriba la placa en el filtro de la columna «Placa».
2. Presione «Registrar salida». La fila se resalta. Revise la placa y presione «Confirmar salida».

![Camión encontrado por su placa y botón para confirmar la salida](img/4.2-confirmar.jpg)

También puede hacerlo con el teclado: escriba la placa, presione Enter para pedir la salida y Enter otra vez para confirmarla. La tecla Esc cancela.

**Qué debe ver.** Un aviso verde con la hora de salida y el tiempo que el camión estuvo en planta. El vehículo ya no aparece en la lista.

![Aviso de la salida registrada y camiones que siguen en planta](img/4.2-registrada.jpg)

> **Tiempo en planta.** La columna «En planta» muestra cuánto lleva cada camión. Si el tiempo sale en color, el camión pasó el límite de días que definió Administración. El rojo es el más demorado.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| «Error al registrar salida»: el camión tiene un pesaje de báscula sin terminar | El aviso dice qué falta: por pesar, por cobrar o por repesar. Avise a Báscula para que lo termine o lo anule; después registre la salida. |
| «Error al registrar salida»: la salida es de importación y no tiene guía de salida vigente | Avise a Comercio Exterior. Deben confirmar la salida para que tenga su guía. |
| La placa «no tiene un ingreso abierto» | Revise que esté bien escrita. Si el camión apenas llega, registre su ingreso (sección 2.1). |
| Presionó «Registrar salida» en el camión equivocado | Presione «Cancelar». Nada queda registrado hasta que confirme. |

![Aviso cuando el camión tiene un pesaje sin terminar](img/4.2-bloqueada.jpg){ancho=50}

## 2.3 · Consultar el historial y corregir un ingreso
<!-- video: 4.3 -->

**Para qué sirve.** Para saber qué camiones entraron y salieron, en qué área está cada uno y corregir un ingreso mal registrado.

**Antes de empezar.** Si va a corregir, tenga a la mano el dato correcto y la razón del cambio.

**Los estados del camión**

| Estado | Qué significa |
| --- | --- |
| «En patio» | Entró y todavía no lo ha atendido ninguna área. |
| «En báscula» | Báscula ya lo atendió. |
| «En bodega» | Bodega ya lo atendió. |
| «Salió» | Vigilancia registró su salida. |

![Historial con un camión en cada estado](img/4.3-historial.jpg)

**Pasos**

1. Abra `Vigilancia › Historial`. Busque el ingreso con los filtros de cada columna: placa, motivo, estado o fechas.
2. En la columna «Acciones», presione el lápiz («Corregir»).

![Ingreso encontrado por su placa y lápiz para corregirlo](img/4.3-acciones.jpg)

En la ventana «Corregir ingreso»:

1. Cambie el dato equivocado: la placa, el motivo o la fecha y hora de ingreso.
2. Si quiere, explique la razón en «Motivo de la corrección (opcional)». Si lo deja vacío, el sistema anota qué dato cambió.
3. Revise en «Cambios» el dato anterior y el nuevo, y presione «Guardar corrección».

![Ventana de corrección con la placa, el motivo y el botón para guardar](img/4.3-corregir.jpg){ancho=52}

**Qué debe ver.** El aviso «Ingreso corregido.» y la marca «Corregido» en la columna «Corrección». Con el ojo («Ver detalle») puede consultar la fecha de la última corrección y quién la hizo.

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| «No hay cambios que guardar.» | El dato quedó igual al anterior. Cámbielo o cierre la ventana. |
| La placa «ya tiene un ingreso abierto» | Ese vehículo ya está en planta con otro ingreso. Revise cuál de los dos es el correcto antes de cambiar la placa. |
| El camión «ya tiene un registro de báscula» | Báscula ya lo atendió: solo puede cambiar a un motivo que pase por Báscula. |
| No acepta la fecha de ingreso | No puede ser futura, ni posterior a la salida o al primer pesaje del camión. |
| No encuentra el ingreso | Presione «Limpiar filtros» y busque de nuevo. |
| Aviso «Placa anterior inactiva.» | Es normal: la placa equivocada no tenía más ingresos y el sistema la desactivó. |

**Para llevar la lista a Excel,** presione «Exportar». El archivo respeta los filtros que tenga puestos.
