# Plan cerrado — Primer peso antes del cobro, y el ciclo cobrado sin pesajes toma el peso del registro

> **Fecha:** 16 de diciembre de 2026.
>
> **Estado:** **aprobado por el usuario el 2026-12-17, con P1 = A y P2 = A** («Apruebo las A»). **Ejecutado completo el 2026-12-17** (§8, `DEC-122`). QA del usuario aprobada y **en `develop` el 2026-12-17** (BE `a7c70635`, FE `60570d9`); **en staging como `v1.0.0-rc.7` el 2026-12-17**, sin migraciones.
>
> **Origen:** hallazgo del usuario del 2026-12-16 en local. Al tomar desde la cola de pesaje una salida «Por pesar» y guardar el primer peso (32.000), `PUT weighbridge/service-records/029a282a-…` respondió 400 «El pesaje aún no tiene el primer peso: regístrelo en la báscula.» Diagnóstico en §1. El usuario pidió, juntas:
> 1. la **restricción**: solo un registro con primer peso pasa al Cobro;
> 2. la **corrección**: un ciclo ya cobrado y sin pesajes recibe el primer peso desde el registro.
>
> **Base:** BE `develop` `04e4f0bd`; FE `develop` `2f79f11`; docs `main` `a223ce3`.
>
> **Rama:** `ac/primer-peso-antes-del-cobro`, en BE y FE, desde `develop`. Pasa a `develop` solo con la QA del usuario.
>
> **Backend:** sí, sin migración ni cambio de contrato (mismos endpoints y DTO; el cobro gana un 400 nuevo). **Frontend:** sí.
>
> **Rutas:** `B/` = `Backend/wms-api/`, `BW/` = `B/Wms.Application/Weighbridge/`, `F/` = `Frontend/wms/`, `FP/` = `F/app/pages/operations/weighbridge/process/[entryLogId].vue`.

---

## 1. Estado actual (con su fuente)

### 1.1 Cómo nace un ciclo cobrado sin pesajes

- El primer peso se escribe en el **Registro** (F03, D2). Es opcional: sin él, «Guardar» advierte «No registró los pesos… ¿Guardar sin pesaje?» y **lleva igual al Cobro** (`FP:480-489`, `FP:507-520`; F03 D10, `planes/sprint-11/f03-bascula/plan-cerrado-f2-f03-bascula-2026-11-24.md:54`; AF-07 y H-009 en `levantamiento-2026-11/fase_2-analisis-funcional-2026-11-19.md:332`, «se puede cobrar y pesar después»).
- El ciclo de báscula nace en el **cobro**, en seis handlers: `ProcessPayment` y `StartPendingBilling` de `Storage`, `Output` y `WeighingOnly` (p. ej. `BW/Commands/Output/ProcessPayment/ProcessOutputPaymentHandler.cs:188-207`). Si el vínculo tiene primer peso, el ciclo nace con ese pesaje; si no, queda «listo para pesar» y **sin pesajes** (`BW/Common/Services/RegisteredFirstWeighing.cs:28-29`). Su estado es «Por pesar» (`BW/Common/Services/WeighbridgeEntryStateResolver.cs:41-45`).

### 1.2 Por qué ese camión no se puede pesar

- Desde la cola, «Por pesar» abre el **Registro** (`F/app/features/weighbridge/utils/queue-display.ts:158`). No hay otro paso de pesaje: la única pantalla que registra pesajes es la del repesaje (`F/app/features/weighbridge/components/WeighbridgeReweighStep.vue`).
- **Salida y solo báscula:** con ciclo, `UpdateServiceRecordCommandHandler` solo corrige un primer pesaje que ya exista. Con el ciclo vacío lanza el 400 del hallazgo (`BW/Commands/UpdateServiceRecord/UpdateServiceRecordCommandHandler.cs:222-225`). El mensaje remite a una pantalla que ya no existe.
- **Ingreso:** con ciclo, `EntryCorrectionService.ApplyWeightsAsync` solo corrige el pesaje bruto si existe. Con el ciclo vacío **ignora el indicador sin error**: el peso no se guarda y el camión sigue «Por pesar» (`BW/Common/Services/EntryCorrectionService.cs:384-410`).

