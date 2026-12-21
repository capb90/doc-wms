# Ajuste de la QA de f05 — Inventario agrupado por depósito

> **Fecha:** 21 de diciembre de 2026. **Estado:** Aprobado por el usuario el 2026-12-21 con P1 = A y P2 = A («Aprobado, P1=A y P2=A»).
> **Origen:** observación del usuario en su QA local de f05 (2026-12-21), sobre Reportes › Inventario: «para este deposito 2026BA00052 por ejemplo que tiene varios productos, cada producto sale en una fila difrente es decir no se agrupa por deposito». De las tres opciones que se le presentaron, eligió la 2: «Agrupar por depósito dentro de la misma tabla».
> **Enmienda:** D25 y D30 del plan cerrado (`plan-cerrado-s12-f05-inventario-levantes-2026-12-21.md`) y, con ellas, la «Fila» y el «Móvil» de RQ-230. Lo demás del plan sigue.
> **Base:** rama `s12/f05-inventario-levantes` después de I-2: BE `e9331959` · FE `f210b648` · docs `3b3e69f`. Se trabaja en la misma rama; f05 no se fusiona hasta cerrar este ajuste.
> **Rutas:** las del plan cerrado (`B/`, `F/`, `FT/`, `D/`).

---

## 1. Qué cambia

Hoy la tabla lleva una fila por producto, y lo que es del depósito se repite en cada una: el número, el estado aduanero (guardado por depósito desde f05, D9), la fecha de ingreso y los números de levante del bloque. Con el ajuste:

- **Ordenado por Depósito**, que es el orden con que abre la página, cada depósito lleva una **fila de grupo**. En ella va lo del depósito y sus subtotales, y debajo van sus productos, cada uno con lo suyo.
- La fila del producto conserva lo que ya tiene: la fila abierta, el ⋮, «Por ubicar» y los filtros.
- Con otro orden (Producto, Saldo o Peso de ingreso), los productos de un depósito quedan separados. Entonces no hay grupos y la tabla queda como hoy.

Boceto a 1440 px (orden por Depósito):

```
     Depósito ↓     Producto                 Estado            Levantes            Saldo   Peso de ingreso   Ubicación         ⋮
     2026BA00052    4 productos              [Sin nacionalizar] 37202400000123      1.590   —                 1.590 por ubicar
                    Ingreso 21/12/2026
 ›                  Arroz                                                               5   —                 5 por ubicar      ⋮
 ›                  FRIJOL EN GRANO                                                    15   —                 15 por ubicar     ⋮
                    Sacos
 ›                  Papa                                        IMP-QA-0002           320   —                 320 por ubicar    ⋮
                    Cajas
 ›                  Cebolla                                                         1.250   —                 1.250 por ubicar  ⋮
                    Sacos
     2026BA00051    1 producto               [Nacionalizado]    …
                    Ingreso 20/12/2026
 ›                  …
```

La fila de grupo va resaltada, sin flecha de abrir y sin ⋮. En el boceto, «Papa» muestra un levante porque es suyo y no del depósito (D47).

## 2. Decisiones

