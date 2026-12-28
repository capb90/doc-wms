# Registro del despliegue de la `v1.0.0-rc.20`: ajustes de la operación

> **Fecha:** 28 de diciembre de 2026. **Estado:** **`v1.0.0-rc.20` en staging** desde las 17:45 (hora de Colombia).
> **Aprobación:** del usuario, el mismo día: «Revisar los ajustes que se realizaron, que todo ya este en develop y realizar el despliegue a staging». Al saber que el motivo opcional seguía sin fusionar, eligió «Incluir el motivo opcional», con lo que dio por aprobada su QA.

## 1. Qué trae

| Ajuste | Decisión | En `develop` |
| --- | --- | --- |
| Tiquetes de entrada en la guía de salida | `DEC-131` | BE `ca4bcbd9` |
| Motivo opcional al editar, con motivo automático | `DEC-132` | BE `db42eeaa`, FE `3c434062` |
| Fechas y horas escritas a mano | `DEC-133` | FE `cdb80425` |
| Un solo aviso por falla en tres reportes | — | FE `e083a638` |
| Inventario sin filtros al entrar y exportes aduaneros | `DEC-134` | BE `270325b0`, FE `f3004ccc` |

- **Etiqueta:** `v1.0.0-rc.20`, anotada, en BE `eedc25d7` y FE `531a485a`.
- **Migraciones:** ninguna (siguen 63). Tampoco cambia la configuración.
- **No entra:** el N.º de la empresa de transporte, descartado (`DEC-131`). Su rama del frontend sigue sin fusionar a propósito.

## 2. Pruebas previas, con los cinco ajustes juntos

- **Backend:** 4.997 pruebas unitarias en verde. Integración: 1.771 de 1.771, en tres partes.
- **Frontend:** 2.714 de 2.715 en la suite completa, en tres partes. La que falló se corrigió y pasó con su archivo (4 de 4). `typecheck` sin errores. El lint de lo cambiado da un solo error, anterior a estos ajustes (`any` en `useCorrectDepositEntryDate.ts:27`).
- **Paquetes e imagen:** ninguno vulnerable, y la 10.0.16 es la última 10.0.x publicada.
- **Dos fallas de las pruebas, no de la app,** corregidas antes de etiquetar:
  - `EntryLogHistory.spec.ts` (FE `ab96a839`): la prueba de `DEC-132` no restauraba su espía y la de `DEC-133` leía la llamada anterior. Apareció al juntar las dos ramas.
  - `OperationIndicatorsTests.Today_ActiveDeposits…`: falló una vez, en la corrida completa sin partir. La causa más probable son dos pruebas de Inventario que dejaban un producto en saldo 0 sin su movimiento en la base compartida; ahora lo devuelven (BE `d53a61fb`). El mensaje de esa falla no se guardó, y la corrida sin partir no se repitió.

## 3. Pasos

1. **Respaldo manual** `02327a16-2768-4558-8c95-afd5c7aac6f7`, correcto (17:44).
2. `backend` → `up` → `frontend` → `smoke` (OK; `GET /version` = `1.0.0-rc.20`, commit `eedc25d7aba6`). El backend va primero porque el frontend nuevo envía el motivo vacío, y el API anterior lo rechazaba.

## 4. Verificación en staging

Con la sesión de Admin y sin guardar nada:

- El pie dice `v1.0.0-rc.20`. Pendientes, facturas y depósitos por facturar dan los mismos conteos que antes (5, 8 y 0).
- Reportes › Inventario abre sin filtros con los dos productos, ambos sin saldo.
- Vigilancia › Historial › «Corregir» muestra «Motivo de la corrección (opcional)» y acepta la hora escrita con a. m. Se cerró sin guardar.
- El API no registró errores al arrancar.
- **Sin probar en staging:** guardar sin motivo, para no cambiar datos de los operarios, y la guía de salida impresa.
