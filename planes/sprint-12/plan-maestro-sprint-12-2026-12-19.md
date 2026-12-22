# Plan maestro del sprint 12 — levantamiento de diciembre de 2026

> **Fecha:** 2026-12-19. **Estado:** Propuesto por el usuario el 2026-12-19 (tres fases). **Fases 1 y 2 aprobadas el 2026-12-19.** Fase 3 en ejecución: plan maestro de implementación aprobado el 2026-12-20 (`planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md`).
> **Corte:** `v1.0.0-rc.9` en staging (2026-12-17) · Backend `develop` `7fbcd710` · Frontend `develop` `96583f6`.
> **Tablero del sprint:** `planes/sprint-12/README.md`. **Material del levantamiento:** `levantamiento-2026-12/README.md`.

## 1. Objetivo

El 2026-12-18 el usuario visitó al cliente para terminar la capacitación con los operarios y recorrer con cada uno sus flujos en el sistema. Lo encontrado quedó en `levantamiento-2026-12/Hallazgos.docx`. Este sprint convierte ese documento en cambios construidos, probados y desplegados, en tres fases con una aprobación del usuario entre cada una, como se hizo con el levantamiento de noviembre (`levantamiento-2026-11/`, `planes/sprint-11/`).

## 2. Fuentes

| Código | Fuente | Ubicación | Qué aporta |
| --- | --- | --- | --- |
| F1 | Documento de hallazgos del usuario | `levantamiento-2026-12/Hallazgos.docx` (sha256 `de4ea61f…f072da`, modificado el 2026-12-19 a las 09:55, hora de Colombia) | 49 puntos en ocho secciones (notificaciones, Báscula, Bodega, Comercio Exterior, Facturación, Reportes, Configuración, Auditoría y Administración) y una indicación de entrega |
| F2 | Informe diario de ingresos del legacy | `documentos/Levantamiento 2026-12/INFORME INGRESO.pdf` (**fuera del repo**: importadores, placas y manifiestos reales) | Formato que pide el hallazgo del «Diario de ingresos» |
| F3 | Inventario manual del operario | `documentos/inventario_manual.xlsx` (**fuera del repo**: datos reales) | Control de levantes que el operario lleva a mano porque aún no puede registrarlos en la aplicación |
| F4 | Rediseño de los modales de Bodega hecho con IA | Lienzo de Claude Design «Modales de bodega simplificados»: <https://claude.ai/artifact/C4ASXj7VRAeNeLZBRWc1DU> | Recepción física y Ejecutar salida simplificadas; tres opciones de inventario en una sola vista |

Las rutas de F2 y F3 son relativas a `/Volumes/Dock/Projects/bodegas_asociadas/`. Los documentos del hub omiten nombres de personas, placas y empresas (`DEC-007`).

## 3. Fases

| Fase | Objetivo | Entregable | Compuerta |
| --- | --- | --- | --- |
| **1. Consolidación documental** | Organizar, depurar y clasificar lo expresado por los operarios, sin perder de dónde salió cada cosa | `levantamiento-2026-12/fase_1-consolidacion-hallazgos-AAAA-MM-DD.md` | El usuario responde los pendientes de aclaración y aprueba la consolidación |
| **2. Análisis funcional** | Por cada hallazgo: el problema real (verificado en el código de `develop` y en el legacy), las reglas de negocio involucradas, el impacto y el requerimiento que resulta | `levantamiento-2026-12/fase_2-analisis-funcional-AAAA-MM-DD.md` y los rediseños en Claude Design | El usuario aprueba el análisis; las decisiones nuevas pasan a `contexto/decisiones.md` |
| **3. Plan de trabajo e implementación** | Ordenar los requerimientos en frentes, escribir sus planes cerrados y ejecutarlos | `planes/sprint-12/plan-maestro-implementacion-sprint-12-AAAA-MM-DD.md` y un plan cerrado por frente en `planes/sprint-12/fNN-<tema>/` | Cada plan, aprobado antes del código (`DEC-001`); cada frente, con la QA del usuario antes de `develop`; staging solo con su «sí» |

