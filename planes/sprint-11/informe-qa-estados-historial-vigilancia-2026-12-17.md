# Informe de la fase I — Estados del camión en Vigilancia › Historial (compuertas, contrato, QA en el navegador y documentos)

> **Fecha de corte:** 2026-12-17. **Plan:** `planes/sprint-11/plan-cerrado-estados-historial-vigilancia-2026-12-17.md` (fase I, con P1 = A). **Decisión:** `DEC-123`.
> **Código probado:** rama `ac/estados-historial-vigilancia`, publicada en los dos repos.
> - **BE `8f8f5bb3`:** BE-1, sin cambios en esta fase.
> - **FE `2f13293`:** FE-1 (`c5d59bd`) y los dos arreglos de esta fase (`f2ce9d5` y `2f13293`, §4).
>
> Referencia «antes»: `develop` BE `a7c70635` y FE `60570d9`.
> **Ambiente:** local, con la base `wmsdb` (Docker, puerto 5433). El API de la rama en `http://localhost:5301` y el frontend de la rama en `http://localhost:3021` (dev server), con entradas propias en `.claude/launch.json` (`wms-api-estados` y `wms-frontend-estados`). Los puertos 5281 y 3000 del usuario no se tocaron. Navegador integrado a 1440 × 900 y en celular (375 × 812). **Los dos servidores quedan corriendo para la QA del usuario.**
> **Migraciones:** ninguna en este plan; `has-pending-model-changes` sale limpio. No se tocaron `wms_capacitacion`, `wms_ensayo_df` ni staging.
> **Usuarios:** `vigilancia` y `admin` en el navegador; `bascula` y `bodega` por el API para preparar datos. Sin contraseñas en este documento.
> **Datos:** preparados con la app o con el API; las consultas SQL fueron de solo lectura.
> **Evidencias:** `planes/sprint-11/evidencias-estados-historial-vigilancia/`.
> **Sin fusionar en `develop` ni desplegar:** esperan la QA y la aprobación del usuario.

## 1. Compuertas (suite completa)

| Compuerta | Antes (`develop`) | Después (BE `8f8f5bb3`, FE `2f13293`) | Resultado |
| --- | --- | --- | --- |
| `dotnet build Wms.sln` | 0 errores, 244 avisos (medido en un worktree temporal de `develop`) | **0 errores, 244 avisos** | Verde |
| `dotnet ef migrations has-pending-model-changes` | Limpio | **Limpio** («No changes have been made to the model since the last migration.») | Verde |
| `dotnet test Wms.Tests` | 4088 de 4088 (medido) | **4096 de 4096** (+8: `EntryLogStageRulesTests`) | Verde |
| `dotnet test Wms.IntegrationTests` | 1371 de 1371 (ver nota) | **1381 de 1381** (+10: `EntryLogStageTests`), 10 min 15 s, sin intermitentes | Verde |
| `yarn test` | 2015 en 279 archivos (ver nota) | **2022 de 2022** en 280 archivos, exit 0 | Verde |
| `yarn typecheck` | 0 | **0** `error TS`, exit 0 | Verde |
| `yarn lint` | 954 problemas: 395 errores, 559 avisos | **954 problemas: 395 errores, 559 avisos**, exit 1 | Sin cambio |
| `yarn build` | Exit 0 | **Exit 0** («Build complete!») | Verde |

- **El «antes» de `Wms.IntegrationTests` y del frontend** es la cifra que registró la fase I del primer peso: el árbol de `develop` es idéntico al de esa rama (`git diff 06a864bf a7c70635` y `git diff 94ded13 60570d9` salen vacíos). El build y `Wms.Tests` de `develop` se midieron de nuevo en un worktree temporal, que se borró.
- **La primera corrida de `yarn test` en la rama falló** (2020 de 2021): `test/unit/warehouse/mocks.spec.ts` rechazaba el ingreso simulado de Bodega porque no traía `stage`. FE-1 solo había corrido los specs de lo tocado. Se corrigió el fixture (§4) y la suite quedó en 2022 de 2022.
- Las compuertas del FE se corrieron de nuevo con el código final (después de `2f13293`), con el dev server detenido.

