# Registro del despliegue de los ajustes posteriores al lote 3 (`v1.0.0-rc.13`)

> **Fecha:** 22 de diciembre de 2026. **Estado:** **`v1.0.0-rc.13` en staging** desde las 13:01 (hora de Colombia), con la etiqueta en los dos repos y la rama de cierre de vuelta en `develop`.
> **Aprobación:** «despliega la rc.13 a staging» (usuario, 2026-12-22).
> **Etiqueta del lote 4:** M-204 reservaba `v1.0.0-rc.13` para f10. Con este despliegue, f10 lleva la etiqueta siguiente.

## 1. Qué entra

| Parte | Decisión | Fusión en `develop` |
| --- | --- | --- |
| «Consolidadas» reúne toda factura de dos o más cobros y todo grupo de contado | `DEC-110`, enmendada el 2026-12-22 | BE `3eea520a`, FE `9ab99335` |
| Seis ajustes del modal «Confirmar la salida» | `DEC-126`, ajustada el 2026-12-22 | FE `fd4ad911` |

- **Rama de cierre:** `s12/rc13-cierre`, cortada de `develop` en BE `3eea520a` y FE `9ab99335`. Solo cambia el `CHANGELOG.md`.
- **Etiqueta:** `v1.0.0-rc.13`, anotada, en BE `ede1f193` y FE `beb49472`, con push. Vuelta a `develop` con `--no-ff`: BE `74165d73` y FE `424306e1`, con el mismo contenido que la etiqueta.
- **Sin migraciones, dependencias ni configuración nuevas** desde `v1.0.0-rc.12`. El backend y el frontend van juntos: el detalle de la factura exige `inConsolidatedTab`.

## 2. Pruebas

| Compuerta | Resultado |
| --- | --- |
| `dotnet build Wms.sln` | Sin errores |
| `Wms.Tests` | 4556 de 4556 |
| `Wms.IntegrationTests` | 1648 de 1649 en la corrida completa; la que falló pasó en cuatro repeticiones |
| `yarn vitest run` | 2433 de 2433, en la tercera corrida |
| `yarn typecheck` | 0 errores |
| `yarn lint` | 43 errores y 138 advertencias, igual que en `v1.0.0-rc.12` |
| `yarn build` | Código 0 |

- **La prueba de integración que falló:** `AnnualReport_PutsManualLinesInOtherServices_WhateverTheirService` busca el número de la factura en un solo renglón del PDF. El número es aleatorio y, cuando sale solo con dígitos, no cabe en la columna y se parte en dos renglones. Se comprobó con el mismo número: el PDF lo trae completo. Es una fragilidad de la prueba; no se corrigió.
- **Las dos primeras corridas del frontend** fallaron en pruebas distintas, casi siempre por el límite de 5 segundos, con el equipo sobrecargado (la carga llegó a 65 en 12 núcleos). La tercera usó `--maxWorkers=3` en cada una de las tres partes, sin nada más en marcha y sin cambiar los límites: pasó completa en 43 segundos.

## 3. Despliegue

1. **Respaldo manual previo:** `40f4fb84` (`Manual`, `Succeeded`, 4,6 MB), a las 13:00.
2. **Pasos, de 13:00 a 13:01:** `backend` (carga la imagen) → `up` (solo se recreó `wms-api`) → `frontend` → `smoke` (OK; `GET /version` = `1.0.0-rc.13`, commit `ede1f193f0f4`). No se corrió `migrate`.
3. **Revisión como Admin, sin guardar nada:**
   - El pie dice «v1.0.0-rc.13». Siguen iguales los 137 pendientes y los 113 depósitos.
   - De las 19 facturas emitidas, cada una sale en una sola pestaña. Solo una cambió: un grupo de contado de seis cobros de báscula pasó de «Báscula» a «Consolidadas» en Archivadas (Báscula, de 8 a 7; Consolidadas, de 2 a 3). Es la factura por la que preguntó el usuario.
   - El registro del API nuevo no tiene errores, salvo el acceso con credenciales falsas que hace `smoke`.
   - **Sin ver en staging:** el modal «Confirmar la salida». Lo cubren las pruebas automáticas y la revisión en local.
