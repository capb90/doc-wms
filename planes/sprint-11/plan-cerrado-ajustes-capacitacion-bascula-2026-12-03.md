# Plan cerrado — Ajustes de la capacitación en el registro de báscula y barrido de peticiones en ciclo

> **Fecha:** 3 de diciembre de 2026. **Estado:** Propuesto; espera las respuestas de §6 y la aprobación del usuario.
> **Origen:** pedido del usuario del 2026-12-03, con cuatro hallazgos de la capacitación sobre el ambiente local `wms_capacitacion` (5296/3016) en `/operations/weighbridge/process/{entryLogId}?paso=registro&tipo=ingreso`:
> 1. la sección «Camión y conductor» se cierra sola al llenar el conductor;
> 2. los depósitos listados deben mostrar su fecha de creación y ser de máximo un mes de antigüedad;
> 3. ciclo infinito de llamadas a `GET /weighbridge/storage/document-candidates` al escribir el número de documento, con un barrido de toda la app;
> 4. el selector de productos deja «ARROZ» al elegir «ARROZ BLANCO», y el guardado falla con «El producto «ARROZ» está repetido en la lista de productos del camión.».
>
> **Base:**
> - **Backend:** `develop` `b1559357`.
> - **Frontend:** `develop` `2aada2d`.
> - **Docs:** `main` `1ebf8b7`.
>
> **Migración:** ninguna.
> **Rutas:** relativas a `code_workspace/`. `B/` = `Backend/wms-api/`, `F/` = `Frontend/wms/`, `D/` = `docs/`.

---

## 0. Instrucciones para el ejecutor

1. **Una fase por instrucción del usuario,** en orden: BE-1 → FE-1 → FE-2 → I. Al cerrar cada fase: commit y push de la rama, estado en §5 y en `D/planes/README.md`, y reporte.
2. **Git** (`DEC-081`, fuera de la fase 2): rama `ac/ajustes-capacitacion-bascula` desde `develop` en cada repo. Vuelve a `develop` con `--no-ff` en la fase I, después de sus compuertas. Los documentos van en `main`.
3. **Worktrees obligatorios.** Mientras dure la capacitación, el frontend de 3016 corre `nuxt dev` sobre `F/` (cada archivo editado ahí llega en caliente a los operarios) y el API de 5296 corre desde `B/Wms.Api/bin/`. Se trabaja en worktrees del scratchpad y no se cambia de rama ni se compila en los checkouts principales hasta la fusión de la fase I.
4. **Pruebas acotadas** en BE-1, FE-1 y FE-2: solo los specs y el lint de lo tocado. La suite completa va en la fase I.
5. **Bases:** nada se escribe en `wms_capacitacion`. La QA en navegador usa `wmsdb` con un API y un frontend del worktree en otros puertos (5297 y 3018).
6. **Antes de editar,** confirma con grep las líneas citadas. Si el código no coincide, detente y pregunta con todas las dudas en un solo mensaje. Si un caso borde choca con una `Dn`, gana la `Dn` (`DEC-002`).

---

## 1. Decisiones

### D1 — «Camión y conductor» se cierra con «Listo», no sola (hallazgo 1)

**Causa:** `F/app/features/weighbridge/components/RegistrationTruckSection.vue:37-39`. La sección está abierta mientras `editing || !complete || invalid`. Si se abrió sola porque faltaba un dato (`editing` sigue en `false`), al elegir el último dato `complete` pasa a `true` y la sección se cierra.

**Cambio:**
- Desde que el operario cambia un dato de la sección, ella queda abierta (`editing = true`). Cuenta como cambio del operario: elegir o limpiar empresa o conductor (`@change` de `AppSearchSelect`), elegir el país, crear la empresa o el conductor y corregir el conductor.
- Lo que llega de afuera no la deja abierta: la precarga de Vigilancia, la memoria del turno y la entrada guardada. Si esos datos llegan completos, se ve el resumen, como hoy.
- Sigue abriéndose sola si falta un dato, o si hay errores al guardar.
- «Listo» se ve siempre que la sección está abierta y abierta por el operario; está deshabilitado mientras falte un dato. Al pulsarlo, la sección se cierra.
- El mismo arreglo va en `F/app/features/warehouse/components/DirectReceptionTruckSection.vue:42-46,200` (recepción directa de Bodega, copia del mismo patrón), según la respuesta a P3.

