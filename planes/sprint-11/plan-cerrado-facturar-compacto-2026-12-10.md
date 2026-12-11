# Plan cerrado — «Facturar» compacto: «Agregar cobro del cliente» en «Líneas» y retenciones en el lateral

> **Fecha:** 10 de diciembre de 2026.
>
> **Estado:** **reemplazado el 2026-12-11** por `sprint-11/plan-cerrado-consolidar-facturas-2026-12-11.md`, antes de ejecutar la fase I.
> - El usuario rediseñó la consolidación y el modal: «Apruebo el plan, el otro plan que se estaba ejecutando, ciérralo para implementar este nuevo».
> - **FE-1** (FE `c642831`) queda superada: «Agregar cobro del cliente» sale de «Facturar», porque los cobros se juntan en «Consolidar facturas». El plan nuevo la retira.
> - **FE-2** (FE `46a3f24`) se conserva: el plan nuevo parte de las retenciones en el lateral.
> - **La fase I no se ejecuta.** `DEC-112`, QA-FC-01 a 10 y el informe no se hacen; las compuertas completas y los documentos van en la fase I del plan nuevo.
>
> **Estado anterior:** aprobado el 2026-12-10.
> - La sesión orquestadora lo propuso ese mismo día (docs `7468dc8`) y preguntó si lanzaba las fases FE-1, FE-2 e I, cada una en su sesión.
> - El usuario respondió «Sí, lánzalas».
> - Cada fase corre en su propia sesión (Opus 5.5, esfuerzo alto), lanzada por la sesión orquestadora, que registra aquí el cierre de cada fase.
> - Las notas de cierre van en `code_workspace/.orquestacion/facturar-compacto/`, fuera de git.
>
> **Origen:** el usuario pidió el 2026-12-10, con `/design`: «el modal de facturar queda muy extenso y con mucha información». Propuso llevar «Incluir otros cobros del cliente» a un botón en las líneas, que agregue una fila editable como en retenciones, donde el usuario busque el cobro, y preguntó qué otra opción hay para las retenciones.
> - El diseño quedó en el lienzo «Facturar compacto · otros cobros y retenciones» (artefacto privado del usuario, `https://claude.ai/artifact/T4V46FyGwSxjGT6VZ4FS3k`). Tiene la propuesta completa, la fila con el buscador y tres opciones de retenciones: A en el resumen del lateral, B como chips bajo «Líneas» y C como sección plegada.
> - El usuario eligió la **opción A**.
>
> **Base:**
> - BE `c983427f`, FE `e22168a` y docs `5571dfa`.
> - Los dos repos de código están en la rama `ac/ajustes-demo-facturacion`, que aún no se fusiona en `develop`.
> - El API (5281) y el frontend (3000, con HMR) siguen corriendo para la QA del usuario.
>
> **Rama:** la misma, `ac/ajustes-demo-facturacion`. La fusión de toda la rama en `develop` sigue esperando la aprobación del usuario.
>
> **Backend:** no cambia. **Migración:** ninguna. **Contratos:** ninguno nuevo y ninguno cambia.
>
> **Rutas:** `F/` = `Frontend/wms/`, `D/` = `docs/`.

## 1. Estado actual (con su fuente)

«Facturar» (`F/app/features/billing/components/InvoiceIssueDialog.vue`) tiene dos columnas. La principal lleva, en orden:

1. Destinatario y fecha.
2. «Líneas» (`InvoiceIssueLinesTable.vue`).
3. «Incluir otros cobros del cliente» (`InvoiceMergeSection.vue`), solo a crédito y si no es una contado pagada. Es una tabla con casillas, filtros en la columna (`DEC-111`), «Seleccionar todos» y un pie con lo incluido.
4. «Retenciones» (`InvoiceWithholdingsEditor.vue`), solo a crédito. Es una tabla con la fila editable de PI-27, con «Valor base», «Valor», un pie con el total y «Agregar retención».
5. «Detalle».

El lateral tiene el resumen (Subtotal, IVA, Total factura, Retenciones y Saldo por cobrar), el N.º SIIGO, «Facturar $ X», «Cancelar», «Para facturar · k de n» y «Observaciones».

