# Registro del despliegue de la `v1.0.0-rc.16`: centro de ayuda

> **Fecha:** 23 de diciembre de 2026. **Estado:** **`v1.0.0-rc.16` en staging** desde las 13:19 (hora de Colombia), con `/ayuda` conectada al bucket.
> **Aprobación:** del usuario, el mismo día: «Sí, súbelos» (archivos al bucket) y «Sí, despliega» (versión y despliegue).
> **Plan:** `planes/sprint-12/videos-y-manual/plan-cerrado-s12-videos-y-manual-2026-12-22.md`, fase V9.

## 1. Qué trae

- **Frontend:** la página `/ayuda` con los 73 videos, el enlace «Manual de uso (PDF)» y los textos al día (D22).
- **Backend:** el código es idéntico al de la `v1.0.0-rc.15`; solo cambian el `CHANGELOG.md` y la guía del bucket. Sin migraciones.
- **Etiqueta:** `v1.0.0-rc.16`, anotada, en BE `d09d78b1` y FE `636edcd0`.
- **Pruebas previas:** frontend 2598 de 2598 y tipos sin errores; backend unitarias 4975 de 4975. Las de integración no se repitieron, porque el código no cambió.

## 2. Bucket

`wms-ayuda-videos`, en `us-east-2`, creado por el usuario. 148 archivos (395 MB): 73 videos, 73 subtítulos, el manual **sin el capítulo 13** y `catalogo.json`. Los 148 responden sin clave con su tipo, tamaño y huella; listar o escribir sin clave da 403.

## 3. Pasos

1. **Respaldo manual** `b989f9a0-bd99-43fb-8ebf-d7fa6e9477ee`, correcto.
2. `AYUDA_BASE_URL` agregada a `deploy/staging/.env.deploy` (fuera de git).
3. `backend` → `up` → `frontend` → `smoke` (OK; `GET /version` = `1.0.0-rc.16`, commit `d09d78b1593b`).

## 4. Verificación en staging

- `/ayuda` carga el catálogo, sin videos «Próximamente», y el manual responde como PDF de 9,3 MB.
- El video 5.3 se reproduce y se adelanta.
- A 375 px de ancho no hay desborde.
- Los contadores de Pendientes siguen en 0, como antes del despliegue.
- Mientras se reiniciaba la API, la consola mostró fallos de conexión de las notificaciones.
