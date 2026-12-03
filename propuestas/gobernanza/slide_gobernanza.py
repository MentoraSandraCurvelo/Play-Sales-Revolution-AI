"""Diapositiva estándar IAM™ de gobernanza (Fase 1 base, Fase 2 fuerte).
Se inserta en las propuestas con formato de diapositivas 16:9 (Coquecol, EESE).
Usa el contador [data-count] y la clase .on que ya traen esas presentaciones."""

CSS = r'''
.gvx{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);gap:22px;align-items:stretch}
.gvp{display:flex;flex-direction:column;align-items:center;gap:7px;perspective:900px}
.gvp .gl{display:grid;grid-template-columns:auto minmax(0,1fr) auto;align-items:center;gap:12px;padding:11px 16px;color:#fff;box-shadow:0 10px 20px rgba(0,0,0,.16);
  opacity:0;transform:translateY(30px) rotateX(30deg);transition:opacity .6s ease,transform .7s cubic-bezier(.2,.7,.2,1)}
.on .gvp .gl{opacity:1;transform:none}
.gvp .gl .c{font:700 13px var(--display);letter-spacing:2px;opacity:.85;white-space:nowrap}
.gvp .gl .t{font:700 18px var(--display);line-height:1.2}
.gvp .gl .t small{display:block;font:400 15px var(--body);opacity:.9;margin-top:2px}
.gvp .gl .w{font:700 12px var(--display);letter-spacing:1px;border:1px solid rgba(255,255,255,.5);padding:3px 7px;white-space:nowrap}
.gvp .g4{width:66%;background:#6B6B73;outline:2px dashed #6B6B73;outline-offset:3px;transition-delay:.85s}
.gvp .g3{width:74%;background:#4A4A52;outline:2px dashed #4A4A52;outline-offset:3px;transition-delay:.7s}
.gvp .g2{width:84%;background:#0A0A0A;transition-delay:.45s}
.gvp .g1{width:92%;background:#8B0000;transition-delay:.25s}
.gvp .g0{width:100%;background:#C00000;transition-delay:.05s}
.gvp .g1 .w{background:#fff;color:#8B0000;border-color:#fff}
.gvp .gsep{width:84%;display:flex;align-items:center;gap:10px;font:700 13px var(--display);letter-spacing:2px;color:#4A4A52}
.gvp .gsep::before,.gvp .gsep::after{content:"";flex:1;border-top:2px dashed #9A9AA2}
.gvp .gbase{font:700 13px var(--display);letter-spacing:2px;color:#C00000;margin-top:2px;text-align:center}
.gvs{display:grid;gap:10px;align-content:center}
.gvs .gs{background:#fff;border:1px solid #E4E4E7;border-left:6px solid #C00000;padding:12px 16px;display:grid;grid-template-columns:auto minmax(0,1fr);gap:4px 14px;align-items:center}
.gvs .gs.dk{background:#0A0A0A;border-color:#0A0A0A;border-left-color:#C00000}
.gvs .gs b{grid-row:span 2;font:700 clamp(38px,4vw,52px) var(--display);color:#C00000;line-height:1;font-variant-numeric:tabular-nums;white-space:nowrap}
.gvs .gs.dk b{color:#FF3B3B}
.gvs .gs b small{font-size:.42em;color:#6B6B73;font-weight:700}
.gvs .gs.dk b small{color:#B4B4BC}
.gvs .gs p{font-size:17px;line-height:1.3;margin:0;color:#0A0A0A}
.gvs .gs.dk p{color:#fff}
.gvs .gs span{font-size:14px;color:#5A5A62}
.gvs .gs.dk span{color:#B4B4BC}
.gvs .gs b span,.gvs .gs.dk b span{font:inherit;color:inherit}
@media (max-width:900px){.gvx{grid-template-columns:minmax(0,1fr)}.gvp .gl{grid-template-columns:minmax(0,1fr)}.gvp .gl .w{justify-self:start}.gvp .g4,.gvp .g3,.gvp .g2,.gvp .g1{width:100%}.gvp .gsep{width:100%}}
@media (prefers-reduced-motion:reduce){.gvp .gl{opacity:1;transform:none;transition:none}}
'''


def body(alert, src_extra=''):
    return '''  <div class="body">
    <p class="callout">Primero <b>adopción y recuperación</b>, después <b>gobernanza</b>: no se gobierna lo que todavía no se usa.</p>
    <div class="gvx">
      <div class="gvp" role="img" aria-label="Pirámide de gobernanza: tres capas de base en la fase 1 y dos capas en la fase 2">
        <div class="gl g4"><span class="c">CAPA 4</span><span class="t">Comité, IAE™ e ISO/IEC 42001<small>La dirección gobierna con datos</small></span><span class="w">FASE 2</span></div>
        <div class="gl g3"><span class="c">CAPA 3</span><span class="t">Registro, niveles N1 a N3 y controles<small>Aprobación humana, trazabilidad y apagado</small></span><span class="w">FASE 2</span></div>
        <div class="gsep">FASE 2 · EL FUERTE DE LA GOBERNANZA</div>
        <div class="gl g2"><span class="c">CAPA 2</span><span class="t">Agentes con dueño<small>Nacen en el mes 2, ninguno en N3</small></span><span class="w">MES 2</span></div>
        <div class="gl g1"><span class="c">CAPA 1</span><span class="t">Proyectos configurados con reglas<small>Primer hito de gobernanza</small></span><span class="w">HITO · FIN MES 1</span></div>
        <div class="gl g0"><span class="c">CAPA 0</span><span class="t">Buenas prácticas y semáforo de datos<small>Qué entra y qué no entra a la IA</small></span><span class="w">MES 1</span></div>
        <div class="gbase">FASE 1 · ADOPCIÓN Y RECUPERACIÓN · ESTA PROPUESTA</div>
      </div>
      <div class="gvs">
        <div class="gs"><b><span data-count="75">75</span>%</b><p>de los trabajadores del conocimiento ya usa IA generativa en el trabajo</p><span>Microsoft y LinkedIn, Work Trend Index 2024</span></div>
        <div class="gs dk"><b><span data-count="57">57</span>%</b><p>oculta a su empleador que usa IA</p><span>KPMG y Universidad de Melbourne, 2025</span></div>
        <div class="gs"><b><span data-count="63">63</span>% <small>vs 13%</small></b><p>de las juntas con alto retorno en IA la revisa en todas sus reuniones, frente a las de bajo retorno</p><span>Protiviti, Global Board Governance Survey 2026</span></div>
      </div>
    </div>
    <p class="alert">@@ALERT@@</p>
    <p class="src">Marcos de referencia: ISO/IEC 42001:2023, NIST AI RMF 1.0, Ley 1581 de 2012 y Circular Externa 002 de 2024 de la SIC. IAM™ adapta su lógica a cada empresa; no es una certificación ni asesoría jurídica.@@SRC@@</p>
  </div>'''.replace('@@ALERT@@', alert).replace('@@SRC@@', src_extra)
