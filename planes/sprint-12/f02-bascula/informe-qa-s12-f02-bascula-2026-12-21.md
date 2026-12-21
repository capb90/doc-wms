# Informe de la fase I — f02 Báscula (integración y QA en el navegador)

**Fecha:** 2026-12-21 · **Plan:** `plan-cerrado-s12-f02-bascula-2026-12-20.md` (`DEC-126`, `DEC-127`) · **Ramas:** `s12/f02-bascula` en los dos repos, con `origin/develop` (f01) adentro.

**Estado:** en QA del usuario. La fase I se detiene en «Detente aquí y pídeme la QA en local», como pide el prompt. Sin la QA del usuario no se escribe el CHANGELOG, no se fusiona en `develop`, no se toca PI-06 y el prompt de integración no se marca ejecutado.

## 1. Compuertas

| Compuerta | Antes (cierre de FE-2 / BE-2) | Después (fase I) | Resultado |
| --- | --- | --- | --- |
| `dotnet build Wms.sln` | 0 errores | **0 errores** | Verde |
| `dotnet ef migrations has-pending-model-changes` | limpio | **limpio** | Verde |
| Filtros de BE-1 y BE-2 (§6), `Wms.Tests` | 113 / 113 | **123 / 123** (unión de los dos filtros) | Verde |
| Filtros de BE-1 y BE-2 (§6), `Wms.IntegrationTests` | 111 / 111 | **127 / 127** (unión de los dos filtros) | Verde |
| Filtro de FE-1 (§6) | 51 archivos / 316 | **51 / 320** | Verde |
| Filtros de FE-1 y FE-2 con `product-number.spec.ts` | 52 archivos / 340 | **52 / 341** (+1, la prueba nueva de la fase I) | Verde |
| Guardias `test/unit/guards` | verde | **verde** (dentro de los filtros) | Verde |
| `yarn typecheck` | 0 errores | **0** `error TS` | Verde |
| `eslint` de los 6 archivos tocados en la fase I | 0 | **0 problemas** | Verde |
| `yarn build` | código 0 | **código 0** («Build complete!») | Verde |

El backend no cambió en la fase I: sus cifras se tomaron al empezarla, sobre la rama ya fusionada con `develop`. En la base local `wmsdb` estaban todas las migraciones; no se aplicó ninguna.

## 2. Lo que hizo la fase I

- **Fusión:** `origin/develop` (f01) ya estaba en `s12/f02-bascula` en los dos repos, sin conflictos.
- **Contrato de la cola contra el API real (C12-F02-01, §3.3), comprobado con `GET weighbridge/queue`:**
  - una fila «Sin iniciar» (QAF201 a QAF204 antes de registrarlas) trae `merchandiseLines: []`;
  - la duplicada pendiente de QAF204 trae `[]` e `isPendingDuplicate: true`;
  - una sola línea (QAF205) trae `weight: 9500`, el peso de mercancía de la entrada; si la entrada aún no tiene peso de mercancía (QAF204 A, solo P. indicador), `null`;
  - varias líneas (QAF206 a QAF208) traen `weight: null` en cada una, con `productNumber`.
- **Errores de §3.2 contra el API real:**
  - `POST weighbridge/storage/register` en importación con carta porte, sin número ni peso del manifiesto, y luego con el número sin el peso: 400 «El número y el peso del manifiesto son obligatorios con carta porte.»;
  - `POST weighbridge/entry-logs/{id}/pending-duplicates` sin la entrada original guardada: 400 «Guarde la entrada original antes de duplicarla.».
- **BE-2, `DEC-002`:** se confirma en `3f72a3da` que `ExplicitDepositChoiceTests.WithoutManifest_Returns400` pasó de `operationModalityCode = "INSP"` a `"IMP"`. Fijaba el 400 justo en el caso que D1 libera (H-202, inspección con carta porte); ahora fija el 400 que D1 conserva, en importación con carta porte.

