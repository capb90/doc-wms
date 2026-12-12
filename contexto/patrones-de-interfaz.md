# Patrones de interfaz — Lo que pidió el usuario en la QA manual de la fase 2

> **Para qué sirve:** que las pantallas nuevas salgan como el usuario las pidió, sin repetir los errores de diseño que ya corrigió. Reúne en reglas los hallazgos de las revisiones de maquetación e integración de F01 a F06 (`planes/sprint-11/qa-manual/`) y lo que resolvieron sus planes de ajustes.
> **Pedido:** el usuario, 2026-11-28: «para la maquetación de F07, F08 y F09 tenga en cuenta los hallazgos que encontré y los cambios que solicité en diseño para las fases anteriores, que tenga en cuenta los patrones que solicité para que no vuelva a cometer los mismos errores en diseño».
> **Rige para:** toda pantalla nueva o rediseñada desde F07, en su plan cerrado, su maquetación y su integración.
> **Relación con `contexto/convenciones-tecnicas.md` §3:** las convenciones de código de §3 («Drawer de detalle», «Tablas de listado», «Aviso junto a un dato», «Páginas que no son listados» y «Formato numérico es-CO») siguen siendo la norma y no se repiten aquí; las reglas de abajo las citan. Si una regla de aquí pasa a ser una convención de código o una guardia, se escribe en §3 y aquí queda la referencia.

---

## 1. Cómo se usa

- **El planificador** cita en el plan cerrado, por pantalla, las reglas que aplica (PI-nn) y lista toda excepción con su porqué, para que el usuario la apruebe en la ronda de preguntas. Un mockup del usuario manda sobre el wireframe propio (PI-31).
- **El agente de maquetación** pasa la lista de §3 al cerrar cada fase, sobre cada pantalla de la fase, y la pone en su reporte con el resultado de cada punto (cumple, no aplica, o excepción aprobada con su Dn).
- **El agente de integración** la pasa de nuevo en el navegador, con datos reales, antes de fusionar.
- **Al cerrar un plan de ajustes** por un hallazgo nuevo que vale para toda la app, el agente agrega la regla aquí, con su origen, en el mismo commit de `docs`.

---

## 2. Reglas

El origen cita el archivo de hallazgos (`H-F0n` = `planes/sprint-11/qa-manual/hallazgos-*-F0n.md`, con UI o int) y el plan de ajustes que lo resolvió.

### 2.1 Página y barra de la tabla

| # | Regla | Origen |
| --- | --- | --- |
| PI-01 | **La tabla es la página.** Un listado no lleva tarjeta de título ni tarjetas de filtros encima: solo la tabla, con su barra. Tableros, formularios y reportes, sin tarjeta de título (§3, «Páginas que no son listados») | F02 (AF-129); plan de páginas sin tarjeta de título |
| PI-02 | **Todo control de la tabla va en su barra, dentro de su tarjeta.** Pestañas a la izquierda (slot `toolbar`); la acción primaria («+ Nuevo …», «+ Registrar uso») y los controles propios («Incluir anuladas», el depósito de Existencias) a la derecha (slot `toolbarEnd`), junto a «Limpiar filtros» y «Exportar». Nunca pestañas o filtros en una tarjeta aparte | H-UI-F04 3, 6 y 7; H-UI-F06 1; ajustes de UI de F04 (D1, D7, D10, D11, D13) y de F06 (D5) |
| PI-03 | **Filtros en la columna; estados en pestañas.** Sin búsqueda global ni tarjeta de filtros: cada filtro en su columna, también las fechas, con rango. Los estados de la lista van en pestañas con su contador (`Tabs`, como la cola de Báscula) | H-UI-F03 2; H-UI-F05 lista 1 y levantes 1; ajustes de UI de F03 (D9) y de F05 (D5, D28); §3 «Tablas de listado» |
| PI-04 | **Columnas, las justas.** Sin columnas que saturan o repiten lo que otra dice («Falta», «Pesos» donde no aporta). Lo que falta o un detalle va en el tooltip del estado o en un `AppAlertIcon`. Los anchos se reparten solos: solo la columna de expandir y la de acciones llevan ancho, ajustado a su contenido | H-UI-F06 1 y 4; H-UI-F05 lista 6; ajustes de UI de F06 (D1, D6, D8) y de F05 (D10) |
| PI-05 | **Datos relacionados en una columna.** Varios valores del mismo tipo, una línea por valor, con el rótulo en negrita y el valor pequeño y atenuado («Pesos (kg)»: P. bruto, P. mercancía, Tara, P. manifiesto). Nombre y documento de una persona en una columna. Tipo y número de documento en dos líneas | H-UI-F03 2 y 5; H-int-F03 12 |
| PI-06 | **La placa, siempre en `VehiclePlateTag`** (con la «D» de la duplicada), en tablas, encabezados, modales y drawers. En un listado va en su propia columna, con filtro | H-UI-F03 2 y 5; H-UI-F05 lista 4; H-int-F05 3; ajustes de UI de F05 (D8) y de la QA de F05 (D22) |
| PI-07 | **Un estado, el que le importa al usuario, con su tono.** Una sola etiqueta por registro con el estado que usa el rol (en CE, el aduanero: «Sin nacionalizar» o «Nacionalizado»), con el mismo tono en toda la app (Confirmado en verde) | H-UI-F05 lista 3; H-int-F05 4 y 6; ajustes de la QA de F05 (D4, D7, D13) |

