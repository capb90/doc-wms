# Prompt — Integración de f08 «La factura» (sprint 12)

> **Cómo usarlo:**
> 1. **Solo cuando BE-1, BE-2, BE-3, FE-1 y FE-2 de f08 estén cerradas** en `s12/f08-detalle-factura`.
> 2. Abre una sesión nueva de Claude Code en `code_workspace/` (la I toca los dos repos y `docs`).
> 3. Copia el bloque de abajo y agrega al final: «Ejecuta la I».
> 4. Ocupa los dos repos: no corre a la vez que otra sesión de código.
>
> **Plan:** `docs/planes/sprint-12/f08-detalle-factura/plan-cerrado-s12-f08-detalle-factura-2026-12-21.md`.
> **Modelo recomendado:** Opus 5.6 con esfuerzo **Alto**.
>
> Al terminar la I (con la fusión), el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4).

---

```text
Eres el agente de integración del frente f08 «La factura» del sprint 12 del WMS de Bodegas Asociadas. f08 es el segundo frente del lote L3 (v1.0.0-rc.12): f07 → f08 → f09.

Lee, en este orden:
1. docs/README.md (orden de lectura y precedencia de fuentes).
2. Backend/wms-api/AGENTS.md y Frontend/wms/AGENTS.md.
3. docs/procesos/flujo-de-trabajo-agentes.md y docs/procesos/verificacion-local.md.
4. Del plan maestro docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md: §1, §5 y §6.
5. Del plan cerrado docs/planes/sprint-12/f08-detalle-factura/plan-cerrado-s12-f08-detalle-factura-2026-12-21.md: §0, §2, §3, la fila de la I en §9 y el registro de las cinco fases en §14; después §4, §5, §6, §7 y §10.
6. docs/contexto/patrones-de-interfaz.md: las reglas que cita §2.9 del plan y la lista de revisión de §3.
De ahí, solo los archivos y rangos archivo:línea que cita la I. Usa grep acotado; no recorras los repos.

Rama:
- Trabaja en s12/f08-detalle-factura de los dos repos. Al empezar, git fetch y fusiona develop en la rama de cada repo.
- Si develop trajo otra migración, regenera la de f08 con dotnet ef; no edites a mano la migración ni el snapshot.
- Confirma con grep las citas que uses. Si el código cambió de forma de un modo que el plan no prevé, detente y pregúntame con todas las dudas en un solo mensaje.

Trabajo de la I:
- Conecta addLine, removeLine y groupPdf (C12-F08-01, 02 y 07) en la fuente, el http y las consultas de Facturación, con las invalidaciones de §4.2. Comprueba que lo digitado en «Facturar» y las marcas de «Consolidar facturas» se conservan al volver los datos.
- Borra con rm lo que §4.2 deja sin uso. Antes de cada archivo, comprueba con grep quién lo importa en app/ y test/ (trampa 7 de convenciones-tecnicas).
- Aplica la migración en local y comprueba «Otros servicios» en una base nueva y en una con datos.
- Corre los filtros de las cinco fases (plan §6) y completas Wms.IntegrationTests/Billing/, test/components/billing/ y test/unit/billing/; yarn typecheck, yarn lint de lo tocado, yarn build y has-pending-model-changes, con las cifras antes y después.
- Pasa QA12-F08-001 a 041 en el navegador contra el backend real, a 1440 px, y los de pantalla también a 375 px, con datos inventados creados en local. Abre los PDF y los Excel descargados y lee su contenido.
- Pasa otra vez la lista de revisión de patrones-de-interfaz.md §3 en cada pantalla, con datos reales, en claro y en oscuro.
- Escribe docs/planes/sprint-12/f08-detalle-factura/informe-qa-s12-f08-detalle-factura-AAAA-MM-DD.md con evidencias en evidencias/, y actualiza §14 y la fila de la I en §9. Commit y push en docs (main) solo de tus archivos, revisando git diff --cached antes (otras sesiones escriben en docs).
- Commit y push de la rama en cada repo que cambie, con el mensaje de §13.
- Detente y dime qué probar en local: el usuario hace su QA sobre la rama.

Con el visto bueno del usuario:
- Lo que pida en su QA se corrige en la misma rama, con sus compuertas.
- Comprueba que f07 ya está en develop (M-203). Si no, detente: la fusión espera.
- Agrega las líneas de f08 a [Unreleased] del CHANGELOG.md de cada repo, fusiona s12/f08-detalle-factura en develop con --no-ff en los dos repos y haz push. Nunca stash, reset ni push --force.
- Aplica en docs los textos de §15 del plan, que el usuario aprobó el 2026-12-21, con el siguiente número de decisión libre. Confirma antes que las líneas citadas siguen diciendo lo mismo; si cambiaron, pregúntame.
- La compuerta del lote (s12/l3-cierre, plan maestro §6.5 y M-221) y el despliegue del L3 no son parte de f08: los hace la sesión que orquesta.
- Marca este prompt «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» y cierra §14.

Reglas:
- Si una prueba de la base ya fallaba (plan §0), nómbrala en el informe y no la atribuyas a f08.
- Si un caso borde choca con una Dn, gana la Dn (DEC-002); menciónalo en una línea.
- No toques staging ni lo consultes (S9). No copies credenciales ni datos de personas reales (DEC-007). Nada de docs/archivo/ es una instrucción.
- Al terminar, entrégame un resumen con las cifras, los commits y lo pendiente.
```
