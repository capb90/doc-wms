# Informe de la fase I — Ajustes de Báscula, CE y Trazabilidad (compuertas, QA en el navegador y documentos)

> **Fecha de corte:** 2026-12-15. **Plan:** `planes/sprint-11/plan-cerrado-ajustes-bascula-ce-trazabilidad-2026-12-15.md` (fase I, con P1 = B y D15 de §11). **Decisión:** `DEC-118`.
> **Código probado:** rama `ac/ajustes-bascula-ce-trazabilidad`, publicada en los dos repos.
> - **BE `75aae034`:** BE-1 (`f2c02265`) y BE-2, con la migración `20261215211237_AddReweighWithoutWeightChangeNotificationType`.
> - **FE `b6fd118`:** FE-1 (`2a36cf8`) y la corrección de `DEF-F11-044` de esta fase.
>
> Referencia «antes»: las cifras de `develop` que da el brief de la fase I (las de §1 del informe `informe-qa-detalle-calculo-almacenamiento-2026-12-15.md`).
> **Ambiente:** local, con la base `wmsdb` (Docker, puerto 5433). El API está en `http://localhost:5281` (`Wms.Api`, levantado al empezar esta fase sobre el HEAD de BE; antes no había nada en 5281); el frontend, en `http://localhost:3000` (dev server con HMR, en el HEAD de FE; antes no había nada en 3000). Navegador a 1440 × 900.
> **Migración:** `AddReweighWithoutWeightChangeNotificationType` aplicada con `dotnet ef database update` **solo en `wmsdb`**. No se tocaron `wms_capacitacion` ni staging. **El despliegue a staging lleva esta migración** (§7).
> **Usuarios:** `admin` (Administrador local), `bascula` y `c_exterior`, de los de prueba por rol de `Frontend/wms/README.md`. Sin contraseñas en este documento.
> **Datos:** preparados solo con la app o con el API; ningún SQL a mano. Los borradores QRI120 y QRI223 no se tocaron.
> **Evidencias:** `planes/sprint-11/evidencias-ajustes-bascula-ce-trazabilidad/`.
> **Sin fusionar en `develop` ni desplegar:** esperan la aprobación del usuario.

## 0. Contrato y migración

- **El contrato coincide con §3 del plan**, campo por campo:
  - **C-F03-22:** `HistoryEntryRowDto.ManifestNumber` (`string?`) ↔ `manifestNumber: z.string().nullable()` en la fila; el filtro `manifestNumber` (opcional) busca sin mayúsculas ni tildes (`ILike` + `Unaccent`).
  - **C-F03-25/26/34:** `ManifestNumber` y `ReweighKeepsMerchandise` (`string?`) ↔ `.nullable()` en el detalle.
  - **C-F03-11:** `MerchandiseWeightKept` (`bool`) en la respuesta del pesaje y del cierre del ciclo ↔ `merchandiseWeightKept: z.boolean().optional()`. El FE lo acepta opcional; es compatible (observación 1).
  - **C-APQ-01/02:** `TruckKind` suma `UnloadingAndLoading` al final (texto del enum) ↔ `truckKindSchema` lo trae. El filtro de tipo sigue con `unloading`, `loading` y `weighingOnly`; el BE responde 400 a `unloadingAndLoading` como filtro, como fija D11.
- **La migración** se aplicó a `wmsdb` (`localhost:5433`). `dotnet ef migrations list` ya no la muestra «(Pending)», y `has-pending-model-changes` sale limpio. El API lista 32 tipos de notificación; el último es `ReweighWithoutWeightChange`, para Comercio Exterior y Administración. En Administración › Notificaciones se ve «Repesaje sin cambio de peso · Báscula · Comercio Exterior, Administrador», sin correo, y «Mostrando 1 a 32 de 32», después de corregir `DEF-F11-044` (`migracion-tipo-repesaje-sin-cambio-admin-notificaciones.jpg`).

## 1. Compuertas (suite completa)

