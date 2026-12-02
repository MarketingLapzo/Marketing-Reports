# Pendientes · Propuesta de administración completa de Meta Ads

Trabajo en curso (2 dic 2026). **No se ha subido nada a `main`.** Todo está en la rama de trabajo `claude/determined-mayer-heeujj` del repo Marketing-Reports, carpeta `meta-ads/2026-11/`.

## Archivos

- `propuesta-ejecutiva-meta-ads.html`: la presentación (diapositiva 0 sin número + 7 diapositivas).
- `guia-respaldo-propuesta-meta-ads.md`: de dónde sale cada cifra (falta actualizarla, ver abajo).
- `auditoria-meta-hubspot-2026-12-01.md`, `profundizacion-google-meta-hubspot-2026-12-01.md`, `tercera-capa-meta-google-hubspot-2026-12-01.md`: las tres capas de la auditoría.

## Estado de las diapositivas

| # | Diapositiva | Estado |
|---|---|---|
| 0 | Punto de partida (toda la cuenta por mes, producto vs. seminario web) | Lista. Pie: nota, qué se ve, fuente al final. |
| 1/7 | Campañas de producto por mes (sep, oct, nov en flechas; fila de total; ▲/▼ en %) | Diseño casi listo. **Falta reescribir hallazgo y acción.** |
| 2/7 | Cómo se alimenta Meta (Meta → HubSpot → Ventas → avisos a Meta) | Hay que trabajarla más (pulir contenido y diseño). Todavía dice «lead calificado»: decidir si pasa a «SQL». |
| 3/7 | Fugas críticas | Por revisar. |
| 4/7 | Oportunidades ocultas | Por revisar. |
| 5/7 | Nueva arquitectura (3 frentes) | Por revisar. |
| 6/7 | Optimización por calidad | Por revisar. |
| 7/7 | Plan de ejecución | Por revisar. Todavía dice «lead calificado». |
| — | **Adicional de Google** | Al final, cuando todo lo demás esté pulido. |

## Para mañana, en este orden

1. **Verificar en HubSpot que solo hubo 1 cliente ganado** de las campañas de producto (sep–nov). Lo que ya se sabe:
   - Ganado: «Fellows - 50-99 Usuarios - SMB», $60,000, cierre 27 nov, etapa «Ganado». Su contacto llegó por `p1_lapzo_leads_lal`.
   - Hay un segundo negocio «CS - Fellows - 50-99 Usuarios - SMB» ($60,000, etapa «Passdown-Sin activar», creado 27 nov): es el traspaso a Customer Success del mismo cliente, **no es otra venta**.
   - Septiembre: 0 ganados, 2 abiertos (Consultoría Integra, propuesta $138,000; Abramex, negociación $96,000).
   - Octubre: 0 ganados, 4 abiertos (Danone, propuesta $691,600; Conectmedu, SQL $48,000; SyD, SQL $48,000; Imagen Creativa, SQL $120,000). Reil Internacional se perdió ($97,747).
   - Cómo revisarlo a mano: HubSpot → Negocios → filtro «Etapa del negocio» = Ganado y «Fecha de cierre» sep–nov 2026 → revisar que el contacto asociado tenga «Fuente original» = Redes sociales pagadas.
2. **Reescribir hallazgo y acción de la diapositiva 1/7.**
3. **Trabajar la diapositiva 2/7** (cómo se alimenta Meta con HubSpot).
4. Seguir con 3/7 a 7/7 (fugas críticas, oportunidades ocultas, nueva arquitectura, optimización por calidad, plan de ejecución).
5. Al final: diapositiva adicional de Google.
6. Actualizar la guía de respaldo con: cifras de demos y SQL de sep y oct, campañas que no se cuentan, la diapositiva 2/7 y el costo por SQL.

## Costo por SQL (dato que mencionó Santiago: «alrededor de $4,000»)

No se pudo confirmar. La etapa SQL en HubSpot solo tiene datos desde junio 2026. Junio a noviembre:

