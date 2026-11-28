# Evidencias — Rediseño del tiquete de báscula (80 mm)

Plan: [`../plan-cerrado-f2-tiquete-bascula-2026-11-28.md`](../plan-cerrado-f2-tiquete-bascula-2026-11-28.md). Modelo del cliente: [`../qa-manual/modelo-ticket/`](../qa-manual/modelo-ticket/).

## Fase 1 (BE) — 2026-11-28

BE `35bb822` en `f2/tiquete-bascula`, desde `fase-2` `2bbfdff`. Compuertas: `Wms.Tests` 2602 → 2616 (guardia 29 → 29), integración 917 → 917, `has-pending-model-changes` limpio.

**Método.** Un arnés temporal, que no se subió: una aplicación de consola que llama a `WeighbridgeTicketPdfService` contra la base local. Cada tiquete se genera dentro de una transacción que se revierte, así que la base queda igual y no se marca ningún tiquete como impreso. «Antes» se generó con el código de `fase-2` `2bbfdff`, sin cambios; «después», con el de la fase 1. Las imágenes son de `pdftoppm` a 96 ppp: a esa resolución, 80 mm son 302 px, el ancho del modelo, así que las tres columnas de cada lámina están a la misma escala.

La base local no tiene ningún pesaje compartido entre depósitos. Para QA-TB-006, el arnés clona, dentro de la transacción, la entrada del ciclo `2026T00018`, con otro depósito y el mismo par de pesajes. Así salen dos depósitos con un solo pesaje, y la transacción se revierte después de generar el PDF.

**Texto.** [`fase-1/comparacion-texto.txt`](fase-1/comparacion-texto.txt) compara `pdftotext -layout` de antes y después. En las nueve muestras salen las mismas cifras, fechas y horas. Solo cambian los rótulos y el orden:

- «ORDEN DE PESO No.:» pasa a «N.º»;
- «Nit/C.C.:» pasa a «Nit / C.C.»;
- «P. MANIFIESTO» pasa a «Peso manifiesto»;
- «Kg» y «Kilogramos» pasan a «kg»;
- «Can» pasa a «CANT.»;
- los títulos llevan letras espaciadas.

Los montos se muestran como en el modelo: «$ 25.000» en lugar de «25.000,00», sin decimales (COP, `DEC-082`). Las cantidades del recibo pasan de «1,00» a «1».

| Caso | Muestra (base local) | Lámina (modelo · antes · después) | Resultado |
| --- | --- | --- | --- |
| QA-TB-001 | `2026T00021`, ingreso con primer pesaje, tara calculada, manifiesto, observaciones y recibo: el ciclo del modelo | [lámina](fase-1/laminas/qa-tb-001-modelo-con-recibo.png) | PASA: como el modelo |
| QA-TB-002 | El mismo, sin «Incluir recibo» | [lámina](fase-1/laminas/qa-tb-002-sin-recibo.png) | PASA: sin el bloque del recibo |
| QA-TB-003 | `2026T00018`, ingreso con repesaje y tara real | [lámina](fase-1/laminas/qa-tb-003-repesaje-tara-real.png) | PASA: bloque «REPESAJE» y, en él, «Tara (real)» y «Peso manifiesto» |
| QA-TB-004 | `2026T00022`, salida (primero el vehículo vacío) con dos productos | [lámina](fase-1/laminas/qa-tb-004-salida.png) | PASA: «Peso tara» en «ENTRADA», «Peso bruto» en «REPESAJE»; peso de la mercancía de 500 kg, por diferencia |
| QA-TB-005 | `2026T00017`, solo báscula | [lámina](fase-1/laminas/qa-tb-005-solo-bascula.png) | PASA: sin mercancía ni peso de mercancía; «Tara (real) · Sin dato», como hoy |
| QA-TB-006 | `2026T00018` con un segundo depósito en el mismo pesaje | [lámina](fase-1/laminas/qa-tb-006-neto-compartido.png) | PASA: bajo el recuadro del peso, la línea pequeña «Pesaje compartido por 2 depósitos · neto del camión 17.900 kg» |
| QA-TB-007 | `2026T00003`, ingreso con un contenedor y dos productos | [lámina](fase-1/laminas/qa-tb-007-unidades-dos-productos.png) | PASA: «UNIDAD(ES) DE CARGA CONTENEDOR QAIC05» bajo la placa; dos filas de mercancía |
| QA-TB-008 | `2026T00021`, solo la sección «Tara» | [lámina](fase-1/laminas/qa-tb-008-solo-tara.png) | PASA: sin «ENTRADA»; «Tara (calculada)» y «Peso manifiesto» en un bloque sin título, con raya |
| Extra | `2026T00002`, recibo en $0 (entrada duplicada) | [lámina](fase-1/laminas/extra-cobro-convenio.png) | Informativo: «$ 0» |

Los PDF y su texto están en [`fase-1/antes/`](fase-1/antes/) y [`fase-1/despues/`](fase-1/despues/).

**Variantes sin modelo (D14).**

- El repesaje es otro bloque con título, igual a «ENTRADA».
- «Tara (real)» o «Tara (calculada)» y «Peso manifiesto» son filas del último bloque de pesaje. Si solo se eligió «Tara», van en un bloque sin título, que empieza con una raya, como el de la placa y el del recibo del modelo.
- En la salida, los rótulos de hoy («Peso tara», «Peso bruto») van dentro de los bloques.
- Las unidades de carga ocupan una línea bajo el recuadro de la placa.
- «Según manifiesto» y el neto compartido son líneas pequeñas bajo el recuadro del peso.
- La factura, cuando tiene número, va en una línea «FACTURA» al inicio del recibo.
- El cobro en $0 por convenio conserva su leyenda bajo «VALOR TOTAL».

**Diferencias con el modelo.**

- **Pesos de letra:** Inter llega en 400, 600 y 700, de `bf61eac` (D12). El 800 del modelo se dibuja en 700 y el 500 en 400 (decisión del usuario del 2026-11-28, sin descargar fuentes).
- **Cifras tabulares:** el tiquete no usa las cifras tabulares del modelo (`tnum`) ni las alternativas contextuales de Inter (`calt`), que cambian el guion y los dos puntos entre cifras. Con ellas, `pdftotext` perdía cifras, el guion del NIT y los dos puntos de la hora: sus glifos no traen el mapa Unicode.
- **Datos:** el nombre, la dirección y la ciudad de la empresa salen de los parámetros `COMPANY_*` tal como están en la base local, en mayúsculas.
