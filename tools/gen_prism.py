"""Ling Prism presets: instruments/Prism/*.ling and ling-daw's prism_presets.txt (see dsp/prism.rs for the encodings).

Everything is written in real units (Hz, seconds, cents, semitones) and converted to the engine's 0..1 values.
Anything not named keeps the instrument default, so a preset only lists what it changes.
"""
import math
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENGINE_TXT = os.path.join(ROOT, '..', 'ling', 'crates', 'ling-daw', 'src', 'prism_presets.txt')

WAVES = ['sine', 'tri', 'saw', 'square', 'pulse', 'organ', 'bell', 'spectral']
MODES = ['add', 'ring', 'pm', 'sync', 'xor', 'min']
FTYPES = ['lp12', 'lp24', 'bp', 'hp', 'notch']
SCALES = ['12 tet', '19 edo', '22 edo', '24 edo', '31 edo', '17 edo', '53 edo', 'just 5-limit', 'pythagorean', 'meantone', 'bohlen-pierce', 'slendro', 'pelog', 'harmonic 8-16', 'custom 12', 'whole tone']
DELAYS = [0.25, 0.375, 0.5, 0.75, 1.0, 1.5, 2.0, 3.0]
SHAPES = ['sine', 'tri', 'saw', 'square', 's&h']
NAMES = [
    'Supersaw Lead', 'Rolling Bass', 'Trance Pluck', 'Uplift Pad', 'Gated Pad', 'Offbeat Bass', 'Deep Stab', 'Warm Sub', 'Dream Keys', 'Dub Chord', 'Deep Pluck', 'Disco Strings',
    'Octave Bass', 'Funk Pluck', 'Phaser Pad', 'Brass Stab', 'Witch Drag', 'Ritual Bell', 'Dark Choir', 'Void Sub', 'Cursed Arp', 'Black Mass', 'Hyper Lead', 'Glitch Pluck',
    'Bubble Bass', 'Sugar Stack', 'Chipmunk Arp', 'Candy Pad', '19 EDO Glass', 'Slendro Pad', 'Bohlen Drone', 'Quarter Lead', 'Analog Hum', 'Tape Dream', 'Radio Ghost', 'Prism Bloom',
]


def clamp(x):
    return max(0.0, min(1.0, x))


# ── unit conversions (inverse of the engine's mappings) ───────────────────────
def sel(name, options):
    return options.index(name) / (len(options) - 1)


def cut_hz(hz):
    return clamp(math.log2(hz / 20.0) / 10.0)


def env_a(s):
    return clamp(math.sqrt(max(0.0, (s - 0.002) / 3.0)))


def env_d(s):
    return clamp(math.sqrt(max(0.0, (s - 0.01) / 4.0)))


def env_r(s):
    return clamp(math.sqrt(max(0.0, (s - 0.01) / 5.0)))


def lfo_hz(hz):
    return clamp(math.log2(hz / 0.05) / 9.0)


def uni(n):
    return (n - 1) / 6.0


def det_cents(c):
    return clamp(math.sqrt(c / 60.0))


def semis(st, span=48.0):
    return clamp(0.5 + st / span)


def cents(c, span=200.0):
    return clamp(0.5 + c / span)


def seconds_mseg(s):
    return clamp(math.log2(s / 0.05) / 8.3)


def amount(a):
    return clamp(0.5 + a / 2.0)


