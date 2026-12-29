# Plan cerrado — Inventario: sin filtros al entrar, filtros en su columna y exportes aduaneros (sprint 12)

> **Fecha:** 2026-12-28
> **Estado:** Ejecutado el 2026-12-28 con P1 = A (BE `4b4b25c6`, FE `5fbb38da`). QA del usuario aprobada y fusionado en `develop` el mismo día (BE `270325b0`, FE `f3004ccc`). En staging como `v1.0.0-rc.20`.
> **Origen:** pedido del usuario del 2026-12-28 sobre `/reports/inventory`.
> **Base:** `develop` (BE `ca4bcbd9`, FE `e083a638`).
> **Rama:** `ac/inventario-filtros-exportes`, en los dos repos, en un worktree aparte: las carpetas de trabajo están en `ac/motivo-opcional-edicion`, con su QA pendiente.
> **Migraciones:** ninguna.
> **Decisión nueva al cerrar:** `DEC-134`. Enmienda D24, D28 y D30 de f05 (`planes/sprint-12/f05-inventario-levantes/plan-cerrado-s12-f05-inventario-levantes-2026-12-21.md`).

## 1. Qué pasa hoy

- **Al entrar:** «Solo con saldo» abre activo (`inventory.vue`, `withBalance = ref(true)`; D24 de f05). En la base local muestra 137 de 146 productos.
- **Saldo:** el API solo distingue «con saldo» y «todos» (`InventoryFilters.WithBalance`). No existe «Sin saldo».
- **Exportes nacionalizado y no nacionalizado:** probados en local el 2026-12-28, sin filtros **sí** traen registros: 5 y 95 productos, y sus PDF salen con datos. Salen vacíos en estos casos:

| Caso | Nacionalizado | No nacionalizado | Por qué |
| --- | --- | --- | --- |
| Estado = «Nacionalizado» | 5 | **0** | El filtro de la columna se cruza con el tipo de exporte |
| Estado = «Sin nacionalizar» | **0** | 95 | Lo mismo |
| Modalidad = Exportación | **0** | **0** | Los dos son solo de importación (`RQ-232`) |
| Mercancía sin saldo | No sale | No sale | Los dos fuerzan «con saldo» (`InventoryReportReader.CustomsAsync`), aunque la tabla la muestre |

- **Sin registros, la pantalla no dice por qué:** el PDF se descarga vacío y el Excel avisa «No hay productos para exportar con estos filtros».
- **Aparte, solo en el servidor local de desarrollo:** los tres Excel fallan con «Failed to fetch dynamically imported module … exceljs.js» (504 de Vite). El archivo no está en la caché de dependencias del servidor. No es del reporte; se comprueba tras reiniciar `yarn dev`.
- **Sin confirmar:** en qué ambiente y con qué filtros los vio vacíos el usuario. No se consultó staging.

## 2. Pregunta (respondida: A)

**P1. ¿Los exportes nacionalizado y no nacionalizado llevan la mercancía sin saldo?**

- **A (recomendada):** no, siguen solo con saldo, como fija `RQ-232`. Su título es «… existentes en depósito»: la mercancía sin saldo ya salió. El menú «Exportar» lo dice.
- **B:** siguen el filtro «Saldo» de la tabla. Sin filtro, incluyen la mercancía con existencia 0.

El general sigue siempre el filtro de la tabla.

## 3. Decisiones

