# Plan cerrado — Tasa semanal automática desde la TRM oficial, con switch en Tasas de cambio

> **Fecha:** 8 de diciembre de 2026. **Estado:** Aprobado el 2026-12-08 («Sí, arranca BE-1»). Una sesión por fase, lanzada por la sesión orquestadora, que registra aquí cada cierre. **BE-1 cerrada el 2026-12-08** (BE `43d3b604`). Pausa a pedido del usuario el 2026-12-08; retomada el 2026-12-09 («Continuar»). **FE-1 cerrada el 2026-12-09** (FE `c16b2ed`). **Fase I cerrada y fusionada en `develop` el 2026-12-09** («Sí, fusiona»): BE `f1b9f98e`, FE `2c007c1` (`DEC-108`). Desplegado en staging el 2026-12-09, con el respaldo previo `e5f968c3` y el switch apagado (`contexto/estado.md` §3). Ajustado antes de aprobarse, el 2026-12-08: la consulta corre una vez al día a las 19:00, no cada hora (el usuario: «Sí, diaria»).
> **Origen:** pedido del usuario del 2026-12-08: «para evitar que el operario cada semana deba actualizar la tasa de cambio, se podría consultar automáticamente la API […] y ponerla en la tabla para que el operario revise», y «quiero que la consulta automática se active o desactive desde la misma página de `/settings/exchange-rates`, puede ser con un switch a lado del botón de "Nueva tasa"».
> **Cambia:** reabre en parte AF-85 («una tasa semanal manual para todo el sistema, sin consulta a la DIAN», `D/levantamiento-2026-11/fase_2-analisis-funcional-2026-11-19.md:2089`). Con el switch apagado todo sigue como hoy.
>
> **Rutas:** `B/` = `Backend/wms-api/`, `F/` = `Frontend/wms/`, `D/` = `docs/`.

## 1. Estado actual (con su fuente)

- La tasa es semanal, manual y compartida: la registran Admin, CE o Facturación en Configuración › Tasas de cambio, con «Desde», «Hasta» (1 a 7 días, sin cruces) y valor en COP por USD (AF-85, AF-86; `B/Wms.Domain/Entities/Administration/WeeklyExchangeRate.cs`, `B/Wms.Domain/Services/WeeklyExchangeRateRules.cs`).
- Registrar o corregir una tasa publica `WeeklyExchangeRateChanged`, que reasigna la tasa de los depósitos en USD de ese rango y recalcula sus facturas en Borrador (F01 D42; `B/Wms.Application/Settings/ExchangeRates/WeeklyExchangeRates.cs:106-117`, `B/Wms.Application/Billing/EventHandlers/WeeklyExchangeRateChangedHandler.cs`).
- `WeeklyExchangeRate.CreatedById` es obligatorio y no hay usuario de sistema (`WeeklyExchangeRateConfiguration.cs`). La auditoría solo deja fila cuando hay usuario (`B/Wms.Infrastructure/Persistence/AppDbContext.cs:194`).
- Si falta la tasa, CE y Facturación ven una franja el día anterior a que venza y un diálogo que bloquea cuando ya venció (`DEC-103`, D12 a D15; `B/Wms.Domain/Services/ExchangeRateStatusRules.cs`, `F/app/features/settings/components/ExchangeRateGuard.vue`).
- La página (`F/app/pages/settings/exchange-rates.vue`) usa `AppDataTable` con `create-label="Nueva tasa"` (líneas 133-146). El slot `toolbar` queda justo después de ese botón (`F/app/components/app/AppDataTable.vue:497-505`).
- La v2 ya consultó esta fuente: `DianTrmService` (datos.gov.co, cliente tipado con Polly) se retiró en F01 (BE `f567f40e`). `Microsoft.Extensions.Http.Polly` sigue referenciado (`B/Wms.Infrastructure/Wms.Infrastructure.csproj:24`).
- Hay patrones para todo lo que se necesita:
  - un interruptor del sistema: `SystemParameter`, sembrado como `GUIDE_CODE_TYPE` (`B/Wms.Infrastructure/Persistence/SeedDataExtensions.cs:205-215`) y leído por un provider (`GuideCodeSettingsProvider`);
  - procesos en segundo plano: `B/Wms.Api/BackgroundJobs/`, registrados en `Program.cs:86-93` y retirados en las pruebas (`B/Wms.IntegrationTests/Infrastructure/WmsApiFactory.cs:38-48`);
  - avisos por tipo: el catálogo de F09 (`B/Wms.Domain/Notifications/NotificationTypeCatalog.cs`), que hoy tiene 30 tipos.

