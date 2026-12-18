# Recorrido de un camión en la bodega — insumo para el rediseño de Trazabilidad

> **Para qué sirve:** describir el recorrido actual de un camión (Vigilancia → Báscula → Bodega → Comercio Exterior → Facturación) y dónde queda cada hecho en los datos, para quien rediseñe la vista de Trazabilidad (`/`).
> **Fecha de corte:** 2026-12-01. Rama `f2/f09-notificaciones` (incluye `fase-2` con F03 a F08 integradas): BE `59a9f7a`, FE `a9df87d`.
> **Fuentes:** `levantamiento-2026-11/fase_2-analisis-funcional-2026-11-19.md` (§1, §2.1 a §2.4 y §3.7), el modelo de dominio de `Backend/wms-api/Wms.Domain` y el código de la vista de hoy. Las reglas de detalle de cada módulo están en esas secciones y en los planes de `planes/sprint-11/`.
> **Rutas:** relativas a `code_workspace/`.

---

## 1. Resumen en una línea por etapa

| # | Etapa | Quién | Qué pasa con el camión | Hecho que deja |
| --- | --- | --- | --- | --- |
| 1 | Ingreso | Vigilancia | Registra placa, conductor, motivo y hora de ingreso. El camión queda en la cola de báscula | `EntryLog` (`DateTimeEntry`) |
| 2 | Pesaje y cobro | Báscula | Según el tipo de operación (Ingreso, Salida o Solo báscula): registra el documento y la mercancía, pesa, cobra e imprime el tiquete. Si hace falta, repesa | Vínculo `ServiceRecordEntryLog`, `WeighbridgeCycle`, `WeighbridgeWeighing`, factura de báscula |
| 3 | Depósito | (lo crea Báscula) | Cada entrada abre un depósito en Borrador o se suma a uno abierto del mismo documento | `ServiceRecord` (Input) → `WarehouseStorage` → `WarehouseStorageEntry` (una por camión) |
| 4 | Recepción | Bodega | Recibe la mercancía de esa entrada: cantidad, ubicación, cuadrilla, firma y fotos. Montacargas si aplica. **No bloquea** a nadie | `ReceptionLog` por entrada, `ForkliftUse`, reloj `WarehouseDelayAlert` |
| 5 | Completar y confirmar | Comercio Exterior | Completa datos, terceros, manifiesto, valor y amparados; confirma el depósito | `WarehouseStorage.Status = Confirmed` |
| 6 | Levantes (solo IMP) | Comercio Exterior | Registra levantes; con el primero la importación queda «Nacionalizada» | `ImportRelease`, `ImportWarehouseStorage.Status` |
| 7 | Salida de mercancía | CE, Bodega, Báscula | CE crea y confirma la salida (emite la guía y baja el stock); Bodega carga o da salida de patio; Báscula pesa si el tipo lo pide | `GoodsExit`, `DispatchGuide`, ciclo de báscula de salida |
| 8 | Salida del camión | Vigilancia | Registra la hora de salida | `EntryLog.DateTimeDeparture` |
| 9 | Facturación | Facturación | Factura el almacenamiento por períodos y los cobros pendientes (báscula, montacargas, guía); registra pagos | `StorageBillingPeriod`, `Invoice`, `InvoiceItem`, `InvoicePayment` |

Un camión de **ingreso** recorre 1 → 2 → 3 → 4 → 8; las etapas 5, 6 y 9 le pasan **al depósito** y siguen después de que el camión se fue (días o meses). Un camión de **salida** recorre 1 → 2 (si su tipo pesa) → 7 → 8. Un camión **solo báscula** recorre 1 → 2 → 8.

> **Consecuencia para el diseño:** el camión y el depósito tienen vidas distintas. El camión vive horas; el depósito vive hasta que se despacha toda la mercancía y se factura. Un depósito recibe varios camiones (misma carta porte) y un camión puede traer varios depósitos (varias entradas duplicadas en báscula).

---

## 2. El recorrido paso a paso

### 2.1 Vigilancia: ingreso

- Registra placa (si el vehículo no existe se crea), conductor, motivo de ingreso y fecha y hora (editable).
- Un vehículo no puede tener dos ingresos abiertos.
- Báscula puede corregir el ingreso.
- **Dato:** `EntryLog` (`DateTimeEntry`, `VehicleId`, `DriverId`, `EntryReasonId`). Su hora de ingreso es, por defecto, la **fecha de ingreso del depósito** (base del cobro de almacenamiento).
- El camión aparece en la **cola de báscula** como «Sin iniciar».

### 2.2 Báscula: registro, pesaje y cobro

