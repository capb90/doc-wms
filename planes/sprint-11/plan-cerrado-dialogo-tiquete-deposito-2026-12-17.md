# Plan cerrado — «Tiquete» del depósito con el diálogo de impresión de Báscula

> **Fecha:** 17 de diciembre de 2026.
>
> **Estado:** **En `develop` y en staging como `v1.0.0-rc.9` el 2026-12-17** («Sí, fusiona y despliega»; fusiones BE `05805683`, FE `5ccc966`; CHANGELOG BE `7fbcd710`, FE `96583f6`; respaldo previo `688b2467`; sin migraciones); QA del usuario aprobada. **Aprobado por el usuario el 2026-12-17, con P1 = A y P2 = B** («P1 = A y P2 = B»). Una sesión por fase, orquestada (notas en `.orquestacion/dialogo-tiquete-deposito/`). BE-1 y FE-1 tocan repos distintos y corren en paralelo; I va al cerrar las dos. **BE-1 cerrada el 2026-12-17** (BE `81dc75a2`); **FE-1 cerrada el 2026-12-17** (FE `7e31ef3`); **fase I cerrada el 2026-12-17** (docs `d44a963`, `DEC-125`): compuertas en verde y QA-DT-01 a 05 en PASA, sin defectos. QA del usuario aprobada; en `develop` y en staging como `v1.0.0-rc.9`.
>
> **Pedido del usuario (2026-12-17):** «en el detalle de un depósito en las entradas, se permite imprimir el ticket de una entrada pero no deja escoger las opciones como en báscula». La captura muestra el diálogo «Imprimir tiquete · {placa} · {tiquete}» de Báscula: «Qué imprimir» (Entrada, Tara, Repesaje), «Incluir recibo» y «Observación (opcional)».
>
> **Base:** BE `develop` `a77be50b`; FE `develop` `c714347` (`v1.0.0-rc.8`); docs `main` `6bebdf7`.
>
> **Rama:** `ac/dialogo-tiquete-deposito` desde `develop`, en BE y FE (P2 = B). Pasa a `develop` solo con la QA del usuario; la próxima etiqueta es `v1.0.0-rc.9`.
>
> **Migraciones:** ninguna. **Contratos:** ninguno nuevo; se reutilizan C-F03-34 (detalle del ciclo), C-F03-35 (PDF con secciones y recibo) y C-F03-36 (observación).
>
> **Rutas:** `B/` = `Backend/wms-api/`, `F/` = `Frontend/wms/app/`.

---

## 1. Estado actual (con su fuente)

- **Detalle del depósito › Entradas.** El menú de la fila tiene «Tiquete» (`F/features/foreign-trade/components/DepositEntriesStage.vue:83`), visible si la entrada está vigente y tiene ciclo de báscula. Al elegirlo llama a `useEntryPrints().printTicket` (`:131-132`), que pide el PDF directo con secciones fijas: `{ sections: ["Entry", "Tare"], receipt: false }` (`F/features/foreign-trade/composables/deposit.queries.ts:14, 90-91`). No se puede quitar la tara, imprimir el repesaje, incluir el recibo ni poner una observación.
- **Fila expandida de la tabla de depósitos** («Pesajes y desglose de mercancía», Importación, Exportación e Inspección). Su «Tiquete» por camión (`DepositListExpansion.vue:62, 66-69`) usa el mismo `printTicket` y tiene la misma limitación.
- **Báscula** ya tiene el diálogo que pide el usuario: `F/features/weighbridge/components/TicketPrintDialog.vue` (DEC-080 F03 D33, P-BAS-13). Las reglas de las casillas están en `F/features/weighbridge/utils/ticket-print.ts`: llegan marcadas las secciones que existen y las demás salen deshabilitadas. Lo abre `WeighbridgeEntryDialogs.open("print", clave)` (`WeighbridgeEntryDialogs.vue:86-107`), que lee el detalle del ciclo.
- **La etapa Entradas ya monta `WeighbridgeEntryDialogs`** (`DepositEntriesStage.vue:112, 281`) para «Repesar» y «Anular pesaje»; está montado para todos los roles.
- **Permisos del API:**
  - El detalle del ciclo (`GET weighbridge/cycles/{id}/detail`) y el PDF (`GET weighbridge/{id}/ticket/pdf`) son de `ActiveUser` (`B/Wms.Api/Controllers/v1/WeighbridgeCycleReadController.cs:24, 78-115`): CE los puede usar.
  - Guardar la observación (`PATCH weighbridge/{id}/ticket-observations`) es de `ScaleAccess`, o sea Admin y Báscula (`WeighbridgeController.cs:65, 866`; `B/Wms.Domain/Security/WmsPolicyRoles.cs:55`).
  - El detalle del depósito es de Admin y CE (`requiredRoles: ["Admin", "ForeignTrade"]` en `F/pages/foreign-trade/{imports,exports,inspections}/[id]/index.vue`).
  - **Consecuencia:** el diálogo de Báscula, tal como está, siempre guarda la observación antes de imprimir (`TicketPrintDialog.vue:50-60`). Para un usuario de CE ese guardado da 403 y el tiquete no sale. Por eso existe P2.

