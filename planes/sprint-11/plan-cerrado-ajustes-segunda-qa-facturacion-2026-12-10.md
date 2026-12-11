# Plan cerrado — Segunda QA de Facturación: filtros por columna, grupo en la fila expandida y requisitos de «Facturar»

> **Fecha:** 10 de diciembre de 2026.
>
> **Estado:** **aprobado el 2026-12-10**.
> - La sesión orquestadora propuso el alcance ese mismo día: las 5 tablas que no cumplen, la causa del punto 2, los checks del punto 3 y el defecto de $ 0. También avisó que, con la respuesta del usuario, escribiría este plan y lo lanzaría por fases.
> - El usuario respondió «Sí, las 5».
> - Cada fase corre en su propia sesión (Opus 5.5, esfuerzo alto), lanzada por la sesión orquestadora, que registra aquí el cierre de cada fase.
> - Las notas de cierre van en `code_workspace/.orquestacion/ajustes-segunda-qa-facturacion/`, fuera de git.
>
> **Origen:** la QA local del usuario del 2026-12-10 sobre la rama `ac/ajustes-demo-facturacion`, después del plan `planes/sprint-11/plan-cerrado-ajustes-qa-facturacion-2026-12-10.md` (`DEC-110`). Pidió:
> 1. **Filtros en la columna.** «Siempre se debe priorizar los filtros por columna, solo si no hay un filtro que cubra por columna queda global». Lo pidió en los cobros de «Facturar en grupo», en «Incluir otros cobros del cliente» de «Facturar» y en la tabla de «Reajuste anual», y pidió saber qué otras tablas no cumplen antes de cambiar nada.
>    - La sesión orquestadora inventarió las tablas de `F/app`. Ver §1.
>    - El usuario eligió las 5 que no cumplen. Los reportes y las tablas sin filtros quedan como están.
> 2. **Factura QA-AQ-09.** Preguntó por qué dice «Factura en grupo» con Báscula y Guía de salida, mientras que en «Servicios» solo sale la entrada de báscula.
> 3. **Avisos de «Facturar».** «Estas alertas que aparecen esparcidas en el modal, ponerlas como checks abajo del botón cancelar, guíate de la creación de salidas».
>
> Además, en su captura de «Facturar» de un período de almacenamiento de $ 0 apareció un defecto: el botón está deshabilitado (§1, DEF-F11-040).
>
> **Base:**
> - BE `c983427f`, FE `7ec12a5` y docs `1d0a79b`.
> - Los dos repos de código están limpios, en la rama `ac/ajustes-demo-facturacion`.
> - El API (5281) y el frontend (3000) siguen corriendo para la QA del usuario.
>
> **Rama:** la misma, `ac/ajustes-demo-facturacion`. La fusión de toda la rama en `develop` sigue esperando la aprobación del usuario.
>
> **Backend:** no cambia. **Migración:** ninguna.
>
> **Rutas:** `B/` = `Backend/wms-api/` (solo se cita), `F/` = `Frontend/wms/`, `D/` = `docs/`.

## 1. Estado actual (con su fuente)

### Filtros de las tablas

- **Las tablas de listado ya cumplen.** Unas 45 páginas usan `AppDataTable` (`F/app/components/app/AppDataTable.vue`), con el filtro en la columna (`filter` de `AppColumn`, `F/app/types/app-table.ts`).
  - La tabla pinta cada filtro en la fila de filtros (`filterDisplay="row"`) con `AppDataTableFilter.vue`.
  - Los filtros de texto esperan 300 ms; las listas rigen al momento.
  - «Limpiar filtros» va en la barra.
