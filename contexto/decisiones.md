# Registro de decisiones vigentes

> **Para qué sirve:** las decisiones que el usuario o el negocio ya tomaron y que mandan sobre las descripciones de Linear, los documentos antiguos y lo que un agente deduciría del código. **No las reabras:** aplícalas. Si una tarea choca con una, pregunta antes de contradecirla.
> **Fecha de corte:** 2026-10-23. Muchas se tomaron en chats o en planes que ya no existen (`contexto/mapa-de-fuentes.md` §7). Este registro es hoy su única fuente escrita.
> **Cómo agregar una:** al final de su sección, con el siguiente número libre, la fecha, la decisión, el porqué y la fuente. Si una decisión reemplaza a otra, marca la vieja «Reemplazada por DEC-nnn» y no la borres.

## Índice

| ID | Tema |
| --- | --- |
| DEC-001…007 | Forma de trabajo |
| DEC-010…019 | Operación (báscula, depósito, salida) |
| DEC-020…029 | Facturación |
| DEC-030…034 | Permisos |
| DEC-040…049 | Migración del legacy y staging |
| DEC-050…059 | Respuestas a la auditoría de paridad (2026-10-23) |
| DEC-060…069 | Documentos impresos |
| DEC-070…079 | Notificaciones |
| DEC-080…109 | Levantamiento de noviembre de 2026 y ajustes posteriores |

## 1. Forma de trabajo

**DEC-001 — Plan cerrado antes del código** (2026-09-14). Todo cambio que no sea trivial empieza con un plan cerrado y sin ambigüedades en `docs/planes/`: cada duda resuelta con su fuente, archivos, esquema, pruebas y orden. El agente junta las preguntas en un mensaje y espera la aprobación antes de tocar código. *Por qué:* el usuario revisa las decisiones antes de que se escriba código.

**DEC-002 — Las decisiones del plan mandan** (2026-09-15). Si el texto de un plan choca con una de sus decisiones `Dn` en un caso borde, gana la decisión. Se aplica y se menciona en una línea, sin pedir aprobación. Solo se pregunta lo que ninguna decisión resuelve. *Por qué:* reabrir un punto que una decisión cubre cuesta una ronda.

**DEC-003 — `develop`, sin ramas y sin commits del agente** (2026-09-17). Se trabaja en `develop` de los dos repos. El agente no crea ramas ni ejecuta `git add`, `commit`, `push` o `merge`. Se detiene al final de cada fase y el usuario hace el commit. *Por qué:* el usuario revisa fase por fase con sus propios commits; la Ola 1 usó ramas y PR, y no quiere repetirlo. *Ramas y commits del agente, reemplazados por `DEC-081` para la fase 2.*

**DEC-004 — Migraciones con `dotnet ef`, por el agente** (2026-10-04; reemplaza la regla anterior de que las generaba el usuario). El agente genera, aplica, revierte o elimina migraciones y recrea la base **local** solo con comandos `dotnet ef`. Nunca edita a mano los archivos generados ni usa SQL manual. Staging y producción, solo con aprobación del usuario. *Por qué:* el historial anterior acumuló migraciones con nombres engañosos y una migración inválida; el 2026-10-01 se consolidó todo en `InitialParityLegacy`.

**DEC-005 — Sin retrocesos funcionales** (2026-10-03). Ninguna restricción de permisos, aunque la pida un plan, puede quitar a un rol una función que usa en su flujo. Antes de restringir se listan las pantallas y los roles que llaman al endpoint. *Origen:* restringir conductores y vehículos dejaba a Comercio Exterior sin «Agregar nuevo» en la orden de cargue.

**DEC-006 — Bases de prueba recreables, staging no** (2026-10-03 y 2026-10-06). Las bases locales se recrean: no hay backfills ni scripts de corrección de datos históricos. Staging tiene datos migrados y lo usan operarios: no se recrea ni se restaura sin un «sí» explícito, y nunca se escribe con SQL.

**DEC-007 — Datos reales y credenciales** (2026-10-06). Los datos reales del legacy solo viven en `db_legacy/trabajo/`, fuera de git. Los informes en git van sin datos de personas naturales. Las credenciales nunca se copian a documentos. En staging, el usuario inicia sesión y el agente usa esa sesión.

## 2. Operación

**DEC-010 — Premisas de pruebas** (2026-09-10, tras las pruebas con operarios). Rigen todos los ajustes:
1. **Báscula rápida:** la meta son ~30 s por camión, como en el legacy. Pantalla única con cola (WMS-31). *Precisada por `DEC-058` (2026-10-26): la cola ocupa la página y el proceso se abre en un panel propio sobre ella; la meta de ~30 s sigue.*
2. **Las cantidades del depósito son las declaradas en báscula.** Bodega solo informa y confirma. Comercio Exterior confirma e imprime la etiqueta sin esperar a Bodega (WMS-9). *Precisada por `DEC-080` (AF-77).*
3. **La unidad de carga es un concepto propio** (contenedor, tanquero, remolque). Bodega la recibe completa, sin contar producto por producto (WMS-30).
4. **Fechas editables:** si el camión entra el sábado y se procesa el lunes, todo lleva la fecha del sábado (WMS-33).

No propongas diseños que hagan esperar a Comercio Exterior por Bodega, ni que cuenten producto por producto dentro de unidades de carga.

**DEC-011 — Agencia de aduanas = SIA = intermediario.** Es un solo rol de negocio, con código canónico `CUSTOMS_AGENCY`. Un `"SIA"` o `"INTERMEDIARY"` en el código es un bug.

**DEC-012 — Fecha de ingreso y consecutivos** (Ola 1, 2026-09-14; Ola 2, 2026-09-17).
- La fecha de ingreso del depósito es la hora de Vigilancia del primer camión; los siguientes no la cambian. Báscula y Comercio Exterior pueden corregirla, sin límite hacia atrás y nunca hacia el futuro. *Precisada por DEC-051 (2026-10-23):* «sin límite hacia atrás» significa dentro de la estadía del primer camión.
- Rige la etiqueta, la fecha de la TRM, el año del consecutivo y el inicio del primer período de almacenamiento.
- Consecutivos de 5 dígitos, con reinicio anual y sin saltos: `2026T00001`, `2026BA00001` (solo importación), `2026EXP00001`, `2026INSP00001`, `2026S00001` (una serie para todas las guías) y `2026OC00001`. *Precisada por el plan de F01 de la fase 2 (D1, 2026-11-21): la salida de mercancía usa la serie `2026SM00001`, que reemplaza a `2026OC00001` de la orden de cargue.*
- Tiquetes y depósitos toman el año de la fecha de ingreso; guías y órdenes, el de su emisión.

**DEC-013 — Varios camiones por documento** (Ola 1, WMS-26). Completar el ciclo de un camión no cierra el servicio. Comercio Exterior cierra el ingreso de camiones de forma explícita, sin reapertura. Un camión tardío se registra, entra al stock, se recalcula la factura del período (DEC-022) y se avisa para reimprimir la etiqueta. Un error de facturación nunca bloquea báscula. *Cierre explícito del ingreso de camiones, reemplazado por `DEC-080` (AF-95).*

**DEC-014 — Unidad de carga** (Ola 2, comentarios de Linear del 2026-09-17).
- La mercancía se declara por unidad de carga, sin mezclar mercancía suelta con unidades en un mismo depósito.
- **Una unidad puede salir parcialmente** (contra el criterio original de que «sale completa»).
- Se cobra por unidad (`PER_CARGO_UNIT`).
- Los tipos de unidad son un catálogo global que amplía el administrador.
- El tanquero es un tipo de unidad, no un embalaje.

**DEC-015 — Unidad de medida y embalaje** (Ola 2, WMS-18). Se imprimen como campos separados. Las unidades de medida son un catálogo que administra el Admin (el enum desapareció). *Precisada por `DEC-057` (2026-10-26): la tarjeta va como el legacy (Ampara · Saldo · Mercancía, embalaje dentro del texto, sin unidad); el PDF del depósito y la guía siguen igual.* *Reemplazada por `DEC-080` (AF-22).*

**DEC-016 — Alcances recortados de la Ola 3** (comentarios de Linear del 2026-09-21):
- **WMS-12 no se implementa.** La etiqueta sigue solo en Comercio Exterior: nada de `LabelAccess` ni de marca «PRELIMINAR».
- **WMS-10 elimina los pesos por producto.** Báscula captura un único peso bruto del manifiesto. Las columnas de peso por producto quedan en `null`, no se borran.
- **WMS-17 conserva la orden de cargue y su flujo.** Solo deja de emitirse su PDF y se registran los datos de la orden externa. No se fusionan las pantallas de orden y guía. *Reemplazada por `DEC-080` (AF-30).*

**DEC-017 — Conductor** (QA, 2026-10-05; selector, 2026-10-08).
- En báscula, el conductor se identifica por documento: el mismo documento corrige al conductor, uno distinto busca o crea otro y lo reasigna. Nunca se reescribe al conductor anterior. *Reemplazada por `DEC-080` (AF-18).*
- Báscula y Bodega eligen al conductor con un selector paginado. Desde ahí se puede crear o corregir uno en un modal (lápiz con `PATCH /drivers/{id}` y el documento bloqueado).
- No se editan los conductores migrados para probar.

**DEC-018 — Montacargas con IVA opcional** (Ola 1, WMS-28). El servicio `MONTACARGAS` no lleva impuestos configurados. El cobro trae un check «Agregar IVA», desmarcado por defecto, que suma el IVA sobre el valor digitado. *Reemplazada por `DEC-080` (AF-105).*

**DEC-019 — Ajustes del plan de corrección** (2026-10-03).
- **D-1:** no se consolidan los cobros «por facturar» de báscula y montacargas.
- **D-2:** se retira «Cambiar modo de pago» del historial de báscula. El modo de pago de una guía sí se puede cambiar (corrección del 2026-10-08).
- CE-7 (ajuste de cantidad) es una operación de Comercio Exterior, no de Bodega, y registra kárdex.
- Repesar la salida responde 409 mientras alguna orden de cargue del camión no esté cargada. *Reemplazada por `DEC-080` (AF-14).*
- Un descartado sin salida aparece como «Cancelado» en trazabilidad.

## 3. Facturación

**DEC-020 — La factura de almacenamiento siempre se genera** (2026-07-16). Sin tarifa, o si la regla falla, el cargo usa el valor mínimo de la modalidad; sin mínimo, sale en $0. La advertencia va al detalle de la factura y a una notificación para Facturación, que corrige con un override de línea. Nunca una advertencia sin factura: el operario no tiene cómo regenerarla.

**DEC-021 — No hay creación manual de facturas en el frontend.** El sistema genera las facturas; Facturación asigna el N.º SIIGO, aprueba, envía y registra pagos. La pantalla de creación (`create.vue`), `BillingPreviewPanel.vue` y la consulta `GetStorageInvoiceDraft` se eliminaron; `BillingControllerSurfaceTests` asegura que no vuelvan. No los revivas.

**DEC-022 — Recálculo único de la factura del período** (Ola 1, 2026-09-14). Un solo mecanismo sirve para el camión tardío, la TRM manual y el ajuste CE-7.
- En Borrador o Pendiente de aprobación, la factura se recalcula.
- Aprobada, enviada, vencida o con pagos: se actualiza la misma factura, conserva el N.º SIIGO y se notifica a Facturación con el total anterior y el nuevo. Con pagos queda en Pago parcial si hay saldo, o Pagada con saldo a favor si no.
- Anulada: no se toca.
- Las líneas sobrescritas se reemplazan y la notificación lista el valor descartado.

**DEC-023 — TRM fuera de báscula** (Ola 1, WMS-24). *Reemplazada por `DEC-080` (AF-85).* *Desde `DEC-108`, la tasa semanal también puede registrarse sola desde la TRM oficial, con un switch.* *Se construye en F01 de la fase 2 con la tasa semanal (D15, D42); los depósitos migrados conservan su TRM del legacy (D7).*
- Se consulta a la DIAN con la fecha de ingreso al crear la factura del período.
- Si falla, el depósito queda con TRM pendiente y la factura se genera igual. Facturación digita la TRM manual (con motivo) antes de asignar el N.º SIIGO y aprobar.
- Una TRM manual nunca la reemplaza la DIAN, y una de la DIAN no se reemplaza a mano.

**DEC-024 — N.º SIIGO** (Ola 1, WMS-20; QA, 2026-10-05). El número de la factura legal lo asigna Facturación y queda fijo al aprobar. Una factura no fiscal (`IsZeroValue` o total 0) no lleva número fiscal. El diálogo de acciones incluye Enviar y Registrar pago. *«Queda fijo al aprobar», reemplazado por `DEC-080` (AF-104).* *Construida en F08 de la fase 2: «Facturar» pone el N.º SIIGO en un paso (AF-122); la factura de contado lo recibe una vez sin motivo y, con número, se corrige con motivo salvo en Anulada (AF-104; plan de F08, D11 y D17).*

**DEC-025 — Fórmulas de almacenamiento** (2026-07-09).
- `PERCENTAGE_OF_VALUE` cobra un % del CIF del lote completo y **no se multiplica por el stock**. Cambiarla alteraría convenios firmados.
- El prorrateo por saldo existe aparte, como `PERCENTAGE_OF_VALUE_PRORATED` (`CIF × CurrentStock / ReceivedQuantity`, base plana, mínimo sin prorratear). **Falta que el cliente confirme cuál aplica**; conviven ambas. *Precisada por `DEC-029` (2026-10-25): la prorrateada es la fórmula por defecto; la de lote completo queda para los convenios que la pidan. La base es el valor de la mercancía (FOB del ingreso), no el CIF.*
- No se prohíbe ninguna fórmula por lo que le falte al modelo de datos: el cliente cobra por vehículo, por contenedor o por tanquero en convenios reales (hoy `PER_VEHICLE` y `PER_CARGO_UNIT`). Solo `PER_VEHICLE_TYPE` es exclusiva del montacargas. *Las cuatro fórmulas de AF-116 son solo de Almacenamiento porque usan datos del depósito (plan de F07, D27).*

**DEC-026 — Almacenamiento por regla resuelta** (2026-07-09).
- La unidad de trabajo es el depósito: sus productos con stock se agrupan por la regla que les aplica y cada grupo es un cargo, con una línea en la factura del depósito.
- Las magnitudes del depósito (CIF, contenedores, vehículos) se cobran una sola vez. El CIF de un grupo se prorratea por `ReceivedQuantity`.

**DEC-027 — Tarifa base por producto y modalidad** (2026-07). Cuando no hay convenio, la tarifa sale de `ServicePricingRule`, espejo de `AgreementService`. «Tipo de depósito» es `OperationModality`, no un concepto aparte. El cálculo existe una sola vez.

**DEC-028 — Cantidad facturable en el recálculo** (2026-10-06, DEF-F11-017). El recálculo cobra el stock más las salidas netas por cargue desde que el período tomó su stock (`StorageBillableQuantity`), no el stock actual. *Precisada por `DEC-081`: las salidas se cuentan por guía emitida.*

**DEC-029 — FOB, CIF y tarifas del almacenamiento por porcentaje** (2026-10-25). Respuestas del usuario a las 10 decisiones del §7 de `analisis/analisis-fob-cif-legacy-v2-2026-10-24.md`. Precisa `DEC-025` y `DEC-041`. Lo marcado **«Se construye»** necesita plan cerrado (`DEC-001`).
- **Base del cobro: el FOB del ingreso** (§7.1). El porcentaje se cobra sobre el valor que se captura en el depósito, que en los migrados es `ingreso.preciomercancia` (FOB). No se captura el CIF al ingreso. *Por qué:* el historial no distingue las bases (0,7 % de diferencia), el CIF no se conoce al ingreso y los porcentajes se calibran sobre lo que ya está en los datos. *Precisada por `DEC-081` para la fórmula «descargada o sobre vehículo».*
- **El levante es CIF, como en el legacy** (§7.2). **Se construye.** El valor del levante se pide y se rotula «CIF» en el formulario, los listados, el detalle del depósito, el kárdex y la póliza («CIF UAP» y «CIF no UAP»). La póliza se liquida sobre ese CIF. Se corrige la premisa «el legacy rotula CIF pero suma el FOB» de `PolicySummaryCalculator` y `pages/reports/policies.vue`. Los datos migrados no cambian: `levante.fob_dolares` ya es el CIF. Los nombres de columna (`FobUsd`, `FobCop`) se pueden conservar. *El rótulo «CIF», reemplazado por `DEC-080` (AF-81).* *Construido en F05 de la fase 2 («Valor en aduanas» en pantallas, impresos y mensajes, D31).*
- **El depósito guarda un solo valor, con nombre neutro** (§7.3). **Se construye** (solo textos). Se rotula «Valor de la mercancía» en captura, detalle, fórmula, umbral, glosario y textos de facturación. Se documenta que equivale al FOB del ingreso. Desaparecen «Valor Comercial», «Valor declarado», «Umbral CIF» y «CIF» referidos al depósito. Sin campo nuevo ni migración.
- **El valor solo se corrige en Borrador** (§7.4). Se mantiene como hoy: CE devuelve el depósito a Borrador y la factura del período se recalcula (`DEC-056`). *Reemplazada por `DEC-080` (AF-76).*
- **Fórmula prorrateada por defecto** (§7.5; cierra la pregunta abierta de `DEC-025`). `PERCENTAGE_OF_VALUE_PRORATED` es la fórmula de la tarifa base de almacenamiento y la de los acuerdos nuevos. `PERCENTAGE_OF_VALUE` (lote completo) sigue disponible para un convenio que lo diga expresamente.
- **Acuerdos por cliente calibrados y validados** (§7.6). Se genera la lista de porcentajes calibrados por cliente, fuera del repo (`DEC-007`), y Facturación la coteja con los convenios reales, empezando por los 29 clientes que concentran el 80 % de las quincenas. Solo lo validado se carga como acuerdo en V2. Regenerar la lista exige consultar el volcado con aprobación del usuario.
- **Tarifa base para clientes sin acuerdo: la define Facturación** (§7.7; precisa T1 de `DEC-041`). Prorrateada y menor que T1, con el 0,141 % neto como referencia y el mismo mínimo de $50.000 con IVA. Facturación fija el porcentaje con su tarifa pública vigente.
- **Valor del levante una sola vez, con bloqueo** (§7.8). **Se construye.** El valor va en el primer producto del levante. Si el número de levante ya tiene valor en otro producto, el siguiente se guarda con valor 0: el aviso DF4 pasa a bloqueo (backend y formulario). La migración ya lo hace así (`LegacyReleaseFobSplitter`).
- **Exportación e inspección** (§7.9). Capturan el mismo «Valor de la mercancía», sin cambios. Facturación confirma si algún convenio de esas modalidades cobra por porcentaje; si ninguno, el valor queda informativo.
- **Antes de facturar en producción** (§7.10). T1 se reemplaza por la tarifa base de §7.7, se cargan los acuerdos validados y se factura **un mes en paralelo** con el sistema actual, comparando por cliente. Mientras tanto, staging sigue facturando con T1 a los clientes sin acuerdo.
- **Fuente:** el usuario, en la sesión del 2026-10-25, opción por opción.
- **Construido** (§7.2, §7.3, §7.5 en el formulario y §7.8) con `planes/plan-cerrado-dec-029-fob-cif-2026-10-25.md`: BE `dafd573` (migración `RenameValueFormulaLabels`), FE `d838535`; docs y verificación local el 2026-10-25. Sin desplegar en staging.

