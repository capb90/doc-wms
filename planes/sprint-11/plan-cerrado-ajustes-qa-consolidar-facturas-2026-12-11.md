# Plan cerrado — Ajustes de la QA de «Consolidar facturas»

> **Fecha:** 11 de diciembre de 2026.
>
> **Estado:** **aprobado y ejecutado el 2026-12-11** (BE `0ca6f3a9`, FE `1de777c`, docs `1c43e72`, `DEC-113`); falta la QA del usuario y su aprobación para fusionar en `develop`.
>
> **Aprobación:** Con las respuestas a P1 y P2, lo último que faltaba, el usuario cerró el plan:
> - P1: «La opción B, pero dejar el mensaje del "Cliente Cobro …" encima de la tabla de líneas como estaba y los demás mensajes ponerlos en el footer pero con el mismo icono de warning y quitar el Ir al campo, solo dejar el mensaje pequeño».
> - P2: «queda la opción B, "Servicio" de varias opciones».
> - El usuario ya respondió el 2026-12-11:
>   - el punto 6 queda como está;
>   - en el punto 10 basta con «Detalle» y salen las observaciones (P3);
>   - el resumen sigue la propuesta de Stitch, con la «X» (P4).
> - Para P1 y P2 pidió ver primero el diseño, antes de decidir. Está en el lienzo «Ajustes QA Consolidar facturas · avisos y filtros» (artefacto privado del usuario, `https://claude.ai/artifact/GZwLesUhiNV9Cm6koeqNCU`, slug `7e125e38-0208-4322-8bb8-b96a543f3f5d`), que tiene seis tableros:
>   - **P1 (avisos):** opción A, arriba, y opción B, en el pie (este tablero se ajustó después a la opción elegida);
>   - **resumen:** el de Stitch, a crédito, con la «X» y el popover junto al ✎;
>   - **P2 (filtro «Servicio»):** opción A, de una sola opción, y opción B, de varias;
>   - **buscador:** el del filtro «Depósito».
> - Cada fase correrá en su propia sesión (Opus 5.5, esfuerzo alto), lanzada por la sesión orquestadora, que registrará aquí el cierre de cada fase.
> - Las notas de cierre irán en `code_workspace/.orquestacion/ajustes-qa-consolidar-facturas/`, fuera de git.
>
> **Origen:** la QA local del usuario del 2026-12-11 sobre la rama `ac/ajustes-demo-facturacion`, después del plan `planes/sprint-11/plan-cerrado-consolidar-facturas-2026-12-11.md` (`DEC-112`). Pidió 10 ajustes, con capturas:
> 1. «Las alertas como la de la imagen deben salir en 1 solo sitio» (la captura es «Factura de contado ya pagada: los valores no se modifican.»).
> 2. «Quitar estas badge con el numero de lineas» (el número junto a «Líneas»).
> 3. «En las retenciones agregar un boton con icono de "X" para eliminarlas de forma rapida, aumentar un poco el ancho del modal para que el resumen tambien se amplie el ancho».
> 4. «El popover de retenciones que se abra junto a cada boton de editar».
> 5. «Evaluar si es posible poner los filtros en las columnas de la tabla para las consolidadas paso 1 de la tabla PERO que tengan el mismo comportamiento. Tambien deben contener buscadores, porque que pasa cuando son bastantes depositos?».
> 6. Una pregunta: en Almacenamiento, con el depósito 2026BA00001 elegido, ese depósito «vuelve a aparecer» en la tabla. ¿Es otro depósito del cliente o solo una referencia?
> 7. Una pregunta: «Facturar» del mismo depósito trae una línea más, «Servicio de montacargas — Tractomula». ¿Cómo quedó consolidada?
> 8. «En consolidadas por servicio y almacenamiento quitar el badge con el numero, ademas no coicide con la seleccion, dice 8 y en la tabla salen 5 de 5».
> 9. «Para el resumen que aparece en el lado derecho de los modals utilizar esta propuesta de rediseño» en Stitch (`https://stitch.google.com/projects/18854967828955927`).
> 10. «Al facturar un consolidado por servicio, no aparece el detalle ni las observaciones y agregar un helper en las observaciones para saber diferenciar con el detalle».
>
> **Base:** BE `88b91787`, FE `54eddbe` y docs `752bebd`. Los dos repos de código están limpios, en la rama `ac/ajustes-demo-facturacion`. El API (5281) y el frontend (3000) siguen corriendo.
>
> **Rama:** la misma, `ac/ajustes-demo-facturacion`. La fusión de toda la rama en `develop` sigue esperando la aprobación del usuario.
>
> **Backend:** cambia solo para el punto 10, un cambio aditivo de C-ACF-06. **Migración:** ninguna.
>
> **Rutas:** `B/` = `Backend/wms-api/`, `F/` = `Frontend/wms/`, `D/` = `docs/`, `FB/` = `F/app/features/billing/`.

## 1. Estado actual (con su fuente)

