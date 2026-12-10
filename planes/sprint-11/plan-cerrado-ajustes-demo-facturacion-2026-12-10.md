# Plan cerrado — Ajustes de la demo a Facturación (agrupación flexible, papelería, bloqueo de salidas y «Clientes y acuerdos»)

> **Fecha:** 10 de diciembre de 2026. **Estado:** Aprobado el 2026-12-10 («Trabaja como el orquestador y lanza las fases con el orden recomendado en una nueva sesión con Opus 5.5 Alto»): cada fase corre en su propia sesión (Opus 5.5, esfuerzo alto), lanzada por la sesión orquestadora, que registra aquí el cierre de cada fase. Notas de cierre de las fases: `code_workspace/.orquestacion/ajustes-demo-facturacion/` (fuera de git).
> **Origen:** hallazgos 1 a 11 de la demo a Facturación (`D/planes/sprint-11/qa-manual/hallazgos-facturacion.md`; el archivo numera dos veces el 9: aquí son 9 y 9 bis), revisados contra el código de `develop`.
>
> **Respuestas del usuario (2026-12-10), en tres rondas:**
> - P1: «Facturar en grupo» admite también crédito; contado y crédito **no se mezclan**.
> - P2: agrupar con el almacenamiento, pero **desde Pendientes, al facturar**. Después: «lo mejor es dejar flexible el agrupamiento para que soporte la mayor cantidad de escenarios»; en Facturas, **una fila por N.º SIIGO**, porque los pagos se registran a esa factura. Forma elegida: «Juntar todo en una sola factura».
> - P3 → reemplazada: «las retenciones se aplican a toda la factura, no solo almacenamiento… que el operario pueda agregar las retenciones a otros servicios, de forma opcional como hoy en almacenamiento».
> - P4: los depósitos migrados no pagan papelería en la v2 («ya la pagaron en el legacy»).
> - P5: el bloqueo por mora **solo impide confirmar salidas**; «no se debe bloquear el cobro». Se bloquea por dos razones: el saldo por cobrar supera el límite de crédito, o tiene facturas vencidas hace más de un mes (30 días; confirmado).
> - P6: el «Facturar a (general)» sobra: por omisión es el mismo cliente, y las excepciones van en cada importador o exportador.
> - P7: el reajuste a varios es solo para tarifas de clientes; las tarifas base y los modelos van aparte, en su módulo.
> - P8, P9 y P10: aprobadas las recomendaciones (altas rápidas con el permiso de Bodega para crear productos; SemVer `1.0.0-rc.N`; mejoras M1 a M3).
> - Contado ya pagado: deja de exigir el mismo día; el día queda como filtro.
> - Consolidada: se retira («Sí, confirmo»).
>
> **Base:** BE `develop` `f1b9f98e`; FE `develop` `2c007c1`; docs `main` `7b72b41`. Los dos repos de código están limpios en `develop`.
> **Rama:** `ac/ajustes-demo-facturacion`, desde `develop`, en BE y en FE.
> **Migración:** una, en BE-1: `FlexibleGroupsAndExitBlock` (`invoice_groups.service` opcional y el parámetro `EXIT_BLOCK_OVERDUE_DAYS` de la semilla).
> **Rutas:** `B/` = `Backend/wms-api/`, `F/` = `Frontend/wms/`, `D/` = `docs/`.
> **Cambia:**
> - `DEC-103` D16 a D18: «Facturar en grupo» deja de exigir el mismo servicio y el mismo día, y solo admite las de contado Pagadas.
> - El alcance de las retenciones de F08: solo almacenamiento → toda factura a crédito.
> - `DEC-084` y AF-123: sale el «Facturar a» general.
> - D39 del plan de ajustes de la carga inicial: los depósitos de inspección van al cliente.
> - BR-06-004 (D17): la papelería solo en el primer período.
> - La preferencia «Consolidada» de F07: se retira.
> - El bloqueo por mora: deja los cobros y solo frena las salidas, con una regla nueva.

## 1. Estado actual (con su fuente)

| # | Hallazgo | Hoy | Fuente |
| --- | --- | --- | --- |
| 1 | Agrupar facturas | «Facturar en grupo» une solo cobros de contado pagados sin N.º SIIGO, del mismo servicio y del mismo día; cada cobro sigue siendo una factura que comparte el número. El almacenamiento y el crédito no entran. La factura no guarda el depósito: el vínculo es el ciclo de báscula (por factura entera), la línea de la guía, el uso de montacargas o el período | `B/Wms.Application/Billing/Common/Services/InvoiceGroupRules.cs:58-89`; `B/Wms.Domain/Entities/Billing/InvoiceGroup.cs:20,46-47`; `B/Wms.Domain/Entities/Billing/Invoice.cs:798-836` |
| 1 | Pagos y listas | Un pago, un saldo y un vencimiento son de una sola factura; no hay reparto entre facturas. La pestaña de Facturas sale de las líneas, con una sola pestaña por factura | `B/Wms.Application/Billing/Common/Services/ManualInvoicePayment.cs:38-97`; `B/Wms.Application/Billing/Common/Services/InvoiceTabs.cs:24-42` |
| 1 | Precedente de mover líneas | Una guía que pasa a crédito con cliente consolidado clona su línea en la consolidada y repunta `DispatchGuide.InvoiceItemId`. El montacargas no tiene método para repuntar su línea | `B/Wms.Application/ForeignTrade/Commands/ChangeDispatchGuidePaymentMode/ChangeDispatchGuidePaymentModeCommandHandler.cs:124-135,165-224`; `B/Wms.Domain/Entities/Warehouse/ForkliftUse.cs:26,153-166` |
| 1 | Retenciones | Solo en almacenamiento (`OnlyStorage`), sobre toda la factura | `B/Wms.Domain/Billing/InvoiceWithholdingRules.cs:33-34`; `B/Wms.Domain/Entities/Billing/Invoice.cs:491-513` |
| 1 | Reportes | Cobros por servicio y Facturación por depósito suman el `Total` de la factura entera; la consolidada con una guía ya sale con el total completo bajo Guía | `B/Wms.Application/Reports/Queries/GetServiceCharges/GetServiceChargesQuery.cs:154-223`; `GetDepositBillingHandler.cs:139-212` |
| 2 | Papelería | Se cobra en **cada** período (apertura, renovación y recálculo): el paso 7 no mira si es el primero | `B/Wms.Application/Billing/Common/Services/StorageBillingService.cs:346-407`; `B/Wms.IntegrationTests/Billing/StorageLinkedServiceFallbackTests.cs:167-198` |
| 3 | Campos del cliente | **Días de pago:** se usa (vencimiento al «Facturar»). **Límite de crédito:** bloquea si la deuda **vencida** lo supera. **Preferencia:** solo la consolidada del almacenamiento. Ninguno tiene ayuda. La carga inicial dejó los días de pago en 0 | `B/Wms.Application/Billing/Commands/IssueInvoice/IssueInvoiceHandler.cs:78-81`; `B/Wms.Application/Billing/Jobs/ClientFinancialStatusRules.cs:15-24`; `F/app/features/rates/components/BillingConfigurationFields.vue:71-112` |
| P5 | Bloqueo por mora | Bloqueado = límite y deuda vencida mayor que el límite. Impide confirmar salidas (por cada dueño) y **todo cobro** a su nombre: báscula (contado y crédito), fin de montacargas, destinatario de la guía y guía a crédito. Aparte existe «Bloquear salidas», manual | `B/Wms.Application/Billing/Common/Services/BillingService.cs:95-109`; `B/Wms.Application/Exits/Common/ExitGuideIssuer.cs:49-50,110-112`; los nueve llamados en §4 |
| 4 | Alta del cliente | Dos pasos (Cliente y Facturación); los importadores y las retenciones se cargan después, en el drawer, con guardado inmediato | `F/app/features/rates/components/AddCustomerDialog.vue:88-207`; `F/app/features/rates/components/CustomerBillingDrawer.vue:173-207` |
| 5 | «Facturar a (general)» | `BillToStakeholderId`; destinatario de la factura de almacenamiento: excepción del importador → general → cliente. La carga inicial trajo 59 generales | `B/Wms.Domain/Entities/Billing/StakeholderBillingConfiguration.cs:15-19`; `B/Wms.Application/Billing/Common/Services/BillToResolver.cs:13-22` |
| 6 | Importadores del cliente | Modal sin alta rápida; las retenciones ya son una tabla editable | `F/app/features/rates/components/CustomerImportersTable.vue:211-247`; `F/app/features/rates/components/WithholdingsTable.vue` |
| 7 | Reajuste anual | Solo por cliente; los modelos copian sus valores y el reajuste suelta el vínculo | `B/Wms.Application/Agreements/Common/TariffAdjustment.cs`; `F/app/features/rates/components/TariffAdjustmentDialog.vue` |
| 8 | Agregar tarifa | «Tipo de mercancía» es un `Select` sin «+»; el modal de alta existe y Facturación tiene permiso. «Guardar como modelo» va en la franja de Papelería e IVA, bajo la fórmula | `F/app/features/rates/components/TariffFormBody.vue:285-298,390-441`; `F/app/features/administration/components/MerchandiseTypeDialog.vue` |
| 9 | Altas rápidas | En Tarifas faltan tres (importador, «Facturar a» de la excepción, tipo de mercancía); en la operación, unas once | Barrido del 2026-12-10 (§2, D28) |
| 9 bis | Pasos de los modales | Franja propia copiada en dos modales, en el cuerpo, y «Paso n de N» repetido en el subtítulo; «Agregar cliente» salta de 30 a 46 rem | `F/app/features/rates/components/AddCustomerDialog.vue:151,157-170`; `F/app/features/rates/components/BulkTariffDialog.vue:92-98,315-331` |
| 10 | Versión | Texto fijo «V.RC.1.1.1»; sin `version` en `package.json` ni en los csproj; ninguna etiqueta de git | `F/app/components/layout/AppFooter.vue:5`; `B/scripts/deploy-staging.sh:133-171` |

