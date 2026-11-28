# Plan cerrado — Fase 2 · Encabezado y pie del cliente en los demás PDF

> **Fecha:** 28 de noviembre de 2026. **Estado:** Aprobado por el usuario el 2026-11-28 («Apruebo y lanza»), con las respuestas de §9 en D13 a D17. **Ejecutado** el 2026-11-28: fase 1 (BE `1b398c7`), fase 2 (BE `c711aac`) y fase 3 (docs); fusionado en `fase-2` (BE `2bbfdff`). Casos en [`qa/casos-qa2-pdf-encabezado-pie-2026-11-28.md`](../../qa/casos-qa2-pdf-encabezado-pie-2026-11-28.md); notas de ejecución en §10.
> **Origen:** pedido del usuario del 2026-11-28: «Para los siguientes documentos: Reporte diario de facturación de báscula, Factura, Novedad de bodega (daños, faltantes, sobrantes), Diario de ingresos, Diario de salidas, Movimientos por depósito e Inventario nacionalizado. Modificar el header y el footer para que todos los documentos queden uniformes, debe ser el mismo header y footer de los documentos que acabamos de rediseñar». Los documentos rediseñados son los del plan [`plan-cerrado-f2-formatos-pdf-cliente-2026-11-27.md`](plan-cerrado-f2-formatos-pdf-cliente-2026-11-27.md) (`PCL/`), ejecutado y fusionado en `fase-2` (BE `49d34f9`).
> **Base:** BE `fase-2` `49d34f9` · docs `main` `ec8d270`.
> **Alcance:** backend y docs. Solo el encabezado y el pie de siete PDF; el contenido de cada uno no cambia. Sin cambios de contrato, de frontend ni de base de datos. El tiquete de pesaje (`B/Wms.Application/Weighbridge/Common/Services/WeighbridgeTicketPdfService.cs`) no está en la lista y no cambia.
> **Rutas:** relativas a `code_workspace/`. Prefijos: `B/` = `Backend/wms-api/`; `BA/` = `B/Wms.Application/`; `V2/` = `BA/ForeignTrade/Common/Services/Pdf/V2/`; `D/` = `docs/`; `PCL/` = el plan de los formatos del cliente.

---

## 0. Instrucciones para el ejecutor

1. **Lecturas mínimas:** `AGENTS.md` del backend, `D/procesos/flujo-de-trabajo-agentes.md`, `D/contexto/decisiones.md` `DEC-060` §7 y `DEC-082`, `PCL/` D3 a D7 y §10, y este plan.
2. **Ramas y git:** `f2/pdf-encabezado-pie` en BE, desde `fase-2`. Commit y push al cerrar cada fase, con el mensaje de §7. Al cerrar la última fase, fusión en `fase-2` con `--no-ff` y push. Sin `push --force`. Para borrar, `rm`.
3. **Una fase por turno** (`AGENTS.md`): al cerrar cada una, compuertas, commit, estado en este plan (§4) y en la matriz, y reporte.
4. **Líneas citadas:** son de la base. Confírmalas con grep; si el código no coincide, pregunta en un solo mensaje.
5. **Verificación:** cada PDF antes y después, con su captura; el cuerpo del documento (todo lo que no es encabezado ni pie) debe tener el mismo texto con `pdftotext`. Las etiquetas, el PDF del depósito y la guía de `PCL/` deben salir idénticos tras mover las piezas comunes (D2). Si las contraseñas locales no funcionan, por API con un token de las pruebas de integración o con una prueba temporal que no se sube. Evidencias en `D/planes/sprint-11/evidencias-pdf-encabezado-pie/`.

---

## 1. Decisiones

### 1.1 Del usuario

