"""Ling Singer, step 2: a phoneme label for every 20 ms frame of every slice - the frames HuBERT's features have.

The phoneme recognizer (wav2vec2 XLSR-53 espeak, IPA, 50 frames a second like HuBERT) is run on each 16 kHz slice; its CTC output
is a spike at each phoneme's onset with blanks between, so each phoneme holds from its spike until the next one (a sung vowel
sustains through the blanks), and quiet frames (under 2 % of the slice's loudest) are silence. The labels are the recognizer's own
token ids (392) plus SP = 392 for silence.

Writes <exp>/4_phones/<name>.npy (int16, a label per frame) and <exp>/phones.tsv (the decoded phoneme string of every slice, to read).
Usage: python -I tools/singer/phones.py --exp C:/Users/User/Programs/MRVC/logs/LingSinger --gpu 1
"""
import argparse, glob, json, os
import numpy as np
import soundfile as sf
import torch
from transformers import Wav2Vec2ForCTC

ap = argparse.ArgumentParser()
ap.add_argument("--exp", required=True)
ap.add_argument("--gpu", default="1")
ap.add_argument("--model", default=os.path.expanduser("~/.cache/huggingface/hub/models--facebook--wav2vec2-xlsr-53-espeak-cv-ft/snapshots/2c733782da5604684829819a5eb744c193fe9398"))
a = ap.parse_args()

SP = 392
dev = f"cuda:{a.gpu}" if torch.cuda.is_available() else "cpu"
vocab = json.load(open(os.path.join(a.model, "vocab.json"), encoding="utf-8"))
inv = {v: k for k, v in vocab.items()}
m = Wav2Vec2ForCTC.from_pretrained(a.model).to(dev).eval()
out_dir = os.path.join(a.exp, "4_phones")
os.makedirs(out_dir, exist_ok=True)
names = sorted(glob.glob(os.path.join(a.exp, "1_16k_wavs", "*.wav")))
lines = []
for i, p in enumerate(names):
    name = os.path.splitext(os.path.basename(p))[0]
    x, sr = sf.read(p, dtype="float32")
    if x.ndim > 1:
        x = x.mean(axis=1)
    xin = (x - x.mean()) / (x.std() + 1e-7)
    with torch.no_grad():
        logits = m(torch.from_numpy(xin)[None].to(dev)).logits[0].float().cpu().numpy()
    T = logits.shape[0]
    ids = logits.argmax(-1)
    # each phoneme from its spike to the next spike
    lab = np.full(T, SP, dtype=np.int16)
    cur = SP
    prev = 0
    seq = []
    for t in range(T):
        k = int(ids[t])
        if k > 3 and k != prev:
            cur = k
            seq.append(inv.get(k, "?"))
        if k > 3:
            prev = k
        elif k == 0:
            prev = 0
        lab[t] = cur
    # silence where it is quiet
    hop = 320
    rms = np.array([np.sqrt(np.mean(x[j * hop:(j + 1) * hop] ** 2) + 1e-12) if j * hop < len(x) else 0.0 for j in range(T)])
    lab[rms < rms.max() * 0.02] = SP
    np.save(os.path.join(out_dir, name + ".npy"), lab)
    lines.append(f"{name}\t{T}\t{' '.join(seq)}")
    if i % 200 == 0:
        print(f"{i}/{len(names)} {name}: {' '.join(seq)[:100]}", flush=True)
with open(os.path.join(a.exp, "phones.tsv"), "w", encoding="utf-8") as f:
    f.write("\n".join(lines))
print(f"done: {len(names)} slices", flush=True)
