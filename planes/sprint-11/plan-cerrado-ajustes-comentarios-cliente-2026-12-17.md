# Plan cerrado — Ajustes por los comentarios del cliente: tipo de mercancía opcional, pesos de Báscula sin motivo y pesos de CE como el legacy

> **Fecha:** 17 de diciembre de 2026.
>
> **Estado:** **En `develop` y en staging como `v1.0.0-rc.8` el 2026-12-17** («Sí, fusiona y despliega»; fusiones BE `517063da`, FE `5790726`; CHANGELOG BE `a77be50b`, FE `c714347`; respaldo previo `654cc788`; sin migraciones). Ejecutado el 2026-12-17 (BE `83224c79`, FE `ae2974d` y, con la adenda §10, `f8a520f`; docs `eebe0e7` y `e489338`, `DEC-124`); QA del usuario aprobada. Aprobado por el usuario el 2026-12-17, con P1 = A y P2 = A («Apruebo, arranca BE-1»). Una sesión por fase, orquestada (notas en `.orquestacion/ajustes-comentarios-cliente/`).
>
> **Origen:** comentarios del cliente del 2026-12-17, aclarados con el usuario en la misma fecha. De los nueve puntos, seis eran de capacitación (tasa automática, lo más reciente arriba, país de la placa, N.º de producto, etiqueta general o por vehículo, cantidades en Báscula) y quedan fuera. Este plan cubre los otros tres:
> 1. **Tipo de mercancía.** CE lo confundía con el producto y con la «naturaleza» del legacy. Decisión del usuario: «Dejarlo solo opcional, la etiqueta conservar la misma "Tipo de Mercancía"».
> 2. **Corrección de pesos en Báscula.** El cliente: «Al momento de hacer una corrección de peso no debería pedir motivo de corrección […] si por ejemplo son 20 vehículos»; «El motivo de la corrección debería ir en el caso de báscula al momento de eliminar un tiquete en su totalidad»; y que la corrección no deje registro. El usuario aceptó la propuesta: sin motivo, sin el peso tachado en pantalla y **con la auditoría interna conservada**.
> 3. **Pesos en «Editar ingreso» de CE.** El cliente pide poder editar el peso de la mercancía y que todo se recalcule para que cuadre con el levante y la declaración. Decisión del usuario: «Dejarlo igual al legacy la edición de pesos» (CE › Tickets Ingresos).
>
> **Base:** BE `develop` `cc93fa69`; FE `develop` `0ab286c`; docs `main` `e1cafb7`.
>
> **Rama:** `ac/ajustes-comentarios-cliente` en BE y FE, desde `develop`. Pasa a `develop` solo con la QA del usuario.
>
> **Migraciones:** ninguna. **Contratos:** sin campos nuevos ni quitados; cambian validaciones (§2).
>
> **Rutas:** `B/` = `Backend/wms-api/`, `F/` = `Frontend/wms/app/`, `L/` = `bodegas-legacy/modulos/mod_bascula/`.

---

## 1. Estado actual (con su fuente)

### 1.1 Tipo de mercancía

- Confirmar el depósito exige el tipo: `B/Wms.Application/ForeignTrade/Common/Services/DepositConfirmationRequirements.cs:125-127` (código `MERCHANDISE_TYPE`), y el requisito cuenta en la etapa «Datos principales» (`DepositStageRules.cs:86-87`). Lo fijó D57 del plan de F08 ronda 2 (`sprint-11/f08-operacion-facturas/plan-cerrado-f2-f08-ajustes-ronda-2-2026-12-01.md:529`, respuesta del usuario del 2026-12-01).
- En CE, `F/features/foreign-trade/components/DepositMainDataStage.vue:449` dice «Obligatorio para confirmar.», y `DepositStageDetail.vue:132-133` lleva el requisito a esa etapa.
- El catálogo es la clase de tarifa de `DEC-084` («Cebolla fresca», «Repuestos · tractomula»…), no la naturaleza. El legacy tenía aparte «Naturaleza de mercancía» (Peligrosa, Perecible, Delicada…) por entrada; la v2 no la tiene, y este plan no la agrega.
- Sin tipo, el almacenamiento se cobra con la tarifa del cliente para «Todos» o con la base (`B/Wms.Application/Billing/Services/BillingResolver.cs:170-220`, `RuleSpecificity`). Facturación ya ve esos depósitos en «Depósitos sin cliente o tipo», con la columna «Mercancía» y el motivo «Falta» (`F/features/billing/components/PendingAssignmentsDialog.vue:56, 66`). Al asignar el tipo, el borrador del período se recalcula; si la factura ya salió, llega un aviso (D56 de F08 ronda 2).

### 1.2 Motivo en las correcciones de Báscula

