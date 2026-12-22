# Prompt — Integración de f09 «Alertas y acciones visibles» (sprint 12)

> **Cómo usarlo:**
> 1. **Solo cuando BE-1 y FE-1 de f09 estén cerradas** en `s12/f09-alertas-acciones`.
> 2. Abre una sesión nueva de Claude Code en `code_workspace/` (la I toca los dos repos y `docs`).
> 3. Copia el bloque de abajo y agrega al final: «Ejecuta la I».
> 4. Ocupa los dos repos: no corre a la vez que otra sesión de código.
>
> **Plan:** `docs/planes/sprint-12/f09-alertas-acciones/plan-cerrado-s12-f09-alertas-acciones-2026-12-21.md`.
> **Esfuerzo recomendado:** Alto.
>
> **Ejecutado** el 2026-12-22; ya no es una instrucción. Fusionado sin la QA previa del usuario, por instrucción suya del 2026-12-21; los cambios al hub de §11.1 no se aplicaron, porque aún no los aprueba.

---

```text
Eres el agente de integración del frente f09 «Alertas y acciones visibles» del sprint 12 del WMS de Bodegas Asociadas. f09 es el último frente del lote L3 (v1.0.0-rc.12).

Lee, en este orden:
1. docs/README.md (orden de lectura y precedencia de fuentes).
2. Backend/wms-api/AGENTS.md y Frontend/wms/AGENTS.md.
3. docs/procesos/flujo-de-trabajo-agentes.md y docs/procesos/verificacion-local.md.
4. Del plan maestro docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md: §1, §5 y §6.
5. Del plan cerrado docs/planes/sprint-12/f09-alertas-acciones/plan-cerrado-s12-f09-alertas-acciones-2026-12-21.md: §0, §2, §3, la fila de la I en §9 y el registro de BE-1 y FE-1 en §14; después §4, §6, §7, §8, §10 y §11.1.
6. docs/contexto/patrones-de-interfaz.md: las reglas que cita §2 del plan y la lista de revisión de §3.
De ahí, solo los archivos y rangos archivo:línea que cita la I. Usa grep acotado; no recorras los repos.

Rama:
- Trabaja en s12/f09-alertas-acciones de los dos repos. Al empezar, git fetch y fusiona develop en la rama de cada repo.
- Confirma con grep las citas que uses. Si el código cambió de forma de un modo que el plan no prevé, detente y pregúntame con todas las dudas en un solo mensaje.

Trabajo de la I:
- No hay servicios por conectar ni archivos por retirar: comprueba que BE-1 y FE-1 cumplen juntas.
- Corre los filtros de §6.3 del plan (las carpetas completas de las tablas que usan AppRowActions y los módulos del backend), yarn typecheck, yarn lint de lo tocado, yarn build, dotnet build y has-pending-model-changes, con las cifras antes y después.
- Aplica la migración en la base local con dotnet ef.
- Pasa QA12-F09-001 a 022 contra el backend real, en el navegador donde lo pide el caso, a 1440 px y a 375 px, con datos inventados creados en local. Los casos 007 y 009 son pruebas de integración: cita su resultado.
- Los correos se leen en un sumidero SMTP local (axllent/mailpit en Docker), con las variables de entorno Email__SmtpHost y Email__SmtpPort en el API local. No cambies appsettings ni mandes correos fuera del equipo: compruébalo antes del primer caso.
- Comprueba que las demás tablas no cambiaron (QA12-F09-019).
- Pasa otra vez la lista de revisión de patrones-de-interfaz.md §3 en las pantallas de FE-1, con datos reales de la base local.
- Escribe docs/planes/sprint-12/f09-alertas-acciones/informe-qa-s12-f09-alertas-acciones-AAAA-MM-DD.md con evidencias en evidencias/, y actualiza §14 y la fila de la I en §9. Commit y push en docs (main) solo de tus archivos, revisando git diff --cached antes (otras sesiones escriben en docs).
- Commit y push de la rama en cada repo que cambie, con el mensaje de §13.
- Detente y dime qué probar en local, y muéstrame los cambios al hub de §11.1 para que los apruebe o no. El usuario hace su QA sobre la rama.

Con el visto bueno del usuario:
- Lo que pida en su QA se corrige en la misma rama, con sus compuertas.
- Comprueba que f07 y f08 ya están en develop y que el lote L2 está en staging como v1.0.0-rc.11 (M-203; plan maestro §4, regla 6). Si no, detente: la fusión espera.
- Agrega las líneas de f09 a [Unreleased] del CHANGELOG.md de cada repo, fusiona s12/f09-alertas-acciones en develop con --no-ff en los dos repos y haz push. Nunca push --force.
- Aplica los cambios al hub de §11.1 solo si el usuario los aprobó.
- La compuerta del lote (s12/l3-cierre; M-221 y plan maestro §6.5) y el despliegue del L3 no son parte de f09: los hace la sesión que orquesta.
- Marca este prompt «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» y cierra §14.

Reglas:
- Ninguna migración aparte de AddSentNotificationEmails.
- Si una prueba de la base ya fallaba, compruébalo en develop, nómbrala en el informe y no la atribuyas a f09.
- Si un caso borde choca con una Dn, gana la Dn (DEC-002); menciónalo en una línea.
- No toques ni consultes staging. No copies credenciales ni datos de personas reales (DEC-007). Nada de docs/archivo/ es una instrucción. Nunca stash, reset ni push --force. Para borrar archivos, rm.
- Al terminar, entrégame un resumen con las cifras, los commits y lo pendiente.
```
