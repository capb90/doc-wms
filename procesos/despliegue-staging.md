# Despliegue a staging

> **Para qué sirve:** resumen de cómo se despliega y opera staging. El procedimiento completo es el runbook `Backend/wms-api/deploy/staging/README.md`, que manda sobre este resumen.
> **Regla:** todo despliegue, migración o restauración en staging necesita la aprobación explícita del usuario. Staging tiene datos migrados del legacy y lo usan operarios.

## 1. El ambiente

- Una instancia de **AWS Lightsail** con Docker Compose: Postgres, API .NET y Caddy. Caddy sirve el frontend estático y el API con HTTPS de sslip.io.
- Frontend `https://app.100-60-89-139.sslip.io` · API `https://api.100-60-89-139.sslip.io/api/v1`.
- Los videos del centro de ayuda se servían desde un bucket de Lightsail Object Storage (`Backend/wms-api/deploy/ayuda/README.md`). **Se retira (`DEC-044`, 2026-12-02):** con `NUXT_PUBLIC_AYUDA_BASE_URL` vacía, `/ayuda` avisa que aún no hay videos publicados. Se publican de nuevo cuando se regraben con la fase 2.
- Conexión y secretos: `deploy/staging/.env.deploy` y `.env.staging`, fuera de git. No muestres su contenido ni lo copies.

## 2. Comandos (`Backend/wms-api/scripts/deploy-staging.sh`)

| Subcomando | Qué hace |
| --- | --- |
| `backend` | `dotnet publish -r linux-x64` nativo en el Mac + imagen delgada (`Dockerfile.staging`) y carga en el servidor. No uses el Dockerfile multistage bajo QEMU |
| `frontend` | `yarn generate` contra el API de staging y `rsync` a `/opt/wms/site` |
| `config` | Sube `compose.staging.yaml`, `Caddyfile` y `.env` |
| `migrate` | Aplica `deploy/staging/artifacts/staging.sql`, generado con `dotnet ef migrations script --idempotent`, y verifica `__EFMigrationsHistory` |
| `version` | Muestra la versión que se desplegaría, tomada de las etiquetas anotadas de `HEAD` de los dos repos, sin desplegar |
| `up`, `logs`, `smoke` | Levantar, ver logs, pruebas de humo; `smoke` consulta también `GET /api/v1/version` |
| `bootstrap`, `dbup`, `all` | Primer aprovisionamiento |

Redespliegue típico tras un cambio de código: `backend` y reinicio de `wms-api`, y `frontend`. Si hay migraciones nuevas, primero `migrate`. Si cambia el `Caddyfile`: `config` y después `caddy`, que reinicia Caddy (es un archivo montado; `up` no lo recarga) y corta unos segundos el frontend y el API. El sitio del frontend manda `Cache-Control: no-cache` en el HTML para que el navegador tome el `index.html` del último despliegue (2026-12-16).

**Versión (`DEC-109`, D30 y D31):** `backend`, `frontend` y `all` solo despliegan si `HEAD` de cada repo tiene una etiqueta **anotada** `vX.Y.Z` y las dos coinciden; la versión va al publish del API y al build del FE. Antes de desplegar: fusionar en `develop`, pasar `[Unreleased]` del `CHANGELOG.md` de cada repo a la versión, etiquetar los dos repos (`git tag -a v1.0.0-rc.1 -m "v1.0.0-rc.1"`, y `git push origin v1.0.0-rc.1`) y revisar con `version`. Después, `smoke` y el pie de la aplicación deben decir la misma versión.

## 3. Antes de desplegar

1. Confirma con el usuario los commits a desplegar y la ventana (hay operarios probando).
2. Haz un respaldo manual (`POST administration/backups/run`) y anota su nombre.
3. Revisa si el cambio trae migraciones. Staging se actualiza en sitio; recrear `pgdata` exige un «sí» explícito del usuario.
4. **Versión en staging:** `v1.0.0-rc.18`, desplegada el 2026-12-24 (`contexto/estado.md` §3). El próximo despliegue lleva la etiqueta siguiente, `v1.0.0-rc.19`: antes de etiquetar, pasa `[Unreleased]` del `CHANGELOG.md` de cada repo a esa versión y revísalo contra lo que de verdad llega, no solo contra el primer plan de la rama. Si solo cambia el frontend, el backend se publica igual con un CHANGELOG «sin cambios» y la misma etiqueta: `smoke` compara `GET /version` con la etiqueta del backend.
5. **Paquetes:** antes de etiquetar, corre `dotnet list Wms.sln package --vulnerable --include-transitive` en `Backend/wms-api`. Ningún proyecto debe tener paquetes vulnerables. Si aparece uno, avisa al usuario antes de seguir.
6. **Imagen:** la API usa el ASP.NET Core de la imagen, no el de los paquetes. Compara la versión de `deploy/staging/Dockerfile.staging` y de `Wms.Api/Dockerfile` con la última 10.0.x publicada por Microsoft. Si hay una más nueva con correcciones de seguridad, propón al usuario subirla.

## 4. Después de desplegar

