# Auditoría Meta Ads × HubSpot · noviembre 2026

Corte: **últimos 30 días = 1 al 30 de noviembre de 2026** y **últimos 7 días = 24 al 30 de noviembre**. Datos sacados el 1 de diciembre de 2026 con los conectores de Facebook Ads (cuenta «Lernit - Lapzo», en pesos) y HubSpot. Solo cifras que dan las fuentes; lo que no se pudo ver se marca como «no disponible».

**Glosario rápido**
- *Registro*: el evento «Lead» del píxel de Meta (lo que Meta cuenta como resultado).
- *Costo por registro*: importe gastado ÷ registros.
- *Porcentaje de clics*: clics en el enlace ÷ impresiones.
- *Presupuesto a nivel campaña*: Meta reparte el dinero entre los conjuntos. *Presupuesto por conjunto*: cada conjunto tiene su propio presupuesto diario.
- *Aprendizaje limitado*: Meta no junta suficientes registros para terminar de aprender a quién mostrar el anuncio.
- *Oportunidad calificada de venta*: etapa del CRM. Las listas de Meta que dicen «SQLs» en el nombre son listas de esas oportunidades.
- *Parámetros de seguimiento (UTM)*: etiquetas en el enlace que le dicen a HubSpot de qué campaña y anuncio llegó cada persona.

---

## 1. Diagnóstico financiero real

### Venta de producto (3 campañas)

| Campaña | Presupuesto | Gastado 30 días | Registros Meta | Costo por registro (Meta) | Contactos nuevos en HubSpot | Costo por contacto real | Alcance | Frecuencia | Clics en el enlace | Porcentaje de clics | Costo por clic |
|---|---|---|---|---|---|---|---|---|---|---|---|
| P1 Plataforma (`P1_Lapzo_Leads_LAL - 2026`) | Nivel campaña · 500/día | 14,875.78 | 22 | 676.17 | 11 | 1,352.34 | 18,790 | 2.83 | 525 | 0.99 % | 28.33 |
| AI Course Builder (`AI_Course_Builder_Leads_MX_ABO_Oct26`) | Por conjunto · 600/día (250 + 150 + 200) | 17,176.16 | 17 | 1,010.36 | 10 | 1,717.62 | 27,860 | 2.81 | 866 | 1.11 % | 19.83 |
| TaaS (`Taas_ABO_23_Oct_2026`) | Por conjunto · 300/día (100 × 3) | 14,766.87 | 10 | 1,476.69 | 5 | 2,953.37 | 17,881 | 3.05 | 990 | 1.82 % | 14.92 |
| **Total producto** | | **46,818.81** | **49** | **955.49** | **26** | **1,800.72** | | | | | |

**Últimos 7 días (24–30 nov), producto:** 11,619.26 gastados, 5 registros en Meta (2,323.85 cada uno) y 3 contactos nuevos en HubSpot (3,873.09 cada uno). AI Course Builder gastó 5,562.13 por **1** registro.

### Evento gratuito (1 campaña)

| Campaña | Presupuesto | Gastado | Registros Meta | Costo por registro | Contactos de Meta en HubSpot | Costo por contacto real | Alcance | Frecuencia | Clics en el enlace | Porcentaje de clics | Costo por clic |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Webinar Registro de jornada 2027 (`RC_Webinar1dic_Leads_MX_CBO_Nov26`) | Nivel campaña · 4,000 en total (lleva 2,060.69) | 2,060.69 | 170 | 12.12 | 77 | 26.76 | 22,930 | 1.67 | 302 | 0.79 % | 6.82 |

Arrancó el 23 de noviembre, así que sus cifras de 7 y 30 días son las mismas.

**Lectura:** el costo por registro de Meta subestima el costo real. En producto, HubSpot solo tiene **26 contactos nuevos por 49 registros** de Meta (53 %). En el webinar, **77 por 170** (45 %). El costo por contacto que de verdad llegó al CRM casi duplica lo que dice Meta.

---

## 2. Tabla de fugas activas

