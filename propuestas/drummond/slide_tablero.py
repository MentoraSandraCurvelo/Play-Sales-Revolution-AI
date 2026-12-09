# Diapositiva "tablero": IA generativa frente a IA agéntica, dibujada paso a paso con cada clic.
# Se inyecta en main-drummond.html en el marcador {{TABLERO}}.

W, H = 1200, 640

def node(id_, x, y, w, h, title, sub='', kind='n', step=1, fs=20):
    """Nodo centrado en (x, y). kind: n normal, root raíz, gen generativa, age agéntica, dark columna, c circuito."""
    t = f'<g class="tn tk-{kind}" data-s="{step}" id="{id_}"><rect x="{x-w/2}" y="{y-h/2}" width="{w}" height="{h}" rx="10"/>'
    if sub:
        t += f'<text x="{x}" y="{y-5}" class="tt" style="font-size:{fs}px">{title}</text><text x="{x}" y="{y+17}" class="ts">{sub}</text>'
    else:
        t += f'<text x="{x}" y="{y+7}" class="tt" style="font-size:{fs}px">{title}</text>'
    return t + '</g>'

def line(d, step, cls=''):
    return f'<path class="ln {cls}" data-s="{step}" d="{d}" pathLength="1"/>'


import math
def spark(cx, cy, r, sw=None):
    """Símbolo naranja de Claude dibujado como destello de rayos (trazo propio, no el archivo oficial)."""
    L = [1, .72, .9, .66, 1, .78, .88, .7, .98, .68, .92, .76]
    d = ''.join(f'M{cx+math.cos(a)*r*.18:.1f},{cy+math.sin(a)*r*.18:.1f}L{cx+math.cos(a)*r*l:.1f},{cy+math.sin(a)*r*l:.1f}'
                for a, l in ((math.radians(i*30+8), L[i]) for i in range(12)))
    return f'<path class="spk" d="{d}" stroke-width="{sw or max(2, r*.2):.1f}"/>'

parts = []
# 1 · raíz
parts.append(node('r', 600, 42, 320, 54, 'Inteligencia artificial', kind='root', step=1, fs=24))
# 2 · se divide en dos
parts.append(line('M600,69 V92 H300 V112', 2)); parts.append(line('M600,69 V92 H900 V112', 2))
parts.append(node('g', 300, 138, 260, 52, 'IA generativa', kind='gen', step=2, fs=22))
parts.append(node('a', 900, 138, 260, 52, 'IA agéntica', kind='age', step=2, fs=22))
# Generativa
parts.append(line('M300,164 V190', 3))
parts.append(node('g1', 300, 218, 360, 56, 'Crea por instrucción', 'Documentos · Excel · Presentaciones', step=3))
parts.append(line('M300,246 V272', 4))
parts.append(node('g2', 300, 298, 360, 52, 'Proyecto', 'Un espacio con tus documentos y tus reglas', step=4))
parts.append(line('M300,324 V350', 5))
crea = '<g class="tn tk-crea" data-s="5"><rect x="110" y="350" width="380" height="96" rx="10"/><text x="300" y="376" class="tt" style="font-size:19px">Método CREA™ · cómo hablarle a la IA</text>'
for k, (l, w_) in enumerate([('C', 'Contexto'), ('R', 'Rol'), ('E', 'Entrega'), ('A', 'Acción')]):
    cx = 155 + k * 90
    crea += f'<rect class="crB" x="{cx-38}" y="390" width="76" height="46" rx="6"/><text x="{cx}" y="412" class="crL">{l}</text><text x="{cx}" y="430" class="crW">{w_}</text>'
parts.append(crea + '</g>')
parts.append(line('M300,446 V472', 6))
parts.append(node('g4', 300, 498, 360, 52, 'Configuración', 'Instrucciones fijas para que responda como tú necesitas', step=6, fs=19))
parts.append(line('M300,524 V550', 7))
parts.append(node('g5', 300, 584, 400, 64, 'Asistida: paso a paso', 'Tú das cada instrucción y la IA responde', kind='gen', step=7))
# Agéntica
parts.append(line('M900,164 V188', 8))
parts.append(node('a1', 900, 214, 360, 52, 'Sistema de trabajo', 'Le entregas el trabajo, no la instrucción', step=8))
parts.append(line('M900,240 V262', 9))
parts.append(node('a2', 900, 290, 380, 56, 'Claude · la columna vertebral', 'Un mismo cerebro en cuatro frentes', kind='dark', step=9).replace('</g>', spark(742, 290, 17) + '</g>'))
for k, f in enumerate(['Claude Web', 'Claude en Chrome', 'Claude Code', 'Claude Escritorio']):
    x = 690 + k * 140
    parts.append(line(f'M900,318 V334 H{x} V350', 10))
    parts.append(f'<g class="tn" data-s="10"><rect x="{x-64}" y="350" width="128" height="50" rx="10"/>{spark(x-40, 364, 8.5, 2.2)}<text x="{x+6}" y="369" class="ts">Claude</text><text x="{x}" y="390" class="tt" style="font-size:17px">{f.replace("Claude ","").replace("en ","")}</text></g>')
