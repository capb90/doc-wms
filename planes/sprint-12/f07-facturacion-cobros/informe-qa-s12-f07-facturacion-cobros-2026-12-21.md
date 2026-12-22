# Informe de la fase I — f07 Facturación: cliente, tipo y cobros (integración y QA en el navegador)

> **Fecha de corte:** 2026-12-21. **Plan:** `planes/sprint-12/f07-facturacion-cobros/plan-cerrado-s12-f07-facturacion-cobros-2026-12-21.md` (fase I). **Decisión:** `DEC-126`.
> **Código probado:** rama `s12/f07-facturacion-cobros` de los dos repos.
> - BE: `ccb995ac` (fase I, solo el CHANGELOG), sobre `e95fb5d7`.
> - FE: `70b8dc80` (fase I), sobre `3737b2da`.
> - La rama ya contenía `develop` (BE `410dcf2c`, FE `5ec4a07a`): no hubo nada que fusionar.
>
> **Ambiente:** local, según `procesos/verificacion-local.md`. Nunca staging.
> - Base `wmsdb` (Docker, puerto 5433), con `20261222022519_AddGuideChargePerDeposit` aplicada. La fase I no agrega migraciones.
> - API en `http://localhost:5281` y frontend `yarn dev` en `http://localhost:3000`, los dos arrancados por esta sesión.
> - Navegador de la app de escritorio a 1440 × 900 y a 375 × 812.
>
> **Usuarios:** los de prueba por rol de `Frontend/wms/README.md`: `admin`, `facturacion` y `c_exterior` en pantalla; `bascula`, `bodega` y `vigilancia` para sembrar por API. Sin contraseñas en este documento.
> **Datos:** inventados (§7). **Evidencias:** `planes/sprint-12/f07-facturacion-cobros/evidencias/` (prefijo `qa12-f07-NNN-`).
> **Estado:** los 36 casos en PASA. **Fusionada en `develop`** el 2026-12-21 (BE `4aa4e3a3`, FE `ada69b6d`; §9), sin la QA previa del usuario. Sin etiqueta y sin despliegue.
>
> **f07 se fusiona sin la QA previa del usuario, por instrucción suya.** La dio el 2026-12-21 en la sesión que orquesta: «necesito dejar el computador encendido esta noche y que los agentes avancen solos esta mientras duermo, el plan esta escrito y las desiciones estan tomadas, solo quiero que se detengan en caso que haya una decisión a nivel de negocio […] las fases se ejecutan en secuencia, ahorita esta la fase f07 cuando termine y se fusione a develop sigue f08 y posterior f09». El usuario hace su QA después, sobre `develop` (§8).

## 1. Compuertas

Suites completas de los dos repos. «Antes» es la rama al empezar la fase I.

| Compuerta | Antes | Después (rama) | Resultado |
| --- | --- | --- | --- |
| `dotnet build Wms.sln` | 0 errores | **0 errores** | Verde |
| `has-pending-model-changes` | limpio | **limpio** | Verde |
| `Wms.Tests`, completa | 4.467 / 4.467 | **4.467 / 4.467** | Verde |
| `Wms.IntegrationTests`, completa | 1.604 / 1.604 | **1.604 / 1.604** | Verde |
| `yarn test`, completa | 312 archivos / 2.311 | **313 archivos / 2.323** | Verde |
| `yarn typecheck` | 0 (FE-2) | **0** | Verde |
| `eslint` de lo tocado por f07 | 0 (FE-2) | **0** | Verde |
| `yarn build` | código 0 (FE-2) | **código 0** | Verde |

- El «antes» del frontend es el cierre de FE-2 (2.310) más la prueba que sumó el ajuste `3737b2da`.
- Las 12 pruebas de más del frontend son las de `test/unit/rates/billing-invalidation.spec.ts` (§2).
- Las pruebas que §0 del plan daba por fallidas en la base (`InvoicePaymentsTests.M7` y dos de `mocks.spec.ts`) pasaron en las corridas de esta fase.

## 2. Lo que hizo la fase I

**Pendientes y borradores sin recargar (FE).** Guardar una tarifa o la configuración de un cliente solo invalidaba las consultas de tarifas. `useInvalidateRatesAndBilling` invalida además `["billing"]`, y la usan las diez mutaciones que cambian borradores: configuración, retenciones, agregar, editar y retirar tarifa, reajuste del cliente, reajuste masivo, «Aplicar tarifa a varios», importar la plantilla y crear el cliente. Tiene 12 pruebas.