| Dónde | Cuándo pide motivo | Fuente |
| --- | --- | --- |
| «Editar» de una entrada de depósito (proceso de Báscula) | Ciclo completo | FE `F/pages/operations/weighbridge/process/[entryLogId].vue:508-511, 866-872`; BE `B/Wms.Domain/Services/EntryCorrectionRules.cs:82-97` (`EnsureReason`), usado en `EntryCorrectionService.cs:144` |
| «Corregir» una salida o un solo báscula | Ciclo completo | FE `F/features/weighbridge/components/ServiceCorrectionDialog.vue:57, 105-120` y `utils/service-correction.ts:40`; BE `UpdateServiceRecordCommandHandler.cs:66-70` (D35 de F03) |
| «Modificar pesaje» (página del ciclo) | Siempre (10 caracteres o más) | FE `F/features/weighbridge/components/ModifyWeighingDialog.vue:46, 216-226`; BE `ModifyFirstWeightValidator.cs:16-18` y `ModifySecondWeightValidator.cs:16` |
| Datos de Vigilancia (motivo de ingreso, fecha, placa) | Ciclo completo, o usuario sin rol Báscula | `F/features/entries/utils/correction-reason.ts:5`, `RegistrationVigilanceSection.vue:70` |
| Fecha del pesaje | Siempre | `ModifyWeighingDateValidator.cs` |
| Anular (entrada, salida, solo báscula, cobro, pesaje) | Siempre | `WeighbridgeEntryDialogs.vue:131-180`; `VoidEntry`, `VoidServiceRecord`, `VoidWeighing` |

**Rastros de una corrección de peso:**
- En pantalla, «Pesajes del ciclo» muestra el peso anterior tachado con «Corregido: {motivo}» (`F/features/weighbridge/components/WeighbridgeWeighingSummary.vue:56-62, 137`; datos en `utils/entry-detail.ts:198-213` y `pages/operations/weighbridge/cycles/[id].vue:79-80`). Lo usan el detalle en la fila de los historiales (`DEC-119` D19), la pantalla completa del ciclo y el detalle de la entrada.
- El aviso «Peso modificado» (`WeightModified`) a CE y Admin, con «Razón: …», desde cuatro emisores: `EntryCorrectionService.cs:1060-1076`, `UpdateServiceRecordCommandHandler.cs:326-330`, `ModifyFirstWeightHandler.cs:89-94` y `ModifySecondWeightHandler.cs:113-118`.
- La auditoría interna (`audit_logs`) y los campos del pesaje `OriginalWeight`, `WeightModifiedAt`, `WeightModifiedById` y `WeightModificationReason` (`B/Wms.Domain/Entities/Weighbridge/WeighbridgeWeighing.cs:43-51`). Sin motivo se guarda «Corrección en el registro de báscula» (`CorrectEntryLogCommand.ScaleRegistrationReason`).
- El tiquete, los reportes y los Excel no muestran correcciones (búsqueda de `OriginalWeight` y `modificationReason`: solo los DTO de detalle y el resumen de pesajes).

### 1.3 Pesos en «Editar ingreso» de CE

**v2** (`F/features/foreign-trade/components/EntryEditForm.vue`, sección 4; captura del usuario del 2026-12-17):

| Campo | v2 hoy | Legacy (CE › Tickets Ingresos › Editar) |
| --- | --- | --- |
| P. indicador | Editable (`:687`) | Solo lectura hasta «Capturar», que trae la lectura de la báscula y deja el campo editable (`L/modificarentrada.php:462-467, 903-904, 1032`) |
| P. vehículo / tara | Editable, «Digitada» (`:698-708`) | Calculada: indicador − mercancía, con cada tecla (`L/modificarentrada.php:836-842, 1036`) |
| P. manifiesto | Editable, no mueve nada (`:716-726`) | Editable, no mueve nada (`:1041`) |
| P. mercancía | Calculada: indicador − tara (`:216-230, 733-736`) | **Editable** (`:1044`) |
| Motivo | No pide (motivo fijo `ENTRY_REASON`) | No pide |

- El menú del legacy está en `bodegas-legacy/menus/menuizquierda.php:208` («Tickets Ingresos», sección Comercio Exterior). La repesa del legacy no se toca al editar: su actualización de la tara está comentada (`L/repesarentrada.php:63`).
- «Capturar» se habilita solo con la lectura de la báscula disponible (`consultapesa.php` lee la tabla `peso`, `L/modificarentrada.php:765-790`). La v2 no lee la báscula: el peso se digita, diferencia intencional (`analisis/auditoria-paridad-integral-2026-10-23/modulos/02-bascula/03-reglas-negocio.md`, R-30). En la v2, lo equivalente a «Capturar y cambiar» es digitar el indicador. Precisión del usuario del 2026-12-17: «el legacy sí le permite a CE modificarlo, presiona capturar y le permite cambiarlo».
- **Backend:** la corrección ya guarda el peso de mercancía que llega (`EntryCorrectionService.cs:458-462`, `WarehouseStorageEntry.CorrectMerchandiseWeight`), lo valida mayor que cero y no mayor que el indicador (`B/Wms.Domain/Services/MerchandiseWeightRules.cs:19-29`) y calcula la tara sin repesaje como indicador − mercancía (`:34-36`). Hoy también acepta del actor CE una tara del repesaje distinta y modifica ese pesaje (`EntryCorrectionService.cs:434-447`).

