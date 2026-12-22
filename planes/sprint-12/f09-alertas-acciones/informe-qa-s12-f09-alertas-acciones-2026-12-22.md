# Informe de la fase I — f09 Alertas y acciones visibles (integración y QA)

> **Fecha de corte:** 2026-12-22. **Plan:** `planes/sprint-12/f09-alertas-acciones/plan-cerrado-s12-f09-alertas-acciones-2026-12-21.md` (fase I). **Decisión:** `DEC-126`.
> **Código probado:** rama `s12/f09-alertas-acciones` de los dos repos, sin cambios en esta fase.
> - BE: `f2e9107c` (BE-1).
> - FE: `2b127441` (FE-1).
> - La rama ya contenía `develop` (BE `14f65da1`, FE `50b169c0`): no hubo nada que fusionar.
>
> **Ambiente:** local. Nunca staging.
> - Base `wmsdb` (Docker, puerto 5433), con `20261222075543_AddSentNotificationEmails` aplicada. La fase I no agrega migraciones.
> - API en `http://localhost:5281` y frontend `yarn dev` en `http://localhost:3000`, arrancados por esta sesión.
> - Correos en un sumidero local (`axllent/mailpit`). Ninguno salió del equipo (§2).
> - Chromium sin ventana (Playwright), con inicio de sesión real, a 1440 × 900 y a 375 × 812.
>
> **Usuarios:** los de prueba por rol de `Frontend/wms/README.md`. Sin contraseñas en este documento.
> **Datos:** inventados (§7). **Evidencias:** `planes/sprint-12/f09-alertas-acciones/evidencias/` (prefijo `qa12-f09-NNN-`).
> **Estado:** QA del agente terminada: 22 casos en PASA. 007 y 009 van por prueba de integración, como pide el plan, y una parte de 017 se vio con una respuesta simulada. **Fusionada en `develop`** el 2026-12-22 (BE `0bea3989`, FE `eb2b2e18`; §9), sin la QA previa del usuario. Sin etiqueta y sin despliegue.
>
> **f09 se fusiona sin la QA previa del usuario, por instrucción suya del 2026-12-21:** «que los agentes avancen solos … solo quiero que se detengan en caso que haya una decisión a nivel de negocio». El usuario hace su QA en la mañana, sobre `develop` (§8).

## 1. Compuertas

Suites completas, corridas sobre el código final de la rama. «Antes» es `develop` al cierre de f08.

| Compuerta | Antes | Ahora (rama) | Resultado |
| --- | --- | --- | --- |
| `dotnet build Wms.sln` | 0 errores, 255 avisos | **0 errores, 255 avisos** | Verde |
| `dotnet ef migrations has-pending-model-changes` | limpio | **limpio** | Verde |
| `dotnet test Wms.Tests` | 4.526 | **4.542 / 4.542** | Verde |
| `dotnet test Wms.IntegrationTests` | 1.630 | **1.643 / 1.643** | Verde |
| `yarn test` | 2.382 en 317 archivos | **2.408 en 317 archivos** | Verde |
| `yarn typecheck` | 0 | **0** | Verde |
| `yarn lint` | 394 errores y 555 avisos | **394 errores y 555 avisos** | Sin nuevos |
| `yarn build` | código 0 | **código 0** | Verde |

- Las suites completas incluyen los filtros de §6.3 del plan.
- La de integración corrió entre las 03:19 y las 03:33, fuera de la franja de las 00:00 a las 00:30.

## 2. Lo que hizo la fase I

- **No cambió código.** No se encontraron defectos de f09.
- **Comprobó el correo antes del primer caso.** `appsettings.Development.json` apunta a un servidor externo de pruebas, así que el API se arrancó con el servidor de correo, el usuario y el remitente cambiados por variables de entorno. Se revisó el entorno del proceso y un correo de prueba llegó al sumidero.
- **Cuadre final del sumidero:** 72 correos. 69 son de f09, los mismos 69 registros de `sent_notification_emails` y sin asuntos repetidos. Los otros 3 son dos de «Modificación de fecha de pesaje» y uno de recuperación de contraseña.

