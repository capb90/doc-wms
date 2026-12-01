# Plan cerrado — Fase 2 · F08 Ajustes de la maquetación (Facturar y detalle, listados de Facturas y pantalla Pendientes)

> **Fecha:** 30 de noviembre de 2026. **Estado:** Aprobado por el usuario el 2026-11-30 («Apruebo el plan»), con las opciones por omisión de las cuatro preguntas abiertas de §1.3 y los cambios al hub de §10 (`DEC-087` aplicada con la aprobación; el cambio 2, en I-08 (2)). **Ejecutado:** con la ronda 2 (`DEC-088`), I-08 (1) e I-08 (2); F08 fusionada en `fase-2` el 2026-12-01 (BE `3614e26`, FE `cadd56d`); el cambio 2 de §10 aplicado en I-08 (2).
> **Origen:**
> - la revisión de la maquetación que prevé el plan de F08 (`P08/` §8.7), hecha por el usuario el 2026-11-30, con su pedido escrito en tres partes (D1 a D24 de este plan);
> - el lienzo «Facturación — PrimeVue» (`https://claude.ai/artifact/VabhmMCYiMJGUJ94QJKn1o`), páginas «Detalle y creación de factura», «Listados principales» y «Flujo y pantallas», que hace de mockup del usuario (`PI/` PI-31): manda en estructura, orden y ubicación de botones; sus colores y medidas pasan a los componentes y tokens del proyecto, y sus datos son de ejemplo. Donde el lienzo y el pedido difieren, gana el pedido (el campo «Estado al guardar» del lienzo no va, D2);
> - el plan de F08 (`P08/`, D1 a D57) y el de los ajustes de F07 para la carga inicial (`P07A/`, D34);
> - `contexto/patrones-de-interfaz.md` (PI-01 a PI-32) y `contexto/convenciones-tecnicas.md` §3.
>
> **Base:** BE `f2/f08-operacion-facturas` `b39e443` (BE-1 a BE-3) · FE `f2/f08-operacion-facturas` `fda55d3` (FE-1 a FE-3) · docs `main` `c011015`. `fase-2`: BE `9c52348`, FE `e4acd2f`. **Rama:** la misma, `f2/f08-operacion-facturas`, en BE y FE; los ajustes van **antes de I-08** (`P08/` §8.7).
> **Partes:** 0 (contrato, §2) · 1 (backend, una fase: BE-A) · 2 (maquetación, tres fases: FE-A1 a FE-A3) · revisión del usuario · I-08 con los cambios de §7.6. **Migraciones:** ninguna. **No hace falta un AF nuevo:** este plan reinterpreta la pantalla de AF-109 (`DEC-087`, §10) y dice qué decisiones de `P08/` y `P07A/` reemplaza (§1.4).
> **Rutas:** relativas a `code_workspace/`. Prefijos: `B/` = `Backend/wms-api/`; `BA/` = `Backend/wms-api/Wms.Application/`; `F/` = `Frontend/wms/app/`; `FT/` = `Frontend/wms/test/`; `D/` = `docs/`; `PI/` = `D/contexto/patrones-de-interfaz.md`; `PM/` = `D/planes/sprint-11/plan-maestro-implementacion-fase-2-2026-11-20.md`; `P08/` = `D/planes/sprint-11/f08-operacion-facturas/plan-cerrado-f2-f08-operacion-facturas-2026-11-28.md`; `P07A/` = `D/planes/sprint-11/f07-tarifas-acuerdos/plan-cerrado-f2-f07-ajustes-carga-inicial-2026-11-29.md`.

**Cómo leer este plan.** El ejecutor de cada parte lee §0, §1, §2.1 y la sección de su fase en §7. Los IDs de este plan llevan la letra M: `C-F08M-nn` y `QA2-F08M-nnn`. Las decisiones `Dn` son propias de este plan y solo reemplazan las de `P08/` y `P07A/` donde §1.4 lo dice; el resto de `P08/` sigue vigente. Las líneas citadas son de la base; cada ejecutor las confirma con `grep` antes de cambiar.

---

## 0. Instrucciones para el ejecutor

Rigen las diez instrucciones de `P08/` §0, con estos cambios:

1. **Rama:** `f2/f08-operacion-facturas`, la de F08, en los dos repos; se retoma donde quedó (BE `b39e443`, FE `fda55d3`). Sin `push --force`. La fusión en `fase-2` sigue siendo de I-08 (2).
2. **Sin migración.** Si `dotnet ef migrations has-pending-model-changes` no sale limpio, algo se tocó de más: detente y pregunta.
3. **El lienzo manda en la estructura (PI-31), no en los estilos.** Cada pantalla se arma con los componentes del proyecto (`AppDataTable`, `AppDetailDrawer`, `AppDetailSection`, `AppCrudDialog`, `AppRowActions`, `DepositTableBlock`, `AppAlertIcon`, `InvoiceStatusBadge`, `VehiclePlateTag`) y pasa la lista de `PI/` §3. El primario y los colores de estado ya los da el tema del proyecto: no se cambia el preset. Los datos del lienzo no se copian a simulados ni pruebas.
4. **Nada de lo que hoy funciona se pierde sin una Dn que lo diga** (`DEC-005`). §1.5 lista qué se conserva, qué se mueve y qué se retira.
5. **Maquetación con simulados** (`P08/` D51): las fuentes nuevas de §2 nacen con su simulada; la vista «Asignar cliente y tipo» usa la fuente real que ya existe (`billing-deposit.source.ts`, integrada en F07), con el cambio de C-F08M-04 en su simulado de pruebas.

---

## 1. Decisiones

### 1.1 Pedido del usuario (2026-11-30)

