import base64, re
root = '/home/user/Play-Sales-Revolution-AI/propuestas/'
src = open(root + 'eese/src-reunion-eese.html').read()
lines = src.split('\n')
i_main = src.index('<main class="deck">')
i_endmain = src.index('</main>')
head = src[:i_main]
script = src[src.index('<script>', i_endmain):]

T = '<span class="tag"><img src="{{GLOBITO}}" alt="">IAM Intelligence™ · EESE 2027</span>'
def bar(t, tag=T, dark=False):
    return '<div class="bar"%s><h2>%s</h2>%s</div>' % (' style="background:#000"' if dark else '', t, tag)

extra_css = """
.vchart{width:100%;height:auto;display:block}
.vchart text{font:13px var(--body);fill:#5A5A5A}
.vchart .vlab{font:700 16px var(--display)}.vchart #vt1{fill:#C00000}.vchart #vt2{fill:#8B0000}.vchart #vt3{fill:#0A0A0A}
.vl{fill:none;stroke-width:4;stroke-linecap:round;stroke-dasharray:900;stroke-dashoffset:900;transition:stroke-dashoffset 1.8s cubic-bezier(.3,.7,.2,1)}
.on .vl{stroke-dashoffset:0}
.vl.v1{stroke:#C00000}.vl.v2{stroke:#8B0000;transition-delay:.25s}.vl.v3{stroke:#0A0A0A;transition-delay:.5s}
@media (prefers-reduced-motion:reduce){.vl{transition:none;stroke-dashoffset:0}}
.flow{display:grid;grid-template-columns:repeat(5,minmax(0,1fr));gap:10px;counter-reset:f}
.flow .st2{position:relative;background:#fff;border:1px solid var(--line);border-top:5px solid var(--ink);padding:12px 12px 14px;opacity:0;transform:translateY(10px);transition:opacity .5s ease,transform .5s ease}
.on .flow .st2{opacity:1;transform:none}
.flow .st2 b{display:block;font:700 17px var(--display);margin-bottom:4px}
.flow .st2 p{font-size:16px;color:var(--fg2);line-height:1.35}
.flow .st2 .n2{font:700 13px var(--display);color:var(--red);letter-spacing:1px}
.flow .st2.pain{border-top-color:var(--red);background:var(--red-tint)}
.flow .st2 .dolor{display:block;margin-top:8px;font-size:15px;color:var(--red-deep);font-weight:700}
.pains{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.pains div{background:var(--panel);border:1px solid var(--line);border-left:5px solid var(--red);padding:10px 14px}
.pains b{display:block;font:700 17px var(--display)}
.pains span{font-size:16px;color:var(--fg2)}
.pains em{display:block;font-style:normal;margin-top:6px;font-size:15px;color:var(--red-deep);font-weight:700}
.casc{display:grid;gap:8px}
.casc .row2{display:grid;grid-template-columns:minmax(0,1fr) 220px;align-items:center;gap:12px;padding:12px 16px;border:1px solid var(--line);background:#fff;opacity:0;transform:translateX(-14px);transition:opacity .5s ease,transform .5s ease}
.on .casc .row2{opacity:1;transform:none}
.casc .row2 b{font:700 18px var(--display)}
.casc .row2 span.v{font:700 24px var(--display);text-align:right;color:var(--ink)}
.casc .row2.top{background:var(--ink);color:#fff}.casc .row2.top span.v{color:#fff;font-size:30px}
.casc .row2.red span.v{color:var(--red)}
.casc .row2 small{display:block;font-size:15px;color:var(--muted);font-weight:400}
.casc .row2.top small{color:#CFCFCF}
.sim{display:grid;grid-template-columns:260px minmax(0,1fr);gap:16px;align-items:start}
.sim .ctl{background:var(--ink);color:#fff;padding:16px;display:grid;gap:10px}
.sim .ctl .lab{font:700 13px var(--display);letter-spacing:2px;color:#FF8A8A}
.sim .ctl .pm{display:flex;align-items:center;gap:10px}
.sim .ctl button{width:44px;height:44px;font:700 24px var(--display);background:var(--red);color:#fff;border:0;cursor:pointer}
.sim .ctl button:disabled{opacity:.35;cursor:not-allowed}
.sim .ctl button:focus-visible{outline:3px solid #fff;outline-offset:2px}
.sim .ctl .num{font:700 44px var(--display);min-width:60px;text-align:center}
.sim .ctl p{font-size:15px;color:#D6D6D6}
.sim .ctl .reset{width:auto;height:auto;padding:8px 12px;font:700 14px var(--display);background:#fff;color:var(--ink)}
.sim .note2{font-size:16px;color:var(--red-deep);font-weight:700;min-height:1.4em}
@media (max-width:900px){.flow{grid-template-columns:minmax(0,1fr) minmax(0,1fr)}.pains{grid-template-columns:minmax(0,1fr)}.sim{grid-template-columns:minmax(0,1fr)}.casc .row2{grid-template-columns:minmax(0,1fr)}.casc .row2 span.v{text-align:left}}
@media (prefers-reduced-motion:reduce){.flow .st2,.casc .row2{opacity:1;transform:none;transition:none}}
"""
head = head.replace('</style>', extra_css + '</style>', 1)
head = re.sub(r'<title>.*?</title>', '<title>Propuesta EESE × IAM™ Intelligence</title>', head)
head = re.sub(r'<meta name="description" content="[^"]*">', '<meta name="description" content="Propuesta IAM™ Intelligence para EESE Ingeniería S.A.S.: 11 participantes, 3 áreas, 4 pruebas de concepto en vivo, gobernanza por capas e inversión.">', head)

def section(cls, inner, extra=''):
    return '<section class="slide %s"%s>\n%s\n  <span class="pageno"></span>\n</section>\n' % (cls, extra, inner)

S = []
# 1 Portada
S.append(section('dark', '''  <div class="cover">
    <div>
      <div class="logo-row">
        <img class="glob" src="{{GLOBITO}}" alt="Globito IAM™">
        <span class="wm">IAM<sup>™</sup></span>
        <span style="font-size:34px;color:#8A8A8A">×</span>
        <span style="display:flex;align-items:center"><img src="{{EESE}}" alt="EESE Ingeniería" style="height:60px;width:auto;display:block"></span>
      </div>
      <p class="spaced">Intelligence · IA empresarial por roles</p>
      <div class="redline"></div>
      <h1>Programa de Inteligencia Artificial Empresarial para EESE Ingeniería</h1>
      <p class="meta">11 participantes · 3 áreas · sesiones individuales ilimitadas · kickoff en diciembre · 2 meses oficiales del 16 de enero al 16 de marzo de 2027</p>
      <div class="chips"><span>Diseño estructural</span><span>Administrativa y financiera</span><span>Gestión documental</span><span>Propuestas</span><span>Rutina administrativa</span><span>Proyectos y NSR-10</span><span>Patología y vulnerabilidad</span></div>
    </div>
    <div class="lines" aria-label="Líneas IAM™">
      <div><b>IAM™ Influence</b><span>Marca profesional</span></div>
      <div><b>IAM™ Social</b><span>Social Selling B2B</span></div>
      <div><b>IAM™ Ambassadors</b><span>Embajadores de marca</span></div>
      <div class="on"><b>IAM™ Intelligence ◀</b><span>IA empresarial</span></div>
      <div><b>IAM™ Commercial</b><span>Dirección comercial</span></div>
    </div>
  </div>
  <p class="sign">Sandra Curvelo · Founder &amp; CSO, IAM™ · Preparada para Jaime Arturo, Karen y el equipo de EESE Ingeniería S.A.S. · Diciembre 2026</p>''', ' aria-label="Portada"'))

