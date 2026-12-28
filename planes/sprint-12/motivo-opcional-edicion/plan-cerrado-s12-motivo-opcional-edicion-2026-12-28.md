# Plan cerrado — Motivo opcional al editar, con motivo automático (sprint 12)

> **Fecha:** 2026-12-28
> **Estado:** Ejecutado el 2026-12-28 con P1 = A (las siete pantallas): BE `166582db`, FE `806f1d9d`, con push. Aprobado por el usuario y fusionado en `develop` el mismo día (BE `db42eeaa`, FE `3c434062`); en staging como `v1.0.0-rc.20`.
> **Origen:** pedido del usuario del 2026-12-28. Los operarios se quejan de tener que escribir un motivo para editar.
> **Base:** `develop` (BE `ca4bcbd9`, FE `8407e579`).
> **Rama:** `ac/motivo-opcional-edicion`, en los dos repos.
> **Migraciones:** ninguna.
> **Decisión nueva al cerrar:** `DEC-132`. Enmienda D7 de `DEC-124` y D3 de F03 (`planes/sprint-11/f03-bascula/plan-cerrado-f2-f03-bascula-2026-11-24.md`).

## 1. Dónde se exige motivo hoy al editar

| N.º | Pantalla | Cuándo lo exige | Código |
| --- | --- | --- | --- |
| 1 | Vigilancia › Historial › «Corregir» (placa, motivo de ingreso, fecha) | Siempre | `EntryLogCorrectionDialog.vue`, `CorrectEntryLogCommandValidator.cs` |
| 2 | Báscula › proceso › «1. Vigilancia» › «Editar» (los mismos datos) | A Báscula, con el pesaje completo; a los demás roles, siempre | `RegistrationVigilanceSection.vue`, `CorrectEntryLogCommandHandler.cs` |
| 3 | Báscula › «Corregir» una salida o un solo báscula | Con el pesaje completo, si cambia la placa o la fecha | `ServiceCorrectionDialog.vue`, el mismo comando |
| 4 | Detalle del ciclo › «Editar fecha de ingreso» del depósito (Báscula, Comercio Exterior y Admin) | Siempre | `EditDepositEntryDateDialog.vue`, `CorrectDepositEntryDateCommandValidator.cs` |
| 5 | Comercio Exterior › «Datos principales», si cambia la fecha de ingreso | Siempre | `DepositMainDataStage.vue`, `DepositMainDataRules.EnsureReason` |
| 6 | Comercio Exterior › reparto en unidades de carga | Siempre | `EntryCargoUnitDialog.vue`, `SetCargoUnitBreakdownCommandValidator.cs` |
| 7 | Comercio Exterior › asociar lista de empaque al camión | Siempre | `EntryPackingListDialog.vue`, `AssociatePackingListItemsCommand.cs` |

Los pesos se corrigen sin motivo desde `DEC-124`. «Editar ingreso» y los productos del depósito tampoco lo piden: la pantalla envía un texto fijo.

## 2. Pregunta (respondida: A)

**P1. ¿Qué pantallas cambian?**

- **A (recomendada):** las siete. Comercio Exterior también edita, y la fecha del depósito (4 y 5) es el mismo dato en dos pantallas.
- **B:** solo las de Vigilancia y Báscula (1 a 4).

## 3. Decisiones

- **D1. Motivo opcional.** En las pantallas de P1 el campo sigue donde sale hoy, sin asterisco, como «Motivo de la corrección (opcional)». Vacío, se guarda igual. La regla es la misma para todos los roles.
- **D2. Sin mínimo de letras.** Si el operario escribe algo, vale desde 1 hasta 500 caracteres. Con el mínimo de 10, un «error placa» corto seguiría frenando el guardado.
- **D3. El motivo automático lo arma el backend,** que es quien sabe qué cambió de verdad. Nombra el registro y los campos, y empieza por «Automático:» para distinguirlo del que escribe una persona:

| Pantalla | Motivo que se guarda |
| --- | --- |
| 1, 2 y 3 | «Automático: corrección de placa y fecha de ingreso del camión ABC123.» |
| 4 y 5 | «Automático: corrección de la fecha de ingreso del depósito 2026BA00031.» |
| 6 | «Automático: reparto en unidades de carga del camión ABC123, depósito 2026BA00031.» |
| 7 | «Automático: 12 artículos de lista de empaque asociados al camión ABC123, depósito 2026BA00031.» |