| Compuerta | Antes (`develop`) | Después (BE `75aae034`, FE `b6fd118`) | Resultado |
| --- | --- | --- | --- |
| `dotnet build Wms.sln` | 0 errores (70 avisos) | **0 errores** (70 avisos, los mismos) | Verde |
| `dotnet ef migrations has-pending-model-changes` | Limpio | **Limpio** | Verde |
| `dotnet test Wms.Tests` | 3914 | **3964 de 3964** | Verde |
| `dotnet test Wms.IntegrationTests` | 1309 de 1309 | **1315 de 1315** (9 min 4 s, sin intermitentes) | Verde |
| `yarn test` | 1907 en 271 archivos | **1929 de 1929** en 272 archivos, exit 0 | Verde |
| `yarn typecheck` | 0 | **0** `error TS`, exit 0 | Verde |
| `yarn eslint . --ignore-pattern '.claude/**'` | 44 errores, 144 avisos | **44 errores, 144 avisos** (188 problemas, exit 1) | Sin cambio |
| `yarn build` | Exit 0 | **Exit 0** («Build complete!») | Verde |

- **Las pruebas nuevas:** BE +50 unitarias y +6 de integración, de BE-1 y BE-2; FE +22 de FE-1, con un archivo de specs nuevo. La corrección de `DEF-F11-044` cambió fixtures y conteos, sin pruebas nuevas.
- **El BE no cambió en esta fase:** sus compuertas se corrieron sobre `75aae034`. Las del FE se corrieron dos veces: sobre `2a36cf8` (las mismas cifras) y otra vez sobre `b6fd118`, después de la corrección.
- **El lint** sale con exit 1 por los 44 errores previos. Los 7 archivos que cambió esta fase dan 0 problemas.
- **`yarn build`** corrió al final, con el dev server de 3000 en marcha; el dev server siguió sirviendo.

## 2. QA en el navegador (QA-AB-01 a 10)

