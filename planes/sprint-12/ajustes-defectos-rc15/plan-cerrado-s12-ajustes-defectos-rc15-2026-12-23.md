# Plan cerrado — Ajustes de defectos para la `v1.0.0-rc.15` (sprint 12)

> **Fecha:** 2026-12-23
> **Estado:** Ejecutado. Aprobado por el usuario el 2026-12-23, con P1 = A (`DEC-130`); QA aprobada y en `develop` con la etiqueta `v1.0.0-rc.15` ese mismo día. Sin desplegar.
> **Origen:** los ocho defectos «Nuevo» de `qa/resultados/defectos/INDICE.md`. El usuario pidió el plan el 2026-12-23, antes de desplegar la `v1.0.0-rc.14`.
> **Base:** `develop`, backend `df3256c2` y frontend `54d99c83` (mismo contenido que la `v1.0.0-rc.14`).
> **Rama:** `s12/ajustes-defectos-rc15`, en los dos repos.
> **Migraciones:** ninguna.
> **Rutas:** `B/` = `Backend/wms-api/`, `F/` = `Frontend/wms/app/`, `FT/` = `Frontend/wms/test/`.

## 1. Qué pasa hoy

Revisado en el código de la base. Los tres de teclado se probaron además en la galería de componentes, con datos inventados.

| Defecto | Hoy | Causa |
| --- | --- | --- |
| `DEF-F11-050` | Sigue. Un camión pesado y sin cobrar sale sin aviso | `B/Wms.Application/Logistics/EntryLogs/Common/EntryLogDepartureGuard.cs` solo mira los ciclos, y el ciclo nace al cobrar. Antes del cobro, el peso está en el vínculo del ingreso con su servicio (`ServiceRecordEntryLog.FirstWeight`). La causa es la misma en solo báscula, ingreso a depósito y salida |
| `DEF-F11-051` | Sigue | Texto fijo en `F/features/weighbridge/components/WeighbridgeReweighStep.vue:206` |
| `DEF-F11-052` | Sigue, y también en el detalle: la columna «Diferencia» muestra todo lo contado | Al anular, lo declarado queda en 0 (`WeighbridgeEntryVoider.cs:144`). Lo comparan `GetReceptionsHandler.cs:136` y `ReceptionProjection.cs` |
| `DEF-F11-056` | Sigue | Texto fijo en `F/features/billing/components/PendingAssignmentsNotice.vue` |
| `DEF-F11-057` | Sigue | `GetPendingDepositsHandler.cs:196-204` cuenta desde el período abierto más antiguo; `PendingDepositPanel.vue:122` lo llama «días en bodega» |
| `DEF-F11-023` | Sigue, en todos los modales de alta y edición: Esc no cierra si el foco está en una lista desplegable cerrada | El `Select` de PrimeVue 4.5.5 detiene la tecla aunque su lista esté cerrada, y no llega a `F/components/app/dialog-escape-stack.ts` |
| `DEF-F11-024` | **Ya no ocurre** | `DriverForm.vue` se retiró. `DriverQuickDialog.vue` no busca al salir del documento ni bloquea campos |
| `DEF-F11-026` | Sigue, y es peor: Enter borra lo escrito **siempre** que no se haya bajado con la flecha, también con el resultado a la vista | `F/components/app/AppSearchSelect.vue` usa `force-selection`: Enter sin opción resaltada vacía el campo. Afecta a todos los buscadores que usan ese componente, no solo al del conductor |

## 2. Decisiones

### 2.1. Cerradas

