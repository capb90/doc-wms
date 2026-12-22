# Plan maestro de implementación — Sprint 12 (`DEC-126`)

> **Fecha:** 20 de diciembre de 2026. **Estado:** Aprobado por el usuario el 2026-12-20.
> **Origen:**
> - `DEC-126` (`contexto/decisiones.md:931`) y el análisis funcional `levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md` (`RQ-201` a `RQ-258`, `AF-201` a `AF-321`), con los diseños del lienzo «Sprint 12 · Rediseños de la fase 2» (§0.4 del análisis);
> - lo que ya estaba decidido en el pedido (`archivo/prompts/sprint-12/prompt-plan-implementacion-fase-3-2026-12-19.md`);
> - las respuestas del usuario a la ronda de preguntas del 2026-12-20 (`M-201` a `M-212`) y las seis preguntas de §5 del análisis, cerradas el mismo día (`M-213` a `M-218`), y su ajuste del nombre de la ubicación (`M-219`).
>
> **Base de código leída:** BE `develop` `2f8f8ec0` · FE `develop` `e302e8d` · docs `main` `3cefae0`. Los tres repos estaban limpios. Staging corre `v1.0.0-rc.9`.
> **Alcance:** reparte los 58 requerimientos en 10 frentes, más `RQ-259`, agregado a f07 el 2026-12-20 después de la aprobación (`M-220`, anexo B); fija su orden, sus lotes de despliegue, sus reglas comunes, sus compuertas y la transición de datos, y deja la plantilla del plan cerrado de cada frente. No escribe los planes cerrados, no toca código y no estima esfuerzo.
> **Rutas:** relativas a `code_workspace/`. Prefijos: `B/` = `Backend/wms-api/`; `F/` = `Frontend/wms/app/`; `FT/` = `Frontend/wms/test/`; `D/` = `docs/`; `A/` = el análisis (`D/levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md`). Cada cita `archivo:línea` se confirmó con grep en la base de arriba.

---

## 1. Decisiones del plan maestro

Mandan sobre el resto de este plan y sobre los planes cerrados de cada frente (`DEC-002`). Ninguna reabre una AF ni `DEC-126`.

### 1.1. Lo que ya estaba decidido

| # | Decisión | Fuente |
| --- | --- | --- |
| P1 | Las decisiones funcionales son `AF-201` a `AF-321` y `DEC-126`. No se reabren ni se reinterpretan | Pedido; `DEC-126` |
| P2 | Ninguna corrección sale como urgente: todo va en el orden de este plan | `AF-202` |
| P3 | Auditoría e Indicadores (§2.9 de `A/`, `RQ-254` a `RQ-258`) van en el último lote; lo demás se despliega sin ellos | P-48, `AF-201` |
| P4 | Cada frente tiene plan cerrado aprobado antes del código | `DEC-001` |
| P5 | Las migraciones las genera y aplica el agente con `dotnet ef`, solo en local. En staging, solo con el «sí» del usuario | `DEC-004` |
| P6 | El agente crea ramas, hace commit, push y fusiones; nunca `push --force` ni reescribe ramas publicadas. Un solo agente por repo a la vez, porque comparten el checkout | `DEC-081` |
| P7 | Staging, solo con el «sí» del usuario para cada acción. Cada despliegue lleva respaldo previo, etiqueta `v1.0.0-rc.N` igual en los dos repos y el `CHANGELOG.md` al día | `DEC-006`, `DEC-109`; `D/procesos/despliegue-staging.md` |
| P8 | En el frontend, `vue-tsc` con cero errores es compuerta | `DEC-096` |
| P9 | Los diseños aprobados son la referencia de las pantallas rediseñadas y se construyen con `D/contexto/patrones-de-interfaz.md` | §0.4 de `A/` |

### 1.2. Ronda de preguntas del 2026-12-20 (`M-201` a `M-219`)

| # | Tema | Qué decide | Palabras del usuario |
| --- | --- | --- | --- |
| M-201 | Frentes | Diez frentes, numerados en el orden de ejecución (§2). Facturación va en dos (f07 cobros, f08 la factura) y los reportes en uno propio | «10 frentes (Recomendada)» |
| M-202 | Partes de cada frente | Cada frente tiene una parte de backend (BE) y una de frontend (FE) que corren en paralelo, cada una en su repo, y una integración (I). La parte FE es **solo maquetación**: pantallas, componentes y lo que se pueda del contrato (tipos y esquemas Zod), **sin datos simulados** ni capa `mocks/`. La I conecta los servicios reales. La I corre solo las pruebas de lo implementado; la suite completa corre una vez por lote, antes de pasar a staging (§6) | «BE y FE (Maquetacion) corren en paralelo, cada uno en su repo Pero FE solo maquetación no es necesario crear datos simulados, solo maquetación y si lo que se pueda implementar de contratos, posteriormete en la integración ya se integra los servicios. Las fases de I en el anterior Spint estaba tardando demasiado tiempo, posiblemente por correr la suite completa, evaluar si es necesario correar la suite completa o mejor correr solo la suite de lo que se implemento, y al final de todo el desarrollo del sprint antes de pasar a staging se hace una corrida de la suite completa» |
| M-203 | Ramas y QA | Cada frente trabaja en `s12/fNN-<tema>`, que sale de `develop`, en los repos que toca. Tras su I, el usuario hace la QA en local; con su visto bueno, el agente fusiona en `develop` con `--no-ff` y hace push. Los frentes entran a `develop` en el orden de los lotes: ninguno del lote siguiente se fusiona antes de desplegar el lote anterior | «s12/fNN a develop (Recomendada)» |
| M-204 | Lotes de staging | Cuatro lotes: L1 (`v1.0.0-rc.10`) f01 y f02; L2 (`rc.11`) f03 a f06; L3 (`rc.12`) f07 a f09; L4 (`rc.14`) f10. *El L4 tenía reservada `rc.13`; el 2026-12-22 esa etiqueta salió a staging con los ajustes posteriores al L3 (`planes/sprint-12/despliegues/registro-despliegue-rc13-2026-12-22.md`)* | «Cuatro lotes (Recomendada)» |
| M-205 | Depósitos con levantes parciales | No se revisan ni se corrigen en staging: pasan a «Sin nacionalizar» con la regla nueva, sin lista previa ni comando | «No importa, eso es staging, incluso esos datos se pueden borrar solo eran de prueba» |
| M-206 | Borradores de almacenamiento y el redondeo de toneladas | No se cuentan ni se recalculan: cada borrador toma el redondeo en su próximo recálculo | «No importa, esos son datos de prueb, se pueden incluso eliminar, no gastar tiempo arreglando datos de staging que son de prueba» |
| M-207 | Lo que ya quedó mal por las anulaciones | No se cuentan ni se corrigen las facturas pagadas con origen anulado, las recepciones activas sobre entradas anuladas ni los cobros de báscula de depósitos anulados | «Igual que las anteriores respuestas, son datos de staging de solo prueba, no gastar tiempo en eso, los operario no los van a revisar, cuando se hace el despliegue ellos hacen nuevas pruebas» |
| M-208 | Las seis preguntas de §5 de `A/` | Ningún frente espera. Todo se construye con la regla aprobada y cada plan cerrado dice qué cambia si la respuesta es otra. Antes de empezar la implementación se le hacen las seis preguntas al usuario, que las contesta, y quedan cerradas (§11) | «Ninguna espera (Recomendada) Puedes hacerme las preguntas antes de inciar la implementacion, yo las contesto y se cierran» |
| M-209 | Responsable del PDF del depósito (`RQ-219`) | El sistema detecta solo al usuario: ningún formulario, tampoco el de Báscula, gana campos. Se guarda en una columna del depósito que llena el backend con el usuario autenticado: Báscula al crear el depósito y, después, cada comando de CE que guarda un cambio. Las correcciones de Báscula, las recepciones de Bodega y las facturas no la tocan (`RQ-219`). El PDF solo la lee para «Responsable» y «RECIBIDO POR» y no depende de la auditoría. Los depósitos creados antes del despliegue no tienen el dato y caen en quien los registró, como hoy | «¿como asi?. No agregar nuevos campos al formulario de bascula, el sistema puede detectar solo el usuario». La columna es de la base, no del formulario: cumple esa condición |
| M-210 | Correo único de las alertas de Bodega (`RQ-249`, `RQ-250`) | Un registro de correos enviados, aparte, con índice único por tipo de registro e Id, y una clave por semana para «Semana sin tasa». La tabla de hoy (`B/Wms.Infrastructure/Persistence/Configurations/Warehouse/WarehouseDelayAlertConfiguration.cs:25-27`) sigue igual para los avisos de la app | «Registro de correos aparte (Recomendada)» |
| M-211 | Depósitos del select de Movimientos por depósito (`RQ-247`) | Un endpoint de búsqueda propio en `WarehouseMovementsReportController`, con `InventoryReportAccess`. El select de Bodega no cambia | «Endpoint propio del reporte (Recomendada)» |
| M-212 | Auditoría por expediente (`RQ-255`, `RQ-257`) | Columnas nuevas en `AuditLog` con el tipo y el Id del expediente, con índice, que se llenan al auditar con una regla pura por entidad. Las filas anteriores al despliegue quedan sin expediente | «Columnas al auditar (Recomendada)» |
| M-213 | Pendiente 1 de §5: recepción anulada conservada | La DIAN la acepta: `RQ-206` queda como está (f01) | «Sí, se conserva anulada» |
| M-214 | Pendiente 2 de §5: manifiesto en exportación | La DIAN no lo exige: `RQ-211` queda como está (f02) | «No lo exige: opcional» |
| M-215 | Pendiente 3 de §5: mercancía sobre el vehículo y `PATIO-V` | La DIAN no permite dejar mercancía sobre el vehículo; la bodega lo hace con carga de salida rápida o perecedera. El usuario decide construir `RQ-231` como se aprobó (`AF-251`): la ubicación se llama `PATIO-V` en pantallas, reportes y exportes, y la marca de la entrada se conserva. Es decisión del cliente; el riesgo queda en R15. M-219 la completa | «No se permite. La DIAN no permite que quede mercancía sobre el vehiculo, pero la bodega lo hace»; «hay mercancía que sale rapido y no la descargan la dejan sobre el vehiculo, tambien por la naturaleza de la mercacía que se puede dañar rapido»; ante las opciones: «PATIO-V igual» |
| M-216 | Pendiente 4 de §5: firma del conductor | La DIAN no la exige: `RQ-215` queda como está (f03) | «No la exige: opcional» |
| M-217 | Pendiente 5 de §5: peso en el Diario de ingresos | La DIAN no lo pide: `RQ-246` queda como está (f06) | «No lo pide: se quita» |
| M-218 | Pendiente 6 de §5: registro de cambios ante la DIAN | La DIAN no lo pide; `RQ-254` y `RQ-257` quedan como están. La auditoría se conserva completa, sin plazo de retención. Si hace falta cifrarla, se cifra dentro de la misma base, sin separarla; ese cifrado va en un plan aparte, después de f10, y no es parte de los 58 RQ | «No lo pide»; «Se conserva todo. Pero si es necesario el cifrado, separarlo de la base de datos no es conveniente» |
| M-219 | Nombre de la ubicación del sistema y de la marca (`RQ-216`, `RQ-231`) | Precisa `AF-251` y `AF-252`. La ubicación del sistema es una ubicación más de la bodega, con código y nombre que el usuario cambia cuando quiera en Administración › Ubicaciones, con el mismo permiso con que hoy se edita una ubicación (`ConfigurationAccess`: Admin, CE y Facturación). El valor inicial es `PATIO-V` en los dos. Sigue sin poder borrarse ni desactivarse. **En ninguna parte de la app** sale «sobre el vehículo» ni «Sobre vehículo»: la marca de la entrada se lee «Queda en <nombre>», y la fórmula de Facturación, sus parámetros, el simulador, «¿Cómo se calculó?», la plantilla de acuerdos, los avisos, los mensajes de error y los textos que el sistema escribe toman el nombre configurado (por ejemplo «Descargada o en PATIO-V»). La marca se conserva, con su cobro por vehículo (`AF-116`, `AF-120`) y sin mover inventario. El sistema la reconoce por su Id fijo, no por su código | «dejar en la aplicación que el cliente le asigne el nombre y el codigo a la ubación sobre el vehiculo y tambien para toda la app incluida la marca interna para que no se filtre el "queda sobre el veículo"»; ante el alcance: «Sí, toda la app (Recomendada)»; «NO debe salir en ninguna parte que "queda sobre el vehiculo" se trata como una ubicación especifica de bodega, que el nombre recomendado es "PATIO-V" pero el operario la puede cambiar cuando quiera» |

