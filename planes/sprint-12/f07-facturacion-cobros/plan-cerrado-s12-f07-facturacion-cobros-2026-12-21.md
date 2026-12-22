# Plan cerrado — Sprint 12 · f07 Facturación: cliente, tipo y cobros

> **Fecha:** 21 de diciembre de 2026. **Estado:** Aprobado por el usuario el 2026-12-21 («Apruebo el plan»).
> **Origen:** `DEC-126`; plan maestro de implementación (`planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md`, `DEC-127`), fila f07 de §2, choques de §2.1, M-202, M-203, M-206, M-220 y M-221, y su anexo B (RQ-259); RQ-233, RQ-234, RQ-235, RQ-237, RQ-238, RQ-239 y RQ-242; AF-262 a AF-264, AF-266 a AF-268, AF-272, AF-273 y AF-283 (`levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md` §2.6); respuestas del usuario a este plan (2026-12-21, D1 a D8).
> **Base:** BE `develop` `410dcf2c` · FE `develop` `5ec4a07a` · docs `main` `3c12159` (L1 y L2 ya en staging como `v1.0.0-rc.11`). Rama: `s12/f07-facturacion-cobros` en los dos repos.
> **Partes:** BE · FE · I. **Migraciones:** una (`AddGuideChargePerDeposit`, §5). **Lote:** L3 (`v1.0.0-rc.12`), con f08 y f09. Orden de fusión: f07 → f08 → f09.
> **Rutas:** relativas a `code_workspace/`. Prefijos: `B/` = `Backend/wms-api/`; `F/` = `Frontend/wms/app/`; `FT/` = `Frontend/wms/test/`; `D/` = `docs/`; `A/` = el análisis (`D/levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md`). `BA/` = `B/Wms.Application/`.

---

## 0. Instrucciones para el ejecutor

- **Lecturas mínimas:** `D/README.md`, el `AGENTS.md` de tu repo, `D/procesos/flujo-de-trabajo-agentes.md`, del plan maestro §1, §5 y §6, y de este plan §0, §2, §3 y la fila de tu fase en §9. El resto, por secciones, cuando tu fase lo cite.
- **Rama y git (§5.2 del plan maestro):** `s12/f07-facturacion-cobros` sale de `develop`. Al empezar cada fase, `git fetch` y fusiona `develop` en la rama. f07 puede empezar ya: f01 a f06 están en `develop`.
- **Citas:** son de la base de arriba. Antes de editar, confirma con grep cada `archivo:línea` que use tu fase. Si solo se movió la línea, sigue y anótalo en el registro. Si el código cambió de forma de un modo que este plan no prevé, **detente y pregunta** con todas las dudas en un solo mensaje.
- **Migraciones:** solo la de §5, en BE-1, con `dotnet ef` y contra la base local. Antes de generarla, trae lo último de `develop` (el snapshot es uno solo). Las demás fases no llevan: si una cree necesitar otra, se detiene y pregunta.
- **`DEC-002`:** si un caso borde choca con una Dn, gana la Dn; se aplica y se menciona en una línea.
- **Sin credenciales ni datos de personas reales** en código, pruebas, informes ni commits (`DEC-007`). Clientes, depósitos y placas de los casos QA son inventados.
- **Staging:** no se toca. El despliegue del L3 lo hace la sesión que orquesta, con el «sí» del usuario.
- **Pruebas que ya fallaban:** `InvoicePaymentsTests.M7` y dos de `FT/…/mocks.spec.ts` (fechas de prueba vencidas). `ExitCustomerRequiredTests` fallaba a veces por placas aleatorias repetidas; se corrigió en BE `b08ef1b4`, así que si falla ahora, se investiga. Si sale alguna de las primeras, el informe la nombra y no se atribuye a f07.

## 1. Estado actual

### 1.1. Tipo de mercancía en Comercio Exterior (RQ-233)

| Capa | Hoy | Cita |
| --- | --- | --- |
| Endpoint | `PUT foreign-trade/warehouse-storages/{id}/main-data` recibe `merchandiseTypeId` (con «no vino» y «vino nulo» distinguidos) | `B/Wms.Api/Controllers/v1/ForeignTradeController.cs:394`; `UpdateDepositMainDataCommand.cs:30-44` |
| Handler | Aplica el tipo con `DepositClassificationService` y puede recalcular el período abierto | `UpdateDepositMainDataHandler.cs:80-83`, `:142-146`, `:256` |
| Pantalla | Sección «Mercancía» con el selector del tipo y su alta rápida | `F/features/foreign-trade/components/DepositMainDataStage.vue:30-31`, `:80`, `:122`, `:203-213`, `:264`, `:430-446`, `:496` |
| Contrato | Petición `:21`; lectura `:182` | `F/features/foreign-trade/contracts/deposit-edit.ts:21`; `contracts/deposit.ts:182` |

### 1.2. Cliente y tipo desde Pendientes (RQ-234, RQ-235)

- El endpoint ya existe: `PATCH billing/deposits/{warehouseStorageId}/classification` con `{ customerId, merchandiseTypeId }`, para `BillingAccess` (`B/Wms.Api/Controllers/v1/BillingDepositsController.cs:18`, `:47`). Hoy solo lo abre el diálogo de «depósitos sin asignar» (`F/features/billing/components/PendingAssignmentsDialog.vue:164`), con `DepositClassificationDialog.vue`.
- `BA/Billing/Common/Services/DepositCustomerBillingChange.cs` (`ApplyAsync`) mueve al cliente nuevo los períodos sin factura, los de facturas anuladas sin refacturar y el abierto. Con la factura del período abierto emitida (una emitida de un período anterior no lo impide) responde 409: «La factura de almacenamiento {n} del depósito {d} está {estado}: Facturación debe anularla antes de cambiar el cliente.». **El borrador de un período ya cerrado se queda con el cliente viejo.**
- El panel dice el cliente y «Facturar a» en una línea gris de letra pequeña y no dice el tipo (`F/features/billing/components/PendingDepositPanel.vue:112-134`). La fila `PendingDepositDto` (`BA/Billing/Queries/GetPendingDeposits/GetPendingDepositsQuery.cs:72-101`) no trae el tipo, el importador ni el estado del depósito; el resumen trae el nombre del tipo, sin id (`DepositSummary.cs:38`).
- La cola lista depósitos Confirmados y Cerrados con algo pendiente, y los que piden revisión (`GetPendingDepositsHandler.cs:79-82`).

### 1.3. Cobro de la guía (RQ-237)

- `ExitGuideIssuer` arma una factura de una línea por guía (`BA/Exits/Common/ExitGuideIssuer.cs:34-65` prepara, `:70-103` emite, `:105-142` cobra) y guarda la línea en `DispatchGuide.InvoiceItemId` (`B/Wms.Domain/Entities/Warehouse/DispatchGuide.cs:14`, `:124`). La línea lleva `DispatchGuideId` (`B/Wms.Domain/Entities/Billing/InvoiceItem.cs:31`).
- `GET exits/{id}/guide/charge` devuelve un precio: el del cliente si la salida tiene uno, o el general si tiene varios (`BA/Exits/Queries/GetExitGuideChargeQuery.cs`; `B/Wms.Api/Controllers/v1/ExitsController.cs:238`). `POST exits/{id}/confirm` (`:80`) recibe `ExitConfirmRequest` (`BA/Exits/Commands/ConfirmExitCommand.cs:19-24`).
- La pantalla es `F/features/exits/components/ExitConfirmDialog.vue` (cobro en `:263-285`) con `F/components/app/AppChargeForm.vue`, que exige un destinatario (`:112`, `:134`).
- Las lecturas de Facturación pasan de la guía a **todos** sus depósitos. Con dos cobros de una misma guía, cada factura mostraría los depósitos de la otra: `InvoiceOperations.cs:116-175`, `InvoiceDeposits.cs:18-45`, `InvoiceMerge.cs:226-236`, `InvoiceServiceFilters.cs:120-131`, `GetExitGuideInvoicesQuery.cs:118-212`. Trazabilidad busca la factura solo por `InvoiceItemId`, así que vería uno solo de los cobros (`BA/Traceability/GetTraceabilityTruck.cs:714-718`).
- Ya buscan todas las facturas de la guía: anular la guía (`ReopenExitCommand.cs:63-70`), su aviso previo (`VoidImpactReader.cs:335`) y «Cambiar modo de pago» (`ChangeDispatchGuidePaymentModeCommandHandler.cs:56-125`).

### 1.4. Toneladas (RQ-238)

- `WeightRateMinimumFormulaCalculator.cs:35-39` calcula `tarifa × (kg ÷ 1000) × fracción`, sin redondear. `TieredFormulaCalculator.cs:44-51`, `:60-62` hace lo mismo y compara el límite con las toneladas con decimales.
- «¿Cómo se calculó?» guarda los kg (`LineCalculationInputs.MerchandiseWeightKg`, `B/Wms.Domain/Billing/LineCalculationDetail.cs:69`) y arma la frase en `FormulaExplanation.cs:62-67`. La guía de fórmulas tiene un ejemplo con 12,5 t (`F/features/rates/utils/formula-guide.ts:106`).

### 1.5. Cobros por servicio (RQ-239)

- `GET reports/service-charges` y `/pdf` (`B/Wms.Api/Controllers/v1/BillingReportsController.cs:20-60`), sin paginar y con un máximo de 31 días; el orden es por fecha del cobro (`BA/Reports/Queries/GetServiceCharges/ServiceChargesTable.cs:60-67`). La pantalla no ordena ni filtra por su cuenta.
- No hay columna de número ni país. El país es texto libre en `B/Wms.Domain/Entities/Logistics/Vehicle.cs:13`; las siglas existen solo en el frontend (`F/utils/countries.ts`), y `VehiclePlateTag.vue` ya sabe pintar un texto debajo de la placa (`country`).

### 1.6. Pesos en Pendientes › Báscula (RQ-242)

- Los pesos del panel salen de `InvoiceOperations.WeighbridgeAsync` (`BA/Billing/Common/Services/InvoiceOperations.cs:29-113`), que usa `EffectiveNetWeights.ForCycle` → `WeighingTotals.From`. **Con un solo pesaje y el ciclo sin completar, `WeighingTotals` devuelve los tres pesos nulos**, aunque el primero ya exista (`BA/Weighbridge/Common/Services/WeighingTotals.cs`). Por eso salen con «—».
- Ese nulo es a propósito en otros lugares: el reporte diario de báscula (`GetDailyBillingReportHandler.cs:119`, `:153-154`) y sus pruebas (`WeighingTotalsTests.cs:76`, `EffectiveNetWeightsTests.Incomplete_SingleWeighing_IsUnknown`).
- Los mismos campos se leen en `InvoiceServiceBlock.vue:53-57` (panel de Pendientes), `InvoiceOperationSection.vue:84-86` (detalle), `invoice-table/InvoiceTableExpansion.vue:361`, `:395-397` (fila de Facturas) y el Excel (`utils/invoice-export.ts:32-34`).

### 1.7. Lo que se configura después del alta rápida (RQ-259)

- **Tarifa:** crear, editar o retirar una tarifa, el reajuste anual, «Aplicar tarifa a varios» y la plantilla no recalculan nada (`BA/Agreements/Commands/AddAgreementTariff/AddAgreementTariffHandler.cs:16`; `DEC-043`). El recálculo existe y se usa al corregir un depósito: `StorageRecalculationTrigger.RecalculateAfterCorrectionAsync` (`:45-61`), que nunca revierte la operación que lo pidió. El patrón por lote es `BA/Billing/EventHandlers/WeeklyExchangeRateChangedHandler.cs`.
- **«Vigente desde»** propone hoy (`F/features/rates/utils/tariff-form.ts:46`); el período abierto usa la tarifa vigente el día en que empezó (`StorageBillingService.cs:693`), así que la tarifa nueva no le aplica.
- **«Facturar a»:** al cambiarlo, f01 (D4) deja una alerta en las facturas sin N.º SIIGO, incluidos los borradores (`InvoiceAlertWriter.AddBillToChangedAsync`, `:182-250`), llamada desde `UpsertBillingConfigurationHandler.cs:109`, `CreateRatesCustomerHandler.cs:136` y `AgreementImportService.cs:483`.
- **Ciclo, plazo y retenciones:** el ciclo se lee al renovar el período (`BillingJobService.cs:172-271`); el plazo y las retenciones, al emitir (`IssueInvoiceHandler.cs:154`). No hay nada que cambiar.
- **Cartera:** un borrador no cuenta para el bloqueo por mora (`ClientCreditBlockEvaluator.cs:45-46`); cambiarle el destinatario no bloquea ni libera a nadie.
- **Sin configuración:** `GET rates/customers` solo lista clientes con configuración o tarifas (`BA/Agreements/Queries/GetRatesCustomers/GetRatesCustomersHandler.cs`). El alta rápida del modal «Asignar cliente y tipo» crea solo el tercero (`DepositClassificationDialog.vue:85-93`). «Clientes y acuerdos» ya tiene un alta por pasos, para un tercero que existe (`F/features/rates/components/AddCustomerDialog.vue`, con `POST rates/customers`).