| # | Decisión | Fuente |
| --- | --- | --- |
| D1 | **Los siete documentos llevan el encabezado y el pie de los formatos del cliente** (`PCL/` D5 y D6): el reporte diario de facturación de báscula, la factura, la novedad de bodega, el diario de ingresos, el diario de salidas, el informe de movimientos por depósito y el inventario nacionalizado | Usuario, 2026-11-28 |
| D13 | **Cambio directo, sin parámetro:** los siete documentos no tienen un formato legacy elegible (`DEC-060` §7) y solo cambian el encabezado y el pie | Usuario, 2026-11-28 (recomendación de P1) |
| D14 | **Sale del encabezado el bloque de datos de la empresa** (D5): el nombre y el NIT están en el logotipo, y la dirección, el teléfono y el correo en la banda naranja | Usuario, 2026-11-28 (recomendación de P2) |
| D15 | **Barlow solo en el encabezado y el pie;** el cuerpo de cada documento conserva su fuente de hoy, para no mover el ancho de las tablas | Usuario, 2026-11-28 (recomendación de P3) |
| D16 | **Dato en rojo:** el número de la factura, y el número del depósito en la novedad y en movimientos; los reportes sin número propio llevan solo su título en `#0F172A`. Ninguno lleva código de barras | Usuario, 2026-11-28 (recomendación de P4) |
| D17 | **Los totales de la facturación diaria** pasan del encabezado al inicio del contenido, una sola vez | Usuario, 2026-11-28 (recomendación de P5) |

### 1.2 Piezas comunes

| # | Decisión | Base |
| --- | --- | --- |
| D2 | **El encabezado y el pie pasan a una ubicación común.** Hoy viven en `V2/V2DocumentHeader.cs` (`Client`, `ClientLogo`, `ClientNumberWithBarcode…`) y `V2/V2DocumentFooter.cs` (`Client`, `ClientPageNumber`), con su estilo (`V2/V2Style.cs`) y su fuente (`V2/V2Fonts.cs`), en el espacio de Comercio Exterior. Se mueven a `BA/Common/Pdf/` (`ClientDocumentHeader`, `ClientDocumentFooter`, `ClientPdfStyle`, `ClientPdfFonts`), sin cambiar lo que dibujan; los renderers de `PCL/` los usan desde ahí. La etiqueta, el PDF del depósito y la guía salen idénticos | `PCL/` D5, D6 |
| D3 | **Encabezado** (`PCL/` D5): logotipo del cliente a la izquierda (260 × 46 px; trae «BODEGAS ASOCIADAS LTDA.», el NIT y «DEPÓSITO HABILITADO COD. 22080») y, a la derecha, el bloque de cada documento (D6); debajo, la raya `#CBD5E1`. Se repite en cada página | `PCL/` D5 |
| D4 | **Pie** (`PCL/` D6): una línea gris con el texto de cada documento a la izquierda (D7) y «Página X de Y» a la derecha; debajo, la banda naranja `#FFA500` de ancho completo con `CompanyInfo.FooterAddressLine` y `FooterEmailLine` (CHG-84), en Barlow. Se repite en cada página. Para que la banda ocupe todo el ancho, la página no lleva margen horizontal y el contenido lo pone por dentro, como en `PCL/` | `PCL/` D6, D17 |
| D5 | **Sale del encabezado el bloque de datos de la empresa** (nombre, NIT, dirección, teléfono y correo) que hoy traen la factura, la facturación diaria y los diarios de ingresos y salidas: el nombre y el NIT están en el logotipo, y la dirección, el teléfono y el correo en la banda naranja | `BA/Billing/Common/Services/InvoicePdfService.cs:77-81`; `BA/Weighbridge/Common/Services/DailyBillingPdfService.cs:36-41`; `BA/Warehouse/Common/Services/DailyIncomingGoodsPdfService.cs:61-67`; D14 |

### 1.3 Encabezado y pie de cada documento

El bloque derecho del encabezado sigue el patrón del cliente: un rótulo en mayúscula pequeña (`#475569`), el dato principal y, debajo, las líneas de hoy del documento. Donde hay un número propio del documento, va en rojo `#DC2626` como el número del depósito (D16).

