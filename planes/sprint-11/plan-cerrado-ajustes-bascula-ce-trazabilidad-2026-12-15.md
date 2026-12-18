# Plan cerrado — Manifiesto y país en Báscula, cliente sugerido, textos sin códigos internos, repesaje tardío y Trazabilidad del camión con depósito y salida

> **Fecha:** 15 de diciembre de 2026.
>
> **Estado:** **aprobado por el usuario el 2026-12-15, con P1 = B** («Apruebo con B»). **Ejecutado completo; QA del usuario aprobada el 2026-12-15; fusionado en `develop` y desplegado en staging como `v1.0.0-rc.4`, con `migrate`** (§10).
>
> **Origen:** el pedido del usuario del 2026-12-15, con seis puntos y una captura del paso «Repesaje» de Báscula (tiquete `2026T00001`, placa de prueba, «Diferencia con el manifiesto: +580 kg (la ve Comercio Exterior, AF-41)»):
> 1. Historial › Entradas de Báscula: columna con el N.º de manifiesto («-» sin él); hoy no se ve ni en el detalle. En el detalle, «Datos del vehículo y entrada» debe mostrar el país.
> 2. En el detalle de un depósito de `/foreign-trade`, «Datos principales», elegir el importador elige solo el cliente: el operario puede no darse cuenta y guardar. Debe ser una sugerencia que el operario acepta, y aplicarse donde pase lo mismo.
> 3. Los mensajes al operario no deben citar decisiones ni documentos internos (como «AF-41»).
> 4. Pregunta: ¿anular una entrada desde Báscula anula siempre el depósito?
> 5. Pregunta: repesaje tardío sobre un depósito ya cerrado (la entrada esperaba el repesaje, CE registró levantes y una salida por tiquete de entrada, y luego el camión se repesó). ¿Qué afecta, además del aviso de Levantes? ¿Se puede y conviene que el repesaje no cambie las cifras del levante?
> 6. En Trazabilidad, cuando el camión sale se pierde la información de la entrada: solo muestra la salida y nada del depósito.
>
> Las respuestas de 4 y 5 están en §1.4 y §1.5; las decisiones de 5 dependen de P1 (§9).
>
> **Base:** BE `develop` `7bba7222`; FE `develop` `11a41bf`; docs `main` `11fe042`.
>
> **Rama:** `ac/ajustes-bascula-ce-trazabilidad`, en el BE y en el FE, desde `develop`. Pasa a `develop` solo con la QA del usuario.
>
> **Backend:** sí (contratos aditivos, salvo el valor nuevo de `kind` en Trazabilidad). **Migración:** una, solo de datos, por la decisión del usuario sobre D10 (§11): el tipo de aviso nuevo «Repesaje sin cambio de peso». El despliegue a staging lleva `migrate`.
>
> **Ejecución:** cada fase en su propia sesión (Opus 5.5, esfuerzo alto), lanzada por la sesión orquestadora, que registra aquí el cierre de cada fase. Notas de cierre en `code_workspace/.orquestacion/ajustes-bascula-ce-trazabilidad/`, fuera de git.
>
> **Rutas:** `B/` = `Backend/wms-api/`, `BA/` = `B/Wms.Application/`, `F/` = `Frontend/wms/`, `FW/` = `F/app/features/weighbridge/`, `FT/` = `F/app/features/traceability/`, `D/` = `docs/`.

---

## 1. Estado actual (con su fuente)

### 1.1 Manifiesto y país en Báscula (punto 1)

- Báscula registra el **N.º de manifiesto** de cada entrada (`FW/components/RegistrationEntrySection.vue:218`, obligatorio con carta porte) y queda en `WarehouseStorageEntry.ManifestNumber` (`B/Wms.Domain/Entities/Warehouse/WarehouseStorageEntry.cs:18`). Es distinto del número del documento («Doc. entrada», que es `ServiceRecord.CargoManifestNumber`) y del manifiesto DIAN que completa CE (`ImportWarehouseStorage.ManifestNumber`).
- Historial › Entradas (`F/app/pages/operations/weighbridge/history/index.vue:57-73`) no tiene la columna; la fila de C-F03-22 no trae el dato (`BA/Weighbridge/Queries/GetHistoryEntries/HistoryEntryRowDto.cs`, proyección en `GetHistoryEntriesHandler.cs:40-60`). El Excel tampoco.
- El detalle (C-F03-25/26/34, `GetWeighbridgeDetailHandler.cs:115-125`) no trae el número: solo lo usa como rótulo de la tarjeta del peso del manifiesto (`ManifestLabel`, línea 159). `WeighbridgeEntryDetail.vue:29-31` muestra el país solo si el vehículo no tiene tipo (`vehicleType ?? country`).

### 1.2 Cliente precargado por el importador (punto 2)

