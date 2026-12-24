# Registro del despliegue de la `v1.0.0-rc.18`: cantidad del levante al escribir el peso

> **Fecha:** 24 de diciembre de 2026. **Estado:** **`v1.0.0-rc.18` en staging** desde las 11:51 (hora de Colombia).
> **Aprobación:** del usuario, el mismo día: «fusiona en develop el ajuste anterior y despliega».

## 1. Qué trae

- **Frontend:** en Levantes, con un solo producto, la cantidad cambia mientras se escribe el peso, sin salir del campo. Aplica al registrar y al corregir. Si se borra el peso, la cantidad queda vacía. La fórmula y el tope de lo pendiente no cambian (F05, D30).
- **Backend:** sin cambios de código; solo el `CHANGELOG.md` y la etiqueta.
- **Migraciones:** ninguna (siguen 63).
- **Commits:** rama `ac/cantidad-levante-al-digitar` (FE `2fd80848`), fusionada en `develop` con `9257dd03`.
- **Etiqueta:** `v1.0.0-rc.18`, anotada, en BE `2fa6cdb8` y FE `2d0d6c58`.
- **Pruebas previas:** suite del frontend 2599 de 2599, `typecheck` sin errores y lint sin errores en los archivos tocados. La del backend no se corrió: su código es el de la rc.17. Ningún paquete vulnerable, y la 10.0.16 es la última 10.0.x publicada.

## 2. Pasos

1. **Respaldo manual** `b29acfbe-ac4a-4821-8450-b4267245faf0`, correcto (`wms_20261224_115008_b29acfbe.dump`).
2. `backend` → `up`, y `frontend` a la vez (la API no cambia, así que no dependen entre sí) → `smoke` (OK; `GET /version` = `1.0.0-rc.18`, commit `2fa6cdb82b64`).

## 3. Verificación en staging

- El pie dice `v1.0.0-rc.18`, con la sesión de Admin y sin guardar nada.
- Pendientes, facturas y depósitos dan los mismos conteos que antes (2, 2 y 1).
- **No se escribió un peso en staging:** su único depósito no ofrece ningún levante por registrar. El comportamiento se probó en local, con el depósito 2026BA00093, y se comprobó que el archivo publicado es el del build.

## 4. Pendiente

- Levantes de un depósito con varios productos: los saldos de cantidad y peso no se mueven al escribir, y el depósito aparece «sin peso de ingreso». Se analiza con el usuario después de este despliegue.
