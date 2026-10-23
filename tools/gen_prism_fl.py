"""Prism presets in the spirit of FL Studio's Sytrus and Harmor factory banks.

Each one imitates the character of a factory sound (a "Classic Trance Pad", a "Hoover", a Harmor "Bajo Growl") with a similar
name, built from Prism's own oscillators, filter, multi-segment envelopes and effects. Nothing is copied from those plug-ins.
Imported by gen_prism.py, which writes the patch files and the engine's preset text.
"""


def _j(name, k, spread=1.0):
    """Deterministic -spread..spread jitter from a name so numbered variants differ a little."""
    h = 2166136261
    for ch in name + str(k):
        h = ((h ^ ord(ch)) * 16777619) & 0xFFFFFFFF
    return ((h % 2001) / 1000.0 - 1.0) * spread


def register(P, preset, NAMES):
    Patch, decay_env, rise_env = P.Patch, P.decay_env, P.rise_env
    table = []

    def add(name, fn):
        table.append(name)
        preset(name)(fn)

    # ── families ────────────────────────────────────────────────────────────
    def pad(name, wave='saw', n=4, det=18, cut=2600, a=0.5, r=1.4, b='tri', semi=12, lvl=0.4, ftype='lp12', ch=0.5, rv=0.45, ph=0.0, gate=0.0,
            lfo=0.0, tune='12 tet', hum=0.0, noise=0.0, hz=0.0, hz1=12, hz2=7, drift=0.3, rise=0.0):
        def f():
            p = Patch().tune(tune).osc_a(wave, n, det * (1 + _j(name, 1, 0.15)), 0.9).osc_b(b, max(1, n // 2), det * 0.6, 0.7, semi=semi, lvl=lvl)
            p.filt(ftype, cut * (1 + _j(name, 2, 0.12)), 0.18).amp(a, 1.0, 0.88, r).set(drift=drift)
            if hum:
                p.set(hum=hum)
            if noise:
                p.set(noise=noise, noise__c=0.6)
            if gate:
                p.lfo(1, gate, 'square').route('l1', 'amp', 0.45)
            if lfo:
                p.lfo(2, lfo).route('l2', 'cut', 0.2).route('l2', 'awv', 0.1)
            if rise:
                p.mseg(1, rise, rise_env(), 0, 2).route('m1', 'cut', 0.35)
            return p.fx(ch=ch, ph=ph, ph_rate=0.14, hz_mix=hz, hz1=hz1, hz2=hz2, rv=rv, rv_size=0.75)
        add(name, f)

    def lead(name, wave='saw', n=5, det=26, cut=9000, b='saw', semi=12, lvl=0.4, mode='add', amt=0.4, res=0.15, a=0.01, glide=0.0, vib=0.0, dl=0.25, rv=0.25,
             ch=0.2, hz=0.0, hz1=12, hz2=19, ftype='lp24', fenv=0.0, warp=0.0, tune='12 tet'):
        def f():
            p = Patch().tune(tune).osc_a(wave, n, det * (1 + _j(name, 1, 0.15)), 1.0, lvl=0.7, warp=warp).osc_b(b, max(1, n - 2), det * 0.7, 0.8, semi=semi, lvl=lvl).mix(mode, amt)
            p.filt(ftype, cut * (1 + _j(name, 2, 0.1)), res, 0.15, fenv=fenv).amp(a, 0.3, 0.85, 0.25)
            if fenv:
                p.flt_env(0.01, 0.35, 0.3, 0.3)
            if glide:
                p.set(glide=glide)
            if vib:
                p.lfo(1, 5.3).route('l1', 'pit', vib)
            return p.fx(hz_mix=hz, hz1=hz1, hz2=hz2, dl=dl, dl_t=0.75, dl_fb=0.35, rv=rv, ch=ch)
        add(name, f)

    def bass(name, wave='saw', cut=650, res=0.3, drv=0.3, sub=0.45, b='square', lvl=0.5, boct=-1, n=1, det=0.0, d=0.2, s=0.9, env=0.4, ev=0.28, mode='add', wob=0.0,
             rv=0.04, ph=0.0, hz=0.0, warp=0.0, glide=0.0, ftype='lp24'):
        def f():
            p = Patch().osc_a(wave, n, det, 0.6, warp=warp).osc_b(b, 1, oct=boct, lvl=lvl).mix(mode, 0.4).set(sub=sub)
            p.filt(ftype, cut * (1 + _j(name, 2, 0.1)), res, drv).amp(0.004, d, s, 0.08)
            if env:
                p.mseg(1, ev, decay_env(ev), 0, 1).route('m1', 'cut', env)
            if wob:
                p.lfo(1, wob * (1 + _j(name, 3, 0.2)), 'sine').route('l1', 'cut', 0.35)
            if glide:
                p.set(glide=glide)
            return p.fx(rv=rv, ph=ph, hz_mix=hz, hz1=-12, hz2=-5)
        add(name, f)

    def pluck(name, wave='saw', n=2, det=10, cut=380, d=0.28, b='pulse', semi=12, lvl=0.35, env=0.6, ev=0.38, dl=0.25, rv=0.22, comb=0.0, ch=0.0, warp=0.0, res=0.22,
              tune='12 tet', sus=0.0, ph=0.0):
        def f():
            p = Patch().tune(tune).osc_a(wave, n, det, 0.7, warp=warp).osc_b(b, 1, semi=semi, lvl=lvl).filt('lp24', cut * (1 + _j(name, 2, 0.12)), res, 0.1).amp(0.002, d, sus, 0.2)
            p.mseg(1, ev, decay_env(ev), 0, 1).route('m1', 'cut', env)
            if comb:
                p.set(comb=comb, comb__fb=0.65)
            return p.fx(dl=dl, dl_t=0.75, dl_fb=0.4, rv=rv, ch=ch, ph=ph)
        add(name, f)

    def arp(name, wave='pulse', cut=3500, d=0.16, b='saw', semi=7, lvl=0.35, dl=0.4, dlt=0.375, rv=0.25, warp=0.3, n=1, mode='add', ch=0.2, hz=0.0, res=0.25):
        def f():
            p = Patch().osc_a(wave, n, 8, 0.6, warp=warp * (1 + _j(name, 1, 0.3))).osc_b(b, 1, semi=semi, lvl=lvl).mix(mode, 0.4)
            p.filt('lp24', cut * (1 + _j(name, 2, 0.12)), res, 0.15).amp(0.002, d, 0.0, 0.12)
            p.mseg(1, d * 1.6, decay_env(d * 1.6), 0, 1).route('m1', 'cut', 0.5)
            return p.fx(dl=dl, dl_t=dlt, dl_fb=0.5, rv=rv, ch=ch, hz_mix=hz, hz1=12, hz2=19)
        add(name, f)

    def keys(name, wave='bell', n=2, det=6, cut=4500, d=1.4, s=0.15, b='tri', semi=12, lvl=0.35, ph=0.2, ch=0.4, rv=0.35, rel=0.7, mode='add', comb=0.0, tune='12 tet', hum=0.0):
        def f():
            p = Patch().tune(tune).osc_a(wave, n, det, 0.6, lvl=0.65).osc_b(b, 1, semi=semi, lvl=lvl).mix(mode, 0.3).filt('lp12', cut, 0.12).amp(0.004, d, s, rel)
            if comb:
                p.set(comb=comb)
            if hum:
                p.set(hum=hum)
            return p.fx(ph=ph, ph_rate=0.2, ch=ch, rv=rv, rv_size=0.65)
        add(name, f)

    def stab(name, wave='saw', n=3, det=12, cut=1400, d=0.3, b='square', semi=7, lvl=0.35, env=0.5, dl=0.2, rv=0.3, res=0.25, mode='add', hz=0.0, ch=0.2):
        def f():
            p = Patch().osc_a(wave, n, det, 0.7).osc_b(b, 2, 6, 0.6, semi=semi, lvl=lvl).mix(mode, 0.35).filt('lp12', cut * (1 + _j(name, 2, 0.1)), res).amp(0.003, d, 0.0, d)
            p.mseg(1, d + 0.04, decay_env(d), 0, 1).route('m1', 'cut', env)
            return p.fx(dl=dl, dl_t=0.75, rv=rv, ch=ch, hz_mix=hz, hz1=12, hz2=7)
        add(name, f)

    def bell(name, semi=19, d=2.4, cut=5200, comb=0.3, rv=0.55, hz=0.0, tune='12 tet', b='bell', lvl=0.35):
        def f():
            p = Patch().tune(tune).osc_a('bell', 2, 12, 0.6, lvl=0.7).osc_b(b, 1, semi=semi, lvl=lvl).filt('lp12', cut, 0.14).set(comb=comb).amp(0.002, d, 0.0, d * 0.6)
            return p.fx(hz_mix=hz, hz1=12, hz2=-12, dl=0.2, dl_t=1.0, dl_fb=0.4, rv=rv, rv_size=0.8)
        add(name, f)

    def kick(name, f0=0.55, d=0.28, drive=0.4, click=0.2, wave='sine', amt=0.8, ev=0.1, sub=0.5):
        def f():
            p = Patch().osc_a(wave, 1, lvl=0.9).set(sub=sub, noise=click, noise__c=0.5).filt('lp24', 3000, 0.1, drive).amp(0.001, d, 0.0, 0.05)
            p.mseg(1, ev, [(0.0, 1.0), (0.2, 0.25), (1.0, 0.0)], 0, 1).route('m1', 'pit', amt)
            return p.fx(rv=0.02)
        add(name, f)

    def hat(name, d=0.07, hp=7000, tone=0.3, bp=False):
        def f():
            p = Patch().osc_a('pulse', 1, lvl=tone * 0.5, warp=0.5).osc_b('pulse', 1, fine=37, lvl=tone * 0.5).mix('xor', 0.6).set(noise=0.9, noise__c=0.85)
            p.filt('bp' if bp else 'hp', hp, 0.2, 0.2).amp(0.001, d, 0.0, 0.03)
            return p.fx(rv=0.08)
        add(name, f)

    def fx(name, f):
        add(name, f)

    # ── Sytrus-style: pads ─────────────────────────────────────────────────
    pad('Classic Trance Pad', 'saw', 5, 22, 2400, a=0.35, r=1.2, gate=0.0, ph=0.15)
    pad('Classic Trance Pad Two', 'saw', 4, 28, 3600, a=0.2, r=1.0, b='saw', semi=7, ch=0.6)
    pad('Dark Pad One', 'saw', 4, 16, 900, a=1.0, r=2.0, b='organ', semi=-12, rv=0.6, drift=0.6)
    pad('Dark Pad Two', 'spectral', 3, 12, 700, a=1.4, r=2.5, b='saw', semi=-12, rv=0.7, hz=0.2, hz1=-12, hz2=-5)
    pad('Dark Pad Three', 'saw', 6, 30, 1100, a=0.8, r=2.0, b='square', semi=-12, ftype='lp24', lfo=0.12)
    pad('Dreamer Pad', 'tri', 4, 14, 3400, a=0.9, r=2.0, b='saw', semi=12, ch=0.7, rv=0.6, ph=0.3)
    pad('Dreamer Pad Wide', 'saw', 6, 26, 4200, a=0.7, r=1.8, b='tri', semi=19, ch=0.8, rv=0.65, hz=0.25)
    pad('Earth Pad', 'organ', 3, 10, 1500, a=1.2, r=2.2, b='tri', semi=-12, hum=0.4, drift=0.7, rv=0.5)
    pad('Ether Pad', 'spectral', 4, 18, 5200, a=1.5, r=3.0, b='bell', semi=12, ch=0.6, rv=0.8, lfo=0.1)
    pad('Tender Gated Pad', 'saw', 4, 14, 3200, a=0.01, r=0.15, gate=4.67, ch=0.3, rv=0.35)
    pad('Pedro Gated Pad', 'saw', 5, 20, 2600, a=0.01, r=0.12, b='square', semi=0, gate=7.0, rv=0.3)
    pad('Choir Pad Classic', 'spectral', 4, 16, 1700, a=0.7, r=1.8, b='organ', semi=0, ch=0.6, rv=0.7)
    pad('Oldskool Choir Pad', 'spectral', 3, 12, 2300, a=0.35, r=1.0, b='organ', semi=12, ch=0.5, rv=0.5, hz=0.15)
    pad('Polar Pad', 'tri', 4, 20, 5600, a=1.2, r=2.2, b='saw', semi=12, ch=0.6, rv=0.7, noise=0.1, drift=0.5)
    pad('Nebula Pad', 'saw', 5, 24, 1800, a=1.6, r=3.0, b='bell', semi=7, rv=0.8, hz=0.3, hz1=12, hz2=19, lfo=0.09)
    pad('Rainy Day Pad', 'tri', 3, 14, 2000, a=0.9, r=2.0, b='saw', semi=-12, noise=0.15, rv=0.65, ph=0.3, drift=0.7)
    pad('Spacey Pad', 'saw', 5, 20, 3000, a=1.0, r=2.4, b='saw', semi=7, ph=0.7, ch=0.5, rv=0.7, hz=0.2)
    pad('Soft Pad', 'tri', 3, 8, 2200, a=0.6, r=1.4, b='sine', semi=12, ch=0.4, rv=0.4)
    pad('Strange Pad', 'bell', 3, 18, 3400, a=0.7, r=1.8, b='spectral', semi=5, rv=0.6, hz=0.35, hz1=-7, hz2=12, lfo=0.2)
    pad('Netherworld Pad', 'saw', 6, 38, 650, a=1.8, r=3.5, b='square', semi=-12, ftype='lp24', rv=0.85, hz=0.3, hz1=-12, hz2=-24)
    pad('Monk Pad', 'spectral', 2, 6, 1300, a=1.0, r=2.4, b='organ', semi=-12, hum=0.3, rv=0.7, drift=0.6)
    pad('Fire Pad', 'saw', 5, 34, 4800, a=0.5, r=1.4, b='saw', semi=12, ftype='lp12', ph=0.4, ch=0.5, rv=0.5, lfo=0.3)
    pad('Heavy Pad', 'saw', 7, 32, 2000, a=0.4, r=1.2, b='square', semi=-12, ftype='lp24', rv=0.4)
    pad('Pad of Many', 'organ', 8, 40, 3800, a=0.6, r=1.6, b='saw', semi=12, ch=0.7, rv=0.55)
    pad('Electric Pad', 'saw', 4, 18, 3100, a=0.25, r=0.9, b='pulse', semi=7, ph=0.55, ch=0.4, rv=0.3)
    pad('Organ Pad', 'organ', 4, 10, 2800, a=0.4, r=1.0, b='organ', semi=12, ch=0.5, rv=0.4, hum=0.2)

    # ── leads ───────────────────────────────────────────────────────────────
    lead('Hardstyle Lead', 'saw', 7, 40, 7500, b='square', semi=12, mode='sync', amt=0.55, res=0.2, dl=0.2, rv=0.2, hz=0.2)
    lead('Hardstyle Lead Tuned', 'saw', 5, 18, 6500, b='saw', semi=7, hz=0.3, hz1=12, hz2=7, dl=0.15)
    lead('Hardstyle Lead Two', 'square', 5, 30, 8200, b='saw', semi=12, mode='sync', amt=0.7, warp=0.2)
    lead('Simple Trance Lead', 'saw', 3, 12, 7000, b='saw', semi=0, fenv=0.2, dl=0.3, rv=0.3)
    lead('Hoover Dark', 'saw', 6, 44, 3200, b='saw', semi=-12, mode='pm', amt=0.4, glide=0.25, vib=0.02, fenv=0.3, rv=0.3)
    lead('Hoover Heaven', 'saw', 7, 52, 5200, b='saw', semi=-12, mode='pm', amt=0.35, glide=0.3, vib=0.025, ch=0.5, rv=0.45, hz=0.2)
    lead('Hoover Jump', 'saw', 5, 48, 4400, b='square', semi=-12, mode='pm', amt=0.5, glide=0.18, vib=0.03, dl=0.2)
    lead('Hoover Epic', 'saw', 7, 60, 4800, b='saw', semi=-12, mode='pm', amt=0.45, glide=0.3, ch=0.6, rv=0.55, hz=0.35)
    lead('Glass Lead With Bell', 'tri', 3, 8, 8000, b='bell', semi=12, lvl=0.5, dl=0.3, rv=0.4)
    lead('Dance Lead Phobia', 'saw', 5, 24, 8800, b='pulse', semi=12, warp=0.2, hz=0.3, dl=0.25)
    lead('Retro Lead', 'square', 2, 8, 5200, b='saw', semi=0, res=0.25, vib=0.015, dl=0.3, rv=0.2)
    lead('Spacer Lead', 'saw', 4, 20, 6200, b='bell', semi=7, mode='ring', amt=0.3, dl=0.4, rv=0.5, hz=0.3)
    lead('Funky Lead', 'pulse', 1, 0, 3800, b='saw', semi=0, mode='add', warp=0.35, res=0.35, fenv=0.45, dl=0.2, rv=0.15)
    lead('Shoop Lead', 'saw', 3, 14, 4600, b='square', semi=12, mode='xor', amt=0.3, glide=0.2, dl=0.3)
    lead('Dubble Lead', 'saw', 2, 10, 5400, b='saw', semi=0, ch=0.35, dl=0.5, rv=0.3)
    lead('Happy Hardcore Lead', 'saw', 7, 36, 12000, b='saw', semi=12, hz=0.4, hz1=12, hz2=19, ch=0.4, dl=0.25)
    lead('Panama Synth', 'saw', 5, 28, 6800, b='square', semi=12, ch=0.4, dl=0.3, rv=0.3)
    lead('Panama Synth Four', 'saw', 6, 32, 4600, b='saw', semi=7, ch=0.5, rv=0.4, hz=0.2)
    lead('Super Synth', 'saw', 7, 34, 10000, b='saw', semi=12, hz=0.3, dl=0.25, rv=0.3, ch=0.3)
    lead('Super Synth Hard', 'saw', 5, 30, 6000, b='square', semi=0, res=0.3, mode='sync', amt=0.5)
    lead('Perfecto Synth', 'saw', 4, 22, 5000, b='saw', semi=12, fenv=0.3, dl=0.3, ch=0.3, rv=0.35)
    lead('Heard It Synth', 'pulse', 3, 14, 4200, b='saw', semi=7, warp=0.25, ch=0.4, dl=0.25)
    lead('Hard Synth', 'saw', 4, 26, 3400, b='square', semi=0, res=0.3, mode='xor', amt=0.3)
    lead('Dirty Lead', 'saw', 4, 30, 2800, b='square', semi=-12, mode='ring', amt=0.4, res=0.3)
    lead('Screaming Electro', 'saw', 3, 20, 2400, b='saw', semi=7, mode='pm', amt=0.6, res=0.4, fenv=0.5, dl=0.3)

    # ── basses ──────────────────────────────────────────────────────────────
    bass('Bass Donk', 'sine', 380, 0.2, 0.45, sub=0.6, b='saw', lvl=0.35, boct=0, d=0.35, s=0.4, env=0.5, ev=0.16, glide=0.12)
    bass('Bass Donk Hard', 'square', 520, 0.3, 0.5, sub=0.5, b='saw', lvl=0.45, boct=0, d=0.3, s=0.3, env=0.6, ev=0.14)
    bass('Offbeat Bass Two', 'saw', 560, 0.2, 0.25, sub=0.5, b='saw', lvl=0.45, d=0.3, s=1.0, env=0.2, ev=0.36)
    bass('Offbeat Bass Three', 'saw', 700, 0.3, 0.3, sub=0.45, b='square', d=0.25, s=0.9, env=0.35, ev=0.3)
    bass('Heavy Saw Bass', 'saw', 900, 0.25, 0.4, sub=0.4, b='saw', lvl=0.6, n=3, det=14, env=0.3)
    bass('Fuzzy Synth Bass', 'saw', 780, 0.3, 0.7, sub=0.35, b='square', lvl=0.5, mode='xor', env=0.35)
    bass('Sine Bass', 'sine', 600, 0.05, 0.1, sub=0.5, b='sine', lvl=0.0, env=0.0, s=1.0)
    bass('Mega Bass', 'saw', 520, 0.3, 0.5, sub=0.65, b='square', lvl=0.55, n=2, det=8, env=0.4)
    bass('Fallout Bass', 'saw', 420, 0.35, 0.55, sub=0.55, b='saw', lvl=0.5, env=0.5, ev=0.4, glide=0.1, hz=0.2)
    bass('Punch Bass', 'square', 700, 0.25, 0.3, sub=0.5, b='saw', lvl=0.4, boct=0, d=0.18, s=0.4, env=0.55, ev=0.14)
    bass('Electric Bass', 'tri', 1500, 0.15, 0.15, sub=0.2, b='saw', lvl=0.3, boct=0, d=0.5, s=0.35, env=0.45, ev=0.3, warp=0.15)
    bass('Bass Guitar Pluck', 'saw', 1300, 0.2, 0.15, sub=0.2, b='pulse', lvl=0.35, boct=0, d=0.45, s=0.25, env=0.55, ev=0.3)
    bass('Fretless Bass', 'tri', 1100, 0.15, 0.1, sub=0.25, b='sine', lvl=0.3, boct=0, d=0.7, s=0.5, env=0.2, glide=0.1)
    bass('Flute Bass', 'sine', 1400, 0.1, 0.05, sub=0.25, b='tri', lvl=0.35, boct=1, d=0.5, s=0.6, env=0.1)
    bass('Circulating Bass', 'saw', 640, 0.35, 0.35, sub=0.45, b='saw', lvl=0.4, env=0.2, wob=3.0)
    bass('Nasty Bass', 'saw', 820, 0.4, 0.65, sub=0.35, b='pulse', lvl=0.5, mode='xor', env=0.5, ev=0.3, warp=0.3)
    bass('Knarzy Bass', 'saw', 540, 0.45, 0.6, sub=0.4, b='square', lvl=0.55, mode='ring', env=0.45)
    bass('Dub Steppy Bass', 'saw', 520, 0.45, 0.35, sub=0.55, b='square', d=0.45, s=0.8, env=0.2, wob=2.0, rv=0.1)
    bass('Dub Steppy Bass Two', 'square', 460, 0.5, 0.3, sub=0.6, d=0.5, s=0.8, env=0.1, wob=1.5, rv=0.12)
    bass('Greasy Wobble', 'saw', 520, 0.5, 0.5, sub=0.4, b='saw', lvl=0.6, n=2, det=10, env=0.0, wob=4.0)
    bass('Basic Wobble', 'saw', 700, 0.4, 0.35, sub=0.45, env=0.0, wob=3.0)
    bass('Neuro Bass', 'saw', 450, 0.5, 0.7, sub=0.3, b='saw', lvl=0.6, n=3, det=22, mode='pm', env=0.4, wob=1.4, hz=0.2)
    bass('Tunnel Bass', 'saw', 360, 0.45, 0.45, sub=0.55, b='saw', lvl=0.4, env=0.0, wob=0.8, hz=0.3)
    bass('Space Bass', 'sine', 420, 0.3, 0.25, sub=0.5, b='tri', lvl=0.5, boct=0, env=0.4, ev=0.6, hz=0.3, rv=0.2)
    bass('Bajo Growl One', 'saw', 500, 0.5, 0.6, sub=0.4, b='square', mode='ring', env=0.1, wob=2.4, warp=0.2)
    bass('Bajo Growl Laser', 'saw', 620, 0.45, 0.55, sub=0.35, b='saw', mode='pm', env=0.6, ev=0.5, wob=0.0)
    bass('Bajo Psy', 'saw', 460, 0.4, 0.4, sub=0.4, b='saw', lvl=0.4, d=0.14, s=0.0, env=0.55, ev=0.12)
    bass('Bajo Melbourne', 'saw', 580, 0.35, 0.5, sub=0.4, b='square', lvl=0.55, n=2, det=12, env=0.5, ev=0.3, glide=0.15)
    bass('Bajo Trance', 'saw', 640, 0.3, 0.3, sub=0.45, b='saw', lvl=0.5, d=0.2, s=0.8, env=0.35, ev=0.2)
    bass('Bajo Techno', 'square', 560, 0.4, 0.35, sub=0.4, b='pulse', lvl=0.4, boct=0, d=0.16, s=0.2, env=0.5, ev=0.15, warp=0.3)
    bass('Bajo Sweat', 'saw', 400, 0.5, 0.45, sub=0.5, b='saw', lvl=0.4, env=0.0, wob=1.0, ph=0.4)
    bass('Analog Bass One', 'saw', 700, 0.3, 0.3, sub=0.4, b='saw', lvl=0.45, boct=0, d=0.3, s=0.7, env=0.35)
    bass('Seq Or Die Bass', 'pulse', 800, 0.4, 0.3, sub=0.3, b='saw', lvl=0.4, boct=0, d=0.1, s=0.0, env=0.6, ev=0.1, warp=0.4)
    bass('Face Eater', 'saw', 380, 0.55, 0.75, sub=0.35, b='square', lvl=0.6, mode='xor', n=3, det=24, env=0.0, wob=3.4)

    # ── arps and sequences ──────────────────────────────────────────────────
    arp('Knarky Arp One', 'pulse', 3500, 0.15, 'saw', 7, mode='xor')
    arp('Knarky Arp Two', 'saw', 2800, 0.18, 'pulse', 12, mode='ring', dl=0.45)
    arp('Knarky Arp Three', 'square', 4200, 0.12, 'saw', 5, mode='pm', warp=0.2)
    arp('Anero Synth Arp', 'saw', 3000, 0.2, 'square', 12, n=2, ch=0.3)
    arp('Slow Lizzy Arp', 'tri', 2400, 0.35, 'saw', 7, dl=0.5, dlt=0.75, rv=0.4)
    arp('Peace Synth Arp', 'tri', 5000, 0.22, 'bell', 12, lvl=0.4, rv=0.5, ch=0.3)
    arp('Poltergeist Arp', 'pulse', 1800, 0.2, 'bell', 6, mode='ring', hz=0.3, dl=0.5, rv=0.5)
    arp('Special Arp', 'saw', 3600, 0.14, 'pulse', 12, warp=0.5, hz=0.2)
    arp('Tiny Arp', 'pulse', 6500, 0.09, 'sine', 12, warp=0.6, rv=0.15, dl=0.3)
    arp('Dreamers Synth Arp', 'saw', 3800, 0.2, 'tri', 12, n=3, ch=0.5, rv=0.45)
    arp('Tronic Arp', 'square', 3000, 0.13, 'saw', 0, mode='sync', warp=0.0, dl=0.35)
    arp('Cubist Arp', 'pulse', 2600, 0.16, 'pulse', 7, warp=0.7, mode='xor', dl=0.45)
    arp('Zombitronic Arp', 'saw', 1900, 0.2, 'square', -12, mode='ring', hz=0.25, dl=0.5, rv=0.4)
    arp('Machine Wriggle Arp', 'pulse', 3200, 0.1, 'saw', 12, mode='pm', warp=0.4)
    arp('Nyan Sequence', 'square', 5600, 0.18, 'tri', 12, dl=0.3, dlt=0.375, rv=0.2)
    arp('Plankton Sequence', 'tri', 4000, 0.15, 'bell', 12, dl=0.5, rv=0.45, ch=0.3)
    arp('Filter Sequence', 'saw', 1200, 0.2, 'saw', 7, res=0.45, dl=0.35)
    arp('Bass Machine Sequence', 'saw', 900, 0.14, 'square', -12, mode='xor', res=0.4, dl=0.2, rv=0.1)

    # ── keys, bells, organs ─────────────────────────────────────────────────
    keys('Devils Piano', 'bell', 2, 5, 5200, d=1.8, s=0.1, b='tri', semi=19, lvl=0.3, ph=0.0, ch=0.2, rv=0.35, comb=0.2)
    keys('Devils Piano Low', 'bell', 2, 5, 2800, d=2.0, s=0.15, b='saw', semi=12, lvl=0.25, ph=0.0, ch=0.2, rv=0.4, comb=0.15)
    keys('Heavens Piano', 'bell', 3, 7, 6500, d=2.2, s=0.2, b='sine', semi=12, lvl=0.35, rv=0.55, ch=0.3)
    keys('Real Piano', 'tri', 2, 4, 4200, d=1.5, s=0.08, b='bell', semi=19, lvl=0.25, ph=0.0, ch=0.15, rv=0.3, comb=0.12)
    keys('Broken Piano', 'bell', 2, 20, 3000, d=1.2, s=0.05, b='pulse', semi=7, ph=0.0, ch=0.3, rv=0.35, mode='xor')
    keys('Wannabe Piano', 'tri', 1, 3, 3800, d=1.2, s=0.05, b='sine', semi=12, ph=0.0, ch=0.1, rv=0.25)
    keys('Moonlight EP', 'bell', 2, 4, 3600, d=1.4, s=0.3, b='sine', semi=12, ph=0.45, ch=0.5, rv=0.4)
    keys('Rhodes Dream', 'bell', 1, 3, 3200, d=1.6, s=0.35, b='tri', semi=12, ph=0.35, ch=0.55, rv=0.35)
    keys('Hammond Drawbar', 'organ', 3, 6, 6000, d=0.5, s=1.0, b='organ', semi=12, lvl=0.5, ph=0.0, ch=0.45, rv=0.2, rel=0.08)
    keys('Hammond Two', 'organ', 2, 8, 5000, d=0.5, s=1.0, b='organ', semi=19, lvl=0.45, ph=0.1, ch=0.6, rv=0.25, rel=0.1)
    keys('Dirty Organ', 'organ', 3, 10, 3000, d=0.5, s=1.0, b='square', semi=12, lvl=0.35, mode='xor', ch=0.4, rv=0.2, rel=0.1)
    keys('Cathedral Orgel', 'organ', 4, 8, 4200, d=0.5, s=1.0, b='organ', semi=-12, lvl=0.5, ph=0.0, ch=0.3, rv=0.8, rel=0.5)
    keys('Church Organ', 'organ', 3, 6, 3600, d=0.5, s=1.0, b='organ', semi=19, lvl=0.45, ph=0.0, ch=0.2, rv=0.85, rel=0.6)
    keys('Steampunk Organ', 'organ', 2, 16, 2400, d=0.5, s=0.9, b='saw', semi=-12, lvl=0.3, ph=0.2, ch=0.5, rv=0.45, rel=0.2, hum=0.2)
    keys('Accordiola', 'saw', 2, 14, 2800, d=0.5, s=0.95, b='pulse', semi=0, lvl=0.5, ph=0.0, ch=0.5, rv=0.3, rel=0.12)
    keys('Clav', 'pulse', 1, 4, 3200, d=0.4, s=0.1, b='saw', semi=12, lvl=0.25, ph=0.0, ch=0.1, rv=0.15, comb=0.25)
    keys('Harp of Illusion', 'tri', 2, 6, 5500, d=2.0, s=0.0, b='bell', semi=12, lvl=0.3, ph=0.0, ch=0.45, rv=0.6, comb=0.35)
    bell('Church Bell Toll', 14, 3.2, 4200, 0.3, 0.75)
    bell('Dance Bell', 12, 1.0, 6500, 0.15, 0.3)
    bell('Bells From Distance', 19, 3.0, 3200, 0.25, 0.85, hz=0.15)
    bell('Fairy Bells', 24, 2.2, 8000, 0.2, 0.65)
    bell('Ice Bells', 19, 2.6, 7000, 0.3, 0.7, hz=0.2)
    bell('Gong Hit', 7, 4.0, 2600, 0.45, 0.8, b='spectral', lvl=0.5)
    bell('Crystal Sphere', 12, 2.8, 6200, 0.2, 0.7, tune='19 edo')
    bell('Labyrinth Bell', 5, 3.0, 3000, 0.4, 0.7, tune='slendro')

    # ── strings, winds, choir ───────────────────────────────────────────────
    pad('String Orkestro', 'saw', 5, 20, 3600, a=0.3, r=0.8, b='saw', semi=0, ch=0.7, rv=0.35)
    pad('Symphonic Strings', 'saw', 6, 24, 3200, a=0.4, r=1.0, b='saw', semi=12, ch=0.85, rv=0.5, ph=0.1)
    pad('Lazy String', 'saw', 4, 26, 2200, a=0.8, r=1.2, b='tri', semi=0, ch=0.6, rv=0.4, drift=0.7)
    pad('Dramatic Strings', 'saw', 6, 30, 2800, a=0.15, r=0.7, b='saw', semi=-12, ftype='lp24', ch=0.6, rv=0.5, rise=1.2)
    lead('Basson Reed', 'pulse', 1, 0, 1600, b='saw', semi=-12, lvl=0.4, res=0.2, a=0.05, glide=0.05, dl=0.0, rv=0.2, warp=0.3, ch=0.1)
    lead('Flutes Breath', 'tri', 1, 0, 6000, b='sine', semi=12, lvl=0.3, a=0.08, vib=0.012, dl=0.0, rv=0.35, ch=0.1)
    lead('Simple Harmonica', 'pulse', 2, 8, 3800, b='saw', semi=12, lvl=0.25, a=0.04, vib=0.01, dl=0.0, rv=0.25, ch=0.3, warp=0.4)
    lead('Train Horn Mess', 'saw', 3, 40, 1800, b='square', semi=-5, lvl=0.6, res=0.3, dl=0.0, rv=0.3, ch=0.1, mode='pm', amt=0.3)

    # ── stabs ──────────────────────────────────────────────────────────────
    stab('Stab Laser Sword', 'saw', 2, 10, 4200, 0.35, b='saw', semi=19, env=0.7, mode='pm', dl=0.35)
    stab('Stab Fireworks', 'saw', 4, 20, 3800, 0.5, b='bell', semi=12, env=0.6, rv=0.5, dl=0.3, hz=0.25)
    stab('Stab Dark Noise', 'saw', 3, 24, 1200, 0.4, b='square', semi=-12, env=0.45, rv=0.5, mode='xor')
    stab('Stab Dinosaur Walk', 'saw', 2, 30, 900, 0.5, b='saw', semi=-7, env=0.55, rv=0.35)
    stab('Stab Unlocked', 'pulse', 3, 14, 2400, 0.28, b='saw', semi=7, env=0.5, dl=0.3)
    stab('Stab Broken TV', 'square', 2, 18, 2000, 0.3, b='saw', semi=5, env=0.5, mode='ring', hz=0.3, dl=0.3)
    stab('Stab Buggy', 'saw', 3, 12, 3000, 0.22, b='pulse', semi=12, env=0.6, dl=0.25, ch=0.3)
    stab('Stab Eye', 'saw', 3, 16, 1800, 0.3, b='tri', semi=19, env=0.5, rv=0.4, hz=0.2)

    # ── drums and percussion ────────────────────────────────────────────────
    kick('Kick Basic', d=0.32, drive=0.3, click=0.15)
    kick('Kick Building Site', d=0.4, drive=0.7, click=0.35, amt=0.9, wave='tri')
    kick('Kick Nu Style', d=0.34, drive=0.55, click=0.3, amt=0.85, ev=0.08)
    kick('Kick 808 Long', d=0.9, drive=0.35, click=0.05, amt=0.5, ev=0.06, sub=0.7)
    kick('Kick Trance', d=0.3, drive=0.4, click=0.25, amt=0.8, ev=0.09)
    kick('Kick Psy', d=0.22, drive=0.5, click=0.3, amt=0.9, ev=0.06)
    kick('Hardcore Kick', d=0.45, drive=0.95, click=0.35, amt=0.9, ev=0.1, wave='tri')
    kick('Kick Machine', d=0.26, drive=0.45, click=0.2, amt=0.75, ev=0.1, wave='tri')
    hat('Hihat Closed', 0.05, 8000)
    hat('Hihat Open', 0.35, 7000)
    hat('Perc Metal', 0.25, 4500, 0.6, True)
    hat('Perc Snap', 0.09, 3000, 0.5, True)

    def snare():
        return (Patch().osc_a('tri', 1, lvl=0.6).set(noise=0.7, noise__c=0.6).filt('bp', 2400, 0.2, 0.3).amp(0.001, 0.2, 0.0, 0.05)
                .mseg(1, 0.07, [(0.0, 1.0), (0.3, 0.1), (1.0, 0.0)], 0, 1).route('m1', 'pit', 0.5).fx(rv=0.12))
    fx('Snare Thin', snare)

    def clap():
        return (Patch().osc_a('pulse', 1, lvl=0.0).set(noise=1.0, noise__c=0.6).filt('bp', 1500, 0.3, 0.25).amp(0.001, 0.25, 0.0, 0.1)
                .mseg(1, 0.3, [(0.0, 1.0), (0.05, 0.1), (0.1, 0.9), (0.15, 0.1), (0.2, 0.7), (0.3, 0.0), (1.0, 0.0)], 0, 0).route('m1', 'amp', -0.7).fx(rv=0.25))
    fx('Clap Classic', clap)

    def moon_drum():
        return (Patch().osc_a('sine', 1, lvl=0.8).osc_b('bell', 1, semi=7, lvl=0.3).filt('lp12', 2000, 0.15).amp(0.001, 0.7, 0.0, 0.3)
                .mseg(1, 0.2, decay_env(0.2), 0, 1).route('m1', 'pit', 0.3).fx(rv=0.4, rv_size=0.8))
    fx('Moon Drum', moon_drum)

    # ── effects and textures ────────────────────────────────────────────────
    def helicopter():
        return (Patch().osc_a('saw', 1, lvl=0.2).set(noise=0.8, noise__c=0.2).filt('bp', 500, 0.3, 0.1).amp(0.2, 0.5, 1.0, 0.6)
                .lfo(1, 9.0, 'square').route('l1', 'amp', 0.7).route('l1', 'cut', 0.3).fx(rv=0.3))
    fx('Helicopter', helicopter)

    def motor(up):
        pts = [(0.0, 0.0), (1.0, 1.0)] if up else [(0.0, 1.0), (1.0, 0.0)]

        def f():
            return (Patch().osc_a('saw', 2, 14, lvl=0.7).osc_b('square', 1, oct=-1, lvl=0.4).filt('lp24', 1500, 0.35, 0.4).amp(0.02, 1.0, 1.0, 0.4)
                    .mseg(1, 3.0, pts, 0, 1).route('m1', 'pit', 0.8).route('m1', 'cut', 0.3).fx(rv=0.15))
        return f
    fx('Motor Going Up', motor(True))
    fx('Motor Going Down', motor(False))

    def rain_drops():
        return (Patch().osc_a('sine', 1, lvl=0.6).osc_b('bell', 1, semi=19, lvl=0.3).filt('lp12', 5000, 0.2).amp(0.001, 0.12, 0.0, 0.2)
                .lfo(1, 6.0, 's&h').route('l1', 'pit', 0.35).fx(dl=0.5, dl_t=0.375, dl_fb=0.55, rv=0.55, rv_size=0.8))
    fx('Rain Drops', rain_drops)

    def broken_tv():
        return (Patch().osc_a('saw', 1, lvl=0.2).set(noise=0.7, noise__c=0.8, comb=0.4).filt('bp', 3200, 0.45, 0.4).amp(0.01, 0.4, 0.7, 0.3)
                .lfo(1, 13.0, 's&h').route('l1', 'cut', 0.4).route('l1', 'amp', 0.3).fx(hz_mix=0.2, hz1=12, hz2=-12, rv=0.2))
    fx('Broken TV FX', broken_tv)

    def rise_of_terror():
        return (Patch().osc_a('saw', 6, 44, 1.0, lvl=0.7).osc_b('square', 1, semi=-12, lvl=0.4).filt('lp24', 500, 0.35, 0.3).amp(0.5, 1.0, 1.0, 1.5)
                .mseg(1, 6.0, rise_env(), 0, 2).route('m1', 'cut', 0.6).route('m1', 'pit', 0.2).fx(hz_mix=0.3, hz1=12, hz2=19, rv=0.6, rv_size=0.85))
    fx('Rise of Terror', rise_of_terror)

    def drop_fx():
        return (Patch().osc_a('saw', 3, 30, 1.0, lvl=0.6).set(noise=0.3, noise__c=0.6).filt('lp24', 8000, 0.3, 0.2).amp(0.01, 1.0, 1.0, 0.6)
                .mseg(1, 2.5, [(0.0, 1.0), (1.0, 0.0)], 0, 1).route('m1', 'pit', 0.75).route('m1', 'cut', 0.4).fx(rv=0.4, rv_size=0.8))
    fx('Drop FX', drop_fx)

    def power_up():
        return (Patch().osc_a('square', 1, lvl=0.7).osc_b('saw', 1, semi=7, lvl=0.3).filt('lp12', 6000, 0.2).amp(0.002, 0.7, 0.0, 0.3)
                .mseg(1, 0.6, [(0.0, 0.0), (0.5, 0.6), (1.0, 1.0)], 0, 1).route('m1', 'pit', 0.45).fx(dl=0.3, dl_t=0.375, rv=0.25))
    fx('Power Up', power_up)

    def blue_screen():
        return (Patch().osc_a('square', 2, 10, lvl=0.6).osc_b('square', 1, semi=1, lvl=0.5).mix('ring', 0.6).filt('lp12', 3000, 0.3, 0.4).amp(0.005, 0.5, 0.9, 0.3)
                .lfo(1, 7.0, 'square').route('l1', 'amp', 0.4).fx(rv=0.2))
    fx('Blue Screen', blue_screen)

    def haunted_place():
        return (Patch().osc_a('spectral', 3, 20, 0.9, lvl=0.5).osc_b('bell', 1, semi=6, lvl=0.35).filt('bp', 1400, 0.3, 0.1).set(noise=0.15, noise__c=0.7, drift=0.9).amp(1.2, 1.0, 1.0, 3.0)
                .lfo(2, 0.13).route('l2', 'cut', 0.3).route('l2', 'awv', 0.25).fx(hz_mix=0.3, hz1=-12, hz2=-5, ch=0.4, rv=0.85, rv_size=0.9))
    fx('Haunted Place', haunted_place)

    def ice_rain():
        return (Patch().osc_a('bell', 2, 16, 0.8, lvl=0.6).osc_b('sine', 1, semi=24, lvl=0.3).filt('hp', 1200, 0.2, 0.1).amp(0.002, 0.6, 0.0, 1.2)
                .lfo(1, 5.0, 's&h').route('l1', 'pit', 0.3).fx(hz_mix=0.3, hz1=12, hz2=24, dl=0.5, dl_t=0.375, dl_fb=0.6, rv=0.7, rv_size=0.9))
    fx('Ice Rain', ice_rain)

    def lynchian():
        return (Patch().osc_a('saw', 2, 40, 1.0, oct=-1, lvl=0.5).set(hum=0.7, noise=0.25, noise__c=0.3, drift=1.0).filt('lp12', 420, 0.3, 0.3).amp(2.0, 1.0, 1.0, 4.0)
                .lfo(1, 0.07).route('l1', 'cut', 0.3).fx(hz_mix=0.25, hz1=-12, hz2=-24, ch=0.5, rv=0.9, rv_size=0.95))
    fx('Lynchian Texture', lynchian)

    def magic_swamp():
        return (Patch().osc_a('bell', 3, 18, 0.9, lvl=0.5).osc_b('tri', 2, semi=7, lvl=0.35).filt('lp12', 2200, 0.35).set(noise=0.1, noise__c=0.5, comb=0.3).amp(0.8, 1.0, 0.9, 2.0)
                .lfo(2, 0.35).route('l2', 'pit', 0.04).route('l2', 'cut', 0.25).fx(ph=0.5, ph_rate=0.12, ch=0.5, rv=0.8, rv_size=0.9))
    fx('Magic Swamp', magic_swamp)

    def steam_starship():
        return (Patch().osc_a('saw', 4, 26, 1.0, oct=-1, lvl=0.5).set(noise=0.5, noise__c=0.35).filt('bp', 700, 0.4, 0.2).amp(1.0, 1.0, 1.0, 1.5)
                .lfo(1, 2.2, 'saw').route('l1', 'cut', 0.35).route('l1', 'amp', 0.3).fx(ph=0.4, rv=0.5, rv_size=0.8))
    fx('Steam Starship', steam_starship)

    def snake_stop():
        return (Patch().osc_a('saw', 2, 10, lvl=0.7).osc_b('square', 1, lvl=0.35).filt('lp24', 2400, 0.35, 0.3).amp(0.003, 0.9, 0.0, 0.2)
                .mseg(1, 0.7, [(0.0, 0.0), (1.0, 1.0)], 0, 1).route('m1', 'pit', -0.9).route('m1', 'cut', -0.4).fx(rv=0.3))
    fx('Snake Stop', snake_stop)

    def space_distortion():
        return (Patch().osc_a('saw', 3, 30, 1.0, lvl=0.6).osc_b('saw', 1, semi=7, lvl=0.4).mix('xor', 0.5).filt('lp12', 3600, 0.3, 0.8).amp(0.2, 1.0, 1.0, 1.0)
                .lfo(1, 0.3).route('l1', 'amt', 0.4).fx(hz_mix=0.3, hz1=-12, hz2=12, dl=0.4, dl_t=1.0, dl_fb=0.55, rv=0.6, rv_size=0.85))
    fx('Space Distortion', space_distortion)

    # ── Harmor-style pads, plucks, synths ───────────────────────────────────
    pad('Atlantis Pad', 'tri', 5, 18, 2400, a=1.1, r=2.4, b='bell', semi=7, ch=0.7, rv=0.75, lfo=0.15, hz=0.2)
    pad('Supersaw Pad', 'saw', 7, 32, 5200, a=0.4, r=1.4, b='saw', semi=12, ch=0.6, rv=0.45, ph=0.2)
    pad('Trance Pad Wash', 'saw', 5, 24, 3800, a=0.6, r=1.8, b='saw', semi=7, ch=0.55, rv=0.55, rise=3.0)
    pad('Starlight Pad', 'bell', 3, 12, 6200, a=1.0, r=2.4, b='spectral', semi=12, ch=0.6, rv=0.75, hz=0.25, hz1=12, hz2=19)
    pad('Aquarius Pad', 'tri', 4, 16, 3000, a=0.9, r=2.0, b='sine', semi=12, ch=0.8, rv=0.65, ph=0.4, lfo=0.2)
    pad('Sunroom Pad', 'saw', 4, 14, 3600, a=0.7, r=1.6, b='tri', semi=12, ch=0.5, rv=0.5, drift=0.5)
    pad('Sherpad', 'spectral', 3, 10, 2400, a=1.0, r=2.0, b='organ', semi=0, hum=0.2, rv=0.6)
    pad('Oblivion Pad', 'saw', 6, 40, 800, a=2.0, r=4.0, b='square', semi=-12, ftype='lp24', rv=0.9, hz=0.3, hz1=-12, hz2=-24)
    pad('Dreamland Pad', 'tri', 5, 22, 4400, a=1.2, r=2.6, b='saw', semi=19, ch=0.75, rv=0.7, ph=0.25)
    pad('Gotham Pad', 'saw', 5, 28, 1000, a=1.2, r=3.0, b='organ', semi=-12, rv=0.7, lfo=0.1, drift=0.7)
    pad('Amber Pad', 'saw', 3, 12, 2600, a=0.7, r=1.6, b='tri', semi=12, ch=0.4, rv=0.45, noise=0.05)
    pad('Mirage Pad', 'bell', 4, 20, 3400, a=0.9, r=2.0, b='saw', semi=7, rv=0.7, hz=0.3, lfo=0.25, ch=0.5)
    pad('Equinox Pad', 'saw', 4, 20, 2200, a=1.4, r=2.8, b='tri', semi=-12, rv=0.7, lfo=0.14, ph=0.3)
    pad('Voice of Mist', 'spectral', 4, 16, 1600, a=1.2, r=2.6, b='organ', semi=12, ch=0.5, rv=0.85, noise=0.12)
    pad('Moving Choir', 'spectral', 4, 18, 2000, a=0.8, r=2.0, b='organ', semi=0, ch=0.7, rv=0.7, lfo=0.3)
    pad('Old Vox', 'spectral', 2, 10, 1700, a=0.5, r=1.4, b='pulse', semi=-12, ch=0.4, rv=0.5, drift=0.6)
    pad('Ahh Choir', 'spectral', 3, 14, 2600, a=0.6, r=1.6, b='organ', semi=12, ch=0.6, rv=0.65)
    pad('Chorus Ensemble', 'saw', 4, 24, 3400, a=0.35, r=1.0, b='saw', semi=0, ch=1.0, rv=0.3)

    pluck('Pluck Mau Style', 'saw', 3, 14, 420, 0.3, b='square', semi=0, env=0.65, dl=0.3, rv=0.3)
    pluck('Pluck Rhodes', 'bell', 1, 3, 3200, 0.9, b='tri', semi=12, env=0.3, ev=0.6, dl=0.0, rv=0.25, ch=0.4, sus=0.15)
    pluck('Pluck Piano E', 'bell', 2, 4, 3600, 1.0, b='tri', semi=19, env=0.4, ev=0.7, dl=0.0, rv=0.3, sus=0.1)
    pluck('Pluck Tropical', 'tri', 1, 0, 2400, 0.4, b='sine', semi=12, env=0.5, comb=0.4, dl=0.35, rv=0.3)
    pluck('Pluck Strobe', 'saw', 2, 8, 520, 0.35, b='saw', semi=12, env=0.7, ev=0.3, dl=0.35, rv=0.3)
    pluck('Pluck Vocal', 'spectral', 2, 8, 1400, 0.4, b='organ', semi=0, env=0.45, rv=0.4, ch=0.3)
    pluck('Pluck Metallic', 'bell', 1, 6, 2800, 0.5, b='pulse', semi=7, env=0.5, comb=0.5, warp=0.4)
    pluck('Pluck Detuned', 'saw', 4, 34, 460, 0.32, b='saw', semi=0, env=0.6, ch=0.5)
    pluck('Pluck Warm', 'tri', 2, 8, 1800, 0.45, b='sine', semi=12, env=0.35, ev=0.5, rv=0.35, dl=0.25)
    pluck('Pluck Sweet', 'saw', 2, 12, 700, 0.3, b='tri', semi=12, env=0.5, rv=0.3, dl=0.35, ch=0.3)
    pluck('Pluck Heaven', 'bell', 2, 8, 4200, 0.9, b='sine', semi=12, env=0.4, ev=0.6, rv=0.55, dl=0.35)
    pluck('Pluck Neutron', 'pulse', 1, 0, 1400, 0.25, b='saw', semi=7, env=0.6, warp=0.45, dl=0.3, rv=0.2)
    pluck('Pluck Space', 'tri', 2, 10, 1600, 0.6, b='bell', semi=12, env=0.45, ev=0.5, dl=0.5, rv=0.55)
    pluck('Strum Chord Pluck', 'saw', 3, 20, 900, 0.55, b='pulse', semi=7, env=0.5, ev=0.45, ch=0.5, rv=0.3)

    lead('Supersaw Lead Two', 'saw', 7, 44, 8000, b='saw', semi=12, lvl=0.5, dl=0.3, rv=0.3, ch=0.35, hz=0.15)
    lead('Hoover Lead Harmor', 'saw', 6, 50, 5000, b='saw', semi=-12, mode='pm', amt=0.4, glide=0.28, vib=0.02, ch=0.5, rv=0.4)
    lead('Dubstep Lead', 'saw', 3, 28, 3200, b='square', semi=-12, mode='ring', amt=0.5, res=0.35, fenv=0.4, dl=0.15)
    lead('Future Bass Lead', 'saw', 7, 46, 11000, b='saw', semi=7, lvl=0.6, hz=0.55, hz1=12, hz2=7, ch=0.5, dl=0.25, rv=0.3)
    lead('Wah Lead', 'saw', 2, 10, 1800, b='pulse', semi=0, res=0.45, fenv=0.6, dl=0.25, rv=0.25, ftype='bp')
    lead('Brass Lead', 'saw', 3, 12, 2400, b='saw', semi=0, res=0.2, a=0.04, fenv=0.5, dl=0.0, rv=0.25, ch=0.2)
    lead('Gamer Lead', 'square', 1, 0, 6500, b='pulse', semi=12, lvl=0.3, res=0.15, a=0.002, dl=0.25, rv=0.15, warp=0.2, ch=0.0)
    lead('Arcade Lead', 'pulse', 1, 0, 8000, b='square', semi=7, lvl=0.3, res=0.15, a=0.002, vib=0.015, dl=0.3, rv=0.15, warp=0.5, ch=0.0)
    lead('Robot Lead', 'saw', 2, 6, 2600, b='saw', semi=1, mode='ring', amt=0.6, res=0.4, dl=0.2, rv=0.2)
    lead('Waspinator Lead', 'saw', 3, 34, 1800, b='square', semi=0, mode='pm', amt=0.55, res=0.45, fenv=0.4, ftype='bp', dl=0.1)
    lead('Monolith Lead', 'saw', 4, 20, 2000, b='saw', semi=-12, lvl=0.6, res=0.25, a=0.02, dl=0.2, rv=0.4, hz=0.25, hz1=-12, hz2=12)

    fx('Classic Rave Stab', lambda: (Patch().osc_a('saw', 6, 40, 1.0, lvl=0.7).osc_b('saw', 3, 26, 0.9, semi=7, lvl=0.5).filt('lp12', 3400, 0.2).amp(0.004, 0.45, 0.2, 0.3)
                                     .mseg(1, 0.5, decay_env(0.5), 0, 1).route('m1', 'cut', 0.5).fx(ch=0.5, dl=0.3, rv=0.35, hz_mix=0.2, hz1=7, hz2=12)))
    stab('Viking Stab', 'saw', 4, 24, 1500, 0.4, b='saw', semi=-12, env=0.5, rv=0.4, ch=0.35)
    stab('Shorty Stab', 'pulse', 1, 0, 3000, 0.1, b='saw', semi=7, env=0.55, dl=0.2, rv=0.2)
    stab('Ploc Stab', 'tri', 1, 0, 2600, 0.12, b='pulse', semi=12, env=0.6, dl=0.3, rv=0.25)
    stab('Stab Fall', 'saw', 3, 16, 2800, 0.5, b='saw', semi=7, env=0.5, dl=0.3)
    lead('Growler Synth', 'saw', 3, 30, 1400, b='square', semi=-12, mode='xor', amt=0.5, res=0.4, fenv=0.5, dl=0.1, rv=0.2)
    lead('Grunge Synth', 'saw', 4, 36, 2200, b='saw', semi=-5, mode='ring', amt=0.4, res=0.3, dl=0.15, rv=0.2)
    lead('Filthy Synth', 'saw', 3, 26, 1700, b='pulse', semi=-12, mode='xor', amt=0.6, res=0.45, warp=0.4, fenv=0.45, dl=0.1)
    lead('Rachel Synth', 'saw', 3, 16, 6000, b='tri', semi=12, lvl=0.35, dl=0.35, rv=0.4, ch=0.45)
    lead('Samsara Synth', 'tri', 3, 12, 4200, b='bell', semi=12, lvl=0.4, dl=0.4, rv=0.55, ch=0.3, tune='pelog')
    pad('Tranquility Pad', 'tri', 3, 10, 3200, a=1.4, r=2.8, b='sine', semi=12, ch=0.5, rv=0.7, drift=0.5)
    pad('Butterfly Pad', 'saw', 4, 20, 4200, a=0.5, r=1.4, b='tri', semi=12, ph=0.6, ch=0.7, rv=0.5, lfo=0.4)
    pad('Space Dust Pad', 'saw', 5, 26, 2800, a=1.0, r=2.4, b='bell', semi=19, noise=0.12, ch=0.5, rv=0.75, hz=0.3)
    fx('8th Note Chords', lambda: (Patch().osc_a('saw', 3, 14, 0.8).osc_b('pulse', 2, 8, semi=7, lvl=0.4).filt('lp12', 2200, 0.25).amp(0.003, 0.25, 0.6, 0.1)
                                   .lfo(1, 8.0, 'square').route('l1', 'amp', 0.35).fx(dl=0.3, dl_t=0.75, rv=0.3, ch=0.3)))
    fx('Ridge Groove', lambda: (Patch().osc_a('saw', 2, 10).osc_b('square', 1, oct=-1, lvl=0.5).filt('lp24', 800, 0.4, 0.3).amp(0.003, 0.2, 0.7, 0.1)
                                .lfo(1, 4.0, 'saw').route('l1', 'cut', 0.45).fx(dl=0.35, dl_t=0.375, dl_fb=0.45, rv=0.2)))

    # ── a few more in the Sytrus "Intro" family ─────────────────────────────
    keys('Intro Sapphire', 'bell', 2, 6, 6200, d=1.6, s=0.2, b='tri', semi=19, lvl=0.3, rv=0.5, ch=0.4)
    keys('Intro Quartz', 'bell', 1, 3, 7000, d=1.2, s=0.1, b='sine', semi=24, lvl=0.35, rv=0.4, ch=0.3, comb=0.2)
    keys('Intro Jade', 'tri', 2, 5, 4600, d=1.4, s=0.2, b='bell', semi=12, lvl=0.35, rv=0.45, ch=0.45)
    pluck('Intro Gold Pluck', 'saw', 2, 10, 900, 0.4, b='tri', semi=12, env=0.55, rv=0.35, dl=0.3, ch=0.3)
    pluck('Intro Friendly Drip', 'sine', 1, 0, 3000, 0.25, b='bell', semi=12, env=0.4, ev=0.3, dl=0.4, rv=0.4)
    pad('Intro Smoothy', 'tri', 3, 12, 3600, a=0.4, r=1.2, b='saw', semi=12, ch=0.6, rv=0.5)
    pad('Intro Water', 'tri', 3, 16, 4400, a=0.8, r=1.8, b='bell', semi=12, ch=0.7, rv=0.7, ph=0.3, lfo=0.3)
    lead('Intro Freakenstein', 'saw', 3, 34, 2800, b='square', semi=-7, mode='ring', amt=0.5, res=0.35, fenv=0.4, dl=0.2, rv=0.3)

    # ── microtonal takes on the factory sounds (Prism's own scales) ─────────
    pad('Pad of Many 31 EDO', 'organ', 6, 18, 3800, a=0.7, r=1.8, b='saw', semi=12, ch=0.7, rv=0.55, tune='31 edo')
    keys('Bell 22 Shruti', 'bell', 2, 8, 5600, d=2.2, s=0.1, b='tri', semi=12, tune='22 edo', rv=0.5)
    pluck('Pluck Just Intonation', 'saw', 2, 6, 700, 0.35, b='tri', semi=12, env=0.5, tune='just 5-limit', rv=0.3)
    pad('Pelog Dreamers', 'tri', 4, 14, 3000, a=0.8, r=2.0, b='bell', semi=12, ch=0.6, rv=0.6, tune='pelog')

    # ── the genre banks (HyperPop, Deep House, Disco, Dance, EDM, Industrial, Atmos & Space, Synthwave, Lo-Fi) ──
    import gen_prism_genre
    gen_prism_genre.register(dict(pad=pad, lead=lead, bass=bass, pluck=pluck, arp=arp, keys=keys, stab=stab, bell=bell, fx=fx), P, add)

    return table
