# Preferencias de Sandra Curvelo (IAM™)

## Regla: todo lo visual pasa por "Claude Design"
Todo lo que salga visual (tableros, mesas, reportes, páginas, presentaciones, piezas para redes) pasa siempre por el estándar que Sandra llama "Claude Design", sin que lo tenga que pedir:
- Estilo terminal de Wall Street: fondo oscuro, cinta de cotizaciones animada, verde para lo que sube, rojo para lo que baja, ámbar para lo neutro.
- KPIs dinámicos: las cifras cuentan hacia arriba al cargar y llevan un indicador ▲ o ▼ frente a la meta.
- Gráficos en 3D (barras con cara frontal, lateral y superior) y tarjetas 3D que se inclinan con el mouse, con animaciones de entrada.
- Un avatar de Isaía que camina de un lado a otro y va diciendo los hallazgos clave en un globo de texto.
- Identidad IAM™: anillo ⭕ y rojo IAM como acento.
- Respetar a quien desactiva animaciones (prefers-reduced-motion) y no inventar cifras: todo sale de datos reales, con fecha de corte.
- Tipografía de contraste (aprobada por Sandra, siempre así): títulos grandes en serif blanco con la segunda frase en degradado rojo IAM → ámbar; etiquetas y cifras en letra monoespaciada en mayúsculas con espaciado amplio; texto de apoyo en gris claro con lo clave en blanco negrita. Fondo casi negro.
- Piezas para Instagram (carruseles, historias, frases): no todo en negro. Alternar fondos: casi negro, blanco, gris claro y beige. En fondo claro se mantiene la misma tipografía de contraste, con el título en serif casi negro, la segunda frase en degradado rojo IAM → ámbar y el texto de apoyo en gris oscuro con lo clave en negro negrita. Ninguna semana repite el mismo fondo en todas sus piezas.
- Portadas de carruseles: montaje en ElevenLabs con temas de IA (saliendo de un deportivo rojo sin marcas visibles, puente de una nave espacial, tablero o hologramas en 3D, ciudad del futuro), siempre con su misma cara y su mismo pelo.
- Fotos: usar fotos reales de Sandra de Dropbox ("/Fotos Profesionales" y "/2-Contenido/Mujer radiante", las de escenario con traje rojo). Evitar fotos donde aparezcan otras personas reconocibles sin su permiso.
- Montajes con IA (aprobados por Sandra): para cada pieza, además de sus fotos reales, crear montajes en ElevenLabs a partir de sus fotos de Dropbox, cambiando atuendo, pose y escenario (oficina ejecutiva de noche, sala tipo Wall Street, escenario, y escenarios futuristas: puente de una nave espacial, hologramas, ciudad del futuro), manteniendo su misma cara y su mismo pelo. Generarlos en formato vertical para Instagram y mostrarle cada montaje antes de usarlo: si la cara no es fiel, no se usa.
- Sin avatares hablando: Sandra probó los avatares de foto con voz (4 nov 2026) y no le gustaron (dientes raros, ritmo pausado, se ven ficticios). Sus videos son tomas reales grabadas por ella; los montajes con IA son solo imágenes fijas o clips cortos sin habla.
- Cuerpo en los montajes: Sandra es delgada de cadera y de piernas. En todo montaje de cuerpo entero o de rodillas para arriba, pedir explícitamente cadera y piernas delgadas.
- Recorte de Sandra en los videos (6 nov 2026): siempre con el modelo de video RVM (`estrategia/instagram/herramientas/rvm_comp.py`): cabello y bordes cuadro por cuadro, color de piel sin el reflejo de la pared, luz del fondo que envuelve la silueta, fondo con profundidad de campo, nitidez suave y grano parejo. Nunca el recorte rápido de baja resolución.
- Reels (6 nov 2026): ningún reel repite el fondo de otro. Cada uno lleva su propio escenario, idealmente animado y futurista (hologramas, paneles, luces), y una entrada innovadora, por ejemplo Sandra materializándose como holograma (`estrategia/instagram/herramientas/rvm_holo.py`). Si hay créditos en ElevenLabs, sumar un montaje nuevo de ella con pantalla holográfica.
- Encuadre de los reels (7 nov 2026): mostrar primero la versión más abierta (más lejana) y que Sandra decida si se acerca la cámara. No entregar de entrada un plano cerrado. El reel "Tu agente conectado" queda cerrado porque ella lo aprobó así.
- Sistema del feed (aprobado 24 nov 2026, plantilla en `estrategia/instagram/diseno-feed/`): lo fijo es la tipografía, la paleta, la franja del título siempre a la misma altura con la rayita roja, el ⭕ con su nombre arriba y la etiqueta de serie abajo; lo que cambia es el escenario, el encuadre, el gesto y el fondo (oscuro y claro en ajedrez según el orden de publicación). Títulos en 2 líneas. La cara de Sandra nunca se corta, ni en el reel ni en la cuadrícula del perfil.
- Títulos (24 nov 2026): enfocados en tips de Claude (serie "Tips de Claude"), siempre fieles a lo que muestra el video.
- Fotos sin repetir en el feed (2 dic 2026): antes de programar una pieza, cruzar su portada con las publicaciones ya subidas y con las programadas. Ninguna foto ni montaje se repite en portadas del feed, y dos piezas seguidas no usan fotos casi iguales.
- Antes de entregar, revisar el diseño completo una vez más contra esta lista.