### D2 — Fecha de creación en las tarjetas y depósitos de máximo un mes en Báscula (hallazgo 2)

- **Contrato:** `StorageDocumentCandidateDto` suma `CreatedAt`, la fecha de creación del depósito (definición en P1). `GET /weighbridge/storage/document-candidates` suma el parámetro opcional `recent` (bool, `false` por omisión).
- **Filtro:** con `recent=true`, solo los depósitos cuya fecha de creación es igual o posterior al inicio del mismo día del mes anterior, en hora de Colombia (`ColombiaTime.StartOfDayUtc(ColombiaTime.Today.AddMonths(-1))`). Aplica a la lista exacta y a las sugerencias (`partial`). Alcance según P2.
- **Quién lo pide:** el registro de báscula (`RegistrationEntrySection.vue`) envía `recent=true` en las dos búsquedas. La corrección de la entrada de Comercio Exterior (`EntryEditForm.vue`) no lo envía y sigue viendo todos los depósitos abiertos. Así, un camión que debía sumarse a un depósito de más de un mes se puede mover allí desde Comercio Exterior.
- **Regla pura:** el corte y la fecha de creación salen de una clase pura con sus pruebas en `Wms.Tests`, por ejemplo `StorageDocumentRecency` en `B/Wms.Application/Weighbridge/Common/Services/`.
- **Pantalla:** cada tarjeta, abierta o cerrada, muestra «Creado» con la fecha en hora de Colombia (`formatColombiaDate`). Las sugerencias del número muestran la fecha en la línea secundaria. Los mensajes de la sección no cambian.
- **Guardado:** `GetOpenTargetAsync` (`B/…/StorageDocumentLookup.cs`) no filtra por fecha. Báscula no puede elegir un depósito que no ve, y Comercio Exterior sí puede elegir uno viejo.

### D3 — Ciclo infinito del número de documento (hallazgo 3)

**Causa,** en `F/app/features/weighbridge/components/RegistrationEntrySection.vue:79-101`:
- La fuente del `watchDebounced` es una sola función que devuelve un arreglo nuevo en cada lectura (`() => [número, tipo, modalidad]`). Vue compara ese arreglo con `Object.is`, así que cualquier reactivación cuenta como cambio.
- Al terminar la consulta, el callback llama a `update(...)`, que reemplaza el objeto del modelo (`model.value = { ...model.value, ... }`). Eso reactiva la fuente, que devuelve otro arreglo, y el callback se programa de nuevo.

Resultado: una consulta cada ≈300 ms más su duración, mientras la página esté abierta con un número escrito y sin guardar. La consulta es pesada: `GetCandidatesAsync` hace dos consultas con varios `Include` por cada depósito abierto (`StorageDocumentLookup.cs`, `ToServiceRecordDetailAsync` y `ToWarehouseStorageAsync`).

**Cambio:**
- La fuente pasa a fuentes múltiples (`[() => número, () => tipo, () => modalidad]`), que Vue compara valor por valor.
- `update` solo se llama si cambia `targetWarehouseStorageId` u `openDepositCount`.
- Las dos búsquedas (exacta y sugerencias) descartan una respuesta que llega después de otra más nueva (contador de petición, como `AppSearchSelect.vue`).

**Mientras se corrige:** en la capacitación, cerrar las páginas de registro que tengan un número escrito sin guardar. El ciclo corre mientras la página siga abierta.

### D4 — Barrido de peticiones en ciclo en toda la app (hallazgo 3)

Revisados todos los `watch`, `watchDebounced`, `watchEffect`, intervalos, sondeos, SignalR y reintentos de `F/app/`.

