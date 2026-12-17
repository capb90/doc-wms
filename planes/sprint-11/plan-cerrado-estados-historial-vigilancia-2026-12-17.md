# Plan cerrado — Estados del camión en Vigilancia › Historial, sin «Autorizar salida» ni «Agregar manifiesto»

> **Fecha:** 17 de diciembre de 2026.
>
> **Estado:** **aprobado por el usuario el 2026-12-17, con P1 = A** («Apruebo con P1 = A»). **Ejecutado completo el 2026-12-17** (§8, `DEC-123`). QA del usuario aprobada y **en `develop` el 2026-12-17** (BE `ec15fd59`, FE `3eb7e12`); **en staging como `v1.0.0-rc.7` el 2026-12-17**, sin migraciones.
>
> **Origen:** pregunta del usuario del 2026-12-17 sobre `/operations/entries/history`: registró una salida y el ingreso siguió «Registrado». Diagnóstico en §1. El usuario pidió:
> 1. que el estado diga si el camión **está en patio**, si **Báscula o Bodega ya lo ingresaron** y si **ya salió**: aceptó los cuatro estados «En patio», «En báscula», «En bodega» y «Salió»;
> 2. quitar **«Autorizar salida»** y **«Agregar manifiesto»**, que el operario de Vigilancia no usa.
>
> **Base:** BE `develop` `a7c70635`; FE `develop` `60570d9`; docs `main` `84ab2db`.
>
> **Rama:** `ac/estados-historial-vigilancia`, en BE y FE, desde `develop`. Pasa a `develop` solo con la QA del usuario.
>
> **Backend:** sí, sin migración (P1 = A): el DTO del ingreso gana `stage` y la lista, el filtro `stage`. **Frontend:** sí.
>
> **Rutas:** `B/` = `Backend/wms-api/`, `BL/` = `B/Wms.Application/Logistics/EntryLogs/`, `F/` = `Frontend/wms/`, `FH/` = `F/app/pages/operations/entries/history.vue`.

---

## 1. Estado actual (con su fuente)

### 1.1 «Registrado» y «Completado» no hablan de la salida

- El ingreso nace `Registered` (`B/Wms.Domain/Entities/Logistics/EntryLog.cs:72`). `EvaluateCompletionStatus` lo pasa a `Completed` si tiene **conductor y motivo** (`EntryLog.cs:219-225`): mide datos completos, no el recorrido.
- Esa regla solo corre al **corregir el motivo** (`EntryLog.cs:136`). No corre al crear el ingreso con conductor y motivo, ni al asignar el conductor en Báscula (`AssignDriver`, `EntryLog.cs:81`; `B/Wms.Application/Weighbridge/Common/Services/EntryLogInfoUpdater.cs:79-124`), ni al registrar la salida (`RegisterDeparture`, `EntryLog.cs:93-104`). Casi todos los ingresos quedan «Registrado».
- El estado también decide si se ve «Autorizar salida» (`FH:147`, `FH:196`): un camión que salió lo conserva y uno corregido a «Completado» lo pierde aunque siga en planta.
- `EntryLog.Status` lo leen además Báscula y la corrección: `PendingEntryLogDto`, `ServiceRecordDetailDto` y `StorageDocumentCandidateMapper` (`B/Wms.Application/Weighbridge/Common/Dtos/PendingEntryLogDto.cs:34`, `ServiceRecordDetailDto.cs:46`, `StorageDocumentCandidateMapper.cs:68`). La cola de Báscula ya no lo usa para filtrar (`WeighbridgeQueueFilters.cs:15`).

### 1.2 «Autorizar salida» no registra la salida

- El menú llama a `POST entry-logs/{id}/departure-authorizations` (`F/app/features/entries/services/entry-log.http.ts:17-20`), que crea una `DepartureAuthorization` **pendiente** (`BL/../DepartureAuthorizations/Commands/CreateDepartureAuthorization/CreateDepartureAuthorizationHandler.cs:39-41`). La salida solo se escribiría al **aprobarla** (`UpdateDepartureAuthorizationHandler.cs:86`), y ninguna pantalla aprueba: `useUpdateDepartureAuthorization` no tiene usos.
- La salida real la registra Vigilancia › Salidas con `POST entry-logs/{id}/departure` (`RegisterDepartureHandler.cs:50-56`).

