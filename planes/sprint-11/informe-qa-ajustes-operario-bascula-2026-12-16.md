# Informe de la fase I — Ajustes del operario de báscula (compuertas, relleno, QA en el navegador y documentos)

> **Fecha de corte:** 2026-12-16. **Plan:** `planes/sprint-11/plan-cerrado-ajustes-operario-bascula-2026-12-16.md` (fase I, con P1 a P6 = A). **Decisión:** `DEC-119`.
> **Código probado:** rama `ac/ajustes-operario-bascula`, publicada en los dos repos.
> - **BE `c139446a`:** BE-1 (`bfc37798`), BE-2 (`67fb1965`, con la migración `20261216194435_AddProductNumber`) y la corrección de `DEF-F11-049` de esta fase.
> - **FE `915d555`:** FE-1 (`5b5b5e5`), FE-2 (`66183ce`), FE-3 (`bec395c`), FE-4 (`94f5169`) y las correcciones de `DEF-F11-046` (`6853876`), `DEF-F11-047` y `DEF-F11-048` (`915d555`).
>
> Referencia «antes»: las cifras de `develop` (`v1.0.0-rc.4`) de §1 del informe `informe-qa-ajustes-bascula-ce-trazabilidad-2026-12-15.md`.
> **Ambiente:** local, con la base `wmsdb` (Docker, puerto 5433). El API está en `http://localhost:5281` (`Wms.Api`) y el frontend en `http://localhost:3000` (dev server con HMR), los dos en el HEAD de la rama; antes no había nada en esos puertos. Navegador a 1440 × 900.
> **Migración:** `AddProductNumber` ya estaba aplicada en `wmsdb` desde BE-2; `dotnet ef migrations list` no la muestra «(Pending)». No se tocaron `wms_capacitacion`, `wms_ensayo_df` ni staging. **El despliegue lleva la migración y el relleno, en este orden: `migrate` → relleno → uso,** cada paso con la aprobación del usuario (§7).
> **Usuarios:** `admin` (Administrador local, por el API) y `bascula` (en el navegador), de los de prueba por rol de `Frontend/wms/README.md`. Sin contraseñas en este documento.
> **Datos:** preparados solo con la app o con el API; ningún SQL a mano.
> **Evidencias:** `planes/sprint-11/evidencias-ajustes-operario-bascula/`.
> **Sin fusionar en `develop` ni desplegar:** esperan la QA y la aprobación del usuario.

## 0. Contrato, migración y relleno

- **El contrato coincide con §3 del plan**, campo por campo:
  - **Cola (C-F03-21):** `WeighbridgeQueueItemDto.VehicleCountry` (`string?`) ↔ `vehicleCountry: z.string().nullable().default(null)`. `WeighbridgeQueueMerchandiseDto` suma `Quantity` (`decimal?`) y `ProductNumber` (`int?`) ↔ `quantity: z.number().nullable().default(null)` y `productNumber: z.number().int().nullable().default(null)`.
  - **Historiales:** `HistoryEntryRowDto`, `HistoryExitRowDto` y `HistoryWeighingOnlyRowDto` suman `VehicleCountry` (`string?`) ↔ `vehicleCountry` `.nullable().default(null)` en los tres esquemas.
  - **Productos:** `ProductDto.Number` (`int?`) ↔ `number: z.number().int().nullable()`. La consulta suma `number` (igual exacto) y el orden `number` en los dos lados.
  - **Relleno:** `ProductNumberBackfillResultDto(FromLegacy, FromNextNumber, AlreadySet, Skipped)`, sin esquema en el FE porque ninguna pantalla lo usa.
  - La diferencia `.nullable().default(null)` contra `.nullable()` es el desvío aceptado de FE-1.
- **La migración** `20261216194435_AddProductNumber` está aplicada en `wmsdb`, y `has-pending-model-changes` sale limpio.
- **El relleno** (`POST administration/legacy-import/product-numbers`, como `admin`):

  | Corrida | `fromLegacy` | `fromNextNumber` | `alreadySet` | `skipped` |
  | --- | --- | --- | --- | --- |
  | 1.ª | 0 | 15 | 0 | 0 |
  | 2.ª | 0 | 0 | 15 | 0 |

  `wmsdb` no tiene productos en `legacy_id_map`. Por eso los 15 tomaron máximo + 1 en orden de creación, del 1 (Contenedor Vacío) al 15 (PRD-00001); por ejemplo, 4 Arroz, 11 FRIJOL EN GRANO y 14 ARROZ CON COCO. La segunda corrida no cambió nada. El número menor de los unidos se prueba en la integración (`ProductNumberTests`), no en esta base. El 403 para un rol que no es Administrador lo cubren las pruebas de integración; no se capturó a mano.

