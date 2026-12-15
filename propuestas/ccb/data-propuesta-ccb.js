  // Propuesta IAM Intelligence™ · Comunicaciones CCB. Fuente del alcance: reunión con Andrés Téllez Luque, 10-dic-2026 (grabación).
  // Mapa de calor, tablero, macroprocesos y pruebas: hipótesis y datos SIMULADOS para validar en el diagnóstico.
  var P=[['DISEÑO Y PUBLICIDAD'],
    ['Recepción y depuración del brief (barrido editorial)',[4,4,3,2],'Agente 1 · Brief'],
    ['Piezas sencillas con el manual de marca',[4,4,3,3],'Agente 2 · Piezas'],
    ['Aprobaciones y versiones entre equipos',[4,3,3,3],'Agente 1 · Brief'],
    ['Campañas complejas, como renovación',[2,2,2,4],'Asistida · fase 2'],
    ['MERCADEO RELACIONAL'],
    ['Segmentación de bases por campaña',[4,4,3,4],'Agente 3 · Relacional'],
    ['Correos, SMS y WhatsApp dirigidos',[4,4,3,3],'Agente 3 · Relacional'],
    ['Reporte de envíos y resultados',[3,3,3,2],'Mentoría'],
    ['MERCADEO DIGITAL'],
    ['Parrilla de redes por campaña',[4,4,3,2],'Agente 4 · Parrilla'],
    ['Actualización de contenidos de portales',[2,3,3,2],'Mentoría'],
    ['Comentarios y menciones en redes',[3,3,2,3],'Mentoría'],
    ['PRENSA'],
    ['Comunicados de prensa desde el brief',[3,4,3,3],'Agente 5 · Prensa'],
    ['Lista de medios y kit de rueda de prensa',[3,3,2,2],'Agente 5 · Prensa'],
    ['Relación con periodistas y eventos',[2,2,2,3],'Asistida · fase 2']];
  var FR=[['Diseño y publicidad',72,+3.4],['Mercadeo relacional',76,+4.1],['Mercadeo digital',64,+2.2],['Prensa',58,+2.9]];
  var W=[['11 ene','Sem 1'],['18 ene','Sem 2'],['25 ene','Sem 3'],['1 feb','Sem 4'],['8 feb','Sem 5'],['15 feb','Sem 6'],['22 feb','Sem 7'],['1 mar','Sem 8'],['8 mar','Sem 9 · cierre'],['15 mar a 9 abr','Opcional']];
  var A=[
    ['Arranque y alineación','Sponsor y líderes de los 4 equipos',[[4,'Acta de inicio'],0,0,0,0,0,0,0,0,0]],
    ['Diagnóstico y línea base','1 sesión por persona · ≈30',[[3,'15 ses.'],[3,'15 ses.'],0,0,0,0,0,0,0,'g']],
    ['Mapeo del flujo del brief','Editorial, diseño, relacional, digital, prensa',[[2,'Levantamiento'],[3,'Flujo y aprobaciones'],[2,'Mapa de calor validado'],0,0,0,0,0,0,0]],
    ['Sesión grupal por equipo','4 sesiones',[0,[2,'Diseño · Relacional'],[2,'Digital · Prensa'],0,0,0,0,0,0,0]],
    ['Mentoría individual','Ilimitada en los 2 meses · ≈180 est.',[0,0,[3,'20 ses.'],[4,'30 ses.'],[4,'30 ses.'],[4,'30 ses.'],[4,'30 ses.'],[3,'25 ses.'],[2,'15 ses.'],'g']],
    ['Agentes en operación','Mínimo 5 · niveles N1 y N2',[0,0,[2,'Agente 1 Brief'],[3,'Agente 2 Piezas'],[3,'Agente 3 Relacional'],[3,'Agente 4 Parrilla'],[3,'Agente 5 Prensa'],[2,'Agentes nuevos'],[4,'5+ operando'],'g']],
    ['Gobernanza fase 1','Adopción y recuperación',[[2,'Política de uso'],[2,'Semáforo de datos'],[2,'Manual como regla'],0,[3,'Registro de agentes'],0,[3,'Acta de avance día 45'],0,[4,'Ruta fase 2'],0]],
    ['Sesiones con el sponsor','3 sesiones',[[4,'Arranque'],0,0,0,[2,'Seguimiento'],0,0,0,[4,'Cierre 12 mar'],0]],
    ['Medición IAE™','Semanal',[[1,'Línea base'],[1,'Línea base'],[1,'IAE'],[2,'IAE'],[2,'IAE'],[2,'IAE'],[3,'IAE'],[3,'IAE'],[4,'IAE final'],'g']]
  ];
  var MP=[['DISEÑO Y PUBLICIDAD'],['Recepción y depuración del brief','Editorial',6,5,14,74,+4],['Piezas sencillas con manual de marca','Diseño',8,5,22,71,+3],['Campañas complejas','Diseño y agencia',5,1,3,32,+1],
          ['MERCADEO RELACIONAL'],['Segmentación de bases','Relacional',5,4,12,78,+4],['Correos, SMS y WhatsApp','Relacional',7,5,16,73,+3],
          ['MERCADEO DIGITAL'],['Parrilla de redes por campaña','Digital',6,4,10,66,+2],['Contenidos de portales','Digital',4,2,3,48,+1],
          ['PRENSA'],['Comunicados de prensa','Prensa',5,4,8,62,+3],['Ruedas de prensa y medios','Prensa',4,1,2,41,+1]];
  function SIM(){
    var FIJO=28300000, AREA=12000000, B={a:4,p:30,g:5,t:50}, st={a:4,p:30,g:5,t:50};
    function base(a){ return 30+(a-4)*7; }
    function cap(a){ return base(a)+4; }
    var bump='';
    function pe(n){ return '$'+Math.round(n).toLocaleString('es-CO'); }
    function $(i){ return document.getElementById(i); }
    function draw(){
      var v=st.a*AREA, tot=FIJO+v, ant=tot*st.t/100, ses=st.p*7;
      $('sA').textContent=st.a; $('sP').textContent=st.p; $('sG').textContent=st.g; $('sT').textContent=st.t+'%';
      $('lV').textContent='Variable · '+st.a+' equipos × $12.000.000'; $('vV').textContent=pe(v); $('vT').textContent=pe(tot);
      $('lAnt').textContent='Anticipo a la firma · '+st.t+'%'; $('vAnt').textContent=pe(ant);
      $('lSal').textContent='Saldo a los 45 días, con acta · '+(100-st.t)+'%'; $('vSal').textContent=pe(tot-ant);
      $('vSes').textContent='≈ '+pe(Math.round(tot/ses/10000)*10000);

      $('bF').style.width=(FIJO/tot*100)+'%'; $('bV').style.width=(v/tot*100)+'%';
      var av='';
      if(st.g>5) av='Con '+st.g+' agentes el precio es el mismo: los agentes adicionales no cuestan más.';
      else if(bump) av=bump;
      else if(st.p>=cap(st.a) && st.a===6) av='Tope de la propuesta: '+cap(6)+' personas en 6 equipos.';
      else if(st.p>base(st.a)) av='Dentro de la tolerancia: hasta '+cap(st.a)+' personas por el mismo valor. Con la persona '+(cap(st.a)+1)+' se abre otro equipo.';
      else if(st.a===6) av='Tope de la propuesta: 6 equipos.'; else if(st.a===3) av='Piso de la propuesta: 3 equipos.';
      else if(st.a>4) av='Por encima de los 4 equipos de Comunicaciones.'; else if(st.a<4) av='Con menos equipos baja solo el variable: el componente fijo se mantiene en $28.300.000.';
      $('sAv').textContent=av;
    }
    function cl(v,lo,hi){ return Math.min(hi,Math.max(lo,v)); }
    document.querySelectorAll('#simulador .ctl button').forEach(function(b){ b.addEventListener('click',function(){
      var k=b.getAttribute('data-k'), d=+b.getAttribute('data-d');
      bump='';
      if(k==='a'){ st.a=cl(st.a+d,3,6); st.p=base(st.a); }
      if(k==='p'){ var np=st.p+d;
        if(np>cap(st.a) && st.a<6){ st.a++; bump='Con '+np+' personas se pasa la tolerancia de '+cap(st.a-1)+': se abre un equipo más, +$12.000.000.'; }
        st.p=cl(np,st.a*3,cap(st.a)); }
      if(k==='g'){ st.g=cl(st.g+d,5,15); }
      if(k==='t'){ st.t=cl(st.t+d,30,60); }
      draw(); }); });
    $('sR').addEventListener('click',function(){ bump=''; st={a:B.a,p:B.p,g:B.g,t:B.t}; draw(); });
    draw();
  }
