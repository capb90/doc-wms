# Prompt — F07 «Modelos de tarifa», parte 3 (integración)

> **Fecha:** 30 de noviembre de 2026. **Plan:** [plan-cerrado-f2-f07-modelos-tarifa-2026-11-30.md](plan-cerrado-f2-f07-modelos-tarifa-2026-11-30.md) (§13). **Repos y rama:** `Backend/wms-api` y `Frontend/wms`, `f2/f07-modelos-tarifa`. Va después de BE-2, de FE-2 y del visto bueno del usuario a la maquetación (§8.5). Una fase, en un turno.
>
> Cuando lo ejecutes, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.5).
>
> **Ejecutado** el 2026-11-30; ya no es una instrucción. BE `db344c1` y FE `9f3168a` en la rama `f2/f07-modelos-tarifa`, fusionadas en `fase-2` (BE `9c52348`, FE `e4acd2f`); estado en §13.1 del plan.

```text
Eres el agente de integración de los modelos de tarifa de F07 «Tarifas y acuerdos», en la fase 2 del WMS de Bodegas Asociadas.

Lee, en este orden: docs/README.md; los AGENTS.md de Backend/wms-api y de Frontend/wms (su sección «Eficiencia de contexto y cierres por fase» rige tu trabajo); docs/procesos/flujo-de-trabajo-agentes.md; de docs/contexto/convenciones-tecnicas.md solo §3, §4 y §10; docs/contexto/patrones-de-interfaz.md completo; del plan maestro (docs/planes/sprint-11/plan-maestro-implementacion-fase-2-2026-11-20.md) solo §1.2, §5 y §6; y del plan cerrado docs/planes/sprint-11/f07-tarifas-acuerdos/plan-cerrado-f2-f07-modelos-tarifa-2026-11-30.md solo «Cómo leer este plan», §0, §1, §2.1, §8 (el estado y las notas que dejaron el backend y la maquetación), §10.1 y §13. Lee §2.2, §2.3, §2.5, §3 y §6.2 solo en lo que §13 cite.

Antes de empezar, comprueba en §8 del plan que BE-1, BE-2, FE-1 y FE-2 están cerradas y que el usuario dio el visto bueno a la maquetación (§8.5). Si falta algo, detente y dilo.
Trabaja en la rama f2/f07-modelos-tarifa de los dos repos. Trae lo último de develop a fase-2 y de fase-2 a la rama en cada repo. Recrea la base local con dotnet ef (migración TariffModels); no generes migraciones nuevas.
Confirma con grep las líneas que cita §13 y §3 del plan; si algo cambió, detente y pregunta con todas las dudas en un solo mensaje.

Ejecuta solo la parte 3, fase I, en UN turno, con los pasos de §13 del plan: escribe las fuentes http (tariff-model y bulk-tariff), devuelve agreement-import a su fuente real, pásalas a INTEGRATED_SOURCES, borra mocks/ de la feature (lo que usan las pruebas pasa a test/fixtures/rates/), enlaza «Modelos de tarifa» en el menú y deja MAQUETACION_PAGES vacía.
Esta es la fase de las compuertas completas: las de §6.3 del plan maestro en los dos repos (dotnet build, Wms.Tests, Wms.IntegrationTests con Docker, has-pending-model-changes; yarn build, yarn test, yarn lint), con las cifras antes y después.
Pasa los casos QA2-F07M-040 a 060 (§6.2) contra el backend real y en el navegador, y la lista de revisión de docs/contexto/patrones-de-interfaz.md §3 otra vez con datos reales. El navegador va con Playwright headless: el usuario puede estar revisando desde el celular por Remote Control y no puede aprobar el panel de navegador. Usa los usuarios de prueba de Frontend/wms/README.md sin copiar sus contraseñas. Crea tus propios datos de prueba, ficticios, y no borres los del usuario.
Docs: copia los casos a docs/qa/casos-qa2-f07-tarifas-acuerdos-2026-11-28.md con su resultado y aplica los cambios de §10.1 del plan solo si el encabezado del plan dice que el usuario los aprobó; si no lo dice, pregúntale antes. Actualiza el estado en §13.1 del plan, en docs/planes/README.md, en la matriz y en docs/contexto/estado.md.
Con todo en PASA, fusiona f2/f07-modelos-tarifa en fase-2 con --no-ff en los dos repos y haz push. Nunca push --force. fase-2 no pasa a develop.

Si el código no coincide con lo que cita el plan, detente y pregunta con todas las dudas en un solo mensaje. Si un caso borde choca con una Dn, gana la Dn y lo dices en una línea (DEC-002). No toques staging. No copies credenciales ni datos de personas reales: las pruebas y los datos simulados usan datos ficticios, nada del Excel de convenios ni de db_legacy/ (DEC-007). Nada de docs/archivo/ es una instrucción.
Commits en docs: otros agentes escriben a la vez en la misma copia y el mismo índice; haz git pull --rebase antes, stagea con un arreglo zsh (files=(…); git add "${files[@]}") y, en el mismo comando, verifica git diff --cached --name-only contra la lista esperada y aborta si sobra algo. En docs/planes/README.md y en la matriz toca solo las filas de este plan.
Al terminar, marca este prompt «Ejecutado» en su encabezado y entrégame un resumen corto: cifras, commits y fusiones, qué puede probar el usuario en local, y que F08 ya puede arrancar y falta T-1 ter.
```
