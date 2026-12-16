# Plan cerrado — Pesos del tiquete de báscula según las secciones elegidas

> **Fecha:** 16 de diciembre de 2026.
>
> **Estado:** **propuesto**, pendiente de la aprobación del usuario (§6).
>
> **Origen:** pedido del usuario del 2026-12-16, a solicitud del operario de báscula, con dos tiquetes del legacy de ejemplo. No cambia el diseño del tiquete ni el recibo: cambia qué pesos se imprimen.
> 1. Tiquete solo de entrada: de los pesos, solo el **peso bruto**.
> 2. Tiquete de entrada y tara: **peso bruto**, **tara del vehículo** y **peso de la mercancía**.
>
> **Base:** BE `develop` `43cd4b2a`; FE `develop` `16e7f42`; docs `main` `918f02a`.
>
> **Rama:** `ac/pesos-tiquete-bascula`, solo en el BE, desde `develop`. Pasa a `develop` solo con la QA del usuario.
>
> **Backend:** sí. Sin cambios de contrato ni migración. **Frontend:** no (el modal de impresión ya tiene las casillas «Entrada», «Tara» y «Repesaje»).
>
> **Rutas:** `B/` = `Backend/wms-api/`, `BA/` = `B/Wms.Application/Weighbridge/Common/Services/`.

---

## 1. Estado actual (con su fuente)

- El operario elige en el modal «Imprimir tiquete» las secciones «Entrada», «Tara» y «Repesaje», combinables; llegan marcadas las que existen (`FW/utils/ticket-print.ts`, `TicketPrintDialog.vue`). El API recibe `sections` (`BA/TicketSections.cs`).
- El dibujo (`BA/WeighbridgeTicketDocument.cs`, `WeighingBlocks` y `WeightSummary`) imprime:
  - un bloque por pesaje elegido («ENTRADA» con «Peso bruto», «REPESAJE»);
  - en el último bloque, la fila «Tara (real)» o «Tara (calculada)» si se eligió «Tara», y **siempre** la fila «Peso manifiesto» cuando el depósito tiene manifiesto (DEC-057 D12);
  - **siempre** el recuadro «PESO MERCANCÍA» en una entrada (con la nota «Según manifiesto» o la línea del pesaje compartido), aunque no se haya elegido «Tara» (`BA/WeighbridgeTicketPdfService.cs`, `BuildTicketDocument`).
- Por eso un tiquete con solo «Entrada» sale hoy con peso bruto, peso manifiesto y peso de la mercancía; el operario espera solo el bruto.

## 2. Decisiones

- **D1 — El peso de la mercancía va con la tara.** En las entradas (categoría Ingreso), el recuadro «PESO MERCANCÍA» y sus líneas pequeñas («Según manifiesto», el neto compartido) se imprimen solo si se eligió «Tara». Sin «Tara», el tiquete muestra solo los pesajes elegidos.
- **D2 — Sin «Peso manifiesto» en el tiquete de entrada.** La fila sale del tiquete en todas las combinaciones: ninguno de los dos modelos del operario la trae. Modifica DEC-057 D12 solo en el tiquete; el peso del manifiesto sigue en el detalle, el historial, el Excel y los reportes.
- **D3 — Resultado por combinación (entradas):**

  | Secciones elegidas | Pesos impresos |
  | --- | --- |
  | Entrada | Peso bruto |
  | Entrada + Tara (las que llegan marcadas antes del repesaje) | Peso bruto · Tara · PESO MERCANCÍA |
  | Entrada + Repesaje | Peso bruto · Peso tara del repesaje |
  | Entrada + Tara + Repesaje | Peso bruto · Peso tara del repesaje · Tara (real) · PESO MERCANCÍA |
  | Solo Tara | Tara · PESO MERCANCÍA (bloque sin título, como hoy) |

- **D4 — Salida y Solo báscula sin cambios.** Sus tiquetes ya no llevan manifiesto y su peso de mercancía sale de la diferencia de los pesajes; el pedido es del tiquete de entrada (P2).
- **D5 — La regla vive en código puro y probado.** El servicio decide con una función pura (en `TicketSections` o en el documento) qué pesos pasa al dibujo según la categoría y las secciones; el dibujo no cambia.
- **D6 — Rótulos:** según P1.

## 3. Fases

| Fase | Repo | Qué |
| --- | --- | --- |
| BE-1 | BE | D1 a D5 en `WeighbridgeTicketPdfService` y la regla pura; pruebas: QA-TB-001 y 003 sin «Peso manifiesto», casos nuevos «solo Entrada» y «Entrada + Repesaje» sin recuadro, salida y solo báscula sin cambios; pruebas de integración del PDF que fijen la fila o el recuadro |
| I | BE, docs | Suite de `Wms.Tests` y de integración de Báscula; QA-PT-01 a 04 en el navegador (PDF real); `DEC-120`; estado y este plan |

Por el tamaño, las dos fases corren en esta sesión. Criterio de salida: pruebas y lint de lo tocado en verde; commit y push de la rama.

## 4. Casos de QA (fase I)

| Caso | Qué se verifica |
| --- | --- |
| QA-PT-01 | Entrada con manifiesto, solo «Entrada»: el tiquete trae el bloque «ENTRADA» con «Peso bruto» y nada más de pesos |
| QA-PT-02 | La misma entrada con «Entrada» y «Tara»: peso bruto, tara y el recuadro «PESO MERCANCÍA»; sin «Peso manifiesto» |
| QA-PT-03 | Entrada con repesaje: las combinaciones de D3; con pesaje compartido, la línea del neto solo cuando va el recuadro |
| QA-PT-04 | Un tiquete de salida y uno de solo báscula salen como antes; el recibo y la observación, igual en todos |

## 5. Riesgos

- **Pruebas que fijan la fila del manifiesto** (QA-TB-001, 003 y posibles de integración): se ajustan a D2 sin tocar sus demás aserciones.
- **Tiquetes reimpresos:** un tiquete ya impreso con el formato anterior sale con el nuevo al reimprimirlo; no se guarda el PDF.

## 6. Preguntas para el usuario

- **P1 — Rótulos de los pesos:**
  - **A (recomendada):** se conservan los de hoy: «Peso bruto», «Tara (real)» o «Tara (calculada)» y el recuadro «PESO MERCANCÍA». El pedido dice que el diseño está bien, y «calculada» avisa cuándo la tara no es de un repesaje.
  - **B:** los del legacy: «Tara del vehículo» y «Peso de la mercancía» (sin distinguir real o calculada).
- **P2 — Alcance:**
  - **A (recomendada):** solo el tiquete de entrada (D4).
  - **B:** aplicar también «el peso de la mercancía va con la tara» a salida y solo báscula.

## 7. Mensajes de commit sugeridos

- BE-1: `fix(bascula): el tiquete de entrada imprime solo los pesos de las secciones elegidas; sin peso manifiesto (BE-1, pesos del tiquete)`

## 8. Registro de ejecución

| Fase | Estado | Commit | Notas |
| --- | --- | --- | --- |
| BE-1 | Pendiente | — | — |
| I | Pendiente | — | — |
