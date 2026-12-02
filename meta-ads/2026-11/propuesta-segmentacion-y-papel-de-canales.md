# Propuesta · Nueva segmentación y papel de los canales de anuncios

Borrador del 2 dic 2026. Cifras de noviembre 2026 (MXN) salvo que se diga otra cosa.
Fuentes: Meta Ads (cuenta Lernit - Lapzo), Google Ads (vía Supermetrics) y HubSpot (contactos, negocios, Anuncios y Audiencias).
Lo que es propuesta o supuesto está marcado como tal.

---

## 1. Punto de partida: por qué Meta no está convirtiendo

### 1.1 El embudo de producto en Meta, noviembre

| Paso | Cantidad | Costo por unidad | Paso a paso |
|---|---|---|---|
| Invertido (P1, AI Course Builder, TaaS) | $46,819 | — | — |
| Registros que cuenta Meta | 49 | $955 | — |
| Contactos reales en HubSpot | 26 | $1,801 | **53%** de los registros |
| Llegaron a demostración | 5 | $9,364 | **19%** de los contactos |
| Llegaron a SQL | 4 | $11,705 | **80%** de las demos |
| Cliente ganado | 1 (Fellows, $60,000) | $46,819 | **25%** de los SQL |

De septiembre a noviembre el costo por contacto real pasó de **$787 a $1,801 (▲ 129%)**.

### 1.2 Siete causas, con número

| # | Causa | Dato |
|---|---|---|
| 1 | **Demasiados conjuntos para el presupuesto.** Meta necesita del orden de **50 resultados por semana por conjunto** para salir de la fase de aprendizaje (regla general de Meta). | 9 conjuntos de producto · 49 registros al mes → **~1.4 registros por conjunto por semana** (49 ÷ 9 ÷ 4.3). Ningún conjunto llega ni al 3% de lo que Meta necesita: todos viven «aprendiendo». |
| 2 | **Meta optimiza por registro y nunca se entera de la calidad.** | Aviso de SQL hacia Meta: **0 de 20** desde junio. Aviso de cliente: 0. Solo recibe visitas a la página. |
| 3 | **Exclusión de clientes rota.** | La lista que excluye clientes es **estática con 15 contactos**; HubSpot tiene **893 clientes** (cubre el **1.7%**). TaaS **no excluye a nadie**. |
| 4 | **Públicos mezclados.** | El conjunto que más gasta en P1 ($11,791, **25%** de producto) mezcla remarketing a SQL con públicos parecidos: no se sabe cuál trajo la venta. |
| 5 | **Cada campaña cuenta los registros distinto.** | P1: 7 días clic + 1 día interacción. ACB: 7 días clic. TaaS: 7 días clic + **1 día solo por ver**. TaaS se ve mejor de lo que es (5 registros → 1 contacto). |
| 6 | **Semillas viejas.** | Listas subidas a mano: sep 2025, may 2026, oct 2025. Solo «Lista Dinámica SQLs» está viva. |
| 7 | **Interrupciones.** | 3 días sin anuncios (21–23 nov) por límite de gasto; producto pasó de 44 registros (1–18 nov) a 5 (19–30 nov). |

### 1.3 Lo que sí funciona (y hay que conservar)

| Conjunto | Costo por contacto real |
|---|---|
| P1 · Core Audience (público abierto) | **$703** |
| ACB · Advantage+ (público abierto) | **$1,423** |
| TaaS · Advantage+ (público abierto) | **$1,771** |
| Promedio producto | $2,128 |
| TaaS · parecidos a RRHH | $4,724 |
| TaaS · parecidos a C-level | $4,730 gastados, **0 contactos** |

Los públicos abiertos cuestan entre **33% y 83% menos** por contacto que el promedio. Los «parecidos» a listas viejas son los más caros.

---

## 2. Papel de cada canal

