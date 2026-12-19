# Plan cerrado — Fase 2 · F08 Operación de facturas

> **Fecha:** 28 de noviembre de 2026. **Estado:** Aprobado por el usuario el 2026-11-28 («Apruebo el plan»), con sus respuestas en D1 a D12. Los cambios al hub de §10 los aprobó el usuario el 2026-12-01 (ronda 2, D58) y los aplicó I-08 (2). **Ejecutado:** F08 cerrada e integrada en `fase-2` el 2026-12-01 (§13.4); **QA del usuario aprobada en local el 2026-12-01** («Apruebo»). **Revisado el 2026-11-29**, por pedido del usuario, contra F07 y sus ajustes para la carga inicial (§14: D52 a D56), y **otra vez el 2026-11-30**, con F07 cerrada y aprobada por el usuario en local, contra el rediseño «Clientes y acuerdos» (`DEC-085`) y los modelos de tarifa (`DEC-086`) (§15: retenciones del cliente del depósito, D57 y líneas al día). Listo para lanzarse (§11).
> **Origen:**
> - `DEC-080` y el análisis funcional `levantamiento-2026-11/fase_2-analisis-funcional-2026-11-19.md` (§2.4 a, c, d, e, f, g P-FAC-01 a P-FAC-10, i y j; §3.3), con los wireframes `fase_2-mockups/facturacion.html` (P-FAC-01 a P-FAC-10) y `transversales.html` (P-TR-02, P-TR-03 y P-TR-11);
> - el plan maestro `planes/sprint-11/plan-maestro-implementacion-fase-2-2026-11-20.md` (M1 a M25, `DEC-081`), en especial M14, M15, §2.1 (fila «F07 y F08»), §2.2, §3.1 y sus notas, §3.3 (filas 24 y 26) y §7.2 (fila de F08);
> - AF dueñas (7, plan maestro §3.1): AF-104, AF-107, AF-109, AF-110, AF-111, AF-121 y AF-122;
> - lo integrado de F01 (D40 a D45; C-F01-108, C-F01-141, C-F01-157 a C-F01-161), F02 (D10, D18; §1.5), F04 (D2, D3; notas de §8.3), F05 (§10), F06 (§10 y sus ajustes de QA D9 a D11), el plan de páginas sin tarjeta (D3, D8) y el de encabezado y pie del cliente (§1);
> - lo integrado de F07 (D3, D15 a D19, D52 a D55; C-F07-05 a C-F07-07, C-F07-54 y C-F07-55; R11 y R12; las notas de su §8.1) y de sus ajustes para la carga inicial (`DEC-084`; `P07A/` D1 a D3, D6, D24, D34, D39 y D48), del rediseño «Clientes y acuerdos» (`DEC-085`; `P07R/` D7, D24 y D32) y de los modelos de tarifa (`DEC-086`): confirmado contra `fase-2` el 2026-11-29 (§14) y el 2026-11-30 (§15);
> - `contexto/patrones-de-interfaz.md` (PI-01 a PI-32) y `contexto/convenciones-tecnicas.md` §3;
> - las respuestas del usuario a la ronda de preguntas de este plan (2026-11-28), en D1 a D12.
>
> **Base:** BE `fase-2` `9c52348` · FE `fase-2` `e4acd2f` (F01 a F07, con sus ajustes para la carga inicial, el rediseño «Clientes y acuerdos» y los modelos de tarifa, integrados; QA del usuario de F07 aprobada en local el 2026-11-30) · docs `main` `c0d1f01`. El plan se escribió sobre BE `1e41b42` y FE `efa65ff`, antes de F07, y se revisó el 2026-11-29 (§14) y el 2026-11-30 (§15). Rama: `f2/f08-operacion-facturas` en BE y FE, que sale de `fase-2`, con lo que haya en ese momento.
> **Partes:** 0 (contrato, §2) · 1 (backend, tres fases) · 2 (maquetación, tres fases y la revisión del usuario) · 3 (I-08 en dos fases, §13). **Migraciones:** `InvoiceIssueAndWithholdings` (BE-1); BE-2 y BE-3 no llevan.
> **Rutas:** relativas a `code_workspace/`. Prefijos: `B/` = `Backend/wms-api/`; `BA/` = `Backend/wms-api/Wms.Application/`; `F/` = `Frontend/wms/app/`; `FT/` = `Frontend/wms/test/`; `D/` = `docs/`; `A/` = el análisis; `PM/` = el plan maestro; `PI/` = `D/contexto/patrones-de-interfaz.md`; `P01/` = `D/planes/sprint-11/f01-nucleo/plan-cerrado-f2-f01-nucleo-2026-11-21.md`; `P02/` = `D/planes/sprint-11/f02-base/plan-cerrado-f2-f02-base-2026-11-21.md`; `P04/` = `D/planes/sprint-11/f04-bodega/plan-cerrado-f2-f04-bodega-2026-11-25.md`; `P06/` = `D/planes/sprint-11/f06-salidas/plan-cerrado-f2-f06-salidas-2026-11-26.md`; `AQ6/` = `D/planes/sprint-11/f06-salidas/plan-cerrado-f2-f06-ajustes-qa-2026-11-27.md`; `P07/` = `D/planes/sprint-11/f07-tarifas-acuerdos/plan-cerrado-f2-f07-tarifas-acuerdos-2026-11-26.md`; `P07A/` = `D/planes/sprint-11/f07-tarifas-acuerdos/plan-cerrado-f2-f07-ajustes-carga-inicial-2026-11-29.md`; `P07R/` = `D/planes/sprint-11/f07-tarifas-acuerdos/plan-cerrado-f2-f07-rediseno-clientes-acuerdos-2026-11-29.md`; `PST/` = `D/planes/sprint-11/plan-cerrado-f2-paginas-sin-tarjeta-titulo-2026-11-24.md`; `PEP/` = `D/planes/sprint-11/plan-cerrado-f2-pdf-encabezado-pie-2026-11-28.md`.

**Cómo leer este plan.** El ejecutor de cada parte lee §0, §1, §2.1 (índice) y la sección de su fase en §8 (o §13 en la parte 3). Cada fase nombra sus decisiones, sus endpoints (con la ficha de §2.2 y el esquema de §2.3 que le tocan), sus reglas de dinero (§2.5), sus archivos (§3) y sus casos QA (§6). El resto se lee solo cuando la fase lo cita. Las líneas citadas son de la base (`9c52348` y `e4acd2f`). **El plan se escribió antes de que F07 existiera en código y se revisó contra él el 2026-11-29 (§14) y el 2026-11-30 (§15)**: lo de F07 que aquí se usa (nombres de clases, tablas, campos y esquemas) ya está confirmado en `fase-2`; aun así, cada ejecutor lo confirma con `grep` al empezar, porque `fase-2` puede avanzar.

---

## 0. Instrucciones para el ejecutor

1. **Lecturas mínimas:** `D/README.md`, el `AGENTS.md` de tu repo (su sección «Eficiencia de contexto y cierres por fase» rige tu trabajo), `D/procesos/flujo-de-trabajo-agentes.md`, `PM/` §1.2, §5 y §6, y de este plan §0, §1, §2.1 y tu fase. El backend lee además `D/contexto/convenciones-tecnicas.md` §4 y §10 (las tres primeras trampas son de facturación). El frontend lee `D/contexto/convenciones-tecnicas.md` §3 y `PI/` completo.
2. **Rama y git** (`PM/` §5.3): la rama sale de `fase-2`, que ya tiene I-07 y los ajustes de F07 para la carga inicial, con lo que haya en `fase-2` en ese momento. `git fetch`; si `develop` avanzó, fusiona `develop` en `fase-2`; crea `f2/f08-operacion-facturas` desde `fase-2` (o retómala si ya existe) y trabaja ahí. Al cerrar cada fase: commit con el mensaje de §12 y push de la rama. Sin `push --force`. La fusión en `fase-2` la hace I-08, en los dos repos a la vez.
3. **Antes de empezar, confirma con `grep` las líneas citadas y la entrega de F07.** El plan se revisó el 2026-11-30 sobre `fase-2` `9c52348` (BE) y `e4acd2f` (FE), con F07 cerrada (§14 y §15); `fase-2` puede haber avanzado desde entonces. Confirma: `StakeholderWithholding` (las retenciones son del cliente, `DEC-085`), `WithholdingType`, `WithholdingBase`, `StorageWithholdings.Calculate` (`BA/Billing/Common/Services/StorageWithholdings.cs:22-39`), `Invoice.DepositCustomerId`, `BillToResolver`, `BillToCandidates`, `DepositDocumentaryParty`, la regla de los días de pago (`BA/Billing/Commands/ApproveInvoice/ApproveInvoiceHandler.cs:31-36`), `Service.VatPercent`, los esquemas `withholdingSchema`, `withholdingTypeSchema` y `withholdingTypeOptionSchema` (`F/features/rates/contracts/billing-configuration.ts:16-36`) e `invoiceRecipientCandidateSchema` e `invoiceDepositCustomerFieldsSchema` (`F/features/billing/contracts/billing-recipient.ts:42-52`), y las props `subtitle` y `wide` de `AppCrudDialog`. La migración `InvoiceIssueAndWithholdings` se genera después de `TariffModels`. Si una ruta, una firma, un nombre o un comportamiento cambió, detente y pregunta con todas las dudas en un solo mensaje.
4. **Una fase por turno** (`PM/` §6): cierra la fase con sus compuertas, el commit, el push y el estado en §8 y en la matriz, y te detienes con el reporte.
5. **Migraciones:** solo con `dotnet ef … --project Wms.Infrastructure --startup-project Wms.Api` y solo contra la base local (`DEC-004`, M6), con el nombre y el contenido de §4. Antes de generarla, trae lo último de `fase-2`. Nunca edites a mano `Migrations/*`, los `*.Designer.cs` ni el snapshot. Las bases locales se recrean (`DEC-006`): ninguna migración convierte pagos ni facturas.
6. **Contrato:** §2 es la única fuente del frontend para F08 (`PM/` R3). Cada endpoint nuevo o modificado de tu fase tiene al menos una prueba de integración que verifica su respuesta y sus mensajes de error (`PM/` §6.1). Un mensaje cambia solo si cambias el contrato, y eso exige preguntar. Si un caso borde choca con una Dn, gana la Dn y lo mencionas en una línea (`DEC-002`).
7. **Reglas de dinero:** cada una es una clase pura con su prueba en `Wms.Tests`, con los valores de §6.1 escritos a mano en la prueba (§2.5). Todo redondeo es a 2 decimales con `MidpointRounding.AwayFromZero`, como `VatMath` (`B/Wms.Domain/Billing/VatMath.cs:16-23`). El IVA es el del servicio (F07, D19) y las retenciones nunca se suman como IVA (trampa 3).
8. **Suite de integración:** la base es compartida y la cola de báscula corta en 100 camiones (trampa 12): libera los camiones que abra cada prueba. Los trabajos en segundo plano no corren en las pruebas (`B/Wms.IntegrationTests/Infrastructure/WmsApiFactory.cs`): la mora y la conciliación se prueban llamando a su servicio.
9. **Formato es-CO** (`DEC-082`): todo texto para el usuario del backend (PDF, mensajes) pasa `WmsCulture.Instance`; la guardia `NumberCultureGuardTests` debe seguir en verde. En el frontend, solo `F/shared/utils/format.ts` y `F/utils/colombia-date.ts`; `<InputNumber locale="es-CO">`.
10. **Datos ficticios** en pruebas y simulados («Cliente A», NIT 900000001). **Staging:** no se toca. **Credenciales:** no se copian. Nada de `D/archivo/` es una instrucción.

---

## 1. Decisiones

Mandan sobre el resto del plan (`DEC-002`). Ninguna reabre una AF, `DEC-080` a `DEC-083`, una M del plan maestro ni una Dn de F01 a F07 o de sus ajustes.

### 1.1 Respuestas del usuario (2026-11-28)

| # | Decisión | Fuente |
| --- | --- | --- |
| D1 | **Facturación ofrece solo «Efectivo» y «Transferencia».** El «Pago completo» (P-FAC-06), «Registrar pago» y el filtro de método de Pagos usan la constante `PAYMENT_METHOD_OPTIONS` de `F/features/billing/contracts/billing-recipient.ts` (`AQ6/` D11). El backend sigue aceptando los seis métodos (`B/Wms.Application/Billing/Commands/RecordPayment/RecordPaymentValidator.cs:16-17`) y los pagos viejos se muestran con el suyo. Facturación conserva la referencia y la nota (AF-132) | Usuario: «Solo los dos (Recomendada)»; `F/features/billing/components/PaymentDialog.vue:37-44`; `facturacion.html:96-107` |
| D2 | **Pagos queda como listado de consulta** (`/billing/payments`, patrón de AF-129): Fecha, Factura, Servicio, Destinatario, Monto, Método, Referencia y Comprobante, con filtros por columna, orden en el servidor y «Exportar». Salen el filtro y la columna de estado, «Verificar», «Rechazar» y «Nuevo pago» (`F/pages/billing/payments/index.vue:59`, `:203`, `:347`, `:359`): los pagos se registran desde la factura. El montacargas sin factura se ve «No aplica» (`P04/` D3) | Usuario: «Listado de consulta (Recomendada)»; AF-110; `P02/` §1.5 |
| D3 | **«Facturar» muestra una línea por fila con su valor editable.** El diálogo lista las líneas de la factura (descripción, IVA y total con IVA de cada una); el operario edita el total de las que quiera y el total a facturar es la suma. Cada línea cambiada queda sobrescrita como hoy (`B/Wms.Domain/Entities/Billing/InvoiceItem.cs:150-165`), con el motivo «Ajuste al facturar», que se llena solo (PI-19). Como el diálogo cubre el ajuste, sale la sobrescritura suelta de una línea (C-F08-11) | Usuario: «Una línea por fila en el diálogo»; AF-122 («la diferencia queda como ajuste de línea, como hoy»); `DEC-020` |
| D4 | **Retenciones: el operario ajusta el porcentaje y se recalculan.** En «Facturar» de una factura de almacenamiento, las retenciones precargadas son las del cliente del depósito (`DEC-085`, D14); se cambia el porcentaje de cada una o se quita la fila; el valor sale de la regla de F07 (`StorageWithholdings`, `P07/` D54). La factura guarda tipo, porcentaje, base y valor. Si la factura se recalcula después (`DEC-022`), las retenciones guardadas se vuelven a calcular con sus porcentajes sobre la base nueva; las quitadas no vuelven. Las retenciones deben sumar menos que el total (§2.5, R3) | Usuario: «El % y se recalculan (Recomendada)»; `P07/` D52 a D55 |
| D5 | **Un endpoint por pestaña de Facturas:** `GET billing/invoices/weighbridge`, `…/exit-guides`, `…/forklift` y `…/storage` (C-F08-01 a C-F08-04), cada uno con su fila, sus filtros por columna y su lista blanca de orden (C-F01-00). `GET billing/invoices` sigue como está para quien lo use | Usuario: «Uno por pestaña (Recomendada)»; `B/Wms.Application/Billing/Queries/GetInvoices/GetInvoicesQuery.cs`, `B/Wms.Application/Billing/Common/DTOs/InvoiceDto.cs:5-41` |
| D6 | **El detalle es un drawer con `?id=`.** P-FAC-03 es un `AppDetailDrawer` (`lg`) sobre `/billing/invoices`, que se abre en su pestaña con `/billing/invoices?id={id}`, como `/rates/services?id=` de F07. I-08 borra `/billing/invoices/[id]` y cambia sus enlaces (`F/pages/billing/index.vue:114`, `F/features/billing/components/DepositInvoiceHistoryTable.vue:103`, `F/pages/billing/payments/index.vue:294`). El reporte nuevo va en `/billing/reports/service-charges` | Usuario: «Drawer con ?id= (Recomendada)»; PI-12 |
| D7 | **Excepción a PI-03 en Facturas: el estado, filtro de su columna.** Las pestañas de la barra son el servicio (Báscula, Guía de salida, Montacargas y Almacenamiento), con su contador; el estado es un filtro de selección múltiple en la columna «Estado». Solo en Facturas, porque hay dos ejes. Sale la tarjeta de filtro «Estado» del wireframe (PI-01, PI-02) | Usuario: «Filtro en su columna (Recomendada)»; `facturacion.html:14-28` |
| D8 | **Tres fases de backend y tres de maquetación** (§8). BE-1: Facturar, N.º SIIGO, pagos verificados, pago completo y saldo neto con retenciones, con la migración. BE-2: las cuatro pestañas, el detalle, Pagos y Pendientes. BE-3: los reportes (cobros por servicio, por CPI y anual, con PDF) y Póliza para Facturación. FE-1: Facturas con el drawer y los diálogos. FE-2: Pendientes y Pagos. FE-3: los tres reportes. Después, la revisión del usuario con la sesión simulada (§8.7) e I-08 en dos fases (§13) | Usuario: «3 de backend y 3 de maquetación (Recomendada)» |
| D9 | **Qué es un depósito pendiente** (AF-109, `DEC-053`). Un depósito aparece si alguno de sus períodos tiene la factura en Borrador o Pendiente de aprobación sin N.º SIIGO, o anulada sin refacturar; un período abierto ya facturado no basta (sale el criterio «período abierto» de `B/Wms.Application/Billing/Queries/GetPendingDeposits/PendingDepositCriteria.cs`, `Qualifies`). Motivo, uno por fila y en este orden: «Anulada sin refacturar»; «Borrador sin SIIGO» (un período cerrado con su factura sin facturar, o un depósito cerrado, `DEC-053`); «Período cumplido» (el período en curso sin facturar). Los otros motivos del depósito van en el tooltip. Desaparece al facturar y vuelve con el período siguiente, como el legacy (`bodegas-legacy/modulos/mod_facturacion/listardepositosfacturar.php:328-380`) | Usuario: «En curso y anteriores (Recomendada)» |
| D10 | **El rótulo es «N.º SIIGO»**, como `DEC-024` y la app de hoy (`B/Wms.Domain/Entities/Billing/Invoice.cs:389`), en pantallas y mensajes. Este plan dice «SIGO» solo cuando cita el análisis | Usuario: ««N.º SIIGO», como hoy (Recomendada)» |
| D11 | **El número de la factura de contado se asigna sin motivo.** Una factura sin número que no está en Borrador, Pendiente de aprobación ni Anulada (la de contado nace Pagada sin número, CHG-23; `B/Wms.Domain/Entities/Billing/Invoice.cs:555-586`) recibe su número con «Asignar N.º SIIGO», sin motivo (PI-19). Con número, «Corregir N.º SIIGO» pide motivo (AF-104). Es un solo diálogo (P-FAC-05) y un solo endpoint (C-F08-09) | Usuario: ««Asignar N.º» sin motivo (Recomendada)» |
| D12 | **«Ver resumen» de Pendientes se conserva, en un drawer** (PI-12). La fila lleva «Facturar» y «Ver resumen»; el resumen (productos, levantes y salidas del depósito) pasa del modal `F/features/billing/components/DepositSummaryDialog.vue` a `DepositSummaryDrawer`, con el endpoint de hoy (C-F08-31, `GET billing/pending-deposits/{warehouseStorageId}/summary`) | Usuario: «Se conserva el modal» (con el patrón de drawer de la opción) |

### 1.2 Facturar, N.º SIIGO y pagos (BE-1)

| # | Decisión | Fuente |
| --- | --- | --- |
| D13 | **«Facturar» en un paso** (AF-122) con `PATCH billing/invoices/{id}/issue` (C-F08-08). En una sola transacción: cambia el destinatario si llega (regla de C-F07-06), sobrescribe las líneas cambiadas (D3), guarda el N.º SIIGO, la fecha de la factura, las observaciones y las retenciones (D4, solo almacenamiento), recalcula el saldo neto (§2.5, R2) y aprueba con el vencimiento (R5). Acepta Borrador y Pendiente de aprobación, como hoy `Approve` (`B/Wms.Domain/Entities/Billing/Invoice.cs:379-397`). Sale el «Aprobar» aparte: `PATCH billing/invoices/{id}/approve` se retira (C-F08-10), con su comando y su manejador. La auditoría lleva la descripción «Facturar» (`IAuditContext`, `B/Wms.Domain/Contracts/IAuditContext.cs`) | AF-122; `A/` §2.4 f («Facturar») |
| D14 | **La precarga de «Facturar»** sale del API: `GET billing/invoices/{id}/issue-draft` (C-F08-07) trae el destinatario (el «Facturar a» que F07 deja en la factura de almacenamiento, `P07/` D16), las líneas, el total calculado, los días de pago y de quién son (D18 de F07: el cliente del depósito en almacenamiento), las retenciones sugeridas y el bloqueo, si lo hay. **Las retenciones sugeridas son las del cliente del depósito** (`Invoice.DepositCustomerId`), no las del destinatario: se definen una vez, en el cliente, y se aplican a quien pague la factura, sea el cliente o su «Facturar a» (`DEC-085`; `P07R/` D7 y D32). Cambiar el destinatario en el diálogo no cambia las retenciones, así que el endpoint no lleva parámetros. El frontend no llama a C-F07-55: el backend lee la tabla de F07 (`stakeholder_withholdings`) | AF-122, AF-123; `P07/` D16, D18; `DEC-085` (cambió este punto el 2026-11-30: antes eran las del destinatario, con `?customerId=`) |
| D15 | **Fecha de la factura.** Campo nuevo `Invoice.InvoiceDate` (`DateOnly`, nulo): lo fija «Facturar», con hoy (Colombia) por omisión, entre el día de creación de la factura y hoy. La de contado no lo tiene: su fecha es la de creación. Los reportes y el PDF usan la fecha efectiva, `InvoiceDate ?? día de CreatedAt` (hoy usan `CreatedAt`: `BA/Billing/Common/Services/InvoicePdfService.cs:62`, `:97`; `BA/Reports/Queries/GetBillingAnnual/GetBillingAnnualHandler.cs:22-31`; `BA/Reports/Queries/GetDepositBilling/GetDepositBillingHandler.cs:134`) | AF-122 («fecha de la factura»); P-FAC-04. Resuelta sin preguntar (`DEC-002`): el rango evita fechas futuras y anteriores a la factura |
| D16 | **Vencimiento = fecha de la factura + días de pago** (§2.5, R5). `DueDate` es el fin de ese día en hora de Colombia: la factura queda vencida desde el día siguiente. Hoy es «ahora + días» al aprobar (`BA/Billing/Commands/ApproveInvoice/ApproveInvoiceHandler.cs:31-36`); los días de pago siguen la regla de F07 D18 (`DepositCustomerId ?? CustomerId`; 30 sin configuración ni cliente registrado) | AF-122; P-FAC-04 («Vence el 19/12/2026, 30 días de pago del cliente»); `P07/` D18 |
| D17 | **N.º SIIGO** (AF-104, D10, D11) con `PATCH billing/invoices/{id}/number` (C-F08-09, modificado). Sin número y fuera de Borrador, Pendiente de aprobación y Anulada: lo asigna, sin motivo. Con número y no anulada: lo corrige, con motivo obligatorio (10 a 500 caracteres), en cualquier estado (también Pagada, que hoy lo impide: `Invoice.cs:562-565`). En Borrador o Pendiente de aprobación: 400 (el número se pone al facturar). El número sigue único (`B/Wms.Infrastructure/Persistence/Configurations/Billing/InvoiceConfiguration.cs:61`; 409 de hoy, `BA/Billing/Commands/AssignInvoiceNumber/AssignInvoiceNumberHandler.cs:33-35`). El motivo va a la auditoría: «Corrección del N.º SIIGO de {anterior} a {nuevo}: {motivo}» | AF-104; `DEC-024` reemplazada en «queda fijo al aprobar» |
| D18 | **Todo pago nace verificado** (AF-110, H-060). Los siete lugares que hoy dejan el pago «Recibido» lo verifican con el usuario que cobra: `BA/Exits/Common/ExitGuideIssuer.cs:132`, `BA/ForeignTrade/Commands/ChangeDispatchGuidePaymentMode/ChangeDispatchGuidePaymentModeCommandHandler.cs:243`, `BA/Warehouse/Commands/Forklift/EndForkliftUseCommandHandler.cs:173`, `BA/Weighbridge/Commands/Output/ProcessPayment/ProcessOutputPaymentHandler.cs:175`, `BA/Weighbridge/Commands/Storage/ProcessPayment/ProcessStoragePaymentHandler.cs:206` y `BA/Weighbridge/Commands/WeighingOnly/ProcessPayment/ProcessWeighingOnlyPaymentHandler.cs:169`, y la factura en $0 de `BA/Weighbridge/Common/Services/WeighbridgeZeroInvoice.cs:64`. Un método de dominio nuevo, `InvoicePayment.CreateVerified(…, Guid verifiedById)`, reemplaza el par `Create` + `MarkAsReceived` + `Verify`; `RecordPaymentHandler` (`:52-58`) también lo usa. Se retiran `PATCH billing/payments/{id}/verify` y `/reject` (C-F08-15, C-F08-16), con sus comandos y manejadores. El estado del pago se conserva en el modelo (los cuatro valores de `PaymentStatus`) y en las respuestas | AF-110; `PM/` §1.3 y §7.2; `B/Wms.Domain/Entities/Billing/InvoicePayment.cs:44-86` |
| D19 | **Pago completo** con `POST billing/invoices/{invoiceId}/payments/full` (C-F08-12): registra el saldo por cobrar (neto de retenciones, R2) sin digitar el valor, con fecha, método (D1), referencia, nota y comprobante opcionales, verificado. Los parciales siguen con `POST …/payments` (C-F08-13), limitados al saldo neto | AF-110 (H-065); P-FAC-06; AF-132 |
| D20 | **El saldo por cobrar es neto de retenciones, en el dominio.** `Invoice.WithholdingTotal` (suma de las retenciones guardadas) entra en la única fórmula del saldo: `PendingAmount = max(0, Total − WithholdingTotal − pagado)` en `RecalculateTotals`, `RecordPayment`, `RefreshStatus` y `ReconcilePayments` (`Invoice.cs:366-373`, `:444-463`, `:480-524`, `:695-713`). Así la mora (`BA/Billing/Jobs/OverdueSweep.cs:12-32`), el tablero, los clientes en mora, la conciliación y el aviso de vencimiento cuentan el neto sin tocarlos | `P07/` D54 («restan del saldo por cobrar, de los pagos y de la mora»); trampa 3 |
| D21 | **Retenciones en la factura.** Entidad nueva `InvoiceWithholding` (tabla `invoice_withholdings`, auditada): factura, tipo (`WithholdingType` de F07), porcentaje, tipo de base (`Subtotal` o `Vat`), base y valor. Una por tipo y factura. Solo en almacenamiento (`P07/` D55): en las demás, `issue` las rechaza. El recálculo de `DEC-022` (`BA/Billing/Common/Services/StorageRecalculationTrigger.cs`) vuelve a calcular base y valor con el porcentaje guardado (D4) y avisa como hoy | D4; `P07/` D53 a D55 |
| D22 | **Mensajes que cambian por «Facturar».** `EnsureAcceptsManualPayment` (`Invoice.cs:422-437`) dice en Borrador y en Pendiente de aprobación «La factura está en borrador. Factúrela antes de registrar un pago.»; el aviso «Almacenamiento con TRM pendiente» (`BA/Billing/Common/Services/StorageBillingNotifier.cs:253`) termina en «… Regístrela en Tasas de cambio antes de facturar.»; el bloqueo por tasa pendiente de `issue` es «Falta la tasa de cambio de la semana de ingreso del depósito {n.º}: regístrela en Tasas de cambio antes de facturar.» (hoy, el de aprobar: `ApproveInvoiceHandler.cs:25-29`) | AF-122; D10 |
| D23 | **El PDF de la factura** (`BA/Billing/Common/Services/InvoicePdfService.cs`, con el encabezado y el pie del cliente de `PEP/` D6) imprime la fecha efectiva (D15) y, si hay retenciones, una línea por retención y «Saldo por cobrar» en el bloque de totales; el resto no cambia | D4, D15; `PEP/` D6 |

### 1.3 Listados, detalle y pendientes (BE-2)

