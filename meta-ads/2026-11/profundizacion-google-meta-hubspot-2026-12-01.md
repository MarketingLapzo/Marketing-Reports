# Segunda capa · Google Ads frente a Meta Ads en HubSpot · noviembre 2026

Corte: **1 al 30 de noviembre de 2026** (y 24 al 30 de noviembre cuando se indica). Datos leídos el 1 de diciembre de 2026, sin cambiar nada en las plataformas:
- **Google Ads:** cuenta «Lapzo» (6636648590, en pesos), leída por el conector de Supermetrics.
- **HubSpot y Meta Ads:** sus conectores.

«No disponible» = el conector no deja leer ese dato.

**Cómo se lee cada etapa**
- **Contacto nuevo:** se creó en HubSpot en noviembre con fuente original «Paid Search» (Google) o «Paid Social» (Meta).
- **Demostración agendada:** el negocio pasó por «Demo Agendado» o «Demo agendada».
- **Lead calificado:** el negocio pasó por esa etapa del pipeline. Es la etapa que Ventas usa para «oportunidad calificada».
- **Etapa SQL:** etapa de ciclo de vida del contacto llamada «SQL» (oportunidad calificada de venta).
- **La etapa de ciclo de vida «Oportunidad calificada» no sirve para medir:** HubSpot la pone sola a todos los contactos de anuncios, a 1 o 2 minutos de crearse.

---

## 1. Rendimiento real de Google Ads en HubSpot

### Totales del mes

| | Google Ads | Meta Ads (solo producto) |
|---|---|---|
| Importe gastado | **203,036.86 MXN** | 46,818.81 MXN |
| Conversiones que reporta la plataforma | 72.0 (37 «HubSpot - Lead», 27 «P1 - Meeting Booked», 8 «HubSpot - SQL») | 49 registros |
| Contactos nuevos en HubSpot | **36** | 26 |
| Costo real por contacto en HubSpot | **5,639.91 MXN** | **1,800.72 MXN** |
| Llegaron a demostración agendada o más | 9 (25 %) | 5 (19 %) |
| Costo por negocio que llegó a demostración o más | **22,559.65 MXN** | **9,363.76 MXN** |
| Llegaron a lead calificado o más | 6 | 4 |
| Llegaron a propuesta enviada o más | 5 | 2 |
| Cliente ganado | **0** | 1 (Fellows, 60,000 MXN) |
| Contactos en etapa SQL | 5 (13.9 %) | 1 (3.8 %) |
| Monto de negocios abiertos o ganados con monto capturado | 629,951 MXN (0 ganado) | 416,368 MXN (60,000 ganado) |
| Pesos de negocio por cada peso invertido | 3.10 | 8.89 |

**Últimos 7 días (24–30 nov):** Google gastó 45,402.38 MXN y entraron 2 contactos nuevos a HubSpot (22,701.19 MXN cada uno).

**No son de Google y no se cuentan arriba**, aunque HubSpot los marque como «Paid Search»:
- 11 contactos de Microsoft Ads (campañas «ma_p1_aprendizaje 2.0» y «ma_p1_lapzo_evaluaciones»).
- 1 que llegó desde chatgpt.com.

El gasto de Microsoft Ads queda como no disponible: no se leyó esa cuenta.

### Embudo de los 36 contactos de Google, por etapa del negocio

| Etapa | Contactos | Negocios |
|---|---|---|
| Negociación | 1 | VENTO, 119,251 MXN |
| Propuesta enviada | 4 | Distribuidora de Auto Industrias 150,000 · Laboratorio Avimex 144,000 · ALCODM 116,700 · Casas KREA 40,000 |
| Lead calificado | 1 | Tecnológico de Monterrey, 60,000 (ya es cliente: venta adicional) |
| Demostración agendada | 3 | administración simple · Grobsa · Eugenia |
| Contactado o seguimiento | 9 | |
| No se presentó | 4 | |
| Sin moverse de «Nuevo lead» | 1 | |
| Descalificado o perdido | 13 | 7 de CETIS 33 · IMIA perdido |
| Cliente ganado | 0 | |

**Fuga de calidad en Google: CETIS 33.** 9 de los 15 contactos de «03_Evaluacion_Desarrollo_Clima» vienen del mismo correo escolar (cetis33.edu.mx). Llegaron entre el 13 y el 20 de noviembre con nombres de empresa inventados («google», «pan makey», «Recursos humanos»…). 7 ya están descalificados. Google los contó como conversiones «HubSpot - Lead», así que aprendió a buscar más gente así.

---

## 2. Detección de pago doble

### Misma persona o empresa pagada en los dos canales en noviembre

| Cruce | Resultado |
|---|---|
| Contactos nuevos de Google (36) contra contactos de Meta (26 de producto + 77 del webinar), por correo | **0 coincidencias** |
| Mismas empresas (dominio del correo) en Google y en Meta | **0 coincidencias** |
| Contactos de Meta de producto cuya última visita vino de Google | **0** (su última fuente es Paid Social o tráfico directo) |
| Contactos del webinar cuya última visita vino de Google | **0** (los 77 tienen última fuente Paid Social) |