## 1. Compuertas (suite completa)

| Compuerta | Antes (`develop`) | Después (BE `c139446a`, FE `915d555`) | Resultado |
| --- | --- | --- | --- |
| `dotnet build Wms.sln` | 0 errores | **0 errores**, sin avisos nuevos | Verde |
| `dotnet ef migrations has-pending-model-changes` | Limpio | **Limpio** | Verde |
| `dotnet test Wms.Tests` | 3964 | **4011 de 4011** | Verde |
| `dotnet test Wms.IntegrationTests` | 1315 de 1315 | **1333 de 1333** (9 min 45 s, sin intermitentes) | Verde |
| `yarn test` | 1929 en 272 archivos | **2002 de 2002** en 278 archivos, exit 0 | Verde |
| `yarn typecheck` | 0 | **0** `error TS`, exit 0 | Verde |
| `yarn eslint . --ignore-pattern '.claude/**'` | 44 errores, 144 avisos | **44 errores, 144 avisos** (188 problemas, exit 1) | Sin cambio |
| `yarn build` | Exit 0 | **Exit 0** («Build complete!») | Verde |

- **La primera corrida de `yarn test`** dio 2 fallas de 2002 por `DEF-F11-046`. Con la corrección, 2002 de 2002. Las compuertas del FE se corrieron otra vez sobre `915d555`.
- **El build del BE:** el único aviso en un archivo de la rama (CS8620 en `GetBillingDepositsQuery.cs:320`) es anterior a ella. El conteo de avisos cambia entre compilaciones incrementales, así que se compararon por archivo.
- **El lint** sale con exit 1 por los 44 errores previos. Los archivos que cambió esta fase dan 0 problemas.
- **`yarn build`** corrió con el dev server detenido; después se volvió a levantar en 3000.
- **El BE** se corrió completo sobre `c139446a`, después de la corrección de `DEF-F11-049`. Antes, durante la fase, sobre `67fb1965`: `Wms.Tests` 4011 y `Wms.IntegrationTests` 1333, en verde.

## 2. QA en el navegador (QA-OB-01 a 10)

