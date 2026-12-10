  // Datos de ejemplo para la reunión exploratoria con la CCB. Todo es simulado: empresas, personas, cifras y mensajes.
  var P=[['Marketing y comunicaciones',[4,4,3,3],'Prueba de concepto'],['Servicio al empresario y centro de contacto',[4,4,3,3],'Prueba de concepto'],['Registros públicos y renovación',[4,3,4,4],'Prueba de concepto'],['Afiliados',[3,4,3,2],'Mentoría'],['Formación empresarial',[3,3,3,2],'Mentoría'],['Fortalecimiento e internacionalización',[3,3,2,2],'Mentoría'],['Estudios e investigaciones',[2,3,4,2],'Mentoría'],['Arbitraje y conciliación',[2,3,3,4],'Fase 2'],['Gestión humana, finanzas y compras',[3,3,3,3],'Fase 2'],['Tecnología',[2,3,3,3],'Transversal'],['Presidencia y dirección',[1,2,2,2],'Transversal']];
  var FR=[['Marketing',74,+3.6],['Servicio',68,+4.2],['Registros',57,+2.1],['Afiliados',61,+2.4],['Formación',55,+1.8],['Fortalecimiento',49,+1.2],['Estudios',63,+2.0],['Arbitraje',38,+0.7],['Gestión humana',46,+1.1],['Tecnología',66,+1.9],['Dirección',52,+1.0]];
  var POC=[
   {t:'Campañas de renovación',agent:'Agente de campañas',h:'DE UNA BASE A MILES DE MENSAJES PERSONALES · cada empresario recibe su mensaje, en su canal',
    ba:'Antes: 3 a 4 días por campaña entre segmentar, redactar versiones y aprobar · Con el agente: campaña lista en 1 hora más la revisión de Marketing',
    flow:[{t:'Recibe',d:'El brief de la campaña aprobado por Marketing'},{t:'Lee',d:'Reglas de la campaña y fechas oficiales'},{t:'Segmenta',d:'Base de empresarios por tipo y canal'},{t:'Escribe',d:'Un mensaje por segmento y canal'},{t:'Revisa',d:'Datos, tono y manual de marca'},{t:'Aprueba Marketing',d:'Nada sale sin la firma del equipo',h:1}],
    steps:[
     {n:0,say:'Llegó el brief de la campaña de renovación. Primero leo qué quiere lograr Marketing y con qué fechas.',log:'Brief recibido · Equipo de Marketing',
      w:{k:'mail',app:'Correo · Marketing CCB',from:'Coordinación de Mercadeo',to:'Agente de campañas',sub:'Brief: campaña de renovación anticipada',body:'Necesitamos la campaña de renovación anticipada para micro, pyme, establecimientos y emprendedores nuevos. Correo, WhatsApp y LinkedIn. Tono cercano y beneficio claro.',att:['Brief campaña renovación.pdf','Base de ejemplo.xlsx']}},
     {n:1,say:'Leo las reglas: fechas, beneficios y lo que no se puede prometer. Así ningún mensaje se inventa un dato.',log:['Leyendo · Brief de campaña','✓ Reglas confirmadas: fecha límite, beneficios y canales'],
      w:{k:'doc',app:'Documento · Brief de campaña',title:'Reglas de la campaña (ejemplo)',lines:['Objetivo: renovación anticipada en el primer trimestre','Fecha límite oficial: la que publique la CCB para el año','Beneficio: acceso a programas y servicios de fortalecimiento','No prometer descuentos que no estén aprobados','Firma: Coordinación de Mercadeo'],hl:[1,3],chips:['Fecha oficial','Sin promesas no aprobadas','Firma de Mercadeo']}},
     {n:2,say:'Ahora segmento la base de ejemplo. Cada tipo de empresario necesita un mensaje distinto.',log:'Segmentando 12.400 registros de ejemplo',
      w:{k:'bars',app:'Segmentación · base de ejemplo',title:'Empresarios por segmento (simulado)',bars:[['Micro',7200,'7.200'],['Pyme',2300,'2.300'],['Establecimiento',1900,'1.900'],['Emprendedor nuevo',1000,'1.000']],hi:[0],note:'El 58% es micro: el mensaje principal va en WhatsApp y en lenguaje sencillo.'}},
     {n:3,say:'Escribo los mensajes. Mismo objetivo, pero cada empresario lo lee en su idioma y en su canal.',log:'Redactando 6 versiones',
      w:{k:'cards',app:'Estudio de contenidos · 6 versiones',items:[
       {ch:'WhatsApp · micro',who:'Tienda de barrio, Kennedy',txt:'Hola, Marta. Renueva tu matrícula antes de la fecha y tu negocio sigue visible para clientes y bancos. Te dejamos el paso a paso.'},
       {ch:'Correo · pyme',who:'Gerente de una pyme de alimentos',txt:'Renovar a tiempo mantiene su empresa habilitada para contratar y acceder a los programas de fortalecimiento de la Cámara.'},
       {ch:'LinkedIn · pyme',who:'Publicación de la página',txt:'Las empresas que renuevan a tiempo llegan primero a los programas de la Cámara. ¿Ya tienes tu fecha?'},
       {ch:'WhatsApp · establecimiento',who:'Restaurante en Chapinero',txt:'Tu establecimiento también se renueva. Hazlo en línea en pocos minutos y evita contratiempos.'},
       {ch:'Correo · emprendedor',who:'Empresa creada este año',txt:'Felicitaciones por tu primer año. Así renuevas por primera vez y estos son los programas que te esperan.'},
       {ch:'Guion · video 20 s',who:'Redes de la CCB',txt:'Tu empresa en regla, tu negocio visible. Renueva a tiempo con la Cámara.'}]}},
     {n:4,say:'Reviso como editor: fechas oficiales, cero promesas no aprobadas y el manual de marca de la Cámara.',log:['✓ Fechas: todas citan la fecha oficial','✓ Sin descuentos no aprobados','⚠ Versión LinkedIn: se ajusta el llamado a la acción'],
      w:{k:'marks',items:[['✓ Lista'],['✓ Lista'],['Ajustada','warn'],['✓ Lista'],['✓ Lista'],['✓ Lista']]}},
     {n:5,say:'Dejo la campaña lista en la bandeja de Mercadeo con el resumen. La envía una persona.',log:'Campaña enviada a aprobación · Coordinación de Mercadeo',
      w:{k:'tiles',app:'Resumen de la campaña',items:[['4','segmentos','g'],['6','versiones por canal','g'],['12.400','registros de ejemplo','y'],['1','ajuste pedido por el agente','r']]}}
    ],
    end:'La campaña está lista. La firma Mercadeo antes de salir.',endlog:'Listo · espera la aprobación de Mercadeo',
    ex:['4 segmentos y 6 versiones listas para aprobar, cada una con su canal.','El agente detectó y corrigió un llamado a la acción que no cumplía el manual.','Ningún mensaje promete beneficios que no estén aprobados por la CCB.']},
   {t:'Escucha social y embajadores',agent:'Agente de reputación',h:'LO QUE SE DICE DE LA CCB, LEÍDO Y CLASIFICADO · y piezas listas para los voceros',
    ba:'Antes: revisión manual de menciones una vez por semana · Con el agente: lectura continua y alerta en minutos',
    flow:[{t:'Escucha',d:'Menciones en redes y prensa'},{t:'Clasifica',d:'Tema y tono de cada mención'},{t:'Alerta',d:'Lo que necesita respuesta hoy'},{t:'Redacta',d:'Respuesta y piezas para voceros'},{t:'Aprueba Comunicaciones',d:'Nada se publica sin firma',h:1}],
    steps:[
     {n:0,say:'Estoy leyendo lo que se dice de la Cámara en redes y medios desde esta mañana.',log:'Escucha activa · redes y prensa',
      w:{k:'feed',app:'Escucha social · últimas 24 horas (simulado)',items:[
       {src:'LinkedIn',txt:'Excelente el taller de IA para pymes, salí con 3 ideas para mi negocio',tag:'Positivo',c:'pos'},
       {src:'X',txt:'¿Alguien sabe hasta cuándo es la renovación este año?',tag:'Pregunta',c:'neu'},
       {src:'Prensa',txt:'Crece la creación de empresas en Bogotá y la región',tag:'Positivo',c:'pos'},
       {src:'Instagram',txt:'Llevo dos días intentando el trámite en línea y no me deja pagar',tag:'Negativo',c:'neg'},
       {src:'LinkedIn',txt:'Gran rueda de negocios, ya cerramos dos clientes nuevos',tag:'Positivo',c:'pos'}],alert:3,
       kpi:'Tono del día: <b class="pos">80% positivo</b> · <b class="neg">1 caso</b> requiere respuesta hoy'}},
     {n:2,say:'Una empresaria no logra pagar en línea. Esto no puede esperar a la reunión del lunes: lo marco como prioridad.',log:['⚠ Alerta: falla reportada en el pago en línea','Caso enviado a Servicio con prioridad alta']},
     {n:3,say:'Redacto la respuesta para la empresaria y tres piezas para los voceros de la Cámara en LinkedIn.',log:'Redactando respuesta y piezas para embajadores',
      w:{k:'cards',app:'Respuesta y contenidos para embajadores',items:[
       {ch:'Respuesta · Instagram',who:'Cuenta oficial de la CCB',txt:'Hola, lamentamos la dificultad. Te escribimos por mensaje directo para resolverlo hoy mismo con un asesor.'},
       {ch:'LinkedIn · vocero',who:'Head of Marketing',txt:'Esta semana 3 de cada 4 menciones sobre la Cámara hablaron de crecimiento. Detrás hay miles de empresarios que no se rinden.'},
       {ch:'LinkedIn · embajador',who:'Asesora de formación',txt:'Lo que más me preguntaron en el taller de IA: por dónde empiezo. Les dejo los 3 primeros pasos.'}]}},
     {n:4,say:'Todo queda en la bandeja de Comunicaciones. Las publica una persona, con su voz.',log:'Enviado a aprobación · Comunicaciones'}
    ],
    end:'La respuesta y las piezas esperan la firma de Comunicaciones.',endlog:'Listo · espera la aprobación de Comunicaciones',
    ex:['5 menciones leídas y clasificadas por tema y tono en minutos.','1 caso de servicio detectado y enviado con prioridad antes de que escale.','3 piezas listas para los embajadores de marca de la Cámara en LinkedIn.']},
   {t:'Orientación al empresario',agent:'Agente de servicios',h:'CADA EMPRESARIO CON SU RUTA · el agente entiende, recomienda y pasa el caso caliente a un asesor',
    ba:'Antes: el empresario navega solo o espera un asesor para preguntas básicas · Con el agente: ruta recomendada en minutos y el asesor llega con el caso preparado',
    flow:[{t:'Escucha',d:'La pregunta del empresario'},{t:'Consulta',d:'El portafolio de servicios de la Cámara'},{t:'Recomienda',d:'Una ruta con 3 pasos'},{t:'Prioriza',d:'Casos con intención alta'},{t:'Asesor',d:'Una persona toma el caso',h:1}],
    steps:[
     {n:0,say:'Un empresario escribe por el chat. Primero entiendo qué necesita de verdad.',log:'Conversación nueva · canal web',
      w:{k:'mail',chat:1,app:'Chat de servicio · canal web (simulado)',body:'Hola, tengo una empresa de muebles en Bogotá con 12 empleados y quiero empezar a vender en Estados Unidos. ¿Qué me ofrece la Cámara?',reply:'Hola, Julián. Con gusto. Para recomendarte bien: ¿ya tienes registro de exportador y alguna venta fuera del país?',rl:'Agente de servicios'}},
     {n:1,say:'Consulto el portafolio de la Cámara y cruzo su perfil: pyme, manufactura, primera exportación.',log:['Leyendo · portafolio de servicios (ejemplo)','✓ Perfil: pyme de manufactura, sin exportaciones previas'],
      w:{k:'doc',app:'Portafolio de servicios · ejemplo',title:'Servicios que aplican al perfil',lines:['Formación: curso de introducción a la exportación','Fortalecimiento: diagnóstico empresarial','Internacionalización: ruta de primera exportación','Eventos: rueda de negocios internacional','Afiliación: beneficios para empresas afiliadas'],hl:[0,2,3],chips:['3 servicios recomendados','Ruta en 3 pasos']}},
     {n:2,say:'Le propongo una ruta clara en tres pasos y le dejo agendada la cita con un asesor.',log:'Ruta enviada al empresario',
      w:{k:'commit',app:'Ruta recomendada · Julián, muebles',items:[['Curso de introducción a la exportación','Formación','Esta semana','g'],['Ruta de primera exportación','Internacionalización','Enero','y'],['Rueda de negocios internacional','Eventos','Próxima edición','y'],['Cita con asesor','Fortalecimiento','Jueves 10:00','r']]}},
     {n:3,say:'Este caso tiene intención alta. Se lo paso al asesor con todo el contexto, para que no tenga que volver a preguntar.',log:['✓ Caso priorizado · intención alta','Resumen enviado al asesor de internacionalización'],
      w:{k:'report',app:'Ficha para el asesor',title:'Resumen del caso',lines:['Empresa: muebles, Bogotá, 12 empleados, sin exportaciones','Objetivo: vender en Estados Unidos','Ruta propuesta: curso, ruta de exportación, rueda de negocios','Siguiente paso: cita el jueves a las 10:00'],st:'Espera al asesor'}}
    ],
    end:'El caso está listo. Lo toma un asesor de la Cámara.',endlog:'Listo · espera al asesor',
    ex:['El empresario recibe una ruta de 3 pasos en minutos, no una lista de enlaces.','El asesor recibe la ficha completa y llega a la cita con el caso preparado.','Marketing ve qué servicios piden los empresarios y en qué segmento.']}
  ];
