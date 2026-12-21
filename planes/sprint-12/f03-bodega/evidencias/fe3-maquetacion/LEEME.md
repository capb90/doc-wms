# f03 FE-3 — capturas de «Ejecutar salida» (2026-12-21)

Rama `s12/f03-bodega`; el commit FE y el de docs están en el registro del plan cerrado §14.
Capturas con datos inventados (salidas `2026SM00307` y `2026SM00308`, placas QAF307 y QAF308, «Conductor Prueba»,
«Comercial Prueba» y «Distribuidora Prueba»). Las respuestas del API se inyectaron desde la consola del navegador
sobre el servidor de maquetación (sesión simulada, sin API) y se retiraron al terminar; nada simulado queda en la app.
La I las copia a `docs/planes/sprint-12/f03-bodega/evidencias/`.

- `fe3-salida-qaf307-1440.jpg` — `#artboard-Salida` al abrir: dos clientes, guía verificada con «Descargar»,
  «2 productos · 1 con aviso», el aviso «Las 500 cajas no tienen ubicación en bodega» y «Falta: … y 1 más».
- `fe3-salida-qaf307-faltante-1440.jpg` — «Todo» en Arroz blanco y «Despachar 300 sacos · 0 cajas» pulsado: no envía,
  marca la cantidad de Atún en lata («Indique la cantidad cargada.») y le pone el foco.
- `fe3-salida-qaf308-sin-guia-1440.jpg` — sin guía vigente: el mensaje en el lugar de la guía y «Despachar» deshabilitado;
  aviso parcial «40 de 120 sacos no tienen ubicación en bodega».
- `fe3-salida-qaf307-375.jpg` y `fe3-salida-qaf307-375-evidencias.jpg` — D18: el modal ocupa la pantalla, una columna,
  las evidencias apiladas y el pie en dos filas; sin desplazamiento horizontal (`scrollWidth` 373 = `clientWidth`).
