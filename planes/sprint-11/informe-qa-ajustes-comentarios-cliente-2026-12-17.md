# Informe de la fase I — Ajustes por los comentarios del cliente (compuertas, QA en el navegador y documentos)

> **Fecha de corte:** 2026-12-17. **Plan:** `planes/sprint-11/plan-cerrado-ajustes-comentarios-cliente-2026-12-17.md` (fase I, con P1 = A y P2 = A). **Decisión:** `DEC-124`.
> **Código probado:** rama `ac/ajustes-comentarios-cliente`, publicada en los dos repos, sin cambios en esta fase.
> - **BE `83224c79`:** BE-1.
> - **FE `ae2974d`:** FE-1 (`c2633e3`) y FE-2 (`ae2974d`).
>
> Referencia «antes»: `develop` BE `cc93fa69` y FE `0ab286c` (base del plan). Su código es el mismo que midió la fase I de `DEC-123`: entre esa fusión y la base solo cambió el `CHANGELOG.md` de cada repo.
> **Ambiente:** local, con la base `wmsdb` (Docker, puerto 5433). El API de la rama en `http://localhost:5298` y el frontend de la rama en `http://localhost:3019` (dev server), con entradas propias en `.claude/launch.json` (`wms-api-comentarios` y `wms-frontend-comentarios`). Los puertos del usuario (5281/3000, 5296/3016 y 5297/3018) no se tocaron. Navegador integrado a 1440 × 900. **Los dos servidores de esta fase se detuvieron al terminar.**
> **Migraciones:** ninguna en este plan; `has-pending-model-changes` sale limpio. No se tocaron `wms_capacitacion`, `wms_ensayo_df` ni staging.
> **Usuarios:** `c_exterior`, `facturacion`, `bascula` y `admin` en el navegador; `c_exterior` y `admin` por el API. Sin contraseñas en este documento.
> **Datos:** preparados con la app; las consultas SQL fueron de solo lectura.
> **Evidencias:** `planes/sprint-11/evidencias-ajustes-comentarios-cliente/` (38 capturas).
> **Sin fusionar en `develop` ni desplegar:** esperan la QA y la aprobación del usuario.
> **Adenda §10 (fase I-2, 2026-12-17):** imprimir desde la tabla de depósitos, en FE `f8a520f` (FE-3). Su QA y sus compuertas están en §9.

## 1. Compuertas (suite completa)

| Compuerta | Antes (`develop`) | Después (BE `83224c79`, FE `ae2974d`) | Resultado |
| --- | --- | --- | --- |
| `dotnet build Wms.sln` | 0 errores, 244 avisos | **0 errores, 244 avisos** | Verde |
| `dotnet ef migrations has-pending-model-changes` | Limpio | **Limpio** («No changes have been made to the model since the last migration.») | Verde |
| `dotnet test Wms.Tests` | 4096 de 4096 | **4111 de 4111** (+15, de BE-1) | Verde |
| `dotnet test Wms.IntegrationTests` | 1381 de 1381 | **1384 de 1384**, 9 min 45 s, sin intermitentes | Verde |
| `yarn test` | 2022 en 280 archivos | **2047 de 2047** en 284 archivos, exit 0 | Verde |
| `yarn typecheck` | 0 | **0** `error TS`, exit 0 | Verde |
| `yarn lint` | 954 problemas: 395 errores, 559 avisos | **953 problemas: 394 errores, 559 avisos**, exit 1 | Un error menos (FE-1) |
| `yarn build` | Exit 0 | **Exit 0** («Build complete!») | Verde |

- Las cifras «antes» son las de la fase I de `DEC-123`, sobre el mismo código (ver la cabecera).
- `yarn test` y `yarn build` se corrieron con el dev server detenido. Los dos intermitentes conocidos de integración (`WeighbridgeHistoryTests.Exits_HaveTheLegacyColumns`, `ExitGuideChargeTests.GuideServiceInactive_Returns409`) pasaron en esta corrida.

## 2. Contrato real

