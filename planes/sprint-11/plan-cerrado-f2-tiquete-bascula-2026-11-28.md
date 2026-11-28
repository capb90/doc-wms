# Plan cerrado — Fase 2 · Rediseño del tiquete de báscula (80 mm)

> **Fecha:** 28 de noviembre de 2026. **Estado:** Aprobado por el usuario el 2026-11-28 («Apruebo»), con las respuestas de §9 en D12 a D15. **Ejecutado** el 2026-11-28: fase 1 (BE `35bb822`) y fase 2 (docs); fusionado en `fase-2` (BE `1e41b42`). Casos en [`qa/casos-qa2-tiquete-bascula-2026-11-28.md`](../../qa/casos-qa2-tiquete-bascula-2026-11-28.md); notas de ejecución en §10.
> **Origen:** pedido del usuario del 2026-11-28: «El ticket de báscula también se debe rediseñar, este es el modelo que se debe implementar `docs/planes/sprint-11/qa-manual/modelo-ticket`». El modelo (`MT/`) trae una imagen (`Ticket báscula · 80 mm@1x.png`) y el diseño (`Main.dc.html`, 302 px de ancho, fuente Inter, blanco y negro) de un ingreso con su primer pesaje, tara calculada, peso de manifiesto y recibo.
> **Base:** BE `fase-2` `49d34f9` · docs `main` `686e452`; remedida en la fase 1 sobre BE `fase-2` `2bbfdff` (2026-11-28): `BW/WeighbridgeTicketPdfService.cs` y `BW/TicketSections.cs` no cambiaron y las líneas citadas siguen, salvo el número de orden, que está en `:271` (decía `:269`). El plan de encabezado y pie del cliente (`EP/`, `plan-cerrado-f2-pdf-encabezado-pie-2026-11-28.md`) está en ejecución y deja fuera el tiquete (`EP/` §Alcance); este plan va después de él (D15).
> **Alcance:** backend y docs. Solo el dibujo del tiquete (`BW/WeighbridgeTicketPdfService.cs`); sus datos, sus secciones elegibles y sus reglas no cambian. Sin cambios de contrato, de frontend ni de base de datos.
> **Rutas:** relativas a `code_workspace/`. Prefijos: `B/` = `Backend/wms-api/`; `BA/` = `B/Wms.Application/`; `BW/` = `BA/Weighbridge/Common/Services/`; `D/` = `docs/`; `MT/` = `D/planes/sprint-11/qa-manual/modelo-ticket/`.

---

## 0. Instrucciones para el ejecutor

1. **Lecturas mínimas:** `AGENTS.md` del backend, `D/procesos/flujo-de-trabajo-agentes.md`, `D/contexto/decisiones.md` `DEC-082`, `BW/WeighbridgeTicketPdfService.cs` y `BW/TicketSections.cs` completos, el modelo de `MT/` y este plan.
2. **Cuándo:** después de fusionar en `fase-2` el plan `EP/` (D15).
3. **Ramas y git:** `f2/tiquete-bascula` en BE, desde `fase-2`. Commit y push al cerrar cada fase, con el mensaje de §7. Al cerrar la fase 2, fusión en `fase-2` con `--no-ff` y push. Sin `push --force`.
4. **Una fase por turno** (`AGENTS.md`).
5. **Líneas citadas:** son de la base. Confírmalas con grep; si el código no coincide, pregunta en un solo mensaje.
6. **Verificación:** el tiquete de cada variante de §5 antes y después, con su captura junto al modelo; el texto con `pdftotext` debe traer los mismos datos que antes (cambian rótulos y orden, no valores). Si las contraseñas locales no funcionan, por API con un token de las pruebas de integración o con una prueba temporal que no se sube. Evidencias en `D/planes/sprint-11/evidencias-tiquete-bascula/`.

---

## 1. Decisiones

### 1.1 Del usuario

