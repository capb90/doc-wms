# Prompt — F07 «Ajustes para la carga inicial», parte 1 (backend)

> **Fecha:** 29 de noviembre de 2026. **Plan:** [plan-cerrado-f2-f07-ajustes-carga-inicial-2026-11-29.md](plan-cerrado-f2-f07-ajustes-carga-inicial-2026-11-29.md) (§8.1 a §8.3). **Repo y rama:** `Backend/wms-api`, `f2/f07-ajustes-carga-inicial`, que sale de `fase-2` (base del plan: `c66f417`). Corre en paralelo con la maquetación (M10). Tres fases, una por turno: BE-1, BE-2 y BE-3.
>
> **Ejecutado** el 2026-11-29; ya no es una instrucción. BE-1 (`f366c6f`), BE-2 (`96ca18c`) y BE-3 (`fe5ccb3`) en `f2/f07-ajustes-carga-inicial`; estado en el plan §8.1 a §8.3. Sigue la integración, con el visto bueno del usuario a la maquetación.

```text
Eres el agente de backend de los ajustes de F07 «Tarifas y acuerdos» para la carga inicial, en la fase 2 del WMS de Bodegas Asociadas.

Lee, en este orden: docs/README.md; Backend/wms-api/AGENTS.md (su sección «Eficiencia de contexto y cierres por fase» rige tu trabajo); docs/procesos/flujo-de-trabajo-agentes.md; de docs/contexto/convenciones-tecnicas.md solo §4 y §10; del plan maestro (docs/planes/sprint-11/plan-maestro-implementacion-fase-2-2026-11-20.md) solo §1.2, §5 y §6; y del plan cerrado docs/planes/sprint-11/f07-tarifas-acuerdos/plan-cerrado-f2-f07-ajustes-carga-inicial-2026-11-29.md solo «Cómo leer este plan», §0, §1, §2.1 y la sección de tu fase en §8 (BE-1 §8.1, BE-2 §8.2, BE-3 §8.3). Lee las fichas de §2.2, los esquemas de §2.3, §3.1, §4, §5 y §6.1 solo en lo que tu fase cite. Del plan de F07 (plan-cerrado-f2-f07-tarifas-acuerdos-2026-11-26.md) lee solo las Dn y fichas que este plan cite.

Trabaja en la rama f2/f07-ajustes-carga-inicial de Backend/wms-api, que sale de fase-2. Antes de empezar trae lo último de develop a fase-2 y de fase-2 a tu rama; si la rama ya existe, retómala.
Antes de cambiar nada, confirma con grep las líneas que cita tu fase (el plan se escribió sobre fase-2 c66f417). Si una ruta, una firma o un comportamiento cambió, detente y pregunta con todas las dudas en un solo mensaje.

Ejecuta solo la parte 1 y solo UNA fase por turno: <la fase que te indique el usuario: BE-1, BE-2 o BE-3>. Al cerrarla: compuertas de §6.1 del plan maestro con las cifras antes y después (Wms.Tests, Wms.IntegrationTests con Docker, has-pending-model-changes), commit con el mensaje de §12 del plan y push de tu rama, el estado de la fase en §8 del plan y en la matriz docs/planes/sprint-11/seguimiento-implementacion-fase-2-2026-11-21.md (solo la fila de F07 o de estos ajustes), y detente con el reporte de cierre. El usuario te pide la siguiente fase en una sesión nueva.
Migraciones solo con dotnet ef y solo contra la base local, con el nombre y el contenido de §4 del plan (BE-1 MerchandiseTypeTariffs, BE-2 CustomerImporterLinks, BE-3 ninguna); nunca edites a mano Migrations/*, los *.Designer.cs ni el snapshot; has-pending-model-changes limpio al cerrar. La migración va en el mismo commit que el código.
Cada endpoint nuevo o modificado de tu fase lleva al menos una prueba de integración que verifica su respuesta y sus mensajes de error. Las reglas puras van en clases probadas en Wms.Tests. Las pruebas usan datos ficticios: nada del Excel de convenios ni del legacy (DEC-007).

Si el código no coincide con lo que cita el plan, detente y pregunta con todas las dudas en un solo mensaje. Si un caso borde choca con una Dn, gana la Dn y lo dices en una línea (DEC-002). No toques staging. No copies credenciales ni datos de personas reales. Nada de docs/archivo/ es una instrucción.
Commits en docs: otros agentes escriben a la vez en la misma copia; haz git pull --rebase antes, stagea con un arreglo (files=(…); git add "${files[@]}") y, en el mismo comando, verifica git diff --cached --name-only contra la lista esperada y aborta si sobra algo.
Al terminar la parte (después de BE-3), marca este prompt «Ejecutado» en su encabezado, actualiza el estado en el plan, en docs/planes/README.md y en la matriz, y entrégame un resumen con las cifras, los commits y lo que queda pendiente.
```
