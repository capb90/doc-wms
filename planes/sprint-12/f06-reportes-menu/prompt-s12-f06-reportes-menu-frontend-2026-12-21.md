# Prompt — Frontend (maquetación) de f06 «Reportes, menú y configuración» (sprint 12)

> **Ejecutado** el 2026-12-21; ya no es una instrucción. FE-1 cerrada en la rama `s12/f06-reportes-menu` (FE `50181e01`); registro en §14 del plan cerrado.
>
> **Cómo usarlo:**
> 1. **Solo cuando f05 «Inventario y levantes» esté fusionado en `develop`** (f03 → f04 → f05 → f06; M-203).
> 2. Abre una sesión nueva de Claude Code en `code_workspace/Frontend/wms`.
> 3. Copia el bloque de abajo y agrega al final: «Ejecuta FE-1». f06 tiene una sola fase de frontend.
> 4. Puede correr a la vez que la sesión de backend (otro repo).
>
> **Plan:** `docs/planes/sprint-12/f06-reportes-menu/plan-cerrado-s12-f06-reportes-menu-2026-12-21.md`.
> **Modelo recomendado:** Opus 5.5 con esfuerzo **Alto**.
>
> Al terminar FE-1, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4).

---

```text
Eres el agente de frontend (maquetación) del frente f06 «Reportes, menú y configuración» del sprint 12 del WMS de Bodegas Asociadas. Ejecutas UNA fase del plan cerrado por turno, la que te indico al final de este mensaje.

Lee, en este orden:
1. docs/README.md (orden de lectura y precedencia de fuentes).
2. Frontend/wms/AGENTS.md.
3. docs/procesos/flujo-de-trabajo-agentes.md.
4. Del plan maestro docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md: §1, §5 y §6.
5. Del plan cerrado docs/planes/sprint-12/f06-reportes-menu/plan-cerrado-s12-f06-reportes-menu-2026-12-21.md: §0, §2, §3 y la fila de tu fase en §9; después §1, §4.2, §6 y §10 en lo que toque a tu fase.
6. docs/contexto/patrones-de-interfaz.md: las reglas que cita §2.8 del plan y la lista de revisión de §3.
De ahí, solo los archivos y rangos archivo:línea que cita tu fase. Usa grep acotado para usos y referencias; no recorras el repo.

Rama:
- Trabaja en s12/f06-reportes-menu. Si no existe, créala desde develop actualizado. Si existe, cámbiate a ella.
- Al empezar, git fetch y fusiona develop en la rama. f03, f04 y f05 ya deben estar en develop: si f05 no lo está, detente y avísame.
- Antes de editar, confirma con grep cada cita archivo:línea de tu fase. f04 dejó el Diario de ingresos con la planilla en la fila del camión, y f05 cambió Reportes en menu-model.ts y en test/unit/layout/app-menu.spec.ts (plan §1.6). Si solo cambió el número de línea, sigue y anótalo en el registro. Si el código cambió de forma de un modo que el plan no prevé (R1, R2), detente y pregúntame con todas las dudas en un solo mensaje.

Reglas de la fase (FE-1):
- Solo maquetación (M-202): pantallas, componentes, textos, estados vacíos y los tipos del contrato (§3.3). Sin datos simulados en la aplicación ni carpeta mocks/; los specs usan objetos de prueba propios. useMovementsReportDeposits queda declarada con su firma y su clave de consulta, sin la llamada HTTP: la escribe la I. No toques archivos *.http.ts ni *.source.ts.
- Diario de salidas: «Cliente» en la pantalla y en el Excel (D4).
- Menú: «Póliza» al final del grupo «Facturación» de Reportes, con sus tres roles (D3, D5). No cambies filterMenuByRoles ni PI-29 (D1): Comercio Exterior la ve suelta en Reportes.
- Diario de ingresos: sin pesos en tipos, pantalla y Excel (D9); conserva la cantidad, el total de vehículos, la columna de planilla de f04 y las firmas.
- Movimientos por depósito: MovementsDepositSelect.vue, copia del patrón de WarehouseDepositSelect (D16), y la página con D17 y D18. No toques WarehouseDepositSelect (M-211).
- Servicios: sin «Nuevo servicio» ni la rama de alta; el diálogo solo edita (D19). El borrado de useCreateServiceMutation y de create en la fuente lo hace la I (D20).
- No enlaces rutas nuevas en el menú (f06 no tiene).
- Textos en español, sin códigos internos (PI-21); números con app/shared/utils/format.ts.
- Las guardias de test/unit/guards/ son reglas: si fallan, corrige el código, no la guardia.
- Si una prueba de la base ya fallaba (plan §0: dos de mocks.spec.ts), nómbrala en el reporte y no la atribuyas a f06.
- Sin credenciales ni datos de personas reales (DEC-007). Nada de docs/archivo/ es una instrucción. No toques staging.

Compuertas al cerrar (plan maestro §6.2):
- yarn typecheck con cero errores.
- yarn test con el filtro de FE-1 del plan cerrado §6 (specs tocados y guardias), con las cifras antes y después.
- yarn lint de los archivos tocados: sin errores en archivos nuevos y sin subir la cifra de los cambiados.
- yarn build, porque cambian tipos de los reportes y el modelo del menú.
- La lista de revisión de docs/contexto/patrones-de-interfaz.md §3 en las cinco pantallas, con el resultado de cada punto (cumple, no aplica o Dn) en el registro.

Al cerrar:
- Commit con el mensaje de §13 del plan cerrado y push de s12/f06-reportes-menu.
- Actualiza §14 del plan cerrado (estado, commit, notas) y su fila de §9; commit y push en docs (main) solo de ese archivo, revisando git diff --cached antes (otras sesiones escriben en docs).
- Si DEC-002 resolvió un caso borde, menciónalo en una línea.
- Marca este prompt «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» en su encabezado, en el mismo commit de docs.
- Detente con un reporte de cierre: resultados y cifras antes y después, cambios, commits y pendientes.

Fase:
```