| Caso | Resultado | Qué se vio | Evidencia |
| --- | --- | --- | --- |
| QA-AB-01 | **PASA** | Báscula › Entradas trae «Manifiesto» después de «Doc. entrada». El filtro «e00185» encuentra 3 filas (PE001853, PE001854 y PE001855) sin importar mayúsculas. Una entrada de inspección (QAF407) muestra «—». El Excel trae «N.º de manifiesto» después de «Doc. entrada», con sus valores | `qa-ab-01-columna-manifiesto.jpg`, `qa-ab-01-filtro-manifiesto-parcial.jpg`, `qa-ab-01-sin-manifiesto-guion.jpg` |
| QA-AB-02 | **PASA** | Drawer de la entrada de QAF406: «Empresa y tipo: Transportes Ejemplo 2 · Sencillo», «País: Colombia» y «N.º de manifiesto MF-CP-FF406» junto a «Documento». La página `cycles/[id]` no se revisó aparte (usa el mismo componente) | `qa-ab-02-detalle-pais-y-manifiesto.jpg` |
| QA-AB-03 | **PASA** | «Datos principales» de 2026BA00025 (sin cliente): al elegir Importador X QA I07, «Cliente» queda vacío y sale «Sugerido: Cliente A QA I07 · trabaja con Importador X QA I07 · Usar». Con Importador A (dos clientes) la sugerencia se va. Con Importadora Ejemplo 1 sale «Cliente Cobro Ejemplo»; «Usar» llena el campo y la sugerencia desaparece. Los cambios se descartaron | `qa-ab-03-sugerencia-cliente-vacio.jpg`, `qa-ab-03-sin-sugerencia-dos-clientes.jpg`, `qa-ab-03-usar-llena-cliente.jpg` |
| QA-AB-04 | **PASA** | Facturación › «Ver depósitos» › «Asignar cliente y tipo» de 2026BA00025 abre con «Sin cliente» y «Sugerido: Cliente Cobro Ejemplo · trabaja con Importadora Ejemplo 1 · Usar». «Guardar» sin «Usar» no asigna cliente: la fila sigue con «Sin cliente» y el API lo confirma (observación 3) | `qa-ab-04-modal-abre-vacio-con-sugerencia.jpg`, `qa-ab-04-guardar-sin-usar-no-asigna.jpg` |
| QA-AB-05 | **PASA** | QAB501 (2026BA00019, sin levantes ni salida, «Frutas frescas» con tarifa por peso): el paso «Repesaje» dice «Diferencia con el manifiesto: −5.000 kg; Comercio Exterior la ve en el depósito.», sin «AF-41». Con tara 17.000, la mercancía queda en 15.000 kg («Repesaje registrado.», «El ciclo quedó completo.»), y el borrador del período pasa de $ 114.240 a $ 85.680 (15 t × $ 4.800 + IVA) | `qa-ab-05-borrador-antes-del-repesaje.jpg`, `qa-ab-05-repesaje-sin-motivo-aviso-sin-codigo.jpg`, `qa-ab-05-repesaje-registrado-15000.jpg`, `qa-ab-05-borrador-recalculado.jpg` |
| QA-AB-06 | **PASA** | **Levantes** (QAB502, 2026BA00020), **tiquete en una salida por tiquete** (QAB503, 2026T00042 en 2026SM00022) y **depósito cerrado** (QAB504, 2026BA00022): el paso muestra «P. Mercancía (se conserva) 20.000 kg», «Neto del repesaje 15.000 kg» y el aviso con el motivo («El depósito 2026BA00020 ya tiene levantes: …», «El tiquete 2026T00042 está en la salida 2026SM00022: …», «El depósito 2026BA00022 está cerrado: …»). Al registrar: «Repesaje registrado. El peso de la mercancía se conservó y Comercio Exterior recibió el aviso.» Después, el peso de mercancía sigue en 20.000 en los tres (tara 17.000 y neto físico 15.000 registrados), y Levantes sigue en 20.000 kg con LEV-QAAB-20 en 8.000 kg. `c_exterior` y `admin` reciben tres avisos «Repesaje sin cambio de peso» con el depósito, la placa, el tiquete, el peso conservado, el neto y la diferencia | `qa-ab-06-levantes-mercancia-se-conserva.jpg`, `qa-ab-06-levantes-aviso-y-toast.jpg`, `qa-ab-06-tiquete-en-salida-se-conserva.jpg`, `qa-ab-06-tiquete-en-salida-aviso.jpg`, `qa-ab-06-deposito-cerrado-se-conserva.jpg`, `qa-ab-06-deposito-cerrado-aviso.jpg`, `qa-ab-06-levantes-peso-sin-cambio.jpg`, `qa-ab-06-notificacion-repesaje-sin-cambio.jpg` |
| QA-AB-07 | **PASA** | **Entrada duplicada** de QAB508: el paso «Cobro» dice «Entrada duplicada: su cobro es de $ 0 porque el camión ya se cobró en su primera entrada. Solo se registra el destinatario.», y el aviso al guardar, «Entrada duplicada guardada. Su cobro es de $ 0 porque el camión ya se cobró en su primera entrada.» **Salida con guía:** en «Corregir» de la salida 2026SM00001, al cambiar la placa (sin guardar) sale «Si la salida 2026SM00001 ya tiene guía, al cambiar la placa o el conductor se avisa a Comercio Exterior para reemitirla.», sin «AF-34». No se guardó, para no cambiar datos de otra QA: los avisos posteriores al guardado (T4 y el de T5) quedan cubiertos por sus specs y la guardia de D6 | `qa-ab-07-entrada-duplicada-sin-codigo.jpg`, `qa-ab-07-cambio-placa-salida-con-guia-sin-codigo.jpg` |
| QA-AB-08 | **PASA en el aviso; el kárdex, No verificable en local** | **Aviso:** la recepción de QAB501 con 95 de 100 avisa a CE «Depósito 2026BA00019, camión QAB501: Arroz: declarado 100,00, contado 95,00 (diferencia -5). El stock no cambió; si corresponde, corríjala con «Ajustar cantidad» del depósito.», sin «(CE-7)». **Kárdex:** «Ajustar cantidad» responde «No hay correo de administrador configurado para la edición de inventario…» porque falta el parámetro `INVENTORY_ADJUSTMENT_ADMIN_EMAIL` en la base local, y la base no tiene ningún movimiento de ajuste. No se configuró el parámetro. El rótulo «Ajuste de cantidad» y los textos de T8 quedan cubiertos por sus specs y las guardias de D6 | `qa-ab-08-recepcion-con-diferencia.jpg`, `qa-ab-08-ajuste-sin-parametro-local.jpg` |
| QA-AB-09 | **PASA** | QAB503 sale en Trazabilidad como «Descargue y cargue · depósito y salida de mercancía», con «depósito 2026BA00021 · CP-QAAB-503 · salida 2026SM00022» en la cabecera. Recorrido: Ingreso · Báscula · Salida de patio · Salida (sin Bodega: su entrada sale por tiquete). El expediente trae el documento y la mercancía, el pesaje («Primer peso (bruto)», «Segundo peso (tara)»), la recepción y la salida de patio, la salida 2026SM00022 «Por tiquete de entrada» con su depósito de origen y el depósito que trajo, sin repetir. QAB503 y QAB504 salen con el filtro «Descargue» y con el filtro «Cargue» | `qa-ab-09-descargue-y-cargue-expediente.jpg`, `qa-ab-09-filtro-descargue.jpg`, `qa-ab-09-filtro-cargue.jpg` |
| QA-AB-10 | **PASA** | **Cargue** PBC-1234: «Cargue · salida de mercancía», «Primer peso (tara)», recorrido Ingreso · Báscula · Cargue · Salida. **Solo pesaje** QF4B70: «Solo pesaje», «solo pesaje, no crea depósito», recorrido Ingreso · Báscula · Salida. **Descargue** QAB507: «Descargue · genera depósito», recorrido Ingreso · Báscula · Bodega · Salida. Como antes | `qa-ab-10-cargue-como-antes.jpg`, `qa-ab-10-solo-pesaje-como-antes.jpg`, `qa-ab-10-descargue-como-antes.jpg` |

