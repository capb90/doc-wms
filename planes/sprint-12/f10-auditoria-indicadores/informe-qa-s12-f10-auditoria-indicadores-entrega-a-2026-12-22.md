# Informe de I-1 — f10 Auditoría e indicadores, entrega A (Auditor y Auditoría)

> **Fecha de corte:** 2026-12-22. **Plan:** `plan-cerrado-s12-f10-auditoria-indicadores-2026-12-22.md`, fase I-1. **Decisiones:** `DEC-126`, `DEC-129`.
> **Código probado:** rama `s12/f10-auditoria-indicadores`, BE `c0a07742` y FE `a78a07e9`, más los cambios de I-1 (BE `49af00ff`, FE `2acc885a`). `develop` no avanzó desde que salió la rama.
>
> **Ambiente:** local. Nunca staging.
> - Base temporal `wmsdb_f10_qa`, copia de la `wmsdb` local, con `AddAuditorRoleAndAuditDossiers` aplicada. Se borró al terminar.
> - API en `localhost:5302` y frontend en `localhost:3022`, arrancados por esta sesión y ya apagados.
> - Correos en un sumidero local (`axllent/mailpit`), comprobado antes del primer caso. Ninguno salió del equipo.
> - Navegador real con inicio de sesión real, a 1440 × 900 y, en los casos «M», a 375 × 812.
>
> **Usuarios:** los de prueba por rol de `Frontend/wms/README.md` y un Auditor inventado, sembrado desde el entorno del proceso. Sin contraseñas en este documento.
> **Datos:** inventados. **Evidencias:** `evidencias/`, con prefijo `qa12-f10-NNN-`.
> **Estado:** los 32 casos en PASA. Cuatro defectos encontrados y corregidos en la rama. **Falta la QA del usuario.** Sin fusión en `develop`, sin etiqueta y sin despliegue.

## 1. Compuertas

Suites completas sobre el código final de la rama.

| Compuerta | Antes | Ahora | Resultado |
| --- | --- | --- | --- |
| `dotnet build Wms.sln` | 0 errores | **0 errores**; ningún aviso en los archivos tocados | Verde |
| `dotnet ef migrations has-pending-model-changes` | limpio | **limpio** | Verde |
| `dotnet test Wms.Tests` | 4.889 (BE-3) | **4.895 / 4.895** | Verde |
| `dotnet test Wms.IntegrationTests` | 1.719 (BE-3) | **1.719 / 1.719** | Verde |
| `yarn test --maxWorkers=3` | completa, no medida en FE-1 ni FE-2 | **2.501 / 2.501 en 327 archivos** | Verde |
| `yarn typecheck` | 0 | **0** | Verde |
| `yarn lint` de lo tocado | — | **0 errores** | Verde |
| `yarn lint` completo | 394 errores y 555 avisos (f09) | **394 errores y 553 avisos** | Sin nuevos |
| `yarn build` | código 0 | **código 0**; el resultado se abrió en el navegador | Verde |

La integración corrió en tres grupos disjuntos a la vez: 393 + 608 + 718.

## 2. Lo que hizo la fase

- **Conectó los cuatro servicios** de la Auditoría, con 50 eventos por carga. «Auditoría» quedó en el menú del Auditor y `/auditor/audit` en `OUTSIDE`.
- **Borró la auditoría vieja** del frontend (§4.3, columna A) después de repetir la búsqueda: página, módulo y pruebas. Vació `PENDING_REMOVAL` y `PENDING_REMOVAL_ROUTE`.
- **Conservó** `shared/http/pending-integration.ts`: lo usa FE-3 y lo borra I-2.
- **No agregó migraciones.**

### Defectos encontrados y corregidos

| N.º | Caso | Qué pasaba | Cómo quedó | Prueba |
| --- | --- | --- | --- | --- |
| 1 | 013 | La lista del buscador cortaba la quinta sugerencia | Las cinco se ven completas, con el total | `dossier-components.spec.ts` |
| 2 | 015, 020 | Las observaciones de los cobros de solo báscula y de montacargas mostraban un Id interno | El texto sale sin el Id, también en lo ya guardado (D28) | `AuditValueFormatterTests` |
| 3 | 019 | Con dos retenciones, los dos cambios decían solo «Porcentaje» | «Porcentaje · Retención en la fuente» y «Porcentaje · ReteICA». Vale para lo que se guarde desde ahora | `AuditEventBuilderTests` |
| 4 | 028 | En el PDF, el título de un evento podía quedar solo al pie de la página | El título baja con su tabla | Revisado en el PDF; sin prueba automática |

## 3. Tiempo de la migración (R10)

Medido en un PostgreSQL 18 temporal, con 500.000 filas de auditoría inventadas (340 MB), el volumen de D64.

