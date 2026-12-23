# Plan cerrado — Despliegue final de la fase 2 (M25)

> **Fecha:** 3 de diciembre de 2026. **Estado:** Aprobado por el usuario el 2026-12-03 («Apruebo el plan»). F1 y F2 cerradas el 2026-12-03 (F1 en `develop`; F2, ambiente de capacitación con el v5). **Enmendado el 2026-12-08 (§1.4, `DEC-106`):** el despliegue ya no espera a Facturación; staging se carga con los datos simulados del ensayo y con los valores mínimos de 2026, y F3 arranca.
> **Base al 2026-12-08:** BE `develop` `67c572f2` (46 migraciones), FE `develop` `47f86ad`, docs `main` `b3811ab`. Todo el trabajo de la fase 2 y de los ajustes posteriores está en `develop` (verificado el 2026-12-08: ninguna rama ni commit citado queda fuera).
> **Origen:** plan maestro de la fase 2 (`planes/sprint-11/plan-maestro-implementacion-fase-2-2026-11-20.md`), §6.4 y §7.3 (M25). Sale del ensayo local del 2026-12-03 (`planes/sprints-anteriores/migracion-staging/resultados/ensayo-local-capacitacion-2026-12-03.md`).
> **Pedido:** «Sí, prepáralo» (2026-12-03). El usuario respondió la ronda de preguntas ese mismo día (§1.1).
> **Base:**
> - **Backend:** `develop` `68e5d9b0`, con la fase 2 completa y 50 migraciones.
> - **Frontend:** `develop` `51eaf89`.
> - **Docs:** `main` `ae47ac3`.
> - **Staging hoy:** BE `aa69633` / FE `efaabdf`, con 19 migraciones. Los datos son los del reinicio de `DEC-043`: sin convenios ni `open-billing`.
>
> **Partes:**
> - **F1:** código, en el backend.
> - **F2 y F3:** local.
> - **F4 y F5:** staging, con el «sí» del usuario en cada paso.
>
> **Migración:** `AddWarehouseStorageLegacyMerchandiseWeight` (F1).
> **Rutas:** relativas a `code_workspace/`. Prefijos:
>
> | Prefijo | Ruta |
> | --- | --- |
> | `B/` | `Backend/wms-api/` |
> | `BT/` | `Backend/wms-api/Wms.Tests/` |
> | `BI/` | `Backend/wms-api/Wms.IntegrationTests/` |
> | `D/` | `docs/` |
> | `T/` | `db_legacy/trabajo/`, fuera de git, con datos reales |

---

## 0. Instrucciones para el ejecutor

1. **Una fase por instrucción del usuario,** en orden: F1 → F2 → F3 → F4 → F5. F3 espera a Facturación (D4). Al cerrar cada fase:
   - corre de nuevo sus compuertas;
   - haz commit y push;
   - actualiza §8 y `D/planes/README.md`;
   - detente con el reporte.
2. **Git** (`DEC-081`):
   - F1 trabaja en `df/peso-migrados` desde `develop` y vuelve a `develop` con `--no-ff`, después de sus compuertas.
   - Los documentos van en `main`.
   - `fase-2` ya no recibe cambios.
3. **Migraciones:** solo con `dotnet ef`, y solo en local (`DEC-004`, M6). Al cerrar, `has-pending-model-changes` debe salir limpio.
4. **Antes de editar,** confirma con grep las líneas que cita el plan. Si el código no coincide, detente y pregunta con todas las dudas en un solo mensaje. Si un caso borde choca con una `Dn`, gana la `Dn` (`DEC-002`).
5. **Staging (F4 y F5):**
   - antes de cada paso, una línea con lo que harás, y espera el «sí» explícito del usuario (`DEC-006`);
   - los scripts que leen credenciales los corre el usuario;
   - el agente no escribe contraseñas en el navegador.
6. **Credenciales:** no abras `.env*`, `deploy/staging/.env.*` ni los archivos de contraseñas de `T/`. No imprimas contraseñas ni tokens.
7. **Datos personales:** nada de `T/` va a git. Los informes llevan solo conteos y códigos (`DEC-007`).

---

## 1. Decisiones

### 1.1 Respuestas del usuario (2026-12-03)

| # | Decisión | Fuente |
| --- | --- | --- |
| D1 | **El peso de mercancía de los depósitos migrados se trae del legacy** y la facturación lo usa. Es una fase de código, F1 (D7 a D10) | Respuesta «Traer el peso (Recomendado)»; hallazgo 1 del ensayo |
| D2 | **El despliegue espera los datos de Facturación** (D11 y D12).<br>• Nada inventado del ensayo entra a staging.<br>• Los tipos de mercancía que falten los asigna Facturación en pantalla después del despliegue | Respuesta «Esperarlos (Recomendado)» |
| D3 | **La fuente es `backupBodegas.sql`** (junio de 2024), como en el ensayo y en el reinicio de `DEC-043`.<br>• El corte simulado queda en `R − 1`, donde `R` es el día del despliegue (S3 de `DEC-043`).<br>• El corte real con un volcado nuevo queda para producción (pendiente 7 de `D/contexto/estado.md`) | Respuesta «Volcado de junio 2024 (Recomendado)» |
| D4 | **Los PDF salen en V2 en staging:** `LABEL_FORMAT`, `DEPOSIT_PDF_FORMAT` y `DISPATCH_GUIDE_FORMAT` en `V2` (`DEC-060`).<br>• El dominio `sslip.io` sirve para staging.<br>• El dominio definitivo sigue pendiente para producción (pendiente 12) | Respuesta «V2 (Recomendado)» |

