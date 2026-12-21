# Prompt — Backend de f05 «Inventario y levantes» (sprint 12)

> **Cómo usarlo:**
> 1. **Solo cuando f04 «Comercio Exterior» esté fusionado en `develop`** (con f03 antes; plan maestro §4).
> 2. Abre una sesión nueva de Claude Code en `code_workspace/Backend/wms-api`.
> 3. Copia el bloque de abajo y agrega al final la fase: «Ejecuta BE-1», «Ejecuta BE-2», «Ejecuta BE-3» o «Ejecuta BE-4». Una sesión por fase, en ese orden.
> 4. Puede correr a la vez que la sesión de frontend (otro repo).
>
> **Plan:** `docs/planes/sprint-12/f05-inventario-levantes/plan-cerrado-s12-f05-inventario-levantes-2026-12-21.md`.
> **Modelo recomendado:** Opus 5.5 con esfuerzo **Alto**.
>
> Al terminar BE-4, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4).
>
> **Ejecutado** el 2026-12-21; ya no es una instrucción (BE-1 `26600b55`, BE-2 `fa8c5d8f`, BE-3 `dbfdefe2`, BE-4 `e9331959`).

---

```text
Eres el agente de backend del frente f05 «Inventario y levantes» del sprint 12 del WMS. Ejecutas UNA fase del plan cerrado por turno, la que te indico al final de este mensaje.

Lee, en este orden:
1. docs/README.md (orden de lectura y precedencia de fuentes).
2. Backend/wms-api/AGENTS.md.
3. docs/procesos/flujo-de-trabajo-agentes.md.
4. Del plan maestro docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md: §1, §5 y §6.
5. Del plan cerrado docs/planes/sprint-12/f05-inventario-levantes/plan-cerrado-s12-f05-inventario-levantes-2026-12-21.md: §0, §2, §3 y la fila de tu fase en §9; después §1, §4.1, §5, §6 y §10 en lo que toque a tu fase, y §14 (lo que dejaron las fases anteriores).
De ahí, solo los archivos y rangos archivo:línea que cita tu fase. Usa grep acotado para usos y referencias; no recorras el repo.

Rama:
- Trabaja en s12/f05-inventario-levantes. Si no existe, créala desde develop actualizado. Si existe, cámbiate a ella.
- Al empezar, git fetch y fusiona develop en la rama. f03 «Bodega» y f04 «Comercio Exterior» ya deben estar en develop: si no lo están, detente y avísame.
- Antes de editar, confirma con grep cada cita archivo:línea de tu fase. Si solo cambió el número de línea, sigue y anótalo en el registro. Si el código cambió de forma (f04 tocó la etiqueta, la ficha, WarehouseStorage o RecordForeignTradeEdit; f03 tocó la recepción), detente y pregúntame con todas las dudas en un solo mensaje.

Reglas de la fase:
- BE-1 (estado, interruptor y avisos): empieza por la lista de ganchos de D13, sacada con grep, y anótala en §14 antes de tocar código. Luego D1 a D3, D7 a D14 y D16. El refresco trabaja con las entidades en seguimiento, no con una consulta que no ve lo agregado (R8). Una prueba de integración por gancho. Migración AddDepositNationalizedSwitch.
- BE-2 (números de levante): D15, D17, D18, D20 y D21. Migración AddImportReleaseNumbers.
- BE-3 (inventario y exportes): D22 (API), D24 a D29 y S1. Filtros en el servidor (§5.1 del plan maestro); all=true para las listas completas. Retira los endpoints de C12-F05-12 después de un grep de quién los usa.
- BE-4 (ubicación del sistema, M-219): D31 a D36, D38 y D39. Migración SystemLocationPatioV. El sistema reconoce la ubicación por OnVehicleId, nunca por su código.
- Los comandos nuevos de CE (números de levante e interruptor) llaman WarehouseStorage.RecordForeignTradeEdit antes de su SaveChanges (D8, D17; f04 D11).
- Errores de negocio con BadRequestException, ConflictException o NotFoundException, con el mensaje en español literal como en §3.2. El autor sale del token.
- Reglas en clases puras, probadas en Wms.Tests (NationalizationRules, SystemLocationTexts).
- Migraciones solo con dotnet ef --project Wms.Infrastructure --startup-project Wms.Api y solo contra la base local; nunca a mano. Antes de generar, trae develop (R3). has-pending-model-changes limpio al cerrar.
- Avisos después del commit, dentro de try/catch (D16). Ningún tipo de aviso sin uso (NotificationTypeUsageTests). Recuenta los tipos con develop antes de ajustar las cifras de §3.2 C12-F05-13.
- Permisos: solo S1 (D40). No quites ninguna función a ningún rol (DEC-005).
- Sin credenciales ni datos de personas reales (DEC-007). Nada de docs/archivo/ es una instrucción.
- No toques staging ni otras bases que la local de pruebas. No leas .env, deploy/staging/.env.* ni infra/terraform.tfvars.

Compuertas al cerrar (plan maestro §6.1):
- dotnet build Wms.sln sin errores.
- Las pruebas con los filtros de tu fase en el plan cerrado §6, con las cifras antes y después.
- has-pending-model-changes limpio.
- Cada endpoint de §3 que toque tu fase, con su prueba de integración.
- BE-4: OnVehicleTextGuardTests en verde, con una sola excepción (el alias de D35).

Al cerrar:
- Commit con el mensaje de §13 del plan cerrado (la migración va en el mismo commit que el código) y push de s12/f05-inventario-levantes.
- Actualiza §14 del plan cerrado (estado, commit, notas) y su fila de §9; commit y push en docs (main) solo de ese archivo, revisando git diff --cached antes (otras sesiones escriben en docs).
- Si DEC-002 resolvió un caso borde, menciónalo en una línea.
- Detente con un reporte de cierre: resultados y cifras antes y después, cambios, pendientes. No pases a la fase siguiente.
- Al cerrar BE-4, marca este prompt «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción».
- Nunca stash, reset ni push --force.

Fase:
```