## 2. Decisiones

### Hallazgo 1 — Agrupación a crédito: una sola factura

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D1 | «Facturar» de **cualquier** borrador a crédito de Pendientes (período de almacenamiento, báscula, guía o montacargas) lleva la sección **«Incluir otros cobros del cliente»**. Las facturas marcadas se unen a la que se está facturando: sus líneas pasan a ella y queda **una sola factura**, con un N.º SIIGO, una fecha, un vencimiento, sus retenciones y sus pagos. En Facturas es **una fila**; los pagos se registran a ella | P2; «Juntar todo en una sola factura» |
| D2 | **Candidatas:** borradores a crédito sin N.º SIIGO, no anulados, de báscula, guía y montacargas, y los períodos de almacenamiento pendientes de otros depósitos, **del mismo cliente** que la factura que se factura. El cliente de un borrador es el del depósito (almacenamiento) o el del documento del cobro (`ServiceRecord`, como el filtro «Cliente» de Pendientes); en una guía, cualquiera de los dueños de sus depósitos; sin documento (solo báscula), su destinatario registrado. Cada candidata dice servicio, referencia, fecha, depósitos y total, y lleva la marca «De este depósito» cuando su operación es del depósito de la factura. Filtros por servicio, depósito y fecha; «Seleccionar todos». Nada viene marcado. Sin regla de día ni de período | P2 (flexible) |
| D3 | Contado y crédito no se mezclan: las de contado (pagadas o no) no son candidatas | P1 |
| D4 | Al facturar con candidatas, en una sola transacción y en este orden: (a) cada línea de la candidata se clona en la factura destino (`InvoiceItem.CloneFor`), con sus ajustes de valor (`BillingAmountOverride`), y se repuntan sus vínculos: `StorageBillingPeriod.LinkInvoice`, `DispatchGuide.AssignInvoiceItem`, `WeighbridgeCycle.ReassignInvoice`, `WarehouseStorageEntry.WeighbridgeInvoiceId` y `ForkliftUse` (método nuevo `ReassignInvoiceItem`); (b) el borrador que queda vacío **se elimina**: nunca tuvo número, pagos ni aprobación, y así no aparece como «anulada sin refacturar» en Pendientes ni en Archivadas; (c) corre `Invoice.Issue`, como hoy. Si una llave foránea impide eliminar el borrador, la fase se detiene y lo reporta; no lo anula en su lugar | D1 |
| D5 | La factura unida conserva el cliente del depósito, el período y `IsConsolidated` de la destino. El destinatario es el que se elige en «Facturar» (en almacenamiento, un tercero registrado, como hoy). El vencimiento usa los días de pago de `DepositCustomerId ?? CustomerId`, como hoy. Una factura unida ya facturada no se deshace: se corrige anulando y refacturando, con los flujos de hoy | D1 |
| D6 | Refacturar (`ReissueInvoiceCommandHandler.cs:61-96`) repunta también `ForkliftUse`. Hoy no lo hace, y la unida puede llevar montacargas | D4 |
| D7 | **Facturas:** una factura sale en la pestaña de cada servicio del que tenga una línea (Almacenamiento: alguna línea con período). Con líneas de más de un servicio, la fila lleva el icono «Varios servicios», y la fila expandida y la página de la factura pintan los bloques de todos sus servicios. Los contadores de cada pestaña la cuentan donde sale | P2 |
| D8 | **Reportes por línea:** Cobros por servicio suma solo las líneas del servicio, no el `Total` de la factura; Facturación por depósito suma las líneas ligadas al depósito; Facturación anual reparte la factura mixta por línea entre sus categorías, con el mismo número. Corrige también la consolidada con guía | D1 |

### Hallazgo 1 — Contado ya pagado

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D9 | «Facturar en grupo» (`DEC-103`) admite cobros de servicios distintos y de días distintos. El diálogo lista los cobros de contado **Pagados** sin N.º SIIGO de todos los servicios, con filtros por día, servicio y destinatario; abre sin filtro de día. Salen las de contado en Pago parcial: con una fila por N.º no hay dónde repartir un pago. `InvoiceGroup.Service` pasa a opcional (migración de BE-1) y un grupo mixto se rotula «Varios». `ChargeDate` queda con el día del primer cobro. Se quitan las reglas «mismo servicio» y «mismo día» de `InvoiceGroupRules.cs:84-87` | Usuario («Deja exigir que sean del mismo día pero dejarlo como filtro»); P1 |
| D10 | **Una fila por N.º SIIGO** también para el grupo de contado: en Facturas y Archivadas, el grupo sale como una fila en cada pestaña de sus servicios (la primera factura del grupo de ese servicio), con el total del grupo; la fila expandida lista sus cobros. En Facturación anual, el estado del renglón del grupo sale de sus facturas y deja de ser `Paid` fijo (`GetBillingAnnualHandler.cs:123`) | P2 |

### Hallazgo 1 — Retenciones

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D11 | Toda factura **a crédito** puede llevar retenciones al «Facturar»: almacenamiento, otros servicios y la unida. Son opcionales, como hoy en almacenamiento: vienen cargadas con las del cliente (el del depósito o, sin depósito, el destinatario si tiene el rol Cliente) y el operario las quita o agrega. Base: toda la factura (subtotal e IVA, como hoy). La de contado no lleva retenciones. Sale `OnlyStorage` de `InvoiceWithholdingRules` | Usuario (reemplaza P3) |

### Consolidada

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D12 | Se retira la preferencia «Consolidada» (`InvoicingPreference`). Todo período abre la factura propia de su depósito, y una guía que pasa a crédito queda en su propio borrador. Las consolidadas que ya existen en Borrador siguen así hasta facturarse; no se crean nuevas. El campo sale de las pantallas y de la plantilla generada; la importación lo ignora si viene. La columna de la base se queda (sin migración). Unir períodos de varios depósitos se hace con D1 y D2 | Usuario («Sí, confirmo») |

### Hallazgo 2 — Papelería

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D13 | Los servicios complementarios del almacenamiento (`LinkedServiceId`; hoy, la papelería) se cobran solo en el **primer período** del depósito: el que no tiene ningún `StorageBillingPeriod` anterior del mismo depósito. Regla pura nueva (`StoragePaperworkRule`, probada en `Wms.Tests`). Se aplica al abrir el período (`OpenPeriodWithInvoiceAsync`) y al recalcular (`RecalculateCoreAsync`); en las renovaciones se omite el paso 7 completo, sin cargos ni avisos de respaldo. Refacturar el primer período la conserva (se clona) | Hallazgo 2 |
| D14 | Los depósitos migrados (`WarehouseStorage.IsMigrated`) no cobran papelería en ningún período | P4 |
| D15 | Los borradores de renovación que ya traen la línea la pierden en su próximo recálculo; los facturados no cambian (D56 de F08) | D13 |

### P5 — Bloqueo de salidas

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D16 | El bloqueo por mora **solo impide confirmar una salida** (`ExitGuideIssuer.PrepareAsync`, por cada dueño). Ningún cobro se bloquea: se quita `ValidateFinancialStatusAsync` de báscula (entrada, salida y solo pesaje, contado y crédito), del fin de montacargas, del destinatario de la guía y del paso de una guía a crédito | P5 |
| D17 | Un cliente queda bloqueado si se cumple cualquiera de estas condiciones: (a) tiene límite de crédito y su **saldo por cobrar** lo supera (facturas Aprobadas, en Pago parcial o Vencidas, después de retenciones y pagos); (b) tiene una factura vencida hace más de **N días** desde su vencimiento, con N en el parámetro nuevo `EXIT_BLOCK_OVERDUE_DAYS` (30; Configuración › Parámetros; va en la semilla, de ahí la migración). Sin límite, (a) no aplica. Regla pura `ClientCreditBlockRules`, que devuelve el motivo | P5 |
| D18 | Confirmar la salida evalúa la regla en el momento, sin esperar el job. El job y los pagos siguen actualizando `FinancialStatus` con la misma regla (Bloqueado, Mora o Activo) para las alertas. El 400 dice el motivo: «El cliente {nombre} tiene la salida bloqueada: su saldo por cobrar ($ …) supera su límite de crédito ($ …).» o «…: tiene facturas vencidas hace más de 30 días (la más antigua, N.º …, venció el dd/mm/aaaa).» | P5 |
| D19 | Comercio Exterior ve el bloqueo y su motivo en el detalle del depósito (la alerta de hoy, con el motivo) y en «Nueva salida», como aviso al elegir un depósito de un cliente bloqueado (no impide crear la salida). Bodega recibe el 400 al confirmar. «Bloquear salidas», el manual, no cambia | P5 |

