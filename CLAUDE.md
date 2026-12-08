# Instrucciones para Claude · Marketing-Reports (Lapzo)

Quien trabaja aquí es la Content & Social Media Specialist de Lapzo. No programa:
explícale todo en español, sin jerga técnica, y encárgate tú de Git.

## De dónde salen los datos

| Red | Fuente | Nota |
|---|---|---|
| **LinkedIn** | **HubSpot** (Social) para las cifras por post; **Metricool** para lo que HubSpot no da | Impresiones, reacciones, comentarios y compartidos por post salen siempre de HubSpot, para que la comparación con septiembre y octubre siga pareja. Desde el 30 nov 2026 LinkedIn está conectado en Metricool (marca go_lapzo): de ahí salen solo seguidores (totales y nuevos), clics, tipo de post, video (reproducciones y tiempo visto) y perfil de seguidores (industria, nivel, tamaño de empresa, función, país), marcados «de Metricool». Si Metricool no tiene un dato, se marca "no disponible". |
| **Instagram, Facebook, TikTok** | **Metricool** (conector MCP) | Si Metricool no está conectado, avisa y pide conectarlo en claude.ai → Connectors y abrir un chat nuevo. No uses otra fuente en su lugar. Si Metricool sí está conectado pero le falta un dato o una publicación que HubSpot sí tiene (por ejemplo, comentarios y compartidos de reels de Facebook o historias), complétalo con HubSpot y márcalo en el reporte como «de HubSpot». Lo mismo si Metricool se queda atrás en una publicación (no se ha actualizado y da una cifra mucho menor que HubSpot, por ejemplo menos de la mitad o 0): usa la de HubSpot, márcala «de HubSpot» y anota en el reporte qué pasó. Las diferencias pequeñas en reels de Facebook no cuentan: Metricool da reproducciones y HubSpot impresiones. |
| **Meta Ads (pagado)** | Conector de Facebook Ads | |

- Nunca inventes ni estimes cifras. Si un dato no existe en la fuente, dilo.
- No descargues ni abras archivos de video de Metricool (ni de otra fuente) para medir su duración u otro dato. La usuaria lo autorizó solo una vez, el 23 de noviembre de 2026, para los reels de noviembre. En adelante, la duración de los reels de Instagram y Facebook se marca "no disponible", salvo que usen el mismo archivo que su TikTok o que la usuaria la dé.
- Mismas definiciones para todas las redes:
  - Interacciones = likes + comentarios + compartidos.
  - Tasa de interacción = interacciones ÷ impresiones.
- Periodo por defecto: el mes calendario anterior completo.

## Dónde se guarda cada cosa

- Reporte de redes orgánicas: `rrss/AAAA-MM/`
- Reportes de Meta Ads: `meta-ads/AAAA-MM/`
- Lo aprendido de cada mes: `APRENDIZAJES.md` (lo más reciente arriba)
- Cada reporte nuevo se agrega a la tabla del `README.md`.

## Cómo se escribe el reporte (acordado el 26 de noviembre de 2026)

El diseño aprobado está en el lienzo https://claude.ai/artifact/5Fgr9QjJrsWAwQUQszdSyX y copiado en `herramientas/diseno-reporte/` (`mensual.dc.html` y `semanal.dc.html`). `generar_rrss.py` se ajusta a ese diseño. El diseño lo arma `herramientas/vista_nueva.py` con los datos de `datos_rrss.py`; lo anterior de la página queda abajo, bajo «Más detalle». Lo único que se escribe a mano está en `vista_nueva.py`: `RESUMEN` (por mes: qué funcionó, qué dio alcance con poca interacción, qué cambiamos, y repetir/ajustar/probar para la parrilla) y `NOTA_PIEZA` (por semana y pieza, la frase de qué pasó). Al correr la semana se agregan las frases de cada pieza nueva, y al cerrar el mes, su `RESUMEN`. El número y nombre de cada pieza van en `PIEZA` de `datos_rrss.py`; las publicaciones que no cuentan (borradas o repetidas por decisión de la usuaria) en `BORRADAS`.