- **Confirmar sin tipo:** `GET` de los requisitos de confirmación de los depósitos en Borrador no lista `MERCHANDISE_TYPE` en ninguno (QA-CC-01).
- **D14, por el API, como `c_exterior`:** `PUT foreign-trade/entries/{id}` de la entrada de QAB502 (2026BA00020, confirmado, tara del repesaje 17.000) con `tareWeight` 16.500 → **400** «Comercio Exterior no corrige la tara del repesaje: la corrige Báscula con «Modificar pesaje».»; la entrada no cambió (QA-CC-10).
- **Fecha del pesaje, por el API, como `admin`:** `PATCH weighbridge/{ciclo}/weighing-date` con `reason` vacío → 400 «La razón de modificación es requerida»; con «corto» → 400 «La razón debe tener al menos 10 caracteres» (QA-CC-06). La app no tiene un botón para este endpoint (observación 5).
- **Respaldo del motivo:** con los cambios sin motivo, los pesajes guardan `weight_modification_reason` «Corrección en el registro de báscula» (Corregir, Modificar pesaje) y la entrada «Corrección del ingreso del camión {placa} (Báscula)» (Editar), como fijó BE-1.

## 3. QA en el navegador

### 3.1 Datos

- **Usados:** 2026BA00014 (QFSLH0, Cliente A QA I07; Borrador sin tipo, se completó y confirmó); 2026BA00007 (BGT345, tiquete 2026T00011); la salida UGU123 (2026T00050, 2026SM00025); el solo báscula QCP602 (2026T00056); el ciclo de inspección de QAF404 (2026INSP00002, 2026T00026); la entrada de QPP602 (2026T00067, solo se abrió); 2026BA00013 (IBA2021, sin repesaje); 2026BA00021 (QAB503, con repesaje; no se guardó); 2026BA00020 (QAB502, con repesaje, confirmado).
- **Creados con la app:** la tasa semanal 4.000 COP/USD del 17/12/2026 al 23/12/2026 (faltaba y la pedía el modal «Tasa de cambio vencida»); el ingreso de Vigilancia de QCC601 con su registro de Báscula (2026T00068, depósito 2026BA00036) y su cobro de contado de $ 26.250 a consumidor final, **anulados** en QA-CC-06 (el depósito 2026BA00036 quedó anulado por quedar sin camiones).
- **Cambiados:** 2026BA00014 confirmado y con tipo «CAFÉ EN GRANO»; BGT345 indicador 32.000 → 32.200; UGU123 P. al salir 50.000 → 50.100; QCP602 pesaje 31.250 → 31.300; QAF404 pesaje 1 30.000 → 30.250; IBA2021 indicador 50.520 → 50.540 y mercancía 32.020 → 32.000 (tara 18.540); QAB502 tara del repesaje 17.000 → 16.800.
- **Para la QA del usuario, sin tocar:** 2026BA00026 (QAB508, Borrador sin tipo, sin repesaje) para QA-CC-01; 2026BA00025 (QAB507, Borrador sin tipo, con repesaje) y 2026BA00030 (QOB603, Borrador, con repesaje) para QA-CC-09; 2026BA00012 (GTR345, Borrador) y las entradas XAI1204 y PUB010 de 2026BA00013 para QA-CC-08.

### 3.2 Casos

