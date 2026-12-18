# Plan cerrado — «Tiquete» del depósito con el diálogo de impresión de Báscula

> **Fecha:** 17 de diciembre de 2026.
>
> **Estado:** **Propuesto.** Falta la aprobación del usuario y sus respuestas a P1 y P2 (§7).
>
> **Pedido del usuario (2026-12-17):** «en el detalle de un depósito en las entradas, se permite imprimir el ticket de una entrada pero no deja escoger las opciones como en báscula». La captura muestra el diálogo «Imprimir tiquete · {placa} · {tiquete}» de Báscula: «Qué imprimir» (Entrada, Tara, Repesaje), «Incluir recibo» y «Observación (opcional)».
>
> **Base:** BE `develop` `a77be50b`; FE `develop` `c714347` (`v1.0.0-rc.8`); docs `main` `6bebdf7`.
>
> **Rama:** `ac/dialogo-tiquete-deposito` desde `develop`, en FE (y en BE solo si P2 = B). Pasa a `develop` solo con la QA del usuario; la próxima etiqueta es `v1.0.0-rc.9`.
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
- **D2 — Fila expandida de la tabla de depósitos (P1).**
  - Con P1 = A, su «Tiquete» abre el mismo diálogo.
  - El componente lee el detalle del ciclo al elegir la acción (`fetchWeighbridgeDetail`) y monta un solo `TicketPrintDialog` por fila expandida.
- **D3 — La observación según el rol (P2).**
  - **Con P2 = A:** Admin y Báscula la editan y se guarda al imprimir, como hoy. Para CE se ve de solo lectura, con la ayuda «Sale en el tiquete. La cambia Báscula.», y «Imprimir» no llama al `PATCH`; el tiquete sale con la observación guardada.
  - El diálogo decide con `usePermissions().hasAnyRole([ROLES.Admin, ROLES.Scale])`, la misma regla que la política del API. No recibe una prop nueva.
  - **Con P2 = B:** el API abre el `PATCH` de la observación a Admin, Báscula y CE (BE-1), y el diálogo no cambia.
- **D4 — Báscula no cambia.** El diálogo se ve y funciona igual en el paso Tiquete, el historial, el drawer y `cycles/[id]`. Allí solo entran Admin y Báscula, que siempre editan la observación.
- **D5 — Limpieza.** Si ya nadie usa `useEntryPrints().printTicket` y su `TICKET_SECTIONS` fijo (`deposit.queries.ts:14, 90-91`), se quitan. `printVehicleCard` y la «Tarjeta del vehículo» se quedan como están.
- **D6 — El PDF no cambia.** Las secciones, los pesos y los rótulos siguen `DEC-120`. Imprimir sigue marcando la primera impresión del ciclo, como hoy desde el depósito y desde Báscula.

## 3. Fases

| Fase | Repo | Qué | Criterio de salida |
| --- | --- | --- | --- |
| BE-1 *(solo si P2 = B)* | BE | El `PATCH weighbridge/{id}/ticket-observations` pasa a una política de Admin, Báscula y CE (sin abrir el resto de `WeighbridgeController`). Prueba de la política y de integración: CE guarda (200); Facturación no (403) | `dotnet build` y las pruebas de lo tocado; commit y push |
| FE-1 | FE | D1 a D5. Specs: `DepositEntriesStage.spec.ts` («Tiquete» abre el diálogo con las casillas y no pide el PDF directo); un spec de la fila expandida si P1 = A; `TicketPrintDialog.spec.ts` (con P2 = A: CE ve la observación de solo lectura e imprime sin guardarla; Báscula la guarda como hoy) | `yarn test` de lo tocado, `yarn typecheck` y lint sin errores nuevos; commit y push |
| I | FE, docs | QA-DT-01 a 05 en el navegador; `yarn test` completo, `typecheck`, lint y `build` (y `dotnet test` si hubo BE-1); `DEC-125`; `contexto/estado.md`, este plan y `planes/README.md` | Casos en PASA; cifras antes y después |

## 4. Casos de QA (fase I)

| Caso | Qué se verifica |
| --- | --- |
| QA-DT-01 | Admin, Importaciones › detalle › Entradas › «Tiquete»: el diálogo es igual al de Báscula. Con el repesaje pendiente, «Repesaje» sale deshabilitada. Imprimir solo «Tara» da un PDF con esa sección; con «Incluir recibo», sale el recibo |
| QA-DT-02 | Admin cambia la observación desde el depósito: sale en el PDF y Báscula la ve en su diálogo |
| QA-DT-03 | Usuario de CE desde el detalle. Con P2 = A: la observación es de solo lectura y el tiquete sale sin error. Con P2 = B: la edita y queda guardada |
| QA-DT-04 | Fila expandida de la tabla (si P1 = A): el mismo diálogo en Importación, Exportación e Inspección |
| QA-DT-05 | Báscula: el diálogo sigue igual en el historial y en el paso Tiquete. Una entrada anulada o sin ciclo no ofrece «Tiquete» |

## 5. Riesgos

- **403 de CE al guardar la observación:** lo cubre D3, con cualquiera de las dos respuestas a P2.
- **Recarga tras imprimir:** `WeighbridgeEntryDialogs` emite `changed` y la etapa invalida `['foreign-trade']` y Báscula (`refreshAfterCorrection`). Es una recarga de más, sin efecto visible; se acepta para no tocar el componente compartido.
- **Un clic extra:** quien imprimía con un clic ahora pasa por el diálogo. Es lo que pide el usuario y es igual que en Báscula.

## 6. Fuera de alcance

- El contenido del PDF del tiquete (`DEC-120`) y la tarjeta del vehículo.
- Quién puede abrir el detalle del depósito y las demás acciones de Báscula en la etapa («Repesar», «Anular pesaje»).
- La página «Tickets de ingreso» de CE.

## 7. Preguntas para el usuario

- **P1 — La fila expandida de la tabla de depósitos** («Pesajes y desglose de mercancía»), que también imprime el tiquete con secciones fijas:
  - **A (recomendada):** usa el mismo diálogo, para que el tiquete se imprima igual en todos lados.
  - **B:** se queda como está; solo cambia el detalle del depósito.
- **P2 — La observación cuando imprime CE:**
  - **A (recomendada):** CE la ve sin poder cambiarla y el tiquete sale con la guardada; Admin y Báscula la editan como hoy. Solo frontend, sin abrir permisos.
  - **B:** CE también la edita y queda guardada para Báscula. Cambia un permiso del API (fase BE-1).

## 8. Mensajes de commit sugeridos

- BE-1 (si P2 = B): `feat(bascula): CE puede guardar la observación del tiquete (BE-1, diálogo del tiquete en el depósito)`
- FE-1: `feat(ce): «Tiquete» del depósito abre el diálogo de impresión de Báscula (FE-1, diálogo del tiquete en el depósito)`
- I: `docs(dialogo-tiquete-deposito): QA del diálogo del tiquete en el depósito y DEC-125`

## 9. Registro de ejecución

| Fase | Estado | Commit | Notas |
| --- | --- | --- | --- |
| BE-1 | Pendiente (solo si P2 = B) | — | — |
| FE-1 | Pendiente | — | — |
| I | Pendiente | — | — |