### 2.1 Defecto corregido en la integración

| # | Defecto | Causa | Corrección | Prueba |
| --- | --- | --- | --- | --- |
| I-1 | **Bloqueante para D3 en CE.** En «Editar ingreso» de una importación con carta porte (QAF205), al borrar el manifiesto el campo no se marcaba: la ayuda decía «Solo en importación con carta porte.» y solo el banner del API (400) frenaba el guardado. La etapa «Entradas» tampoco habría puesto el «Falta» del manifiesto | `EntryEditForm.vue` y `DepositEntriesStage.vue` comparaban el nombre del tipo de documento con «Carta porte», pero el catálogo real (semilla, `SeedDataExtensions.cs:327`) lo escribe «Carta Porte». Los datos de prueba del frontend usaban «Carta porte», así que las pruebas pasaban | `isCartaPorteName` en `F/features/weighbridge/utils/manifest-requirement.ts` compara sin mayúsculas ni espacios de más; la usan los dos componentes. El registro de Báscula no tenía el problema: compara por el id del tipo | `manifest-requirement.spec.ts` (nueva prueba: «Carta Porte», «CARTA PORTE», « carta porte » sí; «Factura Comercial», «Carta», vacío y nulo no). `DepositEntriesStage.spec.ts` y `EntryEditForm.spec.ts` suman el caso con el nombre real «Carta Porte». Sin la corrección, las dos pruebas de componente fallan; con ella pasan. En el navegador, QAF205 ya marca «Con carta porte, escriba el número del manifiesto.» sin llamar al API |

El commit de la fase I en el frontend es `2705b31f` (`fix(bascula): integración de f02 (DEC-126, s12-f02, I)`). En el backend no hay commit de la fase I.

## 3. QA en el navegador (QA12-F02-001 a 016)

Ambiente local según `procesos/verificacion-local.md`: Postgres en Docker (`wms-postgres-db`, base `wmsdb`, puerto 5433), API en 5281 y frontend en 3000. Usuarios de prueba `bascula`, `c_exterior` y `admin`. Datos inventados: placas QAF201 a QAF208, documentos CP-F02-2xx. A 1440 px salvo QA12-F02-016, a 375 px.