Viene de D26 del plan `f07-tarifas-acuerdos/plan-cerrado-f2-f07-ajustes-carga-inicial-2026-11-29.md` (`DEC-084`): si el tercero documental (importador o exportador) tiene **un solo** cliente que trabaja con él, se precarga. Pasa en dos lugares:

| Lugar | Cuándo | Fuente |
| --- | --- | --- |
| CE · detalle del depósito · «Datos principales» | Al elegir o cambiar el importador/exportador con el cliente vacío | `F/app/features/foreign-trade/components/DepositMainDataStage.vue:170-176` (`singleSuggestedCustomer`, `F/app/features/foreign-trade/composables/catalog.queries.ts:64`) |
| Facturación · Pendientes · «Asignar cliente y tipo» | Al abrir el modal con el cliente vacío | `F/app/features/billing/components/DepositClassificationDialog.vue:50-62` (`singleSuggestion`, `F/app/features/billing/utils/billing-deposit.ts:44-54`) |

Revisados y **fuera** por no ser el mismo caso (no deducen un tercero de otro tercero): el destinatario del cobro de báscula precargado con el cliente ya elegido del depósito (`FW/components/WeighbridgeChargeStep.vue`), el destinatario de «Facturar» precargado solo si es el mismo en todos los cobros (`DEC-115`), los datos del mismo vehículo en la recepción directa, y en Báscula la modalidad que sugiere el motivo de ingreso y la memoria de la sesión, que ya se marcan «precargado» con su botón para limpiar (`FW/components/PrefilledHint.vue`; WMS-6, BAS-06).

### 1.3 Códigos internos en textos visibles (punto 3)

Barrido de cadenas visibles (comentarios excluidos) en el FE y de mensajes del BE que llegan a la pantalla, a un aviso o a la auditoría:

| # | Dónde | Texto de hoy |
| --- | --- | --- |
| T1 | `FW/components/WeighbridgeReweighStep.vue:176` | «Diferencia con el manifiesto: … (la ve Comercio Exterior, AF-41).» |
| T2 | `FW/utils/charge-step.ts:60` | «Entrada duplicada: su cobro es de $0 (AF-47). …» |
| T3 | `F/app/pages/operations/weighbridge/process/[entryLogId].vue:430` | «Su cobro es de $0 (AF-47).» |
| T4 | `F/app/pages/operations/weighbridge/process/[entryLogId].vue:451` | «… para reemitir la guía (AF-34).» |
| T5 | `FW/components/ServiceCorrectionDialog.vue:151` y `:317` | «… con la placa o el conductor nuevos (AF-34).» y «… para reemitirla (AF-34).» |
| T6 | `F/app/features/warehouse/utils/inventory-labels.ts:18` y `inventory-display.ts:23` | Tipo de movimiento «Ajuste CE-7» (kárdex) |
| T7 | `BA/Warehouse/Commands/Reception/ReceptionDeclaredDifference.cs:130` y `:139` | Aviso a CE: «… si corresponde, ajuste la cantidad (CE-7).» |
| T8 | `BA/Warehouse/Commands/AdjustInventory/AdjustInventoryCommandHandler.cs:159` y `:202` | Auditoría «Ajuste CE-7 del producto …» y motivo del recálculo «ajuste CE-7 de …» |
| T9 | `BA/Billing/Common/Services/StorageBillingService.cs:209` | Motivo del valor mínimo «… facturada más de una vez (D12): …», que llega al aviso y a «¿Cómo se calculó?» (`DEC-117`) |

En el FE, «Ajustar cantidad» es el nombre de la función de CE (`F/app/features/foreign-trade/components/DepositAdjustDialog.vue:92`). Los registros (`logger.Log…`) y los comentarios de las migraciones no los ve el operario y quedan fuera.

### 1.4 Respuesta al punto 4: anular una entrada no anula siempre el depósito

`BA/Weighbridge/Common/Services/WeighbridgeEntryVoider.cs:43-175`, llamado por `VoidEntryCommandHandler` (entrada sin pesaje) y `VoidWeighingCommandHandler` (con pesaje):

- La anulación **saca del depósito la mercancía de ese camión** (movimiento de salida en el kárdex), borra sus unidades de carga, deja la entrada anulada y suelta el camión para registrarse de nuevo. El cobro de báscula se anula si está en borrador; si ya se emitió, queda para que Facturación lo revise, con aviso (`InvoiceCancellationPolicy`).
- **El depósito se anula solo si se queda sin camiones vigentes** (líneas 165-174). Si el documento trajo varios camiones, el depósito sigue con los demás y, si está confirmado, se recalcula su almacenamiento.
- **No se puede anular** si: el tiquete está en una salida vigente (por tiquete o global); la mercancía de ese camión ya está reservada o despachada en una salida; los levantes del producto no caben en lo que queda; una unidad de carga está en una salida; o, sin pesaje, Bodega ya la recibió.

