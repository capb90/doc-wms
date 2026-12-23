# Registro del despliegue de la `v1.0.0-rc.15` y de la limpieza de staging

> **Fecha:** 23 de diciembre de 2026. **Estado:** **`v1.0.0-rc.15` en staging** desde las 09:10 (hora de Colombia) y la operación borrada a las 09:13, con los catálogos, los acuerdos y las cuentas intactos.
> **Aprobación:** «Despliega la v1.0.0-rc.15 a staging, tambien quiero que limpiez staging, solo quiero que cargues los catalogos, acuerdos y demas datos necesarios para las pruebas pero no los depositos del legacy» y, con las cifras a la vista, «Sí, borra todo y reinicia la numeración» (usuario, 2026-12-23).

## 1. Qué entra

La `v1.0.0-rc.15` incluye la `v1.0.0-rc.14`, que no se desplegó aparte.

| Parte | Registro |
| --- | --- |
| f10 «Auditoría e indicadores» (lote 4, `DEC-129`) y `DEF-F11-053` a `055` | `registro-despliegue-l4-2026-12-22.md` |
| Ajustes de defectos (`DEC-130`): `DEF-F11-023`, `026`, `050` a `052`, `056` y `057` | `planes/sprint-12/ajustes-defectos-rc15/informe-qa-ajustes-defectos-rc15-2026-12-23.md` |

- **Etiqueta:** `v1.0.0-rc.15`, anotada, en BE `4fab773c` y FE `e1cc8641`. Las pruebas previas a la etiqueta están en el informe de los ajustes.
- **Una migración:** `AddAuditorRoleAndAuditDossiers`. Quedan 63, las mismas del repo, y siete roles.
- **Configuración nueva:** las tres claves del Auditor. Antes de subirla se comprobó que no cambiaba ninguna otra.

## 2. Despliegue

1. **Respaldo previo:** `fb092e61` (`Manual`, `Succeeded`), a las 09:08, todavía con la `v1.0.0-rc.13`.
2. **Pasos:** `backend` → `config` → `migrate` → `up` (solo se recreó `wms-api`) → `frontend` → `smoke` (OK; `GET /version` = `1.0.0-rc.15`, commit `4fab773c32ae`).
3. **Cuenta del Auditor:** en el primer arranque no se creó, porque el correo configurado era el de la cuenta `admin`. El usuario lo cambió, se repitieron `config` y `up`, y la API la creó. Debe cambiar la contraseña en su primer ingreso. ~~Falta que alguien entre con ella.~~ **Hecho,** según confirmó el usuario el 2026-12-23.

## 3. Limpieza

Se borró en el sitio en lugar de recrear la base. Así se conserva lo que los usuarios configuraron después de la carga del 2026-12-08: cuentas, contraseñas, parámetros, umbrales y acuerdos editados.

- **Script:** `limpieza-operacion-staging-2026-12-23.sql`. Corre en una sola transacción, vacía 50 tablas sin `CASCADE` y se cancela si cambia el número de filas de alguna de las 51 que se conservan. Si una migración agrega tablas, hay que clasificarlas antes de volver a usarlo.
- **Ensayo:** en dos copias locales, `wms_ensayo_df` (con la migración) y `wmsdb`. Sobre la primera, ya limpia, se recorrió por la API: ingreso, primer peso, salida retenida sin cobro, cobro, repesaje, recepción, cliente y tipo, confirmación y salida. El depósito salió `2026BA00001`, el tiquete `2026T00001` y el acuerdo abrió su período y su factura. Las copias se borraron.
- **Respaldo justo antes de borrar:** `a1d56096` (`Succeeded`, 4,6 MB, 103 tablas con datos). Es el que se restaura para deshacer la limpieza.

| Se borró | Se conservó |
| --- | --- |
| 141 depósitos (128 del legacy), 142 servicios y 224 movimientos de inventario | 1.615 terceros y 1.150 configuraciones de facturación |
| 154 facturas, 21 pagos y 131 períodos de almacenamiento | 66 acuerdos, 41 modelos de tarifa, precios y mínimos |
| 12 ingresos de camión, 14 pesajes y 3 recepciones | 1.641 productos, 10.404 vehículos y 4.361 conductores |
| 110 levantes, 7 salidas, 4 guías y 3 usos de montacargas | 6 cuentas con sus contraseñas |
| 90 notificaciones y 25.961 registros de la bitácora de auditoría | Parámetros, ubicaciones, umbrales, prefijos y tipos de notificación |

- **Numeración:** los consecutivos de depósitos, tiquetes, salidas y guías se reiniciaron; el de productos no.
- **Cartera:** el único cliente con mora quedó al día, porque su factura ya no existe.
- **Equivalencias con el legacy:** se quitaron las 128 de depósitos; quedan las de maestros.

## 4. Comprobación

- Las tablas de la operación quedaron en 0 y las que se conservan, con las mismas filas.
- Como Admin, sin guardar nada: Trazabilidad y Pendientes abren vacíos, los contadores están en 0 y el pie dice «v1.0.0-rc.15». La API no registró errores después del último arranque.
- **Respaldo del estado limpio:** `e8142a68` (`Succeeded`, 2,3 MB), con la cuenta del Auditor ya creada. Es el punto para volver a empezar las pruebas.
- **Sin probar en staging:** el recorrido completo de un camión y las pantallas de Auditoría e Indicadores con datos.

## 5. Antes de probar

- **Tasa semanal:** la última cargada termina el 2026-12-22 y la consulta automática está apagada. ~~Hay que registrar la de esta semana para los cobros sobre el valor en dólares.~~ **Hecho,** según confirmó el usuario el 2026-12-23.
- **Catálogos con datos de prueba:** quedaron los creados en pantalla desde el 2026-12-08 (2 terceros, 1 acuerdo, 1 producto, 2 tipos de mercancía y 11 placas).