## 3. Para el despliegue

- **Lleva la migración** `AddSentNotificationEmails`: crea la tabla vacía y cambia el nombre y el evento de «Atraso de Bodega».
- **Un registro que ya estaba en rojo no vuelve a avisar.** Si su reloj se reinicia después y llega otra vez a rojo, manda un correo (§8 del plan).
- **Al configurar umbrales por primera vez salen muchos correos juntos** si hay recepciones o salidas viejas abiertas: uno por registro (O-3).

## 4. QA (QA12-F09-001 a 022)

Con el API real. Umbrales de recepción, cargue y salida de patio en 1 y 3 minutos durante la prueba.

| Caso | Resultado | Qué se vio | Cómo | Evidencia |
| --- | --- | --- | --- | --- |
| 001 | **PASA** | QAF903 en amarillo: aviso en la app, sin correo y sin fila | Pantalla, correo y base | `001-*` |
| 002 | **PASA** | En rojo: un correo «[Atraso de Bodega]», un aviso rojo y una fila `Reception`. Dos vueltas después, igual | Pantalla, correo y base | `002-*` |
| 003 | **PASA** | 2026SM00056, por depósito, en cargue: un correo y una fila `Exit` | Pantalla, correo y base | `003-*` |
| 004 | **PASA** | 2026SM00055, global, en salida de patio: un correo y una fila `Exit` | Pantalla, correo y base | `004-*` |
| 005 | **PASA** | 2026SM00056 reabierta, confirmada con otra guía y otra vez en rojo: segundo aviso amarillo y segundo rojo; sigue un solo correo y una sola fila | Pantalla, correo y base | `005-*` |
| 006 | **PASA** | Fecha del pesaje de QAF903 cambiada dos veces: un aviso rojo nuevo cada vez; un solo correo y una sola fila | Correo y base | — |
| 007 | **PASA** | `AlreadyRedBeforeTheRegistry_NoNotice_NoEmail_NoRow`. También con datos reales: 2026SM00003, ya en rojo, no recibió aviso, correo ni fila | Prueba de integración y base | — |
| 008 | **PASA** | Sumidero apagado: avisos en la app, sin fila y el error en el registro del API. Prendido y recalculado: un correo y la fila `2026-10-19` | Correo y base | — |
| 009 | **PASA** | `TwoScopesAtOnce_OneEmail_OneRow` y `SecondWhileTheFirstIsSending_DoesNotWaitNorSend` | Prueba de integración | — |
| 010 | **PASA** | 2026BA00096 y 2026BA00097 confirmados y el primero recalculado: un solo correo, con el texto de D2 y sin «ID»; avisos por depósito en la app | Pantalla, correo y base | `010-*` |
| 011 | **PASA** | 2026BA00098, de la semana 02/11 a 08/11: otro correo con sus fechas y la fila `2026-11-02` | Correo y base | — |
| 012 | **PASA** | Tasa 26/10 a 01/11 registrada en pantalla: 00096 y 00097 quedaron con ella; ningún correo nuevo. 00098 tomó la tasa nueva como respaldo, con su aviso en la app | Pantalla, correo y base | `012-*` |
| 013 | **PASA** | «Atraso de Bodega» con su descripción nueva; se agregó Báscula, se guardó, se recargó y se quitó | Pantalla | `013-*` |
| 014 | **PASA** | Los tres historiales: Por repesar, «Imprimir» y «Cerrar sin repesaje»; Completado, «Imprimir» y «Repesar», o solo «Imprimir»; Anulado, sin acciones ni ⋮. Ninguna repetida en el ⋮ | Pantalla, 1440 y 375 px | `014-*` |
| 015 | **PASA** | Borrador, «Ver» y «Completar»; Confirmada y Completada, «Ver» y «Descargar guía» (bajó el PDF); Cancelada, solo «Ver»; Confirmada sin guía (2026SM00008), «Ver» y ⋮ | Pantalla, 1440 y 375 px | `015-*` |
| 016 | **PASA** | 2026SM00028, creada en Báscula, y 2026SM00056, reabierta: «Completar» con su tooltip abre el formulario. También en la etapa «Salidas» y en el panel, dentro del ⋮. Sin «Editar» en los tres | Pantalla | `016-*` |
| 017 | **PASA, con una parte simulada** | Cinco pestañas: con saldo, «Pagar ▾» y «Descargar PDF» (bajó el archivo), y el ⋮ sin ellas. De contado con pago parcial y sin número: «Pagar ▾» y «Facturar», **con la respuesta del API cambiada en el navegador** (nota) | Pantalla, 1440 y 375 px; prueba | `017-*` |
| 018 | **PASA** | Cinco pestañas: «Ver detalle» y «Descargar PDF» en todas las filas; la de contado sin número, con «Facturar» en el ⋮, que abre su modal; la anulada, sin ⋮ | Pantalla, 1440 y 375 px | `018-*` |
| 019 | **PASA** | Levantes, Ingresos, Tarifas, Inventario, etapa «Salidas» y Bodega › Salidas, con sus acciones de siempre; también otras ocho tablas que usan el mismo componente. No se levantó `develop` al lado: que nada cambió lo sostienen el diff y las pruebas | Pantalla, diff y pruebas | `019-*` |
| 020 | **PASA** | QAF902, con uso en curso: «Finalizar montacargas» en naranja. QAF901: «Montacargas» en gris. Los dos abren su diálogo | Pantalla, 1440 y 375 px | `020-*` |
| 021 | **PASA** | 2026BA00064, con requisitos pendientes: botón principal, diálogo con lo que falta. 2026EXP00032, completo: se confirmó y el botón desapareció. «Confirmar» no está en el menú | Pantalla, 1440 y 375 px | `021-*` |
| 022 | **PASA** | Confirmado (2026BA00096), Cerrado (2026EXP00031) y Anulado (2026BA00089): sin «Confirmar» | Pantalla, 1440 y 375 px | `022-*` |

