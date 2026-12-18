# Hallazgos INT

## Facturación

### En `/billing/invoices` 

Cambiar la vista actual a row-table con patron maestro detalle, al expandir se muestra el detalle, pero no borrar la vista actual, crear paginas nuevas. La vista debe estar dividida igual por tabs. y estas son las columnas de la tabla principal y el detalle a mostrar al expandir por tipo de servicio:

1. **Bascula**
   - Columnas principales: 
     - No SIIGO
     - Fecha creación y vencimiento (Una fecha en cada linea bien definida)
     - Tiquet
     - Placa
     - Destinatario (Nombre y Nit en cada linea)
     - Valor Factura y Saldo (Un valor en cada liena bien identificado)
     - Estado Factura
     - Acciones
   - Detalle a mostrar al expandir:
     - En un header mostrar las retenciones
     - Mustra el detalle de la "Entrada de báscula" Que se muestra actualmente
     - Pagos que se muestra actualmente

2. **Guia de Salida**
   - Columnas principales:
     - No SIIGO
     - Fecha creación y vencimiento (Una fecha en cada linea bien definida)
     - Numero de salida y Numero Guía (Cada numero en una linea)
     - Fecha de salida
     - Placa y Tiquet (Si hay tiquet en cada linea)
     - Destinatario (Nombre y Nit en cada linea)
     - Deposito (Con el numero de documento comercial en una linea abajo)
     - Valor Factura y Saldo (Un valor en cada liena bien identificado)
     - Estado Factura
     - Acciones
   - Detalle a mostrar al expandir:
     - En un header mostrar las retenciones
     - Mustra el detalle de la "Mercancía despachada" Que se muestra actualmente
     - Pagos que se muestra actualmente

3. **Montacargas**
   - Columnas principales:
     - No SIIGO (Si Aplica o Sino "No Aplica")
     - Fecha creación y vencimiento (Una fecha en cada linea bien definida)
     - Placa
     - Tipo de vehiculo
     - Horas
     - Fecha del servicio
     - Destinatario (Nombre y Nit en cada linea)
     - Valor Factura y Saldo (Un valor en cada liena bien identificado)
     - Estado Factura
     - Acciones
   - Detalle a mostrar al expandir:
     - En un header mostrar las retenciones
     - Pagos que se muestra actualmente

4. **Almacenamiento**
   - Columnas principales:
     - No SIIGO
     - Fecha creación y vencimiento (Una fecha en cada linea bien definida)
     - Deposito (Con el numero de documento comercial en una linea abajo)
     - Modalida
     - Periodo y Fecha limite (Una fecha en cada linea bien definida)
     - Tipo mercancia
     - Valor mercancia (Valor Dolar y Persos con el TRM en una linea cada valor bien definido)
     - Destinatario (Nombre y Nit en cada linea)
     - Valor Factura y Saldo (Un valor en cada liena bien identificado)
     - Estado Factura
     - Acciones
   - Detalle a mostrar al expandir:
     - En un header mostrar las retenciones y el Cliente del deposito
     - Pagos que se muestra actualmente



Para todas las vistas aplica lo siguiente:

1. El boton de "Registrar Pago" se debe mostrar en la columna de acciones directamente con el label "Pagar" y muestra el menu actual
2. El resto de acciones se siguen mostrando en el menu desplegable con el icono de tres puntos
3. Los filtros van por columna, pero si un filtro de los que esta actualmente queda por fuera, se debe mostrar tal cual esta actualmente entre el tab y la tabla.

> **Estado (2026-12-07):** implementado en la rama `ac/facturas-tabla-maestro-detalle` (BE `d3498c93`, FE `5785935`); QA local de la fase I en PASA (QA-FTMD-01 a 10, `planes/sprint-11/plan-cerrado-facturas-tabla-maestro-detalle-2026-12-07.md` §8); falta la QA del usuario y la fusión en `develop` (`DEC-100`).