| # | Documento | Bloque derecho del encabezado | Pie: texto de la izquierda |
| --- | --- | --- | --- |
| D6 | **Factura** (`BA/Billing/Common/Services/InvoicePdfService.cs:69-97`, carta vertical) | «FACTURA NO.» y el número en rojo (o «PENDIENTE»); debajo, Fecha, Estado y Vence, como hoy | La leyenda de hoy, `DocumentLegends.InternalInvoice` (`:311`) |
| D7 | **Novedad de bodega** (`BA/Warehouse/Novelties/Services/WarehouseNoveltyPdfService.cs:69-80`, carta vertical) | «REPORTE DE MERCANCÍAS · DEPÓSITO NO.» y el número del depósito en rojo; debajo, la fecha y las horas de inicio y fin (hoy en una fila de cinco datos) | El aviso de hoy, «Bodegas Asociadas no se hace responsable…» (`:43-45`, `:134`). La marca de agua «ANULADA» se queda |
| D8 | **Movimientos por depósito** (`BA/Warehouse/Common/Services/WarehouseMovementsPdfService.cs:52-73` y `:225-236`, carta vertical) | «INFORME DE MOVIMIENTOS · DEPÓSITO NO.» y el número del depósito en rojo. Hoy el logotipo, el título y el pie van dentro del contenido (solo al principio y al final): pasan al encabezado y al pie de cada página | «Generado el …», hoy al final del contenido. La dirección y el correo que hoy van ahí pasan a la banda (D4) |
| D9 | **Facturación diaria de báscula** (`BA/Weighbridge/Common/Services/DailyBillingPdfService.cs:30-49` y `:179-185`, carta horizontal) | «REPORTE DE FACTURACIÓN DIARIA» y la fecha del reporte; debajo, «Generado: …». Los recuadros de totales (`:52-60`) pasan del encabezado al inicio del contenido, para no repetirse en cada página (D17) | «Generado el …» |
| D10 | **Diario de ingresos** (`BA/Warehouse/Common/Services/DailyIncomingGoodsPdfService.cs:47-90` y `:144-156`, carta horizontal) | «INFORME DIARIO DE MERCANCÍAS INGRESADAS»; debajo, el período, la modalidad y «Generado: …», como hoy | «Impreso: …», como hoy |
| D11 | **Diario de salidas** (`BA/Warehouse/Common/Services/DailyOutgoingGoodsPdfService.cs:43-92` y `:177-189`, carta horizontal) | «INFORME DIARIO DE SALIDA DE MERCANCÍA»; debajo, el período, el cliente y la mercancía filtrados y «Generado: …», como hoy | «Impreso: …», como hoy |
| D12 | **Inventario nacionalizado** (`BA/Reports/NationalizedInventory/NationalizedInventoryPdfService.cs:43-58` y `:89-95`, carta horizontal) | El título de hoy y, debajo, el rango de levantes y la fecha y hora. Hoy el logotipo y el título van dentro del contenido: pasan al encabezado de cada página. Las firmas del final se quedan | «Generado el …» |

**Lo que no cambia:** el tamaño y la orientación de cada documento, el contenido y sus tablas, la fuente del cuerpo (D15), los números en es-CO (`DEC-082`) y las fechas que ya imprime cada uno.

---

## 2. Contrato

Ningún contrato cambia.

---

## 3. Archivos que se tocan

- `BA/Common/Pdf/` (nuevo): las piezas de D2. `V2/V2DocumentHeader.cs`, `V2DocumentFooter.cs`, `V2Style.cs` y `V2Fonts.cs` se borran o quedan como lo que siga siendo propio de Comercio Exterior; los renderers de `V2/` y los de las etiquetas usan las piezas nuevas.
- Los siete servicios de §1.3.
- Pruebas: una por documento que compruebe el encabezado (rótulo y dato), el pie (texto, página y banda con los datos de `CompanyInfo`) y que el cuerpo no cambie; las pruebas de `PCL/` siguen en verde sin cambios de lo que esperan.

**Docs:** este plan, `DEC-060` §7 (el encabezado y el pie del cliente valen para todos los PDF salvo el tiquete de pesaje), `D/contexto/estado.md`, `D/planes/README.md`, la matriz y los casos en `D/qa/`.

---

## 4. Fases