| Mes | Solo Meta (producto ÷ SQL redes pagadas) | Solo Google | Todo junto (Meta + Google ÷ todos los SQL) |
|---|---|---|---|
| Jun | $23,472 (3) | $14,252 (13) | $9,835 (26) |
| Jul | $28,345 (2) | $12,000 (19) | $5,694 (50) |
| Ago | $8,805 (3) | $9,079 (28) | $5,727 (49) |
| Sep | $7,082 (3) | $11,607 (23) | $5,897 (49) |
| Oct | $6,873 (4) | $12,226 (17) | $6,537 (36) |
| Nov | $9,364 (5) | $12,690 (16) | $6,144 (41) |

Gasto de Meta en producto por mes 2026: ene $40,386 · feb $38,758 · mar $31,160 · abr $26,522 · may $30,006 · jun $70,417 · jul $56,691 · ago $26,414 · sep $21,245 · oct $27,491 · nov $46,819.

**Pendiente:** preguntar a Santiago qué gasto divide, entre qué SQL y de qué meses.

## Hallazgos de la revisión de HubSpot → Meta (1 dic 2026)

- HubSpot sí está conectado a Meta (Anuncios → Eventos de conversión), pero solo envía «Page view» (82,342 en 7 días).
- «HubSpot - SQL» (Meta) existe desde nov 2023, solo contactos que interactuaron con anuncios, y nunca ha enviado nada, aunque hubo 20 SQL de Meta con huella de clic de jun a nov.
- «HubSpot - Lead» y «HubSpot - Cliente» (Meta): nunca han enviado.
- «HubSpot - Demo Agendada» (Meta): último envío 31 ago; la etapa del contacto «Demo Agendada» casi no se usa (3 contactos, todos en agosto).
- A Google sí le llegan Lead (395 en 7 días), SQL (9) y Cliente (1).
- «ID de clic de Facebook»: 102 de 106 contactos de redes pagadas en noviembre lo tienen. «MKT Account ID»: vacío (0).
- «4 problemas» del panel: método de pago de «Lapzo Tests» (cuenta de pruebas) y cuentas de LinkedIn inactivas. La cuenta Lernit - Lapzo no tiene problemas.

## Vista de BigQuery `marketing_digital.v_channel_performance_monthly` (2 dic 2026)

Alguien del equipo compartió esta tabla (noviembre, MXN): Google $203k · 37 leads · 16 SQL · $12,690 por SQL (oct $9,037); Meta $49k · 23 leads · 16 SQL · $3,055 por SQL; Microsoft $24k · 11 leads · 4 SQL · $5,988. Dice «Google cuesta 4 veces más por SQL que Meta».

- No hay acceso a esa vista (no está en los repos; BigQuery sin proyecto ni permisos en este chat).
- Google sí coincide con HubSpot: $203,037 y 16 SQL = $12,690. Octubre no: HubSpot da 17 SQL ($12,226), la vista implica ~23.
- Meta no coincide: la vista cuenta 16 SQL; HubSpot da 5 (fuente original redes pagadas), 6 (última fuente) o 6 (con ID de clic de Facebook).
- Los $49k de Meta incluyen el seminario web ($2,061). La idea es separarlos: producto = $46,819.
- «Lead» = contacto con nombre y teléfono o correo. Con esa regla, HubSpot da 26–28 contactos de producto en noviembre (la vista dice 23).
- Con la misma regla que Google, Meta producto en noviembre = $46,819 ÷ 5 = $9,364 por SQL → Google es ~1.4 veces más caro, no 4.
- **Pendiente:** saber quién armó la vista y con qué regla asigna un SQL a Meta. No usar «4 veces más caro» en la presentación hasta confirmarlo.

## Revisión en HubSpot → Anuncios (2 dic 2026)

- Informe por conjunto de anuncios, noviembre, «Primera interacción con anuncio», cuenta Lernit - Lapzo:
  - Clientes: 1 (Fellows, $60,000, conjunto «LAL&RMKT_SQL - ALL - Static_list_ Mayo_2026» de P1).
  - «Leads calificados por ventas» (SQL estándar de HubSpot) = 0 en todos: HubSpot no ve la etapa SQL propia de Lapzo, así que este informe no da SQL por anuncio.
  - «Oportunidades» = contactos con cualquier negocio (incluye no show y descalificados; el seminario web suma 74). Producto: 20 oportunidades → $2,341 c/u.
  - «Coste por oportunidad calificada» del conjunto principal de P1 = **$3,930** → probable origen del «alrededor de $4,000» de Santiago. No es costo por SQL.
  - Contactos de producto con primera interacción: 22 (la vista de BigQuery dice 23 leads).
