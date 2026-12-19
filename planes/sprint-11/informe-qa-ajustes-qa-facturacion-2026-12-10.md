# Informe de la fase I — Ajustes de la QA de Facturación (compuertas, QA en el navegador y documentos)

> **Fecha de corte:** 2026-12-10. **Plan:** `planes/sprint-11/plan-cerrado-ajustes-qa-facturacion-2026-12-10.md` (fase I). **Decisión:** `DEC-110`.
> **Código probado:** rama `ac/ajustes-demo-facturacion`, publicada en los dos repos. BE `c983427f` (la fase I agrega `c983427f` sobre `4a1608a4`); FE `7ec12a5` (la fase I agrega `2151570` y `7ec12a5` sobre `029498a`). Referencia «antes»: la fase I anterior (`informe-qa-ajustes-demo-facturacion-2026-12-10.md`), sobre BE `a58ddc14` y FE `89d011e`.
> **Ambiente:** local, base `wmsdb` (Docker, puerto 5433), API en `http://localhost:5281` (sirve `c983427f` desde la corrección de `DEF-F11-038`), frontend en `http://localhost:3000` (dev server). Navegador a 1440 × 900.
> **Usuarios:** los de prueba por rol de `Frontend/wms/README.md` (`facturacion` para QA-AQ-01 a 11 y `admin` para QA-AQ-12 a 15). Sin contraseñas en este documento.
> **Datos:** preparados solo con la app o con la API; ningún SQL a mano.
> **Evidencias:** `planes/sprint-11/evidencias-ajustes-qa-facturacion/`.
> **Sin fusionar en `develop` ni desplegar:** esperan la aprobación del usuario (§6).

## 1. Compuertas (suite completa, `procesos/flujo-de-trabajo-agentes.md` §5)

| Compuerta | Antes (fase I anterior) | Después (rama) | Resultado |
| --- | --- | --- | --- |
| `dotnet build Wms.sln` | 0 errores | 0 errores (237 avisos en un build completo, no incremental) | Verde |
| `dotnet test Wms.Tests` | 3843 | **3847** | Verde |
| `dotnet test Wms.IntegrationTests` (Docker) | 1279 | **1281** de 1281 (8 min 9 s) | Verde |
| `dotnet ef migrations has-pending-model-changes` | Limpio | «No changes have been made to the model since the last migration.» | Limpio |
| `yarn test` | 1696 | **1704** en 256 archivos | Verde |
| `yarn typecheck` | 0 | **0** `error TS` | Verde |
| `yarn lint` (repo, sin `.claude/worktrees/`) | 44 errores, 144 avisos | **44 errores, 144 avisos**; los archivos tocados en la fase I, limpios | Sin cambio |
| `yarn build` | Exit 0 | **Exit 0** | Verde |

- Las compuertas del BE se corrieron sobre el commit final `c983427f`. `yarn test` se corrió sobre el final `7ec12a5`; `typecheck` y `build`, sobre `2151570`. `7ec12a5` solo agrega specs, que `typecheck` y `build` no recorren.
- **Prueba intermitente.** En la primera corrida sobre `4a1608a4`, `DraftCorrectionRecalculationTests.NeverConfirmedDraft_CorrectedCargoValue_HasNoBilling` falló una vez (1279 de 1280). Sola pasó 9 de 9, y en la corrida final pasó. Es de Comercio Exterior y no la toca esta rama.
- **`yarn lint` del repo entero** sale con código 1 por los 395 errores de `.claude/worktrees/` (copias de otras sesiones). La cifra comparable excluye esa carpeta: `yarn eslint . --ignore-pattern '.claude/**'`.
- **Compuerta de tipos (`DEC-096`).** `yarn vue-tsc --noEmit --listFilesOnly` desde la raíz lista **0 archivos**: el `tsconfig.json` raíz tiene `"files": []` y solo referencias, así que `vue-tsc --noEmit` no comprueba nada. La compuerta es `yarn typecheck` (`nuxi typecheck`, que corre `vue-tsc -b --noEmit`). Ningún documento vigente nombra otra cosa: `DEC-096`, `procesos/flujo-de-trabajo-agentes.md` §5 y el `AGENTS.md` del frontend ya dicen `yarn typecheck`.

## 2. QA en el navegador (QA-AQ-01 a 15)