| Fase | Repo | Contenido | Cierre | Estado |
| --- | --- | --- | --- | --- |
| 1 | BE | D2 a D5; D6, D7 y D8: piezas comunes y los tres documentos en carta vertical | Compuertas BE; QA-EP-001 a 004 en PASA | Hecha el 2026-11-28: BE `1b398c7` en `f2/pdf-encabezado-pie`, con push. Las piezas en `BA/Common/Pdf/`; los 109 PDF V2 iguales (solo cambia la hora de «impreso el»); el cuerpo de las facturas, las novedades y los movimientos, igual; sin cambios de páginas. `Wms.Tests` 2586 → 2594 (guardia 29), integración 917 → 917, `has-pending-model-changes` limpio. QA-EP-001 a 004 en PASA ([evidencias](evidencias-pdf-encabezado-pie/README.md)) |
| 2 | BE | D9 a D12: los cuatro documentos en carta horizontal | Compuertas BE; QA-EP-005 a 008 en PASA | Hecha el 2026-11-28: BE `c711aac` en `f2/pdf-encabezado-pie`, con push. `ClientHeaderBlock.TitleOnly`: sin rótulo y con el título en `#0F172A` (D16); los 178 PDF de la fase 1, con el mismo texto. Los recuadros de la facturación diaria, una vez al inicio del contenido (D17); el inventario nacionalizado recibe los datos de la empresa para la banda. El cuerpo de los 21 PDF de la base local, igual; tres reportes de varias hojas ganan una (R2). `Wms.Tests` 2594 → 2602 (guardia 29), integración 917 → 917, `has-pending-model-changes` limpio. QA-EP-005 a 008 en PASA ([evidencias](evidencias-pdf-encabezado-pie/README.md)) |
| 3 | BE y docs | Casos a `D/qa/`; `DEC-060`, estado; fusión de `f2/pdf-encabezado-pie` en `fase-2` | QA-EP-009 en PASA; fusión con push | Hecha el 2026-11-28: `f2/pdf-encabezado-pie` fusionada en `fase-2` con `--no-ff` (BE `2bbfdff`), con push. Compuertas sobre `fase-2` después de la fusión: build sin errores; `Wms.Tests` 2586 → 2602 (guardia 29 → 29); integración 917 → 917; `has-pending-model-changes` limpio. QA-EP-009 en PASA: los diez PDF con el mismo logotipo, la misma raya y la misma banda ([evidencias](evidencias-pdf-encabezado-pie/README.md)). Casos QA-EP-001 a 009 en `D/qa/`; `DEC-060` §7, `estado.md`, la matriz y `planes/README.md` al día |

---

## 5. Casos QA

| Caso | Pasos | Resultado esperado |
| --- | --- | --- |
| QA-EP-001 | Etiqueta, PDF del depósito y guía (`V2`) antes y después de la fase 1 | Idénticos en texto e imagen (D2) |
| QA-EP-002 | Factura con número y una sin número | Encabezado y pie del cliente; «FACTURA NO.» con el número en rojo o «PENDIENTE»; la leyenda interna en el pie; sin el bloque de datos de la empresa |
| QA-EP-003 | Novedad de bodega, normal y anulada | Encabezado con el depósito en rojo; el aviso en el pie; «ANULADA» en la anulada |
| QA-EP-004 | Movimientos de un depósito con dos o más páginas | Encabezado y pie en cada página; el cuerpo, igual que antes |
| QA-EP-005 | Facturación diaria de báscula de un día con operaciones | Encabezado y pie del cliente en horizontal; los totales al inicio del contenido, una vez |
| QA-EP-006 | Diario de ingresos con varias páginas | Período, modalidad y «Generado» en el encabezado de cada página |
| QA-EP-007 | Diario de salidas con filtros de cliente y mercancía | Los filtros en el encabezado |
| QA-EP-008 | Inventario nacionalizado con varias páginas | Encabezado en cada página; las firmas al final |
| QA-EP-009 | Revisión de los siete documentos juntos | Mismo encabezado y pie que la etiqueta, el PDF del depósito y la guía |

---

## 6. Compuertas de cada fase

- `dotnet build Wms.sln` sin errores; `dotnet test Wms.Tests` (con `NumberCultureGuardTests`) y `dotnet test Wms.IntegrationTests` en verde, con las cifras antes y después; `dotnet ef migrations has-pending-model-changes` limpio.
- PDF y capturas antes y después de cada documento de la fase.

---

## 7. Commits

| Fase | Repo | Mensaje |
| --- | --- | --- |
| 1 | BE | `feat(pdf): encabezado y pie del cliente en factura, novedad y movimientos (DEC-060)` |
| 2 | BE | `feat(pdf): encabezado y pie del cliente en los reportes horizontales (DEC-060)` |
| 3 | docs | `docs(pdf): encabezado y pie del cliente en todos los PDF; DEC-060` |

