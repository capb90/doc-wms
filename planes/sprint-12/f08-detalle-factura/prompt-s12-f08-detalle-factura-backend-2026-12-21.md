# Prompt — Backend de f08 «La factura» (sprint 12)

> **Ejecutado** el 2026-12-22; ya no es una instrucción.
>
> **Cómo usarlo:**
> 1. **Solo cuando el plan esté aprobado y f07 «Facturación: cliente, tipo y cobros» esté fusionado en `develop`** (f07 → f08 → f09; M-203).
> 2. Abre una sesión nueva de Claude Code en `code_workspace/Backend/wms-api`.
> 3. Copia el bloque de abajo y agrega al final la fase: «Ejecuta BE-1», «Ejecuta BE-2» o «Ejecuta BE-3». Van en ese orden, una sesión por fase.
> 4. Puede correr a la vez que la sesión de frontend (otro repo).
>
> **Plan:** `docs/planes/sprint-12/f08-detalle-factura/plan-cerrado-s12-f08-detalle-factura-2026-12-21.md`.
> **Modelo recomendado:** Opus 5.6 con esfuerzo **Alto**.
>
> Al terminar BE-3, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4).

---

```text
Eres el agente de backend del frente f08 «La factura» del sprint 12 del WMS de Bodegas Asociadas. Ejecutas UNA fase del plan cerrado por turno, la que te indico al final de este mensaje.

Lee, en este orden:
1. docs/README.md (orden de lectura y precedencia de fuentes).
2. Backend/wms-api/AGENTS.md.
3. docs/procesos/flujo-de-trabajo-agentes.md.
4. Del plan maestro docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md: §1, §5 y §6.
5. Del plan cerrado docs/planes/sprint-12/f08-detalle-factura/plan-cerrado-s12-f08-detalle-factura-2026-12-21.md: §0, §2, §3 y la fila de tu fase en §9; después §1, §1.8, §4.1, §5, §6 y §10 en lo que toque a tu fase, y el registro de las fases anteriores en §14.
De ahí, solo los archivos y rangos archivo:línea que cita tu fase. Usa grep acotado para usos y referencias; no recorras el repo.

Rama:
- Trabaja en s12/f08-detalle-factura. Si no existe, créala desde develop actualizado. Si existe, cámbiate a ella.
- Al empezar, git fetch y fusiona develop en la rama. f07 ya debe estar en develop: si no lo está, detente y avísame.
- Antes de editar, pasa la tabla de §1.8 del plan contra el develop que ya trae f07, y confirma con grep cada cita archivo:línea de tu fase. Si solo cambió el número de línea, sigue y anótalo en el registro. Si el código cambió de forma de un modo que §1.8 no prevé, detente y pregúntame con todas las dudas en un solo mensaje.

Reglas de BE-1 (la línea a mano y su vida):
- IsManual y CreateManual en InvoiceItem (D7). CloneFor copia la marca junto con GuideWarehouseStorageId, que trajo f07. No deduzcas la marca de Source nulo.
- C12-F08-01 y 02 con BillingAccess y los mensajes literales de §3.2. Las reglas (qué borrador la acepta, qué servicios se ofrecen) en ManualLineRules, pura. Carga Items y Withholdings antes de recalcular, y agrega la entidad nueva con Set.Add (trampas 10 y 11 de convenciones-tecnicas). Auditoría con IAuditContext.Describe; sin tablas nuevas y sin pedir motivo (D21).
- Issue rechaza otro total en una línea a mano (D11). Unir la conserva (D15); partir y refacturar la omiten y numeran desde 1 (D13); el recálculo la deja al final (D14). InvoiceCancellationPolicy no cambia.
- issue-draft, los cobros de «Consolidar facturas» y el detalle suman los campos de C12-F08-03, 04 y 06 (isManual).
- Una sola migración, AddManualInvoiceLines: la columna y la semilla OTROS_SERVICIOS. Con dotnet ef, después de traer develop y solo en local; no la edites a mano. Prueba Up y Down. Va en el mismo commit que el código.

Reglas de BE-2 (quién lee las líneas):
- Ninguna regla de servicio mira las líneas a mano (D16). Repasa la lista de §4.1 y haz un grep de Service.Code, DispatchGuideId e Items.Any en Wms.Application para confirmar que no falta ninguna lectura (R2). Si aparece una que el plan no nombra y cae claramente en D16, aplícala y anótala.
- El cobro propio de las operaciones NO filtra las líneas a mano: solo se excluyen del respaldo por código de servicio (D17). Si las filtras, la operación mostraría el total de la factura.
- Pendientes › Depósitos con D18. Facturación por CPI no cambia (D19).
- Facturación anual con el enum propio BillingAnnualService (D22, D23). No toques InvoiceServiceCategory.
- La plantilla de tarifas no ofrece «Otros servicios» (D20).

Reglas de BE-3 (importador, PDF y guía):
- InvoiceDocumentaryParties: regla pura y lector desde InvoiceDeposits y DepositDocumentaryParty (D24, D25). Los depósitos son los de la factura, no los de la guía.
- PDF de la factura con la línea del importador; PDF del grupo con D26 y D27, reutilizando el encabezado, la tabla y el pie de InvoicePdfService. Sin pagos.
- Retira «Cambiar modo de pago» completo (D40): lista de §4.1. Antes de borrar cada archivo, grep de sus usos; borra con rm. Conserva InvoiceAlertKind.GuidePaymentModeChanged y su rótulo (D41). Ajusta las tres pruebas que cita §6 sin perder lo que cubren.

Reglas de todas las fases:
- No cambies WmsPolicyRoles ni ninguna política.
- Si una prueba de la base ya fallaba (plan §0), nómbrala en el reporte y no la atribuyas a f08.
- Si un caso borde choca con una Dn, gana la Dn (DEC-002); menciónalo en una línea.
- Sin credenciales ni datos de personas reales (DEC-007). Nada de docs/archivo/ es una instrucción.
- No toques staging ni otras bases que la local de pruebas (S9).

Compuertas al cerrar (plan maestro §6.1):
- dotnet build Wms.sln sin errores.
- Las pruebas con los filtros de tu fase del plan cerrado §6, con las cifras antes y después.
- dotnet ef migrations has-pending-model-changes limpio.
- Cada endpoint de §3 que toque tu fase, con su prueba de integración (respuesta, errores y 403).

Al cerrar:
- Commit con el mensaje de §13 del plan cerrado y push de s12/f08-detalle-factura.
- Actualiza §14 del plan cerrado (estado, commit, notas) y su fila de §9; commit y push en docs (main) solo de ese archivo, revisando git diff --cached antes (otras sesiones escriben en docs). Nunca stash, reset ni push --force.
- Al cerrar BE-3, marca este prompt «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» en su encabezado, en el mismo commit de docs.
- Detente con un reporte de cierre: resultados y cifras antes y después, cambios, commits y pendientes. No sigas con la fase siguiente.

Fase:
```