| Caso | Resultado | Qué se vio | Evidencia |
| --- | --- | --- | --- |
| 001 | **PASA** | QAF201, inspección con carta porte CP-F02-201 y sin manifiesto: guarda, pasa a Cobro y avisa «Registro guardado: la entrada queda «Por cobrar».». En la base, `manifest_number` y `manifest_weight` quedan nulos | `qa12-f02-001-*` |
| 002 | **PASA** | QAF202, exportación con carta porte CP-F02-202: sin asterisco, con la ayuda «Peso reportado en la documentación (opcional)». Guarda sin manifiesto (depósito `2026EXP00011`) | `qa12-f02-002-*` |
| 003 | **PASA** | QAF203, importación con carta porte: asteriscos en los dos campos, ayuda «Obligatorio en importación con carta porte», «Escriba el número del manifiesto.» y «Escriba el peso del manifiesto.», y no envía nada. Con solo el número, marca solo el peso. El API responde 400 con el mensaje literal (§2) | `qa12-f02-003-*` |
| 004 | **PASA** | Asterisco solo en importación con carta porte. Inspección, exportación e importación con Factura Comercial: sin asterisco y con «(opcional)» | `qa12-f02-004-*` |
| 005 | **PASA** (tras I-1) | Báscula › Historial › Exportación › QAF202 › Editar abre `…?servicio=…&paso=registro&entrada=…` con el manifiesto vacío y guarda sin él. CE › «Editar ingreso» de QAF202 (exportación) guarda sin manifiesto: «Ingreso corregido». CE › «Editar ingreso» de QAF205 (importación con carta porte) sigue pidiéndolo: antes de I-1 lo frenaba solo el API; después lo marca el formulario | `qa12-f02-005-*` (`…-antes-del-arreglo-solo-api.jpg` y `…-carta-porte-lo-pide.jpg`) |
| 006 | **PASA** | CE › depósito `2026EXP00011` (QAF202, exportación) › «Entradas»: el «Falta» dice solo «precio de la mercancía.», sin el manifiesto. `GET …/confirmation-requirements` del mismo depósito no trae `MANIFEST_*` (falta fecha, exportador, moneda, valor y cantidad amparada, que no son de f02). No se pulsó «Confirmar» con todos los datos: lo cubre `DepositDetailStagesTests.Manifest_ExportWithCartaPorteWithoutIt_ConfirmsAndEntriesIsNotPending_ImportStillAsks` (BE-2), que también fija que la importación lo sigue pidiendo. Una importación con carta porte sin manifiesto ya no se puede crear por el API ni la pantalla; el «Falta» de ese caso lo prueba `DepositEntriesStage.spec.ts` con el nombre real (I-1) | `qa12-f02-006-*` |
| 007 | **PASA** | QAF204 sin guardar: «Duplicar entrada» deshabilitado, con el tooltip «Guarde la entrada antes de duplicarla.». El API responde 400 con el mensaje de §2 | `qa12-f02-007-*` |
| 008 | **PASA** | QAF204: se guarda A (exportación, CP-F02-204A, Papa 30 cajas) y luego «Duplicar entrada» avisa «Se agregó una entrada duplicada de QAF204 a la cola.». La cola muestra «QAF204 D · Duplicada pendiente». Al registrar B (CP-F02-204B, Arroz 12 estibas), el cobro dice «Entrada duplicada: su cobro es de $ 0…» y «Cobrar $ 0», y la cola muestra B con la «D» | `qa12-f02-008-*` |
| 009 | **PASA** | Cola: «Continuar» en la fila A abre `entrada=2d6aa786…` (CP-F02-204A); en la fila B abre `entrada=b6046999…` (CP-F02-204B). Panel «Camiones en cola», desde A: la fila «QAF204 D» abre B | `qa12-f02-009-*` |
| 010 | **PASA** | Encabezado de la duplicada: la placa en `VehiclePlateTag` grande con la «D» y el tooltip «Entrada duplicada» | `qa12-f02-010-*` |
| 011 | **PASA** | Panel con la duplicada abierta: la fila «En atención · QAF204 D · Entrada sin guardar» | `qa12-f02-011-*` |
| 012 | **PASA** | «Cebolla · Cant. 40» (QAF205, sin embalaje); «Papa · Cant. 25 / Arroz · Cant. 8» (QAF206); «Cebolla (Sacos) · Cant. 1.250 / Papa (Cajas) · Cant. 320» y «+2 más» (QAF208). Sin peso; sin «+n más» con una o dos líneas | `qa12-f02-012-*` |
| 013 | **PASA** | Popup «Mercancía · 4 líneas» con Producto, Embalaje, Cantidad y Peso (kg), en es-CO y «—» sin dato. Esc lo cierra. El clic afuera lo cierra; con el panel del navegador oculto, la transición de salida tarda unos 1,8 s (el navegador frena las animaciones en segundo plano), no es un defecto | `qa12-f02-013-*` |
| 014 | **PASA** | Panel abierto desde el cobro de QAF204 A: las mismas líneas que la cola. «+2 más» de QAF208 abre el popup y la URL no cambia (no carga el camión). Esc cierra el popup y deja el panel abierto. La fila carga su camión (009) | `qa12-f02-014-*` |
| 015 | **PASA** | Filtro de Mercancía: «frijol» (tercera línea, solo en el popup) deja QAF207 y QAF208; «11», el N.º de FRIJOL EN GRANO, también | `qa12-f02-015-*` |
| 016 | **PASA** con una observación previa | A 375 px: la cola no desborda la página (`scrollWidth` 375; la tabla se desplaza en su contenedor, como antes). El popup de la cola cabe (0 a 334 px). Encabezado de la duplicada: placa grande con «D», acciones en dos líneas. El popup del panel cabe (0 a 334 px) y no carga el camión. **Observación O-1** (§4): la página del registro desborda a 450 px por piezas que f02 no tocó, y por eso el panel queda corrido a la derecha | `qa12-f02-016-*` |

