# Plan cerrado — Destinatarios del cobro y de «Facturar», y alta de terceros con rol y contacto

> **Fecha:** 3 de diciembre de 2026. **Estado:** Ejecutado y en `develop` el 2026-12-03. Aprobado por el usuario el 2026-12-03 («Apruebo, arranca BE-1»), con las respuestas de §6 (P2 cambiada: se borra la lista de contactos; P1, P3 y P4 como propone el plan) y la parte B ampliada a toda la app. En ejecución: BE-1 cerrada (BE `3acad15c`), BE-2 cerrada (BE `562da634`), con las respuestas P5 a P8 de §6, FE-1 cerrada (FE `afae919`), FE-2 cerrada (FE `b23c35f`) y FE-3 cerrada (FE `89c5752`), con P9 de §6. Fase I: QA hecha (casos 1 a 10 PASA, correcciones BE `775ab131` y FE `000a4b2`); fusionada en `develop` el 2026-12-03 (BE `7dbffddf`, FE `d2b4f42`, `DEC-097`) y `wms_capacitacion` migrada (§5.1).
> **Origen:** pedidos del usuario del 2026-12-03:
> 1. **Conductor en el cobro.** Es una solicitud anterior que no se implementó y no quedó escrita en los planes. En el cobro de Báscula, montacargas y guía de salida, «Conductor del vehículo» no se bloquea. Muestra un selector con los conductores registrados:
>    - si la pantalla le pasa el conductor del camión, sale precargado y el operario puede cambiarlo;
>    - si no se lo pasa, sale vacío;
>    - el operario puede buscar o crear un conductor.
> 2. **Alta de terceros con rol y contacto.** En «Nuevo tercero» el usuario elige el rol; hoy todos quedan como Cliente aunque sean importadores u otros. Se suman dos datos opcionales de contacto, correo y teléfono, que Facturación necesita para facturar. Ampliación del mismo día:
>    - los dos datos se piden en **toda alta de tercero de la app**, no solo en Facturación ni solo en `/admin/stakeholders`;
>    - el rol solo se elige cuando el alta no tiene contexto; si lo tiene (una transportadora, un cliente, etc.), el campo no aparece;
>    - los datos van en el tercero, y la lista «Contactos» se elimina del backend y del frontend.
> 3. **Destinatario en «Facturar».** El modal de Facturación solo deja elegir un tercero registrado; también debe poder facturarse al conductor o a una persona no registrada.
>
> **Base:**
> - **Backend:** `develop` `72d97bb3` (al arrancar BE-1; el plan se escribió sobre `b1559357`).
> - **Frontend:** `develop` `b6480b6` (el plan se escribió sobre `2aada2d`).
> - **Docs:** `main` `8a74636`.
>
> **Migración:** una (D7: correo y teléfono del tercero; se borra la tabla `stakeholder_contacts_info`).
> **Rutas:** relativas a `code_workspace/`. `B/` = `Backend/wms-api/`, `F/` = `Frontend/wms/`, `D/` = `docs/`.
> **Cambia:**
> - D4 del plan de ajustes de la QA de F06 (conductor con datos precargados y editables);
> - D9 de los ajustes de UI de F04 («Conductor del vehículo» deshabilitado en el montacargas);
> - D13 del plan de F02 y D1 de F03 (rol `CUSTOMER` fijo en el alta rápida del cobro);
- CHG-84 (DEF-F7-011: contacto impreso desde la lista de contactos) y los planes que dieron la lista «Contactos» del tercero (D2 y D11 de F01);
> - D13 y D43 de F08 («Facturar» solo con terceros).
>
> Donde chocan, gana este plan.

---

## 0. Instrucciones para el ejecutor

1. **Una fase por instrucción del usuario,** en orden: BE-1 → BE-2 → FE-1 → FE-2 → FE-3 → I. Al cerrar cada fase: commit y push de la rama, estado en §5 y en `D/planes/README.md`, y reporte.
2. **Git** (`DEC-081`, fuera de la fase 2): rama `ac/destinatarios-y-alta-terceros` desde `develop` en cada repo. Vuelve a `develop` con `--no-ff` en la fase I, después de sus compuertas. Los documentos van en `main`.
3. **Worktrees obligatorios** mientras dure la capacitación (mismo motivo que el §0.3 de `plan-cerrado-ajustes-capacitacion-bascula-2026-12-03.md`): el frontend de 3016 corre `nuxt dev` sobre `F/`. No se cambia de rama ni se compila en los checkouts principales hasta la fusión.
4. **Convivencia con los ajustes de la capacitación:** ese plan toca `AppSearchSelect` (su D5). Ya está en `develop` (BE `72d97bb3`, FE `b6480b6`) y las ramas de este plan salen de ahí. Antes de la fase I se fusiona de nuevo `develop` en la rama y se corren otra vez los specs de `AppSearchSelect`, `AppChargeForm` y `StakeholderQuickDialog`.
5. **Migración** solo con `dotnet ef … --project Wms.Infrastructure --startup-project Wms.Api` y solo contra la base local; va en el commit de BE-2. Nada se aplica a `wms_capacitacion` ni a staging sin aprobación del usuario.
6. **Pruebas acotadas** en cada fase: solo los specs y el lint de lo tocado. La suite completa va en la fase I.
7. **Antes de editar,** confirma con grep las líneas citadas. Si el código no coincide, detente y pregunta con todas las dudas en un solo mensaje. Si un caso borde choca con una `Dn`, gana la `Dn` (`DEC-002`).

---

## 1. Decisiones

### Parte A — Conductor en el cobro

#### D1 — «Conductor del vehículo» siempre disponible, con selector

- La opción deja de depender de que la pantalla pase el conductor: siempre está habilitada (`F/app/components/app/AppChargeForm.vue:110`).
- Al elegirla, en lugar del formulario de persona no registrada se muestra un `AppSearchSelect` «Conductor»:
  - lista los conductores activos;
  - busca por nombre o documento;
  - muestra el nombre completo y, en la línea secundaria, el documento (`formatDocument`).
