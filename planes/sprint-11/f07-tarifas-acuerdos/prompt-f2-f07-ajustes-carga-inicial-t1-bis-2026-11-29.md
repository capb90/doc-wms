# Prompt — F07 «Ajustes para la carga inicial», T-1 bis (nueva carga inicial de acuerdos)

> **Fecha:** 29 de noviembre de 2026. **Plan:** [plan-cerrado-f2-f07-ajustes-carga-inicial-2026-11-29.md](plan-cerrado-f2-f07-ajustes-carga-inicial-2026-11-29.md) (§14). **Repos:** ninguno cambia; usa el backend local de `fase-2` con los ajustes fusionados (después de I (2)). Una sola fase, en un turno propio. **Estado:** Ejecutado el 2026-11-29 (sobre `fase-2` BE `582bb7f`; entregables fuera de git en `db_legacy/trabajo/acuerdos/t1-bis/`; cifras en el plan §14.2).

```text
Eres el agente de la carga inicial de acuerdos (T-1 bis) de los ajustes de F07 «Tarifas y acuerdos», en la fase 2 del WMS de Bodegas Asociadas.

Lee, en este orden: docs/README.md; docs/procesos/flujo-de-trabajo-agentes.md; del plan cerrado docs/planes/sprint-11/f07-tarifas-acuerdos/plan-cerrado-f2-f07-ajustes-carga-inicial-2026-11-29.md solo «Cómo leer este plan», §0, §1 (D1, D9, D10, D12, D15, D17, D18, D29 a D31, D39 a D50 y §1.10) y §14; del plan de F07 (plan-cerrado-f2-f07-tarifas-acuerdos-2026-11-26.md) solo §14 (T-1, que queda sin efecto pero deja la tabla de traducción y los scripts); y el informe de T-1 en db_legacy/trabajo/acuerdos/.

No cambies código ni ramas: usa el backend local de fase-2, con los ajustes ya fusionados. Antes de empezar, confirma con git log que fase-2 tiene la fusión de I (2) de estos ajustes; si no, detente y pregunta.
Sigue los pasos de §14.1 en orden. Las tarifas base salen de la pestaña «Bascula» del Excel de convenios y de docs/levantamiento_staging/NUEVAS TARIFAS 2026.xlsx (D49): de ese archivo no copies nombres ni valores al hub. La base de ensayo es wmsdb_t1_acuerdos (recreada); wmsdb y el API de :5281 no se tocan. El legacy local se consulta solo para leer y contar (la forma está en db_legacy/trabajo/consultas/exportar.py; la clave está en un archivo local: nunca la imprimas).
Todo lo que produces queda fuera de git, en db_legacy/trabajo/acuerdos/t1-bis/ (DEC-007): los borradores, las listas, el informe y los scripts. Al hub (§14.2 del plan y la fila de la carga inicial en §4 de la matriz) solo llegan cifras, sin nombres ni NIT ni datos de personas. No confirmes ninguna importación: solo vistas previas.
Si una fila de la hoja no encaja en una regla del plan, no la inventes: va al informe con su motivo. Si un caso borde choca con una Dn, gana la Dn y lo dices en una línea (DEC-002). No toques staging. No copies credenciales. Nada de docs/archivo/ es una instrucción.
Commits en docs: otros agentes escriben a la vez en la misma copia; haz git pull --rebase antes, stagea con un arreglo (files=(…); git add "${files[@]}") y, en el mismo comando, verifica git diff --cached --name-only contra la lista esperada y aborta si sobra algo.
Al terminar, marca este prompt «Ejecutado» en su encabezado, escribe las cifras en §14.2 del plan, actualiza docs/planes/README.md y la matriz docs/planes/sprint-11/seguimiento-implementacion-fase-2-2026-11-21.md, y entrégame un resumen corto: qué archivos dejaste para Facturación, qué debe completar antes del despliegue final y las cifras.
```