**Conclusión:** en noviembre no hay pago doble visible entre Google y Meta.

**Límite de este cruce:** HubSpot guarda solo la primera y la última fuente de cada contacto, no los pasos de en medio, y no registra a quien vio un anuncio sin hacer clic. Las impresiones compartidas entre los dos canales quedan como no disponible.

**Un caso entre periodos distintos:** la empresa Flacso México entró a HubSpot en 2022 por Google («Paid Search»). En noviembre volvió a entrar pagada por Meta (campaña TaaS) y está en seguimiento.

### Contactos pagados que ya eran clientes (893 contactos en etapa «Cliente»)

| Canal | Empresa | Cliente desde | Campaña | Qué pasó |
|---|---|---|---|---|
| Google | Azúcar Tababuela | 29 jun 2026 | A_Marca (búsqueda de «lapzo») | Se pagó el clic de un cliente actual. Su negocio está en «Contactado». |
| Google | Tecnológico de Monterrey | 16 ago 2022 (1,560 contactos en HubSpot) | 02_Aprendizaje_Capacitacion | Venta adicional de AI Course Builder en «Lead calificado» (60,000 MXN). Se pagó, pero sí genera negocio. |
| Meta | Ninguno | | | Fellows se volvió cliente el 27 nov **a partir** del anuncio de Meta: no era cliente antes. |

### Empresas que ya estaban en HubSpot antes de noviembre (prospectos recuperados con pauta)

| Canal | Empresas que ya existían | De cuántas | Nombres |
|---|---|---|---|
| Google | 12 | 36 (33 %) | ALCODM (2024), VNA Group (2025), Eugenia (2025), Miempresa, PRODIESA (2022), IAndes Caracas (2022), TRANSTEK (2022), Goldco (2022), Scotiabank (2021), Laboratorio Avimex (2021), Tec de Monterrey y Azúcar Tababuela (clientes) |
| Meta, producto | 6 | 26 (23 %) | Zendere (2021), Grupo Estrella Roja (2021), ITM Group (2022), Flacso (2022), Bizee (ago 2026), Fellows (2025) |
| Meta, webinar | 1 | 77 | Vulcan Materials (2023) |

**Lectura:** el pago doble real está **dentro de Google**, no entre canales. La campaña de marca («A_Marca») paga por gente que ya busca «lapzo» por su nombre, incluido un cliente actual. Y un tercio de los contactos de Google ya estaba en la base.

**Exclusión de clientes en Google:** no disponible (no se pudo leer si las campañas excluyen la lista de clientes).

---

## 3. Espacio de crecimiento y eficiencia por campaña de Google Ads

| Campaña | Gastado | Contactos en HubSpot | Demostración agendada o más | Etapa SQL | Costo por contacto | Costo por negocio con demostración o más | Monto en negocios avanzados | Presupuesto diario | Uso del presupuesto | Cuota de impresiones en búsqueda | Perdida por presupuesto | Perdida por ranking |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| **A_Marca** | 21,171.94 | 9 | **3 (33 %)** | 3 | **2,352.44** | **7,057.31** | 235,951 | 700 | 121.0 % | 71.2 % | 25.0 % | 3.8 % |
| 02_Aprendizaje_Capacitacion | 60,102.17 | 6 | 2 (33 %) | 1 | 10,017.03 | 30,051.08 | 204,000 | 2,000 | 100.2 % | 32.4 % | 28.1 % | 39.5 % |
| 03_Evaluacion_Desarrollo_Clima | 75,136.37 | 15 (9 de CETIS 33) | 2 (13 %) | 1 | 5,009.09 | 37,568.18 | 190,000 | 2,500 | 100.2 % | 45.3 % | 31.8 % | 22.9 % |
| A_Aprendizaje 2.0 | 36,624.77 | 5 | 1 (20 %) | 0 | 7,324.95 | 36,624.77 | 0 | 1,200 | 122.1 % | 26.1 % | **47.3 %** | 26.7 % |
| AI_Course_Builder_Search_MX | 10,001.61 | 1 | 1 (100 %) | 0 | 10,001.61 | 10,001.61 | 0 | 329 | 101.3 % | 22.2 % | 35.3 % | 42.6 % |
| **Total Google** | **203,036.86** | **36** | **9** | **5** | **5,639.91** | **22,559.65** | **629,951** | 6,729 | | | | |

Para comparar, Meta por campaña (de la auditoría anterior):

| Campaña Meta | Gastado | Contactos | Demostración agendada o más | Costo por contacto | Costo por negocio con demostración o más |
|---|---|---|---|---|---|
| P1 Plataforma | 14,875.78 | 11 | 3 (incluye el cliente ganado) | 1,352.34 | **4,958.59** |
| AI Course Builder | 17,176.16 | 10 | 2 | 1,717.62 | 8,588.08 |
| TaaS | 14,766.87 | 5 | 0 | 2,953.37 | sin negocios avanzados |

