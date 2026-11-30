# Plan cerrado — Fase 2 · F07 Rediseño «Clientes y acuerdos» (lista única con fila expandible, drawer de configuración, retenciones por cliente y montacargas en el servicio)

> **Fecha:** 29 de noviembre de 2026. **Estado:** Aprobado por el usuario el 2026-11-29 («Apruebo con todas»), con las seis recomendaciones de §1.6 (D29 a D34) y los cambios al hub de §10, que aplicó la integración. Ejecutado: integración fusionada en `fase-2` y carga inicial de §7.6 hecha, las dos el 2026-11-30. **QA del usuario en local aprobada el 2026-11-30** («Termine mi QA, Apruebo lo implementado»).
> **Origen:**
> - el pedido del usuario del 2026-11-29, en seis puntos (D1 a D6), y sus cuatro respuestas del mismo día (D7 a D10);
> - el diseño aprobado por partes en el lienzo «Facturación por cliente — diseño alternativo» (`https://claude.ai/artifact/9uDQQ97RwnLXTD4PzTXBZu`, fila «Rediseño: Clientes y acuerdos», seis pantallas), que hace de mockup del usuario (`PI/` PI-31): manda en estructura, orden y ubicación de botones; sus colores y medidas se pasan a los componentes del proyecto y sus datos son de ejemplo;
> - los comentarios del usuario en ese lienzo (2026-11-29): sin pestañas, filtros por columna, tarifas divididas por servicio, sin las columnas «Tarifas» y «Retenciones» en la lista, y el botón «Agregar cliente»;
> - `DEC-080`, `DEC-081`, `DEC-082`, el plan maestro, el plan cerrado de F07 (`P07/`) y el de sus ajustes para la carga inicial (`P07A/`), los dos integrados en `fase-2`;
> - `contexto/patrones-de-interfaz.md` (PI-01 a PI-32) y `contexto/convenciones-tecnicas.md` §3.
>
> **Base:** BE `fase-2` `582bb7f` · FE `fase-2` `9fc7f04` · docs `main` `9c6e2c3`. Rama: `f2/f07-rediseno-clientes-acuerdos` en BE y FE, que sale de `fase-2`.
> **Partes:** 0 (contrato, §2) · 1 (backend, una fase) · 2 (maquetación, dos fases y la revisión del usuario) · 3 (integración, una fase). **Migraciones:** ninguna.
> **Rutas:** relativas a `code_workspace/`. Prefijos: `B/` = `Backend/wms-api/`; `F/` = `Frontend/wms/app/`; `FT/` = `Frontend/wms/test/`; `D/` = `docs/`; `PM/` = `D/planes/sprint-11/plan-maestro-implementacion-fase-2-2026-11-20.md`; `P07/` = `D/planes/sprint-11/f07-tarifas-acuerdos/plan-cerrado-f2-f07-tarifas-acuerdos-2026-11-26.md`; `P07A/` = `D/planes/sprint-11/f07-tarifas-acuerdos/plan-cerrado-f2-f07-ajustes-carga-inicial-2026-11-29.md`; `P08/` = `D/planes/sprint-11/f08-operacion-facturas/plan-cerrado-f2-f08-operacion-facturas-2026-11-28.md`; `PI/` = `D/contexto/patrones-de-interfaz.md`.

**Cómo leer este plan.** El ejecutor de cada parte lee §0, §1, §2.1 y la sección de su fase en §7. Las líneas citadas son de `fase-2` `582bb7f` (BE) y `9fc7f04` (FE); cada ejecutor las confirma con `grep` antes de cambiar. Los IDs de este plan llevan la letra R: `C-F07R-nn` y `QA2-F07R-nnn`. Las decisiones `Dn` son propias de este plan y solo reemplazan las de `P07/` y `P07A/` donde lo dicen.

---

## 0. Instrucciones para el ejecutor

Rigen las diez instrucciones de `P07A/` §0, con estos cambios:

1. **Rama:** `f2/f07-rediseno-clientes-acuerdos`, desde `fase-2`. La fusión en `fase-2` la hace la integración (§7.5), en los dos repos a la vez.
2. **Sin migración.** Si `dotnet ef migrations has-pending-model-changes` no sale limpio, algo se tocó de más: detente y pregunta.
3. **El lienzo manda en la estructura (PI-31), no en los estilos.** Cada pantalla se arma con los componentes del proyecto (`AppDataTable`, `AppDetailDrawer`, `AppDetailSection`, `AppCrudDialog`, `AppRowActions`, `DepositTableBlock`, `AppAlertIcon`) y pasa la lista de `PI/` §3. Los datos del lienzo son ficticios y no se copian a pruebas ni a simulados; se usan los de `P07A/` §0.7.
4. **Nada de lo que hoy funciona se pierde sin una Dn que lo diga.** §1.4 lista qué se conserva, qué se mueve y qué se retira.

---

## 1. Decisiones

### 1.1 Pedido del usuario (2026-11-29)

| # | Decisión | Fuente |
| --- | --- | --- |
| D1 | **Una lista única, «Clientes y acuerdos»**, reúne «Acuerdos» y «Configuración de facturación» | Usuario, punto 1 |
| D2 | **Tabla con fila expandible.** Las columnas muestran la configuración de facturación del cliente; la fila expandida, sus tarifas agrupadas por servicio, con «Agregar tarifa» (el modal de hoy, con el simulador) y «Reajuste anual» | Usuario, punto 2; comentario en el lienzo: «Estas tarifas sí se deben dividir por servicios» |
| D3 | **La configuración del cliente se ve en un drawer**, que abre un botón con el icono de configuración en «Acciones». Muestra lo que hoy está en `/billing/configurations/[customerId]`, más claro | Usuario, punto 3 |
| D4 | **Alta de cliente por pasos, en un modal.** Paso 1: buscar el cliente; si ya está en la tabla, se filtra y se cierra. Si no, paso 2: configuración de facturación; al crear, la tabla queda filtrada en él para agregarle tarifas | Usuario, punto 4 |
| D5 | **Se conservan «Importar plantilla» y «Descargar plantilla»**; su ubicación la decide el plan (D17) | Usuario, punto 5 |
| D6 | **Las tarifas de montacargas dejan su página** (`/admin/forklift-rates`) y se ven en el drawer del servicio MONTACARGAS de `/rates/services` | Usuario, punto 6 |

### 1.2 Respuestas del usuario a las preguntas del diseño (2026-11-29)

| # | Decisión | Fuente |
| --- | --- | --- |
| D7 | **Las retenciones se definen una sola vez, por cliente, y se aplican a quien pague la factura**, sea el cliente u otro tercero. **Reemplaza a `P07/` D52** («retenciones del tercero que paga») y precisa D43: ya no hay retenciones del «Facturar a» general ni de cada excepción | Usuario: «Solo se debe definir 1 vez las retenciones y aplica a quien pague […] porque en el excel no define un porcentaje diferencial, solo 1 por línea» |
| D8 | **«Importadores y exportadores» y «Excepciones por importador» son una sola tabla**, con la columna «Facturar a»: por omisión el «Facturar a» general, y otro tercero solo donde se indique | Usuario: «Unirla con las excepciones (Recomendada)» |
| D9 | **La fila expandida lista solo las tarifas propias del cliente.** Un servicio sin tarifa propia no aparece: para él rige la tarifa general de «Tarifas de servicios» | Usuario: «Solo las del cliente (Recomendada)» |
| D10 | **«Reajuste anual» es por cliente y con vista previa:** pide porcentaje, fecha y redondeo, muestra cada tarifa con su valor actual y el nuevo, que se corrige a mano, y al confirmar crea las tarifas programadas | Usuario: «Por cliente, con vista previa (Recomendada)» |

### 1.3 Decisiones del plan

