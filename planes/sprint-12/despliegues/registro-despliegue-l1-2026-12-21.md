# Registro del despliegue del lote 1 (`v1.0.0-rc.10`)

> **Fecha:** 21 de diciembre de 2026. **Estado:** compuerta del lote en verde y etiqueta `v1.0.0-rc.10` puesta. `v1.0.0-rc.10` no se desplegó sola: llegó a staging dentro de `v1.0.0-rc.11` el mismo día, con sus tres migraciones (registro del L2, §6).
> **Plan:** `planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md` §6.5 y §8 (`DEC-127`). El L1 se cierra en `develop`; desde el L2, cada lote se cierra en su rama `s12/lN-cierre` (M-221).

## 1. Qué entra

| Frente | Plan cerrado | En `develop` |
| --- | --- | --- |
| f01 «Anulaciones y cobros dobles» | `planes/sprint-12/f01-anulaciones/plan-cerrado-s12-f01-anulaciones-2026-12-20.md` | BE `436a409e`, FE `07ab72bb`; correcciones de su QA BE `a5199d02`, FE `6d612ff1` |
| f02 «Báscula» | `planes/sprint-12/f02-bascula/plan-cerrado-s12-f02-bascula-2026-12-20.md` | BE `d1aa6413`, FE `1c9ef2b5` |

- **Etiqueta:** `v1.0.0-rc.10`, anotada, en BE `a7222c08` y FE `1e1b2aae` (`develop`, commit del `CHANGELOG.md`), con push.
- **Migraciones nuevas desde `v1.0.0-rc.9`** (las tres de f01): `InvoiceOneStepCancellation`, `AddInvoiceAlertsAndDiscard` y `AddReceptionVoid`. Quedan 55. `has-pending-model-changes` limpio. `deploy/staging/artifacts/staging.sql` regenerado con `--idempotent`.
- **Datos de staging:** ninguno se cuenta, corrige ni rellena (§7).

## 2. Compuerta del lote (§6.5)

Corrida el 2026-12-21 en worktrees de `develop` fuera de los checkouts, que siguen en `s12/f03-bodega`.

| Compuerta | `v1.0.0-rc.9` | Primera corrida | Tras las correcciones |
| --- | --- | --- | --- |
| `dotnet build Wms.sln` | — | Sin errores | Sin errores |
| `Wms.Tests` | 4112 | 4228 de 4228 | 4228 de 4228 |
| `Wms.IntegrationTests` | 1385 | 1421 de 1425 | 1425 de 1425 |
| `yarn test` | 2059 | 2125 de 2127 | 2127 de 2127 |
| `yarn typecheck` | 0 | 0 | 0 |
| `yarn lint` | 43 errores, 144 advertencias | 43 errores, 144 advertencias | Sin cambio |
| `yarn build` | — | Código 0 | No aplica (solo cambió una prueba) |

La cifra de lint de `v1.0.0-rc.9` se midió con el mismo método, sobre un worktree de la etiqueta. Los 394 errores de los registros anteriores se midieron en el checkout principal, donde `yarn lint` (`eslint .`) también revisa las copias de `.claude/worktrees`, que la configuración no excluye; no se comparan con estas cifras.

## 3. Correcciones (`s12/l1-correcciones`)

Ninguna cambia un comportamiento: son pruebas que quedaron viejas.

| Repo | Prueba | Causa | Corrección | Commit |
| --- | --- | --- | --- | --- |
| FE | `billing/mocks.spec.ts`, dos de «anular un pago (FE-B4)» | La factura simulada M7 vence el 2026-12-19; desde el 20 el estado recalculado es «Overdue» | Reloj fijo en el 2026-12-01, como el simulado de las listas de Facturas | `a6a0a52e`, fusión `84c98823` |
| BE | `InvoicePaymentsTests.M7_PartialPayment_ThenFullPayment_UseTheNetBalance` | La factura M1 vence el 2026-12-19 | Se emite el día de la prueba | `066dad59`, fusión `d570f019` |
| BE | `EffectiveNetWeightTests`, tres pruebas | El total del reporte diario ya no suma las filas anuladas (corrección de la QA de f01, `a537f601`); la ayuda de la prueba sí, y otras pruebas de la colección dejan una el mismo día | La ayuda salta las filas con `isVoided` | `066dad59`, fusión `d570f019` |

## 4. `CHANGELOG.md`

`[Unreleased]` pasa a `[1.0.0-rc.10] - 2026-12-21` en los dos repos. Se sumaron las correcciones de la QA de f01 que faltaban: en el backend, el reporte diario con la fila anulada marcada y sin sus pesos en los totales, y el aviso «Revise la factura…» con «$»; en el frontend, la fila anulada del reporte de Báscula y la factura anulada sin saldo ni vencimiento.

## 5. Despliegue (§8)

No se desplegó por separado: el usuario dijo «Todavía no» a `v1.0.0-rc.10` y después «Si despliega» a `v1.0.0-rc.11`, que la contiene. El despliegue, el respaldo y la revisión están en `planes/sprint-12/despliegues/registro-despliegue-l2-2026-12-21.md` §6. Lo que sigue era el plan de este lote. Se despliega desde worktrees en la etiqueta, dispuestos como `<carpeta>/Backend/wms-api` y `<carpeta>/Frontend/wms`, con enlaces a `.env.deploy` y `.env.staging` del checkout. `deploy-staging.sh version` responde `v1.0.0-rc.10` (backend `a7222c08ae1f`, frontend `1e1b2aaece82`).

1. Ventana con los operarios y sesión de Admin en el panel del navegador (la abre el usuario).
2. Respaldo manual (`POST administration/backups/run`): *pendiente*.
3. `backend` (carga la imagen), `migrate` (las tres migraciones de f01), `up`, `frontend` y `smoke`: *pendientes*.
4. Revisión con el rol afectado, sin guardar datos (§8, L1): Báscula anula una entrada y ve las facturas que se anulan y las que quedan para revisión; la fila anulada no tiene ⋮. Facturación ve el detalle de Pendientes con la alerta: *pendiente*.
5. `contexto/estado.md` §3: *pendiente*.