# 2 Momento
S.append(section('reveal', '  ' + bar('Por qué ahora para EESE') + '''
  <div class="body">
    <p class="callout">EESE ya domina el software de cálculo. La oportunidad está en <b>todo lo que rodea al cálculo</b>: ofertas, versiones, correos, actas, informes y el conocimiento acumulado en décadas de proyectos.</p>
    <div class="cards c3">
      <div class="card"><h3>Proyectos más grandes y más exigentes</h3><p>Torres, naves, estadios y clientes internacionales, con correos y versiones que llegan por varios frentes y en otros idiomas.</p></div>
      <div class="card"><h3>Un criterio que debe quedar escrito</h3><p>Lo que sabe el director no está todo en los libros. Documentarlo es la forma de que el equipo crezca sin depender de una sola persona.</p></div>
      <div class="card"><h3>Un momento natural para arrancar</h3><p>Diciembre con la dirección, mientras el equipo cierra entregas, y enero con todos, sin frenar la operación.</p></div>
    </div>
    <p class="alert">⭕ La IA no calcula ni firma una estructura: eso sigue siendo criterio y responsabilidad del ingeniero. Lo que hace es liberar las horas del equipo para la ingeniería.</p>
    <p class="src">Fuentes: eeseingenieria.com, consultado el 1 de diciembre de 2026 · Reunión IAM™ con EESE Ingeniería, 1 de diciembre de 2026.</p>
  </div>'''))

# 3 Qué es
S.append(section('reveal', '  ' + bar('IAM Intelligence™: qué es y qué instala en EESE') + '''
  <div class="body">
    <p class="callout"><b>IAM Intelligence™</b> es un programa de mentoría estratégica en IA aplicada. No es un curso grupal: <b>instala un sistema de trabajo con agentes, gobierno y medición</b>, construido 1 a 1 con cada persona sobre sus procesos reales.</p>
    <div class="cards c4">
      <div class="card"><h3>Agentes por área</h3><p>Cada área construye sus agentes sobre sus propios correos, planos, documentos y formatos.</p></div>
      <div class="card" style="border-top-color:#0A0A0A"><h3>Gobernanza desde el día 1</h3><p>Semáforo de datos, herramientas aprobadas y aprobación humana en cada agente.</p></div>
      <div class="card" style="border-top-color:#8B0000"><h3>Conocimiento capturado</h3><p>El criterio del director queda documentado en una base de conocimiento de la firma.</p></div>
      <div class="card" style="border-top-color:#6B6B6B"><h3>Medición continua</h3><p>Índice IAE™ semanal: adopción, horas recuperadas y calidad por área.</p></div>
    </div>
    <div class="strip">
      <div><b data-count="11">11</b><span>participantes</span></div>
      <div><b data-count="3">3</b><span>áreas</span></div>
      <div><b>≈<span data-count="110">110</span></b><span>sesiones individuales</span></div>
      <div><b data-count="4">4</b><span>pruebas de concepto</span></div>
      <div><b data-count="6">6</b><span>agentes priorizados</span></div>
      <div><b data-count="2">2</b><span>meses</span></div>
    </div>
  </div>'''))

# 4 DIAL
S.append(section('dark reveal', '  ' + bar('Metodología propia: Método DIAL-3R™', '<span class="tag"><img src="{{GLOBITO}}" alt="">IAM Intelligence™</span>', True) + '''
  <div class="body">
    <div><span class="wm" style="font-size:clamp(56px,7vw,92px)">DIAL-3R<sup>™</sup></span><p style="color:#D6D6D6;margin-top:6px">El método que instala la competencia · El ciclo que la vuelve ventaja permanente</p></div>
    <div class="dial">
      <div class="col"><span class="L">D</span><div class="box"><b>DIAGNOSTICAR</b><p>Sesión individual con cada persona: tareas, frecuencia y minutos actuales. Línea base del proceso.</p></div></div>
      <div class="col"><span class="L">I</span><div class="box"><b>INSTRUIR</b><p>Sesión por área: de la IA generativa a la agéntica, diseño de agentes y política de uso.</p></div></div>
      <div class="col"><span class="L">A</span><div class="box"><b>APLICAR</b><p>Mentoría individual ilimitada: cada persona construye su agente con sus documentos reales.</p></div></div>
      <div class="col"><span class="L">L</span><div class="box"><b>LIBERAR</b><p>El agente opera en el proceso, con aprobación humana, registrado y medido en el IAE™.</p></div></div>
    </div>
    <div class="cycle"><span class="t">CICLO 3R™ →</span><span>⭕ <b>RUTINA</b>, convierte el aprendizaje en hábito diario por rol</span><span>⭕ <b>RESULTADO</b>, mide el impacto de cada agente frente a la línea base</span><span>⭕ <b>REPETICIÓN</b>, itera y mejora con cada ciclo de uso</span></div>
  </div>'''))

# 5 Participantes
S.append(section('reveal', '  ' + bar('Participantes: 11 personas en 3 áreas') + '''
  <div class="body">
    <div class="scroll"><table class="tbl" style="min-width:760px">
      <thead><tr><th style="width:40px">#</th><th style="width:260px">Área</th><th>Roles</th><th style="width:96px;text-align:center">Personas</th></tr></thead>
      <tbody>
        <tr><td>1</td><td><b>Diseño estructural</b></td><td>Ingenieros de diseño · Digitadores de planos</td><td class="n">6</td></tr>
        <tr><td>2</td><td><b>Administrativa y financiera</b></td><td>Dirección administrativa (Karen, sponsor del programa) · Auxiliar contable · Revisoría fiscal</td><td class="n">3</td></tr>
        <tr><td>3</td><td><b>Gestión documental y conocimiento</b></td><td>Geología · Gestión documental del archivo de proyectos</td><td class="n">2</td></tr>
        <tr><td></td><td><b>Sponsor del programa</b></td><td>Karen, mano derecha de la dirección: aprueba agentes, firma las actas de inicio y de avance y lidera el comité de IA.</td><td class="n">Sponsor</td></tr>
        <tr><td></td><td><b>Dirección general</b></td><td>Jaime Arturo, director. Arranca en diciembre y su criterio técnico se documenta como base de conocimiento para el equipo.</td><td class="n">Director</td></tr>
      </tbody>
    </table></div>
    <p class="src">Fuente: reunión IAM™ con EESE Ingeniería, 1 de diciembre de 2026. Los nombres y cargos exactos se confirman en la reunión de alineación.</p>
  </div>'''))

