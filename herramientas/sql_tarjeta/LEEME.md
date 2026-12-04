# Tarjeta «Nueva SQL generada» (Discord · win-sdr)

Acordado el 4 de diciembre de 2026. Cada SQL de **Julio Herrera** se publica en el canal
win-sdr de Discord con una tarjeta (plantilla de Claude Design, `plantilla.html`) y un
mensaje que etiqueta a Julio y al SDE.

## Cuándo es una SQL

Mismo disparador que el workflow de HubSpot «[MKT] Notificaciones de calificación de Demos»:
un negocio del **Field Sales Pipeline** (`113675439`) que entra a **Lead Calificado**
(`202572575`). La fecha de entrada es `hs_v2_date_entered_202572575`.

Es de Julio (`87075175`) si aparece en cualquiera de: «Name Lead Gen» (`name_lead_gen`),
«Nombre del Lead Gen» (`nombre_del_lead_gen`), «Nombre del SDR» (`nombre_del_sdr`) o dueño
(`hubspot_owner_id`). A veces el dueño y «Name Lead Gen» vienen al revés (Centanni, 4 dic 2026:
Vique quedó como Lead Gen y Julio como dueño), por eso no se depende de un solo campo.

## De dónde sale cada dato (HubSpot)

| En la tarjeta | Campo |
|---|---|
| Prospecto y Producto | `dealname`, con `separar_negocio()`; si el nombre no trae producto, `producto_lapzo` («Producto de interés») |
| Logo | `hs_logo_url` de la empresa asociada; si no hay, iniciales |
| NMRR | `nmrr` |
| Generada por | Julio Herrera |
| SDE | la persona que no es Julio entre el dueño (`hubspot_owner_id`) y `name_lead_gen` (nombres en `duenos_hubspot.json`). Si no hay, no se publica y se avisa al teléfono para preguntar quién es |
| Fecha | día en que entró a Lead Calificado (hora de Ciudad de México) |

Las etiquetas de Discord salen de `discord_ids.json`. Si falta alguien, va su nombre sin etiqueta.

## Revisión automática

Tarea programada «SQL de Julio → Discord win-sdr»: dos veces al día, de lunes a viernes,
a la 1:07 pm y a las 5:07 pm (Ciudad de México); decidido el 4 dic 2026 para gastar menos.
Cada revisión publica todas las SQL que entraron a Lead Calificado desde la revisión anterior
(la de 1:07 pm, desde las 5:07 pm del día hábil anterior; la de 5:07 pm, desde la 1:07 pm).

Los mensajes salen como «Lapzo Growth Marketing», con Lapzi de MKT como foto (`avatar.png`,
que Discord toma del repo en `main`). Para probar sin avisar a nadie: `--sin-etiquetas`.

Publicadas a mano: Daonsa Implantes y Centanni (4 dic 2026).