| # | Decisión | Fuente |
| --- | --- | --- |
| D1 | **«Facturar» se reordena como el lienzo.** `AppCrudDialog` `wide` con `subtitle` (`P08/` D40, D56): encabezado «Facturar» y debajo depósito (o la referencia del servicio), `Tag` de modalidad y período. Formulario a dos columnas: **Destinatario** (el selector de hoy, `InvoiceRecipientSelect`, como `InputGroup` con el «+» de alta rápida, PI-22), y debajo NIT y plazo de pago; **Fecha de la factura** (`DatePicker` con `showIcon`) y debajo «Vence el {fecha}»; **N.º SIIGO** (`InputText` con el addon «#», deshabilitado con «No aplica» en una no fiscal, PI-17). Pie: «Cancelar» y «Facturar {total}» con icono de check | Usuario, página 1; lienzo `Main` |
| D2 | **Sin «Estado al guardar».** El lienzo lo dibuja, pero «Facturar» aprueba en el mismo paso (`P08/` D13, AF-122) | Usuario |
| D3 | **Aviso de factura sin costo.** Con total $ 0, un `Message severity="info"` de una línea sobre las líneas: en almacenamiento «Este período no tiene costo de almacenamiento. La factura se registrará por $ 0.»; en los demás servicios «Esta factura no tiene costo. Se registrará por $ 0.» | Usuario; lienzo |
| D4 | **Líneas en `DataTable size="small"`**: Descripción, **Método cálculo** (`Tag` `success`, D27), IVA (`Tag` con el %), Base, Valor IVA y **Total con IVA** editable (`InputNumber mode="currency"` es-CO, PI-27; D3 de `P08/`); al pie «Total de las líneas». Base y Valor IVA se recalculan al editar el total, con `invoice-issue-math.ts` (R1 de `P08/`) | Usuario; `P08/` D3 |
| D5 | **Retenciones con contador y «Agregar retención».** Encabezado «Retenciones» con un `Badge` de cantidad, «· de {cliente del depósito}» (`P08/` D14) y, a la derecha, «Agregar retención» (`outlined`). Sin filas, un estado vacío de una línea. Solo en almacenamiento (`P08/` D21) | Usuario; lienzo |
| D6 | **Cierre del diálogo**: a la izquierda «Observaciones» (`Textarea`); a la derecha un resumen vertical con Subtotal, IVA, Total factura, Retenciones (en negativo) y **Saldo por cobrar** destacado | Usuario |
| D7 | **Drawer del detalle como el lienzo.** `AppDetailDrawer` (`P08/` D39) con icono de documento, título y `Tag` de estado; subtítulo «{servicio} · {destinatario} · NIT {n}»; en el encabezado ⋮ (las acciones de `P08/` D44), pantalla completa y cerrar; **sin pie** | Usuario; lienzo `Detalle` |
| D8 | **Franja de montos** bajo el encabezado: Total factura, Retenciones, Pagado y **Saldo por cobrar** (destacado) | Usuario |
| D9 | **Pestañas en el drawer: Detalle · Pagos ({n}) · Historial.** Detalle lleva «Servicio», «Líneas» y «Retenciones» (esta, solo en almacenamiento); Pagos, la tabla de `P08/` D39; Historial, `InvoiceTimeline` (`Timeline`) | Usuario |
| D10 | **Servicio de almacenamiento, un depósito:** lista de 3 columnas con Depósito y su CP, Modalidad, Período, Fecha límite, Tipo de mercancía (`P08/` D55) y Valor de la mercancía con su TRM debajo | Usuario |
| D11 | **Servicio de almacenamiento, varios depósitos** (la consolidada): una fila con los datos comunes (Modalidad, Período, Fecha límite y TRM); debajo una tabla compacta con Depósito, CP, Tipo de mercancía y Valor de la mercancía, y al pie el total de la mercancía; junto al título, un `Tag` «{n} depósitos». **Un dato común que varía entre depósitos pasa a ser columna de la tabla** (D29) | Usuario; lienzo `Multi` |
| D12 | **Líneas del detalle**: Descripción, Método cálculo, Cant., Base, IVA (valor y % debajo) y Total, con la fila de totales al pie. La línea ajustada conserva su marca y su valor original (`P08/` D39) | Usuario |
| D13 | **Estados vacíos compactos**, de una línea, en Retenciones y Pagos del drawer y en las retenciones del diálogo; salen los estados vacíos grandes | Usuario |
| D14 | **Facturas: un filtro por columna en la fila bajo los encabezados** (`filterDisplay="row"`, como hoy; H-048, AF-110). Las columnas relacionadas se agrupan en una; **una columna agrupada lleva sus dos filtros apilados** en su celda (D30). El estado sigue como filtro múltiple de su columna (`P08/` D7). Se conservan el orden, el paginador, «Limpiar filtros» y «Exportar»; todos los campos de `P08/` D24 a D27 siguen visibles | Usuario, página 2 |
| D15 | **Columnas de las cuatro pestañas** (filtros entre corchetes): **Báscula:** Tiquete · Fecha [tiquete, rango] · Vehículo: placa con la «D» de entrada duplicada y conductor [placa, conductor] · Modalidad [varios] · Pesos: neto destacado, bruto y tara debajo · Depósitos con su CP [depósito o carta porte] · Destinatario [nombre o NIT] · Valor · Saldo · N.º SIIGO · Estado [N.º SIIGO, estado varios]. **Guía de salida:** Guía · Salida [guía, salida] · Fecha [rango] · Placa · Tiquete [placa, tiquete] · Depósitos · CPI [depósito, CPI] · Mercancía: producto, embalaje · cantidad [producto o embalaje] · Destinatario [nombre o NIT] · Valor · Saldo · N.º SIIGO · Estado. **Montacargas:** Requiere factura [Sí/No] · Fecha [rango] · Vehículo: placa, tipo [placa, tipo] · Horas · Valor · IVA («Sin IVA» si no aplica) · Destinatario [nombre o NIT] · Saldo · N.º SIIGO · Estado. **Almacenamiento:** Depósitos · Período: cada depósito con CP, período y límite [depósito, período] · Cliente · Facturar a [cliente, facturar a] · Valor · Retenciones · Avisos · Saldo · N.º SIIGO · Estado | Usuario |
| D16 | **Contenido de las celdas agrupadas**: «N.º SIIGO · Estado» con el número en la primera línea («Pendiente de número» o «No aplica» en gris itálico) y el `InvoiceStatusBadge` en la segunda; «Valor · Saldo» con el valor arriba y «Saldo $ X» debajo. La «D» es la de `VehiclePlateTag`, que ya lleva el tooltip «Entrada duplicada» (`F/features/weighbridge/components/VehiclePlateTag.vue:13-14`) | Usuario |
| D17 | **Las pestañas de Facturas dejan de contar «por facturar»** (reemplaza `P08/` D28): las colas viven en Pendientes. Se quita el contador (D31) | Usuario |
| D18 | **Menú de Facturación de un nivel** (PI-29; el pedido cita PI-22, que es la alta rápida): **Pendientes** (con un contador que suma las colas), **Facturas** y **Pagos**. Salen «Dashboard», «Depósitos» y «Depósitos pendientes» | Usuario, página 3 |
| D19 | **Flujo.** Almacenamiento: depósito → «Asignar cliente y tipo» → corre el período → «Depósitos por facturar» → «Facturar» → emitida → Pagos. Crédito (Báscula, Guía, Montacargas con factura): borrador automático → «Otros servicios por facturar» → «Facturar» → emitida → Pagos. Contado (Báscula, Guía): nace Pagada sin N.º → «Por numerar» → «Asignar N.º SIIGO» → fin. Anulación: en almacenamiento, motivo «Anulada sin refacturar» dentro de «Depósitos por facturar»; «Refacturar» crea un borrador y abre «Facturar» (`P08/` D32); si el operario cancela, el borrador queda por facturar. **No entran a ninguna cola:** el montacargas sin factura («No aplica») y, por D45, las anuladas de Báscula, Guía y Montacargas. **Pendiente de aprobación** (datos viejos) se trata como Borrador | Usuario; lienzo `Flujo` |
| D20 | **Pendientes, la pantalla de inicio de Facturación**, con cuatro pestañas con contador (por omisión, la primera): «Depósitos por facturar», «Otros servicios por facturar», «Por numerar» y «Asignar cliente y tipo». En cada una, una línea de ayuda que explica la acción, filtros por columna y un botón de acción por fila | Usuario |
| D21 | **Depósitos por facturar** = la pantalla de hoy de Depósitos pendientes (`P08/` D45), agrupada por depósito: N.º depósito con el doc. comercial debajo, Días, Cliente, Facturar a, Valor de la mercancía, **Motivo** y Pendiente. **Los motivos dejan de ser pestañas: son un filtro múltiple en la columna Motivo.** La fila expandida muestra «Períodos y facturas» (Período, Fecha límite, Factura, Estado, Valor) y el pendiente por facturar, **con un botón «Facturar» o «Refacturar» por período**. Se conservan el aviso de cada depósito, «Ver resumen» (`P08/` D12), `PendingDepositExpansion` y `DepositSummaryDrawer` | Usuario |
| D22 | **Otros servicios por facturar**: borradores (y Pendiente de aprobación) a crédito de Báscula, Guía y Montacargas «Requiere factura». Columnas: Servicio (`Tag`), Referencia (tiquete, guía o placa), Fecha, Facturar a, Valor y Desde (antigüedad). Acción «Facturar». *Sin anuladas, Motivo ni «Refacturar» desde el 2026-11-30 (D45).* | Usuario; D45 |
| D23 | **Por numerar**: facturas de contado Pagadas sin N.º SIIGO (Báscula y Guía). Acción «Asignar N.º SIIGO», sin motivo (`P08/` D11) | Usuario |
| D24 | **Asignar cliente y tipo**: depósitos sin cliente o sin tipo (lo de hoy en `/billing/deposits`). Columnas: Depósito con su documento, Ingreso, Falta (`Tag` «Sin cliente» y «Sin tipo») y Valor de la mercancía; filtro de columna en Falta. Acción: el modal «Asignar cliente y tipo» de F07 (`DepositClassificationDialog`); al guardar puede abrir el primer período (AF-75) | Usuario |
| D25 | **«Seguimiento en Facturas»** arriba a la derecha de Pendientes: enlaces a Facturas filtradas, «Aprobadas por enviar» (`?status=Approved`) y «Vencidas» (`?status=Overdue`), cada uno con su cantidad. **Reemplaza el tablero `/billing`** | Usuario; `P08/` D57 |
| D26 | **Backend:** un endpoint de contadores para el menú y las pestañas; las consultas «Otros servicios por facturar» y «Por numerar»; «Asignar cliente y tipo» reúsa la de `/billing/deposits` limitada a sin cliente o sin tipo; `/billing/deposits` y Depósitos pendientes se retiran y redirigen a su pestaña de Pendientes | Usuario |

### 1.2 Decisiones del plan

Resueltas sin preguntar (`DEC-002`); cada una cita su fuente.

| # | Decisión | Fuente |
| --- | --- | --- |
| D27 | **«Método cálculo» sale de la fuente de la tarifa de la línea** (`InvoiceItem.Source`, `B/Wms.Domain/Entities/Billing/InvoiceItem.cs:32-37`; enum `BillingSource`: `Agreement`, `ServiceRule`, `BasePrice`, `MinimumValue`), que el detalle ya devuelve (`BA/Billing/Common/DTOs/InvoiceDto.cs:177`) y el contrato del frontend no lee. Rótulos: «Acuerdo (nivel 1)», «Tarifa del servicio (nivel 2)», «Precio base (nivel 3)», «Valor mínimo»; nulo = «Manual» (`Tag` `secondary`). Una utilidad pura, `billing-source-label.ts`, con su prueba. El borrador de «Facturar» (C-F08-07) suma `source` a cada línea | Código; D4, D12 |
| D28 | **El plazo de pago dice de quién es.** Los días son del cliente del depósito (`P08/` D16; F07 D18), no del destinatario: bajo el destinatario va «NIT {n} · Plazo de pago {d} días» y, si `paymentTermCustomerName` no es el destinatario, «… días (de {cliente})». Así un «Facturar a» no parece tener un plazo que no es suyo | `P08/` D14, D16; `invoice-issue.ts` (`paymentTermCustomerName`) |
| D29 | **Varios depósitos: qué es común lo decide una función pura**, `storageOperationLayout(deposits)` en `F/features/billing/utils/`: Modalidad, Período, Fecha límite y TRM van a la fila común si son iguales en todos, y si no, a la tabla como columna. Prueba con los dos casos | D11 |
| D30 | **Dos filtros en una columna.** `AppColumn` (`F/types/app-table.ts`) suma `secondFilter` (`{ field, filter, filterField?, options?, filterPlaceholder? }`) y `AppDataTable` lo pinta debajo del primero en la misma celda, con el mismo manejo de estado, consulta y «Limpiar filtros». Es aditivo: las columnas de un filtro no cambian | D14; PI-32 |
| D31 | **Sin contador en las pestañas de Facturas**: el total ya está en el paginador. **C-F08-05** (`GET billing/invoices/to-invoice-counts`) **se retira**; su regla (`InvoiceTabs.ToInvoice`, `BA/Billing/Common/Services/InvoiceTabs.cs:43-45`) la usa el contador nuevo (C-F08M-01) | D17 |
| D32 | **«Agregar retención»** abre un `Select` con los tipos de C-F07-54 (`GET billing/withholdings/types`) que la factura aún no tiene; la fila nueva entra con el porcentaje en blanco (obligatorio, entre 0 y 100) y la base de su tipo, como `WithholdingsTable` de F07. El backend ya acepta cualquier lista de tipos (`BA/Billing/Commands/IssueInvoice/IssueInvoiceCommand.cs:13`, `:25`; `WithholdingRules.Validate`): no cambia. Reemplaza «no lleva + Agregar» de `P08/` D56 (2) | D5; código |
| D33 | **Título del drawer**: con número, «Factura {N.º}»; sin número y no fiscal, «Factura sin número fiscal» (el lienzo); sin número y fiscal, «Factura pendiente de número». Cambia `F/features/billing/utils/invoice-title.ts` («Factura en cero» pasa a «Factura sin número fiscal» y cubre también `fiscalNumberNotApplicable`) | D7; `P08/` D39 |
| D34 | **El vencimiento en el drawer** sale del subtítulo (`P08/` D39) y va debajo de «Saldo por cobrar» en la franja de montos: «Vence el {fecha}» (en rojo tenue si está vencida). Los pagos se registran desde ⋮, no desde el estado vacío de Pagos (PI-12) | D7, D8; PI-12 |
| D35 | **Ancho**: el diálogo sigue en `wide` (64rem) y el drawer en `lg` (56rem); el lienzo dice ~60rem y ~45rem, y sus medidas pasan a las del proyecto (PI-31). Con las pestañas y la lista de 3 columnas, `md` (40rem) queda corto | PI-31; `F/components/app/AppDetailDrawer.vue:59` |
| D36 | **Ruta de Pendientes: `/billing`**, que ya es la de inicio del rol Facturación (`F/utils/role-routes.ts:8`) y la del tablero que reemplaza (D25). Lee `?tab=` (`deposits`, `other-services`, `to-number`, `assignments`; por omisión `deposits`). Breadcrumb «Facturación › Pendientes». `/billing/pending-deposits` redirige a `/billing?tab=deposits` y `/billing/deposits` a `/billing?tab=assignments` (`definePageMeta({ redirect })`, como `F/pages/reports/statistics.vue:15`) | D18, D25, D26 |
| D37 | **El botón principal de una fila de «Depósitos por facturar» sigue a la factura que abre** (`invoiceToIssue`, `P08/` D31): «Facturar» si es `Issue`, «Refacturar» si es `Reissue`. Coincide con el motivo salvo en un depósito con una anulada y un borrador: el motivo dice «Anulada sin refacturar» (primero en `P08/` D9) y el botón «Facturar» abre el borrador; la anulada se refactura desde su período en la fila expandida (D21). Así se conserva lo que FE-2 resolvió frente a QA2-F08-049 | `P08/` D9, D31; nota de `P08/` §8.5 |
| D38 | **Reglas de las colas, puras y en un solo lugar** (`BA/Billing/Common/Services/PendingQueues.cs`, nuevo): **Otros servicios por facturar** = no es de almacenamiento (`InvoiceTabs.Storage` falso) y Borrador o Pendiente de aprobación sin N.º SIIGO y no es montacargas «No aplica» (`FiscalNumberNotApplicable`). **Por numerar** = la regla de «Asignar N.º SIIGO» de `P08/` D11 y D44: sin número, fiscal (`!IsNonFiscal`) y fuera de Borrador, Pendiente de aprobación y Anulada. Así la cola y el menú ⋮ de Facturas ofrecen la misma acción a las mismas facturas | D19, D22, D23; `B/Wms.Domain/Entities/Billing/Invoice.cs:27`, `:80` |
| D39 | **«Desde» en «Otros servicios por facturar»**: el día de creación del borrador, con los días transcurridos; orden por omisión, el más antiguo primero. *(Los motivos que decía esta Dn salieron con D45.)* | D22, D45 |
| D40 | **«Asignar cliente y tipo» limita C-F07A-08 a lo que falta.** `GET billing/deposits` (C-F08M-04) sin `missing` trae los depósitos sin cliente **o** sin tipo; con `missing`, los que tienen alguno de los valores pedidos (hoy exige todos a la vez, `BA/Billing/Deposits/GetBillingDepositsQuery.cs:106-112`). Con la pantalla `/billing/deposits` retirada, la pestaña es su único consumidor. Columnas de D24 con los filtros de hoy en depósito (número o documento) e ingreso (rango), y Falta como filtro múltiple sobre `missing` | D24, D26; `P07A/` D34 |
| D41 | **Modalidad de Báscula como filtro múltiple**: `modality` de C-F08-01 acepta varios nombres separados por coma, cada uno igual (sin mayúsculas ni tildes) al nombre de la modalidad; hoy es «contiene» sobre uno (`BA/Billing/Queries/GetWeighbridgeInvoices/GetWeighbridgeInvoicesQuery.cs:85-88`). Las opciones salen del catálogo de modalidades de F07 (`F/features/rates/composables/catalog.queries.ts`) | D15 |
| D42 | **El contador del menú y de las pestañas** (C-F08M-01) se vuelve a leer al cambiar de página, al volver a la ventana y tras cada acción que saca un registro de una cola (facturar, refacturar, asignar N.º, asignar cliente y tipo): las mutaciones invalidan su clave de TanStack. `AppMenuItem` suma la prop `badge` (aditiva); `menu-model.ts` marca el ítem con `badgeKey: "billingPending"` | D18, D20 |
| D43 | **El tablero se retira entero** (D25). Lo que mostraba y dónde queda: «Cartera pendiente» y «Facturas vencidas» → «Seguimiento en Facturas» (Vencidas) y Facturas con `?status=`; «Borradores» → las colas de Pendientes; «Facturado este mes», «Total facturas» y «Clientes con mora» no tienen reemplazo en pantalla: la facturación del mes está en «Facturación anual» (`P08/` D35) y la mora sigue bloqueando al cliente (F07 D18). I-08 (2) borra `F/pages/billing/index.vue` (lo reemplaza Pendientes), `useBillingDashboard` y, tras `git grep`, los endpoints `GET billing/dashboard/summary` y `…/overdue` con su prueba de superficie | D25; `DEC-005` (se dice lo que sale) |
| D44 | **Exportar en las cuatro pestañas de Pendientes**: Excel de la pestaña activa con sus filtros (`all=true`), como Facturas (`P08/` D38) | PI-01; D20 |

### 1.3 Preguntas abiertas (por validar con Facturación)

No bloquean la ejecución: el plan toma la opción indicada y la cambia si Facturación responde otra cosa.

1. **¿«Aprobada» (falta Enviar) y «Vencida» son tareas que hay que trabajar, o solo se consultan en Facturas?** Mientras tanto: se consultan, desde «Seguimiento en Facturas» (D25). Si son tareas, serían dos pestañas más en Pendientes con su contador.
2. **H-047: ¿cuáles son las dos columnas de Báscula que el operario dijo que sobraban?** Mientras tanto: Báscula muestra todas las de D15.
3. **¿Qué significa el ícono de aviso en el valor de Almacenamiento?** Mientras tanto: la columna «Avisos» muestra un `Tag` «Aviso» provisional con su texto en el tooltip (los avisos de `P08/` D27: tasa pendiente, mínimo aplicado y los de F07 D32).
4. ~~¿Una anulada de Báscula, Guía o Montacargas que no se va a refacturar se queda en la cola?~~ **Resuelta el 2026-11-30 (D45):** no entra a la cola.

### 1.3 bis Respuesta del usuario durante BE-A (2026-11-30)

| # | Decisión | Fuente |
| --- | --- | --- |
| D45 | **Solo los borradores entran a «Otros servicios por facturar».** «Refacturar» (C-F08-27) solo existe para almacenamiento: con otra factura responde 400 «La factura … no tiene períodos de almacenamiento; genere de nuevo el cobro desde su operación.» (`BA/Billing/Commands/ReissueInvoice/ReissueInvoiceCommandHandler.cs:43-45`). Una anulada de Báscula, Guía o Montacargas no entra a la cola: su cobro se genera de nuevo desde la operación y ese borrador sí entra. Salen de la cola el motivo, el filtro `reason`, la columna Motivo, la acción «Refacturar» y `action`. Cambia D19, D22, D38 y D39 y resuelve la pregunta 4 | Usuario: «A: solo borradores» |

### 1.4 Qué reemplaza de `P08/` y de `P07A/`

| Decisión | Qué decía | Qué queda |
| --- | --- | --- |
| `P08/` D7 | El estado, filtro de su columna en Facturas | **Se mantiene** en Facturas (D14). En Pendientes, el motivo de los depósitos también es filtro de su columna (D21) |
| `P08/` D9 | Motivos de un depósito pendiente, con pestañas | **La regla se mantiene**; los motivos pasan de pestañas a filtro de la columna Motivo (D21) |
| `P08/` D28 | Contadores «Por facturar» en las pestañas de Facturas (C-F08-05) | **Reemplazada** por D17 y D31: sin contador; C-F08-05 se retira |
| `P08/` D38 | Columnas de Facturas, una por campo, con su contador | **Reemplazada en columnas y contador** por D14 a D17 y D30; se conservan la barra, «Exportar», `?tab=`/`?status=`/`?id=` (D57) y el menú ⋮ de la fila |
| `P08/` D39 | Drawer por secciones, subtítulo con el vencimiento | **Reemplazada en la forma** por D7 a D13, D33 y D34; se conservan las acciones de D44 en ⋮ y la marca de la línea ajustada |
| `P08/` D40 | «Facturar» con franja de una línea y «Vence el» en la franja | **Reemplazada en la forma** por D1 a D6 y D28; se conservan los campos, el bloqueo por tasa y el título de retenciones del cliente del depósito |
| `P08/` D45 | Pantalla Depósitos pendientes con pestañas por motivo | **Reemplazada** por D20 y D21: primera pestaña de Pendientes, motivo como filtro, acción por período |
| `P08/` D56 (2) | El editor de retenciones de «Facturar» no lleva «+ Agregar» | **Reemplazada** por D32 |
| `P08/` D57 | El tablero enlaza Facturas con `?status=` | **Se mantiene la lectura de `?status=`**; quien enlaza es «Seguimiento en Facturas» (D25); el tablero se retira (D43) |
| `P08/` §13.2 (menú) | Facturación: Dashboard, Facturas, Depósitos, Depósitos pendientes y Pagos | **Reemplazado** por D18: Pendientes, Facturas y Pagos |
| `P07A/` D34 | Pantalla `/billing/deposits` con pestañas Sin cliente, Sin tipo y Todos | **Se retira la pantalla** (D26, D36); sus pestañas Sin cliente y Sin tipo pasan a «Asignar cliente y tipo» (D24, D40); «Todos» sale: no hay pantalla de consulta de depósitos. **Se conserva el modal** `DepositClassificationDialog` |
| AF-109 | «Pendientes solo con trabajo pendiente» | **No se reabre**: se reinterpreta su pantalla como la pestaña «Depósitos por facturar» de Pendientes (`DEC-087`, §10) |

### 1.5 Qué se conserva, qué se mueve y qué se retira

| Qué | Destino |
| --- | --- |
| Regla de depósito pendiente, motivos, «Ver resumen», aviso de tasa, `PendingDepositExpansion`, `DepositSummaryDrawer` | Se conservan, en la pestaña «Depósitos por facturar» |
| Pestañas por motivo de Depósitos pendientes | Salen: filtro de la columna Motivo |
| Pantalla `/billing/pending-deposits` | Su contenido pasa a `PendingDepositsTab.vue`; la ruta redirige (D36) |
| Pantalla `/billing/deposits` y su pestaña «Todos» | Salen; «Sin cliente» y «Sin tipo» pasan a «Asignar cliente y tipo» con la columna Falta; la ruta redirige |
| Modal «Asignar cliente y tipo» (`DepositClassificationDialog`) | Se conserva, abierto desde la pestaña |
| Tablero `/billing` (KPI y clientes con mora) | Sale (D43); su ruta es Pendientes |
| Contador «Por facturar» de las pestañas de Facturas (C-F08-05) | Sale (D31) |
| Acciones de la fila y del drawer (`P08/` D44) | Se conservan, sin cambios |
| `?tab=`, `?status=`, `?id=` de Facturas (`P08/` D57) | Se conservan |

---

## 2. Contrato (parte 0)

Rigen `P08/` §2.0 y C-F01-00. Política de todos: `BillingAccess` (Admin y Facturación).

### 2.1 Índice

| ID | Endpoint | Cambio | Consume | Fase |
| --- | --- | --- | --- | --- |
| C-F08M-01 | `GET billing/pending/counts` | nuevo (D20, D25, D42) | Menú, pestañas de Pendientes y «Seguimiento en Facturas» | BE-A |
| C-F08M-02 | `GET billing/pending/other-services` | nuevo (D22, D38, D39) | Pendientes › Otros servicios por facturar | BE-A |
| C-F08M-03 | `GET billing/pending/to-number` | nuevo (D23, D38) | Pendientes › Por numerar | BE-A |
| C-F08M-04 | `GET billing/deposits` (C-F07A-08) | modificado: `missing` (D40) | Pendientes › Asignar cliente y tipo | BE-A |
| C-F08-01 | `GET billing/invoices/weighbridge` | modificado: `modality` varios (D41) | Facturas › Báscula | BE-A |
| C-F08-05 | `GET billing/invoices/to-invoice-counts` | **retirado** (D31) | — | BE-A |
| C-F08-06 | `GET billing/invoices/{id}` | sin cambio de backend; el frontend lee `items[].source` (D27) | Drawer | FE-A1 |
| C-F08-07 | `GET billing/invoices/{id}/issue-draft` | modificado: `lines[].source` (D27) | «Facturar» | BE-A |
| C-F07-54 | `GET billing/withholdings/types` | sin cambios; ahora lo llama el frontend (D32) | «Agregar retención» | FE-A1 |
| C-F08-17 | `GET billing/pending-deposits` | sin cambios (`reason` ya es filtro múltiple) | Pendientes › Depósitos por facturar | — |

### 2.2 Fichas

##### C-F08M-01 · `GET billing/pending/counts` (nuevo)
- **Petición:** sin parámetros. **Qué hace:** la cantidad de cada cola con las reglas de D21 (depósitos con la regla de `P08/` D9, uno por depósito), D38 y D40, y las de «Seguimiento en Facturas».
- **Respuesta 200:** `dataSchema(pendingCountsSchema)`: `{ "storageDeposits": 9, "otherServices": 4, "toNumber": 2, "assignments": 3, "total": 18, "approvedToSend": 1, "overdue": 2 }`. `total` suma las cuatro colas (no suma `approvedToSend` ni `overdue`). **Errores:** ninguno propio.

##### C-F08M-02 · `GET billing/pending/other-services` (nuevo)
- **Filtros:** `category` (`Weighbridge`, `ExitGuide`, `Forklift`; varios), `reference` (contiene, sobre tiquete, guía o placa), `dateFrom`/`dateTo` (día de la operación en Colombia), `billTo` (nombre o NIT). **Orden:** `date`, `total`, `since`; por omisión `since` asc.
- **Fila:** `{ "invoiceId": "…", "category": "Weighbridge", "reference": "T-48211", "referenceDetail": "ABC123", "date": "2026-11-27", "billTo": { "kind": "Registered", "customerId": "…", "name": "Cliente A", "idNumber": "900000001" }, "total": 125368, "since": "2026-11-27", "daysWaiting": 3 }`. `billTo` (y `recipient` en C-F08M-03) es `invoiceRecipientRefSchema`, el destinatario de las pestañas de Facturas, que también cubre al no registrado y al consumidor final. La acción es siempre «Facturar» (D45). `referenceDetail`: la placa en báscula y guía, el tipo de vehículo en montacargas.
- **Respuesta 200:** `{ data, pagination }`. **Errores:** los de C-F01-00.

##### C-F08M-03 · `GET billing/pending/to-number` (nuevo)
- **Filtros:** `category` (varios), `reference`, `dateFrom`/`dateTo`, `recipient` (nombre o NIT). **Orden:** `date`, `total`; por omisión `date` asc.
- **Fila:** `{ "invoiceId": "…", "category": "ExitGuide", "reference": "G-2210", "referenceDetail": "KLM456", "date": "2026-11-28", "recipient": { "kind": "Registered", … }, "total": 48000, "paymentMethod": "Cash", "daysWaiting": 2 }`.
- **Respuesta 200:** `{ data, pagination }`. **Errores:** los de C-F01-00. La acción usa C-F08-09 en modo «Asignar» (`P08/` D11).

##### C-F08M-04 · `GET billing/deposits` (modificado)
- **Qué cambia:** `missing` (`Customer`, `MerchandiseType`; varios) pasa a «alguno de»: sin `missing`, los depósitos sin cliente o sin tipo; con valores, los que tienen alguno de ellos sin asignar. El resto de filtros, el orden y la fila, como C-F07A-08.

##### C-F08-07 · `GET billing/invoices/{id}/issue-draft` (modificado)
- Cada línea suma `"source": "Agreement" | "ServiceRule" | "BasePrice" | "MinimumValue" | null` (D27).

##### C-F08-01 · `GET billing/invoices/weighbridge` (modificado)
- `modality`: uno o varios nombres separados por coma, igualdad sin mayúsculas ni tildes (D41).

##### C-F08-05 · retirado
- La ruta responde 404; `BillingControllerSurfaceTests` impide que vuelva.

### 2.3 Esquemas Zod

En `F/features/billing/contracts/`: `pending.ts` (nuevo) con `pendingCountsSchema`, `pendingCountsResponseSchema`, `pendingQueueCategorySchema`, `otherServicePendingRowSchema`, `otherServicesPendingQuerySchema`, `otherServicesPendingResponseSchema`, `toNumberPendingRowSchema`, `toNumberPendingQuerySchema` y `toNumberPendingResponseSchema`, con los campos de §2.2. `billingSourceSchema = z.enum(["Agreement", "ServiceRule", "BasePrice", "MinimumValue"]).nullable()` en `invoice.ts`, que `invoiceItemSchema` e `invoiceIssueLineSchema` suman como `source`. Sale `invoiceTabCountsSchema` e `invoiceTabCountsResponseSchema`. En `billing-deposit.ts`, la nota de `missing` cambia; la forma no.

---

## 3. Archivos que se tocan

### 3.1 Backend

| Fase | Archivos |
| --- | --- |
| BE-A | `BA/Billing/Common/Services/PendingQueues.cs` (nuevo, D38); `BA/Billing/Queries/GetPendingCounts/*`, `GetOtherServicesPending/*`, `GetToNumberPending/*` (nuevos, con `ListSorting` y `ListFilters`, `P08/` D56 (4)); `BA/Billing/Deposits/GetBillingDepositsQuery.cs` (D40); `BA/Billing/Queries/GetInvoiceIssueDraft/*` (`Source`, D27); `BA/Billing/Queries/GetWeighbridgeInvoices/GetWeighbridgeInvoicesQuery.cs` (D41); se borra `BA/Billing/Queries/GetInvoiceTabCounts/*` y su DTO; `B/Wms.Api/Controllers/v1/BillingController.cs` (rutas nuevas antes de `invoices/{id:guid}`; sale `to-invoice-counts`); pruebas en `Wms.Tests` (`PendingQueuesTests`) y `Wms.IntegrationTests` (una por endpoint nuevo o modificado, y la superficie) |

### 3.2 Frontend

| Fase | Archivos |
| --- | --- |
| FE-A1 | `F/features/billing/components/InvoiceIssueDialog.vue`, `InvoiceIssueLinesTable.vue`, `InvoiceWithholdingsEditor.vue` (D1 a D6, D28, D32); `InvoiceDetailDrawer.vue` con `InvoiceAmountsStrip.vue` (nuevo), `InvoiceOperationSection.vue`, `InvoiceLinesSection.vue`, `InvoiceWithholdingsSection.vue`, `InvoicePaymentsSection.vue` (D7 a D13, D33, D34); `utils/billing-source-label.ts` y `utils/storage-operation-layout.ts` (nuevos, puros, D27, D29); `utils/invoice-title.ts` (D33); `contracts/invoice.ts` e `invoice-issue.ts` (`source`); los simulados de facturas e `issue-draft` con `source`, una consolidada con TRM distinta por depósito y una con la tasa común |
| FE-A2 | `F/types/app-table.ts` y `F/components/app/AppDataTable.vue` (`secondFilter`, D30); `InvoiceWeighbridgeTable.vue`, `InvoiceExitGuideTable.vue`, `InvoiceForkliftTable.vue`, `InvoiceStorageTable.vue` (D15, D16, D41); `F/pages/billing/invoices/index.vue` (sin contador, D31); `composables/invoice.queries.ts` y `services/invoice.source.ts` y su simulado (sale `tabCounts`); `utils/invoice-export.ts` (el Excel sigue con una columna por campo) |
| FE-A3 | `F/pages/billing/index.vue` (Pendientes, reemplaza el tablero, D20, D25, D36); `components/PendingDepositsTab.vue` (de `F/pages/billing/pending-deposits/index.vue`), `OtherServicesPendingTab.vue`, `ToNumberPendingTab.vue`, `AssignmentsPendingTab.vue` (de `F/pages/billing/deposits/index.vue`), `PendingFollowUpLinks.vue` (nuevos); `PendingDepositExpansion.vue` (acción por período, D21); `contracts/pending.ts`, `services/pending.source.ts` y su simulado, `composables/pending.queries.ts` (nuevos); `utils/pending-reason.ts` (sale `PENDING_TABS`); `F/pages/billing/pending-deposits/index.vue` y `F/pages/billing/deposits/index.vue` (solo la redirección, D36); simulado de pruebas de `billing-deposit` (C-F08M-04) |
| Todas | `FT/unit/guards/mock-sources.spec.ts` (`MAQUETACION_PAGES`: suma `/billing`, sale `/billing/pending-deposits`); `FT/unit/guards/list-pattern-routes.ts` (`/billing` pasa de `OUTSIDE` a `PENDING` con `F08`; `/billing/deposits` y `/billing/pending-deposits` salen de sus listas al ser redirecciones); `FT/unit/billing/mocks.spec.ts` |

### 3.3 Docs

Este plan (estado de cada fase), `P08/` (§8 y §13 remiten aquí), `D/planes/README.md` (fila nueva), la matriz de seguimiento y, al aprobarse, `DEC-087` en `D/contexto/decisiones.md` (§10).

---

## 4. Esquema y migraciones

Ninguna. Ningún campo nuevo: `Source`, `ReissuedAsInvoiceId`, `FiscalNumberNotApplicable` y los de los depósitos ya existen.

---

## 5. Pruebas

- **Backend:** `PendingQueuesTests` (D38: borrador de báscula, anulada refacturada y no refacturada, montacargas «No aplica», contado pagado con y sin número, $ 0, almacenamiento excluido); integración de C-F08M-01 a C-F08M-04, C-F08-01 (`modality` con dos valores), C-F08-07 (`source`) y la superficie (C-F08-05 retirado). Las pruebas de C-F07A-08 que dependían de `missing` con «todos a la vez» se ajustan a «alguno de».
- **Frontend:** `billing-source-label.spec.ts`, `storage-operation-layout.spec.ts`, `invoice-title.spec.ts` (los tres casos de D33), `AppDataTable` con `secondFilter` (estado, consulta y «Limpiar filtros»), el diálogo «Facturar» («Agregar retención» y el aviso de $ 0), `pending-reason` sin pestañas, la acción por período de `PendingDepositExpansion` y `mocks.spec.ts` (los simulados nuevos pasan sus esquemas).

---

## 6. Casos QA

### 6.1 API (BE-A)

| ID | Regla | Precondición | Pasos | Resultado esperado |
| --- | --- | --- | --- | --- |
| QA2-F08M-001 | D38, D22, D45 | Un borrador de báscula a crédito, una báscula anulada, un borrador de almacenamiento, un montacargas «No aplica» y uno «Requiere factura» en Borrador | `GET billing/pending/other-services` | El borrador de báscula y el montacargas con factura; ni la anulada, ni el almacenamiento, ni la «No aplica» |
| QA2-F08M-002 | D38, D23 | Una báscula de contado pagada sin número, otra con número, una de $ 0 y un montacargas «No aplica» | `GET billing/pending/to-number` | Solo la primera |
| QA2-F08M-003 | D40 | Un depósito sin cliente, uno sin tipo, uno sin los dos y uno completo | `GET billing/deposits` sin `missing`; con `missing=Customer` | Tres; luego dos (sin cliente y sin los dos) |
| QA2-F08M-004 | D20, D25 | Los de 001 a 003 y los depósitos de QA2-F08-028 | `GET billing/pending/counts` | Cada cola con su cantidad; `total` es la suma de las cuatro; `approvedToSend` y `overdue` aparte |
| QA2-F08M-005 | D27 | Un borrador de almacenamiento con acuerdo | `GET …/issue-draft` | Cada línea con `source` |
| QA2-F08M-006 | D41 | Facturas de báscula de Importación y Exportación | `GET billing/invoices/weighbridge?modality=Importación,Exportación` | Las dos modalidades, ninguna otra |
| QA2-F08M-007 | D31 | — | `GET billing/invoices/to-invoice-counts` | 404 |

### 6.2 Navegador (I-08)

| ID | Regla | Pasos | Resultado esperado |
| --- | --- | --- | --- |
| QA2-F08M-011 | D1 a D6, D27, D28, D32 | «Facturar» en un almacenamiento con «Facturar a» distinto del cliente; agregar una retención; editar el total de una línea | Dos columnas; «Plazo de pago … (de {cliente})»; Método cálculo en cada línea; la retención nueva recalcula el saldo; sin «Estado al guardar» |
| QA2-F08M-012 | D3 | «Facturar» en una de $ 0 | Aviso de una línea; N.º «No aplica» |
| QA2-F08M-013 | D7 a D13, D29, D33, D34 | Abrir el drawer de una consolidada, de una con un depósito y de una báscula | Franja de montos con «Vence el»; pestañas con el contador de pagos; la consolidada con el `Tag` «{n} depósitos» y la columna que varía; báscula sin Retenciones; estados vacíos de una línea |
| QA2-F08M-014 | D14 a D17, D30, D41 | Recorrer las cuatro pestañas de Facturas; filtrar con los dos filtros de una columna agrupada; «Limpiar filtros» | Columnas agrupadas con sus filtros apilados; sin contador en las pestañas; «Exportar» con una columna por campo |
| QA2-F08M-015 | D18, D20, D36, D42 | Entrar como Facturación; abrir `/billing/pending-deposits` y `/billing/deposits` | Menú Pendientes (con contador), Facturas y Pagos; inicio en Pendientes; las dos rutas viejas abren su pestaña |
| QA2-F08M-016 | D21, D37 | «Depósitos por facturar»: filtrar por motivo; expandir; «Facturar» y «Refacturar» de un período | Motivo como filtro; acción por período; al facturar baja el contador de la pestaña y del menú |
| QA2-F08M-017 | D22, D23, D39 | «Otros servicios por facturar» y «Por numerar» | «Facturar» o «Asignar N.º SIIGO» en cada fila; hacerlo la saca de la cola |
| QA2-F08M-018 | D24, D40 | «Asignar cliente y tipo»: filtrar por Falta; asignar | El modal de F07; el depósito sale de la cola y, si abrió su período, aparece en «Depósitos por facturar» |
| QA2-F08M-019 | D25, D43 | «Seguimiento en Facturas» | «Aprobadas por enviar» y «Vencidas» abren Facturas con el estado filtrado |

QA2-F08-041, 042, 044, 048, 049 y 057 de `P08/` §6.2 se leen con este plan: 041 sin contador y con columnas agrupadas; 042 y 044 con la forma de D1 a D13; 048 y 049 en la pestaña «Depósitos por facturar», con el motivo como filtro; 057 con el menú de D18.

---

## 7. Fases

| Fase | Contenido | Criterio de salida | Estado |
| --- | --- | --- | --- |
| BE-A | Colas, contadores, `missing`, `source`, `modality` y retiro de C-F08-05 | QA2-F08M-001 a 007 en PASA por API; compuertas de `PM/` §6.1 | Hecha el 2026-11-30 (BE `f652bf6`; §7.1) |
| FE-A1 | «Facturar» y el drawer | Compuertas de `PM/` §6.2; lista de `PI/` §3 | Hecha el 2026-11-30 (FE `cedacba`; §7.2) |
| FE-A2 | Listados de Facturas | Igual | Hecha el 2026-11-30 (FE `e94d714`; §7.3) |
| FE-A3 | Pantalla Pendientes y redirecciones | Igual | Hecha el 2026-11-30 (FE `9ca5bb3`; §7.4) |
| Revisión | Revisión del usuario con la sesión simulada | Visto bueno | Hecha el 2026-12-01 con más ajustes (`H/` = `D/planes/sprint-11/qa-manual/hallazgos-UA-F08.md`): van en el plan de la ronda 2, [plan-cerrado-f2-f08-ajustes-ronda-2-2026-12-01.md](plan-cerrado-f2-f08-ajustes-ronda-2-2026-12-01.md), antes de I-08 |

BE-A y FE-A1 pueden correr en paralelo (el frontend copia el contrato de §2); FE-A2 y FE-A3 van después de FE-A1, una por turno.

### 7.1 BE-A — Colas y contadores
- **Decisiones:** D26, D27, D31, D38 a D41, D45. **Endpoints:** C-F08M-01 a C-F08M-04, C-F08-01, C-F08-05, C-F08-07. **Archivos:** §3.1.
- **Estado:** Hecha el 2026-11-30: BE `f652bf6` en `f2/f08-operacion-facturas`, sobre `b39e443`, con push; sin migración (`has-pending-model-changes` limpio). `GET billing/pending/counts`, `…/other-services` y `…/to-number` (reglas en `PendingQueues`, filas con `PendingServiceRows`, que reúsa `InvoiceOperations`); `missing` «alguno de» en `GET billing/deposits`, con la cola en `GetBillingDepositsHandler.ToAssign`; `source` en las líneas de `issue-draft`; `modality` de Báscula en varios nombres exactos; C-F08-05 retirado (`InvoiceTabs.ToInvoice` y `InvoiceTabCountsDto` borrados). Pruebas acotadas a lo tocado (feedback del usuario del 2026-11-29): `PendingQueuesTests` y `BillingControllerSurfaceTests` (33) en `Wms.Tests`; `F08.PendingQueuesTests` (nueva, 3), `BillingDepositsTests` (reescrita para D40), `InvoiceTabListsTests` (sin la de contadores; con la modalidad y `source`), `PendingDepositsTests` e `InvoiceIssueTests` en `Wms.IntegrationTests`, en verde. QA2-F08M-001 a 007 en PASA por API. La suite completa corre en I-08. Notas para FE-A2, FE-A3 e I-08:
  - **D45** (respuesta del usuario durante la fase): «Otros servicios por facturar» lleva solo borradores; la fila no trae `reason` ni `action`.
  - `billTo` (C-F08M-02) y `recipient` (C-F08M-03) son `invoiceRecipientRefSchema` (`kind`, `customerId`, `name`, `idNumber`), no `{ id, name, idNumber }`.
  - «Por numerar» excluye las de almacenamiento (`InvoiceTabs.Storage`), además de la regla de D38.
  - `modality` de Báscula ya no es «contiene»: FE-A2 manda los nombres completos del catálogo, separados por coma.
  - `GET billing/deposits` ya no lista los depósitos completos: «Todos» de `/billing/deposits` deja de funcionar en `fase-2` cuando esta rama se fusione; FE-A3 lo retira (D36).

### 7.2 FE-A1 — «Facturar» y el detalle
- **Decisiones:** D1 a D13, D27 a D29, D32 a D35. **Endpoints que maqueta:** C-F08-06 y C-F08-07 con `source`, C-F07-54. **Archivos:** §3.2 «FE-A1».
- **Estado:** Hecha el 2026-11-30: FE `cedacba` en `f2/f08-operacion-facturas`, sobre `fda55d3`, con push. «Facturar» a dos columnas con el plazo «(de {cliente})» (D28), «Método cálculo», aviso de $ 0, «Agregar retención» con los tipos que la factura no tiene y resumen vertical; drawer con la franja de montos y «Vence el» (D34), pestañas Detalle · Pagos (n) · Historial, título de D33 y la variante de varios depósitos con `storageOperationLayout`. `yarn test` 195 → 197 archivos (1146 → 1158), en verde; build 0; lint 298 errores, igual que antes, ninguno en archivos nuevos. Verificado en el navegador, claro y oscuro. Notas para FE-A2, FE-A3 e I-08:
  - Aditivos fuera de §3.2: `AppCrudDialog` suma el slot `subtitle` (el `Tag` de modalidad), `AppDetailSection` el slot `titleEnd` (el `Tag` «{n} depósitos»), `InvoiceRecipientSelect` emite `change`, y `InvoiceEmptyLine.vue` es el estado vacío de una línea.
  - El borrador (C-F08-07) no trae la modalidad: el diálogo la lee del detalle y parte `contextLabel` en « · » para ubicar el `Tag`. I-08 (1) lo revisa contra el API; si el texto cambia, conviene sumar la modalidad al borrador.
  - FE-A2 retira `toInvoiceCounts`, `invoiceTabCountsSchema` y su comprobación en `mocks.spec.ts`. Factura simulada nueva FE-10262 (`MOCK_INVOICE_IDS.consolidatedMixedTrm`): consolidada, enviada, dos depósitos con TRM distinta; suma una fila en Almacenamiento.
  - I-08 (1): `invoice.http.ts` suma `withholdingTypes()` (C-F07-54). `lines[].source` ya lo devuelve el backend desde BE-A.

### 7.3 FE-A2 — Listados de Facturas
- **Decisiones:** D14 a D17, D30, D31, D41. **Archivos:** §3.2 «FE-A2».
- **Estado:** Hecha el 2026-11-30: FE `e94d714` en `f2/f08-operacion-facturas`, sobre `cedacba`, con push. `secondFilter` en `AppColumn` y `AppDataTable` (D30, aditivo); las cuatro tablas con las columnas agrupadas y las celdas de D15 y D16 (`InvoiceNumberStatusCell`, `InvoiceAmountCell`, `InvoiceRecipientCell`, `utils/invoice-columns.ts`), la «D» de duplicada, «Sin IVA» y el `Tag` «Aviso» provisional; modalidad de Báscula como filtro múltiple (D41); sin contadores (D31: salen el esquema, `toInvoiceCounts()` y su consulta). Pruebas acotadas: 10 archivos, 89 pruebas en verde (`AppDataTable.spec.ts` 11 → 15, `invoice-tab-tables.spec.ts` nueva con 5, `mocks.spec.ts` 31 → 32, guardias 37); eslint de lo tocado sin errores; build 0. Navegador a 1280 px: las cuatro pestañas sin desplazamiento horizontal y los filtros apilados a todo el ancho (R4). Notas para FE-A3 e I-08:
  - **Orden:** cada columna agrupada ordena por un solo campo; en Báscula y Guía ya no se ordena por tiquete, salida ni saldo.
  - Las modalidades del filtro salen de `invoiceSource.modalities()` (C-F07-53) con su simulado (Importación, Exportación, Otros y Depósito por Inspección), porque `useModalities()` de F07 llama al API real y en la sesión simulada cierra la sesión. Las facturas simuladas con «Solo báscula» pasaron a «Otros».
  - FE-A3 puede reusar `secondFilter` e `InvoiceRecipientCell`.
  - I-08 (1): `invoice.http.ts` implementa `modalities()` con `serviceRateSource.modalities()` y no lleva `to-invoice-counts`.

### 7.4 FE-A3 — Pendientes
- **Decisiones:** D19 a D25, D36, D37, D39, D40, D42 a D44. **Endpoints que maqueta:** C-F08M-01 a C-F08M-04, C-F08-17, C-F08-09, C-F08-27 (reúsa los diálogos de FE-1). **Archivos:** §3.2 «FE-A3». El menú no cambia aquí: «Dashboard» ya lleva a `/billing`, que pasa a ser Pendientes.
- **Estado:** Hecha el 2026-11-30: FE `9ca5bb3` en `f2/f08-operacion-facturas`, sobre `e94d714`, con push. `/billing` es Pendientes (reemplaza el tablero) con `?tab=` y las cuatro pestañas con contador, línea de ayuda, filtros, «Exportar» y acción por fila; «Seguimiento en Facturas» con sus cantidades. «Depósitos por facturar» con el motivo como filtro, D37 en el botón de la fila y acción por período; «Otros servicios por facturar» (solo borradores, D45) y «Por numerar» sobre `pending.source.ts` simulado; «Asignar cliente y tipo» sobre la fuente real. Las consultas de Pendientes van bajo la clave `['billing']`, así que cada acción baja el contador. `/billing/pending-deposits` y `/billing/deposits` redirigen. Pruebas acotadas: 13 archivos, 100 pruebas en verde (`pending-reason` reescrita, `pending-queues` y `PendingDepositExpansion` nuevas, `mocks.spec.ts` 32 → 37, `billing-deposits`, `DepositClassificationDialog` y guardias); eslint de los 25 archivos tocados sin errores; build 0. Verificado en el navegador: facturar, asignar el N.º y asignar cliente sacan el registro de su cola y bajan el contador. Notas para la revisión e I-08:
  - Guardias: como el menú aún enlaza las rutas viejas, `/billing/deposits` y `/billing/pending-deposits` quedan en `OUTSIDE` y `TITLE_RULE_EXEMPT` como redirecciones (no «salen de sus listas», como decía §3.2); `/billing` pasa a `PENDING`.
  - `missing` de `billingDepositListQuerySchema` pasa a lista separada por coma (solo el tipo de la consulta).
  - **Limitación de la revisión:** «Asignar cliente y tipo» usa la fuente real; con la sesión simulada sin API se ve en 0 y vacía, y con el API encendido la llamada sin token cierra la sesión. Se revisa con datos en I-08 (1).
  - I-08 (1): `pending.http.ts`, cambiar la línea de `pending.source.ts`, borrar `pending.mock.ts` y sacar `/billing` de `MAQUETACION_PAGES`. I-08 (2): menú de D18 con el contador `total`, sacar las dos redirecciones del menú y de las guardias, `/billing` a `PATTERN`, y borrar `useBillingDashboard`, `BILLING_DEPOSIT_TABS` y `useBillingDepositCount`.

### 7.5 Revisión del usuario
Con FE-A1 a FE-A3 cerradas y con push, el usuario revisa en `yarn dev` con `?roles=Admin,Billing`: `/billing` (las cuatro pestañas), `/billing/invoices` (las cuatro pestañas, el drawer y «Facturar») y las redirecciones. Si pide más ajustes, van en una sección nueva de este plan y se ejecutan antes de I-08.

**Hecha el 2026-12-01.** El usuario pidió una segunda ronda (estados, detalle en página, Pendientes y Facturas como lista con panel, Pagos por servicio). Por su tamaño va en un plan aparte, [plan-cerrado-f2-f08-ajustes-ronda-2-2026-12-01.md](plan-cerrado-f2-f08-ajustes-ronda-2-2026-12-01.md), que dice qué decisiones de este plan reemplaza (su §1.5); se ejecuta antes de I-08.

### 7.6 Cambios a I-08 (`P08/` §13)
- **I-08 (1):** `pending.http.ts` (C-F08M-01 a C-F08M-03); `invoice.http.ts` sin `to-invoice-counts`; `/billing` sale de `MAQUETACION_PAGES`. Casos QA2-F08M-011 a 019 en el navegador, con los de `P08/` releídos como dice §6.2.
- **I-08 (2):** menú de D18 (Pendientes con `badgeKey`, Facturas y Pagos); se borran el tablero (`useBillingDashboard`, los endpoints de D43 tras `git grep`), `PENDING_TABS` y lo que quede sin uso de `/billing/deposits`; `/billing` pasa a `PATTERN` en las guardias.

---

## 8. Riesgos

| # | Riesgo | Mitigación |
| --- | --- | --- |
| R1 | Contar los depósitos por facturar con la regla de `P08/` D9 en cada carga del menú | C-F08M-01 cuenta sin traer las filas; la consulta se cachea en TanStack y se invalida solo tras las acciones (D42) |
| R2 | Cambiar `missing` a «alguno de» rompe un consumidor de C-F07A-08 | Solo lo usaba `/billing/deposits`, que se retira; `git grep` antes de cambiarlo |
| R3 | Una anulada de un servicio que no es almacenamiento se quedaría en la cola sin poder refacturarse | Resuelto por D45: no entra |
| R4 | Dos filtros en una celda estrechan la columna | `secondFilter` debajo del primero, a todo el ancho de la columna; verificación en el navegador a 1280 px |
| R5 | Retirar el tablero quita «Clientes con mora» y los KPI del mes | Lo dice D43; la mora sigue bloqueando al cliente y «Facturación anual» da el mes |

---

## 9. Fuera de alcance

- Las reglas de dinero, «Facturar» en el backend, los pagos y los reportes de F08: no cambian.
- Pantallas para «Aprobada por enviar» y «Vencida» como colas (pregunta 1).
- El preset del tema: el primario y los colores de estado ya son los del proyecto.

---

## 10. Cambios a otros documentos del hub (se aplican al aprobarse este plan)

1. **`D/contexto/decisiones.md`**, después de `DEC-086`: «**DEC-087 — Pendientes de facturación: una pantalla con cuatro colas** (2026-11-30). La pantalla de AF-109 (depósitos pendientes, `DEC-053`, `DEC-080`) se reinterpreta, sin reabrir el análisis, como la primera pestaña de «Pendientes», la pantalla de inicio de Facturación, que reúne lo que falta por hacer en cuatro colas: depósitos por facturar, otros servicios por facturar (borradores a crédito y anuladas sin refacturar de báscula, guía y montacargas con factura), facturas de contado por numerar y depósitos por asignar cliente y tipo. Los motivos de un depósito son un filtro de su columna, no pestañas. Se retiran el tablero de Facturación y la vista de depósitos de F07 (sus pestañas Sin cliente y Sin tipo pasan a la cola «Asignar cliente y tipo»; se conserva su modal). Fuente: el usuario, 2026-11-30. Plan: `planes/sprint-11/f08-operacion-facturas/plan-cerrado-f2-f08-ajustes-maquetacion-2026-11-30.md`.»
2. **`D/contexto/patrones-de-interfaz.md`**, §4, fila de F08 (I-08 (2), junto con el cambio 4 de `P08/` §10): las excepciones aprobadas pasan a ser D7 de `P08/` (estado como filtro en Facturas) y D21 de este plan (motivo como filtro en «Depósitos por facturar»), y D12 de `P08/`.

---

## 11. Mensajes de commit sugeridos

- BE-A: `feat(facturacion): colas de pendientes, contadores y filtros de la revisión de la maqueta (DEC-080, DEC-087, F08)`
- FE-A1: `feat(facturacion): facturar y detalle de factura con el diseño de la revisión (DEC-080, F08)`
- FE-A2: `feat(facturacion): columnas agrupadas con filtros apilados en Facturas (DEC-080, F08)`
- FE-A3: `feat(facturacion): pantalla Pendientes con cuatro colas; se retiran el tablero y la vista de depósitos (DEC-080, DEC-087, F08)`
- Docs (aprobación): `docs(f08): plan de ajustes de la maquetación y DEC-087 (sprint 11)`

---

## 12. Estado

Propuesto y aprobado el 2026-11-30 («Apruebo el plan»). `DEC-087` agregada a `contexto/decisiones.md`. Fases en §7.