## 2. La regla de la tasa y su verificación

**Regla:** la tasa de la semana que empieza el lunes M es la **TRM vigente el último día hábil en Colombia de la semana anterior**, el día L. Hábil quiere decir de lunes a viernes y sin festivo colombiano. Normalmente L es el viernes.

**Verificación:** se comparó con las tasas que registraban los operarios en el legacy (`tasa_cambio` del volcado de junio de 2024, solo fechas y valores) y con la TRM de la fuente del §2.1. Coinciden las **230 semanas** de lunes a domingo activas de 2020 a 2024. Antes de 2020 el legacy usaba rangos de dos semanas, con otro criterio. Casos que prueban la regla:

| Semana (lunes) | L | Por qué no es el viernes | TRM vigente en L | Legacy |
| --- | --- | --- | --- | --- |
| 13/04/2020 | mié 08/04/2020 | Jueves y Viernes Santo | 3.910,15 | 3.910,15 |
| 04/05/2020 | jue 30/04/2020 | 1 de mayo | 3.983,29 | 3.983,29 |
| 04/01/2021 | jue 31/12/2020 | 1 de enero | 3.432,50 | 3.432,50 |
| 14/11/2022 | vie 11/11/2022 | Es el viernes: festivo de EE. UU. sin mercado cambiario, pero hábil en Colombia | 4.806,07 | 4.806,07 |
| 11/12/2023 | jue 07/12/2023 | 8 de diciembre | 3.989,55 | 3.989,55 |
| 01/04/2024 | mié 27/03/2024 | Jueves y Viernes Santo | 3.865,97 | 3.865,97 |

**Regla descartada:** se probó deducir los días hábiles de la propia fuente, que publica un registro por día de mercado. Falla en 5 de las 230 semanas: con festivos de EE. UU. y a fin de año el mercado no opera aunque el día sea hábil en Colombia (14/11/2022, 03/01/2022, 02/01/2023, 01/01/2024, 04/01/2021). Por eso hace falta el calendario de festivos de D3.

### 2.1 Fuente

- Conjunto abierto de la TRM que certifica la Superintendencia Financiera en datos.gov.co: `GET https://www.datos.gov.co/resource/32sa-8pi3.json`. Es público y no pide credenciales.
- Cada registro trae `valor` (texto con punto decimal), `unidad` («COP»), `vigenciadesde` y `vigenciahasta`. Un registro cubre todos los días en que esa TRM rige: el del viernes 05/12/2026 rige del sábado 5 al lunes 7.
- La TRM que rige un día se calcula y se publica el día de mercado anterior, en la tarde. Comprobado el 2026-12-08: la fuente ya traía la TRM vigente ese día.

## 3. Decisiones

