# Informe de QA de f05 «Inventario y levantes» (sprint 12)

- **Fecha:** 2026-12-21.
- **Plan:** [`plan-cerrado-s12-f05-inventario-levantes-2026-12-21.md`](plan-cerrado-s12-f05-inventario-levantes-2026-12-21.md), §7 (casos) y fases I-1 e I-2 de §9.
- **Ramas:** `s12/f05-inventario-levantes` en los dos repos.
  - **BE:** sin cambios en I-1 ni en I-2: `e9331959`.
  - **FE:** `21c1d02e` (I-1) → `f210b648` (I-2).
  - **`develop`:** sin commits nuevos (BE `82b70eb5`, FE `3e625799`, ya incluidos). Nada que fusionar.
- **Entorno:** API local en el puerto 5281, frontend en 3000, base `wmsdb` con las tres migraciones de f05. Usuarios de prueba locales por rol; datos inventados.
- **Anchos:** 1440 px y 375 px.
- **Evidencias:** en [`evidencias/`](evidencias/). Las respuestas del API están en [`qa12-f05-i1-api.md`](evidencias/qa12-f05-i1-api.md) (I-1) y [`qa12-f05-i2-api.md`](evidencias/qa12-f05-i2-api.md) (I-2).

## 1. Resumen

| Resultado | Casos |
| --- | --- |
| **PASA** | 42 de 42. El 032 pasa con la reserva que anotó I-1 (§2) |
| FALLA | 0 |
| BLOQUEADO | 0 |

- **I-2 conecta Reportes › Inventario con el API real:** la lista (C12-F05-08), la fila abierta (C12-F05-09), el exporte aduanero (C12-F05-10) y el PDF (C12-F05-11). Ya no queda ningún `pendingIntegration()` en f05.
- **Excel general:** usa la lista `locations` que BE-3 sumó a cada fila. Ahora cada ubicación sale con su cantidad: «A-01: 60 · A-03: 30».
- **Compuertas:** todas en verde (§3). La ubicación del sistema queda en `PATIO-V`/`PATIO-V`.

## 2. Los 42 casos

En la columna «Fase», «I-1» indica que el caso ya quedó en PASA en I-1, con su evidencia, y que I-2 no lo repite, salvo lo que se indica.

