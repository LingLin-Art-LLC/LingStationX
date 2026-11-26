"""Ling Singer: sing a score. Notes with IPA lyrics (as Ling Voice notes carry them: syllables joined by '-', a leading '~' = tied
to the note before) become 20 ms phoneme frames and a pitch curve; the singing model turns them into HuBERT features and the RVC
voice sings them.

  * phonemes: each syllable's IPA is cut into the recognizer's tokens (longest match); its onset consonants take ~60 ms each at
    the start of the note, its coda consonants ~50 ms each at the end, the vowel holds the rest; a note with several syllables
    shares its length out evenly; a tied note holds the last vowel; rests are silence.
  * pitch: each note's frequency, a 35 ms glide from the note before when they touch, vibrato (5.5 Hz, up to 25 cents) easing in
    after 300 ms on long notes; RVC's coarse pitch and its Hz pitch at 100 frames a second.

Score JSON: {"bpm": 120, "notes": [{"start": beats, "len": beats, "key": midi, "vel": 0..1, "lyric": "ɡʊd-naɪt"}, ...]}
Usage: python tools/singer/sing.py --score s.json --out out.wav [--mrvc ... --name LingSinger --singer .../singer --gpu 0]
"""
import argparse, json, math, os, sys
import numpy as np, soundfile as sf, torch, torch.nn.functional as F

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from train_singer import Singer, phone_pos, SP

RECOG = os.path.expanduser("~/.cache/huggingface/hub/models--facebook--wav2vec2-xlsr-53-espeak-cv-ft/snapshots/2c733782da5604684829819a5eb744c193fe9398/vocab.json")
VOWELS = set("aeiouyæɑɒɐɔəɘɛɜɞɪʊʌɤɯɨʉøœɶɚɝ")


def tokens(ipa, vocab):
    """IPA text -> the recognizer's tokens, longest match first (unknown symbols are skipped)"""
    keys = sorted((k for k in vocab if not k.startswith("<") and k != "|"), key=len, reverse=True)
    out, i = [], 0
    s = ipa.replace("ˈ", "").replace("ˌ", "").replace(".", "").replace(" ", "")
    while i < len(s):
        for k in keys:
            if s.startswith(k, i):
                out.append(k)
                i += len(k)
                break
        else:
            i += 1
    return out


def is_vowel(tok):
    return any(c in VOWELS for c in tok)


def coarse_f0(hz):
    """RVC's coarse pitch (1..255, mel-spaced between 50 and 1100 Hz)"""
    mel = 1127.0 * np.log(1.0 + hz / 700.0)
    lo, hi = 1127.0 * math.log(1 + 50 / 700.0), 1127.0 * math.log(1 + 1100 / 700.0)
    c = np.where(hz > 0, (mel - lo) * 254.0 / (hi - lo) + 1.0, 1.0)
    return np.clip(np.rint(c), 1, 255).astype(np.int64)


