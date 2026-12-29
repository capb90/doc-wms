# 10 · Corregir y anular

Casi todo error se puede arreglar, pero no siempre lo arregla la misma persona. Este capítulo dice quién lo hace, y qué más cambia cuando se anula algo.

## 10.1 · Corregir o anular

- **Corrija** cuando el registro es real, pero tiene un dato mal.
- **Anule** cuando el registro no debió existir. Una anulación no se puede deshacer.
- **Una guía de salida con un dato mal se corrige, no se anula.** «Editar guía» conserva el número y el cobro (sección 5.10).
- **Escriba bien el motivo.** Es lo que va a leer otra persona cuando pregunte qué pasó.

El sistema guarda quién hizo cada cambio y cuándo. Lo anulado no se borra: queda para consulta.

## 10.2 · Quién corrige cada cosa

| Qué está mal | Quién lo corrige | Dónde | Sección |
| --- | --- | --- | --- |
| La placa, el motivo o la hora de un ingreso | Vigilancia | `Vigilancia › Historial` | 2.3 |
| Un peso, el conductor o la placa de un pesaje | Báscula | Historiales de Báscula | 3.10 |
| Los datos de una entrada, sin confirmar el depósito | Báscula o Comercio Exterior | Historiales de Báscula o `Tickets de ingreso` | 3.10 y 5.3 |
| Los datos de una entrada, con el depósito confirmado | Comercio Exterior | `Comercio Exterior › Tickets de ingreso` | 5.3 |
| Una cantidad del inventario | Comercio Exterior | Etapa «Bodega» del depósito | 5.4 |
| Un producto que falta o sobra en el depósito | Comercio Exterior | Etapa «Amparados» del depósito | 5.4 |
| Dónde está ubicada la mercancía | Bodega | `Reportes › Inventario` | 4.6 |
| Una novedad de mercancía | Bodega | `Bodega › Novedades` | 4.7 |
| Una salida que ya tiene guía | Comercio Exterior | `Comercio Exterior › Salidas` | 5.10 |
| El cliente o el tipo de mercancía de un cobro | Facturación | `Facturación › Pendientes` | 6.5 |
| El valor de un cobro sin facturar | Facturación | `Facturación › Pendientes` | 6.6 |
| Un pago mal registrado | Facturación | Detalle de la factura | 6.10 |
| Una factura que ya tiene número | Facturación | `Facturación › Facturas` | 6.11 |

El administrador puede hacer todas.

## 10.3 · Qué arrastra cada anulación

| Si se anula… | También cambia… | No se puede si… |
| --- | --- | --- |
| Un pesaje de entrada | El camión sale del depósito y su recepción se anula. Si era el único camión, se anula el depósito. Los cobros sin número se anulan. | La mercancía ya está en una salida, o sus levantes ya no cabrían en lo que queda. |
| Un pesaje de salida | La salida sigue vigente, sin pesaje. Se puede volver a pesar. | — |
| Un depósito | Se anulan sus camiones, su recepción, su inventario y los cobros sin número. Sus salidas en «Borrador» se cancelan. | Está cerrado, tiene una salida confirmada o completada, o un camión sigue en báscula. |
| Una guía de salida | La salida vuelve a «Borrador», la mercancía vuelve a estar disponible y se anula su cobro sin número. | El camión ya salió por Vigilancia. Corríjala con «Editar guía» (sección 5.10). |
| Una factura | Se anula con su nota crédito. Si cobra almacenamiento, el período vuelve a Pendientes para facturarlo otra vez o descartarlo. | — |
| Un pago | La factura vuelve a deber ese valor. | — |

> **Las facturas con N.º SIIGO no se tocan solas.** Si se anula la operación de una factura que ya tiene número, o que cobra varias operaciones, el sistema la deja igual y le avisa a Facturación (sección 6.11).

## 10.4 · El orden correcto para deshacer

Se deshace en el orden contrario al que se hizo. Por ejemplo, para anular un depósito con una salida confirmada que todavía no se ha ido:

1. Comercio Exterior anula la guía. La salida vuelve a «Borrador».
2. Comercio Exterior cancela la salida.
3. Comercio Exterior anula el depósito.
4. Facturación revisa los cobros que ya tenían número.

Si se salta un paso, el sistema no deja seguir y dice qué falta. Si el camión ya salió por Vigilancia, la guía no se anula y el depósito tampoco: solo se corrige con «Editar guía».