| # | Decisión | Fuente |
| --- | --- | --- |
| D24 | **Pestaña Báscula** (C-F08-01; P-FAC-01, H-047): N.º SIIGO, tiquete, fecha y hora, modalidad, placa (con la marca de entrada duplicada), conductor, pesos (bruto, tara y neto), depósitos con su documento, valor, destinatario, estado y saldo. Filtros: N.º SIIGO, tiquete, placa, conductor, fecha (rango), modalidad, depósito o documento (carta porte, `contains` sobre los dos), destinatario (nombre o NIT) y estado (varios). Los datos salen del ciclo de báscula de la factura (`B/Wms.Domain/Entities/Weighbridge/WeighbridgeCycle.cs:26`) | AF-110 (H-047, H-048); P-FAC-01 |
| D25 | **Pestaña Guía de salida** (C-F08-02; AF-107): N.º SIIGO, N.º de guía, N.º de salida, tiquete de báscula (si pesó, AF-33), fecha de la guía, placa, depósitos con su CPI (el documento comercial; «Doc / CPI» del legacy, `bodegas-legacy/modulos/mod_salidas/verguia.php:509`), mercancía con su embalaje y cantidad, valor, destinatario, estado y saldo. Filtros por cada uno, salvo valor y saldo. La guía sale de `DispatchGuide.InvoiceItemId` (`B/Wms.Domain/Entities/Warehouse/DispatchGuide.cs:14`) y la salida de `GoodsExitId` (`P01/` D36) | AF-107; `A/` :1647; `P06/` §10 |
| D26 | **Pestaña Montacargas** (C-F08-03; AF-105, `P04/` D3): «Requiere factura» (Sí o No), N.º («Pendiente de número», el N.º SIIGO o «No aplica» si `FiscalNumberNotApplicable`), fecha, placa, tipo de vehículo, horas, valor e IVA, destinatario, estado y saldo. Filtros: requiere factura, N.º SIIGO, placa, tipo de vehículo, fecha (rango), destinatario y estado. El uso sale de `ForkliftUse.InvoiceItemId` (`B/Wms.Domain/Entities/Warehouse/ForkliftUse.cs:26`) | AF-105; P-FAC-02 |
| D27 | **Pestaña Almacenamiento** (C-F08-04; AF-123 vía F07): N.º SIIGO, depósitos (uno o varios, en la consolidada) con su período (desde y hasta) y fecha límite, cliente del depósito (C-F07-07), «Facturar a» (el destinatario), valor, retenciones, estado, saldo y avisos (tasa pendiente, mínimo aplicado y los de `P07/` D32). Filtros: N.º SIIGO, depósito, cliente, «Facturar a», período (rango que se cruza) y estado | P-FAC-02; `P07/` D16, R11 |
| D28 | **Contadores de las pestañas** (PI-03): cada pestaña cuenta sus facturas por facturar (Borrador o Pendiente de aprobación), con `GET billing/invoices/to-invoice-counts` (C-F08-05); el tooltip del contador dice «Por facturar». Resuelta sin preguntar (`DEC-002`): contar todas las facturas de la historia no le dice nada al operario | PI-03; AF-110 |
| D29 | **Detalle** (C-F08-06, modificado): suma la fecha efectiva, las retenciones, `withholdingTotal`, los campos de C-F07-07 y un bloque `operation` según el servicio: báscula (tiquete, modalidad, placa, conductor, pesos, fecha y hora), guía (guía, salida, tiquete, depósitos con CPI, placa, mercancía), montacargas (requiere factura, placa, tipo de vehículo, horas, fecha) o almacenamiento (depósitos con período, fecha límite, tipo de mercancía, valor, moneda y tasa; D55). Los pagos siguen con su estado | P-FAC-03 (H-047) |
| D30 | **Pagos** (C-F08-14, modificado): cada fila suma el servicio de la factura, `fiscalNumberNotApplicable` y el destinatario; filtros por columna (fecha en rango, factura, servicio, destinatario, método) y orden (fecha, monto); sale el filtro de estado (D2). Todos los pagos, de contado y de Facturación | D2; `BA/Billing/Queries/GetPayments/GetPaymentsQuery.cs:9-16` |
| D31 | **Pendientes** (C-F08-17, modificado): la regla de D9 (`PendingDepositReasons`, pura), una fila por depósito con su motivo y los demás, «Facturar a», el valor pendiente (la suma, por depósito, de las líneas de sus períodos por facturar o por refacturar), la factura que abre «Facturar» (la más antigua por facturar; si solo hay anuladas, la más antigua sin refacturar) y los períodos con sus facturas para la fila expandida. Filtros: depósito, documento, cliente, «Facturar a» y motivo (varios); orden: depósito, días, pendiente. Sale `PendingWorkOnly`, que pasa a ser la única regla (`BA/Billing/Queries/GetPendingDeposits/GetPendingDepositsQuery.cs:14`) | AF-109; D9 |
| D32 | **«Facturar» de una anulada sin refacturar:** la fila llama primero a la refacturación de hoy (C-F08-27, `POST billing/invoices/{id}/reissue`) y abre «Facturar» con la factura nueva. Si el operario cancela el diálogo, la nueva queda en Borrador y el depósito sigue pendiente con «Borrador sin SIIGO» | AF-109; `DEC-053` |

### 1.4 Reportes y Póliza (BE-3)

| # | Decisión | Fuente |
| --- | --- | --- |
| D33 | **Cobros por servicio** (P-FAC-08; AF-110, H-049, H-050, H-052): `GET reports/service-charges` (C-F08-18) y su PDF (C-F08-19), con el servicio (`Bascula`, `GuiaSalida` o `Montacargas`) y un rango de fechas de hasta 31 días. Dos bloques con su suma: en báscula y guía, «Contado (pagado)» (modo de pago inmediato) y «Por cobrar (pendiente por facturar)»; en montacargas, «Facturado» (con «Requiere factura») y «No facturado». El de contado lleva el método de cada cobro y, al pie, el total por método («Efectivo», «Transferencia» y otros si los hay), para cuadrar el efectivo que se entrega (AF-132, H-050). Cuenta cada cobro por la fecha en que se hizo (la creación de su factura, en Colombia) y deja fuera los de facturas anuladas. Reemplaza los reportes físicos numerados | AF-110; P-FAC-08; el modo de pago de cada operación (`WeighbridgeCycle.cs:16`, `DispatchGuide.cs:15`, `ForkliftUse.cs:27`) |
| D34 | **Facturación por CPI** (P-FAC-09; AF-111, H-059), `GET reports/deposit-billing` (C-F08-20, modificado) y su PDF (C-F08-21): el encabezado suma la carta porte, el manifiesto, la tasa de ingreso y el valor de la mercancía con su moneda, y trae el importador o el exportador según el depósito (D54); la mercancía, por producto y embalaje, con cantidad y peso de ingreso, despachados y existencias; las facturas, con N.º, fecha efectiva, fecha límite, «Facturado a», valor y observaciones (las anuladas, marcadas, fuera del total, como hoy). Las salidas de hoy se conservan | AF-111; `BA/Reports/Common/DTOs/BillingReportDtos.cs:21-57`; `bodegas-legacy/modulos/mod_facturacion/informecpi.php:119-336` |
| D35 | **Facturación anual** (P-FAC-10; AF-111, H-061), `GET reports/billing-annual` (C-F08-22, modificado) y su PDF (C-F08-23): por mes, la cantidad, el total y el listado de facturas (consecutivo, fecha efectiva, «Facturado a», servicio y valor), con la suma igual al total del mes. Cuenta las facturas con N.º SIIGO y no anuladas, por la fecha efectiva (D15), de todos los servicios; `serviceCategory` pasa a opcional (sin él, todos). Sale el desglose por día | AF-111; `BA/Reports/Queries/GetBillingAnnual/GetBillingAnnualHandler.cs:22-31` |
| D36 | **Póliza para Facturación** (AF-111, H-062): política nueva `PolicyReportAccess` (Admin, ForeignTrade, Billing) en la clase `B/Wms.Api/Controllers/v1/PolicyReportsController.cs:18` (hoy `ForeignTradeAccess`), para sus dos endpoints (C-F08-24). La página (`F/pages/reports/policies.vue:16`) y el menú suman Billing en I-08. Ya liquida sobre el valor en aduanas del levante (F05, D31) | AF-111; `DEC-005` (no quita a nadie) |
| D37 | **Los tres PDF de reportes** llevan el encabezado y el pie del cliente (`BA/Common/Pdf/`: `ClientDocumentHeader`, `ClientHeaderBlock`, `ClientDocumentFooter`; `PEP/` D2 a D4): el título en `#0F172A`, sin número ni código de barras (`PEP/` D16), y en el pie «Generado el {fecha y hora}». Cobros por servicio en carta horizontal; por CPI y anual, en carta vertical. Números con `WmsCulture` (`DEC-082`). El Excel lo arma el frontend con `F/utils/excel-export.ts` desde la misma respuesta (`#,##0` y `#,##0.00`) | PI-30; `DEC-060` §7; `DEC-082` |

### 1.5 Pantallas y componentes (FE)

Cada pantalla aplica `PI/` y `D/contexto/convenciones-tecnicas.md` §3; aquí van las reglas que más la marcan. Las únicas excepciones aprobadas son D7 y D12.

| # | Pantalla | Decisión | PI |
| --- | --- | --- | --- |
| D38 | **Facturas** (`/billing/invoices`; P-FAC-01, P-FAC-02) | Listado sin tarjeta de título (`AppDataTable` en modo `server`). La barra lleva a la izquierda las cuatro pestañas con su contador (D28) y a la derecha «Limpiar filtros» y «Exportar» (Excel de la pestaña activa, con sus filtros, `all=true`); sin acción primaria (`DEC-021`). Una tabla por pestaña con las columnas de D24 a D27: «Pesos (kg)» en una columna con bruto, tara y neto, una línea cada uno (PI-05); la placa en `VehiclePlateTag` en su columna con filtro (PI-06); el destinatario con nombre y NIT en dos líneas; depósitos y mercancía, una línea por valor; un solo estado con `InvoiceStatusBadge` (PI-07); los avisos de almacenamiento en un `AppAlertIcon` junto al valor. Acciones de la fila en el menú ⋮ de `AppRowActions` (más de tres: «Ver detalle», «Facturar», «Pago completo», «Asignar N.º SIIGO» y «Descargar PDF», con `visible` según la regla de D44). La ruta acepta `?tab=`, `?status=` e `?id=` (D57) | PI-01 a PI-08, PI-10; D7 |
| D39 | **Detalle** (drawer; P-FAC-03) | `AppDetailDrawer` `lg`: icono `pi pi-file`, título «Factura {N.º}» o «Factura pendiente de número», estado y subtítulo «{destinatario} · NIT {n} · Vence {fecha}». Secciones: «Servicio» (el bloque de D29 de su tipo), «Líneas» (tabla `flush`, solo lectura, con la marca de línea ajustada y su valor original en un `AppAlertIcon` `info`), «Retenciones» (solo almacenamiento, con el total y «Saldo por cobrar»), «Pagos» (tabla `flush` con fecha, monto, método, referencia y comprobante) e «Historial» (`InvoiceTimeline`). Los avisos de la factura (`DEC-020`) van como mensaje al inicio. El menú «Acciones» lleva todas las acciones de D44; sin pie | PI-12, PI-08, PI-04 |
| D40 | **Facturar** (diálogo; P-FAC-04) | `AppCrudDialog` a dos columnas: encabezado «Facturar» y, debajo, el contexto («Depósito 2026BA00012 · 06/11/2026 – 06/12/2026» o «Tiquete T-48211 · ABC123») (PI-20, con la prop `subtitle` de `AppCrudDialog`, de F07, D58; el diálogo usa también su prop `wide`, D56). Campos: N.º SIIGO (obligatorio; en una factura no fiscal, deshabilitado con «No aplica»: no desaparece, PI-17), fecha de la factura, destinatario (`AppSearchSelect` con los candidatos de C-F07-05, la marca «Facturar a» en la línea secundaria y el «+» de alta rápida, C-F01-141; PI-22) y observaciones. Debajo, la tabla de líneas con el total editable de cada una (`InputNumber` es-CO, PI-27) y, en almacenamiento, la de retenciones con el título «Retenciones de {cliente del depósito}», el porcentaje editable y ✕ para quitar, con la forma de `WithholdingsTable` de F07 (D56); cambiar el destinatario no las cambia (D14). Una franja de una línea con subtotal, IVA, total, retenciones y saldo por cobrar (PI-15), y «Vence el {fecha} · {n} días de pago» (PI-20). Con bloqueo (tasa pendiente), un mensaje de una línea con el enlace a Tasas de cambio y «Facturar» deshabilitado. Pie: «Cancelar» y «Facturar {total}» | PI-16, PI-17, PI-19, PI-20, PI-22, PI-27, PI-30 |
| D41 | **N.º SIIGO** (diálogo; P-FAC-05) | `InvoiceNumberDialog`, en modo «Asignar» (N.º actual «Pendiente de número», sin motivo) o «Corregir» (N.º actual, N.º nuevo y motivo obligatorio de 10 a 500), según la factura (D11, D17) | PI-19, PI-20 |
| D42 | **Pago completo y Registrar pago** (diálogos; P-FAC-06) | Un solo componente, `InvoicePaymentDialog`, en modo «completo» (el saldo por cobrar fijo) o «parcial» (monto hasta el saldo). Encabezado con el N.º y el destinatario en la segunda línea. Fecha de pago (hoy por omisión), método con los dos de D1, referencia y nota (siempre visibles y opcionales, PI-17) y el comprobante opcional de hoy (`POST billing/payments/vouchers`, C-F08-30). Pie: «Registrar {monto}». Reemplaza `PaymentDialog.vue` | PI-17, PI-20, PI-28 (los dos métodos), PI-32 |
| D43 | **Cambiar destinatario** | `UpdateRecipientDialog.vue` se conserva (Borrador, AF-112) y pasa a los candidatos de C-F07-05 con la marca «Facturar a» (D54) y a `AppSearchSelect`; al guardar vuelve a leer el detalle (D52). Con eso `CustomerSelect.vue` queda sin uso | PI-22, PI-32 |
| D44 | **Reglas de las acciones** (`F/features/billing/utils/invoice-action-rules.ts`, se reescribe; pura, con su prueba): «Facturar» en Borrador o Pendiente de aprobación; «Enviar» en Aprobada; «Registrar pago» y «Pago completo» en Aprobada, Enviada, Pago parcial o Vencida con saldo > 0; «Asignar N.º SIIGO» sin número, no fiscal = no, fuera de Borrador, Pendiente y Anulada; «Corregir N.º SIIGO» con número, fuera de Borrador, Pendiente y Anulada; «Cambiar destinatario» y «Editar detalle» en Borrador; «Editar observaciones» salvo en Anulada; «Descargar PDF» siempre; «Refacturar» en Anulada sin reemplazo; «Anular» (peligrosa, con separador) salvo en Pagada, Anulada o con pagos, con el motivo de hoy (`ReasonDialog`) | D10, D11; PI-08, PI-09 |
| D45 | **Depósitos pendientes** (`/billing/pending-deposits`; P-FAC-07) | Listado sin tarjeta de título ni tarjeta de filtros (sale `PendingDepositsFilters.vue`). Barra: a la izquierda las pestañas «Todos», «Período cumplido», «Borrador sin SIIGO» y «Anulada sin refacturar», con su contador (PI-03); a la derecha «Limpiar filtros» y «Exportar». Columnas: expandir, N.º depósito (con `AppAlertIcon` si la tasa falta), días, documento comercial (tipo y número en dos líneas), cliente (nombre y NIT), «Facturar a», valor de la mercancía, motivo (una etiqueta; los otros en su tooltip), pendiente y acciones («Facturar» y «Ver resumen», botones de solo icono con tooltip). La fila expandida usa `DepositTableBlock` (`F/features/foreign-trade/components/DepositTableBlock.vue`) con «Períodos y facturas» (período, fecha límite, factura, estado, valor) y su fila de total; con los tokens del tema, para que se vea bien en oscuro (H-082) | PI-01 a PI-05, PI-07, PI-13, PI-14; AF-111 (H-082); D9, D12 |
| D46 | **Resumen del depósito** (drawer) | `DepositSummaryDrawer`: encabezado con el N.º del depósito; secciones «Mercancía» (producto, ingreso, nacionalizado, despachado, existencias, con fila de total), «Levantes» y «Salidas», tablas `flush`; sin acciones | PI-12, PI-13; D12 |
| D47 | **Pagos** (`/billing/payments`) | Listado de D2: barra con «Limpiar filtros» y «Exportar»; columnas Fecha, Factura (N.º, «Pendiente de número» o «No aplica»), Servicio, Destinatario (nombre y NIT), Monto, Método, Referencia, Comprobante (botón de solo icono que lo abre) y la acción «Ver factura» (abre `/billing/invoices?id=`) | PI-01 a PI-04, PI-08, PI-09 |
| D48 | **Cobros por servicio** (`/billing/reports/service-charges`; P-FAC-08) | Página que no es listado (`PST/` D1 a D6): `<h1 class="sr-only">`, tarjeta de filtros con Servicio, Desde, Hasta y «Consultar», y a la derecha «Exportar Excel» y «Descargar PDF». Dos bloques con el marco de `DepositTableBlock` (franja de título, tabla `small`, fila de total, PI-13, PI-14) y, en el de contado, el total por método al pie. Las columnas de D33 por servicio | PI-01, PI-13 a PI-15, PI-30 |
| D49 | **Facturación por CPI** (`/billing/reports/deposit-billing`; P-FAC-09) | Sale `AppPageHeader` (`TITLE_CARD_PENDING`). Filtro «N.º depósito o CPI» y «Consultar» (la ruta acepta `?number=`); a la derecha «Exportar Excel» y «Descargar PDF». El encabezado del depósito en una franja de una línea (PI-15), con «Importador» o «Exportador» según el depósito (D54); la mercancía y las salidas en tablas con fila de total; las facturas con la anulada en fila roja tenue y `AppAlertIcon` `danger` junto a su número, sin columna de estado (§3 «Aviso junto a un dato») | PI-01, PI-04, PI-14, PI-15; `PST/` D3, D8 |
| D50 | **Facturación anual** (`/billing/reports/annual`; P-FAC-10) | Sale `AppPageHeader`. Filtros Año, Servicio («Todos» por omisión) y «Consultar»; a la derecha «Exportar Excel» y «Descargar PDF». Tabla por mes (mes, facturas, total) con fila expandida para el listado del mes y su suma (PI-13, PI-14) y la fila de total del año | PI-01, PI-13, PI-14; `PST/` D3, D8 |
| D51 | **Dominio y datos simulados** (M12, `P02/` D10). Contratos, fuentes, simulados y componentes nuevos en `F/features/billing/` (`contracts/`, `services/*.source.ts`, `mocks/`, `components/`, `utils/`). La maquetación usa la sesión simulada (`NUXT_PUBLIC_MOCK_SESSION=true`, `?roles=Admin,Billing`), porque el backend lo ocupa el otro agente. Los PDF simulados devuelven un `Blob` ficticio. Las pantallas que ya llaman al API real y solo cambian sus tipos (Póliza y los cinco reportes de C-F01-157 a C-F01-161) no se maquetan: las cambia I-08 (§13) | M12; `P07/` D50, D51 |

### 1.6 Permisos por endpoint (`B/Wms.Domain/Security/WmsPolicyRoles.cs`; `PM/` §5.6, `DEC-005`)

Una política nueva: `PolicyReportAccess` (Admin, ForeignTrade, Billing), solo para Póliza. Las demás ya existen.

| Endpoints | Política | Quién lo usa |
| --- | --- | --- |
| C-F08-01 a C-F08-09, C-F08-12 a C-F08-14, C-F08-17, C-F08-25 a C-F08-31 | `BillingAccess` (la de hoy, `B/Wms.Api/Controllers/v1/BillingController.cs:55` e `InvoiceReissueController.cs:16`) | Admin y Facturación (P-FAC-01 a P-FAC-07, Pagos) |
| C-F08-18 a C-F08-23 | `BillingAccess` (la de hoy, `B/Wms.Api/Controllers/v1/BillingReportsController.cs:19`) | P-FAC-08 a P-FAC-10 |
| C-F08-24 | `PolicyReportAccess` (nueva; antes `ForeignTradeAccess`, `PolicyReportsController.cs:18`) | Póliza: Admin, CE y, desde F08, Facturación |
| C-F08-32 (cobros de contado) | las de hoy de cada endpoint (`ScaleAccess`, `WarehouseAccess`, `ForeignTradeAccess`) | Báscula, Bodega y CE: solo cambia el estado del pago |
| C-F08-10, C-F08-11, C-F08-15, C-F08-16 | retirados (404) | Nadie: los usaban `InvoiceActionsDialog.vue`, `OverrideAmountDialog.vue` y las páginas que I-08 borra |

Ninguna función se pierde: aprobar pasa a «Facturar», sobrescribir a las líneas de «Facturar» (D3) y verificar desaparece porque todo pago nace verificado (AF-110).

### 1.7 Destino de las 7 AF dueñas

| AF | Qué pide | Decisiones | Dónde se construye |
| --- | --- | --- | --- |
| AF-104 | N.º SIIGO corregible con motivo, salvo Anulada | D10, D11, D17, D41, D44 | BE-1 (C-F08-09); FE-1 (P-FAC-05); I-08 (1) |
| AF-107 | Facturas de guías con guía, salida, tiquete, depósitos, placas, CPI, mercancía y embalaje, con filtros | D25, D38 | BE-2 (C-F08-02); FE-1 (pestaña Guía de salida); I-08 (1) |
| AF-109 | Pendientes solo con trabajo pendiente | D9, D12, D31, D32, D45, D46 | BE-2 (C-F08-17); FE-2 (P-FAC-07); I-08 (1) |
| AF-110 | Pestaña de báscula con las columnas del legacy y filtros; reportes de cobros en PDF y Excel; todo pago verificado; pago completo | D1, D2, D5, D7, D18, D19, D24, D30, D33, D38, D42, D47, D48 | BE-1 (pagos), BE-2 (listados y Pagos), BE-3 (cobros por servicio); FE-1, FE-2, FE-3; I-08 (1) y (2) |
| AF-111 | Facturación por CPI como el legacy; anual con el listado; Póliza para Facturación; pendientes en tema oscuro | D34 a D37, D45, D49, D50 | BE-3; FE-2 (tema oscuro), FE-3; I-08 (2) (Póliza en el menú y la página) |
| AF-121 | Cierra H-053 (horómetro), H-066 (lo resuelve la carga de acuerdos de F07, AF-114) y H-068 (el tiquete ya dice que no es factura de venta, `BA/Common/Services/DocumentLegends.cs:11`) | — | **Sin construcción:** se cierra con este plan; ninguna fase la toca |
| AF-122 | «Facturar» en un paso, con el valor precargado y editable, y el vencimiento | D3, D4, D13 a D16, D20 a D23, D40 | BE-1 (C-F08-07, C-F08-08, C-F08-10); FE-1 (P-FAC-04); I-08 (1) |

### 1.8 AF de otras features que F08 muestra o aplica

| AF | Dueña | Qué hace F08 |
| --- | --- | --- |
| AF-105 | F04 | Columnas «Requiere factura» y N.º «Pendiente de número» o «No aplica» en Facturas › Montacargas, en Pagos y en Cobros por servicio («Facturado» y «No facturado»); `P04/` D3 y la nota de su §8.3 |
| AF-106 | F06 | La guía tiene un solo destinatario: Facturas › Guía de salida lo muestra en su columna |
| AF-112 | F07 | «Facturar» toma los días de pago del cliente del depósito (`P07/` D18); la mora cuenta el saldo neto de retenciones (D20) |
| AF-113 | F01 | El valor calculado que «Facturar» precarga ya usa el peso de mercancía (`P01/` D41) |
| AF-123 | F07 | «Facturar» precarga como destinatario el «Facturar a» de la factura de almacenamiento (`P07/` D16); Almacenamiento muestra cliente y «Facturar a» |
| M15 | F01 | El valor de almacenamiento que se factura ya cuenta las salidas por guía (`P01/` D40); el reporte por CPI muestra los despachados |
| AF-75, AF-85 | F05, F01 | Un depósito con el cliente asignado tarde entra a Pendientes con su primer período; sin tasa de la semana, «Facturar» se bloquea (D22) |
| AF-99, AF-129 | F02 | Filtros por columna, orden en el servidor, botones con borde y listados sin tarjeta de título en Facturas, Pendientes y Pagos |
| AF-132 | F02 | Facturación conserva método, referencia y nota (D42), con los dos métodos de D1 |

### 1.9 Avisos nuevos o cambiados (para F09)

F08 **no agrega avisos**: corregir el N.º SIIGO queda en la auditoría (AF-104) y facturar o pagar no avisan. Cambia el texto de uno.

| Evento | Roles | Canal | Cambio |
| --- | --- | --- | --- |
| «Almacenamiento con TRM pendiente» (`BA/Billing/Common/Services/StorageBillingNotifier.cs:237-257`) | Billing | Aplicación, sin correo | El final pasa de «antes de asignar el número SIIGO.» a «antes de facturar.» (D22) |

Los avisos de recálculo de `DEC-022` y de vencimiento siguen igual; su saldo ya es el neto (D20).

### 1.10 Decisiones de la revisión tras F07 (2026-11-29)

Salen de comparar este plan con F07 y sus ajustes para la carga inicial, ya en `fase-2` (§14). Ninguna reabre una decisión del usuario: aplican lo que F07 entregó y `DEC-084`.

| # | Decisión | Fuente |
| --- | --- | --- |
| D52 | **«Cambiar destinatario» vuelve a leer el detalle.** C-F07-06 responde 204 sin cuerpo (`B/Wms.Api/Controllers/v1/BillingController.cs:176-191`), así que `UpdateRecipientDialog` (D43) invalida y vuelve a pedir el detalle (C-F08-06) y, si «Facturar» está abierto, su borrador (C-F08-07), que trae el destinatario nuevo y las mismas retenciones (D14). «Facturar» (C-F08-08) no llama a C-F07-06: aplica la misma regla dentro de su transacción | Nota de `P07/` §8.1 («C-F07-06 responde 204»); código de `fase-2` |
| D53 | **Pagar refresca el estado financiero del cliente del depósito.** Hoy, al registrar un pago, el manejador refresca solo al destinatario (`BA/Billing/Commands/RecordPayment/RecordPaymentHandler.cs:66-70`, `invoice.CustomerId`), mientras la mora y el bloqueo ya son del cliente del depósito (`BA/Billing/Common/Services/BillingService.cs:170-179`; `BA/Billing/Jobs/OverdueSweep.cs:12-32`). C-F08-12 y C-F08-13 refrescan a `DepositCustomerId ?? CustomerId`: pagar la factura de un «Facturar a» desbloquea al cliente en la misma operación, sin esperar el barrido diario | `P07/` D18 y su nota «Mora»; AF-112; CHG-13 |
| D54 | **Importador o exportador** (`DEC-084`; `P07A/` D39). El tercero documental del depósito es el importador en una importación y el exportador en una exportación (`BA/Billing/Common/Services/DepositDocumentaryParty.cs`). En F08: la marca «Facturar a» del selector de destinatario dice «Facturar a de {nombre}», sea importador o exportador (`billTo.importerName` de C-F07-05 trae el que sea); el reporte por CPI (D34, D49) muestra en su encabezado «Importador» o «Exportador» según el depósito, con el campo nuevo `documentaryPartyRole`, y hoy solo busca el rol Importador (`BA/Reports/Queries/GetDepositBilling/GetDepositBillingHandler.cs:29-30`) | `DEC-084`; `P07A/` D39 |
| D55 | **Tipo de mercancía y una regla por depósito** (`DEC-084`; `P07A/` D2, D3 y D24). El cobro de almacenamiento resuelve una sola regla por depósito, con el tipo de mercancía del depósito (`BA/Billing/Common/Services/StorageBillingService.cs:157-164`): la factura de un depósito trae una línea de almacenamiento y, si aplica, la de papelería, así que la tabla de líneas de «Facturar» (D3) es corta; la consolidada sigue con una línea por depósito. El detalle (C-F08-06) muestra el tipo de mercancía de cada depósito en el bloque de almacenamiento («Sin tipo» si no tiene: se cobró con la tarifa general), para que Facturación entienda el valor antes de facturar. Las pestañas, Pendientes y los reportes no suman el tipo: asignarlo es de la vista «Depósitos» (`/billing/deposits`, `P07A/` D34), que F08 no toca | `DEC-084`; `P07A/` D6, D24, D34 |
| D56 | **Lo que F07 ya dejó y F08 reúsa** (PI-32). (1) `AppCrudDialog` ya tiene `subtitle` y `wide` (`F/components/app/AppCrudDialog.vue:33-36`): «Facturar» usa los dos (64rem, el ancho del cobro de montacargas; `large`, de `:38`, es solo para el modal de la tarifa con su simulador); los demás diálogos de F08, solo `subtitle`. (2) El editor de retenciones de «Facturar» copia la tabla de `F/features/rates/components/WithholdingsTable.vue` (bloque `DepositTableBlock`, fila editable con botones de solo icono, base según el tipo) y le suma la columna «Valor»; con `framed` en `false` pinta solo la tabla (`P07R/` D16); no lleva «+ Agregar»: en «Facturar» las retenciones se ajustan o se quitan (`P07/` D54). (3) Las consultas de TanStack van en `F/features/billing/composables/*.queries.ts`, como `billing-deposit.queries.ts`. (4) En el backend, los listados nuevos usan `ListSorting` y `ListFilters`, como `BA/Billing/Deposits/GetBillingDepositsQuery.cs:78-95`. (5) `invoice_withholdings.base_kind` guarda el enum `WithholdingBase` (`B/Wms.Domain/Enums/WithholdingType.cs:18`) y `type` y `percent` siguen la forma de `stakeholder_withholdings` (texto y `numeric(7,4)`). (6) El ciclo por omisión pasó a 15 días (`P07A/` D48) y no cambia nada de F08: los días de pago por omisión siguen en 30 (`BillingService.cs:14`) | Código de `fase-2`; `P07/` D58, D63; `P07A/` D48 |
| D57 | **Enlaces a Facturas con consulta** (revisión del 2026-11-30). `/billing/invoices` lee tres parámetros: `tab` (`weighbridge`, `exit-guides`, `forklift` o `storage`; por omisión, la primera pestaña), `status` (uno o varios estados, que precargan el filtro de la columna «Estado» en las cuatro pestañas, como el filtro compartido de hoy) e `id` (abre el drawer, D6). Los usa el tablero de Facturación, que ya enlaza `?status=Sent`, `?status=Overdue` y `?status=Draft` (`F/pages/billing/index.vue:22-50`) y hoy los lee la página (`F/pages/billing/invoices/index.vue:33`): sin esto, esos accesos dejarían de filtrar. I-08 (1) no cambia el tablero salvo el enlace al detalle (`:114`) | `DEC-005` (ninguna función se pierde); código de `fase-2` |

---

## 2. Contrato (parte 0)

Es la única fuente del frontend para lo que F08 crea, cambia o retira (`PM/` R3). Los endpoints de F01 a F07 que F08 consume sin cambios se citan por su ID.

### 2.0 Convenciones

