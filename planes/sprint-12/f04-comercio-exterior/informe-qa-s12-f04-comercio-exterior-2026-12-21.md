# Informe de la fase I — f04 Comercio Exterior (integración y QA en el navegador)

> **Fecha de corte:** 2026-12-21. **Plan:** `planes/sprint-12/f04-comercio-exterior/plan-cerrado-s12-f04-comercio-exterior-2026-12-21.md` (fase I). **Decisión:** `DEC-126`.
> **Código probado:** rama `s12/f04-comercio-exterior` de los dos repos.
> - BE: `80c0bf3f` (BE-3). La fase I no cambia el backend.
> - FE: `8e15b7e6` (fase I), `137496b3` (O-1) y `b593d37e` (O-2), las dos últimas a pedido del usuario, sobre FE-2 `97c43a62`.
> - La rama ya contenía `develop` (BE `8c16768b`, FE `aa015fca`, con f03): no hubo nada que fusionar.
>
> **Ambiente:** local, según `procesos/verificacion-local.md`. Nunca staging.
> - Base `wmsdb` (Docker, puerto 5433) con todas las migraciones aplicadas, también la de f04 (`20261221145849_AddDepositResponsibleAndEntryShippingForm`); `has-pending-model-changes` limpio.
> - API de la rama en `http://localhost:5281` y frontend `yarn dev` en `http://localhost:3000`, los dos arrancados por esta sesión desde `.claude/launch.json`.
> - Navegador de la app de escritorio a 1440 × 900 y a 375 × 812.
>
> **Usuarios:** los de prueba por rol de `Frontend/wms/README.md`: `bascula`, `bodega`, `facturacion`, `c_exterior`, `multirol` (Comercio Exterior, otro usuario) y `admin`. Sin contraseñas en este documento.
> **Datos:** inventados. Placas `QAF401` a `QAF412`, planillas `PL-F04-1` a `PL-F04-4`, documentos `QAF4nn-DOC`, levante `LEV-F04-002`, ciudad «CIUDAD QA F04», conductores «Conductor Prueba F04».
> **Evidencias:** `planes/sprint-12/f04-comercio-exterior/evidencias/` (prefijo `qa12-f04-NNN-`).
> **Estado:** **QA del usuario aprobada y fusionada en `develop`** el 2026-12-21 (BE `82b70eb5`, FE `3e625799`; §10). Sin etiqueta y sin despliegue.

## 1. Compuertas

«Antes» son las cifras de cierre de cada fase en §14 del plan; «después», las de la rama con la fase I.

| Compuerta | Antes | Después (rama) | Resultado |
| --- | --- | --- | --- |
| `dotnet build Wms.sln` | 0 errores (BE-3) | **0 errores** | Verde |
| `dotnet ef migrations list` / `has-pending-model-changes` | — / limpio | todas aplicadas en `wmsdb` / **limpio** | Verde |
| `Wms.Tests` con los filtros de BE-1 y BE-2 y `Exit` (BE-3) | 87 / 87 (BE-1); 544 / 544 (BE-2) | **780 / 780** | Verde |
| `Wms.IntegrationTests` con los filtros unidos de BE-1 a BE-3 | 13 / 13 (BE-1); 274 / 274 (BE-2); 71 / 71 (BE-3) | **339 / 339** (3 min 16 s) | Verde |
| Filtros unidos de FE-1 y FE-2 (`test/components/foreign-trade test/unit/reports test/unit/warehouse test/unit/guards test/components/exits test/unit/exits test/components/administration test/unit/foreign-trade`) | FE-1 45 / 261 y 9 / 101; FE-2 28 / 237 | **73 archivos / 548** | Verde |
| `yarn typecheck` | 0 (FE-2) | **0** | Verde |
| `eslint` de los 2 archivos tocados | 0 (FE-2) | **0** | Verde |
| `yarn build` | código 0 (FE-2) | **código 0** | Verde |

- Los filtros unidos cuentan una sola vez `test/unit/guards`, que está en los de FE-1 y FE-2. Por eso 548 es menos que la suma de las tres cifras de antes.
- No se corrió la suite completa del frontend ni del backend: el prompt de la fase pide los filtros de las cinco fases. La suite completa queda para el cierre del lote (M-221).