- El selector tiene «+» con la etiqueta «Registrar conductor». Abre `DriverQuickDialog` (`F/app/features/entries/components/DriverQuickDialog.vue`) con lo que el operario escribió. Al crear, el conductor queda elegido.
- Sin conductor elegido, al cobrar sale «Elija el conductor a facturar.» y no se envía.
- El destinatario con que abre el formulario no cambia: «Tercero registrado».

#### D2 — Precarga desde la pantalla

- El prop `driver` de `AppChargeForm` pasa a ser `{ id } | null`. Si llega, el selector abre con ese conductor elegido; el operario puede cambiarlo o limpiarlo.
- **Báscula:** `chargeDriver` (`F/app/features/weighbridge/utils/charge-step.ts:50`) pasa el `id` de `registration.driver`.
- **Guía de salida:** `ExitConfirmDialog` (`F/app/features/exits/components/ExitConfirmDialog.vue:112`) pasa `exit.driver.id`.
- **Montacargas:** pasa el `driverId` nuevo del uso (D4). Si el uso no tiene conductor, el selector abre vacío.

#### D3 — Cómo se factura al conductor

- Sin cambio en el backend de facturación. El cobro se sigue enviando con:
  - `recipientMode: "unregistered"`;
  - `unregisteredRecipient` con el nombre completo, el tipo y el número de documento del conductor elegido (`F/app/features/billing/contracts/billing-recipient.ts`).
- La factura lo muestra como hoy («No registrado»).
- Los datos del conductor ya no se editan en el cobro: sale el texto «Datos del conductor del vehículo; puede corregirlos.». Bajo el selector se ve el nombre y el documento del elegido, solo lectura. Si el operario necesita otros datos, usa «Persona no registrada». Ver P1 en §6.

#### D4 — El uso del montacargas informa el id del conductor (backend)

- `ForkliftUseDto` suma `DriverId` (`Guid?`), del mismo origen que `DriverName` (`B/Wms.Application/Warehouse/Common/Services/ForkliftUseReader.cs:67-72`): el conductor del `EntryLog` del uso o, si no tiene, el del primer `EntryLog` del servicio con conductor.
- Campo nuevo y opcional: los clientes actuales no cambian.

#### D5 — Fuentes de datos del conductor por pantalla

`AppChargeForm` no llama al API (como hoy con los terceros). Recibe tres props nuevos, que cada pantalla pasa desde su composable de catálogos, donde ya existen:
- `fetchDrivers` → `searchDrivers`;
- `fetchDriverById` → `driverById`;
- `createDriver` → `createDriver`.

| Pantalla | Composable |
| --- | --- |
| Báscula | `F/app/features/weighbridge/composables/useCatalogSearch.ts:34-36, 61` |
| Montacargas | `F/app/features/warehouse/composables/useWarehouseCatalogSearch.ts:33-35, 62` |
| Guía de salida | `F/app/features/exits/composables/catalog.queries.ts:54-57` |

Sin `createDriver`, el «+» no aparece. Permisos: crear conductores usa `DriverConfigurationAccess`, que ya tienen Admin, Recepción, Báscula, Comercio Exterior, Bodega y Facturación (`B/Wms.Domain/Security/WmsPolicyRoles.cs:123`). Los roles que cobran no pierden ni ganan nada (`DEC-005`).

### Parte B — Alta de terceros con rol y contacto

#### D6 — El rol se elige solo en un alta sin contexto

- **Regla:** un alta de tercero muestra «Roles» solo si la pantalla no fija el rol. Si lo fija (una transportadora, un cliente, un importador, etc.), el campo no aparece y el tercero se crea con ese rol, como hoy.
- **Altas sin contexto de hoy:** el «+» del tercero registrado del cobro (`AppChargeForm`, en Báscula, montacargas y guía de salida).
  - Muestra «Roles», un selector múltiple con los roles de negocio (`useBusinessRoleList`).
  - Abre con «Cliente» marcado y pide al menos uno.
- **Altas con contexto, sin «Roles»:**

  | Alta | Rol fijo |
  | --- | --- |
  | Transportadora (Báscula, recepción directa, salidas y edición del ingreso) | `TRANSPORT_COMPANY` |
  | Tercero de solo báscula | `CUSTOMER` |
  | Clientes y «Facturar a» de Tarifas | `CUSTOMER` |
  | Clasificación del depósito | `CUSTOMER` |
  | «Nuevo cliente» del destinatario de «Facturar» (`InvoiceRecipientSelect`) | `CUSTOMER` |

  Así se cumple la regla de `InvoiceRecipientAssigner` (`B/Wms.Application/Billing/Common/Services/InvoiceRecipientAssigner.cs`), que solo acepta en «Facturar» a un tercero con rol Cliente o relacionado con la factura.
- **`/admin/stakeholders`** ya pide los roles en su alta; no cambia.
- **Cobro:** el formulario deja su diálogo propio (`AppChargeForm.vue:330-360`) y usa `StakeholderQuickDialog`, para que el alta rápida sea una sola.
  - El diálogo sigue aceptando `roleCode` fijo.
  - Sin `roleCode`, muestra «Roles».
- **Si el documento ya existe,** el API le agrega los roles que le falten (hoy lo hace con uno) y responde 200 con `outcome: "RoleAdded"`.
- **Si ya los tiene todos,** devuelve el tercero sin error: 200 con `outcome: "DuplicateRole"` (P5).
  - Hasta BE-2 el alta rápida respondía 409 «El tercero {nombre} ya tiene el rol {rol}.»; el plan decía «como hoy» por error.
  - FE-2 suma `DuplicateRole` al contrato del front y elige al tercero.

#### D7 — Correo y teléfono en el tercero; sale la lista «Contactos» (backend y migración)