## 2. Decisiones

### 2.1. Del usuario (ronda única, 2026-12-21)

| # | Decisión | Palabras del usuario |
| --- | --- | --- |
| D1 | **RQ-259, punto 1 (tarifa):** al guardar una tarifa de acuerdo se recalculan en el momento los borradores del período abierto del cliente. Vale al crear, editar o retirar una tarifa, en el reajuste anual, en «Aplicar tarifa a varios» y en «Importar plantilla». Un valor ajustado a mano se descarta y se avisa, como en todo recálculo de hoy. Las emitidas no cambian. **Enmienda `DEC-043` solo para borradores del período abierto** | «Recalcular al momento (Recomendada)» (2026-12-21) |
| D2 | **RQ-259, punto 1 («Vigente desde»):** la tarifa nueva propone el inicio del período abierto más antiguo del cliente, con la nota «Desde el inicio del período abierto más antiguo». Sin período abierto, hoy. Siempre editable | «Inicio del período abierto (Recomendada)» (2026-12-21) |
| D3 | **RQ-259, punto 2 («Facturar a»):** los borradores de almacenamiento del cliente, también los de períodos cerrados sin facturar, pasan al «Facturar a» nuevo. **Precisa f01 D4:** en un borrador cambia el destinatario y no se crea la alerta; las emitidas sin N.º SIIGO no cambian y siguen con la alerta | «Sí, pasa al borrador (Recomendada)» (2026-12-21) |
| D4 | **RQ-259, punto 2 (ciclo):** el período abierto conserva su fin; el ciclo nuevo rige desde la renovación. Sin cambio de código | «Rige desde la renovación (Recomendada)» (2026-12-21) |
| D5 | **RQ-259, punto 3 (sin configuración):** (a) «Clientes y acuerdos» lista también los clientes con depósitos en Borrador o Confirmado sin configuración, con la etiqueta «Sin configuración» y su filtro; (b) el alta rápida del cliente desde Facturación pasa a ser por pasos: 1 crea el cliente, 2 su configuración, 3 importadores y retenciones | «En clientes y acuerdos (recomendados) pero adicional en la alta rapida desde facturacion hacerla por pasos, primero crea el cliente y en los pasos siguientes agrega la configuración y por ultimo los importadores y retenciones» (2026-12-21) |
| D6 | **RQ-237 (pago):** una sola forma de pago para todos los cobros. A crédito, cada cobro nace en borrador; de contado, cada uno nace pagado por su valor, con el mismo método, y sale en Pendientes como «Pagada sin N.º SIIGO» | «Una sola para todos (Recomendada)» (2026-12-21) |
| D7 | **RQ-234 (período cerrado):** el borrador de un período cerrado pasa también al cliente nuevo y a su «Facturar a», con los valores que ya tenía. No se recalcula: si la tarifa es otra, Facturación ajusta el valor en «Facturar» | «También pasa (Recomendada)» (2026-12-21) |
| D8 | **RQ-242:** no se agregan pesos a la lista. Se corrige que Bruto, Tara y Neto salgan con «—» cuando el peso existe. **Cambia la forma de AF-273 y del primer criterio de RQ-242** (que pedía tres columnas) | «El problema esque esos pesos no muestran sus valores no es mostrar mas es esos valores que salen con “-“» (2026-12-21) |

### 2.2. Cliente, tipo y panel

| # | Decisión | Fuente |
| --- | --- | --- |
| D9 | **CE deja de recibir el tipo:** `merchandiseTypeId` sale de la petición de `main-data`, de su handler y de la pantalla. Si un cliente viejo lo manda, se ignora. Los detalles de CE lo siguen devolviendo (lo leen otras pantallas), sin mostrarlo en «Datos principales» | AF-262; RQ-233 |
| D10 | **«Cambiar» abre el mismo diálogo** de los depósitos sin asignar, con el título «Cambiar cliente y tipo» y los valores actuales. Sale solo si el depósito está en Borrador o Confirmado; en uno Cerrado, la franja no trae «Cambiar» | AF-263; RQ-234 |
| D11 | **La franja reemplaza la línea gris** del encabezado del panel: Cliente, Facturar a y Tipo de mercancía, cada uno con rótulo y texto normal, con el NIT debajo en pequeño, y «Cambiar» a la derecha. Vacío: «Sin asignar» en naranja (`--p-orange-*` por tema, no un color fijo). En 375 px, los tres datos uno debajo de otro | AF-264; RQ-235; PI-05 |
| D12 | **Período cerrado (D7):** solo entran las facturas en Borrador, de período y no consolidadas. Cambian el cliente del período, el del depósito en la factura y el destinatario (`BillToLookup.RecipientForDepositAsync`). **El rechazo queda como hoy** (corregida en BE-2: el texto decía por error que hoy rechaza una emitida de cualquier período): solo lo impide la factura del período abierto, si ya está emitida o es consolidada, con el mensaje de hoy y antes de tocar nada. Una emitida de un período anterior se queda con el cliente anterior. **«Consolidada»**, aquí y en D31, es la de f01 (D10, `InvoiceCancellationPolicy`): en un grupo, con más de una operación o la vieja (`IsConsolidated`); la regla del período abierto no cambia | D7; `DEC-056`; «Dejarlo como hoy (Recomendada)» (2026-12-21) |

### 2.3. Un cobro por depósito de la guía

| # | Decisión | Fuente |
| --- | --- | --- |
| D13 | **Modelo:** la línea de la factura guarda el depósito que cobra (`invoice_items.GuideWarehouseStorageId`, nulo = una vez por la guía) y la guía guarda cómo se cobró (`dispatch_guides.ChargeMode`: `PerGuide` o `PerDeposit`). `DispatchGuide.InvoiceItemId` queda con la primera línea, como referencia. `InvoiceItem.CloneFor` copia la columna: así viaja al refacturar, unir y separar facturas | RQ-237; f01 (`InvoiceSplitter`) |
| D14 | **Valores en el servidor:** con `PerDeposit`, el API calcula cada cobro con la tarifa de guía del cliente del depósito (acuerdo o general) y lo destina a su «Facturar a». El destinatario y el total del formulario se ignoran; de él se toman la forma y el método de pago, la referencia y las notas | AF-267 |
| D15 | **Depósito con tarifa en $ 0:** la emisión se rechaza y nombra el depósito, como hoy se rechaza un total en cero. No se emite la guía a medias: todo va en la transacción de confirmar | `ExitGuideIssuer.cs:61` |
| D16 | **`PerDeposit` con un solo depósito** se rechaza (400). La pantalla no lo ofrece | RQ-237 |
| D17 | **Descripción de la línea:** `Guía de Salida {n} - Salida {n} - Depósito {n}`. La de `PerGuide` no cambia | Diseño |
| D18 | **Cada factura muestra solo su depósito:** las lecturas de §1.3 que van de la guía a sus depósitos filtran por `GuideWarehouseStorageId` cuando no es nulo. Trazabilidad lee las facturas por `DispatchGuideId` | RQ-237; `DEC-121` |
| D19 | **Pendientes distingue los cobros:** la fila de la guía suma el depósito («Depósito 2026BA00123») solo en los cobros por depósito; dos filas de la misma guía y el mismo destinatario serían iguales sin él | RQ-237 |
| D20 | **Anular la guía** actúa sobre todos sus cobros: decide factura por factura con `InvoiceCancellationPolicy` (f01), sin reglas nuevas. **«Cambiar modo de pago» no se toca:** f08 planea retirarlo de la guía ya emitida (decisión del usuario en su ronda del 2026-12-21, según avisó la sesión que planifica f08; ese plan aún no está aprobado). f07 no lo adapta, no lo retira y no le agrega pruebas; mientras exista, su código ya cambia todas las facturas de la guía o ninguna | f01; aviso de f08 |

### 2.4. Toneladas

| # | Decisión | Fuente |
| --- | --- | --- |
| D21 | **Clase pura `BilledTonnage`:** `kg ÷ 1000 × fracción`, redondeo al entero más cercano con la mitad hacia arriba; si el resultado sin redondear es mayor que 0 y redondea a 0, 1; con 0, 0. La usan la tarifa con mínimo y la de tramos **solo con unidad en toneladas**. En kilos no cambia nada | AF-268; AF-283 |
| D22 | **El detalle guarda las toneladas cobradas** en un campo nuevo y nulo de `LineCalculationInputs` (`BilledTons`; es jsonb, sin migración). Las líneas ya guardadas quedan sin él y su detalle se ve como hoy | RQ-238; `DEC-117` |
| D23 | **Los borradores no se recalculan por esta regla:** cada uno la toma en su próximo recálculo | M-206 |

### 2.5. Cobros por servicio

| # | Decisión | Fuente |
| --- | --- | --- |
| D24 | **«N.º»** es la posición de la fila (1..n) en el orden que ya devuelve el API; no se guarda ni viaja. Las tres salidas usan el mismo orden | RQ-239 |
| D25 | **Sigla en el servidor:** una tabla pura país → sigla ISO en BE (la necesita el PDF), con los mismos países de `F/utils/countries.ts`, sin distinguir mayúsculas ni tildes. Fuera del catálogo, «Otro» o vacío: nada (S11). **Precisión del usuario (2026-12-22, O-1 del informe):** también se reconoce la sigla ya guardada («COL»). El API manda `vehicleCountryCode`; la pantalla la pinta debajo de la placa y el Excel, en la celda de la placa con un salto de línea | AF-272; S11 |

### 2.6. Pesos de báscula en Facturación

| # | Decisión | Fuente |
| --- | --- | --- |
| D26 | **Regla pura solo para Facturación:** con el ciclo sin completar y un pesaje, ese peso va en Bruto o en Tara según su tipo; lo demás queda nulo. `WeighingTotals` y `EffectiveNetWeights` no cambian (los usa el reporte diario). El arreglo llega a Pendientes, Facturas, el detalle y el Excel, porque leen lo mismo | D8 |
| D27 | **«Falta 2.º pesaje»** va en el panel, junto a los pesos, para explicar el «—» que queda. Es un dato del API (`awaitingSecondWeighing`), no una deducción de la pantalla. Sigue saliendo «—» solo lo que no se conoce: el segundo peso sin tomar, o la tara de un ciclo de un pesaje sin peso de mercancía declarado | D8; RQ-242 (2.º) |

### 2.7. Tarifa y configuración después del alta

| # | Decisión | Fuente |
| --- | --- | --- |
| D28 | **Evento después de guardar:** cada comando de D1 publica `AgreementTariffsChanged` (cliente y tarifas que cambiaron, antes y después) cuando ya confirmó su transacción. El handler busca los depósitos y llama a `RecalculateAfterCorrectionAsync` con el motivo «el cambio de la tarifa del cliente». Si un recálculo falla, se registra y se avisa: la tarifa queda guardada | D1; `DEC-022`; patrón de la tasa semanal |
| D29 | **Solo los borradores a los que les cambia la tarifa** (regla pura `TariffRecalculationRules`): período abierto con factura en Borrador; inicio del período dentro de la vigencia anterior o nueva; servicio de almacenamiento o su complementario; y tipo de mercancía, perecedero y modalidad que calzan con la tarifa. Así un ajuste a mano no se pierde por una tarifa que no lo toca. Retirar una tarifa vigente la termina hoy y no cambia períodos que empezaron antes | D1; `AgreementTariffTimeline.PlanRetire` (`:92-111`) |
| D30 | **«Vigente desde» (D2)** sale de `oldestOpenPeriodStart`, un dato nuevo de `GET rates/customers`. Solo en la tarifa nueva de un cliente: «Aplicar tarifa a varios» y la plantilla abarcan varios clientes y siguen igual | D2 |
| D31 | **«Facturar a» (D3)** se aplica en los tres lugares que hoy crean la alerta, en la misma transacción. El destinatario se vuelve a calcular con las reglas de `DEC-109`. Uno que se había cambiado a mano en el borrador también pasa al nuevo | D3 |
| D32 | **«Clientes y acuerdos»:** columna «Configuración», después de «Importadores», con «Sin configuración» (ámbar) o «Configurado» (atenuado) y filtro con las dos opciones. Sale el icono de la celda del Ciclo, que decía lo mismo | D5a; PI-04, PI-07 |
| D33 | **Alta por pasos:** `AddCustomerDialog` gana un modo de alta cuyo paso 1 es el formulario del tercero (los mismos campos y validaciones de `StakeholderQuickDialog`). «Continuar» crea el cliente; los pasos 2 y 3 y `POST rates/customers` son los de hoy. Sin endpoint nuevo | D5b |
| D34 | **Salir a medias:** al cerrar en el paso 2 o 3, el cliente ya existe, queda elegido en «Asignar cliente y tipo» y sale en «Clientes y acuerdos» como «Sin configuración» en cuanto se asigna. El paso 1 no se repite: el paso 2 no tiene «Atrás». Si el documento ya estaba registrado y ese cliente ya tiene configuración, queda elegido y el diálogo se cierra | D5; PI-11 |