### 1.5 Respuesta al punto 5: qué mueve un repesaje tardío

El repesaje pendiente (`BA/Weighbridge/Commands/Common/CompleteCycle/CompleteCycleHandler.cs:189-227`) y el repesaje de un ciclo ya cerrado (`BA/Weighbridge/Commands/Common/RecordWeighing/RecordWeighingHandler.cs:486-545`) hacen lo mismo con la entrada: el **peso de mercancía** pasa de lo declarado a indicador − tara real, con origen «Repesaje» (D21 del plan de F01), y se recalcula el neto físico. No miran el estado del depósito, sus levantes ni sus salidas. Efectos:

| Qué | ¿Cambia? |
| --- | --- |
| Peso de mercancía de la entrada y del depósito: detalle de CE, PDF del depósito, reportes de báscula y de facturación por depósito, tiquete reimpreso | **Sí** |
| Levantes: el «Ingreso» en peso es el peso de mercancía (D23 de F05), así que cambia el saldo de peso y aparece o cambia el aviso «Diferencia de peso» | **Sí** |
| Almacenamiento con tarifa por peso («Por umbral de peso», «Por tonelada o kilo con mínimo», «Por tramos» por peso): el peso del depósito es la base del cobro | **Sí, pero sin recálculo.** El repesaje no llama a `StorageRecalculationTrigger` (la corrección con «Modificar pesaje» sí: `ModifyFirstWeightHandler.cs:82-86`). La factura del período queda con el peso anterior hasta el próximo recálculo; si ya se emitió, depósito y factura dejan de cuadrar |
| Cantidades, stock, levantes registrados y su valor, la salida por tiquete y su guía (la guía no lleva peso), el cobro de báscula (el repesaje no cobra), el número del tiquete | No |

Además, en una salida por tiquete el camión **se va con la mercancía**: si vuelve a pasar cargado, el «repesaje» registra como tara un camión lleno y la mercancía cae a casi cero; si vuelve vacío, la tara es real. El sistema no puede distinguirlo.

**¿Se puede dejar el repesaje independiente?** Sí, sin migración: el repesaje se registra igual (pesaje, tara real, neto, tiquete) pero no reemplaza el peso de mercancía. **¿Conviene?** Sí cuando la mercancía ya tiene levantes, ya salió o el depósito está cerrado: ahí CE ya trabajó con el peso declarado y el repesaje solo descuadra. Antes de eso conviene que siga como hoy (D21), porque el peso real es el mejor dato para el cobro por peso. Las opciones están en P1 (§9); la recomendada es la B.

### 1.6 Trazabilidad del camión con depósito y salida (punto 6)

- El tipo del camión se decide con «Cargue» primero (`BA/Traceability/TruckKindRules.cs:78-82`, D9 de `plan-cerrado-f2-ajustes-pre-qa-2026-12-01.md`, `DEC-089`): si el camión se lleva una salida (por su servicio, su ciclo o **su placa** dentro de la ventana del ingreso, `MatchesByPlate`, líneas 103-113), es «Cargue» aunque haya creado un depósito.
- El expediente arma las secciones según ese tipo (`BA/Traceability/GetTraceabilityTruck.cs:53-90`): con «Cargue», documentos, pesaje de entrada, recepción y depósitos van vacíos; solo quedan la salida y sus depósitos de origen. El recorrido de «Cargue» tampoco tiene la báscula de la entrada ni Bodega (`TruckJourneyRules.cs:122-130`).
- Por eso, en el caso del punto 5 (entrada con depósito que sale con «Salida por tiquete de entrada», misma placa), el camión pasa de «Descargue» a «Cargue» en cuanto existe la salida y pierde la entrada y el depósito. Lo mismo le pasa a un camión que descarga y carga en la misma visita.
- El FE ya pinta las secciones que vengan en los arreglos (`FT/utils/truck-file.ts:504-521`); solo los rótulos de los pesos dependen de `file.kind === "Loading"` (línea 181).

---

## 2. Decisiones

### Propuestas (van con la aprobación del plan)

**Punto 1 — Manifiesto y país**

- **D1.** Historial › Entradas suma la columna **«Manifiesto»**, después de «Doc. entrada», con el `WarehouseStorageEntry.ManifestNumber` de la entrada y **«—»** sin él (el guion largo es el vacío de toda la app). Lleva filtro de texto en su columna (regla de `DEC-111`), sin orden. El Excel suma «N.º de manifiesto» después de «Doc. entrada».
- **D2.** El detalle de la entrada (drawer del historial y `cycles/[id]`), sección «1. Datos del vehículo y entrada»:
  - «Empresa y tipo» deja de mostrar el país en lugar del tipo, y se suma **«País»** con el país del vehículo (`vehicle.country`, «—» sin él).
  - En una entrada, **«N.º de manifiesto»** va junto a «Documento» («—» sin él).
  - El rótulo de la tarjeta del peso del manifiesto no cambia.