| Caso | Resultado | Qué se vio | Evidencia |
| --- | --- | --- | --- |
| QA-CC-01 | PASA | Como `c_exterior`, 2026BA00014: «Tipo de mercancía» con la ayuda «Opcional. Si queda vacío, lo asigna Facturación.»; con importador, agencia, valor CPI y moneda, «Datos principales» quedó «Al día» sin tipo; «Confirmar» dijo «El depósito cumple los requisitos para confirmar.» y confirmó | `qa-cc-01-ayuda-tipo-opcional.jpg`, `qa-cc-01-datos-principales-al-dia-sin-tipo.jpg`, `qa-cc-01-confirmar-cumple-requisitos-sin-tipo.jpg`, `qa-cc-01-confirmado-sin-tipo.jpg` |
| QA-CC-02 | PASA | Como `facturacion`, «Depósitos sin cliente o tipo» mostró 2026BA00014 con «Sin tipo» (el aviso pasó de 31 a 30 al asignarlo). Con «CAFÉ EN GRANO»: «Guardado · factura del período recalculada.»; el período pasó del mínimo ($ 0) a la regla de Importación no perecedera y el borrador a $ 73.202,85 (observación 1) | `qa-cc-02-facturacion-sin-tipo.jpg`, `qa-cc-02-tipo-asignado-periodo-recalculado.jpg` |
| QA-CC-03 | PASA | Como `bascula`, «Editar» de BGT345 (ciclo completo) no tiene «Motivo de la corrección»; indicador 32.000 → 32.200 guardó «Registro corregido.»; la base guardó el peso original y el motivo fijo | `qa-cc-03-editar-entrada-sin-motivo.jpg`, `qa-cc-03-registro-corregido.jpg` |
| QA-CC-04 | PASA | «Corregir» de la salida UGU123 y del solo báscula QCP602, con el ciclo completo, sin campo de motivo (aviso gris: «Cambiar la placa o la fecha pide motivo.»); los dos guardaron («Corrección guardada.») | `qa-cc-04-corregir-salida-sin-motivo.jpg`, `qa-cc-04-salida-correccion-guardada.jpg`, `qa-cc-04-corregir-solo-bascula-sin-motivo.jpg`, `qa-cc-04-solo-bascula-correccion-guardada.jpg` |
| QA-CC-05 | PASA | «Modificar Pesaje 1 (Bruto)» de QAF404 sin «Razón de la modificación»: 30.000 → 30.250, «Modificación exitosa». «Pesajes del ciclo» muestra solo el peso nuevo en la pantalla completa del ciclo, en la fila expandida del historial (BGT345: 32.200) y en «Ver pesaje» del depósito en CE (2026BA00007): sin peso tachado ni «Corregido» (0 elementos tachados en la página). Administración › Auditoría lista las cuatro correcciones; el detalle del pesaje muestra `Weight` 30000 → 30250 y `OriginalWeight` 30000 | `qa-cc-05-modificar-pesaje-sin-razon.jpg`, `qa-cc-05-ciclo-pantalla-completa-sin-tachado.jpg`, `qa-cc-05-historial-fila-sin-tachado.jpg`, `qa-cc-05-detalle-entrada-ce-sin-tachado.jpg`, `qa-cc-05-auditoria-lista.jpg`, `qa-cc-05-auditoria-peso-anterior.jpg` |
| QA-CC-06 | PASA | «Anular pesaje» de QCC601 (entrada cobrada): pide motivo, con «Prueba» marca «El motivo de la anulación debe tener entre 10 y 500 caracteres.» y el botón sigue apagado; con un motivo válido anuló el pesaje, el camión del depósito, el depósito y el cobro de $ 26.250 («Para revisión de Facturación»). «Corregir» de UGU123 cambiando la placa pide «Motivo de la corrección» y sin él responde «Indique el motivo de la corrección (de 10 a 500 caracteres).» (se canceló). La sección 1 «Vigilancia» de «Editar» (QPP602, ciclo completo, `admin`) pide «Motivo de la corrección *» (se canceló). La fecha del pesaje pide razón por el API (§2) | `qa-cc-06-anular-pide-motivo-minimo.jpg`, `qa-cc-06-pesaje-y-cobro-anulados.jpg`, `qa-cc-06-corregir-placa-pide-motivo.jpg`, `qa-cc-06-corregir-placa-mensaje-motivo.png`, `qa-cc-06-seccion-vigilancia-pide-motivo.jpg` |
| QA-CC-07 | PASA | Bandeja de `admin`: «Modificación de Peso en Báscula» con «El usuario bascula corrigió el ingreso del camión BGT345 del depósito 2026BA00007: peso del indicador.» y «El usuario bascula modificó el primer peso del ciclo 60fe63ce... Peso original: 30.000,00 kg, Nuevo peso: 30.250,00 kg.», sin «Razón». La salida y el solo báscula, igual («…: repesaje.», «…: primer peso.»). En `wmsdb` el tipo lo reciben solo los administradores (observación 2) | `qa-cc-07-admin-aviso-ingreso-sin-razon.jpg`, `qa-cc-07-admin-aviso-modificar-pesaje-sin-razon.jpg`, `qa-cc-07-roles-que-reciben-el-aviso.jpg` |
| QA-CC-08 | PASA | «Editar ingreso» de IBA2021 (2026BA00013, sin repesaje): la tara es texto «Calculada» («P. indicador − P. mercancía»), no un campo; P. mercancía 32.020 → 32.000 llevó la tara de 18.500 a 18.520; indicador 50.520 → 50.540 llevó la tara a 18.540 sin mover la mercancía; guardó («Ingreso corregido»). Levantes: el «Ingreso» en peso de 2026BA00013 pasó de 96.050 a **96.030 kg** (saldo −20 kg, observación 3) | `qa-cc-08-levantes-antes.jpg`, `qa-cc-08-tara-calculada-solo-lectura.jpg`, `qa-cc-08-mercancia-recalcula-tara.jpg`, `qa-cc-08-indicador-recalcula-tara.jpg`, `qa-cc-08-ingreso-corregido.jpg`, `qa-cc-08-levantes-despues.jpg` |
| QA-CC-09 | PASA | «Editar ingreso» de QAB503 (2026BA00021, con repesaje): la tara muestra 17.000 «Repesaje» («se corrige con «Modificar pesaje»») y no cambia; indicador 32.000 → 32.100 llevó la mercancía a 15.100; P. mercancía aceptó 19.000 y mostró «Sugerido: 15.100 kg · neto del repesaje» con «Usar», que copió 15.100. No se guardó | `qa-cc-09-tara-repesaje-fija.jpg`, `qa-cc-09-indicador-recalcula-mercancia.jpg`, `qa-cc-09-mercancia-editable-sugerido.jpg`, `qa-cc-09-usar-copia-neto.jpg` |
| QA-CC-10 | PASA | API de CE con otra tara del repesaje → 400 con el mensaje de D14 (§2). En la pantalla del ciclo de QAB502 (2026BA00020, confirmado), «Modificar Pesaje 2 (Tara)» 17.000 → 16.800 guardó («Peso actualizado a 16.800 kg»); el API de la entrada devuelve tara 16.800 (real), neto físico 15.200 y la mercancía declarada 20.000 sin cambio | `qa-cc-10-modificar-tara-repesaje.jpg`, `qa-cc-10-tara-corregida-por-bascula.jpg` |