| # | Decisión | Fuente |
| --- | --- | --- |
| D44 | **Los grupos solo aparecen con el orden por Depósito**, ascendente o descendente (el de omisión, PI-35). Con Producto, Saldo o Peso de ingreso no hay grupos, y la fila es la de D25. Es el mismo criterio de `DEC-116`: con «Mayor pendiente» no hay grupos | Usuario (opción 2); `DEC-116` |
| D45 | **Fila de grupo**, alineada con las columnas de la tabla:<br>• **Depósito:** el número, en mono y negrita.<br>• **Producto:** «n productos» (n = los productos del depósito que pasan el filtro, no los de la página) y, debajo, «Ingreso {fecha}».<br>• **Estado:** el `Tag` del depósito, o «—» fuera de importación.<br>• **Levantes:** los del depósito (D47), con el primero y «+n», y la lista en el tooltip.<br>• **Saldo** y **Peso de ingreso:** los subtotales del depósito con los filtros aplicados.<br>• **Ubicación:** «n por ubicar» del depósito, si hay.<br>Lleva un fondo propio, distinto del rayado (`--p-content-hover-background` o el que la lista de revisión acepte en claro y oscuro). No se abre, no tiene ⋮ y no cuenta como registro en «Mostrando 1 a n de N registros» | Usuario (opción 2); PI-13, PI-14 |
| D46 | **Fila del producto bajo su grupo:**<br>• Depósito y Estado, vacíos: ya están en el grupo.<br>• Producto, con el embalaje debajo; «Ingreso {fecha}» sube al grupo.<br>• Levantes, según D47.<br>• Saldo, Peso de ingreso, Ubicación, ⋮ y fila abierta, como en D25 y D26.<br>Sin grupos (D44), la fila es la de D25 | D25 enmendada |
| D47 | **Levantes del depósito:** la unión de los números de todos sus productos más los del bloque (`ReleaseNumberRules.Combine`), sin importar el filtro. La fila del producto los muestra solo si su conjunto es distinto del del depósito; si es el mismo, la celda queda vacía. El filtro «N.º levante» no cambia: filtra productos | D21; D25 enmendada |
| D48 | **La paginación sigue por producto** (10, 25 o 50 filas de producto por página). Si un depósito queda partido entre dos páginas, la siguiente repite su fila de grupo con «(continúa)» junto al número. Los subtotales y «n productos» son siempre del depósito completo con el filtro, no de la página; por eso vienen del API (D49) | P1 |
| D49 | **C12-F05-08 crece, de forma aditiva:** `data.groups` trae un elemento por cada depósito de la página, con `warehouseStorageId`, `products`, `currentStock`, `entryWeightKg`, `pendingPlacementQuantity` y `releaseNumbers`, calculados sobre el filtro completo con las mismas reglas de los totales:<br>• `EntryWeightKg` (`InventoryReportReader.cs:44`);<br>• «Por ubicar» de `InventoryReportRules.Locations`;<br>• D47.<br>`items`, `totals` y `pagination` no cambian. Con `all=true` también viene, aunque el Excel general no lo usa | P1 |
| D50 | **Celular** (enmienda D30):<br>• Con orden por Depósito, las tarjetas van bajo un divisor por depósito, como los grupos por día de Pendientes (`DEC-103`, `DEC-116`).<br>• El divisor lleva, en la línea 1, el número en mono y el `Tag` del estado; en la línea 2, «n productos · Ingreso {fecha} · Saldo {n}» y, en la 3, los levantes del depósito (el primero y «+n»).<br>• La tarjeta pierde el número del depósito de la línea de abajo y la insignia de estado; los levantes aparecen solo como dice D47.<br>• Con otro orden, las tarjetas quedan como hoy | D30 enmendada; PI-33 |
| D51 | **No cambian:**<br>• los filtros (D24), «Solo con saldo» y «Por ubicar»;<br>• la barra y «n productos · n depósitos»;<br>• la fila de totales (PI-14), la fila abierta (D26) y el ⋮ (D25);<br>• los roles (D22) y los exportes (D28). El general sigue con una fila por producto y su depósito; los aduaneros ya van por depósito | — |
| D52 | **`AppDataTable` crece, de forma aditiva**, con `groupBy` (el campo que agrupa), `groupHeaders` (decide si hay grupos; aquí, D44) y los slots `#group-header="{ row, continued }"` (tabla) y `#card-group-header` (tarjetas). Sin `groupBy`, ninguna otra tabla cambia.<br>La técnica la elige FE-5 y la anota en §14 del plan cerrado: `rowGroupMode="subheader"` solo sirve si la fila de grupo queda alineada con las columnas (D45); si no, se usan filas de grupo intercaladas que no se seleccionan, no se abren y no cuentan como registro.<br>Accesibilidad: la fila de grupo lleva `aria-label` («Depósito 2026BA00052, 4 productos») y el número en `<th scope="rowgroup">` | Convenciones de `AppDataTable` (DEC-080, R4 del plan maestro) |

## 3. Contrato

**C12-F05-08 · GET reports/inventory (cambio aditivo).** La petición no cambia. En la respuesta, `data` suma `groups`:

```json
{
  "data": {
    "items": [ "… como hoy …" ],
    "totals": { "products": 4, "deposits": 1, "currentStock": 1590, "entryWeightKg": 0 },
    "groups": [
      {
        "warehouseStorageId": "…",
        "products": 4,
        "currentStock": 1590,
        "entryWeightKg": 0,
        "pendingPlacementQuantity": 1590,
        "releaseNumbers": ["37202400000123"]
      }
    ]
  },
  "pagination": { "… como hoy …" }
}
```

