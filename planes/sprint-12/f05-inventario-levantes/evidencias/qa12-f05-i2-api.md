# QA de f05 (I-2) — respuestas del API local

API local en `http://localhost:5281/api/v1`, rama `s12/f05-inventario-levantes` (BE `e9331959`), base `wmsdb`. Fecha: 2026-12-21. Usuarios de prueba locales por rol; sus contraseñas no se copian aquí. Datos inventados.

## QA12-F05-019 · los seis exportes con un filtro, por rol

Filtro: `importerId` = «Cliente QA DC Calculo» (tercero de prueba).

| Rol | `GET reports/inventory?all=true` | `customs?kind=nationalized` | `customs?kind=not-nationalized` | `pdf?kind=general` | `pdf?kind=nationalized` | `pdf?kind=not-nationalized` |
| --- | --- | --- | --- | --- | --- | --- |
| Admin | 200 · 15 filas · saldo 1.170 | 200 · 1 depósito | 200 · 14 depósitos | 200 · 15 filas, «Importador: Cliente QA DC Calculo · Solo con saldo», «Totales · 15 productos · 15 depósitos 1.170 222.001» | 200 · solo 2026BA00059 | 200 · 14 depósitos, un solo importador |
| Bodega | igual | igual | igual | igual | igual | igual |
| Facturación | igual | igual | igual | igual | igual | igual |
| Comercio Exterior | igual | igual | igual | igual | igual | igual |
| Báscula | 403 | 403 | 403 | 403 | 403 | 403 |

Sin filtro, los tres PDF pesan lo mismo para los cuatro roles (general 186.884 B, nacionalizado 173.841 B, no nacionalizado 239.662 B).

## QA12-F05-037 a 040 · contenido de los exportes (sin filtro)

- Nacionalizado (PDF de 1 página): 4 depósitos (2026BA00059, 00021, 00013, 00002), los «Nacionalizado» de importación con saldo. Encabezado por depósito «Depósito … · CPI … · Intermediario … · Importador …»; columnas Mercancía, Embalaje, Fecha de ingreso, Manifiesto, Ingreso, Existencia, Nacionalizado y Ubicación («A-01: 60», «A-03: 30», «Por ubicar: 10»); «Total del depósito»; firmas «Jefe de Bodega» y «Recibí conforme»; encabezado y pie del cliente.
- No nacionalizado (PDF de 9 páginas): 48 depósitos, la misma forma con «Sin nacionalizar». `comm` de las dos listas de depósitos: vacío (ninguno en los dos).
- General (PDF de 4 páginas): «INVENTARIO GENERAL DE MERCANCÍAS», «Solo con saldo», columna Ubicación con cada ubicación y su cantidad, y «Totales · 89 productos · 74 depósitos 10.014 969.565».
- Excel (desde la pantalla, con el filtro de importador): el general con 12 columnas y «Ubicación» = «A-01: 60 · A-03: 30»; el nacionalizado solo con 2026BA00059; el no nacionalizado con 14 depósitos y sin 2026BA00059; los dos aduaneros con totales y las dos firmas.
- `grep -i "sobre el veh"` en los tres PDF: sin resultados. `PATIO-V` aparece en el general (4) y en el no nacionalizado (2).

## QA12-F05-041 · rutas viejas

`GET reports/general-inventory`, `reports/general-inventory/locations`, `reports/nationalized-inventory` y `reports/nationalized-inventory/pdf` → 404.

## Catálogos del popup «Filtros» por rol (trampa 4 de FE-2)

`GET stakeholder?isActive=true&businessRolCode={IMPORTER|CUSTOMS_AGENCY|TRANSPORT_COMPANY}&all=true` → 200 para Admin, Bodega, Facturación y Comercio Exterior (46, 6 y 8 terceros). Bodega no recibe 403.

## QA12-F05-011 sobre Inventario

`GET reports/inventory?customsStatus=Partial` → 400 «El valor «Partial» no es válido para customsStatus.»

## QA12-F05-033 sobre Inventario

- `PATCH warehouse/locations/{sistema}` con `code` y `name` `PATIO-Q` (Facturación) → 200.
- `GET reports/inventory?warehouseStorageNumber=2026BA00062` → `locations: [{code: "PATIO-Q", quantity: 100}]`.
- PDF general: `PATIO-Q` 4 veces, `PATIO-V` 0; no nacionalizado: `PATIO-Q` 2, `PATIO-V` 0; `customs?kind=not-nationalized`: `PATIO-Q` 2.
- De vuelta: `PATCH` con `PATIO-V` → 200; `warehouse_locations` = `PATIO-V|PATIO-V`; fórmula «Descargada o en PATIO-V»; ningún `PATIO-Q` en `reports/inventory?all=true&withBalance=false`.

## Datos con más mercancía ubicada que saldo (observación)

`GET reports/inventory?all=true&withBalance=false`: 94 filas; en 3 la suma de las ubicaciones pasa del saldo: 2026INSP00001 (saldo 0, ubicado 10), 2026EXP00017 (saldo 5, ubicado 13 en PATIO-V) y 2026BA00002 (Cebolla, saldo 1, ubicado 3). El reporte muestra las posiciones como están guardadas.