### 1.3 Datos

En `wmsdb` hay **5 ciclos «listos para pesar» sin pesajes** y con el vínculo sin primer peso: 4 de contado y 1 por facturar. Uno es la salida del hallazgo (`029a282a-…`, ciclo `b8b1428b-…`, creada el 2026-12-08). En staging no se revisó: hace falta la aprobación del usuario.

## 2. Decisiones

- **D1 — No se cobra sin primer peso** (pedido del usuario, 2026-12-16). Vale para ingreso, salida y solo báscula, de contado y por facturar, y también para la entrada duplicada y el convenio en $ 0, que también crean el ciclo en el cobro. Revierte la parte de F03 D10 / AF-07 que llevaba «Guardar sin pesaje» al Cobro: el caso H-009 (conductor ausente, camión fuera de horario) queda «Por pesar» hasta que se pese, y entonces se cobra.
- **D2 — La regla en el backend (si P1 = A).** Clase pura `ChargeFirstWeightRule` en `BW/Common/Services/` con el mensaje «Registre el primer peso en el registro antes de cobrar.» (`BadRequestException`). Los seis handlers la llaman después de su control de «ya existe un ciclo», con el vínculo de `WeighbridgeEntryLink.FindAsync`.
- **D3 — «Guardar sin pesaje» ya no lleva al Cobro.** La advertencia queda, con este texto: «No registró el primer peso. La entrada quedará «Por pesar» en la cola y no se podrá cobrar hasta pesarla. ¿Guardar sin pesaje?». Después del guardado, según P2. El aviso de éxito: «Registro guardado: la entrada queda «Por pesar».»
- **D4 — El paso Cobro, bloqueado sin primer peso.** Con `registration.state === "PendingWeighing"` y sin ciclo, el paso muestra «Registre el primer peso antes de cobrar.» con «Ir al registro», en lugar de `WeighbridgeChargeStep` (`FP:865-885`); Enter no hace nada. La cola no cambia: «Por pesar» ya abre el Registro.
- **D5 — El ciclo cobrado sin pesajes toma el primer peso del registro (salida y solo báscula).** En `UpdateServiceRecordCommandHandler`, si el ciclo existe, no tiene pesajes y llega `FirstWeight > 0`: se fija el primer peso del vínculo (`RegistrationFirstWeight.Apply`) y, después de guardar y dentro de la misma transacción, se llama a `RegisteredFirstWeighing.ApplyAsync` con el tipo por defecto de su cobro (tara en salida, bruto en solo báscula). Es **el mismo camino del cobro**: tipo configurado, fecha y autor del registro, número de tiquete, cierre si es de un solo pesaje y sincronía de la salida (`RecordWeighingHandler` usa la transacción abierta, `BW/Commands/Common/RecordWeighing/RecordWeighingHandler.cs:110-111`). El cambio se anota «Primer peso: — → 32.000». Sale `NoFirstWeighingMessage`.
- **D6 — Lo mismo en el ingreso.** En `EntryCorrectionService.ApplyWeightsAsync`, con el ciclo vacío y el indicador, se aplica `ApplyFirstWeight` (vínculo y validación de la mercancía contra el indicador) y después `RegisteredFirstWeighing.ApplyAsync` con bruto. Con esto el indicador ya no se ignora sin aviso.
- **D7 — «Req. 2.º pesaje» antes del primer pesaje.** Si el mismo guardado cambia el modo, el cambio (`SecondWeighingSwitch`) se aplica antes de registrar el pesaje, para que un ciclo de un solo pesaje se cierre.
- **D8 — Sin motivo ni aviso.** El ciclo no está completo, así que no se pide motivo ni sale «Modificación de Peso en Báscula» (F03 D35 rige solo con el ciclo completo).
- **D9 — Después del guardado en el frontend.** Si el camión estaba «Por pesar» con ciclo y la respuesta trae otro estado («Por repesar» o «Completado»), la página pasa al **Tiquete**, como después del cobro (`FP:642-657`). Si no, «Registro corregido.», como hoy (`FP:480-484`).
- **D10 — Datos existentes sin relleno.** Los camiones cobrados sin pesaje se destraban desde la cola con D5 y D6: no hay script ni endpoint de relleno. El conteo de staging se hace en el despliegue, con la aprobación del usuario.
- **D11 — Sin migración ni cambio de contrato.** El endpoint de pesajes (`POST weighbridge/cycles/{id}/weighings`) sigue igual: lo usa el repesaje.