## 4. Defectos

Ninguno en el código del plan. No se tocó código en esta fase.

## 5. Observaciones (sin cambio; para el usuario)

1. **Sin tipo, el almacenamiento puede salir en $ 0.** Con el tipo vacío, el resolvedor no sabe si la mercancía es perecedera y solo aplica las reglas que no distinguen perecibilidad; en 2026BA00014 la regla de Importación es para no perecederos, así que el período quedó en el mínimo ($ 0) con su aviso hasta que Facturación asignó el tipo. Es el comportamiento anterior a D57 (D3) y Facturación lo ve en «Depósitos sin cliente o tipo»; lo nuevo es que ahora un depósito puede confirmarse así.
2. **El aviso «Peso modificado» no llega a Comercio Exterior en `wmsdb`.** El plan (D10) dice «a CE y Admin», pero el tipo `WeightModified` se sembró solo para Administración (migración `AddNotificationTypes`) y así está en `wmsdb`; quién lo recibe se cambia en Administración › Notificaciones, sin código. La descripción del tipo todavía dice «corrige con motivo el ingreso»: es dato de una migración y no se tocó. Si el usuario quiere que CE lo reciba en staging, basta con agregar el rol allí.
3. **Corregir la mercancía de un depósito ya nacionalizado deja un saldo en peso negativo.** En 2026BA00013 (nacionalizado al 100 %) bajar 20 kg dejó el saldo en −20 kg y la etapa Levantes en «Diferencia de peso». Es lo esperable de D15 (el ingreso es la suma de la mercancía); la cantidad no cambia.
4. **Desvíos ya aceptados que se ven en pantalla:** «Modificar pesaje» acepta una razón corta si llega por el API (sin mínimo de 10); «Editar» sin motivo guarda «Corrección del ingreso del camión {placa} (Báscula)»; «Corregir» no muestra el motivo con el ciclo abierto aunque cambien la placa o la fecha (el API no lo pide); el texto nuevo «Indique el peso de la mercancía.».
5. **La fecha del pesaje no tiene botón en la app.** `PATCH weighbridge/{id}/weighing-date` existe y sigue pidiendo razón (D7), pero ninguna pantalla lo llama; lo que se ve en la página del ciclo es «Editar fecha de ingreso» del depósito. Es anterior a este plan.
6. **Probado como `admin`** donde el caso no exigía otro rol (Vigilancia en «Editar», notificaciones, «Modificar pesaje» de la tara, «Editar ingreso» de CE); `admin` tiene los roles Báscula y Comercio Exterior y el API aplica las mismas reglas de actor.