Rigen `D/planes/sprints-anteriores/paridad-legacy/contrato-api-paridad.md` §0 y C-F01-00 (`P01/` §2.0): base `/api/v1`, JSON en camelCase, enums como texto, `DateOnly` como `yyyy-MM-dd` (día de Colombia), respuesta `{ data, pagination }`, `pageSize` de 1 a 50 con `all=true`, orden con `sortField` (lista blanca) y `sortOrder`, filtros por columna (texto: contiene, sin mayúsculas ni tildes; enums separados por coma; fechas `<campo>From` y `<campo>To`), errores *ProblemDetails* con `description` y `errors[]`. Mensajes de error de C-F01-00 sin cambios («No se puede ordenar por «{campo}».»). IDs: `C-F08-mm` y `QA2-F08-nnn`.

**Lo que F08 consume de otras features:**

| ID | Endpoint | Para qué | Comprobado |
| --- | --- | --- | --- |
| C-F01-141 | `POST stakeholder/quick` | «+» del destinatario en «Facturar» y en «Cambiar destinatario» | Contra `fase-2`: `B/Wms.Api/Controllers/v1/StakeholderController.cs:57` (`HttpPost("quick")`), como su ficha |
| C-F01-157 a C-F01-161 | `GET reports/abandonment-candidates`, `…/abandonment-exits`, `…/daily-outgoing-goods` (y `/pdf`), `…/statistics`, `GET warehouse/movements-report` (y `/pdf`) | I-08 (2) adapta sus páginas, que siguen leyendo `loadingOrderNumber` y `unitMeasure` (`F/features/reports/types/abandonment-reports.ts:18`, `:53`; `daily-outgoing-goods.ts:14`; `index.ts:27`, `:46`, `:111`, `:144`, `:170`) | Contra `fase-2`: el backend ya devuelve `exitNumber`, `packagingName`/`packagingTypeName`, `activeExits` y `pendingExits` (`BA/Reports/Common/DTOs/AbandonmentExitDto.cs:11`, `AbandonmentCandidateDto.cs:12`, `OperationalStatisticsDto.cs:32`, `:53`; `BA/Warehouse/Common/DTOs/DailyOutgoingGoodsReportRowDto.cs:12`, `:18`; `WarehouseStorageMovementsReportDto.cs:67`): difiere del frontend, gana lo integrado |
| C-F07-05 | `GET billing/invoices/{id}/recipient-candidates` | Selector del destinatario en «Facturar» y en «Cambiar destinatario» | Confirmado contra `fase-2`: `BA/Billing/Common/DTOs/InvoiceRecipientCandidateDto.cs` e `invoiceRecipientCandidateSchema` (`F/features/billing/contracts/billing-recipient.ts:42-48`). Un «Facturar a» que no es tercero del depósito sale al final, con `roles` vacío; `billTo.importerName` puede ser un exportador (D54) |
| C-F07-06 | `PATCH billing/invoices/{id}/recipient` | «Cambiar destinatario»; «Facturar» aplica su misma regla | Confirmado contra `fase-2` (`BillingController.cs:176-191`): responde **204 sin cuerpo**; el frontend vuelve a leer el detalle (D52) |
| C-F07-07 | campos `depositCustomerId` y `depositCustomerName` de las facturas | Columnas «Cliente» y «Facturar a» de Almacenamiento y el detalle: F08 integra el fragmento `invoiceDepositCustomerFieldsSchema` en sus esquemas (`P07/` R11) | Confirmado contra `fase-2`: `BA/Billing/Common/DTOs/InvoiceDto.cs:18-19`, `:57-58`; `billing-recipient.ts:49-52` |
| C-F07-54, C-F07-55 | `GET billing/withholdings/types`, `GET billing/withholdings/{stakeholderId}` | El backend de C-F08-07 lee las retenciones del cliente del depósito de la misma tabla (D14, `DEC-085`); el frontend de F08 no los llama | Confirmado contra `fase-2`: `BillingController.cs:576`, `:590`; desde `DEC-085` las retenciones son solo de clientes (`PUT` exige el rol Cliente); tabla `stakeholder_withholdings`; `StorageWithholdings.Calculate` devuelve tipo, rótulo, base, valor base, porcentaje y valor, los campos de `invoiceWithholdingSchema` |

C-F01-108 (`PATCH exits/{id}/guide/payment-mode`) lo usa F06; F08 no lo necesita: la guía pendiente se factura y se paga con C-F08-08, C-F08-12 y C-F08-13. Su manejador sí cambia el estado del pago que crea (C-F08-32).

### 2.1 Índice

| ID | Endpoint | Cambio | Política | Consume | Fase |
| --- | --- | --- | --- | --- | --- |
| **A · Listados y detalle de facturas** |  |  |  |  |  |
| C-F08-01 | `GET billing/invoices/weighbridge` | nuevo (D5, D24) | `BillingAccess` | Facturas › Báscula | BE-2 |
| C-F08-02 | `GET billing/invoices/exit-guides` | nuevo (D5, D25) | `BillingAccess` | Facturas › Guía de salida | BE-2 |
| C-F08-03 | `GET billing/invoices/forklift` | nuevo (D5, D26) | `BillingAccess` | Facturas › Montacargas | BE-2 |
| C-F08-04 | `GET billing/invoices/storage` | nuevo (D5, D27) | `BillingAccess` | Facturas › Almacenamiento | BE-2 |
| C-F08-05 | `GET billing/invoices/to-invoice-counts` | nuevo (D28) | `BillingAccess` | Contadores de las pestañas | BE-2 |
| C-F08-06 | `GET billing/invoices/{id}` | modificado (D29): fecha, retenciones, bloque del servicio, C-F07-07 | `BillingAccess` | Detalle (drawer) | BE-1 (fecha, retenciones) y BE-2 (bloque) |
| **B · Facturar y N.º SIIGO** |  |  |  |  |  |
| C-F08-07 | `GET billing/invoices/{id}/issue-draft` | nuevo (D14) | `BillingAccess` | «Facturar» | BE-1 |
| C-F08-08 | `PATCH billing/invoices/{id}/issue` | nuevo (D3, D4, D13, D15, D16, D21) | `BillingAccess` | «Facturar» | BE-1 |
| C-F08-09 | `PATCH billing/invoices/{id}/number` | modificado (D11, D17): asignar o corregir con motivo | `BillingAccess` | «Asignar N.º SIIGO» y «Corregir N.º SIIGO» | BE-1 |
| C-F08-10 | `PATCH billing/invoices/{id}/approve` | retirado (D13) | — | — | BE-1 |
| C-F08-11 | `POST billing/invoice-items/{id}/override` | retirado (D3) | — | — | BE-1 |
| **C · Pagos** |  |  |  |  |  |
| C-F08-12 | `POST billing/invoices/{invoiceId}/payments/full` | nuevo (D19) | `BillingAccess` | «Pago completo» | BE-1 |
| C-F08-13 | `POST billing/invoices/{invoiceId}/payments` | modificado: regla (saldo neto, D20; mensaje de D22) | `BillingAccess` | «Registrar pago» | BE-1 |
| C-F08-14 | `GET billing/payments` | modificado (D2, D30) | `BillingAccess` | Pagos | BE-2 |
| C-F08-15 | `PATCH billing/payments/{id}/verify` | retirado (D18) | — | — | BE-1 |
| C-F08-16 | `PATCH billing/payments/{id}/reject` | retirado (D18) | — | — | BE-1 |
| C-F08-32 | cobros de contado: C-F03-05, C-F03-07 (sobre C-F01-110), C-F03-09, C-F04-21, C-F06-05 y C-F01-108 | modificado: regla (el pago nace verificado, D18); forma igual | las de hoy | Báscula, Bodega y CE | BE-1 |
| **D · Pendientes** |  |  |  |  |  |
| C-F08-17 | `GET billing/pending-deposits` | modificado (D9, D31) | `BillingAccess` | Depósitos pendientes | BE-2 |
| **E · Reportes** |  |  |  |  |  |
| C-F08-18 | `GET reports/service-charges` | nuevo (D33) | `BillingAccess` | Cobros por servicio | BE-3 |
| C-F08-19 | `GET reports/service-charges/pdf` | nuevo (D33, D37) | `BillingAccess` | Cobros por servicio | BE-3 |
| C-F08-20 | `GET reports/deposit-billing` | modificado (D34) | `BillingAccess` | Facturación por CPI | BE-3 |
| C-F08-21 | `GET reports/deposit-billing/pdf` | nuevo (D34, D37) | `BillingAccess` | Facturación por CPI | BE-3 |
| C-F08-22 | `GET reports/billing-annual` | modificado (D35) | `BillingAccess` | Facturación anual | BE-3 |
| C-F08-23 | `GET reports/billing-annual/pdf` | nuevo (D35, D37) | `BillingAccess` | Facturación anual | BE-3 |
| C-F08-24 | `GET reports/policies` y `GET reports/policies/detail` | modificado: política (D36); forma igual | `PolicyReportAccess` | Póliza | BE-3 |
| **F · De hoy, sin cambios de forma (los maqueta F08)** |  |  |  |  |  |
| C-F08-25 | `PATCH billing/invoices/{id}/send` | sin cambios | `BillingAccess` | Drawer: «Enviar» | — |
| C-F08-26 | `PATCH billing/invoices/{id}/cancel` | sin cambios | `BillingAccess` | Drawer: «Anular» | — |
| C-F08-27 | `POST billing/invoices/{id}/reissue` | sin cambios | `BillingAccess` | Drawer: «Refacturar»; Pendientes (D32) | — |
| C-F08-28 | `GET billing/invoices/{id}/pdf` | sin cambios de forma (el PDF cambia, D23) | `BillingAccess` | Fila y drawer: «Descargar PDF» | BE-1 (contenido) |
| C-F08-29 | `PATCH billing/invoices/{id}` | sin cambios | `BillingAccess` | Drawer: «Editar observaciones» y «Editar detalle» | — |
| C-F08-30 | `POST billing/payments/vouchers` | sin cambios | `BillingAccess` | Comprobante del pago | — |
| C-F08-31 | `GET billing/pending-deposits/{warehouseStorageId}/summary` | sin cambios | `BillingAccess` | «Ver resumen» (D12) | — |

### 2.2 Fichas

#### Grupo A — Listados y detalle (BE-2; el detalle también en BE-1)

##### C-F08-01 · `GET billing/invoices/weighbridge` (nuevo)
- **Política:** `BillingAccess`. **Qué hace:** las facturas de báscula (la categoría `Bascula` de `InvoiceServiceCategoryCodes`), con los datos del ciclo de báscula (D24).
- **Filtros:** `invoiceNumber`, `ticketNumber`, `vehiclePlate`, `driverName`, `modality`, `deposit` (número del depósito o documento comercial), `recipient` (nombre o NIT), `status` (enum `InvoiceStatus`, varios), `weighedAtFrom` y `weighedAtTo` (`DateOnly`). **Orden:** lista blanca `invoiceNumber`, `ticketNumber`, `weighedAt`, `total`, `pendingAmount`; por defecto `weighedAt` desc. **Paginación:** C-F01-00.
- **Respuesta 200:** `pagedSchema(weighbridgeInvoiceRowSchema)`:

```jsonc
{ "data": [{
  "id": "…", "invoiceNumber": null, "fiscalNumberNotApplicable": false, "isNonFiscal": false,
  "status": "Draft", "total": 45000, "pendingAmount": 45000, "invoiceDate": null, "dueDate": null, "createdAt": "2026-11-18T12:42:00Z",
  "recipient": { "kind": "Registered", "customerId": "…", "name": "Cliente A", "idNumber": "900000001" },
  "ticketNumber": "T-48211", "weighedAt": "2026-11-18T12:42:00Z", "modalityName": "Importación",
  "vehiclePlate": "ABC123", "isDuplicateEntry": false, "driverName": "Conductor 1",
  "grossWeightKg": 32400, "tareWeightKg": 14200, "netWeightKg": 18200,
  "deposits": [{ "number": "2026BA00012", "documentNumber": "CP 4410" }]
}], "pagination": { "pageIndex": 1, "pageSize": 10, "totalCount": 1, "totalPages": 1 } }
```

- **Errores:** los de C-F01-00. **Zod:** `weighbridgeInvoiceQuerySchema` (petición) y `weighbridgeInvoicesResponseSchema`.

##### C-F08-02 · `GET billing/invoices/exit-guides` (nuevo)
- **Política:** `BillingAccess`. **Qué hace:** las facturas de la guía de salida, una por guía, también en la global (D25).
- **Filtros:** `invoiceNumber`, `guideNumber`, `exitNumber`, `ticketNumber`, `vehiclePlate`, `deposit`, `document` (CPI), `merchandise` (producto o embalaje), `recipient`, `status` (varios), `issuedAtFrom` y `issuedAtTo`. **Orden:** `invoiceNumber`, `guideNumber`, `exitNumber`, `issuedAt`, `total`, `pendingAmount`; por defecto `issuedAt` desc.
- **Respuesta 200:** `pagedSchema(exitGuideInvoiceRowSchema)`: los campos comunes de C-F08-01 más `"guideNumber": "2026S00008", "exitNumber": "2026SM00011", "ticketNumber": "2026T00050" | null, "issuedAt": "…", "vehiclePlate": "XYZ987", "deposits": [{ "number": "2026BA00014", "documentNumber": "CP 2214" }], "merchandise": [{ "productName": "Harina", "packagingName": "Sacos", "quantity": 300 }]`.
- **Errores:** los de C-F01-00. **Zod:** `exitGuideInvoiceQuerySchema` y `exitGuideInvoicesResponseSchema`.

##### C-F08-03 · `GET billing/invoices/forklift` (nuevo)
- **Política:** `BillingAccess`. **Qué hace:** las facturas de montacargas, con y sin factura (D26).
- **Filtros:** `requiresInvoice` (booleano), `invoiceNumber`, `vehiclePlate`, `vehicleType`, `recipient`, `status` (varios), `usedAtFrom` y `usedAtTo`. **Orden:** `invoiceNumber`, `usedAt`, `hours`, `total`; por defecto `usedAt` desc.
- **Respuesta 200:** `pagedSchema(forkliftInvoiceRowSchema)`: los campos comunes más `"requiresInvoice": false, "usedAt": "…", "vehiclePlate": "XYZ987", "vehicleTypeLabel": "Sencillo", "hours": 0.5, "subTotal": 60000, "taxAmount": 0`. Con `fiscalNumberNotApplicable: true` la pantalla muestra «No aplica».
- **Errores:** los de C-F01-00. **Zod:** `forkliftInvoiceQuerySchema` y `forkliftInvoicesResponseSchema`.

##### C-F08-04 · `GET billing/invoices/storage` (nuevo)
- **Política:** `BillingAccess`. **Qué hace:** las facturas de almacenamiento, una fila por factura; la consolidada lista sus depósitos (D27).
- **Filtros:** `invoiceNumber`, `deposit`, `depositCustomer`, `recipient` («Facturar a»), `status` (varios), `periodFrom` y `periodTo` (se cruzan con el período). **Orden:** `invoiceNumber`, `periodStart`, `total`, `pendingAmount`; por defecto `periodStart` desc.
- **Respuesta 200:** `pagedSchema(storageInvoiceRowSchema)`: los campos comunes, los de C-F07-07 (`depositCustomerId`, `depositCustomerName`) y `"isConsolidated": false, "deposits": [{ "number": "2026BA00012", "documentNumber": "CP 4410", "periodStart": "2026-11-06", "periodEnd": "2026-12-06", "limitDate": "2026-12-09" }], "withholdingTotal": 0, "alerts": ["Tasa de cambio pendiente"]`.
- **Errores:** los de C-F01-00. **Zod:** `storageInvoiceQuerySchema` y `storageInvoicesResponseSchema`.

##### C-F08-05 · `GET billing/invoices/to-invoice-counts` (nuevo)
- **Política:** `BillingAccess`. **Petición:** sin parámetros. **Qué hace:** las facturas por facturar (Borrador o Pendiente de aprobación) de cada pestaña (D28).
- **Respuesta 200:** `dataSchema(invoiceTabCountsSchema)`: `{ "weighbridge": 3, "exitGuides": 1, "forklift": 0, "storage": 12 }`. **Errores:** ninguno propio (401 y 403 de la política). **Zod:** `invoiceTabCountsResponseSchema`.

##### C-F08-06 · `GET billing/invoices/{id}` (modificado)
- **Política:** `BillingAccess`. **Petición:** el `id` en la ruta. **Qué cambia:** suma `category`, `invoiceDate`, `effectiveDate`, `withholdingTotal`, `withholdings` (tipo, rótulo, porcentaje, base, valor base y valor), los campos de C-F07-07 y el bloque `operation` de D29 (BE-2; en BE-1 llega `null`). El resto, como hoy (`B/Wms.Application/Billing/Common/DTOs/InvoiceDto.cs:44-100`). `pendingAmount` es el saldo neto (D20).
- **Respuesta 200:** `dataSchema(invoiceDetailSchema)`; el bloque, por ejemplo en báscula: `"operation": { "kind": "Weighbridge", "ticketNumber": "T-48190", "weighedAt": "…", "modalityName": "Exportación", "vehiclePlate": "KLM456", "isDuplicateEntry": false, "driverName": "Conductor 3", "grossWeightKg": 28600, "tareWeightKg": 13100, "netWeightKg": 15500 }`.
- **Errores:** 404 «Factura con ID {id} no encontrada.» (de hoy). **Zod:** `invoiceDetailResponseSchema`.

#### Grupo B — Facturar y N.º SIIGO (BE-1)

##### C-F08-07 · `GET billing/invoices/{id}/issue-draft` (nuevo)
- **Política:** `BillingAccess`. **Petición:** sin parámetros (D14).
- **Respuesta 200:** `dataSchema(invoiceIssueDraftSchema)`:

```jsonc
{ "data": {
  "invoiceId": "…", "category": "Almacenamiento",
  "contextLabel": "Depósito 2026BA00012 · 06/11/2026 – 06/12/2026",
  "requiresFiscalNumber": true,
  "suggestedInvoiceDate": "2026-11-19", "minInvoiceDate": "2026-11-06",
  "recipient": { "kind": "Registered", "customerId": "…", "name": "Importador X SAS", "idNumber": "900000010",
                 "billTo": { "scope": "Importer", "importerName": "Importador X SAS" } },
  "lines": [{ "id": "…", "lineNumber": 1, "description": "Almacenamiento 06/11 – 06/12", "taxRate": 19,
              "subTotal": 200000, "taxAmount": 38000, "total": 238000, "isOverridden": false }],
  "calculated": { "subTotal": 200000, "taxAmount": 38000, "total": 238000 },
  "paymentTermDays": 30, "paymentTermCustomerName": "Cliente A",
  "withholdingsApply": true, "withholdingsCustomerName": "Cliente A",
  "withholdings": [
    { "type": "Retefuente", "label": "Retención en la fuente", "base": "Subtotal", "percent": 2.5, "baseAmount": 200000, "amount": 5000 },
    { "type": "ReteIca", "label": "ReteICA", "base": "Subtotal", "percent": 0.966, "baseAmount": 200000, "amount": 1932 },
    { "type": "ReteIva", "label": "ReteIVA", "base": "Vat", "percent": 15, "baseAmount": 38000, "amount": 5700 }
  ],
  "blocker": null
} }
```

- `recipient.billTo.importerName` puede ser un exportador (D54). `blocker` lleva el mensaje del bloqueo de D22 si la tasa de un depósito está pendiente. `withholdings` trae las retenciones del cliente del depósito (`withholdingsCustomerName`), aunque el destinatario sea su «Facturar a» (`DEC-085`). `withholdingsApply` es falso fuera de almacenamiento, y entonces `withholdings` va vacía y `withholdingsCustomerName` nulo.
- **Errores:** 404 «Factura con ID {id} no encontrada.»; 400 «Solo se facturan facturas en borrador o pendientes de aprobación.». **Zod:** `invoiceIssueDraftResponseSchema`.

##### C-F08-08 · `PATCH billing/invoices/{id}/issue` (nuevo)
- **Política:** `BillingAccess`. **Qué hace:** «Facturar» (D13): destinatario, líneas, N.º SIIGO, fecha, observaciones y retenciones; aprueba con el vencimiento (R5). El usuario sale del token.

| Campo | Tipo | Obligatorio | Regla |
| --- | --- | --- | --- |
| `invoiceNumber` | string o nulo | sí si la factura es fiscal | Hasta 50; único; nulo en una no fiscal |
| `invoiceDate` | `DateOnly` | sí | Entre el día de creación de la factura y hoy (Colombia) |
| `recipient` | objeto o nulo | no | Nulo = el de la factura. `{ customerId }` o `{ unregisteredRecipient }`, con la regla de C-F07-06 |
| `lines` | lista | sí | Todas las líneas de la factura: `{ id, total }`; una línea cambiada, con total > 0 y no ajustada antes |
| `withholdings` | lista | sí (puede ir vacía) | Solo almacenamiento: `{ type, percent }`, tipo de `WithholdingType` sin repetir, porcentaje > 0 y hasta 100 con hasta 4 decimales; suma de valores < total (R3) |
| `notes` | string o nulo | no | Hasta 500 |

- **Respuesta 200:** la de C-F08-06. **Zod:** `invoiceIssueSchema` (petición) y `invoiceDetailResponseSchema`.
- **Errores:** 400 «Solo se facturan facturas en borrador o pendientes de aprobación.»; 400 «Digite el N.º SIIGO.»; 400 «Una factura en cero no requiere número fiscal.» (de hoy, `Invoice.cs:559`); 400 «El número de factura no puede superar 50 caracteres.» (de hoy); 409 «Ya existe una factura con el número '{n.º}'.» (de hoy); 400 «La fecha de la factura debe estar entre el {dd/MM/yyyy} y hoy.»; 400 «Falta la tasa de cambio de la semana de ingreso del depósito {n.º}: regístrela en Tasas de cambio antes de facturar.»; 400 «Las líneas no corresponden a la factura.»; 400 «El valor de la línea {n} debe ser mayor que cero.»; 409 «La línea {n} ya fue ajustada; no se puede ajustar otra vez.»; 400 «Las retenciones solo aplican a las facturas de almacenamiento.»; 400 «La retención «{rótulo}» está repetida.» (de F07); 400 «El porcentaje de «{rótulo}» debe ser mayor que 0 y hasta 100.» (de F07); 400 «Las retenciones deben sumar menos que el total de la factura.»; 400 «Las observaciones no pueden superar 500 caracteres.»; los del destinatario de C-F07-06 («El tercero no está relacionado con la factura ni es cliente.»); 404 «Factura con ID {id} no encontrada.».

##### C-F08-09 · `PATCH billing/invoices/{id}/number` (modificado)
- **Política:** `BillingAccess`. **Qué cambia:** asigna (sin motivo) o corrige (con motivo) según D17; la petición suma `reason`.

| Campo | Tipo | Obligatorio | Regla |
| --- | --- | --- | --- |
| `invoiceNumber` | string | sí | Hasta 50; único; distinto del actual |
| `reason` | string o nulo | sí al corregir | 10 a 500; se ignora al asignar |

- **Respuesta 200:** la de C-F08-06. **Zod:** `invoiceNumberUpdateSchema` (petición) y `invoiceDetailResponseSchema`.
- **Errores:** 400 «El número de factura (SIIGO) es obligatorio.» (de hoy); 400 «El número de factura no puede superar 50 caracteres.» (de hoy); 400 «Una factura en cero no requiere número fiscal.» (de hoy); 400 «El N.º SIIGO de una factura en borrador se asigna al facturar.»; 400 «No se cambia el N.º SIIGO de una factura anulada.»; 400 «Digite el motivo de la corrección, de 10 a 500 caracteres.»; 400 «El número nuevo es igual al actual.»; 409 «Ya existe una factura con el número '{n.º}'.» (de hoy); 404 de hoy.

##### C-F08-10 · `PATCH billing/invoices/{id}/approve` (retirado)
- Responde 404. Lo reemplaza C-F08-08 (D13). Se borran `ApproveInvoiceCommand` y `ApproveInvoiceHandler`; `BillingControllerSurfaceTests` (`B/Wms.Tests/Api/BillingControllerSurfaceTests.cs`) suma que no vuelva. **Zod:** no aplica.

##### C-F08-11 · `POST billing/invoice-items/{id}/override` (retirado)
- Responde 404. Lo reemplazan las líneas de C-F08-08 (D3). Se borran `OverrideBillingAmount/*` y su request (`BillingController.cs:75-101`, `:754-756`); la sobrescritura de la línea (`InvoiceItem.Override`) se conserva, porque la usa «Facturar». `BillingControllerSurfaceTests` suma que no vuelva. **Zod:** no aplica.

#### Grupo C — Pagos (BE-1 y BE-2)

##### C-F08-12 · `POST billing/invoices/{invoiceId}/payments/full` (nuevo)
- **Política:** `BillingAccess`. **Qué hace:** registra un pago por el saldo por cobrar (D19), verificado por el usuario del token, y refresca el estado financiero del cliente del depósito (D53).

| Campo | Tipo | Obligatorio | Regla |
| --- | --- | --- | --- |
| `paymentDate` | fecha y hora | no | Hoy por omisión; no posterior a hoy (Colombia) |
| `paymentMethod` | enum `PaymentMethod` | sí | Los seis del backend (D1: la pantalla ofrece dos) |
| `referenceNumber` | string o nulo | no | Hasta 100 |
| `notes` | string o nulo | no | Hasta 500 |
| `voucherUrl`, `voucherFileName` | string o nulo | no | La ruta de C-F08-30 (regla de hoy, `RecordPaymentValidator.cs:20-27`) |

- **Respuesta 201:** `dataSchema(invoicePaymentSchema)`, con `amount` = el saldo y `status` = `Verified`. **Zod:** `invoiceFullPaymentSchema` (petición) y `invoicePaymentResponseSchema`.
- **Errores:** 400 «La factura está en borrador. Factúrela antes de registrar un pago.» (D22); 400 «No se puede registrar un pago en una factura cancelada.» (de hoy); 400 «La factura ya está completamente pagada.» (de hoy); 400 «La factura no tiene saldo por pagar.»; 400 «La fecha de pago no puede ser posterior a hoy.»; 400 «El método de pago no es válido.» (de hoy); 400 el del comprobante de hoy; 404 «Factura con ID {id} no encontrada.» (de hoy).

##### C-F08-13 · `POST billing/invoices/{invoiceId}/payments` (modificado: regla)
- **Política:** `BillingAccess`. **Qué cambia:** el monto se compara con el saldo neto (D20); el mensaje de Borrador y Pendiente de aprobación pasa al de D22; la fecha no puede ser posterior a hoy; y refresca el estado financiero del cliente del depósito (D53). **Petición:** `RecordPaymentRequest` (`BillingController.cs:771-781`), la de hoy. **Respuesta 201:** `dataSchema(invoicePaymentSchema)`, con `status` = `Verified` (como hoy, FAC-9). **Errores:** los de hoy («El monto del pago debe ser mayor a cero.», «El monto del pago excede el saldo pendiente.», «El método de pago no es válido.») más los de D22 y de la fecha. **Zod:** `invoicePaymentCreateSchema` (petición) y `invoicePaymentResponseSchema`.

##### C-F08-14 · `GET billing/payments` (modificado)
- **Política:** `BillingAccess`. **Qué cambia:** filtros por columna y orden (D30); sale `status` como filtro; la fila suma `serviceCategory`, `fiscalNumberNotApplicable`, `recipientName` y `recipientIdNumber` (hoy `customerName`, que se conserva).
- **Filtros:** `paymentDateFrom` y `paymentDateTo`, `invoiceNumber`, `serviceCategory` (varios), `recipient`, `paymentMethod` (varios). **Orden:** `paymentDate`, `amount`, `invoiceNumber`; por defecto `paymentDate` desc. **Paginación:** C-F01-00 (hoy 25 por página en la pantalla, `payments/index.vue:35`; pasa al tope de 50).
- **Respuesta 200:** `pagedSchema(paymentListItemSchema)`. **Errores:** los de C-F01-00. **Zod:** `paymentListQuerySchema` y `paymentListResponseSchema`.

##### C-F08-15 · `PATCH billing/payments/{id}/verify` y C-F08-16 · `PATCH billing/payments/{id}/reject` (retirados)
- Responden 404 (D18). Se borran `VerifyPayment/*`, `RejectPayment/*` y `RejectPaymentRequest` (`BillingController.cs:429-466`, `:783`); `BillingService.RecalculatePendingAmountAsync` se borra si queda sin uso (`git grep`). `BillingControllerSurfaceTests` suma que no vuelvan. **Zod:** no aplica.

##### C-F08-32 · Cobros de contado (modificado: regla)
- **Endpoints:** C-F03-05 (`POST weighbridge/storage/process-payment`), C-F03-07 (`POST weighbridge/output/process-payment`, sobre C-F01-110), C-F03-09 (`POST weighbridge/weighing-only/process-payment`), C-F04-21 (`POST warehouse/forklift-uses/{id}/end`), C-F06-05 (`POST exits/{id}/confirm`) y C-F01-108 (`PATCH exits/{id}/guide/payment-mode`). **Política:** la de hoy de cada uno.
- **Qué cambia:** el pago de contado que crean nace `Verified`, con `VerifiedById` = el usuario que cobra (D18). **Petición:** la de hoy de cada uno. **Respuesta:** la de hoy; si muestra el estado del pago, ahora dice `Verified`. **Errores:** los de hoy. **Zod:** sin cambio de forma.

#### Grupo D — Pendientes (BE-2)

##### C-F08-17 · `GET billing/pending-deposits` (modificado)
- **Política:** `BillingAccess`. **Qué cambia:** solo los depósitos de D9; motivo y motivos; «Facturar a»; pendiente; factura a facturar; períodos con sus facturas; filtros y orden de C-F01-00. Sale `pendingWorkOnly`.
- **Filtros:** `warehouseStorageNumber`, `document`, `customer` (nombre o NIT), `billTo`, `reason` (`Cancelled`, `DraftClosedPeriod`, `CurrentPeriod`; varios). **Orden:** `warehouseStorageNumber`, `daysOpen`, `pendingAmount`; por defecto `daysOpen` desc. Además `reasonCounts` en la respuesta, para las pestañas.
- **Respuesta 200:** `pendingDepositsResponseSchema`:

