# IAM™ Intelligence · Drummond (reunión 10-dic-2026, 10:00 a. m.)

- Base instalada: IAM™ Ambassadors 2025 (8-abr a 2-oct-2025, 17 sesiones).
- Presentación: `iam-intelligence-drummond.html` (se arma con `python3 build_drummond.py` desde `main-drummond.html`, `data-drummond.js`, el formato de `grupo-recordar/src-reunion-recordar.html` y `gobernanza/slide_gobernanza.py`).
- Menú de la demo: `menu-demo-drummond.html`, generado con `python3 build_menu_drummond.py` desde `src-menu-drummond.html`.
  Se proyecta delante del cliente: solo agenda y contenido para Drummond, nada de instrucciones internas.
  Abre con la pregunta de gobernanza en grande (75% y 78%, Microsoft y LinkedIn WTI 2024).

### Notas internas de la reunión (no van en el menú)
- Abrir antes todos los links en pestañas, en orden. Cerrar notificaciones al compartir pantalla.
- Los tableros de Comfacesar tienen datos reales: se muestran en pantalla, no se envían a Drummond.
- No mencionar el pozo de gas de Drummond Energy 2027 ni el proceso judicial salvo que ellos lo saquen.
- Usar una sola cifra de Comfacesar: "cerca de 250 horas por semana". No abrir el reporte formal de cierre (187,8 h, otro cálculo).
- En la presentación, empezar las pruebas de concepto por la pestaña Comunicaciones (la de Margarita).
- 12 diapositivas: portada, apertura con gobernanza (78% BYOAI, 82% CIO, 48% juntas), pirámide de gobernanza, noticias 2026, resultados de embajadores, retos (hipótesis), 5 PoC simuladas (comunicaciones, asuntos públicos, sostenibilidad, seguridad industrial, comunidades), IAE en vivo, macroprocesos, caso Comfacesar, DIAL-3R, qué sigue.
- Cifras de embajadores: guion de la conferencia "Drummond Lo que yo digo.docx" (10 líderes, red 25.000 a 37.000, SSI 49 a 57, 40+ publicaciones, engagement 3,5%). El dashboard del proyecto trae otra medición (15 personas, red 23.495 a 29.527, SSI 42 a 51): confirmar con Sandra cuál usar.
- Fuentes de noticias: Portafolio, La Nota Económica, Cambio, La Silla Vacía, drummondltd.com (consultado dic-2026).

### Cambios del 9 de diciembre (tarde)
- Nueva diapositiva 3 "La ruta en dos fases": Fase 1 adopción y horas, principio de gobernanza al cierre de la Fase 1, Fase 2 hiperconectividad y gobernanza completa.
- Noticias (diapositiva 5) con innovación: drones BVLOS y nocturnos (agosto 2025, comunicado AgEagle), certificado CDO-U (drummondltd.com, 30-mar-2026), GlobalData 2025 (15% y 45%). Confirmado solo por buscador: la red de la sesión no abre esos sitios. Drummond no publica cifra de inversión en tecnología.
- Embajadores (diapositiva 6): línea base real del dashboard "Dashboard Drummond (Recuperado automáticamente).xlsx": 11 líderes, 25.072 (feb 2025) → 37.157 (cierre) → 45.888 seguidores hoy (revisión de perfiles del 9-dic-2026). Página de compañía: el dashboard 2025 dice 5.103 seguidores (columna CO PAGE · SEGUIDORES, objetivo 7.000), pero Drummond Ltd. tiene hoy 235.723 (revisión de LinkedIn del 9-dic-2026; Drummond Company, Inc. 25.866; Drummond Energy 22.882). La comparación no es creíble, así que se retiró el "9×" de la diapositiva 6 y se reemplazó por +20.816 seguidores nuevos de los líderes. Pendiente: confirmar de dónde salió el 5.103.
  Supuesto: la medición de 2025 contó seguidores (LinkedIn solo muestra "500+" en conexiones). Si fueron conexiones, el +83% no es comparable.
- Pruebas de concepto en vivo (poc-live.js): el agente se conecta a fuentes, procesa fila por fila, registro con hora y resumen al final; se repite mientras se ve. Nueva PoC de Operaciones: informe de turno y relevo.


## Ajuste del 9 de diciembre (noche): contactos frente a seguidores
- La charla de cierre en Canva ("Drummond Charla Embajadores de marca", página 9) presentó la red en **contactos**: de 25.000 a 37.000, +48% en 5 meses, SSI de 49 a 57. Habla de 10 líderes, pero los totales 25.072 y 37.157 del dashboard suman 11 personas (Carlos Olivo entró el 8 de marzo).
- Los 45.888 de hoy son **seguidores**. Para no mezclar métricas, la diapositiva 6 muestra +48% (contactos, cierre 2025) y 45.888 seguidores hoy por separado. Se retiró el +83%.
- La charla de cierre no trae la cifra de la página de compañía. El 5.103 del dashboard sigue sin fuente; no se usa.

