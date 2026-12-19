# Nota para los operarios: qué cambió con la fase 2

> **Para:** operarios de Vigilancia, Báscula, Bodega, Comercio Exterior y Facturación de Bodegas Asociadas.
> **Fecha:** 09/12/2026. **Ambiente:** staging (<https://app.100-60-89-139.sslip.io>), recreado el 08/12/2026 con la fase 2 (`DEC-106`).
> **Código:** Backend `develop` `f1b9f98e` · Frontend `develop` `2c007c1`.
> **Cómo probar:** `planes/sprints-anteriores/migracion-staging/resultados/guia-pruebas-operarios.md`.

Desde la última vez que entraron (27/10/2026) el sistema cambió bastante. Esta nota dice lo que van a encontrar distinto. Las capacitaciones de Báscula y de Facturación de diciembre ya mostraron casi todo.

## Para todos

- **Cuentas.** Su usuario es el mismo de antes (`operario.…`). La contraseña se la entrega el administrador en persona y **no hay que cambiarla al entrar**.
- **El menú es el de su rol.** `operario.bascula` también ve Vigilancia; `operario.comext` también ve Báscula y Bodega.
- **Lector de etiquetas.** El icono del código QR en la barra superior abre la cámara: escanee la etiqueta de un depósito y llega a su ficha.
- **Trazabilidad.** Siga un camión por etapas, de Vigilancia a la salida.
- **Centro de ayuda sin videos.** Los videos eran de la versión anterior y se retiraron. Mientras se regraban, pregunte al responsable de las pruebas.
- **Datos de prueba.** Los datos son de junio de 2024, con un corte simulado el 07/12/2026. Los de Facturación (números de documento `99000…` o `99900…` y porcentajes de retención) son inventados. No los use para operar.

## Vigilancia

- **Ingreso** en una sola pantalla: placa, motivo y observaciones. **Enter** registra y **Esc** limpia.
- A la derecha, **«En planta ahora»** con los días en planta y **«Movimientos de hoy»**.
- **Salida:** «Registrar salida» y después «Confirmar salida».

## Báscula

- **La cola tiene pestañas:** Todos, Sin iniciar, Por pesar, Por cobrar y Por repesar.
- **«Atender»** pregunta qué va a registrar: **Entrada** (descargue, primer pesaje bruto), **Salida** (retiro del depósito, primer pesaje tara) o **Solo pesaje**.
- El proceso va en pasos: **Registro → Cobro → Tiquete** y, si aplica, **Repesaje**.
- **El cobro** pregunta a quién se cobra (tercero, conductor, persona no registrada o consumidor final), si es **pago inmediato** o **pendiente por facturar**, y el método (efectivo o transferencia).
- **La báscula cuesta $ 26.000 con IVA** en 2026.
- En una salida, la báscula ve la salida y la guía que emitió Comercio Exterior.
- **Si cambia un peso de un ciclo completo** (con «Editar» y motivo), le llega un correo al administrador.

## Bodega

- **Entradas → Recepción:** cantidad contada, ubicación, observación y firma.
- **Salidas → Órdenes de salida:** «Ejecutar salida» muestra la guía vigente para verificarla con el conductor, la cantidad que se carga («Cargar todo»), la cuadrilla, la firma del conductor y fotos.
- Montacargas, Inventario y Novedades siguen en el menú de Bodega.

## Comercio Exterior

- **El depósito se trabaja por etapas:** Entradas, Datos principales, Bodega, Amparados, Levantes y Salidas. Cada etapa dice si está «Al día».
- **Para confirmar** hacen falta, entre otros, el manifiesto DIAN, el importador y la agencia de aduanas: el sistema dice qué falta.
- **Acciones del depósito:** Confirmar, Imprimir etiqueta, Imprimir tarjeta por vehículo, Descargar PDF, Planilla de envío y Anular. **Los PDF tienen el formato nuevo.**
- **Levantes** en una tabla por mercancía, con el prefijo del número ya puesto y la tasa de la semana.
- **Las salidas reemplazan a las órdenes de cargue.** En **Salidas → Nueva salida** se escoge el tipo (por tiquete de entrada, global o por número de depósito), la mercancía, el transporte y el destino, y **«Confirmar y emitir guía»** emite la guía y su cobro en un solo paso. **La guía cuesta $ 12.000 con IVA.**

## Facturación

- **Pendientes tiene una pestaña por servicio:** Báscula, Guía de salida, Montacargas y Almacenamiento.
- **«Facturar»** pide el N.º SIIGO y la fecha de la factura. En un cobro de contado ya pagado, los valores no se cambian.
- **Almacenamiento** muestra cada depósito con su período, el valor de la mercancía y la tasa de ingreso. Cada período lleva además **papelería, software y comunicaciones: $ 15.000**.
- **Depósitos sin cliente o tipo.** Hay **106** depósitos migrados que no tienen cliente o tipo de mercancía y por eso no empiezan período. El aviso de arriba de Pendientes tiene **«Ver depósitos»**: al asignarles el tipo, el sistema crea o recalcula su período en Borrador.
- **El depósito migrado con tarifa «Por vehículo» (2024BA00091).** Es un depósito del sistema anterior que no tiene vehículos registrados, así que la tarifa «Por vehículo» no puede calcularse. El sistema factura el **mínimo de Importación, $ 257.600 con IVA**, y la línea trae una **advertencia** en el detalle («No existe un precio configurado ni acuerdo vigente para …»). **Si ese valor no corresponde, corríjalo a mano en cada período** antes de facturar. Es una decisión del 03/12/2026, mientras se define su tarifa.
- **Tarifas de 2026** (valores redondeados): almacenamiento de importación 0,3 % con mínimo de $ 257.600 + papelería; exportación e inspección $ 168.000 por vehículo; perecederos $ 4.700 por tonelada con mínimo de $ 55.000; granos $ 15 por kilo; tanqueros $ 291.200. Los clientes con acuerdo tienen su tarifa.
- **Las retenciones** de los clientes tienen porcentajes de prueba: retención en la fuente 4 %, ReteICA 0,7 % y ReteIVA 15 %.

## Lo que cambia con el próximo despliegue (versión 1.0.0-rc.1)

> Ajustes de la demo a Facturación del 10/12/2026 (`DEC-109`, con los ajustes de su QA en `DEC-110`: las facturas de varios servicios salen en la pestaña «Consolidadas» y vuelve el «Facturar a» general). Aún no están en staging: rigen desde el próximo despliegue. La versión se ve abajo a la derecha, en el pie de la página.

**Facturación**
- **Unir cobros en una sola factura.** Al «Facturar» un cobro a crédito (período, báscula, guía o montacargas) aparece **«Incluir otros cobros del cliente»**: marque los que quiera unir. Sale **una sola factura**, con un N.º SIIGO, un vencimiento y sus retenciones, y en Facturas es **una fila**, que sale en la pestaña de cada servicio que tenga. Los pagos se registran a esa factura.
- **Retenciones en toda factura a crédito,** no solo en almacenamiento: vienen cargadas con las del cliente y puede quitarlas o agregarlas. La de contado no lleva retenciones.
- **«Facturar en grupo» de contado** acepta cobros **pagados** de servicios y días distintos; el día queda como filtro. Un cobro con pago parcial no entra.
- **Papelería ($ 15.000) solo en el primer período** del depósito. Las renovaciones no la llevan y los depósitos migrados no la pagan.
- **Se retira la preferencia «Consolidada».** Cada depósito tiene su factura; para juntar varios depósitos del mismo cliente, únalos al facturar.
- **Clientes y acuerdos:** «Agregar cliente» tiene tres pasos (el tercero, importadores y retenciones, es opcional). El «Facturar a» general se configura en el paso 2 y en «Ciclo y pago»: la factura de almacenamiento va al «Facturar a» del importador o exportador; si no lo tiene, al general, y si no hay general, al cliente. Los importadores se editan en una tabla. Hay **«Reajuste anual»** para varios clientes a la vez. «Plazo de pago (días)» y «Límite de crédito» tienen su ⓘ.

**Comercio Exterior y Bodega**
- **El bloqueo por mora ya no frena los cobros:** solo impide **confirmar una salida**. Bloquea si el cliente supera su límite de crédito o tiene una factura vencida hace más de 30 días. El mensaje dice el motivo. Comercio Exterior lo ve en el depósito y como aviso al crear la salida.
- **Altas rápidas («+»)** de embalaje, ubicación, importador de la lista de empaque y emisor de la orden de salida. **Bodega puede crear productos** en la recepción directa.

**Para todos**
- En un modal abierto sobre otro, **Escape cierra solo el de arriba.**

## Qué les pedimos

1. Prueben su trabajo con la guía y anoten todo lo raro.
2. Respondan las preguntas de su rol en `planes/sprints-anteriores/migracion-staging/resultados/preguntas-operarios-fase-2-2026-12-09.md`.
3. El operario de báscula mide el tiempo de registro (PRF-002, §10 de la guía).