### 1.4 Pesos del registro de Báscula: legacy y v2

| Campo | Legacy, nueva entrada (`L/registrarentradabascula.php:643-650, 742, 846-858`) | Legacy, modificar (`L/modificarentradabascula.php:403-408, 776-783, 951-963`) | v2, registro y «Editar» (`F/features/weighbridge/components/RegistrationWeights.vue`, `utils/registration-weights.ts:32-50`) |
| --- | --- | --- | --- |
| P. indicador | «Capturar» o digitado | Solo lectura hasta «Capturar» | Digitado (sin lectura de la báscula, R-30) |
| Tara | Calculada: indicador − mercancía, no se digita | Igual | Igual; con repesaje, la real, solo lectura |
| P. manifiesto | Al digitarlo, **siempre** copia su valor a la mercancía | Editable; no mueve la mercancía | Copia su valor a la mercancía **mientras la mercancía siga el manifiesto** (vacía o igual al manifiesto anterior) |
| P. mercancía | Editable; recalcula la tara | Igual | Igual; además, no mayor que el indicador |
| Motivo al corregir | No pide | No pide | Pide con el ciclo completo (lo quita el cambio 2) |

La v2 de Báscula ya calcula los pesos como el legacy. Quedan tres diferencias:
- la lectura de la báscula, que es intencional;
- el manifiesto que, ya digitada otra mercancía, no la pisa;
- el motivo, que quita el cambio 2.

Este plan no toca las dos primeras (§6).
- **Levantes:** en la v2, el «Ingreso» en peso es la suma del P. mercancía (D23 de F05, `NationalizationRules.EntryWeight`); en el legacy, la suma del P. manifiesto (`bodegas-legacy/modulos/mod_levantes/registrarlevante.php:451`). Con P. mercancía editable, el levante de la v2 cuadra con la declaración sin cambiar D23.
- «Modificar pesaje» (Admin, Báscula, Facturación) corrige el indicador y la tara aunque el depósito esté confirmado (`ModifyFirstWeightHandler.cs:30-66`, sin chequeo del depósito).

## 2. Decisiones

### Cambio 1 — Tipo de mercancía opcional

- **D1 — Confirmar ya no exige el tipo.** `DepositConfirmationRequirements.Evaluate` deja de sumar `MERCHANDISE_TYPE`, y el código sale de `DepositStageRules.MainDataRequirementCodes`. Si la constante y `HasMerchandiseType` del snapshot quedan sin uso, se quitan (`DepositConfirmationSnapshotReader.cs:123`, `DepositOverviewReader.cs:224`). Revierte D57 de F08 ronda 2. El FE quita `MERCHANDISE_TYPE` del mapa de etapas (`DepositStageDetail.vue:132-133`).
- **D2 — La etiqueta sigue «Tipo de mercancía»** (decisión del usuario). Solo cambia la ayuda de `DepositMainDataStage.vue:449`: «Opcional. Si queda vacío, lo asigna Facturación.». El campo, el «+» y el guardado no cambian.
- **D3 — Sin tipo, Facturación lo resuelve como antes de D57:** tarifa «Todos» o base hasta que se asigne; el depósito sale en «Depósitos sin cliente o tipo»; al asignarlo, se recalcula el borrador o llega el aviso de factura ya facturada (D56). Facturación no cambia. La carga inicial no pasa por Confirmar.

### Cambio 2 — Correcciones de peso en Báscula sin motivo

