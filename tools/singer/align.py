"""Ling Singer, step 2b: labels in the DAW's own phonemes. Every slice's words (Whisper large-v3) go through the DAW's lyric
pronunciation (lyricfit::syllabify_line with the CMU dictionary - tests/g2p_dump.rs), and that phoneme sequence is force-aligned
to the slice with the phoneme recognizer's frame probabilities (torchaudio CTC forced alignment). So the singing model learns from
exactly the phonemes the DAW will ask it to sing.

Each phoneme holds from its first aligned frame until the next one starts; quiet frames are silence (SP). Slices whose transcript is
empty, not English, or that align badly (mean phoneme probability under --min-prob) are left out.
Writes <exp>/4_phones_g2p/<name>.npy and <exp>/align.tsv (name, language, words, phonemes, score).
Usage: python tools/singer/align.py --exp C:/Users/User/Programs/MRVC/logs/LingSinger --ling C:/Users/User/Programs/ling --gpu 0
"""
import argparse, glob, json, os, subprocess, sys, warnings
import numpy as np, soundfile as sf, torch, torchaudio

warnings.filterwarnings("ignore")
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from sing import tokens, RECOG

ap = argparse.ArgumentParser()
ap.add_argument("--exp", required=True)
ap.add_argument("--ling", required=True)
ap.add_argument("--gpu", default="0")
ap.add_argument("--min-prob", type=float, default=0.25)
ap.add_argument("--model", default=os.path.dirname(RECOG))
a = ap.parse_args()
dev = f"cuda:{a.gpu}"
SP = 392
names = sorted(os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(a.exp, "1_16k_wavs", "*.wav")))
trans_path = os.path.join(a.exp, "whisper.tsv")

# 1. the words of every slice
if not os.path.exists(trans_path):
    import whisper
    wm = whisper.load_model("large-v3", device=dev)
    rows = []
    for i, n in enumerate(names):
        x, _ = sf.read(os.path.join(a.exp, "1_16k_wavs", n + ".wav"), dtype="float32")
        r = wm.transcribe(x, fp16=True, condition_on_previous_text=False)
        segs = r.get("segments", [])
        nsp = min([s.get("no_speech_prob", 0.0) for s in segs], default=1.0)
        text = " ".join(r["text"].split()).replace("\t", " ")
        rows.append(f"{n}\t{r['language']}\t{nsp:.2f}\t{text}")
        if i % 200 == 0:
            print(f"whisper {i}/{len(names)} {n} [{r['language']}] {text[:80]}", flush=True)
    open(trans_path, "w", encoding="utf-8").write("\n".join(rows))
    del wm
    torch.cuda.empty_cache()
trans = {}
for l in open(trans_path, encoding="utf-8"):
    f = l.rstrip("\n").split("\t")
    if len(f) == 4:
        trans[f[0]] = (f[1], float(f[2]), f[3])

# 2. the DAW's pronunciation of the English ones
inp = os.path.join(a.exp, "g2p_in.tsv")
out = os.path.join(a.exp, "g2p_out.tsv")
eng = {n: t for n, (lang, nsp, t) in trans.items() if lang == "en" and nsp < 0.6 and len(t.split()) >= 1}
open(inp, "w", encoding="utf-8").write("\n".join(f"{n}\t{t}" for n, t in eng.items()))
lsx = os.path.dirname(os.path.dirname(HERE))
env = dict(os.environ, LYR_IN=inp, LYR_OUT=out, LING_CMUDICT=os.path.join(lsx, "assets", "lexicon", "cmudict.txt"))
# the built test binary when there is one (no rebuild: the repository may be mid-edit), else cargo builds and runs it
bins = sorted(glob.glob(os.path.join(a.ling, "target", "debug", "deps", "g2p_dump-*.exe")), key=os.path.getmtime)
if bins:
    subprocess.run([bins[-1], "--ignored"], cwd=a.ling, env=env, check=True, capture_output=True)
else:
    subprocess.run(["cargo", "test", "-p", "ling-daw", "--test", "g2p_dump", "--", "--ignored"], cwd=a.ling, env=env, check=True, capture_output=True)
ipa = {}
for l in open(out, encoding="utf-8"):
    n, _, s = l.rstrip("\n").partition("\t")
    ipa[n] = s

# 3. forced alignment
from transformers import Wav2Vec2ForCTC
vocab = json.load(open(RECOG, encoding="utf-8"))
m = Wav2Vec2ForCTC.from_pretrained(a.model).to(dev).eval()
od = os.path.join(a.exp, "4_phones_g2p")
os.makedirs(od, exist_ok=True)
rows, kept = [], 0
for i, n in enumerate(names):
    if n not in ipa or not ipa[n].strip():
        continue
    toks = tokens(ipa[n].replace(" ", ""), vocab)
    ids = [vocab[t] for t in toks if t in vocab]
    x, _ = sf.read(os.path.join(a.exp, "1_16k_wavs", n + ".wav"), dtype="float32")
    xin = (x - x.mean()) / (x.std() + 1e-7)
    with torch.no_grad():
        lp = torch.log_softmax(m(torch.from_numpy(xin)[None].to(dev)).logits.float(), -1)
    T = lp.shape[1]
    if not ids or len(ids) * 1 >= T:
        continue
    try:
        path, scores = torchaudio.functional.forced_align(lp, torch.tensor([ids], device=dev, dtype=torch.int32), blank=0)
    except Exception:
        continue
    # one span per target phoneme (repeats separated by blanks are told apart)
    spans = torchaudio.functional.merge_tokens(path[0], scores[0].exp())
    if len(spans) != len(ids):
        continue
    starts = [sp.start for sp in spans]
    prob = float(np.mean([sp.score for sp in spans]))
    lab = np.full(T, SP, dtype=np.int16)
    for j, s in enumerate(starts):
        e = starts[j + 1] if j + 1 < len(starts) else T
        lab[s:e] = ids[j]
    hop = 320
    rms = np.array([np.sqrt(np.mean(x[j * hop:(j + 1) * hop] ** 2) + 1e-12) if j * hop < len(x) else 0.0 for j in range(T)])
    lab[rms < rms.max() * 0.02] = SP
    rows.append(f"{n}\t{trans[n][0]}\t{trans[n][2]}\t{ipa[n]}\t{prob:.3f}")
    if prob >= a.min_prob:
        np.save(os.path.join(od, n + ".npy"), lab)
        kept += 1
    if i % 200 == 0:
        print(f"align {i}/{len(names)} {n} p={prob:.2f} {ipa[n][:70]}", flush=True)
open(os.path.join(a.exp, "align.tsv"), "w", encoding="utf-8").write("\n".join(rows))
print(f"done: {len(trans)} transcribed, {len(eng)} English, {len(rows)} aligned, {kept} kept (mean phoneme probability >= {a.min_prob})", flush=True)
