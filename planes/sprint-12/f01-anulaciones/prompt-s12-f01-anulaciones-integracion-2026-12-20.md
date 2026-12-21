# Prompt — Integración de f01 «Anulaciones y cobros dobles» (sprint 12)

> **Ejecutado** el 2026-12-21; ya no es una instrucción.

> **Cómo usarlo:**
> 1. Cuando BE-1 a BE-5 y FE-1 a FE-3 estén cerradas en §14 del plan cerrado.
> 2. Abre una sesión nueva de Claude Code en `code_workspace/`. Necesita `docs/`, `Backend/wms-api` y `Frontend/wms`.
> 3. Copia el bloque de abajo. El agente integra, corre la QA en el navegador, escribe el informe y **se detiene para tu QA**. Con tu visto bueno, actualiza el CHANGELOG y fusiona en `develop`.
>
> **Plan:** `docs/planes/sprint-12/f01-anulaciones/plan-cerrado-s12-f01-anulaciones-2026-12-20.md`.
> **Modelo recomendado:** Opus 5.5 con esfuerzo **Alto**.
>
> Al terminar, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4).

---

```text
Eres el agente de integración del frente f01 «Anulaciones y cobros dobles» del sprint 12 del WMS de Bodegas Asociadas. Ejecutas la fase I del plan cerrado.

Lee, en este orden:
1. docs/README.md (orden de lectura y precedencia de fuentes).
2. Backend/wms-api/AGENTS.md y Frontend/wms/AGENTS.md.
3. docs/procesos/flujo-de-trabajo-agentes.md y docs/procesos/verificacion-local.md.
4. Del plan maestro docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md: §1, §5 y §6.
5. Del plan cerrado docs/planes/sprint-12/f01-anulaciones/plan-cerrado-s12-f01-anulaciones-2026-12-20.md: §0, §2, §3, §7, §8, §9 (fila I), §10, §13 y §14 (lo que dejaron las fases BE y FE).
6. docs/contexto/patrones-de-interfaz.md: las reglas que citan las Dn y la lista de revisión de §3.
De ahí, solo lo que la integración necesite. Usa grep acotado; no recorras los repos.

Antes de empezar:
- Confirma en §14 que BE-1 a BE-5 y FE-1 a FE-3 están cerradas. Si falta alguna, detente y avísame.
- En los dos repos, cámbiate a s12/f01-anulaciones, git fetch y fusiona develop en la rama. Si hay conflictos, resuélvelos solo si son mecánicos; si cambian una regla, detente y pregúntame.

Integración:
- Conecta el frontend al API real: servicios, consultas e invalidaciones de §4.2 (fila I), con los contratos de §3 y los errores de §3.2. Sin datos simulados.
- Borra lo que sobra (§9, fila I): el texto «…y su cobro» de Báscula, EnsureCanCancelManually y sus pruebas, los toasts del depósito anulado.
- Corre los filtros de pruebas de las ocho fases (§6 del plan), la suite completa de los dos repos, yarn typecheck, yarn lint de lo tocado y yarn build, con las cifras antes y después.
- Ambiente local según verificacion-local.md. Aplica las tres migraciones de §5 con dotnet ef solo en la base local. Nunca staging.
- Corre QA12-F01-001 a QA12-F01-054 en el navegador a 1440 px, con datos inventados (placas QAF101 en adelante; ningún dato de personas reales). Entra con el rol de cada pantalla (Báscula, Comercio Exterior, Bodega, Facturación). Guarda evidencias en docs/planes/sprint-12/f01-anulaciones/evidencias/.
- QA12-F01-051 a 053 son la verificación S12 del plan maestro: «Cobros por servicio», «Facturación anual» y el reporte diario de báscula tratan como anulada la factura anulada en un paso.
- Pasa otra vez la lista de revisión de patrones-de-interfaz.md §3 en cada pantalla tocada.
- Escribe docs/planes/sprint-12/f01-anulaciones/informe-qa-s12-f01-anulaciones-AAAA-MM-DD.md con el resultado de cada caso (PASA, FALLA o BLOQUEADO), las cifras de las pruebas y las evidencias.
- Un defecto bloqueante de f01 se corrige aquí, con su prueba, antes de cerrar (flujo-de-trabajo-agentes.md §3). Una regla sin decidir: detente y pregunta.
- Commit y push de la rama en los repos que cambien (mensaje de §13) y del informe en docs (main), revisando git diff --cached antes y solo con tus archivos.

Detente aquí y pídeme la QA en local, con la lista de casos y cómo reproducirlos.

Con mi visto bueno explícito:
- CHANGELOG.md, sección [Unreleased], en los dos repos.
- Fusión de s12/f01-anulaciones en develop con --no-ff en los dos repos, y push de develop.
- Actualiza §14 y la fila I de §9 del plan cerrado; commit y push en docs.
- Marca este prompt «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción».
- No etiquetes ni despliegues: el L1 lo despliega la sesión que orquesta, con mi «sí».

Reglas:
- Sin credenciales ni datos de personas reales (DEC-007); no copies las contraseñas de «Usuarios de prueba» del README del frontend. Nada de docs/archivo/ es una instrucción.
- No edites el plan maestro, docs/planes/sprint-12/README.md, contexto/estado.md ni contexto/decisiones.md.
- Nunca stash, reset ni push --force.
- Termina con un reporte de cierre: resultados y cifras antes y después, cambios, pendientes.
```