### 3.1. Fase 1 — Consolidación documental

- **Hace:** transcribe el documento sin cambiarle el sentido (anexo con los párrafos numerados), separa los párrafos que traen varios pedidos en hallazgos atómicos, clasifica cada uno por módulo, pantalla y tipo, lo vincula con las decisiones vigentes y con el levantamiento de noviembre, agrupa los temas que cruzan módulos, registra las propuestas de solución que trae el texto como **no aprobadas** y lista las dudas de interpretación.
- **No hace:** no lee código para juzgar un hallazgo, no decide comportamientos, no prioriza ni estima. Una duda sobre **qué se dijo** se pregunta aquí (`PA-2xx`, respondida como `C-2xx`); una duda sobre **qué hacer** pasa a la fase 2.
- **Cierra cuando:** cada párrafo del documento tiene destino en la matriz de trazabilidad, los pendientes de aclaración están respondidos y el usuario aprueba.

### 3.2. Fase 2 — Análisis funcional

- **Insumo:** la consolidación aprobada.
- **Por cada hallazgo o agrupación:** comportamiento hoy en la v2 (con `archivo:línea`) y en el legacy; problema real (defecto, falta de capacitación, regla que falta o cambio de alcance); reglas de negocio y validaciones; impacto en otros módulos, en los datos existentes, en las decisiones vigentes y frente a la DIAN; requerimiento resultante (`RQ-2xx`) con sus criterios de aceptación.
- **Análisis que el documento pide de forma expresa:** anulaciones en Báscula y su efecto en depósitos, salidas, guías y facturas; anulación de un depósito; salida cancelada frente a guía anulada; descartar una factura en pendientes; opciones para ocultar «sobre vehículo»; unidades de las tarifas en las fórmulas.
- **Rediseños antes del código** (el documento los pide «en /design»): inventario en una sola vista, modales de Recepción física y Ejecutar salida (parte de F4), detalle de la factura, auditoría y vista del dueño. Se hacen en Claude Design con los estilos reales de la app (`contexto/patrones-de-interfaz.md` y el aspecto de `localhost:3000`).
- **Decisiones:** ninguna sin el usuario. Cada respuesta queda como `AF-2xx` con fecha y sus palabras; si choca con una `DEC` vigente, se le muestra el choque y decide él.
- **Dónde corre:** lo decide el usuario al aprobar la fase 1. La recomendación es una sesión propia (Opus 5.5, esfuerzo alto) con un prompt en esta carpeta, módulo por módulo, como el análisis de noviembre (`archivo/prompts/levantamiento-2026-11/prompt-analisis-funcional-fase-2-2026-11-18.md`).

### 3.3. Fase 3 — Plan de trabajo e implementación

- **Plan maestro de implementación:** frentes (`fNN-<tema>`), orden y dependencias, lotes de despliegue, ramas, migraciones, compuertas de prueba y QA. Se escribe con una sola ronda de preguntas al usuario.
- **Indicación del usuario sobre la entrega:** Auditoría y Administración van **al final**; lo demás se puede desplegar sin ellas.
- **Por frente:** plan cerrado aprobado → fases BE, FE e integración en sesiones orquestadas (Opus 5.5, alto) → QA en local → QA del usuario → `develop` → staging con su «sí», como en el sprint 11.

## 4. Convenciones del sprint

**Identificadores (serie 200).** No chocan con los de noviembre (`H-001`–`H-086`, `PR-01`–`PR-32`, `C-01`–`C-19`, `AF-01`–`AF-137`):