# 6 Proceso mapeado
S.append(section('reveal', '  ' + bar('El proceso que mapeamos con Jaime Arturo: de la oferta a la factura') + '''
  <div class="body">
    <div class="flow">
      <div class="st2" style="transition-delay:.05s"><span class="n2">1</span><b>Solicitud y oferta</b><p>El cliente pide valor. Las ofertas especiales las prepara el director y sirven de modelo.</p></div>
      <div class="st2" style="transition-delay:.15s"><span class="n2">2</span><b>Aceptación y contrato</b><p>Correo de aceptación, contrato, pólizas y cuenta de cobro del anticipo.</p></div>
      <div class="st2" style="transition-delay:.25s"><span class="n2">3</span><b>Bienvenida y arranque</b><p>Carta con los contactos del proyecto y reunión de expectativas y sistema estructural.</p></div>
      <div class="st2 pain" style="transition-delay:.35s"><span class="n2">4</span><b>Diseño y digitación</b><p>Modelo, memoria, planos y consultas de obra con versiones de arquitectura que cambian.</p><span class="dolor">Punto crítico</span></div>
      <div class="st2" style="transition-delay:.45s"><span class="n2">5</span><b>Entrega y facturación</b><p>Acta de entrega y facturación del proyecto.</p></div>
    </div>
    <div class="pains">
      <div><b>Correos al destinatario equivocado</b><span>El cliente escribe a quien conoce, no a quien lleva el proyecto.</span><em>→ Agente administrativo · Prueba 4</em></div>
      <div><b>Versión arquitectónica desactualizada</b><span>Se diseña con la versión vieja y se pierde el trabajo.</span><em>→ Agente de control de versiones · Prueba 2</em></div>
      <div><b>El criterio del director, para todo el equipo</b><span>Hoy las respuestas difíciles pasan por una sola persona.</span><em>→ Base de conocimiento del director</em></div>
      <div><b>"Yo no dije eso"</b><span>Lo acordado con el cliente no queda escrito.</span><em>→ Agente de actas de reunión</em></div>
      <div><b>Archivo ordenado por años</b><span>Las experiencias se piden por logros y por producto.</span><em>→ Agente de archivo por logros</em></div>
      <div><b>Ofertas que toman días</b><span>Alcance, valor y cronograma armados a mano.</span><em>→ Agente de ofertas · Prueba 1</em></div>
    </div>
    <p class="src">Fuente: reunión IAM™ con EESE Ingeniería, 1 de diciembre de 2026. El mapa se valida paso a paso en las sesiones de diagnóstico.</p>
  </div>''', ' id="proceso"'))
S[-1] = S[-1].replace('class="slide reveal"', 'class="slide reveal anim"', 1)

# 6b Conocimiento del director
S.append(section('dark reveal', '  ' + bar('El criterio de 38 años, convertido en sistema para el equipo', '<span class="tag"><img src="{{GLOBITO}}" alt="">IAM Intelligence™ · EESE 2027</span>', True) + '''
  <div class="body">
    <p style="color:#E6E6E6;font-size:22px">Hay respuestas que no están en ningún libro: están en décadas de proyectos, informes y decisiones. El programa las documenta para que el equipo las use todos los días, <b style="color:#fff">y quedan en EESE.</b></p>
    <div class="strip" style="grid-template-columns:repeat(4,minmax(0,1fr))">
      <div><b data-count="38">38</b><span>años de ejercicio del director</span></div>
      <div><b>500+</b><span>proyectos diseñados</span></div>
      <div><b>2 TB</b><span>de biblioteca técnica</span></div>
      <div><b data-count="1">1</b><span>base de conocimiento de la firma</span></div>
    </div>
    <div class="cards c4">
      <div class="card"><h3 style="color:#C00000">Qué se captura</h3><p>Criterios de diseño, informes modelo, ofertas especiales y las respuestas a las consultas que más se repiten.</p></div>
      <div class="card"><h3 style="color:#C00000">De dónde sale</h3><p>Sesiones con la dirección desde diciembre, el archivo ordenado por logros y las reuniones grabadas con aviso.</p></div>
      <div class="card"><h3 style="color:#C00000">Cómo lo usa el equipo</h3><p>Un asistente que responde con el criterio de EESE, cita el proyecto o la norma de origen y escala al director lo que no sabe.</p></div>
      <div class="card"><h3 style="color:#C00000">Para quién queda</h3><p>Es propiedad de EESE y la base para formar a cada ingeniero nuevo que llegue a la firma.</p></div>
    </div>
    <p class="src" style="color:#BDBDBD">Fuente: reunión IAM™ con EESE Ingeniería, 1 de diciembre de 2026.</p>
  </div>''', ' id="criterio"'))

# 7 Agentes priorizados
S.append(section('reveal', '  ' + bar('6 agentes priorizados para EESE') + '''
  <div class="body">
    <p class="callout">Las 3 áreas trabajan con mentoría ilimitada. Estos son los <b>agentes de mayor impacto</b> que se construyen sobre la operación real de EESE, con su nivel de autonomía.</p>
    <div class="tracks">
      <div class="track"><span class="no">1</span><img src="{{GLOBITO}}" alt=""><div><h3>Ofertas con el criterio del director</h3><div class="pills"><span class="pill d">N2</span><span class="pill">Prueba de concepto 1</span></div></div><p>Arma la oferta con las ofertas modelo del director y se la deja lista para ajustar el valor y firmar.</p></div>
      <div class="track"><span class="no">2</span><img src="{{GLOBITO}}" alt=""><div><h3>Proyectos y revisión NSR-10</h3><div class="pills"><span class="pill d">N2</span><span class="pill">Prueba de concepto 2</span></div></div><p>Controla versiones de arquitectura, aplica la lista de chequeo NSR-10 y alerta los planos afectados.</p></div>
      <div class="track"><span class="no">3</span><img src="{{GLOBITO}}" alt=""><div><h3>Patología y vulnerabilidad</h3><div class="pills"><span class="pill d">N2</span><span class="pill">Prueba de concepto 3</span></div></div><p>Convierte notas, fotos y mediciones de campo en el borrador del informe, para revisión y firma.</p></div>
      <div class="track"><span class="no">4</span><img src="{{GLOBITO}}" alt=""><div><h3>Actas de reunión con clientes</h3><div class="pills"><span class="pill d">N1</span><span class="pill">Administrativa</span></div></div><p>Con aviso a los asistentes, transcribe y envía el acta con compromisos y fechas al cerrar la reunión.</p></div>
      <div class="track"><span class="no">5</span><img src="{{GLOBITO}}" alt=""><div><h3>Rutina administrativa: de la aceptación al arranque</h3><div class="pills"><span class="pill d">N2</span><span class="pill">Prueba de concepto 4</span></div></div><p>Radica la aceptación, prepara contrato, pólizas, cuenta de cobro y bienvenida, y agenda el arranque. Responde en el idioma del cliente, con el tono del director.</p></div>
      <div class="track"><span class="no">6</span><img src="{{GLOBITO}}" alt=""><div><h3>Archivo por logros y base de conocimiento</h3><div class="pills"><span class="pill d">N1</span><span class="pill">Gestión documental</span></div></div><p>Clasifica el archivo histórico por producto y logro, y documenta el criterio técnico del director.</p></div>
    </div>
  </div>'''))

