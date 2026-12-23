# Plan cerrado — Paquetes y runtime con vulnerabilidades conocidas (sprint 12)

> **Fecha:** 2026-12-23
> **Estado:** Cerrado: en `develop` (BE `fbd5568a`) y en staging como `v1.0.0-rc.17` el 2026-12-23, con la aprobación del usuario (§6).
> **Origen:** avisos NU1902 y NU1903 al compilar la `v1.0.0-rc.16`, anotados antes como «fuera de alcance».
> **Base:** `develop`, backend `d09d78b1` (`v1.0.0-rc.16`). El frontend no cambia.
> **Rama:** `s12/paquetes-vulnerables`, solo en el backend.
> **Migraciones:** ninguna.
> **Rutas:** relativas a `Backend/wms-api/`.

## 1. Qué pasa hoy

**Lo más importante no sale en los avisos de NuGet.** La API usa el ASP.NET Core de la imagen Docker, no el de los paquetes. La imagen de la rc.16 lleva la **10.0.7** (abril de 2026) y la corregida es la **10.0.16** (8 de diciembre de 2026). El script de despliegue reutiliza la imagen base guardada en el Mac y nunca busca una nueva. Actualizar solo los paquetes quitaría los avisos y dejaría staging con el mismo problema.

La comprobación se hizo en el Mac, sobre la imagen `wms-api:staging` construida hoy. No se consultó el servidor.

### 1.1. Los avisos, y si afectan a esta API