Fusión: `f2/pdf-encabezado-pie` en `fase-2`, con `--no-ff`, al cerrar la fase 3.

---

## 8. Riesgos

| # | Riesgo | Mitigación |
| --- | --- | --- |
| R1 | Quitar el margen horizontal de la página (D4) cambia el ancho útil de las tablas | El contenido conserva su margen de hoy por dentro; el cuerpo se compara con `pdftotext` antes y después |
| R2 | El encabezado del cliente es más alto que el de hoy y empuja el contenido a más páginas | Se acepta; los casos con varias páginas lo muestran (QA-EP-004, 006, 008) |
| R3 | Mover las piezas comunes cambia la etiqueta, el PDF del depósito o la guía | QA-EP-001 los compara antes y después |

---

## 9. Preguntas pendientes

Ninguna. P1 a P5 se respondieron el 2026-11-28 con las recomendaciones («Acepto todas»): D13 a D17.

---

## 10. Notas de ejecución

Decisiones de dibujo que tomaron las fases 1 y 2 sin cambiar ninguna `Dn`, para que el usuario las revise en su QA. El detalle y las imágenes están en el [README de evidencias](evidencias-pdf-encabezado-pie/README.md), «Decisiones de dibujo» de cada fase.

**Comunes**
- **Piezas comunes (D2)** en `BA/Common/Pdf/`: `ClientPdfFonts` (Barlow embebida, registrada en `Program.cs`), `ClientPdfAssets` (el logotipo del cliente), `ClientPdfStyle` (colores, medidas y la página), `ClientDocumentHeader` con `ClientHeaderBlock` y `ClientDocumentFooter`. En `V2/` quedan `V2Style.StatusColor` y `V2DocumentHeader` con los bloques que llevan Code 128.
- **Bloque del encabezado:** el rótulo y el número con las medidas del bloque del depósito (`PCL/` D5); las líneas de debajo, a 9 pt en `#334155`, en Barlow aunque la página tenga otra fuente (D15). Cada servicio expone un `HeaderBlock(...)` público y estático, que prueba `Wms.Tests/Common/ClientHeaderFooterPdfTests.cs`.
- **Márgenes:** la página no lleva margen horizontal ni inferior, para que la banda llegue a los bordes; el encabezado y el contenido conservan por dentro el margen horizontal de hoy (30 pt en los verticales; 20 pt en la facturación diaria y los diarios; 25 pt en el inventario nacionalizado) y el margen superior de hoy. El contenido empieza 9 pt bajo la raya.

**Factura, novedad y movimientos (fase 1)**
- «PENDIENTE» va en el lugar y el estilo del número de la factura, en rojo (QA-EP-002).
- La novedad junta en dos líneas los cinco datos de su fila de hoy, con sus rótulos: «Día · Mes · Año» y «Hora inicio · Hora fin».
- La novedad recibe los datos de la empresa para la banda: `GetNoveltyPdfHandler` pide `ICompanyInfoProvider`.

**Reportes horizontales (fase 2)**
- `ClientHeaderBlock.TitleOnly`: sin rótulo y con el título en el lugar y el tamaño del número (13,5 pt), sin negrita, en `#0F172A` (D16). «Generado» deja la cursiva que tenía.
- En la facturación diaria, la raya gris que separaba los recuadros de la tabla sigue debajo de los recuadros (D17).
- El inventario nacionalizado recibe los datos de la empresa para la banda: `NationalizedInventoryPdfService` pide `ICompanyInfoProvider` y su método pasa a `GenerateAsync`.
- Los cuatro reportes ya no usan `logo_wms.png`; el archivo sigue, porque lo usan los legacy (`LegacyPdfAssets`).
- Tres reportes de varias hojas ganan una por el encabezado más alto (R2, aceptado): ingresos, salidas e inventario nacionalizado, 4 → 5 con los datos repetidos de la prueba.

**Fase 3**
- QA-EP-009 con el código de `fase-2` después de la fusión: los diez documentos juntos en una lámina, con las medidas del encabezado y del pie comparadas en cada uno (`evidencias-pdf-encabezado-pie/fase-3/`).