- **D4 — «Editar» de una entrada de depósito sin motivo.** `EntryCorrectionRules.EnsureReason` deja de exigirlo a Báscula con el ciclo completo: el motivo pasa a ser opcional para todos, y si llega, sigue entre 10 y 500 caracteres. El proceso de Báscula pierde la sección «Motivo de la corrección» y su chequeo (`[entryLogId].vue:508-511, 866-872`).
- **D5 — «Corregir» de salida y solo báscula sin motivo.** `UpdateServiceRecordCommandHandler` deja de exigirlo con el ciclo completo (`:66-70`); el diálogo pierde el campo «Motivo de la corrección» y `correctionNeedsReason` sale si queda sin uso.
- **D6 — «Modificar pesaje» sin «Razón de la modificación».** Los validadores de primer y segundo pesaje aceptan la razón vacía (si llega, máximo 500); los handlers guardan `ScaleRegistrationReason` cuando no llega. El diálogo pierde el campo.
- **D7 — El motivo sigue al anular,** como pidió el cliente: entrada, salida, solo báscula, cobro y pesaje, sin cambios. La corrección de los datos de Vigilancia (motivo de ingreso, fecha y placa) y de la fecha del pesaje **sigue pidiendo motivo** (P1 = A): no cambian `CorrectEntryLog`, `correction-reason.ts`, `RegistrationVigilanceSection.vue` ni `ModifyWeighingDateValidator.cs`.
- **D8 — Sin el peso tachado en pantalla.** «Pesajes del ciclo» muestra solo el peso vigente: sale el peso anterior tachado con «Corregido: …» de `WeighbridgeWeighingSummary.vue` y los campos que lo alimentan en `entry-detail.ts` y en `cycles/[id].vue`. Aplica al detalle en la fila de los tres historiales, a la pantalla completa del ciclo y al detalle de la entrada. El API sigue devolviendo `originalWeight` y `modificationReason` (sin cambio de contrato).
- **D9 — La auditoría interna se conserva** (propuesta aceptada por el usuario el 2026-12-17): `audit_logs` y los campos de corrección del pesaje siguen guardando quién, cuándo, el peso anterior y el motivo fijo. Solo Admin la ve, en Administración › Auditoría. El tiquete, los reportes y los Excel ya no muestran correcciones: no cambian.
- **D10 — El aviso «Peso modificado» se mantiene, sin «Razón»** (P2 = A). Los cuatro emisores (`EntryCorrectionService.cs:1060-1076`, `UpdateServiceRecordCommandHandler.cs:326-330`, `ModifyFirstWeightHandler.cs:89-94`, `ModifySecondWeightHandler.cs:113-118`) siguen avisando a CE y Admin en los mismos casos de hoy, y el texto deja de llevar «Razón: …» (ni el motivo fijo). Si una llamada al API trae un motivo, tampoco se agrega: el aviso no muestra motivos.

### Cambio 3 — Pesos de «Editar ingreso» de CE como el legacy

- **D11 — Los cuatro pesos como el legacy** (`L/modificarentrada.php:462-467, 836-842, 1029-1044`), con el indicador digitado porque la v2 no lee la báscula (§1.3):
  - **P. indicador:** editable, como hoy. Es el equivalente a «Capturar» y cambiarlo del legacy. Al cambiarlo, la mercancía no cambia y la tara se recalcula, como `calculaTaras` del legacy.
  - **P. vehículo / tara:** solo lectura, calculada como indicador − mercancía y recalculada con cada cambio del indicador o de la mercancía, con la nota «P. indicador − P. mercancía». Deja de digitarse, como en el legacy.
  - **P. manifiesto:** editable; no mueve los demás.
  - **P. mercancía:** editable (`InputNumber`, es-CO, hasta 2 decimales).
  - «Diferencia con el manifiesto» se mantiene. Sin motivo, como hoy.
- **D12 — Con repesaje (tara real):**
  - La tara muestra la del repesaje, solo lectura, y no cambia, como en el legacy, que no toca la repesa. Se corrige con «Modificar pesaje».
  - Cambiar el indicador recalcula la mercancía como indicador − tara real, igual que el registro de Báscula (`merchandiseAfterIndicator`).
  - P. mercancía sigue editable y guarda lo digitado, aunque difiera del neto («Se conserva», `DEC-118`). Si difiere del neto, sale la sugerencia «Neto del repesaje» con «Usar» (`AppSuggestionHint`), que lo copia al campo.
  - `weightsEdited` y el recálculo por cambio de la tara desaparecen.
- **D13 — Validación de P. mercancía,** con los mensajes del backend (`MerchandiseWeightRules`):
  - si la entrada tiene indicador, es obligatorio, mayor que cero y no mayor que el indicador;
  - sin indicador (entradas sin pesaje), es opcional y la tara muestra «—».
  - Se envían el indicador digitado, la tara del repesaje guardada (sin cambio) y la mercancía digitada.
- **D14 — El backend respalda D11.** Una regla pura en `EntryCorrectionRules`, usada en `ApplyWeightsAsync` (`EntryCorrectionService.cs:434-447`), rechaza con 400 a CE si la tara del repesaje difiere de la guardada: «Comercio Exterior no corrige la tara del repesaje: la corrige Báscula con «Modificar pesaje».». El indicador de CE sigue como hoy. Báscula no cambia.
- **D15 — Levantes y facturación sin cambio de reglas.** D23 de F05 queda: el «Ingreso» de Levantes es la suma del P. mercancía, así que corregirlo hace cuadrar el levante con la declaración. Guardar recalcula el almacenamiento como hoy (`EntryCorrectionService.cs:458-462`). Queda resuelto, por esta vía, el pendiente «Levantes: peso de ingreso ≠ legacy» del 2026-12-14.

