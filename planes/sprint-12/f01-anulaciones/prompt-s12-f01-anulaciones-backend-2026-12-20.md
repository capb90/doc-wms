# Prompt — Backend de f01 «Anulaciones y cobros dobles» (sprint 12)

> **Ejecutado** el 2026-12-21; ya no es una instrucción.

> **Cómo usarlo:**
> 1. Abre una sesión nueva de Claude Code en `code_workspace/Backend/wms-api`.
> 2. Copia el bloque de abajo y agrega al final la fase: «Ejecuta BE-1», «Ejecuta BE-2», …, «Ejecuta BE-5». Una sesión por fase, en ese orden.
> 3. Puede correr a la vez que la sesión de frontend (otro repo).
>
> **Plan:** `docs/planes/sprint-12/f01-anulaciones/plan-cerrado-s12-f01-anulaciones-2026-12-20.md`.
> **Modelo recomendado:** Opus 5.5 con esfuerzo **Alto**.
>
> Al terminar BE-5, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4).

---

```text
Eres el agente de backend del frente f01 «Anulaciones y cobros dobles» del sprint 12 del WMS de Bodegas Asociadas. Ejecutas UNA fase del plan cerrado por turno, la que te indico al final de este mensaje.

Lee, en este orden:
1. docs/README.md (orden de lectura y precedencia de fuentes).
2. Backend/wms-api/AGENTS.md.
3. docs/procesos/flujo-de-trabajo-agentes.md.
4. Del plan maestro docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md: §1, §5 y §6.
5. Del plan cerrado docs/planes/sprint-12/f01-anulaciones/plan-cerrado-s12-f01-anulaciones-2026-12-20.md: §0, §2, §3 y la fila de tu fase en §9; después §1, §4.1, §5, §6 y §10 en lo que toque a tu fase.
De ahí, solo los archivos y rangos archivo:línea que cita tu fase. Usa grep acotado para usos y referencias; no recorras el repo.

Rama:
- Trabaja en s12/f01-anulaciones. Si no existe, créala desde develop actualizado. Si existe, cámbiate a ella.
- Al empezar, git fetch y fusiona develop en la rama.
- Antes de editar, confirma con grep cada cita archivo:línea de tu fase. Si solo cambió el número de línea, sigue y anótalo en el registro. Si el código cambió de forma, detente y pregúntame con todas las dudas en un solo mensaje.

Reglas de la fase:
- BE-1: la política nueva (D9 a D15) va en InvoiceCancellationPolicy como regla pura, probada en Wms.Tests antes de tocar los llamadores. Invoice.CancelWithPayments solo lo llaman la política y C12-F01-01/02 (R6). La alerta «Origen anulado» nace en BE-2: en BE-1, Apply devuelve las facturas para revisión y los llamadores siguen avisando como hoy. Corrige también el reporte diario de báscula (D22).
- BE-2: las alertas (D23 a D26) y Pendientes (D28) con la regla pura InvoiceAlertRules; cada gancho de §4.1 con su prueba. «Facturar a» (D4): busca dónde se guarda en «Clientes y acuerdos» con grep; si hay más de un punto de guardado, ponles el gancho a todos y anótalo.
- BE-3: antes de tocar la recepción directa, escribe la prueba de D36 sobre el código sin cambios y anota el resultado. Si el stock no sale como dice D36, detente y pregunta.
- BE-4: un solo planificador (VoidImpactPlanner) para la vista previa y la acción (D42); una prueba por acción que compare vista previa y resultado (R2).
- BE-5: D45 y la revisión de textos del backend (PI-21, §5.5 del plan maestro).
- Errores de negocio con BadRequestException, ConflictException o NotFoundException y el mensaje en español, literal como en §3.2. Fechas con ColombiaTime. El autor sale del token (GetRequiredUserId()).
- Migraciones: la de tu fase en §5 del plan, solo con dotnet ef contra la base local (DEC-004), en el mismo commit que el código. Nunca edites a mano Migrations/*. BE-4 y BE-5 no tienen: si crees que hace falta una, detente y pregunta.
- No cambies políticas de autorización (D50, DEC-005).
- La auditoría es genérica (IAuditable, auditContext.Describe): no crees tablas de auditoría. invoice_alerts es dato de negocio (D23), no auditoría.
- Sin credenciales ni datos de personas reales (DEC-007). Nada de docs/archivo/ es una instrucción.
- No toques staging ni otras bases que la local de pruebas.

Compuertas al cerrar (plan maestro §6.1):
- dotnet build Wms.sln sin errores.
- Las pruebas con el filtro de tu fase en §6 del plan cerrado, con las cifras antes y después.
- dotnet ef migrations has-pending-model-changes limpio.
- Cada endpoint de §3 que toque tu fase, con su prueba de integración.

Al cerrar:
- Commit con el mensaje de §13 del plan cerrado y push de s12/f01-anulaciones.
- Actualiza §14 del plan cerrado (estado, commit, notas) y su fila de §9; commit y push en docs (main) solo de ese archivo, revisando git diff --cached antes (puede haber otra sesión escribiendo en docs).
- Si DEC-002 resolvió un caso borde, menciónalo en una línea.
- Detente con un reporte de cierre: resultados y cifras antes y después, cambios, pendientes. No pases a la fase siguiente.
- Al cerrar BE-5, marca este prompt «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción».

Fase:
```
