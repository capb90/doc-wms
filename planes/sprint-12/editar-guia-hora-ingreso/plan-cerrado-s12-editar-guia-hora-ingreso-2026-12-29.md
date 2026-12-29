# Plan cerrado — Hora en el ingreso de Vigilancia, «Editar guía» y anular salidas completadas (sprint 12)

> **Fecha:** 2026-12-29
> **Estado:** Aprobado por el usuario el 2026-12-29, en este orden: la hora en Vigilancia (entrega A) y después «Editar guía» y el QR (entrega B). Ejecutado, con la QA del usuario aprobada y fusionado en `develop` el 2026-12-29 (§8). En staging desde el 2026-12-29 (`v1.0.0-rc.21`).
> **Origen:** comentarios de los operarios del 2026-12-29 y respuesta del usuario del mismo día, que aprobó los puntos y propuso el aviso de la corrección en el QR.
> **Base:** `develop` (BE `eedc25d7`, FE `91e92802`), igual a la `v1.0.0-rc.20`.
> **Ramas:** `ac/hora-ingreso-vigilancia` (entrega A) y `ac/editar-guia` (entrega B), en los dos repos. No comparten archivos: la A puede salir primero.
> **Migraciones:** una, en la entrega B (`AddDispatchGuideCorrections`).
> **Decisión nueva al cerrar:** `DEC-135`. Enmienda AF-90 (`levantamiento-2026-11/fase_2-analisis-funcional-2026-11-19.md`: «confirmada se anula, completada no se edita») y amplía `DEC-060` (QR de la guía).

## 1. Qué pasa hoy

| Tema | Hoy | Código |
| --- | --- | --- |
| Hora de ingreso | La pantalla no la pide: se guarda la del momento de registrar. Para cambiarla hay que ir al Historial. El API ya la recibe | `pages/operations/entries/index.vue`; `CreateEntryLogCommand.DateTimeEntry` |
| Corregir una guía | Solo se anula, y solo con la salida «Confirmada». Con el cargue y el pesaje hechos queda «Completada» y ya no se corrige: es cuando se descubre el sobrepeso | `ExitStateRules.EnsureEditable`, `ReopenBlocker` |
| Anular una completada | No se puede. Con pesaje, Báscula debe anularlo primero; por tiquete o global, con la salida de patio registrada, no hay forma de devolverla | `ExitStateRules.ReopenBlocker`; `GoodsExit.RegisterYardExit` |
| QR de la guía | Abre una página pública con los datos vigentes. No sabe qué versión del papel se leyó, y advierte: «Si no coinciden, la guía no es válida» | `VerifyDispatchGuideHandler`, `guide-verification-status.ts` |

**Por qué no basta con anular.** Por cada guía anulada, el depósito presenta un oficio. En el sistema anterior la salida se editaba con la guía emitida y conservaba el número (`L/mod_salidas/modificarsalida.php`):

| Año | Guías | Editadas después de emitir | De ellas, 24 horas o más después |
| --- | --- | --- | --- |
| 2022 | 8.441 | 318 (3,8 %) | 28 |
| 2023 | 7.044 | 217 (3,1 %) | 8 |
| 2024 (hasta junio) | 2.986 | 96 (3,2 %) | 2 |

Base local `bodegas`, sin Colmotores. El legacy solo guarda la última edición de cada salida.

## 2. Decisiones

### Entrega A — Hora en Vigilancia › Ingreso

- **A1. Campo «Fecha y hora de ingreso»** en la esquina superior derecha de la tarjeta, donde marcaron los operarios. Los atajos «Enter registrar» y «Esc limpiar» bajan junto a los botones.
- **A2. Por omisión, la hora actual.** Avanza sola mientras no la toquen, y se guarda la del servidor al registrar. Si la cambian, queda fija y aparece «Usar la hora actual».
- **A3. Se escribe a mano** con `AppDatePicker` (`DEC-133`). `Enter` registra desde el campo.
- **A4. Después de registrar vuelve a la hora actual,** para que una hora vieja no pase al siguiente camión.
- **A5. Límites.** No acepta una hora futura (regla vigente, con 2 minutos de tolerancia). Regla nueva del API: tampoco una anterior a la última salida de esa misma placa. Sin otro límite hacia atrás, como en «Corregir».
- **A6. El aviso de éxito** dice la hora guardada y, si no es de hoy, también la fecha.

### Entrega B — «Editar guía»