- `groups` sale en el orden en que aparece cada depósito en la página. Si la página está vacía, `groups` va vacío.
- `entryWeightKg` sale en 0 cuando no hay peso, igual que en `totals`. La fila de grupo muestra «—» cuando ninguno de sus productos tiene peso de ingreso.
- Zod: `inventoryGroupSchema` en `F/features/reports/contracts/inventory.ts`, con `groups` en la respuesta de la lista.

## 4. Archivos que se tocan

**Backend (BE-5):**
- `B/Wms.Application/Reports/Inventory/InventoryReportReader.cs`: el cálculo de `groups` en `ListAsync`, sobre `query` y limitado a los depósitos de la página.
- `B/Wms.Application/Reports/Inventory/InventoryDtos.cs`: `InventoryGroupDto` y el resultado de la lista con `groups`. Puede ser un tipo propio en vez de `ReportResult<,>` (`Reports/Common/DTOs/ReportResult.cs:9`), si así queda más claro.
- El controlador de `reports/inventory`, solo si cambia el tipo de la respuesta.
- Pruebas:
  - de integración de C12-F05-08: subtotales de un depósito partido entre páginas iguales a la suma de sus productos con el filtro; `releaseNumbers` con la unión y el bloque; `groups` vacío en una página vacía;
  - unitaria de la regla de D47, si se extrae.

**Frontend (FE-5):**
- `F/components/app/AppDataTable.vue`: D52, con su comentario de cabecera.
- `F/pages/reports/inventory.vue`: D44 a D48 y D50.
- `F/features/reports/utils/inventory-display.ts`: el texto de la fila de grupo y del divisor, y `sameReleaseSet` (D47).
- `F/features/reports/contracts/inventory.ts` y `F/features/reports/services/inventory-report.http.ts`: `groups`.
- Pruebas:
  - `FT/components/app/AppDataTable*.spec.ts`: con grupo y sin grupo, más una tabla existente sin cambios;
  - `FT/components/reports/inventory.spec.ts`: D44, D46, D47 y D48;
  - `FT/unit/reports/inventory-display.spec.ts` e `inventory-report-source.spec.ts`.

**Docs (I-3):** el informe de QA (adenda), sus evidencias y §9 y §14 del plan cerrado.

## 5. Fases

BE-5 ‖ FE-5, cada una en su sesión. Después, I-3.

| Fase | Contenido | Criterio de salida |
| --- | --- | --- |
| BE-5 | D47 (regla) y D49 | Las compuertas de BE-3 (§6.1 del plan maestro con sus filtros); las pruebas de §4; commit y push en la rama |
| FE-5 | D44 a D48, D50 a D52, contra el contrato de §3 (con datos de prueba en las specs) | §6.2 del plan maestro; `yarn typecheck`, lint de lo tocado y `yarn build`; lista de revisión de `patrones-de-interfaz.md` §3 en la tabla y en las tarjetas; commit y push |
| I-3 | Trae BE-5 y FE-5; contra el API real corre QA12-F05-043 a 050 y repite 017 a 021, 025 y 037 (regresión de la tabla, la fila abierta y el celular); adenda del informe de QA con evidencias; registro en §9 y §14 del plan cerrado; **se detiene para la QA del usuario**. La fusión de f05 sigue como dice I-2 | Todos esos casos en PASA; QA del usuario |

Mensajes de commit sugeridos:
- `feat(reports): inventario agrupado por depósito en la API (s12-f05, ajuste QA)`
- `feat(reports): inventario agrupado por depósito (s12-f05, ajuste QA)`
- `docs(s12-f05): ajuste de la QA, inventario agrupado por depósito`

## 6. Casos QA

Con los datos de I-2 y un depósito con cuatro productos, como 2026BA00052. A 1440 px y, donde se dice, a 375 px.

