"""Generate the 128 General MIDI patches for Ling Synth X.

writes  ../ling/crates/ling-daw/src/gm_patches.txt   (embedded in the engine, used by the MIDI importer)
Then run the level normaliser (writes final gains + instruments/GM/*.ling):
    cd ../ling && cargo run --release -p ling-daw --example gm_normalize
Values here are in real units (seconds, Hz, semitones); they are converted to the 0..1 patch values.
"""
import math, os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, '..', 'ling', 'crates', 'ling-daw', 'src', 'gm_patches.txt')

NAMES = [
    "Acoustic Grand Piano", "Bright Acoustic Piano", "Electric Grand Piano", "Honky-tonk Piano", "Electric Piano 1", "Electric Piano 2", "Harpsichord", "Clavinet",
    "Celesta", "Glockenspiel", "Music Box", "Vibraphone", "Marimba", "Xylophone", "Tubular Bells", "Dulcimer",
    "Drawbar Organ", "Percussive Organ", "Rock Organ", "Church Organ", "Reed Organ", "Accordion", "Harmonica", "Tango Accordion",
    "Nylon Guitar", "Steel Guitar", "Jazz Guitar", "Clean Guitar", "Muted Guitar", "Overdriven Guitar", "Distortion Guitar", "Guitar Harmonics",
    "Acoustic Bass", "Finger Bass", "Pick Bass", "Fretless Bass", "Slap Bass 1", "Slap Bass 2", "Synth Bass 1", "Synth Bass 2",
    "Violin", "Viola", "Cello", "Contrabass", "Tremolo Strings", "Pizzicato Strings", "Orchestral Harp", "Timpani",
    "String Ensemble 1", "String Ensemble 2", "Synth Strings 1", "Synth Strings 2", "Choir Aahs", "Voice Oohs", "Synth Voice", "Orchestra Hit",
    "Trumpet", "Trombone", "Tuba", "Muted Trumpet", "French Horn", "Brass Section", "Synth Brass 1", "Synth Brass 2",
    "Soprano Sax", "Alto Sax", "Tenor Sax", "Baritone Sax", "Oboe", "English Horn", "Bassoon", "Clarinet",
    "Piccolo", "Flute", "Recorder", "Pan Flute", "Blown Bottle", "Shakuhachi", "Whistle", "Ocarina",
    "Square Lead", "Saw Lead", "Calliope Lead", "Chiff Lead", "Charang Lead", "Voice Lead", "Fifths Lead", "Bass + Lead",
    "New Age Pad", "Warm Pad", "Polysynth Pad", "Choir Pad", "Bowed Pad", "Metallic Pad", "Halo Pad", "Sweep Pad",
    "Rain FX", "Soundtrack FX", "Crystal FX", "Atmosphere FX", "Brightness FX", "Goblins FX", "Echoes FX", "Sci-Fi FX",
    "Sitar", "Banjo", "Shamisen", "Koto", "Kalimba", "Bagpipe", "Fiddle", "Shanai",
    "Tinkle Bell", "Agogo", "Steel Drums", "Woodblock", "Taiko Drum", "Melodic Tom", "Synth Drum", "Reverse Cymbal",
    "Guitar Fret Noise", "Breath Noise", "Seashore", "Bird Tweet", "Telephone Ring", "Helicopter", "Applause", "Gunshot",
]


def clamp(x, lo=0.0, hi=1.0):
    return max(lo, min(hi, x))


def conv(k, v):
    """user-unit value -> normalised patch value (and the patch key)."""
    if k == 'a': return 'attack', math.sqrt(v / 2.0)
    if k == 'd': return 'decay', math.sqrt(v / 3.0)
    if k == 'r': return 'release', math.sqrt(v / 4.0)
    if k == 'fa': return 'fenv_attack', math.sqrt(v / 2.0)
    if k == 'fd': return 'fenv_decay', math.sqrt(v / 3.0)
    if k == 'fs': return 'fenv_sustain', v
    if k == 's': return 'sustain', v
    if k == 'cut': return 'cutoff', math.log(v / 30.0) / math.log(20000.0 / 30.0)
    if k == 'fm_ratio': return 'fm_ratio', (v - 0.5) / 0.25 / 14.0
    if k == 'nparts': return 'partials', (v - 1) / 15.0
    if k == 't60': return 'str_decay', math.log(v / 0.15) / math.log(120.0)
    if k == 'bright': return 'str_bright', v
    if k == 'pos': return 'str_pos', v
    if k == 'pitch': return 'pitch_env', 0.5 + v / 48.0
    if k == 'ptime': return 'pitch_time', math.sqrt(max(0.0, (v - 0.004) / 0.6))
    if k == 'lfo': return 'lfo_rate', (v - 0.1) / 12.0
    if k == 'vib': return 'lfo_pitch', v
    if k == 'vdelay': return 'vib_delay', math.sqrt(v / 1.5)
    if k == 'trem': return 'lfo_amp', v
    if k == 'lcut': return 'lfo_cut', v
    if k == 'mode': return 'filt_mode', v
    return k, v


BASE = dict(sub=0.0)


def P(**kw):
    d = {}
    for k, v in kw.items():
        if k == 'fx':
            continue
        nk, nv = conv(k, v)
        d[nk] = clamp(nv)
    return d, kw.get('fx', [])


def RV(mix=0.2, size=0.6, damp=0.4): return ('Reverb', dict(mix=mix, size=size, damp=damp))
def CH(mix=0.4, rate=0.2, depth=0.5): return ('Chorus', dict(mix=mix, rate=rate, depth=depth))
def DR(amount=0.5, mix=1.0): return ('Drive', dict(amount=amount, mix=mix))
def DL(time=0.2, fb=0.4, mix=0.3): return ('Delay', dict(time=time, feedback=fb, mix=mix))