| # | Decisión | Fuente |
| --- | --- | --- |
| D11 | **Ruta y menú.** La lista vive en `/rates/agreements` (se reescribe `F/pages/rates/agreements/index.vue`). El grupo «Tarifas y acuerdos» del menú queda con dos ítems: «Clientes y acuerdos» (`/rates/agreements`) y «Tarifas de servicios» (`/rates/services`) (`F/components/layout/menu-model.ts:171-174`). Miga de pan: «Tarifas y acuerdos › Clientes y acuerdos» | D1, D6; PI-29 |
| D12 | **Quién sale en la lista:** todo cliente con configuración de facturación **o** con al menos una tarifa de acuerdo. Hoy son dos listas con conjuntos distintos (`B/Wms.Application/Agreements/Queries/GetAgreements/GetAgreementsHandler.cs:28-30` y `GetBillingConfigurationsHandler`). Un cliente con tarifas y sin configuración muestra los valores por omisión atenuados y un `AppAlertIcon` (`info`): «Sin configuración: se cobra con los valores por omisión.» | D1; `P07/` D14 |
| D13 | **Columnas de la lista:** expandir · Cliente (nombre y, debajo, el documento) ↕ · Importadores (los dos primeros y «+n más») · Ciclo · Días de pago ↕ · Límite de crédito ↕ · Preferencia · Facturar a (y, debajo, «n con otro pagador») · Acciones (⚙ «Configuración de facturación», solo icono con tooltip). **Sin «Tarifas» ni «Retenciones»** (el usuario las quitó en el lienzo). Filtros por columna: cliente (nombre o NIT), importador (nombre o NIT), ciclo, preferencia y «Facturar a». Sin pestañas | Lienzo; comentarios del usuario; PI-03 a PI-05, PI-08 |
| D14 | **Fila expandida** (`AppDataTable` con `expandable`, `F/components/app/AppDataTable.vue:51-52`, y un `DepositTableBlock`, PI-13): título «Tarifas» con su contador; a la derecha «Incluir terminadas» (D30), «Reajuste anual» y «+ Agregar tarifa». Tabla `size="small"` agrupada por servicio (`rowGroupMode="subheader"`, por nombre del servicio): Tipo de mercancía (y, debajo, «Solo perecederos» o «Solo no perecederos» si aplica) · Modalidad · Tarifa (el resumen de `F/features/rates/utils/tariff-summary.ts` y, debajo, fórmula · papelería · IVA) · Vigencia (texto y la etiqueta «Vigente» o «Programada») · Acciones (✎ «Editar», 🗑 «Retirar», con `AppRowActions`). Se carga al expandir, con `useAgreementTariffs` y `all: true`. Vacío: «Sin tarifas propias: se cobra con las tarifas generales.» *La segunda línea de «Tarifa» suma el modelo del que salió la tarifa (plan de modelos, D43).* | D2, D9; `P07/` D44; PI-04, PI-13 |
| D15 | **Agregar y editar tarifa usan `TariffDialog` como está** (`F/features/rates/components/TariffDialog.vue`), con el cliente en la segunda línea del encabezado. «Retirar» conserva su confirmación y sus mensajes (`F/pages/rates/agreements/[customerId].vue`, `retire`) | D2; `P07/` D23, D45, D58 |
| D16 | **Drawer de configuración** (`AppDetailDrawer`): icono `pi pi-cog`, título el cliente, subtítulo «{documento} · {ciclo} · pago a {n} días». Acciones (⋮): «Editar ciclo y pago» y «Descargar plantilla». Secciones: **«Ciclo y pago»** (ciclo, días de pago, límite de crédito, preferencia y «Facturar a» general); **«Importadores y exportadores»** (D8, D19), con la línea «Terceros con los que trabaja: con ellos el depósito sugiere este cliente.»; **«Retenciones»** (D7), con la línea «Se definen una vez y se aplican a quien pague la factura.» El drawer no lleva pie ni botón «Guardar» | D3, D7, D8; PI-12, PI-20; §3 «Drawer de detalle» |
| D17 | **Plantillas.** En la barra de la lista (slot `toolbarEnd`): «Importar plantilla» (lleva a `/rates/agreements/import`, que no cambia de patrón, PI-25) y «Descargar plantilla» (todos los clientes, C-F07-37 sin `customerId`), junto a «Limpiar filtros» y «Exportar». La plantilla de un solo cliente, en el menú del drawer | D5; C-F07-37 a C-F07-39 |
| D18 | **«Editar ciclo y pago» es un modal** (`BillingConfigurationDialog`, nuevo, con `AppCrudDialog`): ciclo y «Días del ciclo» (`BillingCycleField`, D56 de `P07/`), días de pago, límite de crédito, preferencia y «Facturar a (general)» con alta rápida de tercero. Guarda con C-F07-03 y conserva las excepciones. El mismo formulario es el paso 2 del alta (D20) | D3, D4; PI-17, PI-22 |
| D19 | **Tabla unida de importadores.** Filas: la unión de `customer_importers` (C-F07A-10) y los importadores de las excepciones de «Facturar a». Columnas: Importador o exportador (nombre y NIT) · Facturar a («El general», atenuado, o el tercero) · Origen · Acciones (✎ «Cambiar a quién se factura», 🗑 «Quitar»). «+ Agregar» abre un modal con el importador y, opcional, su «Facturar a». Cambiar el «Facturar a» de una fila guarda la excepción con C-F07-03. **«Quitar» borra la relación y también su excepción** (precisa `P07A/` D25, que la dejaba), con la confirmación «¿Quitar a {nombre}? También se quita su "Facturar a" propio.» Todo guarda al momento | D8; `P07/` D15; `P07A/` D25, D36 |
| D20 | **Alta por pasos** (`AddCustomerDialog`, nuevo). Paso 1: selector de cliente (`AppSearchSelect`, terceros con rol Cliente) con «+ Nuevo tercero». Si el cliente ya sale en C-F07R-01: «Este cliente ya está en la tabla.» y el botón «Ver en la tabla», que pone su documento en el filtro de «Cliente», expande su fila y cierra. Si no: «Continuar» al paso 2 (D18). «Crear cliente» guarda con C-F07-03, filtra la tabla por su documento y expande su fila | D4; PI-22, PI-23 |
| D21 | **Reajuste anual** (`TariffAdjustmentDialog`, nuevo). Campos: porcentaje (mayor que 0 y hasta 100, 2 decimales), «Rige desde» (por omisión el 1 de enero siguiente; desde mañana) y redondeo («Sin redondeo», «$ 100», «$ 1.000»). La vista previa la calcula el backend (C-F07R-02) y se muestra agrupada por servicio: casilla, tarifa (tipo de mercancía y modalidad), valor actual y un campo por cada valor en pesos de la fórmula, editable. «Programar {n} tarifas» llama a C-F07R-03 | D10 |
| D22 | **Regla del reajuste** (clase pura `TariffAdjustment`, `B/Wms.Application/Agreements/Common/`). Entran las tarifas vigentes del cliente en la fecha «Rige desde» − 1. Solo se reajustan los parámetros en pesos: `rate`, `minimum`, `minimumPerCargoUnit`, `ratePerKg`, `ratePerVehicle`, `belowRate`, `rateUpTo`, `rateFrom` y las cinco `rate…` por tipo de vehículo (`B/Wms.Infrastructure/Persistence/SeedDataExtensions.cs:404-565`). No se tocan porcentajes, umbrales ni límites. Valor nuevo = actual × (1 + %/100); con redondeo y valor actual ≥ 1.000, al múltiplo más cercano (`AwayFromZero`); si no, a 2 decimales. Un ámbito que ya tiene una tarifa desde esa fecha o después sale sin marcar y deshabilitado, con el aviso «Ya tiene una tarifa desde el {fecha}.» | D10; `P07/` D22, D23 |
| D23 | **Aplicar el reajuste** crea, en una transacción, una tarifa por fila marcada con `Agreement.AddTariff` (`B/Wms.Domain/Entities/Agreement/Agreement.cs:40-54`): mismo ámbito, fórmula, papelería e «IVA incluido», los parámetros que llegan y «vigente desde» la fecha. La anterior del ámbito se cierra sola (D23 de `P07/`). Los parámetros se validan como en C-F07-16. Si una fila falla, no se crea ninguna | D10; `P07/` D23 |
| D24 | **Retenciones por cliente en el backend.** La tabla `stakeholder_withholdings` no cambia: guarda las del cliente. `BillToRefDto` pierde `Withholdings` (`B/Wms.Application/Billing/Common/DTOs/BillingConfigurationDto.cs:39`) y `BillingConfigurationReader` deja de leer las de los «Facturar a» (`B/Wms.Application/Billing/Common/Services/BillingConfigurationReader.cs:58-60`, `:90`, `:107`, `:117`, `:161`). `PUT billing/withholdings/{stakeholderId}` exige el rol Cliente. Las filas que hoy tenga un «Facturar a» que no es cliente quedan sin uso (las bases locales se recrean, `DEC-006`) | D7 |
| D25 | **Plantilla de acuerdos.** En la hoja «Retenciones», la primera columna pasa de «NIT del tercero que paga» a «NIT del cliente» (`B/Wms.Application/Agreements/Import/AgreementTemplateLayout.cs:77-82`), y el tercero debe ser un cliente de la hoja «Clientes» o un cliente existente; si no: «La retención es del cliente: {NIT} no es un cliente.» La descarga solo trae retenciones de clientes (`AgreementImportService.cs:98-103`) | D7; `P07/` D41 |
| D26 | **Montacargas en el drawer del servicio.** En `F/pages/rates/services/index.vue`, el servicio de tipo montacargas suma la sección «Tarifas por tipo de vehículo» (tabla `flush`: Tipo de vehículo, Tarifa, Actualizada, ✎), con `useForkliftRates` y `ForkliftRateDialog`. «Precio base vigente» dice «Por tipo de vehículo» en lugar del enlace (`:368`). Se borran `F/pages/admin/forklift-rates/index.vue` y su ítem del menú. Los endpoints `forklift-rates` no cambian | D6; `P07/` D48, D60 |
| D27 | **Enlaces profundos.** `/rates/agreements?customer={id}` filtra la tabla en ese cliente y expande su fila; `&panel=config` abre además el drawer (como `/rates/services?id=`). Los usan «Ver acuerdo» de Terceros (`F/pages/admin/stakeholders/index.vue:215`), el fin de la importación (`F/pages/rates/agreements/import.vue:132`) y el acceso del tablero de Facturación (`F/pages/billing/index.vue:94`) | D1 |
| D28 | **Fases:** una de backend, dos de maquetación con revisión del usuario, y una de integración (§7). FE-1 y BE-1 van en paralelo | `PM/` §5 |

### 1.4 Qué se conserva, qué se mueve y qué se retira