| Caso | Fase | Resultado | Qué se vio | Evidencia |
| --- | --- | --- | --- | --- |
| QA12-F05-001 | I-1 | PASA | Dos números en el bloque, se quita uno; contador 1; el prefijo se repone | `qa12-f05-001-002-bloque-numeros.jpg` |
| QA12-F05-002 | I-1 | PASA | Los saldos no cambian; sin rótulo | `qa12-f05-001-002-bloque-numeros.jpg` |
| QA12-F05-003 | I-1 | PASA | Sugiere y no llena solo | `qa12-f05-003-sugerencia.jpg` |
| QA12-F05-004 | I-1 | PASA | El número sale del bloque al usarlo; retirarlo no lo devuelve | `qa12-f05-004-*.jpg` |
| QA12-F05-005 | I-1 | PASA (API) | 409 con el número en el bloque y en un levante de otro depósito | `qa12-f05-i1-api.md` |
| QA12-F05-006 | I-1 | PASA | Etiquetas V2 y legacy de 2026BA00057 y 2026BA00061 | `qa12-f05-006-*.pdf` |
| QA12-F05-007 | I-1 e I-2 | PASA | **I-1:** el filtro del API, la fila y el PDF general traen los números del bloque. **I-2:** también la fila y la fila abierta del Inventario (IMP-QA-059D, con «—» en aceptación y fecha), el filtro Levantes de la pantalla y el Excel general (IMP-QA-010A, IMP-QA-059C e IMP-QA-059D) | `qa12-f05-007-026-fila-abierta-2026BA00059.jpg`, `qa12-f05-020-filtro-levantes.jpg` |
| QA12-F05-008 | I-1 | PASA | CE y Admin ven el interruptor; los demás reciben 403 | `qa12-f05-008-admin-ve-interruptor.jpg` |
| QA12-F05-009 | I-1 | PASA | Encender da «Nacionalizado»; apagar, «Sin nacionalizar» | `qa12-f05-009-*.jpg` |
| QA12-F05-010 | I-1 | PASA | 60 → «Sin nacionalizar»; 60 + 40 → «Nacionalizado» | `qa12-f05-i1-api.md` |
| QA12-F05-011 | I-1 e I-2 | PASA | **I-1:** Levantes, ficha y base con dos valores. **I-2, Inventario:** el filtro Estado tiene solo «Nacionalizado» y «Sin nacionalizar»; `customsStatus=Partial` → 400 | `qa12-f05-011-filtro-estado-dos-valores.png`, `qa12-f05-020-011-filtro-estado-nacionalizado.jpg`, `qa12-f05-i2-api.md` |
| QA12-F05-012 | I-1 | PASA | Interruptor activo; la etapa sale «Levantes parciales» al 50 % | `qa12-f05-009-012-interruptor-activo.jpg` |
| QA12-F05-013 | I-1 | PASA (API) | Salida de 60 → 409 con nacionalizado 50 | `qa12-f05-i1-api.md` |
| QA12-F05-014 | I-1 | PASA | «Depósito nacionalizado» llega solo a Báscula | `qa12-f05-i1-api.md` |
| QA12-F05-015 | I-1 | PASA | «Depósito sin nacionalizar» llega a Báscula y a CE, con el levante | `qa12-f05-i1-api.md` |
| QA12-F05-016 | I-1 | PASA (API) | Los dos tipos de aviso; sin roles → 400; se restauró Báscula | `qa12-f05-i1-api.md` |
| QA12-F05-017 | I-2 | PASA | Una sola entrada «Inventario» en Reportes para Admin, Bodega, CE y Facturación (`menu-model.ts:156`). Bodega ya no tiene «Inventario» en su grupo. Báscula no la ve y en `/reports/inventory` recibe «Acceso denegado». Los cuatro roles ven los mismos 89 productos · 74 depósitos. `/warehouse/inventory`, `/reports/general-inventory` y `/reports/nationalized-inventory` → «Página no encontrada» | `qa12-f05-017-menu-bodega.jpg`, `qa12-f05-017-024-ce-sin-acciones.jpg`, `qa12-f05-017-bascula-sin-inventario.jpg` |
| QA12-F05-018 | I-2 | PASA | «Escanear etiqueta» lleva a `/escanear` (la cámara está bloqueada en el navegador de la QA). El panel trae Ubicación, Capacidad, Disponible Sí/No y «Sistema» en PATIO-V. «Ver contenido» lo tienen Admin y Bodega; CE y Facturación no | `qa12-f05-018-*.jpg` |
| QA12-F05-019 | I-2 | PASA | Con el filtro Importador = «Cliente QA DC Calculo», Admin descargó los seis exportes desde la pantalla. El Excel lleva en la fila 2 «Solo con saldo · Importador: …», con 15 productos. Por API, los cuatro roles reciben los seis exportes con el filtro y el mismo resultado; Báscula recibe 403. El menú muestra «Con los filtros aplicados: …» | `qa12-f05-019-menu-exportar-con-filtro.jpg`, `qa12-f05-041-exportar-facturacion.jpg`, `qa12-f05-i2-api.md` |
| QA12-F05-020 | I-2 | PASA | Depósito, Producto, Estado, Levantes y Ubicación filtran en el servidor; por ejemplo, `customsStatus=Nationalized&warehouseLocationIds=<A-03>&product=arroz`. El filtro de Ubicación encuentra 2026BA00059 por su posición en A-03, aunque su principal es A-01. Sin búsqueda general en escritorio | `qa12-f05-020-*.jpg` |
| QA12-F05-021 | I-2 | PASA | Los filtros del popup se aplican al elegir. Con modalidad, importador y los dos rangos de fecha, el botón llega a «Filtros (4)»; «Limpiar filtros» lo vacía | `qa12-f05-021-*.jpg` |
| QA12-F05-022 | I-2 | PASA | Abre con «Solo con saldo». Sin él aparecen 2026BA00028 y 00022 con saldo 0. «Por ubicar» deja solo lo que falta ubicar (con 2026BA0005: 16 → 13) | `qa12-f05-022-*.jpg` |
| QA12-F05-023 | I-2 | PASA | Fila de importación: depósito, producto con «Sacos · Ingreso 26/11/2026», estado, Levantes «+1», saldo, peso y «533 por ubicar»; 2026BA00059 lleva «A-01 +1» y «10 por ubicar». En exportación (2026EXP00017, «Cajas · Ingreso 21/12/2026»), el estado sale «—» | `qa12-f05-023-*.jpg`, `qa12-f05-022-023-abre-con-saldo-admin.jpg` |
| QA12-F05-024 | I-2 | PASA | El ⋮ lo tienen solo Admin y Bodega; CE y Facturación no tienen columna de acciones. Como Bodega, «Ubicaciones» abre el diálogo del producto (A-01 4, A-03 1, con Mover y Liberar) y «Registrar novedad» abre el formulario con el producto; se canceló sin guardar | `qa12-f05-024-*.jpg`, `qa12-f05-017-024-ce-sin-acciones.jpg` |
| QA12-F05-025 | I-2 | PASA | Los totales del pie son los del filtro completo: 10.014 y 969.565 kg con 89 productos · 74 depósitos en 4 páginas; 533 y 96.030 kg con un solo depósito. La barra muestra «n productos · n depósitos» | `qa12-f05-023-025-tabla-admin-1440.jpg`, `qa12-f05-023-026-fila-abierta-tres-movimientos-2026BA00013.jpg` |
| QA12-F05-026 | I-2 | PASA | 2026BA00059: franja de cantidades con los dos pesos; «Dónde está» con A-01 60, A-03 30 y «Por ubicar» 10; tres levantes, el del bloque con «—». 2026BA00013: tres movimientos | `qa12-f05-007-026-fila-abierta-2026BA00059.jpg`, `qa12-f05-023-026-fila-abierta-tres-movimientos-2026BA00013.jpg` |
| QA12-F05-027 | I-2 | PASA | «Ver todos» abre `/reports/warehouse-movements?deposito=2026BA00059` | `qa12-f05-027-ver-todos-movimientos.jpg` |
| QA12-F05-028 | I-2 | PASA | A 375 px: tarjetas con estado, levantes, saldo, peso y ubicación. Un solo buscador (2026BA00059 → 1 producto). «Ver detalle» abre en la tarjeta el mismo detalle, con «Ubicaciones» y «Registrar novedad» para Admin. «Más filtros» abre el popup; «Exportar» abre el menú de tres grupos; «Escanear etiqueta» y «Ubicaciones» están arriba. Sin desplazamiento a lo ancho | `qa12-f05-028-*.jpg` |
| QA12-F05-029 | I-2 | PASA | Cumple con `#artboard-Inventario`, `-InventarioExportar`, `-InventarioUbicaciones`, `-InventarioMovil` y `-LevantesCE` (versión servida `1797853010-452c`). Los desvíos ya anotados no son defectos (§4) | `qa12-f05-023-025-tabla-admin-1440.jpg`, `qa12-f05-019-menu-exportar-con-filtro.jpg`, `qa12-f05-018-panel-ubicaciones-admin.jpg`, `qa12-f05-028-*.jpg`, `qa12-f05-029-levantes-ce-2026BA00059.jpg` |
| QA12-F05-030 | I-1 e I-2 | PASA | **I-1:** base, API y borrado (409). **I-2:** PATIO-V en la columna, el panel y los exportes (PDF general y no nacionalizado) | `qa12-f05-018-panel-ubicaciones-admin.jpg`, `qa12-f05-i2-api.md` |
| QA12-F05-031 | I-1 e I-2 | PASA | **I-1:** API y guardias. **I-2:** ni la pantalla ni los tres PDF dicen «sobre el vehículo» | `qa12-f05-i2-api.md` |
| QA12-F05-032 | I-1 | PASA con reserva | El simulador da 243.000 / 289.170 con PATIO-Q y con PATIO-V. No hay en local un depósito cuya tarifa resuelva a esta fórmula; el período facturado lo cubre `StorageFormulasBillingTests` | `qa12-f05-i1-api.md` |
| QA12-F05-033 | I-1 e I-2 | PASA | **I-1:** guía, CE, recepción, ficha y plantilla. **I-2, Inventario:** Facturación renombra a PATIO-Q y la columna, el panel, el exporte aduanero y los PDF dicen PATIO-Q. Se volvió a PATIO-V/PATIO-V y quedó así | `qa12-f05-033-panel-patio-q.jpg`, `qa12-f05-i2-api.md` |
| QA12-F05-034 | I-1 | PASA | El 409 de código repetido sale en el modal; desactivar y borrar → 409; Bodega → 403 | `qa12-f05-034-modal-409-codigo-repetido.jpg` |
| QA12-F05-035 | I-1 | PASA | La plantilla reconoce el alias y el nombre vigente | `qa12-f05-035-plantilla-alias-reconocido.jpg` |
| QA12-F05-036 | I-1 | PASA (API) | La fila del legacy con `PATIO-V` se rechaza con el mensaje de D35 | `qa12-f05-i1-api.md` |
| QA12-F05-037 | I-2 | PASA | El nacionalizado trae solo los 4 depósitos «Nacionalizado» de importación con saldo (2026BA00059, 00021, 00013 y 00002), en PDF y en Excel | `qa12-f05-i2-api.md` |
| QA12-F05-038 | I-2 | PASA | El no nacionalizado trae 48 depósitos «Sin nacionalizar». Ningún depósito sale en los dos; con el filtro de importador, 2026BA00059 no aparece en el no nacionalizado | `qa12-f05-i2-api.md` |
| QA12-F05-039 | I-2 | PASA | Por depósito: CPI, intermediario e importador. Por mercancía: embalaje, fecha de ingreso, manifiesto, ingreso, existencia, nacionalizado o sin nacionalizar y cada ubicación con su cantidad, más «Por ubicar». Total por depósito y totales; firmas «Jefe de Bodega» y «Recibí conforme» en el PDF y en el Excel; encabezado y pie del cliente | `qa12-f05-i2-api.md` |
| QA12-F05-040 | I-2 | PASA | El PDF general lleva cada ubicación con su cantidad («A-03: 1 / A-01: 4», «PATIO-V: 10», «Por ubicar: n»). El Excel general, «A-01: 60 · A-03: 30» en la columna Ubicación, además de «Por ubicar» | `qa12-f05-i2-api.md` |
| QA12-F05-041 | I-2 | PASA | Bodega y Facturación descargan el nacionalizado (Facturación también desde la pantalla). Las cuatro rutas viejas del API → 404 | `qa12-f05-041-exportar-facturacion.jpg`, `qa12-f05-i2-api.md` |
| QA12-F05-042 | I-1 | PASA | 2026BA00003, puesto a mano en «Nacionalizado», vuelve a «Sin nacionalizar» al arrancar, sin auditoría ni avisos | `qa12-f05-042-2026BA00003-sin-nacionalizar.jpg` |