class Patch:
    def __init__(self):
        self.p = {}

    def set(self, **kw):
        for k, v in kw.items():
            self.p[k.replace('__', ' ').replace('_', ' ')] = v
        return self

    def raw(self, name, v):
        self.p[name] = v
        return self

    def osc_a(self, wave='saw', n=1, det=0.0, spread=0.6, oct=0, fine=0.0, lvl=0.8, warp=0.0):
        self.p.update({'a wave': sel(wave, WAVES), 'a uni': uni(n), 'a det': det_cents(det), 'a sprd': spread, 'a oct': (oct + 2) / 4.0, 'a fine': cents(fine), 'a lvl': lvl, 'a warp': warp})
        return self

    def osc_b(self, wave='saw', n=1, det=0.0, spread=0.5, oct=0, semi=0.0, fine=0.0, lvl=0.0, warp=0.0):
        self.p.update({'b wave': sel(wave, WAVES), 'b uni': uni(n), 'b det': det_cents(det), 'b sprd': spread, 'b oct': (oct + 2) / 4.0, 'b semi': semis(semi), 'b fine': cents(fine), 'b lvl': lvl, 'b warp': warp})
        return self

    def mix(self, mode='add', amt=0.5):
        self.p.update({'mode': sel(mode, MODES), 'amt': amt})
        return self

    def filt(self, ftype='lp24', hz=2000.0, res=0.2, drive=0.1, keytr=0.5, fenv=0.0):
        self.p.update({'ftype': sel(ftype, FTYPES), 'cut': cut_hz(hz), 'res': res, 'drive': drive, 'keytr': keytr, 'fenv': clamp(0.5 + fenv / 2.0)})
        return self

    def amp(self, a=0.02, d=0.4, s=0.8, r=0.3):
        self.p.update({'amp a': env_a(a), 'amp d': env_d(d), 'amp s': s, 'amp r': env_r(r)})
        return self

    def flt_env(self, a=0.02, d=0.4, s=0.3, r=0.3):
        self.p.update({'flt a': env_a(a), 'flt d': env_d(d), 'flt s': s, 'flt r': env_r(r)})
        return self

    def tune(self, scale='12 tet', root=0, stretch=0.0, custom=None):
        self.p.update({'scale': sel(scale, SCALES), 'root': root / 11.0, 'stretch': clamp(0.5 + stretch / 60.0)})
        for i, c in enumerate(custom or []):
            self.p['t%d' % i] = clamp(0.5 + c / 100.0)
        return self

    def lfo(self, n, hz, shape='sine'):
        self.p.update({'l%d rate' % n: lfo_hz(hz), 'l%d shp' % n: sel(shape, SHAPES)})
        return self

    def mseg(self, n, seconds, pts, loop=0, interp=1):
        """pts: [(x, y)] with x from 0 to 1 (the last must be 1)."""
        b = 'm%d ' % n
        self.p[b + 'len'] = clamp((len(pts) - 2) / 14.0)
        self.p[b + 'time'] = seconds_mseg(seconds)
        self.p[b + 'loop'] = loop / 2.0
        self.p[b + 'int'] = interp / 2.0
        for k, (x, y) in enumerate(pts):
            self.p[b + 'x%d' % k] = x
            self.p[b + 'y%d' % k] = y
        return self

    def route(self, src, dst, amt):
        self.p['x %s%s' % (src, dst)] = amount(amt)
        return self

    def fx(self, hz_mix=0.0, hz1=12.0, hz2=7.0, ph=0.0, ph_rate=0.3, ph_dep=0.6, ph_fb=0.4, ph_st=4, ch=0.0, ch_rate=0.3, dl=0.0, dl_t=0.75, dl_fb=0.4, rv=0.15, rv_size=0.6):
        self.p.update({'hz mix': hz_mix, 'hz 1': semis(hz1), 'hz 2': semis(hz2), 'ph mix': ph, 'ph rate': clamp(math.log2(ph_rate / 0.05) / 7.0), 'ph dep': ph_dep, 'ph fb': ph_fb,
                       'ph st': [2, 4, 6, 8].index(ph_st) / 3.0, 'ch mix': ch, 'ch rate': clamp((ch_rate - 0.1) / 3.0), 'dl mix': dl, 'dl time': DELAYS.index(dl_t) / 7.0, 'dl fb': dl_fb,
                       'rv mix': rv, 'rv size': rv_size})
        return self


def decay_env(seconds, depth=1.0):
    return [(0.0, depth), (0.25, depth * 0.35), (0.6, depth * 0.1), (1.0, 0.0)]


