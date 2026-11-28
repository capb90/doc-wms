# Evidencias — Encabezado y pie del cliente en los demás PDF

Plan: [`../plan-cerrado-f2-pdf-encabezado-pie-2026-11-28.md`](../plan-cerrado-f2-pdf-encabezado-pie-2026-11-28.md). Formatos de referencia: los del plan [`../plan-cerrado-f2-formatos-pdf-cliente-2026-11-27.md`](../plan-cerrado-f2-formatos-pdf-cliente-2026-11-27.md).

## Fase 1 (BE) — 2026-11-28

BE `1b398c7` en `f2/pdf-encabezado-pie`, desde `fase-2` `49d34f9`.

**Método.** Un arnés temporal, que no se subió: una aplicación de consola que llama a los servicios reales contra la base local, con los tres parámetros de formato en `V2`, como los dejó el usuario. Genera:

- la etiqueta (en modo descarga, que no suma impresiones), las tarjetas por vehículo, el PDF del depósito y las guías, completas y por depósito, con QR y con barras: 109 PDF;
- las 43 facturas, las 4 novedades y el informe de movimientos de los 21 depósitos.

«Antes» se generó con el código de `fase-2` `49d34f9`, sin cambios; «después», con el de la fase 1.

La base local no tiene facturas con número. Para la factura con número, el arnés le pone «00012» a la primera factura dentro de una transacción y la revierte después de generar el PDF; la base queda igual. El «antes» de esa factura salió de un worktree temporal en `49d34f9`, ya retirado.

### QA-EP-001: la etiqueta, el PDF del depósito y la guía no cambian (PASA)

Los 109 PDF V2 tienen el mismo texto antes y después. Se compararon con `pdftotext -layout`, con los espacios colapsados y sin la hora de «impreso el».

Por imagen (`pdftoppm` a 100 ppp, píxel a píxel):

- 46 son idénticos;
- en los otros 63 (PDF del depósito y guías), solo cambia un recuadro de unos 43 × 10 px en la línea del pie: la hora de «impreso el», que es la del momento de generar cada PDF.

El detalle está en [`fase-1/ep-001-comparacion.txt`](fase-1/ep-001-comparacion.txt). Capturas antes y después:

- [`ep-001-etiqueta-2026BA00013.png`](fase-1/ep-001-etiqueta-2026BA00013.png);
- [`ep-001-deposito-2026BA00013.png`](fase-1/ep-001-deposito-2026BA00013.png);
- [`ep-001-guia-2026S00003-qr.png`](fase-1/ep-001-guia-2026S00003-qr.png).

### El cuerpo no cambia (QA-EP-002 a 004)

Se tomaron las palabras de cada hoja que quedan entre el borde inferior del encabezado y el borde superior del pie (`pdftotext -bbox`), agrupadas por línea. Se descartaron la marca de agua «ANULADA» y la cabecera de tabla que se repite arriba de una hoja nueva: su lugar depende del salto de página (R2).

El cuerpo es igual en los 69 PDF: 44 facturas, 4 novedades y 21 informes de movimientos ([`fase-1/ep-002-004-cuerpo.txt`](fase-1/ep-002-004-cuerpo.txt)).

- Ningún documento cambió de número de páginas.
- El cuerpo conserva su fuente (D15): Arial en la factura, Lato en la novedad y en movimientos. Barlow solo está en el encabezado y el pie.

### QA-EP-002: factura (PASA)

- [`ep-002-factura-con-numero.png`](fase-1/ep-002-factura-con-numero.png): «FACTURA NO.» y «00012» en rojo.
- [`ep-002-factura-pendiente.png`](fase-1/ep-002-factura-pendiente.png): «PENDIENTE» en el mismo lugar y con el mismo estilo.

En las dos:

- debajo, «Fecha» y «Estado», como hoy;
- el logotipo del cliente y la raya gris;
- sin el bloque de datos de la empresa (D14);
- en el pie, la leyenda interna, «Página 1 de 1» y la banda naranja con la dirección y el correo de `COMPANY_*`.

La base local no tiene facturas con vencimiento. La línea «Vence» la cubre la prueba `ClientHeaderFooterPdfTests.Invoice_HeaderBlock_ShowsTheNumberAndTodaysLines`.

### QA-EP-003: novedad de bodega (PASA)

- [`ep-003-novedad-2026BA00003.png`](fase-1/ep-003-novedad-2026BA00003.png): la novedad normal.
- [`ep-003-novedad-anulada-2026INSP00001.png`](fase-1/ep-003-novedad-anulada-2026INSP00001.png): la anulada, con la marca de agua «ANULADA».

En las dos:

- «REPORTE DE MERCANCÍAS · DEPÓSITO NO.» y el depósito en rojo;
- debajo, «Día · Mes · Año» y «Hora inicio · Hora fin», con los rótulos de hoy;
- el aviso de responsabilidad en el pie, con «Página 1 de 1» y la banda.

### QA-EP-004: movimientos por depósito con dos hojas (PASA)

[`ep-004-movimientos-2026BA00013.png`](fase-1/ep-004-movimientos-2026BA00013.png): las dos hojas, antes y después.

- El logotipo y el título salieron del contenido. En cada hoja van «INFORME DE MOVIMIENTOS · DEPÓSITO NO.» con 2026BA00013 en rojo, y el pie con «Generado el …», «Página X de 2» y la banda.
- La dirección y el correo, que antes iban al final del contenido, están ahora en la banda (D4).

### Decisiones de dibujo

Ninguna cambia una `Dn`:

- «PENDIENTE» va en el lugar y el estilo del número, en rojo, como dice QA-EP-002.
- La novedad junta en dos líneas los cinco datos de su fila de hoy (día, mes, año y horas), con los mismos rótulos.
- Las líneas bajo el número van a 9 pt en `#334155`; el rótulo y el número, con las medidas del bloque del depósito (D5).
- El contenido conserva su margen de 30 pt por dentro y empieza 9 pt bajo la raya del encabezado.
  - La factura y la novedad tienen 30 pt de margen superior, como hoy; movimientos, 20 pt, como hoy.
  - La página no tiene margen inferior: la banda llega al borde.

Archivos de cada caso: `.png` con el antes y el después, y `.despues.pdf` y `.despues.txt`.
