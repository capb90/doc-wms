# Registro del despliegue de la `v1.0.0-rc.21`: hora de ingreso y «Editar guía»

> **Fecha:** 29 de diciembre de 2026. **Estado:** **`v1.0.0-rc.21` en staging** desde las 12:51 (hora de Colombia).
> **Aprobación:** del usuario, el mismo día: «Despliega la rc.21».

## 1. Qué trae

`DEC-135`, plan `planes/sprint-12/editar-guia-hora-ingreso/plan-cerrado-s12-editar-guia-hora-ingreso-2026-12-29.md`:

- «Fecha y hora de ingreso» en Vigilancia › Ingreso.
- «Editar guía» sin anularla, con la corrección visible en el QR del papel anterior.
- «Anular guía» en las salidas completadas cuyo camión no ha salido por Vigilancia.

- **Etiqueta:** `v1.0.0-rc.21`, anotada, en BE `89f43506` y FE `f5c8c3aa`. Solo suman el CHANGELOG a lo fusionado en `develop` (BE `0c6fd471`, FE `eb6cd58c`).
- **Migraciones:** una, `20261229165914_AddDispatchGuideCorrections`: columna `dispatch_guides.revision` (1 por omisión) y tabla `dispatch_guide_corrections`. Quedan 64. No cambia la configuración.

## 2. Pruebas previas, sobre `develop` ya fusionado

- **Backend:** 5.027 unitarias y 1.787 de integración en verde. Sin cambios de modelo pendientes.
- **Frontend:** 2.748 en verde, `typecheck` sin errores y `build` correcto.
- **Paquetes e imagen:** ninguno vulnerable, y la 10.0.16 es la última 10.0.x publicada.

## 3. Pasos

1. **Respaldo manual** `98f9406b-204a-48d4-973d-bf6e8edcf038`, correcto (12:49).
2. `backend` → `migrate` (64 de 64) → `up` → `frontend` → `smoke` (OK; `GET /version` = `1.0.0-rc.21`, commit `89f43506445d`).

## 4. Verificación en staging

Con la sesión de Admin y sin guardar nada:

- El pie dice `v1.0.0-rc.21`. Pendientes, facturas, depósitos por facturar, salidas y guías dan los mismos conteos que antes (6, 9, 1, 3 y 3).
- Vigilancia › Ingreso muestra «Fecha y hora de ingreso» con la hora actual.
- Las tres guías de staging salen con QR y quedaron en la versión 1. En «Acciones» aparecen «Editar guía» y «Anular guía», y «Editar guía» abre con los datos de la guía.
- Las tres salidas completadas se pueden anular porque sus camiones siguen «en planta» en Vigilancia: ninguno tiene registrada la salida.
- El registro del API no muestra errores al arrancar.
- **Sin probar en staging:** guardar una corrección, anular una completada y leer el QR de un papel impreso, para no cambiar datos de los operarios. Los tres están probados en local.

## 5. Observaciones

- **El bloqueo de «Anular guía» depende de Vigilancia.** Si no registran la salida del camión, el sistema lo cree en planta y deja anular la guía.
- **Ventanas angostas:** con 1.024 px de ancho, la tabla de mercancía de «Editar guía» se desplaza de lado para ver la cantidad. Desde 1.280 px sale completa. La tabla es la misma de «Nueva salida».
- **Videos y manual:** el 4.1 y el 7.10 se regrabaron ese mismo día y el manual se regeneró con sus imágenes. Publicados en la Ayuda ese mismo día, con la aprobación del usuario y sin redesplegar.