Las secciones 3 y 4 ocupan unos 500 px con los datos de la captura del usuario. Las líneas de los cobros incluidos ya salen en «Líneas» (`mergedIssueLines`), con la referencia del cobro bajo la descripción, y se ajustan como las demás.

Las candidatas vienen de `useInvoiceMergeCandidates` (C-ADF-01). Cada una trae `service`, `services`, `reference`, `referenceDetail`, `date`, `deposits`, `fromThisDeposit`, `subTotal`, `taxAmount`, `total` y `lines`. Al facturar se envían en `includeInvoiceIds`.

## 2. Decisiones

### D1 — «Agregar cobro del cliente», una fila con buscador en «Líneas»

**Sale la sección «Incluir otros cobros del cliente».** `InvoiceMergeSection.vue` se borra con `rm`.

**El botón** va en el encabezado de «Líneas», a la derecha, con las mismas condiciones de hoy: a crédito y sin ser una contado pagada.
- Es `outlined`, `small`, con el ícono `pi pi-plus` y el rótulo «Agregar cobro del cliente».
- Lleva, en gris, «· n sin agregar», donde n son las candidatas que aún no se agregaron.
- Si ya se agregaron todas, dice «· todos agregados» y se deshabilita. Si no hay candidatas, dice «· ninguno» y se deshabilita.
- También se deshabilita mientras cargan las candidatas, con el diálogo bloqueado o con la fila abierta.

**La fila** se abre al final de la tabla, antes del pie, con la forma de PI-27.
- En «Descripción» va un buscador (`AutoComplete`) con el texto «Buscar cobro: placa, tiquete, guía o depósito», el ícono de búsqueda y la ✕ para limpiar. Recibe el foco al abrirse.
- Las demás celdas muestran «—» hasta elegir un cobro.
- En «Acciones» van «Guardar» (disquete primario, deshabilitado hasta elegir) y «Cancelar» (✕ `secondary`), de solo icono y con tooltip.
- Al elegir un cobro, la fila muestra su servicio y referencia, su base y su total. «Guardar» lo agrega, y sus líneas entran detrás de las que ya hay, como hoy. «Cancelar» o `Esc` cierran la fila sin agregar.

**El panel del buscador** reemplaza la tabla de candidatas. Por eso `DEC-111` no aplica aquí: no es una tabla, y los filtros van en el panel.
- Arriba van los chips de servicio, de una sola elección: «Todos · n» y uno por servicio presente con su cantidad («Montacargas · 1»), en el orden de `mergeServiceOptions`. A su derecha, «Fecha», que abre un rango de días.
- Cada opción lleva:
  - el ícono del servicio, en su cuadro de color;
  - «{Servicio} · {referencia}» en negrita;
  - debajo, en gris, el detalle de la referencia, la fecha, el N.º de los depósitos y la marca «De este depósito» si aplica;
  - el total a la derecha.
- El texto busca, sin tildes ni mayúsculas (`normalizeText`), en la referencia, su detalle y el N.º y documento de los depósitos. El servicio también cuenta los `services[]` de una factura unida, como hoy.
- Las ya agregadas no salen.
- Sin resultados: «Ningún cobro coincide con la búsqueda.» y «Limpiar filtros».
- Al pie va «n cobros del cliente sin agregar» y «Agregar los n», que agrega de una vez los que muestra el panel y cierra la fila.
- Se navega con las flechas y se elige con `Enter`.

**Los cobros agregados** se ven en «Líneas».
- Bajo la descripción de cada línea va el `Tag` «Cobro agregado», seguido de la referencia y la fecha del cobro.
- La tabla suma al final la columna «Acciones», solo si hay cobros agregados o la fila está abierta.
- Cada línea de un cobro agregado lleva el botón de quitar de la tabla de retenciones de hoy. Su tooltip es «Quitar el cobro {referencia}», con «(sus n líneas)» si tiene varias.
- Quitar saca el cobro completo con todas sus líneas y sus ajustes (`lineTotals`). El cobro vuelve al panel.
- A la izquierda del pie va «n cobros agregados» cuando hay alguno.

**Lo que no cambia:** el envío (`includeInvoiceIds` y `mergedLinesInput`), el 400 que vuelve a leer las candidatas y el ajuste de las líneas.