def rise_env(seconds=4.0):
    return [(0.0, 0.0), (0.5, 0.5), (1.0, 1.0)]


PRESETS = {}


def preset(name):
    def deco(fn):
        PRESETS[name] = fn
        return fn
    return deco


# ── trance ───────────────────────────────────────────────────────────────────
@preset('Supersaw Lead')
def _():
    return (Patch().osc_a('saw', 7, 38, 1.0, lvl=0.7).osc_b('saw', 5, 22, 0.8, fine=7, lvl=0.5).filt('lp24', 9000, 0.15, 0.12).amp(0.01, 0.3, 0.8, 0.25)
            .fx(hz_mix=0.22, hz1=12, hz2=19, dl=0.22, dl_t=0.75, dl_fb=0.35, rv=0.28, ch=0.25))


@preset('Rolling Bass')
def _():
    return (Patch().osc_a('saw', 1).osc_b('square', 1, oct=-1, lvl=0.55).set(sub=0.45).filt('lp24', 650, 0.38, 0.3, fenv=0.0).amp(0.004, 0.2, 0.9, 0.08)
            .mseg(1, 0.28, decay_env(0.28), 0, 1).route('m1', 'cut', 0.42).fx(rv=0.04))


@preset('Trance Pluck')
def _():
    return (Patch().osc_a('saw', 3, 14, 0.7).osc_b('pulse', 1, oct=0, semi=12, lvl=0.4).filt('lp24', 380, 0.25, 0.1).amp(0.002, 0.28, 0.0, 0.2)
            .mseg(1, 0.38, decay_env(0.38), 0, 1).route('m1', 'cut', 0.62).fx(dl=0.3, dl_t=0.75, dl_fb=0.45, rv=0.22))


@preset('Uplift Pad')
def _():
    return (Patch().osc_a('saw', 5, 24, 0.9).osc_b('organ', 3, 12, 0.7, semi=12, lvl=0.4).filt('lp12', 1800, 0.2).amp(0.6, 1.0, 0.85, 1.4)
            .mseg(1, 5.0, rise_env(), 0, 2).route('m1', 'cut', 0.36).route('m1', 'awv', 0.1).fx(ch=0.5, ph=0.2, ph_rate=0.12, rv=0.5, rv_size=0.75))


@preset('Gated Pad')
def _():
    return (Patch().osc_a('saw', 4, 18, 0.9).osc_b('tri', 2, 8, 0.6, oct=-1, lvl=0.4).filt('lp12', 3000, 0.15).amp(0.01, 0.2, 1.0, 0.12).lfo(1, 4.67, 'square')
            .route('l1', 'amp', 0.45).fx(ch=0.3, dl=0.2, dl_t=0.75, rv=0.3))


@preset('Offbeat Bass')
def _():
    return (Patch().osc_a('saw', 1).osc_b('saw', 1, oct=-1, lvl=0.5).set(sub=0.5).filt('lp24', 600, 0.2, 0.25).amp(0.003, 0.3, 1.0, 0.06)
            .mseg(1, 0.36, [(0.0, 1.0), (0.3, 0.2), (1.0, 0.0)], 0, 1).route('m1', 'amp', -0.8).route('m1', 'cut', 0.2).fx(rv=0.03))


# ── deep house ──────────────────────────────────────────────────────────────
@preset('Deep Stab')
def _():
    return (Patch().osc_a('saw', 3, 12, 0.7).osc_b('square', 2, 6, 0.6, semi=7, lvl=0.35).filt('lp12', 1400, 0.25).amp(0.004, 0.32, 0.0, 0.3)
            .mseg(1, 0.34, decay_env(0.34), 0, 1).route('m1', 'cut', 0.5).fx(dl=0.2, dl_t=0.75, rv=0.35, ch=0.2))


@preset('Warm Sub')
def _():
    return Patch().osc_a('sine', 1, lvl=0.9).set(sub=0.5).filt('lp24', 240, 0.12, 0.35).amp(0.01, 0.3, 1.0, 0.2).set(drift=0.4).fx(rv=0.02)


