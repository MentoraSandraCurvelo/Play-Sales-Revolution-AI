"""Arma propuesta-iam-intelligence-ccb.html (propuesta IAE™ Comunicaciones, Cámara de Comercio de Bogotá).
Alcance: reunión con Andrés Téllez Luque, 10-dic-2026. Formato, cronograma, tablero, macroprocesos y simulador:
propuestas/coquecol/src-propuesta.html. Agentes en vivo: propuestas/drummond/poc-live.js con datos de data-propuesta-ccb.js."""
import base64, os, re, sys
here = os.path.dirname(os.path.abspath(__file__)); prop = os.path.dirname(here); root = os.path.dirname(prop)
sys.path.insert(0, os.path.join(prop, 'gobernanza'))
import slide_gobernanza as GOB
src = open(os.path.join(prop, 'coquecol', 'src-propuesta.html'), encoding='utf-8').read()
head = src.split('<main class="deck">', 1)[0]
s = src.split('</main>', 1)[1]
head = head.replace('<title>Coquecol × IAM™ Intelligence</title>', '<title>Propuesta CCB Comunicaciones</title>')
head = head.replace('</title>', '</title>\n<meta name="claude:search" content="Propuesta comercial en diapositivas de un programa de IA agéntica para el área de Comunicaciones de una cámara de comercio: equipos, mapa de calor, cinco agentes en vivo, gobernanza, cronograma de dos meses, inversión, simulador y forma de pago.">', 1)
head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="Propuesta IAM Intelligence™ para Comunicaciones de la Cámara de Comercio de Bogotá: 4 equipos, ≈30 personas, mínimo 5 agentes, gobernanza fase 1 y cronograma de 2 meses.">', head)
bd = open(os.path.join(prop, 'drummond', 'build_drummond.py'), encoding='utf-8').read()
LIVECSS = bd.split("LIVECSS = '''", 1)[1].split("'''", 1)[0]
LIVECSS = re.sub(r'(^|\n)\.c2', r'\1.cards2 .c2', LIVECSS)
EXTRA = '''
/* Inversión y valor, versión gerencial */
.iv{display:grid;grid-template-columns:minmax(0,.9fr) minmax(0,1.1fr);gap:20px;padding:10px 28px 0;align-items:stretch}
.iv-price{display:flex;flex-direction:column;justify-content:center;gap:6px;border-top:6px solid var(--red);background:#141414;padding:24px 26px}
.iv-price .lab,.vx-c .lab{font:700 14px var(--display);letter-spacing:3px;color:#FF5A5A}
.iv-price .v{font:700 clamp(46px,6vw,78px)/1 var(--display);color:#fff}
.iv-price .iva{font:700 22px var(--body);color:#CFCFCF}
.iv-inc{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.iv-inc span{display:flex;flex-direction:column;justify-content:center;gap:4px;background:#141414;border:1px solid #2E2E2E;padding:14px 16px;font-size:17px;color:#E4E4E7}
.iv-inc b{font:700 30px/1 var(--display);color:#fff}
#inversion.on .iv-inc span{animation:pocin .5s cubic-bezier(.2,.7,.2,1) both}
#inversion.on .iv-inc span:nth-child(2){animation-delay:.08s}#inversion.on .iv-inc span:nth-child(3){animation-delay:.16s}#inversion.on .iv-inc span:nth-child(4){animation-delay:.24s}#inversion.on .iv-inc span:nth-child(5){animation-delay:.32s}#inversion.on .iv-inc span:nth-child(6){animation-delay:.4s}
.iv-3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:0;margin:18px 28px 0;background:var(--red)}
.iv-3 div{padding:16px 20px;border-right:1px solid rgba(255,255,255,.3);display:flex;flex-direction:column;gap:4px}
.iv-3 div:last-child{border-right:0}
.iv-3 b{font:700 clamp(28px,3vw,40px)/1 var(--display);color:#fff}
.iv-3 span{font-size:17px;color:#FFE4E4}
.vx{display:grid;grid-template-columns:minmax(0,1fr) 40px minmax(0,1fr) 40px minmax(0,.8fr);align-items:stretch;margin-bottom:18px}
.vx-op{display:grid;place-items:center;font:700 36px var(--display);color:var(--red)}
.vx-c{background:#F7F7F8;border:1px solid #E4E4E7;border-top:6px solid #0A0A0A;padding:18px 20px;display:flex;flex-direction:column;gap:6px}
.vx-c.var{border-top-color:var(--red)}
.vx-c.tot{background:#0A0A0A;border-color:#0A0A0A;border-top-color:var(--red);color:#fff;justify-content:center}
.vx-c .lab{color:var(--red)}
.vx-c b{font:700 clamp(24px,2.6vw,34px)/1.1 var(--display);margin-bottom:4px}
.vx-c.tot b{color:#fff;font-size:clamp(28px,3vw,40px)}
.vx-c p{font-size:18px;color:#3F3F46;margin:0}
.vx-c.tot p{color:#D4D4D8}
.vx-note{margin-top:10px;font-size:18px;color:#3F3F46;padding-left:22px}
.vx-rule{margin-top:16px;font:700 19px var(--body);color:#8B0000;background:#FCE8E8;border-left:6px solid var(--red);padding:12px 16px}
@media (max-width:820px){
  .iv,.iv-3{grid-template-columns:1fr}.iv-3 div{border-right:0;border-bottom:1px solid rgba(255,255,255,.3)}
  .iv-inc{grid-template-columns:1fr 1fr}
  .vx{grid-template-columns:1fr}.vx-op{padding:4px 0}
}

.ccbname{font:700 20px/1.1 var(--display);color:#fff;letter-spacing:.2px}
.cover h1.ttl{display:flex;flex-direction:column;gap:4px;font-size:inherit;line-height:1}
.ttl .k{font:700 15px/1 var(--display);letter-spacing:5px;text-transform:uppercase;color:#FF4D4D;margin-bottom:10px}
.ttl .big{font:700 clamp(32px,4.3vw,56px)/1.04 var(--display);color:#fff;letter-spacing:-.5px}
.ttl .red{font:700 clamp(28px,3.6vw,46px)/1.08 var(--display);color:#E01B1B}
td.n .pc{display:inline-block;font:italic 400 14px/1.2 var(--body);color:#71717A;letter-spacing:0;white-space:nowrap}
.coqchip img.ccblogo{height:96px;width:auto}
@media (max-width:820px){.coqchip img.ccblogo{height:64px}}
.ttl .sub{font:400 clamp(20px,2vw,26px)/1.3 var(--body);color:#C9C9CF;margin-top:8px}
.strip.s5{grid-template-columns:repeat(5,minmax(0,1fr))}
.strip.s5 b{font-size:clamp(26px,3vw,38px)}
.strip b span{font:inherit;color:inherit}
.flow5{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:22px}
.flow5 div{position:relative;background:#F7F7F8;border-top:4px solid #0A0A0A;padding:10px 14px}
.flow5 div:not(:last-child)::after{content:'';position:absolute;right:-18px;top:50%;border:7px solid transparent;border-left:11px solid #C00000;transform:translateY(-50%)}
.flow5 small{display:block;font:700 14px var(--display);color:#C00000}
.flow5 b{display:block;font:700 19px var(--display);color:var(--ink)}
.flow5 span{font-size:15px;line-height:1.3;color:var(--fg2)}
.flow5 .hot{background:#0A0A0A;border-top-color:#C00000}.flow5 .hot b,.flow5 .hot span{color:#fff}.flow5 .hot small{color:#FF8A8A}
.pingpong{position:relative;font:700 16px var(--body);color:#C00000;padding-left:64px;min-height:22px}
.pingpong i{position:absolute;left:0;top:50%;width:52px;height:4px;background:#F0B0B0;transform:translateY(-50%)}
.pingpong i::after{content:'';position:absolute;top:-5px;left:0;width:14px;height:14px;border-radius:50%;background:#C00000}
#entendimos.on .pingpong i::after{animation:pp 1.6s ease-in-out infinite alternate}
@keyframes pp{to{left:38px}}
#entendimos.on .flow5 div{animation:pocin .55s cubic-bezier(.2,.7,.2,1) both}
#entendimos.on .flow5 div:nth-child(2){animation-delay:.25s}#entendimos.on .flow5 div:nth-child(3){animation-delay:.5s}#entendimos.on .flow5 div:nth-child(4){animation-delay:.75s}#entendimos.on .flow5 div:nth-child(5){animation-delay:1s}
.heat tr.grp td{background:#0A0A0A;color:#fff;font:700 14px var(--display);letter-spacing:.08em;text-align:left;padding:6px 10px}
@media (max-width:900px){.strip.s5{grid-template-columns:repeat(2,minmax(0,1fr))}.flow5{grid-template-columns:minmax(0,1fr);gap:10px}.flow5 div::after{display:none}}
@media (prefers-reduced-motion:reduce){#entendimos.on .flow5 div,#entendimos.on .pingpong i::after{animation:none}}
'''
head = head.replace('</style>', GOB.CSS + LIVECSS + EXTRA + open(os.path.join(here, 'sala-agentes.css'), encoding='utf-8').read() + '</style>', 1)
main = open(os.path.join(here, 'main-propuesta-ccb.html'), encoding='utf-8').read()
gob = GOB.body('⭕ Ninguna pieza, envío o comunicado sale sin la aprobación de una persona del equipo. Los agentes usan solo el manual de marca, datos aprobados y bases con autorización de tratamiento de datos.')
main = main.replace('{{GOBERNANZA}}', '<section class="slide reveal">\n  <div class="bar"><h2>Gobernanza de la IA · fase 1: adopción y recuperación</h2><span class="tag"><img src="{{GLOBITO}}" alt="">IAM Intelligence™ · CCB 2026</span></div>\n' + gob + '\n  <span class="pageno"></span>\n</section>')
n = main.count('<section class="slide')
head = re.sub(r'<b id="count">1 / \d+</b>', '<b id="count">1 / %d</b>' % n, head)