**Nota de 017.** No se encontró cómo dejar por la app una factura de contado con pago parcial y sin número: nace pagada con un solo pago, y al anular ese pago vuelve a borrador. Se tomó la fila real de QAF08-005 y se cambió la respuesta solo en el navegador; la base no se tocó. Lo cubren `invoice-action-rules.spec.ts` e `invoice-table-row-actions.spec.ts`.

### Medidas de ancho a 1440 px

Con el menú lateral abierto se ven 1118 px de tabla; plegado, 1356 px. El «antes» se midió ocultando los botones nuevos.

**Báscula.** «A la vista» cuenta los botones visibles sin desplazar, con todas las filas cargadas.

| Historial | Antes, menú abierto | Ahora, menú abierto | Ahora, menú plegado |
| --- | --- | --- | --- |
| Entradas · Importación | se desplaza 67 px; 0 de 42 a la vista | 79 px; 0 de 59 | cabe; 59 de 59 |
| Entradas · Exportación | 67 px; 0 de 29 | 114 px; 0 de 44 | cabe; 44 de 44 |
| Entradas · Inspección | 67 px; 0 de 12 | 114 px; 0 de 21 | cabe; 21 de 21 |
| Salidas | cabe; 8 de 8 | 47 px; 8 de 17 | cabe; 17 de 17 |
| Solo báscula | cabe; 47 de 47 | cabe; 138 de 138 | cabe; 138 de 138 |

**Facturas y Archivadas (R5).** La columna de acciones está fija y todos los botones quedan a la vista en las diez pestañas.

| Página | Menú abierto | Menú plegado |
| --- | --- | --- |
| Facturas (columna de 152 px) | caben cuatro pestañas; «Guía de salida» se desplaza 8 px | caben las cinco |
| Archivadas (columna de 109 px) | caben las cinco | caben las cinco |

