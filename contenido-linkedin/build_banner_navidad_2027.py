# Banner de perfil LinkedIn · Navidad y próspero 2027 · misma estructura del banner del Mundial (Canva "Munidial IAM Banner Abril").
# Genera banner-navidad-2027.html y lo renderiza a imagenes/banner-navidad-2027.jpg (1584 x 396).
import base64, random, math, os, subprocess
here = os.path.dirname(os.path.abspath(__file__))
g = base64.b64encode(open(os.path.join(here, '..', 'marca', 'iam-globito.png'), 'rb').read()).decode()

random.seed(7)
snowL = ''.join(f'<circle cx="{random.randint(0,990)}" cy="{random.randint(0,396)}" r="{random.choice([1.2,1.6,2,2.6])}" fill="#fff" opacity="{random.choice([.16,.26,.38])}"/>' for _ in range(110))
pts = [(random.randint(1005,1584), random.randint(0,320)) for _ in range(140)]
pts = [(x,y) for x,y in pts if not (1025<x<1460 and 105<y<300)][:60]
snowR = ''.join(f'<circle cx="{x}" cy="{y}" r="{random.choice([1.5,2,2.8,3.4])}" fill="#fff" opacity="{random.choice([.45,.65,.85])}"/>' for x,y in pts)

def flake(x, y, s, o=.85):
    arms = ''.join(f'<g transform="rotate({a} {x} {y})"><line x1="{x}" y1="{y}" x2="{x}" y2="{y-s}"/><line x1="{x}" y1="{y-s*.55}" x2="{x-s*.25}" y2="{y-s*.8}"/><line x1="{x}" y1="{y-s*.55}" x2="{x+s*.25}" y2="{y-s*.8}"/></g>' for a in range(0, 360, 60))
    return f'<g stroke="#fff" stroke-width="{max(1.6,s/9):.1f}" stroke-linecap="round" opacity="{o}">{arms}</g>'

def orn(x, l, r, col, cap='#D4AF37'):
    y = l + r
    return (f'<line x1="{x}" y1="0" x2="{x}" y2="{l}" stroke="#E9D9A6" stroke-width="1.6"/>'
            f'<rect x="{x-r*.28}" y="{l-r*.18}" width="{r*.56}" height="{r*.3}" rx="2" fill="{cap}"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>'
            f'<ellipse cx="{x-r*.35}" cy="{y-r*.38}" rx="{r*.28}" ry="{r*.18}" fill="#fff" opacity=".55" transform="rotate(-30 {x-r*.35} {y-r*.38})"/>')

TX = 1515  # centro del árbol
tree = ''
for w, y in [(72,140),(98,188),(122,236),(146,284)]:
    tree += f'<path d="M{TX},{y-66} L{TX+w/2},{y} L{TX-w/2},{y} Z" fill="#0F5132"/>'
tree += f'<rect x="{TX-11}" y="284" width="22" height="36" fill="#5B3A1E"/>'
random.seed(3)
for _ in range(24):
    yy = random.randint(96, 280); half = 14 + (yy-74)/210*58
    xx = TX + random.uniform(-half*.8, half*.8)
    tree += f'<circle cx="{xx:.0f}" cy="{yy}" r="4" fill="{random.choice(["#FACC15","#fff","#FFD166","#C00000"])}"/>'
star = ' '.join(f'{TX+(20 if k%2==0 else 8)*math.cos(math.radians(-90+k*36)):.1f},{60+(20 if k%2==0 else 8)*math.sin(math.radians(-90+k*36)):.1f}' for k in range(10))
tree += f'<polygon points="{star}" fill="#FACC15" stroke="#fff" stroke-width="1.5"/>'

ground = ('<path d="M1000,342 C1080,322 1160,350 1250,334 C1340,318 1420,348 1500,330 C1540,322 1570,334 1584,330 L1584,396 L1000,396 Z" fill="#fff"/>'
          '<path d="M1000,360 C1100,346 1200,372 1320,356 C1420,344 1500,366 1584,354 L1584,396 L1000,396 Z" fill="#E4E4E7" opacity=".6"/>')

cap = ('<svg class="cap" viewBox="0 0 320 30" preserveAspectRatio="none"><path d="M2,26 C8,6 30,4 40,16 C48,6 64,8 72,20 L86,20 '
       'C94,6 114,4 124,16 C136,6 152,10 160,22 L172,22 C178,6 198,4 208,14 C222,4 246,6 254,16 C264,6 286,6 298,16 C306,8 318,14 318,26 Z" fill="#fff"/></svg>')

