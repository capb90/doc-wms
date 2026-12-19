# Despliegue final, F2: conjunto v5 y ambiente de capacitación con el peso

> **Fecha:** 3 de diciembre de 2026. **Estado:** hecha; el ambiente de capacitación queda corriendo en local con el v5.
> **Pedido del usuario:** «Sigue con F2».
> **Plan:** `planes/sprint-11/despliegue-final/plan-cerrado-despliegue-final-fase-2-2026-12-03.md`, §8 F2.
> **Código:** `develop` con F1 (BE `b1559357`, `DEC-094`).
> **Datos personales:** solo cifras. Los archivos, scripts y evidencias están en `db_legacy/trabajo/`, fuera de git (`DEC-007`).

## 1. Resultado

| Criterio de salida | Resultado |
| --- | --- |
| Conteos iguales al ensayo del 2026-12-03 | **Sí.**<br>• Legacy: 128 depósitos, 133 productos de depósito, 107 levantes, 10.393 vehículos, 4.361 conductores; conciliación con 133 «Ok».<br>• Terceros: 224 nuevos y 23 que suman roles.<br>• Acuerdos: 659 filas válidas y 0 errores.<br>• Depósitos: 118 cambios y 10 sin cambio.<br>• `open-billing`: 128 «Opened» |
| Los 128 depósitos con peso | **Sí.** 4.179.420 kg en total; el menor tiene 810 kg y el mayor 135.600 kg |
| QA-DF-01 | **PASA.**<br>• Los 23 períodos «Por tonelada o kilo con mínimo» cobran; ninguno queda en $0.<br>• Frente al ensayo: 12 pasan de $0 a un valor, 8 cambian, 3 siguen en su mínimo ($ 46.218,49 + IVA, con su aviso) y ninguno baja.<br>• Ejemplo: 70.140 kg × saldo 20 ÷ ingresado 1.400 = 1,002 t × $ 12.605,04 netos por tonelada = $ 12.630,25, el monto del período |
| QA-DF-02 | **No aplica a estos datos.**<br>• Ningún depósito tiene «Por umbral de peso». Los acuerdos de 2026 no usan esa fórmula (`DEC-093`).<br>• El período que el ensayo le atribuyó es de un depósito «Por vehículo» (§3, hallazgo 1).<br>• El cálculo con el peso del legacy es el mismo para las tres fórmulas por peso (`StorageMerchandiseWeight`, pruebas de F1) |
| QA-DF-03 | **PASA.** Los 104 períodos de porcentaje del valor son idénticos al ensayo, centavo a centavo, comparados depósito por depósito contra el respaldo del ensayo |
| Ningún período por peso en $0 | **Sí** |
| Respaldo nuevo | `capacitacion/respaldo/wms_capacitacion-listo-v5-2026-12-03.dump` (`pg_dump -Fc`, 100 tablas con datos) |

**Montos de los primeros períodos.** Las 128 facturas están en Borrador.

| | Ensayo (v4) | F2 (v5) |
| --- | --- | --- |
| Almacenamiento | $ 44.895.982,23 | $ 53.697.712,74 |
| Con IVA y papelería | $ 55.331.218,56 | $ 65.805.277,83 |

- **De dónde sale la diferencia:** todo es de «Por tonelada o kilo con mínimo», $ 8.801.730,51 más.
- **Igual que en el ensayo:**
  - el origen de la tarifa: 103 de la tarifa base, 24 del acuerdo y 1 del mínimo de la modalidad;
  - los ciclos: 92 de 15 días y 36 de 120 días, desde el 2026-12-03;
  - 106 depósitos sin tipo.

## 2. Pasos

1. **Consultas v5** (`T/consultas/v5/`):
   - extraídas sin editar del plan de paridad con `extraer_del_plan.py`;
   - solo cambia `11_depositos.sql`; las otras 10 son idénticas a las del v4.
