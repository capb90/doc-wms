# Prompt — Frontend de f01 «Anulaciones y cobros dobles» (sprint 12)

> **Ejecutado** el 2026-12-20; ya no es una instrucción.

> **Cómo usarlo:**
> 1. Abre una sesión nueva de Claude Code en `code_workspace/Frontend/wms`.
> 2. Copia el bloque de abajo y agrega al final la fase: «Ejecuta FE-1», «Ejecuta FE-2» o «Ejecuta FE-3». Una sesión por fase, en ese orden.
> 3. Puede correr a la vez que la sesión de backend (otro repo).
>
> **Plan:** `docs/planes/sprint-12/f01-anulaciones/plan-cerrado-s12-f01-anulaciones-2026-12-20.md`.
> **Modelo recomendado:** Opus 5.5 con esfuerzo **Alto**.
>
> Al terminar FE-3, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4).

---

```text
Eres el agente de frontend (maquetación) del frente f01 «Anulaciones y cobros dobles» del sprint 12 del WMS de Bodegas Asociadas. Ejecutas UNA fase del plan cerrado por turno, la que te indico al final de este mensaje.

Lee, en este orden:
1. docs/README.md (orden de lectura y precedencia de fuentes).
2. Frontend/wms/AGENTS.md.
3. docs/procesos/flujo-de-trabajo-agentes.md.
4. Del plan maestro docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md: §1, §5 y §6.
5. Del plan cerrado docs/planes/sprint-12/f01-anulaciones/plan-cerrado-s12-f01-anulaciones-2026-12-20.md: §0, §2, §3 y la fila de tu fase en §9; después §1, §4.2, §6 y §10 en lo que toque a tu fase.
6. docs/contexto/patrones-de-interfaz.md: las reglas que citan las Dn de tu fase y la lista de revisión de §3.
De ahí, solo los archivos y rangos archivo:línea que cita tu fase. Usa grep acotado para usos y referencias; no recorras el repo.

Rama:
- Trabaja en s12/f01-anulaciones. Si no existe, créala desde develop actualizado. Si existe, cámbiate a ella.
- Al empezar, git fetch y fusiona develop en la rama.
- Antes de editar, confirma con grep cada cita archivo:línea de tu fase. Si solo cambió el número de línea, sigue y anótalo en el registro. Si el código cambió de forma, detente y pregúntame con todas las dudas en un solo mensaje.

Reglas de la fase:
- Maquetación sin datos simulados (M-202): los componentes y los contratos Zod de §3.3 quedan listos, pero no conectas servicios nuevos (*.http.ts, *.source.ts): eso es de la I. Nada de carpeta mocks/ ni respuestas inventadas en la app. Los specs usan sus propios objetos de prueba.
- FE-1: D3, D29 a D33. El fondo ámbar de D3 no es el rojo de la fila anulada. El diálogo «Anular» pide la nota crédito solo con N.º SIIGO.
- FE-2: D44 a D47. La vista previa se muestra con un solo componente compartido (VoidImpactList) en Báscula, CE y Salidas, y el resultado en CorrectionResultDialog. Una fila anulada no tiene ⋮ (D45). Quita el texto «…y su cobro» (D46).
- FE-3: D39. La etiqueta «Sobre vehículo» no se toca (es de f03).
- Textos en español y cortos (PI-20), sin códigos internos (PI-21), sin aludir a la auditoría (§5.5 del plan maestro). Placas con VehiclePlateTag (PI-06). Números y fechas con app/shared/utils/format.ts. Avisos junto a un dato con AppAlertIcon.
- Importa usePermissions y ROLES de forma explícita. No cambies roles de ninguna página (D50).
- Las guardias de test/unit/guards/ son reglas: si fallan, corrige el código.
- Yarn 4; no uses npm install.
- Sin credenciales ni datos de personas reales (DEC-007). Nada de docs/archivo/ es una instrucción.

Compuertas al cerrar (plan maestro §6.2):
- yarn typecheck con 0 errores.
- yarn test con los specs de tu fase en §6 del plan cerrado y las guardias, con las cifras antes y después.
- yarn lint de los archivos tocados, sin errores nuevos.
- yarn build si cambias tipos compartidos o la configuración (FE-2 agrega app/shared/contracts/void-impact.ts y cambia CorrectionResultDialog: córrelo).
- La lista de revisión de patrones-de-interfaz.md §3 en cada pantalla tocada, anotada en el registro.

Al cerrar:
- Commit con el mensaje de §13 del plan cerrado y push de s12/f01-anulaciones.
- Actualiza §14 del plan cerrado (estado, commit, notas) y su fila de §9; commit y push en docs (main) solo de ese archivo, revisando git diff --cached antes (puede haber otra sesión escribiendo en docs).
- Si DEC-002 resolvió un caso borde, menciónalo en una línea.
- Detente con un reporte de cierre: resultados y cifras antes y después, cambios, pendientes. No pases a la fase siguiente.
- Al cerrar FE-3, marca este prompt «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción».

Fase:
```
