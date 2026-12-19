# Despliegue final, F3: ensayo final en local con los datos simulados de Facturación

> **Fecha:** 8 de diciembre de 2026. **Estado:** PASA. `cargar-despliegue.sh` queda listo para F4.7.
> **Pedido:** F3 del plan con la enmienda del §1.4 (D20 a D29, `DEC-106`), lanzada por la sesión orquestadora.
> **Plan:** `planes/sprint-11/despliegue-final/plan-cerrado-despliegue-final-fase-2-2026-12-03.md`, §8 F3.
> **Código:** `develop`, BE `67c572f2` (46 migraciones). Sin cambios de código.
> **Datos personales:** solo cifras. Los conjuntos, scripts y evidencias están en `db_legacy/trabajo/` (`T/`), fuera de git (`DEC-007`).

## 1. Resultado

| Criterio de salida | Resultado |
| --- | --- |
| Importaciones sin errores | **Sí.**<br>• Legacy: las 12 entidades con HTTP 200, simulación = firme y conciliación con 133 «Ok», 0 «Difference» y 0 «NotMigrated». Las 147 filas rechazadas son las conocidas: conteos y rechazos por entidad idénticos a F2, al ensayo y al reinicio de staging (§3, hallazgo 2).<br>• Terceros: 260 filas válidas y 0 errores.<br>• Acuerdos: 659 filas válidas y 0 errores |
| `open-billing` sin «Failed» | **Sí.** 128 «Opened», con el conjunto auxiliar del §2, paso 4 (§3, hallazgo 1) |
| D21 sin hallazgos | **Sí.** 47 retenciones con porcentaje; ninguna clave `T-…` en las columnas que se importan. Los terceros simulados (133 en `99000…` y 91 en `99900…`) no detienen la carga |
| Los tres mínimos de D22 en la base, con IVA incluido | **Sí.** Leídos de vuelta por el API y en la base: Importación $ 257.600, Exportación $ 168.000 y Depósito por Inspección $ 168.000, los tres con `includes_vat = true` y activos. Corrección de la sesión orquestadora del mismo día: Inspección era $ 55.000; el mínimo de perecederos ya está en su tarifa base (§3) |
| Tarifas de 2026 aprobadas por el usuario | **Sí.** Precios base, montacargas y las 6 tarifas base del almacenamiento coinciden (§3). Vienen en `acuerdos-capacitacion.xlsx`; el script solo las lee de vuelta |

## 2. Pasos

1. **Conjunto del despliegue,** `T/csv/v5-df-20261208/`:
   - `11_depositos.csv` exportado de `bodegas_junio2024` con `T/consultas/exportar.py` y `T/consultas/v5/11_depositos.sql`. El CSV sin corte es idéntico al de F2;
   - corte en el 2026-12-08 con `aplicar_d2.py` (D28): 133 filas, 128 depósitos y 23 columnas. Frente al v5 solo cambia `ultimo_fin_facturado` (2026-12-02 → 2026-12-08);
   - los otros 11 archivos son idénticos al v5. `sha256-csv-v5-df-20261208.txt` cubre los 12.
