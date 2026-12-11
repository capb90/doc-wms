# Informe de la fase I — Segunda QA de Facturación (compuertas, QA en el navegador y documentos)

> **Fecha de corte:** 2026-12-10. **Plan:** `planes/sprint-11/plan-cerrado-ajustes-segunda-qa-facturacion-2026-12-10.md` (fase I). **Decisión:** `DEC-111`.
> **Código probado:** rama `ac/ajustes-demo-facturacion`, publicada en los dos repos.
> - **FE `e22168a`:** la fase I agrega `861e768` y `e22168a` sobre `46bc6bc` (FE-2), que va sobre `87fe1df` (FE-1).
> - **BE `c983427f`:** sin cambios en este plan; `git diff c983427f --stat` sale vacío.
>
> Referencia «antes»: la fase I anterior (`informe-qa-ajustes-qa-facturacion-2026-12-10.md`), sobre FE `7ec12a5`.
> **Ambiente:** local, con la base `wmsdb` (Docker, puerto 5433). El API está en `http://localhost:5281` y sirve `c983427f`; el frontend, en `http://localhost:3000` (dev server). Navegador a 1440 × 900.
> **Usuario:** `admin`, de los de prueba por rol de `Frontend/wms/README.md`. Sin contraseñas en este documento.
> **Datos:** preparados solo con la app o con la API; ningún SQL a mano.
> **Evidencias:** `planes/sprint-11/evidencias-ajustes-segunda-qa-facturacion/`.
> **Sin fusionar en `develop` ni desplegar:** esperan la aprobación del usuario (§6).

## 1. Compuertas del FE (suite completa)

| Compuerta | Antes (fase I anterior) | Primera corrida (`46bc6bc`) | Después (`e22168a`) | Resultado |
| --- | --- | --- | --- | --- |
| `yarn test` | 1704 en 256 archivos | 1730 en 259 archivos, todas pasan, pero exit 1 por 8 errores no manejados | **1730 de 1730** en 259 archivos, exit 0 | Verde |
| `yarn typecheck` | 0 | 0 `error TS` | **0** `error TS`, exit 0 | Verde |
| `yarn lint` (sin `.claude/**`) | 44 errores, 144 avisos | 44 errores, 144 avisos | **44 errores, 144 avisos** | Sin cambio |
| `yarn build` | Exit 0 | Exit 0 | **Exit 0** | Verde |

- **Corrida final.** Las cuatro compuertas se corrieron de nuevo, juntas, sobre el commit final `e22168a`.
- **Los 8 errores no manejados de la primera corrida.** Todos eran «Cannot read properties of null (reading 'insertBefore')» y salían de `CustomerTariffsBlock.spec.ts`.
  - El `MultiSelect` de «Vigencia» (FE-2) pintaba después de que la spec vaciaba el `body`, y la spec no desmontaba sus componentes.
  - La corrección (FE `861e768`) los desmonta antes de vaciarlo. Solo toca la spec.
- **`yarn lint`.** Las cifras se toman con `yarn eslint . --ignore-pattern '.claude/**'`. Sale con exit 1 por los 44 errores previos, que ya estaban; no hay ninguno nuevo.
- **Backend.** Sigue en `c983427f`, sin cambios en este plan. No se corrieron sus compuertas: ya pasaron en la fase I anterior sobre ese mismo commit.

## 2. QA en el navegador (QA-AQ2-01 a 10)