# 8 PoC live (from EESE deck)
S.append(section('reveal', '  ' + bar('4 pruebas de concepto en vivo · agentes trabajando para EESE') + '''
  <div class="body">
    <div class="tabs" role="tablist" aria-label="Pruebas de concepto" id="poctabs"></div>
    <div id="pocpanels"></div>
    <p class="src">Datos simulados con la estructura típica de una firma de ingeniería estructural. Clientes, proyectos, nombres y cifras son ficticios. La IA propone y el ingeniero revisa y firma. Los tiempos de antes y después se miden con la línea base de enero.</p>
    <p class="alert">⭕ Los agentes trabajan solo con las normas, los informes y los criterios de EESE, citan la fuente de cada dato y no se salen de esos parámetros. El ingeniero firma.</p>
  </div>'''))

# 9 Gobernanza
S.append(section('reveal', '  ' + bar('Plan de gobernanza de la IA: desde el día 1, por capas') + '''
  <div class="body">
    <p class="callout">La gobernanza no espera al final: <b>arranca la primera semana y crece al ritmo de la adopción</b>. Cada agente tiene un dueño, unas reglas y un nivel de autonomía aprobado por la sponsor y la dirección.</p>
    <div class="levels">
      <div class="l1"><b>N1</b><h3>Asiste</h3><p>Prepara borradores, resúmenes y actas. La persona revisa todo antes de usarlo.</p></div>
      <div class="l2"><b>N2</b><h3>Propone</h3><p>Ejecuta el flujo completo y deja la propuesta lista. Una persona aprueba antes de que salga.</p></div>
      <div class="l3"><b>N3</b><h3>Ejecuta</h3><p>Actúa solo en tareas de bajo riesgo con revisión por muestreo. Solo después del piloto.</p></div>
    </div>
    <div class="cards c4">
      <div class="card"><h3>Capa 0 · Semana 1</h3><p><b>Semáforo de datos</b>: qué información se usa libre, cuál solo en la herramienta empresarial y cuál nunca.</p></div>
      <div class="card"><h3>Capa 1 · Semanas 1 y 2</h3><p><b>Herramientas en uso</b>: inventario de las IA que usa cada persona y reglas de uso por herramienta.</p></div>
      <div class="card"><h3>Capa 2 · Semanas 2 a 6</h3><p><b>Registro de agentes</b>: dueño, datos, nivel de autonomía y punto de aprobación humana.</p></div>
      <div class="card"><h3>Capa 3 · Semanas 4 a 9</h3><p><b>Medición y comité</b>: tablero IAE™, alertas de uso y comité mensual liderado por la sponsor.</p></div>
    </div>
    <p class="alert">⭕ Toda decisión técnica, financiera o legal la firma una persona. Los agentes trabajan con fuentes de EESE y citan cada dato: así se evita que la IA invente.</p>
    <p class="src">Marcos de referencia: ISO/IEC 42001:2023, NIST AI RMF 1.0 (2023), CONPES 4144 de 2025 y Ley 1581 de 2012. IAM™ adapta su lógica a EESE; no es una certificación.</p>
  </div>'''))

# 10 Cronograma
S.append(section('reveal anim', '  ' + bar('Cronograma 2 meses · Mapa de calor por actividad') + '''
  <div class="body">
    <div class="legend"><span><i class="v0"></i>Sin actividad</span><span><i class="v1"></i>Baja</span><span><i class="v2"></i>Media</span><span><i class="v3"></i>Alta</span><span><i class="v4"></i>Pico / cierre</span><span><i class="vg"></i>Opcional, cortesía</span></div>
    <div class="scroll">
      <table class="heat" id="crono"><thead><tr><th style="text-align:left;padding-left:10px">Actividad</th></tr></thead><tbody></tbody>
      <tfoot><tr><td></td><td colspan="2" class="ph3">DICIEMBRE · CORTESÍA, NO CUENTA EN EL PLAZO</td><td colspan="9" class="ph2">2 MESES OFICIALES · 16 DE ENERO AL 16 DE MARZO DE 2027</td><td class="ph1">CIERRE FASE 1</td></tr></tfoot></table>
    </div>
    <p class="src">Las sesiones de la dirección se concentran en diciembre y enero. Columnas = semana que inicia ese lunes. En diciembre se hace el kickoff y se trabaja con la dirección; las sesiones quedan abiertas para quien quiera adelantar, sin contar en el plazo. El conteo oficial de 2 meses va del 16 de enero al 16 de marzo. Del 17 al 31 de marzo, estabilización de procesos sin costo y cierre de la fase 1.</p>
  </div>'''))


# 10b Fase 2 enunciada
S.append(section('dark reveal', '  ' + bar('¿Qué pasa después del cierre? Fase 2 · Hiperconectividad', '<span class="tag"><img src="{{GLOBITO}}" alt="">Opcional · no incluida en esta inversión</span>', True) + """
  <div class="body" style="justify-content:center;gap:22px">
    <p style="color:#E6E6E6;font-size:22px">Con los procesos ya rediseñados y medidos en la fase 1, la fase 2 los conecta entre sí y con los sistemas de EESE. <b style="color:#fff">Es opcional</b> y se decide al cierre de la fase 1, con los resultados en la mano.</p>
    <div class="cards c3">
      <div class="card"><h3 style="color:#C00000">Conectar</h3><p>Los agentes y tableros de cada persona se conectan con el software, el correo y la contabilidad de la firma.</p></div>
      <div class="card"><h3 style="color:#C00000">Escalar</h3><p>Más procesos con IA, nuevos agentes y mayor autonomía donde el riesgo lo permite.</p></div>
      <div class="card"><h3 style="color:#C00000">Consolidar</h3><p>La gobernanza de la IA pasa de plan a política formal de la firma.</p></div>
    </div>
    <p class="roi" style="margin:0"><b>Duración estimada:</b> de 6 a 12 meses. Alcance e inversión se definen al cierre de la fase 1.</p>
  </div>"""))

# 11 Bolsa & 12 Macroprocesos: reuse from EESE deck
eb = src[i_main:i_endmain]
m = re.search(r'<section class="slide dark reveal" id="bolsa">.*?</section>', eb, re.S).group(0)
m = m.replace('Índice de actividad de IA de EESE · en vivo', 'Tablero IAE™ EESE · en vivo')
S.append(m + '\n')
m2 = re.search(r'<section class="slide reveal anim">\s*<div class="bar"><h2>Semaforización.*?</section>', eb, re.S).group(0)
S.append(m2 + '\n')
# 13 Comfacesar
m3 = re.search(r'<section class="slide reveal">\s*<div class="bar"><h2>Caso documentado.*?</section>', eb, re.S).group(0)
S.append(m3 + '\n')