### 2.2 Acciones

| # | Regla | Origen |
| --- | --- | --- |
| PI-08 | **Botones de acción** como §3 «Tablas de listado» y «Drawer de detalle»: `small`, con borde, de solo icono con tooltip; más de tres por tabla, todas en el menú ⋮; «Ver» de solo icono | H-f01-f02 1 y 2; H-UI-F03 2 y 5; H-int-F03 12 |
| PI-09 | **Solo acciones con propósito para ese rol.** Sin acciones que llevan a una vista vacía, sin botones que no hacen nada y sin «Ver» para un rol que no necesita el detalle | H-UI-F05 etapa 4; H-int-F05 7; H-UI-F06 4 |
| PI-10 | **Las operaciones frecuentes, donde está el registro.** Lo que el operario hace a menudo va en el menú de la fila y del drawer, no solo dentro de la edición: «Cerrar sin repesaje», «Repesar», «Imprimir etiqueta», «Finalizar montacargas» desde la fila | H-int-F03 6, 10 y 13; H-UI-F04 1; H-UI-F05 lista 7 |
| PI-11 | **Una acción secundaria no navega ni borra lo digitado.** Si el usuario sigue en el formulario, sigue con lo que escribió | H-int-F03 5; ajustes de la QA de F03 (D7) |

### 2.3 Detalle y tablas internas

| # | Regla | Origen |
| --- | --- | --- |
| PI-12 | **El detalle de solo lectura va en un drawer**, con sus acciones en el menú del encabezado y sin pie (§3 «Drawer de detalle»); no en una página aparte ni en un modal sobre un formulario | H-int-F03 9 y 11; H-int-F05 2; ajustes de la QA de F03 (D12, D13) y de F05 (D10, D11) |
| PI-13 | **Maestro-detalle con fila expandible**, no con un drawer lleno de listas ni con pestañas aparte: la fila abre bloques con tablas compactas, con el marco de la fila expandida de Levantes (`DepositTableBlock`: franja de título, tabla `size="small"`, pie con subtotales). Las acciones van solo en la fila principal | H-UI-F06 1 y 3; H-UI-F05 etapas 4 a 9 y levantes 1; ajustes de UI de F05 (D16, D31, D34) y de F06 (D9 a D11); §3 «Fila expandible» |
| PI-14 | **La fila de total**, con el estilo de los totales de Levantes: otro fondo, alineada a la derecha | H-UI-F06 1; ajustes de UI de F05 (D16, D23) |
| PI-15 | **Indicadores compactos.** Los KPI van en una franja de una línea bajo el encabezado, no en tarjetas grandes; una diferencia o advertencia, en un `AppAlertIcon` | H-UI-F05 etapa 8; ajustes de UI de F05 (D23) |