| # | Decisión | Fuente |
| --- | --- | --- |
| D1 | **Cliente de la TRM:** interfaz `ITrmClient` en `Application/Common/Interfaces`, con `GetInForceAsync(DateOnly day, ct)`. Devuelve el `valor` del registro con `vigenciadesde <= día <= vigenciahasta`, o `null` si la fuente aún no lo tiene. La consulta usa el mismo filtro que el servicio retirado: `$where=vigenciadesde <= '{día}T00:00:00.000' AND vigenciahasta >= '{día}T00:00:00.000'&$limit=1`. El valor se lee con `InvariantCulture`. Un error HTTP, de tiempo o de formato lanza `TrmSourceUnavailableException`. Implementación `DatosGovTrmClient` en `Infrastructure/External`, cliente tipado con tiempo máximo de 10 s y 2 reintentos ante errores transitorios (Polly, como el servicio de `f567f40e`). Si se configura un token, va en la cabecera `X-App-Token` | §2.1; BE `f567f40e` |
| D2 | **Regla pura** `WeeklyRateFromTrmRules`, con dos funciones: `TargetWeeks(hoy)` (D4) y `TrmDayFor(lunes)` = L de §2. La tasa cubre de lunes a domingo (M a M+6) y se redondea con `WeeklyExchangeRateRules.Round` (2 decimales) | §2; usuario |
| D3 | **Festivos de Colombia,** clase pura `ColombianHolidays` en `Wms.Domain/Services`, sin tabla ni configuración. Sigue la Ley 51 de 1983. Fijos: 1 de enero, 1 de mayo, 20 de julio, 7 de agosto, 8 y 25 de diciembre. Trasladados al lunes siguiente: 6 de enero, 19 de marzo, 29 de junio, 15 de agosto, 12 de octubre, 1 y 11 de noviembre. Según la Pascua: Jueves y Viernes Santo, Ascensión (Pascua + 43), Corpus Christi (+ 64) y Sagrado Corazón (+ 71). Ofrece `IsBusinessDay(fecha)` | §2 |
| D4 | **Qué semanas y cuándo:** cada corrida mira la semana actual (el lunes de hoy en Colombia) y, de jueves a domingo, también la siguiente. La TRM del viernes se publica el jueves en la tarde, así que la corrida del jueves a las 19:00 (D5) ya la encuentra; si falla, quedan las del viernes, el sábado y el domingo, y la tasa nunca falta el lunes. Para cada semana: (a) si alguna tasa, manual o automática, se cruza con [M, M+6], no hace nada; (b) si no, pide la TRM vigente en L; (c) si la fuente aún no la tiene, espera a la próxima corrida; (d) si la tiene, registra con D6. Nunca registra semanas pasadas | Usuario («ponerla en la tabla»); §2.1 |
| D5 | **Proceso en segundo plano** `WeeklyRateAutoFetchBackgroundService` (`Wms.Api/BackgroundJobs`): corre **una vez al día a las 19:00 de Colombia**, con el patrón de `AbandonmentAlertBackgroundService` (una función pura `DelayUntilNextRun(ahora)`). Si el API arranca después de esa hora, corre al arrancar, a los 2 minutos. Repetir una corrida no hace daño: una semana que ya tiene tasa no se consulta. Con el switch apagado (D8) no consulta nada, y lo lee en cada corrida, así que un cambio rige sin reiniciar. Un error se registra en el log y no detiene el proceso. Se registra en `Program.cs` y se retira en `WmsApiFactory` | Usuario («Sí, diaria»); patrón de `B/Wms.Api/BackgroundJobs/AbandonmentAlertBackgroundService.cs` |
| D6 | **Registro automático:** `RegisterAutomaticExchangeRateCommand(FromDate, ToDate, Rate, TrmDate)`, en los mismos handlers de `WeeklyExchangeRates.cs`. Hace las mismas validaciones (`EnsureValid` y `EnsureNoOverlapAsync`) y crea con `WeeklyExchangeRate.CreateAutomatic`. Luego publica `WeeklyExchangeRateChanged(id, null)`: reasigna la tasa y recalcula los borradores igual que una manual (F01 D42). Si mientras tanto alguien registró una tasa que se cruza (409), la semana cuenta como «ya tiene tasa». Un `SemaphoreSlim` estático del servicio evita que la corrida del proceso y la del switch (D9) registren la misma semana dos veces. Staging corre una sola instancia del API | F01 D42 |
| D7 | **Modelo:** `WeeklyExchangeRate` gana `Origin` (`WeeklyRateOrigin { Manual, Automatic }`, guardado como texto; las filas existentes quedan `Manual`) y `TrmDate` (`DateOnly?`, el día L). `CreatedById` pasa a `Guid?`: es nulo en las automáticas, que no tienen usuario. `Correct` no cambia: una automática corregida conserva `Origin` y `TrmDate`, y «Modificada por» dice quién la corrigió. Migración `AddWeeklyRateAutoFetch` (con D8 y D10), generada con `dotnet ef` | D4; `AppDbContext.cs:194` |
| D8 | **Switch:** `SystemParameter` `EXCHANGE_RATE_AUTO_FETCH`, `DataType` «boolean», sembrado en **«false»**: arranca apagado y se enciende en la pantalla cuando se confirme que el servidor sale a datos.gov.co (§8). El provider `ExchangeRateAutoFetchSettings` lo lee como `GuideCodeSettingsProvider`: activo y «true» = encendido; ausente o con otro valor = apagado. `UpdateSystemParameterHandler` admite solo «true» o «false» para este código, porque el parámetro también sale en Administración › Parámetros. Lo cambian Admin, CE y Facturación (política `ExchangeRateAccess`), los mismos que registran la tasa (AF-86). Cada cambio queda en la auditoría con su usuario | Usuario (switch en la página); AF-86 |
| D9 | **Endpoints** C-TA-01 y C-TA-02 (§4). Al encender, el mismo PUT corre una vez el servicio de D4 y devuelve qué pasó, para que el usuario vea el resultado sin esperar la próxima hora. Al apagar no corre nada | Usuario |
| D10 | **Aviso para revisar:** tipo de F09 nuevo `WeeklyRateAutoRegistered`, «Tasa de cambio registrada automáticamente». Evento: «La consulta automática registra la tasa de una semana con la TRM oficial». Módulo `Settings`, roles CE y Facturación, sin correo (editable en Administración › Notificaciones). Mensaje (nivel Info, entidad `WeeklyExchangeRate`): «Se registró la tasa del {desde} al {hasta}: {valor} COP por USD (TRM del {L}). Revísela en Configuración › Tasas de cambio.» El catálogo pasa de 30 a 31 tipos (y de 32 a 34 roles). No hay aviso de falla: si la fuente falla, quedan la franja y el bloqueo de `DEC-103` y el log | Usuario («para que el operario revise»); F09 |
| D11 | **Switch en la página:** en el slot `toolbar` de `AppDataTable`, justo a la derecha de «Nueva tasa», como pidió el usuario (prevalece sobre PI-02, que pone los controles propios a la derecha de la barra). Componente `ExchangeRateAutoFetchSwitch`: `ToggleSwitch` con la etiqueta «Consulta automática» y un `pi pi-info-circle` con el tooltip «Cada día a las 19:00, desde el jueves, registra la tasa de la semana siguiente con la TRM oficial del último día hábil de esta semana (Superintendencia Financiera, datos.gov.co). Revísela y corríjala aquí si hace falta.» Mientras guarda, el switch queda deshabilitado. Al encender, un toast con `run.message`: éxito si registró alguna, advertencia si la fuente no respondió e información en otro caso. Al apagar: «Consulta automática desactivada.» Si el PUT falla, el switch vuelve a su estado y sale el error. Después se invalida `['exchange-rates']`, que refresca la lista, el estado y el switch | Usuario |
| D12 | **Origen en la tabla:** la columna «Registrada por» de una automática dice «Automática · TRM del dd/mm/aaaa», y el Excel también. No hay columna nueva (PI-04) | PI-04 |
| D13 | **Sin cambios:** el alta y la corrección manuales, las reglas de 1 a 7 días sin cruces, los levantes (precargan la tasa de su semana, F01 D15), la factura del período (tasa de la semana de ingreso, AF-85), y la franja y el bloqueo de `DEC-103`. Con el switch encendido, la franja solo sale si la fuente falló | — |
| D14 | **Configuración:** sección `TrmSource` en `B/Wms.Api/appsettings.json`: `BaseUrl` «https://www.datos.gov.co», `Endpoint` «/resource/32sa-8pi3.json», `TimeoutSeconds` 10, `RetryCount` 2 y `AppToken` vacío. Staging no necesita variables nuevas | D1 |

