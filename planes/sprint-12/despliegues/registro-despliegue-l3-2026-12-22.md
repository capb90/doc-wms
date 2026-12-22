# Registro del despliegue del lote 3 (`v1.0.0-rc.12`)

> **Fecha:** 22 de diciembre de 2026. **Estado:** compuerta del lote en verde en `s12/l3-cierre`, etiqueta `v1.0.0-rc.12` puesta, la rama de vuelta en `develop` y **`v1.0.0-rc.12` en staging** desde las 11:00 (hora de Colombia).
> **Plan:** `planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md` §6.5 y §8 (`DEC-127`, M-221).

## 1. Qué entra

| Parte | Plan cerrado | Fusión en `develop` |
| --- | --- | --- |
| f07 «Facturación: cliente, tipo y cobros» | `planes/sprint-12/f07-facturacion-cobros/plan-cerrado-s12-f07-facturacion-cobros-2026-12-21.md` | BE `4aa4e3a3`, FE `ada69b6d`; sigla de país ya guardada, BE `576f3d5a` |
| f08 «La factura» | `planes/sprint-12/f08-detalle-factura/plan-cerrado-s12-f08-detalle-factura-2026-12-21.md` | BE `14f65da1`, FE `50b169c0` |
| f09 «Alertas y acciones visibles» | `planes/sprint-12/f09-alertas-acciones/plan-cerrado-s12-f09-alertas-acciones-2026-12-21.md` | BE `0bea3989`, FE `eb2b2e18` |
| Ajustes de la QA del usuario, primera ronda | Sin plan: pedidos del usuario del 2026-12-22 | FE `01f272ab` |
| Ajustes de la QA del usuario, segunda ronda | Sin plan: pedidos del usuario del 2026-12-22 | BE `24f51fca`, FE `557aef2a` |

- **QA:** la hizo el usuario sobre `develop` el 2026-12-22; sus dos rondas de ajustes van en el lote. Las reglas que cambiaron: PI-08, PI-12, `DEC-080` (AF-33), `DEC-099` y `DEC-126`.
- **Rama de cierre:** `s12/l3-cierre`, cortada de `develop` en BE `24f51fca` y FE `557aef2a`, con push. No quedaba ninguna rama del sprint sin fusionar.
- **Etiqueta:** `v1.0.0-rc.12`, anotada, en BE `8aa86b26` y FE `0f8ffc40` (commit del `CHANGELOG.md`), con push.
- **Migraciones nuevas desde `v1.0.0-rc.11`:** `AddGuideChargePerDeposit` (f07), `AddManualInvoiceLines` (f08) y `AddSentNotificationEmails` (f09). Quedan 62. `has-pending-model-changes` limpio.
- **También entra** el arreglo de las placas aleatorias de las pruebas (`b08ef1b4`), que no estaba en `v1.0.0-rc.11`. No cambia la app.

## 2. Compuerta del lote (§6.5)

Corrida el 2026-12-22 en worktrees de `s12/l3-cierre`, fuera de los checkouts. Todo pasó en la primera corrida y no hubo correcciones.

| Compuerta | `v1.0.0-rc.11` | `v1.0.0-rc.12` |
| --- | --- | --- |
| `dotnet build Wms.sln` | Sin errores | Sin errores |
| `Wms.Tests` | 4348 | 4556 de 4556 |
| `Wms.IntegrationTests` | 1554 | 1645 de 1645, en cuatro grupos a la vez |
| `yarn test` | 2274 | 2423 de 2423, en tres partes a la vez |
| `yarn typecheck` | 0 | 0 |
| `yarn lint` | 43 errores, 144 advertencias | 43 errores, 138 advertencias |
| `yarn build` | Código 0 | Código 0 |

## 3. `CHANGELOG.md`

`[Unreleased]` pasa a `[1.0.0-rc.12] - 2026-12-22` en los dos repos, con «Sprint 12, lote 3 (DEC-127).». Se revisó contra los commits desde `v1.0.0-rc.11`. En el frontend se corrigió lo que los ajustes de la QA superaron: las dos acciones a la vista de f09 y el alcance del botón «Acciones».

## 4. Vuelta a `develop` (M-221)

`s12/l3-cierre` volvió a `develop` con `--no-ff` después de etiquetar: BE `ff716902` y FE `ce7a4a26`, con push y con el mismo contenido que la etiqueta.

## 5. Despliegue (§8)

Con la aprobación del usuario («cierra el lote 3, revisa que todo este en develop y despliega a staging», 2026-12-22), desde worktrees desacoplados en la etiqueta.

1. **Sesión de Admin:** ya estaba abierta en el panel del navegador. Antes del despliegue: `v1.0.0-rc.11`, 137 pendientes, 154 facturas y 113 depósitos.
2. **Riesgo R3 de f08:** el catálogo de servicios de staging, leído con la sesión de Admin, no tenía `OTROS_SERVICIOS`, así que la migración no chocaba.
3. **Respaldo manual previo:** `ac93537b` (`Manual`, `Succeeded`, 4,6 MB), a las 10:58 (hora de Colombia).
4. **Pasos, de 10:58 a 11:00:** `backend` (carga la imagen) → `migrate` (62 migraciones aplicadas, las mismas del repo; 6 roles) → `up` (solo se recreó `wms-api`) → `frontend` → `smoke` (OK; `GET /version` = `1.0.0-rc.12`, commit `8aa86b2626e6`).
5. **Revisión como Admin, sin guardar nada:**
   - El pie dice «v1.0.0-rc.12». Los conteos no cambian: 137 pendientes, 154 facturas y 113 depósitos, leídos otra vez al terminar. El catálogo de servicios ya tiene `OTROS_SERVICIOS`.
   - Pendientes › Almacenamiento muestra «Período actual», su explicación y la franja con el cliente, «Facturar a», el tipo de mercancía y «Cambiar». «Facturar» abre con «Agregar línea»; se dejó sin guardar.
   - Facturas conserva «Pagar» y suma «Acciones». El detalle de la factura abre con el importador y el historial.
   - Administración › Ciudades (editar y eliminar) y CE › Importación (ver y etiqueta) usan botones de solo icono, con su nombre accesible. «Ejecutar salida», en Bodega, va sin color.
   - En el detalle de una importación, «Datos principales» no pide el tipo de mercancía y «Confirmar» está en gris.
   - El registro del API nuevo no tiene errores (sus últimas 80 líneas).
   - **Sin ver en staging:** «Período anterior» y «Depósito cerrado» (no salieron en las filas cargadas), «Confirmar» en verde, el destinatario por depósito al emitir una guía y los correos de avisos. Los cubren las pruebas automáticas.
6. **`contexto/estado.md` §3:** actualizado.