## 2. Contrato real

Contra el API de la rama (`GET entry-logs`, como `vigilancia`):

- **`stage` en cada ingreso:** los 90 ingresos de `wmsdb` traen `Yard` (8), `Weighbridge` (50), `Warehouse` (19) o `Departed` (13). Una consulta SQL de control, escrita aparte con D1 a D3 (solo lectura), da la misma etapa en los 90: **0 diferencias**.
- **Filtro:** `stage=Yard` → 8; `stage=Yard,Departed` → 21 (8 + 13); `stage=warehouse,DEPARTED` → 32 (no distingue mayúsculas); `stage=Weighbridge&pageSize=10&pageIndex=2` → 10 filas de 50 en 5 páginas (filtra antes de paginar); `stage=Bogus` → 400 «El valor «Bogus» no es válido para stage.».
- **Con la placa y las fechas:** `stage=Warehouse&licensePlate=QAF` → 7; `stage=Warehouse,Departed&dateTimeEntryFrom=2026-11-29&dateTimeEntryTo=2026-12-16` → 13 (con la fecha de Colombia: QCP301 entró el 16/12 a las 19:51).
- **El frontend** manda el filtro de una y de dos etapas como `stage=…` separado por comas (QA-EV-06).

### Tiempo de la lista (riesgo de §5 del plan)

`GET entry-logs?all=true` en `wmsdb` (90 ingresos), 20 llamadas seguidas después de una de calentamiento:

| API | Mínimo | Mediana | p90 | Máximo |
| --- | --- | --- | --- | --- |
| Rama (5301) | 7,8 ms | **10,4 ms** | 13,0 ms | 18,9 ms |
| `develop` (5302, temporal) | 10,5 ms | **12,5 ms** | 15,0 ms | 19,1 ms |
| Rama con `stage=Warehouse,Departed` (10 llamadas) | 10,4 ms | 12,2 ms | — | 19,8 ms |

La primera llamada en frío tardó 153 ms en la rama y 140 ms en `develop`. **Sin diferencia medible.** La base local es chica: `wms_ensayo_df` y `wms_capacitacion` tienen menos ingresos aún (1 y 8), así que no se midió con el volumen de staging. El API temporal de `develop` se detuvo al terminar.

## 3. QA en el navegador (QA-EV-01 a 07)

### 3.1 Datos

| Placa | Qué se hizo | Etapa final |
| --- | --- | --- |
| QEV701 | Ingreso en la app con «Solo Bascula» (vehículo nuevo); solo pesaje por el API (`POST weighbridge/weighing-only/initiate`, sin peso; servicio `f1d96988-…`); anulación sin pesaje por el API (`POST weighbridge/service-records/{id}/void`: el servicio queda `Discarded` y se borra el vínculo) | «En patio», sin operación |
| QEV702 | Ingreso en la app con «Solo bodega»; recepción directa por el API (`POST warehouse/receptions/without-weighbridge`, inspección `2026INSP00008`, «Queda sobre el vehículo»); salida en Vigilancia › Salida a las 09:38 | «Salió» |
| QPP605 | Ya existía (solo báscula, «En báscula»). Uso de montacargas iniciado por el API (`POST warehouse/forklift-uses/start`, horómetro 1000, Sencillo) | «En bodega»; **el uso queda en curso** |
| QAF405 | Ya existía (ciclo completo de Báscula y recepción de Bodega). Salida en Vigilancia › Salida a las 09:38 | «Salió» |
| QPP606 | Ya existía («En patio»). Corregido dos veces en la app (motivo a «Descargue mercancia exportacion» y de vuelta a «… importacion») | «En patio», «Corregido» |

Ingresos existentes usados sin cambios: **QAF402** (depósito recibido por Bodega después de Báscula), **PUB010** (salida de mercancía con cargue, atada por placa y estancia) y **QPP602** (Báscula, con depósito sin recepción).

### 3.2 Casos

