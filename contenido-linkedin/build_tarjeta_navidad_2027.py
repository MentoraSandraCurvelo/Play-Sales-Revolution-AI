#!/usr/bin/env python3
"""Tarjeta de Navidad IAM(TM) 2027 (gratitud pura).

Genera contenido-linkedin/tarjeta-navidad-2027.html (e-card animada, responsive).
La misma pagina, abierta con ?png, se renderiza a 1080x1350 para LinkedIn y correo.
"""
import base64, io, pathlib, random
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "contenido-linkedin" / "tarjeta-navidad-2027.html"


def b64_png(path, width=None):
    im = Image.open(path).convert("RGBA")
    if width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, "PNG", optimize=True)
    return "data:image/png;base64," + base64.b64encode(buf.getvalue()).decode()


def b64_jpg(path, width):
    im = Image.open(path).convert("RGB").resize((width, width), Image.LANCZOS)
    buf = io.BytesIO(); im.save(buf, "JPEG", quality=86)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


GLOBITO = b64_png(ROOT / "marca" / "iam-globito.png", 160)
FOTO = b64_jpg(ROOT / "marca" / "sandra-curvelo.jpg", 200)

random.seed(2027)
flakes = []
for i in range(46):
    x = random.uniform(0, 100); s = random.uniform(3, 8)
    d = random.uniform(7, 15); delay = -random.uniform(0, 15)
    top = random.uniform(2, 96); o = random.uniform(.35, .9)
    flakes.append(
        f'<i style="left:{x:.1f}%;top:{top:.1f}%;width:{s:.1f}px;height:{s:.1f}px;'
        f'opacity:{o:.2f};animation-duration:{d:.1f}s;animation-delay:{delay:.1f}s"></i>')
FLAKES = "".join(flakes)


def star(cx, cy, r, cls=""):
    # estrella de 8 puntas fina, estilo copo geometrico
    pts = []
    import math
    for k in range(16):
        rad = r if k % 2 == 0 else r * .28
        a = math.pi / 8 * k - math.pi / 2
        pts.append(f"{cx + rad * math.cos(a):.1f},{cy + rad * math.sin(a):.1f}")
    return f'<polygon class="{cls}" points="{" ".join(pts)}"/>'


# Arbol de "nodos" (red de puntos conectados) sobre fondo negro: Navidad + IA
import math
nodes = []
rows = 7
for r in range(rows):
    n = r + 1
    y = 70 + r * 34
    w = 26 * r
    for k in range(n):
        x = 200 + (0 if n == 1 else -w / 2 + w * k / (n - 1)) * 1.6
        nodes.append((x, y, r, k))
lines = []
by_row = {}
for x, y, r, k in nodes:
    by_row.setdefault(r, []).append((x, y))
for r in range(rows - 1):
    a, b = by_row[r], by_row[r + 1]
    for i, (x1, y1) in enumerate(a):
        for (x2, y2) in (b[i], b[i + 1]):
            lines.append(f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}"/>')
    for i in range(len(b) - 1):
        lines.append(f'<line x1="{b[i][0]:.1f}" y1="{b[i][1]:.1f}" x2="{b[i+1][0]:.1f}" y2="{b[i+1][1]:.1f}"/>')
dots = []
for idx, (x, y, r, k) in enumerate(nodes):
    red = (r + k) % 3 == 0
    rr = 5.5 if red else 3.6
    dots.append(f'<circle class="{"n r" if red else "n"}" cx="{x:.1f}" cy="{y:.1f}" r="{rr}" '
                f'style="animation-delay:{(idx % 7) * .35:.2f}s"/>')
TREE = (
    '<svg class="tree" viewBox="0 0 400 330" aria-hidden="true">'
    f'<g class="ln">{"".join(lines)}</g>'
    f'<g>{"".join(dots)}</g>'
    f'<g class="st">{star(200, 40, 22)}</g>'
    '<rect x="188" y="292" width="24" height="22" rx="3" fill="#C00000"/>'
    '</svg>')

def render(KICK, MSG, WISH):
  return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Feliz Navidad IAM™</title>
<meta name="description" content="Tarjeta de Navidad IAM™ 2027: gracias por un 2026 de confianza y transformación.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?family=Arimo:wght@400;700&family=Carlito:ital,wght@0,400;0,700;1,400&display=swap" rel="stylesheet">
<style>
:root{{--rojo:#C00000;--rojo2:#8B0000;--negro:#0A0A0A;--gris:#F7F7F8;--borde:#E4E4E7;--txt:#141414;--sub:#3F3F46;
  --head:Arial,'Arimo',Helvetica,sans-serif;--body:Calibri,'Carlito',Arial,sans-serif}}
