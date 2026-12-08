# Plan cerrado — Redondeo del IVA en los cobros con «Total a pagar»

> **Fecha:** 8 de diciembre de 2026. **Estado:** Aprobado el 2026-12-08: a la pregunta «¿Corrijo el redondeo del IVA del cobro de contado?», el usuario respondió «Sí, corrígelo». No introduce reglas nuevas: aplica la de CHG-11 (`VatMath`). Una sesión por fase, lanzada por la sesión orquestadora, que registra aquí cada cierre. **Cerrado y en `develop` el 2026-12-08** (`DEC-105`): BE-1 `ba8ed192`, fusión BE `67c572f2`, aprobada con «Sí, fusiona». El frontend no cambia.
> **Origen:** defecto previo hallado por BE-3 de `DEC-103` (`plan-cerrado-ajustes-capacitacion-facturacion-2026-12-07.md` §5) y anotado en `D/contexto/estado.md` (pendiente 15): un cobro de contado de 45.000 al 19 % queda en Borrador con el pago completo; Pendientes lo muestra como «Borrador a crédito» y no se puede agrupar.
>
> **Rutas:** `B/` = `Backend/wms-api/`, `F/` = `Frontend/wms/`, `D/` = `docs/`.

## 1. Estado actual (con su fuente)

- El operario digita el «Total a pagar» con IVA incluido. `BillingRecipientFactory.SplitTotal` → `VatMath.SplitTotal` lo parte con la regla de CHG-11: base = `round2(total ÷ (1 + IVA/100))` e IVA = total − base, así que base + IVA = total siempre (`B/Wms.Domain/Billing/VatMath.cs`).
- Luego la línea se crea con `InvoiceItem.Create(…, quantity: 1, unitPrice: subTotal, taxRate)`, que **vuelve a calcular** el IVA sin redondear: `taxAmount = subTotal × tasa`, `total = subTotal + taxAmount` (`B/Wms.Domain/Entities/Billing/InvoiceItem.cs:56-100`). Con 45.000 al 19 %: base 37.815,13; IVA de la línea 7.184,8747; total 45.000,0047.
- `Invoice.AddItem` → `RecalculateTotals` toma los totales de las líneas (`Invoice.cs:388-403`), y `RecordPayment(45.000)` deja un saldo de 0,0047: el Borrador de contado no pasa a Pagada (`Invoice.cs:624-645`).
- En una muestra de totales enteros de 1.000 a 200.000 cada 500, 396 de 399 dan un total de línea distinto del digitado. Los que quedan por encima del pago se quedan en Borrador. Redondear solo el IVA de la línea no basta: 63 de 399 siguen con un centavo de diferencia.
- Flujos afectados, todos con «Total a pagar» o con base e IVA ya calculados:
  - Báscula: `ProcessWeighingOnlyPaymentHandler.cs:158`, `ProcessStoragePaymentHandler.cs:196`, `ProcessOutputPaymentHandler.cs:164` (contado) y `StartWeighingOnlyPendingBillingHandler.cs:127`, `StartStoragePendingBillingHandler.cs:159`, `StartOutputPendingBillingHandler.cs:130` (crédito: mismo descuadre de fracciones, sin efecto en el estado).
  - Guía de salida: `B/Wms.Application/Exits/Common/ExitGuideIssuer.cs:118`.
  - Montacargas: `EndForkliftUseCommandHandler.cs:146`, que ya trae la base y el IVA de `ForkliftChargeRules.Compute` y los vuelve a calcular en la línea.
- La sobrescritura de líneas ya lo hace bien: `InvoiceItem.Override` usa `VatMath.SplitTotal` y fija el total (CHG-11).

## 2. Decisiones

| # | Decisión | Fuente |
| --- | --- | --- |
| D1 | **Fábrica nueva de la línea con importes dados:** `InvoiceItem.CreateWithAmounts(…, quantity, subTotal, taxAmount, taxRate, …)` (mismos parámetros opcionales que `Create`). Guarda `SubTotal` y `TaxAmount` tal como llegan, `Total = SubTotal + TaxAmount` y `UnitPrice = round2(SubTotal ÷ Quantity)` con `AwayFromZero`, como `Override`. Valida igual que `Create` (cantidad > 0, importes ≥ 0, tasa entre 0 y 100) | CHG-11 |
| D2 | Los nueve flujos del §1 crean su línea con D1 y los importes que ya calcularon (`SplitTotal` o `ForkliftChargeRules.Compute`). Así la línea, la factura y el pago suman lo mismo, y un contado cubierto pasa a Pagada | Pendiente 15 de `estado.md` |
| D3 | `InvoiceItem.Create` no cambia: lo siguen usando las líneas que salen de una tarifa (almacenamiento) y la factura en cero (`WeighbridgeZeroInvoice`) | Alcance |
| D4 | Sin migración y sin cambio de contrato del API ni del frontend | — |

## 3. Contratos

Sin cambios. Las respuestas traen los mismos campos; solo cambia el valor del IVA y del total de la línea y de la factura, que ahora cuadran al centavo con lo digitado.

## 4. Archivos