| Punto | Hoy | Fuente |
| --- | --- | --- |
| 1. Avisos | Los avisos de una línea («Factura de contado ya pagada…», «Factura de $ 0…» y el aviso de D15 con su enlace) van en el slot `notice`, sobre la tabla de «Líneas». El error del API va arriba del formulario, en el `Message` de `AppCrudDialog`. El estado de lo que falta va en el pie. Son tres lugares | `FB/components/InvoiceIssueForm.vue:509-538`; `InvoiceGroupIssueForm.vue:182-185`; `F/app/components/app/AppCrudDialog.vue:222` |
| 2 y 8. Números junto al título | Un `Badge` con el número de líneas junto a «Líneas», y otro en el título de la tabla del paso 1 con todos los cobros del cliente, del depósito o del destinatario, sin filtros. El pie «k de n» cuenta lo marcado y lo visible, ya filtrado. Los chips de servicio cuentan sin los filtros de fecha y de depósito. Por eso, con un rango de fechas puesto, el título dice 8 y el pie «5 de 5» | `FB/components/InvoiceIssueLinesTable.vue:48`; `ConsolidationChargesStep.vue:306,416`; `FB/utils/consolidation.ts:214-220,294-297`; `useConsolidationState.ts:88` |
| 3. Retenciones y ancho | Cada retención lleva solo ✎. «Quitar» está dentro del popover. El modal `large` mide `min(75rem, 95vw)`, unos 1.050 px con la raíz de 14 px, y el lateral 21,25 rem, unos 297,5 px | `InvoiceWithholdingsEditor.vue:185,287`; `AppCrudDialog.vue:190`; `InvoiceIssueLayout.vue:52-54` |
| 4. Popover de retenciones | Se ancla al bloque, no a la línea: anclado a la línea tapaba las de abajo (desvío 1 de FE-2 de «Facturar» compacto) | `InvoiceWithholdingsEditor.vue:109-143` |
| 5. Filtros del paso 1 | Van sobre la tabla: chips de servicio (una sola elección), «Fechas» (rango) y, solo en Otros servicios a crédito, «Depósitos». Al cambiar un filtro se marca todo lo visible (D4 de `DEC-112`). Ni el `Listbox` de «Depósitos» ni el `Select` «Depósito» de Almacenamiento tienen buscador | `ConsolidationChargesStep.vue:188-199,308-334`; `F/app/components/app/AppFilterChip.vue:126-136` |
| 5. Filtros en la columna de `DEC-111` | `AppDataTableFilter` (texto, lista, varias opciones y rango de fechas) en el slot `#filter` de cada `Column`, con `filter-display="row"`. El filtrado lo hace la página, y PrimeVue no filtra. No tiene buscador en las listas ni opciones deshabilitadas. No avisa con un evento al cambiar; se observa `applied` | `F/app/components/app/AppDataTableFilter.vue:24-79`; `F/app/composables/useColumnFilters.ts:74-120` |
| 6. El depósito en la tabla | En Almacenamiento, la `reference` de un período es el N.º de su depósito y `referenceDetail` son sus fechas (C-CF-01). Por eso la fila del período dice «2026BA00001» en «Referencia», el mismo depósito elegido. **No es otro depósito.** La tabla solo trae los cobros de ese depósito: Almacenamiento es un depósito por factura (D5) | `be-1-cierre.md`; captura de la sesión orquestadora del 2026-12-11 |
| 6. Un cliente con varios depósitos | **En Almacenamiento**, «Cliente» dice cuántos depósitos tiene para consolidar («n depósitos»). «Depósito» los lista todos, cada uno con «n cobros», pero solo los que tienen 2 o más cobros a crédito sin facturar. La tabla muestra los cobros del depósito elegido, y cada depósito es su propia factura. **En Otros servicios a crédito**, la tabla trae los cobros de todos los depósitos del cliente juntos, con la columna «Depósito». Por ejemplo, «Cliente Cobro Ejemplo» tiene ahí montacargas de 2026BA00001 y de 2026BA00017, y la guía 2026S00014, que es de 2026BA00002 y de 2026BA00013. Los períodos no entran en Otros servicios | `FB/utils/consolidation.ts:54-126`; captura de la sesión orquestadora del 2026-12-11 |
| 7. La línea del montacargas | Es el **borrador refacturado** de `QA-CF-05`. En la fase I se consolidó el período 1 con el montacargas ABC122 en una sola factura, que luego se anuló y se refacturó para probar QA-CF-14. Refacturar una factura unida trae todas sus líneas: período ($ 59.500) + montacargas ($ 261.800) = $ 321.300. Es lo esperado (`DEC-109`: «Una unida ya facturada se corrige anulando y refacturando») | `informe-qa-consolidar-facturas-2026-12-11.md` (QA-CF-05, QA-CF-14 y §6) |
| 9. Resumen | La tarjeta «Resumen» de `InvoiceIssueSummaryCard` la usan los dos formularios. El usuario pasó el diseño de Stitch como HTML («Resumen de factura — Desglosada alineada»), y le falta la «X» | `FB/components/InvoiceIssueSummaryCard.vue`; el HTML del usuario |
| 10. Detalle y observaciones | **Los dos se imprimen en el PDF:** «DETALLE:» después de los totales y «OBSERVACIONES:» al final, después de los pagos. La nota interna es otro campo, `InternalNotes`, sin interfaz | `B/Wms.Application/Billing/Common/Services/InvoicePdfService.cs:166-189`; `B/Wms.Domain/Entities/Billing/Invoice.cs:62-64` |
| 10. El grupo de contado | `POST billing/invoice-groups` (C-ACF-06) recibe solo `invoiceIds`, `invoiceNumber` y `recipient`, y no toca ni el detalle ni las observaciones. Los cobros de contado tienen el detalle nulo, y sus observaciones traen un texto del sistema con un identificador interno («Servicio de Báscula - Service Record: {GUID}»). **El PDF de cada cobro agrupado imprime hoy ese texto como «OBSERVACIONES».** «Facturar» lo borra desde la decisión «Empezar vacío» (FE `54eddbe`) | `B/…/InvoiceGroups/CreateInvoiceGroup.cs:21-113`; `B/…/ProcessWeighingOnlyPaymentHandler.cs:106`; `EndForkliftUseCommandHandler.cs:129-131`; `ExitGuideIssuer.cs:114-116` |
| 10. La ayuda | «Detalle» tiene ayuda: «El texto que describe el cobro en la factura; se precarga con el del borrador. Hasta 1.000 caracteres.». «Observaciones» no tiene (500 caracteres) | `InvoiceIssueForm.vue:545,568-582` |

## 2. Decisiones

Las decisiones con «(P*n*)» salen de una respuesta de §9; las cuatro están respondidas.

### Punto 1 — Los avisos en un solo lugar (P1: opción B ajustada)