| # | Decisión | Fuente |
| --- | --- | --- |
| D1 | **El tiquete de báscula se dibuja como el modelo de `MT/`**, con sus medidas, pesos de letra, recuadros y rayas, en blanco y negro | Usuario, 2026-11-28 |
| D12 | **Fuente Inter**, como el modelo, recuperada del historial de git (BE `bf61eac`: Inter 4.1, regular, semibold y bold, con su licencia OFL), sin descarga, y embebida solo para el tiquete | Usuario, 2026-11-28 (recomendación de P1) |
| D13 | **Cambio directo, sin parámetro:** el tiquete nuevo reemplaza al de hoy | Usuario, 2026-11-28 (recomendación de P2) |
| D14 | **Variantes sin modelo, con los mismos patrones:** el repesaje como otro bloque igual a «ENTRADA» con su título; «Tara (real)» o «Tara (calculada)» como fila; en la salida, los rótulos de hoy dentro del bloque; las unidades de carga como una línea bajo el recuadro de la placa; el neto compartido y «según manifiesto» como una línea pequeña bajo el recuadro del peso; cada producto, una fila de la tabla | Usuario, 2026-11-28 (recomendación de P3) |
| D15 | **Orden:** después de fusionar en `fase-2` el plan de encabezado y pie (`EP/`), para no tocar a la vez el registro de las fuentes | Usuario, 2026-11-28 (recomendación de P4) |

### 1.2 Lo que no cambia

| # | Decisión | Base |
| --- | --- | --- |
| D2 | **Datos y reglas de hoy:** las secciones elegibles al imprimir (Entrada, Tara, Repesaje; `BW/TicketSections.cs:8-18`), el recibo opcional («Incluir recibo», `BW/WeighbridgeTicketPdfService.cs:386-387`), el número de orden de la entrada o del ciclo (`:271`), el peso de la mercancía según la categoría (`:361-366`), la línea del neto compartido entre depósitos (`:378-383`), las observaciones (`:389-397`) y la leyenda `DocumentLegends.WeighbridgeTicket` (`:401`), que es la misma del modelo. Ancho de 80 mm en rollo continuo (`:30`, `:256`). Números en es-CO (`DEC-082`) | `BW/WeighbridgeTicketPdfService.cs` |

### 1.3 Dibujo (del modelo)

| # | Decisión | Base |
| --- | --- | --- |
| D3 | **Encabezado de texto, sin logotipo:** nombre de la empresa en negrita grande, y debajo NIT, dirección, «ciudad · Tel. teléfono» y correo, centrados, de `CompanyInfo` (hoy `:263-268`, una línea por dato) | `MT/` |
| D4 | **Recuadro de la orden:** borde negro con «ORDEN DE PESO», «N.º {número}» en negrita grande y, separada por una raya, «FECHA dd/MM/yyyy» | `MT/` |
| D5 | **Bloques con título:** cada bloque lleva su título en mayúscula espaciada seguido de una raya hasta el borde («CLIENTE», «MERCANCÍA», «ENTRADA», «OBSERVACIONES»). Cliente: nombre en negrita y las filas Nit / C.C., Dirección y Teléfono en dos columnas | `MT/` |
| D6 | **Vehículo:** recuadro «PLACA» con la placa en negrita grande a la izquierda; a la derecha, «CONDUCTOR» con su nombre en negrita e «INGRESO» con fecha y hora | `MT/` |
| D7 | **Mercancía:** tabla Descripción · Empaque · Cant., con la descripción y la cantidad en negrita, una fila por producto | `MT/` |
| D8 | **Pesajes:** el bloque «ENTRADA» con fecha y hora y las filas rótulo-valor separadas por rayas finas (Peso bruto, Tara, Peso manifiesto), el valor en negrita y alineado a la derecha | `MT/` |
| D9 | **Peso de la mercancía:** recuadro de borde negro con «PESO MERCANCÍA» y el peso en negrita grande con «kg» | `MT/` |
| D10 | **Recibo:** tabla Descripción · Cant. · Total y, bajo una raya gruesa, «VALOR TOTAL» con el total en negrita grande | `MT/` |
| D11 | **Pie:** raya punteada y la leyenda interna centrada, en dos líneas | `MT/` |

---

## 2. Contrato

Ningún contrato cambia.

---

## 3. Archivos que se tocan