# wave: 0 sine, .33 tri, .67 saw, 1 square.  All keys are optional.
G = {}

# ── Piano ───────────────────────────────────────────────────────────────────
piano = dict(sub=0.15, wave=0.67, add=1.0, nparts=16, rolloff=0.28, odd_even=0.5, inharm=0.13, damp=0.3, click=0.25,
             cut=9000, filt_env=0.0, key_track=0.6, vel_cut=0.6, detune=0.12, a=0.003, d=2.8, s=0.03, r=0.22, reso=0.05)
G[0] = P(**piano, fx=[RV(0.18, 0.55)])
G[1] = P(**{**piano, 'cut': 14000, 'vel_cut': 0.8, 'click': 0.35, 'damp': 0.22, 'rolloff': 0.2}, fx=[RV(0.14, 0.5)])
G[2] = P(**{**piano, 'fm': 0.35, 'fm_ratio': 1.0, 'fm_index': 0.22, 'fm_env': 0.9, 'click': 0.12, 'inharm': 0.1}, fx=[CH(0.35), RV(0.18)])
G[3] = P(**{**piano, 'sub': 0.55, 'wave': 0.5, 'detune': 0.75, 'add': 0.55, 'cut': 8000, 'click': 0.35, 'inharm': 0.2}, fx=[RV(0.12, 0.4)])
G[4] = P(fm=1.0, fm_ratio=1.0, fm_index=0.28, fm_env=0.85, sub=0.12, wave=0.0, add=0.0, click=0.14, cut=9000, key_track=0.4, vel_cut=0.5,
         a=0.003, d=2.2, s=0.02, r=0.3, trem=0.28, lfo=4.2, fx=[CH(0.45, 0.15), RV(0.14)])
G[5] = P(fm=1.0, fm_ratio=3.0, fm_index=0.42, fm_env=0.95, add=0.3, nparts=4, rolloff=0.5, sub=0.0, click=0.1, cut=12000, key_track=0.4, vel_cut=0.4,
         a=0.002, d=2.4, s=0.02, r=0.35, fx=[CH(0.5, 0.2), RV(0.16)])
G[6] = P(string=1.0, t60=1.4, bright=0.9, pos=0.22, click=0.45, sub=0.22, wave=0.6, cut=11000, key_track=0.5, a=0.001, d=1.0, s=1.0, r=0.05, fx=[RV(0.14, 0.4)])
G[7] = P(string=0.9, t60=0.55, bright=1.0, pos=0.15, click=0.5, sub=0.3, wave=0.85, pulse=0.25, cut=1800, filt_env=0.5, fa=0.001, fd=0.14, fs=0.0,
         key_track=0.4, vel_cut=0.7, a=0.001, d=1.0, s=1.0, r=0.05, fx=[DR(0.15, 0.5)])

# ── Chromatic percussion ────────────────────────────────────────────────────
G[8] = P(add=1.0, nparts=4, rolloff=0.5, inharm=0.5, damp=0.3, fm=0.25, fm_ratio=4.0, fm_index=0.15, fm_env=1.0, sub=0.0, click=0.1, cut=16000, a=0.002, d=1.6, s=0.0, r=0.6, fx=[RV(0.3, 0.7)])
G[9] = P(add=1.0, nparts=4, rolloff=0.3, inharm=0.95, damp=0.5, click=0.12, cut=18000, a=0.001, d=1.3, s=0.0, r=0.5, fx=[RV(0.28, 0.65)])
G[10] = P(add=1.0, nparts=3, rolloff=0.3, inharm=0.7, damp=0.4, click=0.1, cut=12000, a=0.001, d=1.0, s=0.0, r=0.4, fx=[RV(0.22)])
G[11] = P(add=1.0, nparts=4, rolloff=0.4, inharm=0.55, damp=0.25, sub=0.0, click=0.08, cut=9000, key_track=0.4, a=0.002, d=3.0, s=0.0, r=0.5, trem=0.55, lfo=4.0, fx=[RV(0.3, 0.7)])
G[12] = P(add=1.0, nparts=3, rolloff=0.35, inharm=0.62, damp=1.0, sub=0.25, wave=0.0, click=0.3, cut=5000, key_track=0.6, a=0.001, d=0.55, s=0.0, r=0.2, fx=[RV(0.2)])
G[13] = P(add=1.0, nparts=3, rolloff=0.3, inharm=0.55, damp=1.0, click=0.5, cut=12000, key_track=0.6, a=0.001, d=0.28, s=0.0, r=0.1, fx=[RV(0.15)])
G[14] = P(fm=0.7, fm_ratio=3.5, fm_index=0.3, fm_env=1.0, add=0.7, nparts=6, rolloff=0.3, inharm=0.85, damp=0.15, sub=0.0, click=0.15, cut=16000, a=0.001, d=3.0, s=0.0, r=2.0, fx=[RV(0.4, 0.8)])
G[15] = P(string=1.0, t60=1.0, bright=0.8, pos=0.25, click=0.3, sub=0.3, wave=0.67, detune=0.8, cut=9000, key_track=0.5, a=0.001, d=1.0, s=1.0, r=0.12, fx=[RV(0.25, 0.6), CH(0.25)])