**D1 — El aviso de D15 se queda sobre «Líneas»; los demás avisos van al pie, con el ícono de advertencia.** El tablero de referencia es el de P1, opción B, del lienzo, ajustado a esta decisión.
- **Sobre la tabla de «Líneas»** (slot `notice`) queda solo el aviso de D15, como hoy, con su enlace. Ejemplo: «Cliente Cobro Ejemplo tiene 8 cobros pagados sin N.º SIIGO. Consolidar en una factura →».
- **Al pie, a la izquierda,** encima del estado de lo que falta, van los demás avisos. Cada uno es una línea de texto pequeño (el tamaño del estado, 0,875 rem) con el mismo ícono ámbar del estado (`pi pi-exclamation-circle`):
  - «Factura de contado ya pagada: los valores no se modifican.»;
  - el de la factura de $ 0.

  Dejan de ser `Message`.
- **El estado de lo que falta pierde «Ir al campo».** Queda solo el mensaje pequeño, con «(y n más)» cuando faltan más.
  - «Ir a Tasas de cambio» se queda, porque la tasa no se registra en el formulario.
  - Sin faltantes, sigue «Listo para facturar. … $ X» con el check verde, y los avisos siguen encima.
- **Vale para** «Facturar», para el paso 2 a crédito y para el paso 2 de contado (`InvoiceGroupIssueForm`). En el paso 1, la nota bajo la tabla no es un aviso y se queda.
- **El error del API** sigue arriba del formulario (`AppCrudDialog`).

### Punto 2 y 8 — Sin números junto a los títulos

**D2 — Sale el número junto a «Líneas»**, en los dos formularios (`invoice-issue-lines-count`).

**D3 — Sale el número del título de la tabla del paso 1** (`consolidation-charges-count`), en las tres variantes.
- El único contador es el pie «k de n».
- Los números de las opciones de «Servicio» (D7) se cuentan con los demás filtros puestos. Así siempre cuadran con la tabla.

### Punto 3 y 4 — Retenciones y ancho

**D4 — Una «X» para quitar cada retención.** Cada fila lleva, a la derecha del ✎, un botón con `pi pi-times`, `text`, `rounded` y `severity="danger"`, con `aria-label` «Quitar {tipo}».
- Quita la retención al instante, sin confirmación. Se puede volver a agregar con «+ Agregar».
- «Quitar» sigue también dentro del popover.

**D5 — El popover se abre junto al botón que lo abre:** junto al ✎ de cada fila al editar, y junto a «+ Agregar» al agregar. Esto revierte el desvío 1 de FE-2 de «Facturar» compacto. Si tapa las filas de abajo mientras está abierto, se acepta: el usuario lo pidió así.

**D6 — Más ancho para «Facturar» y «Consolidar facturas».**
- `AppCrudDialog` recibe un tamaño nuevo, `xlarge`: `min(82rem, 95vw)`, unos 1.148 px con la raíz de 14 px. Lo usan solo `InvoiceIssueDialog` e `InvoiceConsolidationDialog`. El `large` de los demás modales no cambia.
- El lateral pasa de 21,25 rem a 24 rem, unos 336 px. La columna principal también crece, de unos 753 a unos 812 px.
- Se mantiene «por debajo de 64 rem, el lateral va debajo».

### Punto 5 — Filtros en la columna, con el comportamiento de D4 (P2)

**D7 — Los filtros del paso 1 pasan a la fila de filtros de cada columna**, con `AppDataTableFilter` en el slot `#filter` (`filter-display="row"`). Salen los chips, «Fechas» y «Depósitos» de encima de la tabla.
- **Servicio (P2: opción B):** un `MultiSelect` de varias opciones. Sus opciones son «Báscula», «Guía de salida», «Montacargas» y, solo en Almacenamiento, «Almacenamiento», cada una con su cantidad a la derecha.
  - **Sin ninguna marcada** son todos, y el control dice «Todos». Con una, su nombre; con dos o más, «n seleccionados».
  - **El encabezado** lleva la casilla de todos, la de PrimeVue.
  - **Las cantidades** se cuentan con los demás filtros puestos.
  - **Una opción en 0** sale deshabilitada, salvo que ya esté marcada, para poder desmarcarla.
  - **En el estado,** `service` de `IConsolidationFilters` pasa a ser un arreglo; el arreglo vacío es «todos».
- **Fecha:** un rango de días.
- **Referencia:** texto, sobre la referencia y el detalle, con 300 ms de espera.
- **Depósito**, solo en Otros servicios a crédito: varias opciones **con buscador**, por N.º y por documento.
- **Total y Valor pagado:** sin filtro.
- **«Limpiar filtros»** va a la derecha del título de la tabla y solo sale con algún filtro puesto.
- **D4 de `DEC-112` no cambia:** al cambiar cualquier filtro, incluido el texto al aplicarse, se marca todo lo visible. Lo marcado es lo marcado y visible. El filtrado lo sigue haciendo `utils/consolidation.ts`, no PrimeVue (`dtFilters` sin valor).
- **La nota bajo la tabla** pasa a decir «Al filtrar una columna se marcan todos los cobros a la vista; los que no se ven no entran en la factura.».

**D8 — Buscadores.**
- `AppDataTableFilter` recibe props opcionales para el buscador (`filter` y `filter-fields`) y para las opciones deshabilitadas, sin cambiar las tablas que ya lo usan.
- El `Select` «Depósito» de Almacenamiento lleva buscador por N.º y por documento, como ya lo tienen «Cliente» y «Facturar a».

### Punto 6 — El depósito en la tabla de Almacenamiento

**D9 — Sin cambio.** El usuario: «Déjalo como está, solo quería aclarar». La fila del período sigue con el N.º de su depósito en «Referencia». Lo que pasa con un cliente de varios depósitos está en §1.

### Punto 7 — La línea del montacargas

**D10 — Sin cambio.** Es la refacturación de una factura consolidada, que trae todas sus líneas (§1). Se le explica al usuario.

### Punto 9 — El resumen con el diseño de Stitch

