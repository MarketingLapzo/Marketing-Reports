# Estatus de reuniones en HubSpot («Programada» que no se actualiza)

Acordado el 8 de diciembre de 2026.

## El problema

Read AI cambia la reunión de HubSpot a «Completada» solo si entró a la llamada y la reconoce.
Si no entró (no-show, o no está en el calendario de quien dio la llamada), la reunión se queda
como «Programada» para siempre. Revisión del 1 nov al 6 dic 2026: 15 de 682 reuniones atoradas.

| Caso | Qué pasa | Qué se hace |
|---|---|---|
| Read AI grabó pero creó otra reunión | Registro aparte «read.ai \| …» con la hora un poco distinta (levic, 18 nov: 53 s) | La original pasa a Completada |
| Reunión duplicada | Se agendó dos veces y una sí se dio (CEBSA, 3 dic) | La copia pasa a Cancelada |
| Read AI no entró | No hay grabación | Se toma el resultado de la hoja de Julio; si no está, se pregunta en Discord |
| Registrada a mano | Sin link de Meet | Igual que la anterior |

## La hoja de Julio

«Cómo fue la semana | Demos» (`12_6uDJV_cM2-oiBWFqof-Fho8NLvXDdz5H1wVfi-Xms`), una pestaña por
semana («Dic 7 - Dic 11»). Demos: columna F «Resultado». Discovery: columnas N (empresa) y O
«Status». Completada → Completed, No show / Inasistencia → No show, Reprogramada → Rescheduled,
Cancelada → Canceled. Un día de la semana («Viernes») o «Agendada» no es resultado.

La tarea «Llenar archivo de Demos (HubSpot → Sheets)» (lunes y jueves) también pasa los
resultados de la hoja a HubSpot.

## Revisión automática

Tarea programada «Status de reuniones (HubSpot) — revisión diaria»: lunes a viernes, 6:23 pm
(Ciudad de México). Revisa las reuniones «Programada» de los últimos 30 días que ya pasaron
(más de 2 horas). Las corrige solo con evidencia (Read AI, duplicada u hoja). Si no hay
evidencia, pregunta en Discord (canal win-sdr): las Discovery y las de Julio, a Julio; las
demás, a su dueño. Pregunta solo por las del último día; los lunes, recordatorio de todas las
pendientes. Etiquetas: `herramientas/sql_tarjeta/discord_ids.json`.

## Limpieza del 8 dic 2026

- Completada: levic / Paulina (18 nov), por la grabación de Read AI.
- Cancelada: copia de CEBSA / Misael (3 dic, 15:00).
- No show, según la hoja: Advance Financial y Notaría 2 LD (11 nov), Todo para tu belleza y
  Doorlock / Britany (17 nov), Google / Bryam (24 nov), Pan Makey (25 nov), La Salle Saltillo
  (1 dic) e Induscap (4 dic).
- Preguntadas a Julio en Discord: Universidad Dinamo (6 nov) e In n out (18 nov).
- Pendientes de otros dueños: Lapzo + Facultad Interamericana (25 nov, de Vique) y Mas Recio y
  Biodist (11 nov, creadas a mano por el dueño 82004956, que no está en `duenos_hubspot.json`).