2. **Script,** `T/despliegue-final/cargar-despliegue.sh <url-api> <archivo-credencial> [--ambiente local|staging] [--csv <carpeta>] [--usuario <nombre>]`. En orden:
   1. verifica los hashes de la entrada (`entrada/sha256-entrada.txt`, 5 archivos) y que el conjunto empiece a facturar hoy, en hora de Colombia;
   2. comprueba D21 sobre las dos plantillas, antes de importar nada;
   3. exige una base recién recreada: sin depósitos, terceros ni períodos;
   4. carga el legacy (`herramienta/cargar-legacy.sh`, con la carpeta del conjunto como parámetro): simulación, firme y conciliación, y compara los conteos y rechazos por entidad con `entrada/legacy-referencia.tsv`;
   5. carga los terceros, los 4 modelos de pantalla y los acuerdos; pone los mínimos de D22 (`GET`/`PUT service/{id}/minimum-values/{minimumValueId}`, por nombre de modalidad, `includesVat: true`) y los lee de vuelta; asigna cliente y tipo a los depósitos; corre `open-billing`;
   6. deja el resumen de referencia;
   7. verifica en solo lectura las tarifas de 2026: precios base (`GET service/{id}/prices`), montacargas (`GET forklift-rates`) y tarifas base (`GET service/{almacenamiento}/pricing-rules`). Si alguna no coincide, sale con 6.

   No carga la tasa de la semana, ni prefijos ni umbrales (D24), y no cambia contraseñas. No imprime contraseñas ni tokens. Deja las evidencias en `evidencias/<ambiente>/<AAAAMMDD-HHMMSS>/`.

   **Contrato del `PUT`** (`ServiceController.cs:237`): cuerpo `UpdateServiceMinimumValueRequest(Amount, IsActive, IncludesVat)`, política `BillingAccess`; responde el `ServiceMinimumValueDto`.

   **Códigos de salida:**

   | Código | Causa |
   | --- | --- |
   | 0 | Todo bien |
   | 1 | Falla un paso o una petición |
   | 2 | El legacy difiere de la referencia, o un firme difiere de su simulación |
   | 3 | D21 con hallazgos |
   | 4 | La base no está recién recreada |
   | 5 | El conjunto no empieza a facturar hoy |
   | 6 | Las tarifas de 2026 no coinciden con las aprobadas |
   | 64 | Uso o archivos |

   Los códigos 3, 4 y 5 salen antes de escribir nada.

   **Orden de los mínimos:** van antes de `open-billing`, para que los primeros períodos los usen.
3. **Base y API (D18):**
   - `wms_ensayo_df` se recreó con `dotnet ef`, con la cadena de user-secrets por `ConnectionStrings__DefaultConnection` (`drop --dry-run`, `drop --force`, `update`): 46 migraciones y ninguna pendiente;
   - el API de `develop` corre en 5297 con `herramienta/iniciar-api-ensayo-df.sh`;
   - la contraseña del Admin quedó en `T/despliegue-final/.admin-ensayo-df.pass` (0600) y se cambió con `cambiar_clave_admin.py` antes del primer ingreso (204);
   - no se tocaron `wmsdb` ni `wms_capacitacion`, ni los puertos 5296 y 3016.
4. **Corridas:**
   - **Con el conjunto del despliegue** (`20261208-180224-…`), sobre la base recreada: todo pasó hasta `open-billing`, que devolvió 128 «Skipped» porque esos depósitos empiezan a facturar el 2026-12-09 (§3, hallazgo 1);
   - **De referencia** (`20261208-180949-referencia-f3`), sobre la base recreada otra vez, con el conjunto auxiliar `T/csv/v5-df-20261207-apertura-f3/`. Es el mismo conjunto con el corte en el 2026-12-07, para que `open-billing` abriera hoy. Sus otros 11 CSV y la fuente son idénticos, y no va a staging. Salió con estado 0 en unos 30 s, con 12 s de legacy.
   - Una primera corrida de referencia, con el mínimo de Inspección en $ 55.000, quedó en `evidencias/local/pruebas-del-script/`. Frente a la vigente solo difiere ese mínimo: ningún período usa el de Inspección, así que conteos y montos son idénticos.

## 3. Conteos de referencia para F4

Salen de `herramienta/conteos-referencia.sql` (solo lectura) sobre `wms_ensayo_df` y del resumen del script por el API. Las dos fuentes coinciden.

**Legacy** (firme; iguales a F2):

| Entidad | Filas | Creados | Actualizados | Rechazadas |
| --- | --- | --- | --- | --- |
| Cities | 1.781 | 1.774 | 0 | 7 |
| PackagingTypes | 67 | 61 | 6 | 0 |
| Crews | 7 | 7 | 0 | 0 |
| Locations | 9 | 9 | 0 | 0 |
| Customers | 1.056 | 1.053 | 3 | 0 |
| CustomsAgencies | 78 | 74 | 4 | 0 |
| TransportCompanies | 273 | 262 | 9 | 2 |
| Vehicles | 10.594 | 10.393 | 90 | 111 |
| Drivers | 4.416 | 4.361 | 47 | 8 |
| Products | 1.778 | 1.639 | 138 | 1 |
| Deposits | 133 | 133 | 0 | 0 |
| Releases | 170 | 107 | 0 | 18 |

**En la base, por entidad:**