# ── Organ ───────────────────────────────────────────────────────────────────
organ = dict(add=1.0, nparts=9, rolloff=0.15, odd_even=0.5, sub=0.0, cut=16000, filt_env=0.0, click=0.1, a=0.004, d=0.1, s=1.0, r=0.05)
G[16] = P(**organ, vib=0.1, lfo=6.0, trem=0.15, fx=[CH(0.55, 0.2), RV(0.2)])
G[17] = P(**{**organ, 'nparts': 6, 'click': 0.45, 'sub': 0.25, 'wave': 0.0, 'cut': 3000, 'filt_env': 0.6, 'fa': 0.001, 'fd': 0.22, 'fs': 0.35}, vib=0.1, lfo=6.0, fx=[CH(0.4, 0.2), RV(0.18)])
G[18] = P(**{**organ, 'nparts': 16, 'rolloff': 0.05, 'click': 0.2}, vib=0.2, lfo=6.5, trem=0.1, fx=[DR(0.3, 0.7), CH(0.4, 0.25)])
G[19] = P(**{**organ, 'nparts': 16, 'rolloff': 0.2, 'odd_even': 0.55, 'a': 0.06, 'r': 0.3, 'click': 0.06}, breath=0.04, fx=[RV(0.45, 0.85, 0.5)])
G[20] = P(**{**organ, 'odd_even': 0.75, 'nparts': 8, 'rolloff': 0.25, 'a': 0.03, 'cut': 5000, 'r': 0.12}, breath=0.04, fx=[CH(0.3), RV(0.2)])
G[21] = P(sub=0.9, wave=0.95, pulse=0.35, add=0.25, nparts=6, detune=0.55, cut=3500, filt_env=0.15, a=0.035, d=0.2, s=1.0, r=0.1, breath=0.05, vib=0.08, vdelay=0.4, lfo=5.5, fx=[CH(0.4), RV(0.2)])
G[22] = P(sub=0.9, wave=0.95, pulse=0.35, cut=2800, filt_env=0.25, fa=0.05, fd=0.3, fs=0.5, a=0.05, s=1.0, r=0.1, breath=0.12, vib=0.25, vdelay=0.5, lfo=5.5, formant=0.3, vowel=0.3, fx=[RV(0.15)])
G[23] = P(sub=0.9, wave=0.95, pulse=0.3, add=0.3, nparts=7, detune=0.75, cut=5000, a=0.035, s=1.0, r=0.1, breath=0.04, vib=0.06, vdelay=0.4, lfo=5.5, fx=[CH(0.5), RV(0.2)])

# ── Guitar ──────────────────────────────────────────────────────────────────
gtr = dict(string=1.0, sub=0.0, cut=9000, key_track=0.5, a=0.001, s=1.0, d=1.0, r=0.12)
G[24] = P(**{**gtr, 't60': 2.0, 'bright': 0.35, 'pos': 0.15, 'click': 0.15, 'sub': 0.1, 'wave': 0.0, 'cut': 6000, 'vel_cut': 0.4}, fx=[RV(0.2, 0.5)])
G[25] = P(**{**gtr, 't60': 3.5, 'bright': 0.7, 'pos': 0.1, 'click': 0.25, 'sub': 0.1, 'wave': 0.67, 'vel_cut': 0.5, 'cut': 11000}, fx=[CH(0.2), RV(0.2)])
G[26] = P(**{**gtr, 't60': 2.5, 'bright': 0.2, 'pos': 0.3, 'click': 0.08, 'cut': 3200, 'reso': 0.1, 'sub': 0.15, 'wave': 0.3}, fx=[CH(0.2), RV(0.2)])
G[27] = P(**{**gtr, 't60': 3.0, 'bright': 0.5, 'pos': 0.18, 'click': 0.12, 'cut': 8000, 'vel_cut': 0.4}, fx=[CH(0.55, 0.18), RV(0.2)])
G[28] = P(**{**gtr, 't60': 0.4, 'bright': 0.3, 'pos': 0.2, 'click': 0.3, 'r': 0.04, 'cut': 4000}, fx=[RV(0.1, 0.3)])
G[29] = P(**{**gtr, 't60': 6.0, 'bright': 0.6, 'pos': 0.15, 'click': 0.1, 'sub': 0.45, 'wave': 0.67, 'detune': 0.2, 'cut': 4500, 'reso': 0.15}, fx=[DR(0.5, 1.0), RV(0.15)])
G[30] = P(**{**gtr, 't60': 9.0, 'bright': 0.6, 'pos': 0.15, 'click': 0.08, 'sub': 0.7, 'wave': 0.7, 'detune': 0.15, 'cut': 5000, 'reso': 0.25}, fx=[DR(0.85, 1.0), RV(0.15)])
G[31] = P(string=0.8, t60=3.0, bright=0.15, pos=0.5, click=0.05, add=0.5, nparts=3, rolloff=0.4, sub=0.0, cut=15000, a=0.001, d=1.6, s=0.0, r=0.4, fx=[RV(0.35, 0.7), CH(0.2)])

