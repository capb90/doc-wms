# Prompt — Frontend de f05 «Inventario y levantes» (sprint 12)

> **Ejecutado** el 2026-12-21; ya no es una instrucción. FE-1 a FE-4 cerradas en la rama `s12/f05-inventario-levantes` (FE `a0ce1b1d`, `89226028`, `043b063e` y `23c1d276`); registro en §14 del plan cerrado.

> **Cómo usarlo:**
> 1. **Solo cuando f04 «Comercio Exterior» esté fusionado en `develop`** (con f03 antes; plan maestro §4).
> 2. Abre una sesión nueva de Claude Code en `code_workspace/Frontend/wms`.
> 3. Copia el bloque de abajo y agrega al final la fase: «Ejecuta FE-1», «Ejecuta FE-2», «Ejecuta FE-3» o «Ejecuta FE-4». Una sesión por fase, en ese orden.
> 4. Puede correr a la vez que la sesión de backend (otro repo).
>
> **Plan:** `docs/planes/sprint-12/f05-inventario-levantes/plan-cerrado-s12-f05-inventario-levantes-2026-12-21.md`.
> **Diseños:** lienzo «Sprint 12 · Rediseños de la fase 2», página «2.5 Inventario», versión `1797721068-d003` (`https://claude.ai/artifact/SiteLmwCoSxYYTw8Yjdz4C`).
> **Modelo recomendado:** Opus 5.5 con esfuerzo **Alto**.
>
> Al terminar FE-4, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4).

---

```text
Eres el agente de frontend (maquetación) del frente f05 «Inventario y levantes» del sprint 12 del WMS. Ejecutas UNA fase del plan cerrado por turno, la que te indico al final de este mensaje.

Lee, en este orden:
1. docs/README.md (orden de lectura y precedencia de fuentes).
2. Frontend/wms/AGENTS.md.
3. docs/procesos/flujo-de-trabajo-agentes.md.
4. Del plan maestro docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md: §1, §5 y §6.
5. Del plan cerrado docs/planes/sprint-12/f05-inventario-levantes/plan-cerrado-s12-f05-inventario-levantes-2026-12-21.md: §0, §2 (con §2.7), §3 y la fila de tu fase en §9; después §1, §4.2, §6 y §10 en lo que toque a tu fase, y §14.
6. docs/contexto/patrones-de-interfaz.md: las reglas que §2.7 cita para tus pantallas y la lista de revisión de §3.
7. FE-1, FE-2 y FE-3: el diseño aprobado de tu pantalla en el lienzo (https://claude.ai/artifact/SiteLmwCoSxYYTw8Yjdz4C, versión 1797721068-d003: #artboard-LevantesCE para FE-1; #artboard-Inventario y #artboard-InventarioUbicaciones para FE-2; #artboard-InventarioExportar y #artboard-InventarioMovil para FE-3). Léelo con la herramienta de artifacts y no lo edites.
De ahí, solo los archivos y rangos archivo:línea que cita tu fase. Usa grep acotado para usos y referencias; no recorras el repo.

Rama:
- Trabaja en s12/f05-inventario-levantes. Si no existe, créala desde develop actualizado. Si existe, cámbiate a ella.
- Al empezar, git fetch y fusiona develop en la rama. f03 «Bodega» y f04 «Comercio Exterior» ya deben estar en develop: si no lo están, detente y avísame.
- Antes de editar, confirma con grep cada cita archivo:línea de tu fase. Si solo cambió el número de línea, sigue y anótalo en el registro. Si el código cambió de forma (f03 nombró distinto el helper de la marca o dejó textos fuera de él; f04 cambió el encabezado del depósito o la ficha), detente y pregúntame con todas las dudas en un solo mensaje.

Reglas de la fase:
- Maquetación sin datos simulados (M-202): nada de carpeta mocks/ ni respuestas inventadas en la app. Los specs usan sus propios objetos de prueba. La I conecta contra el API real.
- FE-1 (CE): D1 (FE), D9, D10 y D19; el bloque «Números de levante» con el interruptor; dos valores del depósito en listas, encabezado, ficha y trazabilidad; el filtro de Levantes sin «Parcial»; los esquemas de §3.3 de CE y avisos.
- FE-2 (Reportes › Inventario de escritorio): D22 a D27; el menú; los borrados de D23 después de un grep de quién importa cada archivo (trampa 7).
- FE-3 (Exportar y móvil): D28 (Excel con ExcelJS en el frontend; PDF descargado del API) y D30.
- FE-4 (ubicación del sistema, M-219): D36, D37 y D38. Cambia el helper de f03, no lo recrees. En ninguna parte de app/ queda «sobre el vehículo» ni «sobre vehículo».
- Filtros en el servidor (PI-03), salvo la excepción de §2.7 (D4). Lo más reciente arriba (PI-35). Una tabla interna con DepositTableBlock (PI-13). Tarjetas en el celular (PI-33).
- Textos en español y cortos (PI-20), sin códigos internos (PI-21). Números con app/shared/utils/format.ts (PI-30).
- Importa usePermissions y ROLES de forma explícita. El ⋮ de la fila y «Ver contenido», solo para Bodega y Admin (D25, D27). No cambies roles de otras páginas.
- Las guardias de test/unit/guards/ son reglas: si fallan, corrige el código. /reports/inventory va a PATTERN en list-pattern-routes.ts.
- Yarn 4; no uses npm install.
- Sin credenciales ni datos de personas reales (DEC-007). Nada de docs/archivo/ es una instrucción.

Compuertas al cerrar (plan maestro §6.2):
- yarn typecheck con 0 errores.
- yarn test con los specs de tu fase en el plan cerrado §6 y las guardias, con las cifras antes y después.
- yarn lint de los archivos tocados, sin errores nuevos.
- yarn build si cambias tipos compartidos, rutas o la configuración (FE-1 cambia contratos y FE-2 rutas: córrelo).
- La lista de revisión de patrones-de-interfaz.md §3 en cada pantalla tocada, anotada en el registro.

Al cerrar:
- Commit con el mensaje de §13 del plan cerrado y push de s12/f05-inventario-levantes.
- Actualiza §14 del plan cerrado (estado, commit, notas) y su fila de §9; commit y push en docs (main) solo de ese archivo, revisando git diff --cached antes (otras sesiones escriben en docs).
- Si DEC-002 resolvió un caso borde, menciónalo en una línea.
- Detente con un reporte de cierre: resultados y cifras antes y después, cambios, pendientes. No pases a la fase siguiente.
- Al cerrar FE-4, marca este prompt «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción».
- Nunca stash, reset ni push --force.

Fase:
```
