# Casos QA2 — Destinatarios del cobro y de «Facturar», y alta de terceros con rol y contacto

> **Para qué sirve:** los casos QA de la fase I del plan de destinatarios y alta de terceros (plan §3, «I — Integración, QA y fusión», casos 1 a 10), con su resultado.
> **Fecha de corte:** 2026-12-03. Rama `ac/destinatarios-y-alta-terceros`: BE-1 `3acad15c`, BE-2 `562da634` y la corrección de I `775ab131`; FE-1 `afae919`, FE-2 `b23c35f`, FE-3 `89c5752` y la corrección de I `000a4b2`.
> **Fuente:** `planes/sprint-11/plan-cerrado-destinatarios-y-alta-terceros-2026-12-03.md`, que manda. Esta copia solo se edita para registrar un resultado o una nueva prueba.
> **Verificación:** se hizo en el navegador integrado a 1280×800 contra `wmsdb`, con la migración `StakeholderEmailPhoneDropContacts` aplicada con `dotnet ef database update` desde el worktree. Antes de migrar, `stakeholder_contacts_info` tenía 0 filas.
> - API del worktree en el puerto 5297 y frontend en el 3018, sin sesión simulada.
> - Usuarios: Admin; Báscula y Facturación donde el caso lo pide.
> - Los PDF se bajaron por el API y se leyeron con `pdftotext`.
> - Evidencias en [`planes/sprint-11/evidencias-destinatarios-y-alta-terceros/`](../planes/sprint-11/evidencias-destinatarios-y-alta-terceros/README.md).

