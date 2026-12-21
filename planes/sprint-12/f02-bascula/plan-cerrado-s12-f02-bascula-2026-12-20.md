# Plan cerrado — Sprint 12 · f02 Báscula

> **Fecha:** 20 de diciembre de 2026. **Estado:** Aprobado por el usuario el 2026-12-20.
> **Origen:** `DEC-126`; plan maestro de implementación (`planes/sprint-12/plan-maestro-implementacion-sprint-12-2026-12-20.md`, `DEC-127`), fila f02 de §2 y M-202, M-203, M-214 y S12; RQ-211 a RQ-214; AF-217 a AF-220 (`levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md` §2.2); respuesta del usuario a este plan (2026-12-20, D16).
> **Base:** BE `develop` `edaeb926` · FE `develop` `55b558e` · docs `main` `90f797d`. Rama: `s12/f02-bascula` en los dos repos.
> **Partes:** BE · FE · I. **Migraciones:** ninguna. **Lote:** L1 (`v1.0.0-rc.10`), con f01. f01 se fusiona en `develop` antes que f02 (M-203).
> **Rutas:** relativas a `code_workspace/`. Prefijos: `B/` = `Backend/wms-api/`; `F/` = `Frontend/wms/app/`; `FT/` = `Frontend/wms/test/`; `D/` = `docs/`; `A/` = el análisis (`D/levantamiento-2026-12/fase_2-analisis-funcional-2026-12-19.md`). Cada cita `archivo:línea` se confirmó con grep en la base de arriba.

---

## 0. Instrucciones para el ejecutor

- **Lecturas mínimas:** `D/README.md`, el `AGENTS.md` de tu repo, `D/procesos/flujo-de-trabajo-agentes.md`, del plan maestro §1, §5 y §6, y de este plan §0, §2, §3 y la fila de tu fase en §9. El resto, por secciones, cuando tu fase lo cite.
- **Rama y git (§5.2 del plan maestro):** `s12/f02-bascula` sale de `develop`. Al empezar cada fase, `git fetch` y fusiona `develop` en la rama. **f02 empieza después de que f01 entre a `develop`**: la primera fase de cada repo parte de ese `develop`, no de la base de arriba.
- **Citas:** antes de editar, confirma con grep cada `archivo:línea` que use tu fase. f01 cambia código de Báscula y de Facturación (§10, R1): si una cita se movió solo de línea, sigue y anótalo en el registro; si el código cambió de forma, **detente y pregunta** con todas las dudas en un solo mensaje.
- **Migraciones:** este frente no lleva. Si una fase cree necesitar una, se detiene y pregunta. `dotnet ef migrations has-pending-model-changes` debe seguir limpio.
- **`DEC-002`:** si un caso borde choca con una Dn, gana la Dn; se aplica y se menciona en una línea.
- **Sin credenciales ni datos de personas reales** en código, pruebas, informes ni commits (`DEC-007`). Las placas y documentos de los casos QA son inventados.
- **Staging:** no se toca. El despliegue del L1 lo hace la sesión que orquesta, con el «sí» del usuario.

## 1. Estado actual

### 1.1. Manifiesto (RQ-211)

La regla de hoy es «número y peso del manifiesto obligatorios con carta porte, en toda modalidad» (`DEC-080`, AF-12; F01 D22). Las capas no la aplican igual:

| Capa | Hoy | Cita |
| --- | --- | --- |
| Mensaje | «El número y el peso del manifiesto son obligatorios con carta porte.» | `B/Wms.Application/Weighbridge/Commands/Storage/Initiate/InitiateStorageWeighingValidator.cs:17-18` |
| Validador del registro | Número y peso opcionales; el documento es obligatorio salvo en inspección (`IsInspection`, `:21-22`) | `InitiateStorageWeighingValidator.cs:36-44`, `:122-129` |
| Registro de una entrada (`POST weighbridge/storage/initiate`) | Con tipo `CARTA-PORTE` exige los dos **sin mirar la modalidad**, y lo revisa **antes** de leer la modalidad (paso 3; la modalidad es el paso 5) | `B/Wms.Application/Weighbridge/Commands/Storage/Initiate/InitiateStorageWeighingHandler.cs:111-116`, `:123-128`; ruta en `B/Wms.Api/Controllers/v1/WeighbridgeController.cs:188` |
| Corrección de la entrada (Báscula y CE, servicio único) | La misma regla; la modalidad ya está leída en `:147-151` | `B/Wms.Application/Weighbridge/Common/Services/EntryCorrectionService.cs:147-151`, `:168-170`; rutas `PUT weighbridge/entries/{entryId}` y `PUT foreign-trade/entries/{entryId}` (`B/Wms.Api/Controllers/v1/EntryCorrectionController.cs:48`, `:86`) |
| Requisitos para confirmar en CE | Exige número y peso en todo camión con carta porte, en cualquier modalidad | `B/Wms.Application/ForeignTrade/Common/Services/DepositConfirmationRequirements.cs:124-133`; `IsCartaPorte` lo pone `DepositConfirmationSnapshotReader.cs:61-62` |
| Etapa «Entradas» del depósito | Marca la entrada incompleta si es carta porte sin manifiesto, en cualquier modalidad | `B/Wms.Application/ForeignTrade/Common/Services/DepositStageRules.cs:40`, `:148-151`; `DepositOverviewReader.cs:224`, `:239` |
| Formulario de Báscula | Exige el manifiesto con carta porte solo fuera de inspección (en exportación lo exige) | `F/features/weighbridge/utils/registration-form.ts:128-136` |
| Asterisco «N.º de manifiesto» | Con carta porte y fuera de inspección | `F/features/weighbridge/components/RegistrationEntrySection.vue:218` |
| «P. Manifiesto» | Asterisco y ayuda «Obligatorio con carta porte» con carta porte, **también en inspección** | `F/features/weighbridge/components/RegistrationWeights.vue:89`, `:104`; `isWaybill` en `F/pages/operations/weighbridge/process/[entryLogId].vue:221` |
| CE › «Editar ingreso» | Exige número y peso con carta porte, en cualquier modalidad; asterisco y ayuda igual | `F/features/foreign-trade/components/EntryEditForm.vue:217`, `:286-287`, `:585`, `:715`, `:729`; la modalidad ya está en `:86-93` |
| CE › etapa Entradas | «Falta» y la lista de faltantes con carta porte, en cualquier modalidad | `F/features/foreign-trade/components/DepositEntriesStage.vue:62`, `:65-72`, `:236-237`; la modalidad llega en la prop `modality` (`:49`) |

**Defecto confirmado (H-202):** en inspección con carta porte, el formulario deja guardar sin manifiesto y el backend responde 400 (`InitiateStorageWeighingHandler.cs:112-115`).

Las modalidades sembradas son `IMP001`, `EXP001`, `OTH001` e `INSP001` (`B/Wms.Infrastructure/Persistence/SeedDataExtensions.cs:150-153`); los depósitos usan solo `IMP`, `EXP` e `INSP` (`B/Wms.Domain/Services/DocumentNumberFormat.cs:71-73`).

### 1.2. Duplicadas (RQ-212, H-203)

- «Duplicar entrada» del encabezado suma una duplicada pendiente a la cola (`POST weighbridge/entry-logs/{entryLogId}/pending-duplicates`, C-F03-53; `B/Wms.Api/Controllers/v1/WeighbridgeController.cs:538-546`) y deja al operario en el registro (`F/pages/operations/weighbridge/process/[entryLogId].vue:573-583`).
- Se habilita con el tipo Entrada y las secciones del camión completas, **aunque el original no esté guardado** (`[entryLogId].vue:328`, `:777-778`; `truckSectionsComplete` en `F/features/weighbridge/utils/registration-form.ts:153-154`).
- El backend solo rechaza si el camión salió o tiene una operación viva que no es de ingreso; **un camión sin entradas guardadas puede sumar duplicadas** (`B/Wms.Application/Weighbridge/Common/Services/PendingDuplicateRules.cs:19-26`; `B/Wms.Application/Weighbridge/Commands/PendingDuplicates/PendingDuplicatesHandlers.cs:18-29`). La prueba `TruckInPlantWithoutOperations_CanAdd` lo fija (`B/Wms.Tests/Weighbridge/PendingDuplicateRulesTests.cs:19`).
- Al guardar, el backend decide quién es la duplicada: lo es si el camión ya tiene otra entrada de almacenamiento viva (`InitiateStorageWeighingHandler.cs:193-195`; `B/Wms.Application/Weighbridge/Common/Services/DuplicateEntryLookup.cs:18-35`); solo así consume la pendiente (`:469-470`) y cobra $ 0 (`:472-485`).
- Una fila de la cola se abre con su servicio y su paso, sin la entrada (`F/features/weighbridge/utils/queue-display.ts:154-160`); la página busca su fila por camión y servicio (`[entryLogId].vue:157-159`). Un mismo camión no puede tener dos entradas en el mismo depósito (409, `B/Wms.IntegrationTests/Weighbridge/EntryPerDocumentTests.cs:167`), así que el servicio distingue las entradas guardadas de un camión.
- En el panel «Camiones en cola», la fila abierta va en «En atención» y no se elige (`F/features/weighbridge/components/WeighbridgeQueuePanel.vue:60-64`, `:134-145`).
- **Causa probable de H-203 (`A/` §2.2 b, sin reproducir):** si el operario abre la duplicada pendiente y la guarda antes que el original, el backend la registra como original (sin «D», con cobro) y no consume la pendiente; cuando guarda después el documento original, ese queda como duplicado. La cola muestra los papeles invertidos.