| # | Decisión | Por qué |
| --- | --- | --- |
| D1 | **Vigilancia no registra la salida de un camión con un pesaje «Por cobrar».** Vale para solo báscula, ingreso a depósito y salida de mercancía. Se libera cuando Báscula cobra o anula | El usuario pidió el plan con ese bloqueo (2026-12-23) |
| D2 | **El mensaje es el que ya existe:** «El camión {placa} tiene un pesaje de báscula sin terminar (por cobrar). Termínelo o anúlelo en Báscula antes de registrar la salida.» | `DepartureBlockRules.cs`; ya prevé «por cobrar» |
| D3 | **Bloquea solo lo que Báscula ve en su cola:** motivo que requiere pesaje, servicio no descartado y sin ningún ciclo de ese servicio en ese ingreso. Así nadie queda retenido por algo que Báscula no puede resolver | Mismo criterio de `WeighbridgeQueueFilters.IsPendingInWeighbridge` |
| D4 | **La recepción directa de Bodega no bloquea.** Deja un vínculo sin peso ni ciclo, pero su motivo no requiere pesaje | `DirectReceptionEntryRules`; D3 |
| D5 | **Sin cambio para un camión «Sin iniciar»** (Báscula no lo registró) ni para una duplicada pendiente: salen como hoy | Fuera del defecto |
| D6 | **La regla vale en los dos caminos de salida:** el registro directo y la autorización de salida. La guarda es la misma | `RegisterDepartureHandler.cs`, `UpdateDepartureAuthorizationHandler.cs:91` |
| D7 | **Los camiones que ya salieron así no se tocan.** En el despliegue se cuentan en staging, solo con lectura, y el usuario decide qué hacer con ellos | Los datos reales no se corrigen sin su «sí» |
| D8 | **`DEF-F11-051`:** «Un repesaje equivocado se corrige en «Modificar pesaje» del detalle del ciclo.» | `DEC-124` |
| D9 | **`DEF-F11-052`:** una recepción anulada nunca marca diferencia. En su detalle, «Declarado» y «Diferencia» muestran «—», porque lo declarado se perdió al anular. Lo contado se conserva | La anulación deja lo declarado en 0 |
| D10 | **`DEF-F11-056`:** «{n} depósitos sin cliente o tipo. Sin cliente no se cobra el almacenamiento; sin tipo, se cobra con la tarifa general. Asígnalos desde aquí.» | `DepositClassificationService.cs:90-106`; `DEC-124`, `DEC-126` |
| D11 | **`DEF-F11-057`, encabezado:** los días reales desde el ingreso, con la regla de la ficha del depósito (`DepositSheetRules.DaysInStorage`): «40 días en bodega». Un depósito cerrado o anulado no los muestra | Un solo cálculo para el mismo dato |
| D12 | **`DEF-F11-057`, lista y Excel:** siguen con los días del período, pero lo dicen: «Período: 9 días» y la columna «Días del período». El orden «Más días» y los grupos por día no cambian | Sirven para ver qué cobro lleva más tiempo abierto |
| D13 | **`DEF-F11-023`:** Esc cierra el modal también desde una lista desplegable cerrada. Con la lista abierta, Esc cierra solo la lista. Vale para todos los modales que usan `AppCrudDialog` | Se corrige en la pieza común |
| D14 | **`DEF-F11-026`, con resultados a la vista:** después de escribir, la primera opción queda resaltada y Enter la elige | Plan del selector, §6: «escribir 3-4 caracteres, Enter para elegir» |
| D15 | **`DEF-F11-026`, antes de que lleguen:** Enter espera. Si llega un solo resultado, lo elige; si llegan varios, deja la lista abierta con el primero resaltado; si no llega ninguno, dice «No se encontraron resultados.» | No elige a ciegas entre varios |
| D16 | **Enter nunca borra lo escrito ni envía el formulario** mientras la lista esté abierta o la búsqueda siga en curso | `DEF-F11-026` |
| D17 | **Tab no cambia:** no elige nada, salvo una opción a la que se llegó con las flechas | Evita elegir sin querer al pasar de campo |
| D18 | **`DEF-F11-024` se cierra sin código,** con su nota en la ficha | §1 |
| D19 | D1, D3 y P1 quedan registradas como `DEC-130` | Es una regla de la operación |

### 2.2. Pregunta respondida: P1 = A (2026-12-23)

**P1. ¿También se retiene un camión que Báscula registró, pero no pesó ni cobró («Por pesar»)?**

- **A (recomendada). Sí.** Un pesaje cobrado y sin peso ya bloquea la salida; así las dos situaciones se tratan igual y ningún registro queda abierto con el camión afuera. Si el camión se va sin pesar, Báscula anula el registro primero.
- **B. No.** Solo se retiene el que ya tiene peso. El que no se pesó sale, y su registro queda abierto sin aparecer en la cola.

Lo que sigue está escrito para A.

## 3. Contrato

**`GET billing/pending-deposits`:** cada depósito agrega `daysInStorage` (entero o nulo), con los días de calendario de Colombia desde el ingreso; nulo si está cerrado o anulado. `daysOpen` no cambia.

Los demás endpoints conservan su forma. En una recepción anulada, `hasDiscrepancy` es falso, y `entryDeclaredQuantity` y `difference` son nulos.

El backend y el frontend se despliegan juntos.

## 4. Archivos

| Repo | Archivo | Cambio |
| --- | --- | --- |
| Backend | `EntryLogDepartureGuard.cs` | Suma los vínculos sin ciclo: con peso, «por cobrar»; sin peso, «por pesar» |
| Backend | `DepartureBlockRules.cs` | Regla pura del vínculo sin ciclo |
| Backend | `GetReceptionsHandler.cs`, `ReceptionProjection.cs` | D9 |
| Backend | `GetPendingDepositsQuery.cs`, `GetPendingDepositsHandler.cs` | D11 |
| Frontend | `WeighbridgeReweighStep.vue`, `PendingAssignmentsNotice.vue` | D8 y D10 |
| Frontend | `pending-deposit.ts` (contrato), `PendingDepositPanel.vue`, `PendingDepositsTab.vue` | D11 y D12 |
| Frontend | `dialog-escape-stack.ts` | D13 |
| Frontend | `AppSearchSelect.vue` | D14 a D17 |

## 5. Pruebas

Compuertas de §6 del plan maestro de implementación, sobre lo tocado y con las cifras antes y después.

