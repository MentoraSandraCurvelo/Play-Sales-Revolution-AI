"""Arma la presentación IAM™ Intelligence para Drummond.
Toma el formato (estilos, navegación y scripts) de grupo-recordar/src-reunion-recordar.html,
pone el contenido de main-drummond.html, los datos de data-drummond.js y la diapositiva estándar de gobernanza,
y embebe el globito IAM™. Salida: iam-intelligence-drummond.html"""
import base64, os, re, sys
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(here)
sys.path.insert(0, os.path.join(root, 'gobernanza'))
import slide_gobernanza as GOB

tpl = open(os.path.join(root, 'grupo-recordar', 'src-reunion-recordar.html'), encoding='utf-8').read()
main = open(os.path.join(here, 'main-drummond.html'), encoding='utf-8').read()
data = open(os.path.join(here, 'data-drummond.js'), encoding='utf-8').read()

head, rest = tpl.split('<main class="deck">', 1)
script = rest.split('</main>', 1)[1]
head = head.replace('<title>Grupo Recordar × IAM™ Intelligence</title>', '<title>Drummond × IAM™ Intelligence</title>')
head = re.sub(r'<meta name="description" content="[^"]*">',
              '<meta name="description" content="IAM™ Intelligence para Drummond: lo que construimos en Embajadores de Marca 2025, 6 pruebas de concepto, índice de actividad de IA en vivo y gobernanza.">', head)
head = head.replace('</style>', GOB.CSS + '</style>', 1)
head = head.replace('<b id="count">1 / 9</b>', '<b id="count">1 / 13</b>')

# Reemplaza los datos de las pruebas de concepto, el índice por área y los macroprocesos
script = re.sub(r'  var POC=\[.*?\n  \];\n', lambda m: '', script, count=1, flags=re.S)
script = re.sub(r'  var FR=\[.*?\];\n', lambda m: '', script, count=1)
script = re.sub(r'  var MP=\[.*?\]\];\n', lambda m: '', script, count=1, flags=re.S)
script = script.replace("  var tabs=document.getElementById('poctabs')", data + "  var tabs=document.getElementById('poctabs')", 1)
# Reemplaza el render estático de las pruebas de concepto por la versión "en vivo" (poc-live.js)
live = open(os.path.join(here, 'poc-live.js'), encoding='utf-8').read()
a = script.index("  var tabs=document.getElementById('poctabs')"); b = script.index("  function semc")
script = script[:a] + live + '\n' + script[b:]
LIVECSS = '''
.lgrid{display:grid;grid-template-columns:minmax(0,1fr) 300px;gap:12px;align-items:stretch}
.lmain{display:grid;gap:8px;min-width:0}
.lprog{display:grid;grid-template-columns:minmax(0,1fr) 160px auto;gap:12px;align-items:center;font-size:15px;font-weight:700}
.lprog .lst{white-space:nowrap;overflow:hidden;text-overflow:ellipsis;color:var(--ink)}
.lbar{height:8px;background:#E4E4E7;border-radius:999px;overflow:hidden}.lbar i{display:block;height:100%;width:0;background:var(--red);transition:width .5s ease}
.lpc{color:#5A5A62;white-space:nowrap}
.tbl.live td{transition:opacity .4s ease,background .3s ease}
.tbl.live tr.pend td{opacity:.3}
.tbl.live tr.work td{background:#FFF1F1!important}
.tbl.live tr.work td:first-child{box-shadow:inset 5px 0 var(--red)}
.dots{color:var(--red);font-weight:700;font-size:14px}
.dots::after{content:"";animation:dots 1.2s steps(4) infinite}
@keyframes dots{0%{content:""}25%{content:"."}50%{content:".."}75%{content:"..."}}
.cons{background:#0A0A0A;color:#E6E6E6;padding:10px 12px;display:flex;flex-direction:column;gap:6px;min-height:250px;max-height:310px;overflow:hidden;border-left:5px solid var(--red)}
.cons .ch{font:700 13px var(--display);letter-spacing:2px;color:#FF5A5A}
.cons ol{list-style:none;margin:0;padding:0;display:grid;gap:4px;font-size:14px;line-height:1.3}
.cons li{animation:fadein .35s ease}
.cons time{color:#8A8A92;margin-right:8px;font-variant-numeric:tabular-nums}
.cons li.ok{color:#fff}.cons li.ok::first-letter{color:#2BD46A}
.cons li.end{color:#FF8A8A;font-weight:700}
.exec li{transition:opacity .45s ease,transform .45s ease}
.exec li.pend{opacity:0;transform:translateY(6px)}
.lv{display:inline-block;width:9px;height:9px;border-radius:50%;background:#fff;margin-right:8px;animation:lvb 1s ease-in-out infinite}
@keyframes lvb{50%{opacity:.25}}
@media (max-width:900px){.lgrid{grid-template-columns:minmax(0,1fr)}.cons{min-height:0;max-height:220px}.lprog{grid-template-columns:minmax(0,1fr) 90px auto}}
@media (prefers-reduced-motion:reduce){.lv,.dots::after,.cons li{animation:none}.exec li,.tbl.live td,.lbar i{transition:none}}
'''
head = head.replace('</style>', LIVECSS + '</style>', 1)
assert script.count('var POC=') == 1 and script.count('var FR=') == 1 and script.count('var MP=') == 1, 'datos mal reemplazados'

gob = GOB.body('⭕ En una operación minera, toda decisión de seguridad, ambiental, legal o con comunidades la firma una persona. Los agentes trabajan con fuentes de Drummond y citan cada dato.')
main = main.replace('{{GOBERNANZA}}', gob)

out = head + main + script
glob = 'data:image/png;base64,' + base64.b64encode(open(os.path.join(os.path.dirname(root), 'marca', 'iam-globito.png'), 'rb').read()).decode()
out = out.replace('{{GLOBITO}}', glob)
dr = 'data:image/png;base64,' + base64.b64encode(open(os.path.join(here, 'logo-drummond-dark.png'), 'rb').read()).decode()
out = out.replace('{{DRUMMOND}}', dr)
assert '{{' not in out, 'quedó un marcador sin reemplazar'
open(os.path.join(here, 'iam-intelligence-drummond.html'), 'w', encoding='utf-8').write(out)
print('ok', len(out))
