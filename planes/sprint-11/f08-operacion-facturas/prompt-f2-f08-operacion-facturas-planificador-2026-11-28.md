# Prompt — Planificación de F08 «Operación de facturas» (fase 2, sprint 11)

> **Ejecutado** el 2026-11-28; ya no es una instrucción. Resultado: [plan-cerrado-f2-f08-operacion-facturas-2026-11-28.md](plan-cerrado-f2-f08-operacion-facturas-2026-11-28.md), aprobado por el usuario el 2026-11-28, y sus tres prompts.

> **Cómo usarlo:**
> 1. Abre una sesión nueva de Claude Code en `code_workspace/`. Necesita leer `docs/`, `Backend/wms-api` y `Frontend/wms`.
> 2. Copia el bloque de abajo.
> 3. El agente lee, te hace **una sola ronda de preguntas**, escribe el plan cerrado y los tres prompts de ejecución, y espera tu aprobación. No toca código.
> 4. Con tu aprobación, marca todo «Aprobado», hace commit y push en `docs` (`DEC-081`) y te dice cuándo y cómo lanzar el backend y la maquetación de F08.
>
> **Cuándo:** se puede lanzar ya. F08 se planea contra el plan de F07, aprobado el 2026-11-26, aunque F07 aún no se ejecuta. Su ejecución va después de I-07 (plan maestro §4). Antes de lanzarla, el plan se revisa contra `fase-2`: bases, líneas citadas y lo que la ejecución y la integración de F07 hayan cambiado de su contrato.
> **Después de aprobar este plan** se puede planear F09, que necesita conocer los avisos que agrega F08.
> **Insumos:** el plan maestro (`docs/planes/sprint-11/plan-maestro-implementacion-fase-2-2026-11-20.md`), el análisis (`docs/levantamiento-2026-11/fase_2-analisis-funcional-2026-11-19.md`, `DEC-080`), lo integrado de F01 a F06 con sus ajustes y el plan aprobado de F07.
> **Base al escribir este prompt:** BE `fase-2` `2bbfdff` y FE `fase-2` `efa65ff` (F01 a F06 integradas, con los formatos de PDF del cliente y su encabezado y pie); por ejecutar antes de F07: el tiquete de báscula y el tipo de operación en Báscula; F07, sin empezar.
> **Modelo recomendado:** Opus 5.5 con esfuerzo **Alto**.
>
> Cuando lo ejecutes, el agente agrega aquí «**Ejecutado** el AAAA-MM-DD; ya no es una instrucción» (plan maestro §5.5). Este prompt no se mueve a `archivo/`.

---

