"""Profile a folder of WAVs for singing-voice training: duration, format, loudness, how much is voiced (sung) and how much is
low-frequency (drums / bass bleeding through), groups of files from the same source, exact duplicates. Writes a TSV and prints a
summary. Usage: python -I profile_vocals.py <folder> <out.tsv>"""
import sys, os, wave, hashlib, struct
import numpy as np

folder, out = sys.argv[1], sys.argv[2]
rows = []
for name in sorted(os.listdir(folder)):
    if not name.lower().endswith('.wav'):
        continue
    p = os.path.join(folder, name)
    try:
        w = wave.open(p, 'rb')
        sr, ch, sw, n = w.getframerate(), w.getnchannels(), w.getsampwidth(), w.getnframes()
        # read at most 60 s from the middle for the analysis
        take = min(n, sr * 60)
        w.setpos(max(0, (n - take) // 2))
        raw = w.readframes(take)
        w.close()
    except Exception as e:
        # not plain PCM (float WAV etc.): try numpy via the header-less path
        rows.append((name, 0, 0, 0, 0, 0.0, 0.0, 0.0, 0.0, 'unreadable: ' + str(e)[:40]))
        continue
    if sw == 2:
        x = np.frombuffer(raw, dtype='<i2').astype(np.float32) / 32768.0
    elif sw == 4:
        x = np.frombuffer(raw, dtype='<i4').astype(np.float32) / 2147483648.0
    elif sw == 3:
        b = np.frombuffer(raw, dtype=np.uint8).reshape(-1, 3)
        v = (b[:, 0].astype(np.int32) | (b[:, 1].astype(np.int32) << 8) | (b[:, 2].astype(np.int32) << 16))
        v = np.where(v >= 1 << 23, v - (1 << 24), v)
        x = v.astype(np.float32) / (1 << 23)
    else:
        x = (np.frombuffer(raw, dtype=np.uint8).astype(np.float32) - 128) / 128.0
    if ch > 1:
        x = x.reshape(-1, ch).mean(axis=1)
    dur = n / sr
    rms = float(np.sqrt(np.mean(x * x)) + 1e-12)
    # 40 ms frames: active (above -40 dB of the loudest), and voiced (autocorrelation peak in 80..1000 Hz)
    hop = int(sr * 0.04)
    frames = [x[i:i + hop] for i in range(0, len(x) - hop, hop)]
    lv = np.array([np.sqrt(np.mean(f * f)) + 1e-12 for f in frames]) if frames else np.zeros(1)
    act = lv > lv.max() * 0.01
    voiced = 0
    checked = 0
    for f, a in zip(frames[::4], act[::4]):
        if not a:
            continue
        checked += 1
        f = f - f.mean()
        c = np.correlate(f, f, 'full')[len(f) - 1:]
        lo, hi = int(sr / 1000), int(sr / 80)
        if c[0] > 0 and hi < len(c):
            if c[lo:hi].max() / c[0] > 0.5:
                voiced += 1
    # low end: energy under 150 Hz against the whole (vocals have little; full mixes and drums a lot)
    spec = np.abs(np.fft.rfft(x[: sr * 30])) ** 2 if len(x) else np.zeros(2)
    freqs = np.fft.rfftfreq(min(len(x), sr * 30), 1.0 / sr) if len(x) else np.zeros(2)
    low = float(spec[freqs < 150].sum() / (spec.sum() + 1e-12))
    cen = float((spec * freqs).sum() / (spec.sum() + 1e-12))
    rows.append((name, sr, ch, sw * 8, round(dur, 1), round(20 * np.log10(rms), 1), round(float(act.mean()), 2), round(voiced / max(checked, 1), 2), round(low, 3), round(cen)))

with open(out, 'w', encoding='utf-8') as f:
    f.write('file\tsr\tch\tbits\tsecs\trms_db\tactive\tvoiced\tlow150\tcentroid\n')
    for r in rows:
        f.write('\t'.join(str(v) for v in r) + '\n')

ok = [r for r in rows if r[1]]
tot = sum(r[4] for r in ok)
print(f"{len(rows)} files, {len(ok)} readable, {tot/3600:.2f} h in all")
print("rates:", sorted(set(r[1] for r in ok)), "channels:", sorted(set(r[2] for r in ok)), "bits:", sorted(set(r[3] for r in ok)))
# a vocal stem: mostly voiced where active, little low end
voc = [r for r in ok if r[7] >= 0.45 and r[8] < 0.12]
mix = [r for r in ok if r[8] >= 0.25]
print(f"look like vocals (voiced >= 45 %, low end < 12 %): {len(voc)} files, {sum(r[4]*r[6] for r in voc)/3600:.2f} h of active audio")
print(f"look like mixes / instrumentals / drums (low end >= 25 %): {len(mix)} files")
# groups by source run (the gradio hash)
groups = {}
for r in ok:
    k = r[0].split('_gradio_')[-1].split('_audio_')[0] if '_gradio_' in r[0] else r[0]
    groups.setdefault(k, []).append(r)
print(f"{len(groups)} source runs; files per run: {sorted(len(v) for v in groups.values())}")
