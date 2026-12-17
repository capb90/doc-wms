# Informe de la fase I — Primer peso antes del cobro (compuertas, QA en el navegador y documentos)

> **Fecha de corte:** 2026-12-17. **Plan:** `planes/sprint-11/plan-cerrado-primer-peso-antes-del-cobro-2026-12-16.md` (fase I, con P1 = A y P2 = A). **Decisión:** `DEC-122`.
> **Código probado:** rama `ac/primer-peso-antes-del-cobro`, publicada en los dos repos, sin cambios en esta fase.
> - **BE `06a864bf`:** BE-1 (`62e4f044`) y BE-2 (`06a864bf`).
> - **FE `94ded13`:** FE-1.
>
> Referencia «antes»: `develop` BE `04e4f0bd` (cifras de `contexto/estado.md`, fila del cobro propio) y FE `2f79f11`.
> **Ambiente:** local, con la base `wmsdb` (Docker, puerto 5433). El API de la rama en `http://localhost:5300` (`dotnet run --no-launch-profile`) y el frontend de la rama en `http://localhost:3020` (dev server), con entradas propias en `.claude/launch.json` (`wms-api-primer-peso` y `wms-frontend-primer-peso`). Los puertos 5281 y 3000 del usuario estaban libres y no se tocaron. Navegador integrado a 1440 × 900. Los dos servidores quedaron detenidos al terminar.
> **Migraciones:** ninguna en este plan; `has-pending-model-changes` sale limpio. No se tocaron `wms_capacitacion`, `wms_ensayo_df` ni staging.
> **Usuarios:** `bascula` (en el navegador y por el API) y `vigilancia` (ingresos nuevos, por el API), de los de prueba por rol de `Frontend/wms/README.md`. Sin contraseñas en este documento.
> **Datos:** preparados solo con la app o con el API; las consultas SQL fueron de solo lectura.
> **Evidencias:** `planes/sprint-11/evidencias-primer-peso-antes-del-cobro/`.
> **Sin fusionar en `develop` ni desplegar:** esperan la QA y la aprobación del usuario.

## 1. Compuertas (suite completa)

| Compuerta | Antes (`develop`) | Después (BE `06a864bf`, FE `94ded13`) | Resultado |
| --- | --- | --- | --- |
| `dotnet build Wms.sln` | 0 errores, 244 avisos | **0 errores, 244 avisos** (BE-2 comparó los avisos por archivo: ninguno nuevo) | Verde |
| `dotnet ef migrations has-pending-model-changes` | Limpio | **Limpio** («No changes have been made to the model since the last migration.») | Verde |
| `dotnet test Wms.Tests` | 4072 | **4088 de 4088** (BE-1 dejó 4080, con las 9 de `CycleFirstWeightRulesTests`; BE-2 sumó las 8 de `ChargeFirstWeightRuleTests`) | Verde |
| `dotnet test Wms.IntegrationTests` | 1352 de 1352 | **1371 de 1371** (9 min 12 s, sin intermitentes) | Verde |
| `yarn test` | 2006 en 278 archivos (ver nota) | **2015 de 2015** en 279 archivos, exit 0 | Verde |
| `yarn typecheck` | 0 | **0** `error TS`, exit 0 | Verde |
| `yarn lint` | 954 problemas: 395 errores, 559 avisos | **954 problemas: 395 errores, 559 avisos**, exit 1 | Sin cambio |
| `yarn build` | Exit 0 | **Exit 0** («Build complete!») | Verde |