Si `useColumnFilters`, `toggleAllVisible` o `allVisibleSelected` quedan sin uso, se quitan.

### D2 — Retenciones en el resumen del lateral (opción A)

**Sale la sección «Retenciones» de la columna principal.** `InvoiceWithholdingsEditor.vue` se reescribe como el bloque del lateral, con el mismo `v-model` y los mismos props. Solo lo usa «Facturar».

**Dónde va:** dentro del recuadro del lateral, entre «Total factura» y «Saldo por cobrar», separado arriba con una línea discontinua. La fila «Retenciones» del resumen sale, porque la reemplazan las líneas del bloque.

**Cómo se ve:**
- **Encabezado:** «Retenciones» (600) y, a la derecha, «+ Agregar», un `Button` `text` `small`. Debajo, en gris y en una línea que se corta con «…», va «de {cliente del depósito}», con el nombre completo en el tooltip. Se conserva D14: cambiar el destinatario no cambia las retenciones.
- **Una línea por retención:**
  - el rótulo del tipo (el de C-F07-54);
  - el porcentaje, en gris, con «del IVA» si su base es el IVA;
  - el valor en rojo («− $ 7.000»);
  - el botón ✎, `text`, `rounded`, `small`, con `aria-label` y tooltip «Editar {tipo}».
- **Sin retenciones:** «Sin retenciones», en gris.
- **Factura de $ 0** (D4 de la segunda QA): «No aplican a una factura de $ 0.», con el ícono de información. «+ Agregar» queda deshabilitado. Las retenciones se conservan por si el total cambia y no se envían, como hoy.

**Editar y agregar:** ✎ y «+ Agregar» abren un `Popover` anclado a su línea o al botón.
- El título es «Editar retención» o «Agregar retención».
- «Tipo» es un `Select` de los tipos que la factura aún no tiene, y solo aparece al agregar. Al editar, el tipo es texto.
- «Porcentaje» es un `InputNumber` es-CO con el sufijo «%». Es obligatorio, mayor que 0 y hasta 100, con la validación de hoy.
- «Sobre» muestra «Subtotal $ X» o «IVA $ X».
- «Valor» se recalcula al escribir.
- Al pie van «Quitar» (`text`, `danger`, solo al editar), «Cancelar» y «Guardar».
- `Esc` o un clic afuera cancelan. Solo hay un popover abierto a la vez.

**Requisito R3:** «Retenciones menores que el total» sigue en «Para facturar». Su «— ir al campo» lleva al bloque del lateral y enfoca «+ Agregar» o el primer ✎. Con el requisito en falta, el bloque lleva el borde de inválido.

**Lo que no cambia:** la franja «Retenciones» de la fila expandida, el detalle `/billing/invoices/[id]` y la configuración de retenciones del cliente.

### D3 — La maquetación de «Facturar»

La columna principal queda con el destinatario, la fecha, «Líneas» y «Detalle».

El lateral crece unos 100 px con tres retenciones y sigue `sticky`. La fase comprueba a 1440×900 y a 1280×720 que todo el lateral, hasta «Observaciones», se alcanza al desplazar el cuerpo. Por debajo de 64 rem, el lateral sigue pasando debajo.

### D4 — Lo que queda igual

- «Facturar» de contado (sin botón ni retenciones).
- «Facturar en grupo».
- El envío al API.
- La vista previa (R1 y R3).
- `AppRequirementList`.

### D5 — Documentos

- **`DEC-112`:**
  - En «Facturar», los otros cobros se agregan desde «Líneas» con la fila del buscador, y las retenciones van en el resumen del lateral con un popover.
  - `DEC-111` no aplica a un buscador con panel, porque no es una tabla.
  - Enmienda las líneas de `DEC-110` (D8 y D9) y de `DEC-109` que describen las dos secciones.
- **PI-32:** el párrafo de «Modales con lateral o pie fijo» y el de los requisitos dicen dónde quedan los cobros agregados y las retenciones.

## 3. Archivos

