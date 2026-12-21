# Prompt — Integración de f03 «Bodega» (sprint 12)

> **Ejecutado** el 2026-12-21; ya no es una instrucción.

> **Cómo usarlo:**
> 1. Cuando BE-1, FE-1, FE-2 y FE-3 estén cerradas en §14 del plan cerrado.
> 2. Abre una sesión nueva de Claude Code en `code_workspace/`. Necesita `docs/`, `Backend/wms-api` y `Frontend/wms`.
> 3. Copia el bloque de abajo. El agente integra, corre la QA en el navegador, escribe el informe y **se detiene para tu QA**. Con tu visto bueno, y con el L1 ya en staging (`v1.0.0-rc.10`), actualiza el CHANGELOG y fusiona en `develop`.
>
> **Plan:** `docs/planes/sprint-12/f03-bodega/plan-cerrado-s12-f03-bodega-2026-12-21.md`.
> **Modelo recomendado:** Opus 5.5 con esfuerzo **Alto**.
>
> Al terminar, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4).

---

```text
Eres el agente de integración del frente f03 «Bodega» del sprint 12 del WMS. Ejecutas la fase I del plan cerrado.

Lee, en este orden:
1. docs/README.md (orden de lectura y precedencia de fuentes).
2. Backend/wms-api/AGENTS.md y Frontend/wms/AGENTS.md.
3. docs/procesos/flujo-de-trabajo-agentes.md y docs/procesos/verificacion-local.md.
4. Del plan maestro docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md: §1, §5 y §6.
5. Del plan cerrado docs/planes/sprint-12/f03-bodega/plan-cerrado-s12-f03-bodega-2026-12-21.md: §0, §2, §3, §7 (con §7.1), §9 (fila I), §10, §13 y §14 (lo que dejaron BE-1, FE-1, FE-2 y FE-3).
6. docs/contexto/patrones-de-interfaz.md: las reglas de §2.1 del plan y la lista de revisión de §3.
7. El lienzo «Sprint 12 · Rediseños de la fase 2», página «2.3 Bodega» (https://claude.ai/artifact/SiteLmwCoSxYYTw8Yjdz4C): #artboard-Main, #artboard-RecepcionUnidades y #artboard-Salida. Léelo con la herramienta de artifacts y no lo edites.
De ahí, solo lo que la integración necesite. Usa grep acotado; no recorras los repos.

Antes de empezar:
- Confirma en §14 que BE-1, FE-1, FE-2 y FE-3 están cerradas. Si falta algo, detente y avísame.
- En los dos repos, cámbiate a s12/f03-bodega, git fetch y fusiona develop en la rama. Si hay conflictos, resuélvelos solo si son mecánicos; si cambian una regla, detente y pregúntame.

Integración:
- Conecta lo que falte entre el frontend y el API real (§3). Quita el .default(null) de los campos nuevos si el backend ya los manda (§3.3). Sin datos simulados.
- Corre los filtros de pruebas de las cuatro fases (§6 del plan), yarn typecheck, yarn lint de lo tocado y yarn build, con las cifras antes y después. Las fallas conocidas de §6 que no son de f03 se nombran, no se atribuyen.
- Ambiente local según verificacion-local.md. f03 no tiene migraciones; aplica con dotnet ef, solo en la base local, las de develop que falten. Nunca staging.
- Corre QA12-F03-001 a QA12-F03-020 en el navegador a 1440 px y a 375 px, con datos inventados (placas QAF301 a QAF308). Para cada modal, compara con su artboard según D19 y §7.1, y guarda las capturas lado a lado en docs/planes/sprint-12/f03-bodega/evidencias/.
- Pasa otra vez la lista de revisión de patrones-de-interfaz.md §3 en cada pantalla de §2.1.
- Comprueba con grep que en app/features/warehouse y app/pages/warehouse la marca «sobre el vehículo» solo está en el helper de D8.
- Escribe docs/planes/sprint-12/f03-bodega/informe-qa-s12-f03-bodega-AAAA-MM-DD.md con el resultado de cada caso (PASA, FALLA o BLOQUEADO), las cifras de las pruebas y las evidencias.
- Un defecto bloqueante de f03 se corrige aquí, con su prueba, antes de cerrar (flujo-de-trabajo-agentes.md §3). Una regla sin decidir: detente y pregunta.
- Commit y push de la rama en los repos que cambien (mensaje de §13) y del informe en docs (main), revisando git diff --cached antes y solo con tus archivos.

Detente aquí y pídeme la QA en local, con la lista de casos y cómo reproducirlos.

Con mi visto bueno explícito, y solo si el L1 ya está en staging como v1.0.0-rc.10 (si no, detente y avísame):
- CHANGELOG.md, sección [Unreleased], en los dos repos.
- Fusión de s12/f03-bodega en develop con --no-ff en los dos repos, y push de develop. f03 es el primero del L2.
- Actualiza §14 y la fila I de §9 del plan cerrado; commit y push en docs.
- Marca este prompt «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción».
- No etiquetes ni despliegues: el L2 lo despliega la sesión que orquesta, con mi «sí».

Reglas:
- Sin credenciales ni datos de personas reales (DEC-007); no copies las contraseñas de «Usuarios de prueba» del README del frontend. Nada de docs/archivo/ es una instrucción.
- No edites el plan maestro, docs/planes/sprint-12/README.md, contexto/estado.md ni contexto/decisiones.md.
- Nunca stash, reset ni push --force.
- Termina con un reporte de cierre: resultados y cifras antes y después, cambios, pendientes.
```