def cut(txt, a, b):
    i = txt.index(a); j = txt.index(b, i); return txt[:i] + txt[j:]
# Datos de la CCB en lugar de los de Coquecol
s = re.sub(r"  var P=\[.*?\];\n", '', s, count=1)
s = re.sub(r"  var FR=\[.*?\];\n", '', s, count=1)
s = cut(s, "  var W=[['14 dic'", "  var th=document.querySelector('#crono")
s = cut(s, "  var MP=[", "  var mpb=document.getElementById('mpb')")
data = open(os.path.join(here, 'data-propuesta-ccb.js'), encoding='utf-8').read()
s = s.replace("  var LBL=['','Bajo','Medio','Alto','Muy alto'], k=0;", data + "  var LBL=['','Bajo','Medio','Alto','Muy alto'], k=0;", 1)
s = s.replace("  P.forEach(function(r){\n", "  P.forEach(function(r){\n    if(r.length===1){ var g=document.createElement('tr'); g.className='grp'; g.innerHTML='<td colspan=\"6\">'+r[0]+'</td>'; tb.appendChild(g); return; }\n", 1)
s = s.replace("(r[2]==='Prueba de concepto'?'v4':r[2]==='Mentoría'?'v2':'v1')", "(/^Agente/.test(r[2])?'v4':r[2]==='Mentoría'?'v2':'v1')")
s = s.replace("(i===2?'Receso':'')", "''")
# Agentes en vivo
live = open(os.path.join(here, 'sala-agentes.js'), encoding='utf-8').read()
a = s.index("  /* Pruebas de concepto: pestañas */"); b = s.index("  /* Tablero tipo bolsa */")
s = s[:a] + "  var G='<span class=\"st g\"><i></i>', Y='<span class=\"st y\"><i></i>', R='<span class=\"st r\"><i></i>', E='</span>';\n" + live + '\n' + s[b:]
# Tablero y macroprocesos con los umbrales IAE™: 70 adoptada, 50 adoptando, menos crítica
s = s.replace("v>=70?['#2BD46A','#17853D','#5BE08C','#0F5C2A']:v>=40?", "v>=70?['#2BD46A','#17853D','#5BE08C','#0F5C2A']:v>=50?")
s = s.replace("PROCESOS '+m[0]", "'+m[0]")
s = s.replace("m[5]>=70?G+'Instalada'+E:m[5]>=40?Y+'Adoptando'+E:R+'Arrancando'+E", "m[5]>=70?G+'Adoptada'+E:m[5]>=50?Y+'Adoptando'+E:R+'Crítica'+E")
# Simulador de la CCB
a = s.index("  (function(){\n    var FIJO"); b = s.index("  var slides=[].slice.call")
s = s[:a] + "  SIM();\n" + s[b:]
s = s.replace("Recorrido automático por las 7 pruebas", "Recorrido automático por los 5 agentes")
for old in ["var P=[['Logística", "var FIJO=24600000", "Coquecol"]:
    assert old not in s, old
out = head + '<main class="deck">\n' + main + '\n</main>\n' + s
g = 'data:image/png;base64,' + base64.b64encode(open(os.path.join(root, 'marca', 'iam-globito.png'), 'rb').read()).decode()
out = out.replace('{{GLOBITO}}', g)
out = out.replace('{{CCBC}}', 'data:image/png;base64,' + base64.b64encode(open(os.path.join(root, 'marca', 'clientes', 'ccb-logo-color-transparente.png'), 'rb').read()).decode())
out = out.replace('{{CCBW}}', 'data:image/png;base64,' + base64.b64encode(open(os.path.join(root, 'marca', 'clientes', 'ccb-logo-blanco-transparente.png'), 'rb').read()).decode())
assert '{{' not in out, 'marcador sin reemplazar'
out = out.replace('⭕ ', '').replace('⭕️', '').replace('⭕', '').replace('⚠', '⚠︎')
assert '📎' not in out and 'Coquecol' not in out.split('<main')[1]
open(os.path.join(here, 'propuesta-iam-intelligence-ccb.html'), 'w', encoding='utf-8').write(out)
print('ok', n, 'diapositivas', len(out))
