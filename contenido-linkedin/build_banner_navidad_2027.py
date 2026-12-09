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


def santa(tx, ty, k):
    """Papá Noel ejecutivo: gorro rojo IAM, gafas doradas, saco negro. Vector propio."""
    edge = "M84,160 C70,206 74,256 96,292 C108,312 122,326 136,336 Q144,346 150,348 Q156,346 164,336 C178,326 192,312 204,292 C226,256 230,206 216,160 C204,192 182,210 150,212 C118,210 96,192 84,160 Z"
    strands = ''.join(f'<path d="M{x},{y0} C{x+d},{y0+40} {x-d},{y0+80} {x+d*0.5},{y1}" stroke="#C9CBD1" stroke-width="2.2" fill="none" stroke-linecap="round" opacity=".9"/>'
                      for x, y0, y1, d in [(100,200,286,6),(116,214,312,-6),(132,222,330,5),(150,226,340,-4),(168,222,330,6),(184,214,312,-5),(200,200,286,6),(92,180,250,4),(208,180,250,-4)])
    curls = (f'<path d="{edge}" fill="#B9BBC2" transform="translate(0 6)"/>'
             f'<path d="{edge}" fill="url(#beard)"/>' + strands)
    return f'''<g transform="translate({tx} {ty}) scale({k})">
<ellipse cx="160" cy="190" rx="150" ry="160" fill="#2A0000" opacity=".55" filter="url(#blur2)"/>
<path d="M18,340 C24,300 60,284 100,280 L200,280 C240,284 276,300 282,340 Z" fill="#0A0A0A"/>
<path d="M100,280 L132,340 L110,340 L86,286 Z M200,280 L168,340 L190,340 L214,286 Z" fill="#26262B"/>
<path d="M141,300 L159,300 L163,340 L137,340 Z" fill="#C00000"/>
<ellipse cx="88" cy="168" rx="12" ry="18" fill="url(#skin)"/><ellipse cx="212" cy="168" rx="12" ry="18" fill="url(#skin)"/>
<ellipse cx="150" cy="168" rx="62" ry="70" fill="url(#skin)"/>
<circle cx="80" cy="146" r="20" fill="url(#beard)"/><circle cx="220" cy="146" r="20" fill="url(#beard)"/>
{curls}
<circle cx="116" cy="186" r="15" fill="#EF7D6B" opacity=".5"/><circle cx="184" cy="186" r="15" fill="#EF7D6B" opacity=".5"/>
<path d="M150,208 C136,196 112,198 100,212 C96,222 104,230 112,226 C118,214 134,212 150,216 C166,212 182,214 188,226 C196,230 204,222 200,212 C188,198 164,196 150,208 Z" fill="#E4E4E7"/>
<path d="M150,204 C136,192 112,194 100,208 C96,218 104,226 112,222 C118,210 134,208 150,212 C166,208 182,210 188,222 C196,226 204,218 200,208 C188,194 164,192 150,204 Z" fill="#fff"/>
<path d="M138,226 Q150,236 162,226" stroke="#8E2A20" stroke-width="4" fill="none" stroke-linecap="round"/>
<ellipse cx="150" cy="190" rx="14" ry="12" fill="#E98C78"/><ellipse cx="145" cy="185" rx="5" ry="3.5" fill="#fff" opacity=".6"/>
<path d="M114,166 Q126,156 138,166" stroke="#3F2A1E" stroke-width="4.5" fill="none" stroke-linecap="round"/>
<path d="M162,166 Q174,156 186,166" stroke="#3F2A1E" stroke-width="4.5" fill="none" stroke-linecap="round"/>
<circle cx="126" cy="166" r="20" fill="#fff" fill-opacity=".08" stroke="#D4AF37" stroke-width="4"/>
<circle cx="174" cy="166" r="20" fill="#fff" fill-opacity=".08" stroke="#D4AF37" stroke-width="4"/>
<path d="M146,164 Q150,158 154,164" stroke="#D4AF37" stroke-width="4" fill="none"/>
<path d="M106,162 L90,156 M194,162 L210,156" stroke="#D4AF37" stroke-width="3.5"/>
<path d="M104,140 C112,130 132,128 140,136 C128,138 116,140 104,146 Z" fill="#fff"/>
<path d="M196,140 C188,130 168,128 160,136 C172,138 184,140 196,146 Z" fill="#fff"/>
<path d="M78,112 C84,40 150,12 214,30 C250,40 272,70 276,118 L262,124 C256,92 240,70 214,62 C236,90 232,110 226,112 Z" fill="url(#hat)" stroke="#5C0000" stroke-width="3"/>
<path d="M96,96 C108,52 150,30 196,34" stroke="#FF5A5A" stroke-width="6" fill="none" stroke-linecap="round" opacity=".55"/>
<path d="M214,62 C240,70 256,92 262,124" stroke="#7A0000" stroke-width="3" fill="none" opacity=".6"/>
<rect x="66" y="98" width="168" height="34" rx="17" fill="url(#fur)"/>
<circle cx="270" cy="132" r="22" fill="url(#fur)"/>
</g>'''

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

