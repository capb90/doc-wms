# Plan cerrado — Fechas y horas escritas a mano (sprint 12)

> **Fecha:** 2026-12-28 (segunda versión, con el alcance que pidió el usuario ese día)
> **Estado:** Aprobado por el usuario el 2026-12-28, con P1 = A (24 horas). Ejecutado el mismo día (`DEC-133`); QA del usuario aprobada y en `develop` desde el 2026-12-28 (FE `cdb80425`). En staging como `v1.0.0-rc.20`.
> **Origen:** hallazgo de la prueba de `DEC-132` (`planes/sprint-12/motivo-opcional-edicion/plan-cerrado-s12-motivo-opcional-edicion-2026-12-28.md` §6). El usuario lo amplió: revisar toda la app, porque los operarios escriben las fechas y rara vez usan el calendario, y manejar a. m. y p. m.
> **Base:** `develop` (FE `8407e579`). Solo frontend, sin migraciones.
> **Rama:** `ac/fecha-hora-escrita-a-mano`.

## 1. Qué pasa hoy

La app tiene 48 campos de fecha, todos con el `DatePicker` de PrimeVue 4.5.5.

| Grupo | Campos | Al escribir a mano |
| --- | --- | --- |
| Con hora | 10 | En 24 horas se pierde. Con «PM» se guarda mal (abajo) |
| Solo fecha | 18 | Se guarda `dd/mm/aaaa`; cualquier otra forma se pierde |
| Rango, con escritura | 3 | Se guarda `dd/mm/aaaa - dd/mm/aaaa`; cualquier otra forma se pierde |
| Con la escritura apagada | 16 | No deja escribir |
| Calendario siempre a la vista | 1 | No tiene campo de texto |

**El caso más grave: «02:30 PM» se guarda como 02:30 de la madrugada, sin aviso.** Son 12 horas de error, y la fecha de ingreso mueve el cobro de almacenamiento. Pasa porque PrimeVue, en 24 horas, lee «PM» y lo ignora.

**Causas**

- `populateTime` llama `ampm.toLowerCase()` aunque en 24 horas `ampm` llega sin valor. Falla, y el `catch` de `onInput` oculta el error. Entró con la 4.5.5 (FE `0d0ebe35`, 2026-06-01).
- `parseTime` solo suma las 12 horas de la tarde con `hour-format="12"`.
- PrimeVue exige dos dígitos en la hora, cuatro en el año y la barra como separador. Lo que no cumple se descarta sin aviso.

**Cómo se probó:** con el `DatePicker` instalado y las propiedades de la app, no pantalla por pantalla.

| Se escribe | Hoy | Con este plan |
| --- | --- | --- |
| 27/12/2026 14:30 | Se pierde | 14:30 |
| 27/12/2026 8:30 | Se pierde | 08:30 |
| 27/12/2026 2:30 pm · 2:30pm · 02:30pm | Se pierde | 14:30 |
| 27/12/2026 02:30 pm · 02:30 PM · 02:30 p. m. | **Guarda 02:30** | 14:30 |
| 27/12/2026 12:05 am · 12:05 a. m. | **Guarda 12:05** | 00:05 |
| 27/12/26 · 27-12-2026 · 2026-12-27 · 27122026 (con o sin hora) | Se pierde | 27/12/2026 |
| 27/12/2026 sin hora, en un campo con hora | Se pierde | Aviso; ver D4 |
| 31/02/2026 · 25:00 · 14:30 am | Se pierde, salvo «14:30 AM», que guarda 14:30 | Aviso; ver D4 |

## 2. Opciones

| Opción | Resultado |
| --- | --- |
| **A. Campo propio `AppDatePicker` (recomendada)** | Conserva el `DatePicker` (calendario, estilos y propiedades) y cambia solo cómo se lee el texto. Resuelve toda la tabla de §1 |
| B. `yarn patch` con la corrección oficial | Era la recomendada en la primera versión. Arregla «14:30», pero «02:30 PM» sigue guardando 02:30, y «8:30» y los demás se pierden |
| C. PrimeVue 5 | Trae solo la corrección oficial, con las mismas carencias de B, una versión mayor y licencia comercial con clave |
| D. Volver a la 4.5.4 | Las mismas carencias de B, y devuelve unos 50 defectos corregidos |

## 3. Pregunta (respondida: A)

