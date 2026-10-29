"""Ling Singer, step 4: the singing model - phonemes + pitch in, the HuBERT (v2, 768) features an RVC voice sings from out.

Per 20 ms frame the input is the phoneme (phones.py labels: the recognizer's IPA tokens + SP), where in its phoneme the frame is
(fraction through, frames since its start, frames to its end - what carries the transitions) and the pitch (RVC's coarse 1..255
pitch). A convolution front, a pre-norm transformer encoder (no absolute positions: the convolutions and the phoneme position carry
the order) and a convolution back predict the features, normalized per dimension; loss = L1 + (1 - cosine).

The held-out set is whole source files (the slice names start with the file's index), so nothing of a held-out song is trained on.
Usage: python -I tools/singer/train_singer.py --exp C:/Users/User/Programs/MRVC/logs/LingSinger --out C:/Users/User/Programs/LingSinger/singer --gpu 1 --steps 40000
"""
import argparse, glob, math, os, random, time
import numpy as np
import torch
import torch.nn as nn
import torch.nn.functional as F

N_PH = 393
SP = 392


def phone_pos(lab):
    """(fraction through the phoneme, frames since its start / 50, frames to its end / 50) for every frame"""
    T = len(lab)
    pos = np.zeros((T, 3), dtype=np.float32)
    s = 0
    while s < T:
        e = s
        while e < T and lab[e] == lab[s]:
            e += 1
        n = e - s
        for t in range(s, e):
            pos[t] = ((t - s + 0.5) / n, (t - s) / 50.0, (e - t) / 50.0)
        s = e
    return pos


class Singer(nn.Module):
    def __init__(self, d=384, layers=6, heads=4, out=768):
        super().__init__()
        self.ph = nn.Embedding(N_PH, d)
        self.f0 = nn.Embedding(256, d)
        self.pos = nn.Linear(3, d)
        self.pre = nn.Sequential(nn.Conv1d(d, d, 5, padding=2), nn.GELU(), nn.Conv1d(d, d, 5, padding=2))
        layer = nn.TransformerEncoderLayer(d, heads, 4 * d, 0.1, batch_first=True, norm_first=True, activation="gelu")
        self.enc = nn.TransformerEncoder(layer, layers)
        self.post = nn.Sequential(nn.Conv1d(d, d, 5, padding=2), nn.GELU())
        self.out = nn.Linear(d, out)

    def forward(self, ph, f0, pos, mask=None):
        x = self.ph(ph) + self.f0(f0) + self.pos(pos)
        x = x + self.pre(x.transpose(1, 2)).transpose(1, 2)
        x = self.enc(x, src_key_padding_mask=mask)
        x = x + self.post(x.transpose(1, 2)).transpose(1, 2)
        return self.out(x)