| Hallazgo | Dónde | Cambio |
| --- | --- | --- |
| Ciclo real (el único) | `RegistrationEntrySection.vue:79` | D3 |
| Una consulta por tecla al mismo endpoint, sin espera y sin descartar respuestas viejas | `F/app/features/foreign-trade/components/EntryEditForm.vue:214-229` (Comercio Exterior, corrección de la entrada) | `watchDebounced` de 300 ms, fuentes múltiples y descarte de respuestas viejas |
| La misma fuente frágil, sin ciclo hoy: se dispara de nuevo con cualquier reactivación aunque los valores sean iguales. Algunas reinician el formulario si la consulta trae datos nuevos | `AppListDetail.vue:196`, `PendingDepositPanel.vue:85`, `DepositMainDataStage.vue:127`, `DepositProductDialog.vue:60`, `EntryCargoUnitDialog.vue:23`, `EntryEditForm.vue:187`, `ReleaseEditableRow.vue:117` y `118`, `FormulaSimulator.vue:89` y `151`, `NoveltyFormDialog.vue:171`, `ReceptionDialog.vue:90`, `F/app/pages/billing/invoices/index.vue:94` y `95`, `F/app/pages/index.vue:112` | Fuentes múltiples. Donde había `deep: true`, se conserva |
| Carga incremental automática: si el servidor dice que hay más filas pero la página llega vacía, la pediría sin fin | `F/app/components/app/AppListDetail.vue:196-207` | La carga automática se detiene cuando una página no agrega filas, hasta que la lista cambie (filtro, pestaña o lectura nueva). El desplazamiento y la flecha abajo siguen pidiendo |
| Sondeo de Trazabilidad cada 30 s, también con la pestaña oculta | `F/app/pages/index.vue:123-126` | No refresca con la pestaña oculta y refresca al volver, como `refetchInterval` de vue-query |
| Guardia nueva | `F/test/unit/guards/` | Prohíbe que la fuente de un `watch`, `watchDebounced`, `watchThrottled` o `whenever` sea una función que devuelve un arreglo u objeto literal |

**Revisado sin hallazgos:**
- SignalR: reconexión automática con cinco intentos y sin reintento propio.
- Sonda de conexión del API: un solo intervalo, que se limpia al reconectar.
- Renovación del token por 401: un reintento por petición (`_retry`).
- Reintentos de vue-query: `shouldRetryQuery`.
- `refetchInterval` de la cola de báscula, Recepción, Estadísticas y «En planta»: vue-query los pausa con la pestaña oculta.
- Escáner de código de barras: limpia su intervalo al desmontar.
- `watch` profundos: ninguno escribe en su propia fuente.
- Escritura de la URL en Trazabilidad: compara antes de escribir.

### D5 — El selector deja la opción cuyo nombre coincide con lo escrito (hallazgo 4)

**Causa,** reproducida con PrimeVue 4.5.5 en una página aislada:
- `AppSearchSelect` usa `AutoComplete` con `force-selection`.
- Al hacer clic en una opción, el campo pierde el foco en el `mousedown` y dispara `change` antes del clic.
- Con `force-selection`, `change` busca la opción cuyo nombre es igual a lo escrito («arroz» → «ARROZ»), la elige y cierra la lista. El clic en «ARROZ BLANCO» se pierde.
- La segunda vez funciona porque el texto no cambió y no hay `change`.

**Cambio,** en `F/app/components/app/AppSearchSelect.vue`: `pt.option.onMousedown` con `preventDefault()`. El foco no sale del campo al elegir con el ratón y el clic elige la opción pulsada. Probado en la página aislada: el clic en «ARROZ BLANCO» deja «ARROZ BLANCO».

**Se conserva:**
- Escribir el nombre exacto y salir con Tab elige esa opción.
- Un texto que no coincide se borra.

**Alcance:** corrige todas las listas con búsqueda de la app (productos, transportadoras, conductores, clientes, terceros). La validación del backend («producto repetido») es correcta y no cambia.

### D6 — Ambiente de capacitación

