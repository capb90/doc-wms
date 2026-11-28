# Casos QA — Fase 2 · Rediseño del tiquete de báscula (80 mm)

> **Para qué sirve:** los casos QA-TB-001 a 008 del plan del tiquete de báscula, con su resultado, copiados al cerrar la fase 2.
> **Plan:** [`planes/sprint-11/plan-cerrado-f2-tiquete-bascula-2026-11-28.md`](../planes/sprint-11/plan-cerrado-f2-tiquete-bascula-2026-11-28.md) (§5). Decisión: `DEC-060` (§7, «Formatos de los documentos impresos»). Modelo del cliente: [`planes/sprint-11/qa-manual/modelo-ticket/`](../planes/sprint-11/qa-manual/modelo-ticket/).
> **Fecha de corte:** 2026-11-28. Rama `f2/tiquete-bascula` en BE, desde `fase-2` `2bbfdff`: fase 1 `35bb822`. Fusión en `fase-2`: BE `1e41b42`.
> **Fuente:** el plan cerrado manda; esta copia no se edita salvo para registrar un re-test.
> **Verificación:**
> - **Arnés temporal, que no se subió:** una aplicación de consola que llama a `WeighbridgeTicketPdfService` contra la base local `wmsdb`. Cada tiquete se generó dentro de una transacción que se revierte, así que la base queda igual y ningún tiquete queda marcado como impreso. «Antes», con el código de `fase-2` `2bbfdff`; «después», con el de la fase 1.
> - **Mismos datos:** el texto de cada muestra (`pdftotext -layout`), antes y después, trae las mismas cifras, fechas y horas; solo cambian los rótulos y el orden (nota 1).
> - **Imagen:** cada caso tiene una lámina modelo · antes · después, de `pdftoppm` a 96 ppp: a esa resolución, 80 mm son 302 px, el ancho del modelo.
> - **Pruebas que sí se suben:** `Wms.Tests/Weighbridge/WeighbridgeTicketDocumentTests.cs` cubre las reglas puras del dibujo (bloques de pesaje, notas del peso, filas de mercancía, líneas de la empresa y de la leyenda, kilos y montos) y `PdfV2LabelTests.Fonts_AreEmbedded_BarlowAndTheTicketInter`, Inter embebida.
> - **Sin frontend ni impresora:** ningún caso se vio en la aplicación ni se imprimió en la impresora térmica (nota 3).
> - Evidencias en `planes/sprint-11/evidencias-tiquete-bascula/` ([`README.md`](../planes/sprint-11/evidencias-tiquete-bascula/README.md)).

## 1. Casos

| ID | Pasos | Resultado esperado | Verificación | Resultado |
| --- | --- | --- | --- | --- |
| QA-TB-001 | Tiquete de un ingreso con primer pesaje, tara calculada, peso de manifiesto, observaciones y recibo (el del modelo) | Como el modelo (D1 a D11) | Arnés, base local: ciclo `2026T00021` | PASA (BE `35bb822`; [lámina](../planes/sprint-11/evidencias-tiquete-bascula/fase-1/laminas/qa-tb-001-modelo-con-recibo.png)): encabezado de texto sin logotipo, recuadro «ORDEN DE PESO» con el número y la fecha, bloques «CLIENTE», «MERCANCÍA», «ENTRADA» y «OBSERVACIONES» con su raya, recuadro «PLACA» con el conductor y el ingreso, recuadro «PESO MERCANCÍA», recibo con «VALOR TOTAL» y la leyenda en dos líneas bajo la raya punteada. Los mismos valores que antes. **Pendiente de la QA del usuario:** la impresión térmica real (R1) |
| QA-TB-002 | El mismo, sin «Incluir recibo» | Sin el bloque del recibo | Arnés, base local: `2026T00021` | PASA (BE `35bb822`; [lámina](../planes/sprint-11/evidencias-tiquete-bascula/fase-1/laminas/qa-tb-002-sin-recibo.png)): igual a 001 sin el recibo ni «VALOR TOTAL» |
| QA-TB-003 | Ingreso con repesaje y tara real | El bloque «REPESAJE» y «Tara (real)» (D14) | Arnés, base local: `2026T00018` | PASA (BE `35bb822`; [lámina](../planes/sprint-11/evidencias-tiquete-bascula/fase-1/laminas/qa-tb-003-repesaje-tara-real.png)): «REPESAJE» es otro bloque con título, igual a «ENTRADA», con su fecha y hora; en él, «Tara (real)» y «Peso manifiesto» como filas |
| QA-TB-004 | Salida (primer pesaje con el vehículo vacío) con dos productos | Los rótulos de la salida y el peso de la mercancía por diferencia de pesajes | Arnés, base local: `2026T00022` | PASA (BE `35bb822`; [lámina](../planes/sprint-11/evidencias-tiquete-bascula/fase-1/laminas/qa-tb-004-salida.png)): «Peso tara» en «ENTRADA» y «Peso bruto» en «REPESAJE», los rótulos de hoy dentro de los bloques (D14); «PESO MERCANCÍA» de 500 kg, por diferencia |
| QA-TB-005 | Solo báscula | Sin peso de mercancía, como hoy | Arnés, base local: `2026T00017` | PASA (BE `35bb822`; [lámina](../planes/sprint-11/evidencias-tiquete-bascula/fase-1/laminas/qa-tb-005-solo-bascula.png)): sin «MERCANCÍA» ni «PESO MERCANCÍA»; «Tara (real) · Sin dato», como hoy |
| QA-TB-006 | Un pesaje para varios depósitos | La línea del neto compartido (D14) | Arnés, base local: `2026T00018` con un segundo depósito, simulado en la transacción | PASA (BE `35bb822`; [lámina](../planes/sprint-11/evidencias-tiquete-bascula/fase-1/laminas/qa-tb-006-neto-compartido.png)): bajo el recuadro del peso, la línea pequeña «Pesaje compartido por 2 depósitos · neto del camión 17.900 kg». La base local no tiene pesajes compartidos: el arnés clonó la entrada del ciclo con otro depósito y el mismo par de pesajes, dentro de la transacción que se revierte. **Pendiente de la QA del usuario** con un pesaje compartido real |
| QA-TB-007 | Ingreso con unidades de carga y dos productos | Las unidades junto a la placa y dos filas de mercancía (D14) | Arnés, base local: `2026T00003` | PASA (BE `35bb822`; [lámina](../planes/sprint-11/evidencias-tiquete-bascula/fase-1/laminas/qa-tb-007-unidades-dos-productos.png)): «UNIDAD(ES) DE CARGA CONTENEDOR QAIC05» en una línea bajo el recuadro de la placa; dos filas en la tabla de mercancía |
| QA-TB-008 | Solo la sección «Tara» elegida | Solo esa sección, como hoy | Arnés, base local: `2026T00021` | PASA (BE `35bb822`; [lámina](../planes/sprint-11/evidencias-tiquete-bascula/fase-1/laminas/qa-tb-008-solo-tara.png)): sin «ENTRADA»; «Tara (calculada)» y «Peso manifiesto» en un bloque sin título que empieza con una raya |