### 3.1 Enmiendas del orquestador (2026-12-09, tras FE-1)

Técnicas, sin reglas de negocio nuevas (`DEC-002`). Las aplica la fase I.

| # | Enmienda | Origen |
| --- | --- | --- |
| E1 | **Tiempo máximo por intento** (corrige D1 y D14): hoy `HttpClient.Timeout` (10 s) cubre toda la llamada, reintentos incluidos, y un tiempo agotado no se reintenta. Con respuestas de 6 a 9 s, los reintentos no alcanzan a correr. Cambia a un tiempo máximo **por intento** de 20 s (política de tiempo de Polly dentro de la de reintentos), con 2 reintentos que también cubren el tiempo agotado, y `HttpClient.Timeout` como techo total de 75 s. `TrmSourceOptions`: `TimeoutSeconds` 20 (por intento), `RetryCount` 2, y `TotalTimeoutSeconds` 75 (nuevo) | FE-1: datos.gov.co respondió en 6 a 9 s y una consulta agotó los 10 s |
| E2 | **Tope de la corrida del switch** (precisa D9): la corrida que hace el PUT al encender tiene un tope total de 45 s. Si se agota, responde como fuente no disponible (`sourceUnavailable: true`, «No se pudo consultar la TRM. Se reintentará en la consulta diaria de las 19:00.»), así la petición no pasa de los 60 s del proxy. La consulta diaria usa el presupuesto completo de E1 | E1 |