# ── Bass ────────────────────────────────────────────────────────────────────
G[32] = P(string=0.8, t60=1.5, bright=0.12, pos=0.3, click=0.18, sub=0.55, wave=0.0, cut=900, key_track=0.4, a=0.002, s=1.0, r=0.1, fx=[RV(0.1, 0.3)])
G[33] = P(string=0.7, t60=2.0, bright=0.2, pos=0.25, click=0.15, sub=0.45, wave=0.25, cut=700, filt_env=0.3, fa=0.001, fd=0.3, fs=0.3, vel_cut=0.5, key_track=0.4, a=0.002, s=1.0, r=0.1)
G[34] = P(string=0.7, t60=1.6, bright=0.5, pos=0.2, click=0.4, sub=0.35, wave=0.67, cut=1100, filt_env=0.25, fa=0.001, fd=0.25, fs=0.2, vel_cut=0.5, key_track=0.4, a=0.002, s=1.0, r=0.1)
G[35] = P(sub=0.9, wave=0.3, string=0.25, t60=2.0, bright=0.2, cut=650, reso=0.3, filt_env=0.3, fa=0.02, fd=0.4, fs=0.3, vib=0.08, vdelay=0.3, lfo=5.0, key_track=0.4, a=0.008, s=1.0, r=0.2)
G[36] = P(string=0.8, t60=1.0, bright=0.9, pos=0.05, click=0.75, sub=0.3, wave=0.85, pulse=0.3, cut=1600, filt_env=0.6, fa=0.001, fd=0.1, fs=0.15, vel_cut=0.6, key_track=0.4, a=0.001, s=1.0, r=0.08)
G[37] = P(string=0.8, t60=0.9, bright=1.0, pos=0.05, click=0.85, sub=0.35, wave=1.0, pulse=0.28, cut=2200, filt_env=0.6, fa=0.001, fd=0.09, fs=0.15, vel_cut=0.6, key_track=0.4, a=0.001, s=1.0, r=0.07)
G[38] = P(sub=1.0, wave=0.67, detune=0.2, cut=450, reso=0.4, filt_env=0.6, fa=0.001, fd=0.22, fs=0.1, key_track=0.3, a=0.003, d=0.3, s=0.7, r=0.08)
G[39] = P(sub=1.0, wave=1.0, pulse=0.3, fm=0.2, fm_ratio=1.0, fm_index=0.2, detune=0.15, cut=500, reso=0.55, filt_env=0.7, fa=0.001, fd=0.25, fs=0.1, key_track=0.3, a=0.003, s=0.8, r=0.08)

# ── Strings ─────────────────────────────────────────────────────────────────
bowed = dict(sub=0.85, wave=0.67, add=0.3, nparts=12, rolloff=0.3, detune=0.2, noise=0.02, cut=3200, filt_env=0.22, fa=0.08, fd=0.4, fs=0.7,
             key_track=0.8, vel_cut=0.3, a=0.09, d=0.3, s=0.92, r=0.16, vib=0.25, vdelay=0.5, lfo=5.5, formant=0.22, vowel=0.1)
G[40] = P(**bowed, fx=[CH(0.2), RV(0.3, 0.6)])
G[41] = P(**{**bowed, 'cut': 2200, 'a': 0.1, 'vowel': 0.2}, fx=[CH(0.2), RV(0.3, 0.6)])
G[42] = P(**{**bowed, 'cut': 1500, 'a': 0.11, 'vib': 0.2, 'formant': 0.3, 'vowel': 0.35}, fx=[CH(0.15), RV(0.3, 0.65)])
G[43] = P(**{**bowed, 'cut': 900, 'a': 0.13, 'vib': 0.1, 'add': 0.15, 'formant': 0.3, 'vowel': 0.5}, fx=[RV(0.25, 0.6)])
G[44] = P(**{**bowed, 'a': 0.05, 'trem': 0.85, 'lfo': 9.0, 'vib': 0.0}, fx=[CH(0.3), RV(0.3, 0.65)])
G[45] = P(string=1.0, t60=0.7, bright=0.3, pos=0.2, click=0.1, sub=0.1, wave=0.3, cut=5000, key_track=0.6, a=0.001, s=1.0, d=1.0, r=0.07, fx=[RV(0.22, 0.55)])
G[46] = P(string=1.0, t60=3.5, bright=0.35, pos=0.3, click=0.08, sub=0.1, wave=0.0, add=0.1, nparts=3, cut=9000, key_track=0.5, a=0.001, s=1.0, d=1.0, r=0.4, fx=[RV(0.35, 0.7)])
G[47] = P(sub=0.7, wave=0.0, noise=0.25, add=0.6, nparts=3, rolloff=0.4, inharm=0.5, damp=1.0, pitch=7, ptime=0.09, click=0.5, cut=1800, key_track=0.3,
          a=0.001, d=1.5, s=0.0, r=0.4, fx=[RV(0.3, 0.7)])

# ── Ensemble ────────────────────────────────────────────────────────────────
ens = dict(sub=1.0, wave=0.67, add=0.4, nparts=8, detune=0.6, cut=2600, filt_env=0.2, fa=0.25, fd=0.5, fs=0.8, key_track=0.6, a=0.3, d=0.5, s=0.92, r=0.5, formant=0.12, vowel=0.1)
G[48] = P(**ens, fx=[CH(0.6, 0.15, 0.6), RV(0.4, 0.75)])
G[49] = P(**{**ens, 'wave': 0.5, 'cut': 1800, 'a': 0.5, 'detune': 0.7, 'r': 0.7}, fx=[CH(0.6, 0.12, 0.7), RV(0.4, 0.75)])
G[50] = P(**{**ens, 'add': 0.0, 'cut': 3200, 'a': 0.15, 'detune': 0.85, 'r': 0.6, 'formant': 0.0}, fx=[CH(0.85, 0.22, 0.8), RV(0.3, 0.7)])
G[51] = P(**{**ens, 'add': 0.0, 'wave': 1.0, 'pulse': 0.4, 'cut': 2400, 'a': 0.35, 'detune': 0.85, 'r': 0.7, 'formant': 0.0}, fx=[CH(0.8, 0.2, 0.8), RV(0.35, 0.7)])
G[52] = P(sub=0.8, wave=0.67, add=0.3, nparts=6, detune=0.3, cut=6000, formant=1.0, vowel=0.0, a=0.25, s=0.9, r=0.5, vib=0.18, vdelay=0.5, lfo=5.0, breath=0.03, fx=[CH(0.3), RV(0.5, 0.8)])
G[53] = P(sub=0.8, wave=0.5, add=0.3, nparts=5, detune=0.3, cut=4500, formant=1.0, vowel=1.0, a=0.3, s=0.9, r=0.55, vib=0.15, vdelay=0.5, lfo=5.0, breath=0.02, fx=[CH(0.3), RV(0.5, 0.8)])
G[54] = P(sub=0.9, wave=0.8, pulse=0.4, detune=0.4, fm=0.1, fm_ratio=2.0, fm_index=0.2, formant=0.85, vowel=0.3, cut=7000, a=0.08, s=0.9, r=0.4, vib=0.3, vdelay=0.3, lfo=5.5, fx=[CH(0.4), RV(0.4, 0.7)])
G[55] = P(sub=1.0, wave=0.67, add=0.5, nparts=12, detune=0.4, fm=0.3, fm_ratio=1.5, fm_index=0.3, fm_env=1.0, pitch=-2, ptime=0.1, cut=6000, a=0.002, d=0.6, s=0.2, r=0.4, fx=[RV(0.4, 0.75)])