**Trampa 4 de FE-2:** Bodega no recibe 403 en los catálogos del popup. Importador, agencia y transportadora responden 200 para los cuatro roles (`qa12-f05-i2-api.md`).

## 3. Pruebas y compuertas (sobre el código final, FE `f210b648`, BE `e9331959`)

| Compuerta | Antes | Después |
| --- | --- | --- |
| `dotnet build Wms.sln` | 0 errores (I-1) | 0 errores |
| `Wms.Tests`, filtro BE-1 | 254 (I-1) | 254, en verde |
| `Wms.IntegrationTests`, filtro BE-1 | 697 (I-1) | 697, en verde |
| `Wms.Tests`, filtro BE-2 | 302 (I-1) | 302, en verde |
| `Wms.IntegrationTests`, filtro BE-2 | 88 (I-1) | 88, en verde |
| `Wms.Tests`, filtro BE-3 | 273 (BE-3) | 273, en verde |
| `Wms.IntegrationTests`, filtro BE-3 | 79 (BE-3) | 79, en verde |
| `Wms.Tests`, filtro BE-4 | 736 (I-1) | 736, en verde |
| `Wms.IntegrationTests`, filtro BE-4 | 209 (I-1) | 209, en verde |
| Vitest, filtro FE-1 | 55 / 407 (I-1) | 55 / 407, en verde |
| Vitest, filtro FE-2 y FE-3 | 25 / 133 | 26 / 138, en verde (entra `test/unit/reports/inventory-report-source.spec.ts`) |
| Vitest, filtro FE-4 (más `test/components/administration`) | 100 / 710 (I-1) | 100 / 710, en verde |
| `yarn test` completo | 306 / 2240 (FE-4) | 307 / 2245, en verde |
| `yarn typecheck` | 0 errores | 0 errores |
| `yarn lint` de los 8 archivos tocados | — | 0 errores |
| `yarn build` | sin errores | sin errores |