- **La regla escrita** es `D/contexto/convenciones-tecnicas.md` §3, «Tablas de listado», «Filtros»: «en la columna, no en una búsqueda global». Facturas lleva fuera de la tabla «solo lo que no tiene columna» (`DEC-109`).
- **Las tablas que no cumplen son 5.** Tienen los filtros encima de la tabla:

  | # | Tabla | Archivo | Dónde | Filtros de hoy | Datos |
  | --- | --- | --- | --- | --- | --- |
  | T1 | «Cobros» | `F/app/features/billing/components/InvoiceGroupIssueDialog.vue` (lógica en `utils/invoice-group.ts`) | `/billing` → «Facturar en grupo» | «Día», «Servicio» y «Destinatario: nombre o documento» | En el cliente, con casillas |
  | T2 | «Incluir otros cobros del cliente» | `F/app/features/billing/components/InvoiceMergeSection.vue` (lógica en `utils/invoice-merge.ts`) | «Facturar» | «Servicio», «Depósito: N.º o documento», «Fecha» (rango) y «Limpiar» | En el cliente, con casillas y «Seleccionar todos» |
  | T3 | Clientes | `F/app/features/rates/components/BulkTariffCustomerPicker.vue` | `/rates/agreements` → «Reajuste anual» y «Aplicar tarifa a varios» | «Buscar por nombre o NIT» (parámetro `customer`), «Usa el modelo» y «Solo marcados» | En el servidor, 10 por página, con casillas |
  | T4 | Artículos | `F/app/features/foreign-trade/components/EntryPackingListDialog.vue` | Depósito de CE → Entradas → «Agregar de la lista de empaque» | «Buscar artículo: Código, descripción o producto» (parámetro `search`) y el importador | Todos los del importador (`all: true`), con selección |
  | T5 | Tarifas del cliente | `F/app/features/rates/components/CustomerTariffsBlock.vue` | Fila expandida de `/rates/agreements` | Casilla «Incluir terminadas» (`status`) | En el cliente |

- **`AppDataTable` no tiene selección por casillas**, y T1 a T4 la usan.
- **Quedan como están**, por decisión del usuario:
  - **Los 14 reportes** (`/reports/*`, reportes de Báscula y de Facturación). Tienen sus criterios en una tarjeta con «Consultar».
  - **Las tablas sin filtros:** vistas previas de «Reajuste anual» y de «Aplicar tarifa a varios», «Clientes que lo usan», «Tarifas que usan el modelo», la importación de listas de empaque y los borradores de almacenamiento.
- Pendientes (`/billing`), Notificaciones y Trazabilidad no son tablas: son listas con su excepción en `DEC-088`.

### Por qué QA-AQ-09 muestra un solo servicio (DEF-F11-039)

QA-AQ-09 es un grupo de contado de dos facturas, la del tiquete 2026T00021 y la de la guía 2026S00003, con un mismo N.º SIIGO. Facturas lleva una fila por grupo, pero su fila expandida (`F/app/features/billing/components/invoice-table/InvoiceTableExpansion.vue`, de FE-1 del plan anterior) solo lee el detalle de la factura de la fila (`useInvoiceDetail(invoice.id)`, la que dice «Esta factura»). Por eso:
- «Servicios» trae solo las `operations` de esa factura: la entrada de báscula.
- «Pagos» trae solo su pago de $ 25.000, aunque la fila dice «Valor $ 50.000 · Saldo $ 0».

El bloque «Factura en grupo» (`InvoiceGroupBlock`) sí lista los dos cobros. Cada uno lleva su `invoiceId` (`invoiceGroupChargeSchema`, `F/app/features/billing/contracts/invoice.ts`). Pasa igual con un grupo de un solo servicio en su pestaña, por ejemplo varios tiquetes en Báscula.

### Avisos de «Facturar»

`F/app/features/billing/components/InvoiceIssueDialog.vue` (D8 de `DEC-110`) reparte sus avisos:
- la tasa de cambio vencida (`draft.blocker`, `Message` ámbar arriba, con «Ir a Tasas de cambio»);
- el de $ 0 (`zeroNotice`) y el de «contado ya pagada» (`Message` informativos dentro de «Líneas»);
- el error de las líneas (`errors.lines`) y el de las retenciones (`preview.withholdingsExceedTotal`), en rojo bajo sus secciones;
- los errores de destinatario, fecha y N.º SIIGO, bajo cada campo, tras pulsar «Facturar».

