#!/usr/bin/env bash
# Ling Singer: the rest of the training, started once the GPUs are free. Waits while a process whose command line matches
# $WAIT_FOR (default: SingTTS's training script) runs, then: labels in the DAW's phonemes (align.py), the RVC voice (GPU 1) and
# the singing model on those labels (GPU 0) side by side, then the intelligibility check (eval_singer.py). Logs in $LOGS.
set -u
# paths: override with the env vars; the defaults are checkouts next to this repo
LSX=${LSX:-$(cd "$(dirname "$0")/../.." && pwd)}
MRVC=${MRVC:-$LSX/../MRVC}
EXP=${EXP:-$MRVC/logs/LingSinger}
OUT=${OUT:-$LSX/../LingSinger/singer}
LING_DIR=${LING_DIR:-$LSX/../ling}
LOGS=${LOGS:-$LSX/..}
WAIT_FOR=${WAIT_FOR:-scratch_run_s2gl}

busy() {
  powershell -NoProfile -Command "@(Get-CimInstance Win32_Process -Filter \"name='python.exe'\" | Where-Object { \$_.CommandLine -match '$WAIT_FOR' }).Count" 2>/dev/null | tr -d '\r'
}
echo "$(date +%H:%M) waiting for '$WAIT_FOR' to finish"
while [ "$(busy)" != "0" ]; do sleep 60; done
echo "$(date +%H:%M) GPUs free"

cd "$LSX"
python -X utf8 tools/singer/align.py --exp "$EXP" --ling "$LING_DIR" --gpu 0 > "$LOGS/LingSinger_align.log" 2>&1 || { echo "align failed"; tail -5 "$LOGS/LingSinger_align.log"; exit 1; }
grep -a "^done" "$LOGS/LingSinger_align.log"

# the voice (GPU 1) and the singing model (GPU 0) together
( cd "$MRVC" && USE_LIBUV=0 PYTHONPATH="$MRVC/train;$MRVC" TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1 PYTHONIOENCODING=utf-8 \
  python train_nsf_sim_cache_sid_load_pretrain.py -e LingSinger -sr 48k -f0 1 -bs 8 -g 1 -te 100 -se 25 -pg logs/LingLin/G_2333333.pth -pd logs/LingLin/D_2333333.pth -l 1 -c 0 -sw 1 -v v2 -li 50 \
  > "$LOGS/LingSinger_rvc_train.log" 2>&1 ) &
RVC=$!
python -X utf8 tools/singer/train_singer.py --exp "$EXP" --out "$OUT" --gpu 0 --steps 40000 --labels 4_phones_g2p > "$LOGS/LingSinger_singer_train.log" 2>&1
grep -a "done;" "$LOGS/LingSinger_singer_train.log"
wait $RVC
grep -a "====> Epoch" "$LOGS/LingSinger_rvc_train.log" | tail -1
ls -la "$MRVC/weights/LingSinger.pth" || { echo "no voice weights"; exit 1; }

cd "$MRVC" && TORCH_FORCE_NO_WEIGHTS_ONLY_LOAD=1 python -X utf8 "$LSX/tools/singer/eval_singer.py" --mrvc "$MRVC" --name LingSinger --singer "$OUT" --gpu 0 --n 24 --labels 4_phones_g2p > "$LOGS/LingSinger_eval.log" 2>&1
grep -a "mean WER" "$LOGS/LingSinger_eval.log"
echo "$(date +%H:%M) all done"