## Ajuste del 9 de diciembre (noche, v10)
- Nueva diapositiva inicial `#tablero` (generada por `slide_tablero.py`): IA generativa frente a IA agéntica, 12 pasos con clic o flecha. Generativa: crea por instrucción, proyecto, Método CREA™ (Contexto, Rol, Entrega, Acción), configuración, asistida. Agéntica: sistema de trabajo, Claude como columna vertebral con 4 frentes (Claude Web, Chrome, Code, Escritorio), creación de agentes y circuito correo → documento → plantilla → comparación → Drive.
- Las 6 PoC ahora son escenas en vivo (`poc-live.js` + `data-drummond.js`): avatar, correos, documentos, respuestas que se escriben, flota de carbón en Operaciones. Botón Pausa/Seguir (tecla P) y Repetir. Todo rotulado SIMULADO.
- Pirámide de fases: se probaron colores y Sandra los descartó; queda en colores corporativos (rojo, negro, gris), sin descripciones y sin la frase "Como en la mina...". No volver a proponer colores en la pirámide.
- Agenda del menú: primer punto ahora es el tablero.
- Tablero: símbolo naranja de Claude (#D97757) en "Claude · la columna vertebral" y en los 4 frentes. Es un trazo propio en SVG que imita el destello, no el archivo oficial del logo.
- Nueva diapositiva `#ecosistema` (generada por `slide_ecosistema.py`, va después del tablero): 9 herramientas flotan sueltas (Perplexity, NotebookLM, Gemini, ChatGPT, Copilot, Gamma, Canva, Lovable, Apollo) y en 3 pasos Claude como columna vertebral las ordena por función (investigar, trabajo diario, crear, vender). Esquema ilustrativo: no son logos oficiales, solo nombres. "Lucía" = Lovable y las 9 herramientas, confirmadas por Sandra el 9 de diciembre.

## v14 (9 dic): indicadores de ejemplo por POC
- Debajo de cada una de las 6 POC va una franja "DATOS DE EJEMPLO" (horas a la semana, procesos, millones al mes) y abajo el TOTAL: 420 h, 32 procesos, $70 millones al mes.
- Reparto (Sandra pidió mantener totales): Comunicaciones 80 h/6/$13,3 M · Operaciones 90 h/7/$15,0 M · Asuntos públicos 60 h/5/$10,0 M · Sostenibilidad 70 h/5/$11,7 M · Seguridad 60 h/5/$10,0 M · Comunidades 60 h/4/$10,0 M.
- Fórmula: h/semana × 4,33 × $38.500 la hora (salario con carga ~$6,5 M / 168 h, aproximado). Se muestra al mes, nunca al año.
- Texto obligatorio: "Datos de ejemplo. Las cifras reales salen de la línea base del IAE™ en las primeras 2 semanas."

## Resultado de la reunión con Margarita Saade (dictado de Sandra, sin grabación)
- **Pregunta de apertura:** ¿qué están haciendo con IA? Respuesta: varias áreas ya usan IA, "pero no así como lo que me acabas de explicar".
- **Lo que más le resonó:** gobernanza y responsabilidad en el uso de la IA. Dijo que esto le puede generar valor.
- **Contexto:** cada área de Drummond es independiente en su presupuesto. Están en cierre de año.
- **Próximo paso que ella propuso:** reunión con los líderes que ya usan IA, donde Sandra presente esto mismo, alrededor del **22 de diciembre**, y seguir conversaciones en **enero**.
- **Precio:** Sandra le dibujó en el cuaderno rangos de referencia de otros clientes **sin nombrarlos**. Primera fase **$76 millones**, desagregada en costo fijo y costo variable con la misma estructura de la propuesta de Coquecol (sin nombrar al cliente). Segunda fase **$296 millones a 12 meses**, mensualizado. Margarita pidió ver el número para saber si estaba fuera de presupuesto; al verlo **no dijo que no**.
- **Lectura de Sandra:** le gustó, le impactó, la puerta está abierta.
- **Presentación para los líderes:** la misma deck (método, 6 POC con datos de ejemplo, gobernanza).
- **Recordatorio:** lunes 14 dic, 9:00 a. m. (Bogotá), en el calendario de Outlook, para escribirle antes del 22.
