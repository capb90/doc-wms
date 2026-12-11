# Plan cerrado — Ajustes de la QA de «Consolidar facturas»

> **Fecha:** 11 de diciembre de 2026.
>
> **Estado:** **propuesto el 2026-12-11; espera la aprobación del usuario y sus respuestas a §9.**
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
> **Backend:** cambia solo para el punto 10, un cambio aditivo de C-ACF-06. **Migración:** ninguna, con la opción recomendada en §9 (P3).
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
| 7. La línea del montacargas | Es el **borrador refacturado** de `QA-CF-05`. En la fase I se consolidó el período 1 con el montacargas ABC122 en una sola factura, que luego se anuló y se refacturó para probar QA-CF-14. Refacturar una factura unida trae todas sus líneas: período ($ 59.500) + montacargas ($ 261.800) = $ 321.300. Es lo esperado (`DEC-109`: «Una unida ya facturada se corrige anulando y refacturando») | `informe-qa-consolidar-facturas-2026-12-11.md` (QA-CF-05, QA-CF-14 y §6) |
| 9. Resumen | La tarjeta «Resumen» de `InvoiceIssueSummaryCard` la usan los dos formularios. El diseño de Stitch aún no se pudo leer: el sitio pide que el usuario acepte sus términos de servicio | `FB/components/InvoiceIssueSummaryCard.vue` |
| 10. Detalle y observaciones | **Los dos se imprimen en el PDF:** «DETALLE:» después de los totales y «OBSERVACIONES:» al final, después de los pagos. La nota interna es otro campo, `InternalNotes`, sin interfaz | `B/Wms.Application/Billing/Common/Services/InvoicePdfService.cs:166-189`; `B/Wms.Domain/Entities/Billing/Invoice.cs:62-64` |
| 10. El grupo de contado | `POST billing/invoice-groups` (C-ACF-06) recibe solo `invoiceIds`, `invoiceNumber` y `recipient`, y no toca ni el detalle ni las observaciones. Los cobros de contado tienen el detalle nulo, y sus observaciones traen un texto del sistema con un identificador interno («Servicio de Báscula - Service Record: {GUID}»). **El PDF de cada cobro agrupado imprime hoy ese texto como «OBSERVACIONES».** «Facturar» lo borra desde la decisión «Empezar vacío» (FE `54eddbe`) | `B/…/InvoiceGroups/CreateInvoiceGroup.cs:21-113`; `B/…/ProcessWeighingOnlyPaymentHandler.cs:106`; `EndForkliftUseCommandHandler.cs:129-131`; `ExitGuideIssuer.cs:114-116` |
| 10. La ayuda | «Detalle» tiene ayuda: «El texto que describe el cobro en la factura; se precarga con el del borrador. Hasta 1.000 caracteres.». «Observaciones» no tiene (500 caracteres) | `InvoiceIssueForm.vue:545,568-582` |

## 2. Decisiones

Las decisiones con «(P*n*)» dependen de una respuesta de §9. Van con la opción recomendada.

### Punto 1 — Los avisos en un solo lugar (P1)

**D1 — Un solo bloque de avisos, arriba del cuerpo del modal**, debajo del encabezado y antes de «Datos de la factura», a todo el ancho. Es el mismo lugar donde `AppCrudDialog` ya pone el error del API.
- Reúne:
  - «Factura de contado ya pagada: los valores no se modifican.»;
  - el de la factura de $ 0;
  - el aviso de D15, con su enlace.
- **Orden:** primero el error, si lo hay; después los avisos.
- Vale para «Facturar», para el paso 2 a crédito y para el paso 2 de contado (`InvoiceGroupIssueForm`). En el paso 1, la nota bajo la tabla no es un aviso y se queda.
- Sale el slot `notice` de «Líneas».
- El pie sigue con el estado de lo que falta (D10 de `DEC-112`), que no es un aviso.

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
- Si el diseño de Stitch (D11) fija otra medida para el lateral, manda la de Stitch.

### Punto 5 — Filtros en la columna, con el comportamiento de D4 (P2)

