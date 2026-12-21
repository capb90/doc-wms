# f03 FE-2 — capturas del modal de recepción física (2026-12-21)

FE `601bf79b` en `s12/f03-bodega`. Registro en el plan cerrado §14 (docs `c3c35c0`).
Capturas con datos inventados (QAF305, QAF306, «Conductor Prueba»), inyectados desde la consola del navegador
sobre el servidor de maquetación; nada simulado en la app. La I las copia a
`docs/planes/sprint-12/f03-bodega/evidencias/`.

- fe2-recepcion-productos-1440.jpg — `#artboard-Main` (falta la ubicación del segundo producto).
- fe2-recepcion-productos-375.jpg — D18: una columna, pie en dos filas.
- fe2-recepcion-unidades-1440.jpg — `#artboard-RecepcionUnidades` («Falta: 1 unidad por confirmar»).

Para FE-3: reutiliza `EvidenceTiles.vue`, `FormStepHeading.vue`, `PendingFooterStatus.vue` (con `pendingStatus` de
`reception-form.ts`) y las clases del pie `.reception-footer*` de `ReceptionDialog.vue` (copiar a la salida).
