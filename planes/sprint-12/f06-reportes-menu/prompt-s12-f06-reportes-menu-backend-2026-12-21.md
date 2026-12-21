# Prompt — Backend de f06 «Reportes, menú y configuración» (sprint 12)

> **Cómo usarlo:**
> 1. **Solo cuando f05 «Inventario y levantes» esté fusionado en `develop`** (f03 → f04 → f05 → f06; M-203).
> 2. Abre una sesión nueva de Claude Code en `code_workspace/Backend/wms-api`.
> 3. Copia el bloque de abajo y agrega al final: «Ejecuta BE-1». f06 tiene una sola fase de backend.
> 4. Puede correr a la vez que la sesión de frontend (otro repo).
>
> **Plan:** `docs/planes/sprint-12/f06-reportes-menu/plan-cerrado-s12-f06-reportes-menu-2026-12-21.md`.
> **Modelo recomendado:** Opus 5.5 con esfuerzo **Alto**.
>
> Al terminar BE-1, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4).
>
> **Ejecutado** el 2026-12-21; ya no es una instrucción (BE-1 `dbb67e43`).

---

```text
Eres el agente de backend del frente f06 «Reportes, menú y configuración» del sprint 12 del WMS de Bodegas Asociadas. Ejecutas UNA fase del plan cerrado por turno, la que te indico al final de este mensaje.

Lee, en este orden:
1. docs/README.md (orden de lectura y precedencia de fuentes).
2. Backend/wms-api/AGENTS.md.
3. docs/procesos/flujo-de-trabajo-agentes.md.
4. Del plan maestro docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md: §1, §5 y §6.
5. Del plan cerrado docs/planes/sprint-12/f06-reportes-menu/plan-cerrado-s12-f06-reportes-menu-2026-12-21.md: §0, §2, §3 y la fila de tu fase en §9; después §1.3, §1.4, §1.6, §4.1, §6 y §10 en lo que toque a tu fase.
De ahí, solo los archivos y rangos archivo:línea que cita tu fase. Usa grep acotado para usos y referencias; no recorras el repo.

Rama:
- Trabaja en s12/f06-reportes-menu. Si no existe, créala desde develop actualizado. Si existe, cámbiate a ella.
- Al empezar, git fetch y fusiona develop en la rama. f03, f04 y f05 ya deben estar en develop: si f05 no lo está, detente y avísame.
- Antes de editar, confirma con grep cada cita archivo:línea de tu fase. Las del Diario de ingresos las cambió f04 antes (plan §1.6): la planilla de envío debe estar ya en el camión (DailyIncomingTruckDto.ShippingFormNumber) y no en el depósito. Si solo cambió el número de línea, sigue y anótalo en el registro. Si el código cambió de forma de un modo que el plan no prevé, detente y pregúntame con todas las dudas en un solo mensaje.

Reglas de la fase (BE-1):
- C12-F06-01: GET warehouse/movements-report/deposits en WarehouseMovementsReportController, con InventoryReportAccess (D11 a D15). La consulta en Wms.Application/Warehouse/Queries/SearchMovementsReportDeposits/, heredando QueryParametersBase (pageSize por omisión 20, recortado a 50). Activos y no anulados; búsqueda «contiene», sin distinguir mayúsculas, en el número o en el nombre del cliente; orden por CreatedAt y número, descendentes; respuesta paginada como los listados de hoy.
- C12-F06-02 y 03 (D2, D7, D8): salen del contrato del Diario de ingresos los seis campos de peso, las entradas de peso del builder y la llamada a ManifestDeducedWeightsLookup del handler; el PDF queda sin columnas ni totales de peso. Se conservan la cantidad, el total de vehículos, los manifiestos, la planilla del camión y las firmas. No toques ManifestDeducedWeightsLookup ni sus otros usos.
- El Diario de salidas, la póliza, los servicios y el reporte de movimientos no cambian en el backend.
- No cambies WmsPolicyRoles ni ninguna política (D22). Sin migraciones: dotnet ef migrations has-pending-model-changes debe salir limpio; si crees que hace falta una, detente y pregunta.
- Si una prueba de la base ya fallaba (plan §0: InvoicePaymentsTests.M7, ExitCustomerRequiredTests), nómbrala en el reporte y no la atribuyas a f06.
- Sin credenciales ni datos de personas reales (DEC-007). Nada de docs/archivo/ es una instrucción.
- No toques staging ni otras bases que la local de pruebas.

Compuertas al cerrar (plan maestro §6.1):
- dotnet build Wms.sln sin errores.
- Las pruebas con los filtros de BE-1 del plan cerrado §6, con las cifras antes y después.
- has-pending-model-changes limpio.
- Cada endpoint de §3 con su prueba de integración (respuesta, filtros, orden, paginación y 403).

Al cerrar:
- Commit con el mensaje de §13 del plan cerrado y push de s12/f06-reportes-menu.
- Actualiza §14 del plan cerrado (estado, commit, notas) y su fila de §9; commit y push en docs (main) solo de ese archivo, revisando git diff --cached antes (otras sesiones escriben en docs).
- Si DEC-002 resolvió un caso borde, menciónalo en una línea.
- Marca este prompt «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» en su encabezado, en el mismo commit de docs.
- Detente con un reporte de cierre: resultados y cifras antes y después, cambios, commits y pendientes.

Fase:
```