## 2. Decisiones

- **D1 — «Tiquete» de la etapa Entradas abre el diálogo de Báscula.**
  - Es el mismo `TicketPrintDialog`, sin copia: el título «Imprimir tiquete · {placa} · {tiquete}»; las casillas «Entrada», «Tara» y «Repesaje» con sus pesos (las que existen, marcadas; las demás, deshabilitadas); «Incluir recibo ($ valor)» apagado; «Observación (opcional)» con la guardada; un solo «Imprimir».
  - La etapa lo abre con `dialogs.value?.open("print", { kind: "cycle", id: entry.weighbridgeCycleId })`. Mientras se lee el pesaje, la fila muestra su espera, como hoy.
  - Si no se puede leer el pesaje, sale el aviso de siempre: «No se pudo abrir la entrada.».
  - La acción conserva su rótulo, su icono y su regla de visibilidad (vigente y con ciclo).
- **D2 — Fila expandida de la tabla de depósitos (P1 = A).**
  - Su «Tiquete» abre el mismo diálogo, en Importación, Exportación e Inspección.
  - El componente lee el detalle del ciclo al elegir la acción (`fetchWeighbridgeDetail`) y monta un solo `TicketPrintDialog` por fila expandida.
- **D3 — CE también edita la observación (P2 = B).**
  - El `PATCH weighbridge/{id}/ticket-observations` (C-F03-36) pasa a una política nueva, `TicketObservationAccess` = Admin, Báscula y CE, en `WmsPolicyRoles.cs`.
  - El resto de `WeighbridgeController` sigue en `ScaleAccess`. Como la política de la clase se suma a la del método, el endpoint sale de `WeighbridgeController`, con la misma ruta, el mismo cuerpo y la misma respuesta. Es el patrón del PDF, que ya se movió a `WeighbridgeCycleReadController` (`WeighbridgeController.cs:886-888`).
  - Facturación, Bodega y Portería siguen sin poder guardarla (403). Báscula y Admin no pierden nada (`DEC-005`).
  - El diálogo no cambia: la observación es editable para todos los que lo abren y se guarda al imprimir, como hoy.
- **D4 — Báscula no cambia.** El diálogo se ve y funciona igual en el paso Tiquete, el historial, el drawer y `cycles/[id]`. Allí solo entran Admin y Báscula, que siempre editan la observación.
- **D5 — Limpieza.** Si ya nadie usa `useEntryPrints().printTicket` y su `TICKET_SECTIONS` fijo (`deposit.queries.ts:14, 90-91`), se quitan. `printVehicleCard` y la «Tarjeta del vehículo» se quedan como están.
- **D6 — El PDF no cambia.** Las secciones, los pesos y los rótulos siguen `DEC-120`. Imprimir sigue marcando la primera impresión del ciclo, como hoy desde el depósito y desde Báscula.

