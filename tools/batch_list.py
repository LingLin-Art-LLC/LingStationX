"""List the FL Studio projects and MIDI files to batch-import, with a short unique name for each.

usage: python tools/batch_list.py out.txt [--min-midi-bytes 1500] [--max-bytes 60000000]
Writes "source path<TAB>Short Name" lines: projects first (newest first), then MIDI files, never the Backup / autosave copies,
never the same content twice, never anything under LingStationXProjects.
"""
import hashlib, os, re, sys

# where to look: $BATCH_ROOTS (os.pathsep-separated), else ~/Music
ROOTS = [r for r in os.environ.get('BATCH_ROOTS', '').split(os.pathsep) if r] or [os.path.join(os.path.expanduser('~'), 'Music')]
args = sys.argv[1:]
out = args[0]
min_midi = int(args[args.index('--min-midi-bytes') + 1]) if '--min-midi-bytes' in args else 1500
max_bytes = int(args[args.index('--max-bytes') + 1]) if '--max-bytes' in args else 60_000_000


def is_backup(p):
    pl = p.lower().replace(chr(92), '/')
    return '/backup/' in pl or '(autosaved at' in pl or '(overwritten at' in pl


files = []
for r in ROOTS:
    if not os.path.isdir(r):
        continue
    for d, ds, fs in os.walk(r):
        ds[:] = [x for x in ds if x != 'LingStationXProjects']
        for f in fs:
            if f.lower().endswith(('.flp', '.mid', '.midi')):
                p = os.path.join(d, f)
                if not is_backup(p):
                    files.append(p)
seen = set()
rows = []
for p in files:
    try:
        sz = os.path.getsize(p)
    except OSError:
        continue
    is_flp = p.lower().endswith('.flp')
    if sz > max_bytes or (not is_flp and sz < min_midi):
        continue
    try:
        h = hashlib.md5(open(p, 'rb').read()).hexdigest()
    except OSError:
        continue
    if h in seen:
        continue
    seen.add(h)
    rows.append((0 if is_flp else 1, -os.path.getmtime(p), p))
rows.sort()

GENERIC = {'untitled', 'new', 'pattern', 'melody', 'song', 'track', 'midi', 'loop', 'drums', 'bass', 'lead', 'chords', 'piano', 'test'}


def short(p):
    stem = os.path.splitext(os.path.basename(p))[0]
    stem = re.sub(r'\(.*?\)', '', stem)
    stem = re.sub(r'[_\-]+', ' ', stem)
    stem = re.sub(r'\s+\d+$', '', stem).strip()
    if not stem or stem.lower() in GENERIC:
        parent = os.path.basename(os.path.dirname(p))
        stem = re.sub(r'[_\-]+', ' ', parent).strip() or stem or 'Song'
    words = stem.split()
    name = ' '.join(words)
    if len(name) > 16 and len(words) > 1:
        name = ' '.join(words[:2])
    if len(name) > 16:
        name = words[0]
    name = re.sub(r'[/:*?"<>|]', '', name.replace(chr(92), ''))[:20].strip() or 'Song'
    return name


used = {}
lines = []
for _, _, p in rows:
    n = short(p)
    k = n.lower()
    used[k] = used.get(k, 0) + 1
    if used[k] > 1:
        n = f'{n} {used[k]}'
    lines.append(f'{p.replace(chr(92), "/")}\t{n}')
open(out, 'w', encoding='utf-8').write('\n'.join(lines))
print(len(lines), 'files:', sum(1 for r in rows if r[0] == 0), 'projects,', sum(1 for r in rows if r[0] == 1), 'midi')
