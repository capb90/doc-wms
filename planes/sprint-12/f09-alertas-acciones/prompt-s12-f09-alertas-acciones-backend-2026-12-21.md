# Prompt — Backend de f09 «Alertas y acciones visibles» (sprint 12)

> **Ejecutado** el 2026-12-22; ya no es una instrucción.

> **Cómo usarlo:**
> 1. **Solo cuando f08 «Detalle de la factura» esté fusionado en `develop`** (f07 → f08 → f09; M-203).
> 2. Abre una sesión nueva de Claude Code en `code_workspace/Backend/wms-api`.
> 3. Copia el bloque de abajo y agrega al final: «Ejecuta BE-1». f09 tiene una sola fase de backend.
> 4. Puede correr a la vez que la sesión de frontend (otro repo).
>
> **Plan:** `docs/planes/sprint-12/f09-alertas-acciones/plan-cerrado-s12-f09-alertas-acciones-2026-12-21.md`.
> **Esfuerzo recomendado:** Alto.
>
> Al terminar BE-1, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4).

---

```text
Eres el agente de backend del frente f09 «Alertas y acciones visibles» del sprint 12 del WMS de Bodegas Asociadas. Ejecutas UNA fase del plan cerrado por turno, la que te indico al final de este mensaje.

Lee, en este orden:
1. docs/README.md (orden de lectura y precedencia de fuentes).
2. Backend/wms-api/AGENTS.md.
3. docs/procesos/flujo-de-trabajo-agentes.md.
4. Del plan maestro docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md: §1, §5 y §6.
5. Del plan cerrado docs/planes/sprint-12/f09-alertas-acciones/plan-cerrado-s12-f09-alertas-acciones-2026-12-21.md: §0, §2, §3 y la fila de tu fase en §9; después §1.1 a §1.3, §1.7, §4.1, §5, §6.1, §8 y §10 en lo que toque a tu fase.
De ahí, solo los archivos y rangos archivo:línea que cita tu fase. Usa grep acotado para usos y referencias; no recorras el repo.

Rama:
- Trabaja en s12/f09-alertas-acciones. Si no existe, créala desde develop actualizado. Si existe, cámbiate a ella.
- Al empezar, git fetch y fusiona develop en la rama. f07 y f08 ya deben estar en develop: si f08 no lo está, detente y avísame.
- Pasa la tabla de §1.7 y confirma con grep cada cita archivo:línea de tu fase. Si solo cambió el número de línea, sigue y anótalo en el registro. Si el código cambió de forma de un modo que el plan no prevé, detente y pregúntame con todas las dudas en un solo mensaje.

Reglas de la fase (BE-1):
- El correo único se decide en NotificationOrchestrator: reservar la fila, enviar y borrar la reserva si el correo no salió, también ante una excepción o una cancelación (D8). La reserva es INSERT … ON CONFLICT DO NOTHING, sin transacción abierta durante el envío (D9).
- Solo queda registrado lo que el servidor SMTP aceptó (D1, D12). Un SMTP sin configurar cuenta como no enviado.
- Clave de Bodega: el Id de la entrada o de la salida, no el reloj ni el tipo de reloj (D6). Clave de la semana: su lunes, desde trmDate (D7).
- Las notificaciones de la app no cambian: amarillo y rojo en Bodega, y una por depósito en «Semana sin tasa». warehouse_delay_alerts, DelayAlertPlanner y los umbrales no se tocan.
- Los demás avisos no fijan NotificationContent.Email y se comportan como hoy (D10).
- El correo de la semana va sin «Entidad Relacionada» ni «ID» (D13).
- No cambies WmsPolicyRoles, destinatarios ni roles de los tipos (D29).
- Una sola migración, AddSentNotificationEmails, con dotnet ef y solo contra la base local, después de traer develop. Revisa su contenido contra §5: en notification_types solo pueden cambiar name y event de WarehouseDelay. Si sale otra cosa, detente. No la edites a mano.
- Las pruebas de la semana sin tasa comparten base: usa fechas propias en cada una. Si haces fallar el correo con FailSubjectPrefix, restáuralo al terminar.
- Si una prueba de la base ya fallaba, compruébalo en develop, nómbrala en el reporte y no la atribuyas a f09.
- Sin credenciales ni datos de personas reales (DEC-007). Nada de docs/archivo/ es una instrucción.
- No toques staging ni otras bases que la local. Nunca stash, reset ni push --force. Para borrar archivos, rm.

Compuertas al cerrar (plan maestro §6.1):
- dotnet build Wms.sln sin errores.
- Las pruebas con los filtros de §6.1 del plan cerrado, con las cifras antes y después.
- dotnet ef migrations has-pending-model-changes limpio.
- Pruebas de: amarillo sin correo, rojo una vez, reloj reiniciado, transición, dos ejecuciones a la vez, correo fallido, una semana con varios depósitos y otra semana.

Al cerrar:
- Commit con el mensaje de §13 del plan cerrado (la migración va en el mismo commit) y push de s12/f09-alertas-acciones.
- Actualiza §14 del plan cerrado (estado, commit, notas) y su fila de §9; marca este prompt «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción». Commit y push en docs (main) solo de esos dos archivos, revisando git diff --cached antes (otras sesiones escriben en docs).
- Si DEC-002 resolvió un caso borde, menciónalo en una línea.
- Detente con un reporte de cierre: resultados y cifras antes y después, cambios, commits y pendientes.

Fase:
```