| | **Google = capturar demanda** | **Meta = generar y recuperar demanda** | **Microsoft = complemento de búsqueda** |
|---|---|---|---|
| A quién | Quien **ya busca** («LMS», «evaluación 360», «Lapzo») | Quien **aún no busca** pero encaja (líderes de RH, empresas sin RH para TaaS) + quien ya visitó y no se registró | Igual que Google, menor volumen |
| Qué se busca | Demos y SQL de alta intención | Contactos nuevos de calidad, impulso de productos (ACB, TaaS) y remarketing | SQL baratos |
| Gasto nov | $203,037 (**~74%** del total de anuncios) | $46,819 producto + $2,061 seminario | ~$24,000 (dato de la vista de BigQuery, sin verificar) |
| SQL nov (fuente original) | 16 · **$12,690** c/u | 5 · **$9,364** c/u | 4 · $5,988 c/u (sin verificar) |
| Ventas sep–nov (fuente original) | 6 (Gisnet, Grupo Thanos, Katcon, GIBRALTAR, Addiuva, QM) | 2 (INFASA $162,000; Fellows $60,000) | — |

### Cómo trabajan juntos aunque tengan papeles distintos

1. **Meta siembra, Google cosecha.** Alguien ve a Lapzo en Meta, días después busca «Lapzo» en Google y se registra. Señal a medir: **búsquedas de marca** (campaña «A_Marca» de Google) antes y después de cambios en Meta.
2. **Google trae visitas, Meta las recupera.** Quien llegó por Google y no se registró entra al remarketing de Meta (píxel del sitio).
3. **Las mismas exclusiones en los dos.** Clientes y SQL abiertos no ven anuncios de venta en ningún canal.
4. **Una sola regla para comparar.** Cada SQL cuenta **en un solo canal (fuente original)**. La vista de «todas las interacciones» se ve aparte, solo para entender el recorrido. Hoy esa regla no se cumple: la tabla por canal suma 36 SQL de anuncios cuando el total de noviembre, outbound incluido, fue 31.

---

## 3. Nueva estructura de Meta

**Principio: menos conjuntos, más resultados por conjunto.** De 9 conjuntos de producto a 5 en total.

| Frente | Campaña | Conjuntos | Público | Excluye | Presupuesto mensual (propuesta) | % |
|---|---|---|---|---|---|---|
| **1. Prospección** | Una campaña con presupuesto compartido | P1 Plataforma · AI Course Builder · TaaS (3) | **Abierto**, con «Lista Dinámica SQLs» como sugerencia | Clientes · SQL y negocios abiertos · registrados últimos 30 días | $28,000 (P1 $13,000 · ACB $10,000 · TaaS $5,000) | **60%** |
| **2. Remarketing** | Una campaña | 1 conjunto | Visitantes del sitio y páginas de producto (180 días, incluye tráfico de Google) + registrados sin SQL + seminario con correo de empresa | Clientes · SQL y negocios abiertos | $11,700 | **25%** |
| **3. Contenido** | Seminarios y recursos | 1 conjunto | Abierto | Clientes | $7,000 | **15%** |
| **Total** | | **5 conjuntos** | | | **$46,700** | 100% |

Matemática del cambio (supuesto: mismo costo por registro de noviembre, $955):
- Hoy: 49 registros ÷ 9 conjuntos = **5.4 registros por conjunto al mes**.
- Propuesta: prospección + remarketing ($39,700 ÷ $955 ≈ 42 registros) ÷ 4 conjuntos = **~10.5 por conjunto al mes** → casi **el doble** de datos por conjunto para que Meta aprenda.

### 3.1 Anuncios por conjunto y contenido

| Frente | Anuncios por conjunto | Qué contenido | ¿Mismo o diferente? |
|---|---|---|---|
| Prospección | **3 a 5** | El problema y el beneficio del producto: video corto (15–30 s), carrusel de funciones, imagen con dato fuerte | **Diferente por producto**. Dentro del conjunto se prueba **una sola variable a la vez** (formato o mensaje) |
| Remarketing | **3 a 4** | Casos de éxito, testimonios, demo grabada, comparativa, «agenda tu demo» | Diferente a prospección: habla a quien ya conoce a Lapzo |
| Contenido | **2 a 3** | Seminario o guía | Según el tema del mes |