**P1. ¿Cómo se muestra la hora en los 10 campos con hora?** En las dos opciones se puede escribir «14:30» o «2:30 pm».

- **A (recomendada): en 24 horas.** Al salir del campo, «2:30 pm» pasa a «14:30». Es como la app muestra la hora en tablas, detalles, Excel y PDF.
- **B: con a. m. y p. m.** El campo muestra «02:30 p. m.» y el calendario trae el selector de a. m. y p. m. Las tablas y los documentos siguen en 24 horas, así que la misma hora se vería de dos formas. Una hora sin a. m. o p. m. se lee en 24 horas: «2:30» es la madrugada.

Pasar toda la app a a. m. y p. m., con documentos y reportes, sería otro plan.

## 4. Decisiones

- **D1. `AppDatePicker`** en `app/components/app/`, con las mismas propiedades y eventos del `DatePicker`. No toca `node_modules` ni necesita un parche.
- **D2. Lectura del texto** en una función pura, `parseTypedDate` (`app/utils/`):
  - Orden día, mes y año; también año primero, si trae cuatro dígitos, como en el sistema anterior.
  - Separador `/`, `-` o `.`, u ocho dígitos seguidos. Año de dos dígitos: 20AA.
  - Hora de uno o dos dígitos y minutos de dos. «am», «pm», «a. m.» y «p. m.», en mayúscula o minúscula, con o sin espacio.
  - 12:05 am es 00:05 y 12:05 pm es 12:05. «14:30 pm» vale; «14:30 am» y «0:30 pm», no.
  - En los rangos, dos fechas separadas por un guion.
- **D3. Cuándo se guarda.** Con el formato completo (`dd/mm/aaaa`, y `hh:mm` si lleva hora), mientras se escribe, como hoy. Con las formas cortas, al salir del campo o con Enter; así un texto a medias no deja una fecha equivocada.
- **D4. Nada se descarta en silencio.** Si el texto no se entiende, le falta la hora o el día está fuera del límite, vuelve el valor que había y sale un aviso con el motivo y un ejemplo.
- **D5. Límites, sin cambios de regla.** El campo revisa el día. La hora futura del día de hoy la rechaza el API con su mensaje en las fechas de ingreso, del depósito y del repesaje (`OperationalDateRules`). No se revisa en el campo porque su «ahora» se calcula al abrir la pantalla y rechazaría la hora actual.
- **D6. Se enciende la escritura en los campos que la tenían apagada:** los filtros por rango de las tablas y del popover, el rango de Auditoría, la fecha de la factura y del pago, la tasa de cambio, el bloqueo de usuarios y los reportes de ingresos, salidas y movimientos. El único motivo registrado es el de la tasa: el formulario no reconocía el texto (`planes/sprint-11/f02-base/informe-f2-f02-base-maquetacion-2026-11-23.md`). Se prueba aparte.
- **D7. Siguen solo con calendario** los períodos por mes o año: Indicadores y la lista de Auditoría en vista de mes.
- **D8. Guardia nueva** en `test/unit/guards/`: ninguna pantalla usa `DatePicker` directo, solo `AppDatePicker`.

## 5. Fases

**FE-1: el campo y los 10 con hora**

- `parseTypedDate` y `AppDatePicker`, con pruebas de todas las filas de §1, los límites, el Enter y el aviso. Las pruebas usan el `DatePicker` real, para que una versión nueva de PrimeVue que cambie por dentro las haga fallar.
- Los 10 campos: Vigilancia «Corregir»; Báscula «1. Vigilancia», «Corregir» y repesaje; «Editar fecha de ingreso» del depósito; Comercio Exterior «Datos principales» y «Editar ingreso»; novedad de Bodega (inicio y fin); y confirmar salida.
- Una prueba por formulario: escribir y guardar envía la fecha y hora escritas.

**FE-2: el resto de la app**

- Los demás campos pasan a `AppDatePicker`, con D6 y D7, y entra la guardia de D8.
- Prueba propia de la tasa de cambio: escribir «Desde» mueve «Hasta», como al elegir en el calendario.

**I: integración y documentos**

