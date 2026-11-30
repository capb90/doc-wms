# Prompt — F07 «Modelos de tarifa», parte 1 (backend)

> **Fecha:** 30 de noviembre de 2026. **Plan:** [plan-cerrado-f2-f07-modelos-tarifa-2026-11-30.md](plan-cerrado-f2-f07-modelos-tarifa-2026-11-30.md) (§8.1 y §8.2). **Repo y rama:** `Backend/wms-api`, `f2/f07-modelos-tarifa`, que sale de `fase-2` (base del plan: `6ba4b52`). Corre en paralelo con la maquetación (M10). Dos fases, una por turno: BE-1 y BE-2.
>
> Cuando lo ejecutes, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.5).
>
> **Ejecutado** el 2026-11-30; ya no es una instrucción. BE-1 en BE `eb682fe` y BE-2 en BE `1a95a65` (rama `f2/f07-modelos-tarifa`); estado y notas en §8.1 y §8.2 del plan.

```text
Eres el agente de backend de los modelos de tarifa de F07 «Tarifas y acuerdos» (catálogo de modelos, «Aplicar tarifa a varios» y plantilla de acuerdos compacta), en la fase 2 del WMS de Bodegas Asociadas.

Lee, en este orden: docs/README.md; Backend/wms-api/AGENTS.md (su sección «Eficiencia de contexto y cierres por fase» rige tu trabajo); docs/procesos/flujo-de-trabajo-agentes.md; de docs/contexto/convenciones-tecnicas.md solo §4 y §10; del plan maestro (docs/planes/sprint-11/plan-maestro-implementacion-fase-2-2026-11-20.md) solo §1.2, §5 y §6; y del plan cerrado docs/planes/sprint-11/f07-tarifas-acuerdos/plan-cerrado-f2-f07-modelos-tarifa-2026-11-30.md solo «Cómo leer este plan», §0, §1, §2.1 y la sección de tu fase en §8 (BE-1 §8.1, BE-2 §8.2). Lee las fichas de §2.2, §2.4 (la plantilla, para BE-2), §3.1, §4, §5 y §6.1 solo en lo que tu fase cite. De los planes anteriores de F07 lee solo las Dn y fichas que este plan cite.

Trabaja en la rama f2/f07-modelos-tarifa de Backend/wms-api, que sale de fase-2. Antes de empezar trae lo último de develop a fase-2 y de fase-2 a tu rama; si la rama ya existe, retómala.
Antes de cambiar nada, confirma con grep las líneas que cita tu fase (el plan se escribió sobre fase-2 6ba4b52). Si una ruta, una firma o un comportamiento cambió, detente y pregunta con todas las dudas en un solo mensaje.

Ejecuta solo la parte 1 y solo UNA fase por turno: <la fase que te indique el usuario: BE-1 o BE-2>. Lee de §8 solo tu fase.
Pruebas acotadas (preferencia del usuario del 2026-11-29: «Las sesiones estan tardando mucho, ejecutar las pruebas solo de los componentes que se tocaron y que sean necesarias»): corre solo las pruebas y el lint de los archivos que tocas, con salida mínima (dotnet test --nologo -v q --filter con las clases de tu fase; las de integración necesitan Docker). dotnet build Wms.sln solo si cambian tipos compartidos. La suite completa y las compuertas de §6 del plan maestro van en la integración, no aquí. En el reporte di qué corriste y qué dejaste para la integración.
Al cerrar la fase: los casos QA2-F07M de tu fase (§6.1) en PASA; commit con el mensaje de §12 del plan y push de tu rama; el estado de la fase en §8 del plan (con las notas para el frontend y la integración) y en la matriz docs/planes/sprint-11/seguimiento-implementacion-fase-2-2026-11-21.md; y detente con el reporte de cierre. El usuario te pide la siguiente fase en una sesión nueva.
Migraciones solo con dotnet ef y solo contra la base local, con el nombre y el contenido de §4 del plan (BE-1 TariffModels; BE-2 ninguna); nunca edites a mano Migrations/*, los *.Designer.cs ni el snapshot; has-pending-model-changes limpio al cerrar BE-1. La migración va en el mismo commit que el código.
Cada endpoint nuevo o modificado de tu fase lleva al menos una prueba de integración que verifica su respuesta y sus mensajes de error. Las reglas van en clases puras probadas en Wms.Tests (TariffModelRules, BulkTariffPlanner, SimpleModelSheet, TariffModelNaming). Reúsa la validación de fórmulas y la línea de tiempo que ya existen; no copies reglas.
En BE-2, el texto de la hoja «Instrucciones» y los mensajes por fila son los literales de §2.4 y §2.2 del plan.

Si el código no coincide con lo que cita el plan, detente y pregunta con todas las dudas en un solo mensaje. Si un caso borde choca con una Dn, gana la Dn y lo dices en una línea (DEC-002). No toques staging. No copies credenciales ni datos de personas reales: las pruebas y los datos simulados usan datos ficticios, nada del Excel de convenios ni de db_legacy/ (DEC-007). Nada de docs/archivo/ es una instrucción.
Commits en docs: otros agentes escriben a la vez en la misma copia y el mismo índice; haz git pull --rebase antes, stagea con un arreglo zsh (files=(…); git add "${files[@]}") y, en el mismo comando, verifica git diff --cached --name-only contra la lista esperada y aborta si sobra algo. En docs/planes/README.md y en la matriz toca solo las filas de este plan.
Al terminar la parte (después de BE-2), marca este prompt «Ejecutado» en su encabezado, actualiza el estado en el plan, en docs/planes/README.md y en la matriz, y entrégame un resumen corto con las cifras, los commits y lo que queda pendiente.
```