- **Datos nuevos:** `Stakeholder` suma `Email` (`string?`, hasta 150) y `PhoneNumber` (`string?`, hasta 30). Son el contacto del tercero.
- **Validación:**
  - el correo, con formato de correo;
  - el teléfono, con el patrón de `UnregisteredRecipientDtoValidator` (`B/Wms.Application/Billing/Common/Validators/UnregisteredRecipientDtoValidator.cs:40-51`).

  Los dos son opcionales; vacío = `null`.
- **Los reciben:**
  - el alta rápida (C-F01-141, `QuickCreateStakeholderAnyRoleCommand`);
  - el alta (`CreateStakeholderCommand`);
  - la edición (`UpdateStakeholderCommand`);
  - la importación de terceros (D8).
- **Los devuelve** `StakeholderDto`.
- **Tercero que ya existe en el alta rápida:** se llenan solo los datos vacíos; no se pisa lo que ya tiene. Vale también si ya tenía todos los roles (D6).
- **Tercero que ya existe en la importación:** igual, se llenan solo el correo y el teléfono vacíos (P6).
  - La fila dice qué suma: «Suma Importador, correo».
  - Cuenta como actualizada (`AddsRoles`, `applied.rolesAdded`).
- **Edición:** un campo ausente o nulo no cambia; uno vacío lo borra (P7).
- **Búsqueda libre de terceros** (WMS-7, `GetStakeholdersHandler`): buscaba en el correo y el teléfono de los contactos; ahora busca en los del tercero (P8).
- **Se elimina `StakeholderContactInfo`** (respuesta a P2): la entidad, su configuración, el `DbSet`, los métodos de `Stakeholder` (`AddContactInfo`, `UpdateContactInfo`, `RemoveContactInfo`), los comandos y la consulta de contactos, su DTO y mapper, y los endpoints `POST|GET|DELETE stakeholder/{id}/contact` (`B/Wms.Api/Controllers/v1/StakeholderController.cs:267-318`). `CreateStakeholderCommand` pierde `Contacts`. La migración borra la tabla `stakeholder_contacts_info`.
- **Datos que hoy hay:** ninguno. Revisado el 2026-12-03:
  - la tabla está vacía en `wmsdb` y en `wms_capacitacion`;
  - ni la migración del legacy ni la importación de terceros la llenan.

  Antes de migrar staging o producción se cuenta de nuevo (§4).
- **Documentos que leían los contactos:** pasan a leer el tercero. `StakeholderContactPicker` se elimina.

  | Documento o consulta | Hoy | Con este plan |
  | --- | --- | --- |
  | PDF de la factura (`InvoicePdfService.cs:41-68`) | teléfono y dirección del primer contacto | teléfono del tercero; dirección «N/A» |
  | Tiquete de báscula (`WeighbridgeTicketPdfService.cs:47-71, 167-210`) | teléfono y dirección del primer contacto | teléfono del tercero; dirección «N/A» |
  | Guía de salida (`DispatchGuidePdfService.cs:314, 385-390`) | país y dirección del contacto | país «COL»; dirección vacía |
  | PDF del depósito (`DepositPdfService.cs:79-119`) | dirección y país del importador | sin dirección; país como en el fallback de hoy |
  | Detalle del depósito (`GetImportDepositDetailHandler.cs:55-191`) | teléfono de la transportadora | teléfono del tercero |

  Como la tabla está vacía, los documentos ya imprimen hoy esos fallbacks: no cambia lo que se ve. La dirección no se pide (el usuario fijó solo correo y teléfono).

#### D8 — Correo y teléfono en toda alta de tercero (frontend)

- **Altas que los piden** («Correo» y «Teléfono», opcionales):
  - `StakeholderQuickDialog`, en todos sus usos, con contexto o sin él (D6);
  - el modal de alta y el de edición de `/admin/stakeholders` (`F/app/pages/admin/stakeholders/index.vue:224-231`);
  - la importación de terceros (`/admin/stakeholders/import`): la plantilla suma dos columnas opcionales al final, «Correo» y «Teléfono», y la vista previa las muestra.
    - Una plantilla anterior, sin las dos columnas, se sigue importando.
    - Con un documento que ya existe solo se llenan los datos vacíos, y el mensaje de la fila lo dice (D7).
- **El drawer del tercero** muestra correo y teléfono, y deja de mostrar la sección «Contactos».
- **Se elimina del frontend:**
  - `ContactsList.vue` y `composables/useContacts.ts`;
  - las llamadas y tipos de contactos de `services/stakeholder-service.ts` y `types/requests.ts`;
  - `contacts` de `contracts/stakeholder.ts:49-53`;
  - la sección de contactos de `StakeholderDetailSections.vue`;
  - la etiqueta de auditoría de la entidad (`features/audit/utils/entity-labels.ts` y su spec), que se conserva solo si la auditoría vieja la sigue mostrando.
- **Fuera de alcance:** `QuickCreateTransportCompanyCommand` y `useQuickCreateStakeholder` (`/weighbridge/stakeholders/quick`), que no usa ninguna pantalla. Se anotan en el reporte de BE-2 y FE-2.

### Parte C — Destinatario en «Facturar»

#### D9 — «Facturar» ofrece los cuatro destinatarios

- **Qué cambia:** en el modal «Facturar» (`F/app/features/billing/components/InvoiceIssueDialog.vue:254-262`), sobre el selector actual va «¿A quién se factura?», con las mismas cuatro tarjetas del cobro:
  - «Tercero registrado»;
  - «Conductor del vehículo»;
  - «Persona no registrada»;
  - «Consumidor final».
- **Destinatario con que abre:**

  | El borrador trae | Abre en |
  | --- | --- |
  | `Registered` | «Tercero registrado» |
  | `Unregistered` | «Persona no registrada», con sus datos (nombre y número; el borrador no trae el tipo, P9) |
  | `FinalConsumer` | «Consumidor final» |
  | `Pending` | «Tercero registrado», vacío |

