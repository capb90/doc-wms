# Ensayo local del despliegue final: ambiente de capacitación

> **Fecha:** 3 de diciembre de 2026. **Estado:** hecho; el ambiente queda corriendo en local para la capacitación.
> **Pedido del usuario:** «Sube a develop, ya hice el QA… y quiero que dejes el local como va a quedar el staging para hacer la capacitación». Respuestas del mismo día:
> - una base nueva, sin tocar `wmsdb`;
> - las tarifas base y de los clientes con NIT, y también los terceros sin NIT, con NIT inventados;
> - el corte en el 2026-12-02.
>
> **Código:** `develop` con la fase 2 completa. Es BE `68e5d9b0` y FE `51eaf89`, fusiones de `fase-2` del 2026-12-03, iguales a `fase-2`.
> **Relación con el despliegue final (M25):** repite en local los pasos 2 a 4 de §7.3 del plan maestro, sobre una base recién recreada. Sus conteos sirven para comparar el paso 3 en staging. El plan cerrado del despliegue final sigue por escribir.
> **Datos personales:** solo cifras. Los archivos, scripts y evidencias están en `db_legacy/trabajo/capacitacion/`, fuera de git (`DEC-007`).

## 1. Cómo quedó

| Pieza | Valor |
| --- | --- |
| Base | `wms_capacitacion`, en el contenedor local (puerto 5433), con las 50 migraciones |
| API | `wms-api-capacitacion` de `.claude/launch.json`, en 5296. Arranca con un script del scratchpad de la sesión; la copia está en `capacitacion/herramienta/` |
| Frontend | `wms-frontend-capacitacion`, en http://localhost:3016 |
| Cuentas | `admin` y las cinco `operario.*` por rol. Piden cambiar la contraseña al entrar. Las contraseñas están solo en `capacitacion/credenciales-capacitacion.local.md` (0600) |
| Punto de vuelta | `capacitacion/respaldo/wms_capacitacion-listo-2026-12-03.dump` (`pg_dump -Fc`) |
| Repetir desde cero | `herramienta/preparar-capacitacion.sh` sobre la base recreada con `dotnet ef`. Hace todos los pasos del §2 |

## 2. Pasos y cifras

1. **Legacy, conjunto v4, con el corte movido al 2026-12-02** (`aplicar_d2.py`).
   - La carga usó `cargar-legacy.sh` del reinicio de staging.
   - Los conteos y los rechazos son **idénticos a la carga del reinicio de staging** (`informe-staging-limpio-fase-1.md`): 128 depósitos vivos, 133 productos de depósito, 107 levantes, 10.393 vehículos y 4.361 conductores.
   - La conciliación dio 133 «Ok».
2. **Terceros** (plantilla de T-1 bis):
   - Los 236 sin número llevan uno inventado en los rangos `99000…` (NIT) y `99900…` (CC), salvo 12 que toman el NIT del tercero del legacy que el borrador señala.
   - Resultado: 260 filas válidas, 224 terceros nuevos y 23 que suman roles.
3. **Modelos de pantalla:** los 4 de las fórmulas poco usadas (`modelos-en-pantalla.json` de T-1 ter), creados con el API.
4. **Plantilla de acuerdos** (T-1 ter, con `completar-nit.sh`):
   - Las 47 retenciones no traían porcentaje. Se pusieron valores de prueba: retención en la fuente 4 %, ReteICA 0,7 % y ReteIVA 15 %.
   - Resultado: 659 filas válidas y 0 errores.
   - Quedó cargado: 103 clientes, 250 importadores, 117 «Facturar a», 37 modelos, 85 tarifas, 6 tarifas base, 8 precios base, 26 tipos de mercancía y el IVA de 2 servicios.
5. **Cliente y tipo de los depósitos:** se usó la propuesta de T-1 bis por «Asignar cliente y tipo». Donde la propuesta dice «elegir», se tomó el primer candidato. Resultado: 118 cambios y 10 depósitos sin cambio.
6. **`open-billing`:** 128 «Opened».
   - Todos los primeros períodos empiezan el 2026-12-03: 92 de 15 días y 36 de 120 días.
   - **Origen de la tarifa:** 103 de la tarifa base, 24 del acuerdo y 1 del mínimo de la modalidad.
   - **Montos:** las 128 facturas están en Borrador. Suman $ 44.895.982,23 de almacenamiento y $ 55.331.218,56 con IVA y papelería.
7. **Tasa de la semana:** del 2026-11-30 al 2026-12-06, 3.468,37. Es la TRM del 2026-12-03 de datos.gov.co.
8. **Montacargas:** las cinco tarifas de `DEC-041` ya vienen en la semilla.

## 3. Hallazgos para el despliegue final

1. **Los depósitos migrados no tienen peso de mercancía.** El peso sale de las entradas del depósito, y los migrados no traen ninguna.
   - **«Por tonelada o kilo con mínimo»:** 12 primeros períodos quedan en $0 y solo cobran la papelería, porque su mínimo es 0.
   - **Corrección del 2026-12-03 (F2 del despliegue final):** este informe decía «13» y atribuía 1 período a «Por umbral de peso». El período número 13 en $0 es de un depósito con tarifa «Por vehículo»: un migrado no tiene vehículos, así que cae al valor mínimo de la modalidad, $0. Ningún depósito tiene «Por umbral de peso». Ver `informe-despliegue-final-f2-2026-12-03.md`.
   - **Antes de staging hay que decidir** de dónde sale ese peso: el importador, el legacy o una tarifa con mínimo.
2. **106 de 128 depósitos quedan sin tipo de mercancía.** La propuesta solo traía tipo para 22. Facturación muestra el aviso «… sin cliente o tipo». Se asigna en «Asignar cliente y tipo», y sirve como ejercicio de la capacitación.
3. **Faltan datos de Facturación** antes de staging:
   - los números de los 236 terceros nuevos;
   - los porcentajes de las 47 retenciones;
   - lo pendiente del informe de T-1 ter.

   En este ensayo esos datos son inventados.
4. **Datos de arranque sin dato del cliente:**
   - los prefijos de levante, aceptación y manifiesto (pendiente 4);
   - los umbrales de los relojes de Bodega (pendiente 1).

   Quedan vacíos, como hoy.
5. **Herramienta:**
   - El Admin de una base nueva pide cambiar la contraseña. `cambiar_clave_admin.py` guarda la nueva antes de llamar al API, porque `change-password` responde 204 sin cuerpo.
   - `dotnet ef database drop` no acepta `--connection`: la cadena va por `ConnectionStrings__DefaultConnection`, con `--dry-run` antes para ver el destino.