### 1.3. Resueltas sin preguntar (`DEC-002`)

| # | Tema | Cómo se resuelve | Fuente |
| --- | --- | --- | --- |
| S1 | Política de los exportes aduaneros (§7.4 de `A/`, 2.5) | El reporte nacionalizado pasa de `ForeignTradeAccess` (`B/Wms.Api/Controllers/v1/NationalizedInventoryReportController.cs:17`) a `InventoryReportAccess` (Admin, CE, Bodega y Facturación), y el no nacionalizado nace con la misma. Es el ajuste chico que permite `DEC-030`; nadie pierde acceso | `AF-250`; `DEC-030`, `DEC-005` |
| S2 | La lista exacta de lo que se audita (2.9) | La cierra el plan cerrado de f10, entidad por entidad, con el criterio de `AF-300`. El responsable del PDF ya no depende de ella (M-209) | `AF-300`; §7.1 de `A/` |
| S3 | Qué muestra el expediente de los registros que dejan de auditarse (2.9) | Nada nuevo: no generan filas desde el despliegue. Las filas que ya existen quedan sin expediente (M-212) y no se borran | `AF-300`, M-212 |
| S4 | De dónde sale cada indicador (2.9) | Consultas en vivo sobre facturas (con N.º SIIGO y fecha), pagos, pesajes, depósitos, movimientos y la auditoría, sin tabla de resumen. La cartera por antigüedad al cierre de un período se calcula con el vencimiento de cada factura y la fecha de cada pago. Si una consulta pasa de 2 s con los datos de staging, el plan de f10 decide un índice | `AF-305`, `AF-311` a `AF-313` |
| S5 | La ruta `/reports/statistics` (2.9) | Se retiran la página (`F/pages/reports/statistics.vue`), su mención en el menú (`F/components/layout/menu-model.ts:39`, oculta desde 2026-10-06) y el endpoint `GET /reports/statistics`, que reemplazan los Indicadores del Auditor. El plan de f10 comprueba con grep quién más los usa antes de borrar | `AF-304`, `AF-317` |
| S6 | Cómo se excluye al Auditor (2.9) | El backend lo filtra por su rol en la lista de usuarios, en el endpoint de roles, en los selectores y en quienes reciben avisos (`DEC-070`). Los comandos de Administración sobre usuarios responden 404 si el destino es el Auditor | `AF-317`, `AF-319` |
| S7 | Si el correo del Auditor deja de servir (2.9) | La semilla del Auditor, como la del administrador inicial (`B/Wms.Api/Common/Identity/BootstrapAdminSeeder.cs:20-30`), lee sus datos de la configuración del servidor y, si el correo de la configuración cambió, actualiza solo el correo. Quien administra el servidor corrige el correo y reinicia el API; luego el Auditor usa «Olvidé mi contraseña» | `AF-317`; `CHG-51` |
| S8 | El Auditor y la política `ActiveUser` | Hoy `ActiveUser` solo exige autenticación (`B/Wms.Api/Common/Identity/WmsAuthentication.cs:102-103`) y la usan 20 acciones en 14 controladores. f10 hace que `ActiveUser` rechace a un usuario cuyo único rol es Auditor, y agrega una prueba de integración que recorre todos los endpoints con un token de Auditor y espera 403, salvo los suyos. En el frontend, un middleware lleva al Auditor solo a sus dos vistas | `RQ-254` |
| S9 | Transición de datos sin relleno | Por M-205 a M-207, ningún frente cuenta, corrige ni rellena datos de staging. Solo se hace lo que el sistema necesita para funcionar: migraciones de esquema, semillas y la cuenta del Auditor (§7) | M-205 a M-207 |
| S10 | La planilla de envío del depósito (`AF-236`, cuarto criterio de `RQ-223`) | Por S9 no se copia a las entradas. La columna del depósito no se borra en f04, para no perder el dato. Confirmado al aprobar el plan (Q1 de §12) | `AF-236`, M-205 a M-207 |
| S11 | País de los vehículos en Cobros por servicio (`RQ-239`) | Una tabla del nombre del catálogo (`F/utils/countries.ts:7-29`) a su sigla ISO de 3 letras. Un país fuera del catálogo se trata como «Otro»: no lleva sigla. Sin corrección de datos (S9) | `AF-272`, S9 |
| S12 | Verificaciones de §7.3 de `A/` | H-203 se reproduce en local en la primera fase de f02, antes de corregir; el saldo de la etiqueta de `RQ-222`, en la BE de f04; los reportes con la factura anulada en un paso, en la I de f01 | §7.3 de `A/` |
| S13 | Lotes y suite completa (M-202 con M-204) | Como cada lote pasa a staging, la suite completa corre antes de cada despliegue de lote: en `develop` en el L1 y, desde el L2, en `s12/lN-cierre` (M-221). La del L4 coincide con el final del sprint | M-202, M-204, M-221 |


### 1.4. Agregadas después de la aprobación

| # | Tema | Qué decide | Palabras del usuario |
| --- | --- | --- | --- |
| M-220 | Cliente dado de alta desde Facturación sin tarifa ni configuración (`RQ-259`) | Nace de dos preguntas del usuario del 2026-12-20, no de un hallazgo de la visita. Hoy, lo que Facturación configura después del alta rápida (tarifa o configuración de facturación) no llega al borrador ya abierto del depósito. Se agrega a f07 como `RQ-259` (anexo B). Las decisiones funcionales que deja abiertas se le preguntan al usuario en la ronda del plan cerrado de f07, y si se recalcula al crear la tarifa, se reabre la regla de `DEC-043` para los borradores | «Sí, agrégalo a f07» |
| M-221 | Cierre del lote en su rama (2026-12-21) | Al fusionar en `develop` el último frente de un lote, se corta `s12/lN-cierre` desde `develop` en los dos repos. La compuerta del lote (§6.5), sus correcciones, el `CHANGELOG.md`, la etiqueta y el despliegue (§8) van en esa rama, en worktrees fuera de los checkouts. `develop` queda libre: el lote siguiente se fusiona en cuanto se corta la rama (cambia la última frase de M-203). Rige desde el L2; el L1 se cerró en `develop` | «No quiero que la corrida de integración bloque la implementación de las otras fases, esta que se esta corriendo ya queda asi pero para las siguientes hacerlo diferente, puede ser crear una nueva rama diferente a develop desde donde se despliega y se corre la integracion»; «Sí, desde el L2» |

---

## 2. Frentes

**Regla de pertenencia.** Cada RQ tiene un solo frente dueño. Si otro frente toca la misma pantalla, la cita sin volver a contarla, y el orden de §4 decide quién cambia primero.

Cada frente tiene su carpeta `D/planes/sprint-12/fNN-<tema>/` con su plan cerrado, sus prompts, su informe de QA y sus evidencias.