### 2.4 Formularios y modales

| # | Regla | Origen |
| --- | --- | --- |
| PI-16 | **Tarjetas sin anidar.** Una tarjeta principal por bloque (etapa, paso), sin borde, con título, descripción y los botones generales («Guardar», «Descartar cambios») en su encabezado. Sus secciones se dividen dentro de ella, no en tarjetas propias | H-UI-F05 etapas 1, 2, 5 y 7; H-UI-F03 3; ajustes de UI de F05 (D13 a D15, D18, D20) |
| PI-17 | **Los campos no aparecen ni desaparecen por otro dato:** lo que cambia es si son obligatorios (o si se pueden editar). El manifiesto se ve siempre y es obligatorio solo con carta porte | H-int-F03 4; ajustes de la QA de F03 (D6) |
| PI-18 | **Un dato se pide una sola vez en el flujo.** Si dos pasos necesitan lo mismo, el segundo toma el del primero (las observaciones de la salida) | H-int-F06 1; ajustes de la QA de F06 (D5) |
| PI-19 | **No se pide «Motivo» si la regla no lo exige.** Se pide al anular y donde una AF lo pide; si solo sirve para la auditoría, se llena solo | H-UI-F05 etapa 7; H-int-F05 3; ajustes de UI de F05 (D2) y de la QA de F05 (D16) |
| PI-20 | **Textos cortos, sin avisos explicativos.** Sin párrafos de ayuda ni avisos que explican la regla dentro de modales y formularios; los mensajes, de una línea («Sin IVA · pago inmediato»). El contexto de un modal va en la segunda línea de su encabezado, en texto pequeño | H-UI-F04 2 y 4; H-UI-F05 etapa 7 y levantes; ajustes de UI de F04 (D6, D8, D9) y de F05 (D21) |
| PI-21 | **Sin códigos internos en la interfaz:** nada de «CE-7», AF-, DEC-, H- ni nombres de reglas en rótulos, botones o mensajes | H-UI-F05 etapa 6 |
| PI-22 | **Alta rápida en un modal.** El «+» de un selector abre un modal pequeño, crea el registro y lo deja elegido; las opciones muestran su línea secundaria (producto · embalaje, NIT) | H-int-F05 1; ajustes de la QA de F05 (D8, D9); AF-54, AF-92 |
| PI-23 | **Un formulario largo no va en un modal sobre otro formulario:** es un paso de la página (el repesaje) | H-UI-F03 4; ajustes de UI de F03 (D1, D12 a D14) |
| PI-24 | **La misma entidad, con la misma distribución en todos los módulos.** La edición del ingreso de CE usa la del registro de Báscula (`F/assets/layout/_wms-registration-card.scss`) | H-UI-F05 edición del ingreso; ajustes de UI de F05 (D26, D27) |
| PI-25 | **Importar un archivo** con el patrón del importador de Ciudades: zona para soltar el archivo, y el botón «Importar» del tamaño de los demás | H-f01-f02 6; H-UI-F05 listas de empaque; ajustes de F02 (D13) y de UI de F05 (D33) |
| PI-26 | **Un interruptor cambia solo al pulsarlo**, no al hacer clic en su rótulo ni fuera de él | H-int-F05 3; ajustes de la QA de F05 (D15) |
| PI-27 | **Fila editable en una tabla:** «Guardar» y «Cancelar» de solo icono (disquete primario, ✕ `secondary`), `small`; cada campo sin rótulo visible lleva un tooltip con su rótulo | H-UI-F05 levantes; ajustes de UI de F05 (D24, D35) |
| PI-28 | **El cobro, con `AppChargeForm` como quedó rediseñado:** total fijo con su desglose, sin botón propio (cada vista pone el suyo con el total: «Cobrar {total}») y solo «Efectivo» y «Transferencia» | H-int-F06 3; ajustes de la QA de F06 (D2, D3, D9 a D11) |