| # | Tipo | Dónde | Dato | Qué pasa |
|---|---|---|---|---|
| 1 | **Ubicación** | TaaS · Audience Network | 3,522.32 gastados · 751 clics · **0 registros** | El 76 % de los clics de TaaS viene de apps de terceros. Por eso TaaS tiene el porcentaje de clics más alto (1.82 %) y el peor costo por registro. |
| 2 | **Ubicación** | TaaS · WhatsApp (estados) | 996.57 · 22 clics · 0 registros | |
| 3 | **Ubicación** | AI Course Builder · Audience Network | 363.37 · 203 clics · 1 registro | Mismo patrón: muchos clics y casi ningún registro. |
| 4 | **Ubicación** | P1 · Audience Network | 171.00 · 67 clics · 0 registros | Audience Network está encendida en los 10 conjuntos activos (ubicaciones automáticas). |
| 5 | **Anuncio con error** | TaaS › Advantage + › «Ad 1» | Estado «con problemas»: *CampaignHasNoValidPrimaryAdgroup* (anuncio de creatividad dinámica) · 2,359.86 gastados · 2 registros · porcentaje de clics 3.06 % | Es el anuncio con más gasto de TaaS. Tiene error de entrega y su creatividad no trae enlace propio. |
| 6 | **Anuncio sin registros** | TaaS › RRHH › «Ad 3 video - LP plan de talento» (desde el 10 nov) | 1,213.38 · porcentaje de clics 0.74 % · 0 registros | |
| 7 | **Anuncio sin registros** | TaaS › Dirección › «Ad 3 video - LP plan de talento» | 1,160.34 · porcentaje de clics 1.96 % · 58 clics · 0 registros | Sí hay clics y no hay registros: el problema está en la página, no en el anuncio. |
| 8 | **Anuncio sin registros** | TaaS › Advantage + › «Ad 2 - LP talento clave» | 1,034.97 · porcentaje de clics 1.32 % · 96 clics · 60 visitas a la página · 0 registros | Igual: 60 visitas a la página y ningún registro. |
| 9 | **Anuncio sin registros** | TaaS › RRHH y Dirección › «Ad 2 - LP talento clave» | 689.13 + 658.95 · 91 clics · 0 registros | |
| 10 | **Anuncio con más de 30 días sin registros** | AI Course Builder › «20261023_video_ACB_ChatLapzoIA» (3 conjuntos, desde el 23 oct) | 641.26 + 201.50 + 144.32 = 987.08 · 0 registros | |
| 11 | **Anuncio con más de 30 días sin registros** | AI Course Builder › «20261023_img_ACB_EligeQuienEnsena» en ACB_01 y ACB_03 | 472.03 + 460.12 · 0 registros | En ACB_02 el mismo arte sí dio 2 registros (331.56 cada uno). |
| 12 | **Mismo arte, otro público** | AI Course Builder › «CreaCursosMinutos» en ACB_03 (similares a oportunidades calificadas) | 4,829.23 · 2 registros · **2,414.62 cada uno** | El mismo arte cuesta 899.03 en ACB_01 y 649.77 en ACB_02. El público ACB_03 es la fuga, no el arte. |
| 13 | **Aprendizaje** | 9 de los 11 conjuntos activos con gasto | Estado «Aprendizaje limitado» | Solo salieron del aprendizaje el webinar y `LAL_SQL1%- Static_lists`. Con 49 registros al mes repartidos en 9 conjuntos, ninguno llega a lo que Meta necesita para aprender. |
| 14 | **Audiencia · exclusiones** | TaaS (3 conjuntos) | No excluye a nadie | Los clientes actuales pueden ver anuncios de TaaS. |
| 15 | **Audiencia · exclusiones** | AI Course Builder (3 conjuntos) | Excluye «Clientes lapzo 8 de mayo 26» (lista fija de mayo) y visitantes de la página, pero **no** «HubSpot - Clientes Activos» | La lista de mayo no incluye a los clientes que entraron después. |
| 16 | **Audiencia · superposición** | P1 y AI Course Builder | Los similares a «SQLs List - 17 sep», «SQLs Lapzo 8 mayo 26» y «HubSpot - Lista Dinámica SQLs» se usan en `ACB_03`, `LAL_SQL1%` y `LAL&RMKT_SQL` a la vez | Meta lo marca como «conjuntos con públicos similares» en P1 y en TaaS. |
| 17 | **Audiencia · edad** | TaaS (3 conjuntos) | 18 a 65 años | Las demás campañas usan 25 a 65. Advantage+ está encendido en todos los conjuntos, así que el rango es solo una sugerencia. |
| 18 | **Rastreo · parámetros de seguimiento (UTM)** | Toda la cuenta | Tres «medium» distintos: `paidsocial` (P1), `paid_social` (AI Course Builder y webinar), `paid` (TaaS). Tres «source»: `{{placement}}` (P1), `meta` y `facebook` | Para HubSpot son canales distintos y las comparaciones se rompen. |
| 19 | **Rastreo** | TaaS | El enlace no trae `utm_content` | No se sabe qué anuncio trajo a cada persona, salvo por el número de anuncio de Meta (hsa_ad). |
| 20 | **Rastreo** | Webinar | Los dos anuncios «Panel» usan el mismo `utm_content=meta-webinar-panel` | No se pueden comparar entre sí desde HubSpot. |
| 21 | **Rastreo · campos de HubSpot** | Propiedades «MKT UTM Campaign / Content / Source…» | Vacías en 24 de 26 contactos de producto | Solo se llenan en TaaS. Hoy la atribución sale de «Fuente de tráfico original» y de la primera página visitada, no de esos campos. |
| 22 | **Rastreo · píxel vs CRM** | Webinar: 170 vs 77 · Producto: 49 vs 26 | | La causa no se puede confirmar con estos datos. Hay que revisar si el evento «Lead» se dispara más de una vez o al cargar la página, y la ventana de atribución: el webinar y TaaS cuentan también a quien solo vio el anuncio (1 día); AI Course Builder cuenta solo clics (7 días). |