## 4. Contratos

- **C-TA-01** `GET settings/exchange-rates/auto-fetch` (política `ExchangeRateAccess`) → `{ enabled: boolean, updatedAt: datetime | null }`.
- **C-TA-02** `PUT settings/exchange-rates/auto-fetch` (`ExchangeRateAccess`), cuerpo `{ enabled: boolean }` → `{ enabled, updatedAt, run }`:
  - `run` es `null` al apagar;
  - al encender es `{ registered: number, sourceUnavailable: boolean, message: string }`;
  - `message` lo arma el API: una frase por semana registrada, «Se registró la tasa del {desde} al {hasta}: {valor} (TRM del {L}).»;
  - si no registró ninguna: «No se pudo consultar la TRM. Se reintentará en la consulta diaria de las 19:00.», «La TRM del {L} aún no se publica. Se reintentará en la consulta diaria de las 19:00.» o «Las semanas en curso ya tienen tasa.», en ese orden de prioridad.
- **C-TA-03** (amplía C-F01-10, la tasa en la lista y en las respuestas de alta y corrección): `origin: "Manual" | "Automatic"` y `trmDate: date | null`. `createdByName` sigue siendo texto: «» en las automáticas.

**Tal como quedaron en BE-1** (BE `43d3b604`). Las respuestas van envueltas en `{ "data": … }`, como siempre:

```json
// C-TA-01 GET /api/v1/settings/exchange-rates/auto-fetch
{ "enabled": false, "updatedAt": null }
// C-TA-02 PUT /api/v1/settings/exchange-rates/auto-fetch, cuerpo { "enabled": true }
{ "enabled": true, "updatedAt": "2026-12-09T02:51:45.398831+00:00",
  "run": { "registered": 0, "sourceUnavailable": false, "message": "Las semanas en curso ya tienen tasa." } }
// C-TA-02 al apagar
{ "enabled": false, "updatedAt": "2026-12-09T02:51:45.486213+00:00", "run": null }
// C-TA-03, una fila automática
{ "id": "…", "fromDate": "2097-03-11", "toDate": "2097-03-17", "rate": 4123.46, "createdByName": "",
  "createdAt": "…", "updatedByName": null, "updatedAt": null, "origin": "Automatic", "trmDate": "2097-03-08" }
```

- La frase de una semana registrada lleva el valor con formato es-CO y 2 decimales: «Se registró la tasa del 07/12/2026 al 13/12/2026: 3.772,68 (TRM del 04/12/2026).»
- Administración › Parámetros responde 400 a otro valor: «El parámetro EXCHANGE_RATE_AUTO_FETCH solo admite true o false.»

## 5. Archivos

**BE-1:**
- Dominio: `ColombianHolidays.cs` y `WeeklyRateFromTrmRules.cs` (nuevos, `B/Wms.Domain/Services/`); `WeeklyRateOrigin.cs` (nuevo, `B/Wms.Domain/Enums/`); `WeeklyExchangeRate.cs` (D7); `NotificationTypeCode.cs` y `NotificationTypeCatalog.cs` (D10).
- Aplicación: `ITrmClient.cs` (nuevo); `WeeklyExchangeRates.cs` (DTO con C-TA-03 y el comando de D6); `AutoFetch/ExchangeRateAutoFetch.cs` (nuevo: provider de D8, servicio `RunOnceAsync(now)` de D4 y handlers de C-TA-01 y C-TA-02); `UpdateSystemParameterHandler.cs` (D8).
- Infraestructura: `External/DatosGovTrmClient.cs` y `External/TrmSourceOptions.cs` (nuevos), `DependencyInjection.cs`, `WeeklyExchangeRateConfiguration.cs`, `SeedDataExtensions.cs` y la migración `AddWeeklyRateAutoFetch`.
- API: `SettingsController.cs` (C-TA-01 y C-TA-02), `BackgroundJobs/WeeklyRateAutoFetchBackgroundService.cs` (nuevo), `Program.cs` y `appsettings.json` (D14).
- Pruebas en `Wms.Tests`:
  - `ColombianHolidays`: los festivos de 2020 a 2027, con los que dependen de la Pascua;
  - `WeeklyRateFromTrmRules`: semanas objetivo según el día de la semana, y L en las seis semanas del §2 y en una semana normal;
  - `DelayUntilNextRun`: antes de las 19:00 espera hasta esa hora; después, corre al arrancar y luego al día siguiente a las 19:00;
  - `DatosGovTrmClient`, con un manejador HTTP falso: valor en texto, arreglo vacío → `null`, error → excepción;
  - el catálogo: 31 tipos y 34 roles.