## 6. Documentos

- **`contexto/decisiones.md`:** nueva `DEC-124`, con D1 a D15 (P1 = A y P2 = A), los desvíos aceptados de BE-1, FE-1 y FE-2 y las cifras de esta fase.
- **Marcas de enmienda «*(enmendado por `DEC-124` …)*»:**
  - `planes/sprint-11/f08-operacion-facturas/plan-cerrado-f2-f08-ajustes-ronda-2-2026-12-01.md`: D57; y su registro en `plan-cerrado-f2-f08-operacion-facturas-2026-11-28.md`;
  - `planes/sprint-11/f03-bascula/plan-cerrado-f2-f03-bascula-2026-11-24.md`: D35, el «Qué hace» y la fila `reason` de C-F03-16, y la fila de `QA2-F03-028`; `qa/casos-qa2-f03-bascula-2026-11-24.md`: `QA2-F03-028`;
  - `planes/sprint-11/f01-nucleo/plan-cerrado-f2-f01-nucleo-2026-11-21.md`: D30 y la petición de C-F01-92;
  - el peso tachado: `DEC-119` (viñeta del detalle en la fila) y `planes/sprint-11/plan-cerrado-ajustes-operario-bascula-2026-12-16.md` (D19);
  - el pendiente «Levantes: peso de ingreso ≠ legacy», marcado como resuelto en §8 de `planes/sprint-11/plan-cerrado-ajustes-bascula-ce-trazabilidad-2026-12-15.md`.
  - Los documentos de levantamiento y los informes de QA anteriores no se reescribieron.
- **`contexto/estado.md`:** el hito del 2026-12-17, con la rama sin fusionar ni desplegar.
- La sesión orquestadora registra §9 del plan y `planes/README.md`.

## 7. Lo que le queda por probar al usuario

- **Su QA en local** con la rama `ac/ajustes-comentarios-cliente` en los dos repos (API con `dotnet run --project Backend/wms-api/Wms.Api` y frontend con `yarn dev` en `Frontend/wms`, o las entradas `wms-api-comentarios` y `wms-frontend-comentarios` de `.claude/launch.json`, puertos 5298 y 3019). Esta fase no dejó nada corriendo.
  - **Tipo opcional:** confirmar 2026BA00026 (QAB508) sin tipo y verlo en Facturación › «Depósitos sin cliente o tipo».
  - **Correcciones sin motivo:** «Editar», «Corregir» y «Modificar pesaje» en cualquier camión con el ciclo completo, y que «Pesajes del ciclo» ya no tache el peso anterior.
  - **«Editar ingreso» de CE:** sin repesaje, en GTR345 (2026BA00012) o XAI1204/PUB010 (2026BA00013); con repesaje, en QAB507 (2026BA00025) o QOB603 (2026BA00030).
- **Las observaciones de §5**, en especial la 1 (depósitos confirmados sin tipo con base $ 0) y la 2 (si CE debe recibir el aviso «Peso modificado»).

## 8. Despliegue

Sin migraciones ni cambios de contrato. En staging, los depósitos que hoy esperan solo el tipo para confirmarse se podrán confirmar al desplegar. Va a `develop` y a staging solo con la aprobación del usuario.

## 9. Adenda §10 — Imprimir desde la tabla de depósitos (fase I-2)

> **Fecha de corte:** 2026-12-17. **Plan:** §10 del plan (D16 a D21, P3 = A). **Decisión:** `DEC-124`, ampliada.
> **Código probado:** rama `ac/ajustes-comentarios-cliente`, FE `f8a520f` (FE-3) y BE `83224c79`. El backend no cambió desde la fase I: no se repitieron sus suites. Sin commits de código en esta fase.
> **Ambiente:** el mismo de la fase I: `wmsdb`, API de la rama en 5298 y frontend en 3019 (`wms-api-comentarios` y `wms-frontend-comentarios`). Los puertos del usuario (5281/3000, 5296/3016, 5297/3018) no estaban corriendo y no se tocaron. Navegador integrado a 1440 × 900 y a 375 × 812. **Los dos servidores se detuvieron al terminar.**
> **Usuario:** `c_exterior`, con el formulario de inicio de sesión. Sin contraseñas en este documento.
> **Cómo se leyeron los PDF:** en la página se interceptaron `window.open` y la descarga para leer el nombre, el tipo y el tamaño del archivo, sin abrir pestañas ni guardar archivos.