**Recomendaciones automáticas de Meta** (puntuación de oportunidad de la cuenta: 79 de 100):
- +3 puntos: subir el presupuesto de P1 («limitado por presupuesto»).
- +2 puntos: combinar conjuntos con públicos parecidos en P1.
- +1 punto: combinar conjuntos con públicos parecidos en TaaS.
- +1 punto por conjunto: video vertical 9:16 con audio para Reels (8 conjuntos).
- +1 punto: imágenes generadas con IA en «Retén a tu mejor gente».
- +1 punto: música automática en 15 anuncios de AI Course Builder.

**Mejoras creativas automáticas (Advantage+) encendidas:**
- **P1:** comentarios relevantes, brillo y contraste, «mejorar llamado a la acción», resúmenes. En «Retén a tu mejor gente» además: traducción de texto y animación de imagen.
- **TaaS:** carrusel a video, filtros de video y extensiones del sitio.
- **AI Course Builder y webinar:** ninguna.

**Anuncios ganadores (30 días):**
- Webinar «RC_Webinar1dic_Panel»: 162 registros, 11.49 cada uno.
- P1 «260507_capacitacion_uni _2» en `LAL&RMKT_SQL`: 17 registros, 683.77 cada uno. Lleva desde julio con frecuencia de 2.52 y **de ahí salió el único cliente ganado del mes**.
- AI Course Builder «CreaCursosMinutos» en `ACB_02` (intereses de RR. HH.): 649.77.
- TaaS «Ad 3 video - Copia» en RRHH: 4 registros, 479.35 cada uno. Está **en pausa** y su reemplazo («LP plan de talento») lleva 0.

---

## 3. Radiografía de calidad en HubSpot

**Volumen:** del 1 al 30 de noviembre entraron 104 contactos nuevos con fuente «Paid Social» que vienen de Meta (más 1 de LinkedIn): 77 del webinar y 26 de producto. El enlace trae el número exacto de anuncio en 98 de esos 104 (77 del webinar y 22 de producto). En los otros 6 solo se sabe la campaña. El 1 de diciembre entraron 6 más, que no cuentan en este corte.

**Problema de etapas:** los 104 quedaron con etapa de ciclo de vida «Oportunidad calificada», incluidos los 77 registros al webinar. El campo «Estado del lead» está vacío en todos. Esa etapa hoy no distingue a un registro al webinar de una oportunidad de venta real.

### Avance de los 26 contactos de producto (según la etapa de su negocio en HubSpot)

| Resultado | P1 Plataforma (11) | AI Course Builder (10) | TaaS (5) | Total |
|---|---|---|---|---|
| **Cliente ganado** | 1 (Fellows, 60,000 MXN; cerrado el 27 nov) | 0 | 0 | **1** |
| **Propuesta enviada** | 0 | 1 (Total Prevention, 90,000 MXN) | 0 | 1 |
| **Lead calificado** | 1 (Atheneo, 96,000 MXN) | 1 (Ixsteam, 170,368 MXN) | 0 | 2 |
| **Demostración agendada** | 1 (Exelia) | 0 | 0 | 1 |
| Contactado / seguimiento | 4 (3 contactados, 1 en nurturing) | 0 | 3 (nurturing) | 7 |
| No se presentó a la demostración | 2 | 3 | 0 | 5 |
| Sin moverse de «Nuevo lead» | 0 | 3 (del 13, 15 y 26 nov) | 1 (27 nov) | 4 |
| Descalificado | 2 | 2 | 1 | 5 |

**Lo que sí avanza:**
- 5 de 26 (19 %) llegaron a demostración agendada o más. **P1 es la campaña más barata y la que más avanza:** 3 de 11, con el único cliente ganado.
- AI Course Builder suma los dos negocios con monto más alto en curso (260,368 MXN entre los dos), pero 3 de sus 10 contactos no se presentaron a la demostración.