- `BW/WeighbridgeTicketPdfService.cs` (dibujo). Sus reglas puras (`BW/TicketSections.cs`, `BW/SharedNetSplit.cs`) no cambian.
- Fuente Inter (D12), en `BA/Common/Resources/Fonts/` y su registro (que `EP/` deja en `BA/Common/Pdf/`).
- Pruebas: las del tiquete que esperen los rótulos de hoy («ORDEN DE PESO No.:», «Cliente:», «PESO MERCANCÍA:»…) se ajustan a los del modelo; una prueba por variante de §5.

**Docs:** este plan, `D/contexto/estado.md`, `D/planes/README.md`, la matriz y los casos en `D/qa/`.

---

## 4. Fases

| Fase | Repo | Contenido | Cierre | Estado |
| --- | --- | --- | --- | --- |
| 1 | BE | D1 a D14: el tiquete nuevo en todas sus variantes | Compuertas BE; QA-TB-001 a 008 en PASA | Hecha el 2026-11-28: BE `35bb822` en `f2/tiquete-bascula`, con push. `Wms.Tests` 2602 → 2616 (guardia 29 → 29), integración 917 → 917, `has-pending-model-changes` limpio; QA-TB-001 a 008 en PASA, con los mismos valores antes y después ([evidencias](evidencias-tiquete-bascula/README.md)). Inter en 400, 600 y 700: el 800 y el 500 del modelo se dibujan en 700 y 400 (usuario, 2026-11-28); sin cifras tabulares ni alternativas contextuales, que rompían el texto del PDF |
| 2 | BE y docs | Casos a `D/qa/`; estado; fusión de `f2/tiquete-bascula` en `fase-2` | Fusión con push | Hecha el 2026-11-28: `f2/tiquete-bascula` fusionada en `fase-2` con `--no-ff` (BE `1e41b42`), con push; `fase-2` no había avanzado desde `2bbfdff`. Compuertas sobre `fase-2` después de la fusión: build sin errores; `Wms.Tests` 2602 → 2616 (guardia 29 → 29); integración 917 → 917; `has-pending-model-changes` limpio. Casos QA-TB-001 a 008 en [`D/qa/casos-qa2-tiquete-bascula-2026-11-28.md`](../../qa/casos-qa2-tiquete-bascula-2026-11-28.md); `DEC-060` §7 y `D/contexto/estado.md` al día; notas en §10. La impresión térmica real (R1), un pesaje compartido real (QA-TB-006) y el tiquete desde el frontend quedan para la QA del usuario |

---

## 5. Casos QA

| Caso | Variante | Resultado esperado |
| --- | --- | --- |
| QA-TB-001 | Ingreso con primer pesaje, tara calculada, peso de manifiesto y recibo (el del modelo) | Como `MT/` |
| QA-TB-002 | El mismo sin «Incluir recibo» | Sin el bloque del recibo |
| QA-TB-003 | Ingreso con repesaje y tara real | El bloque «REPESAJE» y «Tara (real)» (D14) |
| QA-TB-004 | Salida (primer pesaje con el vehículo vacío) | Los rótulos de la salida y el peso de la mercancía por diferencia de pesajes |
| QA-TB-005 | Solo báscula | Sin peso de mercancía, como hoy |
| QA-TB-006 | Un pesaje para varios depósitos | La línea del neto compartido (D14) |
| QA-TB-007 | Ingreso con unidades de carga y dos productos | Las unidades junto a la placa y dos filas de mercancía (D14) |
| QA-TB-008 | Solo la sección «Tara» elegida | Solo esa sección, como hoy |

---

## 6. Compuertas de cada fase

- `dotnet build Wms.sln` sin errores; `dotnet test Wms.Tests` (con `NumberCultureGuardTests`) y `dotnet test Wms.IntegrationTests` en verde, con las cifras antes y después; `dotnet ef migrations has-pending-model-changes` limpio.
- PDF y capturas de las variantes de §5 junto al modelo.

---

## 7. Commits

| Fase | Repo | Mensaje |
| --- | --- | --- |
| 1 | BE | `feat(pdf): tiquete de báscula con el modelo del cliente (F03)` |
| 2 | docs | `docs(pdf): tiquete de báscula rediseñado` |

