  // Pruebas de concepto en vivo: cada agente trabaja en escena. Un avatar narra, la pantalla muestra lo que hace
  // (lee documentos, responde correos, escribe piezas, clasifica menciones, sigue la flota) y el registro anota cada paso.
  // Se puede pausar, seguir y repetir; al terminar se queda quieto para leer. Con "reducir movimiento" se ve el resultado final.
  var tabs=document.getElementById('poctabs'), pans=document.getElementById('pocpanels'), RUN=[], pocVisible=false, curPoc=0;
  function clock(d){ return ('0'+d.getHours()).slice(-2)+':'+('0'+d.getMinutes()).slice(-2)+':'+('0'+d.getSeconds()).slice(-2); }
  function AV(i){ return '<svg viewBox="0 0 100 100" class="orb" aria-hidden="true"><defs><radialGradient id="og'+i+'" cx="35%" cy="30%" r="75%"><stop offset="0" stop-color="#FF4A4A"/><stop offset=".55" stop-color="#C00000"/><stop offset="1" stop-color="#5E0000"/></radialGradient></defs>'+
    '<circle class="ring" cx="50" cy="50" r="47" fill="none" stroke="#C00000" stroke-width="2"/><circle cx="50" cy="50" r="40" fill="url(#og'+i+')"/>'+
    '<g class="eyes"><ellipse cx="38" cy="44" rx="5" ry="7" fill="#fff"/><ellipse cx="62" cy="44" rx="5" ry="7" fill="#fff"/></g>'+
    '<g class="mouth" fill="#fff"><rect x="39" y="62" width="4" height="6" rx="2"/><rect x="45" y="60" width="4" height="10" rx="2"/><rect x="51" y="61" width="4" height="8" rx="2"/><rect x="57" y="62" width="4" height="6" rx="2"/></g></svg>'; }
  var FLEET='<svg viewBox="0 0 900 150" class="fleet" role="img" aria-label="Operación simulada en vivo: camiones en la mina, tren con carbón hacia el puerto y buque en cargue">'+
    '<rect x="0" y="0" width="900" height="150" fill="#F7F7F8"/>'+
    '<ellipse cx="135" cy="78" rx="118" ry="56" fill="#D4D4D8"/><ellipse cx="135" cy="80" rx="92" ry="42" fill="#A1A1AA"/><ellipse cx="135" cy="82" rx="64" ry="28" fill="#52525B"/><ellipse cx="135" cy="84" rx="34" ry="14" fill="#27272A"/>'+
    '<path id="FPATH" d="M50,80 a85,40 0 1,0 170,0 a85,40 0 1,0 -170,0" fill="none" stroke="#fff" stroke-width="3" stroke-dasharray="6 6" opacity=".8"/>'+
    '<g class="trucks"></g>'+
    '<path d="M262,112 l24,-26 l24,26 z" fill="#0A0A0A"/><text x="286" y="132" text-anchor="middle" class="fl">Acopio</text>'+
    '<line x1="300" y1="104" x2="770" y2="104" stroke="#8A8A92" stroke-width="3"/><line x1="300" y1="110" x2="770" y2="110" stroke="#8A8A92" stroke-width="3"/>'+
    '<line x1="300" y1="107" x2="770" y2="107" stroke="#8A8A92" stroke-width="10" stroke-dasharray="2 10" opacity=".55"/>'+
    '<g class="train"><rect x="0" y="88" width="34" height="16" rx="3" fill="#C00000"/><rect x="24" y="82" width="10" height="8" fill="#C00000"/>'+
    [1,2,3,4,5].map(function(k){ return '<rect x="'+(-k*30)+'" y="90" width="26" height="14" rx="2" fill="#3F3F46"/><path d="M'+(-k*30+2)+',90 q11,-8 22,0 z" fill="#0A0A0A"/>'; }).join('')+'</g>'+
    '<rect x="770" y="112" width="130" height="38" fill="#B9C7D3"/><path d="M790,112 h96 l-10,16 h-78 z" fill="#0A0A0A"/><rect x="812" y="98" width="20" height="14" fill="#E4E4E7"/>'+
    '<path class="coal" d="M840,112 q12,-10 24,0 z" fill="#27272A"/><line x1="776" y1="60" x2="776" y2="112" stroke="#52525B" stroke-width="4"/><line x1="776" y1="62" x2="842" y2="86" stroke="#52525B" stroke-width="4"/>'+
    '<text x="135" y="20" text-anchor="middle" class="fl">Mina · frentes 1 y 2</text><text x="535" y="132" text-anchor="middle" class="fl">Línea férrea hacia el puerto</text><text x="835" y="50" text-anchor="middle" class="fl">Puerto</text>'+
    '<text x="890" y="20" text-anchor="end" class="fc">Carbón movido en el turno: <tspan class="ft">61.240</tspan> t</text></svg>';
  // Indicadores de EJEMPLO por prueba de concepto (no son cifras del programa de embajadores).
  // Plata = horas a la semana × 4,33 semanas × $38.500 la hora (salario con carga de ~$6,5 M / 168 h). Totales: 420 h, 32 procesos, ≈ $70 M al mes.
  var KPI=[[80,6,'13,3'],[90,7,'15,0'],[60,5,'10,0'],[70,5,'11,7'],[60,5,'10,0'],[60,4,'10,0']];
  function kpiHtml(k,cls,lab){ return '<div class="kpi'+(cls?' '+cls:'')+'"><span class="kx">'+(lab||'DATOS DE EJEMPLO')+'</span><span><b>'+k[0]+' h</b> a la semana</span><span><b>'+k[1]+'</b> procesos</span><span><b>$'+k[2]+' millones</b> al mes</span></div>'; }
  POC.forEach(function(p,i){
    var b=document.createElement('button'); b.type='button'; b.setAttribute('role','tab'); b.id='pt'+i; b.setAttribute('aria-controls','pp'+i); b.setAttribute('aria-selected',i===0?'true':'false'); b.textContent=(i+1)+'. '+p.t; tabs.appendChild(b);
    var d=document.createElement('div'); d.className='ppanel'; d.id='pp'+i; d.setAttribute('role','tabpanel'); d.setAttribute('aria-labelledby','pt'+i); if(i) d.hidden=true;
    var h='<div class="phead"><span>'+p.h+'</span><span class="pctl">'+
      '<button type="button" class="pbtn pp" aria-label="Pausar">❚❚ Pausa</button><button type="button" class="pbtn pr" aria-label="Repetir desde el inicio">↺ Repetir</button>'+
      '<span class="out"><i class="lv"></i>AGENTE TRABAJANDO · SIMULADO</span></span></div><div class="flow" role="list" aria-label="Circuito del agente" style="--nf:'+p.flow.length+'">';
    p.flow.forEach(function(f,k){ h+='<div class="fn'+(f.h?' fh':'')+'" role="listitem"><span class="fk">'+(k+1)+'</span><b>'+f.t+'</b><small>'+f.d+'</small></div>'; });
    h+='</div><div class="stage"><div class="agent"><div class="orbw">'+AV(i)+'</div><b class="an">'+p.agent+'</b><span class="ast">En espera</span><p class="say" aria-live="polite"></p></div>'+
      '<div class="ws">'+(p.fleet?FLEET:'')+'<div class="win"><div class="wbar"><i></i><i></i><i></i><span class="wapp"></span></div><div class="wbody"></div></div></div>'+
      '<div class="cons"><div class="ch">REGISTRO DEL AGENTE</div><ol></ol></div></div>'+
      '<div class="exec"><span class="lab">RESUMEN EJECUTIVO DEL AGENTE</span><ul>'+p.ex.map(function(x){ return '<li>'+x+'</li>'; }).join('')+'</ul></div><p class="ba">'+p.ba+' (simulado)</p>'+(KPI[i]?kpiHtml(KPI[i]):'');
    d.innerHTML=h; pans.appendChild(d);
    RUN.push(makeRun(p,d));
    b.addEventListener('click',function(){ tabs.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-selected','false')}); pans.querySelectorAll('.ppanel').forEach(function(x){x.hidden=true}); b.setAttribute('aria-selected','true'); d.hidden=false;
      RUN.forEach(function(r){ r.stop(); }); curPoc=i; RUN[i].play(); });
  });
  function makeRun(p,d){
    var ol=d.querySelector('.cons ol'), say=d.querySelector('.say'), ast=d.querySelector('.ast'), ag=d.querySelector('.agent'), wapp=d.querySelector('.wapp'), wb=d.querySelector('.wbody'),
        lis=[].slice.call(d.querySelectorAll('.exec li')), fns=[].slice.call(d.querySelectorAll('.fn')), bp=d.querySelector('.pp'), br=d.querySelector('.pr'),
        hk=p.flow.findIndex(function(f){return f.h;}), Q=[], qi=0, el=0, t0=0, tm=null, paused=false, running=false, inst=false, ms=0, tb=new Date(), sec=0;
    function now(){ sec+=6+Math.floor(Math.random()*18); return new Date(tb.getTime()+sec*1000); }
    function at(f,dt){ if(inst) f(); else Q.push({t:ms,f:f}); ms+=(dt||0); }
    function q(s){ return wb.querySelector(s); }
    function node(k,state){ fns.forEach(function(f,j){ f.classList.remove('on','wait'); f.classList.toggle('done',j<k); }); if(fns[k]) fns[k].classList.add(state||'on'); }
    function log(m,cls){ at(function(){ var li=document.createElement('li'); if(cls) li.className=cls; li.innerHTML='<time>'+clock(now())+'</time>'+m; ol.appendChild(li); while(ol.children.length>11) ol.removeChild(ol.firstChild); }); }
    function speak(t,st){ at(function(){ say.textContent=t; ast.textContent=st||'Trabajando'; ag.classList.remove('wait'); say.classList.remove('in'); void say.offsetWidth; say.classList.add('in'); }); }
    function screen(app,html){ at(function(){ wapp.textContent=app; wb.innerHTML=html; wb.classList.remove('in'); void wb.offsetWidth; wb.classList.add('in'); },500); }
    function type(sel,text,cps){ var step=Math.max(1,Math.round((cps||45)/20));
      at(function(){ ag.classList.add('talk'); ast.textContent='Escribiendo'; });
      for(var k=0;k<text.length;k+=step){ (function(k){ at(function(){ var e=q(sel); if(e) e.textContent=text.slice(0,k+step); },50); })(k); }
      at(function(){ ag.classList.remove('talk'); ast.textContent='Trabajando'; },250); }
    function chip(sel,txt,cls){ at(function(){ var e=q(sel); if(e){ var c=document.createElement('span'); c.className='chip '+(cls||''); c.innerHTML=txt; e.appendChild(c); } },550); }
    function W(w){
      if(w.k==='mail'){ var chat=!!w.chat;
        screen(w.app,'<div class="mail'+(chat?' chat':'')+'"><div class="mh">'+(w.from?'<span>De: <b>'+w.from+'</b></span>':'')+(w.to?'<span>Para: <b>'+w.to+'</b></span>':'')+(w.sub?'<b class="msub">'+w.sub+'</b>':'')+'</div>'+
          '<p class="mbody'+(w.out?' typing':'')+'">'+(w.out?'':w.body)+'</p><div class="matt"></div><div class="mrep"'+(w.reply?'':' hidden')+'><span class="mrl">'+(w.rl||'Respuesta del agente')+'</span><p class="mrt"></p></div><div class="mst"></div></div>');
        if(w.out) type('.mbody',w.body,60); else at(function(){},Math.min(3200,900+w.body.length*18));
        (w.att||[]).forEach(function(a){ chip('.matt','📎 '+a,'att'); });
        if(w.reply){ at(function(){},500); type('.mrt',w.reply,55); }
        if(w.st) chip('.mst',w.st,'wait');
      }
      if(w.k==='doc'){
        screen(w.app,'<div class="doc"><b class="dt">'+w.title+'</b><ol class="dl">'+w.lines.map(function(l){return '<li>'+l+'</li>';}).join('')+'</ol><i class="scan"></i><div class="chips"></div></div>');
        at(function(){ ast.textContent='Leyendo'; });
        w.lines.forEach(function(l,k){ at(function(){ var li=q('.dl').children[k], sc=q('.scan'); li.classList.add('read'); if((w.hl||[]).indexOf(k)>=0) li.classList.add('hl'); if(sc){ sc.style.top=(li.offsetTop)+'px'; sc.style.height=li.offsetHeight+'px'; } },(w.hl||[]).indexOf(k)>=0?1200:700); });
        at(function(){ var sc=q('.scan'); if(sc) sc.style.opacity=0; });
        (w.chips||[]).forEach(function(c){ chip('.chips',c,'ok'); });
      }
      if(w.k==='cards'){
        screen(w.app,'<div class="cards2">'+w.items.map(function(c){ return '<div class="c2"><span class="cch">'+c.ch+'</span><b class="cwho">'+c.who+'</b><p class="ctx"></p><div class="cmk"></div></div>'; }).join('')+'</div>');
        w.items.forEach(function(c,k){ at(function(){ wb.querySelectorAll('.c2')[k].classList.add('act'); }); type('.c2:nth-child('+(k+1)+') .ctx',c.txt,90); at(function(){ wb.querySelectorAll('.c2')[k].classList.remove('act'); }); });
      }
      if(w.k==='marks'){ w.items.forEach(function(m,k){ chip('.c2:nth-child('+(k+1)+') .cmk',m[0],m[1]||'ok'); }); }
      if(w.k==='feed'){
        screen(w.app,'<ul class="feed"></ul><div class="fkpi"></div>');
        at(function(){ ast.textContent='Leyendo'; });
        w.items.forEach(function(it,k){
          at(function(){ var li=document.createElement('li'); li.innerHTML='<span class="fs">'+it.src+'</span><span class="fx">'+it.txt+'</span><span class="tag pend">clasificando…</span>'; q('.feed').appendChild(li); },800);
          at(function(){ var t=q('.feed').children[k].querySelector('.tag'); t.className='tag '+it.c; t.textContent=it.tag; },350);
        });
        if(w.alert!=null) at(function(){ q('.feed').children[w.alert].classList.add('alert'); },900);
        if(w.kpi) at(function(){ q('.fkpi').innerHTML=w.kpi; },1200);
      }
      if(w.k==='bars'){
        var mx=Math.max.apply(null,w.bars.map(function(b){return b[1];}));
        screen(w.app,'<b class="bt">'+w.title+'</b><div class="bars2">'+w.bars.map(function(b,k){ return '<div class="b2'+((w.hi||[]).indexOf(k)>=0?' hi':'')+'"><span>'+b[0]+'</span><i style="--w:'+(b[1]/mx*100)+'%"></i><em>'+(b[2]||b[1])+'</em></div>'; }).join('')+'</div><p class="bnote"></p>');
        at(function(){ q('.bars2').classList.add('go'); },1600);
        if(w.note) type('.bnote',w.note,70);
      }
      if(w.k==='tiles'){
        screen(w.app,'<div class="tiles">'+w.items.map(function(t){ return '<div class="tl '+(t[2]||'')+'"><b>'+t[0]+'</b><span>'+t[1]+'</span></div>'; }).join('')+'</div>');
        w.items.forEach(function(t,k){ at(function(){ wb.querySelectorAll('.tl')[k].classList.add('in'); },550); });
      }
      if(w.k==='commit'){
        screen(w.app,'<ul class="cmt">'+w.items.map(function(c){ return '<li class="'+c[3]+'"><i></i><span>'+c[0]+'</span><em>'+c[1]+'</em><b>'+c[2]+'</b></li>'; }).join('')+'</ul>');
        w.items.forEach(function(c,k){ at(function(){ wb.querySelectorAll('.cmt li')[k].classList.add('in'); },650); });
      }
      if(w.k==='report'){
        screen(w.app,'<div class="doc rep"><b class="dt">'+w.title+'</b><ul class="rl">'+w.lines.map(function(){return '<li></li>';}).join('')+'</ul><div class="chips"></div></div>');
        w.lines.forEach(function(l,k){ type('.rl li:nth-child('+(k+1)+')',l,80); });
        if(w.st) chip('.chips',w.st,'wait');
      }
    }
    function script(){
      ms=0; tb=new Date(); sec=0; ol.innerHTML=''; say.textContent=''; node(-1); ag.classList.remove('wait','talk');
      lis.forEach(function(l){ l.className=inst?'':'pend'; });
      at(function(){},300);
      p.steps.forEach(function(s){
        if(s.n!=null) at(function(){ node(s.n); });
        if(s.say) speak(s.say);
        if(s.log) [].concat(s.log).forEach(function(m){ log(m, /^✓/.test(m)?'ok':(/^⚠/.test(m)?'warn':'')); });
        if(s.w) [].concat(s.w).forEach(W);
        at(function(){}, s.wait==null?1400:s.wait);
      });
      at(function(){ node(hk,'wait'); ag.classList.add('wait'); ast.textContent='Esperando tu firma'; say.textContent=p.end; });
      log(p.endlog||'Listo · espera la firma de una persona','end');
      lis.forEach(function(l){ at(function(){ l.className=''; },900); });
    }
    function setBtn(){ bp.textContent=paused?'▶ Seguir':'❚❚ Pausa'; bp.setAttribute('aria-label',paused?'Seguir':'Pausar'); bp.disabled=!running; d.classList.toggle('paused',paused); }
    // Cola de pasos con reloj propio: pausar congela el reloj y seguir lo retoma donde iba.
    function pump(){ clearTimeout(tm); if(qi>=Q.length){ running=false; setBtn(); return; } if(paused) return;
      var wait=Math.max(0,Q[qi].t-el); t0=Date.now();
      tm=setTimeout(function(){ el=Q[qi].t; var f=Q[qi].f; qi++; f(); pump(); },wait); }
    function pause(){ if(!running||paused) return; paused=true; clearTimeout(tm); el+=Date.now()-t0; setBtn(); }
    function resume(){ if(!paused) return; paused=false; setBtn(); pump(); }
    function stop(){ clearTimeout(tm); Q=[]; qi=0; el=0; running=false; paused=false; setBtn(); }
    function final(){ stop(); inst=true; script(); inst=false; }
    function play(){ stop(); if(reduce){ final(); return; } script(); running=true; setBtn(); pump(); }
    bp.addEventListener('click',function(){ paused?resume():pause(); });
    br.addEventListener('click',function(){ play(); });
    if(p.fleet) fleet(d);
    final();
    return {play:play,stop:stop,toggle:function(){ paused?resume():pause(); }};
  }
  function fleet(d){
    var svg=d.querySelector('.fleet'), path=svg.querySelector('#FPATH'), tg=svg.querySelector('.trucks'), train=svg.querySelector('.train'), ft=svg.querySelector('.ft'), coal=svg.querySelector('.coal');
    path.removeAttribute('id'); var L=path.getTotalLength?path.getTotalLength():0, T=[], tons=61240, last=0, ph=0;
    for(var k=0;k<5;k++){ var g=document.createElementNS('http://www.w3.org/2000/svg','g'); g.innerHTML='<rect x="-9" y="-6" width="14" height="11" rx="2" fill="#0A0A0A"/><rect x="4" y="-5" width="7" height="9" rx="1.5" fill="#E5A800"/><circle cx="-5" cy="6" r="2.4" fill="#3F3F46"/><circle cx="7" cy="6" r="2.4" fill="#3F3F46"/>'; tg.appendChild(g); T.push(g); }
    function draw(){ if(L){ T.forEach(function(g,k){ var pt=path.getPointAtLength(((ph*60+k*L/5)%L)), pt2=path.getPointAtLength(((ph*60+k*L/5+2)%L)); var a=Math.atan2(pt2.y-pt.y,pt2.x-pt.x)*180/Math.PI; g.setAttribute('transform','translate('+pt.x+','+pt.y+') rotate('+a+')'); }); }
      var x=300+((ph*55)%560); train.setAttribute('transform','translate('+x+',0)'); train.style.opacity=(x>840||x<318)?0:1;
      coal.setAttribute('transform','translate(0,'+(-((ph*2)%6))+')'); ft.textContent=Math.round(tons).toLocaleString('es-CO'); }
    function loop(t){ var dt=last?Math.min(0.1,(t-last)/1000):0; last=t;
      if(!d.hidden && pocVisible && !d.classList.contains('paused')){ ph+=dt; tons+=dt*38; draw(); }
      requestAnimationFrame(loop); }
    draw(); if(!reduce) requestAnimationFrame(loop);
  }
  document.addEventListener('keydown',function(e){ if((e.key==='p'||e.key==='P') && pocVisible && !e.ctrlKey && !e.metaKey && !e.altKey){ RUN[curPoc].toggle(); } });
  (function(){ var sec=pans.closest('.slide');
    if(!('IntersectionObserver' in window)){ pocVisible=true; return; }
    new IntersectionObserver(function(es){ es.forEach(function(e){ var was=pocVisible; pocVisible=e.isIntersecting; if(pocVisible && !was) RUN[curPoc].play(); }); },{threshold:.35}).observe(sec);
  })();