- **El «antes» de `yarn test`** se deduce, no se midió: la única diferencia de pruebas entre `2f79f11` y `94ded13` es el spec nuevo `test/unit/weighbridge/process-flow.spec.ts`, con 9 pruebas (`git diff --stat 2f79f11 94ded13 -- test`). Correr la suite en un `git worktree` temporal de `2f79f11` falló por el entorno (Vite no sirve el `node_modules` enlazado fuera de la raíz), así que se borró el worktree.
- **El lint** sale con exit 1 por los 395 errores previos. FE-1 ya había corrido `eslint` sobre sus tres archivos sin problemas.
- **Los intermitentes conocidos** (`WeighbridgeHistoryTests.Exits_HaveTheLegacyColumns` y `ExitGuideChargeTests.GuideServiceInactive_Returns409`) pasaron en esta corrida.
- Las compuertas del FE corrieron antes de levantar el dev server, y las del BE antes de levantar el API.

## 2. Datos

### 2.1 Cobrados sin pesaje en `wmsdb` (consulta de lectura, antes de la QA)

Siete ciclos «listos para pesar» sin pesajes, con el vínculo sin primer peso: los cinco del plan (2026-12-08) y dos ingresos del 2026-12-17 (madrugada, hora UTC), anteriores a esta fase.

| Placa | Tipo | Modo de pago | Pesajes | Servicio / ciclo | Uso en esta fase |
| --- | --- | --- | --- | --- | --- |
| QRI090 | Salida | Contado | Con repesaje | `029a282a-…` / `b8b1428b-…` | **QA-PP-01** (el hallazgo) |
| QRI317 | Solo báscula | Contado | Uno | `b54ed99d-…` / `730bd91e-…` | **QA-PP-02** |
| QRI223 | Ingreso (Importación) | Contado | Con repesaje | `d1f5a5cd-…` / `8a31a062-…` | **QA-PP-03** en pantalla |
| FGT4590 | Ingreso (Importación) | Contado | Con repesaje | `bad058a6-…` / `a2a4e8a1-…` | QA-PP-03 por el API, solo el 400 (no cambió nada): **queda para el usuario** |
| QRI515 | Solo báscula | Contado | Uno | `c8a9bccf-…` / `910962ab-…` | **Queda para el usuario** |
| QRI120 | Solo báscula | Por facturar | Uno | `1d8fb044-…` / `2a820876-…` | **Queda para el usuario** |
| FRG567 | Ingreso (Importación) | Contado | Uno | `397b3eee-…` / `888ef81b-…` | **Queda para el usuario** |

### 2.2 Creados en esta fase (con el API o la app)

Vehículos QPP601 a QPP606 (Colombia, Transportes Ejemplo 1) y sus ingresos de Vigilancia, con `POST vehicles` y `POST entry-logs` como `vigilancia`.

| Placa | Qué se hizo | Estado final |
| --- | --- | --- |
| QPP601 | Ingreso registrado en la app **sin peso** (CP-QPP-601, Arroz 100 en Estibas, manifiesto 15.000) | «Por pesar», sin ciclo (QA-PP-04 y QA-PP-05) |
| QPP602 | Ingreso registrado en la app con 28.000 (CP-QPP-602, Arroz 200, manifiesto 16.000); cobro de contado a Consumidor final; repesaje con tara 12.200; indicador corregido a 28.100 con motivo | Completado, tiquete `2026T00067` (QA-PP-07) |
| QPP603 | Salida registrada por el API sin peso (`output/initiate`; Báscula creó la salida `2026SM00028`) | «Por pesar», sin ciclo |
| QPP604 | Solo báscula registrado por el API sin peso (Cliente Ejemplo 2) | «Por pesar», sin ciclo |
| QPP605 | Solo báscula registrado por el API con 15.000 y cobrado de contado (control de QA-PP-06) | «Por repesar», tiquete `2026T00063` |
| QPP606 | Solo el ingreso de Vigilancia | «Sin iniciar» |

Los dos cobros de ingreso sin primer peso de QA-PP-06 se hicieron sobre ABC125 (servicio `ef64f193-…`, entrada `a985db21-…`), un registro «Por pesar» sin ciclo que ya existía. Con el 400 no se creó nada.

## 3. QA en el navegador y en el API (QA-PP-01 a 07)