| Paso | Tiempo |
| --- | --- |
| `dotnet ef database update` completo | 2,2 a 2,6 s |
| Cada `ALTER TABLE` | 0 a 2 ms |
| Índice por expediente (GIN) | 54 a 69 ms; pesa 584 kB |
| Índice por usuario y fecha | 53 a 58 ms; pesa 3,4 MB |
| Espera máxima de un guardado simultáneo | 113 a 133 ms (mediana 5,2 ms) |

**Conclusión:** en local es corta. Se mantiene la recomendación del plan de correr `migrate` sin operación, porque el servidor es más lento y su volumen real no se consultó.

## 4. QA (QA12-F10-001 a 032)

«Pantalla» es el navegador contra el API real. «Integración» es la prueba automática que el plan pide para los casos «I».

| Caso | Resultado | Qué se vio | Cómo | Evidencia |
| --- | --- | --- | --- | --- |
| 001 | **PASA** | Al reiniciar con las mismas claves no se crea otro Auditor ni cambia su contraseña | Integración y arranque real | — |
| 002 | **PASA** | El primer ingreso obliga a cambiar la contraseña y después abre su inicio | Pantalla | `002-*` |
| 003 | **PASA** | Solo «Auditoría» en el menú; la barra, sin placa, lector, ayuda ni avisos. A 375 px, igual | Pantalla, 1440 y 375 | `003-*` |
| 004 | **PASA** | Las cinco rutas dan «Acceso Denegado»; `/` lleva a `/auditor/audit` | Pantalla | `004-*` |
| 005 | **PASA** | 403 en todo lo no declarado, también en la conexión de avisos | Integración | — |
| 006 | **PASA** | Los seis roles: sin ítem en el menú, «Acceso Denegado» y 403 del API, también Administración | Pantalla y API | `006-*` |
| 007 | **PASA** | Administración no ve al Auditor en la lista (16 usuarios), ni al buscarlo, ni en los roles, ni en los destinatarios de avisos | Pantalla | `007-*` |
| 008 | **PASA** | 404 en las cuatro acciones; 400 al asignar su rol | Integración | — |
| 009 | **PASA** | Un correo al Auditor, ninguno a Báscula ni al que no existe, con la misma respuesta. El enlace sirve | Pantalla y correo | `009-*` |
| 010 | **PASA** | Cambia solo el correo. Con el correo de otro usuario no cambia nada y el API arranca | Integración y arranque real | — |
| 011 | **PASA** | 120 avisos de los cuatro niveles (40 de información, 47 de advertencia, 30 de error y 3 de acción requerida): ninguno para el Auditor. Sus únicos correos son los dos de recuperación | Correo y base | — |
| 012 | **PASA** | Los tres diálogos con los textos nuevos y sin la palabra «auditoría» | Pantalla | `012-*` |
| 013 | **PASA** (corregido) | Encuentra por parte del número, placa, nombre con y sin tilde y NIT. Cinco sugerencias y «5 de 9 depósitos». El tiquete de ingreso no sale | Pantalla, 1440 y 375 | `013-*` |
| 014 | **PASA** | 17 eventos de 5 usuarios, uno por guardado, con hora, usuario, rol, antes → después y motivo. A 375 px no se desplaza de lado | Pantalla, 1440 y 375 | `014-*` |
| 015 | **PASA** (corregido) | El producto borrado conserva su nombre; ningún Id a la vista | Pantalla | `015-*` |
| 016 | **PASA** | «Anuló la factura», con su motivo y la nota crédito, en los tres depósitos y en el tercero; en «Usuario», un solo evento con sus enlaces y «y 1 más» | Pantalla | `016-*` |
| 017 | **PASA** | 13 marcados de 17; el registro inicial siempre se ve; «3 eventos ocultos por el filtro» | Pantalla | `017-*` |
| 018 | **PASA** | Usuario y fechas juntos: 7 de 17; sin coincidencias: 0 de 17 y su mensaje. Al quitarlos vuelven los 17 | Pantalla | `018-*` |
| 019 | **PASA** (corregido) | Un evento por cambio: correo, retenciones, plazo de pago y tarifa. Todos resaltados menos el correo | Pantalla | `019-*` |
| 020 | **PASA** (corregido) | Historia completa, con repesaje y cobro; se halla por número y por placa | Pantalla | `020-*` |
| 021 | **PASA** | 12 eventos en 8 expedientes; el enlace abre el depósito y «atrás» regresa | Pantalla | `021-*` |
| 022 | **PASA** | «Administración · Parámetros» y «Configuración», sin enlace | Pantalla | `022-*` |
| 023 | **PASA** | «Datos al empezar la historia», con el peso anterior al cambio, y el aviso de una línea | Pantalla | `023-*` |
| 024 | **PASA** | «Llegó del sistema anterior el 22/12/2026» en el depósito y en el tercero | Pantalla | `024-*` |
| 025 | **PASA** | Lo hecho antes conserva Facturación; lo hecho después sale con Vigilancia | Pantalla | `025-*` |
| 026 | **PASA** | 131 eventos, de 50 en 50, sin repetidos ni saltos | Pantalla | `026-*` |
| 027 | **PASA** | La página y los dos endpoints viejos dan 404; Administración no tiene «Auditoría» | Pantalla y API | `027-*`, `006-admin-menu` |
| 028 | **PASA** (corregido) | El PDF baja con y sin filtro, con quién lo generó, fecha y hora, y se llama `auditoria-deposito-2026BA00100-2026-12-22.pdf` | Pantalla y PDF | `028-*` |
| 029 | **PASA** | Sale el mensaje de C12-F10-04 | Integración | — |
| 030 | **PASA** | Cada grupo del Anexo A deja su evento | Integración | — |
| 031 | **PASA** | 14 movimientos de inventario y las impresiones de etiqueta, guía, tiquete y depósito: ninguna fila nueva. Las viejas siguen. La carga del legacy, por integración | Integración y base | — |
| 032 | **PASA** | El cierre de períodos no deja filas | Integración | — |

