# Despliegue final, F5: QA, restauración y apertura en staging

> **Fecha:** 8 y 9 de diciembre de 2026 (paso 0 el 8; QA, restauración y apertura el 9, de 09:20 a 11:30, hora de Colombia). **Estado:** hecha, con un pendiente del usuario (QA-DF-07 en pantalla con 4 de las 5 cuentas).
> **Ejecutor:** agente (Opus 5.5), con un «sí» del usuario para los datos `QA-…` y otro para la restauración (`DEC-006`). El agente no escribió contraseñas: el usuario inició la sesión de `operario.bascula` en el panel del navegador.
> **Plan:** `planes/sprint-11/despliegue-final/plan-cerrado-despliegue-final-fase-2-2026-12-03.md` §8 F5, con la enmienda del §1.4 (D20 a D31, `DEC-106`).
> **Código en staging:** BE `develop` `f1b9f98e` (47 migraciones) y FE `develop` `2c007c1`, desplegados el 2026-12-09 a las 09:2x por la tasa semanal automática (`DEC-108`). F5 no desplegó nada.
> **Datos personales:** solo conteos, códigos, números de depósito y montos. Las salidas de las consultas, el log del API y el de la restauración están en `T/despliegue-final/evidencias/staging/f5/`, fuera de git (`DEC-007`).
> **Secretos:** `deploy/staging/.env.deploy` solo se cargó para el SSH, sin imprimirlo; `migrate` lee `.env.staging` por su cuenta. Ningún valor quedó en la evidencia.

## Veredicto

| Caso | Resultado | Evidencia |
| --- | --- | --- |
| QA-DF-01 | **PASA.** Los 23 períodos «Por tonelada o kilo con mínimo» cobran; ninguno en $0 (2024BA00034: $ 12.630,25, igual que en F2) | `f5/qa-df-01-03.txt` |
| QA-DF-02 | **No aplica:** ningún período con umbral de peso (igual que en F2 y F3) | `f5/qa-df-01-03.txt` |
| QA-DF-03 | **PASA.** 104 períodos con porcentaje del valor por $ 44.387.578,84, igual que F3 y F4 | `f5/qa-df-01-03.txt` |
| QA-DF-04 | **PASA.** Flujo completo con datos `QA-…`, de Vigilancia a la factura (§2). Etiqueta, PDF del depósito y guía en `V2` | `f5/qa-df-04-06.txt` |
| QA-DF-05 | **PASA.** El cambio de peso notificó a 1 usuario (el único Admin activo) y el correo llegó; el usuario lo confirmó. Cubre la fase 2 de P0 | `f5/qa-df-05-log.txt` |
| QA-DF-06 | **PASA.** 2023BA00001 sin tipo → «Atun - sardina redonda» desde Pendientes: «Guardado · factura del período recalculada», período en Borrador por $ 272.600; sin tipo 106 → 105 | `f5/qa-df-04-06.txt` |
| Migrado «Por vehículo» | **PASA.** 2024BA00091: línea «Almacenamiento (valor mínimo)» por $ 257.600 y la advertencia en el detalle. No se facturó | captura en pantalla |
| QA-DF-07 | **PASA con `operario.bascula`** (sin cambio de contraseña; menú de Vigilancia y Báscula). Roles de las 5 cuentas comprobados en la base. **Las otras 4, en pantalla, quedan del usuario** | `f5/qa-df-07-roles.txt` |
| Restauración | **PASA.** `e69a583e` + `migrate` (47): conteos de F4.10 con las dos diferencias esperadas; `smoke` OK | `f5/restauracion-*.txt` |

## 1. Paso 0 y punto de vuelta

- **2026-12-08** (`f5/paso0-estado-vs-e69a583e.txt`): desde el respaldo `e69a583e` (19:08) solo cambió una tasa de prueba de $ 3.500 (15/12 al 21/12), de la prueba del modal de `DEC-107`. La tasa de la semana ($ 3.487,30), los prefijos y los umbrales ya estaban en el respaldo. El usuario fijó el punto de vuelta: «e69a583e tal cual».
- **2026-12-09** (`f5/paso0-repetido-20261209.txt`): staging ya tenía la migración 47 (`AddWeeklyRateAutoFetch`), los respaldos `f07ddde9` (mensual) y `e5f968c3` (antes del despliegue de `DEC-108`), `EXCHANGE_RATE_AUTO_FETCH` en `false`, una notificación «Depósitos en ventana de abandono», los mismos 6 usuarios y ninguna operación.
- **Decisión del usuario:** «(a) e69a583e + migrate». Se pierden la tasa de $ 3.500, la notificación y el registro en pantalla de las corridas `357fdaef`, `f07ddde9` y `e5f968c3`; sus archivos siguen en `/opt/wms/backups`.