- Contactos atribuidos a Meta en noviembre (con seminario): 117 con «todas las interacciones», 96 con «primera interacción».
- Ganados cerrados sep–nov cuyo contacto vino de Meta (fuente original redes pagadas): **2**
  - INFASA, $162,000, cierre 17 sep (contacto de nov 2024, campaña vieja de evaluaciones por competencias).
  - Fellows, $60,000, cierre 27 nov (contacto de nov 2026, P1).
  - La diapositiva 1/7 cuenta por mes de llegada del contacto, por eso solo muestra Fellows. Decidir cómo presentarlo.
- Ganados del mismo periodo por búsqueda pagada (Google): Gisnet, Grupo Thanos, Katcon, GIBRALTAR, Addiuva, QM Transports y, en parte, Gonac y Refaccionaria Mario García. Sirve para la diapositiva de Google.

## Audiencias de HubSpot hacia Meta (2 dic 2026) · para «Fugas críticas»

- **«HubSpot - Clientes Activos» (exclusión de clientes en P1)**: lista **estática** de **15 contactos**, creada en ago 2021, reglas sin tocar desde may 2024, último contacto agregado a mano el 19 mar 2026. HubSpot tiene **893 contactos en etapa «Cliente»**. Los demás clientes pueden ver anuncios de venta y, si llenan el formulario, cuentan como registro. Solución: lista activa «Etapa del ciclo de vida = Cliente» como exclusión en todas las campañas.
- **«HubSpot - Lista Dinámica SQLs» (Meta)**: viva, última sincronización 2 dic 2026. Es la semilla de los públicos parecidos de P1 y ACB.
- **«HubSpot - SQLs lista activa» (Meta)**: sin cambios desde el 23 oct 2026; en Google tamaño 0; en LinkedIn archivada. Revisar sus filtros.
- **«Acepta propuesta técnica»**: sin sincronizar desde jul 2024 (Meta, Google; vencida en LinkedIn).
- Listas subidas a mano en Meta (no se actualizan): «SQLs List 17 sep» (2025), «SQLs Lapzo 8 mayo 26», «Clientes lapzo 8 de mayo 26», listas de TaaS (oct 2025).
- Nota: en Audiencias, «Fuente · Última actualización» es cuando se editaron las reglas de la lista; la fecha útil es «Última sincronización».

## Hallazgos por conjunto de anuncios (nov 2026, primera interacción) · para «Optimización por calidad»

- Producto: 49 registros → 22 contactos (45%); $2,128 por contacto.
- Más baratos (públicos abiertos): P1 Core Audience $703, ACB Advantage+ $1,423, TaaS Advantage+ $1,771.
- Caros o nulos: TaaS parecidos a RRHH $4,724 (5 registros → 1 contacto), TaaS parecidos a C-level $4,730 sin contactos, ACB intereses RH 8 registros → 2 contactos.
- La única venta (Fellows) salió de «LAL&RMKT_SQL - ALL - Static_list_ Mayo_2026», que mezcla remarketing a SQL con públicos parecidos.
- Acciones propuestas: pausar TaaS C-level, bajar TaaS RRHH, mover dinero a públicos abiertos, separar remarketing de parecidos, medir por contacto real y SQL. Confirmar con más semanas antes de cortar.

## Para agregar a la presentación (después de leer la guía completa)

- **Configuración de atribución distinta por campaña** (comprobado con capturas de Meta, 2 dic 2026):
  - AI Course Builder: 7-day click (la más estricta).
  - P1: 7-day click, 1-day engagement.
  - TaaS: 7-day click, 1-day engagement, 1-day view (cuenta a quien solo vio el anuncio).
  - Dónde va: diapositiva de «Fugas críticas» o de «Optimización por calidad».
  - Mensaje: «Cada campaña cuenta registros con una regla distinta; TaaS se ve mejor de lo que es (5 registros → 1 contacto en RRHH). Propuesta: misma regla para todas, sin "solo ver"».
  - Respaldo: tabla en `guia-respaldo-propuesta-meta-ads.md`.