## 2. Lo que hizo la fase I

**Conexión con el API real** (FE `8e15b7e6`):

| Contrato | Antes | Ahora |
| --- | --- | --- |
| C12-F04-01 y C12-F04-03 (planilla de la entrada) | `updateEntryShippingFormNumber` declarado con `pendingIntegration` | `PATCH foreign-trade/warehouse-storages/{id}/entries/{entryId}/shipping-form-number`, validado con `entryShippingFormNumberResultSchema` (`app/features/foreign-trade/services/deposit.http.ts`) |
| C12-F04-11 (contadores de Salidas) | `statusCounts` declarado con `pendingIntegration` | `GET /exits/status-counts` con los filtros de la lista sin el estado, validado con `exitStatusCountsSchema` (`app/features/exits/services/exit.http.ts`) |
| C12-F04-10 (conductor y empresa de los tiquetes) | Ya conectado en FE-2 (`entryTicketSchema` con los campos nuevos) | Sin cambio; verificado en QA12-F04-006 a 008 |

`app/shared/http/pending-integration.ts` se borró con `rm`; `grep` no da usos. En la app no queda nada simulado.

**Defectos de f04:** no se encontró ninguno bloqueante.

**O-1, corregida a pedido del usuario** (FE `137496b3`, «Corrige O-1 primero»). La celda «Planilla» de Entradas (`DepositEntriesStage.vue`) y la de la tabla de camiones del Diario (`pages/reports/daily-incoming-goods.vue`) llevan `whitespace-nowrap`; nada más cambia.
- La prueba de la columna en `DepositEntriesStage.spec.ts` exige la clase en cada celda. Falla sin el cambio y pasa con él. La página del Diario no tiene spec propio.
- Compuertas: `DepositEntriesStage.spec.ts`, `test/unit/reports` y `test/unit/guards` 16 archivos / 85 en verde; `yarn typecheck` 0; `eslint` de los 3 archivos 0.
- En el navegador, «PL-F04-1» a «PL-F04-4» quedan en una línea (alto 14,5 px) a 1440 px y a 375 px. A 375 px la página no se desborda (`scrollWidth` 375) y la tabla se desplaza dentro de su tarjeta: Entradas 1022 sobre 282 px, Diario 807 sobre 291 px.
- Evidencias: `qa12-f04-o1-entradas-1440.jpg`, `qa12-f04-o1-entradas-375.jpg`, `qa12-f04-o1-diario-1440.jpg` y `qa12-f04-o1-diario-375.jpg`.

**O-2, corregida a pedido del usuario** (FE `b593d37e`, «corrige O-2»). La causa estaba en el componente compartido `AppRowActions.vue`: con más de tres acciones posibles pintaba el botón del menú aunque la fila no tuviera ninguna visible. Ahora no lo muestra. El cambio vale para todas las tablas que usan ese menú (PI-09), y una fila con alguna acción visible sigue igual.
- Pruebas nuevas: una en `AppRowActions.spec.ts` (sin acciones visibles no hay botón, en línea ni apilado) y otra en `DepositEntriesStage.spec.ts` (la entrada anulada sin pesaje no tiene ⋮; las demás filas sí). Las dos fallan sin el cambio y pasan con él.
- Compuertas: como el componente es compartido, se corrió la suite completa del frontend: 301 archivos / 2194 pruebas en verde. `yarn typecheck` 0 y `eslint` de los 3 archivos 0.
- En el navegador, con `c_exterior`, en 2026BA00001: ABC121 (anulada) ya no tiene ⋮ y ABC122 conserva el suyo, a 1440 px y a 375 px. A 375 px la página no se desborda (`scrollWidth` 375) y la tabla se desplaza dentro de su tarjeta (1068 sobre 282 px).
- Evidencias: `qa12-f04-o2-entradas-1440.jpg` y `qa12-f04-o2-entradas-375.jpg`.

## 3. Resultado de D19

D19 se verificó en BE-1 sobre el código de `develop` sin corregir (§14). `InspectionLabelAmparaTests.ProductsAddedAfterReception_LabelShowsThemAndStock` pasó sin cambios, así que RQ-222 no llevó cambio de código y la prueba queda como regresión. Sigue en verde en la fase I, dentro de las 339 de integración. En el navegador lo confirman QA12-F04-011 a 013 (§4).