**D11 — La tarjeta «Resumen» de los dos formularios sigue la propuesta de Stitch («Desglosada alineada»), con la «X» de D4.** El tablero de referencia es el del resumen a crédito en el lienzo.
- **Tres bloques en la misma tarjeta:**
  1. «Resumen»: Subtotal, IVA y, tras una línea, «Total factura» en negrita.
  2. «Retenciones», sobre fondo blanco con una línea arriba.
  3. «Neto a recibir» al pie, sobre un verde muy claro, con el valor grande en el primario.
- **De contado,** el segundo bloque es «Pagos» y el pie es «Saldo».
- **Una sola grilla de tres columnas** (texto, valor y acciones), de modo que todos los valores quedan alineados. La columna de acciones va vacía en las filas sin botones.
- **Cada retención:**
  - su nombre, con el porcentaje en una etiqueta gris;
  - el valor en rojo con «−»;
  - ✎ y la «X», los dos de solo icono.

  Un nombre largo se corta con «…» y lo muestra completo al pasar el cursor.
- **El encabezado de «Retenciones»** lleva la etiqueta «Acuerdo del cliente» y, a la derecha, «+ Agregar». Al pasar el cursor por la etiqueta se ve «Según el acuerdo de {cliente}».
- **Debajo de las retenciones** va «Total retenciones», con una línea punteada arriba.
- **Del diseño de Stitch** se toman la disposición, la jerarquía y los textos. Se usan PrimeVue, Roboto y los tokens de la app (PI-31), no Inter ni los colores en hexadecimal de Stitch.
- **No cambian** ni las cuentas ni lo que muestra la tarjeta.

### Punto 10 — Solo «Detalle», sin observaciones (P3)

El usuario: «No es necesario dos, dejar entonces solo el detalle, quitar las observaciones».

**D12 — «Facturar» y los dos pasos 2 llevan solo «Detalle».**
- **Sale «+ Agregar observaciones»**, también de «Facturar». Al facturar, las observaciones se envían en nulo, como hoy cuando el campo queda vacío (decisión «Empezar vacío»).
- **El paso 2 de contado** suma la sección «Detalle», vacía al empezar, porque los cobros de contado no tienen detalle.
- **Al facturar,** C-ACF-06 recibe `detail` y el backend lo copia en **cada** factura del grupo, porque cada cobro tiene su propio PDF. Sin migración.
- **Las observaciones de cada factura del grupo quedan en nulo,** como en «Facturar». Así deja de imprimirse el texto del sistema con el identificador interno («Servicio de Báscula - Service Record: …»).
- **Deshacer el grupo** no revierte el detalle copiado. Si el cobro vuelve a facturarse, se reemplaza.
- **El tope** es de 1.000 caracteres, el mismo de «Facturar».
- **La sección «Detalle»** se extrae de `InvoiceIssueForm` a un componente que usan los dos formularios.
- **Las facturas que ya tienen observaciones** las siguen mostrando en su página y en el PDF. «Editar» de una factura emitida no cambia (§8).

**D13 — La ayuda de «Detalle» dice dónde sale:** «Describe lo que se factura. Se imprime en la factura, debajo de los totales. Hasta 1.000 caracteres.»

## 3. Contratos

- **C-ACF-06** (`POST billing/invoice-groups`), cambio aditivo: `detail` (texto o nulo, hasta 1.000). Sin él, o en nulo, el detalle no cambia. Las observaciones de cada factura del grupo quedan en nulo.
- **C-CF-01** no cambia.

## 4. Archivos

| Fase | Archivos (principales) |
| --- | --- |
| BE-1 | **Cambian:**<br>• `B/Wms.Application/Billing/Commands/InvoiceGroups/CreateInvoiceGroup.cs` (el comando, el validador y el manejador)<br>• lo mínimo de `B/Wms.Domain/Entities/Billing/Invoice.cs` para fijar el detalle y dejar las observaciones en nulo al entrar al grupo, con las reglas de `IssuePaidCashSale`<br>• `B/Wms.Api/Controllers/v1/BillingController.cs` (`CreateInvoiceGroupRequest`)<br>**Pruebas:** `B/Wms.IntegrationTests/Billing/InvoiceGroupTests.cs` y la de superficie del controlador |
| FE-1 | **Cambian:**<br>• `InvoiceIssueForm.vue`, `InvoiceGroupIssueForm.vue`, `InvoiceIssueLinesTable.vue`, `InvoiceIssueStatus.vue` e `InvoiceIssueFooter.vue` (D1, D2 y D12)<br>• `InvoiceWithholdingsEditor.vue` (D4 y D5)<br>• `F/app/components/app/AppCrudDialog.vue` (`xlarge`), `InvoiceIssueLayout.vue`, `InvoiceIssueDialog.vue` e `InvoiceConsolidationDialog.vue` (D6)<br>• `FB/contracts/invoice-group.ts` (C-ACF-06)<br>**Nuevo:** el componente de «Detalle» con su ayuda (D12 y D13); sale «+ Agregar observaciones»<br>**Specs:** las de `invoice-issue-dialog`, `invoice-issue-merge`, `invoice-withholdings-editor`, `invoice-consolidation`, `invoice-issue-consolidate-notice` y `test/unit/billing/invoice-group.spec.ts` |
| FE-2 | **Cambian:**<br>• `ConsolidationChargesStep.vue`, `FB/utils/consolidation.ts` y `FB/composables/useConsolidationState.ts` (D3, D7 y D8)<br>• `F/app/components/app/AppDataTableFilter.vue` (D8, props opcionales)<br>**Specs:** `invoice-consolidation.spec.ts`, `test/unit/billing/consolidation.spec.ts` y las de `AppDataTableFilter` |
| FE-3 | **Cambia:** `InvoiceIssueSummaryCard.vue` y, si hace falta, `InvoiceIssueSideCard.vue` (D11).<br>**Specs:** las que toquen el resumen |
| I | **Documentos:**<br>• `D/contexto/decisiones.md` (`DEC-113` y sus enmiendas a `DEC-112`)<br>• `D/contexto/patrones-de-interfaz.md` (PI-32)<br>• `D/contexto/estado.md`<br>• el informe `D/planes/sprint-11/informe-qa-ajustes-qa-consolidar-facturas-2026-12-11.md`, con sus evidencias en `D/planes/sprint-11/evidencias-ajustes-qa-consolidar-facturas/` |