| Hoy | Queda |
| --- | --- |
| Lista `/billing/configurations` | Se retira; sus columnas pasan a la lista única (D13) |
| Página `/billing/configurations/[customerId]` | Se retira; pasa al drawer (D16), al modal de edición (D18) y a la tabla unida (D19) |
| Lista `/rates/agreements` (clientes con acuerdo) | Se reescribe como la lista única (D11, D12) |
| Página `/rates/agreements/[customerId]` (pestañas, filtros por columna de las tarifas) | Se retira; las tarifas pasan a la fila expandida (D14). Las pestañas de estado desaparecen (pedido del usuario); las terminadas se ven con la casilla de D30 |
| Página `/rates/agreements/import` | Se conserva; cambian su miga de pan y su destino al terminar (D17, D27) |
| «+ Nueva configuración» y «+ Nuevo acuerdo» (`CustomerPickDialog`) | Los reemplaza «Agregar cliente» por pasos (D20) |
| Retenciones del «Facturar a» general y de cada excepción (`WithholdingsDialog`) | Se retiran (D7) |
| «Retenciones que practica» (`WithholdingsTable`) | Se conserva, en el drawer, como «Retenciones» |
| Página `/admin/forklift-rates` | Se retira; pasa al drawer del servicio (D26) |
| `GET billing/configurations` (C-F07-01) y `GET rates/agreements` (C-F07-14) | Se retiran en la integración; los reemplaza C-F07R-01 |

### 1.5 Permisos

Todo sigue en `BillingAccess` (Admin y Facturación), como el resto de «Tarifas y acuerdos» (`B/Wms.Api/Controllers/v1/RatesAgreementsController.cs:23`). Ningún rol pierde una función (`DEC-005`): las páginas retiradas ya eran de los mismos dos roles.

### 1.6 Preguntas de la aprobación y sus respuestas (2026-11-29)

El usuario aprobó el plan con las seis recomendaciones («Apruebo con todas»). Cada una queda como decisión:

| # | Pregunta | Respuesta | Decisión |
| --- | --- | --- | --- |
| P1 | Con D7, las retenciones que tenga cargadas un «Facturar a» que no es cliente dejan de usarse, y la hoja «Retenciones» de la plantilla pasa a ser por cliente. ¿Se rehace esa hoja en el borrador de la carga inicial? | Sí | D29 |
| P2 | Sin pestañas, ¿las tarifas terminadas se ven con la casilla «Incluir terminadas» en la fila expandida? | Sí | D30 |
| P3 | ¿El reajuste cambia solo los valores en pesos, sin tocar porcentajes ni umbrales, con el redondeo de D22? | Sí | D31 |
| P4 | ¿Este rediseño va antes de F08, con el cambio a su plan? | Sí, antes de F08 | D32 |
| P5 | Al quitar un importador de la tabla unida, ¿se quita también su «Facturar a» propio? | Sí | D33 |
| P6 | ¿«Ver historial de cambios» queda fuera de este plan? | Sí, fuera | D34 |

| # | Decisión | Fuente |
| --- | --- | --- |
| D29 | **Retenciones solo de clientes.** Confirma D24 y D25. La hoja «Retenciones» del borrador de la carga inicial (`db_legacy/trabajo/acuerdos/t1-bis/`, fuera de git) se rehace por cliente después de la integración (§7.6) | Usuario, P1 |
| D30 | **Casilla «Incluir terminadas»** en la franja del bloque de tarifas de la fila expandida, antes de los botones (como «Incluir anuladas», PI-02). Desmarcada por omisión: la tabla trae `Current,Scheduled`. Marcada, suma las terminadas, con la etiqueta «Terminada» (`F/features/rates/utils/tariff-status.ts`) y sin acciones. Precisa D14 | Usuario, P2 |
| D31 | **El reajuste cambia solo valores en pesos**, con el redondeo de D22. Confirma D22 | Usuario, P3 |
| D32 | **El rediseño se ejecuta antes de F08.** La integración aplica a `P08/` el cambio de §10: «Facturar» precarga las retenciones del cliente del depósito | Usuario, P4 |
| D33 | **«Quitar» un importador quita también su «Facturar a» propio.** Confirma D19 | Usuario, P5 |
| D34 | **Sin historial de cambios por cliente.** El menú del drawer lleva solo «Editar ciclo y pago» y «Descargar plantilla» (D16), aunque el lienzo dibuje una tercera opción | Usuario, P6 |

### 1.7 Precisiones durante la ejecución