## 4. QA en el navegador (QA12-F04-001 a 022)

Con el API real, a 1440 px salvo QA12-F04-022. Los PDF y las etiquetas se bajaron en LEGACY y en V2 cambiando `LABEL_FORMAT` y `DEPOSIT_PDF_FORMAT` como `admin`.

| Caso | Resultado | Qué se vio | Evidencia |
| --- | --- | --- | --- |
| 001 | **PASA** | 2026BA00053 (QAF401), registrado por `bascula`. `c_exterior` cambió las observaciones en «Datos principales» desde la pantalla. PDF LEGACY y V2: «Responsable: U.C.E.» y la firma «USUARIO COMERCIO EXTERIOR» | `qa12-f04-001-*` |
| 002 | **PASA** (con desvío de datos, §5) | `multirol` registró el levante `LEV-F04-002` en 2026BA00024: el PDF lleva «U.T.R.». `c_exterior` completó la moneda y el valor del CPI de 2026INSP00002 y `admin` lo confirmó: el PDF lleva «A.L.» en los dos formatos. 2026BA00053 conserva a `c_exterior` | — (API) |
| 003 | **PASA** | 2026BA00053, antes de los cambios de CE: «U.B.» (`bascula`) en los dos formatos. El ingreso lo autorizó en Vigilancia otro usuario, así que el caso distingue los dos | — (API) |
| 004 | **PASA** | `bascula` corrigió el peso de la entrada (15.000 → 15.200), `bodega` recibió 6 en A-01 y `facturacion` asignó el tipo «Granos»: 2026BA00053 sigue con «U.C.E.». `c_exterior` anuló 2026BA00054 (QAF402): su PDF conserva «U.B.» | — (API) |
| 005 | **PASA** | 2026BA00024, sin responsable (anterior a la migración): el PDF lleva a quien autorizó el primer ingreso por fecha (`admin`, 15/12), no al del segundo camión (17/12). «A.L.» en los dos formatos | `qa12-f04-005-pdf-LEGACY.png` |
| 006 | **PASA** | Nueva salida global de 2026BA00024; al marcar 2026T00045 se llenan vehículo QAB506, conductor «Conductor Prueba QA» y empresa «Transportes Ejemplo 1», los de ese ingreso | `qa12-f04-006-precarga-primer-tiquete.jpg` |
| 007 | **PASA** | Se cambian el conductor («Conductor Prueba F04») y la empresa («Transportes QA F04») y se marca 2026T00058: los cambios se conservan. Al desmarcar todo y marcar solo 2026T00058, se precargan otra vez QCP301, su conductor y su empresa | `qa12-f04-007-*` |
| 008 | **PASA** (con desvío de datos, §5) | 2026INSP00002, tiquete 2026T00026 con el ingreso sin conductor: al marcarlo, el conductor queda vacío («Requerido para emitir la guía») y se llenan el vehículo QAF404 y la empresa «Transportes Ejemplo 2» | `qa12-f04-008-sin-conductor.jpg` |
| 009 | **PASA** | 2026INSP00002: etiqueta, tarjeta por vehículo y PDF. En LEGACY dice «INSPECCION FISICA»; en V2, «INSPECCIÓN FÍSICA», con la banda naranja. El PDF legacy no tiene banda. «ADUANERA» no aparece en ninguno | `qa12-f04-009-*` |
| 010 | **PASA** | `/deposito/2026INSP00002` (la URL del QR, abierta directamente) dice «Inspección física» | `qa12-f04-010-ficha-inspeccion-fisica.jpg` |
| 011 | **PASA** | 2026INSP00012 (QAF403) registrado sin productos; CE agrega Cebolla 12 y Lenteja 7 por «Editar ingreso». Etiqueta: «Ampara» / «Saldo» 12 / 12 y 7 / 7 en los dos formatos | `qa12-f04-011-label-V2.png` |
| 012 | **PASA** | 2026INSP00013 (QAF408) recibido por `bodega` sin líneas; después CE agrega los productos: 12 / 12 y 7 / 7, sin doble conteo | `qa12-f04-012-*` |
| 013 | **PASA** | 2026INSP00012 antes de agregar productos: la fila «N/A» con 0 / 0 en los dos formatos | `qa12-f04-013-label-V2.png` |
| 014 | **PASA** | 2026BA00053 con dos camiones (QAF401 y QAF409). Desde la pantalla: `PL-F04-1` y `PL-F04-2` guardadas; corregir a `PL-F04-1B` funciona; borrarla deja «—». Por API: 101 caracteres → 400 «El número de planilla no puede exceder 100 caracteres.»; entrada de otro depósito o inexistente → 404 «La entrada no existe.»; entrada anulada → 400; `bascula` → 403. La planilla quedó de nuevo en `PL-F04-1` | `qa12-f04-014-*` |
| 015 | **PASA** | «Acciones» de 2026BA00001: etiqueta, tarjeta, PDF, prórroga y «Anular», sin «Planilla de envío»; el encabezado no trae su texto. El detalle ya no trae `shippingFormNumber` y el `PATCH` del depósito da 404 | `qa12-f04-015-*` |
| 016 | **PASA** (con desvío de datos, §5) | Diario de ingresos del 15/12/2026 al 17/12/2026, Importación: en la pantalla, la columna «Planilla» de 2026BA00024 muestra `PL-F04-3` (QAB506) y `PL-F04-4` (QCP301), y el encabezado del grupo ya no la trae. El PDF («Planilla envío») y el Excel («Planilla envío») tienen lo mismo por fila | `qa12-f04-016-*` |
| 017 | **PASA** | Por API, `bascula` registró QAF410 con `shippingFormNumber` en el JSON: 201, depósito 2026BA00055; en la base, la entrada y el depósito quedan sin planilla. El formulario de Báscula (QAF411, «Entrada») no tiene el campo | `qa12-f04-017-bascula-sin-planilla.jpg` |
| 018 | **PASA** | CE › Salidas abre en Borrador, con las pestañas Borrador 9, Confirmada 18, Completada 6 y Cancelada 4, sin columna «Estado». Los contadores vienen de `GET /exits/status-counts`. Con el filtro de placa «ABC» quedan 3 / 1 / 1 / 0, y cada pestaña muestra ese número de filas | `qa12-f04-018-salidas-pestanas-1440.jpg` |
| 019 | **PASA** | `?estado=confirmada`, `completada` y `cancelada` abren esa pestaña (18, 6 y 4 filas); `?estado=invalid` abre Borrador. Cambiar de pestaña cambia `?estado=` | — (pantalla) |
| 020 | **PASA** | El ícono de 2026SM00033 (Borrador de Báscula) dice «Creado en Báscula: complete tipo, depósitos y mercancía». El de 2026SM00030 (cancelada) dice la fecha y el motivo: «Cancelada el 21/12/2026 00:37 · Motivo: Depósito 2026EXP00005 anulado» | `qa12-f04-020-cancelada-motivo.jpg` |
| 021 | **PASA** | En «Ciudad», «Ciudad QA F04» y «+»: el modal «Nueva ciudad» trae los campos de Ciudades (nombre, país, departamento, días de tránsito, destino de abandono) con el nombre escrito. Al crearla queda elegida y calcula el vencimiento (2 días). Se guardó el borrador 2026SM00038, y la ciudad sale en Configuración › Ciudades | `qa12-f04-021-*` |
| 022 | **PASA** | A 375 px, CE › Salidas y el detalle de 2026BA00053 no se desbordan (`scrollWidth` 375). Las pestañas se desplazan con la flecha y las tablas se desplazan dentro de su tarjeta | `qa12-f04-022-*` |