**Contrato.** Las respuestas reales pasan los esquemas de §3.3 en Pendientes, Facturas, el detalle, «Facturar almacenamiento», «Clientes y acuerdos», Cobros por servicio y la emisión de la guía. No hubo que corregir ninguno.

**Código sin uso.** Se buscó en los dos repos lo que f07 dejó de llamar: no queda nada por borrar.

**CHANGELOG.** Las líneas de f07 están en `[Unreleased]` de los dos repos, en la rama.

**No se encontraron defectos de f07.** El backend no cambió en esta fase.

## 3. Para el despliegue

- **Los montos por tonelada cambian en el próximo recálculo de cada borrador (R9).** f07 cobra toneladas enteras: 32.200 kg son 32 t y 32.500 kg son 33 t, con mínimo 1 t si hay saldo. Los borradores no se recalculan al desplegar: cada uno toma la regla cuando algo lo recalcula (un cambio de tarifa, de cliente, de tipo, de peso). Las facturas emitidas no cambian.
- **Los dos repos salen juntos:** los esquemas del frontend exigen los campos nuevos del API.
- **Lleva la migración** `AddGuideChargePerDeposit`.

## 4. QA en el navegador (QA12-F07-001 a 036)

Con el API real, a 1440 px salvo donde se dice.

| Caso | Resultado | Qué se vio | Evidencia |
| --- | --- | --- | --- |
| 001 | **PASA** | `c_exterior`, «Datos principales» de un Borrador (2026BA00084), un Confirmado (2026BA00067) y un Cerrado (2026EXP00025): sin sección ni campo de tipo de mercancía | `001-*` |
| 002 | **PASA** | `c_exterior` cambió las observaciones de 2026BA00084 (Granos) y 2026BA00067 (Conservas) y guardó: los dos conservan su tipo, y la franja de Pendientes dice «Conservas» | `002-007-*` |
| 003 | **PASA** | «Cambiar cliente y tipo» abre con los valores actuales, en un Confirmado y en un Borrador; la franja muestra los nuevos | `003-*` |
| 004 | **PASA** | El borrador pasó al cliente nuevo y a su «Facturar a», con el valor de su tarifa | — (pantalla y API) |
| 005 | **PASA** | 2026BA00068: el borrador del período cerrado pasó a «Dos» con sus $ 59.500; el del período abierto se recalculó a $ 119.000 | — (pantalla y API) |
| 006 | **PASA** | Con la factura del período en curso emitida: «… está aprobada: Facturación debe anularla antes de cambiar el cliente.», y nada cambia. Con una emitida de un período anterior (2026BA00070): el borrador en curso pasa y la emitida conserva su cliente | `006-*` |
| 007 | **PASA** | `admin` y `facturacion` cambian desde Pendientes; `c_exterior` recibe 403 | `002-007-*` |
| 008 | **PASA** | Cliente, Facturar a y Tipo de mercancía con rótulo y NIT, y «Cambiar». A 375 px, uno debajo de otro y sin desborde | `008-*` |
| 009 | **PASA** | «Sin asignar» en naranja, en claro y en oscuro | `008-009-*`, `009-*` |
| 010 | **PASA** | 2026EXP00025 (Cerrado) y 2026BA00081 (Anulado con factura para revisión): franja sin «Cambiar» | `010-*` |
| 011 | **PASA** | Con un depósito no sale la opción; con tres, «Una vez por la guía» elegida y «Uno por cada depósito» | `011-*`, `012-*` |
| 012 | **PASA** | Guía 2026S00030: una factura, con el valor y el destinatario de siempre | `012-*` |
| 013 | **PASA** | Guía 2026S00031: tres borradores, $ 12.000 y $ 12.000 a «Agencia QA F07» y $ 25.000 a «Dos»; el botón decía $ 49.000 | `013-*` |
| 014 | **PASA** | Guía 2026S00032: dos facturas pagadas en efectivo, «Pagada sin N.º SIIGO» | `014-*` |
| 015 | **PASA** | Tres filas con su depósito; QAF07-015 se facturó sola y QAF07-016 unió las otras dos. Panel, Facturas y PDF, solo con su depósito | `015-*` |
| 016 | **PASA** | Guía 2026S00033 anulada: el borrador se anuló, QAF07-017 quedó para revisión con «Origen anulado» y la salida volvió a Borrador | `016-*` |
| 017 | **PASA** | «El cobro de la guía del depósito 2026EXP00023 debe ser mayor a cero.»: sin guía ni facturas, y el stock intacto | `017-*` |
| 018 | **PASA** | 32.200 kg, 32 t; 32.500 kg, 33 t; 400 kg, 1 t, por $ 8.000 | — (API); 32.200 kg en `021-*` |
| 019 | **PASA** | Con la mitad del saldo de 65 t, 33 t. Sin saldo no nace otro período (el depósito se cierra), así que las 0 t solo las cubre `BilledTonnageTests` | — (API y prueba unitaria) |
| 020 | **PASA** | 10.400 kg, 10 t con la primera tarifa; 10.500 kg, 11 t con la segunda | — (API) |
| 021 | **PASA** | Peso 32.200 kg, «Toneladas cobradas» 32 t y «Se cobró $ 8.000 por tonelada sobre 32.200 kg (32 t).» | `021-*` |
| 022 | **PASA** | 32.450 kg: por umbral a $ 12 el kilo, $ 389.400; por kilo a $ 8, $ 259.600. Son los kilos exactos, sin redondeo, como hoy; f07 no toca la fórmula por umbral | — (API) |
| 023 | **PASA** | «N.º» de 1 a n, primera columna y en el mismo orden en pantalla, PDF y Excel: Báscula 30 filas, Guía 17 y Montacargas 5 | `023-024-*` |
| 024 | **PASA** | COL y ECU bajo la placa; con «Otro» y sin país, nada. En las tres salidas (ver O-1) | `023-024-*` |
| 025 | **PASA** | Bruto 32.000 kg, tara y neto «—», en el panel, en Facturas y en el Excel | `025-026-*` |
| 026 | **PASA** | «Falta 2.º pesaje» en el panel y en Facturas; tras pesar 12.000 kg salen 32.000, 12.000 y 20.000 y la etiqueta se va | `025-026-*`, `026-*` |
| 027 | **PASA** | Reporte de báscula, tiquete 2026T00113 con un pesaje: bruto, tara, neto y repesa «—», como hoy | `027-*` |
| 028 | **PASA** | «Tres», con un período abierto desde el 16/12: «Vigente desde» propone 16/12/2026 con su nota. Al guardar $ 15.000 por tonelada, 2026BA00073 pasó de $ 0 a $ 178.500; Pendientes lo mostró sin recargar y «¿Cómo se calculó?» dice «Acuerdo (nivel 1)» | `028-*` |
| 029 | **PASA** | 2026BA00072 ajustado a $ 119.000: una tarifa de Conservas no lo tocó; al editar la de Granos quedó en $ 171.360, y `facturacion` recibió el aviso con lo que se descartó. El ajuste se sembró por SQL: hoy la app solo ajusta un valor al facturar | `029-*` |
| 030 | **PASA** | 2026BA00082: al cambiar la tarifa y «Facturar a», la emitida conservó $ 196.350 y «Tres», y recibió la alerta «Facturar a cambió»; su borrador pasó a $ 209.440 y a la agencia. El N.º SIIGO se quitó por SQL, porque la app lo exige | `030-*` |
| 031 | **PASA** | 2026BA00083: el borrador abierto y el del período cerrado pasaron a «Agencia QA F07», sin alerta; el cerrado conservó $ 214.200 | `031-*` |
| 032 | **PASA** | Ciclo de Quincenal (15) a Mensual (30): los cuatro períodos abiertos conservan su fin | — (pantalla y API) |
| 033 | **PASA** | Columna «Configuración»; el filtro «Sin configuración» trae solo los 7 clientes que no la tienen | `033-*` |
| 034 | **PASA** | «Tres» creado en tres pasos, con «Importador QA F07» y retención de 2,5 %, y elegido en «Asignar cliente y tipo» | `034-*` |
| 035 | **PASA** | «Cuatro» cerrado en el paso 2: quedó elegido, se asignó a 2026BA00073 y salió como «Sin configuración» | — (pantalla y API) |
| 036 | **PASA** | A 375 px, guía, alta por pasos y «Clientes y acuerdos» sin desborde de la página; la lista de cobros se lee completa | `036-*` |