El modelo a seguir es la creación de salidas, `F/app/features/exits/components/ExitFormSummary.vue`, en `/operations/entries/exits` («Nueva salida»):
- «Para emitir la guía · k de n» con una barra de avance;
- la lista de requisitos: check verde si está cumplido o, si falta, en ámbar con «— ir al campo», que lleva al campo;
- el botón deshabilitado hasta completar, con «Se habilita cuando todos los requisitos estén completos.».

### Factura de $ 0 con retenciones (DEF-F11-040)

Si el cliente tiene retenciones configuradas, «Facturar $ 0» sale deshabilitado con «Las retenciones deben sumar menos que el total de la factura.». La regla R3 exige suma < total, y 0 no es menor que 0. Así está en dos lugares:
- en el frontend, `withholdingsExceedTotal = withholdingResults.length > 0 && retenciones >= total` (`F/app/features/billing/utils/invoice-issue-math.ts`);
- en el backend, `InvoiceWithholdingRules.Validate` (`B/Wms.Domain/Billing/InvoiceWithholdingRules.cs`).

Un período de almacenamiento de $ 0 (D3 de `DEC-109`) de un cliente con retenciones solo se factura si se borran a mano. El backend toma la lista que envía el frontend (`IssueInvoiceCommand.Withholdings`), y con la lista vacía `Validate` devuelve 0 sin error.

## 2. Decisiones

### Punto 2 — La fila expandida de un grupo (DEF-F11-039)

- **D1.** Si la factura de la fila está en un grupo (`detail.invoiceGroup`), la fila expandida reúne **todos los cobros no anulados del grupo**:
  - Lee el detalle de cada `invoiceGroup.charges[].invoiceId` no anulado, bajo `['billing']`, para que las acciones lo refresquen. Lo hace con una consulta por cobro, con `useQueries` o el equivalente que ya use la app.
  - **«Servicios»** lleva una tarjeta por operación de cada cobro. El contador cuenta todas, y siguen las reglas de abiertas y cerradas (D11 de `DEC-110`).
  - **«Pagos»** lista los pagos de todos, con una columna «Cobro» (la referencia del cobro: tiquete, guía, placa o depósito). «Pagado» y «Pendiente» suman todos y coinciden con «Valor · Saldo» de la fila. «Anular pago» actúa sobre la factura del cobro de ese pago.
  - **La franja «Retenciones»** suma las de los cobros. Un grupo de contado no tiene, y sigue diciendo «Sin retenciones».

  Rige en todas las pestañas de Facturas y en Archivadas. Una factura que no está en un grupo no cambia. La página de una factura (`/billing/invoices/[id]`) tampoco cambia, porque muestra esa factura.

### Punto 3 — Requisitos de «Facturar» como checks

- **D2.** **`AppRequirementList`** es un componente reutilizable nuevo en `F/app/components/app/`, extraído de `ExitFormSummary`:
  - encabezado «{título} · k de n», con la barra de avance;
  - la lista de requisitos: check verde si está cumplido o, si falta, en ámbar con «— ir al campo», que emite `go` con su clave;
  - líneas informativas opcionales, con ⓘ en azul, que no cuentan en «k de n»;
  - la nota opcional «Se habilita cuando todos los requisitos estén completos.».

  `ExitFormSummary` pasa a usarlo sin cambio visible y conserva sus `data-testid`.