## 3. Fases

| Fase | Repo | Qué | Criterio de salida |
| --- | --- | --- | --- |
| BE-1 | BE | D1, D4, D5, D6, D9, D10 (según P2), D14 y, según P1, D7. Pruebas: `DepositConfirmationRequirementsTests` (sin tipo confirma), `EntryCorrectionRulesTests` (motivo opcional para Báscula; regla de D14), integración de `EntryCorrectionTests`, `ServiceRecordCorrectionTests`, `WeightModificationAuthorTests`, `ModifyWeightMerchandiseTests` y `LateCustomerBillingTests` (`:57` deja de esperar `MERCHANDISE_TYPE`) | `dotnet build` y las pruebas de lo tocado en verde; commit y push |
| FE-1 | FE | D1, D2, D4, D5, D6, D8 y, según P1, D7. Specs: `ServiceCorrectionDialog.spec.ts`, `RegistrationVigilanceSection.spec.ts` (si P1 = B), el resumen de pesajes y el proceso de Báscula | `yarn test` de lo tocado, `yarn typecheck` y lint sin errores nuevos; commit y push |
| FE-2 | FE | D11 a D13 en `EntryEditForm.vue`; `EntryEditForm.spec.ts` (tara solo lectura que sigue al indicador y a la mercancía, indicador editable, repesaje con «Usar», validaciones y el cuerpo enviado) | Igual que FE-1 |
| I | BE, FE, docs | Compuertas completas (§5 de `procesos/flujo-de-trabajo-agentes.md`); QA-CC-01 a 10 en local con el navegador; `DEC-124`; `contexto/estado.md`, este plan y `planes/README.md` | Casos en PASA; cifras antes y después |

BE-1 va primero porque FE-1 y FE-2 dependen de las validaciones nuevas. FE-1 y FE-2 tocan archivos distintos.

## 4. Casos de QA (fase I)

| Caso | Qué se verifica |
| --- | --- |
| QA-CC-01 | Datos principales: «Tipo de mercancía» con la ayuda de D2; confirmar un depósito sin tipo confirma, y la etapa no cuenta el tipo |
| QA-CC-02 | El depósito confirmado sin tipo sale en Facturación › «Depósitos sin cliente o tipo»; al asignarle el tipo, el borrador del período se recalcula |
| QA-CC-03 | Báscula › «Editar» de una entrada con el ciclo completo: no hay campo de motivo y guarda un cambio de peso |
| QA-CC-04 | «Corregir» una salida y un solo báscula con el ciclo completo, sin motivo |
| QA-CC-05 | «Modificar pesaje» sin razón: guarda; «Pesajes del ciclo» muestra solo el peso nuevo en los tres lugares de D8; Auditoría (Admin) tiene el cambio con el peso anterior |
| QA-CC-06 | Anular una entrada y un cobro sigue pidiendo motivo; Vigilancia y fecha del pesaje según P1 |
| QA-CC-07 | Aviso «Peso modificado» según P2 |
| QA-CC-08 | CE › Editar ingreso sin repesaje: la tara es de solo lectura; digitar P. mercancía recalcula la tara; cambiar el indicador recalcula la tara y no la mercancía; guarda; en Levantes, el «Ingreso» en peso del depósito cambia |
| QA-CC-09 | CE › Editar ingreso con repesaje: la tara real no cambia; cambiar el indicador recalcula la mercancía; P. mercancía editable; «Usar» copia el neto |
| QA-CC-10 | API: CE envía una tara del repesaje distinta → 400 con el mensaje de D14; Báscula la corrige con «Modificar pesaje» en un depósito confirmado |

## 5. Riesgos

- **Depósitos confirmados sin tipo** se cobran con la tarifa «Todos» o la base hasta que Facturación asigne el tipo. Si la factura del período ya salió, no se recalcula (D56): Facturación recibe el aviso. Es el comportamiento anterior a D57.
- **Menos contexto en la auditoría:** sin motivo, queda el texto fijo; quién, cuándo y el peso anterior se conservan (D9).
- **CE deja de digitar la tara** (`DEC-005`): el legacy nunca la dejó digitar, y el usuario pidió «igual al legacy». Sin repesaje, CE la mueve con el indicador o la mercancía; la del repesaje la corrigen Báscula, Admin y Facturación con «Modificar pesaje», también con el depósito confirmado.
- **Pruebas que fijan el motivo obligatorio** (BE y FE de §3): se ajustan a D4 a D6 sin tocar sus demás aserciones.
- **El aviso «Peso modificado» sin motivo** pierde su «Razón»: con P2 = A, el texto termina en los cambios.

