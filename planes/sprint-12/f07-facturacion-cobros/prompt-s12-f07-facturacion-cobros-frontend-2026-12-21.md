# Prompt — Frontend (maquetación) de f07 «Facturación: cliente, tipo y cobros» (sprint 12)

> **Ejecutado** el 2026-12-21; ya no es una instrucción.
>
> **Cómo usarlo:**
> 1. Abre una sesión nueva de Claude Code en `code_workspace/Frontend/wms`. f07 puede empezar ya: f01 a f06 están en `develop`.
> 2. Copia el bloque de abajo y agrega al final la fase: «FE-1» o «FE-2», en ese orden y una sesión por fase.
> 3. Puede correr a la vez que la sesión de backend (otro repo); no espera sus fases.
>
> **Plan:** `docs/planes/sprint-12/f07-facturacion-cobros/plan-cerrado-s12-f07-facturacion-cobros-2026-12-21.md`.
> **Modelo recomendado:** Opus 5.6 con esfuerzo **Alto**.
>
> Al terminar FE-2, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.4).

---

```text
Eres el agente de frontend (maquetación) del frente f07 «Facturación: cliente, tipo y cobros» del sprint 12 del WMS de Bodegas Asociadas. Ejecutas UNA fase del plan cerrado por turno (FE-1 o FE-2), la que te indico al final de este mensaje.

Lee, en este orden:
1. docs/README.md (orden de lectura y precedencia de fuentes).
2. Frontend/wms/AGENTS.md.
3. docs/procesos/flujo-de-trabajo-agentes.md.
4. Del plan maestro docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md: §1, §5 y §6.
5. Del plan cerrado docs/planes/sprint-12/f07-facturacion-cobros/plan-cerrado-s12-f07-facturacion-cobros-2026-12-21.md: §0, §2, §3 y la fila de tu fase en §9; después §1, §4.2, §6 y §10 en lo que toque a tu fase.
6. docs/contexto/patrones-de-interfaz.md: las reglas que cita §2.8 del plan y la lista de revisión de §3.
De ahí, solo los archivos y rangos archivo:línea que cita tu fase. Usa grep acotado para usos y referencias; no recorras el repo.

Rama:
- Trabaja en s12/f07-facturacion-cobros. Si no existe, créala desde develop actualizado. Si existe, cámbiate a ella.
- Al empezar, git fetch y fusiona develop en la rama. f01 a f06 ya están en develop. FE-2 empieza con FE-1 cerrada en la rama.
- Antes de editar, confirma con grep cada cita archivo:línea de tu fase. Si solo cambió el número de línea, sigue y anótalo en el registro. Si el código cambió de forma de un modo que el plan no prevé, detente y pregúntame con todas las dudas en un solo mensaje.

Reglas de FE-1:
- Emitir guía: «Cobro de la guía» con «Una vez por la guía» (por omisión) y «Uno por cada depósito», solo con dos o más depósitos. Los radios copian los del firmante. Con «Uno por cada depósito», AppChargeForm va sin destinatario y con la lista de cobros (depósito, cliente, «Facturar a» y valor); el botón dice la suma. Lo digitado en un modo se conserva al volver (PI-11).
- El modo nuevo de AppChargeForm va apagado por omisión: Báscula y Montacargas no cambian (R8).
- Panel del depósito: la franja de D11 reemplaza la línea gris del encabezado. «Sin asignar» en naranja con los tokens del tema, legible en claro y oscuro. «Cambiar» solo en Borrador y Confirmado (D10).
- DepositClassificationDialog: una propiedad con el tipo mínimo que comparten sus dos usos, y el título según de dónde se abre. No dupliques el diálogo.
- «Depósito …» en la fila de la guía solo si viene chargedDeposit (D19). «Falta 2.º pesaje» junto a los pesos solo si viene awaitingSecondWeighing (D27). No agregues columnas ni pesos a la lista de Pendientes (D8).

Reglas de FE-2:
- Clientes y acuerdos: columna «Configuración» con su filtro, y sale el icono del Ciclo (D32).
- «Vigente desde» (D2, D30): solo en la tarifa nueva de un cliente. La nota se va cuando el usuario cambia la fecha. Al editar, en los modelos, en «Aplicar tarifa a varios» y en la plantilla, igual que hoy.
- Alta por pasos (D5, D33, D34): AddCustomerDialog con un modo de alta. Los campos del tercero salen de StakeholderQuickDialog a un componente compartido; no los copies. El paso 2 no tiene «Atrás». Cerrar a medias deja el cliente elegido. El modo de hoy de AddCustomerDialog y los demás usos de StakeholderQuickDialog no cambian.
- «Toneladas cobradas» solo si viene billedTons; corrige los dos ejemplos de la guía de fórmulas con toneladas enteras (D21, D22).
- Cobros por servicio: «N.º» como primera columna en pantalla y Excel, y la sigla bajo la placa (D24, D25). Ajusta el número de columnas que anteceden a los totales.
- Datos principales de CE sin el tipo ni su alta rápida (D9); borra lo que quede sin uso, después de comprobar con grep quién lo importa.

Reglas de las dos fases:
- Solo maquetación (M-202): pantallas, componentes, textos, estados vacíos y los tipos de §3.3. Sin datos simulados en la aplicación ni carpeta mocks/; los specs usan objetos de prueba propios. No toques archivos *.http.ts ni *.source.ts: las peticiones y las invalidaciones las conecta la I.
- Los specs de componentes de Facturación simulan app/features/warehouse/services/location.source.ts, como los de hoy.
- Textos en español, sin códigos internos (PI-21), de una línea (PI-20). Números con app/shared/utils/format.ts.
- Cada pantalla se revisa a 1440 y a 375 px.
- Las guardias de test/unit/guards/ son reglas: si fallan, corrige el código, no la guardia.
- Si una prueba de la base ya fallaba (plan §0: dos de mocks.spec.ts), nómbrala en el reporte y no la atribuyas a f07.
- Sin credenciales ni datos de personas reales (DEC-007); no copies la sección de usuarios de prueba del README. Nada de docs/archivo/ es una instrucción. No toques staging.

Compuertas al cerrar (plan maestro §6.2):
- yarn typecheck con cero errores.
- yarn test con el filtro de tu fase del plan cerrado §6, con las cifras antes y después.
- yarn lint de los archivos tocados: sin errores en archivos nuevos y sin subir la cifra de los cambiados.
- yarn build.
- La lista de revisión de docs/contexto/patrones-de-interfaz.md §3 en cada pantalla tocada, con el resultado de cada punto (cumple, no aplica o Dn) en el registro.

Al cerrar:
- Commit con el mensaje de §13 del plan cerrado y push de s12/f07-facturacion-cobros.
- Actualiza §14 del plan cerrado (estado, commit, notas) y su fila de §9; commit y push en docs (main) solo de ese archivo, revisando git diff --cached antes (otras sesiones escriben en docs). Nunca stash, reset ni push --force.
- Si DEC-002 resolvió un caso borde, menciónalo en una línea.
- Con FE-2 cerrada, marca este prompt «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» en su encabezado, en el mismo commit de docs.
- Detente con un reporte de cierre: resultados y cifras antes y después, cambios, commits y pendientes. No sigas con la fase siguiente.

Fase:
```