| Caso | Resultado | Qué se vio | Evidencia |
| --- | --- | --- | --- |
| QA-OB-01 | **PASA** | La cola abre con el más reciente arriba y `aria-sort` en «Espera». La duplicada pendiente de QOB601 queda junto a su camión. Las pestañas conservan el orden: «Sin iniciar» con QOB601 D, QOB602 y CAA1141; «Por cobrar» con QOB601 y QAB508 D (observación 1) | `qa-ob-01-cola-mas-reciente-arriba.jpg`, `qa-ob-01-cola-duplicada-junto-a-su-camion.jpg` |
| QA-OB-02 | **PASA** | Vigilancia › Historial abre con la flecha descendente en «Ingreso» (`aria-sort="descending"`) y QOB604 arriba. Los tres historiales de Báscula abren con la flecha descendente en «Fecha y hora». El Excel de los historiales pide al API las filas con el mismo orden y filtros que la tabla (`all=true`). Se revisó en el código y en las pruebas unitarias; no se descargó el archivo | `qa-ob-02-vigilancia-historial-ingreso-descendente.jpg` |
| QA-OB-03 | **PASA en el código; en pantalla, para el usuario** | Las 10 tablas de D4 usan `newestFirst` («Asignar cliente y tipo», `entryDate desc` en su estado). En la rama no cambió el orden de los reportes (los dos que cambiaron solo suman el rótulo del producto) ni el de las colas de B2. No se vio en pantalla: la sesión de Administrador del navegador no estaba disponible para esta fase (§7) | — |
| QA-OB-04 | **PASA** | «Ecuador», «Colombia» y «CO» bajo la placa, en la cola y en el historial; nada debajo de QOB602 ni de CAA1141. «País» en el Excel de los tres historiales: cubierto por `history-display.spec.ts`; no se descargó | `qa-ob-04-05-06-cola-pais-cantidad-documento.png` |
| QA-OB-05 | **PASA** | QOB601 (Arroz 400 y Lenteja roja 250): «Arroz (Estibas) +1», con «Cantidad: 400» debajo, la de la primera línea | `qa-ob-04-05-06-cola-pais-cantidad-documento.png` |
| QA-OB-06 | **PASA** | «CP-QOB-601» arriba y «Carta Porte» abajo. Las salidas muestran solo el número («2026SM00017»). El filtro encuentra por tipo («carta»), por número («QOB-601») y por número de salida («SM000»). «Doc. entrada» del historial, con el número arriba | `qa-ob-04-05-06-cola-pais-cantidad-documento.png`, `qa-ob-06-cola-salidas-solo-numero.png` |
| QA-OB-07 | **PASA** | El relleno de §0: 15 productos con máximo + 1 y la segunda corrida sin cambios. Por el API, Configuración › Productos ordena por `number` (del 1 al 16), filtra por `number=4` (solo Arroz) y busca «16» (solo LENTEJA ROJA QA OB). La columna «N.º» en pantalla queda para el usuario (§7) | — |
| QA-OB-08 | **PASA** | **Báscula:** el «+» de la línea crea «LENTEJA ROJA QA OB» con el aviso «… quedó en la línea, con el N.º 16.», y la línea dice «16 · LENTEJA ROJA QA OB». **Configuración:** el alta por el API (`POST product`, el mismo de la pantalla) crea «Garbanzo QA OB Configuración» con el N.º 17 y el SKU PRD-00003. El texto del aviso de Configuración («Producto creado con el N.º 17 …») lo cubren `product-number.spec.ts` y `product-create-without-sku.spec.ts`; en pantalla, para el usuario | `qa-ob-08-alta-desde-bascula-aviso-numero.jpg` |
| QA-OB-09 | **PASA** (con `DEF-F11-049` corregido) | **Selector de Báscula:** «4» trae solo «4 · Arroz», no el 14. **Filtro de la cola:** «14» deja solo QFCFM0 (ARROZ CON COCO), y «04» las filas cuya primera línea es Arroz. **Depósitos** (API): «16» y «016» traen los tres depósitos con Lenteja roja, y «99» ninguno. **Historial › Salidas:** antes, todas las filas con cualquier término (`DEF-F11-049`). Corregido, «11» deja QSF601 y ABC123 en pantalla, y en el API «011», «FRIJOL» y «cebolla» dan las mismas dos y «99» ninguna. En `wmsdb` no hay productos unidos, así que «el que absorbió el número» lo cubren las pruebas de integración | `qa-ob-09-selector-bascula-numero-4.png`, `qa-ob-09-cola-filtro-mercancia-numero-14.png`, `qa-ob-09-salidas-filtro-mercancia-numero-11-corregido.jpg` |
| QA-OB-10 | **PASA** (con `DEF-F11-047` y `DEF-F11-048` corregidos) | **Entradas:** bloques «Entrada», «Tiquete y factura», «Mercancía» con total y «Pesaje en báscula (kg)» con las cuatro tarjetas en una fila y «Pesajes del ciclo». El pesaje corregido de QOB603 dice «30.200 ~~30.000~~» con el motivo en el tooltip. Se abren varias filas a la vez. Menú: Ver en pantalla completa, Editar, Imprimir y Anular. «Editar» guardó «Registro corregido.». «Anular» puso en la fila abierta, en rojo, «Anulado el 16/12/2026 15:37 por Usuario Báscula: …», con el depósito «Anulado». «Ver en pantalla completa» abre el ciclo con el mismo pesaje. **Salidas:** dos filas abiertas; QRI090 muestra «Sin mercancía.» y QSF601 las dos líneas con total 6, cada una con tres tarjetas. **Solo báscula:** «Entrada», «Tiquete y factura» y las tres tarjetas; menú con Ver en pantalla completa, Editar, Repesar, Imprimir y Anular | `qa-ob-10-entradas-dos-filas-abiertas-correccion-y-repesaje.jpg`, `qa-ob-10-pesaje-corregido-tachado-tooltip.png`, `qa-ob-10-entradas-anular-desde-el-menu.jpg`, `qa-ob-10-entradas-anulada-motivo-arriba.jpg`, `qa-ob-10-ver-en-pantalla-completa-ciclo.jpg`, `qa-ob-10-menu-de-la-fila-con-tabla-desplazada.jpg`, `qa-ob-10-salidas-fila-expandida-sin-mercancia.jpg`, `qa-ob-10-salidas-dos-filas-abiertas.jpg`, `qa-ob-10-solo-bascula-fila-expandida.jpg`, `qa-ob-10-solo-bascula-menu-de-la-fila.jpg` |