### 9.1 Compuertas del frontend (suite completa)

| Compuerta | Antes (fase I, FE `ae2974d`) | Después (FE `f8a520f`) | Resultado |
| --- | --- | --- | --- |
| `yarn test` | 2047 en 284 archivos | **2056 de 2056** en 285 archivos, exit 0 (+9 del spec nuevo del diálogo) | Verde |
| `yarn typecheck` | 0 | **0** `error TS`, exit 0 (solo el aviso conocido de `vue-router/volar`) | Verde |
| `yarn lint` | 394 errores, 559 avisos | **394 errores, 559 avisos** (953 problemas), exit 1; ninguno en los archivos de FE-3 | Sin cambio |
| `yarn build` | Exit 0 | **Exit 0** («Build complete!») | Verde |

Las cuatro se corrieron con el dev server detenido. Las suites del backend no se repitieron: BE sigue en `83224c79`, el mismo código que midió la fase I (§1).

### 9.2 Datos

- **Usados** (leídos con consultas de solo lectura en `wmsdb`):
  - **importación con camiones:** 2026BA00023 (Confirmado; QAB505 · 2026T00044 y QCP501 · 2026T00059);
  - **anulado:** 2026BA00031;
  - **exportación:** 2026EXP00002 (Borrador; QF4ZG1 · 2026T00031);
  - **inspección:** 2026INSP00003 (Borrador; QAF401 · 2026T00018);
  - 2026BA00024 solo se abrió, para la vista sin camiones simulada.
- **Cambiados por imprimir** (solo sube el registro de impresiones): 2026BA00023, de 0 a 4 impresiones (una etiqueta y tres tarjetas); 2026EXP00002 y 2026INSP00003, una etiqueta y una tarjeta cada uno (INSP00003, otra tarjeta desde la fila expandida). Los PDF del depósito no se registran.
- **Creados:** ninguno.
- **Sin tocar:** los datos que la fase I dejó al usuario (2026BA00026, 2026BA00025, 2026BA00030, 2026BA00012 y 2026BA00013).
- **No preparable:** un depósito vivo (no anulado) sin camiones. La app anula el depósito cuando su último camión se anula (F3-08, `WeighbridgeEntryVoider`). Solo los depósitos migrados del legacy quedan confirmados sin camiones, y `wmsdb` no tiene ninguno. Crearlos exige la importación legacy de Administración, fuera del alcance.

### 9.3 Casos

