# Diapositiva "ecosistema": las herramientas de IA vuelan sueltas y Claude, como columna vertebral, las ordena.
# Se inyecta en main-drummond.html en el marcador {{ECOSISTEMA}}, justo después del tablero.
import math

W, H = 1200, 675
VY = [150 + 75 * i for i in range(7)]  # centro de cada vértebra

# nombre, descripción, caos (x%, y%, giro), orden (x%, y svg), color del punto
TOOLS = [
    ('Perplexity', 'Busca con fuentes',     (40, 12, 6),  (24, 225), '#0E7490'),
    ('NotebookLM', 'Estudia documentos',    (70, 20, -5), (24, 300), '#4338CA'),
    ('Gemini',     'Google Workspace',      (12, 18, -8), (24, 375), '#2563EB'),
    ('ChatGPT',    'Chat del día a día',    (88, 42, 9),  (24, 525), '#10A37F'),
    ('Copilot',    'Microsoft 365',         (55, 45, -10),(24, 600), '#0F6CBD'),
    ('Gamma',      'Presentaciones',        (20, 55, 7),  (76, 225), '#7C3AED'),
    ('Canva',      'Diseño',                (78, 75, -7), (76, 300), '#00A3BF'),
    ('Lovable',    'Apps y páginas web',    (42, 82, 5),  (76, 375), '#E11D48'),
    ('Apollo',     'Prospección comercial', (12, 85, -4), (76, 525), '#CA8A04'),
]
GROUPS = [('Investigar y analizar', 24, 178), ('Trabajo diario', 24, 478), ('Crear y presentar', 76, 178), ('Vender', 76, 478)]


def spark(cx, cy, r, sw):
    L = [1, .72, .9, .66, 1, .78, .88, .7, .98, .68, .92, .76]
    d = ''.join(f'M{cx+math.cos(a)*r*.18:.1f},{cy+math.sin(a)*r*.18:.1f}L{cx+math.cos(a)*r*l:.1f},{cy+math.sin(a)*r*l:.1f}'
                for a, l in ((math.radians(i*30+8), L[i]) for i in range(12)))
    return f'<path class="espk" d="{d}" stroke-width="{sw}"/>'


svg = [f'<svg class="ecoSvg" viewBox="0 0 {W} {H}" aria-hidden="true">']
# columna: cabeza Claude y vértebras
svg.append(f'<g class="eSp"><rect class="eHead" x="490" y="40" width="220" height="70" rx="14"/>{spark(532, 75, 20, 4)}'
           '<text x="626" y="72" class="eHt">Claude</text><text x="626" y="96" class="eHs">la columna vertebral</text></g>')
svg.append('<path class="eCord" d="M600,110 V628"/>')
for i, y in enumerate(VY):
    svg.append(f'<rect class="eVb" style="--i:{i}" x="560" y="{y-26}" width="80" height="52" rx="14"/>')
# conexiones y pulsos
for k, (n, d, c, (ox, oy), col) in enumerate(TOOLS):
    p = f'M396,{oy} H560' if ox < 50 else f'M804,{oy} H640'
    svg.append(f'<path class="eLn" style="--i:{k}" d="{p}"/>')
    svg.append(f'<circle class="ePu" r="6"><animateMotion dur="2.2s" begin="{k*0.27:.2f}s" repeatCount="indefinite" path="{p}"/></circle>')
for t, x, y in GROUPS:
    svg.append(f'<text class="eGr" x="{x*12}" y="{y}">{t}</text>')
svg.append('</svg>')

chips = []
for k, (n, d, (cx, cy, r), (ox, oy), col) in enumerate(TOOLS):
    chips.append(f'<div class="eT" style="--cx:{cx}%;--cy:{cy}%;--r:{r}deg;--ox:{ox}%;--oy:{oy/H*100:.2f}%;--d:{k*0.09:.2f}s;--fd:-{k*0.7:.1f}s;--c:{col}">'
                 f'<div class="in"><i></i><b>{n}</b><small>{d}</small></div></div>')

