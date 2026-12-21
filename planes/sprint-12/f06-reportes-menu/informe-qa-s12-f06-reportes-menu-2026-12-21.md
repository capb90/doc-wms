# Informe de la fase I — f06 Reportes, menú y configuración (integración y QA en el navegador)

> **Fecha de corte:** 2026-12-21. **Plan:** `planes/sprint-12/f06-reportes-menu/plan-cerrado-s12-f06-reportes-menu-2026-12-21.md` (fase I). **Decisión:** `DEC-126`.
> **Código probado:** rama `s12/f06-reportes-menu` de los dos repos.
> - BE: `775b77a2` (fase I, corrige un defecto de BE-1), sobre `dbb67e43`.
> - FE: `3744516a` (fase I), sobre `50181e01`.
> - La rama ya contenía `develop` (BE `60c6a367`, FE `ee08d76d`, con f03, f04 y f05): no hubo nada que fusionar.
>
> **Ambiente:** local, según `procesos/verificacion-local.md`. Nunca staging.
> - Base `wmsdb` (Docker, puerto 5433). f06 no lleva migraciones; `has-pending-model-changes` limpio.
> - API en `http://localhost:5281` y frontend `yarn dev` en `http://localhost:3000`, los dos arrancados por esta sesión.
> - Navegador de la app de escritorio a 1440 × 900 y a 375 × 812.
>
> **Usuarios:** los de prueba por rol de `Frontend/wms/README.md`: `admin`, `c_exterior`, `facturacion`, `bodega`, `bascula` y `vigilancia`. Sin contraseñas en este documento.
> **Datos:** inventados. «Cliente QA F06», placas `QAF601` a `QAF606`, planillas `PL-F06-1` y `PL-F06-2`, manifiesto `DIAN-F06-601` (§7).
> **Evidencias:** `planes/sprint-12/f06-reportes-menu/evidencias/` (prefijo `qa12-f06-NNN-`).
> **Estado:** los 19 casos en PASA. **QA del usuario aprobada y fusionada en `develop`** el 2026-12-21 (BE `7330baca`, FE `74f5361a`; §9). Sin etiqueta y sin despliegue.

## 1. Compuertas

| Compuerta | Antes | Después (rama) | Resultado |
| --- | --- | --- | --- |
| `dotnet build Wms.sln` | 0 errores | **0 errores** | Verde |
| `has-pending-model-changes` | limpio (BE-1) | **limpio** | Verde |
| `Wms.Tests`, filtro de BE-1 | 32 / 32 | **32 / 32** | Verde |
| `Wms.IntegrationTests`, filtro de BE-1 | 19 / 19 | **19 / 19** | Verde |
| Vitest, filtro de FE-1 | 29 archivos / 160 | **30 archivos / 165** | Verde |
| `yarn typecheck` | 0 (FE-1) | **0** | Verde |
| `eslint` de lo tocado | 0 (FE-1) | **0** | Verde |
| `yarn build` | código 0 (FE-1) | **código 0** | Verde |

- Las 5 pruebas de más del frontend son las de `test/unit/services`, que se sumó al filtro porque la fase toca ese módulo (D20). No hay pruebas nuevas.
- No salió ninguna prueba intermitente ni ninguno de los fallos conocidos de §0 del plan.
- No se corrió la suite completa: el prompt pide los filtros de las fases. Queda para el cierre del lote (M-221).

## 2. Lo que hizo la fase I

**Conexión (FE `3744516a`).** `useMovementsReportDeposits` llama a `GET /warehouse/movements-report/deposits` (C12-F06-01) por una fuente nueva (`movements-report-deposits.source.ts` y `.http.ts`), validada con `movementsReportDepositsSchema` y sumada a `INTEGRATED_SOURCES`. Su firma no cambia.

**Limpieza de D20 (FE `3744516a`).** Se borraron `useCreateServiceMutation`, `create` de la fuente de servicios y el tipo `ServiceCreate`. También `app/shared/http/pending-integration.ts`, ya sin uso en la app: los dos specs de f05 que lo importaban (`inventory.spec.ts` e `InventoryExportMenu.spec.ts`) simulan ahora el error con `ApiError` y siguen probando lo mismo. En la app no queda nada sin conectar.

**Defecto de BE-1 corregido (BE `775b77a2`).** Los depósitos despachados no salían en el select.
- **Causa:** el endpoint filtraba por `IsActive`, y cerrar un depósito lo desactiva (`WarehouseStorage.Close`). La prueba no lo veía porque sembraba un «Cerrado» activo, estado que la app no produce.
- **Corrección:** solo se excluyen los anulados. La siembra de la prueba pone `IsActive` como el dominio; así, sin la corrección fallan 3 de las 11 pruebas y con ella pasan todas.
- **D12:** dice «activos y no anulados», pero también lista Borrador, Confirmado y Cerrado y busca que se consulten los despachados (RQ-247, AF-287). Se siguió esa intención (`DEC-002`), y el plan quedó enmendado.