## 3. Defectos

- **[DEF-F11-046](../../qa/resultados/defectos/DEF-F11-046.md)** (MINOR, Verificado): los productos de los mocks del FE no traían `number`. Por eso `mocks-detail.spec.ts` y `mocks.spec.ts` fallaban en la suite completa. Corregido en FE `6853876`.
- **[DEF-F11-047](../../qa/resultados/defectos/DEF-F11-047.md)** (MINOR, Verificado): a 1440 px con el menú lateral abierto, la fila expandida de los historiales tomaba el ancho de la tabla desbordada y se cortaba a la derecha. Corregido en FE `915d555`: ahora toma el ancho visible y queda fija al desplazar la tabla, como la fila expandida de Facturas (PI-32) (`def-f11-047-fila-expandida-cortada-antes.jpg`, `def-f11-047-048-fila-expandida-corregida.jpg`).
- **[DEF-F11-048](../../qa/resultados/defectos/DEF-F11-048.md)** (TRIVIAL, Verificado): «Cantidad» del bloque «Mercancía» quedaba a la izquierda bajo un encabezado a la derecha. Corregido en FE `915d555` (`def-f11-048-cantidad-desalineada-antes.png`).
- **[DEF-F11-049](../../qa/resultados/defectos/DEF-F11-049.md)** (MAJOR, Verificado): BE-2 quitó el filtro «Mercancía» de Báscula › Salidas en lugar de sumarle el N.º; el API devolvía todas las salidas. Corregido en BE `c139446a`: vuelve el filtro por nombre y suma el N.º, y la prueba de salidas comprueba que el filtro descarta.

## 4. Observaciones para el usuario

No son defectos. Se anotan para que el usuario decida.

1. **Cola con la misma espera:** con los mismos minutos, el orden estable deja el del API; dentro del mismo minuto, el más antiguo va primero.
2. **El historial de Báscula desborda a 1440 px** con el menú lateral abierto: 12 columnas, y la de expandir suma unos 40 px. Ya desbordaba antes del plan. La fila expandida ya no se corta (`DEF-F11-047`).
3. **Decisiones de FE-4 donde el plan callaba** (no se cambiaron):
   - el primer bloque se llama «Entrada» también en Salidas y Solo báscula;
   - «Entrada» no repite conductor, país, documento ni manifiesto (están en la fila);
   - «Valor cobrado» toma el del tiquete o, sin tiquete, el total del cobro;
   - «Ver en pantalla completa» solo sale si hay ciclo.

   Tampoco se muestra lo que el detalle no trae: «Pago», el peso por línea en «Mercancía», el color del estado del cobro (sale gris) y las notas del cobro del lienzo.
4. **Dos selectores sin N.º (FE-3):** «Ajustar cantidad» del depósito y «Nueva novedad» muestran el producto sin el número, porque sus opciones salen del depósito y ese API no lo trae. Sumarlo es un cambio de contrato.
5. **Un alta antes del relleno toma el N.º 1 (BE-2):** por eso el despliegue va `migrate` → relleno → uso (§7).
6. **El texto en el filtro «N.º» de Configuración** manda `number=0` y deja la lista vacía (FE-3).

## 5. Datos de prueba que quedan en `wmsdb`

Todo se creó con la app o con el API. Los camiones usan el motivo «Descargue mercancia importacion», Transportes Ejemplo 1, Conductor Prueba QA, carta porte y un manifiesto de 18.000 kg.