### 1.3. La «D» (RQ-213)

- La «D» sale en la cola (`F/pages/operations/weighbridge/index.vue:143`, con `VehiclePlateTag`), en el panel (`WeighbridgeQueuePanel.vue:142`, `:156`), en Historial › Entradas y en Facturación.
- `VehiclePlateTag` pinta la placa y, con `duplicate`, la «D» con el tooltip «Entrada duplicada» (`F/features/weighbridge/components/VehiclePlateTag.vue:9-28`); no tiene variante de tamaño.
- El encabezado del proceso pinta la placa como texto grande, sin la «D» (`F/features/weighbridge/components/WeighbridgeProcessHeader.vue:36`, `:138`, estilo `:261-269`; uso en `[entryLogId].vue:766-769`).
- La fila «Entrada sin guardar» del panel (la duplicada abierta en `?duplicar=1`) no lleva la «D» (`WeighbridgeQueuePanel.vue:128-133`).
- El dato existe: `isDuplicateEntry` viene en la fila de la cola (`F/features/weighbridge/contracts/queue.ts:23`) y en la entrada para editar (`entryForEditSchema` extiende `depositEntrySchema`, que lo trae: `F/features/weighbridge/contracts/entry-edit.ts:10`; `F/features/foreign-trade/contracts/deposit-entry.ts:17`).

### 1.4. «Mercancía» de la cola (RQ-214)

- La cola trae solo la primera línea, con su peso, cuántas más hay, su cantidad y el N.º del producto (`B/Wms.Application/Weighbridge/Queries/GetWeighbridgeQueue/GetWeighbridgeQueueHandler.cs:196`, `:205-218`; DTO en `B/Wms.Application/Weighbridge/Common/Dtos/WeighbridgeQueueItemDto.cs:55-56`, `:71-77`). El snapshot sí tiene todas las líneas (`WeighbridgeMerchandiseLine`, `B/Wms.Application/Weighbridge/Common/Services/WeighbridgeEntryReader.cs:26-27`, `:439-444`), de ingreso y de salida.
- La cola tiene hasta 100 camiones (`GetWeighbridgeQueueHandler.cs:24`, `:64`).
- La celda pinta «Producto (Embalaje · kg) +n» y debajo «Cantidad: n» (`F/pages/operations/weighbridge/index.vue:145-153`; `F/features/weighbridge/utils/queue-display.ts:68-80`); el filtro «Mercancía» busca en ese texto y en el N.º de la primera línea (`index.vue:86-94`; `queue-display.ts:123-129`). El panel usa el mismo texto en una línea (`WeighbridgeQueuePanel.vue:66-67`).
- Las filas del panel son `<button>` (`WeighbridgeQueuePanel.vue:146-159`): no admiten otro botón dentro.
- La cola solo la usan la página de la cola y la del proceso (`useWeighbridgeQueueList`, `F/features/weighbridge/composables/weighbridge.queries.ts:55`).

## 2. Decisiones

| # | Decisión | Fuente |
| --- | --- | --- |
| D1 | **Regla del manifiesto en una clase pura** `ManifestRequirement` (`B/Wms.Application/Weighbridge/Common/Services/ManifestRequirement.cs`): `IsRequired(string? modalityCode, bool isCartaPorte)` = carta porte **y** modalidad que empieza por `IMP`. Exportación, inspección y cualquier otra modalidad: opcional con cualquier documento. El mensaje no cambia: «El número y el peso del manifiesto son obligatorios con carta porte.» | RQ-211; AF-217; `DEC-080` enmendada por `DEC-126` («obligatorios solo en importación»); M-214 |
| D2 | **Las cinco capas del backend usan D1:** el registro (que pasa a revisar el manifiesto después de leer la modalidad), la corrección de la entrada (Báscula y CE), los requisitos para confirmar en CE y la etapa «Entradas» del depósito. Con la regla en la etapa, una exportación o inspección con carta porte sin manifiesto ya no sale «Falta» ni pendiente en «Entradas» | RQ-211 (registrar, corregir y confirmar); AF-217; coherencia con PI-17 |
| D3 | **El frontend usa la misma regla** en un helper `manifestRequired(isImport, isCartaPorte)` (`F/features/weighbridge/utils/manifest-requirement.ts`), que usan el formulario de Báscula (validación, asterisco de «N.º de manifiesto» y de «P. Manifiesto» y su ayuda), «Editar ingreso» de CE y la etapa Entradas de CE («Falta» y faltantes). Con la regla, la ayuda dice «Obligatorio en importación con carta porte»; sin ella, «Peso reportado en la documentación (opcional)», como hoy. El campo se ve siempre (PI-17) | RQ-211 (el asterisco solo cuando es obligatorio); PI-17, PI-20 |
| D4 | **Si la DIAN llegara a exigir el manifiesto en exportación** (pendiente 2 de §5 de `A/`, cerrado por M-214 con «No lo exige»), el cambio es una línea: `IsRequired` y `manifestRequired` suman `EXP`. No se construye nada para ese caso | M-214; plantilla §10 del plan maestro |
| D5 | **H-203 se reproduce antes de corregir (BE-1).** Con una prueba de integración: un camión en planta sin entradas suma una duplicada pendiente; se registra primero la entrada de la pendiente (documento B) y después la del original (documento A). Se espera: B queda sin «D» y con cobro, la pendiente sigue en la cola, y A queda con «D» y $ 0. Si se reproduce así, BE-1 sigue con D6. **Si no se reproduce o la causa es otra, el agente se detiene y pregunta** | S12; `A/` §2.2 b y §7.3 |
| D6 | **El backend exige el original guardado para duplicar.** `PendingDuplicateRules.EnsureCanAdd` responde 400 «Guarde la entrada original antes de duplicarla.» si el camión no tiene ninguna entrada de ingreso viva (además de los dos 400 de hoy). Con eso la entrada que se registra desde una pendiente siempre encuentra una anterior: es la duplicada, con «D» y $ 0, y consume la pendiente | AF-218; RQ-212 (primer y segundo criterio); regla en el backend (`AGENTS.md` del BE, «Las reglas se extraen a clases puras») |
| D7 | **Si el original se anula** después de sumar la pendiente, la entrada que se registre desde ella es la única viva: queda como original y cobra, como hoy. No es un caso nuevo: lo decide `DuplicateEntryLookup` y lo cubre f01 al anular | `DuplicateEntryLookup.cs:18-35`; F01 D5 y D20 |
| D8 | **«Duplicar entrada» deshabilitado sin original guardado.** Se habilita con el tipo Entrada, las secciones del camión completas **y** el servicio guardado (`isSaved`). Deshabilitado por eso, lleva la ayuda «Guarde la entrada antes de duplicarla.» en un tooltip sobre un contenedor (un botón deshabilitado no muestra tooltip). En `?duplicar=1` (una entrada sin guardar) sale igual de deshabilitado | AF-218; RQ-212 (primer criterio: «su ayuda explica por qué») |
| D9 | **Cada fila abre su registro.** «Atender» y el panel abren con el servicio de la fila y, si la fila tiene entrada de ingreso, también con `?entrada=` (su `warehouseStorageEntryId`); la página toma su fila por la entrada cuando la trae y, si no, por el servicio, como hoy. La duplicada pendiente abre `?duplicar=1`, como hoy. Con D6 los papeles ya no se invierten; D9 asegura el tercer criterio de RQ-212 aunque cambie la forma de la cola | RQ-212 (tercer criterio); `queue-display.ts:154-160`; `[entryLogId].vue:157-159` |
| D10 | **La «D» del encabezado** sale cuando la entrada abierta es duplicada: la duplicada pendiente (`?duplicar=1`), la fila de la cola con `isDuplicateEntry` o la entrada guardada fuera de la cola (`entryForEdit.isDuplicateEntry`). En Salida y Solo pesaje no sale | RQ-213 (primer criterio) |
| D11 | **La fila «Entrada sin guardar» del panel** lleva la placa en `VehiclePlateTag` con la «D» cuando la página abrió una duplicada (`currentIsDuplicate`) | RQ-213 (segundo criterio); PI-06 |
| D12 | **Contrato de la cola:** cada fila suma `merchandiseLines`, todas sus líneas de mercancía (de ingreso o de salida) en el orden de hoy, con producto, embalaje, cantidad, peso y N.º del producto. El peso de una línea es el suyo o, si la entrada tiene una sola línea, el de la entrada (la regla de hoy de la primera línea). `merchandise` (la primera línea) se conserva sin cambios, para que un frontend viejo en caché siga funcionando durante el despliegue; el frontend nuevo deja de usarlo. Sin endpoint nuevo: la cola tiene hasta 100 camiones y el popup no espera una consulta | RQ-214; AF-219; `GetWeighbridgeQueueHandler.cs:24`, `:205-218` |
| D13 | **La celda «Mercancía»** muestra hasta dos líneas, una por mercancía: «Producto (Embalaje) · Cant. n» (sin embalaje, «Producto · Cant. n»; sin cantidad, sin «· Cant.»). Con tres o más, las dos primeras y debajo «+n más», un botón de texto `small` que abre un `Popover` con una tabla compacta: «Producto», «Embalaje», «Cantidad» y «Peso (kg)» (es-CO; «—» sin dato), con el total de líneas en el título («Mercancía · n líneas»). El peso sale de la celda (hoy «Producto (Embalaje · kg)»): AF-219 pide en la celda producto, embalaje y cantidad, y el peso en el popup. La duplicada pendiente sigue «Duplicada pendiente» | RQ-214; AF-219; `DEC-119` D10 enmendada por `DEC-126`; PI-05, PI-20, PI-30 |
| D14 | **El panel muestra lo mismo** (dos líneas y «+n más» con el mismo popup). Para no anidar botones, la fila del panel pasa a un contenedor con el botón de cargar el camión y, aparte, el botón «+n más»; el nombre accesible del botón de la fila no cambia. El popup es un solo componente (`QueueMerchandiseCell.vue` o el nombre que elija FE-2) que usan la cola y el panel | RQ-214 (tercer criterio); PI-32 (un patrón, un componente) |
| D15 | **El filtro «Mercancía»** busca en todas las líneas: el nombre del producto y, con un término de solo dígitos, el N.º exacto de cualquier línea («0345» = 345), como `DEC-119` D17 hacía con la primera. El valor de la columna (orden, texto del filtro) es la unión de las líneas visibles | RQ-214 (la celda muestra todas); `DEC-119` D17; `queue-display.ts:123-129` |
| D16 | **La placa del encabezado va en `VehiclePlateTag`**, con una variante de tamaño grande (prop `size: "default" \| "large"`, por omisión `"default"`) que conserva el tamaño de hoy (1,5 rem, negrita, espaciado de `WeighbridgeProcessHeader.vue:261-269`) y la «D» con su tooltip. Sin excepción a PI-06. Los demás usos de `VehiclePlateTag` no cambian | Respuesta del usuario del 2026-12-20: «VehiclePlateTag grande (Recomendada)»; PI-06; RQ-213 («igual que la cola») |
| D17 | **Sin cambios de permisos ni de roles.** Báscula registra y corrige; CE corrige y confirma; los endpoints conservan sus políticas | `A/` §2.2 e «Roles»; `DEC-005` |
| D18 | **Sin migraciones ni datos.** La regla del manifiesto solo deja de exigir; las duplicadas pendientes que hoy existan sin original no se tocan (M-207, S9): si alguna se registra, queda como original | Plan maestro §7 (f02: «Nada»); M-205 a M-207 |

