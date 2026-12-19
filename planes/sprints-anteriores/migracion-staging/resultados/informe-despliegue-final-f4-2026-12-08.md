# Despliegue final, F4: despliegue, recreación y carga en staging

> **Fecha:** 8 de diciembre de 2026, de 18:16 a 19:10 (hora de Colombia). **Estado:** hecha. Los conteos son idénticos a F3.
> **Ejecutor:** agente (Opus 5.5), con el «sí» del usuario en cada paso (`DEC-006`). El «sí» del paso 3 autorizó los pasos 4 y 5.
> **Plan:** `planes/sprint-11/despliegue-final/plan-cerrado-despliegue-final-fase-2-2026-12-03.md` §8 F4, con la enmienda del §1.4 (D20 a D31, `DEC-106`).
> **`R`:** 2026-12-08 (D31). Conjunto `T/csv/v5-df-20261207-apertura-f3/`, con corte el 2026-12-07.
> **Código:** BE `develop` `67c572f2` (46 migraciones) y FE `develop` `47f86ad`. Nota del runbook: BE `28ebd54e`.
> **Datos personales:** solo conteos, códigos y montos. Las salidas de los scripts y del API están en `T/despliegue-final/evidencias/staging/`, fuera de git (`DEC-007`):
> - `f4/` (pasos 1 a 11 y los dos respaldos copiados);
> - `20261208-182956/` (la corrida de `cargar-despliegue.sh`).
>
> **Secretos:**
> - No se abrió ningún `.env*` ni archivo de contraseñas. `.env.deploy` se cargó solo para conectarse por SSH, sin imprimirlo.
> - Las variables del servidor se compararon por nombre.
> - `cargar-despliegue.sh` lo corrió el usuario.
> - Las llamadas del agente al API usaron la sesión del Admin del navegador integrado.

## Veredicto

**F4 hecha.**
- Staging corre `develop` sobre una base recreada con 46 migraciones.
- La carga de `cargar-despliegue.sh` terminó en «Listo: estado 0» a las 18:31, antes del límite de las 23:59 (D31).
- `conteos-referencia.sql` sobre staging da **idéntico** a la corrida de referencia de F3 (`20261208-180949-referencia-f3`): 55 de 55 líneas, fechas incluidas.
- Los PDF están en `V2`, y el único destino de respaldo es `local-staging`.
- Las cinco cuentas `operario.*` las creó el usuario en el portal. No hay cuentas `qa.*`. Las diferencias con D14 están en el §6.
- **Respaldo «listo para operarios fase 2»:** corrida **`e69a583e`**, `Succeeded`. Es el punto de vuelta de F5 (D16).

## 1. Pasos y tiempos

| # | Paso | Resultado | Hora |
| --- | --- | --- | --- |
| 1 | Inventario de solo lectura | Ver la lista de abajo | 18:17 |
| 2 | Respaldo «antes del despliegue final» | §2 | 18:20 |
| 3 | Lo que se pierde | §3 | 18:22 |
| 4 | Código | `backend` (imagen de `67c572f2`), `frontend` (`47f86ad`, con `NUXT_PUBLIC_AYUDA_BASE_URL=vacía`, D25) y `config`. Los tres terminaron con código 0. Antes se confirmó: `develop` limpio en los dos repos y al día con `origin`, y `staging.sql` con 46 `INSERT INTO "__EFMigrationsHistory"`, igual al conteo del repo | 18:22 a 18:23 |
| 5 | Recrear la base | Ver la lista de abajo | 18:23:45 a 18:24:09 |
| 6 y 7 | Carga | `cargar-despliegue.sh … --ambiente staging --csv …/v5-df-20261207-apertura-f3`, corrido por el usuario: **«Listo: estado 0»**, con 43,6 s de legacy y unos 2 min en total. §4 | 18:29 a 18:31 |
| 8 | Datos de arranque | `LABEL_FORMAT`, `DEPOSIT_PDF_FORMAT` y `DISPATCH_GUIDE_FORMAT`: de `LEGACY` a **`V2`** (`PATCH administration/system-parameters/{id}`, 200). `GUIDE_CODE_TYPE` sigue en `QR`. Destino `local-staging` (Local, `/opt/wms/backups`) creado (201) y probado (`success: true`). No se creó `s3-externo` (D6). La tasa de la semana, los prefijos y los umbrales no se tocaron (D24) | 18:35 |
| 9 | Cuentas | El usuario las creó en el portal, no con el script. §6 | 19:05 |
| 10 | Verificación de solo lectura | §5 | 18:40 |
| 11 | Respaldo «listo para operarios fase 2» | §2 | 19:08 |

Staging estuvo sin servicio de 18:23:45 a 18:24:09.

**Paso 1, inventario:**
- 3 contenedores arriba (`wms-api:staging`, `caddy:2` y `postgres:18.0`), arrancados a las 17:26 con el servidor;
- volúmenes `wms-staging_pgdata`, `_caddy_data` y `_caddy_config`;
- disco: 69 GB libres de 77;
- base de 58 MB, con **19 migraciones** (la última es `AddLabelPrintEntry`) y 6 roles;
- destinos `local-staging` y `s3-externo`, los dos activos;
- 0 archivos subidos y `/opt/wms/backups` con 300 MB;
- variables del servidor (R6): las que usa `compose.staging.yaml` y las del `.env` coinciden por nombre, sin faltantes ni sobrantes;
- `AYUDA_BASE_URL` estaba definida en `.env.deploy`. El usuario la quitó antes del paso 4.