- **Persona del borrador sin tipo de documento (P9):** el borrador (C-F08-07) solo trae el nombre y el número. El modal abre con los dos precargados y el tipo vacío.
  - Si el operario no los cambia, «Facturar» envía `recipient: null` y la persona queda como está, con su tipo guardado.
  - Si cambia el nombre o el número, el tipo es obligatorio.
  - Sin cambio en el backend.
- **Conductor:**
  - selector de conductores con «+», como D1, precargado con el conductor de la operación si la factura lo tiene;
  - el conductor llega en el borrador, C-F08-07 modificado (§2);
  - se envía como persona no registrada.
- **Persona no registrada:** nombre, tipo y número de documento, como en el cobro.
- **Consumidor final:** se envía como persona no registrada con los datos canónicos («Consumidor Final», NIT `222222222222`, `InvoiceRecipient.FinalConsumer`).
  - El backend ya lo reconoce por el número (`GetInvoiceIssueDraftHandler.cs:112`), así que el cuerpo de C-F08-08 no cambia.
  - Ver el riesgo de §4.
- **Backend:** «Facturar» (C-F08-08) ya acepta `unregisteredRecipient` (`IssueInvoiceCommand.cs`, `InvoiceRecipientAssigner`), y el contrato del frontend también (`F/app/features/billing/contracts/invoice-issue.ts:43-50`). Solo falta la pantalla.
- **Almacenamiento:** solo «Tercero registrado», como hoy. La factura es del cliente del depósito, con su «Facturar a», su plazo y sus retenciones. Ver P3.
- **Pie del destinatario:** con un destinatario que no es tercero registrado:
  - el NIT de la línea de plazo es el documento escrito;
  - las retenciones se mantienen como las calcula el borrador.

  Ver P4.

#### D10 — Componente compartido de destinatario

- Las tarjetas y los tres formularios (tercero, conductor y persona) salen de `AppChargeForm` a un componente `AppRecipientPicker` (`F/app/components/app/`).
- Lo usan `AppChargeForm` y `InvoiceIssueDialog`.
- Emite el destinatario en la forma de `BillingRecipientInput` (modo, `customerId` y `unregisteredRecipient`).
- El aspecto del cobro no cambia, salvo lo de D1.

---

## 2. Contrato

- **C-F04-18 (modificado):**
  - `ForkliftUseDto` y la lista de usos suman `driverId: guid | null`;
  - en el front, `forkliftUseSchema` (`F/app/features/warehouse/contracts/forklift.ts:20`) suma `driverId: guidSchema.nullable()`.
- **C-F01-141 (modificado):** `POST /stakeholder/quick` acepta `roleCodes: string[]` (uno o más), además de `roleCode`, que se conserva por compatibilidad.
  - Exactamente uno de los dos. Sin ninguno → 400 «Elija al menos un rol.». Con los dos → 400 «Envíe roleCode o roleCodes, no los dos.» (P7).
  - Con un tercero que ya tiene todos los roles: 200 con `outcome: "DuplicateRole"`; ya no responde 409 (D6).
  - Suma `email?` y `phoneNumber?`.
  - La respuesta no cambia de forma.
- **Alta y edición del tercero (modificados):** suman `email?` y `phoneNumber?`; el alta pierde `contacts`. `StakeholderDto` devuelve `email` y `phoneNumber` (nulos si no hay) y deja de devolver contactos.
- **Importación de terceros (modificada):** la plantilla y la vista previa suman `email` y `phoneNumber`, opcionales.
- **Contactos (eliminados):** `POST /stakeholder/{id}/contact`, `GET /stakeholder/{id}/contact` y `DELETE /stakeholder/{id}/contact/{contactId}` dejan de existir.
- **C-F08-07 (modificado):** el borrador de «Facturar» suma `driver: { id, fullName, idType, idNumber } | null`, el conductor de la operación:
  - báscula: el del pesaje;
  - guía: el de la salida;
  - montacargas: el de D4;
  - almacenamiento: `null`.
- **Cobro y C-F08-08:** sin cambios.

---

## 3. Fases

### BE-1 — Conductor de la operación (backend)

- `ForkliftUseReader`: `DriverId` en la fila y en `ToDto`, con la misma regla que `DriverName` (D4).
- `GetInvoiceIssueDraftHandler`: `driver` del borrador (C-F08-07), según la categoría.
- **Pruebas:**
  - uso con conductor en su entrada → su id;
  - uso sin entrada propia → el del primer `EntryLog` con conductor;
  - sin conductor → `null`;
  - borrador de báscula, guía y montacargas con conductor;
  - borrador de almacenamiento → `null`.
- **Compuertas:** `dotnet build Wms.sln`; specs de la fase.
- **Commit:** `feat(billing): conductor de la operación en el uso del montacargas y en el borrador de «Facturar»`.

### BE-2 — Roles y contacto del tercero (backend, con migración)

- `Stakeholder`: `Email` y `PhoneNumber`, con su configuración EF.
- Borrar `StakeholderContactInfo` y todo lo que lista D7, y pasar los documentos y el detalle del depósito al teléfono del tercero (tabla de D7).
- Migración `StakeholderEmailPhoneDropContacts` con `dotnet ef`: suma las dos columnas y borra `stakeholder_contacts_info`.
- `QuickCreateStakeholderAnyRoleCommand` y su handler: `RoleCodes`, `Email` y `PhoneNumber`. Agregar los roles que falten y llenar los datos vacíos (D6, D7). El validador cubre la regla de `roleCode`/`roleCodes`, el correo y el teléfono.
- `CreateStakeholderCommand`, `UpdateStakeholderCommand` y sus validadores; `StakeholderDto` y su mapper.
- Importación de terceros (`B/Wms.Application/Stakeholders/Import/`): columnas opcionales «Correo» y «Teléfono» con la misma validación.
- **Pruebas:**
  - alta rápida con dos roles;
  - documento existente con un rol nuevo y uno repetido;
  - correo inválido → 400;
  - datos vacíos se llenan y los existentes no se pisan;
  - alta y edición con correo y teléfono;
  - `roleCode` solo sigue funcionando;
  - importación con y sin las dos columnas;
  - PDF de la factura y tiquete con el teléfono del tercero;
  - las pruebas de contactos se borran junto con su código.