parts.append(line('M900,398 V422', 11))
parts.append(node('a3', 900, 448, 380, 52, 'Aquí se crean los agentes', 'Cada agente hace un circuito completo', kind='age', step=11))
# 12 · circuito
circ = [('c1', 690, 528, 150, 'Lee el correo'), ('c2', 900, 528, 180, 'Descarga el documento'), ('c3', 1100, 528, 160, 'Llena la plantilla'),
        ('c4', 1100, 606, 196, 'Compara con otro archivo'), ('c5', 830, 606, 210, 'Sube el resultado al Drive')]
parts.append(line('M900,474 V490 H690 V506', 12, 'c'))
parts.append(line('M767,528 H806', 12, 'c d1')); parts.append(line('M992,528 H1016', 12, 'c d2'))
parts.append(line('M1100,550 V580', 12, 'c d3')); parts.append(line('M1000,606 H939', 12, 'c d4'))
for k, (i, x, y, w_, t) in enumerate(circ):
    parts.append(node(i, x, y, w_, 44, t, kind='c', step=12, fs=15).replace('class="tn tk-c"', f'class="tn tk-c d{k}"'))
parts.append('<circle class="pulse" r="7" data-s="12"><animateMotion dur="5s" repeatCount="indefinite" path="M690,528 H1100 V606 H830"/></circle>')

SVG = (f'<svg class="board" viewBox="0 0 {W} {H}" role="img" aria-label="Flujograma: la inteligencia artificial se divide en generativa y agéntica. '
       'La generativa crea documentos, Excel y presentaciones por instrucción, con proyecto, método CREA, configuración y trabajo asistido. '
       'La agéntica es un sistema de trabajo con Claude como columna vertebral en cuatro frentes, donde se crean agentes que hacen un circuito completo: '
       'leen el correo, descargan el documento, llenan la plantilla, comparan con otro archivo y suben el resultado al Drive.">'
       '<defs><marker id="ah" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="#C00000"/></marker></defs>'
       + ''.join(parts) + '</svg>')

STEPS = 12

BODY = f'''<section class="slide reveal" id="tablero">
  <div class="bar"><h2>Inteligencia artificial: generativa y agéntica</h2><span class="tag"><img src="{{{{GLOBITO}}}}" alt="">IAM Intelligence™ · Drummond 2026</span></div>
  <div class="body">
    <div class="tbctl"><button type="button" class="pbtn tbn" id="tbNext">▶ Siguiente</button><button type="button" class="pbtn tbr" id="tbReset">↺ Reiniciar</button><span class="tbc" id="tbCount">Paso 1 de {STEPS}</span><span class="tbh">Clic en el tablero o flecha derecha para avanzar</span></div>
    <div class="tbwrap" id="tbWrap">{SVG}</div>
  </div>
  <span class="pageno"></span>
</section>
'''

