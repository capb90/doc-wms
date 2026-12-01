# Rediseño Facturacion UI

## Generales

1. Quitar el estado "Enviada", es un estado que no se utiliza en la practica, Tratar de definir la menor cantidad de estados posibles, basados en el legacy y los estados que sean utiles.
2. El detalle de una factura no se va a manejar en un drawer, es bastante información, migrarlo a una pagina nueva, este es el mockup `https://claude.ai/artifact/VabhmMCYiMJGUJ94QJKn1o#artboard-2487a8b83e56`
3. Cuando se vaya refacturar abrir un dialog de confirmacion antes de ejecutar la accion.
4. En las tablas de los modulos de facturacion poner los valores siempre en las ultimas columnas de la derecha y resaltar el valor pendiente o a facturar y los saldos y el numero SIIGO en la primera columna


## Pendientes (/billing)

**Mockup de referencia**: `https://claude.ai/artifact/VabhmMCYiMJGUJ94QJKn1o#page-6a1f8133c747`

1. Los depósitos sin cliente o sin tipo de mercancía no inician su período de almacenamiento, así que no generan nada por facturar. Comercio Exterior es el área que normalmente completa estos datos al registrar el ingreso. En Facturación, la asignación es solo una opción adicional que puede no usarse.

Decisión. La asignación de cliente y tipo no es una cola de trabajo ni una pestaña de Pendientes. Funciona como un aviso:

Cuando existen depósitos sin cliente o sin tipo, Pendientes muestra arriba un aviso: "N depósitos sin cliente o tipo. No inician período hasta que Comercio Exterior los asigne; también puedes hacerlo desde aquí".
El botón "Ver depósitos" abre un diálogo con la lista: depósito, documento comercial, fecha de ingreso y lo que falta ("Sin cliente" o "Sin tipo").
Cada fila del diálogo tiene la acción «Asignar cliente y tipo», que abre el modal existente. Al guardar, puede abrirse el primer período del depósito.
Si no hay depósitos pendientes de asignar, el aviso no se muestra.

Consecuencias.

Pendientes queda con tres pestañas: Depósitos por facturar, Otros servicios por facturar y Por numerar (Dependende de las desiciones de los puntos anteriores).
El contador del menú y de las pestañas no incluye los depósitos sin asignar.
Se retira la pantalla /billing/deposits. Su consulta se reutiliza para el diálogo, limitada a depósitos sin cliente o sin tipo.
El modal «Asignar cliente y tipo» se conserva y ahora se abre desde el diálogo del aviso.
En el plan de ajustes, esto reemplaza D34 del plan de ajustes de F07.

2. ¿Cual es la diferencia entre "Otros servicios por facturar" y "Por numerar"? ¿un servicio que no este numerado esta por facturar?. Si es posible unificarlos en un solo listado puede ser en "Otros servicios por facturar"

3. Quitar la ayuda que aparece en el header de la pagina, la interfaz debe ser autoexplicativa.
4. Quitar la sección del header del lado superior derecho "Seguimiento en Facturas", no quiero redireccionamientos a otras pantallas.
5. En `/billing?tab=deposits`, Porque se agrego botones de "Refacturar" y "Facturar" en cada Periodo en la tabla interna, ¿Es posible dejar 1 solo boton en la tabla principal?
6. En `billing?tab=deposits` Datos que no pueden faltar (Terceros relacionados con su NIT, Manifiesto DIAN, las cantidades de ingreso en peso y cantidad, las placas y tikets de las entradas, la mercancia, los nacionalizados y los por nacionalizar, las salidas y los totales de despachados y existencias).
7. se necesita agregar unos filtros globales para buscar por esta información por ejemplo para buscar por placas, tickets, etc. Ademas de los filtros de columna que ya existen.
8. Para otros servicios por facturar tambien ampliar la información con las entradas relacionadas para Bascula, Placas y detalle del servicio de montacargas y el detalle de la guia de salida y la salida relacionada y agregar filtros globales para buscar por esta información.

## Facturas (/billing/invoices)

**Mockup de referencia**: `https://claude.ai/artifact/VabhmMCYiMJGUJ94QJKn1o#page-0a127789455d`

1. Que registros muestra ¿tambien salen los registros que estan en /billing?, deberia mostrar solo las facturas ya generadas y que esten listas para registrar pagos, el resto deberia estar en pendientes. 

2. En la acciones de cada registro mostrar las opciones que se pueden hacer sobre cada factura: como registrar pagos, anular, editar, etc...

3. El detalle de la factura ya no se muestra en el drawer, en la seccion General punto 2 se especifica. 


## Pagos (/billing/payments)

1. Separar los pagos igual que las facturas, crear tabs por servicio con iconos las tablas mantiene las columnas que muestran ahora, quitar el boton de acciones y rediriguir al detalle de la factura mediante el numero de factura.

2. Agregar el boton de agregar un pago mediante el numero de factura. 

## Modal Facturar

1. En el modal de facturar hay una regresión importante con respecto a la versión que esta en staging y al legacy, no se sabe que se esta facturando, se necesita el detalle de lo que se esta facturando. Solo aparece los items con la descripción del servicio por ejemplo "Almacenamiento 15/11 – 14/12 (sin costo)" pero el detalle por ejemplo "ALMACENAMIENTO DE: 470 UNIDAD FLORES EN VAR/ REFERENCIAS, CARTA PORTE:EC0008164, 2026BA00003, PERIODO: 19/11/2026 - 04/12/2026, AGENCIA:AGENCIA DE ADUANAS CONTINENTAL EXPRESS S.A.S." se perdio. El detalle debe ser el mismo que maneja el legacy al facturar.
2. Tambien se perdio la opción de anular la factura, esta puede estar en una opción aparte en el listado principal.
3. Para que el modal no se extienda tanto vertivalmente, dividir en 2 columnas, en la columan derecha poner el cuadro actual de resumen y observaciones. 