| Fase | Archivos (principales) |
| --- | --- |
| FE-1 | **Nuevo:** `F/app/features/billing/components/InvoiceMergePicker.vue`, el buscador con su panel.<br>**Cambian:**<br>• `F/app/features/billing/components/InvoiceIssueDialog.vue`<br>• `InvoiceIssueLinesTable.vue`<br>• `F/app/features/billing/utils/invoice-merge.ts` (búsqueda por texto, conteos por servicio, quitar un cobro)<br>**Se borra:** `InvoiceMergeSection.vue`.<br>**Specs:** `test/components/billing/invoice-issue-merge.spec.ts` (se reescribe para la fila y el panel), `invoice-issue-dialog.spec.ts` y una unitaria de `invoice-merge.ts`. |
| FE-2 | **Cambian:**<br>• `F/app/features/billing/components/InvoiceWithholdingsEditor.vue` (se reescribe como bloque del lateral)<br>• `InvoiceIssueDialog.vue` (el resumen, `goTo` de R3 y el CSS del lateral)<br>**Specs:** `invoice-issue-dialog.spec.ts`, la del editor de retenciones si existe (si no, una nueva) e `invoice-issue-math.spec.ts`, solo si cambia algo de R3. |
| I | **Documentos:**<br>• `D/contexto/decisiones.md` (`DEC-112` y las enmiendas)<br>• `D/contexto/patrones-de-interfaz.md` (PI-32)<br>• `D/contexto/estado.md`, `D/planes/README.md`, este plan y el informe `D/planes/sprint-11/informe-qa-facturar-compacto-2026-12-10.md`<br>**Evidencias:** `D/planes/sprint-11/evidencias-facturar-compacto/`. |

## 4. Fases

Van en orden, en la misma rama y carpeta, una sesión cada una, porque FE-1 y FE-2 tocan `InvoiceIssueDialog.vue` y su spec.

| Fase | Qué | Depende de | Cierre |
| --- | --- | --- | --- |
| FE-1 | D1 | — | **Cerrada el 2026-12-10** (FE `c642831`). Pasan las 52 pruebas acotadas y las 49 de las guardias; `yarn typecheck` 0 y lint de lo tocado sin errores ni avisos. Revisada en el navegador a 1440×900 y 1280×720 sin emitir. Detalle en §8 |
| FE-2 | D2 y D3, más el ancho del buscador (§8, FE-1, desvío 5) | FE-1 | **Cerrada el 2026-12-10** (FE `46a3f24`). Pasan las 114 pruebas acotadas (13 en la spec nueva del editor); `yarn typecheck` 0 y lint de lo tocado sin errores. Revisada en el navegador a 1440×900 y 1280×720 sin emitir. Detalle en §8 |
| I | Compuertas del FE (`yarn test`, `yarn typecheck`, `yarn lint`, `yarn build`), QA-FC-01 a 10 en el navegador y documentos (D5). Deja corriendo el API (5281) y el frontend (3000) | FE-2 | **No se ejecuta: plan reemplazado el 2026-12-11** por el de «Consolidar facturas». Antes estuvo en pausa desde el 2026-12-10: el usuario pidió detenerla antes de empezar para hacer su revisión manual («Antes de hacer la fase I detente para hacer la revisión manual»). Se detuvo sin haber cambiado nada |

Cada fase corre solo las specs y el lint de lo que toca, más `yarn typecheck`. La suite completa va en la fase I.

El backend no cambia. La fase I confirma con `git diff c983427f` que sigue igual, y por eso no repite sus compuertas.

## 5. QA (local, navegador)

Los datos se preparan solo con la app o con el API, nunca con SQL a mano. Sirven los dos borradores a crédito de «Cliente Cobro Ejemplo» que quedaron de la segunda QA.

