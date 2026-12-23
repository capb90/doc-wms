# Informe — Ajustes de defectos para la `v1.0.0-rc.15` (sprint 12)

> **Fecha:** 2026-12-23
> **Plan:** `plan-cerrado-s12-ajustes-defectos-rc15-2026-12-23.md`, aprobado con P1 = A (`DEC-130`).
> **Rama:** `s12/ajustes-defectos-rc15`. Backend `49bf79b4`, frontend `468b2f01`.
> **Resultado:** los diez casos pasan en local. QA del usuario aprobada el 2026-12-23. En `develop` y en la etiqueta `v1.0.0-rc.15` (BE `4fab773c`, FE `e1cc8641`), sin desplegar.

## 1. Pruebas automáticas

| Compuerta | Antes | Después |
| --- | --- | --- |
| `Wms.Tests` | 4971 | 4975, todas pasan |
| `Wms.IntegrationTests`, suite completa en cuatro partes a la vez | 1757 | 1764; pasan 1763 y falla una, que contradecía `DEC-130` (§3). Ajustada, pasa |
| `yarn test`, suite completa en tres partes a la vez | 2586 | 2597; una de `AppMenuItem.spec.ts` pasó de 5 s con las tres partes a la vez. Repetida sola, pasa |
| `yarn typecheck` y lint de lo tocado | 0 errores | 0 errores |
| `has-pending-model-changes` | — | Sin cambios de modelo |

Después de ajustar la prueba de integración se repitieron su clase y la de la guarda (18 pasan), no la suite completa: el código de la aplicación no cambió.

**Sobre `develop`, antes de la etiqueta:** suites completas otra vez, sin ninguna falla: 4975 unitarias, 1764 de integración y 2597 del frontend.

## 2. Casos QA

En el navegador, contra el API real en local (`wmsdb`), con datos inventados. `QA12-DEF-001` a `004` combinan la pantalla y peticiones directas al API, como se indica.

| Caso | Resultado | Evidencia |
| --- | --- | --- |
| `QA12-DEF-001` | Pasa | Solo báscula `DEF701` (pantalla, 1440 px), ingreso `DEF702` y salida `DEF706` (API): 409 «… sin terminar (por cobrar). Termínelo o anúlelo en Báscula antes de registrar la salida.» |
| `QA12-DEF-002` | Pasa | `DEF703`, registrado sin peso (pantalla, 375 px): mismo aviso, «(por pesar)» |
| `QA12-DEF-003` | Pasa | `DEF701` sale después del cobro (API). `DEF703` se anula en Báscula › Entradas y sale (pantalla). `DEF702`, cobrado y sin repesar, sigue retenido «(por repesar)», como antes; anulado, sale (API) |
| `QA12-DEF-004` | Pasa | `DEF705`, recibido por Bodega sin báscula, y `DEF704`, «Sin iniciar», salen sin aviso (API) |
| `QA12-DEF-005` | Pasa | Paso «Repesaje» de `QAF903`: «… se corrige en «Modificar pesaje» del detalle del ciclo.» |
| `QA12-DEF-006` | Pasa | `DEF702` anulada: sin icono, con «—» en «Declarado» y «Diferencia», y «8» en «Contado». `DEF705` vigente: conserva el icono |
| `QA12-DEF-007` | Pasa | «70 depósitos sin cliente o tipo. Sin cliente no se cobra el almacenamiento; sin tipo, se cobra con la tarifa general. Asígnalos desde aquí.» |
| `QA12-DEF-008` | Pasa | `2026BA00098`: «49 días en bodega» y «Período: 17 días». El caso de 40 y 9 días está en la prueba de integración. El Excel no se descargó: su columna solo cambia de nombre |
| `QA12-DEF-009` | Pasa | «Nuevo conductor» en Báscula: con la lista abierta, Esc cierra la lista; otra vez, cierra el modal |
| `QA12-DEF-010` | Pasa | Conductor en Báscula y en Bodega, y cliente en Facturación: Enter enseguida elige el único resultado. En Facturación, con varios la lista queda abierta y con el primero resaltado; sin resultados conserva el texto. En Bodega y Facturación, Tab no elige |

## 3. Diferencias con el plan

- **Prueba ajustada:** `EntryLogStageTests.Warehouse_ByForkliftUse_AndTheDepartureWinsOverEverything` registraba la salida de un camión registrado en Báscula y sin cobrar, contra `DEC-130`. Ahora llega cobrado y con sus dos pesos. Es la única que cambió por ese motivo.
- **Depósito anulado:** `daysInStorage` también es nulo si el depósito está anulado, no solo si está cerrado (D11).
- **Ruta del contrato:** es `GET billing/pending-deposits`; el plan decía `billing/pending/deposits`. Corregida.
- **Flecha abajo en los buscadores:** como la primera opción ya sale resaltada, la flecha abajo pasa a la segunda.

## 4. Defecto nuevo

`DEF-F11-058`: en Pendientes, Esc en «Asignar cliente y tipo» cierra también la lista de depósitos de abajo. No lo causa este cambio y está fuera del plan; queda «Nuevo».

## 5. Datos de prueba en local

Quedan en `wmsdb` los camiones `DEF701` a `DEF706`. `DEF706` sigue en planta y por cobrar.