| # | Decisión | Fuente |
| --- | --- | --- |
| D35 | **En FE-1, la fuente de C-F07R-01 es provisional y se arma con las fuentes ya integradas**, no con datos ficticios: une en el navegador la lista de configuraciones (C-F07-01) y la de clientes con acuerdo (C-F07-14) como manda D12, con `all: true`, y aplica ahí los filtros y el orden; los importadores de cada fila visible salen de C-F07A-10. No llama al API por fuera de esas fuentes. Motivo: las tarifas de la fila expandida son reales (D15) y `GET rates/agreements/{id}/tariffs` devuelve 404 con un cliente que no existe (`B/Wms.Application/Agreements/Queries/GetAgreementTariffs/GetAgreementTariffsHandler.cs:32`), así que una lista ficticia no se podría probar en el navegador. Los datos ficticios quedan solo en las pruebas. La integración la reemplaza por el `.http.ts` de C-F07R-01. Precisa §7.2 | Duda de FE-1 del 2026-11-29, resuelta por el orquestador |
| D36 | **«Agregar cliente» va a la izquierda de la barra** (`createLabel` de `AppDataTable`), como en el lienzo (PI-31) y en los demás listados; «Importar plantilla», «Descargar plantilla», «Limpiar filtros» y «Exportar», a la derecha (`toolbarEnd`). Es una excepción a PI-02, que pone la acción primaria a la derecha. Precisa D17 | Duda de FE-1 del 2026-11-29; lienzo del usuario |
| D37 | **Los botones de acción de una fila van separados.** En las tablas de tarifas del cliente y de importadores y exportadores, los botones de `AppRowActions` salen pegados: el componente pinta los botones sueltos y, fuera de `AppDataTable` (que los envuelve en `flex gap-2`, `F/app/components/app/AppDataTable.vue:476`), nada los separa. Se corrige en `AppRowActions`, que envuelve sus botones en un contenedor `inline-flex flex-nowrap items-center gap-2`, para que todas las tablas queden iguales. Se revisan sus demás usos (las tablas de `AppDataTable`, las de `rates/services`, montacargas, retenciones y las de otros módulos) para que ninguno cambie de alineación | Revisión del usuario del 2026-11-29 (ajuste 1) |
| D38 | **«Guía de fórmulas», de solo lectura, fuera del modal de tarifa.** El usuario no logra relacionar el nombre de una fórmula con lo que cobra. Se suma un drawer `FormulaGuideDrawer` (`AppDetailDrawer`) con una entrada por fórmula activa: nombre, a qué servicio aplica (`serviceScope`), cómo cobra en palabras, el cálculo como expresión (p. ej. «Valor CPI × % ; si da menos, el mínimo»), cómo se escribe en la hoja de convenios (la forma genérica, p. ej. «0,3 % del valor CPI, mínimo $…»), sus parámetros (rótulos de `parameterSchema`) y un ejemplo con números ficticios. Se abre desde un botón «Guía de fórmulas» en la barra de «Clientes y acuerdos» (a la derecha, antes de las plantillas) y en la sección de reglas base de «Tarifas de servicios», y desde un ícono ⓘ junto al nombre de la fórmula en las filas de tarifa, que abre la guía en esa fórmula. **No va en `TariffDialog`.** El texto vive en el frontend, por código de fórmula (`F/app/features/rates/utils/formula-guide.ts`), porque `FormulaType.Description` está vacío en la siembra y llenarlo pide una migración; una prueba exige una entrada por cada código de la siembra y, con un código sin entrada, la guía muestra el nombre y la descripción del API. Las equivalencias salen del análisis funcional (`fase_2-analisis-funcional-2026-11-19.md`, «Acuerdos y fórmulas») y del cálculo del backend; ningún nombre, NIT ni valor real del Excel de convenios pasa al código, a las pruebas ni a los documentos | Revisión del usuario del 2026-11-29 (ajuste 2); ubicación decidida por el orquestador |
| D39 | **La guía muestra un texto literal de la hoja de convenios.** En cada fórmula, «Cómo aparece en la hoja de convenios» trae un texto de tarifa tal como está escrito en el Excel (con sus cifras y su redacción), elegido de la columna `texto` de `db_legacy/trabajo/acuerdos/traduccion-textos.csv` entre los que se tradujeron a esa fórmula, y debajo la forma genérica de D38. Se copia solo ese texto: nunca el nombre, el NIT ni otro dato del cliente de esa fila; si el texto nombra un cliente, se toma otro. Si ninguna fila de la hoja usa la fórmula (p. ej. montacargas o fijo), dice «No hay un ejemplo en la hoja de convenios» y deja la forma genérica. Es una excepción, pedida por el usuario, a la regla de no copiar nada del Excel de convenios al código | Revisión del usuario del 2026-11-29 (segunda vuelta, ajuste 1) |
| D40 | **Cada parámetro se explica.** En la guía, la lista de parámetros pasa a una tabla «Parámetro · Qué es»: qué significa cada uno, en qué unidad va y qué pasa si se deja vacío. El texto vive en `utils/formula-guide.ts`, por fórmula y clave de parámetro; la prueba exige una explicación por cada parámetro de la siembra. Los mismos textos sirven de ayuda (hint) bajo cada campo en la página de D42 | Revisión del usuario del 2026-11-29 (segunda vuelta, ajuste 2) |
| D41 | **La guía es un acordeón, con todo cerrado.** Cada fórmula es un panel de acordeón (`Accordion` de PrimeVue, varios abiertos a la vez) que empieza cerrado; el encabezado muestra el nombre y el servicio al que aplica. Abierta desde la ⓘ de una fila, la guía abre solo el panel de esa fórmula y lo lleva a la vista | Revisión del usuario del 2026-11-29 (segunda vuelta, ajuste 3) |
| D42 | **Agregar y editar una tarifa del cliente, en una página aparte.** Reemplaza el modal de D15 en «Clientes y acuerdos». Mockup del usuario (PI-31): lienzo `https://claude.ai/artifact/XKwXonNKStog3V57UC8F6Q` («Final — página aparte», artboards «Por tramos» y «Porcentaje del valor»); se toma su estructura y se dibuja con los estilos y componentes de la app (PI, `AppFormField`, PrimeVue), no con los colores propios del lienzo. Estructura: miga «Clientes y acuerdos / {cliente} / Nueva tarifa» (o «Editar tarifa»), título y subtítulo con el cliente; a la izquierda tres secciones numeradas y plegables, con resumen al plegarse: **1. A qué se aplica** (servicio, vigente desde, tipo de mercancía, perecedero, modalidad), **2. Cómo se cobra** (fórmula y sus parámetros) y **3. Ajustes** (papelería, IVA incluido); a la derecha el simulador en vivo, fijo al desplazarse, con los datos que pide la fórmula y el resultado. Pie con «Cancelar» y «Guardar». **Las 12 fórmulas siguen el patrón de los dos ejemplos:** campos con sufijo o prefijo de unidad ($, %, kg, t, unid.), botones segmentados para opciones cortas (p. ej. «Se cobra por»: Peso / Vehículos), tarjetas de opción con ejemplo para las reglas que cambian el cálculo (p. ej. «Al pasar el límite»), interruptores con su explicación, opcionales agrupados bajo «Reglas del mínimo» u otro subtítulo, campos que dependen de otro se ocultan en vez de verse deshabilitados, y una ayuda bajo cada campo (D40). Junto a «Fórmula», el botón «Guía de fórmulas» abre la guía en la fórmula elegida. El simulador usa el mismo `POST` de vista previa de hoy: muestra subtotal, IVA, total, si se aplicó el mínimo y la `explanation` del API; no calcula en el navegador. Rutas: `pages/rates/agreements/tariffs/new.vue?customer={id}` y `pages/rates/agreements/tariffs/[tariffId].vue?customer={id}` (no se anidan bajo `[customerId]` porque esa página sigue en pie hasta la integración y la anidación la volvería un padre); al guardar o cancelar vuelve a `/rates/agreements?customer={id}` con la fila expandida. Las tarifas base de «Tarifas de servicios» también van en página aparte (D43). Validaciones, errores y guardado, los de hoy | Revisión del usuario del 2026-11-29 (segunda vuelta, ajuste 4); rutas y simulador decididos por el orquestador |
| D43 | **Las tarifas base (reglas por fórmula de un servicio) también se agregan y editan en página aparte**, con el mismo formulario de D42 (un componente compartido, no una copia): `pages/rates/services/rules/new.vue?service={id}` y `pages/rates/services/rules/[ruleId].vue?service={id}`, miga «Tarifas de servicios / {servicio} / Nueva tarifa base» (o «Editar tarifa base»). La sección «A qué se aplica» trae solo los campos que tiene hoy una regla base (el servicio va fijo). Al guardar o cancelar vuelve a `/rates/services` con el drawer de ese servicio abierto (si la página no tiene ese enlace, se agrega `?service={id}`, como D27). Con esto `TariffDialog` deja de usarse y se borra junto con su prueba. Reemplaza lo que D42 dejaba fuera de alcance | Usuario, 2026-11-29 (segunda vuelta): «Las tarifas base también en página aparte» |
| D44 | **La página de tarifa (D42, D43) toma los estilos de «Nueva salida»** (`F/app/features/exits/components/ExitForm.vue`, `/foreign-trade/exits/new`), no los del lienzo de D42: (a) encabezado como `exit-form__header`, con título, subtítulo del cliente o servicio y **los botones a la derecha del encabezado** («Volver», «Guardar»); **sin pie**; (b) secciones como `ExitFormStep` (número, título y ayuda, **sin plegar ni resumen**: siempre abiertas); si se reutiliza, `ExitFormStep` sube a `F/app/components/app/` sin cambiar su aspecto en salidas; (c) el simulador como `exit-form__summary`, a la derecha y fijo; (d) las tarjetas de opción como `exit-kind` (RadioButton, título y descripción). En la sección 2 («Cómo se cobra»), las opciones cortas (p. ej. «Unidad de peso», «Se cobra por») van en `Select`, no en botones segmentados, y los campos se reparten en una rejilla de dos o tres columnas (`grid md:grid-cols-2 xl:grid-cols-3`) para que la sección sea más corta; las ayudas bajo los campos se quedan (D40). Precisa D42 | Revisión del usuario del 2026-11-30 (tercera vuelta): «Los estilos estan feos» |
| D45 | **El simulador de la página de tarifa es más ancho.** La columna pasa de `20rem` a `minmax(24rem, 34%)` desde `lg` (`TariffForm.vue`, `.tariff-page__layout`), sin que el formulario baje de dos columnas en `xl`. Dentro de la tarjeta, los campos van a una columna mientras la tarjeta mida menos de unos `26rem` y a dos desde ahí; la fila de cada camión deja el precio a todo el ancho (con su placeholder entero) y el interruptor «Sobre el vehículo» y el botón de quitar debajo o al lado si caben; «Agregar camión» no parte su texto. Precisa D44 | Revisión del usuario del 2026-11-30 (cuarta vuelta): «Aumenta el tamaño del card del simulador queda pequeño los inputs» |
| D46 | **La tarifa vuelve a un modal, en «Clientes y acuerdos» y en «Tarifas de servicios».** Reemplaza las páginas aparte de D42 y D43 (se borran `pages/rates/agreements/tariffs/` y `pages/rates/services/rules/`, y sus enlaces de vuelta); D44 y D45 quedan solo en lo que sirve dentro del modal. Referencia del usuario: `assets/d46-modal-tarifa-referencia.png` (junto a este plan). Toma lo mejor de los dos: del modal inicial, lo minimalista y rápido de leer; del rediseño, el orden y la ayuda. **Forma:** `AppCrudDialog` ancho (`min(75rem, 95vw)`), título «Agregar tarifa» / «Editar tarifa» (o «… tarifa base») con el cliente o el servicio de subtítulo; cuerpo en dos columnas: a la izquierda las secciones «A qué se aplica» y «Cómo se cobra» (encabezado con número o ✓, título; **sin «Contraer»**, como pidió el usuario en D44), con «Papelería» e «IVA incluido» al final de «Cómo se cobra»; a la derecha el simulador (D45), fijo mientras se desplaza el cuerpo; pie del modal con «* Campos obligatorios · Fórmula: {nombre}» a la izquierda y «Cancelar» / «Guardar tarifa» a la derecha. **Parámetros alineados** (el defecto del modal inicial): rejilla de dos columnas donde cada campo ocupa su celda con el rótulo en una línea, el control a la misma altura y la ayuda debajo; un campo que no cabe en media fila (p. ej. un interruptor con su explicación) ocupa la fila entera; opciones cortas en `Select` (D44), montos con prefijo `$` y sufijo de unidad («por t»). Junto a «Fórmula», el botón «Guía de fórmulas» (D38), que abre el drawer encima del modal. El simulador sigue mostrando lo que devuelve la vista previa del API (D42): si el mínimo se aplicó, lo dice, y la `explanation` va en el desglose; las tarjetas «Se cobra el mayor» de la referencia solo se pintan con datos que el API devuelva, sin calcular en el navegador. El formulario sigue siendo un solo componente para las dos pantallas (D43); `AppFormStep` se queda en `components/app` para salidas | Revisión del usuario del 2026-11-30 (quinta vuelta): «No me convensio el tener que navegar a otra pagina, devolver el formulario a un modal para Tarifas de cliente y en Tarifas de Servicios. Tomar lo mejor del formulario incial (me gusto que esta minimalista y mas rapido de entender pero los inpus del parametros se descuadraban) y del rediseño» |
| D47 | **Interruptores bien dibujados y menos texto de ayuda en el modal de tarifa.** (a) Los `ToggleSwitch` del modal (p. ej. «Prorratear por saldo», «Papelería», «IVA incluido», «El mínimo incluye IVA») se ven deformes y su texto se corta por la derecha (`assets/d47-interruptor.png`): el interruptor conserva su tamaño de PrimeVue (`flex-none`), queda alineado con la primera línea del rótulo y el texto se ajusta al ancho sin cortarse. (b) **Se quita la ayuda bajo los campos** (deja sin efecto esa parte de D40 y D46): bajo un campo solo queda el error de validación. La explicación de cada parámetro pasa a un ícono ⓘ junto al rótulo, con tooltip de una frase corta (de `utils/formula-guide.ts`); la explicación completa sigue en la «Guía de fórmulas». La línea que describe la fórmula bajo «Fórmula» se queda, en una sola línea. Los interruptores muestran solo su rótulo, con el ⓘ si hace falta explicarlos | Revisión del usuario del 2026-11-30 (sexta vuelta): «1. El switch no se ve bien 2. Quitar tanto texto de ayuda debajo de los inputs, se satura mucho la vista» |