## 6. Fuera de alcance

- La «Naturaleza de mercancía» del legacy (Peligrosa, Perecible…): no la pidieron.
- Cambiar D23 de F05 para que Levantes use el manifiesto (D15 lo vuelve innecesario).
- La lectura de la báscula («Capturar») y que el manifiesto pise siempre la mercancía en el registro de Báscula (§1.4).
- Los seis comentarios de capacitación.

## 7. Preguntas para el usuario

**Respuesta del usuario (2026-12-17):** «Apruebo, arranca BE-1», sobre la propuesta con P1 = A y P2 = A. Resueltas en D7 y D10.

- **P1 — Corrección de los datos de Vigilancia** (motivo de ingreso, fecha y placa, con el ciclo completo) **y de la fecha del pesaje:**
  - **A (recomendada):** siguen pidiendo motivo. No son pesos, y el cliente pidió quitarlo de las correcciones de peso.
  - **B:** también sin motivo, como D4 a D6.
- **P2 — Aviso «Peso modificado» a CE y Admin:**
  - **A (recomendada):** se mantiene, sin «Razón: …». CE se entera de que el peso cambió después de su revisión, lo que importa para cuadrar los levantes.
  - **B:** deja de enviarse; el cambio queda solo en la auditoría.

## 8. Mensajes de commit sugeridos

- BE-1: `feat(ce,bascula): tipo de mercancía opcional al confirmar, correcciones de peso sin motivo y CE sin corregir la tara del repesaje (BE-1, comentarios del cliente)`
- FE-1: `feat(ce,bascula): tipo de mercancía opcional y correcciones de peso sin motivo ni peso tachado (FE-1, comentarios del cliente)`
- FE-2: `feat(ce): Editar ingreso con el peso de la mercancía editable y la tara calculada, como el legacy (FE-2, comentarios del cliente)`

## 9. Registro de ejecución

| Fase | Estado | Commit | Notas |
| --- | --- | --- | --- |
| BE-1 | **Cerrada el 2026-12-17** | BE `83224c79` | D1, D4, D5, D6, D10 y D14; sin migraciones. Reglas puras: `EntryCorrectionRules.EnsureReason(reason)` (motivo opcional, 10 a 500 si llega), `EnsureReweighTareUnchanged` (D14) y `WeightModificationReason` (D6). Desvíos aceptados: «Modificar pesaje» sin mínimo de 10 (el plan fija solo el máximo de 500); «Editar» de la entrada sin motivo guarda el respaldo que ya existía («Corrección del ingreso del camión {placa} (Báscula)»); la regla de D14 corre antes del rango de la tara. Por D7, «Corregir» de salida o solo báscula sigue pidiendo motivo si con el ciclo completo cambian la placa o la fecha (`CorrectEntryLog`). `Wms.Tests` 4111/4111; integración filtrada 96/96; build sin avisos nuevos. Nota: `.orquestacion/ajustes-comentarios-cliente/be-1-cierre.md` |
| FE-1 | **Cerrada el 2026-12-17** | FE `c2633e3` | D1, D2, D4, D5, D6 y D8. Con D7: «Corregir» muestra el motivo, de 10 a 500 caracteres, solo si con el ciclo completo cambian la placa o la fecha y hora (con el ciclo abierto no se muestra: el API no lo pide). Fuentes simuladas de Báscula alineadas. Desvíos aceptados: la página del proceso y el mapa de etapas no tenían spec montado y se prueban leyendo la fuente (el comportamiento lo cubre la QA de I); `ServiceCorrectionDialog.spec.ts` usa `networkMode: "always"`, como otros specs. Specs tocados 50/50, carpetas afectadas 340/340; `yarn typecheck` sin errores; lint 395 → 394 errores, 559 avisos, 0 en lo tocado. Nota: `.orquestacion/ajustes-comentarios-cliente/fe-1-cierre.md` |
| FE-2 | **Cerrada el 2026-12-17** | FE `ae2974d` | D11 a D13 en `EntryEditForm.vue`: sin repesaje, la tara es de solo lectura (indicador − mercancía) y la mercancía se digita; con repesaje, la tara real queda fija, el indicador recalcula la mercancía (`merchandiseAfterIndicator`) y «Usar» copia el neto. Funciones puras en `foreign-trade/utils/entry-edit-weights.ts`. Desvíos aceptados: «Indique el peso de la mercancía.» es un texto nuevo (el API no tiene uno para el campo vacío); sin repesaje, una tara calculada en 0 se envía como `null` (el contrato la pide positiva); la fuente simulada con repesaje no conserva una mercancía distinta del neto (el API real sí). `EntryEditForm.spec.ts` 15/15, carpetas de `foreign-trade` 229/229; `yarn typecheck` sin errores; lint 394 errores y 559 avisos, sin cambio. Nota: `.orquestacion/ajustes-comentarios-cliente/fe-2-cierre.md` |
| I | **Cerrada el 2026-12-17** | docs `eebe0e7` | Compuertas completas en verde: `Wms.Tests` 4096 → 4111, `Wms.IntegrationTests` 1381 → 1384, `has-pending-model-changes` limpio, `yarn test` 2022 → 2047, `typecheck` 0, lint 395 → 394 errores, `build` correcto. QA-CC-01 a 10 en PASA en local sobre `wmsdb`, sin defectos ni commits de código. `DEC-124` con sus enmiendas (D57 de F08; D35, C-F03-16 y `QA2-F03-028` de F03; D30 y C-F01-92 de F01; el peso tachado de `DEC-119`); el pendiente «Levantes: peso de ingreso ≠ legacy», resuelto por D15. Observaciones para el usuario: un depósito confirmado sin tipo cobra la base (puede ser $ 0) hasta que Facturación asigne el tipo (D3); el aviso «Peso modificado» está configurado solo para Administración, y que CE lo reciba se activa en Administración › Notificaciones. Informe `planes/sprint-11/informe-qa-ajustes-comentarios-cliente-2026-12-17.md`. Falta la QA del usuario; sin fusionar ni desplegar |