- **Compuertas:** `dotnet build Wms.sln`; specs de la fase; `has-pending-model-changes` limpio.
- **Commit:** `feat(stakeholders): roles a elegir, correo y teléfono en el tercero; sale la lista de contactos`.

### FE-1 — Selector de conductor en el cobro (frontend)

- **`AppRecipientPicker` (D10)** con el selector de conductor (D1 a D3). `AppChargeForm` lo usa y recibe los props de D5.
- **Pantallas:**
  - `charge-step.ts` (`chargeDriver`), `WeighbridgeChargeStep.vue`, `ForkliftChargeDialog.vue` y `ExitConfirmDialog.vue` pasan `driver` y las tres fuentes;
  - `forklift.ts`: `driverId`.
- **Galería** `F/app/pages/dev/components.vue`: el cobro con conductor precargado y sin él.
- **Pruebas** (`F/test/unit/components/AppChargeForm.spec.ts`, el spec nuevo del picker y los de las tres pantallas que ya cubran el cobro):
  - opción habilitada sin conductor;
  - precarga;
  - cambiar de conductor;
  - el «+» deja elegido al nuevo;
  - sin conductor no envía;
  - el cuerpo lleva los datos del elegido.
- **Commit:** `feat(billing): conductor del vehículo con selector de conductores en el cobro`.

### FE-2 — Alta de terceros con roles y contacto (frontend)

- **`StakeholderQuickDialog`:**
  - `roleCode` pasa a opcional; sin él muestra «Roles» múltiple con «Cliente» marcado (D6);
  - «Correo» y «Teléfono» en todos sus usos;
  - envía `roleCodes` o `roleCode` según el modo.
- **Cobro:** `AppChargeForm`/`AppRecipientPicker` usan `StakeholderQuickDialog` sin `roleCode`. Los demás usos siguen con su rol fijo.
- **`/admin/stakeholders`:** alta, edición y drawer con correo y teléfono; la importación con las dos columnas en la vista previa (D8).
- **Contratos** `stakeholder.ts`: `email`, `phoneNumber`, `roleCodes`; sale `contacts`.
- **Borrar** la lista «Contactos» del frontend (D8).
- **Pruebas:**
  - el diálogo sin contexto muestra «Roles» y con contexto no;
  - correo inválido;
  - alta y edición en admin con los dos datos;
  - el drawer sin la sección «Contactos»;
  - la vista previa de la importación con las dos columnas.
- **Commit:** `feat(stakeholders): roles a elegir, correo y teléfono en el tercero; sale la lista de contactos`.

### FE-3 — Destinatario en «Facturar» (frontend)

- **`InvoiceIssueDialog`:** `AppRecipientPicker` con los cuatro destinatarios, salvo almacenamiento (D9). Arma `recipient` con `customerId` o con `unregisteredRecipient` (consumidor final con los datos canónicos).
- **`invoice-issue.ts`:** `driver` del borrador.
- **Pruebas:**
  - abre según el `kind` del borrador;
  - conductor precargado;
  - persona no registrada y consumidor final envían `unregisteredRecipient`;
  - almacenamiento solo con tercero.
- **Commit:** `feat(billing): conductor, persona no registrada y consumidor final en «Facturar»`.

### Compuertas de las fases de frontend

- specs tocados en verde;
- `yarn lint` sin subir errores ni errores en lo tocado;
- `yarn build` con código 0.

### I — Integración, QA y fusión

- **Suite completa:** fusionar `develop` en la rama (§0.4); `dotnet test` en los dos proyectos, `yarn test`, `yarn lint` y `yarn build`, con cifras antes y después.
- **QA en navegador** contra `wmsdb` con la migración aplicada (API y frontend del worktree en otros puertos, como en el plan de la capacitación):
  1. Báscula: conductor precargado; cobro inmediato al conductor; la factura muestra su nombre y documento.
  2. Montacargas: precargado con el conductor del camión; cambiar a otro; cobrar.
  3. Guía de salida: limpiar el conductor, crear uno con «+» y cobrar.
  4. Sin conductor: el aviso y no se envía.
  5. Cobro: «+» de tercero con «Importador» y «Cliente», correo y teléfono; en admin queda con los dos roles y los datos.
  6. Alta con contexto (transportadora en Báscula, «Nuevo cliente» en «Facturar»): sin «Roles», con correo y teléfono; queda con su rol.
  7. `/admin/stakeholders`: alta y edición con correo y teléfono; correo inválido rechazado; el drawer sin «Contactos»; importación de un Excel con las dos columnas.
  8. PDF de una factura y un tiquete de un tercero con teléfono: lo imprimen.
  9. «Facturar» una factura pendiente de báscula:
     - al conductor;
     - otra a persona no registrada;
     - otra a consumidor final.

     El detalle muestra a cada destinatario.
  10. «Facturar» almacenamiento: solo «Tercero registrado».
- **Evidencias:** capturas en `D/planes/sprint-11/evidencias-destinatarios-y-alta-terceros/`; casos en `D/qa/`.
- **Fusión:** `--no-ff` en `develop` y push. La migración y el reinicio del API de capacitación (5296) solo con aviso y aprobación del usuario.

---

## 4. Riesgos

- **Conductor sin tipo de documento:** si algún conductor migrado no lo tiene, el envío fallaría la validación de `unregisteredRecipient`. Mitigación: al elegirlo se muestra «El conductor no tiene documento completo; corríjalo en Conductores o use "Persona no registrada".» y no se envía.
- **Consumidor final en «Facturar»:** depende de que el backend lo reconozca por el número `222222222222`. Si `UnregisteredRecipientDtoValidator` rechaza ese cuerpo, BE-1 suma la excepción y se avisa en el reporte.
  - **Revisado en FE-3 (2026-12-03):** el validador acepta «Consumidor Final», `Nit` y `222222222222` (nombre de 3 a 255, tipo de la lista, número alfanumérico de 4 a 50), y el borrador lo reconoce por el número. No hace falta excepción; la prueba con el API va en I.
