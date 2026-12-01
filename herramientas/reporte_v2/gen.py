# Reporte mensual v2.0 (borrador, noviembre 2026). Corre con: python3 herramientas/reporte_v2/gen.py
# Escribe rrss/2026-11/reporte-v2.html. Las cifras de pauta, HubSpot y seguidores están escritas a mano (30 nov 2026).
import sys, json, html, collections
import os
AQUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(AQUI))
import datos_rrss as d, vista_nueva as v
sys.path.insert(0, AQUI)
e = html.escape
n = lambda x: x or 0
I = lambda p: n(p['likes']) + n(p['com']) + n(p['sh'])
R = ["LinkedIn", "Instagram", "Facebook", "TikTok"]
COL = {"LinkedIn": "#0A66C2", "Instagram": "#E1306C", "Facebook": "#01A86C", "TikTok": "#1D1B2E"}
base = [p for p in d.P if p['formato'] != 'Historia' and not p['tema'].startswith('HIST') and p['url'] not in d.BORRADAS]
def mes(m): return [p for p in base if p['fecha'].startswith(m)]
def agg(q):
    im = sum(n(p['imp']) for p in q); it = sum(I(p) for p in q)
    return dict(n=len(q), imp=im, it=it, t=(100 * it / im if im else None), com=sum(n(p['com']) for p in q), sh=sum(n(p['sh']) for p in q))
def sinfb(q): return [p for p in q if p['red'] != 'Facebook']
fi = lambda x: f"{x:,.0f}"
fp = lambda x: "—" if x is None else f"{x:.1f} %"
def delta(a, b, pts=False):
    if a is None or b is None or b == 0: return ""
    if pts:
        dd = round(a - b, 1); cl = "up" if dd > 0 else ("down" if dd < 0 else "eq")
        s = "▲" if cl == "up" else ("▼" if cl == "down" else "=")
        return f'<span class="ch {cl}">{s} {"subió" if dd>0 else "bajó"} {abs(dd):.1f} pts</span>'
    pct = 100 * (a - b) / b; cl = "up" if round(pct) > 0 else ("down" if round(pct) < 0 else "eq")
    s = "▲" if cl == "up" else ("▼" if cl == "down" else "=")
    return f'<span class="ch {cl}">{s} {pct:+.0f} %</span>'
def chip(t):
    if t is None: return '<span class="tchip">—</span>'
    c = "g" if t >= 3.5 else ("r" if t < 1.5 else "n")
    return f'<span class="tchip {c}">{t:.1f} %</span>'

M = {m: mes(m) for m in ["2026-09", "2026-10", "2026-11"]}
A = {m: agg(q) for m, q in M.items()}; S = {m: agg(sinfb(q)) for m, q in M.items()}
nov, octb = A["2026-11"], A["2026-10"]

# ---------- clasificación por pieza (hoja + clasificación de Claude con el copy publicado)
from cl import M as CL
HOOK = {
 "P2": "El talento no crece solo con el tiempo.",
 "P4": "El 70% de los colaboradores en Latinoamérica trabaja en piloto automático.",
 "P3": "Capacitar no garantiza que el talento esté creciendo.",
 "P10": "Antes de cerrar tu plan de capacitación 2027, pregúntate: ¿estás preparando a tu equipo para los retos que vienen?",
 "P11": "El 39 % de las habilidades que hoy necesitan los trabajadores cambiará antes de 2030.",
 "P9": "Las empresas miden sus ventas… Pero ¿qué tan claro tienen cómo está creciendo su gente?",
 "P7": "¿Cuántas plataformas necesitas abrir para completar un solo proceso de RH?",
 "P14": "Un buen sueldo puede ser parte de lo que hace que alguien se quede.",
 "P12": "Una nueva contratación también pone a prueba la capacidad de organización de una empresa.",
 "P16": "Nadie conoce tu proceso como tú.",
 "P13": "¿Quién en tu equipo es la única persona que sabe cómo se hace algo?",
 "P15": "Un curso que se queda a la mitad no siempre refleja falta de interés del equipo.",
 "P17": "Los manuales de tu empresa guardan años de decisiones, excepciones y aprendizajes.",
 "P22": "Una encuesta que se queda en borrador no le dice nada a nadie.",
 "P18": "Tu equipo puede estar dando todo y aun así no avanzar.",
 "P19": "Un programa de capacitación puede tener buenos contenidos y aun así no cambiar nada en el puesto.",
 "P8": "Cientos de cursos completados no dicen si tu equipo está mejor preparado.",
 "P5": "Capacitar no es lo mismo que desarrollar a tu equipo.",
 "P21": "¿Cuánto tarda tu equipo de RH en reunir el expediente completo de un colaborador?",
 "P30": "El mejor regalo que alguien puede recibir en su trabajo no viene en una caja.",
 "P31": "A partir del 1 de enero, la reforma laboral pide a las empresas en México llevar un registro electrónico de la jornada.",
 "P29": "¿Tu equipo termina cursos y en su trabajo nada cambia?",
}
FRASE = {
 "P31": "La pieza del mes en conversación: 10 compartidos (9 en LinkedIn, empujados por el equipo y el COO etiquetado) y 4.5 % sin Facebook.",
 "P13": "TikTok la llevó: 529 vistas y 38 likes (7.2 %). En Instagram, el 91 % de quienes la vieron se fue en los primeros 3 segundos.",
 "P22": "La de más comentarios (3: 2 en TikTok y 1 en LinkedIn): ofrecer la plantilla sí abre conversación. En Instagram 6 de sus 10 interacciones fueron compartidos.",
 "P7": "El reel más visto del año: 10,393 vistas en Facebook con 0.3 %. Fuera de Facebook, 3.6 %.",
 "P9": "Segundo reel viral de Facebook (5,758 vistas, 0.4 %). En Instagram y TikTok, 5.3 %.",
 "P16": "Reel BOFU con buen alcance en las cuatro redes (1,239) y 1 comentario; ningún lead registrado desde el orgánico.",
 "P18": "El reel que menos se saltó en Instagram (54 % se fue en 3 s, contra 80 % típico): el gancho de escenario retuvo.",
 "P14": "Llegó a 1,428 impresiones en 4 redes; TikTok aportó 472 vistas. Tasa media (3.0 % sin Facebook).",
 "P17": "Buen resultado en LinkedIn (4.3 %); en Instagram y Facebook, 61 impresiones entre las dos.",
 "P15": "LinkedIn le dio 370 impresiones (la mejor de su semana) pero sin comentarios pese a «Te leemos en comentarios».",
 "P11": "Se publicó 3 veces en LinkedIn (2 se borraron) y 2 en Instagram y Facebook; el dato no generó conversación (2.8 %).",
 "P10": "Teaser del WEF: 487 impresiones, 2.7 % sin Facebook. Pregunta abierta y 0 comentarios.",
 "P4": "La tasa más baja del mes (2.0 %): abre con cifra y cierra con DEMO y pregunta a la vez; nadie comentó.",
 "P2": "Estático + copy en LinkedIn: 262 impresiones y 3.1 %, sin comentarios.",
 "P3": "Carrusel solo en Instagram y Facebook: 7.4 % en Instagram con muy poco alcance (68).",
 "P12": "A3 en LinkedIn (267 impresiones, 3.0 %) con 1 compartido.",
 "P8": "La prueba de cierre con pregunta de una palabra no se hizo: el copy publicado no lleva pregunta. 3.1 %.",
 "P5": "BOFU que también salió en LinkedIn: 161 impresiones y 4.3 %.",
 "P21": "Buena tasa (4.3 %) con muy poco alcance (115). «Comenta DEMO» sin comentarios: con ese alcance lo esperado era cero.",
 "P30": "Mismo patrón que P18 sin su retención: en Instagram el 86 % se fue en 3 s.",
 "P19": "Carrusel educativo (ADDIE): LinkedIn dio el alcance (183, 2.2 %); Instagram 8.8 % con 34 impresiones.",
 "P29": "Salió el 28 nov: en Instagram 9.1 % (3 de 33). Su LinkedIn (30 nov) entra en el siguiente corte.",
}
DRIVE = {}
import re
raw = open(os.path.join(AQUI, 'drive.json')).read()
DRIVE = json.loads(raw)
TH = json.load(open(os.path.join(AQUI, 'thumbs.json')))
VID = {"P7": "1GeWuEJGBLamAnY8y4S6upk_bf_X_h63h", "P9": "1aMBvn2ENY3hrGwd73CBkWnYBRf7pDucq", "P14": "159Nwu18BlABpugo5Zd-a8ShgewFLqt0p"}
def arte(num, cls="art"):
    if num in TH:
        return f'<div class="{cls}"><img src="{TH[num]["src"]}" alt="Arte de {num}" loading="lazy"></div>'
    return f'<a class="{cls} novid" href="https://drive.google.com/file/d/{VID[num]}/view" target="_blank" rel="noopener"><span class="play">▶</span><span>Reel · ver video en Drive</span></a>' 
# skip rate IG reels (Metricool, 30 nov)
SKIP = {"P30": 85.5, "P18": 53.8, "P22": 76.7, "P13": 90.6, "P16": 82.0, "P14": 63.0, "P7": 80.5, "P9": 70.0}

nv = M["2026-11"]
for p in nv: p['pz'] = d.PIEZA[p['tema']][0]; p['fmt'] = v.formato(p)
pz = collections.defaultdict(list)
for p in nv: pz[p['pz']].append(p)
NOMBRE = {num: nom for num, nom in d.PIEZA.values()}
def pieza_row(num):
    q = pz[num]; a = agg(q); b = agg(sinfb(q))
    return dict(num=num, nom=NOMBRE[num], a=a, b=b, q=q)
PZ = sorted([pieza_row(k) for k in pz], key=lambda r: int(r['num'][1:]))

# ---------- variables
def var_table(idx, titulo, oct_note):
    g = collections.defaultdict(list)
    for p in nv: g[CL[p['pz']][idx]].append(p)
    rows = []
    for k, q in g.items():
        b = agg(sinfb(q)); a = agg(q)
        rows.append((k, len({p['pz'] for p in q}), b['imp'], b['it'], b['t'], a['t'], a['com'], a['sh']))
    rows.sort(key=lambda r: -(r[4] or 0))
    mx = max(r[4] or 0 for r in rows)
    tr = "".join(f'<tr><td>{e(r[0])}</td><td class="num">{r[1]}</td><td class="num">{fi(r[2])}</td><td class="barcell"><div class="bar"><i style="width:{100*(r[4] or 0)/mx:.0f}%"></i></div></td><td class="num"><b>{fp(r[4])}</b></td><td class="num muted">({fp(r[5])})</td><td class="num">{r[6]}</td><td class="num">{r[7]}</td><td class="num">0</td></tr>' for r in rows)
    return f'''<div class="card"><h3>{titulo}</h3><div class="scroll"><table class="t"><thead><tr><th>{titulo.split(" ",1)[1] if titulo[0].isdigit() else titulo}</th><th class="num">Piezas</th><th class="num">Impr. sin FB</th><th></th><th class="num">Tasa sin FB</th><th class="num">(con FB)</th><th class="num">Coment.</th><th class="num">Compart.</th><th class="num">Leads</th></tr></thead><tbody>{tr}</tbody></table></div><p class="note">{oct_note}</p></div>'''

# ---------- formato por red nov vs oct
def fmt_rows():
    out = []
    for r in R:
        for f in ["Reel", "Carrusel", "Estático + copy", "Estático"]:
            qn = [p for p in nv if p['red'] == r and p['fmt'] == f]
            qo = [p for p in M["2026-10"] if p['red'] == r and v.formato(p) == f]
            if not qn: continue
            a, b = agg(qn), agg(qo)
            out.append(f'<tr><td><span class="dot" style="background:{COL[r]}"></span>{r} · {f}</td><td class="num">{a["n"]}</td><td class="num">{fi(a["imp"]/a["n"])}</td><td class="num muted">{fi(b["imp"]/b["n"]) if b["n"] else "—"}</td><td class="num">{chip(a["t"])}</td><td class="num muted">{fp(b["t"])}</td><td>{delta(a["t"], b["t"], True) if b["n"] else ""}</td></tr>')
    return "".join(out)

data = dict(PZ=PZ)

# ================= HTML =================
KDEF = {"Interacciones (engagement)": "<b>Qué mide:</b> cuántas reacciones hubo (likes + comentarios + compartidos). Es cantidad.",
        "Tasa de interacción (engagement rate)": "<b>Qué mide:</b> de cada 100 personas que vieron el contenido, cuántas reaccionaron (interacciones ÷ impresiones). Es calidad: puede bajar aunque las interacciones suban."}
def kcard(titulo, filas, lectura, mas):
    tr = "".join(f'<tr class="{c}"><th scope="row">{l}</th><td class="num kn">{a}</td><td class="num">{b}</td><td class="num">{d}</td></tr>' for l, a, b, d, c in filas)
    return f'''<div class="kpi"><div class="kl">{titulo}</div>
    <table class="kt"><thead><tr><th></th><th class="num">Nov</th><th class="num">Oct</th><th class="num">Cambio</th></tr></thead><tbody>{tr}</tbody></table>
    <p class="lect">{lectura}</p>{f'<p class="kdef">{KDEF[titulo]}</p>' if titulo in KDEF else ''}{f'<details class="mas"><summary>Ver más</summary>{mas}</details>' if mas else ''}</div>'''
def kpi(val, lab, ch, sub="", mas=""):
    det = f'<details class="mas"><summary>Ver más</summary>{mas}</details>' if mas else ""
    return f'<div class="kpi"><div class="kv">{val}</div><div class="kl">{lab}</div><div>{ch}</div><div class="ks">{sub}</div>{det}</div>'

# weekly interactions bars (con / sin FB)
import datetime as dt
weeks = []
for wk in ["2026-10-05","2026-10-12","2026-10-19","2026-10-26","2026-11-02","2026-11-09","2026-11-16","2026-11-23"]:
    a0 = dt.date.fromisoformat(wk); b0 = a0 + dt.timedelta(6)
    q = [p for p in base if a0.isoformat() <= p['fecha'] <= b0.isoformat()]
    weeks.append((f"{a0.day} {['oct','nov'][a0.month-10]}", agg(q)['it'], agg(sinfb(q))['it']))
WIMP = [2945, 2178, 2263, 4418, 7141, 14330, 2412, 2849]
def bars(vals, fmt):
    mx = max(vals)
    return "".join(f'<div class="wcol{" cur" if i>=4 else ""}"><div class="wval">{fmt(v)}</div><div class="wbar" style="height:{max(3,100*v/mx):.0f}%"></div><div class="wlab">{weeks[i][0]}</div></div>' for i, v in enumerate(vals))
weekbars = f'''<p class="wsub">Impresiones por semana</p><div class="weeks sm">{bars(WIMP, fi)}</div>
<p class="wsub">Interacciones por semana</p><div class="weeks sm">{bars([w[1] for w in weeks], str)}</div>
<div class="scroll"><table class="t wtab"><thead><tr><th>Semana</th>{"".join(f"<th class='num'>{w[0]}</th>" for w in weeks)}</tr></thead><tbody>
<tr><td>Tasa</td>{"".join(f"<td class='num'>{100*w[1]/WIMP[i]:.1f} %</td>" for i, w in enumerate(weeks))}</tr></tbody></table></div>'''
# impressions share by network
share = "".join(f'<div class="seg" style="flex:{agg([p for p in nv if p["red"]==r])["imp"]};background:{COL[r]}" title="{r}"></div>' for r in R)
share_leg = "".join(f'<span><span class="dot" style="background:{COL[r]}"></span>{r} {100*agg([p for p in nv if p["red"]==r])["imp"]/nov["imp"]:.0f} %</span>' for r in R)

# Portada: por red, nov contra oct
def uno(a):
    return f' <small>· 1 de cada {round(a["imp"]/a["it"])}</small>'
DET_FB = '''<details class="mas"><summary>¿Por qué Facebook dio tantas impresiones?</summary><ul>
<li><b>Dos reels se hicieron virales:</b> P9 (7 nov, 5,758 vistas) y P7 (10 nov, 10,393). Solo esos dos son 16,151 impresiones, el 60 % de todo el mes.</li>
<li><b>Facebook recomienda reels a gente que no sigue la página.</b> Por eso llegan a mucha más gente que en Instagram, donde los ve sobre todo quien ya sigue a Lapzo.</li>
<li><b>Esa gente mira y sigue de largo:</b> 0.4 de cada 100 vistas terminó en like, comentario o compartido. En Instagram, 6.9.</li>
<li><b>Sin los dos virales, Facebook fue normal:</b> sus otros 6 reels promediaron 299 vistas (octubre: 247) y las publicaciones de imagen, 50 a 150.</li>
<li><b>Sí dejó algo:</b> +50 seguidores en Facebook al 28 nov (octubre +12), casi todos en las semanas de los virales.</li>
</ul></details>'''
def red_chart(titulo, key, fmt, pts=False, nota="", extra_html=""):
    vals = {}; extra = {}
    for r in R:
        n_ = agg([p for p in nv if p['red'] == r]); o_ = agg([p for p in M["2026-10"] if p['red'] == r])
        s_ = agg([p for p in M["2026-09"] if p['red'] == r])
        vals[r] = (n_[key], o_[key]); extra[r] = (n_, o_)
    mx = max(max(v) for v in vals.values())
    rows = ""
    for r in R:
        nvv, ovv = vals[r]
        sub = f'<div class="vsub">1 de cada {round(extra[r][0]["imp"]/extra[r][0]["it"])}</div>' if key == "t" else ""
        rows += f'''<div class="vg"><div class="vbars">
        <div class="vb old"><span>{fmt(ovv).replace(" %", "%")}</span><i style="height:{max(1.5,100*ovv/mx):.1f}%"></i></div>
        <div class="vb"><span>{fmt(nvv).replace(" %", "%")}</span><i style="height:{max(1.5,100*nvv/mx):.1f}%;background:{COL[r]}"></i></div></div>
        <div class="vlab">{r}</div>{sub}<div class="vch">{delta(nvv, ovv, pts).replace("subió ", "+").replace("bajó ", "−")}</div></div>'''
    return f'<div class="rchart"><h4>{titulo}</h4><div class="vchart">{rows}</div><p class="note">{nota}</p>{extra_html}</div>'