- **D3.** **«Facturar»** (crédito, contado y almacenamiento) lleva, en el lateral y **debajo de «Cancelar»**, «Para facturar · k de n» con `AppRequirementList`. Los requisitos dependen del caso:

  | Requisito | Cuándo sale | «Ir al campo» |
  | --- | --- | --- |
  | «Tasa de cambio vigente» | Solo con `draft.blocker`, con el enlace «Ir a Tasas de cambio» | Abre Tasas de cambio |
  | «Destinatario» | Siempre | El destinatario |
  | «Fecha de la factura» | Siempre | El selector de fecha |
  | «N.º SIIGO» | Cuando `requiresNumber` | El campo |
  | «Valores de las líneas mayores que cero» | Cuando hay líneas editables | La tabla de líneas |
  | «Retenciones menores que el total» | A crédito, con retenciones y total mayor que $ 0 | La sección «Retenciones» |

  Las líneas informativas son el aviso de $ 0 (`zeroNotice`) y «Factura de contado ya pagada: los valores no se modifican.».

  Además:
  - **Salen los `Message` repartidos:** el de la tasa, el de $ 0, el de «contado ya pagada», el de las líneas y el de las retenciones. Los textos de error bajo destinatario, fecha y N.º SIIGO dejan de repetirse: el campo conserva su borde de inválido y el texto queda en su requisito.
  - **«Facturar $ X» queda deshabilitado** hasta cumplir todos los requisitos, con la nota de D2, como en salidas. La validación al enviar se queda como resguardo.
  - **Observaciones** sigue en el lateral, debajo del bloque.
  - Por debajo de 64 rem, el lateral baja con el bloque (D8 de `DEC-110`).
  - «Facturar en grupo» no cambia: su pie fijo ya muestra la validación del N.º SIIGO.

### Defecto de $ 0 con retenciones (DEF-F11-040)

- **D4.** **Una factura de $ 0 no lleva retenciones.** Con total 0:
  - `withholdingsExceedTotal` es falso y el resumen muestra «Retenciones $ 0».
  - La sección «Retenciones» muestra «Una factura de $ 0 no lleva retenciones.» en lugar de la tabla, con «Agregar retención» deshabilitado. Sus filas se conservan por si el total cambia, por ejemplo al incluir otros cobros.
  - El envío manda `withholdings: []`.
  - El requisito «Retenciones menores que el total» no sale.

  El backend no cambia: la lista vacía ya pasa. La regla R3 sigue igual para todo total mayor que $ 0.

### Punto 1 — Filtros en la columna (T1 a T5)

- **D5.** **La forma.** Las 5 tablas pasan sus filtros a la fila de filtros de la tabla (`filterDisplay="row"`), con los mismos controles de `AppDataTable` (`AppDataTableFilter`):
  - el texto espera 300 ms;
  - las listas rigen al momento;
  - el rango, cuando está completo.

  Con algún filtro activo, sale «Limpiar filtros», como en `AppDataTable`. La selección y su lógica no cambian: lo marcado se conserva aunque el filtro lo oculte, y el contador de marcados sigue contándolo.

  Lo que no tiene columna queda encima de la tabla. Si la fase ve más limpio darle la selección a `AppDataTable` y usarlo en estas tablas, puede hacerlo, sin romper ninguno de sus usos, y lo reporta como desvío.