- **Choque con los ajustes de la capacitación** en `AppSearchSelect`: §0.4.
- **Contactos en staging o producción:** antes de aplicar la migración fuera de local, contar las filas de `stakeholder_contacts_info`. Si hay alguna, detenerse y preguntar al usuario: la migración las borra.
- **Migración pendiente en capacitación y staging:** el despliegue final (M25) debe llevarla. Se anota en el plan del despliegue al cerrar I.

---

## 5. Estado

| Fase | Estado | Commits |
| --- | --- | --- |
| BE-1 | **Cerrada el 2026-12-03.** `ForkliftUseDto.driverId` (mismo camión que `driverName`) y `driver` en el borrador de «Facturar» (`InvoiceOperationDriver`: pesaje, salida de la guía o camión del montacargas; nulo en almacenamiento). Pruebas: `ForkliftUseTruckTests` (+2 y `driverId` en las aserciones del camión) e `InvoiceIssueDriverTests` (4: báscula, guía, montacargas, almacenamiento y factura sin operación); 17/17 con `InvoiceIssueTests`. `dotnet build` con 0 errores y sin advertencias nuevas; `Wms.Tests` 3492/3492; `has-pending-model-changes` limpio. La suite de integración completa va en I | BE `3acad15c` |
| BE-2 | **Cerrada el 2026-12-03.** `Stakeholder.Email` (150) y `PhoneNumber` (30) con `StakeholderContactRules`, en el alta, la edición, el alta rápida, la importación y `StakeholderDto`. El alta rápida acepta `roleCodes` y responde `DuplicateRole` (200) en vez de 409 (P5); la importación llena solo los vacíos (P6). Sale `StakeholderContactInfo` (endpoints, comandos, consulta, DTO, mapper) y `StakeholderContactPicker`; los PDF y el detalle del depósito leen el teléfono del tercero (D7). Migración `StakeholderEmailPhoneDropContacts`, probada en una base local aparte (Up, Down y Up). Pruebas: `StakeholderContactTests` (nuevo), `StakeholderImportRulesTests` (+2 y la plantilla), `QuickStakeholder_RoleCodesEmailAndPhone`, `Stakeholders_CreateAndEditWithEmailAndPhone`, `EmailAndPhone_WithAndWithoutTheColumns`; sale `StakeholderContactPickerTests`. `dotnet build` con 0 errores y 202 advertencias (antes 203, ninguna nueva); `Wms.Tests` 3492 → 3510; `Wms.IntegrationTests` completa 1189/1190: la falla (`SettingsContractTests.ExchangeRate_List_SortsByToDate`) es previa, depende del orden por una tasa de 2095 que crea `WeeklyRateBillingTests` y pasa sola; `has-pending-model-changes` limpio. Fuera de alcance: `QuickCreateTransportCompanyCommand` y `/weighbridge/stakeholders/quick` (D8) | BE `562da634` |
| FE-1 | **Cerrada el 2026-12-03.** `AppRecipientPicker` (nuevo, `F/app/components/app/`) saca de `AppChargeForm` las tarjetas y los formularios del destinatario y deja el destinatario en la forma de `BillingRecipientInput` (`v-model:recipient`, nulo mientras no es válido). «Conductor del vehículo» siempre habilitada: `AppSearchSelect` de conductores activos con «+» (`DriverQuickDialog`; el nuevo queda elegido), precargado con `driver: { id }`; nombre y documento solo lectura; sin conductor, «Elija el conductor a facturar.»; con el documento incompleto, el aviso de §4 y no se envía; se envía como persona no registrada (D3). Un solo pedido por conductor (el selector y los datos lo comparten). `AppChargeForm` recibe `fetchDrivers`, `fetchDriverById` y `createDriver`; los pasan Báscula (`chargeDriver` devuelve el `id`), montacargas (`driverId` en `forkliftUseSchema`) y la guía. `DriverQuickDialog`: `update` opcional, porque el cobro solo crea. Galería: Báscula y guía con el conductor precargado (el primer conductor activo del API), montacargas sin él. Pruebas: `AppRecipientPicker.spec.ts` (7, nuevo), `AppChargeForm.spec.ts` (13 → 14), `WeighbridgeChargeStep.spec.ts` (2 → 3), `ForkliftChargeDialog.spec.ts` (2 → 4), `ExitConfirmDialog.spec.ts` (5 → 6), `charge-step.spec.ts` y las guardias con el picker; 111/111 en los 18 archivos tocados o relacionados. `yarn lint` 61 errores y 151 avisos antes y después, ninguno en lo tocado; `yarn typecheck` 0 errores; `yarn build` código 0. Sin fallas por BE-2 en lo corrido. La revisión en navegador va en I | FE `afae919` |
| FE-2 | **Cerrada el 2026-12-03.** `StakeholderQuickDialog`: `roleCode` opcional; sin él muestra «Roles» (selector múltiple con los roles de negocio que acepta el alta rápida, «Cliente» marcado, al menos uno; los roles se piden a la fuente al abrir) y envía `roleCodes`; con él, `roleCode` y sin «Roles». «Correo» y «Teléfono» opcionales en todos sus usos, con las reglas de `StakeholderContactRules` (vacíos van nulos). `DuplicateRole` deja elegido al tercero sin error. Cobro: el «+» del tercero registrado de `AppRecipientPicker` usa `StakeholderQuickDialog` sin `roleCode` (`quickCreateStakeholder` devuelve el resultado del alta rápida; Báscula, montacargas, guía y galería pasan la fuente sin envolverla). Por D8 («toda alta de tercero»), `/admin/vehicles` deja su diálogo propio de transportadora y usa `StakeholderQuickDialog` con `TRANSPORT_COMPANY`; el plan no lo listaba. `/admin/stakeholders`: alta y edición con correo y teléfono (en la edición, vacío borra, P7); el drawer los muestra en «Datos del tercero» y pierde «Contactos». Importación: la vista previa suma «Correo» y «Teléfono»; la etiqueta «Suma roles» pasa a «Suma datos» y lo aplicado dice «N actualizados», porque un tercero existente también puede sumar solo el correo o el teléfono (P6). Contratos: `email`, `phoneNumber`, `roleCodes`, `DuplicateRole`; sale `contacts`. Sale la lista «Contactos»: `ContactsList.vue`, `useContacts.ts`, llamadas y tipos de contactos, la sección del drawer y la etiqueta de auditoría `StakeholderContactInfo` (sin filas de auditoría de contactos en `wmsdb` ni en `wms_capacitacion`). Pruebas: `StakeholderQuickDialog.spec.ts` (1 → 5), `StakeholdersPage.spec.ts` (4, nuevo), `StakeholderImportPreview.spec.ts` (2, nuevo), `AppRecipientPicker.spec.ts` (7 → 8), `stakeholder-import.spec.ts` y `entity-labels.spec.ts` ajustados; 147/147 en 28 archivos tocados o relacionados (cobro, pantallas que montan el diálogo, galería y guardias). `yarn lint` 61 errores y 151 avisos → 57 y 150, ninguno en lo tocado (salen los de `ContactsList.vue` y los `void` previos de `stakeholder-service.ts`); `yarn typecheck` 0 errores; `yarn build` código 0. Fuera de alcance: `VehicleForm.vue` (alta propia de transportadora, sin uso en ninguna pantalla), `useQuickCreateStakeholder` (D8) y el alta de importador de la galería. La revisión en navegador va en I | FE `b23c35f` |
| FE-3 | **Cerrada el 2026-12-03.** `InvoiceIssueDialog` usa `AppRecipientPicker` con «¿A quién se factura?» y las cuatro tarjetas. Abre según el `kind` del borrador; `Pending`, en «Tercero registrado» vacío, y no envía sin tercero («Elija el tercero a facturar.»). El tercero registrado sigue con `InvoiceRecipientSelect` («Nuevo cliente», `CUSTOMER`), en el slot `registered` del picker. El conductor se precarga con `draft.driver`, con «+» (`DriverConfigurationAccess`); se ve solo lectura y se envía como persona no registrada (P1). La persona del borrador abre con el nombre y el número y el tipo vacío: sin cambios envía `recipient: null`; si cambia, el tipo es obligatorio (P9). El consumidor final se envía como `unregisteredRecipient` «Consumidor Final», `Nit`, `222222222222`; el validador lo acepta (§4). Almacenamiento: solo «Destinatario», sin tarjetas, como antes (P3). Pie: con un destinatario que no es tercero, el NIT es el documento escrito; las retenciones no cambian (P4). `AppRecipientPicker` suma `modes`, `v-model:mode`, `v-model:customer-id`, el slot `registered`, `initialPerson` y `disabled` (el bloqueo por la tasa); el cobro no cambia. `invoice-issue.ts`: `driver` del borrador (C-F08-07); conductores de Facturación en `invoice.queries.ts`. Pruebas: `invoice-issue-dialog.spec.ts` 11 → 19 (los cuatro `kind`, conductor precargado y sin conductor, persona sin cambios y con el número cambiado, consumidor final, almacenamiento); 153/153 en los 26 archivos tocados o relacionados (Facturación, cobro, picker, tres pantallas del cobro y guardias). `yarn lint` 57 errores y 150 avisos antes y después, ninguno en lo tocado; `yarn typecheck` 0 errores; `yarn build` código 0. Pendiente menor para I: la nota del consumidor final del picker dice «Se cobra a…» también en «Facturar». La revisión en navegador va en I | FE `89c5752` |
| I | **Cerrada el 2026-12-03; fusionada en `develop` con el «sí» del usuario («Sí, fusiona»).** Las dos ramas ya contenían `develop` (BE `72d97bb3`, FE `6fc03af`): no hubo fusión previa. **Suite** (`develop` → rama): BE `dotnet build` 0 errores, 203 → 202 advertencias; `Wms.Tests` 3492 → 3510; `Wms.IntegrationTests` 1183/1184 → 1189/1190, con la misma falla previa (`SettingsContractTests.ExchangeRate_List_SortsByToDate`); `has-pending-model-changes` limpio. FE `yarn test` 222/1411 → 225/1442 (archivos/pruebas); `yarn lint` 61 errores y 151 avisos → 57 y 150; `yarn typecheck` 0; `yarn build` código 0. **QA** en el navegador contra `wmsdb` migrada (0 filas en `stakeholder_contacts_info`), API del worktree en 5297 y frontend en 3018: casos 1 a 10 PASA (`D/qa/casos-qa2-destinatarios-alta-terceros-2026-12-03.md`; evidencias en `evidencias-destinatarios-y-alta-terceros/`). **Correcciones:** BE `775ab131`, la lista de terceros devolvía `email` y `phoneNumber` nulos y la edición en admin los habría borrado; `Stakeholders_CreateAndEditWithEmailAndPhone` lo comprueba en la lista (2/2 con su filtro). FE `000a4b2`, «Se factura a consumidor final» en «Facturar» (prop `finalConsumerLead`); 47/47 en los specs del picker, el cobro, la guía y «Facturar», y lint limpio en lo tocado. Observación previa, fuera de alcance: Facturación rotula «NIT» el documento del destinatario no registrado aunque sea CC. Fusión según §5.1 | BE `775ab131`, fusión `7dbffddf` · FE `000a4b2`, fusión `d2b4f42` |