@preset('Dream Keys')
def _():
    return (Patch().osc_a('bell', 2, 6, 0.6, lvl=0.6).osc_b('tri', 2, 5, 0.5, semi=12, lvl=0.35).filt('lp12', 4200, 0.12).amp(0.005, 1.4, 0.15, 0.7)
            .fx(ch=0.5, ph=0.25, ph_rate=0.2, rv=0.38, rv_size=0.7))


@preset('Dub Chord')
def _():
    return (Patch().osc_a('saw', 2, 10).osc_b('pulse', 1, semi=7, lvl=0.4).filt('lp12', 1200, 0.4).amp(0.004, 0.4, 0.0, 0.4).mseg(1, 0.5, decay_env(0.5), 0, 1).route('m1', 'cut', 0.45)
            .fx(dl=0.52, dl_t=0.75, dl_fb=0.62, rv=0.3, rv_size=0.7))


@preset('Deep Pluck')
def _():
    return (Patch().osc_a('tri', 1, lvl=0.7).filt('lp12', 2500, 0.1).set(comb=0.55, comb__fb=0.7).amp(0.002, 0.34, 0.0, 0.25).fx(rv=0.2, dl=0.15, dl_t=0.5))


# ── disco ───────────────────────────────────────────────────────────────────
@preset('Disco Strings')
def _():
    return (Patch().osc_a('saw', 5, 20, 0.9).osc_b('saw', 5, 28, 0.9, fine=12, lvl=0.6).filt('lp12', 3400, 0.1).amp(0.25, 0.5, 0.9, 0.5)
            .fx(ch=0.8, ch_rate=0.4, ph=0.45, ph_rate=0.18, ph_st=6, rv=0.25))


@preset('Octave Bass')
def _():
    return (Patch().osc_a('square', 1).osc_b('sine', 1, oct=1, lvl=0.5).filt('lp24', 800, 0.2, 0.15).amp(0.002, 0.22, 0.2, 0.1).mseg(1, 0.25, decay_env(0.25), 0, 1)
            .route('m1', 'cut', 0.4).fx(rv=0.05))


@preset('Funk Pluck')
def _():
    return (Patch().osc_a('pulse', 1, warp=0.3).filt('lp12', 2200, 0.3).set(comb=0.3, comb__fb=0.5).amp(0.002, 0.2, 0.0, 0.15).mseg(1, 0.22, decay_env(0.22), 0, 1)
            .route('m1', 'cut', 0.5).fx(ph=0.35, ph_rate=0.4, rv=0.12))


@preset('Phaser Pad')
def _():
    return (Patch().osc_a('saw', 4, 16, 0.9).osc_b('saw', 3, 22, 0.8, fine=-9, lvl=0.5).filt('lp12', 2600, 0.2).amp(0.4, 0.8, 0.9, 1.0)
            .fx(ph=0.85, ph_rate=0.15, ph_dep=0.8, ph_fb=0.6, ph_st=8, rv=0.4, rv_size=0.7))


@preset('Brass Stab')
def _():
    return (Patch().osc_a('saw', 3, 10).osc_b('saw', 2, 14, fine=5, lvl=0.6).filt('lp24', 700, 0.18, 0.2).amp(0.015, 0.3, 0.55, 0.2)
            .mseg(1, 0.5, [(0.0, 0.0), (0.18, 1.0), (0.5, 0.5), (1.0, 0.2)], 0, 1).route('m1', 'cut', 0.5).fx(rv=0.15))


# ── witch house ─────────────────────────────────────────────────────────────
@preset('Witch Drag')
def _():
    return (Patch().osc_a('saw', 6, 44, 1.0, oct=-1).osc_b('bell', 2, 12, 0.7, fine=-60, lvl=0.35).filt('lp24', 850, 0.3, 0.2).set(hum=0.3, drift=0.85).amp(1.2, 1.5, 0.9, 2.5)
            .lfo(1, 0.08).route('l1', 'cut', 0.18).fx(hz_mix=0.35, hz1=-12, hz2=-5, ch=0.4, rv=0.72, rv_size=0.85))