# ── Brass ───────────────────────────────────────────────────────────────────
brass = dict(sub=1.0, wave=0.67, add=0.3, nparts=10, detune=0.15, cut=1500, filt_env=0.6, fa=0.06, fd=0.2, fs=0.65, reso=0.25, key_track=0.6, vel_cut=0.8,
             a=0.04, d=0.2, s=1.0, r=0.12, breath=0.04, vib=0.15, vdelay=0.6, lfo=5.5, pitch=-0.6, ptime=0.05)
G[56] = P(**brass, fx=[RV(0.25, 0.6)])
G[57] = P(**{**brass, 'cut': 1000, 'a': 0.06, 'wave': 0.6, 'pitch': -0.8}, fx=[RV(0.25, 0.6)])
G[58] = P(**{**brass, 'cut': 500, 'a': 0.08, 'wave': 0.5, 'add': 0.4, 'pitch': -0.5, 'vib': 0.06}, fx=[RV(0.25, 0.6)])
G[59] = P(**{**brass, 'cut': 2200, 'reso': 0.3, 'formant': 0.7, 'vowel': 0.2, 'breath': 0.02}, fx=[RV(0.2, 0.5)])
G[60] = P(**{**brass, 'cut': 800, 'a': 0.12, 'wave': 0.55, 'formant': 0.3, 'vowel': 0.75, 'fa': 0.15, 'vib': 0.08}, fx=[RV(0.3, 0.7)])
G[61] = P(**{**brass, 'detune': 0.5, 'cut': 1400, 'a': 0.05, 'fa': 0.08, 'vib': 0.06, 'pitch': 0.0}, fx=[CH(0.2), RV(0.3, 0.65)])
G[62] = P(sub=1.0, wave=0.67, detune=0.5, cut=900, reso=0.3, filt_env=0.7, fa=0.1, fd=0.3, fs=0.5, key_track=0.5, a=0.03, s=1.0, r=0.15, vib=0.05, vdelay=0.5, lfo=5.5, fx=[CH(0.4), RV(0.25)])
G[63] = P(sub=1.0, wave=1.0, pulse=0.3, detune=0.4, cut=1100, reso=0.4, filt_env=0.8, fa=0.08, fd=0.3, fs=0.5, key_track=0.5, a=0.03, s=1.0, r=0.15, fx=[CH(0.35), RV(0.25)])

# ── Reed ────────────────────────────────────────────────────────────────────
reed = dict(sub=0.9, wave=0.95, pulse=0.42, add=0.3, nparts=8, cut=4500, key_track=0.6, vel_cut=0.4, filt_env=0.15, fa=0.05, fd=0.2, fs=0.7,
            formant=0.3, vowel=0.25, a=0.04, d=0.2, s=1.0, r=0.1, breath=0.08, vib=0.2, vdelay=0.4, lfo=5.5)
G[64] = P(**reed, fx=[RV(0.25, 0.6)])
G[65] = P(**{**reed, 'cut': 3000, 'vowel': 0.3, 'pulse': 0.45}, fx=[RV(0.25, 0.6)])
G[66] = P(**{**reed, 'cut': 2000, 'vowel': 0.4, 'breath': 0.1, 'pulse': 0.45}, fx=[RV(0.25, 0.6)])
G[67] = P(**{**reed, 'cut': 1300, 'vowel': 0.5, 'breath': 0.08, 'pulse': 0.45, 'a': 0.05}, fx=[RV(0.25, 0.6)])
G[68] = P(**{**reed, 'pulse': 0.2, 'formant': 0.6, 'vowel': 0.15, 'cut': 4500, 'a': 0.06, 'vib': 0.25, 'breath': 0.04}, fx=[RV(0.3, 0.65)])
G[69] = P(**{**reed, 'pulse': 0.3, 'formant': 0.5, 'vowel': 0.3, 'cut': 2500, 'a': 0.08, 'breath': 0.04}, fx=[RV(0.3, 0.65)])
G[70] = P(**{**reed, 'pulse': 0.3, 'formant': 0.5, 'vowel': 0.5, 'cut': 1500, 'a': 0.08, 'breath': 0.04}, fx=[RV(0.25, 0.6)])
G[71] = P(**{**reed, 'wave': 1.0, 'pulse': 0.5, 'add': 0.5, 'nparts': 9, 'odd_even': 0.95, 'cut': 3500, 'formant': 0.3, 'vowel': 0.6, 'a': 0.05, 'breath': 0.06}, fx=[RV(0.25, 0.6)])