- **D6.** **Por tabla:**
  - **T1, «Cobros» de «Facturar en grupo»:**
    - «Día» pasa a un `select` en «Fecha», con los días de los cobros, como hoy.
    - «Servicio» pasa a un `select` en «Servicio».
    - «Destinatario» pasa a un texto en «Facturar a» (nombre o documento).
    - Sale la fila de filtros de arriba.
    - La preselección (DEF-F11-037), la casilla del encabezado y «n cobros marcados» no cambian.
  - **T2, «Incluir otros cobros del cliente»:**
    - «Servicio» pasa a un `select` en «Servicio», que también cuenta los `services[]` de una factura unida, como hoy.
    - «Depósito» pasa a un texto en «Depósitos» (N.º o documento, como hoy).
    - «Fecha» pasa a un rango en «Fecha».
    - Salen la fila de filtros y su «Limpiar».
    - «Seleccionar todos» actúa sobre las filas visibles, como hoy.
  - **T3, Clientes de «Reajuste anual» y «Aplicar tarifa a varios»:**
    - La búsqueda pasa a un texto en «Cliente» (nombre o NIT, parámetro `customer`).
    - «Usa el modelo» y «Solo marcados» quedan encima de la tabla, porque no tienen columna.
    - La casilla del encabezado (D17 de `DEC-110`) marca todos los del filtro, que ahora incluye el de la columna.
    - El tope de 200 no cambia.
  - **T4, Artículos de la lista de empaque:**
    - «Código», «Descripción» y «Producto» llevan su filtro de texto.
    - Los filtros rigen en el cliente sobre los artículos ya cargados (`all: true`), y la consulta deja de enviar `search`.
    - El importador queda encima de la tabla, porque fija qué artículos se cargan.
  - **T5, Tarifas del cliente:**
    - «Incluir terminadas» pasa a un `multiselect` en «Vigencia», con los rótulos de vigencia de la app. Por omisión filtra vigentes y programadas, como hoy.
    - Se traduce al parámetro `status`.
- **D7.** **La regla queda escrita** en `D/contexto/convenciones-tecnicas.md` §3, «Tablas de listado», «Filtros», y vale para **toda tabla**, también la de un modal o de una fila expandida:
  - Los filtros van en la columna.
  - Encima de la tabla queda solo lo que no tiene columna. Ejemplos: «Usa el modelo», «Solo marcados», el importador que fija la lista de empaque y el depósito que fija Existencias.
  - Quedan fuera de la regla los reportes con criterios y «Consultar», y las listas de `DEC-088`.

  `DEC-111` lo registra.

## 3. Contratos

Ninguno nuevo y ninguno cambia. D1 usa `GET /billing/invoices/{id}` (C-F08-06) por cobro, y D4 envía la lista vacía que el backend ya acepta.

## 4. Archivos

| Fase | Archivos (principales) |
| --- | --- |
| FE-1 | **Nuevo:** `F/app/components/app/AppRequirementList.vue`, con su spec.<br>**Cambian:**<br>• `F/app/features/exits/components/ExitFormSummary.vue`<br>• `F/app/features/billing/components/InvoiceIssueDialog.vue`, `InvoiceIssueLinesTable.vue` (el slot `notice`) e `InvoiceWithholdingsEditor.vue`<br>• `F/app/features/billing/utils/invoice-issue-math.ts` (D4)<br>• `F/app/features/billing/components/invoice-table/InvoiceTableExpansion.vue` y `F/app/features/billing/composables/invoice.queries.ts` (D1)<br>**Specs:** `invoice-issue-dialog`, `invoice-issue-merge`, `invoice-issue-math`, `invoice-table-expansion`, `ExitForm`, `YardExitDialog` y la nueva. |
| FE-2 | **Cambian:**<br>• `F/app/features/billing/components/InvoiceGroupIssueDialog.vue` y `utils/invoice-group.ts`<br>• `F/app/features/billing/components/InvoiceMergeSection.vue` y `utils/invoice-merge.ts`<br>• `F/app/features/rates/components/BulkTariffCustomerPicker.vue`<br>• `F/app/features/foreign-trade/components/EntryPackingListDialog.vue`<br>• `F/app/features/rates/components/CustomerTariffsBlock.vue`<br>• si hace falta, `F/app/components/app/AppDataTable.vue` o `AppDataTableFilter.vue`<br>**Specs:** las de esos archivos (`invoice-group`, `invoice-issue-merge`, `BulkTariffCustomerPicker`, `TariffBulkAdjustmentDialog`, `BulkTariffDialog` y las de lista de empaque y tarifas que haya). |
| I | **Documentos:**<br>• `D/contexto/decisiones.md` (`DEC-111`)<br>• `D/contexto/convenciones-tecnicas.md` (D7)<br>• `D/contexto/patrones-de-interfaz.md` (PI-32: los requisitos de «Facturar» con `AppRequirementList`)<br>• `D/qa/resultados/defectos/DEF-F11-039.md`, `DEF-F11-040.md` e `INDICE.md`<br>• `D/contexto/estado.md`, `D/planes/README.md`, este plan y el informe `D/planes/sprint-11/informe-qa-ajustes-segunda-qa-facturacion-2026-12-10.md`<br>**Evidencias:** `D/planes/sprint-11/evidencias-ajustes-segunda-qa-facturacion/`. |