- **Mensual, en este orden (rediseño ejecutivo aprobado el 30 nov 2026):** portada en tarjeta (LAPZO · SOCIAL MEDIA PERFORMANCE, mes en etiqueta violeta, «Resultados de redes sociales», 4 KPI grandes con ícono: piezas únicas, impresiones, interacciones y tasa con «sin Facebook», y «Lectura del mes») → índice de secciones → 01 Resumen ejecutivo (interacciones por semana en barras, anillo «de dónde vinieron las impresiones» y 3 bloques: lo que funcionó, lo que debemos vigilar, qué haremos el siguiente mes; texto en `RESUMEN[mes]`: `lectura`, `lectura_sub`, `bloques`) → 02 Del contenido al lead (embudo con conversión entre etapas) → 03 Resultados por plataforma (mes contra mes por red con el último mes resaltado, e interacciones por mes; según su papel) → 04 Qué funcionó por formato → 05 Mejores contenidos (top contenidos, top 3 y mucho alcance, poca interacción) → 06 Horarios y días → 07 Hallazgos y siguientes acciones (hipótesis de `PAPEL_NOTA` y repetir/ajustar/probar) → Anexo (por pieza, orgánico vs BOFU) → Más detalle. Violeta como color principal; verde y rojo solo para subidas y bajadas. Un mes en curso dice «Cierre preliminar · datos al …» (`estado` en `MESES`), no «parcial».
- **Semanal:** 4 tarjetas contra la semana anterior → por red → metas por red (KR6) → leads de la semana (contactos, leads contra la meta del KR3, de dónde llegaron, tabla sin nombres y avisos de `LEADS_URGENTES`) → por día y hora → cada pieza, red por red (formato, barra de interacciones, impresiones, tasa, link y una frase de qué pasó). El desglose por red de cada pieza va en el semanal, no en el mensual.
- **Comparaciones limpias:** mismos días y mismas redes en los dos lados. Si una red distorsiona (los reels de Facebook), se da también la cifra sin esa red en los dos meses o semanas.
- **Colores:** verde ▲ si sube más de 5 %, rojo ▼ si baja más de 5 %, gris = si se mantiene; al lado, en letra normal y del mismo color, cuánto cambió («subió 0.7»). Tasa por pieza: verde 3.5 % o más, gris 1.5–3.5 %, rojo menos de 1.5 %.
- **Nombres de las métricas (1 dic 2026):** siempre «impresiones (alcance)», «interacciones (engagement)» y «tasa de interacción (engagement rate)». En el reporte v2.0 lo aplica `herramientas/reporte_v2/terminos.py` a todo el texto (no a fórmulas ni al centro de las gráficas).
- **Contenido (pilar, tono, tipo):** se compara con la tasa sin Facebook y se muestra la de con Facebook en gris al lado. Orden: piezas por pilar / tema → tasa por pilar → tono dentro del pilar ganador.
- **Costo por registro de Meta Ads:** producto y webinar siempre por separado; el promedio de todo junto no sirve para comparar.
- **Colores por red:** LinkedIn azul, Instagram rosa, Facebook verde, TikTok negro. Orden siempre: LinkedIn, Instagram, Facebook, TikTok (tablas, gráficas, viñetas y formatos, con la red primero: «LinkedIn · Carrusel»).
- **Notas «?»** que se abren: impresiones, interacciones, tasa (con un ejemplo), pieza única, contacto o lead, y por qué bajó algo.
- **Nunca «no funcionó» sin decir en qué:** se dice «mucho alcance, poca interacción» y se explica la causa.
- **Piezas:** «únicas + BOFU = total». Cada pieza con su número y el nombre de la hoja de planeación.
- **Formatos:** salen de la columna Formato de Seguimiento (Estático, Estático + copy, Carrusel, Reel, Evento de LinkedIn). En LinkedIn el carrusel se sube como PDF, pero se anota «Carrusel». Para septiembre y octubre, la pestaña «Formatos octubre (LinkedIn)» de la hoja.
- **Explicaciones en viñetas,** una por red y en el orden de las redes.
- Mismo corte para todo el reporte; lo que salió después del corte se dice («entra en el siguiente corte»).

## Día y hora, y tarea de análisis (30 de noviembre de 2026)

- **Hora de publicación:** al correr la semana, agrega a `HORA_UTC` de `datos_rrss.py` la hora real de cada publicación nueva (HubSpot `publishAt`, en UTC; la clave es el id final del enlace). El semanal y el mensual muestran «Por día y hora de publicación» y la hora en cada red de «Cada pieza».
- **Tarea de análisis:** la usuaria saca los aprendizajes de la semana en la página privada «Tarea de análisis» (https://claude.ai/artifact/Rjtcu3AaMtYDJWRLQqbe9N): preguntas guiadas con los datos, su teoría y la revisión de Claude, guardadas en su base de datos (`tareas/<lunes>/preguntas` y `tareas/<lunes>/cierre`). Cada lunes se arma la tarea de la semana nueva con 4 o 5 preguntas sobre lo que más llame la atención, y al terminar se leen sus respuestas para escribir `APRENDIZAJES.md`. Los aprendizajes son los de ella; Claude añade el dato y el método.
- **Métodos acordados:** 1) ¿funcionó en qué? (alcance o reacción, según el papel de la red); 2) comparar contra la misma red y semana; 3) una variable a la vez; 4) calcular lo esperado antes de juzgar un cero.