También se probó el alta con un NIT ya registrado: si el cliente no tiene configuración, sigue en el paso 2; si ya la tiene, queda elegido y el alta se cierra. En los dos avisa «… ya estaba registrado; quedó elegido.».

En alguna captura la tabla o un aviso salen a medio desvanecer: es la animación de carga, detenida al capturar.

## 5. Lista de revisión de `patrones-de-interfaz.md` §3, con datos reales

El resultado es el mismo que dejaron FE-1 y FE-2. Los puntos que no están no aplican.

| Pantalla | Cumple | Excepción aprobada |
| --- | --- | --- |
| Panel de Pendientes y «Cambiar cliente y tipo» | 4, 7, 8, 10, 13, 14, 16 a 19, 22 a 24 | — |
| Fila de «Guía de salida» y pesos de Báscula | 3, 4, 6, 17, 22 a 24 | — |
| Emitir guía | 8, 10, 14, 16, 17, 19, 22 a 24 | 15 y 21: por depósito no se pide destinatario (D6, D14) |
| «Clientes y acuerdos» y «Agregar tarifa» | 1 a 4, 6 a 10, 14 a 17, 22 a 24 | 17 bis: «Vigente desde» llega con fecha (D2) |
| «Nuevo cliente» por pasos | 8, 10, 14 a 17 bis, 19, 20, 23, 24 | 18: tres pasos en un modal sobre otro (D5, D33) |
| «¿Cómo se calculó?» | 11, 16, 17, 22, 24 | — |
| Cobros por servicio | 1, 3 a 5, 6 bis, 8, 12, 17, 22 a 24 | 5: bajo la placa, la sigla del país (AF-272) |
| «Datos principales» de Comercio Exterior | 8, 10, 14 a 19, 22 a 24 | — |