# 13b Proyección en horas (sin salarios)
S.append(section('reveal anim', '  ' + bar('Las horas que vuelven a la ingeniería', '<span class="tag"><img src="{{GLOBITO}}" alt="">Proyección simulada</span>') + '''
  <div class="body">
    <p class="callout"><b>120 horas por semana</b> recuperadas, 10 h por persona en promedio. Es el equivalente a <b>3 personas trabajando 8 horas diarias toda la semana</b>, el mismo orden de lo logrado en Comfacesar. Son <b>6.240 horas al año</b> que EESE no tiene que contratar.</p>
    <div class="cards c2" style="align-items:center">
      <div style="display:grid;gap:12px">
        <h3 style="font-family:var(--display);font-size:22px">Horas por semana, por área</h3>
        <div class="hb"><span>Diseño estructural · 6 personas</span><div class="t"><i style="--w:100%"></i></div><b style="white-space:nowrap">60 h</b></div>
        <div class="hb"><span>Administrativa y financiera · 3</span><div class="t"><i style="--w:45%"></i></div><b style="white-space:nowrap">27 h</b></div>
        <div class="hb"><span>Gestión documental · 2</span><div class="t"><i style="--w:30%"></i></div><b style="white-space:nowrap">18 h</b></div>
        <div class="hb"><span>Dirección · 1</span><div class="t"><i style="--w:25%"></i></div><b style="white-space:nowrap">15 h</b></div>
      </div>
      <div style="display:grid;gap:12px">
        <div class="card k"><span class="big" style="font-size:clamp(34px,3.8vw,48px)">6.240 h</span><p><b>al año</b> que vuelven a diseño, revisión y clientes</p></div>
        <div class="card k"><span class="big" style="font-size:clamp(34px,3.8vw,48px)">3</span><p><b>personas</b> de tiempo completo cada semana, sin contratar</p></div>
        <div class="card"><h3>El valor en pesos</h3><p>Se calcula en la semana 1 con el costo hora real que entregue Karen, y se reporta cada semana en el tablero IAE™.</p></div>
      </div>
    </div>
    <p class="src">Cálculo: 60 h diseño + 27 h administrativa + 18 h gestión documental + 15 h dirección = 120 h por semana, 10 h por persona en promedio; ÷ 40 h (8 horas × 5 días) = 3 personas; × 52 semanas = 6.240 h al año. Referencia Comfacesar 2026: 133,9 h por semana, equivalentes a 3,3 personas. Proyección simulada que se reemplaza con la línea base de enero.</p>
  </div>''', ' id="proyeccion"'))

# 14 Inversión
S.append(section('dark reveal', '''  <div style="padding:26px 28px 6px"><h2 style="font-family:var(--display);font-weight:700;font-size:clamp(36px,4.4vw,54px)">La Inversión</h2><p style="color:#CFCFCF;margin-top:4px">IAM Intelligence™ · EESE Ingeniería · kickoff en diciembre de 2026 · 16 de enero al 16 de marzo de 2027</p></div>
  <div class="inv">
    <div class="pbox">
      <span class="lab">PROGRAMA IAM INTELLIGENCE™</span>
      <span class="v">$33.800.000</span>
      <p>COP + IVA</p>
      <p>Incluye: sesiones individuales ilimitadas (≈110 estimadas, 10 por persona en promedio) · 3 sesiones por área · sesiones de dirección · plan de gobernanza por capas · 4 pruebas de concepto · 6 agentes priorizados · base de conocimiento del director · tablero IAE™ en vivo · informe final.</p>
      <p>Incluye sin costo: kickoff y sesiones con la dirección en diciembre, y estabilización del 17 al 31 de marzo para el cierre de la fase 1.</p>
    </div>
    <div class="why">
      <span class="lab">¿POR QUÉ VALE ESTA INVERSIÓN?</span>
      <ul>
        <li><span><b>Sesiones individuales ilimitadas</b>: con ≈110 estimadas, el programa completo sale a ≈$307.273 por sesión ($33.800.000 ÷ 110).</span></li>
        <li><span><b>11 participantes</b> en 3 áreas, cada uno con su propio agente o tablero construido sobre su trabajo real.</span></li>
        <li><span>El valor no es proporcional al número de personas: incluye un componente fijo de dirección, gobernanza, metodología y medición.</span></li>
        <li><span>El criterio técnico de 30 años queda documentado y disponible para el equipo.</span></li>
        <li><span>Al cierre, los agentes, el plan de gobernanza y la biblioteca de instrucciones quedan en EESE.</span></li>
      </ul>
    </div>
  </div>
  <p class="roi"><b>Retorno estimado:</b> 120 horas por semana recuperadas, <b>6.240 horas al año</b>, el equivalente a 3 personas de tiempo completo cada semana. <span style="opacity:.9">El valor en pesos se calcula en la semana 1 con el costo hora real de EESE.</span></p>
  <p class="src" style="padding:12px 28px 20px">Todos los valores + IVA. <b style="color:#fff">Vigencia de la propuesta: hasta el 31 de diciembre de 2026.</b></p>'''))

# 15 De dónde sale + simulador
S.append(section('reveal anim', '  ' + bar('De dónde sale el valor: del total a la sesión') + '''
  <div class="body">
    <p class="callout">El valor no es proporcional al número de personas. Tiene un <b>componente fijo IAM™</b>, que se instala igual con 8 que con 11 personas, y un <b>componente variable por persona</b>, con sesiones individuales ilimitadas.</p>
    <div class="cards c2" style="align-items:start">
      <div class="casc">
        <div class="row2 top" style="transition-delay:.05s"><b>Inversión total<small>Programa completo, 2 meses</small></b><span class="v">$33.800.000</span></div>
        <div class="row2" style="transition-delay:.15s"><b>Componente fijo IAM™<small>Dirección, metodología DIAL-3R™, gobernanza, tableros y medición</small></b><span class="v">$16.900.000</span></div>
        <div class="row2" style="transition-delay:.25s"><b>Componente variable<small>11 personas × $1.536.364</small></b><span class="v">$16.900.000</span></div>
        <div class="row2 red" style="transition-delay:.35s"><b>Por persona<small>Variable del programa completo</small></b><span class="v">$1.536.364</span></div>
        <div class="row2 red" style="transition-delay:.45s"><b>Por sesión individual<small>$33.800.000 ÷ 110 sesiones estimadas</small></b><span class="v">≈ $307.273</span></div>
      </div>
      <div class="card"><h3>Componente fijo IAM™</h3><p style="font:700 28px var(--display);color:var(--red)">$16.900.000</p><p>• Dirección del programa y mentoría de Sandra Curvelo</p><p>• Plan de gobernanza por capas y registro de agentes</p><p>• Metodología DIAL-3R™, tablero IAE™ en vivo y semaforización</p><p>• Pruebas de concepto, gerencia del proyecto e informe final</p><p style="margin-top:8px"><b>Componente variable:</b> sesiones individuales ilimitadas, diagnóstico, línea base y seguimiento IAE™ de cada persona.</p></div>
    </div>
    <p class="alert">⭕ Con 10 sesiones promedio por persona, cada sesión del programa completo sale a ≈ $307.273. Entre más use el equipo el calendario abierto, menor el valor por sesión.</p>
  </div>''', ' id="valor"'))