| Caso | Resultado | Qué se vio | Evidencia |
| --- | --- | --- | --- |
| QA-AQ2-01 | **PASA** | Archivadas › Consolidadas › `QA-AQ-09`: 2 tarjetas cerradas (la entrada del tiquete `2026T00021` y la guía `2026S00003`), 2 pagos con su «Cobro», Pagado $ 50.000, Pendiente $ 0 y «Sin retenciones» | `qa-aq2-01-*` |
| QA-AQ2-02 | **PASA** | El grupo de un solo servicio `QA-AQ-02` (Archivadas › Báscula; `2026T00019` y `2026T00020`): 2 tarjetas, 2 pagos con la columna «Cobro», Pagado $ 50.000. «Anular pago» está deshabilitado en cada cobro con el aviso «No se puede anular el único pago de una factura de contado que ya tiene N.º SIIGO.», así que su diálogo no se pudo abrir (§5). No se anuló ningún pago | `qa-aq2-02-*` |
| QA-AQ2-03 | **PASA** | Borrador a crédito de montacargas `QAC101` ($ 178.500). Detalle bajo la tabla | `qa-aq2-03-*` |
| QA-AQ2-04 | **PASA (emitida)** | Período `2026INSP00001` de $ 0 del cliente de prueba con 3 retenciones: «Para facturar 3 de 3», «Facturar $ 0» habilitado y el aviso de que una factura de $ 0 no lleva retenciones. Con la corrección `e22168a`, el resumen dice «Retenciones $ 0». Al emitir, `PATCH …/issue` devolvió 200; por API queda `Approved`, total 0, `isZeroValue`, `withholdings: []` y `withholdingTotal` 0 | `qa-aq2-04-*` |
| QA-AQ2-05 | **PASA** (la contado pagada) | Tiquete `2026T00003`: «Para facturar 2 de 3» (destinatario, fecha y N.º SIIGO), la línea informativa «Factura de contado ya pagada: los valores no se modifican.» y sin el requisito de las líneas. Ningún `p-message`, botón deshabilitado; se cerró con «Cancelar». La tasa vencida no se preparó (§5) | `qa-aq2-05-*` |
| QA-AQ2-06 | **PASA** | «Nueva salida» (`/foreign-trade/exits/new`): «Para emitir la guía 0 de 7», ítems en ámbar con «— ir al campo», botón deshabilitado con la nota. «Tipo de salida — ir al campo» enfoca la primera opción. Sin cambio visible frente a antes | `qa-aq2-06-*` |
| QA-AQ2-07 | **PASA** | T1 «Facturar en grupo». Detalle bajo la tabla | `qa-aq2-07-*` |
| QA-AQ2-08 | **PASA** | T2 «Incluir otros cobros del cliente», con dos borradores a crédito del mismo cliente armados por la app. Detalle bajo la tabla | `qa-aq2-08-*` |
| QA-AQ2-09 | **PASA** | T3 en «Reajuste anual» y en «Aplicar tarifa a varios» (paso 2). Detalle bajo la tabla | `qa-aq2-09-*` |
| QA-AQ2-10 | **PASA** | T5 «Vigencia» en las tarifas del cliente y T4 en la lista de empaque. Detalle bajo la tabla | `qa-aq2-10-*` |

**QA-AQ2-03, el crédito incompleto.**
- Al abrir: «Para facturar 4 de 5» bajo «Cancelar». «N.º SIIGO — ir al campo» enfoca el campo con el borde de inválido.
- Con «Persona no registrada» como destinatario: 3 de 5, con el destinatario en ámbar.
  - Los campos quedan con el borde rojo, sin texto de error debajo y sin ningún `p-message`.
  - El botón está deshabilitado, con la nota «Se habilita cuando todos los requisitos estén completos.».
- Con el destinatario y el N.º SIIGO completos: 5 de 5, y el botón se habilita.
- Con una línea en 0:
  - «Valores de las líneas mayores que cero» queda pendiente;
  - desaparece el requisito de las retenciones;
  - sale la línea informativa en azul;
  - la sección de retenciones avisa «Una factura de $ 0 no lleva retenciones.».
- Se restauraron los valores y se cerró con «Cancelar». No se emitió.

**QA-AQ2-07, T1 «Facturar en grupo».**
- Abre con «8 cobros marcados $ 304.750», preseleccionados para el «Facturar a» Consumidor final.
- Los filtros van en la fila de la columna: Servicio y Fecha (listas) y «Facturar a» (texto).
- «Facturar a» = «Cobro Ejemplo» oculta cobros y deja los 8 marcados.
- Servicio «Guía de salida» deja 3 filas. Al marcar `2026S00007`, el contador pasa a 9.
- «Limpiar filtros» muestra todo de nuevo, con 9 marcados por $ 329.750.
- Se cerró con «Cancelar».

