"""Generates the Ling Growl presets: instruments/Growl/*.ling and ling-daw's growl_presets.txt.

Selectors are stored as index/(n-1), lane points 0..1, matrix cells as (amount+4)/8 (see dsp/growl.rs).
Anything not listed keeps the instrument default, so each preset only names what it changes.
"""
import math
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENGINE_TXT = os.path.join(ROOT, '..', 'ling', 'crates', 'ling-daw', 'src', 'growl_presets.txt')

TABLES = ['saw', 'grwl', 'vox', 'mtl']
STACKS = ['uni', '5th', 'oct', 'min', 'maj']
WAVES = ['sin', 'tri', 'saw', 'sqr']
FTYPES = ['lp', 'bp', 'hp', 'ntc', 'vow']
SHAPERS = ['soft', 'fold', 'clip']
RATIOS = [0.5, 1, 1.5, 2, 3, 4, 5, 7]
LANE_LEN = [0.5, 1, 2, 4, 8, 16]
INTERP = ['stp', 'lin', 'crv']


def sel(v, names):
    return names.index(v) / (len(names) - 1)


def snap(x):
    return round(x * 16) / 16


def sines(n):
    return [snap(0.5 - 0.5 * math.cos(2 * math.pi * n * k / 16)) for k in range(16)]


def saw_up(n):
    return [snap((n * k / 16) % 1.0) for k in range(16)]


def saw_down(n):
    return [snap(1 - (n * k / 16) % 1.0) for k in range(16)]


def square(n):
    return [1.0 if (n * k / 16) % 1.0 < 0.5 else 0.0 for k in range(16)]


def decay():
    return [snap((math.exp(-4 * k / 15) - math.exp(-4)) / (1 - math.exp(-4))) for k in range(16)]


def ramp():
    return [k / 15 for k in range(16)]


def preset(name, core=None, lanes=None, routes=None):
    """core: param name -> value (0..1); lanes: {n: (points, beats, interp, loop, trig)};
    routes: list of (source, destination letter, amount -4..4)."""
    p = dict(core or {})
    for n, (pts, beats, interp, loop, trig) in (lanes or {}).items():
        p[f'l{n} len'] = LANE_LEN.index(beats) / 5
        p[f'l{n} int'] = sel(interp, INTERP)
        p[f'l{n} loop'] = 1.0 if loop else 0.0
        p[f'l{n} trig'] = 1.0 if trig else 0.0
        for k, v in enumerate(pts):
            p[f'l{n} p{k}'] = v
    for src, d, amt in (routes or []):
        p[f'm {src}{d}'] = (amt + 4) / 8
    return name, p


def L(pts, beats, interp, loop=True, trig=False):
    return (pts, beats, interp, loop, trig)