## 4. Permisos

**DEC-030 — Modelo de roles, sin permisos por usuario** (2026-10-07). El sistema sale a producción con los 6 roles y las políticas de `WmsPolicyRoles`. El plan de permisos por usuario queda diferido para una versión posterior (`planes/plan-cerrado-permisos-por-usuario-2026-10-07.md`, con su §11 de correcciones previas). Una necesidad puntual se resuelve con un ajuste chico a `WmsPolicyRoles`, respetando DEC-005. *Por qué:* cambiarlo invalidaría el QA cerrado, los videos, las guías y los scripts, y los operarios están probando con roles. *Ajuste de F05 (I-05 (1), 2026-11-26): `NoveltyWriteAccess` (Admin, Bodega y Comercio Exterior) para registrar, editar y anular novedades, que CE hace desde la etapa Bodega del depósito; nadie pierde acceso (`DEC-005`; `contexto/convenciones-tecnicas.md` §4).*

**DEC-031 — Aflojar por endpoint** (2026-07). Lecturas y catálogos que usan los flujos operativos → `ActiveUser`; escrituras operativas → `OperationalAccess` o la política específica; configuración de tarifas y facturación → restringida. Detalle en `contexto/convenciones-tecnicas.md` §4.

## 5. Migración del legacy y staging

**DEC-040 — Fuente y corte simulado** (2026-10-06).
- La fuente es `db_legacy/backupBodegas.sql`; `db.sql` está truncado.
- Corte simulado: `ultimo_fin_facturado = 2026-09-30`, y la facturación arranca el 2026-10-01.
- El corte real exige un volcado nuevo y repetir las fases 1 y 3 del plan de migración.

**DEC-041 — Tarifas aprobadas para la migración** (2026-10-06/07).
- T1: almacenamiento IMP al 0,295 % con mínimo de $50.000 con IVA. *Precisada por `DEC-029`: antes de facturar en producción, T1 se reemplaza por la tarifa base prorrateada que defina Facturación.*
- T2: mínimo IMP de $50.000.
- T3: báscula $16.806,72 + IVA.
- T4: guía $15.000 (el v2 la cobra aunque el legacy no lo hacía).
- Montacargas: tractomula 220.000, doble troque 150.000, sencillo 140.000, turbo 110.000, guacal/estiba 40.000, con IVA según el check.

**DEC-042 — Staging como ambiente de operarios** (2026-10-07). No se restauró el punto previo: los datos de QA (S6) quedan como ejemplo y hay datos de práctica `PRAC-`. Cuentas por rol `operario.*` y `qa.*`. La medición PRF-002 la hace un operario real. *Reemplazada en los datos y las cuentas por `DEC-043` cuando se ejecute su reinicio.*

**DEC-043 — Staging limpio con los datos del legacy para las pruebas de los operarios** (2026-10-27). Respuestas del usuario antes de la fase 13 del plan P1. Reemplaza los datos y las cuentas de `DEC-042`, precisa el corte de `DEC-040` y es la excepción aprobada a `DEC-006` para recrear la base de staging una vez.
- **Staging se recrea vacío y se migra de nuevo** con la herramienta de importación actual, después de la QA de la fase 13. No se restaura el respaldo del 6/10, porque lo cargó la herramienta vieja: sin año del depósito ni prórroga, y con el levante anterior a `DEC-029`. Antes se ensaya en local, en `wms_migracion`.
- **La fuente sigue siendo `backupBodegas.sql`** (junio de 2024). Los CSV de depósitos y levantes se regeneran con las consultas actuales, que traen la prórroga y el año. **El corte simulado pasa al día anterior al reinicio:** la facturación de cada depósito vivo arranca el día del reinicio, sin períodos atrasados.
- **Convenios:** una propuesta calibrada por cliente, con el método de `DEC-029` §7.6. Facturación la valida y solo lo validado se carga.
- **Para los operarios:** el Admin y una cuenta `operario.*` por rol, con cambio de contraseña al entrar, más las tarifas, los parámetros y los respaldos. **Sin datos de práctica ni de QA, y sin cuentas `qa.*`.** Los operarios registran sus propios camiones desde Vigilancia.
- **El reinicio es hoy, el 2026-10-27**, con el corte en el 2026-10-26.
- **La apertura de la facturación espera a los convenios validados.** Crear un convenio no recalcula las facturas existentes. Si Facturación no valida a tiempo, staging se reinicia sin convenios ni apertura, y los dos se corren después, con el primer período igual desde el día del reinicio.
- **Plan:** `planes/plan-cerrado-staging-limpio-legacy-2026-10-27.md`.
- **Fuente:** el usuario, en la sesión del 2026-10-27, opción por opción.
- **Ejecución:** fase 4 hecha el 2026-10-27 en staging. La base se recreó con 19 migraciones y el legacy se cargó con conteos idénticos al ensayo local. Quedaron las tarifas T1 a T4 y de montacargas, las 5 cuentas `operario.*` y los respaldos `local-staging` y `s3-externo`. Respaldos: `b88fdf98` antes del reinicio y `bf7bf952` «listo para operarios v2». Sin hoja validada, los convenios y `open-billing` quedan para la fase 4b (`planes/migracion-staging/resultados/informe-staging-limpio-fase-4.md`).

**DEC-044 — Staging sin buckets de Lightsail: ni respaldo externo ni videos** (2026-12-02). El usuario retira los dos buckets de Lightsail Object Storage de staging.
- **Respaldo externo (`s3-externo`, privado, `us-east-2`):** en staging no tiene sentido. Staging es un ambiente de pruebas y se recrea en el despliegue final (M25). Los respaldos siguen a diario en el destino local (`/opt/wms/backups`). Las copias manuales de `DEC-043` («antes del reinicio» y «listo para operarios v2») no las borra la retención; deberían seguir allí, aunque no se ha comprobado en el servidor.
- **Videos del centro de ayuda (`wms-ayuda-videos`):** están desactualizados con la fase 2 y hay que regrabarlos. Se conserva la copia local en `video-tutoriales-trabajo/salida/publicacion/` (`catalogo.json` y los MP4), y `tools/video-tutoriales` los regenera.
- **Antes de borrar cada bucket**, con la aprobación del usuario sobre staging:
  - **respaldo:** desactivar o borrar el destino `s3-externo` en Administración › Destinos de respaldo. Si no, el respaldo de las 02:00 queda en fallo parcial y envía cada noche el correo «[WMS] Falló el respaldo…». Después, quitar `BACKUP_S3_ACCESS_KEY_ID` y `BACKUP_S3_SECRET_ACCESS_KEY` de `.env.staging` y borrar la clave de acceso en Lightsail;
  - **videos:** vaciar `NUXT_PUBLIC_AYUDA_BASE_URL` en el `.env` de staging y recrear el frontend, para que `/ayuda` diga que aún no hay videos publicados en lugar de fallar al cargar el catálogo.
- **El borrado lo hace el usuario en la consola de Lightsail.** El agente no tiene acceso a AWS.
- **Producción sí necesita respaldo externo (BR-08-001)**, con su propio bucket. Los videos se publican de nuevo cuando se regraben con la fase 2.
- **Afecta al despliegue final (M25):** el paso 1 de §7.3 del plan maestro respalda solo en el destino local.

Fuente: el usuario, 2026-12-02 («hoy no tiene sentido tener respaldo en staging y los videos estan desactualizados»).

## 6. Respuestas a la auditoría de paridad (2026-10-23)

Respuestas del usuario a las diferencias con el legacy que no tenían decisión, en `analisis/auditoria-paridad-integral-2026-10-23/06-brechas-priorizadas.md` §3.1. Lo marcado **«Se construye»** necesita un plan cerrado antes del código (`DEC-001`). Lo demás confirma el comportamiento actual de V2.

**DEC-050 — Báscula** (2026-10-23).
- **La orden de cargue va antes de la salida** (BR-02-001). Báscula no pesa la salida sin una orden de cargue existente. No se vuelve al flujo legacy de «pesar primero y completar después». *Reemplazada por `DEC-080` (AF-30).*
- **«Solo báscula» sin cliente obligatorio** (BR-02-002). **Se construye.** Como en el legacy, se puede pesar sin cliente registrado; el cobro va al conductor o al consumidor final.
- **Qué corrige Báscula después de guardar** (BR-02-010). Solo pesos (con motivo), fecha del pesaje, observación del tiquete y datos del conductor y del vehículo. Comercio Exterior corrige documento, mercancía y cantidades mientras el depósito está en Borrador. Lo demás se anula y se repite. Se mantienen DEF-F3-018 y la D-2 de `DEC-019`. *Reemplazada por `DEC-080` (AF-26).*
- **Camión con varios documentos: el operario elige** (BR-02-013). **Se construye.** Por defecto, un solo pesaje (Bruto y Tara) para todos los depósitos del camión, como en el legacy. Si descarga en puntos distintos, un pesaje intermedio por depósito, como hoy. *Lo resuelve el plan:* cómo se reparte el neto entre los depósitos cuando hay un solo pesaje. *Reemplazada por `DEC-080` (AF-44).*

**DEC-051 — Depósitos** (2026-10-23).
- **Límite de la corrección de la fecha de ingreso** (BR-04-002; precisa `DEC-012`). Se corrige solo dentro de la estadía del primer camión: no antes de su ingreso en Vigilancia ni después de su salida. Para ir más atrás se corrige primero el ingreso de Vigilancia (WMS-5). Es lo que hace hoy el código; no hay cambio.
- **Camión tardío a un depósito agotado** (BR-04-001). Un depósito cerrado por agotamiento no recibe más camiones: el camión nuevo con el mismo documento abre otro depósito. `DEC-013` aplica a depósitos en Borrador o Confirmado.
- **Una etiqueta por depósito** (BR-04-012). No se construye la etiqueta por vehículo del legacy (`adhesivovehiculo.php`). *Reabierto por `DEC-057` (2026-10-26): se construye la tarjeta por vehículo, además de la del depósito.*

**DEC-052 — Salidas** (2026-10-23).
- **Bloqueo manual de salidas por cliente** (BR-05-004). **Se construye.** Una marca «sin salidas» en el tercero, con motivo y auditoría, que impide crear órdenes de cargue y emitir guías, aparte del bloqueo por mora. Es el `cliente.sinsalidas` del legacy. *Lo resuelve el plan:* qué roles la ponen y la quitan (`DEC-005`, `DEC-031`).
- **Guía antes del cargue, con aviso** (BR-05-006). **Se construye.** La guía se sigue pudiendo emitir antes del cargue. Si lo cargado difiere de lo que dice la guía, se avisa a Comercio Exterior para que la anule y la emita de nuevo. *Precisada por `DEC-056`:* en importación la guía es obligatoria antes del cargue.

**DEC-053 — Facturación** (2026-10-23).
- **«Depósitos pendientes» incluye los cerrados con trabajo pendiente** (BR-06-003). **Se construye.** Como en el legacy, un depósito sigue en la lista mientras tenga una factura de almacenamiento en Borrador sin N.º SIIGO o una anulada sin refacturar, aunque ya no tenga un período abierto. *Precisada por `DEC-080` (AF-109).*
- **La renovación cobra el saldo al inicio del período** (BR-06-005). **Se construye.** El período renovado cobra la cantidad facturable al día de su inicio (fin + 1), aunque el job corra después, con el mismo criterio de `DEC-028`. Afecta a las fórmulas por cantidad; `PERCENTAGE_OF_VALUE` no cambia.

**DEC-054 — Reportes y agencias** (2026-10-23).
- **Diario de ingresos con el formato legacy** (BR-07-002). **Se construye.** Agrupado por depósito, con agencia e importador. Lleva una fila por camión con el manifiesto DIAN y el peso de manifiesto, el total de vehículos y las firmas («Jefe de Bodega», «Recibí conforme DIAN», «Firma Funcionario»), en pantalla, PDF y Excel.
- **Las agencias no consultan por su cuenta** (BR-08-008). No hay acceso externo para las agencias de aduanas: Comercio Exterior genera el reporte de ingresos por agencia y se lo envía.

**DEC-055 — Ajustes tras la ejecución del plan de brechas P1** (2026-10-24). Respuestas del usuario a las observaciones del orquestador (`planes/registro-ejecucion-brechas-p1-2026-10-24.md`, «Decisiones para el usuario»). Lo marcado **«Se construye»** necesita plan cerrado (`DEC-001`).
- **Tiquete cobrado a consumidor final.** El tiquete nombra a quien se facturó, aunque el depósito tenga cliente: con un cobro a consumidor final dice «Consumidor Final». Se acepta lo que hace hoy `TicketRecipient` (fase 4, D12), que reemplaza el criterio de CHG-84 para este caso.
- **Depósito agotado en la gracia** (precisa `DEC-053`). **Se construye.** Si un depósito se agota por completo en los días de gracia y tenía mercancía al cierre del día de inicio del período nuevo (S), ese período se abre con esa cantidad, se factura y se cierra por agotamiento. Hoy `CloseDepletedProductPeriodsAsync` cierra el período viejo sin renovarlo. Lo que sale el mismo día S sigue sin cobrarse (D19 del plan).
- **Auditoría de los procesos automáticos.** Los jobs (activación de convenios, renovaciones, mora, conciliación, abandono) **no** dejan `audit_logs`. Bastan las fechas en la entidad, los avisos y los logs del servidor.
- **Precios de servicio programados.** **Se construye.** Se acepta registrar un precio con vigencia futura (día en hora de Colombia). El vigente rige hasta esa fecha y el nuevo entra solo (`Service.SetPrice` ya lo soporta desde la fase 6). La lista de precios lo muestra «Programado». Se relaja `SetServicePriceValidator`.

**DEC-056 — Guía antes del cargue de importación y cambio de cliente con factura** (2026-10-25). Respuestas del usuario a las propuestas P1 y P2 del plan `planes/plan-cerrado-correccion-def-f11-030-034-2026-10-25.md` (DEF-F11-030 y DEF-F11-034).
- **Guía antes del cargue de importación** (precisa `DEC-052`). Bodega no ejecuta el cargue de una orden de importación sin guía de salida vigente: responde 409 y no mueve stock. El conductor pide la guía en Comercio Exterior antes del cargue, y el operario de bodega la valida en la pantalla del cargue, que muestra el número vigente o el aviso y no deja ejecutar. La guía ya no puede emitirse después del cargue. Exportación (guía automática) e inspección (sin guía) no cambian.
- **Vigilancia y Báscula no agregan controles.** Hay una sola salida y un operario que atiende entradas y salidas: su operación sigue siendo rápida. *Riesgo aceptado:* un camión que se salta la báscula sale con guía pero sin pesaje ni cobro de báscula, y la orden queda cargada sin despachar. Las guardas de CHG-33 siguen para las órdenes cargadas sin guía de antes del cambio.
- **Cambio de cliente del depósito con factura de almacenamiento.**
  - Con la factura del período en Borrador y no consolidada, la factura y sus períodos pasan al cliente nuevo y se recalculan con su convenio.
  - Con la factura en otro estado, o consolidada, se rechaza: Facturación debe anularla antes.
  - Con la factura anulada sin refacturar, los períodos pasan al cliente nuevo y la refacturación sale a su nombre.
- **Corrección en Borrador.** Corregir valor, moneda, agencia o fecha de ingreso de un depósito devuelto a Borrador recalcula al momento la factura del período abierto (`DEC-022`); la reconfirmación no recalcula.
- **Fuente:** el usuario, al aprobar el plan (2026-10-25): «la operación en vigilancia y bascula debe ser rapida como esta actualmente. El operario de bodega puede validar la guia de salida.»