| Dónde | Casos nuevos |
| --- | --- |
| `Wms.Tests` (`Weighbridge`) | Vínculo con peso, sin peso, con ciclo, y servicio descartado |
| `Wms.IntegrationTests` (`Logistics`, `Weighbridge`, `Warehouse`, `Billing`, `ForeignTrade`, `Reports`) | 409 en solo báscula, ingreso y salida sin cobrar; 200 después de cobrar y pesar, y después de anular; 200 en la recepción directa y en «Sin iniciar»; el mismo 409 por la autorización; anulada sin diferencia en lista y detalle; `daysInStorage` con dos períodos y en un cerrado |
| `yarn test` | Esc con la lista cerrada, con la lista abierta, con un modal sobre otro y en el editor de retenciones; Enter con uno, varios y ningún resultado, y antes de que lleguen; Tab; textos nuevos |

Como `AppSearchSelect` y el cierre con Esc los usa casi toda la app, el frontend corre la suite completa.

## 6. Casos QA

En el navegador, contra el API real en local, a 1440 px; los de Vigilancia, también a 375 px.

| Caso | Qué se comprueba |
| --- | --- |
| `QA12-DEF-001` | Solo báscula, ingreso y salida: con peso y sin cobro, Vigilancia ve el aviso y el camión sigue en planta |
| `QA12-DEF-002` | Registrado sin peso: mismo aviso, con «por pesar» |
| `QA12-DEF-003` | Después de cobrar y terminar, o de anular en Báscula, el camión sale |
| `QA12-DEF-004` | Un camión recibido por Bodega sin báscula sale sin aviso; uno «Sin iniciar», también |
| `QA12-DEF-005` | El paso «Repesaje» ya no menciona el motivo |
| `QA12-DEF-006` | Recepción anulada: sin icono en el historial y con «—» en el detalle; una recepción vigente con diferencia la sigue mostrando |
| `QA12-DEF-007` | Aviso de Pendientes con el texto nuevo |
| `QA12-DEF-008` | Depósito de 40 días en su segundo período: «40 días en bodega» en el encabezado y «Período: 9 días» en la lista; el orden no cambia |
| `QA12-DEF-009` | «Nuevo conductor»: Esc cierra desde «Tipo de documento»; con la lista abierta, cierra solo la lista |
| `QA12-DEF-010` | Buscador del conductor en Báscula y en Bodega, y uno de Facturación: escribir rápido y Enter; con varios resultados; sin resultados; Tab |

## 7. Riesgos

| Riesgo | Cómo se cuida |
| --- | --- |
| Un camión con apuro queda retenido y Báscula no está | Administración también puede anular en Báscula. El mensaje dice qué falta |
| Pruebas de hoy que registran la salida sin cobrar (`EntryLogStageTests`, `VoidOpenCycleTests`) | Se ajustan solo si contradicen D1; se informa cuáles |
| Esc en modales con algo encima (retenciones, guía de fórmulas, detalle del cálculo) | Casos propios en §5 |
| Enter en buscadores dentro de formularios de cobro | D16 y `QA12-DEF-010` |

## 8. Fases y cierre

1. **BE:** guarda, recepción anulada y días en bodega.
2. **FE:** textos, días, Esc y Enter.
3. **I:** casos de §6, informe con evidencias y fichas de los ocho defectos al día.
4. **QA del usuario en local.** Con su visto bueno: `CHANGELOG.md`, fusión `--no-ff` en `develop` y `v1.0.0-rc.15`.

El backend y el frontend pueden ir a la vez: no tocan los mismos archivos.

**Despliegue:** la `v1.0.0-rc.15` incluye todo lo de la `v1.0.0-rc.14`, que no se despliega aparte. Conserva sus pasos previos: las claves del Auditor, la sesión de Admin para el respaldo y su migración sin operación. Necesita el «sí» del usuario.

**Fuera de alcance:** corregir registros viejos (D7) y volver a grabar videos. Los videos 3.1, 3.5, 5.5, 5.10 y 6.8 pueden mostrar los textos o datos de antes; la sesión de los videos decide si alguno se repite.

## 9. Registro de ejecución

| Fase | Estado | Commit | Notas |
| --- | --- | --- | --- |
| BE | Hecha el 2026-12-23 | `49bf79b4` | 12 archivos; una prueba ajustada porque contradecía D1 |
| FE | Hecha el 2026-12-23 | `468b2f01` | 11 archivos |
| I | Hecha el 2026-12-23 | — | Los diez casos pasan: `informe-qa-ajustes-defectos-rc15-2026-12-23.md`. Defecto nuevo, fuera del plan: `DEF-F11-058` |
| QA del usuario | Aprobada el 2026-12-23 | — | — |
| Fusión y etiqueta | Hecha el 2026-12-23 | BE `4fab773c`, FE `e1cc8641` | `v1.0.0-rc.15` en los dos repos. Fusiones: BE `905f9985`, FE `f7241364`. Suites completas sobre `develop`: 4975, 1764 y 2597, todas pasan |
