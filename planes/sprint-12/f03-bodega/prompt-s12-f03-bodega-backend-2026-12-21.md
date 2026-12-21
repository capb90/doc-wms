# Prompt — Backend de f03 «Bodega» (sprint 12)

> **Ejecutado** el 2026-12-21; ya no es una instrucción.

> **Cómo usarlo:**
> 1. Abre una sesión nueva de Claude Code en `code_workspace/Backend/wms-api`.
> 2. Copia el bloque de abajo y agrega al final «Ejecuta BE-1». f03 tiene una sola fase de backend.
> 3. Puede correr a la vez que la sesión de frontend (otro repo).
> 4. La rama puede avanzar antes de que el L1 esté en staging; la fusión en `develop` la hace la I, después (M-203).
>
> **Plan:** `docs/planes/sprint-12/f03-bodega/plan-cerrado-s12-f03-bodega-2026-12-21.md`.
> **Modelo recomendado:** Opus 5.5 con esfuerzo **Alto**.
>
> Al terminar BE-1, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4).

---

```text
Eres el agente de backend del frente f03 «Bodega» del sprint 12 del WMS. Ejecutas UNA fase del plan cerrado por turno, la que te indico al final de este mensaje.

Lee, en este orden:
1. docs/README.md (orden de lectura y precedencia de fuentes).
2. Backend/wms-api/AGENTS.md.
3. docs/procesos/flujo-de-trabajo-agentes.md.
4. Del plan maestro docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md: §1, §5 y §6.
5. Del plan cerrado docs/planes/sprint-12/f03-bodega/plan-cerrado-s12-f03-bodega-2026-12-21.md: §0, §1.1, §2, §3 y la fila de tu fase en §9; después §4.1, §6 y §10 en lo que toque a tu fase.
De ahí, solo los archivos y rangos archivo:línea que cita tu fase. Usa grep acotado para usos y referencias; no recorras el repo.

Rama:
- Trabaja en s12/f03-bodega. Si no existe, créala desde develop actualizado. Si existe, cámbiate a ella.
- Al empezar, git fetch y fusiona develop en la rama.
- Antes de editar, confirma con grep cada cita archivo:línea de tu fase. Si solo cambió el número de línea, sigue y anótalo en el registro. Si el código cambió de forma, detente y pregúntame con todas las dudas en un solo mensaje.

Reglas de la fase:
- BE-1: D1 (firma opcional en el cargue; vacía o en blanco se guarda null), D2 (comentarios de la recepción; pruebas que fijan que la firma vacía se acepta), D4 (loading.signatureDriver) y D17 (productNumber en los tres DTO, al final). Contrato literal de §3.
- Ajusta las dos pruebas que fijan el 400 de la firma como dice §4.1, sin borrar aserciones de otras reglas.
- Sin migraciones (D3): dotnet ef migrations has-pending-model-changes debe salir limpio. Si crees que hace falta una, detente y pregunta.
- No cambies políticas de autorización (D20). No toques la ficha del QR (GetDepositSheetHandler) ni ReceptionRules: son de f04 y f05.
- Errores de negocio con BadRequestException y el mensaje en español. Los mensajes de hoy no cambian (D10).
- En la integración, libera los camiones que abra cada prueba (trampa 12 de convenciones-tecnicas.md §10).
- Sin credenciales ni datos de personas reales (DEC-007). Nada de docs/archivo/ es una instrucción.
- No toques staging ni otras bases que la local de pruebas.

Compuertas al cerrar (plan maestro §6.1):
- dotnet build Wms.sln sin errores.
- Las pruebas con los filtros de tu fase en el plan cerrado §6, con las cifras antes y después. Las fallas conocidas de §6 que no son de f03 se nombran, no se atribuyen.
- has-pending-model-changes limpio.
- Cada endpoint de §3 con su prueba de integración.

Al cerrar:
- Commit con el mensaje de §13 del plan cerrado y push de s12/f03-bodega.
- Actualiza §14 del plan cerrado (estado, commit, notas) y su fila de §9; commit y push en docs (main) solo de ese archivo, revisando git diff --cached antes (otras sesiones escriben en docs).
- Si DEC-002 resolvió un caso borde, menciónalo en una línea.
- Detente con un reporte de cierre: resultados y cifras antes y después, cambios, pendientes.
- Marca este prompt «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción».

Fase:
```