## Regla: cada "Comenta [PALABRA]" lleva su guía y su respuesta automática
Siempre que una pieza pida comentar una palabra clave, antes de publicarla:
1. Crear la guía de esa palabra como página con el estilo de Sandra (por ejemplo, la guía de prompts para CLAUDE y LINKEDIN o la guía para vender con Claude para VENTA y VENTAS).
2. Agregar la palabra a `estrategia/instagram/automatizacion/responder_comentarios.py`, que cada hora responde en público y envía la guía por mensaje directo.
3. Recordarle a Sandra que comparta la guía con "cualquier persona con el enlace".

## Publicación
**PAUSA TOTAL (3 dic 2026):** Meta bloqueó la API de Instagram el 2 dic ("API access blocked", subcódigo 5258005). Sandra ordenó pausar todo mientras ella lo arregla: publicaciones, respuesta a comentarios y radar desactivados. Nada se reactiva sin su orden. Pendiente: portada del carrusel 5 tareas con blazer blanco (foto 4562), en una de las 2 composiciones nuevas (lateral o título arriba).
**Pausa levantada (29 nov 2026):** Sandra ordenó "Activamos todo otra vez". La pausa del 26 nov ya no aplica; las 11 piezas quedaron reprogramadas del 30 nov al 16 dic.
**Pausa levantada (23 nov 2026):** Sandra ordenó reactivar las publicaciones en Instagram. La pausa total del 11 nov ya no aplica. Cada pieza sigue necesitando su aprobación y Claude le avisa la fecha y la hora antes de programarla.
**Revisiones automáticas (23 nov 2026):** la respuesta a comentarios corre 1 vez al día (5:43 p. m.) y el radar de métricas cada 2 semanas (1 y 15 de cada mes, 9:13 a. m.). Nada de seguimiento por horas.
**Publicación automática por API (23 nov 2026):** terminó la prueba de alcance desde la app (67 de alcance contra 71 por API, sin diferencia). Todo se publica automático por la API; Sandra no sube nada desde la app.
**Ejemplos en los textos (23 nov 2026):** cuando un texto menciona una marca como ejemplo hipotético (por ejemplo, "el presidente de Alpina"), no es un cliente y puede salir tal cual.
Todo reel lleva portada propia (7 nov 2026): foto de Sandra del mismo video con el título en Claude Design. Se le muestran 2 opciones, ella escoge y la portada se publica con `cover_url`. Ningún reel sale con la portada automática de Instagram.
Sandra graba y aprueba el material; Claude decide la fecha y la hora de publicación de las piezas aprobadas, las programa y le avisa cada vez (4 nov 2026). Lo que no ha visto Sandra no se publica.

## Cada sesión en lo suyo (6 nov 2026)
Lo de Instagram se trabaja y se queda en la sesión de Instagram (Isaía); lo de LinkedIn se trabaja en la sesión de Demetri. Isaía no adapta piezas de Instagram para LinkedIn: si Demetri necesita algo, lo cambia en su sesión. Compartir datos que Demetri pida (por ejemplo, métricas) sí está bien.

