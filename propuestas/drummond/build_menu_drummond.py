# Construye menu-demo-drummond.html (agenda que se proyecta al cliente) desde src-menu-drummond.html
import base64, pathlib
here = pathlib.Path(__file__).parent; root = here.parent.parent
b64 = lambda p: 'data:image/png;base64,' + base64.b64encode(p.read_bytes()).decode()
s = (here/'src-menu-drummond.html').read_text()
s = s.replace('{{GLOBITO}}', b64(root/'marca/iam-globito.png')).replace('{{DRUMMOND}}', b64(here/'logo-drummond-dark.png'))
assert '{{' not in s
(here/'menu-demo-drummond.html').write_text(s)
print('ok', len(s))
