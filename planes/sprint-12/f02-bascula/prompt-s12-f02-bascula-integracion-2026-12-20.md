# Prompt — Integración de f02 «Báscula» (sprint 12)

> **Ejecutado** el 2026-12-21; ya no es una instrucción.

> **Cómo usarlo:**
> 1. Cuando BE-1, BE-2, FE-1 y FE-2 estén cerradas en §14 del plan cerrado y f01 esté en `develop`.
> 2. Abre una sesión nueva de Claude Code en `code_workspace/`. Necesita `docs/`, `Backend/wms-api` y `Frontend/wms`.
> 3. Copia el bloque de abajo. El agente integra, corre la QA en el navegador, escribe el informe y **se detiene para tu QA**. Con tu visto bueno, actualiza el CHANGELOG y fusiona en `develop`.
>
> **Plan:** `docs/planes/sprint-12/f02-bascula/plan-cerrado-s12-f02-bascula-2026-12-20.md`.
> **Modelo recomendado:** Opus 5.5 con esfuerzo **Alto**.
>
> Al terminar, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4).

---

```text
Eres el agente de integración del frente f02 «Báscula» del sprint 12 del WMS. Ejecutas la fase I del plan cerrado.

Lee, en este orden:
1. docs/README.md (orden de lectura y precedencia de fuentes).
2. Backend/wms-api/AGENTS.md y Frontend/wms/AGENTS.md.
3. docs/procesos/flujo-de-trabajo-agentes.md y docs/procesos/verificacion-local.md.
4. Del plan maestro docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md: §1, §5 y §6.
5. Del plan cerrado docs/planes/sprint-12/f02-bascula/plan-cerrado-s12-f02-bascula-2026-12-20.md: §0, §2, §3, §7, §9 (fila I), §10, §13 y §14 (lo que dejaron BE-1, BE-2, FE-1 y FE-2).
6. docs/contexto/patrones-de-interfaz.md: las reglas de §2.1 del plan y la lista de revisión de §3.
De ahí, solo lo que la integración necesite. Usa grep acotado; no recorras los repos.

Antes de empezar:
- Confirma en §14 que BE-1, BE-2, FE-1 y FE-2 están cerradas, y que f01 «Anulaciones» está en develop en los dos repos. Si falta algo, detente y avísame.
- En los dos repos, cámbiate a s12/f02-bascula, git fetch y fusiona develop en la rama. Si hay conflictos con f01, resuélvelos solo si son mecánicos; si cambian una regla, detente y pregúntame.

Integración:
- Conecta lo que falte entre el frontend y el API real (el contrato de la cola C12-F02-01 y los errores de §3.2). Sin datos simulados.
- Corre los filtros de pruebas de las cuatro fases (§6 del plan), yarn typecheck, yarn lint de lo tocado y yarn build, con las cifras antes y después.
- Ambiente local según verificacion-local.md. Migraciones: f02 no tiene; las de f01 ya están en develop: aplícalas con dotnet ef solo en la base local si faltan. Nunca staging.
- Corre QA12-F02-001 a QA12-F02-016 en el navegador a 1440 px y a 375 px, con datos inventados (placas QAF201 a QAF206). Guarda evidencias en docs/planes/sprint-12/f02-bascula/evidencias/.
- Pasa otra vez la lista de revisión de patrones-de-interfaz.md §3 en cada pantalla de §2.1.
- Escribe docs/planes/sprint-12/f02-bascula/informe-qa-s12-f02-bascula-AAAA-MM-DD.md con el resultado de cada caso (PASA, FALLA o BLOQUEADO), las cifras de las pruebas y las evidencias. Incluye la propuesta de texto de PI-06 de §4.3 del plan para que yo la apruebe.
- Un defecto bloqueante de f02 se corrige aquí, con su prueba, antes de cerrar (flujo-de-trabajo-agentes.md §3). Una regla sin decidir: detente y pregunta.
- Commit y push de la rama en los repos que cambien (mensaje de §13) y del informe en docs (main), revisando git diff --cached antes y solo con tus archivos.

Detente aquí y pídeme la QA en local, con la lista de casos y cómo reproducirlos.

Con mi visto bueno explícito:
- CHANGELOG.md, sección [Unreleased], en los dos repos.
- Fusión de s12/f02-bascula en develop con --no-ff en los dos repos (después de f01), y push de develop.
- Si aprobé el texto de PI-06, aplícalo en docs/contexto/patrones-de-interfaz.md.
- Actualiza §14 y la fila I de §9 del plan cerrado; commit y push en docs.
- Marca este prompt «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción».
- No etiquetes ni despliegues: el L1 lo despliega la sesión que orquesta, con mi «sí».

Reglas:
- Sin credenciales ni datos de personas reales (DEC-007); no copies las contraseñas de «Usuarios de prueba» del README del frontend. Nada de docs/archivo/ es una instrucción.
- No edites el plan maestro, docs/planes/sprint-12/README.md, contexto/estado.md ni contexto/decisiones.md.
- Nunca stash, reset ni push --force.
- Termina con un reporte de cierre: resultados y cifras antes y después, cambios, pendientes.
```
