# Dudas y preguntas para los operarios — fase 2 en staging

> **Fecha:** 09/12/2026. **Origen:** plan cerrado del despliegue final (`planes/sprint-11/despliegue-final/plan-cerrado-despliegue-final-fase-2-2026-12-03.md`), D27 de la enmienda del 2026-12-08 (`DEC-106`), escrito en F5.
> **Código en staging:** Backend `develop` `f1b9f98e` · Frontend `develop` `2c007c1`.
> **Para qué sirve:** llevar a la reunión con los operarios lo que el sistema no puede decidir solo. Cada pregunta dice de dónde sale y qué pasa hoy. Las respuestas se anotan en la columna «Respuesta» y, si cambian algo, pasan a un plan o a `contexto/decisiones.md`.
> **Fuentes:** la QA del 09/12/2026 (QA-DF-01 a 07, informe `planes/sprints-anteriores/migracion-staging/resultados/informe-despliegue-final-f5-2026-12-09.md`), los informes de F2 a F4 y la enmienda D20 a D31.

## 1. Facturación

### 1.1 Datos simulados (D20)

| # | Pregunta | Qué pasa hoy | Respuesta |
| --- | --- | --- | --- |
| FAC-01 | ¿Nos pueden entregar el NIT o la cédula real de los **224 terceros** que llevan un número simulado? | Llevan un número inventado: 133 NIT en el rango `99000…` y 91 cédulas en `99900…`. Un cliente del sistema anterior tiene un NIT real que también empieza por `99000`, así que la lista sale de la plantilla de terceros, no solo del rango | |
| FAC-02 | ¿Cuáles son los **porcentajes reales de retención** de cada cliente que retiene (47 retenciones)? | Llevan porcentajes de prueba: retención en la fuente 4 %, ReteICA 0,7 % y ReteIVA 15 % | |
| FAC-03 | ¿Qué clientes son **agentes retenedores** hoy? ¿Cambió alguno desde 2024? | Se cargaron los de la plantilla de capacitación | |

### 1.2 Mínimos y tarifas (D22, D23, D30)

| # | Pregunta | Qué pasa hoy | Respuesta |
| --- | --- | --- | --- |
| FAC-04 | ¿El **mínimo de Depósito por Inspección** es $ 168.000 por vehículo, igual que el de exportación? | Se cargó $ 168.000 (D22), que sigue la tarifa base de exportación (D49 de la plantilla) | |
| FAC-05 | ¿El mínimo de **perecederos** ($ 55.000) es el de la tarifa base de perecederos, o debe ser un mínimo aparte? | El sistema no tiene una modalidad de perecederos: el mínimo va en la tarifa base «Importación, perecedero Sí: $ 4.700 por tonelada, mín. $ 55.000 + papelería» (D23) | |
| FAC-06 | ¿El **montacargas** lleva IVA siempre, nunca o según el cliente? | Las tarifas se cargaron netas (tractomula $ 220.000 …); el IVA depende de la configuración del servicio | |
| FAC-07 | **Granos y tanqueros:** ¿qué depósitos o clientes van agrupados con estas tarifas ($ 15 por kilo y $ 291.200)? ¿Se factura por depósito o por grupo? | Las tarifas base existen, pero no hay agrupaciones definidas | |
| FAC-08 | ¿La **papelería, software y comunicaciones** ($ 15.000) se cobra en **cada período** de almacenamiento, también cuando se factura el mínimo? | Sí: el período de un depósito de importación con mínimo sale en $ 272.600 ($ 257.600 + $ 15.000). Se vio en 2023BA00001 y en el depósito de prueba | **Respondida en la demo del 10/12/2026 (`DEC-109`, D13 y D14):** solo en el **primer período** del depósito, también con el mínimo; las renovaciones no la llevan y los depósitos migrados no la pagan («ya la pagaron en el legacy»). Rige desde el próximo despliegue |
| FAC-09 | Un depósito que **entra y sale el mismo día**, ¿paga el período completo (el mínimo + papelería)? | Sí: el depósito de prueba de la QA entró y salió el 09/12/2026 y su período cerrado quedó en $ 272.600 | |
| FAC-16 | Hay **103 clientes activos con «Plazo de pago» en 0 días**: sus facturas a crédito vencen el mismo día y, con el bloqueo nuevo, una vencida hace más de 30 días frena sus salidas. ¿Qué plazo tiene cada uno? | La carga inicial dejó el plazo en 0; el alta nueva propone 30 (conteo de solo lectura en staging del 10/12/2026, `DEC-109` D34) | |

### 1.3 Depósitos migrados

