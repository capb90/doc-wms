# Informe de I-2 — f10 Auditoría e indicadores, entrega B (Indicadores del negocio)

> **Fecha de corte:** 2026-12-22. **Plan:** `plan-cerrado-s12-f10-auditoria-indicadores-2026-12-22.md`, fase I-2. **Decisiones:** `DEC-126`, `DEC-129`.
> **Código probado:** rama `s12/f10-auditoria-indicadores`, BE `4e18a569` y FE `024c550c`, más los cambios de I-2 (BE `190293bb`, FE `afcf3de2`). `develop` no avanzó desde que salió la rama.
>
> **Ambiente:** local. Nunca staging.
> - Base temporal `wmsdb_f10_qa_b`, copia de la `wmsdb` local. Se borró al terminar.
> - API en el puerto 5303 y frontend en el 3023, arrancados por esta sesión y ya apagados.
> - Correos en un sumidero local (`axllent/mailpit`). Ninguno salió del equipo.
> - Navegador real con inicio de sesión real.
>
> **Usuarios:** los de prueba por rol de `Frontend/wms/README.md` y un Auditor inventado, sembrado desde el entorno del proceso. Sin contraseñas en este documento.
> **Datos:** inventados: dos años de facturación (624 facturas en la base), con anuladas, grupos, líneas a mano, guías de tres depósitos, pagos anulados y contado sin N.º SIIGO. **Evidencias:** `evidencias/`, con prefijo `qa12-f10-`.
> **Estado:** los 19 casos en PASA. Un defecto de la entrega A y un detalle visual, corregidos en la rama. **Falta la QA del usuario de las dos entregas.** Sin fusión en `develop`, sin etiqueta y sin despliegue.

## 1. Compuertas

Suites completas sobre el código final de la rama.

| Compuerta | Antes | Ahora | Resultado |
| --- | --- | --- | --- |
| `dotnet build Wms.sln` | 0 errores | **0 errores** | Verde |
| `dotnet ef migrations has-pending-model-changes` | limpio | **limpio** | Verde |
| `dotnet test Wms.Tests` | 4.970 (BE-5) | **4.970 / 4.970** | Verde |
| `dotnet test Wms.IntegrationTests` | 1.740 (BE-5) | **1.741 / 1.741** | Verde |
| `yarn test --maxWorkers=3` | 2.501 en 327 archivos (I-1) | **2.557 / 2.557 en 331 archivos** | Verde |
| `yarn typecheck` | 0 | **0** | Verde |
| `yarn lint` de lo tocado | — | **0 errores** | Verde |
| `yarn lint` completo | 394 errores y 553 avisos (I-1) | **394 errores y 553 avisos** | Sin nuevos |
| `yarn build` | código 0 | **código 0** | Verde |

La integración corrió en cuatro grupos disjuntos a la vez: 424 + 479 + 529 + 309.

## 2. Lo que hizo la fase

- **Conectó los cuatro bloques** (C12-F10-05 a 08) y los declaró en `INTEGRATED_SOURCES`.
- **Menú e inicio:** «Indicadores del negocio» va primero en el menú del Auditor y es su página de inicio. `/auditor/indicators` quedó en `OUTSIDE`.
- **Borró la columna B del frontend de §4.3** después de repetir la búsqueda: `reports/statistics.vue`, `useOperationalStatistics.ts`, su función del servicio y sus tipos. También `shared/http/pending-integration.ts`, que ya nadie usaba.
- **`chart.js` ya no se usa en `app/`.** El plan no pide quitar la dependencia: sigue en `package.json:39`.
- **No agregó migraciones.**

### Corregido en la fase

| N.º | Dónde | Qué pasaba | Cómo quedó | Prueba |
| --- | --- | --- | --- | --- |
| 1 | Auditoría, entrega A | Un pago a una factura vencida o con pago parcial salía en el depósito, pero no en la historia del tercero. Las líneas y las retenciones tampoco llegaban a él. El plan dice «como su factura» (Anexo A) y «las facturas y pagos en que es el Facturado a» (D40) | Van al depósito y al tercero. Vale para lo que se guarde desde ahora | `AuditDossierTests.PaymentAndWithholding_FollowTheirInvoice_ToTheDepositAndTheRecipient`; en `WeighingOnly_GoesToItsTicket` se corrigió lo que se esperaba del pago |
| 2 | Barra del período | Por debajo de 1200 px, al bajar de línea, quedaba una raya suelta antes de «Comparado con…» | Sin raya en esos anchos | Visto a 1024 px; sin prueba automática |

## 3. Contratos 05 a 08 contra el API real

