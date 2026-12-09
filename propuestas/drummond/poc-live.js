  // Pruebas de concepto "en vivo": el agente se conecta a sus fuentes, procesa fila por fila y entrega el resumen.
  // Con "reducir movimiento" se muestra el resultado final completo, sin animación.
  var tabs=document.getElementById('poctabs'), pans=document.getElementById('pocpanels'), RUN=[], pocVisible=false, curPoc=0;
  function txt(h){ var t=document.createElement('div'); t.innerHTML=h; return t.textContent; }
  function clock(d){ return ('0'+d.getHours()).slice(-2)+':'+('0'+d.getMinutes()).slice(-2)+':'+('0'+d.getSeconds()).slice(-2); }
  POC.forEach(function(p,i){
    var b=document.createElement('button'); b.type='button'; b.setAttribute('role','tab'); b.id='pt'+i; b.setAttribute('aria-controls','pp'+i); b.setAttribute('aria-selected',i===0?'true':'false'); b.textContent=(i+1)+'. '+p.t; tabs.appendChild(b);
    var d=document.createElement('div'); d.className='ppanel'; d.id='pp'+i; d.setAttribute('role','tabpanel'); d.setAttribute('aria-labelledby','pt'+i); if(i) d.hidden=true;
    var n=p.rows.length, last=p.th.length-1;
    var h='<div class="phead"><span>'+p.h+'</span><span class="out"><i class="lv"></i>AGENTE TRABAJANDO · SIMULADO</span></div>'+
      '<div class="lgrid"><div class="lmain"><div class="lprog"><span class="lst">Conectando fuentes</span><div class="lbar"><i></i></div><span class="lpc">0 de '+n+'</span></div>'+
      '<div class="scroll"><table class="tbl live" style="min-width:680px"><thead><tr>';
    p.th.forEach(function(x){ h+='<th>'+x+'</th>'; }); h+='</tr></thead><tbody>';
    p.rows.forEach(function(r){ h+='<tr>'+r.map(function(c,j){ return '<td>'+(j===last?'<span class="stc" data-v="'+encodeURIComponent(c)+'">'+c+'</span>':c)+'</td>'; }).join('')+'</tr>'; });
    h+='</tbody></table></div></div><div class="cons"><div class="ch">REGISTRO DEL AGENTE</div><ol></ol></div></div>'+
      '<div class="exec"><span class="lab">RESUMEN EJECUTIVO DEL AGENTE</span><ul>'+p.ex.map(function(x){ return '<li>'+x+'</li>'; }).join('')+'</ul></div><p class="ba">'+p.ba+' (simulado)</p>';
    d.innerHTML=h; pans.appendChild(d);
    RUN.push(makeRun(p,d));
    b.addEventListener('click',function(){ tabs.querySelectorAll('button').forEach(function(x){x.setAttribute('aria-selected','false')}); pans.querySelectorAll('.ppanel').forEach(function(x){x.hidden=true}); b.setAttribute('aria-selected','true'); d.hidden=false;
      RUN.forEach(function(r){ r.stop(); }); curPoc=i; RUN[i].play(); });
  });
  function makeRun(p,d){
    var rows=[].slice.call(d.querySelectorAll('tbody tr')), lis=[].slice.call(d.querySelectorAll('.exec li')), ol=d.querySelector('.cons ol'),
        lst=d.querySelector('.lst'), bar=d.querySelector('.lbar i'), lpc=d.querySelector('.lpc'), timers=[], n=rows.length, srcs=p.src||['Fuentes de Drummond'];
    function log(m,cls,t){ var li=document.createElement('li'); if(cls) li.className=cls; li.innerHTML='<time>'+clock(t)+'</time>'+m; ol.appendChild(li); while(ol.children.length>9) ol.removeChild(ol.firstChild); }
    function prog(k,label){ bar.style.width=(k/n*100)+'%'; lpc.textContent=k+' de '+n; if(label) lst.textContent=label; }
    function final(){ ol.innerHTML=''; var t=new Date(); srcs.forEach(function(s){ log('Conectado a '+s,'',t); });
      rows.forEach(function(r){ r.className='done'; log('✓ '+txt(r.cells[0].innerHTML)+' · '+txt(r.querySelector('.stc').getAttribute('data-v')?decodeURIComponent(r.querySelector('.stc').getAttribute('data-v')):''),'ok',t); });
      lis.forEach(function(l){ l.className=''; }); log('Resumen listo · espera la aprobación de una persona','end',t); prog(n,'Listo · espera aprobación'); }
    function stop(){ timers.forEach(clearTimeout); timers=[]; }
    function at(ms,f){ timers.push(setTimeout(f,ms)); }
    function play(){
      stop(); if(reduce){ final(); return; }
      var t0=new Date(), sec=0; function now(){ sec+=7+Math.floor(Math.random()*20); return new Date(t0.getTime()+sec*1000); }
      ol.innerHTML=''; rows.forEach(function(r){ r.className='pend'; var s=r.querySelector('.stc'); s.innerHTML='<span class="dots">en cola</span>'; });
      lis.forEach(function(l){ l.className='pend'; }); prog(0,'Conectando fuentes');
      var ms=300;
      srcs.forEach(function(s){ at(ms,function(){ log('Conectado a '+s,'',now()); }); ms+=450; });
      rows.forEach(function(r,k){
        at(ms,function(){ r.className='work'; r.querySelector('.stc').innerHTML='<span class="dots">procesando</span>'; prog(k,'Procesando: '+txt(r.cells[0].innerHTML)); log('Leyendo · '+txt(r.cells[0].innerHTML),'',now()); });
        ms+=1100;
        at(ms,function(){ var s=r.querySelector('.stc'), v=decodeURIComponent(s.getAttribute('data-v')); r.className='done'; s.innerHTML=v; prog(k+1); log('✓ '+txt(r.cells[0].innerHTML)+' · '+txt(v),'ok',now()); });
        ms+=350;
      });
      at(ms,function(){ lst.textContent='Redactando el resumen ejecutivo'; log('Redactando el resumen ejecutivo','',now()); }); ms+=500;
      lis.forEach(function(l){ at(ms,function(){ l.className=''; }); ms+=700; });
      at(ms,function(){ lst.textContent='Listo · espera aprobación'; log('Resumen listo · espera la aprobación de una persona','end',now()); });
      at(ms+9000,function(){ if(pocVisible && !d.hidden) play(); });
    }
    final();
    return {play:play,stop:stop};
  }
  (function(){ var sec=pans.closest('.slide');
    if(!('IntersectionObserver' in window)){ pocVisible=true; return; }
    new IntersectionObserver(function(es){ es.forEach(function(e){ var was=pocVisible; pocVisible=e.isIntersecting; if(pocVisible && !was) RUN[curPoc].play(); }); },{threshold:.35}).observe(sec);
  })();
