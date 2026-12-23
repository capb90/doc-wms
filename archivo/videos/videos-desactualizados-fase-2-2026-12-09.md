# Videos y manuales que la fase 2 deja desactualizados

> **Archivado el 2026-12-23.** Los videos y los manuales de esta lista se rehicieron en el sprint 12: `planes/sprint-12/videos-y-manual/plan-cerrado-s12-videos-y-manual-2026-12-22.md`.

> **Fecha:** 09/12/2026. **Origen:** plan cerrado del despliegue final, F5, paso 3 (`planes/sprint-11/despliegue-final/plan-cerrado-despliegue-final-fase-2-2026-12-03.md`, `DEC-106`, D25).
> **Código de referencia:** el desplegado en staging, Backend `develop` `f1b9f98e` · Frontend `develop` `2c007c1`.
> **Cómo se hizo:** comparando los títulos de `videos/guiones/guiones-video-tutoriales.md` y los manuales de `manuales/` con las pantallas que se recorrieron en staging el 09/12/2026 (QA-DF-04 a 07). No se volvieron a ver los videos ni se revisó cada subtítulo: la tarea de regrabación hace ese detalle.
> **Estado del Centro de ayuda:** `NUXT_PUBLIC_AYUDA_BASE_URL` está vacía en staging y `/ayuda` avisa que aún no hay videos (D17, D25). **El bucket de videos ya está borrado.** Regrabar queda fuera del despliegue final (§10 del plan).

Esta lista reemplaza, para la fase 2, a `videos-desactualizados-dec-029.md` y `videos-desactualizados-dec-057.md`: lo que esas listas pedían también queda cubierto por la regrabación.

## 1. Videos

| Serie | Videos | Estado | Qué cambió |
| --- | --- | --- | --- |
| 0 · Introducción | 0.1, 0.4, 0.5 | Desactualizados | Menú por rol con Trazabilidad, lector de etiquetas en la barra y encabezado nuevo |
| 0 · Introducción | 0.2 «Iniciar sesión y cambiar la contraseña temporal» | Desactualizado | Las cuentas de staging no piden cambio de contraseña al entrar |
| 0 · Introducción | 0.3 | Por revisar | Restablecer la contraseña desde Usuarios |
| 1 · Administración | 1.1 a 1.13 | Desactualizados en parte | Terceros con correo y teléfono en el tercero (`DEC-103`); Servicios, mínimos por modalidad (D22); Parámetros con la tasa automática; Umbrales de alertas; Prefijos y Tasas de cambio en Configuración → Generales |
| 2 · Acuerdos | 2.1 a 2.10 | Desactualizados | «Clientes y acuerdos», «Modelos de tarifa» y «Tarifas de servicios» reemplazan el módulo de acuerdos (`DEC-085`, `DEC-086`) |
| 3 · Facturación | 3.1 a 3.13 | Desactualizados | Pendientes con pestañas por servicio (`DEC-102`), «Facturar» con N.º SIIGO de contado (`DEC-098`), facturas como tabla (`DEC-100`), Archivadas, Pagos, grupos de facturas (`DEC-103`), papelería por período, depósitos sin tipo desde Pendientes |
| 4 · Vigilancia | 4.1 a 4.4 | Desactualizados | Ingreso en una sola pantalla con «En planta ahora» y «Movimientos de hoy»; Salida con «Registrar salida» y «Confirmar salida» |
| 5 · Báscula | 5.1 a 5.12 | Desactualizados | Cola con pestañas, «Atender» → Entrada, Salida o Solo pesaje; pasos Registro, Cobro, Tiquete y Repesaje; cobro con «pago inmediato» o «pendiente por facturar»; la salida ya no usa orden de cargue (5.9) |
| 6 · Bodega | 6.1 a 6.9 | Desactualizados | Entradas → Recepción; Salidas → Órdenes de salida con «Ejecutar salida» y firma del conductor (6.6) |
| 7 · Comercio Exterior | 7.1 a 7.15 | Desactualizados | Depósito por etapas (Entradas a Salidas), Acciones con etiqueta, tarjeta por vehículo y PDF en `V2`; levantes en tabla; **«Nueva salida» reemplaza la orden de cargue y la guía separadas** (7.10 a 7.13) |

## 2. Manuales y documentos para operarios

| Documento | Estado | Qué hacer |
| --- | --- | --- |
| `manuales/MANUAL_OPERACION_INGRESOS_Y_BASCULA.md` | Desactualizado (ya tenía aviso desde el 2026-10-23) | Reemplazado el 2026-12-22 por el capítulo 3 del manual de usuario; el viejo está en `archivo/manuales/` |
| `manuales/manual-modulo-facturacion.md` | Desactualizado (ya tenía aviso) | Reemplazado el 2026-12-22 por el capítulo 6 del manual de usuario; el viejo está en `archivo/manuales/` |
| `manuales/Manual_Usuario_WMS.pdf` | Desactualizado | Regenerar después de los manuales |
| `manuales/nota-operarios-hallazgos-2026-10-26.md` | Histórico | La reemplaza `manuales/nota-operarios-fase-2-2026-12-09.md` |
| `manuales/preguntas-frecuentes-operarios.md` | Por revisar | Varias respuestas hablan de órdenes de cargue y de la contraseña temporal |
| `manuales/mapa-flujo-camion.html` y `.pdf` | Por revisar | Comprobar los nombres de las etapas de la salida |
| `planes/sprints-anteriores/migracion-staging/resultados/guia-rapida-wms-sin-credenciales.pdf` | Desactualizado | Es de octubre; la guía vigente es `guia-pruebas-operarios.md` |
| `videos/Guiones_Video_Tutoriales_WMS.pdf` y `videos/guiones/guiones-video-tutoriales.md` | Desactualizados | La regrabación los actualiza primero, con los scripts de `Frontend/wms/tools/video-tutoriales/` |

## 3. Qué falta

- **Regrabar** las series 3 a 7 primero (las de los operarios) y luego 0 a 2.
- **Volver a publicar** los videos en un bucket nuevo y poner su dirección en `NUXT_PUBLIC_AYUDA_BASE_URL`.
- Ninguna de las dos cosas está en un plan todavía.