# 15b Simulador de negociación
S.append(section('reveal', '  ' + bar('Jugar con las cifras: se negocia la caja, no el precio') + '''
  <div class="body">
    <p class="callout">El componente fijo IAM™ no se mueve. Lo que sí se puede ajustar es <b>cuántas personas entran</b> y <b>cuánto se paga de anticipo</b>. Todos los valores + IVA.</p>
    <div class="sim">
      <div class="ctl">
        <span class="lab">PERSONAS</span>
        <div class="pm"><button type="button" id="s_min" aria-label="Una persona menos">−</button><span class="num" id="s_n">11</span><button type="button" id="s_plus" aria-label="Una persona más">+</button></div>
        <span class="lab">ANTICIPO</span>
        <div class="pm"><button type="button" id="a_min" aria-label="Menos anticipo">−</button><span class="num" id="a_n">50%</span><button type="button" id="a_plus" aria-label="Más anticipo">+</button></div>
        <button type="button" class="reset" id="s_reset" style="background:var(--red);color:#fff">Volver a la propuesta</button>
      </div>
      <div>
        <div class="scroll"><table class="tbl" style="min-width:560px">
          <thead><tr><th>Concepto</th><th>Valor</th><th>Nota</th></tr></thead>
          <tbody>
            <tr><td>Componente fijo IAM™</td><td><b>$16.900.000</b></td><td>No baja aunque salgan personas</td></tr>
            <tr><td>Componente variable</td><td><b id="s_var">$16.900.000</b></td><td id="s_varc">11 personas × $1.536.364</td></tr>
            <tr><td><b>Valor del programa</b></td><td><b id="s_tot" style="color:var(--red)">$33.800.000</b></td><td id="s_ivan">+ IVA</td></tr>
            <tr><td>Anticipo</td><td><b id="s_ant">$16.900.000</b></td><td id="s_antn">A la firma, diciembre de 2026</td></tr>
            <tr><td>Saldo</td><td><b id="s_sal">$16.900.000</b></td><td>A los 30 días del inicio, 16 de febrero de 2027, con Acta de Avance firmada por Karen</td></tr>
            <tr><td>Por sesión</td><td><b id="s_ses">≈ $307.273</b></td><td id="s_sesc">$33.800.000 ÷ 110 sesiones estimadas</td></tr>
          </tbody>
        </table></div>
        <p class="note2" id="s_note" aria-live="polite"></p>
      </div>
    </div>
    <p class="alert">⭕ Mínimo del programa: 8 participantes. El precio se mantiene; lo que se negocia es el flujo de caja.</p>
  </div>''', ' id="negociacion"'))


# 15c Fuera del fee
S.append(section('reveal', '  ' + bar('Para que no haya sorpresas: lo que no incluye la inversión') + """
  <div class="body">
    <p class="callout">Son compras de EESE, no de IAM™. Ninguna hay que adquirirla ahora: se cotizan cuando el proceso llegue a ellas. Van dichas desde ya para que entren al presupuesto y no aparezcan a mitad de camino. <b>IAM™ acompaña la cotización y deja la recomendación.</b></p>
    <div class="scroll"><table class="tbl" style="min-width:720px">
      <thead><tr><th>Concepto</th><th>Quién lo compra</th><th>Valor de referencia</th></tr></thead>
      <tbody>
        <tr><td><b>Equipos de cómputo</b><br><span class="src">Solo si el inventario de la semana 1 muestra equipos que no soportan el trabajo con IA</span></td><td>EESE</td><td>Por cotizar</td></tr>
        <tr><td><b>Conexión con software y sistemas</b><br><span class="src">Hiperconectividad de la fase 2</span></td><td>EESE · con propuesta de fase 2</td><td>Se define al cierre de la fase 1</td></tr>
      </tbody>
    </table></div>
    <p class="alert">⭕ La metodología, la dirección del programa, la gobernanza, los tableros y las sesiones ilimitadas sí están dentro de la inversión.</p>
  </div>"""))

# 16 Forma de pago
S.append(section('reveal', '  ' + bar('Forma de pago') + '''
  <div class="body" style="background:#F4F4F5;justify-content:center">
    <div class="pago">
      <h3>Forma de Pago</h3>
      <p>El valor total del contrato se pagará en <b>dos desembolsos</b>: <b>el 50%</b> como anticipo, a la firma del contrato y del acta de inicio del proyecto, y <b>el 50% restante a los treinta (30) días</b> del inicio oficial del proyecto, el 16 de enero de 2027, es decir, el 16 de febrero de 2027, previa suscripción de un Acta de Avance firmada a satisfacción por la líder del proyecto designada por EESE Ingeniería, Karen.</p>
      <p><b>Por qué esta forma de pago.</b> IAM™ Intelligence es un programa de mentoría con alcances cuantitativos y cualitativos, no un proyecto de entregable único al cierre. El mayor esfuerzo se concentra en las primeras semanas: diagnóstico individual, línea base, gobernanza de la semana 1 y configuración de cada área. Por eso el avance se valida con la firma del sponsor sobre lo que se va logrando.</p>
      <p>El Acta de Avance deberá ser suscrita dentro de los cinco (5) días hábiles anteriores al vencimiento del plazo. Vencido dicho plazo sin observaciones escritas, el pago se entenderá exigible en los términos acordados.</p>
    </div>
    <div class="paygrid">
      <div class="card k"><span class="big" style="font-size:44px">50%</span><p>Anticipo, firma del contrato y acta de inicio (diciembre de 2026): <b>$16.900.000 + IVA</b></p></div>
      <div class="card k"><span class="big" style="font-size:44px">50%</span><p>A los 30 días del inicio (16 de febrero de 2027), con Acta de Avance firmada por Karen, líder del proyecto: <b>$16.900.000 + IVA</b></p></div>
    </div>
  </div>'''))


# 16b Qué se decide
S.append(section('dark reveal', '  ' + bar('Qué se decide ahora: tres cosas, en este orden', '<span class="tag"><img src="{{GLOBITO}}" alt="">IAM Intelligence™ · EESE 2027</span>', True) + """
  <div class="body" style="justify-content:center;min-height:440px;gap:22px">
    <p style="color:#E6E6E6;font-size:22px">Con estas tres decisiones, el programa arranca en diciembre con la dirección y el 16 de enero con todo el equipo.</p>
    <div class="cards c3">
      <div class="card k"><span class="big">01</span><p><b>Los participantes</b></p><p>Nombres y cargos de las 11 personas en las 3 áreas, con Karen como sponsor.</p></div>
      <div class="card k"><span class="big">02</span><p><b>La firma y el anticipo en diciembre</b></p><p>50% a la firma del contrato para reservar las fechas y arrancar con la dirección.</p></div>
      <div class="card k"><span class="big">03</span><p><b>La fecha del kickoff</b></p><p>Presencial o virtual, antes de las vacaciones del equipo, para sensibilizar a todos.</p></div>
    </div>
    <p class="roi" style="margin:0"><b>Inversión:</b> $33.800.000 + IVA · 50% a la firma en diciembre y 50% el 16 de febrero de 2027 con el Acta de Avance firmada por Karen · Vigencia hasta el 31 de diciembre de 2026.</p>
  </div>"""))