| Caso | Resultado | Qué se vio | Evidencia |
| --- | --- | --- | --- |
| QA-PP-01 | **PASA** | QRI090 «Por pesar» en la cola → «Continuar» → Registro → P. Indicador 32.000 → «Guardar». **Sin el 400.** La página pasó al Tiquete con «Primer peso registrado.» y «La entrada queda «Por repesar».»: tiquete `2026T00064`, «Vehículo vacío 32.000 kg», «Pendiente: repesaje». En la base (lectura), el ciclo `b8b1428b-…` quedó `FirstWeightCaptured` con un pesaje `Tare` de 32.000, `captured_at` igual a la fecha del vínculo y autor `bascula` en los dos; el servicio sigue `Loading`. En la cola, «Por repesar». Ningún aviso `WeightModified` | `qa-pp-01-cola-qri090-por-pesar.jpg`, `qa-pp-01-tiquete-primer-peso-registrado.jpg`, `qa-pp-01-cola-qri090-por-repesar.jpg` |
| QA-PP-02 | **PASA** | QRI317 (solo báscula, de contado, un solo pesaje) → Registro → 18.000 → «Guardar». La página pasó al Tiquete con «Primer peso registrado.» y «El ciclo quedó completo.», tiquete `2026T00065`. En la base: ciclo `Complete`, pesaje `Gross` de 18.000 por `bascula`, servicio `Completed`. El registro pidió conductor y país porque el dato viejo no los tenía (validación anterior al plan): se eligieron Conductor QA RI y Colombia | `qa-pp-02-solo-bascula-ciclo-completo.jpg` |
| QA-PP-03 | **PASA** | QRI223 (ingreso de contado con repesaje). **Mercancía mayor que el indicador:** con indicador 10.000 y mercancía 12.000, la pantalla no guarda y marca «El peso de la mercancía no puede ser mayor que el peso del indicador.». **Por el API** (`PUT weighbridge/entries/{id}` sobre FGT4590, indicador 20.000 y mercancía 32.000): 400 con el mismo mensaje; el ciclo `a2a4e8a1-…` sigue sin pesajes y el vínculo sin primer peso. **Con 30.000 y 12.000:** la página pasó al Tiquete con «Primer peso registrado.», «Bruto 30.000 kg», «Tara calculada 18.000», «Mercancía 12.000», tiquete `2026T00066`. En la base: pesaje `Gross` de 30.000 por `bascula`, ciclo `FirstWeightCaptured`, entrada con `entry_weighing_id` y su tiquete. Antes, el indicador se ignoraba | `qa-pp-03-mercancia-mayor-que-indicador-rechazada.jpg`, `qa-pp-03-ingreso-bruto-tiquete.jpg` |
| QA-PP-04 | **PASA** | QPP601 «Sin iniciar» → «Atender» → Entrada, con todo menos el P. Indicador → «Guardar». La advertencia dice: «No registró el primer peso. La entrada quedará «Por pesar» en la cola y no se podrá cobrar hasta pesarla. ¿Guardar sin pesaje?», con «Volver» y «Guardar sin pesaje». Al confirmar, la página **volvió a la cola** (P2 = A) con «Registro guardado: la entrada queda «Por pesar».», y QPP601 sale «Por pesar» | `qa-pp-04-advertencia-guardar-sin-pesaje.jpg`, `qa-pp-04-vuelve-a-la-cola-por-pesar.jpg` |
| QA-PP-05 | **PASA** | `?paso=cobro` abierto a mano en QPP601: el paso muestra «Registre el primer peso antes de cobrar.» con «Ir al registro» (`data-testid="charge-needs-first-weight"` y `charge-needs-first-weight-go-to-registration`), sin el formulario de cobro. Enter no hizo ninguna petición de cobro (ni `process-payment` ni `start-pending-billing` en la red). «Ir al registro» lleva a `?paso=registro` | `qa-pp-05-cobro-bloqueado-sin-primer-peso.jpg` |
| QA-PP-06 | **PASA** | **Por el API, sin primer peso, los seis cobros dan 400** «Registre el primer peso en el registro antes de cobrar.»: `storage` (ABC125), `output` (QPP603) y `weighing-only` (QPP604), cada uno con `process-payment` y `start-pending-billing`. No se creó ningún ciclo para esos registros. **Control con primer peso:** QPP605 (solo báscula, 15.000) → `weighing-only/process-payment` 200, `PendingReweigh`, tiquete `2026T00063`, con un único pesaje `Gross` de 15.000, como antes. En pantalla, el cobro sin primer peso no se puede ni intentar (QA-PP-05). La matriz completa, con y sin primer peso, la cubren `PaymentRouteGuardTests` (12 casos, en verde) | Respuestas guardadas en la nota de cierre; sin captura |
| QA-PP-07 | **PASA** | **Flujo normal:** QPP602 con 28.000 y manifiesto 16.000 → «Guardar» → «Registro guardado: la entrada queda «Por cobrar».» y el Cobro (tara calculada 12.000, mercancía 16.000) → Consumidor final, Efectivo, «Cobrar $ 26.250» → «Cobro registrado.» y el Tiquete `2026T00067`, «Pendiente: repesaje». **Repesaje:** `?paso=repesaje`, tara 12.200 → «Repesaje registrado.» y «El ciclo quedó completo.», mercancía 15.800. **Corrección del ciclo completo:** Historial › Entradas › ⋮ › «Editar», indicador 28.100. Sin motivo, «Indique el motivo de la corrección (de 10 a 500 caracteres).» y no guarda; con motivo, «Registro corregido.». En la base, el bruto quedó 28.100 con `original_weight` 28.000 y el motivo, y salió el aviso «Modificación de Peso en Báscula» (`WeightModified`), el único de toda la sesión | `qa-pp-07-registro-con-peso-al-cobro.jpg`, `qa-pp-07-cobro-y-tiquete.jpg`, `qa-pp-07-repesaje-ciclo-completo.jpg`, `qa-pp-07-correccion-ciclo-completo-pide-motivo.jpg`, `qa-pp-07-correccion-con-motivo-guardada.jpg` |

