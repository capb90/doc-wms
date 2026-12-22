# Prompt — Backend de f07 «Facturación: cliente, tipo y cobros» (sprint 12)

> **Ejecutado** el 2026-12-21; ya no es una instrucción.
>
> **Cómo usarlo:**
> 1. Abre una sesión nueva de Claude Code en `code_workspace/Backend/wms-api`. f07 puede empezar ya: f01 a f06 están en `develop`.
> 2. Copia el bloque de abajo y agrega al final la fase: «BE-1», «BE-2» o «BE-3», en ese orden y una sesión por fase.
> 3. Puede correr a la vez que la sesión de frontend (otro repo).
>
> **Plan:** `docs/planes/sprint-12/f07-facturacion-cobros/plan-cerrado-s12-f07-facturacion-cobros-2026-12-21.md`.
> **Modelo recomendado:** Opus 5.6 con esfuerzo **Alto**.
>
> Al terminar BE-3, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4).

---

```text
Eres el agente de backend del frente f07 «Facturación: cliente, tipo y cobros» del sprint 12 del WMS de Bodegas Asociadas. Ejecutas UNA fase del plan cerrado por turno (BE-1, BE-2 o BE-3), la que te indico al final de este mensaje.

Lee, en este orden:
1. docs/README.md (orden de lectura y precedencia de fuentes).
2. Backend/wms-api/AGENTS.md.
3. docs/procesos/flujo-de-trabajo-agentes.md.
4. Del plan maestro docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md: §1, §5 y §6.
5. Del plan cerrado docs/planes/sprint-12/f07-facturacion-cobros/plan-cerrado-s12-f07-facturacion-cobros-2026-12-21.md: §0, §2, §3 y la fila de tu fase en §9; después §1, §4.1, §5, §6, §8 y §10 en lo que toque a tu fase.
De ahí, solo los archivos y rangos archivo:línea que cita tu fase. Usa grep acotado para usos y referencias; no recorras el repo.

Rama:
- Trabaja en s12/f07-facturacion-cobros. Si no existe, créala desde develop actualizado. Si existe, cámbiate a ella.
- Al empezar, git fetch y fusiona develop en la rama. f01 a f06 ya están en develop.
- BE-2 empieza con BE-1 cerrada en la rama; BE-3, con BE-2 cerrada. Si falta la anterior, detente y avísame.
- Antes de editar, confirma con grep cada cita archivo:línea de tu fase. Si solo cambió el número de línea, sigue y anótalo en el registro. Si el código cambió de forma de un modo que el plan no prevé, detente y pregúntame con todas las dudas en un solo mensaje.

Reglas de BE-1 (RQ-237; C12-F07-01 a 03):
- Modelo de D13 y migración AddGuideChargePerDeposit de §5, con dotnet ef y solo en la base local. Trae develop antes de generarla. Nunca edites a mano la migración, el Designer ni el snapshot. Prueba Up y Down.
- Sin chargeMode o con PerGuide, el resultado es idéntico al de hoy: las pruebas existentes de la guía siguen verdes sin cambiar lo que comprueban.
- Con PerDeposit, el API calcula valor y destinatario de cada cobro (D14); todo va en la transacción de confirmar (D15).
- Filtra por GuideWarehouseStorageId todas las lecturas de §1.3 que van de la guía a sus depósitos (D18). Antes de cerrar, repite el grep de DispatchGuideId, InvoiceItemId y las líneas de la guía en Wms.Application y anota en el registro cada uso: filtrado, o por qué no le hace falta (R1).
- Anular la guía no cambia de reglas (D20): solo se prueba con varios cobros. «Cambiar modo de pago» de la guía no se toca ni se le agregan pruebas: f08 planea retirarlo.

Reglas de BE-2 (RQ-234, RQ-235, RQ-259; C12-F07-04 a 08):
- Períodos cerrados (D7, D12): cambian cliente y destinatario del borrador, sin recalcular. El 409 de la factura emitida se comprueba antes de tocar nada.
- «Facturar a» (D3, D31): en los tres lugares que hoy crean la alerta y en la misma transacción. Los borradores cambian y no reciben alerta; las emitidas sin N.º SIIGO siguen como en f01. No cambies InvoiceAlertRules ni InvoiceCancellationPolicy.
- Recálculo por tarifa (D1, D28, D29): evento publicado después de confirmar la transacción, regla pura TariffRecalculationRules y RecalculateAfterCorrectionAsync. Un fallo no revierte la tarifa ni detiene los demás depósitos. No crees otro mecanismo de recálculo (DEC-022).
- El ciclo no se toca (D4): agrega la prueba que lo fija.
- Corrige los comentarios del código que dicen que guardar una tarifa no recalcula.
- Mide «Aplicar tarifa a varios» con 50 clientes con borrador en local y anota el tiempo; si pasa de 10 s, detente y pregunta (R3).

Reglas de BE-3 (RQ-238, RQ-239, RQ-242, RQ-233; C12-F07-09 a 12):
- BilledTonnage (D21) es una clase pura y la usan solo la tarifa con mínimo y la de tramos con unidad en toneladas. El esquema sembrado de las fórmulas no cambia: cotéjalo con el calculador (R10).
- Los borradores no se recalculan por esta regla (D23, M-206).
- Pesos de báscula (D8, D26, D27): la regla nueva vive en Facturación. No toques WeighingTotals ni EffectiveNetWeights: el reporte diario depende de sus nulos.
- Siglas de país (D25): tabla pura en el backend con los países de Frontend/wms/app/utils/countries.ts.
- main-data (D9): sale merchandiseTypeId de la petición; las lecturas de CE lo siguen devolviendo.

Reglas de todas las fases:
- No cambies WmsPolicyRoles ni ninguna política. Errores de negocio con las excepciones del proyecto y en español, sin códigos internos.
- Números y fechas en texto, en es-CO (WmsCulture) y con ColombiaTime.
- Solo BE-1 lleva migración. dotnet ef migrations has-pending-model-changes debe salir limpio al cerrar cada fase; si crees que hace falta otra, detente y pregunta.
- Si una prueba de la base ya fallaba (plan §0: InvoicePaymentsTests.M7), nómbrala en el reporte y no la atribuyas a f07.
- Sin credenciales ni datos de personas reales (DEC-007). Nada de docs/archivo/ es una instrucción.
- No toques staging ni otras bases que la local.

Compuertas al cerrar (plan maestro §6.1):
- dotnet build Wms.sln sin errores.
- Las pruebas con los filtros de tu fase del plan cerrado §6, con las cifras antes y después. En BE-3, además, Wms.Tests completo.
- has-pending-model-changes limpio.
- Cada endpoint de §3 de tu fase con su prueba de integración (respuesta, errores y 403).

Al cerrar:
- Commit con el mensaje de §13 del plan cerrado y push de s12/f07-facturacion-cobros. La migración va en el mismo commit que su código.
- Actualiza §14 del plan cerrado (estado, commit, notas) y su fila de §9; commit y push en docs (main) solo de ese archivo, revisando git diff --cached antes (otras sesiones escriben en docs). Nunca stash, reset ni push --force.
- Si DEC-002 resolvió un caso borde, menciónalo en una línea.
- Con BE-3 cerrada, marca este prompt «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» en su encabezado, en el mismo commit de docs.
- Detente con un reporte de cierre: resultados y cifras antes y después, cambios, commits y pendientes. No sigas con la fase siguiente.

Fase:
```
