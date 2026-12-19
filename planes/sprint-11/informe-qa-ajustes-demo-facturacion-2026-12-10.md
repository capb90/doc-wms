# Informe de la fase I — Ajustes de la demo a Facturación (compuertas, QA en el navegador y documentos)

> **Fecha de corte:** 2026-12-10. **Plan:** `planes/sprint-11/plan-cerrado-ajustes-demo-facturacion-2026-12-10.md` (fase I). **Decisión:** `DEC-109`.
> **Código probado:** rama `ac/ajustes-demo-facturacion`, publicada en los dos repos: BE `a58ddc14` (sin cambios en la fase I); FE `89d011e` (la fase I agrega `36de02e` y `89d011e`). Referencia «antes»: `develop` BE `f1b9f98e`, FE `2c007c1`.
> **Ambiente:** local, base `wmsdb` (Docker, puerto 5433), API en `http://localhost:5281`, frontend en `http://localhost:3000` (dev server y, para QA-ADF-17, el build con las variables de versión). Navegador a 1440 × 900.
> **Usuarios:** los de prueba por rol de `Frontend/wms/README.md` (`admin`, `facturacion`, `bodega`, `c_exterior`). Sin contraseñas en este documento.
> **Evidencias:** `planes/sprint-11/evidencias-ajustes-demo-facturacion/`.
> **Sin fusionar en `develop` ni desplegar:** esperan la aprobación del usuario.

## 1. Compuertas (suite completa, `procesos/flujo-de-trabajo-agentes.md` §5)

| Compuerta | Antes (`develop`) | Después (rama) | Resultado |
| --- | --- | --- | --- |
| `dotnet build Wms.sln` | — | 0 errores, 62 avisos | Verde |
| `dotnet test Wms.Tests` | 3786 | **3843** | Verde |
| `dotnet test Wms.IntegrationTests` (Docker) | 1252 | **1279** (7 min 58 s) | Verde |
| `dotnet ef migrations has-pending-model-changes` | — | «No changes have been made to the model since the last migration.» | Limpio |
| `yarn test` | 1617 | **1696** en 256 archivos, sin errores no manejados | Verde |
| `yarn typecheck` | 0 | **0** `error TS` | Verde |
| `yarn lint` (repo, sin `.claude/worktrees/`) | 52 errores, 148 avisos | **44 errores, 144 avisos**; ninguno en archivos nuevos | Baja |
| `yarn build` | — | Exit 0, con `NUXT_PUBLIC_APP_VERSION`, `NUXT_PUBLIC_BUILD_SHA` y `NUXT_PUBLIC_BUILD_DATE` | Verde |

Las compuertas del FE se corrieron de nuevo sobre el commit final `89d011e`; las del BE, sobre `a58ddc14`, que no cambió.

**Correcciones de la fase I en las compuertas** (FE `36de02e`):
- Los dos errores intermitentes de `Frontend/wms/app/composables/useWmsToast.ts:22`: el temporizador de la barra del aviso tocaba `document` después de que el entorno de pruebas lo retiraba. Ahora sale si no hay `document`; prueba nueva `test/unit/shared/wms-toast-progress.spec.ts`.
- Dos specs que seguían enviando la preferencia y el «Facturar a» general (`test/unit/rates/customer-agreement-source.spec.ts`, `test/components/rates/BulkTariffDialog.spec.ts`).

## 2. QA en el navegador (QA-ADF-01 a 18)