### 2.8. Patrones de interfaz por pantalla

| Pantalla | Reglas | Excepciones |
| --- | --- | --- |
| Panel del depósito en Pendientes | PI-04, PI-05, PI-07, PI-20, PI-21; responsivo a 375 px | — |
| Diálogo «Cambiar cliente y tipo» | PI-20 (contexto en el encabezado), PI-22, PI-34 (sugerencia de hoy) | — |
| Alta del cliente por pasos | PI-11, PI-17, PI-20, PI-22; copia `AddCustomerDialog` (PI-32) | PI-22, «formulario corto»: son tres pasos por D5 |
| Emitir guía | PI-17, PI-28, PI-32; los radios copian los del firmante | PI-28: con «Uno por cada depósito» el cobro no pide destinatario (D14) |
| Pesos en Pendientes, Facturas y detalle | PI-05, PI-07, PI-30 | — |
| Clientes y acuerdos | PI-04, PI-07; `DEC-111` (filtros en la columna) | — |
| Nueva tarifa | PI-20 | PI-34: la fecha se llena sola, como hoy (D2) |
| Cobros por servicio | PI-04, PI-06, PI-30 | PI-06: bajo la placa, la sigla y no el nombre del país (AF-272); solo en este reporte |
| Datos principales (CE) | PI-17, PI-21 | — |

## 3. Contrato

### 3.1. Índice

| ID | Endpoint | Cambio | Fase |
| --- | --- | --- | --- |
| C12-F07-01 | `GET exits/{id}/guide/charge` | Modificado: suma los cobros por depósito (D14) | BE-1 |
| C12-F07-02 | `POST exits/{id}/confirm` | Modificado: `chargeMode` (D13 a D17) | BE-1 |
| C12-F07-03 | `GET billing/pending/other-services` | Modificado: `chargedDeposit` (D19) | BE-1 |
| C12-F07-04 | `GET billing/pending-deposits` | Modificado: estado, tipo e importador del depósito (D10, D11) | BE-2 |
| C12-F07-05 | `PATCH billing/deposits/{warehouseStorageId}/classification` | Modificado: también los borradores de períodos cerrados (D7, D12) | BE-2 |
| C12-F07-06 | `GET rates/customers` | Modificado: clientes sin configuración, filtro y `oldestOpenPeriodStart` (D5a, D30) | BE-2 |
| C12-F07-07 | `PUT billing/configurations/{stakeholderId}`, `POST rates/customers`, `POST rates/agreements/import` | Efecto: «Facturar a» pasa al borrador (D3, D31) | BE-2 |
| C12-F07-08 | Tarifas de acuerdo (siete comandos) | Efecto: recalculan los borradores del período abierto (D1, D28, D29) | BE-2 |
| C12-F07-09 | `PUT foreign-trade/warehouse-storages/{id}/main-data` | Modificado: sale `merchandiseTypeId` (D9) | BE-3 |
| C12-F07-10 | `GET reports/service-charges` y `/pdf` | Modificado: `vehicleCountryCode`; PDF con «N.º» y sigla (D24, D25) | BE-3 |
| C12-F07-11 | `GET billing/invoices/weighbridge`, `GET billing/invoices/{id}` | Modificado: pesos del primer pesaje y `awaitingSecondWeighing` (D26, D27) | BE-3 |
| C12-F07-12 | `GET billing/invoices/{id}/issue-draft`, `GET billing/invoices/{id}` | Modificado: `billedTons` en el detalle del cálculo (D22) | BE-3 |

Ningún endpoint nuevo ni retirado, y ninguna política cambia.

### 3.2. Fichas

**C12-F07-01 · GET exits/{id}/guide/charge (modificado)**
- **Política:** `ForeignTradeAccess` (sin cambio).
- **Qué cambia:** suma `deposits`, un cobro por depósito de la salida, en el orden de sus números. Con un solo depósito trae uno. Los demás campos son los de hoy y describen el cobro de «Una vez por la guía».
- **Respuesta:**
  ```jsonc
  {
    "customerId": null, "customerName": null, "priceSource": "General",
    "unitPrice": 15000, "taxRate": 19, "taxAmount": 2850, "totalAmount": 17850, "signer": { /* igual */ },
    "deposits": [
      {
        "warehouseStorageId": "…", "warehouseStorageNumber": "2026BA00123",
        "customer": { "id": "…", "name": "Cliente QA F07 Uno", "idNumber": "900000001" },
        "billTo":   { "id": "…", "name": "Agencia QA F07", "idNumber": "900000009" },
        "priceSource": "Agreement", "unitPrice": 12000, "taxRate": 19, "taxAmount": 2280, "totalAmount": 14280
      }
    ]
  }
  ```
- **Errores:** los de hoy.

**C12-F07-02 · POST exits/{id}/confirm (modificado)**
- **Política:** `ForeignTradeAccess` (sin cambio).
- **Qué cambia:** `chargeMode` opcional, `"PerGuide"` por omisión. Con `"PerDeposit"`, nace una factura por depósito (D14). La respuesta no cambia: la guía conserva como `invoiceId` el del primer cobro.
- **Petición:**
  ```jsonc
  {
    "departureDatetime": "…", "signerType": "Driver",
    "chargeMode": "PerDeposit",
    "billing": { "paymentMode": "PendingBilling", "paymentMethod": null, "referenceNumber": null, "notes": null }
  }
  ```
  Con `PerDeposit`, `recipientMode`, `customerId`, `unregisteredRecipient` y `totalAmount` pueden faltar y se ignoran; con `PerGuide` se exigen como hoy.
- **Errores nuevos (400):**
  - «El cobro por depósito necesita dos o más depósitos en la salida.» (D16)
  - «El depósito {n} no tiene un cliente asociado válido.»
  - «El cobro de la guía del depósito {n} debe ser mayor a cero.» (D15)
  - «El cobro de la guía no es válido.» (otro valor de `chargeMode`)

  Siguen «Indique el cobro de la guía.» y el bloqueo por mora, que ya revisa a cada cliente de la salida.

**C12-F07-03 · GET billing/pending/other-services (modificado)**
- **Política:** `BillingAccess`.
- **Qué cambia:** cada fila suma `"chargedDeposit": "2026BA00123" | null`, con valor solo en los cobros por depósito de una guía (D19). La búsqueda y el filtro de cliente encuentran el cobro por **su** depósito, no por los demás de la guía (D18).

**C12-F07-04 · GET billing/pending-deposits (modificado)**
- **Política:** `BillingAccess`.
- **Qué cambia:** cada fila suma:
  ```jsonc
  {
    "status": "Confirmed",                                          // "Draft" | "Confirmed" | "Closed" | "Cancelled"
    "importer": { "id": "…", "name": "…", "idNumber": "…" },        // o el exportador; null sin dato
    "merchandiseType": { "id": "…", "name": "…", "isPerishable": false } // null sin tipo
  }
  ```
  Filtros, orden y paginación no cambian. `"Cancelled"` sale en un depósito anulado cuya factura pide revisión (f01 D28); como en uno Cerrado, la franja no trae «Cambiar» (D10).

**C12-F07-05 · PATCH billing/deposits/{warehouseStorageId}/classification (modificado)**
- **Política:** `BillingAccess`. Petición y respuesta, las de hoy.
- **Qué cambia:** al cambiar el cliente, los borradores de períodos cerrados pasan al cliente nuevo y a su «Facturar a», sin recalcular (D7, D12). El abierto sigue como hoy: pasa y se recalcula.
- **Errores:** los de hoy, con el 409 de la factura emitida del período abierto (D12). Una emitida de un período anterior no impide el cambio y conserva su cliente.

**C12-F07-06 · GET rates/customers (modificado)**
- **Política:** `BillingAccess`.
- **Qué cambia:**
  - Lista también los clientes de depósitos en Borrador o Confirmado sin configuración ni tarifas, con `hasConfiguration: false` y los valores por omisión, como los que ya salen así.
  - Filtro nuevo `hasConfiguration=true|false`.
  - Dato nuevo `"oldestOpenPeriodStart": "2026-12-10" | null`: el inicio (día en Colombia) del período abierto más antiguo de los depósitos del cliente.

**C12-F07-07 · «Facturar a» al borrador (efecto)**
- `PUT billing/configurations/{stakeholderId}`, `POST rates/customers` y `POST rates/agreements/import`. Petición, respuesta, política y errores no cambian.
- **Qué cambia:** dentro de la misma transacción, los borradores de período no consolidados de los depósitos a los que les cambia el «Facturar a» toman el nuevo destinatario, sin alerta. Las demás facturas sin N.º SIIGO reciben la alerta de f01.

**C12-F07-08 · Tarifas de acuerdo (efecto)**
- `rates/agreements`: `POST {customerId}/tariffs`, `PUT` y `DELETE` de una tarifa, `POST {customerId}/adjustment`, `POST adjustment`, `POST bulk-tariff` y `POST import`. Petición, respuesta, política y errores no cambian.
- **Qué cambia:** después de guardar, se recalculan los borradores que cumplen D29. Lo que se descartó o no se pudo recalcular llega por las notificaciones de siempre.

**C12-F07-09 · PUT foreign-trade/warehouse-storages/{id}/main-data (modificado)**
- **Política:** sin cambio. Sale `merchandiseTypeId` de la petición; si llega, se ignora. El depósito conserva su tipo.

**C12-F07-10 · GET reports/service-charges y /pdf (modificado)**
- **Política y petición:** sin cambio.
- **Qué cambia:** cada fila suma `"vehicleCountryCode": "COL" | null`. El PDF empieza con «N.º» y pinta la sigla bajo la placa.

**C12-F07-11 · Pesos de báscula en Facturación (modificado)**
- **Política:** sin cambio. En la fila de Facturas y en `operation` de tipo `Weighbridge`:
  ```jsonc
  { "grossWeightKg": 32000, "tareWeightKg": null, "netWeightKg": null, "awaitingSecondWeighing": true }
  ```

**C12-F07-12 · Detalle del cálculo (modificado)**
- **Política:** sin cambio. `calculation.inputs` suma `"billedTons": 33 | null`. Es nulo en las fórmulas que no cobran por tonelada y en las líneas guardadas antes de f07. La frase dice, por ejemplo: «Se cobró $ 8.000 por tonelada sobre 32.500 kg (33 t).».

### 3.3. Esquemas Zod (frontend)

Los campos nuevos van obligatorios en el esquema, sin `.optional()`: los dos repos salen juntos en el L3.

```ts
// F/features/exits/contracts/exit-charge.ts
const chargePartySchema = z.object({ id: guidSchema, name: z.string(), idNumber: z.string() });
export const exitGuideDepositChargeSchema = z.object({
  warehouseStorageId: guidSchema,
  warehouseStorageNumber: z.string(),
  customer: chargePartySchema,
  billTo: chargePartySchema,
  priceSource: z.enum(["Agreement", "General"]),
  unitPrice: z.number().min(0),
  taxRate: z.number().min(0),
  taxAmount: z.number().min(0),
  totalAmount: z.number().min(0),
});
// exitGuideChargeSchema suma: deposits: z.array(exitGuideDepositChargeSchema)

// F/features/exits/contracts/exit.ts
export const guideChargeModeSchema = z.enum(["PerGuide", "PerDeposit"]);
export const perDepositBillingSchema = z.object({
  paymentMode: paymentModeSchema,
  paymentMethod: paymentMethodSchema.nullable(),
  referenceNumber: z.string().nullable(),
  notes: z.string().nullable(),
});
// exitConfirmSchema: chargeMode: guideChargeModeSchema y
// billing: z.union([billingRecipientInputSchema, perDepositBillingSchema]).nullable()

// F/features/billing/contracts/pending.ts → otherServicePendingRowSchema
//   chargedDeposit: z.string().nullable()
// F/features/billing/contracts/pending-deposit.ts → pendingDepositSchema
//   status: z.enum(["Draft", "Confirmed", "Closed", "Cancelled"]), importer: stakeholderRefSchema.nullable(),
//   merchandiseType: merchandiseTypeRefSchema.nullable()
// F/features/billing/contracts/invoice.ts → weighbridgeInvoiceRowSchema y la operación «Weighbridge»
//   awaitingSecondWeighing: z.boolean()
// F/features/billing/contracts/invoice-issue.ts → lineCalculationSchema.inputs
//   billedTons: z.number().nullable()
// F/features/billing/contracts/billing-report.ts → fila de Cobros por servicio
//   vehicleCountryCode: z.string().length(3).nullable()
// F/features/rates/contracts/customer-agreement.ts
//   customerAgreementListItemSchema: oldestOpenPeriodStart: dateOnlySchema.nullable()
//   customerAgreementListQuerySchema: hasConfiguration: z.boolean().optional()
// F/features/foreign-trade/contracts/deposit-edit.ts → sale merchandiseTypeId
```