- **Vehículos e ingresos:** QOB601 (Ecuador), QOB602 (sin país), QOB603 (Ecuador) y QOB604 (Colombia), con `POST vehicles` y `POST entry-logs`.
- **Cola de Báscula, para el usuario:**
  - **QOB601:** registrado en la app con dos líneas (Arroz 400 en Estibas y LENTEJA ROJA QA OB 250 en Sacos), en 2026BA00029, «Por cobrar», con su duplicada pendiente (`pending-duplicates`).
  - **QOB602:** «Sin iniciar», sin país.
  - También están CAA1141 y QAB508 D de QA anteriores.
- **Entrada con corrección y repesaje:** QOB603 → 2026BA00030, tiquete 2026T00048.
  - Por el API: el cobro de contado y la tara de 12.100 (ciclo completo con repesaje).
  - En la app: el indicador corregido de 30.000 a 30.200 con el motivo «Lectura del indicador mal digitada en la QA».
- **Entrada anulada:** QOB604 → 2026BA00031, tiquete 2026T00049, anulada en la app con el motivo «Camion registrado por error en la QA del operario».
- **Productos nuevos:**
  - N.º 16 «LENTEJA ROJA QA OB» (PRD-00002), desde el «+» de Báscula;
  - N.º 17 «Garbanzo QA OB Configuración» (PRD-00003), por el API de Configuración.
- **N.º de los 15 productos anteriores,** puestos por el relleno (§0).

## 6. Documentos

- **`contexto/decisiones.md`:** nueva `DEC-119`, con D1 a D20 (P1 a P6 = A), los desvíos aceptados de §9 y `DEF-F11-046` a `DEF-F11-049`.
- **`contexto/patrones-de-interfaz.md`:**
  - PI-35 nueva («Lo más reciente, arriba»), con su pregunta 6 bis en la lista de revisión;
  - PI-05 precisa el documento: número arriba y tipo abajo, en pequeño;
  - PI-06 suma el país bajo la placa;
  - PI-12 suma la excepción de los historiales de Báscula, que siguen PI-13;
  - PI-22 y la pregunta 18 suman el rótulo «N.º · Nombre» del producto.
- **`planes/sprint-11/f03-bascula/plan-cerrado-f2-f03-tipo-operacion-2026-11-27.md`:** marca de enmienda en D17 («Documento» en dos líneas).
- **`contexto/estado.md`:** el hito del 2026-12-16 y el pendiente de la QA del usuario.
- **`qa/resultados/defectos/`:** `DEF-F11-046.md` a `DEF-F11-049.md`, con su nota y sus filas en `INDICE.md`.
- La sesión orquestadora registra §9 del plan y `planes/README.md`.

## 7. Lo que le queda por probar al usuario

- **Su QA en local,** sobre los datos de §5. El API (5281) y el frontend (3000) quedan corriendo en el HEAD de la rama. Lo que esta fase no vio en pantalla:
  - **QA-OB-03:** las tablas de D4 del más reciente al más antiguo, con un usuario de Comercio Exterior o de Administración:
    - los camiones y recepciones de un depósito con varias entradas;
    - las entradas y levantes de la ficha;
    - los pagos y cobros de una factura y las tarjetas «Servicios» de una factura en grupo;
    - «Asignar cliente y tipo» de Pendientes.

    Los reportes, el kárdex y las colas de Bodega deben quedar como estaban.
  - **QA-OB-07:** Configuración › Productos, con la columna «N.º» primera, el orden y el filtro exacto.
  - **QA-OB-08:** un alta desde Configuración, con el aviso «Producto creado con el N.º 18 …» (el 17 ya está tomado).
  - **QA-OB-09:** el filtro «Mercancía» de Comercio Exterior › Depósitos con «16».
  - **El Excel** de Entradas («País» después de «Vehículo» y el orden de la tabla).
- **Las observaciones de §4,** en especial la 3 (lo que FE-4 decidió en la fila expandida) y la 4 (los dos selectores sin N.º).
- **La fusión en `develop` y el despliegue,** con su aprobación. **El despliegue a staging lleva la migración `AddProductNumber` y el relleno,** en este orden y cada paso con la aprobación del usuario:
  1. el respaldo previo y `migrate`;
  2. el relleno, `POST administration/legacy-import/product-numbers` como Administrador; conviene correrlo dos veces y ver que la segunda no cambie nada;
  3. el uso: antes del relleno, un alta tomaría el N.º 1.