## 6. Observaciones

**Pregunta para el usuario, respondida el 2026-12-22: A («Sí, reconócelas»):**

- **O-1. En staging, casi ningún vehículo mostraría la sigla del país en Cobros por servicio.** f07 convierte el nombre del país en su sigla («Colombia» da COL), y lo que no está en el catálogo sale vacío (D25, S11). Pero los vehículos migrados del legacy ya guardan la sigla: en `wms_ensayo_df`, la base local igual a staging, 7.020 dicen «COL», 3.247 «ECU» y 81 «PER», y uno solo dice «Ecuador». Se dejó como dice el plan.
  - **A (recomendada):** reconocer también las siglas que ya están en la base. Es un cambio pequeño en `VehicleCountryCodes`, sin tocar datos.
  - **B:** dejarlo así: solo llevan sigla los vehículos con el nombre del país.
  - **Resultado:** hecho en BE `4d303e39`, rama `s12/f07-siglas-pais` (desde `develop` `0bea3989`), y **fusionado en `develop`** el 2026-12-22 con el «sí» del usuario (BE `576f3d5a`). `VehicleCountryCodes` reconoce el nombre y la sigla de los 20 países del catálogo; «Otro», «CO» y lo que no está en el catálogo siguen sin sigla. No toca datos ni el frontend. `Wms.Tests` completa, 4.546 / 4.546; `ServiceChargesReportTests`, 5 / 5; `dotnet build`, 0 errores. La suite completa de integración no se corrió: queda para el cierre del lote.

**Ya conocidas; no contradicen el plan ni una Dn y no se corrigen aquí:**

- **O-2.** A 375 px, el recuadro «Pendiente por facturar» del panel recorta la línea del período.
- **O-3.** El botón dice «Emitir guía y cobrar» aunque se elija «Pendiente por facturar».
- **O-4.** El Excel de Pendientes no trae el depósito del cobro.
- **O-5.** La factura de una entrada con el ciclo completo de un solo pesaje y sin peso de mercancía sigue con el neto en «—».

**Vistas en esta fase; ya eran así antes de f07:**

- **O-6.** Con un solo depósito, la guía propone facturar al cliente y no a su «Facturar a».
- **O-7.** La alerta de una factura emitida solo se ve en Pendientes, y su página no la muestra (diseño de f01).
- **O-8.** En Cobros por servicio › Guía, la tabla se desplaza dentro de su marco a 1440 px y el PDF parte en dos líneas los números de guía, salida y depósito.

## 7. Ambiente y datos que deja la fase