# ── Pipe ────────────────────────────────────────────────────────────────────
pipe = dict(sub=0.8, wave=0.08, add=0.25, nparts=3, rolloff=0.5, cut=14000, key_track=0.3, a=0.06, d=0.2, s=1.0, r=0.15, breath=0.3, vib=0.15, vdelay=0.6, lfo=5.0)
G[72] = P(**{**pipe, 'breath': 0.25, 'a': 0.04, 'pitch': 1.0, 'ptime': 0.03}, fx=[RV(0.25, 0.6)])
G[73] = P(**pipe, fx=[RV(0.3, 0.65)])
G[74] = P(**{**pipe, 'breath': 0.15, 'a': 0.03, 'vib': 0.0, 'add': 0.2}, fx=[RV(0.25, 0.6)])
G[75] = P(**{**pipe, 'breath': 0.45, 'a': 0.08, 'vib': 0.05, 'add': 0.1}, fx=[RV(0.35, 0.7)])
G[76] = P(**{**pipe, 'wave': 0.0, 'add': 0.0, 'breath': 0.6, 'a': 0.1, 'vib': 0.0}, fx=[RV(0.3, 0.7)])
G[77] = P(**{**pipe, 'breath': 0.45, 'vib': 0.3, 'vdelay': 0.5, 'pitch': -1.5, 'ptime': 0.12, 'formant': 0.3, 'vowel': 0.8, 'a': 0.08}, fx=[RV(0.35, 0.7)])
G[78] = P(sub=1.0, wave=0.0, add=0.0, cut=16000, breath=0.08, vib=0.35, vdelay=0.6, lfo=5.5, pitch=-1.0, ptime=0.08, a=0.05, s=1.0, r=0.1, fx=[RV(0.25, 0.6)])
G[79] = P(sub=0.9, wave=0.05, add=0.1, nparts=3, breath=0.1, formant=0.4, vowel=0.8, cut=9000, a=0.05, s=1.0, r=0.1, vib=0.1, vdelay=0.5, lfo=5.0, fx=[RV(0.3, 0.65)])

# ── Synth lead ──────────────────────────────────────────────────────────────
G[80] = P(sub=1.0, wave=1.0, pulse=0.5, detune=0.1, cut=6500, reso=0.1, key_track=0.5, a=0.005, s=1.0, r=0.1, vib=0.1, vdelay=0.5, lfo=5.5, fx=[DL(0.18, 0.3, 0.2), RV(0.15)])
G[81] = P(sub=1.0, wave=0.67, detune=0.35, cut=5500, reso=0.2, filt_env=0.2, fa=0.005, fd=0.2, fs=0.6, key_track=0.5, a=0.005, s=1.0, r=0.1, vib=0.1, vdelay=0.5, lfo=5.5, fx=[DL(0.18, 0.3, 0.2), RV(0.15)])
G[82] = P(sub=1.0, wave=0.15, add=0.3, nparts=4, breath=0.2, cut=9000, a=0.02, s=1.0, r=0.12, vib=0.15, vdelay=0.5, lfo=5.5, fx=[RV(0.3, 0.65)])
G[83] = P(sub=1.0, wave=0.67, detune=0.2, breath=0.3, pitch=4, ptime=0.03, cut=5000, key_track=0.4, a=0.01, s=1.0, r=0.1, fx=[RV(0.2)])
G[84] = P(sub=1.0, wave=0.8, detune=0.5, cut=3500, reso=0.35, filt_env=0.4, fa=0.005, fd=0.2, fs=0.5, pitch=2, ptime=0.05, key_track=0.4, a=0.005, s=1.0, r=0.1, fx=[DR(0.5, 1.0), DL(0.2, 0.3, 0.2)])
G[85] = P(sub=1.0, wave=0.7, detune=0.3, formant=0.8, vowel=0.1, cut=7000, a=0.03, s=1.0, r=0.2, vib=0.3, vdelay=0.3, lfo=5.5, breath=0.03, fx=[CH(0.3), RV(0.3, 0.65)])
G[86] = P(sub=1.0, wave=0.67, detune=0.2, fm=0.35, fm_ratio=1.5, fm_index=0.15, fm_env=0.0, cut=5000, reso=0.2, key_track=0.5, a=0.01, s=1.0, r=0.12, fx=[DL(0.2, 0.3, 0.2), RV(0.2)])
G[87] = P(sub=1.0, wave=0.67, detune=0.7, add=0.4, nparts=3, cut=3500, reso=0.25, filt_env=0.3, fa=0.005, fd=0.25, fs=0.6, key_track=0.5, a=0.005, s=1.0, r=0.12, fx=[CH(0.3), RV(0.2)])

# ── Synth pad ───────────────────────────────────────────────────────────────
G[88] = P(add=0.7, nparts=8, rolloff=0.3, fm=0.3, fm_ratio=3.0, fm_index=0.2, fm_env=0.6, sub=0.3, wave=0.4, detune=0.4, cut=6000, lcut=0.2, lfo=0.4, a=0.6, d=0.5, s=0.8, r=1.5, fx=[CH(0.5, 0.1, 0.6), RV(0.55, 0.8)])
G[89] = P(sub=1.0, wave=0.5, detune=0.5, cut=1300, filt_env=0.2, fa=0.6, fd=1.0, fs=0.7, a=0.7, d=0.5, s=0.85, r=1.2, fx=[CH(0.6, 0.12, 0.7), RV(0.4, 0.75)])
G[90] = P(sub=1.0, wave=0.67, detune=0.7, cut=2500, filt_env=0.3, fa=0.3, fd=0.8, fs=0.6, a=0.3, d=0.5, s=0.85, r=0.8, fx=[CH(0.7, 0.18, 0.75), RV(0.35, 0.7)])
G[91] = P(sub=0.7, wave=0.67, add=0.5, nparts=8, detune=0.3, formant=0.9, vowel=0.1, cut=6000, a=0.8, d=0.5, s=0.9, r=1.3, vib=0.1, vdelay=0.6, lfo=4.5, fx=[CH(0.3, 0.1, 0.6), RV(0.6, 0.85)])
G[92] = P(sub=1.0, wave=0.55, detune=0.35, noise=0.04, cut=1500, reso=0.35, filt_env=0.3, fa=0.8, fd=1.0, fs=0.6, a=0.9, d=0.5, s=0.9, r=1.4, fx=[CH(0.3), RV(0.5, 0.8)])
G[93] = P(fm=0.7, fm_ratio=3.0, fm_index=0.5, fm_env=0.5, add=0.5, nparts=6, inharm=0.6, sub=0.0, cut=7000, a=0.4, d=0.8, s=0.7, r=1.5, lfo=0.3, lcut=0.2, fx=[CH(0.4), RV(0.55, 0.8)])
G[94] = P(add=0.6, nparts=9, rolloff=0.25, sub=0.6, wave=0.67, detune=0.4, formant=0.5, vowel=0.05, cut=8000, a=0.8, d=0.6, s=0.85, r=1.6, fx=[CH(0.5, 0.1, 0.7), RV(0.7, 0.9)])
G[95] = P(sub=1.0, wave=0.67, detune=0.4, cut=800, reso=0.4, filt_env=1.0, fa=1.4, fd=2.0, fs=0.4, lfo=0.3, lcut=0.2, a=0.8, d=0.6, s=0.85, r=1.4, fx=[CH(0.5), RV(0.5, 0.8)])