- **Por qué excluir a los SQL de los anuncios de venta** (para la diapositiva de audiencias o de nueva arquitectura):
  - Un SQL ya está en proceso con Ventas: pagar por mostrarle «Solicita una demo» no trae a nadie nuevo.
  - Si vuelve a llenar el formulario, Meta lo cuenta como registro nuevo y en HubSpot no es contacto nuevo (es parte de por qué 49 registros = 26 contactos).
  - Ver «agenda tu demo» después de hablar con Ventas se siente desordenado.
  - Excluir no es dejarlos sin anuncios: se les puede mostrar casos de éxito o testimonios en un frente aparte (opcional) que apoye a Ventas.

- **Búsqueda pagada vs Meta, noviembre** (corrige la hoja 6 de la guía):
  - HubSpot junta Google y Microsoft en «búsqueda pagada»: los 16 SQL son de los dos buscadores.
  - Google $203,037 (03_Evaluacion $75,136 · 02_Aprendizaje $60,102 · A_Aprendizaje 2.0 $36,625 · A_Marca $21,172 · ACB Search $10,002). Microsoft $23,953 (A_Lapzo_Evaluaciones $12,339 · A_Aprendizaje 2.0 $11,614). Ninguno tiene campaña de seminario.
  - Búsqueda pagada: $226,990 ÷ 16 SQL = $14,187. Meta producto: $46,819 ÷ 5 = $9,364.
  - $3,055 por SQL de Meta sale de la tabla de BigQuery (16 SQL), no de HubSpot.

- **Separar remarketing de prospección** (hoja 7b de la guía): el conjunto «LAL&RMKT_SQL - ALL - Static_list_ Mayo_2026» de P1 junta 10 listas (SQL de mayo + públicos parecidos + expansión). $11,791 (25% de producto) → 17 registros → 4 contactos → 1 venta. El contacto de Fellows se creó el 12 nov, no podía estar en la lista de SQL de mayo (deducción: vino de parecidos o expansión). Para la diapositiva de nueva arquitectura.

- **Dato de Fernando Nuñez (líder de Ventas), 2 dic 2026:** 260 clientes activos (empresas). HubSpot tiene 893 contactos en etapa «Cliente» (varias personas por empresa y posiblemente excliente sin actualizar). La lista de exclusión tiene 15 contactos. Pendiente: cuántos SQL vivos (en proceso comercial) hay hoy.

- **Listas de Ventas (2 dic 2026):**
  - «Clientes activos · Diciembre 2026»: 244 empresas «subscribed» (Fernando dijo 260). Nombres en formato de la plataforma (no de HubSpot); al menos un repetido (Regcheq). HubSpot tiene 1,268 empresas y 893 contactos en etapa «Cliente» → la etapa no sirve para excluir; usar esta lista (propiedad «Cliente activo = Sí» en HubSpot).
  - «SQL activos · Diciembre 2026»: 91 negocios abiertos. Por etapa (aprox.): Propuesta enviada 35 · Nurturing 17 · Negociación 16 · Lead calificado 9 · Hot Deal 4 · Prospección 4 · Cierre 2 · Pendiente de aprobación 1. Por «Channel Demand»: Marketing ~56 · Outbound ~17 · OUT/SDE 6 · Recovered 2 · otros 3.
  - De Meta (contacto de redes pagadas) en esa lista: Abramex, Consultoría Integra, Danone, Total Prevention, Cubica Industrial, ITM Group, Flexsteel (al menos 7). Ixsteam y Atheneo (SQL de nov) no aparecen: preguntar si se perdieron.
  - «Channel Demand = Marketing» no separa Google / Meta / orgánico: proponer subcanal.
  - Cruce de los 91 negocios abiertos con HubSpot (solo lectura, 2 dic): 88 tienen contactos; 3 sin contacto (Ryder, Tingo, Santander). **111 contactos** (110 con correo; 2 con correo personal). Etapa de esos contactos: SQL u «Oportunidad calificada».
  - Ojo: en HubSpot hay 1,466 contactos en etapa SQL y **30,632** en «Oportunidad calificada» → la etapa no sirve para armar la exclusión; usar «contactos con negocio abierto».
  - Clientes activos: cruzar por nombre es poco confiable (nombres de plataforma). Mejor pedir a Ventas/CS los correos de los usuarios administradores de las 244 cuentas, o marcar las empresas en HubSpot.