| Caso | Resultado | Qué se vio | Evidencia |
| --- | --- | --- | --- |
| QA-EV-01 | **PASA** | QEV701 y QEV702 registrados en Vigilancia › Ingreso salen «En patio» (naranja) en la tabla, en el drawer (etiqueta junto al título) y en la tarjeta del celular («ESTADO En patio») | `qa-ev-01-tabla-en-patio.jpg`, `qa-ev-01-drawer-en-patio.jpg`, `qa-ev-01-celular-tarjetas-en-patio.jpg` |
| QA-EV-02 | **PASA** | Con el solo pesaje de QEV701, la tabla y el drawer dicen «En báscula» (azul), con «Operación en báscula: Sí». Tras la anulación sin pesaje, el API da `Yard` y la pantalla vuelve a «En patio», con «Operación en báscula: No». La vuelta por ciclo anulado la cubren las pruebas de integración de BE-1 | `qa-ev-02-en-bascula.jpg`, `qa-ev-02-descartado-vuelve-en-patio.jpg` |
| QA-EV-03 | **PASA** | **Recepción directa:** QEV702 pasa a «En bodega». **Depósito recibido después de Báscula:** QAF402 sale «En bodega» en el drawer de Admin, con el manifiesto de Báscula. Caso borde de BE-1: QPP602 tiene depósito sin recepción y sale «En báscula» | `qa-ev-03-04-recepcion-directa-y-montacargas-en-bodega.jpg`, `qa-ev-03-admin-qaf402-deposito-recibido-en-bodega.jpg`, `qa-ev-07-admin-drawer-manifiestos-solo-lectura.jpg` |
| QA-EV-04 | **PASA** | **Montacargas:** QPP605 pasa de «En báscula» a «En bodega» al iniciar el uso. **Salida con cargue:** PUB010 sale «En bodega» (la salida cargada lleva su placa dentro de la estancia) | `qa-ev-03-04-recepcion-directa-y-montacargas-en-bodega.jpg`, `qa-ev-04-admin-pub010-salida-con-cargue-en-bodega.jpg` |
| QA-EV-05 | **PASA** | «Confirmar salida» en Vigilancia › Salida: «QEV702 salió a las 09:38 · estuvo 1 m en planta» y «QAF405 salió a las 09:38 · estuvo 21 d 19 h en planta». En el historial, los dos salen «Salió» (verde), también QAF405, que pasó por Báscula y Bodega | `qa-ev-05-qev702-salio.jpg`, `qa-ev-05-06-qaf405-salio-con-placa-y-dos-etapas.jpg` |
| QA-EV-06 | **PASA** | El filtro «Estado» es de selección múltiple con las cuatro etapas. «En bodega» → 21 filas (19 + QEV702 y QPP605, antes de sus salidas). «En bodega» + «Salió» → 34 (19 + 15). Con la placa «QAF» → 7 (QAF405 «Salió», el resto «En bodega»). Con el rango de ingreso 15/12–16/12 → 6; con la placa «QAF» además → 0, «No hay ingresos con estos filtros.». **Excel** de la vista filtrada (`historial-vigilancia_20261217.xlsx`, leído en memoria): columnas Placa, Motivo, **Estado**, Ingreso, Salida y Corrección, con «En bodega» y «Salió» en las 6 filas del filtro | `qa-ev-06-filtro-en-bodega.jpg`, `qa-ev-06-filtro-dos-etapas.jpg`, `qa-ev-06-fechas-y-dos-etapas.jpg`, `qa-ev-06-placa-etapas-y-fechas-sin-resultados.jpg` |
| QA-EV-07 | **PASA** (tras el arreglo `2f13293`, §4) | La fila tiene solo «Ver detalle» y «Corregir» (en el celular, los dos botones de la tarjeta); el menú del drawer tiene solo «Corregir», con `vigilancia` y con `admin`. El detalle no tiene «Autorizaciones de salida» y «Manifiestos» es de solo lectura (sin «Agregar»). **Regresión de «Corregir»:** sin motivo, «El motivo de la corrección debe tener entre 10 y 500 caracteres.»; sin cambios, «No hay cambios que guardar.»; cambiar el motivo de QEV702, que tiene operación, da el 409 de siempre. **Al corregir el motivo de QPP606, la corrección se guardaba (200) pero el diálogo mostraba «La respuesta del servidor no tiene la forma esperada»**. Con el arreglo: «Ingreso corregido. Motivo», y la fila sale «Corregido» | `qa-ev-07-drawer-solo-corregir.jpg`, `qa-ev-01-celular-tarjetas-en-patio.jpg`, `qa-ev-07-corregir-pide-motivo.jpg`, `qa-ev-07-corregir-antes-error-de-forma.jpg`, `qa-ev-07-corregir-despues-ingreso-corregido.jpg` |

