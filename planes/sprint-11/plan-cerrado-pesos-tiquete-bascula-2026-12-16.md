# Plan cerrado — Pesos del tiquete de báscula según las secciones elegidas, con los valores del legacy

> **Fecha:** 16 de diciembre de 2026.
>
> **Estado:** **formatos aprobados por el usuario el 2026-12-16** sobre el lienzo «Báscula · Pesos del tiquete según las secciones» (https://claude.ai/artifact/8X4NZPcM9TMqNnCp1Yb7e1): fila 1, la propuesta; fila 2, la alternativa con los rótulos del legacy (**P1 = B**). Pidió además que **los valores sean los mismos que muestra el legacy** (§1.2, D4 a D6). **P2 a P4 = A** («Apruebo las A», 2026-12-16). **Ejecutado completo el 2026-12-16** (§8). QA del usuario aprobada («QA aprobada, despliega»); **en `develop` y en staging como `v1.0.0-rc.6` el 2026-12-16**.
>
> **Origen:** pedido del usuario del 2026-12-16, a solicitud del operario de báscula, con dos tiquetes del legacy de ejemplo. No cambia el diseño del tiquete ni el recibo: cambia qué pesos se imprimen y cómo se calculan.
> 1. Tiquete solo de entrada: de los pesos, solo el **peso bruto**.
> 2. Tiquete de entrada y tara: **peso bruto**, **tara del vehículo** y **peso de la mercancía**.
> 3. Los valores, los mismos del legacy.
>
> **Base:** BE `develop` `43cd4b2a`; FE `develop` `16e7f42`; docs `main` `2d50ccf`.
>
> **Rama:** `ac/pesos-tiquete-bascula`, solo en el BE, desde `develop`. Pasa a `develop` solo con la QA del usuario.
>
> **Backend:** sí. Sin cambios de contrato ni migración. **Frontend:** no (el modal de impresión ya tiene las casillas «Entrada», «Tara» y «Repesaje»).
>
> **Rutas:** `B/` = `Backend/wms-api/`, `BA/` = `B/Wms.Application/Weighbridge/Common/Services/`, `L/` = `bodegas-legacy/modulos/mod_bascula/`.

---

## 1. Estado actual (con su fuente)

### 1.1 v2

- El operario elige en el modal «Imprimir tiquete» las secciones «Entrada», «Tara» y «Repesaje», combinables; llegan marcadas las que existen (`F/app/features/weighbridge/utils/ticket-print.ts`). El API recibe `sections` (`BA/TicketSections.cs`).
- El dibujo (`BA/WeighbridgeTicketDocument.cs`, `WeighingBlocks` y `WeightSummary`) imprime un bloque por pesaje elegido; en el último, «Tara (real)» o «Tara (calculada)» si se eligió «Tara», y **siempre** «Peso manifiesto» y el recuadro «PESO MERCANCÍA» en una entrada, con la nota «Según manifiesto» o la línea del pesaje compartido (`BA/WeighbridgeTicketPdfService.cs`, `BuildTicketDocument`).
- Valores (`BA/WeighbridgeEntryView.cs`, F01 D21): la mercancía es el **peso de mercancía declarado** en Báscula (el formulario lo precarga con el manifiesto, pero el operario lo puede cambiar); la tara calculada es **bruto − mercancía declarada**; con repesaje, tara real y mercancía = bruto − tara real.

### 1.2 Legacy

| Tiquete | Peso bruto | Tara | Mercancía | Fuente |
| --- | --- | --- | --- | --- |
| Entrada | `peso_bruto` | — | — | `L/facturar.php:446-460` |
| Destare (entrada y tara) | `peso_vehiculo + peso_mercancia` (= bruto) | «Tara del vehículo» = `peso_vehiculo` | «Peso de la mercancía» = `peso_manifiesto` | `L/facturar.php:600-620` |
| Repesa | `peso_bruto` | «Peso del vehículo» = el repesaje | bruto − repesaje | `L/verrepesa.php:280-302`, `L/repesarentrada.php:434-437` |

- Al registrar la entrada, el legacy **calcula** `peso_vehiculo = bruto − manifiesto` y `peso_mercancia = manifiesto`; el operario no los digita (`L/registrarentrada.php:761-765`). Por eso la tara del destare es siempre **bruto − manifiesto** y la mercancía, **el manifiesto**.
- **Varios documentos en un camión** (`L/registrarentradavariascp.php:713-721`, `L/listarentradas.php:428`): `peso_vehiculo = bruto − Σ manifiestos`. El tiquete de cada documento cambia: el de entrada imprime «Peso Mercancia» = el manifiesto del documento **en lugar del bruto**; el destare, «Peso del Vehículo» = bruto − Σ manifiestos y «Peso de la mercancía» = el manifiesto del documento.
- El legacy no imprime «Peso manifiesto», «Según manifiesto» ni la línea del pesaje compartido.

**Diferencia que resolver:** la v2 y el legacy coinciden mientras el peso de mercancía declarado sea el manifiesto precargado. Si el operario lo cambió, o la entrada no tiene manifiesto, la tara y la mercancía del tiquete de la v2 difieren del legacy.

## 2. Decisiones

- **D1 — Solo «Entrada»: solo el peso bruto.** Sin tara, sin «Peso manifiesto» y sin el recuadro del peso de la mercancía (fila 1 del lienzo, aprobada). Con varios documentos, según P4.
- **D2 — El peso de la mercancía va con la tara.** En las entradas, el recuadro sale solo si se eligió «Tara».
- **D3 — Rótulos del legacy (P1 = B).** «Peso bruto», «Tara del vehículo» (en lugar de «Tara (real)» o «Tara (calculada)») y el recuadro «PESO DE LA MERCANCÍA». Sin «Peso manifiesto» ni las notas pequeñas («Según manifiesto», el neto compartido): el legacy no los imprime.
- **D4 — Valores sin repesaje, como el destare del legacy:** tara del vehículo = **bruto − Σ manifiestos** de los depósitos no anulados del ciclo; peso de la mercancía = **el manifiesto del depósito** del tiquete. Si el operario cambió el peso de mercancía, según P2; sin manifiesto, según P3.
- **D5 — Valores con repesaje, como la repesa del legacy:** tara del vehículo = la tara real (el pesaje de tara); peso de la mercancía = bruto − tara real, o la porción del depósito si el pesaje es compartido (lo que la v2 ya calcula).
- **D6 — La regla vive en código puro y probado** (`TicketSections` o una clase nueva `TicketWeights`), con los casos de §4; el servicio solo la llama.
- **D7 — Salida y Solo báscula sin cambios** (P2 del plan anterior, ya con la recomendada): el pedido es del tiquete de entrada.
- **D8 — Combinaciones con repesaje** (entradas): «Entrada + Repesaje» imprime el bruto y el pesaje del repesaje, sin recuadro; con «Tara» además, la tara del vehículo y el recuadro de D5.

## 3. Fases

| Fase | Repo | Qué |
| --- | --- | --- |
| BE-1 | BE | D1 a D8 en `WeighbridgeTicketPdfService`, `WeighbridgeTicketDocument` y la regla pura; pruebas unitarias de la regla y del dibujo (QA-TB-001, 003, 006 y 008 se ajustan a D3) y de integración del PDF que fijen filas o recuadro |
| I | BE, docs | `Wms.Tests` y la integración de Báscula; QA-PT-01 a 06 en local con PDF reales; `DEC-120`; estado y este plan |

Por el tamaño, las dos fases corren en esta sesión. Criterio de salida: pruebas y lint de lo tocado en verde; commit y push de la rama.

## 4. Casos de QA (fase I)

| Caso | Qué se verifica |
| --- | --- |
| QA-PT-01 | Entrada con manifiesto, solo «Entrada»: el bloque «ENTRADA» trae solo «Peso bruto» |
| QA-PT-02 | La misma entrada con «Entrada» y «Tara»: «Peso bruto», «Tara del vehículo» = bruto − manifiesto y «PESO DE LA MERCANCÍA» = manifiesto, como el destare del legacy |
| QA-PT-03 | Entrada cuyo peso de mercancía declarado difiere del manifiesto: el tiquete según P2 |
| QA-PT-04 | Entrada sin manifiesto: el tiquete según P3 |
| QA-PT-05 | Camión con dos documentos: tara = bruto − Σ manifiestos y la mercancía de cada documento; el tiquete solo de entrada según P4 |
| QA-PT-06 | Entrada con repesaje: tara real y mercancía = bruto − tara real; un tiquete de salida y uno de solo báscula salen como antes; el recibo y la observación, igual en todos |

## 5. Riesgos

- **Tiquete y pantalla con números distintos.** Con P2 = A, si el operario cambió el peso de mercancía, el tiquete (legacy) y la cola, el historial y el detalle (peso declarado) no coinciden. Es lo que hacía el legacy, donde la mercancía no se podía cambiar.
- **Pruebas que fijan los rótulos y la fila del manifiesto** (QA-TB-001, 003, 006 y 008 y posibles de integración): se ajustan a D3 sin tocar sus demás aserciones.
- **Tiquetes reimpresos:** un tiquete impreso con el formato anterior sale con el nuevo al reimprimirlo; no se guarda el PDF.

## 6. Preguntas para el usuario

**Respuesta del usuario (2026-12-16):** «Apruebo los formatos en la fila 2 la alternativa p1=B. Adicional, los valores que se muestran deben ser los mismos que muestra el legacy.» P1 = B; la fila 1 con la propuesta. Después: «Apruebo las A»: P2 = A, P3 = A y P4 = A.

**Precisión de la ejecución (P4).** En la v2 cada documento del camión es una entrada con su propio ciclo, todos de la misma llegada (`EntryLog`; F01 D5, D20). Los «documentos del camión» de D4 son las entradas no anuladas de esa llegada; la del tiquete cuenta aunque esté anulada.

- **P2 — El operario cambió el peso de mercancía precargado** (la v2 lo permite; el legacy no):
  - **A (recomendada):** el tiquete usa el manifiesto, como el legacy (tara = bruto − manifiesto, mercancía = manifiesto).
  - **B:** el tiquete usa el peso declarado, como las pantallas de la v2.
- **P3 — Entrada sin peso de manifiesto** (el legacy imprimiría tara = bruto y mercancía vacía):
  - **A (recomendada):** el tiquete usa el peso de mercancía declarado (tara = bruto − declarado); sin él, «Sin dato».
  - **B:** «Sin dato» en la tara y en la mercancía.
- **P4 — Camión con varios documentos:**
  - **A (recomendada):** como el legacy: el tiquete solo de entrada de cada documento imprime «Peso de la mercancía» = su manifiesto en lugar del bruto; el destare, la tara del vehículo = bruto − Σ manifiestos y su mercancía.
  - **B:** el tiquete solo de entrada imprime el bruto del camión (la regla 1 sin excepción); el destare, como en A.

## 7. Mensajes de commit sugeridos

- BE-1: `fix(bascula): el tiquete de entrada imprime los pesos del legacy según las secciones elegidas (BE-1, pesos del tiquete)`

## 8. Registro de ejecución

| Fase | Estado | Commit | Notas |
| --- | --- | --- | --- |
| BE-1 | **Cerrada el 2026-12-16** | BE `703a58c4` | Regla pura `TicketEntryWeights` (D4, D5; P2 a P4) y estilo `TicketWeightStyle.Entry` del dibujo (D1 a D3, D8): `WeighingBlocks` y `WeightBox` deciden filas y recuadro por las secciones. El servicio toma los documentos de la llegada (`TruckDocumentsOfAsync`) y deja de usar el manifiesto deducido y el neto compartido; salen `SharedNetSplit.TicketLine` y `CycleNetWeights.SharedOf`, que solo servían a esa línea. Pruebas: 496 unitarias de Báscula (10 nuevas de la regla, 3 nuevas del dibujo; QA-TB-001, 003, 006 y 008 ajustadas a D3) y 22 de integración de los tiquetes (una nueva: solo «Entrada» sale más corto que con «Tara») en verde |
| I | **Cerrada el 2026-12-16** | BE `703a58c4`; docs (este commit) | Compuertas: `Wms.Tests` 4011 → 4024 en verde; `Wms.IntegrationTests` 1333 → 1334, con un fallo en la corrida completa, `WeighbridgeHistoryTests.Exits_HaveTheLegacyColumns` (historial de salidas, ajeno al tiquete), que pasa sola y con su clase (22 de 22): intermitente por la base compartida. `dotnet build` sin advertencias nuevas en lo tocado. **PDF reales** del API de la rama (puerto 5299) sobre `wmsdb`, leídos con `pdftotext`: QA-PT-01 (solo «Entrada»: «Peso bruto 50.200 kg» y nada más) y QA-PT-02 (50.200 / 18.190 / 32.010) PASA, imágenes en `evidencias-pesos-tiquete/`; con manifiesto y sin peso declarado, tara 8.000 y mercancía 12.000 (antes, tara sin dato); QA-PT-05 con un camión de cuatro documentos (manifiestos 5.000, 6.000, 8.000 y 1.000; bruto 32.000): solo «Entrada» imprime «Peso de la mercancía 5.000 kg» y con «Tara», 32.000 / 12.000 / 5.000, PASA; QA-PT-06 con repesaje (30.000 / 12.300 / 17.700) y una salida sin cambios («Tara (real)», «PESO MERCANCÍA 500 kg»), PASA. QA-PT-03 (declarado ≠ manifiesto sin repesaje) y QA-PT-04 (sin manifiesto) no tienen datos en `wmsdb`: quedan cubiertos por `TicketEntryWeightsTests`. `DEC-120`. **Falta la QA del usuario;** luego la fusión en `develop` y el despliegue con su aprobación |
| Despliegue | **Hecho el 2026-12-16** | BE `55659ca5` (fusión), `26a28912` (CHANGELOG); FE `2f79f11` | QA del usuario aprobada («QA aprobada, despliega»). Fusionado en `develop` y desplegado en staging como `v1.0.0-rc.6`, sin migraciones; el frontend lleva además `b73f3a7` (fila anulada del historial de Báscula en tema oscuro), que ya estaba en `develop`. Respaldo previo `172d8fee`; `smoke` OK; conteos iguales antes y después. En staging no se generó ningún tiquete (el PDF marca el ciclo como impreso) |
