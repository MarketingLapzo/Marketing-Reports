# Diseño del reporte aprobado el 26 de noviembre de 2026 (lienzo en herramientas/diseno-reporte/).
# generar_rrss.py llama a mensual() y semanal(); los números salen de datos_rrss.py.
import html
import datos_rrss as d

e = html.escape
REDES = ["LinkedIn", "Instagram", "Facebook", "TikTok"]
COL = {"LinkedIn": "#0A66C2", "Instagram": "#E1306C", "Facebook": "#01A86C", "TikTok": "#1D1B2E"}
CORTA = {"LinkedIn": "LinkedIn", "Instagram": "IG", "Facebook": "FB", "TikTok": "TikTok"}
NARANJA = ["#FEF0DE", "#FDE3C4", "#F8A94A", "#D9700A"]
MES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto", "septiembre", "octubre", "noviembre", "diciembre"]

# Textos que escribe el equipo (no salen de los datos). Si falta un mes, el reporte arma uno con los datos.
RESUMEN = {
    "2026-11": dict(
        funciono=["Reels de Instagram: 7.2 % de interacción.", "Carruseles de Instagram: 6.3 %.",
                  "Sin contar Facebook, la interacción subió a 3.9 % (octubre: 3.6 %).",
                  "El webinar (P31) fue la pieza con más interacciones de la última semana."],
        alcance=["Facebook: 69 % de las impresiones del mes, casi todo en reels.",
                 "Pero solo 0.4 de cada 100 vistas terminó en like, comentario o compartido.",
                 "1 comentario en todo el mes."],
        cambiamos=["Pasar a reel los estáticos que dependen del copy.", "Sumar webinars y sesiones en vivo como formato de reconocimiento."],
        lectura="El alcance creció considerablemente por Facebook, mientras que la interacción mejoró en el resto de las redes. Instagram destacó por su nivel de respuesta.",
        lectura_sub="La tasa total baja a 1.5 % porque Facebook sumó muchas vistas con poca reacción; la gente no interactuó menos. Sin Facebook, la tasa sube de 3.6 % a 3.9 %.",
        bloques=[
            ("Lo que funcionó", "Instagram y el webinar", "7.2 %",
             "Tasa de los reels de Instagram (carruseles: 6.3 %). El webinar (P31) fue la pieza con más interacciones de la última semana: 43."),
            ("Lo que debemos vigilar", "Facebook: alcance sin interacción", "69 %",
             "De las impresiones del mes vinieron de Facebook, con solo 0.4 de cada 100 vistas en like, comentario o compartido (1 comentario en el mes)."),
            ("Qué haremos en diciembre", "Más reels y más eventos", "2 acciones",
             "Adaptar a reel los estáticos cuyo mensaje depende del copy y reforzar webinars y sesiones en vivo como formato de reconocimiento."),
        ],
        repetir="Reels de Instagram, carruseles educativos y webinars o sesiones en vivo.",
        ajustar="Estáticos que dependen del copy: pasarlos a reel. Los que comunican desde la imagen se quedan.",
        probar="En reels de Facebook, cerrar con una pregunta de una palabra para convertir vistas en comentarios.",
    ),
}
# Frase de qué pasó con cada pieza en el reporte semanal: {(inicio de semana, tema): texto}.
NOTA_PIEZA = {
    ("2026-11-16", "N11"): "TikTok trajo 33 de sus 36 interacciones. El mismo reel en Instagram y Facebook casi no movió.",
    ("2026-11-16", "N14"): "En Instagram, 6 de sus 10 interacciones fueron compartidos: la plantilla se comparte. Solo llevaba 2 días al corte.",
    ("2026-11-16", "N12"): "LinkedIn le dio el alcance; Instagram, la mejor tasa con muy pocas impresiones.",
    ("2026-11-16", "N13"): "El mejor de la semana en LinkedIn por tasa (4.8 %), con 1 compartido.",
    ("2026-11-23", "N21"): "La pieza de la semana: 968 impresiones y 43 interacciones. LinkedIn le dio 747 impresiones, 9 compartidos y el único comentario; en Instagram, 12 likes y 7.6 %.",
    ("2026-11-23", "N15"): "Instagram dio la reacción (9 likes, 7.2 %) y Facebook el alcance (225 vistas) con 1 like. En TikTok, 165 vistas y 4 likes.",
    ("2026-11-23", "N20"): "Mismo patrón que P18: Instagram reacciona (5 likes, 7.0 %), Facebook da el alcance (228) casi sin interacción. TikTok se quedó en 103 vistas.",
    ("2026-11-23", "N16"): "LinkedIn le dio el alcance (183 impresiones, 2.2 %); en Instagram, poco alcance pero 8.8 %. Carrusel educativo que en LinkedIn no despegó.",
    ("2026-11-23", "N17"): "159 impresiones y 5 reacciones en LinkedIn (3.1 %), sin comentarios ni compartidos.",
    ("2026-11-23", "N18"): "Pieza BOFU que también salió como post en LinkedIn: 161 impresiones y 7 reacciones (4.3 %).",
    ("2026-11-23", "N19"): "Buena tasa en las tres redes (4.3 %), pero muy poco alcance: 115 impresiones en total. Pide comentar DEMO y no tuvo comentarios.",
    ("2026-11-23", "N13"): "Ya había salido en LinkedIn el 20 nov; esta semana se sumaron Instagram y Facebook con 61 impresiones entre las dos (Instagram 6.5 %, Facebook 0).",
    ("2026-11-23", "N14"): "Su LinkedIn (27 nov) fue el reel con mejor tasa de la semana: 5.8 %, con 1 comentario y 1 compartido en 138 impresiones.",
    ("2026-11-23", "N22"): "Salió el sábado 28 en Instagram y Facebook: en Instagram, 9.1 % (3 likes en 33); en Facebook, 1 compartido. Su LinkedIn sale el 30.",
}

def n(v): return v or 0
def inter(p): return n(p["likes"]) + n(p["com"]) + n(p["sh"])
def suma(ps): return sum(n(p["imp"]) for p in ps), sum(inter(p) for p in ps)
def tasa(ps):
    i, t = suma(ps); return 100 * t / i if i else None
def fi(v): return f"{v:,.0f}"
def fp(v): return "—" if v is None else f"{v:.1f}\u00a0%"
def fecha(s): return f"{int(s[8:])} {MES[int(s[5:7]) - 1][:3]}"
def sin_hist(ps): return [p for p in ps if p["formato"] != "Historia" and not p["tema"].startswith("HIST")]

DIAS = ["lun", "mar", "mié", "jue", "vie", "sáb", "dom"]
DIAS_L = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
_hr = lambda n, h: f'{n}<br><span style="font-size:11px;color:#8A86A0;white-space:nowrap">{h}</span>'
FRANJAS = [(_hr("Mañana", "antes de las 12 h"), 0, 12), (_hr("Mediodía", "12 a 15 h"), 12, 15), (_hr("Tarde", "15 a 19 h"), 15, 19), (_hr("Noche", "19 h o más"), 19, 24)]
def cuando(p):
    h = p.get("hora")
    return f"{DIAS[h.weekday()]} {h.hour}:{h.minute:02d}" if h else ""

def dia_hora(ps, titulo):
    """Tablas por red: día de la semana y franja horaria (hora de CDMX), con impresiones promedio y tasa."""
    ps = [p for p in sin_hist(ps) if p.get("hora") and p["url"] not in d.BORRADAS]
    if not ps: return ""
    th = '<th style="padding:5px 4px;text-align:right;white-space:nowrap">'
    def tabla(grupos):
        filas = ""
        for nom, q in grupos:
            if not q: continue
            i, t = suma(q)
            filas += (f'<tr style="border-top:1px solid #E6E3F0"><td style="padding:5px 4px 5px 0">{nom}</td><td style="padding:5px 4px;text-align:right">{len(q)}</td>'
                      f'<td style="padding:5px 4px;text-align:right;white-space:nowrap">{fi(i / len(q))}</td><td style="padding:5px 0 5px 4px;text-align:right">{chip_tasa(tasa(q))}</td></tr>')
        return (f'<table style="width:100%;border-collapse:collapse;font-size:13px;table-layout:auto"><thead><tr style="color:#5A5770;text-align:left"><th style="padding:5px 4px 5px 0"></th>{th}Publ.</th>{th}Imp.</th>{th}Tasa</th></tr></thead><tbody>{filas}</tbody></table>')
    bloques = ""
    for r in REDES:
        q = [p for p in ps if p["red"] == r]
        if not q: continue
        por_dia = [(DIAS_L[k], [p for p in q if p["hora"].weekday() == k]) for k in range(7)]
        por_fr = [(nom, [p for p in q if a <= p["hora"].hour < b]) for nom, a, b in FRANJAS]
        bloques += (f'<div style="border:1px solid #E6E3F0;border-radius:14px;padding:14px 12px;border-top:5px solid {COL[r]};display:flex;flex-direction:column;gap:10px;min-width:0">'
                    f'<p style="margin:0;font-size:15px;font-weight:700">{r} <span style="font-weight:400;color:#5A5770;font-size:13px">· {len(q)} publicaciones</span></p>'
                    f'<div style="overflow-x:auto">{tabla(por_dia)}</div><div style="overflow-x:auto">{tabla(por_fr)}</div></div>')
    return tarjeta(h2("Por día y hora de publicación", titulo)
        + f'<div class="dh-grid" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px">{bloques}</div>'
        + '<p style="margin:0;font-size:13px;color:#5A5770">Hora de Ciudad de México, tomada de HubSpot (hora real de publicación). Imp. = impresiones promedio por publicación. Con pocas publicaciones por fila, una sola pieza mueve mucho el promedio: es para ver tendencias semana a semana, no reglas.'
        + (' En Facebook, dos reels virales del 7 y 10 nov suben mucho su promedio.' if any(p["red"] == "Facebook" and n(p["imp"]) > 3000 for p in ps) else "") + '</p>')