Si el orden de la unión de `billing` deja pasar un cobro «por la guía» sin destinatario, FE-1 usa una unión discriminada por `chargeMode`: con `PerGuide`, el destinatario es obligatorio.

## 4. Archivos que se tocan

### 4.1. Backend

| Archivo | Qué | Fase |
| --- | --- | --- |
| `B/Wms.Domain/Enums/GuideChargeMode.cs` (nuevo); `B/Wms.Domain/Entities/Warehouse/DispatchGuide.cs`; `B/Wms.Domain/Entities/Billing/InvoiceItem.cs:31`, `:130-184`, `:202-219` | D13 | BE-1 |
| `B/Wms.Infrastructure/Persistence/Configurations/Warehouse/DispatchGuideConfiguration.cs`, `Billing/InvoiceItemConfiguration.cs`; migración `AddGuideChargePerDeposit` | §5 | BE-1 |
| `BA/Exits/Common/ExitGuideIssuer.cs`, `BA/Exits/Commands/ConfirmExitCommand.cs:19-24` y su validador, `BA/Exits/Queries/GetExitGuideChargeQuery.cs`; regla pura nueva junto a `ExitGuideChargeRules.cs` | C12-F07-01 y 02 | BE-1 |
| `BA/Billing/Common/Services/InvoiceOperations.cs:116-175`, `InvoiceDeposits.cs:18-45`, `InvoiceMerge.cs:226-236`, `InvoiceServiceFilters.cs:120-131`; `BA/Billing/Queries/GetExitGuideInvoices/GetExitGuideInvoicesQuery.cs:118-212`; `BA/Traceability/GetTraceabilityTruck.cs:714-718` | D18 | BE-1 |
| `BA/Billing/Common/Services/PendingServiceRows.cs` y el DTO de la fila | C12-F07-03 | BE-1 |
| `BA/Billing/Queries/GetPendingDeposits/GetPendingDepositsQuery.cs:72-101`, `GetPendingDepositsHandler.cs` | C12-F07-04 | BE-2 |
| `BA/Billing/Common/Services/DepositCustomerBillingChange.cs` | D7, D12 | BE-2 |
| `BA/Agreements/Queries/GetRatesCustomers/` (consulta, handler y DTO) | C12-F07-06 | BE-2 |
| `BA/Billing/Common/Services/InvoiceAlertWriter.cs:182-250` y sus tres llamadas (§1.7); servicio nuevo para pasar el destinatario al borrador | D3, D31 | BE-2 |
| `BA/Agreements/Common/`: evento `AgreementTariffsChanged` y regla `TariffRecalculationRules` (nuevos); `BA/Billing/EventHandlers/AgreementTariffsChangedHandler.cs` (nuevo) | D28, D29 | BE-2 |
| `BA/Agreements/Commands/{AddAgreementTariff,UpdateAgreementTariff,RetireAgreementTariff,ApplyTariffAdjustment,BulkTariffAdjustment,BulkTariff}/` y `BA/Agreements/Import/AgreementImportService.cs:470-492` | Publican el evento; se corrigen los comentarios que dicen que no recalcula | BE-2 |
| `BA/Billing/Calculators/BilledTonnage.cs` (nuevo), `WeightRateMinimumFormulaCalculator.cs:35-39`, `TieredFormulaCalculator.cs:44-62`, `FormulaExplanation.cs:62-67` y `ExplainTiered`; `BA/Billing/Common/Services/StorageCalculationDetails.cs`; `B/Wms.Domain/Billing/LineCalculationDetail.cs:56-74` y el DTO de lectura | D21, D22 | BE-3 |
| `BA/Reports/Common/VehicleCountryCodes.cs` (nuevo); `BA/Reports/Common/DTOs/ServiceChargesDtos.cs`; `BA/Reports/Queries/GetServiceCharges/GetServiceChargesQuery.cs`; `BA/Reports/Pdf/ServiceChargesPdfService.cs:113-134`; el país en los tres DTO de operación (`InvoiceOperations.cs:42`, `:135`, `:193-195`) | D24, D25 | BE-3 |
| `BA/Billing/Common/Services/InvoiceOperations.cs:86`, `:105-106`; regla pura nueva; `InvoiceTabDtos.cs:80-94`, `:161-175`; `GetWeighbridgeInvoicesQuery.cs:224-240` | D26, D27 | BE-3 |
| `BA/ForeignTrade/Commands/UpdateDepositMainData/UpdateDepositMainDataCommand.cs:30-44`, `UpdateDepositMainDataHandler.cs:80-83`, `:142-146` | D9 | BE-3 |

No se tocan `WmsPolicyRoles.cs`, `WeighingTotals.cs`, `EffectiveNetWeights.cs`, `BillingJobService.cs` ni la semilla de fórmulas (`SeedDataExtensions.cs:568-610`): el esquema de las dos fórmulas no cambia.

### 4.2. Frontend

| Archivo | Qué | Fase |
| --- | --- | --- |
| `F/features/exits/contracts/{exit-charge,exit}.ts`; `F/features/exits/components/ExitConfirmDialog.vue:115`, `:228-285`; `GuideDepositCharges.vue` (nuevo: la lista de cobros por depósito) | RQ-237 | FE-1 |
| `F/components/app/AppChargeForm.vue` | Modo sin destinatario, con el total de la lista; el modo de hoy no cambia para Báscula ni Montacargas | FE-1 |
| `F/features/billing/contracts/{pending,pending-deposit,invoice}.ts` | §3.3 | FE-1 |
| `F/features/billing/components/PendingDepositPanel.vue:112-134`; `DepositPartyStrip.vue` (nuevo) | RQ-235, D11 | FE-1 |
| `F/features/billing/components/DepositClassificationDialog.vue:38`, título y subtítulo; `PendingDepositsTab.vue:217` | RQ-234, D10 | FE-1 |
| `F/features/billing/components/OtherServicesPendingTab.vue:171-181` | «Depósito …» en los cobros por depósito (D19) | FE-1 |
| `F/features/billing/components/{InvoiceServiceBlock,InvoiceOperationSection}.vue`, `invoice-table/InvoiceTableExpansion.vue:395-397` | «Falta 2.º pesaje» (D27) | FE-1 |
| `F/features/rates/contracts/customer-agreement.ts`; `F/pages/rates/agreements/index.vue:89`, `:281-286` y sus columnas | D32 | FE-2 |
| `F/features/rates/utils/tariff-form.ts:42-46`; `TariffForm.vue`, `TariffFormBody.vue:296-310`, `CustomerTariffsBlock.vue:77`, `:236` | D2, D30 | FE-2 |
| `F/features/rates/components/AddCustomerDialog.vue`; `F/features/stakeholders/components/StakeholderQuickDialog.vue` (sus campos pasan a un componente compartido); `DepositClassificationDialog.vue:85-93` | D33, D34 | FE-2 |
| `F/features/billing/contracts/invoice-issue.ts:26-38`; `F/features/billing/utils/line-calculation.ts`; `F/features/rates/utils/formula-guide.ts:106`, `:117` | «Toneladas cobradas» y los ejemplos con toneladas enteras (D21, D22) | FE-2 |
| `F/features/billing/contracts/billing-report.ts`; `F/features/billing/components/ServiceChargesTable.vue`; `F/features/billing/utils/billing-report-export.ts` | D24, D25 | FE-2 |
| `F/features/foreign-trade/components/DepositMainDataStage.vue` (§1.1); `contracts/deposit-edit.ts:21` | D9 | FE-2 |
| Mutaciones de tarifas y de configuración (`F/features/rates/composables/{rates,customer-agreement}.queries.ts`) | Invalidan también `["billing"]` | I |
| Peticiones que cambian: `exits` (confirmar), filtro de `rates/customers` | Conexión con el API real | I |

### 4.3. Docs (fase I)

- `D/planes/sprint-12/f07-facturacion-cobros/informe-qa-s12-f07-facturacion-cobros-AAAA-MM-DD.md` y `evidencias/`.
- Este plan: registro de ejecución (§14).
- No se tocan el plan maestro, el `README.md` del sprint, `contexto/estado.md`, `contexto/decisiones.md`, `contexto/patrones-de-interfaz.md` ni el análisis: los actualiza la sesión que orquesta al fusionar, con lo que dejan D1 (`DEC-043`), D3 (f01 D4), D5 (PI-22) y D8 (AF-273, RQ-242).

## 5. Esquema y migraciones

Una migración, `AddGuideChargePerDeposit`, en BE-1. La última hoy es `20261221183414_SystemLocationPatioV`.

| Tabla | Cambio |
| --- | --- |
| `invoice_items` | `GuideWarehouseStorageId uuid NULL`, llave foránea a `warehouse_storages` con `Restrict`, e índice |
| `dispatch_guides` | `ChargeMode varchar(20) NOT NULL DEFAULT 'PerGuide'` |

- Aditiva: las guías y las líneas de hoy quedan como «una vez por la guía», que es lo que son. Sin relleno.
- `Down` quita las dos columnas; con cobros por depósito ya creados, sus líneas quedarían sin su depósito.
- `has-pending-model-changes` limpio al cerrar cada fase. BE-2 y BE-3 no cambian el esquema (`BilledTons` va en jsonb).

## 6. Pruebas