## 5. Fases

Van en orden y en la misma rama y carpeta, una sesión cada una.

| Fase | Qué | Depende de | Cierre |
| --- | --- | --- | --- |
| FE-1 | D1 (DEF-F11-039), D2, D3 y D4 (DEF-F11-040) | — | **Cerrada el 2026-12-10** (FE `87fe1df`). Pasan las 151 pruebas acotadas; `yarn typecheck` y lint de lo tocado en verde. Revisada en el navegador sin emitir facturas. Detalle en §9 |
| FE-2 | D5 y D6 (T1 a T5) | FE-1 | **Cerrada el 2026-12-10** (FE `46bc6bc`). Pasan las 173 pruebas acotadas (22 archivos); `yarn typecheck` y lint de lo tocado en verde. En el navegador se vieron T1, T3, T4 y T5; T2 no, por falta de datos locales. Detalle en §9 |
| I | Compuertas del FE (`yarn test`, `yarn typecheck`, `yarn lint`, `yarn build`), QA-AQ2-01 a 10 en el navegador y documentos. Deja corriendo el API (5281) y el frontend (3000) | FE-2 | **Cerrada el 2026-12-10, salvo la fusión, que espera al usuario** (FE `861e768` y `e22168a`). `yarn test` 1730 de 1730, `typecheck` 0, `build` correcto, lint 44 errores (los mismos de antes, ninguno nuevo). QA-AQ2-01 a 10 en PASA; `DEF-F11-039` y `DEF-F11-040` verificados; `DEC-111`. Informe `informe-qa-ajustes-segunda-qa-facturacion-2026-12-10.md`. Detalle en §9 |

El backend no cambia. La fase I confirma con `git diff c983427f` que sigue igual, y por eso no repite sus compuertas.

## 6. QA (local, navegador)

Los datos se preparan solo con la app o con el API, nunca con SQL a mano.

| Caso | Qué se verifica |
| --- | --- |
| QA-AQ2-01 | **QA-AQ-09**, en «Consolidadas» y en Archivadas si aplica, al expandir la fila:<br>• «Servicios» tiene 2 tarjetas (báscula y guía), cerradas.<br>• «Pagos» tiene los 2 pagos, cada uno con su cobro.<br>• «Pagado» suma $ 50.000 y coincide con la fila. |
| QA-AQ2-02 | En un grupo de un solo servicio con varios cobros (si no lo hay, se arma con «Facturar en grupo»):<br>• En su pestaña sale una tarjeta por cobro.<br>• «Anular pago» de un pago abre el diálogo de ese cobro. Se cancela sin anular. |
| QA-AQ2-03 | «Facturar» a crédito:<br>• «Para facturar · k de n» va debajo de «Cancelar».<br>• Lo que falta sale en ámbar, y «— ir al campo» lleva al campo.<br>• «Facturar» se habilita al completar.<br>• No queda ningún `Message` repartido. |
| QA-AQ2-04 | «Facturar» de un período de almacenamiento de $ 0 de un cliente con retenciones:<br>• La sección dice «Una factura de $ 0 no lleva retenciones.».<br>• «Facturar $ 0» se habilita.<br>• Se factura sin retenciones (se emite una). |
| QA-AQ2-05 | «Facturar» de contado ya pagada: la línea informativa y sin el requisito de líneas.<br>Con la tasa vencida (si se puede preparar por la app): el requisito con su enlace. |
| QA-AQ2-06 | «Nueva salida» se ve igual que antes, ahora con `AppRequirementList`. |
| QA-AQ2-07 | T1, «Facturar en grupo»:<br>• Filtros en «Fecha», «Servicio» y «Facturar a».<br>• Lo marcado se conserva al filtrar.<br>• La preselección no cambia. |
| QA-AQ2-08 | T2, «Incluir otros cobros»:<br>• Filtros en «Servicio», «Depósitos» y «Fecha».<br>• «Seleccionar todos» marca solo lo visible. |
| QA-AQ2-09 | T3, en «Reajuste anual» y «Aplicar tarifa a varios»:<br>• Filtro en «Cliente».<br>• «Usa el modelo» y «Solo marcados» quedan arriba.<br>• La casilla del encabezado marca todos los del filtro. |
| QA-AQ2-10 | T4: filtros en «Código», «Descripción» y «Producto».<br>T5: «Vigencia» con vigentes y programadas por omisión; al sumar terminadas, salen. |