El tipo de operación (`WeighbridgeCategory`: Ingreso, Salida, Solo báscula) decide qué registra:

- **Ingreso con depósito** (importación `IMP001`, exportación `EXP001`, inspección `INSP001`):
  - Un **documento por entrada** (carta porte + modalidad), con su mercancía declarada por producto y sus pesos.
  - Si el camión trae varios documentos, el operario **duplica la entrada**: una entrada por documento, cada una con sus pesos y su repesaje.
  - Cada entrada crea un depósito en **Borrador** o se suma a uno abierto con el mismo documento y modalidad. La cantidad declarada entra al stock.
- **Salida** (por número de depósito o consolidada): la placa trae la salida que Comercio Exterior ya creó; si no existe, Báscula crea una salida en Borrador con placa, conductor y transportadora. Las salidas por tiquete de entrada y global **no pasan por báscula**.
- **Solo báscula** (`OTH001`): peso, tercero opcional y cobro. No crea depósito.

**Cobro:** uno por camión, de contado (factura pagada) o «pendiente por facturar». Con entradas duplicadas cobra la primera y las demás van en $0. El repesaje no cobra.

**Estados del camión en báscula** (`WeighbridgeEntryState`, los calcula `WeighbridgeEntryStateResolver`; son los que ve el operario en la cola):

| Estado | Significado |
| --- | --- |
| Sin iniciar | Vigilancia lo registró; báscula aún no lo vincula a un servicio |
| Por pesar | Registrado sin primer peso |
| Por cobrar | Con primer peso, sin cobro (sin ciclo) |
| Por repesar | Cobrado, con primer pesaje y pendiente del segundo (tara) |
| Completado | Ciclo completo (pesaje único o con repesaje) |
| Anulado | Entrada, servicio o ciclo anulado o descartado |

Inspección usa un solo pesaje. El tiquete (`2026T00001`) se imprime al pesar.

### 2.3 Depósito (nace en báscula)

```
ServiceRecord (Input: carta porte, modalidad, cliente, terceros)
 └─ WarehouseStorage (número 2026BA… / 2026EXP… / 2026INSP…, estado, fecha de ingreso)
     ├─ WarehouseStorageEntry   una por camión: EntryLogId, ciclo, tiquete, manifiesto, pesos,
     │   │                      factura de báscula (WeighbridgeInvoiceId), anulación
     │   └─ ReceptionLog        la recepción de Bodega de esa entrada
     ├─ WarehouseStorageProduct stock por producto (declarado, actual, reservado)
     ├─ WarehouseStorageCargoUnit  contenedores, tanqueros, remolques
     ├─ ImportWarehouseStorage  solo IMP: levantes, nacionalización, prórroga, abandono
     └─ StorageBillingPeriod    períodos de almacenamiento → Invoice
```

Estados del depósito (`WarehouseStorageStatus`): **Borrador** → **Confirmado** → **Cerrado** (sin stock; una salida revertida lo devuelve a Confirmado). **Anulado** desde Borrador o Confirmado, con motivo.

### 2.4 Bodega: recepción

- Cada entrada pesada aparece en «Recepción» como **Pendiente de recepción**; no hay registro de llegada.
- Bodega completa: cantidad contada, ubicación (obligatoria), cuadrilla, firma, fotos y tipo de vehículo → **Recibida**.
- Es **informativa**: no mueve stock ni bloquea a Báscula o a Comercio Exterior. Si lo contado difiere de lo declarado, avisa a Comercio Exterior, que corrige con CE-7 si corresponde.
- **Montacargas:** se registra desde la fila de la recepción (inicio y fin con horómetro) y se cobra (contado, pendiente o sin factura).
- **Reloj:** desde el primer peso hasta la recepción completada; cambia a amarillo y rojo según umbrales configurables, y avisa a Comercio Exterior y a Bodega (`WarehouseDelayAlert`, `WatchedRecord.Reception`).
- **Recepción directa:** un camión que no pasa por báscula se recibe en página propia y crea un depósito de inspección en Borrador.

### 2.5 Comercio Exterior: completar y confirmar el depósito

- Trabaja en el detalle del depósito por etapas:
  - **Entradas:** corrige cada camión, sus pesos, su precio y sus unidades de carga.
  - **Datos principales:** documento, terceros (cliente, importador o exportador, agencia de aduanas), manifiesto DIAN y valor CPI.
  - **Amparados:** lo que ampara el documento por producto.