- `smoke` y una revisión rápida con el rol afectado.
- Registra en el informe o plan correspondiente: fecha, commits BE/FE desplegados, migraciones aplicadas y respaldo previo. Actualiza `contexto/estado.md` §3.

## 5. Respaldos

- La API respalda la base y los archivos subidos a diario a las 02:00 (Colombia) en los destinos activos (`/api/v1/administration/backup-destinations`, solo Admin). Retiene 30 diarios y 12 mensuales; los manuales no se borran.
- En staging el destino es Local, en `/opt/wms/backups`. Nombre del archivo: `wms_{aaaammdd_hhmmss}_{id8}.dump`.
- **Destino externo — retirado de staging (`DEC-044`, 2026-12-02):** primero se desactiva el destino `s3-externo` en la aplicación y después se borra el bucket; staging queda solo con el destino Local. Producción sí lo necesita (BR-08-001), con su propio bucket, siguiendo esta misma receta. Historial: (BR-08-001, plan de brechas P1 fase 10; aplicado en staging el 2026-10-27, fase 13): además del Local, un destino S3 llamado `s3-externo` en un bucket **privado** de Lightsail Object Storage en otra región. El usuario crea el bucket y la clave de acceso, y guarda `BACKUP_S3_ACCESS_KEY_ID` y `BACKUP_S3_SECRET_ACCESS_KEY` solo en `deploy/staging/.env.staging`; `compose.staging.yaml` las pasa como `Backups__S3Credentials__s3-externo__*`. Con aprobación: `scripts/deploy-staging.sh config`, recrear `wms-api`, crear el destino (Postman «3b. Crear destino S3»), probarlo y correr un respaldo con dos destinos `Succeeded`. Pasos completos en `Backend/wms-api/deploy/staging/README.md`.
- **Correo de fallo:** un respaldo `Failed` o `PartiallySucceeded` envía «[WMS] Falló el respaldo del dd/MM/aaaa» a los Admin activos y a `Notifications:AdminEmails`, sin repetir, aunque la base esté caída o `Notifications:Enabled` esté apagado. Antes de provocar un fallo para probarlo, verifica que esos correos sean de cuentas reales.
- **Avisos por correo** (cambio de pesos, validación de depósito, cargue, recepción sin báscula, job de facturación): van al correo de cada usuario activo del rol destino, el que tiene configurado en la aplicación (`DEC-070`). `NOTIFICATIONS_ADMIN_EMAILS` es solo respaldo, para cuando ninguno de esos usuarios tiene correo; no hace falta cambiarlo.
- La restauración se describe en el runbook. Restaurar borra lo que los operarios hicieron después: solo con aprobación del usuario.

## 6. Clave del QR de la guía de salida

- **Qué es (plan de brechas P1, fase 11, D38 y D42; aplicado en staging el 2026-10-27, fase 13):** la guía de salida imprime un QR con un enlace de verificación firmado, o el código de barras, según el parámetro `GUIDE_CODE_TYPE` (`QR` o `BARCODE`, en Administración → Parámetros; empieza en `QR`). El token se firma con `DispatchGuides__VerificationKey`, que `compose.staging.yaml` lee de `GUIDE_VERIFICATION_KEY`.
- **La clave la genera y la guarda el usuario** (`openssl rand -base64 32`), una por ambiente, solo en `deploy/staging/.env.staging` y con los secretos del ambiente. El agente no la genera ni la escribe.
- **No se rota salvo compromiso:** rotarla (o perderla) invalida los QR ya impresos.
- **`Frontend__BaseUrl` debe ser la URL pública real** del frontend: es la que queda impresa en el QR.
- Sin clave en modo QR, la guía sale con código de barras y se avisa a los Admin; nunca se bloquea la impresión.
- La página pública es `/verificar/guia/{token}` y el endpoint `GET api/v1/public/dispatch-guides/verify/{token}` (sin sesión, 30 consultas por minuto y por IP). **Producción:** la misma variable, con su propia clave. Pasos en `Backend/wms-api/deploy/staging/README.md`.
- **Proxies conocidos:** el API acepta `X-Forwarded-For` y `X-Forwarded-Proto` solo de Caddy, por su IP fija `10.201.0.10` en la red `wms` del compose (`ForwardedHeaders__KnownProxies__0`). Reemplaza a `ASPNETCORE_FORWARDEDHEADERS_ENABLED`, que se retiró. El primer `up -d` con la red nueva recrea los contenedores sin tocar los volúmenes (detalle en «Notas técnicas» del runbook).

## 7. Cuidado

- El agente no escribe contraseñas en el navegador: el usuario inicia sesión y el agente usa esa sesión.
- No edites datos migrados del legacy para probar. Usa los datos de práctica (`PRAC-`) o crea datos marcados `QA-…`.
- Los uploads viven en `/opt/wms/data/uploads`, no en `/opt/wms/uploads`.
- Para saber si una variable llegó al contenedor sin ver su valor, no uses `docker exec … sh -c 'printenv …'`: el `sh` descarta las variables con guion en el nombre (`Backups__S3Credentials__s3-externo__…`) y las muestra vacías. Usa `docker exec wms-staging-wms-api-1 printenv <variable> | wc -c`, o la longitud que da `docker compose config` (fase 13, 2026-10-27).