**Punto 2 — Cliente sugerido**

- **D3.** Reemplaza D26 de F07 (ajustes de la carga inicial) en lo que precarga: **el cliente nunca se llena solo.** Si el cliente está vacío y el importador (o exportador) tiene un solo cliente que trabaja con él (la misma regla de hoy), debajo de «Cliente» sale la sugerencia **«Sugerido: {cliente} · trabaja con {importador}»** con el botón **«Usar»**. El campo queda vacío hasta que el operario pulsa «Usar» o elige otro. La sugerencia se va al elegir un cliente y se recalcula al cambiar el importador. La lista del selector sigue con los sugeridos primero y «Trabaja con {importador}».
- **D4.** D3 se aplica en los dos lugares de §1.2: «Datos principales» de CE (al elegir o cambiar el tercero documental) y «Asignar cliente y tipo» de Facturación (al abrir). Un solo componente para los dos (`F/app/components/app/AppSuggestionHint.vue` o el que la fase FE-1 vea más cercano a `PrefilledHint`), con su spec. Lo demás de §1.2 queda como está.

**Punto 3 — Textos sin códigos internos**

- **D5.** Los textos T1 a T9 de §1.3 pierden el código y, si hace falta, dicen lo que el operario sí conoce:
  - T1: «Diferencia con el manifiesto: {±n} kg; Comercio Exterior la ve en el depósito.»
  - T2 y T3: «Entrada duplicada: su cobro es de $ 0 porque el camión ya se cobró en su primera entrada.» (T2 conserva «Solo se registra el destinatario.»).
  - T4 y T5: sin «(AF-34)»; el resto igual.
  - T6: «Ajuste de cantidad».
  - T7: «… si corresponde, corríjala con «Ajustar cantidad» del depósito.»
  - T8: «Ajuste de cantidad del producto …» y «ajuste de cantidad de …».
  - T9: sin «(D12)».
- **D6.** Guardia nueva en `F/test/unit/guards/source-guards.spec.ts`, junto a «textos visibles en español (CHG-90)»: ningún `.vue` ni `.ts` de `app/` (sin `app/pages/dev/`) tiene, fuera de comentarios, un código interno (`AF-n`, `DEC-n`, `CE-n`, `CHG-n`, `DEF-…`, `GAP-n`, `PI-n`, `MK-n`, `WMS-n`, `BAS-n`, `C-Fnn-nn`, `P-XXX-nn`, `(Dn)`) dentro de un literal de texto o de una plantilla. En el BE, la fase BE-1 deja una prueba en `Wms.Tests` que recorre los literales de `Wms.Application` y `Wms.Domain` con la misma expresión, excluidos los registros (`Log…`) y los comentarios; si sale frágil, la cambia por el barrido con `grep` en el cierre y lo dice.

**Punto 5 — Repesaje tardío (según P1; aquí, la opción B recomendada)**

- **D7.** El repesaje (pendiente o de un ciclo cerrado) de una entrada de depósito **no cambia el peso de mercancía** si se cumple alguna condición:
  - el depósito está Cerrado;
  - algún producto de esa entrada tiene levantes;
  - el tiquete de la entrada está en una salida vigente (por tiquete o global).

  El repesaje se registra igual: pesaje, tara real, neto físico (`PhysicalNetWeight`), tiquete y fecha. El peso de mercancía y su origen quedan como estaban. La regla va en una clase pura (`ReweighMerchandiseRules`) con sus pruebas en `Wms.Tests`.
- **D8.** Si no se cumple ninguna condición, el repesaje sigue como hoy (D21 de F01) y además **recalcula el almacenamiento** del depósito confirmado, como «Modificar pesaje» (`StorageRecalculationTrigger`, motivo «repesaje del camión {placa}»).
- **D9.** Báscula lo sabe antes de registrar. El detalle (C-F03-25/26/34) suma `reweighKeepsMerchandise`: el motivo en una frase o `null`. Con motivo, el paso «Repesaje» cambia la tarjeta «P. Mercancía» a «P. Mercancía (se conserva)» con el peso actual y su origen, muestra el neto del repesaje aparte («Neto del repesaje»), y el aviso del pie dice, por ejemplo: «El depósito 2026BA00002 ya tiene levantes: el repesaje queda registrado, pero no cambia el peso de la mercancía.»
- **D10.** Con motivo, al registrar, CE recibe el aviso «Repesaje sin cambio de peso» (tipo de notificación existente de avisos de báscula a CE, o uno nuevo si no hay uno que sirva) con el depósito, la placa, el tiquete, el peso conservado, el neto del repesaje y la diferencia. Si CE quiere usar el peso del repesaje, lo corrige con la edición de la entrada de hoy, que ya recalcula.