| Caso | Qué se verifica |
| --- | --- |
| QA-FC-01 | **El botón:**<br>• Dice «· n sin agregar».<br>• Dice «· todos agregados», deshabilitado, al agregarlos todos.<br>• Dice «· ninguno», deshabilitado, en un cliente sin otros cobros.<br>• No sale en una de contado ni en una contado pagada. |
| QA-FC-02 | **El panel:**<br>• Busca por placa, tiquete, guía y N.º de depósito.<br>• Los chips de servicio muestran su cantidad y filtran.<br>• «Fecha» filtra por rango.<br>• Sin resultados, sale el mensaje con «Limpiar filtros». |
| QA-FC-03 | **Agregar un cobro:**<br>• Al elegirlo, la fila muestra base y total, y «Guardar» lo agrega con el `Tag` «Cobro agregado».<br>• El resumen y el saldo se actualizan.<br>• El cobro ya no sale en el panel.<br>• «Cancelar» y `Esc` no agregan nada. |
| QA-FC-04 | **Quitar un cobro:** saca todas sus líneas y sus ajustes, y el cobro vuelve al panel. **«Agregar los n»:** agrega los que muestra el panel. |
| QA-FC-05 | **Facturar a crédito con un cobro agregado:** sale una sola factura, como hoy, y se emite en local. |
| QA-FC-06 | **Retenciones en el lateral:**<br>• Cada una con su % y su valor.<br>• ✎ cambia el %, y el saldo se actualiza.<br>• «Quitar» funciona.<br>• «+ Agregar» ofrece solo los tipos que faltan.<br>• Un % de 0 o de más de 100 no se guarda.<br>• `Esc` cancela. |
| QA-FC-07 | **Retenciones iguales o mayores que el total:**<br>• El requisito sale en ámbar.<br>• «— ir al campo» lleva al bloque, que lleva el borde de inválido.<br>• «Facturar» queda deshabilitado. |
| QA-FC-08 | **Una factura de $ 0 de un cliente con retenciones:**<br>• Sale «No aplican a una factura de $ 0.».<br>• «+ Agregar» queda deshabilitado.<br>• Se factura sin retenciones. |
| QA-FC-09 | **A 1440×900 y 1280×720:**<br>• La columna principal no tiene ni la sección de otros cobros ni la tabla de retenciones.<br>• Todo el lateral se alcanza.<br>• Por debajo de 64 rem, el lateral va debajo. |
| QA-FC-10 | **Regresión:** «Facturar» de contado, almacenamiento a crédito, «Facturar en grupo» y la franja «Retenciones» de la fila expandida se ven como antes. |

## 6. Riesgos

- **El `AutoComplete` con chips en su panel.** Si pulsar un chip o abrir «Fecha» cierra el panel, la fase lo arma con `InputText` y `Popover` (con la misma vista y el mismo teclado) y lo reporta.
- **El `Popover` dentro del diálogo.** Si el foco o el orden de capas fallan dentro de `AppCrudDialog`, la fase edita en el sitio: la línea se abre en el mismo lateral con los mismos campos. Lo reporta.
- **Specs que miraban las secciones de hoy** (`invoice-merge-section` y la tabla de retenciones). Cambian para mirar la fila, el panel y el bloque del lateral, con los mismos casos de negocio.
- **El frontend tiene HMR.** El usuario ve los cambios de cada fase si tiene «Facturar» abierto en su QA.

## 7. Fuera de este plan

- «Facturar en grupo».
- La configuración de retenciones del cliente.
- Cambios en el backend.
- La opción B (chips) y la C (sección plegada).
- La fusión en `develop`, el despliegue a staging y la etiqueta.

## 8. Contratos fijados en las fases

Cada fase registra aquí, al cerrar, lo que fijó y sus desviaciones.

### FE-1 (FE `c642831`, 2026-12-10)

Nota de cierre: `code_workspace/.orquestacion/facturar-compacto/fe-1-cierre.md`.

- **`InvoiceIssueLinesTable.vue`:**
  - Recibe `mergeable`, `candidates` y `mergeLoading`, y el modelo `v-model:included` (los `includeInvoiceIds`).
  - Lleva el botón, la fila, el `Tag` «Cobro agregado», el botón de quitar («Quitar el cobro {referencia}», con «(sus n líneas)» si tiene varias) y el pie con «n cobros agregados».
- **`InvoiceMergePicker.vue`** (nuevo):
  - Es un `AutoComplete` con chips de servicio y «Fecha» (`DatePicker` de rango con `append-to="self"`) en el panel.
  - Recibe `candidates` (solo las que faltan) y `disabled`; su `v-model` es el cobro elegido.
  - Emite `add-all` y `cancel`, y expone `focus()`.
  - `Escape` cierra la fila sin cerrar el modal.