## 7. Riesgos

- **D1 lee un detalle por cobro.** Un grupo grande hace varias lecturas al expandir, aunque solo se leen al abrir la fila. Si la fase ve un grupo de más de 20 cobros, lo reporta.
- **D3 deshabilita «Facturar».** Las specs que pulsaban «Facturar» con datos incompletos para ver el error cambian para mirar el requisito.
- **D5, la selección con filtros:** marcar u ocultar no debe perder lo marcado. Cada tabla lleva una spec de eso.

## 8. Fuera de este plan

- Los reportes con criterios y «Consultar».
- Las tablas sin filtros (§1).
- Filtros nuevos que hoy no existen, como «Método» en T1 o «Importadores» en T3.
- Cambios en el backend.
- La fusión en `develop`, el despliegue a staging y la etiqueta.

## 9. Contratos fijados en las fases

### FE-1 (FE `87fe1df`, 2026-12-10)

**Qué quedó.**
- **D1:** la fila expandida de un grupo lee el detalle de cada cobro no anulado.
  - Muestra una tarjeta por operación y todos los pagos, con la columna «Cobro».
  - «Pagado» y «Pendiente» suman todos, y las retenciones también.
  - «Anular pago» actúa sobre la factura de su cobro.
- **D2:** `AppRequirementList` es nuevo. `ExitFormSummary` lo usa sin cambio visible.
- **D3:** «Para facturar · k de n» va debajo de «Cancelar» y salen los `Message` repartidos.
  - «Facturar $ X» queda deshabilitado hasta cumplir todo.
  - «— ir al campo» enfoca el campo y lo desplaza a la vista.
- **D4:** una factura de $ 0 se envía con `withholdings: []`, y su sección lo avisa.

En el navegador, QA-AQ-09 (Archivadas → «Consolidadas») muestra 2 tarjetas y 2 pagos que suman $ 50.000. No se emitió ninguna factura.

**Desvíos aceptados.**
1. `AppRecipientPicker` gana la prop opcional `errorText`, para que los errores de «Conductor» y «Persona no registrada» no se repitan bajo el campo.
2. El requisito de la tasa muestra en gris el texto del bloqueo, que dice qué semana falta.
3. Los bordes de inválido se encienden al pulsar «— ir al campo» o «Facturar».
4. La factura de la fila entra siempre en la fila expandida, aunque esté anulada. Si no, la fila de una anulada en Archivadas quedaría vacía.

**Para la fase I.**
- Armar el grupo de un solo servicio de QA-AQ2-02.
- Probar un caso a crédito incompleto (QA-AQ2-03) y el de la tasa vencida.
- Emitir el período de $ 0 (QA-AQ2-04).
- Documentar `AppRequirementList` y `errorText` en PI-32.

### FE-2 (FE `46bc6bc`, 2026-12-10)

