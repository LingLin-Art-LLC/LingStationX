"""Electronic / Dub / EDM / House / Dance General MIDI set.

A second 128-patch bank: every GM program number has an electronic counterpart (pianos become e-pianos and house
stabs, basses become sub / acid / wobble / reese / neuro, strings and ensembles become supersaw pads, leads become
sync / laser / vowel leads, ...). Bass and lead slots use the Ling Growl presets.

writes  tools/gm_electronic_raw.txt  (sections [n], patch text with real-unit levels)
Then run the level normaliser, which writes the finished files into instruments/Electronic GM/:
    cd ../ling && cargo run --release -p ling-daw --example gm_electronic
"""
import os

from gen_gm import P, RV, CH, DR, DL, fmt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'tools', 'gm_electronic_raw.txt')

E = {}  # program -> (name, spec); spec is a P(...) tuple or ('growl', preset)


def put(n, name, spec):
    E[n] = (name, spec)


def growl(n, name, preset):
    put(n, name, ('growl', preset))


def base(**kw):
    return kw


def pluck(cut=3500, d=0.5, wave=0.67, det=0.3, fenv=0.6, fd=0.2, sub=0.9, fx=None, **kw):
    d_ = dict(wave=wave, detune=det, sub=sub, cut=cut, filt_env=fenv, fa=0.001, fd=fd, fs=0.0, a=0.002, d=d, s=0.0, r=0.15, key_track=0.5, vel_cut=0.5)
    d_.update(kw)
    return P(**d_, fx=fx or [RV(0.2)])


def pad(cut=4500, a=0.6, r=1.2, det=0.8, wave=0.67, sub=0.9, fx=None, **kw):
    d_ = dict(wave=wave, detune=det, sub=sub, cut=cut, a=a, d=0.5, s=1.0, r=r, lfo=0.3, lcut=0.15, key_track=0.4)
    d_.update(kw)
    return P(**d_, fx=fx or [CH(0.5, 0.2), RV(0.35, 0.75)])


def lead(cut=6000, wave=0.67, det=0.4, a=0.01, r=0.15, fx=None, **kw):
    d_ = dict(wave=wave, detune=det, sub=0.9, cut=cut, a=a, d=0.2, s=1.0, r=r, vib=0.12, vdelay=0.4, lfo=5.5, key_track=0.5)
    d_.update(kw)
    return P(**d_, fx=fx or [DL(0.3, 0.35, 0.25), RV(0.2)])


def stab(cut=5000, d=0.3, wave=0.67, det=0.5, fx=None, **kw):
    d_ = dict(wave=wave, detune=det, sub=0.9, cut=cut, filt_env=0.5, fa=0.001, fd=d, fs=0.2, a=0.004, d=d, s=0.1, r=0.12, key_track=0.4)
    d_.update(kw)
    return P(**d_, fx=fx or [DL(0.375, 0.3, 0.2), RV(0.2)])


def fmk(ratio=1.0, index=0.25, d=2.0, fx=None, **kw):
    d_ = dict(fm=1.0, fm_ratio=ratio, fm_index=index, fm_env=0.85, wave=0.0, add=0.0, sub=0.1, click=0.12, cut=10000, a=0.003, d=d, s=0.02, r=0.3, key_track=0.4, vel_cut=0.5)
    d_.update(kw)
    return P(**d_, fx=fx or [CH(0.45, 0.15), RV(0.15)])


def bell(ratio=3.5, index=0.3, d=2.0, fx=None, **kw):
    d_ = dict(fm=0.8, fm_ratio=ratio, fm_index=index, fm_env=1.0, add=0.6, nparts=4, inharm=0.6, sub=0.0, click=0.12, cut=16000, a=0.001, d=d, s=0.0, r=0.6)
    d_.update(kw)
    return P(**d_, fx=fx or [DL(0.25, 0.4, 0.25), RV(0.3, 0.7)])


def organ(nparts=9, click=0.2, fx=None, **kw):
    d_ = dict(add=1.0, nparts=nparts, rolloff=0.15, sub=0.0, cut=14000, click=click, a=0.004, d=0.1, s=1.0, r=0.05)
    d_.update(kw)
    return P(**d_, fx=fx or [CH(0.45, 0.2), RV(0.2)])