## 3. Fases

| Fase | Repo | Qué | Criterio de salida |
| --- | --- | --- | --- |
| BE-1 | BE | D5 a D8: `UpdateServiceRecordCommandHandler` (inyecta `RegisteredFirstWeighing`), `UpdateServiceRecordCommand` (sale el mensaje) y `EntryCorrectionService`. Pruebas de integración: salida de contado con ciclo vacío y un solo pesaje (se cierra, con tiquete), salida con repesaje («Por repesar»), solo báscula por facturar e ingreso (pesaje bruto, mercancía validada) | Pruebas de lo tocado en verde; commit y push |
| BE-2 | BE | D1 y D2 (solo si P1 = A): regla pura con sus pruebas unitarias, los seis handlers y `PaymentRouteGuardTests`. Se adaptan las pruebas de integración que cobran antes de pesar: unos 45 archivos cobran por API y 31 registran pesajes después. Los ayudantes compartidos (`F03Scenario`, `WeighbridgeFlow`, `ImportExitScenario` y los `Pay*`/`Charge*` locales) mandan el primer peso en el registro y dejan de enviar el primer `POST …/weighings` | `Wms.Tests` y `Wms.IntegrationTests` completos en verde; commit y push |
| FE-1 | FE | D3, D4 y D9 en `FP`, con sus specs (`test/unit/weighbridge/`) | `yarn test`, `yarn typecheck`, `yarn build` y `yarn lint` de lo tocado; commit y push |
| I | BE, FE, docs | Compuertas completas; QA-PP-01 a 07 en local sobre los 5 camiones de `wmsdb` y casos nuevos; `DEC-122`; `contexto/estado.md`, este plan y `planes/README.md` | Casos en PASA; cifras antes y después |

BE-1 va primero porque destraba los camiones que ya existen. FE-1 no depende de BE-2.

## 4. Casos de QA (fase I)

| Caso | Qué se verifica |
| --- | --- |
| QA-PP-01 | La salida del hallazgo (`029a282a-…`, de contado, con 2.º pesaje): desde la cola, Registro, 32.000, «Guardar». Sin 400; el ciclo tiene el pesaje de tara con su fecha y su autor; queda «Por repesar» y la página pasa al Tiquete |
| QA-PP-02 | Solo báscula cobrado sin peso y de un solo pesaje: con el peso, el ciclo se cierra y el tiquete sale con número |
| QA-PP-03 | Ingreso cobrado sin peso: el indicador queda como pesaje bruto (antes se ignoraba); una mercancía mayor que el indicador se rechaza |
| QA-PP-04 | Registro nuevo sin peso: la advertencia de D3; después del guardado, P2; en la cola, «Por pesar» |
| QA-PP-05 | Paso Cobro abierto a mano (`?paso=cobro`) en un «Por pesar» sin ciclo: el mensaje de D4, sin el formulario de cobro |
| QA-PP-06 | (P1 = A) Los seis cobros por API sin primer peso: 400 con el mensaje de D2. Con primer peso, igual que hoy |
| QA-PP-07 | Regresión: registro con peso, «Por cobrar», Cobro y Tiquete igual que hoy; el repesaje y la corrección de un ciclo completo (con motivo) sin cambios |

## 5. Riesgos