**QA-AQ2-08, T2 «Incluir otros cobros del cliente».**
- Desde «Facturar» del primer borrador, la tabla muestra 2 candidatos: el otro montacargas `QAC101` y el almacenamiento de `2026BA00001` por $ 59.500.
- Servicio «Almacenamiento» con «Seleccionar todos» marca solo la fila visible: «1 cobro incluido $ 59.500».
- Con «Depósitos» = «BA00017», el marcado oculto se conserva.
- El rango de fecha 09/12–11/12 deja solo el montacargas. «Seleccionar todos» lo agrega: 3 líneas, $ 333.200.
- Se cerró con «Cancelar», sin emitir.

**QA-AQ2-09, T3.**
- En «Reajuste anual»:
  - «Usa el modelo» y «Solo marcados» van encima de la tabla, y el filtro, en la columna «Cliente».
  - «QA Modelos» deja 5 clientes.
  - La casilla del encabezado marca los 5, con el aviso «Desmarcar los 5 clientes del filtro» y el contador «5 clientes marcados».
- «Aplicar tarifa a varios», con el modelo «$ 50.000 fijo + papelería»: el paso 2 tiene el mismo filtro y los mismos interruptores.
- Ambos se cancelaron; no se aplicó nada.

**QA-AQ2-10, T5 y T4.**
- **T5, las tarifas del cliente** (un cliente de prueba expandido).
  - «Vigencia» arranca en Vigente y Programada, y la consulta pide `status=Current,Scheduled`.
  - Al agregar «Terminada» pide `Current,Scheduled,Ended` y aparece «Limpiar filtros».
  - Ese cliente no tiene tarifas terminadas, así que no salieron filas nuevas; lo cubre la spec.
- **T4, la lista de empaque** (depósito `2026BA00018`, «Agregar de la lista de empaque»).
  - Los filtros de texto están en Código, Descripción y Producto.
  - La consulta es `packing-list-items?importerId=…&status=Active&all=true`, sin `search`.
  - Se marcó un artículo. Con «zzz» en Descripción sale «Ningún artículo con estos filtros.» y el botón sigue en «Agregar 1».
  - Se canceló.

En la consola solo quedaron los dos 400 del refetch de QA-AQ2-04 (§4) y un 404 de una consulta de la propia QA a una ruta equivocada.

## 3. Defectos

| ID | Severidad | Qué pasaba | Corrección | Estado |
| --- | --- | --- | --- | --- |
| [`DEF-F11-039`](../../qa/resultados/defectos/DEF-F11-039.md) | MINOR | La fila expandida de un grupo mostraba solo la factura de la fila, no todos sus cobros | FE `87fe1df` (FE-1): `useInvoiceDetails` lee el detalle de cada cobro, y `InvoiceTableExpansion` los reúne | Verificado (QA-AQ2-01 y 02) |
| [`DEF-F11-040`](../../qa/resultados/defectos/DEF-F11-040.md) | MAJOR | «Facturar $ 0» quedaba deshabilitado si el cliente tenía retenciones | FE `87fe1df` (FE-1): la regla de retenciones exige un total mayor que 0 y la factura se envía con `withholdings: []`. FE `e22168a` (fase I): el resumen dice «Retenciones $ 0» | Verificado (QA-AQ2-04, emitida) |

No salió ningún defecto nuevo. El «− $ 0» del resumen se corrigió dentro de `DEF-F11-040`.

## 4. Observaciones para el usuario

- **«Vigencia» dice «2 seleccionados»** en lugar de los rótulos. Es el comportamiento previo de `AppDataTableFilter` (`max-selected-labels=1`), igual que el estado en Facturas.
- **La casilla del encabezado queda en la fila de filtros** en T1 y T4. Es la ubicación que le da PrimeVue con `filterDisplay="row"`.
- **«Anular pago» en los grupos** está siempre deshabilitado en los datos locales. Todos los grupos son de contado y tienen N.º SIIGO, y rige la regla previa del único pago. Revisados por API: `234235645123`, `QA-AQ-09`, `QA-AQ-02`, `56756w657` y `5434345645`.
- **Un 400 en la consola al emitir.** Justo después de emitir, el refetch de `GET …/issue-draft` de esa factura devuelve 400 («Solo se facturan borradores o facturas de contado sin N.º SIIGO.»). No se ve en la pantalla, y el aviso de éxito sale igual.
- **La insignia «Retenciones 3»** de la sección se mantiene en una factura de $ 0. Las filas se conservan, como pide D4, pero no se envían.
- **En el período de $ 0 de almacenamiento**, «Incluir otros cobros del cliente» también ofrece los dos borradores de montacargas de QA-AQ2-08 (3 candidatos).

