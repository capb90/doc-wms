# Cotejo de la facturación de almacenamiento: legacy frente a la v2

> **Fecha de corte:** 3 de diciembre de 2026 (Colombia). **Estado:** cerrado; los hallazgos del §6 quedan para que el usuario decida.
> **Plan:** `planes/sprint-11/plan-cerrado-f2-cotejo-facturacion-legacy-2026-12-03.md` (D1 a D15).
> **Pedido:** probar en local la facturación de almacenamiento con sus períodos, con datos del legacy, y comparar las facturas.
> **Código:** backend `fase-2`, `cbd264af` en la parte B. La parte A usó el API local de `wmsdb` (5281) sobre `fase-2`; el cálculo de fórmulas no cambió entre los dos.
> **Qué no se hizo:** no se cambió código, staging ni la base `wmsdb`. La parte B usó una base aparte, `wmsdb_cotejo`, que se conserva para la QA del usuario.
> **Datos personales:** solo cifras agregadas, sin clientes, NIT ni números de depósito del legacy (`DEC-007`). El detalle está en `db_legacy/trabajo/cotejo-facturacion/resultados/`, fuera de git.

## 1. Resumen

1. **La v2 calcula bien con la tarifa dada.** En la parte B, la facturación real de cuatro depósitos migrados (tres períodos cada uno, con renovaciones hechas por el proceso automático) dio **Δ = $0 en las 12 facturas** frente al simulador de la parte A. Los períodos salieron con las mismas fechas que en el legacy.
2. **Los períodos de la v2 son los del legacy.** En las 2.486 facturas, el legacy usa el mismo calendario que la v2: inicio = ingreso + (k − 1)(N + 1) y fin = inicio + N.
3. **Las diferencias de valor vienen del legacy y de la hoja de convenios, no del cálculo.** De las 1.080 facturas comparables, el 26,7 % es igual, el 33,2 % cercana (≤ 5 %) y el 40,1 % distinta. En la revisión a mano de las 20 mayores diferencias no apareció ningún error de cálculo de la v2. Las causas son valores digitados, mínimos de convenios anteriores y convenios que el legacy no aplicó como dice la hoja.
4. **Hay un punto de la v2 para decidir:** en «Por umbral de peso (perecederos)», las renovaciones cobraban con el peso de todas las entradas, aunque el saldo hubiera bajado. Las otras dos fórmulas por peso ya prorrateaban. Se decidió en `DEC-093` (§6, hallazgo 2).

## 2. Método

**Parte A, cotejo masivo:**
- **Facturas:** las 2.486 de almacenamiento del legacy de diciembre de 2023 a junio de 2024, que es lo que trae el volcado.
- **Cantidad:** el saldo al cierre del día de inicio de cada período, o lo ingresado si es el primer período.
- **Tarifa:** la de la hoja «2023-2024» del Excel de convenios, traducida a fórmulas de la v2 con el traductor de T-1 ampliado. Traduce 229 de las 249 filas.
- **Cálculo:** cada factura por `POST billing/formula-preview`, el mismo cálculo del cobro real.
- **Comparación:** totales con IVA y sin papelería.
- **Clases:** igual (≤ $1), cercana (≤ 5 %) y distinta.

**Parte B, punta a punta:**
- **Base:** `wmsdb_cotejo`, con los catálogos del conjunto v4 y cuatro depósitos que no tuvieron salidas antes del tercer período.
- **Fechas:** corridas para que el tercer período empezara hace 5 días.
- **Acuerdos:** cargados con la plantilla desde la pantalla «Importar plantilla».
- **Facturación:** apertura con `open-billing` y renovaciones del proceso automático.
- **Flujos:** facturar, pagar, recalcular y anular, hechos en pantalla con un usuario de Facturación.

## 3. Cobertura

| Categoría | Facturas |
| --- | ---: |
| Comparables | 1.080 |
| Sin convenio en la hoja (53 clientes) | 774 |
| Ambigua: varias tarifas en la misma fecha que el tipo de mercancía no separa (9 clientes) | 484 |
| Legacy en $0 | 130 |
| Tarifa sin traducir | 18 |
| Error del API | 0 |
| **Total** | **2.486** |

## 4. Resultado de la parte A

| Grupo | Igual | Cercana | Distinta | Total |
| --- | ---: | ---: | ---: | ---: |
| Todas | 288 (26,7 %) | 359 (33,2 %) | 433 (40,1 %) | 1.080 |
| Primer período | 128 (20,9 %) | 231 (37,7 %) | 253 (41,3 %) | 612 |
| Renovaciones | 160 (34,2 %) | 128 (27,4 %) | 180 (38,5 %) | 468 |

«Igual» incluye 94 facturas en las que el legacy metió la papelería ($10.000 + IVA = $11.900) dentro del valor. Quitándola, la diferencia es $0.