@preset('Ritual Bell')
def _():
    return (Patch().osc_a('bell', 2, 14, 0.6, lvl=0.7).osc_b('bell', 1, semi=19, lvl=0.35).filt('lp12', 5000, 0.15).set(comb=0.3).amp(0.002, 2.4, 0.0, 1.5)
            .fx(hz_mix=0.25, hz1=-12, hz2=12, dl=0.4, dl_t=1.5, dl_fb=0.5, rv=0.6, rv_size=0.85))


@preset('Dark Choir')
def _():
    return (Patch().osc_a('spectral', 4, 20, 0.9).osc_b('organ', 2, 8, 0.6, lvl=0.35).filt('lp12', 1300, 0.28).amp(0.8, 1.0, 0.9, 2.0)
            .lfo(2, 0.17).route('l2', 'awv', 0.18).fx(ch=0.6, rv=0.72, rv_size=0.85, hz_mix=0.2, hz1=-12, hz2=-7))


@preset('Void Sub')
def _():
    return Patch().osc_a('sine', 1).set(sub=0.65, hum=0.4).filt('lp24', 190, 0.1, 0.4).amp(0.35, 0.5, 1.0, 1.2).set(drift=0.6).fx(rv=0.4, rv_size=0.8)


@preset('Cursed Arp')
def _():
    return (Patch().osc_a('pulse', 1, warp=0.4).osc_b('bell', 1, fine=14, lvl=0.5).mix('xor', 0.3).filt('lp24', 1700, 0.3, 0.2).amp(0.002, 0.22, 0.0, 0.3)
            .mseg(1, 0.3, decay_env(0.3), 0, 1).route('m1', 'cut', 0.5).fx(hz_mix=0.3, hz1=-12, hz2=-24, dl=0.45, dl_t=0.75, dl_fb=0.5, rv=0.45))


@preset('Black Mass')
def _():
    return (Patch().osc_a('saw', 5, 36, 1.0, oct=-1).osc_b('square', 3, 20, 0.8, semi=-12, lvl=0.4).filt('lp24', 480, 0.3, 0.3).amp(0.01, 0.9, 0.0, 1.0)
            .mseg(1, 0.9, decay_env(0.9), 0, 1).route('m1', 'cut', 0.55).fx(hz_mix=0.3, hz1=-12, hz2=-24, rv=0.8, rv_size=0.9))


# ── hyperpop ────────────────────────────────────────────────────────────────
@preset('Hyper Lead')
def _():
    return (Patch().osc_a('square', 5, 30, 1.0).osc_b('saw', 1, semi=12, lvl=0.5).mix('sync', 0.6).filt('lp12', 12000, 0.12, 0.2).amp(0.003, 0.2, 0.85, 0.2).set(drift=0.0)
            .fx(hz_mix=0.4, hz1=12, hz2=19, dl=0.3, dl_t=0.75, ch=0.3, rv=0.25))


@preset('Glitch Pluck')
def _():
    return (Patch().osc_a('saw', 2, 8).osc_b('bell', 1, lvl=0.55).mix('ring', 0.7).filt('lp24', 1500, 0.35, 0.25).amp(0.001, 0.16, 0.0, 0.15)
            .mseg(1, 0.5, [(0.0, 0.9), (0.2, 0.2), (0.4, 0.7), (0.6, 0.1), (0.8, 0.5), (1.0, 0.0)], 1, 0).route('m1', 'cut', 0.6).route('m1', 'bpt', 0.3)
            .fx(dl=0.4, dl_t=0.375, dl_fb=0.5, rv=0.2))


@preset('Bubble Bass')
def _():
    return (Patch().osc_a('sine', 1, warp=0.5).set(sub=0.5).filt('lp24', 520, 0.3, 0.3).amp(0.002, 0.25, 0.3, 0.1).mseg(1, 0.12, decay_env(0.12), 0, 1)
            .route('m1', 'pit', 0.25).route('m1', 'cut', 0.2).fx(rv=0.05))