Además, una muestra informativa: `2026T00002`, recibo en $0 por una entrada duplicada, con «$ 0» en «VALOR TOTAL» ([lámina](../planes/sprint-11/evidencias-tiquete-bascula/fase-1/laminas/extra-cobro-convenio.png)).

## 2. Pendientes de la QA del usuario

- **Impresión térmica real (R1):** imprimir el tiquete en la impresora de báscula y comprobar que se leen las rayas finas, la raya punteada y la letra pequeña (los títulos espaciados, las líneas bajo los recuadros y la leyenda).
- **QA-TB-006 con un pesaje compartido real** entre depósitos: la base local no tiene ninguno y la línea del neto compartido se probó con un segundo depósito simulado dentro de una transacción revertida.
- **El tiquete desde el frontend:** imprimirlo en Báscula, con y sin «Incluir recibo» y con cada sección, después de relanzar el API sobre `fase-2`. Ningún caso se vio en la aplicación.
- **Las variantes sin modelo (D14, R3):** el repesaje, la salida, las unidades de carga, el neto compartido y el bloque de solo «Tara» siguen los patrones del modelo; el cliente no las ha visto.
- **Staging:** una impresión después del despliegue, para confirmar que Inter carga en el contenedor (`deploy/staging/README.md`).

## 3. Notas

1. **Texto.** [`comparacion-texto.txt`](../planes/sprint-11/evidencias-tiquete-bascula/fase-1/comparacion-texto.txt) compara antes y después en las nueve muestras. Cambian los rótulos («ORDEN DE PESO No.:» → «N.º», «Nit/C.C.:» → «Nit / C.C.», «P. MANIFIESTO» → «Peso manifiesto», «Kg» y «Kilogramos» → «kg», «Can» → «CANT.»), los títulos llevan letras espaciadas y los montos salen sin decimales («25.000,00» → «$ 25.000», COP en `DEC-082`); las cantidades del recibo, «1» en lugar de «1,00».
2. **Diferencias con el modelo.** El 800 del modelo se dibuja en 700 y el 500 en 400, porque Inter llega en 400, 600 y 700 de `bf61eac` sin descargar nada (usuario, 2026-11-28). Sin cifras tabulares (`tnum`) ni alternativas contextuales (`calt`): con ellas, `pdftotext` perdía cifras, el guion del NIT y los dos puntos de la hora. El nombre, la dirección y la ciudad de la empresa salen de los parámetros `COMPANY_*`, en mayúsculas como están en la base local.
3. **Sin frontend.** Las contraseñas de los usuarios de prueba locales no se usaron ni se copian a ningún documento.
4. **Decisiones de dibujo.** Las que tomó la fase 1 sin cambiar ninguna `Dn` están en el plan (§10) y en el README de evidencias.