- Pruebas en `Wms.IntegrationTests`, con un `ITrmClient` falso que `WmsApiFactory` registra, así ninguna prueba sale a la red:
  - C-TA-01 y C-TA-02 por rol: 200 para Admin, CE y Facturación; 403 para el resto;
  - encender con la semana libre: registra de lunes a domingo, con `Origin`, `TrmDate` y el aviso a CE y Facturación;
  - una semana ya cubierta o que se cruza con una manual: no registra nada;
  - el switch apagado: `RunOnceAsync` no consulta;
  - la fuente caída: devuelve el mensaje y no registra;
  - un borrador en USD que usaba la tasa de respaldo se recalcula con la automática (escenario de `WeeklyRateBillingTests`);
  - Parámetros rechaza «sí» para `EXCHANGE_RATE_AUTO_FETCH`.

**FE-1:**
- `F/app/features/settings/contracts/exchange-rate.ts` (C-TA-01 a C-TA-03), `services/exchange-rate.source.ts` y `exchange-rate.http.ts`, `composables/exchange-rate.queries.ts` (`useExchangeRateAutoFetch` y su mutación, con la clave `['exchange-rates', 'auto-fetch']`).
- `F/app/features/settings/components/ExchangeRateAutoFetchSwitch.vue` (nuevo, D11) y una función pura `exchangeRateRegisteredBy(row)` (D12).
- `F/app/pages/settings/exchange-rates.vue`: el switch en `#toolbar`, «Registrada por» y el Excel.
- Specs: los esquemas, `exchangeRateRegisteredBy` y el switch (mutación, tono del toast y vuelta atrás si hay error).

## 6. Fases