### 2.5 Menú, formatos y mockups

| # | Regla | Origen |
| --- | --- | --- |
| PI-29 | **El menú de un módulo, de un solo nivel.** Un submenú solo si P-TR-01 lo dibuja y el usuario lo confirma (Báscula quedó sin «Historial»). Reportes y Configuración van en grupos por tema (plan de ajustes previos a la QA, D24 a D26); un grupo con un solo ítem visible para el rol no se muestra como grupo | H-UI-F03 1; H-int-F03 1; ajustes de la QA de F03 (D18); ajustes previos a la QA (D24 a D27) |
| PI-30 | **Números y PDF.** Formato es-CO en pantallas, PDF y Excel (§3, `DEC-082`); los PDF, con el encabezado y el pie del cliente (`Wms.Application/Common/Pdf/`) | H-int-F05 7 y 8; planes de formato numérico, de formatos de PDF del cliente y de su encabezado y pie |
| PI-31 | **El mockup del usuario manda.** Si el usuario entrega un mockup (`planes/sprint-11/qa-manual/<carpeta>/` o `levantamiento_staging/mockups/`), la pantalla sigue su estructura, orden y jerarquía, y la ubicación de sus botones, por encima del wireframe propio. Sus colores y medidas pasan a clases y tokens del proyecto, con tema claro y oscuro; sus datos no se copian, porque son de ejemplo | AF-45; H-f01-f02 (nota); H-int-F05 8 (notas); ajustes de la QA de F06 (D9) |
| PI-32 | **Las pantallas de un mismo patrón se ven iguales.** Antes de dibujar una tabla interna, un drawer, un modal de cobro o una barra, se copia la que ya quedó aprobada (la galería `/dev/components`, Levantes, la cola de Báscula, el drawer de Terceros) en lugar de hacer una variante. En las barras de las listas con panel, el número de resultados y «Limpiar» (con borde e ícono) van al extremo derecho. **Pendientes de Facturación** (`/billing`) usa otra barra: la búsqueda y el botón «Filtros» (con el contador de filtros activos) en una fila; los filtros en un popover con «Limpiar todo» arriba y «Cancelar» y «Aplicar» al pie (rigen al aplicar); debajo, «Filtrando por» con un chip por filtro activo (✕) y «Limpiar filtros»; el orden en la cabecera de la lista y «Mostrando n de N» al pie. El componente es `AppFilterPopover` (`app/components/app/`); las demás listas con panel no cambian. **Modales por pasos:** los pasos van en el encabezado, **debajo del título** (y del subtítulo), alineados a la izquierda, con `AppDialogSteps` en el slot `headerBottom` de `AppCrudDialog` (marcadores pequeños; el activo en primario y el hecho en verde, como la franja de Báscula); la X queda arriba a la derecha y el título lleva el `id` de `aria-labelledby`; sin «Paso n de N» en el subtítulo ni franja en el cuerpo, y con un ancho fijo en todos los pasos. Lo usan «Agregar cliente», «Aplicar tarifa a varios», «Reajuste anual» y «Consolidar facturas». **Modales con lateral y pie propio** (`DEC-112`, `DEC-113`): «Facturar» (`InvoiceIssueForm`: crédito, contado pagada y almacenamiento) va a dos columnas, en un `AppCrudDialog xlarge` (`min(82rem, 95vw)`, unos 1.148 px) con el lateral de 24 rem; por debajo de 64 rem, el lateral va debajo. `xlarge` es solo de «Facturar» y «Consolidar facturas»; los demás modales grandes siguen en `large`. La principal lleva «Datos de la factura», «Líneas» y «Detalle» (solo el detalle, sin observaciones, con la ayuda «Describe lo que se factura. Se imprime en la factura, debajo de los totales. Hasta 1.000 caracteres.»; `InvoiceIssueDetailSection`), cada sección con su ícono y su título. «Líneas» va sin número. El lateral, `sticky`, lleva la tarjeta «N.º SIIGO» y la tarjeta «Resumen», **sin botones** de acción del modal. La tarjeta «Resumen» (`DEC-113`, D11) tiene tres bloques en **una sola grilla de tres columnas** (texto, valor y acciones), con todos los valores alineados: «Resumen» (Subtotal, IVA y «Total factura»); «Retenciones» (la etiqueta «Acuerdo del cliente» y «+ Agregar»; cada retención con su % en un `Tag` gris, el valor en rojo con «−», y el ✎ y la «X» de solo icono; «Total retenciones» con una línea punteada) o, de contado, «Pagos»; y al pie «Neto a recibir» o «Saldo», sobre el primario claro y con el valor grande. El popover de una retención se abre junto al ✎ o a «+ Agregar» que lo abrió, y la «X» la quita sin confirmar. Los botones van en un **pie propio pegado al borde, a todo el ancho**: a la izquierda, el estado; a la derecha, «Cancelar» («Atrás» en la consolidación) y «Facturar $ X». Un modal con pie propio apaga el pie de `AppCrudDialog` (`footer: false`) y cierra con el `close` del slot. **Modal de consolidación** («Consolidar facturas», `DEC-112`, `DEC-115`): se abre desde un botón `outlined` con flecha y un popover de opciones, clon de `InvoiceRegisterPaymentMenu` (`role="menu"`, atajos de una letra, flechas, `Enter` y `Esc`): Almacenamiento («Períodos y servicios de los depósitos de un cliente, a crédito») y Otros servicios («Báscula, guía y montacargas, de contado o a crédito»). Es un `AppCrudDialog xlarge` de ancho fijo en sus dos pasos, con `AppDialogSteps` («Cobros», «Facturar») en `headerBottom` y, bajo el título, el `Tag` de la opción con el color de su ícono y una línea de contexto. **El paso 1 es una tabla libre** (`DEC-115`, D12): no hay `Select` que acoten (en Otros servicios quedan las tarjetas compactas «Forma de pago» de `AppOptionCards`); la tabla trae todos los cobros de la variante, en el orden del API y sin desplazamiento virtual. Columnas, cada una con su filtro en la fila de filtros (`AppDataTableFilter`): en Almacenamiento, casilla · «Depósito» · «Cliente» · «Servicio» · «Referencia» · «Destinatario» · «Fecha» · «Total»; en Otros servicios, casilla · «Fecha» · «Servicio» · «Referencia» · «Depósito» · «Cliente» · «Destinatario» · «Valor pagado» (de contado) o «Total». Caben a 1440 px sin desplazamiento horizontal. «Depósito» va en `font-mono`, varios separados por coma y «—» sin depósito; «Cliente», los nombres de `customers[]`; «Destinatario», el nombre y debajo el tipo en texto pequeño atenuado (los textos de `RECIPIENT_MODE_LABELS`, en `app/types/app-recipient-picker.ts`), o «Sin destinatario». Los filtros de esas tres columnas son de varias opciones, con buscador por nombre o N.º y por documento; cada opción lleva su tipo o documento y la cantidad de cobros. «Fecha» (rango), «Servicio» (`MultiSelect` con su cantidad) y «Referencia» (texto, 300 ms) siguen como en `DEC-113`. Bajo «Referencia», en texto pequeño, va lo que era «Detalle» (el período, el tipo de vehículo o la placa), y siguen «Tasa de cambio pendiente» y la nota del período, «Un período por depósito»; sale «También del depósito …». A la derecha del título, «Solo marcados» (el `ToggleSwitch` de `BulkTariffCustomerPicker`: muestra todo lo marcado, ignora los filtros y no cuenta para «Limpiar filtros») y «Limpiar filtros» (con borde), solo con algún filtro. **El filtro solo filtra** (vuelve la regla general de `DEC-111`, D5 a D7): nada sale marcado al abrir, salvo la precarga del aviso de «Facturar»; la casilla del encabezado marca o desmarca lo visible y deja lo oculto como estaba; lo marcado que el filtro oculta entra en la factura. El pie de la tabla lleva «k de n» y «Marcados $ X»; debajo, la nota «El filtro no marca: la casilla del encabezado marca lo que se ve. Lo marcado se conserva aunque el filtro lo oculte.». El pie propio del paso lleva, encima del resumen, las líneas ámbar de `DEC-113`: primero el bloqueo de Almacenamiento («Los cobros marcados no son de un mismo cliente: en Almacenamiento la factura es de un solo cliente.», D19) y después el aviso de destinatarios distintos; luego «n cobros marcados · $ X», con «(m fuera del filtro)» si hay marcados ocultos, «Cancelar» y «Siguiente: facturar» (2 o más y, en Almacenamiento, un cliente en común). El paso 2 es el cuerpo de «Facturar» en modo consolidación («Atrás» y «Cambiar cobros (paso 1)»), o `InvoiceGroupIssueForm` con el mismo marco en el contado. **En los dos pasos 2 el destinatario es un campo del formulario** (`DEC-115`, D14 y D15): con un período, el `Select` «Destinatario» de terceros con el «+» (`InvoiceRecipientSelect`); sin período y de contado, «¿A quién se factura?» con las tarjetas de `AppRecipientPicker` («Tercero registrado», «Persona no registrada» y «Consumidor final»; sin «Conductor del vehículo»). Sale precargado solo si todos los cobros tienen el mismo destinatario; si no, abre vacío en «Tercero registrado». A crédito sin período y con destinatarios distintos, bajo «Fecha de la factura» va «Plazo de pago (días)», un `InputNumber` entero de 0 a 365, obligatorio y vacío al abrir, con la ayuda «Vence el dd/mm/aaaa», y las retenciones abren en «Sin retenciones», sin la etiqueta «Acuerdo del cliente»; precargados, el plazo sigue de solo lectura («{documento} · Paga a d días», «Vence el …») y las retenciones llevan la etiqueta. Los avisos del paso 2 («Los cobros tienen n destinatarios: …» y «El plazo de pago y las retenciones se ponen a mano.») van en el pie, encima del estado. Sale `InvoiceIssueFixedRecipient` (el destinatario fijo de `DEC-114`). «Facturar» de una sola factura no cambia; volver al paso 1 conserva lo marcado. **Requisitos de un modal de emisión:** «Nueva salida» usa `AppRequirementList` (`app/components/app/`, tipos en `app/types/app-requirement-list.ts`; `DEC-111`, D2). Lleva un título con el contador «k de n» («Para emitir la guía k de n»), un ítem por requisito (verde si está; ámbar con «— ir al campo» si falta, que emite `go(key)` para enfocar el campo), líneas informativas en azul (`info`) y la nota «Se habilita cuando todos los requisitos estén completos.», con `testIdPrefix` `exit`. **«Facturar» ya no lo usa** (`DEC-112`, que enmienda D2 y D3 de `DEC-111`): sus requisitos, con las mismas claves, el mismo orden y el mismo `goTo` (tasa, destinatario, fecha, N.º, líneas y retenciones), se muestran en el **estado del pie**. Si falta algo: el ícono ámbar, el primer requisito que falta y, si faltan más, «(y n más)», sin «Ir al campo» (`DEC-113`); solo la tasa lleva «Ir a Tasas de cambio». Si no falta nada: el check verde y «Listo para facturar. Neto a recibir $ X» («Saldo $ X» en una contado pagada). Los avisos de $ 0 y de contado ya pagada van **en el pie, encima del estado** (`DEC-113`, D1), cada uno en una línea de texto pequeño con el mismo ícono ámbar del estado; sobre «Líneas» queda solo el aviso de consolidar (D15 de `DEC-112`), con su enlace. Vale para «Facturar» y los dos pasos 2. Los requisitos que no aplican no cuentan (sin líneas en una contado pagada; sin retenciones en una factura de $ 0). Los campos que faltan llevan solo el borde rojo, sin texto de error debajo ni `p-message`: para eso `AppRecipientPicker` recibe `:error-text="false"` (por defecto `true`, que conserva el texto en los demás formularios). | H-f01-f02 10; H-UI-F05 etapas («tomar de modelo…»); H-UI-F06 1; ajustes previos a la QA (D35); ajustes de la demo a Facturación (D29, `DEC-109`); ajustes de la QA de Facturación (D6, D7, D8, D9 y D16, `DEC-110`); segunda QA de Facturación (D2 y D3, `DEC-111`); «Consolidar facturas» (D1 a D4, D7, D10 y D11, `DEC-112`); ajustes de la QA de «Consolidar facturas» (D1 a D8, D11 y D12, `DEC-113`); «Consolidar facturas» por destinatario (D2 a D4, D6 y D7, `DEC-114`); «Consolidar facturas» con unión manual (D12 a D16, `DEC-115`) |