### 2.1. Patrones de interfaz por pantalla

| Pantalla | Reglas que aplica | Excepciones |
| --- | --- | --- |
| Báscula › proceso › Registro (encabezado, secciones 3 y 4) | PI-06 (D16), PI-17 (el manifiesto se ve siempre), PI-20 (ayuda de una línea), PI-21 | Ninguna |
| Báscula › cola | PI-03, PI-05 (líneas de mercancía), PI-06, PI-20, PI-30 (es-CO en el popup), PI-32, PI-35 (la cola sigue por «Espera») | Ninguna |
| Báscula › panel «Camiones en cola» | PI-06 (D11), PI-32 (mismo popup que la cola) | Ninguna |
| CE › detalle › Entradas y «Editar ingreso» | PI-17, PI-20 | Ninguna |

## 3. Contrato

### 3.1. Índice

| ID | Endpoint | Cambio |
| --- | --- | --- |
| C12-F02-01 | `GET weighbridge/queue` | Modificado, aditivo: `merchandiseLines` (D12) |
| C12-F02-02 | `POST weighbridge/entry-logs/{entryLogId}/pending-duplicates` | Modificado: 400 nuevo sin original guardado (D6) |
| C12-F02-03 | `POST weighbridge/storage/initiate` | Modificado, comportamiento: el manifiesto solo se exige en importación con carta porte (D1, D2) |
| C12-F02-04 | `PUT weighbridge/entries/{entryId}` y `PUT foreign-trade/entries/{entryId}` | Modificado, comportamiento: igual que C12-F02-03 |
| C12-F02-05 | `GET foreign-trade/warehouse-storages/{id}/confirmation-requirements` y `POST foreign-trade/warehouse-storages/{id}/confirm` | Modificado, comportamiento: `MANIFEST_NUMBER` y `MANIFEST_WEIGHT` solo en importación con carta porte |
| C12-F02-06 | Listas y detalle de depósitos de CE (etapa «Entradas», `DepositOverviewReader`) | Modificado, comportamiento: la etapa no queda pendiente por el manifiesto fuera de importación |

Ninguno cambia de política ni de forma salvo C12-F02-01 (campo nuevo).

### 3.2. Fichas

**C12-F02-01 · GET weighbridge/queue (modificado)**
- **Política:** `ScaleAccess` (sin cambio; `WeighbridgeController.cs:64`).
- **Qué cambia:** cada fila suma `merchandiseLines`. `merchandise` sigue igual.
- **Petición:** sin cambio (`state`, `search`).
- **Respuesta (una fila):**
  ```jsonc
  {
    "entryLogId": "…", "serviceRecordId": "…", "warehouseStorageEntryId": "…",
    // … los campos de hoy, sin cambio …
    "merchandise": { "productName": "Cebolla", "packaging": "Sacos", "weight": null, "moreLines": 2, "quantity": 400, "productNumber": 345 },
    // Nuevo (D12): todas las líneas, en el orden de `merchandise`; [] sin líneas (Sin iniciar, duplicada pendiente).
    "merchandiseLines": [
      { "productName": "Cebolla", "packaging": "Sacos", "quantity": 400, "weight": 12000, "productNumber": 345 },
      { "productName": "Papa", "packaging": null, "quantity": 120, "weight": null, "productNumber": null },
      { "productName": "Ajo", "packaging": "Cajas", "quantity": 30, "weight": 600, "productNumber": 12 }
    ]
  }
  ```
  `weight`: el de la línea o, si la entrada tiene una sola línea, el de la entrada (D12); `null` sin dato. `quantity` y `productNumber`: `null` sin dato.
- **Filtros, orden y paginación:** sin cambio (lista completa, hasta 100 camiones).
- **Errores:** sin cambio.

**C12-F02-02 · POST weighbridge/entry-logs/{entryLogId}/pending-duplicates (modificado)**
- **Política:** `ScaleAccess` (sin cambio).
- **Qué cambia:** antes de sumar, exige al menos una entrada de ingreso viva (no anulada) del camión.
- **Petición y respuesta:** sin cambio (`PendingDuplicatesResultDto`: `entryLogId`, `pendingDuplicateEntries`).
- **Errores:**
  - 400 «Guarde la entrada original antes de duplicarla.» — **nuevo**: el camión no tiene ninguna entrada de ingreso viva.
  - 400 «El camión ya salió de la planta.» y 400 «Solo se duplican las entradas de ingreso.» — sin cambio, y van primero (`PendingDuplicateRules.cs:21-25`).
  - 404 «La entrada del camión no existe.» — sin cambio.

**C12-F02-03 · POST weighbridge/storage/initiate (modificado, comportamiento)**
- **Política:** `ScaleAccess` (sin cambio).
- **Qué cambia:** el 400 del manifiesto sale solo con modalidad de importación y documento carta porte.
- **Errores:** 400 «El número y el peso del manifiesto son obligatorios con carta porte.» — solo en importación con carta porte sin número o sin peso (> 0). En exportación e inspección, con cualquier documento, se guarda sin manifiesto (201, como hoy). Si llegan, se guardan.

