# Plan cerrado — Fase 2 · Rediseño del tiquete de báscula (80 mm)

> **Fecha:** 28 de noviembre de 2026. **Estado:** Borrador, pendiente de la aprobación del usuario. Preguntas en §9.
> **Origen:** pedido del usuario del 2026-11-28: «El ticket de báscula también se debe rediseñar, este es el modelo que se debe implementar `docs/planes/sprint-11/qa-manual/modelo-ticket`». El modelo (`MT/`) trae una imagen (`Ticket báscula · 80 mm@1x.png`) y el diseño (`Main.dc.html`, 302 px de ancho, fuente Inter, blanco y negro) de un ingreso con su primer pesaje, tara calculada, peso de manifiesto y recibo.
> **Base:** BE `fase-2` `49d34f9` · docs `main` `686e452`. El plan de encabezado y pie del cliente (`EP/`, `plan-cerrado-f2-pdf-encabezado-pie-2026-11-28.md`) está en ejecución y deja fuera el tiquete (`EP/` §Alcance); este plan va después de él (P4).
> **Alcance:** backend y docs. Solo el dibujo del tiquete (`BW/WeighbridgeTicketPdfService.cs`); sus datos, sus secciones elegibles y sus reglas no cambian. Sin cambios de contrato, de frontend ni de base de datos.
> **Rutas:** relativas a `code_workspace/`. Prefijos: `B/` = `Backend/wms-api/`; `BA/` = `B/Wms.Application/`; `BW/` = `BA/Weighbridge/Common/Services/`; `D/` = `docs/`; `MT/` = `D/planes/sprint-11/qa-manual/modelo-ticket/`.

---

## 0. Instrucciones para el ejecutor

1. **Lecturas mínimas:** `AGENTS.md` del backend, `D/procesos/flujo-de-trabajo-agentes.md`, `D/contexto/decisiones.md` `DEC-082`, `BW/WeighbridgeTicketPdfService.cs` y `BW/TicketSections.cs` completos, el modelo de `MT/` y este plan.
2. **Cuándo:** después de fusionar en `fase-2` el plan `EP/` (P4).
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

### 1.2 Lo que no cambia

| # | Decisión | Base |
| --- | --- | --- |
| D2 | **Datos y reglas de hoy:** las secciones elegibles al imprimir (Entrada, Tara, Repesaje; `BW/TicketSections.cs:8-18`), el recibo opcional («Incluir recibo», `BW/WeighbridgeTicketPdfService.cs:386-387`), el número de orden de la entrada o del ciclo (`:269`), el peso de la mercancía según la categoría (`:361-366`), la línea del neto compartido entre depósitos (`:378-383`), las observaciones (`:389-397`) y la leyenda `DocumentLegends.WeighbridgeTicket` (`:401`), que es la misma del modelo. Ancho de 80 mm en rollo continuo (`:30`, `:256`). Números en es-CO (`DEC-082`) | `BW/WeighbridgeTicketPdfService.cs` |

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
- Fuente: según P1, en `BA/Common/Resources/Fonts/` y su registro (que `EP/` deja en `BA/Common/Pdf/`).
- Pruebas: las del tiquete que esperen los rótulos de hoy («ORDEN DE PESO No.:», «Cliente:», «PESO MERCANCÍA:»…) se ajustan a los del modelo; una prueba por variante de §5.

**Docs:** este plan, `D/contexto/estado.md`, `D/planes/README.md`, la matriz y los casos en `D/qa/`.

---

## 4. Fases

| Fase | Repo | Contenido | Cierre | Estado |
| --- | --- | --- | --- | --- |
| 1 | BE | D1 a D11 y P1 a P3: el tiquete nuevo en todas sus variantes | Compuertas BE; QA-TB-001 a 008 en PASA | Pendiente |
| 2 | BE y docs | Casos a `D/qa/`; estado; fusión de `f2/tiquete-bascula` en `fase-2` | Fusión con push | Pendiente |

---

## 5. Casos QA

| Caso | Variante | Resultado esperado |
| --- | --- | --- |
| QA-TB-001 | Ingreso con primer pesaje, tara calculada, peso de manifiesto y recibo (el del modelo) | Como `MT/` |
| QA-TB-002 | El mismo sin «Incluir recibo» | Sin el bloque del recibo |
| QA-TB-003 | Ingreso con repesaje y tara real | El bloque «REPESAJE» y «Tara (real)» (P3) |
| QA-TB-004 | Salida (primer pesaje con el vehículo vacío) | Los rótulos de la salida y el peso de la mercancía por diferencia de pesajes |
| QA-TB-005 | Solo báscula | Sin peso de mercancía, como hoy |
| QA-TB-006 | Un pesaje para varios depósitos | La línea del neto compartido (P3) |
| QA-TB-007 | Ingreso con unidades de carga y dos productos | Las unidades junto a la placa y dos filas de mercancía (P3) |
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
| R3 | Una variante sin modelo queda distinta de lo que espera el cliente | P3 y capturas de cada variante en la QA |

---

## 9. Preguntas pendientes

| # | Pregunta | Recomendación |
| --- | --- | --- |
| P1 | **Fuente:** el modelo usa Inter; hoy el tiquete usa Arial y los demás PDF usan Barlow. Inter se retiró del backend en los formatos del cliente (BE `d51b474`), pero sigue en el historial de git (BE `bf61eac`, Inter 4.1 con su licencia OFL) | **Inter, como el modelo**, recuperada del historial de git (sin descarga) y embebida solo para el tiquete. Es la letra del modelo y se lee bien en tamaño pequeño en térmica |
| P2 | **¿Cambio directo o con parámetro LEGACY/V2?** | **Directo**, como el encabezado y el pie de los demás PDF (`EP/` D13): el tiquete no tiene un formato elegible por parámetro |
| P3 | **Variantes que el modelo no muestra:** tara real, repesaje, salida, solo báscula, unidades de carga, neto compartido entre depósitos, «según manifiesto» y varias mercancías | **Con los mismos patrones del modelo:** el repesaje como otro bloque igual a «ENTRADA» con su título; «Tara (real)» o «Tara (calculada)» como fila; en la salida, los rótulos de hoy en el bloque; las unidades de carga como una línea bajo el recuadro de la placa; el neto compartido y «según manifiesto» como una línea pequeña bajo el recuadro del peso; cada producto, una fila de la tabla |
| P4 | **Orden:** el plan `EP/` está en ejecución y mueve el registro de las fuentes a `BA/Common/Pdf/` | **Después de `EP/`**, para no tocar los mismos archivos a la vez |
