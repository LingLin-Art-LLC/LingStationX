"""Ling Voice singer presets: instruments/Voice/*.ling and ling-daw's voice_presets.txt (see dsp/voice.rs)."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENGINE_TXT = os.path.join(ROOT, '..', 'ling', 'crates', 'ling-daw', 'src', 'voice_presets.txt')

# vowel gender bright breath whisp vib rate / depth / delay, attack release glide cons gain pan  (all 0..1)
PRESETS = [
    ('aria', dict(gender=0.9, bright=0.65, breath=0.1, vib_rate=0.55, vib_depth=0.4, vib_delay=0.35, attack=0.15, release=0.3, glide=0.12, cons=0.5)),
    ('mei', dict(gender=0.7, bright=0.55, breath=0.12, vib_rate=0.5, vib_depth=0.3, vib_delay=0.4, attack=0.15, release=0.3, glide=0.15, cons=0.5)),
    ('kai', dict(gender=0.35, bright=0.6, breath=0.1, vib_rate=0.45, vib_depth=0.25, vib_delay=0.4, attack=0.12, release=0.25, glide=0.15, cons=0.55)),
    ('ren', dict(gender=0.05, bright=0.45, breath=0.08, vib_rate=0.4, vib_depth=0.2, vib_delay=0.45, attack=0.15, release=0.3, glide=0.2, cons=0.55)),
    ('choir', dict(gender=0.6, bright=0.5, breath=0.15, vib_rate=0.4, vib_depth=0.1, vib_delay=0.3, attack=0.35, release=0.45, glide=0.15, cons=0.4)),
    ('whisper', dict(gender=0.55, bright=0.8, breath=0.3, whisp=0.9, vib_depth=0.0, attack=0.1, release=0.2, glide=0.1, cons=0.6, gain=0.9)),
    ('robot', dict(gender=0.4, bright=0.9, breath=0.0, vib_depth=0.0, attack=0.02, release=0.1, glide=0.0, cons=0.9)),
]


def text(name, p):
    toks = ['%s=%.3f' % (k, v) for k, v in p.items()]
    return '# Ling Voice patch - a formant singer; give notes IPA lyrics in the Piano Roll\nname = "%s"\ntype = voice\n%s\n' % (name, ' '.join(toks))


def main():
    out_dir = os.path.join(ROOT, 'instruments', 'Voice')
    os.makedirs(out_dir, exist_ok=True)
    engine = []
    for name, p in PRESETS:
        t = text(name, p)
        with open(os.path.join(out_dir, 'Voice_%s.ling' % name), 'w', encoding='utf-8', newline='\n') as f:
            f.write(t)
        engine.append('[%s]\n%s' % (name, t))
    with open(ENGINE_TXT, 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(engine))
    print('wrote %d voices' % len(PRESETS))


if __name__ == '__main__':
    main()