**C12-F02-04 · PUT weighbridge/entries/{entryId} y PUT foreign-trade/entries/{entryId} (modificado, comportamiento)**
- **Políticas:** `ScaleAccess` y `ForeignTradeAccess` (sin cambio; `EntryCorrectionController.cs:49`, `:87`).
- **Qué cambia y errores:** como C12-F02-03, con la modalidad del depósito de la entrada.

**C12-F02-05 · confirmation-requirements y confirm (modificado, comportamiento)**
- **Política:** `ForeignTradeAccess` (sin cambio; `DepositCompletionController.cs:23`, `:33`; `ForeignTradeController.cs:49`, `:350`).
- **Qué cambia:** los faltantes `MANIFEST_NUMBER` («número de manifiesto del camión {placa}») y `MANIFEST_WEIGHT` («peso del manifiesto del camión {placa}») salen solo en importación con carta porte. Confirmar una exportación o inspección con carta porte sin manifiesto ya no da 400 por eso.

**C12-F02-06 · etapa «Entradas» de los depósitos de CE (modificado, comportamiento)**
- **Qué cambia:** `StageEntryInput` pasa a recibir si el manifiesto es obligatorio (D1) en lugar de si es carta porte; la etapa «Entradas» no queda pendiente por el manifiesto en exportación e inspección. Sin cambio de forma de las respuestas.

### 3.3. Esquemas Zod y tipos

En `F/features/weighbridge/contracts/queue.ts`, dentro de `queueItemSchema`:

```ts
/** RQ-214 (D12): todas las líneas de mercancía; aditivo, [] si el API no lo manda. */
merchandiseLines: z.array(z.object({
  productName: z.string(),
  packaging: z.string().nullable(),
  quantity: z.number().nullable(),
  weight: z.number().nullable(),
  productNumber: z.number().int().nullable().default(null),
})).default([]),
```

Tipo derivado: `export type QueueMerchandiseLine = QueueItem["merchandiseLines"][number];`. Los demás contratos no cambian de forma.

## 4. Archivos que se tocan

### 4.1. Backend

| Archivo | Qué | Fase |
| --- | --- | --- |
| `B/Wms.IntegrationTests/Weighbridge/PendingDuplicatesTests.cs` | Prueba de la reproducción de H-203 (D5) y prueba del 400 nuevo (D6); ajustar las que suman una duplicada a un camión sin entradas (`AddTwice_RemoveOnce_TheQueueShowsOnePendingRow` `:38`, `PendingDuplicate_CarriesTheVehicleCountry` `:75`, `Add_TruckWithoutReason_StillInPlant_Works` `:152`, y las demás si lo hacen): registran antes una entrada | BE-1 |
| `B/Wms.Application/Weighbridge/Common/Services/PendingDuplicateRules.cs:13-26` | Mensaje `OriginalNotSavedMessage` y regla de D6 (sin entrada de ingreso viva → 400) | BE-1 |
| `B/Wms.Application/Weighbridge/Commands/PendingDuplicates/PendingDuplicatesHandlers.cs:22-25` | Pasa las categorías vivas, como hoy; la regla decide | BE-1 |
| `B/Wms.Tests/Weighbridge/PendingDuplicateRulesTests.cs:19-41` | `TruckInPlantWithoutOperations_CanAdd` pasa a esperar el 400 nuevo; casos con una entrada viva y con solo entradas anuladas | BE-1 |
| `B/Wms.Application/Weighbridge/Common/Services/ManifestRequirement.cs` (nuevo) | D1 | BE-2 |
| `B/Wms.Application/Weighbridge/Commands/Storage/Initiate/InitiateStorageWeighingHandler.cs:111-116`, `:123-148` | El control del manifiesto pasa después de la modalidad y usa D1 | BE-2 |
| `B/Wms.Application/Weighbridge/Commands/Storage/Initiate/InitiateStorageWeighingValidator.cs:122-123` | Solo el comentario de la regla | BE-2 |
| `B/Wms.Application/Weighbridge/Common/Services/EntryCorrectionService.cs:153`, `:168-170` | Usa D1 con `modalityCode` | BE-2 |
| `B/Wms.Application/ForeignTrade/Common/Services/DepositConfirmationRequirements.cs:26-34`, `:124-133` | Usa D1 con la modalidad del snapshot | BE-2 |
| `B/Wms.Application/ForeignTrade/Common/Services/DepositStageRules.cs:40`, `:148-151` y `DepositOverviewReader.cs:224`, `:239` | `StageEntryInput` con `ManifestRequired` (D1 con la modalidad) | BE-2 |
| `B/Wms.Application/Weighbridge/Common/Dtos/WeighbridgeQueueItemDto.cs:55-77` | `MerchandiseLines` y su registro `WeighbridgeQueueMerchandiseLineDto` | BE-2 |
| `B/Wms.Application/Weighbridge/Queries/GetWeighbridgeQueue/GetWeighbridgeQueueHandler.cs:196`, `:205-218` | Llena `MerchandiseLines` (D12) | BE-2 |
| Pruebas de §6 | Nuevas y ajustadas | BE-1, BE-2 |

No se tocan `WeighbridgeEntryView.cs` ni `WeighbridgeEntryReader.cs` (este solo se lee).

### 4.2. Frontend

| Archivo | Qué | Fase |
| --- | --- | --- |
| `F/features/weighbridge/utils/manifest-requirement.ts` (nuevo) | D3 | FE-1 |
| `F/features/weighbridge/utils/registration-form.ts:122-136` | Validación con D3 (`isWaybill` pasa a `manifestRequired`, con la modalidad del modelo) | FE-1 |
| `F/features/weighbridge/components/RegistrationEntrySection.vue:37`, `:218` y `RegistrationWeights.vue:16`, `:89`, `:104` | Asterisco y ayuda con D3 (una prop `manifestRequired` en lugar de `isWaybill` donde solo decide eso) | FE-1 |
| `F/pages/operations/weighbridge/process/[entryLogId].vue:157-159`, `:221`, `:324-328`, `:766-791`, `:924-927` | D3 (pasar la regla), D8 (`canDuplicate` con `isSaved` y la ayuda), D9 (fila por `?entrada=`), D10 (la «D» al encabezado), D11 (la «D» al panel) | FE-1 |
| `F/features/weighbridge/utils/queue-display.ts:146-160` | `attendQuery` con `entrada` (D9) | FE-1 |
| `F/features/weighbridge/components/WeighbridgeProcessHeader.vue:36-78`, `:138`, `:181-189`, `:261-269` | Placa en `VehiclePlateTag` grande con `duplicate` (D16); tooltip de «Duplicar entrada» deshabilitado (D8) | FE-1 |
| `F/features/weighbridge/components/VehiclePlateTag.vue:9-28` | Prop `size` (D16) | FE-1 |
| `F/features/weighbridge/components/WeighbridgeQueuePanel.vue:128-133` | «D» en «Entrada sin guardar» (D11) | FE-1 |
| `F/features/foreign-trade/components/EntryEditForm.vue:217`, `:286-287`, `:585`, `:715`, `:729` | D3 con `modality` | FE-1 |
| `F/features/foreign-trade/components/DepositEntriesStage.vue:62-72`, `:236-237` | D3 con la prop `modality` | FE-1 |
| `F/features/weighbridge/contracts/queue.ts:40-48` | `merchandiseLines` (§3.3) | FE-2 |
| `F/features/weighbridge/utils/queue-display.ts:68-80`, `:123-129` | Texto de cada línea (D13), «+n más», filtro en todas las líneas (D15); `merchandiseText`/`merchandiseQuantityText` se borran si quedan sin uso | FE-2 |
| `F/features/weighbridge/components/QueueMerchandiseCell.vue` (nuevo) | Celda de dos líneas y popup (D13, D14) | FE-2 |
| `F/pages/operations/weighbridge/index.vue:86-94`, `:145-153` | Columna «Mercancía» con el componente (D13, D15) | FE-2 |
| `F/features/weighbridge/components/WeighbridgeQueuePanel.vue:66-67`, `:134-160` | Fila del panel sin botones anidados y con el componente (D14) | FE-2 |
| Specs de §6 | Nuevos y ajustados | FE-1, FE-2 |

### 4.3. Docs (fase I)

- `D/planes/sprint-12/f02-bascula/informe-qa-s12-f02-bascula-AAAA-MM-DD.md` y `evidencias/`.
- Este plan: registro de ejecución (§14).
- `D/contexto/patrones-de-interfaz.md`: PI-06 suma, al final de la regla, «En el encabezado del registro de Báscula va en tamaño grande (`size="large"`) *(f02 del sprint 12, D16)*.» — solo si el usuario lo aprueba al cerrar la I (propuesta en el informe).
- No se tocan el plan maestro del sprint, su `README.md`, `contexto/estado.md` ni `contexto/decisiones.md`: los actualiza la sesión que orquesta al fusionar (no hay decisión nueva: todo es `DEC-126` y `DEC-127`).

