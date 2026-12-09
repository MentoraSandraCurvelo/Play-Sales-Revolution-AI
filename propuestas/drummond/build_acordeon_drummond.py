import base64, pathlib
here = pathlib.Path(__file__).resolve().parent; root = here.parent.parent
b64 = lambda p: 'data:image/png;base64,' + base64.b64encode(p.read_bytes()).decode()
s = (here/'src-acordeon-drummond.html').read_text(encoding='utf-8').replace('{{GLOBITO}}', b64(root/'marca/iam-globito.png'))
(here/'acordeon-drummond.html').write_text(s, encoding='utf-8'); print('ok', len(s))
