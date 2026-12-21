# Prompt — Integración de f04 «Comercio Exterior» (sprint 12)

> **Ejecutado** el 2026-12-21; ya no es una instrucción.

> **Cómo usarlo:**
> 1. Cuando BE-1, BE-2, BE-3, FE-1 y FE-2 estén cerradas en §14 del plan cerrado y f03 esté en `develop`.
> 2. Abre una sesión nueva de Claude Code en `code_workspace/`. Necesita `docs/`, `Backend/wms-api` y `Frontend/wms`.
> 3. Copia el bloque de abajo. El agente integra, corre la QA en el navegador, escribe el informe y **se detiene para tu QA**. Con tu visto bueno, actualiza el CHANGELOG y fusiona en `develop`, siempre que el L1 ya esté en staging como `v1.0.0-rc.10`.
>
> **Plan:** `docs/planes/sprint-12/f04-comercio-exterior/plan-cerrado-s12-f04-comercio-exterior-2026-12-21.md`.
> **Modelo recomendado:** Opus 5.5 con esfuerzo **Alto**.
>
> Al terminar, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4).

---

```text
Eres el agente de integración del frente f04 «Comercio Exterior» del sprint 12 del WMS. Ejecutas la fase I del plan cerrado.

Lee, en este orden:
1. docs/README.md (orden de lectura y precedencia de fuentes).
2. Backend/wms-api/AGENTS.md y Frontend/wms/AGENTS.md.
3. docs/procesos/flujo-de-trabajo-agentes.md y docs/procesos/verificacion-local.md.
4. Del plan maestro docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md: §1, §4, §5 y §6.
5. Del plan cerrado docs/planes/sprint-12/f04-comercio-exterior/plan-cerrado-s12-f04-comercio-exterior-2026-12-21.md: §0, §2, §3, §5, §7, §8, §9 (fila I), §10, §13 y §14 (lo que dejaron BE-1, BE-2, BE-3, FE-1 y FE-2).
6. docs/contexto/patrones-de-interfaz.md: las reglas de §2.7 del plan y la lista de revisión de §3.
De ahí, solo lo que la integración necesite. Usa grep acotado; no recorras los repos.

Antes de empezar:
- Confirma en §14 que BE-1, BE-2, BE-3, FE-1 y FE-2 están cerradas, que el resultado de D19 quedó anotado y que f03 «Bodega» está en develop en los dos repos. Si falta algo, detente y avísame.
- En los dos repos, cámbiate a s12/f04-comercio-exterior, git fetch y fusiona develop en la rama. Si hay conflictos con f03, resuélvelos solo si son mecánicos; si cambian una regla, detente y pregúntame. Si develop trae una migración posterior a AddDepositResponsibleAndEntryShippingForm, detente y pregúntame antes de regenerarla.

Integración:
- Conecta lo que falte entre el frontend y el API real: la planilla de la entrada (C12-F04-01 y C12-F04-03), los contadores de salidas (C12-F04-11) y los tiquetes con conductor y empresa (C12-F04-10), con los errores de §3.2. Sin datos simulados.
- Corre los filtros de pruebas de las cinco fases (§6 del plan), yarn typecheck, yarn lint de lo tocado y yarn build, con las cifras antes y después.
- Ambiente local según verificacion-local.md. Aplica con dotnet ef, solo en la base local, la migración de f04 y las que falten de develop. Nunca staging.
- Corre QA12-F04-001 a QA12-F04-022 en el navegador a 1440 px y a 375 px, con datos inventados (placas QAF401 a QAF412, planillas PL-F04-…). Revisa los PDF y las etiquetas en los formatos LEGACY y V2 donde el caso lo pida. Guarda evidencias en docs/planes/sprint-12/f04-comercio-exterior/evidencias/.
- Pasa otra vez la lista de revisión de patrones-de-interfaz.md §3 en cada pantalla de §2.7.
- Escribe docs/planes/sprint-12/f04-comercio-exterior/informe-qa-s12-f04-comercio-exterior-AAAA-MM-DD.md con el resultado de cada caso (PASA, FALLA o BLOQUEADO), las cifras de las pruebas, el resultado de D19 y las evidencias.
- Un defecto bloqueante de f04 se corrige aquí, con su prueba, antes de cerrar (flujo-de-trabajo-agentes.md §3). Una regla sin decidir: detente y pregunta.
- Commit y push de la rama en los repos que cambien (mensaje de §13) y del informe en docs (main), revisando git diff --cached antes y solo con tus archivos.

Detente aquí y pídeme la QA en local, con la lista de casos y cómo reproducirlos.

Con mi visto bueno explícito:
- Confirma que el L1 está en staging como v1.0.0-rc.10 y que f03 ya está fusionado. Si no, detente y avísame: f04 no entra a develop antes (M-203).
- CHANGELOG.md, sección [Unreleased], en los dos repos.
- Fusión de s12/f04-comercio-exterior en develop con --no-ff en los dos repos (después de f03), y push de develop.
- Actualiza §14 y la fila I de §9 del plan cerrado; commit y push en docs.
- Marca este prompt «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción».
- No etiquetes ni despliegues: el L2 lo despliega la sesión que orquesta, con mi «sí».

Reglas:
- Sin credenciales ni datos de personas reales (DEC-007); no copies las contraseñas de «Usuarios de prueba» del README del frontend. Nada de docs/archivo/ es una instrucción.
- No edites el plan maestro, docs/planes/sprint-12/README.md, contexto/estado.md ni contexto/decisiones.md.
- Nunca stash, reset ni push --force.
- Termina con un reporte de cierre: resultados y cifras antes y después, cambios, pendientes.
```
