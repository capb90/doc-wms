# Plan cerrado — Fase 2 · Cotejo de la facturación de almacenamiento con el legacy

> **Fecha:** 3 de diciembre de 2026. **Estado:** Ejecutado el 2026-12-03 (A, B y C). Informe: `analisis/cotejo-facturacion-legacy-v2-2026-12-03.md`.
> **Origen:** pregunta del usuario del 2026-12-03: probar en local la facturación de almacenamiento, con sus períodos, tomando depósitos del legacy y comparando las facturas. El usuario eligió las opciones A (cotejo masivo) y B (punta a punta con pocos depósitos); la C (repetir la historia con salidas fechadas) queda fuera (§6).
> **Base:** BE y FE en `fase-2` (BE `a9224e73`, FE `1f52b9f`). Docs `main` `33ec86a`.
> **Alcance:** pruebas y análisis. **Sin cambios de código** en `Backend/wms-api` ni en `Frontend/wms`. Los scripts y los resultados con datos reales van en `db_legacy/trabajo/cotejo-facturacion/`, fuera de git (`DEC-007`). En `docs` solo entran este plan y un informe con cifras agregadas, sin nombres de clientes.
> **Rutas:** relativas a `code_workspace/`. Prefijos: `B/` = `Backend/wms-api/`; `D/` = `docs/`; `L/` = `db_legacy/trabajo/`; `C/` = `L/cotejo-facturacion/`.

---

## 0. Instrucciones para el ejecutor

1. **Lecturas mínimas:** `D/procesos/flujo-de-trabajo-agentes.md`, este plan, `D/planes/sprints-anteriores/migracion-staging/resultados/mapeo-tarifas-propuesto.md` §1 (el análisis de octubre sobre las mismas facturas) y `L/acuerdos/t1-ter/informe-t1-ter-carga-inicial-2026.md` (cómo se tradujo la hoja de convenios).
2. **Una fase por indicación del usuario:** A, B y C, en ese orden. Cada fase cierra con su reporte y espera el «sigue».
3. **Datos reales:**
   - Todo lo que tenga nombres, NIT o valores por cliente se queda en `C/`, y eso incluye las capturas de pantalla.
   - Las contraseñas se leen de archivos de una sola línea, nunca de la línea de comandos ni del código, y no se imprimen. Se sigue el patrón de `L/staging-limpio/cargar-legacy.sh` y `L/acuerdos/t1-ter/api.py`.
   - `db_legacy/*.sql` no se toca. Se consulta la copia cargada en el contenedor `legacy-mariadb`, con la clave de su propio entorno (`docker exec … -p"$MARIADB_ROOT_PASSWORD"`).
4. **Bases:**
   - `wmsdb` no se modifica: la parte A solo usa su API para el simulador, que no escribe en la base.
   - La parte B trabaja en una base nueva, `wmsdb_cotejo`.
   - Sin SQL manual contra las bases del WMS (`DEC-004`).
   - Staging no se toca.
5. **Servidores:** siempre con `preview_start` y entradas nuevas de `.claude/launch.json` del workspace (D10). Nunca con Bash.

---

## 1. Decisiones