### Hallazgo 3 — Campos del cliente

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D20 | Se conservan los dos campos, con rótulo y ⓘ (`AppInfoIcon`): **«Plazo de pago (días)»**: «Días que tiene el cliente para pagar una factura a crédito. Con ellos se calcula el vencimiento al facturar.»; **«Límite de crédito»**: «Si el saldo por cobrar del cliente supera este valor, no se pueden confirmar salidas de su mercancía. Vacío: sin límite. Las facturas vencidas hace más de {N} días también bloquean las salidas.» «Preferencia de factura» sale (D12). El plazo por omisión del alta sigue en 30 (`F/app/features/rates/utils/billing-configuration.ts:84`) | Hallazgo 3; P5 |

### Hallazgos 4, 5 y 6 — Alta del cliente, «Facturar a» e importadores

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D21 | «Agregar cliente» pasa a tres pasos: Cliente, Facturación e **«Importadores y retenciones»** (opcional). El paso 3 tiene dos bloques: la tabla de importadores y exportadores (D24, en modo local) y la de retenciones (`WithholdingsTable` sin `save`). Pie del paso 2: «Atrás» y «Siguiente». Pie del paso 3: «Atrás», «Omitir y crear» y «Crear cliente». Crear usa un endpoint nuevo y atómico (C-ADF-08) que guarda en una transacción la configuración, los importadores con su «Facturar a» y las retenciones | Hallazgo 4 |
| D22 | Sale el **«Facturar a (general)»** de la pantalla: del alta, del modal «Ciclo y pago», del drawer, y de la columna, el filtro y la exportación de la lista. El destinatario de la factura de almacenamiento es el «Facturar a» del importador o exportador del depósito y, si no lo tiene, el cliente. El placeholder «El general» pasa a «El cliente». Los depósitos de inspección van al cliente (se cambia en «Facturar» con «Cambiar destinatario»). El `PUT` de la configuración deja de aceptar `billToStakeholderId` y no toca el valor guardado. `BillToResolver` no cambia: el general queda sin uso cuando se vacía (D23) | P6 |
| D23 | **Conversión de los generales existentes:** un endpoint de Admin con vista previa (C-ADF-10). Por cada cliente con un general distinto de él, crea la excepción «Facturar a» en cada importador o exportador suyo que no la tenga y deja el general vacío. Se corre en local en la fase I; en staging, con el próximo despliegue y la aprobación del usuario. **Plantilla:** la columna «NIT del Facturar a» de «Clientes» sale de la plantilla generada; si llega en una plantilla vieja, la importación la convierte con la misma regla, sobre la hoja «Importadores» de ese cliente | P6; recomendación aceptada sin objeción |
| D24 | «Importadores y exportadores» del drawer pasa de modal a **tabla editable** (PI-27, copia de `WithholdingsTable`). La fila lleva «Importador o exportador» y «Facturar a» (opcional; vacío = el cliente), con disquete y ✕; ✎ cambia el «Facturar a» y 🗑 quita, con confirmación. Los dos selectores llevan «+» (PI-22): el del importador abre `StakeholderQuickDialog` con la prop nueva `allowedRoles` (Importador o Exportador, a elegir; abre en Importador); el de «Facturar a» crea con el rol Cliente, como el general de hoy. El mismo componente, en modo local (`v-model`, sin guardar al momento), es el bloque del paso 3 | Hallazgo 6 |

### Hallazgos 7 y 8 — Reajuste y tarifa

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D25 | Botón **«Reajuste anual»** en la barra de «Clientes y acuerdos», con un modal por pasos (D29): 1) clientes (selector de `BulkTariffCustomerPicker`, con filtro por modelo de tarifa y «todos»); 2) porcentaje, «Rige desde» y redondeo, con la vista previa por cliente y servicio, editable; 3) confirmar «Programar {n} tarifas». El backend reutiliza `TariffAdjustment` con `customerIds[]` (hasta 200), todo o nada. El reajuste por cliente de la fila sigue. Solo tarifas de clientes | Hallazgo 7; P7 |
| D26 | «Tipo de mercancía» de `TariffFormBody`: se queda el `Select` con «Todos» y gana un botón «+» al lado, que abre `MerchandiseTypeDialog` y deja elegido el tipo creado. Rige en «Agregar tarifa», en «Aplicar tarifa a varios» y en la tarifa base, que comparten el componente | Hallazgo 8 |
| D27 | «Guardar como modelo» sale de la franja de Papelería e IVA y pasa a un bloque propio al final, **«Modelo de tarifa»**, con su título. El interruptor y «Nombre del modelo» van en una fila alineada, y el nombre se habilita con el interruptor. El modo modelo no cambia | Hallazgo 8 |

### Hallazgos 9, 9 bis, 10 y 11

| N.º | Decisión | Fuente |
| --- | --- | --- |
| D28 | **Altas rápidas que se agregan (P8):** embalaje, con un `PackagingQuickDialog` nuevo (sale del alta en línea de `F/app/pages/admin/products/index.vue:157-172`), en `RegistrationGoodsLines`, `EntryEditForm`, `DepositProductDialog`, `DirectReceptionGoodsSection`, `ProductQuickDialog` y `WeighbridgeProductDialog`; importador en `PackingListImportDialog` (rol Importador); emisor de la orden de salida en `ExitCustomerOrderSection` (`allowedRoles` Agencia de aduanas o Importador); ubicación en `ProductPlacementsDialog` (`LocationQuickDialog`); producto en `DirectReceptionGoodsSection` (`WeighbridgeProductDialog`), donde `POST weighbridge/products` pasa de `ScaleAccess` a la política nueva `ProductQuickCreateAccess` (Admin, Báscula y Bodega), así que **Bodega gana crear productos**. Además, las tres de Tarifas: D24 y D26. Quedan fuera cuadrilla, ciudad, motivos de ingreso, servicio, unidad de carga, modalidad y la transportadora dentro del modal de vehículo | P8 |
| D29 | **Pasos en el encabezado:** componente `AppDialogSteps` (`F/app/components/app/`), una franja compacta con el estilo de `WeighbridgeProcessHeader.vue:223-238` (marcadores de 1,625 rem, texto de 0,8125 rem, línea corta; el activo en primario, el hecho en verde). Va en el encabezado del modal, a la derecha del título, por un slot nuevo `headerEnd` de `AppCrudDialog`. Salen «Paso n de N» del subtítulo y la franja del cuerpo. Lo usan «Agregar cliente» (ancho fijo `wide` en los tres pasos), «Aplicar tarifa a varios» y «Reajuste anual» (D25). Se actualiza PI-32 en `D/contexto/patrones-de-interfaz.md` | Hallazgo 9 bis |
| D30 | **Versión:** SemVer, con un mismo número en BE y FE. `1.0.0-rc.N` mientras solo haya staging; `1.0.0` al salir a producción; luego el MINOR por funciones nuevas y el PATCH por correcciones. Etiqueta anotada `vX.Y.Z` en el commit de `develop` que se despliega, en los dos repos | P9 |
| D31 | **Versión en el build:** el FE lee `NUXT_PUBLIC_APP_VERSION`, `NUXT_PUBLIC_BUILD_SHA` y `NUXT_PUBLIC_BUILD_DATE` en `runtimeConfig.public`, y el pie muestra «v1.0.0-rc.1» con un tooltip del commit y la fecha; `package.json` lleva `version`. El BE lleva `<Version>` en `Directory.Build.props`, se publica con `/p:Version` y `SourceRevisionId`, y expone `GET /api/v1/version`, anónimo. `deploy-staging.sh` toma la versión de la etiqueta en `HEAD` de cada repo, no despliega sin etiqueta ni si las dos difieren, la pasa al build del FE y al publish del BE, y `smoke` consulta `/version`. Cada repo lleva un `CHANGELOG.md` (Keep a Changelog, con las DEC). La primera etiqueta, `v1.0.0-rc.1`, se pone en el próximo despliegue a staging, que no es parte de este plan | P9 |
| D32 | **M1:** se borra el código sin uso, después de confirmarlo con grep: `F/app/features/stakeholders/composables/useQuickCreateStakeholder.ts` (llama a un endpoint ya retirado), `VehicleForm.vue`, `CreateVehicleDialog.vue`, `CreateDriverDialog.vue`, `DriverForm.vue`, `CorrectEntryLogDialog.vue` y `F/app/features/administration/components/CrewSelect.vue`, con sus specs | P10 |
| D33 | **M2:** Facturación rotula el documento del destinatario no registrado con su tipo (CC, NIT, …) en lugar de «NIT» fijo (pendiente de `DEC-097`) | P10 |
| D34 | **M3:** en la fase I, un conteo de solo lectura en staging de los clientes con «Días de pago» en 0 (aprobado en P10), y una nota para Facturación en el informe de cierre | P10 |

