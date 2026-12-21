# QA de f05 (I-1) — respuestas del API local

Local, API de la rama en `http://localhost:5281`, base `wmsdb`, 2026-12-21. Datos inventados (placas QAF501 a QAF512, números `IMP-QA-…`, documentos `CP-F05-…`).

## QA12-F05-001 · `GET foreign-trade/imports/{id}` de 2026BA00056 tras agregar dos y quitar uno

`releaseNumbers` = `[{ number: "IMP-QA-001" }]`, `nationalizedSwitch` = false, `canEditReleaseNumbers` = true, `nationalizationStatus` = `NotNationalized`; producto Arroz con `receivedQuantity` 100 y su estado `NotNationalized`.

## QA12-F05-005 · número del bloque de 2026BA00057 (A) en 2026BA00058 (B)

- `POST imports/{A}/release-numbers` `{"number":"IMP-QA-005"}` → 200.
- `POST imports/{B}/release-numbers` `{"number":"imp-qa-005 "}` → 409 «El número de levante imp-qa-005 ya está en el depósito 2026BA00057.»
- `POST imports/{B}/releases` con `releaseNumber` `IMP-QA-005` → 409 «El número de levante IMP-QA-005 ya está en el depósito 2026BA00057.»

## QA12-F05-007 · búsqueda por número del bloque (parte del API)

`GET reports/inventory?releaseNumber=IMP-QA-005` encuentra 2026BA00057; la fila lista `IMP-QA-L06, IMP-QA-005, IMP-QA-006`, y los del bloque van sin aceptación, fecha ni cantidad. La pantalla y el Excel del Inventario se repiten en I-2.

## QA12-F05-008 · permisos del interruptor

`PUT imports/{id}/nationalized` con Facturación, Bodega y Báscula → 403. Admin: `GET` → 200 con `canEditReleaseNumbers` = true.

## QA12-F05-009 y 012 · interruptor en 2026BA00058 (levante parcial IMP-QA-B50 de 50)

Encendido: el encabezado dice «Nacionalizado» y la etapa sigue en «Levantes parciales» al 50 %. Apagado: vuelve a «Sin nacionalizar».

## QA12-F05-010 · levantes hasta el 100 % en 2026BA00059 (recibido 100)

- `POST imports/{id}/releases` IMP-QA-010A, 60 → 200; `nationalizationStatus` = `NotNationalized`, avance 60 %.
- IMP-QA-010B, 40 → 200; `Nationalized`, avance 100 %.

## QA12-F05-011 · dos valores

- `GET foreign-trade/releases?nationalizationStatus=Partial` → 400 «El valor «Partial» no es válido para nationalizationStatus.»
- `…=Nationalized` → 5 filas, todas `Nationalized`; `…=NotNationalized` → 16 filas, todas `NotNationalized`.
- `GET deposit-sheets/2026BA00059` → `customsStatus` = `NotNationalized`.
- Base: `import_warehouse_storages.status` solo tiene `Nacionalizado` (5) y `SinNacionalizar` (56).

## QA12-F05-013 · salidas limitadas por los levantes con el interruptor activo (2026BA00058)

- Salida de 60 → 409 «Arroz del depósito 2026BA00058: nacionalizado disponible 50, pidió 60.»
- Salida de 50 → aceptada como borrador 2026SM00039, luego anulada con `POST exits/{id}/cancel`.

## QA12-F05-014 · aviso «Depósito nacionalizado»

- Por el interruptor (2026BA00058) y por levantes hasta el 100 % (2026BA00059): «El depósito … quedó nacionalizado: reimprima la etiqueta.»
- Le llega a los usuarios con rol Báscula (`bascula`, `qa_f04_basc`) y no a los de CE.

## QA12-F05-015 · aviso «Depósito sin nacionalizar»

- Interruptor apagado en 2026BA00058: «El depósito 2026BA00058 quedó sin nacionalizar: reimprima la etiqueta.»
- Retiro de IMP-QA-010B en 2026BA00059 (`POST imports/{id}/releases/{releaseId}/withdraw`): «El depósito 2026BA00059 quedó sin nacionalizar tras retirar el levante IMP-QA-010B: reimprima la etiqueta.» Queda en `NotNationalized` con 60.
- Les llega a los de Báscula y a los de CE (`c_exterior`, `qa_f04_ce`, `multirol`).

## QA12-F05-016 · roles del aviso en Administración › Notificaciones

- `GET administration/notification-types`: «Depósito nacionalizado» con `["Scale"]`; «Depósito sin nacionalizar» con `["Scale","ForeignTrade"]`.
- Dejarlo sin roles → 400 «Depósito nacionalizado: elija al menos un rol.»
- Cambiar Báscula por CE (`["ForeignTrade"]`) y nacionalizar 2026BA00059 con el interruptor: el aviso llega solo a `c_exterior`, `multirol` y `qa_f04_ce`, no a Báscula.
- Se restauró `["Scale"]` y se apagó el interruptor.

## QA12-F05-042 · sincronización al arrancar (D14)

- Primer arranque de la rama: «DepositCustomsStatusStartupSync: 4 depósitos de importación con el estado aduanero corregido.»
- Con 2026BA00003 (parcial 5/17) puesto a mano en `Nacionalizado` y el API reiniciado: «1 depósitos …». Vuelve a `SinNacionalizar`, sin auditoría (`audit_logs` sigue en 5290) y sin avisos (`notifications` sigue en 760).
- Un segundo arranque: «0 depósitos». La pantalla del depósito muestra «Sin nacionalizar».