@preset('Sugar Stack')
def _():
    return (Patch().osc_a('saw', 7, 34, 1.0).osc_b('saw', 3, 20, 0.8, semi=12, lvl=0.5).filt('lp24', 14000, 0.1, 0.1).amp(0.005, 0.3, 0.8, 0.3)
            .fx(hz_mix=0.85, hz1=12, hz2=19, ch=0.5, rv=0.4))


@preset('Chipmunk Arp')
def _():
    return (Patch().osc_a('pulse', 1, oct=1, warp=0.5).filt('lp12', 9000, 0.1).amp(0.001, 0.18, 0.0, 0.1)
            .mseg(1, 0.25, [(0.0, 0.0), (0.33, 0.33), (0.66, 0.58), (1.0, 1.0)], 1, 0).route('m1', 'pit', 0.5).fx(dl=0.3, dl_t=0.375, dl_fb=0.45, rv=0.2))


@preset('Candy Pad')
def _():
    return (Patch().osc_a('saw', 6, 22, 0.9).osc_b('tri', 3, 10, 0.7, semi=12, lvl=0.45).filt('lp12', 6500, 0.12).amp(0.4, 0.8, 0.9, 1.0)
            .fx(ph=0.4, ph_rate=0.25, ch=0.6, hz_mix=0.3, hz1=12, hz2=7, rv=0.5))


# ── microtonal ──────────────────────────────────────────────────────────────
@preset('19 EDO Glass')
def _():
    return (Patch().tune('19 edo').osc_a('bell', 2, 6, 0.6, lvl=0.7).osc_b('tri', 1, semi=12, lvl=0.3).filt('lp12', 5200, 0.12).amp(0.004, 1.6, 0.1, 0.9)
            .fx(ch=0.3, rv=0.55, rv_size=0.8, dl=0.2, dl_t=1.0))


@preset('Slendro Pad')
def _():
    return (Patch().tune('slendro').osc_a('tri', 3, 14, 0.8).osc_b('bell', 2, 8, 0.6, semi=12, lvl=0.35).filt('lp12', 3000, 0.18).set(comb=0.2).amp(0.5, 1.0, 0.85, 1.6)
            .fx(ch=0.5, rv=0.6, rv_size=0.8))


@preset('Bohlen Drone')
def _():
    return (Patch().tune('bohlen-pierce').osc_a('saw', 4, 18, 0.9).osc_b('organ', 2, 6, 0.6, lvl=0.4).set(hum=0.5).filt('lp24', 1000, 0.25).amp(1.5, 1.0, 1.0, 2.5).set(drift=0.7)
            .fx(ch=0.4, rv=0.6, rv_size=0.85))


@preset('Quarter Lead')
def _():
    return (Patch().tune('24 edo').osc_a('saw', 3, 12, 0.7).filt('lp12', 5500, 0.2).amp(0.03, 0.3, 0.85, 0.3).set(glide=0.3).lfo(1, 5.5).route('l1', 'pit', 0.02)
            .fx(dl=0.25, dl_t=0.75, ch=0.3, rv=0.3))


# ── analog / ambient ────────────────────────────────────────────────────────
@preset('Analog Hum')
def _():
    return (Patch().osc_a('sine', 1, lvl=0.4).set(hum=1.0, hum__d=0.6, noise=0.15, noise__c=0.8, drift=1.0).filt('lp12', 700, 0.2).amp(2.0, 1.0, 1.0, 3.0)
            .fx(rv=0.6, rv_size=0.85, ch=0.3))


@preset('Tape Dream')
def _():
    return (Patch().osc_a('tri', 3, 22, 0.8).osc_b('saw', 1, oct=-1, lvl=0.4).set(noise=0.2, noise__c=0.6, drift=0.9).filt('lp12', 1500, 0.15).amp(0.8, 1.0, 0.9, 1.5)
            .lfo(1, 0.4).route('l1', 'pit', 0.025).fx(ch=0.7, dl=0.35, dl_t=1.5, dl_fb=0.55, rv=0.6, rv_size=0.8))