- **`utils/invoice-merge.ts`:**
  - Nuevas: `mergeCandidateMatchesText`, `mergeServiceChips`, `availableMergeCandidates`, `addMergedCandidates`, `removeMergedCandidate`, `mergeCandidateLabel` y `normalizeText`, ahora exportada.
  - `IMergeCandidateFilters` pasa a `{ text, service, dateFrom, dateTo }`.
  - `IssueLineRow.origin` pasa a `{ invoiceId, reference, date, lineCount }`.
  - Salen `toggleAllVisible`, `allVisibleSelected` y `selectedMergeTotal`.
- **`data-testid`:** `invoice-merge-add` y `-add-meta`, `invoice-merge-picker`, `invoice-merge-confirm` e `invoice-merge-cancel`, `invoice-merge-panel`, `invoice-merge-chip-{servicio}`, `invoice-merge-date`, `invoice-merge-option-{id}`, `invoice-merge-add-all` e `invoice-issue-line-remove-{n}`. Salen los de la sección.
- **Desvíos:**
  1. No se dio ningún riesgo de §6: el `AutoComplete` sirvió.
  2. Con un solo cobro, el pie del panel dice «Agregar el cobro».
  3. Mientras cargan los cobros, el botón dice «· buscando…».
  4. La opción no repite el depósito ni la fecha si la referencia o el detalle ya los traen.
  5. Con «Acciones» visible, el buscador mide unos 176 px a 1440 y su texto de ayuda se corta. La sesión orquestadora se lo pasa a FE-2.
  6. No lleva el texto «Elija un cobro de la lista» del tablero, porque no estaba en el plan.

### FE-2 (FE `46a3f24`, 2026-12-10)

Nota de cierre: `code_workspace/.orquestacion/facturar-compacto/fe-2-cierre.md`.

- **`InvoiceWithholdingsEditor.vue`** es ahora el bloque del resumen del lateral, con los mismos props y el mismo `v-model`.
  - La raíz es `invoice-issue-withholdings`, con `data-count`.
  - Cada línea lleva el rótulo de C-F07-54, el %, «del IVA», el valor en rojo y ✎ (`invoice-withholding-edit`).
  - Arriba lleva «+ Agregar» (`invoice-withholding-add`) y «de {cliente}».
  - Muestra «Sin retenciones» o «No aplican a una factura de $ 0.» cuando corresponde.
  - Con R3 en falta, lleva el borde de inválido.
- **El popover** (`invoice-withholding-popover`) tiene:
  - «Tipo», solo al agregar;
  - «Porcentaje», con la validación de hoy;
  - «Sobre» y «Valor», que se recalcula al escribir;
  - «Quitar», «Cancelar» y «Guardar».
  - `Enter` guarda y `Escape` cancela. El foco vuelve al botón que lo abrió.
- **`InvoiceIssueDialog.vue`:**
  - El resumen es una `section` con dos `dl` y el bloque entre ellos, solo a crédito.
  - Sale la fila «Retenciones» (`invoice-issue-summary-retenciones`).
  - `goTo("withholdings")` enfoca el primer ✎, o «+ Agregar».
- **`InvoiceIssueLinesTable.vue`** (desvío 5 de FE-1):
  - Sin cobro elegido, la celda del buscador ocupa de «Descripción» a «Valor IVA» y mide 436 px a 1280 y a 1440.
  - Con un cobro elegido, ocupa de «Descripción» a «IVA».
  - Se hace con el `pt.bodyCell` de cada `Column`.
- **Desvíos:**
  1. El popover se ancla al bloque y no a la línea. Anclado a la línea, tapaba las de abajo. El `Popover` funcionó dentro del modal, así que no hizo falta editar en el sitio.
  2. «Porcentaje» va sin `max`. Con `max` 100, un 150 se recortaba y se guardaba; ahora lo rechaza la validación.
  3. `Escape` dentro del popover cerraba también el modal. Se corrigió: solo cierra el popover.
  4. «— ir al campo» de R3 enfoca primero un ✎. Con R3 en falta siempre hay retenciones, y lo que lo arregla es editarlas.
  5. Con un cobro elegido, el buscador ocupa de «Descripción» a «IVA».
  6. Salen `invoice-issue-withholdings-count` e `invoice-issue-summary-retenciones`. `data-count` reemplaza al contador.