## 3. Contratos

Las formas exactas las fija cada fase en §9.

| Código | Contrato | Tipo | Fase |
| --- | --- | --- | --- |
| C-ADF-01 | `GET billing/invoices/{id}/merge-candidates`: candidatas de D2 | Nuevo | BE-2 |
| C-ADF-02 | `PATCH billing/invoices/{id}/issue` con `includeInvoiceIds` (D4) y retenciones en toda factura a crédito (D11) | Aditivo | BE-2 |
| C-ADF-03 | `GET billing/invoices/{id}/issue-draft`: retenciones del cliente en toda factura a crédito y `withholdingsAllowed` | Aditivo | BE-2 |
| C-ADF-04 | Listas de Facturas y Archivadas: una factura en varias pestañas, `services[]` en la fila, y el grupo de contado como una fila (D7, D10) | Cambia la semántica | BE-2 |
| C-ADF-05 | `POST billing/invoice-groups`: sin mismo servicio ni mismo día, solo Pagadas; `invoiceGroup.service` opcional (D9) | No aditivo | BE-1 |
| C-ADF-06 | Cobros por servicio, Facturación por depósito y Facturación anual por línea (D8, D10) | Cambia la semántica | BE-2 |
| C-ADF-07 | Bloqueo: el 400 de confirmar la salida con el motivo, y `blockReason` en la consulta del estado financiero del cliente (D17 a D19) | Aditivo | BE-1 |
| C-ADF-08 | `POST rates/customers`: alta atómica con configuración, importadores con «Facturar a» y retenciones (D21) | Nuevo | BE-3 |
| C-ADF-09 | `PUT billing/configurations/{id}` sin `billToStakeholderId` ni `invoicingPreference` (D12, D22) | No aditivo | BE-3 |
| C-ADF-10 | `POST billing/configurations/general-bill-to/convert` con `dryRun`, solo Admin (D23) | Nuevo | BE-3 |
| C-ADF-11 | `POST rates/agreements/adjustment/preview` y `POST rates/agreements/adjustment` con `customerIds[]` (D25) | Nuevo | BE-3 |
| C-ADF-12 | `GET version`, anónimo (D31) | Nuevo | BE-3 |
| C-ADF-13 | `POST weighbridge/products` con `ProductQuickCreateAccess` (D28) | Amplía permisos | BE-3 |
| C-ADF-14 | Plantilla de acuerdos: «Clientes» sin «NIT del Facturar a» ni «Preferencia»; la importación acepta las viejas (D12, D23) | Compatible | BE-3 |

C-ADF-04, 05, 06 y 09 no son aditivos: el FE y el API van juntos en el despliegue.

## 4. Archivos

**BE-1 (papelería, bloqueo y grupos de contado):**
- `B/Wms.Application/Billing/Common/Services/StorageBillingService.cs` (paso 7, `OpenPeriodWithInvoiceAsync`, `RecalculateCoreAsync`); nueva `StoragePaperworkRule`.
- `B/Wms.Application/Billing/Jobs/ClientFinancialStatusRules.cs` → `ClientCreditBlockRules`; `BillingJobService.cs:63-75`; `BillingService.cs:95-109,155-177`.
- Salen los llamados de `ValidateFinancialStatusAsync` en: `Weighbridge/Commands/Storage/ProcessPayment/ProcessStoragePaymentHandler.cs:94`, `Storage/StartPendingBilling/StartStoragePendingBillingHandler.cs:98`, `Output/ProcessPayment/ProcessOutputPaymentHandler.cs:92`, `Output/StartPendingBilling/StartOutputPendingBillingHandler.cs:79`, `WeighingOnly/ProcessPayment/ProcessWeighingOnlyPaymentHandler.cs:89`, `WeighingOnly/StartPendingBilling/StartWeighingOnlyPendingBillingHandler.cs:79`, `Warehouse/Commands/Forklift/EndForkliftUseCommandHandler.cs:127`, `Exits/Common/ExitGuideIssuer.cs:112` y `ForeignTrade/Commands/ChangeDispatchGuidePaymentMode/ChangeDispatchGuidePaymentModeCommandHandler.cs:118`. `ExitGuideIssuer.cs:49-50` pasa a la regla en el momento (D18).
- `B/Wms.Application/ForeignTrade/Queries/ValidateClientFinancialStatus/ValidateClientFinancialStatusQuery.cs` (motivo).
- `B/Wms.Infrastructure/Persistence/SeedDataExtensions.cs` (parámetro `EXIT_BLOCK_OVERDUE_DAYS`).
- `B/Wms.Application/Billing/Common/Services/InvoiceGroupRules.cs`, `B/Wms.Domain/Entities/Billing/InvoiceGroup.cs`, `B/Wms.Infrastructure/Persistence/Configurations/Billing/InvoiceGroupConfiguration.cs`, `B/Wms.Application/Billing/Commands/InvoiceGroups/*`, `InvoiceGroupReader.cs` y `InvoiceGroupDtos.cs` (categoría por cobro).
- Migración `FlexibleGroupsAndExitBlock`, con `dotnet ef`.
- Pruebas: `Wms.Tests` (`StoragePaperworkRule`, `ClientCreditBlockRules`, `InvoiceGroupRulesTests`) e `IntegrationTests` (`StorageLinkedServiceFallbackTests.cs:167-198` invertida, renovación, recálculo, migrado, salida bloqueada, cobro de un bloqueado, grupo mixto).

**BE-2 (factura unida, retenciones, consolidada, listas y reportes):**
- `B/Wms.Application/Billing/Commands/IssueInvoice/IssueInvoiceHandler.cs`, `B/Wms.Domain/Entities/Billing/Invoice.cs` (`Issue`, unir líneas), `InvoiceItem.cs`, `ForkliftUse.cs` (`ReassignInvoiceItem`), `WeighbridgeCycle.cs`, `WarehouseStorageEntry.cs`, `StorageBillingPeriod.cs` y `DispatchGuide.cs`.
- Consulta nueva de candidatas (C-ADF-01), sobre `InvoiceOperations.cs` e `InvoiceServiceFilters.cs`.
- `B/Wms.Domain/Billing/InvoiceWithholdingRules.cs` y `B/Wms.Application/Billing/Queries/GetInvoiceIssueDraft/GetInvoiceIssueDraftHandler.cs`.
- `ReissueInvoiceCommandHandler.cs:61-96` (D6).
- Consolidada: `BillingService.cs:24-65`, `StorageBillingService.cs:504-536` y `ChangeDispatchGuidePaymentModeCommandHandler.cs:124-135`.
- Listas: `InvoiceTabs.cs`, `InvoiceTabRows`, las cuatro consultas de pestaña y `GetReceivableCountsQuery.cs`.
- Reportes: `GetServiceChargesQuery.cs`, `GetDepositBillingHandler.cs`, `GetBillingAnnualHandler.cs` y `BillingAnnualAggregator.cs`.
- Pruebas de integración de unir (almacenamiento + guía + montacargas; báscula + guía; dos depósitos), eliminar el borrador, refacturar con montacargas, retenciones fuera de almacenamiento, pestañas y reportes por línea.

**BE-3 (clientes y acuerdos, permisos y versión):**
- `B/Wms.Api/Controllers/v1/RatesAgreementsController.cs` (C-ADF-08 y C-ADF-11) y `BillingController.cs` (C-ADF-09 y C-ADF-10).
- `UpsertBillingConfigurationHandler.cs`, `CustomerImporterHandlers.cs`, `ReplaceStakeholderWithholdingsCommand.cs` (reutilizados en la transacción) y `ApplyTariffAdjustmentHandler.cs` / `PreviewTariffAdjustmentHandler.cs` (varios clientes).
- `B/Wms.Application/Agreements/Import/AgreementTemplateLayout.cs:52-59`, `AgreementImportService` y `AgreementTemplateWorkbook` (C-ADF-14).
- La política nueva en `WmsPolicyRoles.cs` y el `WeighbridgeController` (C-ADF-13).
- `Directory.Build.props`, un `VersionController` nuevo, `scripts/deploy-staging.sh` (`cmd_frontend`, `cmd_backend`, `cmd_smoke`), `deploy/staging/README.md` y `CHANGELOG.md`.

