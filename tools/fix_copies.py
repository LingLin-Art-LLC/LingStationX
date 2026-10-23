"""The project copies in renders/<name>/<name>.json were saved by the current LingStation (latest format) from another folder, so the media they
refer to by a relative path (audio/, patches/, instruments/, soundfonts/) would not be found there. Make those paths absolute."""
import json
import os
import re

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
renders = os.path.join(root, 'renders')
jobs = [line.rstrip('\n').split('\t') for line in open(os.path.join(renders, '_jobs.txt'), encoding='utf8') if line.strip()]
fixed = 0
missing = 0


def absolutise(p, base):
    """a path relative to the project folder, else to the LingStation folder (instruments/...), made absolute with forward slashes"""
    global missing
    if not p:
        return p
    p = p.replace('\\', '/')
    if os.path.isabs(p) or re.match(r'^[A-Za-z]:/', p):
        return p
    for b in (base, root):
        q = os.path.normpath(os.path.join(b, p))
        if os.path.exists(q):
            return q.replace('\\', '/')
    missing += 1
    return p


for name, orig in jobs:
    copy = os.path.join(renders, name, name + '.json')
    if not os.path.isfile(copy):
        continue
    base = os.path.dirname(orig)
    doc = json.load(open(copy, encoding='utf8'))
    before = json.dumps(doc, sort_keys=True)
    for t in doc.get('tracks', []):
        if t.get('patch'):
            t['patch'] = absolutise(t['patch'], base)
        for key in ('clips', 'session'):
            for c in t.get(key, []):
                if c.get('audio_path'):
                    c['audio_path'] = absolutise(c['audio_path'], base)
        for fx in t.get('effects', []):
            if fx.get('source'):
                fx['source'] = absolutise(fx['source'], base)
    for fx in doc.get('master_effects', []):
        if fx.get('source'):
            fx['source'] = absolutise(fx['source'], base)
    if json.dumps(doc, sort_keys=True) != before:
        fixed += 1
        with open(copy, 'w', encoding='utf8', newline='\n') as f:
            json.dump(doc, f, indent=2, ensure_ascii=False)
print('copies updated:', fixed, ' paths not found:', missing)