2. **Fuente.** Al exportar apareció una diferencia con el v4 (§3, hallazgo 2). Por eso, según D3, el v5 sale del volcado de junio de 2024 sin tocar:
   - `backupBodegas.sql` se restauró en la base nueva `bodegas_junio2024` del mismo contenedor, sin tocar `bodegas`;
   - las dos últimas vistas del volcado fallan al crearse (`vista_vinescambiados` depende de otra vista rota), pero después de ellas no hay datos, y las consultas no usan vistas;
   - comprobación: las consultas del v4 sobre esa base dan exactamente los hashes del v4 (`11_depositos` con el corte del 2026-10-26 y `12_levantes`), y la base no tiene filas posteriores al volcado.
3. **`11_depositos.csv` v5:**
   - se exportó de `bodegas_junio2024` con el corte en el 2026-12-02 (`aplicar_d2.py`);
   - resultado: 133 filas, 128 depósitos y 23 columnas;
   - sus 22 primeras columnas son idénticas al v4 del ensayo;
   - ningún depósito tiene pesos distintos entre sus filas.
4. **Conjunto v5** (`T/csv/v5/`):
   - los otros 11 archivos tienen el mismo hash que el v4;
   - `sha256-csv-v5.txt` cubre los 12 archivos;
   - el CSV sin corte queda en `csv/v5/fuente/`.
5. **Ambiente:**
   - `wms_capacitacion` se recreó con `dotnet ef` (`drop --dry-run`, `drop --force`, `update`): 44 migraciones aplicadas y ninguna pendiente;
   - `preparar-capacitacion.sh` se corrió con el v5, en 14 s de carga del legacy, con 12 de 12 hashes OK y simulación = firme en las 12 entidades.

**Cambios en las herramientas** (fuera de git):
- `T/consultas/exportar.py` toma la base de la variable `LEGACY_DB`. Por omisión sigue siendo `bodegas`.
- `capacitacion/herramienta/cargar-legacy.sh` verifica `sha256-csv-v5.txt` y deja las evidencias en `evidencias/v5/`.
- El conjunto v4 de la capacitación quedó en `capacitacion/csv-v4-reemplazado/`.

## 3. Hallazgos

1. **Un migrado con tarifa «Por vehículo» factura $0.**
   - La fórmula cuenta los vehículos del depósito, y un migrado no tiene vehículos. El período cae al valor mínimo de Importación, que es $0, con la advertencia de la línea.
   - Es 1 depósito, el mismo en el ensayo y en F2; es la misma causa raíz que el peso: los migrados no tienen camiones.
   - El informe del ensayo lo había atribuido a «Por umbral de peso». Quedó corregido allí y en `DEC-094`: eran 12 períodos por peso en $0, no 13.
   - **Decisión del usuario (2026-12-03, «Facturación a mano»):** sin cambio de código. Facturación corrige a mano el valor de esa línea en la factura en Borrador, guiada por la advertencia que la marca. Pasa en cada período de ese depósito, mientras tenga saldo. Va en la nota para Facturación de F5.
2. **La base local del legacy (`legacy-mariadb`, base `bodegas`) ya no es el volcado de junio de 2024.**
   - Tiene registros de noviembre de 2026: 11 pesajes, 4 ingresos, 4 salidas, 1 producto de salida y 4.256 filas de `facturaciigo`.
   - En un depósito vivo, lo despachado cambió de 30 a 10.
   - Desde aquí, **toda exportación para el despliegue se hace sobre `bodegas_junio2024`** (`LEGACY_DB=bodegas_junio2024`). La base `bodegas` no se tocó.
3. **Migraciones:** EF registra 44 en el historial de una base nueva, no 51 como dice el plan en F4 (paso 5) ni 50 como dijo el ensayo. Se confirma en F4, en el inventario de solo lectura, con el script idempotente.
4. **Clave del Admin de una base nueva.**
   - El API de capacitación crea el Admin con la contraseña que hay en `.admin-capacitacion.pass` al arrancar, y `preparar-capacitacion.sh` la cambia.
   - El archivo no se toca entre el arranque del API y la preparación.
   - El respaldo del ensayo (v4) quedó como `…-listo-v4-reemplazado-sin-clave-admin-2026-12-03.dump`: la clave de su Admin ya no está en archivo. El punto de vuelta es el respaldo v5.