STEPS = 3
CAPS = [
    'Hoy: cada herramienta vuela sola. Cada persona con su cuenta, sus datos y sus resultados sueltos.',
    'Claude entra como columna vertebral: ubica cada herramienta y la conecta al mismo sistema de trabajo.',
    'Un solo sistema: cada herramienta aporta donde es mejor, con las mismas reglas, los mismos datos y la firma de una persona.',
]

BODY = f'''<section class="slide reveal" id="ecosistema">
  <div class="bar"><h2>De herramientas sueltas a un sistema: Claude como columna vertebral</h2><span class="tag"><img src="{{{{GLOBITO}}}}" alt="">IAM Intelligence™ · Drummond 2026</span></div>
  <div class="body">
    <div class="tbctl"><button type="button" class="pbtn" id="ecNext">▶ Siguiente</button><button type="button" class="pbtn" id="ecReset">↺ Reiniciar</button><span class="tbc" id="ecCount">Paso 1 de {STEPS}</span><span class="tbh">Clic en el dibujo o flecha derecha para avanzar</span></div>
    <div class="ecoWrap" id="ecWrap"><div class="ecoStage" id="ecStage" role="img" aria-label="Herramientas de IA como Perplexity, NotebookLM, Gemini, ChatGPT, Copilot, Gamma, Canva, Lovable y Apollo flotan sueltas; Claude, como columna vertebral, las ordena por función y las conecta a un mismo sistema.">{''.join(svg)}{''.join(chips)}</div></div>
    <p class="ecoCap" id="ecCap">{CAPS[0]}</p>
    <p class="ecoNote">Esquema ilustrativo. Los nombres de las herramientas son marcas de sus respectivos dueños.</p>
  </div>
  <span class="pageno"></span>
</section>
'''

CSS = r'''
#ecosistema .body{gap:10px}
#ecosistema .pbtn{background:#0A0A0A;color:#fff}#ecosistema .pbtn:hover{background:#C00000}
.ecoWrap{overflow-x:auto;cursor:pointer;border:1px solid #E4E4E7;background:#fff;background-image:radial-gradient(#E4E4E7 1px,transparent 1px);background-size:22px 22px}
.ecoStage{position:relative;width:100%;min-width:1000px;max-width:calc((100vh - 250px)*16/9);margin:0 auto;aspect-ratio:16/9;overflow:hidden}
.ecoSvg{position:absolute;inset:0;width:100%;height:100%}
.ecoSvg .eHead{fill:#0A0A0A;stroke:#C00000;stroke-width:3}
.ecoSvg .espk{fill:none;stroke:#D97757;stroke-linecap:round}
.ecoSvg .eHt{font:700 28px Arial,'Arimo',sans-serif;fill:#fff;text-anchor:middle}
.ecoSvg .eHs{font:16px Calibri,'Carlito',sans-serif;fill:#E4E4E7;text-anchor:middle}
.ecoSvg .eCord{stroke:#C00000;stroke-width:6;stroke-linecap:round}
.ecoSvg .eVb{fill:#0A0A0A;stroke:#C00000;stroke-width:3}
.ecoSvg .eLn{fill:none;stroke:#C00000;stroke-width:3;stroke-linecap:round}
.ecoSvg .ePu{fill:#D97757}
.ecoSvg .eGr{font:700 15px Arial,'Arimo',sans-serif;fill:#C00000;text-anchor:middle;letter-spacing:.12em;text-transform:uppercase}
.eT{position:absolute;left:var(--ox);top:var(--oy);width:18%;transform:translate(-50%,-50%);z-index:2}
.eT .in{display:grid;grid-template-columns:14px 1fr;column-gap:10px;align-items:center;background:#fff;border:2px solid #0A0A0A;border-left:6px solid #C00000;border-radius:10px;padding:6px 12px;box-shadow:0 6px 16px rgba(0,0,0,.10)}
.eT i{grid-row:span 2;width:14px;height:14px;border-radius:50%;background:var(--c)}
.eT b{font:700 19px Arial,'Arimo',sans-serif;color:#0A0A0A;line-height:1.15}
.eT small{font:14px Calibri,'Carlito',sans-serif;color:#3F3F46;line-height:1.2}
.ecoCap{font-size:20px;color:#0A0A0A;margin:0;min-height:2.6em}
.ecoCap b{color:#C00000}
.ecoNote{font-size:14px;color:#52525B;margin:0}
/* animación por pasos (solo cuando el JS está activo) */
.ecOn .eT{transition:left 1.1s cubic-bezier(.6,.05,.25,1),top 1.1s cubic-bezier(.6,.05,.25,1),transform 1.1s ease;transition-delay:var(--d)}
.ecOn:not(.s2) .eT{left:var(--cx);top:var(--cy);transform:translate(-50%,-50%) rotate(var(--r))}
.ecOn:not(.s2) .eT .in{border:2px dashed #A1A1AA;border-left-width:2px;animation:ecDrift 5.5s ease-in-out infinite alternate;animation-delay:var(--fd)}
@keyframes ecDrift{0%{transform:translate(0,0) rotate(0)}50%{transform:translate(22px,-16px) rotate(4deg)}100%{transform:translate(-18px,14px) rotate(-5deg)}}
.ecOn .eSp,.ecOn .eCord,.ecOn .eVb{opacity:0}
.ecOn.s2 .eSp,.ecOn.s2 .eCord,.ecOn.s2 .eVb{transition:opacity .6s ease,transform .6s ease}
.ecOn .eVb{transform-box:fill-box;transform-origin:center;transform:scale(.3)}.ecOn.s2 .eVb{transition-delay:calc(var(--i)*.08s)}
.ecOn.s2 .eSp,.ecOn.s2 .eCord{opacity:1}.ecOn.s2 .eVb{opacity:1;transform:none}
.ecOn .eLn{opacity:0;transform-box:fill-box;transform:scaleX(0)}
.ecOn.s2 .eLn{opacity:1;transform:none;transition:opacity .4s ease,transform .6s ease;transition-delay:calc(1.5s + var(--i)*.08s)}
.ecOn .ePu,.ecOn .eGr{opacity:0}.ecOn.s3 .ePu,.ecOn.s3 .eGr{transition:opacity .5s ease}
.ecOn.s3 .ePu,.ecOn.s3 .eGr{opacity:1}
.ecOn.s3 .eT .in{border-color:#C00000;border-left-color:#C00000}
@media (prefers-reduced-motion:reduce){.ecOn .eT,.ecOn .eSp,.ecOn .eCord,.ecOn .eVb,.ecOn .eLn,.ecOn .ePu,.ecOn .eGr{transition:none}.ecOn .eT .in{animation:none!important}.ecoSvg .ePu{display:none}}
'''