| # | Pregunta | Qué pasa hoy | Respuesta |
| --- | --- | --- | --- |
| FAC-10 | ¿Qué **tipo de mercancía y cliente** llevan los **106 depósitos** migrados que no los tienen? ¿Lo completa Comercio Exterior o Facturación? | No empiezan período hasta que se les asigne. Asignarlo desde Pendientes → «Ver depósitos» crea o recalcula el período en Borrador (QA-DF-06) | |
| FAC-11 | El **2024BA00091** tiene tarifa «Por vehículo» y no tiene vehículos. ¿Cuánto se le debe cobrar por período? | Factura el mínimo de Importación, $ 257.600 con IVA, con la advertencia en la línea; se corrige a mano en cada período (decisión del 03/12/2026) | |
| FAC-12 | ¿Los períodos de los migrados deben arrancar el día del corte (08/12/2026 en staging) o en otra fecha en producción? | Arrancan el día siguiente al corte | |

### 1.4 Cobros del día

| # | Pregunta | Qué pasa hoy | Respuesta |
| --- | --- | --- | --- |
| FAC-13 | ¿Cuándo usan **«Pendiente por facturar»** en vez de **«Pago inmediato»** en báscula y guía? ¿Solo para clientes con crédito? | El operario lo escoge en cada cobro | |
| FAC-14 | ¿El N.º SIIGO se digita **el mismo día** del cobro de contado, o al final del día en grupo («Facturar en grupo»)? | Las dos formas existen | |
| FAC-15 | ¿Facturación también debe recibir el **correo de cambio de peso** en báscula? | Hoy le llega solo a los Administradores activos (D15, QA-DF-05) | |

## 2. Vigilancia

| # | Pregunta | Qué pasa hoy | Respuesta |
| --- | --- | --- | --- |
| VIG-01 | ¿Los **motivos de ingreso** están completos y con el nombre que usan? | Vienen del sistema anterior, sin tildes («Cargue mercancia importacion») | |
| VIG-02 | ¿A partir de cuántos días en planta un camión es una alerta? | Los umbrales los fijó el administrador (D24); la pantalla marca «≥ 2 d» y «≥ 5 d» | |
| VIG-03 | ¿Necesitan registrar el conductor en la portería, o basta con la placa? | Vigilancia registra placa, motivo y observaciones; el conductor lo registra Báscula | |

## 3. Báscula

| # | Pregunta | Qué pasa hoy | Respuesta |
| --- | --- | --- | --- |
| BAS-01 | En una **salida**, ¿a quién se le cobra la báscula por defecto: al cliente del depósito o al conductor? | La pantalla propone el tercero de la salida; el operario puede cambiarlo | |
| BAS-02 | En una salida, ¿el **país** del camión debe salir ya lleno con el del ingreso? | En la QA hubo que escogerlo otra vez | |
| BAS-03 | ¿Cuántas veces al día se cambia un peso con «Editar»? ¿Quién lo autoriza? | Cualquier operario de báscula puede, con motivo; el Admin recibe correo | |
| BAS-04 | ¿El registro de un camión se hace en 30 s o menos? (PRF-002) | Se mide con la guía, §10 | |

## 4. Bodega

| # | Pregunta | Qué pasa hoy | Respuesta |
| --- | --- | --- | --- |
| BOD-01 | ¿Las **fotos** de la mercancía en la salida deben ser obligatorias? | Son opcionales (hasta 5) | |
| BOD-02 | ¿Siempre se registra la **cuadrilla** que cargó? | Es opcional | |
| BOD-03 | ¿La firma del conductor en la salida la hacen en una tableta o en el computador? | Es obligatoria; se captura en pantalla | |

## 5. Comercio Exterior

| # | Pregunta | Qué pasa hoy | Respuesta |
| --- | --- | --- | --- |
| CE-01 | ¿El **importador y la agencia de aduanas** los conocen en Báscula, o siempre los completa Comercio Exterior? | En la QA se completaron en «Datos principales»; sin ellos no se confirma | |
| CE-02 | ¿Qué hacen cuando el **peso de entrada** difiere del amparado? | Se muestra como «Informativo» (en la QA, entrada 19.600 kg y amparado 20.000 kg) | |
| CE-03 | El valor en aduanas en pesos del levante, ¿se calcula con la **tasa de la semana** o con la TRM de la fecha del levante? | Con la tasa de la semana | |
| CE-04 | ¿Qué **días de tránsito** tiene cada ciudad de destino? | Una ciudad sin días de tránsito deja la guía vigente 30 días (en la QA, Quito) | |
| CE-05 | ¿Cuándo usan la salida **global** o **por tiquete de entrada** en vez de **por número de depósito**? | Las tres existen en «Nueva salida» | |
| CE-06 | ¿Quién **firma** la guía de salida, el importador o el conductor? ¿Depende del cliente? | Se escoge en cada guía | |

## 6. Para todos

| # | Pregunta | Respuesta |
| --- | --- | --- |
| GEN-01 | ¿El menú de su rol tiene todo lo que usan y nada que sobre? | |
| GEN-02 | ¿Prefieren los videos de ayuda por rol o por tarea? (se van a regrabar) | |
| GEN-03 | ¿Usan el lector de etiquetas con la cámara del celular o con un lector de mano? | |