**FE-1 («Clientes y acuerdos»):**
- `F/app/components/app/AppDialogSteps.vue` (nuevo) y `AppCrudDialog.vue` (slot `headerEnd`).
- `F/app/features/rates/components/`: `AddCustomerDialog.vue`, `BulkTariffDialog.vue`, `BillingConfigurationFields.vue`, `CustomerBillingDrawer.vue`, `CustomerImportersTable.vue` (tabla editable, modo local), `TariffFormBody.vue` y un `TariffBulkAdjustmentDialog.vue` nuevo.
- `F/app/features/stakeholders/components/StakeholderQuickDialog.vue` (`allowedRoles`).
- `F/app/pages/rates/agreements/index.vue`, y los `contracts`, `services` y `utils` de rates.

**FE-2 (Facturación y bloqueo):**
- `F/app/features/billing/components/`: `InvoiceIssueDialog.vue` (sección de D1, retenciones de D11), `InvoiceGroupIssueDialog.vue`, `InvoiceGroupBlock.vue`, `OtherServicesPendingTab.vue`, `PendingDepositPanel.vue` y `invoice-table/*` (pestañas, icono «Varios servicios», bloques de la fila expandida).
- `F/app/pages/billing/invoices/[id].vue` y los reportes anual, por servicio y por depósito.
- `F/app/features/billing/utils/invoice-group.ts` y `F/app/features/billing/composables/invoice-group.queries.ts`.
- Bloqueo: `F/app/features/foreign-trade/components/FinancialStatusAlert.vue`, `DepositDetailHeader.vue` y `F/app/features/exits/components/ExitDepositsSection.vue` (aviso).
- La ⓘ de papelería de `TariffFormBody.vue:401` y `TariffModelDrawer.vue:83`: «Suma el cobro de papelería en el primer período del depósito.»
- El rótulo del documento (D33).

**FE-3 (altas rápidas, versión y limpieza):**
- `PackagingQuickDialog.vue` (nuevo) y los formularios de D28.
- `F/nuxt.config.ts`, `F/package.json`, `F/.env.example` y `F/app/components/layout/AppFooter.vue`.
- Los archivos de D32.

**Docs (fase I):**
- `D/contexto/decisiones.md` (`DEC-109`), `D/contexto/estado.md`, `D/planes/README.md` y este plan (§5 y §9).
- `D/contexto/patrones-de-interfaz.md` (PI-32, pasos en el encabezado) y `D/contexto/convenciones-tecnicas.md` (versionado).
- `D/procesos/despliegue-staging.md` (etiqueta y versión).
- La nota a los operarios y la guía de pruebas de la fase 2 (papelería, bloqueo y agrupar), y FAC-08 de las preguntas a los operarios.

## 5. Fases

Una sesión por fase, en este orden; cada una parte del código que dejó la anterior. Pruebas acotadas por fase: los specs y el lint de lo tocado, y el typecheck o el build solo si cambian tipos compartidos. La suite completa y las compuertas van en I.

| Fase | Alcance | Depende de | Criterio de salida | Estado |
| --- | --- | --- | --- | --- |
| BE-1 | D9, D13 a D19 y el BE de D10 para el anual; C-ADF-05 y C-ADF-07; migración `FlexibleGroupsAndExitBlock` | — | Pruebas de lo tocado en verde; `has-pending-model-changes` limpio; contratos en §9 | **Cerrada el 2026-12-10** (BE `4d5b152f`; migración `20261210165907_FlexibleGroupsAndExitBlock` aplicada en `wmsdb`; `Wms.Tests` 71 e `IntegrationTests` 210 en verde, acotadas). Siete desvíos aceptados (§9) |
| BE-2 | D1 a D8, D10 (listas), D11 y D12; C-ADF-01 a 04 y 06 | BE-1 | Ídem; ninguna llave foránea impide eliminar el borrador vacío (D4) | **Cerrada el 2026-12-10** (BE `d19ba3dc`, sin migración; `Wms.Tests` 1178 e `IntegrationTests` 412 en verde, acotadas). Nueve desvíos aceptados (§9) |
| BE-3 | El BE de D21 a D25, D28 y D31; C-ADF-08 a 14 | BE-2 | Ídem | **Cerrada el 2026-12-10** (BE `a58ddc14`, sin migración; `Wms.Tests` 208 e `IntegrationTests` 118 en verde, acotadas; script de despliegue revisado con `bash -n`, sin desplegar). Doce desvíos aceptados (§9) |
| FE-1 | D20 a D27, D29 y la parte de Tarifas de D28 | BE-3 | Specs y lint de lo tocado; typecheck | **Cerrada el 2026-12-10** (FE `a57dac0`; `vue-tsc` sin errores, lint limpio y 363 specs en verde, acotadas). Diez desvíos aceptados (§9) |
| FE-2 | El FE de D1 a D11, D16 a D19, la ⓘ de D13 y D33 | FE-1 | Ídem | **Cerrada el 2026-12-10** (FE `ef3657c`; `vue-tsc` sin errores, lint limpio y 715 specs en verde, acotadas). Seis desvíos menores aceptados (§9) |
| FE-3 | El resto de D28, el FE de D31 y D32 | FE-2 | Ídem | **Cerrada el 2026-12-10** (FE `d4a447d`; `vue-tsc` sin errores, lint limpio, 808 specs en verde, acotadas; `yarn generate` recibe la versión). Nueve desvíos aceptados (§9) |
| I | Suite completa y compuertas (`procesos/flujo-de-trabajo-agentes.md` §5), QA-ADF-01 a 18 en el navegador, conversión de D23 en local, D34 en staging (solo lectura), documentos y fusión en `develop` con la aprobación del usuario | FE-3 | Todo en PASA; `DEC-109` | **Cerrada el 2026-12-10, salvo la fusión** (FE `36de02e` y `89d011e`; BE sin cambios en `a58ddc14`). Compuertas completas en verde: `Wms.Tests` 3786 → 3843, `IntegrationTests` 1252 → 1279, `yarn test` 1617 → 1696, `vue-tsc` 0, lint 52 → 44 errores, build y `has-pending-model-changes` limpios. QA-ADF-01 a 18 en PASA; `DEF-F11-036` (MINOR) corregido y verificado; conversión de D23 hecha en local; D34: 103 clientes activos con plazo 0 en staging. Informe `planes/sprint-11/informe-qa-ajustes-demo-facturacion-2026-12-10.md`. La fusión en `develop` espera la aprobación del usuario |

## 6. QA (local, navegador)

| Caso | Qué se prueba |
| --- | --- |
| QA-ADF-01 | Papelería: un depósito nuevo la cobra en su primer período y no en la renovación; un migrado no la cobra |
| QA-ADF-02 | «Facturar» de un período con una guía y un montacargas a crédito del mismo cliente: una factura, un N.º, una fila (en Almacenamiento, Guía y Montacargas), retenciones sobre el total; las unidas salen de Pendientes |
| QA-ADF-03 | «Facturar» de una báscula a crédito con una guía a crédito: una factura con dos líneas, con su vencimiento; pago completo desde Facturas y la factura queda Pagada |
| QA-ADF-04 | Períodos de dos depósitos del mismo cliente en una factura, con «Seleccionar todos» |
| QA-ADF-05 | Retenciones en una guía a crédito sola: vienen cargadas, se quita una y el total cuadra |
| QA-ADF-06 | «Facturar en grupo» de contado con báscula y guía de días distintos y el filtro por día; una fila en Archivadas; «Varios» en el anual |
| QA-ADF-07 | Una de contado en Pago parcial no es candidata |
| QA-ADF-08 | Bloqueo por límite: confirmar la salida da 400 con el motivo; los cobros de báscula de contado y a crédito pasan; alerta en CE y aviso en «Nueva salida» |
| QA-ADF-09 | Bloqueo por una factura vencida hace más de 30 días, sin límite; cambiar el parámetro a 60 lo levanta |
| QA-ADF-10 | «Agregar cliente» en tres pasos, con alta rápida de un exportador, su «Facturar a» y una retención; y con «Omitir y crear» |
| QA-ADF-11 | Drawer: importadores en tabla editable, alta rápida, cambiar el «Facturar a» y quitar |
| QA-ADF-12 | Sin «Facturar a (general)» ni «Preferencia» en ninguna pantalla; conversión de los generales en local (vista previa y aplicar) y una factura de almacenamiento que sale al «Facturar a» del importador |
| QA-ADF-13 | Reajuste anual a tres clientes elegidos por modelo; vista previa editable; tarifas programadas |
| QA-ADF-14 | «Agregar tarifa»: «+» del tipo de mercancía y el bloque «Modelo de tarifa» |
| QA-ADF-15 | Altas rápidas: embalaje, importador de la lista de empaque, emisor de la orden, ubicación y producto en la recepción directa con un usuario de Bodega |
| QA-ADF-16 | Pasos en el encabezado de «Agregar cliente», «Aplicar tarifa a varios» y «Reajuste anual»; ancho fijo |
| QA-ADF-17 | Versión en el pie y `GET /version` con un build local que recibe las variables |
| QA-ADF-18 | Cobros por servicio y Facturación por depósito con una factura unida: suman por línea |

## 7. Riesgos