## 5. Desvíos de datos

Ninguno cambia lo que el caso prueba.

- **002:** el levante se registró en 2026BA00024 y no en el depósito de 001, porque un levante exige un depósito confirmado y 2026BA00053 está en Borrador. El «otro depósito» que confirmó `admin` es 2026INSP00002.
- **008:** Báscula exige el conductor (`RegisterStorageEntryValidator`), así que la app no deja crear un ingreso sin él y en la base local no había ninguno. Para el caso se quitó el conductor del ingreso de QAF404 con un `UPDATE` en `wmsdb` (solo local, sobre un dato de esta QA). Se restauró al terminar, igual que otro que se probó antes en 2026BA00023 (QCP501), que no era elegible para salida. Los dos quedaron con su conductor de antes, comprobado en la base.
- **016:** el Diario lista solo depósitos confirmados o cerrados, y 2026BA00053 (el de 014) está en Borrador. Por eso la planilla del Diario se probó en los camiones de 2026BA00024: `PL-F04-3` y `PL-F04-4`, puestas por API.

## 6. Lista de revisión de `patrones-de-interfaz.md` §3 (pantallas de §2.7)

| Pantalla | Cumple | No aplica | No cumple |
| --- | --- | --- | --- |
| CE › detalle › encabezado | 8 (PI-09: sin la acción de la planilla), 17 (PI-20), 22, 24 | lo demás | — |
| CE › detalle › Entradas | 3 (PI-04: «Planilla» después de «Tiquete», «—» sin dato, en una línea), 5, 7 (PI-08), 9 (PI-10: «Planilla de envío» en el ⋮ de la fila), 17 (PI-20 y PI-21: diálogo de una línea con la placa en el encabezado), 22, 24 | lo demás | — |
| Ficha del QR | 17 (PI-21: «Inspección física», sin códigos) | lo demás | — |
| Reportes › Diario de ingresos | 3 (PI-04: la planilla en la fila del camión, en una línea), 22 (PI-30: PDF con el encabezado y el pie del cliente; números es-CO), 24 | lo demás | — |
| CE › Salidas (lista) | 1 (PI-01 y PI-02: pestañas a la izquierda; «Exportar» y «Nueva salida» a la derecha), 2 (PI-03: filtros en la columna, fecha con rango, pestañas con contador), 3 (PI-04: sin «Estado»; el detalle en `AppAlertIcon`), 5 (PI-06), 6 bis (PI-35: «Fecha» descendente con la flecha), 7 (PI-08), 22, 24 | 25 (Comercio Exterior no trabaja en el celular; a 375 px se ve bien, QA12-F04-022) y lo demás | — |
| CE › Salidas › formulario | 17 bis (PI-34, con la precisión de `DEC-126`: conductor y empresa se precargan del primer tiquete), 18 (PI-22: alta rápida de ciudad en modal), 19 y 23 (PI-32: los mismos campos que Ciudades), 22, 24 | lo demás | — |
| Modal «Nueva ciudad» | 14, 16, 17, 18 | lo demás | — |

