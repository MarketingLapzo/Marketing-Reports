"""Arma la tarjeta «Nueva SQL generada» (PNG 2000x1125) y la puede mandar a Discord.

Uso:
  python3 herramientas/sql_tarjeta/tarjeta.py datos.json salida.png [--webhook URL]

datos.json:
  {"empresa": "Daonsa Implantes", "producto": "TaaS Ev + DXC", "nmrr": 10000,
   "generada_por": "Julio Herrera", "sde": "Vique Cantu",
   "fecha": "2026-12-04", "logo": "ruta/o/url/opcional"}
"""
import base64, json, mimetypes, sys, urllib.request
from datetime import date
from html import escape
from pathlib import Path

AQUI = Path(__file__).parent
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio",
         "agosto", "septiembre", "octubre", "noviembre", "diciembre"]


def data_uri(ruta_o_bytes, tipo=None):
    if isinstance(ruta_o_bytes, (str, Path)):
        p = Path(ruta_o_bytes)
        tipo = tipo or mimetypes.guess_type(p.name)[0] or "image/png"
        ruta_o_bytes = p.read_bytes()
    return f"data:{tipo};base64,{base64.b64encode(ruta_o_bytes).decode()}"


def logo_empresa(d):
    """Logo de la empresa: archivo local o URL; si no hay, iniciales."""
    src = d.get("logo")
    if src:
        try:
            if src.startswith("http"):
                with urllib.request.urlopen(src, timeout=15) as r:
                    return f'<img src="{data_uri(r.read(), r.headers.get_content_type())}">'
            return f'<img src="{data_uri(src)}">'
        except Exception as e:  # sin logo, se usan iniciales
            print("Logo no disponible:", e, file=sys.stderr)
    palabras = [p for p in d["empresa"].split() if p[:1].isalnum()]
    ini = "".join(p[0] for p in palabras[:2]).upper()
    return f'<span class="ini">{escape(ini)}</span>'


def html(d):
    f = date.fromisoformat(d["fecha"])
    fecha = f"{f.day:02d} de {MESES[f.month - 1]} de {f.year}"
    nmrr = f"${int(round(float(d['nmrr']))):,}"
    largo = len(d["empresa"])
    tam = 150 if largo <= 12 else 118 if largo <= 18 else 92 if largo <= 26 else 74
    css = (AQUI / "tarjeta.css").read_text()
    return f"""<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;500;600;700&family=Archivo+Black&display=swap" rel="stylesheet">
<style>{css}</style></head><body>
<div class="card">
  <div class="glow g1"></div><div class="glow g2"></div><div class="glow g3"></div>
  <img class="lapzo" src="{data_uri(AQUI / 'lapzo.png')}">
  <div class="badge">✦ Nueva SQL generada</div>
  <div class="tile">{logo_empresa(d)}</div>
  <div class="prospecto">PROSPECTO</div>
  <div class="empresa" style="font-size:{tam}px">{escape(d['empresa'])}</div>
  <div class="producto">{escape(d['producto'])}</div>
  <img class="cohete" src="{data_uri(AQUI / 'cohete.png')}">
  <div class="box b1"><div class="lbl nm">NMRR</div><div class="val big">{nmrr}</div></div>
  <div class="box b2"><div class="lbl">GENERADA POR</div><div class="val">{escape(d['generada_por'])}</div></div>
  <div class="box b3"><div class="lbl">SDE</div><div class="val">{escape(d['sde'])}</div></div>
  <div class="fecha">{fecha}</div>
</div></body></html>"""


def render(d, salida):
    """Toma la captura con Playwright (Node), que ya viene instalado."""
    import subprocess, tempfile
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False) as t:
        t.write(html(d))
    js = """
const { chromium } = require('playwright');
(async () => {
  const b = await chromium.launch();
  const p = await b.newPage({ viewport: { width: 2000, height: 1125 } });
  await p.goto('file://' + process.argv[1], { waitUntil: 'networkidle' });
  await p.evaluate(() => document.fonts.ready);
  await p.locator('.card').screenshot({ path: process.argv[2], omitBackground: true });
  await b.close();
})();"""
    subprocess.run(["node", "-e", js, t.name, str(Path(salida).resolve())], check=True)


def a_discord(webhook, png, texto=""):
    limite = "----lapzo" + base64.b16encode(Path(png).name.encode()).decode()[:16]
    cuerpo = (
        f"--{limite}\r\nContent-Disposition: form-data; name=\"payload_json\"\r\n"
        f"Content-Type: application/json\r\n\r\n{json.dumps({'content': texto})}\r\n"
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
    if "--webhook" in sys.argv:
        print("Discord:", a_discord(sys.argv[sys.argv.index("--webhook") + 1], sys.argv[2]))
