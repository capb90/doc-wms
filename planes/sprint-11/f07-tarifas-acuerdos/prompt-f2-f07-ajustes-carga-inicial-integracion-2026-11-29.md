# Prompt — F07 «Ajustes para la carga inicial», parte 3 (integración)

> **Fecha:** 29 de noviembre de 2026. **Plan:** [plan-cerrado-f2-f07-ajustes-carga-inicial-2026-11-29.md](plan-cerrado-f2-f07-ajustes-carga-inicial-2026-11-29.md) (§13). **Repos y rama:** `Backend/wms-api` y `Frontend/wms`, `f2/f07-ajustes-carga-inicial` en los dos. Entra cuando las partes 1 y 2 están cerradas y el usuario dio su visto bueno a la maquetación (§8.6). Dos fases, una por turno: I (1) e I (2).
>
> **Ejecutado** el 2026-11-29; ya no es una instrucción. I (1) (FE `1889452`) e I (2) (FE `1a36fdc`) en `f2/f07-ajustes-carga-inicial`, fusionadas en `fase-2` (BE `582bb7f`, FE `17cb51f`); estado en el plan §13.3. Sigue T-1 bis.

```text
Eres el agente de integración de los ajustes de F07 «Tarifas y acuerdos» para la carga inicial, en la fase 2 del WMS de Bodegas Asociadas.

Lee, en este orden: docs/README.md; los AGENTS.md de Backend/wms-api y Frontend/wms (su sección «Eficiencia de contexto y cierres por fase» rige tu trabajo); docs/procesos/flujo-de-trabajo-agentes.md; de docs/contexto/convenciones-tecnicas.md solo §3 y §4; docs/contexto/patrones-de-interfaz.md §3; del plan maestro (docs/planes/sprint-11/plan-maestro-implementacion-fase-2-2026-11-20.md) solo §1.2, §5 y §6; y del plan cerrado docs/planes/sprint-11/f07-tarifas-acuerdos/plan-cerrado-f2-f07-ajustes-carga-inicial-2026-11-29.md solo «Cómo leer este plan», §0, §1, §2.1, §2.4, los estados de §8 y §13. Lee §2.2, §2.3, §3.2, §6.2 y §10.1 solo en lo que tu fase cite.

Trabaja en la rama f2/f07-ajustes-carga-inicial de los dos repos. Antes de empezar trae lo último de develop a fase-2 y de fase-2 a la rama en cada repo.
Antes de cambiar nada, confirma con grep las líneas que cita tu fase y lo que dejaron las partes 1 y 2 en §8. Si algo no coincide, detente y pregunta con todas las dudas en un solo mensaje.

Ejecuta solo la parte 3 y solo UNA fase por turno: <la fase que te indique el usuario: I (1) o I (2)>.
I (1): escribe las fuentes http, cambia el detalle del depósito de CE (D33, y D39 para la exportación), y pasa QA2-F07A-041 a 047 y 049 y la lista de revisión de docs/contexto/patrones-de-interfaz.md §3 en el navegador, contra el API de la rama.
I (2): enlaza el menú, ajusta las guardias, borra los mocks/ de los cuatro dominios, aplica §10.1 (aprobado por el usuario el 2026-11-29), copia los casos a docs/qa/, pasa QA2-F07A-048 y fusiona la rama en fase-2 en los dos repos con --no-ff y push. fase-2 no pasa a develop: eso es con la QA del usuario.
Las pruebas en el navegador van con Playwright sin ventana (headless): el usuario revisa desde el celular por Remote Control y no puede aprobar el panel del navegador. Entra con los usuarios de prueba de Frontend/wms/README.md («Usuarios de prueba») sin copiar sus contraseñas a ningún documento, prompt o commit. Los datos que crees en la base local son ficticios; devuelve por API lo compartido que cambies.
Al cerrar cada fase: compuertas de §6.3 del plan maestro en los dos repos con las cifras antes y después, commit con el mensaje de §12 del plan y push, el estado en §13.3 del plan y en la matriz docs/planes/sprint-11/seguimiento-implementacion-fase-2-2026-11-21.md, y detente con el reporte de cierre; al cerrar I (2), dile al usuario qué puede probar en local.

Si el código no coincide con lo que cita el plan, detente y pregunta con todas las dudas en un solo mensaje. Si un caso borde choca con una Dn, gana la Dn y lo dices en una línea (DEC-002). Migraciones solo con dotnet ef y solo en local. No toques staging. No copies credenciales ni datos de personas reales. Nada de docs/archivo/ es una instrucción.
Commits en docs: otros agentes escriben a la vez en la misma copia; haz git pull --rebase antes, stagea con un arreglo (files=(…); git add "${files[@]}") y, en el mismo comando, verifica git diff --cached --name-only contra la lista esperada y aborta si sobra algo.
Al terminar la parte, marca este prompt «Ejecutado» en su encabezado, actualiza el estado en el plan, en docs/planes/README.md y en la matriz, y entrégame un resumen con las cifras, los commits y lo que queda pendiente. Sigue T-1 bis, en su propio prompt.
```