## 3. Defectos

- **[DEF-F11-044](../../qa/resultados/defectos/DEF-F11-044.md)** (MAJOR, Verificado): el enum del FE no tenía el código `ReweighWithoutWeightChange` que agregó BE-2. Administración › Notificaciones no cargaba («[contrato] La respuesta de GET /administration/notification-types no cumple su esquema»), y la bandeja no habría aceptado el aviso de D10. Corregido en FE `b6fd118` (el enum, los fixtures y los conteos de dos specs), sin cambio de contrato ni de backend. Verificado en Administración y en la bandeja (QA-AB-06).
- **[DEF-F11-045](../../qa/resultados/defectos/DEF-F11-045.md)** (MAJOR, Verificado; visto en la QA del usuario): «Editar ingreso» de CE mostraba y enviaba indicador − tara del repesaje (34.250 kg en ZAA2340) en lugar del peso conservado (33.870 kg). Guardar cualquier otro dato cambiaba el peso en silencio. Corregido en FE `e6b1629`: muestra y envía el peso guardado («Se conserva») y sugiere el neto del repesaje con «Usar» (PI-34). Verificado en local sin guardar (`def-f11-045-editar-ingreso-peso-conservado.jpg`).

## 4. Observaciones para el usuario

No son defectos. Se anotan para que el usuario decida.

1. **`merchandiseWeightKept` es opcional en el FE** y obligatorio en el BE. Es compatible: el FE lo lee cuando llega.
2. **Camiones de antes cambian de tipo:** XAI1204 y PUB810 (noviembre) salen ahora como «Descargue y cargue», porque tienen un depósito vigente y una salida (D11 no distingue fechas).
3. **«Asignar cliente y tipo» con los dos campos vacíos** responde «Guardado.» sin cambiar nada. Era así antes del plan.
4. **El mensaje de «Ajustar cantidad» sin el parámetro** nombra la clave `INVENTORY_ADJUSTMENT_ADMIN_EMAIL`. No es un código de los que vigila D6, pero es un nombre interno a la vista (PI-21). Era así antes del plan.
5. **Bodega de 2026BA00019, después de recibir 95 de 100:** la etapa 3 muestra «Contado 100», y el stock sigue en 100, como dice el aviso («El stock no cambió»). Conviene que el usuario confirme si «Contado» debe mostrar lo que contó Bodega. No es parte del plan.
6. **La diferencia con el manifiesto del paso «Repesaje»** usa el neto del repesaje también cuando el peso se conserva (desvío aceptado de FE-1): con 20.000 conservados y 15.000 de neto, dice −5.000 kg.

## 5. Datos de prueba que quedan en `wmsdb`

Todo se creó con la app o con el API (motivo «Descargue mercancia importacion», cliente Cliente A QA I07, importador Importador X QA I07, agencia QA I07, Transportes Ejemplo 1, Conductor Prueba QA, Arroz 100, manifiesto y mercancía de 20.000 kg, bruto 32.000):