- **Backend:** I-2 no lo cambia. Los filtros se corrieron otra vez sobre `e9331959`.
- **BE-3:** su cifra «antes» es la de su propio cierre, porque I-1 no corrió su filtro.
- **Guardias del frontend** (`test/unit/guards`): en verde, dentro de los filtros.

### Pruebas que ya fallaban antes de f05 (§0 del plan)

Ninguna falló en esta corrida.

- **`InvoicePaymentsTests.M7_*`** (las dos) y **`ExitCustomerRequiredTests`:** entran en el filtro BE-1 de integración (por «Billing» y por «Exit») y pasaron.
- **Las dos de `mocks.spec.ts`:** ya no existen. FE-2 borró ese archivo, que solo probaba el Inventario nacionalizado (D23).

### Pruebas intermitentes preexistentes

No se corrigen en f05.

- **`ReleaseDepositsEndpointTests.QA2_F05_031_Summary…` y `ReleaseNumbersTests.OtherRoles_Return403(Scale)`:**
  - siembran con `F05ReleaseScenario.ConfirmedImportAsync` → `BillingScenario.InitiateConfirmableDepositAsync`, que da a cada depósito una placa `OperationalData.RandomPlate("QF")`;
  - la placa tiene 6 cifras, 900.000 valores posibles, y choca con el índice único `idx_vehicle_plate` en la base compartida de la colección;
  - la prueba que siembra la placa repetida falla, y al repetirla sola pasa;
  - la causa es la infraestructura de pruebas de 2026-10 (`c1c0b391`), no f05;
  - arreglo propuesto: que `RandomPlate` sea único por proceso.
- **`EntryLogListTests.List_FiltersAndSortsInTheServer` (Logística):** es anterior a f05 y choca de la misma forma, con 5 cifras aleatorias en la placa.

En la corrida de I-2, ninguna de las tres falló: los ocho filtros de BE salieron en verde a la primera.