## Audiencias nuevas desde cero (acordado 2 dic 2026) · reemplaza las 4 listas de la propuesta

No se usan las audiencias existentes. Todas nuevas (reglas a validar con quien administra HubSpot; crearlas sí modifica HubSpot):

| # | Nombre | Quiénes | Tamaño aprox. | Uso |
|---|---|---|---|---|
| 1 | AUD · Clientes activos | Contactos de las 244 empresas que pagan hoy (correos de Ventas/CS o propiedad «Cliente activo = Sí») | ~500 | Excluir de venta · semilla de parecidos |
| 2 | AUD · Negocios abiertos | Contactos ligados a negocio abierto (lead calificado, prospección, propuesta, negociación, cierre, hot deal, nurturing) | ~111 | Excluir de venta |
| 3 | AUD · Exclientes | Contactos de empresas que fueron clientes y no están en las 244 | ~1,000 empresas | Recuperación (fase 2) |
| 4 | AUD · Negocios perdidos 12 meses | Contactos con negocio «Perdido» en 12 meses (sin descalificados) | por calcular | Remarketing con otro producto (fase 2) |
| 5 | AUD · SQL recientes 12 meses | Contactos cuyo negocio llegó a SQL o más en 12 meses | por calcular | Semilla de parecidos junto con la 1 (reemplaza «Lista Dinámica SQLs») |

Uso por frente: Prospección incluye abierto + parecidos a 1 y 5, excluye 1, 2 y registrados 30 días · Remarketing incluye visitantes del sitio (píxel 180 días) y registrados sin avanzar, excluye 1 y 2 · Contenido excluye 1 · Recuperación incluye 3 y 4, excluye 1 y 2. Google: 1 y 2 como exclusión.

Se retiran (archivar a las 2 semanas): todas las audiencias actuales de HubSpot y las listas subidas a mano en Meta. Cambiar semillas reinicia el aprendizaje: todo junto en la semana 1.

## Destino de las piezas por frente

- Prospección: página web con formulario (como hoy; mejor medición).
- Remarketing: página «agenda tu demo»; prueba de WhatsApp 4 semanas con ~15% del presupuesto de remarketing (~$1,700/mes), comparando % que llega a demo. Condición: respuesta de Ventas en menos de 1 h y cada conversación registrada en HubSpot.
- Contenido: página de registro al seminario o guía.
- Mensaje directo (IG/Messenger) y formulario de Facebook (Lead Ads): no como destino principal; solo pruebas.

## Campaña «Lo nuevo de Lapzo» (fase 2, venta cruzada y recuperación)

- Conjunto A · Clientes activos (lista 1): «Ya usas Lapzo, suma AI Course Builder». Mide productos agregados. Destino: página del producto o su ejecutivo de cuenta. Presupuesto chico ($2,000–$3,000/mes), cuidar frecuencia.
- Conjunto B · Exclientes (lista 3): «Lapzo cambió: mira lo nuevo». Mide regresos a demo. Destino: página de demo.
- Separados por mensaje, medición y presupuesto. Los clientes siguen excluidos de los demás frentes.
- Complemento de CS, correo y avisos en la plataforma; coordinar con Ventas y CS. Ideal para lanzamientos.

## Costo por SQL 2026 por canal (consultas de solo lectura, 2 dic 2026) · para diapositiva 1/7, Google y nueva arquitectura

HubSpot junta Google y Microsoft en «búsqueda pagada»: se compara Búsqueda (Google + Microsoft) vs Meta producto.

Gasto 2026 (ene–nov): Google $2,311,869 · Microsoft $282,492 · Búsqueda $2,594,261 (86% de anuncios) · Meta producto $415,909.