@preset('Radio Ghost')
def _():
    return (Patch().osc_a('spectral', 1, lvl=0.35).set(noise=0.6, noise__c=0.75, comb=0.6, comb__fb=0.7).filt('bp', 1300, 0.3, 0.2).amp(0.5, 0.8, 0.8, 1.5)
            .lfo(2, 3.0, 's&h').route('l2', 'cut', 0.3).fx(dl=0.5, dl_t=0.75, dl_fb=0.6, rv=0.7, rv_size=0.9))


@preset('Prism Bloom')
def _():
    return (Patch().osc_a('saw', 5, 26, 0.9).osc_b('organ', 3, 10, 0.7, semi=12, lvl=0.45).filt('lp24', 1100, 0.25, 0.15).amp(0.5, 1.0, 0.9, 1.6)
            .mseg(1, 3.0, rise_env(), 0, 2).route('m1', 'awv', 0.7).route('m1', 'cut', 0.4)
            .mseg(2, 1.2, [(0.0, 0.0), (0.5, 1.0), (1.0, 0.0)], 1, 2).route('m2', 'bwv', 0.5).route('m2', 'det', 0.25)
            .fx(ph=0.5, ph_rate=0.2, hz_mix=0.3, hz1=12, hz2=7, ch=0.4, rv=0.5, rv_size=0.8))


# the Sytrus / Harmor style bank
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import gen_prism_fl  # noqa: E402

_extra = gen_prism_fl.register(sys.modules[__name__], preset, NAMES)
assert len(set(_extra)) == len(_extra) and not set(_extra) & set(NAMES), [n for n in _extra if _extra.count(n) > 1 or n in NAMES]
NAMES.extend(_extra)

RS = os.path.join(ROOT, '..', 'ling', 'crates', 'ling-daw', 'src', 'dsp', 'prism.rs')


def patch_rust():
    import re
    src = open(RS, encoding='utf-8').read()
    rows = []
    for i in range(0, len(NAMES), 12):
        rows.append('        ' + ', '.join('"%s"' % n for n in NAMES[i:i + 12]) + ',')
    nl = chr(10)
    block = "pub const PRESETS: [&'static str; %d] = [" % len(NAMES) + nl + nl.join(rows) + nl + '    ];'
    new = re.sub(r"pub const PRESETS: \[&'static str; \d+\] = \[.*?" + chr(10) + r"    \];", lambda m: block, src, count=1, flags=re.S)
    assert new != src or block in src
    open(RS, 'w', encoding='utf-8', newline=nl).write(new)


GENRES = ['HyperPop', 'Deep House', 'Disco', 'Dance', 'EDM', 'Industrial', 'Atmos & Space', 'Synthwave', 'Lo-Fi']
BASE = ['Pads', 'Leads', 'Basses', 'Plucks', 'Stabs', 'Arps & Sequences', 'Keys & Organs', 'Bells & Mallets', 'Strings & Orchestra', 'Vocals & Choir',
        'Drums & Percussion', 'FX & Textures', 'Microtonal']
SPACE = {'Haunted Place', 'Ice Rain', 'Lynchian Texture', 'Magic Swamp', 'Steam Starship', 'Space Distortion', 'Atlantis Pad', 'Nebula Pad', 'Spacey Pad', 'Starlight Pad',
         'Aquarius Pad', 'Dreamland Pad', 'Ether Pad', 'Space Bass', 'Tranquility Pad', 'Butterfly Pad', 'Space Dust Pad', 'Oblivion Pad', 'Mirage Pad', 'Equinox Pad',
         'Netherworld Pad', 'Voice of Mist', 'Pluck Space', 'Crystal Sphere', 'Radio Ghost', 'Bohlen Drone', 'Analog Hum', 'Void Sub', 'Black Mass'}