### 1.3 «Agregar manifiesto» duplica lo que hace Báscula

- El manifiesto lo crea Báscula al iniciar el pesaje de un depósito (`B/Wms.Application/Weighbridge/Commands/Storage/Initiate/InitiateStorageWeighingHandler.cs:423-431`) y lo corrige la corrección de la entrada (`EntryCorrectionService.cs:361-369`). El de Vigilancia (`POST entry-logs/{id}/manifests`) agrega otro, sin relación con el de Báscula.

### 1.4 Qué deja cada área sobre el camión

- **Báscula:** el vínculo con un servicio (`ServiceRecordEntryLog`) y el ciclo de pesaje (`WeighbridgeCycle`). El descarte borra el vínculo (`EntryLog.cs:26-30`). Trazabilidad toma como no vigentes el servicio `Discarded` y el ciclo anulado o `Canceled` (`B/Wms.Application/Traceability/TruckFactsReader.cs:35`, `:45`).
- **Bodega:**
  - la **recepción**: `ReceptionLog` activa en `Completed` o `Unloaded` sobre una entrada de depósito no anulada (`B/Wms.Application/Warehouse/Alerts/WarehouseClockReader.cs:140-142`);
  - el **cargue o la salida de patio** de una salida de mercancía no cancelada (`ExitWarehouseRecord.IsAttended`, `B/Wms.Application/Exits/Common/ExitWarehouseRecord.cs:21-22`), atada al camión por el vínculo, por el ciclo o por placa y ventana de tiempo (`GetTraceabilityTrucks.cs:148-155`);
  - el **uso de montacargas** con `EntryLogId` (`B/Wms.Domain/Entities/Warehouse/ForkliftUse.cs:25`).
- **No sirven como señal de Bodega:** `HasDeposits` (`GetAllEntryLogsHandler.cs:120`), porque la entrada de depósito la crea Báscula al iniciar el pesaje (`InitiateStorageWeighingHandler.cs:371`), ni `HasOperation` (`:119`), que cuenta vínculos y ciclos sin mirar si siguen vigentes.

## 2. Decisiones

- **D1 — Etapa del camión** (pedido del usuario, 2026-12-17). Enum `EntryLogStage` en `B/Wms.Domain/Enums/` con `Yard` «En patio», `Weighbridge` «En báscula», `Warehouse` «En bodega» y `Departed` «Salió». Gana la etapa más avanzada: `Departed` si hay `DateTimeDeparture`; si no, `Warehouse` si Bodega lo atendió (D3); si no, `Weighbridge` si Báscula lo atendió (D2); si no, `Yard`. Regla pura `EntryLogStageRules.Resolve(departed, attendedByWarehouse, attendedByWeighbridge)` en `BL/Common/`, probada en `Wms.Tests`.
- **D2 — Báscula lo atendió:** tiene un vínculo con un servicio que no está `Discarded`, o un ciclo sin `VoidedAt` y distinto de `Canceled` (mismo criterio que `TruckFactsReader`). Con el servicio descartado o el ciclo anulado, el camión vuelve a «En patio».
- **D3 — Bodega lo atendió:** cualquiera de los tres registros de §1.4: recepción recibida, cargue o salida de patio de una salida no cancelada, o uso de montacargas. La salida se ata al camión con el mismo predicado de Trazabilidad (`GetTraceabilityTrucks.cs:148-155`), con `LoadedAt ?? YardExitAt` dentro de la estancia.
- **D4 — En el servidor, sin evaluar en memoria.** Los dos predicados (D2 y D3) viven en un solo lugar, `EntryLogStageQuery` en `BL/Common/`. Los usan la proyección de la lista, el filtro y el detalle, así que el filtro y la paginación salen de SQL.
- **D5 — Contrato.** `EntryLogDto` gana `Stage`, que llenan la lista y el detalle (`GetEntryLogHandler`). Los comandos que devuelven el DTO la fijan sin consultar: `CreateEntryLogHandler` `Yard` y `RegisterDepartureHandler` `Departed`. `GetAllEntryLogsQuery` gana `Stage`, uno o varios separados por coma, con `ListFilters.ParseEnumList<EntryLogStage>`; un valor desconocido da el 400 de siempre. La etapa no se ordena: el orden sigue por placa, ingreso y salida.
- **D6 — `status` se queda sin uso en Vigilancia (P1 = A).** La columna, el enum `EntryLogStatus`, `EvaluateCompletionStatus`, el filtro `status` y el campo `status` del DTO quedan como están, porque Báscula los sigue leyendo (§1.1). Vigilancia deja de mostrarlos.
- **D7 — Historial (`FH`).**
  - La columna «Estado» muestra la etapa: `Tag` «En patio» (warn), «En báscula» (info), «En bodega» (info) y «Salió» (success). Filtro de selección con las cuatro, sin orden.
  - La misma etapa va en la tarjeta del celular (badge), en el estado del drawer y en la columna «Estado» del Excel.
  - Los textos y tonos salen de un solo mapa en `F/app/features/entries/utils/entry-log-stage.ts`, con su spec.