## 5. Esquema y migraciones

Ninguna. No cambian entidades ni configuraciones EF. `dotnet ef migrations has-pending-model-changes` debe salir limpio al cerrar cada fase de BE.

## 6. Pruebas

| Proyecto | Prueba (nueva o ajustada) | Escenario | Fase |
| --- | --- | --- | --- |
| `Wms.IntegrationTests` | `PendingDuplicatesTests.DuplicateSavedBeforeTheOriginal_SwapsTheRoles` (nueva, D5) | Reproduce H-203 sobre el código de la base: se espera el resultado de D5. Después de D6 se reescribe como `Add_WithoutSavedEntry_Returns400` y queda la prueba del flujo correcto | BE-1 |
| `Wms.IntegrationTests` | `PendingDuplicatesTests.DuplicateFromThePending_IsAlwaysTheD` (nueva) | Original guardado (A) → pendiente → registrar B: B con «D» y $ 0, la pendiente se consume, A sin «D»; la cola muestra a B con `isDuplicateEntry` | BE-1 |
| `Wms.IntegrationTests` | `PendingDuplicatesTests` (ajustadas, §4.1) | Registran una entrada antes de sumar la pendiente | BE-1 |
| `Wms.Tests` | `PendingDuplicateRulesTests` (ajustada y nuevas) | Sin entradas → 400 nuevo; con una entrada viva → se suma; solo con entradas anuladas → 400 nuevo; salida o solo pesaje vivos → 400 de hoy | BE-1 |
| `Wms.Tests` | `ManifestRequirementTests` (nueva) | `IMP001`/`IMP` con carta porte → obligatorio; `EXP001`, `INSP001`, `OTH001`, nulo o vacío con carta porte → no; cualquier modalidad sin carta porte → no | BE-2 |
| `Wms.Tests` | `DepositConfirmationRequirementsTests` (nuevas) | Exportación e inspección con carta porte sin manifiesto: sin `MANIFEST_*`; importación igual que hoy (`SecondTruckWithoutWeight_AsksForItsManifestWeight` `:150` y `TruckWithoutManifest_AsksForNumberThenWeight` `:176` siguen) | BE-2 |
| `Wms.Tests` | `DepositStageRulesTests` (ajustadas y nuevas) | `Entries_CartaPorteWithoutManifest_IsPending` (`:56`) con el manifiesto obligatorio; nueva: no obligatorio → no pendiente | BE-2 |
| `Wms.IntegrationTests` | `EntryPerDocumentTests.Manifest_IsRequiredOnlyWithCartaPorte` (`:184`, ajustada) y nuevas | Importación con carta porte sin número o sin peso → 400 con el mensaje literal; exportación con carta porte sin manifiesto → 201; inspección con carta porte sin manifiesto → 201 (el caso de H-202) | BE-2 |
| `Wms.IntegrationTests` | `EntryCorrectionTests` (nueva) | Corregir una entrada de exportación con carta porte quitando el manifiesto → 200 por Báscula y por CE; en importación → 400 | BE-2 |
| `Wms.IntegrationTests` | `DepositDetailStagesTests` o la de confirmación de CE (nueva) | Una exportación con carta porte sin manifiesto se confirma y su etapa «Entradas» no queda pendiente | BE-2 |
| `Wms.IntegrationTests` | `WeighbridgeQueueTests` (nueva) | Una entrada con tres líneas trae `merchandiseLines` con las tres en orden, con cantidad, peso y N.º; una de una sola línea lleva el peso de la entrada; «Sin iniciar» y la pendiente traen `[]`; `merchandise` sigue igual | BE-2 |
| Vitest | `FT/unit/weighbridge/manifest-requirement.spec.ts` (nuevo) | La tabla de D3 | FE-1 |
| Vitest | `FT/unit/weighbridge/registration-form.spec.ts` (ajustado) | Exportación e inspección con carta porte sin manifiesto: sin errores; importación: los dos errores | FE-1 |
| Vitest | `FT/components/weighbridge/RegistrationEntrySection.spec.ts`, `RegistrationWeights.spec.ts` (ajustados) | Asterisco y ayuda solo con la regla | FE-1 |
| Vitest | `FT/components/weighbridge/WeighbridgeProcessHeader.spec.ts` (ajustado) | La placa en `VehiclePlateTag` con la «D» cuando la prop lo pide; «Duplicar entrada» deshabilitado con su ayuda | FE-1 |
| Vitest | `FT/unit/weighbridge/queue-display.spec.ts` (ajustado) | `attendQuery` lleva `entrada` en una entrada de ingreso guardada y no en salida, solo pesaje, «Sin iniciar» ni pendiente | FE-1 |
| Vitest | `FT/components/weighbridge/WeighbridgeQueuePanel.spec.ts` (ajustado) | «Entrada sin guardar» con la «D» en `?duplicar=1` | FE-1 |
| Vitest | `FT/components/foreign-trade/EntryEditForm.spec.ts`, `DepositEntriesStage.spec.ts` (ajustados) | Exportación con carta porte sin manifiesto: sin error ni «Falta»; importación, igual que hoy | FE-1 |
| Vitest | `FT/components/weighbridge/QueueMerchandiseCell.spec.ts` (nuevo) | Una, dos y tres líneas; el texto de D13; «+n más» abre el popup con las cuatro columnas y «—» sin dato | FE-2 |
| Vitest | `FT/unit/weighbridge/queue-display.spec.ts` (ajustado) | Filtro en todas las líneas, por nombre y por N.º (D15) | FE-2 |
| Vitest | `FT/components/weighbridge/WeighbridgeQueuePage.spec.ts`, `WeighbridgeQueuePanel.spec.ts` (ajustados) | La celda y la fila del panel con el componente; la fila del panel sigue cargando el camión con su botón | FE-2 |
| Vitest | Guardias `FT/unit/guards/` | Siempre, en cada fase FE | FE-1, FE-2, I |

**Filtros de cada fase (§6.1 y §6.2 del plan maestro):**
- BE-1: `dotnet test Wms.Tests --filter "FullyQualifiedName~PendingDuplicate"` y `dotnet test Wms.IntegrationTests --filter "FullyQualifiedName~PendingDuplicates|FullyQualifiedName~WeighbridgeQueue|FullyQualifiedName~EntryPerDocument"`.
- BE-2: `dotnet test Wms.Tests --filter "FullyQualifiedName~ManifestRequirement|FullyQualifiedName~DepositConfirmationRequirements|FullyQualifiedName~DepositStageRules|FullyQualifiedName~InitiateStorageWeighing"` y `dotnet test Wms.IntegrationTests --filter "FullyQualifiedName~EntryPerDocument|FullyQualifiedName~EntryCorrection|FullyQualifiedName~DepositDetailStages|FullyQualifiedName~DepositList|FullyQualifiedName~WeighbridgeQueue|FullyQualifiedName~WeighbridgeContract|FullyQualifiedName~Confirm"`.
- FE-1: `yarn test test/unit/weighbridge test/components/weighbridge test/components/foreign-trade/EntryEditForm.spec.ts test/components/foreign-trade/DepositEntriesStage.spec.ts test/unit/guards`.
- FE-2: `yarn test test/unit/weighbridge test/components/weighbridge test/unit/guards`.
- I: los filtros de BE-1, BE-2, FE-1 y FE-2, más `yarn typecheck`, `yarn lint` de lo tocado y `yarn build` (cambia un tipo compartido de la cola).

## 7. Casos QA

Datos inventados: placas `QAF201` a `QAF206`, documentos `CP-F02-…`. Ambiente local (`D/procesos/verificacion-local.md`), con Báscula, CE y Admin.