## 3. Búsqueda del depósito que llega por `?deposito=`

FE-1 busca el número recibido con la misma consulta de la lista, que trae 20 como máximo. Se comprobó que siempre lo encuentra: los números tienen ancho fijo (`2026BA00063`) y ninguno está contenido en otro. Los 84 depósitos no anulados de `wmsdb` se encontraron por su número, con una sola coincidencia cada uno. No hizo falta cambiar nada.

## 4. QA en el navegador (QA12-F06-001 a 019)

Con el API real, a 1440 px salvo QA12-F06-019.

| Caso | Resultado | Qué se vio | Evidencia |
| --- | --- | --- | --- |
| 001 | **PASA** | Diario de salidas, Exportación, 21/12/2026: la última columna es «Cliente», sin «Destinatario». La fila de 2026EXP00018 dice «Cliente QA F06» | `qa12-f06-001-*` |
| 002 | **PASA** | PDF y Excel del mismo informe: «Cliente» y ningún «Destinatario» | `qa12-f06-002-*` |
| 003 | **PASA** | `admin`: Aduana queda con «Mercancía en abandono» y «Salidas a destino de abandono»; Facturación, con «Cobros por servicio», «Facturación por CPI», «Facturación anual» y «Póliza» al final | `qa12-f06-003-*` |
| 004 | **PASA** | `facturacion`: «Póliza» dentro de Facturación, sin grupo Aduana ni ítem suelto. La página abre con datos | `qa12-f06-004-*` |
| 005 | **PASA** | `c_exterior`: «Póliza» suelta al final de Reportes y fuera de Aduana. La página abre y consulta | `qa12-f06-005-*` |
| 006 | **PASA** | Diario de ingresos, Importación: sin pesos. Subtotal de 2026BA00063, 2 vehículos y 400; total, 10 vehículos y 2.690. Siguen el manifiesto DIAN, el preimpreso y las tres firmas | `qa12-f06-006-010-*` |
| 007 | **PASA** | PDF sin columnas ni totales de peso, con encabezado, pie y firmas | `qa12-f06-007-*` |
| 008 | **PASA** | Excel sin pesos; total 2690, «Total vehículos: 10» y las tres firmas | — (archivo) |
| 009 | **PASA** | La respuesta del API no trae ningún campo de peso | — (API) |
| 010 | **PASA** | `PL-F06-1` y `PL-F06-2`, cada una en la fila de su camión, en pantalla, PDF y Excel | `qa12-f06-006-010-*`, `qa12-f06-007-*` |
| 011 | **PASA** (tras la corrección de §2) | Salen el Borrador («Sin cliente · Borrador»), el Confirmado y el Cerrado. El anulado 2026EXP00019 da «No se encontraron resultados» | `qa12-f06-011-*` |
| 012 | **PASA** | «cliente qa f06», en minúsculas, trae 2026EXP00018 y 2026BA00063 | `qa12-f06-012-*` |
| 013 | **PASA** | Al abrir, 20 depósitos en el mismo orden que la base, del más reciente al más antiguo (84 en total) | `qa12-f06-013-*` |
| 014 | **PASA** | `admin`, `c_exterior`, `facturacion` y `bodega`: 200. `bascula` y `vigilancia`: 403. Sin sesión: 401. Facturación y Bodega eligen y consultan en pantalla | `qa12-f06-014-*` |
| 015 | **PASA** | Los tres enlaces dejan elegido «2026BA00063 · Cliente QA F06» y consultado: la etapa Bodega del depósito en CE, la ficha del QR y la fila abierta de Reportes › Inventario. Con un anulado en `?deposito=` sale solo el número, y consulta | `qa12-f06-015-*` |
| 016 | **PASA** | Elegir no consulta hasta pulsar «Consultar». Las fechas acotan los movimientos al día de Colombia. «Limpiar filtros» vacía todo y deshabilita «Consultar» | `qa12-f06-016-*` |
| 017 | **PASA** | Configuración › Operación › Servicios: sin «Nuevo servicio», solo «Exportar». Cada fila, con ver, editar y desactivar | `qa12-f06-017-*` |
| 018 | **PASA** | Se editó el nombre de `QA_F06`; se desactivó y se volvió a activar `SV749005`. `POST /service` sigue respondiendo 201 por API | `qa12-f06-018-*` |
| 019 | **PASA** | A 375 px la página no se desborda (`scrollWidth` 375) y la lista cabe dentro del campo | `qa12-f06-019-*` |