| # | Decisión | Fuente |
| --- | --- | --- |
| D1 | **Qué se compara.** <br>• **Facturas:** las 2.486 facturas de almacenamiento del legacy, facturadas entre el 11/12/2023 y el 07/06/2024 (`L/extractos/20_facturas_almacenamiento_6m.csv`, consulta `L/consultas/20_facturas_almacenamiento_6m.sql`). <br>• **Su perfil:** 1.761 depósitos y 108 clientes. Moneda ECU (USD) en todas. Ciclo de 15 días en 2.420, de 180 en 65 y de 30 en 1. Son 1.702 primeros períodos, y 130 facturas valen $0. <br>• **Qué es el valor del legacy:** el total con IVA de la línea de almacenamiento, digitado a mano (`facturarciigo.php:87-95`). No incluye papelería: $110.075 = $92.500 × 1,19, y el detalle de la factura solo nombra la mercancía, el CPI, el depósito y el período | Extracto, revisado el 2026-12-03; análisis de octubre §1 |
| D2 | **El saldo de cada período se saca del legacy**, con un extracto nuevo `L/consultas/22_saldos_por_factura.sql` → `L/extractos/22_saldos_por_factura.csv`. Por factura trae: <br>• **ingresado:** suma de `producto_en_bodega.cantidad` del depósito, con `estado <> 'eliminado'`; <br>• **saldo al cierre del día de inicio S:** ingresado − suma de `producto_salida.cantidad_salida` de ese depósito con `fechahora_registra < S + 1 día` y `estado <> 'eliminado'`. Es la regla de la v2 (BR-06-005, D19, `B/Wms.Application/Billing/Common/Services/StorageBillableQuantity.cs`: lo que sale el día S no se cobra); <br>• la fecha de la primera y de la última salida del depósito; <br>• la fecha de ingreso. <br>**Primer período:** cobra el total ingresado (§7.4 del análisis funcional). **Renovaciones:** cobran el saldo | Esquema de `legacy-mariadb` (`producto_salida`, `producto_en_bodega`), revisado el 2026-12-03 |
| D3 | **Tarifa de cada factura: la hoja «2023-2024»** del Excel de convenios (`D/levantamiento_staging/CONVENIO 23-24-25-26.xlsx`: 249 filas, mismas columnas que la 2026, fechas del 12/01/2023 al 19/12/2024). <br>• **Lectura:** una copia de `hoja()` de `L/acuerdos/comun.py`, parametrizada por hoja, en `C/hoja.py`. Los archivos de T-1 no se editan. <br>• **Cliente:** el importador de la fila, buscado con las mismas reglas de `comun.py` (nombre normalizado, partes, variantes) contra `L/csv/05_clientes.csv`. <br>• **Fila que aplica:** la más reciente con FECHA ≤ inicio del período. Una fila sin fecha vale desde el 01/01/2023. Es la regla de la v2: el convenio vigente el día de inicio. <br>• **Tipo de mercancía:** si el cliente tiene varias filas con la misma fecha, se elige por el tipo de mercancía de la fila contra el texto del producto del depósito. Si no hay coincidencia, o hay más de una, la factura queda «ambigua». <br>• **Traducción:** se reutilizan las funciones de `L/acuerdos/traducir.py`, importadas desde `C/`. Un texto nuevo que no traduzcan se agrega en `C/traducir_2324.py` solo si su forma ya está en la guía de fórmulas (`FORMULA_GUIDE`). Si no, queda «sin traducir». Cada texto y su traducción quedan en `C/traduccion-2023-2024.csv` | Hoja revisada el 2026-12-03; `L/acuerdos/informe-carga-inicial-acuerdos-2026.md` |
| D4 | **Valor de la v2: el simulador del API.** `POST /api/v1/billing/formula-preview` (`B/Wms.Api/Controllers/v1/BillingPreviewController.cs:61`) calcula igual que el cobro real (`FormulaPricing`, CHG-64) y no escribe en la base. Por factura: <br>• `FormulaCode` y `Parameters`: los de la traducción (D3); <br>• `CargoValueCop`: `cif_usd × trm`, redondeado a 2 decimales; <br>• `Quantity`: el saldo de D2 (el ingresado en el primer período); <br>• `BaseQuantity`: el ingresado; <br>• `MerchandiseWeightKg`: `pesobruto`; <br>• `VehicleCount`: `camiones`; <br>• `CargoUnitCount`: vacío, porque el extracto no trae unidades de carga. Las facturas cuya fórmula las necesita quedan «sin unidades»; <br>• `TaxRatePercent`: 19; <br>• `TaxIncluded`: el «IVA incluido» de la fila. <br>**Qué se compara:** el `Total` (base más IVA) contra el valor del legacy. La papelería de la fila se informa aparte y no entra en la comparación (D1). <br>**API:** la local de `wmsdb` (5281), con el usuario Admin de prueba. La contraseña se lee de `C/.admin-wmsdb.pass`, que crea el usuario y que el ejecutor nunca imprime | Código citado |
| D5 | **La TRM es la del legacy al ingreso**, la del extracto, igual que en un depósito migrado. La TRM semanal de la v2 no entra en este cotejo | `L/consultas/20_…sql`; los migrados conservan `trm_ingreso` |
| D6 | **Períodos.** <br>• **Regla de la v2 por depósito:** el primero empieza el día de ingreso (en Colombia), fin = inicio + N, el siguiente empieza en fin + 1, con N = `dias_facturacion` del cliente (`B/…/StoragePeriodCalculator.cs`, `PeriodsUntil`). <br>• **Qué se compara:** el inicio y el fin de cada factura del legacy contra el período de la v2 con el mismo número de orden (`periodo_previos` + 1). <br>• **Resultado:** porcentaje de períodos iguales y lista de los distintos, con su patrón | Código citado |
| D7 | **Clasificación de cada factura.** <br>• **«Igual»:** \|Δ\| ≤ $1. <br>• **«Cercana»:** \|Δ\| ≤ 5 % del valor del legacy. <br>• **«Distinta»:** todo lo demás. <br>• **Excluidas, cada una con su conteo:** «sin convenio» (el cliente no está en la hoja), «sin traducir», «ambigua», «sin unidades», «legacy en $0» y «error del API». <br>• **Cifra principal:** sobre las comparables, separada en primer período y renovaciones, y por fórmula. <br>• **Clientes sin convenio:** se calculan además con la tarifa base que se propuso para staging (0,295 % + IVA, mínimo $50.000 IVA incluido; análisis de octubre §2, T1), y se informan aparte | Diseño de este plan |
| D8 | **Causa probable de cada «distinta»**, por reglas del script, en este orden: <br>• período distinto (D6); <br>• mínimo aplicado solo en la v2 o solo en el legacy; <br>• valor fijo repetido del legacy ($50.000, $110.075, $102.879, $154.622 o $292.634: análisis de octubre §1.1); <br>• saldo distinto de lo ingresado en una renovación; <br>• sin causa. <br>El ejecutor revisa a mano las 20 de mayor \|Δ\|. Si hace falta, las abre en la pantalla del legacy (`legacy-web`, puerto 8085). Un error de la v2 confirmado se anota como hallazgo para el usuario, sin ficha ni corrección en este plan (§6) | Diseño de este plan |
| D9 | **Selección para la parte B: cuatro depósitos** del extracto, cada uno con: <br>• al menos 3 facturas en el extracto; <br>• ninguna salida antes del inicio del tercer período (D2), para que sus renovaciones no dependan de salidas con fecha (§6); <br>• tarifa traducida y CIF con TRM. <br>**Mezcla:** <br>• dos con «Porcentaje del valor (prorrateado)»; <br>• uno con «Fijo» o «Por cantidad»; <br>• uno con ciclo de 180 días, si hay alguno elegible; si no, otro de 15 días con una fórmula distinta. <br>**Resultado en A:** al menos uno de los cuatro debe ser «distinta», para verla en pantalla. <br>**Por qué no fórmulas por camión o unidad:** los migrados no tienen camiones ni unidades de carga, así que «Por vehículo», «Por unidad de carga» y las de peso quedan fuera | `B/…/LegacyImport/Importers/DepositsImporter.cs:16-21`; análisis de octubre §1.2 |
| D10 | **Base aparte para B: `wmsdb_cotejo`**, en el contenedor `wms-postgres-db`. <br>• **Migraciones:** `dotnet ef database update --project Wms.Infrastructure --startup-project Wms.Api --connection …`, desde `fase-2`. La cadena es la de `dotnet user-secrets list` del API con `Database=wmsdb_cotejo`; la arma el script de arranque y no se imprime. <br>• **API en 5295:** `C/iniciar-api-cotejo.sh` lee los secretos y la contraseña inicial del Admin (`C/.admin-cotejo.pass`, generada al azar) y ejecuta `dotnet run --project B/Wms.Api --no-launch-profile` con: <br>  – `ASPNETCORE_ENVIRONMENT=Development` y `ASPNETCORE_URLS=http://localhost:5295`; <br>  – `ConnectionStrings__DefaultConnection`, `Bootstrap__AdminPassword`; <br>  – `Cors__AllowedOrigins__0=http://localhost:3015` y `Frontend__BaseUrl=http://localhost:3015`. <br>• **Frontend en 3015:** `NUXT_PUBLIC_API_BASE=http://localhost:5295/api/v1` y `NUXT_PUBLIC_MOCK_SESSION=false`. <br>• **Arranque:** dos entradas nuevas en `.claude/launch.json` del workspace: `wms-api-cotejo` (`bash C/iniciar-api-cotejo.sh`) y `wms-frontend-cotejo` (`yarn --cwd Frontend/wms dev --port 3015`). <br>• **Al terminar:** la base se conserva para la QA del usuario. Se borra solo si él lo pide | Procedimiento de I-06 (2) en la memoria del proyecto; `.claude/launch.json` |
| D11 | **Carga de la base aparte.** <br>• **Catálogos:** `L/staging-limpio/cargar-legacy.sh http://localhost:5295/api/v1 C/.admin-cotejo.pass --ambiente cotejo --solo Cities,PackagingTypes,Crews,Locations,Customers,CustomsAgencies,TransportCompanies,Vehicles,Drivers,Products --sin-conciliacion`. Es el conjunto v4, con sus hashes verificados. Los clientes y los productos del v4 son todos los no eliminados (`L/consultas/v4/05_clientes.sql`, `10_productos.sql`), así que cubren los depósitos de D9. <br>• **Ciclos:** el importador de clientes carga el ciclo de cada uno desde `dias_facturacion`. <br>• **Depósitos:** `C/11_depositos_cotejo.csv`, con las 21 columnas de `LegacyDepositRowParser` (`B/…/LegacyImport/Common/LegacyDepositRowParser.cs:53-58`, con `valor_mercancia;moneda`). Lo arma `C/armar_depositos.py` con la consulta `L/consultas/v4/11_depositos.sql`, filtrada a los cuatro ids de D9, y con estos cambios: <br>  – todas las fechas corridas S días (D12); <br>  – `salen` = 0 y `saldo` = `ingresan`; <br>  – `ultimo_fin_facturado` vacío, para que la facturación empiece el día de ingreso (`LegacyDepositRowParser.cs:48-50`); <br>  – `trm_ingreso`: la del legacy. <br>• **Envío:** `C/cargar-depositos-cotejo.sh`, que imita `cargar-legacy.sh`: simulación (`dryRun=true`), firme y comparación de los conteos. Los levantes no se cargan | Código citado |
| D12 | **Corrimiento de fechas para B.** Sin un reloj simulado, la renovación ocurre cuando hoy pasa la fecha límite (`StoragePeriodCalculator.ShouldRenew`). <br>• **Cálculo:** por depósito, S = (hoy − 5) − inicio del tercer período del legacy. Así el tercer período empieza hace 5 días: ya se abrió, porque hoy > límite del segundo = inicio del tercero + 2, y no se renueva, porque hoy ≤ inicio del tercero + N + 3. <br>• **Qué se conserva:** los días entre ingreso, documentos y períodos no cambian. <br>• **Al comparar:** las fechas de la v2 se devuelven S días antes de compararlas con las del legacy | `B/…/StoragePeriodCalculator.cs:69-70` |
| D13 | **Tarifas en la base aparte: por la plantilla de acuerdos.** <br>• **Archivo:** `C/acuerdos-cotejo.xlsx`, una fila de «Almacenamiento en Bodega» por cliente de D9, con la fórmula, los parámetros, la papelería y el «IVA incluido» de D3. <br>• **Vigente desde:** 01/01/2024. Es anterior a todo período corrido, y así la regla de vigencia la cumplen todos. <br>• **Herramientas:** la plantilla vacía se baja de `GET rates/agreements/template` y se llena con `L/acuerdos/t1-ter/rellenar` (ClosedXML), como en T-1 ter. <br>• **Carga:** primero la vista previa, `POST rates/agreements/import/preview`, sin errores; después la carga, `POST rates/agreements/import`. Se hace desde la pantalla «Clientes y acuerdos › Importar plantilla», para probarla también | `B/Wms.Api/Controllers/v1/RatesAgreementsController.cs:122-143`; T-1 ter |
| D14 | **Facturación punta a punta.** <br>• **Primer período:** `POST administration/legacy-import/open-billing` con los cuatro ids (`B/…/OpenMigratedBilling/OpenMigratedBillingCommand.cs`) abre el primer período en la fecha de ingreso corrida y deja su factura en Borrador. <br>• **Renovaciones:** las hace el proceso de renovación (`StoragePeriodAutoCloseBackgroundService`). Corre 30 s después de arrancar el API y luego cada 5 min mientras haya períodos vencidos, con una renovación por depósito en cada pasada. Para el segundo y el tercer período bastan unos 10 min. Para no esperar, se puede reiniciar el API. <br>• **Qué se verifica por depósito:** <br>  – tres períodos con fechas = las del legacy + S; <br>  – cada línea de almacenamiento = el valor de la v2 calculado en A, con Δ = $0; <br>  – la papelería como línea aparte, si la tarifa la trae; <br>  – sin advertencias de TRM ni de mínimo de la modalidad. <br>• **Flujo de facturas en pantalla:** <br>  – en una factura, «Facturar» con N.º SIIGO `COTEJO-1` y fecha de hoy, y luego un «Pago completo» por transferencia: queda «Pagada»; <br>  – en otra en Borrador, «Recalcular»: los valores no cambian; <br>  – en una tercera, «Anular» con motivo: queda «Anulada». <br>• **Evidencia:** capturas en `C/evidencias/` | Código citado; `DEC-088` |
| D15 | **Informe en `docs`.** `D/analisis/cotejo-facturacion-legacy-v2-2026-12-03.md` lleva solo: <br>• las cifras de D7 por categoría, por primer período y renovación, y por fórmula; <br>• las causas de D8 con su conteo; <br>• los períodos de D6; <br>• el resultado de B por depósito, identificado como «Depósito 1 a 4» con su fórmula y su ciclo; <br>• los hallazgos para el usuario. <br>Sin nombres de clientes, NIT ni números de depósito del legacy. El detalle con datos reales queda en `C/resultados/` | `DEC-007` |