Se validó cada respuesta con el esquema del frontend, sin campos desconocidos: con la base sin sembrar y con la sembrada, y con la historia de la auditoría sin empezar, a medias y completa.

| Período | Qué tiene de especial |
| --- | --- |
| 2026-12 y 2026 | En curso, comparados con los mismos días |
| 2026-11, 2026-10, 2026-09 | Cerrados |
| 2025-01 y 2025 | Primeros con datos: «Sin datos» antes |
| 2024-12 | Antes del primer dato |

- Un período futuro da 400 «Elige un período hasta hoy.», y uno mal escrito, 400 «El período no es válido.».
- Tiempos por HTTP con estos datos: de 3 a 125 ms.

## 4. QA (QA12-F10-033 a 051)

Las cifras esperadas se calcularon aparte, con SQL directo sobre la base, y se compararon con la pantalla en diciembre, noviembre, 2026 y 2025.

| Caso | Resultado | Qué se vio | Cómo | Evidencia |
| --- | --- | --- | --- | --- |
| 033 | **PASA** | El Auditor cambia su contraseña y llega a los Indicadores. `/reports/statistics` da «Página no encontrada» para Facturación y «Acceso Denegado» para el Auditor | Pantalla | `033-*` |
| 034 | **PASA** | **2026: $ 552.406.015,45** en Facturación anual y $ 552.406.015 en los Indicadores. **2025: $ 440.603.985,50** y $ 440.603.986. Los seis servicios suman lo facturado | Pantalla y API | `034-*` |
| 035 | **PASA** | Un pago de $ 1.000.000 sube lo cobrado y baja lo por cobrar en ese valor. Uno de $ 500.000 anulado deja las cifras como estaban. El contado sin N.º SIIGO suma en cobrado y no en facturado | API; un pago de $ 250.000, también en pantalla | `033-inicio-1440`, `anchos-768` |
| 036 | **PASA** | **Hoy: $ 94.113.170,27** al sumar los saldos de las cinco pestañas de Facturas, igual que «Por cobrar». Los pagos de diciembre no cambian el cierre de noviembre | Pantalla y API | `036-*` |
| 037 | **PASA** | Cada vencimiento en su tramo | Integración (BE-4) | — |
| 038 | **PASA** | «Comparado con los mismos días: 01/11/2026 al 22/11/2026 · saldos al 30/11/2026»; en 2026, del 01/01/2025 al 22/12/2025 y saldos al 31/12/2025 | Pantalla | `033-inicio-1440`, `034-indicadores-2026` |
| 039 | **PASA** | ▲ y ▼ en verde o rojo según D62, y en gris lo que no se juzga; «—» cuando el anterior es cero; «Sin datos» cuando no existe | Pantalla | `038-*`, `034-indicadores-2025` |
| 040 | **PASA** | Diez y «Otros 7 clientes» en noviembre, que suman $ 75.892.592. «Consumidor Final», sin registrar, sale agrupado en diciembre | Pantalla | `038-*` |
| 041 | **PASA** | Noviembre: entran 349 t, salen 73,5 t y «6 salidas sin peso no suman». No cuentan el migrado al entrar ni el solo báscula | Pantalla | `041-*` |
| 042 | **PASA** | 18 depósitos activos y 21,2 días al 30/11, contando uno que salió después del cierre | Pantalla | `046-noviembre-*` |
| 043 | **PASA** | «Por tipo» y «Por producto» con el mismo total (785 t); cinco y «Otros» en 2026 | Pantalla | `041-*`, `043-*`, `048-*` |
| 044 | **PASA** | Las tres columnas suman los eventos del expediente en las 10 filas revisadas: diciembre, noviembre y 2026 | Pantalla y API | `045-*`, `046-*` |
| 045 | **PASA** | El usuario abre su expediente con el mismo período; no hay otro enlace; «atrás» vuelve al mismo período | Pantalla | `045-*` |
| 046 | **PASA** | «Sin datos en noviembre de 2026. Desde el 22/12/2026» y, en el mes partido, «Desde el …». Un mes completo no lleva aviso y muestra los totales anteriores | Pantalla; la fecha de inicio se movió en la base temporal | `046-*` |
| 047 | **PASA** | Noviembre: 4 guías, 13 montacargas y 13 papelerías, $ 8.009.690, 10,6 % de lo facturado | Pantalla | `046-noviembre-*` |
| 048 | **PASA** | Doce meses y cinco años; semanas (1–7 a 29–30) y meses. Cada gráfica lleva su resumen y su tabla para el lector de pantalla | Pantalla | `046-*`, `048-*` |
| 049 | **PASA** | Bloques uno debajo del otro, sin desplazar la página de lado; la tabla de Personal se desplaza de lado | Pantalla, 375 px, claro y oscuro | `049-*` |
| 050 | **PASA** | Con «Mercancía y operación» en error, los otros tres se ven. «Reintentar» lo recupera | Pantalla; se quitó una tabla en la base temporal | `050-*` |
| 051 | **PASA** | La consulta más lenta, Personal por año, tarda 1.099 ms con el volumen de D64 | Medición de BE-5 | — |