## Idioma y tono
Español de Colombia, tuteo: a Sandra se le habla de tú, nunca de "usted", también en notas y mensajes entre agentes. Sin guiones para separar ideas. Números y signos en su formato. "Dinero", no "plata".

## Frecuencia y pauta en Instagram (aprobado 5 nov 2026)
- 5 publicaciones por semana: lunes reel 12:30 p. m., martes carrusel 6:30 p. m., miércoles reel 12:30 p. m., viernes carrusel 6:30 p. m., sábado reel 12:30 p. m. (hora Colombia). Referencia: Eduardo Vázquez publica 4.8 por semana.
- Sandra graba un día por semana todas las tomas de los reels de esa semana; Claude edita y hace los carruseles.
- Pauta: solo se promociona lo que en sus primeras 48 horas supera la mediana de alcance (411 reels, 238 carruseles) o llega a 20 compartidos. Claude avisa con los números y Sandra decide el presupuesto. Claude nunca paga ni promociona por su cuenta.

## Historias y comentarios (aprobado 5 nov 2026)
- Claude publica historias por la API: una después de cada publicación del feed (aviso "Nuevo reel" o "Nuevo carrusel") y una de detrás de cámaras los domingos, con fotos y videos reales de Sandra de Dropbox. Fondos alternados y difuminar a otras personas reconocibles.
- La API no permite stickers ni compartir la publicación con enlace; eso lo hace Sandra en la app si quiere.
- Claude no comenta en cuentas ajenas (la API no lo permite y Instagram lo castiga como spam).
- Comentarios sugeridos en cuentas ajenas: suspendidos (24 nov 2026). Sandra no ve resultado porque en esas cuentas siempre responde un bot. No se le vuelven a sugerir salvo que ella lo pida.

## Lineamientos de Denny, community manager (5 nov 2026)
Detalle en `estrategia/instagram/lineamientos-denny.md`. Resumen:
- Antes de cada grabación: guía de ropa y colores según el fondo. Si la ropa ya no combina, adaptar el fondo para que se vea elegante.
- Instagram 100% ejecutivo, directivo, elegante y exclusivo. TikTok orgánico, cercano y con otra edición. Cada toma sale en las dos versiones.
- 70% del contenido busca ventas y 30% alcance. Educar y crear la necesidad, no solo vender.
- Concepto futurista: escritorio oscuro y elegante, luces que se prenden con un gesto, hologramas que salen de la tablet. Indicar gestos y segundos por toma.
- Imágenes con acabado de diseño humano, no genérico de IA.
- Campañas de Meta para clientes potenciales (Valledupar y los otros países), no para visibilidad.

## Cifras de marca
De aquí en adelante (5 nov 2026): presencia en 8 países (Colombia, México, Perú, Argentina, Ecuador, Panamá, Costa Rica y Brasil). Las piezas ya hechas con "7 países" se dejan como están.

## Conferencias y casos que sí se nombran (9 nov 2026)
Drummond (caso de éxito, publicado en su web), la UDES / iTech 2025 (conferencia pública), Mujer Radiante (400 mujeres) y la conferencia de Jelou en Bogotá se pueden nombrar. Serie "recuerdos" de conferencias: se editan piezas nuevas desde el material en crudo; nunca se repite un video ya publicado en el feed (antes de programar, cruzar con el feed). En los textos de los recuerdos no se nombra el evento ni el año ("en el panel de la UDES"); se dice "en este panel…" (9 nov 2026).

## Comfacesar (actualizado 25 nov 2026)
En Instagram sí se puede nombrar a Comfacesar (autorizado por Sandra el 25 nov 2026). En LinkedIn sigue la regla de NO nombrarlo: allá es "una caja de compensación muy grande en Colombia". Excepción (27 nov 2026): el carrusel de cierre con Comfacesar publicado por Giovanni sí sale en LinkedIn tal cual, nombrándolo, porque es el caso de éxito. Programas: IAM™ Intelligence e IAM™ Ambassadors. Cifras de cierre (Sandra, 25 nov 2026): 255 horas por semana recuperadas, que son casi 1.100 horas al mes. La cifra en dinero a 12 meses está por confirmar con Sandra: no publicarla hasta que la confirme. Sus documentos, tableros y datos internos siguen siendo privados: no se muestran en pantalla.