### 2.6 Celular

| # | Regla | Origen |
| --- | --- | --- |
| PI-33 | **Las listas que se usan en el celular van en tarjetas.** Activan `mobileCards` en `AppDataTable` y cada columna dice su papel en la tarjeta (`card`): el identificador de título (la placa o el producto), el estado o el tiempo arriba a la derecha con su encabezado, los datos de consulta poco usados tras «Ver más». Las acciones de la tarjeta llevan texto y miden 44 px de alto o más, y su nombre accesible nombra el registro. Hoy aplica a Vigilancia y Bodega (§3 de `contexto/convenciones-tecnicas.md`, «Vistas móviles») | Pedido del usuario del 2026-12-02; `DEC-091`; plan de vistas móviles (D1 a D4) |

---

## 3. Lista de revisión de la maquetación

Se pasa por cada pantalla al cerrar cada fase de maquetación y otra vez en la integración. En el reporte, cada punto con «cumple», «no aplica» o la Dn que aprobó la excepción.

**Página y tabla**
1. ¿Sin tarjeta de título ni tarjeta de filtros? ¿Las pestañas a la izquierda y la acción primaria y los controles a la derecha, en la barra de la tabla? (PI-01, PI-02)
2. ¿Cada filtro en su columna (fechas con rango) y los estados en pestañas con contador? (PI-03)
3. ¿Ninguna columna sobra? ¿Anchos automáticos salvo expandir y acciones? (PI-04)
4. ¿Valores relacionados agrupados en una columna, una línea por valor? (PI-05)
5. ¿Placas en `VehiclePlateTag`, y en su propia columna con filtro en un listado? (PI-06)
6. ¿Un solo estado por registro, el del rol, con el tono de la app? (PI-07)