| ID | Decisión | Caso | Resultado esperado | Resultado |
| --- | --- | --- | --- | --- |
| QA-DEST-01 | D1, D2, D3 | Báscula: cobro inmediato al conductor precargado (CP-FF405) | «Conductor del vehículo» precargado con el conductor del camión y editable; el cobro se registra; la factura muestra su nombre y su documento | PASA: el conductor salió precargado; el cobro quedó Pagado ($ 29.750) como persona no registrada con tipo CC; el detalle de la factura muestra el nombre y el documento del conductor (01a a 01c) |
| QA-DEST-02 | D2, D4, D5 | Montacargas (ABC122): el conductor del camión precargado; cambiarlo por otro y cobrar | Precarga con el conductor del camión; el cambio se respeta al cobrar | PASA: precargado; se cambió por otro conductor registrado; el cobro quedó Pagado ($ 220.000) a nombre del conductor elegido (02a a 02c) |
| QA-DEST-03 | D1, D5 | Guía de salida (2026S00010): limpiar el conductor, crear uno con «+» y cobrar | El «+» crea el conductor y lo deja elegido; el cobro va a su nombre | PASA: se limpió el precargado y se creó un conductor de prueba con «+», que quedó elegido; la salida 2026SM00014 se emitió y su cobro ($ 25.000) quedó Pagado a ese conductor (03a a 03d) |
| QA-DEST-04 | D1 | Báscula sin conductor: «Conductor del vehículo» vacío y «Cobrar» | El aviso, y no se envía | PASA: «Elija el conductor a facturar.» bajo el selector; no salió ninguna petición de cobro (04) |
| QA-DEST-05 | D6, D8 | Cobro: «+» de tercero con «Importador» y «Cliente», correo y teléfono | En admin queda con los dos roles y con los datos | PASA: el alta rápida ofrece «Roles»; el tercero 901203020 quedó con `CUSTOMER` e `IMPORTER`, su correo y su teléfono en `/admin/stakeholders` (05a, 05b); es el mismo que se usa en QA-DEST-08 |
| QA-DEST-06 | D6, D8 | Alta con contexto: transportadora en Báscula y «Nuevo cliente» en «Facturar» | Sin «Roles», con correo y teléfono; queda con su rol | PASA. «Nuevo cliente» en «Facturar» no muestra «Roles» y el tercero 901203040 quedó con `CUSTOMER` (06b). «Nueva empresa de transporte», en «Camión y conductor» de Báscula, tampoco muestra «Roles» y pide correo y teléfono. «Transportes QA Destinatarios» quedó con `TRANSPORT_COMPANY`, su correo y su teléfono y quedó elegida en el camión (06a, 06c). El registro de QF4ZG1 se dejó sin guardar y el vehículo sigue con su transportadora |
| QA-DEST-07 | D7, D8 | `/admin/stakeholders`: alta y edición con correo y teléfono; correo inválido; drawer; importación de un Excel con las dos columnas | Correo inválido rechazado; el drawer sin «Contactos»; la edición abre con los datos; la importación llena correo y teléfono | PASA tras la corrección de I. Revisado: el alta con correo y teléfono, el correo inválido («Ingrese un correo válido.»), el drawer sin «Contactos» y la importación (vista previa y aplicada: creó 901203010 con correo y teléfono, y solo llena los vacíos, P6), en 07a, 07b, 07c, 07f y 07g. **Defecto encontrado y corregido:** la lista `GET /stakeholders` devolvía `email` y `phoneNumber` nulos, el modal de edición abría vacío (07d) y al guardar los habría borrado. Corrección BE `775ab131` (`GetStakeholdersHandler` proyecta los dos campos; `Stakeholders_CreateAndEditWithEmailAndPhone` lo comprueba en la lista). Nueva prueba: el modal abre con los datos (07e) |
| QA-DEST-08 | D7 | PDF de una factura y de un tiquete de un tercero con teléfono (QF4ZG1 cobrado a «Importador QA Cobro Bascula») | Los dos imprimen el teléfono del tercero | PASA: la factura muestra «Teléfono: 3115550202» bajo «FACTURAR A»; el tiquete, «Teléfono 3115550202» y «Dirección N/A» en «CLIENTE» (08a, 08b) |
| QA-DEST-09 | D9, D10 | «Facturar» tres facturas pendientes de báscula: al conductor, a una persona no registrada y a consumidor final | Las cuatro opciones de destinatario; cada factura muestra su destinatario en el detalle | PASA: QADEST01 al conductor, QADEST02 a una persona no registrada y QADEST03 a consumidor final (NIT 222222222222); el detalle muestra a cada uno (09a a 09g). **Pendiente menor corregido:** en «Facturar» la nota del consumidor final decía «Se cobra a…». Corrección FE `000a4b2` (prop `finalConsumerLead` de `AppRecipientPicker`, «Se factura a» en `InvoiceIssueDialog`; el cobro sigue con «Se cobra a»; `invoice-issue-dialog.spec.ts` lo comprueba) (09d) |
| QA-DEST-10 | D9 (P3) | «Facturar» un borrador de almacenamiento (2026INSP00001, Cliente Cobro Ejemplo) | Solo «Destinatario» (tercero registrado), sin tarjetas | PASA: el diálogo muestra solo «Destinatario» con «+»; no hay «¿A quién se factura?» ni las tarjetas de conductor, persona o consumidor final. Se cerró sin facturar (10) |

## Observación fuera de alcance

- En Facturación, el rótulo del documento del destinatario no registrado dice siempre «NIT», aunque sea una CC: `invoice-display.ts:96`, `InvoiceDataSection.vue:64` y el pie de `InvoiceIssueDialog.vue:202`. Ya pasaba antes de este plan y no se corrigió aquí.

## Datos de prueba creados en `wmsdb`

- **Terceros:** 901203001, 901203010, 901203020 y 901203040, más «Transportes QA Destinatarios». Además, 900777002 recibió un correo.
- **Conductor:** «QA Conductor Guia Salida».
- **Facturas:** QADEST01 a QADEST03, y los cobros pagados de CP-FF405, ABC122, la salida 2026SM00014 y EXP-QA-F07A-01 (QF4ZG1).

Son datos de QA local; no van a `wms_capacitacion` ni a staging.
