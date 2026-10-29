"""Ling Singer, step 5: how intelligible is it? Held-out phrases (files the singing model never saw) are sung three ways and
transcribed by Whisper large-v3:

  original   - the recording itself (its transcript is the reference)
  rvc-real   - the RVC voice from the recording's own HuBERT features and pitch (the best the voice can do)
  singer     - the RVC voice from the singing model's features, predicted from the phonemes + pitch alone

and the word error rate of each against the reference is printed; the audio goes to <out>/eval/.
Usage: python -I tools/singer/eval_singer.py --mrvc C:/Users/User/Programs/MRVC --name LingSinger --singer C:/Users/User/Programs/LingSinger/singer --gpu 1 --n 24
"""
import argparse, glob, os, sys, re, random
import numpy as np, soundfile as sf, torch, torch.nn.functional as F

ap = argparse.ArgumentParser()
ap.add_argument("--mrvc", required=True)
ap.add_argument("--name", default="LingSinger")
ap.add_argument("--singer", required=True)
ap.add_argument("--gpu", default="1")
ap.add_argument("--n", type=int, default=24)
ap.add_argument("--labels", default="4_phones")
a = ap.parse_args()
dev = f"cuda:{a.gpu}"
sys.path.insert(0, a.mrvc)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lib.infer_pack.models import SynthesizerTrnMs768NSFsid
from train_singer import Singer, phone_pos, SP
import whisper

exp = os.path.join(a.mrvc, "logs", a.name)
cpt = torch.load(os.path.join(a.mrvc, "weights", a.name + ".pth"), map_location="cpu")
cpt["config"][-3] = cpt["weight"]["emb_g.weight"].shape[0]
net_g = SynthesizerTrnMs768NSFsid(*cpt["config"], is_half=False)
del net_g.enc_q
net_g.load_state_dict(cpt["weight"], strict=False)
net_g = net_g.eval().to(dev).float()
tgt_sr = cpt["config"][-1]

st = np.load(os.path.join(a.singer, "stats.npz"))
mean, std = torch.tensor(st["mean"], device=dev), torch.tensor(st["std"], device=dev)
val_files = set(str(v) for v in st["val"])
sm = Singer().to(dev).eval()
sm.load_state_dict(torch.load(os.path.join(a.singer, "singer.pt"), map_location="cpu")["model"])

def rvc(feats, coarse, nsf):
    """feats [T, 768] at 50 Hz, coarse / nsf at 100 Hz -> audio at the voice's rate"""
    with torch.no_grad():
        ph = torch.as_tensor(feats, device=dev, dtype=torch.float32)[None]
        ph = F.interpolate(ph.permute(0, 2, 1), scale_factor=2).permute(0, 2, 1)
        T = min(ph.shape[1], len(coarse))
        ph = ph[:, :T]
        p = torch.as_tensor(coarse[:T], device=dev, dtype=torch.long)[None]
        pf = torch.as_tensor(nsf[:T], device=dev, dtype=torch.float32)[None]
        out = net_g.infer(ph, torch.tensor([T], device=dev), p, pf, torch.tensor([0], device=dev))[0]
    return out[0, 0].float().cpu().numpy()

names = sorted(os.path.splitext(os.path.basename(p))[0] for p in glob.glob(os.path.join(exp, a.labels, "*.npy")))
held = [n for n in names if n.split("_")[0] in val_files]
random.seed(1)
held = random.sample(held, min(a.n, len(held)))
out_dir = os.path.join(os.path.dirname(a.singer.rstrip("/\\")), "eval")
os.makedirs(out_dir, exist_ok=True)
wm = whisper.load_model("large-v3", device=dev)

def words(t):
    return re.sub(r"[^\w\s']", " ", t.lower()).split()

def wer(ref, hyp):
    r, h = words(ref), words(hyp)
    d = np.arange(len(h) + 1)
    for i in range(1, len(r) + 1):
        prev, d[0] = d[0], i
        for j in range(1, len(h) + 1):
            cur = min(d[j] + 1, d[j - 1] + 1, prev + (r[i - 1] != h[j - 1]))
            prev, d[j] = d[j], cur
    return d[len(h)] / max(1, len(r))

def say(x, sr):
    import librosa
    y = librosa.resample(x.astype(np.float32), orig_sr=sr, target_sr=16000) if sr != 16000 else x.astype(np.float32)
    return wm.transcribe(y, fp16=True, language="en", condition_on_previous_text=False)["text"].strip()

tot = {"rvc-real": [], "singer": []}
for n in held:
    x16, _ = sf.read(os.path.join(exp, "1_16k_wavs", n + ".wav"), dtype="float32")
    ref = say(x16, 16000)
    if len(words(ref)) < 3:
        continue
    feats = np.load(os.path.join(exp, "3_feature768", n + ".npy"))
    coarse = np.load(os.path.join(exp, "2a_f0", n + ".wav.npy"))
    nsf = np.load(os.path.join(exp, "2b-f0nsf", n + ".wav.npy"))
    lab = np.load(os.path.join(exp, a.labels, n + ".npy")).astype(np.int64)
    T = min(len(lab), len(feats), len(coarse) // 2)
    lab = lab[:T]
    with torch.no_grad():
        pred = sm(torch.as_tensor(lab, device=dev)[None], torch.as_tensor(np.clip(coarse[::2][:T], 1, 255), device=dev, dtype=torch.long)[None], torch.as_tensor(phone_pos(lab), device=dev)[None])[0]
        pred = (pred * std + mean).cpu().numpy()
    real = rvc(feats[:T], coarse, nsf)
    sung = rvc(pred, coarse, nsf)
    sf.write(os.path.join(out_dir, n + "_original.wav"), x16, 16000)
    sf.write(os.path.join(out_dir, n + "_rvc_real.wav"), real, tgt_sr)
    sf.write(os.path.join(out_dir, n + "_singer.wav"), sung, tgt_sr)
    hr, hs = say(real, tgt_sr), say(sung, tgt_sr)
    tot["rvc-real"].append(wer(ref, hr))
    tot["singer"].append(wer(ref, hs))
    print(f"{n}\n  original: {ref}\n  rvc-real: {hr}  (WER {tot['rvc-real'][-1]:.2f})\n  singer:   {hs}  (WER {tot['singer'][-1]:.2f})", flush=True)
for k, v in tot.items():
    print(f"{k}: mean WER {np.mean(v):.3f} over {len(v)} phrases", flush=True)
