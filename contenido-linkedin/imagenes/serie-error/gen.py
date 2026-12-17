E=[
("Ya compramos licencias de ChatGPT para todos.","Comprar licencias no es tener un proyecto de IA."),
("Ahora vamos a comprar Claude. Y Gemini.","3 herramientas sin inventario no es estrategia. Es desorden."),
("Que eso lo lidere tecnología.","La IA la lidera el dueño del proceso. Tecnología entra después."),
("Ya estamos usando IA.","¿Cuántas horas ahorran? Si no lo mides, solo lo estás probando."),
("Que cada quien use la IA que quiera.","Sin gobernanza, tu información sale por la puerta de atrás."),
("Primero hay que tener la gobernanza lista. Después implementamos la IA.","¿Gobernar qué, si todavía no sabes qué estás midiendo?"),
("Ya hicimos un curso de IA.","Un curso no cambia un proceso. Un proceso rediseñado sí."),
("No tenemos tiempo para medir.","Si no mides antes, nunca vas a poder demostrar el ahorro."),
]
T=open('tpl.html').read()
for i,(a,b) in enumerate(E,1):
    open(f'error-{i:02d}.html','w').write(T.replace('{N}',f'{i:02d}').replace('{A}',a).replace('{B}',b))