## 4. Defectos

Ninguno. No se abrió ficha ni se tocó código en esta fase.

## 5. Observaciones para el usuario

No son defectos: son decisiones que tomaron las fases donde el plan callaba. El usuario debe confirmarlas o pedir el cambio.

**Decisión del usuario (2026-12-17), sobre las observaciones 1 y 3: «Déjalos así».** Con la restricción del cobro, ningún ciclo nuevo nace vacío y ningún código borra pesajes; los dos casos solo afectan a los camiones cobrados sin pesaje antes del despliegue, que Báscula pesa desde la cola.

1. **Comercio Exterior no pesa (BE-1):** si Comercio Exterior corrige un ingreso cuyo ciclo está vacío, su indicador sigue sin efecto, como antes. D6 rige solo para Báscula, porque registrar un pesaje y un tiquete es un acto de la báscula. Si el usuario quiere que también pese, es un cambio de una condición.
2. **Ciclo vacío compartido (BE-1):** si el ciclo vacío tiene otras entradas (anuladas incluidas), la corrección responde 409 «El ciclo del camión es compartido con otras entradas: el primer peso no se toma desde la corrección de una de ellas.». Con F01 D5 (un ciclo por entrada) no debería pasar en datos nuevos.
3. **La advertencia en un camión ya cobrado (FE-1):** «Guardar sin pesaje» sale también en un camión cobrado sin pesajes si se guarda sin peso, y dice «no se podrá cobrar hasta pesarla», que ahí no aplica (ya está cobrado). El guardado se queda en la página con «Registro corregido.».
4. **Texto sin uso (FE-1):** «Sin pesaje: la entrada queda «Por pesar»» de `chargeSummary` (`Frontend/wms/app/features/weighbridge/utils/charge-step.ts`) ya no sale, porque el formulario de cobro no se muestra sin primer peso. Se puede quitar en un ajuste.
5. **Trazabilidad (BE-2):** un camión recién cobrado sale «Falta repesaje» en el expediente (antes «Por pesar»), porque su ciclo nace con el primer pesaje. Es el efecto esperado de D1.
6. **El aviso de D9 (FE-1):** el plan pedía «un aviso de éxito» sin texto. Quedó «Primer peso registrado.», con «La entrada queda «Por repesar».» o «El ciclo quedó completo.» debajo (QA-PP-01 a 03).
7. **Datos viejos sin conductor ni país:** QRI317 y QRI223 pidieron conductor y país antes de guardar el peso: no tenían conductor, y su vehículo guarda el país como «CO», que el selector no reconoce. Es la validación de siempre del registro. De los que quedan para el usuario, QRI515 y QRI120 están igual (lo pedirán); FGT4590 y FRG567 traen conductor y «Colombia».