## 3. Fases

| Fase | Repo | Qué | Criterio de salida |
| --- | --- | --- | --- |
| BE-1 | BE | D3: la política `TicketObservationAccess` y el endpoint fuera de `WeighbridgeController`, con la misma ruta y el mismo contrato. Pruebas: la fila nueva en `WmsPolicyRolesTests.cs` y, en integración, CE guarda (200), Facturación no (403) y Báscula sigue guardando | `dotnet build` y las pruebas de lo tocado; commit y push |
| FE-1 | FE | D1, D2, D4 y D5 (D3 no cambia el frontend). Specs: `DepositEntriesStage.spec.ts` («Tiquete» abre el diálogo con las casillas y no pide el PDF directo) y uno de la fila expandida (lo mismo) | `yarn test` de lo tocado, `yarn typecheck` y lint sin errores nuevos; commit y push |
| I | BE, FE, docs | QA-DT-01 a 05 en el navegador; `dotnet build`, `dotnet test` de `Wms.Tests` y `Wms.IntegrationTests`; `yarn test` completo, `typecheck`, lint y `build`; `DEC-125`; `contexto/estado.md`, este plan y `planes/README.md` | Casos en PASA; cifras antes y después |

## 4. Casos de QA (fase I)

| Caso | Qué se verifica |
| --- | --- |
| QA-DT-01 | Admin, Importaciones › detalle › Entradas › «Tiquete»: el diálogo es igual al de Báscula. Con el repesaje pendiente, «Repesaje» sale deshabilitada. Imprimir solo «Tara» da un PDF con esa sección; con «Incluir recibo», sale el recibo |
| QA-DT-02 | Admin cambia la observación desde el depósito: sale en el PDF y Báscula la ve en su diálogo |
| QA-DT-03 | Usuario de CE desde el detalle: cambia la observación, el tiquete sale con ella y Báscula la ve guardada |
| QA-DT-04 | Fila expandida de la tabla: el mismo diálogo en Importación, Exportación e Inspección |
| QA-DT-05 | Báscula: el diálogo sigue igual en el historial y en el paso Tiquete. Una entrada anulada o sin ciclo no ofrece «Tiquete» |

## 5. Riesgos

- **403 de CE al guardar la observación:** lo resuelve D3. Mientras BE-1 no esté en el API, CE no podría imprimir desde el diálogo: BE-1 y FE-1 se fusionan juntas.
- **Recarga tras imprimir:** `WeighbridgeEntryDialogs` emite `changed` y la etapa invalida `['foreign-trade']` y Báscula (`refreshAfterCorrection`). Es una recarga de más, sin efecto visible; se acepta para no tocar el componente compartido.
- **Un clic extra:** quien imprimía con un clic ahora pasa por el diálogo. Es lo que pide el usuario y es igual que en Báscula.

## 6. Fuera de alcance

- El contenido del PDF del tiquete (`DEC-120`) y la tarjeta del vehículo.
- Quién puede abrir el detalle del depósito y las demás acciones de Báscula en la etapa («Repesar», «Anular pesaje»).
- La página «Tickets de ingreso» de CE.

## 7. Preguntas para el usuario

**Respuesta del usuario (2026-12-17):** «P1 = A y P2 = B». Resueltas en D2 y D3.

- **P1 — La fila expandida de la tabla de depósitos** («Pesajes y desglose de mercancía»), que también imprime el tiquete con secciones fijas:
  - **A (recomendada):** usa el mismo diálogo, para que el tiquete se imprima igual en todos lados.
  - **B:** se queda como está; solo cambia el detalle del depósito.
- **P2 — La observación cuando imprime CE:**
  - **A (recomendada):** CE la ve sin poder cambiarla y el tiquete sale con la guardada; Admin y Báscula la editan como hoy. Solo frontend, sin abrir permisos.
  - **B:** CE también la edita y queda guardada para Báscula. Cambia un permiso del API (fase BE-1).

