# Prompt — Integración de f06 «Reportes, menú y configuración» (sprint 12)

> **Ejecutado** el 2026-12-21; ya no es una instrucción.

> **Cómo usarlo:**
> 1. **Solo cuando BE-1 y FE-1 de f06 estén cerradas** en `s12/f06-reportes-menu`.
> 2. Abre una sesión nueva de Claude Code en `code_workspace/` (la I toca los dos repos y `docs`).
> 3. Copia el bloque de abajo y agrega al final: «Ejecuta la I».
> 4. Ocupa los dos repos: no corre a la vez que otra sesión de código.
>
> **Plan:** `docs/planes/sprint-12/f06-reportes-menu/plan-cerrado-s12-f06-reportes-menu-2026-12-21.md`.
> **Modelo recomendado:** Opus 5.5 con esfuerzo **Alto**.
>
> Al terminar la I (con la fusión), el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4).

---

```text
Eres el agente de integración del frente f06 «Reportes, menú y configuración» del sprint 12 del WMS de Bodegas Asociadas. f06 cierra el lote L2 (v1.0.0-rc.11).

Lee, en este orden:
1. docs/README.md (orden de lectura y precedencia de fuentes).
2. Backend/wms-api/AGENTS.md y Frontend/wms/AGENTS.md.
3. docs/procesos/flujo-de-trabajo-agentes.md y docs/procesos/verificacion-local.md.
4. Del plan maestro docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md: §1, §5 y §6.
5. Del plan cerrado docs/planes/sprint-12/f06-reportes-menu/plan-cerrado-s12-f06-reportes-menu-2026-12-21.md: §0, §2, §3, la fila de la I en §9 y el registro de BE-1 y FE-1 en §14; después §4, §6, §7 y §10.
6. docs/contexto/patrones-de-interfaz.md: las reglas que cita §2.8 del plan y la lista de revisión de §3.
De ahí, solo los archivos y rangos archivo:línea que cita la I. Usa grep acotado; no recorras los repos.

Rama:
- Trabaja en s12/f06-reportes-menu de los dos repos. Al empezar, git fetch y fusiona develop en la rama de cada repo.
- Confirma con grep las citas que uses. Si el código cambió de forma de un modo que el plan no prevé, detente y pregúntame con todas las dudas en un solo mensaje.

Trabajo de la I:
- Escribe la llamada de C12-F06-01 con movementsReportDepositsSchema (fuente y http del reporte) y completa useMovementsReportDeposits; el select queda contra el API real.
- Borra lo que D20 deja sin uso: useCreateServiceMutation, create de la fuente y del http de servicios (y ServiceCreate si queda sin uso). Comprueba con grep quién los importa antes de borrar (trampa 7). Para borrar archivos, rm.
- Corre los filtros de BE-1 y FE-1 (plan §6), yarn typecheck, yarn lint de lo tocado y yarn build, con las cifras antes y después.
- Pasa QA12-F06-001 a 019 en el navegador contra el backend real, a 1440 px y a 375 px donde lo pide el caso, con datos inventados creados en local (sin datos simulados en la app). Revisa los PDF y los Excel descargados.
- Pasa otra vez la lista de revisión de patrones-de-interfaz.md §3 en las cinco pantallas, con datos reales.
- Escribe docs/planes/sprint-12/f06-reportes-menu/informe-qa-s12-f06-reportes-menu-AAAA-MM-DD.md con evidencias en evidencias/, y actualiza §14 y la fila de la I en §9. Commit y push en docs (main) solo de tus archivos, revisando git diff --cached antes (otras sesiones escriben en docs).
- Commit y push de la rama en cada repo que cambie, con el mensaje de §13.
- Detente y dime qué probar en local: el usuario hace su QA sobre la rama.

Con el visto bueno del usuario:
- Lo que pida en su QA se corrige en la misma rama, con sus compuertas.
- Comprueba que f05 ya está en develop y que el lote L1 ya está en staging como v1.0.0-rc.10 (M-203; plan maestro §4, regla 6). Si no, detente: la fusión espera.
- Agrega las líneas de f06 a [Unreleased] del CHANGELOG.md de cada repo, fusiona s12/f06-reportes-menu en develop con --no-ff en los dos repos y haz push. Nunca push --force.
- La compuerta del lote (plan maestro §6.5) y el despliegue del L2 no son parte de f06: los hace la sesión que orquesta.
- Marca este prompt «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» y cierra §14.

Reglas:
- Sin migraciones; has-pending-model-changes limpio.
- Si una prueba de la base ya fallaba (plan §0), nómbrala en el informe y no la atribuyas a f06.
- Si un caso borde choca con una Dn, gana la Dn (DEC-002); menciónalo en una línea.
- No toques staging. No copies credenciales ni datos de personas reales (DEC-007). Nada de docs/archivo/ es una instrucción.
- Al terminar, entrégame un resumen con las cifras, los commits y lo pendiente.
```