# ── Synth FX ────────────────────────────────────────────────────────────────
G[96] = P(sub=0.3, wave=0.0, noise=1.0, mode=1.0, cut=6000, a=0.3, s=1.0, r=1.0, breath=0.4, fx=[RV(0.4, 0.8)])
G[97] = P(fm=0.5, fm_ratio=1.5, fm_index=0.3, fm_env=0.3, add=0.5, nparts=8, sub=0.0, cut=5000, a=1.0, d=0.8, s=0.8, r=1.5, lfo=0.3, lcut=0.2, fx=[CH(0.5, 0.1, 0.7), RV(0.7, 0.9)])
G[98] = P(fm=1.0, fm_ratio=3.5, fm_index=0.35, fm_env=1.0, add=0.4, nparts=4, inharm=0.9, sub=0.0, cut=16000, a=0.001, d=2.5, s=0.0, r=1.5, fx=[RV(0.55, 0.8), CH(0.3)])
G[99] = P(string=0.7, t60=5.0, bright=0.3, pos=0.2, click=0.1, sub=0.45, wave=0.3, detune=0.4, cut=4000, a=0.02, d=1.0, s=0.85, r=0.9, fx=[CH(0.5), RV(0.6, 0.85)])
G[100] = P(sub=1.0, wave=0.67, add=0.5, nparts=12, rolloff=0.1, detune=0.3, cut=9000, filt_env=0.3, fa=0.3, fd=0.8, fs=0.7, a=0.3, d=0.5, s=0.85, r=0.9, fx=[CH(0.5), RV(0.5, 0.8)])
G[101] = P(fm=0.6, fm_ratio=1.75, fm_index=0.5, fm_env=0.4, sub=0.3, wave=0.3, formant=0.6, vowel=0.4, cut=6000, vib=0.6, lfo=2.0, a=0.5, d=0.8, s=0.7, r=1.2, fx=[RV(0.5, 0.8)])
G[102] = P(fm=0.4, fm_ratio=2.0, fm_index=0.3, fm_env=0.8, sub=0.5, wave=0.0, add=0.3, nparts=4, cut=9000, a=0.005, d=1.5, s=0.3, r=1.0, fx=[DL(0.35, 0.55, 0.5), RV(0.5, 0.8)])
G[103] = P(fm=0.8, fm_ratio=2.25, fm_index=0.6, fm_env=0.5, sub=0.2, wave=0.0, vib=0.5, lfo=1.5, pitch=6, ptime=0.2, cut=9000, a=0.1, d=1.2, s=0.6, r=1.5, fx=[DL(0.3, 0.5, 0.4), RV(0.45, 0.8)])

# ── Ethnic ──────────────────────────────────────────────────────────────────
G[104] = P(string=1.0, t60=3.0, bright=0.7, pos=0.1, click=0.3, sub=0.3, wave=0.67, pulse=0.15, detune=0.8, cut=6000, key_track=0.5, a=0.001, s=1.0, d=1.0, r=0.15, fx=[DR(0.25, 0.6), RV(0.25, 0.6)])
G[105] = P(string=1.0, t60=0.8, bright=1.0, pos=0.12, click=0.5, sub=0.15, wave=1.0, pulse=0.25, cut=14000, key_track=0.5, a=0.001, s=1.0, d=1.0, r=0.05, fx=[RV(0.15, 0.4)])
G[106] = P(string=1.0, t60=1.0, bright=0.9, pos=0.2, click=0.55, sub=0.1, wave=0.85, cut=10000, key_track=0.5, a=0.001, s=1.0, d=1.0, r=0.06, fx=[RV(0.18, 0.5)])
G[107] = P(string=1.0, t60=2.2, bright=0.6, pos=0.35, click=0.3, sub=0.05, wave=0.3, pitch=-0.7, ptime=0.08, cut=9000, key_track=0.5, a=0.001, s=1.0, d=1.0, r=0.2, fx=[RV(0.3, 0.65)])
G[108] = P(add=1.0, nparts=3, rolloff=0.4, inharm=0.5, damp=0.6, fm=0.2, fm_ratio=3.0, fm_index=0.2, fm_env=1.0, sub=0.2, wave=0.0, click=0.35, cut=9000, key_track=0.5, a=0.001, d=0.8, s=0.0, r=0.3, fx=[RV(0.25, 0.6)])
G[109] = P(sub=0.9, wave=0.95, pulse=0.3, add=0.4, nparts=8, odd_even=0.7, detune=0.4, cut=3200, formant=0.35, vowel=0.55, a=0.03, s=1.0, r=0.08, fx=[CH(0.3), RV(0.25)])
G[110] = P(**{**bowed, 'cut': 4200, 'vib': 0.3, 'noise': 0.03, 'a': 0.05, 'detune': 0.45}, fx=[RV(0.2, 0.5)])
G[111] = P(sub=0.9, wave=0.95, pulse=0.15, detune=0.6, cut=4500, formant=0.7, vowel=0.15, a=0.05, s=1.0, r=0.1, breath=0.05, vib=0.25, vdelay=0.3, lfo=5.5, fx=[CH(0.3), RV(0.3, 0.65)])