## 8. Mensajes de commit sugeridos

- BE-1: `feat(bascula): CE puede guardar la observación del tiquete (BE-1, diálogo del tiquete en el depósito)`
- FE-1: `feat(ce): «Tiquete» del depósito abre el diálogo de impresión de Báscula (FE-1, diálogo del tiquete en el depósito)`
- I: `docs(dialogo-tiquete-deposito): QA del diálogo del tiquete en el depósito y DEC-125`

## 9. Registro de ejecución

| Fase | Estado | Commit | Notas |
| --- | --- | --- | --- |
| BE-1 | **Cerrada el 2026-12-17** | BE `81dc75a2` | D3: política `TicketObservationAccess` (Admin, Báscula, CE) y el `PATCH weighbridge/{id}/ticket-observations` en un controlador propio, `WeighbridgeTicketObservationsController.cs`, con la política en la clase; misma ruta, cuerpo, respuesta y códigos. Nota en `WeighbridgeController`. Elección: controlador propio y no `WeighbridgeCycleReadController`, que es de lecturas para cualquier usuario activo (mismo caso que `WeighbridgeProductsController`). `WmsPolicyRolesTests` 39/39; `WeighbridgeDetailTests` 5/5 (CE guarda, 200, y el detalle la devuelve; 404 y 400 para CE; Facturación, Bodega y Portería, 403, sin cambiar la observación). Build: 0 errores y 244 avisos, igual que la base. Desvío menor: con un ID inválido el 400 sale del validador, con su mensaje (ya era así). Nota: `.orquestacion/dialogo-tiquete-deposito/be-1-cierre.md` |
| FE-1 | **Cerrada el 2026-12-17** | FE `7e31ef3` | D1: «Tiquete» de la etapa Entradas abre `TicketPrintDialog` con `WeighbridgeEntryDialogs.open("print", …)`; la espera es de la fila que lo pidió (ref local, `entry-busy-{id}`). D2: la fila expandida lee el detalle del ciclo y monta un solo `TicketPrintDialog` (no `WeighbridgeEntryDialogs`, que montaría anulación y corrección sin uso; `truck-busy-{id}`). D4: Báscula sin cambios. D5: salen `printTicket` y `TICKET_SECTIONS`. Specs: caso nuevo en `DepositEntriesStage.spec.ts` y `DepositListExpansion.spec.ts` nuevo; foreign-trade, weighbridge y guardias 246/246; `typecheck` 0; lint 394 errores y 559 avisos, sin cambio. Nota: `.orquestacion/dialogo-tiquete-deposito/fe-1-cierre.md` |
| I | **Cerrada el 2026-12-17** | docs `d44a963` | Compuertas: BE `Wms.Tests` 4111 → 4112, `Wms.IntegrationTests` 1384/1385 (falla la intermitente conocida `ForkliftUseTruckTests.StartForkliftUse_WithoutTruck_Rejected`, por una placa sembrada repetida; ajena a la rama y 5/5 en dos corridas más), build 0 errores y 244 avisos, sin cambios de modelo; FE `yarn test` 2056 → 2059, `typecheck` 0, lint sin cambio, `build` correcto. QA-DT-01 a 05 en PASA a 1440×900 y a 375 px, sin defectos ni commits de código: secciones y recibo llegan al API; la observación de Admin y la de CE salen en el PDF y Báscula las ve; CE 200 y Facturación 403. Datos: sin crear; las cuatro observaciones volvieron a `null`; quedó marcada la primera impresión de QAB505, QAB501 y QAB503. `DEC-125`, `estado.md`, marcas en F03 y F05, informe `informe-qa-dialogo-tiquete-deposito-2026-12-17.md` con 24 evidencias. Observación previa, no defecto: en una entrada anulada el menú ⋮ sale vacío (igual en rc.8). Nota: `.orquestacion/dialogo-tiquete-deposito/i-cierre.md` |