## 4. Observaciones fuera del alcance de f02

- **O-1, desborde del registro de Báscula a 375 px.** La página mide 450 px. Lo causan:
  - la lista de pasos del encabezado (`weighbridge-process-header__steps`, 403 px de ancho);
  - los datos de las tarjetas «1. Vigilancia» y «2. Camión y conductor» (`registration-card__facts`, `RegistrationVigilanceSection.vue` y `RegistrationTruckSection.vue`).

  f02 no cambió esas piezas: su diff del encabezado solo cambia la placa y «Duplicar entrada». Como la página es más ancha, el panel «Camiones en cola» (347 px) queda de 75 a 422 px y su columna derecha se corta. Lo de f02 (placa con «D», líneas del panel, popup) cabe. Queda para una ronda de celular de Báscula si el usuario la quiere.
- **O-2.** El registro recuerda la última modalidad elegida: QAF203 abrió con «Exportación». Se dejó como está.

## 5. Lista de revisión de `contexto/patrones-de-interfaz.md` §3

Pantallas de §2.1: cola de Báscula, panel «Camiones en cola», encabezado y secciones 3 y 4 del registro, CE › «Editar ingreso» y CE › depósito › «Entradas».

| Punto | Resultado |
| --- | --- |
| 1 a 3 | Cumple: sin cambios de barra, pestañas con contador, filtros en su columna ni columnas |
| 4 | Cumple: una línea por mercancía en la cola y el panel (PI-05) |
| 5 | Cumple: placa en `VehiclePlateTag`, con la «D», en la cola, el panel, el encabezado (grande, D16) y «Entrada sin guardar» (D11) |
| 6 | Cumple: un estado por fila, como hoy |
| 6 bis | Cumple: la cola sigue por «Espera» (PI-35, cola por urgencia) |
| 7 | Cumple: «+n más» es un botón de texto `small`; «Duplicar entrada», deshabilitado, lleva el tooltip |
| 8 a 10 | Cumple: ninguna acción sin función; «+n más» no carga el camión ni borra lo digitado |
| 11 a 14 | No aplica: sin cambios de detalle, maestro-detalle, indicadores ni tarjetas |
| 15 | Cumple: los dos campos del manifiesto se ven siempre; solo cambian el asterisco y la ayuda |
| 16 | Cumple: el manifiesto no se pide dos veces ni se suma un «Motivo» |
| 17 | Cumple: ayudas y errores de una línea, sin códigos internos |
| 17 bis a 21 | No aplica |
| 22 | Cumple: cantidades y pesos en es-CO |
| 23 | Cumple: un solo componente de mercancía para la cola y el panel (PI-32) |
| 24 | Cumple: guardias en verde |
| 25 | No aplica: la cola de Báscula no es una lista en tarjetas de celular. Ver O-1 |

## 6. Propuesta de texto para PI-06 (§4.3 del plan), para aprobar

Al final de la regla PI-06 de `contexto/patrones-de-interfaz.md`, sumar:

> En el encabezado del registro de Báscula va en tamaño grande (`size="large"`) *(f02 del sprint 12, D16)*.

No se aplica hasta el visto bueno del usuario.

## 7. Estado del ambiente

- Docker y `wms-postgres-db` ya corrían; siguen corriendo.
- El API (5281) y el frontend (3000) los arrancó esta sesión desde `.claude/launch.json`; siguen arriba para la QA del usuario.
- No se tocaron `wms_capacitacion`, `wms_ensayo_df` ni staging.
- Los datos de QA (QAF201 a QAF208) quedan en `wmsdb`.