| Caso | Resultado | Qué se vio | Evidencia |
| --- | --- | --- | --- |
| QA-ADF-01 | **PASA** | Tarifa de almacenamiento con papelería para el cliente de prueba (`ALMACENAMIENTO`, importación). El depósito `2026BA00001`, confirmado, abre su primer período (24/11–08/12) con Almacenamiento $ 50.000 y Papelería $ 12.000; al cerrar el período, la renovación (09/12–23/12) trae solo los $ 50.000. `wmsdb` no tiene depósitos migrados: lo cubren las pruebas de `StoragePaperworkRule` | Por API y SQL de solo lectura |
| QA-ADF-02 | **PASA** | «Facturar» del período de `2026BA00001` con la guía `2026S00006` y un montacargas a crédito del mismo cliente: factura `QA-ADF-02`, 4 líneas, subtotal $ 167.000, IVA $ 26.980, total $ 193.980, retenciones $ 9.835,22 sobre el total, vence el 09/01/2027. Las unidas salen de Pendientes y los contadores bajan; en Facturas es una fila en Almacenamiento, Guía y Montacargas | `qa-adf-02-*` |
| QA-ADF-03 | **PASA** | Báscula a crédito `2026T00033` con la guía `2026S00005`: factura `QA-ADF-03` con 2 líneas, $ 54.750, vence el 09/01/2027; pago completo por transferencia desde Facturas: Pagada, saldo 0 | `qa-adf-03-*` |
| QA-ADF-04 | **PASA** | Períodos de `2026BA00001` y `2026EXP00001` del mismo cliente con «Seleccionar todos»: factura `QA-ADF-04` con los dos ($ 59.500) | `qa-adf-04-*` |
| QA-ADF-05 | **PASA** | Guía a crédito `2026S00012` sola: vienen cargadas Retefuente 2,5 %, ReteICA 0,966 % y ReteIVA 15 %; quitada ReteICA, el saldo cuadra (retenciones $ 625) | `qa-adf-05-*` |
| QA-ADF-06 | **PASA** | «Facturar en grupo» con 6 cobros de contado pagados (básculas y guías del 24/11, 25/11 y 27/11), $ 153.000; el filtro por día deja 4. Una fila en Archivadas y el renglón «Varios · 6 cobros» en el anual, con la fecha del más antiguo | `qa-adf-06-*` |
| QA-ADF-07 | **PASA** (dato preparado por SQL) | Un cobro de contado en Pago parcial no sale en «Facturar en grupo». No hay flujo del API que deje un contado en Pago parcial (la prueba de integración también lo prepara a mano), así que el cobro `2026T00034` se pasó a Pago parcial por SQL en la base local | `qa-adf-07-*` |
| QA-ADF-08 | **PASA** | Límite de crédito de $ 10.000: confirmar la salida `2026SM00020` da 400 «… tiene la salida bloqueada: su saldo por cobrar ($ 269.862) supera su límite de crédito ($ 10.000).»; los cobros de báscula de contado y a crédito del cliente pasan; aviso en «Nueva salida» y alerta roja en el depósito para CE | `qa-adf-08-*` |
| QA-ADF-09 | **PASA** (vencimiento preparado por SQL) | Sin límite y con la factura `QA-ADF-09` vencida el 31/10/2026 (fecha de vencimiento cambiada por SQL, porque «Facturar» no admite fechas anteriores al período): `validate-client` da `Blocked` con «… tiene facturas vencidas hace más de 30 días (la más antigua, N.º QA-ADF-09, venció el 31/10/2026).». Con `EXIT_BLOCK_OVERDUE_DAYS` en 60 (Configuración › Parámetros) pasa a `OverdueWarning`, sin bloqueo; se devolvió a 30 y la factura se pagó para no dejar al cliente bloqueado | `qa-adf-09-parametro-60.jpg` |
| QA-ADF-10 | **PASA** | «Agregar cliente» en tres pasos, con alta rápida de un exportador, su «Facturar a» y una retención; y otro con «Omitir y crear». Aquí salió `DEF-F11-036` | `qa-adf-10-*` |
| QA-ADF-11 | **PASA** | Drawer: importadores en tabla editable, alta rápida, cambiar el «Facturar a» y quitar con confirmación | `qa-adf-11-*` |
| QA-ADF-12 | **PASA** | Ni «Facturar a (general)» ni «Preferencia» en la lista, el alta, «Ciclo y pago» ni el drawer. Conversión en local: vista previa con 2 clientes (1 excepción nueva, 1 importador que ya la tenía), aplicar con confirmación: «Se convirtieron 2 clientes. 1 excepción creada.»; la segunda vez, «No hay «Facturar a» generales por convertir». El período nuevo de `2026BA00001` sale a «Facturar a» del importador. Con el usuario `facturacion`, la conversión responde 403 y el botón solo se pinta para Admin | `qa-adf-12-*` |
| QA-ADF-13 | **PASA** | «Reajuste anual» a tres clientes elegidos por modelo de tarifa; vista previa editable; 5 tarifas programadas | `qa-adf-13-*` |
| QA-ADF-14 | **PASA** | «Agregar tarifa»: «+» del tipo de mercancía (lo deja elegido) y el bloque «Modelo de tarifa» con el interruptor y el nombre en una fila | `qa-adf-14-*` |
| QA-ADF-15 | **PASA** (por API, con los usuarios del rol) | Con `bodega`: embalaje (`POST administration/packaging-types`), ubicación (`POST warehouse/locations`) y producto (`POST weighbridge/products`, que antes era solo de Báscula) creados; con `c_exterior`, el importador y la agencia emisora (`POST stakeholder/quick`). Vigilancia recibe 403 al crear productos. Los «+» de cada pantalla los cubren `quick-create-d28.spec.ts` (Bodega y CE) y `PackagingQuickDialog.spec.ts`; el navegador no pudo entrar con otro rol sin escribir su contraseña | Respuestas del API en este informe |
| QA-ADF-16 | **PASA** | Pasos en el encabezado de «Agregar cliente», «Aplicar tarifa a varios» y «Reajuste anual», con ancho fijo; también en móvil | `qa-adf-16-*` |
| QA-ADF-17 | **PASA** | Build local con las tres variables servido en el 3000: el pie dice «v1.0.0-rc.1» y el tooltip «Aplicación v1.0.0-rc.1 · commit 89d011e · 10/12/2026 14:39 / API v1.0.0-rc.1 · commit a58ddc14…». `GET /api/v1/version` responde 200 sin sesión. El API local se corre con `dotnet run`, sin `/p:BuildDate`, así que su fecha sale vacía, como se espera | `qa-adf-17-pie-version-tooltip.jpg` |
| QA-ADF-18 | **PASA** | Con la factura unida `QA-ADF-02` ($ 193.980): Cobros por servicio cuenta $ 25.000 en Guía de salida y $ 95.200 en Montacargas; Facturación por depósito de `2026BA00001` cuenta $ 73.780 (almacenamiento y papelería con IVA), no el total. El reporte por servicio no admite Almacenamiento, que va en Facturación por depósito | `qa-adf-18-facturacion-por-deposito.jpg` |