```jsonc
{ "data": [{
  "id": "…", "warehouseStorageNumber": "2026BA00012", "daysOpen": 43,
  "commercialDocument": { "type": "Carta porte", "number": "4410" },
  "customer": { "id": "…", "name": "Cliente A", "idNumber": "900000001" },
  "billTo": { "id": "…", "name": "Importador X SAS", "idNumber": "900000010" },
  "cargoValue": 90000, "currency": "USD", "trmMissing": false,
  "reason": "CurrentPeriod", "otherReasons": [],
  "pendingAmount": 272600,
  "invoiceToIssue": { "invoiceId": "…", "action": "Issue" },
  "periods": [
    { "periodId": "…", "periodStart": "2026-10-06", "periodEnd": "2026-11-05", "limitDate": "2026-11-08",
      "invoiceId": "…", "invoiceNumber": "FE-10101", "status": "Paid", "total": 272600, "pending": false },
    { "periodId": "…", "periodStart": "2026-11-06", "periodEnd": "2026-12-06", "limitDate": "2026-12-09",
      "invoiceId": "…", "invoiceNumber": null, "status": "Draft", "total": 272600, "pending": true }
  ]
}],
  "pagination": { "pageIndex": 1, "pageSize": 10, "totalCount": 1, "totalPages": 1 },
  "reasonCounts": { "Cancelled": 1, "DraftClosedPeriod": 1, "CurrentPeriod": 9 } }
```

- `invoiceToIssue.action` es `Issue` (abre «Facturar») o `Reissue` (refactura primero, D32).
- **Errores:** los de C-F01-00. **Zod:** `pendingDepositQuerySchema` y `pendingDepositsResponseSchema`.

#### Grupo E — Reportes (BE-3)

##### C-F08-18 · `GET reports/service-charges` (nuevo)
- **Política:** `BillingAccess` (`BillingReportsController`). **Petición:** `service` (`Bascula`, `GuiaSalida` o `Montacargas`, obligatorio), `from` y `to` (`DateOnly`, obligatorios; `to` ≥ `from`; hasta 31 días).
- **Respuesta 200:** `dataSchema(serviceChargesReportSchema)`: `service`, `from`, `to`, `generatedAt` y dos bloques `{ "kind": "Paid" | "Pending" | "Invoiced" | "NotInvoiced", "label": "Contado (pagado)", "rows": [ … ], "total": 90000, "totalsByMethod": [{ "method": "Cash", "label": "Efectivo", "total": 45000 }] }` (`totalsByMethod` solo en `Paid`), y `grandTotal`. Cada fila, según el servicio: báscula `ticketNumber`, `chargedAt`, `modalityName`, `vehiclePlate`, `driverName`, `netWeightKg`, `recipientName`, `paymentMethod` (o nulo), `invoiceNumber`, `total`; guía `chargedAt`, `guideNumber`, `exitNumber`, `deposits`, `documents`, `vehiclePlate`, `merchandise`, `recipientName`, `paymentMethod`, `invoiceNumber`, `total`; montacargas `chargedAt`, `vehiclePlate`, `vehicleTypeLabel`, `hours`, `recipientName`, `invoiceNumber` (o «No aplica»), `subTotal`, `taxAmount`, `total`.
- **Errores:** 400 «Elija el servicio del reporte.»; 400 «La fecha final no puede ser anterior a la inicial.»; 400 «El reporte admite hasta 31 días.». **Zod:** `serviceChargesQuerySchema` y `serviceChargesResponseSchema`.

##### C-F08-19 · `GET reports/service-charges/pdf` (nuevo)
- **Política:** `BillingAccess`. **Petición:** la de C-F08-18. **Respuesta 200:** `application/pdf` (`cobros-{servicio}-{desde}-{hasta}.pdf`), carta horizontal, con el encabezado y el pie del cliente (D37). **Errores:** los de C-F08-18. **Zod:** no aplica (archivo).

##### C-F08-20 · `GET reports/deposit-billing` (modificado)
- **Política:** `BillingAccess`. **Petición:** `warehouseStorageNumber` (de hoy). **Qué cambia:** D34.
- **Respuesta 200:** `dataSchema(depositBillingReportSchema)`: lo de hoy (`BillingReportDtos.cs:21-57`) más `currency`, `cargoValue`, `cargoValueCop` y `documentaryPartyRole` (`Importer`, `Exporter` o nulo; `importerName` trae el que sea, D54) en el encabezado; los productos con `packagingName`, `receivedWeightKg`, `dispatchedWeightKg` y `currentWeightKg`; y en cada factura `effectiveDate` (sale `invoiceDate` de hoy, que era `CreatedAt`). **Errores:** los de hoy (400 sin número; 404 «No existe el depósito {n.º}.»). **Zod:** `depositBillingResponseSchema`.

##### C-F08-21 · `GET reports/deposit-billing/pdf` (nuevo)
- **Política:** `BillingAccess`. **Petición:** la de C-F08-20. **Respuesta 200:** `application/pdf` (`facturacion-cpi-{n.º}.pdf`), carta vertical (D37). **Errores:** los de C-F08-20. **Zod:** no aplica (archivo).

##### C-F08-22 · `GET reports/billing-annual` (modificado)
- **Política:** `BillingAccess`. **Petición:** `year` (de hoy) y `serviceCategory` (opcional; sin él, todos). **Qué cambia:** D35.
- **Respuesta 200:** `dataSchema(billingAnnualReportSchema)`: `{ "year": 2026, "serviceCategory": null, "months": [{ "month": 11, "invoiceCount": 3, "totalAmount": 362600, "invoices": [{ "invoiceId": "…", "invoiceNumber": "FE-10101", "effectiveDate": "2026-11-09", "billedTo": "Importador X SAS", "serviceCategory": "Almacenamiento", "total": 272600 }] }], "totals": { "invoiceCount": 4, "totalAmount": 462600 } }`. Sale `days`. **Errores:** los de hoy (400 con año o categoría no válidos). **Zod:** `billingAnnualResponseSchema`.

##### C-F08-23 · `GET reports/billing-annual/pdf` (nuevo)
- **Política:** `BillingAccess`. **Petición:** la de C-F08-22. **Respuesta 200:** `application/pdf` (`facturacion-anual-{año}.pdf`), carta vertical (D37). **Errores:** los de C-F08-22. **Zod:** no aplica (archivo).

##### C-F08-24 · `GET reports/policies` y `GET reports/policies/detail` (modificado: política)
- **Política:** `PolicyReportAccess` (Admin, ForeignTrade, Billing; D36). **Petición:** la de hoy (`year`; el detalle, `GetPoliciesDetailQuery`). **Respuesta 200:** la de hoy (`B/Wms.Api/Controllers/v1/PolicyReportsController.cs:25-45`). **Errores:** los de hoy, y 403 para los roles fuera de la política. **Zod:** no aplica (la forma no cambia; la página conserva sus tipos de hoy).

#### Grupo F — De hoy, sin cambios de forma

Las fichas son las de hoy (`B/Wms.Api/Controllers/v1/BillingController.cs` e `InvoiceReissueController.cs`); F08 solo escribe sus esquemas (§2.3) para maquetarlos. Política de todos: `BillingAccess`.

| ID | Ruta (base) | Petición | Respuesta | Errores | Zod |
| --- | --- | --- | --- | --- | --- |
| C-F08-25 | `PATCH billing/invoices/{id}/send` (`:235`) | Sin cuerpo | 200, el detalle (C-F08-06) | 400 «Solo se pueden enviar facturas aprobadas.»; 404 de hoy | `invoiceDetailResponseSchema` |
| C-F08-26 | `PATCH billing/invoices/{id}/cancel` (`:255`) | `CancelInvoiceRequest`: `reason`, de 10 a 500 | 200, el detalle | 400 «El motivo de anulación debe tener al menos 10 caracteres.»; 400 «No se puede cancelar una factura pagada.»; 400 «La factura ya está anulada.»; 400 con pagos (`InvoiceCancellationPolicy.cs:37`) | `invoiceCancelSchema`, `invoiceDetailResponseSchema` |
| C-F08-27 | `POST billing/invoices/{id}/reissue` (`InvoiceReissueController.cs:29`) | Sin cuerpo | 200, el detalle de la factura nueva en Borrador | 409 de `BA/Billing/Common/Services/ReissueMessages.cs` (ya refacturada) y los de `Invoice.CreateReissueOf` | `invoiceDetailResponseSchema` |
| C-F08-28 | `GET billing/invoices/{id}/pdf` (`:274`) | Sin parámetros | 200, `application/pdf` (D23 cambia el contenido) | 404 de hoy | No aplica (archivo) |
| C-F08-29 | `PATCH billing/invoices/{id}` (`:140`) | `UpdateInvoiceRequest`: `notes`, `internalNotes`, `detail` (hasta 1000) | 200, el detalle | 400 «El detalle no puede superar los 1000 caracteres.»; 400 «Solo se puede actualizar el detalle de una factura en borrador.»; 400 «No se pueden editar las notas de una factura anulada.» | `invoiceUpdateSchema`, `invoiceDetailResponseSchema` |
| C-F08-30 | `POST billing/payments/vouchers` (`:332`) | `multipart/form-data`, `file`: JPG, PNG, WEBP o PDF hasta 5 MB | 200, `{ voucherUrl, voucherFileName }` | 400 «El comprobante debe subirse como archivo (JPG, PNG, WEBP o PDF, máximo 5 MB).» | `paymentVoucherResponseSchema` |
| C-F08-31 | `GET billing/pending-deposits/{warehouseStorageId}/summary` (`:706`) | Sin parámetros | 200, `DepositSummary` (`BA/Billing/Queries/GetDepositSummary/DepositSummary.cs`) | 404 de hoy | `depositSummaryResponseSchema` |

### 2.3 Esquemas Zod y tipos

Zod 4 (`Frontend/wms/package.json:46`, `zod ^4.1.13`), con las ayudas de `F/shared/contracts/api.ts` (`guidSchema` = `z.guid()`, `dateTimeSchema` = `z.iso.datetime({ offset: true })`, `dateOnlySchema` = `z.iso.date()`, `dataSchema`, `pagedSchema`, `listQueryBaseSchema`, `reasonSchema`, `identificationTypeSchema`). Los tipos se derivan con `z.infer`. Los esquemas de F07 se importan de sus archivos, ya en `fase-2` (confirmados el 2026-11-29, §14).

**`F/features/billing/contracts/invoice.ts`** (FE-1; C-F08-01 a C-F08-06, C-F08-25 a C-F08-29):

```ts
import { z } from "zod";
import { dataSchema, dateOnlySchema, dateTimeSchema, guidSchema, listQueryBaseSchema, pagedSchema } from "~/shared/contracts/api";
import { invoiceDepositCustomerFieldsSchema, paymentMethodSchema } from "~/features/billing/contracts/billing-recipient";
import { withholdingTypeSchema } from "~/features/rates/contracts/billing-configuration";

export const invoiceStatusSchema = z.enum(["Draft", "PendingApproval", "Approved", "Sent", "PartiallyPaid", "Paid", "Overdue", "Cancelled"]);
export const invoiceCategorySchema = z.enum(["Bascula", "Montacargas", "GuiaSalida", "Almacenamiento"]);
export const paymentStatusSchema = z.enum(["Pending", "Received", "Verified", "Rejected"]);
export const recipientKindSchema = z.enum(["Registered", "Unregistered", "FinalConsumer", "Pending"]);

export const invoiceRecipientRefSchema = z.object({
  kind: recipientKindSchema,
  customerId: guidSchema.nullable(),
  name: z.string(),
  idNumber: z.string().nullable(),
});
export const depositRefSchema = z.object({ number: z.string(), documentNumber: z.string().nullable() });
export const merchandiseLineSchema = z.object({
  productName: z.string(),
  packagingName: z.string().nullable(),
  quantity: z.number().min(0),
});

const invoiceRowBase = {
  id: guidSchema,
  invoiceNumber: z.string().nullable(),
  fiscalNumberNotApplicable: z.boolean(),
  isNonFiscal: z.boolean(),
  status: invoiceStatusSchema,
  total: z.number().min(0),
  pendingAmount: z.number().min(0),
  invoiceDate: dateOnlySchema.nullable(),
  dueDate: dateTimeSchema.nullable(),
  createdAt: dateTimeSchema,
  recipient: invoiceRecipientRefSchema,
};

// C-F08-01 — Báscula (D24).
export const weighbridgeInvoiceRowSchema = z.object({
  ...invoiceRowBase,
  ticketNumber: z.string().nullable(),
  weighedAt: dateTimeSchema.nullable(),
  modalityName: z.string().nullable(),
  vehiclePlate: z.string().nullable(),
  isDuplicateEntry: z.boolean(),
  driverName: z.string().nullable(),
  grossWeightKg: z.number().nullable(),
  tareWeightKg: z.number().nullable(),
  netWeightKg: z.number().nullable(),
  deposits: z.array(depositRefSchema),
});
// C-F08-02 — Guía de salida (D25).
export const exitGuideInvoiceRowSchema = z.object({
  ...invoiceRowBase,
  guideNumber: z.string(),
  exitNumber: z.string().nullable(),
  ticketNumber: z.string().nullable(),
  issuedAt: dateTimeSchema,
  vehiclePlate: z.string().nullable(),
  deposits: z.array(depositRefSchema),
  merchandise: z.array(merchandiseLineSchema),
});
// C-F08-03 — Montacargas (D26).
export const forkliftInvoiceRowSchema = z.object({
  ...invoiceRowBase,
  requiresInvoice: z.boolean(),
  usedAt: dateTimeSchema,
  vehiclePlate: z.string().nullable(),
  vehicleTypeLabel: z.string().nullable(),
  hours: z.number().min(0),
  subTotal: z.number().min(0),
  taxAmount: z.number().min(0),
});
// C-F08-04 — Almacenamiento (D27), con el fragmento de C-F07-07 (R11 de F07).
export const storageDepositPeriodSchema = depositRefSchema.extend({
  periodStart: dateOnlySchema,
  periodEnd: dateOnlySchema,
  limitDate: dateOnlySchema,
});
export const storageInvoiceRowSchema = z.object({
  ...invoiceRowBase,
  ...invoiceDepositCustomerFieldsSchema.shape,
  isConsolidated: z.boolean(),
  deposits: z.array(storageDepositPeriodSchema),
  withholdingTotal: z.number().min(0),
  alerts: z.array(z.string()),
});

const invoiceListQueryBase = listQueryBaseSchema.extend({
  invoiceNumber: z.string().optional(),
  recipient: z.string().optional(),
  status: z.string().optional(), // enum InvoiceStatus, varios separados por coma
});
export const weighbridgeInvoiceQuerySchema = invoiceListQueryBase.extend({
  ticketNumber: z.string().optional(),
  vehiclePlate: z.string().optional(),
  driverName: z.string().optional(),
  modality: z.string().optional(),
  deposit: z.string().optional(),
  weighedAtFrom: dateOnlySchema.optional(),
  weighedAtTo: dateOnlySchema.optional(),
});
export const exitGuideInvoiceQuerySchema = invoiceListQueryBase.extend({
  guideNumber: z.string().optional(),
  exitNumber: z.string().optional(),
  ticketNumber: z.string().optional(),
  vehiclePlate: z.string().optional(),
  deposit: z.string().optional(),
  document: z.string().optional(),
  merchandise: z.string().optional(),
  issuedAtFrom: dateOnlySchema.optional(),
  issuedAtTo: dateOnlySchema.optional(),
});
export const forkliftInvoiceQuerySchema = invoiceListQueryBase.extend({
  requiresInvoice: z.boolean().optional(),
  vehiclePlate: z.string().optional(),
  vehicleType: z.string().optional(),
  usedAtFrom: dateOnlySchema.optional(),
  usedAtTo: dateOnlySchema.optional(),
});
export const storageInvoiceQuerySchema = invoiceListQueryBase.extend({
  deposit: z.string().optional(),
  depositCustomer: z.string().optional(),
  periodFrom: dateOnlySchema.optional(),
  periodTo: dateOnlySchema.optional(),
});

export const weighbridgeInvoicesResponseSchema = pagedSchema(weighbridgeInvoiceRowSchema);
export const exitGuideInvoicesResponseSchema = pagedSchema(exitGuideInvoiceRowSchema);
export const forkliftInvoicesResponseSchema = pagedSchema(forkliftInvoiceRowSchema);
export const storageInvoicesResponseSchema = pagedSchema(storageInvoiceRowSchema);

// C-F08-05 (D28).
export const invoiceTabCountsSchema = z.object({
  weighbridge: z.int().min(0),
  exitGuides: z.int().min(0),
  forklift: z.int().min(0),
  storage: z.int().min(0),
});
export const invoiceTabCountsResponseSchema = dataSchema(invoiceTabCountsSchema);

// C-F08-06 — Detalle (D29).
export const invoiceWithholdingSchema = z.object({
  type: withholdingTypeSchema,
  label: z.string(),
  base: z.enum(["Subtotal", "Vat"]),
  percent: z.number().gt(0).max(100),
  baseAmount: z.number().min(0),
  amount: z.number().min(0),
});
export const invoiceItemSchema = z.object({
  id: guidSchema,
  lineNumber: z.int().min(1),
  description: z.string(),
  serviceCode: z.string().nullable(),
  quantity: z.number(),
  unitPrice: z.number(),
  taxRate: z.number().min(0),
  subTotal: z.number(),
  taxAmount: z.number(),
  total: z.number(),
  isOverridden: z.boolean(),
  overrideOriginalAmount: z.number().nullable(),
  overrideReason: z.string().nullable(),
});
export const invoicePaymentSchema = z.object({
  id: guidSchema,
  invoiceId: guidSchema,
  amount: z.number().min(0),
  paymentMethod: paymentMethodSchema,
  status: paymentStatusSchema,
  referenceNumber: z.string().nullable(),
  notes: z.string().nullable(),
  paymentDate: dateTimeSchema,
  voucherUrl: z.string().nullable(),
  voucherFileName: z.string().nullable(),
  verifiedAt: dateTimeSchema.nullable(),
  createdAt: dateTimeSchema,
});
export const invoiceOperationSchema = z.discriminatedUnion("kind", [
  z.object({
    kind: z.literal("Weighbridge"),
    ticketNumber: z.string().nullable(),
    weighedAt: dateTimeSchema.nullable(),
    modalityName: z.string().nullable(),
    vehiclePlate: z.string().nullable(),
    isDuplicateEntry: z.boolean(),
    driverName: z.string().nullable(),
    grossWeightKg: z.number().nullable(),
    tareWeightKg: z.number().nullable(),
    netWeightKg: z.number().nullable(),
  }),
  z.object({
    kind: z.literal("ExitGuide"),
    guideNumber: z.string(),
    exitNumber: z.string().nullable(),
    ticketNumber: z.string().nullable(),
    issuedAt: dateTimeSchema,
    vehiclePlate: z.string().nullable(),
    deposits: z.array(depositRefSchema),
    merchandise: z.array(merchandiseLineSchema),
  }),
  z.object({
    kind: z.literal("Forklift"),
    requiresInvoice: z.boolean(),
    usedAt: dateTimeSchema,
    vehiclePlate: z.string().nullable(),
    vehicleTypeLabel: z.string().nullable(),
    hours: z.number().min(0),
  }),
  z.object({
    kind: z.literal("Storage"),
    deposits: z.array(storageDepositPeriodSchema.extend({
      modalityName: z.string().nullable(),
      merchandiseTypeName: z.string().nullable(), // D55; nulo = «Sin tipo»
      currency: z.string().nullable(),
      cargoValue: z.number().nullable(),
      trm: z.number().nullable(),
      trmPending: z.boolean(),
    })),
  }),
]);
export const invoiceDetailSchema = z.object({
  ...invoiceRowBase,
  ...invoiceDepositCustomerFieldsSchema.shape,
  category: invoiceCategorySchema,
  effectiveDate: dateOnlySchema,
  isConsolidated: z.boolean(),
  subTotal: z.number().min(0),
  taxAmount: z.number().min(0),
  amountPaid: z.number().min(0).nullable(),
  withholdingTotal: z.number().min(0),
  withholdings: z.array(invoiceWithholdingSchema),
  notes: z.string().nullable(),
  detail: z.string().nullable(),
  approvedAt: dateTimeSchema.nullable(),
  sentAt: dateTimeSchema.nullable(),
  paidDate: dateTimeSchema.nullable(),
  cancelledAt: dateTimeSchema.nullable(),
  cancellationReason: z.string().nullable(),
  reissuedFromInvoiceId: guidSchema.nullable(),
  reissuedAsInvoiceId: guidSchema.nullable(),
  warnings: z.array(z.string()),
  items: z.array(invoiceItemSchema),
  payments: z.array(invoicePaymentSchema),
  operation: invoiceOperationSchema.nullable(),
});
export const invoiceDetailResponseSchema = dataSchema(invoiceDetailSchema);

// C-F08-26 y C-F08-29 (de hoy).
export const invoiceCancelSchema = z.object({ reason: z.string().trim().min(10, "El motivo de anulación debe tener al menos 10 caracteres.").max(500) });
export const invoiceUpdateSchema = z.object({
  notes: z.string().nullable().optional(),
  internalNotes: z.string().nullable().optional(),
  detail: z.string().max(1000, "El detalle no puede superar los 1000 caracteres.").nullable().optional(),
});

export type InvoiceStatus = z.infer<typeof invoiceStatusSchema>;
export type InvoiceCategory = z.infer<typeof invoiceCategorySchema>;
export type WeighbridgeInvoiceRow = z.infer<typeof weighbridgeInvoiceRowSchema>;
export type ExitGuideInvoiceRow = z.infer<typeof exitGuideInvoiceRowSchema>;
export type ForkliftInvoiceRow = z.infer<typeof forkliftInvoiceRowSchema>;
export type StorageInvoiceRow = z.infer<typeof storageInvoiceRowSchema>;
export type InvoiceTabCounts = z.infer<typeof invoiceTabCountsSchema>;
export type InvoiceDetail = z.infer<typeof invoiceDetailSchema>;
export type InvoicePayment = z.infer<typeof invoicePaymentSchema>;
export type InvoiceWithholding = z.infer<typeof invoiceWithholdingSchema>;
export type InvoiceOperation = z.infer<typeof invoiceOperationSchema>;
```

**`F/features/billing/contracts/invoice-issue.ts`** (FE-1; C-F08-07 a C-F08-09):

```ts
import { z } from "zod";
import { dataSchema, dateOnlySchema, guidSchema, identificationTypeSchema } from "~/shared/contracts/api";
import { invoiceCategorySchema, invoiceRecipientRefSchema, invoiceWithholdingSchema } from "~/features/billing/contracts/invoice";
import { withholdingTypeSchema } from "~/features/rates/contracts/billing-configuration";

export const invoiceIssueLineSchema = z.object({
  id: guidSchema,
  lineNumber: z.int().min(1),
  description: z.string(),
  taxRate: z.number().min(0),
  subTotal: z.number(),
  taxAmount: z.number(),
  total: z.number().min(0),
  isOverridden: z.boolean(),
});
export const invoiceIssueDraftSchema = z.object({
  invoiceId: guidSchema,
  category: invoiceCategorySchema,
  contextLabel: z.string(),
  requiresFiscalNumber: z.boolean(),
  suggestedInvoiceDate: dateOnlySchema,
  minInvoiceDate: dateOnlySchema,
  recipient: invoiceRecipientRefSchema.extend({
    billTo: z.object({ scope: z.enum(["General", "Importer"]), importerName: z.string().nullable() }).nullable(),
  }),
  lines: z.array(invoiceIssueLineSchema).min(1),
  calculated: z.object({ subTotal: z.number(), taxAmount: z.number(), total: z.number() }),
  paymentTermDays: z.int().min(0),
  paymentTermCustomerName: z.string().nullable(),
  withholdingsApply: z.boolean(),
  withholdingsCustomerName: z.string().nullable(), // DEC-085: el cliente del depósito, de quien son las retenciones
  withholdings: z.array(invoiceWithholdingSchema),
  blocker: z.string().nullable(),
});
export const invoiceIssueDraftResponseSchema = dataSchema(invoiceIssueDraftSchema);

export const invoiceIssueSchema = z.object({
  invoiceNumber: z.string().trim().max(50, "El número de factura no puede superar 50 caracteres.").nullable(),
  invoiceDate: dateOnlySchema,
  recipient: z
    .object({
      customerId: guidSchema.nullable().optional(),
      unregisteredRecipient: z
        .object({ name: z.string().trim().min(3), idType: identificationTypeSchema, idNumber: z.string().trim().min(1) })
        .nullable()
        .optional(),
    })
    .nullable(),
  lines: z.array(z.object({ id: guidSchema, total: z.number().min(0) })).min(1),
  withholdings: z
    .array(z.object({
      type: withholdingTypeSchema,
      percent: z.number().gt(0).max(100).refine((v) => Math.round(v * 10_000) === v * 10_000, "Hasta 4 decimales."),
    }))
    .refine((list) => new Set(list.map((w) => w.type)).size === list.length, "Una retención está repetida."),
  notes: z.string().max(500, "Las observaciones no pueden superar 500 caracteres.").nullable(),
});

export const invoiceNumberUpdateSchema = z.object({
  invoiceNumber: z.string().trim().min(1, "El número de factura (SIIGO) es obligatorio.").max(50, "El número de factura no puede superar 50 caracteres."),
  reason: z.string().trim().min(10).max(500).nullable(),
});

export type InvoiceIssueDraft = z.infer<typeof invoiceIssueDraftSchema>;
export type InvoiceIssueLine = z.infer<typeof invoiceIssueLineSchema>;
export type InvoiceIssue = z.infer<typeof invoiceIssueSchema>;
export type InvoiceNumberUpdate = z.infer<typeof invoiceNumberUpdateSchema>;
```

**`F/features/billing/contracts/payment.ts`** (FE-1 y FE-2; C-F08-12 a C-F08-14, C-F08-30):

```ts
import { z } from "zod";
import { dataSchema, dateOnlySchema, dateTimeSchema, guidSchema, listQueryBaseSchema, pagedSchema } from "~/shared/contracts/api";
import { paymentMethodSchema } from "~/features/billing/contracts/billing-recipient";
import { invoiceCategorySchema, invoicePaymentSchema } from "~/features/billing/contracts/invoice";

const paymentFields = {
  paymentDate: dateTimeSchema.optional(),
  paymentMethod: paymentMethodSchema,
  referenceNumber: z.string().max(100).nullable().optional(),
  notes: z.string().max(500).nullable().optional(),
  voucherUrl: z.string().max(500).nullable().optional(),
  voucherFileName: z.string().max(255).nullable().optional(),
};
// C-F08-12 — Pago completo (D19).
export const invoiceFullPaymentSchema = z.object(paymentFields);
// C-F08-13 — Pago parcial (de hoy, con el saldo neto).
export const invoicePaymentCreateSchema = z.object({
  ...paymentFields,
  amount: z.number().gt(0, "El monto del pago debe ser mayor a cero."),
});
export const invoicePaymentResponseSchema = dataSchema(invoicePaymentSchema);

// C-F08-14 — Pagos (D2, D30).
export const paymentListItemSchema = z.object({
  id: guidSchema,
  invoiceId: guidSchema,
  invoiceNumber: z.string().nullable(),
  fiscalNumberNotApplicable: z.boolean(),
  serviceCategory: invoiceCategorySchema,
  recipientName: z.string().nullable(),
  recipientIdNumber: z.string().nullable(),
  amount: z.number().min(0),
  paymentMethod: paymentMethodSchema,
  referenceNumber: z.string().nullable(),
  notes: z.string().nullable(),
  paymentDate: dateTimeSchema,
  voucherUrl: z.string().nullable(),
  voucherFileName: z.string().nullable(),
});
export const paymentListQuerySchema = listQueryBaseSchema.extend({
  paymentDateFrom: dateOnlySchema.optional(),
  paymentDateTo: dateOnlySchema.optional(),
  invoiceNumber: z.string().optional(),
  serviceCategory: z.string().optional(), // enum, varios
  recipient: z.string().optional(),
  paymentMethod: z.string().optional(),   // enum, varios
});
export const paymentListResponseSchema = pagedSchema(paymentListItemSchema);

// C-F08-30 (de hoy).
export const paymentVoucherSchema = z.object({ voucherUrl: z.string(), voucherFileName: z.string() });
export const paymentVoucherResponseSchema = dataSchema(paymentVoucherSchema);

export type InvoiceFullPayment = z.infer<typeof invoiceFullPaymentSchema>;
export type InvoicePaymentCreate = z.infer<typeof invoicePaymentCreateSchema>;
export type PaymentListItem = z.infer<typeof paymentListItemSchema>;
export type PaymentListQuery = z.infer<typeof paymentListQuerySchema>;
```

**`F/features/billing/contracts/pending-deposit.ts`** (FE-2; C-F08-17, C-F08-31):