- **D8 — Se quitan «Autorizar salida» y «Agregar manifiesto».**
  - Del menú de la fila y del encabezado del drawer (`FH:146-148`, `FH:192-203`) salen las dos acciones, sus diálogos (`FH:280-314`), sus estados y las mutaciones `useAuthorizeDepartureMutation` y `useAddManifestMutation` con sus métodos en `entry-log.source.ts` y `entry-log.http.ts`. Quedan «Ver detalle» y «Corregir».
  - En `F/app/features/entries/components/EntryLogDetail.vue` sale el botón «Agregar» de «Manifiestos» (con el evento `add-manifest`) y la sección «Autorizaciones de salida». «Manifiestos» queda de solo lectura, con lo que puso Báscula.
- **D9 — El backend no cambia en esos dos flujos.** Los endpoints `departure-authorizations` y `manifests`, sus entidades y sus datos siguen igual. El código legado del frontend que todavía los nombra (`F/app/features/entries/services/entry-service.ts`, `composables/useMutations.ts`) no se toca en este plan.
- **D10 — Sin relleno.** La etapa se calcula al consultar, así que los ingresos que ya existen la muestran bien desde el primer día.

## 3. Fases

| Fase | Repo | Qué | Criterio de salida |
| --- | --- | --- | --- |
| BE-1 | BE | D1 a D6: enum, `EntryLogStageRules` con pruebas unitarias (las 8 combinaciones), `EntryLogStageQuery`, lista, filtro, detalle y los dos comandos. Pruebas de integración en `Wms.IntegrationTests/Logistics/EntryLogListTests.cs` (o una clase nueva): una por etapa, cada señal de D2 y D3 por separado, servicio descartado y ciclo anulado de vuelta a «En patio», salida que gana a todo, filtro con una y con dos etapas, paginación con filtro y el detalle | Pruebas de lo tocado en verde; `has-pending-model-changes` limpio; commit y push |
| FE-1 | FE | D7 y D8: contrato (`entryLogStageSchema`, `stage` en el ingreso y en la consulta) y su spec, `entry-log-stage.ts` con spec, `FH`, `EntryLogDetail.vue`, `entry-log.queries.ts`, `entry-log.source.ts` y `entry-log.http.ts`; el comentario de cabecera de `FH` al día | `yarn test`, `yarn typecheck`, `yarn build` y `yarn lint` de lo tocado; commit y push |
| I | BE, FE, docs | Compuertas completas; QA-EV-01 a 07 en local; `DEC-123`; `contexto/estado.md`, este plan y `planes/README.md` | Casos en PASA; cifras antes y después |

BE-1 y FE-1 pueden correr en paralelo: FE-1 arma el contrato desde D5. I va al final.

## 4. Casos de QA (fase I)