def category(name, genre):
    """The genre bank a preset was made for, else a family by its name."""
    if name in genre:
        return genre[name]
    if name in SPACE:
        return 'Atmos & Space'
    n = name.lower()

    def has(*ws):
        return any(w in n for w in ws)
    if has('edo', 'slendro', 'bohlen', 'pelog', 'shruti', 'just intonation', 'quarter'):
        return 'Microtonal'
    if has('kick', 'hihat', 'snare', 'clap', 'perc ', 'perc', 'moon drum', 'hardcore kick'):
        return 'Drums & Percussion'
    if has('choir', 'vox', 'ahh', 'chorus ensemble', 'vocal'):
        return 'Vocals & Choir'
    if has('helicopter', 'motor', 'rain drops', 'tv fx', 'terror', 'drop fx', 'power up', 'blue screen', 'snake', 'tape dream', 'witch', 'ritual', 'cursed', 'prism bloom'):
        return 'FX & Textures'
    if has('bell', 'gong', 'chime', 'glass', 'ice bells'):
        return 'Bells & Mallets'
    if has('piano', ' ep', 'rhodes', 'hammond', 'organ', 'orgel', 'accordiola', 'clav', 'harp', 'keys'):
        return 'Keys & Organs'
    if has('string', 'orkestro', 'orchest', 'basson', 'flute', 'harmonica', 'train horn'):
        return 'Strings & Orchestra'
    if has('stab'):
        return 'Stabs'
    if has('arp', 'sequence', 'seq'):
        return 'Arps & Sequences'
    if has('pluck', 'strum'):
        return 'Plucks'
    if has('bass', 'sub', 'wobble', 'bajo', 'face eater', 'donk', 'growl'):
        return 'Basses'
    if has('lead', 'synth', 'hoover', 'hyper', 'brass', 'quarter'):
        return 'Leads'
    if has('pad', 'wash', 'dream', 'gated', 'uplift', 'sherpad'):
        return 'Pads'
    return 'Pads'


def write_categories(names, genre):
    groups = {}
    for n in names:
        groups.setdefault(category(n, genre), []).append(n)
    order = GENRES + BASE
    out = []
    for c in order:
        if c in groups:
            out.append('[%s]' % c)
            out.extend(groups[c])
            out.append('')
    for c in groups:
        assert c in order, c
    path = os.path.join(ROOT, '..', 'ling', 'crates', 'ling-daw', 'src', 'prism_categories.txt')
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(out))
    return {c: len(v) for c, v in groups.items()}


def text(name, p):
    lines = ['# Ling Prism patch - edit freely; load from the Parameters tab', 'name = "%s"' % name, 'type = prism']
    toks = ['%s=%.4f' % (k.replace(' ', '_'), v) for k, v in p.items()]
    line = ''
    for t in toks:
        if len(line) + len(t) > 96:
            lines.append(line.strip())
            line = ''
        line += t + ' '
    if line.strip():
        lines.append(line.strip())
    return '\n'.join(lines) + '\n'


def main():
    assert sorted(PRESETS) == sorted(NAMES), set(NAMES) ^ set(PRESETS)
    out_dir = os.path.join(ROOT, 'instruments', 'Prism')
    os.makedirs(out_dir, exist_ok=True)
    engine = []
    for name in NAMES:
        t = text(name, PRESETS[name]().p)
        with open(os.path.join(out_dir, 'Prism_%s.ling' % name.replace(' ', '_')), 'w', encoding='utf-8', newline='\n') as f:
            f.write(t)
        engine.append('[%s]\n%s' % (name, t))
    with open(ENGINE_TXT, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(engine))
    patch_rust()
    import gen_prism_genre
    counts = write_categories(NAMES, gen_prism_genre.CATEGORIES)
    print('wrote %d presets' % len(NAMES))
    print(', '.join('%s %d' % (k, v) for k, v in sorted(counts.items(), key=lambda kv: -kv[1])))


if __name__ == '__main__':
    main()
