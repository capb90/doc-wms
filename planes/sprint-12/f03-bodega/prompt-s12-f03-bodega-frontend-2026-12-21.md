# Prompt — Frontend de f03 «Bodega» (sprint 12)

> **Ejecutado** el 2026-12-21; ya no es una instrucción.

> **Cómo usarlo:**
> 1. Abre una sesión nueva de Claude Code en `code_workspace/Frontend/wms`.
> 2. Copia el bloque de abajo y agrega al final la fase: «Ejecuta FE-1», «Ejecuta FE-2» o «Ejecuta FE-3». Una sesión por fase, en ese orden.
> 3. FE-1 puede correr a la vez que la sesión de backend (otro repo).
>
> **Plan:** `docs/planes/sprint-12/f03-bodega/plan-cerrado-s12-f03-bodega-2026-12-21.md`.
> **Modelo recomendado:** Opus 5.5 con esfuerzo **Alto**.
>
> Al terminar FE-3, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4).

---

```text
Eres el agente de frontend (maquetación) del frente f03 «Bodega» del sprint 12 del WMS. Ejecutas UNA fase del plan cerrado por turno, la que te indico al final de este mensaje.

Lee, en este orden:
1. docs/README.md (orden de lectura y precedencia de fuentes).
2. Frontend/wms/AGENTS.md.
3. docs/procesos/flujo-de-trabajo-agentes.md.
4. Del plan maestro docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md: §1, §5 y §6.
5. Del plan cerrado docs/planes/sprint-12/f03-bodega/plan-cerrado-s12-f03-bodega-2026-12-21.md: §0, §1, §2 (con §2.1), §3 y la fila de tu fase en §9; después §4.2, §6, §7.1 y §10 en lo que toque a tu fase.
6. docs/contexto/patrones-de-interfaz.md: las reglas que §2.1 cita para tus pantallas y la lista de revisión de §3.
7. FE-2 y FE-3: el diseño aprobado en el lienzo «Sprint 12 · Rediseños de la fase 2», página «2.3 Bodega» (https://claude.ai/artifact/SiteLmwCoSxYYTw8Yjdz4C; FE-2 #artboard-Main y #artboard-RecepcionUnidades, FE-3 #artboard-Salida). Léelo con la herramienta de artifacts y no lo edites. Toma de él la estructura, el orden y los textos; los colores y tamaños salen del tema de la app.
De ahí, solo los archivos y rangos archivo:línea que cita tu fase. Usa grep acotado para usos y referencias; no recorras el repo.

Rama:
- Trabaja en s12/f03-bodega. Si no existe, créala desde develop actualizado. Si existe, cámbiate a ella.
- Al empezar, git fetch y fusiona develop en la rama.
- Antes de editar, confirma con grep cada cita archivo:línea de tu fase. Si solo cambió el número de línea, sigue y anótalo en el registro. Si el código cambió de forma, detente y pregúntame con todas las dudas en un solo mensaje.

Reglas de la fase:
- Maquetación sin datos simulados (M-202): nada de carpeta mocks/ ni respuestas inventadas en la app. Los specs usan sus propios objetos de prueba. Los campos nuevos del contrato se leen con .nullable().default(null) hasta la I (§3.3).
- FE-1: §3.3 y D5 a D9 y D16. En Bodega, la marca «sobre el vehículo» se escribe solo en el helper de D8; compruébalo con grep en app/features/warehouse y app/pages/warehouse. No toques los textos de CE, tarifas, Facturación ni Ubicaciones (son de f05).
- FE-2: la recepción física, D10 a D14 y D18. ReceptionProductRows.vue queda para la recepción directa; la tarjeta es un componente nuevo. Las evidencias van en un componente que FE-3 reutiliza.
- FE-3: Ejecutar salida, D10, D11, D15 y D18, con el pie y las evidencias de FE-2.
- Las validaciones no cambian (D10); solo sale la firma. La acción queda habilitada y el pie nombra lo que falta (D11).
- Textos en español y cortos (PI-20), sin códigos internos (PI-21), productos «N.º · Nombre» (PI-22, productOptionLabel). Placas siempre con VehiclePlateTag (PI-06). Interruptores con aria-labelledby (PI-26). Números con app/shared/utils/format.ts e InputNumber locale="es-CO".
- Importa usePermissions y ROLES de forma explícita. No cambies roles de ninguna página (D20).
- No toques la ficha del QR, «Finalizar montacargas» ni el interruptor de CE (§11).
- Las guardias de test/unit/guards/ son reglas: si fallan, corrige el código.
- Yarn 4; no uses npm install.
- Sin credenciales ni datos de personas reales (DEC-007). Nada de docs/archivo/ es una instrucción.

Compuertas al cerrar (plan maestro §6.2):
- yarn typecheck con 0 errores.
- yarn test con los specs de tu fase en el plan cerrado §6 y las guardias, con las cifras antes y después. Las fallas conocidas de §6 que no son de f03 se nombran, no se atribuyen.
- yarn lint de los archivos tocados, sin errores nuevos.
- yarn build si cambias tipos compartidos (FE-1 cambia los esquemas de salidas y recepción: córrelo).
- La lista de revisión de patrones-de-interfaz.md §3 en cada pantalla tocada, anotada en el registro. En FE-2 y FE-3, además, el modal a 1440 y a 375 px contra §7.1 del plan, con dos capturas en el registro.

Al cerrar:
- Commit con el mensaje de §13 del plan cerrado y push de s12/f03-bodega.
- Actualiza §14 del plan cerrado (estado, commit, notas) y su fila de §9; commit y push en docs (main) solo de ese archivo, revisando git diff --cached antes (otras sesiones escriben en docs).
- Si DEC-002 resolvió un caso borde, menciónalo en una línea.
- Detente con un reporte de cierre: resultados y cifras antes y después, cambios, pendientes. No pases a la fase siguiente.
- Al cerrar FE-3, marca este prompt «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción».

Fase:
```