- **B1. Acción «Editar guía»** en el botón «Acciones» de Comercio Exterior (y Admin), con la salida «Confirmada» o «Completada» y guía vigente. Conserva el número, el estado de la salida y el cobro.
- **B2. Qué se edita:** productos y cantidades de los mismos depósitos, vehículo, conductor, empresa de transporte, ciudad y dirección de destino, y observaciones.
- **B3. Qué no se edita:** tipo de salida, depósitos, tiquetes, orden del cliente, fecha de salida, firmante y cobro. Para eso se anula. Un depósito de la salida no puede quedar sin mercancía.
- **B4. También después de que el camión salió,** sin límite de tiempo, como en el sistema anterior.
- **B5. Motivo opcional,** con motivo automático si queda vacío (`DEC-132`): «Automático: corrección de cantidad y conductor de la guía S00123.».
- **B6. El inventario se mueve solo por la diferencia:** lo que baja regresa al depósito (`GoodsExitReversal`) y lo que sube se descuenta (`GoodsExit`), con las mismas validaciones de disponible y nacionalizado. Un depósito cerrado que recupera mercancía se reabre, y uno que queda en cero se cierra, con el recálculo de almacenamiento que ya existe.
- **B7. Bodega.** Si ya registró el cargue, lo cargado de las líneas corregidas pasa a la cantidad nueva y lo devuelto queda «Por ubicar». Si no lo ha registrado, ve las cantidades nuevas.
- **B8. Báscula.** El pesaje no cambia: si el camión se volvió a pesar, Báscula lo corrige como hoy. El formulario lo recuerda, y el peso despachado se reparte de nuevo entre las líneas.
- **B9. Saldos de la guía.** Se recalculan los de la guía corregida. Las guías posteriores del mismo producto conservan los que imprimieron.
- **B10. Datos que dependen de otros.** Si cambia el destino, el vencimiento se recalcula. Si firma el conductor y cambia el conductor, cambia el nombre del firmante.
- **B11. El PDF sale corregido y sin marca,** con el mismo número. El antes y el después quedan en Auditoría.
- **B12. Dos personas a la vez.** Si otra persona corrigió la guía mientras tanto, el segundo guardado se rechaza y pide recargar.

### Entrega B — El QR dice qué se corrigió (propuesta del usuario)

- **B13. El QR lleva la versión del papel.** Cada corrección sube la versión de la guía, y el PDF que se descarga después lleva la nueva dentro de su firma. Así no hace falta saber si alguien reimprimió ni si el camión ya salió: el papel leído dice cuál es.
- **B14. Papel anterior a la corrección:** franja ámbar «GUÍA VIGENTE · CORREGIDA», con la fecha y hora de la corrección, y una tabla «Dato», «Dice el papel», «Dato correcto». Compara la versión impresa con la actual, aunque haya varias correcciones en medio.
- **B15. Papel al día:** la página de siempre, en verde y sin aviso.
- **B16. El texto de cotejo cambia en el papel corregido.** Hoy diría que la guía no es válida. Pasa a: «Este papel se imprimió antes de una corrección. La guía es válida con los datos de la columna “Dato correcto”.».
- **B17. Sin datos personales** (`DEC-007`, `DEC-060`), porque la página es pública. Cantidades, productos, destino y vencimiento se muestran con su valor; la placa, parcialmente oculta; conductor, empresa de transporte, dirección y observaciones, solo como «Corregido». El motivo nunca se muestra.
- **B18. Las guías ya impresas siguen sirviendo.** Su QR no cambia y cuenta como versión 1.
- **B19. Con código de barras** (`GUIDE_CODE_TYPE = BARCODE`) no hay página que consultar. Al guardar, el aviso dice que hay que entregar el papel nuevo.

### Entrega B — Anular una salida completada

- **B20. «Anular guía» también con la salida «Completada»,** si ningún camión de la salida tiene registrada su salida por Vigilancia. Si ya salió, se bloquea: «El camión ABC123 ya salió: corrija con “Editar guía”.».
- **B21. Se conservan el cargue y el pesaje,** como hoy en una confirmada: al emitir la guía nueva, la salida vuelve a quedar completada. La salida de patio sí se borra, y Bodega la registra cuando el camión salga.
- **B22. Anular sigue pidiendo motivo.**

## 3. Contrato

| N.º | Cambio |
| --- | --- |
| C1 | `POST entry-logs`: sin cambio de forma. 400 nuevo: «La fecha de ingreso no puede ser anterior a la última salida del camión ({fecha}).» |
| C2 | `PUT exits/{id}/guide` (`ForeignTradeAccess`): `expectedRevision`, `lines[]` (`warehouseStorageProductId`, `cargoUnitId?`, `quantity`), `vehicleId`, `driverId`, `carrierCompanyId?`, `destinationCityId`, `destinationAddress?`, `observations?`, `reason?` (hasta 500). Responde la salida. 409 si la versión cambió o la guía está anulada; 400 sin cambios |
| C3 | `GET exits/{id}`, `GET exits` y `GET exits/guides`: la guía suma `revision`, `lastCorrectedAt` y `lastCorrectedByName` |
| C4 | `GET exits/available-stock?exceptExitId=`: si esa salida ya tiene guía, lo que ella despachó cuenta como disponible |
| C5 | `GET public/dispatch-guides/verify/{token}`: suma `correction` (nulo si el papel está al día), con `correctedAt` y `changes[]` (`field`, `printed?`, `current?`) |
| C6 | `GET exits/{id}/reopen-preview` y `POST exits/{id}/reopen`: aceptan la completada según B20 |

