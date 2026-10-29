"""Ling Singer, step 1: the vocal dataset prepared with MRVC's own pipeline (so the singing model's targets are exactly the features
the RVC voice is trained on).

  * picks the files that are vocals (mostly voiced where they sound, little energy under 150 Hz) from a profile TSV
    (tools/singer/profile_vocals.py) and hard-links them into <work>/input;
  * MRVC: slices at 48 kHz (0_gt_wavs, 1_16k_wavs), pitch with RMVPE (2a_f0, 2b-f0nsf), HuBERT v2 features (3_feature768);
  * writes the training file list (with MRVC's silence clips) and the 48k v2 config.

Usage: python -I tools/singer/prep_rvc.py --mrvc C:/Users/User/Programs/MRVC --profile vocals.tsv --data vocal_dataset
       --work C:/Users/User/Programs/LingSinger --name LingSinger --gpu 1
"""
import argparse, os, shutil, subprocess, sys, random, glob

ap = argparse.ArgumentParser()
ap.add_argument("--mrvc", required=True)
ap.add_argument("--profile", required=True)
ap.add_argument("--data", required=True)
ap.add_argument("--work", required=True)
ap.add_argument("--name", default="LingSinger")
ap.add_argument("--gpu", default="1")
ap.add_argument("--rmvpe", default=os.path.expanduser("~/.cache/huggingface/hub/models--lj1995--VoiceConversionWebUI/snapshots/e6d0c1a17da07c33557852f9dfa2bd44cc75737d/rmvpe.pt"))
a = ap.parse_args()

mrvc = os.path.abspath(a.mrvc)
exp = os.path.join(mrvc, "logs", a.name)
inp = os.path.join(a.work, "input")
os.makedirs(inp, exist_ok=True)
os.makedirs(exp, exist_ok=True)

# 1. the vocal files
rows = [l.rstrip("\n").split("\t") for l in open(a.profile, encoding="utf-8")][1:]
pick = [r[0] for r in rows if r[1] != "0" and float(r[7]) >= 0.45 and float(r[8]) < 0.12]
for name in pick:
    src = os.path.join(a.data, name)
    dst = os.path.join(inp, name)
    if not os.path.exists(dst):
        try:
            os.link(src, dst)
        except OSError:
            shutil.copy2(src, dst)
print(f"{len(pick)} vocal files in {inp}", flush=True)

# MRVC's pitch step loads rmvpe.pt from its own folder
if not os.path.exists(os.path.join(mrvc, "rmvpe.pt")):
    shutil.copy2(a.rmvpe, os.path.join(mrvc, "rmvpe.pt"))

# torch >= 2.6 loads weights-only by default; fairseq's hubert_base.pt (MRVC's own file) needs the full load
env = dict(os.environ, CUDA_VISIBLE_DEVICES=str(a.gpu), PYTHONIOENCODING="utf-8", TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD="1")
py = sys.executable

def run(args):
    print(">", " ".join(args), flush=True)
    subprocess.run([py] + args, cwd=mrvc, env=env, check=True)

# 2. slices, pitch, features
if not os.listdir(os.path.join(exp, "0_gt_wavs")) if os.path.isdir(os.path.join(exp, "0_gt_wavs")) else True:
    run(["trainset_preprocess_pipeline_print.py", inp, "48000", "8", exp, "False"])
if not (os.path.isdir(os.path.join(exp, "2a_f0")) and os.listdir(os.path.join(exp, "2a_f0"))):
    run(["extract_f0_print.py", exp, "1", "rmvpe"])
if not (os.path.isdir(os.path.join(exp, "3_feature768")) and os.listdir(os.path.join(exp, "3_feature768"))):
    run(["extract_feature_print.py", "cuda:0", "1", "0", "0", exp, "v2"])

# 3. file list and config, as the WebUI writes them
gt, fe, f0, nsf = [os.path.join(exp, d) for d in ("0_gt_wavs", "3_feature768", "2a_f0", "2b-f0nsf")]
names = set(n.split(".")[0] for n in os.listdir(gt)) & set(n.split(".")[0] for n in os.listdir(fe)) & set(n.split(".")[0] for n in os.listdir(f0)) & set(n.split(".")[0] for n in os.listdir(nsf))
opt = [f"{gt}/{n}.wav|{fe}/{n}.npy|{f0}/{n}.wav.npy|{nsf}/{n}.wav.npy|0" for n in sorted(names)]
for _ in range(2):
    opt.append(f"{mrvc}/logs/mute/0_gt_wavs/mute48k.wav|{mrvc}/logs/mute/3_feature768/mute.npy|{mrvc}/logs/mute/2a_f0/mute.wav.npy|{mrvc}/logs/mute/2b-f0nsf/mute.wav.npy|0")
random.seed(0)
random.shuffle(opt)
with open(os.path.join(exp, "filelist.txt"), "w") as f:
    f.write("\n".join(opt).replace("\\", "/"))
shutil.copy2(os.path.join(mrvc, "configs", "48k_v2.json"), os.path.join(exp, "config.json"))
print(f"done: {len(names)} slices in {exp}", flush=True)