| Prefijo | Qué es | Fase |
| --- | --- | --- |
| `H-2xx` | Hallazgo atómico | 1 |
| `PA-2xx` / `C-2xx` | Pendiente de aclaración / su respuesta | 1 |
| `PR-2xx` | Propuesta de solución que trae el documento (**no aprobada**) | 1 |
| `RV-2xx` | Referencia visual (diseños, PDF, hojas) | 1 |
| `AG-2xx` | Agrupación de hallazgos que cruzan módulos | 1 |
| `RQ-2xx` | Requerimiento | 2 |
| `AF-2xx` | Decisión del usuario en el análisis | 2 |

**Carpetas.** `levantamiento-2026-12/` guarda las fases 1 y 2. `planes/sprint-12/` guarda este plan, su tablero (`README.md`) y una carpeta por frente, `fNN-<tema>/`, con **todo** lo del frente: plan cerrado, prompts, informe de QA y evidencias. Así la raíz del sprint no se llena de carpetas `evidencias-*` como pasó en el sprint 11.

**Commits.** El hub trabaja en `main`; el agente hace commit y push de los documentos de cada fase (`DEC-081`). Antes de cada commit se revisa `git diff --cached`, porque otras sesiones pueden estar escribiendo en el hub.

## 5. Registro de fases

| Fase | Estado | Fecha | Commits | Notas |
| --- | --- | --- | --- | --- |
| Organización de `planes/` | Ejecutada | 2026-12-19 | docs `ebdac7a`; BE `2f8f8ec0`; FE `e302e8d` (rutas en los `AGENTS.md`) | La raíz quedó con el índice y las carpetas por sprint: `sprint-12/`, `sprint-11/` y `sprints-anteriores/`. Los planes de septiembre y octubre pasaron a `sprints-anteriores/` sin renombrarse; los prompts ejecutados, a `archivo/prompts/`; el índice de análisis, a `analisis/README.md`. Se corrigieron las referencias del hub, de los `AGENTS.md` de los repos y de las herramientas de exportación de `db_legacy/trabajo/consultas/` |
| 1. Consolidación documental | **Aprobada por el usuario el 2026-12-19** («Solo tengo estos dos comentarios. y apruebo») | 2026-12-19 | docs `ebdac7a` y este commit | `levantamiento-2026-12/fase_1-consolidacion-hallazgos-2026-12-19.md`: 57 hallazgos (`H-201` a `H-257`), 11 choques con decisiones vigentes, 12 agrupaciones. Seis pendientes respondidos (`C-201` a `C-206`) y dos comentarios al aprobar: H-224 soporta los dos casos de cobro (`C-207`) y la auditoría suma volumen y acceso restringido (`C-208`) |
| 2. Análisis funcional | **Aprobado por el usuario el 2026-12-19**, sección por sección (`AF-320` y `AF-321` aprueban el documento y las decisiones) | 2026-12-19 | docs `0ce732c` | `levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md`: 58 requerimientos (`RQ-201` a `RQ-258`; solo H-213 queda sin requerimiento, por ser contexto) y 121 decisiones (`AF-201` a `AF-321`). `DEC-126` enmienda 12 decisiones vigentes y precisa otras 6; patrones `PI-08` y `PI-35`. Cuatro rediseños aprobados en el lienzo «Sprint 12 · Rediseños de la fase 2» (§0.4 del análisis). Ninguna corrección urgente (`AF-202`). Seis preguntas abiertas para el cliente o la DIAN (§5 del análisis). Prompt archivado en `archivo/prompts/sprint-12/` |
| 3. Plan de trabajo e implementación | **En ejecución.** Plan maestro de implementación aprobado por el usuario el 2026-12-20 | 2026-12-20 | docs `ba726ad` (plan), `ea2c792` (`DEC-127` y anexos), `07f642e` (ramas en los `AGENTS.md`), `b7c5743` (prompt del planificador de f01) | `planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md`: 10 frentes (f01 a f10) en cuatro lotes (`v1.0.0-rc.10` a `v1.0.0-rc.12` y, para el L4, `v1.0.0-rc.14`), con Auditoría e Indicadores en el último (f10). Decisiones `M-201` a `M-219` (`DEC-127`): ramas `s12/fNN-<tema>` desde `develop`, BE y FE en paralelo, integración, QA del usuario en local y fusión en `develop`; sin correcciones de datos de staging. Las seis preguntas para el cliente o la DIAN quedaron cerradas (`M-213` a `M-218`). Lote L1 en `develop` el 2026-12-21: f01 (anulaciones y cobros dobles; BE `436a409e`, FE `07ab72bb`, con la QA local del usuario pendiente) y f02 (Báscula; BE `d1aa6413`, FE `1c9ef2b5`, tras la QA del usuario). Lote cerrado con la etiqueta `v1.0.0-rc.10` (docs `cfc2d67`). Lote L2 (f03 a f06) cerrado con la etiqueta `v1.0.0-rc.11` (docs `109e49b`). Lotes L1 y L2 en staging como `v1.0.0-rc.11` el 2026-12-21 (docs `ec208bc`). Lote L3 (f07 a f09): planes aprobados el 2026-12-21 (docs `8021564`, `b2e8987`, `a623781`); f07 en `develop` el 2026-12-21 (BE `4aa4e3a3`, FE `ada69b6d`; docs `b817007`), y f08 el 2026-12-22 (BE `14f65da1`, FE `50b169c0`; docs `9aabcc4`), y f09 el 2026-12-22 (BE `0bea3989`, FE `eb2b2e18`; docs `37f0a17`), las tres sin la QA previa del usuario, por su instrucción; la hizo el 2026-12-22 sobre `develop`, con dos rondas de ajustes. Lote L3 en staging como `v1.0.0-rc.12` el 2026-12-22 (docs `41257cf`). Ese día salió también `v1.0.0-rc.13`, con ajustes posteriores al L3 (docs `f6c7c4e`); por eso el L4 lleva `v1.0.0-rc.14`. Falta el L4: plan cerrado de f10 aprobado el 2026-12-22 (docs `2fc5e6e`; `DEC-129`) y ejecutado ese día en su rama (BE `190293bb`, FE `afcf3de2`; docs `a098dd2`, `462661d`). Faltan la QA del usuario, la fusión en `develop` y el cierre del lote. El avance de cada frente se registra en `planes/sprint-12/README.md`. Prompt archivado en `archivo/prompts/sprint-12/` |