**Token del QR.** La versión 1 conserva el formato actual (43 caracteres). Desde la 2, el token es `Base64Url(Id ‖ versión de 2 bytes ‖ HMAC de los dos)`, de 46 caracteres. Alterar la versión invalida la firma y responde el mismo 404.

**Datos.** `dispatch_guides.revision` (entero, 1 por omisión) y la tabla `dispatch_guide_corrections`: guía, versión reemplazada, copia de los datos impresos en `jsonb`, motivo, quién y cuándo. No es una tabla de auditoría: es la versión del documento que la página pública necesita comparar. La copia guarda los Id del conductor y de la transportadora, no sus nombres.

## 4. Fases

| Fase | Contenido |
| --- | --- |
| **A · BE y FE** | A1 a A6. Regla de la última salida en `OperationalDateRules` y `CreateEntryLogHandler`; campo en `entries/index.vue` |
| **B · BE-1** | B20 a B22: `ExitStateRules.ReopenBlocker` con los camiones de la salida, `GoodsExit.Reopen` y la vista previa |
| **B · BE-2** | B1 a B12: migración, `CorrectGuideCommand`, diferencia pura de líneas (`GuideCorrectionPlan`), movimientos por diferencia, saldos, C2 a C4 y el texto del aviso de cambio de conductor o placa, que hoy pide reabrir la salida |
| **B · BE-3** | B13 a B19: token con versión, comparación pura (`GuideRevisionDiff`) y C5 |
| **B · FE-1** | «Editar guía» sobre el formulario de la salida, con lo no editable en solo lectura y el resumen de cambios; aviso final con «Descargar guía»; marca «Corregida» en la tabla de guías; «Anular guía» en completadas |
| **B · FE-2** | Página pública: franja ámbar, tabla de tres columnas y texto de cotejo, también en celular |
| **I** | Pruebas de lo tocado, `yarn typecheck`, `yarn build`, lint, prueba en el navegador, `DEC-135`, CHANGELOG, `contexto/estado.md`, capítulos 2, 4 y 5 del manual y los videos que cambien |

BE-1 y BE-2 van en orden, porque tocan los mismos archivos. BE-3 sigue a BE-2 por la migración.

## 5. Casos de prueba

| N.º | Caso | Resultado |
| --- | --- | --- |
| 1 | Tres camiones con 10:53, 10:54 y 10:55 | Quedan en ese orden; después de cada uno, el campo vuelve a la hora actual |
| 2 | Registrar sin tocar la hora | Hora del servidor |
| 3 | Hora futura, o anterior a la última salida de la placa | 400 con el motivo |
| 4 | Sobrepeso: completada de 100, se corrige a 90 | Mismo número; 10 regresan al depósito, «Por ubicar»; sigue completada; el cobro no cambia |
| 5 | Subir a más de lo disponible o de lo nacionalizado | 400, sin mover nada |
| 6 | Bajar en un depósito ya cerrado | El depósito se reabre y su almacenamiento se recalcula |
| 7 | Leer el QR del papel de 100 | Ámbar: 100 en el papel, 90 correcto, con fecha y hora |
| 8 | Leer el QR del papel de 90 | Verde, sin aviso |
| 9 | Dos correcciones y se lee el primer papel | Compara el primero con el actual |
| 10 | Cambiar el conductor y leer el papel viejo | «Conductor: corregido», sin nombres |
| 11 | Guía impresa antes de este cambio, corregida después | Su QR abre y muestra la corrección |
| 12 | Token con la versión alterada | 404, el mismo mensaje de siempre |
| 13 | Anular una completada con el camión en el depósito | Vuelve a «Borrador» con su cargue y su pesaje; al emitir la nueva queda completada |
| 14 | Anular una completada cuyo camión ya salió | Bloqueada, con el camión y la salida sugerida |
| 15 | Anular una global con la salida de patio registrada | Vuelve a «Borrador»; la salida de patio se registra de nuevo |
| 16 | Consolidada con un cobro por depósito, se corrige una cantidad | Las facturas no cambian; el ZIP por depósito sale corregido |
| 17 | Dos personas corrigen la misma guía | La segunda recibe 409 y recarga |