### 1.2 Del plan maestro y de decisiones vigentes

| # | Decisión | Fuente |
| --- | --- | --- |
| D5 | **Staging se recrea una vez, con todo integrado:**<br>• base vacía y las 51 migraciones, con el script idempotente de `deploy-staging.sh migrate`;<br>• carga del legacy y datos de arranque.<br>Es la segunda excepción a `DEC-006`. Lo que hicieron los operarios desde el 2026-10-27 se pierde, como aceptó el usuario | Plan maestro §7.1 (M17, M18) y §7.3 |
| D6 | **Respaldos:**<br>• solo el destino Local `local-staging` (`/opt/wms/backups`);<br>• antes de recrear, el respaldo «antes del despliegue final», copiado también al Mac del usuario;<br>• no se crea el destino `s3-externo`;<br>• el bucket lo borra el usuario en la consola (pendiente 13) | `DEC-044`; plan maestro §7.3 paso 1 |
| D13 | **Datos de arranque:**<br>• **prefijos y umbrales de Bodega:** se cargan si el cliente los entrega antes de F4; si no, quedan vacíos y el Admin los pone después, sin bloquear;<br>• **tasa de la semana:** el valor oficial de la semana de `R`. La carga Comercio Exterior o el Admin en pantalla; en los ensayos va la TRM del día;<br>• **montacargas:** las cinco tarifas de `DEC-041` vienen en la semilla;<br>• **valores mínimos de almacenamiento** (Importación, Exportación y Depósito por Inspección): la semilla los deja en $0. El Admin pone los que entregue Facturación en Admin → Servicios → «Almacenamiento en Bodega» antes de abrir a los operarios. Mientras sigan en $0, un depósito sin tarifa factura $0 (`DEC-020`) y, si se aprueba sin corregir la línea, queda fuera de toda cola. Decisión del usuario del 2026-12-07: solo configurarlos, sin cambio de código | Plan maestro §7.3 paso 4; `D/contexto/estado.md` §6 |
| D14 | **Cuentas:**<br>• `admin`;<br>• las cinco `operario.<rol>`, con `T/crear-cuentas-operarios-staging.sh`, que corre el usuario, y cambio de contraseña al entrar;<br>• sin cuentas `qa.*` | `DEC-043` S8 |
| D15 | **La fase 2 de P0 va en este despliegue:** el correo del cambio de peso llega a los Admin activos y no a `NOTIFICATIONS_ADMIN_EMAILS` | `planes/sprint-11/plan-cerrado-correos-notificacion-por-rol-2026-11-05.md`, fase 2 |
| D16 | **La QA del flujo completo en staging** se hace con datos marcados `QA-…`. Al terminar se **restaura el respaldo «listo para operarios»** del paso F4.11, para que lo primero que se escriba sea de los operarios | Plan maestro §7.3 paso 5; `DEC-043` S10 |
| D17 | **`NUXT_PUBLIC_AYUDA_BASE_URL` vacía** en el build del frontend. `/ayuda` avisa que aún no hay videos | `DEC-044` |

### 1.3 Resueltas sin preguntar (`DEC-002`)