# 17 Cierre
S.append(section('dark reveal', '''  <div class="close">
    <div>
      <div class="logo-row"><img class="glob" src="{{GLOBITO}}" alt="Globito IAM™"><span class="wm" style="font-size:clamp(56px,7vw,88px)">IAM<sup>™</sup></span></div>
      <p style="color:#CFCFCF;margin-top:6px">Influence, AI &amp; Monetization</p>
      <div class="auth">
        <div><b>1.500+</b><span>profesionales mentoreados</span></div>
        <div><b>40+</b><span>empresas</span></div>
        <div><b>8</b><span>países LATAM</span></div>
      </div>
      <div class="progs">
        <span class="lab">CLIENTES IAM™</span>
        <span>→ Comfacesar · IAM™ Intelligence e IAM™ Ambassadors, 2026</span>
        <span>→ Drummond · Grupo Bimbo · Bavaria · Grupo Abstract</span>
      </div>
    </div>
    <div class="steps">
      <h2>¿Qué sigue?</h2>
      <div class="step"><span class="n">01</span><div><b>Confirmar participantes</b><p>Nombres y cargos de las 11 personas en las 3 áreas.</p></div></div>
      <div class="step"><span class="n">02</span><div><b>Firma del contrato y anticipo</b><p>50% de anticipo para reservar las fechas y preparar el diagnóstico.</p></div></div>
      <div class="step"><span class="n">03</span><div><b>Kickoff en diciembre y arranque oficial el 16 de enero</b><p>Sensibilización del equipo, sesiones con la dirección y agenda de las 11 sesiones de diagnóstico.</p></div></div>
    </div>
  </div>
  <div class="foot"><img src="{{GLOBITO}}" alt="">Propuesta vigente hasta el 31 de diciembre de 2026 · Sandra Curvelo · Founder &amp; CSO, IAM™ · linkedin.com/in/sandra-curvelo-iam · iamlatam.co</div>'''))
S[-1] = S[-1].replace('<span class="pageno"></span>', '<span class="pageno" style="color:#fff"></span>')

body = '<main class="deck">\n\n' + '\n'.join(S) + '\n</main>\n'

# Extra JS: cronograma + simulador
extra_js = r"""
  /* Cronograma */
  (function(){
    var W=[['14 dic','Kickoff'],['21 dic a 15 ene','Vacaciones equipo'],['18 ene','Sem 1'],['25 ene','Sem 2'],['1 feb','Sem 3'],['8 feb','Sem 4'],['15 feb','Sem 5'],['22 feb','Sem 6'],['1 mar','Sem 7'],['8 mar','Sem 8'],['15 mar','Sem 9 · cierre'],['17 a 31 mar','Estabilización']];
    var A=[
      ['Kickoff de sensibilización','Presencial o virtual · todo el equipo',[[4,'Kickoff'],0,0,0,0,0,0,0,0,0,0,0]],
      ['Configuración y mapeo de procesos','Dashboard de procesos',[[2,'Configuración'],[1,'Director'],[4,'Dashboard'],[3,'Mapeo'],[2,'Mapeo'],0,0,0,0,0,0,0]],
      ['Sesiones con la dirección','Jaime Arturo · base de conocimiento',[[3,'Director'],[3,'Director'],[2,'Base'],[1,'Base'],0,[1,'Base'],0,0,[1,'Base'],0,0,0]],
      ['Sesiones abiertas en diciembre','Para quien quiera adelantar',['g','g',0,0,0,0,0,0,0,0,0,0]],
      ['Diagnóstico individual','1 por persona · 11',[0,0,[3,'6 ses.'],[3,'5 ses.'],0,0,0,0,0,0,0,0]],
      ['Sesión por área','3 sesiones',[0,0,0,[3,'3 ses.'],0,0,0,0,0,0,0,0]],
      ['Mentoría individual','Ilimitada · ≈96 estimadas',[0,0,0,[2,'8 ses.'],[4,'14 ses.'],[4,'14 ses.'],[4,'14 ses.'],[4,'14 ses.'],[3,'12 ses.'],[3,'12 ses.'],[2,'8 ses.'],'g']],
      ['Dirección y comité','Hitos del programa',[0,0,[3,'Acta de inicio'],0,0,[2,'Comité 1'],[3,'Acta de avance 16 feb'],0,0,0,[4,'Cierre 16 mar'],[3,'Cierre fase 1']]],
      ['Gobernanza','Por capas',[0,0,[3,'Semáforo'],[2,'Acceso'],[2,'Registro'],0,0,[2,'Comité'],0,0,[3,'Plan'],0]],
      ['Medición IAE™','Semanal',[0,0,[1,'Línea base'],[1,'IAE'],[1,'IAE'],[2,'IAE'],[2,'IAE'],[2,'IAE'],[2,'IAE'],[2,'IAE'],[4,'IAE final'],'g']]
    ];
    var th=document.querySelector('#crono thead tr'); if(!th) return;
    W.forEach(function(w,i){ var c=document.createElement('th'); if(i<2||i===11) c.className='c'; c.innerHTML=w[0]+'<small>'+w[1]+'</small>'; th.appendChild(c); });
    var cb=document.querySelector('#crono tbody'), k=0;
    A.forEach(function(r){
      var tr=document.createElement('tr'), h='<td class="rl">'+r[0]+'<small>'+r[1]+'</small></td>';
      r[2].forEach(function(c){ var d='transition-delay:'+(reduce?0:(k++*18))+'ms';
        if(c==='g') h+='<td class="cl vg" style="'+d+'">Si se requiere</td>';
        else if(!c) h+='<td class="cl v0" style="'+d+'"></td>';
        else h+='<td class="cl v'+c[0]+'" style="'+d+'">'+c[1]+'</td>'; });
      tr.innerHTML=h; cb.appendChild(tr);
    });
  })();


  /* Curva de valor acumulado */
  (function(){
    var g=document.getElementById('vgrid'); if(!g) return;
    var x0=56,x1=560,y0=20,y1=290,MAX=500;
    function X(m){return x0+(x1-x0)*m/12;} function Y(v){return y1-(y1-y0)*v/MAX;}
    var h='';[0,100,200,300,400,500].forEach(function(v){h+='<line x1="'+x0+'" x2="'+x1+'" y1="'+Y(v)+'" y2="'+Y(v)+'" stroke="#E4E4E7"/><text x="'+(x0-8)+'" y="'+(Y(v)+4)+'" text-anchor="end">'+v+'</text>';});
    [0,3,6,9,12].forEach(function(m){h+='<text x="'+X(m)+'" y="'+(y1+20)+'" text-anchor="middle">Mes '+m+'</text>';});
    h+='<line x1="'+x0+'" x2="'+x1+'" y1="'+Y(33.8)+'" y2="'+Y(33.8)+'" stroke="#0A0A0A" stroke-dasharray="5 5"/><text x="'+(x0+6)+'" y="'+(Y(33.8)-6)+'">Inversión $33,8 M</text>';
    g.innerHTML=h;
    [[1,156.3],[2,260.6],[3,469.0]].forEach(function(r){var d='M'+X(0)+' '+Y(0);for(var m=1;m<=12;m++){d+=' L'+X(m).toFixed(1)+' '+Y(r[1]*m/12).toFixed(1);}
      document.getElementById('vl'+r[0]).setAttribute('d',d); var t=document.getElementById('vt'+r[0]); t.setAttribute('x',X(12)+8); t.setAttribute('y',Y(r[1])+5); });
  })();

  /* Simulador */
  (function(){
    var FIX=16900000, PP=16900000/11, SES=10, MIN=8, MAX=15, n=11, ant=50;
    function cop(x){ return '$'+Math.round(x).toLocaleString('es-CO'); }
    var el=function(id){ return document.getElementById(id); };
    function upd(){
      var v=PP*n, t=FIX+v, s=n*SES, a=t*ant/100;
      el('s_n').textContent=n; el('a_n').textContent=ant+'%';
      el('s_tot').textContent=cop(t); el('s_var').textContent=cop(v);
      el('s_varc').textContent=n+' personas × $1.536.364';
      el('s_ant').textContent=cop(a); el('s_sal').textContent=cop(t-a);
      el('s_ses').textContent='≈ '+cop(t/s); el('s_sesc').textContent=cop(t)+' ÷ '+s+' sesiones estimadas';
      el('s_min').disabled=(n<=MIN); el('s_plus').disabled=(n>=MAX);
      el('a_min').disabled=(ant<=30); el('a_plus').disabled=(ant>=70);
      var msg=[];
      if(n===MIN) msg.push('Mínimo del programa: 8 participantes.'); else if(n<11) msg.push('El componente fijo no baja: se instala igual.'); else if(n>11) msg.push('Por encima del alcance propuesto de 11 personas.');
      if(ant!==50) msg.push('Anticipo del '+ant+'%: cambia la caja del primer pago, no el precio.');
      el('s_note').textContent=msg.join(' ');
    }
    if(!el('s_n')) return;
    el('s_min').onclick=function(){ if(n>MIN){n--;upd();} };
    el('s_plus').onclick=function(){ if(n<MAX){n++;upd();} };
    el('a_min').onclick=function(){ if(ant>30){ant-=10;upd();} };
    el('a_plus').onclick=function(){ if(ant<70){ant+=10;upd();} };
    el('s_reset').onclick=function(){ n=11; ant=50; upd(); };
    upd();
  })();
"""
script2 = script.replace("  var FR=[", extra_js + "\n  var FR=[", 1)
assert script2 != script

