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

## Fase 2 (BE) — 2026-11-28

BE en `f2/pdf-encabezado-pie`, sobre `1b398c7` (fase 1).

**Método.** Un arnés temporal, que no se subió, llama a los servicios reales contra la base local y genera 21 PDF:

- la facturación diaria de báscula de cada día con operaciones (24 a 27 de noviembre) y de un día sin operaciones;
- el diario de ingresos de cada modalidad y uno sin registros;
- el diario de salidas sin filtros, con cliente, con mercancía, con los dos («Cliente Cobro Ejemplo» y «Arroz») y uno sin registros;
- el inventario nacionalizado de 2026 y uno sin levantes.

La base local tiene pocos datos y todos sus reportes caben en una hoja. Para los casos de varias hojas, el arnés repite en memoria los datos de la base (archivos `.x5`, `.x6` y `.x`), sin tocarla.

«Antes» se generó con el código de `1b398c7`, en un worktree temporal ya retirado; «después», con el de la fase 2.

### El cuerpo no cambia (QA-EP-005 a 008)

Se tomaron las palabras de cada hoja entre el borde inferior del encabezado y el borde superior del pie (`pdftotext -bbox`), agrupadas por línea. Las cabeceras de tabla se cuentan aparte, porque cuántas veces salen depende del salto de página (R2). En la facturación diaria también se cuentan aparte los recuadros de totales: antes iban en el encabezado de cada hoja.

El cuerpo es igual en los 21 PDF ([`fase-2/ep-005-008-cuerpo.txt`](fase-2/ep-005-008-cuerpo.txt)).

- Los reportes de una hoja siguen en una hoja.
- Tres de los de varias hojas ganan una (R2, aceptado): ingresos 4 → 5, salidas 4 → 5 e inventario nacionalizado 4 → 5. La facturación diaria de dos hojas sigue en dos.
- El cuerpo conserva su fuente (D15): Arial en la facturación diaria y en los diarios, Lato en el inventario nacionalizado. Barlow solo está en el encabezado y el pie.

### Los documentos de la fase 1 no cambian

El bloque común del encabezado tiene ahora una variante sin rótulo y con el título en `#0F172A` (D16). Los 178 PDF de la fase 1, generados otra vez con el código de la fase 2, tienen el mismo texto. Por imagen, 94 son idénticos y en los otros 84 solo cambia la hora de impresión o de generación ([`fase-2/ep-001-004-sin-cambios.txt`](fase-2/ep-001-004-sin-cambios.txt)).

### QA-EP-005: facturación diaria de báscula (PASA)

- [`ep-005-facturacion-diaria-2026-11-24.png`](fase-2/ep-005-facturacion-diaria-2026-11-24.png): el 24 de noviembre, con 12 operaciones.
- [`ep-005-facturacion-diaria-2026-11-24-dos-hojas.png`](fase-2/ep-005-facturacion-diaria-2026-11-24-dos-hojas.png): el mismo día con sus filas repetidas, en dos hojas.

En las dos:

- el logotipo del cliente y, a la derecha, «REPORTE DE FACTURACIÓN DIARIA» en `#0F172A`, con «Fecha» y «Generado» debajo;
- sin el bloque de datos de la empresa (D14);
- los seis recuadros de totales al inicio del contenido, solo en la primera hoja (D17);
- en el pie, «Generado el …», «Página X de Y» y la banda naranja de borde a borde.

### QA-EP-006: diario de ingresos con varias hojas (PASA)

[`ep-006-diario-ingresos-importacion-varias-hojas.png`](fase-2/ep-006-diario-ingresos-importacion-varias-hojas.png): importación, cinco hojas.

- En cada hoja, «INFORME DIARIO DE MERCANCÍAS INGRESADAS» y, debajo, el período, la modalidad y «Generado».
- En el pie, «Impreso: …», como antes, con «Página X de 5» y la banda.
- Los totales, el total de vehículos y las firmas siguen al final.

### QA-EP-007: diario de salidas con filtros (PASA)

[`ep-007-diario-salidas-cliente-mercancia.png`](fase-2/ep-007-diario-salidas-cliente-mercancia.png): filtrado por «Cliente Cobro Ejemplo» y «Arroz».

- En el encabezado, el período, «Cliente: Cliente Cobro Ejemplo», «Mercancía: Arroz» y «Generado».
- Sin filtros, esas dos líneas no salen. Lo cubre la prueba `ClientHeaderFooterPdfTests.DailyOutgoing_HeaderBlock_ShowsTheFiltersOnlyWhenApplied`.
- En el pie, «Impreso: …», «Página 1 de 1» y la banda.

### QA-EP-008: inventario nacionalizado con varias hojas (PASA)

[`ep-008-inventario-nacionalizado-varias-hojas.png`](fase-2/ep-008-inventario-nacionalizado-varias-hojas.png): cinco hojas.

- El logotipo y el título salieron del contenido. En cada hoja van el título en `#0F172A` y, debajo, «Levantes del … al …» y «Día · Hora».
- En el pie, «Generado el …», «Página X de 5» y la banda.
- Los totales y las firmas «Jefe de Bodega» y «Recibí conforme» siguen al final. Con una hoja más, las firmas pasan solas a la última (R2).