| ID | Criterio | Pasos | Resultado esperado | Verificación |
| --- | --- | --- | --- | --- |
| QA12-F05-043 | D44, D45 | Abrir Inventario (orden por Depósito) y filtrar el depósito | Una fila de grupo con el número, «4 productos», «Ingreso {fecha}», el estado, los levantes del depósito y los subtotales; debajo, sus cuatro productos | Pantalla y API |
| QA12-F05-044 | D46, D47 | Mirar las filas de los productos; registrar en CE un levante con solo uno de ellos | Depósito y Estado vacíos; Levantes vacío en los productos con el conjunto del depósito, y el número propio en el que tiene uno distinto | Pantalla |
| QA12-F05-045 | D44 | Ordenar por Saldo y luego por Producto | No hay filas de grupo: la tabla queda como en D25 | Pantalla |
| QA12-F05-046 | D48 | Con 10 por página, ir a la página donde un depósito queda partido | La página siguiente repite su fila de grupo con «(continúa)»; los subtotales y «n productos» son los del depósito completo | Pantalla y API |
| QA12-F05-047 | D45, D49 | Filtrar Producto = «Papa» y luego activar «Por ubicar» | La fila de grupo dice «1 producto» y suma solo lo filtrado | Pantalla y API |
| QA12-F05-048 | D45, D51 | Abrir una fila de producto, usar su ⋮ (Bodega) y mirar el pie | La fila abierta y el ⋮ funcionan; la fila de grupo no se abre ni tiene ⋮; «Mostrando…» y la fila de totales cuentan productos, como antes | Pantalla |
| QA12-F05-049 | D50 | A 375 px, con orden por Depósito y luego por Saldo | Divisores por depósito con sus tarjetas; con Saldo, tarjetas sin divisores, como hoy | Pantalla |
| QA12-F05-050 | D49, D51, D52 | Pedir `GET reports/inventory` (página y `all=true`); exportar el general; abrir otra página con `AppDataTable` (Pendientes) | `groups` con un elemento por depósito de la página y los subtotales de 046 y 047; los exportes, iguales a I-2; la otra tabla, sin cambios | API, archivo y pantalla |

## 7. Riesgos

| # | Riesgo | Mitigación |
| --- | --- | --- |
| R1 | Agrupar en `AppDataTable` rompa el rayado, la fila abierta o los totales de otras tablas | D52 es aditivo y solo actúa con `groupBy`; QA12-F05-050 y la spec de una tabla existente sin `groupBy` |
| R2 | Los subtotales salgan distintos de la suma de las filas | La misma expresión de los totales (`EntryWeightKg`) y la prueba de integración del depósito partido |
| R3 | La página se vuelva más larga: una fila más por depósito | La fila de grupo es una sola línea, salvo «Ingreso» debajo; los depósitos de un solo producto también la llevan, para que la lectura sea pareja |

## 8. Preguntas

- **P1 — ¿De dónde salen los subtotales?**
  - **A (recomendada):** del API, con `data.groups` (D49). Es un cambio pequeño y aditivo en el backend, y da subtotales correctos aunque el depósito quede partido entre páginas.
  - **B:** solo frontend, sumando las filas de la página. Sale más rápido, pero un depósito partido mostraría subtotales y «n productos» incompletos. Habría que quitar subtotales y conteo de la fila de grupo y dejar solo número, estado, ingreso y levantes.
- **P2 — ¿Maqueta antes de ejecutar?**
  - **A (recomendada):** no. El boceto de §1 basta, y las capturas de I-3 quedan como referencia del lienzo.
  - **B:** sí. Primero se actualiza `#artboard-Inventario` y `#artboard-InventarioMovil` en el lienzo con los estilos de la app, y se ejecuta después de que la apruebes.

**Respuestas del usuario (2026-12-21):** P1 = A (subtotales del API, D49) y P2 = A (sin maqueta; las capturas de I-3 quedan como referencia del lienzo).

## 9. Registro de ejecución

| Fase | Estado | Commit | Notas |
| --- | --- | --- | --- |
| BE-5 | Hecha (2026-12-21) | BE `c48642e5` | Detalle en §14 del plan cerrado |
| FE-5 | Hecha (2026-12-21) | FE `c333f193` | Técnica de la fila de grupo en §14 del plan cerrado |
| I-3 | Hecha (2026-12-21); espera la QA del usuario | BE `249e35f4`, FE `2e97d2ae` | Informe de QA §7; dos correcciones (orden por peso y tarjetas) |