## 4. Diseño aprobado y lista de revisión

**Lienzo:** «Sprint 12 · Rediseños de la fase 2», versión servida `1797853010-452c` (no `1797721068-d003`), página «2.5 Inventario». Se leyó y no se editó.

| Artboard | Resultado |
| --- | --- |
| `#artboard-Inventario` | Barra con «Solo con saldo», «Por ubicar», «Filtros» y el conteo a la izquierda, y «Escanear etiqueta», «Ubicaciones» y «Exportar» a la derecha. Columnas, filtros de columna, fila con «+n» y «n por ubicar», ⋮, fila abierta con cantidades, «Dónde está», Levantes y «Últimos movimientos» con «Ver todos», pie de totales y paginador: cumple |
| `#artboard-InventarioExportar` | Tres grupos con PDF («con firmas» en los aduaneros) y Excel, y el pie «Con los filtros aplicados: …»: cumple |
| `#artboard-InventarioUbicaciones` | Ubicación con pasillo, estante y nivel, Capacidad, Disponible, «Sistema» en PATIO-V y acciones: cumple |
| `#artboard-InventarioMovil` | Título con «Exportar», «Escanear etiqueta» y «Ubicaciones», buscador, «Más filtros», «Solo con saldo», «Por ubicar», conteo, tarjetas y «Ver detalle» / «Ocultar detalle» con las acciones: cumple |
| `#artboard-LevantesCE` | «Etapa 5 · Levantes», «Números de levante» con fichas, prefijo, «Agregar» e interruptor «Nacionalizado», franja de ingreso, nacionalizado y saldo, y la tabla por mercancía con «Ingreso», «Nacionalizado» y «Saldo»: cumple |

**Desvíos ya anotados en FE-2 y FE-3, que no son defectos:**

- Las fechas van en el popup «Filtros» (D4).
- «Disponible» muestra Sí/No (D27).
- «Últimos movimientos» tiene 4 columnas (Tipo, Cantidad, Fecha y Referencia, de C12-F05-09), no las 7 del lienzo.

**Detalle menor:** en el lienzo, la primera columna de la tabla lleva el rótulo «Expandir», oculto, para lectores de pantalla; en la app, ese encabezado está vacío. Los botones de cada fila sí tienen nombre («Expandir» / «Contraer»).

**Lista de `patrones-de-interfaz.md` §3**, otra vez, con datos reales, en las pantallas de §2.7 del plan:

- **Reportes › Inventario (escritorio):**
  - 1 cumple (sin tarjetas; título, botones y popup en la barra);
  - 2 cumple, con D4 y D24 (filtros en la columna; fechas y terceros en el popup);
  - 3 cumple;
  - 4 cumple (producto con embalaje e ingreso; ubicación con «+n» y «por ubicar»);
  - 5 no aplica;
  - 6 cumple (dos estados, con el tono de la app);
  - 6 bis cumple (depósito descendente, con la flecha);
  - 7 cumple, con D25 (⋮ con dos acciones);
  - 8 cumple (⋮ y «Ver contenido» solo para Admin y Bodega);
  - 9 y 10 cumplen;
  - 11 cumple (panel de ubicaciones en un drawer);
  - 12 cumple (fila abierta con bloques y su total);
  - 13 cumple (franja de cantidades);
  - 14 a 21 no aplican;
  - 22 cumple (un nivel en el menú; números es-CO; PDF con el encabezado y el pie del cliente);
  - 23 cumple, salvo los desvíos anotados;
  - 24 cumple (guardias en verde);
  - 25: ver «Inventario (móvil)».
- **Inventario › Exportar y › Ubicaciones:** 7, 8 y 10 cumplen (exportar no navega ni borra filtros); 11 cumple (PI-12); 17 cumple (PI-20: el pie del menú en una línea, sin códigos internos); 22 cumple (PI-30); el resto no aplica.
- **Inventario (móvil):** 2 cumple (un solo buscador, la excepción de §2.7); 25 cumple (tarjetas con el papel de cada columna y acciones con texto de 44 px; sin desplazamiento a lo ancho a 375 px).
- **CE › depósito › Levantes, CE (listas y encabezado), Administración › Ubicaciones y los textos de Tarifas, Facturación y Bodega:** I-2 no las cambia. Su lista es la de FE-1 y FE-4 (§14 del plan) y se volvió a ver con datos reales en I-1 y en esta QA (`qa12-f05-029-levantes-ce-2026BA00059.jpg`, `qa12-f05-033-*`): cumple.

## 5. Observaciones para el usuario