**BE-1:**
- `B/Wms.Domain/Entities/Billing/InvoiceItem.cs` (D1).
- Los nueve llamadores del §1.
- Pruebas en `Wms.Tests`: la fábrica (importes, precio unitario, validaciones); una prueba de propiedad sobre un rango de totales (base + IVA de la línea = total digitado); un contado de báscula de 45.000 al 19 % que queda Pagada; el crédito de báscula, la guía y el montacargas con el total al centavo. En `Wms.IntegrationTests`, un cobro de contado de báscula de 45.000 al 19 % que queda Pagada y aparece en Pendientes como «Pagada sin N.º SIIGO».

## 5. Fases

| Fase | Decisiones | Depende de | Compuertas de salida |
| --- | --- | --- | --- |
| BE-1 | D1 a D4 | — | `dotnet build` sin errores; `Wms.Tests` e `Wms.IntegrationTests` completos en verde; `has-pending-model-changes` limpio. En la API local sobre `wmsdb`: un cobro de contado de 45.000 al 19 % queda Pagada, sale en Pendientes como «Pagada sin N.º SIIGO» y se puede agrupar (QA-RI-01 a 03). **Cerrada** el 2026-12-08 (BE `ba8ed192`, rama `ac/redondeo-iva-contado` desde `c46eec7b`): `dotnet build` sin errores; `Wms.Tests` 3698 → 3721 y `Wms.IntegrationTests` 1233 → 1237, todo en verde; modelo sin cambios. QA en la API local sobre `wmsdb`: Solo báscula, entrada y salida de contado por 45.000 quedan Pagadas con 37.815,13 + 7.184,87 = 45.000,00; los de Solo báscula salen en Pendientes como «Pagada sin N.º SIIGO» y se agruparon (el grupo se deshizo); el crédito por 45.000 queda con total exacto. Desvíos: la fábrica también rechaza un IVA negativo; la guía de `wmsdb` tiene IVA 0 % (queda Pagada por 45.000 y el 19 % lo cubren las pruebas unitarias); el montacargas con factura es de crédito por regla (F04, D3), así que queda en Borrador con el total al centavo; ninguna prueba existente esperaba el IVA con 4 decimales; no hay otro flujo que parta de un total digitado; `InvoiceItem.Update` también recalcula sin redondear, pero nada lo llama. Quedan en `wmsdb` registros de QA (vehículos QRI…, un depósito, dos salidas, una guía que descontó 1 unidad de otro depósito, un uso de montacargas y 7 facturas). El mensaje del commit dice «790 totales» y la prueba recorre 773; no se reescribe |
| I | Suite completa, docs y fusión | BE-1 | QA de §6 en PASA; fusión `--no-ff` a `develop` con la aprobación del usuario; `DEC-105` en `D/contexto/decisiones.md`, `estado.md` (cierra el pendiente 15), este plan y `D/planes/README.md`. **Cerrada** el 2026-12-08: la suite completa ya estaba en verde sobre la rama (BE-1: `Wms.Tests` 3721, `Wms.IntegrationTests` 1237) y la QA de §6 en PASA, con los dos desvíos de BE-1; con la aprobación del usuario («Sí, fusiona»), fusión `--no-ff` de `ac/redondeo-iva-contado` (`ba8ed192`) en `develop`: BE `67c572f2`. `DEC-105` registrada y pendiente 15 cerrado. La rama se conserva |

**Rama:** `ac/redondeo-iva-contado` desde `develop` (BE `c46eec7b`). El frontend no cambia.

**Orquestación:** BE-1 en su propia sesión (Opus 5.5, esfuerzo alto). Si su QA pasa, la fase I (fusión y docs) se hace cuando el usuario apruebe la fusión.

## 6. QA (local)

| Caso | Pasos | Esperado |
| --- | --- | --- |
| QA-RI-01 | Cobro de contado de Solo báscula por 45.000 al 19 % | Factura Pagada; base 37.815,13, IVA 7.184,87, total 45.000,00 |
| QA-RI-02 | Lo mismo en una entrada y en una salida de báscula, en una guía de salida de contado y en un montacargas con factura | Pagada, con base + IVA = total |
| QA-RI-03 | Pendientes › Báscula con el cobro de QA-RI-01 | «Pagada sin N.º SIIGO» y se puede incluir en «Facturar en grupo» |
| QA-RI-04 | Un cobro a crédito de báscula por 45.000 | Total de la factura 45.000,00 exacto |

## 7. Riesgos

- **Facturas ya afectadas en bases locales** (`wmsdb`, `wms_capacitacion`): siguen en Borrador con el pago completo. No se reparan aquí (§8). En el despliegue final no hay ninguna, porque staging se crea vacío y la corrección va en el mismo despliegue.
- **Pruebas con importes exactos:** alguna prueba existente puede esperar el IVA sin redondear (4 decimales). Se ajusta al valor de CHG-11, y se dice en el cierre.

## 8. Fuera de este plan

- Reparar las facturas ya afectadas en las bases locales.
- El redondeo de las líneas que salen de una tarifa (`StorageBillingService`), que no parten de un total digitado.
