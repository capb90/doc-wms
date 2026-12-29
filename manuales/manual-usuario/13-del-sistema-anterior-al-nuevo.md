# 13 · Del sistema anterior al nuevo

Este capítulo se puede leer solo. Está escrito para la gerencia: explica qué fallaba en el sistema anterior, cómo se resolvió y qué gana la empresa.

## 13.1 · En resumen

El sistema anterior acompañó la operación durante años. Registraba lo que pasaba, pero dejaba en manos de cada persona cuidar los valores, los números y las cantidades. El nuevo los cuida solo.

**Lo que más cambia para la empresa:**

- **Se cobra lo pactado.** El valor del almacenamiento lo calcula el sistema con la tarifa del cliente. Antes se escribía a mano.
- **No se pierde la historia.** Lo que se corrige o se anula queda guardado, con su motivo y su autor.
- **La mercancía cuadra.** No sale más de lo que hay ni de lo que está nacionalizado.
- **Se sabe qué está pasando.** Cada camión se puede seguir desde la portería hasta su salida.

> **Una cifra.** Se revisaron las facturas de almacenamiento del sistema anterior de diciembre de 2023 a junio de 2024. De 2.486, se pudieron comparar 1.080 con el convenio escrito del cliente. En 433, el 40 %, el valor se apartaba más de un 5 % del convenio, por encima o por debajo. **Eso no equivale a dinero perdido:** también influyen mínimos de convenios anteriores y acuerdos que no estaban escritos. Lo que muestra es que no había cómo asegurar que se cobrara lo pactado.

## 13.2 · Qué fallaba y cómo se resolvió

| Área | Antes | Ahora | Qué se gana |
| --- | --- | --- | --- |
| Facturación | El valor de cada factura se escribía a mano. | El sistema lo calcula con la tarifa del cliente. Si alguien lo cambia, queda registrado. | Cobros iguales a lo pactado. |
| Facturación | Abrir la lista de depósitos por facturar borraba y volvía a crear los períodos sin facturar. | Un proceso diario abre los períodos. Consultar no cambia nada. | Períodos estables. |
| Facturación | Anular una factura borraba su número, su fecha y su detalle, y no pedía un motivo. | La factura anulada se conserva, con su motivo y su nota crédito. El período se puede facturar de nuevo. | La historia completa de cada cobro. |
| Tarifas | Los convenios estaban en texto libre. | Hay doce fórmulas, con fechas de vigencia, simulador y reajuste anual. | Una sola fuente para cobrar. |
| Datos | Cada operación se guardaba por partes. Si algo fallaba en la mitad, podía quedar incompleta. | Se guarda todo o no se guarda nada. | Información completa. |
| Numeración | El número siguiente se calculaba sumando uno al último. Dos personas a la vez podían recibir el mismo. | El sistema reserva cada número. | Documentos sin número repetido. |
| Inventario | Varios límites de cantidad se revisaban solo en la pantalla. | El sistema revisa el saldo y lo nacionalizado antes de guardar. | No sale más de lo disponible. |
| Control | Quedaba quién hizo el último cambio, pero no qué decía antes. | Quedan el valor anterior, el nuevo, quién y cuándo. | Una diferencia se puede aclarar. |
| Accesos | No todas las páginas revisaban el permiso de quien entraba. | Cada rol ve y hace solo lo suyo. | Menos riesgo para la información. |
| Portería | Se llevaba una bitácora a mano. | El ingreso y la salida se registran en pantalla, con la etapa de cada camión. | Se sabe qué hay en planta en todo momento. |
| Uso diario | Los errores salían como mensajes técnicos y detenían la página. No se adaptaba al celular. | Los mensajes dicen qué pasó y qué hacer. Vigilancia y Bodega trabajan desde el celular. | Menos interrupciones. |

## 13.3 · Lo que antes no existía

| Capacidad | Para qué sirve | Sección |
| --- | --- | --- |
| Trazabilidad del camión | Ver en qué va cada camión y qué le falta. | 1.6 |
| Etiquetas con código QR | Consultar un depósito con el celular, frente a la mercancía. | 1.5 y 5.5 |
| Guía de salida verificable | Comprobar, con su código QR, que una guía es auténtica y si se corrigió después de imprimirla. | 5.7 y 5.10 |
| Avisos por rol | Cada persona se entera de lo que le toca, sin llamadas. | 8.8 |
| Alertas de demora | Ver en amarillo o en rojo lo que se está demorando. | 8.8 |
| Montacargas con cobro | Las horas se registran y se cobran con su tarifa. | 4.4 |
| Pagos, abonos y retenciones | Saber cuánto debe cada cliente. | 6.10 |
| Bloqueo de salidas por mora | La mercancía no sale si el cliente superó su crédito o su plazo. | 6.13 |
| Consolidación de facturas | Varios cobros en una sola factura. | 6.7 y 6.8 |
| Tasa semanal automática | La tasa de cambio se registra sola cada semana. | 6.12 y 8.7 |

## 13.4 · Lo que se conservó

El sistema anterior ya hacía bien varias cosas, y se mantienen: el control de abandono y las prórrogas, los levantes sin número repetido, las listas de empaque, el motivo al eliminar una salida y los ciclos de facturación.

## 13.5 · Lo que cambió de lugar o ya no está

| Antes | Ahora |
| --- | --- |
| Módulo de vehículos Colmotores | No se pasó al sistema nuevo. |
| Portal para las agencias de aduanas | No existe. Comercio Exterior consulta los depósitos de una agencia en «Ingresos por agencia» y le envía el informe (sección 5.14). |

## 13.6 · Cómo se comprobó

- **Lo de «Antes»** se leyó en el código del sistema anterior y en sus datos. No recoge opiniones. Donde dice que algo podía pasar, es un riesgo del programa, no un caso ocurrido.
- **Lo de «Ahora»** se comprobó en la versión que describe este manual.
- **El cálculo de los cobros** se probó de principio a fin con cuatro depósitos del sistema anterior, pasados al nuevo. Las doce facturas dieron el valor esperado y las mismas fechas de período.
- **Lo que falta medir.** Este capítulo no promete ahorros en tiempo ni en dinero, porque aún no se han medido. Se podrán calcular cuando el sistema lleve unos meses en operación.