---

## 2. Contrato (parte 0)

### 2.1 Índice

| ID | Endpoint | Estado | Fase |
| --- | --- | --- | --- |
| C-F07R-01 | `GET rates/customers` | Nuevo | BE-1 |
| C-F07R-02 | `POST rates/agreements/{customerId}/adjustment/preview` | Nuevo | BE-1 |
| C-F07R-03 | `POST rates/agreements/{customerId}/adjustment` | Nuevo | BE-1 |
| C-F07R-04 | `GET`/`PUT billing/configurations/{stakeholderId}` | Modificado sobre C-F07-02 y C-F07-03 | BE-1 |
| C-F07R-05 | `PUT billing/withholdings/{stakeholderId}` | Modificado sobre C-F07-56 | BE-1 |
| C-F07R-06 | Plantilla de acuerdos (`template`, `import/preview`, `import`) | Modificado sobre C-F07A-16 a C-F07A-18 | BE-1 |
| C-F07-01 | `GET billing/configurations` | Se retira | I |
| C-F07-14 | `GET rates/agreements` | Se retira | I |

Sin cambios: tarifas del acuerdo (C-F07-15 a C-F07-18), importadores del cliente (C-F07A-10 a C-F07A-12), ciclos, tipos de retención, `forklift-rates` y `billing/formula-preview`.

### 2.2 Fichas

##### C-F07R-01 · `GET rates/customers` (nuevo)

Lista paginada (envoltura y parámetros de C-F01-00). Un registro por cliente de D12.

- **Campos:** `customerId`, `customerName`, `customerIdNumber`, `hasConfiguration`, `billingCycle`, `cycleDays`, `billingCycleLabel`, `paymentTermDays`, `creditLimit`, `invoicingPreference`, `billTo` (`{ id, name, idNumber }` o nulo = el mismo cliente), `billToExceptionsCount`, `importersCount`, `importerNames` (los dos primeros, por nombre), `currentTariffsCount`, `scheduledTariffsCount`, `updatedAt`. Sin configuración, los campos de configuración traen los valores por omisión del sistema y `hasConfiguration` es `false`.
- **Filtros:** `customer` (nombre o NIT, como D62 de `P07/`), `importer` (nombre o NIT de un importador o exportador del cliente), `billingCycle` (lista separada por comas), `invoicingPreference`, `billToName`, `customerId` (exacto; lo usan D20 y D27).
- **Orden:** `customerName` (por omisión, ascendente), `customerIdNumber`, `paymentTermDays`, `creditLimit`, `billingCycle`.
- **Errores:** 400 con un `sortField` fuera de la lista (como C-F01-00).

##### C-F07R-02 · `POST rates/agreements/{customerId}/adjustment/preview` (nuevo)

- **Entrada:** `{ percent, validFrom, roundingStep }`, con `roundingStep` en `0`, `100` o `1000`.
- **Salida:** `data: { validFrom, items: [...] }`. Cada ítem: `tariffId`, `service`, `merchandiseType`, `appliesToPerishable`, `operationModality`, `formula`, `currentParameters`, `proposedParameters` (todos los parámetros, con los de D22 reajustados), `adjustableKeys` (las claves en pesos de esa fórmula, en el orden de su esquema) y `blockedBy` (nulo, o la fecha de la tarifa del ámbito que empieza en `validFrom` o después).
- **Errores:** 400 «El porcentaje debe ser mayor que 0 y hasta 100.», «La fecha debe ser posterior a hoy.», «El redondeo no es válido.»; 404 si el cliente no existe. Un cliente sin tarifas vigentes devuelve `items: []`.

##### C-F07R-03 · `POST rates/agreements/{customerId}/adjustment` (nuevo)

- **Entrada:** `{ validFrom, items: [{ tariffId, parameters }] }`, con al menos un ítem.
- **Efecto:** D23. **Salida:** `data: { created, tariffs }`, con las tarifas nuevas en la forma de C-F07-15.
- **Errores:** 400 «Marque al menos una tarifa.» y los de validación de parámetros de C-F07-16, con el tipo de mercancía de la fila; 404 si una tarifa no es del cliente; 409 con `Agreement.DuplicateStartMessage` si el ámbito ya tiene una tarifa desde esa fecha, y 409 «La tarifa de {servicio} ya terminó: no se reajusta.» si la tarifa no está vigente en `validFrom` − 1.

##### C-F07R-04 · Configuración del cliente (modificado)

`billTo` y `billToExceptions[].billTo` pierden `withholdings`: quedan `{ id, name, idNumber }`. `withholdings` (las del cliente) no cambia. La entrada de `PUT` no cambia.

##### C-F07R-05 · `PUT billing/withholdings/{stakeholderId}` (modificado)

Suma el 409 «Las retenciones se definen en el cliente: {nombre} no tiene el rol Cliente.» `GET` no cambia.

##### C-F07R-06 · Plantilla de acuerdos (modificado)

Hoja «Retenciones»: encabezado «NIT del cliente» y la regla de D25. El resto de las hojas no cambia.

### 2.3 Esquemas Zod

- `F/features/rates/contracts/customer-agreement.ts` (nuevo): `customerAgreementListItemSchema`, `customerAgreementListQuerySchema`, `tariffAdjustmentPreviewInputSchema`, `tariffAdjustmentPreviewSchema`, `tariffAdjustmentInputSchema`, `tariffAdjustmentResultSchema`.
- `F/features/rates/contracts/billing-configuration.ts`: `billToRefSchema` vuelve a ser `stakeholderRefSchema` (`:35`); se retiran `billingConfigurationSchema` de la lista y `billingConfigurationListQuerySchema` en la integración.
- `F/features/rates/contracts/agreement.ts`: se retiran `agreementListItemSchema` y `agreementListQuerySchema` en la integración.

### 2.4 Pantallas y sus endpoints

| Pantalla | Endpoints |
| --- | --- |
| Lista «Clientes y acuerdos» | C-F07R-01; C-F07-37 (descargar plantilla) |
| Fila expandida | C-F07-15 a C-F07-18; C-F07-32 (simulador) |
| Reajuste anual | C-F07R-02, C-F07R-03 |
| Drawer de configuración | C-F07R-04 (`GET`), C-F07A-10 a C-F07A-12, C-F07-54, C-F07-55, C-F07R-05 |
| «Editar ciclo y pago» y alta por pasos | C-F07R-04 (`PUT`), C-F07-04 (ciclos), C-F07R-01 con `customerId` |
| Drawer de Montacargas | C-F07-50 a C-F07-52 |

---

## 3. Archivos que se tocan

### 3.1 Backend

- **Nuevos:** `Wms.Api/Controllers/v1/RatesCustomersController.cs`; `Wms.Application/Agreements/Queries/GetRatesCustomers/` (consulta, handler, DTO); `Wms.Application/Agreements/Common/TariffAdjustment.cs` (regla pura); `Wms.Application/Agreements/Commands/PreviewTariffAdjustment/` y `ApplyTariffAdjustment/` (comando, handler, validador).
- **Modificados:** `RatesAgreementsController.cs` (dos acciones nuevas); `BillingConfigurationDto.cs` y `BillingConfigurationReader.cs` (D24); `ReplaceStakeholderWithholdingsCommand.cs` (rol Cliente); `AgreementTemplateLayout.cs`, `AgreementImportRules.cs` y `AgreementImportService.cs` (D25).
- **Se borran en la integración:** `GetAgreements/` y `GetBillingConfigurations/`, con sus acciones (`RatesAgreementsController.cs:27`, `BillingController.cs:473`).

### 3.2 Frontend

- **Nuevos:** `F/features/rates/contracts/customer-agreement.ts`; `services/customer-agreement.source.ts` y `.http.ts`; `composables/customer-agreement.queries.ts`; componentes `CustomerTariffsBlock.vue`, `CustomerBillingDrawer.vue`, `CustomerImportersTable.vue`, `BillingConfigurationDialog.vue`, `AddCustomerDialog.vue`, `TariffAdjustmentDialog.vue`, `ForkliftRatesSection.vue`; `utils/customer-importers.ts` (unión de D19) y `utils/tariff-adjustment.ts`.
- **Modificados:** `F/pages/rates/agreements/index.vue` (reescrita); `F/pages/rates/agreements/import.vue` (`:26`, `:132`); `F/pages/rates/services/index.vue` (`:350-376`); `F/components/layout/menu-model.ts` (`:164-176`); `F/features/rates/utils/agreement-breadcrumb.ts` (`:17`); `F/pages/admin/stakeholders/index.vue` (`:215`); `F/pages/billing/index.vue` (`:94`); `F/features/rates/contracts/billing-configuration.ts`; `F/features/rates/composables/rates.queries.ts`.
- **Se borran:** `F/pages/rates/agreements/[customerId].vue`; `F/pages/billing/configurations/index.vue` y `[customerId].vue`; `F/pages/admin/forklift-rates/index.vue`; `CustomerPickDialog.vue`, `CustomerImportersSection.vue`, `BillToExceptionDialog.vue` y `WithholdingsDialog.vue`, si quedan sin uso tras la integración.
- **Pruebas y guardias:** `FT/unit/guards/list-pattern-routes.ts` (`:54-57`: salen `/admin/forklift-rates` y `/billing/configurations`); `FT/unit/guards/menu-routes.ts`; `FT/unit/layout/app-menu.spec.ts`; `FT/components/layout/AppMenu.spec.ts`; `FT/unit/guards/mock-sources.spec.ts` (la fuente nueva entra a `INTEGRATED_SOURCES` en la integración); `FT/unit/rates/billing-configuration-query.spec.ts`.

