"""Generate Ling Chip's bundled SNES-style samples (instruments/Chip/samples/*.wav).

Everything is synthesized here (no third-party recordings): 16-bit mono at 32704 Hz, where C4 (261.63 Hz) is exactly 125 samples, so
the looped sounds (strings, choir, brass, flute, voice) are a whole number of cycles long and loop without a click - every detuned
voice, the vibrato and the breath noise repeat exactly over the file too. One-shots (orchestra hit, slap bass, steel drum) decay to
silence. Run:  python tools/gen_chip_samples.py
"""
import os, wave
import numpy as np

SR = 32704
PERIOD = 125                      # samples per cycle of C4
L = PERIOD * 256                  # ~0.98 s: 256 cycles of C4, the loop length
OUT = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'instruments', 'Chip', 'samples')
rng = np.random.default_rng(7)
t = np.arange(L) / SR


def write(name, x, peak=0.85):
    x = np.asarray(x, dtype=np.float64)
    x = x - x.mean()
    x = x / (np.abs(x).max() + 1e-9) * peak
    os.makedirs(OUT, exist_ok=True)
    with wave.open(os.path.join(OUT, name + '.wav'), 'wb') as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(SR)
        w.writeframes((x * 32767).astype('<i2').tobytes())
    print('wrote', name, len(x), 'samples')


def cycles(k, vib_cycles=0, vib_depth=0.0):
    """phase (radians) of a tone of exactly k cycles over L, with optional vibrato of a whole number of cycles"""
    ph = 2 * np.pi * k * np.arange(L) / L
    if vib_cycles:
        ph = ph + vib_depth * np.sin(2 * np.pi * vib_cycles * np.arange(L) / L)
    return ph


def additive(k, amps, vib=(0, 0.0)):
    ph = cycles(k, *vib)
    return sum(a * np.sin(n * ph) for n, a in enumerate(amps, 1) if a)


def formant_gain(freqs, formants):
    """a vowel's spectral envelope: Gaussian bumps at the formants"""
    g = np.zeros_like(freqs, dtype=np.float64) + 0.05
    for f, bw, a in formants:
        g += a * np.exp(-((freqs - f) / bw) ** 2)
    return g