- **Confirma** cuando están los requisitos y lo amparado cuadra con lo ingresado. Puede confirmar sin cliente: el cobro de almacenamiento arranca desde la fecha de ingreso cuando se asigne.
- Confirmado se sigue editando sin volver a Borrador. Ya no existe «Cerrar ingreso de camiones».
- **Camión tardío:** entra con aviso y deja los Amparados en rojo; recalcula la factura del período.
- Imprime la etiqueta (IMP: «SIN NACIONALIZAR» / «NACIONALIZADO»).

### 2.6 Comercio Exterior: levantes (solo importación)

- Levantes por mercancía, con la cantidad calculada desde el peso y la tasa semanal precargada; valor en aduanas en USD con su equivalente en pesos.
- Con el primer levante la importación queda **Nacionalizada**. Por mercancía: «Sin levante» → «Parcial» → «Nacionalizado».
- Prórroga y abandono (30 o 60 días, alerta 10 días antes).

### 2.7 Salida de mercancía

La **salida** (`GoodsExit`) reemplaza a la orden de cargue. Estados: Borrador → Confirmada → Completada, o Cancelada.

| Tipo | Contenido | Báscula | Bodega | Se completa con |
| --- | --- | --- | --- | --- |
| Por tiquete de entrada | Tiquetes de ingreso de un depósito; el camión no descargó | No pesa ni cobra | Salida de patio | La salida de patio |
| Global | Varios tiquetes, una guía cobrada una vez | No | Salida de patio | La salida de patio |
| Por número de depósito | Productos de un depósito | Pesa y cobra | Cargue | Cargue + pesaje, en cualquier orden |
| Consolidada | Productos de varios depósitos | Pesa y cobra | Cargue | Cargue + pesaje |

- **Confirmar emite la guía (`2026S00001`) y descuenta el stock.** No hay salida confirmada sin guía (inspección no lleva guía: confirmar solo descuenta).
- La guía se cobra (servicio `GUIA_SALIDA`, contado o pendiente).
- Una salida confirmada dice qué le falta (`ExitMissing`: cargue, pesaje o salida de patio). Reloj desde la guía hasta el cargue o la salida de patio, con amarillo y rojo.
- Anular la guía antes de completar devuelve el stock y la salida a Borrador.
- Cuando ningún producto tiene stock, el depósito pasa a **Cerrado**.

### 2.8 Vigilancia: salida del camión

Registra la hora de salida (`EntryLog.DateTimeDeparture`). Cierra la vida del camión, no la del depósito.

### 2.9 Facturación

| Cargo | Cuándo nace | Cómo se cobra |
| --- | --- | --- |
| Báscula | En el cobro de báscula | Contado (factura pagada) o pendiente por facturar |
| Montacargas | Al finalizar el uso | Contado, pendiente o sin factura («No aplica») |
| Guía de salida | Al confirmar la salida | Contado o pendiente |
| Almacenamiento | Al confirmar el depósito con cliente, y en cada renovación del período | Crédito: factura en Borrador por período, desde la fecha de ingreso |

- El valor sale del acuerdo del cliente (o tarifa base); el destinatario, del «Facturar a» del cliente o del importador.
- Si algo del depósito cambia (camión tardío, CE-7, TRM, fecha de ingreso…), la factura del período abierto se **recalcula**.
- «Depósitos pendientes» lista los que cumplieron un período sin facturar o tienen un Borrador sin N.º SIIGO.
- **Facturar** en un paso: N.º SIIGO, fecha, destinatario, valor y observaciones; fija el vencimiento.
- Estados de la factura (`InvoiceStatus`): Borrador → Aprobada (emitida) → Pago parcial / Pagada; Vencida por el job; Anulada con motivo. Una factura vencida del depósito cuenta como mora del cliente y puede bloquear sus salidas.

---

## 3. Cómo se encadenan los datos (para armar la vista)

Desde el camión (`EntryLog`):

