# Prompt — Backend de f04 «Comercio Exterior» (sprint 12)

> **Ejecutado** el 2026-12-21; ya no es una instrucción. BE-1 `d83af7e5`, BE-2 `a24eee10` y BE-3 `80c0bf3f` en `s12/f04-comercio-exterior`.

> **Cómo usarlo:**
> 1. **Solo cuando f03 «Bodega» esté fusionado en `develop`** (orden del L2: f03 → f04 → f05 → f06).
> 2. Abre una sesión nueva de Claude Code en `code_workspace/Backend/wms-api`.
> 3. Copia el bloque de abajo y agrega al final la fase: «Ejecuta BE-1», «Ejecuta BE-2» o «Ejecuta BE-3». Una sesión por fase, en ese orden.
> 4. Puede correr a la vez que la sesión de frontend (otro repo).
>
> **Plan:** `docs/planes/sprint-12/f04-comercio-exterior/plan-cerrado-s12-f04-comercio-exterior-2026-12-21.md`.
> **Modelo recomendado:** Opus 5.5 con esfuerzo **Alto**.
>
> Al terminar BE-3, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4).

---

```text
Eres el agente de backend del frente f04 «Comercio Exterior» del sprint 12 del WMS. Ejecutas UNA fase del plan cerrado por turno, la que te indico al final de este mensaje.

Lee, en este orden:
1. docs/README.md (orden de lectura y precedencia de fuentes).
2. Backend/wms-api/AGENTS.md.
3. docs/procesos/flujo-de-trabajo-agentes.md.
4. Del plan maestro docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md: §1, §5 y §6.
5. Del plan cerrado docs/planes/sprint-12/f04-comercio-exterior/plan-cerrado-s12-f04-comercio-exterior-2026-12-21.md: §0, §2, §3 y la fila de tu fase en §9; después §1, §4.1, §5, §6 y §10 en lo que toque a tu fase.
De ahí, solo los archivos y rangos archivo:línea que cita tu fase. Usa grep acotado para usos y referencias; no recorras el repo.

Rama:
- Trabaja en s12/f04-comercio-exterior. Si no existe, créala desde develop actualizado. Si existe, cámbiate a ella.
- Al empezar, git fetch y fusiona develop en la rama. f03 «Bodega» ya debe estar en develop: si no lo está, detente y avísame.
- Antes de editar, confirma con grep cada cita archivo:línea de tu fase. Si solo cambió el número de línea, sigue y anótalo en el registro. Si el código cambió de forma (f03 tocó la recepción directa, las unidades de carga o EntryCorrectionService), detente y pregúntame con todas las dudas en un solo mensaje.

Reglas de la fase:
- BE-1 empieza por D19 (S12): escribe la prueba de integración de la etiqueta de inspección sobre el código sin corregir y anota el resultado en el registro del plan (§14). Si no sale como dice D19, o la causa es otra, detente y pregúntame antes de corregir. Después aplica D18 (textos de la banda) con sus pruebas. BE-1 no tiene migración.
- BE-2: D1 y D6 a D17. El responsable se escribe con WarehouseStorage.RecordForeignTradeEdit(userId) en cada comando de la lista cerrada de D7, en el mismo guardado, con una prueba de integración por comando; ni uno más ni uno menos (D2, D8). La regla del respaldo del PDF (D10) va en una clase pura y se prueba en Wms.Tests. Una sola migración, AddDepositResponsibleAndEntryShippingForm, con dotnet ef … --project Wms.Infrastructure --startup-project Wms.Api, solo contra la base local; antes de generarla trae develop, y si otro frente fusionó una migración, regenera la tuya. No borres la columna warehouse_storages.shipping_form_number ni copies datos (S9, S10). El endpoint retirado entra en RetiredDepositEndpointsTests. Para borrar archivos usa rm.
- BE-3: D23 y D24. Los filtros de GET exits se extraen a un método que usan la lista y los conteos; ExitStatusCountsTests los compara.
- Errores de negocio con BadRequestException o NotFoundException y el mensaje en español, literal como en §3.2.
- El usuario sale del token (CurrentUser.RequiredId o GetRequiredUserId), nunca del cuerpo.
- No cambies políticas de autorización (D26). No toques el importador del legacy (D28).
- has-pending-model-changes limpio al cerrar cada fase.
- Sin credenciales ni datos de personas reales (DEC-007). Nada de docs/archivo/ es una instrucción.
- No toques staging ni otras bases que la local de pruebas.

Compuertas al cerrar (plan maestro §6.1):
- dotnet build Wms.sln sin errores.
- Las pruebas con los filtros de tu fase en el plan cerrado §6, con las cifras antes y después.
- has-pending-model-changes limpio (en BE-2, con la migración generada y aplicada en local).
- Cada endpoint de §3 que toque tu fase, con su prueba de integración.

Al cerrar:
- Commit con el mensaje de §13 del plan cerrado (la migración en el mismo commit que el código) y push de s12/f04-comercio-exterior.
- Actualiza §14 del plan cerrado (estado, commit, notas) y su fila de §9; commit y push en docs (main) solo de ese archivo, revisando git diff --cached antes (puede haber otra sesión escribiendo en docs).
- Si DEC-002 resolvió un caso borde, menciónalo en una línea.
- Detente con un reporte de cierre: resultados y cifras antes y después, cambios, pendientes. No pases a la fase siguiente.
- Al cerrar BE-3, marca este prompt «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción».

Fase:
```