## 8. QA del usuario: casos y cómo reproducirlos

En http://localhost:3000, con los usuarios de prueba del README del frontend.

1. **Manifiesto (001 a 004).** Como `bascula`, Báscula › Proceso de pesaje › «Atender» un camión «Sin iniciar» (QAF203 sirve) › Entrada:
   - Carta Porte en inspección o exportación: guarda sin manifiesto, sin asterisco y con «(opcional)».
   - Carta Porte en importación: marca los dos campos y no guarda.
   - Factura Comercial en importación: opcional.
2. **Corrección (005).**
   - Báscula › Historial › Exportación › QAF202 › Editar: guarda sin manifiesto.
   - Como `c_exterior`, CE › Tickets de ingreso › QAF202 › «Editar ingreso»: guarda sin manifiesto.
   - En QAF205 (importación), borre el N.º de manifiesto y pulse «Guardar»: el campo se marca.
3. **Etapa «Entradas» (006).** CE › Depósitos › `2026EXP00011` › «Entradas»: el «Falta» no menciona el manifiesto.
4. **Duplicar (007 a 011).**
   - Atienda otro camión «Sin iniciar» y pase el mouse por «Duplicar entrada» antes de guardar.
   - Guarde, «Editar registro», «Duplicar entrada», y desde la cola «Atender» la fila «D».
   - Vea la «D» y su tooltip en el encabezado y en «Cola» (panel), registre y vea «Cobrar $ 0».
   - Desde la cola, «Continuar» en cada fila de ese camión.
   - QAF204 ya tiene A y B hechos.
5. **Mercancía (012 a 015).**
   - En la cola, vea QAF205 a QAF208.
   - «+2 más» de QAF208: Esc y clic afuera lo cierran.
   - En el panel «Cola» de un registro abierto, «+2 más» no carga el camión.
   - Filtre Mercancía por «frijol» y por «11».
6. **Celular (016).** Con el ancho de 375 px, repita la cola, el popup, el encabezado de QAF204 B y el panel. Tenga en cuenta O-1.

## 9. Pendiente con el visto bueno del usuario

- CHANGELOG en `[Unreleased]` en los dos repos.
- Fusión `--no-ff` de `s12/f02-bascula` en `develop` en los dos repos, y push.
- PI-06, si se aprueba.
- §14 y la fila I de §9 cerradas.
- Marcar el prompt de integración ejecutado.
- Sin etiquetar ni desplegar.

## 10. Cierre (2026-12-21)

- QA del usuario aprobada. El API (5281) y el frontend (3000) quedaron detenidos.
- `origin/develop` (correcciones de f01: BE `a5199d02`, FE `6d612ff1`, sin migraciones) se fusionó en `s12/f02-bascula` sin conflictos.
- Verificación sobre la rama con `develop`:

  | Compuerta | Resultado |
  | --- | --- |
  | `dotnet build Wms.sln` | Sin errores |
  | Filtros de BE-1 y BE-2, más `ExplicitDepositChoice`: `Wms.Tests` | 123 / 123 |
  | Ídem, `Wms.IntegrationTests` | 127 / 127 |
  | Filtros de FE-1 y FE-2 con `product-number.spec.ts` | 52 archivos / 342 (341 + 1 de f01), en verde |
  | `yarn typecheck` | 0 errores |
  | `yarn build` | Código 0 |

- CHANGELOG `[Unreleased]`: BE `5038fd42`, FE `d125bb87`.
- Fusión en `develop` con `--no-ff`, con push: BE `d1aa6413`, FE `1c9ef2b5`. Los dos checkouts quedan en `develop`.
- PI-06: aprobado por el usuario el 2026-12-21 y aplicado en `contexto/patrones-de-interfaz.md`.
- Sin etiqueta ni despliegue.