**D7 — Los filtros del paso 1 pasan a la fila de filtros de cada columna**, con `AppDataTableFilter` en el slot `#filter` (`filter-display="row"`). Salen los chips, «Fechas» y «Depósitos» de encima de la tabla.
- **Servicio:** un `Select` de una sola elección, como hoy. Sus opciones son «Todos · n», «Báscula · n», «Guía de salida · n», «Montacargas · n» y, solo en Almacenamiento, «Almacenamiento · n».
  - Las cantidades se cuentan con los demás filtros puestos.
  - Las opciones en 0 salen deshabilitadas.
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

**D9 — En Almacenamiento, la fila de un período ya no repite el depósito elegido.**
- «Referencia» dice «Período».
- «Detalle» sigue con sus fechas.
- La marca «También del depósito {N.º}» de una guía de varios depósitos no cambia: es la única que nombra otro depósito.
- El cambio es solo del frontend. C-CF-01 no cambia.

### Punto 7 — La línea del montacargas

**D10 — Sin cambio.** Es la refacturación de una factura consolidada, que trae todas sus líneas (§1). Se le explica al usuario.

### Punto 9 — El resumen con el diseño de Stitch (P4)

**D11 — La tarjeta «Resumen» de los dos formularios sigue el diseño de Stitch.**
- De Stitch se toman la disposición, la jerarquía y los textos. Se usan PrimeVue, Roboto y los tokens de la app (PI-31).
- No cambian las cuentas ni el contenido: Subtotal, IVA, Total factura, el bloque de retenciones con D4 y D5, «Neto a recibir», «Pagos» y «Saldo».
- La sesión orquestadora lee el diseño en cuanto el usuario dé acceso (P4) y fija aquí lo que tome, antes de lanzar FE-3.

### Punto 10 — Detalle y observaciones en el contado consolidado (P3)

**D12 — El paso 2 de contado lleva «Detalle» y «+ Agregar observaciones»**, como «Facturar».
- **Cómo empiezan:** «Detalle» vacío, porque los cobros de contado no tienen detalle. Observaciones vacío y plegado.
- **Al facturar,** C-ACF-06 recibe `detail` y `notes`, y el backend los copia en **cada** factura del grupo, porque cada cobro tiene su propio PDF. Sin migración.
- **Las observaciones vacías quedan en nulo en cada factura**, como en «Facturar». Así deja de imprimirse el texto del sistema con el identificador interno.
- **Deshacer el grupo** no revierte los textos copiados. Si el cobro vuelve a facturarse, se reemplazan.
- **Los topes:** 1.000 caracteres el detalle y 500 las observaciones, los mismos de «Facturar».
- **La sección «Detalle» con «+ Agregar observaciones»** se extrae de `InvoiceIssueForm` a un componente que usan los dos formularios.

**D13 — Una ayuda en cada campo, para distinguirlos.** Los dos se imprimen en la factura, así que ninguna dice que sea interna.
- **«Detalle»:** «Describe lo que se factura. Se imprime en la factura, debajo de los totales. Hasta 1.000 caracteres.»
- **«Observaciones»:** «Una nota adicional para el cliente. Se imprime al final de la factura, después de los pagos. Hasta 500 caracteres.»

## 3. Contratos

- **C-ACF-06** (`POST billing/invoice-groups`), cambio aditivo: `detail` (texto o nulo, hasta 1.000) y `notes` (texto o nulo, hasta 500). Sin ellos, o en nulo, el detalle no cambia y las observaciones quedan en nulo.
- **C-CF-01** no cambia.

## 4. Archivos