| # | Decisión | Por qué |
| --- | --- | --- |
| D7 | **De dónde sale el peso:**<br>• la suma de `pesaje.peso_mercancia` de los pesajes activos del ingreso del depósito, sin contar un pesaje que otro activo reemplazó (`pesaje_origen`);<br>• si da 0 o nada, `ingreso.pesobruto`.<br>Es un valor por depósito, igual en todas sus filas del CSV | Es lo más parecido al peso de mercancía de la v2, que es neto de báscula. Conteo de solo lectura en `legacy-mariadb` sobre los 128 depósitos vivos del v4:<br>• 16 tienen peso de pesajes (507.410 kg);<br>• los 112 restantes solo tienen el bruto del ingreso;<br>• ninguno queda sin peso;<br>• en 4 de los 16, pesajes y bruto difieren más del 5 % |
| D8 | **Dónde se guarda:** un campo nuevo del depósito, `WarehouseStorage.LegacyMerchandiseWeightKg` (decimal, nulo).<br>• Lo llena solo la importación del legacy, al crear el depósito.<br>• Una recarga no lo cambia, como los demás datos de cabecera (idempotencia, L3 de `DEC-043`).<br>• No se usa `WarehouseStorageProduct.GrossDeclaredWeight`, porque Báscula y Bodega lo leen como el peso declarado del documento | `B/Wms.Application/Weighbridge/Common/Services/StorageDocumentCandidateMapper.cs:149`, `B/Wms.Application/Warehouse/Common/Mappers/ReceptionProjection.cs:95` |
| D9 | **Cómo factura:**<br>• El peso del depósito es la suma del de sus entradas no anuladas **más** `LegacyMerchandiseWeightKg`. Así un depósito migrado con un camión nuevo suma los dos.<br>• El prorrateo por saldo (F07 D13, `DEC-093`) y la advertencia de camiones sin peso (`DEC-020`) no cambian. La advertencia cuenta solo entradas, así que un migrado sin entradas no la trae | `B/Wms.Application/Billing/Common/Services/StorageMerchandiseWeight.cs:27`; `StorageBillingService.cs:107` |
| D10 | **El CSV de depósitos lleva una columna 23 opcional, `peso_mercancia`.**<br>• Un CSV de 22 columnas sigue valiendo: queda sin peso, como pasó con `prorroga` (BR-08-003).<br>• Vacío es nulo.<br>• Un número negativo o ilegible es error de fila.<br>• Entra en la cabecera del depósito: si difiere entre sus filas, se rechaza el depósito entero.<br>• El conjunto con esa columna es el **v5**: el v4 más `11_depositos.csv` regenerado. La consulta F6-03 se cambia en su fuente, `D/planes/sprints-anteriores/paridad-legacy/plan-backend-paridad-legacy.md`, y se extrae sin editar con `T/consultas/v4/extraer_del_plan.py`, copiado a `T/consultas/v5/` | `B/Wms.Application/Administration/LegacyImport/Common/LegacyDepositRowParser.cs:44`, `:112`, `:141` |
| D11 | **Lo que entrega Facturación (checkpoint de F3):**<br>• la plantilla de terceros de T-1 bis con los 236 números de documento reales;<br>• la plantilla de acuerdos de T-1 ter revisada, con los porcentajes de las 47 retenciones y lo pendiente de su informe;<br>• si quiere, la propuesta de cliente y tipo de los depósitos corregida.<br>Los archivos van a `T/despliegue-final/` | Informe de T-1 ter, «Lo que completa o confirma Facturación»; hallazgo 3 del ensayo |
| D12 | **Nada inventado llega a staging.** El script de carga se detiene antes de importar si:<br>• un número de documento empieza por `99000` o `99900`, los rangos del ensayo;<br>• una retención no trae porcentaje;<br>• queda una clave `T-…` | D2 |
| D18 | **El ensayo final (F3) se hace en una base aparte, `wms_ensayo_df`,** con su API en 5297. `wms_capacitacion` sigue para la capacitación. Los dos usan los mismos scripts | Ensayo del 2026-12-03 |
| D19 | **`R` es el día de F4, que fija el usuario.** Si F4 no corre el mismo día que F3, se regenera `11_depositos.csv` con el nuevo `R − 1` y se repite F3, que es corto (unos 15 minutos) | `DEC-043` S3 |

### 1.4 Enmienda del 2026-12-08 (`DEC-106`)

El usuario, el 2026-12-08: «Como es un ambiente de pruebas, los números de documento poner unos falsos (simulados), al igual que los porcentajes por el momento»; dio los tres mínimos; «La tasa de la semana, prefijo y umbrales los establezco en la interfaz cuando esté desplegado»; «Desplegar igual, al final entregar un documento con dudas y preguntas que hacer a los operarios»; y, de los videos, «dejar esta opción para staging».