**Paso 5, recrear la base:**
- `docker compose down` sin `-v`, y `docker volume rm wms-staging_pgdata`;
- `/opt/wms/data/uploads` se apartó a `uploads-antes-despliegue-final-20261208` y se creó una `uploads` vacía, con dueño 1654 y permisos 755, como en octubre;
- `caddy_data`, `caddy_config`, `/opt/wms/data/keys` y `/opt/wms/backups` no se tocaron;
- `dbup`, `migrate` y `up` dieron **46 migraciones** (de `InitialParityLegacy` a `AddInvoiceGroups`) y 6 roles;
- SQL de lectura: un solo usuario, `admin`, con `must_change_password = true`, y 0 depósitos, terceros, períodos y destinos. El log dice «Bootstrap admin 'admin' creado…»;
- después, el usuario entró como Admin, cambió la contraseña y la guardó en un archivo propio.

## 2. Respaldos

| Respaldo | Corrida | Estado | Archivo | Copia en el Mac |
| --- | --- | --- | --- | --- |
| Antes del despliegue final (paso 2) | `f7822513` | `PartiallySucceeded`: `local-staging` en `Succeeded` y `s3-externo` en `Failed` | `/opt/wms/backups/2026/12/wms_20261208_182049_f7822513.dump` (4,07 MB) y `uploads_…_f7822513.tar.gz` (0 bytes: no había archivos) | `T/despliegue-final/evidencias/staging/f4/respaldo-antes/`, con el SHA-256 igual al del servidor. `pg_restore -l` lo lee: datos de 89 tablas |
| Listo para operarios fase 2 (paso 11) | **`e69a583e`** | `Succeeded`, con el único destino, `local-staging` | `/opt/wms/backups/2026/12/wms_20261208_190803_e69a583e.dump` (4,35 MB) y `uploads_…_e69a583e.tar.gz` (vacío) | `T/despliegue-final/evidencias/staging/f4/respaldo-listo/`, con el SHA-256 igual. `pg_restore -l` lo lee: datos de 100 tablas |

`s3-externo` falla con «The AWS Access Key Id you provided does not exist»: el usuario borró el bucket y su clave para no pagarlo (D6, pendiente 13). En la base recreada ya no existe ese destino.

## 3. Lo que se perdió (paso 3)

Todo está en la corrida `f7822513`. Conteos de lectura sobre la base anterior:

| Qué | Antes |
| --- | --- |
| Depósitos | 137: 128 migrados y 9 creados en la v2 |
| Facturas | 16: 2 en Borrador, 1 vencida y 13 pagadas |
| Operación | 11 entradas, 8 ciclos de báscula (9 pesajes), 9 entradas de depósito, 5 recepciones, 3 órdenes de cargue, 3 guías, 2 usos de montacargas, 3 períodos de almacenamiento y 213 movimientos |
| Convenios | 2 |
| Usuarios | 6: `admin` y las 5 `operario.*` |
| `stakeholder_contacts_info` | 0 filas (§4 del plan) |
| Archivos subidos | 0 |

## 4. Carga frente a F3 (pasos 6 y 7)

La salida del script coincide con el §3 del informe de F3 en cada cifra:

- **Legacy:** las 12 entidades con las mismas filas, creados, actualizados y rechazos (147 en total, los conocidos). La simulación es igual al firme. La conciliación da 133 «Ok», 0 «Difference», 0 «NotMigrated» y 0 errores.
- **D21:** sin hallazgos. 47 retenciones; 260 terceros, de ellos 133 simulados en `99000…` y 91 en `99900…`.
- **Terceros:** 260 válidas: 224 creados, 23 que suman roles y 13 sin cambio.
- **Acuerdos:** 659 válidas. Lo aplicado: 103 clientes, 250 importadores, 117 «Facturar a», 47 retenciones, 37 modelos, 85 tarifas, 6 tarifas base, 8 precios base, 26 tipos de mercancía y el IVA de 2 servicios. Además, los 4 modelos de pantalla.
- **Mínimos (D22):** Importación $ 257.600, Exportación $ 168.000 y Depósito por Inspección $ 168.000, con IVA incluido y activos.
- **Cliente y tipo:** 118 depósitos actualizados y 10 sin cambio. La cola «Asignar cliente y tipo» tiene 106 depósitos sin tipo y 0 sin cliente.
- **`open-billing`:** 128 «Opened».
- **Períodos:** 103 por tarifa base, 24 por acuerdo y 1 por mínimo; ninguno en $0. Ciclos: 92 del 2026-12-08 al 2026-12-23 y 36 del 2026-12-08 al 2027-04-07.
- **Montos:** almacenamiento de los primeros períodos **$ 53.914.183,33**. Facturas: 128 en Borrador, con subtotal $ 55.515.023,41, IVA $ 10.547.854,42 y total $ 66.062.877,83.
- **Tarifas de 2026 (D30):** todas coinciden.

