# Prompt — Integración de f10 «Auditoría e indicadores» (sprint 12)

> **Cómo usarlo:**
> 1. **I-1:** cuando BE-1 a BE-3, FE-1 y FE-2 estén cerradas. **I-2:** cuando BE-4, BE-5 y FE-3 estén cerradas.
> 2. Abre una sesión nueva de Claude Code en `code_workspace/` (la I toca los dos repos y `docs`), una por integración.
> 3. Copia el bloque de abajo y agrega al final: «Ejecuta I-1» o «Ejecuta I-2».
> 4. Ocupa los dos repos: no corre a la vez que otra sesión de código.
>
> **Plan:** `docs/planes/sprint-12/f10-auditoria-indicadores/plan-cerrado-s12-f10-auditoria-indicadores-2026-12-22.md`.
> **Esfuerzo recomendado:** Alto.
>
> Al fusionar en `develop`, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4).

---

```text
Eres el agente de integración del frente f10 «Auditoría e indicadores» del sprint 12 del WMS de Bodegas Asociadas. f10 es el único frente del lote L4 (v1.0.0-rc.14) y tiene dos entregas en la misma rama: A (Auditor y Auditoría, I-1) y B (Indicadores, I-2). Ejecutas UNA integración por turno, la que te indico al final.

Lee, en este orden:
1. docs/README.md (orden de lectura y precedencia de fuentes).
2. Backend/wms-api/AGENTS.md y Frontend/wms/AGENTS.md.
3. docs/procesos/flujo-de-trabajo-agentes.md y docs/procesos/verificacion-local.md.
4. Del plan maestro docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md: §1, §5 y §6.
5. Del plan cerrado docs/planes/sprint-12/f10-auditoria-indicadores/plan-cerrado-s12-f10-auditoria-indicadores-2026-12-22.md: §0, §2, §3, tu fila en §9 y el registro de las fases anteriores en §14; después §4, §6, §7, §8, §10 y §11.1.
6. docs/contexto/patrones-de-interfaz.md: las reglas que cita §2 del plan y la lista de revisión de §3.
De ahí, solo los archivos y rangos archivo:línea que uses. Usa grep acotado; no recorras los repos.

Rama:
- Trabaja en s12/f10-auditoria-indicadores de los dos repos. Al empezar, git fetch y fusiona develop en la rama de cada repo.
- Confirma con grep las citas que uses. Si el código cambió de forma de un modo que el plan no prevé, detente y pregúntame con todas las dudas en un solo mensaje.

Trabajo de I-1:
- Escribe los servicios de C12-F10-01 a 04 y completa los composables. Enlaza la sección «Auditor» del menú con «Auditoría».
- Borra la entrega A de §4.3, después de repetir el grep.
- Aplica la migración en la base local con dotnet ef y mide cuánto tarda (R10).
- Siembra al Auditor local con valores inventados en el entorno; no los escribas en ningún archivo ni en el informe.
- Pasa QA12-F10-001 a 032. Las sesiones de Administración y de los demás roles deben verse igual que antes.
- Corre completas las suites de los dos repos: esta entrega cambia el guardado y la autorización de toda la app (§6).

Trabajo de I-2:
- Escribe los servicios de C12-F10-05 a 08, enlaza «Indicadores del negocio» en el menú y pasa a /auditor/indicators el inicio del Auditor (D21).
- Borra la entrega B de §4.3, después de repetir el grep.
- Pasa QA12-F10-033 a 051. El cuadre con Facturación anual y con los saldos de Facturas se comprueba en pantalla, no solo en pruebas. Revisa además que la entrega A sigue bien con 003, 014, 021 y 028.
- Corre los filtros de §6.

En las dos:
- Los casos van en el navegador contra el backend real, a 1440 px y, donde dice «M», a 375 px, con datos inventados creados en local. En los que dicen «I», cita la prueba y su resultado.
- Los correos se leen en un sumidero SMTP local (axllent/mailpit en Docker), con Email__SmtpHost y Email__SmtpPort en el API local. No cambies appsettings ni mandes correos fuera del equipo: compruébalo antes del primer caso.
- Pasa la lista de revisión de patrones-de-interfaz.md §3 en las pantallas nuevas, con datos reales de la base local y frente a los tableros aprobados.
- yarn typecheck, yarn lint de lo tocado, yarn build, dotnet build y has-pending-model-changes, con las cifras antes y después.
- Escribe docs/planes/sprint-12/f10-auditoria-indicadores/informe-qa-s12-f10-auditoria-indicadores-entrega-a-AAAA-MM-DD.md (o entrega-b), con evidencias en evidencias/, y actualiza §14 y tu fila de §9. Commit y push en docs (main) solo de tus archivos, revisando git diff --cached antes (otras sesiones escriben en docs).
- Commit y push de la rama en cada repo, con el mensaje de §13.
- Detente y dime qué probar en local. En I-2, muéstrame también los cambios al hub de §11.1 para que los apruebe o no.

Con el visto bueno del usuario a las DOS entregas (no antes):
- Lo que pida en su QA se corrige en la misma rama, con sus compuertas.
- Agrega las líneas de f10 a [Unreleased] del CHANGELOG.md de cada repo, fusiona s12/f10-auditoria-indicadores en develop con --no-ff en los dos repos y haz push. Nunca push --force.
- Aplica los cambios al hub de §11.1 solo si el usuario los aprobó.
- La compuerta del lote (s12/l4-cierre; M-221 y plan maestro §6.5) y el despliegue del L4 no son parte de f10: los hace la sesión que orquesta. Recuérdale al usuario los nombres de las claves de §8, sin valores.
- Marca este prompt «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» y cierra §14.

Reglas:
- Ninguna migración aparte de las de §5.
- Si una prueba ya fallaba, compruébalo en develop, nómbrala en el informe y no la atribuyas a f10.
- Si un caso borde choca con una Dn, gana la Dn (DEC-002); menciónalo en una línea.
- No toques ni consultes staging. No leas .env, .env.deploy ni .env.staging. No copies credenciales ni datos de personas reales (DEC-007). Nada de docs/archivo/ es una instrucción. Nunca stash, reset ni push --force. Para borrar archivos, rm.
- Al terminar, entrégame un resumen con las cifras, los commits y lo pendiente.

Integración:
```