| Proyecto | Prueba (nueva o ajustada) | Escenario | Fase |
| --- | --- | --- | --- |
| `Wms.Tests` | `Exits/ExitGuideChargeRulesTests` (ajustada) | Cobros por depósito: orden, total, depósito en $ 0 (nombra el depósito), un solo depósito rechazado | BE-1 |
| `Wms.IntegrationTests` | `Exits/ExitGuidePerDepositChargeTests` (nueva) | Tres depósitos de dos clientes, uno con acuerdo de guía y «Facturar a» propio: `charge` trae los tres; `confirm` con `PerDeposit` deja tres facturas con su tarifa, su destinatario y su depósito en la línea; a crédito, en borrador; de contado, pagadas con el mismo método. `PerGuide` y sin `chargeMode`: una factura, igual a hoy. Errores de C12-F07-02 sin guía emitida ni stock movido | BE-1 |
| `Wms.IntegrationTests` | La misma, lecturas | Cada factura muestra solo su depósito en Pendientes, en la pestaña de Guías (también al filtrar y buscar por depósito, documento y mercancía), en el detalle, en Cobros por servicio y al unir; Trazabilidad trae las tres | BE-1 |
| `Wms.IntegrationTests` | La misma, efectos | Anular la guía: se anulan los borradores y la facturada pasa a revisión; dos cobros de la guía unidos en una factura cuentan como una operación; refacturar y separar conservan el depósito de la línea | BE-1 |
| `Wms.IntegrationTests` | `Exits/ExitGuideChargeTests`, `GoodsExitFlowTests`, `ExitGuideSignerTests`; `ForeignTrade/{GuidePaymentModeChange,SingleRecipientGuide}Tests` (existentes) | Siguen verdes sin cambiar lo que comprueban | BE-1 |
| `Wms.IntegrationTests` | `Billing/DepositClassificationTests` (ajustada) | Borrador de un período cerrado: pasa al cliente nuevo y a su «Facturar a» con el mismo total; con una emitida de un período anterior, el cambio se permite y ella conserva su cliente; con la del período abierto emitida, 409 y nada cambia; consolidada, igual a hoy | BE-2 |
| `Wms.IntegrationTests` | `Billing/F08/PendingDepositsTests` (ajustada) | La fila trae estado, importador y tipo; nulos cuando faltan | BE-2 |
| `Wms.Tests` | `Agreements/TariffRecalculationRulesTests` (nueva) | Inicio del período en la vigencia nueva, en la anterior, antes y después; otro servicio; otro tipo, perecedero o modalidad; tarifa retirada hoy; tarifa programada borrada; servicio complementario | BE-2 |
| `Wms.IntegrationTests` | `Billing/TariffChangeRecalculationTests` (nueva) | Cliente de alta rápida con borrador en tarifa base: al crear la tarifa desde el inicio del período, el borrador la toma y su detalle dice «acuerdo»; con «hoy», no cambia. Editar, reajuste anual, varios e importar: igual. Emitida: no cambia. Valor ajustado a mano: se descarta y se avisa; con una tarifa que no lo toca, se conserva. Fallo del recálculo: la tarifa queda guardada | BE-2 |
| `Wms.IntegrationTests` | `Billing/{BillToInvoice,InvoiceAlerts,BillingConfiguration,RatesCustomerCreate,AgreementImport}Tests` (ajustadas) | El borrador toma el «Facturar a» nuevo y no recibe alerta; la emitida sin N.º SIIGO, con alerta y sin cambio; excepción por importador: solo sus depósitos. Cambiar el ciclo no mueve el fin del período abierto | BE-2 |
| `Wms.IntegrationTests` | `Billing/RatesCustomersTests` (ajustada) | Sale el cliente de un depósito en Borrador sin configuración; no sale el de uno Cerrado o Anulado; `hasConfiguration` filtra; `oldestOpenPeriodStart` con dos períodos abiertos y sin ninguno | BE-2 |
| `Wms.Tests` | `Billing/Calculators/BilledTonnageTests` (nueva) y las dos de fórmulas (ajustadas) | 32,2 → 32; 32,5 → 33; 0,4 → 1; 0 → 0; prorrateo antes del redondeo (65 t al 50 % → 33); límite de tramos con 10,4 t (10, tarifa 1) y 10,5 t (11, tarifa 2); en kilos, sin redondeo; mínimo que sigue mandando | BE-3 |
| `Wms.Tests` | `Billing/{FormulaExplanation,StorageCalculationDetails}Tests` (ajustadas); `Services/FormulaPricingTests` | La frase con kg y toneladas; `BilledTons` solo en fórmulas por tonelada; umbral y demás, sin cambio | BE-3 |
| `Wms.IntegrationTests` | `Billing/{StorageFormulasBilling,MigratedStorageWeightBilling,LineCalculationDetail,AgreementImportModels,TariffModels}Tests` (ajustadas donde cobran por tonelada) | Montos con toneladas enteras; el detalle devuelve `billedTons` | BE-3 |
| `Wms.Tests` | `Reports/VehicleCountryCodesTests` (nueva); `Reports/ServiceChargesTableTests` (ajustada) | Los 20 países con sigla; tildes y mayúsculas; «Otro», vacío y desconocido: nulo | BE-3 |
| `Wms.IntegrationTests` | `Billing/F08/ServiceChargesReportTests` (ajustada) | `vehicleCountryCode` en los tres servicios; el PDF se genera | BE-3 |
| `Wms.Tests` | Regla de pesos de Facturación (nueva, `Billing/`) | Un pesaje bruto; uno de tara; dos pesajes; ciclo completo de un pesaje con y sin mercancía; `awaitingSecondWeighing` en cada caso | BE-3 |
| `Wms.IntegrationTests` | `Billing/F08/InvoiceTabListsTests` y `InvoiceTableListsTests` (ajustadas) | Con un pesaje sale su peso; el reporte diario de báscula no cambia (`WeighingTotalsTests`, `EffectiveNetWeightsTests` y `EffectiveNetWeightTests` siguen verdes) | BE-3 |
| `Wms.IntegrationTests` | `ForeignTrade/DepositMainDataTests` y `DepositEditScenario` (ajustadas) | Guardar no cambia el tipo; un `merchandiseTypeId` en el cuerpo se ignora | BE-3 |
| Vitest | `FT/components/exits/ExitConfirmDialog.spec.ts`, `FT/unit/exits/exit-form.spec.ts` | Un depósito: sin la opción. Dos: aparece, con «Una vez por la guía» elegida; al pasar a «Uno por cada depósito» sale la lista, sin destinatario, y el botón suma los cobros; lo digitado se conserva al volver | FE-1 |
| Vitest | `FT/unit/components/AppChargeForm.spec.ts` (ajustado) | Modo sin destinatario: no lo pide ni lo valida, y el total es el de la lista; el modo de hoy, igual | FE-1 |
| Vitest | `FT/components/billing/pending-page.spec.ts` y un spec de la franja | Los tres datos con rótulo; «Sin asignar»; «Cambiar» solo en Borrador y Confirmado; «Depósito …» solo en cobros por depósito; «Falta 2.º pesaje» | FE-1 |
| Vitest | `FT/components/billing/{DepositClassificationDialog,PendingAssignmentsDialog}.spec.ts` | Los dos títulos; valores actuales cargados | FE-1 |
| Vitest | `FT/components/rates/{AddCustomerDialog,TariffForm,CustomerTariffsBlock}.spec.ts`; `FT/components/stakeholders/StakeholderQuickDialog.spec.ts` | Modo de alta: crea en el paso 1, no vuelve a él, cerrar deja el cliente elegido, documento ya registrado; el modo de hoy no cambia. «Vigente desde» con y sin período abierto, y al editar | FE-2 |
| Vitest | `FT/components/billing/{invoice-line-calculation,service-charges-table}.spec.ts`; `FT/unit/billing/{line-calculation,billing-report-export}.spec.ts`; `FT/unit/rates/{formula-guide,formula-simulator}.spec.ts` | «Toneladas cobradas» solo si viene; «N.º» y sigla en pantalla y Excel; ejemplos con toneladas enteras | FE-2 |
| Vitest | `FT/components/foreign-trade/DepositMainDataStage.spec.ts`; `FT/unit/foreign-trade/merchandise-type-optional.spec.ts` | Sin sección «Mercancía» ni tipo en la petición | FE-2 |
| Vitest | Guardias `FT/unit/guards/` | Siempre | FE-1, FE-2, I |

Las pruebas de componentes de Facturación simulan `F/features/warehouse/services/location.source.ts` (FE `9a57ffa4`): los specs nuevos de esa carpeta también.

**Filtros de cada fase (§6.1 y §6.2 del plan maestro):**
- BE-1: `dotnet test Wms.Tests --filter "FullyQualifiedName~Exits|FullyQualifiedName~InvoiceSplitter|FullyQualifiedName~InvoiceMerge|FullyQualifiedName~OperationInvoiceShare|FullyQualifiedName~InvoiceCancellationPolicy"` y `dotnet test Wms.IntegrationTests --filter "FullyQualifiedName~Exits|FullyQualifiedName~Guide|FullyQualifiedName~InvoiceMerge|FullyQualifiedName~InvoiceTab|FullyQualifiedName~InvoiceAlerts|FullyQualifiedName~Traceability"`.
- BE-2: `dotnet test Wms.Tests --filter "FullyQualifiedName~Agreements|FullyQualifiedName~InvoiceAlertRules|FullyQualifiedName~BillTo|FullyQualifiedName~CustomerChangeBillingRules"` y `dotnet test Wms.IntegrationTests --filter "FullyQualifiedName~DepositClassification|FullyQualifiedName~PendingDeposit|FullyQualifiedName~Tariff|FullyQualifiedName~Rates|FullyQualifiedName~BillTo|FullyQualifiedName~InvoiceAlerts|FullyQualifiedName~BillingConfiguration|FullyQualifiedName~AgreementImport|FullyQualifiedName~StorageRecalculation"`.
- BE-3: `dotnet test Wms.Tests --filter "FullyQualifiedName~Billing|FullyQualifiedName~Reports|FullyQualifiedName~Weighing|FullyQualifiedName~EffectiveNet|FullyQualifiedName~NumberCulture"` y `dotnet test Wms.IntegrationTests --filter "FullyQualifiedName~StorageFormulas|FullyQualifiedName~MigratedStorageWeight|FullyQualifiedName~LineCalculation|FullyQualifiedName~Models|FullyQualifiedName~ServiceCharges|FullyQualifiedName~EffectiveNetWeight|FullyQualifiedName~InvoiceTab|FullyQualifiedName~MainData"`.
- FE-1: `yarn test test/components/exits test/unit/exits test/components/billing test/unit/billing test/unit/components/AppChargeForm.spec.ts test/components/weighbridge test/components/warehouse test/unit/guards` (Báscula y Montacargas usan `AppChargeForm`).
- FE-2: `yarn test test/components/rates test/unit/rates test/components/stakeholders test/components/billing test/unit/billing test/components/foreign-trade test/unit/foreign-trade test/unit/guards`.
- I: los filtros de todas las fases, y completas `Wms.IntegrationTests/Billing/`, `test/components/billing/` y `test/unit/billing/`; `yarn typecheck`, `yarn lint` de lo tocado y `yarn build`.

## 7. Casos QA

Datos inventados en local: clientes «Cliente QA F07 Uno» (con acuerdo de guía y «Facturar a» «Agencia QA F07»), «Dos» (sin acuerdo) y «Tres» (nace en el alta por pasos); depósitos `QA-F07-…` y placas `QAF701` a `QAF706`. Ambiente local (`D/procesos/verificacion-local.md`), con Admin, Facturación y CE.