| Fórmula | Igual | Cercana | Distinta | Total |
| --- | ---: | ---: | ---: | ---: |
| Porcentaje del valor (prorrateado) | 56 | 120 | 244 | 420 |
| Por cantidad | 148 | 141 | 111 | 400 |
| Por vehículo | 47 | 88 | 4 | 139 |
| Por umbral de peso | 17 | 0 | 47 | 64 |
| Fijo | 11 | 0 | 27 | 38 |
| Por peso con mínimo | 9 | 10 | 0 | 19 |

**Causas de las 433 distintas:**

| Causa | Facturas |
| --- | ---: |
| Valor digitado que se repite en el legacy ($50.000, $110.075, $102.879, $154.622, $292.634) | 142 |
| La v2 sube al mínimo de la hoja; el legacy cobró menos (mínimos de convenios anteriores) | 126 |
| Sin causa clara; 34 de ellas son de un cliente al que el legacy cobró por tonelada aunque su convenio dice porcentaje del valor | 99 |
| Renovación: el legacy cobró una cantidad distinta del saldo | 48 |
| «Por umbral de peso» en una renovación con saldo parcial (hallazgo 2) | 12 |
| Tarifa «fija» que el legacy cobró por camión (hallazgo 3) | 6 |

**Las 20 mayores diferencias, revisadas a mano:**
- 6 son un convenio «$200.000 + papelería + IVA» que el legacy cobró por camión.
- 9 son de un cliente al que el legacy cobró por tonelada aunque su convenio de la hoja es por porcentaje.
- 1 es un valor digitado de un ciclo de 180 días.
- 4 son de clientes distintos, con el legacy entre 1,6 y 11 veces la v2.

Ninguna muestra un error de cálculo de la v2.

## 5. Resultado de la parte B

| Depósito | Fórmula · ciclo | Períodos con las fechas del legacy | Almacenamiento por período | Δ contra A | Papelería |
| --- | --- | --- | ---: | ---: | --- |
| Depósito 1 | Porcentaje del valor · 15 días | 3 de 3 | $208.250 (mínimo) | $0 | Línea aparte, $11.900 |
| Depósito 2 | Porcentaje del valor · 15 días | 3 de 3 | $208.250 (mínimo) | $0 | Línea aparte, $11.900 |
| Depósito 3 | Por cantidad · 15 días | 3 de 3 | $304.640 | $0 | Línea aparte, $11.900 |
| Depósito 4 | Por cantidad · 15 días | 3 de 3 | $190.400 | $0 | Línea aparte, $11.900 |

- **Origen de los valores:** el almacenamiento sale de «Acuerdo (nivel 1)» y la papelería de «Precio base (nivel 3)».
- **Advertencias:** ninguna de TRM ni de mínimo de la modalidad. Los depósitos 1 y 2 traen el aviso informativo de «valor mínimo», que es lo esperado.
- **Elegibles:** solo había depósitos de 15 días con porcentaje del valor o por cantidad. No había ninguno de 180 días.
- **Flujos en pantalla:**
  - **Facturar y pagar:** con el N.º SIIGO `COTEJO-1` y el pago completo por transferencia, la factura quedó «Pagada».
  - **Recalcular:** el valor no cambió.
  - **Anular con motivo:** la factura quedó «Anulada», con el aviso de que su período queda por refacturar.
- **El recálculo en pantalla:** la factura no tiene un botón «Recalcular». Se hace al asignar el cliente o el tipo en la vista de depósitos de Facturación, y guardar sin cambios no recalcula.

## 6. Hallazgos para decidir

1. **Papelería dentro del valor del legacy:** está en 94 de las facturas comparables. No afecta a la v2, que la cobra en una línea aparte, pero explica parte de las diferencias de las cifras históricas.
2. **Peso en las renovaciones:** «Por umbral de peso (perecederos)» cobraba en cada período el peso de todas las entradas del depósito, aunque el saldo hubiera bajado. Afecta a 12 facturas del cotejo, todas de esa fórmula.
   - **Las otras fórmulas por peso:** «Por tonelada o kilo con mínimo» y «Por tramos» ya prorrateaban por saldo, con «Prorratear por saldo» activo por omisión (F07 D13).
   - **Corrección:** la primera versión de este informe decía «las fórmulas por peso»; el error se corrigió el 2026-12-03.
   - **Seguimiento:** se decidió en `DEC-093`: prorratear por saldo, activo por omisión, y comparar el umbral con el peso prorrateado. Plan: `planes/sprint-11/plan-cerrado-f2-umbral-peso-prorrateo-2026-12-03.md`.
3. **Convenios por camión escritos como fijos:** varios textos de la hoja dicen «$X + papelería + IVA» sin unidad, y el legacy los cobró por camión. Conviene revisarlos al cargar los acuerdos de 2026.
4. **Clientes sin convenio:** 774 facturas (31 %) de 53 clientes no tienen fila en la hoja 2023-2024. Con la tarifa base T1 (0,295 % + IVA, mínimo $50.000 con IVA) quedarían 41 iguales y 189 cercanas.
5. **Mínimos de convenios anteriores:** 126 facturas distintas lo son porque el legacy cobró un mínimo menor ($75.000 u $80.000) que el de la hoja ($175.000). La v2 aplicará el de la hoja vigente.