**Puntos «Para la QA» de las notas de cierre de las fases:** se recorrieron con los casos de arriba (unir y refacturar, retenciones a crédito, grupo mixto, bloqueo con su motivo, alta atómica y 409 del alta, conversión, reajuste a varios, altas rápidas y versión). Sin hallazgos aparte de `DEF-F11-036`.

### Observaciones (no son defectos)

- **Salida confirmada sin querer:** al preparar QA-ADF-09, después de quitar el límite, se confirmó por API la salida `2026SM00020` (depósito `2026EXP00001`), que dejó una guía a crédito en borrador. Es un dato de prueba local y confirma que, sin límite ni vencidas, la salida pasa.
- **Contado con pago menor:** en un cobro de contado, `process-payment` con un monto menor fija el total al monto recibido. Es el comportamiento de antes; por eso QA-ADF-07 preparó el Pago parcial por SQL.
- **Service worker viejo en `localhost:3000`:** servía un build anterior en caché; se desregistró. Es del entorno local, no del código.
- **API caído:** con el API detenido, la aplicación muestra el aviso de conexión de siempre («Sin conexión con el servidor. Reintentando…»); el pie no muestra errores propios.
- **Tooltips superpuestos** en la tabla de Clientes y acuerdos al pasar rápido por las acciones de la fila (cosmético).

## 3. Defectos

| Ficha | Severidad | Estado | Qué | Corrección |
| --- | --- | --- | --- | --- |
| [`DEF-F11-036`](../../qa/resultados/defectos/DEF-F11-036.md) | MINOR | Verificado | Con un modal abierto sobre otro (alta rápida dentro de «Agregar cliente» o del tipo de mercancía), Escape cerraba los dos y se perdía lo escrito | FE `89d011e`: una pila de modales con un único oyente de Escape cierra solo el de arriba (`dialog-escape-stack.ts`, `AppCrudDialog.vue`, 2 pruebas nuevas); verificado en el navegador |

## 4. Nota para Facturación (D34)

En staging hay **103 clientes activos con «Plazo de pago (días)» en 0**, de 1.149 configuraciones de facturación activas (conteo de solo lectura del 2026-12-10, un `SELECT` por SSH según `procesos/despliegue-staging.md`). Con plazo 0, sus facturas a crédito vencen el mismo día en que se facturan, y desde `DEC-109` una factura vencida hace más de 30 días frena las salidas del cliente. Conviene que Facturación revise el plazo de cada uno antes del próximo despliegue o justo después; la pregunta va como FAC-16 en `planes/sprints-anteriores/migracion-staging/resultados/preguntas-operarios-fase-2-2026-12-09.md`.

## 5. Conversión de D23

- **Local (`wmsdb`):** hecha en QA-ADF-12 (2 clientes, 1 excepción nueva).
- **Staging:** con el próximo despliegue y la aprobación del usuario (`procesos/despliegue-staging.md` §3, paso 4).

## 6. Pendientes

- Fusionar `ac/ajustes-demo-facturacion` en `develop` en los dos repos, con la aprobación del usuario.
- El próximo despliegue a staging: migración `FlexibleGroupsAndExitBlock`, etiqueta `v1.0.0-rc.1` en los dos repos, conversión de D23 y la revisión de los 103 plazos en 0 (D34).
- La QA del usuario en local.