def kr6_valor(clave, a, b):
    """Valor de una métrica del KR6 con lo publicado entre a y b (fechas ISO, incluidas). None = sin publicaciones."""
    q = [p for p in sin_hist(d.P) if a <= p["fecha"] <= b and p["url"] not in d.BORRADAS]
    red = {"li": "LinkedIn", "ig": "Instagram", "fb": "Facebook", "tk": "TikTok"}[clave[:2]]
    q = [p for p in q if p["red"] == red]
    if clave == "fb_seg":
        fb, _ = seg_neto(a, b); return fb
    if clave == "fb_reel":
        q = sorted(n(p["imp"]) for p in q if p["formato"] == "Reel")
        return q[len(q) // 2] if q else None
    if not q: return None
    if clave in ("li_imp", "ig_imp", "tk_vis"): return suma(q)[0] / len(q)
    if clave == "li_sh": return sum(n(p["sh"]) for p in q)
    if clave == "li_com": return sum(n(p["com"]) for p in q)
    if clave == "ig_tasa": return tasa(q)

def seg_neto(a, b):
    ks = sorted(k for k in d.FB_TOTAL)
    dentro = [k for k in ks if a <= k <= b]
    if not dentro: return None, None
    antes = [k for k in ks if k < a]
    fb = d.FB_TOTAL[dentro[-1]] - d.FB_TOTAL[antes[-1]] if antes else None
    ig = sum(x[0] - x[1] for k, x in d.IG_DIA.items() if a <= k <= b)
    return fb, ig

KR6_DEF = {
    "li_imp": "Impresiones de todos los posts de LinkedIn publicados en el periodo ÷ número de posts (HubSpot).",
    "li_sh": "Veces que se compartieron los posts de LinkedIn publicados en el periodo (HubSpot).",
    "li_com": "Comentarios en los posts de LinkedIn publicados en el periodo (HubSpot).",
    "ig_tasa": "(Likes + comentarios + compartidos) ÷ impresiones, de las publicaciones del feed y reels de Instagram del periodo; sin historias (Metricool).",
    "ig_imp": "Impresiones (vistas) de las publicaciones del feed y reels de Instagram del periodo ÷ número de publicaciones; sin historias (Metricool).",
    "fb_reel": "Vistas del reel de en medio al ordenar de menor a mayor los reels de Facebook del periodo (mediana), para que un viral no engañe (Metricool).",
    "fb_seg": "Seguidores de la página de Facebook al final del periodo menos los del día anterior al inicio (Metricool).",
    "tk_vis": "Vistas de los videos de TikTok publicados en el periodo ÷ número de videos (Metricool).",
}
def kr6_n(clave, a, b):
    if clave == "fb_seg": return ""
    red = {"li": "LinkedIn", "ig": "Instagram", "fb": "Facebook", "tk": "TikTok"}[clave[:2]]
    q = [p for p in sin_hist(d.P) if a <= p["fecha"] <= b and p["url"] not in d.BORRADAS and p["red"] == red and (clave != "fb_reel" or p["formato"] == "Reel")]
    k = len(q); pal = "reel" if clave == "fb_reel" else "video" if red == "TikTok" else "post" if red == "LinkedIn" else "publ."
    return f'{k} {pal}{"s" if k != 1 and pal != "publ." else ""}'

# Lo que más llama la atención en «Por plataforma, según su papel»: hipótesis por mes (texto del equipo, con datos).
HL = lambda t: f'<mark style="background:#FFF1B8;color:#1D1B2E;padding:0 3px;border-radius:4px">{t}</mark>'
PAPEL_NOTA = {
    "2026-11": [
        ("LinkedIn · cada post llega a menos gente (454 → 276 impresiones promedio).",
         "Hipótesis 1, más posts para la misma audiencia: pasaron de 12 a 15 posts, pero las impresiones totales también bajaron (5,449 → 4,140), así que no es solo que se repartan. "
         f"Hipótesis 2, {HL('el formato: en octubre 7 de 12 posts fueron carruseles (PDF) con 545 impresiones promedio')}; en noviembre, 5 carruseles con 293 y 6 «estático + copy» con 209. "
         f"Hipótesis 3, días sumando: los posts del 23 al 30 nov promedian 239 y los del 1 al 22, 300; aun así 300 queda abajo de octubre, así que {HL('la baja es real')}."),
        ("Instagram · la tasa sube (6.5 % → 6.9 %) mientras el alcance por publicación baja (157 → 82).",
         "Bajó en todos los formatos (carruseles 155 → 63, reels 176 → 99), así que no es el formato. "
         f"Hipótesis: {HL('los compartidos son los que llevan el contenido a gente que no sigue a Lapzo, y pasaron de 27 en octubre a 7 en noviembre')}. "
         f"Con menos compartidos, lo ve sobre todo quien ya sigue a la cuenta: {HL('menos gente, pero más fiel, y por eso la tasa sube')}. Por comprobar: si una semana con más compartidos trae más impresiones por publicación."),
        ("Facebook · el reel típico se mantiene (295 → 303 vistas) y los seguidores suben (10 → 50).",
         f"{HL('Los 50 seguidores vinieron sobre todo de los dos reels virales')} del 7 y 10 nov (5,758 y 10,393 vistas); sin ellos, el ritmo normal es de 10 a 15 al mes. "
         f"Hipótesis: {HL('Facebook premia de vez en cuando un reel, pero el reel típico no cambia')}."),
        ("TikTok · las vistas por video suben poco a poco (292 → 313 → 337).",
         f"Los 6 videos del 1 al 22 nov promedian 404 vistas; los 2 del 23 al 30, 134. Hipótesis: {HL('el día: los 3 videos de más de 500 vistas salieron a finales de semana (jueves) o en fin de semana (domingo)')}, con 515 y 506 vistas promedio; los de lunes a miércoles se quedaron entre 103 y 191. "
         "La hora pesa menos: dos salieron cerca de las 10 am y uno a las 3:31 pm. También influyen los días que llevan sumando. Se mide con «Por día y hora»."),
    ],
}

def hipotesis_html(clave):
    if clave not in PAPEL_NOTA: return ""
    return ('<div style="background:#FFFFFF;border:1px solid #E6E3F0;border-radius:16px;padding:20px 24px;display:flex;flex-direction:column;gap:10px">'
            '<p style="margin:0;font-size:18px;font-weight:700">Lo que más llama la atención · hipótesis por comprobar</p>' + vinetas(PAPEL_NOTA[clave]) + '</div>')

def por_papel(previos, hasta, nomp, con_hipotesis=True):
    """Cada red con la métrica que le toca según su papel (las del KR6), mes contra mes, mismos días."""
    rango = lambda m: (m["clave"] + "-01", f'{m["clave"]}-{min(hasta, 31):02d}')
    th = '<th style="padding:8px;text-align:right;white-space:nowrap">'
    cab = "".join(f'{th}{e(m["titulo"][:3])}</th>' for m in previos)
    filas, vin = "", []
    for red, clave, nom, papel, base, mm, ms, tipo in d.OKR["kr6"]:
        vs = [kr6_valor(clave, *rango(m)) for m in previos]
        ult, ant = vs[-1], (vs[-2] if len(vs) > 1 else None)
        ns = [kr6_n(clave, *rango(m)) for m in previos]
        sub = lambda k: f'<br><span style="font-size:12px;color:#5A5770">{ns[k]}</span>' if ns[k] else ""
        celdas = "".join(f'<td style="padding:8px;text-align:right;white-space:nowrap">{kr6_fmt(clave, x)}{sub(k)}</td>' for k, x in enumerate(vs[:-1]))
        ch = cambio(ult, ant, clave == "ig_tasa") if ult is not None and ant is not None else ""
        celdas += f'<td style="padding:8px;text-align:right;white-space:nowrap"><b>{kr6_fmt(clave, ult)}</b>{sub(len(vs) - 1)}<br>{ch}</td>'
        filas += (f'<tr style="border-top:1px solid #E6E3F0"><td style="padding:8px 8px 8px 0"><b style="color:{COL[red]}">{red}</b> <span style="font-size:12px;color:#5A5770">· {papel}</span><br><span style="font-size:13px">{e(nom)}</span><br><span style="font-size:12px;color:#5A5770;white-space:normal">{e(KR6_DEF[clave])}</span></td>'
                  f'{celdas}<td style="padding:8px;text-align:right;white-space:nowrap">{kr6_fmt(clave, mm)}</td></tr>')
    PAPEL = [("LinkedIn · conversación:", "se mide por cuánta gente lo ve por post y cuántos lo comparten o comentan."),
             ("Instagram · comunidad:", "la ve sobre todo quien ya sigue a Lapzo; se mide por la tasa de interacción y el alcance por publicación."),
             ("Facebook · alcance:", "llega a gente que no sigue a Lapzo; se mide por vistas de un reel típico (la mediana, para que un viral no engañe) y seguidores nuevos, no por la tasa."),
             ("TikTok · descubrimiento:", "se mide por las vistas de cada video.")]
    return tarjeta(h2("Por plataforma, según su papel", ("Cada red con la métrica que le toca, no todas con la misma tasa." + (f" Del 1 al {hasta} de cada mes." if hasta < 31 else "")))
        + f'<div style="overflow-x:auto"><table style="width:100%;min-width:600px;border-collapse:collapse;font-size:14px"><thead><tr style="color:#5A5770;text-align:left;font-size:12px"><th style="padding:8px 8px 8px 0">Red · métrica</th>{cab}{th}Meta mensual (KR6)</th></tr></thead><tbody>{filas}</tbody></table></div>'
        + vinetas(PAPEL)
        + (hipotesis_html(previos[-1]["clave"]) if con_hipotesis else "")
        + '<p style="margin:0;font-size:13px;color:#5A5770">Todas las cifras son del 1 al ' + str(hasta) + ' de cada mes, acumuladas al día de extracción; septiembre tiene pocas publicaciones (la primera es del 19), así que no sirve para comparar. Los seguidores de Facebook se cuentan por día del mes, con el corte de seguidores más reciente. Las metas del KR6 cuentan desde diciembre de 2026.</p>')

def kr6_fmt(clave, x):
    if x is None: return "—"
    return f"{x:.1f} %" if clave == "ig_tasa" else fi(x)

def kr6_chip(x, meta):
    if x is None: return '<span style="color:#5A5770;font-size:13px">sin datos</span>'
    ok = x >= meta
    bg, fg = ("#E3F6EE", "#0B5E41") if ok else ("#FDE8E6", "#9B1C14")
    return f'<span style="background:{bg};color:{fg};border-radius:6px;padding:2px 8px;font-weight:700;font-size:13px;white-space:nowrap">{"✓ cumple" if ok else "✗ abajo"}</span>'

def kr6_tabla(cols):
    """cols: lista de (título, a, b, semanal[, referencia]). Referencia = antes de que arranque el KR6: gris claro, sin cumple/abajo."""
    th = '<th style="padding:8px;text-align:right;white-space:nowrap">'
    cab = (f'<tr style="color:#5A5770;text-align:left;font-size:12px"><th style="padding:8px 8px 8px 0">Red · métrica</th>{th}Base nov</th>{th}Meta mes</th>{th}Meta semana</th>'
           + "".join((f'<th style="padding:8px;text-align:right;white-space:nowrap;opacity:.55">{e(c[0])}</th>' if len(c) > 4 and c[4] else f'{th}{e(c[0])}</th>') for c in cols) + '</tr>')
    filas = ""
    for red, clave, nom, papel, base, mm, ms, tipo in d.OKR["kr6"]:
        celdas = ""
        for c in cols:
            t, a, b, sem = c[:4]; ref = len(c) > 4 and c[4]
            x = kr6_valor(clave, a, b); meta = ms if sem else mm
            if ref:
                celdas += f'<td style="padding:8px;text-align:right;white-space:nowrap;color:#8A86A0;opacity:.75">{kr6_fmt(clave, x)}</td>'
            else:
                celdas += f'<td style="padding:8px;text-align:right;white-space:nowrap"><b>{kr6_fmt(clave, x)}</b><br>{kr6_chip(x, meta)}</td>'
        filas += (f'<tr style="border-top:1px solid #E6E3F0"><td style="padding:8px 8px 8px 0"><b style="color:{COL[red]}">{red}</b> <span style="font-size:12px;color:#5A5770">· {papel}</span><br><span style="font-size:13px">{e(nom)}</span></td>'
                  f'<td style="padding:8px;text-align:right">{kr6_fmt(clave, base)}</td><td style="padding:8px;text-align:right"><b>{kr6_fmt(clave, mm)}</b></td><td style="padding:8px;text-align:right">{kr6_fmt(clave, ms)}</td>{celdas}</tr>')
    return f'<div style="overflow-x:auto"><table style="width:100%;border-collapse:collapse;font-size:14px;min-width:560px"><thead>{cab}</thead><tbody>{filas}</tbody></table></div>'

def formato(p):
    if p.get("formato_real"): return p["formato_real"]
    f = p["formato"]
    if f in ("Reel", "Video"): return "Reel"
    if f in ("Carrusel", "Álbum", "Documento"): return "Carrusel"
    if f == "Historia": return None
    return "Estático"

def pieza(t):
    if t in d.PIEZA: return d.PIEZA[t]
    return (None, d.TEMAS.get(t, (t,))[0])
def nombre_pieza(t):
    num, nom = pieza(t); return f"{num} · {nom}" if num else nom

# ---------------------------------------------------------------- piezas visuales
def chip_tasa(v, grande=False):
    if v is None: return '<span style="color:#5A5770">—</span>'
    bg, fg = ("#E3F6EE", "#0B5E41") if v >= 3.5 else (("#FDE8E6", "#9B1C14") if v < 1.5 else ("#ECEAF2", "#4A4760"))
    pad = "6px 10px;font-size:18px" if grande else "2px 8px"
    return f'<span style="background:{bg};color:{fg};border-radius:6px;padding:{pad};font-weight:700;white-space:nowrap">{v:.1f} %</span>'

def cambio(a, b, pct=False, sufijo=""):
    """▲/▼/= con cuánto cambió. pct=True compara puntos de porcentaje."""
    if a is None or b is None: return ""
    dv = a - b
    if pct:
        dv = round(a, 1) - round(b, 1)
        r = dv; umbral = 0.05 * b if b else 0.05
        sube, baja = dv > umbral, dv < -umbral
        txt = f'{"subió" if dv > 0 else "bajó"} {abs(dv):.1f}'
    else:
        r = 100 * dv / b if b else (100 if dv else 0)
        sube, baja = r > 5, r < -5
        txt = f'{"subió" if dv > 0 else "bajó"} {fi(abs(dv))}' + (f" ({r:+.0f} %)" if b else "")
    if dv == 0: txt = "igual"
    col = "#0B5E41" if sube else ("#9B1C14" if baja else "#4A4760")
    fl = "▲" if sube else ("▼" if baja else "=")
    return f'<span style="color:{col};font-size:13px;white-space:nowrap">{fl} {txt}{sufijo}</span>'

def nota(titulo, texto):
    return (f'<details style="font-size:13px;color:#5A5770"><summary style="cursor:pointer;font-weight:600;color:#6E3FD8">? {e(titulo)}</summary>'
            f'<p style="margin:6px 0 0;line-height:1.5">{texto}</p></details>')

def tarjeta(contenido, extra=""):
    return f'<div style="background:#FFFFFF;border:1px solid #E6E3F0;border-radius:20px;padding:26px 30px;display:flex;flex-direction:column;gap:14px;{extra}">{contenido}</div>'

def h2(t, sub=""):
    return (f'<div style="display:flex;flex-direction:column;gap:4px"><h2 style="margin:0;font-size:22px;font-weight:700">{t}</h2>'
            + (f'<p style="margin:0;font-size:14px;color:#5A5770">{sub}</p>' if sub else "") + '</div>')

def kpi(valor, etiqueta, sub="", cambio_html="", nota_html=""):
    return (f'<div style="background:#FFFFFF;border:1px solid #E6E3F0;border-radius:16px;padding:18px 20px;display:flex;flex-direction:column;gap:6px">'
            f'<p style="margin:0;font-size:32px;font-weight:700;letter-spacing:-0.02em">{valor}</p>'
            f'<p style="margin:0;font-size:14px;color:#5A5770">{etiqueta}</p>'
            + (f'<p style="margin:0;font-size:13px;color:#5A5770">{sub}</p>' if sub else "") + cambio_html + nota_html + '</div>')

def vinetas(items):
    return ('<ul style="margin:0;padding-left:18px;display:flex;flex-direction:column;gap:6px;font-size:14px;color:#5A5770;line-height:1.5">'
            + "".join(f'<li><b style="color:#1D1B2E">{t}</b> {x}</li>' for t, x in items) + '</ul>')

CSS_NUEVO = (
    # Letra secundaria un punto más grande y más aire
    '.vn [style*="font-size:12px"]{font-size:13px!important}.vn [style*="font-size:13px"]{font-size:14px!important}'
    '.vn .sec{display:flex;flex-direction:column;gap:18px}.vn .sec-h{display:flex;flex-direction:column;gap:4px;padding-top:8px;border-top:2px solid #1D1B2E}'
    '.vn .sec-n{font-size:14px;font-weight:700;color:#6E3FD8;letter-spacing:.06em}.vn .sec-h h2{margin:0;font-size:clamp(24px,3vw,30px);font-weight:800;letter-spacing:-.01em}.vn .sec-h p{margin:0;font-size:15px;color:#5A5770}'
    # KPIs grandes
    '.vn .kpi-row{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:16px}@media(max-width:600px){.vn .kpi-row{grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}.vn .kpi-g{padding:16px 14px}.vn .kpi-n{font-size:30px!important}.vn .ico{width:34px;height:34px}.vn .kpi-g details{display:none}}'
    '.vn .kpi-g{background:#FFFFFF;border:1px solid #E6E3F0;border-radius:18px;padding:24px 24px 20px;display:flex;flex-direction:column;gap:6px;min-width:0}'
    '.vn .kpi-n{margin:0;font-size:clamp(40px,4.4vw,54px);font-weight:800;letter-spacing:-.03em;line-height:1}.vn .kpi-l{margin:4px 0 0;font-size:16px;font-weight:700}'
    '.vn .kpi-s{margin:0;font-size:14px;color:#5A5770;line-height:1.45}.vn .pill-ok{white-space:nowrap;margin:2px 0 0;align-self:flex-start;background:#E3F6EE;color:#0B5E41;font-weight:700;font-size:14px;border-radius:999px;padding:4px 12px}'
    # Lectura del mes
    '.vn .lectura{background:#F5F1FF;border-left:6px solid #6E3FD8;border-radius:16px;padding:20px 24px;display:flex;flex-direction:column;gap:6px}'
    '.vn .lect-t{margin:0;font-size:14px;font-weight:700;color:#6E3FD8;letter-spacing:.04em;text-transform:uppercase}.vn .lect-x{margin:0;font-size:clamp(18px,2vw,21px);font-weight:600;line-height:1.4}.vn .lect-s{margin:0;font-size:15px;color:#4A4760}'
    # Bloques editoriales
    '.vn .ed-row{display:grid;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));gap:16px}'
    '.vn .ed{background:#FFFFFF;border:1px solid #E6E3F0;border-top:5px solid #6E3FD8;border-radius:16px;padding:20px 22px;display:flex;flex-direction:column;gap:6px}'
    '.vn .ed-k{margin:0;font-size:13px;font-weight:700;color:#6E3FD8;text-transform:uppercase;letter-spacing:.05em}.vn .ed-t{margin:0;font-size:20px;font-weight:700;line-height:1.25}'
    '.vn .ed-d{margin:6px 0 0;font-size:34px;font-weight:800;letter-spacing:-.02em;line-height:1}.vn .ed-c{margin:0;font-size:15px;line-height:1.5;color:#4A4760}'
    # Embudo
    '.vn .fun-row{display:flex}.vn .fun-bar{border-radius:12px;padding:12px 18px;display:flex;align-items:baseline;gap:12px;flex-wrap:wrap;color:#FFFFFF;min-width:220px}'
    '.vn .fun-n{font-size:26px;font-weight:800}.vn .fun-l{font-size:15px;font-weight:600}.vn .fun-c{margin:2px 0 2px 18px;font-size:14px;color:#5A5770}'
    # Tablas limpias, último mes destacado
    '.vn .tb td,.vn .tb th{text-align:left;white-space:normal}.vn .tb td:first-child{white-space:nowrap}.vn .tb{width:100%;min-width:640px;border-collapse:collapse;font-size:15px}.vn .tb th{font-size:13px;color:#5A5770;font-weight:600;text-align:left;padding:8px 10px}'
    '.vn .tb td{padding:12px 10px;border-top:1px solid #F0EEF6;vertical-align:top}.vn .tb .num{text-align:right;white-space:nowrap}.vn .tb .hl-mes{background:#F5F1FF}'
    '.vn .indice{display:flex;flex-wrap:wrap;gap:8px;margin-top:-30px}.vn .indice a{background:#FFFFFF;border:1px solid #E6E3F0;border-radius:999px;padding:7px 14px;font-size:14px;color:#1D1B2E!important;text-decoration:none;font-weight:500}.vn .indice a:hover{border-color:#6E3FD8;background:#F5F1FF}.vn .indice b{color:#6E3FD8}.vn .sec{scroll-margin-top:190px}'
    '.vn .hero{position:relative;overflow:hidden;background:#FFFFFF;border:1px solid #E6E3F0;border-radius:24px;padding:28px clamp(18px,3vw,36px);box-shadow:0 10px 30px rgba(110,63,216,.08);display:flex;flex-direction:column;gap:22px}'
    '.vn .hero::before{content:"";position:absolute;right:-70px;top:-70px;width:220px;height:220px;border-radius:50%;background:#EFE8FF}'
    '.vn .hero>*{position:relative}.vn .hero-top{display:flex;justify-content:space-between;gap:12px;flex-wrap:wrap;align-items:center}'
    '.vn .hero-eb{margin:0;font-size:14px;font-weight:700;letter-spacing:.08em}.vn .hero-pill{background:#6E3FD8;color:#FFFFFF;border-radius:999px;padding:6px 14px;font-size:14px;font-weight:700;letter-spacing:.06em}'
    '.vn .hero h1{margin:0;font-size:clamp(30px,4vw,44px);letter-spacing:-.02em;line-height:1.05}.vn .hero-sub{margin:6px 0 0;font-size:16px;color:#5A5770}.vn .hero-n{margin:4px 0 0;font-size:14px;color:#8A86A0}'
    '.vn .hero .kpi-g{box-shadow:0 4px 14px rgba(29,27,46,.05)}.vn .hero .lectura{background:transparent;border:0;border-top:1px solid #E6E3F0;border-radius:0;padding:18px 0 0}'
    '.vn .ico{display:inline-flex;width:44px;height:44px;border-radius:50%;background:#F1EBFF;align-items:center;justify-content:center;margin-bottom:6px}'
    '.vn .dash{display:grid;grid-template-columns:minmax(0,1.45fr) minmax(0,1fr);gap:16px}@media(max-width:860px){.vn .dash{grid-template-columns:minmax(0,1fr)}}'
    '.vn .panel{background:#FFFFFF;border:1px solid #E6E3F0;border-radius:18px;padding:20px 22px;box-shadow:0 4px 14px rgba(29,27,46,.04);display:flex;flex-direction:column;gap:12px;min-width:0}'
    '.vn .panel-h{display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap;align-items:center}.vn .panel-t{margin:0;font-size:17px;font-weight:700}'
    '.vn .leg{margin:0;font-size:13px;color:#5A5770;display:flex;gap:6px;align-items:center;flex-wrap:wrap}.vn .leg span{display:inline-block;width:12px;height:12px;border-radius:50%;margin-left:6px}'
    '.vn .dona{display:flex;gap:18px;align-items:center;flex-wrap:wrap;justify-content:center}.vn .dona>svg{flex:0 0 auto}.vn .dona-l{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:10px;flex:1 1 160px;min-width:0;font-size:15px}'
    '.vn .dona-l li{display:grid;grid-template-columns:14px minmax(0,1fr) auto;gap:10px;align-items:center}.vn .dona-l b{text-align:right;font-size:17px}.vn .dn{display:flex;flex-direction:column;line-height:1.25}.vn .dona-l em{font-style:normal;color:#8A86A0;font-size:13px}' '.vn .lin-wrap{overflow-x:auto}@media(max-width:600px){.vn .lin{min-width:540px}}.vn .pt{cursor:pointer}.vn .pt:hover .pl{opacity:.5}.vn .pt:hover .pc{r:6;fill:#6E3FD8}.vn .pt:hover .pc2{r:5}'
    '.vn .dot{width:12px;height:12px;border-radius:50%;display:inline-block}'
    '.vn .tc{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr) 36px;gap:12px;align-items:center;font-size:15px}.vn .tc-n{overflow:hidden;text-overflow:ellipsis;white-space:nowrap}'
    '.vn .tc-b{height:12px;background:#F1EBFF;border-radius:6px;overflow:hidden}.vn .tc-b i{display:block;height:100%;background:#6E3FD8;border-radius:6px}.vn .tc-v{font-weight:700;text-align:right}'
)

# ---------------------------------------------------------------- piezas de dashboard (íconos y gráficas)
ICONO = {
    "piezas": '<path d="M12 3 3 7.5 12 12l9-4.5z"/><path d="m3 12 9 4.5 9-4.5"/><path d="m3 16.5 9 4.5 9-4.5"/>',
    "imp": '<path d="M2 12s3.6-7 10-7 10 7 10 7-3.6 7-10 7S2 12 2 12z"/><circle cx="12" cy="12" r="3"/>',
    "int": '<path d="M20.8 5.6a5 5 0 0 0-7.1 0L12 7.3l-1.7-1.7a5 5 0 0 0-7.1 7.1L12 21.5l8.8-8.8a5 5 0 0 0 0-7.1z"/>',
    "tasa": '<path d="M19 5 5 19"/><circle cx="6.5" cy="6.5" r="2.5"/><circle cx="17.5" cy="17.5" r="2.5"/>',
}
def icono(k):
    return (f'<span class="ico"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="#6E3FD8" stroke-width="2" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICONO[k]}</svg></span>')

def linea_semanal(hasta):
    """Interacciones por semana (lunes a domingo), con y sin Facebook. SVG con viewBox: escala con el ancho."""
    import datetime as _dt
    fin = _dt.date.fromisoformat(hasta); ini = _dt.date(2026, 9, 28)
    sem = []
    a = ini
    while a + _dt.timedelta(6) <= fin:
        b = a + _dt.timedelta(6)
        q = [p for p in sin_hist(d.P) if a.isoformat() <= p["fecha"] <= b.isoformat() and p["url"] not in d.BORRADAS]
        sem.append((a, suma(q)[1], suma([p for p in q if p["red"] != "Facebook"])[1]))
        a += _dt.timedelta(7)
    if len(sem) < 2: return ""
    W, H, ml, mr, mt, mb = 640, 250, 36, 8, 22, 34
    mx = max(x for _, x, _ in sem); top = (int(mx / 25) + 1) * 25
    paso = 25 if top <= 150 else 50
    Y = lambda v_: mt + (H - mt - mb) * (1 - v_ / top)
    n_ = len(sem); gw = (W - ml - mr) / n_; bw = min(22, gw * 0.34)
    grid = "".join(f'<line x1="{ml}" x2="{W - mr}" y1="{Y(g):.1f}" y2="{Y(g):.1f}" stroke="#EEEAF6"/><text x="{ml - 8}" y="{Y(g) + 4:.1f}" text-anchor="end" font-size="11" fill="#8A86A0">{g}</text>'
                   for g in range(0, top + 1, paso))
    def _tip(t):
        b_ = t[0] + _dt.timedelta(6)
        return e(f"Semana del {t[0].day} {MES[t[0].month - 1][:3]} al {b_.day} {MES[b_.month - 1][:3]}\nTodas las redes: {t[1]} interacciones\nSin Facebook: {t[2]}")
    barras = ""
    for k, t in enumerate(sem):
        cx = ml + gw * k + gw / 2
        x1, x2 = cx - bw - 2, cx + 2
        barras += (f'<g class="pt" data-tip="{_tip(t)}"><rect x="{ml + gw * k:.1f}" y="{mt}" width="{gw:.1f}" height="{H - mt - mb}" fill="transparent"/>'
                   f'<rect class="bb" x="{x1:.1f}" y="{Y(t[1]):.1f}" width="{bw:.1f}" height="{Y(0) - Y(t[1]):.1f}" rx="4" fill="#6E3FD8"/>'
                   f'<rect x="{x2:.1f}" y="{Y(t[2]):.1f}" width="{bw:.1f}" height="{Y(0) - Y(t[2]):.1f}" rx="4" fill="#C4B5FD"/>'
                   f'<text x="{x1 + bw / 2:.1f}" y="{Y(t[1]) - 5:.1f}" text-anchor="middle" font-size="11" font-weight="700" fill="#1D1B2E">{t[1]}</text>'
                   f'<text x="{cx:.1f}" y="{H - 12}" text-anchor="middle" font-size="11" fill="#8A86A0">{t[0].day} {MES[t[0].month - 1][:3]}</text></g>')
    svg = (f'<div class="lin-wrap"><svg class="lin" viewBox="0 0 {W} {H}" style="width:100%;height:auto;display:block" role="img" aria-label="Interacciones por semana">'
           f'{grid}{barras}</svg></div>')
    return ('<div class="panel"><div class="panel-h"><p class="panel-t">Interacciones por semana</p>'
            '<p class="leg"><span style="background:#6E3FD8"></span>Todas las redes <span style="background:#C4B5FD"></span>Sin Facebook</p></div>'
            + svg + '<p class="kpi-s">Arriba de cada barra, las interacciones de todas las redes; pasa el mouse (o toca) para ver también la cifra sin Facebook. En el teléfono, desliza la gráfica de lado. Semanas de lunes a domingo; las últimas siguen sumando.</p></div>')

def dona_redes(ps):
    """De dónde vinieron las impresiones del mes: anillo por red con su porcentaje."""
    tot = suma(ps)[0]
    if not tot: return ""
    R_, C = 52, 2 * 3.14159265 * 52
    seg, ac, filas = "", 0, ""
    for r in REDES:
        v_ = suma([p for p in ps if p["red"] == r])[0]; f = v_ / tot
        seg += (f'<circle r="{R_}" cx="70" cy="70" fill="none" stroke="{COL[r]}" stroke-width="22" '
                f'stroke-dasharray="{f * C:.2f} {C:.2f}" stroke-dashoffset="{-ac * C:.2f}" transform="rotate(-90 70 70)"/>')
        ac += f
        filas += (f'<li><span class="dot" style="background:{COL[r]}"></span><span class="dn">{r}<em>{fi(v_)} impresiones</em></span><b>{100 * f:.0f} %</b></li>')
    svg = f'<svg viewBox="0 0 140 140" width="132" height="132" role="img" aria-label="Impresiones por red">{seg}<text x="70" y="68" text-anchor="middle" font-size="18" font-weight="800" fill="#1D1B2E">{fi(tot)}</text><text x="70" y="86" text-anchor="middle" font-size="10" fill="#8A86A0">impresiones</text></svg>'
    return ('<div class="panel"><div class="panel-h"><p class="panel-t">De dónde vinieron las impresiones</p></div>'
            f'<div class="dona">{svg}<ul class="dona-l">{filas}</ul></div>'
            '<p class="kpi-s">Facebook se mide por alcance; las demás redes, por la respuesta de su audiencia.</p></div>')

def top_contenidos(ps, n_=5):
    """Las piezas con más interacciones del mes, sumando sus redes (barras horizontales)."""
    pz = {}
    for p in ps: pz.setdefault(p["tema"], []).append(p)
    top = sorted(pz.items(), key=lambda kv: -suma(kv[1])[1])[:n_]
    if not top: return ""
    mx = suma(top[0][1])[1] or 1
    filas = "".join(
        f'<div class="tc"><span class="tc-n">{e(nombre_pieza(t))}</span><span class="tc-b"><i style="width:{max(suma(v_)[1] / mx * 100, 3):.0f}%;opacity:{1 - k * .14:.2f}"></i></span>'
        f'<span class="tc-v">{suma(v_)[1]}</span></div>' for k, (t, v_) in enumerate(top))
    return ('<div class="panel"><div class="panel-h"><p class="panel-t">Top contenidos por interacciones</p></div>' + filas
            + '<p class="kpi-s">Suma de todas las redes donde salió cada pieza. El detalle de cada una está en el anexo.</p></div>')

def seccion(num, titulo, sub, cuerpo):
    if not cuerpo: return ""
    return (f'<section class="sec" id="s{num or "anexo"}"><div class="sec-h">' + (f'<span class="sec-n">{num}</span>' if num else "")
            + f'<h2>{e(titulo)}</h2>' + (f'<p>{e(sub)}</p>' if sub else "") + f'</div>{cuerpo}</section>')

def envolver(cuerpo, gap=24):
    return (f'<div class="vn" style="font-family:inherit;color:#1D1B2E;display:flex;flex-direction:column;gap:{gap}px;margin:8px 0 40px">'
            '<style>' + CSS_NUEVO + '.vn p,.vn li,.vn span,.vn td,.vn summary{text-wrap:pretty}.vn h2,.vn h3{text-wrap:balance}@media(max-width:560px){.vn .fila-cab{display:none!important}.vn .fila-red{grid-template-columns:minmax(0,1fr) auto auto!important;row-gap:8px!important}.vn .fila-red>:nth-child(2){grid-column:1/-1;order:4}}@media(min-width:1100px){.vn .dh-grid{grid-template-columns:repeat(4,minmax(0,1fr))!important}}@media(min-width:1000px){.vn .kpis-ancha{grid-template-columns:1.4fr 1fr 1fr 1.9fr!important}}.vn a{color:#6E3FD8}.vn table td,.vn table th{border:none}</style>' + cuerpo + '</div>')

LEYENDA = ('<div style="display:flex;flex-wrap:wrap;gap:8px;font-size:13px">'
           '<span style="background:#E3F6EE;color:#0B5E41;border-radius:999px;padding:4px 10px;font-weight:600">▲ Mejoró más de 5 %</span>'
           '<span style="background:#FDE8E6;color:#9B1C14;border-radius:999px;padding:4px 10px;font-weight:600">▼ Bajó más de 5 %</span>'
           '<span style="background:#ECEAF2;color:#4A4760;border-radius:999px;padding:4px 10px;font-weight:600">= Se mantuvo</span></div>')

# ---------------------------------------------------------------- reporte mensual
def mensual(M, previos, del_mes, corte):
    """M: mes a reportar; previos: meses para comparar, ya recortados a los mismos días (el último es M)."""
    clave = M["clave"]; mp = previos[-2] if len(previos) > 1 else None
    hasta = int(corte[8:]) if clave == corte[:7] else 31
    ps = sin_hist([p for p in d.P if del_mes(p, previos[-1])])
    pp = sin_hist([p for p in d.P if mp and del_mes(p, mp)])
    I, T = suma(ps); IP, TP = suma(pp); er, erp = tasa(ps), tasa(pp)
    nomp = mp["titulo"].split(" ")[0].lower() if mp else ""
    O = d.OKR
    org = O.get("kr1_org", {}).get(clave, len({p["tema"] for p in ps})); bofu = O.get("bofu", {}).get(clave, 0); tot = org + bofu
    R = RESUMEN.get(clave, {})
    out = []

    fmts = {}
    for p in ps:
        f = formato(p)
        if f: fmts.setdefault((p["red"], f), []).append(p)
    s02, s03, s04, s05, s06, s07, anexo = [], [], [], [], [], [], []
    # 01 · Resumen ejecutivo: los 4 números grandes, la lectura del mes y tres bloques editoriales
    pfb = [p for p in ps if p["red"] != "Facebook"]; ppfb = [p for p in pp if p["red"] != "Facebook"]
    tsf, tsfp = tasa(pfb), tasa(ppfb)
    solo_alcance = bool(mp) and er is not None and erp is not None and er < erp and T >= TP and tsf is not None and tsfp is not None and tsf >= tsfp
    def pct_txt(a_, b_):
        if not b_: return ""
        v = 100 * (a_ - b_) / b_; col = "#0B5E41" if v > 5 else ("#9B1C14" if v < -5 else "#4A4760")
        return f'<span style="color:{col};font-weight:700;white-space:nowrap">{"▲" if v > 5 else ("▼" if v < -5 else "=")} {v:+.0f}\u00a0%</span> vs. {nomp}'
    bt = O.get("bofu_total", {}).get(clave)
    piezas_sub = (f"{org} orgánicas + {bt[0]} BOFU, con {len(bt[1])} compartidas entre ambos" if bt else f"{org} orgánicas + {bofu} BOFU Ads")
    big = lambda v, et, sub, extra="", nt="", ic="": (f'<div class="kpi-g">{icono(ic) if ic else ""}<p class="kpi-n">{v}</p><p class="kpi-l">{et}</p>'
                                               + (f'<p class="kpi-s">{sub}</p>' if sub else "") + extra + nt + '</div>')
    tasa_extra = (f'<p class="pill-ok">Sin Facebook: {fp(tsf)}</p><p class="kpi-s"><span style="color:#0B5E41;font-weight:700">▲ {round(tsf, 1) - round(tsfp, 1):+.1f} pts</span> vs. {fp(tsfp)} en {nomp}</p>' if solo_alcance else
                  (f'<p class="kpi-s">{cambio(er, erp, True)}</p>' if mp else ""))
    nota_tasa = nota("Qué es la tasa y por qué cambió",
        "Interacciones ÷ impresiones: cuántas veces alguien reaccionó por cada 100 visualizaciones."
        + (f"<br><br>Facebook concentró el {100 * suma([p for p in ps if p['red'] == 'Facebook'])[0] / I:.0f} % de las impresiones (vs. {100 * suma([p for p in pp if p['red'] == 'Facebook'])[0] / IP:.0f} % en {nomp}), principalmente en reels con poca interacción, lo que redujo la tasa general."
           f"<br><br>Por eso también comparamos sin Facebook: {fp(tsf)} este mes vs. {fp(tsfp)} en {nomp}. Facebook se evalúa por su aporte de alcance, no por su tasa de interacción." if mp and I and IP else ""))
    kpis = ('<div class="kpi-row">'
            + big(f"{tot}", "Piezas únicas", piezas_sub, f'<p class="kpi-s">{"✅ " if tot >= O["kr1_meta_mes"] else ""}Meta del mes: {O["kr1_meta_mes"]}</p>',
                  ic="piezas", nt=nota("Qué es una pieza única", "Un diseño cuenta como una pieza, aunque se publique en varias redes. Si cambia de formato (ej. carrusel en Instagram y estático en LinkedIn), cuenta como otra. Los anuncios BOFU cuentan como una sola pieza, aunque también se publiquen en orgánico."))
            + big(fi(I), "Impresiones", pct_txt(I, IP) if mp else "", "", ic="imp", nt=nota("Qué son las impresiones", "Las veces que se mostró o reprodujo una publicación, incluso si la misma persona la vio varias veces. En reels de Facebook, cuentan las reproducciones."))
            + big(fi(T), "Interacciones", pct_txt(T, TP) if mp else "", "", ic="int", nt=nota("Qué cuenta como interacción", "Likes + comentarios + compartidos, en las cuatro redes."))
            + big(fp(er), "Tasa de interacción", f"{fp(erp)} en {nomp}" if mp else "", tasa_extra, nt=nota_tasa, ic="tasa")
            + '</div>')
    lectura = R.get("lectura")
    lect_html = (f'<div class="lectura"><p class="lect-t">Lectura del mes</p><p class="lect-x">{lectura}</p>'
                 + (f'<p class="lect-s">{R["lectura_sub"]}</p>' if R.get("lectura_sub") else "") + '</div>') if lectura else ""
    bloques = R.get("bloques")
    if bloques:
        ed = '<div class="ed-row">' + "".join(
            f'<div class="ed"><p class="ed-k">{e(k)}</p><p class="ed-t">{t}</p><p class="ed-d">{dt}</p><p class="ed-c">{c}</p></div>' for k, t, dt, c in bloques) + '</div>'
    else:
        cuerpo = lambda x: ('<ul style="margin:0;padding-left:18px">' + "".join(f"<li>{i}</li>" for i in x) + '</ul>') if isinstance(x, list) else f'<p style="margin:0">{x}</p>'
        ed = '<div class="ed-row">' + "".join(f'<div class="ed"><p class="ed-k">{k}</p>{cuerpo(x)}</div>' for k, x in
              [("Qué funcionó", R.get("funciono", "")), ("Qué dio alcance, pero poca interacción", R.get("alcance", "")), ("Qué cambiamos", R.get("cambiamos", ""))] if x) + '</div>'
    secciones = []
    hero = ('<div class="hero"><div class="hero-top"><p class="hero-eb">LAPZO · SOCIAL MEDIA PERFORMANCE</p>'
            f'<span class="hero-pill">{e(M["titulo"].upper())}</span></div>'
            f'<div><h1>Resultados de redes sociales</h1><p class="hero-sub">{e(M["periodo"])} · {e(M.get("estado") or "Reporte mensual")}</p>'
            + (f'<p class="hero-n">{e(M["nota_periodo"])}</p>' if M.get("nota_periodo") else "") + '</div>'
            + kpis + lect_html + '</div>')
    dash = f'<div class="dash">{linea_semanal(corte if clave == corte[:7] else clave + "-30")}{dona_redes(ps)}</div>'
    secciones.append(hero)
    secciones.append(seccion("01", "Resumen ejecutivo", "Cómo se movió el mes y qué decidimos.", dash + ed))

    # 02 · Del contenido al lead: embudo con la conversión entre etapas (cada etapa mide algo distinto)
    lm = [l for l in d.LEADS if l[0][:7] == clave]
    contactos, leads = len(lm), sum(1 for l in lm if l[7]); leads_ad = sum(1 for l in lm if l[7] and l[2] == "Anuncio")
    cont_ad = sum(1 for l in lm if l[2] == "Anuncio")
    etapas = [(tot, "Piezas publicadas", "#6E3FD8", 100), (I, "Impresiones", "#7C4FE0", 86), (T, "Interacciones", "#9B7AEA", 72),
              (contactos, "Contactos (escribieron)", "#B9A3F2", 58), (leads, "Leads (dieron teléfono o correo)", "#01A86C", 44)]
    conv = [f"{fi(I / tot)} impresiones por pieza" if tot else "",
            f"{fp(er)} de las impresiones terminó en interacción",
            f"{cont_ad} de {contactos} contactos llegaron por un anuncio, no por el contenido orgánico",
            f"{leads} de {contactos} contactos ({100 * leads / contactos:.0f}\u00a0%) dejaron teléfono o correo" if contactos else ""]
    fun = ""
    for k, (v, t, c, w) in enumerate(etapas):
        fun += (f'<div class="fun-row"><div class="fun-bar" style="width:{w}%;background:{c}"><span class="fun-n">{fi(v)}</span><span class="fun-l">{t}</span></div></div>')
        if k < len(conv) and conv[k]:
            fun += f'<p class="fun-c">↓ {conv[k]}</p>'
    s02.append(fun + nota("Cómo leer el embudo", "Cada etapa mide algo distinto (piezas, vistas, reacciones, personas), así que el ancho de las barras solo marca el orden, no la proporción. Contacto: alguien que escribió o comentó pidiendo información. Lead: un contacto que ya dio teléfono o correo. Contactos y leads al " + e(d.LEADS_LEIDO) + "."))

    # Por plataforma, mes contra mes
    def red_mes(m, r):
        q = sin_hist([p for p in d.P if del_mes(p, m) and p["red"] == r]); return suma(q)[0], tasa(q)
    cab = "".join(f'<th class="num{" hl-mes" if k == len(previos) - 1 else ""}">{e(m["titulo"].split(" ")[0][:3].capitalize())}</th>' for k, m in enumerate(previos))
    filas, vin = "", []
    for r in REDES:
        vals = [red_mes(m, r) for m in previos]
        (iu, tu), (ia, ta) = vals[-1], (vals[-2] if len(vals) > 1 else (None, None))
        cel_i = "".join(f'<td class="num">{fi(i)}</td>' for i, _ in vals[:-1]) + f'<td class="num hl-mes"><b>{fi(iu)}</b><br>{cambio(iu, ia)}</td>'
        cel_t = "".join(f'<td class="num">{fp(t)}</td>' for _, t in vals[:-1]) + f'<td class="num hl-mes"><b>{fp(tu)}</b><br>{cambio(tu, ta, True)}</td>'
        filas += f'<tr><td style="font-weight:700;color:{COL[r]}">{r}</td>{cel_i}{cel_t}</tr>'
        if ia is not None:
            vin.append((f"{r} ({fi(ia)} → {fi(iu)} impresiones):", f"tasa de {fp(ta)} a {fp(tu)}."))
    s03.append(LEYENDA)
    tabla_mcm = (h2("Mes contra mes por red", f"Impresiones, tasa e interacciones, del 1 al {hasta} de cada mes." if hasta < 31 else "Impresiones, tasa e interacciones.")
        + f'<div style="overflow-x:auto"><table class="tb"><thead><tr><th></th><th colspan="{len(previos)}" style="text-align:center">Impresiones</th><th colspan="{len(previos)}" style="text-align:center">Tasa de interacción</th></tr>'
        + f'<tr><th>Red</th>{cab}{cab}</tr></thead><tbody>{filas}</tbody></table></div>')

    # Interacciones por mes
    tot_m = [suma(sin_hist([p for p in d.P if del_mes(p, m)]))[1] for m in previos]
    mx = max([suma(sin_hist([p for p in d.P if del_mes(p, m) and p["red"] == r]))[1] for m in previos for r in REDES] + [1])
    grupos, vin2 = "", []
    for r in REDES:
        vs = [suma(sin_hist([p for p in d.P if del_mes(p, m) and p["red"] == r]))[1] for m in previos]
        barras = "".join(
            f'<div style="display:flex;flex-direction:column;align-items:center;gap:4px;flex:1"><span style="font-size:13px;font-weight:{700 if k == len(vs) - 1 else 500}">{v}</span>'
            f'<div style="width:100%;max-width:48px;height:{max(v / mx * 170, 2):.0f}px;background:{NARANJA[k + 4 - len(vs)] if len(vs) <= 4 else NARANJA[-1]};border-radius:6px 6px 0 0"></div>'
            f'<span style="font-size:12px;color:#5A5770">{e(previos[k]["titulo"][:3])}</span></div>' for k, v in enumerate(vs))
        ch = cambio(vs[-1], vs[-2]) if len(vs) > 1 else ""
        grupos += (f'<div style="display:flex;flex-direction:column;gap:8px"><div style="display:flex;gap:8px;align-items:flex-end;height:220px">{barras}</div>'
                   f'<p style="margin:0;font-size:15px;font-weight:700;color:{COL[r]}">{r}</p><p style="margin:0;font-size:13px">{ch} {"vs " + nomp if ch else ""}</p></div>')
        if len(vs) > 1:
            ia, ta = red_mes(previos[-2], r); iu, tu = red_mes(previos[-1], r)
            vin2.append((f"{r} ({vs[-2]} → {vs[-1]}):", f"impresiones de {fi(ia)} a {fi(iu)}; tasa de {fp(ta)} a {fp(tu)}."))
    tot_html = "".join(
        f'<div><p style="margin:0;font-size:13px;color:#5A5770">{e(m["titulo"][:3])}</p><p style="margin:0;font-size:{30 if k == len(previos) - 1 else 22}px;font-weight:700;color:{"#1D1B2E" if k == len(previos) - 1 else "#8A86A0"}">{fi(tot_m[k])}'
        + (f' <span style="font-size:14px;font-weight:400">{cambio(tot_m[k], tot_m[k - 1])}</span>' if k == len(previos) - 1 and k else "") + '</p></div>'
        for k, m in enumerate(previos))
    s03.append(tarjeta(tabla_mcm + '<div style="border-top:1px solid #E6E3F0;margin-top:6px;padding-top:18px;display:flex;flex-wrap:wrap;justify-content:space-between;gap:16px;align-items:flex-end">'
        + h2("Interacciones por mes", "Likes + comentarios + compartidos" + (f", del 1 al {hasta} de cada mes." if hasta < 31 else "."))
        + f'<div style="display:flex;gap:28px;align-items:baseline">{tot_html}</div></div>'
        + f'<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:28px">{grupos}</div>' + vinetas(vin2)))
    s03.append(por_papel(previos, hasta, nomp, con_hipotesis=False))

    # Por formato
    ff = {}
    for p in pp:
        f = formato(p)
        if f: ff.setdefault((p["red"], f), []).append(p)
    orden = lambda k: (REDES.index(k[0]), k[1])
    filas = ""
    for k in sorted(fmts, key=orden):
        tu, ta = tasa(fmts[k]), tasa(ff[k]) if k in ff else None
        filas += (f'<tr style="border-top:1px solid #E6E3F0"><td style="padding:10px 8px 10px 0"><b style="color:{COL[k[0]]}">{k[0]}</b> · {e(k[1])}</td>'
                  f'<td style="padding:8px">{fp(ta)}</td><td style="padding:8px"><b>{fp(tu)}</b> {cambio(tu, ta, True) if ta is not None else ""}</td></tr>')
    s04.append(tarjeta(h2("Tasa de interacción por formato", f"Cada red y formato, {nomp} contra {MES[int(clave[5:]) - 1]}.") + f'<div style="overflow-x:auto"><table style="width:100%;border-collapse:collapse;font-size:14px"><thead><tr style="text-align:left;color:#5A5770"><th style="padding:8px 8px 8px 0">Red · formato</th><th style="padding:8px">Tasa {nomp[:3]}</th><th style="padding:8px">Tasa {e(M["titulo"][:3].lower())}</th></tr></thead><tbody>{filas}</tbody></table></div>'
        + f'<p style="margin:0;font-size:13px;color:#5A5770">— = ese formato no se usó en {nomp} en los mismos días. Tasa = interacciones ÷ impresiones. En LinkedIn el carrusel se sube como PDF.</p>'))
    _dh = dia_hora(ps, f"Todas las publicaciones de {MES[int(M['clave'][5:]) - 1]} por red, según el día y la hora en que salieron.")
    if _dh: s06.append(_dh)

    # Top 3 y mucho alcance
    def card(k, p, buena):
        t = tasa([p]); bg, fg = ("#E3F6EE", "#0B5E41") if buena else ("#FDE8E6", "#9B1C14")
        return (f'<a href="{e(p["url"] or "#")}" target="_blank" style="display:grid;grid-template-columns:28px minmax(0,1fr) auto;gap:12px;align-items:center;padding:12px 14px;border:1px solid #E6E3F0;border-radius:12px;text-decoration:none;color:#1D1B2E">'
                f'<span style="font-size:20px;font-weight:700;color:#8A86A0">{k}</span><span style="display:flex;flex-direction:column;gap:4px;min-width:0"><span style="font-size:15px;font-weight:600">{e(nombre_pieza(p["tema"]))}</span>'
                f'<span style="display:flex;flex-wrap:wrap;gap:8px;align-items:center;font-size:12px;color:#5A5770"><span style="background:{COL[p["red"]]};color:#FFFFFF;border-radius:999px;padding:1px 8px;font-weight:600">{p["red"]} · {e((formato(p) or "").lower())}</span>{fi(n(p["imp"]))} impresiones · {inter(p)} {"interacción" if inter(p) == 1 else "interacciones"}</span></span>'
                f'<span style="background:{bg};color:{fg};border-radius:8px;padding:6px 10px;font-size:18px;font-weight:700">{t:.1f} %</span></a>')
    con = [p for p in ps if n(p["imp"]) >= 100]
    top = sorted(con, key=lambda p: -tasa([p]))[:3]
    bajo = sorted([p for p in con if tasa([p]) < 1.5], key=lambda p: -n(p["imp"]))[:3]
    s05.append(top_contenidos(ps))
    s05.append(tarjeta(h2("Top 3 del mes", "Mejor tasa de interacción, con 100 impresiones o más. Toca una para abrirla.")
        + '<div style="display:flex;flex-direction:column;gap:8px">' + "".join(card(k + 1, p, True) for k, p in enumerate(top)) + '</div>'
        + (h2("Mucho alcance, poca interacción", "Las publicaciones con más impresiones y menos de 1.5 % de interacción.")
           + '<div style="display:flex;flex-direction:column;gap:8px">' + "".join(card(k + 1, p, False) for k, p in enumerate(bajo)) + '</div>' if bajo else "")))

    # Por pieza
    pz = {}
    for p in ps: pz.setdefault(p["tema"], []).append(p)
    mxp = max([suma(v)[1] for v in pz.values()] + [1]); filas = ""
    for t, v in sorted(pz.items(), key=lambda kv: (-suma(kv[1])[1], suma(kv[1])[0])):
        i, it = suma(v); f0 = min(p["fecha"] for p in v)
        rep = {r for r in REDES if sum(1 for p in v if p["red"] == r) > 1}
        links = " · ".join(f'<a href="{e(p["url"] or "#")}" target="_blank">{CORTA[p["red"]]} {e((formato(p) or "").lower())}{" (" + fecha(p["fecha"]) + ")" if p["red"] in rep else ""}</a>'
                           for p in sorted(v, key=lambda p: (REDES.index(p["red"]), p["fecha"])))
        filas += (f'<tr style="border-top:1px solid #E6E3F0"><td style="padding:10px 8px 10px 0"><b>{e(nombre_pieza(t))}</b><br><span style="font-size:12px;color:#5A5770">{fecha(f0)} · {links}</span></td>'
                  f'<td style="padding:8px;width:30%"><div style="display:flex;align-items:center;gap:8px"><div style="height:12px;width:{max(it / mxp * 100, 2):.0f}%;background:#6E3FD8;border-radius:6px"></div><b>{it}</b></div></td>'
                  f'<td style="padding:8px">{fi(i)}</td><td style="padding:8px">{chip_tasa(tasa(v))}</td></tr>')
    anexo.append(tarjeta(h2("Por pieza", f"Las {len(pz)} piezas orgánicas con datos al corte, sumando todas las redes donde salió cada una. Ordenadas por interacciones. Toca la red para abrir la publicación.")
        + f'<div style="overflow-x:auto"><table style="width:100%;min-width:720px;border-collapse:collapse;font-size:14px"><thead><tr style="text-align:left;color:#5A5770"><th style="padding:8px 8px 8px 0">Pieza</th><th style="padding:8px">Interacciones</th><th style="padding:8px">Impresiones</th><th style="padding:8px">Tasa de interacción<br><span style="font-size:12px;font-weight:400">interacciones ÷ impresiones</span></th></tr></thead><tbody>{filas}</tbody></table></div>'
        + nota("Qué es la tasa y sus colores", "Interacciones (likes + comentarios + compartidos) entre impresiones, sumando todas las redes de la pieza. Verde: 3.5 % o más. Gris: entre 1.5 % y 3.5 %. Rojo: menos de 1.5 %. Las historias no se cuentan como pieza.")))

    # Orgánico vs BOFU
    anexo.append(tarjeta('<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:20px">'
        + f'<div style="display:flex;flex-direction:column;gap:8px"><h2 style="margin:0;font-size:20px;font-weight:700">Orgánico</h2><p style="margin:0;font-size:15px;line-height:1.5">{org} piezas únicas. Da alcance y reconocimiento: {fi(I)} impresiones.</p></div>'
        + f'<div style="display:flex;flex-direction:column;gap:8px"><h2 style="margin:0;font-size:20px;font-weight:700">Anuncios BOFU</h2><p style="margin:0;font-size:15px;line-height:1.5">{bofu} {e(O.get("bofu_txt", {}).get(clave, "anuncios BOFU"))}. Los anuncios trajeron {leads_ad} de los {leads} leads del mes.</p></div></div>'))

    # Parrilla
    if "repetir" in R:
        caja = lambda t, c, x: f'<div style="background:#FFFFFF;border-radius:14px;padding:18px;display:flex;flex-direction:column;gap:6px"><p style="margin:0;font-size:13px;font-weight:600;color:{c}">{t}</p><p style="margin:0;font-size:15px;line-height:1.5">{x}</p></div>'
        s07.append('<section style="background:#EFE8FF;border-radius:20px;padding:26px 30px;display:flex;flex-direction:column;gap:14px">'
                   + '<h2 style="margin:0;font-size:22px;font-weight:700">Para la parrilla del siguiente mes</h2>'
                   + '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px">'
                   + caja("Repetir", "#0B5E41", R["repetir"]) + caja("Ajustar", "#6E3FD8", R["ajustar"]) + caja("Probar", "#9B1C14", R["probar"]) + '</div></section>')
    hip = hipotesis_html(clave)
    if hip: s07.insert(0, hip)
    secciones.append(seccion("02", "Del contenido al lead", "De lo que publicamos a quién nos dejó sus datos.", "".join(s02)))
    secciones.append(seccion("03", "Resultados por plataforma", "Septiembre, octubre y noviembre, cada red según su papel.", "".join(s03)))
    secciones.append(seccion("04", "Qué funcionó por formato", "Carruseles, reels y estáticos en cada red.", "".join(s04)))
    secciones.append(seccion("05", "Mejores contenidos", "Las piezas que más respuesta tuvieron y las que tuvieron alcance sin respuesta.", "".join(s05)))
    if s06: secciones.append(seccion("06", "Horarios y días", "Cuándo salió cada publicación y cómo le fue.", "".join(s06)))
    secciones.append(seccion("07" if s06 else "06", "Hallazgos y siguientes acciones", "De los datos a las decisiones de la parrilla.", "".join(s07)))
    secciones.append(seccion("", "Anexo · detalle por pieza", "Cada pieza del mes con sus redes, y orgánico contra BOFU.", "".join(anexo)))
    idx = [("01", "Resumen"), ("02", "Del contenido al lead"), ("03", "Por plataforma"), ("04", "Por formato"), ("05", "Mejores contenidos")]
    idx += ([("06", "Horarios y días"), ("07", "Hallazgos y acciones")] if s06 else [("06", "Hallazgos y acciones")]) + [("anexo", "Anexo")]
    indice = ('<nav class="indice" aria-label="Secciones del reporte">' + "".join(
        f'<a href="#s{k}">{"" if k == "anexo" else f"<b>{k}</b> "}{e(t)}</a>' for k, t in idx) + '</nav>')
    secciones.insert(1, indice)
    return envolver("".join(secciones), gap=56)

# ---------------------------------------------------------------- reporte semanal

def leads_semana(a, b, pa, pb):
    """Contactos y leads de la semana (hoja «Registro de leads orgánicos»), sin datos de contacto."""
    L = [l for l in d.LEADS if a <= l[0] <= b]; LP = [l for l in d.LEADS if pa <= l[0] <= pb]
    c, lds = len(L), sum(1 for l in L if l[7]); cp, lp = len(LP), sum(1 for l in LP if l[7])
    filas = "".join(
        f'<tr><td>{fecha(l[0])}</td><td>{e(l[1])}</td><td>{e(l[3])}</td><td>{e(l[4])}</td>'
        f'<td>{"<b style=\'color:#0B5E41\'>Lead</b>" if l[7] else "Contacto"}</td><td>{e(l[5])}</td></tr>' for l in sorted(L))
    urg = [t for f, t in d.LEADS_URGENTES if a <= f <= b]
    meta = d.OKR["kr3_meta_sem"]
    return tarjeta(h2("Leads de la semana", f"Del registro de leads orgánicos, leído el {d.LEADS_LEIDO}. Sin nombres ni datos de contacto.")
        + '<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(180px,1fr));gap:14px">'
        + kpi(str(c), "contactos (escribieron)", f"semana anterior: {cp}", cambio(c, cp))
        + kpi(str(lds), "leads (dieron teléfono o correo)", f"semana anterior: {lp} · meta: {meta} o más",
              f'<span style="font-size:13px;font-weight:600;color:#0B5E41">✅ Cumple la meta del KR3</span>' if lds >= meta else '<span style="font-size:13px;color:#9B1C14">No llegó a la meta del KR3</span>')
        + kpi(f'{sum(1 for l in L if l[2] == "Anuncio")} de {c}', "llegaron por un anuncio", "el resto, por mensaje directo sin anuncio")
        + '</div>'
        + (f'<div style="overflow-x:auto"><table class="tb" style="min-width:620px"><thead><tr><th>Fecha</th><th>Red</th><th>Origen</th><th>Interés</th><th>Tipo</th><th>Estado</th></tr></thead><tbody>{filas}</tbody></table></div>' if L else "")
        + "".join(f'<p style="margin:0;font-size:14px;background:#FFF7D6;border-left:4px solid #B4540A;border-radius:10px;padding:10px 12px">⚠️ {e(t)}</p>' for t in urg)
        + nota("Contacto o lead", "Contacto: alguien que escribió o comentó pidiendo información. Lead: un contacto que ya dio teléfono o correo, haya tenido seguimiento de Ventas o no. Se cuenta por la fecha del primer contacto, o por la fecha en que dio sus datos si fue en un follow up."))

def semanal(a, b, pa, pb, corte):
    ps = sin_hist([p for p in d.P if a <= p["fecha"] <= b]); pp = sin_hist([p for p in d.P if pa <= p["fecha"] <= pb])
    I, T = suma(ps); IP, TP = suma(pp); er, erp = tasa(ps), tasa(pp)
    num = lambda t: int(pieza(t)[0][1:]) if pieza(t)[0] else 999
    temas = sorted({p["tema"] for p in ps}, key=lambda t: (num(t), t))
    nuevas = [t for t in temas if min(p["fecha"] for p in d.P if p["tema"] == t) >= a]
    viejas = [t for t in temas if t not in nuevas]
    pfb = [p for p in ps if p["red"] != "Facebook"]; ppfb = [p for p in pp if p["red"] != "Facebook"]
    out = [LEYENDA]
    out.append('<section style="display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px">'
        + kpi(str(len(temas)), "piezas" if viejas else "piezas nuevas", e(", ".join(pieza(t)[0] or d.TEMAS.get(t, (t,))[0] for t in temas)),
              (f'<span style="font-size:13px;color:#5A5770">{len(nuevas)} nuevas; ' + e(", ".join(pieza(t)[0] or t for t in viejas)) + ' ya había salido antes en otra red</span>') if viejas else "")
        + kpi(fi(I), "impresiones", f"semana anterior: {fi(IP)}", cambio(I, IP))
        + kpi(fi(T), "interacciones", f"semana anterior: {fi(TP)}", cambio(T, TP))
        + kpi(fp(er), "tasa de interacción", f"semana anterior: {fp(erp)}", cambio(er, erp, True)) + '</section>')
    out.append(nota("Comparación sin Facebook", f"Los reels de Facebook pueden subir mucho las impresiones con poca interacción. Sin Facebook en las dos semanas: {fi(suma(pfb)[0])} impresiones y {fp(tasa(pfb))} esta semana contra {fi(suma(ppfb)[0])} y {fp(tasa(ppfb))} la anterior. Lo más reciente lleva menos días acumulando."))
    nets = ""
    for r in REDES:
        q = [p for p in ps if p["red"] == r]; qp = [p for p in pp if p["red"] == r]
        i, t = suma(q); tr, tp = tasa(q), tasa(qp)
        nets += (f'<div style="border:1px solid #E6E3F0;border-radius:14px;padding:16px;display:flex;flex-direction:column;gap:8px;border-top:5px solid {COL[r]}">'
                 f'<p style="margin:0;font-size:15px;font-weight:700">{r}</p><p style="margin:0;font-size:13px;color:#5A5770">{fi(i)} impresiones · {t} interacciones</p>'
                 f'<p style="margin:0;font-size:14px">{chip_tasa(tr)} <span style="font-size:12px;color:#5A5770">antes {fp(tp)}</span></p>{cambio(tr, tp, True)}</div>')
    out.append(tarjeta(h2("Por red") + f'<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px">{nets}</div>'))
    cards = ""
    pz = {}
    for p in ps: pz.setdefault(p["tema"], []).append(p)
    COLS = "minmax(84px,150px) minmax(0,1fr) 72px 64px"
    for t, v in sorted(pz.items(), key=lambda kv: -suma(kv[1])[1]):
        i, it = suma(v); mx = max([inter(p) for p in v] + [1]); fs = sorted({p["fecha"] for p in v})
        rows = "".join(
            f'<a class="fila-red" href="{e(p["url"] or "#")}" target="_blank" style="display:grid;grid-template-columns:{COLS};gap:12px;align-items:center;padding:8px 10px;border-radius:10px;text-decoration:none;color:#1D1B2E;background:#FAF9FD">'
            f'<span style="display:flex;flex-direction:column"><b style="font-size:14px;color:{COL[p["red"]]}">{p["red"]}</b><span style="font-size:12px;color:#5A5770">{e(formato(p) or "")}{" · " + cuando(p) if cuando(p) else (" · " + fecha(p["fecha"]) if sum(1 for q in v if q["red"] == p["red"]) > 1 else "")}</span></span>'
            f'<span style="display:flex;align-items:center;gap:8px"><span style="height:12px;width:{max(inter(p) / mx * 100, 2):.0f}%;background:{COL[p["red"]]};border-radius:6px"></span><b style="font-size:14px">{inter(p)}</b></span>'
            f'<span style="font-size:13px;color:#5A5770">{fi(n(p["imp"]))} imp.</span>{chip_tasa(tasa([p])) if n(p["imp"]) else "sin datos"}</a>'
            for p in sorted(v, key=lambda p: (REDES.index(p["red"]), p["fecha"])))
        nt = NOTA_PIEZA.get((a, t), "")
        cards += tarjeta(
            f'<div style="display:flex;flex-wrap:wrap;justify-content:space-between;gap:8px;align-items:baseline"><div><p style="margin:0;font-size:17px;font-weight:700">{e(nombre_pieza(t))}</p><p style="margin:2px 0 0;font-size:13px;color:#5A5770">{fecha(fs[0])}{" al " + fecha(fs[-1]) if len(fs) > 1 else ""}</p></div>'
            f'<p style="margin:0;font-size:14px;color:#5A5770">Total: <b style="color:#1D1B2E">{it} interacciones</b> · {fi(i)} impresiones · {chip_tasa(tasa(v))}</p></div>'
            f'<div class="fila-cab" style="display:grid;grid-template-columns:{COLS};gap:12px;padding:0 10px;font-size:12px;color:#5A5770"><span>Red</span><span>Interacciones</span><span>Impresiones</span><span>Tasa</span></div>'
            f'<div style="display:flex;flex-direction:column;gap:6px">{rows}</div>'
            + (f'<p style="margin:0;font-size:14px;color:#5A5770">{e(nt)}</p>' if nt else ""), "padding:22px 26px;gap:12px")
    out.append(tarjeta(h2("Metas por red (KR6)", "Cada red se mide según su papel, contra su propia meta. Compartidos, comentarios y seguidores se miden contra la meta semanal; promedios y tasas, contra la misma meta del mes.")
        + kr6_tabla([(f"Semana {int(a[8:])}–{fecha(b)}", a, b, True, a < d.OKR["kr6_inicio"]), ("Semana anterior", pa, pb, True, pa < d.OKR["kr6_inicio"])])
        + ('<p style="margin:0;font-size:13px;color:#5A5770"><b>KR6 nuevo: se empieza a medir en diciembre de 2026.</b> Las semanas de noviembre van en gris solo como referencia, sin marcar si cumplen; sirven para comparar después.</p>' if a < d.OKR["kr6_inicio"] else
           '<p style="margin:0;font-size:13px;color:#5A5770">Base = noviembre 2026. Las publicaciones más recientes siguen sumando: un «abajo» al lunes puede cambiar con los días.</p>')))
    out.append(leads_semana(a, b, pa, pb))
    _dh = dia_hora(ps, "Las publicaciones de esta semana por red, según el día y la hora en que salieron.")
    if _dh: out.append(_dh)
    out.append('<section style="display:flex;flex-direction:column;gap:14px">' + h2("Cada pieza, red por red", "Ordenadas por interacciones. La barra compara las redes dentro de la misma pieza. Toca una red para abrir la publicación.") + cards + '</section>')
    return envolver("".join(out))