```ts
import { z } from "zod";
import { dataSchema, dateOnlySchema, dateTimeSchema, guidSchema, listQueryBaseSchema, paginationSchema } from "~/shared/contracts/api";
import { invoiceStatusSchema } from "~/features/billing/contracts/invoice";

export const pendingReasonSchema = z.enum(["Cancelled", "DraftClosedPeriod", "CurrentPeriod"]);
const stakeholderRefSchema = z.object({ id: guidSchema, name: z.string(), idNumber: z.string() });
export const pendingDepositPeriodSchema = z.object({
  periodId: guidSchema,
  periodStart: dateOnlySchema,
  periodEnd: dateOnlySchema,
  limitDate: dateOnlySchema,
  invoiceId: guidSchema.nullable(),
  invoiceNumber: z.string().nullable(),
  status: invoiceStatusSchema.nullable(),
  total: z.number().min(0),
  pending: z.boolean(),
});
export const pendingDepositSchema = z.object({
  id: guidSchema,
  warehouseStorageNumber: z.string(),
  daysOpen: z.int().min(0).nullable(),
  commercialDocument: z.object({ type: z.string().nullable(), number: z.string().nullable() }),
  customer: stakeholderRefSchema.nullable(),
  billTo: stakeholderRefSchema.nullable(),
  cargoValue: z.number().min(0),
  currency: z.string(),
  trmMissing: z.boolean(),
  reason: pendingReasonSchema,
  otherReasons: z.array(pendingReasonSchema),
  pendingAmount: z.number().min(0),
  invoiceToIssue: z.object({ invoiceId: guidSchema, action: z.enum(["Issue", "Reissue"]) }),
  periods: z.array(pendingDepositPeriodSchema),
});
export const pendingDepositQuerySchema = listQueryBaseSchema.extend({
  warehouseStorageNumber: z.string().optional(),
  document: z.string().optional(),
  customer: z.string().optional(),
  billTo: z.string().optional(),
  reason: z.string().optional(), // enum, varios
});
export const pendingDepositsResponseSchema = z.object({
  data: z.array(pendingDepositSchema),
  pagination: paginationSchema,
  reasonCounts: z.record(pendingReasonSchema, z.int().min(0)),
});

// C-F08-31 (de hoy, `BA/Billing/Queries/GetDepositSummary/`).
export const depositSummarySchema = z.object({
  warehouseStorageId: guidSchema,
  warehouseStorageNumber: z.string(),
  totalEntries: z.int().min(0),
  totalQuantity: z.number(),
  totalWeight: z.number(),
  totalCurrentStock: z.number(),
  productBreakdown: z.array(z.object({
    productId: guidSchema, productName: z.string(),
    receivedQuantity: z.number(), receivedWeight: z.number(),
    nationalizedQuantity: z.number(), pendingNationalization: z.number(),
    dispatchedQuantity: z.number(), dispatchedWeight: z.number(), currentStock: z.number(),
  })),
  releases: z.array(z.object({
    id: guidSchema, releaseNumber: z.string(), acceptanceNumber: z.string(),
    releaseDate: dateTimeSchema, acceptanceDate: dateTimeSchema,
    productId: guidSchema, productName: z.string(), releasedQuantity: z.number(), releasedWeight: z.number(),
  })),
  dispatches: z.array(z.object({ productId: guidSchema, productName: z.string(), quantity: z.number(), weight: z.number() })),
});
export const depositSummaryResponseSchema = dataSchema(depositSummarySchema);

export type PendingReason = z.infer<typeof pendingReasonSchema>;
export type PendingDeposit = z.infer<typeof pendingDepositSchema>;
export type PendingDepositQuery = z.infer<typeof pendingDepositQuerySchema>;
export type DepositSummary = z.infer<typeof depositSummarySchema>;
```

**`F/features/billing/contracts/billing-report.ts`** (FE-3; C-F08-18, C-F08-20, C-F08-22):

```ts
import { z } from "zod";
import { dataSchema, dateOnlySchema, dateTimeSchema, guidSchema } from "~/shared/contracts/api";
import { paymentMethodSchema } from "~/features/billing/contracts/billing-recipient";
import { invoiceCategorySchema, invoiceStatusSchema, merchandiseLineSchema } from "~/features/billing/contracts/invoice";

// C-F08-18 — Cobros por servicio (D33).
export const chargeServiceSchema = z.enum(["Bascula", "GuiaSalida", "Montacargas"]);
export const serviceChargesQuerySchema = z
  .object({ service: chargeServiceSchema, from: dateOnlySchema, to: dateOnlySchema })
  .refine((q) => q.to >= q.from, { message: "La fecha final no puede ser anterior a la inicial.", path: ["to"] });
export const serviceChargeRowSchema = z.object({
  chargedAt: dateTimeSchema,
  invoiceNumber: z.string().nullable(),
  fiscalNumberNotApplicable: z.boolean(),
  recipientName: z.string().nullable(),
  paymentMethod: paymentMethodSchema.nullable(),
  vehiclePlate: z.string().nullable(),
  total: z.number().min(0),
  // Báscula
  ticketNumber: z.string().nullable().optional(),
  modalityName: z.string().nullable().optional(),
  driverName: z.string().nullable().optional(),
  netWeightKg: z.number().nullable().optional(),
  // Guía de salida
  guideNumber: z.string().nullable().optional(),
  exitNumber: z.string().nullable().optional(),
  deposits: z.array(z.string()).optional(),
  documents: z.array(z.string()).optional(),
  merchandise: z.array(merchandiseLineSchema).optional(),
  // Montacargas
  vehicleTypeLabel: z.string().nullable().optional(),
  hours: z.number().nullable().optional(),
  subTotal: z.number().nullable().optional(),
  taxAmount: z.number().nullable().optional(),
});
export const serviceChargesBlockSchema = z.object({
  kind: z.enum(["Paid", "Pending", "Invoiced", "NotInvoiced"]),
  label: z.string(),
  rows: z.array(serviceChargeRowSchema),
  total: z.number().min(0),
  totalsByMethod: z.array(z.object({ method: paymentMethodSchema, label: z.string(), total: z.number().min(0) })),
});
export const serviceChargesReportSchema = z.object({
  service: chargeServiceSchema,
  from: dateOnlySchema,
  to: dateOnlySchema,
  generatedAt: dateTimeSchema,
  blocks: z.array(serviceChargesBlockSchema).length(2),
  grandTotal: z.number().min(0),
});
export const serviceChargesResponseSchema = dataSchema(serviceChargesReportSchema);

// C-F08-20 — Facturación por CPI (D34).
export const depositBillingReportSchema = z.object({
  warehouseStorageNumber: z.string(),
  cargoManifestNumber: z.string().nullable(),
  importerName: z.string().nullable(),
  entryDate: dateTimeSchema.nullable(),
  customsAgencyName: z.string().nullable(),
  manifestNumber: z.string().nullable(),
  entryTrm: z.number().nullable(),
  currency: z.string().nullable(),
  cargoValue: z.number().nullable(),
  cargoValueCop: z.number().nullable(),
  documentaryPartyRole: z.enum(["Importer", "Exporter"]).nullable(), // D54: a quién nombra `importerName`
  products: z.array(z.object({
    productName: z.string(),
    packagingName: z.string().nullable(),
    receivedQuantity: z.number(), receivedWeightKg: z.number(),
    dispatchedQuantity: z.number(), dispatchedWeightKg: z.number(),
    currentStock: z.number(), currentWeightKg: z.number(),
  })),
  dispatches: z.array(z.object({ vehiclePlate: z.string().nullable(), ticketNumber: z.string().nullable(), departureDate: dateTimeSchema.nullable() })),
  invoices: z.array(z.object({
    invoiceId: guidSchema,
    invoiceNumber: z.string().nullable(),
    effectiveDate: dateOnlySchema,
    periodStart: dateTimeSchema,
    periodEnd: dateTimeSchema,
    limitDate: dateOnlySchema.nullable(),
    billedTo: z.string(),
    total: z.number(),
    status: invoiceStatusSchema,
    notes: z.string().nullable(),
    isReissued: z.boolean(),
    reissuedAsInvoiceNumber: z.string().nullable(),
  })),
  invoicesTotal: z.number(),
});
export const depositBillingResponseSchema = dataSchema(depositBillingReportSchema);

// C-F08-22 — Facturación anual (D35).
export const billingAnnualReportSchema = z.object({
  year: z.int().min(2000).max(2100),
  serviceCategory: invoiceCategorySchema.nullable(),
  months: z.array(z.object({
    month: z.int().min(1).max(12),
    invoiceCount: z.int().min(0),
    totalAmount: z.number(),
    invoices: z.array(z.object({
      invoiceId: guidSchema,
      invoiceNumber: z.string(),
      effectiveDate: dateOnlySchema,
      billedTo: z.string(),
      serviceCategory: invoiceCategorySchema,
      total: z.number(),
    })),
  })),
  totals: z.object({ invoiceCount: z.int().min(0), totalAmount: z.number() }),
});
export const billingAnnualResponseSchema = dataSchema(billingAnnualReportSchema);

export type ServiceChargesReport = z.infer<typeof serviceChargesReportSchema>;
export type ServiceChargeRow = z.infer<typeof serviceChargeRowSchema>;
export type DepositBillingReport = z.infer<typeof depositBillingReportSchema>;
export type BillingAnnualReport = z.infer<typeof billingAnnualReportSchema>;
```

### 2.4 Pantallas y sus endpoints

| Pantalla | Ruta | Endpoints | Fase FE |
| --- | --- | --- | --- |
| P-FAC-01 y P-FAC-02 · Facturas (cuatro pestañas) | `/billing/invoices` | C-F08-01 a C-F08-05, C-F08-28 | FE-1 |
| P-FAC-03 · Detalle | drawer en `/billing/invoices?id=` | C-F08-06, C-F08-25 a C-F08-29, C-F07-05, C-F07-06, C-F01-141 | FE-1 |
| P-FAC-04 · Facturar | diálogo | C-F08-07, C-F08-08, C-F07-05, C-F01-141 | FE-1 |
| P-FAC-05 · Asignar o corregir N.º SIIGO | diálogo | C-F08-09 | FE-1 |
| P-FAC-06 · Pago completo y Registrar pago | diálogo | C-F08-12, C-F08-13, C-F08-30 | FE-1 |
| P-FAC-07 · Depósitos pendientes | `/billing/pending-deposits` | C-F08-17, C-F08-27, C-F08-31 (drawer de D12), y P-FAC-04 | FE-2 |
| Pagos | `/billing/payments` | C-F08-14 (y el drawer del detalle con `?id=`) | FE-2 |
| P-FAC-08 · Cobros por servicio | `/billing/reports/service-charges` | C-F08-18, C-F08-19 | FE-3 |
| P-FAC-09 · Facturación por CPI | `/billing/reports/deposit-billing` | C-F08-20, C-F08-21 | FE-3 |
| P-FAC-10 · Facturación anual | `/billing/reports/annual` | C-F08-22, C-F08-23 | FE-3 |
| Póliza para Facturación (integrada) | `/reports/policies` | C-F08-24 | I-08 (2) |
| Diario de salidas, Salidas a destino de abandono, Mercancía en abandono, Estadísticas y Movimientos por depósito (integradas) | `/reports/…` | C-F01-157 a C-F01-161 | I-08 (2) |

### 2.5 Reglas de dinero

Cada regla es una clase pura en `BA/Billing/Common/Services/` (o en el dominio, si cambia el estado), probada en `Wms.Tests` con los casos de esta tabla escritos a mano. El frontend repite R1, R2 y R4 en `F/features/billing/utils/invoice-issue-math.ts` solo para la vista previa del diálogo, con los mismos casos en Vitest; el backend manda (recalcula al guardar).

| # | Regla | Clase | Casos borde | Casos QA |
| --- | --- | --- | --- | --- |
| R1 | **Ajuste por línea** (D3): cada línea cambiada toma su total con IVA nuevo; base = `round2(total ÷ (1 + IVA/100))` e IVA = total − base (`VatMath.SplitTotal`); subtotal, IVA y total de la factura = la suma de las líneas | `InvoiceIssueMath` | Línea sin IVA (base = total); total 0 en una línea cambiada → 400; línea ya ajustada → 409; total sin cambios → no se sobrescribe | QA2-F08-002 |
| R2 | **Saldo por cobrar** (D20): `max(0, total − retenciones − pagado)`. Estado tras pagar (`RefreshStatus`): saldo ≤ 0 y total > 0 → Pagada; vencida con saldo → Vencida; pagado > 0 → Pago parcial; si no, Enviada o Aprobada | `Invoice` (dominio) e `InvoiceBalance` (puro) | Total 0 → queda Aprobada, no Pagada; pagos que superan el neto tras un recálculo → saldo 0, Pagada con saldo a favor (`DEC-022`) | QA2-F08-001, 007, 008, 009 |
| R3 | **Retenciones** (D4, D21; `P07/` D53, D54): cada una = `round2(% × base ÷ 100)`, `AwayFromZero`; base = subtotal (Retefuente, ReteICA) o IVA (ReteIVA); deben sumar menos que el total; solo almacenamiento | `StorageWithholdings` (de F07) e `InvoiceWithholdingRules` (validación) | Mitad exacta (0,5 % de 1.001 = 5,005 → 5,01); suma = total → 400; IVA 0 → ReteIVA 0; fuera de almacenamiento → 400 | QA2-F08-001, 002, 003, 004 |
| R4 | **Recálculo con retenciones** (D4): al recalcular (`DEC-022`), cada retención guardada toma la base nueva con su porcentaje; las quitadas no vuelven; el saldo sigue R2 | `StorageWithholdings` dentro de `StorageRecalculationTrigger` | Base que baja por debajo de lo pagado → Pagada; base que sube → Pago parcial | QA2-F08-009 |
| R5 | **Vencimiento** (D16): fin del día (Colombia) de fecha de la factura + días de pago; vencida desde el día siguiente | `InvoiceDueDate` | 0 días de pago → vence el mismo día; fecha de la factura = día de creación | QA2-F08-006, 008 |
| R6 | **Pago completo** (D19): monto = saldo por cobrar (R2) | `RecordFullPaymentHandler` (usa R2) | Saldo 0 → 400; factura Pagada → 400 de hoy | QA2-F08-007, 010 |
| R7 | **Pendiente del depósito** (D31): suma de los totales de las líneas de sus períodos por facturar o por refacturar (en la consolidada, solo las de ese depósito) | `PendingDepositReasons` | Depósito con dos períodos por facturar → suma (M12); consolidada → solo sus líneas | QA2-F08-028, 029 |
| R8 | **Bloques del reporte de cobros** (D33): suma por bloque y, en contado, por método; total = suma de los dos bloques | `ServiceChargesBlocks` | Anulada fuera; rango de 31 días máximo; bloque vacío con total 0 | QA2-F08-033, 034 |

**Valores calculados a mano** (los usan §6.1 y las pruebas):

- **M1 · una línea con tres retenciones.** Línea de almacenamiento: subtotal $ 200.000,00, IVA 19 % $ 38.000,00, total $ 238.000,00. Retenciones del cliente del depósito: Retefuente 2,5 % × 200.000 = $ 5.000,00; ReteICA 0,966 % × 200.000 = $ 1.932,00; ReteIVA 15 % × 38.000 = $ 5.700,00. Suma $ 12.632,00. **Saldo por cobrar = 238.000 − 12.632 = $ 225.368,00.**
- **M2 · dos líneas, una ajustada.** L1 almacenamiento: 250.000 + IVA 19 % 47.500 = $ 297.500; L2 papelería sin IVA $ 15.000; total calculado $ 312.500. El operario pone L1 en $ 300.000: base = round2(300.000 ÷ 1,19) = $ 252.100,84 e IVA = $ 47.899,16. Factura: subtotal $ 267.100,84, IVA $ 47.899,16, **total $ 315.000,00**. Retefuente 2,5 % × 267.100,84 = 6.677,521 → **$ 6.677,52**; ReteIVA 15 % × 47.899,16 = 7.184,874 → **$ 7.184,87**; suma $ 13.862,39; **saldo $ 301.137,61**. L1 queda ajustada: valor original $ 297.500, motivo «Ajuste al facturar».
- **M3 · redondeo de la mitad.** Subtotal $ 1.001,00 con IVA 19 % ($ 190,19; total $ 1.191,19) y ReteICA 0,5 %: 5,005 → **$ 5,01**; saldo $ 1.186,18.
- **M4 · retenciones iguales al total.** Servicio sin IVA, subtotal y total $ 10.000; Retefuente 60 % ($ 6.000) + ReteICA 40 % ($ 4.000) = $ 10.000 → **400** «Las retenciones deben sumar menos que el total de la factura.». Con ReteICA 39,99 % ($ 3.999): suma $ 9.999 y **saldo $ 1,00**.
- **M5 · cero.** Factura de almacenamiento en $ 0 (no fiscal): se factura sin N.º; retenciones en 0; saldo $ 0; **queda Aprobada**; «Pago completo» → 400 «La factura no tiene saldo por pagar.».
- **M6 · vencimiento.** Fecha de la factura 19/11/2026 y 30 días de pago → **vence el 19/12/2026** (fin del día) y queda vencida desde el 20/12/2026.
- **M7 · pagos y mora.** Sobre M1 facturada con M6: pago parcial de $ 100.000 el 25/11/2026 → **Pago parcial, saldo $ 125.368,00**. El barrido del 20/12/2026 la deja **Vencida** y la mora del cliente del depósito suma **$ 125.368,00** (no $ 138.000, que sería sin retenciones). «Pago completo» después: registra **$ 125.368,00** y la deja **Pagada**, saldo 0.
- **M8 · recálculo.** M1 pagada por completo ($ 225.368). CE corrige y la línea queda en subtotal $ 100.000 (IVA $ 19.000; total $ 119.000): retenciones $ 2.500 + $ 966 + $ 2.850 = $ 6.316; saldo = max(0, 119.000 − 6.316 − 225.368) = **0 → Pagada** (saldo a favor, `DEC-022`). Si sube a subtotal $ 300.000 (IVA $ 57.000; total $ 357.000): retenciones $ 7.500 + $ 2.898 + $ 8.550 = $ 18.948; saldo = 357.000 − 18.948 − 225.368 = **$ 112.684,00 → Pago parcial**.
- **M9 · cobros de báscula del 18/11/2026.** Contado: T1 $ 45.000 en efectivo y T2 $ 45.000 por transferencia → **Contado $ 90.000** (Efectivo $ 45.000; Transferencia $ 45.000); T3 pendiente por facturar $ 45.000 → **Por cobrar $ 45.000**; T4 de contado de una factura anulada, fuera. **Total $ 135.000.**
- **M10 · montacargas.** U1 con factura $ 120.000 + IVA 19 % $ 22.800 = **Facturado $ 142.800**; U2 sin factura $ 60.000 = **No facturado $ 60.000**; total $ 202.800.
- **M11 · anual 2026.** Noviembre: $ 272.600 + $ 45.000 + $ 45.000 = **$ 362.600** (3 facturas); diciembre: $ 100.000 (1); una anulada y una sin N.º, fuera. **Año: 4 facturas, $ 462.600.**
- **M12 · pendiente del depósito.** Depósito D con un período anulado sin refacturar de $ 272.600 y el período en curso en Borrador de $ 272.600 → **pendiente $ 545.200**, motivo «Anulada sin refacturar»; depósito A solo con el período en curso → **$ 272.600**.

### 2.6 Reportes en PDF y Excel

| Reporte | PDF (backend, D37) | Excel (frontend, `exportRowsToExcel`) | Columnas |
| --- | --- | --- | --- |
| Cobros por servicio (P-FAC-08) | C-F08-19, carta horizontal; título «COBROS POR SERVICIO · {Báscula | Guía de salida | Montacargas}» y el rango; dos bloques con su total y, en contado, el total por método; pie «Generado el …» | Una hoja por bloque, más una «Resumen» con los totales | Báscula: Tiquete, Fecha y hora, Modalidad, Placa, Conductor, Neto (kg), Destinatario, Método (contado), N.º SIIGO, Valor. Guía: Fecha y hora, Guía, Salida, Depósitos, CPI, Placa, Mercancía y embalaje, Cantidad, Destinatario, Método, N.º SIIGO, Valor. Montacargas: Fecha, Placa, Tipo de vehículo, Horas, Destinatario, N.º («No aplica»), Valor, IVA, Total |
| Facturación por CPI (P-FAC-09) | C-F08-21, carta vertical; título «FACTURACIÓN POR CPI · DEPÓSITO {n.º}»; encabezado del depósito, mercancía, salidas y facturas con su total | Tres hojas, como hoy (Productos, Salidas y Facturas), con las columnas nuevas | Encabezado: Depósito, Carta porte, Importador, Ingreso, Manifiesto, Tasa ingreso, Valor de la mercancía. Mercancía: Producto · embalaje, Ingreso cant. y peso, Despachados cant. y peso, Existencias cant. y peso. Facturas: #, N.º, Fecha, Fecha límite, Facturado a, Valor, Observaciones (la anulada marcada) |
| Facturación anual (P-FAC-10) | C-F08-23, carta vertical; título «FACTURACIÓN ANUAL {año}»; por mes, el listado y su suma; total del año | Una hoja con una fila por factura (Mes, Consecutivo, Fecha, Facturado a, Servicio, Valor) y las sumas | Mes, Facturas, Total; dentro: Consecutivo, Fecha, Facturado a, Servicio, Valor |

Todos con el encabezado y el pie del cliente (`PEP/`), números es-CO (`DEC-082`): COP sin decimales en pantalla y PDF; el Excel guarda números con `#,##0`.

---

## 3. Archivos que se tocan

### 3.1 Backend

| Fase | Archivos |
| --- | --- |
| BE-1 | `Wms.Domain/Entities/Billing/Invoice.cs` (`InvoiceDate`, `WithholdingTotal`, `Withholdings`, saldo neto en `RecalculateTotals`, `RecordPayment`, `RefreshStatus`, `ReconcilePayments`; `Issue(…)` que reemplaza `Approve`; `AssignOrCorrectNumber(…)` que reemplaza `AssignInvoiceNumber`; mensaje de `EnsureAcceptsManualPayment`); `Wms.Domain/Entities/Billing/InvoiceWithholding.cs` (nuevo); `InvoicePayment.cs` (`CreateVerified`); `Wms.Infrastructure/Persistence/Configurations/Billing/InvoiceConfiguration.cs` y `InvoiceWithholdingConfiguration.cs` (nuevo); `AppDbContext` (`DbSet`); `BA/Billing/Common/Services/InvoiceIssueMath.cs`, `InvoiceBalance.cs`, `InvoiceDueDate.cs`, `InvoiceWithholdingRules.cs` (nuevos, puros); `BA/Billing/Commands/IssueInvoice/*` y `BA/Billing/Queries/GetInvoiceIssueDraft/*` (nuevos); `BA/Billing/Commands/AssignInvoiceNumber/*` (cambia); `BA/Billing/Commands/RecordFullPayment/*` (nuevo); `RecordPayment/*` (cambia, con el refresco de D53); se borran `ApproveInvoice/*`, `VerifyPayment/*`, `RejectPayment/*` y `OverrideBillingAmount/*`; los siete cobros de contado de D18; `StorageRecalculationTrigger.cs` (R4); `StorageBillingNotifier.cs:253` (D22); `InvoicePdfService.cs` (D23); `GetInvoiceByIdHandler.cs` y `InvoiceDto.cs` (fecha y retenciones); `B/Wms.Api/Controllers/v1/BillingController.cs` (endpoints de BE-1) |
| BE-2 | `BA/Billing/Queries/GetWeighbridgeInvoices/*`, `GetExitGuideInvoices/*`, `GetForkliftInvoices/*`, `GetStorageInvoices/*`, `GetInvoiceTabCounts/*` (nuevos); `GetInvoiceById/*` (bloque `operation`); `GetPayments/*` (filtros, orden y campos); `GetPendingDeposits/*` (D9, D31) con `PendingDepositReasons.cs` (nuevo, puro) en lugar de `PendingDepositCriteria.Qualifies`; `BillingController.cs` (rutas nuevas, antes de `invoices/{id:guid}`) |
| BE-3 | `BA/Reports/Queries/GetServiceCharges/*` (nuevo) con `ServiceChargesBlocks.cs` (puro); `GetDepositBilling/*` (con `DepositDocumentaryParty`, D54) y `GetBillingAnnual/*` (cambian); `BA/Reports/Common/DTOs/BillingReportDtos.cs`; `BillingAnnualAggregator.cs` (cambia o se borra si queda sin uso); `BA/Reports/Pdf/ServiceChargesPdfService.cs`, `DepositBillingPdfService.cs` y `BillingAnnualPdfService.cs` (nuevos, con `BA/Common/Pdf/`); `B/Wms.Api/Controllers/v1/BillingReportsController.cs`; `PolicyReportsController.cs:18` y `Wms.Domain/Security/WmsPolicyRoles.cs` (`PolicyReportAccess`) |

### 3.2 Frontend

| Fase | Archivos |
| --- | --- |
| FE-1 | `F/features/billing/contracts/invoice.ts`, `invoice-issue.ts`, `payment.ts` (nuevos, §2.3); `services/invoice.source.ts`, `invoice-recipient.source.ts` (C-F07-05, C-F07-06 y C-F01-141), `payment.source.ts` (nuevos) con sus `mocks/` y `mocks/data/`; `composables/invoice.queries.ts` y `composables/payment.queries.ts` (D56); componentes `InvoiceWeighbridgeTable.vue`, `InvoiceExitGuideTable.vue`, `InvoiceForkliftTable.vue`, `InvoiceStorageTable.vue`, `InvoiceDetailDrawer.vue` (con `InvoiceOperationSection.vue`, `InvoiceLinesSection.vue`, `InvoiceWithholdingsSection.vue`, `InvoicePaymentsSection.vue`), `InvoiceIssueDialog.vue` (con `InvoiceIssueLinesTable.vue` y `InvoiceWithholdingsEditor.vue`), `InvoiceNumberDialog.vue`, `InvoicePaymentDialog.vue`, `InvoiceNotesDialog.vue` (nuevos); `UpdateRecipientDialog.vue` (cambia, D43); `utils/invoice-action-rules.ts` (se reescribe), `utils/invoice-issue-math.ts` (nuevo); `F/pages/billing/invoices/index.vue` (rediseño en su ruta, M11) |
| FE-2 | `contracts/pending-deposit.ts`; `services/pending-deposit.source.ts` y su simulado; `composables/pending-deposit.queries.ts`; `components/PendingDepositExpansion.vue` (con `DepositTableBlock`), `DepositSummaryDrawer.vue` (nuevos); `F/pages/billing/pending-deposits/index.vue` y `F/pages/billing/payments/index.vue` (rediseño en su ruta) |
| FE-3 | `contracts/billing-report.ts`; `services/billing-report.source.ts` y su simulado; `composables/billing-report.queries.ts`; `components/ServiceChargesBlock.vue` (nuevo); `F/pages/billing/reports/service-charges.vue` (nueva), `deposit-billing.vue` y `annual.vue` (rediseño en su ruta) |
| Todas | `FT/unit/guards/mock-sources.spec.ts` (`MAQUETACION_PAGES` suma las páginas de la fase); `FT/unit/billing/mocks.spec.ts` (los simulados pasan sus esquemas) |

### 3.3 Docs

El plan (estado de cada fase), la matriz y `D/planes/README.md`; en I-08 (2), `D/qa/casos-qa2-f08-operacion-facturas-AAAA-MM-DD.md`, el hito en `D/contexto/estado.md` y los cambios al hub de §10 si el usuario los aprueba.

---

## 4. Esquema y migraciones

| Fase | Migración | Contenido esperado, en orden |
| --- | --- | --- |
| BE-1 | `InvoiceIssueAndWithholdings` | 1) `invoices.invoice_date` (`date`, nulo). 2) `invoices.withholding_total` (`decimal(18, 2)`, no nulo, por omisión 0: `invoices` no tiene `HasData`). 3) Tabla `invoice_withholdings`: `id` (uuid, PK), `invoice_id` (uuid, FK a `invoices`, `Cascade`), `type` (texto, el `WithholdingType` de F07, con `HasConversion<string>` como `stakeholder_withholdings`), `percent` (`numeric(7,4)`), `base_kind` (texto, el enum `WithholdingBase`: `Subtotal` o `Vat`), `base_amount` y `amount` (`decimal(18, 2)`), `created_at` y `updated_at`; índice único (`invoice_id`, `type`). Sin cambios en `invoice_payments`: el estado `Verified` ya existe |
| BE-2 | ninguna | — |
| BE-3 | ninguna | — |

El agente la genera y aplica con `dotnet ef` en local y cierra con `has-pending-model-changes` limpio. Los nombres de F07 están confirmados en `fase-2` (D56): `WithholdingType` y `WithholdingBase` (`B/Wms.Domain/Enums/WithholdingType.cs`), y la forma de `B/Wms.Infrastructure/Persistence/Configurations/Billing/StakeholderWithholdingConfiguration.cs:13-21`. La última migración de `fase-2` es `20261130130644_TariffModels`.

---

## 5. Pruebas