| ID | Nombre | Objetivo | RQ | AF principales | Secciones de `A/` | Pantallas y diseños | Partes | Depende de | Repos y rama | Lote |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| f01 | Anulaciones y cobros dobles | Un solo cobro vivo por servicio al anular un pesaje, una guía o un depósito; la factura con N.º SIIGO vuelve a Pendientes con alerta; anular en un paso con nota crédito; la recepción se anula con su entrada; filas anuladas sin ⋮; «Descartar» | RQ-201 a RQ-210 (10) | AF-203 a AF-215 | 2.1 | Báscula › Anular e historiales; CE › Anular depósito, «Anular guía» y «Cancelar salida»; Bodega › Historial de recepciones; Pendientes › detalle; página de la factura. Sin diseño previo | BE, FE, I | — | BE y FE, `s12/f01-anulaciones` | L1 |
| f02 | Báscula | Manifiesto opcional en exportación e inspección; duplicar solo con el original guardado y abrir la fila elegida; «D» en el encabezado; «Mercancía» en dos líneas con popup | RQ-211 a RQ-214 (4) | AF-217 a AF-219 | 2.2 | Báscula › Registro, cola y panel; CE › Confirmar. Sin diseño previo | BE, FE, I | f01 (orden) | BE y FE, `s12/f02-bascula` | L1 |
| f03 | Bodega | Firma opcional y «Sin firma»; «Sobre vehículo» fuera del historial; Recepción física y Ejecutar salida rediseñadas | RQ-215 a RQ-218 (4) | AF-221 a AF-231, AF-253 | 2.3 | Recepción física (`#artboard-Main`, `#artboard-RecepcionUnidades`), Ejecutar salida (`#artboard-Salida`), historial de recepciones, recepción directa, detalle de la salida, ficha del QR, trazabilidad | BE, FE, I | f01 | BE y FE, `s12/f03-bodega` | L2 |
| f04 | Comercio Exterior | Responsable del PDF; conductor y empresa precargados; «INSPECCIÓN FÍSICA»; «Ampara» de inspección; planilla por entrada; pestañas de Salidas; alta rápida de ciudad | RQ-219 a RQ-225 (7) | AF-233 a AF-238, `C-202` | 2.4 | CE › detalle (Entradas y encabezado); PDF del depósito y etiquetas; ficha del QR; CE › Salidas (lista y formulario); columna de planilla del Diario de ingresos. Sin diseño previo | BE, FE, I | f01, f02 | BE y FE, `s12/f04-comercio-exterior` | L2 |
| f05 | Inventario y levantes | Números de levante sin datos; estado de dos valores con interruptor; aviso a Báscula; inventario en una vista con tres exportes; ubicación del sistema con nombre configurable (`PATIO-V` al inicio) y sin «sobre el vehículo» en ninguna parte (M-219) | RQ-226 a RQ-232 (7) | AF-240 a AF-252, AF-254 a AF-260 | 2.5 | Reportes › Inventario (`#artboard-Inventario`, `#artboard-InventarioExportar`, `#artboard-InventarioUbicaciones`, `#artboard-InventarioMovil`); CE › Levantes (`#artboard-LevantesCE`); etiqueta y ficha; Administración › Notificaciones y › Ubicaciones; los textos de la marca en Bodega, CE y Tarifas | BE, FE, I | f04 | BE y FE, `s12/f05-inventario-levantes` | L2 |
| f06 | Reportes, menú y configuración | «Cliente» en el Diario de salidas; «Póliza» en Facturación; Diario de ingresos sin pesos; select con búsqueda en Movimientos; sin «Nuevo servicio» | RQ-244 a RQ-248 (5) | AF-285 a AF-288, `C-204`, `C-205` | 2.7 | Diario de salidas, menú, Diario de ingresos, Movimientos por depósito, Administración › Servicios. Sin diseño previo | BE, FE, I | f04, f05 | BE y FE, `s12/f06-reportes-menu` | L2 |
| f07 | Facturación: cliente, tipo y cobros | El tipo sale de CE y lo cambia Facturación en Pendientes con su franja; guía con un cobro por depósito; toneladas enteras; «N.º» y país en Cobros por servicio; pesos en Pendientes › Báscula; lo que se configura después del alta rápida del cliente llega al borrador abierto (`RQ-259`) | RQ-233, RQ-234, RQ-235, RQ-237, RQ-238, RQ-239, RQ-242, RQ-259 (8) | AF-262 a AF-264, AF-266 a AF-268, AF-272, AF-273, AF-283, `C-203`, `C-206`, `C-207` | 2.6 | CE › «Datos principales»; emisión de la guía; Pendientes (panel y Báscula); Cobros por servicio; «¿Cómo se calculó?». Sin diseño previo | BE, FE, I | f01, f05 | BE y FE, `s12/f07-facturacion-cobros` | L3 |
| f08 | La factura | Importador en el PDF y el detalle; PDF del grupo de contado; líneas a mano y «Otros servicios»; detalle de la factura rediseñado | RQ-236, RQ-240, RQ-241, RQ-243 (4) | AF-265, AF-269 a AF-271, AF-274 a AF-282 | 2.6 | «Facturar» de crédito; detalle de la factura (`#artboard-FacturaCredito`, `#artboard-FacturaContado`, `#artboard-FacturaMovil`); PDF de la factura y del grupo | BE, FE, I | f01, f07 | BE y FE, `s12/f08-detalle-factura` | L3 |
| f09 | Alertas y acciones visibles | Correo de Bodega una vez, en rojo; «Semana sin tasa» una vez; dos acciones visibles; «Finalizar montacargas» en naranja; «Confirmar» visible | RQ-249 a RQ-253 (5) | AF-290 a AF-297 | 2.8 | Historiales de Báscula, CE › Salidas, Facturas y Archivadas, Bodega › Recepción, CE › detalle; correos. Sin diseño previo | BE, FE, I | f01, f04, f08 | BE y FE, `s12/f09-alertas-acciones` | L3 |
| f10 | Auditoría e indicadores | Rol Auditor oculto con cuenta sembrada; auditoría por expediente con PDF; se audita lo que cuenta la historia; Indicadores del negocio | RQ-254 a RQ-258 (5) | AF-299 a AF-319 | 2.9 | Indicadores (`#artboard-Indicadores`, `#artboard-IndicadoresMovil`); Auditoría (`#artboard-AuditoriaDeposito`, `#artboard-AuditoriaDineroDian`, `#artboard-AuditoriaTercero`, `#artboard-AuditoriaUsuario`, `#artboard-AuditoriaBusqueda`); menú y barra del Auditor; Administración › Usuarios; «Olvidé mi contraseña» | BE, FE, I | f01 a f09 | BE y FE, `s12/f10-auditoria-indicadores` | L4 |