| Fase | Archivos (principales) |
| --- | --- |
| BE-1 | **Cambian:**<br>• `B/Wms.Application/Billing/Commands/InvoiceGroups/CreateInvoiceGroup.cs` (el comando, el validador y el manejador)<br>• lo mínimo de `B/Wms.Domain/Entities/Billing/Invoice.cs` para fijar el detalle y las observaciones al entrar al grupo, con las reglas de `IssuePaidCashSale`<br>• `B/Wms.Api/Controllers/v1/BillingController.cs` (`CreateInvoiceGroupRequest`)<br>**Pruebas:** `B/Wms.IntegrationTests/Billing/InvoiceGroupTests.cs` y la de superficie del controlador |
| FE-1 | **Cambian:**<br>• `InvoiceIssueForm.vue`, `InvoiceGroupIssueForm.vue` e `InvoiceIssueLinesTable.vue` (D1, D2 y D12)<br>• `InvoiceWithholdingsEditor.vue` (D4 y D5)<br>• `F/app/components/app/AppCrudDialog.vue` (`xlarge`), `InvoiceIssueLayout.vue`, `InvoiceIssueDialog.vue` e `InvoiceConsolidationDialog.vue` (D6)<br>• `FB/contracts/invoice-group.ts` (C-ACF-06)<br>**Nuevo:** el componente de «Detalle» con «+ Agregar observaciones» y sus ayudas (D12 y D13)<br>**Specs:** las de `invoice-issue-dialog`, `invoice-issue-merge`, `invoice-withholdings-editor`, `invoice-consolidation`, `invoice-issue-consolidate-notice` y `test/unit/billing/invoice-group.spec.ts` |
| FE-2 | **Cambian:**<br>• `ConsolidationChargesStep.vue`, `FB/utils/consolidation.ts` y `FB/composables/useConsolidationState.ts` (D3, D7 a D9)<br>• `F/app/components/app/AppDataTableFilter.vue` (D8, props opcionales)<br>**Specs:** `invoice-consolidation.spec.ts`, `test/unit/billing/consolidation.spec.ts` y las de `AppDataTableFilter` |
| FE-3 | **Cambia:** `InvoiceIssueSummaryCard.vue` y, si hace falta, `InvoiceIssueSideCard.vue` (D11).<br>**Specs:** las que toquen el resumen |
| I | **Documentos:**<br>• `D/contexto/decisiones.md` (`DEC-113` y sus enmiendas a `DEC-112`)<br>• `D/contexto/patrones-de-interfaz.md` (PI-32)<br>• `D/contexto/estado.md`<br>• el informe `D/planes/sprint-11/informe-qa-ajustes-qa-consolidar-facturas-2026-12-11.md`, con sus evidencias en `D/planes/sprint-11/evidencias-ajustes-qa-consolidar-facturas/` |

## 5. Fases

| Fase | Qué | Depende de | Cierre |
| --- | --- | --- | --- |
| BE-1 | D12 en el backend (C-ACF-06) | — | Pendiente |
| FE-1 | D1, D2, D4 a D6, D12 y D13 | — (en paralelo con BE-1) | Pendiente |
| FE-2 | D3, D7, D8 y D9 | FE-1 | Pendiente |
| FE-3 | D11 | FE-2 y el acceso al diseño (P4) | Pendiente |
| I | • Compuertas completas del BE y del FE<br>• QA-ACF-01 a 12 en el navegador<br>• documentos<br>• deja corriendo el API (5281) y el frontend (3000) | FE-3 | Pendiente |

- **BE-1 y FE-1 corren a la vez**, porque tocan repos distintos. FE-1 programa contra el contrato aditivo y lo prueba con la fuente simulada.
- **FE-2 y FE-3 van después, en orden.** Comparten el checkout del frontend con FE-1.
- **Si el diseño de Stitch no llega a tiempo,** la fase I corre sin FE-3, y FE-3 queda para después con su propia QA.
- **Las pruebas:** cada fase corre solo las de lo que toca, el lint, `yarn typecheck` y `dotnet build`. La suite completa va en la fase I.

## 6. QA (local, navegador)

Los datos se preparan solo con la app o con el API, nunca con SQL. Sirven los que dejó la fase I de «Consolidar facturas» (§6 de su informe).