| ID | Criterio de origen | Precondición | Pasos | Resultado esperado | Verificación |
| --- | --- | --- | --- | --- | --- |
| QA12-F07-001 | RQ-233 (1.º); D9 | Depósitos en Borrador, Confirmado y Cerrado | Como CE, abrir «Datos principales» de cada uno | Sin sección ni campo de tipo de mercancía en los tres | Pantalla |
| QA12-F07-002 | RQ-233 (2.º) | Depósito con tipo asignado | Como CE, cambiar otro dato y guardar; ver la franja en Pendientes | El tipo sigue igual | Pantalla y API |
| QA12-F07-003 | RQ-234 (1.º); D10 | Un depósito en Borrador y uno Confirmado en Pendientes › Almacenamiento | «Cambiar» en cada panel, cambiar cliente y tipo y guardar | El diálogo «Cambiar cliente y tipo» abre con los valores actuales; la franja muestra los nuevos | Pantalla |
| QA12-F07-004 | RQ-234 (2.º) | Período abierto con factura en borrador | Cambiar el cliente | La factura pasa al cliente nuevo y a su «Facturar a», y se recalcula con su tarifa | Pantalla y API |
| QA12-F07-005 | RQ-234; D7 | Además, un período cerrado sin facturar | Lo mismo de 004 | El borrador del período cerrado pasa al cliente nuevo con el mismo valor | Pantalla y API |
| QA12-F07-006 | RQ-234 (3.º) | Depósito con la factura del período en curso emitida; otro con una emitida de un período anterior y un borrador del período en curso | Cambiar el cliente en los dos | En el primero, el mensaje de hoy («… Facturación debe anularla antes de cambiar el cliente.») y nada cambia. En el segundo, el borrador pasa al cliente nuevo y la emitida conserva el anterior (D12) | Pantalla |
| QA12-F07-007 | RQ-234 (4.º) | Sesiones de Facturación, Admin y CE | Los dos primeros cambian; con CE, `PATCH` del endpoint | Los dos pueden; CE recibe 403 | Pantalla y API |
| QA12-F07-008 | RQ-235 (1.º, 3.º) | Depósito con los tres datos | Abrir el panel a 1440 y a 375 px | Empieza con Cliente, Facturar a y Tipo de mercancía, con rótulo y texto normal, y «Cambiar»; a 375 px sin desbordes | Pantalla |
| QA12-F07-009 | RQ-235 (2.º) | Depósito sin tipo | Abrir el panel, en tema claro y oscuro | «Sin asignar» en naranja en el tipo | Pantalla |
| QA12-F07-010 | RQ-235; D10 | Depósito Cerrado con algo pendiente | Abrir el panel | La franja sale sin «Cambiar» | Pantalla |
| QA12-F07-011 | RQ-237 (1.º, 5.º) | Una salida con un depósito y otra con tres | Emitir la guía de cada una | Con uno, sin la opción; con tres, «Una vez por la guía» elegida y «Uno por cada depósito» | Pantalla |
| QA12-F07-012 | RQ-237 (2.º) | La salida de tres | Emitir con «Una vez por la guía» | Una factura, con el valor y el destinatario de hoy | Pantalla y API |
| QA12-F07-013 | RQ-237 (3.º); D6, D14 | Tres depósitos: dos de «Uno» y uno de «Dos» | «Uno por cada depósito», a crédito | La lista muestra depósito, cliente, «Facturar a» y valor; el botón, la suma. Nacen tres borradores: los de «Uno» con su acuerdo y a «Agencia QA F07»; el de «Dos», con la tarifa general y a «Dos» | Pantalla y API |
| QA12-F07-014 | RQ-237 (3.º); D6 | Otra salida de dos depósitos | «Uno por cada depósito», de contado en efectivo | Dos facturas pagadas en efectivo, cada una por su valor, en Pendientes como «Pagada sin N.º SIIGO» | Pantalla |
| QA12-F07-015 | RQ-237 (4.º); D18, D19 | Lo de 013 | Pendientes › Guías; «Facturar» uno; «Consolidar» los otros | Tres filas con su depósito; cada panel y cada PDF, solo con su depósito; se factura uno solo y se unen los otros dos | Pantalla y PDF |
| QA12-F07-016 | RQ-237; D20 | Guía de dos cobros, uno ya facturado | «Anular guía» | El borrador se anula y la facturada queda para revisión | Pantalla |
| QA12-F07-017 | RQ-237; D15 | Cliente con acuerdo de guía en $ 0 | «Uno por cada depósito» | Mensaje que nombra el depósito; ni guía ni facturas; el stock no se mueve | Pantalla y API |
| QA12-F07-018 | RQ-238 (1.º) | Tarifa con mínimo de $ 8.000 por t; depósitos de 32.200, 32.500 y 400 kg | Ver los borradores | 32 × 8.000, 33 × 8.000 y 1 × 8.000 (o el mínimo, si es mayor) | Pantalla y API |
| QA12-F07-019 | RQ-238 (1.º) | Lo anterior con prorrateo y salidas: mitad del saldo de 65 t, y sin saldo | Ver el período siguiente | 33 t con la mitad; 0 t sin saldo | Pantalla y API |
| QA12-F07-020 | RQ-238 (2.º) | Tarifa por tramos con límite de 10 t; 10.400 y 10.500 kg | Ver los borradores | 10 t con la primera tarifa; 11 t con la segunda | Pantalla y API |
| QA12-F07-021 | RQ-238 (3.º) | Lo de 018 | «Facturar» › «¿Cómo se calculó?» | El peso en kg y «Toneladas cobradas»; la frase con los dos | Pantalla |
| QA12-F07-022 | RQ-238 (4.º) | Tarifa por umbral de peso y tarifa por kilo | Comparar con el valor de `develop` | Los mismos valores | API |
| QA12-F07-023 | RQ-239 (1.º) | Cobros de los tres servicios en el rango | Ver cada servicio, su PDF y su Excel | «N.º» de 1 a n, primera columna, en el mismo orden en las tres salidas | Pantalla, PDF y Excel |
| QA12-F07-024 | RQ-239 (2.º) | Vehículos de Colombia, Ecuador, «Otro» y sin país | Lo mismo | COL y ECU bajo la placa; en los otros dos, nada | Pantalla, PDF y Excel |
| QA12-F07-025 | RQ-242 (1.º), con D8 | Cobro de báscula con un pesaje de 32.000 kg (bruto) | Pendientes › Báscula, su panel; la fila en Facturas; el Excel | Bruto 32.000 kg; tara y neto «—» | Pantalla y Excel |
| QA12-F07-026 | RQ-242 (2.º), con D8 | Lo de 025 | Ver el panel; registrar el segundo pesaje y volver | «Falta 2.º pesaje» junto a los pesos; después salen los tres y la etiqueta se va | Pantalla |
| QA12-F07-027 | RQ-242; D26 | Lo de 025, antes del segundo pesaje | Reporte diario de báscula | Igual que hoy | Pantalla |
| QA12-F07-028 | RQ-259 (1.º); D1, D2 | «Tres» creado con el alta y asignado a un depósito con período abierto de hace 5 días | «Clientes y acuerdos» › «Tres» › «Agregar tarifa» de almacenamiento y guardar | «Vigente desde» propone el inicio del período, con su nota; el borrador cambia en el momento y «¿Cómo se calculó?» muestra la tarifa del cliente | Pantalla y API |
| QA12-F07-029 | RQ-259 (1.º); D29 | Lo de 028, con el valor de otro borrador ajustado a mano | Crear una tarifa de otro tipo de mercancía; después, una que sí le toca | La primera no cambia el valor ajustado; la segunda lo recalcula y avisa que se descartó el ajuste | Pantalla |
| QA12-F07-030 | RQ-259 (2.º) | Cliente con una factura emitida y un borrador | Editar la tarifa y el «Facturar a» | La emitida conserva valor y destinatario y, sin N.º SIIGO, recibe la alerta | Pantalla y API |
| QA12-F07-031 | RQ-259 (3.º); D3 | «Tres» con un borrador abierto y otro de un período cerrado | Poner «Facturar a» «Agencia QA F07» | Los dos borradores pasan a la agencia, sin alerta | Pantalla |
| QA12-F07-032 | RQ-259 (3.º); D4 | Lo mismo | Cambiar el ciclo | El fin del período abierto no cambia | Pantalla y API |
| QA12-F07-033 | RQ-259 (4.º); D5a | Cliente con depósito y sin configuración | «Clientes y acuerdos»; filtrar «Sin configuración» | Sale con «Sin configuración»; el filtro trae solo los que no tienen | Pantalla |
| QA12-F07-034 | RQ-259; D5b, D33 | Depósito sin cliente en «sin asignar» | «+ Nuevo cliente»: los tres pasos | El cliente queda creado, configurado, con su importador y retenciones, y elegido en el diálogo | Pantalla |
| QA12-F07-035 | RQ-259; D34 | Lo mismo | Cerrar en el paso 2 y asignar | El cliente queda elegido; en «Clientes y acuerdos» sale «Sin configuración» | Pantalla |
| QA12-F07-036 | §6.3 del plan maestro | Lo de 011, 034 y 033 | Emitir guía, alta por pasos y «Clientes y acuerdos» a 375 px | Sin desbordes; la lista de cobros se lee completa | Pantalla |

## 8. Transición de datos

- **Borradores de almacenamiento:** no se recalculan al desplegar; cada uno toma las toneladas enteras en su próximo recálculo (M-206; plan maestro §7, fila 7).
- **Guías ya emitidas:** quedan como «una vez por la guía» por el valor por omisión.
- **País de los vehículos del legacy:** sin corrección de datos. La sigla ya guardada («COL», «ECU», «PER») se reconoce (O-1, 2026-12-22); fuera del catálogo no lleva sigla (S11).
- **Clientes sin configuración:** los que ya tienen depósitos vivos salen solos en «Clientes y acuerdos».
- **Tarifas y «Facturar a» cambiados antes del despliegue:** no se aplican hacia atrás; se aplican la próxima vez que se guarden.

## 9. Fases

BE-1 y FE-1 empiezan en paralelo, cada una en su repo. BE-2 y BE-3 siguen en orden en el backend, y FE-2 en el frontend. La I entra cuando cerraron las cinco.

| Fase | Parte | Contenido | Criterio de salida | Estado |
| --- | --- | --- | --- | --- |
| BE-1 | BE | RQ-237: modelo, migración, emisión y lecturas por depósito (C12-F07-01 a 03; D6, D13 a D20) | §6.1 del plan maestro con los filtros de BE-1; migración aplicada en local, con `Up` y `Down` probados; `has-pending-model-changes` limpio; commit y push | Hecha (2026-12-21) |
| BE-2 | BE | RQ-234, RQ-235 y RQ-259: borradores de períodos cerrados, datos de la franja, «Clientes y acuerdos», «Facturar a» y recálculo por tarifa (C12-F07-04 a 08; D1, D3, D4, D5a, D7, D12, D28 a D31) | §6.1 con los filtros de BE-2; `has-pending-model-changes` limpio; commit y push | Hecha (2026-12-21) |
| BE-3 | BE | RQ-238, RQ-239, RQ-242 y RQ-233 (C12-F07-09 a 12; D8, D9, D21 a D27) | §6.1 con los filtros de BE-3; suite completa de `Wms.Tests`; `has-pending-model-changes` limpio; commit y push | Hecha (2026-12-21) |
| FE-1 | FE | «Emitir guía» con los cobros por depósito, la franja y «Cambiar cliente y tipo», el depósito en la fila de la guía y «Falta 2.º pesaje» (D6, D10, D11, D14, D19, D27) | §6.2; lista de revisión de `patrones-de-interfaz.md` §3 en cada pantalla; commit y push | Hecha (2026-12-21) |
| FE-2 | FE | «Clientes y acuerdos», «Vigente desde», alta por pasos, «Toneladas cobradas», Cobros por servicio y «Datos principales» sin tipo (D2, D5, D9, D22, D24, D25, D32 a D34) | §6.2; lista de revisión en cada pantalla; `yarn build`; commit y push | Hecha (2026-12-21) |
| I | BE, FE, docs | Trae `develop`; conecta lo que cambió en las peticiones y las invalidaciones; corre todos los filtros y las suites completas de Facturación; QA12-F07-001 a 036 en el navegador, a 1440 y 375 px; informe con evidencias; se detiene para la QA del usuario. Con su visto bueno: CHANGELOG y fusión `--no-ff` en `develop` de los dos repos | §6.3; informe de QA; visto bueno del usuario; fusión y push | Hecha (2026-12-21) |

## 10. Riesgos

| # | Riesgo | Mitigación |
| --- | --- | --- |
| R1 | Una lectura olvidada muestra los depósitos de otro cobro de la misma guía | La lista de §1.3 está cerrada con grep; BE-1 repite el grep de `DispatchGuideId`, `InvoiceItemId` y `Lines` de la guía antes de cerrar y anota cada uso en el registro. Prueba con tres depósitos de dos clientes |
| R2 | El recálculo por tarifa borra un ajuste a mano que Facturación quería conservar | D29 lo limita a los borradores a los que les cambia la tarifa, y el aviso de hoy dice qué se descartó. Lo aceptó el usuario en D1 |
| R3 | «Aplicar tarifa a varios» o la plantilla con muchos clientes tarda en responder | Solo se recalculan los borradores de D29; un fallo no detiene los demás. BE-2 mide con 50 clientes en local y anota el tiempo; si pasa de 10 s, se detiene y pregunta |
| R4 | **Choque con f01:** alertas de «Facturar a» y política de anulación | f07 usa `InvoiceCancellationPolicy` e `InvoiceAlertRules` sin cambiarlos; solo saca los borradores de la alerta (D3). Las pruebas de alertas de f01 que esperan alerta en un borrador se ajustan y se nombran en el registro |
| R5 | **Choque con f05:** estado del depósito y nombre de la ubicación del sistema en Facturación | f07 conserva el filtro de depósitos de hoy; los specs simulan `location.source.ts` |
| R6 | **Choque con f08** en `InvoiceOperations`, `InvoiceMerge`, el detalle de la factura, el PDF y el snapshot de EF | f08 empieza con f07 en `develop`; lo que recibe está en «Lo que f08 y f09 reciben». f07 no cambia el PDF de la factura más allá de sus depósitos |
| R7 | **Choque con f09** en `ExitConfirmDialog.vue` y las acciones de Salidas | f07 no toca `useExitActions.ts`; f09 parte de lo que quede |
| R8 | `AppChargeForm` lo usan Báscula y Montacargas | El modo nuevo es una propiedad apagada por omisión; sus specs corren en FE-1 |
| R9 | Los montos por tonelada cambian en el próximo recálculo de cada borrador | Es lo pedido (M-206); el detalle dice los kg y las toneladas cobradas. El informe de QA lo recuerda para el despliegue |
| R10 | El esquema de una fórmula se separa de su calculador (trampa 2) | El esquema no cambia; BE-3 lo coteja con el calculador en las dos fórmulas |
| R11 | Pruebas que ya fallaban en la base (§0) | El informe las nombra; no se atribuyen a f07 |

## 11. Fuera de alcance

- Importador en el PDF, líneas a mano, «Otros servicios», PDF del grupo y rediseño del detalle (RQ-236, RQ-240, RQ-241 y RQ-243: f08).
- Las dos acciones visibles en Salidas y Facturas (f09).
- Recalcular por un cambio de la tarifa base («Tarifas de servicios») o de los valores mínimos: RQ-259 habla de la tarifa del cliente.
- Un botón «Recalcular» en el borrador (D1 eligió recalcular al guardar).
- Agregar columnas de pesos a la lista de Pendientes › Báscula (D8).
- Cambiar el reporte diario de báscula o los pesos de otros módulos.
- Aviso por el país o la sigla fuera de Cobros por servicio (AF-272).
- Recalcular, contar o corregir datos de staging (M-205 a M-207).

## Lo que f08 y f09 reciben