**Punto 6 — Trazabilidad**

- **D11.** Enmienda D9 de los ajustes previos a la QA (`DEC-089`): un camión con una entrada de depósito vigente **y** una salida es del tipo nuevo **«Descargue y cargue»** (`UnloadingAndLoading`). Sale con los filtros «Descargue» y «Cargue» (no tiene filtro propio). Su rótulo largo: «Descargue y cargue · depósito y salida de mercancía».
- **D12.** El expediente de un camión «Descargue y cargue» lleva **todo lo de los dos tipos**: documento y mercancía, pesaje de la entrada y el de la salida (si su tipo pesa), recepción de Bodega y cargue o salida de patio, la salida de mercancía con sus depósitos de origen, y los depósitos que trajo. Facturas (solo Administración) de los dos lados. El resumen nombra los depósitos que trajo y los de origen, sin repetir.
- **D13.** Su recorrido: Ingreso · Báscula (entrada y, si pesa, la salida; manda la de peor tono) · Bodega (solo si alguna entrada que no salió por tiquete tiene recepción pendiente o hecha) · Cargue o Salida de patio · Salida. El estado ahora sigue la regla de hoy sobre esos pasos.
- **D14.** En el FE, los rótulos de cada pesaje («Primer peso (bruto)» o «(tara)») salen del origen del pesaje (`source`: `Entry` es de entrada, `Cycle` de salida) y no del tipo del camión.

---

## 3. Contratos

Todos aditivos salvo C-APQ, que suma un valor al enum (FE y BE salen juntos):

| Contrato | Cambio |
| --- | --- |
| C-F03-22 (historial de entradas) | Fila: `manifestNumber: string \| null`. Consulta: `manifestNumber` (contiene, sin acentos ni mayúsculas, como `document`) |
| C-F03-25/26/34 (detalle) | `manifestNumber: string \| null`; `reweighKeepsMerchandise: string \| null` (D9; `null` fuera de entradas de depósito) |
| C-F03-11 (registrar pesaje) | Respuesta: `merchandiseWeightKept: boolean` (D7) |
| C-APQ-01/02 (Trazabilidad) | `kind` suma `UnloadingAndLoading`; el filtro `kind=unloading` o `loading` lo incluye |

---

## 4. Archivos

| Fase | Archivos |
| --- | --- |
| BE-1 | `BA/Weighbridge/Queries/GetHistoryEntries/*` (D1); `BA/Weighbridge/Queries/GetWeighbridgeDetail/*` (D2, D9); `BA/Weighbridge/Commands/Common/CompleteCycle/CompleteCycleHandler.cs`, `BA/Weighbridge/Commands/Common/RecordWeighing/RecordWeighingHandler.cs` y la regla nueva `BA/Weighbridge/Common/Services/ReweighMerchandiseRules.cs` (D7, D8); el aviso de D10; `ReceptionDeclaredDifference.cs`, `AdjustInventoryCommandHandler.cs`, `StorageBillingService.cs` (D5); `BA/Traceability/TruckKindRules.cs`, `GetTraceabilityTruck.cs`, `GetTraceabilityTrucks.cs`, `TruckJourneyReader.cs`, `TruckJourneyRules.cs`, `TruckStatusRules.cs`, `TruckSummaryRules.cs` (D11 a D13); pruebas en `Wms.Tests` y `Wms.IntegrationTests` |
| FE-1 | `FW/contracts/history.ts`, `F/app/pages/operations/weighbridge/history/index.vue` (D1); `FW/contracts/detail.ts`, `FW/components/WeighbridgeEntryDetail.vue` (D2); `FW/components/WeighbridgeReweighStep.vue`, `FW/utils/reweigh.ts` (D9, T1); `FW/utils/charge-step.ts`, `process/[entryLogId].vue`, `ServiceCorrectionDialog.vue`, `inventory-labels.ts`, `inventory-display.ts` (D5); `DepositMainDataStage.vue`, `DepositClassificationDialog.vue`, `billing-deposit.ts`, `catalog.queries.ts` y el componente de D4 (D3, D4); `FT/contracts/traceability.ts`, `FT/utils/traceability-display.ts`, `FT/utils/truck-file.ts` (D11, D14); la guardia de D6; specs |
| I | Docs: este plan, `planes/README.md`, `contexto/decisiones.md` (`DEC-118`), `contexto/estado.md` |

---

## 5. Fases

