# Prompt — Frontend (maquetación) de f09 «Alertas y acciones visibles» (sprint 12)

> **Ejecutado** el 2026-12-22; ya no es una instrucción.

> **Cómo usarlo:**
> 1. **Solo cuando f08 «Detalle de la factura» esté fusionado en `develop`** (f07 → f08 → f09; M-203).
> 2. Abre una sesión nueva de Claude Code en `code_workspace/Frontend/wms`.
> 3. Copia el bloque de abajo y agrega al final: «Ejecuta FE-1». f09 tiene una sola fase de frontend.
> 4. Puede correr a la vez que la sesión de backend (otro repo).
>
> **Plan:** `docs/planes/sprint-12/f09-alertas-acciones/plan-cerrado-s12-f09-alertas-acciones-2026-12-21.md`.
> **Esfuerzo recomendado:** Alto.
>
> Al terminar FE-1, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4).

---

```text
Eres el agente de frontend (maquetación) del frente f09 «Alertas y acciones visibles» del sprint 12 del WMS de Bodegas Asociadas. Ejecutas UNA fase del plan cerrado por turno, la que te indico al final de este mensaje.

Lee, en este orden:
1. docs/README.md (orden de lectura y precedencia de fuentes).
2. Frontend/wms/AGENTS.md.
3. docs/procesos/flujo-de-trabajo-agentes.md.
4. Del plan maestro docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md: §1, §5 y §6.
5. Del plan cerrado docs/planes/sprint-12/f09-alertas-acciones/plan-cerrado-s12-f09-alertas-acciones-2026-12-21.md: §0, §2, §3 y la fila de tu fase en §9; después §1.4 a §1.7, §4.2, §6.2 y §10 en lo que toque a tu fase.
6. docs/contexto/patrones-de-interfaz.md: las reglas que cita §2 del plan y la lista de revisión de §3.
De ahí, solo los archivos y rangos archivo:línea que cita tu fase. Usa grep acotado para usos y referencias; no recorras el repo.

Rama:
- Trabaja en s12/f09-alertas-acciones. Si no existe, créala desde develop actualizado. Si existe, cámbiate a ella.
- Al empezar, git fetch y fusiona develop en la rama. f07 y f08 ya deben estar en develop: si f08 no lo está, detente y avísame.
- Pasa la tabla de §1.7 y confirma con grep cada cita archivo:línea de tu fase. Se espera que f08 haya retirado «Cambiar modo de pago» de Salidas (no lo repongas) y que «Descargar PDF» baje el PDF del grupo cuando toca. Una acción nueva entra en el ⋮. Si solo cambió el número de línea, sigue y anótalo en el registro. Si el código cambió de forma de un modo que el plan no prevé, detente y pregúntame con todas las dudas en un solo mensaje.

Reglas de la fase (FE-1):
- AppRowActions gana la propiedad aditiva primary (D17, D18). Sin ella, el componente se comporta igual que hoy: no edites los casos que ya tiene su spec, agrega los nuevos. No toques las demás tablas que lo usan.
- Báscula: «Imprimir» y «Cerrar sin repesaje» o «Repesar» (D19). La fila anulada sigue sin acciones.
- CE › Salidas: «Ver» y «Completar» o «Descargar guía» (D20). «Completar» reemplaza a «Editar» en la lista común, así que también cambia en la etapa Salidas del depósito y en el panel de la salida, donde sigue dentro del ⋮ (D4, D21). El título del formulario no cambia.
- Facturas y Archivadas: invoicePrimaryActions(invoice, scope) en invoice-action-rules.ts; InvoiceTableRowActions recibe scope (D22 a D24). Usa isPaidCashSaleToIssue, no copies la regla.
- Una acción a la vista no se repite en el ⋮, y el ⋮ no sale si queda vacío.
- Recepción: «Finalizar montacargas» con severity "warn" y «Montacargas» con severity "secondary", en tabla y en tarjeta (D26, D27).
- Detalle del depósito: «Confirmar» como botón principal entre «Volver» y «Acciones», solo en Borrador, y fuera del menú (D28). El diálogo de requisitos no cambia.
- Solo maquetación (M-202), aunque aquí los datos ya llegan: sin datos simulados en la aplicación ni carpeta mocks/. No toques archivos *.http.ts ni *.source.ts. No cambies roles ni el menú de la app.
- Mide Facturas a 1440 px antes y después (R5). Si ahora se desplaza de lado, reduce la separación entre botones; si no basta, no quites columnas: dilo en el reporte.
- Un spec nuevo que monte una pantalla de Facturación simula app/features/warehouse/services/location.source.ts (FE 9a57ffa4).
- Textos en español, sin códigos internos (PI-21). Las guardias de test/unit/guards/ son reglas: si fallan, corrige el código, no la guardia.
- Si una prueba de la base ya fallaba, compruébalo en develop, nómbrala en el reporte y no la atribuyas a f09.
- Sin credenciales ni datos de personas reales (DEC-007). Nada de docs/archivo/ es una instrucción. No toques staging. Nunca stash, reset ni push --force.

Compuertas al cerrar (plan maestro §6.2):
- yarn typecheck con cero errores.
- yarn test con el filtro de §6.2 del plan cerrado, con las cifras antes y después.
- yarn lint de los archivos tocados: sin errores en archivos nuevos y sin subir la cifra de los cambiados.
- yarn build, porque cambian tipos compartidos.
- La lista de revisión de docs/contexto/patrones-de-interfaz.md §3 en los tres historiales de Báscula, CE › Salidas, Facturas, Archivadas, Bodega › Recepción y el detalle del depósito, con el resultado de cada punto (cumple, no aplica o Dn) en el registro.

Al cerrar:
- Commit con el mensaje de §13 del plan cerrado y push de s12/f09-alertas-acciones.
- Actualiza §14 del plan cerrado (estado, commit, notas) y su fila de §9; marca este prompt «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción». Commit y push en docs (main) solo de esos dos archivos, revisando git diff --cached antes (otras sesiones escriben en docs).
- Si DEC-002 resolvió un caso borde, menciónalo en una línea.
- Detente con un reporte de cierre: resultados y cifras antes y después, cambios, commits y pendientes.

Fase:
```