html = f'''<!doctype html><html><head><meta charset="utf-8"><title>Banner Navidad 2027</title><style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1584px;height:396px;overflow:hidden;font-family:Arial,'Arimo','Liberation Sans',sans-serif;background:#0A0A0A}}
.stage{{position:relative;width:1584px;height:396px}}
.bg{{position:absolute;inset:0}}
.L{{position:absolute;left:300px;top:30px;width:680px;border-left:4px solid #C00000;padding-left:30px}}
.wm{{display:flex;align-items:flex-start;gap:8px}}
.iam{{font-weight:700;font-size:150px;line-height:.9;color:#C00000;letter-spacing:-2px;position:relative}}
.cap{{position:absolute;left:-2px;top:2px;width:calc(100% + 4px);height:30px}}
.tm{{font-weight:700;font-size:34px;color:#C00000;margin-top:10px}}
.glob{{width:60px;height:60px;margin:16px 0 0 12px}}
.tag{{font-weight:700;font-size:30px;color:#fff;letter-spacing:.5px;margin-top:12px}}
.rule{{height:4px;background:#C00000;width:540px;margin:10px 0 14px}}
.pills{{display:flex;gap:8px;align-items:center}}
.pills em{{font-style:normal;font-weight:700;font-size:20px;color:#fff;margin-right:2px}}
.pills span{{background:#C00000;color:#fff;font-weight:700;font-size:17px;padding:8px 12px;border-radius:6px;white-space:nowrap;box-shadow:0 3px 0 #7A0000}}
.stats{{font-family:Calibri,'Carlito',sans-serif;font-size:22px;color:#E4E4E7;margin-top:14px}}
.stats b{{color:#fff}}
.R{{position:absolute;left:1036px;top:122px;width:400px;color:#fff}}
.R .f{{font-weight:700;font-size:47px;line-height:1;white-space:nowrap;text-shadow:0 3px 10px rgba(0,0,0,.35)}}
.R .y{{font-weight:700;font-size:38px;color:#FACC15;margin-top:6px;text-shadow:0 2px 8px rgba(0,0,0,.35)}}
.R .m{{font-family:Calibri,'Carlito',sans-serif;font-size:22px;margin-top:10px;line-height:1.2;white-space:nowrap}}
</style></head><body><div class="stage">
<svg class="bg" width="1584" height="396" viewBox="0 0 1584 396">
<defs><linearGradient id="rg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8E0000"/><stop offset=".6" stop-color="#C00000"/><stop offset="1" stop-color="#A30000"/></linearGradient>
<linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F5D76E"/><stop offset=".5" stop-color="#B8860B"/><stop offset="1" stop-color="#F5D76E"/></linearGradient></defs>
{snowL}
<rect x="1000" y="0" width="584" height="396" fill="url(#rg)"/>
<rect x="996" y="0" width="6" height="396" fill="url(#gold)"/>
{snowR}
{flake(1420,40,16,.75)}{flake(1572,170,12,.7)}{flake(1452,312,10,.6)}
{orn(1060,22,20,'#FACC15')}{orn(1135,50,15,'#fff')}{orn(1205,14,20,'#0A0A0A','#FACC15')}{orn(1275,40,16,'#FACC15')}{orn(1345,10,13,'#fff')}{orn(1400,30,0.01,'#C00000')}
{ground}{tree}
</svg>
<div class="L">
  <div class="wm"><div class="iam">IAM{cap}</div><div class="tm">™</div><img class="glob" src="data:image/png;base64,{g}" alt=""></div>
  <div class="tag">CONVIERTE INFLUENCIA EN INGRESOS</div>
  <div class="rule"></div>
  <div class="pills"><em>IAM™</em><span>Influence</span><span>Social</span><span>Ambassadors</span><span>Intelligence</span><span>Commercial</span></div>
  <div class="stats"><b>+1.500</b> profesionales &nbsp;·&nbsp; <b>+40</b> empresas &nbsp;·&nbsp; <b>7</b> países en Latinoamérica</div>
</div>
<div class="R"><div class="f">¡Feliz Navidad!</div><div class="y">y próspero 2027</div><div class="m">Que la IA trabaje para ti<br>y tu equipo venda más.</div></div>
</div></body></html>'''
html = html.replace(orn(1400,30,0.01,'#C00000'), '')
open(os.path.join(here, 'banner-navidad-2027.html'), 'w', encoding='utf-8').write(html)
js = ("const {chromium}=require('playwright');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:1584,height:396}});"
      f"await p.goto('file://{here}/banner-navidad-2027.html');await p.waitForTimeout(400);"
      f"await p.screenshot({{path:'{here}/imagenes/banner-navidad-2027.jpg',type:'jpeg',quality:92}});"
      "const o=await p.evaluate(()=>{const r=[...document.querySelectorAll('.pills span')].pop().getBoundingClientRect();return Math.round(r.right)});console.log('pills right',o);await b.close()})()")
subprocess.run(['node', '-e', js], check=True)
print('ok')