| Fase | Qué | Criterio de salida |
| --- | --- | --- |
| **BE-1** | D1, D2 (BE), D5 (T7 a T9), D6 (BE), D7 a D10, D11 a D13 | Compuertas del BE (`dotnet build`, `Wms.Tests`, `Wms.IntegrationTests`); pruebas de `ReweighMerchandiseRules` (las tres condiciones y ninguna), del recálculo tras el repesaje, de `TruckKindRules` con entrada y salida, del filtro `kind` y del expediente mixto; sin migración (`has-pending-model-changes` limpio) |
| **FE-1** | D1 a D6 (FE), D9, D14 | `yarn test`, `yarn typecheck` en cero, `yarn lint` sin subir errores, `yarn build`; la guardia de D6 en verde sobre el código final |
| **I** | QA en navegador (§6), docs y `DEC-118` | QA-AB-01 a 10 pasan; docs con commit y push en `main` |

BE-1 y FE-1 corren a la vez: FE-1 programa contra el contrato de §3 y la fase I los compara. La fase I va al final.

---

## 6. QA (local, navegador)

| Caso | Qué se comprueba |
| --- | --- |
| QA-AB-01 | Historial › Entradas: «Manifiesto» con el número o «—»; el filtro de la columna encuentra por parte del número; el Excel lo trae |
| QA-AB-02 | Detalle de una entrada: «País» del vehículo y «N.º de manifiesto»; «Empresa y tipo» ya no muestra el país |
| QA-AB-03 | CE · «Datos principales»: elegir un importador con un solo cliente sugerido deja «Cliente» vacío y muestra «Sugerido: … · Usar»; «Usar» lo llena; cambiar el importador cambia o quita la sugerencia |
| QA-AB-04 | Facturación · «Asignar cliente y tipo»: abre con el cliente vacío y la sugerencia; guardar sin pulsar «Usar» no asigna cliente |
| QA-AB-05 | Paso «Repesaje», entrada sin levantes ni salida: aviso sin «AF-41»; el peso de mercancía cambia y la factura del período en borrador se recalcula |
| QA-AB-06 | Paso «Repesaje», entrada con levantes, con su tiquete en una salida por tiquete o con el depósito cerrado: «P. Mercancía (se conserva)», «Neto del repesaje» y el aviso; tras registrar, el peso de mercancía y Levantes no cambian, y CE recibe el aviso |
| QA-AB-07 | Cobro de una entrada duplicada y cambio de conductor de una salida con guía: textos sin códigos |
| QA-AB-08 | Kárdex de un ajuste: «Ajuste de cantidad»; aviso de diferencia en recepción sin «(CE-7)» |
| QA-AB-09 | Trazabilidad: la entrada con depósito que salió con «Salida por tiquete de entrada» sale como «Descargue y cargue», con documento, pesaje, depósito y la salida; aparece con los filtros «Descargue» y «Cargue» |
| QA-AB-10 | Trazabilidad: un descargue, un cargue y un solo pesaje se ven como antes |

---

## 7. Riesgos

- **El neto físico también se lee en Facturación y en la validación del depósito** (`InvoiceOperations.cs:58`, `DepositValidationMath.cs:34`). BE-1 confirma que, con D7, ninguno cambia cifras de levantes ni del cobro. Si alguno lo hace, se detiene y pregunta antes de seguir.
- **`MatchesByPlate` puede unir una salida de otro día a un ingreso abierto de la misma placa.** Con D11 ese camión pasa a «Descargue y cargue» en vez de perder la entrada. No cambia la regla de la placa.
- **La guardia de D6 puede dar falsos positivos** (por ejemplo, una ruta o un id con un patrón parecido). Se ajusta la expresión, no el texto, y se dice en el cierre.
- El valor nuevo de `kind` rompe un FE viejo contra un BE nuevo (Zod). Se despliegan juntos, como siempre.

---

## 8. Fuera de este plan

- Cambiar el «Ingreso» en peso de Levantes al manifiesto (pendiente del 2026-12-14; solo si un operario lo pide). *(resuelto por `DEC-124`, 2026-12-17: CE edita el P. mercancía en «Editar ingreso», como el legacy, y el levante cuadra con la declaración sin cambiar D23 de F05)*
- Bloquear el repesaje o la salida por tiquete de una entrada «Por repesar».
- Las precargas de §1.2 que no deducen un tercero de otro.

---

## 9. Preguntas para el usuario

- **P1 — Repesaje tardío (punto 5).**
  - **A.** Como hoy (el repesaje siempre cambia el peso de mercancía), más el recálculo del almacenamiento (D8) y un aviso a CE cuando el depósito tenga levantes o esté cerrado. Las cifras del levante se siguen moviendo.
  - **B (recomendada).** D7 a D10: el repesaje cambia el peso solo mientras la mercancía no tenga levantes, no haya salido y el depósito no esté cerrado. Después, se registra pero no cambia el peso, y CE decide.
  - **C.** El repesaje nunca cambia el peso de mercancía: siempre es un dato de báscula, y CE lo adopta a mano si quiere. Cambia D21 de F01 para todos los depósitos, también para el cobro por peso.

  **Respuesta del usuario (2026-12-15): B** («Apruebo con B»). Rigen D7 a D10 tal como están.