| Proyecto | Prueba (nueva o ajustada) | Escenario |
| --- | --- | --- |
| `Wms.Tests` | `InvoiceIssueMathTests` (nueva) | R1 con M2; línea sin IVA; total 0 |
| `Wms.Tests` | `InvoiceBalanceTests`, `InvoiceStatusAfterPaymentTests` (nuevas) | R2 con M1, M5, M7 y M8 |
| `Wms.Tests` | `InvoiceWithholdingRulesTests` (nueva) | R3 con M1 a M4; repetida; fuera de almacenamiento |
| `Wms.Tests` | `InvoiceDueDateTests` (nueva) | R5 con M6; 0 días |
| `Wms.Tests` | `InvoiceNumberRulesTests` (nueva; ajusta `InvoiceNonFiscalTests`) | Asignar en Pagada sin número; corregir con y sin motivo; Anulada; Borrador |
| `Wms.Tests` | `InvoicePaymentTests` (ajustada) | `CreateVerified` deja `Verified` con verificador |
| `Wms.Tests` | `PendingDepositReasonsTests` (nueva) | D9 y R7: orden de los motivos, período abierto facturado, consolidada |
| `Wms.Tests` | `ServiceChargesBlocksTests` (nueva) | R8 con M9 y M10 |
| `Wms.Tests` | `BillingControllerSurfaceTests` (ajustada) | Sin `approve`, `override`, `verify` ni `reject` |
| `Wms.Tests` | `NumberCultureGuardTests` (la de hoy) | Sigue en verde con los PDF nuevos |
| `Wms.IntegrationTests` | `InvoiceIssueTests` (nueva) | C-F08-07 y C-F08-08: M1, M2, M5, errores de la ficha, TRM pendiente, cambio de destinatario |
| `Wms.IntegrationTests` | `InvoiceNumberTests` (nueva) | C-F08-09 |
| `Wms.IntegrationTests` | `InvoicePaymentsTests` (nueva) | C-F08-12, C-F08-13, M7; mora con `OverdueSweep` (llamando al servicio); pagar la factura de un «Facturar a» desbloquea al cliente del depósito (D53) |
| `Wms.IntegrationTests` | `CashPaymentsVerifiedTests` (nueva) | C-F08-32: báscula, guía, montacargas y $ 0 nacen `Verified` |
| `Wms.IntegrationTests` | `InvoiceRecalculationWithholdingsTests` (nueva) | R4 con M8 |
| `Wms.IntegrationTests` | `InvoiceTabListsTests` (nueva) | C-F08-01 a C-F08-06: columnas, filtros, orden y contadores |
| `Wms.IntegrationTests` | `PaymentsListTests` (nueva), `PendingDepositsTests` (ajustada) | C-F08-14, C-F08-17 |
| `Wms.IntegrationTests` | `ServiceChargesReportTests`, `DepositBillingReportTests`, `BillingAnnualReportTests` (nuevas o ajustadas) | C-F08-18 a C-F08-23, PDF con `%PDF` y su nombre; una exportación sale con su exportador (D54) |
| `Wms.IntegrationTests` | `PolicyReportAccessTests` (nueva) | C-F08-24 con Billing (200), Warehouse (403) |
| Vitest | `FT/unit/billing/invoice-action-rules.spec.ts`, `invoice-issue-math.spec.ts` | D44; R1 a R3 con M1 a M4 |
| Vitest | `FT/unit/billing/mocks.spec.ts` | Los simulados de la fase pasan sus esquemas |
| Vitest | `FT/components/billing/invoice-issue-dialog.spec.ts`, `invoice-number-dialog.spec.ts`, `invoice-payment-dialog.spec.ts` | El N.º no desaparece en la no fiscal; motivo solo al corregir; dos métodos; vista previa de M1 y M2 |

---

## 6. Casos QA

### 6.1 Parte 1 (API)

| ID | Regla de origen | Precondición | Pasos | Resultado esperado | Verificación |
| --- | --- | --- | --- | --- | --- |
| QA2-F08-001 | AF-122; D13, D4; R2, R3 (M1) | Factura de almacenamiento en Borrador de M1, de un depósito del Cliente A, que tiene las tres retenciones de M1; el destinatario es su «Facturar a», otro tercero | C-F08-07; C-F08-08 con N.º «FE-10251», fecha 19/11/2026 y las retenciones sugeridas | El borrador trae las tres retenciones con $ 5.000, $ 1.932 y $ 5.700; la factura queda Aprobada, `withholdingTotal` 12.632, `pendingAmount` **225.368** | API (BE-1) |
| QA2-F08-002 | D3; R1, R3 (M2) | Factura de M2 (dos líneas) | C-F08-08 con L1 en 300.000 | Total **315.000**; L1 ajustada con original 297.500 y motivo «Ajuste al facturar»; retenciones 6.677,52 y 7.184,87; saldo **301.137,61** | API (BE-1) |
| QA2-F08-003 | R3 (M3) | Subtotal 1.001, IVA 19 %, ReteICA 0,5 % | C-F08-08 | ReteICA **5,01**; saldo **1.186,18** | API (BE-1) |
| QA2-F08-004 | R3 (M4); D21 | Servicio sin IVA, total 10.000 | C-F08-08 con 60 % + 40 %; otra con 60 % + 39,99 %; otra de báscula con una retención | 400 «Las retenciones deben sumar menos que el total de la factura.»; la segunda queda con saldo **1,00**; la de báscula, 400 «Las retenciones solo aplican a las facturas de almacenamiento.» | API (BE-1) |
| QA2-F08-005 | AF-122; D15, D22 | Facturas en Borrador | C-F08-08 sin N.º; con fecha de mañana; con un depósito con tasa pendiente; con un N.º repetido | 400 «Digite el N.º SIIGO.»; 400 «La fecha de la factura debe estar entre el {creación} y hoy.»; 400 «Falta la tasa de cambio…»; 409 «Ya existe una factura con el número '…'.» | API (BE-1) |
| QA2-F08-006 | D16; R5 (M6) | La de 001 | Leer el detalle | `dueDate` = fin del 19/12/2026 en Colombia | API (BE-1) |
| QA2-F08-007 | AF-110; D19; R6 (M7) | La de 001 | C-F08-13 de 100.000; C-F08-12 con «Transferencia» y referencia | Pago parcial, saldo **125.368**; el completo registra **125.368**, `Verified`, y la deja Pagada | API (BE-1) |
| QA2-F08-008 | AF-112; D20; R2 (M7) | Otra como 001, con pago parcial de 100.000 | Barrido de vencidas con «hoy» = 20/12/2026 (llamando al servicio) | Vencida; mora del cliente del depósito **125.368** | API (BE-1) |
| QA2-F08-009 | D4; R4 (M8) | La de 001 pagada por completo | Recalcular con la línea en 100.000 y después en 300.000 (corrección de CE, `DEC-022`) | Primero saldo 0 y Pagada; después retenciones **18.948**, saldo **112.684** y Pago parcial | API (BE-1) |
| QA2-F08-010 | R2, R6 (M5) | Factura de almacenamiento en $ 0 | C-F08-08 sin N.º; C-F08-12 | Aprobada sin N.º, saldo 0; 400 «La factura no tiene saldo por pagar.» | API (BE-1) |
| QA2-F08-011 | AF-104; D11, D17 | Báscula de contado Pagada sin N.º | C-F08-09 sin motivo; después C-F08-09 con otro número sin motivo; con motivo | Asignado sin motivo; 400 «Digite el motivo de la corrección, de 10 a 500 caracteres.»; corregido, con la descripción en `audit_logs` | API (BE-1) |
| QA2-F08-012 | AF-104; D17 | Una anulada; una en Borrador; una con N.º | C-F08-09 en cada una; con el mismo número | 400 «No se cambia el N.º SIIGO de una factura anulada.»; 400 «El N.º SIIGO de una factura en borrador se asigna al facturar.»; 400 «El número nuevo es igual al actual.» | API (BE-1) |
| QA2-F08-013 | AF-110; D18 | Cobrar de contado en báscula (entrada, salida y solo pesaje), una guía, un montacargas sin factura y una entrada duplicada en $ 0 | Leer los pagos | Todos `Verified` con el usuario que cobró | API (BE-1) |
| QA2-F08-014 | D13, D18, D3 | — | `PATCH …/approve`, `POST invoice-items/{id}/override`, `PATCH payments/{id}/verify` y `/reject` | 404 | API (BE-1) |
| QA2-F08-015 | D22 | Factura en Borrador | C-F08-13 | 400 «La factura está en borrador. Factúrela antes de registrar un pago.» | API (BE-1) |
| QA2-F08-016 | D14; `DEC-085` | Almacenamiento de 001; otra factura de un cliente sin retenciones; una de báscula | C-F08-07 en cada una; en la de 001, C-F08-08 cambiando el destinatario al propio cliente | La de 001 trae las tres del Cliente A aunque el destinatario sea su «Facturar a», y siguen iguales al cambiarlo; la segunda, retenciones vacías; la de báscula, `withholdingsApply` falso | API (BE-1) |
| QA2-F08-017 | D23 | La de 001 | C-F08-28 | El PDF trae la fecha 19/11/2026, las tres retenciones y «Saldo por cobrar» $ 225.368, con el encabezado y el pie del cliente | API (BE-1) |
| QA2-F08-018 | AF-112; D53 | Cliente A bloqueado por mora de una factura de almacenamiento cuyo destinatario es su «Facturar a» (otro tercero) | C-F08-12 sobre esa factura; leer el estado financiero del Cliente A | Factura Pagada y Cliente A sin bloqueo en la misma operación, sin correr el barrido | API (BE-1) |
| QA2-F08-021 | AF-110; D24 | Tres facturas de báscula (contado, pendiente y una de entrada duplicada) | C-F08-01 con `vehiclePlate`, `status=Draft,Paid`, orden por `weighedAt` | Filas con tiquete, modalidad, placa con `isDuplicateEntry`, conductor y pesos; filtros y orden correctos | API (BE-2) |
| QA2-F08-022 | AF-107; D25 | Una guía de una salida consolidada de dos depósitos y dos productos | C-F08-02 con `merchandise=harina` | La fila trae guía, salida, tiquete (si pesó), dos depósitos con su CPI y dos líneas de mercancía con embalaje | API (BE-2) |
| QA2-F08-023 | AF-105; D26 | Un montacargas con factura y uno sin factura | C-F08-03 con `requiresInvoice=false` | La fila sin factura con `fiscalNumberNotApplicable: true`, IVA 0 y Pagada | API (BE-2) |
| QA2-F08-024 | AF-123; D27 | Una consolidada de dos depósitos con otro «Facturar a» | C-F08-04 | Dos depósitos con período y fecha límite; cliente del depósito y destinatario distintos; avisos | API (BE-2) |
| QA2-F08-025 | D28 | Las de 021 a 024 | C-F08-05 | Los contadores por facturar de cada pestaña | API (BE-2) |
| QA2-F08-026 | D29, D55 | Una de cada servicio; la de almacenamiento, de un depósito con tipo de mercancía y otra sin tipo | C-F08-06 | El bloque `operation` de su tipo; en almacenamiento, `merchandiseTypeName` con el nombre o nulo | API (BE-2) |
| QA2-F08-027 | D2, D30 | Pagos de 007 y 013 | C-F08-14 con `serviceCategory=Montacargas` y `paymentMethod=Cash` | Solo esos; el de montacargas sin factura con `fiscalNumberNotApplicable: true`; sin filtro de estado | API (BE-2) |
| QA2-F08-028 | AF-109; D9, D31; R7 | Depósito A con el período en curso en Borrador; B con el período en curso ya facturado; C cerrado con su Borrador; D con una anulada sin refacturar y el período en curso en Borrador | C-F08-17 | Aparecen A («Período cumplido»), C («Borrador sin SIIGO») y D («Anulada sin refacturar», con «Período cumplido» en `otherReasons`); B no; `reasonCounts` 1, 1 y 1. Con períodos de $ 272.600 cada uno: `pendingAmount` de A **272.600** y de D **545.200** (la anulada y la del período en curso) | API (BE-2) |
| QA2-F08-029 | D9, D32 | Los de 028 | Facturar A con C-F08-08; refacturar D (C-F08-27) | A sale de la lista; D pasa a «Borrador sin SIIGO» con la factura nueva hasta facturarla | API (BE-2) |
| QA2-F08-030 | D31 | Los de 028 | C-F08-17 con `reason=Cancelled` y orden por `pendingAmount` | Solo D; orden correcto | API (BE-2) |
| QA2-F08-033 | AF-110; D33; R8 (M9) | Los cobros de báscula de M9 | C-F08-18 del 18/11/2026; C-F08-19 | Contado **90.000** (Efectivo 45.000; Transferencia 45.000), por cobrar **45.000**, total **135.000**; la anulada fuera; el PDF horizontal con el encabezado y el pie del cliente | API (BE-3) |
| QA2-F08-034 | D33; R8 (M10) | Los usos de M10 | C-F08-18 de montacargas | Facturado **142.800**; No facturado **60.000** | API (BE-3) |
| QA2-F08-035 | D33 | — | C-F08-18 sin servicio; con `to` < `from`; con 40 días | Los tres 400 de la ficha | API (BE-3) |
| QA2-F08-036 | AF-111; D34 | Depósito con ingreso 600 sacos / 18.000 kg, despachados 200 / 6.000 y dos facturas (una anulada) | C-F08-20; C-F08-21 | Encabezado con carta porte, manifiesto, tasa y valor; mercancía con existencias **400 / 12.000**; la anulada fuera del total; PDF vertical. En un depósito de exportación, `documentaryPartyRole` = `Exporter` y el nombre del exportador (D54) | API (BE-3) |
| QA2-F08-037 | AF-111; D35 (M11) | Las facturas de M11 | C-F08-22 de 2026; con `serviceCategory=Bascula`; C-F08-23 | Noviembre **362.600** (3), diciembre **100.000** (1), año **462.600** (4); con báscula, solo las de báscula; PDF | API (BE-3) |
| QA2-F08-038 | AF-111; D36 | Usuarios Billing y Warehouse | C-F08-24 | 200 con Billing; 403 con Warehouse; CE sigue con 200 | API (BE-3) |

### 6.2 Integración I-08 (navegador)

| ID | Regla de origen | Precondición | Pasos | Resultado esperado | Verificación |
| --- | --- | --- | --- | --- | --- |
| QA2-F08-041 | AF-110; D7, D24, D38 | Facturas de los cuatro servicios | Abrir `/billing/invoices`, cambiar de pestaña, filtrar por placa y estado, ordenar | Sin tarjeta de título; pestañas con contador; columnas de D24 a D27; estado como filtro de columna; menú ⋮ por fila | Pantalla (I-08 (1)) |
| QA2-F08-042 | AF-122; D3, D4, D40 (M1, M2) | Almacenamiento de M2, de un cliente con las retenciones de M1 | «Facturar»: ajustar L1 a 300.000, quitar ReteICA | La franja muestra total 315.000 y el saldo neto; al facturar, la fila pasa a Aprobada con su N.º y el saldo del API | Pantalla (I-08 (1)) |
| QA2-F08-043 | D40 | Una de almacenamiento en $ 0; una con tasa pendiente | Abrir «Facturar» en cada una | N.º deshabilitado con «No aplica»; mensaje de una línea con el enlace a Tasas de cambio y «Facturar» deshabilitado | Pantalla (I-08 (1)) |
| QA2-F08-044 | D6, D39 | Una factura de cada servicio | Abrir el detalle desde la fila y con `?id=` | Drawer con el bloque del servicio (en almacenamiento, con el tipo de mercancía o «Sin tipo», D55), líneas, retenciones, pagos e historial; acciones solo en el menú del encabezado | Pantalla (I-08 (1)) |
| QA2-F08-045 | AF-104; D11, D41 | Báscula de contado sin N.º; otra con N.º | «Asignar N.º SIIGO»; «Corregir N.º SIIGO» | Asignar sin motivo; corregir pide motivo; el N.º cambia en la fila | Pantalla (I-08 (1)) |
| QA2-F08-046 | AF-110; D1, D19, D42 (M7) | La de 042 | «Registrar pago» de 100.000; después «Pago completo» | Dos métodos; el completo muestra el saldo fijo y la deja Pagada | Pantalla (I-08 (1)) |
| QA2-F08-047 | AF-110; D18 | Un cobro de contado nuevo en Báscula | Ver su pago en el detalle y en Pagos | Sin botones de verificar ni rechazar; el pago aparece verificado | Pantalla (I-08 (1)) |
| QA2-F08-048 | AF-109; D9, D45 | Los depósitos de 028 | Abrir `/billing/pending-deposits`; pestañas; expandir; tema oscuro | Solo A, C y D; motivos y tooltip; períodos con fila de total; la tabla interna se lee en tema oscuro | Pantalla (I-08 (1)) |
| QA2-F08-049 | D12, D32, D46 | Los de 028 | «Ver resumen» en A; «Facturar» en D | Drawer del resumen; D se refactura y abre «Facturar» con la factura nueva | Pantalla (I-08 (1)) |
| QA2-F08-050 | D2, D47 | Pagos de 046 y 047 | Abrir `/billing/payments`; filtrar por servicio y método; «Ver factura» | Listado sin estado ni «Nuevo pago»; «No aplica» en el montacargas sin factura; abre el drawer | Pantalla (I-08 (1)) |
| QA2-F08-051 | AF-112, AF-123; D52, D54 | Almacenamiento con «Facturar a» de excepción | «Cambiar destinatario» y «Facturar» | El selector marca «Facturar a»; el «+» crea un tercero y lo deja elegido; al cambiar el destinatario, el drawer muestra el nuevo sin recargar la página | Pantalla (I-08 (1)) |
| QA2-F08-052 | AF-110; D33, D48 (M9) | Los cobros de M9 | Abrir `/billing/reports/service-charges`, consultar, Excel y PDF | Dos bloques con su total y el total por método; Excel con números; PDF del cliente | Pantalla (I-08 (2)) |
| QA2-F08-053 | AF-111; D34, D49 | El depósito de 036 | Abrir `/billing/reports/deposit-billing?number=…`; Excel y PDF | Sin tarjeta de título; franja del depósito; la anulada en rojo tenue con su aviso | Pantalla (I-08 (2)) |
| QA2-F08-054 | AF-111; D35, D50 (M11) | Las de M11 | Abrir `/billing/reports/annual`, expandir noviembre, Excel y PDF | Suma del mes igual a su total; total del año | Pantalla (I-08 (2)) |
| QA2-F08-055 | AF-111; D36 | Usuario de Facturación | Menú › Reportes › Póliza | La página abre y consulta | Pantalla (I-08 (2)) |
| QA2-F08-056 | `P06/` §10; C-F01-157 a C-F01-161 | Una salida con guía y una por abandono | Abrir los cinco reportes | Muestran el N.º de salida y el embalaje, sin «Orden» ni «Unidad» vacíos; Estadísticas cuenta salidas | Pantalla (I-08 (2)) |
| QA2-F08-057 | `P02/` §1.5; D6, D57 | Usuario de Facturación | Recorrer el menú | Facturación: Dashboard, Facturas, Depósitos, Depósitos pendientes y Pagos; Reportes: Cobros por servicio, Póliza y los de hoy; el tablero abre el drawer de una factura, y sus tarjetas «Cartera pendiente», «Facturas vencidas» y «Borradores» abren Facturas con el estado ya filtrado | Pantalla (I-08 (2)) |
| QA2-F08-058 | `PI/` §3 | Todas las pantallas de F08 | Pasar la lista de revisión en el navegador, en tema claro y oscuro | Cada punto con «cumple», «no aplica» o su Dn (D7, D12) | Pantalla (I-08 (2)) |

---

## 7. Transición de datos

- **Pagos sin verificar** (`PM/` §7.2, fila de F08; §1.3): el importador del legacy no trae facturas ni pagos (`B/Wms.Domain/Enums/LegacyImportEntity.cs:5-18`: maestros, depósitos y levantes), y desde BE-1 todo pago nace verificado (D18). No hay pagos que convertir: las bases locales se recrean (`DEC-006`) y staging se recrea en el despliegue final (M17, M25).
- **El importador del legacy no cambia.** Los campos nuevos de la factura (`invoice_date`, `withholding_total` y la tabla `invoice_withholdings`) se llenan solo con las facturas que el sistema genere y facture.
- **Sin comando de transición** (`PM/` §7.1).

---

## 8. Fases por parte

| Fase | Parte | Contenido | Criterio de salida | Estado |
| --- | --- | --- | --- | --- |
| BE-1 | 1 | Facturar, N.º SIIGO, pagos verificados, pago completo y saldo neto; migración `InvoiceIssueAndWithholdings` | QA2-F08-001 a 018 en PASA por API; compuertas de `PM/` §6.1 | Hecha el 2026-11-30 (BE `34be6fc`) |
| BE-2 | 1 | Pestañas, contadores, detalle con el bloque del servicio, Pagos y Pendientes | QA2-F08-021 a 030 en PASA por API | Hecha el 2026-11-30 (BE `3548d0b`) |
| BE-3 | 1 | Cobros por servicio, CPI y anual con PDF; Póliza para Facturación | QA2-F08-033 a 038 en PASA por API | Hecha el 2026-11-30 (BE `b39e443`) |
| FE-1 | 2 | Facturas con el drawer y los diálogos | Compuertas de `PM/` §6.2; lista de `PI/` §3 en cada pantalla | Hecha el 2026-11-30 (FE `3843dfe`) |
| FE-2 | 2 | Pendientes con el resumen y Pagos | Igual | Hecha el 2026-11-30 (FE `3cd137f`) |
| FE-3 | 2 | Los tres reportes | Igual | Hecha el 2026-11-30 (FE `fda55d3`) |
| Revisión | 2 | Revisión del usuario con la sesión simulada (§8.7) | Visto bueno o plan de ajustes ejecutado | Hecha el 2026-11-30: pidió ajustes; [plan de ajustes de la maquetación](plan-cerrado-f2-f08-ajustes-maquetacion-2026-11-30.md) aprobado el 2026-11-30 (`DEC-087`), que reemplaza D28, D38 a D40, D45 y D56 (2) donde su §1.4 lo dice y cambia I-08 (su §7.6); en ejecución |
| I-08 (1) | 3 | Fuentes http y pantallas de facturas, Pendientes y Pagos contra el API | QA2-F08-041 a 051 en PASA en el navegador | Hecha el 2026-12-01 (BE `c3b1a8e`, FE `199eae6`; §13.4) |
| I-08 (2) | 3 | Reportes, Póliza, los cinco reportes de R-SAL, menú, borrado, guardias, docs y fusión | QA2-F08-052 a 058 en PASA; fusión en `fase-2` | Hecha el 2026-12-01 (BE `a3fbcab`, FE `061ccf4`); F08 fusionada en `fase-2` (BE `3614e26`, FE `cadd56d`; §13.4) |

### 8.1 Backend, fase 1 — Facturar, N.º SIIGO y pagos

- **Decisiones:** D1, D3, D4, D10, D11, D13 a D23, D53 y D56 (4 y 5).
- **Endpoints:** C-F08-06 (fecha y retenciones), C-F08-07 a C-F08-13, C-F08-15, C-F08-16, C-F08-28 (contenido) y C-F08-32 (fichas §2.2, grupos B y C; esquemas `invoice.ts`, `invoice-issue.ts` y `payment.ts` para comparar nombres).
- **Reglas:** R1 a R6 (§2.5), con M1 a M8.
- **Archivos:** §3.1, «BE-1». **Migración:** `InvoiceIssueAndWithholdings` (§4).
- **Pruebas:** las de §5 de BE-1.
- **Casos QA:** QA2-F08-001 a 018.
- **Notas:** antes de empezar confirma con `grep` la entrega de F07 (§0.3), ya revisada el 2026-11-29 (§14). `Issue` del dominio aplica, en este orden: destinatario, líneas, recálculo de totales, retenciones, número, fecha, notas y aprobación; todo en una transacción con la descripción de auditoría «Facturar». `CreateVerified` reemplaza el par recibir + verificar en los siete lugares de D18 sin cambiar el monto ni el método.
- **Estado:** Hecha el 2026-11-30. BE `34be6fc` en `f2/f08-operacion-facturas`, desde `fase-2` `9c52348` (sin cambios nuevos de `develop`), con push. QA2-F08-001 a 018 en PASA por API (`Wms.IntegrationTests/Billing/F08/`: `InvoiceIssueTests`, `InvoiceNumberTests`, `InvoicePaymentsTests`, `CashPaymentsVerifiedTests`, `InvoiceRecalculationWithholdingsTests`) y en `Wms.Tests` (`InvoiceIssueMathTests`, `InvoiceBalanceTests`, `InvoiceStatusAfterPaymentTests`, `InvoiceWithholdingRulesTests`, `InvoiceDueDateTests`, `InvoiceNumberRulesTests`, `InvoicePaymentTests`, `BillingControllerSurfaceTests`), con M1 a M8 escritos a mano. `dotnet build Wms.sln` sin errores; `Wms.Tests` 3068 → 3117 y `Wms.IntegrationTests` 1070 → 1090, todas en verde (con `NumberCultureGuardTests`); migración `InvoiceIssueAndWithholdings` con el contenido de §4, aplicada solo en la base local; `has-pending-model-changes` limpio. Notas para FE, BE-2 e I-08:
  - **Casos borde que chocaban con D18 (gana la Dn, `DEC-002`):** (1) `DispatchGuideInvoicedRule` ya no cuenta «tiene un pago verificado» como guía facturada: todo pago nace verificado y Facturación ya no verifica; siguen «aprobada» y «con N.º SIIGO». (2) Volver una guía a «Por facturar» (C-F01-108) revierte su pago de contado aunque esté verificado (`InvoicePayment.RevertCashCollection`); el endpoint no cambia de forma.
  - **Usuario que cobra (D18):** los cobros de báscula y montacargas no recibían el usuario; lo toman del token (`CurrentUser.RequiredId`, `IHttpContextAccessor`), como otros manejadores de báscula.
  - **Ubicación de las reglas:** `InvoiceBalance`, `InvoiceIssueMath`, `InvoiceDueDate` e `InvoiceWithholdingRules` quedaron en `Wms.Domain/Billing/` (no en `BA/…/Services/`), porque las usa `Invoice.Issue`; `StorageWithholdings` (F07) sigue calculando la precarga.
  - **Recálculo (R4):** `Invoice.RecalculateTotals` recalcula las retenciones guardadas; si la factura tiene retenciones y no se cargaron, lanza error. `StorageBillingService` y la consolidada de `BillingService` ya incluyen `Withholdings`; cualquier carga nueva que recalcule debe hacerlo.
  - **Se conservan del dominio** `Invoice.Approve` (lo usa `Issue`) y `AssignInvoiceNumber` (solo pone el número, sin reglas de estado); las reglas de D17 están en `AssignOrCorrectNumber`. `BillingService.RecalculatePendingAmountAsync` se borró (sin uso).
  - **C-F08-06 en BE-1** suma `category`, `invoiceDate`, `effectiveDate`, `isConsolidated`, `fiscalNumberNotApplicable`, `isNonFiscal`, `withholdingTotal`, `withholdings` y `operation` (nulo). Quedan para BE-2 el bloque `operation`, y `recipient` y `warnings` de `invoiceDetailSchema`.
  - **C-F08-09** responde 200 con el detalle (antes 204). La auditoría describe «Asignación del N.º SIIGO {n}» o «Corrección del N.º SIIGO de {anterior} a {nuevo}: {motivo}»; «Facturar» se audita como «Facturar».
  - **Pruebas viejas migradas** a «Facturar» con `BillingIssueApi.IssueOkAsync` (`Wms.IntegrationTests/Billing/`); `OverrideLineTotalTests` ajusta la línea desde «Facturar».
  - **Cobertura parcial por API:** QA2-F08-009 recalcula con `ReplaceStorageLines` sobre la base (la misma ruta que `DEC-022`), no con una corrección de CE; QA2-F08-013 cubre báscula de ingreso (pago y duplicada en $ 0), montacargas sin factura y guía (salida y solo pesaje usan el mismo cambio); QA2-F08-017 comprueba `%PDF` y la fecha del encabezado, no el texto de las retenciones dentro del PDF.

### 8.2 Backend, fase 2 — Listados, detalle, Pagos y Pendientes

- **Decisiones:** D2, D5, D9, D24 a D32, D55 y D56 (4).
- **Endpoints:** C-F08-01 a C-F08-06, C-F08-14, C-F08-17 (fichas §2.2, grupos A, C y D).
- **Reglas:** R7.
- **Archivos:** §3.1, «BE-2». **Migración:** ninguna.
- **Pruebas:** las de §5 de BE-2.
- **Casos QA:** QA2-F08-021 a 030.
- **Notas:** las rutas `invoices/weighbridge`, `…/exit-guides`, `…/forklift`, `…/storage` y `…/to-invoice-counts` van antes de `invoices/{id:guid}` en el controlador (la restricción `:guid` ya las separa, pero se prueba). Cada lista proyecta en SQL (`AsNoTracking`, sin navegaciones sin `Include`, trampa 11) y pagina con `PaginatedList`.
- **Estado:** Hecha el 2026-11-30. BE `3548d0b` en `f2/f08-operacion-facturas`, sobre BE-1 (`34be6fc`; `develop` y `fase-2` sin cambios nuevos), con push; sin migración (`has-pending-model-changes` limpio). QA2-F08-021 a 030 en PASA por API (`Wms.IntegrationTests/Billing/F08/`: `InvoiceTabListsTests`, `PaymentsListTests`, `PendingDepositsTests`) y en `Wms.Tests` (`PendingDepositReasonsTests` con M12, `InvoiceWarningsTests`, `BillingControllerSurfaceTests`). `dotnet build Wms.sln` sin errores; `Wms.Tests` 3117 → 3122 y `Wms.IntegrationTests` 1090 → 1095, todas en verde (salen las 15 de `PendingDepositCriteriaTests` y las 6 de `PendingDepositsListTests`, que reemplazan `PendingDepositReasonsTests` y `PendingDepositsTests`). Notas para FE e I-08:
  - **Pestaña de cada factura:** la misma regla de `InvoiceCategoryResolver` (la `category` del detalle), en SQL (`InvoiceTabs`): almacenamiento si la creó un período; si no, guía, montacargas o almacenamiento por el código del servicio de sus líneas; báscula por omisión. Cada factura cae en una sola pestaña, y los contadores (C-F08-05) usan la misma regla.
  - **Báscula:** el ciclo de la factura es el del ciclo (`WeighbridgeCycle.InvoiceId`) o el de la entrada que la cobró (`WarehouseStorageEntry.WeighbridgeInvoiceId`). `weighedAt` es el primer pesaje (nulo sin pesajes; para ordenar y filtrar cae a la creación de la factura); el tiquete se numera al pesar, así que una factura de contado cobrada antes de pesar llega sin tiquete; los pesos siguen `WeighingTotals` (nulos con menos de dos pesajes). `modality` filtra por el nombre de la modalidad (contiene).
  - **Guía:** `issuedAt` es la creación de la guía; la mercancía va una línea por depósito, producto y embalaje (en la consolidada de dos depósitos con el mismo producto salen dos líneas). **Montacargas:** `usedAt` es el inicio del uso y `hours` el horómetro final menos el inicial; `vehicleType` filtra por el enum `ForkliftVehicleType` (varios, separados por coma), no por el rótulo.
  - **Avisos** (`alerts` de Almacenamiento y `warnings` del detalle; `InvoiceWarnings`, pura): no se guardan en la factura, así que se derivan: la tasa pendiente de sus depósitos («Tasa de cambio pendiente»; en el detalle, «Falta la tasa de cambio de la semana de ingreso del depósito {n}.»), una línea con el valor mínimo (`Source` `MinimumValue` o «(mínimo aplicado)» en la descripción: «Mínimo aplicado») y las advertencias de F07 (D32) y F01 (D41) que el cobro dejó en `detail` (camiones sin precio, sin recepción y sin peso de mercancía), con su frase completa.
  - **Detalle (C-F08-06):** suma `recipient` (`invoiceRecipientRefSchema`; nombre vacío si está pendiente), `warnings` y `operation` según el servicio (nulo si la factura no tiene operación); el almacenamiento toma sus depósitos de las líneas de sus períodos, así que una anulada conserva los suyos aunque el período ya apunte a la refacturada.
  - **Pagos (C-F08-14):** los parámetros pasan a los de `paymentListQuerySchema` (`paymentDateFrom`, `paymentDateTo`, `invoiceNumber`, `serviceCategory`, `recipient`, `paymentMethod`); salen `status`, `customerName`, `fromDate` y `toDate`. La fila conserva `status` y `customerName`.
  - **Pendientes (C-F08-17):** la respuesta suma `reasonCounts` (por el motivo de la fila, con los demás filtros y sin el de motivo, siempre con las tres llaves); el filtro `reason` también es por el motivo de la fila. «Facturar a» es el destinatario de la factura que abre «Facturar», y `billTo` filtra por el destinatario de cualquiera de sus facturas pendientes. Salen `customerId`, `entryDateFrom`, `entryDateTo`, `pendingWorkOnly` y las columnas viejas (`invoiceHistory` con `isZeroValue`, `stakeholders`, `hasOpenPeriod`, `periodsPendingNumber`, …): la no fiscal se ve en el detalle (`isNonFiscal`). Se conserva el estado del depósito de antes (Confirmado y activo, o Cerrado; DEF-F11-028). El pendiente de un período es la suma de sus líneas en su factura vigente (R7); un período sin factura vale su `TotalAmount`.
  - **Caso borde con D31 (gana la Dn, `DEC-002`):** en D de QA2-F08-028 «Facturar» abre la factura del período en curso (la más antigua por facturar), no la refacturación; refacturar la anulada (QA2-F08-029) deja dos Borradores y el motivo pasa a «Borrador sin SIIGO» con «Período cumplido» en `otherReasons`, como ya anotó FE-2.