**Acciones**
7. ¿Botones `small`, con borde, de solo icono con tooltip, y el menú ⋮ si la tabla pasa de tres? (PI-08)
8. ¿Ninguna acción vacía, sin función o que el rol no usa? (PI-09)
9. ¿Lo frecuente está en el menú de la fila y del drawer? (PI-10)
10. ¿Ninguna acción secundaria navega o borra lo digitado? (PI-11)

**Detalle**
11. ¿El detalle de solo lectura en un drawer con sus acciones en el menú del encabezado, sin pie? (PI-12)
12. ¿Un maestro-detalle con fila expandible y bloques como los de Levantes, con su fila de total? (PI-13, PI-14)
13. ¿Indicadores en una franja de una línea, sin tarjetas grandes? (PI-15)

**Formularios y modales**
14. ¿Sin tarjetas anidadas, con los botones generales en el encabezado de la tarjeta? (PI-16)
15. ¿Ningún campo aparece o desaparece por otro dato? (PI-17)
16. ¿Ningún dato se pide dos veces? ¿Ningún «Motivo» que la regla no exige? (PI-18, PI-19)
17. ¿Sin avisos explicativos, con mensajes de una línea y el contexto del modal en su encabezado? ¿Ningún código interno a la vista? (PI-20, PI-21)
18. ¿Altas rápidas en modal; ningún formulario largo en un modal sobre otro formulario? (PI-22, PI-23)
19. ¿La misma entidad se edita con la misma distribución que en otros módulos? ¿La importación con el patrón de Ciudades? (PI-24, PI-25)
20. ¿Interruptores que solo cambian al pulsarlos y filas editables con botones de solo icono? (PI-26, PI-27)
21. ¿El cobro con `AppChargeForm` rediseñado y los dos métodos de pago? (PI-28)