| Fase | Decisiones | Depende de | Compuertas de salida |
| --- | --- | --- | --- |
| BE-1 | D1 a D10, D13, D14 | — | `dotnet build` sin errores; `Wms.Tests` y `Wms.IntegrationTests` completos en verde, con las cifras de antes y después; `has-pending-model-changes` limpio y la migración en el mismo commit. En la API local sobre `wmsdb`, con la fuente real: encender registra la semana actual si estaba libre (QA-TSA-02). **Cerrada** el 2026-12-08 (BE `43d3b604`, rama `ac/tasa-semanal-automatica` desde `28ebd54e`, con push y sin fusionar): `dotnet build` sin errores; `Wms.Tests` 3721 → 3778 y `Wms.IntegrationTests` 1237 → 1251, todo en verde; `has-pending-model-changes` limpio; migración `20261209024156_AddWeeklyRateAutoFetch` en el mismo commit y aplicada en `wmsdb`. QA-TSA-02 con una API de la rama (puerto 5298) sobre `wmsdb`: «Las semanas en curso ya tienen tasa.», porque la semana actual se cruza con una manual del 03/12 al 09/12; no se borró nada y el registro lo cubre la prueba de integración. La fuente real responde al filtro del cliente para L = 04/12/2026 (3.517,43). El switch quedó en «false» en `wmsdb`. Desvíos: `ITrmClient` va en `Wms.Domain/Services` y `TrmSourceUnavailableException` en `Wms.Common/Exceptions`, porque `Wms.Infrastructure` no referencia a `Wms.Application` (D1); encender reactiva el parámetro si alguien lo desactivó en Parámetros (D8); un `valor` ≤ 0 o ilegible cuenta como error de formato (D1); `NotificationTypesEndpointTests` busca `BackupFailed` por código y no como el último tipo (D10). Contratos en §4 |
| FE-1 | D11, D12 | BE-1 | `yarn typecheck` sin errores; specs de `features/settings` en verde; `eslint` de los archivos tocados sin errores; la página vista en el navegador local con el API de BE-1 (QA-TSA-01 a 03 y 08). **Cerrada** el 2026-12-09 (FE `c16b2ed`, rama `ac/tasa-semanal-automatica` desde `9891a5d`, con push y sin fusionar): `yarn typecheck` 0 → 0; specs de `features/settings` 28 → 49 en verde, y 171 entre los tocados y los vecinos; `eslint` de los 20 archivos tocados sin errores. QA en el navegador: QA-TSA-01 PASA como Facturación (Admin y CE, solo por el API: 200); QA-TSA-03 y 08 PASAN sobre `wmsdb`; QA-TSA-02 PASA sobre la copia `wmsdb_tsa` (registró del 07/12 al 13/12 con 3.517,43, TRM del 04/12/2026, «Automática · TRM del 04/12/2026» en pantalla y en el Excel, aviso a CE y Facturación y no a Admin), con el PUT enviado por el API como CE porque el diálogo de tasa vencida de `DEC-103` cubría la página (§8). Desvíos: **defecto bloqueante corregido**: la lista de tipos de aviso del frontend no tenía `WeeklyRateAutoRegistered` (D10), así que la campana fallaba el contrato y Administración › Notificaciones exigía 30 tipos; ahora el conteo sale de la lista de códigos (31 tipos, 34 roles). El ícono de información es `AppInfoIcon`. Hallazgos: el switch con la tasa vencida (§8) y el tiempo máximo de la fuente (E1, E2). Switch en «false» en `wmsdb` y `wmsdb_tsa`; `wmsdb_tsa` se conserva para la fase I |
| I | Suite completa, QA, docs y fusión | BE-1, FE-1 | Suite completa de los dos repos en verde; QA del §7 en PASA; fusión `--no-ff` a `develop` con la aprobación del usuario; la decisión nueva en `D/contexto/decisiones.md` (§9), `estado.md`, este plan y `D/planes/README.md`. **Suite y QA hechas el 2026-12-09; falta la fusión:** E1 y E2 en BE `871d72db` (con push). Backend: `dotnet build` sin errores; `Wms.Tests` 3778 → 3786 e `Wms.IntegrationTests` 1251 → 1252, en verde; `has-pending-model-changes` limpio. Frontend (sin commits nuevos, FE `c16b2ed`): `yarn typecheck` 0 → 0; `yarn test` 1596 → 1617 pruebas (241 → 243 archivos) en verde; `yarn build` con código 0; `yarn lint` 52 → 52 errores en el código del repo y 0 en archivos nuevos (sin filtrar, `eslint .` también recorre `.claude/worktrees/`). QA-TSA-01 a 08 en PASA, sin correcciones: 01 con Admin, CE y Facturación en el navegador; 02 con la fuente real sobre `wmsdb_tsa` (del 07/12 al 13/12, 3.517,43, TRM del 04/12/2026; aviso a CE y Facturación y no a Admin); 03, 07 y 08 sobre `wmsdb`; 04 por la prueba de integración (miércoles); 05 en pantalla, con el recálculo cubierto por la prueba de integración (sin depósitos en USD en esa semana de la copia); 06 con la fuente inválida solo en la configuración local (advertencia, sin filas, dos reintentos en el log). Desvíos: la prueba del tope de E2 va en `Wms.IntegrationTests`; en `wmsdb_tsa` la tasa automática de FE-1 se movió desde la pantalla a la semana del 14/12 al 20/12. Switch en «false» en las dos bases; `wmsdb` sin otros cambios. **Fusionada** el 2026-12-09 con la aprobación del usuario («Sí, fusiona»): `--no-ff` en `develop`, BE `f1b9f98e` (padres `28ebd54e` y `871d72db`) y FE `2c007c1` (padres `9891a5d` y `c16b2ed`), con push; el árbol de `develop` es idéntico al de la rama probada. `DEC-108` en `contexto/decisiones.md`, hito en `contexto/estado.md` §2 y nota de despliegue pendiente en §3 |

**Rama:** `ac/tasa-semanal-automatica` desde `develop` en los dos repos (BE `28ebd54e`, FE `9891a5d`).

**Orquestación:** una sesión por fase (Opus 5.5, esfuerzo alto), lanzada por la sesión orquestadora, que registra aquí cada cierre. La fase I y la fusión esperan la QA del usuario.

## 7. QA (local)