| Caso | Resultado | Qué se vio | Evidencia |
| --- | --- | --- | --- |
| QA-AQ-01 | **PASA** | La unida `QA-ADF-02` (montacargas, guía y almacenamiento) sale solo en «Consolidadas» de Facturas, con contador 1; Almacenamiento no la muestra. Por API, las pestañas de servicio no la traen | `qa-aq-01-*` |
| QA-AQ-02 | **PASA** | El grupo mixto `QA-AQ-09` sale una vez en Archivadas › Consolidadas con el total del grupo ($ 50.000). El grupo de un solo servicio `QA-AQ-02` (`2026T00019` y `2026T00020`) sigue en Archivadas › Báscula. Aquí salió `DEF-F11-038`, ya corregido | `def-f11-038-*` |
| QA-AQ-03 | **PASA** | Pagos › Consolidadas lista los pagos de `QA-ADF-03` y `QA-ADF-06`; por API no salen en Báscula ni en Guía | `qa-aq-03-*` |
| QA-AQ-04 | **PASA** | Popover con Motivo «Pagada sin N.º SIIGO» y «Facturar a» «Consumidor», aplicado: 2 chips, «Filtros 2», «Mostrando 9 de 9». Al quitar un chip queda 1 y 12 de 12. «Cancelar» después de escribir en Cliente no cambia nada. «Limpiar filtros» vuelve a 14 de 14 | `qa-aq-04-*` |
| QA-AQ-05 | **PASA** | Búsqueda y «Filtros» en una fila; «Orden: Más días» con su menú (Más días, Mayor pendiente, Más recientes) en la cabecera; «Facturar en grupo» y «Exportar» en la fila de pestañas; Almacenamiento sin «Facturar en grupo»; «Mostrando n de N» al pie | `qa-aq-05-*` |
| QA-AQ-06 | **PASA** | «Facturar» de la báscula a crédito `2026T00035` uniendo la guía `2026S00013`, a dos columnas. Lateral: subtotal $ 50.000, IVA $ 4.750, total $ 54.750, retenciones −$ 2.445,5 (Retefuente 2,5 %, ReteICA 0,966 % y ReteIVA 15 %), saldo $ 52.304,5. Emitida como `QA-AQ-06`: sale en Consolidadas y vence el 09/01/2027 | `qa-aq-06-*` |
| QA-AQ-07 | **PASA** | Con valor: el período 24/12–07/01 de `2026BA00001` (cerrado por API con `POST billing/storage-periods/close`), $ 59.500, solo «Destinatario» y N.º SIIGO obligatorio. En $ 0: `2026INSP00001`, con el aviso dentro de «Líneas» y el N.º SIIGO deshabilitado («No aplica»). Ninguna se emitió | `qa-aq-07-*` |
| QA-AQ-08 | **PASA** | Contado pagado `2026T00021`: líneas de solo lectura con «Factura de contado ya pagada: los valores no se modifican.». No se emitió | `qa-aq-08-*` |
| QA-AQ-09 | **PASA** | Tres partes y pie fijo. La casilla del encabezado marca los 18 ($ 549.250) y desmarca. Al reabrir vuelven marcados los 12 del destinatario (`DEF-F11-037`, corregido aquí). Grupo mixto facturado como `QA-AQ-09` | `qa-aq-09-*`, `def-f11-037-*` |
| QA-AQ-10 | **PASA** | La consolidada `QA-ADF-02` trae tres tarjetas cerradas que se abren; la de un solo servicio `QA-ADF-05` trae una abierta. «Pagos» va a todo el ancho y la franja «Retenciones» lleva «Cliente del depósito» | `qa-aq-10-*` |
| QA-AQ-11 | **PASA** | Facturas no ofrece «Vista con panel»; `/billing/invoices/panel` responde «Página no encontrada» | `qa-aq-11-*` |
| QA-AQ-12 | **PASA** | Ver el detalle debajo | `qa-aq-12-*` |
| QA-AQ-13 | **PASA** | Los pasos van debajo del título en «Agregar cliente», «Aplicar tarifa a varios» y «Reajuste anual». Con «Nuevo tercero» abierto sobre «Agregar cliente», Escape cierra solo el de arriba | `qa-aq-13-*` |
| QA-AQ-14 | **PASA** | En los dos diálogos, la casilla del encabezado marca los 17 clientes locales (2 páginas; «Desmarcar los 17 clientes») y los desmarca. Con el filtro «QA Modelos» marca solo los 5 («Desmarcar los 5 clientes del filtro»). No queda «Marcar todos». El tope de 200 lo cubren dos specs (FE `7ec12a5`): con 201 sale «Máximo 200 clientes por vez.» y el envío queda deshabilitado | `qa-aq-14-*` |
| QA-AQ-15 | **PASA** | Ver el detalle debajo | `qa-aq-15-*` |