## 7. Observaciones (no son defectos bloqueantes de f04)

- **O-1. La planilla se partía en el guion.** En Entradas y en el Diario, a 1440 px, «PL-F04-1» se veía en dos líneas («PL-F04-» / «1»), porque las columnas de anchos automáticos reparten el espacio. **Corregida** a pedido del usuario en `137496b3` (§2). Las cabeceras y el nombre del conductor se siguen partiendo a ese ancho, como antes de f04.
- **O-2. El ⋮ de una entrada anulada abría un menú vacío** (ABC121 en 2026BA00001). Ya pasaba antes de f04: la entrada anulada no tiene acciones, pero el botón seguía a la vista, contra PI-09. **Corregida** a pedido del usuario en `b593d37e` (§2).
- **O-3. No hay forma de crear en la app un ingreso sin conductor.** RQ-220 (3.º) cubre tiquetes sin conductor, que solo pueden venir de datos migrados del legacy. El caso se probó con el dato preparado en la base (§5). También lo cubre la spec de FE-2 (`test/unit/exits/exit-form.spec.ts:122`).

## 8. Ambiente y datos que deja la fase

- API `http://localhost:5281` y frontend `http://localhost:3000`, arrancados por esta sesión (preview `wms-api` y `wms-frontend`). Siguen corriendo para la QA del usuario.
- `LABEL_FORMAT` y `DEPOSIT_PDF_FORMAT` quedan en `V2`.
- En `wmsdb` quedan:
  - 2026BA00053 (QAF401 y QAF409, Borrador; responsable `c_exterior`; planillas `PL-F04-1` y `PL-F04-2`);
  - 2026BA00054 (QAF402, anulado);
  - 2026BA00055 (QAF410, Borrador, por cobrar en Báscula);
  - 2026INSP00012 (QAF403) y 2026INSP00013 (QAF408), en Borrador con Cebolla 12 y Lenteja 7;
  - 2026INSP00002 confirmado por `admin`;
  - el levante `LEV-F04-002` y las planillas `PL-F04-3` y `PL-F04-4` en 2026BA00024;
  - la salida en Borrador 2026SM00038 (global de 2026BA00024, destino «CIUDAD QA F04»), que toma los dos tiquetes de ese depósito;
  - la ciudad «CIUDAD QA F04»;
  - el ingreso de QAF411 en la cola de Báscula;
  - los ingresos de QAF404 y QCP501 con su conductor restaurado (§5).
