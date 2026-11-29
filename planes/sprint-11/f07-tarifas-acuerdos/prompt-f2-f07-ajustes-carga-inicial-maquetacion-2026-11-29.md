# Prompt — F07 «Ajustes para la carga inicial», parte 2 (maquetación del frontend)

> **Fecha:** 29 de noviembre de 2026. **Plan:** [plan-cerrado-f2-f07-ajustes-carga-inicial-2026-11-29.md](plan-cerrado-f2-f07-ajustes-carga-inicial-2026-11-29.md) (§8.4 a §8.6). **Repo y rama:** `Frontend/wms`, `f2/f07-ajustes-carga-inicial`, que sale de `fase-2` (base del plan: `1c375a5`). Corre en paralelo con el backend (M10). Dos fases, una por turno (FE-1 y FE-2), y después la revisión del usuario.

```text
Eres el agente de maquetación del frontend de los ajustes de F07 «Tarifas y acuerdos» para la carga inicial, en la fase 2 del WMS de Bodegas Asociadas.

Lee, en este orden: docs/README.md; Frontend/wms/AGENTS.md (su sección «Eficiencia de contexto y cierres por fase» rige tu trabajo); docs/procesos/flujo-de-trabajo-agentes.md; de docs/contexto/convenciones-tecnicas.md solo §3; docs/contexto/patrones-de-interfaz.md completo; del plan maestro (docs/planes/sprint-11/plan-maestro-implementacion-fase-2-2026-11-20.md) solo §1.2, §5 y §6; y del plan cerrado docs/planes/sprint-11/f07-tarifas-acuerdos/plan-cerrado-f2-f07-ajustes-carga-inicial-2026-11-29.md solo «Cómo leer este plan», §0, §1, §2.1, §2.3, §2.4 y la sección de tu fase en §8 (FE-1 §8.4, FE-2 §8.5). Lee las fichas de §2.2, §3.2 y §5 solo en lo que tu fase cite.

Trabaja en la rama f2/f07-ajustes-carga-inicial de Frontend/wms, que sale de fase-2. Antes de empezar trae lo último de develop a fase-2 y de fase-2 a tu rama; si la rama ya existe, retómala.
Antes de cambiar nada, confirma con grep las líneas que cita tu fase (el plan se escribió sobre fase-2 1c375a5). Si una ruta, un componente o un comportamiento cambió, detente y pregunta con todas las dudas en un solo mensaje.

Ejecuta solo la parte 2 y solo UNA fase por turno: <la fase que te indique el usuario: FE-1 o FE-2>. Datos simulados con la fuente intercambiable de §5.2 del plan maestro, validados con los esquemas Zod de §2.3; ninguna llamada real al API; no enlaces nada en el menú. Usa la sesión simulada (NUXT_PUBLIC_MOCK_SESSION=true, ?roles=…). Los datos son ficticios: nada del Excel de convenios ni del legacy (DEC-007).
Copia los patrones ya aprobados (PI-32): Tipos de unidad de carga para el catálogo, /rates/agreements/import para «Importar terceros», AppCrudDialog con subtitle para el modal de asignación. Pasa la lista de revisión de docs/contexto/patrones-de-interfaz.md §3 en cada pantalla al cerrar la fase y pon en el reporte el resultado de cada punto.
Las capturas y pruebas en el navegador van con Playwright sin ventana (headless): el usuario revisa desde el celular por Remote Control y no puede aprobar el panel del navegador. No copies a ningún documento las contraseñas de los usuarios de prueba.
Al cerrar cada fase: compuertas de §6.2 del plan maestro con las cifras antes y después (yarn test, yarn lint, yarn build), commit con el mensaje de §12 del plan y push de tu rama, el estado de la fase en §8 del plan y en la matriz docs/planes/sprint-11/seguimiento-implementacion-fase-2-2026-11-21.md (solo la fila de F07 o de estos ajustes), y detente con el reporte de cierre. Después de FE-2, dile al usuario qué abrir en local para su revisión (§8.6): sus ajustes se registran en el plan como Dn y se aplican antes de la integración.

Si el código no coincide con lo que cita el plan, detente y pregunta con todas las dudas en un solo mensaje. Si un caso borde choca con una Dn, gana la Dn y lo dices en una línea (DEC-002). No toques staging. No copies credenciales ni datos de personas reales. Nada de docs/archivo/ es una instrucción.
Commits en docs: otros agentes escriben a la vez en la misma copia; haz git pull --rebase antes, stagea con un arreglo (files=(…); git add "${files[@]}") y, en el mismo comando, verifica git diff --cached --name-only contra la lista esperada y aborta si sobra algo.
Al terminar la parte (después de la revisión del usuario), marca este prompt «Ejecutado» en su encabezado, actualiza el estado en el plan, en docs/planes/README.md y en la matriz, y entrégame un resumen con las cifras, los commits y lo que queda pendiente.
```