## 5. Fases

| Fase | Qué | Depende de | Cierre |
| --- | --- | --- | --- |
| BE-1 | D12 en el backend (C-ACF-06) | — | **Cerrada** el 2026-12-11 (BE `0ca6f3a9`) |
| FE-1 | D1, D2, D4 a D6, D12 y D13 | — (en paralelo con BE-1) | **Cerrada** el 2026-12-11 (FE `f21837e`) |
| FE-2 | D3, D7, D8 y D9 | FE-1 | **Cerrada** el 2026-12-11 (FE `793c607`) |
| FE-3 | D11 | FE-2 | **Cerrada** el 2026-12-11 (FE `1de777c`) |
| I | • Compuertas completas del BE y del FE<br>• QA-ACF-01 a 12 en el navegador<br>• documentos<br>• deja corriendo el API (5281) y el frontend (3000) | FE-3 | **Cerrada** el 2026-12-11 (docs `1c43e72`; sin cambios de código) |

- **BE-1 y FE-1 corren a la vez**, porque tocan repos distintos. FE-1 programa contra el contrato aditivo y lo prueba con la fuente simulada.
- **FE-2 y FE-3 van después, en orden.** Comparten el checkout del frontend con FE-1.
- **Las pruebas:** cada fase corre solo las de lo que toca, el lint, `yarn typecheck` y `dotnet build`. La suite completa va en la fase I.

## 6. QA (local, navegador)

Los datos se preparan solo con la app o con el API, nunca con SQL. Sirven los que dejó la fase I de «Consolidar facturas» (§6 de su informe).

| Caso | Qué se verifica |
| --- | --- |
| QA-ACF-01 | **Avisos (D1):** el aviso de D15 sigue sobre «Líneas» con su enlace. Los de contado pagada y de $ 0 van al pie con el ícono ámbar, encima del estado. El estado ya no tiene «Ir al campo», pero sí «Ir a Tasas de cambio» con la tasa pendiente. Vale en «Facturar» y en los dos pasos 2. El 400 sigue arriba |
| QA-ACF-02 | **Sin números junto a los títulos (D2 y D3):** «Líneas» y la tabla del paso 1 van sin número. El pie «k de n» cuadra con la tabla |
| QA-ACF-03 | **La «X» (D4):** quita la retención al instante, recalcula «Neto a recibir» y se puede volver a agregar |
| QA-ACF-04 | **El popover (D5):** se abre junto al ✎ de cada fila y junto a «+ Agregar». `Enter`, `Escape` y el clic afuera siguen funcionando |
| QA-ACF-05 | **El ancho (D6):** a 1440×900 y 1280×720, «Facturar» y «Consolidar facturas» son más anchos, con el lateral de unos 336 px. Los demás modales grandes no cambian. Por debajo de 64 rem, el lateral va debajo |
| QA-ACF-06 | **Filtros en la columna (D7):** en las tres variantes, cada filtro marca lo visible al aplicarse, incluido marcar o desmarcar un servicio. Los ocultos no cuentan. Las cantidades de «Servicio» cuadran con la tabla, y varias opciones juntas muestran la unión. Funciona «Limpiar filtros» |
| QA-ACF-07 | **Buscadores (D8):** «Depósito» de Almacenamiento y el filtro «Depósito» de Otros servicios a crédito buscan por N.º y por documento |
| QA-ACF-08 | **Sin cambio en Almacenamiento (D9):** la fila del período sigue con el N.º de su depósito y la guía de dos depósitos sigue con «También del depósito …» |
| QA-ACF-09 | **El resumen (D11):** en «Facturar» a crédito, en una de contado pagada y en los dos pasos 2, sigue el tablero del lienzo: valores alineados, «Total retenciones», el pie de «Neto a recibir» o «Saldo», y las cuentas no cambian |
| QA-ACF-10 | **Solo «Detalle» (D12):** ni «Facturar» ni los pasos 2 tienen «+ Agregar observaciones». El paso 2 de contado lleva «Detalle». Al facturar, cada factura del grupo guarda el mismo detalle, y el PDF de un cobro lo imprime sin el texto del sistema en «OBSERVACIONES». Deshacer el grupo funciona |
| QA-ACF-11 | **La ayuda (D13):** «Detalle» muestra su texto en «Facturar» y en los dos pasos 2 |
| QA-ACF-12 | **Regresión:** «Consolidadas», «Deshacer grupo», «Corregir N.º SIIGO», refacturar, el aviso de D15, el cierre del modal al facturar (`DEF-F11-042`) y «Nueva salida» |

## 7. Riesgos

- **El popover junto a cada ✎** puede tapar las filas de abajo mientras está abierto. El usuario lo prefiere así (D5).
- **Un filtro de texto con D4** vuelve a marcar todo lo visible cada vez que se aplica. Las excepciones desmarcadas se pierden al escribir en «Referencia». Es la regla de D4.
- **Una fila de filtros** resta alto a la tabla, que tiene `scroll-height` de 22 rem. FE-2 ajusta el alto si hace falta.
- **El detalle copiado en cada factura del grupo** no se revierte al deshacerlo (D12).

## 8. Fuera de este plan

- La confirmación de refacturar una consolidada, que dice solo el valor del período (observación 11 del informe de la fase I).
- «Editar» de una factura emitida (`InvoiceDetailEditDialog`) sigue con «Detalle» y «Observaciones». Además, no puede dejarlos vacíos, porque nulo es «no cambia», y su validador no limita las observaciones. Se halló revisando el punto 10.
- Mostrar en «Detalle» los detalles de los cobros incluidos en la consolidación a crédito. Hoy sale solo el de la base (observación 6).
- Las demás observaciones del informe de la fase I.