*{{box-sizing:border-box;margin:0;padding:0}}
html,body{{background:#E9E9EC;color:var(--txt)}}
body{{min-height:100vh;display:flex;align-items:center;justify-content:center;padding:24px 16px;font-family:var(--body)}}
.card{{width:min(100%,540px);background:#fff;border-radius:18px;overflow:hidden;
  box-shadow:0 30px 70px -30px rgba(0,0,0,.45);display:flex;flex-direction:column;position:relative}}
/* banda negra */
.top{{position:relative;background:radial-gradient(120% 90% at 50% 0%,#1d1d1f 0%,var(--negro) 62%);
  color:#fff;height:372px;flex-shrink:0;overflow:hidden;display:flex;flex-direction:column;align-items:center}}
.brand{{position:absolute;top:18px;left:20px;display:flex;align-items:center;gap:8px;z-index:3}}
.brand img{{width:30px;height:auto}}
.brand b{{font-family:var(--head);font-weight:700;font-size:19px;letter-spacing:.5px}}
.brand sup{{font-size:10px}}
.yr{{position:absolute;top:20px;right:22px;font-family:var(--head);font-weight:700;font-size:14px;letter-spacing:3px;color:#A1A1AA;z-index:3}}
.tree{{width:62%;margin-top:30px;z-index:2}}
.tree .ln line{{stroke:#52525B;stroke-width:1.1}}
.tree .n{{fill:#fff}}
.tree .n.r{{fill:var(--rojo)}}
.tree .st polygon{{fill:#fff}}
.h1{{position:absolute;bottom:20px;left:0;right:0;text-align:center;z-index:3;font-family:var(--head);font-weight:700;
  font-size:50px;line-height:1;letter-spacing:-1px}}
.h1 span{{color:var(--rojo)}}
.snow{{position:absolute;inset:0;z-index:1;pointer-events:none}}
.snow i{{position:absolute;border-radius:50%;background:#fff;animation:fall linear infinite}}
@keyframes fall{{from{{transform:translateY(-30px)}}to{{transform:translateY(260px)}}}}
@keyframes blink{{0%,100%{{opacity:1}}50%{{opacity:.35}}}}
@keyframes spin{{to{{transform:rotate(360deg)}}}}
.tree .n{{animation:blink 2.8s ease-in-out infinite}}
.tree .st{{transform-origin:200px 40px;animation:spin 18s linear infinite}}
/* cuerpo blanco */
.mid{{flex:1;padding:22px 34px 22px;text-align:center;display:flex;flex-direction:column;align-items:center}}
.k{{font-family:var(--head);font-weight:700;font-size:13px;letter-spacing:3px;color:var(--rojo);text-transform:uppercase}}
.msg{{font-size:19px;line-height:1.38;color:var(--txt);margin-top:10px;max-width:440px}}
.msg b{{font-family:var(--head);color:var(--negro)}}
.wish{{margin-top:12px;font-family:var(--head);font-weight:700;font-size:21px;color:var(--negro)}}
.wish span{{color:var(--rojo)}}
/* firma */
.sig{{display:flex;align-items:center;gap:12px;margin:0;padding:14px 26px;border-top:1px solid var(--borde);background:var(--gris)}}
.sig .ph{{width:48px;height:48px;border-radius:50%;object-fit:cover;border:2px solid var(--rojo)}}
.sig .who{{flex:1;text-align:left}}
.sig .who b{{display:block;font-family:var(--head);font-weight:700;font-size:16px;color:var(--negro)}}
.sig .who span{{font-size:14px;color:var(--sub)}}
.sig .lg{{width:30px}}
.redbar{{height:7px;background:linear-gradient(90deg,var(--rojo),var(--rojo2))}}
/* modo PNG: tamano fijo, sin sombra ni margen */
html.png body{{padding:0;background:#fff;min-height:0;display:block}}
html.png .mid{{padding-bottom:0}}html.png .card{{width:540px;height:675px;border-radius:0;box-shadow:none}}
@media (max-width:420px){{.top{{height:330px}}.tree{{width:78%;margin-top:44px}}.h1{{font-size:42px}}.sig{{padding:14px 18px}}.msg{{font-size:18px}}.mid{{padding:18px 20px 0}}.wish{{font-size:19px}}}}
@media (prefers-reduced-motion:reduce){{.snow i,.tree .n,.tree .st{{animation:none}}}}
</style>
</head>
<body>
<main class="card" role="img" aria-label="Tarjeta de Navidad IAM™ 2027">
  <section class="top">
    <div class="brand"><img src="{GLOBITO}" alt="IAM™"><b>IAM<sup>™</sup></b></div>
    <div class="yr">2027</div>
    <div class="snow">{FLAKES}</div>
    {TREE}
    <div class="h1">Feliz <span>Navidad</span></div>
  </section>
  <section class="mid">
    <div class="k">{KICK}</div>
    <p class="msg">{MSG}</p>
    <p class="wish">{WISH}</p>
  </section>
  <footer class="sig">
    <img class="ph" src="{FOTO}" alt="Sandra Curvelo">
    <div class="who"><b>Sandra Curvelo y el equipo IAM™</b><span>Founder &amp; CSO · iamlatam.co</span></div>
    <img class="lg" src="{GLOBITO}" alt="IAM™">
  </footer>
  <div class="redbar"></div>
</main>
<script>if(location.search.indexOf('png')>-1)document.documentElement.classList.add('png');</script>
</body>
</html>
"""
VARIANTES = {
    # Base instalada: clientes con proyecto ejecutado o en curso
    "tarjeta-navidad-2027.html": (
        "Gracias por este 2026",
        "Gracias por abrirnos las puertas de tu empresa y de tu equipo, por creer en una nueva forma de trabajar y por construir con nosotros cada logro de este año. <b>Lo mejor que nos dejó 2026 fuiste tú.</b>",
        "Que 2027 llegue con salud, unión <span>y grandes sueños cumplidos.</span>"),
    # Cotizaciones sobre la mesa: aun no son clientes, gratitud por el tiempo y la conversacion
    "tarjeta-navidad-2027-conversaciones.html": (
        "Gracias por tu confianza",
        "Gracias por tu tiempo, por escucharnos y por abrirnos un espacio en tu agenda este año. <b>Cada conversación contigo nos dejó ideas y ganas de seguir creando.</b>",
        "Que 2027 llegue con salud, unión <span>y grandes planes cumplidos.</span>"),
}
for name, (k, m, w) in VARIANTES.items():
    out = ROOT / "contenido-linkedin" / name
    html = render(k, m, w)
    out.write_text(html, encoding="utf-8")
    print("ok", out, len(html))