**f08 (la factura):**
- Una guía puede tener **varias facturas**. `invoice_items.GuideWarehouseStorageId` dice qué depósito cobra la línea; nulo es «una vez por la guía». `dispatch_guides.ChargeMode` dice cómo se cobró. No se busca la factura de una guía por `InvoiceItemId`.
- El importador o exportador del PDF y del detalle (RQ-236) sale de los depósitos **de la factura** (`InvoiceDeposits`, ya filtrado), no de los de la guía.
- Una línea que se copie con `InvoiceItem.CloneFor` conserva esa columna; las líneas a mano la dejan nula.
- El borrador sigue el «Facturar a» del cliente cuando cambia (D3). Una línea a mano no debe perderse en ese cambio ni en el recálculo por tarifa (D1): f08 decide cómo sobrevive al recálculo.
- `calculation.inputs.billedTons`, `awaitingSecondWeighing` y «Falta 2.º pesaje» ya están en `InvoiceServiceBlock`, `InvoiceOperationSection` e `InvoiceTableExpansion`.
- **«Cambiar modo de pago» llega como está hoy.** f07 no toca `ChangePaymentModeDialog.vue`, `useExitActions.ts`, `PATCH exits/{id}/guide/payment-mode`, `ChangeDispatchGuidePaymentModeCommand` ni `GuidePaymentModeChangeTests`. f08 los puede retirar sin deshacer nada de f07; la forma de pago se sigue eligiendo al emitir (D6). Si f08 no lo retira, le toca a f08 probarlo con varios cobros por guía.
- El snapshot de EF trae `AddGuideChargePerDeposit`: f08 genera su migración sobre ese `develop`.

**f09 (acciones visibles):**
- `ExitConfirmDialog.vue` tiene el modo de cobro y `AppChargeForm.vue`, el modo sin destinatario. Las acciones de Salidas (`useExitActions.ts`) no cambian de reglas.
- «Anular guía» actúa sobre todos los cobros de la guía.
- En Pendientes, la franja trae «Cambiar» fuera del menú del panel.

## 12. Prompts por parte

- Backend: `planes/sprint-12/f07-facturacion-cobros/prompt-s12-f07-facturacion-cobros-backend-2026-12-21.md`.
- Frontend (maquetación): `planes/sprint-12/f07-facturacion-cobros/prompt-s12-f07-facturacion-cobros-frontend-2026-12-21.md`.
- Integración: `planes/sprint-12/f07-facturacion-cobros/prompt-s12-f07-facturacion-cobros-integracion-2026-12-21.md`.

**Cómo lanzarlas:** una sesión con el prompt de backend («Fase: BE-1») y otra con el de frontend («Fase: FE-1»), a la vez, cada una en su repo (Opus 5.6, esfuerzo alto). Al cerrar cada fase, una sesión nueva con el mismo prompt y la fase siguiente: BE-2 y BE-3 en el backend, FE-2 en el frontend. No se esperan entre repos. Cuando cierren las cinco, una sesión con el prompt de integración («Fase: I»).

## 13. Mensajes de commit sugeridos

- BE-1: `feat(facturación): un cobro por guía o uno por depósito (DEC-126, s12-f07, BE-1)`
- BE-2: `feat(facturación): cliente, tarifa y «Facturar a» llegan al borrador, y clientes sin configuración (DEC-126, s12-f07, BE-2)`
- BE-3: `feat(facturación): toneladas enteras, país en Cobros por servicio, primer pesaje y CE sin tipo (DEC-126, s12-f07, BE-3)`
- FE-1: `feat(facturación): cobro por depósito al emitir la guía y franja de cliente y tipo en Pendientes (DEC-126, s12-f07, FE-1)`
- FE-2: `feat(tarifas): alta del cliente por pasos, «Sin configuración», toneladas cobradas y «N.º» en Cobros por servicio (DEC-126, s12-f07, FE-2)`
- I (código): `feat(facturación): integración de f07 (DEC-126, s12-f07, I)`
- I (docs): `docs(sprint-12): informe de QA de f07 «Facturación: cliente, tipo y cobros»`
- Fusión: `Merge branch 's12/f07-facturacion-cobros' into develop`

## 14. Registro de ejecución