random.seed(11)
bokeh = ''.join(f'<circle cx="{random.randint(1010,1580)}" cy="{random.randint(0,396)}" r="{random.randint(8,26)}" fill="{random.choice(["#F5D76E","#fff","#FF6B6B"])}" opacity="{random.choice([.12,.18,.25])}" filter="url(#blur)"/>' for _ in range(22))
def spark(x,y,r):
    return f'<path d="M{x},{y-r} Q{x},{y} {x+r},{y} Q{x},{y} {x},{y+r} Q{x},{y} {x-r},{y} Q{x},{y} {x},{y-r} Z" fill="#F5D76E"/>'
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
.R{{position:absolute;left:1034px;top:118px;width:330px;color:#fff}}
.R .f{{font-weight:700;font-size:41px;line-height:1;white-space:nowrap;text-shadow:0 3px 10px rgba(0,0,0,.35)}}
.R .y{{font-weight:700;font-size:33px;color:#F5D76E;margin-top:6px;text-shadow:0 2px 8px rgba(0,0,0,.35)}}
.R .m{{font-family:Calibri,'Carlito',sans-serif;font-size:21px;margin-top:10px;line-height:1.25;white-space:nowrap}}
</style></head><body><div class="stage">
<svg class="bg" width="1584" height="396" viewBox="0 0 1584 396">
<defs><linearGradient id="rg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#8E0000"/><stop offset=".6" stop-color="#C00000"/><stop offset="1" stop-color="#A30000"/></linearGradient>
<radialGradient id="rg2" cx=".78" cy=".55" r=".75"><stop offset="0" stop-color="#D90000"/><stop offset=".55" stop-color="#A80000"/><stop offset="1" stop-color="#5C0000"/></radialGradient><linearGradient id="hat" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F01515"/><stop offset="1" stop-color="#9E0000"/></linearGradient><radialGradient id="skin" cx=".45" cy=".4" r=".7"><stop offset="0" stop-color="#FAD7BD"/><stop offset="1" stop-color="#E9A988"/></radialGradient><radialGradient id="beard" cx=".4" cy=".35" r=".75"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#E4E4E7"/></radialGradient><linearGradient id="fur" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#FFFFFF"/><stop offset="1" stop-color="#D4D4D8"/></linearGradient><filter id="blur"><feGaussianBlur stdDeviation="6"/></filter><filter id="blur2" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="22"/></filter><linearGradient id="gold" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F5D76E"/><stop offset=".5" stop-color="#B8860B"/><stop offset="1" stop-color="#F5D76E"/></linearGradient></defs>
{snowL}
<rect x="1000" y="0" width="584" height="396" fill="url(#rg2)"/>
{bokeh}
<path d="M1180,396 L1584,40 L1584,70 L1214,396 Z" fill="url(#gold)" opacity=".35"/><path d="M1240,396 L1584,96 L1584,108 L1254,396 Z" fill="#0A0A0A" opacity=".35"/>
<rect x="996" y="0" width="6" height="396" fill="url(#gold)"/>
{snowR}
{spark(1050,300,9)}{spark(1290,92,7)}{spark(1250,330,6)}
{orn(1070,16,17,'#D4AF37')}{orn(1135,40,13,'#0A0A0A','#D4AF37')}{orn(1195,8,15,'#fff')}{orn(1400,30,0.01,'#C00000')}
{santa(1312,86,.9)}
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