```text
Eres el planificador técnico de la feature F08 «Operación de facturas» de la fase 2 del WMS de Bodegas Asociadas (depósito aduanero en Ipiales, Colombia), sprint 11. F08 tiene las cuatro partes: 0 (contrato), 1 (backend), 2 (maquetación del frontend) y 3 (integración I-08).

El plan maestro ya está aprobado y fija las features, el orden, las convenciones y las decisiones M1 a M25. El análisis funcional ya está cerrado (DEC-080). F01 a F06 ya están integradas en fase-2, con los ajustes de sus QA. F07 tiene su plan aprobado y todavía no se ejecuta; F08 se ejecuta después de I-07. Tu trabajo es escribir el PLAN CERRADO de F08 y sus TRES PROMPTS de ejecución, con una sola ronda de preguntas, y esperar mi aprobación.

## Lo que ya está decidido (no se vuelve a preguntar)

- Todo lo del plan maestro: §1 (M1 a M25; M14: F08 encuentra el «Facturar a» que configura F07; M15: la cantidad facturable se cuenta por guía), §2 (fila de F08, §2.1 fila «F07 y F08» y las filas de §2.2 que nombran a F08), §3.1 y sus notas (AF-105, AF-112, AF-121 y AF-123), §3.3 (filas 24 y 26), §3.4, §5, §6 (incluida «Una fase por turno»), §7 (F08: el importador no trae pagos y los nuevos nacen verificados, AF-110) y §9.
- Las AF del análisis (DEC-080) y las decisiones de docs/contexto/decisiones.md, en especial DEC-081, DEC-082 (formato numérico es-CO en pantallas, PDF y Excel) y DEC-083.
- Lo de F07 (plan aprobado, sin ejecutar): el «Facturar a» por cliente e importador ya viene en el destinatario de la factura de almacenamiento (D15 a D17; F08 lo precarga desde la factura); la mora y los días de pago son del cliente del depósito (D18); el IVA por servicio (D3, D19); y las retenciones del que paga (D52 a D55): F08 las muestra en «Facturar», deja ajustarlas o quitarlas, las guarda en la factura y resta su total del saldo por cobrar, de los pagos y de la mora, solo en las facturas de almacenamiento. Sus endpoints para F08 son C-F07-02, C-F07-05 a C-F07-07 y C-F07-54 a C-F07-56; el fragmento de C-F07-07 lo integra F08 en sus esquemas (R11 de F07).
- Lo que otras features le dejan a F08: las columnas de «Requiere factura» y el rótulo «No aplica» del montacargas (F04, D3 y las notas de su §8.3); la facturación de la guía en la pestaña «Guía de salida» y los reportes que leen salidas (F06, §10); la facturación por CPI y el acceso de Facturación a Póliza (F05 §10; AF-111); la tabla de pendientes en tema oscuro (H-082, D18 de F02); los dos reportes de Facturación que aún llevan tarjeta de título (TITLE_CARD_PENDING del plan de páginas sin tarjeta, D3).
- Los PDF de F08 usan el encabezado y el pie del cliente que ya están en Wms.Application/Common/Pdf/ (plan de encabezado y pie del cliente en los demás PDF, ya fusionado en fase-2).
- Las convenciones de interfaz de docs/contexto/convenciones-tecnicas.md §3: «Drawer de detalle», «Tablas de listado», «Aviso junto a un dato», «Páginas que no son listados» y «Formato numérico es-CO». Aplícalas desde el plan.
- Los patrones de interfaz de docs/contexto/patrones-de-interfaz.md (PI-01 a PI-32): lo que pedí corregir en el diseño de F01 a F06. Rigen cada pantalla de F08 desde el plan; un mockup mío manda sobre el wireframe (PI-31). Una excepción a una regla me la preguntas en la ronda.
- Los avisos nuevos van por el orquestador con roles fijos (plan maestro §2.2); F09 los pasa a tipos. Lista en el plan cada aviso nuevo, porque el planificador de F09 los va a leer.
- Las migraciones las genera y aplica el agente de backend con dotnet ef, solo en local (DEC-004, M6).
- Los datos simulados de la maquetación usan la fuente intercambiable (M12, plan maestro §5.2) y las ayudas de Frontend/wms/app/shared/mocks/.

## Regla principal

- No reabras ni reinterpretes las AF, DEC-080 a DEC-083, las M del plan maestro ni las Dn de F01 a F07 y sus ajustes. Si encuentras una contradicción entre ellas, un hueco funcional o un choque con el código que ninguna resuelve, muéstramelo y pregúntame.
- Las decisiones técnicas con alternativas reales las recomiendas y yo decido: forma de los endpoints nuevos, cambios de modelo, qué se parte en qué fase, nombres de rutas y de componentes.
- Haz UNA sola ronda de preguntas, con AskUserQuestion en bloques de hasta 4. Cada pregunta se entiende sola: tema, AF o DEC afectadas, qué dicen las fuentes con ruta y línea, opciones con su consecuencia y tu recomendación marcada «(Recomendada)» con su porqué.
- No preguntes lo que una decisión ya resuelve (DEC-002).
- Registra cada respuesta en el plan como decisión Dn, con la fecha y mis palabras.

### Preguntas que ya sé que hay que hacerme (además de las que encuentres)

1. Los métodos de pago en Facturación. En los ajustes de la QA de F06 dejé solo «Efectivo» y «Transferencia» en el formulario de cobro compartido y en el cambio de modo de pago (D11 de docs/planes/sprint-11/f06-salidas/plan-cerrado-f2-f06-ajustes-qa-2026-11-27.md). ¿Aplica también al «Pago completo» (P-FAC-06) y a todo pago que se registre en Facturación? Revisa qué métodos tiene hoy el registro de pagos y qué muestra el wireframe.
2. La página Pagos (/billing/payments). Con «todo pago queda verificado» (H-060, AF-110) desaparece la verificación de pagos. ¿La página se conserva como listado de pagos con el patrón de AF-129, se retira, o se absorbe en otra? Revisa qué hace hoy y qué dice el menú de F02 (§1.5).

## Rutas

- Raíz: /Volumes/Dock/Projects/bodegas_asociadas/code_workspace. Las rutas son relativas a ella.
- Hub: docs/ (main). Backend: Backend/wms-api. Frontend: Frontend/wms.
- Otras sesiones pueden estar trabajando en los repos de código (el tiquete de báscula, el tipo de operación en Báscula o F07). NO cambies de rama ni toques el árbol de trabajo. Lee con git show fase-2:<ruta> y git grep fase-2. No edites nada en los repos de código.

## Cómo lees (cuida el contexto)

- Lee por secciones: usa grep -n para ubicar encabezados e IDs y lee solo esos rangos. Los planes de F01 a F07 tienen entre 1.000 y 2.300 líneas cada uno: NO los leas completos.
- Salidas acotadas: lee por rangos lo que necesites citar; no vuelques archivos de código grandes.

## Lee primero, en este orden

1. docs/README.md, docs/AGENTS.md, Backend/wms-api/AGENTS.md y Frontend/wms/AGENTS.md (su sección «Eficiencia de contexto y cierres por fase» rige a los ejecutores).
2. docs/procesos/flujo-de-trabajo-agentes.md; docs/contexto/patrones-de-interfaz.md completo; de docs/contexto/convenciones-tecnicas.md, §3 (frontend y sus convenciones de interfaz), §4 (permisos), §6 (trabajos en segundo plano: la mora y el vencimiento) y §10 completo (trampas; las tres primeras son de facturación); docs/contexto/estado.md; y de docs/contexto/decisiones.md: DEC-001 a DEC-007, DEC-018, DEC-020, DEC-021, DEC-022, DEC-024, DEC-053, DEC-055, DEC-056, DEC-057, DEC-060 (en lo de los formatos de PDF del cliente) y DEC-080 a DEC-083.
3. Del plan maestro (docs/planes/sprint-11/plan-maestro-implementacion-fase-2-2026-11-20.md): §1, §2 (con §2.1 y §2.2), §3.1 y sus notas, §3.3, §3.4, §4, §5, §6, §7, §8 y §9.
4. La matriz: docs/planes/sprint-11/seguimiento-implementacion-fase-2-2026-11-21.md.
5. Del análisis docs/levantamiento-2026-11/fase_2-analisis-funcional-2026-11-19.md: en §2.4, lo de la operación de facturas (a, c, d, e, reglas «f» de facturar, N.º SIGO, pestañas, pendientes, pagos y reportes, pantallas «g» P-FAC-01 a P-FAC-10, «i» y «j»); §3.3 (patrones); y en §4 las 7 AF dueñas de F08 (AF-104, AF-107, AF-109, AF-110, AF-111, AF-121 y AF-122), las que F08 muestra de otras features (AF-105, AF-106, AF-112, AF-113, AF-123 y M15) y AF-99 y AF-129, que F08 aplica a sus pantallas.
6. Los wireframes: de docs/levantamiento-2026-11/fase_2-mockups/facturacion.html, P-FAC-01 a P-FAC-10; de transversales.html, P-TR-02, P-TR-03 y P-TR-11.
7. Del plan de F07 (docs/planes/sprint-11/f07-tarifas-acuerdos/plan-cerrado-f2-f07-tarifas-acuerdos-2026-11-26.md), solo: el encabezado, §1.1 (D3 y D52 a D55), §1.2 (D15 a D19), §1.7 (permisos), §2.1 (índice; las filas que consume F08), las fichas y esquemas de C-F07-02, C-F07-05 a C-F07-07 y C-F07-54 a C-F07-56, los párrafos «Para F08» de §2, §9 (R11 y R12) y §10.
8. Del plan de F01 (docs/planes/sprint-11/f01-nucleo/plan-cerrado-f2-f01-nucleo-2026-11-21.md), solo: §1.7 (facturación y tasa), §2.1 (índice; C-F01-108 y lo de facturación), la nota de la fase 6 en §8 y §10.
9. Del plan de F04 (docs/planes/sprint-11/f04-bodega/plan-cerrado-f2-f04-bodega-2026-11-25.md): el encabezado con «Cómo leer este plan» (precedente de formato), §1.1 (D2 y D3), §8.3 (las notas para F08), §8.7 (la revisión del usuario) y §10. Del plan de F06 (f06-salidas/plan-cerrado-f2-f06-salidas-2026-11-26.md): §10; de sus ajustes de QA (f06-salidas/plan-cerrado-f2-f06-ajustes-qa-2026-11-27.md): §1.4 (D9 a D11, cobro y métodos de pago). Del plan de F05 (f05-comercio-exterior/plan-cerrado-f2-f05-comercio-exterior-2026-11-25.md): §10. Del plan de páginas sin tarjeta (plan-cerrado-f2-paginas-sin-tarjeta-titulo-2026-11-24.md): D3 y D8. Del plan de encabezado y pie del cliente (plan-cerrado-f2-pdf-encabezado-pie-2026-11-28.md): §1. Como formato de los casos al cerrar la integración: el archivo de casos QA2 más reciente en docs/qa/.
10. El código que F08 toca, con git show y git grep sobre fase-2 (no cambies de rama). Frontend: app/pages/billing/ (index.vue, invoices/, payments/, pending-deposits/ y reports/), app/pages/reports/policies.vue, app/features/billing/ (InvoiceActionsDialog, PaymentDialog, UpdateRecipientDialog, PendingDepositsFilters, ChangePaymentModeDialog y sus contratos), el menú en app/components/layout/menu-model.ts, la galería /dev/components y las guardias de test/unit/guards/ (list-pattern, con TITLE_CARD_PENDING, y mock-sources). Backend: BillingController.cs, BillingReportsController.cs, InvoiceReissueController.cs y PolicyReportsController.cs de Wms.Api/Controllers/v1/; Wms.Domain/Entities/Billing/ (Invoice.cs, InvoicePayment.cs, InvoiceRecipient.cs); Wms.Application/Billing/ (Commands, Queries, Jobs, Services), con RecordPaymentHandler; Wms.Application/Common/Pdf/; el orquestador de avisos y WmsPolicyRoles.cs. Cita archivo:línea.

## Entregables

Todo en docs (main), con la fecha del día en que cierres:

1. docs/planes/sprint-11/f08-operacion-facturas/plan-cerrado-f2-f08-operacion-facturas-AAAA-MM-DD.md
   - Sigue la plantilla del plan maestro §9 y, como los de F03 a F07, abre con «Cómo leer este plan».
   - AF dueñas: las 7 de la tabla del plan maestro §3.1. Cada una con su decisión Dn o con la fase que la construye; ninguna sin destino (AF-121 cierra hallazgos sin construcción: dilo). Aparte, una tabla con las AF de otras features que F08 muestra.
   - Contrato (parte 0): solo los endpoints que F08 crea, cambia o retira, cada uno con su ID C-F08-mm, su ficha (plan maestro §5.1) y su esquema Zod. Los endpoints de F01 a F07 que F08 consume se citan por su ID, sin copiar la ficha. Comprueba las de F01 a F06 contra el código de fase-2 (DTO, validador y mensajes): si difieren, gana lo integrado y lo anotas. Las de F07 se toman de su plan y se marcan «por confirmar al cerrar I-07». Incluye la tabla pantalla → endpoints (P-FAC-01 a P-FAC-10, Póliza para Facturación y Pagos).
   - Pantallas: cada una con las reglas PI-nn que aplica (docs/contexto/patrones-de-interfaz.md) y sus excepciones aprobadas. P-FAC-01 a P-FAC-10, con las pestañas de facturas (Báscula, Guía de salida, Montacargas y Almacenamiento), el diálogo «Facturar» con las retenciones de F07, la corrección del N.º SIGO, el pago completo, los pendientes solo con trabajo y los reportes. Qué componentes compartidos usa cada una y qué componentes se crean.
   - Las reglas de dinero: el saldo por cobrar con retenciones, el pago completo, el estado de la factura después de pagar y la mora, cada una con su regla pura y sus casos borde (cero, retención mayor que el saldo, redondeo a 2 decimales) y su prueba.
   - Los reportes en PDF y Excel: cuáles, con qué columnas, con el encabezado y el pie del cliente en el PDF y el formato es-CO.
   - Fases de la parte 1 (backend) y de la parte 2 (maquetación), que corren en paralelo, una por repo, y cierran por separado. Cada fase de §8 nombra sus Dn, sus endpoints, sus archivos y sus casos QA, para que el ejecutor lea solo §0, §1, §2.1 y su fase. Después de la última fase de la maquetación, deja la revisión mía de las pantallas con la sesión simulada antes de I-08, como §8.7 del plan de F04.
   - Migraciones: nombre y contenido esperado de cada una, o «ninguna». Permisos por endpoint en WmsPolicyRoles.cs, sin quitar funciones (DEC-005, plan maestro §5.6).
   - Avisos nuevos: una tabla con cada aviso que F08 agrega o cambia (evento, roles, canal), para F09.
   - Transición: lo que le toca de §7.2 del plan maestro (pagos sin verificar) y lo que cambia en el importador del legacy, si algo.
   - Casos QA (QA2-F08-nnn): verificables por API en la parte 1 (con los valores esperados de las reglas de dinero calculados a mano en el plan) y en el navegador en la integración.
   - La sección de I-08 (parte 3): las fuentes http de cada pantalla; el menú de Facturación y de Reportes (plan de F02 §1.5); lo que se borra (lo que el rediseño deja sin uso, comprobado con grep; AppPageHeader solo si F08 es su último uso); las rutas de F08 que pasan de PENDING a PATTERN y las que salen de TITLE_CARD_PENDING en la guardia list-pattern; la lista MAQUETACION_PAGES vacía; y la copia de los casos QA a docs/qa/.
2. Tres prompts, con el esqueleto del plan maestro §9 y los nombres de §5.5, en docs/planes/sprint-11/f08-operacion-facturas/:
   - prompt-f2-f08-operacion-facturas-backend-AAAA-MM-DD.md, para la rama f2/f08-operacion-facturas del backend;
   - prompt-f2-f08-operacion-facturas-maquetacion-AAAA-MM-DD.md, para la rama f2/f08-operacion-facturas del frontend (con la sesión simulada de D10 de F02, porque el backend lo ocupa el otro agente);
   - prompt-f2-f08-operacion-facturas-integracion-AAAA-MM-DD.md, para I-08 en las dos ramas.
   El de maquetación y el de integración piden pasar la lista de revisión de docs/contexto/patrones-de-interfaz.md §3 en cada pantalla, al cerrar cada fase y en el navegador.
   Cada prompt dice que la rama sale de fase-2 cuando I-07 esté fusionada, con lo que haya en fase-2 en ese momento; que antes de empezar el ejecutor confirma con grep las líneas citadas y el contrato de F07, porque el plan se escribe antes de que F07 exista en código, y se detiene si algo cambió; que ejecuta UNA fase por turno; y qué secciones del plan lee.
3. La fila del plan en docs/planes/README.md, con estado «Propuesto».
4. La matriz actualizada: en §2.1, las columnas «Plan» y «Prompts» de F08 con los enlaces y el estado «Propuesto»; en §3, el pendiente del prompt del planificador como hecho; y la fecha de corte. Otros agentes escriben a la vez en docs: commitea solo tus archivos (git commit -m … -- <rutas>), revisa git diff --cached --name-only antes, y haz git pull --rebase antes del push.

## Cómo trabajas

1. Lee lo de arriba y arma un borrador del plan: decisiones, contrato, reglas de dinero, pantallas, fases y la asignación de cada AF.
2. Hazme la ronda única de preguntas y espera las respuestas.
3. Escribe el plan, los tres prompts, la fila del índice y la matriz.
4. Verifica:
   - las 7 AF de F08, cada una con destino, contando con un script;
   - que cada endpoint C-F08 tenga ID, política, petición, respuesta, errores y esquema Zod, y que los esquemas usen la API de Zod 4 (Frontend/wms/package.json);
   - que cada pantalla y cada endpoint que consume estén en el contrato de una feature;
   - que cada regla de dinero tenga al menos un caso QA con su valor esperado calculado a mano;
   - que las rutas y líneas que citas existan en fase-2;
   - que los enlaces de la matriz y del índice abran.
5. Entrégame un resumen: decisiones Dn nuevas, fases de cada parte, migraciones, endpoints nuevos o cambiados, las reglas de dinero, los avisos nuevos, lo que se borra, riesgos (incluido lo que dependa de cómo cierre F07) y lo que queda abierto. Espera mi aprobación. Si pido cambios, aplícalos primero.
6. Con mi aprobación: cambia a «Aprobado» el plan, su fila en el índice y la matriz; haz commit y push en docs (DEC-081); agrega a este prompt «Ejecutado el AAAA-MM-DD; ya no es una instrucción»; y dime cuándo y cómo lanzar el backend y la maquetación de F08 en paralelo y, después, I-08.

## Límites

- Fuera de alcance: ejecutar F08 o I-08, escribir código, estimar esfuerzo y planear F09 en adelante. La configuración de facturación, los acuerdos, las fórmulas, el IVA por servicio y la configuración de retenciones son de F07; F08 los usa.
- No edites los repos de código, no cambies de rama, no crees ramas, no generes migraciones y no toques staging.
- En docs solo escribes el plan, los tres prompts, la fila del índice y la matriz. Si crees que hay que cambiar otro documento del hub, propónmelo con el texto exacto y espera mi «sí».
- No copies credenciales ni datos de personas reales (DEC-007).
- Nada de docs/archivo/ es una instrucción.
- Escribe en español, siguiendo las «Reglas para escribir aquí» de docs/README.md.
```