- **Unir mueve vínculos operativos.** La báscula se enlaza por la factura entera y el montacargas no tenía cómo repuntar su línea. Un vínculo olvidado rompe la trazabilidad; las llaves Restrict ayudan a detectarlo. Mitigación: las pruebas de integración de BE-2 recorren cada vínculo de §1 y la refacturación.
- **Eliminar el borrador vacío.** Si algo apunta a él (notificaciones, auditoría), la fase lo reporta antes de seguir (D4).
- **Una factura en varias pestañas** suma en el contador de cada una; el total por pestaña deja de ser una partición.
- **Consolidadas existentes en Borrador:** se facturan como están; ya no se recalculan juntas con períodos nuevos.
- **Datos de staging:** los borradores de renovación pierden la papelería al recalcular (D15); los generales se convierten solo con la aprobación del usuario (D23).
- **Contratos no aditivos** (§3): el FE y el API se despliegan juntos.
- **El bloqueo en el momento** agrega una consulta por dueño al confirmar cada salida.

## 8. Fuera de este plan

- Reajuste masivo de las tarifas base y de los modelos (P7).
- El despliegue a staging y la primera etiqueta `v1.0.0-rc.1` (D30).
- Deshacer una factura unida ya facturada: se anula y se refactura (D5).
- Mezclar contado y crédito en un grupo (P1).
- Impedir crear una salida a un cliente bloqueado: solo es un aviso (D19).
- Las altas rápidas descartadas en D28.

## 9. Contratos fijados en las fases

*(Cada fase agrega aquí la forma exacta de sus contratos y sus desvíos.)*

### BE-1 (BE `4d5b152f`, 2026-12-10)

**C-ADF-05 (no aditivo) — `POST billing/invoice-groups`.**
- La entrada no cambia: `invoiceIds`, `invoiceNumber` y `recipient` (`customerId` o `unregisteredRecipient`).
- Reglas: dos o más cobros de Báscula, Guía o Montacargas, de contado, **Pagados**, sin N.º SIIGO, no «No aplica», sin aprobar y sin grupo. Salen «mismo servicio» y «mismo día».
- `InvoiceGroupDto.service` (y `InvoiceGroupSummaryDto.service` en las filas y el detalle):
  - `Bascula`, `GuiaSalida` o `Montacargas` si todos los cobros son de un solo servicio;
  - `null` si son de varios: el FE lo rotula «Varios».
- `chargeDate` es el día (Colombia) del primer cobro. Nuevo: `charges[].category`.
- 400 «Solo se agrupan cobros de contado pagados sin N.º SIIGO: el cobro {ref} no lo es.» vale también para la de Pago parcial.
- Aditivo: `groupable: boolean` en cada fila de `GET billing/pending/other-services`; vale `true` si es «Pagada sin N.º SIIGO», en estado Pagada y de un servicio agrupable.
- Facturación anual (`GET reports/billing-annual` y su PDF):
  - el renglón de un grupo mixto lleva `serviceCategory: null` («Varios») y su total completo;
  - con `serviceCategory=X`, el grupo sale con X y el total y los cobros de X (desvío 2, por línea como D8);
  - el estado del renglón sale de sus facturas.

**C-ADF-07 (aditivo) — Bloqueo de salidas.**
- `ClientCreditBlockRules` bloquea en dos casos:
  - (a) el cliente tiene límite y su saldo por cobrar lo supera: la suma de `PendingAmount` de sus facturas Aprobadas, en Pago parcial o Vencidas, por `DepositCustomerId ?? CustomerId`;
  - (b) tiene una factura vencida hace **más** de N días, contados en fechas de Colombia: 30 no bloquea, 31 sí.
- Sin límite no aplica (a). Con los dos casos a la vez, el motivo es (a).
- Sin bloqueo, el cliente queda en Mora si tiene alguna factura vencida; si no, Activo.
- `POST exits/{id}/confirm` responde 400 con:
  - «El cliente {nombre} tiene la salida bloqueada: su saldo por cobrar ($ …) supera su límite de crédito ($ …).», o
  - «El cliente {nombre} tiene la salida bloqueada: tiene facturas vencidas hace más de {N} días (la más antigua, N.º {número}, venció el dd/mm/aaaa).»
- `GET foreign-trade/validate-client/{stakeholderId}` se evalúa en el momento y suma estos campos:
  - `blockCode` (`CreditLimit`, `OverdueInvoices` o `null`);
  - `blockReason`, con el texto del 400;
  - `receivableBalance`, `creditLimit` y `overdueBlockDays`;
  - `oldestOverdueInvoiceNumber` y `oldestOverdueDueDate`.
- Ningún cobro valida ya el estado financiero: `ValidateFinancialStatusAsync` salió de `IBillingService`.
- El job y `RefreshFinancialStatusAsync` guardan `FinancialStatus` y `OverdueAmount` con la misma regla.
- Parámetro `EXIT_BLOCK_OVERDUE_DAYS` = `30` (`number`): solo un entero de 0 en adelante; si falta o es inválido, rige 30.

**Papelería (D13 a D15).**
- `StoragePaperworkRule.ChargesLinkedServices(isMigrated, hasEarlierPeriod)`.
- El paso 7 completo solo corre si el depósito no es migrado y no tiene otro período: al recalcular, uno fuera de los abiertos.
- Refacturar el primer período clona la papelería, y el recálculo la conserva.

**Desvíos aceptados por la orquestadora.**
1. `groupable` en Pendientes, porque la fila no traía su estado.
2. El anual filtrado por servicio parte el grupo mixto por servicio.
3. Con las dos condiciones del bloqueo, el motivo es (a).
4. «Vencida» incluye también el estado guardado `Overdue`; los días se cuentan desde `DueDate`.
5. `ClientFinancialStatusRules` se renombró a `ClientCreditBlockRules`: compara el saldo total y no solo la deuda vencida (D17).
6. Validación del parámetro en `UpdateSystemParameterHandler`.
7. `EndForkliftUseCommandHandler` ya no recibe `IBillingService`.

### BE-2 (BE `d19ba3dc`, 2026-12-10)

**C-ADF-01 (nuevo) — `GET billing/invoices/{id}/merge-candidates`.**
- Filtros opcionales:
  - `service`: `Bascula`, `GuiaSalida`, `Montacargas` o `Almacenamiento`; admite varios separados por coma;
  - `deposit`: N.º o documento, por contenido;
  - `dateFrom` y `dateTo` (`yyyy-MM-dd`, día de Colombia).
- Responde un arreglo sin paginar, ordenado por fecha, servicio y referencia. Cada elemento trae: `invoiceId`, `service`, `services[]`, `reference` (con el rótulo del servicio), `referenceDetail`, `date`, `deposits[]` (`number`, `documentNumber`, `warehouseStorageId`), `billTo`, `subTotal`, `taxAmount`, `total`, `fromThisDeposit` y `lines[]`.
- Son candidatas los borradores a crédito sin N.º SIIGO, que no sean «No aplica», en cero, con pagos, agrupados ni refacturaciones, y que sean del mismo cliente (se cruzan los clientes de sus operaciones; sin operaciones, el destinatario registrado). Los períodos, solo de otro depósito.
- Errores:
  - 404 «Factura con ID {id} no encontrada.»;
  - 400 «Solo se unen otros cobros a un borrador a crédito.»;
  - 400 «La fecha inicial no puede ser posterior a la final.».

**C-ADF-02 (aditivo) — `PATCH billing/invoices/{id}/issue` con `includeInvoiceIds`.**
- Las líneas de los cobros que se unen pueden venir en `lines`, con el id que dio C-ADF-01; si no vienen, conservan su total.
- Todo ocurre en una transacción:
  - se clonan las líneas, con su `BillingAmountOverride`;
  - se repuntan el período, la guía, el ciclo y la entrada de báscula y el uso del montacargas (`ForkliftUse.ReassignInvoiceItem`);
  - se eliminan los borradores vacíos;
  - se factura con `Invoice.Issue`.
- Responde el detalle de la factura unida.
- Errores 400, en este orden:
  - «Un cobro está repetido en la selección.»
  - «Seleccione cobros distintos de la factura que se factura.»
  - «Solo se unen otros cobros a un borrador a crédito.»
  - «Contado y crédito no se mezclan: el cobro {ref} es de contado.»
  - «Solo se unen borradores a crédito sin N.º SIIGO: el cobro {ref} no lo es.»
  - «El cobro {ref} es una refacturación: factúrelo por separado.»
  - «El cobro {ref} es de otro cliente.»
  - «El período {ref} es del mismo depósito: factúrelo por separado.»
- Si cualquier regla de «Facturar» falla, la transacción se revierte entera.

**C-ADF-03 (aditivo) — `issue-draft`.**
- `withholdingsAllowed`: `true` en toda factura a crédito y `false` en la de contado.
- `withholdings`: las del cliente del depósito o, si no hay depósito, las del destinatario registrado con el rol Cliente.
- `withholdingsCustomerName`.
- `withholdingsApply` se conserva con el mismo valor que `withholdingsAllowed`.
- Sale `OnlyStorage`: la base de las retenciones es toda la factura.