- **BE-2 es la fase grande.** Muchas pruebas de integración cobran y después pesan por API. Al adaptarlas, el ciclo nace con el primer pesaje: hay que cuidar que cada prueba siga verificando lo mismo, sin borrar aserciones.
- **Cambio de hábito del operario (H-009).** Un camión que no se puede pesar ya no se cobra por adelantado. Es la decisión del usuario.
- **Página desactualizada.** El bloqueo de D4 se basa en lo que trae la consulta del registro. Con P1 = B, otra pestaña o una página vieja todavía podrían cobrar sin peso; con P1 = A, el API lo impide. En los dos casos, D5 y D6 dejan el camión recuperable.
- **Cierre de la salida.** Con un solo pesaje, el primer peso cierra el ciclo y sincroniza la salida por `CompleteCycleCommand`, igual que en el cobro. QA-PP-01 y 02 lo cubren.

## 6. Preguntas para el usuario

**Respuesta del usuario (2026-12-17):** «Apruebo las A»: **P1 = A** (la restricción en el backend y en el frontend, con BE-2) y **P2 = A** (después de «Guardar sin pesaje», vuelve a la cola).

**Precisión de la ejecución.** Con BE-2, el API ya no deja crear un ciclo cobrado sin pesajes. Las pruebas de BE-1 arman ese estado en **un solo ayudante compartido**; BE-2 lo cambia para sembrar el ciclo vacío por el `DbContext`, como un dato anterior a la restricción.

**Orden de ejecución.** BE-1 y FE-1 corren en paralelo (repos distintos); BE-2 sigue a BE-1 en la misma rama del backend; I va al final.

- **P1 — Dónde vive la restricción:**
  - **A (recomendada):** en el backend y en el frontend. El API rechaza el cobro sin primer peso, así que no depende de la pantalla. Costo: la fase BE-2, que adapta las pruebas de integración que hoy cobran antes de pesar.
  - **B:** solo en el frontend. Es más pequeña (sin BE-2). El API seguiría aceptando un cobro sin peso, pero con D5 y D6 ese estado ya no bloquea al camión.
- **P2 — Después de «Guardar sin pesaje»:**
  - **A (recomendada):** vuelve a la cola, con el camión «Por pesar», para atender el siguiente.
  - **B:** se queda en el registro del camión.

## 7. Mensajes de commit sugeridos

- BE-1: `fix(bascula): el ciclo cobrado sin pesajes toma el primer peso del registro (BE-1, primer peso antes del cobro)`
- BE-2: `feat(bascula): el cobro exige el primer peso del registro (BE-2, primer peso antes del cobro)`
- FE-1: `feat(bascula): sin primer peso no se pasa al cobro y «Guardar sin pesaje» deja el camión «Por pesar» (FE-1, primer peso antes del cobro)`

## 8. Registro de ejecución