POR_RED = (red_chart("Tasa de interacción", "t", fp, True, "«1 de cada…» = cuántas personas vieron la pieza por cada una que reaccionó. Instagram: 1 de cada 14; Facebook: 1 de cada 244.")
         + red_chart("Impresiones", "imp", fi, False, "Facebook dio el 69 % de las impresiones por 2 reels virales; Instagram y LinkedIn llegaron a menos gente.", DET_FB)
         + red_chart("Interacciones", "it", fi, False, "TikTok y Facebook subieron; Instagram bajó por tener la mitad de alcance."))

# Portada: qué contenido funcionó y funnel
def var_bars(idx, titulo, nota=""):
    g = collections.defaultdict(list)
    for p in nv: g[CL[p['pz']][idx]].append(p)
    rows = []
    for k, q in g.items():
        b_ = agg(sinfb(q)); rows.append((k, len({p['pz'] for p in q}), b_['t'] or 0))
    rows.sort(key=lambda r: -r[2]); mx = rows[0][2]
    best = max(rows, key=lambda r: (r[1] >= 3, r[2]))[0]
    html_ = "".join(f'''<div class="cb{" cbest" if k == best else ""}"><span class="cbl">{e(k)}<small>{n}</small></span><span class="cbt"><i style="width:{100*t/mx:.0f}%"></i></span><span class="cbv">{t:.1f} %</span></div>''' for k, n, t in rows)
    return f'<div class="ccol"><h4 class="ch4">{titulo}</h4>{html_}</div>'
def _rows(q, idx):
    g = collections.defaultdict(list)
    for p in q: g[CL[p['pz']][idx]].append(p)
    r = [(k, len({p['pz'] for p in v}), agg(sinfb(v))['t'] or 0, agg(v)['t'] or 0) for k, v in g.items()]
    return sorted(r, key=lambda x: -x[2])
def _bars(rows, confb=True):
    mx = rows[0][2]; best = max(rows, key=lambda r: (r[1] >= 3, r[2]))[0]
    return "".join(f'''<div class="cb{" cbest" if k == best else ""}"><span class="cbl">{e(k)}<small>{n} pieza{"s" if n != 1 else ""}</small></span><span class="cbt"><i style="width:{100*t/mx:.0f}%"></i></span><span class="cbv">{t:.1f} %{f'<small class="cfb">con FB {tf:.1f} %</small>' if confb else ""}</span></div>''' for k, n, t, tf in rows)
_pil = _rows(nv, 0); _tot = sum(r[1] for r in _pil); _top = "Experta en talento"
_PCOL = {"Experta en talento": "var(--vio)", "Confiable": "#A98BFF", "Innovadora": "#D7CCFB"}
def _best(rows): return max(rows, key=lambda r: (r[1] >= 3, r[2]))
def _hero(big, name, sub): return f'<div class="shero"><div class="shv">{big}</div><div><div class="shn">{name}</div><div class="shs">{sub}</div></div></div>'
_ps = sorted(_pil, key=lambda r: -r[1])
PASO1 = (_hero(f"{_ps[0][1]}<small>/{_tot}</small>", e(_ps[0][0]), f"{round(100*_ps[0][1]/_tot)} % de las piezas")
  + '<div class="pstk2">' + "".join(f'<i style="flex:{n};background:{_PCOL.get(k, "#ccc")}"></i>' for k, n, *_ in _ps) + '</div>'
  + "".join(f'<div class="plg"><span class="pd" style="background:{_PCOL.get(k, "#ccc")}"></span>{e(k)}<b>{n}</b><span class="pp">{round(100*n/_tot)} %</span></div>' for k, n, *_ in _ps))
_b2 = _best(_pil)
PASO2 = _hero(f"{_b2[2]:.1f}<small> %</small>", e(_b2[0]), f"con Facebook: {_b2[3]:.1f} %") + _bars(_pil) + '<p class="c5n">Experta en talento gana: la más usada y la mejor tasa, con y sin Facebook.</p>'
_r3 = _rows([p for p in nv if CL[p['pz']][0] == _top], 1); _b3 = _best(_r3)
PASO3 = _hero(f"{_b3[2]:.1f}<small> %</small>", e(_b3[0]), f"{_b3[1]} piezas · con Facebook: {_b3[3]:.1f} %") + _bars(_r3) + '<p class="c5n">Reflexiva gana con 7 piezas. Directa (4.5 %) es una sola: el webinar P31.<br>Con Facebook, Educativa (3.3 %) pasa a Reflexiva (3.0 %): sus reels de Facebook se vieron mucho y se reaccionaron poco.</p>'
_tip = _rows(nv, 2); _tb = _best(_tip)[0]; _tmx = max(r[2] for r in _tip); _tmn = min(r[2] for r in _tip)
TIPOS = "".join(f'<span class="tpill{" tbest" if k == _tb else ""}" style="--a:{0.08+0.32*(t-_tmn)/(_tmx-_tmn or 1):.2f}">{e(k)}<b>{t:.1f} %</b><small>{n}</small></span>' for k, n, t, tf in _tip)
FUN = [("TOFU", 8, "Atraer: que nos conozcan", "P2, P4, P9, P10, P13, P14, P18, P30"), ("MOFU", 10, "Educar: que confíen", "P3, P7, P8, P11, P12, P15, P17, P19, P22, P29"), ("BOFU", 10, "Vender: piden demo o registro<br><b>9 destinados para ads</b> (3 de ellos también se subieron orgánicamente) · 1 solo orgánico", "Ads: P5, P6, P21, P24 a P28, P31 · Orgánico: P16")]
FUNNEL = "".join(f'''<div class="fsg" style="flex:{n}"><b>{n}</b> {k}<small>{d.split("<br>")[0].split(":")[0]}</small></div>''' for k, n, d, p in FUN)
FUNP = "".join(f'<div><b>{k}</b> · {p}</div>' for k, n, d, p in FUN)


import math
def donut(parts, centro, sub):
    tot = sum(v for _, v, _ in parts); a0 = -math.pi/2; segs = ""; R_, r_ = 60, 38
    for lab, v, col in parts:
        a1 = a0 + 2*math.pi*v/tot; big = 1 if a1-a0 > math.pi else 0
        x0, y0, x1, y1 = 70+R_*math.cos(a0), 70+R_*math.sin(a0), 70+R_*math.cos(a1), 70+R_*math.sin(a1)
        xi0, yi0, xi1, yi1 = 70+r_*math.cos(a1), 70+r_*math.sin(a1), 70+r_*math.cos(a0), 70+r_*math.sin(a0)
        segs += f'<path d="M{x0:.2f},{y0:.2f} A{R_},{R_} 0 {big} 1 {x1:.2f},{y1:.2f} L{xi0:.2f},{yi0:.2f} A{r_},{r_} 0 {big} 0 {xi1:.2f},{yi1:.2f} Z" fill="{col}"/>'
        a0 = a1
    leg = "".join(f'<div class="dl"><span class="sw" style="background:{col}"></span>{lab}<b>{round(100*v/tot)} %</b></div>' for lab, v, col in parts)
    return f'<div class="donut"><svg viewBox="0 0 140 140" width="150" height="150" role="img" aria-label="{e(centro)}">{segs}<text x="70" y="68" text-anchor="middle" class="dc">{centro}</text><text x="70" y="86" text-anchor="middle" class="ds">{sub}</text></svg><div class="dlg">{leg}</div></div>'
def gauge(pct, val, lab, sub):
    p = min(pct, 100) / 100; a = math.pi * (1 - p); x, y = 60 + 48*math.cos(a), 60 - 48*math.sin(a)
    big = 0
    return f'''<div class="gauge"><svg viewBox="0 0 120 70" width="130" height="76" role="img" aria-label="{e(lab)}"><path d="M12,60 A48,48 0 0 1 108,60" fill="none" stroke="var(--line)" stroke-width="11" stroke-linecap="round"/><path d="M12,60 A48,48 0 {big} 1 {x:.2f},{y:.2f}" fill="none" stroke="var(--vio)" stroke-width="11" stroke-linecap="round"/><text x="60" y="56" text-anchor="middle" class="gv">{val}</text></svg><div class="gl">{lab}</div><div class="cs">{sub}</div></div>'''
FORMATOS = donut([("Reel", 243, "#6E3FD8"), ("Carrusel", 67, "#A98BFF"), ("Estático", 48, "#D7CCFB"), ("Estático + copy", 41, "#1D1B2E")], "399", "interacciones")
PAUTA = donut([("Pauta (Meta Ads)", 218935, "#1D1B2E"), ("Orgánico", 26732, "#6E3FD8")], "246 mil", "impresiones")
HORAS = "".join(f'''<div class="pb"><div class="pbt"><i style="width:{100*t/5.4:.0f}%"></i><span>{k}</span></div><div class="pbv">{t:.1f} %<small>{n} pub.</small></div></div>''' for k, t, n in [("Mañana · 8 a 12", 3.9, 35), ("Mediodía · 12 a 15", 3.5, 6), ("Tarde · 15 a 18", 4.0, 9), ("Noche · 18 o más", 5.4, 7)])
HORASC = "".join(f'<div class="cb{" cbest" if t == 5.4 else ""}"><span class="cbl">{k}<small>{n} pub.</small></span><span class="cbt"><i style="width:{100*t/5.4:.0f}%"></i></span><span class="cbv">{t:.1f} %</span></div>' for k, t, n in [("Mañana · 8 a 12", 3.9, 35), ("Mediodía · 12 a 15", 3.5, 6), ("Tarde · 15 a 18", 4.0, 9), ("Noche · 18 o más", 5.4, 7)])
def pie(parts, total, total_lab, extra=None, unit=""):
    tot = sum(v for _, v, _ in parts); a0 = -math.pi/2; segs = ""; R_ = 70; C = 80; extra = extra or {}
    for i, (lab, v, col) in enumerate(parts):
        f = v/tot; a1 = a0 + 2*math.pi*f; am = (a0+a1)/2
        big = 1 if f > .5 else 0
        sh = f'<path d="M{C},{C} L{C+R_*math.cos(a0):.2f},{C+R_*math.sin(a0):.2f} A{R_},{R_} 0 {big} 1 {C+R_*math.cos(a1):.2f},{C+R_*math.sin(a1):.2f} Z" fill="{col}" stroke="var(--card)" stroke-width="2"/>'
        lt = ""
        if f >= .09:
            rr = R_*.62 if f < .5 else R_*.42
            dark = col.lower() in ("#d7ccfb", "#e9e3fd", "#c4b5fd", "#ddd6fe", "#a98bff")
            lt = f'<text x="{C+rr*math.cos(am):.1f}" y="{C+rr*math.sin(am)+4:.1f}" text-anchor="middle" class="pl{" pld" if dark else ""}">{round(100*f)} %</text>'
        info = extra.get(lab, f"{v:,}{(" " + unit) if unit else ""} · {round(100*f)} %")
        segs += f'<g class="ps" data-i="{i}" data-info="{e(lab)}|{e(info)}" style="--dx:{8*math.cos(am):.1f}px;--dy:{8*math.sin(am):.1f}px" tabindex="0">{sh}{lt}</g>'
        a0 = a1
    leg = "".join(f'<div class="pgl" data-i="{i}"><span class="sw" style="background:{col}"></span><span>{lab}</span><b>{extra.get(lab, f"{round(100*v/tot)} %")}</b></div>' for i, (lab, v, col) in enumerate(parts))
    return f'<div class="pie"><div class="ptot" data-def="&lt;b&gt;{total}&lt;/b&gt; {e(total_lab)}"><b>{total}</b> {total_lab}</div><svg viewBox="-8 -8 176 176" width="160" height="160" role="img" aria-label="{e(total_lab)}">{segs}</svg><div class="pleg">{leg}</div></div>'
PIEFMT = pie([("Reel", 243, "#6E3FD8"), ("Carrusel", 67, "#A98BFF"), ("Estático", 48, "#D7CCFB"), ("Estático + copy", 41, "#1D1B2E")], "399", "interacciones", unit="interacciones")
PIEPAU = pie([("Pauta (Meta Ads)", 218935, "#1D1B2E"), ("Orgánico", 26732, "#6E3FD8")], "246 mil", "impresiones", {"Pauta (Meta Ads)": "218,935 · 89 %", "Orgánico": "26,732 · 11 %"})
PIEHOR = pie([("Mañana · 8 a 12", 35, "#C4B5FD"), ("Mediodía · 12 a 15", 6, "#DDD6FE"), ("Tarde · 15 a 18", 9, "#A78BFA"), ("Noche · 18 o más", 7, "#6D28D9")], "57", "publicaciones", {"Mañana · 8 a 12": "35 pub. · 3.9 %", "Mediodía · 12 a 15": "6 pub. · 3.5 %", "Tarde · 15 a 18": "9 pub. · 4.0 %", "Noche · 18 o más": "7 pub. · 5.4 %"})
GAUGES = gauge(112, "28", "Piezas (KR1)", "meta 25 · 112 %") + gauge(175, "7", "Leads (KR3)", "meta 4 en el mes · 175 %") + gauge(100, "3", "Reporte semanal (KR4)", "3 de 3 semanas") + gauge(105, "+5 %", "Engagement (KR2)", "interacciones contra octubre")


def _wk():
    out=[]
    for wk in ["2026-10-05","2026-10-12","2026-10-19","2026-10-26","2026-11-02","2026-11-09","2026-11-16","2026-11-23"]:
        a0=dt.date.fromisoformat(wk); b0=a0+dt.timedelta(6); A0,B0=a0.isoformat(),b0.isoformat()
        q=[p for p in base if A0<=p['fecha']<=B0]; aa=agg(q); sf=agg(sinfb(q))
        ks=sorted(d.FB_TOTAL); antes=[k for k in ks if k<A0]; dentro=[k for k in ks if A0<=k<=B0]
        fb=(d.FB_TOTAL[dentro[-1]]-d.FB_TOTAL[antes[-1]]) if dentro and antes else 0
        ig=sum(x[0]-x[1] for k,x in d.IG_DIA.items() if A0<=k<=B0)
        out.append(dict(imp=aa['imp'],it=aa['it'],t=sf['t'] or 0,seg=fb+ig))
    return out
WK=_wk()
def spark(vals,col="#C4B5FD"):
    W,H,pad=220,54,4; mn,mx=min(vals),max(vals); rng=(mx-mn) or 1
    pts=[(pad+i*(W-2*pad)/(len(vals)-1), H-pad-(v-mn)/rng*(H-2*pad)) for i,v in enumerate(vals)]
    dd=f"M{pts[0][0]:.1f},{pts[0][1]:.1f}"
    for i in range(len(pts)-1):
        p0=pts[i-1] if i else pts[i]; p1,p2=pts[i],pts[i+1]; p3=pts[i+2] if i+2<len(pts) else p2
        c1=(p1[0]+(p2[0]-p0[0])/6,p1[1]+(p2[1]-p0[1])/6); c2=(p2[0]-(p3[0]-p1[0])/6,p2[1]-(p3[1]-p1[1])/6)
        dd+=f" C{c1[0]:.1f},{c1[1]:.1f} {c2[0]:.1f},{c2[1]:.1f} {p2[0]:.1f},{p2[1]:.1f}"
    area=dd+f" L{W-pad},{H} L{pad},{H} Z"
    lx,ly=pts[-1]
    return f'<svg class="spk" viewBox="0 0 {W} {H}" preserveAspectRatio="none" aria-hidden="true"><defs><linearGradient id="sg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{col}" stop-opacity=".45"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></linearGradient></defs><path d="{area}" fill="url(#sg)"/><path d="{dd}" fill="none" stroke="{col}" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round" vector-effect="non-scaling-stroke"/><circle cx="{lx:.1f}" cy="{ly:.1f}" r="3.2" fill="#fff"/></svg>'
SPK={k:spark([w[k] for w in WK]) for k in ("imp","it","t","seg")}