**Lo que FE-1 no había visto en el navegador:** el diálogo «Imprimir» de los tres historiales, el diálogo de «Finalizar montacargas» y la etapa «Salidas» del depósito abren y se ven bien.

## 5. Lista de revisión de `patrones-de-interfaz.md` §3, con datos locales

Mismo resultado de FE-1. Los puntos que no están no aplican o no cambian.

| Pantalla | Cumple | Excepción aprobada u observación |
| --- | --- | --- |
| Tres historiales de Báscula | 1 a 10, 17, 22 a 24 | 11: fila expandida (`DEC-119`); 25: sin tarjetas (D25); ancho, O-1 |
| CE › Salidas | 1 a 11, 17, 22 a 24 | 25: sin tarjetas (D25) |
| Facturas y Archivadas | 1 a 10, 17, 22 a 24 | 25: sin tarjetas (D25); ancho, O-2 |
| Bodega › Recepción | 1 a 10, 17, 22 a 25 | — |
| Detalle del depósito | 7 a 10, 14, 17, 22 a 24 | — |

En tema oscuro se vieron Báscula › Salidas, CE › Salidas, Facturas, Archivadas, Recepción y el depósito en Borrador: legibles. A 375 px ninguna página se desplaza de lado; sus tablas, sí.

## 6. Observaciones

Ninguna impide fusionar.

**Para que el usuario decida:**

- **O-1. Fijar la columna de acciones en los historiales de Báscula.** Con el menú abierto, en Entradas no se ve ningún botón sin desplazar. Ya pasaba antes de f09, pero ahí «dos acciones a la vista» no se cumple. En Salidas se corta el último botón.
  - **Propuesta:** `sticky-actions`, como en Facturas. Simulado en la página, todos los botones quedan a la vista (`propuesta-*`).
  - **Costo:** la columna fija tapa «Estado» hasta desplazar: completa en Exportación e Inspección, y en parte en Importación y Salidas. Con el menú plegado no tapa nada.
  - **Recomendación:** aplicarla. Si «Estado» debe verse siempre, hay que estrechar además otra columna.
  - No se aplicó: D25 solo la pide en Facturas y Archivadas.
- **O-2. «Guía de salida» de Facturas se desplaza 8 px.** FE-1 midió hasta 34 px con nombres y valores largos. Los botones no se pierden. **Recomendación:** dejarla así.
- **O-3. Umbrales nuevos con registros viejos abiertos.** Al poner los umbrales en local salieron 66 correos de Bodega, casi todos de recepciones y salidas viejas. No es un defecto: es un correo por registro. **Recomendación:** cerrar lo viejo antes de configurar umbrales donde no los haya.

**Anteriores a f09; no se tocaron:**

- **O-4.** El cuerpo de los correos dice «Nivel: Warning» o «Error», en inglés. El de Bodega trae además «Entidad Relacionada: WarehouseStorageEntry» y un «ID» interno. D2 solo los quitó del correo de la semana.
- **O-5.** Levantes se desplaza 40 px a 1440 px con el menú abierto.
- **O-6.** En local falta `DispatchGuides:VerificationKey`: la guía sale con código de barras. Es configuración del equipo.

**Lo que no se vio:**

- **La impresión.** Se abrió el diálogo «Imprimir», pero no se pulsó.
- **El cierre de tres diálogos.** «Cerrar sin repesaje», «Finalizar montacargas» y «Montacargas» se abrieron sin guardar; f09 no cambia lo que hacen.
- **Un cliente de correo real y un celular real.** Los correos se leyeron en el sumidero y los 375 px son emulados.

## 7. Ambiente y datos que deja la fase

**Restaurado y detenido.** Los umbrales de recepción, cargue y salida de patio vuelven a estar vacíos, y «Atraso de Bodega» avisa otra vez a Bodega y Comercio Exterior, con correo. El API, el frontend y el sumidero están detenidos. `wms-postgres-db` sigue en marcha.