| Caso | Qué se verifica |
| --- | --- |
| QA-EV-01 | Ingreso nuevo desde Vigilancia: «En patio» en la tabla, en la tarjeta del celular y en el drawer |
| QA-EV-02 | El mismo camión registrado en Báscula (vínculo con servicio): «En báscula». Con el servicio descartado: vuelve a «En patio» |
| QA-EV-03 | Ingreso de depósito recibido por Bodega: «En bodega». Recepción directa sin báscula: «En bodega» |
| QA-EV-04 | Salida de mercancía con cargue registrado: «En bodega»; uso de montacargas sobre el ingreso: «En bodega» |
| QA-EV-05 | Salida registrada en Vigilancia › Salidas: «Salió», también para un camión que pasó por Báscula y Bodega |
| QA-EV-06 | Filtro «Estado» con una y con dos etapas, junto con la placa y las fechas; el Excel lleva la etapa en «Estado» |
| QA-EV-07 | El menú de la fila y el drawer solo tienen «Ver detalle» y «Corregir»; el detalle no tiene «Autorizaciones de salida» y «Manifiestos» no tiene «Agregar». Regresión: «Corregir» igual que hoy |

## 5. Riesgos

- **La etapa es la del último área que registró, no la ubicación exacta.** En una salida, el camión vuelve a Báscula a pesarse después del cargue y sigue «En bodega» hasta que sale. Es la regla de D1 («gana la más avanzada»): para el detalle de pesajes está el historial de Báscula.
- **Costo de la consulta.** Cada fila evalúa varios `EXISTS`. Las tablas tienen índice por `entry_log_id` en vínculos, ciclos y montacargas. El predicado de salidas por placa y tiempo es el más caro; I mide el tiempo de la lista con `all=true` en `wmsdb` y lo informa.
- **Autorizaciones pendientes en los datos.** Las que se crearon con «Autorizar salida» siguen en la base sin mostrarse. No cambian nada: nunca registraron una salida.

## 6. Preguntas para el usuario

**Respuesta del usuario (2026-12-17):** «Apruebo con P1 = A».

- **P1 — Qué pasa con el estado viejo («Registrado» y «Completado»):**
  - **A (recomendada):** se queda en la base y en el API y Vigilancia deja de mostrarlo (D6). Sin migración, y Báscula no cambia.
  - **B:** se elimina: columna, enum, `EvaluateCompletionStatus`, filtro y campo del DTO en Vigilancia y en Báscula, con una migración `RemoveEntryLogStatus`. Deja el modelo limpio, pero suma una fase de backend que toca los DTO de Báscula y sus pruebas.

## 7. Mensajes de commit sugeridos

- BE-1: `feat(vigilancia): etapa del camión en el historial de ingresos: en patio, en báscula, en bodega o salió (BE-1, estados del historial de Vigilancia)`
- FE-1: `feat(vigilancia): el historial muestra y filtra la etapa del camión y quita «Autorizar salida» y «Agregar manifiesto» (FE-1, estados del historial de Vigilancia)`
- I: `docs: estados del historial de Vigilancia ejecutados (DEC-123)`

## 8. Registro de ejecución