- Rotar o refrescar anuncios cada **3–4 semanas**, o antes si la **frecuencia** (veces que la misma persona ve el anuncio) pasa de ~3 en prospección o ~6 en remarketing (supuesto de referencia).
- **Pausar** de inicio: TaaS parecidos a C-level ($4,730, 0 contactos) y el conjunto mezclado LAL&RMKT (se reparte en prospección y remarketing).
- **Revisar ubicaciones:** hoy todos los conjuntos aparecen en todas las ubicaciones automáticas (incluye red de audiencias, Threads, estados de WhatsApp y notificaciones). Hipótesis a probar: limitar a Facebook e Instagram en prospección y comparar el % de registros que llegan como contacto real.
- **Ventana de conteo igual para todas:** 7 días clic + 1 día interacción, sin «1 día por ver».

### 3.2 Qué optimiza Meta

| Etapa | Evento que optimiza | Por qué |
|---|---|---|
| Semanas 1–6 | Registro (como hoy) | Es el único evento con volumen suficiente (49/mes) |
| En paralelo | HubSpot le avisa **Registro calificado**, **SQL** y **Cliente** | Meta aprende quién vale y se pueden armar públicos con esos avisos |
| Después | Probar optimizar por **Registro calificado** | Más volumen que SQL (5/mes) y más calidad que registro. Definición propuesta: correo de empresa + 50 colaboradores o más. Dato de apoyo: 64% de los negocios que avanzan tienen 100 colaboradores o más (7 de 11) |

---

## 4. Audiencias de HubSpot

### 4.1 Nuevas (todas **activas**, se actualizan solas)

| Nombre sugerido | Regla (a definir con quien administra HubSpot) | Meta | Google |
|---|---|---|---|
| `AUD · Clientes · Excluir` | Etapa del ciclo de vida = Cliente (hoy **893**) | Excluir en todo · semilla de parecidos | Excluir en todo |
| `AUD · SQL y negocios abiertos · Excluir` | Etapa = SQL / Oportunidad, o negocio abierto | Excluir en prospección y remarketing | Excluir |
| `AUD · Registrados 30 días sin SQL · Remarketing` | Creado hace 30 días o menos, etapa Lead | Incluir en remarketing · excluir en prospección | Incluir en remarketing |
| `AUD · Seminario correo empresa · Remarketing` | Registrado al seminario + correo que no sea gmail/hotmail/outlook/yahoo | Incluir en remarketing | — |

Se conservan: **Lista Dinámica SQLs** (viva, semilla de parecidos) y **Leads tier 1 y tier 2** (viva en Google; conectarla también a Meta).

### 4.2 Qué pasa con las viejas

| Lista | Acción |
|---|---|
| HubSpot - Clientes Activos (estática, 15) | Reemplazar por `AUD · Clientes · Excluir`; archivar a las 2 semanas |
| Acepta propuesta técnica (sin sincronizar desde jul 2024) | Archivar; si sirve, rehacer como activa |
| SQLs lista activa (sin cambios desde 23 oct) | Revisar filtros; si repite la Lista Dinámica SQLs, archivar |
| Listas subidas a mano en Meta (SQLs 17 sep, SQLs 8 mayo, Clientes 8 mayo, TaaS RRHH y C-level) | Dejar de usar; archivar a las 2 semanas |

No se borra nada de inmediato: se cambian en las campañas y se archivan después de 2 semanas sin problemas.

### 4.3 Cómo se alimentan las listas nuevas

Las listas activas dependen de que **las etapas estén al día**. Hoy no lo están: la etapa «Demo Agendada» del contacto tuvo **3 contactos en todo el año**.

