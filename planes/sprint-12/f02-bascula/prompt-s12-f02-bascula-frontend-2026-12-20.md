# Prompt — Frontend de f02 «Báscula» (sprint 12)

> **Ejecutado** el 2026-12-21; ya no es una instrucción.

> **Cómo usarlo:**
> 1. **Solo cuando f01 «Anulaciones» esté fusionado en `develop`** (M-203).
> 2. Abre una sesión nueva de Claude Code en `code_workspace/Frontend/wms`.
> 3. Copia el bloque de abajo y agrega al final la fase: «Ejecuta FE-1» o «Ejecuta FE-2». Una sesión por fase; FE-2 va después de FE-1.
> 4. Puede correr a la vez que la sesión de backend (otro repo).
>
> **Plan:** `docs/planes/sprint-12/f02-bascula/plan-cerrado-s12-f02-bascula-2026-12-20.md`.
> **Modelo recomendado:** Opus 5.5 con esfuerzo **Alto**.
>
> Al terminar FE-2, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4).

---

```text
Eres el agente de frontend (maquetación) del frente f02 «Báscula» del sprint 12 del WMS. Ejecutas UNA fase del plan cerrado por turno, la que te indico al final de este mensaje.

Lee, en este orden:
1. docs/README.md (orden de lectura y precedencia de fuentes).
2. Frontend/wms/AGENTS.md.
3. docs/procesos/flujo-de-trabajo-agentes.md.
4. Del plan maestro docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md: §1, §5 y §6.
5. Del plan cerrado docs/planes/sprint-12/f02-bascula/plan-cerrado-s12-f02-bascula-2026-12-20.md: §0, §2 (con §2.1), §3 y la fila de tu fase en §9; después §4.2, §6 y §10 en lo que toque a tu fase.
6. docs/contexto/patrones-de-interfaz.md: las reglas que §2.1 cita para tus pantallas y la lista de revisión de §3.
De ahí, solo los archivos y rangos archivo:línea que cita tu fase. Usa grep acotado para usos y referencias; no recorras el repo.

Rama:
- Trabaja en s12/f02-bascula. Si no existe, créala desde develop actualizado. Si existe, cámbiate a ella.
- Al empezar, git fetch y fusiona develop en la rama. f01 «Anulaciones» ya debe estar en develop: si no lo está, detente y avísame.
- Antes de editar, confirma con grep cada cita archivo:línea de tu fase. Si solo cambió el número de línea, sigue y anótalo en el registro. Si el código cambió de forma (f01 tocó la página del proceso, la cola o el panel), detente y pregúntame con todas las dudas en un solo mensaje.

Reglas de la fase:
- Maquetación sin datos simulados (M-202): nada de carpeta mocks/ ni respuestas inventadas en la app. Los specs usan sus propios objetos de prueba.
- FE-1: D3, D8, D9, D10, D11 y D16. No uses el contrato nuevo de la cola.
- FE-2: el esquema de §3.3 y D13, D14 y D15. El popup es un solo componente para la cola y el panel; en el panel no anides botones.
- Textos en español y cortos (PI-20), sin códigos internos (PI-21). Placas siempre con VehiclePlateTag (PI-06). Números con app/shared/utils/format.ts.
- Importa usePermissions y ROLES de forma explícita. No cambies roles de ninguna página (D17).
- No enlaces rutas nuevas en el menú (no hay rutas nuevas).
- No toques WeighbridgeHistoryActions.vue (es de f01).
- Las guardias de test/unit/guards/ son reglas: si fallan, corrige el código.
- Yarn 4; no uses npm install.
- Sin credenciales ni datos de personas reales (DEC-007). Nada de docs/archivo/ es una instrucción.

Compuertas al cerrar (plan maestro §6.2):
- yarn typecheck con 0 errores.
- yarn test con los specs de tu fase en el plan cerrado §6 y las guardias, con las cifras antes y después.
- yarn lint de los archivos tocados, sin errores nuevos.
- yarn build solo si cambias tipos compartidos o la configuración (FE-2 cambia el tipo de la cola: córrelo).
- La lista de revisión de patrones-de-interfaz.md §3 en cada pantalla tocada, anotada en el registro.

Al cerrar:
- Commit con el mensaje de §13 del plan cerrado y push de s12/f02-bascula.
- Actualiza §14 del plan cerrado (estado, commit, notas) y su fila de §9; commit y push en docs (main) solo de ese archivo, revisando git diff --cached antes (puede haber otra sesión escribiendo en docs).
- Si DEC-002 resolvió un caso borde, menciónalo en una línea.
- Detente con un reporte de cierre: resultados y cifras antes y después, cambios, pendientes. No pases a la fase siguiente.
- Al cerrar FE-2, marca este prompt «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción».

Fase:
```