## 5. Desvíos

1. **Dos correcciones en la fase I**, cada una con su prueba:
   - `861e768` corrige la spec de los errores no manejados;
   - `e22168a` quita el «− $ 0» (D4 gana, `DEC-002`).
2. **QA-AQ2-02 usó el grupo de un solo servicio que ya existía** (`QA-AQ-02`), en lugar de armar uno nuevo. El diálogo de «Anular pago» no se abrió porque la regla previa lo deshabilita (§4). Lo cubre la spec de FE-1.
3. **La tasa vencida de QA-AQ2-05 no se preparó.** El bloqueo (`InvoiceTrmGuard`) exige un depósito sin la TRM de la semana de su ingreso, y prepararlo pedía un depósito nuevo o tocar las tasas vigentes. Lo cubre la spec de FE-1.
4. **La QA se hizo con la sesión `admin`,** que ya estaba abierta en el navegador, y no con `facturacion`.

## 6. Fusión propuesta (no ejecutada)

La fusión espera la aprobación del usuario en la sesión orquestadora. La rama trae los ajustes de la demo (`DEC-109`) y de sus dos QA (`DEC-110` y `DEC-111`). Se corre en cada repo.

En `Backend/wms-api`:

```bash
git checkout develop && git pull --ff-only origin develop && git merge --no-ff ac/ajustes-demo-facturacion -m "merge: ajustes de la demo a Facturación y de sus dos QA en develop (DEC-109, DEC-110, DEC-111)" && git push origin develop
```

En `Frontend/wms`:

```bash
git checkout develop && git pull --ff-only origin develop && git merge --no-ff ac/ajustes-demo-facturacion -m "merge: ajustes de la demo a Facturación y de sus dos QA en develop (DEC-109, DEC-110, DEC-111)" && git push origin develop
```

El próximo despliegue a staging no cambia con este plan y también necesita la aprobación del usuario. Lleva:
- la migración `FlexibleGroupsAndExitBlock`;
- la etiqueta `v1.0.0-rc.1` en los dos repos;
- la revisión de los 103 plazos en 0 (D34).

## 7. Datos de prueba que quedan en `wmsdb`

- **Dos borradores a crédito de montacargas `QAC101`** del cliente de prueba «Cliente Cobro Ejemplo», sin emitir, para la QA del usuario:
  - **$ 178.500, del 07/12.** Se terminó el uso que ya estaba en curso (horómetro 100 a 102).
  - **$ 95.200, del 10/12.** Es un uso nuevo (horómetro 200 a 201, valor $ 80.000 + IVA).
- **La factura de $ 0 del período `2026INSP00001`**, emitida (`Approved`).

## 8. Documentos

- **`contexto/decisiones.md`:** nueva `DEC-111`. Las viñetas de `DEC-110` sobre los modales (D8 y D9) y la fila expandida (D10 y D11) quedan marcadas «enmendado por `DEC-111`».
- **`contexto/convenciones-tecnicas.md` §3, «Filtros»:**
  - la regla D7, con sus ejemplos y exclusiones;
  - `useColumnFilters` y `mergeVisibleSelection`.
- **`contexto/patrones-de-interfaz.md`, PI-32:**
  - `AppRequirementList`, compartido por «Facturar» y «Nueva salida»;
  - «Para facturar · k de n» bajo «Cancelar»;
  - la prop `errorText` de `AppRecipientPicker`.
- **`contexto/estado.md`:** el hito del 2026-12-10, y el pendiente 16 con `DEC-111`.
- **`planes/README.md` y el plan:** la fase I, cerrada salvo la fusión (§5 y §9 del plan).
- **`qa/resultados/defectos/`:** las fichas `DEF-F11-039` y `DEF-F11-040` y sus filas en `INDICE.md`.

## 9. Pendientes

- **La QA del usuario en local.** El API (5281, `c983427f`) y el frontend (3000) quedan corriendo.
- **La fusión en `develop` y el despliegue,** con su aprobación.