En la captura de 050 el mensaje es técnico porque el API local corre en modo de desarrollo. Fuera de ese modo dice «Ocurrió un error interno inesperado.».

### Anchos y modos

| Ancho | Claro | Oscuro | Resultado |
| --- | --- | --- | --- |
| 375 | Sí | Sí | Una columna; nada se sale |
| 768 | Sí | — | Una columna; las cifras, de a dos |
| 1024 | Sí | Sí | Igual, con el menú abierto |
| 1199 | Sí | — | Igual |
| 1440 | Sí | Sí | Dos columnas, como el tablero |

Un nombre de cliente largo se corta con «…» y se lee completo al pasar el mouse.

### Repaso de la entrega A

| Caso | Resultado | Qué se vio |
| --- | --- | --- |
| 003 | **PASA** | El menú tiene solo «Indicadores del negocio» y «Auditoría»; la barra, sin placa, lector, ayuda ni avisos |
| 014 | **PASA** | Repaso corto con un depósito ya existente: corrección de peso, observaciones, «Nacionalizado» y levante, con usuario, rol, antes → después y motivo. No se repitió el recorrido completo de I-1 |
| 021 | **PASA** | Los eventos del usuario; el enlace abre el depósito y «atrás» regresa |
| 028 | **PASA** | El PDF baja con y sin filtro, con quién lo generó, fecha y hora, y se llama `auditoria-deposito-2026BA00063-2026-12-22.pdf` |

### Lista de revisión de patrones, con datos reales

- **Cumplen:** 1, 3, 8, 13, 17, 22, 23 y 24. La tabla de Personal ordena por cantidad de operaciones (6 bis, reporte).
- **No aplican:** los demás. La página no tiene acciones por registro, formularios ni modales, y el Auditor no trabaja en el celular (25).

## 5. Preguntas para la QA del usuario

**P1. ¿Se entiende la nota «25 salidas sin peso no suman»?**
- **Cómo se lee:** debajo de «Toneladas que salen 71,1 t». En noviembre dice «6 salidas sin peso no suman».
- **Qué junta:** las salidas de patio, que nunca pasan por la báscula, y las confirmadas que aún no se han pesado. En diciembre son 2 de patio y 23 sin pesar; en noviembre, 4 y 2.
- **El riesgo:** el Auditor puede leerla como un descuido, aunque una salida de patio es normal.
- No se cambió nada: D57 pide un solo número.

Sigue abierta la P1 del informe de la entrega A: si la llegada del camión debe salir también en la historia del depósito.

## 6. Observaciones

No incumplen un caso. No se cambiaron.

1. **La gráfica por año muestra $ 0 en los años anteriores al primer dato,** mientras las tarjetas dicen «Sin datos».
2. **Dos productos con el mismo nombre salen como dos filas iguales** en «Por producto». En los datos locales hay dos «Cebolla».
3. **Los pagos guardados antes de la corrección 1 no aparecen en el tercero.** En staging no afecta, porque la auditoría por expediente aún no se ha desplegado.
4. **`chart.js` quedó sin uso.** Quitarlo es un cambio aparte.

## 7. Qué debe probar el usuario

En local, con la rama `s12/f10-auditoria-indicadores` en los dos repos. `wmsdb` ya tiene la migración, pero no un Auditor.

1. **Crear el Auditor,** si no lo hizo para la entrega A: arrancar el API con `Bootstrap__AuditorUsername`, `Bootstrap__AuditorEmail` y `Bootstrap__AuditorPassword` en el entorno, con valores propios. No guardarlos en ningún archivo del repo.
2. **Entrar como Auditor** y ver que llega a «Indicadores del negocio».
3. **Recorrer «Mes» y «Año»** y leer cada bloque. Fijarse en la nota de salidas sin peso (P1).
4. **Comparar un año** con Facturación anual, entrando como Facturación. Debe dar la misma cifra.
5. **Comparar «Por cobrar» de hoy** con los saldos de Facturas.
6. **Pulsar un usuario en Personal,** contar sus eventos y volver con «atrás». Personal cuenta desde el primer cambio guardado con la rama: antes dirá «Sin datos».
7. **Registrar un pago** y ver que sale en la historia del depósito y en la del tercero.
8. **Hacer también la lista de la entrega A** (§7 de su informe), si falta.
