"""List every LingStation project that can be rendered: renders/_jobs.txt, one `name<TAB>path` per line."""
import json
import os

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def fwd(p):
    return p.replace(os.sep, '/')


jobs = []
pdir = os.path.join(root, 'projects')
for name in sorted(os.listdir(pdir)):
    d = os.path.join(pdir, name)
    if not os.path.isdir(d):
        continue
    for c in [name + '.json', 'project.json', 'project_v2.json']:
        p = os.path.join(d, c)
        if os.path.isfile(p):
            try:
                doc = json.load(open(p, encoding='utf8'))
            except Exception:
                continue
            n_notes = sum(len(k.get('midi_notes', [])) for t in doc.get('tracks', []) for k in t.get('clips', []))
            n_audio = sum(1 for t in doc.get('tracks', []) for k in t.get('clips', []) if k.get('audio_path'))
            if n_notes + n_audio > 0:
                jobs.append((name, fwd(p)))
            break
anthem = os.path.join(root, 'assets', 'templates', 'Anthem of Ling Country', 'project.json')
if os.path.isfile(anthem):
    jobs.append(('Anthem of Ling Country', fwd(anthem)))
os.makedirs(os.path.join(root, 'renders'), exist_ok=True)
with open(os.path.join(root, 'renders', '_jobs.txt'), 'w', encoding='utf8', newline='\n') as f:
    for n, p in jobs:
        f.write(n + '\t' + p + '\n')
print(len(jobs), 'projects')
for n, p in jobs:
    print(' ', n)