**DEC-057 — Hallazgos de los operarios en staging** (2026-10-26). Respuestas del usuario a las decisiones de `analisis/hallazgos-operarios-2026-10-26.md`, sobre el informe de hallazgos que Bodegas Asociadas envió tras probar staging (build del 2026-10-08). Lo marcado **«Se construye»** necesita plan cerrado (`DEC-001`).
- **La carta porte la confirma el operario** (H7). **Se construye.** Si el número y tipo de documento ya tienen depósitos abiertos, Báscula los muestra con cliente, importador, transportadora, fecha del documento y placas. El operario elige uno o «Es otro documento: crear depósito nuevo». Nada se asocia solo. Reemplaza la decisión P1 de `planes/paridad-legacy/plan-backend-paridad-legacy.md` (asociación automática por número y tipo). *Por qué:* hoy un camión de otro cliente con el mismo número entra al depósito equivocado, y un depósito sin fecha casa con cualquier fecha.
- **Pesos del legacy en Báscula** (H3). **Se construye.** El formulario de ingreso muestra siempre P. indicador, T. vehículo, P. manifiesto y P. mercancía, y calcula la tara al digitar el manifiesto: mercancía = manifiesto y tara = indicador − mercancía. *Por definir en el plan:* con segundo pesaje, el neto real reemplaza a la mercancía deducida (el neto por diferencia de pesajes no se pierde). *Precisada por `DEC-080` (AF-09, AF-41).*
- **Tiquete de báscula en $0 solo por convenio** (H5b). **Se construye.** Si el convenio del cliente fija la báscula en $0, el cobro sale en cero, sin número fiscal (`DEC-024`) y marcado «sin cobro por convenio». El operario no puede digitar 0 a mano.
- **Fecha y tipo del documento en la tarjeta, y mercancía sin duplicar** (H13, H14). **Se construye.**
  - La tarjeta imprime «{tipo de documento}: {número} ({fecha del documento})», con «N/A» si no hay fecha, en lugar de la fecha de ingreso y del rótulo fijo «Carta Porte».
  - La descripción del producto no se imprime si es igual al nombre (sin importar mayúsculas, espacios ni tildes) o si el nombre ya la contiene: tarjeta, PDF del depósito y guía de salida.
- **Manifiesto obligatorio en Báscula** (H2). **Se construye.** El número y el peso del manifiesto del camión son obligatorios al registrar un ingreso a depósito (importación, exportación e inspección). Solo báscula y Salida no lo piden. Reemplaza la decisión P2 / BAS-01 del plan de paridad (opcional en Báscula, exigido al confirmar). *Reemplazada por `DEC-080` (AF-12).*
- **Manifiesto DIAN al confirmar la importación.** **Se construye.** Pasa a ser requisito de confirmación del depósito de importación, como en el legacy. Los migrados y los ya confirmados no cambian.
- **El cobro de un tiquete guardado no se edita en Báscula** (H5c). Se mantiene `DEC-050` (anular y repetir; Facturación ajusta en Borrador). **Se construye:** se monta para Facturación el diálogo de cambio de destinatario de la factura (BR-06-007).
- **Sin «Transportadora» en la tarjeta** (H10). **Se construye.** Se quita de las tarjetas de importación, exportación e inspección, como en el legacy. Reemplaza lo pedido en WMS-11; el caso F5-ETI-001 se ajusta.
- **Tarjeta por vehículo** (H12; reabre la etiqueta única de `DEC-051`). **Se construye.** Además de la tarjeta del depósito, una por cada camión: mismo encabezado, la placa y solo la mercancía y cantidades que ingresó ese camión, como `adhesivovehiculo.php`.
- **Columnas de la tarjeta como el legacy** (H15; precisa `DEC-015` para la tarjeta). **Se construye.** Ampara · Saldo · Mercancía, con el embalaje dentro del texto («CEBOLLA FRESCA (SACOS)») y sin unidad. El PDF del depósito y la guía siguen con unidad y embalaje separados. *Riesgo aceptado:* con unidades mixtas en un depósito, la tarjeta no dice la unidad del Ampara. *Reemplazada por `DEC-080` (AF-22).*
- **Orden:** un plan cerrado con todo lo anterior se ejecuta **antes** de la fase 13 del plan de brechas P1, y la fase 13 despliega todo junto. Mientras tanto se manda a los operarios una nota de capacitación con lo que ya existe (H1, H4, H5a y H6).
- **Sin cambios** (ya existen o son de datos): el tipo de vehículo ya es obligatorio en Báscula (H1); la fecha de ingreso se corrige en Vigilancia y luego en el depósito (H4); el tiquete con error se anula o se descarta (H5a); el cliente que no aparece se habilita con el rol Cliente en «Terceros» (H6). *H1, reemplazado por `DEC-080` (AF-21).*
- **Fuente:** el usuario, en la sesión del 2026-10-26, opción por opción.
- **Construido** (2026-10-26) con `planes/plan-cerrado-dec-057-hallazgos-operarios-2026-10-26.md`: BE `c2239cd`, `543fe7f` y `a8d06dd` (migración `AddLabelPrintEntry`); FE `0948d62` y `18f79f1`; verificado en local sobre `wms_qa_preprod`. Sin desplegar: va con la fase 13 del plan P1.


**DEC-058 — Ajustes visuales antes de la fase 13** (2026-10-26). Pedido del usuario al revisar DEC-057, con sus respuestas a las preguntas del plan `planes/plan-cerrado-correccion-dec-057-2026-10-26.md` (§1.2–§1.4). **Se construye** con ese plan.
- **Páginas uniformes.** Todas las páginas del menú usan el mismo esqueleto:
  - un encabezado común: tarjeta con título `h1`, subtítulo y acciones a la derecha, con el «Nuevo …» primario;
  - los filtros en su propia tarjeta, con etiquetas y búsqueda con espera;
  - la tabla con el mismo estilo y paginador.
  Se crea un componente de encabezado compartido y una prueba que lo exige. `billing/configurations` es la referencia, corregida en sus puntos débiles. Quedan fuera los formularios de creación, los detalles y el centro de ayuda. *Reemplazada por `DEC-080` (AF-129).*
- **Báscula: cola a todo el ancho y proceso en un panel propio tipo modal.**
  - La cola es una tabla con placa, estado, motivo, cliente, conductor, modalidad, manifiesto, primer peso y espera.
  - Al elegir un camión, el proceso se abre en un panel grande sobre la cola, con fondo oscurecido.
  - El panel **no es un diálogo de PrimeVue**: no se desmonta, así que lo digitado no se pierde, y Enter y F2 siguen funcionando.
  - Escape no lo cierra; se cierra con «Volver a la cola», que conserva el borrador.
  - Los pasos siguen en línea dentro del panel (DF5 del plan de paridad del frontend no cambia).
  - Reemplaza «pantalla única con cola» de `DEC-010` (1). *Reemplazada por `DEC-080` (AF-05).*
- **Tablero de depósitos de CE.**
  - Cada estado es una columna con scroll propio y carga infinita, sin paginación.
  - Cada columna tiene su buscador: documento comercial, número de depósito, tercero y producto.
  - Arriba quedan solo el tipo de depósito y las fechas; se quitan el buscador general de número y el selector de estado. *Reemplazada por `DEC-080` (AF-72).*
- **Fuente:** el usuario, en la sesión del 2026-10-26.
- **Construido** (2026-10-26) con `planes/plan-cerrado-correccion-dec-057-2026-10-26.md`: BE `911399c` (búsqueda del tablero); FE `3d4056b` (páginas uniformes), `1fbcc8a` (báscula) y `e1e871a` (tablero); el mismo plan corrigió la revisión de `DEC-057` (BE `7189676`, FE `543502d`). Sin migración; verificado en local sobre `wms_qa_preprod`. *Precisiones del usuario al construir:* la columna «manifiesto» de la cola se rotula «Documento», porque el dato es el número del documento del servicio y no el manifiesto del camión; «Guardar» va en el encabezado del panel, sin pie pegajoso. Sin desplegar: va con la fase 13 del plan P1.
- **Validación corregida** (2026-10-26) con `planes/plan-cerrado-correccion-validacion-dec-058-2026-10-26.md` (R1–R10): FE `345cc44` (báscula: encabezado durante la carga, teclas de la cola, foco del panel, historial, «Atrás» con ventanas y modo oscuro) y FE `a0db12b` (título de Terceros con el filtro de Roles, los botones de navegación vuelven a ser enlaces y el error del informe de báscula). Sin migración; verificado en local.

## 7. Documentos impresos

**DEC-060 — Código QR de verificación en la guía de salida** (2026-10-23, pedido del cliente).
- **Objetivo:** evitar guías adulteradas.
- **Qué imprime la guía:** un **código QR** con un enlace de verificación firmado, o el código de barras de siempre, según el parámetro `GUIDE_CODE_TYPE` (`QR` o `BARCODE`), que edita el Admin. El código de barras se conserva en el código.
- **Valor inicial:** `QR`.
- **Verificación:** al escanear el QR se abre una página pública, sin iniciar sesión. Muestra los datos mínimos de la guía para cotejarlos con el papel: número, fechas, estado vigente o anulada, depósito, destino, productos y cantidades, y la placa parcialmente oculta. Nunca muestra datos de personas (`DEC-007`).
- **Fuente:** el usuario, en el plan `planes/plan-cerrado-brechas-paridad-p1-2026-10-23.md` (fase 11, D35–D42).
- **Formatos de los documentos impresos** (ampliación del 2026-11-27, plan `planes/sprint-11/plan-cerrado-f2-formatos-pdf-v2-2026-11-26.md`, D1, D2, D6, D7, D21, D22 y D28). Cuatro documentos tienen un formato v2, más limpio, y conservan el legacy: los v2 son **aditivos** y el legacy no se elimina. Tres parámetros de sistema, con el patrón de `GUIDE_CODE_TYPE`, eligen cuál sale:
  - **`LABEL_FORMAT`:** la etiqueta del depósito y la tarjeta por vehículo, de importación, exportación e inspección (D22).
  - **`DEPOSIT_PDF_FORMAT`:** el PDF del depósito de importación, exportación (D22) e inspección (D28).
  - **`DISPATCH_GUIDE_FORMAT`:** la guía de salida, completa y por depósito, también la anulada. El QR o el código de barras sigue saliendo de `GUIDE_CODE_TYPE`.
  - **Valores:** `LEGACY` (el formato de siempre) o `V2`, sin distinguir mayúsculas. Otro valor se rechaza con 400 «El parámetro {código} solo admite LEGACY o V2.». Un valor vacío o desconocido, o el parámetro inactivo, equivalen a `LEGACY`.
  - **Valor inicial:** `LEGACY` en los tres (D21). Se pasan a `V2` cuando el usuario apruebe los formatos en local.
  - **Cómo se cambia:** el Admin lo edita en Configuración › Parámetros. Rige en la próxima descarga, sin desplegar ni reiniciar.
  - **Diseño v2 = el formato del cliente** (2026-11-28, plan `planes/sprint-11/plan-cerrado-f2-formatos-pdf-cliente-2026-11-27.md`, D1 y D12). Los diseños que entregó el cliente (`planes/sprint-11/qa-manual/formatos-pdf/`) reemplazan el primer v2, que nunca se activó; no hay `V3`. Los parámetros, sus valores, los registros de datos y los legacy no cambian. Lo comparten los tres documentos: la fuente Barlow, el logotipo único del cliente, el número en rojo y la paleta pizarra de los diseños.
    - **Etiqueta en carta** (D13): la etiqueta del depósito, la tarjeta por vehículo y las de exportación e inspección; el legacy sigue en A5. Con levantes, una tabla con una fila por levante (aceptación, levante y sus fechas). Al final, «Impresión # N»: las impresiones registradas de esa etiqueta o tarjeta, contando la actual; una descarga no suma (D16).
    - **PDF del depósito:** el Peso kg de cada camión es el P. mercancía de su entrada y aparece bajo cada producto que trae; el total la cuenta una vez, como el legacy (D18). Sin Cuadrilla, que el ingreso no guarda (D19).
    - **Guía en dos hojas** de un solo PDF, como hoy (D20): la segunda copia lleva el recuadro «PLACA» con la placa y su país. Vale también para la guía por depósito y la anulada, que conserva la marca de agua «ANULADA».
    - **Code 128** en el código de barras de los tres v2 (la etiqueta, el PDF del depósito y la guía con `BARCODE`), como los diseños; el legacy conserva su Code 39 (usuario, 2026-11-28).
    - **Barlow** (SIL OFL) es la fuente de estos documentos, también en la banda naranja del pie (D3, D17). Inter y JetBrains Mono se retiraron con el primer v2, junto con sus logotipos; Inter volvió el 2026-11-28 solo para el tiquete de báscula (abajo).
    - **Lo que el v2 ya no imprime y el legacy conserva:** en la guía, la fecha de ingreso de cada depósito y la identificación de la empresa de transporte, que el diseño no trae (D11).
    - Exportación e inspección llevan su banda azul «MERCANCÍA PARA EXPORTACIÓN» o naranja «INSPECCIÓN ADUANERA», con tildes en el v2 (D15); el legacy conserva sus textos.
  - **El encabezado y el pie del cliente valen para todos los PDF** (2026-11-28, plan `planes/sprint-11/plan-cerrado-f2-pdf-encabezado-pie-2026-11-28.md`, D1 y D13 a D17), salvo el tiquete de báscula, que tiene su propio dibujo (abajo). Además de los tres v2, los llevan la factura, la novedad de bodega, el informe de movimientos por depósito, la facturación diaria de báscula, los diarios de ingresos y salidas y el inventario nacionalizado.
    - **Encabezado:** el logotipo del cliente a la izquierda, el bloque de cada documento a la derecha y la raya `#CBD5E1`, en cada hoja. El número propio del documento va en rojo (el de la factura, o «PENDIENTE»; el del depósito en la novedad y en movimientos); los reportes sin número propio llevan su título en `#0F172A`, sin rótulo. Ninguno lleva código de barras. Sale el bloque de datos de la empresa: el nombre y el NIT están en el logotipo.
    - **Pie:** la línea gris con el texto de cada documento y «Página X de Y», y la banda naranja de borde a borde con la dirección y el correo de la empresa, en cada hoja.
    - **Barlow solo en el encabezado y el pie** de esos siete; el cuerpo conserva su fuente y su contenido. Son un cambio directo, sin parámetro: no tienen un formato legacy elegible.
    - **Dónde está:** las piezas comunes en `Wms.Application/Common/Pdf/` (`ClientDocumentHeader`, `ClientHeaderBlock`, `ClientDocumentFooter`, `ClientPdfStyle`, `ClientPdfFonts` y `ClientPdfAssets`); en `ForeignTrade/.../Pdf/V2/` quedan solo los bloques con Code 128 y el color de estado.
  - **El tiquete de báscula sigue el modelo del cliente** (2026-11-28, plan `planes/sprint-11/plan-cerrado-f2-tiquete-bascula-2026-11-28.md`, D1 y D12 a D15; modelo en `planes/sprint-11/qa-manual/modelo-ticket/`). Rollo continuo de 80 mm, en blanco y negro, sin logotipo: encabezado de texto con los datos de la empresa, recuadros de la orden, la placa y el peso de la mercancía, bloques con título y raya, el recibo con «VALOR TOTAL» y la leyenda bajo una raya punteada. Cambio directo, sin parámetro: reemplaza al de antes. Sus datos, sus secciones elegibles (Entrada, Tara, Repesaje), el recibo opcional y sus reglas no cambian (D2).
    - **Fuente Inter** (SIL OFL), recuperada del historial (BE `bf61eac`) y embebida **solo para el tiquete**, en 400, 600 y 700. El 800 del modelo se dibuja en 700 y el 500 en 400, sin descargar fuentes (usuario, 2026-11-28). Sin cifras tabulares (`tnum`) ni alternativas contextuales (`calt`), que rompían el texto del PDF.
    - **Montos sin decimales** («$ 25.000», COP en `DEC-082`) y cantidades del recibo sin ceros de relleno («1»).
    - **Variantes sin modelo (D14):** el repesaje, otro bloque igual a «ENTRADA»; «Tara (real)» o «Tara (calculada)», una fila; en la salida, los rótulos de antes dentro del bloque; las unidades de carga, una línea bajo la placa; el neto compartido y «según manifiesto», líneas pequeñas bajo el peso; cada producto, una fila.
    - **Dónde está:** `Wms.Application/Weighbridge/Common/Services/WeighbridgeTicketDocument.cs` (datos y dibujo); Inter, en `ClientPdfFonts` (`ClientPdfFonts.Inter`).
  - *Primer diseño v2 (2026-11-27, reemplazado):* encabezado y pie comunes con los logotipos del frontend, Inter y JetBrains Mono, la etiqueta en A5 y los mismos datos del legacy (D4 de su plan).
  - **Fuente:** el usuario, al aprobar el plan de formatos v2 el 2026-11-26 y en las dudas del cierre de su fase 1 (D27 y D28, 2026-11-27); el formato del cliente, al aprobar su plan el 2026-11-27 (D12 a D20) y en el cierre de su fase 2 (Code 128, 2026-11-28); el encabezado y el pie en los demás PDF, al aprobar su plan el 2026-11-28 (D13 a D17); el tiquete de báscula, al aprobar su plan el 2026-11-28 (D12 a D15) y en el cierre de su fase 1 (pesos 800 y 500 de Inter).

**DEC-061 — QR de la etiqueta v2 y ficha del depósito** (2026-12-02, pedido del usuario).
- **Qué lleva el QR:** las etiquetas v2 (importación, exportación, inspección y tarjeta por vehículo) llevan un QR con `{Frontend:BaseUrl}/deposito/{número}`; la tarjeta suma `?camion={entrada}`. Sin firma ni token, y nada se guarda en la base: el QR también sirve para los depósitos que ya existen. El legacy no lleva QR.
- **Qué abre:** la ficha del depósito, de solo consulta y **con sesión** (a diferencia de la guía de `DEC-060`), para **cualquier usuario con sesión** (QA del usuario del 2026-12-02, «Ficha para todos»; antes, los roles de `InventoryReportAccess`). Novedades, solo para los de `NoveltyReadAccess` (Admin, Bodega y CE). Sin sesión, pide el login y vuelve a la ficha. La tarjeta abre la ficha filtrada por su camión.
- **El lector «Escanear etiqueta»**, en la barra superior para cualquier usuario con sesión y en Bodega › Inventario (fuera del menú, por la QA del usuario), lee el QR y el Code 128, sin importar el dominio, así que las etiquetas impresas siguen sirviendo si el dominio cambia. Su `.wasm` se sirve desde la app y no entra al precache de la PWA.
- **Antes de imprimir etiquetas v2 con QR en producción** hay que fijar el dominio definitivo del frontend (`estado.md` §4).
- Las acciones desde la ficha quedan para planes futuros (§7 del plan).
- **Fuente:** el usuario, en el plan `planes/sprint-11/plan-cerrado-f2-qr-etiquetas-ficha-deposito-2026-12-02.md` (D1 a D17).