**Lo que se pierde en el camino:**
- **TaaS:** 14,766.87 MXN y **ningún contacto pasó de seguimiento**.
- **No se presentaron:** 5 de 26 contactos de producto no llegaron a su demostración.
- **Sin avanzar:** 3 negocios de AI Course Builder siguen en «Nuevo lead» después de 5 a 18 días. HubSpot marca último contacto el 27 nov, así que se les escribió pero la etapa no se actualizó.
- **Agenda automática fallida:** 2 contactos tienen «Estado de la demo: por confirmar» (la reserva automática falló).

**Webinar:** HubSpot no tiene a nadie avanzando a venta todavía (el evento es el 8 de diciembre). Las 100 inscripciones en el pipeline «[MKT] Webinars» siguen en «Registrado».

### Listas disponibles para exclusión y públicos similares

No tengo una herramienta para leer las listas de HubSpot directamente. Esto es lo que ya está sincronizado del lado de Meta:

| Lista (nombre en Meta) | Tipo | Uso hoy | Comentario |
|---|---|---|---|
| HubSpot - Clientes Activos | Lista de clientes | Exclusión solo en P1 | No se pudo ver si se actualiza sola. HubSpot tiene 893 contactos en etapa «Cliente». |
| Clientes lapzo 8 de mayo 26 | Lista fija | Exclusión en P1 y AI Course Builder | Se quedó en mayo. |
| HubSpot - Lista Dinámica SQLs | Lista de oportunidades | Base de similares en P1 y AI Course Builder | |
| SQLs Lapzo 8 mayo 26 / SQLs List - 17 sep | Listas fijas | Base de similares | Están repetidas con la dinámica. |
| Listas de contactos RRHH / CLevel - Taas | Listas fijas (oct 2025) | Base de similares en TaaS | |
| RMKT - Visitantes LP AI Course Builder - 180d | Visitantes de la página | Excluida en AI Course Builder; su conjunto de remarketing está en pausa | Meta le marca el tamaño mínimo. |

**Faltan en Meta:**
- Registrados al webinar (77 o más, para remarketing de producto después del 8 dic).
- Negocios con demostración agendada o ganados en noviembre.
- Descalificados (para excluirlos).

---

## 4. Acciones técnicas para esta semana

1. **Quitar Audience Network (y WhatsApp en TaaS)** en las ubicaciones de los 10 conjuntos activos. Se liberan unos 4,000 MXN al mes que hoy dan clics sin registros.
2. **Pausar los anuncios de TaaS sin registros:**
   - «Ad 3 video - LP plan de talento» (2 conjuntos).
   - «Ad 2 - LP talento clave» (3 conjuntos).
   - Revisar o duplicar «Ad 1» (con error de entrega) o reactivar «Ad 3 video - Copia».
   - Revisar las páginas `taas-plan-de-talento` y `taas-talento-clave`: tienen visitas y ningún registro.
3. **Mover el presupuesto de AI Course Builder fuera de ACB_03** (similares a oportunidades calificadas, 2,414.62 por registro) hacia ACB_02. Pausar en los 3 conjuntos «ChatLapzoIA» y, en ACB_01 y ACB_03, «EligeQuienEnsena».
4. **Juntar conjuntos para salir del aprendizaje limitado:** un conjunto amplio con Advantage+ por campaña de producto, o pasar AI Course Builder y TaaS a presupuesto a nivel campaña.
5. **Exclusiones en todas las campañas de producto:** «HubSpot - Clientes Activos» y una lista de descalificados de HubSpot. Agregarla también a TaaS y AI Course Builder.
6. **Unificar los parámetros de seguimiento (UTM)** en todos los anuncios:
   - `utm_source=meta&utm_medium=paid_social&utm_campaign={{campaign.name}}&utm_content={{ad.name}}`.
   - Quitar los que vienen escritos en el enlace de TaaS y AI Course Builder.
   - Dar un `utm_content` distinto a cada anuncio del webinar.
7. **Revisar el píxel** en las 4 páginas: que el evento «Lead» se dispare una sola vez y solo al enviar el formulario. Comparar 170 contra 77 en el webinar.
8. **HubSpot:**
   - Que los registros al webinar no entren como «Oportunidad calificada».
   - Mover de etapa los 3 negocios de AI Course Builder en «Nuevo lead».
   - Confirmar las 2 demostraciones «por confirmar».
   - Dar seguimiento a los 5 que no se presentaron.
9. **Crear en Meta** el público de registrados al webinar para la campaña de producto posterior al 8 de diciembre.

*Nada de esto se cambió en Meta ni en HubSpot: solo se leyó.*