# ── Percussive ──────────────────────────────────────────────────────────────
G[112] = P(fm=1.0, fm_ratio=3.5, fm_index=0.5, fm_env=1.0, add=0.5, nparts=3, inharm=1.0, sub=0.0, click=0.1, cut=18000, a=0.001, d=1.5, s=0.0, r=0.8, fx=[RV(0.4, 0.7)])
G[113] = P(fm=0.9, fm_ratio=2.75, fm_index=0.4, fm_env=1.0, add=0.6, nparts=3, inharm=0.6, sub=0.0, click=0.4, cut=14000, a=0.001, d=0.4, s=0.0, r=0.2, fx=[RV(0.2)])
G[114] = P(add=1.0, nparts=3, rolloff=0.3, odd_even=0.5, inharm=0.25, fm=0.3, fm_ratio=2.0, fm_index=0.2, fm_env=1.0, sub=0.0, click=0.3, cut=9000, key_track=0.5, a=0.001, d=0.9, s=0.0, r=0.3, fx=[RV(0.3, 0.7)])
G[115] = P(sub=1.0, wave=0.0, click=0.8, pitch=12, ptime=0.02, cut=3500, reso=0.2, key_track=0.5, a=0.001, d=0.08, s=0.0, r=0.05, fx=[RV(0.15)])
G[116] = P(sub=0.9, wave=0.0, noise=0.3, add=0.5, nparts=3, rolloff=0.4, inharm=0.5, damp=1.0, click=0.6, pitch=12, ptime=0.18, cut=1200, key_track=0.3, a=0.001, d=0.5, s=0.0, r=0.3, fx=[RV(0.3, 0.7)])
G[117] = P(sub=0.9, wave=0.0, noise=0.15, add=0.3, nparts=3, inharm=0.5, damp=1.0, click=0.4, pitch=7, ptime=0.1, cut=2500, key_track=0.5, a=0.001, d=0.4, s=0.0, r=0.2, fx=[RV(0.25, 0.6)])
G[118] = P(sub=1.0, wave=0.0, click=0.3, pitch=24, ptime=0.1, cut=6000, a=0.001, d=0.35, s=0.0, r=0.15, fx=[RV(0.15)])
G[119] = P(sub=1.0, wave=0.0, noise=1.0, mode=1.0, cut=3000, filt_env=0.35, fa=1.5, fd=0.5, fs=1.0, a=1.5, d=0.1, s=1.0, r=0.05, fx=[RV(0.3, 0.6)])

# ── Sound effects ───────────────────────────────────────────────────────────
G[120] = P(string=0.5, t60=0.15, bright=1.0, click=0.9, breath=0.3, sub=0.0, cut=12000, a=0.001, d=0.1, s=0.0, r=0.05, fx=[RV(0.15)])
G[121] = P(sub=0.0, breath=1.0, a=0.2, s=1.0, r=0.3, fx=[RV(0.3, 0.7)])
G[122] = P(sub=0.5, wave=0.0, noise=1.0, cut=1500, lcut=0.8, lfo=0.15, a=1.0, s=1.0, r=1.5, fx=[RV(0.5, 0.85)])
G[123] = P(sub=1.0, wave=0.0, pitch=12, ptime=0.06, vib=1.0, lfo=9.0, cut=18000, a=0.01, d=0.12, s=0.0, r=0.05, fx=[RV(0.25, 0.6)])
G[124] = P(sub=1.0, wave=0.95, fm=0.4, fm_ratio=1.0, fm_index=0.1, fm_env=0.0, trem=0.9, lfo=12.0, cut=5000, a=0.005, s=1.0, r=0.05)
G[125] = P(sub=0.5, wave=0.0, noise=1.0, cut=900, trem=1.0, lfo=7.0, a=0.2, s=1.0, r=0.3, fx=[RV(0.3, 0.6)])
G[126] = P(sub=1.0, wave=0.0, noise=1.0, mode=1.0, cut=2500, reso=0.1, trem=0.8, lfo=11.0, a=0.15, s=1.0, r=0.4, fx=[RV(0.4, 0.7)])
G[127] = P(sub=0.8, wave=0.67, noise=1.0, click=1.0, pitch=24, ptime=0.08, cut=1500, filt_env=0.5, fa=0.001, fd=0.2, fs=0.0, a=0.001, d=0.25, s=0.0, r=0.2, fx=[RV(0.45, 0.75)])

assert len(G) == 128, len(G)


def fmt(v):
    return '%.4g' % v


def render(i):
    params, fx = G[i]
    lines = ['name = "%s"' % NAMES[i], 'type = synth']
    # keep order stable: sources first
    toks = ['%s=%s' % (k, fmt(v)) for k, v in params.items()]
    for j in range(0, len(toks), 6):
        lines.append(' '.join(toks[j:j + 6]))
    for name, ps in fx:
        lines.append('fx %s %s' % (name, ' '.join('%s=%s' % (k, fmt(v)) for k, v in ps.items())))
    return '\n'.join(lines)


if __name__ == '__main__':
    out = []
    for i in range(128):
        out.append('[%d]\n%s\n' % (i, render(i)))
    open(OUT, 'w', encoding='utf-8', newline='\n').write('\n'.join(out))
    print('wrote', OUT)