## 8. Notificaciones

**DEC-070 — Los avisos por correo van a los usuarios activos del rol** (2026-11-05; construida el 2026-11-21). Decisiones N1 a N4 de `planes/sprint-11/plan-cerrado-correos-notificacion-por-rol-2026-11-05.md`.
- **Destinatarios (N1):** el correo de un aviso va a los correos de los usuarios activos del rol destino (`Admin`, `Billing`…), los mismos que reciben la notificación en la aplicación, sin repetir y sin distinguir mayúsculas. Cambiar el correo de un usuario en la aplicación cambia a dónde le llegan los avisos.
- **Respaldo (N2):** `Notifications:AdminEmails` (`NOTIFICATIONS_ADMIN_EMAILS` en staging) solo se usa cuando el rol tiene usuarios activos pero ninguno con correo. Con usuarios con correo, la lista no recibe copia. Admite coma o punto y coma.
- **Sin usuarios activos (N3):** si el rol no tiene usuarios activos, no se envía correo; el respaldo no lo reemplaza.
- **Respaldo fallido (N4):** el correo de fallo del respaldo no cambia: va a los Admin activos y a `Notifications:AdminEmails`, sin repetir, aunque la base esté caída o `Notifications:Enabled` esté apagado.
- *Por qué:* en staging, el aviso de un pesaje modificado llegaba a la lista de configuración y no al correo del administrador configurado en la aplicación.
- **Fuente:** el usuario, al aprobar el plan el 2026-11-05 (con N2 como está: la lista queda de respaldo).
- **Precisada por F09** (2026-11-28; `planes/sprint-11/f09-notificaciones/plan-cerrado-f2-f09-notificaciones-2026-11-28.md`, D3, D4 y D13): el rol destino de cada aviso sale de su tipo de notificación, que el Admin configura en Administración › Notificaciones (AF-133); un tipo tiene al menos un rol, y un usuario que tiene varios roles del tipo recibe un solo aviso y un solo correo.

## 9. Levantamiento de noviembre de 2026

**DEC-080 — Análisis funcional de la fase 2** (2026-11-19). Respuestas del usuario en `levantamiento-2026-11/fase_2-analisis-funcional-2026-11-19.md` (AF-01 a AF-137), con wireframes en `levantamiento-2026-11/fase_2-mockups/`. Todo lo acordado **se construye** y necesita plan cerrado (`DEC-001`).
- **Reemplaza:**
  - `DEC-013` en el cierre explícito del ingreso de camiones (AF-95) y `DEC-015`, con la precisión H15 de `DEC-057` (AF-22);
  - `DEC-016` en WMS-17 (AF-30), `DEC-017` (AF-18), `DEC-018` (AF-105), `DEC-019` en el repesaje de salida (AF-14), `DEC-023` (AF-85) y `DEC-024` en «queda fijo al aprobar» (AF-104);
  - `DEC-029` §7.4 (AF-76) y el rótulo de §7.2 (AF-81);
  - `DEC-050` BR-02-001, BR-02-010 y BR-02-013 (AF-30, AF-26 y AF-44);
  - `DEC-057` H2 (AF-12), la nota sobre el tipo de vehículo (H1, AF-21) y D5 de su plan (AF-44);
  - `DEC-058` en el panel de báscula (AF-05), el tablero de depósitos (AF-72) y las páginas uniformes (AF-129).
- **Precisa:** `DEC-010` (2) (AF-77), `DEC-053` BR-06-003 (AF-109) y `DEC-057` H3 (AF-09, AF-41).
- **También cambia:** P16 del plan de paridad, CHG-36 del plan de corrección, lo construido para `DEC-014` en BAS-07 y la regla de WMS-29 de `contexto-negocio-wms-para-ia.md` §5.11 (sección 5 del análisis).
- **Nota (2026-11-26, estado aduanero del depósito):** el depósito tiene dos estados aduaneros: «Nacionalizado» en cuanto tiene un levante, aunque no cubra todo lo ingresado, y «Sin nacionalizar» sin levantes. El producto conserva tres («Sin nacionalizar», «Parcial» y «Nacionalizado»), según lo levantado frente a su cantidad. Coincide con las etiquetas impresas, que ya usaban «hay levantes». El contador `partial` de los depósitos (C-F05-33) queda en 0 y se conserva en el contrato. *Fuente:* el usuario, en la QA manual de la integración de F05 («Solo el depósito»; `planes/sprint-11/f05-comercio-exterior/plan-cerrado-f2-f05-ajustes-qa-2026-11-26.md` D4 y D13).
- **Nota (2026-11-27, categoría del motivo):** la categoría del motivo de AF-08 y M22 la reemplaza `DEC-083`.
- **Fuente:** el usuario, sección por sección (AF-55, AF-71, AF-103, AF-126 y AF-137).

**DEC-081 — Implementación de la fase 2** (2026-11-20). Respuestas del usuario a la ronda del plan maestro (`planes/sprint-11/plan-maestro-implementacion-fase-2-2026-11-20.md`, M6 a M24).
- **Ramas** (reemplaza a `DEC-003` en lo de las ramas y los commits). En cada repo de código, `fase-2` sale de `develop`; cada feature trabaja en `f2/fNN-<tema>` y vuelve a `fase-2` al cerrar su integración. `develop` refleja staging y recibe las correcciones urgentes. El agente crea las ramas, hace commit y push, y fusiona; `fase-2` pasa a `develop` solo después de la QA del usuario sobre `fase-2`. Desplegar en staging sigue pidiendo el «sí» del usuario (`DEC-006`).
- **Un agente por repo a la vez.** El back y el front de una feature van en paralelo; la integración ocupa los dos.
- **Despliegue por grupos:** G1 (F01 a F06) en un solo despliegue, con staging recreado y cargado otra vez desde el legacy con la herramienta adaptada (segunda excepción a `DEC-006`, como `DEC-043`); después, una feature por despliegue. *Reemplazado el 2026-11-23 por el despliegue único al final (abajo).*
- **Cantidad facturable por guía** (precisa `DEC-028`, `DEC-053` BR-06-005 y `DEC-055`): cuenta las salidas que bajaron el stock al emitir la guía, o al confirmar una salida de inspección, y resta las anulaciones de guía.
- **Fórmula «descargada o sobre vehículo»** (precisa `DEC-029` §7.1 para esa fórmula): el % va sobre el precio de cada camión descargado (AF-120), no sobre el valor CPI.
- **Despliegue único al final** (2026-11-23; reemplaza el despliegue por grupos). Staging recibe un solo despliegue, con staging recreado y cargado desde el legacy, cuando F01 a F09 están integradas y el usuario terminó sus pruebas en local. Los operarios prueban solo con el flujo completo funcionando. *Fuente:* el usuario, el 2026-11-23: «el despliegue a staging queda al final de toda la implementación, cuando este listo todo, las pruebas las hago en local. Los operarios solo prueban cuando todo el flujo este funcional».
- **La salida en Borrador reserva stock** (precisa AF-30): lo disponible para otra salida ya descuenta lo que reservan las salidas en Borrador; confirmar emite la guía y descuenta el stock (AF-36).
- **Fuente:** el usuario, en la sesión del 2026-11-20.

**DEC-082 — Formato numérico es-CO** (2026-11-26, QA manual de F05). Todo número que el sistema muestra, imprime o escribe sale en es-CO: coma decimal y punto de miles (`1.234,56`), con una sola utilidad por repo (`app/shared/utils/format.ts` en el frontend, `WmsCulture` en el backend). COP sin decimales; otras monedas con 2; pesos, cantidades, porcentajes y TRM con hasta 2, sin ceros de relleno. Los campos numéricos aceptan la coma y también el punto como separador decimal. Confirma CHG-88 (`DEF-F10-006`) y responde el hallazgo 7b de `planes/sprint-11/qa-manual/hallazgos-int-F05.md`, que pedía `1,234.56`. El legacy no tenía regla: no se copian sus formatos (plan `planes/sprint-11/plan-cerrado-f2-separadores-numericos-2026-11-26.md`, D2). Fuente: el usuario, 2026-11-26.
- **Precisiones de la ejecución** (2026-11-27; BE `08a1f72`, FE `3b7656a`):
  - **Los `0.####` del backend** (mensajes de error y de auditoría, PDF de novedades) conservan sus hasta 4 decimales y no llevan punto de miles: solo ganan la cultura (`1234,5`, no `1.234,5`). El backend no cambia la cantidad de decimales de los textos que ya arma (D5 del plan).
  - **Pegar en un campo sin decimales:** un número con decimal (`640.5`) no pega nada, porque el campo rechaza la coma decimal. Antes daba 6.405. El usuario vio el cambio al cerrar la fase 2 y siguió sin objetarlo. `1.234` se sigue pegando como 1.234 (miles).
  - **Los Excel siguen como números** (D3 del plan): las celdas conservan su valor y los formatos `#,##0` y `#,##0.00`; Excel los muestra según la configuración regional del equipo.
- **Dónde está la regla:** `contexto/convenciones-tecnicas.md` §3, «Formato numérico es-CO».

**DEC-083 — Tipo de operación en Báscula** (2026-11-27). Pedido del usuario: el operario de Báscula elige el tipo de operación (Entrada, Salida o Solo pesaje) al atender un camión «Sin iniciar»; se elimina la categoría del motivo de ingreso. El motivo sigue obligatorio en Vigilancia y conserva «Requiere pesaje», que decide si el camión va a Báscula. El tipo se guarda con el registro y solo se cambia antes de guardarlo; después, se anula el registro y se atiende de nuevo. Reemplaza la parte de la categoría de AF-08 y M22. Plan: `planes/sprint-11/f03-bascula/plan-cerrado-f2-f03-tipo-operacion-2026-11-27.md`.

**DEC-084 — Cliente responsable y tarifa por tipo de mercancía** (2026-11-29). El cliente del depósito es el responsable, no el importador; el importador es un intermediario que puede trabajar con varios clientes y solo decide el «Facturar a» (AF-123); en una exportación ese papel lo cumple el exportador. La tarifa del acuerdo y la base son por tipo de mercancía (catálogo en Configuración), no por producto; el tipo va en el depósito, uno por depósito, y lo asigna CE (Facturación también, desde «Depósitos»). El depósito es perecedero, para el cobro, si su tipo lo es. Precisa AF-112 y AF-125. Plan: `planes/sprint-11/f07-tarifas-acuerdos/plan-cerrado-f2-f07-ajustes-carga-inicial-2026-11-29.md`. *Enmendada por `DEC-109` (2026-12-10): sale el «Facturar a» general del cliente; el destinatario del almacenamiento es el «Facturar a» del importador o exportador y, si no lo tiene, el cliente.*

**DEC-085 — «Clientes y acuerdos», retenciones por cliente y montacargas en el servicio** (2026-11-29; integrado el 2026-11-30). Rediseño de F07 pedido por el usuario y revisado por él en siete vueltas sobre la maquetación.
- **Una lista única, «Clientes y acuerdos»** (`/rates/agreements`), reemplaza «Acuerdos» y «Configuración de facturación». Sale todo cliente con configuración de facturación o con al menos una tarifa de acuerdo; uno sin configuración muestra los valores por omisión. Columnas de la configuración, filtros por columna y sin pestañas; la fila expandida lista solo las tarifas propias del cliente, agrupadas por servicio, con «Incluir terminadas», «Reajuste anual» y «Agregar tarifa». La configuración se ve en un drawer (⚙): «Ciclo y pago» (se edita en un modal), una sola tabla de «Importadores y exportadores» con su «Facturar a» (quitar uno quita también su excepción) y «Retenciones». El alta es por pasos («Agregar cliente»). *Enmendado por `DEC-109` (2026-12-10): sin «Facturar a» general ni «Preferencia de factura»; «Agregar cliente» en tres pasos; los importadores, en tabla editable; reajuste anual también a varios clientes.* El menú «Tarifas y acuerdos» queda con «Clientes y acuerdos» y «Tarifas de servicios». Se retiraron `/billing/configurations`, `/billing/configurations/[customerId]`, `/rates/agreements/[customerId]` y `/admin/forklift-rates`, y los endpoints `GET billing/configurations` (C-F07-01) y `GET rates/agreements` (C-F07-14), que reemplaza `GET rates/customers`.
- **Retenciones una sola vez, en el cliente, y se aplican a quien pague la factura** (cliente u otro tercero). Reemplaza D52 del plan de F07 («retenciones del tercero que paga»): el «Facturar a» ya no trae retenciones (`BillToRefDto`), `PUT billing/withholdings/{id}` exige el rol Cliente y la hoja «Retenciones» de la plantilla va por NIT del cliente. Para F08: «Facturar» precarga las retenciones del cliente del depósito, no las del destinatario.
- **Reajuste anual por cliente, con vista previa** que calcula el backend: solo los valores en pesos, con redondeo opcional a $ 100 o $ 1.000, corregibles a mano; confirmar crea las tarifas programadas.
- **Tarifas de montacargas en el drawer del servicio MONTACARGAS** de «Tarifas de servicios»; su página se retiró.
- **Ajustes de la revisión del usuario (D37 a D47 del plan):** la tarifa del cliente y la tarifa base se agregan y editan en un modal ancho compartido (`TariffForm` en `AppCrudDialog` `large`, `min(75rem, 95vw)`, con el simulador fijo a la derecha; D46), después de probar y descartar una página aparte (D42 a D45); una «Guía de fórmulas» de solo lectura (`FormulaGuideDrawer`, acordeón cerrado, con un texto literal de la hoja de convenios y la tabla «Parámetro · Qué es»; D38 a D41), que se abre desde la barra, las reglas base y la ⓘ de cada tarifa; ayuda de cada parámetro en un ⓘ junto al rótulo (`AppInfoIcon`, slot `labelEnd` de `AppFormField`) en lugar del texto bajo el campo, e interruptores con su tamaño (D47); botones de acción de fila separados en `AppRowActions` (D37); los pasos numerados de «Nueva salida» suben a `AppFormStep` (`components/app`).
- **Fuente:** el usuario, 2026-11-29 (pedido en seis puntos y cuatro respuestas) y 2026-11-30 («Visto bueno, integra»). Plan: `planes/sprint-11/f07-tarifas-acuerdos/plan-cerrado-f2-f07-rediseno-clientes-acuerdos-2026-11-29.md`.

**DEC-086 — Modelos de tarifa, plantilla compacta y «Aplicar tarifa a varios»** (2026-11-30). Cada tarifa distinta se define una vez, con un nombre, como modelo de tarifa (catálogo en «Tarifas y acuerdos › Modelos de tarifa», de cualquier fórmula). Aplicar un modelo copia sus valores a la tarifa del cliente: editar o borrar el modelo no cambia las tarifas ya creadas, y el cobro no cambia. La plantilla de acuerdos define las tarifas en la hoja «Modelos» (11 columnas, las seis fórmulas comunes) y las asigna en «Tarifas» (5 columnas); toda tarifa del Excel es un modelo; «Tarifas base» se parte en «Precios base» y «Tarifas base»; la plantilla anterior se rechaza. «Aplicar tarifa a varios», en «Clientes y acuerdos», lleva una tarifa a muchos clientes con vista previa. En la carga inicial no se cargan las tarifas iguales a la base de su modalidad. Fuente: el usuario, 2026-11-30. Plan: `planes/sprint-11/f07-tarifas-acuerdos/plan-cerrado-f2-f07-modelos-tarifa-2026-11-30.md`.

**DEC-087 — Pendientes de facturación: una pantalla con cuatro colas** (2026-11-30). La pantalla de AF-109 (depósitos pendientes, `DEC-053`, `DEC-080`) se reinterpreta, sin reabrir el análisis, como la primera pestaña de «Pendientes», la pantalla de inicio de Facturación, que reúne lo que falta por hacer en cuatro colas: depósitos por facturar, otros servicios por facturar (borradores a crédito y anuladas sin refacturar de báscula, guía y montacargas con factura), facturas de contado por numerar y depósitos por asignar cliente y tipo. Los motivos de un depósito son un filtro de su columna, no pestañas. Se retiran el tablero de Facturación y la vista de depósitos de F07 (sus pestañas Sin cliente y Sin tipo pasan a la cola «Asignar cliente y tipo»; se conserva su modal). Fuente: el usuario, 2026-11-30. Plan: `planes/sprint-11/f08-operacion-facturas/plan-cerrado-f2-f08-ajustes-maquetacion-2026-11-30.md`. *Las colas pasaron a dos con `DEC-088`.*

**DEC-088 — Facturación: seis estados, detalle en página y listas con panel** (2026-12-01). La factura tiene seis estados: Borrador, Aprobada, Pago parcial, Pagada, Vencida y Anulada; salen Enviada y Pendiente de aprobación. Pendientes, la pantalla de inicio de Facturación, queda con dos colas (depósitos por facturar y otros servicios por facturar, que une los borradores a crédito y las de contado sin N.º SIIGO) y un aviso para los depósitos sin cliente o tipo; Facturas muestra solo facturas facturadas. Las dos son una lista con panel de detalle, con chips de filtro y búsqueda en el detalle, y el detalle de una factura es una página. Son excepciones aprobadas a PI-03 (búsqueda global y chips en lugar de filtros por columna), PI-12 (detalle en página) y PI-13 (panel en lugar de fila expandible), solo en Facturación. Reemplaza `DEC-087` en el número de colas. Fuente: el usuario, 2026-12-01 (`planes/sprint-11/qa-manual/hallazgos-UA-F08.md`). Plan: `planes/sprint-11/f08-operacion-facturas/plan-cerrado-f2-f08-ajustes-ronda-2-2026-12-01.md`.