| Caso | Resultado | Qué se vio | Evidencia |
| --- | --- | --- | --- |
| QA-CC-11 | PASA | Importación, pestaña Confirmado, 2026BA00023. El botón de la fila conserva `pi pi-print` y su tooltip es «Imprimir etiqueta o PDF». Abre «Imprimir · Depósito 2026BA00023» con «Etiqueta del depósito», «Tarjeta por vehículo» (QAB505 · 2026T00044 · 100 y QCP501 · 2026T00059 · 6, como el detalle) y «PDF del depósito». Salieron `etiqueta_2026BA00023.pdf`, `tarjeta_QAB505.pdf`, `tarjeta_QCP501.pdf` y `deposito_2026BA00023.pdf`, todos `application/pdf`, con el Id de la ruta (`foreign-trade/imports/{id}/label?action=print`, `…/entries/{entryId}/label?action=print` y `…/pdf`, 200), y el diálogo siguió abierto. El detalle pasó de «Etiqueta sin imprimir» a «Etiqueta impresa 3 veces» (observación 1). A 375 px el diálogo mide 356 px (`95vw`), sin desbordarse, y el PDF también se descarga | `qa-cc-11-detalle-etiqueta-sin-imprimir-antes.png`, `qa-cc-11-boton-imprimir-etiqueta-o-pdf.jpg`, `qa-cc-11-dialogo-tres-secciones.png`, `qa-cc-11-dialogo-abierto-tras-imprimir.jpg`, `qa-cc-11-detalle-etiqueta-impresa-despues.png`, `qa-cc-11-celular-acciones-de-la-fila.jpg`, `qa-cc-11-celular-dialogo.jpg` |
| QA-CC-12 | PASA (el texto sin camiones, con una respuesta simulada) | **Anulado:** 2026BA00031 ofrece el botón en la pestaña Anulado. Su diálogo trae solo «PDF del depósito» (sin las secciones de etiqueta ni de camiones) y no consulta los camiones; `deposito_2026BA00031.pdf` se descarga. Probado a 375 px y a 1440 px. **Sin camiones:** no se puede preparar con datos reales (§9.2). Con el diálogo de 2026BA00024 abierto, se vació en la página la caché de su consulta de camiones, y la sección mostró «El depósito todavía no tiene vehículos.» (`vehicle-card-list-empty`). Lo cubre además el caso 5 de `DepositPrintDialog.spec.ts` | `qa-cc-12-celular-anulado-solo-pdf.jpg`, `qa-cc-12-anulado-solo-pdf.jpg`, `qa-cc-12-sin-camiones-respuesta-simulada.png` |
| QA-CC-13 | PASA | **Exportación** (2026EXP00002) e **Inspección** (2026INSP00003): el mismo diálogo, con las tres secciones; la etiqueta, la tarjeta y el PDF salieron con el nombre de cada uno y con las rutas `foreign-trade/exports/{id}/…` y `foreign-trade/inspections/{id}/…` (200), sin cerrar el diálogo; a 375 px, en Inspección, el título largo pasa a dos líneas sin desbordarse. **Fila expandida** de 2026INSP00003: sigue «Tarjeta del vehículo» en el camión y descarga `tarjeta_QAF401.pdf`. **Detalle** de 2026BA00023: «Acciones» sigue con «Imprimir etiqueta del depósito», «Imprimir tarjeta por vehículo» y «Descargar PDF del depósito»; «Imprimir tarjeta por vehículo» abre el diálogo de siempre (placa · tiquete · cantidad e «Imprimir») e imprime `tarjeta_QCP501.pdf` sin cerrarse; igual a 375 px | `qa-cc-13-exportacion-dialogo.jpg`, `qa-cc-13-inspeccion-dialogo.jpg`, `qa-cc-13-celular-inspeccion-dialogo.jpg`, `qa-cc-13-fila-expandida-tarjeta-del-vehiculo.jpg`, `qa-cc-13-detalle-menu-acciones.jpg`, `qa-cc-13-detalle-imprimir-tarjeta-por-vehiculo.jpg`, `qa-cc-13-celular-detalle-tarjeta-por-vehiculo.jpg` |

### 9.4 Defectos

Ninguno en el código de la adenda. No se tocó código en esta fase.

### 9.5 Observaciones (sin cambio; para el usuario)

1. **«Etiqueta impresa N veces» cuenta también las tarjetas por vehículo.** El conteo del detalle (`GetLabelPrintsQuery`) suma todas las impresiones del depósito, las de la etiqueta y las de cada tarjeta (`DEC-057`, D20). En 2026BA00023 una etiqueta y dos tarjetas dieron «3 veces». La ficha del depósito cuenta solo la etiqueta. Es anterior a la adenda.
2. **La cabecera del detalle no se refresca al imprimir una tarjeta.** Imprimir la etiqueta invalida el contador, pero una tarjeta no, ni desde el diálogo nuevo ni desde el detalle (en FE-2 tampoco lo hacía). La impresión sí se registra: 2026BA00023 mostró «4 veces» al recargar. Es anterior a la adenda.
3. **En el celular, la tabla de depósitos no tiene vista de tarjetas.** `DepositListTable.vue` no activa `mobileCards`: a 375 px la tabla se desplaza en horizontal y el botón está en la columna «Acciones», al final. El diálogo sí se ajusta (`95vw`). Es anterior a la adenda.

### 9.6 Lo que le queda por probar al usuario

- **En local, con la rama** (las mismas entradas de `.claude/launch.json`, puertos 5298 y 3019):
  - en Importación, «Imprimir etiqueta o PDF» de un depósito con camiones: la etiqueta, una tarjeta y el PDF, sin que el diálogo se cierre;
  - un depósito anulado: solo el PDF;
  - Exportación e Inspección: el mismo diálogo.
- **Decidir sobre las observaciones 1 a 3** si alguna le estorba. Ninguna es de la adenda.
- **Despliegue:** sin migraciones ni cambios de backend. Va a `develop` y a staging con el resto de la rama, solo con su aprobación.