**QA-AQ-12 en detalle** (como `admin`, en «Clientes y acuerdos»):
1. **Sin conversión.** La barra trae «Agregar cliente», «Reajuste anual», «Aplicar tarifa a varios», «Guía de fórmulas», «Importar plantilla», «Descargar plantilla» y «Exportar». No hay botón de conversión.
2. **«Ciclo y pago» y el drawer.** A «Cliente Cobro Ejemplo» se le puso de general «Cliente Bodega Ejemplo». El drawer lo muestra con su NIT.
3. **La excepción conserva el general.** Se editó y guardó la excepción de «Importadora Ejemplo 1» sin cambios. El general siguió en «Cliente Bodega Ejemplo».
4. **La lista.** La columna «Facturar a» muestra el general. El filtro «Bodega» trae los 2 clientes que facturan a él. La exportación (leída del archivo en la página) trae la columna «Facturar a» con «Cliente Bodega Ejemplo» para los dos.
5. **La plantilla y su importación.**
   - La plantilla vacía de la barra trae «NIT del Facturar a» (`billToNit`) en la hoja «Clientes».
   - La del drawer del cliente trae `830000002 · 14 · 30 · 830000003`.
   - Se quitó el general en la app y se importó esa plantilla. La vista previa marcó «Facturar a general» y la importación aplicó «Clientes (1)». La lista volvió a mostrar «Cliente Bodega Ejemplo».
6. **Alta completa con general.** «Agregar cliente», con «+» de tercero en el paso 1:
   - En el paso 2 se eligió el general «Cliente Bodega Ejemplo».
   - El paso 3 muestra el texto «Sin «Facturar a», la factura va al general o, si no hay, al cliente.». Una fila nueva de importador muestra «El general: Cliente Bodega Ejemplo».
   - Se creó sin importadores. La lista muestra el general.
7. **A quién va la factura de almacenamiento.**
   - **La excepción, verificada con datos:** `2026BA00001`, cuyo importador tiene excepción, va a «Importadora Ejemplo 1».
   - **El general y el cliente se ven en Pendientes, pero solo en borradores nuevos.** El destinatario se fija al crear el borrador. Los dos borradores de `wmsdb` ya existían, así que no cambian: `2026INSP00001` siguió en «Cliente Cobro Ejemplo».
   - Un depósito nuevo pedía una operación de entrada completa. El orden excepción → general → cliente lo cubren `BillToResolver` y `BillToInvoiceTests`, en verde en la corrida final.
8. **Datos devueltos.** Al terminar, el general de «Cliente Cobro Ejemplo» volvió a «El mismo cliente», como estaba.

**QA-AQ-15 en detalle:**
- **Los tres modales.** «Agregar tarifa» del cliente, «Agregar tarifa base» (Almacenamiento) y «Aplicar tarifa a varios» traen el recuadro «Modelo de tarifa · Opcional» al final de «Cómo se cobra», apagado. Encendido, cambia de fondo y pide «Nombre del modelo».
- **El nombre propuesto.** Se calcula al encender el interruptor: después de elegir «Fijo $ 41.000» propone «$ 41.000». Encendido antes de elegir la fórmula, el campo queda vacío, como en `develop`.
- **Nombre repetido.** Con «Tarifa Sonia», guardar lleva al campo con «Ya existe un modelo con el nombre «Tarifa Sonia».».
- **Guardar como modelo.** Con «QA-AQ-15 fijo 41.000», «Tarifa agregada. Modelo «QA-AQ-15 fijo 41.000» guardado.». La tarifa del cliente muestra «Modelo: QA-AQ-15 fijo 41.000».
- **Sin guardar** en la tarifa base ni en «Aplicar tarifa a varios»: no se tocaron precios base ni tarifas de otros clientes.

### Observaciones (no son defectos)

- **Dinero con un decimal.** Se ve «$ 52.304,5». Es la regla previa de `format.ts` para COP (de 0 a 2 decimales); la rama no la cambia.
- **Pagos › Consolidadas.** Las filas de los miembros del grupo `QA-ADF-06` no llevan el ícono «Varios servicios», porque cada miembro es de un solo servicio. Solo `QA-ADF-03` lo lleva.
- **Pie de «Reajuste anual».** El pie («n clientes marcados», «Cancelar», «Continuar») va dentro del contenido, que hace scroll. A 1440 × 900, en el paso 1, queda 12 px por debajo del borde y se alcanza con la rueda. El plan no le pide pie fijo (solo a «Facturar en grupo», D9).
- **Importar la plantilla de un cliente crea un modelo.** La tarifa propia sin modelo de «Cliente Cobro Ejemplo» se exporta como una fila de «Modelos». Al reimportarla, la vista previa la marca «Nuevo modelo» y crea «$ 50.000 fijo + papelería». La vista previa lo avisa y no hay duplicado.
- **Alta rápida con un NIT existente.** En «Nuevo tercero» se escribió el NIT 900771013, que ya era de «Importador QA ADF Drawer». La app reusó ese tercero, le sumó el rol Cliente y creó su configuración con ese nombre, que es el comportamiento de `DEC-097`.

### Datos que dejó la QA en `wmsdb`

