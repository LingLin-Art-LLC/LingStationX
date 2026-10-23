"""Generate the stylistic Ling Membrane drum kits into ../instruments/ (Kit_*.ling).
Every value is a normalised 0..1 parameter of the piece it names (see docs/DEV_NOTES.md). A kit may also name the newer per-piece knobs
(EXTRA: strike, shell, wires, tail, human, veltune, dynamics and the character knobs sub, snap, ring, fold, vary), which are written only
when given, and a kit bus (BUS: duck room glue smash tape boom air; boom / air 0.5 = flat), so the older kits' files stay as they were."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'instruments')

PIECES = ['kick', 'snare', 'tom', 'closed_hat', 'open_hat', 'crash', 'ride', 'clap']
ORDER = ['tune', 'decay', 'tension', 'hardness', 'body', 'level', 'click', 'tone', 'damp', 'purity', 'sweep', 'drive', 'gate', 'analog', 'swell', 'pan']
BASE = dict(tune=0.5, decay=0.5, tension=0.5, hardness=0.5, body=0.5, level=0.9, click=0.5, tone=0.5, damp=0.0, purity=0.0, sweep=0.5, drive=0.0, gate=0.0, analog=0.0, swell=0.0, pan=0.5)
EXTRA = ['strike', 'shell', 'wires', 'tail', 'human', 'veltune', 'dynamics', 'sub', 'snap', 'ring', 'fold', 'vary']
BUS = ['duck', 'room', 'glue', 'smash', 'tape', 'boom', 'air']
# the stage position each piece starts from
PAN = dict(kick=0.5, snare=0.5, tom=0.42, closed_hat=0.62, open_hat=0.62, crash=0.35, ride=0.66, clap=0.5)


def fx_rev(mix, size, damp): return 'fx Reverb mix=%.2f size=%.2f damp=%.2f' % (mix, size, damp)
def fx_comp(th, ratio, atk, rel, mk): return 'fx Compressor threshold=%.2f ratio=%.2f attack=%.2f release=%.2f makeup=%.2f' % (th, ratio, atk, rel, mk)
def fx_drive(a, m): return 'fx Drive amount=%.2f mix=%.2f' % (a, m)
def fx_chorus(m): return 'fx Chorus rate=0.15 depth=0.4 mix=%.2f' % m
def fx_eq(lo, mid, hi): return 'fx EQ low=%.2f mid=%.2f high=%.2f' % (lo, mid, hi)


KITS = {}

KITS['Jazz'] = (dict(
    kick=dict(tune=0.62, decay=0.5, tension=0.35, hardness=0.25, body=0.7, level=0.8, click=0.18, damp=0.25, purity=0.1, sweep=0.6),
    snare=dict(tune=0.6, decay=0.5, tension=0.3, hardness=0.15, body=0.35, level=0.7, click=0.1, tone=0.35, damp=0.3, swell=0.55),
    tom=dict(tune=0.58, decay=0.6, tension=0.3, hardness=0.25, body=0.7, level=0.75, click=0.15, damp=0.2),
    closed_hat=dict(decay=0.45, hardness=0.25, body=0.4, level=0.6, tone=0.4),
    open_hat=dict(decay=0.6, hardness=0.25, body=0.4, level=0.6, tone=0.4),
    crash=dict(tune=0.45, decay=0.55, hardness=0.3, body=0.4, level=0.65, tone=0.45),
    ride=dict(tune=0.55, decay=0.75, hardness=0.3, body=0.35, level=0.75, tone=0.55),
    clap=dict(decay=0.3, level=0.5, tone=0.4),
), [fx_rev(0.22, 0.45, 0.55)])

KITS['Rock'] = (dict(
    kick=dict(tune=0.5, decay=0.5, tension=0.5, hardness=0.65, body=0.75, level=1.0, click=0.65, purity=0.15, damp=0.3),
    snare=dict(tune=0.5, decay=0.55, tension=0.4, hardness=0.8, body=0.55, click=0.7, tone=0.6, drive=0.25),
    tom=dict(tune=0.5, decay=0.65, hardness=0.7, body=0.7, click=0.45, drive=0.15),
    closed_hat=dict(hardness=0.7, tone=0.55),
    open_hat=dict(hardness=0.7, tone=0.55, decay=0.55),
    crash=dict(decay=0.75, hardness=0.75, body=0.5, tone=0.6),
    ride=dict(decay=0.7, hardness=0.7, tone=0.6),
    clap=dict(level=0.6, tone=0.55),
), [fx_comp(0.55, 0.25, 0.15, 0.2, 0.6), fx_rev(0.28, 0.6, 0.4)])

KITS['Metal'] = (dict(
    kick=dict(tune=0.62, decay=0.3, tension=0.2, hardness=0.95, body=0.8, level=1.0, click=1.0, damp=0.8, purity=0.25, gate=0.18, drive=0.4),
    snare=dict(tune=0.7, decay=0.35, tension=0.3, hardness=1.0, body=0.45, click=0.95, tone=0.8, damp=0.5, drive=0.55, gate=0.4),
    tom=dict(tune=0.55, decay=0.5, hardness=0.9, body=0.75, click=0.8, damp=0.5, drive=0.3),
    closed_hat=dict(decay=0.3, hardness=1.0, tone=0.8, level=0.8, drive=0.3),
    open_hat=dict(decay=0.45, hardness=1.0, tone=0.8, level=0.8, drive=0.3),
    crash=dict(decay=0.85, hardness=1.0, tone=0.75, drive=0.3),
    ride=dict(decay=0.6, hardness=0.9, tone=0.8),
    clap=dict(level=0.6, tone=0.7),
), [fx_drive(0.3, 0.4), fx_comp(0.45, 0.4, 0.1, 0.2, 0.65), fx_rev(0.15, 0.4, 0.5)])

KITS['Funk'] = (dict(
    kick=dict(tune=0.55, decay=0.3, tension=0.4, hardness=0.6, body=0.6, level=0.95, click=0.55, damp=0.6),
    snare=dict(tune=0.62, decay=0.28, hardness=0.65, body=0.45, click=0.6, tone=0.6, damp=0.7),
    tom=dict(tune=0.55, decay=0.35, hardness=0.6, damp=0.6),
    closed_hat=dict(decay=0.3, hardness=0.65, tone=0.6),
    open_hat=dict(decay=0.45, hardness=0.65, tone=0.6),
    crash=dict(decay=0.5, hardness=0.65),
    ride=dict(decay=0.5, hardness=0.6),
    clap=dict(decay=0.3, tone=0.6),
), [fx_comp(0.5, 0.3, 0.1, 0.15, 0.6), fx_rev(0.1, 0.3, 0.5)])

KITS['Electro_808'] = (dict(
    kick=dict(tune=0.38, decay=0.95, tension=0.35, hardness=0.3, body=0.8, level=1.0, click=0.15, purity=1.0, sweep=0.65, drive=0.2),
    snare=dict(tune=0.5, decay=0.4, hardness=0.7, body=0.3, click=0.15, tone=0.55, drive=0.15, analog=0.85),
    tom=dict(tune=0.5, decay=0.6, tension=0.3, hardness=0.4, purity=1.0),
    closed_hat=dict(decay=0.35, hardness=0.6, tone=0.55, analog=1.0),
    open_hat=dict(decay=0.5, hardness=0.6, tone=0.55, analog=1.0),
    crash=dict(decay=0.6, tone=0.7, analog=1.0),
    ride=dict(decay=0.55, tone=0.6, analog=1.0),
    clap=dict(decay=0.55, tone=0.5, level=1.0),
), [fx_rev(0.12, 0.4, 0.5)])

KITS['House_909'] = (dict(
    kick=dict(tune=0.5, decay=0.45, tension=0.7, hardness=0.7, body=0.7, level=1.0, click=0.6, purity=0.85, sweep=0.35, drive=0.3),
    snare=dict(tune=0.5, decay=0.35, hardness=0.8, body=0.35, click=0.5, tone=0.7, drive=0.3, analog=1.0),
    tom=dict(tune=0.5, decay=0.45, tension=0.6, hardness=0.6, purity=0.8, sweep=0.3),
    closed_hat=dict(decay=0.25, hardness=0.8, tone=0.7, analog=0.9),
    open_hat=dict(decay=0.55, hardness=0.8, tone=0.7, analog=0.9),
    crash=dict(decay=0.7, tone=0.75, analog=0.8),
    ride=dict(decay=0.55, tone=0.7, analog=0.8),
    clap=dict(decay=0.4, tone=0.6, drive=0.15),
), [fx_comp(0.5, 0.4, 0.05, 0.3, 0.65), fx_rev(0.15, 0.5, 0.4)])

KITS['New_Wave'] = (dict(
    kick=dict(tune=0.5, decay=0.35, tension=0.6, hardness=0.6, body=0.7, level=1.0, click=0.55, purity=0.55, sweep=0.4, gate=0.3, drive=0.1),
    snare=dict(tune=0.5, decay=0.85, tension=0.4, hardness=0.8, body=0.5, click=0.6, tone=0.6, drive=0.2, gate=0.5, analog=0.5),
    tom=dict(tune=0.55, decay=0.6, tension=0.85, hardness=0.6, purity=0.7, sweep=0.8, drive=0.15, click=0.4),
    closed_hat=dict(decay=0.3, hardness=0.75, tone=0.65, analog=0.6),
    open_hat=dict(decay=0.5, hardness=0.75, tone=0.65, analog=0.5),
    crash=dict(decay=0.9, hardness=0.8, tone=0.7, analog=0.4),
    ride=dict(decay=0.5, tone=0.65),
    clap=dict(decay=0.5, tone=0.65, gate=0.35),
), [fx_rev(0.5, 0.8, 0.3), fx_chorus(0.25)])

KITS['LoFi'] = (dict(
    kick=dict(tune=0.42, decay=0.45, tension=0.3, hardness=0.2, body=0.75, level=1.0, click=0.2, damp=0.3, purity=0.35, drive=0.45),
    snare=dict(tune=0.45, decay=0.4, hardness=0.3, body=0.55, click=0.3, tone=0.25, damp=0.4, drive=0.5),
    tom=dict(tune=0.45, decay=0.5, hardness=0.25, tone=0.3, drive=0.3),
    closed_hat=dict(decay=0.35, hardness=0.3, tone=0.25, drive=0.3, level=0.6),
    open_hat=dict(decay=0.45, hardness=0.3, tone=0.25, drive=0.3, level=0.6),
    crash=dict(decay=0.6, tone=0.3, drive=0.2),
    ride=dict(tone=0.3, drive=0.2),
    clap=dict(decay=0.35, tone=0.3, drive=0.4, level=0.9),
), [fx_drive(0.25, 0.3), fx_eq(0.55, 0.5, 0.3), fx_rev(0.2, 0.5, 0.8)])

DISPLAY = {'Electro_808': 'Electro 808', 'House_909': 'House 909', 'New_Wave': 'New Wave', 'LoFi': 'Lo-Fi Hip-Hop'}


def write(key, pieces, fx, bus=None):
    name = 'Kit ' + DISPLAY.get(key, key)
    lines = ['# Ling Membrane kit - %s' % name, 'name = "%s"' % name, 'type = drums']
    for piece in PIECES:
        d = dict(BASE, pan=PAN[piece])
        d.update(pieces.get(piece, {}))
        unknown = set(pieces.get(piece, {})) - set(ORDER) - set(EXTRA)
        assert not unknown, unknown
        toks = ['%s.%s=%.3f' % (piece, k, d[k]) for k in ORDER]
        toks += ['%s.%s=%.3f' % (piece, k, d[k]) for k in EXTRA if k in pieces.get(piece, {})]
        for i in range(0, len(toks), 6):
            lines.append(' '.join(toks[i:i + 6]))
    if bus:
        assert not set(bus) - set(BUS), bus
        lines.append(' '.join('bus.%s=%.3f' % (k, bus[k]) for k in BUS if k in bus))
    lines += fx
    open(os.path.join(OUT, 'Kit_%s.ling' % key), 'w', encoding='utf-8', newline='\n').write('\n'.join(lines) + '\n')


# ── the kits that use the character knobs and the kit bus ────────────────────
# (pieces, track effects, kit bus)
KITS2 = {}

KITS2['Trap'] = (dict(
    kick=dict(tune=0.36, decay=0.97, tension=0.4, hardness=0.45, body=0.85, level=1.0, click=0.2, purity=1.0, sweep=0.7, drive=0.25, sub=0.8, snap=0.55),
    snare=dict(tune=0.58, decay=0.32, hardness=0.85, body=0.3, click=0.55, tone=0.75, analog=0.7, snap=0.4),
    tom=dict(tune=0.45, decay=0.7, purity=1.0, sub=0.4),
    closed_hat=dict(decay=0.18, hardness=0.85, tone=0.8, analog=1.0, level=0.75, vary=0.35),
    open_hat=dict(decay=0.45, hardness=0.85, tone=0.8, analog=1.0, level=0.7),
    crash=dict(decay=0.6, tone=0.75, analog=0.9),
    ride=dict(decay=0.5, tone=0.7, analog=0.9),
    clap=dict(decay=0.45, tone=0.7, level=1.0, drive=0.15),
), [], dict(glue=0.4, tape=0.2, boom=0.66, air=0.6))

KITS2['Techno_Hard'] = (dict(
    kick=dict(tune=0.42, decay=0.62, tension=0.75, hardness=0.85, body=0.8, level=1.0, click=0.7, purity=0.9, sweep=0.3, drive=0.55, sub=0.5, snap=0.6, fold=0.55),
    snare=dict(tune=0.55, decay=0.3, hardness=0.85, body=0.35, click=0.6, tone=0.65, analog=0.8, drive=0.3),
    tom=dict(tune=0.5, decay=0.4, purity=0.9, drive=0.3, fold=0.3),
    closed_hat=dict(decay=0.2, hardness=0.9, tone=0.75, analog=1.0, vary=0.3),
    open_hat=dict(decay=0.5, hardness=0.9, tone=0.75, analog=1.0),
    crash=dict(decay=0.7, tone=0.7, analog=0.8),
    ride=dict(decay=0.6, tone=0.75, analog=0.85, level=0.8),
    clap=dict(decay=0.55, tone=0.6, drive=0.3),
), [], dict(duck=0.6, room=0.25, smash=0.4, tape=0.3, boom=0.6, air=0.55))

KITS2['Drum_and_Bass'] = (dict(
    kick=dict(tune=0.55, decay=0.38, tension=0.55, hardness=0.8, body=0.75, level=1.0, click=0.75, damp=0.4, purity=0.4, snap=0.7, sub=0.3),
    snare=dict(tune=0.72, decay=0.4, tension=0.35, hardness=0.95, body=0.5, click=0.8, tone=0.75, damp=0.3, snap=0.6, ring=0.12, drive=0.2),
    tom=dict(tune=0.6, decay=0.45, hardness=0.8, damp=0.3),
    closed_hat=dict(decay=0.22, hardness=0.8, tone=0.8, level=0.75, vary=0.5),
    open_hat=dict(decay=0.4, hardness=0.8, tone=0.8, level=0.7),
    crash=dict(decay=0.75, hardness=0.8, tone=0.75),
    ride=dict(decay=0.6, hardness=0.75, tone=0.8, vary=0.4),
    clap=dict(decay=0.35, tone=0.7),
), [], dict(glue=0.35, smash=0.5, air=0.65, room=0.15))

KITS2['Boom_Bap'] = (dict(
    kick=dict(tune=0.45, decay=0.5, tension=0.35, hardness=0.4, body=0.8, level=1.0, click=0.35, damp=0.35, purity=0.4, drive=0.35, sub=0.3, vary=0.3),
    snare=dict(tune=0.47, decay=0.5, tension=0.35, hardness=0.55, body=0.6, click=0.45, tone=0.4, damp=0.3, drive=0.35, vary=0.4),
    tom=dict(tune=0.47, decay=0.5, hardness=0.4, tone=0.4, vary=0.3),
    closed_hat=dict(decay=0.3, hardness=0.45, tone=0.4, level=0.7, vary=0.5),
    open_hat=dict(decay=0.45, hardness=0.45, tone=0.4, level=0.65),
    crash=dict(decay=0.6, tone=0.4),
    ride=dict(decay=0.55, tone=0.45, vary=0.3),
    clap=dict(decay=0.4, tone=0.4, drive=0.3),
), [], dict(tape=0.55, smash=0.35, boom=0.6, air=0.4, room=0.2))

KITS2['Industrial'] = (dict(
    kick=dict(tune=0.4, decay=0.55, tension=0.6, hardness=0.95, body=0.8, level=1.0, click=0.85, damp=0.5, drive=0.6, fold=0.4, gate=0.3, sub=0.3),
    snare=dict(tune=0.5, decay=0.45, hardness=1.0, body=0.5, click=0.9, tone=0.7, drive=0.55, ring=0.6, gate=0.35),
    tom=dict(tune=0.45, decay=0.55, hardness=0.9, drive=0.45, ring=0.55),
    closed_hat=dict(decay=0.3, hardness=1.0, tone=0.85, drive=0.4, ring=0.4),
    open_hat=dict(decay=0.5, hardness=1.0, tone=0.85, drive=0.4, ring=0.4),
    crash=dict(decay=0.8, hardness=1.0, tone=0.8, ring=0.5, drive=0.3),
    ride=dict(decay=0.6, hardness=0.9, tone=0.8, ring=0.45),
    clap=dict(decay=0.4, tone=0.7, drive=0.5, gate=0.3),
), [], dict(smash=0.6, tape=0.5, room=0.45, duck=0.25))

KITS2['UK_Garage'] = (dict(
    kick=dict(tune=0.5, decay=0.45, tension=0.6, hardness=0.6, body=0.75, level=1.0, click=0.45, purity=0.8, sweep=0.4, sub=0.45, snap=0.4),
    snare=dict(tune=0.66, decay=0.25, hardness=0.8, body=0.4, click=0.7, tone=0.7, ring=0.3, analog=0.4),
    tom=dict(tune=0.55, decay=0.4, purity=0.6),
    closed_hat=dict(decay=0.2, hardness=0.75, tone=0.75, analog=0.6, vary=0.45, level=0.75),
    open_hat=dict(decay=0.4, hardness=0.75, tone=0.75, analog=0.6, level=0.7),
    crash=dict(decay=0.6, tone=0.7),
    ride=dict(decay=0.5, tone=0.7, level=0.8),
    clap=dict(decay=0.35, tone=0.7, level=0.95),
), [], dict(duck=0.35, glue=0.4, air=0.6, room=0.15))

KITS2['Stadium_Rock'] = (dict(
    kick=dict(tune=0.47, decay=0.6, tension=0.5, hardness=0.75, body=0.8, level=1.0, click=0.7, purity=0.2, damp=0.2, sub=0.25, snap=0.3, shell=0.4),
    snare=dict(tune=0.48, decay=0.75, tension=0.4, hardness=0.85, body=0.65, click=0.7, tone=0.6, drive=0.2, shell=0.35),
    tom=dict(tune=0.45, decay=0.8, hardness=0.75, body=0.75, click=0.5, shell=0.5),
    closed_hat=dict(hardness=0.75, tone=0.6, vary=0.25),
    open_hat=dict(hardness=0.75, tone=0.6, decay=0.6),
    crash=dict(decay=0.85, hardness=0.8, body=0.5, tone=0.65),
    ride=dict(decay=0.75, hardness=0.75, tone=0.65),
    clap=dict(level=0.6, tone=0.6),
), [], dict(room=0.6, glue=0.5, smash=0.3, boom=0.58, air=0.56))

KITS2['Brushes'] = (dict(
    kick=dict(tune=0.6, decay=0.45, tension=0.3, hardness=0.2, body=0.7, level=0.75, click=0.1, damp=0.35, purity=0.15, vary=0.4),
    snare=dict(tune=0.58, decay=0.6, tension=0.25, hardness=0.1, body=0.3, level=0.7, click=0.05, tone=0.3, swell=0.75, wires=0.7, tail=0.7, vary=0.6),
    tom=dict(tune=0.58, decay=0.6, hardness=0.15, body=0.7, click=0.1, damp=0.25, vary=0.4),
    closed_hat=dict(decay=0.45, hardness=0.2, body=0.4, level=0.55, tone=0.35, swell=0.3, vary=0.6),
    open_hat=dict(decay=0.6, hardness=0.2, body=0.4, level=0.55, tone=0.35),
    crash=dict(tune=0.45, decay=0.6, hardness=0.25, level=0.6, tone=0.4),
    ride=dict(tune=0.55, decay=0.8, hardness=0.25, level=0.7, tone=0.5, vary=0.5),
    clap=dict(decay=0.3, level=0.4, tone=0.35),
), [], dict(room=0.35, tape=0.25, air=0.45))

KITS2['Afro_Percussion'] = (dict(
    kick=dict(tune=0.52, decay=0.45, tension=0.4, hardness=0.55, body=0.75, level=0.95, click=0.4, damp=0.3, vary=0.35),
    snare=dict(tune=0.62, decay=0.35, hardness=0.7, body=0.55, click=0.6, tone=0.55, damp=0.4, vary=0.4),
    tom=dict(tune=0.62, decay=0.55, tension=0.55, hardness=0.7, body=0.75, click=0.45, strike=0.65, vary=0.5),
    closed_hat=dict(decay=0.35, hardness=0.6, tone=0.6, vary=0.55),
    open_hat=dict(decay=0.45, hardness=0.6, tone=0.6, vary=0.4),
    crash=dict(decay=0.6, hardness=0.6),
    ride=dict(decay=0.55, hardness=0.6, vary=0.4),
    clap=dict(decay=0.35, tone=0.55, vary=0.5),
), [], dict(glue=0.3, room=0.3, air=0.55))

KITS2['Hyperpop'] = (dict(
    kick=dict(tune=0.45, decay=0.7, tension=0.7, hardness=0.85, body=0.85, level=1.0, click=0.6, purity=1.0, sweep=0.4, drive=0.45, sub=0.6, snap=0.8, fold=0.3),
    snare=dict(tune=0.62, decay=0.35, hardness=0.9, body=0.35, click=0.7, tone=0.8, analog=0.8, snap=0.5, drive=0.3),
    tom=dict(tune=0.55, decay=0.5, purity=1.0, sub=0.3, snap=0.4),
    closed_hat=dict(decay=0.18, hardness=0.9, tone=0.85, analog=1.0, level=0.75),
    open_hat=dict(decay=0.4, hardness=0.9, tone=0.85, analog=1.0, level=0.7),
    crash=dict(decay=0.6, tone=0.8, analog=0.9),
    ride=dict(decay=0.5, tone=0.8, analog=0.9),
    clap=dict(decay=0.5, tone=0.8, level=1.0, drive=0.3),
), [], dict(duck=0.3, smash=0.5, tape=0.4, boom=0.7, air=0.7))

KITS2['Dembow'] = (dict(
    kick=dict(tune=0.42, decay=0.6, tension=0.55, hardness=0.7, body=0.8, level=1.0, click=0.5, purity=0.9, sweep=0.45, sub=0.55, snap=0.45),
    snare=dict(tune=0.6, decay=0.3, hardness=0.85, body=0.35, click=0.6, tone=0.7, analog=0.6),
    tom=dict(tune=0.55, decay=0.4, purity=0.8),
    closed_hat=dict(decay=0.2, hardness=0.8, tone=0.75, analog=0.8, level=0.75),
    open_hat=dict(decay=0.4, hardness=0.8, tone=0.75, analog=0.8),
    crash=dict(decay=0.6, tone=0.7),
    ride=dict(decay=0.5, tone=0.7),
    clap=dict(decay=0.45, tone=0.65, level=1.0),
), [], dict(glue=0.45, boom=0.62, air=0.58, duck=0.2))

KITS2['Dub'] = (dict(
    kick=dict(tune=0.44, decay=0.6, tension=0.35, hardness=0.4, body=0.85, level=1.0, click=0.25, damp=0.35, purity=0.5, sub=0.5),
    snare=dict(tune=0.66, decay=0.35, hardness=0.75, body=0.45, click=0.65, tone=0.55, ring=0.2, damp=0.3),
    tom=dict(tune=0.5, decay=0.6, hardness=0.5, body=0.75),
    closed_hat=dict(decay=0.3, hardness=0.5, tone=0.45, level=0.7, vary=0.35),
    open_hat=dict(decay=0.5, hardness=0.5, tone=0.45, level=0.65),
    crash=dict(decay=0.7, tone=0.5),
    ride=dict(decay=0.6, tone=0.5),
    clap=dict(decay=0.4, tone=0.5),
), [fx_rev(0.3, 0.75, 0.6)], dict(room=0.7, tape=0.6, air=0.35, boom=0.6))

DISPLAY.update({'Techno_Hard': 'Techno Hard', 'Drum_and_Bass': 'Drum and Bass', 'Boom_Bap': 'Boom Bap', 'UK_Garage': 'UK Garage', 'Stadium_Rock': 'Stadium Rock', 'Afro_Percussion': 'Afro Percussion'})

for k, (pieces, fx) in KITS.items():
    write(k, pieces, fx)
for k, (pieces, fx, bus) in KITS2.items():
    write(k, pieces, fx, bus)
print('wrote', len(KITS) + len(KITS2), 'kits to', OUT)