**C-ADF-04 (aditivo) — Listas.**
- Una factura sale en la pestaña de cada servicio del que tenga una línea.
- Cada fila trae `services[]`, en el orden `Bascula`, `Montacargas`, `GuiaSalida`, `Almacenamiento`.
- Un grupo de contado es una fila por pestaña de sus servicios: la primera factura del grupo en ese servicio, con `total` igual al del grupo. `pendingAmount` y los demás campos son de esa factura.
- `receivable-counts`, `billing/payments` (por línea) y `billing/invoices/payable` siguen la misma regla y traen `services`.
- `GET billing/invoices/{id}` suma `services` y `operations` (un bloque por servicio, con su `kind`); `operation` y `category` siguen siendo los del servicio principal.

**C-ADF-06 — Reportes por línea.**
- Cobros por servicio suma las líneas del servicio.
- Facturación por depósito suma las líneas de los períodos de ese depósito; si la factura no tiene ninguna, su total.
- Facturación anual parte la factura mixta en un renglón por servicio, con el mismo `invoiceId` y número. La clave del renglón pasa a ser `invoiceId` más `serviceCategory`.

**D12.**
- Todo período abre su propia factura, y la guía que pasa a crédito queda en su propio borrador.
- Salen `GetOrCreateConsolidatedInvoiceAsync`, `GetInvoicingPreferenceAsync` y `CalculateConsolidationPeriod`.
- Las consolidadas en Borrador no se tocan.

**Desvíos aceptados por la orquestadora.**
1. **Las refacturaciones no se unen.** La anulada las apunta con `ReissuedAsInvoiceId` (llave Restrict). Quedan fuera de las candidatas y dan 400.
2. **Las notificaciones que apuntaban a un borrador eliminado** quedan como enlace muerto (sin llave).
3. **Los períodos del mismo depósito no son candidatos**, como dice D2 al hablar de «otros depósitos».
4. Los borradores en cero no son candidatos.
5. La lista de candidatas va sin paginar.
6. Las líneas de las candidatas son opcionales en `lines`.
7. Pendientes conserva una sola cola por factura.
8. En la fila de un grupo, `pendingAmount` es el de la factura representante.
9. `GetRatesCustomersHandler` todavía muestra la preferencia guardada; queda para BE-3 y FE-1.

### BE-3 (BE `a58ddc14`, 2026-12-10)

Las rutas van bajo `/api/v1`.

**C-ADF-08 (nuevo) — `POST rates/customers` (`BillingAccess`).**
- Cuerpo: `customerId`, `billingCycle`, `cycleDays?`, `paymentTermDays`, `creditLimit?`, `importers?: [{ importerId, billToStakeholderId|null }]` y `withholdings?: [{ type, percent }]`.
- Un `billToStakeholderId` nulo o igual al cliente no crea excepción.
- **201** devuelve `{ configuration, importers }`: `configuration` con `billToExceptions` y `withholdings`, e `importers` con `source: "Manual"`.
- Valida todo antes de escribir y guarda en una sola transacción.
- La configuración nace `PerService` y sin general.
- Errores:
  - 400 de validación, con los textos del `PUT`;
  - 404 «No existe el cliente {id}.»;
  - 409 «El tercero {nombre} no tiene el rol Cliente.»;
  - 409 «El cliente {nombre} ya está en «Clientes y acuerdos»: edítelo desde su fila.»;
  - 404 «No existe el importador {id}.»;
  - 400 «El tercero {nombre} no tiene el rol Importador ni Exportador.»;
  - 409 «El importador ya está en la lista del cliente.»;
  - 404 «No existe el tercero {id}.»;
  - 400 «El tercero {nombre} está inactivo.»;
  - los 400 de retenciones de `WithholdingRules`.

**C-ADF-09 — `PUT billing/configurations/{id}`.**
- Cuerpo: `{ billingCycle, paymentTermDays, creditLimit?, cycleDays?, billToExceptions? }`.
- Si llegan `billToStakeholderId` o `invoicingPreference`, se ignoran y lo guardado no cambia.
- Las lecturas pierden `billTo`, `invoicingPreference` y `effectiveBillToName`: `GET billing/configurations`, `GET billing/configurations/{id}` y `GET rates/customers`.
- `GET rates/customers` ignora los filtros `invoicingPreference` y `billToName`.
- `BillToResolver` no cambia.

**C-ADF-10 (nuevo) — `POST billing/configurations/general-bill-to/convert?dryRun=true|false` (`AdminOnly`).**
- `dryRun` vale `true` por omisión; la petición no lleva cuerpo.
- **200** devuelve `{ dryRun, customersCount, exceptionsCreated, customersWithoutImporters, customers[] }`. Cada elemento de `customers` trae `customer`, `billTo`, `importersCount`, `exceptionsCreated`, `importersWithException` y `hasNoImporters`.
- Con `dryRun=false`, en una sola transacción:
  - crea las excepciones que falten, sobre la lista `customer_importers` del cliente;
  - conserva las que ya existían;
  - vacía el general.
- Es idempotente: la segunda corrida devuelve `customersCount: 0`. Billing recibe 403.

**C-ADF-14 — Plantilla.**
- La hoja «Clientes» queda con `customerNit`, `cycleDays`, `paymentTermDays` y `creditLimit`; sale la lista «Preferencias».
- Una plantilla vieja con «NIT del Facturar a» distinto del cliente crea la excepción en cada importador de la hoja «Importadores» de ese cliente que no la tenga. La fila de «Clientes» lo anuncia («Facturar a {NIT} en N importadores…») y pasa a «Actualiza».
- «Preferencia» se ignora.

**C-ADF-11 (nuevo) — Reajuste a varios (`BillingAccess`).**
- `POST rates/agreements/adjustment/preview`:
  - recibe `{ customerIds[1..200], percent, validFrom, roundingStep }`;
  - devuelve `{ validFrom, customers: [{ customer, items }] }`, con los `items` de C-F07R-02.
- `POST rates/agreements/adjustment`:
  - recibe `{ validFrom, customers: [{ customerId, items: [{ tariffId, parameters|null }] }] }`;
  - devuelve `{ created, customers: [{ customer, created }] }`;
  - todo o nada.
- Errores:
  - 400 «Elija de 1 a 200 clientes.»;
  - 400 «Un cliente está repetido en la selección.»;
  - 400 «Marque al menos una tarifa.»;
  - 404 «No existe el cliente {id}.»;
  - el error de la fila de un cliente lleva el prefijo «{nombre}: …» y conserva su código.

**C-ADF-13 — Productos desde Bodega.**
- `POST weighbridge/products` usa la política nueva `ProductQuickCreateAccess` (Admin, Báscula y Bodega).
- La acción vive en el controlador `WeighbridgeProductsController`, con la misma ruta.
- `GET product` ya permitía a Bodega.

**C-ADF-12 — Versión.**
- `Directory.Build.props` lleva `<Version>1.0.0-rc.1</Version>`.
- `GET version` es anónimo y devuelve `{ version, commit|null, buildDate|null }`.
- `CHANGELOG.md` en formato Keep a Changelog, con `[Unreleased]`.
- Cambios en `scripts/deploy-staging.sh`:
  - exige una etiqueta **anotada** en `HEAD` de los dos repos, con la misma versión;
  - `all` falla antes de `bootstrap`;
  - el backend se publica con `/p:Version`, `/p:SourceRevisionId` y `/p:BuildDate`;
  - el frontend recibe `NUXT_PUBLIC_APP_VERSION`, `NUXT_PUBLIC_BUILD_SHA` y `NUXT_PUBLIC_BUILD_DATE`;
  - `smoke` consulta `/version`;
  - subcomando nuevo `version`, de solo lectura.
- `deploy/staging/README.md` gana la sección «Versión y etiqueta».

**Desvíos aceptados por la orquestadora.**
1. El alta da 409 si el cliente ya tiene configuración.
2. El alta da 409 si un importador ya está en la lista guardada. FE-1 precarga la lista.
3. El «Facturar a» del alta solo valida que el tercero exista y esté activo, como en el `PUT`.
4. **La importación de una plantilla vieja crea las excepciones, pero no vacía el general.** Lo vacía la conversión de Admin (C-ADF-10), que se corre en la fase I y en cada despliegue que lo necesite.
5. La conversión no valida si los terceros están activos y toma los importadores de `customer_importers`.
6. La aplicación del reajuste recibe `customers[{ customerId, items }]`, porque el plan pide las filas ya corregidas.
7. `WeighbridgeProductsController` es nuevo, porque las políticas de controlador y de acción se suman.
8. `GET product` no cambió.
9. Se agregaron `buildDate` y el subcomando `version`.
10. La exportación de la lista es del FE.
11. Los DTO pierden los campos retirados, en lugar de devolverlos nulos.
12. Las configuraciones nuevas nacen `PerService`.

### FE-1 (FE `a57dac0`, 2026-12-10)