**Lectura:**
- **Las 5 campañas de Google están limitadas por presupuesto:** pierden entre el 25 % y el 47 % de las búsquedas por falta de dinero y gastan el 100 % o más de su presupuesto diario.
- **La campaña más eficiente de Google es «A_Marca»:** el costo más bajo por contacto y por negocio avanzado, y la mejor cuota de impresiones (71.2 %). Pero es la que más paga por gente que ya conoce a Lapzo, incluidos clientes.
- **Las dos campañas más caras de Google** («03_Evaluacion…» y «02_Aprendizaje…»: 135,238 MXN, el 67 % del gasto) cuestan 30,000 a 37,500 MXN por negocio avanzado. Eso es 6 a 7 veces más que P1 de Meta.
- **«02_Aprendizaje…» pierde más por ranking (39.5 %) que por presupuesto (28.1 %).** Darle más dinero no resuelve la mitad del problema: primero hay que mejorar la calidad del anuncio y la página.
- **Dónde conviene reasignar** (según estos datos, sin tocar nada):
  - De Meta TaaS (14,766.87 MXN, 0 negocios avanzados) y de Audience Network en Meta (unos 4,000 MXN sin registros) hacia **P1 de Meta**, que Meta también marca como «limitada por presupuesto», y hacia **«A_Marca»** solo si se excluye a los clientes.
  - Pasar dinero de Meta a las campañas genéricas de Google **no** se justifica con estos números: cuestan entre 3.2 y 4.0 veces lo que cuesta, en promedio, un negocio avanzado de Meta en producto.

---

## 4. Velocidad de avance en el embudo

Medido con el historial de etapas de cada negocio en HubSpot (fechas reales de cambio). Incluye solo negocios que llegaron a cada etapa.

| Tramo | Meta: negocios | Meta: días promedio | Meta: mediana | Google: negocios | Google: días promedio | Google: mediana |
|---|---|---|---|---|---|---|
| Nuevo lead → Demostración agendada | 8 | 1.4 | 0.7 | 11 | 1.9 | 0.1 |
| Nuevo lead → Lead calificado | 4 | 4.4 | 4.0 | 6 | 4.9 | 4.1 |
| Nuevo lead → Propuesta enviada | 2 | 4.0 | | 5 | 7.2 | |
| Nuevo lead → Cliente ganado | 1 (Fellows) | 14.9 | | 0 | no disponible | |

**Detalle:**
- **Demostración en el mismo momento:** en 2 negocios de Meta y 4 de Google la demostración quedó agendada en menos de 15 minutos. Esa gente reservó directo en el calendario de la página.
- **De demostración a lead calificado:** Meta 4 de 8 (50 %) y Google 6 de 11 (55 %). El resto no se presentó o se descalificó.

### Qué señal conviene mandar de regreso a cada plataforma

| Señal | Días desde el registro | ¿Cabe en la ventana de atribución? | Volumen al mes (Meta / Google) | Recomendación |
|---|---|---|---|---|
| Registro en la página (lo que hoy optimiza Meta) | 0 | Sí | 49 / 37 | Hoy cuenta también a CETIS 33 y a gente sin perfil. Es la señal más ruidosa. |
| **Demostración agendada** | **0.7 / 0.1 (mediana)** | Sí: la ventana de Meta es de 7 días después del clic; Google ya la importa como «P1 - Meeting Booked» | 8 / 11 | **Mejor señal principal para las dos plataformas:** llega rápido y es buen filtro de calidad. |
| Lead calificado o etapa SQL | 4 a 5 días | Sí, aunque con poco margen dentro de los 7 días de Meta | 4 / 6 | Buena señal secundaria o de valor. Google ya la importa como «HubSpot - SQL». Con 4 al mes, Meta no puede aprender solo con esta. |
| Propuesta enviada / cliente ganado | 4 a 15 días | Ganado no cabe (15 días) | 2 / 5 y 1 / 0 | Solo para medir, no para optimizar. |

**En concreto:**
- **Meta:** mandar «Demostración agendada» desde HubSpot como evento de conversión (por la integración de HubSpot con Meta o la API de conversiones) y optimizar con él en lugar de «Lead» del píxel. Hay que hacerlo en pocas campañas, porque 8 al mes no alcanzan para muchos conjuntos.
- **Google:**
  - Dejar «P1 - Meeting Booked» y «HubSpot - SQL» como conversiones principales.
  - Pasar «HubSpot - Lead» a secundaria. Hoy las tres cuentan para optimizar y por eso Google aprendió de los registros de CETIS 33.
  - Mandar los descalificados de HubSpot como ajuste.

---

## Datos que no se pudieron leer

- **Google Ads:**
  - Si las campañas excluyen la lista de clientes.
  - Qué conversión está marcada como principal o secundaria en la configuración. Se dedujo porque las tres aparecen en la columna «Conversiones».
  - Los términos de búsqueda que trajeron a CETIS 33.
- **Microsoft Ads:** importe gastado (11 contactos en noviembre).
- **Ambas plataformas:** personas que vieron anuncios de las dos sin hacer clic.
- **HubSpot:** recorrido completo de visitas entre la primera y la última fuente de cada contacto.

*Nada se cambió en Google Ads, Meta Ads ni HubSpot: solo se leyó.*