Fusión: `f2/tiquete-bascula` en `fase-2`, con `--no-ff`, al cerrar la fase 2.

---

## 8. Riesgos

| # | Riesgo | Mitigación |
| --- | --- | --- |
| R1 | Las rayas finas y la letra pequeña se pierden en la impresora térmica | QA del usuario con una impresión real (fase 2) |
| R2 | El tiquete queda más largo que el de hoy | Se acepta: es rollo continuo |
| R3 | Una variante sin modelo queda distinta de lo que espera el cliente | D14 y capturas de cada variante en la QA |

---

## 9. Preguntas pendientes

Ninguna. P1 a P4 se respondieron el 2026-11-28 con las recomendaciones: D12 a D15.

---

## 10. Notas de ejecución

Decisiones de dibujo que tomó la fase 1 sin cambiar ninguna `Dn`, para que el usuario las revise en su QA. El detalle y las láminas están en el [README de evidencias](evidencias-tiquete-bascula/README.md).

**Código**
- **Dónde está:** `BW/WeighbridgeTicketDocument.cs`, nuevo, con los datos puros (`WeighbridgeTicketData` y los registros `Ticket*`), las reglas puras del dibujo (`WeighingBlocks`, `WeightNotes`, `MerchandiseRow`, `CompanyLines`, `LegendLines`, `Kg`, `Money`) y el dibujo con QuestPDF. `BW/WeighbridgeTicketPdfService.cs` solo arma los datos con las reglas de antes (D2). `TicketSections.MerchandiseLine` ya no lo usa producción, pero se conserva: `BW/TicketSections.cs` no cambia (§3).
- **Inter (D12):** `Inter-{Regular,SemiBold,Bold}.ttf` e `Inter-OFL.txt`, de `bf61eac`, en `BA/Common/Resources/Fonts/`; registradas con Barlow en `ClientPdfFonts.Files`, con la familia `ClientPdfFonts.Inter`. `PdfV2LabelTests.Fonts_AreEmbedded_BarlowAndTheTicketInter` espera los siete archivos.
- **Pruebas:** `Wms.Tests/Weighbridge/WeighbridgeTicketDocumentTests.cs`, 14 nuevas, sobre las reglas puras del dibujo.

**Diferencias con el modelo**
- **Pesos de letra:** el 800 del modelo se dibuja en 700 y el 500 en 400, porque Inter llega en 400, 600 y 700 (usuario, 2026-11-28, sin descargar fuentes).
- **Rasgos de Inter:** sin cifras tabulares (`tnum`) y con las alternativas contextuales (`calt`) apagadas. Con ellas, `pdftotext` perdía las cifras, el guion del NIT y los dos puntos de la hora, porque esos glifos alternos no traen el mapa Unicode.
- **Montos:** «$ 25.000» en lugar de «25.000,00», como el modelo y `DEC-082` (COP sin decimales); las cantidades del recibo, «1» en lugar de «1,00».
- **Datos de la empresa:** salen de los parámetros `COMPANY_*` tal como están; en la base local, en mayúsculas.

**Variantes sin modelo (D14)**
- El repesaje es otro bloque con título, igual a «ENTRADA».
- «Tara (real)» o «Tara (calculada)» y «Peso manifiesto» son filas del último bloque de pesaje. Si solo se eligió «Tara», van en un bloque sin título que empieza con una raya, como el de la placa y el del recibo del modelo.
- En la salida, «Peso tara» y «Peso bruto» van dentro de los bloques.
- Las unidades de carga ocupan una línea bajo el recuadro de la placa; «según manifiesto» y el neto compartido, líneas pequeñas bajo el recuadro del peso.
- La factura, cuando tiene número, va en una línea «FACTURA» al inicio del recibo; el cobro en $0 por convenio conserva su leyenda bajo «VALOR TOTAL».

**Fase 2**
- La fusión entró limpia: `fase-2` no había avanzado desde `2bbfdff`.
- La base local no tiene pesajes compartidos: QA-TB-006 se probó con un segundo depósito simulado en una transacción revertida y queda, con la impresión térmica (R1), para la QA del usuario.