## 2. QA-DF-04: flujo completo

Con la sesión del Admin; todo marcado `QA-DF-…`.

| Paso | Rol | Resultado |
| --- | --- | --- |
| Ingreso de AAA119 (vehículo migrado), motivo «Descargue mercancia importacion» | Vigilancia | 09:33 |
| Entrada: transportadora y conductor migrados, carta porte `QA-DF-CP-0001`, manifiesto `QA-DF-MAN-0001`, ARROZ en sacos, 500; P. indicador 32.000 kg, P. manifiesto 20.000 kg | Báscula | Cobro $ 26.000 de contado; tiquete `2026T00001`; depósito **2026BA00001** en Borrador y aviso `ImportDepositCreated` |
| Recepción: 500, una ubicación, firma | Bodega | Guardada |
| Repesaje: tara 12.500 kg | Báscula | Ciclo completo; neto 19.500 kg |
| «Editar» del ciclo: P. indicador 32.000 → 32.100 kg con motivo (QA-DF-05) | Báscula | Neto 19.600 kg; aviso en pantalla y correo |
| Datos principales: manifiesto DIAN (prefijo + `90001`), cliente, tipo, importador, agencia, valor 20.000 USD; amparado 500 | Comercio Exterior | «Confirmar» → «Confirmado» |
| Etiqueta y PDF del depósito (`GET …/label` y `…/pdf`) | Comercio Exterior | 200, PDF de 1 página con la fuente Barlow: formato `V2` |
| Levante: número y aceptación (prefijo + `9001`), 20.000 USD, tasa 3.487,30, 500 sacos, 19.600 kg | Comercio Exterior | 100 % nacionalizado |
| Salida de AAA119; ingreso de AAC607 (migrado), motivo «Cargue mercancia importacion» | Vigilancia | 09:42 |
| «Nueva salida» por número de depósito: 500 sacos, AAC607, conductor migrado, destino Quito | Comercio Exterior | Salida `2026SM00001` confirmada, guía `2026S00001` con cobro de $ 12.000; guía de 2 páginas en `V2` (Barlow) |
| Salida: tara 12.500 kg | Báscula | Cobro $ 26.000; tiquete `2026T00002` |
| «Ejecutar salida»: 500, firma de prueba | Bodega | «Salida 2026SM00001 ejecutada · 500 cargado» |
| Repesaje: bruto 32.100 kg | Báscula | Ciclo completo; mercancía 19.600 kg |
| Salida de AAC607 | Vigilancia | Confirmada |
| «Facturar» la guía con N.º SIIGO `QA-DF-FE-0001` | Facturación | «Factura QA-DF-FE-0001 facturada.» ($ 12.000) |

**Estado al terminar** (`f5/qa-df-04-06.txt`): 2026BA00001 «Closed»; su período (09/12 al 24/12) quedó cerrado con la factura en Borrador por $ 272.600: «Almacenamiento (mínimo aplicado)» $ 257.600 y «Papelería / Software / Comunicaciones» $ 15.000. Facturas del día: los dos tiquetes ($ 26.000, pagados), la guía (`QA-DF-FE-0001`, pagada) y el Borrador de almacenamiento.

## 3. Restauración

Log en `f5/restauracion-log.txt`.

| Hora (COT) | Paso | Resultado |
| --- | --- | --- |
| — | SHA-256 de `wms_20261208_190803_e69a583e.dump` en el servidor | `bed83e1c…71bd`, igual al de F4 (`f4/respaldo-listo/sha256.txt`) |
| 11:17:29 | `docker compose stop wms-api` | Detenido; 0 conexiones abiertas a la base |
| 11:17:38 | `sudo cat … \| pg_restore --clean --if-exists --no-owner` | exit 0, sin errores |
| 11:17:51 | Migraciones restauradas | 46 |
| 11:17:52 | `deploy-staging.sh migrate` | «Migraciones aplicadas: 47 (esperado 47)», 6 roles |
| 11:18:01 | `docker compose start wms-api` | «Application started» |
| — | `conteos-referencia.sql` en `BEGIN TRANSACTION READ ONLY … ROLLBACK` | 53 de 55 cifras iguales a `f4/paso10-conteos-referencia.txt` |
| — | `deploy-staging.sh smoke` | Frontend 200, SPA 200, login inválido 400, CORS con el origen de la app |