- **Facturas** `QA-AQ-06` (crédito, consolidada), `QA-AQ-09` (grupo mixto de contado) y `QA-AQ-02` (grupo de báscula).
- **Almacenamiento.** El período 24/12–07/01 de `2026BA00001`, cerrado por API, dejó un borrador de $ 59.500.
- **Clientes y tarifas.**
  - «Importador QA ADF Drawer» quedó como cliente, con «Cliente Bodega Ejemplo» de general y la tarifa «QA-AQ-15 fijo 41.000».
  - Quedan los modelos «QA-AQ-15 fijo 41.000» y «$ 50.000 fijo + papelería».

## 3. Defectos

| ID | Severidad | Qué pasaba | Corrección | Estado |
| --- | --- | --- | --- | --- |
| [`DEF-F11-037`](../../qa/resultados/defectos/DEF-F11-037.md) | MINOR | «Facturar en grupo» abierto por segunda vez en la misma visita salía con «0 cobros marcados»: el `watch(visible)` vaciaba la selección y la clave de preselección no cambiaba | FE `2151570`: al abrir, `selectedIds = preselectedGroupIds(rows, target)`; spec nueva en `invoice-group.spec.ts` que falla sin la corrección | Verificado (QA-AQ-09) |
| [`DEF-F11-038`](../../qa/resultados/defectos/DEF-F11-038.md) | MINOR | El cobro de contado de báscula de un depósito guarda el tiquete en la entrada, no en el ciclo. «Consolidadas» solo miraba el ciclo, y el grupo `QA-AQ-09` salía sin «Tiquete …» y no se encontraba por él | BE `c983427f`: `InvoiceReferences` y la búsqueda de `GetConsolidatedInvoicesQuery` toman primero el tiquete de la entrada, la misma regla de la pestaña Báscula; prueba de integración nueva que falla sin la corrección | Verificado (QA-AQ-02) |

## 4. Documentos

- **`contexto/decisiones.md`.** Nueva `DEC-110`. Las viñetas de `DEC-109` que cambian quedan marcadas «enmendado por `DEC-110`».
- **`contexto/patrones-de-interfaz.md`, PI-32:**
  - los pasos van debajo del título, en `headerBottom`;
  - Pendientes usa la barra con popover y chips (`AppFilterPopover`);
  - los modales llevan lateral o pie fijo (`footer: false`).
- **`contexto/estado.md`.** El hito del 2026-12-10. El pendiente 16 ya no lleva la conversión de los generales.
- **`planes/README.md` y el plan.** Fase I cerrada, salvo la fusión (§5 y §10 del plan).
- **`procesos/despliegue-staging.md` §3.** El próximo despliegue ya no corre la conversión.
- **`manuales/nota-operarios-fase-2-2026-12-09.md` y `planes/sprints-anteriores/migracion-staging/resultados/guia-pruebas-operarios.md`.** Vuelve el «Facturar a» general y las facturas de varios servicios salen en «Consolidadas».
- **`qa/resultados/defectos/`.** Fichas `DEF-F11-037` y `DEF-F11-038` y sus filas en `INDICE.md`.

## 5. Desvíos

1. **QA-AQ-12, a quién va la factura.** El general y el cliente no se verificaron con un depósito nuevo, porque el destinatario se fija al crear el borrador; lo cubren `BillToInvoiceTests`. La excepción sí se verificó con datos (§2).
2. **QA-AQ-14, el tope de 200.** Sale de dos specs (FE `7ec12a5`), sin sembrar 200 clientes, como pedía la tarea.
3. **Dos correcciones de código en la fase I** (`DEF-F11-037` y `DEF-F11-038`), con su prueba y sin cambio de contrato.
4. **Documentos fuera de la lista de la tarea.** El runbook de despliegue, la nota a los operarios y la guía de pruebas decían que no había general o mandaban correr la conversión, que ya no existe. Se corrigieron para no dejar instrucciones falsas.

## 6. Fusión propuesta (no ejecutada)

La fusión espera la aprobación del usuario. Desde cada repo, en `Backend/wms-api` y en `Frontend/wms`:

```bash
git checkout develop && git pull --ff-only origin develop && git merge --no-ff ac/ajustes-demo-facturacion -m "Fusiona ac/ajustes-demo-facturacion: ajustes de la demo a Facturación y de su QA (DEC-109, DEC-110)" && git push origin develop
```

Después, el próximo despliegue a staging, también con la aprobación del usuario:
- la migración `FlexibleGroupsAndExitBlock`;
- la etiqueta `v1.0.0-rc.1` en los dos repos;
- la revisión de los 103 plazos en 0 (D34).

Ya no lleva la conversión de los generales.

## 7. Pendientes

- La QA del usuario en local. El API (5281, `c983427f`) y el frontend (3000) quedan corriendo.
- La fusión en `develop` y el despliegue, con su aprobación.