JS = r'''
  // Ecosistema: paso 1 las herramientas flotan sueltas; paso 2 Claude las ordena; paso 3 fluye el trabajo.
  (function(){ var sec=document.getElementById('ecosistema'); if(!sec) return;
    var st=document.getElementById('ecStage'), cap=document.getElementById('ecCap'), cnt=document.getElementById('ecCount'), N=__STEPS__, k=1, on=false, C=__CAPS__;
    function draw(){ st.classList.toggle('s2',k>=2); st.classList.toggle('s3',k>=3); cap.textContent=C[k-1]; cnt.textContent='Paso '+k+' de '+N; document.getElementById('ecNext').disabled=k>=N; }
    function next(){ if(k<N){ k++; draw(); return true; } return false; }
    function back(){ if(k>1){ k--; draw(); return true; } return false; }
    st.classList.add('ecOn'); draw();
    document.getElementById('ecWrap').addEventListener('click',next); document.getElementById('ecNext').addEventListener('click',next);
    document.getElementById('ecReset').addEventListener('click',function(){ k=1; draw(); });
    if('IntersectionObserver' in window) new IntersectionObserver(function(es){ es.forEach(function(e){ on=e.intersectionRatio>.55; }); },{threshold:[0,.55,1]}).observe(sec);
    addEventListener('keydown',function(e){ if(!on) return; var f=(e.key==='ArrowRight'||e.key==='PageDown'||e.key===' ')?next:((e.key==='ArrowLeft'||e.key==='PageUp')?back:null);
      if(f && f()){ e.preventDefault(); e.stopImmediatePropagation(); } },true);
  })();
'''.replace('__STEPS__', str(STEPS)).replace('__CAPS__', __import__('json').dumps(CAPS, ensure_ascii=False))