**Las dos cifras distintas son las esperadas:** `users` 1 → 6 y `weekly_exchange_rates` 0 → 1. El paso 10 de F4 se contó antes de que el usuario creara las 5 cuentas `operario.*` y la tasa de la semana, y el respaldo `e69a583e` (paso 11) ya las tenía.

**Estado final** (`f5/restauracion-estado-final.txt`): 47 migraciones; `EXCHANGE_RATE_AUTO_FETCH` en `false`; el tipo `WeeklyRateAutoRegistered` creado por la migración; una tasa (08/12 al 14/12, $ 3.487,30, origen «Manual»); los 6 usuarios activos y sin cambio de contraseña pendiente; 0 depósitos de 2026, 0 salidas y 0 facturas del día; 106 depósitos sin tipo; 1 notificación (la del respaldo).

## 4. QA-DF-07

- **En la base** (`f5/qa-df-07-roles.txt`): `operario.bascula` tiene Operario báscula y Operario vigilancia; `operario.comext`, Comercio exterior, Operario báscula y Operario bodega; las otras tres, su rol. Ninguna pide cambio de contraseña.
- **En pantalla:** el usuario entró con `operario.bascula` en el panel del navegador. Llegó directo a Vigilancia → Ingreso, sin cambio de contraseña, y el menú tiene solo Notificaciones, Vigilancia y Báscula (con su reporte). **PASA.**
- **Pendiente del usuario:** entrar con `operario.bodega`, `operario.comext`, `operario.facturacion` y `operario.vigilancia` y mirar el menú. La guía (§1) dice qué debe ver cada una.

## 5. Apertura

| Entregable | Archivo |
| --- | --- |
| Guía de pruebas para la fase 2 (cuentas sin contraseñas, avisos, PRF-002 con un camión que registra el propio operario de báscula) | `planes/sprints-anteriores/migracion-staging/resultados/guia-pruebas-operarios.md` |
| Nota para los operarios, con el depósito «Por vehículo» y el mínimo de $ 257.600 | `manuales/nota-operarios-fase-2-2026-12-09.md` |
| Videos y manuales desactualizados (D25) | `archivo/videos/videos-desactualizados-fase-2-2026-12-09.md` |
| Dudas y preguntas para los operarios, por rol y aparte las de Facturación (D27) | `planes/sprints-anteriores/migracion-staging/resultados/preguntas-operarios-fase-2-2026-12-09.md` |

## 6. Hallazgos

1. **QA-DF-07 del §6 del plan esperaba «Pide cambiar la contraseña».** F4 dejó las cuentas sin cambio pendiente, con el visto bueno del usuario («Así están bien»). Se probó lo vigente: no lo pide.
2. **La papelería se suma al mínimo en cada período:** un depósito de importación con mínimo sale en $ 272.600 ($ 257.600 + $ 15.000), también si entra y sale el mismo día. Va a Facturación (FAC-08 y FAC-09).
3. **En la salida, Báscula pide otra vez el país del camión**, aunque se dio en la entrada (BAS-02).
4. **Quito no tiene días de tránsito:** la guía quedó vigente 30 días (CE-04).
5. **Staging queda con una sola tasa** (08/12 al 14/12). La del 15/12 hay que ponerla a mano o encender la consulta automática; ojo con lo que anota `contexto/estado.md` §3 sobre las semanas de martes a lunes.
6. **El Escape cierra el diálogo «Depósitos sin cliente o tipo» entero,** no solo la lista desplegable del tipo. No se perdió nada (no se había guardado), pero puede confundir.

## 7. Estado que queda

- Staging en `e69a583e` + migración 47, con el código de `DEC-108` y sin datos de QA.
- Punto de vuelta: el mismo `e69a583e`, con `migrate` después (guía §11).
- Pendientes del usuario: QA-DF-07 con 4 cuentas; entregar la guía, la nota y las preguntas a los operarios; la tasa del 15/12; PRF-002 con un operario.
