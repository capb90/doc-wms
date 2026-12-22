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

![Formulario «Registrar ingreso» con los cuatro pasos señalados](img/4.1-formulario.jpg)

> **Tenga en cuenta.** El motivo decide el camino del camión. Los motivos de cargue, descargue y «Solo Bascula» lo envían a la cola de Báscula; «Solo bodega» y «Otro» no pasan por Báscula.

**Qué debe ver.** Un aviso verde con la placa y la hora del ingreso (1). El vehículo se suma en «En planta ahora» (2) y aparece en «Movimientos de hoy». La hora la pone el sistema.

![Aviso del ingreso registrado y total de vehículos en planta](img/4.1-registrado.jpg)

**Si algo falla**

| Qué pasa | Qué hacer |
| --- | --- |
| Dice que el vehículo ya está en planta y «No se puede abrir otro ingreso.» | Falta registrar su salida anterior. Presione «Registrar su salida» y luego registre el ingreso nuevo. |
| «Registrar ingreso» está deshabilitado | Falta la placa (mínimo tres caracteres) o el motivo. |
| Se equivocó de placa o de motivo y ya registró | En `Vigilancia › Historial`, busque el ingreso y elija «Acciones» › «Corregir». El sistema le pide el motivo de la corrección. |
| Quiere empezar de nuevo | Presione «Limpiar» o la tecla Esc. |

![Aviso cuando el vehículo ya tiene un ingreso abierto](img/4.1-ingreso-abierto.jpg)
