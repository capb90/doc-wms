# Informe de QA — f10, ajuste: lista de expedientes por período en Auditoría

> **Fecha de corte:** 2026-12-22. **Plan:** `plan-cerrado-s12-f10-ajuste-listado-auditoria-2026-12-22.md`.
> **Código probado:** rama `s12/f10-listado-auditoria`, BE `f86c2b6e` y FE `5722ee9d`. Sale de `s12/f10-auditoria-indicadores` (BE `190293bb`, FE `afcf3de2`).
> **Ambiente:** local, nunca staging. API en el puerto 5321 y frontend en el 3041, sobre una copia de `wmsdb_qa_f10`. Todo se retiró al terminar.
> **Usuarios:** un Auditor inventado, sembrado desde el entorno del proceso, y una cuenta de Facturación de la copia. Sin contraseñas en este documento.
> **Datos:** los inventados de la QA de f10. En la copia se movió un depósito a septiembre y el ingreso del migrado a octubre, porque todos los demás eran del último mes.
> **Estado:** los 9 casos en PASA. QA del usuario aprobada el 2026-12-22 y f10 fusionada en `develop` (BE `9279e953`, FE `7e8cf80b`). Sin etiqueta ni despliegue.

## 1. Compuertas

| Compuerta | Antes | Ahora |
| --- | --- | --- |
| `dotnet build Wms.sln` | — | 0 errores |
| `has-pending-model-changes` | — | Sin cambios |
| `Wms.Tests`, `Auditing\|Common\|Weighbridge` | 1.247 | **1.248 / 1.248** |
| `Wms.IntegrationTests`, `Audit` sin `Security` | 69 | **84 / 84** |
| `Wms.IntegrationTests`, `Security` | 152 | **152 / 152** |
| `Wms.IntegrationTests`, historial de Báscula | 27 | **27 / 27** |
| `yarn test`, `auditor` y `guards` | 162 en 19 archivos | **187 / 187 en 20 archivos** |
| `yarn typecheck` | — | 0 errores |
| ESLint de lo tocado | — | 0 errores, 0 avisos |
| `yarn build` | — | Código 0 |

- En el backend, «Antes» es el total de ahora menos las pruebas nuevas: no se corrió por separado.
- Las suites completas no se corrieron: van en el cierre del lote (M-202).

## 2. Medición (D11)

20.145 depósitos y 50.153 ciclos de báscula, repartidos en tres años, en una base propia ya borrada. Tiempo de respuesta del API, mediana de 10 peticiones.

| Lista | Total | Mediana |
| --- | --- | --- |
| Depósitos, 30 días | 713 | 5 ms |
| Depósitos, tres años | 20.145 | 8 ms |
| Depósitos, tres años, por cliente y ordenados por cliente | 18.877 | 52 ms |
| Tiquetes, 30 días | 1.543 | 15 ms |
| Tiquetes, tres años, por estado | 50.062 | 35 ms |
| Terceros | 131 | 3 ms |
| Usuarios | 15 | 2 ms |

El límite era 500 ms. No hace falta índice ni migración.

## 3. Casos

En Chrome, contra el API real. Los casos 052 a 059 se recorrieron a 1440 px en claro y a 375 px en oscuro; el 060, a 1440 px. Las cuatro listas se miraron en los dos anchos y en los dos temas, sin desborde a lo ancho.

Al cambiar entre Depósito y Tiquete se conserva el período que se estaba viendo.

| Caso | Resultado | Qué se vio |
| --- | --- | --- |
| QA12-F10-052 | PASA | Entra en «Últimos 30 días» con 143 depósitos, los mismos de la base; el más reciente arriba |
| QA12-F10-053 | PASA | Hoy 22, esta semana 99, la anterior 19 y diciembre 121, iguales a la base. No pasa de hoy. Agosto dice «No hay depósitos del 01/08/2026 al 31/08/2026.» |
| QA12-F10-054 | PASA | «Atrás» y la «✕» vuelven a la misma semana, página 2 y filtro. Recargar conserva la semana |
| QA12-F10-055 | PASA | Anulados 17, borradores 52, importación 99, exportación 33 e inspección 13, iguales a la base. «Limpiar filtros» vuelve a 143 |
| QA12-F10-056 | PASA | El migrado sale en octubre, el mes de su ingreso, y no en el de la carga |
| QA12-F10-057 | PASA | Con «A00001» encuentra el depósito de septiembre desde «Últimos 30 días». No había un número con «748» en los datos |
| QA12-F10-058 | PASA | 71 tiquetes, iguales a la base. Placa y estado iguales al expediente en 5 de 5 |
| QA12-F10-059 | PASA | 131 terceros y 15 usuarios, por nombre. Salen los dos inactivos; ningún Auditor |
| QA12-F10-060 | PASA | API: 401 sin sesión y 403 con Facturación. Pantalla: «Acceso Denegado» |

**Evidencias:** `evidencias/listado-*.png`.

## 4. Corregido durante la QA

- «Depósito por Inspección» se partía en dos líneas: la columna «Tipo» es más ancha.
- A 375 px se cortaban la fecha final del período y la ayuda del buscador, y los botones del período se perdían sobre el fondo.

## 5. Lo que no se probó

- Un celular o una tableta físicos.
- Datos reales migrados: la copia solo tiene un depósito migrado.
- La unión con los dos commits de `develop` que f10 todavía no trae.

## 6. Observación, sin corregir

El límite de 100 caracteres del buscador no se aplica en pantalla: `DossierSearch.vue` lo pasa en `input-props`, que `AutoComplete` no reconoce. Viene de f10 y no afecta la búsqueda normal.

## 7. Ajuste después de la revisión del usuario

El usuario pidió un botón para volver a la lista. Commit `c38f348c`, solo del frontend.

- **Compuertas:** `auditor` y `guards` 188 / 188 (antes 187); typecheck, ESLint de lo tocado y build en verde.
- **Navegador, con el API real:** a 1440 y 375 px, en claro y oscuro, el botón se ve sin desplazarse y vuelve a la misma semana, página y filas. También funciona en los otros tres tipos y con un expediente que no existe.
- **Evidencias:** `evidencias/listado-054-volver-*.png`.
