# Evidencias de la QA de destinatarios y alta de terceros (fase I)

Plan: `../plan-cerrado-destinatarios-y-alta-terceros-2026-12-03.md`, fase I. Casos y resultados: `../../../qa/casos-qa2-destinatarios-alta-terceros-2026-12-03.md`.

Las capturas se tomaron el 2026-12-03 en el navegador integrado, a 1280×800. Se trabajó contra `wmsdb` migrada, con el API de la rama en el puerto 5297 y el frontend en el 3018. Los PDF del caso 8 se bajaron por el API y se pasaron a PNG con `pdftoppm`. Todos los datos son de prueba.

| Prefijo | Caso | Qué muestra |
| --- | --- | --- |
| `01a` a `01c` | QA-DEST-01 | Báscula: el conductor precargado, el cobro registrado y la factura al conductor |
| `02a` a `02c` | QA-DEST-02 | Montacargas: el conductor precargado, el cambio por otro conductor y el cobro |
| `03a` a `03d` | QA-DEST-03 | Guía de salida: el conductor precargado, el «+» de conductor nuevo, el conductor creado y elegido, y la guía emitida |
| `04` | QA-DEST-04 | El aviso «Elija el conductor a facturar.» sin conductor |
| `05a`, `05b` | QA-DEST-05 | El alta rápida del cobro con «Roles», y el tercero con dos roles, correo y teléfono en admin |
| `06a` a `06c` | QA-DEST-06 | «Nueva empresa de transporte» sin «Roles»; «Nuevo cliente» en «Facturar» sin «Roles»; la transportadora creada y elegida |
| `07a` a `07g` | QA-DEST-07 | En admin: el correo inválido, el alta con datos y el drawer sin «Contactos»; la edición vacía antes de la corrección y con datos después; la importación (vista previa y aplicada) |
| `08a`, `08b` | QA-DEST-08 | El PDF de la factura y el del tiquete con el teléfono del tercero |
| `09a` a `09g` | QA-DEST-09 | «Facturar» con los cuatro destinatarios: al conductor, a una persona no registrada y a consumidor final («Se factura a»), con el detalle de cada factura |
| `10` | QA-DEST-10 | «Facturar» de almacenamiento: solo «Destinatario» |