| # | Decisión | Reemplaza |
| --- | --- | --- |
| D20 | **Staging se carga con los datos simulados de Facturación,** los mismos del ensayo y de la capacitación:<br>• los 236 terceros sin número llevan uno inventado en los rangos `99000…` (NIT) y `99900…` (CC);<br>• las 47 retenciones llevan porcentajes de prueba: retención en la fuente 4 %, ReteICA 0,7 % y ReteIVA 15 %;<br>• las plantillas son `T/capacitacion/acuerdos/terceros-capacitacion.xlsx` y `acuerdos-capacitacion.xlsx`.<br>Los datos reales de Facturación llegan antes de producción | D2 (ya no se espera a Facturación) y D11 |
| D21 | **D12 cambia.** La carga ya no se detiene por los rangos `99000` y `99900`, que quedan como marca del dato simulado para reemplazarlo después. Sí se detiene si una retención no trae porcentaje o queda una clave `T-…`: la plantilla estaría incompleta | D12 |
| D22 | **Valores mínimos de almacenamiento por modalidad,** todos con IVA incluido (`IncludesVat = true`):<br>• Importación, $ 257.600;<br>• Exportación, $ 168.000;<br>• Depósito por Inspección, $ 168.000 (D23).<br>Los pone `cargar-despliegue.sh` con `PUT service/{almacenamiento}/minimum-values/{id}`, como Admin → Servicios → «Almacenamiento en Bodega». Solo se usan cuando ninguna tarifa resuelve el depósito (`StorageBillingService.cs:263`). Fuente de los montos: columna «REDONDEADO 2026» de `D/levantamiento_staging/NUEVAS TARIFAS 2026.xlsx` | D13, en los mínimos |
| D23 | **El mínimo «de perecederos» ($ 55.000) es el de la tarifa base de perecederos, no un mínimo por modalidad.** La aplicación no tiene una modalidad de perecederos: la plantilla de acuerdos ya trae, en «Tarifas base», Importación con perecedero «Sí»: «$ 4.700 por tonelada · mín. $ 55.000 + papelería · IVA incluido». El mínimo de Depósito por Inspección sigue a su tarifa base, que es la de exportación ($ 168.000 por vehículo, D49 de la plantilla). *Corrige la primera versión de esta enmienda, que ponía $ 55.000 en Depósito por Inspección.* Va como pregunta para Facturación en el documento de D27 | Resuelta sin preguntar (`DEC-002`) |
| D24 | **Tasa de la semana, prefijos y umbrales de Bodega:** los pone el usuario en pantalla después del despliegue. La carga no los toca | D13, en lo demás; F4.8 en esa parte |
| D25 | **D17 se confirma:** `NUXT_PUBLIC_AYUDA_BASE_URL` vacía y `/ayuda` avisa que aún no hay videos. Los videos están desactualizados y el bucket de videos ya está borrado | — |
| D26 | **F3 se acorta:** la carga en `wms_ensayo_df` con D20 a D22, sus conteos de referencia y la comprobación de los mínimos. La QA en pantalla (QA-DF-04 y QA-DF-06) se hace en F5, sobre staging | F3, paso 3 |
| D27 | **Entregable final:** un documento con dudas y preguntas para hacerles a los operarios, por rol, en `D/planes/sprints-anteriores/migracion-staging/resultados/preguntas-operarios-fase-2-AAAA-MM-DD.md`, escrito en F5. Lleva aparte las preguntas para Facturación que dejan D20 y D23 | — |
| D28 | **F3 se ensaya con `R` = 2026-12-09** (corte el 2026-12-08). F4.1 confirma `R` con el usuario; si cambia, aplica D19 | — |
| D29 | **Cifras de migraciones corregidas.** `develop` tiene 46 (43 en `68e5d9b0`, más `AddWarehouseStorageLegacyMerchandiseWeight`, `StakeholderEmailPhoneDropContacts` y `AddInvoiceGroups` de `DEC-103`); las 50, 51 y 52 de este plan eran un conteo errado. `deploy-staging.sh migrate` compara con el conteo del repo. **`deploy/staging/artifacts/staging.sql` se regenera desde `develop` antes de F4.5:** `migrate` no lo regenera y el que había era del 2026-10-27, con 19 | §4, F4.5 |
| D30 | **Tarifas de 2026, aprobadas por el usuario el 2026-12-08** («Sí, cárgalas»). Ya vienen en la plantilla de acuerdos que carga D20 (`acuerdos-capacitacion.xlsx`), así que la carga no agrega pasos. Solo agrega una verificación de solo lectura al final:<br>• «Precios base»: Báscula $ 26.000, Guía de salida $ 12.000 y Papelería $ 15.000, con IVA incluido al 19 % y vigentes desde el 01/01/2026;<br>• montacargas: tractomula 220.000, doble troque 150.000, sencillo 140.000, turbo 110.000 y guacal o estiba 40.000, netos;<br>• «Tarifas base»: Importación 0,3 % con mínimo 257.600 + papelería; Exportación e Inspección $ 168.000 por vehículo; perecederos $ 4.700 por tonelada con mínimo 55.000; Granos $ 15 por kilo; Tanqueros $ 291.200.<br>Son los valores «REDONDEADO 2026» de `NUEVAS TARIFAS 2026.xlsx`. Las tarifas por cliente de esa hoja ya están en los acuerdos de la plantilla | — |
| D31 | **`R` = 2026-12-08: F4 se corre el mismo día de F3,** a pedido del usuario («¿Se puede desplegar ahorita?», 2026-12-08). El conjunto es `T/csv/v5-df-20261207-apertura-f3/` (corte el 2026-12-07), el de la corrida de referencia de F3, que salió con estado 0; se pasa con `--csv`. Los conteos y montos de F4.10 deben ser idénticos a los de esa corrida, fechas incluidas. **La carga (F4.6 y F4.7) debe terminar antes de las 23:59 de Colombia del 2026-12-08:** si no, se regenera el conjunto para el día siguiente (D19) y F4 sigue ese día | D28 |

---

## 2. Contrato

Sin endpoints nuevos ni cambios de respuesta. El CSV de C-F6-03 (`POST administration/legacy-import/Deposits`) acepta la columna 23 opcional (D10). La documentación de C-F6-03 lo anota en su `<summary>`.