### 8.3 Backend, fase 3 — Reportes y Póliza

- **Decisiones:** D33 a D37 y D54.
- **Endpoints:** C-F08-18 a C-F08-24 (fichas §2.2, grupo E).
- **Reglas:** R8, con M9 a M11.
- **Archivos:** §3.1, «BE-3». **Migración:** ninguna.
- **Pruebas:** las de §5 de BE-3.
- **Casos QA:** QA2-F08-033 a 038.
- **Notas:** los PDF usan solo las piezas de `BA/Common/Pdf/`; el reporte de báscula de Báscula (`WeighbridgeController.cs:914-945`, `ScaleAccess`) no cambia.
- **Estado:** Hecha el 2026-11-30. BE `b39e443` en `f2/f08-operacion-facturas`, sobre BE-2 (`3548d0b`; `develop` y `fase-2` sin cambios nuevos), con push; sin migración (`has-pending-model-changes` limpio). QA2-F08-033 a 038 en PASA por API (`Wms.IntegrationTests/Billing/F08/`: `ServiceChargesReportTests` y `BillingReportsTests`, con CPI, anual y Póliza) y en `Wms.Tests` (`ServiceChargesBlocksTests` con M9 y M10, `BillingAnnualAggregatorTests` con M11, `WmsPolicyRolesTests`). `dotnet build Wms.sln` sin errores; `Wms.Tests` 3122 → 3134 y `Wms.IntegrationTests` 1095 → 1103, todas en verde (con `NumberCultureGuardTests`). Los tres PDF se revisaron a ojo (encabezado y pie del cliente, carta horizontal y vertical, números es-CO). **Parte 1 cerrada; prompt de backend ejecutado.** Notas para I-08:
  - **Cobros por servicio (C-F08-18):** un cobro es la factura de una operación (el ciclo de báscula, por `WeighbridgeCycle.InvoiceId` o la entrada que la cobró; la guía, por su línea; el uso del montacargas), contada por la creación de la factura en Colombia; las anuladas, fuera. El bloque sale del modo de pago de la operación (báscula y guía) o de «Requiere factura» (montacargas). `paymentMethod` es el del primer pago no rechazado y va solo en el bloque de contado (en los demás, nulo); `totalsByMethod` agrupa por método en el orden del enum. `deposits`, `documents` y `merchandise` se escriben solo en las filas de guía (`documents` con cadena vacía si el depósito no tiene documento comercial); en montacargas sin factura, `invoiceNumber` nulo y `fiscalNumberNotApplicable` verdadero (el PDF dice «No aplica»). Rango de 31 días contando los dos extremos. `service=Almacenamiento` da «Elija el servicio del reporte.»; sin fechas, 400 «Elija la fecha inicial y la final del reporte.» (mensaje nuevo, fuera de la ficha); un valor de enum no válido da el 400 de enlace de ASP.NET.
  - **Por CPI (C-F08-20):** el 404 pasa a «No existe el depósito {n.º}.», el de la ficha y del simulado de FE-3 (hoy decía «No se encontró el depósito '{n.º}'.»); el 400 sin número sigue «El número de depósito es requerido.» (el simulado de FE-3 dice «Indique el número del depósito.»: gana el API). `documentaryPartyRole` sale de `DepositDocumentaryParty` (importador antes que exportador; nulo sin ninguno, y entonces `importerName` es el cliente, como hoy). El peso de ingreso es la suma del neto de sus entradas, el despachado proporcional a la cantidad (como C-F08-31) y las existencias la diferencia; `cargoValueCop` sigue la regla del cobro (en COP, el mismo; si no, por la tasa; sin tasa, nulo). `status` sigue como texto del enum.
  - **Anual (C-F08-22):** sin `serviceCategory` cuenta todos los servicios; con él, la pestaña de la factura (`InvoiceTabs`, la misma regla de la `category` del detalle). `total` y `totalAmount` son el total de la factura (antes, la suma de las líneas del servicio). Solo vienen los meses con facturas, como hoy. `InvoiceCategoryResolver` suma una sobrecarga con lo leído en SQL.
  - **PDF:** `BA/Reports/Pdf/` (`ReportPdfLayout` común); nombres `cobros-{bascula|guia-salida|montacargas}-{desde}-{hasta}.pdf`, `facturacion-cpi-{n.º}.pdf` y `facturacion-anual-{año}.pdf`.
  - **Póliza (C-F08-24):** `PolicyReportAccess` en la clase `PolicyReportsController`; Billing 200, Warehouse 403, CE 200. Falta que I-08 (2) sume Billing a la página y al menú y aplique el cambio 1 de §10 si el usuario lo aprueba.

### 8.4 Maquetación, fase 1 — Facturas, detalle y diálogos

- **Decisiones:** D1, D3, D4, D6, D7, D10, D11, D38 a D44, D51, D52 y D54 a D57.
- **Endpoints que maqueta:** C-F08-01 a C-F08-09, C-F08-12, C-F08-13, C-F08-25 a C-F08-30, C-F07-05, C-F07-06 y C-F01-141 (§2.4).
- **Archivos:** §3.2, «FE-1». Copia los esquemas de §2.3 tal cual (los de F07, importados de sus archivos).
- **Simulados:** facturas de los cuatro servicios con todos los estados, una consolidada, una no fiscal, una con tasa pendiente y el borrador de M1 y M2, para que la vista previa del diálogo dé los valores de §2.5.
- **Pruebas:** `invoice-action-rules.spec.ts`, `invoice-issue-math.spec.ts`, los tres de diálogos y `mocks.spec.ts`.
- **Wireframes:** P-FAC-01 a P-FAC-06 (`facturacion.html:14-107`).
- **Estado:** Hecha el 2026-11-30: FE `3843dfe` en `f2/f08-operacion-facturas`, cortada de `fase-2` `e4acd2f` (`develop` sin cambios), con push. `/billing/invoices` rediseñada en su ruta con las cuatro pestañas y su contador «Por facturar», una tabla por pestaña (`InvoiceWeighbridgeTable`, `InvoiceExitGuideTable`, `InvoiceForkliftTable`, `InvoiceStorageTable`), el estado como filtro múltiple en su columna (D7), «Exportar» de la pestaña activa y `?tab=`, `?status=` e `?id=` (D57); el drawer del detalle con sus cinco secciones y las acciones de D44; «Facturar», «Asignar/Corregir N.º SIIGO», «Pago completo/Registrar pago», «Editar observaciones/detalle» y «Cambiar destinatario» (D43). Contratos de §2.3 copiados tal cual; fuentes `invoice`, `invoice-recipient` y `payment` con sus simuladas en `F/features/billing/mocks/` (la vista previa y el simulado dan M1, M2, M5 y M7); la página en `MAQUETACION_PAGES`; nada en el menú. `yarn test` 1086 → 1124 (187 → 193 archivos) en verde, lint 301 → 300 errores (ninguno en archivos tocados), build 0. Lista de `PI/` §3 pasada en las seis pantallas, sin excepciones nuevas (D7 en Facturas). Verificado en el navegador con la sesión simulada (`?roles=Admin,Billing`): «Facturar» de M2 con la línea en $ 300.000 da total $ 315.000, retenciones $ 13.862,39 y saldo $ 301.137,61; «Pago completo» de M7 registra $ 125.368 y la deja Pagada. Notas para FE-2 e I-08:
  - `AppDataTable` suma el filtro `multiselect` (D7) y `AppDetailAction` la marca `separator` («Anular» tras un divisor, D44); los dos son aditivos.
  - Las reglas viejas pasaron a `F/features/billing/utils/invoice-action-rules-legacy.ts` (con su prueba `invoice-action-rules-legacy.spec.ts`) para que `InvoiceActionsDialog` y `[id].vue` sigan compilando: I-08 los borra juntos. `PaymentDialog.vue` y `CustomerSelect.vue` siguen en el repo hasta I-08.
  - `UpdateRecipientDialog` conserva sus props (`visible`, `invoiceId`, `updated`) y suma `subtitle` y `currentCustomerId`; ya va por `invoice-recipient.source.ts` (simulada), así que en `[id].vue` también usa los simulados hasta I-08.
  - Los rótulos de estado son los de `InvoiceStatusBadge` («Pendiente Aprobación», «Pago Parcial»), en la etiqueta y en el filtro (PI-32).
  - FE-2 reúsa `InvoiceIssueDialog` (prop `invoiceId`) y `InvoiceDetailDrawer` para «Ver factura» de Pagos.

### 8.5 Maquetación, fase 2 — Pendientes y Pagos

- **Decisiones:** D2, D9, D12, D45 a D47, D51.
- **Endpoints que maqueta:** C-F08-14, C-F08-17, C-F08-27, C-F08-31; reusa «Facturar» de FE-1.
- **Archivos:** §3.2, «FE-2».
- **Simulados:** los cuatro depósitos de QA2-F08-028 y pagos de los cuatro servicios, con uno de montacargas sin factura.
- **Pruebas:** `mocks.spec.ts` (lo de la fase) y una del motivo y su tooltip.
- **Wireframes:** P-FAC-07 (`facturacion.html:108-120`) y P-TR-02.
- **Nota:** revisa la tabla interna en tema oscuro (H-082) con `resize_window` y `colorScheme: dark`, y pon la captura en el reporte.
- **Estado:** Hecha el 2026-11-30: FE `3cd137f` en `f2/f08-operacion-facturas`, sobre `3843dfe` (FE-1), con push. `/billing/pending-deposits` rediseñada en su ruta (D45): sin tarjeta de título ni de filtros, pestañas «Todos», «Período cumplido», «Borrador sin SIIGO» y «Anulada sin refacturar» con su contador (`reasonCounts`, contados sin el filtro del motivo), filtros en la columna, «Exportar», el aviso de tasa pendiente junto al N.º del depósito, el motivo con los otros en su tooltip, la fila expandida «Períodos y facturas» (`PendingDepositExpansion`, con `DepositTableBlock` y las filas «Total» y «Pendiente por facturar») y, en la fila, «Facturar» (abre `InvoiceIssueDialog`; si solo hay anuladas, «Refacturar y facturar», D32) y «Ver resumen» (`DepositSummaryDrawer`, D12, D46). `/billing/payments` rediseñada como listado de consulta (D2, D47): sin estado ni «Nuevo pago», filtros por fecha, factura, servicio, destinatario y método (los dos de D1), comprobante de solo icono y «Ver factura», que abre `/billing/invoices?id=`. Contrato `pending-deposit.ts` copiado tal cual; fuente `pending-deposit` con su simulada, que calcula D9 y R7 sobre el estado de las facturas del simulado de FE-1 (facturar o refacturar cambia la lista en la misma sesión); `payment.source.ts` suma `list` (C-F08-14), con los pagos de las facturas simuladas; tres facturas simuladas nuevas (49, 50 y 51) para los depósitos A y D de QA2-F08-028 y uno con solo su anulada. Las dos páginas en `MAQUETACION_PAGES`; nada en el menú. `yarn test` 1124 → 1135 (193 → 194 archivos) en verde, lint 300 → 298 errores (ninguno en archivos tocados), build 0. Lista de `PI/` §3 pasada en las tres pantallas, sin excepciones nuevas (D12 en el resumen). Verificado en el navegador con la sesión simulada (`?roles=Admin,Billing`): «Refacturar y facturar» de 2026BA00007 abre «Facturar» con la factura nueva y, al facturar, el depósito sale de la lista; la tabla interna se lee en tema oscuro (H-082). Notas para I-08:
  - D31 frente a QA2-F08-049: con una anulada y el período en curso en Borrador (D), «Facturar» abre el Borrador, la más antigua por facturar (D31); la refacturación primero (D32) aplica cuando el depósito solo tiene anuladas. QA2-F08-049 dice «D se refactura»; gana D31 (`DEC-002`).
  - `reasonCounts` cuenta por el motivo principal de cada depósito, con los filtros de las columnas y sin el del motivo; la suma es el contador de «Todos».
  - «Ver factura» de Pagos navega a Facturas (D47) en lugar de abrir el drawer en la misma página, para que las acciones del drawer tengan sus diálogos (PI-09).
  - `PendingDepositsFilters.vue`, `DepositSummaryDialog.vue`, `DepositInvoiceHistoryTable.vue` y los composables viejos de Pendientes y Pagos quedan sin uso desde las páginas; los borra I-08 (2).

### 8.6 Maquetación, fase 3 — Reportes

- **Decisiones:** D33 a D35, D37, D48 a D50, D51 y D54.
- **Endpoints que maqueta:** C-F08-18 a C-F08-23.
- **Archivos:** §3.2, «FE-3». Saca `/billing/reports/annual` y `/billing/reports/deposit-billing` de `TITLE_CARD_PENDING` (`FT/unit/guards/list-pattern-routes.ts:101-105`) y suma `/billing/reports/service-charges` a `OUTSIDE` («Reporte»).
- **Simulados:** los datos de M9 a M11 y el depósito de QA2-F08-036.
- **Pruebas:** `mocks.spec.ts` (lo de la fase).
- **Wireframes:** P-FAC-08 a P-FAC-10 (`facturacion.html:121-157`).
- **Estado:** Hecha el 2026-11-30: FE `fda55d3` en `f2/f08-operacion-facturas`, sobre `3cd137f` (FE-2; `develop` y `fase-2` sin cambios nuevos), con push. `/billing/reports/service-charges` nueva y `/billing/reports/deposit-billing` y `/billing/reports/annual` rediseñadas en su ruta, sin tarjeta de título (`<h1 class="sr-only">`), con la tarjeta de filtros y, a la derecha, «Exportar Excel» y «Descargar PDF». Cobros por servicio: dos bloques con el marco de `DepositTableBlock` (`ServiceChargesBlock`), las columnas de D33 por servicio, la fila de total, el total por método al pie del de contado y el total del reporte en una franja. Por CPI: `?number=`, el encabezado del depósito en una franja de una línea con «Importador» o «Exportador» (D54) y el valor de la mercancía en su moneda y en COP, la mercancía con fila de total, las salidas y las facturas con la anulada en rojo tenue y su `AppAlertIcon` `danger`, sin columna de estado, fuera del total. Anual: «Todos» por omisión, fila expandida con el listado del mes en `DepositTableBlock` y su suma, y la fila de total del año. Contrato `billing-report.ts` copiado tal cual; fuente `billing-report` con su simulada (M9, M10, M11 y el depósito de QA2-F08-036, más uno de exportación), con los mensajes de las fichas (los tres 400 de C-F08-18 y el 404 por CPI) y PDF ficticios; los Excel de §2.6 en `F/features/billing/utils/billing-report-export.ts`. `TITLE_CARD_PENDING` quedó vacía; las tres páginas en `MAQUETACION_PAGES`; nada en el menú. `yarn test` 1135 → 1146 (194 → 195 archivos) en verde, lint 298 → 298 errores (ninguno en archivos tocados), build 0. Lista de `PI/` §3 pasada en las tres pantallas, sin excepciones. Verificado en el navegador con la sesión simulada (`?roles=Admin,Billing`): M9 (contado $ 90.000 con Efectivo y Transferencia, por cobrar $ 45.000, total $ 135.000), M10 ($ 142.800 y $ 60.000), «El reporte admite hasta 31 días.» con 40 días, QA2-F08-036 (existencias 400 / 12.000 kg, total $ 272.600 sin la anulada) también en tema oscuro, el exportador de 2026BE00003, el 404 y M11 (noviembre $ 362.600 con su suma, año $ 462.600). Notas para I-08 (2):
  - **`/billing/reports/service-charges` no entró a `OUTSIDE`** (`FT/unit/guards/list-pattern-routes.ts`), como pedía esta fase: la guardia `list-pattern.spec.ts` exige que toda ruta de sus listas esté en el menú, y la maquetación no enlaza nada. I-08 (2) la suma a `OUTSIDE` («Reporte») al ponerla en el menú; la página ya cumple la regla del `<h1>`.
  - `useBillingAnnualReport` y `useDepositBillingReport` de `F/features/billing/composables/useBillingReports.ts`, `getBillingAnnual` y `getDepositBilling` de `billing-service.ts` y sus tipos de `F/features/billing/types` quedan sin uso desde las páginas; los borra I-08 (2) junto con `mocks/`.
  - El filtro de CPI manda el texto como `warehouseStorageNumber` (C-F08-20); el rótulo es «N.º depósito o CPI» (D49).

### 8.7 Revisión del usuario (después de FE-3)

Con FE-1 a FE-3 cerradas y con push, el usuario revisa las pantallas en `yarn dev` con la sesión simulada (`?roles=Admin,Billing`) antes de I-08: `/billing/invoices` (las cuatro pestañas, el drawer y los diálogos), `/billing/pending-deposits`, `/billing/payments` y los tres reportes. Si pide ajustes, van en un plan de ajustes de la maquetación y se ejecutan en `f2/f08-operacion-facturas` antes de I-08. El agente de maquetación, al cerrar FE-3, le dice al usuario qué rutas abrir y con qué roles.

---

## 9. Riesgos

| # | Riesgo | Mitigación |
| --- | --- | --- |
| R1 | El plan se escribió antes de que F07 existiera en código | Revisado el 2026-11-29 contra F07 y sus ajustes integrados (§14): los nombres coinciden y las líneas están al día. Queda el riesgo de que `fase-2` avance antes de lanzar: §0.3, cada ejecutor confirma con `grep` y se detiene ante una diferencia |
| R2 | El saldo neto cambia `PendingAmount` para todos sus lectores (mora, tablero, avisos, conciliación) | Se cambia en un solo lugar del dominio (D20); QA2-F08-007 a 009 y la suite completa de BE-1 |
| R3 | Siete cobros de contado cambian a la vez (D18) | Un método de dominio (`CreateVerified`); QA2-F08-013 los recorre todos |
| R4 | Retirar `approve`, `override`, `verify` y `reject` rompe pruebas que los usan | Se ajustan en sus *helpers* para facturar con C-F08-08; `BillingControllerSurfaceTests` impide que vuelvan |
| R5 | El ajuste por línea choca con una línea ya sobrescrita en Borrador por la vía de hoy | 409 de la ficha; con la sobrescritura suelta retirada (D3), solo pasa con datos de antes de BE-1, y las bases locales se recrean |
| R6 | La vista previa del diálogo (frontend) y el cálculo del API difieren en un redondeo | El frontend repite R1 a R3 con los mismos casos M1 a M4 en Vitest; el API manda y responde el resultado |
| R7 | Cinco reportes de otras features leen campos que el backend ya cambió (C-F01-157 a C-F01-161) | I-08 (2) los adapta con QA2-F08-056; no se maquetan |
| R8 | La consolidada mezcla depósitos de varios períodos en la pestaña Almacenamiento y en Pendientes | Una línea por depósito en la fila (PI-05); el pendiente por depósito suma solo sus líneas (R7); QA2-F08-024 |
| R9 | El reporte de cobros con 31 días de báscula puede ser largo en PDF | Tope de 31 días (D33); el PDF repite el encabezado y el pie en cada hoja |
| R10 | `AppPageHeader` sigue en uso después de F08: con F07 integrada lo usan las cinco páginas de F08, Notificaciones (F09) y `F/components/app/AppTable.vue` | No se borra en F08; lo borra la feature de su último uso (plan de F09, D27) |

---

## 10. Fuera de alcance

- La configuración de facturación, el «Facturar a», los acuerdos, las fórmulas, el IVA por servicio y la configuración de retenciones (F07). F08 los usa.
- El cobro de la operación (`AppChargeForm`), el cambio de modo de pago de la guía y la guía de despacho (F03, F04 y F06); F08 solo cambia el estado del pago que crean (D18).
- El reporte de báscula del rol Báscula (`/operations/weighbridge/reports`) y el tablero de Facturación (`/billing`), salvo su enlace al detalle (D6).
- Los tipos de notificación configurables (F09), staging, el despliegue final (`PM/` §7.3) y estimar esfuerzo.

**Cambios al hub que este plan propone** (los aplica I-08 (2) solo con el «sí» del usuario, §13.2):

1. `D/contexto/convenciones-tecnicas.md` §4, tabla de políticas, después de `InventoryReportAccess`: «| `PolicyReportAccess` | Admin, ForeignTrade, Billing (el informe de póliza, `GET reports/policies` y su detalle; F08, AF-111) |».
2. `D/contexto/convenciones-tecnicas.md` §3, «Páginas que no son listados», viñeta «Guardia»: «salvo las de `TITLE_CARD_PENDING` (con la fase que la rehace; hoy, los dos reportes de Facturación de F08)» pasa a «salvo las de `TITLE_CARD_PENDING` (con la fase que la rehace; vacía desde F08)».
3. `D/contexto/decisiones.md`, `DEC-024`, al final: «*Construida en F08 de la fase 2: «Facturar» pone el N.º SIIGO en un paso (AF-122); la factura de contado lo recibe una vez sin motivo y, con número, se corrige con motivo salvo en Anulada (AF-104; plan de F08, D11 y D17).*»
4. `D/contexto/patrones-de-interfaz.md` §4, fila de F08: «Por planear» pasa a «Planeado: aplica este documento por pantalla (plan de F08, §1.5), con dos excepciones aprobadas (D7 y D12)».

---

## 11. Prompts por parte

- Parte 1 (backend): [prompt-f2-f08-operacion-facturas-backend-2026-11-28.md](prompt-f2-f08-operacion-facturas-backend-2026-11-28.md), rama `f2/f08-operacion-facturas` del backend.
- Parte 2 (maquetación): [prompt-f2-f08-operacion-facturas-maquetacion-2026-11-28.md](prompt-f2-f08-operacion-facturas-maquetacion-2026-11-28.md), rama `f2/f08-operacion-facturas` del frontend.
- Parte 3 (I-08): [prompt-f2-f08-operacion-facturas-integracion-2026-11-28.md](prompt-f2-f08-operacion-facturas-integracion-2026-11-28.md), las dos ramas.
- Planificador: [prompt-f2-f08-operacion-facturas-planificador-2026-11-28.md](prompt-f2-f08-operacion-facturas-planificador-2026-11-28.md).

---

## 12. Mensajes de commit sugeridos

Cada uno termina con la línea de coautoría que indique la sesión.

- BE-1: `feat(facturacion): facturar en un paso, N.º SIIGO corregible, pagos verificados y saldo neto de retenciones (DEC-080, F08)`
- BE-2: `feat(facturacion): pestañas de facturas con columnas propias, pagos y depósitos pendientes con trabajo (DEC-080, F08)`
- BE-3: `feat(reportes): cobros por servicio, facturación por CPI y anual en PDF, y póliza para Facturación (DEC-080, F08)`
- FE-1: `feat(facturacion): maqueta de facturas con detalle en drawer, facturar, N.º SIIGO y pagos (DEC-080, F08)`
- FE-2: `feat(facturacion): maqueta de depósitos pendientes y pagos (DEC-080, F08)`
- FE-3: `feat(reportes): maqueta de cobros por servicio, facturación por CPI y anual (DEC-080, F08)`
- I-08 (1): `feat(facturacion): facturas, pendientes y pagos contra el API (DEC-080, F08, I-08)`
- I-08 (2): `feat(facturacion): reportes, póliza y menú de Facturación integrados; se retiran las pantallas viejas (DEC-080, F08, I-08)`
- Fusión: `merge: F08 «Operación de facturas» en fase-2 (DEC-080, DEC-081)`

---

## 13. Integración I-08 (parte 3)

I-08 ocupa los dos repos, en `f2/f08-operacion-facturas`, después de la revisión del usuario (§8.7). Dos fases, una por turno.

### 13.1 I-08 (1) — Facturas, Pendientes y Pagos contra el API

- **Fuentes http** (`PM/` §5.2, con `~/shared/http/contract-api`): `F/features/billing/services/invoice.http.ts` (C-F08-01 a C-F08-09, C-F08-25 a C-F08-29), `invoice-recipient.http.ts` (C-F07-05, C-F07-06, que responde 204 sin cuerpo, D52, y el alta rápida C-F01-141 con la fuente integrada de F02), `payment.http.ts` (C-F08-12 a C-F08-14, C-F08-30) y `pending-deposit.http.ts` (C-F08-17, C-F08-31). Cada `*.source.ts` cambia su línea activa; se borran sus `mocks/`; las fuentes pasan a `INTEGRATED_SOURCES` y sus páginas salen de `MAQUETACION_PAGES` (`FT/unit/guards/mock-sources.spec.ts`).
- **Enlaces al detalle** (D6): el tablero (`F/pages/billing/index.vue:114`) y Pagos abren `/billing/invoices?id={id}`; los accesos del tablero con `?status=` siguen filtrando (D57).
- **Casos QA:** QA2-F08-041 a 051 en el navegador, contra el backend local de la rama, con usuarios de prueba por rol (sus contraseñas no se copian).
- **Lista de revisión** de `PI/` §3 en cada pantalla de la fase, en el navegador.
- **Commit y push** de los dos repos.

### 13.2 I-08 (2) — Reportes, Póliza, menú, borrado, guardias y fusión

- **Fuente http** `billing-report.http.ts` (C-F08-18 a C-F08-23).
- **Póliza** (D36): `requiredRoles` de `F/pages/reports/policies.vue:16` suma `Billing`.
- **Los cinco reportes de R-SAL** (C-F01-157 a C-F01-161): `F/features/reports/types/abandonment-reports.ts`, `daily-outgoing-goods.ts` e `index.ts`, y las páginas `F/pages/reports/abandonment-candidates.vue`, `abandonment-exits.vue`, `daily-outgoing-goods.vue`, `statistics.vue` y `warehouse-movements.vue`, pasan de `loadingOrderNumber`, `unitMeasure`, `activeLoadingOrders` y `pendingLoadingOrders` a los campos que ya devuelve el backend («Salida» y «Embalaje» en sus columnas y en el Excel). Antes, `git grep` de esos nombres en `F/`.
- **Menú** (`F/components/layout/menu-model.ts:118-162`; `P02/` §1.5): Facturación queda con Dashboard, Facturas, Depósitos (de los ajustes de F07, D34), Depósitos pendientes y Pagos (D2); Reportes suma «Cobros por servicio» (`/billing/reports/service-charges`, Admin y Billing) antes de «Facturación por CPI», y «Póliza» suma `Billing`. El comentario de `:133` («Cobros por servicio llega con F08») se borra.
- **Guardias** (`FT/unit/guards/list-pattern-routes.ts`): `/billing/invoices`, `/billing/payments` y `/billing/pending-deposits` pasan de `PENDING` a `PATTERN`; `F08` sale de `PENDING_FEATURES` (`:114`, hoy `F03`, `F08` y `F09`); `TITLE_CARD_PENDING` queda vacía (lo hizo FE-3); `/billing/reports/service-charges` en `OUTSIDE`. `MAQUETACION_PAGES` queda vacía.
- **Se borra** (cada uno después de `git grep` de quién lo importa, trampa 7): `F/pages/billing/invoices/[id].vue`; `F/features/billing/components/InvoiceActionsDialog.vue`, `ManualTrmDialog.vue` (su endpoint lo retiró F01, C-F01-140), `OverrideAmountDialog.vue`, `PaymentDialog.vue`, `PendingDepositsFilters.vue`, `DepositSummaryDialog.vue`, `DepositInvoiceHistoryTable.vue` y `CustomerSelect.vue` (con F07 integrada ya solo lo usan `PendingDepositsFilters.vue` y el `UpdateRecipientDialog.vue` de hoy, D43); los composables que reemplazan las consultas nuevas (`useInvoiceActions`, `useAssignInvoiceNumber`, `useRecordPayment`, `useVerifyPayment`, `useBillingOverride`, `useRegisterManualTrm`, `useInvoices`, `useInvoiceDetail`, `usePayments`, `usePendingDeposits`, `useDepositSummary`, `useBillingReports`, `useInvoiceRecipientCandidates`, `useUpdateInvoiceRecipient`, `useReissueInvoice`) y lo que quede sin uso de `F/features/billing/services/billing-service.ts`, `types/` y `utils/` (`payment-actions.ts`, `payment-invoice-label.ts`, `pending-deposit-status.ts`); y sus pruebas (`FT/components/billing/PaymentDialog.spec.ts`, `OverrideAmountDialog.spec.ts`, `DepositInvoiceHistoryTable.spec.ts` y las de lo borrado). `AppPageHeader` **no** se borra: lo sigue usando Notificaciones (F09) (R10).
- **Casos QA:** QA2-F08-052 a 058 en el navegador; QA2-F08-058 es la lista de revisión de `PI/` §3 en todas las pantallas de F08, en tema claro y oscuro.
- **Docs:** los casos QA de §6 se copian con su resultado a `D/qa/casos-qa2-f08-operacion-facturas-AAAA-MM-DD.md` (formato de `D/qa/casos-qa2-f06-ajustes-qa-2026-11-27.md`); el hito en `D/contexto/estado.md`; los cambios al hub de §10, solo los que el usuario apruebe; el estado en este plan, `D/planes/README.md` y la matriz.
- **Fusión** de `f2/f08-operacion-facturas` en `fase-2` en los dos repos, con `--no-ff`, y push. Al cerrar, el agente le dice al usuario qué puede probar en local.