## QA12-F05-030 · PATIO-V en la base, el API y al borrar

- `warehouse_locations` `f04b0001-…` = `PATIO-V`/`PATIO-V`. `formula_types` `5b99753a-…` = «Descargada o en PATIO-V».
- No queda ninguna ubicación ni fórmula con «sobre … vehículo».
- `GET warehouse/system-location`, `warehouse/locations`, `deposit-sheets/2026BA00062` y `reports/inventory` dicen `PATIO-V`, y ninguno dice «sobre el vehículo» ni «sobre vehículo».
- `DELETE warehouse/locations/{sistema}` (Admin y Facturación) → 409 «La ubicación «PATIO-V» es del sistema: no se borra ni se desactiva.»
- La pantalla, el PDF y el Excel del Inventario se repiten en I-2.

## QA12-F05-031 · «sobre el vehículo»

- Ninguna respuesta del API de arriba lo trae.
- Las guardias de BE-4 (`OnVehicleTextGuardTests`) y FE-4 (`source-guards.spec.ts`) están en verde.
- La pantalla y los exportes del Inventario se repiten en I-2.

## QA12-F05-032 · «Descargada o en PATIO-V» en el cálculo

- `POST billing/formula-preview` con `UNLOADED_OR_ON_VEHICLE`, 0,3 %, $ 168.000 por camión, valor $ 50.000.000 y dos camiones (uno con la marca):
  - con el nombre `PATIO-Q`: importe 243.000, total 289.170, «Se cobró 0,3 % del valor de la mercancía de 1 camión descargado y $ 168.000 por 1 camión en PATIO-Q.»;
  - de vuelta en `PATIO-V`: el mismo importe y total, «… por 1 camión en PATIO-V.»
- **Sin factura de período en local:**
  - 2026BA00062 (QAF508, Cliente A QA I07, camión con la marca) toma la regla «Fijo» del acuerdo, que va por tipo de mercancía y gana sobre la de «Descargada o en …» por modalidad. «¿Cómo se calculó?» muestra «Fijo».
  - El importe de un período con esta fórmula lo cubren `StorageFormulasBillingTests` (filtro BE-4, en verde).
- **Prueba descartada:** para la prueba se cerró por SQL la regla «Fijo» (`valid_until`), sin efecto en el borrador ya calculado. Se devolvió a `null` enseguida y no se facturó nada.

## QA12-F05-034 · permisos y errores de la ubicación del sistema

- Facturación renombró `PATIO-V` → `PATIO-Q` desde Administración › Ubicaciones (200).
- En el modal, código `A-01` → 409 «Ya existe una ubicación con el código 'A-01'.», mostrado dentro del modal.
- `PATCH` de la del sistema con `isAvailable: false` (Facturación) → 409 «La ubicación «PATIO-V» es del sistema: no se borra ni se desactiva.»
- `PATCH` de `A-01` con `code: "A-01X"` (Facturación) → 400 «El código de una ubicación no se cambia.»
- `PATCH` de la del sistema por Bodega → 403. No cambió nada: `A-01` y `PATIO-V` siguen como estaban.
- El 400 no sale desde el modal: el formulario no manda el código de una ubicación normal y limita código y nombre a 30 y 100 (el backend, a 50 y 200).

## QA12-F05-033 · renombrar a PATIO-Q y volver

Con `PATIO-Q`:

- `GET warehouse/receptions/{id}` de QAF508: `warehouseLocationCode` `PATIO-Q`, `warehouseLocationIsSystem` true, `staysOnVehicle` true.
- `GET deposit-sheets/2026BA00062`: `PATIO-Q`.
- Plantilla de acuerdos, punto 3 de «Instrucciones»: «3. Las fórmulas «Descargada o en PATIO-Q», …».
- `parameter_schema` de la fórmula: «Tarifa por vehículo (mercancía en PATIO-Q)».

Se volvió a `PATIO-V` (código y nombre) y la fórmula volvió a «Descargada o en PATIO-V».

## QA12-F05-035 · plantilla con el alias y con el nombre vigente

`POST rates/agreements/import/preview` con una fila nueva en «Modelos»:

- «Descargada o sobre vehículo» → la lee como «Descargada o en PATIO-V»: «La fórmula «Descargada o en PATIO-V» no se llena en esta hoja: cree el modelo en Tarifas y acuerdos › Modelos de tarifa.»
- «Descargada o en PATIO-V» → el mismo mensaje.
- Control con «Descargada o en PATIO-Z» → «La fórmula «Descargada o en PATIO-Z» no existe.»

Así, las dos se aceptan como la fórmula, igual que `SystemLocationRenameTests.AgreementTemplate_AcceptsCurrentNameAliasAndCode`. Ninguna importación se confirmó.

## QA12-F05-036 · ubicaciones del legacy (simulación, `dryRun` true)

- `POST administration/legacy-import/Locations` con dos bodegas sin sección (7 columnas): `PATIO-V` (id 9901) y `SOBRE-VEHICULO` (id 9902).
- Resultado: 1 creada y 1 con error: «Fila 2: el código «PATIO-V» es de la ubicación del sistema «PATIO-V»: la fila no se importa.»
- Una fila de sección con nombre `PATIO-V` arma el código «{bodega}-PATIO-V» y entra como una ubicación más.
- La carga del legacy no tiene pantalla en el frontend: solo hay evidencia de la API.
