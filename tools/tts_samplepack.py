# Generate the raw hype-vocal takes for the LingStationX sample pack with Qwen3-TTS VoiceDesign (Apache-2.0).
# Original voices designed from text descriptions only (no reference audio, no real person imitated).
# Output: <out>/<voice>/<id>.wav at the model's rate (post-processing happens in ling-daw).
import os, sys, json, time
import ctypes
# Miniconda's old MSVC runtime breaks torch 2.10's c10.dll: load the system's newer one first
for _d in ('vcruntime140_1.dll', 'msvcp140.dll'):
    ctypes.WinDLL('C:/Windows/System32/' + _d)
import torch
import soundfile as sf
from qwen_tts import Qwen3TTSModel

OUT = sys.argv[1]
VOICES = {
    "mc": "An original adult male hype MC with a gritty, energetic voice, shouting into a microphone at a huge rave, loud and punchy, excited, slightly raspy, short powerful delivery.",
    "adlib": "An original deep, low-pitched male voice doing trap ad-libs, confident and laid back, gravelly, short punchy words close to the microphone.",
    "fem": "An original young female festival MC with a bright, powerful, clear voice, shouting to hype up a massive crowd, very energetic and loud.",
    "rasp": "An original raspy, hoarse male shouter screaming with intense aggressive energy, strained throat, gritty and wild, like a hardcore crowd hype man.",
}
# (id, text, voices, takes)
ALL = ["mc", "adlib", "fem", "rasp"]
LINES = [
    ("yo", "Yo!", ALL, 3),
    ("yo_question", "Yo?", ["mc", "adlib", "fem"], 1),
    ("yo_long", "Yooooo!", ["mc", "adlib", "fem", "rasp"], 1),
    ("yo_roll", "Yo, yo, yo yo yo yo!", ALL, 2),
    ("hey", "Hey!", ALL, 2),
    ("aye", "Aye!", ["mc", "adlib", "fem"], 2),
    ("uh", "Uh!", ["mc", "adlib"], 2),
    ("yeah", "Yeah!", ALL, 2),
    ("woo", "Woo!", ["mc", "fem", "rasp"], 2),
    ("lets_go", "Let's go!", ALL, 2),
    ("here_we_go", "Here we go!", ALL, 1),
    ("come_on", "Come on!", ALL, 1),
    ("put_your_hands_up", "Put your hands up!", ALL, 2),
    ("hands_up_explicit", "Put your hands the fuck up!", ["mc", "rasp", "fem"], 2),
    ("hands_up_clean", "Put your hands the heck up!", ["mc", "rasp", "fem"], 1),
    ("hands_up", "Hands up!", ALL, 1),
    ("make_some_noise", "Make some noise!", ALL, 1),
    ("everybody_jump", "Everybody jump!", ALL, 1),
    ("are_you_ready", "Are you ready?", ALL, 1),
    ("turn_it_up", "Turn it up!", ALL, 1),
    ("drop_it", "Drop it!", ALL, 1),
    ("bass", "Bass!", ["mc", "adlib", "rasp"], 2),
    ("get_low", "Get low!", ["mc", "adlib", "fem"], 1),
    ("say_what", "Say what?", ["mc", "adlib", "fem"], 1),
    ("what", "What!", ["mc", "adlib", "rasp"], 1),
    ("one_two_three_four", "One, two, three, four!", ["mc", "fem"], 1),
    ("three_two_one", "Three, two, one!", ["mc", "fem", "rasp"], 1),
]
# spoken / half-sung phrases to chop (calm voices)
PHRASES = {
    "narr": "An original calm, breathy female voice speaking softly and rhythmically, intimate and close to the microphone, dreamy.",
    "poet": "An original warm, deep male spoken-word voice, slow and rhythmic, confident, with clear consonants.",
}
PHRASE_LINES = [
    ("narr", "phrase_lights", "Turn the lights down low, and let the night begin."),
    ("narr", "phrase_feel", "Can you feel it? Can you feel the bass?"),
    ("narr", "phrase_stars", "We are made of starlight, we are made of sound."),
    ("poet", "phrase_city", "The city never sleeps, the speakers never stop."),
    ("poet", "phrase_rhythm", "One more time, feel the rhythm, move your body."),
    ("poet", "phrase_future", "Welcome to the future. Welcome to the sound."),
]

def main():
    torch.set_num_threads(int(os.environ.get("TTS_THREADS", "8")))
    t0 = time.time()
    tts = Qwen3TTSModel.from_pretrained(r"C:/Users/User/.cache/huggingface/hub/models--Qwen--Qwen3-TTS-12Hz-1.7B-VoiceDesign/snapshots/5ecdb67327fd37bb2e042aab12ff7391903235d3/", device_map="cpu", dtype=torch.float32, attn_implementation="sdpa")
    print("loaded", time.time() - t0, flush=True)
    log = []
    jobs = []
    for lid, text, vs, takes in LINES:
        for v in vs:
            for k in range(takes):
                words = len(text.split())
                jobs.append((v, f"{lid}_{k + 1}", text, VOICES[v], 30 if words <= 1 else 24 + 9 * words))
    for v, lid, text in PHRASE_LINES:
        for k in range(2):
            jobs.append((v, f"{lid}_{k + 1}", text, PHRASES[v], 130))
    B = 4
    jobs = [j for j in jobs if not os.path.isfile(os.path.join(OUT, j[0], j[1] + ".wav"))]
    jobs.sort(key=lambda j: j[4])
    for i in range(0, len(jobs), B):
        batch = jobs[i:i + B]
        torch.manual_seed(1000 + i)
        wavs, sr = tts.generate_voice_design(text=[j[2] for j in batch], language=["English"] * len(batch), instruct=[j[3] for j in batch], max_new_tokens=max(j[4] for j in batch))
        for j, w in zip(batch, wavs):
            os.makedirs(os.path.join(OUT, j[0]), exist_ok=True)
            sf.write(os.path.join(OUT, j[0], j[1] + ".wav"), w, sr)
            log.append({"voice": j[0], "id": j[1], "text": j[2], "sr": sr, "secs": len(w) / sr})
        print(f"{i + len(batch)}/{len(jobs)} {time.time() - t0:.0f}s", flush=True)
    with open(os.path.join(OUT, "takes.json"), "a", encoding="utf-8") as f:
        f.write(json.dumps(log) + "\n")
    print("done", time.time() - t0, flush=True)

if __name__ == "__main__":
    main()
