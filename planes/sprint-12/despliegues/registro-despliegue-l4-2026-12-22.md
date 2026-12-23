# Registro del cierre del lote 4 (`v1.0.0-rc.14`)

> **Fecha:** 22 de diciembre de 2026. **Estado:** compuerta del lote en verde en `s12/l4-cierre`, etiqueta `v1.0.0-rc.14` puesta y la rama de vuelta en `develop`. **En staging desde el 2026-12-23,** dentro de la `v1.0.0-rc.15` (`registro-despliegue-rc15-2026-12-23.md`).
> **Plan:** `planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md` §6.5 y §8 (`DEC-127`, M-221).

## 1. Qué entra

| Parte | Plan cerrado | Fusión en `develop` |
| --- | --- | --- |
| f10 «Auditoría e indicadores», con la lista de expedientes por período y «Volver a la lista» | `planes/sprint-12/f10-auditoria-indicadores/plan-cerrado-s12-f10-auditoria-indicadores-2026-12-22.md` y `…/plan-cerrado-s12-f10-ajuste-listado-auditoria-2026-12-22.md` | BE `9279e953`, FE `7e8cf80b` |
| `DEF-F11-053` a `055`, de Comercio Exterior y Reportes | Sin plan: defectos hallados al preparar los videos | BE `6f96aebe`, FE `c15e5346` |
| Entrega A de los video tutoriales: solo scripts de `tools/`, no cambian la app | `planes/sprint-12/videos-y-manual/plan-cerrado-s12-videos-y-manual-2026-12-22.md` | FE `521a1747` |

- **QA:** el usuario aprobó la de f10 el 2026-12-22.
- **Rama de cierre:** `s12/l4-cierre`, cortada de `develop` en BE `9279e953` y FE `521a1747`, con push. No quedaba ninguna rama del sprint sin fusionar.
- **Etiqueta:** `v1.0.0-rc.14`, anotada, en BE `12269a12` y FE `0d8a4916` (commit del `CHANGELOG.md`), con push.
- **Migración nueva desde `v1.0.0-rc.13`:** `AddAuditorRoleAndAuditDossiers` (f10). Quedan 63.
- **No entran:** `DEF-F11-050` a `052`, `056` y `057`, que siguen en estado «Nuevo».

## 2. Compuerta del lote (§6.5)

Corrida el 2026-12-22 en worktrees de `s12/l4-cierre`, fuera de los checkouts.

| Compuerta | `v1.0.0-rc.12` | `v1.0.0-rc.14` |
| --- | --- | --- |
| `dotnet build Wms.sln` | Sin errores | Sin errores |
| `has-pending-model-changes` | Limpio | Limpio |
| `Wms.Tests` | 4556 | 4971 de 4971 |
| `Wms.IntegrationTests` | 1645 | 1757 de 1757, en seis grupos a la vez |
| `yarn test` | 2423 | 2586 de 2586, en tres partes a la vez |
| `yarn typecheck` | 0 | 0 |
| `yarn lint` | 43 errores, 138 advertencias | 41 errores, 138 advertencias |
| `yarn build` | Código 0 | Código 0 |

**Una corrección:** el lint había subido a 49 errores por importaciones sin usar o fuera de lugar en los scripts de los videos. Se quitaron en la rama de cierre y se repitieron el lint y `yarn test`. Typecheck y build corrieron antes de ese cambio, que solo toca `tools/`. Los scripts de los videos no se volvieron a ejecutar: solo se comprobó su sintaxis.

## 3. `CHANGELOG.md`

`[Unreleased]` pasa a `[1.0.0-rc.14] - 2026-12-22` en los dos repos, con «Sprint 12, lote 4 (DEC-127).». Se agregaron `DEF-F11-053` a `055`, que no tenían líneas.

## 4. Vuelta a `develop` (M-221)

`s12/l4-cierre` volvió a `develop` con `--no-ff` después de etiquetar: BE `df3256c2` y FE `54d99c83`, con push y con el mismo contenido que la etiqueta.

## 5. Despliegue (§8)

**Hecho el 2026-12-23** con la `v1.0.0-rc.15`. Lo que se pidió antes de desplegar:

1. **El usuario** pone `BOOTSTRAP_AUDITOR_USERNAME`, `BOOTSTRAP_AUDITOR_EMAIL` y `BOOTSTRAP_AUDITOR_PASSWORD` en `deploy/staging/.env.staging`, y se sube con `config`. Sin ellas, la API arranca y no crea la cuenta.
2. **El usuario** abre la sesión de Admin para el respaldo manual previo.
3. `migrate` se corre sin operación: crear los índices de `audit_logs` frena los guardados.
4. Backend y frontend se publican juntos.