---

## 10. Cierres de las fases

| Fase | Estado | Commit |
| --- | --- | --- |
| BE-1 | **Cerrada el 2026-12-15**, sin migración. D1, D2, D5 (T7 a T9), D6 (guardia en `Wms.Tests`, sin falsos positivos), D7 a D10 y D11 a D13; contrato de §3 sin cambios de nombres (coincide con FE-1). `Wms.Tests` 3964/3964; integración nueva del repesaje 5/5 y de Trazabilidad 12/12; regresión de lo tocado 534/535 (un choque de placa aleatoria en `GoodsExitFlowTests`, ajeno, pasa al repetir). Desvíos aceptados: el recálculo (D8) solo con el depósito Confirmado y, con el aviso, después del commit, sin revertir el repesaje si fallan; «Modificar pesaje» tampoco cambia el peso de una entrada con motivo de D7 (gana D7); el expediente mixto muestra todas las recepciones y solo el paso Bodega excluye las entradas con tiquete en una salida. **Abierto:** el aviso de D10 usa el tipo existente `WeightModified`, que en la semilla llega solo a Administración (§11) | BE `f2c02265` |
| FE-1 | **Cerrada el 2026-12-15.** D1 a D6, D9, D11 y D14 del frontend; componente `AppSuggestionHint`; la guardia de D6 encontró exactamente T1 a T6 y queda en cero. Specs tocados y guardias: 403 en 70 archivos; vecinos de Facturación, CE y Bodega: 793 en 90; `typecheck` 0; ESLint de los 39 archivos tocados: 0 errores. Desvíos aceptados: T3 lleva solo la segunda parte del texto de D5 (el título ya dice «Entrada duplicada guardada.»); la sugerencia de CE sale al elegir o cambiar el tercero, no al abrir (D4); Trazabilidad no colorea los tipos; la diferencia con el manifiesto del repesaje usa el neto del repesaje también cuando el peso se conserva. Suite completa, `build` y QA, en la fase I | FE `2a36cf8` |
| BE-2 | **Cerrada el 2026-12-15.** D15: tipo `ReweighWithoutWeightChange` («Repesaje sin cambio de peso»), el 32 del catálogo, módulo Báscula, para Comercio Exterior y Administración, sin correo; el aviso de D10 lo usa y `WeightModified` no cambia. Migración `20261215211237_AddReweighWithoutWeightChangeNotificationType`, solo de datos (la fila del tipo y sus dos roles; `Down` las borra), sin aplicar; `has-pending-model-changes` limpio. `dotnet build` sin avisos nuevos; `Wms.Tests` 3964/3964; integración de notificaciones y Báscula 242/242 (CE y Administración reciben el aviso) | BE `75aae034` |
| I | **Cerrada el 2026-12-15.** Contratos de §3 coinciden (`merchandiseWeightKept` obligatorio en el BE y opcional en el FE, compatible). Migración de BE-2 aplicada solo en la base local `wmsdb`. Compuertas antes → después: `build` 0 errores (70 avisos, sin cambio); `Wms.Tests` 3914 → 3964/3964; `Wms.IntegrationTests` 1309 → 1315/1315; `yarn test` 1907 → 1929/1929; `typecheck` 0; ESLint 44 errores y 144 avisos, sin cambio; `yarn build` exit 0. QA-AB-01 a 10 PASAN, salvo el rótulo del kárdex de QA-AB-08, no verificable en local (falta el parámetro `INVENTORY_ADJUSTMENT_ADMIN_EMAIL`). Defecto DEF-F11-044 (MAJOR, corregido): el FE no conocía el tipo de aviso nuevo. Documentos: `DEC-118`, PI-21 ampliada y PI-34, `estado.md`, informe `informe-qa-ajustes-bascula-ce-trazabilidad-2026-12-15.md` con 32 evidencias. Sin fusión ni despliegue: esperan la QA del usuario; el despliegue lleva `migrate` | FE `b6fd118`, docs `e402083` |
| QA del usuario | **Ajuste del 2026-12-15:** la sugerencia de «Cliente» se veía poco; el ícono y «Usar» de `AppSuggestionHint` pasan al color de advertencia (`text-orange-600`, botón `warn` con borde, como «Registrar tasa»). Spec del componente, vecinos y guardias 67/67; `typecheck` 0; ESLint de lo tocado 0; verificado en «Datos principales» de 2026BA00025. PI-34 al día | FE `1ad8e85` |
| QA del usuario | **Segundo ajuste del 2026-12-15 (D9):** el «Neto del repesaje» confundía al estar en una tarjeta del mismo tamaño que el peso que se conserva; deja de ser tarjeta y va debajo de «P. Mercancía (se conserva)» en una línea pequeña y gris («Neto del repesaje: {n} kg»). Specs del paso, `reweigh` y guardias 61/61; `typecheck` 0; ESLint de lo tocado 0; verificado en el paso «Repesaje» de QAB505 sin registrar | FE `951b9a3` |
| QA del usuario | **Decisión del usuario del 2026-12-15 (D9):** con el peso conservado, «Diferencia con el manifiesto» se mide con ese peso y no con el neto del repesaje (en su ejemplo, +200 kg y no +580 kg); sale desde que abre el paso y no cambia al digitar la tara. Reemplaza el desvío de FE-1 anotado en §10. Specs del paso, `reweigh` y guardias 62/62; `typecheck` 0; ESLint de lo tocado 0; verificado en QAB505 sin registrar (0 kg con cualquier tara) | FE `9f397fd` |
| QA del usuario | **DEF-F11-045 (MAJOR), aprobado por el usuario el 2026-12-15:** «Editar ingreso» de CE mostraba y enviaba indicador − tara del repesaje en lugar del peso conservado por D7, y guardar otro dato lo cambiaba en silencio. Ahora muestra y envía el peso guardado («Se conserva»), mide la diferencia con él y sugiere el neto del repesaje con «Usar» (PI-34; `AppSuggestionHint` suma `reason`); solo recalcula con «Usar» o al cambiar a mano el indicador o la tara. La corrección de Báscula no tenía el hueco. CE, componentes, Facturación y guardias 237/237; `typecheck` 0; ESLint de lo tocado 0; verificado en ZAA2340 sin guardar | FE `e6b1629` |
| QA del usuario | **Nota de la tara (DEF-F11-045), pedida por el usuario el 2026-12-15:** con el peso conservado, la nota bajo «P. vehículo / tara» dice «Tara real del repesaje; la mercancía conserva el peso del primer pesaje.»; la casilla sigue con la tara del repesaje (guardarla con otro valor corregiría el pesaje). `EntryEditForm` y guardias 61/61; `typecheck` 0; ESLint de lo tocado 0; verificado en ZAA2340 | FE `e50e8c0` |
| Despliegue | **QA del usuario aprobada y despliegue, 2026-12-15** («QA aprobada, fusiona en develop y despliega»): fusión `--no-ff` en `develop` (BE `6829c282`, FE `f0cb6a1`; `yarn test` 1933/1933), CHANGELOG y etiqueta anotada `v1.0.0-rc.4` en los dos repos. Staging: respaldo `4767285e` (`Succeeded`), imagen del backend, `migrate` (50 de 50, 6 roles), `up` y frontend; `smoke` OK con `GET version` en `1.0.0-rc.4`. Verificado con el Admin, sin guardar nada: pie «v1.0.0-rc.4», Pendientes 131 antes y después, 32 tipos de notificación con «Repesaje sin cambio de peso» (CE y Admin, sin correo), columna «Manifiesto» en Historial › Entradas | BE `74fb1323`, FE `2f913d3` |