1. **«Cantidad ingresada» en Levantes y en su Excel.** Por D1, la columna muestra ahora lo recibido, pero conserva el rótulo. Decide el usuario si se renombra, por ejemplo a «Cantidad recibida».
2. **Título del 409 de la ubicación del sistema.** Los 409 llegan con el título genérico «Recurso duplicado.», aunque el modal muestra la descripción correcta («La ubicación «PATIO-V» es del sistema: no se borra ni se desactiva.» o «Ya existe una ubicación con el código …»). Viene de I-1.
3. **El 400 de D31 no se alcanza desde el modal.** Ese 400 rechaza cambiar el código de una ubicación normal, pero el formulario no manda el código de una ubicación normal y limita código y nombre a 30 y 100 caracteres (el backend, a 50 y 200). Viene de I-1.
4. **Más mercancía ubicada que saldo en tres productos de prueba:** 2026INSP00001 (saldo 0, ubicado 10), 2026EXP00017 (saldo 5, 13 en PATIO-V) y la Cebolla de 2026BA00002 (saldo 1, ubicado 3). El Inventario muestra las posiciones tal como están guardadas, sin «por ubicar». Parece venir de salidas de QA anteriores que no liberaron posiciones; f05 no lo causa. Conviene revisarlo si aparece con datos reales.
5. **Orden por número de depósito.** El orden por omisión es el número de depósito descendente como texto, así que los prefijos quedan agrupados (INSP, IMP, EXP, BA). CE › Depósitos ordena igual. No es un defecto de f05.

## 6. Datos de QA que quedan en `wmsdb`

- **De I-1:** depósitos 2026BA00056 a 2026BA00062 (QAF501 a QAF506 y QAF508) y salida 2026SM00039 anulada.
- **De I-2, en 2026BA00059:**
  - levante IMP-QA-059C de 40 (aceptación ACE-QA-059C), con el que llega al 100 % y queda «Nacionalizado»;
  - número de bloque IMP-QA-059D;
  - 30 movidos de A-01 a A-03 y 10 liberados de A-01; queda A-01 60, A-03 30 y 10 por ubicar.
- **Ubicación del sistema:** `PATIO-V`/`PATIO-V`, con la fórmula «Descargada o en PATIO-V».
- Sin staging.

## 7. Adenda: ajuste de la QA, inventario agrupado por depósito (I-3)

> **Origen:** la observación del usuario en su QA local y el ajuste aprobado `ajuste-qa-s12-f05-inventario-agrupado-2026-12-21.md` (P1 = A y P2 = A). **Código final:** BE `249e35f4` (BE-5 `c48642e5` y una corrección de I-3) · FE `2e97d2ae` (FE-5 `c333f193` y una corrección de I-3). API en 5281 reiniciado con BE-5; frontend en 3000, como Admin.

### 7.1. Casos del ajuste

| ID | Resultado | Evidencia |
| --- | --- | --- |
| QA12-F05-043 | **PASA.** 2026BA00052: una fila de grupo con «4 productos», «Ingreso 21/12/2026», «Sin nacionalizar», 37202400000123, saldo 1.590, «—» de peso y «1.590 por ubicar»; debajo, Arroz, FRIJOL EN GRANO, Papa y Cebolla, sin depósito ni estado. Cuadra con el boceto. El API trae un solo grupo con `products` 4 y `currentStock` 1.590 | `qa12-f05-043-grupo-1440.jpg` |
| QA12-F05-044 | **PASA.** En 2026BA00003, «Lenteja QA I05» tiene los levantes del depósito y su celda queda vacía. «Arroz» no tiene ninguno, así que su conjunto es distinto y muestra «—». Se usaron datos existentes en vez de registrar un levante nuevo | `qa12-f05-044-levantes-propios.jpg` |
| QA12-F05-045 | **PASA.** Por Saldo y por Peso de ingreso no hay filas de grupo, y la fila es la de D25. El orden por peso daba 500 (defecto de BE-3); se corrigió en I-3 (§7.3) | `qa12-f05-045-orden-saldo.jpg`, `qa12-f05-045-orden-peso.jpg` |
| QA12-F05-046 | **PASA.** Con 10 por página, los depósitos 2026BA00051 (página 5) y 2026BA00017 (página 8) quedan partidos. La página 5 abre con «2026BA00051 (continúa)», «4 productos» y saldo 70, que son los del depósito completo (la página muestra 2 de sus 4 productos) | `qa12-f05-046-continua.jpg` |
| QA12-F05-047 | **PASA.** 2026BA00052 con Producto = «Papa»: «1 producto» y 320. Con «Por ubicar», el API devuelve el mismo grupo (1 producto, 320) | `qa12-f05-047-filtro-producto.jpg` |
| QA12-F05-048 | **PASA.** La fila de Papa se abre con cantidades, «Dónde está», levantes y movimientos. Su ⋮ trae «Ubicaciones» y «Registrar novedad». La fila de grupo no tiene flecha ni ⋮. «Mostrando 1 a 1 de 1 registros» y la fila de totales cuentan productos | `qa12-f05-048-fila-abierta-menu.jpg` |
| QA12-F05-049 | **PASA**, después de la corrección de I-3 (§7.3). A 375 px, cada depósito lleva un divisor con su número, su estado, «n productos · Ingreso · Saldo» y sus levantes, y debajo van sus tarjetas. Ordenado por Saldo (se ordena en el escritorio y se pasa a 375 px, porque las tarjetas no tienen «Ordenar por» desde FE-3), las tarjetas quedan como antes, sin divisores | `qa12-f05-049-divisor-375.jpg`, `qa12-f05-049-saldo-375.jpg` |
| QA12-F05-050 | **PASA.** <br>• `all=true`: 74 grupos para 74 depósitos y 89 productos. Con `withBalance=false`, en los 78 depósitos los subtotales (`products`, `currentStock`, `entryWeightKg` y `pendingPlacementQuantity`) son iguales a la suma de sus filas, sin diferencias. Una página vacía trae `groups: []`.<br>• Los tres PDF responden 200 (`application/pdf`), el exporte aduanero también, y las rutas viejas siguen en 404.<br>• Administración › Productos, otra tabla con `AppDataTable`, no cambia | `qa12-f05-050-otra-tabla.jpg` |

