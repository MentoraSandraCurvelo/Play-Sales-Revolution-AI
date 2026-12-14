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
  var POC=[
   {t:'Brief y editorial',agent:'Agente de brief',h:'DEL BRIEF AL EQUIPO CORRECTO, COMPLETO Y CON TRAZABILIDAD · fin del ping pong de aprobaciones',
    ba:'Antes: el brief va y vuelve entre la línea y varios equipos hasta que está completo · Con el agente: completo, enrutado y con textos base en una sola vuelta',
    flow:[{t:'Recibe',d:'El brief del formulario'},{t:'Valida',d:'Que tenga todo lo necesario'},{t:'Enruta',d:'A cada equipo con su tarea'},{t:'Redacta',d:'Textos base de la campaña'},{t:'Aprueba Editorial',d:'Una persona firma los textos',h:1}],
    steps:[
     {n:0,say:'Llegó un brief desde el formulario. Lo leo completo antes de que nadie lo toque.',log:'Brief recibido · formulario interno',
      w:{k:'mail',app:'Formulario de brief · Comunicaciones',from:'Línea de eventos (ejemplo)',to:'Agente de brief',sub:'Brief: campaña de la media maratón',body:'Necesitamos correo a afiliados, piezas para redes y un comunicado de prensa para anunciar las inscripciones de la media maratón. Público: empresarios y sus equipos.',att:['Brief media maratón.pdf','Datos del evento.xlsx']}},
     {n:1,say:'Reviso que el brief tenga lo que cada equipo necesita. Si falta algo, lo pido una sola vez, no cuatro.',log:['Validando 7 campos del brief','⚠ Faltan 2 campos: fecha de salida y aprobador de la línea'],
      w:{k:'doc',app:'Revisión del brief',title:'Campos obligatorios del brief',lines:['Objetivo de la comunicación','Público y segmento','Canales: correo, redes, prensa','Fecha de salida','Mensajes clave y datos del evento','Aprobador de la línea solicitante','Piezas requeridas por formato'],hl:[3,5],chips:['5 de 7 completos','Falta fecha de salida','Falta aprobador']}},
     {n:2,say:'Con el brief completo, reparto el trabajo: cada equipo recibe solo su parte y su fecha.',log:'Enrutado a 4 equipos',
      w:{k:'commit',app:'Enrutamiento del brief',items:[['Editorial','Textos base y tono','Hoy','g'],['Diseño y publicidad','5 piezas sencillas','Mañana','y'],['Mercadeo relacional','Correo segmentado','Jueves','y'],['Mercadeo digital','Parrilla de redes','Jueves','y'],['Prensa','Comunicado','Viernes','r']]}},
     {n:3,say:'Escribo los textos base para que todos los equipos partan del mismo mensaje.',log:'Redactando textos base',
      w:{k:'cards',app:'Textos base de la campaña',items:[
       {ch:'Asunto del correo',who:'Mercadeo relacional',txt:'Tu equipo corre con la Cámara: inscripciones abiertas.'},
       {ch:'Titular de la pieza',who:'Diseño y publicidad',txt:'La media maratón de los empresarios de Bogotá.'},
       {ch:'Copy corto',who:'Mercadeo digital',txt:'Inscribe a tu equipo y corre por una ciudad que emprende.'},
       {ch:'Llamado a la acción',who:'Todos los canales',txt:'Inscríbete antes de la fecha de cierre en el portal de la Cámara.'}]}},
     {n:4,say:'Dejo todo en la bandeja de Editorial con el registro de quién pidió qué y cuándo.',log:'Enviado a aprobación · Editorial',
      w:{k:'tiles',app:'Resumen del brief',items:[['1','vuelta para completar el brief','g'],['4','equipos con su tarea y fecha','g'],['2','campos pedidos a la línea','y'],['100%','trazabilidad de quién aprobó','g']]}}
    ],
    end:'El brief está completo y repartido. Editorial aprueba los textos.',endlog:'Listo · espera la aprobación de Editorial',
    ex:['El brief se completa en una sola vuelta con la línea que lo pidió.','Cada equipo recibe su tarea con fecha y el mismo mensaje base.','Cada aprobación queda registrada: quién, qué y cuándo.']},
   {t:'Piezas con manual de marca',agent:'Agente de piezas',h:'PIEZAS SENCILLAS DENTRO DEL MANUAL DE MARCA · el diseñador ajusta y aprueba',
    ba:'Antes: cada pieza sencilla se diseña desde cero · Con el agente: el diseñador recibe las propuestas dentro del manual y solo ajusta',
    flow:[{t:'Lee',d:'El brief aprobado y los textos base'},{t:'Aplica',d:'El manual de marca de la Cámara'},{t:'Propone',d:'Una pieza por formato'},{t:'Revisa',d:'Logo, color, tipografía y márgenes'},{t:'Aprueba Diseño',d:'Una persona da el visto bueno',h:1}],
    steps:[
     {n:0,say:'Antes de proponer una sola pieza leo las reglas del manual de marca. Son mi límite.',log:['Leyendo · manual de marca (reglas cargadas)','✓ 5 reglas activas'],
      w:{k:'doc',app:'Manual de marca · reglas del agente',title:'Reglas que el agente no puede romper',lines:['Colores institucionales y contraste mínimo','Tipografías aprobadas y tamaños por formato','Uso del logo: zona de protección y versiones','Márgenes y retícula por formato','Tono: cercano, claro y sin tecnicismos'],hl:[2],chips:['Manual cargado','Logo protegido']}},
     {n:1,say:'Propongo una pieza por formato con los textos aprobados.',log:'Proponiendo 5 piezas',
      w:{k:'cards',app:'Estudio de piezas · 5 formatos',items:[
       {ch:'Instagram · 1080 x 1350',who:'Post de anuncio',txt:'Foto de corredores, titular arriba, logo abajo a la derecha, botón de inscripción.'},
       {ch:'Historia · 1080 x 1920',who:'Cuenta regresiva',txt:'Número grande de días, fondo institucional, enlace al portal.'},
       {ch:'Banner web · 1200 x 400',who:'Portal de la Cámara',txt:'Titular a la izquierda, imagen a la derecha, llamado a la acción.'},
       {ch:'Cabezote de correo · 600 x 200',who:'Mercadeo relacional',txt:'Titular corto y fecha de cierre visible.'},
       {ch:'LinkedIn · 1200 x 627',who:'Página de la Cámara',txt:'Mensaje para empresas: inscribe a tu equipo.'}]}},
     {n:2,say:'Reviso cada pieza contra el manual. Si algo se sale, lo corrijo antes de que lo vea el diseñador.',log:['✓ Colores y tipografías','⚠ Banner web: logo dentro de la zona de protección, corregido'],
      w:{k:'marks',items:[['✓ Lista'],['✓ Lista'],['Ajustada · logo','warn'],['✓ Lista'],['✓ Lista']]}},
     {n:3,say:'Las piezas quedan en la bandeja de Diseño. Ninguna sale sin el visto bueno de una persona.',log:'Enviado a aprobación · Diseño y publicidad',
      w:{k:'tiles',app:'Resumen de piezas',items:[['5','propuestas dentro del manual','g'],['1','ajuste de marca corregido','r'],['0','piezas publicadas sin aprobación','g'],['1.250','piezas al mes hoy en el equipo','y']]}}
    ],
    end:'Las 5 piezas esperan el visto bueno de Diseño.',endlog:'Listo · espera la aprobación de Diseño',
    ex:['5 propuestas de piezas sencillas dentro del manual de marca.','El agente corrigió un uso del logo antes de llegar al diseñador.','Las campañas complejas siguen en manos del equipo y la agencia.']},
   {t:'Mercadeo relacional',agent:'Agente relacional',h:'DEL BRIEF AL ENVÍO SEGMENTADO · cada base recibe su versión, con datos autorizados',
    ba:'Antes: segmentar, redactar versiones y armar cada envío a mano · Con el agente: envío listo para aprobar el mismo día',
    flow:[{t:'Lee',d:'El brief y los textos base'},{t:'Segmenta',d:'Bases por público y canal'},{t:'Escribe',d:'Una versión por segmento'},{t:'Valida',d:'Autorización de datos y enlaces'},{t:'Aprueba Relacional',d:'Una persona programa el envío',h:1}],
    steps:[
     {n:0,say:'Tomo el brief aprobado y busco a quién le sirve este mensaje.',log:'Segmentando bases de ejemplo',
      w:{k:'bars',app:'Segmentación · bases de ejemplo',title:'Registros por segmento (simulado)',bars:[['Empleados de empresas afiliadas',6500,'6.500'],['Afiliados',4200,'4.200'],['Asistentes a eventos anteriores',3100,'3.100'],['Empresas de deporte y salud',1800,'1.800']],hi:[0],note:'Solo entran registros con autorización de tratamiento de datos vigente.'}},
     {n:1,say:'Escribo una versión por segmento y por canal: correo, mensaje de texto y WhatsApp.',log:'Redactando 4 versiones',
      w:{k:'cards',app:'Versiones por segmento',items:[
       {ch:'Correo · afiliados',who:'Gerentes de empresas afiliadas',txt:'Inscribe a tu equipo en la media maratón y suma a tu empresa a una ciudad que emprende.'},
       {ch:'SMS · asistentes',who:'Asistentes a eventos anteriores',txt:'Volvemos a correr. Inscripciones abiertas en el portal de la Cámara.'},
       {ch:'WhatsApp · deporte y salud',who:'Empresas del sector',txt:'Tu marca puede acompañar a miles de corredores. Te contamos cómo participar.'},
       {ch:'Correo · empleados',who:'Equipos de empresas afiliadas',txt:'Tu empresa te invita a correr. Inscríbete antes del cierre.'}]}},
     {n:2,say:'Antes de programar, valido autorizaciones, enlaces y que ningún dato esté desactualizado.',log:['✓ Enlaces verificados','⚠ 212 registros sin autorización vigente: excluidos'],
      w:{k:'marks',items:[['✓ Lista'],['✓ Lista'],['✓ Lista'],['Ajustada · enlace','warn']]}},
     {n:3,say:'El envío queda programado en borrador. Lo aprueba y lo dispara una persona del equipo.',log:'Envío en borrador · espera aprobación de Relacional',
      w:{k:'tiles',app:'Resumen del envío',items:[['4','segmentos','g'],['15.600','registros autorizados (ejemplo)','g'],['212','registros excluidos','r'],['1','envío en borrador','y']]}}
    ],
    end:'El envío está listo. Lo aprueba y lo programa Mercadeo relacional.',endlog:'Listo · espera la aprobación de Relacional',
    ex:['4 segmentos con su versión de mensaje y su canal.','212 registros sin autorización quedaron por fuera, como manda la ley de datos.','El equipo revisa y dispara; el agente no envía solo.']},
   {t:'Parrilla digital',agent:'Agente de parrilla',h:'LA PARRILLA DE REDES DE CADA CAMPAÑA EN MINUTOS · por red, día y hora',
    ba:'Antes: la parrilla de cada campaña se arma a mano para cada red · Con el agente: propuesta completa para ajustar y aprobar',
    flow:[{t:'Lee',d:'El brief y las piezas aprobadas'},{t:'Arma',d:'La parrilla por red y día'},{t:'Escribe',d:'Un copy por red'},{t:'Revisa',d:'Horarios y enlaces'},{t:'Aprueba Digital',d:'Una persona publica',h:1}],
    steps:[
     {n:0,say:'Con las piezas aprobadas armo la semana de la campaña en cada red.',log:'Armando parrilla de 5 días',
      w:{k:'commit',app:'Parrilla de la campaña · semana 1 (ejemplo)',items:[['Lunes · LinkedIn','Anuncio para empresas','8:00','g'],['Martes · Instagram','Carrusel de inscripción','12:00','g'],['Miércoles · X','Recordatorio con enlace','17:00','y'],['Jueves · Facebook','Video corto del recorrido','19:00','y'],['Viernes · Historias','Cuenta regresiva','7:00','g']]}},
     {n:1,say:'Escribo un copy por red. No es lo mismo LinkedIn que una historia de Instagram.',log:'Redactando 3 copies',
      w:{k:'cards',app:'Copies por red',items:[
       {ch:'LinkedIn',who:'Página de la Cámara',txt:'Las empresas que corren juntas crecen juntas. Inscribe a tu equipo en la media maratón.'},
       {ch:'Instagram',who:'Carrusel',txt:'Cinco razones para correr con la Cámara. La quinta es tu equipo.'},
       {ch:'X',who:'Recordatorio',txt:'Quedan pocos días para inscribirte. El enlace, aquí.'}]}},
     {n:2,say:'Dejo la parrilla en la bandeja de Mercadeo digital. Publica una persona.',log:'Parrilla enviada a aprobación · Mercadeo digital',
      w:{k:'tiles',app:'Resumen de la parrilla',items:[['5','publicaciones programadas','g'],['5','redes cubiertas','g'],['3','copies por red','g'],['0','publicaciones sin aprobación','g']]}}
    ],
    end:'La parrilla está lista. La aprueba y publica Mercadeo digital.',endlog:'Listo · espera la aprobación de Digital',
    ex:['Parrilla de la semana con red, día, hora y pieza.','Un copy distinto por red con el mismo mensaje base.','El equipo aprueba y publica.']},
   {t:'Comunicados de prensa',agent:'Agente de prensa',h:'DEL BRIEF AL COMUNICADO Y EL KIT DE PRENSA · para que una persona no cargue sola con todo',
    ba:'Antes: una persona redacta comunicados, arma listas y atiende eventos · Con el agente: borrador, lista de medios y kit listos para revisar',
    flow:[{t:'Lee',d:'El brief y los datos aprobados'},{t:'Redacta',d:'El comunicado en formato de prensa'},{t:'Verifica',d:'Cifras y citas aprobadas'},{t:'Prepara',d:'Lista de medios y kit'},{t:'Aprueba Prensa',d:'Una persona firma y envía',h:1}],
    steps:[
     {n:0,say:'Solo uso datos aprobados. Si una cifra o una cita no está en la fuente, no la escribo.',log:['Leyendo · datos aprobados del evento','✓ 4 datos y 1 cita autorizada'],
      w:{k:'doc',app:'Datos aprobados para el comunicado',title:'Fuente única del comunicado (ejemplo)',lines:['Fecha y lugar del evento','Cupos y categorías de la carrera','Fecha de cierre de inscripciones','Beneficio para empresas afiliadas','Cita autorizada del vocero de la Cámara'],hl:[4],chips:['Solo datos aprobados','1 cita autorizada']}},
     {n:1,say:'Redacto el comunicado con estructura de prensa: titular, entrada, datos y cita.',log:'Redactando borrador',
      w:{k:'report',app:'Comunicado de prensa · borrador',title:'La Cámara de Comercio de Bogotá abre inscripciones para su media maratón',lines:['Entrada: qué, cuándo y para quién, en dos líneas','Datos del evento tomados de la fuente aprobada','Cita del vocero, textual y sin cambios','Cierre: cómo inscribirse y contacto de prensa'],st:'Borrador para revisión'}},
     {n:2,say:'Preparo la lista de medios y el kit para que la persona de prensa llegue lista al evento.',log:'Lista de medios y kit preparados',
      w:{k:'commit',app:'Kit de prensa',items:[['Lista de medios','Económicos, deportivos y locales','24 contactos','g'],['Ficha del evento','Datos clave en una página','Lista','g'],['Preguntas probables','Con respuestas aprobadas','8','y'],['Envío del comunicado','Espera la firma de Prensa','Pendiente','r']]}}
    ],
    end:'El comunicado y el kit esperan la firma de Prensa.',endlog:'Listo · espera la aprobación de Prensa',
    ex:['Borrador del comunicado con estructura de prensa y solo datos aprobados.','El agente no inventa citas: usa solo la autorizada.','Lista de medios y kit listos para el evento.']}
  ];
  function SIM(){
    var FIJO=28300000, AREA=12000000, B={a:4,p:30,g:5,t:50}, st={a:4,p:30,g:5,t:50};
    function pe(n){ return '$'+Math.round(n).toLocaleString('es-CO'); }
    function $(i){ return document.getElementById(i); }
    function draw(){
      var v=st.a*AREA, tot=FIJO+v, ant=tot*st.t/100, ses=st.p*7;
      $('sA').textContent=st.a; $('sP').textContent=st.p; $('sG').textContent=st.g; $('sT').textContent=st.t+'%';
      $('lV').textContent='Variable · '+st.a+' equipos × $12.000.000'; $('vV').textContent=pe(v); $('vT').textContent=pe(tot);
      $('lAnt').textContent='Anticipo a la firma · '+st.t+'%'; $('vAnt').textContent=pe(ant);
      $('lSal').textContent='Saldo a los 45 días, con acta · '+(100-st.t)+'%'; $('vSal').textContent=pe(tot-ant);
      $('vPer').textContent=pe(tot/st.p); $('lSes').textContent='Por sesión individual · ≈'+ses.toLocaleString('es-CO')+' sesiones'; $('vSes').textContent=pe(tot/ses);
      $('lAg').textContent='Por agente · '+st.g+' agentes'; $('vAg').textContent=pe(tot/st.g);
      $('bF').style.width=(FIJO/tot*100)+'%'; $('bV').style.width=(v/tot*100)+'%';
      var av='';
      if(st.g>5) av='Cada agente adicional no cambia el precio: con '+st.g+' agentes, cada uno sale en '+pe(tot/st.g)+'.';
      else if(st.p>=st.a*10) av='Tope de personas para '+st.a+' equipos. Para sumar más personas, se abre otro equipo.';
      else if(st.a===6) av='Tope de la propuesta: 6 equipos.'; else if(st.a===3) av='Piso de la propuesta: 3 equipos.';
      else if(st.a>4) av='Por encima de los 4 equipos de Comunicaciones.'; else if(st.a<4) av='Con menos equipos baja solo el variable: el componente fijo se mantiene en $28.300.000.';
      $('sAv').textContent=av;
    }
    function cl(v,lo,hi){ return Math.min(hi,Math.max(lo,v)); }
    document.querySelectorAll('#simulador .ctl button').forEach(function(b){ b.addEventListener('click',function(){
      var k=b.getAttribute('data-k'), d=+b.getAttribute('data-d');
      if(k==='a'){ st.a=cl(st.a+d,3,6); st.p=cl(st.p,st.a*3,st.a*10); }
      if(k==='p'){ st.p=cl(st.p+d,st.a*3,st.a*10); }
      if(k==='g'){ st.g=cl(st.g+d,5,15); }
      if(k==='t'){ st.t=cl(st.t+d,30,60); }
      draw(); }); });
    $('sR').addEventListener('click',function(){ st={a:B.a,p:B.p,g:B.g,t:B.t}; draw(); });
    draw();
  }