| Caso | Qué se verifica |
| --- | --- |
| QA-ACF-01 | **Avisos en un solo lugar (D1):** en una contado pagada, en una de $ 0, con el aviso de D15 y con un 400, todos van en el bloque de arriba, y no hay avisos sobre «Líneas» |
| QA-ACF-02 | **Sin números junto a los títulos (D2 y D3):** «Líneas» y la tabla del paso 1 van sin número. El pie «k de n» cuadra con la tabla |
| QA-ACF-03 | **La «X» (D4):** quita la retención al instante, recalcula «Neto a recibir» y se puede volver a agregar |
| QA-ACF-04 | **El popover (D5):** se abre junto al ✎ de cada fila y junto a «+ Agregar». `Enter`, `Escape` y el clic afuera siguen funcionando |
| QA-ACF-05 | **El ancho (D6):** a 1440×900 y 1280×720, «Facturar» y «Consolidar facturas» son más anchos, con el lateral de unos 336 px. Los demás modales grandes no cambian. Por debajo de 64 rem, el lateral va debajo |
| QA-ACF-06 | **Filtros en la columna (D7):** en las tres variantes, cada filtro marca lo visible al aplicarse, los ocultos no cuentan y las opciones de Servicio cuadran con la tabla. Funciona «Limpiar filtros» |
| QA-ACF-07 | **Buscadores (D8):** «Depósito» de Almacenamiento y el filtro «Depósito» de Otros servicios a crédito buscan por N.º y por documento |
| QA-ACF-08 | **El período en Almacenamiento (D9):** «Referencia» dice «Período» y no repite el depósito. La guía de dos depósitos sigue con «También del depósito …» |
| QA-ACF-09 | **El resumen (D11):** en «Facturar» a crédito, en una de contado pagada y en los dos pasos 2, sigue el diseño de Stitch y las cuentas no cambian |
| QA-ACF-10 | **Detalle y observaciones del contado (D12):** el paso 2 de contado los lleva. Al facturar, cada factura del grupo guarda el mismo detalle y las mismas observaciones, y el PDF de un cobro los imprime. Con «Observaciones» vacío, el PDF ya no imprime el texto del sistema. Deshacer el grupo funciona |
| QA-ACF-11 | **Las ayudas (D13):** «Detalle» y «Observaciones» muestran sus textos en «Facturar» y en el paso 2 de contado |
| QA-ACF-12 | **Regresión:** «Consolidadas», «Deshacer grupo», «Corregir N.º SIIGO», refacturar, el aviso de D15, el cierre del modal al facturar (`DEF-F11-042`) y «Nueva salida» |

## 7. Riesgos

- **El popover junto a cada ✎** puede tapar las filas de abajo mientras está abierto. El usuario lo prefiere así (D5).
- **Un filtro de texto con D4** vuelve a marcar todo lo visible cada vez que se aplica. Las excepciones desmarcadas se pierden al escribir en «Referencia». Es la regla de D4.
- **Una fila de filtros** resta alto a la tabla, que tiene `scroll-height` de 22 rem. FE-2 ajusta el alto si hace falta.
- **El texto copiado en cada factura del grupo** no se revierte al deshacerlo (D12).
- **El diseño de Stitch** depende del acceso del usuario (P4).

## 8. Fuera de este plan

- La confirmación de refacturar una consolidada, que dice solo el valor del período (observación 11 del informe de la fase I).
- «Editar» detalle y observaciones (`InvoiceDetailEditDialog`) no puede dejarlos vacíos, porque nulo es «no cambia», y su validador no limita las observaciones. Se halló revisando el punto 10.
- Mostrar en «Detalle» los detalles de los cobros incluidos en la consolidación a crédito. Hoy sale solo el de la base (observación 6).
- Las demás observaciones del informe de la fase I.

## 9. Preguntas para el usuario

- **P1 (punto 1):** ¿el «solo sitio» de los avisos es el bloque de arriba del cuerpo, junto al error del API (recomendado, D1), o el pie, junto al estado?
- **P2 (punto 5):** ¿el filtro «Servicio» sigue de una sola elección, como hoy (recomendado), o pasa a varias opciones?
- **P3 (punto 10):** ¿se aplican las reglas recomendadas de D12?
  - el mismo texto en cada factura del grupo, sin migración;
  - las observaciones vacías quedan en nulo y borran el texto del sistema;
  - «Detalle» empieza vacío;
  - deshacer no revierte los textos.
- **P4 (punto 9):** Stitch pide aceptar sus términos de servicio antes de abrir el proyecto, y la sesión orquestadora no los acepta en nombre del usuario. ¿El usuario los acepta en el navegador integrado o pasa capturas del diseño?

## 10. Cierres de las fases

Cada fase registra aquí, al cerrar, lo que fijó y sus desvíos.
