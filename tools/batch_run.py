"""Run tools/batch_import.ling over a list in small chunks, each in its own process, so one bad file cannot stop the run.

usage: python tools/batch_run.py files.txt [--out DIR] [--from N] [--chunk 20] [--skip-wav]
A chunk that dies is resumed after the file it died on; the dead files are listed in <out>/batch_failed.txt.
"""
import os, re, subprocess, sys, time

args = sys.argv[1:]
lst = args[0]
opt = lambda k, d: args[args.index(k) + 1] if k in args else d
out = opt('--out', os.path.join(os.path.expanduser('~'), 'LingStationXProjects'))
start = int(opt('--from', '0'))
chunk = int(opt('--chunk', '20'))
exe = os.environ.get('LING_BIN', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'ling', 'target', 'release', 'ling.exe'))
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
total = len(open(lst, encoding='utf-8').read().split('\n'))
os.makedirs(out, exist_ok=True)
log = open(os.path.join(out, 'batch.log'), 'a', encoding='utf-8')
failed = os.path.join(out, 'batch_failed.txt')
i = start
while i < total:
    cmd = [exe, 'run', '--interp', 'tools/batch_import.ling', '--list', lst, '--out', out, '--from', str(i), '--count', str(chunk)]
    if '--skip-wav' in args:
        cmd += ['--skip-wav', '1']
    p = subprocess.run(cmd, cwd=root, capture_output=True, text=True)
    text = p.stdout + p.stderr
    last = i - 1
    for m in re.finditer(r'^\[(\d+)\] (.*)$', text, re.M):
        log.write(m.group(0) + '\n')
        last = int(m.group(1))
    finished = '== finished' in text
    if not finished:
        bad = last + 1
        log.write(f'!! chunk from {i} stopped after {last}; skipping {bad}: {text.strip()[-300:]}\n')
        with open(failed, 'a', encoding='utf-8') as f:
            f.write(f'{bad}\n')
        i = bad + 1
    else:
        i = max(last + 1, i + 1)
    log.flush()
log.write('== all done\n')
log.flush()