| Caso | Pasos | Esperado |
| --- | --- | --- |
| QA-TSA-01 | Entrar a Tasas de cambio como Admin, CE y Facturación | El switch «Consulta automática» a la derecha de «Nueva tasa», apagado, con su tooltip |
| QA-TSA-02 | Con la semana actual sin tasa, encender el switch | Toast «Se registró la tasa del {lunes} al {domingo}: {valor} (TRM del {L})» con el valor real de datos.gov.co; la fila dice «Automática · TRM del …»; CE y Facturación tienen el aviso en la campana y Admin no |
| QA-TSA-03 | Con la semana actual cubierta por una manual, apagar y encender | «Las semanas en curso ya tienen tasa.»; ninguna fila nueva |
| QA-TSA-04 | De jueves a domingo, encender con la semana siguiente libre | También registra la semana siguiente. Si la QA no cae en esos días, lo cubre la prueba de integración |
| QA-TSA-05 | Corregir una tasa automática | Se guarda como una manual: «Modificada por» con el usuario y el borrador en USD de esa semana recalculado |
| QA-TSA-06 | Con `TrmSource:BaseUrl` inválida en la configuración local, encender | Toast de advertencia «No se pudo consultar la TRM…»; ninguna fila nueva; el switch queda encendido y el log registra la falla de cada consulta diaria |
| QA-TSA-07 | Recargar la página y abrir Administración › Parámetros | El switch conserva su estado; `EXCHANGE_RATE_AUTO_FETCH` sale con «true» o «false» y no admite otro valor |
| QA-TSA-08 | Vista móvil de la página | La barra acomoda «Nueva tasa», el switch y «Exportar» sin desbordarse |

## 8. Riesgos

- **Salida a internet del servidor.** Si staging o producción no salen a `www.datos.gov.co`, el switch encendido no registra nada y queda el flujo manual con su franja y su bloqueo. Por eso arranca apagado (D8). Antes de encenderlo en staging, hay que probar la salida desde el contenedor del API, con la aprobación del usuario.
- **Cambios de la fuente.** Si datos.gov.co cambia el conjunto o el nombre de los campos, la consulta falla y se ve en el log; la tasa manual sigue igual. El servicio web SOAP de la Superfinanciera queda como alternativa (§10).
- **Festivos.** Una ley que cambie los festivos obliga a cambiar `ColombianHolidays`. Mientras tanto, la tasa queda para revisión y se corrige a mano.
- **Semanas que no van de lunes a domingo.** Si alguien registra rangos corridos (p. ej., de miércoles a martes), la semana se cruza y la consulta automática no registra (D4 a). Es a propósito: la manual manda.
- **Hora de publicación.** Si la TRM del viernes no está publicada el jueves a las 19:00, la consulta diaria la vuelve a pedir el viernes, el sábado y el domingo. La franja de `DEC-103` solo sale el sábado si fallaron las consultas del jueves y del viernes, y el lunes es el último margen antes del bloqueo.
- **Una sola instancia.** La exclusión de D6 es dentro del proceso. Varias instancias del API quedan fuera de este plan.
- **Encender con la tasa ya vencida.** El diálogo de `DEC-103` cubre la página para CE y Facturación, así que no alcanzan el switch: primero registran la tasa en el diálogo, o lo enciende Admin, que no ve el diálogo (hallazgo de FE-1). Con el switch encendido y la fuente al día, la tasa no llega a vencer. La primera vez en staging lo enciende Admin.

## 9. Decisión a registrar al cerrar

«**Tasa semanal automática desde la TRM oficial.** Reabre en parte AF-85: con el switch «Consulta automática» encendido (Configuración › Tasas de cambio), el sistema registra la tasa de cada semana, de lunes a domingo, con la TRM vigente el último día hábil en Colombia de la semana anterior (datos.gov.co, conjunto `32sa-8pi3`). La registra desde el jueves y avisa a CE y Facturación para que la revisen. Sigue siendo semanal, compartida y corregible. Apagado, todo queda como antes.» Lleva el número siguiente de `D/contexto/decisiones.md` al momento de cerrar.

## 10. Fuera de este plan

- Desplegar a staging y encender el switch allá: requiere la aprobación del usuario y la prueba de salida del §8.
- Llenar semanas pasadas sin tasa.
- Otras monedas: la tasa sigue siendo COP por USD.
- Un aviso de falla de la fuente a Admin, y el servicio SOAP de la Superfinanciera como segunda fuente.