| Fase | Estado | Commit | Notas |
| --- | --- | --- | --- |
| BE-1 | **Cerrada el 2026-12-17** | BE `8f8f5bb3` | D1 a D6. `EntryLogStage`, `EntryLogStageRules` (8 casos en `Wms.Tests`) y `EntryLogStageQuery`: D2 y D3 se escriben una sola vez y el `CASE` de SQL se arma desde la tabla de verdad de la regla pura, así que la prioridad tampoco se repite. Sirven a la lista, al filtro (antes de paginar) y al detalle. `stage` en el JSON: `Yard`, `Weighbridge`, `Warehouse` o `Departed`. La query `stage=Yard,Departed` no distingue mayúsculas; un valor desconocido da 400. `EntryLogStageTests`: 10 casos de integración, uno por señal de D2 y D3, con vuelta a `Yard` al descartar o anular, filtro y paginación. Logistics de integración pasa de 26 a 36 casos; `build` 0 errores; `has-pending-model-changes` limpio. Caso borde (`DEC-002`): un camión con entrada de depósito pero sin recepción queda `Weighbridge` |
| FE-1 | **Cerrada el 2026-12-17** | FE `c5d59bd` | D7 y D8. Contrato con `entryLogStageSchema` y `stage` en el ingreso y en la consulta; sin `departureAuthorizationSchema` ni `manifestCreateSchema`, que quedaron sin usos. Mapa `entry-log-stage.ts` con su spec. En el historial, la etapa va en la tabla, en la tarjeta del celular, en el drawer y en el Excel. El menú y el drawer quedan con «Ver detalle» y «Corregir». `EntryLogDetail` tiene «Manifiestos» de solo lectura y ya no tiene «Autorizaciones de salida». `entry-service.ts` y `useMutations.ts` no se tocan (D9). Specs: 5 archivos y 21 pruebas, más las guardias de listado (9 archivos, 51 pruebas); `typecheck` 0; lint de lo tocado 0 → 0; `build` 0. Caso borde (`DEC-002`): el filtro «Estado» es de **multiselección**, porque QA-EV-06 filtra con dos etapas |
| I | **Cerrada el 2026-12-17** | FE `f2ce9d5` y `2f13293`; BE sin cambios (`8f8f5bb3`) | Informe `informe-qa-estados-historial-vigilancia-2026-12-17.md`, evidencias en `evidencias-estados-historial-vigilancia/`. **Compuertas** (antes `develop` → después): `build` 0 errores y 244 avisos → igual; `has-pending-model-changes` limpio; `Wms.Tests` 4088 → 4096; `Wms.IntegrationTests` 1371 → 1381 (10 min 15 s); `yarn test` 2015 → 2022 en 280 archivos; `typecheck` 0 → 0; lint 395 errores y 559 avisos → igual; `yarn build` correcto. **Contrato real:** `stage` en los 90 ingresos de `wmsdb`, igual a una consulta SQL de control (0 diferencias); filtro con una y dos etapas, sin distinguir mayúsculas, antes de paginar, con la placa y las fechas; valor desconocido 400. **Tiempo** de `GET entry-logs?all=true` (90 ingresos, 20 llamadas): mediana 10,4 ms en la rama frente a 12,5 ms en `develop` (máximos 18,9 y 19,1 ms; en frío 153 y 140 ms); con `stage=Warehouse,Departed`, mediana 12,2 ms. **QA-EV-01 a 07 en PASA** en local (API 5301, frontend 3021, `wmsdb`, usuarios `vigilancia` y `admin`), con QEV701 (patio → báscula → patio al anular el solo pesaje), QEV702 (recepción directa → bodega → salió), QPP605 (montacargas → bodega), QAF405 (Báscula y Bodega → salió), QAF402 y PUB010 (bodega) y el Excel con la etapa. **Defectos corregidos:** `f2ce9d5`, el fixture de la recepción directa sin `stage` hacía fallar `mocks.spec.ts`; `2f13293`, defecto anterior a la rama: «Corregir» guardaba pero mostraba «La respuesta del servidor no tiene la forma esperada» (el esquema exigía `entryLog.licensePlate`) |
| Fusión | **Hecha el 2026-12-17** | BE `ec15fd59`, FE `3eb7e12` (`--no-ff` en `develop`) | QA del usuario aprobada («QA aprobada, fusiona»). `develop` no se había movido desde la base (BE `a7c70635`, FE `60570d9`), así que el árbol fusionado es el que se probó en la rama. **Sin desplegar;** sin migraciones |
| Despliegue | **Hecho el 2026-12-17** | BE `cc93fa69`, FE `0ab286c` (CHANGELOG, etiqueta `v1.0.0-rc.7`) | Con la aprobación del usuario («Despliega a staging la rama develop, con los ultimos ajsutes realizados»), junto con `DEC-121`, `DEC-122` y `DEC-123`. Sin migraciones. En staging, «Estado» del historial muestra 6 «En patio» y 2 «En bodega», sin «Autorizar salida» ni «Agregar manifiesto». Respaldo previo `53be4a76`; `smoke` OK; conteos iguales antes y después (pendientes 133, facturas 133, depósitos 106) |
