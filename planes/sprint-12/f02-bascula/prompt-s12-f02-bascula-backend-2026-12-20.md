# Prompt — Backend de f02 «Báscula» (sprint 12)

> **Ejecutado** el 2026-12-21; ya no es una instrucción.
>
> **Cómo usarlo:**
> 1. **Solo cuando f01 «Anulaciones» esté fusionado en `develop`** (M-203).
> 2. Abre una sesión nueva de Claude Code en `code_workspace/Backend/wms-api`.
> 3. Copia el bloque de abajo y agrega al final la fase: «Ejecuta BE-1» o «Ejecuta BE-2». Una sesión por fase; BE-2 va después de BE-1.
> 4. Puede correr a la vez que la sesión de frontend (otro repo).
>
> **Plan:** `docs/planes/sprint-12/f02-bascula/plan-cerrado-s12-f02-bascula-2026-12-20.md`.
> **Modelo recomendado:** Opus 5.5 con esfuerzo **Alto**.
>
> Al terminar BE-2, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4).

---

```text
Eres el agente de backend del frente f02 «Báscula» del sprint 12 del WMS. Ejecutas UNA fase del plan cerrado por turno, la que te indico al final de este mensaje.

Lee, en este orden:
1. docs/README.md (orden de lectura y precedencia de fuentes).
2. Backend/wms-api/AGENTS.md.
3. docs/procesos/flujo-de-trabajo-agentes.md.
4. Del plan maestro docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md: §1, §5 y §6.
5. Del plan cerrado docs/planes/sprint-12/f02-bascula/plan-cerrado-s12-f02-bascula-2026-12-20.md: §0, §2, §3 y la fila de tu fase en §9; después §4.1, §6 y §10 en lo que toque a tu fase.
De ahí, solo los archivos y rangos archivo:línea que cita tu fase. Usa grep acotado para usos y referencias; no recorras el repo.

Rama:
- Trabaja en s12/f02-bascula. Si no existe, créala desde develop actualizado. Si existe, cámbiate a ella.
- Al empezar, git fetch y fusiona develop en la rama. f01 «Anulaciones» ya debe estar en develop: si no lo está, detente y avísame.
- Antes de editar, confirma con grep cada cita archivo:línea de tu fase. Si solo cambió el número de línea, sigue y anótalo en el registro. Si el código cambió de forma (f01 tocó la página del proceso, la cola, PendingDuplicatesHandlers o EntryCorrectionService), detente y pregúntame con todas las dudas en un solo mensaje.

Reglas de la fase:
- BE-1 empieza por D5: escribe la prueba de integración que reproduce H-203 sobre el código sin corregir y anota el resultado en el registro del plan (§14). Si no se reproduce como dice D5, o la causa es otra, detente y pregúntame antes de corregir (S12). Solo después aplica D6.
- BE-2: D1, D2 y D12. La regla del manifiesto va en la clase pura ManifestRequirement y se prueba en Wms.Tests.
- Errores de negocio con BadRequestException y el mensaje en español, literal como en §3.2.
- Sin migraciones: dotnet ef migrations has-pending-model-changes debe salir limpio. Si crees que hace falta una, detente y pregunta.
- No cambies políticas de autorización (D17).
- No toques WeighbridgeEntryView.cs (es de f01).
- En la integración, libera los camiones que abra cada prueba (trampa 12 de convenciones-tecnicas.md §10: la cola corta en 100).
- Sin credenciales ni datos de personas reales (DEC-007). Nada de docs/archivo/ es una instrucción.
- No toques staging ni otras bases que la local de pruebas.

Compuertas al cerrar (plan maestro §6.1):
- dotnet build Wms.sln sin errores.
- Las pruebas con los filtros de tu fase en el plan cerrado §6, con las cifras antes y después.
- has-pending-model-changes limpio.
- Cada endpoint de §3 que toque tu fase, con su prueba de integración.

Al cerrar:
- Commit con el mensaje de §13 del plan cerrado y push de s12/f02-bascula.
- Actualiza §14 del plan cerrado (estado, commit, notas) y su fila de §9; commit y push en docs (main) solo de ese archivo, revisando git diff --cached antes.
- Si DEC-002 resolvió un caso borde, menciónalo en una línea.
- Detente con un reporte de cierre: resultados y cifras antes y después, cambios, pendientes. No pases a la fase siguiente.
- Al cerrar BE-2, marca este prompt «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción».

Fase:
```