| Qué | Cómo |
|---|---|
| Etapa del contacto sigue al negocio | Automatización en HubSpot: negocio en «Demo agendado» → contacto a «Demo Agendada»; negocio «Ganado» → contacto a «Cliente» |
| Datos para «registro calificado» | Formularios con correo de empresa, empresa y número de colaboradores obligatorios |
| Sincronización | Al conectar la lista en Anuncios → Audiencias, HubSpot la actualiza sola en Meta y Google |
| Revisión | Cada mes: tamaño de cada lista y fecha de última sincronización |

---

## 5. Qué medir (más allá de clics)

### 5.1 Tablero semanal por canal (misma regla: fuente original)

| Indicador | Fórmula | Nov Meta producto | Meta propuesta |
|---|---|---|---|
| % registros que llegan como contacto real | contactos ÷ registros | 53% (26/49) | **≥ 70%** |
| % contactos que llegan a demo | demos ÷ contactos | 19% (5/26) | **≥ 25%** |
| % demos que llegan a SQL | SQL ÷ demos | 80% (4/5) | ≥ 80% |
| % SQL que cierran | clientes ÷ SQL | 25% (1/4) · histórico 7.9% | referencia 8–10% |
| Costo por contacto real | gasto ÷ contactos | $1,801 | ≤ $1,300 |
| Costo por SQL | gasto ÷ SQL | $9,364 | **≤ $7,000** (oct: $6,873) |
| % con correo de empresa | — | por medir | ≥ 60% |
| % empresas de 100+ colaboradores | — | por medir | ≥ 50% |
| Costo por peso de ingreso nuevo | gasto ÷ nMRR (como el reporte de Growth) | por calcular por canal | por definir |
| Frecuencia | impresiones ÷ alcance | por medir | prospección ≤ 3 · remarketing ≤ 6 |

### 5.2 La matemática de la meta

Con el mismo gasto ($46,819) y el mismo costo por registro ($955 → 49 registros):

| Escenario | Contactos (49 × %) | Demos | SQL (× 80%) | Costo por SQL |
|---|---|---|---|---|
| Hoy | 49 × 53% = 26 | 26 × 19% = 5 | 4 | $11,705 |
| Solo mejora la calidad del registro (70%) | 34 | 34 × 19% = 6.5 | 5.2 | ~$9,000 |
| Calidad 70% + demo 25% | 34 | 34 × 25% = 8.6 | **6.9** | **~$6,800** |

Es decir: **no hace falta más presupuesto** para llegar a ≤ $7,000 por SQL; hace falta que 70% de los registros sean contactos reales y que 1 de cada 4 llegue a demo.

---

## 6. Calendario (6 semanas)

| Semana | Qué |
|---|---|
| 1 | Listas activas nuevas · exclusiones en Meta y Google · avisos de SQL, cliente y registro calificado hacia Meta · pausar TaaS C-level y las 2 campañas de Google sin leads ($19,941 en la semana 23–29 nov) |
| 2 | Armar los 3 frentes de Meta (5 conjuntos) · misma ventana de conteo · anuncios nuevos por frente |
| 2–6 | Prueba de incrementalidad: apagar Meta para un grupo o región y medir si bajan los SQL y las búsquedas de marca |
| 6 | Decisión: si Meta da SQL a ≤ $7,000 y suma SQL nuevos, sube presupuesto (con lo liberado de Google). Si no, Meta queda solo para remarketing y contenido |

## 7. Por confirmar antes de presentar

- Regla con la que la tabla de BigQuery y el reporte de Growth asignan SQL por canal (16 de Meta vs 5 en HubSpot).
- Número de anuncios activos por conjunto hoy (no revisado en esta auditoría).
- Datos de Microsoft Ads (solo vienen de la vista de BigQuery).
- Los porcentajes de reparto del presupuesto y las metas son propuesta inicial; se ajustan con quien administra las campañas.