- Suite completa, `yarn typecheck`, `yarn build` y lint de lo tocado.
- Navegador, en local: escribir en los 10 campos con hora, en 24 horas y con pm, y guardar; y en cada grupo de los demás.
- Decisión nueva, CHANGELOG, `contexto/convenciones-tecnicas.md`, `contexto/estado.md`, el manual y la fila de este plan en el `README.md` del sprint.
- QA del usuario y, con su aprobación, fusión en `develop`. Staging, aparte y con su «sí».

Se trabaja en un worktree propio, sin cambiar la rama del checkout compartido.

## 6. Riesgos

- **Fechas ya guardadas con 12 horas de error.** Si alguien escribió «PM», la hora quedó en la madrugada. Este plan no corrige datos; se pueden buscar ingresos entre las 00:00 y las 06:59 corregidos a mano.
- **`AppDatePicker` depende de métodos internos de PrimeVue.** Las pruebas de FE-1 avisan si cambian al subir de versión.
- **Cruce con `ac/motivo-opcional-edicion`,** que toca varios de los mismos formularios, en otras líneas. La segunda rama que se fusione puede tener conflictos menores.

## 7. Cierre (2026-12-28)

Rama `ac/fecha-hora-escrita-a-mano`: FE-1 `553f6798` y FE-2 `81353d11`. Con la QA del usuario aprobada, fusionada en `develop` el mismo día (FE `cdb80425`); allí pasan la suite (2.699), los tipos y el build. Falta staging, con la aprobación del usuario.

**Qué quedó**

- Los 47 campos de texto usan `AppDatePicker`. La guardia es `test/unit/guards/date-picker.spec.ts`.
- **Formularios de PrimeVue con `name`** (tasa de cambio y bloqueo de usuarios): el campo interno mandaba el texto y no la fecha. Era el motivo por el que la escritura estaba apagada. Ahora solo escribe `AppDatePicker`.
- **Fecha de pago:** al poder vaciarse, «Registrar pago» la pide («Indique la fecha de pago.»).
- La lista de Auditoría en vista de semana también sigue solo con calendario: su texto es el período, no una fecha.

**Lo que solo se vio en el navegador**, ya corregido y con prueba:

- Tab, Escape o un clic fuera cierran el calendario antes de que el campo pierda el foco, y PrimeVue volvía a poner el valor anterior. Ahora, mientras se escribe, manda el texto.
- El calendario se llevaba el foco a mitad de la escritura, o al pasar a otro campo.

**Manual:** sección 1.7 nueva y una fila en 11.1. La Ayuda de la app muestra el manual anterior hasta que se genere de nuevo.

**Pruebas**

| Qué | Resultado |
| --- | --- |
| Suite completa | 2.698 en verde; después se agregó una prueba de Auditoría, que pasa con su archivo |
| `yarn typecheck`, `yarn build` y lint | Sin errores. Quedan 5 avisos de lint en `AppTable.vue`, que ya estaban |
| Navegador, los 10 campos con hora | Se leen bien en 24 horas, con «pm», «p. m.», «p.m.», «am» y «12:15 am» |
| Navegador, guardado en la base | «Corregir ingreso» (14:30), «Editar fecha de ingreso» (15:15) y Báscula «1. Vigilancia» (15:45) |
| Navegador, otros grupos | Filtro por rango, rango de Inventario, reporte con «Hasta» antes de «Desde», tasa («4/1/27» lleva «Hasta» al 10/01/2027) y fecha del manifiesto (`20122026`) |
| Hora futura de hoy | El API responde «La fecha de ingreso no puede ser futura.» |
| Calendario con el ratón | Sigue igual |

No se probaron en el navegador Auditoría (el usuario Admin no entra), factura, pago, tarifas y bloqueo de usuarios. De ellos, Auditoría, el pago y el campo dentro de un formulario tienen prueba automática.

Se probó con una copia de `wmsdb`, sin tocar la base de la QA.

**Fuera de este plan**

- «Mercancías ingresadas», «Mercancías salidas» y «Movimientos de bodega» muestran cada aviso dos veces: montan su propio `<Toast />` además del de `app.vue`. Ya pasaba. **Corregido** el mismo día en la rama `ac/aviso-doble-reportes`, en `develop` (FE `e083a638`): cada falla sale en un solo aviso, sin repetir tampoco el aviso global del API. Guardia: `test/unit/guards/toast-outlet.spec.ts`.
- En teléfonos y tabletas, PrimeVue abre el campo sin el teclado en pantalla (`inputmode="none"`).