---

## 11. Decisión del usuario sobre el aviso de D10 (2026-12-15)

BE-1 implementó el aviso de D10 con el tipo existente `WeightModified` («Modificación de peso o repesaje»). En la semilla (`B/Wms.Domain/Notifications/NotificationTypeCatalog.cs`, sembrada con `HasData`), ese tipo llega solo a Administración, así que Comercio Exterior no recibía el aviso. El paso «Repesaje» de FE-1 dice «Comercio Exterior recibió el aviso». Ante las tres opciones (A: un tipo nuevo; B: sumar CE al tipo existente; C: configurarlo a mano en cada ambiente), el usuario respondió **«A, tipo nuevo»**.

- **D15.** Enmienda D10 y la línea «Migración: ninguna» del encabezado. El aviso usa un tipo nuevo:
  - código `ReweighWithoutWeightChange`, al final del catálogo (el 32);
  - nombre «Repesaje sin cambio de peso»;
  - evento «Báscula registra un repesaje que no cambia el peso de la mercancía: el depósito está cerrado, el tiquete está en una salida o hay levantes»;
  - módulo Báscula, roles Comercio Exterior y Administración, sin correo (editable desde la pantalla de notificaciones, como los demás).

  `WeightModified` no cambia.
- **Migración:** una, solo de datos (`AddReweighWithoutWeightChangeNotificationType`), generada con `dotnet ef` desde el catálogo. La aplica la fase I en la base local; el despliegue a staging lleva `migrate`.
- **Fase BE-2** (en la sesión de BE-1, sobre la misma rama): el tipo, la semilla, la migración, el aviso de D10 con el tipo nuevo y sus pruebas.