- Los servidores que arrancó esta sesión quedan detenidos.
- En `wmsdb` quedan, todos inventados:
  - clientes «Cliente QA F07» Uno, Dos, Tres, Cuatro, Cero, Toneladas, Tramos y Umbral; «Agencia QA F07», «Importador QA F07» y «Exportador QA F07»;
  - depósitos 2026BA00065 a 2026BA00085 y 2026EXP00020 a 2026EXP00025 (2026BA00065, 66 y 81 anulados; 2026EXP00024 y 25 cerrados), con placas `QAF7xx`;
  - salidas 2026SM00041 a 49, guías 2026S00027 a 34, tiquetes 2026T00108 a 113 y cuatro usos de montacargas;
  - facturas QAF07-003, 004, 005, 007, 015, 016, 017 y 025, y la emitida sin N.º SIIGO de 2026BA00082.
- Cambios por SQL solo sobre esos datos: fechas de ingreso, país de cuatro vehículos (024), el ajuste a mano de 029 y el N.º SIIGO de 030.

## 8. QA local del usuario, sobre `develop`

Con `wmsdb`, los dos repos en `develop` y los usuarios de prueba por rol.

1. **Cambiar cliente y tipo (003 a 010), como `facturacion`.** Facturación › Pendientes › Almacenamiento, busque 2026BA00067. Pulse «Cambiar», ponga otro cliente u otro tipo y guarde: la franja y el valor cambian. En 2026EXP00025 (cerrado) no sale «Cambiar».
2. **Tarifa que actualiza el borrador (028, 029), como `facturacion`.** Tarifas y acuerdos › Clientes y acuerdos, abra «Cliente QA F07 Tres» y edite la tarifa de Granos. Vuelva a Pendientes, sin recargar: 2026BA00072 y 2026BA00073 traen el valor nuevo. En «Agregar tarifa», mire la fecha de «Vigente desde».
3. **«Facturar a» y ciclo (031, 032).** En la configuración de «Tres», cambie «Facturar a»: los dos borradores de 2026BA00083 cambian de destinatario. Cambie el ciclo: el fin de los períodos abiertos no se mueve.
4. **Cliente nuevo por pasos (034, 035).** En Pendientes, «Ver depósitos» › «Asignar cliente y tipo» › «+». Haga los tres pasos con un NIT inventado; repita cerrando en el paso 2 y búsquelo en «Clientes y acuerdos» con el filtro «Sin configuración».
5. **Guía por depósito (011 a 016), como `bodega` o `admin`.** Cree una salida con dos depósitos de clientes distintos y confírmela con «Uno por cada depósito». En Pendientes › Guía de salida sale una fila por depósito: facture una sola. Anule la guía.
6. **Toneladas enteras (018 a 021).** En Pendientes, un depósito de «Cliente QA F07 Toneladas» › «Facturar» › «¿Cómo se calculó?»: el peso en kg y las toneladas cobradas.
7. **Pesos de báscula (025, 026).** Pendientes › Báscula, 2026T00113: bruto con valor y «Falta 2.º pesaje».
8. **Cobros por servicio (023, 024).** Reportes › Facturación › Cobros por servicio, 21/12/2026, los tres servicios: «N.º» y país, también en PDF y Excel. Con el ajuste de O-1 (§6), ya en `develop`, un vehículo que guarda «COL» también muestra la sigla.
9. **Datos principales (001, 002), como `c_exterior`.** En 2026BA00084 no está el tipo de mercancía; guarde otro dato y el tipo sigue igual.
10. **Celular (036).** La guía, el cliente nuevo y «Clientes y acuerdos» a 375 px.

## 9. Cierre

La sesión que orquesta revisó la fase I y pidió la fusión el 2026-12-21, sin la QA previa del usuario, por la instrucción suya que cita el encabezado. **La QA del usuario (§8) queda pendiente, sobre `develop`.**

- **`develop`:** no traía nada nuevo (BE `410dcf2c`, FE `5ec4a07a`); la rama ya lo contenía.
- **CHANGELOG `[Unreleased]`:** en los commits de la fase I, BE `ccb995ac` y FE `70b8dc80`.
- **Fusión con `--no-ff` y push:** BE `4aa4e3a3`, FE `ada69b6d`. El código de `develop` es idéntico al de la rama probada.
- **Comprobado en `develop`:** `dotnet build` 0 errores; `Wms.Tests` completa, 4.467 / 4.467; `yarn typecheck` 0 errores. No se repitieron las demás suites: el código no cambió desde §1.
- **O-1 (§6):** el usuario la respondió el 2026-12-22 (opción A). El ajuste (BE `4d303e39`) está en `develop` desde ese día: fusión `--no-ff` BE `576f3d5a`, idéntica a la rama probada.
- La rama `s12/f07-facturacion-cobros` se conserva en los dos repos.
