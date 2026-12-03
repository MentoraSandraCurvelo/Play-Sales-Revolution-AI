"""Arma propuesta-iam-intelligence-coquecol.html desde src-propuesta.html.
Inserta la diapositiva estándar de gobernanza (propuestas/gobernanza/slide_gobernanza.py)."""
import base64, re, sys
root = '/home/user/Play-Sales-Revolution-AI/'
sys.path.insert(0, root + 'propuestas/gobernanza'); import slide_gobernanza as GOB
s = open(root + 'propuestas/coquecol/src-propuesta.html').read()
# Diapositiva de gobernanza
a = s.index('<div class="bar"><h2>Plan de gobernanza de la IA')
a = s.rindex('<section', 0, a); b = s.index('</section>', a) + len('</section>')
new = ('<section class="slide reveal">\n  <div class="bar"><h2>Plan de gobernanza de la IA: primero adopción, después gobernanza</h2>'
       '<span class="tag"><img src="{{GLOBITO}}" alt="">IAM Intelligence™ · Coquecol 2026</span></div>\n'
       + GOB.body('⭕ Toda decisión con impacto financiero, legal o en personas la firma una persona. Los agentes trabajan con los datos de Grupo Coquecol y protegen los datos personales.')
       + '\n  <span class="pageno"></span>\n</section>')
s = s[:a] + new + s[b:]
s = s.replace('</style>', GOB.CSS + '</style>', 1)
g = 'data:image/png;base64,' + base64.b64encode(open(root + 'marca/iam-globito.png', 'rb').read()).decode()
c = 'data:image/png;base64,' + base64.b64encode(open(root + 'propuestas/coquecol/logo-coquecol.png', 'rb').read()).decode()
s = s.replace('{{GLOBITO}}', g).replace('{{COQ}}', c)
open(root + 'propuestas/coquecol/propuesta-iam-intelligence-coquecol.html', 'w').write(s)
print('ok')