### Decisiones de dibujo

Ninguna cambia una `Dn`:

- El título va en el lugar y con el tamaño del número del depósito (13,5 pt), sin negrita, en `#0F172A`, y sin rótulo encima (D16).
- Las líneas bajo el título van a 9 pt en `#334155`, como en la fase 1. «Generado» deja la cursiva que tenía.
- El encabezado y el contenido conservan el margen horizontal de hoy por dentro: 20 pt en la facturación diaria y en los diarios, 25 pt en el inventario nacionalizado. El margen superior sigue en 20 pt. La página no tiene margen inferior: la banda llega al borde.
- En la facturación diaria, la raya gris que separaba los recuadros de la tabla sigue debajo de los recuadros.
- El inventario nacionalizado recibe los datos de la empresa para la banda: `NationalizedInventoryPdfService` pide `ICompanyInfoProvider` y su método pasa a `GenerateAsync`.

Archivos de cada caso: `.png` con el antes y el después, y `.despues.pdf` y `.despues.txt`.

## Fase 3 (BE y docs) — 2026-11-28

`f2/pdf-encabezado-pie` fusionada en `fase-2` con `--no-ff`: BE `2bbfdff`, con push.

**Método.** Un arnés temporal, que no se subió, llama a los servicios reales contra la base local con el código de `fase-2` después de la fusión. Los tres parámetros de formato se leen de la base local (los tres en `V2`, como los dejó el usuario); la guía va con código de barras. Genera un PDF de cada documento:

- los tres formatos del cliente: la etiqueta y el PDF del depósito 2026BA00013 y la guía 2026S00004;
- los siete documentos del plan: la primera factura (sin número), la primera novedad (2026INSP00001, anulada), movimientos de 2026BA00013, la facturación diaria del 24 de noviembre, el diario de ingresos de importación, el diario de salidas filtrado por «Cliente Cobro Ejemplo» y «Arroz» y el inventario nacionalizado de 2026.

Un script mide en la primera hoja de cada PDF, renderizada a 144 ppp, el logotipo, la raya del encabezado, la raya del pie y la banda naranja. Además lee el texto de la banda y del pie (`pdftotext -bbox`), la imagen embebida del logotipo (`pdfimages`) y las fuentes (`pdffonts`).

### QA-EP-009: los siete documentos junto a los formatos del cliente (PASA)

- [`ep-009-lamina-primeras-hojas.png`](fase-3/ep-009-lamina-primeras-hojas.png): la primera hoja de los diez.
- [`ep-009-lamina-encabezado-pie.png`](fase-3/ep-009-lamina-encabezado-pie.png): el encabezado y el pie de cada uno, a la misma escala.
- [`ep-009-medidas.txt`](fase-3/ep-009-medidas.txt): las medidas y los textos.

Lo que comparten los diez:

- **Logotipo:** la misma imagen embebida (780 × 137 px), dibujada a 189,5 × 33,5 pt en todos. Su posición horizontal es el margen de cada documento: 30 pt en los verticales, 20 pt en la facturación diaria y en los diarios, y 25 pt en el inventario nacionalizado.
- **Raya del encabezado:** `#CBD5E1`, de 1 pt, de margen a margen. Su altura depende de cuántas líneas lleva el bloque derecho de cada documento.
- **Bloque derecho:** el rótulo en mayúscula pequeña y el número en rojo, como «DEPÓSITO NO.» de la etiqueta: «FACTURA NO.» con «PENDIENTE», y la novedad y movimientos con el depósito. Los reportes sin número llevan su título en `#0F172A`, sin rótulo (D16).
- **Barlow** embebida en los diez. En los siete, solo en el encabezado y el pie; el cuerpo conserva Arial o Lato (D15).

En el pie, los siete documentos, el PDF del depósito y la guía llevan:

- la raya gris, con el texto de cada documento a la izquierda;
- la banda naranja de 45,5 pt al pie de la hoja, de borde a borde (de 0 a 612 pt en vertical y de 0 a 792 pt en horizontal), con el mismo texto: la dirección, los teléfonos, la ciudad y el correo de la empresa.

Los siete documentos y el PDF del depósito llevan «Página X de Y» a la derecha de la raya. En la guía, ese lugar lo ocupa el teléfono de información, como en su diseño. La raya del pie de la novedad queda 11 pt más arriba porque su aviso ocupa dos líneas; la banda no se mueve.

La etiqueta no lleva pie en el diseño del cliente: termina en «Impresión # N». El encabezado de los siete se compara con el de la etiqueta; el pie, con el del PDF del depósito y la guía.

### Compuertas sobre `fase-2` después de la fusión

| Compuerta | Antes del plan (`49d34f9`) | Después (`2bbfdff`) |
| --- | --- | --- |
| `dotnet build Wms.sln` | Sin errores | Sin errores |
| `Wms.Tests` | 2586 | 2602 |
| `NumberCultureGuardTests` | 29 | 29 |
| `Wms.IntegrationTests` | 917 | 917 |
| `has-pending-model-changes` | Limpio | Limpio |

Archivos: las dos láminas, `ep-009-medidas.txt` y los diez PDF `ep-009-*.pdf`.