def okrc(kr, que, val, meta_txt, pct, nota):
    w = min(pct, 100)
    return f'''<div class="okc2"><div class="okh"><span class="okkr">{kr}</span><span class="okok">✔ Cumplida</span></div><div class="okq">{que}</div><div class="okv">{val} <small>{meta_txt}</small></div><div class="okbar"><i style="width:{w}%"></i></div><div class="okn">{nota}</div></div>'''
OKRC = (okrc("KR1", "Piezas publicadas", "28", "de 25", 112, "22 orgánicas + 6 BOFU")
      + okrc("KR2", "Engagement", "+5 %", "interacciones", 100, '381 → 399 · <span class="ch up">▲ subió 18</span>')
      + okrc("KR3", "Leads de redes", "7", "de 4", 175, "Meta: 1 por semana"))

REGDON = donut([("Webinar 8 dic", 168, "#059669"), ("Universidad corporativa", 21, "#1E1B4B"), ("AI Course Builder", 17, "#4338CA"), ("TaaS", 10, "#818CF8")], "216", "registros")
# TAB 2 tabla meses
FOL = {"Facebook": {"2026-09": "+26", "2026-10": "+12", "2026-11": "+50*"}, "Instagram": {"2026-09": "n. d.", "2026-10": "+21", "2026-11": "+32*"}}
def mrow(r):
    cells = []
    for m in ["2026-09", "2026-10", "2026-11"]:
        a = agg([p for p in M[m] if p['red'] == r])
        cells.append(a)
    o, nn = cells[1], cells[2]
    fol = FOL.get(r, {})
    return f'''<tr><th scope="row"><span class="dot" style="background:{COL[r]}"></span>{r}</th>
    <td class="num">{fi(cells[0]["imp"])}</td><td class="num">{fi(o["imp"])}</td><td class="num hl">{fi(nn["imp"])} {delta(nn["imp"],o["imp"])}</td>
    <td class="num">{cells[0]["it"]}</td><td class="num">{o["it"]}</td><td class="num hl">{nn["it"]} {delta(nn["it"],o["it"])}</td>
    <td class="num">{fp(cells[0]["t"])}</td><td class="num">{fp(o["t"])}</td><td class="num hl">{fp(nn["t"])} {delta(nn["t"],o["t"],True)}</td>
    <td class="num">{o["com"]} → <b>{nn["com"]}</b></td><td class="num">{o["sh"]} → <b>{nn["sh"]}</b></td>
    <td class="num">{fol.get("2026-10","n. d.")} → <b>{fol.get("2026-11","n. d.")}</b></td></tr>'''
def trow(lab, X):
    s, o, nn = X["2026-09"], X["2026-10"], X["2026-11"]
    return f'''<tr class="tot"><th scope="row">{lab}</th><td class="num">{fi(s["imp"])}</td><td class="num">{fi(o["imp"])}</td><td class="num hl">{fi(nn["imp"])} {delta(nn["imp"],o["imp"])}</td>
    <td class="num">{s["it"]}</td><td class="num">{o["it"]}</td><td class="num hl">{nn["it"]} {delta(nn["it"],o["it"])}</td>
    <td class="num">{fp(s["t"])}</td><td class="num">{fp(o["t"])}</td><td class="num hl">{fp(nn["t"])} {delta(nn["t"],o["t"],True)}</td>
    <td class="num">{o["com"]} → <b>{nn["com"]}</b></td><td class="num">{o["sh"]} → <b>{nn["sh"]}</b></td><td class="num"></td></tr>'''
tab2 = "".join(mrow(r) for r in R) + trow("Total", A) + trow("Total sin Facebook", S)

# TAB 3 leads table
leads = [l for l in d.LEADS if l[0].startswith("2026-11") and l[7]]
lrows = "".join(f'<tr><td>L-{i+1:02d}</td><td>{int(l[0][8:])} nov</td><td><span class="dot" style="background:{COL[l[1]]}"></span>{l[1]} · {e(l[2])}</td><td>{e(l[3])}</td><td>{e(l[4])}</td><td>{e(l[5])}</td></tr>' for i, l in enumerate(leads))
contactos_nov = len([l for l in d.LEADS if l[0].startswith("2026-11")])

# TAB 6 fichas
def ficha(r):
    num = r['num']; cl = CL[num]
    redes = ""
    for red in R:
        for p in [p for p in r['q'] if p['red'] == red]:
            t = 100 * I(p) / p['imp'] if p['imp'] else None
            redes += f'<a class="rp" href="{e(p["url"])}" target="_blank" rel="noopener"><span><span class="dot" style="background:{COL[red]}"></span>{red} · {e(p["fmt"])}</span><span class="rpn">{fi(p["imp"])} impr. · {I(p)} int. · {fp(t)}</span></a>'
    sk = f' · Instagram: {SKIP[num]:.0f} % se salta en 3 s' if num in SKIP else ''
    return f'''<article class="ficha">{arte(num)}<header><span class="pnum">{num}</span><h4>{e(r["nom"])}</h4><span class="ftasa">{chip(r["b"]["t"])}<small>sin FB</small></span></header>
    <p class="hook">«{e(HOOK[num])}»</p>
    <p class="meta"><b>Gancho:</b> {e(cl[4])} · <b>Cierre:</b> {e(cl[5])}{sk}</p>
    <p class="meta"><b>{e(cl[0])}</b> · {e(cl[1])} · {e(cl[2])} · {e(cl[3])}</p>
    <div class="rps">{redes}</div>
    <p class="fr">{e(FRASE[num])}</p>
    <a class="drive" href="https://drive.google.com/drive/folders/{DRIVE[num]}" target="_blank" rel="noopener">Arte en Drive ↗</a></article>'''
fichas = "".join(ficha(r) for r in PZ)

# TAB 7 day/time
DN = ["lun", "mar", "mié", "jue", "vie", "sáb", "dom"]
def fr(h): return "8 a 12" if h < 12 else ("12 a 15" if h < 15 else ("15 a 18" if h < 18 else "18 o más"))
hq = [p for p in nv if p.get('hora')]
def grid(keyf, keys):
    out = ""
    for r in R:
        cells = ""
        for k in keys:
            q = [p for p in hq if p['red'] == r and keyf(p) == k]
            if not q: cells += '<td class="hm e">·</td>'; continue
            a = agg(q)
            val = a['imp'] / a['n'] if r in ("Facebook", "TikTok") else a['t']
            lab = fi(val) if r in ("Facebook", "TikTok") else fp(val)
            cls = "g" if (r in ("Facebook","TikTok") and val >= (450 if r=="TikTok" else 1000)) or (r not in ("Facebook","TikTok") and val >= (3.5 if r=="LinkedIn" else 7)) else ""
            cells += f'<td class="hm {cls}">{lab}<small>{a["n"]} pub.</small></td>'
        out += f'<tr><th scope="row"><span class="dot" style="background:{COL[r]}"></span>{r}<small>{"vistas promedio" if r in ("Facebook","TikTok") else "tasa"}</small></th>{cells}</tr>'
    return out
gd = grid(lambda p: DN[p['hora'].weekday()], DN)
gh = grid(lambda p: fr(p['hora'].hour), ["8 a 12", "12 a 15", "15 a 18", "18 o más"])

VARS = "".join([
 var_table(0, "Pilar", "Octubre (clasificación anterior): Experta en talento sostuvo 3.5 % sin Facebook; el patrón se mantiene y sube."),
 var_table(1, "Modo", "Octubre: Reflexiva 3.9 % y Educativa 2.6 % sin Facebook. Las dos suben en noviembre; Reflexiva sigue arriba."),
 var_table(2, "Tema (tipo de contenido)", "Evento, Institucional y Comercial son una sola pieza cada uno: muestra chica, leer como señal, no como regla."),
 var_table(3, "Funnel", "BOFU Ads aquí son P5, P21 y P31 en su versión orgánica; la pauta va aparte en la pestaña 3."),
 var_table(4, "Tipo de gancho", "Clasificación de Claude con el copy publicado (la hoja no tiene esta columna). Ojo: la pregunta gana en tasa por TikTok (P13), pero en reels de Instagram es el gancho que más se salta (80 % en 3 s, contra 70 % de la afirmación y 74 % del escenario)."),
 var_table(5, "Tipo de cierre (CTA)", "«Pregunta en comentarios» se usó en 7 piezas y trajo 0 comentarios. Los 4 comentarios fuera de Facebook vinieron de cierres con algo que llevarse: la plantilla de P22 (3) y el registro de P31 (1)."),
])

def kr6(red, metr, papel, real, meta, ver, cls, why):
    return f'<tr><td><span class="dot" style="background:{COL[red]}"></span>{red}<small>{papel}</small></td><td>{metr}</td><td class="num"><b>{real}</b></td><td class="num">{meta}</td><td><span class="ver {cls}">{ver}</span></td><td>{why}</td></tr>'
KR6 = "".join([
 kr6("LinkedIn","Impresiones promedio por post","Conversación","276","330","En riesgo","r","Octubre promediaba 454: con más posts, cada uno llega a menos gente."),
 kr6("LinkedIn","Compartidos","Conversación","14","16","En riesgo","a","Igual que octubre (14); 9 de ellos en un solo post (P31)."),
 kr6("LinkedIn","Comentarios","Conversación","2","4","Ajustar estrategia","r","La red de la conversación tuvo 2 comentarios en 15 posts."),
 kr6("Instagram","Tasa de interacción","Comunidad","6.9 %","6.5 %","Cumpliendo","g","La red que más reacciona; reels 7.2 %, carruseles 6.3 %."),
 kr6("Instagram","Impresiones promedio","Comunidad","82","100","En riesgo","a","Octubre: 154. El público fiel reacciona, pero llega a la mitad."),
 kr6("Facebook","Vistas de un reel típico (mediana)","Alcance","303","350","En riesgo","a","El total lo cargan 2 reels virales (P7 y P9); el reel típico no llegó."),
 kr6("Facebook","Seguidores netos","Alcance","+50","+15","Cumpliendo","g","Al 28 nov; casi todo en las semanas de los virales."),
 kr6("TikTok","Vistas promedio por video","Descubrimiento","337","400","En riesgo","a","Jueves y domingo promedian 515 y 506; lunes a miércoles, 103 a 191."),
])

CON = [
 ("Google Sheets · Planeación y Seguimiento", "Catálogo maestro: número y nombre de pieza, Módulo, Pilar, Modo, Tipo de contenido, Funnel, Formato y Formato publicado, Plataforma, Estado, fechas y horas programadas, link de cada red y carpeta de Drive de cada pieza (enlace en el nombre).",
  "No hay columnas de Tipo de gancho, Texto del gancho ni Tipo de cierre; el copy no está en la hoja (vive en la carpeta de Drive). «Tema» se toma de Tipo de contenido.",
  "Es la llave del cruce: el link de cada red en Seguimiento une la pieza con su publicación en Metricool y HubSpot."),
 ("Google Sheets · Registro de leads orgánicos", "Cada contacto de redes: fecha, red, origen (anuncio o mensaje directo), anuncio o pieza de origen, interés, estado, a quién se pasó y si dio teléfono o correo.",
  "9 contactos con «[PENDIENTE: link]» del anuncio de origen. No dice si hubo demo.",
  "Es lo único que conecta un mensaje de Facebook con la pieza o el anuncio que lo trajo."),
 ("Metricool (go_lapzo)", "Instagram, Facebook y TikTok por publicación: vistas, alcance, likes, comentarios, compartidos, guardados, seguidores ganados por post (Instagram), texto del post, fecha y hora, imagen. Reels de Instagram: tiempo promedio visto, retención y % que se salta en los primeros 3 segundos. Pauta por post (gasto, impresiones pagadas) si se promociona.",
  "LinkedIn no está conectado (y requiere plan de pago). Reels de Facebook sin comentarios ni compartidos. Historias de Facebook y algunas publicaciones no aparecen. Duración del reel de Instagram: vacía.",
  "El % que se salta en 3 s mide el gancho del reel; el texto del post da el gancho y el cierre para clasificarlos. «Pagado = 0» confirma que el orgánico no está inflado."),
 ("HubSpot · Social", "LinkedIn por post (impresiones, reacciones, comentarios, compartidos), texto completo, hora exacta de publicación; también ve Instagram, Facebook y TikTok.",
  "No da clics, seguidores ni formato (todo es «Post»).",
  "Completa lo que Metricool no tiene: comentarios y compartidos de reels de Facebook, historias, y la hora real de cada publicación."),
 ("HubSpot · CRM", "Contactos por fecha de creación y fuente original (Paid Social, Organic Social) con red y campaña (UTM), etapa del ciclo de vida, estado del lead, fecha y tiempo de primer contacto del responsable, tratos asociados.",
  "Todos los contactos de redes de noviembre están en «Oportunidad calificada» y «Lead Status» vacío: la etapa no refleja un avance real. Los registros del webinar entran con la campaña «suite-lanzamiento-q4».",
  "Da la velocidad de Ventas y si se contactó al lead; con la campaña (UTM) se une al anuncio de Meta Ads."),
 ("Meta Ads (Lernit - Lapzo)", "Por campaña, conjunto y anuncio: gasto, impresiones, alcance, clics, leads, costo por lead, CTR; métricas de video y desglose por día.",
  "No sabe qué pasó con el lead después del formulario. 216 leads en Meta contra 104 contactos de Paid Social en HubSpot.",
  "Separa lo pagado de lo orgánico y da el costo; HubSpot dice cuáles se atendieron."),
]
con_rows = "".join(f'<tr><th scope="row">{e(a)}</th><td>{e(b)}</td><td>{e(c)}</td><td>{e(dd)}</td></tr>' for a, b, c, dd in CON)

