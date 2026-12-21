# Registro del despliegue del lote 2 (`v1.0.0-rc.11`)

> **Fecha:** 21 de diciembre de 2026. **Estado:** compuerta del lote en verde en `s12/l2-cierre`, etiqueta `v1.0.0-rc.11` puesta y la rama de vuelta en `develop`; **despliegue pendiente** del «sí» del usuario.
> **Plan:** `planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md` §6.5 y §8 (`DEC-127`). Es el primer lote que se cierra en su rama `s12/lN-cierre` (M-221): `develop` quedó libre para el L3 desde que se cortó.

## 1. Qué entra

| Frente | Plan cerrado | Fusión en `develop` |
| --- | --- | --- |
| f03 «Bodega» | `planes/sprint-12/f03-bodega/plan-cerrado-s12-f03-bodega-2026-12-21.md` | BE `8c16768b`, FE `aa015fca` |
| f04 «Comercio Exterior» | `planes/sprint-12/f04-comercio-exterior/plan-cerrado-s12-f04-comercio-exterior-2026-12-21.md` | BE `82b70eb5`, FE `3e625799` |
| f05 «Inventario y levantes» | `planes/sprint-12/f05-inventario-levantes/plan-cerrado-s12-f05-inventario-levantes-2026-12-21.md` | BE `60c6a367`, FE `ee08d76d` |
| f06 «Reportes, menú y configuración» | `planes/sprint-12/f06-reportes-menu/plan-cerrado-s12-f06-reportes-menu-2026-12-21.md` | BE `7330baca`, FE `74f5361a` |

- **Rama de cierre:** `s12/l2-cierre`, cortada de `develop` en BE `7330baca` y FE `74f5361a`, con push.
- **Etiqueta:** `v1.0.0-rc.11`, anotada, en BE `bcbbaba6` y FE `cb2f9f4a` (`s12/l2-cierre`, commit del `CHANGELOG.md`), con push.
- **Migraciones nuevas desde `v1.0.0-rc.10`:** `AddDepositResponsibleAndEntryShippingForm` (f04), `AddDepositNationalizedSwitch`, `AddImportReleaseNumbers` y `SystemLocationPatioV` (f05). Quedan 58. `has-pending-model-changes` limpio. `deploy/staging/artifacts/staging.sql` regenerado con `--idempotent` en el worktree de la etiqueta; trae las cuatro del L2 y las tres del L1.
- **Datos de staging:** ninguno se cuenta, corrige ni rellena (§7). Al arrancar, el API recalcula el estado aduanero guardado de los depósitos existentes (f05); lo hace el sistema, no el agente.
- **Con el L1:** staging sigue en `v1.0.0-rc.9`. `v1.0.0-rc.11` contiene `v1.0.0-rc.10`, cuyo despliegue espera el «sí» del usuario.

## 2. Compuerta del lote (§6.5)

Corrida el 2026-12-21 en worktrees de `s12/l2-cierre` fuera de los checkouts, que siguen en `develop`.

| Compuerta | `v1.0.0-rc.10` | Primera corrida | Tras las correcciones |
| --- | --- | --- | --- |
| `dotnet build Wms.sln` | Sin errores | Sin errores | Sin errores |
| `Wms.Tests` | 4228 | 4348 de 4348 | Sin cambio (solo cambió una prueba de integración) |
| `Wms.IntegrationTests` | 1425 | 1553 de 1554 | 1554 de 1554 |
| `yarn test` | 2127 | 2181 de 2274 | 2274 de 2274 |
| `yarn typecheck` | 0 | 0 | 0 |
| `yarn lint` | 43 errores, 144 advertencias | 43 errores, 144 advertencias | Sin cambio; los archivos corregidos, sin problemas |
| `yarn build` | Código 0 | Código 0 | No aplica (solo cambiaron pruebas) |

## 3. Correcciones (en `s12/l2-cierre`)

Ninguna cambia la app: son pruebas de otras áreas que los frentes no corrieron, porque cada fase corre solo las pruebas de lo que tocó (`DEC-127`).

| Repo | Prueba | Causa | Corrección | Commit |
| --- | --- | --- | --- | --- |
| FE | 93 pruebas de cinco archivos de `test/components/billing/` (`invoice-consolidation`, `invoice-issue-consolidate-notice`, `invoice-issue-dialog`, `invoice-issue-merge` y `pending-page`) | Desde la integración de f05 (`21c1d02e`), `useSystemLocation` lee `GET warehouse/system-location` con la fuente real. Estas pruebas simulaban todas sus fuentes salvo esa; la lectura salía al API y la tabla quedaba vacía. Pasan en FE-4 (`23c1d276`) y fallan desde `21c1d02e` | Simulan `location.source`, como las de Bodega | `9a57ffa4` |
| BE | `SingleWeighingManifestNetTests.InspectionSingleWeighing_WithManifest_NetIsTheManifest` | Leía `netWeightKg` y `netWeightSource` del camión en el Diario de ingresos, que f06 quitó (D2, D7, D8) | Comprueba que el camión sale sin esos campos; el neto del manifiesto lo siguen cubriendo el ciclo y el reporte de Báscula de la misma prueba | `ff53044c` |

En staging, Facturación no se ve afectada: `GET warehouse/system-location` lo lee cualquier usuario activo (`ActiveUser`).

## 4. `CHANGELOG.md`

`[Unreleased]` pasa a `[1.0.0-rc.11] - 2026-12-21` en los dos repos, con «Sprint 12, lote 2 (DEC-127).». Se revisó contra los commits desde `v1.0.0-rc.10`: ya recogía los cuatro frentes, incluido el inventario de f05 como quedó tras su QA (fila de grupo por depósito, sin las celdas combinadas que se revirtieron). Las correcciones de pruebas no van al `CHANGELOG.md`.

## 5. Vuelta a `develop` (M-221)

`s12/l2-cierre` volvió a `develop` con `--no-ff` después de etiquetar: BE `410dcf2c` y FE `5ec4a07a`, con push. En el backend, `develop` ya traía el arreglo de las placas aleatorias de las pruebas (`b08ef1b4`, rama `s12/pruebas-placas-unicas`), que no está en la etiqueta; no hubo conflictos. Desde la fusión, `develop` tiene las correcciones de la compuerta para el lote 3.

## 6. Despliegue (§8)

Pendiente del «sí» del usuario para cada acción. Se despliega desde worktrees desacoplados en la etiqueta, dispuestos como `<carpeta>/Backend/wms-api` y `<carpeta>/Frontend/wms`, con enlaces a `.env.deploy` y `.env.staging` del checkout. `deploy-staging.sh version` responde `v1.0.0-rc.11` (backend `bcbbaba6329d`, frontend `cb2f9f4a411d`).

1. Ventana con los operarios y sesión de Admin en el panel del navegador (la abre el usuario).
2. Respaldo manual (`POST administration/backups/run`): *pendiente*.
3. `backend`, `migrate` (las cuatro migraciones del L2, más las tres del L1 si `v1.0.0-rc.10` no se desplegó antes), `up`, `frontend` y `smoke`: *pendientes*.
4. Revisión con el rol afectado, sin guardar datos (§8, L2): Bodega, los dos modales nuevos; CE, el bloque de números de levante y el interruptor; Reportes › Inventario con sus tres exportes; el Diario de ingresos sin pesos; Admin renombra la ubicación del sistema y el nombre nuevo sale en Recepción, CE, Inventario, la ficha y Tarifas, y el agente la deja en `PATIO-V` al terminar: *pendiente*.
5. `contexto/estado.md` §3: *pendiente*.
