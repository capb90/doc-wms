# Plan cerrado — Fase 2 · Ajustes antes de la QA completa: Trazabilidad, Vigilancia, inicios, menú, Facturación y estilos

> **Fecha:** 1 de diciembre de 2026. **Estado:** Aprobado por el usuario el 2026-12-01 («Apruebo con §10»), con las respuestas de su ronda en D1 a D4, su ajuste de la placa en D28 y los cambios al hub de §10, que aplica FE-3 sin volver a preguntar. **Ejecutado y cerrado el 2026-12-01:** las cinco fases están hechas y `f2/ajustes-pre-qa` quedó fusionada en `fase-2` (BE `8265af92`, FE `ff735fc`); los cambios al hub de §10 están aplicados. Sigue la QA completa del usuario sobre `fase-2` (§5).
> **Origen:** pedido del usuario del 2026-12-01, con F01 a F09 ya en `fase-2` y antes de su QA completa. Son nueve ajustes:
>   1. rediseñar Trazabilidad;
>   2. rediseñar Vigilancia (ingreso y salida);
>   3. quitar los tableros de cada módulo y fijar el inicio por rol;
>   4. agrupar los menús de Reportes y Configuración;
>   5. corregir «Al día» de la etapa Levantes y darle un indicador de avance;
>   6. agregar los filtros de fecha, modalidad y cliente en Facturación;
>   7. corregir la alineación del contador y de «Limpiar» en esas barras;
>   8. corregir el color de las filas expandidas;
>   9. poner los botones de Umbrales de alertas dentro de su tarjeta.
>
> Los mockups están en el [lienzo del usuario](https://claude.ai/artifact/QwFB7Da3pdouCCAA95Abvi), páginas «Trazabilidad» y «Vigilancia», copiados en `D/planes/sprint-11/qa-manual/trazabilidad-vigilancia-2026-12-01/`. Las respuestas del usuario a la ronda de este plan están en D1 a D4.
> **Base:** BE `fase-2` `8673713` · FE `fase-2` `c3b65db` · docs `main` `4827d42`. Rama: `f2/ajustes-pre-qa` en BE y en FE.
> **Alcance:** backend y frontend. Hay una migración: la fila sembrada de «Permanencia en planta» en los umbrales (D31).
> **Qué reemplaza:**
> - la Trazabilidad de hoy (`GET reports/traceability`, `TruckStageResolver` y la grilla de camiones);
> - los tableros de Báscula, Bodega y Comercio Exterior;
> - la regla de Levantes de F05 D22 (pendiente solo por la diferencia de peso);
> - PI-29 para Reportes y Configuración (§10).
>
> Donde chocan, gana este plan.
> **Rutas:** relativas a `code_workspace/`. Prefijos:
> - `B/` = `Backend/wms-api/`;
> - `F/` = `Frontend/wms/app/`;
> - `FT/` = `Frontend/wms/test/`;
> - `D/` = `docs/`;
> - `MK/` = `D/planes/sprint-11/qa-manual/trazabilidad-vigilancia-2026-12-01/`;
> - `AN/` = `D/analisis/analisis-recorrido-camion-trazabilidad-2026-12-01.md`: el recorrido del camión y dónde queda cada dato. Está en la copia de trabajo de `docs` sin commit; no es de este plan: no lo commitees.

---

## 0. Instrucciones para el ejecutor

1. **Lecturas mínimas:**
   - los dos `AGENTS.md` de los repos;
   - `D/procesos/flujo-de-trabajo-agentes.md`;
   - `D/contexto/convenciones-tecnicas.md` §3;
   - `D/contexto/patrones-de-interfaz.md` completo, con su lista de revisión §3;
   - este plan completo;
   - para el backend de Trazabilidad, `AN/` §2 y §3;
   - para el frontend, los mockups de `MK/` (su `README.md` dice cómo leerlos).
2. **Cuándo:** con F09 en `fase-2` y antes de la QA completa del usuario. Hay un agente a la vez por repo (M10). El orden y lo que puede ir en paralelo están en §5.
3. **Ramas y git:**
   - `f2/ajustes-pre-qa` en BE y en FE, desde `fase-2`.
   - Al cerrar cada fase, commit y push con el mensaje de §8.
   - Al cerrar la última fase (FE-3), fusión en `fase-2` con `--no-ff` en los dos repos y push.
   - Sin `push --force`. Para borrar archivos, `rm`.
   - En la carpeta compartida no se cambia de rama si otra sesión trabaja en ese repo: la fusión se hace en un worktree temporal del scratchpad.
4. **Una fase por turno** (`AGENTS.md`). Al cerrar cada fase: compuertas (§7), commit, estado en este plan y en la matriz, y reporte.
5. **Líneas citadas:** son de la base. Confírmalas con `grep`. Si el código no coincide, pregunta en un solo mensaje. Si un caso borde choca con una Dn, gana la Dn (`DEC-002`).
6. **Migración:** solo con `dotnet ef … --project Wms.Infrastructure --startup-project Wms.Api`. Se aplica solo en la base local y va en el mismo commit que el código (`DEC-004`, M6).
7. **Verificación en el navegador:**
   - `yarn dev` contra el API local (`.claude/launch.json`), sin sesión simulada.
   - Usuarios: Administrador, Comercio Exterior, Vigilancia, Báscula, Bodega y Facturación.
   - Tema claro y oscuro.
   - Capturas en `D/planes/sprint-11/evidencias-ajustes-pre-qa/apq-*`.
8. **Docs:** otros agentes usan la misma copia de `docs` y su índice de git.
   - Commitea solo tus archivos: `git commit -m … -- <rutas>`.
   - Antes, revisa `git diff --cached --name-only`.
   - Haz `git pull --rebase` antes del push.

---

## 1. Decisiones

### 1.1 Respuestas del usuario (2026-12-01)

- **D1 — Trazabilidad sin las tarjetas de facturación.** Salen las cuatro tarjetas globales que hoy ve el Administrador (`TraceabilityStats`). Con ellas sale `GET billing/dashboard/summary` (`B/Wms.Api/Controllers/v1/BillingController.cs:844`), con su handler y `F/features/billing/composables/useBillingSummary.ts`. Antes de borrarlos, se comprueba con `grep` que nadie más los use.
- **D2 — Vigilancia sin «Deshacer».** Después de registrar un ingreso o una salida queda solo el aviso de éxito. Un ingreso equivocado se sigue corrigiendo como hoy: Báscula corrige el ingreso. No hay comandos nuevos para anular un ingreso ni para revertir una salida.
- **D3 — Los umbrales de permanencia en planta van en Administración › Umbrales de alertas,** como una fila nueva (D31).
- **D4 — «Modalidad» tiene cuatro opciones:** Importación, Exportación, Inspección y Solo báscula. Cada lista muestra solo las que le aplican (D34).
- **Ajuste del usuario después de la ronda (2026-12-01):** en Vigilancia, el formato de la placa no bloquea el ingreso. Se registra la placa del vehículo, nunca la de un remolque o un contenedor. No hay ayudas bajo los campos de placa y motivo (D28).

### 1.2 Lo que fija el pedido

- **D5 — Una rama y una fusión.** Los nueve ajustes van en `f2/ajustes-pre-qa`, en cinco fases (§5). Se fusionan en `fase-2` al cerrar la última. Después viene la QA completa del usuario. `fase-2` pasa a `develop` solo con esa QA (`DEC-081`).
- **D6 — Los mockups mandan en estructura (PI-31).** Trazabilidad sigue `MK/TrazabilidadE.dc.html`, el ingreso sigue `MK/Ingreso.dc.html` y la salida sigue `MK/Salida.dc.html`. Del mockup se toman:
  - el orden, la jerarquía y los textos;
  - la ubicación de los botones.

  Los colores, las fuentes y las medidas son los de la app: componentes, clases y tokens del proyecto, con tema claro y oscuro. Los datos del mockup son de ejemplo. La barra superior y el menú lateral del mockup no se copian: son los de la app.

### 1.3 Trazabilidad (`/`)

- **D7 — La unidad es el camión, en una lista con panel.**
  - Cada fila es un ingreso de Vigilancia (`EntryLog`). Su depósito o depósitos aparecen dentro del expediente, como una sección con sus etapas y un enlace a su detalle (D13).
  - La pantalla usa `AppListDetail`, el componente de Facturación › Pendientes y de Notificaciones, con `layoutFit`: la página no se desplaza; solo se desplazan la lista y el expediente.
  - A la izquierda va la lista de camiones; a la derecha, el expediente del camión elegido.
  - En pantallas angostas funciona como en Pendientes: la lista primero y el expediente con «Volver» (`AppListDetailBack`).
- **D8 — Lista de camiones.**
  - **Búsqueda:** arriba, a todo el ancho de la página, como en el mockup. Tiene el rótulo «Buscar» y el texto de ejemplo «Placa, depósito, tiquete, guía o carta porte». Busca en el servidor.
  - **Rango:** botones segmentados «Hoy» y «Últimos 30 días», cada uno con su contador. El rango se cuenta por la fecha de ingreso en hora de Colombia. Por omisión, «Hoy».
  - **Rango con búsqueda:** si hay texto en la búsqueda, aparece un tercer botón, «Todo el historial». Se conserva CHG-81: la búsqueda de la barra superior (`F/components/layout/AppTopbar.vue:32`) abre `/?plate=` con ese rango.
  - **Tipo:** chips «Todos», «Descargue», «Cargue» y «Solo pesaje». Los camiones «Sin clasificar» salen solo con «Todos».
  - **Fila:**
    - la placa en `VehiclePlateTag` (PI-06);
    - cuándo ingresó: «Hoy 06:58», o «18/11 07:30» si no es de hoy;
    - el tipo;
    - el estado ahora (D11), en un `Tag` con su tono (PI-07).

    La fila elegida se marca como en Pendientes.
  - **Orden:** el ingreso más reciente primero. La lista se pagina con desplazamiento infinito (`useInfiniteList`).
  - **Sin filas:** «Sin camiones con ese filtro.».
- **D9 — Tipo del camión.** Lo calcula el backend y se evalúa en este orden; vale el primero que se cumpla:
  1. **Cargue:** el camión se lleva una salida de mercancía (`GoodsExit`). La salida se encuentra por su servicio de salida (`ServiceRecord.GoodsExitId`), por su ciclo de báscula, o por la placa (`GoodsExit.VehicleId`) mientras el ingreso está abierto, entre el ingreso y la salida o ahora.
  2. **Solo pesaje:** su servicio es de la modalidad `OTH001`.
  3. **Descargue:** trae al menos una entrada de depósito: un `WarehouseStorageEntry` con su `EntryLogId`, también la de la recepción directa.
  4. **Sin clasificar:** no se cumple nada de lo anterior. Vigilancia lo registró y nadie lo ha atendido.

  Rótulos del encabezado: «Descargue · genera depósito», «Cargue · salida de mercancía», «Solo pesaje» y «Sin clasificar». El camino de cada dato en el modelo está en `AN/` §3.
- **D10 — Recorrido.** Es la franja de pasos del encabezado. Cada paso tiene un estado (`Done`, `Current`, `Warn`, `Crit` o `Todo`) y una línea corta.

  | Tipo | Pasos |
  | --- | --- |
  | Descargue | Ingreso · Báscula · Bodega · Salida. Báscula no aparece si la entrada no pasó por báscula (recepción directa) |
  | Cargue | Ingreso · Báscula (solo si la salida es por depósito o consolidada) · Cargue (salida por depósito o consolidada) o Salida de patio (por tiquete o global) · Salida |
  | Solo pesaje y Sin clasificar | Ingreso · Báscula · Salida |

  | Paso | Estado y línea |
  | --- | --- |
  | Ingreso | Siempre `Done`, con la hora |
  | Báscula | Según el estado de la cola (`WeighbridgeEntryStateResolver`): Completado → `Done` «Completado»; Sin iniciar → `Current` «Sin iniciar»; Por cobrar → `Current` «Por cobrar»; Por pesar → `Warn` «Por pesar»; Por repesar → `Warn` «Falta repesaje» |
  | Bodega | `Done` «Recibida {hh:mm}» si todas sus entradas están recibidas. Si no, según el peor reloj de sus recepciones pendientes: sin color → `Current` «Pendiente»; amarillo → `Warn` «En alerta»; rojo → `Crit` «Atrasada» |
  | Cargue o Salida de patio | `Done` con la hora (`LoadedAt` o `YardExitAt`). Si la salida está en Borrador → `Warn` «Sin confirmar». Si no, según el reloj de la salida: `Current` «Pendiente», `Warn` «En alerta» o `Crit` «Atrasado» |
  | Salida | `Done` con la hora si salió; `Current` «Lista» si los pasos anteriores están en `Done`; si no, `Todo` «Pendiente» |

  Una entrada, un servicio o un ciclo anulado no cuenta. Si el camión no tiene nada vigente, el estado ahora es «Anulado» (D11).
- **D11 — Estado ahora.** Hay uno por camión: el paso pendiente de peor tono (`Crit`, luego `Warn`, luego `Current`). Si hay empate, gana el primero del recorrido.

  | Situación | Estado ahora | Tono | Línea «desde» |
  | --- | --- | --- | --- |
  | Salió | «Salió {hh:mm}», o «Salió {dd/MM hh:mm}» si no fue hoy | `secondary` | «{duración} en planta» |
  | Nada vigente | «Anulado» | `secondary` | — |
  | Báscula, Sin iniciar | «En portería» | `info` | «Esperando que Báscula lo atienda · {t}» |
  | Báscula, Por pesar | «Por pesar» | `warn` | «Sin pesar desde hace {t}» |
  | Báscula, Por cobrar | «Por cobrar» | `info` | «Pesado a las {hh:mm} · {t}» |
  | Báscula, Por repesar | «Esperando repesaje» | `warn` | «Desde el primer peso ({hh:mm}) · {t}» |
  | Bodega pendiente | «Recepción pendiente» (`info` sin color, `warn` en amarillo) o «Recepción atrasada» (`danger` en rojo) | según el reloj | «Sin recibir desde hace {t}» |
  | Cargue o salida de patio pendiente | «Cargue pendiente» o «Salida de patio pendiente», con el tono del reloj; con la salida en Borrador, «Salida sin confirmar» `warn` | según el reloj | «Desde la guía · {t}» |
  | Sin pasos pendientes y en planta | «Listo para salir» | `success` | «Esperando que Vigilancia registre la salida · {t}» |

  `{t}` es una duración corta: «7 m», «2 h 05 m», «3 d 4 h».
- **D12 — Encabezado del expediente.** Lleva:
  - el rótulo pequeño «Expediente del camión»;
  - la placa (`VehiclePlateTag`, grande) y el rótulo del tipo;
  - una línea de resumen, por ejemplo «Ingresó hoy 06:58 · 4 h 12 m en planta · depósito 2026BA0041 · CP-118». Si el camión ya salió: «… · salió 13:40». En un cargue, la salida y su depósito; en un solo pesaje, «solo pesaje, no crea depósito»;
  - a la derecha, el recuadro «Estado ahora» con su tono y su línea «desde»;
  - debajo, el recorrido (D10).
- **D13 — Secciones del expediente.** Van en este orden y solo las que aplican. Cada sección es una tarjeta de la columna del expediente, sin anidar (PI-16), con:
  - un ícono, el título, una línea pequeña y su estado a la derecha, en un `Tag`;
  - pares rótulo y valor en una rejilla (`dl`);
  - tablas compactas como las de la expansión de Importación (`DepositListExpansion`, PI-32);
  - una nota de una línea si hace falta (PI-20).

  Un valor que falta y es necesario se muestra «Sin asignar» o «Pendiente», en tono de advertencia.

  1. **Ingreso.** Línea: «Vigilancia · {fecha hora}»; estado: «Registrado». Datos: fecha y hora, conductor («Sin asignar» si no hay), documento del conductor, transportadora, motivo y observaciones.
  2. **Documento y mercancía.** Va una por documento, es decir, por servicio de ingreso. Línea: «Registrado en báscula · {hh:mm}»; estado: el tipo de depósito. Datos: carta porte, modalidad, cliente, agencia de aduanas y manifiesto DIAN. Tabla «Mercancía declarada»: producto, embalaje, cantidad y peso declarado.
  3. **Báscula.** En un descargue va una por entrada pesada, porque cada documento tiene sus pesos y su tiquete (`WarehouseStorageEntry`); en un cargue y en un solo pesaje, una por ciclo. Línea: «Tiquete {n}»; estado: el de la cola.
     - Datos: primer peso con su hora, segundo peso (tara) con su hora, neto, peso del manifiesto, diferencia (kg y %), cobro (contado pagado, pendiente por facturar o sin cobro) y operario.
     - En Solo pesaje: peso, tercero, tiquete y cobro.
     - Si falta el segundo pesaje, la nota «Falta el segundo pesaje para calcular el neto y la diferencia con el manifiesto.».
  4. **Bodega.**
     - En un descargue, «Bodega · recepción»: va una por entrada, con la línea «Reloj desde el primer peso ({hh:mm})». Datos: estado, tiempo en bodega con el tono del reloj, cantidad contada frente a la declarada, ubicación, cuadrilla, fotos y firma, y montacargas (duración y cobro).
     - En un cargue, «Bodega · cargue» o «Bodega · salida de patio», con la línea «Desde la guía ({hh:mm})». Datos: estado, ubicación de origen, cuadrilla y montacargas.
  5. **Salida de mercancía** (cargue). Va una por salida. Línea: «Creada por Comercio Exterior · {hh:mm}»; estado: el de la salida. Datos:
     - tipo de salida, guía, depósito o depósitos de origen con su estado aduanero, y cliente;
     - «Le falta» (de `ExitMissing`) y el reloj desde la guía.

     Tabla «Mercancía a cargar»: producto, embalaje, cantidad y peso estimado.
  6. **Depósito {número}** (descargue). Va uno por depósito. Línea: «Creado por este camión · {fecha}» o «Lo abrió este camión · recibió {n} camiones»; estado: el del depósito.
     - Una franja compacta con las etapas del detalle del depósito: los mismos nombres, tonos y textos de `F/features/foreign-trade/utils/deposit-stages.ts`, con la regla nueva de Levantes (D38).
     - Datos: estado en el sistema, estado aduanero, fecha de ingreso, cliente y otros camiones (sus placas).
     - Tablas «Amparados y saldos» (producto, amparado, ingresado, saldo y reservado), «Levantes» (número, fecha, cantidad y valor en aduana) y «Salidas» (guía, fecha, tipo, cantidad y estado). Cada tabla va solo si tiene filas.
     - El enlace «Ver depósito» lleva a su detalle.
  7. **Salida del camión** (si salió). Datos: hora de salida y tiempo total en planta.
  8. **Facturas** (solo Administración, D16). Línea: «Cobros de este camión y de su depósito»; estado: un resumen, por ejemplo «2 · 1 en borrador». Tabla: número, concepto, fecha, valor y estado, con los rótulos de F08. Entran los cobros de báscula, montacargas, guía de salida y almacenamiento de sus depósitos *(enmendado por `DEC-121`, 2026-12-16: en una factura consolidada, el valor es la suma de las líneas de las operaciones del camión y el concepto nombra sus servicios en esa factura, separados por coma)*. Sin filas: «Sin facturas».
- **D14 — En vivo.** La lista y el expediente abierto se refrescan cada 30 segundos. En la barra de la lista se muestra «Actualizado hace …», con el spinner mientras consulta, como hoy (`F/pages/index.vue:17-62`).
- **D15 — URL.** `/` lee y escribe:
  - `?range=`: `today`, `last30` o `all`;
  - `?kind=`: `unloading`, `loading` o `weighing-only`;
  - `?q=`, la búsqueda;
  - `?id=`, el `EntryLog` elegido.

  `?plate=`, de la barra superior, se reescribe a `?q={placa}&range=all`.
- **D16 — Roles.** Administración y Comercio Exterior, como hoy, y es la pantalla de inicio de los dos (D20). La sección Facturas es solo para Administración: Comercio Exterior no ve facturación hoy, y así no gana ni pierde funciones (`DEC-005`). El backend no la envía a otros roles.
- **D17 — Enlaces.**
  - El depósito lleva a su detalle (`/foreign-trade/{imports|exports|inspections}/{id}`).
  - La salida lleva a su página en Comercio Exterior.
  - La factura lleva a `/billing/invoices/{id}`, solo para Administración.
  - La placa no enlaza.
- **D18 — Lo que se retira.**
  - Frontend: `TraceabilityStats`, `TruckGrid`, `TruckDetailSidebar`, `TruckStageBadge` y `DateFilterSelector`; también `useTraceabilityDashboard`, lo que quede sin uso de `traceability-service.ts`, `types/` y `utils/date-filter.ts`, y sus pruebas.
  - Backend: `GET reports/traceability` (`B/Wms.Api/Controllers/v1/ReportController.cs:36`) y la carpeta `B/Wms.Application/Reports/Queries/GetTraceabilityDashboard/`, con sus pruebas. Con D1, también `GET billing/dashboard/summary`.
- **D19 — Estilo.** Se usan los componentes y tokens de la app (PI-31, PI-32): `AppListDetail` y sus filas como en Notificaciones y Pendientes, y `Tag` con estas equivalencias de tono:

  | Tono del mockup | Severidad del `Tag` |
  | --- | --- |
  | ok | `success` |
  | warn | `warn` |
  | crit | `danger` |
  | info | `info` |
  | muted | `secondary` |

  Los pasos del recorrido usan el estilo del indicador de etapas del depósito (`DepositStageStepper`), en compacto.

### 1.4 Inicios, tableros y menú

- **D20 — Inicio por rol** (`F/utils/role-routes.ts:2-9`).

  | Rol | Inicio |
  | --- | --- |
  | Admin | `/` (Trazabilidad) |
  | ForeignTrade | `/` (Trazabilidad) |
  | Receiving | `/operations/entries` |
  | Scale | `/operations/weighbridge` |
  | Warehouse | `/warehouse/receptions` |
  | Billing | `/billing` |

  Se actualizan `FT/unit/utils/role-routes.spec.ts:16` y `:26`.
- **D21 — Salen los tableros de Báscula, Bodega y Comercio Exterior.**
  - Sus páginas pasan a redirigir, con el patrón de `F/pages/billing/deposits/index.vue` (`definePageMeta({ redirect })`):
    - `/operations/weighbridge/dashboard` → `/operations/weighbridge`;
    - `/warehouse` → `/warehouse/receptions`;
    - `/foreign-trade` → `/`.
  - Se borra lo que quede sin uso en el frontend: `useWeighbridgeDashboard`, el `getDashboard` de `F/features/weighbridge/services/weighbridge-service.ts:20`, `IWeighbridgeDashboard` de `types/queue.ts:131`, `useForeignTradeDashboard` y `AbandonmentSummaryAlert`.
  - Se borra lo que quede sin uso en el backend: `GET weighbridge/dashboard` (`B/Wms.Api/Controllers/v1/WeighbridgeController.cs:629`), `Weighbridge/Queries/GetWeighbridgeDashboard/`, `WeighbridgeDashboardDto` y `WeighbridgeDashboardCounts`, con sus pruebas.
  - Facturación y Vigilancia ya no tienen tablero.
  - Las tres rutas salen de `FT/unit/guards/list-pattern-routes.ts:88-90`.
- **D22 — Menú de los inicios** (`F/components/layout/menu-model.ts`).
  - Salen los tres ítems «Dashboard» (líneas 60, 74 y 105).
  - La sección «Dashboards» (línea 37) pasa a llamarse «Trazabilidad», con su ítem «Trazabilidad» (`/`).
- **D23 — Migas.** «Comercio Exterior» y «Bodega» quedan sin enlace, porque ya no hay página del módulo. Cambian las páginas que hoy enlazan `/foreign-trade` o `/warehouse` y `depositBreadcrumb` (`deposit-stages.ts:87`).
- **D24 — Reportes en cuatro grupos**, en este orden. Cada reporte conserva su ruta y sus roles.

  | Grupo | Ícono | Reportes |
  | --- | --- | --- |
  | «Báscula y Bodega» | `fa-scale-balanced` | Reporte de báscula · Inventario general |
  | «Ingresos y salidas» | `fa-right-left` | Diario de ingresos · Diario de salidas · Ingresos por producto · Ingresos por agencia · Movimientos por depósito |
  | «Aduana» | `fa-landmark` | Inventario nacionalizado · Póliza · Mercancía en abandono · Salidas a destino de abandono |
  | «Facturación» | `fa-file-invoice-dollar` | Cobros por servicio · Facturación por CPI · Facturación anual |
- **D25 — Configuración en cuatro grupos**, en este orden. Cada ítem conserva su ruta y sus roles.

  | Grupo | Ícono | Ítems |
  | --- | --- | --- |
  | «Terceros y transporte» | `fa-address-book` | Terceros · Conductores · Vehículos · Ciudades |
  | «Mercancía» | `fa-box-open` | Productos · Tipos de mercancía · Tipos de embalaje · Tipos de unidad de carga |
  | «Operación» | `fa-screwdriver-wrench` | Servicios · Motivos de ingreso · Ubicaciones · Cuadrillas |
  | «Generales» | `fa-toggle-on` | Prefijos · Tasas de cambio · Parámetros |
- **D26 — Un grupo con un solo ítem visible no se muestra como grupo.** Si para los roles del usuario un grupo queda con un solo ítem, ese ítem sube a la sección (`filterMenuByRoles`, `menu-model.ts:234`). Por ejemplo, Báscula ve «Reportes › Reporte de báscula» y Bodega ve «Reportes › Inventario general». Las pruebas del menú cubren el caso.
- **D27 — Excepción a PI-29.** El usuario pidió los grupos de Reportes y Configuración; PI-29 se ajusta en §10.

### 1.5 Vigilancia y umbrales

- **D28 — Ingreso (`/operations/entries`).** La página tiene dos columnas, como `MK/Ingreso.dc.html`.
  - **Tarjeta «Registrar ingreso».** El encabezado lleva el título, la línea «Placa y motivo son obligatorios; las observaciones, opcionales.» y los atajos `Enter` (registrar) y `Esc` (limpiar) en `kbd`.
  - **Placa** (ajustado por el usuario el 2026-12-01). Es la placa del vehículo: en Vigilancia no se registran remolques ni contenedores. **El formato no bloquea el ingreso.**
    - Mientras se escribe, la placa se normaliza: mayúsculas, sin espacios y solo letras, números y guiones, hasta 20 caracteres (`normalizePlate` y el límite de `PlateNormalizer`). No hay validación de formato ni mensaje de formato.
    - **Sin ayudas bajo el campo:** no van la línea de formatos, «Vehículo conocido», «Vehículo nuevo» ni «Formato no reconocido» del mockup.
    - **Lo único que va bajo el campo** es la alerta del ingreso abierto (C-APQ-12), porque un vehículo no puede tener dos ingresos abiertos. Dice «{placa} ya está en planta desde {fecha hora} ({duración}). No se puede abrir otro ingreso.», con el enlace «Registrar su salida →» a `/operations/entries/exits?plate={placa}`. Con la alerta, «Registrar ingreso» queda deshabilitado.
  - **Motivo.** Es un selector con búsqueda sobre los motivos activos del catálogo (Administración › Motivos de ingreso), con ↑, ↓ y `Enter`. El motivo del último ingreso que registró el usuario en esta visita a la página lleva la etiqueta «Último usado» en su opción. Sin línea de ayuda bajo el campo.
  - **Observaciones.** Opcionales, en dos líneas.
  - **Botones.** «Limpiar» y «Registrar ingreso». «Registrar ingreso» se habilita con una placa de 3 caracteres o más, sin ingreso abierto, y con un motivo. El mínimo de 3 es el de `PlateNormalizer`; no lleva mensaje.
  - **Al registrar:**
    - se crea el vehículo si no existe, como hoy;
    - aparece arriba de la tarjeta el aviso de éxito «{placa} ingresó a las {hh:mm} · {motivo}», sin «Deshacer» (D2);
    - el formulario se limpia y el foco vuelve a la placa.
  - **Columna derecha:**
    - Tarjeta «En planta ahora». Lleva el total y el enlace «Ver todos →», que va a Salida. Debajo, una barra con los tres niveles (D31) y su leyenda: «Normal {n}», «≥ {amarillo} d {n}» y «≥ {rojo} d {n}». Sin umbrales, solo el total.
    - Tarjeta «Movimientos de hoy». Muestra los ingresos de hoy de todos los usuarios, el más reciente primero, con placa, motivo y hora, desde `GET entry-logs` con su filtro de fecha. Sin filas: «Aún no hay ingresos hoy.».
  - **Código muerto que sale.** Sale la rama de datos adicionales del vehículo y del conductor (`showFullEntryData`, `F/pages/operations/entries/index.vue:43-56` y `:208-240`): ningún control de la página la abre.
- **D29 — Salida (`/operations/entries/exits`).** Es una tabla, como `MK/Salida.dc.html`. Usa `AppDataTable` con `mode="client"` sobre C-APQ-11, con los filtros en la columna (PI-01, PI-03).

  | Columna | Contenido | Filtro u orden |
  | --- | --- | --- |
  | Placa | `VehiclePlateTag` | Filtro de texto, normalizado como la placa del ingreso (D28), sin validar el formato; `?plate=` lo precarga |
  | Ingreso | Fecha y hora, en dos líneas | Ordenable; por omisión, el más reciente primero |
  | En planta | La duración («11 d 20 h», «3 h 10 m») en un `Tag` con el tono de su nivel (D31) | Filtro de lista: «Todos ({n})», «≥ {amarillo} d ({n})», «≥ {rojo} d ({n})» |
  | Motivo | El motivo, y debajo «Obs.: …» pequeño y atenuado (PI-05) | Filtro de lista con los motivos |
  | Acción | «Registrar salida», con borde y `small` | — |

  - **Registrar salida.** Al pulsar el botón, la fila se resalta y el botón cambia por «Cancelar» y «Confirmar salida» (primario), en la misma fila y sin modal. Hoy se usa `useAppConfirm`; ese modal sale.
  - **Teclado.** En el filtro de placa, `Enter` con una sola fila pide la confirmación, y un segundo `Enter` la registra. `Esc` cancela la confirmación, o limpia el filtro si no hay confirmación.
  - **Sin filas por la placa:** «{placa} no tiene un ingreso abierto», con la línea «Verifica la placa o registra su ingreso si el camión está en la portería.» y el enlace «Registrar ingreso →» a `/operations/entries?plate={placa}`. El ingreso lee `?plate=` y lo precarga.
  - **Sin filas por otros filtros:** «Sin camiones con estos filtros.».
  - **Pie:** «Mostrando {n} de {N}».
  - **Al registrar:** aviso de éxito «{placa} salió a las {hh:mm} · estuvo {duración} en planta», sin «Deshacer» (D2). La lista y el contador del menú se refrescan.
  - **Refresco:** la lista se refresca cada 60 segundos.
- **D30 — Contador en el menú.** «Vigilancia › Salida» lleva el número de camiones en planta, con `badgeKey: "inPlant"` en `AppMenuBadge`, como «Pendientes» de Facturación. Comparte la consulta de C-APQ-11 con las dos páginas.
- **D31 — Permanencia en planta (D3).**
  - **Dato:** `WatchedRecord.InPlant`, con una fila sembrada sin valores. La siembra es por `HasData`, con su migración, junto a las tres que ya existen.
  - **En Administración › Umbrales de alertas:** se llama «Permanencia en planta»; alcance: «Camiones con ingreso abierto»; cuenta desde: «El ingreso en Vigilancia».
  - **Valores:** se digitan en días, de 1 a 90, y se guardan en minutos (días × 1.440). `AlertThresholdRules` valida el rango y que el rojo sea mayor que el amarillo, como en las demás filas.
  - **Nivel:** si el tiempo en planta llega al rojo, es rojo; si llega al amarillo, es amarillo; si no, sin color.
  - **Sin avisos:** no genera notificaciones ni relojes de Bodega. `WarehouseDelayAlertService` sigue procesando solo Reception, Loading y YardExit; se confirma con una prueba.
  - **Sin valores:** no hay colores en Vigilancia, la barra de «En planta ahora» no se muestra y el filtro «En planta» queda solo con «Todos».
- **D32 — Umbrales de alertas: los botones dentro de la tarjeta.** «Descartar cambios» y «Guardar» pasan al encabezado de la tarjeta de la tabla, a la derecha y encima de la tabla (PI-16). Salen de la barra que hoy está fuera de la tarjeta (`F/pages/admin/alert-thresholds/index.vue` en la base).

### 1.6 Facturación

- **D33 — Tres filtros nuevos en las dos listas.** Se agregan en Pendientes (`PendingListFilters`, con sus dos pestañas) y en Facturas (`InvoiceListFilters`, con sus cuatro pestañas).
  - **«Fecha»:** rango desde–hasta. Es un modo nuevo `date-range` de `AppFilterChip`, con un `DatePicker` de rango dentro del chip. El modelo es `[desde, hasta]` en `YYYY-MM-DD`; `[]` significa todas. El chip dice «Fecha: 01/12/2026 – 05/12/2026», «Fecha: desde 01/12/2026» o «Fecha: hasta 05/12/2026».
  - **«Modalidad»:** varias opciones (D34).
  - **«Cliente»:** texto, nombre o NIT. Es independiente de «Destinatario» y de «Facturar a».

  Orden de la barra:
  - Facturas: búsqueda · Estado · Fecha · Modalidad · Cliente · Destinatario · Vencimiento · Orden.
  - Pendientes: búsqueda · Motivo · Fecha · Modalidad · Cliente · Facturar a · Orden.

  Los filtros nuevos entran en `hasInvoiceListFilters` y su par de Pendientes, y viajan en la consulta (`invoiceListQuery` y su par). Los contadores de las pestañas no cambian: siguen siendo globales.
- **D34 — Qué fecha y qué modalidades usa cada lista.**

  | Lista | Fecha | Modalidades | Cliente |
  | --- | --- | --- | --- |
  | Pendientes › Depósitos por facturar | Inicio del período abierto más antiguo (el de «Días») | Importación, Exportación, Inspección | Cliente del depósito |
  | Pendientes › Otros servicios | La fecha de la fila (`Date`) | Las cuatro | Cliente del servicio o de su depósito |
  | Facturas › Báscula | Fecha del pesaje | Las cuatro | Cliente del servicio |
  | Facturas › Guías de salida | Emisión de la guía | Importación, Exportación | Cliente del depósito de la salida |
  | Facturas › Montacargas | Fecha de uso | Las cuatro | Cliente del servicio |
  | Facturas › Almacenamiento | Inicio del período | Importación, Exportación, Inspección | Cliente del depósito (`DepositCustomer`) |

  Una modalidad se asigna por el código de la modalidad del servicio: `IMP…` es Importación, `EXP…` es Exportación, `INSP…` es Inspección y `OTH…` es Solo báscula. Para eso se reutiliza `DepositStageRules.ModalityOf` o se crea un par para `OTH`. Si al implementar una lista no tiene cómo saber su modalidad o su cliente (por ejemplo, un montacargas sin servicio), esa fila no cumple el filtro. Se menciona en el reporte.
- **D35 — Contador y «Limpiar» a la derecha.** En las dos barras (`PendingListFilters.vue:79-80` e `InvoiceListFilters.vue:63-64`):
  - «{n} resultados» y «Limpiar» van al extremo derecho (`margin-left: auto`), centrados en vertical con los chips. Hoy salen descuadrados (captura del usuario).
  - «Limpiar» pasa a `Button` con borde (`outlined`, `severity="secondary"`, `size="small"`) y el ícono `pi pi-filter-slash`.

  Se conservan sus `data-testid`. Es una regla de PI-32: las barras de lista con panel se ven iguales (§10).

### 1.7 Levantes del depósito

- **D36 — «Al día» solo con el 100 % de levantes.** La etapa Levantes de un depósito de importación queda pendiente si alguna mercancía no está nacionalizada por completo (estado «Sin levante» o «Parcial») o si hay diferencia de peso. Hoy queda pendiente solo por la diferencia de peso: `DepositStageRules.cs:127`.
  - **Regla:** en `DepositStageInput` entra `ReleasePercent`, que es la cantidad con levante sobre la cantidad ingresada, en todas las mercancías del depósito, como `totals.percent` de `DepositReleasesStage.vue:92-102`. La regla queda `Releases => ReleasePercent < 100 || HasWeightDifference`.
  - **Cerrado y Anulado:** no cambian, no se marca nada.
  - **Borrador:** sin levantes, queda pendiente.
- **D37 — Textos de Levantes pendiente.** El tono es amarillo (`warn`), como hoy. El texto del indicador y del encabezado de la etapa sale de `releasesReason` (C-APQ-09), en `stageCaption` (`deposit-stages.ts:57-60`):

  | Motivo | Texto |
  | --- | --- |
  | `NoReleases` | «Sin levantes» |
  | `Partial` | «Levantes parciales» |
  | `WeightDifference` | «Diferencia de peso» |
- **D38 — Efecto en otras pantallas.** Las listas que muestran las etapas pendientes del depósito (lista de depósitos, tickets de ingreso, depósitos de Facturación) verán Levantes pendiente en las importaciones que no estén nacionalizadas del todo. Es lo que se pide.
  - **Si algún código decide algo con `PendingStages`** (no solo lo muestra), como `GetEligibleDepositsQuery`, el ejecutor se detiene y pregunta antes de cambiar la regla. Este plan no cambia ninguna regla de negocio, solo el indicador.
- **D39 — Indicador de avance.** En la tarjeta de la etapa Levantes (`DepositStageCard`), en el extremo derecho del encabezado y después de sus botones, va un anillo de progreso:
  - **Componente:** nuevo, `F/components/app/AppProgressRing.vue`. Es un SVG de 44 px con el porcentaje en el centro. La pista es `--p-content-border-color` y el arco es el color primario, verde (`--p-green-500`) al 100 %.
  - **Accesibilidad:** `role="img"` con el rótulo «Levantes: {p} % nacionalizado».
  - **Porcentaje:** el mismo de la etapa (D36).
  - **Dónde no va:** en la vista compacta de Levantes (`ReleaseDepositExpansion`) ni en el indicador de etapas.

### 1.8 Tablas expandibles

- **D40 — Las filas no cambian de color al expandir.** En `/rates/agreements` y `/foreign-trade/releases` se cumple lo de la tabla de referencia, `/foreign-trade/imports` con `DepositListExpansion`:
  - al expandir una fila, ni ella ni las de abajo cambian de fondo;
  - las tablas internas de la expansión van sin fondo en sus filas (sin rayas), en tamaño `small`.
  - **Dónde se corrige:** en un solo lugar compartido (`AppDataTable`, con sus estilos de `expandable`), para que valga en toda tabla expandible.
  - **Diagnóstico:** el ejecutor reproduce el defecto en el navegador y busca la causa (rayas por `nth-child` que cuentan la fila de la expansión, o estilos de la tabla interna) antes de corregir.
  - **Sin retroceso:** capturas antes y después, en tema claro y oscuro, de `/foreign-trade/imports`, `/foreign-trade/exits` (también expandible), `/rates/agreements`, `/foreign-trade/releases` y una tabla no expandible (`/admin/users`). Solo cambian las dos tablas con el defecto.

---

## 2. Contrato

Todas las rutas van bajo `/api/v1`. Las fechas viajan en ISO, con zona horaria; los días, en `YYYY-MM-DD`. Los textos vienen listos para mostrar solo donde se indica. Lo demás son códigos que el frontend traduce.

| ID | Método y ruta | Roles | Qué hace |
| --- | --- | --- | --- |
| C-APQ-01 | `GET traceability/trucks` | Admin, ForeignTrade | Lista de camiones (D8) |
| C-APQ-02 | `GET traceability/trucks/{entryLogId}` | Admin, ForeignTrade | Expediente (D10 a D13) |
| C-APQ-03 | `GET billing/invoices/weighbridge` (C-F08-01) | Como hoy | + `customer` y `modalityType` |
| C-APQ-04 | `GET billing/invoices/exit-guides` (C-F08-02) | Como hoy | + `customer` y `modalityType` |
| C-APQ-05 | `GET billing/invoices/forklift` (C-F08-03) | Como hoy | + `customer` y `modalityType` |
| C-APQ-06 | `GET billing/invoices/storage` (C-F08-04) | Como hoy | + `modalityType` (el cliente ya es `depositCustomer`) |
| C-APQ-07 | `GET billing/pending-deposits` | Como hoy | + `modalityType`, `periodFrom` y `periodTo` (el cliente ya es `customer`) |
| C-APQ-08 | `GET billing/pending/other-services` | Como hoy | + `customer` y `modalityType` (la fecha ya es `dateFrom` y `dateTo`) |
| C-APQ-09 | Detalle y listas del depósito (C-F05-05 y C-F05-01) | Como hoy | `releaseProgress` y `releasesReason`; nueva regla de Levantes |
| C-APQ-10 | `GET` y `PUT` de los umbrales de alertas (F04) | Como hoy | Fila `InPlant` |
| C-APQ-11 | `GET entry-logs/in-plant` | Admin, Receiving | Camiones en planta con su nivel |
| C-APQ-12 | `GET entry-logs/plate-check?plate=` | Admin, Receiving | Si la placa tiene un ingreso abierto |
| — | `GET reports/traceability`, `GET billing/dashboard/summary`, `GET weighbridge/dashboard` | — | Salen (D18, D1, D21) |

Las rutas de C-APQ-03 a C-APQ-08 son las de hoy. El ejecutor las confirma en `BillingController` y solo agrega los parámetros.

**C-APQ-01 — consulta:**
- `range`: `today` (por omisión), `last30` o `all`; `all` exige `search`, si no responde 400;
- `kind`: `unloading`, `loading` o `weighingOnly`; sin él, todos;
- `search`: placa, número de depósito, tiquete, guía o carta porte; `ILIKE` sin tildes, como `ListFilters`;
- `pageIndex` y `pageSize`.

**C-APQ-01 — respuesta:**

```jsonc
{
  "data": [{
    "entryLogId": "guid", "plate": "XYZ987", "entryAt": "…", "departureAt": null,
    "kind": "Unloading",                       // Unloading | Loading | WeighingOnly | Unclassified
    "status": { "code": "ReceptionLate", "label": "Recepción atrasada", "tone": "danger", "since": "Sin recibir desde hace 3 h 50 m" }
  }],
  "totalRecords": 12, "pageIndex": 1, "pageSize": 30,
  "counts": { "today": 9, "last30": 214 }      // con kind y search aplicados; sin el rango
}
```

`status.label` y `status.since` vienen listos (D11). `tone` es `success`, `info`, `warn`, `danger` o `secondary`.

**C-APQ-02 — respuesta:**

```jsonc
{
  "entryLogId": "guid", "plate": "…", "kind": "Unloading", "entryAt": "…", "departureAt": null, "minutesInPlant": 252,
  "summary": "Ingresó hoy 06:58 · 4 h 12 m en planta · depósito 2026BA0041 · CP-118",
  "status": { /* como C-APQ-01 */ },
  "journey": [{ "step": "Ingreso", "state": "Done", "caption": "06:58" }],   // D10
  "entry": { "at": "…", "driverName": null, "driverDocument": null, "carrierName": null, "reason": "…", "observations": null },
  "documents": [{ "serviceRecordId": "guid", "at": "…", "depositType": "Import", "cartaPorte": "CP-118", "modality": "Importación (IMP001)",
                  "customer": null, "customsAgency": null, "dianManifest": null,
                  "goods": [{ "product": "…", "packaging": "…", "quantity": 600, "declaredWeight": 30000 }] }],
  "weighings": [{ "source": "Entry", "id": "guid", "ticketNumber": "2026T00118", "state": "PendingReweigh",   // source: Entry (descargue) | Cycle (cargue y solo pesaje)
                  "firstWeight": 45180, "firstAt": "…", "secondWeight": null, "secondAt": null, "netWeight": null,
                  "manifestWeight": 30000, "difference": null, "differencePercent": null,
                  "charge": { "mode": "Cash", "invoiceNumber": null, "status": "Paid" }, "operatorName": "…", "thirdParty": null }],
  "warehouse": [{ "kind": "Reception", "entryId": "guid", "state": "Pending", "clockLevel": "Red", "startedAt": "…", "minutes": 230,
                  "countedQuantity": null, "declaredQuantity": 600, "location": null, "crew": null,
                  "photos": 0, "signed": false, "forklift": null }],   // kind: Reception | Loading | YardExit
  "goodsExits": [{ "exitId": "guid", "type": "ByDeposit", "status": "Confirmed", "guideNumber": "2026S00031", "createdAt": "…",
                   "originDeposits": [{ "id": "guid", "number": "2026BA0035", "customsStatus": "Nationalized", "modality": "Import" }],
                   "customer": "…", "missing": ["Loading", "Weighing"], "clockLevel": "Yellow", "minutes": 118,
                   "goods": [{ "product": "…", "packaging": "…", "quantity": 247, "estimatedWeight": 12350 }] }],
  "deposits": [{ "id": "guid", "number": "2026BA0041", "modality": "Import", "status": "Draft", "customsStatus": "NotNationalized",
                 "entryDate": "…", "customer": null, "openedByThisTruck": true, "trucks": ["XYZ987"],
                 "stages": ["Entries", "MainData", "Warehouse", "Coverage", "Releases", "Exits"],
                 "pendingStages": ["Warehouse", "Releases"], "warehouseLevel": "Red", "releasesReason": "NoReleases",
                 "products": [{ "product": "…", "covered": null, "entered": 600, "balance": 600, "reserved": 0, "unit": "bultos" }],
                 "releases": [{ "number": "LEV-0031", "date": "…", "quantity": 618, "customsValueUsd": 12400 }],
                 "exits": [{ "guideNumber": "…", "date": "…", "type": "ByDeposit", "quantity": 371, "status": "Completed", "plate": "GHI321" }] }],
  "invoices": null   // solo Admin (D16): [{ "id": "guid", "number": "FV-0242", "concept": "Pesaje en báscula", "date": "…", "total": 45000, "status": "Paid" }]
}
```

- **Arreglos vacíos:** si el tipo no lleva una sección, su arreglo va vacío.
- **Sin el camión:** si no existe, 404.
- **Precisión:** los pesos van en kg y las cantidades en la unidad de su producto, con la precisión de hoy (`DEC-082`).

**C-APQ-03 a C-APQ-08:**
- `customer`: patrón sobre el nombre o el NIT del cliente, como `DepositCustomer` (`GetStorageInvoicesQuery.cs:82-85`).
- `modalityType`: uno o varios de `Import`, `Export`, `Inspection` o `WeighingOnly`, separados por coma (D34). Un valor desconocido responde 400.
- Un parámetro que hoy existe con otro nombre se reutiliza (columna «Cliente» de D34).
- El `Modality` de hoy de Báscula (por nombres, D41 de F08) no se toca.

**C-APQ-09:**
- `DepositStagesDetailDto` agrega:
  - `releaseProgress`: `{ enteredQuantity, releasedQuantity, percent }`, solo en Importación y nulo en los demás tipos;
  - `releasesReason`: `NoReleases`, `Partial`, `WeightDifference` o nulo.
- `DepositListRowDto` agrega `releasesReason`.
- `pendingStages` sigue D36.

**C-APQ-10:** la fila `InPlant` sale y se guarda como las otras. En el `PUT`, sus valores deben ser múltiplos de 1.440 y estar entre 1.440 y 129.600; si no, 400 con «Los umbrales de permanencia en planta van de 1 a 90 días.».

**C-APQ-11 — respuesta:**

```jsonc
{
  "thresholds": { "yellowDays": 15, "redDays": 25 },        // null sin valores
  "total": 10, "counts": { "normal": 2, "yellow": 4, "red": 4 },
  "rows": [{ "entryLogId": "guid", "plate": "BGT342", "entryAt": "…", "minutesInPlant": 17040, "level": "None",
             "entryReasonId": "guid", "entryReason": "Descargue mercancía importación", "observations": null }]
}
```

- Lleva todos los ingresos abiertos (sin salida), del más reciente al más antiguo.
- El nivel sigue D31.

**C-APQ-12 — respuesta:**

```jsonc
{ "plate": "ABC123", "openEntry": { "entryLogId": "guid", "entryAt": "…", "minutesInPlant": 95 } /* o null */ }
```

La placa se normaliza como `PlateNormalizer` y se compara exacta, no con «contiene». Sin validar el formato: una placa que no existe responde `openEntry` nulo.

Los esquemas Zod de las respuestas van en `F/features/<dominio>/contracts/`, con sus pruebas, como en F08.

---

## 3. Archivos que se tocan

| Fase | Backend (`B/`) | Frontend (`F/`, `FT/`) |
| --- | --- | --- |
| BE-1 | Nuevo `Wms.Application/Traceability/` (consultas C-APQ-01 y C-APQ-02, reglas de tipo, recorrido y estado ahora, y lectura del expediente); `Wms.Api/Controllers/v1/TraceabilityController.cs`; salen `Reports/Queries/GetTraceabilityDashboard/`, la acción de `ReportController.cs:36`, `GET billing/dashboard/summary` (D1), `GET weighbridge/dashboard` y sus clases (D21); pruebas en `Wms.Tests/Traceability/` y `Wms.IntegrationTests` | — |
| BE-2 | Consultas de Facturación (C-APQ-03 a C-APQ-08); `DepositStageRules.cs`, `DepositOverviewReader.cs` y DTO de etapas (C-APQ-09); `WatchedRecord.cs`, `WarehouseAlertThresholdConfiguration.cs`, `AlertThresholdRules` y migración (C-APQ-10); `Logistics/EntryLogs/Queries/` (C-APQ-11 y C-APQ-12); pruebas | — |
| FE-1 | — | `pages/index.vue` reescrita; nuevo `features/traceability/` (contratos, servicio, composables, componentes de la lista y del expediente); `utils/role-routes.ts`; `components/layout/menu-model.ts` y sus pruebas; páginas de redirección de los tableros; migas; borrado de lo de D18 y D21; `FT/unit/guards/list-pattern-routes.ts`; pruebas |
| FE-2 | — | `pages/operations/entries/index.vue` y `exits.vue`; `features/entries/` (contratos y composables de C-APQ-11 y C-APQ-12, componentes); `AppMenuBadge` y `menu-model.ts` (D30); `pages/admin/alert-thresholds/index.vue` (D31, D32); pruebas |
| FE-3 | — | `components/app/AppFilterChip.vue` (modo `date-range`); `features/billing/components/PendingListFilters.vue`, `InvoiceListFilters.vue` y sus utilidades; `features/foreign-trade/utils/deposit-stages.ts`, `DepositStageCard.vue` y la etapa Levantes; nuevo `components/app/AppProgressRing.vue`; `components/app/AppDataTable.vue` (D40); pruebas |

---

## 4. Esquema y migración

- **Una migración en BE-2:** `AddInPlantAlertThreshold`. Es la fila sembrada `InPlant` de `warehouse_alert_threshold` por `HasData`, con su `Id` fijo, y sin columnas nuevas. La columna `watched_record` ya es texto de 20 caracteres.
- **Sin migración:** BE-1, FE-1, FE-2 y FE-3.
- **Al cerrar BE-2:** `dotnet ef migrations has-pending-model-changes` debe quedar limpio.

---

## 5. Fases

| Fase | Repo | Depende de | Contenido | Puede ir en paralelo con | Estado |
| --- | --- | --- | --- | --- | --- |
| BE-1 | BE | — | Trazabilidad en el backend (C-APQ-01 y C-APQ-02) y retiro de los tres endpoints de tableros (D1, D18, D21) | — | Hecha el 2026-12-01 (BE `7aa9991` en `f2/ajustes-pre-qa`, desde `fase-2` `8673713`, con push): `Wms.Application/Traceability/` (reglas puras de tipo, recorrido, estado ahora y resumen; lectores en bloque) y `TraceabilityController`; salen `GET reports/traceability`, `GET billing/dashboard/summary` y `GET weighbridge/dashboard` con sus clases y pruebas. Sin migración (`has-pending-model-changes` limpio). QA-APQ-001 a 007 en PASA por API. Compuertas: `dotnet build` 0 errores; `Wms.Tests` 3314 → 3368 y `Wms.IntegrationTests` 1153 → 1160, en verde. Notas para FE-1 y BE-2 en el reporte de la fase: C-APQ-01 responde con `data`, `pagination` y `counts` (convención de listas); el expediente suma `journey[].code`, `goodsExits[].number` y `warehouse[].exitId` y `doneAt`; `releasesReason` sale hoy con la regla vieja y BE-2 lo pasa a C-APQ-09 |
| BE-2 | BE | BE-1 | Filtros de Facturación, regla de Levantes, permanencia en planta (con su migración) y consultas de Vigilancia (C-APQ-03 a C-APQ-12) | FE-1 | Hecha el 2026-12-01 (BE `755ec72` en `f2/ajustes-pre-qa`, con push): `customer` y `modalityType` en Facturas y Pendientes, con `periodFrom` y `periodTo` en Pendientes › Depósitos (`InvoiceServiceFilters`); Levantes pendiente por debajo del 100 % o con diferencia de peso, con `releaseProgress` y `releasesReason` en el detalle, la lista y el expediente; fila `InPlant` con la migración `AddInPlantAlertThreshold` (aplicada solo en local; `has-pending-model-changes` limpio) y el job de alertas que la ignora; `GET entry-logs/in-plant` y `GET entry-logs/plate-check`. Ningún código decide con `PendingStages` (D38). QA-APQ-008 a 014 en PASA por API. Compuertas: `dotnet build` 0 errores; `Wms.Tests` 3368 → 3411 y `Wms.IntegrationTests` 1160 → 1171, en verde. Notas para FE-2 y FE-3 en el reporte de la fase: C-APQ-11 y C-APQ-12 van en `data`; el `PUT` de umbrales exige los cuatro registros, así que la página actual no guarda hasta FE-2; en Almacenamiento la fecha sigue siendo el cruce con el período (`periodFrom`/`periodTo` de F08) |
| FE-1 | FE | BE-1 | Trazabilidad, inicios por rol, retiro de los tableros, migas y menú (D7 a D27) | BE-2 | Hecha el 2026-12-01 (FE `2beeb13` en `f2/ajustes-pre-qa`, desde `fase-2` `c3b65db`, con push): `/` como lista con panel con el expediente del camión (nuevo `features/traceability/`: contrato Zod de C-APQ-01 y C-APQ-02 con la forma real de BE-1, fuente, consultas, reglas de la URL y de las secciones de D13, componentes); inicio por rol de D20; los tres tableros redirigen y sale su código (con `useBillingSummary` y dos hooks que quedaban sin uso); menú sin «Dashboard», con «Trazabilidad» y Reportes y Configuración en grupos, y la regla del grupo de un solo ítem en `filterMenuByRoles`; migas sin enlace. `AppListDetail` suma el slot opcional `listHeader` (rangos y chips en la columna de la lista, como el mockup) y su capa de carga cubre solo la lista. El enlace «Ver depósito» de importación busca el Id de `ImportWarehouseStorage` en la lista de Importación, porque el expediente trae el del depósito. QA-APQ-015 a 022 en PASA en el navegador, en tema claro y oscuro (`evidencias-ajustes-pre-qa/apq-*`). Lista de revisión de §3 de patrones de interfaz en el reporte. Compuertas: `yarn test` 203 archivos / 1260 pruebas → 204 / 1280, en verde (en una corrida salió un error no manejado intermitente de `ExitForm.spec.ts`, ajeno; la siguiente, limpia); `yarn lint` 279 errores → 279 (avisos 432 → 430), sin errores en archivos nuevos; `yarn build` código 0; guardias en verde |
| FE-2 | FE | BE-2, FE-1 | Vigilancia (ingreso, salida y contador) y Umbrales de alertas (D28 a D32) | — | Hecha el 2026-12-01 (FE `fd1c597` en `f2/ajustes-pre-qa`, sobre FE-1 `2beeb13`, con push): Ingreso en dos columnas como `MK/Ingreso.dc.html` (placa normalizada sin validar el formato y sin ayudas; solo la alerta del ingreso abierto de C-APQ-12, que deshabilita «Registrar ingreso»; motivo con búsqueda y «Último usado»; `Enter` y `Esc`; aviso sin «Deshacer»; «En planta ahora» con su barra y «Movimientos de hoy»; lee `?plate=`); Salida como `AppDataTable` cliente sobre C-APQ-11 (filtros en la columna, orden por ingreso, confirmación en la fila sin modal, teclado del filtro de placa, vacío con «Registrar ingreso →», «Mostrando n de N», refresco cada 60 s); contador `inPlant` en el menú; fila «Permanencia en planta» en días y botones en el encabezado de la tarjeta de Umbrales; contratos Zod de C-APQ-10 a C-APQ-12 con sus pruebas. `AppDataTable` suma, aditivos, `paginator`, `rowClass` y los slots `empty`, `footer` y `filter-<campo>`; `/operations/entries/exits` pasa de OUTSIDE a PATTERN en la guardia. El aviso de éxito del ingreso va dentro de la tarjeta, bajo su encabezado, como el mockup. QA-APQ-023 a 028 en PASA en el navegador, en tema claro y oscuro (`evidencias-ajustes-pre-qa/apq-02*`). Lista de revisión de §3 de patrones de interfaz en el reporte. Compuertas: `yarn test` 204 archivos / 1280 pruebas → 205 / 1295, en verde; `yarn lint` 279 errores → 279 (avisos 430 → 430), sin errores en archivos nuevos; `yarn build` código 0; guardias en verde |
| FE-3 | FE y docs | BE-2, FE-2 | Filtros y barra de Facturación, Levantes, tablas expandibles (D33 a D40); fusión en `fase-2` de los dos repos y documentos de cierre | — | Hecha el 2026-12-01 (FE `cf40a5b` en `f2/ajustes-pre-qa`, sobre FE-2 `fd1c597`, con push): `AppFilterChip` suma el modo `date-range` (rango con `DatePicker`; «desde» o «hasta» sueltos); Pendientes y Facturas suman «Fecha», «Modalidad» (las opciones de D34 por pestaña) y «Cliente», con los parámetros de C-APQ-03 a C-APQ-08, y el contador y «Limpiar» con borde e ícono al extremo derecho (D35); Levantes muestra el motivo de `releasesReason` en el indicador y en el encabezado (también en el expediente de Trazabilidad) y el anillo `AppProgressRing` con `releaseProgress.percent` (la franja dice el mismo); `AppDataTable` con `expandable` raya por el índice de la fila y deja sin rayas las tablas de la expansión (D40). **Desviación (D34):** en Facturas › Almacenamiento la fecha conserva la regla de F08, el período que se cruza con el rango (`periodFrom`/`periodTo`), y no el inicio del período, como dejó BE-2; se usa así sin cambiar el backend. **Hallazgo de D40:** `/foreign-trade/imports` y `/foreign-trade/exits` tenían el mismo desfase de la raya, menos visible en tema claro; la corrección compartida también los arregla (capturas antes y después). QA-APQ-029 a 032 en PASA en el navegador con Administrador, Facturación y Comercio Exterior, en tema claro y oscuro (`evidencias-ajustes-pre-qa/apq-029` a `apq-032`). Lista de revisión de §3 de patrones de interfaz en el reporte. Compuertas: `yarn test` 205 archivos / 1295 pruebas → 209 / 1311, en verde; `yarn lint` 279 errores → 279 (avisos 430 → 430), sin errores en archivos nuevos ni tocados; `yarn build` código 0; guardias en verde. **Fusión:** `f2/ajustes-pre-qa` en `fase-2` con `--no-ff`, en worktrees temporales, con push: BE `8265af92` (`dotnet build` 0 errores sobre `fase-2`) y FE `ff735fc` (`yarn build` código 0 sobre `fase-2`). Cambios al hub de §10 aplicados: `DEC-089`, PI-29, PI-32 y la fila del plan en `contexto/patrones-de-interfaz.md` §4, y la fila del 2026-12-01 en `contexto/estado.md` |

Al cerrar FE-1, FE-2 y FE-3 se recorre la lista de revisión de `D/contexto/patrones-de-interfaz.md` §3 sobre cada pantalla tocada, y el resultado va en el reporte.

---

## 6. Casos QA

Los casos van al cerrar cada fase en `D/qa/casos-qa2-ajustes-pre-qa-2026-12-01.md`, con su resultado. Los de backend se prueban por API y los de frontend en el navegador.

| ID | Fase | Caso | Resultado esperado |
| --- | --- | --- | --- |
| QA-APQ-001 | BE-1 | Lista de hoy con un descargue con la recepción en rojo, un cargue con su salida confirmada y sin atender en báscula, un solo pesaje completado y salido, y un ingreso sin atender | Tipos Unloading, Loading, WeighingOnly y Unclassified; estados «Recepción atrasada», «En portería», «Salió {hh:mm}» y «En portería»; `counts.today` = 4 |
| QA-APQ-002 | BE-1 | `range=last30` y `range=all` sin `search` | `last30` incluye los de 30 días; `all` sin `search` responde 400 |
| QA-APQ-003 | BE-1 | Búsqueda por número de depósito, tiquete, guía y carta porte | Cada una devuelve el camión que la trae |
| QA-APQ-004 | BE-1 | Expediente de un descargue con dos entradas duplicadas (dos documentos) | Dos `documents`, dos `weighings` (uno por entrada) y dos `deposits`; recorrido de D10 |
| QA-APQ-005 | BE-1 | Expediente de un cargue por tiquete (sin báscula) | Sin paso Báscula; paso «Salida de patio»; `goodsExits` con `missing` |
| QA-APQ-006 | BE-1 | Expediente con usuario de Comercio Exterior y con Administrador | `invoices` nulo para CE; lista para Admin |
| QA-APQ-007 | BE-1 | `GET reports/traceability`, `GET billing/dashboard/summary` y `GET weighbridge/dashboard` | 404: ya no existen |
| QA-APQ-008 | BE-2 | Facturas › Báscula con `customer`, `modalityType=WeighingOnly` y rango de fecha | Solo las filas que cumplen los tres |
| QA-APQ-009 | BE-2 | Cada lista de C-APQ-04 a C-APQ-08 con `modalityType` y `customer` | Filtran según D34; `modalityType=Foo` responde 400 |
| QA-APQ-010 | BE-2 | Depósito de importación confirmado sin levantes, con levante parcial y nacionalizado del todo | `pendingStages` incluye Releases con `NoReleases` y `Partial`; nacionalizado del todo y sin diferencia de peso: no la incluye; `releaseProgress.percent` 0, parcial y 100 |
| QA-APQ-011 | BE-2 | `PUT` de umbrales con `InPlant` en 15 y 25 días, y con 100 días | 15 y 25 se guardan (21.600 y 36.000 min); 100 días responde 400 |
| QA-APQ-012 | BE-2 | `GET entry-logs/in-plant` con camiones de 3, 16 y 26 días | Niveles None, Yellow y Red; `counts` y `thresholds` correctos; sin umbrales, todo None y `thresholds` nulo |
| QA-APQ-013 | BE-2 | `GET entry-logs/plate-check` con una placa en planta, una conocida sin ingreso abierto y una que no existe | `openEntry` lleno en la primera y nulo en las otras dos; sin errores de formato |
| QA-APQ-014 | BE-2 | El job de alertas de Bodega con `InPlant` configurado | No crea alertas ni notificaciones de permanencia |
| QA-APQ-015 | FE-1 | Administrador entra a `/` | Lista de hoy y expediente del primer camión; sin tarjetas de facturación; «Actualizado hace …» |
| QA-APQ-016 | FE-1 | Cambiar a «Últimos 30 días», «Cargue» y buscar una guía | La URL guarda `range`, `kind` y `q`; aparece «Todo el historial» al buscar |
| QA-APQ-017 | FE-1 | Buscar una placa en la barra superior | Abre `/` con la placa y «Todo el historial» |
| QA-APQ-018 | FE-1 | Expediente de un descargue en curso, de un cargue y de un solo pesaje | Secciones de D13 en su orden; tonos de D19; enlaces de D17; Facturas solo con Administrador |
| QA-APQ-019 | FE-1 | Iniciar sesión con cada rol | Inicios de D20 |
| QA-APQ-020 | FE-1 | Abrir `/operations/weighbridge/dashboard`, `/warehouse` y `/foreign-trade` | Redirigen según D21; el menú no tiene «Dashboard»; las migas de CE y Bodega no enlazan |
| QA-APQ-021 | FE-1 | Menú de Reportes y Configuración con Administrador, Báscula y Bodega | Grupos de D24 y D25; con un solo ítem visible, el ítem sin grupo (D26) |
| QA-APQ-022 | FE-1 | Pantalla angosta (375 px) en `/` | Lista primero; el expediente abre con «Volver» |
| QA-APQ-023 | FE-2 | Ingreso: placa vacía, en planta, nueva y con un formato extranjero (por ejemplo, `PBC-1234` o `AB12345CD`) | Sin líneas de ayuda bajo la placa ni bajo el motivo; en planta, la alerta de D28 con «Registrar ingreso» deshabilitado y el enlace a Salida con la placa; la nueva y la extranjera se registran |
| QA-APQ-024 | FE-2 | Registrar un ingreso con `Enter` | Aviso de éxito sin «Deshacer»; formulario limpio con el foco en la placa; «Movimientos de hoy» y «En planta ahora» actualizados; el motivo lleva «Último usado» |
| QA-APQ-025 | FE-2 | Salida: filtrar por placa, «≥ amarillo» y motivo; ordenar por ingreso | La tabla filtra en la columna; «Mostrando n de N» |
| QA-APQ-026 | FE-2 | Registrar una salida con `Enter`, `Enter`, y cancelar otra con `Esc` | Confirmación en la fila sin modal; aviso «{placa} salió a las …»; el contador del menú baja |
| QA-APQ-027 | FE-2 | Placa sin ingreso abierto en el filtro | Mensaje de D29 con «Registrar ingreso →», que abre el ingreso con la placa |
| QA-APQ-028 | FE-2 | Umbrales de alertas: «Permanencia en planta» en días; los botones en la tarjeta | Fila con días; guardar 15 y 25; los botones en el encabezado de la tarjeta |
| QA-APQ-029 | FE-3 | Facturas y Pendientes: «Fecha», «Modalidad» y «Cliente» en cada pestaña | Filtran según D34; las opciones de Modalidad son las de cada pestaña |
| QA-APQ-030 | FE-3 | Con un filtro activo | «n resultados» y «Limpiar» (con borde e ícono) en el extremo derecho, alineados con los chips |
| QA-APQ-031 | FE-3 | Detalle de un depósito de importación sin levantes, parcial y nacionalizado | Levantes «Sin levantes», «Levantes parciales» y «Al día»; anillo con 0 %, parcial y 100 % en la tarjeta de la etapa |
| QA-APQ-032 | FE-3 | Expandir una fila en `/rates/agreements` y en `/foreign-trade/releases` | Las filas no cambian de color; las tablas internas sin fondo; sin cambios en las demás tablas (capturas de D40) |

---

## 7. Compuertas de cada fase

- **Backend:**
  - `dotnet build` sin errores;
  - `dotnet test` de `Wms.Tests` y `Wms.IntegrationTests` en verde, con las cifras antes y después;
  - `has-pending-model-changes` limpio.
- **Frontend:**
  - `yarn test` en verde, con las cifras antes y después;
  - `yarn lint` sin subir el número de errores y sin errores en archivos nuevos;
  - `yarn build` con código 0;
  - las guardias de `FT/unit/guards/` en verde.
- **Navegador (fases FE):** los casos de la fase en PASA, con capturas en tema claro y oscuro, y la lista de revisión de patrones de interfaz.
- **Contraseñas y datos:** nada de `.env`, contraseñas ni datos de personas reales en el código, las pruebas o los documentos (`DEC-007`).

---

## 8. Commits

| Fase | Repo | Mensaje |
| --- | --- | --- |
| BE-1 | BE | `feat(trazabilidad): expediente del camión en el backend; salen los endpoints de los tableros (DEC-080, ajustes previos a la QA)` |
| BE-2 | BE | `feat(ajustes): filtros de Facturación, Levantes al 100 %, permanencia en planta y consultas de Vigilancia (DEC-080, ajustes previos a la QA)` |
| FE-1 | FE | `feat(trazabilidad): expediente del camión en lista con panel; inicios por rol sin tableros y menú agrupado (DEC-080, ajustes previos a la QA)` |
| FE-2 | FE | `feat(vigilancia): ingreso y salida como los mockups; permanencia en planta en los umbrales (DEC-080, ajustes previos a la QA)` |
| FE-3 | FE | `feat(ajustes): filtros de Facturación, avance de Levantes y tablas expandibles sin cambio de color (DEC-080, ajustes previos a la QA)` |
| Fusión | BE y FE | `merge: ajustes previos a la QA completa en fase-2 (DEC-080, DEC-081)` |
| Docs | docs | `docs(ajustes): <fase> hecha (sprint 11)`, con solo los archivos propios |

---

## 9. Riesgos

| Riesgo | Mitigación |
| --- | --- |
| El expediente lee muchas tablas y la lista se vuelve lenta con 30 días | La lista (C-APQ-01) lee solo lo necesario para el tipo y el estado ahora, con proyecciones y sin `Include` en cascada; el expediente se arma solo al abrirlo. Prueba de integración con al menos 200 ingresos en 30 días |
| El tipo o el estado ahora salen distintos de lo que ve cada módulo | Se reutilizan las reglas de cada módulo (`WeighbridgeEntryStateResolver`, `WarehouseClockReader`, `ExitMissing`, `DepositStageRules`); no se reescriben |
| La regla nueva de Levantes cambia algo más que el indicador | D38: si un consumidor de `PendingStages` decide con él, el ejecutor se detiene y pregunta |
| Quitar los tableros deja enlaces rotos | Redirecciones de D21, migas de D23 y las guardias de rutas |
| El ajuste de las tablas expandibles cambia otras tablas | D40: capturas antes y después de cinco tablas en los dos temas |
| Otra sesión trabaja en `fase-2` | Una sesión por repo (M10); fusión en un worktree temporal |

---

## 10. Cambios al hub (aprobados el 2026-12-01; los aplica FE-3 al cerrar)

1. **`D/contexto/decisiones.md`:** `DEC-089 — Inicio por rol sin tableros y Trazabilidad como expediente del camión` (2026-12-01). Fija:
   - el inicio de cada rol (D20);
   - que no hay tableros por módulo (D21);
   - la Trazabilidad como lista con panel del camión, con su depósito dentro (D7 a D16).

   Reemplaza el tablero de Trazabilidad de CHG-81 en lo que choque, y conserva la búsqueda por placa.
2. **`D/contexto/patrones-de-interfaz.md`:**
   - PI-29 agrega: «Reportes y Configuración van en grupos por tema (plan de ajustes previos a la QA, D24 a D26); un grupo con un solo ítem visible para el rol no se muestra como grupo.».
   - PI-32 agrega: «En las barras de las listas con panel, el número de resultados y "Limpiar" (con borde e ícono) van al extremo derecho.».
   - La fila del plan en §4.
3. **`D/contexto/estado.md`:** la fila del 2026-12-01 con la fusión.
4. **`D/planes/README.md` y la matriz de seguimiento:** el estado de cada fase.

---

## 11. Prompt para ejecutarlo

Una sesión por fase, en el orden de §5. Este es el prompt de cada una, cambiando `<FASE>`:

```text
Ejecuta la fase <FASE> (una sola) del plan cerrado
docs/planes/sprint-11/plan-cerrado-f2-ajustes-pre-qa-2026-12-01.md, en la rama f2/ajustes-pre-qa
(créala desde fase-2 si no existe). Lee primero su §0 y haz las lecturas mínimas que pide; de §1
lee las decisiones que cita la fila de tu fase en §5 y de §2 el contrato que le toca. Si otra
sesión trabaja en el mismo repo, espera. Al cerrar: compuertas de §7, casos QA de la fase en PASA
con su evidencia, commit y push con el mensaje de §8, estado en el plan (§5, cierre de la fase) y
en la matriz de seguimiento, y un reporte con las cifras antes y después. Si algo choca con una Dn
o falta una regla, pregunta en un solo mensaje. En FE-3, además, la fusión en fase-2 de los dos
repos y los cambios al hub de §10, ya aprobados por el usuario.
```