CSS = r'''
#tablero .spk{fill:none;stroke:#D97757;stroke-linecap:round}
#tablero .body{gap:10px}
.tbctl{display:flex;gap:10px;align-items:center;flex-wrap:wrap}
#tablero .pbtn{background:#0A0A0A;color:#fff}#tablero .pbtn:hover{background:#C00000}
.tbc{font:700 16px var(--display);color:#C00000}.tbh{font-size:15px;color:#52525B}
.tbwrap{overflow-x:auto;cursor:pointer;border:1px solid #E4E4E7;background:#fff;background-image:radial-gradient(#E4E4E7 1px,transparent 1px);background-size:22px 22px}
.board{display:block;width:100%;min-width:900px;height:auto;max-height:calc(100vh - 190px)}
.board .tn rect{fill:#fff;stroke:#0A0A0A;stroke-width:2}
.board .tt{font-family:Arial,'Arimo',sans-serif;font-weight:700;fill:#0A0A0A;text-anchor:middle}
.board .ts{font:15px Calibri,'Carlito',sans-serif;fill:#3F3F46;text-anchor:middle}
.board .tk-root rect{fill:#0A0A0A;stroke:#0A0A0A}.board .tk-root .tt{fill:#fff}
.board .tk-gen rect{fill:#FFF1F1;stroke:#C00000;stroke-width:3}
.board .tk-age rect{fill:#C00000;stroke:#C00000}.board .tk-age .tt,.board .tk-age .ts{fill:#fff}
.board .tk-dark rect{fill:#0A0A0A;stroke:#C00000;stroke-width:3}.board .tk-dark .tt,.board .tk-dark .ts{fill:#fff}
.board .tk-crea rect{fill:#fff;stroke:#C00000;stroke-width:2.5}
.board .tk-crea .crB{fill:#C00000;stroke:none}.board .crL{font:700 20px Arial,'Arimo',sans-serif;fill:#fff;text-anchor:middle}.board .crW{font:700 13px Calibri,'Carlito',sans-serif;fill:#fff;text-anchor:middle}
.board .tk-c rect{fill:#F7F7F8;stroke:#C00000;stroke-width:2}
.board .ln{fill:none;stroke:#0A0A0A;stroke-width:2.5;stroke-linecap:round}
.board .ln.c{stroke:#C00000;marker-end:url(#ah)}
.board .pulse{fill:#C00000}
.tbon .board [data-s]{transition:opacity .45s ease}
.tbon .board .tn[data-s]{opacity:0;transform-box:fill-box;transform-origin:center;transform:scale(.85);transition:opacity .45s ease,transform .45s ease}
.tbon .board .ln[data-s]{stroke-dasharray:1;stroke-dashoffset:1;opacity:0;transition:stroke-dashoffset .7s ease,opacity .2s}
.tbon .board .pulse{opacity:0}
.tbon .board .shw.tn{opacity:1;transform:none}
.tbon .board .shw.ln{stroke-dashoffset:0;opacity:1}
.tbon .board .shw.pulse{opacity:1}
.tbon .board .tk-c.shw.d1{transition-delay:.5s}.tbon .board .tk-c.shw.d2{transition-delay:1s}.tbon .board .tk-c.shw.d3{transition-delay:1.5s}.tbon .board .tk-c.shw.d4{transition-delay:2s}
.tbon .board .ln.c.shw.d1{transition-delay:.3s}.tbon .board .ln.c.shw.d2{transition-delay:.8s}.tbon .board .ln.c.shw.d3{transition-delay:1.3s}.tbon .board .ln.c.shw.d4{transition-delay:1.8s}
.tbon .board .pulse.shw{transition-delay:2.4s}
@media (prefers-reduced-motion:reduce){.tbon .board [data-s],.tbon .board .tn[data-s],.tbon .board .ln[data-s]{transition:none}.board .pulse{display:none}}
'''

JS = r'''
  // Tablero: cada clic dibuja el siguiente paso. Las flechas avanzan o retroceden pasos mientras el tablero está en pantalla.
  (function(){ var sec=document.getElementById('tablero'); if(!sec) return;
    var wrap=document.getElementById('tbWrap'), els=[].slice.call(sec.querySelectorAll('[data-s]')), N=__STEPS__, k=1, cnt=document.getElementById('tbCount'), on=false;
    function draw(){ els.forEach(function(e){ e.classList.toggle('shw', +e.getAttribute('data-s')<=k); }); cnt.textContent='Paso '+k+' de '+N; document.getElementById('tbNext').disabled=k>=N; }
    function next(){ if(k<N){ k++; draw(); return true; } return false; }
    function back(){ if(k>1){ k--; draw(); return true; } return false; }
    sec.classList.add('tbon'); draw();
    wrap.addEventListener('click',next); document.getElementById('tbNext').addEventListener('click',next);
    document.getElementById('tbReset').addEventListener('click',function(){ k=1; draw(); });
    if('IntersectionObserver' in window) new IntersectionObserver(function(es){ es.forEach(function(e){ on=e.intersectionRatio>.55; }); },{threshold:[0,.55,1]}).observe(sec);
    addEventListener('keydown',function(e){ if(!on) return; var f=(e.key==='ArrowRight'||e.key==='PageDown'||e.key===' ')?next:((e.key==='ArrowLeft'||e.key==='PageUp')?back:null);
      if(f && f()){ e.preventDefault(); e.stopImmediatePropagation(); } },true);
  })();
'''.replace('__STEPS__', str(STEPS))