PRESETS = [
    preset('wobble',
           dict(pos=0.15, detn=0.3, sub=0.6, cut=0.2, res=0.45, drv=0.45),
           {1: L(sines(2), 1, 'crv'),
            3: L([0, 0, 0, 0, .5, .5, 0, 0, 0, 0, 1, 1, .5, .5, .5, .5], 4, 'stp')},
           [('l1', 'c', 4), ('l3', 'r', 4), ('whl', 'c', 2)]),
    preset('growl',
           {'table': sel('grwl', TABLES), 'pos': 0.3, 'detn': 0.15, 'b fm': 0.3, 'sub': 0.55, 'ftype': sel('bp', FTYPES), 'cut': 0.5, 'res': 0.4,
            'shaper': sel('fold', SHAPERS), 'drv': 0.35},
           {1: L(saw_up(4), 2, 'lin'), 2: L(sines(1), 4, 'crv')},
           [('l1', 'w', 4), ('l1', 'f', 3), ('l2', 'c', 3), ('whl', 'd', 2)]),
    preset('yoi',
           {'pos': 0.6, 'ftype': sel('vow', FTYPES), 'cut': 0.5, 'res': 0.5, 'vow': 0.08, 'drv': 0.5, 'glid': 0.2},
           {1: L([0, .15, .4, .75, 1, 1, .9, .7, .45, .25, .1, 0, 0, 0, 0, 0], 2, 'crv', True, True)},
           [('l1', 'v', 4), ('l1', 'c', 1), ('env', 'd', 2), ('whl', 'v', 3)]),
    preset('reese',
           {'detn': 0.65, 'cut': 0.32, 'res': 0.25, 'drv': 0.25, 'glid': 0.35, 'wide': 0.5},
           {1: L(sines(1), 16, 'crv'), 2: L(sines(1), 8, 'crv')},
           [('l1', 'c', 2), ('l2', 'n', 2), ('l2', 'w', 1), ('whl', 'c', 3)]),
    preset('laser',
           {'table': sel('mtl', TABLES), 'pos': 0.3, 'detn': 0.1, 'sub': 0.0, 'cut': 0.45, 'res': 0.55, 'shaper': sel('clip', SHAPERS), 'drv': 0.3,
            'amp a': 0.0, 'amp d': 0.35, 'amp s': 0.0, 'glid': 0.0, 'dely': 0.35, 'verb': 0.2},
           {1: L(decay(), 0.5, 'crv', False)},
           [('l1', 'p', 4), ('l1', 'c', 3), ('vel', 'c', 1)]),
    preset('stab',
           {'pos': 0.1, 'detn': 0.35, 'stack': sel('min', STACKS), 'sub': 0.2, 'cut': 0.3, 'res': 0.3, 'drv': 0.2, 'amp a': 0.0, 'amp d': 0.32,
            'amp s': 0.15, 'amp r': 0.25, 'env d': 0.3, 'glid': 0.0, 'wide': 0.7, 'dely': 0.35, 'verb': 0.3},
           {},
           [('env', 'c', 3), ('vel', 'c', 2), ('whl', 'c', 2)]),
    preset('riser',
           {'pos': 0.5, 'detn': 0.5, 'stack': sel('5th', STACKS), 'sub': 0.0, 'nois': 0.5, 'cut': 0.2, 'res': 0.5, 'amp r': 0.3, 'glid': 0.0,
            'wide': 0.5, 'verb': 0.5},
           {1: L(sines(4), 1, 'crv'), 2: L(ramp(), 16, 'lin', False)},
           [('l1', 'a', -3), ('l2', 'p', 3), ('l2', 'c', 4), ('l2', 'r', 4)]),
    preset('neuro',
           {'table': sel('mtl', TABLES), 'pos': 0.5, 'b wave': sel('saw', WAVES), 'b rat': RATIOS.index(2) / 7, 'b fm': 0.45, 'sub': 0.6,
            'ftype': sel('bp', FTYPES), 'cut': 0.45, 'res': 0.55, 'shaper': sel('fold', SHAPERS), 'drv': 0.5},
           {1: L([.25, .875, .125, .625, 1, .375, .75, 0, .5, 1, .25, .75, .125, .875, .5, .375], 4, 'stp'),
            2: L(saw_down(4), 2, 'lin'), 3: L(square(2), 4, 'stp')},
           [('l1', 'c', 3), ('l1', 'w', 3), ('l2', 'f', 3), ('l3', 'q', 2), ('whl', 'd', 2)]),
]


def patch_text(name, p):
    lines = ['# Ling Growl patch - edit freely; load from the Parameters tab', 'name = "%s"' % name, 'type = growl']
    toks = ['%s=%.3f' % (k.replace(' ', '_'), v) for k, v in p.items()]
    line = ''
    for t in toks:
        if len(line) + len(t) > 88:
            lines.append(line.strip())
            line = ''
        line += t + ' '
    if line.strip():
        lines.append(line.strip())
    return '\n'.join(lines) + '\n'


def main():
    out_dir = os.path.join(ROOT, 'instruments', 'Growl')
    os.makedirs(out_dir, exist_ok=True)
    engine = []
    for name, p in PRESETS:
        text = patch_text(name, p)
        with open(os.path.join(out_dir, 'Growl_%s.ling' % name), 'w', encoding='utf-8', newline='\n') as f:
            f.write(text)
        engine.append('[%s]\n%s' % (name, text))
    with open(ENGINE_TXT, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(engine))
    print('wrote %d presets -> %s and %s' % (len(PRESETS), out_dir, os.path.normpath(ENGINE_TXT)))


if __name__ == '__main__':
    main()