**Menú, formatos y mockups**
22. ¿Ítems de menú de un nivel? ¿Números es-CO y PDF con el encabezado y el pie del cliente? (PI-29, PI-30)
23. ¿La pantalla sigue el mockup del usuario, si lo hay, y copia el patrón ya aprobado en lugar de una variante? (PI-31, PI-32)
24. ¿Cumple lo de §3 de `contexto/convenciones-tecnicas.md` (drawer, tablas, aviso junto a un dato, páginas que no son listados, formato numérico) y sus guardias en verde?

**Celular**
25. Si la lista la usa un rol que trabaja en el celular, ¿va en tarjetas con el papel de cada columna y acciones con texto de 44 px? (PI-33)

---

## 4. Revisión de los planes ya escritos

| Plan | Estado al escribir este documento | Qué choca | Propuesta |
| --- | --- | --- | --- |
| F07 (`planes/sprint-11/f07-tarifas-acuerdos/plan-cerrado-f2-f07-tarifas-acuerdos-2026-11-26.md`) | Aprobado, sin ejecutar. **Los tres ajustes, aprobados por el usuario el 2026-11-28 («Aplicar los tres») y registrados como D56 a D58** | D44: `/rates/agreements/[customerId]` lleva «una tarjeta de filtro global «Estado»» (PI-03) | Pestañas en la barra de la tabla: «Vigentes y programadas» (por omisión), «Terminadas» y «Todas», con contador |
| F07 | Igual | D43: «Días del ciclo» visible solo con «Otro» (PI-17) | Siempre visible; se habilita y es obligatorio solo con «Otro» |
| F07 | Igual | D45: el diálogo «Agregar tarifa» no dice dónde va el contexto (PI-20) | El cliente (en modo acuerdo) o el servicio (en modo tarifa base) en la segunda línea del encabezado |
| F08 | Planeado y ejecutado (fusionado en `fase-2` el 2026-12-01) | — | Aplica este documento por pantalla (plan de F08, §1.5). Excepciones aprobadas: las de `DEC-088` (PI-03, PI-12 y PI-13 en Pendientes y Facturas: lista con panel de detalle, chips y búsqueda en el detalle, y el detalle de una factura en página) y D18 de la ronda 2 de ajustes (orden de las columnas de dinero en Facturación). Las de antes, D7 y D12 del plan de F08 y D21 de los ajustes de la maquetación (`DEC-087`), quedaron reemplazadas por `DEC-088` |
| F09 | Por planear | — | Igual |
| Ajustes previos a la QA completa (`planes/sprint-11/plan-cerrado-f2-ajustes-pre-qa-2026-12-01.md`) | Aprobado con §10 y ejecutado (fusionado en `fase-2` el 2026-12-01) | PI-29: el usuario pidió Reportes y Configuración en grupos (D24 a D27) | PI-29 suma los grupos por tema y la regla del grupo de un solo ítem; PI-32 suma el contador y «Limpiar» a la derecha en las barras de las listas con panel (D35). Trazabilidad e Ingreso y Salida de Vigilancia siguen los mockups del usuario (PI-31) |

Los cambios a un plan aprobado los decide el usuario; con su «sí», el plan los registra como Dn con la fecha. Los de F07: D56 (ciclo), D57 (pestañas de estado) y D58 (encabezado del diálogo), del 2026-11-28.