---

## 3. Archivos que se tocan

| Archivo | Fase | Cambio |
| --- | --- | --- |
| `B/Wms.Domain/Entities/Warehouse/WarehouseStorage.cs` (`:71`, `:172`) | F1 | `LegacyMerchandiseWeightKg` y un parámetro opcional en `CreateMigrated`, que valida ≥ 0 |
| `B/Wms.Infrastructure/Persistence/Configurations/Warehouse/WarehouseStorageConfiguration.cs` | F1 | Columna `legacy_merchandise_weight_kg` `numeric(18,3)`, nula |
| `B/Wms.Application/Administration/LegacyImport/Common/LegacyDepositRowParser.cs` (`:15`, `:44`, `:74`) | F1 | `MerchandiseWeightKg` en `LegacyDepositRow` y en `HeaderKey`, y lectura de la columna 23 (D10) |
| `B/Wms.Application/Administration/LegacyImport/Importers/DepositsImporter.cs` (`:253`) | F1 | Pasa el peso a `CreateMigrated` |
| `B/Wms.Application/Billing/Common/Services/StorageMerchandiseWeight.cs` (`:27`) | F1 | `Of(entradas, pesoMigrado)`: suma los dos y devuelve null si el total es 0 (D9) |
| `B/Wms.Application/Billing/Common/Services/StorageBillingService.cs` (`:107`) | F1 | Pasa `storage.LegacyMerchandiseWeightKg` |
| `B/Wms.Infrastructure/Migrations/*AddWarehouseStorageLegacyMerchandiseWeight*` | F1 | Generada con `dotnet ef` |
| `D/planes/sprints-anteriores/paridad-legacy/plan-backend-paridad-legacy.md` (F6-03, consulta de depósitos) | F1 | Columna `peso_mercancia` (D7), al final |
| `D/contexto/decisiones.md` | F1 | `DEC-094`: peso de mercancía de los migrados (D1, D7 a D10) |
| `T/consultas/v5/`, `T/csv/v5/`, `T/despliegue-final/` | F2, F3 | Conjunto v5, scripts del ensayo y archivos de Facturación (fuera de git) |
| `D/planes/sprints-anteriores/migracion-staging/resultados/` | F2 a F5 | Informes por fase: `informe-despliegue-final-fNN-AAAA-MM-DD.md` |
| `D/contexto/estado.md`, `D/planes/README.md`, seguimiento | Todas | Estado |
| `B/deploy/staging/README.md` | F4 | Una nota: el despliegue final y la versión del conjunto |

---

## 4. Esquema y migraciones

**`AddWarehouseStorageLegacyMerchandiseWeight`:**
- agrega la columna nula `legacy_merchandise_weight_kg numeric(18,3)` a `warehouse_storages`;
- no tiene índices ni semillas.

En staging va dentro del script idempotente, con las otras 50.

**`StakeholderEmailPhoneDropContacts`** (nota del 2026-12-03, posterior a este plan; `DEC-097`, plan `planes/sprint-11/plan-cerrado-destinatarios-y-alta-terceros-2026-12-03.md`; en `develop` desde BE `7dbffddf`):
- agrega `email` (150) y `phone_number` (30), nulas, a `stakeholders`;
- **borra la tabla `stakeholder_contacts_info`**, sin pasar sus filas al tercero.

Con ella son 52 migraciones. Antes de aplicarla en una base que ya existe, se cuentan las filas de `stakeholder_contacts_info`; si hay alguna, se pregunta al usuario. En un staging recreado (D5) la tabla nace vacía, y la carga del legacy no la llena: 0 filas en los conteos del v4, en `db_legacy/trabajo/evidencias/v4/local/`. Aun así, antes de recrear staging se cuentan sus filas en la base actual, por si alguien cargó contactos a mano.

---

## 5. Pruebas

| Proyecto | Prueba | Escenario |
| --- | --- | --- |
| `Wms.Tests` | `BT/Billing/StorageMerchandiseWeightTests.cs` | Solo el peso migrado; solo las entradas; los dos se suman; un total de 0 da null; la advertencia solo cuenta entradas |
| `Wms.Tests` | `BT/Administration/LegacyImport/DepositRowParserTests.cs` | Con 22 columnas no hay peso; con 23 sí; vacía es null; negativa o ilegible es error de fila; un peso distinto entre filas del mismo depósito lo rechaza |
| `Wms.IntegrationTests` | `BI/Administration/LegacyMigrationScenario.cs` o una prueba nueva junto a `LegacyDepositsSameNumberTests.cs` | La carga guarda el peso. `open-billing` de un depósito con «Por tonelada o kilo con mínimo» cobra peso × saldo ÷ ingresado × tarifa. Una recarga no cambia el peso |

---

## 6. Casos QA

Se verifican en F2 y F3, sobre el ensayo, y en F5, en staging.