def reed(cut=3500, wave=0.95, det=0.5, fx=None, **kw):
    d_ = dict(sub=0.5, wave=wave, pulse=0.3, detune=det, cut=cut, a=0.03, s=1.0, r=0.1, breath=0.04, vib=0.1, vdelay=0.4, lfo=5.5)
    d_.update(kw)
    return P(**d_, fx=fx or [CH(0.3), RV(0.2)])


def noise(cut=2000, a=0.5, r=1.0, mode=0.0, fx=None, **kw):
    d_ = dict(sub=0.4, wave=0.0, noise=1.0, mode=mode, cut=cut, a=a, s=1.0, r=r)
    d_.update(kw)
    return P(**d_, fx=fx or [RV(0.4, 0.8)])


def sine(cut=12000, a=0.01, r=0.2, fx=None, **kw):
    d_ = dict(sub=1.0, wave=0.0, cut=cut, a=a, d=0.2, s=1.0, r=r)
    d_.update(kw)
    return P(**d_, fx=fx or [RV(0.2)])


# ── 0-7 piano -> e-pianos, house keys ───────────────────────────────────────
put(0, 'EDM Grand', pluck(cut=9000, d=2.0, wave=0.67, det=0.12, fenv=0.0, sub=0.15, add=0.8, nparts=12, rolloff=0.3, click=0.3, fx=[RV(0.2, 0.6), CH(0.2)]))
put(1, 'House Piano', stab(cut=7000, d=0.45, wave=0.67, det=0.2, add=0.3, nparts=6, click=0.3, fx=[RV(0.2), DL(0.375, 0.25, 0.15)]))
put(2, 'Deep Rhodes', fmk(ratio=1.0, index=0.2, d=2.4, trem=0.3, lfo=4.0, fx=[CH(0.5, 0.15), RV(0.2)]))
put(3, 'Dub Keys', pluck(cut=2500, d=0.35, wave=1.0, det=0.2, fenv=0.5, fd=0.15, fx=[DL(0.375, 0.5, 0.35), RV(0.25)]))
put(4, 'DX E-Piano', fmk(ratio=1.0, index=0.3, d=2.2, trem=0.2, lfo=4.5))
put(5, 'Glass E-Piano', fmk(ratio=3.0, index=0.42, d=2.0, add=0.3, nparts=4, fx=[CH(0.5, 0.2), RV(0.25, 0.7)]))
put(6, 'Pluck Harp', pluck(cut=9000, d=0.7, wave=0.67, det=0.1, fenv=0.3, fd=0.3, string=0.4, t60=1.0, bright=0.9, fx=[DL(0.375, 0.35, 0.2), RV(0.2)]))
put(7, 'Funk Clav', P(string=0.9, t60=0.5, bright=1.0, pos=0.15, click=0.5, sub=0.3, wave=0.85, pulse=0.25, cut=1800, filt_env=0.5, fa=0.001, fd=0.14, fs=0.0,
                      key_track=0.4, vel_cut=0.7, a=0.001, d=1.0, s=1.0, r=0.05, fx=[DR(0.2, 0.5)]))
