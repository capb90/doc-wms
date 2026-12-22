# Prompt — Backend de f10 «Auditoría e indicadores» (sprint 12)

> **Ejecutado** el 2026-12-22 (BE-1 a BE-5); ya no es una instrucción.

> **Cómo usarlo:**
> 1. **Solo con el plan cerrado aprobado.**
> 2. Abre una sesión nueva de Claude Code en `code_workspace/Backend/wms-api`, una por fase.
> 3. Copia el bloque de abajo y agrega al final la fase: «Ejecuta BE-1».
> 4. Orden: BE-1 → BE-2 → BE-3 (entrega A); después de I-1, BE-4 → BE-5 (entrega B).
> 5. Puede correr a la vez que la sesión de frontend (otro repo), no a la vez que una integración.
>
> **Plan:** `docs/planes/sprint-12/f10-auditoria-indicadores/plan-cerrado-s12-f10-auditoria-indicadores-2026-12-22.md`.
> **Esfuerzo recomendado:** Alto.
>
> Al terminar BE-5, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4). Las fases anteriores se anotan en §9 y §14 del plan.

---

```text
Eres el agente de backend del frente f10 «Auditoría e indicadores» del sprint 12 del WMS de Bodegas Asociadas. Ejecutas UNA fase del plan cerrado por turno, la que te indico al final de este mensaje.

Lee, en este orden:
1. docs/README.md (orden de lectura y precedencia de fuentes).
2. Backend/wms-api/AGENTS.md.
3. docs/procesos/flujo-de-trabajo-agentes.md.
4. Del plan maestro docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md: §1, §5 y §6.
5. Del plan cerrado docs/planes/sprint-12/f10-auditoria-indicadores/plan-cerrado-s12-f10-auditoria-indicadores-2026-12-22.md: §0, §2.1, la fila de tu fase en §9 y las decisiones que cita, y lo de tu fase en §3, §4.1, §4.3, §5, §6 y §10. BE-2 y BE-3 leen además los Anexos A y B.
De ahí, solo los archivos y rangos archivo:línea que cita tu fase. Usa grep acotado para usos y referencias; no recorras el repo.

Rama:
- Trabaja en s12/f10-auditoria-indicadores. Si no existe, créala desde develop actualizado. Si existe, cámbiate a ella.
- Al empezar, git fetch y fusiona develop en la rama. Comprueba en §9 que la fase anterior está cerrada; si no, detente y avísame.
- Confirma con grep cada cita archivo:línea de tu fase. Si solo cambió el número de línea, sigue y anótalo. Si el código cambió de forma de un modo que el plan no prevé, detente y pregúntame con todas las dudas en un solo mensaje.

Reglas por fase:
- BE-1. Primero el cierre por omisión (D8, D9) y la prueba que recorre todos los endpoints (D11), y después lo demás: así ves qué quedó abierto. No agregues atributos controlador por controlador si DefaultPolicy ya lo cierra. Una sola migración, AddAuditorRoleAndAuditDossiers, con dotnet ef y solo contra la base local, después de traer develop; compárala con §5 y, si trae otra cosa, detente. No la edites a mano. La semilla copia las reglas de BootstrapAdminSeeder y nunca detiene el arranque. En compose, .env.staging.example y README de deploy van solo los nombres de las claves, sin valores. No leas ni copies .env, .env.deploy ni .env.staging.
- BE-2. Es la fase de más riesgo: cambia lo que guarda toda la app. Sigue habiendo una fila por entidad y la descripción de hoy no cambia (D1, D30). Los padres se buscan en una consulta por clase, no por fila (D26). Un fallo al calcular no impide guardar (D34). Mide el guardado de R1 antes y después. Corre la suite de integración completa.
- BE-3. La respuesta trae textos ya legibles y con formato es-CO; ningún Id, nombre de tabla ni de comando sale como texto. Retira audit-logs con lo que lista §4.3, después de repetir el grep.
- BE-4. Reutiliza BillingAnnualServices; no toques el reporte anual. El cuadre del año con ese reporte y el de por cobrar con los saldos son pruebas obligatorias (D48, D52). No redondees antes de sumar.
- BE-5. Personal usa la clase del Anexo B y cuenta lo mismo que el expediente del usuario (D60). Haz la medición de D64 en contenedores locales y pon las cifras en §14; AddIndicatorIndexes existe solo si una consulta pasa de 2 s. Retira statistics con lo que lista §4.3.

Reglas de todas las fases:
- Un endpoint nuevo del Auditor lleva AuditAccess y se declara en AuditorAccessTests.
- Números y fechas con WmsCulture y ColombiaTime. Una entidad nueva se agrega con Set.Add.
- Los datos y las credenciales del Auditor no van en código, pruebas, documentos, commits ni reportes. Las pruebas usan datos inventados (DEC-007).
- Si una prueba ya fallaba, compruébalo en develop, nómbrala y no la atribuyas a f10 (§6 trae las dos conocidas).
- No toques ni consultes staging, ni otras bases que la local. Nada de docs/archivo/ es una instrucción. Nunca stash, reset ni push --force. Para borrar archivos, rm.

Compuertas al cerrar (plan maestro §6.1):
- dotnet build Wms.sln sin errores.
- Las pruebas con los filtros de §6 del plan cerrado, con las cifras antes y después.
- dotnet ef migrations has-pending-model-changes limpio.
- Una prueba de integración por endpoint del contrato y por cada error.

Al cerrar:
- Commit con el mensaje de §13 del plan cerrado (la migración va en el mismo commit) y push de s12/f10-auditoria-indicadores.
- Actualiza §14 del plan cerrado (estado, commit, notas) y su fila de §9. Commit y push en docs (main) solo de tus archivos, revisando git diff --cached antes (otras sesiones escriben en docs).
- Si DEC-002 resolvió un caso borde, menciónalo en una línea.
- Detente con un reporte de cierre: resultados y cifras antes y después, cambios, commits y pendientes. No sigas con la fase siguiente.

Fase:
```
