  // Sala de control: una campaña de ejemplo pasa en relevo por los 5 agentes.
  // Cada agente construye su entregable, lo deja en la bandeja de aprobación humana y, al aprobarse, entrega el testigo al siguiente.
  // Con "reducir movimiento" se ve la campaña completa y cada agente se consulta con un toque.
  (function(){
    var root=document.getElementById('sala'); if(!root) return;
    var RM=window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var LC='{{CCBC}}', LW='{{CCBW}}';
    var SX=[
      {team:'Brief y editorial',ag:'Agente de brief',lv:'N2',who:'Editorial',what:'Brief completo, reparto y 4 textos base',n:5,
       ba:'Antes: el brief va y vuelve hasta estar completo · Con el agente: completo, repartido y con textos base en una sola vuelta'},
      {team:'Diseño y publicidad',ag:'Agente de piezas',lv:'N2',who:'Diseño y publicidad',what:'1 pieza principal en 8 formatos, dentro del manual',n:8,
       ba:'Antes: cada formato se diseña desde cero, ≈1.250 piezas al mes · Con el agente: una pieza principal se vuelve 8 formatos y el diseñador solo ajusta'},
      {team:'Mercadeo relacional',ag:'Agente de segmentación',lv:'N2',who:'Mercadeo relacional',what:'4 segmentos, 3 canales, envío en borrador',n:4,
       ba:'Antes: segmentar y escribir cada versión a mano · Con el agente: una versión por segmento y canal, lista para aprobar el mismo día'},
      {team:'Mercadeo digital',ag:'Agente de parrilla',lv:'N2',who:'Mercadeo digital',what:'Parrilla de la semana y copy propio por red',n:5,
       ba:'Antes: la parrilla se arma a mano para cada red · Con el agente: red, día, hora, pieza y copy listos para publicar con aprobación'},
      {team:'Prensa',ag:'Agente de comunicados',lv:'N1',who:'Prensa',what:'Comunicado, lista de medios y kit de rueda de prensa',n:3,
       ba:'Antes: una sola persona sostiene comunicados y medios · Con el agente: borrador con datos aprobados y kit listo para revisar'}
    ];
    function I(h,c){ return '<div class="sx-i'+(c?' '+c:'')+'">'+h+'</div>'; }
    // Pieza de ejemplo con el logo de la Cámara: f = formato
    function PZ(f,lab,big){
      var dark=f!=='bn'&&f!=='mail', L=dark?LW:LC;
      return '<div class="pz2 f-'+f+(dark?'':' light')+'"><span class="pk">'+lab+'</span><span class="k21">21K</span>'+
        '<div class="pt"><b>'+(big||'La media maratón de los empresarios')+'</b><span class="cta">Inscribe a tu equipo</span></div><img class="pl" src="'+L+'" alt=""></div>';
    }
    function out(i){
      if(i===0){
        var f=[['Objetivo de la comunicación',1],['Público y segmento',1],['Canales: correo, redes y prensa',1],['Fecha de salida',2],['Mensajes clave y datos del evento',1],['Aprobador de la línea',2],['Piezas por formato',1]];
        return '<div class="g2">'+
          '<div>'+I('<div class="mail"><div class="mh"><span class="mdot"></span><b>Nuevo brief</b><i>08:02</i></div><p><b>De:</b> Línea de eventos <em>(ejemplo)</em></p><p><b>Asunto:</b> Campaña media maratón de los empresarios</p><p class="mb">Necesitamos correo a afiliados, piezas para redes y un comunicado para abrir inscripciones.</p><div class="att"><span>Brief.pdf</span><span>Datos del evento.xlsx</span></div></div>')+
          '<ul class="sx-chk">'+f.map(function(x){ return '<li class="sx-i'+(x[1]===2?' ask':'')+'">'+x[0]+(x[1]===2?' <b>· pedido a la línea en 1 vuelta</b>':'')+'</li>'; }).join('')+'</ul></div>'+
          '<div><p class="sx-k">Reparto automático con fecha</p>'+
          [['Editorial','Textos base','hoy'],['Diseño y publicidad','Pieza principal y formatos','mañana'],['Mercadeo relacional','Envío segmentado','jueves'],['Mercadeo digital','Parrilla de redes','jueves'],['Prensa','Comunicado y kit','viernes']].map(function(r){ return I('<span class="sx-route"><b>'+r[0]+'</b><span>'+r[1]+'</span><i>'+r[2]+'</i></span>'); }).join('')+
          '<p class="sx-k" style="margin-top:10px">Textos base para todos</p><div class="tb">'+
          [['Asunto','Tu equipo corre con la Cámara'],['Titular','La media maratón de los empresarios'],['Copy','Corre por una ciudad que emprende'],['Llamado','Inscríbete antes del cierre']].map(function(r){ return I('<span><i>'+r[0]+'</i>'+r[1]+'</span>'); }).join('')+
          '</div></div></div>';
      }
      if(i===1){
        return '<div class="g2 pzg">'+
          '<div><p class="sx-k">1 · La pieza principal se arma dentro del manual</p><div class="mother">'+
            I('<div class="ly bg"></div>','l1')+I('<span class="ly k21b">21K</span>','l2')+I('<div class="ly tt"><b>La media maratón de los empresarios</b><span>Inscribe a tu equipo</span></div>','l3')+I('<img class="ly lg" src="'+LW+'" alt="Logo de la Cámara de Comercio de Bogotá">','l4')+
          '</div><div class="rules">'+['Paleta del manual','Tipografía','Zona de protección del logo','Texto legal'].map(function(t){ return I('<span class="sx-ok">'+t+'</span>'); }).join('')+'</div></div>'+
          '<div><p class="sx-k">2 · Se vuelve 8 formatos en segundos</p><div class="fmts">'+
            [['sq','Post 1:1'],['st','Historia 9:16'],['tv','Pantalla 16:9'],['bn','Banner web'],['li','LinkedIn'],['mail','Cabezote de correo'],['wa','WhatsApp'],['ev','Evento']].map(function(r){ return I(PZ(r[0],r[1]),'fm g-'+r[0]); }).join('')+
          '</div><p class="sx-k" style="margin-top:10px">3 · Los equipos sacan sus piezas de la biblioteca</p><div class="dl">'+
            [['MR','Mercadeo relacional','descargó el cabezote de correo'],['MD','Mercadeo digital','descargó post, historia y LinkedIn'],['PR','Prensa','descargó la pieza de evento']].map(function(r){ return I('<span><b class="av">'+r[0]+'</b><span><b>'+r[1]+'</b> '+r[2]+'</span></span>'); }).join('')+
          '</div></div></div>'+
          I('<div class="scale"><span class="big" data-to="1250">0</span><span>piezas al mes hoy en Diseño y publicidad <em>(dato de la reunión)</em>. Las sencillas parten de una pieza principal; las campañas complejas siguen con el equipo y la agencia.</span></div>');
      }
      if(i===2){
        var dots=''; for(var d=0;d<60;d++){ var sg=d<24?'a':d<40?'b':d<52?'c':d<58?'d':'x'; dots+='<i class="'+sg+'" style="--d:'+(d*18)+'ms"></i>'; }
        return '<div class="g2">'+
          '<div><p class="sx-k">Base de la campaña <em>(ejemplo)</em></p>'+I('<div class="sgd">'+dots+'</div>','dotsw')+
          '<div class="lgd">'+[['a','Empleados de empresas afiliadas','6.500'],['b','Afiliados','4.200'],['c','Asistentes a eventos anteriores','3.100'],['d','Empresas de deporte y salud','1.800'],['x','Sin autorización vigente · excluidos','212']].map(function(r){ return I('<span><i class="'+r[0]+'"></i>'+r[1]+'<b>'+r[2]+'</b></span>'); }).join('')+'</div></div>'+
          '<div><p class="sx-k">Una versión por segmento y canal</p><div class="chs">'+
            I('<div class="em"><div class="emh">Correo · afiliados</div>'+PZ('mail','')+'<p><b>Asunto:</b> Tu equipo corre con la Cámara</p></div>')+
            I('<div class="ph"><div class="phh">WhatsApp · deporte y salud</div><p class="wa">Hola, abrimos inscripciones para la media maratón de los empresarios. ¿Te reservamos cupos para tu equipo?</p></div>')+
            I('<div class="ph"><div class="phh">SMS · asistentes</div><p class="sms">Volvemos a correr. Inscripciones abiertas en el portal de la Cámara.</p></div>')+
          '</div>'+I('<p class="draft">Envío programado en borrador para el jueves 8:00 · lo dispara una persona del equipo</p>')+'</div></div>';
      }
      if(i===3){
        var dd=['Lun','Mar','Mié','Jue','Vie'], rows=[['LinkedIn',['Anuncio 8:00','','Testimonio 12:00','','Cierre 8:00']],['Instagram',['','Carrusel 12:00','','Reel 19:00','Cuenta regresiva']],['Facebook',['Evento 10:00','','','Recordatorio 17:00','']]];
        return '<div class="sx-cal"><div class="c h"></div>'+dd.map(function(x){ return '<div class="c h">'+x+'</div>'; }).join('')+
          rows.map(function(r){ return '<div class="c rh">'+r[0]+'</div>'+r[1].map(function(x){ return x?I('<div class="c f">'+x+'</div>'):'<div class="c"></div>'; }).join(''); }).join('')+'</div>'+
          '<div class="phones">'+
          [['li','LinkedIn','Las empresas que corren juntas crecen juntas. Inscribe a tu equipo.'],['st','Instagram','Cinco razones para correr con la Cámara. La quinta es tu equipo.'],['sq','Facebook','Este domingo corremos por una ciudad que emprende. ¿Vienes?']].map(function(r){ return I('<div class="phn"><div class="phh">'+r[1]+'</div>'+PZ(r[0],'')+'<p>'+r[2]+'</p></div>'); }).join('')+'</div>';
      }
      return '<div class="g2">'+
        '<div class="sx-doc pr"><div class="sx-dh">Comunicado de prensa · borrador <em>ejemplo</em></div>'+
        I('<p class="pr-t">La Cámara de Comercio de Bogotá abre inscripciones para la media maratón de los empresarios</p>')+
        I('<p class="pr-l"><b>Bogotá, fecha por definir.</b> Empresas de todos los tamaños podrán inscribir a sus equipos en la primera media maratón empresarial de la ciudad…</p>')+
        I('<p class="pr-l">Fecha, cupos y categorías tomados solo de la fuente aprobada.</p>')+
        I('<p class="pr-q">"Cita del vocero: solo la autorizada, textual y sin cambios."</p>')+'</div>'+
        '<div><p class="sx-k">Lista de medios <em>(ejemplo)</em></p><div class="media">'+
        ['Económicos','Deportivos','Radio','Televisión','Digitales','Locales'].map(function(m,k){ return I('<span>'+m+'<b>'+[6,5,4,3,4,2][k]+'</b></span>'); }).join('')+
        '</div><p class="sx-k" style="margin-top:10px">Kit de rueda de prensa</p><div class="kit">'+
        ['Comunicado.docx','Ficha del evento.pdf','Preguntas probables.docx','Piezas para medios.zip'].map(function(k){ return I('<span>'+k+'</span>'); }).join('')+'</div></div></div>';
    }
    function fin(){
      return '<div class="fin"><p class="sx-k">Lo que salió de una sola campaña, con 5 aprobaciones humanas</p><div class="fg">'+
        [['1','brief completo en una vuelta'],['4','textos base para todos los equipos'],['8','formatos desde una pieza principal'],['4','versiones por segmento y canal'],['5','publicaciones en la parrilla'],['1','comunicado con kit de prensa']].map(function(r){ return I('<div><b data-to="'+r[0]+'">0</b><span>'+r[1]+'</span></div>'); }).join('')+
        '</div>'+I('<p class="fl">Esto es <b>una</b> campaña. Hoy el equipo produce ≈1.250 piezas al mes. En los 2 meses, cada persona de los 4 equipos aprende a hacer esto con sus propias campañas, para que ese volumen deje de depender de diseñar cada pieza desde cero.</p>')+'</div>';
    }
    var relay=root.querySelector('#sxRelay'), stage=root.querySelector('#sxOut'), inbox=root.querySelector('#sxInbox'),
        ba=root.querySelector('#sxBa'), cA=root.querySelector('#sxA'), cE=root.querySelector('#sxE'), fill=root.querySelector('#sxFill'),
        bP=root.querySelector('#sxPlay'), bR=root.querySelector('#sxRe'), st=root.querySelector('#sxSt');
    relay.innerHTML=SX.map(function(a,i){ return '<button type="button" class="nd" data-i="'+i+'"><span class="dot">'+(i+1)+'</span><b>'+a.team+'</b><small>'+a.ag+' · '+a.lv+'</small></button>'; }).join('');
    var STEP=340, seen={}, nodes=[].slice.call(relay.querySelectorAll('.nd')), T=[], cur=0, phase='', playing=false, visible=false, done=[];
    function clear(){ T.forEach(clearTimeout); T=[]; }
    function at(ms,f){ T.push(setTimeout(f,ms)); }
    function paint(){
      nodes.forEach(function(n,i){ n.className='nd'+(done[i]?' ok':i===cur?(phase==='appr'?' appr':' work'):''); });
      var k=done.filter(Boolean).length, ent=0; SX.forEach(function(a,i){ if(done[i]) ent+=a.n; });
      cA.textContent=k; cE.textContent=ent; fill.style.width=(k/SX.length*100)+'%';
      inbox.innerHTML=SX.map(function(a,i){
        if(done[i]) return '<li class="ok" data-k="o'+i+'"><b>'+a.who+'</b><span>'+a.what+'</span><em>Aprobado</em></li>';
        if(i===cur && phase==='appr') return '<li class="wait" data-k="w'+i+'"><b>'+a.who+'</b><span>'+a.what+'</span><button type="button" class="apr">Aprobar</button></li>';
        return '';
      }).join('') || '<li class="empty">Aún no hay nada por aprobar. El agente está trabajando.</li>';
      [].forEach.call(inbox.querySelectorAll('li[data-k]'),function(li){ var k=li.getAttribute('data-k'); if(seen[k]) li.style.animation='none'; seen[k]=1; });
      var b=inbox.querySelector('.apr'); if(b) b.onclick=function(){ approve(); };
      st.textContent= k===SX.length?'Campaña lista · 5 aprobaciones humanas':phase==='appr'?'Esperando aprobación de '+SX[cur].who:'Trabajando · '+SX[cur].ag;
      bP.textContent= playing?'Pausa':'Seguir'; bP.setAttribute('aria-pressed',playing?'false':'true');
    }
    function count(x){ [].forEach.call(x.querySelectorAll('[data-to]'),function(c){ var to=+c.getAttribute('data-to'), t0=null;
      if(RM){ c.textContent=to.toLocaleString('es-CO'); return; }
      function st(ts){ if(!t0) t0=ts; var p=Math.min(1,(ts-t0)/1100); c.textContent=Math.round(to*(1-Math.pow(1-p,3))).toLocaleString('es-CO'); if(p<1) requestAnimationFrame(st); }
      requestAnimationFrame(st); }); }
    function reveal(full,step){
      var it=[].slice.call(stage.querySelectorAll('.sx-i'));
      if(full){ it.forEach(function(x){ x.classList.add('in'); count(x); }); return it.length; }
      it.forEach(function(x,j){ at(300+j*step,function(){ x.classList.add('in'); count(x); }); });
      return it.length;
    }
    function show(i,full){
      stage.innerHTML='<div class="sx-hd"><span class="sx-n">'+(i+1)+'</span><div><b>'+SX[i].ag+'</b><small>'+SX[i].team+' · nivel '+SX[i].lv+'</small></div></div>'+out(i);
      ba.textContent=SX[i].ba;
      return reveal(full,STEP);
    }
    function showFin(full){
      stage.innerHTML='<div class="sx-hd"><span class="sx-n">5/5</span><div><b>Campaña lista</b><small>De un brief a todas las piezas, mensajes, parrilla y prensa</small></div></div>'+fin();
      ba.textContent='Un brief entra; sale la campaña completa, aprobada por las personas de cada equipo.';
      reveal(full,260);
    }
    function work(i){
      clear(); cur=i; phase='work'; paint();
      var n=show(i,false);
      if(playing) at(900+n*STEP,function(){ phase='appr'; paint(); if(playing) at(2400,approve); });
    }
    function approve(){
      clear(); done[cur]=true; phase='';
      if(cur<SX.length-1){ paint(); at(500,function(){ work(cur+1); }); } else { playing=false; paint(); showFin(false); }
    }
    function finished(){ return done.filter(Boolean).length===SX.length; }
    function restart(){ seen={}; done=[]; playing=true; work(0); }
    bP.onclick=function(){
      if(finished()){ restart(); return; }
      playing=!playing;
      if(playing){ if(phase==='appr') at(900,approve); else work(cur); } else clear();
      paint();
    };
    bR.onclick=restart;
    nodes.forEach(function(n,i){ n.onclick=function(){
      clear(); playing=false; done=[]; for(var j=0;j<i;j++) done[j]=true; cur=i; phase='appr'; show(i,true); paint();
    }; });
    document.addEventListener('keydown',function(e){ if((e.key==='p'||e.key==='P') && visible && !e.ctrlKey && !e.metaKey && !e.altKey){ bP.click(); } });
    if(RM){ for(var j=0;j<SX.length;j++) done[j]=true; cur=SX.length-1; phase=''; paint(); showFin(true); return; }
    // Estado en reposo: el primer agente terminado y esperando aprobación, legible aunque nada se mueva.
    cur=0; phase='appr'; show(0,true); paint();
    var started=false, auto=false;
    if('IntersectionObserver' in window){
      new IntersectionObserver(function(es){ es.forEach(function(e){
        visible=e.isIntersecting && e.intersectionRatio>.35;
        if(visible && !started){ started=true; restart(); }
        else if(visible && auto){ auto=false; playing=true; if(phase==='appr') at(900,approve); else work(cur); }
        else if(!visible && playing){ playing=false; auto=true; clear(); paint(); }
      }); },{threshold:[0,.35,.6]}).observe(root);
    }
  })();

  (function(){
    var root=document.getElementById('ipia'); if(!root) return;
    var GOAL=1250, N=document.getElementById('ipN'), BAR=document.getElementById('ipBar'), PCT=document.getElementById('ipPct'), LAST=document.getElementById('ipLast');
    var rows=[].slice.call(root.querySelectorAll('.ip-row'));
    var col1=rows.slice(0,4), col2=rows.slice(4);
    function mx(r){ return Math.max.apply(null,r.map(function(x){return +x.dataset.n;})); }
    var m1=mx(col1), m2=mx(col2);
    var fmt=function(n){ return String(n).replace(/\B(?=(\d{3})+(?!\d))/g,'.'); };
    var PZ=['Post Instagram · Media maratón · Gemini','Historia · Afiliaciones · Claude','Cabezote de correo · Evento · ChatGPT','Banner web · Renovación mercantil · Claude','Pieza WhatsApp · Media maratón · Gemini','Pantalla · Foro empresarial · Claude','Post LinkedIn · Formación · ChatGPT','Comunicado · Media maratón · Claude'];
    function paint(p){
      var v=Math.round(GOAL*p); N.textContent=fmt(v); BAR.style.width=(p*100)+'%'; PCT.textContent=Math.round(p*100)+'%';
      rows.forEach(function(r){ var n=+r.dataset.n, m=col1.indexOf(r)>-1?m1:m2; r.querySelector('b').textContent=fmt(Math.round(n*p)); r.querySelector('em').style.setProperty('--w',(n/m*p*100)+'%'); });
    }
    var red=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
    if(red){ paint(1); return; }
    var run=false, li=0, iv;
    function go(){
      if(run) return; run=true; var t0=null, D=7000;
      clearInterval(iv); iv=setInterval(function(){ LAST.textContent=PZ[li++%PZ.length]+' · aprobada'; },900);
      function f(t){ if(!t0) t0=t; var p=Math.min(1,(t-t0)/D); p=1-Math.pow(1-p,3); paint(p); if(p<1) requestAnimationFrame(f); else { clearInterval(iv); LAST.textContent='Meta del mes cumplida: '+fmt(GOAL)+' piezas con IA, todas con aprobación humana'; run=false; } }
      requestAnimationFrame(f);
    }
    paint(1);
    if('IntersectionObserver' in window){
      new IntersectionObserver(function(es){ es.forEach(function(e){ if(e.isIntersecting && e.intersectionRatio>.4) go(); }); },{threshold:[.4]}).observe(root);
    }
    root.addEventListener('click',go);
  })();