## Dónde se ve la página de reportes (30 de noviembre de 2026)

La usuaria ve los reportes en la página privada de Claude «Reportes de redes Lapzo»: https://claude.ai/artifact/3Uxd9Hrrx9rx6uH8DRXqkX. GitHub Pages no está activado en este repo, así que subir a `main` no cambia esa página. Cada vez que se regenera el sitio (al correr la semana, al cerrar el mes o al cambiar el diseño), además de subir a `main` se arma la versión para esa página con `SALIDA=<carpeta temporal> ARTIFACT=1 python3 herramientas/generar_rrss.py` y se vuelve a publicar en ese mismo link con todos sus archivos (`index.html` como página y las demás páginas como archivos). Si no se publica ahí, la usuaria sigue viendo la versión anterior.

## Tarjeta de SQL de Julio en Discord (4 de diciembre de 2026)

Cada SQL de Julio Herrera (Field Sales Pipeline → Lead Calificado) se publica en el canal win-sdr con la tarjeta de `herramientas/sql_tarjeta/` (plantilla de Claude Design) y un mensaje que etiqueta a Julio y al SDE. Lo hace una tarea programada de lunes a viernes a la 1:07 pm y a las 5:07 pm (hora de Ciudad de México), y publica todas las SQL nuevas desde la revisión anterior. Los mensajes salen como «Lapzo Growth Marketing», con Lapzi de foto. Cómo funciona, de dónde sale cada dato y cómo agregar el ID de Discord de un SDE nuevo: `herramientas/sql_tarjeta/LEEME.md`.

## Estatus de reuniones en HubSpot (8 de diciembre de 2026)

Read AI no actualiza las reuniones a las que no entró, y se quedan como «Programada». Una tarea programada (lunes a viernes, 6:23 pm de Ciudad de México) las corrige con la grabación de Read AI, las duplicadas o la hoja de Julio «Cómo fue la semana | Demos», y pregunta en Discord las que no tienen resultado. Nunca se marca una reunión sin evidencia. Detalle: `herramientas/reuniones_status/LEEME.md`.

## Chats de reportes con dos repos

En los chats de reportes se abren dos repos, los dos en su rama `main`:

| Repo | Papel | ¿Se modifica? |
|---|---|---|
| **Marketing-Reports** (este) | Donde se trabaja: reportes, leads, aprendizajes y el sitio. | Sí, con la regla de abajo. |
| **Lapzo-contenido-RRSS** | Referencia: pilares, formatos, voz de marca, cómo se responde y reglas del registro de leads. Manda sobre el plugin instalado. | Solo si un aprendizaje cambia cómo se hace el contenido o cómo se responde: se propone el cambio en la skill que corresponde y se sube solo con visto bueno. |

- Lo que mide (cifras, hipótesis, qué funcionó) va solo en Marketing-Reports.
- Lo que cambia la forma de trabajar (una respuesta aprobada, una regla del registro, un formato que se deja) va también en Lapzo-contenido-RRSS.
- Al preguntar si se sube, nombra siempre de qué repo es el `main`: "¿Subimos al `main` de Marketing-Reports…?" o "¿Subimos al `main` de Lapzo-contenido-RRSS…?". Si son los dos, pregunta por los dos.

## Al terminar un trabajo: SIEMPRE preguntar antes de subir

Antes de preguntar si se sube, **muestra siempre un resumen corto en dos listas** (decidido el 30 nov 2026):

1. **Cambios que se van a subir:** qué cambió, en palabras simples (por ejemplo: «reporte semanal del 23 al 29 nov», «sección de leads en el semanal», «instrucciones: nueva regla de BOFU»), y si también se actualiza la página «Reportes de redes Lapzo».
2. **Lo que queda pendiente:** lo que no se termina en este chat (por ejemplo: cierre de mes, preguntas sin contestar de la tarea de análisis, datos que faltan en la hoja, plugin por publicar), para que no se pierda.

Después de las dos listas, **pregunta cada vez**:

> "¿Subimos al `main` de Marketing-Reports el reporte y lo aprendido?"

- Si dice que sí: guarda el reporte en su carpeta del mes, agrega los aprendizajes
  a `APRENDIZAJES.md`, actualiza el `README.md` y sube todo directo a `main`
  (no dejes ramas sueltas `claude/...`). Confirma con el link de lo que quedó.
- Si dice que no: no subas nada y recuérdale que lo hecho se pierde al cerrar el chat.
- Nunca subas a `main` sin esa confirmación.

## OKRs de contenido (pestaña `okrs/`)

