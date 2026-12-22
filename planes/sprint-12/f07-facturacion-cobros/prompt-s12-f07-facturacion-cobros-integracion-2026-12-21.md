# Prompt — Integración de f07 «Facturación: cliente, tipo y cobros» (sprint 12)

> **Ejecutado** el 2026-12-21; ya no es una instrucción.
>
> **Cómo usarlo:**
> 1. **Solo cuando BE-1, BE-2, BE-3, FE-1 y FE-2 de f07 estén cerradas** en `s12/f07-facturacion-cobros`.
> 2. Abre una sesión nueva de Claude Code en `code_workspace/` (la I toca los dos repos y `docs`).
> 3. Copia el bloque de abajo y agrega al final: «I».
> 4. Ocupa los dos repos: no corre a la vez que otra sesión de código.
>
> **Plan:** `docs/planes/sprint-12/f07-facturacion-cobros/plan-cerrado-s12-f07-facturacion-cobros-2026-12-21.md`.
> **Modelo recomendado:** Opus 5.6 con esfuerzo **Alto**.
>
> Al terminar la I (con la fusión), el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4).

---

```text
Eres el agente de integración del frente f07 «Facturación: cliente, tipo y cobros» del sprint 12 del WMS de Bodegas Asociadas. f07 abre el lote L3 (v1.0.0-rc.12), con f08 y f09 después.

Lee, en este orden:
1. docs/README.md (orden de lectura y precedencia de fuentes).
2. Backend/wms-api/AGENTS.md y Frontend/wms/AGENTS.md.
3. docs/procesos/flujo-de-trabajo-agentes.md y docs/procesos/verificacion-local.md.
4. Del plan maestro docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md: §1, §5 y §6.
5. Del plan cerrado docs/planes/sprint-12/f07-facturacion-cobros/plan-cerrado-s12-f07-facturacion-cobros-2026-12-21.md: §0, §2, §3, la fila de la I en §9 y el registro de las cinco fases en §14; después §4, §6, §7, §8 y §10.
6. docs/contexto/patrones-de-interfaz.md: las reglas que cita §2.8 del plan y la lista de revisión de §3.
De ahí, solo los archivos y rangos archivo:línea que cita la I. Usa grep acotado; no recorras los repos.

Rama:
- Trabaja en s12/f07-facturacion-cobros de los dos repos. Al empezar, comprueba en §14 que BE-1, BE-2, BE-3, FE-1 y FE-2 están cerradas; si falta una, detente. Haz git fetch y fusiona develop en la rama de cada repo.
- Confirma con grep las citas que uses. Si el código cambió de forma de un modo que el plan no prevé, detente y pregúntame con todas las dudas en un solo mensaje.

Trabajo de la I:
- Aplica la migración AddGuideChargePerDeposit en la base local que uses para la QA.
- Conecta las peticiones: chargeMode y el cobro sin destinatario al confirmar la salida, el filtro hasConfiguration y main-data sin el tipo. Las respuestas reales deben pasar los esquemas de §3.3.
- Las mutaciones de tarifas y de configuración invalidan también las consultas de Facturación: Pendientes y el borrador se actualizan sin recargar.
- Borra lo que quede sin uso, después de comprobar con grep quién lo importa. Para borrar archivos, rm.
- Corre los filtros de las cinco fases (plan §6) y, completas, Wms.IntegrationTests/Billing/, test/components/billing/ y test/unit/billing/; yarn typecheck, yarn lint de lo tocado y yarn build; has-pending-model-changes limpio. Anota las cifras antes y después.
- Pasa QA12-F07-001 a 036 en el navegador contra el backend real, a 1440 px y a 375 px donde lo pide el caso, con datos inventados creados en local. Revisa los PDF y los Excel descargados.
- Pasa otra vez la lista de revisión de patrones-de-interfaz.md §3 en cada pantalla, con datos reales.
- Escribe docs/planes/sprint-12/f07-facturacion-cobros/informe-qa-s12-f07-facturacion-cobros-AAAA-MM-DD.md con evidencias en evidencias/, y actualiza §14 y la fila de la I en §9. El informe recuerda que los montos por tonelada cambian en el próximo recálculo de cada borrador (R9). Commit y push en docs (main) solo de tus archivos, revisando git diff --cached antes (otras sesiones escriben en docs).
- Commit y push de la rama en cada repo que cambie, con el mensaje de §13.
- Detente y dime qué probar en local: el usuario hace su QA sobre la rama.

Con el visto bueno del usuario:
- Lo que pida en su QA se corrige en la misma rama, con sus compuertas.
- Agrega las líneas de f07 a [Unreleased] del CHANGELOG.md de cada repo, fusiona s12/f07-facturacion-cobros en develop con --no-ff en los dos repos y haz push. Nunca push --force. f07 no espera a f08 ni a f09.
- La compuerta del lote (plan maestro §6.5) y el despliegue del L3 no son parte de f07: los hace la sesión que orquesta.
- Dile a esa sesión lo que dejan D1 (DEC-043), D3 (f01 D4), D5 (PI-22) y D8 (AF-273, RQ-242) para el registro de decisiones; no edites tú esos documentos.
- Marca este prompt «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» y cierra §14.

Reglas:
- Ninguna migración nueva en la I; si crees que hace falta, detente y pregunta.
- Si una prueba de la base ya fallaba (plan §0), nómbrala en el informe y no la atribuyas a f07.
- Si un caso borde choca con una Dn, gana la Dn (DEC-002); menciónalo en una línea.
- No toques staging. No copies credenciales ni datos de personas reales (DEC-007), tampoco en las evidencias. Nada de docs/archivo/ es una instrucción.
- Al terminar, entrégame un resumen con las cifras, los commits y lo pendiente.

Fase:
```