| ID | Caso | Resultado esperado |
| --- | --- | --- |
| QA-DF-01 | Depósito migrado con «Por tonelada o kilo con mínimo» | El primer período cobra el peso migrado prorrateado; no queda en $0 |
| QA-DF-02 | Depósito migrado con «Por umbral de peso» | Compara el umbral con el peso prorrateado (`DEC-093`); no cae al mínimo de la modalidad por falta de peso |
| QA-DF-03 | Depósito migrado con porcentaje del valor | Igual que en el ensayo del 2026-12-03 |
| QA-DF-04 | Ingreso nuevo, de Vigilancia a Báscula, Bodega, Comercio Exterior, salida y factura | El flujo completo funciona, con los PDF en V2 |
| QA-DF-05 | Cambio de peso en Báscula | El correo llega a los Admin activos (D15) |
| QA-DF-06 | Facturación asigna tipo a un depósito sin tipo | Se recalcula el período en Borrador |
| QA-DF-07 | Entrada de cada cuenta `operario.*` | Pide cambiar la contraseña y ve solo su menú |

---

## 7. Transición de datos

Es este plan entero: el §7.3 del plan maestro, con D1 a D19.

---

## 8. Fases

### F1 · Backend: peso de mercancía de los migrados

1. Crear la rama `df/peso-migrados` desde `develop`.
2. Hacer los cambios del §3.
3. Generar y aplicar en local la migración con `dotnet ef`.
4. Escribir las pruebas del §5.
5. Cambiar la consulta F6-03 en el plan de paridad, con D7.
6. Agregar `DEC-094`.

**Compuertas:**
- `dotnet build Wms.sln`;
- `dotnet test Wms.Tests` y `Wms.IntegrationTests`, con las cifras antes y después;
- `has-pending-model-changes` limpio.

**Cierre:** commit y push de la rama, fusión en `develop` con `--no-ff`, push y docs.

**Commits sugeridos:**
- BE: `feat(billing): peso de mercancía de los depósitos migrados del legacy (DEC-094)`;
- fusión: `merge: peso de los migrados en develop (DEC-094, DEC-081)`;
- docs: `docs(migracion): consulta F6-03 con el peso de mercancía y DEC-094`.

### F2 · Local: conjunto v5 y ambiente de capacitación con el peso

1. Extraer las consultas sin editar a `T/consultas/v5/`.
2. Exportar `11_depositos.csv` con `T/consultas/exportar.py` y aplicar el corte con `aplicar_d2.py`.
3. Comprobar los hashes de los otros 11 archivos contra el v4 y escribir `sha256-csv-v5.txt`.
4. Recrear `wms_capacitacion` con `dotnet ef` y correr `T/capacitacion/herramienta/preparar-capacitacion.sh` con el v5.

**Criterio de salida:**
- conteos iguales al ensayo del 2026-12-03;
- los 128 depósitos con peso;
- QA-DF-01 a 03 en PASA;
- ningún período por peso en $0;
- nuevo respaldo del ambiente de capacitación.

**Informe:** `informe-despliegue-final-f2-…`.

### F3 · Local: ensayo final con los datos de Facturación

**Empieza** el 2026-12-08, con la enmienda del §1.4 (D20 a D28).

1. Escribir `T/despliegue-final/cargar-despliegue.sh`. Usa los scripts del ensayo, más la comprobación de D21 y los mínimos de D22, y toma como argumentos la URL del API y el archivo de credencial. No carga la tasa de la semana (D24).
2. Regenerar `11_depositos.csv` del v5 con el corte en `R − 1` (D28) desde `bodegas_junio2024` y correr la carga sobre `wms_ensayo_df` recién recreada (D18).
3. ~~Hacer en pantalla la QA-DF-04, los PDF en V2 y la QA-DF-06.~~ Pasa a F5 (D26).

**Criterio de salida:**
- las importaciones sin errores;
- `open-billing` sin «Failed»;
- D21 sin hallazgos;
- los tres mínimos de D22 en la base, con IVA incluido;
- las tarifas de 2026 de D30.

**Conteos de referencia** para F4: por entidad, terceros, acuerdos, períodos por origen y fórmula, y el total del primer período.

**Informe:** `informe-despliegue-final-f3-…`.

### F4 · Staging: despliegue, recreación y carga

Cada paso lleva el «sí» del usuario. El usuario fija la ventana del día `R` (D19).