**Regresión (017 a 021, 025 y 037):**
- **017 (menú y roles):** el ajuste no toca el menú ni los roles; su spec está en verde.
- **018:** «Ubicaciones» abre el panel con PATIO-V y su etiqueta «Sistema».
- **019 y 037:** los PDF general, nacionalizado y no nacionalizado responden 200 con el filtro. El Excel se arma con `all=true`, que solo suma `groups`; su spec está en verde.
- **020:** los filtros Depósito, Producto y «Por ubicar» actúan en el servidor (043, 044 y 047).
- **021:** el popup «Filtros» no cambió; su spec está en verde.
- **025:** la fila de totales y «n productos · n depósitos» quedan igual (043 y 048).

Todos pasan.

### 7.2. Compuertas sobre el código final

| Compuerta | Resultado |
| --- | --- |
| `dotnet build Wms.sln` | 0 errores. El aviso CS8604 de `InventoryReportReader.cs` desaparece con la corrección |
| `dotnet test Wms.Tests` | 4346 en verde (BE-5: 273 → 276 en el filtro de BE-3) |
| Integración de Reports/Inventory | 26 en verde (BE-5: 79 → 83 en el filtro de BE-3; I-3 suma `List_SortByEntryWeight_Works_BothWays`) |
| `yarn test` completo | 307 archivos y 2262 pruebas en verde (FE-5 informó 2261) |
| `yarn typecheck` | 0 errores |
| `yarn lint` de lo tocado en I-3 | 0 problemas |
| `yarn build` | Termina bien |

### 7.3. Correcciones de I-3

1. **BE `249e35f4`, orden por «Peso de ingreso»:** daba 500. BE-5 lo encontró y es un defecto de BE-3: el campo estático `Sorting` se inicializaba antes que `EntryWeightKg` y la columna quedaba con una expresión nula. Se pasó `EntryWeightKg` arriba y se agregó una prueba de integración del orden en los dos sentidos. Como no hay peso en muchos productos, en orden descendente los que no tienen peso salen primero (los nulos de Postgres van primero en `DESC`).
2. **FE `2e97d2ae`, tarjetas agrupadas (D50):**
   - La fecha de ingreso salía en el divisor y otra vez en cada tarjeta; ahora la tarjeta lleva solo el embalaje.
   - Cuando un producto tenía los levantes del depósito, el rótulo «Levantes» quedaba sin valor. Ahora dice «Los del depósito», o «—» si el depósito no tiene levantes.
   - En el escritorio la celda sigue vacía, como dice D47.

### 7.4. Observaciones para el usuario

6. **Depósitos de un solo producto.** También llevan fila de grupo (R3 del ajuste). La lectura queda pareja, pero la tabla se alarga: 74 depósitos y 89 productos son 163 filas en total.
7. **Orden descendente por «Peso de ingreso».** Abre con los productos sin peso (§7.3, punto 1). Si se prefiere que vayan al final, es un cambio pequeño en el API.
8. **Tarjetas: «Los del depósito»** (§7.3, punto 2). Es un texto que el ajuste no fijaba; conviene que lo valide el usuario.

## 8. Adenda: enmienda 1, celdas combinadas por depósito (I-4)

> **Origen:** el usuario pidió agrupar como el ejemplo «RowSpan» de PrimeVue. La enmienda es la §10 del ajuste, aprobada con P3 = A y P4 = A. **Código final:** FE `a042bd07` (FE-6); BE sin cambios (`249e35f4`). API en 5281 y frontend en 3000, como Admin, a 1440 px y a 375 px.