## 9. Preguntas para el usuario

- **P1 (punto 1), respondida el 2026-12-11:** la opción B, ajustada: el aviso de D15 se queda sobre «Líneas» y los demás avisos van al pie, con el ícono de advertencia y sin «Ir al campo» (D1).
- **P2 (punto 5), respondida el 2026-12-11:** la opción B, «Servicio» de varias opciones (D7).
- **P3 (punto 10), respondida el 2026-12-11:** solo «Detalle», sin observaciones (D12).
- **P4 (punto 9), respondida el 2026-12-11:** el usuario pasó el diseño de Stitch como HTML; le falta la «X» (D11).

## 10. Cierres de las fases

Cada fase registra aquí, al cerrar, lo que fijó y sus desvíos.

### BE-1 (BE `0ca6f3a9`, 2026-12-11)

Nota de cierre: `code_workspace/.orquestacion/ajustes-qa-consolidar-facturas/be-1-cierre.md`.

- **C-ACF-06** (`POST billing/invoice-groups`) acepta `detail`, texto o nulo, hasta 1.000 caracteres.
  - **Con texto:** se recortan los extremos, y el mismo detalle queda en cada factura del grupo.
  - **Sin el campo, en nulo o con solo espacios:** el detalle de cada factura no cambia.
  - **Las observaciones** de cada factura quedan siempre en nulo. `InternalNotes` no cambia.
  - **Más de 1.000 caracteres:** 400, con el código `Detail` y «El detalle no puede superar los 1000 caracteres.», el mismo mensaje de «Facturar» (`Invoice.DetailTooLongMessage`).
  - **Deshacer el grupo** no revierte ni el detalle ni las observaciones.
- **Dónde:** `Invoice.JoinGroup` recibe el detalle. También cambiaron el comando, su validador y `CreateInvoiceGroupRequest`. Sin migración.
- **No cambiaron** `IssueInvoice`, `InvoiceGroupRules`, C-CF-01 ni el PDF.
- **Desvíos:**
  1. **El recorte.** El brief decía recortar el detalle «como `IssueInvoice`», pero `IssueInvoice` recorta las observaciones y guarda el detalle tal cual. La regla se aplicó solo al grupo, lo más conservador: un detalle en blanco no borra el que había. `IssueInvoice` no cambió.
  2. **El tope se valida dos veces:** en el validador, sobre el texto tal como llega, y en la entidad, ya recortado. Es lo mismo que hace `IssueInvoice`.
  3. **`BillingControllerSurfaceTests`** no cubre este request y no cambió. Se sumó una prueba unitaria de `JoinGroup` en `InvoiceGroupRulesTests`.
- **Pruebas:**
  - `dotnet build` sin advertencias nuevas en lo tocado;
  - `Wms.Tests` filtradas: 238 de 238;
  - integración filtrada, con Testcontainers: 41 de 41. `InvoiceGroupTests` tiene una prueba nueva con todos los casos de la tarea.
- **El API de 5281** sigue con el binario anterior. La fase I debe reiniciarlo para que guarde `detail`.

### FE-1 (FE `f21837e`, 2026-12-11)

Nota de cierre: `code_workspace/.orquestacion/ajustes-qa-consolidar-facturas/fe-1-cierre.md`.

- **D1, los avisos:**
  - `InvoiceIssueStatus` tiene una prop nueva, `notices` (`{ text, testId }[]`). Pinta los avisos en una lista (`{prefix}-notices`) encima del estado, con `pi-exclamation-circle` ámbar.
  - La usan los dos formularios: «Facturar» con los avisos de contado pagada y de $ 0, y el paso 2 de contado con el de contado pagada.
  - Sobre «Líneas» queda solo el aviso de D15.
  - Salen `goable` y el evento `go`. `-status-go` queda solo para «Ir a Tasas de cambio».
- **D2:** sale `invoice-issue-lines-count`.
- **D4, la «X»:** `invoice-withholding-quick-remove`, a la derecha del ✎.
  - Si el popover está abierto, lo cierra.
  - El foco pasa a la «X» que queda en esa posición, o a la anterior. Si no queda ninguna, va a «+ Agregar».
- **D5, el popover:** se alinea con el botón que lo abrió, el ✎ o «+ Agregar». Con otro ✎ se mueve sin cerrarse.
  - El bloque de retenciones es su `eventTarget`. Por eso el ✎, la «X» y «+ Agregar» deben seguir dentro de ese bloque, también con el rediseño de FE-3.
- **D6:** `AppCrudDialog` tiene una prop booleana nueva, `xlarge`, de `min(82rem, 95vw)` y con todo lo de `large`.
  - La usan `InvoiceIssueDialog` e `InvoiceConsolidationDialog`.
  - El lateral de `InvoiceIssueLayout` mide 24 rem.
- **D12 y D13:**
  - `InvoiceIssueDetailSection.vue`, nuevo, se usa con `v-model`, `idPrefix` y `disabled`. Está en «Facturar» y en el paso 2 de contado.
  - Salen «+ Agregar observaciones» y su campo, y `notes` va en nulo.
  - En `FB/contracts/invoice-group.ts`, `detail` usa el mismo mensaje del backend. El paso 2 de contado envía `detail` recortado, o nulo.
  - La fuente simulada sigue las reglas de BE-1.
- **Desvíos:**
  1. **Sin «Ir al campo», los bordes rojos de los campos que faltan ya no se encienden en la práctica.**
     - «Facturar» está deshabilitado mientras falta algo, y era el otro disparador.
     - Lo que falta se ve en el pie y en la tarjeta ámbar del N.º SIIGO.
     - Es consecuencia directa de D1.
     - Las tres aserciones del borde y del foco de `invoice-issue-dialog.spec.ts` pasaron a comprobar que «Ir al campo» ya no está.
  2. **La «X» es roja** (`severity="danger"`), como pide el plan. En el lienzo es gris.
  3. **La columna principal** mide unos 747 px a 1.440 px, no los 753 a 812 que estimaba D6. El modal (1.148 px) y el lateral (336 px) sí miden lo previsto.