## 6. Documentos

- **`contexto/decisiones.md`:** nueva `DEC-122`, con D1 a D11 (P1 = A y P2 = A) y los desvíos aceptados de BE-1, BE-2 y FE-1.
- **Marcas de enmienda «*(enmendado por `DEC-122` …)*»:**
  - `planes/sprint-11/f03-bascula/plan-cerrado-f2-f03-bascula-2026-11-24.md`: D10 («Los dos casos llevan al Cobro») y la fila de `QA2-F03-035`;
  - `qa/casos-qa2-f03-bascula-2026-11-24.md`: `QA2-F03-035`.
  - `DEC-080` no cita AF-07 ni PR-03 en su texto, así que no lleva marca; `DEC-122` explica que deja sin efecto, para el cobro, el «se puede cobrar y pesar después» de AF-07. Los documentos de levantamiento no se reescribieron.
- **`contexto/estado.md`:** el hito del 2026-12-17, con la rama sin fusionar ni desplegar.
- La sesión orquestadora registra §8 del plan y `planes/README.md`.

## 7. Lo que le queda por probar al usuario

- **Su QA en local** desde la cola, sobre los camiones cobrados sin pesaje que quedan (§2.1): **QRI515** (solo báscula, de contado, un pesaje), **QRI120** (solo báscula, por facturar, un pesaje), **FGT4590** (ingreso de contado con repesaje) y **FRG567** (ingreso de contado, un pesaje). Al guardar el primer peso, la página debe pasar al Tiquete y el camión quedar «Por repesar» o «Completado».
- **«Guardar sin pesaje» y el Cobro bloqueado** con un registro nuevo: QPP606 está «Sin iniciar»; QPP601, QPP603 y QPP604 están «Por pesar» sin ciclo (al pesarlos, pasan a «Por cobrar» y se cobran como siempre).
- **Las observaciones de §5**, en especial la 1 (Comercio Exterior) y la 3 (el texto de la advertencia en un camión ya cobrado).
- **Para levantar la rama:** el API de la rama (`dotnet run --project Backend/wms-api/Wms.Api`) y el frontend (`yarn dev`) desde `Backend/wms-api` y `Frontend/wms`, los dos en `ac/primer-peso-antes-del-cobro`. Esta fase no dejó nada corriendo.

## 8. Despliegue

- **Sin migraciones ni relleno.** La fusión en `develop` y el despliegue van con la aprobación del usuario.
- **En staging,** con su aprobación, conviene **contar los camiones cobrados sin pesaje** (ciclos «listos para pesar» sin pesajes y sin anular) antes de desplegar. Con la rama, se destraban desde la cola: Báscula abre cada uno, registra el primer peso y guarda (D10). Después del despliegue, ya no se pueden crear.
- **Hábito del operario (H-009):** desde el despliegue, un camión que no se puede pesar no se cobra por adelantado; queda «Por pesar» en la cola hasta pesarlo.
