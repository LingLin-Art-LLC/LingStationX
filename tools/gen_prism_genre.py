"""Ling Prism presets by genre: HyperPop, Deep House, Disco, Dance, EDM, Industrial, Atmos & Space, Synthwave and Lo-Fi.

Imported by gen_prism_fl.py (which owns the sound families: pad, lead, bass, pluck, arp, keys, stab, bell ...) and so by gen_prism.py,
which writes the patch files, the engine's preset text and the category file. CATEGORIES maps every preset made here to its genre.
"""

CATEGORIES = {}


def register(F, P, add):
    Patch, decay_env, rise_env = P.Patch, P.decay_env, P.rise_env
    pad, lead, bass, pluck, arp, keys, stab, bell, fxp = F['pad'], F['lead'], F['bass'], F['pluck'], F['arp'], F['keys'], F['stab'], F['bell'], F['fx']
    cur = {'cat': ''}

    def cat(name):
        cur['cat'] = name

    # every family call below registers a name through `add`; wrap it so the genre is recorded too
    def tag(fn):
        def w(name, *a, **k):
            CATEGORIES[name] = cur['cat']
            return fn(name, *a, **k)
        return w

    pad, lead, bass, pluck, arp, keys, stab, bell = (tag(f) for f in (pad, lead, bass, pluck, arp, keys, stab, bell))

    def custom(name, fn):
        CATEGORIES[name] = cur['cat']
        fxp(name, fn)

    # ── HyperPop: glitchy, candy-bright, pitched and crushed ────────────────────────
    cat('HyperPop')
    lead('Hyper Glitch Lead', 'saw', 5, 34, 11000, b='square', semi=12, mode='sync', amt=0.65, res=0.25, hz=0.45, hz1=12, hz2=19, dl=0.3, ch=0.4, warp=0.3)
    lead('Pixel Pop Lead', 'pulse', 2, 10, 9000, b='saw', semi=12, warp=0.5, res=0.2, vib=0.02, dl=0.25, rv=0.2, hz=0.25)
    pluck('Bubble Pluck Pop', 'sine', 1, 0, 4200, 0.22, b='bell', semi=19, lvl=0.45, env=0.5, ev=0.2, dl=0.35, rv=0.3, ch=0.3)
    arp('Sugar Rush Arp', 'pulse', 6200, 0.12, b='saw', semi=12, dl=0.45, dlt=0.375, rv=0.3, warp=0.55, ch=0.4, hz=0.3)
    stab('Autotune Stab', 'saw', 4, 20, 3200, 0.22, b='pulse', semi=12, env=0.7, dl=0.3, rv=0.35, hz=0.35, ch=0.4)
    bass('Gum Bass', 'saw', 520, 0.3, 0.55, sub=0.5, b='square', lvl=0.5, mode='ring', env=0.55, ev=0.18, glide=0.14, warp=0.25)
    lead('Pitched Vox Lead', 'spectral', 3, 16, 7000, b='organ', semi=12, lvl=0.5, res=0.2, glide=0.1, vib=0.03, dl=0.3, rv=0.35, ch=0.5, hz=0.5, hz1=12, hz2=-12)
    lead('Nightcore Saw', 'saw', 7, 46, 14000, b='saw', semi=19, lvl=0.5, hz=0.4, hz1=19, hz2=12, ch=0.5, dl=0.2, rv=0.3)
    pad('Crash Pad Hyper', 'saw', 6, 42, 5200, a=0.05, r=1.2, b='square', semi=12, ftype='lp12', ch=0.7, rv=0.5, hz=0.45, hz1=12, hz2=7, lfo=0.4)
    bell('Glitter Bell', 24, 1.6, 7600, 0.35, 0.5, hz=0.45)
    bass('Hyper 808', 'sine', 340, 0.15, 0.6, sub=0.8, b='saw', lvl=0.15, boct=0, d=0.9, s=0.0, env=0.7, ev=0.12, glide=0.2)
    pad('Rainbow Chord Pop', 'saw', 5, 30, 6000, a=0.02, r=0.5, b='pulse', semi=7, ch=0.6, rv=0.4, hz=0.3, hz1=12, hz2=19, ph=0.3)

    # ── Deep House: warm, round, late-night ──────────────────────────────────────────
    cat('Deep House')
    stab('Deep House Chord', 'saw', 3, 8, 1500, 0.34, b='square', semi=0, env=0.45, dl=0.35, rv=0.4, res=0.2, ch=0.3)
    stab('Warm Organ Stab', 'organ', 3, 6, 2400, 0.28, b='tri', semi=12, lvl=0.4, env=0.3, dl=0.25, rv=0.3, ch=0.4)
    bass('Rolling Deep Bass', 'saw', 520, 0.25, 0.25, sub=0.55, b='square', lvl=0.4, d=0.22, s=0.85, env=0.35, ev=0.2)
    bass('Sub Pulse Deep', 'sine', 620, 0.05, 0.1, sub=0.7, b='sine', lvl=0.0, d=0.2, s=0.7, env=0.1, ev=0.2)
    stab('Dub Stab Deep', 'saw', 2, 10, 1200, 0.45, b='saw', semi=7, lvl=0.35, env=0.4, dl=0.55, rv=0.5, res=0.3)
    pad('Velvet Pad', 'tri', 4, 12, 2200, a=0.9, r=1.8, b='saw', semi=12, lvl=0.35, ch=0.55, rv=0.5, ph=0.2)
    keys('Rhodes House', 'bell', 2, 7, 3600, d=1.3, s=0.2, b='tri', semi=12, lvl=0.35, ph=0.25, ch=0.45, rv=0.35)
    pluck('Pluck Chord Deep', 'saw', 3, 9, 900, 0.5, b='tri', semi=12, lvl=0.35, env=0.55, ev=0.4, dl=0.4, rv=0.4, ch=0.3)
    pad('Late Night Pad', 'saw', 4, 14, 1500, a=1.1, r=2.2, b='organ', semi=-12, lvl=0.4, ftype='lp24', ch=0.5, rv=0.65, lfo=0.1, drift=0.5)
    keys('Piano Stab Italo', 'organ', 2, 5, 3000, d=0.5, s=0.0, b='bell', semi=12, lvl=0.3, ph=0.0, ch=0.2, rv=0.35, rel=0.4)
    pad('Chord Smear House', 'saw', 5, 18, 2800, a=0.15, r=1.4, b='saw', semi=7, ftype='lp12', ch=0.6, rv=0.5, ph=0.35, lfo=0.2)
    lead('Deep Lead Whisper', 'tri', 2, 8, 4200, b='sine', semi=12, lvl=0.4, res=0.12, vib=0.015, dl=0.45, rv=0.5, ch=0.3)

    # ── Disco: strings, clav, octave bass, brass ────────────────────────────────────
    cat('Disco')
    pad('Disco Strings Lush', 'saw', 8, 22, 4800, a=0.25, r=0.9, b='saw', semi=12, lvl=0.4, ch=0.7, rv=0.4, ph=0.35)
    stab('Funky Clav Stab', 'pulse', 1, 4, 3200, 0.14, b='saw', semi=0, lvl=0.3, env=0.65, dl=0.1, rv=0.15, res=0.35, ch=0.2)
    bass('Octave Disco Bass', 'saw', 1100, 0.2, 0.2, sub=0.3, b='saw', lvl=0.4, boct=0, d=0.16, s=0.6, env=0.5, ev=0.14)
    pad('Philly Strings', 'saw', 6, 18, 5200, a=0.4, r=1.1, b='tri', semi=12, lvl=0.35, ch=0.8, rv=0.45, ph=0.25, lfo=0.15)
    pluck('Guitar Chop Disco', 'saw', 2, 6, 1400, 0.16, b='pulse', semi=12, lvl=0.3, env=0.7, ev=0.14, dl=0.0, rv=0.15, ch=0.2, res=0.3)
    stab('Brass Section Disco', 'saw', 4, 14, 3000, 0.4, b='saw', semi=12, lvl=0.4, env=0.55, dl=0.1, rv=0.2, res=0.2, ch=0.35)
    lead('Disco Lead Whistle', 'sine', 1, 0, 9000, b='tri', semi=12, lvl=0.25, res=0.05, vib=0.04, dl=0.2, rv=0.3)
    arp('Moroder Arp', 'saw', 2600, 0.12, b='pulse', semi=12, dl=0.35, dlt=0.375, rv=0.2, warp=0.2, ch=0.3, res=0.3)
    pad('Nu Disco Pad', 'saw', 5, 20, 3400, a=0.5, r=1.2, b='saw', semi=7, ch=0.6, rv=0.45, ph=0.3, hz=0.15)
    bass('Slap Bass Synth', 'pulse', 1500, 0.3, 0.3, sub=0.2, b='saw', lvl=0.4, boct=0, d=0.12, s=0.3, env=0.7, ev=0.1, warp=0.4)
    keys('Glitter Keys Disco', 'bell', 2, 8, 6000, d=0.9, s=0.1, b='tri', semi=19, lvl=0.35, ph=0.3, ch=0.5, rv=0.35)
    stab('Disco Chord Stab', 'saw', 3, 10, 2800, 0.22, b='square', semi=12, lvl=0.35, env=0.55, dl=0.2, rv=0.25, ch=0.4)

    # ── Dance: eurodance, rave, club ────────────────────────────────────────────────
    cat('Dance')
    lead('Eurodance Lead', 'saw', 3, 14, 6800, b='square', semi=12, mode='add', amt=0.4, res=0.25, vib=0.015, dl=0.3, rv=0.3, ch=0.3, warp=0.1)
    stab('Rave Piano Stab', 'organ', 2, 6, 3600, 0.3, b='saw', semi=0, lvl=0.35, env=0.5, dl=0.2, rv=0.3, ch=0.2)
    pad('Dance Pad Anthem', 'saw', 6, 26, 3400, a=0.35, r=1.4, b='saw', semi=12, ch=0.6, rv=0.55, hz=0.2)
    stab('Piano House Chord', 'bell', 3, 8, 4200, 0.45, b='organ', semi=12, lvl=0.35, env=0.35, dl=0.25, rv=0.4, ch=0.3)
    bass('Dance Bass Pump', 'saw', 640, 0.3, 0.3, sub=0.5, b='square', lvl=0.45, d=0.2, s=0.8, env=0.4, ev=0.18)
    stab('Rave Organ Stab', 'organ', 4, 12, 2600, 0.2, b='square', semi=7, lvl=0.4, env=0.4, dl=0.15, rv=0.2, ch=0.3)
    pluck('Club Pluck', 'saw', 2, 12, 700, 0.3, b='pulse', semi=12, lvl=0.35, env=0.6, ev=0.3, dl=0.35, rv=0.25, ch=0.2)
    arp('Euro Arp', 'pulse', 4200, 0.14, b='saw', semi=7, dl=0.4, dlt=0.375, rv=0.25, warp=0.35, ch=0.3, hz=0.15)
    lead('Diva Lead Synth', 'saw', 5, 20, 7400, b='saw', semi=7, mode='add', amt=0.4, res=0.18, glide=0.12, vib=0.02, dl=0.35, rv=0.4, ch=0.4)
    lead('Hands Up Lead', 'saw', 7, 38, 11000, b='saw', semi=12, hz=0.35, hz1=12, hz2=7, dl=0.25, rv=0.3, ch=0.4)
    bass('Bounce Bass', 'sine', 480, 0.15, 0.3, sub=0.6, b='saw', lvl=0.3, boct=0, d=0.28, s=0.3, env=0.5, ev=0.2, glide=0.1)
    lead('Dance Whistle', 'sine', 1, 0, 9500, b='tri', semi=19, lvl=0.2, res=0.05, vib=0.05, dl=0.35, rv=0.35)

    # ── EDM: big room, future bass, festival ──────────────────────────────────────
    cat('EDM')
    lead('Big Room Lead', 'saw', 7, 44, 9000, b='square', semi=0, mode='sync', amt=0.6, res=0.2, hz=0.3, dl=0.2, rv=0.3, ch=0.3)
    lead('Festival Supersaw', 'saw', 7, 50, 12000, b='saw', semi=12, lvl=0.5, hz=0.35, hz1=12, hz2=19, ch=0.5, dl=0.25, rv=0.35)
    pad('Future Bass Chord', 'saw', 6, 36, 4200, a=0.02, r=0.8, b='saw', semi=7, ftype='lp12', ch=0.8, rv=0.4, hz=0.4, hz1=12, hz2=-12, lfo=0.5)
    bass('Drop Growl Bass', 'saw', 480, 0.5, 0.6, sub=0.4, b='saw', lvl=0.6, n=2, det=16, mode='pm', env=0.5, ev=0.3, wob=2.0, hz=0.2)
    fxp('Riser Sweep EDM', lambda: Patch().osc_a('saw', 5, 30, 0.9, lvl=0.5).set(noise=0.7, noise__c=0.7).filt('hp', 300, 0.3, 0.2).amp(3.0, 0.5, 1.0, 0.3)
        .mseg(1, 4.0, rise_env(), 0, 2).route('m1', 'cut', 0.7).route('m1', 'pit', 0.25).fx(rv=0.5, ch=0.4, dl=0.2))
    CATEGORIES['Riser Sweep EDM'] = 'EDM'
    pluck('Pluck Lead Drop', 'saw', 3, 14, 900, 0.3, b='pulse', semi=12, lvl=0.4, env=0.65, ev=0.3, dl=0.4, rv=0.3, ch=0.4)
    pad('Progressive Pad', 'saw', 5, 22, 2600, a=0.8, r=1.8, b='tri', semi=12, ch=0.6, rv=0.6, ph=0.2, rise=6.0)
    stab('Anthem Stab', 'saw', 5, 26, 3800, 0.34, b='saw', semi=7, lvl=0.45, env=0.5, dl=0.2, rv=0.35, ch=0.4, hz=0.2)
    pad('Sidechain Pad', 'saw', 5, 22, 2800, a=0.02, r=0.6, b='saw', semi=12, gate=2.0, ch=0.5, rv=0.4, lfo=0.2)
    bass('Chain Bass EDM', 'saw', 700, 0.3, 0.35, sub=0.5, b='square', lvl=0.45, d=0.18, s=0.9, env=0.35, ev=0.16, glide=0.05)
    lead('Brostep Lead', 'saw', 3, 22, 3000, b='saw', semi=-12, mode='pm', amt=0.55, res=0.4, fenv=0.6, glide=0.1, dl=0.2, hz=0.2)
    arp('EDM Pluck Arp', 'saw', 5200, 0.1, b='pulse', semi=12, dl=0.4, dlt=0.375, rv=0.3, warp=0.3, ch=0.4, hz=0.2)

    # ── Industrial: metal, noise, machines ─────────────────────────────────────────
    cat('Industrial')
    bass('Industrial Bass', 'saw', 380, 0.5, 0.85, sub=0.35, b='square', lvl=0.6, mode='xor', env=0.4, ev=0.2, warp=0.3)
    lead('Metal Clang Lead', 'bell', 2, 40, 5000, b='square', semi=-5, lvl=0.6, mode='ring', amt=0.7, res=0.3, dl=0.2, rv=0.3, hz=0.3, hz1=-7, hz2=6)
    pad('Machine Drone', 'saw', 3, 8, 500, a=2.0, r=3.0, b='square', semi=-12, ftype='lp24', noise=0.25, rv=0.5, lfo=0.25, hz=0.3, hz1=-12, hz2=-24, drift=0.7)
    pad('Rust Pad', 'saw', 4, 40, 1400, a=1.2, r=2.0, b='saw', semi=-7, ftype='lp12', noise=0.3, ch=0.4, rv=0.5, hz=0.35, hz1=-12, hz2=5)
    stab('Factory Stab', 'square', 3, 30, 2400, 0.16, b='saw', semi=-12, lvl=0.5, env=0.6, dl=0.15, rv=0.3, res=0.4, mode='xor', hz=0.3)
    arp('Noise Seq Industrial', 'pulse', 3000, 0.1, b='square', semi=1, dl=0.3, dlt=0.25, rv=0.3, warp=0.6, mode='xor', res=0.4, hz=0.3)
    custom('Distorted Kick Tone', lambda: Patch().osc_a('sine', 1, lvl=0.9).set(sub=0.6, noise=0.25, noise__c=0.4).filt('lp24', 1800, 0.2, 0.8).amp(0.001, 0.4, 0.0, 0.1)
           .mseg(1, 0.12, [(0.0, 1.0), (0.15, 0.2), (1.0, 0.0)], 0, 1).route('m1', 'pit', 0.9).fx(hz_mix=0.15, hz1=-12, hz2=-24, rv=0.05))
    lead('Gnash Lead', 'saw', 3, 34, 2200, b='square', semi=-7, mode='ring', amt=0.6, res=0.5, fenv=0.5, dl=0.2, hz=0.3, hz1=-5, hz2=7)
    arp('Grinder Arp', 'saw', 1800, 0.12, b='square', semi=-12, dl=0.3, dlt=0.375, rv=0.2, warp=0.4, mode='ring', res=0.5)
    pad('Concrete Pad', 'square', 5, 28, 900, a=1.4, r=2.6, b='saw', semi=-12, ftype='lp24', noise=0.2, rv=0.6, lfo=0.15, drift=0.6)
    lead('Ring Mod Machine', 'saw', 2, 18, 4200, b='sine', semi=7, lvl=0.6, mode='ring', amt=0.8, res=0.25, dl=0.25, rv=0.3)
    bell('Cold Steel Bell', 14, 3.0, 4000, 0.55, 0.5, hz=0.25, tune='19 edo')
    for n in ('Industrial Bass', 'Metal Clang Lead'):
        CATEGORIES[n] = 'Industrial'

    # ── Atmos & Space: drones, washes, cosmic textures ───────────────────────────────
    cat('Atmos & Space')
    pad('Deep Space Drone', 'saw', 4, 14, 600, a=3.0, r=4.0, b='organ', semi=-12, ftype='lp24', rv=0.9, lfo=0.06, hz=0.3, hz1=-12, hz2=-24, drift=0.8, noise=0.1)
    pad('Nebula Wash', 'spectral', 5, 24, 3000, a=2.4, r=4.0, b='saw', semi=7, ch=0.7, rv=0.9, ph=0.4, lfo=0.08, hz=0.3, hz1=12, hz2=19)
    pad('Orbit Pad', 'tri', 4, 16, 2400, a=1.6, r=3.0, b='bell', semi=12, ch=0.6, rv=0.8, lfo=0.1, rise=8.0, ph=0.3)
    pad('Cosmic Choir', 'spectral', 4, 18, 2200, a=1.4, r=3.0, b='organ', semi=0, ch=0.7, rv=0.85, hz=0.3, hz1=12, hz2=7)
    pad('Event Horizon', 'saw', 6, 44, 450, a=3.5, r=5.0, b='square', semi=-12, ftype='lp24', rv=0.95, lfo=0.05, hz=0.4, hz1=-12, hz2=-24, drift=0.8)
    pad('Aurora Pad', 'tri', 5, 20, 4400, a=1.8, r=3.2, b='saw', semi=12, ch=0.8, rv=0.8, ph=0.5, lfo=0.12, hz=0.25)
    pad('Solar Wind', 'saw', 3, 12, 1800, a=2.2, r=3.0, b='tri', semi=12, noise=0.5, rv=0.7, lfo=0.14, rise=10.0)
    pad('Zero Gravity', 'bell', 4, 14, 3600, a=2.0, r=3.5, b='tri', semi=12, ch=0.6, rv=0.85, hz=0.35, hz1=12, hz2=24, lfo=0.07)
    bell('Crystal Cave', 17, 4.5, 6000, 0.45, 0.85, hz=0.3, tune='31 edo')
    pluck('Satellite Ping', 'sine', 1, 0, 5200, 0.9, b='bell', semi=24, lvl=0.4, env=0.2, ev=0.5, dl=0.6, rv=0.7, ch=0.2)
    bell('Interstellar Bell', 12, 5.0, 4800, 0.4, 0.9, hz=0.2, tune='slendro')
    pad('Dark Matter', 'square', 3, 8, 380, a=3.0, r=5.0, b='saw', semi=-24, ftype='lp24', noise=0.2, rv=0.9, lfo=0.05, drift=0.9)
    pad('Stellar Swell', 'saw', 5, 24, 2800, a=3.0, r=3.5, b='saw', semi=12, ch=0.6, rv=0.85, rise=9.0, hz=0.2)
    pad('Lunar Surface', 'tri', 3, 10, 1600, a=2.0, r=3.5, b='sine', semi=12, noise=0.25, ch=0.4, rv=0.85, lfo=0.06, drift=0.7)

    # ── Synthwave: neon leads, gated pads, outrun bass ───────────────────────────────
    cat('Synthwave')
    lead('Neon Lead', 'saw', 3, 16, 5200, b='square', semi=12, mode='add', amt=0.35, res=0.25, vib=0.02, dl=0.4, rv=0.4, ch=0.5)
    bass('Outrun Bass', 'saw', 520, 0.3, 0.3, sub=0.4, b='square', lvl=0.45, d=0.18, s=0.85, env=0.3, ev=0.14)
    pad('Retrowave Pad', 'saw', 5, 20, 2200, a=0.8, r=1.8, b='saw', semi=12, ch=0.8, rv=0.5, ph=0.3, lfo=0.15)
    arp('Sunset Arp', 'saw', 2800, 0.2, b='pulse', semi=12, dl=0.5, dlt=0.375, rv=0.4, warp=0.3, ch=0.5)
    stab('Eighties Brass Stab', 'saw', 5, 18, 2800, 0.5, b='saw', semi=12, lvl=0.45, env=0.5, dl=0.2, rv=0.3, ch=0.4)
    lead('Night Drive Lead', 'saw', 2, 12, 3800, b='tri', semi=0, lvl=0.4, res=0.2, vib=0.02, glide=0.08, dl=0.4, rv=0.45, ch=0.4)
    pad('Chrome Pad', 'saw', 4, 24, 3400, a=0.4, r=1.5, b='pulse', semi=7, ch=0.7, rv=0.5, hz=0.2, ph=0.35)
    pluck('Synthwave Pluck', 'saw', 2, 10, 1100, 0.35, b='pulse', semi=12, lvl=0.4, env=0.6, dl=0.45, rv=0.35, ch=0.4)
    bass('Arcade Bass', 'square', 760, 0.3, 0.35, sub=0.45, b='pulse', lvl=0.4, boct=0, d=0.15, s=0.7, env=0.45, ev=0.12, warp=0.3)
    pad('Miami Chord', 'saw', 4, 14, 2600, a=0.05, r=0.9, b='saw', semi=7, ch=0.6, rv=0.45, ph=0.4)

    # ── Lo-Fi & Chill ────────────────────────────────────────────────────────────
    cat('Lo-Fi')
    keys('Dusty Rhodes', 'bell', 2, 14, 2600, d=1.4, s=0.2, b='tri', semi=12, lvl=0.3, ph=0.15, ch=0.5, rv=0.3, hum=0.15)
    pad('Vinyl Pad', 'tri', 3, 18, 1800, a=0.9, r=1.8, b='saw', semi=12, noise=0.2, ch=0.5, rv=0.4, drift=0.8, lfo=0.1)
    keys('Chill Keys', 'organ', 2, 10, 2200, d=1.2, s=0.25, b='bell', semi=12, lvl=0.25, ph=0.1, ch=0.5, rv=0.35)
    pluck('Tape Pluck', 'tri', 2, 12, 1400, 0.5, b='sine', semi=12, lvl=0.35, env=0.5, ev=0.4, dl=0.4, rv=0.35, ch=0.4, res=0.12)
    bell('Lo-Fi Bell', 12, 1.8, 3200, 0.2, 0.4, hz=0.1)
    bass('Mellow Sub', 'sine', 500, 0.05, 0.12, sub=0.6, b='tri', lvl=0.2, boct=0, d=0.6, s=0.6, env=0.1)
    lead('Warm Wobble Lead', 'tri', 2, 14, 3000, b='saw', semi=0, lvl=0.25, res=0.12, vib=0.05, dl=0.3, rv=0.4, ch=0.5)
    keys('Late Study Chord', 'tri', 3, 12, 2000, d=1.6, s=0.3, b='organ', semi=12, lvl=0.3, ph=0.2, ch=0.6, rv=0.45, hum=0.1)
    return CATEGORIES