- Tras la fusión en `develop` (fase I), el frontend de 3016 toma los cambios solo, porque corre `nuxt dev` sobre el checkout principal.
- El API de 5296 necesita reinicio para tomar D2: menos de un minuto sin servicio. Cuándo, según P4.
- El frontend del túnel (3017) es un build de producción en un worktree del scratchpad de otra sesión: necesita un build nuevo para tener los arreglos.

---

## 2. Contrato

```
GET /api/v1/weighbridge/storage/document-candidates
    ?number=…&primaryDocumentTypeId=…&partial=false&recent=false
→ StorageDocumentCandidateDto[] + createdAt (DateTimeOffset, UTC)
```

**Frontend** (`F/app/features/weighbridge/contracts/registration.ts`):
- `documentCandidateQuerySchema` suma `recent: z.boolean().optional()`.
- `documentCandidateSchema` suma `createdAt: dateTimeSchema`.

`F/app/features/foreign-trade/services/deposit-edit.http.ts` usa el mismo esquema y no envía `recent`.

---

## 3. Fases

### BE-1 — Fecha de creación y filtro de un mes (backend)

**Archivos:**
- `B/Wms.Application/Weighbridge/Common/Dtos/StorageDocumentCandidateDto.cs`
- `B/Wms.Application/Weighbridge/Common/Services/StorageDocumentLookup.cs` (`GetCandidatesAsync`)
- la clase pura nueva de D2
- `GetStorageDocumentCandidatesQuery.cs`, `GetStorageDocumentCandidatesHandler.cs`
- `B/Wms.Api/Controllers/v1/EntryCorrectionController.cs:139-151`

**Pruebas:**
- `Wms.Tests`: el corte por mes (fin de mes, 31 → 30, cambio de año) y la fecha de creación de un migrado.
- `B/Wms.IntegrationTests/Weighbridge/DocumentCandidatesTests.cs`:
  - con `recent=true` no sale un depósito de más de un mes. Se envejece con `ExecuteUpdateAsync` sobre `CreatedAt`, en la base de Testcontainers;
  - sin `recent` sí sale;
  - `createdAt` viene en la respuesta;
  - las sugerencias también filtran.

**Compuertas:** `dotnet build`; `dotnet test` de los filtros `DocumentCandidates` y `StorageDocumentRecency`.

### FE-1 — Hallazgos 1 a 4 en el registro y en el selector (frontend)

**Archivos:**
- `RegistrationTruckSection.vue` (D1) y, según P3, `DirectReceptionTruckSection.vue`
- `RegistrationEntrySection.vue` (D2 y D3)
- `contracts/registration.ts` (§2)
- `EntryEditForm.vue:214` (D4, fila 2)
- `AppSearchSelect.vue` (D5)

**Pruebas** (specs de lo tocado):
- `RegistrationTruckSection.spec.ts`: queda abierta tras elegir el último dato y se cierra con «Listo»; con datos completos que llegan de afuera muestra el resumen.
- `RegistrationEntrySection.spec.ts`:
  - una sola consulta por cambio, y ninguna más en 2 s sin cambios (temporizadores falsos);
  - envía `recent=true`;
  - muestra «Creado».
- `AppSearchSelect.spec.ts`: la opción lleva el `mousedown` que evita perder el foco.
- La prueba de `EntryEditForm` que exista: espera de 300 ms.

**Compuertas:** `yarn test` de esos specs; `yarn lint` de los archivos tocados.

### FE-2 — Barrido (frontend)

**Archivos:** los de D4, filas 3 a 6, y la guardia nueva.

**Pruebas:**
- la guardia, en verde sobre el código final;
- `AppListDetail.spec` (si existe; si no, uno nuevo): con `hasMore` y una página vacía no se pide otra sola;
- los specs existentes de los componentes tocados.

**Compuertas:** `yarn test` de los tocados y de `test/unit/guards/`; `yarn lint` de los tocados.

### I — Integración, QA y fusión

