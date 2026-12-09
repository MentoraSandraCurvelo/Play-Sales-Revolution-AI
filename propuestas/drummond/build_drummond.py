"""Arma la presentación IAM™ Intelligence para Drummond.
Toma el formato (estilos, navegación y scripts) de grupo-recordar/src-reunion-recordar.html,
pone el contenido de main-drummond.html, los datos de data-drummond.js y la diapositiva estándar de gobernanza,
y embebe el globito IAM™. Salida: iam-intelligence-drummond.html"""
import base64, os, re, sys
here = os.path.dirname(os.path.abspath(__file__))
root = os.path.dirname(here)
sys.path.insert(0, os.path.join(root, 'gobernanza'))
import slide_gobernanza as GOB

tpl = open(os.path.join(root, 'grupo-recordar', 'src-reunion-recordar.html'), encoding='utf-8').read()
main = open(os.path.join(here, 'main-drummond.html'), encoding='utf-8').read()
data = open(os.path.join(here, 'data-drummond.js'), encoding='utf-8').read()

head, rest = tpl.split('<main class="deck">', 1)
script = rest.split('</main>', 1)[1]
head = head.replace('<title>Grupo Recordar × IAM™ Intelligence</title>', '<title>Drummond × IAM™ Intelligence</title>')
head = re.sub(r'<meta name="description" content="[^"]*">',
              '<meta name="description" content="IAM™ Intelligence para Drummond: lo que construimos en Embajadores de Marca 2025, 4 pruebas de concepto, índice de actividad de IA en vivo y gobernanza.">', head)
head = head.replace('</style>', GOB.CSS + '</style>', 1)
head = head.replace('<b id="count">1 / 9</b>', '<b id="count">1 / 11</b>')

# Reemplaza los datos de las pruebas de concepto, el índice por área y los macroprocesos
script = re.sub(r'  var POC=\[.*?\n  \];\n', lambda m: '', script, count=1, flags=re.S)
script = re.sub(r'  var FR=\[.*?\];\n', lambda m: '', script, count=1)
script = re.sub(r'  var MP=\[.*?\]\];\n', lambda m: '', script, count=1, flags=re.S)
script = script.replace("  var tabs=document.getElementById('poctabs')", data + "  var tabs=document.getElementById('poctabs')", 1)
assert script.count('var POC=') == 1 and script.count('var FR=') == 1 and script.count('var MP=') == 1, 'datos mal reemplazados'

gob = GOB.body('⭕ En una operación minera, toda decisión de seguridad, ambiental, legal o con comunidades la firma una persona. Los agentes trabajan con fuentes de Drummond y citan cada dato.')
main = main.replace('{{GOBERNANZA}}', gob)

out = head + main + script
glob = 'data:image/png;base64,' + base64.b64encode(open(os.path.join(os.path.dirname(root), 'marca', 'iam-globito.png'), 'rb').read()).decode()
out = out.replace('{{GLOBITO}}', glob)
dr = 'data:image/png;base64,' + base64.b64encode(open(os.path.join(here, 'logo-drummond-dark.png'), 'rb').read()).decode()
out = out.replace('{{DRUMMOND}}', dr)
assert '{{' not in out, 'quedó un marcador sin reemplazar'
open(os.path.join(here, 'iam-intelligence-drummond.html'), 'w', encoding='utf-8').write(out)
print('ok', len(out))
