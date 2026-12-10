"""Arma iam-intelligence-ccb.html (reunión exploratoria IAE™ con la Cámara de Comercio de Bogotá, 10-dic-2026).
Formato y estilos: propuestas/coquecol/src-propuesta.html. Apertura: slide_tablero y slide_ecosistema (Drummond).
Pruebas de concepto en vivo: propuestas/drummond/poc-live.js con datos de data-ccb.js. Gobernanza estándar."""
import base64, os, re, sys
here = os.path.dirname(os.path.abspath(__file__)); prop = os.path.dirname(here); root = os.path.dirname(prop)
sys.path.insert(0, os.path.join(prop, 'gobernanza')); sys.path.insert(0, os.path.join(prop, 'drummond'))
import slide_gobernanza as GOB, slide_tablero as TB, slide_ecosistema as EC
src = open(os.path.join(prop, 'coquecol', 'src-propuesta.html'), encoding='utf-8').read()
head = src.split('<main class="deck">', 1)[0]
script_coq = src.split('</main>', 1)[1]
head = head.replace('<title>Coquecol × IAM™ Intelligence</title>', '<title>CCB × IAM™ Intelligence</title>')
head = head.replace('</title>', '</title>\n<meta name="claude:search" content="Presentación ejecutiva en diapositivas sobre IA empresarial medida por áreas. Muestra cifras públicas, un caso medido, un mapa de calor de áreas candidatas, tres agentes de IA trabajando en vivo con pausa y repetición, un tablero tipo bolsa y un plan de gobernanza. También llamada deck, menú de reunión o pitch.">', 1)
head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="Reunión exploratoria IAE™ con la Cámara de Comercio de Bogotá: índice de IA empresarial por áreas, caso medido, áreas candidatas y 3 pruebas de concepto en vivo.">', head)
bd = open(os.path.join(prop, 'drummond', 'build_drummond.py'), encoding='utf-8').read()
LIVECSS = bd.split("LIVECSS = '''", 1)[1].split("'''", 1)[0]
LIVECSS = re.sub(r'(^|\n)\.c2', r'\1.cards2 .c2', LIVECSS)
EXTRA = '''
.strip b span{font:inherit;color:inherit}
.conf .big{font-size:clamp(34px,3.6vw,48px);white-space:nowrap}
.scale{display:grid;border:1px solid var(--line);background:#fff}
.scale .sh,.scale .sr{display:grid;grid-template-columns:minmax(0,190px) minmax(0,1fr) minmax(0,250px);gap:18px;align-items:center;padding:10px 16px;border-bottom:1px solid var(--line)}
.scale .sh{background:var(--ink);color:#fff;font:700 14px var(--display);letter-spacing:.06em;padding:9px 16px}
.scale .sr:last-child{border-bottom:0}
.scale .sr>b{font:700 clamp(30px,3.4vw,42px)/1 var(--display);color:var(--red);white-space:nowrap}
.scale .sr>b span{font:inherit;color:inherit}
.scale .sr p{font-size:17px;color:var(--fg2)}
.scale .sr p strong{color:var(--ink)}
.scale .poc{justify-self:start;background:var(--red-soft);border:1px solid #F0B0B0;color:var(--red-deep);font-weight:700;font-size:15px;padding:6px 10px}
#escala.on .sr{animation:pocin .6s cubic-bezier(.2,.7,.2,1) both}
#escala.on .sr:nth-child(3){animation-delay:.12s}#escala.on .sr:nth-child(4){animation-delay:.24s}#escala.on .sr:nth-child(5){animation-delay:.36s}#escala.on .sr:nth-child(6){animation-delay:.48s}
@media (max-width:760px){.scale .sh{display:none}.scale .sr{grid-template-columns:minmax(0,1fr);gap:6px}}
@media (prefers-reduced-motion:reduce){#escala.on .sr{animation:none}}
.trz{display:grid;grid-template-columns:minmax(0,1.35fr) minmax(0,1fr);gap:22px;align-items:start}
.trzmap{background:#F7F7F8;border:1px solid var(--line);padding:12px 14px}
.trzctl{display:flex;justify-content:space-between;align-items:center;gap:10px;font-size:15px;font-weight:700;color:var(--ink)}
.trzctl button{font:700 14px var(--body);background:var(--ink);color:#fff;border:0;padding:7px 14px;cursor:pointer}
.trzmap svg{width:100%;height:auto;display:block}
.trzmap .tn circle{fill:#fff;stroke:#A1A1AA;stroke-width:4;transition:fill .4s,stroke .4s}
.trzmap .tn .tnum{font:700 22px Arial,'Arimo',sans-serif;text-anchor:middle;fill:#6B6B6B}
.trzmap .tn .tlab{font:700 17px Arial,'Arimo',sans-serif;text-anchor:middle;fill:#0A0A0A}
.trzmap .tn.ok circle{fill:#0A0A0A;stroke:#0A0A0A}.trzmap .tn.ok .tnum,.trzmap .tn.human .tnum,.trzmap .tn.alert .tnum{fill:#fff}
.trzmap .tn.alert circle{fill:#C00000;stroke:#C00000;animation:trzp 1.1s ease-out 3}
.trzmap .tn.alert .tlab{fill:#C00000}
.trzmap .tn.human circle{fill:#C00000;stroke:#0A0A0A;stroke-width:6}
@keyframes trzp{0%{stroke-width:4;stroke-opacity:1}100%{stroke-width:30;stroke-opacity:0}}
#trztok{transition:fill .3s,opacity .4s;filter:drop-shadow(0 0 6px rgba(192,0,0,.55))}#trztok.red{fill:#FF3B3B}
.trzlog h3{font:700 18px var(--display);margin:0 0 8px;color:var(--ink)}
.trzlog ol{list-style:none;margin:0;padding:0;display:grid;gap:6px}
.trzlog li{display:grid;grid-template-columns:70px minmax(0,1fr);gap:10px;border-left:4px solid #0A0A0A;background:#fff;border-top:1px solid var(--line);border-right:1px solid var(--line);border-bottom:1px solid var(--line);padding:6px 10px;animation:pocin .45s cubic-bezier(.2,.7,.2,1) both}
.trzlog li.r{border-left-color:#C00000;background:#FDECEC}.trzlog li.h{border-left-color:#C00000}
.trzlog time{font:700 14px var(--display);color:#6B6B6B;padding-top:2px}
.trzlog b{font:700 16px var(--display);color:var(--ink)}.trzlog li.r b{color:#C00000}
.trzlog p{font-size:15px;line-height:1.3;margin:2px 0;color:var(--fg2)}
.trzlog .tm{display:grid;gap:2px}.trzlog code{font:14px ui-monospace,Consolas,monospace;color:#C00000;background:#F7F7F8;padding:0 4px;justify-self:start}
.trzlog h3 small{display:block;font:400 14px var(--body);color:#6B6B6B;margin-top:2px}
.trzout{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin-top:14px}
.trzout div{border-top:4px solid #C00000;background:#F7F7F8;padding:10px 14px}.trzout b{display:block;font:700 18px var(--display);color:var(--ink)}.trzout span{font-size:15px;color:var(--fg2)}
@media (max-width:900px){.trz,.trzout{grid-template-columns:minmax(0,1fr)}}
@media (prefers-reduced-motion:reduce){.trzmap .tn.alert circle,.trzlog li{animation:none}}
.ebit{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:26px;margin-top:12px}
.ebit div{position:relative;background:#F7F7F8;border-top:4px solid #0A0A0A;padding:8px 14px}
.ebit div:not(:last-child)::after{content:'';position:absolute;right:-20px;top:50%;border:8px solid transparent;border-left:12px solid #C00000;transform:translateY(-50%)}
.ebit div.k{background:#0A0A0A;border-top-color:#C00000}.ebit div.k b,.ebit div.k span{color:#fff}.ebit div.k small{color:#FF8A8A}
.ebit small{display:block;font:700 14px var(--display);letter-spacing:.05em;color:#C00000;text-transform:uppercase}
.ebit b{display:block;font:700 20px var(--display);color:var(--ink)}.ebit span{font-size:16px;line-height:1.3;color:var(--fg2)}
#escala.on .ebit div{animation:pocin .6s cubic-bezier(.2,.7,.2,1) both}#escala.on .ebit div:nth-child(2){animation-delay:.6s}#escala.on .ebit div:nth-child(3){animation-delay:1.2s}
@media (max-width:760px){.ebit{grid-template-columns:minmax(0,1fr)}.ebit div::after{display:none}}
@media (prefers-reduced-motion:reduce){#escala.on .ebit div{animation:none}}
.ccbname{font:700 20px/1.1 var(--display);color:#fff;letter-spacing:.2px}
.strip.s5{grid-template-columns:repeat(5,minmax(0,1fr))}
.strip.s5 b{font-size:clamp(26px,3vw,38px)}
.cbars{display:grid;gap:8px;max-width:760px}
.cbars div{display:grid;grid-template-columns:170px minmax(0,1fr) 60px;gap:12px;align-items:center;font-size:17px}
.cbars i{display:block;height:20px;background:#A1A1AA;width:0;transition:width 1.4s cubic-bezier(.2,.7,.2,1)}
.cbars .on i{background:var(--red)}
.on .cbars i,.reveal.on .cbars i{width:var(--w)}
.cbars b{font:700 22px var(--display);color:var(--red);text-align:right}
@media (max-width:900px){.strip.s5{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (prefers-reduced-motion:reduce){.cbars i{width:var(--w);transition:none}}
'''
head = head.replace('</style>', GOB.CSS + TB.CSS + EC.CSS + LIVECSS + EXTRA + '</style>', 1)
main = open(os.path.join(here, 'main-ccb.html'), encoding='utf-8').read()
tag = 'IAM Intelligence™ · Drummond 2026'
main = main.replace('{{TABLERO}}', TB.BODY.replace(tag, 'IAM Intelligence™ · CCB 2026'))
main = main.replace('{{ECOSISTEMA}}', EC.BODY.replace(tag, 'IAM Intelligence™ · CCB 2026'))
gob = GOB.body('⭕ Toda decisión sobre registros públicos, datos de empresarios o comunicación institucional la firma una persona. Los agentes trabajan con fuentes oficiales de la CCB y protegen los datos personales.')
main = main.replace('{{GOBERNANZA}}', '<section class="slide reveal">\n  <div class="bar"><h2>Plan de gobernanza de la IA: primero adopción, después gobernanza</h2><span class="tag"><img src="{{GLOBITO}}" alt="">IAM Intelligence™ · CCB 2026</span></div>\n' + gob + '\n  <span class="pageno"></span>\n</section>')
n = main.count('<section class="slide')
head = re.sub(r'<b id="count">1 / \d+</b>', '<b id="count">1 / %d</b>' % n, head)
# Script: piezas genéricas del deck Coquecol + mapa de calor + tablero en vivo + pruebas en vivo
s = script_coq
s = re.sub(r"  var P=\[.*?\];\n", '', s, count=1)
s = re.sub(r"  var FR=\[.*?\];\n", '', s, count=1)
a = s.index("  var W=[['14 dic'"); b = s.index("  function fmt(n)"); s = s[:a] + s[b:]   # sin cronograma
data = open(os.path.join(here, 'data-ccb.js'), encoding='utf-8').read()
s = s.replace("  var LBL=['','Bajo','Medio','Alto','Muy alto'], k=0;", data + "  var LBL=['','Bajo','Medio','Alto','Muy alto'], k=0;", 1)
s = s.replace("r[2]==='Mentoría'?'v2':'v1'", "r[2]==='Mentoría'?'v2':r[2]==='Fase 2'?'v1':'v0'")
live = open(os.path.join(prop, 'drummond', 'poc-live.js'), encoding='utf-8').read()
live = live.replace("chip('.matt','📎 '+a,'att')", "chip('.matt','Adjunto · '+a,'att')")
live = re.sub(r"  var KPI=\[.*?\];\n", "  var KPI=[];\n", live, count=1)
a = s.index("  /* Pruebas de concepto: pestañas */"); b = s.index("  /* Tablero tipo bolsa */")
s = s[:a] + live + '\n' + s[b:]
a = s.index("  /* Macroprocesos */"); b = s.index("  (function(){\n    var FIJO"); c = s.index("  var slides=[].slice.call")
s = s[:a] + s[c:]   # sin macroprocesos ni simulador
s = s.replace("Recorrido automático por las 7 pruebas", "Recorrido automático por las 3 pruebas")
k = s.rindex('</script>'); s = s[:k] + TB.JS + EC.JS + s[k:]
out = head + '<main class="deck">\n' + main + '\n</main>\n' + s
g = 'data:image/png;base64,' + base64.b64encode(open(os.path.join(root, 'marca', 'iam-globito.png'), 'rb').read()).decode()
out = out.replace('{{GLOBITO}}', g)
assert '{{' not in out, 'marcador sin reemplazar'
out = out.replace('⭕ ', '').replace('⭕️', '').replace('⭕', '').replace('⚠', '⚠\ufe0e')
assert '📎' not in out
open(os.path.join(here, 'iam-intelligence-ccb.html'), 'w', encoding='utf-8').write(out)
print('ok', n, 'diapositivas', len(out))