**DEC-089 — Inicio por rol sin tableros y Trazabilidad como expediente del camión** (2026-12-01). Cada rol entra a su pantalla de trabajo: Administración y Comercio Exterior a Trazabilidad (`/`), Vigilancia a Ingreso (`/operations/entries`), Báscula a su cola (`/operations/weighbridge`), Bodega a Recepciones (`/warehouse/receptions`) y Facturación a Pendientes (`/billing`). No hay tableros por módulo: salen los de Báscula, Bodega y Comercio Exterior (sus rutas redirigen al inicio del módulo), y Facturación y Vigilancia siguen sin él. Trazabilidad es una lista con panel de camiones: cada fila es un ingreso de Vigilancia con su tipo (descargue, cargue o solo pesaje) y su estado ahora, y el panel es el expediente del camión elegido, con su recorrido y, dentro, su depósito o depósitos con sus etapas; la sección de facturas del expediente es solo de Administración. Reemplaza el tablero de Trazabilidad de CHG-81 en lo que choque y conserva su búsqueda por placa desde la barra superior. Fuente: el usuario, 2026-12-01 (pedido de nueve ajustes antes de la QA completa, con los mockups de Trazabilidad y Vigilancia). Plan: `planes/sprint-11/plan-cerrado-f2-ajustes-pre-qa-2026-12-01.md` (D7 a D21).

**DEC-090 — Paleta institucional** (2026-12-02). La aplicación arranca con una paleta pensada para jornadas completas:
- **Barra superior «institucional» y menú `dark`:** los dos en slate-900 (`#0f172a`). El botón de menú y el badge de notificaciones van en ámbar (`#f59e0b`) con texto oscuro, y el buscador por placa es oscuro y translúcido.
- **Primary «institucional»:** la paleta teal de PrimeVue, con los botones en teal-700 (`#0f766e`, 5,47:1 con texto blanco). Teal-600 (`#0d9488`) da 3,74:1 y no llega a AA.
- **Superficies slate en el tema claro:** fondo slate-50, hover slate-200, bordes de campos slate-200, campos deshabilitados y encabezados de tabla slate-100, texto principal slate-900, texto secundario slate-500 y placeholder slate-400. Las tarjetas llevan un borde de 1px.

La barra, el primary y el menú se eligen en el panel de apariencia como los demás temas. Los valores predeterminados se guardan con la clave `wms-layout-config-v2`, así que todos los usuarios arrancan una vez con esta paleta. El placeholder y el borde de los campos no llegan al mínimo WCAG; los fijó el usuario. Fuente: el usuario, 2026-12-02. Plan: `planes/sprint-11/plan-cerrado-f2-paleta-institucional-2026-12-02.md` (D1, D2, D9, D10 y D13).
  - **Adenda del 2026-12-02 (ajustes del tema).**
    - **Modo oscuro:** tiene sus propios temas predeterminados, barra y menú `dark` sobre la superficie `neutral`. El cambio de modo es uno solo, en `toggleDarkMode()` de `useLayout()`, y lo usan el botón de la barra superior, «Mi cuenta» y el panel.
    - **Barra superior, como el diseño del usuario:**
      - un buscador por placa siempre visible (solo Admin y Comercio Exterior, lleva a Trazabilidad);
      - el botón de tema, la ayuda y las notificaciones;
      - el perfil: avatar con iniciales (teal-400 sobre slate-700), nombre y correo. Abre «Mi cuenta», donde siguen los roles;
      - cerrar sesión.
    - **Lo que sale:** el perfil del menú lateral y «Cerrar sesión» de la barra del breadcrumb.
    - **Contadores del menú:** van en `secondary`. El de Facturación deja el ámbar.
    - **Panel de apariencia:** el engranaje queda oculto (`showConfigButton`) y el panel suma «Restablecer tema institucional».

    Fuente: el usuario, 2026-12-02. Plan: `planes/sprint-11/plan-cerrado-f2-ajustes-tema-2026-12-02.md` (D1, D5, D6, D8 a D10, D12 y D15).
  - **Segunda adenda del 2026-12-02 (ajustes del tema, ronda 2).** Reemplaza lo anterior en lo que choque.
    - **Sin buscador en la barra superior:** la búsqueda por placa se hace en Trazabilidad. `/` sigue leyendo `?plate=`.
    - **Sin «Ayuda» en el menú lateral:** el centro de ayuda se abre desde el icono de la barra superior.
    - **Menú `light` en tema claro:** el menú vuelve al blanco de PrimeVue; el oscuro sigue con menú `dark`. La clave de `localStorage` sube a `wms-layout-config-v3` para que todos arranquen una vez con él.
    - **Superficie de Aura en tema claro:** salen los tokens de superficie de `MyPreset` (texto, hover, campos, listas y tablas), el fondo vuelve a slate-100 y las tarjetas pierden el borde. Solo el primary teal-700 sigue en `MyPreset`.
    - **Avatar:** iniciales en ámbar (`#f59e0b`, 4,82:1 sobre slate-700).
    - **Barra superior en tablet y móvil (bajo 992 px):** una sola fila, sin el botón ⋮ ni su desplegable. Bajo 576 px van el logo corto y sin cerrar sesión (sigue en «Mi cuenta»); el panel de notificaciones toma el ancho de la pantalla.

    Fuente: el usuario, 2026-12-02. Plan: `planes/sprint-11/plan-cerrado-f2-ajustes-tema-ronda-2-2026-12-02.md` (D1 a D5 y D10).

**DEC-091 — Vistas móviles: tarjetas bajo 992 px en Vigilancia y Bodega, y app instalable (PWA)** (2026-12-02). Los operarios de Vigilancia y de Bodega trabajan en el celular.
- **Tarjetas:** bajo 992 px, las listas de esos roles se ven en tarjetas, con el identificador (la placa o el producto) de título y las acciones al pie, con texto y a todo el ancho. Así la placa queda junto a la acción, sin desplazarse de lado. En la Salida, la confirmación dice «Confirmar salida de {placa}». Las pantallas son:
  - **Vigilancia:** Salida e Historial;
  - **Bodega:** Recepción, Órdenes de salida y sus historiales, Montacargas, Inventario (Existencias, Movimientos y Ubicaciones) y Novedades.
- **Un solo mecanismo:** `mobileCards` en `AppDataTable`. Cada columna dice su papel en la tarjeta y la tarjeta conserva los filtros, el orden y la paginación de la tabla. En escritorio, la tabla no cambia.
- **App instalable (PWA):**
  - se instala en el inicio del celular y abre a pantalla completa;
  - el service worker guarda solo la aplicación, nunca datos del API;
  - una versión nueva se ofrece con un aviso («Actualizar»), sin recarga automática, para no perder un formulario a medio llenar;
  - «Instalar la app» está en «Mi cuenta».
- **Alternativas descartadas:**
  - columnas fijas de placa y acción: sigue el desplazamiento y no caben dos acciones;
  - tabla mínima con hoja inferior: un componente nuevo y la confirmación fuera de la fila;
  - app móvil aparte: no hay necesidades nativas documentadas y duplicaría la interfaz. Si aparecen, Capacitor puede empaquetar esta misma app.

Fuente: el usuario, 2026-12-02 («Sí, apruebo la opción A y agrega el PWA»). Plan: `planes/sprint-11/plan-cerrado-f2-vistas-moviles-vigilancia-bodega-2026-12-02.md` (D1 a D5, D8 y D12 a D16).

**DEC-092 — El «Mínimo por unidad de carga» se oculta en el formulario de tarifas; el motor lo conserva** (2026-12-03). Al preparar la capacitación de facturación se revisó la hoja de convenios. Ningún convenio pacta un mínimo por contenedor, por tanquero o por bultos:
- los textos «X CONTENEDOR» y «X Tanquero» son tarifas por unidad (`PER_CARGO_UNIT`);
- los montos entre paréntesis, «(… TODO INCLUIDO)», son la tarifa más la papelería, no un mínimo.

El parámetro `minimumPerCargoUnit` nació en el sistema (WMS-32, D31) y no tiene respaldo en la hoja.
- **Formulario:** el campo ya no se ofrece al crear ni al editar una tarifa. Solo se ve si la tarifa abierta ya trae un valor, y no desaparece si se borra en esa edición. Así no se pierde el piso de las tarifas que lo tienen.
- **Casilla de IVA:** en «Tarifa fija», «Por cantidad (embalaje)» y «Por unidad de carga», «El mínimo incluye IVA» sigue al piso, porque esas fórmulas no tienen mínimo propio y la casilla solo lo gobierna a él. En las fórmulas de porcentaje y de peso se queda.
- **Guía de fórmulas:** no lista el piso ni su aviso.
- **Motor sin cambios:** el backend, la semilla, el reajuste anual y los datos no cambian. Una tarifa que ya trae el piso lo sigue cobrando.
- **Para volver a ofrecerlo:** se vacían las constantes `HIDDEN_UNLESS_SET` y `VAT_FOLLOWS_FLOOR` de `Frontend/wms/app/features/rates/utils/formula-form.ts`.
- **Pendiente:** confirmar con Facturación si algún cliente tiene pactado de palabra un mínimo por contenedor, por tanquero o por bultos. Si alguno lo tiene, se vuelve a ofrecer.

Fuente: el usuario, 2026-12-03 («Plan para ocultarlo»; «Apruebo el plan»). Plan: `planes/sprint-11/plan-cerrado-f2-ocultar-piso-unidad-carga-2026-12-03.md` (D1 a D8).

**DEC-093 — «Por umbral de peso (perecederos)» prorratea el peso por saldo y compara el umbral con el peso prorrateado** (2026-12-03). El cotejo con el legacy (`analisis/cotejo-facturacion-legacy-v2-2026-12-03.md`) mostró que esta fórmula cobraba en cada renovación el peso de todas las entradas del depósito, aunque el saldo hubiera bajado. Las otras dos fórmulas por peso, «Por tonelada o kilo con mínimo» y «Por tramos», ya prorrateaban (F07 D13).
- **Parámetro nuevo:** «Prorratear por saldo» (`prorated`), activo por omisión. El peso del período es el peso de mercancía del depósito × saldo ÷ ingresado. Desmarcado, se cobra el peso completo.
- **Tarifas existentes:** prorratean sin editarlas. En la carga de acuerdos de 2026 ningún modelo usa esta fórmula.
- **Umbral:** se compara con el peso prorrateado. Si con el saldo el peso queda por debajo del umbral, se cobra el mínimo.
- **Primer período:** saldo = ingresado, así que cobra igual que antes. Sin saldo o sin ingresado (el simulador sin esos datos), el peso completo.

Fuente: el usuario, 2026-12-03 («Sí, prepara el plan»; «Activo (Recomendado)»; «Peso prorrateado (Recomendado)»; «Apruebo el plan»). Plan: `planes/sprint-11/plan-cerrado-f2-umbral-peso-prorrateo-2026-12-03.md` (D1 a D7).

**DEC-094 — Los depósitos migrados traen su peso de mercancía del legacy y la facturación lo usa** (2026-12-03). El ensayo local de la capacitación (`planes/migracion-staging/resultados/ensayo-local-capacitacion-2026-12-03.md`, hallazgo 1) mostró que los migrados no tenían peso de mercancía, porque el peso sale de las entradas del depósito y ellos no traen ninguna. Por eso 12 primeros períodos «Por tonelada o kilo con mínimo» quedaban en $0. El ensayo había dicho 13 y atribuido uno a «Por umbral de peso»; ese período es de un depósito «Por vehículo» (F2 del despliegue final).
- **De dónde sale:** la suma de `pesaje.peso_mercancia` de los pesajes activos del ingreso del depósito, sin contar un pesaje que otro activo reemplazó (`pesaje_origen`, repesaje). Si da 0 o nada, `ingreso.pesobruto`. Es un valor por depósito. En el volcado del 2024-06-10 los 128 depósitos vivos tienen peso: 16 de pesajes y 112 del bruto del ingreso.
- **Dónde se guarda:** `WarehouseStorage.LegacyMerchandiseWeightKg` (`legacy_merchandise_weight_kg numeric(18,3)`, nulo). Solo lo llena la importación del legacy al crear el depósito, y una recarga no lo cambia. No se usa `GrossDeclaredWeight`, que Báscula y Bodega leen como el peso declarado del documento.
- **Cómo factura:** el peso del depósito es la suma del de sus entradas no anuladas más el del legacy. El prorrateo por saldo (`DEC-093`, F07 D13) y la advertencia de camiones sin peso (`DEC-020`) no cambian; la advertencia cuenta solo entradas.
- **CSV de depósitos:** columna 23 opcional, `peso_mercancia`. Un CSV de 22 columnas sigue valiendo, sin peso. Vacía es nula. Negativa o ilegible es error de fila. Es dato de cabecera: si difiere entre las filas del depósito, se rechaza entero. La consulta F6-03 está en `planes/paridad-legacy/plan-backend-paridad-legacy.md`; con esa columna, el conjunto es el v5.
- **Pantallas:** ninguna cambia. El peso del legacy no se muestra; se nota en el monto de las facturas de los migrados. (Desde `DEC-101`, el resumen del depósito de Facturación sí lo incluye.)

Fuente: el usuario, 2026-12-03 («Traer el peso (Recomendado)»; «Apruebo el plan»; «Sigue con F1»). Plan: `planes/sprint-11/despliegue-final/plan-cerrado-despliegue-final-fase-2-2026-12-03.md` (D1, D7 a D10).

**DEC-095 — Báscula lista solo los depósitos en Borrador o Confirmado de los últimos 3 meses, con su fecha de creación** (2026-12-03). En la capacitación en báscula los operarios pidieron ver cuándo se creó cada depósito del documento y no ver los viejos. Ese mismo día se encontró un ciclo de consultas a `document-candidates` en el registro.
- **Qué lista Báscula:** al escribir el número de documento, en la lista exacta y en las sugerencias, solo los depósitos en Borrador o Confirmado creados desde el inicio del mismo día de hace 3 meses, en hora de Colombia. Los cerrados, anulados y más antiguos no salen; si no queda ninguno, al guardar se crea un depósito nuevo.
- **Fecha de creación:** cada tarjeta y cada sugerencia muestran «Creado». En un depósito migrado es su fecha de ingreso del legacy (`EntryDate`), que se conserva tal cual en el paso a producción; en los demás, `CreatedAt`.
- **Contrato:** `GET weighbridge/storage/document-candidates` suma `recent` (solo Báscula lo envía) y cada candidato trae `createdAt`. Sin `recent`, la corrección de la entrada en Comercio Exterior sigue viendo todos los depósitos abiertos del documento; por ahí se mueve un camión si llegara a un depósito de más de 3 meses.
- **Peticiones en ciclo:** la fuente de un `watch` no puede ser una función que devuelve un arreglo u objeto nuevo; se usan fuentes múltiples. Lo vigila la guardia `test/unit/guards/watch-sources.spec.ts` del frontend.

Fuente: el usuario, 2026-12-03 («Ampliar el rango a 3 meses, muestra los depósitos de los últimos 3 meses que estén en estado Borrador o Confirmado»; «Los depósitos migrados deberían conservar su fecha de ingreso original»; «Apruebo, arranca BE-1»). Plan: `planes/sprint-11/plan-cerrado-ajustes-capacitacion-bascula-2026-12-03.md` (D2 a D4).

**DEC-096 — Los tipos del frontend se comprueban con `vue-tsc` y la compuerta es cero errores** (2026-12-03). En los ajustes de la capacitación en báscula (`DEC-095`) un `watchDebounced` mal tipado le pasaba al callback las funciones en vez de los valores, y nadie lo vio hasta la fase siguiente porque los `.vue` no se comprobaban en ninguna compuerta.
- **Compuerta:** `yarn typecheck` (`nuxi typecheck`, con `vue-tsc` en `devDependencies`) sale con código 0 en toda fase que toque el frontend, junto a `yarn build`, `yarn test` y `yarn lint` (`procesos/flujo-de-trabajo-agentes.md` §5; plan maestro §6.2). Sin línea base: al adoptarla se corrigieron los 85 errores que había.
- **Alcance:** la app, los módulos y `nuxt.config.ts`, como `nuxi typecheck` por omisión. Los specs quedan fuera hasta un plan propio (78 errores en 26 archivos medidos el 2026-12-03).
- **Dónde corre:** a mano, al cerrar cada fase. No va dentro de `nuxt dev` ni de `yarn build` (`typescript.typeCheck`) ni en un hook de git.
- **Props requeridas de accesibilidad:** una prop requerida no se llama `ariaLabel`. `vue-tsc` no traduce `aria-label` a esa prop y el componente queda sin ella; por eso `AppListDetail` usa `listLabel` y `AppDataTableFilter`, `filterLabel`.

Fuente: el usuario, 2026-12-03 («¿Se puede agregar vue-tsc para evitar estos errores?»; aprobó el plan con las recomendaciones de P1 a P3). Plan: `planes/sprint-11/plan-cerrado-vue-tsc-compuerta-tipos-2026-12-03.md` (D1 a D7).

**DEC-097 — Destinatarios del cobro y de «Facturar», y el contacto en el tercero** (2026-12-03). Cambia lo que lista la cabecera del plan: D13 y D43 de F08, D13 de F02, D1 de F03, CHG-84 y la lista «Contactos» de F01.
- **Conductor en el cobro:** «Conductor del vehículo» siempre está disponible en Báscula, montacargas y guía de salida. Es un selector de conductores con «+», precargado con el conductor del camión cuando la pantalla lo conoce. Se factura como persona no registrada, con el nombre y el documento del conductor.
- **«Facturar»:** ofrece tercero registrado, conductor, persona no registrada y consumidor final (NIT 222222222222). Almacenamiento sigue solo con tercero registrado. Las retenciones no cambian.
- **Contacto en el tercero:** el correo (150) y el teléfono (30) son datos opcionales del tercero. Se piden en toda alta de tercero de la app. El rol se elige solo en un alta sin contexto (el «+» del cobro); con contexto (transportadora, cliente) queda fijo. Los PDF imprimen el teléfono del tercero.
- **Sale la lista «Contactos»:** se eliminan la entidad `StakeholderContactInfo`, sus endpoints y su pantalla. La migración `StakeholderEmailPhoneDropContacts` borra `stakeholder_contacts_info` sin pasar sus filas al tercero. Antes de aplicarla en una base se cuentan sus filas; si hay alguna, se pregunta.
- **Importación de terceros:** suma las columnas de correo y teléfono, y solo llena los que están vacíos.