| ID | Criterio de origen | Precondición | Pasos | Resultado esperado | Verificación |
| --- | --- | --- | --- | --- | --- |
| QA12-F02-001 | `A/` §2.2 f, RQ-211 (1.º y 4.º); AF-217; H-202 | Camión `QAF201` en la cola | Báscula registra una entrada de **inspección** con carta porte, sin número ni peso de manifiesto, y guarda | Se guarda (sin 400); el formulario no marca el manifiesto | Pantalla y API |
| QA12-F02-002 | RQ-211 (1.º) | Camión `QAF202` | Entrada de **exportación** con carta porte sin manifiesto; guardar | Se guarda; sin asterisco en «N.º de manifiesto» ni en «P. Manifiesto»; la ayuda dice «Peso reportado en la documentación (opcional)» | Pantalla y API |
| QA12-F02-003 | RQ-211 (2.º) | Camión `QAF203` | Entrada de **importación** con carta porte sin número; guardar. Después, con número y sin peso | El formulario marca los dos campos y no envía; por API, 400 «El número y el peso del manifiesto son obligatorios con carta porte.» | Pantalla y API |
| QA12-F02-004 | RQ-211 (3.º) | Registro de Báscula abierto | Cambiar la modalidad entre importación, exportación e inspección con carta porte, y el tipo de documento | El asterisco de los dos campos y la ayuda «Obligatorio en importación con carta porte» salen solo en importación con carta porte; los campos se ven siempre | Pantalla |
| QA12-F02-005 | RQ-211 (1.º, corregir) | Entrada de exportación de QA12-F02-002 | Báscula › Historial › «Editar»: quitar o dejar vacío el manifiesto y guardar. Luego CE › detalle › Entradas › «Editar ingreso», igual | Se guarda en los dos; en una entrada de importación con carta porte, «Editar ingreso» sigue pidiéndolo | Pantalla y API |
| QA12-F02-006 | RQ-211 (1.º, confirmar) | Depósito de exportación de QA12-F02-002 con lo demás completo | CE › detalle: ver la etapa «Entradas» y «Confirmar» | «Entradas» sin «Falta» ni pendiente por el manifiesto; confirma sin pedirlo. Un depósito de importación con carta porte sin manifiesto sigue pidiéndolo | Pantalla y API |
| QA12-F02-007 | `A/` §2.2 f, RQ-212 (1.º); AF-218 | Camión `QAF204` «Sin iniciar» | Atender como Entrada, llenar las secciones del camión sin guardar | «Duplicar entrada» deshabilitado; su tooltip dice «Guarde la entrada antes de duplicarla.»; por API, `POST …/pending-duplicates` da 400 con ese mensaje | Pantalla y API |
| QA12-F02-008 | RQ-212 (2.º) | `QAF204` | Guardar el original (documento A); «Duplicar entrada»; abrir la duplicada pendiente desde la cola, registrar el documento B y guardar | B queda con «D» y $ 0; A sin «D» y con su cobro; la pendiente sale de la cola | Pantalla y API |
| QA12-F02-009 | RQ-212 (3.º) | `QAF204` con A y B guardados y por cobrar, y otra pendiente sumada | Desde la cola, «Continuar» en A, en B y en la pendiente; desde el panel del registro, elegir cada una | Cada fila abre su registro (documento, «D» y paso); la pendiente abre una entrada nueva | Pantalla |
| QA12-F02-010 | `A/` §2.2 f, RQ-213 (1.º) | B de QA12-F02-008 y una pendiente | Abrir B guardada y la pendiente (`?duplicar=1`); abrir A | El encabezado muestra la placa en su etiqueta grande con la «D» y el tooltip «Entrada duplicada» en B y en la pendiente; A sin «D». En una salida o un solo pesaje, sin «D» | Pantalla |
| QA12-F02-011 | RQ-213 (2.º) | Pendiente abierta (`?duplicar=1`) | Abrir el panel «Camiones en cola» | La fila «Entrada sin guardar» de «En atención» lleva la placa con la «D» | Pantalla |
| QA12-F02-012 | `A/` §2.2 f, RQ-214 (1.º); AF-219 | Camiones `QAF205` (una línea) y `QAF206` (dos líneas) registrados | Ver la columna «Mercancía» de la cola | Cada línea: «Producto (Embalaje) · Cant. n», sin peso; sin «+n más» | Pantalla |
| QA12-F02-013 | RQ-214 (2.º) | Un camión con cuatro líneas | Ver la celda; clic en «+2 más» | Dos líneas y «+2 más»; el popup «Mercancía · 4 líneas» lista Producto, Embalaje, Cantidad y Peso (kg) en es-CO, «—» sin dato; se cierra con Esc y al hacer clic afuera | Pantalla |
| QA12-F02-014 | RQ-214 (3.º) | Registro abierto de otro camión, con el de cuatro líneas en cola | Abrir el panel «Camiones en cola»; clic en «+2 más» de esa fila; después clic en la fila | El panel muestra lo mismo que la cola y el mismo popup; el «+2 más» no carga el camión; la fila sí | Pantalla |
| QA12-F02-015 | RQ-214; D15 | Cola con el camión de cuatro líneas | Filtrar «Mercancía» por el nombre de la tercera línea y por su N.º | Aparece el camión | Pantalla |
| QA12-F02-016 | §6.3 del plan maestro | Todo lo anterior | Cola, panel y encabezado a 375 px | Sin desbordes; el popup cabe en la pantalla | Pantalla |

## 8. Transición de datos

No aplica (plan maestro §7: f02 «Nada»). Las duplicadas pendientes sin original que existan al desplegar no se corrigen (D18).

## 9. Fases

BE-1 y FE-1 empiezan en paralelo cuando f01 esté en `develop`. BE-2 sigue a BE-1 y FE-2 a FE-1, cada una en su repo. La I entra cuando cerraron las cuatro.

| Fase | Parte | Contenido | Criterio de salida | Estado |
| --- | --- | --- | --- | --- |
| BE-1 | BE | **Primero D5:** la prueba que reproduce H-203 sobre el código de `develop`, sin corregir, y su resultado en el registro. Si no se reproduce como dice D5, el agente se detiene y pregunta. Después, D6 y las pruebas de BE-1 de §6 | Reproducción anotada; §6.1 del plan maestro con los filtros de BE-1; commit y push | Cerrada el 2026-12-21 (BE `64310c37`) |
| BE-2 | BE | D1, D2 (manifiesto) y D12 (`merchandiseLines`), con las pruebas de BE-2 de §6 | §6.1 con los filtros de BE-2; cada endpoint de §3 con su prueba de integración; commit y push | Cerrada el 2026-12-21 (BE `3f72a3da`) |
| FE-1 | FE | D3, D8, D9, D10, D11 y D16, con los specs de FE-1 de §6. Sin el contrato nuevo | §6.2 del plan maestro; lista de revisión de `patrones-de-interfaz.md` §3 en el registro, el encabezado, el panel y CE › Entradas y «Editar ingreso»; commit y push | Cerrada el 2026-12-21 (FE `3d28c2b3`) |
| FE-2 | FE | §3.3 (`merchandiseLines` en el esquema), D13, D14 y D15, con los specs de FE-2. Los specs usan objetos de prueba propios; sin datos simulados en la app | §6.2; lista de revisión en la cola y el panel; commit y push | Cerrada el 2026-12-21 (FE `3c97fd67`) |
| I | BE, FE, docs | Trae `develop` a la rama en los dos repos; conecta lo que falte (el contrato de la cola contra el API real); corre los filtros de las cuatro fases, `yarn typecheck`, `yarn lint` de lo tocado y `yarn build`; QA12-F02-001 a 016 en el navegador, a 1440 px y a 375 px; lista de revisión otra vez; informe de QA con evidencias; se detiene para la QA del usuario. Con su visto bueno: `CHANGELOG.md` `[Unreleased]` en los dos repos y fusión en `develop` con `--no-ff`, después de f01 | Casos en PASA; cifras antes y después; QA del usuario; fusión | Cerrada el 2026-12-21 (fusión BE `d1aa6413`, FE `1c9ef2b5`) |

## 10. Riesgos

| # | Riesgo | Mitigación |
| --- | --- | --- |
| R1 | **Choque con f01** (se planifica a la vez y se fusiona antes). f01 cambia los historiales de Báscula (`F/features/weighbridge/components/WeighbridgeHistoryActions.vue`, `B/Wms.Application/Weighbridge/Common/Services/WeighbridgeEntryView.cs`), que f02 no toca, y la anulación en Báscula, que puede tocar la página del proceso, la cola o el lector de entradas | f02 no planifica cambios en esos dos archivos. Cada fase trae `develop` con f01 ya fusionado y confirma con grep las citas de §4 antes de editar (§0). Si f01 cambió la forma de `[entryLogId].vue`, `GetWeighbridgeQueueHandler.cs`, `PendingDuplicatesHandlers.cs` o `EntryCorrectionService.cs`, el ejecutor se detiene y pregunta |
| R2 | La reproducción de H-203 da otra causa (S12) | D5: el agente se detiene y pregunta antes de corregir. D9 cubre por su lado el tercer criterio de RQ-212 |
| R3 | Pruebas de hoy que suman duplicadas a camiones sin entradas (unitarias e integración) fallan con D6 | Están listadas en §4.1 y §6; se ajustan registrando antes una entrada, sin borrar aserciones |
| R4 | El 400 del manifiesto se revisaba antes que la modalidad; moverlo cambia qué error sale primero cuando hay varios | Se mueve solo detrás de la lectura de la modalidad (paso 5); los demás 400 no cambian de orden. La prueba de mensajes (`EntryPerDocumentTests.Initiate_NewValidationMessages`, `:306`) se corre en BE-2 |
| R5 | Las filas del panel son `<button>`: un «+n más» dentro sería un botón anidado | D14: la fila pasa a contenedor con dos botones; el spec del panel lo cubre |
| R6 | La celda deja de mostrar el peso (D13), que el operario veía desde `DEC-119` D10 | Lo pide AF-219; el peso queda en «Pesos (kg)» de la fila y en el popup |
| R7 | La cola crece con `merchandiseLines` | Hasta 100 camiones con pocas líneas cada uno; sin consulta nueva (el snapshot ya trae las líneas) |
| R8 | Una duplicada pendiente creada antes del despliegue sin original guardado | D18: si se registra, queda como original y cobra; es el caso que D6 evita desde el despliegue |