| # | Paso | Detalle |
| --- | --- | --- |
| 1 | Inventario de solo lectura | Contenedores, migraciones (19), volúmenes, disco y destinos de respaldo |
| 2 | Respaldo «antes del despliegue final» | `POST administration/backups/run` en `local-staging`, en `Succeeded`, y copia al Mac del usuario (D6) |
| 3 | Mostrar lo que se pierde | Conteos de depósitos, facturas, operaciones y usuarios. **El «sí» de este paso autoriza el 4 y el 5** |
| 4 | Código | `deploy-staging.sh backend`, `frontend` (con `NUXT_PUBLIC_AYUDA_BASE_URL` vacía, D17) y `config` |
| 5 | Recrear la base | `docker compose down` sin `-v`; borrar el volumen `pgdata`; apartar `/opt/wms/data/uploads` a `uploads-antes-despliegue-final-AAAAMMDD`; `dbup`; `migrate` (46 migraciones, con `staging.sql` regenerado desde `develop`, D29); `up`. Se verifican el historial, los roles y el Admin. El usuario entra como Admin y cambia su contraseña |
| 6 | Legacy v5 | El usuario corre `cargar-legacy.sh` contra staging. Los conteos deben ser **idénticos** a F3 |
| 7 | Terceros, modelos, acuerdos, depósitos y apertura | El usuario corre `cargar-despliegue.sh`. Los conteos y totales deben ser **idénticos** a F3 |
| 8 | Datos de arranque | `V2` en los tres parámetros (D4) y destino de respaldo `local-staging` solo (D6). Los mínimos ya los puso el paso 7 (D22). La tasa de la semana, los prefijos y los umbrales los pone el usuario en pantalla (D24) |
| 9 | Cuentas | El usuario corre `crear-cuentas-operarios-staging.sh` (D14) |
| 10 | Verificación de solo lectura | `smoke`; conteos en pantalla con la sesión del Admin |
| 11 | Respaldo «listo para operarios fase 2» | Una corrida en `Succeeded`. Es el punto de vuelta de D16 |

**Informe:** `informe-despliegue-final-f4-…`, con los respaldos, la comparación con F3 y la verificación.

### F5 · Staging: QA, restauración y apertura

1. **QA en pantalla** con datos `QA-…`: QA-DF-01 a 07. QA-DF-05 cubre la fase 2 de P0.
2. **Restaurar el respaldo del paso F4.11** (D16), con su «sí», y comprobar que los conteos vuelven a los de F4.10.
3. **Apertura:**
   - `planes/sprints-anteriores/migracion-staging/resultados/guia-pruebas-operarios.md` actualizada para la fase 2: cuentas sin contraseñas, avisos y PRF-002 con un camión del operario;
   - una nota para los operarios con lo que cambió. Para Facturación incluye el depósito migrado con tarifa «Por vehículo»: no tiene vehículos y factura el mínimo de Importación, $ 257.600 con IVA incluido, con la advertencia en la línea; Facturación la corrige a mano en cada período si no corresponde (decisión del usuario del 2026-12-03; informe de F2, hallazgo 1; informe de F3, hallazgo 3);
   - la lista de videos y manuales desactualizados;
   - el documento de dudas y preguntas para los operarios (D27).
4. **Cierre:**
   - `D/contexto/estado.md`: §3, y los pendientes 8, 8c y 13 en lo que toque;
   - el plan de P0 con su fase 2 hecha;
   - la matriz con DF «En staging»;
   - `D/planes/README.md`.

PRF-002 (pendiente 1) lo mide un operario después, con el build desplegado.

---

## 9. Riesgos

| # | Riesgo | Mitigación |
| --- | --- | --- |
| R1 | El bruto del ingreso trae el peso del camión o el empaque, y cobra de más | Es el dato que el legacy guardaba del documento. F2 compara los 16 depósitos que tienen los dos datos. Si Facturación ve una diferencia material, se corrige el peso con una recarga en local antes de F4 |
| R2 | Facturación tarda y `R` se mueve | F3 y la regeneración del corte son cortas (D19). Mientras tanto, la capacitación sigue en local |
| R3 | La restauración de F5 falla | El respaldo del paso F4.11 se prueba antes: se restaura en local y se cuentan sus filas. Si falla en staging, se repiten los pasos 5 a 11 de F4 con los mismos scripts |
| R4 | Un dato inventado del ensayo llega a staging | D12 detiene la carga |
| R5 | Se pierde la contraseña del Admin recién creado | El usuario la cambia en pantalla. Los scripts no cambian contraseñas en staging |
| R6 | Variables del servidor desactualizadas | Desde `aa69633` solo cambiaron ejemplos de `.env.staging.example` y `appsettings.json` (sale `DianTrm`, entra `WarehouseAlerts`, con valor por omisión). El paso F4.1 lo revisa sin mostrar valores |

---

## 10. Fuera de alcance

- El corte real con un volcado nuevo y la congelación de operaciones (pendiente 7), que quedan para producción.
- Mostrar el peso migrado en el resumen del depósito o en el kardex: solo lo usa la facturación.
- El dominio definitivo, el bucket de respaldo de producción y la baja del ambiente Azure (pendientes 9 y 12).
- Regrabar los videos.

---

## 11. Cómo se ejecuta

Sin prompts aparte. El usuario pide cada fase en la sesión («Sigue con F1», …) y el agente sigue §0 y la sección de la fase.

---

## 12. Estado