## 10. Adenda del 2026-12-17 — Imprimir desde la tabla de depósitos

> **Estado:** **Ejecutada el 2026-12-17** (FE `f8a520f`, docs `e489338`); QA del usuario aprobada; en `develop` y en staging con `v1.0.0-rc.8`. Aprobada por el usuario el 2026-12-17, con P3 = A («Apruebo con P3 = A»). Una sesión por fase, orquestada.
>
> **Pedido del usuario (2026-12-17):** «en `foreign-trade/imports` en la tabla en acciones está la opción de Imprimir la etiqueta, pero solo imprime la etiqueta general; agregar la opción de imprimir la etiqueta por vehículo y descargar el PDF del depósito; para no agregar otro botón de la etiqueta, dejar el que está y abra un modal con las dos opciones». Va con el comentario 6 del cliente (etiquetas «general o por carro», como el legacy), que se había dado por capacitación.
>
> **Rama:** la misma, `ac/ajustes-comentarios-cliente` (solo FE). Sin cambios de backend ni migraciones.

### 10.1 Estado actual (con su fuente)

- **La tabla** (`DepositListTable.vue`, compartida por Importación, Exportación e Inspección) tiene en la fila «Ver depósito» e «Imprimir etiqueta» (`:134-163`). Esa acción imprime directo la etiqueta general (`depositSource.label(…, "print")`, que suma una impresión) y no se ofrece en un depósito anulado.
- **El detalle del depósito** (`DepositDetailHeader.vue:72-83`, `DepositStageDetail.vue:158-162, 222-233, 336-360`) ya tiene, en «Acciones», las tres impresiones por separado:
  - «Imprimir etiqueta del depósito»;
  - «Imprimir tarjeta por vehículo», que abre un diálogo con los camiones activos (placa · tiquete · cantidad) y un «Imprimir» por cada uno; solo si hay camiones y el depósito no está anulado;
  - «Descargar PDF del depósito», siempre visible, también anulado.
- **La fila expandida de la tabla** (`DepositListExpansion.vue:57-68`) ya ofrece «Tarjeta del vehículo» en cada camión. Es poco visible: el cliente no la encontró.
- Los servicios existen: `depositSource.label`, `depositSource.pdf`, `useDepositEntries` y `useEntryPrints().printVehicleCard`.

### 10.2 Decisiones

- **D16 — El botón de imprimir de la fila abre un diálogo.**
  - Conserva el icono `pi pi-print` y su lugar; no se agrega otro botón.
  - Su texto pasa a «Imprimir etiqueta o PDF».
  - El diálogo se titula «Imprimir · Depósito {número}», con el ancho y los cortes de los diálogos del detalle (`30rem`, `95vw` en el celular).
- **D17 — Contenido del diálogo (P3 = A):** tres secciones, cada una con su botón y su indicador de carga:
  1. **«Etiqueta del depósito»** («Imprimir», `pi pi-tag`). Es la impresión de hoy y sigue sumando a «Etiqueta impresa N veces».
  2. **«Tarjeta por vehículo»:** la lista de camiones activos (placa · tiquete · cantidad), cada uno con «Imprimir», como el diálogo del detalle. Los camiones se cargan al abrir. Sin camiones, el texto «El depósito todavía no tiene vehículos.».
  3. **«PDF del depósito»** («Descargar», `pi pi-file-pdf`).