### 3.3 Docs

Este plan y su fila en `D/planes/README.md`; los cambios de §10; el seguimiento de la fase 2; `D/contexto/estado.md` al cerrar.

---

## 4. Esquema y migraciones

Ninguna. `stakeholder_withholdings`, `billing_bill_to_exceptions`, `customer_importers` y las tablas de acuerdos no cambian.

---

## 5. Pruebas

- **`Wms.Tests`:** `TariffAdjustmentTests` (cada fórmula de `SeedDataExtensions.cs:404-565`: qué claves se reajustan y cuáles no; redondeo a $ 100 y $ 1.000 con valores sobre y bajo 1.000; 2 decimales sin redondeo; ámbito bloqueado); `AgreementImportRulesTests` (retención de un NIT que no es cliente).
- **`Wms.IntegrationTests`:** `RatesCustomersTests` (unión de D12 con un cliente solo con configuración, uno solo con tarifas y uno con ambas; cada filtro; cada orden; `customerId`); `TariffAdjustmentEndpointTests` (vista previa; aplicar crea las programadas y cierra las vigentes; 409 por ámbito ocupado; nada se crea si una fila falla); `BillingConfigurationTests` (sin `withholdings` en `billTo`); retenciones (409 sin rol Cliente); `AgreementImportTests` (hoja «Retenciones» por cliente). Las pruebas de las dos listas retiradas pasan a `RatesCustomersTests`.
- **Frontend (`yarn test`):** `customer-importers.spec.ts` (unión, «El general», quitar con excepción); `tariff-adjustment.spec.ts` (carga de la vista previa a la entrada de C-F07R-03 con valores corregidos y filas sin marcar); componentes `AddCustomerDialog` (los tres caminos de D20), `TariffAdjustmentDialog` y `CustomerTariffsBlock` (agrupación por servicio y vacío); las guardias de §3.2.

---

## 6. Casos QA

### 6.1 API

| ID | Caso | Resultado esperado |
| --- | --- | --- |
| QA2-F07R-001 | Lista con un cliente solo con tarifas | Sale con `hasConfiguration: false` y los valores por omisión |
| QA2-F07R-002 | Filtro `importer` por NIT de un importador | Solo los clientes que trabajan con él |
| QA2-F07R-003 | Vista previa al 12 % con redondeo a $ 100 | Valores en pesos reajustados y redondeados; porcentajes y umbrales iguales |
| QA2-F07R-004 | Aplicar el reajuste a dos tarifas | Dos programadas desde la fecha; las vigentes terminan el día anterior |
| QA2-F07R-005 | Aplicar a un ámbito que ya tiene una programada desde esa fecha | 409 y ninguna tarifa creada |
| QA2-F07R-006 | `PUT` de retenciones a un tercero sin rol Cliente | 409 con el mensaje de C-F07R-05 |
| QA2-F07R-007 | Importar una retención con el NIT de un no cliente | La fila falla con el mensaje de D25 |

### 6.2 Navegador (integración)

| ID | Caso | Resultado esperado |
| --- | --- | --- |
| QA2-F07R-020 | Abrir «Clientes y acuerdos» | Una sola lista, sin pestañas, con filtros por columna |
| QA2-F07R-021 | Expandir un cliente con tarifas en dos servicios | Tarifas agrupadas por servicio, con «Vigente» y «Programada» |
| QA2-F07R-022 | Agregar, editar y retirar una tarifa desde la fila | El modal de hoy con su simulador; la fila se actualiza sin recargar |
| QA2-F07R-023 | Reajuste anual, corrigiendo un valor a mano | Se crean las programadas con el valor corregido |
| QA2-F07R-024 | Abrir el drawer y editar ciclo y pago | El drawer y la fila muestran los valores nuevos |
| QA2-F07R-025 | Cambiar el «Facturar a» de un importador y luego quitarlo | La excepción se guarda y, al quitar, desaparecen la fila y la excepción |
| QA2-F07R-026 | Agregar una retención en el drawer | Queda en el cliente; ningún «Facturar a» muestra retenciones |
| QA2-F07R-027 | «Agregar cliente» con uno que ya está | Aviso, «Ver en la tabla», tabla filtrada y fila expandida |
| QA2-F07R-028 | «Agregar cliente» con uno nuevo | Paso 2, se crea y la tabla queda filtrada en él |
| QA2-F07R-029 | Importar y descargar plantilla desde la barra | Funcionan como hoy; al terminar la importación vuelve a la lista |
| QA2-F07R-030 | Drawer del servicio MONTACARGAS | Muestra y edita las cinco tarifas; el menú no tiene «Tarifas de montacargas» |
| QA2-F07R-031 | «Ver acuerdo» desde Terceros | Abre la lista filtrada en ese cliente, con su fila expandida |
| QA2-F07R-032 | Rutas retiradas | `/billing/configurations`, `/rates/agreements/{id}` y `/admin/forklift-rates` ya no existen ni tienen enlaces |
| QA2-F07R-033 | Marcar «Incluir terminadas» en un cliente con una tarifa terminada | La tarifa aparece en su servicio, con «Terminada» y sin acciones; al desmarcar, desaparece |

---

## 7. Fases

| Fase | Qué hace | Depende de |
| --- | --- | --- |
| BE-1 | C-F07R-01 a C-F07R-06 | — |
| FE-1 | Lista y fila expandida, con datos simulados para C-F07R-01 | — |
| FE-2 | Drawer, alta por pasos, reajuste (simulado) y montacargas | FE-1 |
| Revisión del usuario | Visto bueno de la maquetación en local | FE-2 |
| I | Fuentes reales, retiro de páginas y endpoints, menú, guardias y docs | BE-1 y la revisión |
| Carga inicial | Hoja «Retenciones» del borrador, por cliente (D29) | I |

### 7.1 BE-1 — Lista, reajuste y retenciones por cliente

D12, D22 a D25. Archivos de §3.1 (sin los borrados). Pruebas de §5 del backend. **Salida:** compuertas de `D/procesos/flujo-de-trabajo-agentes.md` §5, QA2-F07R-001 a 007 en PASA y `has-pending-model-changes` limpio.

### 7.2 FE-1 — Lista y fila expandida

D11 a D15, D17, D27. Reescribe la lista con `AppDataTable` `expandable`, `CustomerTariffsBlock` y `TariffDialog`. La fuente de C-F07R-01 es provisional y se arma con las fuentes ya integradas (D35); las tarifas usan las fuentes reales de hoy. «Agregar cliente» va a la izquierda (D36). Las páginas viejas siguen en pie hasta la integración. **Salida:** compuertas del frontend y la lista de `PI/` §3 de la pantalla.

### 7.3 FE-2 — Drawer, alta, reajuste y montacargas

D16, D18 a D21, D26. `CustomerBillingDrawer`, `CustomerImportersTable`, `BillingConfigurationDialog`, `AddCustomerDialog`, `TariffAdjustmentDialog` (C-F07R-02 y C-F07R-03 simulados) y `ForkliftRatesSection`. **Salida:** compuertas del frontend y la lista de `PI/` §3 de cada pantalla.

### 7.4 Revisión del usuario

El usuario revisa en local las pantallas de FE-1 y FE-2 contra el lienzo. Sus ajustes se registran como Dn nuevas antes de integrar.

### 7.5 I — Integración

Fuentes `http` de C-F07R-01 a C-F07R-03 y su paso a `INTEGRATED_SOURCES`; D24 en los contratos del frontend; borrado de páginas, componentes, endpoints y pruebas de §3; menú, enlaces y guardias; QA2-F07R-020 a 032 en el navegador; los cambios de §10; fusión de la rama en `fase-2` en los dos repos. **Salida:** compuertas de los dos repos y los casos de §6.2 en PASA.

### 7.6 Carga inicial — hoja «Retenciones» por cliente

D29. Con `fase-2` ya integrada, se rehace la hoja «Retenciones» del borrador de `db_legacy/trabajo/acuerdos/t1-bis/` con el NIT del cliente (el responsable) y se valida con la vista previa de la importación, como en `P07A/` §14. Los archivos quedan fuera de git; aquí solo se anotan las cifras.

---

## 8. Riesgos