La pestaña OKRs muestra el avance del plan de OKRs Q4 2026 de la usuaria. Se regenera con `python3 herramientas/generar_rrss.py`; los números fijos están en `OKR` de `herramientas/datos_rrss.py`.

- **KR1 · Piezas al mes** (meta 25+/mes, 75 en el trimestre; línea base 5): una pieza cuenta una vez aunque salga en varias redes. Los anuncios BOFU se suman por mes en `OKR["bofu"]` (octubre: 5 de AI Course Builder). Las 5 piezas de TaaS de octubre no cuentan y se muestran como dato punteado («+5 de TaaS que no se contaron este mes»); las nuevas de TaaS (P24 a P28) cuentan cuando se publiquen.
  - **Conteo manual por mes** (`OKR["kr1_org"]` y `OKR["kr1_nota"]` en `herramientas/datos_rrss.py`): cuando los datos de Metricool o HubSpot de `P` no llegan al día, las piezas orgánicas únicas del mes se cuentan con la hoja de planeación y se escriben ahí; ese número manda sobre el cálculo automático. Noviembre 2026 quedó en 20 al 26 nov (incluye P8; P1 se cuenta en octubre). **Al correr la semana o cuando la usuaria pida actualizar los OKRs**, se vuelve a contar con la hoja (una pieza cuenta el día de su primera red) y se actualiza; cuando `P` ya tenga el mes completo, se quita el conteo manual de ese mes.
  - **Anuncios BOFU por mes** (`OKR["bofu"]` y `OKR["bofu_txt"]`): noviembre 2026, 6: 5 de TaaS (P24 a P28) y 1 de Plataforma completa (P6), solo pagados; un BOFU con la pieza hecha cuenta aunque Seguimiento diga «Sin programar». Una pieza que también sale en orgánico (P31 Webinar, P5, P21) cuenta una sola vez, en orgánicas.
- **KR2 · Engagement**: se muestra como % de crecimiento de las interacciones totales (todas las redes) del mes en curso contra los mismos días del mes anterior (del 1 al día del corte), con la gráfica de interacciones totales por semana y los comentarios del mes. Lo que importa es que vaya subiendo y que haya comentarios (decidido el 23 nov 2026; antes era promedio por publicación).
- **KR3 · Leads** (meta 1+/semana): cuenta como lead cada contacto de la hoja «Registro de leads orgánicos (redes)» que ya tiene teléfono o correo (o ambos), haya tenido seguimiento de Ventas o no. Sin teléfono ni correo sigue siendo contacto.
- **KR4 · Reporte semanal** (meta 100 %): cada semana con reporte guardado en `rrss/semanal/` cuenta, desde el 10 de noviembre de 2026.
- **KR5 · Edición de video automatizada**: cumplido al 100 % (confirmado el 23 de noviembre de 2026). Solo cambia si la usuaria dice otra cosa.
- **KR6 · Desempeño por red** (meta personal de la usuaria, desde diciembre de 2026; decidido el 30 nov 2026): cada red se mide según su papel, no con la misma tasa. LinkedIn = conversación (impresiones promedio por post, compartidos, comentarios); Instagram = comunidad (tasa, impresiones promedio); Facebook = alcance (mediana de vistas de reels y seguidores netos); TikTok = descubrimiento (vistas promedio). Bases, metas mensuales y semanales en `OKR["kr6"]` de `datos_rrss.py`; se muestra en la pestaña OKRs y en cada semanal («Metas por red»). El KR2 se queda (está en el plan con su líder).
- Cada lunes, con «Corre la semana», se actualiza la pestaña y en el resumen se pregunta si hubo anuncios BOFU nuevos para sumarlos.
- No se escriben notas sobre acuerdos con el líder: solo el dato.

## Cruce con la parrilla

Al analizar, clasifica cada publicación por **pilar y formato** según el repo/plugin
`Lapzo-contenido-RRSS`. Los aprendizajes deben decir qué tipo de contenido repetir,
ajustar o dejar de hacer, para usarlos al armar la parrilla del mes siguiente.

## Skills y reglas de contenido

Para pilares, tipos de contenido, formatos y cómo leer la hoja
"Planeación y Seguimiento de Contenidos", usa **solo** el plugin `lapzo-contenido-rrss`.

- Si hay duda o el plugin parece desactualizado, manda lo que diga el repo
  `MarketingLapzo/Lapzo-contenido-RRSS` (rama `main`).
- No uses otras skills de Lapzo: `lapzo-context`, `manual-rrss-lapzo`, `lapzo-design`,
  `lapzo-rrss-referencia`, `lapzo-ads-copy`, `lapzo-icps`, `calendario-industrias-lapzo`,
  `lapzo-outbound-*`, `lapzo-mkt-brief-daily`.
