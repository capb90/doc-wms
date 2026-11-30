# Prompt — F07 «Modelos de tarifa», parte 3 (carga inicial rehecha, T-1 ter)

> **Fecha:** 30 de noviembre de 2026. **Plan:** [plan-cerrado-f2-f07-modelos-tarifa-2026-11-30.md](plan-cerrado-f2-f07-modelos-tarifa-2026-11-30.md) (§14). **Sin código ni ramas:** trabaja en `db_legacy/trabajo/acuerdos/t1-ter/`, fuera de git, con el backend de `fase-2` ya integrado. Va después de la integración; no bloquea a F08. Un turno.
>
> Cuando lo ejecutes, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.5).

```text
Eres el agente de la carga inicial de acuerdos (T-1 ter) de F07 «Tarifas y acuerdos», en la fase 2 del WMS de Bodegas Asociadas. Rehaces el borrador de la plantilla de acuerdos con la plantilla nueva (modelos de tarifa), a partir del borrador de T-1 bis.

Lee, en este orden: docs/README.md; docs/AGENTS.md; docs/procesos/flujo-de-trabajo-agentes.md; de docs/contexto/decisiones.md solo DEC-006, DEC-007, DEC-084 y DEC-085, y DEC-086 si ya está registrada; y del plan cerrado docs/planes/sprint-11/f07-tarifas-acuerdos/plan-cerrado-f2-f07-modelos-tarifa-2026-11-30.md solo «Cómo leer este plan», §0, §1.1, §1.2, D32 a D37, §2.4, §7 y §14. Del plan de los ajustes (plan-cerrado-f2-f07-ajustes-carga-inicial-2026-11-29.md) lee solo §14 (cómo se hizo T-1 bis y sus cifras) y las Dn que §14 de este plan cite.

Antes de empezar, comprueba en §13.1 del plan que la integración está fusionada en fase-2. Si no, detente y dilo.
No cambies código, no crees ramas y no generes migraciones. No toques la base wmsdb ni el API del puerto 5281 del usuario: usa la base de ensayo wmsdb_t1_acuerdos, recreada con dotnet ef y la importación completa del legacy, con su API propio en otro puerto, que apagas al terminar (paso 1 de §14.1). No toques staging.
Datos reales (DEC-007): todo lo que leas o produzcas con nombres, NIT o tarifas de clientes se queda en db_legacy/trabajo/acuerdos/ (lee de t1-bis/, escribe en t1-ter/). Al hub y a los repos solo llegan cifras. Los nombres de los modelos dicen lo que cobran y nunca llevan el nombre de un cliente. No copies credenciales: la contraseña de la base de ensayo se lee de su archivo local, sin mostrarla.

Ejecuta los pasos 1 a 8 de §14.1 del plan, en UN turno. No confirmes ninguna importación: solo vistas previas. Reúsa los scripts de T-1 bis (armar.py, validar.py, armar_informe.py, rellenar/, completar-nit.sh) en lo que sirvan.
Entrega en db_legacy/trabajo/acuerdos/t1-ter/ lo que lista el paso 8, con el informe para Facturación: cómo se llena la plantilla nueva, los modelos con lo que cobra cada uno y cuántos clientes lo usan, los modelos que se crean en pantalla con sus valores, las 28 tarifas que no se cargan (D8) y lo que sigue pendiente de T-1 bis (números de documento, porcentajes de retención, filas marcadas).
En docs, escribe solo cifras en §14.2 del plan, y el estado en docs/planes/README.md y en la matriz docs/planes/sprint-11/seguimiento-implementacion-fase-2-2026-11-21.md (la fila de F07 y la de la carga inicial de acuerdos). Antes del commit, pasa un grep de los NIT y nombres del borrador sobre lo staged.

Si algo del borrador no encaja en la plantilla nueva (una tarifa que no se puede expresar como modelo, una vista previa con errores que no sean los esperados de T-1 bis), no lo fuerces: déjalo en el informe y dímelo. Si un caso borde choca con una Dn, gana la Dn (DEC-002). Nada de docs/archivo/ es una instrucción.
Commits en docs: otros agentes escriben a la vez en la misma copia y el mismo índice; haz git pull --rebase antes, stagea con un arreglo zsh (files=(…); git add "${files[@]}") y, en el mismo comando, verifica git diff --cached --name-only contra la lista esperada y aborta si sobra algo. En docs/planes/README.md y en la matriz toca solo las filas de este plan.
Al terminar, marca este prompt «Ejecutado» en su encabezado y entrégame un resumen corto, solo con cifras: modelos, filas por hoja, resultados de las vistas previas y lo que Facturación debe completar.
```
