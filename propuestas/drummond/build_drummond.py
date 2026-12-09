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
head = head.replace('<b id="count">1 / 9</b>', '<b id="count">1 / 14</b>')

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
.phead .pctl{display:flex;gap:8px;align-items:center;flex-wrap:wrap}
.pbtn{font:700 15px var(--display);background:#fff;color:#0A0A0A;border:0;border-radius:4px;padding:7px 14px;cursor:pointer;min-height:36px}
.pbtn:hover{background:#FFE3E3}.pbtn:focus-visible{outline:3px solid #FF5A5A;outline-offset:2px}
.pbtn:disabled{opacity:.45;cursor:default;background:#fff}
.ppanel.paused .lv{animation:none;opacity:.4}.ppanel.paused .dots::after{animation:none;content:"..."}
.ppanel.paused .lprog .lst::before{content:"EN PAUSA · ";color:var(--red)}
.flow{display:grid;grid-template-columns:repeat(7,minmax(118px,1fr));gap:0;overflow-x:auto;background:#F7F7F8;border:1px solid #E4E4E7;padding:12px 8px}
.fn{position:relative;padding:8px 10px 8px;margin:0 6px;border:2px solid #E4E4E7;border-radius:8px;background:#fff;display:grid;gap:3px;transition:border-color .4s,background .4s,box-shadow .4s}
.fn+.fn::before{content:"";position:absolute;left:-14px;top:24px;width:12px;height:2px;background:#C9C9CF}
.fn .fk{font:700 13px var(--display);color:#8A8A92}
.fn b{font:700 16px var(--display);color:#0A0A0A;line-height:1.15}
.fn small{font-size:14px;color:#45454B;line-height:1.25}
.fn.done{border-color:#1E9E4A}.fn.done .fk{color:#1E9E4A}.fn.done .fk::after{content:" ✓"}
.fn.done+.fn::before{background:#1E9E4A}
.fn.on{border-color:var(--red);background:#FFF1F1;box-shadow:0 0 0 4px rgba(192,0,0,.12);animation:fnp 1.4s ease-in-out infinite}
.fn.on .fk{color:var(--red)}
.fn.fh{border-style:dashed}
.fn.wait{border-color:var(--red);border-style:solid;background:#0A0A0A}.fn.wait b,.fn.wait small{color:#fff}.fn.wait .fk{color:#FF5A5A}.fn.wait .fk::after{content:" · ESPERANDO"}
@keyframes fnp{50%{box-shadow:0 0 0 8px rgba(192,0,0,.05)}}
.flow{grid-template-columns:repeat(var(--nf,6),minmax(112px,1fr))}
.stage{display:grid;grid-template-columns:210px minmax(0,1fr) 270px;gap:12px;align-items:stretch}
.agent{background:#0A0A0A;color:#fff;padding:14px 14px 16px;display:flex;flex-direction:column;align-items:center;text-align:center;gap:6px;border-left:5px solid var(--red)}
.orbw{width:92px;height:92px}.orb{width:100%;height:100%;overflow:visible}
.orb .ring{transform-origin:50px 50px;animation:ring 2.2s ease-out infinite}
@keyframes ring{0%{transform:scale(.9);opacity:.9}100%{transform:scale(1.15);opacity:0}}
.orb .eyes{transform-origin:50px 44px;animation:blink 4.5s infinite}
@keyframes blink{0%,94%,100%{transform:scaleY(1)}96%{transform:scaleY(.1)}}
.orb .mouth rect{transform-box:fill-box;transform-origin:center}
.agent.talk .orb .mouth rect{animation:talk .35s ease-in-out infinite alternate}
.agent.talk .orb .mouth rect:nth-child(2){animation-delay:.1s}.agent.talk .orb .mouth rect:nth-child(3){animation-delay:.2s}
@keyframes talk{to{transform:scaleY(.35)}}
.agent.wait .orb .ring{animation:none;opacity:1;stroke:#fff}
.agent .an{font:700 16px var(--display);margin-top:4px}
.agent .ast{font:700 12px var(--display);letter-spacing:1.5px;text-transform:uppercase;color:#FF5A5A}
.agent.wait .ast{color:#fff;background:var(--red);padding:3px 8px}
.say{background:#fff;color:#0A0A0A;font-size:16px;line-height:1.35;padding:10px 12px;border-radius:10px;margin:6px 0 0;position:relative;text-align:left;min-height:90px}
.say::before{content:"";position:absolute;top:-8px;left:50%;margin-left:-8px;border:8px solid transparent;border-top:0;border-bottom-color:#fff}
.say:empty{visibility:hidden}.say.in{animation:fadein .4s ease}
.ws{display:grid;gap:8px;min-width:0;align-content:start}
.fleet{width:100%;height:auto;display:block;border:1px solid #E4E4E7}
.fleet .fl{font:14px Calibri,'Carlito',sans-serif;fill:#45454B}.fleet .fc{font:700 15px Arial,'Arimo',sans-serif;fill:#0A0A0A}.fleet .ft{fill:#C00000}
.win{border:1px solid #D4D4D8;border-radius:8px;overflow:hidden;background:#fff;box-shadow:0 6px 18px rgba(0,0,0,.08);display:flex;flex-direction:column;min-height:300px}
.wbar{display:flex;align-items:center;gap:6px;background:#F4F4F5;border-bottom:1px solid #E4E4E7;padding:7px 10px}
.wbar i{width:10px;height:10px;border-radius:50%;background:#D4D4D8}.wbar i:first-child{background:var(--red)}
.wapp{font:700 14px var(--display);color:#3F3F46;margin-left:6px;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.wbody{padding:12px 14px;font-size:16px;position:relative;flex:1}.wbody.in{animation:fadein .45s ease}
.mail .mh{display:flex;flex-wrap:wrap;gap:4px 16px;font-size:15px;color:#52525B;border-bottom:1px solid #E4E4E7;padding-bottom:8px;margin-bottom:8px}
.mail .msub{flex-basis:100%;font:700 17px var(--display);color:#0A0A0A}
.mail .mbody{margin:0 0 8px;font-size:16px;line-height:1.45;color:#18181B}
.mail .mrep{background:#FFF5F5;border-left:4px solid var(--red);padding:8px 10px;margin-top:6px}
.mail .mrl{display:block;font:700 12px var(--display);letter-spacing:1.5px;color:var(--red);text-transform:uppercase;margin-bottom:4px}
.mail .mrt{margin:0;font-size:16px;line-height:1.45;min-height:1.4em}
.mail.chat .mbody{display:inline-block;background:#F4F4F5;border-radius:12px 12px 12px 2px;padding:8px 12px;max-width:85%}
.mail.chat .mrep{border-left:0;border-radius:12px 12px 2px 12px;margin-left:auto;max-width:88%}
.chip{display:inline-block;font-size:14px;font-weight:700;padding:4px 10px;border-radius:999px;margin:6px 6px 0 0;animation:fadein .35s ease}
.chip.ok{background:#E8F7EE;color:#146C34}.chip.att{background:#F4F4F5;color:#3F3F46}.chip.wait{background:#0A0A0A;color:#fff}
.chip.warn{background:#FFF4D6;color:#7A5200}.chip.route{background:#FFF1F1;color:#A00000}
.doc{position:relative}.doc .dt{display:block;font:700 17px var(--display);margin-bottom:8px}
.doc .dl{margin:0;padding-left:20px;display:grid;gap:5px;position:relative}
.doc .dl li{font-size:16px;color:#A1A1AA;transition:color .3s,background .3s;padding:2px 4px}
.doc .dl li.read{color:#18181B}.doc .dl li.hl{background:#FFF1A8;font-weight:700}
.doc .scan{position:absolute;left:0;right:0;top:30px;height:24px;background:linear-gradient(90deg,rgba(192,0,0,0),rgba(192,0,0,.16),rgba(192,0,0,0));border-top:2px solid var(--red);transition:top .45s ease,height .3s,opacity .4s;pointer-events:none}
.cards2{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:8px}
.c2{border:1px solid #E4E4E7;border-radius:6px;padding:8px 10px;display:flex;flex-direction:column;gap:3px;transition:border-color .3s,box-shadow .3s}
.c2.act{border-color:var(--red);box-shadow:0 0 0 3px rgba(192,0,0,.12)}
.c2 .cch{font:700 12px var(--display);letter-spacing:1px;text-transform:uppercase;color:var(--red)}
.c2 .cwho{font-size:14px;color:#52525B}
.c2 .ctx{margin:0;font-size:15px;line-height:1.35;min-height:3.9em;color:#18181B}
.c2 .chip{font-size:13px;padding:3px 8px;margin:4px 4px 0 0}
.feed{list-style:none;margin:0;padding:0;display:grid;gap:6px}
.feed li{display:grid;grid-template-columns:120px minmax(0,1fr) auto;gap:10px;align-items:center;border:1px solid #E4E4E7;border-radius:6px;padding:6px 10px;animation:fadein .4s ease}
.feed li.alert{border-color:var(--red);box-shadow:0 0 0 3px rgba(192,0,0,.15);background:#FFF5F5}
.feed .fs{font:700 13px var(--display);color:#52525B;text-transform:uppercase;letter-spacing:.5px}.feed .fx{font-size:15px}
.tag{font-size:13px;font-weight:700;padding:3px 9px;border-radius:999px;white-space:nowrap}
.tag.pend{color:var(--red);background:#FFF1F1}.tag.pos{background:#E8F7EE;color:#146C34}.tag.neu{background:#F4F4F5;color:#3F3F46}.tag.neg{background:#C00000;color:#fff}
.fkpi{margin-top:10px;font-size:16px}.fkpi b{font:700 20px var(--display)}.fkpi .pos{color:#146C34}.fkpi .neg{color:var(--red)}
.bt{display:block;font:700 17px var(--display);margin-bottom:10px}
.bars2{display:grid;gap:10px}.b2{display:grid;grid-template-columns:110px minmax(0,1fr) 90px;gap:10px;align-items:center;font-size:15px}
.b2 i{display:block;height:22px;background:#A1A1AA;width:0;transition:width 1.2s ease;border-radius:3px}.bars2.go .b2 i{width:var(--w)}
.b2.hi i{background:var(--red)}.b2 em{font:700 16px var(--display);font-style:normal;text-align:right}
.bnote{margin:10px 0 0;font-size:16px;font-weight:700;color:#0A0A0A;min-height:1.4em}
.tiles{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:10px}
.tl{border:1px solid #E4E4E7;border-top:4px solid #A1A1AA;padding:10px 12px;opacity:.15;transform:translateY(6px);transition:opacity .45s,transform .45s}
.tl.in{opacity:1;transform:none}.tl.g{border-top-color:#1E9E4A}.tl.y{border-top-color:#E5A800}.tl.r{border-top-color:var(--red)}
.tl b{display:block;font:700 30px var(--display);line-height:1.1}.tl span{font-size:15px;color:#3F3F46}
.cmt{list-style:none;margin:0;padding:0;display:grid;gap:8px}
.cmt li{display:grid;grid-template-columns:16px minmax(0,1fr) 120px 140px;gap:10px;align-items:center;border:1px solid #E4E4E7;padding:8px 10px;opacity:.15;transition:opacity .45s}
.cmt li.in{opacity:1}.cmt i{width:14px;height:14px;border-radius:50%;background:#A1A1AA}
.cmt li.g i{background:#1E9E4A}.cmt li.y i{background:#E5A800}.cmt li.r i{background:var(--red)}
.cmt li span{font-size:16px;font-weight:700}.cmt li em{font-style:normal;font-size:14px;color:#52525B}.cmt li b{font-size:15px;text-align:right}
.cmt li.r b{color:var(--red)}
.rep .rl{margin:0;padding-left:20px;display:grid;gap:6px}.rep .rl li{font-size:16px;line-height:1.4;min-height:1.4em}
@media (max-width:1100px){.stage{grid-template-columns:180px minmax(0,1fr)}.stage .cons{grid-column:1/-1;max-height:180px}}
@media (max-width:760px){.stage{grid-template-columns:minmax(0,1fr)}.cards2{grid-template-columns:minmax(0,1fr)}.feed li{grid-template-columns:minmax(0,1fr)}.cmt li{grid-template-columns:16px minmax(0,1fr)}.cmt li em,.cmt li b{grid-column:2;text-align:left}.say{min-height:0}}
@media (max-width:900px){.lgrid{grid-template-columns:minmax(0,1fr)}.cons{min-height:0;max-height:220px}.lprog{grid-template-columns:minmax(0,1fr) 90px auto}}
@media (prefers-reduced-motion:reduce){.lv,.dots::after,.cons li,.fn.on,.orb .ring,.orb .eyes,.agent.talk .orb .mouth rect,.say.in,.wbody.in,.chip,.feed li{animation:none}.b2 i,.tl,.cmt li{transition:none}.exec li,.tbl.live td,.lbar i{transition:none}}
'''
head = head.replace('</style>', LIVECSS + '</style>', 1)
assert script.count('var POC=') == 1 and script.count('var FR=') == 1 and script.count('var MP=') == 1, 'datos mal reemplazados'

gob = GOB.body('⭕ En una operación minera, toda decisión de seguridad, ambiental, legal o con comunidades la firma una persona. Los agentes trabajan con fuentes de Drummond y citan cada dato.')
main = main.replace('{{GOBERNANZA}}', gob)
head = head.replace('</style>', '''
#fases .gvp{gap:9px}
#fases .gvp .gl{padding-top:14px;padding-bottom:14px;border-radius:6px;box-shadow:0 6px 14px rgba(0,0,0,.12)}
#fases .gvp .gl .t{font-size:22px}
#fases .gvp .g0{background:#15803D}
#fases .gvp .g1{background:#FACC15;color:#0A0A0A}
#fases .gvp .g1 .w{background:#0A0A0A;color:#FACC15;border-color:#0A0A0A}
#fases .gvp .g2{background:#EA580C}
#fases .gvp .g3{background:#2563EB;outline:0}
#fases .gvp .g4{background:#7C3AED;outline:0}
#fases .gvp .gl .w{border-color:rgba(255,255,255,.8)}
#fases .gvp .gsep{color:#EA580C}#fases .gvp .gsep::before,#fases .gvp .gsep::after{border-top-color:#EA580C}
#fases .gvp .gbase{color:#15803D}
#fases .gvs .gs:nth-child(1){border-left-color:#15803D}#fases .gvs .gs:nth-child(1) b{color:#15803D}
#fases .gvs .gs:nth-child(2){border-left-color:#EA580C}#fases .gvs .gs:nth-child(2) b{color:#F97316}
#fases .gvs .gs:nth-child(3){border-left-color:#2563EB}#fases .gvs .gs:nth-child(3) b{color:#2563EB}
''' + '</style>', 1)
import slide_tablero as TB
assert main.count('{{TABLERO}}')==1
main = main.replace('{{TABLERO}}', TB.BODY)
head = head.replace('</style>', TB.CSS + '</style>', 1)
k = script.rindex('</script>')
script = script[:k] + TB.JS + script[k:]

out = head + main + script
glob = 'data:image/png;base64,' + base64.b64encode(open(os.path.join(os.path.dirname(root), 'marca', 'iam-globito.png'), 'rb').read()).decode()
out = out.replace('{{GLOBITO}}', glob)
dr = 'data:image/png;base64,' + base64.b64encode(open(os.path.join(here, 'logo-drummond-dark.png'), 'rb').read()).decode()
out = out.replace('{{DRUMMOND}}', dr)
assert '{{' not in out, 'quedó un marcador sin reemplazar'
open(os.path.join(here, 'iam-intelligence-drummond.html'), 'w', encoding='utf-8').write(out)
print('ok', len(out))