## 11. Fuera de alcance

- Anular en Báscula, los historiales sin ⋮ en las filas anuladas y las facturas de lo anulado (f01, RQ-201 a RQ-210).
- Las dos acciones visibles de los historiales (f09, RQ-251).
- El tiquete de entrada (`DEC-120`), que ya imprime sin manifiesto si no lo hay, y el Diario de ingresos (f04 y f06).
- El manifiesto DIAN de la importación (`DIAN_MANIFEST`), que no cambia.
- La recepción directa de Bodega, que no pide manifiesto.
- Corregir datos de staging (M-205 a M-207).

## 12. Prompts por parte

- Backend: `planes/sprint-12/f02-bascula/prompt-s12-f02-bascula-backend-2026-12-20.md`.
- Frontend (maquetación): `planes/sprint-12/f02-bascula/prompt-s12-f02-bascula-frontend-2026-12-20.md`.
- Integración: `planes/sprint-12/f02-bascula/prompt-s12-f02-bascula-integracion-2026-12-20.md`.

**Cómo lanzarlas:** cuando f01 esté en `develop`, una sesión con el prompt de backend («Ejecuta BE-1») y otra con el de frontend («Ejecuta FE-1»), a la vez, cada una en su repo. Al cerrar, una sesión nueva por fase: BE-2 y FE-2. Cuando cierren las cuatro, una sesión con el prompt de integración.

## 13. Mensajes de commit sugeridos

- BE-1: `fix(bascula): duplicar solo con la entrada original guardada (DEC-126, s12-f02, BE-1)`
- BE-2: `feat(bascula): manifiesto opcional en exportación e inspección y líneas de mercancía en la cola (DEC-126, s12-f02, BE-2)`
- FE-1: `feat(bascula): manifiesto por modalidad, duplicar con el original guardado y «D» en el encabezado (DEC-126, s12-f02, FE-1)`
- FE-2: `feat(bascula): «Mercancía» de la cola en dos líneas con popup (DEC-126, s12-f02, FE-2)`
- I (código, si lo hay): `fix(bascula): integración de f02 (DEC-126, s12-f02, I)`
- I (docs): `docs(sprint-12): informe de QA de f02 «Báscula»`
- Fusión: `Merge branch 's12/f02-bascula' into develop`

## 14. Registro de ejecución