## 6. Riesgos

- **La aceptación de la autoridad no depende del sistema.** El cliente debe confirmar que una guía corregida, con su corrección visible en el QR, le evita el oficio.
- **La corrección es pública:** la ve cualquiera que lea el papel. Por eso B17 deja fuera los datos de personas.
- **Pesaje y guía pueden diferir** si Báscula no corrige el peso después de descargar. B8 lo recuerda, pero no lo obliga.
- **Corregir después de facturar el almacenamiento** no cambia una factura ya emitida: rige el recálculo de hoy al devolver mercancía.
- **Staging necesita `migrate`** en la entrega B.

## 7. Fuera de alcance

- La confirmación de Bodega queda como está: el inventario baja cuando Comercio Exterior confirma, y ese paso no frena la guía ni la salida del camión.
- El motivo opcional en Báscula ya está en staging desde la `v1.0.0-rc.20` (`DEC-132`).

## 8. Cierre de la ejecución (2026-12-29)

| Fase | Backend | Frontend |
| --- | --- | --- |
| A | `f085688c` | `b78f8762` |
| BE-1 · anular completadas | `013c2194` | — |
| BE-2 · «Editar guía» | `5cb044ec` | — |
| BE-3 · QR con la versión del papel | `66827137` | — |
| FE-1 y FE-2 · pantalla y página pública | `b74a1c89` | `76252926` |
| I | `ccca0e31`; CHANGELOG `5456d400` | `6827ea29`; CHANGELOG `d5996590` |

`ac/editar-guia` incluye la entrega A: las dos se pueden fusionar juntas. La migración es `20261229165914_AddDispatchGuideCorrections`, aplicada solo en local.

**Pruebas**

- **Backend:** `Wms.Tests`, 5.027 en verde. Integración completa, 1.787 en verde (479, 515 y 793), corrida sobre `b74a1c89`. Después del último arreglo (`ccca0e31`) se repitieron las de salidas y guía: 94 en verde. Sin cambios de modelo pendientes.
- **Frontend:** 2.748 en verde (345 archivos), `yarn typecheck` sin errores y `yarn build` correcto. Lint: ningún error nuevo; de los archivos tocados, solo `GalleryExitsStage.vue` conserva un import duplicado, anterior al cambio.
- **Navegador, en local, con Vigilancia y Comercio Exterior:** la hora escrita a mano y su vuelta a la actual; dos guías completadas corregidas (cantidad, destino y conductor); el PDF nuevo; el QR del papel viejo y el del papel nuevo, leídos de los PDF; el diálogo de «Anular guía» en una completada, sin confirmarlo. También en celular.
- **Solo en pruebas automáticas:** el rechazo cuando dos personas corrigen la misma guía, la hora anterior a la última salida, confirmar la anulación de una completada y el bloqueo cuando el camión ya salió.

**Corregido durante la ejecución**

- El aviso al guardar decía que el papel viejo servía aunque la guía saliera con código de barras, cuando al ambiente le falta la clave del QR. Ahora mira el código que de verdad se imprime.
- El motivo del movimiento de inventario respeta su límite de 500 caracteres.

**Para tener en cuenta**

- La guía impresa no trae la dirección de destino. Si se corrige, el QR del papel viejo la muestra como «Corregido» (B17).
- Si una segunda corrección devuelve la guía a lo que dice un papel, ese papel sale en verde: sus datos son los vigentes (B14).
- Los videos 4.1 y 7.10 y sus imágenes del manual se regrabaron sobre la `v1.0.0-rc.21` el 2026-12-29 (`planes/sprint-12/videos-y-manual/`, fila «Repaso de la rc.21»). Publicados en la Ayuda ese mismo día, con la aprobación del usuario.
- La página del QR tiene una columna «Unidad» que siempre sale con «—»: la API dejó de enviar ese dato en la fase 2 (`9bb205b6`). Es anterior a este plan; el usuario decidió dejarla igual (2026-12-29).

**QA y fusión (2026-12-29)**

- El usuario la probó en local y pidió fusionar. `ac/editar-guia` entró en `develop` con `--no-ff`: BE `0c6fd471`, FE `eb6cd58c`. `develop` no se había movido, así que el contenido es el de la rama.
- Pruebas repetidas sobre `develop`: `Wms.Tests` 5.027 e integración completa 1.787 en verde (479, 302, 522 y 484), sin cambios de modelo pendientes; frontend 2.748 en verde, `yarn typecheck` y `yarn build` correctos.
- En staging como `v1.0.0-rc.21` desde el 2026-12-29, con la aprobación del usuario: `planes/sprint-12/despliegues/registro-despliegue-rc21-2026-12-29.md`.
