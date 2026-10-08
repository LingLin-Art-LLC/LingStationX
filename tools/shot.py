"""Test harness: run LingStationX under the interpreter and save a screenshot.

usage:  python tools/shot.py out.png [crop=x0,y0,x1,y1] -- <app args>
        e.g.  python tools/shot.py out.png -- --shot 30 --tab 3
Set LING_BIN to use a different ling executable (default: ../ling/target/debug/ling.exe).
Requires Pillow only when `crop=` is used.
"""
import sys, os, glob, subprocess, shutil, time

out = sys.argv[1]
i = 2
crop = None
if len(sys.argv) > 2 and sys.argv[2].startswith('crop='):
    crop = [int(v) for v in sys.argv[2][5:].split(',')]
    i = 3
assert sys.argv[i] == '--', "put app args after --"
args = sys.argv[i + 1:]
root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
unique = 's%d_%d' % (os.getpid(), int(time.time() * 1000) % 1000000)  # per-run name: safe with concurrent runs
ling = os.environ.get('LING_BIN', os.path.join(root, '..', 'ling', 'target', 'debug', 'ling.exe'))
r = subprocess.run([ling, 'run', '--interp', 'ling/main.ling'] + args + ['--name', unique], cwd=root, capture_output=True, text=True, timeout=300)
txt = (r.stdout + r.stderr).strip()
if txt:
    print(txt[-2000:])
shots = sorted(glob.glob(os.path.join(root, 'screenshots', '*_%s_*.png' % unique)))
if not shots:
    print('NO SCREENSHOT')
    sys.exit(1)
shot_path = shots[-1]
if crop:
    from PIL import Image
    Image.open(shot_path).crop(crop).save(out)
else:
    shutil.copy(shot_path, out)
os.remove(shot_path)
print('saved', out)