- **Pruebas:**
  - `yarn typecheck`: 0 errores;
  - ESLint de los 19 archivos tocados: 0 problemas;
  - Vitest: 428 pruebas en 48 archivos, que son las de la fase, las que importan lo tocado (incluidas las de tarifas con `large`), las guardias y `test/unit/billing/`.
- **Revisión en el navegador,** a 1440×900 y 1280×720, sin facturar ni crear grupos:
  - la báscula de contado pagada con el aviso de D15;
  - el borrador a crédito de 2026BA00001 con tres retenciones: la «X» y el popover, con el neto recalculado;
  - los dos pasos 2 de «Consolidar facturas».

  Coincide con el tablero «P1 · Opción B ajustada», sin errores en la consola.
- **Para la fase I:** «Neto a recibir» se ve «$ 304.246,8», con un decimal. Es el formato de siempre de `formatCurrency`, y el plan no lo decide.

### FE-2 (FE `793c607`, 2026-12-11)

Nota de cierre: `code_workspace/.orquestacion/ajustes-qa-consolidar-facturas/fe-2-cierre.md`.

- **D3:** sale `consolidation-charges-count`. El pie «k de n» es el único contador.
- **D7, el estado:** `IConsolidationFilters` queda como `{ service: InvoiceCategory[], dates: string[], reference: string, deposits: string[] }`. El arreglo vacío y el texto vacío son «sin filtro».
  - **En `utils/consolidation.ts`:**
    - `serviceFilterOptions` reemplaza a `serviceChips`. Cuenta cada opción con los demás filtros, y una opción en 0 se deshabilita si no está marcada.
    - `depositFilterOptions` lleva el documento y la cantidad.
    - `hasConsolidationFilters` decide si sale «Limpiar filtros».
  - **En `useConsolidationState`:**
    - salen `chips`;
    - entran `serviceOptions`, `filtersActive`, `setFilter` y `clearFilters`;
    - `setFilters` sigue marcando todo lo visible (D4 de `DEC-112`);
    - `reset(preset)` deja los filtros vacíos, y la precarga de D15 no cambia.
  - **El componente** guarda solo dos esperas: la de «Referencia» (300 ms) y la del primer día del rango. No usa `useColumnFilters`, porque su estado no se limpiaba con `reset`. `dtFilters` va sin valor.
- **D8:** `AppDataTableFilter` gana props opcionales:
  - `searchable`, porque `filter` ya era el tipo de filtro;
  - `filterFields`, `searchPlaceholder` y `emptyFilterMessage`;
  - el campo `AppFilterOption.disabled`;
  - el slot `option`.

  Las tablas que ya lo usaban no cambian. Buscan por N.º y por documento el «Depósito» de Almacenamiento («Buscar el depósito…») y el filtro «Depósito» de Otros servicios a crédito.
- **D9:** sin cambio, y cubierto por una spec.
- **`data-testid`:**
  - **salen** `consolidation-charges-count`, `consolidation-service-chips`, `consolidation-chip-*` y los de «Fechas» y «Depósitos»;
  - **entran** `consolidation-filter-{dates|service|reference|deposits}`, `consolidation-service-option-*`, `consolidation-deposit-option-*` y `consolidation-clear-filters`.
- **Desvíos:**
  1. **«Limpiar filtros»** usa el botón de las tablas de `DEC-111` (`outlined`, `secondary`, `small`, `pi-filter-slash`), por PI-32. En el lienzo era un botón de texto.
  2. **El `MultiSelect` «Servicio»** lleva solo la casilla de todos de PrimeVue, sin el texto «Todos los servicios». Con todo marcado dice «n seleccionados».
  3. **Un depósito en 0** no se deshabilita en el filtro «Depósito». El plan no lo decidía, y se eligió lo conservador.
  4. **El alto de la tabla** pasa a `min(22rem, max(12rem, calc(90vh - 31rem)))`. A 1280×720, con 8 cobros de contado, el paso 1 ya desbordaba el modal por 83 px antes de este cambio. A 1440×900 sigue en 22 rem.
  5. **«Referencia»** no distingue mayúsculas ni tildes.
- **Pruebas:**
  - `yarn typecheck`: 0 errores;
  - ESLint de los 8 archivos tocados: 0 problemas;
  - Vitest: 644 pruebas en 85 archivos, de facturación, componentes, guardias, `useColumnFilters`, layout, la lista de empaque y tasas. Una spec nueva, `AppDataTableFilter.spec.ts`.
- **Revisión en el navegador,** a 1440×900 y 1280×720, sin facturar ni crear grupos: las tres variantes, con el pie «k de n» cuadrando con la tabla y sin errores en la consola.
- **Para la fase I:** en local no hay un cliente con varios depósitos en Almacenamiento. Para ese caso de QA-ACF-06 hay que preparar los datos con la app.

### FE-3 (FE `1de777c`, 2026-12-11)

Nota de cierre: `code_workspace/.orquestacion/ajustes-qa-consolidar-facturas/fe-3-cierre.md`.

- **Archivos:** `InvoiceIssueSummaryCard.vue` e `InvoiceWithholdingsEditor.vue`. `InvoiceIssueSideCard.vue` no cambia.
- **Los tres bloques:**
  1. «Resumen», sobre el fondo de la tarjeta.
  2. «Retenciones» o «Pagos», sobre el fondo del contenido con una línea arriba.
  3. «Neto a recibir» o «Saldo», con su ayuda, sobre el primario al 6 %. El valor va en 1,5 rem, en el primario.
