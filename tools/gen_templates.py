"""Generate assets/templates/*/project.json (ling-daw ProjectDoc schema)."""
import json, os

PAL = [0xED4A37, 0xF7941E, 0xF7D846, 0x45C870, 0x3BAAEB, 0x4A64D8, 0x9A53D6]
ROOT = os.path.join(os.path.dirname(__file__), '..', 'assets', 'templates')


def note(start, length, key, vel=0.85):
    return {"start": start, "len": length, "key": key, "vel": vel}


def clip(name, start, length, notes):
    return {"name": name, "start": start, "len": length, "midi_notes": notes}


def track(i, name, kind, patch, clips, level=0.8, pan=0.0, fx=None):
    return {"name": name, "color": PAL[i % 7], "kind": "instrument", "instrument": kind, "patch": patch,
            "level": level, "pan": pan, "muted": False, "solo": False, "effects": fx or [], "clips": clips}


def fx(name, **params):
    return {"name": name, "params": list(params.items()), "bypass": False}


def doc(name, bpm, tracks, master=None):
    return {"name": name, "tempo_bpm": bpm, "master_level": 0.9, "master_effects": master or [],
            "loop_on": True, "loop_start": 0.0, "loop_end": 16.0, "tracks": tracks}


def four_floor(bars):
    n = []
    for b in range(bars):
        o = b * 4
        for k in range(4):
            n.append(note(o + k, 0.25, 36, 1.0))
            n.append(note(o + k + 0.5, 0.25, 42, 0.55))
        n.append(note(o + 1, 0.25, 38, 0.95))
        n.append(note(o + 3, 0.25, 38, 0.95))
        n.append(note(o + 3.5, 0.25, 39, 0.6))
    n.append(note(bars * 4 - 0.5, 0.25, 45, 0.8))
    n.append(note(bars * 4 - 0.25, 0.25, 41, 0.8))
    return n


def edm():
    roots = [45, 41, 43, 40]  # Am F G E
    bass, chords, arp = [], [], []
    for b in range(4):
        r = roots[b] - 12
        for s in range(8):
            bass.append(note(b * 4 + s * 0.5, 0.4, r + (12 if s % 4 == 3 else 0), 0.9))
        for iv in (0, 3, 7, 12) if b != 1 and b != 2 else (0, 4, 7, 12):
            chords.append(note(b * 4, 3.8, roots[b] + 12 + iv, 0.55))
        scale = [0, 3, 7, 12, 15, 12, 7, 3] if b != 1 and b != 2 else [0, 4, 7, 12, 16, 12, 7, 4]
        for s in range(16):
            arp.append(note(b * 4 + s * 0.25, 0.2, roots[b] + 24 + scale[s % 8], 0.6))
    return doc("EDM Starter", 128.0, [
        track(4, "Drums", "drums", "instruments/Tight_Punchy.ling", [clip("Beat", 0, 16, four_floor(4))], 0.85),
        track(0, "Bass", "synth", "instruments/Sub_Bass.ling", [clip("Bassline", 0, 16, bass)], 0.8),
        track(6, "Chords", "synth", "instruments/Hybrid_Pad.ling", [clip("Chords", 0, 16, chords)], 0.6, -0.15),
        track(3, "Arp", "synth", "instruments/FM_Bell.ling", [clip("Arp", 0, 16, arp)], 0.55, 0.2),
    ], [fx("Compressor", threshold=0.7, ratio=0.25, attack=0.02, release=0.2, makeup=0.6)])


def ambient():
    ch = [(57, 60, 64, 67), (53, 57, 60, 64), (55, 59, 62, 65), (52, 55, 59, 62)]
    pad, bells, drone = [], [], []
    for b, c in enumerate(ch):
        for k in c:
            pad.append(note(b * 8, 7.8, k, 0.5))
        drone.append(note(b * 8, 7.9, c[0] - 24, 0.6))
    seq = [81, 76, 79, 74, 84, 79, 76, 72]
    for i, k in enumerate(seq * 2):
        bells.append(note(i * 2 + (0.5 if i % 3 == 0 else 0), 1.5, k, 0.45))
    return doc("Ambient Pads", 70.0, [
        track(6, "Pad", "synth", "instruments/Hybrid_Pad.ling", [clip("Pad", 0, 32, pad)], 0.7, 0.0,
              [fx("Reverb", mix=0.55, size=0.85, damp=0.5)]),
        track(4, "Bells", "synth", "instruments/FM_Bell.ling", [clip("Bells", 0, 32, bells)], 0.5, 0.25,
              [fx("Delay", time=0.45, feedback=0.5, mix=0.4), fx("Reverb", mix=0.4)]),
        track(1, "Drone", "synth", "instruments/Additive_Organ.ling", [clip("Drone", 0, 32, drone)], 0.45, -0.2),
    ])


def hiphop():
    beat = []
    for b in range(4):
        o = b * 4
        for k in (0, 2.5, 3.25 if b % 2 else 2.75):
            beat.append(note(o + k, 0.25, 36, 1.0))
        beat.append(note(o + 1, 0.25, 38, 0.95))
        beat.append(note(o + 3, 0.25, 38, 0.95))
        for s in range(8):
            beat.append(note(o + s * 0.5 + (0.08 if s % 2 else 0), 0.2, 42, 0.5 if s % 2 else 0.7))
    roots = [38, 38, 36, 41]
    bass, keys = [], []
    for b in range(4):
        bass.append(note(b * 4, 1.5, roots[b] - 12, 0.95))
        bass.append(note(b * 4 + 2.5, 1.0, roots[b] - 12, 0.85))
        for iv in (0, 3, 7, 10):
            keys.append(note(b * 4 + 0.5, 1.4, roots[b] + 12 + iv, 0.5))
            keys.append(note(b * 4 + 2.5, 1.2, roots[b] + 12 + iv, 0.45))
    return doc("Hip Hop", 90.0, [
        track(4, "Drums", "drums", "instruments/Deep_808.ling", [clip("Boom Bap", 0, 16, beat)], 0.9),
        track(0, "808", "synth", "instruments/Sub_Bass.ling", [clip("808", 0, 16, bass)], 0.85),
        track(2, "Keys", "synth", "instruments/Additive_Organ.ling", [clip("Keys", 0, 16, keys)], 0.5, 0.1,
              [fx("Reverb", mix=0.25)]),
    ], [fx("Compressor", threshold=0.65, ratio=0.3, attack=0.03, release=0.25, makeup=0.6)])


for d in (edm(), ambient(), hiphop()):
    folder = os.path.join(ROOT, d["name"])
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "project.json"), "w", encoding="utf-8") as f:
        json.dump(d, f, indent=1)
    print("wrote", folder)