En `qa12-f06-004-menu-facturacion.jpg` la tabla sale en gris: es la animación de carga, detenida porque el navegador no se estaba pintando. La máscara ya no estaba en la página, y `qa12-f06-003-menu-facturacion-poliza-admin.jpg` muestra la misma pantalla sin ella.

## 5. Lista de revisión de `patrones-de-interfaz.md` §3, con datos reales

| Pantalla | Cumple | Queda como estaba (fuera de alcance) |
| --- | --- | --- |
| Diario de salidas | 3, 6 bis (reporte), 17, 22, 24 | — |
| Menú | 22 | — |
| Diario de ingresos | 3, 6 bis, 12 (subtotal), 17, 22, 24 | 5: la placa, sin `VehiclePlateTag` (§11 del plan) |
| Movimientos por depósito | 10, 15, 16, 17, 18, 22, 23, 24 | 1: la tarjeta de filtros (§2.8 del plan) |
| Servicios | 1, 2, 3, 6, 7, 8, 11, 17, 24 | — |

Los demás puntos no aplican. El resultado es el mismo que dejó FE-1.

## 6. Observaciones (no son defectos de f06)

- **O-1. El Diario de salidas no tiene la opción «Todas» en Modalidad:** abre en Importación, así que una salida de exportación no aparece hasta cambiarla. Ya era así antes de f06.
- **O-2. Bodega llega a Movimientos por depósito solo por los enlaces** (ficha del QR y «Ver todos» de Inventario): su menú no tiene el ítem, aunque el rol sí puede consultarlo. f06 no lo cambia.

## 7. Ambiente y datos que deja la fase

- API y frontend siguen corriendo para la QA del usuario.
- En `wmsdb` quedan:
  - 2026BA00063 (importación, Confirmado; `QAF601` y `QAF602`; 400 sacos de Arroz);
  - 2026EXP00018 (exportación, Cerrado; `QAF603`; despachado en `QAF605` con la salida 2026SM00040 y la guía 2026S00026);
  - 2026BA00064 (Borrador, sin cliente; `QAF604`);
  - 2026EXP00019 (Anulado; `QAF606`);
  - el servicio `QA_F06`, desactivado. Los demás servicios quedaron como estaban.

## 8. QA local del usuario

Con el frontend en `http://localhost:3000` y los usuarios de prueba por rol. Todas las fechas, 21/12/2026.

1. **Movimientos por depósito (011 a 016), como `c_exterior`.** Reportes › Ingresos y salidas › Movimientos por depósito.
   - Abra el campo: los más recientes, con su cliente. Busque «cliente qa f06», elija 2026EXP00018 (ya despachado) y pulse «Consultar».
   - Busque 2026EXP00019 (anulado): no sale. Pruebe «Limpiar filtros».
   - Desde Reportes › Inventario, abra la fila de 2026BA00063 y pulse «Ver todos»: llega con el depósito elegido y consultado.
2. **Diario de ingresos (006 a 010), como `c_exterior`.** Importación. Sin pesos en pantalla, PDF y Excel; 2026BA00063 muestra la planilla de cada camión.
3. **Diario de salidas (001, 002), como `c_exterior`.** Elija **Exportación**. La última columna es «Cliente», también en el PDF y el Excel.
4. **Menú (003 a 005).** Con `admin` y `facturacion`, «Póliza» está en Reportes › Facturación; con `c_exterior`, suelta al final de Reportes.
5. **Servicios (017, 018), como `admin`.** Configuración › Operación › Servicios: no hay «Nuevo servicio»; edite, desactive y active `QA_F06`.
6. **Celular (019).** Movimientos por depósito a 375 px: la lista cabe en el campo y la página no se desplaza a los lados.

## 9. Cierre

QA del usuario aprobada el 2026-12-21 («QA aprobada, fusiona»), sin ajustes.

- **L1:** etiquetado `v1.0.0-rc.10`, sin desplegar. El usuario decidió fusionar sin esperarlo, como con f03, f04 y f05.
- **`develop`:** no traía nada nuevo; la rama ya lo contenía.
- **CHANGELOG `[Unreleased]`:** BE `caf7ee79`, FE `1f910449`.
- **Fusión con `--no-ff` y push:** BE `7330baca`, FE `74f5361a`. El código de `develop` es idéntico al de la rama probada.
- **Comprobado en `develop`:** `dotnet build` 0 errores; `yarn typecheck` 0 errores. No se repitieron las pruebas: el código no cambió desde §1.
- API (5281) y frontend (3000) siguen arriba, ya sobre `develop`.