### 8.1. Casos

| ID | Resultado | Evidencia |
| --- | --- | --- |
| QA12-F05-043 | **PASA.** En 2026BA00052, las celdas Depósito («Ingreso 21/12/2026» y «4 productos · Saldo 1.590»), Estado y Levantes van unidas al lado de los cuatro productos. La flecha está junto al producto y no hay fila de grupo | `qa12-f05-i4-043-celdas-combinadas.jpg` |
| QA12-F05-044 | **PASA.** En 2026BA00003, la tabla muestra solo los levantes del depósito (482026052). La fila abierta del Arroz dice «Levantes 0 · Sin levantes» (P3 = A) | `qa12-f05-i4-044-levantes-en-fila-abierta.jpg` |
| QA12-F05-045 | **PASA.** Por Saldo no hay combinación: una fila por producto, rayada, con el mismo orden de columnas y «embalaje · Ingreso» bajo el producto (D59) | `qa12-f05-i4-045-orden-saldo.jpg` |
| QA12-F05-046 | **PASA.** Con 10 por página, la página 5 abre con «2026BA00051 (continúa)» y «4 productos · Saldo 70», que son los del depósito completo. Hay una línea marcada entre depósitos (D58) | `qa12-f05-i4-046-continua.jpg` |
| QA12-F05-047 | **PASA.** 2026BA00052 con Producto = «Papa»: «1 producto · 1 depósito». La celda lleva solo el número y el ingreso, sin subtotal, porque el grupo tiene un producto (D55) | Texto de la página |
| QA12-F05-048 | **PASA.** La fila abierta ocupa solo las columnas del producto, a la derecha de las celdas del depósito, que se alargan. El ⋮ sigue en cada producto y no está en las celdas combinadas. «Mostrando 1 a 4 de 4 registros» y la fila de totales cuentan productos | `qa12-f05-i4-048-fila-abierta.jpg` |
| QA12-F05-049 | **PASA.** A 375 px no cambia: los divisores por depósito y las tarjetas de I-3 | `qa12-f05-i4-049-375.jpg` |
| QA12-F05-050 | **PASA.** El API no cambió desde I-3. Administración › Productos se ve igual. FE-6 revisó además Báscula › Entradas, que es otra tabla expandible | — |
| QA12-F05-051 | **PASA.** En 2026BA00052, con la 2.ª (FRIJOL EN GRANO) y la 4.ª (Cebolla) fila abiertas a la vez, las celdas del depósito se alargan hasta el final del grupo, la tabla no se desalinea y cada fila abierta queda a la derecha | `qa12-f05-i4-051-dos-abiertas.jpg` |

### 8.2. Compuertas (FE-6, sobre `a042bd07`)

| Compuerta | Resultado |
| --- | --- |
| `yarn test` completo | 307 archivos y 2262 pruebas, antes y después |
| `yarn typecheck` | 0 errores |
| Lint de los 6 archivos tocados | 0 problemas |
| `yarn build` | Termina bien |

### 8.3. Observaciones

9. **Los anchos de columna cambian un poco al abrir una fila.** La tabla reparte el ancho según el contenido; con la fila abierta, Levantes se angosta y la flecha se corre. No desalinea nada.
10. **Capa gris al cargar durante esta QA.** Se quedaba encima de la tabla porque el panel del navegador estaba oculto: la pestaña corre en segundo plano y la transición de salida de la capa no termina. Pasó igual en Productos, que FE-6 no toca, y el API respondió una sola vez. No es de f05, pero conviene que lo mires en tu QA con el navegador al frente.
11. **«0 kg» en la fila de totales** cuando ningún producto tiene peso de ingreso, en vez de «—». Viene de FE-2 (FE-6 lo señaló) y no se tocó.
12. **De FE-6:**
    - «Totales» pasó de la columna Levantes a Producto, para quedar al lado del saldo.
    - Se conserva `firstGroupContinues`, por D48.
    - La tabla no tiene resaltado al pasar el mouse, así que D58 no tuvo nada que limitar.

## 9. Adenda: retiro de las celdas combinadas

El usuario rechazó en su QA el diseño de §8 y eligió volver a la fila de grupo (ajuste §11). FE `fd6857a1` revierte FE-6, y el código queda igual al de §7 (FE `2e97d2ae`).

- **Vuelven a valer** los resultados de §7: QA12-F05-043 a 050, en PASA.
- **§8 queda como registro.** QA12-F05-051 no aplica, porque sin celdas combinadas no hay nada que alargar.
- **Pruebas tras la reversión:**
  - los 3 specs tocados pasan (58 pruebas);
  - `yarn typecheck` da 0 errores;
  - el lint de lo tocado queda limpio;
  - la tabla se revisó en el navegador (`qa12-f05-reversion-fila-de-grupo.jpg`).