### 5.1 Orden de la fusión (aprobado y ejecutado el 2026-12-03)

Afecta al ambiente de capacitación (API 5296 desde `B/`, frontend 3016 con `nuxt dev` desde `F/`; los dos checkouts están en `develop`, limpios). La migración borra `stakeholder_contacts_info`. El API viejo la consulta, así que se detiene antes de migrar y se levanta enseguida.

1. **Contar contactos en `wms_capacitacion`** (lectura). Dio 0 el 2026-12-03, antes de pedir la aprobación. Se repite justo antes; si no es 0, se para y se pregunta.
   ```bash
   docker exec wms-postgres-db psql -U wms -d wms_capacitacion -Atc "select count(*) from stakeholder_contacts_info;"
   ```
2. **Backend a `develop`**, con `--no-ff`, y push. El API 5296 sigue con lo que ya compiló hasta reiniciarlo.
   ```bash
   git -C Backend/wms-api fetch origin
   git -C Backend/wms-api merge --no-ff origin/ac/destinatarios-y-alta-terceros -m "merge: destinatarios del cobro y de «Facturar», y alta de terceros con rol y contacto en develop (DEC-097, DEC-081)"
   git -C Backend/wms-api push origin develop
   ```
3. **Detener el API 5296** (`wms-api-capacitacion` de `.claude/launch.json`).
4. **Migrar `wms_capacitacion`** desde `B/`. Usa la cadena del script de la capacitación, que no se copia. Debe aplicar solo `20261204010433_StakeholderEmailPhoneDropContacts`.
   ```bash
   cd Backend/wms-api && dotnet ef database update --project Wms.Infrastructure --startup-project Wms.Api --connection "$(bash <carpeta de la capacitación>/cadena-capacitacion.sh)"
   ```