Fuente: el usuario, 2026-12-03 (pedidos del plan; «Apruebo, arranca BE-1»; P1 a P9 en §6 del plan; «Sí, fusiona»). Plan: `planes/sprint-11/plan-cerrado-destinatarios-y-alta-terceros-2026-12-03.md` (D1 a D10). Fusión en `develop`: BE `7dbffddf`, FE `d2b4f42`.

**DEC-098 — El método de pago del cobro en tarjetas y «Facturar» para la de contado ya pagada** (2026-12-07). Cambia D5 y D27 de la ronda 2 de F08 (`planes/sprint-11/f08-operacion-facturas/plan-cerrado-f2-f08-ajustes-ronda-2-2026-12-01.md`) y PI-19 de F08 en lo que toca a la de contado.
- **Método de pago en tarjetas:** en el cobro compartido (`AppChargeForm`: Báscula, montacargas, guía de salida), «Método de pago» se elige con tarjetas de opción única, con el aspecto de «¿A quién se le cobra?». Las dos usan el componente común `AppOptionCards`. «Registrar pago → Otro valor» y «Cambiar modo de pago» siguen con lista desplegable.
- **Toda factura pasa por «Facturar»:** la de contado por facturar es fiscal, sin N.º SIIGO, sin `ApprovedAt` y en Pagada o Pago parcial. En Pendientes conserva el motivo «Pagada sin N.º SIIGO», pero su botón es «Facturar» (`action: Issue` en todos los motivos). En el menú ⋮ sale «Asignar N.º SIIGO» para ella y entra «Facturar». «Corregir N.º SIIGO» sigue para las que ya tienen número.
- **Qué se edita en la de contado:** el destinatario (las mismas opciones del borrador, `DEC-097`), el N.º SIIGO, la fecha, el detalle y las observaciones. Las líneas se ven sin edición, sin retenciones, y el diálogo avisa «Factura de contado ya pagada: los valores no se modifican.». El backend rechaza líneas cambiadas con 400.
- **Qué no cambia al facturarla:** el estado, los pagos, los totales y el vencimiento. `ApprovedAt` sigue nulo (`Invoice.IssuePaidCashSale`), así que el regreso a Borrador sin pagos (D47) y el bloqueo de anular el último pago con número (D48) se mantienen. La auditoría registra «Facturar».
- **Siguen fuera de Pendientes:** las de $0 y el montacargas «No aplica factura».
- **Compatibilidad:** la acción `AssignNumber` y el diálogo «Asignar N.º SIIGO» quedan en el código sin uso para la de contado.

Fuente: el usuario, 2026-12-07 (pedidos 1 y 2 del plan; «Solo el cobro», «Fijos», «Siguen fuera»; «Apruebo, arranca BE-1»). Plan: `planes/sprint-11/plan-cerrado-metodo-pago-y-facturar-contado-2026-12-07.md` (D1 a D9).

**DEC-099 — Rótulos cortos de los motivos de «Depósitos por facturar»** (2026-12-07). Cambia los rótulos de D9 de F08 (`planes/sprint-11/f08-operacion-facturas/plan-cerrado-f2-f08-operacion-facturas-2026-11-28.md`). «Período cumplido» se leía como un período ya terminado cuando es el que está en curso, y «Borrador sin SIIGO» no distinguía nada porque los dos motivos son borradores sin N.º SIIGO.
- **Rótulos:** «Anulada sin refacturar» pasa a «Anulada» (`Cancelled`), «Borrador sin SIIGO» a «Período cerrado» (`DraftClosedPeriod`: un período cerrado o un depósito cerrado) y «Período cumplido» a «Período en curso» (`CurrentPeriod`). Valen para la etiqueta, el chip «Motivo» y la exportación.
- **Tooltip:** la etiqueta lo muestra siempre, en el panel y en la lista. Dice el motivo completo («Factura anulada sin refacturar.», «Período cerrado sin facturar.», «Período en curso sin facturar.») y, si el depósito tiene otros motivos, «También: …» con sus rótulos cortos.
- **No cambia:** la regla del motivo, su orden de prioridad ni los valores del contrato (`PendingReason`).

Fuente: el usuario, 2026-12-07 («Que rotulos se pueden utilizar para hacerlos mas entendibles, deben ser autoexplicativos»; «Usar versión corta»; «Sí, commit y fusión»). Sin plan cerrado (cambio de textos). Fusión en `develop`: FE `9d1a0a0` (commit `2ca0ca1`).

**DEC-100 — Facturas como tabla con fila expandible; la vista con panel pasa a `/billing/invoices/panel`** (2026-12-07). Cambia D13 y D37 de la ronda 2 de F08 (`planes/sprint-11/f08-operacion-facturas/plan-cerrado-f2-f08-ajustes-ronda-2-2026-12-01.md`): la lista con panel deja de ser la vista de entrada de Facturas, pero sigue igual en su nueva ruta. Nace del hallazgo INT de Facturación (`planes/sprint-11/qa-manual/hallazgos-INT.md`).
- **Ruta y menú:** el menú «Facturas», «Volver» y las migas abren la tabla en `/billing/invoices`; la lista con panel queda en `/billing/invoices/panel`, sin entrada en el menú. Los botones «Vista con panel» y «Vista de tabla» cambian de vista con la misma pestaña; `?tab=…&id=…` en la tabla abre la página de la factura.
- **Tabla:** las cuatro pestañas de hoy (Báscula, Guía de salida, Montacargas, Almacenamiento) con sus columnas, una línea por valor, filtros en la columna y orden por encabezado (por omisión, la factura más reciente primero); paginador; «Acciones» fija a la derecha con «Pagar» a la vista y el resto en ⋮, con las mismas reglas del panel. «Buscar en el detalle» y la franja quedan fuera de las columnas solo para lo que no tiene columna.
- **Fila expandible:** retenciones y cliente del depósito en el encabezado; el detalle de cada servicio (entrada de báscula, depósitos y mercancía despachada, depósitos y entradas de almacenamiento, también en la consolidada) y los pagos, con «Anular pago» como hoy.
- **Contratos aditivos:** C-FTMD-01 (filtros y orden de las listas de Facturas) y C-FTMD-02 (entradas en el resumen del depósito). Sin migración.

Fuente: el usuario, 2026-12-07 (hallazgo INT; «Apruebo la maqueta, arma el plan cerrado de la integración»; P1 «la tabla queda en el menú»; «Apruebo, arranca BE-1»). Plan: `planes/sprint-11/plan-cerrado-facturas-tabla-maestro-detalle-2026-12-07.md` (D1 a D20). Rama `ac/facturas-tabla-maestro-detalle`: BE `d3498c93`, FE `5785935`; la fusión en `develop` espera la QA del usuario.

**DEC-101 — El peso del resumen del depósito de Facturación sale de la regla de Comercio Exterior y del peso del legacy, con «—» cuando no se conoce** (2026-12-07). Cambia C-F08-31 (D30 de la ronda 2 de F08, `planes/sprint-11/f08-operacion-facturas/plan-cerrado-f2-f08-ajustes-ronda-2-2026-12-01.md`) y C-FTMD-02 (`DEC-100`), y la línea «Pantallas» de `DEC-094` solo para este resumen. Nace del hallazgo de la fase I de Facturas como tabla: el resumen daba 0 kg en «Ingresó», el saldo, lo despachado y las salidas, porque sumaba el peso neto por línea, que ningún flujo llena.
- **Peso del depósito:** el mismo con el que factura almacenamiento (`StorageMerchandiseWeight.Of`): la suma del peso de mercancía de las entradas vigentes más el del legacy (`LegacyMerchandiseWeightKg`); nulo si da 0. Las entradas anuladas no cuentan para el peso.
- **Peso ingresado de cada producto:** la regla de Comercio Exterior (`NationalizationRules.EntryWeight`): la suma del peso neto de sus líneas en entradas vigentes; si ninguna lo tiene y el depósito tiene un solo producto, el peso del depósito; si no, nulo.
- **Total del depósito:** la suma de sus productos si todos tienen peso; si no, el peso del depósito, como Levantes (`NationalizationRules.DepositEntryWeight`, que `ReleaseDepositRules` también usa). El por nacionalizar, lo despachado y la existencia se reparten en proporción al ingresado; con un ingresado nulo, o en el total con algún producto sin peso, son nulos. El peso de una salida es nulo si alguna de sus líneas es de un producto sin peso. El nacionalizado sigue saliendo de los levantes.
- **Pantallas:** la fila expandida de Facturas y el panel del depósito de Pendientes muestran «—» donde el peso es nulo, nunca «0 kg». El depósito migrado muestra su peso del legacy en este resumen; Comercio Exterior sigue sin mostrarlo, así que los dos pueden diferir para un migrado.
- **Contrato C-PRD-01:** `weight` admite nulo en la mercancía, sus totales y las salidas. No es aditivo: BE y FE se fusionan y se despliegan juntos. Sin migración.

Fuente: el usuario, 2026-12-07 («Sí, A en las tres»: P1 A, P2 A, P3 A; orden de la fase I). Plan: `planes/sprint-11/plan-cerrado-peso-resumen-deposito-2026-12-07.md` (D1 a D9). Rama `ac/facturas-tabla-maestro-detalle`: BE `3c3065f9`, FE `da1f0b8`; la fusión en `develop` va con la de Facturas como tabla y espera la QA del usuario.

**DEC-102 — Pendientes de Facturación en cuatro pestañas por servicio; los borradores de almacenamiento sin cola de depósito, en un aviso con diálogo** (2026-12-07). Cambia D7 y D37 de la ronda 2 de F08 (`planes/sprint-11/f08-operacion-facturas/plan-cerrado-f2-f08-ajustes-ronda-2-2026-12-01.md`: dos colas, «Depósitos por facturar» por omisión, `?tab=` `deposits` y `other-services`) y D43 de FE-B4 (iconos de las pestañas de Pendientes).
- **Pestañas:** las de Facturas, en su orden y con su icono: Báscula (por omisión), Guía de salida, Montacargas y Almacenamiento. Báscula, Guía y Montacargas son «Otros servicios por facturar» con su servicio (`category` de C-F08M-02), cada una con sus filtros; Almacenamiento es la lista de depósitos por facturar de siempre.
- **`?tab=`:** `weighbridge`, `exit-guides`, `forklift`, `storage`. Los retirados se reescriben: `deposits` → Almacenamiento; `other-services` y `to-number` → Báscula; `assignments` → Almacenamiento con el diálogo de asignación.
- **Borradores de almacenamiento sin cola de depósito** (D54 de la ronda 2: depósito anulado, en borrador o inactivo, sin período o con N.º SIIGO): no van como filas, porque la pestaña lista depósitos; con la pestaña Almacenamiento elegida sale un aviso con su número y «Ver borradores», que abre una tabla con «Facturar», «Ver factura» y «Anular».
- **Búsqueda (ajuste posterior, 2026-12-07):** sin línea de ayuda debajo; el `placeholder` de cada pestaña («Buscar por {campos}») dice lo que se busca en ese servicio. Facturas conserva su ayuda. FE `2a3bbfb` en `develop`.
- **Contadores (C-PPS-01, aditivo):** `GET /billing/pending/counts` suma `weighbridge`, `exitGuides`, `forklift` y `storageDrafts`, con la regla de las pestañas de Facturas; su suma es `otherServices`. El menú sigue en `total`, así que la suma de las cuatro pestañas queda por debajo cuando hay borradores del aviso. Sin migración.

Fuente: el usuario, 2026-12-07 (pedido de dividir `/billing` por servicio como en Facturas; P2 «Sí, aviso y diálogo»; P3 el orden de `/billing/invoices`; «Apruebo, arranca BE-1»). Plan: `planes/sprint-11/plan-cerrado-pendientes-pestanas-por-servicio-2026-12-07.md` (D1 a D9). Rama `ac/pendientes-pestanas-por-servicio` (BE `fe4b0f4b`, FE `3dd6558`), fusionada en `develop` el 2026-12-07: BE `7fefe96e`, FE `a11e936`.

**DEC-103 — Ajustes de la capacitación de Facturación y Comercio Exterior: SKU automático, Facturas por cobrar y Archivadas, Cobros por servicio en una tabla, aviso y bloqueo de la tasa vencida, «Facturar en grupo» y Pendientes por día** (2026-12-07; fusión el 2026-12-08). Cambia `DEC-024` y el índice único del N.º SIIGO (los cobros de un grupo comparten número), AF-136 (con la tasa vencida, Comercio Exterior y Facturación no siguen sin registrarla) y el alta de productos de CHG-49 (el SKU ya no se escribe). Nace de los hallazgos 1 a 9 de la demo a Facturación y a Comercio Exterior (`planes/sprint-11/qa-manual/hllazgos-capacitacion.md`).
- **SKU (D1 a D3):** ningún alta de producto pide el SKU (Configuración › Productos, alta rápida de CE, producto nuevo de báscula y de la lista de empaque). El servidor lo pone con la serie `PRD-00001`, sin año ni reinicio (`DocumentSequenceType.Product`); si un número ya lo tiene otro producto, toma el siguiente libre. La edición sigue aceptando el SKU. El toast dice el asignado. La importación del legacy, la semilla y los SKU existentes no cambian.
- **Facturas y Archivadas (D4 a D6):** Facturas muestra solo Aprobada, Pago parcial y Vencida; la página nueva Archivadas (`/billing/invoices/archived`), Pagada y Anulada, con la misma tabla, sin contadores ni vista con panel. Las cuatro consultas de pestaña aceptan `scope=active|archived` (C-ACF-02). La de contado pagada sin N.º SIIGO sale en Archivadas y en Pendientes.
- **Tiquete y reporte por servicio (D7 a D10, D24, D25):** «Consecutivo» = la parte numérica del tiquete (`2026T00021` → 21; C-ACF-03), en columna aparte de «Tiquete». Cobros por servicio va en una sola tabla por servicio (página, PDF y Excel) con «Valor crédito», «Valor contado», «Totales:», «Total:» y el contado por método (C-ACF-04). El PDF del reporte de báscula dice «Destinatario». El neto efectivo (`EffectiveNetWeights`: dos pesajes, o el peso de mercancía con un pesaje; Solo báscula y Salida con `WeighingTotals`) rige el reporte diario, Facturas, Cobros por servicio e Ingresos por agencia; sin peso, «—».
- **Tasa de cambio (D11 a D15):** la factura del período ya tomaba la tasa de la semana de ingreso; se agregó la prueba de punta a punta. `GET settings/exchange-rates/status` (C-ACF-05) da `Ok`, `ExpiringSoon` o `Expired`. Para Comercio Exterior y Facturación, una franja con «Registrar tasa» cuando vence hoy o mañana, y un diálogo que no se cierra cuando está vencida, con el formulario y «Cerrar sesión»; quien solo es Admin no ve ninguno. **Enmienda de D15 (2026-12-07):** «Desde» = `missingFrom`, el primer día sin tasa, y «Hasta» no pasa del día anterior a la siguiente tasa registrada.
- **Facturar en grupo (D16 a D22)** *(enmendado por `DEC-109`, 2026-12-10: admite servicios y días distintos, solo cobros Pagados, y el día queda como filtro)*: dos o más cobros de contado pagados sin N.º SIIGO del mismo servicio (Báscula, Guía de salida o Montacargas) y del mismo día de cobro se facturan con un solo N.º SIIGO (`InvoiceGroup`, migración `AddInvoiceGroups`; C-ACF-06 a C-ACF-09). Corregir el número del grupo y deshacerlo piden motivo; deshacer devuelve los cobros a Pendientes. `idx_invoice_number_unique` pasa a filtrado y `invoice_groups` lleva su propio índice único. Facturas y Archivadas marcan el grupo con un icono y la fila expandida y la página de la factura muestran el bloque «Factura en grupo». Facturación anual lleva un renglón por grupo.
- **Destinatario del grupo (D19):** al agrupar, cada cobro toma el destinatario del grupo y lo conserva al deshacerlo.
- **Pendientes por día (D23):** Báscula, Guía de salida y Montacargas se agrupan por el día de la fila («Hoy», «Ayer», «Jueves 03/12/2026») en el orden del chip; con «Mayor pendiente», sin grupos. Almacenamiento no cambia.
- **Desvíos de las fases:**
  - BE-1: un contado cuyo único pago se anuló va en «Valor crédito», y el bruto y la tara de `InvoiceOperations` siguen la regla del pesaje único.
  - BE-2: C-ACF-05 suma `lastToDate`; sin ninguna tasa, `Expired` con `missingFrom` = hoy; la vista previa de la lista de empaque no consume números de la serie.
  - BE-3:
    - los cobros de báscula que reciben el N.º SIIGO al cobrar también validan contra los grupos;
    - «Corregir N.º SIIGO» sobre un miembro del grupo responde 400;
    - agrupar no fija `invoiceDate`;
    - entran también las de contado en Pago parcial que Pendientes lista como «Pagada sin N.º SIIGO»;
    - el anual omite un grupo con todas sus facturas anuladas.
  - FE-1: el Excel admite varias filas de totales, y un `?status=` mixto se queda en Facturas.
  - FE-3: «Tercero registrado» usa la búsqueda general de terceros, y `DELETE` lleva el motivo en el cuerpo.
  - **Fase I:** en el navegador, los días de Pendientes salían partidos y fuera de orden, porque la lista se ordenaba por `since` (desde cuándo está pendiente) y se agrupaba por `date`. Desde la corrección, `sortField=date` ordena por el día de la fila y, dentro del día, por `since` (BE `4cbea0cf`), y «Más días» y «Más recientes» lo piden (FE `95b00d7`). `since` no cambia.
