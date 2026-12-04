"""Arma la tarjeta «Nueva SQL generada» (PNG 2000x1124) y la puede mandar a Discord.

Diseño: plantilla.html (Claude Design, [MKT] Lapzo Design System).

Uso:
  python3 herramientas/sql_tarjeta/tarjeta.py datos.json salida.png [--webhook URL]

datos.json:
  {"empresa": "Daonsa Implantes", "producto": "TaaS Ev + DXC", "nmrr": 10000,
   "generada_por": "Julio Herrera", "sde": "Vique Cantu",
   "fecha": "2026-12-04", "logo": "url o ruta (opcional)"}

Las menciones de Discord salen de discord_ids.json ({"Nombre": "id de usuario"});
si una persona no está ahí, se escribe su nombre con @ sin etiquetar.
"""
import base64, json, mimetypes, os, subprocess, sys, tempfile, urllib.request
from datetime import date
from html import escape
from pathlib import Path

AQUI = Path(__file__).parent
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
         "agosto", "septiembre", "octubre", "noviembre", "diciembre"]


def data_uri(ruta_o_bytes, tipo=None):
    if isinstance(ruta_o_bytes, (str, Path)):
        p = Path(ruta_o_bytes)
        tipo = tipo or mimetypes.guess_type(p.name)[0] or "application/octet-stream"
        ruta_o_bytes = p.read_bytes()
    return f"data:{tipo};base64,{base64.b64encode(ruta_o_bytes).decode()}"


def logo_empresa(d):
    """Logo de la empresa (URL o archivo); si no hay, sus iniciales en violeta."""
    src = d.get("logo")
    if src:
        try:
            if src.startswith("http"):
                with urllib.request.urlopen(src, timeout=15) as r:
                    uri = data_uri(r.read(), r.headers.get_content_type())
            else:
                uri = data_uri(src)
            return (f'<img src="{uri}" alt="Logo del prospecto" style="width: 96px; '
                    'height: 96px; object-fit: contain; display: block">')
        except Exception as e:
            print("Logo no disponible, van iniciales:", e, file=sys.stderr)
    palabras = [p for p in d["empresa"].split() if p[:1].isalnum()]
    ini = "".join(p[0] for p in palabras[:2]).upper()
    return (f'<span style="font-size: 56px; font-weight: 800; letter-spacing: -0.03em; '
            f'color: #8b55fe">{escape(ini)}</span>')


TAMANOS = {"smb", "small", "midmarket", "mid market", "large", "enterprise", "capacitación"}


def separar_negocio(nombre, producto_hubspot=""):
    """«GACSA - MidMarket - AI Course Builder» → («GACSA», «AI Course Builder»).
    Se quitan los tamaños de cuenta; si no queda producto, va «Producto de interés»."""
    import re
    partes = [p.strip() for p in re.split(r"\s[-|–]\s|\s\|\s?|\s-(?=\S)", nombre) if p.strip()]
    empresa, resto = partes[0], partes[1:]
    resto = [p for p in resto if p.lower() not in TAMANOS and not re.search(r"usuarios", p, re.I)]
    return empresa, (" · ".join(resto) or producto_hubspot or "")


def pesos(n):
    return f"${int(round(float(n))):,}"


def html(d):
    f = date.fromisoformat(d["fecha"])
    largo = len(d["empresa"])
    valores = {
        "etiqueta": "Nueva SQL generada",
        "prospecto": escape(d["empresa"]),
        "tamProspecto": str(60 if largo <= 16 else 48 if largo <= 21 else 38),
        "producto": escape(d["producto"]),
        "logoCliente": logo_empresa(d),
        "nmrr": pesos(d["nmrr"]),
        "generadaPor": escape(d["generada_por"]),
        "sde": escape(d["sde"]),
        "fecha": f"{f.day:02d} de {MESES[f.month - 1]} de {f.year}",
        "lapzo": data_uri(AQUI / "lapzo.png"),
        "cohete": data_uri(AQUI / "cohete.png"),
        **{f"f{w}": data_uri(AQUI / f"fuentes/poppins-{w}.woff2", "font/woff2")
           for w in (400, 600, 700, 800)},
    }
    out = (AQUI / "plantilla.html").read_text()
    for k, v in valores.items():
        out = out.replace("{{" + k + "}}", v)
    return out


def render(d, salida):
    """Captura con el Playwright (Node) que ya viene instalado, a doble resolución."""
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as t:
        t.write(html(d))
    js = """
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 1000, height: 562 }, deviceScaleFactor: 2 });
  await p.goto('file://' + process.argv[1], { waitUntil: 'load' });
  await p.evaluate(() => document.fonts.ready);
  await p.locator('#tarjeta').screenshot({ path: process.argv[2], omitBackground: true });
  await b.close();
})();"""
    subprocess.run(["node", "-e", js, t.name, str(Path(salida).resolve())], check=True)


def mensaje(d):
    """Texto como el de Fernando, etiquetando al SDR y al SDE."""
    ids_f = AQUI / "discord_ids.json"
    ids = json.loads(ids_f.read_text()) if ids_f.exists() else {}
    if "--sin-etiquetas" in sys.argv:  # para pruebas: no avisa a nadie
        ids = {}
    tag = lambda n: f"<@{ids[n]}>" if ids.get(n) else f"@{n}"
    texto = (f"Nueva SQL generada by {tag(d['generada_por'])} 💸\n\n"
             f"Prospecto: {d['empresa']}\nNMRR: {pesos(d['nmrr'])}\nProducto: {d['producto']}\n\n"
             f"Vamoos {tag(d['sde'])} 🔥")
    usuarios = [ids[n] for n in (d["generada_por"], d["sde"]) if ids.get(n)]
    return texto, usuarios


def a_discord(webhook, png, d):
    texto, usuarios = mensaje(d)
    payload = {"content": texto, "allowed_mentions": {"parse": [], "users": usuarios},
               "username": "Lapzo Growth Marketing"}
    if (AQUI / "avatar.png").exists():  # foto pública desde el repo (rama main)
        rama = os.environ.get("RAMA_AVATAR", "main")
        payload["avatar_url"] = ("https://raw.githubusercontent.com/MarketingLapzo/Marketing-Reports/"
                                 f"{rama}/herramientas/sql_tarjeta/avatar.png")
    limite = "----lapzoTarjetaSQL7f3a9c"
    cuerpo = (
        f"--{limite}\r\nContent-Disposition: form-data; name=\"payload_json\"\r\n"
        f"Content-Type: application/json\r\n\r\n{json.dumps(payload, ensure_ascii=False)}\r\n"
        f"--{limite}\r\nContent-Disposition: form-data; name=\"files[0]\"; filename=\"nueva-sql.png\"\r\n"
        f"Content-Type: image/png\r\n\r\n"
    ).encode() + Path(png).read_bytes() + f"\r\n--{limite}--\r\n".encode()
    req = urllib.request.Request(webhook, data=cuerpo, method="POST", headers={
        "Content-Type": f"multipart/form-data; boundary={limite}", "User-Agent": "lapzo-sql-card"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status


if __name__ == "__main__":
    datos = json.loads(Path(sys.argv[1]).read_text())
    render(datos, sys.argv[2])
    print("Imagen:", sys.argv[2])
    print("Mensaje:\n" + mensaje(datos)[0])
    if "--webhook" in sys.argv:
        print("Discord:", a_discord(sys.argv[sys.argv.index("--webhook") + 1], sys.argv[2], datos))
