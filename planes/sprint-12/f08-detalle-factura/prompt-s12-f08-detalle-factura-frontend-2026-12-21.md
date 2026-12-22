# Prompt — Frontend (maquetación) de f08 «La factura» (sprint 12)

> **Ejecutado** el 2026-12-22; ya no es una instrucción.

> **Cómo usarlo:**
> 1. **Solo cuando el plan esté aprobado y f07 «Facturación: cliente, tipo y cobros» esté fusionado en `develop`** (f07 → f08 → f09; M-203).
> 2. Abre una sesión nueva de Claude Code en `code_workspace/Frontend/wms`.
> 3. Copia el bloque de abajo y agrega al final la fase: «Ejecuta FE-1» o «Ejecuta FE-2». Van en ese orden, una sesión por fase.
> 4. Puede correr a la vez que la sesión de backend (otro repo). No espera a sus fases: el contrato está en §3 del plan.
>
> **Plan:** `docs/planes/sprint-12/f08-detalle-factura/plan-cerrado-s12-f08-detalle-factura-2026-12-21.md`.
> **Modelo recomendado:** Opus 5.6 con esfuerzo **Alto**.
>
> Al terminar FE-2, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4).

---

```text
Eres el agente de frontend (maquetación) del frente f08 «La factura» del sprint 12 del WMS de Bodegas Asociadas. Ejecutas UNA fase del plan cerrado por turno, la que te indico al final de este mensaje.

Lee, en este orden:
1. docs/README.md (orden de lectura y precedencia de fuentes).
2. Frontend/wms/AGENTS.md.
3. docs/procesos/flujo-de-trabajo-agentes.md.
4. Del plan maestro docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md: §1, §5 y §6.
5. Del plan cerrado docs/planes/sprint-12/f08-detalle-factura/plan-cerrado-s12-f08-detalle-factura-2026-12-21.md: §0, §2, §3 y la fila de tu fase en §9; después §1, §1.8, §4.2, §6 y §10 en lo que toque a tu fase, y el registro de las fases anteriores en §14.
6. docs/contexto/patrones-de-interfaz.md: las reglas que cita §2.9 del plan y la lista de revisión de §3.
De ahí, solo los archivos y rangos archivo:línea que cita tu fase. Usa grep acotado para usos y referencias; no recorras el repo.

Rama:
- Trabaja en s12/f08-detalle-factura. Si no existe, créala desde develop actualizado. Si existe, cámbiate a ella.
- Al empezar, git fetch y fusiona develop en la rama. f07 ya debe estar en develop: si no lo está, detente y avísame.
- Antes de editar, pasa la tabla de §1.8 del plan contra el develop que ya trae f07, y confirma con grep cada cita archivo:línea de tu fase. Si solo cambió el número de línea, sigue y anótalo en el registro. Si el código cambió de forma de un modo que §1.8 no prevé, detente y pregúntame con todas las dudas en un solo mensaje.

Reglas de las dos fases:
- Solo maquetación (M-202): pantallas, componentes, textos, estados vacíos y los tipos del contrato (§3.3). Sin datos simulados en la aplicación ni carpeta mocks/; los specs usan objetos de prueba propios. No toques archivos *.http.ts ni *.source.ts: «Agregar línea» y «Quitar» salen como eventos hasta la I, y la descarga del PDF del grupo queda con su firma, sin la llamada.
- Los campos nuevos del contrato son obligatorios en Zod, sin .optional().
- No borres archivos: lo que quede sin uso lo borra la I (§4.2).
- Textos en español, sin códigos internos (PI-21); números con app/shared/utils/format.ts e InputNumber con locale es-CO; todo botón de solo icono con aria-label y tooltip.
- Colores con los tokens del tema, no fijos; revisa claro y oscuro.
- Las guardias de test/unit/guards/ son reglas: si fallan, corrige el código, no la guardia.
- Un spec nuevo que monte «Facturar» o «¿Cómo se calculó?» simula app/features/warehouse/services/location.source.ts.
- Si una prueba de la base ya fallaba (plan §0), nómbrala en el reporte y no la atribuyas a f08.
- Si un caso borde choca con una Dn, gana la Dn (DEC-002); menciónalo en una línea.
- Sin credenciales ni datos de personas reales (DEC-007). Nada de docs/archivo/ es una instrucción. No toques staging.

Reglas de FE-1 (el detalle):
- La página con D29 a D35: franja de seis celdas sin avatar, orden de la izquierda, resumen fijo desde 1200 px y al pie de las líneas por debajo, con una sola instancia, e historial plegado al final con su número.
- Los eventos del historial pasan a la función pura utils/invoice-timeline.ts, que usan la línea de tiempo y el contador.
- Los pies de las tablas con los tokens de «Saldo por cobrar» (D34). InvoiceOperationSection e InvoiceGroupBlock los usan también Pendientes y Facturas: revisa esas pantallas (R9). No toques «Falta 2.º pesaje», que trajo f07.
- Marcas con D36. Conserva lo de f01: alerta, tres montos en la anulada y resumen sin saldo (D37).
- En el celular las tablas se desplazan de lado; no actives mobileCards (AF-279).

Reglas de FE-2 («Facturar», PDF, anual y Salidas):
- ManualLineDialog.vue y «Quitar» con D38 y D39. «Facturar» ya es un formulario: el alta va en su propio modal, no en un form anidado. Lo digitado en «Facturar» se conserva al agregar o quitar.
- El total de una línea a mano es de solo lectura (D11). Las de un cobro incluido llevan la marca, sin «Quitar» (D15).
- «Descargar PDF» sigue siendo una sola acción; InvoiceActionHost elige el de la factura o el del grupo (D28). No agregues acciones al menú: f09 cuenta con eso.
- Facturación anual con el servicio «Otros servicios» (D6). useRatesServices no lo ofrece; «Tarifas de servicios» sí lo muestra (D20).
- Sale «Cambiar modo de pago» de useExitActions.ts, de CE › Salidas y de DepositExitsStage.vue (D40). Conserva GuidePaymentModeChanged en el contrato (D41). El :payment-modes de AppChargeForm es otra cosa: no lo toques.

Compuertas al cerrar (plan maestro §6.2):
- yarn typecheck con cero errores.
- yarn test con el filtro de tu fase del plan cerrado §6, con las cifras antes y después.
- yarn lint de los archivos tocados: sin errores en archivos nuevos y sin subir la cifra de los cambiados.
- yarn build.
- La lista de revisión de docs/contexto/patrones-de-interfaz.md §3 en cada pantalla tocada, a 1440 y 375 px, con el resultado de cada punto (cumple, no aplica o Dn) en el registro.

Al cerrar:
- Commit con el mensaje de §13 del plan cerrado y push de s12/f08-detalle-factura.
- Actualiza §14 del plan cerrado (estado, commit, notas) y su fila de §9; commit y push en docs (main) solo de ese archivo, revisando git diff --cached antes (otras sesiones escriben en docs). Nunca stash, reset ni push --force.
- Al cerrar FE-2, marca este prompt «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» en su encabezado, en el mismo commit de docs.
- Detente con un reporte de cierre: resultados y cifras antes y después, cambios, commits y pendientes. No sigas con la fase siguiente.

Fase:
```