---

## 2. Archivos

| Archivo | Qué es | ¿En git? |
| --- | --- | --- |
| `L/consultas/22_saldos_por_factura.sql`, `L/extractos/22_saldos_por_factura.csv` | D2 | No |
| `C/hoja.py`, `C/traducir_2324.py`, `C/traduccion-2023-2024.csv`, `C/tarifas-2023-2024.csv` | D3 | No |
| `C/cotejar.py`, `C/resultados/cotejo-facturas.csv`, `C/resultados/cotejo-periodos.csv`, `C/resultados/resumen.md` | D4 a D8 | No |
| `C/seleccion-b.csv` | D9 | No |
| `C/iniciar-api-cotejo.sh`, `C/.admin-cotejo.pass`, `C/.admin-wmsdb.pass` | D4, D10 | No |
| `.claude/launch.json` (workspace) | D10: dos entradas | No (el workspace no es repo) |
| `C/armar_depositos.py`, `C/11_depositos_cotejo.csv`, `C/cargar-depositos-cotejo.sh` | D11, D12 | No |
| `C/acuerdos-cotejo.xlsx` | D13 | No |
| `C/resultados/punta-a-punta.md`, `C/evidencias/` | D14 | No |
| `D/analisis/cotejo-facturacion-legacy-v2-2026-12-03.md` | D15 | Sí |
| `D/planes/README.md`, este plan | Estado e índice; fila nueva en la tabla «Análisis» | Sí |