# ── 8-15 chromatic percussion -> bells, mallets ─────────────────────────────
put(8, 'Crystal Bell', bell(ratio=4.0, index=0.18, d=1.8))
put(9, 'Ice Glock', P(add=1.0, nparts=4, rolloff=0.3, inharm=0.95, damp=0.5, click=0.12, cut=18000, a=0.001, d=1.3, s=0.0, r=0.5, fx=[DL(0.25, 0.4, 0.3), RV(0.3, 0.7)]))
put(10, 'Lo-Fi Box', P(add=1.0, nparts=3, rolloff=0.3, inharm=0.7, damp=0.4, click=0.1, cut=5000, a=0.001, d=1.0, s=0.0, r=0.4, fx=[DR(0.15, 0.4), RV(0.25)]))
put(11, 'Dub Vibes', bell(ratio=2.0, index=0.12, d=3.0, trem=0.55, lfo=4.0, fx=[DL(0.375, 0.55, 0.35), RV(0.3, 0.7)]))
put(12, 'Synth Marimba', pluck(cut=2200, d=0.5, wave=0.0, det=0.1, fenv=0.6, fd=0.12, sub=0.9, fx=[RV(0.2)]))
put(13, 'Tech Xylo', pluck(cut=9000, d=0.22, wave=0.33, det=0.0, fenv=0.4, fd=0.08, sub=0.9, fx=[DL(0.25, 0.3, 0.15), RV(0.15)]))
put(14, 'Industrial Bell', bell(ratio=3.5, index=0.5, d=3.0, inharm=0.9, fx=[DR(0.2, 0.4), DL(0.5, 0.45, 0.3), RV(0.4, 0.8)]))
put(15, 'Electro Dulcimer', pluck(cut=7000, d=1.0, wave=0.67, det=0.7, fenv=0.3, string=0.6, t60=1.0, fx=[CH(0.4), DL(0.375, 0.4, 0.25), RV(0.25)]))
# ── 16-23 organ -> house organ, reeds ───────────────────────────────────────
put(16, 'M1 House Organ', organ(nparts=9, click=0.35, a=0.002, d=0.3, s=0.6, fx=[CH(0.4, 0.2), RV(0.2)]))
put(17, 'Italo Organ', organ(nparts=6, click=0.45, sub=0.25, wave=0.0, cut=3000, filt_env=0.6, fa=0.001, fd=0.22, fs=0.35))
put(18, 'Grind Organ', organ(nparts=16, rolloff=0.05, click=0.2, fx=[DR(0.5, 0.7), CH(0.4, 0.25)]))
put(19, 'Trance Choir Organ', organ(nparts=16, rolloff=0.2, a=0.08, r=0.5, click=0.05, fx=[CH(0.5), RV(0.5, 0.85, 0.5)]))
put(20, 'Reed Synth', reed(cut=4200, det=0.4))
put(21, 'Detuned Reed', reed(cut=3500, det=0.85, wave=0.9, fx=[CH(0.55, 0.3), RV(0.2)]))
put(22, 'Sync Reed', reed(cut=3000, wave=0.8, det=0.3, formant=0.3, vowel=0.3, breath=0.1))
put(23, 'Lo-Fi Accordion', reed(cut=3800, det=0.7, fx=[DR(0.15, 0.4), CH(0.5), RV(0.2)]))
# ── 24-31 guitar -> plucks ─────────────────────────────────────────────────
put(24, 'Pluck Nylon', pluck(cut=4500, d=0.8, wave=0.5, det=0.1, fenv=0.4, string=0.5, t60=0.8, fx=[RV(0.25), CH(0.2)]))
put(25, 'Electro Steel', pluck(cut=7000, d=0.9, wave=0.67, det=0.2, fenv=0.4, string=0.7, t60=1.0, bright=0.9, fx=[CH(0.3), DL(0.375, 0.3, 0.2), RV(0.2)]))
put(26, 'Funk Pluck', pluck(cut=2400, d=0.35, wave=0.85, det=0.15, fenv=0.7, fd=0.12, fx=[DL(0.25, 0.3, 0.15), RV(0.12)]))
put(27, 'Chorus Pluck', pluck(cut=5000, d=0.7, wave=0.67, det=0.5, fenv=0.4, fx=[CH(0.6, 0.25, 0.6), RV(0.2)]))
put(28, 'Muted Pluck', pluck(cut=1500, d=0.16, wave=0.67, det=0.2, fenv=0.6, fd=0.07, fx=[RV(0.1)]))
put(29, 'Overdrive Pluck', pluck(cut=3500, d=0.6, wave=0.85, det=0.3, fenv=0.5, fx=[DR(0.6, 0.8), RV(0.15)]))
put(30, 'Distortion Saw', lead(cut=3800, wave=0.67, det=0.3, fx=[DR(0.9, 0.9), DL(0.3, 0.3, 0.2)]))
put(31, 'Harmonic Bell', bell(ratio=5.0, index=0.2, d=1.5, fx=[CH(0.3), RV(0.35, 0.7)]))
# ── 32-39 bass -> sub, wobble, reese, neuro, acid ───────────────────────────
put(32, 'Deep Sub', P(sub=1.0, wave=0.0, cut=1200, a=0.004, d=0.3, s=1.0, r=0.1, key_track=0.0, fx=[DR(0.1, 0.3)]))
growl(33, 'Wobble Bass', 'wobble')
put(34, 'Techno Pluck Bass', P(sub=0.6, wave=0.67, cut=900, reso=0.35, filt_env=0.6, fa=0.001, fd=0.15, fs=0.1, a=0.002, d=0.25, s=0.3, r=0.08, fx=[DR(0.3, 0.6)]))
growl(35, 'Reese Bass', 'reese')
growl(36, 'Neuro Bass', 'neuro')
growl(37, 'Growl Bass', 'growl')
put(38, 'Acid Bass', P(sub=0.2, wave=0.67, cut=700, reso=0.8, filt_env=0.85, fa=0.001, fd=0.2, fs=0.0, a=0.002, d=0.35, s=0.4, r=0.08, key_track=0.3, fx=[DR(0.4, 0.5), DL(0.375, 0.35, 0.2)]))
growl(39, 'Dub Stab Bass', 'stab')
# ── 40-47 strings -> electro strings ───────────────────────────────────────
put(40, 'Electro Violin', lead(cut=5200, wave=0.67, det=0.3, a=0.06, vib=0.3, fx=[CH(0.4), RV(0.3)]))
put(41, 'Synth Viola', lead(cut=3800, wave=0.67, det=0.4, a=0.07, vib=0.25, fx=[CH(0.4), RV(0.3)]))
put(42, 'Warm Cello Pad', pad(cut=2800, a=0.15, r=0.5, det=0.5, wave=0.67, fx=[CH(0.4), RV(0.3, 0.7)]))
put(43, 'Sub Strings', pad(cut=1600, a=0.2, r=0.4, det=0.4, wave=0.5, sub=0.6, fx=[RV(0.25)]))
put(44, 'Pulse Tremolo', pad(cut=4500, a=0.2, r=0.4, det=0.6, wave=0.95, trem=0.7, lfo=8.0, fx=[CH(0.4), RV(0.3)]))
put(45, 'Pizz Pluck', pluck(cut=3500, d=0.25, wave=0.33, det=0.2, fenv=0.5, fd=0.1, fx=[RV(0.2)]))
put(46, 'Digital Harp', pluck(cut=8000, d=1.2, wave=0.5, det=0.1, fenv=0.3, fd=0.5, string=0.6, t60=1.2, fx=[DL(0.375, 0.4, 0.2), RV(0.3, 0.7)]))
put(47, '808 Tom', P(sub=1.0, wave=0.0, pitch=12, ptime=0.07, cut=1500, a=0.001, d=0.5, s=0.0, r=0.2, fx=[RV(0.1)]))
# ── 48-55 ensemble -> supersaw, vocoder ────────────────────────────────────
put(48, 'Supersaw Ensemble', pad(cut=6500, a=0.25, r=0.8, det=1.0, fx=[CH(0.6, 0.25, 0.7), RV(0.3, 0.7)]))
put(49, 'Slow Strings Pad', pad(cut=3500, a=1.0, r=1.5, det=0.6))
put(50, 'Analog Strings', pad(cut=4500, a=0.3, r=0.9, det=0.7, wave=0.67, fx=[CH(0.7, 0.2, 0.7), RV(0.25)]))
put(51, 'Poly Pad Strings', pad(cut=3800, a=0.5, r=1.2, det=0.9, wave=0.9, pulse=0.4))
put(52, 'Vocoder Aah', pad(cut=4000, a=0.25, r=0.7, det=0.5, wave=0.95, formant=0.8, vowel=0.15, breath=0.05, fx=[CH(0.4), RV(0.35, 0.7)]))
put(53, 'Ooh Pad', pad(cut=2600, a=0.35, r=0.8, det=0.4, wave=0.5, formant=0.7, vowel=0.5, fx=[CH(0.4), RV(0.4, 0.75)]))
growl(54, 'Vowel Voice', 'yoi')
put(55, 'EDM Hit', P(sub=0.5, wave=0.67, detune=1.0, noise=0.3, cut=5500, filt_env=0.5, fa=0.001, fd=0.3, fs=0.1, a=0.001, d=0.35, s=0.0, r=0.2, fx=[DR(0.3, 0.5), RV(0.35, 0.7)]))
# ── 56-63 brass -> stabs ───────────────────────────────────────────────────
put(56, 'EDM Brass Stab', stab(cut=4500, d=0.25, det=0.7))
put(57, 'Fat Brass', stab(cut=3000, d=0.5, det=0.6, a=0.03, s=0.7, fd=0.3))
put(58, 'Sub Brass', stab(cut=1800, d=0.5, det=0.4, a=0.03, s=0.8, sub=0.7))
put(59, 'Pluck Brass', stab(cut=3500, d=0.18, det=0.4, wave=0.85))
put(60, 'Warm Brass Pad', pad(cut=2800, a=0.12, r=0.4, det=0.5, wave=0.67, filt_env=0.3, fa=0.1, fd=0.3, fs=0.7, fx=[CH(0.3), RV(0.25)]))
put(61, 'Supersaw Brass', stab(cut=5500, d=0.35, det=1.0, a=0.01, s=0.4, fd=0.4))
put(62, 'Jump Brass', stab(cut=4200, d=0.22, det=0.6, wave=0.9, pulse=0.4))
put(63, 'Analog Brass', stab(cut=3200, d=0.6, det=0.4, a=0.04, s=0.6, fd=0.35, wave=0.67))
# ── 64-71 reeds -> synth leads ─────────────────────────────────────────────
put(64, 'Sync Lead Soprano', lead(cut=7000, wave=0.8, det=0.2, vib=0.3, fx=[DL(0.375, 0.3, 0.2), RV(0.15)]))
put(65, 'Reed Lead Alto', reed(cut=3800, det=0.3, formant=0.2, vowel=0.4))
put(66, 'Reed Lead Tenor', reed(cut=3000, det=0.3, formant=0.2, vowel=0.3))
put(67, 'Reed Bass Bari', reed(cut=1800, det=0.3, sub=0.8))
put(68, 'Nasal Synth', reed(cut=4500, wave=0.8, det=0.2, formant=0.5, vowel=0.6))
put(69, 'Formant Lead', lead(cut=4500, wave=0.67, det=0.2, formant=0.6, vowel=0.45))
put(70, 'Hollow Bass', reed(cut=1500, wave=1.0, sub=0.8, det=0.1))
put(71, 'Square Reed', reed(cut=3200, wave=1.0, det=0.2))
# ── 72-79 pipes -> pure tones ──────────────────────────────────────────────
put(72, 'Piccolo Pluck', pluck(cut=12000, d=0.3, wave=0.33, det=0.05, fenv=0.2, sub=0.9, fx=[DL(0.25, 0.3, 0.2), RV(0.2)]))
put(73, 'Pure Sine Lead', sine(cut=12000, a=0.03, r=0.2, vib=0.15, vdelay=0.4, lfo=5.5, fx=[DL(0.375, 0.3, 0.2), RV(0.25)]))
put(74, 'Triangle Whistle', P(sub=0.9, wave=0.33, cut=9000, a=0.05, d=0.2, s=1.0, r=0.2, breath=0.1, vib=0.15, vdelay=0.4, lfo=5.5, fx=[RV(0.25)]))
put(75, 'Breath Synth', P(sub=0.4, wave=0.0, breath=0.5, cut=6000, a=0.08, s=1.0, r=0.3, vib=0.1, vdelay=0.5, fx=[RV(0.3, 0.7)]))
put(76, 'Air Tone', P(sub=0.8, wave=0.0, noise=0.2, cut=5000, a=0.1, s=1.0, r=0.3, breath=0.3, fx=[RV(0.3)]))
put(77, 'Breath Lead', P(sub=0.5, wave=0.33, breath=0.4, cut=5000, a=0.06, s=1.0, r=0.25, vib=0.2, vdelay=0.4, lfo=5.0, fx=[DL(0.375, 0.3, 0.2), RV(0.3)]))
put(78, 'Sine Whistle', sine(cut=15000, a=0.05, r=0.2, vib=0.35, vdelay=0.5, lfo=6.0, fx=[RV(0.2)]))
put(79, 'Soft Sine', sine(cut=8000, a=0.04, r=0.25, fx=[RV(0.3, 0.7)]))
# ── 80-87 leads -> sync, laser, vowel ──────────────────────────────────────
put(80, 'Square Lead', lead(cut=5200, wave=1.0, det=0.3))
put(81, 'Supersaw Lead', lead(cut=7500, wave=0.67, det=1.0, a=0.005, fx=[CH(0.4), DL(0.375, 0.35, 0.25), RV(0.25)]))
put(82, 'Pluck Arp Lead', pluck(cut=4500, d=0.3, wave=0.67, det=0.5, fenv=0.6, fd=0.12, fx=[DL(0.375, 0.4, 0.3), RV(0.2)]))
growl(83, 'Laser Lead', 'laser')
growl(84, 'Growl Lead', 'growl')
growl(85, 'Vowel Lead', 'yoi')
put(86, 'Fifths Saw Lead', lead(cut=6000, wave=0.67, det=0.5, fx=[CH(0.3), DL(0.375, 0.3, 0.2), RV(0.2)]))
growl(87, 'Reese Lead', 'reese')
# ── 88-95 pads ─────────────────────────────────────────────────────────────
put(88, 'Ambient FM Pad', P(fm=0.7, fm_ratio=2.0, fm_index=0.25, fm_env=0.3, wave=0.0, sub=0.1, cut=7000, a=1.2, d=0.5, s=1.0, r=2.0, lfo=0.25, lcut=0.2, fx=[CH(0.5, 0.15), RV(0.5, 0.85)]))
put(89, 'Warm Saw Pad', pad(cut=3000, a=0.8, r=1.5, det=0.5))
put(90, 'Supersaw Pad', pad(cut=5500, a=0.5, r=1.3, det=1.0, fx=[CH(0.7, 0.2, 0.8), RV(0.4, 0.8)]))
put(91, 'Vox Pad', pad(cut=3200, a=0.7, r=1.2, det=0.4, wave=0.5, formant=0.7, vowel=0.3, fx=[CH(0.4), RV(0.5, 0.8)]))
put(92, 'Glass Pad', P(fm=0.6, fm_ratio=3.0, fm_index=0.3, fm_env=0.2, add=0.5, nparts=6, rolloff=0.3, sub=0.0, cut=11000, a=0.9, d=0.5, s=1.0, r=1.8, lfo=0.2, fx=[CH(0.4), RV(0.5, 0.85)]))
put(93, 'Dark Metal Pad', P(fm=0.8, fm_ratio=3.5, fm_index=0.45, fm_env=0.3, add=0.4, nparts=5, inharm=0.7, sub=0.4, cut=2500, a=1.0, d=0.5, s=1.0, r=1.8, lfo=0.2, lcut=0.3, fx=[CH(0.3), RV(0.45, 0.85)]))
put(94, 'Trance Halo', pad(cut=6500, a=0.9, r=1.8, det=0.9, formant=0.4, vowel=0.2, fx=[CH(0.6, 0.2, 0.7), DL(0.375, 0.45, 0.3), RV(0.5, 0.85)]))
put(95, 'Filter Sweep Pad', pad(cut=2000, a=1.0, r=1.5, det=0.7, lfo=0.15, lcut=0.9, filt_env=0.5, fa=1.5, fd=1.0, fs=0.5, fx=[CH(0.5), RV(0.4, 0.8)]))
# ── 96-103 fx ──────────────────────────────────────────────────────────────
put(96, 'Rain Hiss', noise(cut=6000, a=0.5, r=1.5, mode=1.0, lfo=0.3, lcut=0.2))
put(97, 'Dub Drone', P(sub=1.0, wave=0.5, detune=0.6, cut=900, a=1.5, s=1.0, r=2.0, lfo=0.1, lcut=0.5, fx=[DL(0.5, 0.6, 0.4), RV(0.5, 0.85)]))
put(98, 'Crystal Arp', bell(ratio=5.0, index=0.3, d=1.4, fx=[DL(0.1875, 0.5, 0.35), RV(0.35, 0.75)]))
put(99, 'Warm Atmos', pad(cut=2200, a=1.5, r=2.5, det=0.5, wave=0.5, fx=[CH(0.4), RV(0.6, 0.9)]))
put(100, 'Bright Sweep', pad(cut=9000, a=1.2, r=2.0, det=0.8, lfo=0.2, lcut=0.6, fx=[CH(0.5), RV(0.45, 0.85)]))
put(101, 'Dark Wobble Pad', P(sub=0.8, wave=0.67, detune=0.8, cut=800, reso=0.4, a=0.8, s=1.0, r=1.5, lfo=2.0, lcut=0.7, fx=[DR(0.3, 0.5), RV(0.4, 0.8)]))
put(102, 'Echo Pluck', pluck(cut=4000, d=0.4, wave=0.67, det=0.3, fenv=0.5, fx=[DL(0.375, 0.7, 0.5), RV(0.3, 0.8)]))
put(103, 'Sci-Fi FM', P(fm=1.0, fm_ratio=1.5, fm_index=0.55, fm_env=0.5, wave=0.0, sub=0.0, cut=9000, a=0.4, d=0.4, s=0.8, r=0.8, vib=0.5, lfo=0.5, fx=[DL(0.375, 0.5, 0.3), RV(0.4, 0.8)]))
# ── 104-111 ethnic -> electro plucks ───────────────────────────────────────
put(104, 'Electro Sitar', P(string=1.0, t60=0.9, bright=1.0, pos=0.2, click=0.4, sub=0.1, wave=0.8, cut=4500, filt_env=0.4, fa=0.001, fd=0.3, fs=0.2, formant=0.2, vowel=0.5, a=0.001, d=1.2, s=0.8, r=0.2, fx=[CH(0.4), RV(0.25)]))
put(105, 'Tech Banjo', pluck(cut=3800, d=0.3, wave=0.67, det=0.2, fenv=0.7, fd=0.1, string=0.5, t60=0.4, fx=[RV(0.15)]))
put(106, 'Pizz Shamisen', pluck(cut=3000, d=0.3, wave=0.85, det=0.1, fenv=0.6, fd=0.1, string=0.6, t60=0.5, fx=[RV(0.2)]))
put(107, 'Digital Koto', pluck(cut=6500, d=0.9, wave=0.5, det=0.1, fenv=0.4, string=0.7, t60=1.1, fx=[DL(0.375, 0.3, 0.2), RV(0.25)]))
put(108, 'Kalimba FM', bell(ratio=4.0, index=0.15, d=1.2, nparts=3, fx=[RV(0.25, 0.6)]))
put(109, 'Drone Reed', reed(cut=2800, det=0.8, sub=0.9, fx=[CH(0.4), RV(0.25)]))
put(110, 'Fiddle Lead', lead(cut=4500, wave=0.67, det=0.3, a=0.05, vib=0.3))
put(111, 'Nasal Lead', lead(cut=4500, wave=0.8, det=0.2, formant=0.7, vowel=0.15))
# ── 112-119 percussive -> synth percussion ─────────────────────────────────
put(112, 'Hat Bell', bell(ratio=3.5, index=0.5, d=0.8, inharm=1.0, fx=[RV(0.3, 0.6)]))
put(113, 'Metal Click', P(fm=0.9, fm_ratio=2.75, fm_index=0.4, fm_env=1.0, add=0.6, nparts=3, inharm=0.6, sub=0.0, click=0.4, cut=14000, a=0.001, d=0.25, s=0.0, r=0.15, fx=[RV(0.15)]))
put(114, 'Synth Steel', pluck(cut=6000, d=0.9, wave=0.5, det=0.1, fenv=0.3, fx=[DL(0.375, 0.35, 0.2), RV(0.3, 0.7)]))
put(115, 'Click Block', P(sub=1.0, wave=0.0, click=0.8, pitch=12, ptime=0.02, cut=3500, reso=0.2, a=0.001, d=0.06, s=0.0, r=0.04, fx=[RV(0.1)]))
put(116, '808 Boom', P(sub=1.0, wave=0.0, click=0.3, pitch=24, ptime=0.15, cut=800, a=0.001, d=1.2, s=0.0, r=0.4, key_track=0.0, fx=[DR(0.2, 0.4)]))
put(117, 'Synth Tom', P(sub=1.0, wave=0.0, noise=0.1, click=0.3, pitch=12, ptime=0.1, cut=2500, a=0.001, d=0.4, s=0.0, r=0.2, fx=[RV(0.2)]))
put(118, 'Electro Tom', P(sub=1.0, wave=0.0, click=0.3, pitch=24, ptime=0.1, cut=6000, a=0.001, d=0.35, s=0.0, r=0.15, fx=[RV(0.15)]))
growl(119, 'Riser', 'riser')
# ── 120-127 sfx ────────────────────────────────────────────────────────────
put(120, 'Zap Click', P(sub=0.0, wave=0.67, noise=0.5, click=1.0, pitch=24, ptime=0.04, cut=9000, a=0.001, d=0.08, s=0.0, r=0.04, fx=[RV(0.1)]))
put(121, 'White Air', noise(cut=9000, a=0.3, r=0.5, mode=1.0))
put(122, 'Noise Wash', noise(cut=1500, a=1.0, r=1.5, lfo=0.15, lcut=0.8, fx=[RV(0.5, 0.85)]))
put(123, 'Sine Chirp', P(sub=1.0, wave=0.0, pitch=12, ptime=0.06, vib=1.0, lfo=9.0, cut=18000, a=0.01, d=0.12, s=0.0, r=0.05, fx=[DL(0.25, 0.4, 0.25), RV(0.2)]))
put(124, 'Ring Tone', P(sub=1.0, wave=0.95, fm=0.6, fm_ratio=1.0, fm_index=0.2, fm_env=0.0, trem=0.9, lfo=12.0, cut=5000, a=0.005, s=1.0, r=0.05))
put(125, 'Noise Chop', P(sub=0.5, wave=0.0, noise=1.0, cut=900, trem=1.0, lfo=7.0, a=0.2, s=1.0, r=0.3, fx=[RV(0.3, 0.6)]))
put(126, 'Noise Burst', P(sub=1.0, wave=0.0, noise=1.0, mode=1.0, cut=2500, trem=0.8, lfo=11.0, a=0.15, s=1.0, r=0.4, fx=[RV(0.4, 0.7)]))
put(127, 'Laser Shot', P(sub=0.8, wave=0.67, noise=0.6, click=1.0, pitch=24, ptime=0.08, cut=3000, filt_env=0.5, fa=0.001, fd=0.2, fs=0.0, a=0.001, d=0.25, s=0.0, r=0.2, fx=[DL(0.25, 0.4, 0.3), RV(0.35, 0.7)]))

assert sorted(E) == list(range(128)), sorted(set(range(128)) - set(E))


def growl_text(name, preset):
    src = os.path.join(ROOT, 'instruments', 'Growl', 'Growl_%s.ling' % preset)
    lines = open(src, encoding='utf-8').read().splitlines()
    out = []
    for ln in lines:
        out.append('name = "%s"' % name if ln.startswith('name') else ln)
    return '\n'.join(out)


def render(n):
    name, spec = E[n]
    if spec[0] == 'growl':
        return growl_text(name, spec[1])
    params, fx = spec
    lines = ['name = "%s"' % name, 'type = synth']
    toks = ['%s=%s' % (k, fmt(v)) for k, v in params.items()]
    for j in range(0, len(toks), 6):
        lines.append(' '.join(toks[j:j + 6]))
    for fname, ps in fx:
        lines.append('fx %s %s' % (fname, ' '.join('%s=%s' % (k, fmt(v)) for k, v in ps.items())))
    return '\n'.join(lines)


if __name__ == '__main__':
    out = ['[%d]\n%s\n' % (i, render(i)) for i in range(128)]
    open(OUT, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
    print('wrote', OUT)