1. **Compuertas completas:**
   - backend: `dotnet build Wms.sln`, `dotnet test Wms.Tests` e `Wms.IntegrationTests` con los filtros `Weighbridge` y `ForeignTrade`;
   - frontend: `yarn test`, `yarn lint` (igual o menos errores que en `2aada2d`) y `yarn build`.

   Se informan las cifras de antes y después.
2. **QA en navegador** con el API del worktree en 5297 y el frontend en 3018, sobre `wmsdb`. Los datos de prueba se crean por el API; nada en `wms_capacitacion`.

   | Caso | Qué se comprueba |
   | --- | --- |
   | QA-AC-01 | «Camión y conductor» sigue abierta al elegir el conductor y se cierra con «Listo» |
   | QA-AC-02 | Las tarjetas muestran «Creado». Un depósito de más de un mes no sale en Báscula y sí en la corrección de Comercio Exterior |
   | QA-AC-03 | Al escribir el número: una consulta por cambio y cero peticiones en 15 s sin tocar nada, contadas con `read_network_requests` |
   | QA-AC-04 | Con «ARROZ» en la primera línea, escribir «arroz» en la segunda y hacer clic en «ARROZ BLANCO» deja «ARROZ BLANCO», y el guardado pasa |
   | QA-AC-05 | En la corrección de la entrada de Comercio Exterior, escribir un número hace una sola consulta tras la espera |
   | QA-AC-06 | Trazabilidad con la pestaña oculta no pide nada; al volver, refresca |
3. **Fusión** `--no-ff` en `develop` de cada repo y push.
4. **Docs:**
   - estado en §5 y en `D/planes/README.md`;
   - decisión nueva `DEC-095` en `D/contexto/decisiones.md`: Báscula muestra los depósitos de máximo un mes, con la fecha de creación;
   - `D/contexto/estado.md` si cambia algo.
5. **Capacitación:** según P4 (D6).

---

## 4. Riesgos

| Riesgo | Mitigación |
| --- | --- |
| Un camión de un documento con depósito abierto de más de un mes crea un depósito nuevo desde Báscula | Es lo pedido (P2). Comercio Exterior lo mueve al depósito viejo con la corrección de la entrada, que no filtra |
| `preventDefault` en el `mousedown` de las opciones cambia la interacción del selector | Solo afecta a las opciones: la barra de desplazamiento y el arrastre táctil quedan en el contenedor. El toque en el celular sigue llegando como clic. Se prueba en QA-AC-04 |
| Las fuentes múltiples dejan de disparar cuando los valores no cambian | Es el comportamiento buscado. Se revisó cada sitio de D4: ninguno dependía de dispararse con valores iguales |
| Editar el checkout principal llegaría en caliente a la capacitación | Worktrees (§0.3) |

---

## 5. Estado

| Fase | Estado | Commit |
| --- | --- | --- |
| BE-1 | Pendiente | — |
| FE-1 | Pendiente | — |
| FE-2 | Pendiente | — |
| I | Pendiente | — |

---

## 6. Preguntas para el usuario

| # | Pregunta | Recomendación |
| --- | --- | --- |
| P1 | ¿Qué fecha es la «fecha de creación»? En los depósitos v2, `CreatedAt`. En los migrados, `CreatedAt` es el día de la migración: después del despliegue todos se verían «creados» ese día y pasarían el filtro durante un mes | `CreatedAt` en los v2 y la fecha de ingreso del legacy (`EntryDate`) en los migrados |
| P2 | ¿El límite de un mes aplica también a los depósitos abiertos, o solo a los cerrados y migrados? | A todos, como se pidió. Comercio Exterior conserva la lista completa para mover un camión a un depósito viejo |
| P3 | ¿El arreglo de «Listo» va también en «Camión y conductor» de la recepción directa de Bodega, que tiene el mismo comportamiento? | Sí |
| P4 | ¿Cuándo se reinicia el API de capacitación (5296) para tomar D2, tras la fusión? | Al terminar la fase I, avisando antes; el frontend de 3016 se actualiza solo |