**Qué quedó.**
- T1 a T5 tienen los filtros en la fila de filtros de la tabla, con `AppDataTableFilter`.
- Lo marcado se conserva aunque el filtro lo oculte, y el contador lo cuenta.
- Hay dos piezas nuevas:
  - el composable `useColumnFilters`, con los mismos tiempos de `AppDataTable`;
  - `mergeVisibleSelection`, que conserva lo marcado oculto.
- Las tablas con casillas (T1 a T4) llevan una spec de la selección con filtros.

**Desvíos aceptados.**
1. `AppDataTable` no ganó la selección. T5 está agrupada por servicio y T3 tiene su propia casilla del encabezado, así que pasarlas habría puesto en riesgo sus unos 45 usos.
2. **T1 factura también lo marcado que el filtro oculta**, que es lo que pide D5. Antes solo contaba y enviaba lo marcado entre lo visible. La preselección marca todos los cobros del destinatario, aunque estén ocultos, y ya no se rehace al filtrar.
3. En T5, «Limpiar filtros» vuelve a vigentes y programadas. Si «Vigencia» queda vacía, se piden los tres estados.
4. Cambian estos `data-testid`:
   - `customer-tariffs-include-ended` pasa a `customer-tariffs-filter-status`;
   - salen `invoice-group-filters` e `invoice-merge-filters`.
5. Los textos de ayuda dicen «Todos» o «Todas», como en `AppDataTable`.

**Para la fase I.**
- Armar por la app los datos de QA-AQ2-08 (T2: dos borradores a crédito del mismo cliente) y verlo.
- «Vigencia» muestra «2 seleccionados» en lugar de los rótulos, igual que el estado de Facturas. Es un comportamiento previo de `AppDataTableFilter`.
- En T1 y T4, PrimeVue pone la casilla del encabezado en la fila de filtros. Se ve en la QA.
- Documentar `useColumnFilters` y `mergeVisibleSelection` en D7.

### I (FE `861e768` y `e22168a`, 2026-12-10)

**Qué quedó.**
- Compuertas del FE sobre `e22168a`: `yarn test` 1730 de 1730 en 259 archivos (antes 1704), `yarn typecheck` sin errores, `yarn build` correcto y lint con 44 errores y 144 avisos, los mismos de la fase I anterior. El backend sigue en `c983427f`, sin cambios.
- QA-AQ2-01 a 10 en PASA en local, con evidencias en `evidencias-ajustes-segunda-qa-facturacion/`. Se emitió solo la factura de $ 0 del período `2026INSP00001` (QA-AQ2-04).
- `DEF-F11-039` y `DEF-F11-040` verificados; `DEC-111` registra D1 a D7 y enmienda `DEC-110`.
- D7 quedó en `convenciones-tecnicas.md` §3 («Filtros»), y `AppRequirementList` y `errorText` en PI-32.

**Desvíos aceptados.**
1. `861e768`: la spec de `CustomerTariffsBlock` desmonta sus componentes antes de vaciar el `body`. El `MultiSelect` de FE-2 pintaba tarde y la suite completa terminaba con 8 errores no manejados.
2. `e22168a`: el resumen de «Facturar» mostraba «Retenciones − $ 0» en rojo; D4 pide «$ 0», así que sin retenciones sale sin signo ni color (`DEC-002`).
3. QA-AQ2-02 usó el grupo de un solo servicio que ya existía (QA-AQ-02, Báscula). «Anular pago» está deshabilitado en todos los grupos locales por la regla previa del único pago de una contado con N.º SIIGO, así que su diálogo no se abrió; lo cubre la spec.
4. La tasa vencida de QA-AQ2-05 no se preparó: exige un depósito sin la TRM de su semana y habría que tocar las tasas vigentes. Lo cubre la spec de FE-1; se vio el caso de contado pagada.
5. La QA se hizo con la sesión de administrador.