- **Vehículos e ingresos:** QAB501 por Vigilancia en la app; QAB502 a QAB508 con `POST vehicles` y `POST entry-logs`.
- **Registro y cobro de báscula** (`bascula`, con `POST weighbridge/storage/register` y el inicio del cobro pendiente): QAB501 → 2026BA00019 (2026T00040); QAB502 → 2026BA00020 (2026T00041); QAB503 → 2026BA00021 (2026T00042); QAB504 → 2026BA00022 (2026T00043); QAB505 → 2026BA00023 (2026T00044); QAB506 → 2026BA00024 (2026T00045); QAB507 → 2026BA00025 (2026T00046, ciclo completo, sin cliente, con Importadora Ejemplo 1); QAB508 → 2026BA00026 y, como entrada duplicada guardada en la app, 2026BA00027 (queda «Por cobrar», con $ 0).
- **Comercio Exterior** (datos principales, amparados y confirmación por el API): 2026BA00019 a 2026BA00024, con «DIAN-QAAB-nn», Granos y COP 50.000.000. 2026BA00019 pasó a «Frutas frescas» para que aplique la tarifa por peso.
- **Levantes:** LEV-QAAB-20 (40 u, 8.000 kg), LEV-QAAB-21 (total), LEV-QAAB-22 (total) y LEV-QAAB-23 (40 u, 8.000 kg).
- **Salidas:** 2026SM00022, por tiquete de QAB503, en borrador; 2026SM00023, por tiquete de QAB504, confirmada (cierra 2026BA00022).
- **Repesajes registrados:** QAB501 (recalcula), QAB502, QAB503 y QAB504 (conservan el peso), todos con tara 17.000.
- **Recepción** de QAB501 con 95 de 100 (ubicación A-01, firma de prueba).

**Para la QA del usuario:**

- **«Por repesar» sin motivo:** QAB506 (2026BA00024, tiquete 2026T00045). En Báscula › Proceso de pesaje, «Por repesar».
- **«Por repesar» con levantes:** QAB505 (2026BA00023, tiquete 2026T00044, LEV-QAAB-23).
- **«Descargue y cargue» en Trazabilidad:** QAB503 (salida 2026SM00022 en borrador) y QAB504 (salida 2026SM00023 confirmada, depósito cerrado).
- **Importador sin cliente y con sugerencia:** 2026BA00025 (QAB507), con Importadora Ejemplo 1, que sugiere «Cliente Cobro Ejemplo». Sale en Facturación › Pendientes › «Ver depósitos» y en «Datos principales» de CE (la sugerencia sale al cambiar el importador).
- **QRI120 y QRI223,** sin tocar.

## 6. Documentos

- **`contexto/decisiones.md`:** nueva `DEC-118` (D1 a D15 con P1 = B, los desvíos aceptados de §10 y `DEF-F11-044`). Marcas de enmienda en `DEC-084` (D26 de los ajustes de la carga inicial) y `DEC-089` (D9 de los ajustes previos a la QA). D21 de F01 no está escrita en `decisiones.md` (solo en su plan), así que su enmienda queda solo en `DEC-118`.
- **`contexto/patrones-de-interfaz.md`:** PI-21 suma los textos del backend y las guardias de D6; PI-34 nueva («Un dato deducido se sugiere, no se llena solo», con `AppSuggestionHint`), y su pregunta en la lista de revisión.
- **`contexto/estado.md`:** el hito del 2026-12-15 y el pendiente 18 (la QA del usuario, la fusión y el despliegue con `migrate`).
- **`qa/resultados/defectos/`:** `DEF-F11-044.md` y su fila en `INDICE.md`.
- La sesión orquestadora registra §10 del plan y `planes/README.md`.

## 7. Lo que le queda por probar al usuario

- **Su QA en local,** sobre los datos de §5. El API (5281) y el frontend (3000) quedan corriendo en el HEAD de la rama.
  - El repesaje de QAB506 (sin motivo: cambia el peso y recalcula el borrador) y el de QAB505 (con levantes: conserva el peso y avisa a CE).
  - El aviso «Repesaje sin cambio de peso» en la campana de un usuario de Comercio Exterior.
  - QAB503 y QAB504 en Trazabilidad, con los filtros «Descargue» y «Cargue».
  - La sugerencia de 2026BA00025 en «Asignar cliente y tipo» y en «Datos principales».
  - «Ajustar cantidad» y el kárdex, después de configurar `INVENTORY_ADJUSTMENT_ADMIN_EMAIL` en Configuración › Parámetros (QA-AB-08).
  - El aviso tras guardar el cambio de conductor de una salida con guía (QA-AB-07), si quiere verlo con datos propios.
- **Las observaciones de §4,** en especial la 2 y la 5.
- **La fusión en `develop` y el despliegue,** con su aprobación. **El despliegue a staging lleva la migración `AddReweighWithoutWeightChangeNotificationType`** (solo de datos: el tipo nuevo y sus dos roles): hay que correr `migrate` y tomar el respaldo previo.