- **La grilla:** cada fila usa `--invoice-summary-columns`, que es `minmax(0, 1fr) auto var(--invoice-summary-actions)`.
  - La columna de acciones mide 3,75 rem con retenciones y 2 rem sin ellas, de contado.
  - Medido en el navegador, los valores caen en el mismo borde derecho a 1440×900, a 1280×720 y con el lateral debajo.
- **De contado:**
  - «Facturar» lleva «Pagos − $ X» sin encabezado.
  - El paso 2 lleva el encabezado «Pagos», con «De contado, sin retenciones», y «Pagado · n cobros − $ X».
  - Una de contado sin pagar sigue sin bloque intermedio.
- **Retenciones:**
  - **La etiqueta «Acuerdo del cliente»** (`Tag` primario) sale cuando hay `customerName`, el mismo caso del texto de antes, que pasa a su tooltip.
  - **Cada fila** lleva el nombre cortado con «…» y su tooltip, el % en un `Tag` gris (`secondary`, `wms-tag-sm`), el valor en rojo con «−», y el ✎ y la «X» de solo icono.
  - **«Total retenciones»** va con una línea punteada arriba.
  - **El popover de FE-1 no cambia:** los botones siguen dentro del bloque raíz.
- **`data-testid`:**
  - **nuevos:** `invoice-issue-withholdings-total` y `-total-amount`;
  - **en otro elemento:** `invoice-issue-withholdings-customer` (ahora la etiqueta) e `invoice-withholding-percent-text` (ahora un `Tag`);
  - **no sale ninguno.**
- **Desvíos:**
  1. **«Total retenciones» sale solo con retenciones,** para no mostrar «− $ 0». El plan no lo decidía, y se eligió lo conservador.
  2. **El borde de inválido de R3** pasa a una sombra interior: el borde de 1 px corría los valores.
  3. **Los tamaños y colores** siguen los rem y los tokens de la app, no los px ni los hex de Stitch. Se revisó también en tema oscuro.
  4. **La «X»** es roja (`danger`) y **el % usa** `Tag secondary`.
  5. **El valor sigue con `formatCurrency`** («$ 304.246,8»).
  6. **La etiqueta «Acuerdo del cliente» no recibe el foco con el teclado.** El cliente sigue en el `aria-label` del bloque.
- **Pruebas:**
  - `yarn typecheck`: 0 errores;
  - ESLint de los 7 archivos tocados: 0 problemas;
  - Vitest: 437 pruebas en 50 archivos (`test/components/billing`, `test/unit/billing` y las guardias). Las 3 specs que leían «Según el acuerdo de …» pasaron a leer la etiqueta y su tooltip. Hay pruebas nuevas de los bloques a crédito y de contado, en «Facturar» y en los dos pasos 2.
- **Revisión en el navegador,** a 1440×900 y 1280×720, sin facturar ni crear grupos:
  - el borrador de 2026BA00001, con el popover, la «X» y el neto recalculado, y nombres largos sin desborde;
  - la báscula de contado pagada 2026T00003;
  - los dos pasos 2.

  Sin errores en la consola.

### I (docs `1c43e72`, 2026-12-11)

Nota de cierre: `code_workspace/.orquestacion/ajustes-qa-consolidar-facturas/i-cierre.md`. Informe: `planes/sprint-11/informe-qa-ajustes-qa-consolidar-facturas-2026-12-11.md`, con las evidencias en `planes/sprint-11/evidencias-ajustes-qa-consolidar-facturas/`.

- **Sin cambios de código:** BE `0ca6f3a9` y FE `1de777c`. No se abrieron defectos; la última ficha sigue siendo `DEF-F11-042`.
- **Compuertas, antes → después:**

  | Compuerta | Antes | Después |
  | --- | --- | --- |
  | `dotnet build Wms.sln` | 0 errores | 0 errores |
  | `dotnet test Wms.Tests` | 3848 | 3849 de 3849 |
  | `dotnet test Wms.IntegrationTests` | 1293 | 1294 de 1294 |
  | `yarn test` | 1787 | 1815 de 1815 |
  | `yarn typecheck` | 0 | 0 |
  | `yarn eslint` | 44 errores, 144 avisos | Igual; 0 en los archivos de este plan |
  | `yarn build` | Exit 0 | Exit 0 |
- **QA:** QA-ACF-01 a 12 pasan.
  - **No verificable en local:** «Ir a Tasas de cambio» de QA-ACF-01, porque ningún depósito local tiene la tasa pendiente.
  - **QA-ACF-10:**
    - el grupo de contado `QA-ACF-10` (2 guías de Cliente Ejemplo 1, $ 50.000) guardó el mismo detalle recortado en las dos facturas, con las observaciones en nulo;
    - el PDF imprime «DETALLE:» sin «OBSERVACIONES» ni «Service Record»;
    - «Deshacer grupo» devolvió los cobros, que conservan el detalle (D12).
  - **QA-ACF-06 y 07:** se probaron con un cliente de dos depósitos. Para eso se registró con la app un montacargas ABC122 en 2026BA00002.
- **Documentos:**
  - `DEC-113`, con las marcas de enmienda en `DEC-112` y `DEC-111`; «Empezar vacío» queda sin efecto;
  - PI-32;
  - `estado.md`, con el hito y el pendiente 16;
  - el informe y sus evidencias.
- **Queda corriendo:** el API en 5281 (`Wms.Api`, sobre BE `0ca6f3a9`) y el frontend en 3000 (`nuxt dev`, sobre FE `1de777c`).
- **Observaciones para el usuario** (§4 del informe):
  - las decisiones de las fases, ya listadas arriba;
  - el error del API del paso 2 de contado queda arriba, fuera de la vista si se bajó hasta «Detalle»;
  - ese error sigue a la vista al volver con «Atrás». Ya pasaba antes de este plan;
  - `Enter` en el buscador de «Depósito» no elige la opción;
  - con tasas de IVA mezcladas, la fila dice «IVA» sin el %.