def load(exp, labels="4_phones"):
    items = []
    for p in sorted(glob.glob(os.path.join(exp, labels, "*.npy"))):
        n = os.path.splitext(os.path.basename(p))[0]
        fe = os.path.join(exp, "3_feature768", n + ".npy")
        f0 = os.path.join(exp, "2a_f0", n + ".wav.npy")
        if not (os.path.exists(fe) and os.path.exists(f0)):
            continue
        lab = np.load(p).astype(np.int64)
        feat = np.load(fe).astype(np.float32)
        coarse = np.load(f0).astype(np.int64)[::2]
        T = min(len(lab), len(feat), len(coarse))
        if T < 20:
            continue
        lab, feat, coarse = lab[:T], feat[:T], np.clip(coarse[:T], 1, 255)
        items.append((n, lab, coarse, phone_pos(lab), feat))
    return items


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--exp", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--gpu", default="1")
    ap.add_argument("--steps", type=int, default=40000)
    ap.add_argument("--batch", type=int, default=24)
    ap.add_argument("--crop", type=int, default=400)
    # the phoneme labels: 4_phones (the recognizer's own) or 4_phones_g2p (the DAW's pronunciation, force-aligned)
    ap.add_argument("--labels", default="4_phones")
    a = ap.parse_args()
    os.makedirs(a.out, exist_ok=True)
    dev = f"cuda:{a.gpu}"
    torch.manual_seed(0)
    random.seed(0)
    items = load(a.exp, a.labels)
    files = sorted(set(n.split("_")[0] for n, *_ in items))
    # every 20th source file is held out (at least one)
    val_files = set(files[10::20]) or {files[-1]}
    train = [it for it in items if it[0].split("_")[0] not in val_files]
    val = [it for it in items if it[0].split("_")[0] in val_files]
    allf = np.concatenate([it[4] for it in train])
    mean, std = allf.mean(0), allf.std(0) + 1e-5
    np.savez(os.path.join(a.out, "stats.npz"), mean=mean, std=std, val=np.array(sorted(val_files)))
    frames = sum(len(it[1]) for it in train)
    print(f"{len(train)} train slices ({frames / 50 / 3600:.2f} h), {len(val)} held-out slices from {len(val_files)} files", flush=True)

    def batch(src, n, crop):
        ph, f0, pos, y, mask = [], [], [], [], []
        for _ in range(n):
            it = random.choice(src)
            T = len(it[1])
            s = random.randint(0, max(0, T - crop))
            e = min(T, s + crop)
            L = e - s
            pad = crop - L
            ph.append(np.pad(it[1][s:e], (0, pad), constant_values=SP))
            f0.append(np.pad(it[2][s:e], (0, pad), constant_values=1))
            pos.append(np.pad(it[3][s:e], ((0, pad), (0, 0))))
            y.append(np.pad((it[4][s:e] - mean) / std, ((0, pad), (0, 0))))
            mask.append(np.arange(crop) >= L)
        t = lambda v, dt: torch.from_numpy(np.stack(v)).to(dev, dt)
        return t(ph, torch.long), t(f0, torch.long), t(pos, torch.float32), t(y, torch.float32), t(mask, torch.bool)

    model = Singer().to(dev)
    print(f"{sum(p.numel() for p in model.parameters()) / 1e6:.1f} M parameters", flush=True)
    opt = torch.optim.AdamW(model.parameters(), lr=3e-4, weight_decay=0.01, betas=(0.9, 0.98))
    sched = torch.optim.lr_scheduler.LambdaLR(opt, lambda s: min(1.0, s / 1000) * 0.5 * (1 + math.cos(math.pi * min(1.0, s / a.steps))))

    def loss_fn(pred, y, mask):
        keep = (~mask).unsqueeze(-1).float()
        l1 = ((pred - y).abs() * keep).sum() / (keep.sum() * y.shape[-1])
        cos = 1 - (F.cosine_similarity(pred, y, dim=-1) * keep[..., 0]).sum() / keep.sum()
        return l1 + cos, l1, cos

    t0 = time.time()
    best = 1e9
    for step in range(1, a.steps + 1):
        model.train()
        ph, f0, pos, y, mask = batch(train, a.batch, a.crop)
        with torch.autocast("cuda", dtype=torch.bfloat16):
            pred = model(ph, f0, pos, mask)
        loss, l1, cos = loss_fn(pred.float(), y, mask)
        opt.zero_grad(set_to_none=True)
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        opt.step()
        sched.step()
        if step % 500 == 0 or step == a.steps:
            model.eval()
            with torch.no_grad():
                vl = []
                random.seed(step)
                for _ in range(8):
                    ph, f0, pos, y, mask = batch(val, 16, a.crop)
                    with torch.autocast("cuda", dtype=torch.bfloat16):
                        pred = model(ph, f0, pos, mask)
                    vl.append([v.item() for v in loss_fn(pred.float(), y, mask)])
                vl = np.mean(vl, axis=0)
            print(f"step {step}  train {loss.item():.4f}  held-out {vl[0]:.4f} (L1 {vl[1]:.4f}, cos {vl[2]:.4f})  {time.time() - t0:.0f}s", flush=True)
            if vl[0] < best:
                best = vl[0]
                torch.save({"model": model.state_dict(), "step": step, "held_out": float(vl[0])}, os.path.join(a.out, "singer.pt"))
    print(f"done; best held-out loss {best:.4f}", flush=True)


if __name__ == "__main__":
    main()