- Nada de esto está en staging.

## 9. QA local del usuario

Con el frontend en `http://localhost:3000` y los usuarios de prueba por rol.

1. **Planilla por entrada (014, 015).** Como `c_exterior`: CE › Depósitos › Importación › 2026BA00053 › Entradas.
   - La columna «Planilla» muestra `PL-F04-1` y `PL-F04-2`.
   - En el ⋮ de una fila, «Planilla de envío»: corríjala, guárdela y bórrela («—»).
   - «Acciones» del encabezado ya no tiene «Planilla de envío».
2. **Diario de ingresos (016).** Reportes › Ingresos y salidas › Diario de ingresos, del 15/12/2026 al 17/12/2026, Importación. En 2026BA00024, la columna «Planilla» de cada camión; luego «Descargar PDF» y «Exportar Excel».
3. **Responsable en el PDF (001 a 005).** «Descargar PDF del depósito» de 2026BA00053 («U.C.E.»), 2026BA00054 («U.B.») y 2026BA00024 («A.L.»). Para el otro formato, como `admin`, cambie `DEPOSIT_PDF_FORMAT` en Administración › Parámetros del sistema.
4. **Inspección física (009 a 013).** Etiqueta y tarjeta de 2026INSP00002 (banda naranja «INSPECCIÓN FÍSICA») y su ficha en `/deposito/2026INSP00002`. Etiqueta de 2026INSP00012 («Ampara» y «Saldo» 12 / 12 y 7 / 7).
5. **Báscula (017).** Como `bascula`: el formulario de una entrada no pide la planilla.
6. **Salidas (018 a 020).** CE › Salidas: las pestañas con su contador; filtre por placa y compare cada contador con las filas; pase el cursor por el ícono junto al número en Borrador y en Cancelada.
7. **Nueva salida (006, 007, 021).** CE › Salidas › Nueva salida › Global, con un depósito de dos tiquetes libres. Marque el primero: vehículo, conductor y empresa se llenan. Cámbielos, marque el segundo (se conservan), desmarque todo y marque otro (se precarga de nuevo). En «Ciudad», escriba una nueva y pulse «+». 2026BA00024 ya tiene sus dos tiquetes en el borrador 2026SM00038: para repetir con él, anule ese borrador o use otro depósito.
8. **Celular (022).** Lo mismo a 375 px: sin desplazamiento horizontal de la página; las pestañas se desplazan.

## 10. Cierre

QA del usuario aprobada el 2026-12-21 («QA aprobada, fusiona»), con O-1 y O-2 corregidas a su pedido.

- **L1:** etiquetado `v1.0.0-rc.10`, pero su registro de despliegue lo da pendiente. El usuario decidió fusionar sin esperarlo, como con f03 («Fusiona ya, como f03»). f03 ya estaba en `develop`.
- **`develop`:** no traía nada nuevo; la rama ya lo contenía.
- **CHANGELOG `[Unreleased]`:** BE `cf52a5e4`, FE `8743ea29`, con O-1, O-2 y la nota de que O-2 toca `AppRowActions.vue`, compartido.
- **Fusión con `--no-ff` y push:** BE `82b70eb5`, FE `3e625799`.
- **Humo en `develop`:** `dotnet build` sin errores; `Wms.Tests` 4.241 / 4.241; integración de f04 43 / 43; FE 40 archivos / 285 pruebas y `yarn typecheck` 0.
- §14 y la fila I de §9 del plan cerrado, actualizadas; el prompt de integración, marcado como ejecutado.
- API (5281) y frontend (3000) de la QA, detenidos.

Sin etiqueta y sin despliegue.