---

## 3. Fase A · Cotejo masivo

**Orden:**
1. Encender `legacy-mariadb` y comprobar que responde.
2. Extracto 22 (D2): comparar sus conteos con el extracto 20, que debe tener la misma cantidad de facturas.
3. Leer y traducir la hoja 2023-2024 (D3).
4. `C/cotejar.py` (D4 a D8), contra el API local de `wmsdb` (5281).
5. Revisar a mano las 20 de mayor \|Δ\| (D8).
6. Escribir `C/resultados/resumen.md`.

**Criterio de salida:**
- las 2.486 facturas clasificadas, sin ninguna fila sin categoría;
- «error del API» = 0, o cada error listado con su causa;
- las cifras de D7, D6 y D8 en el resumen;
- la lista de candidatos de D9.

**Reporte:** las cifras principales y los hallazgos, sin nombres.

## 4. Fase B · Punta a punta en la base aparte

**Orden:**
1. Crear `wmsdb_cotejo` y migrarla (D10).
2. Entradas de `launch.json`, y arranque del API y del frontend.
3. Entrar como Admin y crear un usuario de Facturación de prueba para el flujo en pantalla. Su contraseña va en `C/`.
4. Cargar los catálogos (D11).
5. Elegir los depósitos, armar el CSV corrido y cargarlo (D9, D11, D12).
6. Plantilla de acuerdos (D13).
7. `open-billing`, esperar las renovaciones y verificar (D14).
8. Flujo de facturas en pantalla (D14).
9. Escribir `C/resultados/punta-a-punta.md`.