- **Contratos no aditivos:** C-ACF-01 (`POST product` sin `sku`) y C-ACF-04 (`rows` en lugar de `blocks` en Cobros por servicio). El frontend y el API van juntos en el despliegue final.

Fuente: el usuario, 2026-12-07 (P1 a P4; «Tu eres el orquestador lanza cada fase en una nueva sesion con opus 5.5 alto») y, tras revisar la rama en el navegador, la aprobación de la integración («Aprobado, lanza la fase I en una nueva sesión con Opus 5.5 Alto»). Plan: `planes/sprint-11/plan-cerrado-ajustes-capacitacion-facturacion-2026-12-07.md` (D1 a D25). Rama `ac/ajustes-capacitacion-facturacion`: BE-1 `aa19b730`, BE-2 `f46a0d08`, BE-3 `c867f2db`, I `4cbea0cf`; FE-1 `f991d7b`, FE-2 `dc55f19`, FE-3 `d4d8d97`, I `95b00d7`. Fusionada en `develop` el 2026-12-08: BE `a82dff3a`, FE `2e2944e`.

**DEC-104 — Barrido de reportes legacy ↔ v2: pesos de CPI y kardex, Inventario nacionalizado sin rango obligatorio, diario de salidas por modalidad, totales en Póliza, abandono e Inventario general, y reporte de báscula por rango** (2026-12-08; fusión el 2026-12-08). **Cambia F05 D33 y C-F05-34** (`planes/sprint-11/f05-comercio-exterior/plan-cerrado-f2-f05-comercio-exterior-2026-11-25.md`): en «Inventario de mercancía nacionalizada», el rango de levantes deja de ser obligatorio y la página ya no abre con el mes en curso. Nace del hallazgo 10 de la demo a Facturación y a Comercio Exterior (`planes/sprint-11/qa-manual/hllazgos-capacitacion.md`) y de su análisis, `analisis/analisis-barrido-reportes-legacy-v2-2026-12-08.md` (BR-01 a BR-16).
- **Respuestas P1 a P6 («Sí, apruebo»):**
  - P1: el nacionalizado sin fechas lista todo, como el legacy (D4).
  - P2: el reporte de báscula pasa a un rango de hasta 31 días (D14, D15).
  - P3: «Por nacionalizar» va como columna de Inventario general, no como reporte propio (D12).
  - P4: la bodega de los migrados (D16), luego descartada.
  - P5: «Borrador» y cliente en Inventario general (D13).
  - P6: el resumen por día de Facturación anual es opcional; **la fase OP no se hizo**.
- **Pesos (D1 a D3):** una sola regla por producto del depósito (`DepositProductWeights`):
  - el peso del depósito es el de las entradas vigentes más `LegacyMerchandiseWeightKg`;
  - el peso del producto es el neto de sus líneas o, si el depósito tiene un solo producto, el del depósito; si no, nulo («—»);
  - la usan el resumen del depósito (sin cambio en su resultado), Facturación por CPI y el kardex.
  - CPI prorratea el peso despachado por cantidad, y las existencias son la resta.
  - El kardex suma el peso real de cada salida (`dispatched_weight` o `allocated_weight`) y muestra la tasa de cada levante y el total del valor en aduanas. Su peso despachado y el de existencias son nulos si alguna salida no tiene peso o si las salidas no cubren lo despachado (los migrados).
- **Inventario nacionalizado (D4):** sin fechas, toda la mercancía de importación con al menos un levante y existencias, con todos sus levantes. Con fechas, como antes (hasta 366 días). Con una sola fecha, 400 «Indique las dos fechas o ninguna.». El PDF y el Excel dicen «Todos los levantes».
- **Diario de salidas (D5, D6):** filtro `operationModalityCode` (IMP por defecto en la página). En EXP e INSP no salen «Levante» ni «Aceptación DIAN». El PDF trae «Totales (n filas)», las tres firmas del diario de ingresos y anchos fijos para el manifiesto, el levante y la aceptación.
- **Totales y Excel (D7 a D13):**
  - Excel de CPI con «Total» y el encabezado del PDF.
  - Excel de Inventario general con totales y filtros.
  - Póliza, detalle: valor de la mercancía por fila y totales de cantidades y levantes.
  - Abandono con el total de la cantidad.
  - «Consecutivo» de Cobros en una línea.
  - Inventario general: «Por nacionalizar» (nulo fuera de IMP), «Borrador» y el cliente con la marca «(cliente)» cuando no hay importador.
- **Reporte de báscula (D14, D15):** `from`/`to` hasta 31 días (`date` sigue valiendo), con filtros de modalidad, cliente, placa y N.º de documento. Trae bruto, tara, neto y repesa por fila, totales de pesos, Excel y el PDF con el rango.
- **Migración (D16) descartada** el 2026-12-08 («Sí, quita BE-3»): el legacy no guarda la bodega de ningún depósito vivo. BR-08 se cierra como «el legacy no tiene el dato», y la ubicación de los migrados se registra en la v2 con el flujo de ubicación. Sin migraciones de esquema.
- **Comportamientos aceptados por el usuario al aprobar la fusión** («Sí, fusiona», después de ver el resumen de la QA):
  - CPI prorratea el peso despachado y el kardex usa el peso real con «—», así que los dos reportes pueden dar pesos distintos del mismo depósito;
  - en los Excel, un peso desconocido es una celda vacía y no «—» (convención de las columnas numéricas);
  - la repesa del reporte de báscula es el segundo pesaje del ciclo y, en un ciclo de dos pesajes, repite la tara.
- **Contrato no aditivo:** C-BR-06. En `GET reports/abandonment-exits`, `data` pasa de la lista a `{ items, totals }`. El frontend y el API van juntos en el despliegue final. Los demás contratos (C-BR-01 a C-BR-05, C-BR-07 y C-BR-08) son aditivos. Excepciones:
  - CPI devuelve `null` en vez de 0 cuando no hay peso;
  - el kardex quita `declaredWeightKg`;
  - el reporte de báscula sin ningún parámetro da 400.
- **Fase I:**
  - Suite completa en verde, sobre la rama.
  - QA-BR-01 a 09 y 11 a 14 en PASA en el navegador, sobre `wmsdb` y sobre una copia con la carga v5 de los migrados (71 depósitos en el nacionalizado sin fechas).
  - Corrección: la columna «Tasa» partía en dos líneas los números de levante y de aceptación en el PDF del kardex (BE `00fabd36`).

Fuente: el usuario, 2026-12-08: P1 a P6 («Sí, apruebo»), la orquestación («Encargate de orquestar las fases con Opus 5.5 Alto»), la enmienda de P4 («Sí, quita BE-3») y la fusión («Sí, fusiona»). Plan: `planes/sprint-11/plan-cerrado-barrido-reportes-2026-12-08.md` (D1 a D17). Rama `ac/barrido-reportes`:
- BE-1 `02206b3a`, BE-2 `55659ec9`, BE-4 `958610c7`, I `00fabd36`;
- FE-1 `14e72cf`, FE-2 `8430d79`.

Fusionada en `develop` el 2026-12-08: BE `c46eec7b`, FE `47f86ad`.

**DEC-105 — Redondeo del IVA en los cobros con «Total a pagar»: la línea guarda la base y el IVA del flujo** (2026-12-08; fusión el 2026-12-08). Cierra el pendiente 15 de `estado.md`, un defecto previo hallado por BE-3 de `DEC-103`. Aplica la regla de CHG-11 (`VatMath`) sin reglas nuevas.
- **Causa:** el operario digita el «Total a pagar» con IVA incluido y `VatMath.SplitTotal` lo parte bien (base + IVA = total). Pero la línea se creaba con `InvoiceItem.Create(unitPrice: base, taxRate)`, que volvía a calcular el IVA sin redondear. Con 45.000 al 19 %, la línea quedaba en 37.815,13 + 7.184,8747 = 45.000,0047. El pago de 45.000 dejaba un saldo de 0,0047: el contado cubierto se quedaba en Borrador, Pendientes lo mostraba como «Borrador a crédito» y no se podía agrupar.
- **D1:** `InvoiceItem.CreateWithAmounts` guarda la base y el IVA como llegan; el total es su suma y el precio unitario es `round2(base ÷ cantidad)` con `AwayFromZero`, como `Override`. Valida igual que `Create` y, además, rechaza un IVA negativo.
- **D2:** los nueve flujos crean su línea con D1 y los importes que ya calcularon:
  - báscula, con `SplitTotal`: Solo báscula, entrada y salida, de contado (`Process*PaymentHandler`) y a crédito (`Start*PendingBillingHandler`);
  - guía de salida (`ExitGuideIssuer`), con `SplitTotal`;
  - montacargas (`EndForkliftUseCommandHandler`), con `charge.SubTotal` y `charge.TaxAmount` de `ForkliftChargeRules.Compute`.
- **D3:** `InvoiceItem.Create` no cambia. Lo siguen usando las líneas que salen de una tarifa (`StorageBillingService`) y la factura en cero (`WeighbridgeZeroInvoice`). `InvoiceItem.Update` tampoco redondea, pero nadie lo llama.
- **D4:** sin migración y sin cambio de contrato del API ni del frontend: solo cambian los valores del IVA y del total, que ahora cuadran al centavo con lo digitado.
- **QA en local sobre `wmsdb` (QA-RI-01 a 04):** Solo báscula, entrada y salida de contado por 45.000 quedan Pagadas con 37.815,13 + 7.184,87 = 45.000,00. Pendientes las muestra como «Pagada sin N.º SIIGO» y «Facturar en grupo» las acepta; el grupo de prueba se deshizo. El crédito de 45.000 queda con total 45.000,00 exacto. Desvíos aceptados al aprobar la fusión:
  - la guía de contado quedó Pagada con 45.000 + 0, porque `GUIA_SALIDA` tiene IVA 0 % en `wmsdb`; el caso al 19 % lo cubren las pruebas unitarias;
  - el montacargas con factura es a crédito por F04 D3, así que queda en Borrador y no Pagada: 37.815,13 + 7.184,87 = 45.000,00 al centavo.
- **Pruebas:** `Wms.Tests` 3698 → 3721 (la fábrica, una propiedad sobre 773 totales y los casos de báscula, guía y montacargas) e `Wms.IntegrationTests` 1233 → 1237 (`CashVatRoundingTests`). Ninguna prueba existente esperaba el IVA sin redondear.
- **Fuera de este cambio:** las facturas ya afectadas en las bases locales (`wmsdb`, `wms_capacitacion`) siguen en Borrador con el pago completo y no se repararon. En el despliegue final no hay ninguna, porque staging se crea vacío.

Fuente: el usuario, 2026-12-08: el plan («Sí, corrígelo») y la fusión («Sí, fusiona», después de ver el resumen de la QA). Plan: `planes/sprint-11/plan-cerrado-redondeo-iva-contado-2026-12-08.md` (D1 a D4). Rama `ac/redondeo-iva-contado`: BE-1 `ba8ed192`. Fusionada en `develop` el 2026-12-08: BE `67c572f2`. El frontend no cambia.

**DEC-106 — Despliegue final a staging con los datos simulados de Facturación y los mínimos de 2026** (2026-12-08). Enmienda el plan del despliegue final (M25, §1.4, D20 a D29). Staging es un ambiente de pruebas, así que el despliegue no espera los datos reales de Facturación.
- **Datos simulados (D20, D21):** staging se carga con los mismos datos del ensayo y de la capacitación. Los 236 terceros sin número llevan uno inventado (`99000…` NIT, `99900…` CC) y las 47 retenciones, porcentajes de prueba (fuente 4 %, ReteICA 0,7 %, ReteIVA 15 %). La carga ya no se detiene por esos rangos, que marcan el dato simulado; sí se detiene si falta un porcentaje o queda una clave `T-…`. Los datos reales llegan antes de producción.
- **Mínimos de almacenamiento por modalidad (D22, D23),** con IVA incluido: Importación $ 257.600, Exportación $ 168.000 y Depósito por Inspección $ 168.000. Los montos son los «REDONDEADO 2026» de `levantamiento_staging/NUEVAS TARIFAS 2026.xlsx`. Solo se usan cuando ninguna tarifa resuelve el depósito. El mínimo «de perecederos» ($ 55.000) no es por modalidad: es el de la tarifa base de perecederos ($ 4.700 por tonelada, Importación y perecedero «Sí»), que ya trae la plantilla. El de inspección sigue a su tarifa base, la de exportación. Resuelto sin preguntar (`DEC-002`); se confirma con Facturación. *La primera versión ponía $ 55.000 en Depósito por Inspección.*
- **Tarifas de 2026 (D30),** aprobadas por el usuario («Sí, cárgalas»): báscula $ 26.000, guía $ 12.000 y papelería $ 15.000 con IVA incluido; montacargas 220.000, 150.000, 140.000, 110.000 y 40.000; y las tarifas base de almacenamiento. Ya vienen en la plantilla de acuerdos de D20; la carga solo las verifica.
- **En pantalla, después del despliegue (D24):** la tasa de la semana, los prefijos y los umbrales de Bodega los pone el usuario.
- **Videos (D25):** se mantiene `NUXT_PUBLIC_AYUDA_BASE_URL` vacía (`DEC-044`); los videos están desactualizados y el bucket de videos ya está borrado.
- **F3 corto (D26)** y QA en pantalla en F5, sobre staging; **entregable final (D27):** un documento con dudas y preguntas para los operarios.
- **Migraciones (D29):** `develop` tiene 46; `deploy/staging/artifacts/staging.sql` se regenera desde `develop` antes de F4.5.

Fuente: el usuario, 2026-12-08, al revisar que todo estuviera en `develop`: «Como es un ambiente de pruebas, los números de documento poner unos falsos (simulados), al igual que los porcentajes por el momento», los tres mínimos, «La tasa de la semana, prefijo y umbrales los establezco en la interfaz cuando esté desplegado», «Desplegar igual, al final entregar un documento con dudas y preguntas que hacer a los operarios», «dejar esta opción para staging» (videos) y, sobre las tarifas de 2026, «Sí, cárgalas». Plan: `planes/sprint-11/despliegue-final/plan-cerrado-despliegue-final-fase-2-2026-12-03.md` §1.4.

**DEC-107 — Alerta completa en los modales; en la tasa de cambio, «Hasta» = «Desde» + 6 y el selector limitado a esa semana** (2026-12-08). Ajusta el formulario de la tasa de F02 (DEC-080, P-TR-06) y del aviso y el bloqueo de `DEC-103` (D15), y la regla H-081 de los modales (DEC-080, D18).
- **Modales:** las reglas de `.p-dialog-header` y `.p-dialog-content` de `styles.scss` van bajo `.p-dialog`. El estilo del Dialog que PrimeVue inyecta al abrir el primero tenía la misma especificidad y quedaba después, así que dejaba el `padding-top` en 0 y el `overflow` recortaba el borde superior de la primera alerta (bloqueo de la tasa, «Editar tasa»). Vale para todos los modales.
- **«Hasta» de la tasa:** al elegir «Desde», «Hasta» pasa a «Desde» + 6 (7 días) y su selector solo deja de «Desde» a «Desde» + 6, así no salen el error de los 7 días ni el de la fecha final anterior a la inicial. Abrir el formulario no cambia «Hasta»: al editar se conserva el rango guardado. Vale para Configuración › Tasas de cambio y para el aviso y el bloqueo. Si en el bloqueo se cambia «Desde» y ya hay una tasa futura, el cruce lo sigue rechazando el API con su mensaje.
- **Fechas visibles:** el `DatePicker` de PrimeVue 4.5.5 registrado solo por `name` en un `Form` no pintaba el valor inicial: «Desde» y «Hasta» salían vacíos al editar y en el aviso o el bloqueo, aunque el formulario los tenía. Ahora se muestran desde el estado del formulario. `AppCrudDialog` da `setFieldValue` en su slot.

Fuente: el usuario, 2026-12-08 («Estos modal la alerta aparece cortada por el encabezado del modal»; «al ingresar la fecha "Desde" el hasta se preseleccione automaticamente en 7 días y bloquear los días superiores para que no salga la alerta»; «Sí, fusiona»). Sin plan cerrado (ajuste pequeño). Rama `ac/ajustes-modal-tasa`: FE `a5be286`. Fusionada en `develop` el 2026-12-08: FE `9891a5d`. El backend no cambia. Desplegada en staging el 2026-12-08 («Reconstruye el frontend de staging con develop y despliega a staging»): solo el frontend, FE `9891a5d`, con el respaldo previo `357fdaef` (`contexto/estado.md` §3).

**DEC-108 — Tasa semanal automática desde la TRM oficial, con un switch en Tasas de cambio** (2026-12-09). Enmienda en parte AF-85 de `DEC-080` («sin consulta a la DIAN»). Con el switch apagado todo sigue como antes.
- **Switch:** «Consulta automática», en Configuración › Tasas de cambio, a la derecha de «Nueva tasa». Lo cambian Admin, CE y Facturación (`ExchangeRateAccess`) y queda en la auditoría. Se guarda en el parámetro `EXCHANGE_RATE_AUTO_FETCH`, que arranca en «false». Al encenderlo consulta en ese momento, con un tope de 45 s, y muestra el resultado.
- **Regla:** la tasa de la semana que empieza el lunes M es la TRM vigente el último día hábil en Colombia (lunes a viernes, sin festivos colombianos) de la semana anterior. Cubre de lunes a domingo. Coincide con las 230 semanas de 2020 a 2024 del legacy. Deducir los días hábiles de la fuente falla con festivos de EE. UU. y a fin de año.
- **Fuente:** la TRM que certifica la Superintendencia Financiera en datos.gov.co (conjunto `32sa-8pi3`, sección `TrmSource`). No es una API de la DIAN. Cada intento tiene un tiempo máximo de 20 s, con 2 reintentos.
- **Cuándo:** una consulta diaria a las 19:00 de Colombia. Mira la semana actual y, de jueves a domingo, también la siguiente; así la tasa queda lista antes del lunes. Nunca registra semanas pasadas ni una semana en la que alguna tasa se cruce: la manual manda.
- **Revisión:** la tasa queda vigente al registrarse, marcada «Automática · TRM del dd/mm/aaaa». El aviso `WeeklyRateAutoRegistered` llega a CE y Facturación, sin correo. Se corrige como una manual: reasigna la tasa y recalcula los borradores (F01 D42), y los levantes no cambian.
- **Sin cambios:** la tasa manual, las reglas de 1 a 7 días sin cruces, la tasa de los levantes y de la factura del período, y la franja y el bloqueo de `DEC-103`, que siguen cuando la fuente falla. Con la tasa ya vencida, el bloqueo tapa el switch para CE y Facturación: registran la tasa en el diálogo, o lo enciende Admin.