- **D1. Sin filtros al entrar.** La tabla abre con todos los productos de depósitos no anulados, con saldo o sin él, en el mismo orden (depósito más reciente primero).
- **D2. «Saldo» filtra en su columna:** lista «Todos», «Con saldo» y «Sin saldo».
- **D3. «Por ubicar» va en la columna «Ubicación»,** como primera opción de su lista. Con otras ubicaciones marcadas, salen los productos que cumplan cualquiera de las opciones.
- **D4. La barra pierde** los botones «Solo con saldo» y «Por ubicar». Conserva «Filtros», el conteo, «Escanear etiqueta», «Ubicaciones» y «Exportar». «Limpiar filtros» de la tabla también quita los dos nuevos.
- **D5. Celular:** las tarjetas no tienen columnas. En lugar del botón «Solo con saldo» va la misma lista «Saldo», sin valor al entrar; «Por ubicar» sigue como botón.
- **D6. API:** `balance=With|Without` reemplaza a `withBalance`; sin él, todos. Otro valor da 400. Un frontend viejo en caché que mande `withBalance` ve todo, sin error.
- **D7. Los exportes aduaneros no usan el filtro «Estado»:** el tipo de exporte ya lo define. Los demás filtros se conservan, y el resumen del documento no menciona el que no se aplicó.
- **D8. Si un exporte aduanero no tiene registros,** en PDF o en Excel, no se descarga nada y un aviso dice la causa: «Este informe solo lleva mercancía de importación» con Modalidad en Exportación o Inspección, «Este informe solo lleva mercancía con saldo» con «Sin saldo» (solo con P1 = A) o, en los demás casos, el aviso de hoy.
- **D9. Resúmenes:** «Con saldo», «Sin saldo» y «Por ubicar» salen en el pie del menú, en el Excel y en el PDF.

## 4. Fases

**BE-1** — `InventoryFilters`, `ParsedInventoryFilters`, `InventoryReportReader` (`Query`, `ListAsync`, `CustomsAsync`), `InventoryReportRules.FilterSummary`, `GetInventoryPdfQuery` y los comentarios del controlador (D3, D6, D7, D9 y P1).
Pruebas: `InventoryReportRulesTests` e `InventoryReportTests` (todos, con y sin saldo; «Por ubicar» con y sin ubicaciones; aduaneros con Estado contrario; 400).

**FE-1** — `inventory.vue`, `inventory-display.ts`, `inventory-excel.ts`, `useInventoryExport.ts`, `InventoryExportMenu.vue` y `contracts/inventory.ts` (D1 a D5, D7 a D9).
Pruebas: `inventory.spec.ts`, `InventoryExportMenu.spec.ts`, `inventory-display.spec.ts`, `inventory-excel.spec.ts` e `inventory-report-source.spec.ts`.

**I (integración y documentos)** — Pruebas de lo tocado, `yarn typecheck`, `yarn build` y lint. En el navegador, los seis exportes sin filtros y con cada caso de §1, en escritorio y celular. `DEC-134`, CHANGELOG, `contexto/estado.md` y el manual (4.6: «Por ubicar» y «No encuentra un depósito»). QA del usuario y, con su aprobación, fusión en `develop`. Staging, aparte y con su «sí».

## 5. Riesgos

- **La lista crece:** al entrar también salen los depósitos ya despachados. La tabla pagina en el servidor.
- **«Exportar» general sin filtros** incluye ahora los productos sin saldo; con «Con saldo» en la columna sale como hoy.
- **El video 6.6 y sus imágenes** muestran el botón «Por ubicar». Se corrige el texto del manual y el guion; regrabar va aparte.

## 6. Cierre de la ejecución (2026-12-28)

- **Backend:** `Wms.Tests`, 4.986 en verde; integración de lo tocado (inventario y números de levante), 82 en verde.
- **Frontend:** 120 pruebas de lo tocado y las guardias en verde; `yarn typecheck` sin errores, `yarn build` correcto y lint de lo tocado sin errores. La suite completa no se corrió: va antes del despliegue.
- **Navegador, en local, con el usuario de Bodega:** abre con 146 productos; «Sin saldo», 9; «Por ubicar», 118. Los seis exportes salen con datos sin filtros. Con Estado = «Nacionalizado», el no nacionalizado sale completo. Con «Sin saldo» o Exportación, el aviso dice la causa. En el celular, los mismos filtros arriba de las tarjetas.
- **API, los mismos casos de §1:** 5 y 95 productos con cualquier valor de Estado; 0 y 0 con Exportación o «Sin saldo».
- **Excel en el servidor local:** en un servidor de desarrollo nuevo, los tres salen bien; el fallo de `exceljs` era de la caché del que estaba abierto en el puerto 3000.
- **Queda aparte:** regrabar el video 6.6 y sus imágenes, que muestran el botón «Por ubicar». Su guion y su programa de grabación ya usan la columna; el programa no se probó. *Hecho el 2026-12-28:* regrabado sobre la rc.20 y publicado en la Ayuda.