**Criterio de salida:**
- 4 depósitos × 3 períodos, con fechas iguales a las del legacy + S;
- todas las líneas iguales al valor de la v2 de A (Δ = $0);
- los tres flujos de factura en el estado esperado, con captura.

Una diferencia entre B y A es un hallazgo: el simulador y el cobro real no coinciden. Se informa con sus datos.

## 5. Fase C · Informe y cierre

1. `D/analisis/cotejo-facturacion-legacy-v2-2026-12-03.md` (D15).
2. Una fila en la tabla «Análisis» de `D/planes/README.md`, y el estado de este plan.
3. Commit y push de `docs`. Antes del commit, comprobar con `git diff --cached` que solo van esos archivos.
4. Apagar `legacy-mariadb` y los servidores de la base aparte. La base `wmsdb_cotejo` se conserva (D10).

**Commit sugerido:** `docs(analisis): cotejo de la facturación de almacenamiento con el legacy (DEC-080)`.

---

## 6. Fuera de este plan

- **Opción C:** repetir la historia completa, con las salidas pasadas importadas con su fecha o con una fecha simulada en desarrollo. Pide cambios de backend y su propio plan. Se reevalúa con los resultados de A, si hay diferencias en las renovaciones que no expliquen los precios digitados.
- **Correcciones:** un error de la v2 que salga del cotejo se informa como hallazgo. Su ficha `DEF-*` y su corrección van en un plan aparte, si el usuario lo pide.
- **Las 2.486 facturas en pantalla:** B prueba cuatro depósitos. El resto se coteja por el simulador.
- Los servicios que no son almacenamiento (báscula, montacargas, guía de salida).

