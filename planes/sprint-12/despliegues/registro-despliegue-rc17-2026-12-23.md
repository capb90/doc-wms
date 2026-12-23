# Registro del despliegue de la `v1.0.0-rc.17`: paquetes y runtime sin vulnerabilidades conocidas

> **Fecha:** 23 de diciembre de 2026. **Estado:** **`v1.0.0-rc.17` en staging** desde las 15:49 (hora de Colombia).
> **Aprobación:** del usuario, el mismo día: «Desplegar la rc.17».
> **Plan:** `planes/sprint-12/paquetes-vulnerables/plan-cerrado-s12-paquetes-vulnerables-2026-12-23.md`.

## 1. Qué trae

- **Backend:** la imagen pasa de ASP.NET Core 10.0.7 a 10.0.16, y los paquetes con avisos NU1902 y NU1903 quedan al día. Sin cambios en la API.
- **Frontend:** sin cambios de código; solo el `CHANGELOG.md` y la etiqueta.
- **Migraciones:** ninguna (siguen 63).
- **Etiqueta:** `v1.0.0-rc.17`, anotada, en BE `0478723f` y FE `35bd5dde`.
- **Pruebas previas:** las de las fases 1 y 2 del plan, sobre el mismo código. Antes de etiquetar: ningún paquete vulnerable, y la 10.0.16 es la última 10.0.x publicada.

## 2. Pasos

1. **Respaldo manual** `8c3ce1e9-dd52-47c4-bd2c-23631883d45b`, correcto (`wms_20261223_154807_8c3ce1e9.dump`).
2. `backend` → `up` → `frontend` → `smoke` (OK; `GET /version` = `1.0.0-rc.17`, commit `0478723ffa6e`). La API volvió a responder unos 9 segundos después de lanzar `up`.

## 3. Verificación en staging

- El contenedor corre con ASP.NET Core 10.0.16, sin reinicios ni errores propios en el registro.
- La sesión de Admin abierta antes del despliegue siguió sirviendo, y el pie dice `v1.0.0-rc.17`.
- Pendientes, facturas y depósitos dan los mismos conteos que antes (1, 1 y 1). Había un camión a la espera de repesaje, y sigue igual.
- Las notificaciones se conectan de nuevo. Un reporte en PDF baja bien. Swagger y OpenAPI dan 404; sin sesión, `user/me` da 401.
- Mientras se reiniciaba la API, la consola mostró fallos de conexión de las notificaciones, como en la rc.16.