**Queda en `wmsdb`, todo inventado:**

- Terceros «QA F09»: Cliente Uno y Dos, Importadora, Exportadora y Agencia, con sus tarifas.
- Depósitos 2026EXP00028 a 2026EXP00033 y 2026BA00096 a 2026BA00099. 2026EXP00033 está en Borrador y completo, para la QA del usuario.
- Salidas 2026SM00055 (confirmada, guía 2026S00042) y 2026SM00056 (reabierta, en Borrador), y el tiquete 2026T00149.
- Placas QAF901 a 905, 910, 911, 921 a 924, 930 y 931. Siguen adentro QAF901, QAF902 (con un uso de montacargas en curso) y QAF903, para la QA del usuario.
- Tasas de cambio del 24/10/2026 (3.900) y del 26/10 al 01/11/2026 (3.950).
- 69 filas en `sent_notification_emails`, las alertas de los registros viejos y unos 530 avisos, casi todos por los umbrales de prueba. Por eso la campana de `bodega` y `c_exterior` dice «99+».

## 8. QA local del usuario, sobre `develop`

Con `wmsdb`, los dos repos en `develop` y los usuarios de prueba por rol.

1. **«Confirmar» en el depósito (021, 022), como `c_exterior`.** Abra 2026BA00064, en Borrador: «Confirmar» está junto a «Acciones» y dice lo que falta. Abra 2026EXP00033 y confírmelo: el botón desaparece.
2. **CE › Salidas (015, 016), como `c_exterior`.** En Borrador, «Ver» y «Completar»; en Confirmada, «Ver» y «Descargar guía». Pulse «Completar» en 2026SM00056.
3. **Historiales de Báscula (014), como `bascula`.** Entradas › Exportación, QAF903: «Imprimir» y «Cerrar sin repesaje». Mírelo con el menú lateral abierto y plegado, y decida O-1.
4. **Recepción (020), como `bodega`.** QAF902 muestra «Finalizar montacargas» en naranja; QAF901, «Montacargas» en gris. Repita en el celular.
5. **Facturas y Archivadas (017, 018), como `facturacion`.** Facturas: «Pagar ▾» y «Descargar PDF». Archivadas › Báscula, 2026T00148: «Ver detalle» y «Descargar PDF», con «Facturar» en el ⋮.
6. **Notificaciones (013), como `admin`.** Administración › Notificaciones: «Atraso de Bodega» con su descripción nueva.
7. **Correos (001 a 006, 010 a 012), al final.** Necesitan el sumidero y el API arrancado como dice §7 del plan; sin eso, los correos salen al servidor externo de pruebas. Ponga los umbrales de recepción en 1 y 3 minutos, pese un camión y espere: aviso en amarillo sin correo, y un solo correo en rojo. Al terminar, deje los umbrales vacíos.

## 9. Cierre

- **QA del agente en PASA y f09 en `develop`** desde el 2026-12-22, con `--no-ff` y push:

  | Repo | Fusión | Rama |
  | --- | --- | --- |
  | Backend | `0bea3989` | `5c8e1d66` (`f2e9107c` y las líneas del `CHANGELOG.md`) |
  | Frontend | `eb2b2e18` | `f494cb28` (`2b127441` y las líneas del `CHANGELOG.md`) |

- **`develop` después de fusionar:** el árbol de cada repo es idéntico al de su rama, porque `develop` no traía nada nuevo. Lo único que cambió desde las suites de §1 es el `CHANGELOG.md`; por eso no se repitieron.
- **Antes de fusionar,** la sesión que orquesta f09 revisó los cambios de BE-1 y FE-1 contra el plan y las evidencias.
- **Sin tocar:** staging, etiquetas y `s12/l3-cierre`.
- **Los cinco cambios al hub de §11.1 del plan no se aplicaron:** esperan el «sí» del usuario.
- **Pendiente del usuario:** su QA (§8), O-1 a O-3 y los cambios de §11.1.