5. **Levantar el API 5296** con la misma entrada; `dotnet run` compila `develop` con la fusión. Se comprueba que `GET /stakeholders` responda con `email` y `phoneNumber`.
6. **Frontend a `develop`**, con `--no-ff`, y push. El 3016 lo toma con la recarga de `nuxt dev`. El túnel 3017 es un build aparte y no lo toma sin reconstruirlo.
   ```bash
   git -C Frontend/wms fetch origin
   git -C Frontend/wms merge --no-ff origin/ac/destinatarios-y-alta-terceros -m "merge: destinatarios del cobro y de «Facturar», y alta de terceros con rol y contacto en develop (DEC-097, DEC-081)"
   git -C Frontend/wms push origin develop
   ```

**Cómo se ejecutó (2026-12-03):**
- **Paso 1:** `stakeholder_contacts_info` tenía 0 filas.
- **Paso 2:** BE `7dbffddf`.
- **Paso 3:** el ambiente de capacitación estaba apagado (5296, 3016 y 3017 sin escuchar), así que no hubo que detener nada.
- **Paso 4:** aplicó solo `StakeholderEmailPhoneDropContacts`; la tabla ya no existe y `stakeholders` tiene `email` y `phone_number`.
- **Paso 5:** el 5296 se levantó con `develop`, arrancó sin errores y publica `email`, `phoneNumber` y `roleCodes`, sin rutas de contactos. No se pudo llamar a `GET /stakeholder` con sesión: la contraseña de arranque del administrador ya no es la vigente. Se detuvo de nuevo para dejar el ambiente como estaba.
- **Paso 6:** FE `d2b4f42`.
- Las dos fusiones tienen el mismo árbol que la rama. Al volver a usar la capacitación, se levantan el 5296 y el 3016, y se reconstruye el túnel 3017 si se necesita.

**Para M25 (staging y producción):** la migración borra `stakeholder_contacts_info`. Antes de aplicarla, contar sus filas en cada base. Si hay filas, decidir con el usuario si se pasa el primer correo o teléfono al tercero antes de borrarla; el plan no lo hace.

---

## 6. Preguntas y respuestas del usuario (2026-12-03)

| # | Pregunta | Respuesta | Dónde |
| --- | --- | --- | --- |
| P1 | ¿Los datos del conductor elegido se pueden corregir en el cobro y en «Facturar»? | Como propone el plan: no, se ven solo lectura; para otros datos, «Persona no registrada» | D3 |
| P2 | ¿Correo y teléfono van como dos datos del tercero o como un contacto de la lista «Contactos»? | «Datos del tercero, la lista de contactos no es necesario, eliminar esa entidad y en el frontend» | D7, D8 |
| P2 bis | ¿Dónde se piden correo y teléfono, y cuándo el rol? | En toda alta de tercero de la app; el rol solo sin contexto («cuando se va a crear una transportadora, o un cliente» no se muestra) | D6, D8 |
| P3 | ¿Una factura de almacenamiento se puede facturar a una persona no registrada o a consumidor final? | Como propone el plan: no, solo a un tercero registrado | D9 |
| P4 | Si «Facturar» va a una persona no registrada, ¿se quitan las retenciones del borrador? | Como propone el plan: no se tocan; el usuario las ajusta si hace falta | D9 |
| P5 | (BE-2) D6 decía «como hoy» para el rol repetido, pero el alta rápida respondía 409. ¿Error o tercero? | «Elegirlo sin error»: 200 con el tercero y `DuplicateRole`; se llenan el correo y el teléfono vacíos | D6, §2 |
| P6 | (BE-2) En la importación, un documento que ya existe y trae correo o teléfono: ¿se llenan o se ignoran? | «Llenar solo los vacíos»; la fila lo dice y cuenta como actualizada | D7, D8 |
| P7 | (BE-2) Reglas propuestas por el ejecutor: en la edición, ausente no cambia y vacío borra; `roleCode` y `roleCodes` juntos → 400 | Aprobadas | D7, §2 |
| P8 | (BE-2) La búsqueda libre de terceros pasa al correo y el teléfono del tercero | Aprobada | D7 |
| P9 | (FE-3) El borrador de «Facturar» trae la persona no registrada sin el tipo de documento. ¿Cómo abre «Persona no registrada»? | Opción 1, «Tipo solo si se edita»: abre con el nombre y el número y el tipo vacío. Sin cambios envía `recipient: null` y la persona queda como está; si cambia el nombre o el número, el tipo es obligatorio. Sin cambio en el backend | D9 |
