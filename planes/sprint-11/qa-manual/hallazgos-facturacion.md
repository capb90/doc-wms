# Hallazgos Facturación

1. El operario debe poder agrupar tambien por servicio, hay veces que piden agrupar las facturas de bascula y guia de salida en 1 sola, se genera 1 solo numero SIIGO y a veces un importador o responsable, solicita que para ese perido de facturacion le agrupo con la de almacenamiento (Deposito) las facturas de otros servicio que pertenecen a ese deposito. que Basicamenten es asignar el mismo numero siigo a todas las facturas de ese responsable por deposito. 

2. Papeleria se cobra por deposito solo en el primer periodo de facturación.

3. Validar si el "Limite de credito", "Preferencia de factura" y "Días de pago" al configurar un cliente en `rates/agreements` es util y se esta utilizando actualmente en el flujo, sus valores pueden ser confusos al llenarlos, un usuario nuevo no entiende para que son

4. En `/rates/agreements` al agregar un nuevo cliente agregar un 3er paso para permitir al usuairo configurar de forma opcional los "importadores y exportadores" y retenciones, actualmente tiene que abrir el detalle despues de crear para crear importadores y exportadores y no es claro para un usuario nuevo lo que tiene que hacer.

5. El "Facturar a (general)" que se pide en ciclo y pago al crear un cliente en `/rates/agreements` es confuso, validar si es posible oculatarlo y dejar ese campo por defecto el mismo cliente.

6. Al agregar un "Importador o Exportador" en el detalle de un cliente en `/rates/agreements` no hay la opcion de dar de alta rapida un nuevo importador o exportador y no utilizar un modal sino la tabla editable como en retenciones. Aplicar esto mismo al punto 4.

7. El "Reajuste anual" permitir aplicar a varios clientes al tiempo. ¿Es posible hacer el reajuste anual por modelo de tarifas y es conveniente? 

8. En `/rates/agreements` para Agregar tarifa, permitir dar de alta rapida un nuevo "Tipo de mercancia", en este mismo modal poner el switch y el campo de "Guardar como modelo" aparte para evitar confusión con la formula.

9. Quiero que hagas un barrido si hacer falta en algun formulario una alta rapida, que facilite el flujo al operario.

9. En Aplicar tarifa a varios en `/rates/agreements`, el steper ponerlo en el header del modal mas pequeño igualmente en el modal de "Agregar cliente"

10. Actualizar el numero de version de la app en el footer, cada vez que se despliegue una nueva version, siguiendo la convesión adecuada.

11. Tambien proponer mejoras o nuevas features, si las hay, que se puedan implementar ahora.