| Fase | Estado | Commit | Notas |
| --- | --- | --- | --- |
| BE-1 | **Cerrada el 2026-12-17** | BE `62e4f044` | D5 a D8. `UpdateServiceRecordCommandHandler` y `EntryCorrectionService` registran el primer pesaje del ciclo vacío con `RegisteredFirstWeighing` (tara en salida, bruto en solo báscula e ingreso); sale `NoFirstWeighingMessage`. Regla pura `CycleFirstWeightRules` (corregir, registrar el primero o nada). Ayudante `PaidWithoutWeighingScenario` (su `CreateEmptyCycleAsync` lo cambia BE-2). Decisiones conservadoras: la corrección de Comercio Exterior de una entrada con ciclo vacío sigue sin efecto en el indicador; un ciclo vacío compartido por varias entradas responde 409; ciclo sin vínculo, 400. Pruebas: `Wms.Tests` 4080 en verde; 7 de integración nuevas y 73 de las clases de corrección, cola, registro y salida en verde |
| BE-2 | **Cerrada el 2026-12-17** | BE `06a864bf` | D1 y D2. Regla pura `ChargeFirstWeightRule` («Registre el primer peso en el registro antes de cobrar.»; sin vínculo, otro 400 sin crear nada), llamada en los seis cobros después del control de «ya existe un ciclo» y antes de la tarifa, la duplicada y la factura. Ningún código de producción cobra fuera de `WeighbridgeController`. `PaidWithoutWeighingScenario` siembra el ciclo vacío por el `DbContext`. Ayudantes y cobros locales mandan el primer peso en el registro y ya no envían el primer `POST …/weighings`; ninguna prueba borrada (cinco pasaron al ayudante de BE-1, dos al 400 nuevo, una al 400 del registro, dos renombradas). `PaymentRouteGuardTests`: los seis cobros con y sin primer peso (QA-PP-06). Efecto visible: un camión cobrado ahora sale «Falta repesaje» en Trazabilidad (antes «Por pesar»), porque su ciclo nace con el primer pesaje. Compuertas: `build` 0 errores, 244 avisos (ninguno nuevo); `Wms.Tests` 4080 → 4088; `Wms.IntegrationTests` 1358 de 1359 (intermitente `ExitGuideChargeTests.GuideServiceInactive_Returns409`, 3 de 3 sola) → 1371 de 1371 |
| FE-1 | **Cerrada el 2026-12-17** | FE `94ded13` | D3 (texto nuevo; sin primer peso vuelve a la cola), D4 (`charge-needs-first-weight`) y D9 (pasa al Tiquete con «Primer peso registrado.»; en el ingreso el estado sale de la consulta refrescada). Reglas puras `chargeGate` y `afterSave` en `process-flow.ts`, 9 specs. Compuertas: specs de báscula 110 → 119; `typecheck` 0; `lint` 395 → 395 (ninguno en lo tocado); `build` 0. Sin prueba en el navegador: va en la fase I |
| I | **Cerrada el 2026-12-17** | Sin commits de código (BE `06a864bf`, FE `94ded13`); docs `06bada5` | Compuertas sobre el código final: `build` 0 errores; `Wms.Tests` 4072 → 4088; `Wms.IntegrationTests` 1352 → 1371; `has-pending-model-changes` limpio; `yarn test` 2006 → 2015 (el «antes» deducido); `typecheck` 0; `lint` 395 errores y 559 avisos, igual; `build` pasa. QA-PP-01 a 07 en **PASA**, sin defectos: la salida del hallazgo (QRI090) toma el primer peso desde la cola y pasa al tiquete `2026T00064`; los seis cobros sin primer peso dan 400 por el API. `DEC-122`, enmiendas de F03 D10 y `QA2-F03-035`, fila de `estado.md` e informe `informe-qa-primer-peso-antes-del-cobro-2026-12-17.md` (siete observaciones en §5). Quedan para el usuario cuatro camiones cobrados sin pesar (QRI515, QRI120, FGT4590, FRG567) y QPP601 a QPP606. **Falta la QA del usuario;** luego la fusión en `develop` y el despliegue (sin migraciones) con su aprobación |
| Fusión | **Hecha el 2026-12-17** | BE `a7c70635`, FE `60570d9` (`--no-ff` en `develop`) | QA del usuario aprobada («QA aprobada, fusiona a develop»). `develop` no se había movido desde la base, así que el árbol fusionado es el probado en la rama. Observaciones 1 y 3 del informe: el usuario las deja así (docs `a6ce918`). **Sin desplegar:** el usuario lo despliega después de otro ajuste en curso; sin migraciones; con su aprobación, contar antes en staging los camiones cobrados sin pesaje |
| Despliegue | **Hecho el 2026-12-17** | BE `cc93fa69`, FE `0ab286c` (CHANGELOG, etiqueta `v1.0.0-rc.7`) | Con la aprobación del usuario («Despliega a staging la rama develop, con los ultimos ajsutes realizados»), junto con `DEC-121`, `DEC-122` y `DEC-123`. Sin migraciones. Antes de desplegar, una consulta de solo lectura no halló ciclos cobrados sin pesajes en staging: no queda ningún camión por destrabar desde la cola. Respaldo previo `53be4a76`; `smoke` OK; conteos iguales antes y después (pendientes 133, facturas 133, depósitos 106) |