| Fase | Estado | Commit | Notas |
| --- | --- | --- | --- |
| BE-1 | Cerrada el 2026-12-21 | BE `64310c37` en `s12/f02-bascula` (desde `develop` `436a409e`, con f01) | **D5, H-203 reproducido como dice D5** sobre el código sin corregir: con la pendiente sumada a un camión sin entradas, la entrada registrada primero desde ella (B) quedó sin «D» y con cobro (> 0), la pendiente siguió en la cola, y la del original (A) quedó con «D» y $ 0, consumiendo la pendiente. **D6** en `PendingDuplicateRules.EnsureCanAdd`: 400 «Guarde la entrada original antes de duplicarla.» sin entrada de ingreso viva, después de los dos 400 de hoy; el handler pasa las categorías vivas como antes (anuladas y descartadas fuera). La prueba de reproducción se reescribió como `Add_WithoutSavedEntry_Returns400` (sin entradas y con la única entrada anulada); nueva `DuplicateFromThePending_IsAlwaysTheD`; `AddTwice_RemoveOnce…` y `Add_TruckWithoutReason…` registran antes el original. `PendingDuplicate_CarriesTheVehicleCountry`: el caso «sin entradas» ya no se alcanza por el API, así que espera el 400 nuevo y siembra la pendiente en la base de la prueba como una anterior al despliegue (D18), sin quitar aserciones. Unitarias: `TruckInPlantWithoutOperations_CanAdd` pasa a `TruckInPlantWithoutLiveEntries_Returns400`; nuevas `TruckInPlantWithOneLiveEntry_CanAdd` y `TodaysErrors_ComeBeforeTheNewOne`. Respuesta 400 documentada en `WeighbridgeController`. **Cifras** (filtros de BE-1, §6): `Wms.Tests` 8 → 10 en verde; `Wms.IntegrationTests` 26 → 28 en verde (27 con la reproducción, antes de D6). `dotnet build Wms.sln` sin errores; `has-pending-model-changes` limpio. **Citas:** `PendingDuplicateRules.cs`, `PendingDuplicatesHandlers.cs`, `PendingDuplicateRulesTests.cs` y las pruebas de `PendingDuplicatesTests.cs` sin cambios de f01 (mismas líneas). Para BE-2: f01 sumó en `EntryCorrectionService.cs` (tras `ApplyWeightsAsync`, ~`:197-212`) la alerta de peso corregido de las facturas; no toca el manifiesto, pero corre los números de línea posteriores. |
| BE-2 | Cerrada el 2026-12-21 | BE `3f72a3da` en `s12/f02-bascula` (sobre BE-1 `64310c37`; `develop` sin cambios desde `436a409e`) | **D1:** `ManifestRequirement.IsRequired(modalityCode, isCartaPorte)` = carta porte y modalidad que empieza por `IMP` (sin distinguir mayúsculas ni espacios). **D2:** la usan el registro (el control del manifiesto pasa detrás de la lectura de la modalidad, justo antes del 400 del documento; los demás 400 no cambian de orden, R4), `EntryCorrectionService` (Báscula y CE, con la modalidad del depósito de la entrada), `DepositConfirmationRequirements` (con `OperationModalityCode` del snapshot) y la etapa «Entradas» (`StageEntryInput.IsCartaPorte` pasa a `ManifestRequired`, que calcula `DepositOverviewReader` con la modalidad). Mensaje sin cambio; el validador, solo su comentario. **D12:** `MerchandiseLines` (`WeighbridgeQueueMerchandiseLineDto`: producto, embalaje, cantidad, peso, N.º) en cada fila de la cola, en el orden del snapshot, con el peso de la entrada si hay una sola línea; [] en «Sin iniciar» y en la pendiente; `Merchandise` sin cambios. **Pruebas nuevas:** `ManifestRequirementTests` (14); `DepositConfirmationRequirementsTests` +3 (exportación e inspección sin `MANIFEST_*`, importación igual); `DepositStageRulesTests` renombradas a `Entries_RequiredManifestMissing_IsPending` y `Entries_ManifestNotRequired_DoesNotNeedTheManifest`; integración: `EntryPerDocumentTests.Manifest_IsRequiredOnlyWithCartaPorte` (+ importación con número sin peso → 400) y `Manifest_ExportAndInspectionWithCartaPorte_SaveWithoutIt` (201, H-202; si llega, se guarda), `EntryCorrectionTests.Manifest_ExportCorrectsWithoutIt_ByScaleAndForeignTrade_ImportStillRequiresIt`, `DepositDetailStagesTests.Manifest_ExportWithCartaPorteWithoutIt_ConfirmsAndEntriesIsNotPending_ImportStillAsks` (requisitos, etapa y confirmación) y `WeighbridgeQueueTests.Queue_MerchandiseLines_CarryEveryLine`. Cubren C12-F02-01 y C12-F02-03 a 06. **`DEC-002`:** `ExplicitDepositChoiceTests.WithoutManifest_Returns400` (fuera de los filtros) fijaba el 400 en inspección con carta porte, justo H-202; gana D1: pasa a importación y conserva el 400 con el mensaje literal. **Cifras** (filtros de BE-2, §6): `Wms.Tests` 96 → 113 en verde; `Wms.IntegrationTests` 107 → 111 en verde. Vecinas corridas aparte: `ExplicitDepositChoice`, `PendingDuplicates`, `QueueAfterEntryCorrection` y `ProductNumber` (33) y `PendingDuplicate` de `Wms.Tests` (10), en verde. `dotnet build Wms.sln` sin errores; `has-pending-model-changes` limpio. **Citas:** todas en su sitio salvo las de `EntryCorrectionService.cs`, que f01 no corrió en el tramo de BE-2 (`:147-151`, `:168-170` siguen igual; su alerta de peso está más abajo, `:197-212`). Sin cambios de forma; sin tocar políticas ni `WeighbridgeEntryView.cs`. |
| FE-1 | Cerrada el 2026-12-21 | FE `3d28c2b3` en `s12/f02-bascula` (desde `develop` `07ab72bb`, con f01) | **D3:** `F/features/weighbridge/utils/manifest-requirement.ts` (`manifestRequired`, `isImportModality` por prefijo `IMP`, `manifestWeightHint`), usado en `registrationErrors` (con la modalidad del modelo), en «N.º de manifiesto» y «P. Manifiesto» del registro (la prop `isWaybill` pasa a `manifestRequired` en `RegistrationEntrySection` y `RegistrationWeights`), en «Editar ingreso» y en la etapa Entradas de CE («Falta» y faltantes con la prop `modality`). **D8:** `canDuplicate` exige `isSaved`; el encabezado recibe `duplicateNeedsSave` y pone «Guarde la entrada antes de duplicarla.» en un tooltip sobre un contenedor enfocable; en `?duplicar=1` sale igual. **D9:** `attendQuery` suma `entrada` en una entrada de ingreso guardada (no en salida, solo pesaje, «Sin iniciar» ni pendiente); la página toma la fila por `?entrada=` y, si no, por el servicio. **D10/D16:** `VehiclePlateTag` con `size="large"` (1,5 rem, el marco de antes) y la «D» con su tooltip en el encabezado: pendiente abierta, fila con `isDuplicateEntry` o `entryForEdit.isDuplicateEntry`, solo en Entrada. **D11:** la fila «Entrada sin guardar» del panel en `VehiclePlateTag` con la «D» si `currentIsDuplicate`. `DEC-002`: la ayuda de «N.º de manifiesto» en «Editar ingreso» («Solo con carta porte.») pasa a «Solo en importación con carta porte.» para seguir D3. **Cifras** (filtro de FE-1, §6): Vitest 50 archivos / 306 pruebas → 51 / 316, en verde (nuevo `manifest-requirement.spec.ts`; ajustados y ampliados los de registro, secciones 3 y 4, encabezado, panel, `queue-display`, «Editar ingreso» y etapa Entradas; guardias en verde). `yarn typecheck` 0 errores; `eslint` de los 20 archivos tocados: 0 errores antes y después. `yarn build` no se corrió (no cambian tipos compartidos ni configuración). **Citas:** f01 no tocó los archivos de FE-1; todas las citas de §4.2 coinciden en línea. **Lista de revisión (`patrones-de-interfaz.md` §3)**, en el registro (encabezado y secciones 3 y 4), el panel y CE › Entradas y «Editar ingreso»: 5 cumple (placa del encabezado y de «Entrada sin guardar» en `VehiclePlateTag`, D16); 7 cumple (botón `small`/con borde de hoy, sin cambios de forma; el deshabilitado lleva tooltip); 8 cumple (ninguna acción sin función: «Duplicar entrada» se explica); 15 cumple (los dos campos del manifiesto se ven siempre; solo cambia el asterisco); 17 cumple (ayudas de una línea, sin códigos internos; guardia en verde); 24 cumple (guardias en verde); 1 a 4, 6, 6 bis, 9 a 14, 16, 17 bis a 23 y 25 no aplican (sin cambios de tabla, filtros, detalle, modales, cobro ni celular en esta fase). Sin revisión en el navegador: la hace la I a 1440 y 375 px. |
| FE-2 | Cerrada el 2026-12-21 | FE `3c97fd67` en `s12/f02-bascula` (sobre FE-1 `3d28c2b3`; `develop` sin cambios desde `07ab72bb`) | **§3.3:** `merchandiseLines` en `queueItemSchema` (aditivo, `[]` por omisión) y el tipo `QueueMerchandiseLine`; `merchandise` queda en el esquema y la app deja de usarlo. **D13:** `F/features/weighbridge/components/QueueMerchandiseCell.vue` (nuevo): hasta dos líneas «Producto (Embalaje) · Cant. n» (sin embalaje o sin cantidad, como dice D13; sin peso), y con tres o más «+n más», un `Button` de texto `small` que abre un `Popover` con «Mercancía · n líneas» y la tabla Producto, Embalaje, Cantidad y Peso (kg), en es-CO y «—» sin dato. La duplicada pendiente sigue «Duplicada pendiente»; una fila sin líneas, «—». **D14:** el panel usa el mismo componente; cada fila es un contenedor con el botón que carga el camión (con las líneas, el mismo nombre accesible) y, aparte, «+n más» (`showLines`/`showMore` pintan cada parte); Esc con el popup abierto no cierra el panel. **D15:** `matchesMerchandise` busca en todas las líneas por nombre (sin tildes) y por N.º exacto; el valor de la columna (`merchandiseColumnText`) es la unión de las líneas visibles. Se borran `merchandiseText`, `merchandiseQuantityText` y `matchesMerchandiseNumber`, sin uso. Por ese borrado se ajustó también `FT/unit/products/product-number.spec.ts` (fuera del filtro de §6) y el objeto de prueba `FT/fixtures/weighbridge/queue.mock.ts` suma `merchandiseLines`. Sin datos simulados en la app (M-202). **Cifras:** filtro de FE-2 (§6) 49 archivos / 292 pruebas → 49 / 295, en verde (con las guardias); `product-number.spec.ts` 20 → 21. `yarn typecheck` 0 errores; `eslint` de los 10 archivos tocados: 0 errores; `yarn build` código 0. **Citas:** la forma del código coincide con §4.2; solo se corrieron las líneas del panel (+5, por los comentarios e imports de FE-1). **Prueba que no se pudo automatizar:** Esc y el clic afuera del popup los maneja el `Popover` de PrimeVue al terminar su transición, que no corre en happy-dom; quedan para QA12-F02-013 en el navegador. **Lista de revisión (`patrones-de-interfaz.md` §3)**, en la cola y el panel: 1 a 3 cumple (sin cambios de barra, filtros ni columnas); 4 cumple (una línea por mercancía, PI-05); 5 cumple (sin cambios de placa); 6 bis cumple (la cola sigue por «Espera», PI-35); 7 cumple («+n más» es un botón de texto `small`, y no es una acción de la fila); 8 a 10 cumple; 17 cumple (textos cortos, sin códigos internos; guardia en verde); 22 cumple (es-CO con `format.ts`); 23 cumple (un componente para la cola y el panel, PI-32); 24 cumple (guardias en verde); 11 a 16, 17 bis a 21 y 25 no aplican. Sin revisión en el navegador: la hace la I a 1440 y 375 px (QA12-F02-016). |
| I | Cerrada el 2026-12-21 | FE `2705b31f` en `s12/f02-bascula` (sobre FE-2 `3c97fd67`, con `develop`); BE sin cambios de código (`3f72a3da`); informe `informe-qa-s12-f02-bascula-2026-12-21.md` y `evidencias/` (docs `fb13faa`). Cierre: `origin/develop` (f01 corregida: BE `a5199d02`, FE `6d612ff1`) fusionado en la rama sin conflictos; CHANGELOG BE `5038fd42`, FE `d125bb87`; **fusión en `develop` con `--no-ff`: BE `d1aa6413`, FE `1c9ef2b5`**, con push | **I-1 (bloqueante, corregido):** «Editar ingreso» y la etapa «Entradas» de CE comparaban el tipo de documento con «Carta porte» y el catálogo real dice «Carta Porte»; `isCartaPorteName` sin mayúsculas, con su prueba. **QA12-F02-001 a 016: PASA** a 1440 px y a 375 px, sin datos simulados; contrato de la cola y errores de §3.2 comprobados contra el API real. **Observación O-1** (fuera de f02): el registro de Báscula desborda a 375 px por los pasos del encabezado y las tarjetas 1 y 2. **Cifras:** filtros FE 52 archivos / 340 → 341; `Wms.Tests` 123 / 123 y `Wms.IntegrationTests` 127 / 127 (filtros BE); `yarn typecheck` 0; `eslint` 0; `yarn build` código 0. `DEC-002` de BE-2 confirmado. Propuesta de PI-06 en el informe. **Cierre:** QA del usuario aprobada el 2026-12-21. Verificación tras traer `develop`: `dotnet build Wms.sln` sin errores; `Wms.Tests` 123 / 123 y `Wms.IntegrationTests` 127 / 127 (filtros de BE-1 y BE-2, más `ExplicitDepositChoice`); filtros FE 52 archivos / 342 (341 + 1 de f01) en verde; `yarn typecheck` 0; `yarn build` código 0. **PI-06:** aprobado por el usuario el 2026-12-21 («Sí, agrégala») y aplicado en `D/contexto/patrones-de-interfaz.md`. Sin etiqueta ni despliegue: staging no está aprobado. |
