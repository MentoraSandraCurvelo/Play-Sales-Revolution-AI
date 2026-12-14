  // Sala de control: una campaña de ejemplo pasa en relevo por los 5 agentes.
  // Cada agente construye su entregable, lo deja en la bandeja de aprobación humana y, al aprobarse, entrega el testigo al siguiente.
  // Con "reducir movimiento" se ve la campaña completa y cada agente se consulta con un toque.
  (function(){
    var root=document.getElementById('sala'); if(!root) return;
    var RM=window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var SX=[
      {team:'Brief y editorial',ag:'Agente de brief',lv:'N2',who:'Editorial',what:'Brief completo y textos base',n:2,
       ba:'Antes: el brief va y vuelve hasta estar completo · Con el agente: completo, repartido y con textos base en una vuelta'},
      {team:'Diseño y publicidad',ag:'Agente de piezas',lv:'N2',who:'Diseño y publicidad',what:'3 piezas dentro del manual de marca',n:3,
       ba:'Antes: cada pieza sencilla se diseña desde cero · Con el agente: el diseñador recibe propuestas dentro del manual y solo ajusta'},
      {team:'Mercadeo relacional',ag:'Agente de segmentación',lv:'N2',who:'Mercadeo relacional',what:'3 mensajes, uno por segmento y canal',n:3,
       ba:'Antes: un mismo mensaje para toda la base · Con el agente: una versión por segmento y canal, en borrador hasta que alguien apruebe'},
      {team:'Mercadeo digital',ag:'Agente de parrilla',lv:'N2',who:'Mercadeo digital',what:'Parrilla de la semana con 8 publicaciones',n:8,
       ba:'Antes: la parrilla se arma a mano en una hoja · Con el agente: red, día, hora y copy propio por red, listos para revisar'},
      {team:'Prensa',ag:'Agente de comunicados',lv:'N1',who:'Prensa',what:'Comunicado, lista de medios y kit',n:3,
       ba:'Antes: una sola persona sostiene comunicados y medios · Con el agente: borrador con datos aprobados y kit listo para revisar'}
    ];
    function I(h){ return '<div class="sx-i">'+h+'</div>'; }
    function out(i){
      if(i===0){
        var f=[['Objetivo de la comunicación',1],['Público y segmento',1],['Canales: correo, redes y prensa',1],['Fecha de salida',2],['Mensajes clave y datos del evento',1],['Aprobador de la línea',2],['Piezas por formato',1]];
        return '<div class="sx-doc"><div class="sx-dh">Brief · Media maratón de los empresarios <em>ejemplo</em></div><div class="sx-cols"><ul class="sx-chk">'+
          f.map(function(x){ return '<li class="sx-i'+(x[1]===2?' ask':'')+'"><b>'+(x[1]===2?'Pedido a la línea · ':'')+'</b>'+x[0]+'</li>'; }).join('')+
          '</ul><div><p class="sx-k">Reparto automático</p>'+
          [['Editorial','hoy'],['Diseño y publicidad','mañana'],['Mercadeo relacional','jueves'],['Mercadeo digital','jueves'],['Prensa','viernes']].map(function(r){ return I('<span class="sx-route"><b>'+r[0]+'</b><i>'+r[1]+'</i></span>'); }).join('')+
          '</div></div></div>';
      }
      if(i===1){
        var hd='La media maratón de los empresarios';
        return '<div class="sx-pz">'+
          I('<div class="pz sq"><span class="pz-k">Post cuadrado</span><b>'+hd+'</b><span class="pz-cta">Inscribe a tu equipo</span></div>')+
          I('<div class="pz st"><span class="pz-k">Historia</span><b>Corre por una ciudad que emprende</b><span class="pz-cta">Inscríbete</span></div>')+
          I('<div class="pz bn"><span class="pz-k">Banner web</span><b>'+hd+'</b><span class="pz-cta">Más información</span></div>')+
          '</div><div class="sx-tags">'+['Tipografía del manual','Paleta del manual','Área de respeto del logo','Texto legal'].map(function(t){ return I('<span class="sx-ok">'+t+'</span>'); }).join('')+'</div>';
      }
      if(i===2){
        var m=[['Empresas afiliadas','Correo','Tu equipo corre con la Cámara: las inscripciones ya están abiertas.'],['Emprendedores','WhatsApp','Hola, abrimos inscripciones para la media maratón de los empresarios. ¿Te reservamos un cupo?'],['Áreas de talento humano','SMS','Media maratón empresarial: inscribe a tu equipo antes del cierre.']];
        return '<div class="sx-seg">'+m.map(function(r){ return I('<div class="seg"><div class="seg-h"><b>'+r[0]+'</b><span class="ch">'+r[1]+'</span></div><p class="bub">'+r[2]+'</p></div>'); }).join('')+
          '</div><p class="sx-note">Todo queda en borrador: nada sale sin la aprobación del equipo.</p>';
      }
      if(i===3){
        var d=['Lun','Mar','Mié','Jue','Vie'], rows=[['LinkedIn',['Anuncio 9:00','','Testimonio 12:00','','Cierre 8:00']],['Instagram',['','Historia 18:00','','Reel 19:00','Cuenta regresiva']],['Facebook',['Evento 10:00','','','Recordatorio 17:00','']]];
        return '<div class="sx-cal"><div class="c h"></div>'+d.map(function(x){ return '<div class="c h">'+x+'</div>'; }).join('')+
          rows.map(function(r){ return '<div class="c rh">'+r[0]+'</div>'+r[1].map(function(x){ return x?I('<div class="c f">'+x+'</div>'):'<div class="c"></div>'; }).join(''); }).join('')+'</div>';
      }
      return '<div class="sx-doc pr"><div class="sx-dh">Comunicado de prensa · borrador <em>ejemplo</em></div>'+
        I('<p class="pr-t">La Cámara de Comercio de Bogotá abre inscripciones para la media maratón de los empresarios</p>')+
        I('<p class="pr-l">Bogotá, fecha por definir. Empresas de todos los tamaños podrán inscribir a sus equipos…</p>')+
        I('<p class="pr-l">Datos del evento tomados solo del brief aprobado por la línea.</p>')+
        '<div class="sx-tags">'+I('<span class="sx-ok">Lista de medios económicos y deportivos</span>')+I('<span class="sx-ok">Kit de rueda de prensa</span>')+'</div></div>';
    }
    var relay=root.querySelector('#sxRelay'), stage=root.querySelector('#sxOut'), inbox=root.querySelector('#sxInbox'),
        ba=root.querySelector('#sxBa'), cA=root.querySelector('#sxA'), cE=root.querySelector('#sxE'), fill=root.querySelector('#sxFill'),
        bP=root.querySelector('#sxPlay'), bR=root.querySelector('#sxRe'), st=root.querySelector('#sxSt');
    relay.innerHTML=SX.map(function(a,i){ return '<button type="button" class="nd" data-i="'+i+'"><span class="dot">'+(i+1)+'</span><b>'+a.team+'</b><small>'+a.ag+' · '+a.lv+'</small></button>'; }).join('');
    var seen={}, nodes=[].slice.call(relay.querySelectorAll('.nd')), T=[], cur=0, phase='', playing=false, visible=false, done=[];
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
    function show(i,full){
      stage.innerHTML='<div class="sx-hd"><span class="sx-n">'+(i+1)+'</span><div><b>'+SX[i].ag+'</b><small>'+SX[i].team+' · nivel '+SX[i].lv+'</small></div></div>'+out(i);
      ba.textContent=SX[i].ba;
      var it=[].slice.call(stage.querySelectorAll('.sx-i'));
      if(full){ it.forEach(function(x){ x.classList.add('in'); }); return it.length; }
      it.forEach(function(x,j){ at(350+j*420,function(){ x.classList.add('in'); }); });
      return it.length;
    }
    function work(i){
      clear(); cur=i; phase='work'; paint();
      var n=show(i,false);
      if(playing) at(650+n*420,function(){ phase='appr'; paint(); if(playing) at(2400,approve); });
    }
    function approve(){
      clear(); done[cur]=true; phase='';
      if(cur<SX.length-1){ paint(); at(500,function(){ work(cur+1); }); } else { playing=false; paint(); }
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
    if(RM){ for(var j=0;j<SX.length;j++) done[j]=true; cur=0; phase=''; show(0,true); paint(); return; }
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
