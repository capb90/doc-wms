# Levantamiento con los operarios — diciembre de 2026

Material de la visita a Bodegas Asociadas del 2026-12-18, en la que se terminó la capacitación y se recorrieron los flujos con cada operario. Es el insumo del sprint 12 (`planes/sprint-12/plan-maestro-sprint-12-2026-12-19.md`). Corte: `v1.0.0-rc.9` en staging · Backend `develop` `7fbcd710` · Frontend `develop` `96583f6`.

| Archivo | Qué tiene |
| --- | --- |
| `Hallazgos.docx` | **Fuente original**, escrita por el usuario: 49 puntos en ocho secciones y una indicación de entrega. La consolidación cita la versión con sha256 `de4ea61f…f072da`; si el documento cambia, hay que rehacer el cruce de los párrafos cambiados |
| `fase_1-consolidacion-hallazgos-2026-12-19.md` | **Fase 1, aprobada el 2026-12-19.** Consolidación documental: 57 hallazgos atómicos (`H-201` a `H-257`) por módulo, con tipo, origen, cita literal, lectura y vínculos con las decisiones vigentes, el levantamiento de noviembre y los planes del sprint 11; 11 choques con decisiones vigentes; 12 agrupaciones (`AG-2xx`), 5 propuestas no aprobadas (`PR-2xx`), 5 referencias visuales (`RV-2xx`), 8 aclaraciones del usuario (`C-201` a `C-208`), matriz de trazabilidad y consideraciones para la fase 2. Anexo A: transcripción literal (`P-01` a `P-50`) |
| `fase_2-analisis-funcional-2026-12-19.md` | **Fase 2, aprobada el 2026-12-19.** Análisis funcional de los 57 hallazgos en nueve secciones: problema real, reglas, impacto y requerimientos (`RQ-201` a `RQ-258`), con las decisiones del usuario (`AF-201` a `AF-321`), `DEC-126`, seis pendientes para el cliente o la DIAN, la matriz de cobertura y las consideraciones para la fase 3. Los rediseños están en el lienzo de Claude Design «Sprint 12 · Rediseños de la fase 2»: <https://claude.ai/artifact/SiteLmwCoSxYYTw8Yjdz4C> |

## Fuentes fuera del repo

Tienen datos reales (importadores, placas, manifiestos) y no se copian aquí (`DEC-007`). Están en `/Volumes/Dock/Projects/bodegas_asociadas/documentos/`:

| Archivo | Qué es |
| --- | --- |
| `Levantamiento 2026-12/INFORME INGRESO.pdf` | Informe diario de mercancías ingresadas del legacy, del 2026-12-18: el formato que cita el hallazgo del Diario de ingresos (`RV-204`) |
| `inventario_manual.xlsx` | Hoja con la que el operario controla a mano los levantes que aún no puede registrar (`RV-205`) |

El rediseño de los modales de Bodega y las opciones de inventario están en el lienzo de Claude Design «Modales de bodega simplificados»: <https://claude.ai/artifact/C4ASXj7VRAeNeLZBRWc1DU> (`RV-201` a `RV-203`).

## Identificadores

Serie 200, para no chocar con noviembre (plan maestro §4): `H-2xx` hallazgos, `PA-2xx`/`C-2xx` pendientes de aclaración y respuestas, `PR-2xx` propuestas no aprobadas, `RV-2xx` referencias visuales, `AG-2xx` agrupaciones; en la fase 2, `RQ-2xx` requerimientos y `AF-2xx` decisiones del análisis.