Fuente: el usuario, 2026-12-08 y 2026-12-09 («se podría consultar automáticamente la API […] y ponerla en la tabla para que el operario revise»; «quiero que la consulta automática se active o desactive desde la misma página […] con un switch a lado del botón de "Nueva tasa"»; «Sí, diaria»; «Sí, arranca BE-1»; «Sí, fusiona»). Plan `planes/sprint-11/plan-cerrado-tasa-semanal-automatica-2026-12-08.md`, con las enmiendas E1 y E2 del orquestador. Rama `ac/tasa-semanal-automatica`: BE `43d3b604` y `871d72db`, FE `c16b2ed`. Fusionada en `develop` el 2026-12-09: BE `f1b9f98e`, FE `2c007c1`. Migración `AddWeeklyRateAutoFetch`. Desplegada en staging el 2026-12-09 (BE `f1b9f98e`, FE `2c007c1`, respaldo previo `e5f968c3`; `contexto/estado.md` §3), con el switch apagado.

**DEC-109 — Ajustes de la demo a Facturación: una sola factura al unir cobros, grupos de contado flexibles, papelería en el primer período, bloqueo solo de salidas, «Clientes y acuerdos» sin «Facturar a» general y versión SemVer** (2026-12-10). Enmienda `DEC-103` (D16 a D18 de «Facturar en grupo»), `DEC-084` y `DEC-085` (el «Facturar a» general y la preferencia «Consolidada» de F07), el alcance de las retenciones de F08 (solo almacenamiento), BR-06-004 (papelería en cada período), D39 del plan de ajustes de la carga inicial (depósitos de inspección) y el bloqueo por mora. Nace de los hallazgos 1 a 11 de la demo a Facturación (`planes/sprint-11/qa-manual/hallazgos-facturacion.md`).
- **Unir cobros a crédito (D1 a D8)** *(enmendado por `DEC-110`, 2026-12-10: la factura de varios servicios sale solo en la pestaña «Consolidadas»)*: «Facturar» de cualquier borrador a crédito de Pendientes (período, báscula, guía o montacargas) lleva «Incluir otros cobros del cliente». Las marcadas pasan sus líneas a la factura que se factura y el borrador vacío se elimina: queda **una sola factura**, con un N.º SIIGO, un vencimiento, sus retenciones y sus pagos, y **una fila** en Facturas, que sale en la pestaña de cada servicio que tenga (icono «Varios servicios»). Candidatas: los borradores a crédito sin N.º del mismo cliente (el del depósito o el del documento del cobro). Contado y crédito no se mezclan. Una unida ya facturada se corrige anulando y refacturando; refacturar repunta también el montacargas. Cobros por servicio, Facturación por depósito y el anual suman **por línea**, no el total de la factura.
- **Grupo de contado (D9 y D10)** *(enmendado por `DEC-110`, 2026-12-10: el grupo «Varios» sale solo en «Consolidadas»)*: «Facturar en grupo» admite cobros **Pagados** de servicios y días distintos, con filtros por día, servicio y destinatario; el día deja de ser regla. Salen los de Pago parcial. Un grupo mixto se rotula «Varios»; su fecha es la del cobro más antiguo. Una fila por N.º SIIGO también en Facturas y Archivadas.
- **Retenciones (D11):** toda factura a crédito puede llevarlas al «Facturar», cargadas con las del cliente y opcionales. La de contado no.
- **Consolidada (D12):** se retira la preferencia. Cada período abre la factura de su depósito; las consolidadas ya en Borrador se facturan como están. La columna de la base queda, sin uso.
- **Papelería (D13 a D15):** los servicios vinculados al almacenamiento (hoy la papelería) se cobran solo en el **primer período** del depósito; los depósitos migrados no la cobran nunca. Los borradores de renovación la pierden en su próximo recálculo; lo facturado no cambia.
- **Bloqueo de salidas (D16 a D19):** el bloqueo por mora **solo impide confirmar salidas**; ningún cobro se bloquea. Bloquea si (a) el cliente tiene límite de crédito y su saldo por cobrar lo supera, o (b) tiene una factura vencida hace más de `EXIT_BLOCK_OVERDUE_DAYS` días (30; Configuración › Parámetros). Se evalúa al confirmar, con el motivo en el mensaje. Comercio Exterior ve la alerta en el depósito y un aviso en «Nueva salida». «Bloquear salidas», el manual, no cambia.
- **Clientes y acuerdos (D20 a D27)** *(enmendado por `DEC-110`, 2026-12-10: vuelve el «Facturar a» general y sale la conversión; sale «Marcar todos»; «Modelo de tarifa» es un recuadro al final de «Cómo se cobra»)*: «Plazo de pago (días)» y «Límite de crédito» con su ⓘ; sale «Preferencia de factura». «Agregar cliente» en tres pasos (el tercero, «Importadores y retenciones», opcional) y guardado atómico. **Sale el «Facturar a» general:** la factura de almacenamiento va al «Facturar a» del importador o exportador del depósito y, si no lo tiene, al cliente. Los generales existentes se convierten en excepciones de cada importador con un endpoint de Admin con vista previa (D23): en local se corrió en la fase I; en staging, con el próximo despliegue y la aprobación del usuario. Importadores del drawer en tabla editable con altas rápidas; «Reajuste anual» a varios clientes (solo tarifas de clientes); «+» del tipo de mercancía y el bloque «Modelo de tarifa» en la tarifa.
- **Altas rápidas y modales (D28, D29)** *(enmendado por `DEC-110`, 2026-12-10: los pasos van debajo del título)*: embalaje, importador de la lista de empaque, emisor de la orden, ubicación y producto en la recepción directa; **Bodega gana crear productos** (`ProductQuickCreateAccess`). Los pasos de los modales van en el encabezado (`AppDialogSteps`, PI-32).
- **Versión (D30, D31):** SemVer con el mismo número en BE y FE: `1.0.0-rc.N` mientras solo haya staging, `1.0.0` en producción. Etiqueta anotada `vX.Y.Z` en el commit de `develop` que se despliega; `deploy-staging.sh` no despliega sin ella. Pie con la versión y `GET /api/v1/version` anónimo; `CHANGELOG.md` en cada repo. La primera etiqueta, `v1.0.0-rc.1`, va en el próximo despliegue.
- **Mejoras (D32 a D34):** se borró el código sin uso; Facturación rotula el documento del destinatario no registrado con su tipo; en staging hay 103 clientes activos con «Plazo de pago» en 0 (conteo de solo lectura del 2026-12-10), para revisar con Facturación.
- **Desvíos de las fases:** 53 aceptados, en §9 del plan. **Fase I:** Escape con un modal sobre otro cerraba los dos; ahora cierra solo el de arriba (`DEF-F11-036`, FE `89d011e`). Además, el temporizador de la barra del aviso ya no falla sin `document` en las pruebas (FE `36de02e`).

Fuente: el usuario, 2026-12-10, en tres rondas de preguntas (P1 a P10, «Juntar todo en una sola factura», «Sí, confirmo» para la consolidada, «Trabaja como el orquestador…»). Plan `planes/sprint-11/plan-cerrado-ajustes-demo-facturacion-2026-12-10.md`; informe de QA `planes/sprint-11/informe-qa-ajustes-demo-facturacion-2026-12-10.md` (QA-ADF-01 a 18 en PASA). Rama `ac/ajustes-demo-facturacion`: BE `4d5b152f`, `d19ba3dc` y `a58ddc14`; FE `a57dac0`, `ef3657c`, `d4a447d`, `36de02e` y `89d011e`. Migración `FlexibleGroupsAndExitBlock`. Sin fusionar en `develop` ni desplegar: esperan la aprobación del usuario.

**DEC-110 — Ajustes de la QA de Facturación: pestaña «Consolidadas», rediseños de Facturación, vuelve el «Facturar a» general y ajustes de los modales de Tarifas** (2026-12-10). Enmienda `DEC-109` en D7 y D10 (dónde sale una factura o un grupo de varios servicios), D22 y D23 (el «Facturar a» general y su conversión), D25 («Marcar todos»), D27 (el bloque «Modelo de tarifa») y D29 (dónde van los pasos de los modales). Revierte, en el punto del general, la enmienda que `DEC-109` hizo a `DEC-084` y AF-123. Nace de los 9 ajustes que el usuario pidió en su QA local de la rama `ac/ajustes-demo-facturacion`, antes de fusionarla.
- **Consolidadas (D1 a D5):** es consolidada la factura con líneas de más de un servicio (la unida al facturar o la consolidada vieja con línea de guía) y el grupo de contado de servicio «Varios». Sale **solo** en la quinta pestaña, «Consolidadas», de Facturas (con contador) y de Archivadas, y deja las pestañas de sus servicios; cada factura se cuenta una vez. La fila lleva el ícono «Varios servicios», los servicios y una referencia por operación («Depósito …», «Guía …», «Tiquete …», «Montacargas …»). Pagos gana la misma pestaña (`serviceCategory=Consolidada`). Los reportes siguen por línea. Enmienda D7 y D10 de `DEC-109`, que la ponían en la pestaña de cada servicio. Endpoint `GET billing/invoices/consolidated` (C-AQ-01), sin migración.
- **Pendientes (D6 y D7):** la búsqueda y «Filtros» van en una fila; Motivo, Fecha, Modalidad, Cliente y «Facturar a» pasan a un popover que rige al «Aplicar»; debajo, un chip por filtro activo y «Limpiar filtros». «Orden» pasa a la cabecera de la lista y «Facturar en grupo» y «Exportar» suben a la fila de las pestañas. El popover y los chips son `AppFilterPopover` (PI-32); las demás listas no cambian.
- **Modales de Facturación (D8 y D9)** *(enmendado por `DEC-111`, 2026-12-10: los avisos de «Facturar» pasan a «Para facturar · k de n» bajo «Cancelar»)*: «Facturar» (crédito, contado y almacenamiento) a dos columnas, con un lateral de totales y retenciones; almacenamiento lleva solo «Destinatario». «Facturar en grupo» en tres partes: «Facturar a», «Cobros» (con los filtros y la casilla del encabezado) y un pie fijo con el N.º SIIGO, los cobros marcados y el total.
- **Fila expandida (D10 y D11)** *(enmendado por `DEC-111`, 2026-12-10: la fila de un grupo reúne todos sus cobros)*: «Servicios» con una tarjeta plegable por operación, cerradas si hay varias y abierta si hay una; «Pagos» a todo el ancho; al final, la franja «Retenciones».
- **Sin «Vista con panel» (D12):** salen el botón y la ruta `/billing/invoices/panel`, con su código exclusivo. Facturas es solo la tabla.
- **Vuelve el «Facturar a» general (D13 a D15, P1 = B):** configurable en el paso 2 de «Agregar cliente» (con «+»), en «Ciclo y pago», en el drawer y en la lista (columna, filtro y exportación). El orden de `BillToResolver` no cambia: excepción del importador, luego el general, luego el cliente. Todo guardado reenvía el general, también el de una excepción. La plantilla vuelve a llevar «NIT del Facturar a» y la importación lo guarda como general. Sale la conversión (`C-ADF-10`, su botón y su diálogo); en staging los generales vuelven a verse y a editarse, sin nada que convertir. Enmienda D22 y D23 de `DEC-109`.
- **Modales de Tarifas (D16 a D18):** los pasos van **debajo del título**, en el slot `headerBottom` de `AppCrudDialog` (enmienda D29 de `DEC-109` y PI-32). La casilla del encabezado del selector de clientes marca o desmarca todo el filtro, en todas las páginas, con el tope de 200; sale «Marcar todos» (enmienda D25). «Modelo de tarifa» es un recuadro al final de «Cómo se cobra», apagado por omisión; encendido pide el nombre, con el propuesto (enmienda D27).
- **Fase I:** «Facturar en grupo» abierto por segunda vez salía sin cobros marcados (`DEF-F11-037`, FE `2151570`); «Consolidadas» omitía el tiquete del cobro de contado del depósito en las referencias y en la búsqueda (`DEF-F11-038`, BE `c983427f`).

Fuente: el usuario, 2026-12-10, en su QA local de la rama (los 9 ajustes), P1 = B («Volver al general»), P2 = A («Solo en Consolidadas») y «Sí, lánzalas». Plan `planes/sprint-11/plan-cerrado-ajustes-qa-facturacion-2026-12-10.md`; informe de QA `planes/sprint-11/informe-qa-ajustes-qa-facturacion-2026-12-10.md` (QA-AQ-01 a 15 en PASA). Rama `ac/ajustes-demo-facturacion`: BE `4a1608a4` y `c983427f`; FE `c71392a`, `64e1e88`, `029498a`, `2151570` y `7ec12a5`. Sin migración. Sin fusionar en `develop` ni desplegar: esperan la aprobación del usuario.

**DEC-111 — Segunda QA de Facturación: filtros en la columna en toda tabla, la fila de un grupo con todos sus cobros, requisitos de «Facturar» y la factura de $ 0 sin retenciones** (2026-12-10). Enmienda `DEC-110` en D8 (dónde van los avisos de «Facturar») y D10 (qué reúne la fila expandida de un grupo). Nace de la segunda QA local del usuario sobre la rama `ac/ajustes-demo-facturacion`, antes de fusionarla.
- **Filtros en la columna (D5 a D7), regla para toda tabla:** los filtros van en la fila de filtros de su columna, también en la tabla de un modal o de una fila expandida. Encima de la tabla queda solo lo que no tiene columna (por ejemplo «Usa el modelo», «Solo marcados», el importador que fija la lista de empaque o el depósito que fija Existencias). Quedan fuera los reportes con criterios y «Consultar», y las listas de `DEC-088` (Pendientes, Notificaciones y Trazabilidad). Se aplicó a las 5 tablas que no cumplían: «Cobros» de «Facturar en grupo», «Incluir otros cobros del cliente», los clientes de «Reajuste anual» y «Aplicar tarifa a varios», los artículos de la lista de empaque y las tarifas del cliente («Incluir terminadas» pasa a «Vigencia», con vigentes y programadas por omisión). Con casillas, lo marcado se conserva aunque el filtro lo oculte y el contador lo cuenta; en «Facturar en grupo» también se factura. La tabla que no es `AppDataTable` usa `useColumnFilters` y `mergeVisibleSelection` (`contexto/convenciones-tecnicas.md` §3).
- **La fila de un grupo (D1, `DEF-F11-039`):** si la factura de la fila está en un grupo, la fila expandida lee el detalle de cada cobro no anulado. «Servicios» lleva una tarjeta por operación de cada cobro, «Pagos» lista todos con la columna «Cobro» («Pagado» y «Pendiente» coinciden con la fila), las retenciones se suman y «Anular pago» actúa sobre la factura del cobro. Rige en todas las pestañas de Facturas y en Archivadas. La factura sin grupo y la página de una factura no cambian. Enmienda D10 de `DEC-110`.
- **Requisitos de «Facturar» (D2 y D3):** `AppRequirementList` (PI-32) es el bloque «{título} · k de n» con barra, requisitos con check o en ámbar con «— ir al campo», líneas informativas y la nota «Se habilita cuando todos los requisitos estén completos.». «Nueva salida» lo usa sin cambio visible. «Facturar» (crédito, contado y almacenamiento) lleva «Para facturar · k de n» en el lateral, debajo de «Cancelar»: «Tasa de cambio vigente» (solo con el bloqueo, con «Ir a Tasas de cambio»), «Destinatario», «Fecha de la factura», «N.º SIIGO» (si se pide), «Valores de las líneas mayores que cero» (si hay líneas editables) y «Retenciones menores que el total» (a crédito, con retenciones y total mayor que $ 0). El aviso de $ 0 y el de «contado ya pagada» son líneas informativas. Salen los `Message` repartidos y los textos de error bajo los campos (queda el borde de inválido). «Facturar $ X» queda deshabilitado hasta cumplirlos. Enmienda D8 de `DEC-110`. «Facturar en grupo» no cambia.
- **Factura de $ 0 sin retenciones (D4, `DEF-F11-040`):** con total 0 no hay requisito de retenciones, la sección dice «Una factura de $ 0 no lleva retenciones.» (sus filas se conservan por si el total cambia), el resumen dice «Retenciones $ 0» y el envío lleva `withholdings: []`. La regla R3 sigue para todo total mayor que $ 0. Sin cambios en el backend.

Fuente: el usuario, 2026-12-10, en su segunda QA local de la rama: «Siempre se debe priorizar los filtros por columna, solo si no hay un filtro que cubra por columna queda global», la pregunta por QA-AQ-09, «ponerlas como checks abajo del botón cancelar, guíate de la creación de salidas» y «Sí, las 5». Plan `planes/sprint-11/plan-cerrado-ajustes-segunda-qa-facturacion-2026-12-10.md`; informe de QA `planes/sprint-11/informe-qa-ajustes-segunda-qa-facturacion-2026-12-10.md`. Rama `ac/ajustes-demo-facturacion`: FE `87fe1df`, `46bc6bc`, `861e768` y `e22168a`; el backend sigue en `c983427f`. Sin migración. Sin fusionar en `develop` ni desplegar: esperan la aprobación del usuario.