| Mes | Búsqueda gasto | Meta gasto | Búsqueda SQL (B) | Costo B | Meta SQL (B) | Costo B | Búsqueda costo A | Meta costo A |
|---|---|---|---|---|---|---|---|---|
| Ene | $303,747 | $40,386 | 3 | $101,249 | 1 | $40,386 | — | — |
| Feb | $239,260 | $38,758 | 5 | $47,852 | 1 | $38,758 | — | — |
| Mar | $209,336 | $31,160 | 7 | $29,905 | 2 | $15,580 | — | — |
| Abr | $167,183 | $26,522 | 3 | $55,728 | 0 | — | — | — |
| May | $181,060 | $30,006 | 2 | $90,530 | 0 | — | — | — |
| Jun | $204,122 | $70,417 | 7 | $29,160 | 2 | $35,209 | $15,702 | $23,472 |
| Jul | $251,376 | $56,691 | 11 | $22,852 | 2 | $28,346 | $13,230 | $28,345 |
| Ago | $279,915 | $26,414 | 7 | $39,988 | 0 | — | $9,997 | $8,805 |
| Sep | $291,143 | $21,245 | 7 | $41,592 | 2 | $10,623 | $12,658 | $7,082 |
| Oct | $240,129 | $27,491 | 14 | $17,152 | 10 | $2,749 | $14,125 | $6,873 |
| Nov | $226,990 | $46,819 | 13 | $17,461 | 4 | $11,705 | $14,187 | $9,364 |
| Ene–nov | $2,594,261 | $415,909 | 79 | $32,839 | 24 | $17,330 | | |

- Forma A: contactos que pasaron a etapa SQL (solo desde junio). Forma B: negocios creados en el mes que hoy están en SQL o más (lead calificado, validación, hot deal, propuesta, negociación, pendiente de aprobación, ganado; sin «Passdown»).
- Ventas ganadas ene–nov (por creación del negocio): Búsqueda 27 (~$96,000 c/u); Meta 4 (Tim Hortons, Gustinos, Prosesa, Fellows; ~$104,000 c/u).
- Por campaña Meta: ene–may «andy» $166,832 → 1 SQL (Gustinos, TaaS RMKT). El remarketing de TaaS trajo Gustinos y Tim Hortons con poco presupuesto (argumento para el frente de remarketing). Jul: P1 LeadAds 44 registros → 4 contactos → 0 SQL (ejemplo de registros que no sirven). Jul total $56,691 → 1 SQL; ago $13,207.
- No hubo un «antes» de $4,000: el mejor mes fue octubre ($2,749 B / $6,873 A).
- Mensaje: «Meta da SQL más baratos que búsqueda desde septiembre; búsqueda da más volumen y más ventas. Por venta cuestan parecido (~$100,000). No es apagar uno: es darle a cada uno su papel».
- Advertencias: forma B incluye contactos antiguos; redes pagadas puede incluir algo de LinkedIn; Microsoft no se separa en HubSpot; números chicos; negocios «Perdido» que pudieron pasar por SQL no contados.

## Gráficas por canal (grafica-costo-sql-canales-2026.html) y presupuesto · para la presentación

- Gráfica principal: «Por cada $100,000 invertidos» (ene–nov): SQL Meta 5.8 vs búsqueda 3.0 (casi el doble); ventas Meta 0.96 vs búsqueda 1.04 (igual). Mensaje: el reto de Meta no es traer gente, es que los SQL se vuelvan venta.
- Apoyo: costo por SQL por trimestre — Meta $27,576 / $63,473 / $26,088 / $5,308; búsqueda $50,156 / $46,030 / $32,897 / $17,301 (ene–mar, abr–jun, jul–sep, oct–nov).
- Detalle: Meta mes a mes con ▲/▼ y tabla.
- Edad (sep–nov, producto): 18–24 $258 por registro (solo TaaS, que empieza en 18), 25–34 $469, 35–44 $664, 45–54 $941, 55–64 $937, 65+ $615 ($6,147 invertidos). HubSpot no tiene edad: no se puede cruzar con contactos o SQL. Acciones: rango 25–64, puesto/nivel en el formulario, prueba 30–55 vs 25–64.