def frames_for(score, vocab):
    bpm = float(score.get("bpm", 120.0))
    spb = 60.0 / bpm
    notes = sorted(score["notes"], key=lambda n: n["start"])
    end_s = max(n["start"] + n["len"] for n in notes) * spb + 0.3
    T = int(end_s * 50) + 1
    lab = np.full(T, SP, dtype=np.int64)
    hz100 = np.zeros(T * 2, dtype=np.float64)
    last_vowel = None
    prev_end, prev_key = None, None
    for n in notes:
        a, b = int(round(n["start"] * spb * 50)), int(round((n["start"] + n["len"]) * spb * 50))
        b = max(b, a + 2)
        lyric = n.get("lyric", "") or "a"
        tied = lyric.startswith("~")
        sylls = [s for s in lyric.lstrip("~").split("-") if s] or ([last_vowel] if tied and last_vowel else ["a"])
        each = (b - a) / len(sylls)
        for k, syl in enumerate(sylls):
            s0, s1 = int(a + k * each), int(a + (k + 1) * each)
            toks = tokens(syl, vocab) if syl else []
            vi = [i for i, t in enumerate(toks) if is_vowel(t)]
            if not vi:
                toks = toks + ["a"]
                vi = [len(toks) - 1]
            on, nuc, coda = toks[: vi[0]], toks[vi[0] : vi[-1] + 1], toks[vi[-1] + 1 :]
            room = s1 - s0
            c_on = min(3 * len(on), room // 3)
            c_co = min(int(2.5 * len(coda)), room // 4)
            t = s0
            for i, tok in enumerate(on):
                d = c_on // max(1, len(on)) if i < len(on) - 1 else c_on - (c_on // max(1, len(on))) * (len(on) - 1)
                lab[t : t + d] = vocab.get(tok, SP)
                t += d
            vend = s1 - c_co
            for i, tok in enumerate(nuc):
                d = (vend - t) // (len(nuc) - i) if i < len(nuc) - 1 else vend - t
                lab[t : t + d] = vocab.get(tok, SP)
                t += d
            for i, tok in enumerate(coda):
                d = c_co // len(coda) if i < len(coda) - 1 else s1 - t
                lab[t : t + d] = vocab.get(tok, SP)
                t += d
            last_vowel = nuc[-1]
        # pitch at 100 Hz: the note, a glide in when it touches the one before, vibrato on long notes
        f = 440.0 * 2 ** ((n["key"] - 69) / 12.0)
        a2, b2 = a * 2, b * 2
        idx = np.arange(a2, min(b2, len(hz100)))
        tsec = (idx - a2) / 100.0
        cents = np.zeros_like(tsec)
        if prev_end is not None and abs(prev_end - a) <= 2 and prev_key is not None:
            g = np.clip(1 - tsec / 0.035, 0, 1)
            cents += (prev_key - n["key"]) * 100.0 * g
        vib = np.clip((tsec - 0.3) / 0.25, 0, 1) * 25.0 * np.sin(2 * math.pi * 5.5 * tsec)
        hz100[idx] = f * 2 ** ((cents + vib) / 1200.0)
        prev_end, prev_key = b, n["key"]
    # unvoiced in silence
    lab100 = np.repeat(lab, 2)[: len(hz100)]
    hz100[lab100 == SP] = 0.0
    return lab, hz100


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--score", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--mrvc", default=os.environ.get("MRVC_DIR", "../MRVC"))
    ap.add_argument("--name", default="LingSinger")
    ap.add_argument("--singer", default=os.environ.get("LING_SINGER_DIR", "../LingSinger/singer"))
    ap.add_argument("--gpu", default="0")
    ap.add_argument("--transpose", type=float, default=0.0)
    a = ap.parse_args()
    dev = f"cuda:{a.gpu}" if torch.cuda.is_available() else "cpu"
    sys.path.insert(0, a.mrvc)
    from lib.infer_pack.models import SynthesizerTrnMs768NSFsid

    vocab = json.load(open(RECOG, encoding="utf-8"))
    score = json.load(open(a.score, encoding="utf-8"))
    for n in score["notes"]:
        n["key"] = n["key"] + a.transpose
    lab, hz = frames_for(score, vocab)
    print(f"PROGRESS 20 phonemes and pitch ({len(lab)} frames)", flush=True)

    st = np.load(os.path.join(a.singer, "stats.npz"))
    sm = Singer().to(dev).eval()
    sm.load_state_dict(torch.load(os.path.join(a.singer, "singer.pt"), map_location="cpu")["model"])
    coarse = coarse_f0(hz)
    with torch.no_grad():
        c50 = torch.as_tensor(coarse[::2][: len(lab)], device=dev)[None]
        pred = sm(torch.as_tensor(lab, device=dev)[None], c50, torch.as_tensor(phone_pos(lab), device=dev)[None])[0]
        feats = pred.cpu().numpy() * st["std"] + st["mean"]
    print("PROGRESS 50 the voice", flush=True)

    cpt = torch.load(os.path.join(a.mrvc, "weights", a.name + ".pth"), map_location="cpu")
    cpt["config"][-3] = cpt["weight"]["emb_g.weight"].shape[0]
    net_g = SynthesizerTrnMs768NSFsid(*cpt["config"], is_half=False)
    del net_g.enc_q
    net_g.load_state_dict(cpt["weight"], strict=False)
    net_g = net_g.eval().to(dev).float()
    sr = cpt["config"][-1]
    with torch.no_grad():
        ph = torch.as_tensor(feats, device=dev, dtype=torch.float32)[None]
        ph = F.interpolate(ph.permute(0, 2, 1), scale_factor=2).permute(0, 2, 1)
        T = min(ph.shape[1], len(coarse))
        audio = net_g.infer(ph[:, :T], torch.tensor([T], device=dev), torch.as_tensor(coarse[:T], device=dev)[None], torch.as_tensor(hz[:T], device=dev, dtype=torch.float32)[None], torch.tensor([0], device=dev))[0][0, 0].cpu().numpy()
    peak = float(np.abs(audio).max()) or 1.0
    sf.write(a.out, (audio / peak * 0.89).astype(np.float32), sr)
    print(f"PROGRESS 100 wrote {a.out} ({len(audio) / sr:.1f} s at {sr} Hz)", flush=True)


if __name__ == "__main__":
    main()