| # | Riesgo | Mitigación |
| --- | --- | --- |
| R1 | La tabla agrupada dentro de la fila expandida se sale del marco de Levantes | Se usa `DepositTableBlock` y `rowGroupMode="subheader"` de PrimeVue; si no encaja, FE-1 se detiene y pregunta |
| R2 | Guardar una excepción con `PUT` de toda la configuración pisa un cambio hecho a la vez en otro lugar | El drawer relee la configuración antes de cada `PUT` y después invalida su consulta |
| R3 | Un cliente sin configuración no puede guardar una excepción | El primer `PUT` crea la configuración con los valores por omisión (D12, D19) |
| R4 | F08 se ejecuta antes y lee las retenciones del destinatario | P4: este plan va antes y cambia `P08/` (§10) |
| R5 | Se pierde una función al borrar páginas | §1.4 y QA2-F07R-032; la integración no borra una página sin su caso equivalente en PASA |
| R6 | El reajuste deja valores poco útiles en tarifas por kilo | Los valores bajo 1.000 no se redondean al paso y todo valor nuevo es editable (D21, D22) |

---

## 9. Fuera de alcance

- Historial de cambios por cliente (P6).
- Reajuste para todos los clientes a la vez y reajuste de las tarifas generales de «Tarifas de servicios».
- Los campos «Vendedor», «Observación» y «Envío de la factura» de la hoja de convenios: no existen en el sistema y el usuario no los pidió en este rediseño.
- El modal «Facturar» y el uso de las retenciones al facturar: son de F08.
- Redirecciones de las rutas retiradas: `fase-2` no está en `develop` ni en staging, así que nadie las tiene guardadas.

---

## 10. Cambios a otros documentos del hub (se aplican en la integración, con la aprobación de este plan)

| Documento | Cambio |
| --- | --- |
| `D/contexto/decisiones.md` | `DEC-085`: lista única «Clientes y acuerdos», retenciones por cliente (reemplaza D52 de `P07/`) y montacargas en el drawer del servicio |
| `P07/` | Nota en D43, D44, D52 y D60: reemplazadas por D7, D13 a D16 y D26 de este plan |
| `P07A/` | Nota en D25 y D36: precisadas por D19 |
| `P08/` | D14 y C-F08-07: «Facturar» precarga las retenciones del cliente del depósito, no las del destinatario (P4) |
| `D/planes/sprint-11/seguimiento-implementacion-fase-2-2026-11-21.md` | Fila del rediseño, antes de F08 |
| `D/planes/README.md`, `D/contexto/estado.md` | Estado al cerrar cada parte |

---

## 11. Mensajes de commit sugeridos

- BE-1: `feat(f07): lista de clientes y acuerdos, reajuste anual y retenciones por cliente (DEC-080, rediseño de F07)`
- FE-1: `feat(f07): Clientes y acuerdos con fila expandible, maquetación (DEC-080, rediseño de F07)`
- FE-2: `feat(f07): drawer de configuración, alta por pasos, reajuste anual y montacargas en el servicio, maquetación (DEC-080, rediseño de F07)`
- I: `feat(f07): integración del rediseño de Clientes y acuerdos y retiro de las páginas anteriores (DEC-080, DEC-085)`
- docs: `docs(f07): plan cerrado del rediseño de Clientes y acuerdos (sprint 11)`

---

## 12. Estado

