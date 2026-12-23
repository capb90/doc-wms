# Plan cerrado — Ajuste de f10: lista de expedientes por período en Auditoría (sprint 12)

> **Fecha:** 2026-12-22
> **Estado:** Aprobado por el usuario el 2026-12-22 («Sí, los cuatro»: P1 = A). Ejecutado ese día; unido a `s12/f10-auditoria-indicadores` ese mismo día (BE `17e4a7db`, FE `23a8f1ac`). QA del usuario aprobada y f10 fusionada en `develop` el 2026-12-22 (BE `9279e953`, FE `7e8cf80b`).
> **Origen:** QA del usuario sobre f10, textual: «Al ingresar lo primero que veo es la tabla vacia, y para hacer una busqueda debo saber el numero completo del deposito. propongo que se liste los depositos por día, semana, mes, al menos del ultimo mes para facilitar la busqueda.»
> **Base:** rama `s12/f10-auditoria-indicadores`, backend `190293bb`, frontend `afcf3de2`.
> **Rama:** `s12/f10-listado-auditoria`, en los dos repos. La une a la de f10 la sesión que lanzó este ajuste.
> **Migraciones:** ninguna (D11).
> **Plan de f10:** `plan-cerrado-s12-f10-auditoria-indicadores-2026-12-22.md`. Sus decisiones se citan como «f10 Dn».
> **Rutas:** `B/` = `Backend/wms-api/`, `F/` = `Frontend/wms/app/`, `FT/` = `Frontend/wms/test/`.

## 1. Hoy

- Sin expediente elegido, `F/pages/auditor/audit.vue` muestra el bloque `audit-empty`: un icono y cuatro pistas de búsqueda.
- `GET auditor/dossiers` (C12-F10-01) ya encuentra por una parte del número, desde dos caracteres. La pantalla no lo dice: el campo solo pone «Número del depósito».
- Datos de la QA (`wmsdb_qa_f10`, solo lectura): 145 depósitos, 71 tiquetes de solo báscula, 131 terceros y 16 usuarios.

## 2. Decisiones

### 2.1. Cerradas

| # | Decisión | Por qué |
| --- | --- | --- |
| D1 | **La lista ocupa el vacío.** Mientras no hay expediente elegido, bajo la barra de búsqueda va una tabla (`AppDataTable`). Al elegir uno se ve su historia como hoy; al quitarlo, vuelve la misma lista | Pedido del usuario |
| D2 | **Período en la barra de la tabla:** «Últimos 30 días», «Día», «Semana» y «Mes», con flechas y calendario, como en Indicadores. La semana va de lunes a domingo. No se pasa de hoy | Pedido del usuario; PI-02, PI-32 |
| D3 | **Al entrar, «Últimos 30 días»**, hoy incluido. Con «Mes», el día 1 la lista saldría casi vacía. En esta opción las flechas y el calendario se ven, pero no se pueden usar: para ir atrás se pasa a «Día», «Semana» o «Mes» | «al menos del ultimo mes»; rótulo de Trazabilidad; PI-17 |
| D4 | Al cambiar de opción se queda en el mismo tiempo: hoy, si el período que se veía lo contiene; si no, su primer día | — |
| D5 | **Se lista por la fecha de registro,** la misma que ya muestran el buscador y el encabezado del expediente. No cambia aunque se corrija la fecha de ingreso, así que un depósito no se sale de su período. Un depósito migrado va por su fecha de ingreso, no por la de la carga, que los juntaría a todos en un día | f10 BE-3; `DossierReader.SearchDepositsAsync` |
| D6 | **Columnas del depósito:** Fecha de registro, N.º de depósito, Cliente, Tipo y Estado. La más reciente, arriba. Salen todos los estados, también Borrador y Anulado | PI-04, PI-35; es una auditoría |
| D7 | **Se abre desde el número,** que es un enlace, como en Tickets de ingreso y Abandono. La fila no lleva clic ni columna «Acciones» | H-004; `F/pages/foreign-trade/entry-tickets.vue:93` |
| D8 | **Filtros en la columna:** número y cliente, con texto; tipo y estado, con lista. La fecha no lleva filtro: la fija el período | `DEC-111`; PI-03 |
| D9 | **La dirección guarda el período:** `?type=deposit&view=week&day=2026-12-21`. Sin `view`, o con un valor que no vale, son los últimos 30 días. «Atrás» desde un expediente vuelve a ese período. La página, el orden y los filtros se conservan mientras no se salga de Auditoría | f10 D44 |
| D10 | **El buscador se entiende.** El rótulo pasa de «Buscar» a «Buscar en todas las fechas», y el campo dice «Parte del número, por ejemplo 748». En tiquete, «Parte del número o de la placa»; en tercero, «Parte del nombre o del NIT»; en usuario, «Parte del nombre». En tercero y usuario el rótulo sigue siendo «Buscar» | Pedido del usuario; PI-20 |
| D11 | **Sin migración ni índice.** Con los datos de la QA la consulta tarda 0,3 ms. En la construcción se repite con 20.000 depósitos y 50.000 tiquetes inventados, en una copia propia. Si alguna lista pasa de 500 ms de mediana, se detiene y se propone un índice | f10 D64 |
| D12 | **Guardia de listados:** `/auditor/audit` pasa de `OUTSIDE` a `PATTERN`, porque ahora abre con una tabla. El `<h1>` oculto se conserva y lo cuida `audit-page.spec.ts` | `FT/unit/guards/list-pattern-routes.ts` |
| D13 | **En el celular, tarjetas** (`mobileCards`): el número de título, el estado arriba y lo demás debajo | PI-33; f10 no exige celular, pero la página se usa a 375 px |