**Componentes que reusan FE-2 y FE-3.**
- **`AppDialogSteps`** (`app/components/app/`):
  - props `steps: readonly string[]`, `current` (desde 1) y `ariaLabel?`;
  - marcado `data-testid="app-dialog-step-{n}"` con `is-active` o `is-done`;
  - por debajo de 640 px solo se lee el rótulo del paso activo;
  - va en el slot `headerEnd` de `AppCrudDialog`, que queda a la derecha del título y baja de línea en pantallas angostas.
- **`StakeholderQuickDialog`**:
  - `allowedRoles?: readonly StakeholderQuickRole[]` muestra «Rol» como `SelectButton`, abre en el primero y envía `roleCode`;
  - `roleCode` manda sobre `allowedRoles`.
- **`CustomerImportersTable`**: tabla editable (PI-27) con dos modos:
  - local, con `v-model` de `CustomerImporterDraft[]` y `existing` fijos;
  - con guardado inmediato.

  Un «Facturar a» igual al cliente se guarda como nulo.
- **Nuevos:**
  - `TariffBulkAdjustmentDialog`, con los pasos Clientes, Reajuste y Confirmar;
  - `GeneralBillToConversionDialog`, solo para Admin.
- **Composables y utilidades:**
  - `useExitBlockOverdueDays()`: 30 si no se puede leer;
  - `creditLimitHelp(n)`, `PAYMENT_TERM_HELP`, `useCreateRatesCustomerMutation` y `loadCustomerImportersOrEmpty`.

**Desvíos aceptados por la orquestadora.**
1. **La N de la ⓘ de «Límite de crédito» se lee del parámetro solo para Admin**, porque `GET administration/system-parameters` es `AdminOnly`. Facturación ve 30, la alternativa del plan. Leerla para Facturación pediría un endpoint de lectura nuevo, que queda fuera de este plan.
2. En el paso 3 del alta, los importadores que el cliente ya tiene salen fijos. Su «Facturar a» se pone después en el drawer.
3. El paso 1 conserva el aviso «Este cliente ya está en la tabla.» y además maneja el 409 de C-ADF-08 con un enlace.
4. «Omitir y crear» va junto a «Atrás». El pie queda así: Atrás · Omitir y crear … Cancelar · Crear cliente.
5. La conversión de D23 es un botón de la barra, al final y solo para Admin: «Convertir «Facturar a» generales».
6. «Días de pago» pasa a «Plazo de pago» en la lista, el drawer y la exportación, como en D20.
7. Un «Facturar a» igual al cliente se normaliza a «sin excepción».
8. «Modelo de tarifa» es un paso 3 opcional del formulario. No sale en el modo modelo.
9. En el reajuste a varios, los clientes con 0 tarifas marcadas no se envían.
10. Se amplió la API de componentes que ya existían: `WithholdingsTable` expone `editing` y `useCustomerImporters` recibe `enabled`.

**Pendiente para la fase I.** Limpiar `invoicingPreference` y `billTo` de los fixtures `test/fixtures/rates/data/billing-configurations.ts` y `bulk-tariff.mock.ts`.

### FE-2 (FE `ef3657c`, 2026-12-10)

**Componentes.**
- **`InvoiceMergeSection`**: es el bloque «Incluir otros cobros del cliente» del diálogo `InvoiceIssueDialog`.
  - Trae filtros por servicio, depósito y fecha; «Seleccionar todos» y «Quitar todos» actúan sobre las visibles.
  - Muestra la marca «De este depósito» y un resumen con «n cobros incluidos» y su total.
  - Las líneas de las incluidas entran a la tabla con «Incluida de {referencia}».
  - Usa `utils/invoice-merge.ts` y `useInvoiceMergeCandidates`.
- **Retenciones**: el bloque sale con `withholdingsAllowed`. La página de la factura las muestra si las trae.
- **`InvoiceGroupIssueDialog`**:
  - lee todas las categorías, sin filtro de día;
  - filtra por día («Todos los días»), servicio y destinatario;
  - muestra solo las filas `groupable`, con las columnas «Servicio» y «Fecha»;
  - rotula «Varios» el grupo mixto.
- **`InvoiceServicesIcon`**: el icono «Varios servicios: …».
  - La fila expandida y la página pintan un bloque por cada elemento de `operations`.
  - El de montacargas es nuevo: «Uso de montacargas».
- **Facturación anual**: `annualRowKey` usa `invoiceGroupId` o `invoiceId|serviceCategory`; «Varios» sale también en el Excel.
- **`FinancialStatusAlert`**:
  - dice «Salidas bloqueadas: {blockReason}» y sale solo con `canProceed: false`;
  - «Nueva salida» muestra un aviso `warn` por cliente bloqueado: «Puede crear la salida; no se podrá confirmar mientras siga bloqueado.».
- **D33**: `recipientDocumentLabel` y `recipientDocumentText` rotulan el documento con su tipo, en todas las pantallas de Facturación.

**Desvíos aceptados por la orquestadora.**
1. Las candidatas se leen una vez y se filtran en el cliente; lo marcado se conserva al filtrar.
2. Las líneas incluidas muestran «—» en «Método cálculo», porque la candidata no trae el método.
3. En «Facturar en grupo», se factura solo lo marcado entre las filas visibles con los filtros puestos.
4. Una persona no registrada sin tipo de documento conocido sale con «Doc.».
5. La alerta del depósito sale solo con el bloqueo; la mora sin bloqueo ya no la muestra (D19).
6. La página de la factura muestra «Retenciones» fuera de almacenamiento si las trae (D11).

### FE-3 (FE `d4a447d`, 2026-12-10)

**Altas rápidas (D28).** Los permisos salen de `WmsPolicyRoles.cs` en `a58ddc14`.

| Alta | Pantallas | Endpoint y política | Quién ve el «+» |
| --- | --- | --- | --- |
| Embalaje (`PackagingQuickDialog`, nuevo) | `RegistrationGoodsLines`, `EntryEditForm`, `DepositProductDialog`, `DirectReceptionGoodsSection`, `ProductQuickDialog`, `WeighbridgeProductDialog` y Configuración › Productos | `POST administration/packaging-types` (`PackagingCreateAccess`, los seis roles) | Todos |
| Importador | `PackingListImportDialog` | `POST stakeholder/quick`, `roleCode: "IMPORTER"` | Quien entra a la página |
| Emisor de la orden | `ExitCustomerOrderSection` | `POST stakeholder/quick` con `allowedRoles` `CUSTOMS_AGENCY` e `IMPORTER`; abre en Agencia | Quien entra a la página |
| Posición | `ProductPlacementsDialog` («Ubicar» y «Mover») | `POST warehouse/locations` (`LocationCreateAccess`) | Admin, CE, Facturación y Bodega |
| Producto | `DirectReceptionGoodsSection`, con `WeighbridgeProductDialog` | `POST weighbridge/products` (`ProductQuickCreateAccess`) | Admin, Báscula y Bodega |

Cada alta deja elegido lo que crea, y la lista se refresca antes de cerrar.

**Versión (D31).**
- `package.json` va en `1.0.0-rc.1`.
- `runtimeConfig.public` lleva `appVersion`, `buildSha` (`dev` por omisión) y `buildDate` (vacía por omisión). Las variables están documentadas en `.env.example`.
- **Pie:**
  - muestra «v1.0.0-rc.1»;
  - un tooltip con la aplicación y el API: versión, commit y fecha; en local dice «compilación local»;
  - si el API tiene otra versión, se ve en naranja;
  - si el API no responde, no sale ningún aviso global.
- La versión del API se lee con `fetch` en `useAppVersion`.
- `CHANGELOG.md` nuevo.

**Código borrado (D32).** Se borraron:
- `useQuickCreateStakeholder.ts`;
- `VehicleForm.vue`, `CreateVehicleDialog.vue`, `CreateDriverDialog.vue`, `DriverForm.vue` (con su spec) y `CorrectEntryLogDialog.vue`;
- `CrewSelect.vue`.

**Desvíos aceptados por la orquestadora.**
1. El «+» del embalaje sale para todos los roles, porque la política admite a los seis.
2. Configuración › Productos usa `PackagingQuickDialog` en lugar de su modal en línea.
3. El «+» de la posición sigue `LocationCreateAccess`.
4. El emisor abre en «Agencia de aduanas», con el título «Nuevo emisor de la orden».
5. La recepción directa usa `WeighbridgeProductDialog` tal cual, con su ayuda y su toast.
6. `buildDate` va vacía por omisión.
7. La versión del API se pide con `fetch`, no con axios, para que un API caído no dispare el aviso global.
8. Las columnas del embalaje son más anchas para dar lugar al «+».
9. Dos specs locales (`customer-agreement-source.spec.ts` y `BulkTariffDialog.spec.ts`) todavía declaran `invoicingPreference` y `billTo`. Zod los descarta.

**Para la fase I:** dos errores intermitentes y previos de `useWmsToast.ts:22` («`document is not defined`» en un `setTimeout` después del desmontaje) en las corridas en paralelo.