def periodic_noise(color=0.0):
    """noise that repeats every L samples (an FFT-built buffer), optionally darker"""
    spec = rng.normal(size=L // 2 + 1) + 1j * rng.normal(size=L // 2 + 1)
    f = np.fft.rfftfreq(L, 1 / SR)
    spec *= 1.0 / (1.0 + (f / 3000.0) ** (1 + color))
    return np.fft.irfft(spec, L)


def harmonic_tone(k, envelope, voices=((0, 1.0),), vib=(0, 0.0), nmax=60):
    """k cycles of the root over L; envelope(freq) gives each harmonic's level; voices: (cycle offset, gain) for an ensemble"""
    x = np.zeros(L)
    f0 = k * SR / L
    for dk, gv in voices:
        ph = cycles(k + dk, *vib)
        for n in range(1, nmax + 1):
            f = n * f0
            if f > SR * 0.45:
                break
            x += gv * envelope(f, n) * np.sin(n * ph + n * 0.37 * dk)
    return x


# ── looped ──────────────────────────────────────────────────────────────────────
K = 256  # C4 over L

# strings: an ensemble of three bowed saws (+-1 cycle over the loop = +-7 cents), a bright resonance near 2.5 kHz, soft top
def strings_env(f, n):
    return (1.0 / n) * (0.6 + 0.6 * np.exp(-((f - 2500) / 900) ** 2)) / (1 + (f / 6000) ** 2)
write('snes_strings', harmonic_tone(K, strings_env, voices=((0, 1.0), (-1, 0.8), (1, 0.8)), vib=(5, 0.0)))

# choir: "aah" formants (700 / 1220 / 2600 Hz) over a breathy source, three voices
def ah_env(f, n):
    return (1.0 / n ** 0.8) * formant_gain(np.array([f]), [(700, 130, 1.0), (1220, 120, 0.6), (2600, 200, 0.35)])[0]
choir = harmonic_tone(K, ah_env, voices=((0, 1.0), (-1, 0.7), (1, 0.7)))
write('snes_choir', choir + 0.04 * periodic_noise(1.0) * np.std(choir) / 0.01 * 0.01)

# brass: strong low-mid harmonics with a bright edge (formant ~1.2 kHz), two voices
def brass_env(f, n):
    return (1.0 / n ** 0.6) * (0.4 + np.exp(-((f - 1200) / 700) ** 2)) / (1 + (f / 5000) ** 3)
write('snes_brass', harmonic_tone(K, brass_env, voices=((0, 1.0), (1, 0.6))))

# flute: nearly a sine, a little 2nd / 3rd, and breath
fl = additive(K, [1.0, 0.18, 0.08, 0.03])
write('snes_flute', fl + 0.06 * periodic_noise(0.5) / np.std(periodic_noise(0.5)) * np.std(fl) * 0.3)

# voice "ah": one voice with a gentle 5 Hz vibrato (5 whole cycles over the loop)
def voice_env(f, n):
    return (1.0 / n ** 0.7) * formant_gain(np.array([f]), [(750, 110, 1.0), (1150, 100, 0.55), (2700, 180, 0.3), (3300, 250, 0.15)])[0]
write('voice_ah', harmonic_tone(K, voice_env, vib=(5, 0.012 * 2 * np.pi * 0 + 0.35)))

# ── one-shots ───────────────────────────────────────────────────────────────────
def oneshot_t(secs):
    return np.arange(int(SR * secs)) / SR

# orchestra hit: brass + strings stacked in octaves with a noisy attack, all decaying fast
tt = oneshot_t(0.9)
f0 = 261.63
hit = np.zeros_like(tt)
for mul, g in [(0.5, 0.8), (1.0, 1.0), (2.0, 0.6), (1.5, 0.4)]:
    for n in range(1, 30):
        f = n * f0 * mul
        if f > SR * 0.45:
            break
        hit += g * (1.0 / n ** 0.7) * np.sin(2 * np.pi * f * tt + rng.uniform(0, 6.28))
hit *= np.exp(-tt * 5.5)
attack = rng.normal(size=len(tt)) * np.exp(-tt * 40.0) * 0.6
write('orchestra_hit', hit + attack * np.abs(hit).max())

# slap bass (root C2): a Karplus-Strong string with a bright thumb attack
tt = oneshot_t(1.2)
f0 = 65.41
n = int(round(SR / f0))
buf = rng.uniform(-1, 1, n)
buf = np.convolve(buf, [0.5, 0.5], mode='same')
out = np.zeros(len(tt))
for i in range(len(tt)):
    j = i % n
    out[i] = buf[j]
    buf[j] = 0.996 * 0.5 * (buf[j] + buf[(j + 1) % n])
out *= np.exp(-tt * 1.8)
thumb = np.sin(2 * np.pi * f0 * 4 * tt) * np.exp(-tt * 60.0) * 0.8
write('slap_bass', out + thumb)

# steel drum: the pan's near-harmonic partials (1, 2, 3, 4 with slight stretch), fast attack, ringing decay
tt = oneshot_t(1.4)
f0 = 261.63
pan = np.zeros_like(tt)
for ratio, g, dec in [(1.0, 1.0, 2.2), (2.0, 0.7, 3.0), (2.98, 0.35, 4.0), (4.03, 0.25, 5.0), (5.1, 0.1, 7.0)]:
    pan += g * np.sin(2 * np.pi * f0 * ratio * tt) * np.exp(-tt * dec)
pan *= 1 - np.exp(-tt * 400.0)
write('steel_drum', pan)