Sin «Exportar»: nadie lo pidió. Boceto, con datos inventados: `evidencias/boceto-listado-auditoria.png`.

### 2.2. Pregunta para el usuario

**Respuesta (2026-12-22): A, los cuatro con lista.**

**P1. ¿Qué se ve al entrar a los otros tres tipos?** Hoy pasa lo mismo: salen vacíos.

- **A (recomendada). Los cuatro con lista.**
  - *Tiquete de solo báscula:* igual que el depósito, por período. Columnas: Fecha de registro, Tiquete, Placa, Cliente y Estado.
  - *Tercero:* todos, en orden alfabético y sin período, porque a un cliente se le busca por su nombre y no por el día en que se creó. Columnas: Nombre, Documento, Roles y Estado.
  - *Usuario:* todos, en orden alfabético y sin período. Columnas: Nombre, Rol y Estado. También los inactivos; el Auditor no sale (f10 D43).
- **B. Solo Depósito y Tiquete.** Tercero y Usuario siguen vacíos hasta buscar.
- **C. Solo Depósito.**

Lo que sigue está escrito para A. Con B o C se quitan las filas de los tipos que no van.

## 3. Contrato

**C12-F10-16 · GET `auditor/dossiers/{type}` (nuevo).** `AuditAccess`; va en `AuditorAccessTests.AuditorEndpoints`. C12-F10-01 no cambia.

| Parámetro | Regla |
| --- | --- |
| `type` | `deposit`, `ticket`, `stakeholder` o `user` |
| `from`, `to` | Días de Colombia, los dos incluidos. Obligatorios en `deposit` y `ticket`; en los demás se ignoran |
| `pageIndex`, `pageSize`, `sortField`, `sortOrder` | Los de todas las listas (`QueryParametersBase`, `ListSorting`) |
| `title` | Contiene: número, o nombre sin distinguir tildes |
| `customer`, `plate`, `document` | Contiene. Cada uno solo en los tipos que tienen esa columna |
| `kind` | Depósito: `Import`, `Export`, `Inspection`. Usuario: código del rol. Tercero: texto del rol |
| `status` | Depósito: `Draft`, `Confirmed`, `Closed`, `Cancelled`. Tiquete: los estados de Báscula. Tercero y usuario: `Active`, `Inactive` |

```jsonc
{
  "data": [{
    "type": "deposit", "id": "guid", "title": "2026BA00748",
    "customer": "Agencia de Aduanas Ejemplo S.A.S.", // nulo si no tiene o no aplica
    "plate": null, "document": null,                 // tiquete / tercero
    "kind": "Importación", "status": "Confirmado",   // rótulos, como en el expediente
    "date": "2026-12-02"                             // nulo en tercero y usuario
  }],
  "pagination": { "pageIndex": 1, "pageSize": 10, "totalCount": 138, "totalPages": 14 }
}
```

Orden por omisión: `date` descendente en depósito y tiquete; `title` ascendente en tercero y usuario.

Errores 400: «El tipo de expediente no es válido.»; «Elige el período de la lista.»; «La fecha final no puede ser anterior a la inicial.»; y los comunes de orden y filtros.

## 4. Archivos