- **D18 — Depósito anulado.** El botón se ofrece en todos los estados. En un anulado, el diálogo muestra solo «PDF del depósito», como el detalle, que lo deja descargar.
- **D19 — El diálogo no se cierra al imprimir,** para imprimir varias tarjetas seguidas. Un error sale en el aviso de siempre («No se pudo generar …»).
- **D20 — Un solo componente para la lista de camiones.** La lista del diálogo del detalle se extrae a un componente compartido (por ejemplo `DepositVehicleCardList.vue`), que usan el detalle y el diálogo nuevo. El detalle no cambia a la vista.
- **D21 — Las tres tablas.** El cambio vale para Importación, Exportación e Inspección, porque comparten `DepositListTable.vue`. El detalle del depósito y la fila expandida no cambian.

### 10.3 Fase

| Fase | Repo | Qué | Criterio de salida |
| --- | --- | --- | --- |
| FE-3 | FE | D16 a D21. Specs: `DepositListTable.spec.ts` (el botón abre el diálogo; anulado solo con el PDF) y uno del diálogo (las tres impresiones con el Id de la ruta, la lista de camiones, sin camiones, el error) | `yarn test` de lo tocado, `yarn typecheck` y lint sin errores nuevos; commit y push |
| I-2 | FE, docs | QA-CC-11 a 13 en el navegador; `yarn test` completo, `typecheck`, lint y `build`; `DEC-124` ampliada; informe y estado | Casos en PASA |

### 10.4 Casos de QA

| Caso | Qué se verifica |
| --- | --- |
| QA-CC-11 | Importaciones: «Imprimir etiqueta o PDF» abre el diálogo; la etiqueta sale y el contador «Etiqueta impresa» del detalle sube; la tarjeta de un camión sale; el PDF se descarga |
| QA-CC-12 | Un depósito anulado: el diálogo solo ofrece el PDF. Un depósito sin camiones: el texto de D17 |
| QA-CC-13 | Exportación e Inspección: el mismo diálogo. El detalle del depósito sigue igual |

### 10.5 Pregunta para el usuario

**Respuesta del usuario (2026-12-17):** «Apruebo con P3 = A». Resuelta en D17.

- **P3 — Qué muestra el diálogo:**
  - **A (recomendada):** las tres impresiones: etiqueta del depósito, tarjeta por vehículo y PDF del depósito. Todo lo que se imprime del depósito queda en un solo botón.
  - **B:** solo las dos etiquetas (general y por vehículo), y el PDF como un tercer botón en la fila (`pi pi-file-pdf`).

### 10.6 Mensajes de commit sugeridos

- FE-3: `feat(ce): imprimir desde la tabla de depósitos con la etiqueta, la tarjeta por vehículo y el PDF en un diálogo (FE-3, comentarios del cliente)`
- I-2: `docs(ajustes-comentarios-cliente): QA de la impresión desde la tabla de depósitos y DEC-124 ampliada`

### 10.7 Registro de ejecución

| Fase | Estado | Commit | Notas |
| --- | --- | --- | --- |
| FE-3 | **Cerrada el 2026-12-17** | FE `f8a520f` | D16 a D21: «Imprimir etiqueta o PDF» en la fila abre `DepositPrintDialog.vue` (etiqueta, tarjeta por vehículo y PDF; anulado, solo el PDF; no se cierra al imprimir); la lista de camiones pasó a `DepositVehicleCardList.vue`, compartida con el detalle, que no la consulta con su diálogo cerrado. Desvíos aceptados: mientras se genera la etiqueta, el PDF queda deshabilitado y al revés; los «Imprimir» de las tarjetas tienen un nombre accesible más descriptivo («Imprimir tarjeta: {placa}»), también en el detalle, sin cambiar el texto visible. `test/components/foreign-trade`, `test/unit/foreign-trade` y guardias 238/238 (spec nuevo del diálogo con 9 casos); `yarn typecheck` sin errores; lint 394 errores y 559 avisos, sin cambio. Nota: `.orquestacion/ajustes-comentarios-cliente/fe-3-cierre.md` |
| I-2 | **Cerrada el 2026-12-17** | docs `e489338` | `yarn test` 2047 → 2056, `typecheck` 0, lint sin cambio (394 errores, 559 avisos), `build` correcto; el backend no cambió desde I. QA-CC-11 a 13 en PASA a 1440×900 y a 375 px, sin defectos ni commits de código. El texto sin camiones se vio con una respuesta simulada: en `wmsdb` no hay depósitos vivos sin camiones (lo cubre `DepositPrintDialog.spec.ts`). `DEC-124` ampliada con la adenda; informe, §9. Observaciones anteriores a la adenda: «Etiqueta impresa N veces» suma también las tarjetas; la cabecera del detalle no se refresca tras una tarjeta hasta recargar; en el celular la tabla se desplaza en horizontal. Falta la QA del usuario; sin fusionar ni desplegar |