## 5. Verificación de solo lectura (paso 10)

- **`deploy-staging.sh smoke`:** frontend 200, fallback de la SPA 200, login inválido 400 y CORS con el origen exacto.
- **`T/despliegue-final/herramienta/conteos-referencia.sql`** contra staging, dentro de `BEGIN TRANSACTION READ ONLY … ROLLBACK`, comparado con `evidencias/local/20261208-180949-referencia-f3/conteos-referencia.txt`: **`diff` vacío**, 55 de 55 líneas, fechas incluidas. Cubre entidades, roles, terceros simulados, acuerdos, retenciones, mínimos, tarifas base, períodos por origen, fórmula y ciclo, y montos.
- **En pantalla,** con la sesión del Admin: Facturación › Pendientes muestra 128 en Almacenamiento y 0 en Báscula, Guía de salida y Montacargas. Las tarjetas muestran «Período en curso» y los montos esperados, y sale el aviso «106 depósitos sin cliente o tipo».

## 6. Cuentas (paso 9)

El usuario decidió crear las cuentas a mano en el portal, en lugar de correr `crear-cuentas-operarios-staging.sh`. Verificación por el API, en solo lectura:

| Usuario | Activa | Roles | Pide cambio de contraseña |
| --- | --- | --- | --- |
| `operario.vigilancia` | Sí | Operario vigilancia | No |
| `operario.bascula` | Sí | Operario vigilancia y Operario báscula | No |
| `operario.bodega` | Sí | Operario bodega | No |
| `operario.comext` | Sí | Operario báscula, Operario bodega y Comercio exterior | No |
| `operario.facturacion` | Sí | Facturación | No |

- Además está `admin`, con la contraseña que maneja el usuario. **No hay ninguna cuenta `qa.*`.**
- Los correos son alias de la cuenta del equipo, con el rol después del `+`.
- El archivo `T/credenciales-operarios-staging.local.md` de octubre ya no corresponde a staging: las cuentas nuevas no salieron del script.

## 7. Hallazgos

1. **Las cuentas `operario.*` no piden cambio de contraseña** (`must_change_password = false` en las cinco). D14 y QA-DF-07 esperan el cambio al entrar. El alta desde el API lo pone en `true` (`CreateUserWithRolesHandler.cs:30`), así que el flag cambió después: o el usuario fijó las contraseñas o ya entró con cada cuenta. **El usuario lo confirmó el 2026-12-08: «Así están bien».** QA-DF-07 se ajusta en F5: ya no espera que la cuenta pida cambio de contraseña.
2. **Dos cuentas tienen varios roles:** `operario.bascula` también es vigilancia, y `operario.comext` también es báscula y bodega. D14 pide una cuenta por rol. Se anota para QA-DF-07 («ve solo su menú») y para la guía de los operarios.
3. **No hubo respaldos del 2026-12-03 al 2026-12-07.** El servidor arrancó el 2026-12-08 a las 17:26, y el respaldo diario de las 17:28 (`ceae1d1d`) fue el primero desde el `91617e3e` del 2026-12-02. Todo indica que la instancia estuvo apagada.
4. **`s3-externo` fallaba desde que se borró el bucket.** Por eso el respaldo del paso 2 quedó `PartiallySucceeded` y envió el correo de fallo. En la base recreada no existe ese destino, así que los respaldos vuelven a salir `Succeeded`.
5. **El `uploads_….tar.gz` de una carpeta vacía pesa 0 bytes**, no es un tar vacío válido. No afecta la restauración de la base. Restaurar archivos de una corrida así no tiene nada que extraer.
6. **`GET administration/system-parameters` pagina por omisión.** La primera lectura no trajo `LABEL_FORMAT`; con la lista completa sí apareció y se cambió. Solo afecta a las llamadas manuales.

## 8. Estado que queda

- **Staging:**
  - BE `67c572f2` (46 migraciones) y FE `47f86ad`, con la ayuda vacía;
  - el legacy v5 con corte el 2026-12-07, los terceros y acuerdos simulados, los mínimos y las tarifas de 2026;
  - 128 períodos abiertos desde el 2026-12-08 y 128 facturas en Borrador;
  - los PDF en `V2`;
  - `admin` y las 5 `operario.*`;
  - respaldos diarios en `local-staging`.
- **Punto de vuelta para F5:** corrida `e69a583e`.
- **Pendiente del usuario, en pantalla (D24):**
  - la tasa de la semana;
  - los prefijos y umbrales de Bodega;
  - las contraseñas de las cuentas (el hallazgo 1 quedó confirmado como está).
- **Runbook:** nota del despliegue final y de la versión del conjunto en `Backend/wms-api/deploy/staging/README.md` (BE `28ebd54e`).
- **Para repetir la carga otro día** (D19 y `T/despliegue-final/README.md`): regenerar `11_depositos.csv` con el corte en `R − 1`, recrear la base (F4.5) y correr `cargar-despliegue.sh` con `--csv` ese mismo día.