### Anexo B: comandos que la suite no ejecuta

Se ejecutaron contra el API y se leyeron en pantalla (`anexo-b-deposito`): roles y cuentas bancarias del tercero, usuario y proveedor nuevos, documento del depósito, fecha del pesaje, autorización de salida, cierre del tiquete, ubicar, mover y liberar mercancía, activar y desactivar una tarifa general, lista de empaque, carga de ciudades y ajuste de inventario. Las frases salen como en el Anexo B y sin Ids; el número de cuenta sale oculto («•••• 2222»).

**No se vieron en pantalla:** `RegisterAutomaticExchangeRate`, porque consulta un servicio externo, y `GenerateGlobalDispatchGuide`, que solo corre dentro del pesaje de una salida global. Sus frases tienen prueba.

### Lista de revisión de patrones, con datos reales

Se repitió la de FE-2 y no cambió ningún punto. La 8 queda cumplida: buscar y descargar ya funcionan. La 22, también: menú de un nivel y PDF con el encabezado y el pie del cliente. Frente al tablero del depósito, la fecha de registro de la franja va sin hora; la hora está en la línea de arriba.

## 5. Preguntas para la QA del usuario

**P1. ¿La llegada del camión debe salir también en la historia del depósito?**
- **Hoy:** «Registró la llegada del camión» sale en el tiquete de solo báscula, debajo del registro inicial aunque ocurrió antes. En el depósito no sale; ese evento solo se ve en «Usuario».
- **Tablero aprobado del depósito:** empieza en «Registró el ingreso en Báscula». No trae la llegada del camión ni su salida.
- **Diferencia:** la salida del camión sí sale en el depósito construido, aunque el tablero no la trae. El Auditor ve cuándo se fue el camión, pero no cuándo llegó.
- No se cambió nada: es una decisión del usuario.

## 6. Observaciones

No incumplen un caso y el plan no dice cómo resolverlas. No se cambiaron.

1. **«Registró la salida del camión» sale sin detalle** desde la pantalla de Vigilancia: el Anexo A no incluye la hora de salida entre los datos.
2. **«Agregó el levante» sale dos veces:** una al registrar el número y otra al asignarle cantidad y peso. La segunda muestra además «N.º de levante · N.º de levante», de un valor a «—».
3. **Al mover o liberar mercancía se ve la cantidad, pero no de qué ubicación salió.** Al mover sí se ve la de llegada.
4. **El cobro del ingreso es largo:** unas 17 líneas entre factura, pago y tiquete.
5. **Textos menores:** el país del vehículo sale como código («CO») y la frase de un parámetro lleva el punto dentro de las comillas.
6. **El PDF cuenta 16 eventos y la pantalla 17:** en el PDF, el registro inicial va aparte.

## 7. Qué debe probar el usuario

En local, con la rama `s12/f10-auditoria-indicadores` en los dos repos. `wmsdb` ya tiene la migración, pero no un Auditor.

1. **Crear el Auditor.** Arrancar el API con `Bootstrap__AuditorUsername`, `Bootstrap__AuditorEmail` y `Bootstrap__AuditorPassword` en el entorno, con valores propios (`Bootstrap__AuditorName` es opcional). No guardarlos en ningún archivo del repo.
2. **Entrar como Auditor,** cambiar la contraseña y ver que solo está «Auditoría».
3. **Abrir un depósito conocido** y leer su historia. Probar «Dinero y DIAN», el usuario, las fechas y «Descargar PDF».
4. **Abrir un tercero, un tiquete de solo báscula y un usuario.**
5. **Entrar como Administración** y confirmar que «Auditoría» ya no está y que el Auditor no aparece en Usuarios.
6. **Responder P1** y decir si alguna observación de §6 debe corregirse.

Lo anterior a la migración sale resumido en «Datos al empezar la historia». Para ver una historia completa conviene hacer una operación nueva.