### Presupuesto propuesto (decide dirección)
- Fase 1 (semanas 1–6): Meta igual (~$47,000, en 3 frentes 60/25/15) · Google −$20,000 (pausar campañas sin leads; en la semana 23–29 nov dos campañas gastaron $19,941 sin leads) · Microsoft igual (~$24,000) · ~$20,000/mes en reserva.
- Fase 2 (desde semana 6, si Meta da SQL ≤ $7,000 y la prueba muestra que suma SQL): Meta a $60,000–$70,000 con la reserva, subiendo 20–30% cada 2 semanas. Google ~$183,000 (revisar sus campañas). Microsoft igual.
- Cuenta: con 5.8 SQL por $100,000, +$20,000 ≈ +1.2 SQL/mes (≈ +3.8 con el costo de oct–nov). Advertencias: el siguiente peso suele rendir menos que el promedio; Meta cierra igual que búsqueda (necesita seguimiento rápido de Ventas y remarketing).

## Siguiente paso: «Aprendizaje limitado» en Meta (pendiente)

- Revisar el estado de aprendizaje de cada conjunto de anuncios de producto (columna «Entrega» en el Administrador de anuncios: «Aprendizaje», «Aprendizaje limitado» o «Activo»).
- Hipótesis a confirmar: casi todos están en «Aprendizaje limitado», porque cada conjunto recibe ~1.3 registros por semana y Meta pide ~50 para terminar de aprender.
- Para cada conjunto: estado, desde cuándo, registros de la última semana, presupuesto diario y si hubo cambios recientes (los cambios reinician el aprendizaje).
- Usarlo como respaldo de la propuesta de pasar de 9 a 5 conjuntos y de enviar a Meta el aviso de «registro calificado» (más volumen que SQL).
- Agregarlo a la sección de puntos de fuga (punto 5, «Conjuntos que no aprenden») cuando se tenga el dato.

## Datos nuevos de la usuaria (2 dic 2026)

- **2025: 722 a $3,499 por lead.** Por confirmar: ¿«lead» = contacto, SQL o registro? ¿Solo Meta o todos los canales? (722 × $3,499 ≈ $2.53 M, parecido a la inversión anual de búsqueda + Meta, así que probablemente es de todos los canales). Comparar con 2026 con la misma definición.
- **Los clientes activos «finales» viven en Vitally** (plataforma de Customer Success), no en HubSpot. La lista de 244 activos sale de ahí.
- **La exclusión de clientes en Meta está mal por dos lados:** está incompleta (15 contactos para 244 clientes) y además puede excluir a **exclientes** que ya no son clientes y sí se podrían recuperar. La fuente correcta para la lista de clientes activos es Vitally (o una propiedad en HubSpot sincronizada con Vitally).
- **SQL y negocios en proceso (propuesta, negociación, etc.) no deben ver anuncios directos de venta de producto.** Confirma la lista «Negocios abiertos · Excluir» (~111 contactos de 91 negocios).
- Por revisar: ¿Vitally se puede conectar con HubSpot para que la propiedad «Cliente activo» se actualice sola?

## Cifras 2025 (de la usuaria, fuente: Vitally / tablero de Ventas)

- Pipeline total 2025: **$9,988,073.09**
- SQL 2025: **765**
- Ticket promedio: **$12,925.58** (por confirmar si es mensual, como el NMRR de la lista de SQL activos)
- Antes dio: 722 leads a $3,499 por lead (≈ $2.53 M de inversión).
- Cuentas (por confirmar): $2.53 M ÷ 765 SQL ≈ **$3,300 por SQL en 2025, todos los canales juntos** → es casi seguro el «~$4,000» que mencionó Santiago. No es de Meta solo, y no se compara con los $9,364 de Meta en noviembre.
- 765 × $12,925.58 = $9.89 M (cuadra con el pipeline, diferencia de ~1%).
- Para comparar 2026 con la misma regla falta: inversión total 2026 de todos los canales (incluye LinkedIn y otros) y SQL totales 2026 de la misma fuente (Vitally / Ventas).
- Confirmado: los 722 «leads» y los 765 SQL son lo mismo (SQL 2025), en dos reportes distintos. Costo por SQL 2025 todos los canales: **$3,300–$3,500** ($2.53 M ÷ 765 o ÷ 722). Pendiente: saber qué reporte es la fuente oficial (probablemente la diferencia es la fecha de corte o la regla de conteo).
- **Oficial (decidido por la usuaria): 765 SQL en 2025 → $2,526,278 ÷ 765 = $3,302 por SQL, todos los canales.** Usar este número en la presentación.