| Paquete | Aviso | Quién lo trae | ¿Afecta? |
| --- | --- | --- | --- |
| `Microsoft.Extensions.Identity.Core` 10.0.4 | [GHSA-fq9x-gv3c-8fxr](https://github.com/advisories/GHSA-fq9x-gv3c-8fxr), alta: un texto preparado gasta mucha CPU al normalizarse | Transitivo, por `Identity.EntityFrameworkCore` | **Sí, sin iniciar sesión.** `auth/login` y `auth/request-password-reset` normalizan el usuario recibido (`FindByNameAsync`), sin largo máximo. El código que corre es el de la imagen |
| `Microsoft.AspNetCore.Mvc.Core` 2.3.0 | [GHSA-c35g-x539-955v](https://github.com/advisories/GHSA-c35g-x539-955v), alta: índices de colección que solo cambian en mayúsculas agotan recursos | Directo en `Wms.Common` | **Sí, con sesión iniciada,** por la imagen: `GET billing/invoices` recibe la lista `Statuses` en la URL. Es el único caso. El paquete 2.3.0 no se publica |
| `Microsoft.AspNetCore.Identity.EntityFrameworkCore` y `Identity.Core` 10.0.4 | [GHSA-47j5-f64q-w7xc](https://github.com/advisories/GHSA-47j5-f64q-w7xc), moderada: llaves de acceso (passkeys) | Directo en `Wms.Infrastructure` | **No.** La API no usa passkeys |
| `Microsoft.OpenApi` 2.3.0 | [GHSA-v5pm-xwqc-g5wc](https://github.com/advisories/GHSA-v5pm-xwqc-g5wc), alta: leer un documento OpenAPI con referencias circulares tumba el proceso | Transitivo, por `Swashbuckle.AspNetCore` y `Microsoft.AspNetCore.OpenApi` | **No.** La API genera el documento, no lee ninguno, y Swagger solo existe en Development |
| `Microsoft.AspNetCore.WebUtilities` 2.3.0 | [GHSA-6527-9fp8-r4x6](https://github.com/advisories/GHSA-6527-9fp8-r4x6), moderada: memoria al recibir archivos | Transitivo, por `Mvc.Core` | **El paquete no:** no se publica. La misma falla existe en la imagen como [GHSA-w5qq-qrpp-rf4c](https://github.com/advisories/GHSA-w5qq-qrpp-rf4c) (§1.3) |
| `Newtonsoft.Json` 9.0.1 | [GHSA-5crp-9r3c-p9vr](https://github.com/advisories/GHSA-5crp-9r3c-p9vr), alta: JSON muy anidado | Transitivo, por `Mvc.Core` → `DependencyModel` 2.1.0 | **No.** El código no lo usa y no se publica |

### 1.2. En qué proyectos salen

D = directo, T = transitivo.

| Paquete | Common | Domain | Infrastructure | Application | Api | Tests | IntegrationTests |
| --- | --- | --- | --- | --- | --- | --- | --- |
| `Mvc.Core` 2.3.0 | D | – | T | T | – | T | T |
| `WebUtilities` 2.3.0 | T | – | T | T | – | T | T |
| `Newtonsoft.Json` 9.0.1 | T | – | – | T | – | – | – |
| `Microsoft.OpenApi` 2.3.0 | T | T | T | T | T | T | T |
| `Identity.EntityFrameworkCore` 10.0.4 | – | – | D | T | T | T | T |
| `Identity.Core` 10.0.4 | – | – | T | T | – | T | T |

### 1.3. Lo que la imagen 10.0.7 arrastra además

GitHub registra decenas de avisos de ASP.NET Core y .NET corregidos entre la 10.0.8 y la 10.0.16. Estos tocan funciones que la API usa; no se probó ningún ataque:

- **Kestrel, críticos:** [GHSA-rv87-ccxw-8ggf](https://github.com/advisories/GHSA-rv87-ccxw-8ggf) (HTTP/1, una conexión cortada puede leerse como otra petición) y [GHSA-fpq8-4vhr-rcxx](https://github.com/advisories/GHSA-fpq8-4vhr-rcxx) (HTTP/2). Caddy está delante; no se evaluó cuánto protege.
- **SignalR, alta:** [GHSA-67wp-ghc2-fw2g](https://github.com/advisories/GHSA-67wp-ghc2-fw2g), en la conexión de las notificaciones.
- **Archivos subidos, altas:** [GHSA-w5qq-qrpp-rf4c](https://github.com/advisories/GHSA-w5qq-qrpp-rf4c) y [GHSA-x33c-w48q-qrgc](https://github.com/advisories/GHSA-x33c-w48q-qrgc), en las importaciones y los comprobantes de pago.

## 2. Decisiones

| # | Decisión | Riesgo |
| --- | --- | --- |
| D1 | **Imagen:** `deploy/staging/Dockerfile.staging` pasa de `aspnet:10.0` a `aspnet:10.0.16`, y `Wms.Api/Dockerfile` a `aspnet:10.0.16` y `sdk:10.0.405`. `scripts/deploy-staging.sh` agrega `--pull` a `docker buildx build` | Bajo. La 10.0.16 es la misma serie y sigue sobre Ubuntu 24.04. La primera construcción descarga la imagen |
| D2 | **`Mvc.Core` 2.3.0 se quita, sin reemplazo.** `Wms.Common` usa la referencia al framework compartido (`FrameworkReference Microsoft.AspNetCore.App`), como ya hace `Wms.Domain`. Solo lo usa `WmsErrorProblemDetails`, por `ProblemDetails`. Con él se van `WebUtilities` y `Newtonsoft.Json` 9.0.1 | Bajo. Comprobado: compila |
| D3 | **Se quitan las referencias que ningún archivo usa:** `Swashbuckle.AspNetCore` de Common, Domain, Infrastructure y Application; `JwtBearer` y `System.IdentityModel.Tokens.Jwt` de Common y Application | Bajo. Comprobado: compila |
| D4 | **Suben a 10.0.16:** `Identity.EntityFrameworkCore`, `EntityFrameworkCore` (con `Design` y `Tools`), `JwtBearer`, `Microsoft.AspNetCore.OpenApi`, `Mvc.Testing`, `Caching.Memory` y `Http.Polly`. Van juntos porque `Identity.EntityFrameworkCore` exige el EF de su versión | Medio: EF Core toca todas las consultas. Lo cubre la suite de integración |
| D5 | **`Swashbuckle.AspNetCore` 10.0.1 → 10.3.1,** solo en `Wms.Api`. Con D4, `Microsoft.OpenApi` queda en la 2.13.0 (corregida desde la 2.7.5). No se pasa a la 11, que cambia a OpenApi 3 | Bajo: solo Development |
| D6 | **`System.IdentityModel.Tokens.Jwt` 8.15.0 → 8.19.2,** en Api e Infrastructure. Lo exige `JwtBearer` 10.0.16; sin esto no restaura | Medio: firma y valida las sesiones. Lo cubren las pruebas de sesión y la revisión de §4 |
| D7 | **`Microsoft.Bcl.Cryptography` 10.0.16, directo en `Wms.Infrastructure`.** D6 trae la 10.0.2, que tiene su propio aviso alto ([GHSA-jhxf-6qff-p2jg](https://github.com/advisories/GHSA-jhxf-6qff-p2jg)), también con la última `Tokens.Jwt` (8.25.0) | Bajo. Se retira cuando `IdentityModel` traiga una corregida |
| D8 | **Prueba nueva de Swagger** en `Wms.IntegrationTests/Smoke`: en Development, la página y `/swagger/v1/swagger.json` responden 200 con el esquema `Bearer` | — |
| D9 | **Para que no se repita:** `docs/procesos/despliegue-staging.md` §3 agrega dos pasos antes de etiquetar: `dotnet list Wms.sln package --vulnerable --include-transitive` y comparar la versión de la imagen con la última 10.0.x. No se convierten los avisos en errores: un aviso nuevo rompería la compilación cualquier día | — |

**No cambian:** `Npgsql.EntityFrameworkCore.PostgreSQL` 10.0.1 y los demás paquetes sin aviso, .NET 11, y las imágenes de Postgres y Caddy.

## 3. Ensayo ya hecho

En una copia del repo fuera del proyecto, con D2 a D7 aplicadas:

| Compuerta | Antes | Con el cambio |
| --- | --- | --- |
| Paquetes vulnerables | Los 7 proyectos | **Ninguno** |
| `dotnet build Wms.sln` | 0 errores, 231 avisos (64 líneas NU1902/NU1903) | 0 errores, 199 avisos, **ninguno NU190x** |
| `Wms.Tests` | 4975 | 4975 de 4975 |
| `Wms.IntegrationTests` | 1764 | 1764 de 1764, en cuatro grupos a la vez |
| `swagger.json` | 359 rutas y 1082 esquemas | Los mismos. Solo cambia que tres campos sin tipo ya no dicen `nullable`; el frontend no usa este archivo |
| `has-pending-model-changes` | No se corrió | Sin cambios de modelo |
| Publicación `linux-x64` | Lleva `Microsoft.OpenApi` 2.3.0 e `Identity.EntityFrameworkCore` 10.0.4 | Lleva las versiones nuevas; ni `Mvc.Core` ni `Newtonsoft.Json` |

**Qué no cubre:** el Mac tiene el runtime 10.0.2, así que el ensayo no corrió sobre el 10.0.16. Tampoco se construyó la imagen nueva (D1). Las dos cosas quedan en §4.

## 4. Fases y pruebas

**Fase 1. Cambio y compuertas,** en `s12/paquetes-vulnerables`:

1. D1 a D8 y la entrada en `CHANGELOG.md`.
2. Restaurar, compilar y listar vulnerables: 0 errores y ningún paquete vulnerable.
3. `Wms.Tests` y `Wms.IntegrationTests` completas, en verde. La de integración, en cuatro grupos a la vez.
4. `dotnet ef migrations has-pending-model-changes` limpio.
5. Construir la imagen en local y comprobar con `--list-runtimes` que lleva la 10.0.16. Correr ese contenedor contra una base desechable.

**Fase 2. Revisión en local,** con el contenedor de la fase 1 para la sesión y con la API en Development para Swagger:

| Caso | Qué se espera |
| --- | --- |
| Entrar con un usuario válido, y con clave equivocada | Entra; 400 con «Credenciales inválidas» |
| Renovar la sesión y salir | La sesión sigue; al salir, el token anterior da 401 |
| Cambiar la contraseña y pedir la recuperación | Funcionan y el correo sale |
| Un token firmado por la rc.16, con la misma clave | Sigue sirviendo: nadie tiene que volver a entrar al desplegar |
| Notificaciones en vivo | La campana se conecta y recibe |
| Subir un archivo (una importación en modo de prueba) y bajar un PDF y un Excel | Funcionan |
| Swagger en Development | Carga «WMS API v1», «Authorize» acepta el token y `GET user/me` responde 200 |
| Swagger en el contenedor (Production) | No existe |

**Fase 3. Fusión.** `--no-ff` en `develop` después de la QA del usuario. Aplica D9 y actualiza el estado del hub.

**Staging:** aparte y solo con aprobación explícita, como `v1.0.0-rc.17` en los dos repos, con respaldo previo y sin migraciones. Antes de `up` se comprueba el runtime de la imagen. **Para volver atrás,** se conserva en el servidor la imagen de la rc.16.

**Criterio de salida:** ningún paquete vulnerable, la imagen en 10.0.16, las suites en verde y los casos de la fase 2 en PASA.

## 5. Visto y fuera de alcance

- `/openapi/v1.json` responde 500 en Development desde antes: no convierte `PatchField`. Swagger, que es lo que se usa, funciona.
- El Mac tiene el SDK 10.0.102. Conviene que el usuario instale el 10.0.405, para que las pruebas corran sobre la misma versión que la imagen.

## 6. Registro de ejecución

**Fase 1, cerrada el 2026-12-23.** BE `adc276c7` en `s12/paquetes-vulnerables`, con push y sin fusionar. D1 a D8 aplicadas.

| Compuerta | Antes | Después |
| --- | --- | --- |
| Paquetes vulnerables | Los 7 proyectos | Ninguno |
| `dotnet build Wms.sln` | 0 errores, 231 avisos | 0 errores, 199 avisos, ninguno NU190x |
| `Wms.Tests` | 4975 | 4975 de 4975 |
| `Wms.IntegrationTests` | 1764 | 1766 de 1766 (dos nuevas de Swagger), en seis grupos a la vez |
| `has-pending-model-changes` | — | Limpio |
| Runtime de la imagen | 10.0.7 | 10.0.16, con `pg_dump` 18.7 |

- **Contenedor de prueba:** la imagen `linux/amd64`, contra una base desechable con todas las migraciones, arranca y responde: versión 200, clave equivocada 400, inicio de sesión correcto, `user/me` 200 con token y 401 sin él, facturas 200, negociación de las notificaciones 200 y Swagger 404.
- **Sin comprobar:** no se construyó la imagen de `Wms.Api/Dockerfile` (`sdk:10.0.405`), que staging no usa. Las suites corrieron sobre el runtime 10.0.2 del Mac.

**Fase 2, cerrada el 2026-12-23.** Sin cambios de código. La imagen de la fase 1 (`linux/amd64`, 10.0.16) corrió contra una base desechable y un correo local: en Production para la sesión y la app, y en Development para Swagger. El frontend fue el de `develop`.

| Caso | Resultado |
| --- | --- |
| Entrar, con clave equivocada y con un usuario que no existe | PASA: 200; 400 «Credenciales inválidas» en los dos |
| Renovar la sesión y salir | PASA: al salir, el token y la renovación anteriores dan 401 |
| Cambiar la contraseña | PASA: la débil da 400 con sus motivos; con la nueva, el token y la clave anteriores dejan de servir |
| Recuperar la contraseña por correo | PASA: el correo llega y su enlace restablece la clave |
| Sesión abierta con la rc.16 | PASA: sigue sirviendo y se renueva en la imagen nueva |
| Enlace de recuperación enviado por la rc.16 | PASA: sirve en la imagen nueva, con las mismas llaves de DataProtection |
| Notificaciones en vivo | PASA: por WebSocket; en la app, la campana pasó de 1 a 2 con su aviso, sin recargar |
| Subir archivos | PASA: vista previa de terceros (Excel) e importación de ciudades en modo de prueba (CSV); sin sesión, 401 |
| Bajar Excel y PDF | PASA: dos plantillas de Excel y dos reportes en PDF, con su logotipo, letra y pie |
| Respaldo con `pg_dump` 18.7 | PASA |
| `GET billing/invoices` con varios `Statuses` | PASA |
| Swagger en Development | PASA: carga «WMS API v1», «Authorize» acepta el token y `GET user/me` responde 200 |
| Swagger en Production | PASA: 404 |

- **Sin comprobar:** la base no tenía operación (depósitos, pesajes ni facturas), así que los reportes salieron vacíos. Esos flujos los cubren las 1766 pruebas de integración de la fase 1.

**Fase 3, cerrada el 2026-12-23.** Con la autorización del usuario («Fusionar en develop»), `s12/paquetes-vulnerables` entró en `develop` con `--no-ff`: BE `fbd5568a`, con push. `develop` no había avanzado, así que el resultado es idéntico al código probado en las fases 1 y 2 y no se repitieron las suites. D9 quedó en `procesos/despliegue-staging.md` §3. Se retiraron el worktree, los contenedores, la base y la imagen de prueba.

- **Despliegue:** en staging como `v1.0.0-rc.17` desde las 15:49 del mismo día, con la aprobación del usuario. Registro: `planes/sprint-12/despliegues/registro-despliegue-rc17-2026-12-23.md`.