| Entidad | Cantidad |
| --- | --- |
| `cities` | 1.774 |
| `packaging_types` | 61 |
| `crews` | 7 |
| `warehouse_locations` | 10 |
| `stakeholders` | 1.613 |
| `vehicles` | 10.393 |
| `drivers` | 4.361 |
| `products` | 1.640 |
| Depósitos migrados | 128, todos con peso del legacy |
| `warehouse_storage_products` | 133 |
| `import_releases` | 107 |
| `users` | 1 |

**Terceros:**
- 260 filas: 224 nuevos, 23 que suman roles y 13 sin cambio;
- en la base, 134 con número en `99000…` y 91 en `99900…`;
- roles: Cliente 1.174, Importador 1.142, Exportador 46, Agencia de aduanas 77 y Empresa de transporte 266.

**Acuerdos:** 659 filas válidas.
- Lo aplicado: 103 clientes, 250 importadores, 117 «Facturar a», 47 retenciones, 37 modelos, 85 tarifas, 6 tarifas base, 8 precios base, 26 tipos de mercancía y el IVA de 2 servicios;
- con los 4 modelos de pantalla, hay 41 `tariff_models`;
- en la base: 1.149 configuraciones de facturación (59 con «Facturar a»), 117 excepciones de «Facturar a», 251 importadores de cliente, 47 retenciones (ninguna sin porcentaje), 65 `agreements` y 6 reglas de tarifa base activas.

**Mínimos de D22:** los tres del §1. La tasa de la semana queda vacía (0 tasas, D24).

**Tarifas de 2026** (verificadas por el API, solo lectura):

| Tarifa | En la base | Aprobada |
| --- | --- | --- |
| Báscula | $ 21.848,74 neto, IVA 19 %, desde 01/01/2026 | $ 26.000 con IVA |
| Guía de salida | $ 10.084,03 neto, IVA 19 %, desde 01/01/2026 | $ 12.000 con IVA |
| Papelería | $ 12.605,04 neto, IVA 19 %, desde 01/01/2026 | $ 15.000 con IVA |
| Montacargas | Tractomula 220.000, Doble troque 150.000, Sencillo 140.000, Turbo 110.000, Guacal/Estiba 40.000 | Iguales |
| Base, Importación | 0,3 % del valor, mínimo 257.600 (IVA incluido) + papelería | Igual |
| Base, Exportación | $ 168.000 por vehículo, IVA incluido | Igual |
| Base, Depósito por Inspección | $ 168.000 por vehículo, IVA incluido | Igual |
| Base, Importación perecedero | $ 4.700 por tonelada, mínimo 55.000 + papelería, IVA incluido | Igual |
| Base, Importación Granos | $ 15 por kilo (mínimo 0, IVA incluido, con papelería) | $ 15 por kilo |
| Base, Importación Tanqueros | $ 291.200 por tanquero (IVA incluido, con papelería) | $ 291.200 por tanquero |

No hay tarifas base activas de más. Granos y Tanqueros están solo en Importación.

**Depósitos:**
- 118 con cliente o tipo asignado y 10 sin cambio;
- **106 sin tipo,** que forman la cola «Asignar cliente y tipo»;
- ninguno sin cliente.

**Períodos** (128, todos de `open-billing`; ninguno en $0):

| Por origen | | Por fórmula | | Suma |
| --- | --- | --- | --- | --- |
| Tarifa base (`ServiceRule`) | 103 | `PERCENTAGE_OF_VALUE_PRORATED` | 104 | $ 44.387.578,84 |
| Acuerdo (`Agreement`) | 24 | `WEIGHT_RATE_MINIMUM` | 23 | $ 9.310.133,90 |
| Mínimo de la modalidad (`MinimumValue`) | 1 | `MINIMUM_VALUE` | 1 | $ 216.470,59 |

- Ciclos: 92 de 15 días y 36 de 120 días. Todos empiezan el día `R`; en este ensayo, el 2026-12-08.
- **Total del primer período (almacenamiento): $ 53.914.183,33.**
- **Facturas:** 128 en Borrador. Subtotal $ 55.515.023,41, IVA $ 10.547.854,42, total $ 66.062.877,83. Retenciones en $0: se aplican al emitir (`Invoice.cs:511`).