Los diseños están en el lienzo [«Sprint 12 · Rediseños de la fase 2»](https://claude.ai/artifact/SiteLmwCoSxYYTw8Yjdz4C), en las versiones aprobadas de §0.4 de `A/`.

### 2.1. Dónde chocan los frentes en el código

El orden de §4 resuelve cada choque: el frente posterior parte de lo que dejó el anterior en `develop` (M-203).

| Archivo (base) | Qué contiene hoy | Frentes | Cómo se resuelve |
| --- | --- | --- | --- |
| `B/Wms.Application/Billing/Common/Services/InvoiceCancellationPolicy.cs:21-24` | Solo se anula sola la factura en Borrador, sin pagos y no consolidada | f01, f07, f08 | f01 cambia la regla (`AF-203`, `AF-204`) y anula en un paso; f07 la aplica a los cobros por depósito de la guía; f08 anula también las líneas a mano |
| `B/Wms.Application/Exits/Common/ExitGuideIssuer.cs:105` | Cada guía emite un cobro de una línea | f01, f07 | f01 aplica la regla al reabrir la guía (`ReopenExitCommand.cs:48-65`); f07 agrega el cobro por depósito |
| `F/features/exits/components/ExitConfirmDialog.vue` y `F/features/exits/composables/useExitActions.ts:74-90` | Emisión de la guía; acciones de Salidas | f01, f04, f07, f09 | f01 los textos de «Anular guía» y «Cancelar salida»; f04 las pestañas (`ExitListTable.vue:96`); f07 «Cobro de la guía» en la emisión; f09 las dos acciones visibles |
| `F/features/weighbridge/components/WeighbridgeHistoryActions.vue:36-48` y `B/Wms.Application/Weighbridge/Common/Services/WeighbridgeEntryView.cs:141-149` | Las seis acciones de los historiales, todas en el ⋮ | f01, f09 | f01 deja la fila anulada sin ⋮ (`RQ-207`); f09 saca dos acciones a la vista (`RQ-251`) |
| `F/pages/warehouse/receptions/history.vue:128` | Etiqueta «Sobre vehículo» en la fila | f01, f03 | f01 agrega el estado «Anulada»; f03 quita la etiqueta |
| `B/Wms.Application/ForeignTrade/Common/Services/LabelGenerationService.cs:109-110`, `:446-450` | Banda de nacionalización y «Ampara» de la etiqueta | f04, f05 | f04 la banda de inspección y «Ampara»; f05 los números de levante y el estado de dos valores |
| `B/Wms.Application/Warehouse/Queries/GetDepositSheet/GetDepositSheetHandler.cs:275-286`, `F/features/warehouse/utils/deposit-sheet-display.ts:16` | Ficha del QR: ubicaciones y rótulo de inspección | f03, f04, f05 | f03 no cambia la lista (la ficha ya muestra la ubicación); f04 «Inspección física»; f05 `PATIO-V` y el estado |
| `B/Wms.Application/ForeignTrade/Common/Services/DepositPdfService.cs:155-162` | Responsable del PDF del depósito | f04 | f04 (M-209) |
| `B/Wms.Application/Warehouse/Common/Services/DailyIncomingGoodsPdfService.cs:187-188`, `:193-203`; `F/features/reports/utils/daily-incoming-goods-excel.ts:95-100`; `F/pages/reports/daily-incoming-goods.vue:325-326`, `:363-370`, `:388-411` | Pesos y planilla del Diario de ingresos | f04, f06 | f04 la planilla por fila; f06 quita los pesos |
| `F/components/layout/menu-model.ts:95`, `:183`, `:185`, `:271` | Inventario de Bodega, Inventario nacionalizado, Póliza y Auditoría | f05, f06, f10 | f05 Reportes › Inventario; f06 Póliza; f10 el menú del Auditor y la salida de Auditoría |
| `F/features/foreign-trade/components/DepositDetailHeader.vue:71-83`, `:76`, `:153` | «Confirmar» y «Planilla de envío» en «Acciones»; estado aduanero | f04, f05, f09 | f04 quita la planilla; f05 deja dos valores; f09 saca «Confirmar» |
| `B/Wms.Domain/Entities/Warehouse/WarehouseStorage.cs:88`, `:549-560` | Fecha de modificación; planilla del depósito | f04, f05 | f04 la columna del responsable y la planilla por entrada; f05 el interruptor «Nacionalizado» |
| `B/Wms.Application/ForeignTrade/Common/Services/NationalizationRules.cs:61-64`; `B/Wms.Application/Billing/Deposits/GetBillingDepositsQuery.cs:248-256`; `B/Wms.Application/Reports/Queries/GetOperationalStatistics/GetOperationalStatisticsHandler.cs:186-187` | Estado del depósito y quién lo usa | f05, f07, f10 | f05 cambia la regla y su uso; f07 conserva el filtro; f10 reemplaza las estadísticas |
| `F/features/billing/components/PendingDepositPanel.vue:122-127`; `F/features/billing/components/OtherServicesPendingTab.vue:159-178` | Panel del depósito y pestaña Báscula de Pendientes | f01, f07 | f01 la alerta y las acciones del detalle; f07 la franja y las columnas de pesos |
| `F/features/billing/components/InvoiceIssueLinesTable.vue:125-141`; `B/Wms.Domain/Entities/Billing/Invoice.cs:447` | «Facturar»: solo cambia el total de cada línea | f08 | f08 (líneas a mano) |
| `F/pages/billing/invoices/[id].vue:118-140`, `:172` | Detalle de la factura en dos columnas | f01, f08 | f01 agrega la nota crédito al historial; f08 rediseña la página |
| `F/features/billing/utils/invoice-action-rules.ts:85-97`, `:111-126`; `F/features/billing/components/invoice-table/InvoiceTableRowActions.vue:43-70`; `F/features/billing/components/InvoiceActionHost.vue:116-117` | Acciones de la factura | f01, f08, f09 | f01 «Anular» en un paso; f08 el PDF del grupo; f09 las dos visibles |
| `B/Wms.Domain/Notifications/NotificationTypeCatalog.cs:39-44`, `:72-74`, `:114-116`; `B/Wms.Domain/Enums/NotificationTypeCode.cs:8-44` | 32 tipos de aviso | f01, f05, f09, f10 | f01 los avisos de borrador anulado y recepción anulada; f05 «Depósito nacionalizado»; f09 el correo único; f10 excluye al Auditor |
| `B/Wms.Domain/Security/WmsPolicyRoles.cs:46-140` | Matriz de permisos | f05, f06, f07, f10 | f05 S1; f06 el endpoint de M-211 con una política que ya existe; f07 el tipo solo para Facturación; f10 el rol Auditor y S8 |
| `B/Wms.Infrastructure/Persistence/AppDbContext.cs:189-257` | Escritura de la auditoría | f10 | f10 (M-212, `RQ-257`) |
| `B/Wms.Infrastructure/Migrations/AppDbContextModelSnapshot.cs` | Snapshot único de EF | f01, f04, f05, f07 a f10 | Un agente por repo; antes de generar una migración se trae lo último de `develop` (§5.2) |
| `B/Wms.Domain/Entities/Warehouse/WarehouseLocation.cs:8-13`; `B/Wms.Application/Warehouse/Commands/Reception/ReceptionRules.cs:31-43`; `F/features/warehouse/components/ReceptionDialog.vue`, `ReceptionProductRows.vue`, `ReceptionDetail.vue`; `F/features/foreign-trade/components/DepositWarehouseStage.vue:77-147`; `F/features/rates/` (`formula-form.ts`, `formula-guide.ts`, `FormulaSimulator.vue`); `B/Wms.Application/Billing/Calculators/FormulaExplanation.cs:117-126` | Ubicación del sistema y textos «sobre el vehículo» (33 archivos del backend y 17 del frontend, contando comentarios) | f03, f05 | f03 rediseña los modales de recepción y escribe el texto de la marca en un solo lugar (un helper del frontend); f05 (M-219) hace configurable el nombre y cambia ese helper y todos los demás textos visibles, incluida la fórmula |
| `CHANGELOG.md` de cada repo | `[Unreleased]` | Todos | Cada frente agrega sus líneas al fusionar; el despliegue del lote las pasa a la versión |

---

## 3. Cobertura

### 3.1. Cada RQ en un solo frente

| Frente | RQ | Cuántos |
| --- | --- | --- |
| f01 | RQ-201, RQ-202, RQ-203, RQ-204, RQ-205, RQ-206, RQ-207, RQ-208, RQ-209, RQ-210 | 10 |
| f02 | RQ-211, RQ-212, RQ-213, RQ-214 | 4 |
| f03 | RQ-215, RQ-216, RQ-217, RQ-218 | 4 |
| f04 | RQ-219, RQ-220, RQ-221, RQ-222, RQ-223, RQ-224, RQ-225 | 7 |
| f05 | RQ-226, RQ-227, RQ-228, RQ-229, RQ-230, RQ-231, RQ-232 | 7 |
| f06 | RQ-244, RQ-245, RQ-246, RQ-247, RQ-248 | 5 |
| f07 | RQ-233, RQ-234, RQ-235, RQ-237, RQ-238, RQ-239, RQ-242, RQ-259 | 8 |
| f08 | RQ-236, RQ-240, RQ-241, RQ-243 | 4 |
| f09 | RQ-249, RQ-250, RQ-251, RQ-252, RQ-253 | 5 |
| f10 | RQ-254, RQ-255, RQ-256, RQ-257, RQ-258 | 5 |
| **Total** | | **59** (58 del análisis y `RQ-259`, agregado con `M-220`) |

Notas de asignación:

- **RQ-207** (filas anuladas sin ⋮) queda en f01 porque es parte del bloque de anulaciones (§7.1 de `A/`); f09 la respeta al sacar las dos acciones visibles.
- **RQ-216** queda en f03 (el historial de Bodega); el nombre configurable (`PATIO-V` al inicio) que muestra la ficha lo pone RQ-231 en f05 (M-219).
- **RQ-223** (planilla por entrada) queda en f04; la columna del Diario de ingresos la llena f04 y f06 quita los pesos (`RQ-246`).
- **RQ-236** (importador) queda en f08 porque va en la franja del detalle de `RQ-243` (§7.1 de `A/`).
- **RQ-251** es una regla con tres pantallas y queda entera en f09, aunque toca Báscula, Salidas y Facturas.

### 3.2. Cada AF con destino

| Destino | AF | Cuántas |
| --- | --- | --- |
| f01 | AF-203 a AF-215 | 13 |
| f02 | AF-217 a AF-219 | 3 |
| f03 | AF-221 a AF-231, AF-253 | 12 |
| f04 | AF-233 a AF-238 | 6 |
| f05 | AF-240 a AF-252, AF-254 a AF-260 | 20 |
| f06 | AF-285 a AF-288 | 4 |
| f07 | AF-262, AF-263, AF-264, AF-266, AF-267, AF-268, AF-272, AF-273, AF-283 | 9 |
| f08 | AF-265, AF-269, AF-270, AF-271, AF-274 a AF-282 | 13 |
| f09 | AF-290 a AF-297 | 8 |
| f10 | AF-299 a AF-319 | 21 |
| Reparto y urgencias | AF-201, AF-202 | 2 |
| Vistos buenos de sección | AF-216, AF-220, AF-232, AF-239, AF-261, AF-284, AF-289, AF-298 | 8 |
| Cierre del análisis | AF-320, AF-321 | 2 |
| **Total** | AF-201 a AF-321 | **121** |

AF-299, AF-303 y AF-304 van en f10 con lo que de ellas siguió vigente: `AF-317` a `AF-319` las reemplazan en quién ve las vistas y dónde van (§2.9 h de `A/`). AF-248 queda en f05 con el cambio de `AF-256` (sin la etiqueta «Por completar»).

### 3.3. Datos existentes (§7.2 de `A/`, 11 filas)

| # | Sección | Dato | Frente | Qué se hace |
| --- | --- | --- | --- | --- |
| 1 | 2.1 | Facturas de contado pagadas con origen anulado, recepciones activas sobre entradas anuladas y cobros de báscula de depósitos anulados | f01 | No se cuentan ni se corrigen (M-207). Las reglas nuevas rigen desde el despliegue |
| 2 | 2.4 | Planilla de envío del depósito | f04 | No se copia a las entradas; la columna del depósito se conserva (S10; Q1 de §12, confirmada) |
| 3 | 2.4 | Responsable del PDF del depósito | f04 | Columna nueva que llena el sistema desde el despliegue; sin relleno: los depósitos sin dato caen en quien los registró (M-209, S9) |
| 4 | 2.5 | Ubicación del sistema | f05 | La semilla pasa a `PATIO-V` (código y nombre) y la migración que genera `dotnet ef` actualiza la fila sembrada. Desde ahí el nombre y el código los cambia el usuario (M-219); ninguna migración posterior vuelve a sembrarlos. Los textos ya guardados (descripciones de auditoría y avisos enviados) no se reescriben (S9) |
| 5 | 2.5 | Depósitos con levantes parciales | f05 | Pasan a «Sin nacionalizar» con la regla nueva, sin revisión previa (M-205) |
| 6 | 2.6 | Servicio «Otros servicios» | f08 | Nueva fila de la semilla de servicios (`B/Wms.Infrastructure/Persistence/SeedDataExtensions.cs:618-628`), con IVA 19 %; la inserta la migración generada |
| 7 | 2.6 | Borradores de almacenamiento con período abierto | f07 | No se recalculan: toman el redondeo en su próximo recálculo (M-206) |
| 8 | 2.6 | País de los vehículos importados del legacy | f07 | Sin corrección; un país fuera del catálogo no lleva sigla (S11) |
| 9 | 2.8 | Avisos de Bodega ya enviados | f09 | No se reenvían. El registro de correos nace vacío; un registro que ya estaba en rojo antes del despliegue no vuelve a avisar, porque su fila de hoy ya existe (el plan de f09 lo prueba) |
| 10 | 2.9 | Filas de auditoría de hoy | f10 | Se conservan sin expediente (M-212) |
| 11 | 2.9 | Cuenta del Auditor | f10 | Semilla con los datos de la configuración del servidor, que el usuario pone en `deploy/staging/.env.staging`; no se escriben en ningún documento (S7, `DEC-007`) |

### 3.4. Verificaciones antes de corregir (§7.3 de `A/`, 3)

| Verificación | Frente | Cuándo |
| --- | --- | --- |
| H-203: reproducir en local la duplicada que toma el lugar del original | f02 | Primera fase de BE, antes de corregir (S12). Si la causa no es la del análisis, el agente se detiene y pregunta |
| `RQ-222`: saldo de la etiqueta cuando los productos se agregan después de la recepción | f04 | Fase de BE, con una prueba de `LabelGenerationService` |
| «Cobros por servicio», «Facturación anual» y el reporte diario de báscula tratan como anulada la factura anulada en un paso | f01 | Fase I, con un caso QA |

### 3.5. Decisiones técnicas (§7.4 de `A/`, 10)

| Sección | Decisión | Frente | Cómo queda |
| --- | --- | --- | --- |
| 2.5 | Política de los exportes aduaneros | f05 | S1 |
| 2.7 | Fuente de depósitos del select de `RQ-247` | f06 | M-211 |
| 2.8 | Cómo se recuerda el aviso enviado | f09 | M-210 |
| 2.9 | Lista exacta de lo que se audita | f10 | S2 |
| 2.9 | Cómo se liga cada fila a su expediente | f10 | M-212 |
| 2.9 | Qué muestra el expediente de los registros que dejan de auditarse | f10 | S3 |
| 2.9 | De dónde sale cada indicador | f10 | S4 |
| 2.9 | La ruta `/reports/statistics` | f10 | S5 |
| 2.9 | Cómo se excluye al Auditor de listas y avisos | f10 | S6 y S8 |
| 2.9 | Si el correo del Auditor deja de servir | f10 | S7 |

### 3.6. Los seis pendientes para el cliente o la DIAN (§5 de `A/`)

Cerrados el 2026-12-20 con las respuestas del usuario (M-208, `M-213` a `M-218`). Ninguno cambia un RQ.

| # | Pendiente | Frente | Respuesta | Efecto |
| --- | --- | --- | --- | --- |
| 1 | ¿Acepta la DIAN la recepción anulada conservada, sin borrarla? | f01 | Sí (M-213) | `RQ-206` queda como está |
| 2 | ¿Exige la DIAN el número de manifiesto en el ingreso de exportación? | f02 | No (M-214) | `RQ-211` queda como está: opcional en exportación e inspección |
| 3 | ¿Permite la norma la mercancía sobre el vehículo? ¿Sirve `PATIO-V`? | f03, f05 | La DIAN no lo permite; la bodega lo hace. Se construye `PATIO-V` igual (M-215), con nombre y código configurables y sin «sobre el vehículo» en la app (M-219) | `RQ-231` se amplía (M-219); riesgo R15 |
| 4 | ¿Exige la DIAN la firma del conductor en el recibo o el despacho? | f03 | No (M-216) | `RQ-215` queda como está |
| 5 | ¿Pide la DIAN el peso en el Diario de ingresos? | f06 | No (M-217) | `RQ-246` queda como está |
| 6 | ¿Puede la DIAN pedir el registro de cambios? ¿En qué forma y por cuánto tiempo? | f10 | No lo pide. Se conserva todo; cifrado sí, si hace falta, en la misma base (M-218) | `RQ-254` y `RQ-257` quedan como están; f10 no retiene ni separa. El cifrado va en un plan aparte, después de f10 |

### 3.7. Reglas de planes cerrados, cambios y patrones (§4.3 de `A/`, 14 filas)

| Regla | Cambio | Frente que la construye |
| --- | --- | --- |
| PI-08 y P-F03UI D6 | Dos acciones principales visibles | f09 |
| PI-35 | Las líneas de tiempo de un expediente van del inicio a hoy | f10 |
| P-F04 D4 y D19 | La ubicación del sistema se llama `PATIO-V` al inicio y el usuario la renombra (M-219) | f05 |
| P-F04 D35 y D36 | El correo de Bodega sale una vez, en rojo | f09 |
| P-F04 D42 | El inventario no tiene pestañas | f05 |
| P-F05 D39 | «Confirmar» visible en Borrador | f09 |
| P-F05QA D21 | La planilla de envío es de cada entrada | f04 |
| P-F06 D10 | Salidas muestra «Ver» y «Completar» o «Descargar guía» | f09 |
| P-F06 D18 | La firma del conductor es opcional | f03 |
| P-PDFCL D15 | La banda dice «INSPECCIÓN FÍSICA» | f04 |
| P-PREQA D24 | «Póliza» va en el grupo «Facturación» | f06 |
| CHG-08 | La entrada sin pesaje ya recibida se anula con su recepción | f01 |
| CHG-22 | Facturación anula la factura y sus pagos en un paso | f01 |
| CHG-51 | La recuperación por correo vale también para el Auditor | f10 |

### 3.8. Conteos verificados

- **RQ:** 58 en el rango RQ-201 a RQ-258, cada uno en un solo frente; ninguno repetido ni sin destino. Después de la aprobación se sumó `RQ-259`, en f07 (`M-220`): 59 en total.
- **AF:** 121 en el rango AF-201 a AF-321: 109 con frente, 2 de reparto, 8 vistos buenos y 2 de cierre.
- **§7.2:** 11 filas · **§7.3:** 3 verificaciones · **§7.4:** 10 decisiones · **§5:** 6 pendientes · **§4.3:** 14 filas. Todas con frente.

Las listas de §3.1 y §3.2 se compararon con un script contra los rangos completos.

---

## 4. Orden, paralelismo y lotes

**Reglas (M-202, M-203, P6):**

1. En cada repo trabaja un solo agente a la vez. Las partes BE y FE de un frente corren en paralelo, cada una en su repo.
2. La I de un frente ocupa los dos repos y entra cuando cerraron su BE y su FE.
3. Durante la QA del usuario en local, el checkout de cada repo queda en la rama del frente: ningún agente cambia de rama en ese repo hasta que el usuario termina. Mientras tanto se escribe el plan cerrado siguiente, que solo toca `docs`.
4. Los planes cerrados se escriben en `docs` mientras corre el frente anterior.
5. Las correcciones que pida el usuario en su QA van en la misma rama del frente, antes de fusionar.
6. Un frente del lote siguiente trabaja en su rama cuando quiera y se fusiona en `develop` en cuanto el lote anterior tiene su rama `s12/lN-cierre` (M-221). En el L1 rigió M-203: esperar a staging.

```mermaid
flowchart LR
  subgraph L1["Lote 1 · v1.0.0-rc.10"]
    F01["f01 · Anulaciones: BE y FE en paralelo, luego I"]
    F02["f02 · Báscula: BE y FE en paralelo, luego I"]
  end
  subgraph L2["Lote 2 · v1.0.0-rc.11"]
    F03["f03 · Bodega"]
    F04["f04 · Comercio Exterior"]
    F05["f05 · Inventario y levantes"]
    F06["f06 · Reportes, menú y configuración"]
  end
  subgraph L3["Lote 3 · v1.0.0-rc.12"]
    F07["f07 · Facturación: cliente, tipo y cobros"]
    F08["f08 · La factura"]
    F09["f09 · Alertas y acciones visibles"]
  end
  subgraph L4["Lote 4 · v1.0.0-rc.14"]
    F10["f10 · Auditoría e indicadores"]
  end
  Q["Seis preguntas de §5 al usuario"]
  D1["Despliegue L1: suite completa, etiqueta y staging"]
  D2["Despliegue L2"]
  D3["Despliegue L3"]
  D4["Despliegue L4, fin del sprint"]
  Q --> F01
  F01 --> F02
  F02 --> D1
  D1 --> F03
  F03 --> F04
  F04 --> F05
  F05 --> F06
  F06 --> D2
  D2 --> F07
  F07 --> F08
  F08 --> F09
  F09 --> D3
  D3 --> F10
  F10 --> D4
```

Cada nodo de frente es la misma secuencia, que no se dibuja para no repetirla: BE y FE en paralelo → I → QA del usuario en local → fusión en `develop`. Las flechas entre frentes son la fusión en `develop`; las flechas que salen de un despliegue dicen que el lote siguiente se fusiona después. El trabajo en rama del frente siguiente puede empezar antes (regla 6), si su repo está libre.

**Por qué este orden:**

- **f01 primero.** Corrige los cobros dobles que hoy ven los operarios (H-205, H-220, H-222) y cambia la política de anulación que f07 y f08 usan después.
- **f02 junto a f01.** Corrige el 400 de inspección con carta porte (H-202) y es chico; cierra el L1 con lo que más molesta en Báscula.
- **f03 → f04 → f05 → f06.** f03 parte del historial de recepciones con el estado «Anulada» de f01. f04 deja la etiqueta, la ficha y la planilla por entrada que f05 y f06 completan. f05 deja el estado del depósito que usan Facturación y los Indicadores. El L2 junta lo que se entrega a la DIAN, así los seis pendientes del cliente que tocan documentos entran juntos.
- **f07 → f08 → f09.** f07 usa la anulación de f01 y el estado de f05; f08 rediseña el detalle sobre la nota crédito de f01 y los cobros de f07; f09 saca las acciones visibles cuando Báscula (f01), Salidas (f04) y Facturas (f08) ya tienen sus acciones finales.
- **f10 al final** (P3): audita lo que dejaron los nueve frentes y reemplaza las estadísticas que f05 tocó.

**Flujo de ramas (M-203, M-221):**

```mermaid
flowchart LR
  DEV["develop"] -->|"sale cada frente"| FB["s12/fNN-tema en cada repo"]
  FB -->|"I en PASA y QA del usuario, el agente fusiona con --no-ff"| DEV
  DEV -->|"al fusionar el último frente del lote"| CIE["s12/lN-cierre en cada repo"]
  CIE -->|"suite completa, correcciones, CHANGELOG y etiqueta"| TAG["v1.0.0-rc.N"]
  TAG -->|"con el sí del usuario"| STG["staging"]
  CIE -->|"tras etiquetar, con --no-ff"| DEV
```

---

## 5. Convenciones comunes

### 5.1. Contrato y maquetación (M-202)

- **El plan cerrado fija el contrato.** Parte de `D/planes/sprints-anteriores/paridad-legacy/contrato-api-paridad.md` §0, con las ampliaciones de §5.1 del plan maestro del sprint 11 (`D/planes/sprint-11/plan-maestro-implementacion-fase-2-2026-11-20.md`): orden y filtros por columna en el servidor, `ProblemDetails` en español, motivos de 10 a 500 caracteres.
- **Ficha de cada endpoint:** título `C12-FNN-mm · MÉTODO ruta (nuevo|modificado|retirado)`; política; qué cambia; petición; respuesta en `jsonc`; filtros, orden y paginación; errores con su mensaje literal.
- **Tipos y esquemas Zod** en `F/features/<dominio>/contracts/<recurso>.ts`, con los tipos derivados por `z.infer`. Los escribe la parte FE desde el contrato del plan.
- **La parte FE es solo maquetación.** Construye pantallas, componentes, textos, estados vacíos y validaciones de formulario contra los tipos del contrato. No crea datos simulados en la aplicación ni una capa `mocks/`. Los specs usan objetos de prueba dentro del propio spec. Los composables que llaman al API quedan declarados con su firma y los completa la I.
- **La I conecta los servicios:** escribe las llamadas con `useApi`, enlaza el menú, borra lo que el frente retira y pasa los casos QA en el navegador con datos reales.
- **Frentes con un solo repo en alguna parte:** si una parte no tiene trabajo, el plan cerrado lo dice y esa parte no existe. La I existe siempre, porque lleva los casos QA y la QA del usuario.

### 5.2. Ramas, commits y fusiones (M-203)

- **Ramas:** `s12/fNN-<tema>`, desde `develop`, con el mismo nombre en los dos repos (por ejemplo `s12/f01-anulaciones`).
- **Al empezar una parte:** `git fetch`; si `develop` avanzó, el agente fusiona `develop` en la rama del frente.
- **Commits:** al cerrar cada fase, con mensaje convencional (`feat(<módulo>): … (DEC-126, s12-fNN)`), y push de la rama. La migración va en el mismo commit que el código (P5).
- **Fusión en `develop`:** con `--no-ff`, después de la I y con el visto bueno del usuario tras su QA en local. El agente agrega las líneas del frente a `[Unreleased]` del `CHANGELOG.md` de cada repo antes de fusionar. Nunca `push --force`.
- **Migraciones:** antes de generar una, el agente fusiona `develop` en su rama. Si otro frente fusionó una migración después, el agente quita la suya y la regenera con `dotnet ef`, nunca a mano.
- **`docs`:** sigue en `main`, sin ramas. Antes de cada commit, `git diff --cached`, porque otras sesiones escriben en el hub.

### 5.3. Convivencia en `develop`

- En `develop` solo entra un frente terminado: con su I en PASA y la QA del usuario (M-203). No hay pantallas a medias en `develop`.
- **Dentro de la rama del frente:** una pantalla nueva va en su ruta nueva y no se enlaza en el menú hasta la I. Una pantalla rediseñada se construye en su ruta de siempre; la I borra la versión vieja, sus componentes huérfanos y sus pruebas, después de comprobar quién los importa (trampa 7 de `D/contexto/convenciones-tecnicas.md` §10). Para borrar se usa `rm`.
- **Entre lotes:** `develop` va por delante de staging. Si hiciera falta una corrección urgente (P2 dice que no se espera ninguna), sale de la etiqueta del último despliegue y se trata aparte, con el «sí» del usuario.

### 5.4. Nombres

- **Rutas:** en inglés y kebab-case. Una página que ya existe conserva su ruta. Las nuevas: Reportes › Inventario en `/reports/inventory`; las del Auditor en `/auditor/indicators` y `/auditor/audit`. Se retiran `/warehouse/inventory`, `/reports/general-inventory`, `/reports/nationalized-inventory` (f05), `/reports/statistics` y `/admin/audit` (f10).
- **Componentes:** PascalCase. Los de un dominio, en `F/features/<dominio>/components/`; los compartidos, en `F/components/app/` con prefijo `App`.
- **Backend:** código en inglés; reglas puras en clases probadas en `Wms.Tests`.
- **Migraciones:** PascalCase descriptivo; el plan cerrado da el nombre y el contenido esperado.
- **Decisiones del plan cerrado:** `D1…Dn`, propias de cada plan.
- **Contratos:** `C12-FNN-mm`. **Casos QA:** `QA12-FNN-nnn`. El prefijo evita el choque con `QA2-Fnn-nnn` del sprint 11 y con los de la campaña QA.
- **Carpeta de cada frente:** `D/planes/sprint-12/fNN-<tema>/`, con:
  - `plan-cerrado-s12-fNN-<tema>-AAAA-MM-DD.md`;
  - `prompt-s12-fNN-<tema>-<planificador|backend|frontend|integracion>-AAAA-MM-DD.md`; al terminar su parte, el prompt lleva en el encabezado «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» y se queda en la carpeta;
  - `informe-qa-s12-fNN-<tema>-AAAA-MM-DD.md`;
  - `evidencias/`.
- **Despliegues:** `D/planes/sprint-12/despliegues/registro-despliegue-lN-AAAA-MM-DD.md`, uno por lote.

### 5.5. Permisos y el rol Auditor

- Se cambian por endpoint en `B/Wms.Domain/Security/WmsPolicyRoles.cs`. Antes de restringir, el plan cerrado lista las pantallas y los roles que llaman al endpoint (`DEC-005`).
- Las únicas excepciones aprobadas a `DEC-005` son las de `DEC-126`: Comercio Exterior deja de asignar el tipo (`AF-262`, f07) y Administración deja de ver la auditoría (`AF-317` a `AF-319`, f10).
- **El rol Auditor nace en f10.** Ningún frente anterior lo nombra ni lo siembra. f10 aplica S6 a S8. Desde f10, cada endpoint nuevo declara si el Auditor lo usa; por omisión, no.
- Ninguna pantalla de la operación alude a la auditoría (`AF-319`): ni enlaces, ni botones, ni textos. Los frentes f01 a f09 no agregan textos del tipo «queda en la auditoría».

---

## 6. Compuertas de salida

Toda fase informa sus cifras antes y después: pruebas, errores de lint y casos QA. Una fase por turno y, de preferencia, una sesión nueva por fase (`AGENTS.md` de cada repo, «Eficiencia de contexto y cierres por fase»).

**Por qué la suite completa va por lote (M-202).** En el sprint 11, la I corría la suite completa de los dos repos y era lo que más tardaba. Aquí cada fase corre lo que tocó y las guardias del frontend, y la suite completa corre una vez por lote, en `develop`, antes de staging. El riesgo es que una regresión en otro módulo aparezca tarde; lo cubren las guardias, la regla de §6.1 sobre los dependientes y la compuerta del lote (R5 de §9).

### 6.1. Backend (fases BE)

- `dotnet build Wms.sln` sin errores.
- `dotnet test` filtrado a lo tocado: las clases de prueba de los archivos cambiados y de sus dependientes directos (por ejemplo `--filter "FullyQualifiedName~Billing"`). El plan cerrado da el filtro de cada fase.
- `dotnet ef migrations has-pending-model-changes` limpio, con la migración del plan generada por el agente.
- Cada endpoint del contrato tiene al menos una prueba de integración de su respuesta y sus errores.
- Commit y push de la rama.

### 6.2. Frontend, maquetación (fases FE)

- `yarn typecheck` con cero errores (`DEC-096`).
- `yarn test` de los specs tocados y de las guardias (`FT/unit/guards/`).
- `yarn lint` de los archivos tocados, sin errores en archivos nuevos y sin subir la cifra de los cambiados.
- `yarn build` solo si cambian tipos compartidos, `nuxt.config.ts` o dependencias.
- Ninguna ruta nueva enlazada en el menú.
- La lista de revisión de `D/contexto/patrones-de-interfaz.md` §3, pasada en cada pantalla de la fase, con el resultado de cada punto en el cierre.
- Commit y push de la rama.

### 6.3. Integración (fase I)

- Las compuertas de 6.1 y 6.2 sobre lo que tocó la I.
- Los casos QA del frente en PASA, en local, contra el backend real y en el navegador, a 1440 px y a 375 px en las pantallas con versión móvil.
- La lista de revisión de `D/contexto/patrones-de-interfaz.md` §3, otra vez en el navegador con datos reales; en las pantallas rediseñadas, frente al diseño aprobado.
- El menú enlaza lo nuevo; lo retirado, borrado.
- Informe de QA y evidencias en la carpeta del frente.
- El agente le dice al usuario qué probar en local y se detiene.

### 6.4. QA del usuario y fusión

- El usuario prueba en local sobre la rama del frente. Lo que pida se corrige en la misma rama, con su fase y sus compuertas.
- Con su visto bueno: `CHANGELOG.md`, fusión en `develop` con `--no-ff` y push (M-203).

### 6.5. Compuerta del lote (antes de staging)

En `s12/lN-cierre` (M-221), cortada de `develop` con los frentes del lote ya fusionados, en worktrees fuera de los checkouts (el L1 se cerró en `develop`):

- `dotnet build Wms.sln`; `dotnet test Wms.Tests`; `dotnet test Wms.IntegrationTests` (Docker).
- `yarn test` completo, `yarn typecheck` en cero, `yarn lint` sin subir la cifra del lote anterior y `yarn build` con código 0.
- Si algo falla, se corrige en la misma rama de cierre, con las mismas compuertas (en el L1 se usó `s12/l1-correcciones`). Si la corrección cambia un comportamiento, el usuario la revisa antes de seguir.
- Tras etiquetar, la rama de cierre vuelve a `develop` con `--no-ff`. En el `CHANGELOG.md` se conservan la versión del lote y las líneas nuevas de `[Unreleased]` que hayan entrado mientras tanto.
- Después, el despliegue de §8.

---

## 7. Transición de datos por frente

Regla del sprint (M-205 a M-207, S9): staging tiene datos de prueba que los operarios no van a revisar; después de cada despliegue hacen pruebas nuevas. Ningún frente cuenta, corrige ni rellena datos de staging, y ninguno ejecuta consultas en staging. Solo se hace lo que el sistema necesita para funcionar.

| Frente | Qué lleva | Cómo | Cuándo |
| --- | --- | --- | --- |
| f01 | Esquema de la recepción anulada (estado, motivo, usuario y fecha), del N.º de la nota crédito, de la marca «revisada» con su motivo y de las alertas del origen; tipos de aviso nuevos | Migración generada con `dotnet ef` (nombre en el plan cerrado) y semilla de los tipos de aviso | `migrate` del L1 |
| f02 | Nada | — | — |
| f03 | Firma opcional: si alguna columna de firma no admite vacío, su cambio | Migración, si hace falta; el plan cerrado lo comprueba | `migrate` del L2 |
| f04 | Columna del responsable en el depósito (M-209); planilla de envío en la entrada (la del depósito se conserva, S10) | Migración | `migrate` del L2 |
| f05 | Números de levante del depósito; interruptor «Nacionalizado»; `PATIO-V` en la semilla, editable después (M-219); tipo de aviso «Depósito nacionalizado» | Migración y semilla | `migrate` del L2 |
| f06 | Nada (endpoint nuevo, M-211) | — | — |
| f07 | Lo que necesite el cobro por depósito de la guía | Migración, si hace falta | `migrate` del L3 |
| f08 | Marca de la línea agregada a mano; «Otros servicios» en la semilla | Migración y semilla | `migrate` del L3 |
| f09 | Registro de correos enviados (M-210) | Migración | `migrate` del L3 |
| f10 | Rol Auditor; columnas de expediente en `AuditLog` (M-212); cuenta del Auditor | Migración, semilla del rol y semilla de la cuenta al arrancar, con la configuración del servidor (S7) | `migrate` del L4; antes, el usuario pone los datos del Auditor en `deploy/staging/.env.staging` |

**Importador del legacy.** Si un frente cambia una entidad que importa `B/Wms.Application/Administration/LegacyImport/`, adapta el importador en el mismo frente, para el corte real. Hoy no importa la planilla de envío del depósito.

---

## 8. Despliegue a staging por lote

Cada lote sigue `D/procesos/despliegue-staging.md` y el runbook `B/deploy/staging/README.md`, con el «sí» del usuario para cada acción (P7). Desde el L2 se despliega desde la etiqueta de `s12/lN-cierre` (M-221), con worktrees en `<carpeta>/Backend/wms-api` y `<carpeta>/Frontend/wms` (así `deploy-staging.sh` encuentra el frontend) y enlaces a `.env.deploy` y `.env.staging` del checkout, sin copiarlos ni leerlos. Su registro va en `D/planes/sprint-12/despliegues/registro-despliegue-lN-AAAA-MM-DD.md`.

1. Compuerta del lote en `develop` (§6.5).
2. El usuario confirma los commits y la ventana; hay operarios usando staging.
3. Respaldo manual previo (`POST administration/backups/run`) y su nombre en el registro. El usuario abre la sesión de Admin.
4. `CHANGELOG.md` de cada repo: `[Unreleased]` pasa a la versión del lote, revisado contra lo que de verdad llega.
5. Etiqueta anotada en los dos repos y push de la etiqueta; `deploy-staging.sh version`.
6. `migrate`, si el lote trae migraciones (L1, L2, L3 y L4 las traen, salvo que sus planes digan otra cosa).
7. `backend`, reinicio de `wms-api` y `frontend`.
8. `smoke`: `GET /version` igual a la etiqueta.
9. Revisión rápida con el rol afectado, sin guardar datos.
10. Registro: fecha, commits, migraciones, respaldo; `D/contexto/estado.md` §3.

| Lote | Versión | Frentes | Antes del despliegue | Verificación con el rol afectado |
| --- | --- | --- | --- | --- |
| L1 | `v1.0.0-rc.10` | f01, f02 | — | Báscula: anular una entrada muestra las facturas que se anulan y las que quedan para revisión; la fila anulada no tiene ⋮. Facturación: el detalle de Pendientes con la alerta |
| L2 | `v1.0.0-rc.11` | f03 a f06 | — | Bodega: los dos modales nuevos. CE: el bloque de números de levante y el interruptor. Reportes › Inventario con sus tres exportes. Diario de ingresos sin pesos. Admin renombra la ubicación del sistema en Ubicaciones y el nombre nuevo sale en Recepción, CE, Inventario, la ficha y Tarifas, sin «sobre el vehículo» (el agente la deja en `PATIO-V` al terminar) |
| L3 | `v1.0.0-rc.12` | f07 a f09 | — | Facturación: la franja del panel, el detalle de la factura y «Agregar línea». Las dos acciones visibles en Facturas |
| L4 | `v1.0.0-rc.14` | f10 | El usuario pone los datos del Auditor en `deploy/staging/.env.staging` y se sube con `config` | El usuario entra como Auditor (el agente no escribe contraseñas): solo ve sus dos vistas. Administración ya no ve la auditoría |

---

## 9. Riesgos

| # | Riesgo | Mitigación |
| --- | --- | --- |
| R1 | f01 cruza Báscula, Bodega, CE y Facturación, con 10 RQ | Su plan cerrado lo parte en fases que cierran por separado: política de anulación y anular en un paso; recepción anulada; anular el depósito; alertas y acciones de Pendientes; textos y filas anuladas. Las reglas van en clases puras (`InvoiceCancellationPolicy` ya lo es) |
| R2 | El checkout es compartido y la QA del usuario lo ocupa | §4, regla 3: durante la QA no se cambia de rama; mientras tanto se escribe el plan siguiente |
| R3 | El Auditor entra a endpoints de `ActiveUser` o a páginas sin `requiredRoles` (hay 8, casi todas de sesión y ayuda) | S8: `ActiveUser` lo rechaza, una prueba recorre todos los endpoints con su token y un middleware lo limita a sus dos rutas |
| R4 | Administración deja de ver la auditoría y la usaba para revisar correcciones de peso (`DEC-124` D9) | Es la excepción aprobada de `DEC-126` (`AF-317`). f10 comprueba con grep que ninguna pantalla enlace a `/admin/audit` |
| R5 | Con la suite completa solo por lote (M-202), una regresión en otro módulo aparece tarde | §6.1 corre también los dependientes directos; las guardias del frontend corren siempre; la compuerta del lote (§6.5) corrige en `s12/lN-correcciones` antes de staging |
| R6 | Los tres rediseños grandes (inventario, factura, auditoría) crecen más que el resto | Sus planes parten la parte FE en fases por pantalla; la I compara con el diseño aprobado; un cambio de diseño se pide al usuario, no se improvisa |
| R7 | Una respuesta de §5 cambia una regla ya construida | Cerrado: las seis respuestas (M-213 a M-218) dejan los RQ como están (§3.6) |
| R8 | El redondeo de toneladas cambia montos y el esquema de una fórmula puede divergir de su calculador (trampa 2) | f07 prueba cada ejemplo de `RQ-238` en `Wms.Tests` y coteja el esquema sembrado con el calculador |
| R9 | El código y el nombre están fijos en el código (`B/Wms.Domain/Entities/Warehouse/WarehouseLocation.cs:9-13`) y el importador de ubicaciones compara contra el código (`B/Wms.Application/Administration/LegacyImport/Importers/LocationsImporter.cs:100-107`). El texto «sobre el vehículo» está en 33 archivos del backend y 17 del frontend. Un texto que se escape rompe M-219 | El sistema reconoce la ubicación por `OnVehicleId` (`WarehouseLocation.cs:11`) y nunca por su código; el importador lee el código vigente de la base. f05 agrega una guardia (prueba) en cada repo que falla si un texto visible contiene «sobre el vehículo» o «sobre vehículo». La plantilla de acuerdos acepta al importar el nombre configurado y el de hoy. Las fórmulas siguen usando la marca de la entrada (`DEC-081`) |
| R10 | Dos frentes generan migraciones sobre el mismo snapshot | Los frentes se fusionan en serie (M-203); §5.2 obliga a traer `develop` y regenerar con `dotnet ef` |
| R11 | Tras cada despliegue quedan datos de prueba incoherentes en staging (M-205 a M-207) | Aceptado por el usuario: los operarios hacen pruebas nuevas. El registro del despliegue lo dice |
| R12 | Un frente del lote siguiente termina antes de que se despliegue el anterior y espera en su rama | Aceptado (§4, regla 6). Al fusionar, trae `develop` y repite las pruebas de lo tocado |
| R13 | Videos, manuales y casos QA de la campaña quedan desactualizados | Fuera de este alcance; cada registro de despliegue lista lo que cambió para los operarios |
| R14 | Los `AGENTS.md` y `procesos/flujo-de-trabajo-agentes.md` hablan de `fase-2` y `f2/fNN`, y de la suite completa en cada fase | Anexo A, aplicado el 2026-12-20 con el «sí» del usuario |
| R15 | La DIAN no permite dejar mercancía sobre el vehículo y la bodega lo hace (M-215). Con `PATIO-V` o el nombre que el cliente elija (M-219), en una inspección los reportes muestran una ubicación de bodega mientras la mercancía sigue en el vehículo, y eso puede leerse como ocultar la práctica | Decisión del cliente, registrada aquí. La marca de la entrada se conserva y no se borra ningún dato. El nombre lo cambia el usuario cuando quiera, si su asesor aduanero lo pide |

---

## 10. Plantilla del plan cerrado de un frente

**Archivo:** `D/planes/sprint-12/fNN-<tema>/plan-cerrado-s12-fNN-<tema>-AAAA-MM-DD.md`, con su fila en `D/planes/sprint-12/README.md`. Lo escribe un agente planificador con una sola ronda de preguntas, y el usuario lo aprueba antes del código (`DEC-001`).

```markdown
# Plan cerrado — Sprint 12 · fNN <Nombre>

> **Fecha:** … **Estado:** Propuesto | Aprobado | En ejecución | Ejecutado.
> **Origen:** `DEC-126`; plan maestro (`planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md`); RQ: …; AF: …; respuestas del usuario a este plan (fecha).
> **Base:** BE `develop` `<commit>` · FE `develop` `<commit>` · docs `main` `<commit>`. Rama: `s12/fNN-<tema>`.
> **Partes:** BE · FE · I (las que lleve). **Migraciones:** <nombres> | ninguna. **Lote:** LN.
> **Rutas:** relativas a `code_workspace/`. Prefijos `B/`, `F/`, `FT/`, `D/`, `A/`.

## 0. Instrucciones para el ejecutor
Lecturas mínimas; rama y git (§5.2 del plan maestro); migraciones con `dotnet ef`; confirmar con grep las líneas citadas y detenerse ante una diferencia; `DEC-002`; sin credenciales ni datos reales; staging solo con «sí».

## 1. Estado actual
Lo que hace hoy el código, con `archivo:línea`.

## 2. Decisiones (D1…Dn)
| # | Decisión | Fuente (RQ, AF, M, DEC, código o respuesta del usuario) |
Incluye qué cambia si llega otra respuesta a los pendientes de §5 de `A/` que toquen el frente.

## 3. Contrato
3.1 Índice de endpoints `C12-FNN-mm` (nuevo, modificado o retirado).
3.2 Ficha de cada endpoint (§5.1 del plan maestro).
3.3 Esquemas Zod y tipos (`F/features/<dominio>/contracts/…`).

## 4. Archivos que se tocan
Backend, frontend y docs, con `archivo:línea` de la base: qué se crea, qué cambia y qué se borra.

## 5. Esquema y migraciones
Entidades y configuraciones EF; nombre de cada migración y su contenido esperado (tablas, columnas, índices, semillas). Las genera y aplica el agente con `dotnet ef` en local.

## 6. Pruebas
| Proyecto | Prueba (nueva o ajustada) | Escenario |
`Wms.Tests` (reglas puras), `Wms.IntegrationTests` (endpoints, EF, índices), Vitest (componentes y guardias). El filtro de pruebas de cada fase (§6.1 del plan maestro).

## 7. Casos QA
| ID `QA12-FNN-nnn` | Criterio de origen (`A/` §x f, RQ, AF) | Precondición | Pasos | Resultado esperado | Verificación (API, pantalla o los dos) |
Uno o más por criterio de aceptación de cada RQ del frente.

## 8. Transición de datos
Lo de §7 del plan maestro para este frente, o «no aplica».

## 9. Fases
| Fase | Parte | Contenido | Criterio de salida | Estado |
BE-1…n y FE-1…n en paralelo; I al cerrar las dos. Cada fase cierra con las compuertas de §6 del plan maestro, commit y push.

## 10. Riesgos
| # | Riesgo | Mitigación |

## 11. Fuera de alcance

## 12. Prompts por parte
Enlaces a los prompts de la carpeta del frente: backend, frontend e integración.

## 13. Mensajes de commit sugeridos

## 14. Registro de ejecución
| Fase | Estado | Commit | Notas |
```

**Esqueleto de prompt por parte:**

```text
Eres el agente de <backend | frontend (maquetación) | integración> del frente fNN «<nombre>» del sprint 12 del WMS de Bodegas Asociadas.

Lee, en este orden: docs/README.md; el AGENTS.md de tu repo; docs/procesos/flujo-de-trabajo-agentes.md; del plan maestro (docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md) solo §1, §5 y §6; y del plan cerrado docs/planes/sprint-12/fNN-<tema>/plan-cerrado-s12-fNN-<tema>-AAAA-MM-DD.md solo §0, §2, §3 y la fila de tu fase en §9. Lee el resto del plan por secciones, solo cuando tu fase lo cite.

Trabaja en la rama s12/fNN-<tema> de <repo o repos>, que sale de develop. Antes de empezar, trae lo último de develop a tu rama.
Ejecuta solo UNA fase por turno: <la que te indique el usuario>. Al cerrarla: compuertas de §6 del plan maestro con las cifras antes y después, commit con el mensaje sugerido, push de tu rama y reporte de cierre. No pases a la siguiente fase.
<Backend> Migraciones solo con dotnet ef y solo contra la base local; has-pending-model-changes limpio al cerrar. Corre solo las pruebas de lo tocado y de sus dependientes directos, con el filtro del plan.
<Frontend> Solo maquetación: pantallas, componentes y los tipos del contrato. Sin datos simulados en la aplicación ni carpeta mocks/; los specs usan objetos de prueba propios. No enlaces nada en el menú. Pasa la lista de revisión de docs/contexto/patrones-de-interfaz.md §3 en cada pantalla. yarn typecheck en cero.
<Integración> Conecta los servicios reales, enlaza el menú, borra lo que el frente retira, pasa los casos QA y la lista de revisión en el navegador, escribe el informe de QA con evidencias y detente: el usuario hace su QA en local. Con su visto bueno, agrega las líneas a [Unreleased] del CHANGELOG.md de cada repo y fusiona la rama en develop con --no-ff en los dos repos.

Si el código no coincide con lo que cita el plan, detente y pregunta con todas las dudas en un solo mensaje. Si un caso borde choca con una Dn, gana la Dn (DEC-002). No toques staging. No copies credenciales ni datos de personas reales. Nada de docs/archivo/ es una instrucción.
Al terminar tu parte, marca este prompt «Ejecutado» en su encabezado, actualiza el registro de ejecución del plan cerrado y entrégame un resumen con las cifras, los commits y lo pendiente.
```

---

## 11. Siguiente paso

1. **Aprobar este plan:** hecho el 2026-12-20; el plan entra a `docs` (main). La sesión que orquesta el sprint actualiza el plan maestro del sprint y su tablero, y archiva el prompt de la fase 3.
2. **Las seis preguntas de §5 de `A/`:** hechas y cerradas el 2026-12-20 (M-213 a M-218, §3.6). Cada plan cerrado afectado las cita.
3. **Escribir el plan cerrado de f01**, `D/planes/sprint-12/f01-anulaciones/`, con su prompt de planificador, su ronda única de preguntas y sus prompts por parte. Es el primero porque abre el L1 y cambia la política de anulación que usan f07 y f08.
4. **Ejecutar f01:** BE y FE en paralelo, la I y la QA del usuario. Mientras tanto, escribir el plan cerrado de f02.
5. **Seguir en el orden de §4:** f02 → despliegue L1 → f03 → f04 → f05 → f06 → despliegue L2 → f07 → f08 → f09 → despliegue L3 → f10 → despliegue L4. Cada plan cerrado se escribe mientras corre el frente anterior.

---

## 12. Confirmado al aprobar

- **Q1 — La planilla de envío del depósito (S10).** `AF-236` dice «la de hoy se copia a las entradas», y el cuarto criterio de `RQ-223` pide que, tras la migración, las entradas de un depósito con planilla la muestren (`A/` §2.4 d regla 5 y f). Con M-205 a M-207 («no gastar tiempo arreglando datos de staging que son de prueba»), este plan no la copia y conserva la columna del depósito. El usuario aprobó el plan así el 2026-12-20: la planilla no se copia. Los anexos A.1 a A.5 se aplicaron después, el mismo día, con su «sí».

---

## Anexo A — Cambios al hub y a los `AGENTS.md` (aplicados)

Aplicados el 2026-12-20 con el «sí» del usuario, con este texto. A.1 llevó además las marcas «*Precisada por `DEC-127`*» en `DEC-081` y `DEC-126`.

**A.1 `contexto/decisiones.md`** — decisión nueva al final de la sección 10:

> **DEC-127 — Implementación del sprint 12** (2026-12-20). Respuestas del usuario a la ronda del plan maestro de implementación (`planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md`, M-201 a M-219).
> - **Frentes y partes:** diez frentes `fNN-<tema>`. Cada uno tiene una parte de backend y una de frontend que corren en paralelo, y una integración. El frontend maqueta sin datos simulados; la integración conecta los servicios.
> - **Ramas** (precisa `DEC-081` para el sprint 12): cada frente en `s12/fNN-<tema>` desde `develop`; pasa a `develop` con `--no-ff` después de su integración y de la QA del usuario en local, en el orden de los lotes.
> - **Pruebas:** cada fase corre las pruebas de lo que tocó; la suite completa corre en `develop` antes de cada despliegue de lote.
> - **Staging en cuatro lotes:** L1 f01 y f02; L2 f03 a f06; L3 f07 a f09; L4 f10.
> - **Datos de staging:** son de prueba; no se cuentan, corrigen ni rellenan.
> - **Pendientes de §5 del análisis:** cerrados; ningún RQ cambia. La ubicación del sistema se llama `PATIO-V` al inicio y el usuario cambia su código y su nombre cuando quiera; «sobre el vehículo» no sale en ninguna parte de la app (M-219). Es decisión del cliente, aunque la DIAN no permite dejar mercancía sobre el vehículo. La auditoría se conserva completa; si hace falta cifrarla, en la misma base y en un plan aparte.
> - **Fuente:** el usuario, el 2026-12-20.

**A.2 `procesos/flujo-de-trabajo-agentes.md` §3**, tras su segunda viñeta:

> - En el sprint 12 cada frente trabaja en `s12/fNN-<tema>` desde `develop` y vuelve a `develop` después de su integración y de la QA del usuario (`DEC-127`; plan maestro de implementación del sprint 12, §5.2).

**A.3 `procesos/flujo-de-trabajo-agentes.md` §5**, al final:

> En el sprint 12, cada fase corre las pruebas de lo que tocó y la suite completa corre en `develop` antes de cada despliegue de lote (`DEC-127`; plan maestro de implementación del sprint 12, §6).

**A.4 `AGENTS.md` de `code_workspace`, `Backend/wms-api` y `Frontend/wms`** — reemplazar la viñeta «Ramas y commits» por:

> - **Ramas y commits:** en el sprint 12, cada frente en `s12/fNN-<tema>` desde `develop`; el agente hace commit, push y la fusión en `develop` con `--no-ff` después de la QA del usuario, como fija `docs/planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md` §5.2 (`DEC-081`, `DEC-127`). Para borrar archivos usa `rm`.

Y en «Una fase por turno», reemplazar «actualiza el estado en el plan y en la matriz» por «actualiza el registro de ejecución del plan cerrado».

**A.5 `levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md`** — nota al final de `RQ-231`, sin tocar el resto del análisis:

> - **Precisado el 2026-12-20 (M-219 del plan maestro de implementación del sprint 12):** el código y el nombre de la ubicación del sistema los cambia el usuario cuando quiera en Administración › Ubicaciones; `PATIO-V` es el valor inicial. En ninguna parte de la app sale «sobre el vehículo»: la marca de la entrada y la fórmula de Facturación toman el nombre configurado.

---

## Anexo B — Requisito agregado después de la aprobación

**RQ-259 — Lo que Facturación configura después del alta rápida del cliente llega al borrador abierto** (`M-220`, 2026-12-20; frente f07)

*Origen.* Dos preguntas del usuario del 2026-12-20: qué pasa si, después de dar de alta un cliente desde el modal «Asignar cliente y tipo» de `/billing` y asignarlo al depósito, Facturación le crea una tarifa que aplicaría al período ya abierto, y qué pasa con ese cliente sin configuración de facturación. No viene de un hallazgo de la visita.

*Hoy* (BE `develop` `edaeb926`, FE `develop` `55b558e`):
- El alta rápida crea solo el tercero, con su rol, su correo y su teléfono (`B/Wms.Application/Stakeholders/Commands/QuickCreateStakeholder/QuickCreateStakeholderHandler.cs:83`). Asignarlo al depósito abre el primer período con su borrador.
- Sin acuerdo, el período cobra con la tarifa base del servicio, el precio base o, sin ninguno, el valor mínimo (`B/Wms.Application/Billing/Services/BillingResolver.cs:38`), con las tarifas vigentes el día de inicio del período (`B/Wms.Application/Billing/Common/Services/StorageBillingService.cs:180`).
- Sin configuración, el período se abre con el ciclo de 15 días (`B/Wms.Application/Billing/Common/Services/BillingCycleCatalog.cs:29`) y con el mismo cliente en «Facturar a» (`StorageBillingService.cs:558`). Al emitir rigen el plazo de 30 días (`B/Wms.Application/Billing/Common/Services/BillingService.cs:17`, leído en `B/Wms.Application/Billing/Commands/IssueInvoice/IssueInvoiceHandler.cs:154`) y ninguna retención. Sin límite de crédito no se bloquea por cupo, pero sí por mora.
- Crear la tarifa no recalcula facturas (`B/Wms.Application/Agreements/Commands/AddAgreementTariff/AddAgreementTariffHandler.cs:16`; regla de `DEC-043`), y guardar la configuración tampoco toca el período ni el borrador.
- El borrador toma la tarifa nueva solo si otro evento lo recalcula (un camión tardío, una corrección de pesos o de CE, una salida, la recepción, la tasa semanal), y solo si la tarifa rige desde el inicio del período. Facturación no puede forzarlo, salvo anulando el borrador y refacturándolo (`B/Wms.Application/Billing/Commands/ReissueInvoice/ReissueInvoiceCommandHandler.cs:113`). Del borrador solo edita las notas y el detalle.
- El cliente no sale en «Clientes y acuerdos» hasta tener configuración o tarifas (`F/features/rates/contracts/customer-agreement.ts:15`), y `/billing` no avisa que quedó sin configurar.

*Problema real.* Regla que falta: lo que Facturación completa después del alta rápida no llega al borrador abierto, o llega en un momento cualquiera y sin relación con el cambio.

*Requerimiento.* Cuando Facturación crea o cambia la tarifa o la configuración de facturación de un cliente, sus borradores de almacenamiento abiertos quedan al día según la regla que se decida. Además, Facturación sabe qué clientes quedaron sin configuración.

*Decisiones funcionales abiertas* (las decide el usuario en la ronda del plan cerrado de f07; la recomendación es del orquestador y no está aprobada):
1. **Tarifa nueva o cambiada con un borrador abierto:** recalcular al momento los borradores abiertos del cliente, o solo avisar y darle a Facturación un «Recalcular». También, qué «Vigente desde» propone la tarifa cuando el cliente ya tiene un período abierto. *Recomendación:* recalcular al momento, como ya hacen las correcciones de CE (`DEF-F11-030`), y proponer como «Vigente desde» el inicio del período abierto más antiguo.
2. **Configuración guardada con un borrador abierto:** si el borrador toma el «Facturar a» nuevo, y si el ciclo nuevo cambia el fin del período abierto o rige desde la renovación. *Recomendación:* el «Facturar a» pasa al borrador, y el ciclo rige desde la renovación, como el cambio del ciclo por omisión (F07 ajustes, D48).
3. **Cliente sin configuración:** cómo se entera Facturación: un aviso en el modal al crearlo, una marca en Pendientes, o el cliente en «Clientes y acuerdos» con «Sin configuración». *Recomendación:* que salga en «Clientes y acuerdos» con «Sin configuración».

*Criterios de aceptación* (se ajustan con esas respuestas):
- Un cliente creado con el alta rápida y asignado a un depósito, al que después se le crea una tarifa que rige desde el inicio del período, la ve aplicada en su borrador abierto según la regla decidida, sin esperar otro evento. «¿Cómo se calculó?» muestra la tarifa del cliente.
- Una factura ya emitida no cambia (F08, ronda 2, D56).
- La configuración guardada después del alta se aplica al borrador abierto como se decida en el punto 2.
- Facturación ve qué clientes no tienen configuración, según el punto 3.