| Fase | Estado | Commit | Notas |
| --- | --- | --- | --- |
| BE-1 | Hecha (2026-12-21) | BE `18ea9767` | **Rama:** `s12/f07-facturacion-cobros` desde `develop` `410dcf2c`, que no avanzó. **Hecho:** `GuideChargeMode`, `dispatch_guides.charge_mode` (`PerGuide` por omisión) e `invoice_items.guide_warehouse_storage_id`; `ExitGuideDepositPricing` calcula tarifa y «Facturar a» de cada depósito y lo usan la sugerencia y la emisión; reglas puras en `ExitGuideChargeRules`; lecturas de §1.3 filtradas por el depósito del cobro; `chargedDeposit` en Pendientes. **Migración:** `20261222022519_AddGuideChargePerDeposit` (dos columnas, la llave foránea y su índice). `Up`, `Down` y `Up` probados en `wmsdb`, que ya estaba al día con `develop` y quedó con la migración aplicada; `has-pending-model-changes` limpio. **Precisiones:** `chargeMode` entra como texto para dar el 400 literal de «El cobro de la guía no es válido.». Un depósito sin cliente no sale en `deposits` (el esquema acordado no admite `customer` ni `billTo` nulos); al confirmar, la regla que ya existía responde antes 409 «Asigne el cliente del depósito {n} antes de confirmar la salida.», así que el 400 «El depósito {n} no tiene un cliente asociado válido.» queda como resguardo y solo lo cubre la prueba unitaria. En Trazabilidad, `PerGuide` sigue por `InvoiceItemId` (igual a hoy) y `PerDeposit` busca las líneas de la guía: por depósito, las facturas sin anular o, si no queda ninguna, la última (`TruckInvoiceRules.CurrentGuideCharges`). La búsqueda de Pendientes también encuentra por el N.º del depósito cobrado; si un borrador reúne varios cobros, `chargedDeposit` los trae separados por coma. Refacturar exige un período de almacenamiento en la factura (regla de antes): un cobro de guía solo no se refactura. **R1, grep final de `DispatchGuideId`, `InvoiceItemId` y `Lines` de la guía en `Wms.Application` y `Wms.Api`.** Filtrados por depósito: `InvoiceOperations.ExitGuideAsync` (pestaña, detalle, Pendientes, Cobros por servicio), `InvoiceDeposits`, `InvoiceMergeLinks` (unir y consolidar), `InvoiceServiceFilters`, `GetExitGuideInvoicesQuery` (depósito, documento, mercancía, ingreso y búsqueda), `PendingServiceRows`, `GetTraceabilityTruck`. Sin filtro porque son datos de la guía entera, no de sus depósitos: `GetExitGuideInvoicesQuery` (guía, salida, tiquete, placa y orden), `InvoiceOperationLinks`, `InvoiceOperationDriver`, `InvoiceReferences`, `GetConsolidatedInvoicesQuery`, `GetServiceChargesQuery` (modo de pago). Solo preguntan si la línea es de guía: `InvoiceTabs`, `InvoiceLineServices`, `GetInvoiceByIdHandler`, `GetBillingAnnualHandler`, `OperationInvoiceShare`, `WeighingVoidOwnTotals`. Ya toman todas las facturas de la guía: `ReopenExitCommand`, `VoidImpactReader`, `DispatchGuideInvoicedRule`, `ChangeDispatchGuidePaymentMode` (sin tocar). Repuntan la línea y conservan el depósito por `CloneFor`: `InvoiceMerge`, `InvoiceSplitter`, `ReissueInvoiceCommandHandler`. Líneas de la guía sin facturas (existencias, saldos, PDF, verificación, listado de guías): `EntryCorrectionService`, `UpsertExitCommand`, `ExitLoading`, `RegisterExitLoadingCommand`, `DepositProductEditing`, `DepositOverviewReader`, `DispatchGuideBalanceService`, `DispatchGuidePdfService`, `VerifyDispatchGuideHandler`, `ExitReader`, `GetExitGuidesQuery`. Los demás `InvoiceItemId` son de báscula, montacargas o ajustes de línea. **Cifras (filtro de §6):** `Wms.Tests` 161 → 175; `Wms.IntegrationTests` 164 → 178 (Exits 58 → 72, Billing 49 → 49, resto 57 → 57), todo en verde. Después, sin cifra previa: `Wms.Tests` completa 4.364 y 116 de integración dependientes fuera del filtro (Pendientes, Cobros por servicio, consolidar, grupos, anular, avisos), en verde. `dotnet build` 0 errores. **Para BE-2, BE-3 y la I:** no se corrió la suite completa de integración ni se vio en el navegador. Al traer `develop`, si otra rama trae migración, esta se regenera con `dotnet ef`. La base local ya tiene la migración: una rama sin ella sigue funcionando, porque una columna es nula y la otra tiene valor por omisión. |
| BE-2 | Hecha (2026-12-21) | BE `c07ef232` | **Rama:** `s12/f07-facturacion-cobros`, sobre BE-1. **Hecho:** `DepositCustomerBillingChange` pasa los borradores de períodos cerrados al cliente nuevo y a su «Facturar a», con el mismo valor; Pendientes trae `status`, `importer` y `merchandiseType`; `GET rates/customers` lista los clientes de depósitos en Borrador o Confirmado, filtra por `hasConfiguration` y trae `oldestOpenPeriodStart`; `InvoiceAlertWriter.ApplyBillToChangedAsync` (antes `AddBillToChangedAsync`) cambia el destinatario de los borradores en la misma transacción; los siete comandos de tarifas publican `AgreementTariffsChanged` después de guardar, y `AgreementTariffsChangedHandler` recalcula los borradores que dice `TariffRecalculationRules`. Sin migración. **Precisiones:** (1) D12: la emitida de un período anterior no impide el cambio y conserva su cliente («Dejarlo como hoy», 2026-12-21); vale igual desde Datos principales de Comercio Exterior. (2) «Consolidada» (D12, D31) es la de f01, en un solo lugar: `InvoiceCancellationFacts.IsConsolidated`; una factura propia con dos períodos también cuenta. (3) Un depósito anulado cuya factura pide revisión sale en Pendientes con `status: "Cancelled"`. (4) Al cambiar el general, el borrador de un depósito que usa la excepción de su importador no se toca, aunque se haya cambiado a mano (C12-F07-07: solo los depósitos a los que les cambia). (5) Un borrador a nombre de otro cliente del depósito sigue con la alerta. (6) D29 mira si la tarifa calza con el depósito, no si es la que gana: cambiar una general también recalcula el borrador que usa otra más específica, y ahí un ajuste a mano se descarta y se avisa. (7) Una vez guardada la tarifa, el recálculo sigue aunque se cancele la petición. **D4:** el ciclo no se tocó; `BillToInvoiceTests.CycleChange_KeepsTheEndOfTheOpenPeriod` fija que el fin del período abierto no se mueve. **R3:** «Aplicar tarifa a varios» con 50 clientes con borrador, 1,1 s contra la base de prueba (límite, 10 s); queda como prueba. **Pruebas ajustadas por el cambio de regla (D3, D31):** `InvoiceAlertsTests.BillToChanged_AlertsThePeriodDraftsOfTheCustomer` → `BillToChanged_AlertsTheIssuedPeriodInvoicesWithoutNumber` y `AgreementImportTests.GeneralBillTo_Imported_AlertsThePeriodDrafts` → `GeneralBillTo_Imported_UpdatesTheDraft_AndAlertsTheIssued`: esperaban la alerta en un borrador, que ahora cambia de destinatario. **Cifras (filtro de §6):** `Wms.Tests` 289 → 304; `Wms.IntegrationTests` 153 → 174. Suites completas al cerrar: `Wms.Tests` 4.379 (4.364 en BE-1) y `Wms.IntegrationTests` 1.592 (sin cifra previa), todo en verde. `dotnet build` 0 errores y 255 avisos, los mismos de antes; `has-pending-model-changes` limpio. **Para BE-3 y la I:** no se vio en el navegador. Los nombres coinciden con los esquemas de FE-1 y FE-2, comparados por lectura. Un `hasConfiguration` que no sea booleano se ignora, como los demás filtros de la app. `F07AScenario.SeedClosedPeriodDraftAsync` siembra un período cerrado con su borrador. |
| BE-3 | Hecha (2026-12-21) | BE `e95fb5d7` | **Rama:** `s12/f07-facturacion-cobros` sobre BE-2 (`c07ef232`); `develop` no avanzó. Sin migración. **Hecho:** `BilledTonnage` (toneladas enteras tras el prorrateo, mitad hacia arriba, mínimo 1 con saldo) en las dos fórmulas por tonelada; `billedTons` en `calculation.inputs` y en la frase: «Se cobró $ 8.000 por tonelada sobre 32.500 kg (33 t).»; `vehicleCountryCode` en los tres servicios de Cobros por servicio, y su PDF con «N.º» y la sigla bajo la placa; `InvoiceWeighingWeights` (regla pura, solo de Facturación) y `awaitingSecondWeighing` en la fila de Báscula y en `operation`; Datos principales de CE sin el tipo de mercancía. `WeighingTotals` y `EffectiveNetWeights` no se tocaron, y no hay columnas nuevas en Báscula (D8). **Precisiones:** (1) Con prorrateo, la frase dice «sobre 65.000 kg, prorrateado por saldo (50 %): 33 t.»; el simulador de fórmulas usa la misma regla y la misma frase. (2) `billedTons` va también cuando manda el mínimo; es nulo en las fórmulas que no cobran por tonelada y en las líneas guardadas antes. (3) Un ciclo anulado con un pesaje muestra su peso, sin «Falta 2.º pesaje». (4) Un país fuera del catálogo («Otro», códigos como «CO») sale sin sigla. (5) Cobros por servicio desempata por id los cobros de la misma hora, para que «N.º» coincida en la pantalla, el Excel y el PDF. (6) El país del vehículo no viaja en `operation`. (7) Un `merchandiseTypeId` en Datos principales se ignora aunque sea nulo, inexistente o mal formado. **Diferencia con §3:** C12-F07-12 nombra también `GET billing/invoices/{id}`, pero ese detalle no trae `calculation`; solo lo trae `issue-draft`, que es donde lo lee el frontend. No se agregó. **R10:** el esquema de las dos fórmulas no cambió; `FormulaSchemaCalculatorParityTests` sigue verde. **Pruebas ajustadas por el cambio de regla (D9):** en `DepositClassificationTests`, `MainData_MerchandiseTypeErrorsAndOptionalField` pasa a `MainData_IgnoresTheMerchandiseType_AndKeepsTheDepositOne` y `Classification_KeepsATypeDeactivatedLater_AndNullRemovesIt`; en `InvoiceAlertsTests`, el tipo se cambia desde Facturación. **Cifras (filtro de §6):** `Wms.Tests` 1.576 → 1.664; `Wms.IntegrationTests` 88 → 99. Suites completas: `Wms.Tests` 4.379 → 4.467 y `Wms.IntegrationTests` 1.592 → 1.603, en verde; después de esa corrida se agregaron la prueba del 403 de Datos principales y los del 403 y 404 de `issue-draft`, que pasaron con el filtro. `dotnet build` 0 errores; `has-pending-model-changes` limpio. **Para la I:** no se vio en el navegador; el PDF de Cobros por servicio se revisó con datos ficticios (Guía de salida y Báscula, hasta la posición 1010). Los nombres coinciden con los esquemas del frontend, comparados por lectura. Los borradores guardados toman las toneladas enteras en su próximo recálculo; las facturas emitidas no cambian. Una factura de la entrada de un camión con ciclo completo de un solo pesaje y sin peso de mercancía sigue con el neto en «—», igual que el reporte diario. |
| FE-1 | Hecha (2026-12-21) | FE `2b15f2e6`; ajuste `3737b2da` | **Rama:** `s12/f07-facturacion-cobros` desde `develop` `5ec4a07a`, que no avanzó. **Hecho:** «Cobro de la guía» («Una vez por la guía» / «Uno por cada depósito») con más de un depósito; `AppChargeForm` con `withoutRecipient`, apagado por omisión, el slot `charges` y el evento `submitPayment`; `GuideDepositCharges` y `DepositPartyStrip` nuevos; «Cambiar» abre `DepositClassificationDialog` con el título «Cambiar cliente y tipo»; «Depósito …» en la fila de la guía; «Falta 2.º pesaje» tras «Neto»; esquemas de §3.3. **Precisiones:** `exitConfirmSchema` es una unión discriminada por `chargeMode` (lo previsto en §3.3: la unión simple dejaba pasar `PerGuide` sin destinatario). La franja va debajo del encabezado del panel y no pegada: a 375 px taparía el contenido. `IChargeBreakdown.taxRate` admite nulo: si los depósitos tienen IVA distinto, el total dice «IVA» sin porcentaje. Al cambiar de modo se conserva lo digitado en el destinatario. **Para FE-2 y la I:** `contractApi` exige los campos nuevos (`deposits`, `chargedDeposit`, `status`, `importer`, `merchandiseType`, `awaitingSecondWeighing`): con un API sin BE-1 a BE-3, Pendientes, las facturas de báscula y el cobro de la guía fallan; los dos repos salen juntos. FE-2 parte de `ClassifiableDeposit` y de la propiedad `title` del diálogo. **Cifras (filtro de §6):** 111 archivos y 931 pruebas antes, 112 y 948 después, en verde (las dos de `mocks.spec.ts` que §0 daba por fallidas ya pasaban); suite completa después: 311 archivos y 2.291 pruebas en verde (sin cifra previa); `yarn typecheck` 0 → 0; ESLint de los archivos tocados 0 → 0; `yarn build` correcto. **Vista en el navegador con respuestas de prueba, no con datos reales:** 1440 y 375 px, claro y oscuro. Sin ver: guardar desde el diálogo y su precarga, emitir la guía, el depósito Cerrado sin «Cambiar» y «Falta 2.º pesaje» en el detalle y en la fila expandida de Facturas (los cubren los specs, salvo la respuesta del API). **Lista de `patrones-de-interfaz.md` §3.** «Emitir guía»: cumple 8, 10, 14, 16, 17, 19, 22, 23 y 24; excepciones 15 (el destinatario sale según el modo, D6 y D14) y 21 (el cobro por depósito no pide destinatario, D14); no aplica 1 a 7, 9, 11 a 13, 17 bis, 18, 20 y 25. Panel de Pendientes y «Cambiar cliente y tipo»: cumple 4, 7, 8, 10, 13, 14, 16, 17, 17 bis, 18, 19, 22, 23 y 24; no aplica 1 a 3, 5, 6, 6 bis, 9, 11, 12, 15, 20, 21 y 25. Fila de «Guía de salida»: cumple 3, 4, 6, 22, 23 y 24 (sin columnas nuevas, D8); el resto no aplica. Pesos de la factura: cumple 4, 17, 22, 23 y 24; el resto no aplica. **Visto y sin tocar:** a 375 px el recuadro «Pendiente por facturar» del panel recorta la línea del período (ya venía así); el botón dice «Emitir guía y cobrar» también con «Pendiente por facturar» (ya era así); el Excel de Pendientes no trae el depósito del cobro (no está en el plan). **Ajuste (`3737b2da`):** `status` de Pendientes admite también `Cancelled` (los anulados con una factura que pide revisión, f01 D28) y «Cambiar» sale solo en Borrador y Confirmado (D10); Facturación y guardias, 59 archivos y 573 pruebas en verde. |
| FE-2 | Hecha (2026-12-21) | FE `c96feac0` | **Rama:** `s12/f07-facturacion-cobros`; `develop` siguió en `5ec4a07a`. **Hecho:** columna «Configuración» con filtro en «Clientes y acuerdos», sin el aviso del Ciclo; «Vigente desde» con el inicio del período abierto más antiguo y su nota, que se va al cambiar la fecha; «+ Nuevo cliente» de Facturación en tres pasos con el modo de alta de `AddCustomerDialog` (`createCustomer`, `initialName` y el evento `registered`), desde «Depósitos sin cliente o tipo» y desde el panel de Pendientes; `StakeholderQuickFields` y `stakeholder-quick.ts` nuevos, que comparte `StakeholderQuickDialog`; «Toneladas cobradas» y los dos ejemplos de la guía; «N.º» y sigla en Cobros por servicio, en pantalla y Excel (11, 11 y 9 columnas antes de los valores); «Datos principales» sin tipo de mercancía; esquemas de §3.3. **Precisiones:** en el modo de alta el paso 3 dice «Guardar» y «Omitir y guardar», y el aviso «Configuración guardada.», porque el cliente ya existe. Si el documento ya estaba registrado y el cliente está en la lista sin configuración, sigue al paso 2. El Excel de «Clientes y acuerdos» lleva «Configuración» después de «Importadores» con «Configurado» o «Sin configuración» (antes «Sí» o «Por omisión»). `excel-export.ts` suma `wrap`, apagado por omisión: sin él, Excel no muestra el salto de línea de la placa (no estaba en §5). **Para la I:** `contractApi` exige `oldestOpenPeriodStart`, `billedTons` y `vehicleCountryCode`: sin BE-2 y BE-3, «Clientes y acuerdos», las facturas con detalle del cálculo y Cobros por servicio fallan; los dos repos salen juntos. Queda por invalidar `["billing"]` al guardar la configuración o una tarifa. Cuando BE-2 liste clientes sin configuración, «Agregar cliente» les dirá «Este cliente ya está en la tabla.»: se configuran con ⚙. **Cifras (filtro de §6):** 119 archivos y 976 pruebas antes, 120 y 994 después, en verde; `excel-export.spec.ts` (fuera del filtro) 4 → 5; suite completa: 311 archivos y 2.291 pruebas al cerrar FE-1, 312 y 2.310 después, en verde; `yarn typecheck` 0 → 0; ESLint de los archivos tocados 0 → 0; `yarn build` correcto. **Vista en el navegador con respuestas de prueba, no con datos reales:** 1440 y 375 px; en oscuro, «Clientes y acuerdos», el paso 1 del alta y Cobros de Báscula. Sin ver: el archivo Excel abierto, Cobros de Guía y de Montacargas, y «Guardar» de «Datos principales» (los cubren los specs). **Lista de `patrones-de-interfaz.md` §3.** «Clientes y acuerdos» y «Agregar tarifa»: cumple 1 a 4, 6 a 10, 14 a 17, 22 a 24; excepción 17 bis («Vigente desde» llega con la fecha propuesta y editable, D2); no aplica 5, 6 bis, 11 a 13, 18 a 21 y 25. «Nuevo cliente»: cumple 8, 10, 14 a 17, 17 bis, 19, 20, 23 y 24; excepción 18 (alta por pasos en un modal sobre otro, D5 y D33); no aplica 1 a 7, 9, 11 a 13, 21, 22 y 25. «¿Cómo se calculó?»: cumple 11, 16, 17, 22 y 24; no aplica el resto. Cobros por servicio: cumple 1, 3 a 5, 6 bis, 8, 12, 17, 22 a 24; no aplica 2, 6, 7, 9 a 11, 13 a 16, 17 bis, 18 a 21 y 25. «Datos principales»: cumple 8, 10, 14 a 17, 17 bis, 18, 19, 22 a 24; no aplica 1 a 7, 9, 11 a 13, 20, 21 y 25. |
| I | Hecha (2026-12-21); QA del usuario pendiente, sobre `develop` | BE `ccb995ac`, FE `70b8dc80`; fusión BE `4aa4e3a3`, FE `ada69b6d` | **Rama:** `s12/f07-facturacion-cobros`, que ya contenía `develop` (BE `410dcf2c`, FE `5ec4a07a`). **Sin la QA previa del usuario, por instrucción suya del 2026-12-21** (cita en el informe): la hace después, sobre `develop`. **Hecho:** guardar una tarifa o la configuración del cliente invalida también `["billing"]` (`useInvalidateRatesAndBilling`, 12 pruebas); líneas de f07 en `[Unreleased]` del CHANGELOG de los dos repos; no quedó código sin uso. El backend no cambió. **QA:** QA12-F07-001 a 036 en PASA; de 019, las 0 t sin saldo solo las cubre la prueba unitaria, porque un depósito sin saldo se cierra y no abre otro período. **Cifras, suites completas (antes y después):** `Wms.Tests` 4.467 y 4.467; `Wms.IntegrationTests` 1.604 y 1.604; Vitest 312 archivos / 2.311 y 313 / 2.323; `yarn typecheck`, ESLint de lo tocado, `yarn build`, `dotnet build` y `has-pending-model-changes`, en verde. **Pregunta abierta para el usuario (O-1 del informe):** en la base igual a staging casi todos los vehículos ya guardan la sigla (`COL`, `ECU`) y no el nombre del país, así que con D25 y S11 no la mostrarían en Cobros por servicio; se dejó como dice el plan. **Informe:** `informe-qa-s12-f07-facturacion-cobros-2026-12-21.md`. **Fusión:** `--no-ff` y push en los dos repos; `develop` quedó idéntica a la rama, con `dotnet build`, `Wms.Tests` (4.467) y `yarn typecheck` en verde. Sin etiqueta y sin staging |
| Ajuste O-1 | Hecho y en `develop` (2026-12-22) | BE `4d303e39`; fusión BE `576f3d5a` | **Rama:** `s12/f07-siglas-pais`, desde `develop` `0bea3989`. **Decisión del usuario (2026-12-22, «Sí, reconócelas»):** Cobros por servicio reconoce también la sigla ya guardada en el vehículo («COL», «ECU», «PER»), como en los migrados del legacy. Precisa D25. **Hecho:** `VehicleCountryCodes.Of` busca por nombre o por sigla, con las claves sacadas del mismo catálogo; prueba unitaria y de integración, y la línea del CHANGELOG. Sin migración, sin datos y sin frontend. **Cifras:** `Wms.Tests` completa 4.546 / 4.546; `ServiceChargesReportTests` 5 / 5; `dotnet build` 0 errores. La suite completa de integración queda para el cierre del lote |