# PoC 4: rutina administrativa (de la aceptación al arranque)
POC4 = """,
   {t:'Rutina administrativa', ag:'Agente administrativo', ba:'Antes: 1 a 2 días entre la aceptación y la reunión de arranque · Con el agente: el mismo día, con la firma de la sponsor',
    k:[['Proyectos en arranque',3,0,''],['Pasos ejecutados hoy',18,3,''],['Pendientes de firma de Karen',2,0,'']],
    th:['Paso','Proyecto','Disparador','Dato clave','Responsable','Resultado del agente'],
    rows:[['1 · Aceptación','Conjunto de 6 torres','Correo del cliente, 7:02 a. m.','Oferta OF-118 aceptada','Asistente',G+'Radicado'+E,'Correo de aceptación de la Constructora E radicado en el proyecto P-2027-014 y asignado al ingeniero responsable',0],
          ['2 · Contrato y pólizas','Conjunto de 6 torres','Valor supera el umbral de pólizas','Póliza de cumplimiento','Dirección administrativa',Y+'Pólizas solicitadas'+E,'Contrato en borrador con el alcance de la oferta y solicitud de pólizas de cumplimiento a la aseguradora',1],
          ['3 · Cuenta de cobro','Conjunto de 6 torres','Contrato firmado','Anticipo del 50%','Auxiliar contable',G+'Lista para firma'+E,'Cuenta de cobro del anticipo generada con los datos del contrato; lista para la firma de Karen',1],
          ['4 · Bienvenida','Conjunto de 6 torres','Anticipo facturado','Contactos del proyecto','Asistente',G+'Carta enviada'+E,'Carta de bienvenida enviada con los contactos del proyecto: ingeniero responsable, digitación y administración',0],
          ['5 · Arranque','Conjunto de 6 torres','Carta enviada','Jueves, 10:00 a. m.','Dirección',G+'Reunión agendada'+E,'Reunión de arranque agendada con agenda de alcance, expectativas y sistema estructural; se graba con aviso a los asistentes',0],
          ['6 · Acta','Conjunto de 6 torres','Fin de la reunión','6 compromisos con fecha','Dirección',Y+'Acta para revisión'+E,'Acta de arranque con 6 compromisos y responsables enviada a los asistentes para revisión',0]],
    viz:'none'}"""
script2 = script2.replace("viz:'gauges'}\n  ];", "viz:'gauges'}" + POC4 + "\n  ];", 1)
assert POC4 in script2

POC1 = """{t:'Ofertas con el criterio del director', ag:'Agente de ofertas', ba:'Antes: 1 a 2 días armando cada oferta · Con el agente: borrador en 1 hora, el director ajusta el valor y firma',
    k:[['Solicitudes de oferta del mes',9,0,''],['Ofertas listas para el director',4,1,''],['Cartas de aceptación enviadas',2,0,'']],
    th:['Cliente','Proyecto','Área','Servicio','Base usada','Resultado del agente'],
    rows:[['Constructora A · cliente histórico','Torre residencial de 18 pisos','24.000 m²','Diseño estructural','Oferta modelo de torres',G+'Lista para el director'+E,'Constructora A: oferta armada con la oferta modelo de torres y el alcance del correo; el director ajusta el valor y firma',1],
          ['Industrial C','Nave con luces de 30 m','8.000 m²','Diseño y fundaciones','Oferta modelo de naves',Y+'Alcance ajustado'+E,'Industrial C pidió incluir fundaciones: alcance recalculado con el criterio de la oferta modelo, espera al director',1],
          ['Conjunto D','Edificio de 1985','6.200 m²','Estudio de vulnerabilidad','Oferta especial',Y+'Insumos listos'+E,'Conjunto D es un estudio especial: el agente reunió planos, año de construcción y norma aplicable para que el director prepare la oferta',0],
          ['Constructora E','Conjunto de 6 torres','40.000 m²','Diseño estructural','Oferta aceptada',G+'Carta de aceptación'+E,'Constructora E aceptó: carta de agradecimiento con los contactos del proyecto lista y rutina administrativa activada',0]],
    viz:'none'},
   """
i1 = script2.index("{t:'Propuestas a constructoras'"); i2 = script2.index("{t:'Proyectos y revisión NSR-10'")
script2 = script2[:i1] + POC1 + script2[i2:]

# Count fix: pager "x / 10" will be updated by JS upd()
out = head + body + script2
open(root + 'eese/src-propuesta-eese.html', 'w').write(out)
g = 'data:image/png;base64,' + base64.b64encode(open('/home/user/Play-Sales-Revolution-AI/marca/iam-globito.png', 'rb').read()).decode()
e = 'data:image/png;base64,' + base64.b64encode(open(root + 'eese/logo-eese-oscuro.png', 'rb').read()).decode()
open(root + 'eese/propuesta-iam-intelligence-eese.html', 'w').write(out.replace('{{GLOBITO}}', g).replace('{{EESE}}', e))
print('ok', out.count('<section'), 'Ultracem' in out)