En la consola del navegador, después del arreglo, solo queda el 409 esperado de la corrección bloqueada.

## 4. Defectos corregidos en la rama

| Commit (FE) | Defecto | Arreglo |
| --- | --- | --- |
| `f2ce9d5` | `yarn test` fallaba en `test/unit/warehouse/mocks.spec.ts`: el ingreso simulado de la recepción directa (`test/fixtures/warehouse/data/catalog.ts`) no traía `stage`, que el esquema exige desde FE-1 | El fixture lleva `stage: "Yard"`. Solo pruebas |
| `2f13293` | **Anterior a la rama** (F03, I-03; esquema de `d49a691`): `entryLogCorrectionResultSchema` exigía `entryLog.licensePlate`, que el `EntryLogDto` del API no trae (la placa va en `vehicle.licensePlate`). «Corregir» guardaba, pero el diálogo mostraba el error de forma y no cerraba | El esquema del resultado pide solo `id` y `dateTimeEntry` de `entryLog` (nadie lee la placa de ahí), con una prueba nueva en `test/unit/entries/entry-log-contract.spec.ts` con la forma real |

El backend no cambió en esta fase.

## 5. Observaciones para el usuario

No son defectos: son efectos de las decisiones del plan que conviene que el usuario vea.

1. **Depósito sin recepción = «En báscula»** (caso borde de BE-1, D3): QPP602 tiene «Con depósitos: Sí» y sale «En báscula», porque la entrada de depósito la crea Báscula; pasa a «En bodega» cuando Bodega la recibe.
2. **La salida de mercancía se ata también por placa** (D3, el predicado de Trazabilidad): PUB010 entró con «Descargue mercancia importacion» y sale «En bodega» porque una salida con cargue de la misma placa cae dentro de su estancia.
3. **La etapa es la del último área que registró** (riesgo de §5 del plan): QPP605 sale «En bodega» mientras el montacargas está en curso, aunque el camión también siga en Báscula.

## 6. Documentos

- **`contexto/decisiones.md`:** nueva `DEC-123`.
- **`contexto/estado.md`:** el hito del 2026-12-17, con la rama sin fusionar ni desplegar.
- **El plan:** fila I de §8 y el estado de la cabecera. **`planes/README.md`:** «Ejecutado completo; falta la QA del usuario».

## 7. Lo que le queda por probar al usuario

- **Dónde:** `http://localhost:3021/operations/entries/history` (frontend de la rama, contra el API de la rama en `http://localhost:5301`, sobre `wmsdb`). Si no están corriendo, se levantan con `wms-api-estados` y `wms-frontend-estados` de `.claude/launch.json`, con `Backend/wms-api` y `Frontend/wms` en `ac/estados-historial-vigilancia`.
- **Las cuatro etapas:** QEV701 «En patio» (sirve para recorrer Báscula y ver «En báscula»); QPP605 «En bodega» (montacargas en curso: al finalizarlo en Bodega › Montacargas sigue «En bodega»); QEV702 y QAF405 «Salió»; QPP601 a QPP604 «En báscula».
- **El filtro «Estado»** con una y con dos etapas, con la placa y las fechas, y el Excel.
- **Que el menú y el drawer** tengan solo «Ver detalle» y «Corregir», y «Corregir» sobre un ingreso sin operación (QPP606 o QEV701).
- **Las observaciones de §5.**
- **Datos de prueba que quedan:** el uso de montacargas en curso de QPP605 y la inspección `2026INSP00008` (Borrador) de QEV702. QEV702 quedó con la observación «Solo bod», un error de digitación de esta QA.

## 8. Despliegue

Sin migraciones ni relleno (D10): la etapa se calcula al consultar. La fusión en `develop` y el despliegue van con la aprobación del usuario.