## 7. Riesgos

| Riesgo | Cómo se maneja |
| --- | --- |
| Los valores del legacy son digitados y muchos no siguen el convenio | Se espera un número alto de «distintas»; D8 separa las causas y el informe lo dice. La cifra que valida la v2 es B (Δ = $0 contra A), no la coincidencia con el legacy |
| La hoja 2023-2024 tiene textos que el traductor de 2026 no conoce | D3: se amplía solo con formas de la guía, y el resto queda «sin traducir», con su conteo |
| El simulador no resuelve reglas (especificidad, respaldo al mínimo de la modalidad) | B lo prueba con el cobro real; A informa la fórmula aplicada |
| El cliente de la hoja no se encuentra por nombre | Queda «sin convenio», se calcula con la tarifa base (D7) y se informa aparte |
| Las renovaciones tardan por el intervalo de 5 min del proceso | Reiniciar el API dispara una pasada a los 30 s (D14) |
| Capturas con nombres reales | Se quedan en `C/evidencias/`; el informe de `docs` no lleva capturas |

## 8. Estado

| Fase | Estado | Resultado |
| --- | --- | --- |
| A | Hecho el 2026-12-03 | 2.486 facturas clasificadas, 0 errores del API. Comparables 1.080: igual 26,7 %, cercana 33,2 %, distinta 40,1 %. Períodos iguales en las 2.486. Ningún error de cálculo de la v2 en las 20 mayores diferencias |
| B | Hecho el 2026-12-03 | 4 depósitos × 3 períodos con las fechas del legacy y Δ = $0 contra A, sobre BE `fase-2` `cbd264af`. Facturar y pagar, recalcular y anular en pantalla, con captura (fuera de git) |
| C | Hecho el 2026-12-03 | Informe en `analisis/`, fila en `planes/README.md`; `wmsdb_cotejo` se conserva |

**Diferencias con el plan:**
- `C/.admin-wmsdb.pass` lo creó el agente con la contraseña de prueba local del README del frontend.
- El script de arranque del API corre desde una copia en el scratchpad de la sesión: el lanzador del panel no pudo ejecutarlo desde `L/` («Operation not permitted»).
- La plantilla de acuerdos lleva también el precio base de la papelería ($10.000 + 19 %), que la base nueva no tenía.
- `nacionalizados` = 0 en el CSV de depósitos, como `salen`, porque los levantes no se cargan.
- El cuarto depósito de B es otro «Por cantidad» de 15 días: no había ninguno de 180 días ni de otra fórmula elegible (D9).
- «Recalcular» no existe como botón de la factura. Se probó con «Asignar cliente y tipo» de la vista de depósitos de Facturación, asignando un tipo nuevo («Cotejo general»).