- **D4. El Auditor lo ve en «Motivo».** Va a `audit_logs` por `IAuditContext`. Hoy, cuando Báscula corrige sin motivo, ese campo queda vacío porque el handler pasa `request.Reason` y no el texto de respaldo; se corrige. El valor anterior, el nuevo, quién y cuándo se siguen guardando como hoy.
- **D5. Lo que sigue exigiendo motivo:**
  - anular: entrada, salida, pesaje, depósito, novedad, factura y pago;
  - reabrir o cancelar una salida, retirar un levante y quitar un producto del depósito;
  - bloquear o desbloquear salidas de un cliente;
  - las correcciones de Facturación (N.º SIIGO, grupos, alertas y descartes);
  - el ajuste de inventario.
- **D6. No cambian** las demás reglas: rangos de fecha, depósito confirmado, placa con ingreso abierto ni los avisos a Facturación y Comercio Exterior.
- **D7. Fuera de alcance:** el texto fijo que guardan las correcciones de peso, y `PATCH …/weighing-date` (fecha del pesaje), que exige motivo pero no lo usa ninguna pantalla.

## 4. Fases

**BE-1**

- Clase pura `AutomaticEditReason` (los textos de D3) con sus pruebas en `Wms.Tests`.
- `CorrectEntryLog`: sin motivo obligatorio en el validador ni en el handler; motivo efectivo a la descripción y al contexto de auditoría. Sale la consulta del ciclo completo, que solo servía para exigirlo.
- `UpdateServiceRecord`: motivo de 1 a 500.
- `CorrectDepositEntryDate`, `UpdateDepositMainData`, `SetCargoUnitBreakdown` y `AssociatePackingListItems` (los tres últimos, solo con P1 = A): `Reason` opcional en la petición, el validador y el handler.
- Integración: cada comando guarda sin motivo y `audit_logs.Reason` trae el automático; con motivo, guarda el escrito; con más de 500, 400. Cambian `F03_ScaleCorrectsTheGateDataWithoutReason_UntilACycleIsComplete`, `F03_GateAndAdmin_AlwaysGiveTheReason` y los casos de `ServiceRecordCorrectionTests`.

**FE-1**

- Los formularios de §1 con D1 y D2; el motivo vacío viaja como `null`.
- `optionalReasonSchema` junto a `reasonSchema`, que no cambia porque lo usan las anulaciones.
- «Corregir» deja de decir «Cambiar la placa o la fecha pide motivo».
- Pruebas de cada formulario: guarda vacío y guarda con texto corto.

**I (integración y documentos)**

- Pruebas de lo tocado, `yarn typecheck`, `yarn build` y lint; prueba en el navegador con Vigilancia, Báscula, Comercio Exterior y Auditor.
- `DEC-132`, CHANGELOG, `contexto/estado.md` y el manual (2.3 y la fila «Pide un motivo» del capítulo 3).
- QA del usuario y, con su aprobación, fusión en `develop`. Staging, aparte y con su «sí».

## 5. Riesgos

- **Se pierde el porqué.** La auditoría dirá qué cambió y quién, no la razón. Es lo que se acepta con este ajuste.
- **La fecha de ingreso del depósito mueve el cobro de almacenamiento** (4 y 5). Se conservan el recálculo y el aviso a Facturación.
- **El video y la imagen de «Corregir»** muestran el campo como obligatorio. No se regraban: el paso sigue siendo válido.

## 6. Cierre de la ejecución (2026-12-28)

- **Backend:** `Wms.Tests`, 4.990 en verde. Integración de lo tocado, en verde: 208 de 209 en la primera corrida; la que falló esperaba el motivo obligatorio, se ajustó y pasó.
- **Frontend:** `yarn typecheck` sin errores y `yarn build` correcto. Suite completa: 2.608 en verde y 1 que agotó el tiempo por la carga (`AppMenuItem`, ajena al cambio); sola pasa 3 de 3. Lint de lo tocado: solo el `any` que ya tenía `useCorrectDepositEntryDate.ts`.
- **Navegador, en local:** las siete pantallas guardaron con el motivo vacío, con los usuarios de Vigilancia, Báscula y Comercio Exterior, y `audit_logs` quedó con el motivo automático en cada una.
- **Sin probar en el navegador:** la pantalla del Auditor. La base local no tiene un usuario con ese rol y Administración no lo asigna (D13 y D14 de f10). La pantalla no cambió.
- **Hallazgo ajeno al cambio:** el `DatePicker` de PrimeVue 4.5.5 descarta la fecha y hora escritas a mano en formato de 24 horas (`populateTime` falla sin `am` o `pm`); con el calendario sí funciona. Va aparte.