| Para saber… | Camino en el modelo |
| --- | --- |
| Ingreso y salida del camión | `EntryLog.DateTimeEntry`, `DateTimeDeparture` |
| Servicios del camión (uno o varios documentos) | `EntryLog.ServiceRecordLinks` (`ServiceRecordEntryLog`, con `FirstWeight` e `IsPrimary`) → `ServiceRecord` |
| Tipo de operación | `ServiceRecord.ServiceType` (`Input` / `OutputCargo`) y la modalidad; `WeighbridgeCategory` |
| Estado en báscula | `WeighbridgeEntryStateResolver` sobre el vínculo y el `WeighbridgeCycle` del camión (`EntryLogId`) |
| Pesos y tiquete | `WeighbridgeCycle.Weighings`, `TicketNumber`; por depósito, `WarehouseStorageEntry.PhysicalNetWeight` |
| Cobro de báscula | `WeighbridgeCycle.InvoiceId` / `WarehouseStorageEntry.WeighbridgeInvoiceId` y `PaymentMode` |
| Depósitos que trajo | `ServiceRecord.WarehouseStorages` y `WarehouseStorageEntry` con ese `EntryLogId` |
| Recepción de Bodega | `WarehouseStorageEntry` → `ReceptionLog` (`Status`, `UnloadCompletedAt`, cuadrilla, fotos) |
| Atraso | `WarehouseDelayAlert` (`WatchedRecord` + `RecordId`, `Level`) |
| Montacargas | `ForkliftUse` (`EntryLogId`, `ServiceRecordId`, `InvoiceItemId`, `RequiresInvoice`) |
| Estado del depósito | `WarehouseStorage.Status`; nacionalización en `ImportWarehouseStorage` + `ImportRelease` |
| Salida que se llevó | `ServiceRecord.GoodsExitId` o `GoodsExit.VehicleId` / `WeighbridgeCycleId`; `LoadedAt`, `YardExitAt`, `Status`; tiquetes en `GoodsExitTicket` |
| Guía | `DispatchGuide.GoodsExitId`, `InvoiceItemId`, `CancelledAt` |
| Almacenamiento facturado | `StorageBillingPeriod` (por depósito) → `Invoice` (`Status`, `InvoiceNumber`, `PendingAmount`, `DueDate`) |

---

## 4. La vista de Trazabilidad hoy y por qué no sirve

**Dónde está:** `Frontend/wms/app/pages/index.vue` con `app/features/traceability/*`; API `GetTraceabilityDashboardHandler` y `TruckStageResolver` en `Backend/wms-api/Wms.Application/Reports/Queries/GetTraceabilityDashboard/`. Roles: Admin y Comercio Exterior. Ruta `/`.

**Qué muestra:** filtro por fecha de ingreso (hoy, semana, mes; «todo» solo con placa), tarjetas de conteo (En sitio, En báscula, En bodega, Pend. salida y cuatro de facturación), una grilla de camiones con una etapa y un panel lateral con pesos, depósito, producto y tiempo en sitio.

**Problemas encontrados al revisar el código contra el flujo actual:**

1. **Etapas con estados que ya no se asignan.** `TruckStageResolver` decide con `ServiceRecordsStatus` (`InTransit`, `Unloading`, `Loading`, `PendingDeparture`) y con los estados antiguos del ciclo (`PendingPayment`, `ReadyForWeighing`…). En el código de hoy nada asigna `Unloading`, `Loading` ni `PendingDeparture`: «En bodega (descarga)», «En bodega (carga)» y «Pendiente salida» **nunca aparecen**, y sus contadores quedan en 0. Tampoco usa los estados de báscula de la fase 2 (`WeighbridgeEntryState`: Por pesar, Por cobrar, Por repesar).
2. **No ve a Bodega.** No consulta `ReceptionLog` ni los relojes: no dice si la recepción está pendiente o recibida, ni si va en amarillo o rojo.
3. **No ve las salidas.** No consulta `GoodsExit` ni `DispatchGuide`: un camión de salida no muestra su salida, su tipo, su guía ni qué le falta (cargue, pesaje, salida de patio).
4. **No ve a Comercio Exterior ni a Facturación por depósito.** Muestra el estado del depósito como texto, pero no si está confirmado, nacionalizado, con levantes, ni si el cobro de báscula y el almacenamiento están facturados o pagados. Las tarjetas de facturación son globales, no del camión.
5. **Toma solo el primer servicio y el primer depósito** para la fila (`OrderBy(CreatedAt).FirstOrDefault()`); los demás quedan en el panel.
6. **Centrada solo en el camión y en su fecha de ingreso**, cuando la mitad del recorrido (CE, levantes, salida, facturación) le pasa al depósito después de que el camión salió.

---

## 5. Preguntas abiertas para el rediseño

Estas decisiones son del usuario; el agente no las debe asumir:

- ¿La unidad principal de la vista es el **camión** (horas), el **depósito** (de la entrada a la última factura) o ambas con un vínculo entre ellas?
- ¿Qué etapas quiere ver como línea de tiempo y con qué nombres (los del operario de cada módulo o unos propios de la vista)?
- ¿La vista es de seguimiento en vivo (qué está atascado hoy, con los relojes de Bodega) o de consulta histórica (todo lo que le pasó a una placa o a un depósito)?
- ¿Qué roles la usan? Hoy: Admin y Comercio Exterior.
- ¿Se conservan las tarjetas de facturación globales o pasan al tablero de Facturación?