### 13.3 Criterio de salida

- Las compuertas de `PM/` §6.3 en los dos repos.
- QA2-F08-041 a 058 en PASA en el navegador, y QA2-F08-001 a 038 siguen en PASA (la suite de integración en verde).
- Ningún import de `mocks/` de billing fuera de las pruebas; la carpeta `mocks/` de F08, borrada.
- `git grep` sin usos de lo borrado.

### 13.4 Estado

**I-08 (1) hecha el 2026-12-01** (BE `c3b1a8e`, FE `199eae6`, rama `f2/f08-operacion-facturas`, con push; `develop` ya estaba en `fase-2` y `fase-2` en la rama, en los dos repos). Leída con los ajustes de la ronda 1 (`DEC-087`, su §7.6) y de la ronda 2 (`DEC-088`, sus §7.7, §12.5 y §13.5), que mandan sobre este plan donde lo contradicen.

- **Fuentes http** (`F/features/billing/services/`): `invoice.http.ts` (C-F08-01 a C-F08-04 con `search`, `due` y orden; C-F08R-07 `receivable-counts`; C-F08R-08 `payable`; C-F08-06 a C-F08-09; anular, refacturar, PDF y C-F08R-06; C-F07-54), `invoice-recipient.http.ts` (C-F07-05, C-F07-06 con 204, C-F01-141), `payment.http.ts` (C-F08-12 a C-F08-14, C-F08R-09, C-F08-30 con el campo `file`), `pending.http.ts` (C-F08M-01 y C-F08M-02 con `OrphanDraft` y `Almacenamiento`) y `pending-deposit.http.ts` (C-F08-17 con `reasonCounts`, C-F08-31 ampliado). Sin `to-invoice-counts`, `send` ni `to-number`. Las cinco fuentes pasan a `INTEGRATED_SOURCES`; sus simuladas, a `FT/fixtures/billing/` (solo pruebas, con `vi.mock` de cada fuente); Pendientes, Facturas, la página del detalle y Pagos salen de `MAQUETACION_PAGES`. Quedan para I-08 (2) `billing-report.source.ts`, su simulada en `F/features/billing/mocks/` y los tres reportes en `MAQUETACION_PAGES`. Sale `modalities()` de la fuente de Facturas (sin uso desde FE-B3).
- **Búsqueda por destinatario** (visto bueno del usuario, ronda 2 §13.5): C-F08M-02 busca también el nombre del destinatario en el área `Invoice` (`BA/Billing/Common/Services/PendingServiceRows.cs`), como dice la ayuda de D49; pruebas en `DetailSearchTests` y `F08.PendingQueuesTests`.
- **Defectos de la integración, corregidos en la fase** (`flujo-de-trabajo-agentes.md` §3): (1) el API numera desde 0 la única línea de las facturas de báscula, guía y montacargas (`InvoiceItem.Create`, desde antes de F08) y el contrato pedía ≥ 1: el detalle de esas facturas no abría. `lineNumber` pasa a `min(0)` y el diálogo «Facturar» rotula la línea por su posición. (2) Una no fiscal por estar en $ 0 (valor mínimo) pide el N.º SIIGO en el API si el operario sube el valor de la línea (`Invoice.cs:494-498`), pero el diálogo lo dejaba en «No aplica»: regla pura `issueRequiresNumber` (`invoice-issue-math.ts`) con su prueba. (3) C-F07-05 solo trae los terceros de los depósitos y los «Facturar a»; en báscula, guía y montacargas viene vacío, así que el selector no mostraba el destinatario actual ni dejaba elegido al cliente del «+» (la simulada ofrecía todos los clientes): `invoice-recipient.http.ts` suma, después de los candidatos, los clientes que coinciden con la búsqueda (`GET stakeholder`, rol Cliente, que el API acepta: `InvoiceRecipientAssigner`) y `byId` resuelve el elegido. (4) Estadísticas ya no lee `sentCount` (nota de BE-B1).
- **Compuertas** (suite completa; «antes» corrido sobre BE `3fe2a6c` y FE `2c3c6ad` en worktrees temporales): `dotnet build Wms.sln` 0 errores; `Wms.Tests` 3265 → 3265 en verde; `Wms.IntegrationTests` 1119 → 1119 en verde; `has-pending-model-changes` limpio (sin migración; la base local ya tenía `RemoveInvoiceSentState`). `yarn build` código 0; `yarn test` 207 archivos, 1258 → 1259 en verde; lint de los archivos versionados 81 → 81 errores (169 avisos), ninguno en archivos tocados (`yarn lint` sobre todo el árbol suma carpetas ignoradas como `.claude/worktrees/` y `test/.nuxt/`).
- **Casos QA en el navegador** (backend local de la rama y `yarn dev` en 3000, usuario de prueba de Facturación; datos de la base local, más lo creado para la QA por API: retenciones y «Facturar a» de «Cliente Cobro Ejemplo», un período cerrado de 2026BA00002 y un cobro de contado de solo báscula): QA2-F08-041, 042 (con la línea en $ 3.000.000 en lugar de M2: total 3.000.000, retenciones 134.873,95, saldo 2.865.126,05, igual en el API), 044 a 051 en PASA; 043 en PASA en su parte de $ 0, y la tasa pendiente cubierta por `invoice-issue-dialog.spec.ts` y `F08.InvoiceIssueTests` (no se puede producir en la base local sin SQL: toda semana desde el 09/11/2026 tiene tasa y la fecha de ingreso no puede ser anterior a Vigilancia). QA2-F08M-011, 012, 014, 016 a 018 en PASA; 013 en PASA con una de un depósito y una de báscula (no hay consolidada en la base local; la cubre `storage-operation-layout.spec.ts`); 015 en PASA en el inicio en Pendientes y las dos redirecciones (el menú de D18 es de I-08 (2)); 019 no aplica (la ronda 2, D7, retiró «Seguimiento en Facturas»; `?status=` precarga el chip «Estado»). QA2-F08R-021 a 029, 041 a 044 y 061 a 063 en PASA (029: Pagos y la página; los reportes siguen simulados hasta I-08 (2); 061 con las colas reales, 31 filas). Capturas fuera de git, en la carpeta de notas de la sesión (`i08-1-capturas/`).
- **Lista de `PI/` §3** en Pendientes (dos pestañas, paneles, aviso y su diálogo), Facturas, la página, «Facturar», «Registrar pago», «Agregar pago», «Anular pago», «Editar», «Asignar/Corregir N.º SIIGO» y Pagos, con datos reales, claro y oscuro (1366×768, 1920×1080, 900 y 375 px): 1 a 4, 6 a 18 y 20, 22 a 24 cumplen; 5 cumple (placa en `VehiclePlateTag`; en las listas con panel no hay columnas, excepción de `DEC-088`); 19 y 21 no aplican; las excepciones son las de `DEC-088` (lista con panel, búsqueda en el detalle, página del detalle) y la acotada de la ayuda bajo la búsqueda (ronda 2, D44/D49).
- **Para el usuario y para I-08 (2):** (a) asignar el tipo de mercancía a un depósito cuya factura ya se facturó y pagó la recalcula (`DEC-022`, regla de F07) y descarta el ajuste de «Facturar»: en la QA, FE-I08-002 pasó de $ 3.000.000 a $ 0 con saldo a favor del cliente; (b) la advertencia del valor mínimo («… revise su valor antes de facturar.») sigue en la factura ya facturada; (c) en una no fiscal sin número los avisos dicen «Factura No aplica anulada.»; (d) el período del Excel de Almacenamiento sale como `yyyy-MM-dd`; (e) el menú sigue el de antes de F08 hasta I-08 (2).

**I-08 (2) hecha el 2026-12-01** (BE `a3fbcab`, FE `061ccf4`, rama `f2/f08-operacion-facturas`, con push; `develop` ya estaba en `fase-2` y `fase-2` en la rama, en los dos repos). **F08 fusionada en `fase-2`** con `--no-ff` y push: BE `3614e26`, FE `cadd56d`. Leída con §7.6 de la ronda 1 (`DEC-087`) y §7.7, §12.5, §13.5 y §14 de la ronda 2 (`DEC-088`; D56 a D59).

- **Reportes contra el API:** `billing-report.http.ts` (C-F08-18 a C-F08-23; los PDF llegan con el nombre de `Content-Disposition`); su simulada pasa a `FT/fixtures/billing/` y se borra `F/features/billing/mocks/`; la fuente entra a `INTEGRATED_SOURCES` y `MAQUETACION_PAGES` queda vacía. **Póliza** (D36): `requiredRoles` suma `Billing` y el menú también. **Los cinco reportes de R-SAL** (C-F01-157 a C-F01-161): «Salida» (`exitNumber`) en lugar de «Orden» en Diario de salidas (pantalla y Excel), Salidas a destino de abandono y los despachos de Movimientos por depósito; sale «Unidad» de Mercancía en abandono y de Movimientos (el API ya no la devuelve; el embalaje sigue donde viene); Estadísticas lee `activeExits` y `pendingExits`.
- **Menú** (`PA1/` D18 y D42; ronda 2 D28): Facturación queda con Pendientes (con el contador `total` de C-F08M-01 en `AppMenuBadge`, que se vuelve a leer al cambiar de página y cuando una acción invalida `['billing']`), Facturas y Pagos; Reportes suma «Cobros por servicio» antes de «Facturación por CPI», y «Póliza» suma Facturación. Salen «Dashboard», «Depósitos» y «Depósitos pendientes»; sus rutas siguen redirigiendo a Pendientes.
- **Guardias:** `/billing`, `/billing/invoices` y `/billing/payments` pasan a `PATTERN`; la lista nueva `LIST_DETAIL` (`DEC-088`) deja que Pendientes y Facturas cumplan con `AppListDetail` en lugar de `AppDataTable`; `/billing/reports/service-charges` entra a `OUTSIDE`; salen las dos redirecciones de `OUTSIDE` y de `TITLE_RULE_EXEMPT`, y `F08` de `PENDING_FEATURES`.
- **Borrado** (cada archivo tras `git grep`): los componentes `InvoiceActionsDialog`, `ManualTrmDialog`, `OverrideAmountDialog`, `PaymentDialog`, `PendingDepositsFilters`, `DepositSummaryDialog`, `DepositInvoiceHistoryTable`, `CustomerSelect` y `UpdateRecipientDialog` (sin uso desde la ronda 2: el destinatario se cambia en «Facturar»); los composables de antes (`useInvoiceActions` con `useSendInvoice`, `useAssignInvoiceNumber`, `useRecordPayment`, `useVerifyPayment`, `useBillingOverride`, `useRegisterManualTrm`, `useInvoices`, `useInvoiceDetail`, `usePayments`, `usePendingDeposits`, `useDepositSummary`, `useStoragePeriods`, `useBillingReports`, `useInvoiceRecipientCandidates`, `useUpdateInvoiceRecipient`, `useReissueInvoice`, `useBillingDashboard` y el índice `composables/index.ts`); `billing-service.ts`, `billing-engine.service.ts`, los tipos de antes (`types/index.ts`, `invoice.ts`, `requests.ts`, `storage-period.ts`, `pending-deposit.ts`, `dashboard.ts`, `billing-reports.ts`, `deposit-summary.ts`, `billing-override.ts`; quedan `recipient.ts` y `payment-mode.ts`, que usan otras features); las utilidades `payment-actions`, `payment-invoice-label`, `pending-deposit-status`, `invoice-action-rules-legacy`, `reissued-as-label`, `identification-type` y `vat-math`; de la vista vieja de depósitos, `BILLING_DEPOSIT_TABS`, `productLines` y `useBillingDepositCount`; y las pruebas de lo borrado. El drawer, las tablas de Facturas, `DepositSummaryDrawer`, `PendingDepositExpansion` y las pestañas retiradas ya no estaban (los borró la ronda 2). `AppPageHeader` no se borra. En el backend sale `GET billing/dashboard/overdue` (clientes en mora del tablero), con su consulta y su DTO; `BillingControllerSurfaceTests` impide que vuelva.
- **Hallazgo resuelto con `DEC-005` (`git grep` antes de borrar):** el tablero de inicio del Admin (`/`, `TraceabilityStats`) usa el resumen de facturación (`GET billing/dashboard/summary`). El endpoint se conserva y el inicio lo lee con `useBillingSummary`; sus enlaces pasan a los seis estados: «Cartera pend.» abre Facturas con `?status=Approved,PartiallyPaid,Overdue` (antes `Sent`) y «Borradores» abre Pendientes (Facturas ya no lista borradores).
- **D56 (recálculo solo en Borrador):** el recálculo de `DEC-022` (`StorageBillingService.RecalculateCoreAsync`) no toca una factura facturada (`IssuedInvoiceReason`) y Facturación recibe «Depósito con factura ya facturada»: «El depósito {n.º} cambió ({qué cambió}) y su factura {N.º SIIGO o «sin número fiscal»} ya está facturada: revise si debe anularla y refacturar.». Vale para el camión tardío, CE-7, la corrección de datos principales, la asignación de tipo y la tasa semanal (que ahora también avisa si la factura ya está facturada). `RecalculateAfterCorrectionAsync` devuelve si recalculó, así que `billingRecalculated` dice `false` cuando no tocó la factura. El cambio de cliente con la factura facturada ya respondía 409 (`CustomerChangeBillingRules`).
- **D57 (tipo obligatorio al confirmar):** requisito `MERCHANDISE_TYPE` («tipo de mercancía») en `DepositConfirmationRequirements`, de la etapa Datos principales (indicador y enlace «Ir a Datos principales»), con «Obligatorio para confirmar.» bajo el campo. Las pruebas de integración que confirman depósitos les asignan antes un tipo ficticio sin tarifas propias (`EnsureMerchandiseTypeAsync`), así que cobran con las mismas reglas «Todos». *(enmendado por `DEC-124`, 2026-12-17: el requisito `MERCHANDISE_TYPE` sale de Confirmar y la ayuda dice «Opcional. Si queda vacío, lo asigna Facturación.»)*
- **D59:** (1) la frase «… revise su valor antes de facturar.» solo en Borrador (`InvoiceWarnings.Build` con `isDraft`; el rótulo «Mínimo aplicado» de la fila sigue); (2) los avisos y el diálogo de anular usan el título de `PA1/` D33 («Factura sin número fiscal anulada.», «La factura sin número fiscal · …»), también el de facturar; (3) el Excel de Almacenamiento escribe período y fecha límite en `dd/MM/yyyy`.
- **Defectos de la integración, corregidos en la fase** (`flujo-de-trabajo-agentes.md` §3): (1) «Cobros por servicio» dejaba en «Contado (pagado)», sin método, un cobro de contado al que se le anuló su único pago (ronda 2, D47): ahora cuenta en «Por cobrar», y el total por método cuadra con el del bloque (prueba nueva en `ServiceChargesReportTests`); (2) el PDF de cobros ponía el N.º casi al final: va primero, como en pantalla y en el Excel (ronda 2, D18); (3) un error de lint que ya existía en `AppMenuItem.vue` (import sin uso).
- **Cambios al hub** (D58, aprobados): los cuatro de §10 de este plan, `PA1/` §10 (2) y §10 (3) de la ronda 2 (la fila de F08 de `PI/` §4 cita las excepciones de `DEC-088` y D18 de la ronda 2).
- **Migración:** ninguna; `has-pending-model-changes` limpio.
- **Compuertas** (suite completa; «antes» = el cierre de I-08 (1) sobre BE `c3b1a8e` y FE `199eae6`, los mismos commits de partida): `dotnet build Wms.sln` 0 errores; `Wms.Tests` 3265 → 3273 en verde; `Wms.IntegrationTests` 1119 → 1120 en verde; `yarn build` código 0; `yarn test` 207 → 200 archivos y 1259 → 1230 pruebas en verde (bajan por las pruebas de lo borrado; entran `invoice-export.spec.ts` y `AppMenuBadge.spec.ts`); lint de los archivos versionados 81 → 71 errores (169 → 168 avisos), ninguno en archivos tocados.
- **Casos QA en el navegador** (backend local de la rama y `yarn dev` en 3000, usuarios de prueba de Facturación y de Comercio Exterior; datos de la base local): QA2-F08-052 a 058, QA2-F08M-015 (menú) y QA2-F08R-071 a 073 en PASA; el detalle de cada uno en `D/qa/casos-qa2-f08-operacion-facturas-2026-12-01.md`. QA2-F08-041 a 051 y los de las rondas siguen en PASA (la suite de integración en verde). Límites de la base local: sin depósitos con 30 días ni salidas cargadas, los dos reportes de abandono se vieron sin filas (columnas en pantalla, campos contra el DTO); Estadísticas está oculta desde el 2026-10-06 y se verificó por API; la mitad «Borrador se recalcula» de 071 va por las pruebas de integración (las facturas por facturar de la base local están en $ 0). Datos que la QA dejó: 2026BA00003 con tipo «Frutas secas» (su factura FE-I08-002 no cambió) y una anulada más en 2026INSP00001, refacturada en Borrador. Capturas fuera de git, en la carpeta de notas de la sesión (`i08-2-capturas/`).
- **Lista de `PI/` §3** en las pantallas de la fase (Cobros por servicio, Facturación por CPI, Facturación anual, el menú, Póliza, los cinco reportes de R-SAL y Datos principales de CE), con datos reales, claro y oscuro: 1 cumple (sin tarjeta de título; filtros y acciones en la tarjeta de filtros de las páginas que no son listados, `PST/`); 2 no aplica (reportes con su tarjeta de filtros); 3 y 4 cumplen; 5 cumple (placas en `VehiclePlateTag`); 6 cumple; 7 a 10 cumplen; 11 no aplica; 12 y 13 cumplen (bloques con fila de total, franja del depósito); 14 a 21 no aplican (sin formularios nuevos, salvo la ayuda de D57, que cumple 15 y 17); 22 cumple (menú de un nivel con su contador, números es-CO, PDF con el encabezado y el pie del cliente); 23 cumple (el patrón de los reportes de FE-3 y de `DEC-088`); 24 cumple (guardias en verde). Sin excepciones nuevas: las de `DEC-088` y D18 de la ronda 2.
- **Para el usuario:** (a) el mensaje de D56 repite el número del depósito cuando lo que cambió lo nombra («… cambió (corrección de tipo de mercancía del depósito 2026BA00003) …»); (b) en «Depósitos por facturar», la tabla de períodos de un borrador no fiscal dice «Pendiente de número» (el título del panel y los avisos ya dicen «sin número fiscal»); (c) el menú de Bodega, CE y Báscula no cambia; (d) `fase-2` pasa a `develop` solo con su QA (`DEC-081`).

---

## 14. Revisión tras la ejecución de F07 (2026-11-29)

Pedido del usuario: «La fase F07 de tarifas y acuerdos se terminó de implementar, revisa los cambios e implementaciones y actualiza el plan». Solo se revisó y se actualizó este plan y sus prompts; no se tocó código.

### 14.1 Qué se revisó

- **F07 integrada** (I-07, 2026-11-28; BE `c66f417`, FE `1c375a5`) y **sus ajustes para la carga inicial** (`P07A/`, 2026-11-29; BE `582bb7f`, FE `9fc7f04`; `DEC-084`), con las notas que F07 dejó para F08 en `P07/` §8.1 y los cambios que `P07A/` §10.1 ya le hizo a este plan (el menú con «Depósitos» y la base de la rama).
- **Nombres y firmas** que este plan toma de F07, contra el código de `fase-2`.
- **Cada línea citada** (unas 90), comparando el texto de la base vieja (`1e41b42`, `efa65ff`) con el `fase-2` de hoy.
- **Los archivos que F08 toca**, por si F07 los cambió: `Invoice.cs`, `BillingController.cs`, los manejadores de pagos, `OverdueSweep`, los reportes, Póliza, el menú, las guardias y los componentes de `F/features/billing/`.

### 14.2 Lo que coincide con lo que el plan suponía

- `StakeholderWithholding`, `WithholdingType` (`Retefuente`, `ReteIca`, `ReteIva`), `StorageWithholdings.Calculate`, `Invoice.DepositCustomerId`, `BillToResolver`, `Service.VatPercent` y la tabla `stakeholder_withholdings`: sin cambios de nombre (lo confirma la nota de BE-1 de F07).
- Los días de pago y la mora ya son del cliente del depósito en la aprobación, en `OverdueSweep` y en `RefreshFinancialStatusAsync` (`P07/` D18).
- Los esquemas `withholdingSchema`, `withholdingTypeSchema`, `invoiceRecipientCandidateSchema` e `invoiceDepositCustomerFieldsSchema` están en `fase-2` con la forma que §2.3 importa.
- F07 no tocó Pendientes, Pagos, los reportes de Facturación ni Póliza: C-F08-14, C-F08-17 y C-F08-18 a C-F08-24 parten del mismo código.

### 14.3 Lo que cambió en este plan

| Hallazgo en `fase-2` | Cambio |
| --- | --- |
| C-F07-06 responde 204 sin cuerpo | D52: «Cambiar destinatario» vuelve a leer el detalle; §2.0, §13.1 y QA2-F08-051 |
| Al pagar, el manejador refresca el estado financiero del destinatario y no el del cliente del depósito (`RecordPaymentHandler.cs:66-70`) | D53: C-F08-12 y C-F08-13 refrescan al cliente del depósito; caso nuevo QA2-F08-018 y su prueba |
| El tercero documental es el importador o el exportador (`DEC-084`; `DepositDocumentaryParty`) | D54: marca «Facturar a» del selector; `documentaryPartyRole` en el reporte por CPI (C-F08-20, D34, D49); QA2-F08-036 |
| La tarifa es por tipo de mercancía y el cobro resuelve una regla por depósito (`DEC-084`) | D55: el detalle muestra el tipo de cada depósito (`merchandiseTypeName` en C-F08-06); QA2-F08-026 y 044. Las líneas de «Facturar» (D3) quedan cortas |
| `AppCrudDialog` ya tiene `subtitle` y `wide`; `WithholdingsTable`, las consultas en `composables/` y `ListSorting`/`ListFilters` ya existen; el enum `WithholdingBase` también | D56: F08 los reúsa; §3.2 pone las consultas en `composables/*.queries.ts`; §4 usa `WithholdingBase` |
| F07 borró `BillingConfigForm.vue`; `CustomerSelect.vue` solo lo usan `PendingDepositsFilters.vue` y `UpdateRecipientDialog.vue` | §13.2: I-08 (2) borra `CustomerSelect.vue` (D43) |
| `PENDING_FEATURES` quedó en `F03`, `F08` y `F09`; `/billing/deposits` y `/billing/configurations` ya están en `PATTERN` | §13.2, con sus líneas |
| `Invoice.cs` se movió 23 líneas y `BillingController.cs` entre 2 y 117; `StakeholderController.cs`, `InvoiceDto.cs`, `OverdueSweep.cs`, `StorageBillingNotifier.cs`, el menú y la guardia, unas pocas | Todas las citas, al día sobre `582bb7f` y `9fc7f04` |
| La entrega de F07 ya no está «por confirmar» | Encabezado, «Cómo leer», §0.3, §2.0, §2.3, R1 y los tres prompts |

### 14.4 Lo que no cambia, y por qué

- **Pendientes frente a «Depósitos».** La vista nueva de F07 (`/billing/deposits`) asigna cliente y tipo; Pendientes (D9, D45) sigue igual: un depósito sin cliente no genera factura (AF-75) y no aparece allí (`P07A/` D6).
- **El ciclo por omisión de 15 días** (`P07A/` D48) cambia el largo de los períodos de un cliente sin configuración, no las reglas de F08; los días de pago por omisión siguen en 30.
- **Las reglas de dinero** (§2.5) y sus valores M1 a M12: F07 no cambió el cálculo del IVA de una línea ni el redondeo.
- **Los avisos** (§1.9): F07 y sus ajustes no agregaron ninguno que F08 toque.
- **La migración** (§4): mismo nombre y contenido; va después de `CustomerImporterLinks`.

---

## 15. Segunda revisión, con F07 cerrada (2026-11-30)

Pedido del usuario: «Listo F07, revisa y ajusta el plan si es necesario». Desde la revisión de §14 entraron a `fase-2` el rediseño «Clientes y acuerdos» (`P07R/`, `DEC-085`; BE `6ba4b52`, FE `c3c79e9`) y los modelos de tarifa con la plantilla compacta (`DEC-086`; BE `9c52348`, FE `e4acd2f`), y el usuario aprobó la QA de F07 en local. No se tocó código.

### 15.1 Qué se revisó

- `DEC-085` y `DEC-086`, las decisiones de `P07R/` (D7, D11 a D27) y lo que esos dos planes ya le habían anotado a este (una nota en D14 y en C-F08-07, y dos frases en el encabezado y en §0.3).
- El código de `fase-2` entre `582bb7f` y `9c52348` (BE) y entre `9fc7f04` y `e4acd2f` (FE), en los archivos que F08 toca o reúsa.
- Cada línea citada, otra vez, contra la base de hoy.
- `contexto/patrones-de-interfaz.md` y `contexto/convenciones-tecnicas.md`: sin cambios desde §14.

### 15.2 Lo que cambió en este plan

| Hallazgo | Cambio |
| --- | --- |
| **Las retenciones son del cliente, una sola vez, y se aplican a quien pague** (`DEC-085`; reemplaza D52 de `P07/`). El «Facturar a» ya no tiene retenciones propias | D14 y D4 reescritas: «Facturar» precarga las del cliente del depósito y cambiar el destinatario no las cambia. C-F08-07 pierde `customerId` y su 404, y suma `withholdingsCustomerName` para el título del bloque (D40). M1, QA2-F08-001, 016 y 042 hablan del cliente del depósito. Las reglas R3 y R4 y los valores M1 a M12 no cambian: mismos porcentajes y bases |
| El tablero de Facturación enlaza Facturas con `?status=` (`F/pages/billing/index.vue:22-50`) y la página de hoy lo lee; el plan no lo decía y el rediseño lo habría perdido | D57: `/billing/invoices` lee `tab`, `status` e `id`; D38, §13.1 y QA2-F08-057 |
| `AppCrudDialog` suma `large` (el modal de la tarifa); `WithholdingsTable` suma `framed` | D56: «Facturar» sigue con `wide`; el editor de retenciones puede pintar solo la tabla |
| Se retiraron `/billing/configurations` (lista y página), `/rates/agreements/[customerId]`, `/admin/forklift-rates`, `GET billing/configurations` y `GET rates/agreements`; el menú «Tarifas y acuerdos» quedó con «Clientes y acuerdos», «Modelos de tarifa» y «Tarifas de servicios» | Nada en F08 dependía de ellos. El menú de Facturación y de Reportes sigue como en §13.2 (`F/components/layout/menu-model.ts:118-162`) |
| `BillingController.cs` perdió el endpoint de la lista de configuraciones y se movió entre 1 y 21 líneas; `BillingService.cs`, `billing-configuration.ts`, `AppCrudDialog.vue` y la guardia `list-pattern-routes.ts`, unas pocas | Citas al día sobre `9c52348` y `e4acd2f` |
| La última migración es `TariffModels` | §4 y §0.3 |
| Base, «Cómo leer», §0.3 y los prompts decían `582bb7f` y `9fc7f04` | Al día; las frases que agregaron los otros dos planes quedaron integradas |

### 15.3 Lo que no cambia, y por qué

- **Los modelos de tarifa** (`DEC-086`): el cobro lee la tarifa del acuerdo como antes; un modelo solo copia valores a la tarifa. Ninguna decisión, endpoint ni regla de F08 cambia.
- **El reajuste anual y «Aplicar tarifa a varios»:** crean tarifas programadas o nuevas; las facturas ya emitidas no se tocan y las que están en Borrador se recalculan con el mecanismo de siempre (`DEC-022`).
- **Pagos, Pendientes, los reportes y Póliza:** F07 no los tocó en ninguna de sus rondas.
- **Las pestañas de Facturas y de Pendientes** (D7, D45): el usuario quitó las pestañas de estado de la lista «Clientes y acuerdos» en su revisión, pero las de F08 son del análisis (el servicio, P-FAC-01) o de una decisión aprobada de este plan (los motivos, D45). Si al revisar la maquetación (§8.7) prefiere los motivos como filtro de columna, va en el plan de ajustes.