| Repo | Nuevos | Cambian |
| --- | --- | --- |
| Backend | `B/Wms.Application/Auditing/DossierListReader.cs`, `Queries/GetDossierList.cs`; `B/Wms.IntegrationTests/Auditing/AuditorDossierListTests.cs` | `AuditorDossiersController.cs`, `Common/AuditorDossierDtos.cs`, `DossierScope.cs` (mensaje y regla de fechas), `DossierReader.cs` (comparte la fecha de registro y el estado), `AuditorAccessTests.cs`, `DossierRequestTests.cs` |
| Frontend | `F/features/auditor/components/DossierList.vue`, `DossierListPeriod.vue`; `utils/dossier-list.ts` (período, textos y columnas); `FT/unit/auditor/dossier-list.spec.ts` | `audit.vue`, `DossierSearch.vue`, `contracts/dossier.ts`, `dossier.queries.ts`, `dossier.source.ts`, `dossier.http.ts`, `dossier-display.ts` (textos y dirección), `list-pattern-routes.ts` y las pruebas de `FT/unit/auditor/` |

- Se reutilizan `AppDataTable`, `IndicatorSegmented`, `statusSeverity` y `VehiclePlateTag`.
- `IndicatorPeriodBar` no se toca: es una tarjeta con la comparación y solo sabe de «Mes» y «Año».
- `DOSSIER_SEARCH_HINTS` y `audit-empty` se borran.

## 5. Pruebas

Las compuertas de §6 del plan maestro de implementación, sobre lo tocado y con las cifras antes y después.

| Dónde | Filtro | Casos nuevos |
| --- | --- | --- |
| `Wms.Tests` | `Auditing\|Common` | Lectura de los parámetros y sus errores |
| `Wms.IntegrationTests` | `Audit\|Security` | Límites del día en hora de Colombia; depósito migrado; todos los estados; estado del tiquete igual al del expediente; cada filtro y orden; página 2 sin repetidos; el Auditor no sale en usuarios; 401 y 403 |
| `yarn test` | `test/unit/auditor test/unit/guards` | Últimos 30 días; semana que cruza de mes y de año; meses cortos; no pasar de hoy; dirección que no vale; volver a la misma lista; textos del buscador |

También `dotnet build`, `has-pending-model-changes`, `yarn typecheck`, ESLint de lo tocado y `yarn build`.

## 6. Casos QA

En el navegador, contra el API real, a 1440 y 375 px, en claro y oscuro.

| Caso | Qué se comprueba |
| --- | --- |
| QA12-F10-052 | Al entrar se ven los depósitos de los últimos 30 días, el más reciente arriba, y el total coincide con la base |
| QA12-F10-053 | «Día», «Semana» y «Mes»: flechas, calendario y tope en hoy; un período sin depósitos lo dice |
| QA12-F10-054 | Abrir un depósito desde su número; «atrás» y la «✕» vuelven al mismo período, página y filtros; recargar conserva el período |
| QA12-F10-055 | Filtros por número, cliente, tipo y estado, y «Limpiar filtros»; un anulado y un borrador salen |
| QA12-F10-056 | Un depósito migrado sale en el mes de su ingreso |
| QA12-F10-057 | El buscador encuentra con «748» un depósito fuera del período, y sus textos lo explican |
| QA12-F10-058 | Tiquete de solo báscula: período, placa y estado iguales a los de su expediente |
| QA12-F10-059 | Tercero y Usuario: orden alfabético, filtros, inactivos; el Auditor no sale |
| QA12-F10-060 | Otro rol recibe 403 y «Sin acceso» |

## 7. Fases y cierre

1. **BE:** contrato, pruebas y medición de D11.
2. **FE:** lista, período, dirección, textos y guardia.
3. **I:** QA de §6, informe con evidencias, commits con push y nota de cierre.

**Fuera de alcance:** exportar la lista, cambiar la historia del expediente y los dos commits de `develop` que f10 todavía no trae.

**Registro de ejecución (2026-12-22):**

| Fase | Commit | Resultado |
| --- | --- | --- |
| BE | `f86c2b6e` | C12-F10-16 y sus pruebas. Medición de D11: la peor mediana fue de 52 ms, así que no hace falta índice |
| FE | `5722ee9d` | Lista, período, dirección, textos del buscador y guardia |
| I | — | QA12-F10-052 a 060 en PASA. Informe: `informe-qa-s12-f10-ajuste-listado-auditoria-2026-12-22.md` |
| Ajuste | `c38f348c` | Botón «Volver a la lista» en el expediente |

**Pedido del usuario al revisarlo (2026-12-22):** no quedaba claro cómo volver a la lista; solo se podía con la «✕» del buscador. Se agregó «Volver a la lista» arriba del expediente. Sale también mientras carga y si el expediente falla. La «✕» se conserva: quita el expediente y deja el cursor en el buscador.

Diferencias con el plan:

- También cambió `WeighbridgeHistoryRules.StateFilter`: recibe el nombre del parámetro, para que el error diga `status` y no `state`. El historial de Báscula no cambia.
- En el celular, la barra del período va en su propia tarjeta. Sobre el fondo gris de la página, los botones no se distinguían.