**Frente a F2:**
- El porcentaje del valor y el peso dan los mismos montos.
- La diferencia es solo el depósito «Por vehículo» (§3, hallazgo 3): en almacenamiento, +$ 216.470,59, que es $ 257.600 sin IVA; en las facturas, +$ 257.600.

**En F4 deben salir idénticos:** los conteos, los orígenes, las fórmulas y los montos. Solo cambian las fechas de los períodos, que empiezan en `R`.

## 4. Hallazgos

1. **`open-billing` no abre antes del día `R`.**
   - Salta los depósitos con inicio futuro: `OpenMigratedBillingCommand.cs:83`, inicio > `ColombiaTime.Today`.
   - Ningún job los abre después, y el reloj no se puede configurar.
   - Con el corte en `R − 1`, F3 no puede abrir la facturación el día `R − 1`. Por eso la corrida de referencia usó el conjunto auxiliar con el corte en el 2026-12-07.
   - **Para F4:** `cargar-despliegue.sh` se corre el día `R` (2026-12-09). Si no, sale con 5 sin escribir.
   - Si `R` cambia, D19: se regenera el conjunto con el nuevo `R − 1` y se pasa con `--csv`. `T/despliegue-final/README.md` trae los pasos.
2. **Los rechazos del legacy son esperados.** El criterio «sin errores» se toma como conteos y rechazos idénticos a la referencia (`entrada/legacy-referencia.tsv`, la de F2), no como cero rechazos.
3. **El depósito migrado «Por vehículo» ahora factura el mínimo de Importación.**
   - Con el mínimo de D22, factura $ 257.600 con IVA incluido; antes era $0 (hallazgo 1 de F2).
   - Su línea sigue marcada con la advertencia.
   - **La nota para Facturación de F5.3** («factura el mínimo de $0 … corrige la línea a mano») debe decir $ 257.600.
4. **Un cliente del legacy tiene un número que empieza por `99000`.** Por eso la base tiene 134 en ese rango y la plantilla 133. Cuando se reemplacen los números simulados, el rango solo no basta para distinguirlos: hay que cruzarlo con la plantilla de terceros.
5. **El script no se repite.**
   - Una segunda corrida sobre la base cargada sale con 4 sin escribir nada: los conteos quedaron idénticos.
   - Si falla a medias, se recrea la base (F4.5) y se corre de nuevo.
6. **F4.6 y F4.7 quedan en un solo comando:** el script incluye la carga del legacy.
7. **Herramienta:**
   - `billing/invoices/storage` no lista los Borradores, y `billing/deposits` es solo la cola «Asignar cliente y tipo». El resumen usa `billing/invoices` y nombra la cola como tal.
   - No se pudo agregar el API de 5297 a `.claude/launch.json` (permiso denegado): corre en segundo plano desde la sesión de F3.

**Pruebas del script, como lo correrá el usuario** (desde `/`, sin el scratchpad):

| Caso | Salida |
| --- | --- |
| Credencial inexistente o vacía | 64, con un mensaje claro |
| Credencial equivocada | 1 («login del Admin: HTTP 400») |
| API caído | 1 («sin conexión con el API») |
| `--ambiente` inválido o URL sin esquema | 64 |
| Conjunto de otro día | 5 |
| Segunda corrida | 4 |
| Tarifas de 2026 alteradas a propósito (prueba en memoria) | Detecta las diferencias (código 6 en el script) |

En todos estos casos no escribe nada en la base.

## 5. Comando para F4.7

El día `R`, sobre la base recién recreada (F4.5), con la contraseña del Admin ya cambiada en pantalla y guardada por el usuario en un archivo que solo la contiene:

```bash
bash /Volumes/Dock/Projects/bodegas_asociadas/code_workspace/db_legacy/trabajo/despliegue-final/cargar-despliegue.sh https://api.100-60-89-139.sslip.io/api/v1 <archivo-con-la-clave-del-admin> --ambiente staging
```

**Debe terminar** en «Listo: estado 0», con los conteos del §3.

**Comparación en F4.10,** en solo lectura y con el «sí» del usuario: `T/despliegue-final/herramienta/conteos-referencia.sql` contra la base de staging. Se compara con `evidencias/local/20261208-180949-referencia-f3/conteos-referencia.txt`. Fuera de las fechas, todo debe ser idéntico.