| Fase | Estado | Commits |
| --- | --- | --- |
| F1 | Cerrada el 2026-12-03. `Wms.Tests` 3.467 → 3.482; `Wms.IntegrationTests` 1.180/1.181 → 1.181/1.182 (la falla es `ExchangeRate_List_SortsByToDate`, que depende del orden y pasa sola). Consulta F6-03 probada en el volcado: 133 filas, 128 depósitos con peso (4.179.420 kg), las 22 primeras columnas iguales al v4 | BE `7f8648da`, fusión `b1559357` |
| F2 | Cerrada el 2026-12-03. v5 desde `bodegas_junio2024` (el volcado restaurado: la base `bodegas` local ya no es el volcado); 128 de 128 depósitos con peso; QA-DF-01 y 03 PASA; QA-DF-02 no aplica (ningún depósito con «Por umbral de peso»); almacenamiento de los primeros períodos $ 44.895.982,23 → $ 53.697.712,74. Informe: `D/planes/sprints-anteriores/migracion-staging/resultados/informe-despliegue-final-f2-2026-12-03.md` | docs |
| F3 | **Cerrada el 2026-12-08: PASA.** `wms_ensayo_df` (46 migraciones) cargada con `T/despliegue-final/cargar-despliegue.sh`: legacy idéntico a F2, 260 terceros y 659 filas de acuerdos sin errores, D21 sin hallazgos, mínimos de D22 y tarifas de 2026 de D30 verificados, 128 períodos «Opened» y ninguno en $0. Primer período de almacenamiento: $ 53.914.183,33. Hallazgos: `open-billing` solo abre el día `R`, así que el script se corre ese día (sale con 5 si no); el migrado «Por vehículo» ahora factura el mínimo de Importación ($ 257.600); F4.6 y F4.7 van en un solo comando. Informe: `D/planes/sprints-anteriores/migracion-staging/resultados/informe-despliegue-final-f3-2026-12-08.md` | docs |
| F4 | **Cerrada el 2026-12-08.** Staging recreado con BE `67c572f2` (46 migraciones) y FE `47f86ad`, con la ayuda vacía; carga de `cargar-despliegue.sh` en «Listo: estado 0» a las 18:31 (conjunto `v5-df-20261207-apertura-f3`, D31); `conteos-referencia.sql` idéntico a F3 (55 de 55 líneas, fechas incluidas); 128 períodos abiertos desde el 2026-12-08 y 128 facturas en Borrador por $ 66.062.877,83; PDF en `V2` y solo `local-staging`. Cuentas `admin` y las 5 `operario.*`, creadas por el usuario en el portal, sin cambio de contraseña pendiente («Así están bien»); `operario.bascula` y `operario.comext` tienen varios roles. Respaldos: «antes del despliegue final» `f7822513` y **«listo para operarios fase 2» `e69a583e`** (punto de vuelta de F5). Informe: `D/planes/sprints-anteriores/migracion-staging/resultados/informe-despliegue-final-f4-2026-12-08.md` | BE `28ebd54e` (runbook), docs |
| F5 | **Cerrada el 2026-12-09, con un pendiente del usuario.** Paso 0: staging igual a `e69a583e` salvo la migración 47 (`AddWeeklyRateAutoFetch`, BE `f1b9f98e`, FE `2c007c1`), la tasa de prueba de $ 3.500 y una notificación; punto de vuelta `e69a583e` + `migrate` (opción a). QA en pantalla con datos `QA-…`: QA-DF-01 PASA (23 períodos con mínimo, ninguno en $0), QA-DF-02 no aplica, QA-DF-03 PASA (104 períodos, $ 44.387.578,84), QA-DF-04 PASA (2026BA00001 de Vigilancia a factura `QA-DF-FE-0001`; etiqueta, PDF del depósito y guía en `V2`), QA-DF-05 PASA (el correo llegó; fase 2 de P0), QA-DF-06 PASA (2023BA00001: período en Borrador por $ 272.600; 106 → 105), 2024BA00091 con «Valor mínimo» $ 257.600 y la advertencia; QA-DF-07 PASA con `operario.bascula` (sin cambio de contraseña; menú Vigilancia y Báscula) y los roles de las 5 cuentas comprobados en la base; **las otras cuatro cuentas, en pantalla, quedan del usuario**. Restauración de `e69a583e` + `migrate` (47): conteos iguales a F4.10 salvo `users` 1 → 6 y `weekly_exchange_rates` 0 → 1, creados en F4.11; smoke en verde. Apertura: guía para la fase 2, `D/manuales/nota-operarios-fase-2-2026-12-09.md`, `D/archivo/videos/videos-desactualizados-fase-2-2026-12-09.md` y `D/planes/sprints-anteriores/migracion-staging/resultados/preguntas-operarios-fase-2-2026-12-09.md` (D27). Hallazgo: QA-DF-07 del §6 esperaba el cambio de contraseña, que F4 dejó sin pedir. Informe: `D/planes/sprints-anteriores/migracion-staging/resultados/informe-despliegue-final-f5-2026-12-09.md` | docs |