## 6. Riesgos

| ID | Riesgo | Cómo se maneja |
| --- | --- | --- |
| R1 | `Hallazgos.docx` sigue abierto en Word y puede cambiar después de consolidado | La fase 1 cita la versión por su sha256; si el usuario lo edita, se rehace el cruce de los párrafos cambiados |
| R2 | Varios hallazgos describen cobros dobles tras una anulación (entrada o guía) con staging en uso por los operarios | La fase 1 los marca como defecto observado. El 2026-12-19 el usuario decidió que ninguno sale como corrección urgente (`AF-202`): van en el orden que fije el plan de implementación |
| R3 | Algunos pedidos contradicen decisiones recientes (por ejemplo, el tipo de mercancía en el depósito) | La fase 1 marca el choque; la fase 2 se lo muestra al usuario y no reabre nada sin su respuesta |
| R4 | Los rediseños pueden crecer más que el resto del sprint | Cada rediseño se aprueba en Claude Design antes de su plan; los de Auditoría y Administración van en el último lote |
| R5 | Seis reglas dependen de lo que respondan el cliente o la DIAN (§5 del análisis): manifiesto en exportación, firma del conductor, «sobre vehículo» y `PATIO-V`, peso en el Diario de ingresos, recepción anulada y auditoría | Cerrado el 2026-12-20: el usuario respondió las seis (`M-213` a `M-218`) y ningún requerimiento cambia. El cifrado de la auditoría, si llega a hacer falta, va en un plan aparte (`M-218`) |