page = f'''<title>Reporte noviembre v2.0</title>
<meta name="claude:viewport-fit-sides" content="cover">
<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap" rel="stylesheet">
<style>
/* VOICE work: reporte ejecutivo de redes para el equipo de marketing
   IDEA el reporte mensual aprobado de Lapzo (violeta, colores por red) en 8 pestañas
   PICTURE en portada, las barras de interacciones por semana con y sin Facebook
   COLOUR blanco, tinta #1D1B2E, violeta #6E3FD8; verde y rojo solo para cambios
   TYPE Inter 800 títulos + Inter
   LAYOUT portada: KPI en fila y gráfica; pestañas en una barra que se desliza en el teléfono */
:root{{color-scheme:light dark;--bg:light-dark(#FFFFFF,#14121F);--card:light-dark(#FFFFFF,#1C1A2A);--soft:light-dark(#F6F4FB,#211E33);--ink:light-dark(#1D1B2E,#ECEAF5);--mut:light-dark(#5A5770,#A9A5C0);--line:light-dark(#E6E3F0,#332F48);--vio:light-dark(#6E3FD8,#A98BFF);--vios:light-dark(#EFE9FD,#2C2350);--gr:light-dark(#0B5E41,#5FD3A2);--grs:light-dark(#E3F6EE,#173328);--rd:light-dark(#9B1C14,#FF8A80);--rds:light-dark(#FDE8E6,#3A1C1A);--am:light-dark(#8A5A00,#F6C56B);--ams:light-dark(#FDF1DC,#3A2E15)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Inter,Arial,sans-serif;overflow-x:clip}}
.wrap{{max-width:1240px;margin:0 auto;padding-left:max(5vw,16px,env(safe-area-inset-left,0px));padding-right:max(5vw,16px,env(safe-area-inset-right,0px))}}
header.top{{padding-block:28px 8px}}
.tag{{display:inline-block;background:var(--vios);color:var(--vio);font-weight:700;font-size:13px;padding:3px 10px;border-radius:99px}}
h1{{font-size:clamp(30px,4.4vw,46px);line-height:1.05;letter-spacing:-.02em;margin:10px 0 6px;font-weight:800}}
.lede{{font-size:18px;max-width:62ch;margin:0 0 6px}}
.cut{{color:var(--mut);font-size:14px;margin:0}}
nav.tabs{{position:sticky;top:env(safe-area-inset-top,0px);z-index:5;background:var(--bg);border-bottom:1px solid var(--line);margin-top:18px}}
nav.tabs .in{{display:flex;gap:4px;overflow-x:auto;scrollbar-width:thin}}
nav.tabs a{{flex:none;padding:12px 12px;color:var(--mut);text-decoration:none;font-weight:600;font-size:14px;border-bottom:3px solid transparent;white-space:nowrap}}
nav.tabs a[aria-current=page]{{color:var(--vio);border-color:var(--vio)}}
nav.tabs a:hover{{color:var(--ink)}}
section.tab{{padding-block:28px 56px}}
h2{{font-size:clamp(24px,3vw,32px);line-height:1.1;letter-spacing:-.02em;margin:0 0 6px;font-weight:800}}
h2+p.sub{{color:var(--mut);margin:0 0 22px;max-width:70ch}}
h3{{font-size:18px;margin:0 0 12px}}
.grid{{display:grid;gap:16px}}
.g4{{grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr))}}
.g2{{grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr))}}
.g3{{grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr))}}
.card{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:18px 20px}}
.kpi{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:16px 18px}}
.kv{{font-size:clamp(30px,3.6vw,40px);font-weight:800;letter-spacing:-.02em;line-height:1.05;white-space:nowrap}}
.kl{{font-weight:600;margin:4px 0}}
.mas{{margin-top:10px;font-size:14px;border-top:1px solid var(--line);padding-top:8px}}
.mas summary{{cursor:pointer;color:var(--vio);font-weight:700;list-style:none}}
.mas summary::-webkit-details-marker{{display:none}}
.mas summary::after{{content:' ▾'}}
.mas[open] summary::after{{content:' ▴'}}
.mas ul{{margin:8px 0 0;padding-left:18px}}.mas li{{margin-bottom:6px}}
.kl{{font-size:16px;font-weight:700;margin:0 0 6px}}
.kt{{width:100%;border-collapse:collapse;font-size:14px}}
.kt th,.kt td{{padding:5px 4px;border-bottom:1px solid var(--line);text-align:left}}
.kt thead th{{color:var(--mut);font-weight:600;font-size:13px}}
.kt td.kn{{font-size:20px;font-weight:800;letter-spacing:-.01em}}
.kt tr.tot th,.kt tr.tot td.kn{{color:var(--vio)}}
.lect{{font-size:15px;margin:10px 0 0;font-weight:400;line-height:1.5}}
.segs{{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,2fr);gap:20px;background:var(--vios);border-radius:14px;padding:20px 22px;margin-bottom:12px}}
@media(max-width:700px){{.segs{{grid-template-columns:1fr}}}}
.segv{{font-size:clamp(44px,6vw,64px);font-weight:800;letter-spacing:-.03em;line-height:1;color:var(--vio)}}
.segp{{margin:6px 0 4px}}.segp .ch{{font-size:15px}}
.segg{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}}
.sp{{background:var(--card);border-radius:10px;padding:10px 12px;display:grid;grid-template-columns:auto 1fr;grid-template-areas:"n v" "d d";gap:2px 10px;align-items:center}}
.spn{{grid-area:n;font-weight:700;font-size:14px}}.spv{{grid-area:v;text-align:right;font-size:24px;font-weight:800;white-space:nowrap}}
@media(max-width:600px){{.spv{{font-size:19px}}.sp{{padding:9px 10px}}}}.spd{{grid-area:d;font-size:13px}}
.seg2{{margin-top:10px;font-size:15px}}.segv2{{font-size:26px;font-weight:800;color:var(--vio);letter-spacing:-.02em;margin-right:4px}}
.donut{{display:flex;align-items:center;gap:12px;flex-wrap:wrap}}.dlg{{display:grid;gap:4px;font-size:13px}}.dl b{{margin-left:6px}}
.dc{{font:800 17px Inter,Arial,sans-serif;fill:var(--ink)}}.ds{{font:500 10px Inter,Arial,sans-serif;fill:var(--mut)}}
.gauge{{text-align:center;min-width:130px;flex:1}}.gv{{font:800 20px Inter,Arial,sans-serif;fill:var(--ink)}}.gl{{font-weight:700;font-size:13px}}
.pb{{display:grid;grid-template-columns:minmax(0,1fr) 64px;gap:8px;align-items:center;margin-bottom:8px}}
.pbt{{position:relative;height:34px;border-radius:99px;background:var(--soft);overflow:hidden}}.pbt i{{position:absolute;inset:0 auto 0 0;background:color-mix(in srgb,var(--vio) 35%,transparent);border-radius:99px}}
.pbt span{{position:relative;line-height:34px;padding-left:14px;font-size:13px;font-weight:600}}
.pbv{{font-weight:800;font-size:16px;text-align:right}}.pbv small{{display:block;font-weight:400;font-size:11px;color:var(--mut)}}
section[data-id=portada] .card>h3{{display:inline-block;background:var(--vio);color:#fff;font-size:14px;padding:5px 14px;border-radius:99px;margin-bottom:14px}}
.chap{{display:flex;align-items:center;gap:10px;margin:34px 0 12px;font-size:20px;font-weight:800;letter-spacing:-.01em}}
.chn{{width:30px;height:30px;border-radius:50%;background:var(--ink);color:var(--bg);display:inline-flex;align-items:center;justify-content:center;font-size:15px}}
section[data-id=portada] .chap:first-of-type{{margin-top:8px}}
.supu summary{{cursor:pointer;font-weight:700;color:var(--mut);list-style:none}}.supu summary::-webkit-details-marker{{display:none}}

/* profundidad */
.segs{{background:radial-gradient(120% 140% at 100% 0%,#8B5CF6 0%,rgba(139,92,246,0) 55%),radial-gradient(90% 120% at 0% 100%,#3B1F8F 0%,rgba(59,31,143,0) 60%),linear-gradient(135deg,#24164F 0%,#4A2AA8 100%)!important;color:#fff;box-shadow:0 24px 48px -24px rgba(59,31,143,.65);position:relative;overflow:hidden}}
.segs::after{{content:"";position:absolute;right:-60px;bottom:-80px;width:260px;height:260px;border-radius:50%;border:40px solid rgba(255,255,255,.05);pointer-events:none}}
.segs .narr,.segs .narr b{{color:#fff}}.segs .segv{{color:#fff;text-shadow:0 6px 30px rgba(255,255,255,.25)}}.segs .segv2{{color:#D9C8FF}}
.segs .cs,.segs .cl{{color:rgba(255,255,255,.75)!important}}.segs .ch.up{{color:#7CF2C0}}.segs .seg2{{color:#fff}}
.segs .sp{{background:rgba(255,255,255,.09);border:1px solid rgba(255,255,255,.16);backdrop-filter:blur(4px);color:#fff}}
.segs .sp .muted,.segs .spd{{color:rgba(255,255,255,.8)}}.segs .spv{{color:#fff}}.segs .spv.muted{{color:rgba(255,255,255,.55)}}
.leadsn{{background:linear-gradient(180deg,var(--vios) 0%,var(--soft) 100%)!important;box-shadow:0 18px 40px -28px rgba(110,63,216,.55);border:1px solid color-mix(in srgb,var(--vio) 18%,transparent)}}
.leadsn .lrow>div{{background:var(--card);border-radius:12px;padding:12px 14px;box-shadow:0 1px 2px rgba(29,27,46,.06),0 8px 20px -14px rgba(29,27,46,.35)}}
section[data-id=portada] .card,section[data-id=portada] .kpi{{border-radius:16px;box-shadow:0 1px 2px rgba(29,27,46,.05),0 14px 34px -22px rgba(59,31,143,.45);border-color:color-mix(in srgb,var(--vio) 12%,var(--line))}}
section[data-id=portada] .kpi{{background:linear-gradient(180deg,color-mix(in srgb,var(--vio) 6%,var(--card)) 0%,var(--card) 60%)}}
section[data-id=portada] .card>h3{{background:linear-gradient(90deg,#4A2AA8,#8B5CF6)!important;box-shadow:0 6px 14px -6px rgba(110,63,216,.7)}}
.chn{{background:linear-gradient(135deg,#4A2AA8,#8B5CF6)!important;color:#fff!important;box-shadow:0 6px 14px -6px rgba(110,63,216,.8)}}
.chap{{border-bottom:1px solid var(--line);padding-bottom:10px}}
.vb i{{box-shadow:inset 0 -18px 24px -18px rgba(0,0,0,.25)}}
.fn{{box-shadow:inset 0 1px 0 rgba(255,255,255,.4)}}.fn:nth-child(3){{background:linear-gradient(135deg,#4A2AA8,#8B5CF6)!important}}
.gauge svg path:last-of-type{{filter:drop-shadow(0 4px 6px rgba(110,63,216,.45))}}
.okrs .gauge{{background:var(--card);border-radius:12px;padding:10px 6px;box-shadow:0 8px 20px -14px rgba(29,27,46,.35)}}
.segs.res{{display:block}}
.resh{{max-width:780px}}.rt{{margin:0 0 6px;font-size:clamp(24px,3vw,32px);font-weight:800;letter-spacing:-.02em;color:#fff}}.ri{{margin:0;color:rgba(255,255,255,.88);font-size:16px}}
.rsub{{margin:20px 0 10px;font-size:12px;font-weight:700;letter-spacing:.04em;text-transform:uppercase;color:#D9C8FF}}
.rkpis{{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(min(100%,200px),1fr))}}
.rk{{background:rgba(255,255,255,.09);border:1px solid rgba(255,255,255,.16);border-radius:14px;padding:14px 16px}}
.rkrow{{display:flex;align-items:baseline;gap:10px;flex-wrap:wrap;margin-top:4px}}.rkc{{font-size:14px;font-weight:700;color:#7CF2C0;white-space:nowrap}}
.spk{{display:block;width:100%;height:54px;margin:8px 0 6px}}
.rkv{{font-size:clamp(30px,3.4vw,40px);font-weight:800;letter-spacing:-.02em;line-height:1;color:#fff}}.rkl{{font-weight:600;font-size:14px;color:rgba(255,255,255,.85)}}.rks{{font-size:13px;color:rgba(255,255,255,.78)}}
.rbot{{display:grid;gap:20px;margin-top:8px;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);align-items:start}}
@media(max-width:760px){{.rbot{{grid-template-columns:1fr}}}}
.rtab{{width:100%;border-collapse:collapse;font-size:14px;color:#fff}}.rtab th{{text-align:left;font-size:12px;color:rgba(255,255,255,.7);font-weight:600;padding:6px 8px;border-bottom:1px solid rgba(255,255,255,.2)}}
.rtab td{{padding:8px;border-bottom:1px solid rgba(255,255,255,.12)}}.rtab .num{{text-align:right}}
.rfoot{{font-size:12px;color:rgba(255,255,255,.7);margin:8px 0 0}}
.rhall{{margin-top:20px;position:relative;z-index:1;background:rgba(255,255,255,.95);color:#1D1B2E;border-radius:14px;padding:4px 18px 16px;box-shadow:0 18px 36px -18px rgba(0,0,0,.5)}}.rhall .rsub{{color:#6E3FD8}}.rhall p{{margin:0;font-size:16px;line-height:1.5}}.rhall .hl1 b{{font-size:30px;letter-spacing:-.02em;margin-right:4px}}.rhall b{{color:#6E3FD8}}
.lflow{{display:flex;align-items:center;gap:14px;flex-wrap:wrap}}
.lf{{background:var(--card);border-radius:12px;padding:12px 16px;box-shadow:0 8px 20px -14px rgba(29,27,46,.35);flex:1;min-width:180px}}
.lfv{{font-size:34px;font-weight:800;letter-spacing:-.02em;line-height:1;color:var(--vio)}}.lfl{{font-weight:700;font-size:13px;color:var(--mut);margin-bottom:4px}}.lfs{{font-size:12px;color:var(--mut);margin-top:2px}}
.lfa{{font-size:26px;color:var(--vio);font-weight:800}}
.lnote{{margin:12px 0 0;font-size:14px;color:var(--rd);line-height:1.6;background:var(--rds);border-radius:10px;padding:10px 14px}}
.lsql{{margin:8px 0 14px;font-size:14px}}.lsql span{{color:var(--mut);font-size:12px}}
.meta{{margin:14px 0;border-radius:18px;padding:18px 20px;background:linear-gradient(135deg,rgba(186,230,253,.55),rgba(165,180,252,.35));border:1px solid rgba(255,255,255,.7);box-shadow:inset 0 1px 0 rgba(255,255,255,.8),0 18px 40px -24px rgba(14,116,144,.55);backdrop-filter:blur(10px);-webkit-backdrop-filter:blur(10px)}}
:root[data-theme=dark] .meta{{background:linear-gradient(135deg,rgba(14,116,144,.35),rgba(67,56,202,.25));border-color:rgba(255,255,255,.12)}}
@media(prefers-color-scheme:dark){{:root:not([data-theme=light]) .meta{{background:linear-gradient(135deg,rgba(14,116,144,.35),rgba(67,56,202,.25));border-color:rgba(255,255,255,.12)}}}}
.mh{{font-weight:800;font-size:15px;color:light-dark(#0C4A6E,#BAE6FD);margin-bottom:10px}}
.mtop,.msplit{{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr))}}
.mk{{background:rgba(255,255,255,.55);border:1px solid rgba(255,255,255,.75);border-radius:14px;padding:12px 14px}}
:root[data-theme=dark] .mk{{background:rgba(255,255,255,.06);border-color:rgba(255,255,255,.12)}}
.ml{{font-size:12px;font-weight:700;color:light-dark(#0E7490,#7DD3FC);text-transform:uppercase;letter-spacing:.03em}}
.mv{{font-size:32px;font-weight:800;letter-spacing:-.02em;line-height:1.1;color:var(--ink)}}.mv small{{font-size:13px;font-weight:600;color:var(--mut)}}
.ms{{font-size:13px;color:var(--mut)}}.mdet{{font-size:12px;margin-top:6px;opacity:.85}}
.mc{{border-radius:14px;padding:12px 14px}}.mct{{font-weight:700;font-size:14px}}
.mc.strong{{background:linear-gradient(135deg,#0369A1,#1D4ED8);color:#fff;box-shadow:0 12px 26px -14px rgba(29,78,216,.8)}}.mc.strong .mv,.mc.strong small,.mc.strong .ms{{color:#fff}}.mc.strong .ms{{opacity:.85}}
.mc.light{{background:rgba(255,255,255,.7);border:1px solid rgba(186,230,253,.9)}}.mc.light .mv{{color:#0369A1}}
:root[data-theme=dark] .mc.light{{background:rgba(255,255,255,.08);border-color:rgba(125,211,252,.3)}}
.mbar{{display:flex;height:10px;border-radius:99px;overflow:hidden;margin-top:12px;gap:2px}}.mbar i:first-child{{background:#1D4ED8}}.mbar i:last-child{{background:#7DD3FC}}
.lmini{{background:var(--card);border-radius:12px;padding:10px 14px;margin:14px 0 16px;box-shadow:0 8px 20px -14px rgba(29,27,46,.35)}}
.lmt{{font-size:12px;font-weight:700;color:var(--vio);text-transform:uppercase;letter-spacing:.03em}}
.lmrow{{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 10px;font-size:14px;margin-top:4px}}.lmrow b{{font-size:20px;color:var(--vio)}}.lmrow small{{color:var(--mut);font-size:12px}}.lmrow .lfa{{font-size:16px}}.lsep{{color:var(--mut)}}
.lmw{{font-size:13px;color:var(--rd);margin-top:8px;border-left:3px solid var(--rd);padding-left:10px;line-height:1.6}}
.okgrid{{display:grid;gap:10px;grid-template-columns:repeat(3,minmax(0,1fr));width:100%}}
@media(max-width:700px){{.okgrid{{grid-template-columns:1fr}}}}
.okc2{{background:var(--card);border-radius:12px;padding:10px 12px;box-shadow:0 8px 20px -14px rgba(29,27,46,.35)}}
.okh{{display:flex;justify-content:space-between;align-items:center}}.okkr{{font-size:11px;font-weight:800;color:#fff;background:var(--vio);border-radius:99px;padding:2px 8px}}
.okok{{font-size:12px;font-weight:700;color:var(--gr);background:var(--grs);border-radius:99px;padding:2px 8px}}
.okq{{font-weight:700;font-size:13px;margin-top:6px}}.okv{{font-size:24px;font-weight:800;letter-spacing:-.02em;line-height:1.1}}.okv small{{font-size:13px;font-weight:600;color:var(--mut)}}
.okbar{{height:6px;background:var(--soft);border-radius:99px;overflow:hidden;margin:6px 0 4px}}.okbar i{{display:block;height:100%;background:linear-gradient(90deg,#4A2AA8,#8B5CF6)}}
.okn{{font-size:12px;color:var(--mut)}}
.okwide{{grid-column:1/-1}}.okwide .kt td.kn{{font-size:18px}}
.kdef{{margin:10px 0 0;font-size:13px;color:var(--mut);background:var(--soft);border-radius:8px;padding:8px 10px}}
.alrt{{display:flex;gap:14px;align-items:center;margin:0 0 12px;background:linear-gradient(135deg,var(--rds),color-mix(in srgb,var(--rds) 60%,var(--card)));border:1px solid color-mix(in srgb,var(--rd) 25%,transparent);border-radius:14px;padding:12px 16px}}
.alri{{flex:none;width:38px;height:38px;border-radius:50%;background:var(--rd);color:#fff;font:800 20px Inter,Arial,sans-serif;display:flex;align-items:center;justify-content:center}}
.alrt1{{font-size:12px;font-weight:700;color:var(--rd);text-transform:uppercase;letter-spacing:.03em}}
.alrv{{font-size:26px;font-weight:800;color:var(--rd);line-height:1.1;letter-spacing:-.02em}}.alrv small{{font-size:14px;font-weight:600}}
.alrs{{font-size:13px;color:var(--ink)}}
.mhead{{font-size:clamp(22px,2.8vw,32px);font-weight:800;letter-spacing:-.02em;line-height:1.15;margin:2px 0 14px;color:var(--ink)}}
.mnums{{display:grid;gap:10px;grid-template-columns:repeat(auto-fit,minmax(min(100%,200px),1fr));margin:6px 0 12px}}.mnums>div{{background:rgba(255,255,255,.85);border:1px solid #BAE6FD;border-radius:14px;padding:12px 16px;box-shadow:0 10px 22px -16px rgba(3,105,161,.6)}}.mbig{{color:#0369A1;font-size:clamp(30px,3.6vw,44px);font-weight:800;letter-spacing:-.03em;line-height:1}}.mlab{{font-size:14px;color:var(--mut);margin-top:4px}}
.flow{{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));margin-top:14px;counter-reset:f}}
.fstep{{position:relative;background:var(--vios);border-radius:14px;padding:12px 14px 12px}}.fstep .ch4{{margin:0 0 10px 30px;min-height:22px;display:flex;align-items:center;color:var(--ink,inherit);text-transform:none;letter-spacing:0;font-size:14px}}
.fsn{{position:absolute;left:12px;top:12px;width:22px;height:22px;border-radius:50%;background:var(--vio);color:#fff;font-size:12px;font-weight:800;display:grid;place-items:center}}
.fstep:not(:last-child)::after{{content:"→";position:absolute;right:-11px;top:50%;transform:translateY(-50%);width:20px;height:20px;border-radius:50%;background:var(--card);border:1px solid var(--line);color:var(--vio);font-size:12px;font-weight:800;display:grid;place-items:center;z-index:1}}
.fstep .cb{{grid-template-columns:minmax(0,1fr) 56px 42px}}.fstep .cbt{{background:rgba(255,255,255,.7)}}.fstep .c5n{{margin-top:6px}}
.pstk{{display:flex;gap:2px;border-radius:8px;overflow:hidden;height:58px}}.pstk>div{{min-width:44px;padding:6px 8px;display:flex;flex-direction:column;justify-content:center;color:#1D1B2E;overflow:hidden}}.pstk>div.dk{{color:#fff}}.pstk b{{font-size:18px;line-height:1}}.pstk span{{font-size:11px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.tgrid{{display:grid;gap:0 28px;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr))}}
@media(max-width:600px){{.fstep:not(:last-child)::after{{content:"↓";right:50%;top:auto;bottom:-15px;transform:translateX(50%)}}}}
.tpend{{align-self:center;margin-left:14px;padding-left:14px;border-left:1px solid var(--line);font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.05em;color:var(--mut);white-space:nowrap}}a.tp{{opacity:.55;font-size:.9em}}a.tp:hover,a.tp[aria-current],a.tp.on{{opacity:1}}
.cfb{{display:block;font-size:10.5px;font-weight:500;color:var(--mut);white-space:nowrap}}.fstep .cb{{grid-template-columns:minmax(0,1fr) 48px 66px}}
.flow .fstep .ch4{{min-height:44px;align-items:flex-start}}.flow .fsn{{top:14px}}
.flow .fstep{{background:var(--card);border:1px solid var(--line);border-top:4px solid var(--vio);box-shadow:0 12px 28px -22px rgba(76,29,149,.55);padding:14px 16px 14px}}
.flow .fstep:nth-child(1){{border-top-color:#A98BFF}}.flow .fstep:nth-child(2){{border-top-color:#8B5CF6}}.flow .fstep:nth-child(3){{border-top-color:#5B21B6}}
.shero{{display:flex;align-items:center;gap:12px;background:linear-gradient(135deg,var(--vios),color-mix(in srgb,var(--vio) 14%,var(--card)));border-radius:12px;padding:10px 12px;margin-bottom:12px}}
.shv{{font-size:34px;font-weight:800;letter-spacing:-.03em;line-height:1;color:var(--vio);white-space:nowrap}}.shv small{{font-size:16px;font-weight:700;opacity:.7}}
.shn{{font-size:15px;font-weight:800;line-height:1.2}}.shs{{font-size:12px;color:var(--mut)}}
.pstk2{{display:flex;gap:3px;height:12px;border-radius:6px;overflow:hidden;margin:2px 0 10px}}.pstk2 i{{display:block}}
.plg{{display:grid;grid-template-columns:12px minmax(0,1fr) auto 44px;align-items:center;gap:8px;font-size:13px;padding:3px 0}}.plg b{{font-variant-numeric:tabular-nums}}.pd{{width:10px;height:10px;border-radius:3px}}.pp{{text-align:right;color:var(--mut);font-size:12px}}
.flow .fstep .cbt{{background:var(--line)}}.flow .fstep .c5n{{margin-top:8px;padding-top:8px;border-top:1px dashed var(--line)}}
.tpills{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}}@media(max-width:700px){{.tpills{{grid-template-columns:repeat(2,minmax(0,1fr))}}}}.tpill{{display:flex;justify-content:center;white-space:nowrap;align-items:baseline;gap:6px;padding:7px 12px;border-radius:999px;font-size:13px;background:color-mix(in srgb,var(--vio) calc(var(--a)*100%),var(--card));border:1px solid color-mix(in srgb,var(--vio) 20%,transparent)}}.tpill b{{font-variant-numeric:tabular-nums}}.tpill small{{font-size:11px;color:var(--mut)}}.tpill.tbest{{background:var(--vio);color:#fff;border-color:var(--vio)}}.tpill.tbest small{{color:rgba(255,255,255,.75)}}
.pies{{display:grid;gap:12px;grid-template-columns:repeat(3,minmax(0,1fr))}}@media(max-width:900px){{.pies{{grid-template-columns:minmax(0,1fr)}}}}
.pcard{{background:var(--card);border:1px solid var(--line);border-radius:14px;padding:14px 16px;display:flex;flex-direction:column}}.pcard .ch4{{min-height:34px}}.pcard .c5n{{margin-top:auto;padding-top:10px}}
.pie{{display:flex;flex-direction:column;align-items:center;gap:8px}}.ptot{{align-self:flex-start;font-size:13px;color:var(--mut)}}.ptot b{{font-size:22px;color:var(--ink,inherit);font-weight:800;margin-right:2px}}
.pie svg{{filter:drop-shadow(0 8px 14px rgba(76,29,149,.18))}}.pl{{font-size:11.5px;font-weight:800;fill:#fff}}.pld{{fill:#1D1B2E}}
.ps{{cursor:pointer;transition:transform .18s ease,opacity .18s;transform-box:view-box}}.ps:focus{{outline:none}}.pie.act .ps{{opacity:.45}}.pie.act .ps.on{{opacity:1;transform:translate(var(--dx),var(--dy)) scale(1.04);transform-origin:80px 80px}}.pgl{{border-radius:8px;padding:3px 6px;margin:0 -6px;cursor:pointer;transition:background .15s}}.pie.act .pgl{{opacity:.5}}.pie.act .pgl.on{{opacity:1;background:var(--vios)}}.ptot.hi b{{color:var(--vio)}}
.pleg{{align-self:stretch;display:grid;gap:4px}}.pgl{{display:grid;grid-template-columns:12px minmax(0,1fr) auto;gap:8px;align-items:center;font-size:13px}}.pgl b{{font-variant-numeric:tabular-nums;white-space:nowrap}}
.c5 h3{{margin-bottom:4px}}.c5n{{font-size:12.5px;color:var(--mut);margin:0}}
.gwin{{display:grid;gap:8px;grid-template-columns:repeat(auto-fit,minmax(min(100%,150px),1fr));margin:14px 0 18px}}
.gw{{display:flex;flex-direction:column;gap:1px;padding:10px 12px;border-radius:12px;background:var(--vios);border:1px solid color-mix(in srgb,var(--vio) 18%,transparent)}}
.gwk{{font-size:11px;font-weight:700;text-transform:uppercase;letter-spacing:.06em;color:var(--vio)}}.gwv{{font-size:15px;font-weight:800;line-height:1.2}}.gws{{font-size:12px;color:var(--mut)}}
.c5g{{display:grid;gap:10px 28px;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr))}}
.ch4{{margin:0 0 6px;font-size:13px;font-weight:700;color:var(--mut);text-transform:uppercase;letter-spacing:.04em}}
.cb{{display:grid;grid-template-columns:minmax(0,1fr) 70px 42px;align-items:center;gap:8px;padding:3px 0;font-size:13px}}
.cbl{{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}.cbl small{{color:var(--mut);margin-left:5px;font-size:11px}}
.cbt{{height:6px;border-radius:3px;background:var(--line);overflow:hidden}}.cbt i{{display:block;height:100%;border-radius:3px;background:#C4BFD6}}
.cbv{{text-align:right;font-weight:700;font-variant-numeric:tabular-nums}}.cbest .cbl{{color:var(--vio);font-weight:700}}.cbest .cbt i{{background:var(--vio)}}
.c5sep{{height:1px;background:var(--line);margin:18px 0 14px}}
.c5h{{display:flex;flex-wrap:wrap;align-items:baseline;gap:4px 14px;margin-bottom:8px}}.c5h .ch4{{margin:0}}
.fstrip{{display:flex;gap:3px;border-radius:10px;overflow:hidden}}.fsg{{padding:8px 12px;font-size:13px;background:var(--vios);white-space:nowrap}}.fsg b{{font-size:18px}}.fsg small{{display:block;font-size:11px;opacity:.8}}
.fsg:nth-child(2){{background:color-mix(in srgb,var(--vio) 25%,var(--card))}}.fsg:nth-child(3){{background:linear-gradient(135deg,#4A2AA8,#8B5CF6);color:#fff}}
.c5d{{margin-top:6px;font-size:12.5px;color:var(--mut)}}.c5d summary{{cursor:pointer;color:var(--vio);font-weight:600}}.c5d div{{margin-top:3px}}
.c5g3 .donut svg{{width:110px;height:110px}}.c5g3 .pb{{margin-bottom:6px}}.c5g3 .c5n{{margin-top:8px}}
@media(max-width:600px){{.fstrip{{flex-direction:column}}.fsg{{flex:none!important}}}}
.mcpr{{background:#fff;border:2px solid #0369A1;border-radius:16px;padding:14px 18px;margin-bottom:12px;box-shadow:0 14px 30px -18px rgba(3,105,161,.7)}}.mcg{{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr));margin-top:8px}}.mc1,.mc2{{border-radius:12px;padding:12px 16px}}.mc1{{background:linear-gradient(135deg,#1E1B4B,#4338CA);color:#fff}}.mc2{{background:linear-gradient(135deg,#047857,#10B981);color:#fff}}.mct{{font-size:13px;font-weight:700;text-transform:uppercase;letter-spacing:.06em;opacity:.85}}.mcb{{font-size:clamp(40px,5vw,60px);font-weight:800;letter-spacing:-.03em;line-height:1.05}}.mcs{{font-size:13px;opacity:.9;margin-top:2px}}.mcn{{font-size:13px;color:var(--mut);margin:10px 0 0}}
.mdon{{background:rgba(255,255,255,.75);border:1px solid #BAE6FD;border-radius:14px;padding:12px 16px;margin-bottom:12px}}.mdon .donut{{gap:24px;margin-top:6px}}.mdon .dlg{{font-size:14px}}
.msb{{display:flex;border-radius:10px;overflow:hidden;font-size:14px;color:#fff;min-height:40px}}
.msb>div{{display:flex;align-items:center;justify-content:space-between;gap:8px;padding:8px 14px;min-width:0}}.msb span{{white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}.msb b{{font-size:16px}}
.msbd{{background:#1E1B4B;min-width:260px!important}}.msb b{{white-space:nowrap}}.msbg{{background:#059669}}
.msbc{{display:grid;grid-template-columns:1fr 1fr;gap:16px;font-size:12px;color:var(--mut);margin-top:6px}}.msbc span:last-child{{text-align:right}}
@media(max-width:700px){{.msb{{flex-direction:column}}.msbc{{grid-template-columns:1fr}}.msbc span:last-child{{text-align:left}}}}
.cmp{{display:grid;gap:8px}}
.cr{{display:grid;grid-template-columns:minmax(0,170px) minmax(0,1fr) 150px;gap:14px;align-items:center;background:rgba(255,255,255,.75);border:1px solid #BAE6FD;border-radius:12px;padding:10px 14px}}
.cr.w{{border-color:#6EE7B7;background:rgba(236,253,245,.85)}}
.crn b{{display:block;font-size:14px}}.crn small{{font-size:11px;color:var(--mut);text-transform:uppercase;letter-spacing:.04em;font-weight:700}}
.crb{{display:grid;gap:5px}}.crl{{display:grid;grid-template-columns:62px minmax(0,1fr) 108px;gap:8px;align-items:center;font-size:12px}}.crl span{{color:var(--mut)}}.crl em{{font-style:normal;font-weight:600;white-space:nowrap}}
.crt{{height:10px;border-radius:99px;background:rgba(15,23,42,.06);overflow:hidden}}.crt i{{display:block;height:100%;border-radius:99px}}.crt i.g{{background:#94A3B8}}.cr.p .crt i.r{{background:#1E1B4B}}.cr.w .crt i.r{{background:#059669}}
.crc{{text-align:right}}.crc b{{display:block;font-size:22px;font-weight:800;letter-spacing:-.02em;line-height:1.1}}.cr.p .crc b{{color:#1E1B4B}}.cr.w .crc b{{color:#047857}}.crc small{{display:block;font-size:11px;color:var(--mut)}}.crc .c7{{margin-top:2px}}
@media(max-width:700px){{.cr{{grid-template-columns:1fr}}.crc{{text-align:left}}}}
.mpair{{display:grid;gap:10px;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr))}}
.mp{{border-radius:14px;padding:14px 18px;color:#fff}}.mp.dark{{background:linear-gradient(135deg,#0F172A,#1E1B4B);box-shadow:0 12px 26px -14px rgba(15,23,42,.8)}}.mp.green{{background:linear-gradient(135deg,#047857,#059669);box-shadow:0 12px 26px -14px rgba(4,120,87,.8)}}
.mpv{{font-size:clamp(24px,2.8vw,34px);font-weight:800;letter-spacing:-.02em;line-height:1.1}}.mps{{font-size:15px;margin-top:4px}}.mpd{{font-size:12px;opacity:.8;margin-top:6px}}
.mwarn{{margin-top:12px;display:flex;align-items:center;gap:10px;background:#FEF2F2;border:1px solid #FCA5A5;border-left:5px solid #DC2626;border-radius:10px;padding:8px 12px;font-size:13.5px;font-weight:600;color:#991B1B}}.mwarn .wi{{flex:none;display:grid;place-items:center;width:22px;height:22px;border-radius:50%;background:#DC2626;color:#fff;font-size:13px;font-weight:800}}.mwarn b{{color:#DC2626;font-size:15px;font-weight:800}}.fnote{{font-size:12px;color:var(--mut);margin:10px 0 0}}
.leadsn .ch,.kpi .ch,.rchart .ch,.vch .ch,.okc2 .ch,.t .ch{{font-weight:800}}
.leadsn .ch.up,.kpi .ch.up,.rchart .ch.up,.okc2 .ch.up,.t .ch.up{{color:#047857;background:#D1FAE5;border-radius:99px;padding:1px 7px}}
.leadsn .ch.down,.kpi .ch.down,.rchart .ch.down,.okc2 .ch.down,.t .ch.down{{color:#B91C1C;background:#FEE2E2;border-radius:99px;padding:1px 7px}}
:root[data-theme=dark] .ch.up{{color:#34D399}}:root[data-theme=dark] .ch.down{{color:#F87171}}
.narr{{margin:0;font-size:17px;line-height:1.35}}.big2{{font-size:22px;color:var(--vio)}}
.leadsn{{background:var(--soft);border-radius:14px;padding:16px 20px}}
.lrow{{display:grid;gap:14px;grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr));margin:12px 0}}
.okrs{{display:flex;flex-wrap:wrap;align-items:center;gap:10px}}
.okc{{font-size:12px;color:var(--mut);background:var(--card);border:1px solid var(--line);border-radius:99px;padding:3px 10px}}.okc b{{color:var(--ink)}}
.cierre{{display:grid;gap:12px;grid-template-columns:repeat(auto-fit,minmax(min(100%,220px),1fr));background:var(--soft);border-radius:14px;padding:16px 18px}}
.cl{{font-size:13px;font-weight:600;color:var(--mut)}}
.cv{{font-size:26px;font-weight:800;letter-spacing:-.02em;line-height:1.15;white-space:nowrap}}.cv small{{font-size:14px;font-weight:600;color:var(--mut)}}
.cs{{font-size:13px;color:var(--mut)}}.ok{{color:var(--gr);font-size:20px}}
.lgrid{{display:grid;gap:14px;grid-template-columns:repeat(auto-fit,minmax(min(100%,200px),1fr))}}
.vh{{margin:0 0 8px;font-size:16px;font-weight:700}}
.hb{{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr) 52px;gap:8px;align-items:center;padding:5px 0}}
.hbl{{font-size:14px;font-weight:600;line-height:1.2}}.hbl small{{display:block;font-weight:400;color:var(--mut);font-size:12px}}
.hbt{{height:10px;background:var(--soft);border-radius:5px;overflow:hidden}}.hbt i{{display:block;height:100%;background:light-dark(#B9B5CC,#5A5672)}}
.hb.hbest .hbt i{{background:var(--vio)}}.hb.hbest .hbl{{color:var(--vio)}}
.hbv{{text-align:right;font-weight:700;font-size:14px;font-variant-numeric:tabular-nums;white-space:nowrap}}
.fnbar{{display:flex;gap:4px;border-radius:10px;overflow:hidden}}
.fn{{min-width:96px;padding:12px;background:var(--vios)}}.fn:nth-child(2){{background:color-mix(in srgb,var(--vio) 25%,var(--card))}}.fn:nth-child(3){{background:var(--vio);color:#fff}}
.fnwrap{{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,1.2fr);gap:14px}}
@media(max-width:700px){{.fnwrap{{grid-template-columns:1fr}}}}
.fnad{{border:2px dashed var(--vio);border-radius:10px;padding:10px 12px;height:calc(100% - 26px)}}
.fnp{{font-size:12px;margin-top:6px;opacity:.85}}
.fnn{{font-size:26px;font-weight:800;line-height:1}}.fnl{{font-weight:700;font-size:14px;margin-top:4px}}.fns{{font-size:12px;opacity:.85}}
@media(max-width:600px){{.fnbar{{flex-direction:column}}.fn{{flex:none!important}}}}
.ks{{color:var(--mut);font-size:13px;margin-top:4px}}
.ch{{font-size:13px;font-weight:600;white-space:nowrap}}.ch.up{{color:var(--gr)}}.ch.down{{color:var(--rd)}}.ch.eq{{color:var(--mut)}}
.tchip{{display:inline-block;padding:1px 8px;border-radius:99px;font-weight:700;font-size:13px;white-space:nowrap;background:var(--soft);color:var(--mut)}}
.tchip.g{{background:var(--grs);color:var(--gr)}}.tchip.r{{background:var(--rds);color:var(--rd)}}
.weeks{{display:flex;align-items:flex-end;gap:8px;height:210px;padding-top:22px}}
.wcol{{flex:1;display:flex;flex-direction:column;align-items:center;height:100%;justify-content:flex-end}}
.wbar{{width:100%;max-width:46px;background:color-mix(in srgb,var(--vio) 35%,transparent);border-radius:6px 6px 0 0;position:relative;display:flex;align-items:flex-end;overflow:hidden}}
.wbar i{{display:block;width:100%;background:color-mix(in srgb,var(--vio) 55%,transparent)}}
.wcol.cur .wbar{{background:color-mix(in srgb,var(--vio) 45%,transparent)}}.wcol.cur .wbar i{{background:var(--vio)}}
[hidden]{{display:none!important}}
.weeks.sm{{height:150px}}
.wsub{{margin:14px 0 0;font-weight:600;font-size:14px;color:var(--mut)}}
.rgrid{{display:grid;gap:28px;grid-template-columns:repeat(auto-fit,minmax(min(100%,300px),1fr))}}
.vchart{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px;border-bottom:1px solid var(--line);padding-bottom:8px}}
.vbars{{height:170px;display:flex;align-items:flex-end;justify-content:center;gap:3px;border-bottom:1px solid var(--line)}}
.vb{{flex:0 1 34px;min-width:0;height:100%;display:flex;flex-direction:column;justify-content:flex-end;align-items:center}}
.vb i{{display:block;width:100%;border-radius:4px 4px 0 0}}
.vb span{{font-size:10px;letter-spacing:-.03em;font-weight:700;white-space:nowrap;margin-bottom:3px;font-variant-numeric:tabular-nums}}
.vb.old i{{background:light-dark(#B9B5CC,#5A5672)}}.vb.sep i{{background:light-dark(#E6E3F0,#332F48)}}.vb.sep span{{font-weight:400;color:var(--mut)}}.vb.old span{{font-weight:400;color:var(--mut)}}
.vlab{{text-align:center;font-size:13px;font-weight:600;margin-top:6px}}
@media(max-width:600px){{.vb.sep span{{visibility:hidden}}.vb span{{font-size:9.5px}}}}
.vsub{{text-align:center;font-size:11px;color:var(--mut)}}
.vch{{text-align:center;font-size:12px;margin-top:2px}}.vch .ch{{font-size:12px}}
@media(max-width:600px){{.rrow{{grid-template-columns:74px minmax(0,1fr) 66px;gap:6px}}.rb small{{display:block;font-size:11px;margin-top:-2px}}.rb.old small{{display:none}}.rb{{flex-wrap:wrap;column-gap:6px}}}}
.rchart h4{{margin:0 0 8px;font-size:16px}}
.rrow{{display:grid;grid-template-columns:88px minmax(0,1fr) 78px;gap:8px;align-items:center;padding:7px 0;border-bottom:1px solid var(--line)}}
.rlab{{font-size:14px;font-weight:600;white-space:nowrap}}
.rbars{{display:grid;gap:3px}}
.rb{{display:flex;align-items:center;gap:6px;white-space:nowrap;font-size:13px;font-variant-numeric:tabular-nums}}
.rb span{{white-space:nowrap}}
.rb i{{display:block;height:12px;border-radius:3px;min-width:2px}}
.rb span{{font-weight:700}}
.rb.old i{{background:var(--line);height:8px}}.rb.old span{{font-weight:400;color:var(--mut)}}
.rch{{text-align:right}}
.rb small{{font-weight:400;color:var(--mut);font-size:12px}}
.tog{{display:inline-flex;border:1px solid var(--line);border-radius:99px;padding:3px;margin-top:4px}}
.tog button{{font:600 14px Inter,Arial,sans-serif;border:0;background:transparent;color:var(--mut);padding:6px 14px;border-radius:99px;cursor:pointer;min-height:36px}}
.tog button[aria-pressed=true]{{background:var(--vio);color:#fff}}
.wbar{{background:var(--vio)!important}}.wcol:not(.cur) .wbar{{opacity:.45}}
.wtab{{margin-top:12px;font-size:13px}}.wtab th,.wtab td{{padding:5px 4px}}
.wval{{font-size:13px;font-weight:700;margin-bottom:4px}}.wlab{{font-size:13px;color:var(--mut);margin-top:6px;white-space:nowrap}}
.legend{{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:13px;color:var(--mut);margin-top:10px}}
.sw{{display:inline-block;width:12px;height:12px;border-radius:3px;vertical-align:-1px;margin-right:6px}}
.share{{display:flex;height:22px;border-radius:6px;overflow:hidden;margin:10px 0}}
.dot{{display:inline-block;width:9px;height:9px;border-radius:50%;margin-right:7px;vertical-align:1px}}
ol.concl{{margin:0;padding-left:22px}}ol.concl li{{margin-bottom:10px}}
.own{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,230px),1fr));gap:12px}}
.own div{{border-left:3px solid var(--vio);padding:4px 0 4px 12px}}.own b{{display:block;color:var(--vio);font-size:14px}}
.scroll{{overflow-x:auto}}
table.t{{width:100%;border-collapse:collapse;font-size:14px}}
.t th,.t td{{padding:9px 8px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}}
.t thead th{{color:var(--mut);font-weight:600;font-size:13px}}
.t th small,.t td small{{display:block;color:var(--mut);font-size:13px;font-weight:400}}
.num{{text-align:right!important;font-variant-numeric:tabular-nums;white-space:nowrap}}
.hl{{background:var(--vios)}}
tr.tot th,tr.tot td{{font-weight:700}}
.muted{{color:var(--mut)}}
.barcell{{width:22%;min-width:90px}}.bar{{height:10px;background:var(--soft);border-radius:5px;overflow:hidden;margin-top:5px}}.bar i{{display:block;height:100%;background:var(--vio)}}
.note{{color:var(--mut);font-size:14px;margin:10px 0 0}}
.funnel{{display:grid;gap:8px}}
.fs{{display:grid;grid-template-columns:minmax(0,1fr) 72px;gap:10px;align-items:center}}
.fs .fb{{background:var(--vio);color:#fff;border-radius:8px;padding:9px 12px;font-weight:600;font-size:14px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}}
.fs .fp{{font-size:13px;color:var(--mut);text-align:right}}
.alert{{background:var(--rds);color:var(--rd);border-radius:10px;padding:10px 14px;margin-top:10px;font-size:14px}}
.ver{{display:inline-block;padding:2px 10px;border-radius:99px;font-weight:700;font-size:13px;white-space:nowrap}}
.ver.g{{background:var(--grs);color:var(--gr)}}.ver.a{{background:var(--ams);color:var(--am)}}.ver.r{{background:var(--rds);color:var(--rd)}}
.fichas{{display:grid;gap:14px;grid-template-columns:repeat(auto-fill,minmax(min(100%,340px),1fr))}}
.ficha{{border:1px solid var(--line);border-radius:14px;padding:16px;background:var(--card);display:flex;flex-direction:column;gap:6px}}
.art{{background:#1D1B2E;border-radius:10px;height:300px;display:flex;align-items:center;justify-content:center;overflow:hidden;margin-bottom:6px}}
.art img{{max-height:100%;max-width:100%;object-fit:contain;display:block}}
.novid{{flex-direction:column;gap:8px;color:#ECEAF5;text-decoration:none;font-size:14px;font-weight:600}}
.play{{width:56px;height:56px;border-radius:50%;background:#6E3FD8;display:flex;align-items:center;justify-content:center;font-size:22px;padding-left:4px}}
.mini{{width:56px;height:70px;flex:none;border-radius:8px;background:#1D1B2E;display:flex;align-items:center;justify-content:center;overflow:hidden;font-size:12px}}
.mini img{{max-width:100%;max-height:100%;display:block}}
.mini.novid .play{{width:28px;height:28px;font-size:12px;padding-left:2px}}.mini.novid span:last-child{{display:none}}
.hl3{{list-style:none;padding:0;margin:0;display:grid;gap:12px}}.hl3 li{{display:flex;gap:12px;align-items:flex-start}}
.ficha header{{display:grid;grid-template-columns:auto 1fr auto;gap:10px;align-items:start}}
.pnum{{background:var(--vio);color:#fff;font-weight:800;border-radius:8px;padding:2px 8px;font-size:14px}}
.ficha h4{{margin:0;font-size:16px;line-height:1.3}}
.ftasa{{text-align:right}}.ftasa small{{display:block;color:var(--mut);font-size:13px}}
.hook{{font-weight:600;margin:4px 0;font-size:15px}}
.meta{{color:var(--mut);font-size:13px;margin:0}}
.rps{{display:grid;gap:4px;margin:6px 0}}
.rp{{display:flex;flex-wrap:wrap;justify-content:space-between;gap:2px 10px;font-size:13px;color:var(--ink);text-decoration:none;padding:5px 8px;background:var(--soft);border-radius:8px}}
.rp:hover{{outline:1px solid var(--vio)}}.rpn{{color:var(--mut);white-space:nowrap}}
.fr{{margin:2px 0;font-size:14px}}
.drive{{font-size:13px;color:var(--vio);font-weight:600;text-decoration:none;margin-top:auto}}
.best{{border-top:4px solid var(--gr)}}.leak{{border-top:4px solid var(--am)}}.low{{border-top:4px solid var(--rd)}}
.big{{font-size:28px;font-weight:800;letter-spacing:-.02em}}
td.hm{{text-align:center;font-weight:700;font-variant-numeric:tabular-nums;white-space:nowrap}}td.hm small{{font-weight:400}}
td.hm.g{{background:var(--grs);color:var(--gr)}}td.hm.e{{color:var(--line)}}
.act h3{{display:flex;gap:8px;align-items:center}}
.act ul{{margin:0;padding-left:20px}}.act li{{margin-bottom:10px}}
.pill{{font-size:13px;font-weight:700;padding:2px 10px;border-radius:99px}}
.p-rep{{background:var(--grs);color:var(--gr)}}.p-aj{{background:var(--ams);color:var(--am)}}.p-pr{{background:var(--vios);color:var(--vio)}}
footer{{color:var(--mut);font-size:13px;padding-block:24px 40px;border-top:1px solid var(--line)}}
@media(max-width:600px){{.t{{font-size:13px}}.t th,.t td{{padding:6px 4px}}.stack thead{{display:none}}.stack tr{{display:grid;padding-block:8px;border-bottom:1px solid var(--line)}}.stack td,.stack th{{border:0;padding:3px 0}}.stack td[data-l]::before{{content:attr(data-l);display:block;color:var(--mut);font-size:13px;font-weight:600}}}}
</style>

<div class="wrap">
<header class="top">
<span class="tag">Noviembre 2026 · reporte mensual · metodología v2.0 (borrador)</span>
<h1>El alcance se duplicó por Facebook; la conversación y los leads orgánicos siguen sin arrancar</h1>
<p class="lede">Dos reels de Facebook dieron 60 % de las impresiones del mes. Fuera de Facebook la tasa subió a 3.9 %, pero hubo 5 comentarios en 26,732 impresiones y los 7 leads llegaron por anuncios o mensajes en Facebook, no por una pieza orgánica.</p>
<p class="cut">Cierre preliminar · orgánico al 29 nov (extraído el 30 nov) · leads, HubSpot y Meta Ads al 30 nov · LinkedIn de HubSpot; Instagram, Facebook y TikTok de Metricool.</p>
</header>
</div>
<nav class="tabs" aria-label="Pestañas del reporte"><div class="wrap in">
<a href="#portada">1 · Portada</a><a href="#horarios">2 · Horarios</a><a href="#piezas">3 · Piezas</a><span class="tpend">Pendiente:</span><a class="tp" href="#redes">Cada red (KR6)</a><a class="tp" href="#meses">Meses</a><a class="tp" href="#variables">Qué funcionó</a><a class="tp" href="#parrilla">Siguiente parrilla</a><a class="tp" href="#leads">Contenido al lead</a><a class="tp" href="#conectores">Conectores</a>
</div></nav>
<main class="wrap">

<section class="tab" data-id="portada">
<h2>Portada y resumen ejecutivo</h2>
<div class="chap"><span class="chn">1</span>Noviembre en cifras</div><div class="segs res">
<div class="resh"><p class="ri">Comparativo contra octubre completo. Las métricas de impresiones e interacciones incluyen todas las redes. La tasa de interacción también se analiza sin Facebook para distinguir el desempeño de las demás plataformas.</p></div>
<div class="rsub">Visibilidad e interacción <span style="text-transform:none;letter-spacing:0;font-weight:500;color:rgba(255,255,255,.6)">· la línea muestra las últimas 8 semanas</span></div>
<div class="rkpis">
<div class="rk"><div class="rkl">Impresiones</div><div class="rkrow"><span class="rkv">26,732</span><span class="rkc">↑ +112 %</span></div>{SPK["imp"]}<div class="rks">26,732 en noviembre vs. 12,636 en octubre.</div></div>
<div class="rk"><div class="rkl">Interacciones</div><div class="rkrow"><span class="rkv">399</span><span class="rkc">↑ +5 %</span></div>{SPK["it"]}<div class="rks">399 en noviembre vs. 381 en octubre.</div></div>
<div class="rk"><div class="rkl">Tasa sin Facebook</div><div class="rkrow"><span class="rkv">3.9 %</span><span class="rkc">↑ +0.3 pts</span></div>{SPK["t"]}<div class="rks">La respuesta proporcional mejoró frente a octubre.</div></div>
<div class="rk"><div class="rkl">Seguidores nuevos</div><div class="rkrow"><span class="rkv">+83</span><span class="rkc">↑ +2.7 %</span></div>{SPK["seg"]}<div class="rks">El crecimiento estuvo impulsado principalmente por Facebook e Instagram.</div></div>
</div>
<div class="rbot">
<div><div class="rsub">Seguidores nuevos por red</div>
<table class="rtab"><thead><tr><th>Red</th><th class="num">Noviembre</th><th class="num">Octubre</th></tr></thead><tbody>
<tr><td><span class="dot" style="background:#01A86C"></span>Facebook</td><td class="num"><b>+50</b></td><td class="num">+12</td></tr>
<tr><td><span class="dot" style="background:#E1306C"></span>Instagram</td><td class="num"><b>+30</b></td><td class="num">+21</td></tr>
<tr><td><span class="dot" style="background:#FFFFFF"></span>TikTok</td><td class="num"><b>+3</b></td><td class="num">Sin dato comparable</td></tr>
<tr><td><span class="dot" style="background:#0A66C2"></span>LinkedIn</td><td class="num">N. D.</td><td class="num">N. D.</td></tr>
</tbody></table>
<p class="rfoot">TikTok se comenzó a medir el 8 de noviembre. HubSpot no proporciona el dato de seguidores de LinkedIn.</p></div>
<div class="rhall"><div class="rsub">Hallazgo del mes</div><p class="hl1"><b>60 %</b> de las impresiones vino de 2 reels de Facebook,<br>sin más interacción ni leads orgánicos.</p></div>
</div>
</div>
<div class="chap"><span class="chn">2</span>Metas, leads y pauta</div><div class="leadsn">
<div class="okrs"><div class="cl" style="width:100%">Metas del mes (OKRs) · 3 de 3 cumplidas</div><div class="okgrid">{OKRC}</div></div>
<div class="lmini"><div class="lmt">Leads de redes</div>
<div class="lmrow"><span><b>18</b> contactos</span><span class="lfa">→</span><span><b>7</b> leads a Ventas <small>(6 a Julio · 1 a Fer, reescalado a Ricardo Garza)</small></span><span class="lsep">·</span><span><b>1</b> SQL <small>(AI Course Builder)</small></span></div>
<div class="lmw"><b>3 por contactar</b><br>José Luis Morales (Todo mundo a las 12, 17 nov)<br>Maite Rodríguez (Shamex Consultor, 24 nov)<br>Rubén S. Nava (Siscal, 25 nov)</div></div>
<div class="meta"><div class="mh">Pauta en Meta Ads · noviembre</div>
<div class="mnums"><div><div class="mbig">$48,024</div><div class="mlab">invertidos en noviembre</div></div><div><div class="mbig">216</div><div class="mlab">registros</div></div><div><div class="mbig">$222</div><div class="mlab">promedio de todo junto (octubre $529)</div></div></div>
<div class="mcpr"><div class="ml">Costo por registro · cada tipo con lo suyo</div><div class="mcg"><div class="mc1"><div class="mct">Producto</div><div class="mcb">$960</div><div class="mcs">por registro<br>$46,090 ÷ 48 registros · universidad corporativa, AI Course Builder y TaaS</div></div><div class="mc2"><div class="mct">Webinar 8 dic</div><div class="mcb">$11.51</div><div class="mcs">por registro<br>$1,934 ÷ 168 registros</div></div></div><p class="mcn">No se comparan entre sí: un registro de producto es alguien que pide información para comprar; uno de webinar, alguien que se inscribe a un evento gratis. El $222 mezcla los dos.</p></div>
<div class="msb"><div class="msbd" style="flex:48"><span><b>48</b> registros · producto</span><b>22 %</b></div><div class="msbg" style="flex:168"><span><b>168</b> registros · webinar</span><b>78 %</b></div></div>
<div class="msbc"><span>Últimos 30 días: 48 registros ($960 c/u) · últimos 7 días: 4 registros ($2,745 c/u)</span><span>Desde el 23 nov (8 días): 168 registros ($11.51 c/u)</span></div>
<div class="ml" style="margin:16px 0 8px">Desglose por campaña · noviembre</div>
<div class="cmp"><div class="cr p"><div class="crn"><b>Universidad corporativa</b><small>Producto</small></div>
<div class="crb"><div class="crl"><span>Gasto</span><div class="crt"><i class="g" style="width:30.5%"></i></div><em>30 % · $14,642</em></div>
<div class="crl"><span>Registros</span><div class="crt"><i class="r" style="width:9.7%"></i></div><em>10 % · 21</em></div></div>
<div class="crc"><b>$697</b><small>por registro</small><small class="c7">7 días: 1 reg. · $3,156</small></div></div><div class="cr p"><div class="crn"><b>AI Course Builder</b><small>Producto</small></div>
<div class="crb"><div class="crl"><span>Gasto</span><div class="crt"><i class="g" style="width:35.2%"></i></div><em>35 % · $16,882</em></div>
<div class="crl"><span>Registros</span><div class="crt"><i class="r" style="width:7.9%"></i></div><em>8 % · 17</em></div></div>
<div class="crc"><b>$993</b><small>por registro</small><small class="c7">7 días: 1 reg. · $5,304</small></div></div><div class="cr p"><div class="crn"><b>TaaS</b><small>Producto</small></div>
<div class="crb"><div class="crl"><span>Gasto</span><div class="crt"><i class="g" style="width:30.3%"></i></div><em>30 % · $14,566</em></div>
<div class="crl"><span>Registros</span><div class="crt"><i class="r" style="width:4.6%"></i></div><em>5 % · 10</em></div></div>
<div class="crc"><b>$1,457</b><small>por registro</small><small class="c7">7 días: 2 reg. · $2,519</small></div></div><div class="cr w"><div class="crn"><b>Webinar 8 dic</b><small>Webinar</small></div>
<div class="crb"><div class="crl"><span>Gasto</span><div class="crt"><i class="g" style="width:4.0%"></i></div><em>4 % · $1,934</em></div>
<div class="crl"><span>Registros</span><div class="crt"><i class="r" style="width:77.8%"></i></div><em>78 % · 168</em></div></div>
<div class="crc"><b>$11.51</b><small>por registro</small><small class="c7">7 días: 168 reg. · $1,946</small></div></div></div>
<p class="ms" style="margin-top:6px">Barra gris: parte del gasto. Barra de color: parte de los registros. Si el gasto es mucho más largo que los registros, el costo de la campaña es elevado.</p>
<div class="mwarn"><span class="wi">!</span><span>Últimos 7 días (24 al 30 nov): las 3 campañas de producto gastaron <b>$10,979</b> por solo <b>4 registros</b>.</span></div></div>
<p class="fnote">* Preguntar a Julio por 5 de los 27 contactos de producto que en HubSpot aún no tienen primer contacto de Ventas (AI Course Builder 3 · universidad corporativa 1 · TaaS 1).</p>
</div>

<div class="chap"><span class="chn">3</span>Números del mes contra octubre</div><div class="grid g2">
{kcard("Piezas publicadas", [("Únicas (orgánicas)","22","19",delta(22,19),""),("Anuncios BOFU","6","5",delta(6,5),""),("Total","28","24",delta(28,24),"tot")], "Se publicó más: 4 piezas más que en octubre y arriba de la meta de 25.<br>Se rediseñaron y crearon piezas para TaaS.", "")}
{kcard("Impresiones (alcance)", [("Total","26,732","12,636",delta(26732,12636),"tot")], "Se duplicó por 2 reels virales de Facebook.<br>P7 y P9 dieron el 60 % de las impresiones del mes.", '<ul><li><b>Alcance e interacción no son lo mismo.</b> Alcance es cuánta gente vio la pieza (impresiones). Interacción es cuánta de esa gente hizo algo: like, comentario o compartido. Una pieza puede llegar a muchos y que casi nadie reaccione.</li><li><b>Por qué subió:</b> dos reels se hicieron virales, P7 (10,393 vistas) y P9 (5,758). Juntos son 16,151, el 60 % del mes.</li><li>Por red: LinkedIn 4,140 (−24 %) · Instagram 1,387 (−44 %) · Facebook 18,511 (+551 %) · TikTok 2,694 (+43 %).</li></ul>')}
{kcard("Interacciones (engagement)", [("Total","399","381",delta(399,381),"tot")], "Casi igual que octubre, aunque las impresiones se duplicaron.<br>Llegamos a más gente, pero reaccionó la misma cantidad.", '<ul><li><b>Por qué casi no cambió:</b> Facebook sumó 47 interacciones más que en octubre por los virales, y eso compensó que Instagram bajara de 156 a 96.</li><li>Por red: LinkedIn 127 (−2 %) · Instagram 96 (−38 %) · Facebook 76 (+162 %) · TikTok 100 (+49 %).</li><li>Comentarios: 5 (octubre 4). Compartidos: 27 (octubre 56).</li></ul>')}
{kcard("Tasa de interacción (engagement rate)", [("Total","1.5 %","3.0 %",delta(1.49,3.02,True),""),("Sin Facebook","3.9 %","3.6 %",delta(3.93,3.60,True),"tot")], "Quien sí vio las piezas reaccionó un poco más.<br>El total baja solo por Facebook.", '<ul><li>La tasa sin Facebook es una comparación analítica para evaluar mejor el desempeño de las demás redes, ya que Facebook genera muchas vistas, pero poca interacción (0.4 %). Sus reels llegan a personas que no necesariamente siguen a Lapzo.</li><li>Al incluir Facebook, la tasa baja porque sus reels sumaron 17,947 vistas con solo 0.4 % de interacción, reduciendo el promedio general.</li><li>Sin Facebook, la tasa sube: nos vio menos gente, pero reaccionó una parte mayor: 1 de cada 25 personas, contra 1 de cada 28 en octubre.</li></ul><p style="margin:10px 0 4px;font-weight:600">Tasa por red:</p><ul><li>LinkedIn: 3.1 % (oct. 2.4 %)</li><li>Instagram: 6.9 % (oct. 6.3 %)</li><li>Facebook: 0.4 % (oct. 1.0 %)</li><li>TikTok: 3.7 % (oct. 3.6 %)</li></ul><p style="margin:10px 0 0">Tasa = interacciones ÷ impresiones × 100.</p>')}
</div>
<div class="chap"><span class="chn">4</span>Cada red</div><div class="card"><h3>Por red: noviembre contra octubre</h3>
<div class="legend" style="margin:0 0 10px"><span><span class="sw" style="background:conic-gradient(#0A66C2 0 25%,#E1306C 0 50%,#01A86C 0 75%,#1D1B2E 0)"></span>Noviembre (color de cada red)</span><span><span class="sw" style="background:light-dark(#B9B5CC,#5A5672)"></span>Octubre</span><span>Septiembre está en la pestaña 2 · Meses.</span></div>
<div class="rgrid">{POR_RED}</div>
</div>
<div class="chap"><span class="chn">5</span>Contenido</div><div class="card c5"><h3>Qué contenido funcionó</h3><p class="c5n">22 piezas orgánicas de noviembre · número grande: tasa de interacción sin Facebook · en gris: con Facebook</p><details class="c5d" style="margin:4px 0 0"><summary>¿Por qué sin Facebook?</summary><div>Facebook reparte sus reels a gente que no nos sigue: los ve mucha gente y casi nadie reacciona. Eso baja la tasa de cualquier tema que tenga un reel ahí, aunque el contenido haya funcionado.</div></details>
<div class="flow">
<div class="fstep"><div class="fsn">1</div><h4 class="ch4">¿Cuántas piezas por pilar / tema?</h4>{PASO1}</div>
<div class="fstep"><div class="fsn">2</div><h4 class="ch4">¿Qué pilar / tema tuvo mejor tasa?</h4>{PASO2}</div>
<div class="fstep"><div class="fsn">3</div><h4 class="ch4">En Experta en talento, ¿qué tono funcionó?</h4>{PASO3}</div>
</div>
<div class="c5sep"></div>
<div class="c5h"><h4 class="ch4">Tipo de contenido · todas las piezas</h4><span class="c5n">tasa sin Facebook · número chico = piezas</span></div><div class="tpills">{TIPOS}</div>
<div class="c5sep"></div>
<div class="c5h"><h4 class="ch4">Piezas por etapa del funnel · 28</h4><span class="c5n">BOFU: 9 para anuncios (P5, P21 y P31 también en orgánico) · P16 solo orgánico</span></div>
<div class="fstrip">{FUNNEL}</div>
<details class="c5d"><summary>Ver piezas por etapa</summary>{FUNP}</details>
<div class="c5sep"></div>
<div class="pies">
<div class="pcard"><h4 class="ch4">Interacciones por formato</h4>{PIEFMT}<p class="c5n">El reel trae 6 de cada 10 interacciones.</p></div>
<div class="pcard"><h4 class="ch4">Impresiones: orgánico y pauta</h4>{PIEPAU}<p class="c5n">La pauta dio 9 de cada 10 impresiones.</p></div>
<div class="pcard"><h4 class="ch4">Publicaciones y tasa por horario</h4>{PIEHOR}<p class="c5n">6 de cada 10 salen en la mañana. La noche (color fuerte) tiene la mejor tasa, 5.4 %, con solo 7 publicaciones: vale probar más.</p></div>
</div></div></div>
<div style="margin-top:16px">
<div class="chap"><span class="chn">6</span>Conclusiones y siguientes pasos</div><div class="card"><h3>Cuatro conclusiones</h3><ol class="concl">
<li><b>Mensaje.</b> Experta en talento en modo reflexivo sostiene la calidad: 15 de 22 piezas y 4.1 % sin Facebook. Abrir con una cifra (P4, P11) rindió menos: 2.5 % contra 4.9 % de abrir con una pregunta.</li>
<li><b>Conversación.</b> 5 comentarios en el mes (octubre 4) y los compartidos bajaron de 56 a 27. Las 7 piezas que cerraron con «Te leemos en comentarios» sumaron 0 comentarios; los que hubo fuera de Facebook llegaron cuando se ofrecía algo (plantilla, registro).</li>
<li><b>Redes.</b> Más piezas, menos alcance por pieza: Instagram pasó de 154 a 82 impresiones por publicación y LinkedIn de 454 a 276. TikTok fue la única que creció por video (337, +8 %).</li>
<li><b>Leads.</b> 18 contactos y 7 leads en el registro, todos por Facebook y 6 de 7 por anuncio. En HubSpot, de 27 contactos de producto que llegaron por pauta, 22 ya tienen primer contacto de Ventas (31 h de espera promedio) y 5 no.</li>
</ol></div>
</div>
<div class="card" style="margin-top:16px"><h3>Siguientes pasos por dueño</h3><div class="own">
<div><b>Contenido</b>Una pieza por semana con algo que llevarse (plantilla, checklist) y palabra clave; repetir el formato webinar en enero. Reels con gancho de escenario y estáticos de copy convertidos a reel.</div>
<div><b>Copy</b>Cambiar «Te leemos en comentarios» por una pregunta de una palabra o una palabra clave con recurso. La cifra va en la segunda línea, no en la primera.</div>
<div><b>Ventas</b>5 de 27 contactos de producto sin primer contacto en HubSpot. Dos leads urgentes: universidad corporativa (25 nov) y AI Course Builder sin demo desde el 2 nov.</div>
<div><b>Medición</b>Agregar «Tipo de gancho» y «Tipo de cierre» a Planeación; revisar por qué todo contacto de redes entra como «Oportunidad calificada»; unir UTM del webinar (168 registros en Meta, 76 en HubSpot).</div>
</div></div>
<details class="card supu" style="margin-top:16px"><summary>Supuestos y corte ▾</summary><ul class="note" style="margin:10px 0 0;padding-left:18px">
<li>Orgánico al 29 nov. El LinkedIn de P29 (30 nov, 66 impresiones a las pocas horas) entra en el siguiente corte. Las historias no se suman.</li>
<li>P11 se publicó dos veces en Instagram y Facebook y tres en LinkedIn: cuenta solo una publicación por red (las demás se borraron o se repitieron).</li>
<li>Ninguna publicación orgánica tuvo pauta (Metricool: pagado = 0), así que la tasa orgánica no está inflada por anuncios.</li>
<li>Seguidores: Facebook al 28 nov; Instagram y TikTok al 29 nov (TikTok desde el 8 nov); LinkedIn no da seguidores en HubSpot. Comentarios y compartidos de reels de Facebook, de HubSpot.</li>
<li>Gancho y cierre los clasificó Claude leyendo el copy publicado; la hoja no tiene esas columnas. Validar antes de usarlos como regla.</li>
</ul></details>
</section>

<section class="tab" data-id="meses" hidden>
<h2>Noviembre duplicó impresiones, pero fuera de Facebook alcanzó menos que octubre</h2><p class="sub">Septiembre → octubre → noviembre. Noviembre resaltado; el cambio es contra octubre. Mismos días: del 1 al 29 de octubre, 12,419 impresiones y 376 interacciones; el resultado no cambia.</p>
<div class="card scroll"><table class="t"><thead><tr><th>Red</th><th class="num">Impr. sep</th><th class="num">oct</th><th class="num">nov</th><th class="num">Int. sep</th><th class="num">oct</th><th class="num">nov</th><th class="num">Tasa sep</th><th class="num">oct</th><th class="num">nov</th><th class="num">Coment. oct → nov</th><th class="num">Compart. oct → nov</th><th class="num">Seguidores oct → nov</th></tr></thead><tbody>{tab2}</tbody></table>
<p class="note">* Al 28 nov. n. d. = la fuente no da el dato. Septiembre solo tiene 9 publicaciones: sirve de base, no de comparación.</p></div>
<div class="card" style="margin-top:16px"><h3>Diagnóstico</h3><ol class="concl">
<li><b>Sube:</b> la calidad fuera de Facebook (3.6 % → 3.9 %), LinkedIn por tasa (2.4 % → 3.1 %) y TikTok, que creció en vistas (+43 %) y en tasa.</li>
<li><b>Se estanca:</b> los comentarios (4 → 5) y los compartidos de LinkedIn (14 → 14). Los compartidos de Instagram cayeron de 27 a 7 y los de TikTok de 14 a 1.</li>
<li><b>Baja:</b> el alcance por pieza en Instagram y LinkedIn. Se publicó más (40 publicaciones sin Facebook contra 34), y cada una llegó a menos gente.</li>
</ol></div>
</section>

<section class="tab" data-id="leads" hidden>
<h2>La pauta trae contactos; el seguimiento es el cuello de botella</h2><p class="sub">Tres fuentes que miden cosas distintas: el registro de la usuaria (mensajes en redes), HubSpot (formularios y CRM) y Meta Ads (resultados de la pauta). Sin nombres, correos ni empresas.</p>
<div class="grid g3">
<div class="card"><h3>Registro de leads orgánicos (redes)</h3><div class="funnel">
<div class="fs"><div class="fb" style="width:100%">{contactos_nov} contactos</div><div class="fp">nov</div></div>
<div class="fs"><div class="fb" style="width:39%">7 leads</div><div class="fp">39 %</div></div>
<div class="fs"><div class="fb" style="width:39%">7 pasados a Ventas</div><div class="fp">100 %</div></div>
<div class="fs"><div class="fb" style="width:6%;min-width:120px;background:var(--mut)">Demo: sin dato</div><div class="fp">—</div></div>
</div><p class="note">Lead = dio teléfono o correo. Todos por Facebook: 17 por mensaje a un anuncio y 1 por mensaje directo.</p></div>
<div class="card"><h3>HubSpot · contactos de redes</h3><div class="funnel">
<div class="fs"><div class="fb" style="width:100%">108 contactos</div><div class="fp">104 pauta</div></div>
<div class="fs"><div class="fb" style="width:21%;min-width:150px">23 con primer contacto</div><div class="fp">21 %</div></div>
<div class="fs"><div class="fb" style="width:2%;min-width:90px">1 SQL</div><div class="fp">4 %</div></div>
<div class="fs"><div class="fb" style="width:2%;min-width:90px">1 cliente</div><div class="fp">—</div></div>
</div><p class="note">Octubre: 21 de pauta y 1 orgánico. Los 108 están en «Oportunidad calificada» y sin estado de lead: la etapa no sirve como embudo hasta corregirla.</p></div>
<div class="card"><h3>Meta Ads · noviembre</h3>
<div class="big">48,024 MXN</div><p class="note" style="margin-top:0">216 resultados. Octubre: 27,491 MXN y 52 leads.</p>
<table class="t"><tbody>
<tr><td>Webinar (registros)</td><td class="num">168</td><td class="num"><b>11.51 MXN</b></td></tr>
<tr><td>Universidad corporativa (LAL)</td><td class="num">21</td><td class="num">697 MXN</td></tr>
<tr><td>AI Course Builder</td><td class="num">17</td><td class="num">993 MXN</td></tr>
<tr><td>TaaS</td><td class="num">10</td><td class="num">1,457 MXN</td></tr>
</tbody></table><p class="note">Leads de producto: 48 a 960 MXN cada uno (octubre: 529 MXN, +82 %).</p></div>
</div>
<div class="grid g2" style="margin-top:16px">
<div class="card"><h3>Velocidad de Ventas</h3>
<p><span class="big">31 h</span> de espera promedio al primer contacto en contactos de producto por pauta (los 22 de 27 que sí lo tienen); 14 h en el único orgánico atendido.</p>
<div class="alert">5 de 27 contactos de producto que llegaron por pauta no tienen primer contacto de Ventas en HubSpot. Los 77 registros al webinar no se asignan a Ventas.</div>
<div class="alert">Universidad corporativa (25 nov): marcado como prioridad, dio su teléfono, sigue esperando a Ventas.</div>
<div class="alert">AI Course Builder (2 nov): pidió demo y propuesta para 250 cursos; reclamó en público el 18 nov. Reescalado.</div></div>
<div class="card"><h3>Orgánico contra pautado</h3><table class="t"><thead><tr><th></th><th class="num">Orgánico</th><th class="num">Pautado</th></tr></thead><tbody>
<tr><td>Contactos en HubSpot</td><td class="num">4</td><td class="num">104</td></tr>
<tr><td>Leads en el registro</td><td class="num">1</td><td class="num">6</td></tr>
<tr><td>Costo</td><td class="num">—</td><td class="num">48,024 MXN</td></tr>
<tr><td>Calidad (dato disponible)</td><td class="num">1 de 4 atendido</td><td class="num">22 de 27 de producto atendidos</td></tr>
</tbody></table><p class="note">Ninguna pieza orgánica tiene hoy un lead atribuido. El orgánico empuja marca y alcance; la pauta trae los contactos. El webinar es el puente: P31 orgánico + campaña a 11.51 MXN por registro.</p></div>
</div>
<div class="card scroll" style="margin-top:16px"><h3>Leads del mes (anónimos)</h3><table class="t stack"><thead><tr><th>ID</th><th>Fecha</th><th>Red y canal</th><th>Pieza o anuncio de origen</th><th>Interés</th><th>Etapa</th></tr></thead><tbody>{lrows}</tbody></table></div>
</section>

<section class="tab" data-id="redes" hidden>
<h2>Instagram cumple; LinkedIn no está conversando</h2><p class="sub">Cada red contra su papel y la meta del KR6 (arranca en diciembre: noviembre es la base y esta tabla es un ensayo).</p>
<div class="card scroll"><table class="t stack"><thead><tr><th>Red y papel</th><th>Métrica</th><th class="num">Noviembre</th><th class="num">Meta mensual</th><th>Veredicto</th><th>Por qué</th></tr></thead><tbody>{KR6}</tbody></table></div>
<div class="grid g4" style="margin-top:16px">
<div class="card"><h3><span class="dot" style="background:{COL["LinkedIn"]}"></span>LinkedIn · ajustar</h3><p class="note" style="margin:0">Buena tasa (3.1 %), pero conversación casi nula. El único post que movió compartidos fue el webinar, por la red del equipo.</p></div>
<div class="card"><h3><span class="dot" style="background:{COL["Instagram"]}"></span>Instagram · cumpliendo</h3><p class="note" style="margin:0">La red que reacciona. Vigilar el alcance: la mitad que en octubre.</p></div>
<div class="card"><h3><span class="dot" style="background:{COL["Facebook"]}"></span>Facebook · cumpliendo, frágil</h3><p class="note" style="margin:0">Cumple alcance y seguidores, pero depende de dos virales. Sin P7 y P9, los reels promediaron 299 vistas.</p></div>
<div class="card"><h3><span class="dot" style="background:{COL["TikTok"]}"></span>TikTok · en riesgo</h3><p class="note" style="margin:0">Creció, pero solo jueves y domingo pasan de 500. Publicar ahí.</p></div>
</div>
</section>

<section class="tab" data-id="variables" hidden>
<h2>Gana lo reflexivo y lo que da algo que llevarse; pierde abrir con una cifra</h2><p class="sub">Tasa sin Facebook como ranking (con Facebook entre paréntesis), 22 piezas de noviembre. Leads: ninguna pieza orgánica tiene un lead atribuido en el registro.</p>
<div class="grid">{VARS}</div>
<div class="card scroll" style="margin-top:16px"><h3>Formato por red: noviembre contra octubre</h3><table class="t"><thead><tr><th>Red · formato</th><th class="num">Pub.</th><th class="num">Impr. por pub.</th><th class="num">oct</th><th class="num">Tasa</th><th class="num">oct</th><th></th></tr></thead><tbody>{fmt_rows()}</tbody></table>
<p class="note">El patrón se sostiene: reels y carruseles de Instagram arriba de 6 %, LinkedIn alrededor de 3 %. Lo que cambió es el alcance por publicación en Instagram y en los carruseles de LinkedIn.</p></div>
</section>

<section class="tab" data-id="piezas" hidden>
<h2>P31, P13 y P22 ganaron; P7 y P9 tuvieron alcance sin conversación</h2><p class="sub">Destacados y la ficha de cada pieza de noviembre. Tasa de pieza: verde 3.5 % o más, gris de 1.5 a 3.5 %, rojo menos de 1.5 %.</p>
<div class="grid g3">
<div class="card best"><h3>Top 3</h3><ul class="hl3">
<li>{arte("P31","mini")}<div><b>P31 Webinar</b> · 43 interacciones, 10 compartidos. Tema de coyuntura con fecha y la red del equipo compartiéndolo.</div></li>
<li>{arte("P13","mini")}<div><b>P13 Conocimiento compartido</b> · 42 interacciones; 38 en TikTok (7.2 %). Una pregunta que cada líder reconoce.</div></li>
<li>{arte("P22","mini")}<div><b>P22 La mejor encuesta</b> · 40 interacciones, 3 comentarios y 7 compartidos. Ofrecía una plantilla.</div></li></ul></div>
<div class="card leak"><h3>Mucho alcance, poca interacción</h3><ul class="hl3">
<li>{arte("P7","mini")}<div><b>P7 Frankenstein de RH</b> · 10,699 impresiones, 0.4 %. Facebook lo repartió a gente que no sigue a Lapzo: miró y siguió de largo.</div></li>
<li>{arte("P9","mini")}<div><b>P9 El número de tu gente</b> · 6,024 impresiones, 0.6 %. Mismo patrón; en Instagram y TikTok, 5.3 %.</div></li></ul>
<p class="note">La fuga no es la pieza: es Facebook. Cerrar esos reels con una pregunta de una palabra para convertir vistas en comentarios.</p></div>
<div class="card low"><h3>Bajo rendimiento</h3><ul class="hl3">
<li>{arte("P4","mini")}<div><b>P4 Compromiso en cifras</b> · 2.0 %. Abre con una cifra y pide DEMO y comentario a la vez.</div></li>
<li>{arte("P10","mini")}<div><b>P10 ¿Tu equipo está preparado?</b> · 2.7 %. Adelanto sin contenido propio («en el siguiente post veremos…»).</div></li></ul></div>
</div>
<div class="fichas" style="margin-top:16px">{fichas}</div>
</section>

<section class="tab" data-id="horarios" hidden>
<h2>TikTok: jueves y domingo; LinkedIn: miércoles y viernes a mediodía</h2><p class="sub">Noviembre, hora de Monterrey/CDMX. Instagram y LinkedIn por tasa; Facebook y TikTok por vistas promedio (su papel es alcance y descubrimiento). Verde = destaca en su red (LinkedIn 3.5 % o más, Instagram 7 % o más, TikTok 450 vistas o más, Facebook 1,000 o más). Pocas publicaciones por celda: es una pista, no una regla.</p>
<div class="card scroll"><h3>Por día</h3><table class="t"><thead><tr><th>Red</th>{"".join(f"<th class='num' style='text-align:center!important'>{x}</th>" for x in DN)}</tr></thead><tbody>{gd}</tbody></table></div>
<div class="card scroll" style="margin-top:16px"><h3>Por franja</h3><table class="t"><thead><tr><th>Red</th>{"".join(f"<th class='num' style='text-align:center!important'>{x}</th>" for x in ["8 a 12","12 a 15","15 a 18","18 o más"])}</tr></thead><tbody>{gh}</tbody></table>
<p class="note">Facebook de 8 a 12 incluye los dos virales (P7 y P9). Mejor: TikTok jueves (515 vistas) y de 8 a 12 (4.8 %); LinkedIn de 12 a 15 (406 impresiones, 3.7 %); Instagram reacciona parejo toda la semana. Peor: TikTok martes y miércoles (103 a 183 vistas); LinkedIn martes (2.2 %).</p></div>
</section>

<section class="tab" data-id="parrilla" hidden>
<h2>Diciembre: menos «te leemos», más cosas que llevarse</h2><p class="sub">Para armar la parrilla. Cada prueba cambia una sola variable y se mide contra la misma red y semana.</p>
<div class="grid g3 act">
<div class="card"><h3><span class="pill p-rep">Repetir</span></h3><ul>
<li><b>Escenario reconocible + reel + pregunta concreta</b> (P18): el reel que menos se saltó en Instagram.</li>
<li><b>Recurso por palabra clave</b> (P22): plantilla + «Comenta ENCUESTA». Única pieza con 3 comentarios.</li>
<li><b>Evento de coyuntura con fecha</b> (P31) y el equipo compartiéndolo en LinkedIn.</li>
<li><b>Reels y carruseles en Instagram</b>, que sostienen 6 a 7 %.</li></ul></div>
<div class="card"><h3><span class="pill p-aj">Ajustar</span></h3><ul>
<li><b>Copy:</b> quitar «Te leemos en comentarios» (0 de 7). La cifra pasa a la segunda línea; arriba, la situación o la pregunta.</li>
<li><b>Horarios:</b> TikTok jueves y domingo; LinkedIn miércoles o viernes entre 12 y 15.</li>
<li><b>Frecuencia:</b> el alcance por pieza cayó a la mitad en Instagram; no sumar volumen sin revisar si se reparten mejor.</li>
<li><b>Ventas y pauta:</b> atender los 82 contactos sin primer contacto antes de subir presupuesto (el lead de producto subió a 960 MXN).</li></ul></div>
<div class="card"><h3><span class="pill p-pr">Probar</span></h3><ul>
<li><b>1. Cierre de una palabra en reels de Facebook.</b> Dos reels iguales en estilo, uno con «Responde con una palabra: ___». Se mide comentarios por cada 1,000 vistas.</li>
<li><b>2. Gancho de escenario contra pregunta en Instagram.</b> Mismo tema y duración; se mide el % que se salta en 3 s (hoy 54 % contra 91 %).</li>
<li><b>3. Un recurso por semana con palabra clave</b> (plantilla, checklist) en LinkedIn e Instagram. Se mide comentarios y contactos que pasan al registro de leads.</li></ul></div>
</div>
</section>

<section class="tab" data-id="conectores" hidden>
<h2>Qué da cada conector y cómo se ayudan</h2><p class="sub">Revisado el 30 nov 2026 con los cuatro conectores activos. La llave que une todo es el link de cada red en Seguimiento.</p>
<div class="card scroll"><table class="t stack"><thead><tr><th>Conector</th><th>Qué podemos sacar</th><th>Qué no da o hay que corregir</th><th>Cómo ayuda a los demás</th></tr></thead><tbody>{con_rows.replace("<td>", "<td data-l=''>")}</tbody></table></div>
<div class="card" style="margin-top:16px"><h3>Cruces que ya funcionan y los que faltan</h3><ol class="concl">
<li><b>Pieza ↔ publicación:</b> hoja (link por red) + Metricool y HubSpot (link del post). Funciona; falta llenar el link cuando se publica por Meta Business Suite.</li>
<li><b>Publicación ↔ gancho y cierre:</b> texto del post en Metricool y HubSpot. Funciona si se agregan dos columnas a Planeación para no clasificar a mano cada mes.</li>
<li><b>Gancho ↔ retención:</b> % que se salta en 3 s de Metricool (solo reels de Instagram). Nuevo en este reporte.</li>
<li><b>Anuncio ↔ contacto:</b> campaña de Meta Ads + UTM en HubSpot. Funciona por campaña, no por anuncio; el webinar llega como «suite-lanzamiento-q4» y solo 76 de 168 registros aparecen.</li>
<li><b>Contacto ↔ Ventas:</b> HubSpot da el primer contacto; el registro de la hoja da el estado real. Falta que Ventas registre la demo en HubSpot para medir la última etapa.</li>
<li><b>Pieza orgánica ↔ lead:</b> no existe todavía. Para medirlo, usar links con UTM por pieza (lapzo.com/…?utm_content=P22) y anotar la pieza en el registro de leads.</li>
</ol></div>
</section>
</main>
<div class="wrap"><footer>Borrador v2.0 armado por Claude el 30 nov 2026 para revisión. No reemplaza al reporte oficial de «Reportes de redes Lapzo» hasta que se apruebe.</footer></div>
<script>
{{
const tabs=[...document.querySelectorAll('nav.tabs a')];
const secs=[...document.querySelectorAll('section.tab')];
function show(){{
  const id=(location.hash||'#portada').slice(1);
  const ok=secs.some(s=>s.dataset.id===id)?id:'portada';
  secs.forEach(s=>s.hidden=s.dataset.id!==ok);
  tabs.forEach(a=>{{const on=a.getAttribute('href')==='#'+ok;if(on){{a.setAttribute('aria-current','page');a.scrollIntoView({{block:'nearest',inline:'nearest'}})}}else a.removeAttribute('aria-current')}});
}}
document.querySelectorAll('.tog button').forEach(b=>b.addEventListener('click',()=>{{const v=b.dataset.v;b.parentElement.querySelectorAll('button').forEach(x=>x.setAttribute('aria-pressed',x===b));document.querySelectorAll('.weeks').forEach(w=>w.hidden=w.dataset.v!==v)}}));
addEventListener('hashchange',()=>{{show();scrollTo({{top:0}})}});show();
}}
</script>'''
page += open(os.path.join(AQUI, 'editor.html')).read()
import terminos
page = terminos.html(page)
page = page + ('<script>(()=>{for(const pie of document.querySelectorAll(\'.pie\')){const tot=pie.querySelector(\'.ptot\');const def=tot.innerHTML;const set=i=>{pie.classList.toggle(\'act\',i!=null);for(const el of pie.querySelectorAll(\'[data-i]\'))el.classList.toggle(\'on\',el.dataset.i==i);if(i==null){tot.innerHTML=def;tot.classList.remove(\'hi\');return}const g=pie.querySelector(\'.ps[data-i="\'+i+\'"]\');const [l,v]=g.dataset.info.split(\'|\');tot.innerHTML=\'<b>\'+v+\'</b> \'+l;tot.classList.add(\'hi\')};let pin=null;for(const el of pie.querySelectorAll(\'[data-i]\')){el.addEventListener(\'mouseenter\',()=>set(el.dataset.i));el.addEventListener(\'mouseleave\',()=>set(pin));el.addEventListener(\'click\',ev=>{ev.stopPropagation();pin=pin==el.dataset.i?null:el.dataset.i;set(pin)});el.addEventListener(\'focus\',()=>set(el.dataset.i))}document.addEventListener(\'click\',()=>{if(pin!=null){pin=null;set(null)}})}})()</script>')
open(os.path.join(AQUI, '..', '..', 'rrss', '2026-11', 'reporte-v2.html'), 'w').write(page)
print("written", len(page))