| Parte | Estado |
| --- | --- |
| Plan | Aprobado el 2026-11-29 («Apruebo con todas»), con D29 a D34 |
| BE-1 | Cerrada el 2026-11-29 (BE `ee690eb`, rama `f2/f07-rediseno-clientes-acuerdos`, desde `fase-2` `582bb7f`). C-F07R-01 a C-F07R-06, sin migración (`has-pending-model-changes` limpio). `dotnet build Wms.sln`: 0 errores. `Wms.Tests`: de 2976 a 3024 pruebas, en verde. `Wms.IntegrationTests`: de 1035 a 1050, en verde. QA2-F07R-001 a 007 en PASA (`RatesCustomersTests`, `TariffAdjustmentEndpointTests`, `WithholdingsTests`, `AgreementImportTests`). C-F07-01 y C-F07-14 siguen en pie para la integración. Precisiones: aplicar el reajuste responde 200 y también exige «Rige desde» posterior a hoy; cada fila toma los parámetros actuales y encima los que llegan; `adjustableKeys` trae solo las claves en pesos que la tarifa tiene; un ámbito con una tarifa desde la fecha o después da 409 al aplicar, como `blockedBy`; el error de parámetros sale como «{servicio}, {tipo de mercancía o «Todos los tipos»}: {mensaje}»; importadores y filtro `importer` usan la unión de D19; el orden por `billingCycle` es por el código del enum, como C-F07-01; la plantilla de un cliente trae solo sus retenciones (D25) |
| FE-1 | Cerrada el 2026-11-29 (FE `3398dc3`, rama `f2/f07-rediseno-clientes-acuerdos`). Lista «Clientes y acuerdos», `CustomerTariffsBlock` y `?customer=`, con la fuente provisional de D35. `yarn test`: de 997 a 1008 pruebas, en verde. `yarn lint`: 301 errores antes y después, cero en archivos nuevos. `yarn build`: código 0. Lista de `PI/` §3 pasada en el navegador con la base local. Desviaciones: el enlace `?customer=` pone el documento del cliente en el filtro «Cliente», como D20, porque `AppDataTable` solo conserva los filtros de sus columnas; la fuente provisional filtra «Facturar a» también por el nombre del cliente cuando se le factura a él mismo, y pagina en el navegador. «Agregar cliente», ⚙ y «Reajuste anual» quedan dibujados para FE-2 |
| FE-2 | Cerrada el 2026-11-29 (FE `42f0259`, rama `f2/f07-rediseno-clientes-acuerdos`). `CustomerBillingDrawer` (⚙ y `?customer=&panel=config`, menú con «Editar ciclo y pago» y «Descargar plantilla», sin pie), `BillingConfigurationDialog`, `CustomerImportersTable` con `utils/customer-importers.ts`, retenciones del cliente con `WithholdingsTable`, `AddCustomerDialog` (los tres caminos de D20), `TariffAdjustmentDialog` con `utils/tariff-adjustment.ts` y `ForkliftRatesSection` en el drawer de Montacargas. `yarn test`: de 1008 a 1032 pruebas, en verde. `yarn lint`: 301 errores antes y después, cero en archivos nuevos. `yarn build`: código 0. Lista de `PI/` §3 pasada en el navegador (Playwright sin ventana, base local; claro, oscuro y celular) sobre el drawer, «Editar ciclo y pago», el alta, el reajuste y el drawer de Montacargas; los datos que se cambiaron en la prueba se restauraron. Desviaciones: los campos de ciclo y pago van en un componente propio, `BillingConfigurationFields.vue`, que comparten el modal de D18 y el paso 2 del alta (para no abrir un modal sobre otro); `AppCrudDialog` suma el slot opcional `footerStart` para «Atrás» del lienzo; `WithholdingsTable` suma `framed` para ir sin su marco dentro de la sección del drawer; un importador que solo está en una excepción sale con el origen «Excepción»; la vista previa del reajuste se recalcula sola al cambiar los campos, como el lienzo, y la simulación de C-F07R-03 valida como el API (400, 404 y 409) y devuelve las tarifas sin guardarlas; la prueba de la unión se llama `customer-importers-union.spec.ts` porque `customer-importers.spec.ts` ya existe. Las páginas viejas, el menú y `billToRefSchema` siguen para la integración |
| Revisión del usuario | Cerrada el 2026-11-30 con el visto bueno del usuario («Visto bueno, integra»), tras los ajustes D37 a D47. Historial: 2026-11-29: dos ajustes, D37 (separación de los botones de acción) y D38 («Guía de fórmulas»), enviados a la sesión de FE-2. Hechos en FE `9ed9d0a` (rama `f2/f07-rediseno-clientes-acuerdos`): `AppRowActions` con contenedor `gap-2` (y `WithholdingsTable` a `gap-2`); `FormulaGuideDrawer` con el texto en `utils/formula-guide.ts` (12 entradas, prueba contra la siembra), «Guía de fórmulas» en la barra de «Clientes y acuerdos» y en «Tarifas por fórmula», y ⓘ junto a la fórmula. Además, `AppDetailDrawer` cierra con Escape solo el drawer de encima (la guía se abre sobre el del servicio). Pruebas 1032 → 1041, lint 301 → 301 (0 en lo tocado), build 0; revisado en el navegador (claro, oscuro y celular). Falta el visto bueno del usuario. 2026-11-29, segunda vuelta: cinco ajustes, D39 a D43, enviados a la sesión de FE-2. 2026-11-30, tercera vuelta: D44 (estilos de la página de tarifa); cuarta vuelta: D45 (ancho del simulador); quinta vuelta: D46 (la tarifa vuelve a un modal); sexta vuelta: D47 (interruptores y menos ayuda) Segunda vuelta (D39 a D42), FE `c40b6ed`: la guía en acordeón cerrado (abre solo la fórmula de la ⓘ), con un texto literal de la hoja por fórmula (sin ejemplo en «Porcentaje del valor (lote completo)», «Por umbral de peso» y montacargas; en «Por tramos» se quitó la instrucción de facturación que sigue al texto de la tarifa) y la tabla «Parámetro · Qué es»; «Nueva tarifa» y «Editar tarifa» del cliente en `rates/agreements/tariffs/new` y `/[tariffId]` con `?customer=` (`CustomerTariffForm`, `TariffParameterForm`, `utils/formula-form.ts`, simulador en vivo con `FormulaSimulator` `live`). La página lleva título visible y el cliente, como pide D42 (gana sobre la regla de páginas sin título). Pruebas de lo tocado: 18 archivos, 96 en verde; lint de lo tocado sin errores; sin suite completa, build, celular ni oscuro (pedido del usuario: para la integración). Revisado en el navegador (escritorio, claro): alta programada, edición y cancelar; la tarifa de prueba se retiró. D43, FE `5e6439a`: el formulario de D42 pasa a ser `TariffForm`, compartido por la tarifa del cliente y la tarifa base; páginas `rates/services/rules/new` y `/[ruleId]` con `?service=` (servicio fijo, sin vigencia), que vuelven al drawer del servicio con el `?id=` que la página ya tenía. Se borraron `TariffDialog`, `FormulaParameterFields` (solo lo usaba el modal) y la prueba del modal; para poder borrarlo, «Agregar» y «Editar» de la página vieja `agreements/[customerId]` abren la página nueva (la página sigue hasta la integración). Pruebas de rates, guardias y `AppDetailDrawer`: 28 archivos, 149 en verde; lint de lo tocado sin errores. Revisado en el navegador: alta y edición de una tarifa base, que se borró después. D44, FE `f6ad5d1`: la página de tarifa con los estilos de «Nueva salida»: botones en el encabezado y sin pie, pasos siempre abiertos con `AppFormStep` (era `ExitFormStep`; subió a `components/app` con `idPrefix` y salidas no cambia), simulador fijo como el resumen de salidas, opciones cortas en `Select` y rejilla de dos o tres columnas en «Cómo se cobra»; los dos tramos de «Por tramos» pasan a la rejilla. Pruebas de lo tocado, salidas y guardias: 18 archivos, 103 en verde; lint de lo tocado sin errores; revisado en el navegador (tarifa y «Nueva salida»). D45, FE `39eadb6`: columna del simulador a `minmax(24rem, 34%)` desde `lg`; la tarjeta se distribuye con container query (datos a una columna bajo 26rem y a dos desde ahí; el precio del camión a todo el ancho con el interruptor y quitar debajo, en una fila desde 30rem); «Agregar camión» sin partir. Specs del simulador y de `TariffForm`: 10 en verde; lint sin errores; revisado en el navegador a 1440 y 1100 px. D46, FE `c012502`: la tarifa vuelve a un modal (`TariffForm` en `AppCrudDialog` `large`, compartido por cliente y tarifa base); se borraron las páginas `agreements/tariffs` y `services/rules` y sus migas. Dos columnas con el simulador fijo, pie fijo con la fórmula, parámetros en dos columnas con el rótulo en una línea (rótulos cortos para los que no cabían) y la guía encima del modal. Escape con la guía abierta cerraba también el modal (entre los oyentes de la misma tecla corren las microtareas): el modal vuelve a aceptar Escape una vuelta del bucle después. Las tarjetas «Se cobra el mayor» de la referencia no se pintan: la vista previa del API no devuelve los dos valores por separado; el simulador dice si se aplicó el mínimo y da la explicación. Pruebas de rates, salidas, `AppCrudDialog` y guardias: 36 archivos, 199 en verde; lint de lo tocado sin errores; revisado en el navegador (alta programada que se retiró después, guía y Escape, modal de tarifa base). D47, FE `806a2e9`: los interruptores del modal conservan su tamaño (`flex-none`) y su rótulo se ajusta; sin ayuda bajo los campos: un ⓘ junto al rótulo (`AppInfoIcon`, slot `labelEnd` de `AppFormField`) con la primera frase de `formula-guide.ts`; la descripción de la fórmula en una línea. Specs de `TariffForm`, `TariffParameterForm`, `formula-guide` y guardias: 54 en verde; lint de lo tocado sin errores; revisado en el navegador. |
| I | Cerrada el 2026-11-30 (BE `34fe5b7` y FE `641ebc8` en la rama `f2/f07-rediseno-clientes-acuerdos`; fusionada en `fase-2`: BE `6ba4b52`, FE `c3c79e9`; docs en `main`, commit «docs(f07): integración del rediseño de Clientes y acuerdos»). **Frontend:** `customer-agreement.http.ts` con C-F07R-01 a C-F07R-03 (aplicar responde 200); `customer-agreement.source.ts` entra a `INTEGRATED_SOURCES` y `MAQUETACION_PAGES` queda vacía; la fuente provisional de D35 (`mocks/customer-agreement.mock.ts`) se borró y su vista previa del reajuste pasó a `test/fixtures/rates/tariff-adjustment-preview.ts` para las pruebas del diálogo; D24 en los contratos (`billToRefSchema` = referencia del tercero) y fuera los esquemas, fuentes y consultas de C-F07-01 y C-F07-14. Se borraron las páginas `/billing/configurations`, `/billing/configurations/[customerId]`, `/rates/agreements/[customerId]` y `/admin/forklift-rates`, y `CustomerPickDialog`, `CustomerImportersSection`, `BillToExceptionDialog`, `WithholdingsDialog` y `utils/agreement-breadcrumb.ts`, sin uso. Menú con «Clientes y acuerdos» y «Tarifas de servicios» (D11); «Ver acuerdo» de Terceros, el fin de la importación («Ver el cliente» o «Ver clientes y acuerdos») y el acceso del tablero de Facturación («Clientes y acuerdos») llevan a `/rates/agreements` (D27); guardias `list-pattern-routes`, `mock-sources` y del menú al día. **Backend:** se retiraron `GET billing/configurations` (C-F07-01) y `GET rates/agreements` (C-F07-14) con `GetBillingConfigurations/`, `GetAgreements/`, `AgreementListItemDto` y la parte de lista de `BillingConfigurationReader`; sus pruebas de lista salen (las cubre `RatesCustomersTests` de BE-1) y las dos rutas entran a la prueba de endpoints retirados (404). Sin migración. **Compuertas:** `dotnet build Wms.sln` 0 errores; `Wms.Tests` 3024 → 3024; `Wms.IntegrationTests` 1050 → 1050; `has-pending-model-changes` limpio; `yarn test` 1052 → 1048 en verde (salen las 7 pruebas de la fuente simulada y entran 3 de la real); `yarn lint` 301 → 301 errores, ninguno en lo tocado; `yarn build` código 0. **QA2-F07R-020 a 033 en PASA** en el navegador contra el API local (usuario de Facturación; API y frontend propios en 5293 y 3013 sobre la misma base, porque los de 5281 y 3000 eran de otra sesión): los datos cambiados se devolvieron por el API, salvo la configuración creada en QA-028 para un cliente de ejemplo (con los valores por omisión, que cobran igual que sin configuración) y la tarifa de Báscula de QA-022, que quedó retirada hoy. Capturas fuera de git, en la carpeta de notas de la sesión. **Desviaciones:** (1) «Descargar plantilla» de la barra da la plantilla vacía con las tarifas base (C-F07-37 sin cliente), como hoy y como espera QA2-F07R-029, no una con todos los clientes como dice D17; (2) al confirmar una importación que no cambia nada, «Confirmar» queda deshabilitado, así que QA-029 se probó con la plantilla de un cliente con un cambio (días de pago), que se devolvió después; (3) en QA-030 el campo en modo moneda de `ForkliftRateDialog` no tomó el texto que inyecta la automatización del navegador (sí con teclas reales): es de la herramienta, no del código. |
| Carga inicial (§7.6) | Hecha el 2026-11-30, sin cambios de código ni de ramas. La hoja «Retenciones» del borrador de `db_legacy/trabajo/acuerdos/t1-bis/` (fuera de git, `DEC-007`) se rehízo por cliente, con la plantilla nueva («NIT del cliente», D25) bajada del API de `fase-2` (BE `6ba4b52`); las demás hojas del borrador no cambian. Base de ensayo `wmsdb_t1_acuerdos` (ya tenía todas las migraciones de `fase-2`) con un API propio en `:5284`, apagado al terminar; `wmsdb` y el API de `:5281` no se tocaron. No se confirmó ninguna importación. **Retenciones:** 47 de 30 clientes (Retención en la fuente 30, ReteICA 15, ReteIVA 2), sin porcentaje; con la regla anterior (por el tercero que paga) eran 47 de 30 terceros. 45 iban antes a otro tercero que paga; 2 vienen de filas que las piden solo para ciertos terceros que pagan y 1 no está en otra fila del mismo cliente que sí nombra retenciones: las tres van marcadas en «Revisar» para Facturación. **Vista previa de acuerdos** (C-F07A-17): con los números provisionales, 23 válidas y 619 con error (antes 38 y 604); en «Retenciones», 1 válida y 46 «El NIT … no existe», porque esos clientes llegan con la plantilla de terceros, que no se confirma. Con sustitutos, 598 válidas y 44 con error, como antes, con las 47 retenciones válidas. El mensaje de D25 no sale en ninguna. La vista previa de terceros (C-F07A-20) no cambia: 260 válidas con números provisionales. Cifras del resto del borrador: las de `P07A/` §14.2 |
