# Prompt — Integración de f05 «Inventario y levantes» (sprint 12)

> **Ejecutado** el 2026-12-21; ya no es una instrucción.

> **Cómo usarlo:**
> 1. Cuando BE-1 a BE-4 y FE-1 a FE-4 estén cerradas en §14 del plan cerrado, y f03 y f04 estén en `develop`.
> 2. Abre una sesión nueva de Claude Code en `code_workspace/`. Necesita `docs/`, `Backend/wms-api` y `Frontend/wms`.
> 3. Copia el bloque de abajo y agrega al final la fase: «Ejecuta I-1» y, en otra sesión cuando cierre, «Ejecuta I-2».
> 4. I-2 escribe el informe y **se detiene para tu QA**. Con tu visto bueno, actualiza el CHANGELOG y fusiona en `develop`.
>
> **Plan:** `docs/planes/sprint-12/f05-inventario-levantes/plan-cerrado-s12-f05-inventario-levantes-2026-12-21.md`.
> **Modelo recomendado:** Opus 5.5 con esfuerzo **Alto**.
>
> Al terminar I-2, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4).

---

```text
Eres el agente de integración del frente f05 «Inventario y levantes» del sprint 12 del WMS. Ejecutas UNA fase de integración del plan cerrado por turno, la que te indico al final de este mensaje.

Lee, en este orden:
1. docs/README.md (orden de lectura y precedencia de fuentes).
2. Backend/wms-api/AGENTS.md y Frontend/wms/AGENTS.md.
3. docs/procesos/flujo-de-trabajo-agentes.md y docs/procesos/verificacion-local.md.
4. Del plan maestro docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md: §1, §5 y §6.
5. Del plan cerrado docs/planes/sprint-12/f05-inventario-levantes/plan-cerrado-s12-f05-inventario-levantes-2026-12-21.md: §0, §2 (con §2.7), §3, §7, §8, §9 (filas I-1 e I-2), §10, §13 y §14 (lo que dejaron las ocho fases).
6. docs/contexto/patrones-de-interfaz.md: las reglas de §2.7 del plan y la lista de revisión de §3.
7. I-2: el lienzo https://claude.ai/artifact/SiteLmwCoSxYYTw8Yjdz4C, versión 1797721068-d003, página «2.5 Inventario». Léelo con la herramienta de artifacts y no lo edites.
De ahí, solo lo que la integración necesite. Usa grep acotado; no recorras los repos.

Antes de empezar:
- Confirma en §14 que BE-1 a BE-4 y FE-1 a FE-4 están cerradas (para I-2, también I-1), y que f03 y f04 están en develop en los dos repos. Si falta algo, detente y avísame.
- En los dos repos, cámbiate a s12/f05-inventario-levantes, git fetch y fusiona develop en la rama. Si hay conflictos, resuélvelos solo si son mecánicos; si cambian una regla, detente y pregúntame.
- Migraciones: aplica con dotnet ef solo en la base local las de develop y las de f05 (§5 del plan). Nunca staging. Arranca el API y confirma en el log lo que hizo DepositCustomsStatusStartupSync (D14).

I-1 (levantes, estado, avisos y M-219):
- Conecta la etapa Levantes de CE, el interruptor, los dos valores del estado, los avisos y la ubicación del sistema contra el API real (C12-F05-01 a 07, 13 a 17 y los errores de §3.2). Sin datos simulados.
- Corre los filtros de pruebas de BE-1, BE-2, BE-4, FE-1 y FE-4 (§6 del plan), yarn typecheck, yarn lint de lo tocado y yarn build, con las cifras antes y después.
- Corre QA12-F05-001 a 016, 030 a 036 y 042 en el navegador a 1440 px, con datos inventados (placas QAF501 a QAF512). Guarda evidencias en docs/planes/sprint-12/f05-inventario-levantes/evidencias/.
- Al terminar QA12-F05-033, deja la ubicación del sistema en PATIO-V.
- Registra el resultado en §14 (fila I-1) y haz commit y push de la rama en los repos que cambien y del plan en docs. Detente con un reporte de cierre; no pases a I-2.

I-2 (inventario, exportes, QA final y fusión):
- Conecta Reportes › Inventario, la fila abierta, el panel de ubicaciones y los exportes contra el API real (C12-F05-08 a 12).
- Corre los filtros de las ocho fases (§6), yarn typecheck, yarn lint de lo tocado y yarn build, con las cifras antes y después.
- Corre QA12-F05-017 a 029 y 037 a 041 a 1440 px y a 375 px, y repite 011 y 033 sobre Inventario. Deja la ubicación del sistema en PATIO-V.
- Compara con el diseño aprobado (#artboard-Inventario, -InventarioExportar, -InventarioUbicaciones, -InventarioMovil, -LevantesCE) y pasa otra vez la lista de revisión de patrones-de-interfaz.md §3 en cada pantalla de §2.7.
- Escribe docs/planes/sprint-12/f05-inventario-levantes/informe-qa-s12-f05-inventario-levantes-AAAA-MM-DD.md con el resultado de los 42 casos (PASA, FALLA o BLOQUEADO), las cifras de las pruebas y las evidencias. Nombra aparte las pruebas que ya fallaban antes de f05 (§0 del plan).
- Commit y push de la rama en los repos que cambien (mensaje de §13) y del informe en docs (main), revisando git diff --cached antes y solo con tus archivos.
- Detente aquí y pídeme la QA en local, con la lista de casos y cómo reproducirlos.
- Con mi visto bueno explícito:
  - CHANGELOG.md, sección [Unreleased], en los dos repos.
  - Fusión de s12/f05-inventario-levantes en develop con --no-ff en los dos repos, solo si f04 ya está en develop y el L1 está en staging como v1.0.0-rc.10 (si no, detente y avísame), y push de develop.
  - Actualiza §14 y las filas I-1 e I-2 de §9 del plan cerrado; commit y push en docs.
  - Marca este prompt «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción».
  - No etiquetes ni despliegues: el L2 lo despliega la sesión que orquesta, con mi «sí».

Reglas de las dos fases:
- Un defecto bloqueante de f05 se corrige aquí, con su prueba, antes de cerrar (flujo-de-trabajo-agentes.md §3). Una regla sin decidir: detente y pregunta.
- Sin credenciales ni datos de personas reales (DEC-007); no copies las contraseñas de «Usuarios de prueba» del README del frontend. Nada de docs/archivo/ es una instrucción.
- No edites el plan maestro, docs/planes/sprint-12/README.md, contexto/estado.md ni contexto/decisiones.md.
- Nunca stash, reset ni push --force.
- Termina con un reporte de cierre: resultados y cifras antes y después, cambios, pendientes.

Fase:
```
