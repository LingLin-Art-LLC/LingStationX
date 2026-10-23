"""LingStationX voice skin: convert one WAV with an RVC model, using an RVC WebUI install (RVC-Project / Mangio forks).

LingStationX starts it with the install's own Python and the install as the working directory (that is where its pipeline code,
hubert_base.pt and rmvpe.pt live):

    <rvc>/.venv/Scripts/python.exe rvc_skin.py <in.wav> <out.wav> <model.pth> <index or -> <semitones> <method> <index rate>
                                               <protect> <volume envelope mix> <cpu 0/1>

It prints "PROGRESS <0..100> <what>" lines (the app shows them) and "DONE <sample rate>" at the end; anything else goes to the job log.
method: rmvpe (best for singing; needs rmvpe.pt in the install), harvest, crepe or pm. rmvpe without the file falls back to harvest.
"""
import os
import sys
import traceback


def say(pct, what):
    print("PROGRESS %d %s" % (pct, what), flush=True)


def main():
    a = sys.argv[1:]
    if len(a) < 10:
        print(__doc__)
        return 2
    inp, out, model, index, key, method, index_rate, protect, rms_mix, cpu = a[:10]
    index = "" if index in ("", "-") else index
    rvc_dir = os.getcwd()
    sys.path.insert(0, rvc_dir)
    # the install's Config parses sys.argv: give it none of ours
    sys.argv = [sys.argv[0]]
    if cpu == "1":
        os.environ["CUDA_VISIBLE_DEVICES"] = ""
    say(2, "loading the RVC install")
    import numpy as np
    import soundfile as sf
    import librosa
    import torch
    from fairseq import checkpoint_utils
    from config import Config
    from vc_infer_pipeline import VC
    from lib.infer_pack.models import SynthesizerTrnMs256NSFsid, SynthesizerTrnMs256NSFsid_nono, SynthesizerTrnMs768NSFsid, SynthesizerTrnMs768NSFsid_nono

    config = Config()
    if method == "rmvpe" and not os.path.isfile(os.path.join(rvc_dir, "rmvpe.pt")):
        print("rmvpe.pt is not in the RVC folder: using harvest", flush=True)
        method = "harvest"

    say(8, "loading HuBERT")
    try:
        from fairseq.data.dictionary import Dictionary
        if hasattr(torch, "serialization") and hasattr(torch.serialization, "add_safe_globals"):
            torch.serialization.add_safe_globals([Dictionary])
    except Exception:
        pass
    models, _, _ = checkpoint_utils.load_model_ensemble_and_task([os.path.join(rvc_dir, "hubert_base.pt")], suffix="")
    hubert = models[0].to(config.device)
    hubert = hubert.half() if config.is_half else hubert.float()
    hubert.eval()

    say(18, "loading the voice model")
    try:
        cpt = torch.load(model, map_location="cpu", weights_only=False)
    except TypeError:
        cpt = torch.load(model, map_location="cpu")
    tgt_sr = cpt["config"][-1]
    cpt["config"][-3] = cpt["weight"]["emb_g.weight"].shape[0]
    if_f0 = cpt.get("f0", 1)
    version = cpt.get("version", "v1")
    if version == "v1":
        net_g = SynthesizerTrnMs256NSFsid(*cpt["config"], is_half=config.is_half) if if_f0 == 1 else SynthesizerTrnMs256NSFsid_nono(*cpt["config"])
    else:
        net_g = SynthesizerTrnMs768NSFsid(*cpt["config"], is_half=config.is_half) if if_f0 == 1 else SynthesizerTrnMs768NSFsid_nono(*cpt["config"])
    del net_g.enc_q
    net_g.load_state_dict(cpt["weight"], strict=False)
    net_g.eval().to(config.device)
    net_g = net_g.half() if config.is_half else net_g.float()
    vc = VC(tgt_sr, config)

    say(30, "reading the vocal")
    audio, sr = sf.read(inp, dtype="float32", always_2d=True)
    audio = audio.mean(axis=1)
    audio = librosa.resample(audio, orig_sr=sr, target_sr=16000)
    peak = np.abs(audio).max() / 0.95
    if peak > 1:
        audio /= peak
    # the index the WebUI would use: "added_..." rather than "trained_..."
    if index and "trained" in os.path.basename(index):
        added = index.replace("trained", "added")
        if os.path.isfile(added):
            index = added
    say(40, "converting (%s, %s)" % (os.path.basename(model), method))
    times = [0, 0, 0]
    args = [hubert, net_g, 0, audio, inp, times, int(round(float(key))), method, index, float(index_rate), if_f0, 3, tgt_sr, 0, float(rms_mix), version, float(protect)]
    try:
        # Mangio-RVC: crepe hop length after protect
        opt = vc.pipeline(*args, 160, f0_file=None)
    except TypeError:
        opt = vc.pipeline(*args, f0_file=None)
    say(95, "writing")
    sf.write(out, opt, tgt_sr)
    print("index: %s, times: npy %.1fs f0 %.1fs infer %.1fs" % (index or "none", times[0], times[1], times[2]), flush=True)
    print("DONE %d" % tgt_sr, flush=True)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        traceback.print_exc()
        sys.stdout.flush()
        sys.exit(1)
