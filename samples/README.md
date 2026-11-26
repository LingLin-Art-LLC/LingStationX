# LingStationX sample pack

An original sample pack for chopping in **Ling Slicer** (`docs/SLICER.md`) or anywhere else. Everything here was generated on this machine for LingStationX. There are no recordings of real people and no imitations of any real artist's voice; the 'Virtual Riot style' hype shouts are that genre's vibe only.

**License:** original material, generated locally. Free to use, chop, process and release in your own music, commercially or not, with no credit needed. The voices come from the Apache-2.0 Qwen3-TTS model (see below).

**Format:** 48 kHz, 24-bit WAV, peaks normalised to about -1 dBFS, leading and trailing silence trimmed. Loops have their tempo in the name (`..._140bpm.wav`), which the Slicer reads for its beat grid and stretch-to-tempo.

**214 files** in Shouts (MC, Ad-Libs, Female MC, Raspy, Demon, FX Variants, Loops), Vocal Phrases, Breaks, Stabs and FX.

## How it was made

- **Voices** (`Shouts/`, the spoken `Vocal Phrases/`): [Qwen3-TTS](https://github.com/QwenLM/Qwen3-TTS) 12Hz-1.7B **VoiceDesign** (Apache-2.0), run locally on the CPU. Each voice was designed from a text description alone, with no reference audio:
  - *mc*: an original adult male hype MC, gritty, energetic and slightly raspy, shouting at a rave
  - *adlib*: an original deep, low male trap ad-lib voice, gravelly and laid back
  - *fem*: an original young female festival MC, bright and powerful
  - *rasp*: an original raspy, hoarse shouter with wild hardcore energy
  - *narr* / *poet*: a calm, breathy female voice and a warm, deep spoken-word voice for the phrases

  Several takes were generated per line, each with its own seed. The script is `tools/tts_samplepack.py` (run with `python -I` in the Qwen3-TTS venv; it writes the raw takes that `make_sample_pack` then processes).
- **Processing**: done with ling-daw's own DSP (`slicer_pack.rs`, the ignored test `make_sample_pack`): trimming, resampling to 48 kHz and normalising.
  - **FX Variants** run through the DAW's Digitize, Split Drive and Reverb effects.
  - **Demon** is the MC an octave down with its length kept (`stretch.rs` WSOLA), then Split Drive, EQ and a little reverb.
  - **Loops** lay single 'yo' takes on a tempo grid.
- **Breaks**: original two-bar patterns (amen-style, not the Amen) played on Ling Membrane kits. Each was rendered three times and the middle pass kept, so the loops wrap cleanly.
- **Sung hook**: Ling Voice (Aria) singing 'oh, ah, yeah, na, na, hey, oh, ah' at 128 bpm.
- **Stabs**: Ling Prism ('Brass Stab', 'Deep Stab') chords and Ling Growl ('stab') bass hits.
- **FX**: Ling Cinema presets (impacts, sub drop, risers, downlifter, laser, glitch, whoosh, reverse cymbal, braam, tape stop).

The Slicer's factory kits use these files: Trap Yo Roll, Hype MC Shouts / Clean, Festival MC, Deep Ad-Libs, Raspy Countdown, Demon Hype, Amen-ish Break 170, Breakbeat 140, Boom Bap 90, Vocal Phrase Chops, Sung Hook Chops, Chord Stabs and FX Hits.

## Shouts/MC (39)

| File | What | Length | Chop idea |
|---|---|---|---|
| `are_you_ready_mc_1.wav` | "Are you ready?", gritty male hype MC | 0.74 s | the bar before the riser peaks |
| `aye_mc_1.wav` | "Aye!", gritty male hype MC | 0.66 s | trap ad-lib on the off-beat |
| `aye_mc_2.wav` | "Aye!", gritty male hype MC | 0.70 s | trap ad-lib on the off-beat |
| `bass_mc_1.wav` | "Bass!", gritty male hype MC | 0.55 s | on the first sub hit; pitch it down |
| `bass_mc_2.wav` | "Bass!", gritty male hype MC | 0.50 s | on the first sub hit; pitch it down |
| `come_on_mc_1.wav` | "Come on!", gritty male hype MC | 0.94 s | stutter 'come' over a snare roll |
| `drop_it_mc_1.wav` | "Drop it!", gritty male hype MC | 0.63 s | the last word before the drop |
| `everybody_jump_mc_1.wav` | "Everybody jump!", gritty male hype MC | 1.53 s | 'jump' on the drop, 'everybody' as a pickup |
| `get_low_mc_1.wav` | "Get low!", gritty male hype MC | 0.84 s | into a half-time section |
| `hands_up_clean_mc_1.wav` | "Put your hands the heck up!" (clean), gritty male hype MC | 1.47 s | the radio edit of the explicit line |
| `hands_up_explicit_mc_1.wav` | "Put your hands the fuck up!" (EXPLICIT), gritty male hype MC | 1.69 s | syllables: the festival call, word by word |
| `hands_up_explicit_mc_2.wav` | "Put your hands the fuck up!" (EXPLICIT), gritty male hype MC | 1.91 s | syllables: the festival call, word by word |
| `hands_up_mc_1.wav` | "Hands up!", gritty male hype MC | 1.08 s | two hits: 'hands' on 3, 'up' on 4 |
| `here_we_go_mc_1.wav` | "Here we go!", gritty male hype MC | 1.05 s | the last bar of a build |
| `hey_mc_1.wav` | "Hey!", gritty male hype MC | 0.59 s | on the snare of every second bar |
| `hey_mc_2.wav` | "Hey!", gritty male hype MC | 0.49 s | on the snare of every second bar |
| `lets_go_mc_1.wav` | "Let's go!", gritty male hype MC | 0.67 s | the line right before the drop |
| `lets_go_mc_2.wav` | "Let's go!", gritty male hype MC | 1.19 s | the line right before the drop |
| `make_some_noise_mc_1.wav` | "Make some noise!", gritty male hype MC | 1.28 s | 'noise' on beat 1 of the drop |
| `one_two_three_four_mc_1.wav` | "One, two, three, four!", gritty male hype MC | 2.42 s | a count-in, one slice per beat |
| `put_your_hands_up_mc_1.wav` | "Put your hands up!", gritty male hype MC | 1.20 s | syllables: one word per beat of the last bar |
| `put_your_hands_up_mc_2.wav` | "Put your hands up!", gritty male hype MC | 2.15 s | syllables: one word per beat of the last bar |
| `say_what_mc_1.wav` | "Say what?", gritty male hype MC | 0.74 s | call and response with the lead |
| `three_two_one_mc_1.wav` | "Three, two, one!", gritty male hype MC | 2.52 s | the countdown into the drop |
| `turn_it_up_mc_1.wav` | "Turn it up!", gritty male hype MC | 0.92 s | under a filter sweep opening |
| `uh_mc_1.wav` | "Uh!", gritty male hype MC | 0.31 s | a grunt on the downbeat after the drop |
| `uh_mc_2.wav` | "Uh!", gritty male hype MC | 0.64 s | a grunt on the downbeat after the drop |
| `what_mc_1.wav` | "What!", gritty male hype MC | 0.44 s | a stab on the off-beat |
| `woo_mc_1.wav` | "Woo!", gritty male hype MC | 0.62 s | a crowd lift at the top of a build |
| `woo_mc_2.wav` | "Woo!", gritty male hype MC | 0.53 s | a crowd lift at the top of a build |
| `yeah_mc_1.wav` | "Yeah!", gritty male hype MC | 0.43 s | answer the hook's last word |
| `yeah_mc_2.wav` | "Yeah!", gritty male hype MC | 0.75 s | answer the hook's last word |
| `yo_long_mc_1.wav` | "Yooooo!", gritty male hype MC | 1.16 s | a long call: reverse it into a drop, or let it ring over a breakdown |
| `yo_mc_1.wav` | "Yo!", gritty male hype MC | 0.88 s | one-shot ad-lib: drop it on the 'and' of 4 or answer the snare |
| `yo_mc_2.wav` | "Yo!", gritty male hype MC | 0.56 s | one-shot ad-lib: drop it on the 'and' of 4 or answer the snare |
| `yo_mc_3.wav` | "Yo!", gritty male hype MC | 0.57 s | one-shot ad-lib: drop it on the 'and' of 4 or answer the snare |
| `yo_question_mc_1.wav` | "Yo?", gritty male hype MC | 0.58 s | a questioning yo for the gap before a fill |
| `yo_roll_mc_1.wav` | "Yo, yo, yo yo yo yo!" (the trap roll), gritty male hype MC | 2.91 s | transients: one 'yo' per key, roll the last ones on 1/32s |
| `yo_roll_mc_2.wav` | "Yo, yo, yo yo yo yo!" (the trap roll), gritty male hype MC | 2.06 s | transients: one 'yo' per key, roll the last ones on 1/32s |

## Shouts/Ad-Libs (32)

| File | What | Length | Chop idea |
|---|---|---|---|
| `are_you_ready_adlib_1.wav` | "Are you ready?", deep trap ad-lib voice | 0.65 s | the bar before the riser peaks |
| `aye_adlib_1.wav` | "Aye!", deep trap ad-lib voice | 0.50 s | trap ad-lib on the off-beat |
| `aye_adlib_2.wav` | "Aye!", deep trap ad-lib voice | 0.57 s | trap ad-lib on the off-beat |
| `bass_adlib_1.wav` | "Bass!", deep trap ad-lib voice | 0.55 s | on the first sub hit; pitch it down |
| `bass_adlib_2.wav` | "Bass!", deep trap ad-lib voice | 0.65 s | on the first sub hit; pitch it down |
| `come_on_adlib_1.wav` | "Come on!", deep trap ad-lib voice | 0.95 s | stutter 'come' over a snare roll |
| `drop_it_adlib_1.wav` | "Drop it!", deep trap ad-lib voice | 0.87 s | the last word before the drop |
| `everybody_jump_adlib_1.wav` | "Everybody jump!", deep trap ad-lib voice | 1.02 s | 'jump' on the drop, 'everybody' as a pickup |
| `get_low_adlib_1.wav` | "Get low!", deep trap ad-lib voice | 0.88 s | into a half-time section |
| `hands_up_adlib_1.wav` | "Hands up!", deep trap ad-lib voice | 0.57 s | two hits: 'hands' on 3, 'up' on 4 |
| `here_we_go_adlib_1.wav` | "Here we go!", deep trap ad-lib voice | 1.23 s | the last bar of a build |
| `hey_adlib_1.wav` | "Hey!", deep trap ad-lib voice | 0.47 s | on the snare of every second bar |
| `hey_adlib_2.wav` | "Hey!", deep trap ad-lib voice | 0.39 s | on the snare of every second bar |
| `lets_go_adlib_1.wav` | "Let's go!", deep trap ad-lib voice | 1.11 s | the line right before the drop |
| `lets_go_adlib_2.wav` | "Let's go!", deep trap ad-lib voice | 0.61 s | the line right before the drop |
| `make_some_noise_adlib_1.wav` | "Make some noise!", deep trap ad-lib voice | 1.24 s | 'noise' on beat 1 of the drop |
| `put_your_hands_up_adlib_1.wav` | "Put your hands up!", deep trap ad-lib voice | 1.22 s | syllables: one word per beat of the last bar |
| `put_your_hands_up_adlib_2.wav` | "Put your hands up!", deep trap ad-lib voice | 1.17 s | syllables: one word per beat of the last bar |
| `say_what_adlib_1.wav` | "Say what?", deep trap ad-lib voice | 1.18 s | call and response with the lead |
| `turn_it_up_adlib_1.wav` | "Turn it up!", deep trap ad-lib voice | 0.72 s | under a filter sweep opening |
| `uh_adlib_1.wav` | "Uh!", deep trap ad-lib voice | 0.54 s | a grunt on the downbeat after the drop |
| `uh_adlib_2.wav` | "Uh!", deep trap ad-lib voice | 1.35 s | a grunt on the downbeat after the drop |
| `what_adlib_1.wav` | "What!", deep trap ad-lib voice | 0.35 s | a stab on the off-beat |
| `yeah_adlib_1.wav` | "Yeah!", deep trap ad-lib voice | 0.96 s | answer the hook's last word |
| `yeah_adlib_2.wav` | "Yeah!", deep trap ad-lib voice | 0.72 s | answer the hook's last word |
| `yo_adlib_1.wav` | "Yo!", deep trap ad-lib voice | 0.66 s | one-shot ad-lib: drop it on the 'and' of 4 or answer the snare |
| `yo_adlib_2.wav` | "Yo!", deep trap ad-lib voice | 0.33 s | one-shot ad-lib: drop it on the 'and' of 4 or answer the snare |
| `yo_adlib_3.wav` | "Yo!", deep trap ad-lib voice | 0.83 s | one-shot ad-lib: drop it on the 'and' of 4 or answer the snare |
| `yo_long_adlib_1.wav` | "Yooooo!", deep trap ad-lib voice | 2.22 s | a long call: reverse it into a drop, or let it ring over a breakdown |
| `yo_question_adlib_1.wav` | "Yo?", deep trap ad-lib voice | 0.34 s | a questioning yo for the gap before a fill |
| `yo_roll_adlib_1.wav` | "Yo, yo, yo yo yo yo!" (the trap roll), deep trap ad-lib voice | 3.02 s | transients: one 'yo' per key, roll the last ones on 1/32s |
| `yo_roll_adlib_2.wav` | "Yo, yo, yo yo yo yo!" (the trap roll), deep trap ad-lib voice | 2.08 s | transients: one 'yo' per key, roll the last ones on 1/32s |

## Shouts/Female MC (34)

| File | What | Length | Chop idea |
|---|---|---|---|
| `are_you_ready_fem_1.wav` | "Are you ready?", female festival MC | 0.97 s | the bar before the riser peaks |
| `aye_fem_1.wav` | "Aye!", female festival MC | 0.53 s | trap ad-lib on the off-beat |
| `aye_fem_2.wav` | "Aye!", female festival MC | 0.67 s | trap ad-lib on the off-beat |
| `come_on_fem_1.wav` | "Come on!", female festival MC | 0.71 s | stutter 'come' over a snare roll |
| `drop_it_fem_1.wav` | "Drop it!", female festival MC | 0.59 s | the last word before the drop |
| `everybody_jump_fem_1.wav` | "Everybody jump!", female festival MC | 1.00 s | 'jump' on the drop, 'everybody' as a pickup |
| `get_low_fem_1.wav` | "Get low!", female festival MC | 0.51 s | into a half-time section |
| `hands_up_clean_fem_1.wav` | "Put your hands the heck up!" (clean), female festival MC | 1.96 s | the radio edit of the explicit line |
| `hands_up_explicit_fem_1.wav` | "Put your hands the fuck up!" (EXPLICIT), female festival MC | 1.74 s | syllables: the festival call, word by word |
| `hands_up_explicit_fem_2.wav` | "Put your hands the fuck up!" (EXPLICIT), female festival MC | 1.97 s | syllables: the festival call, word by word |
| `hands_up_fem_1.wav` | "Hands up!", female festival MC | 0.74 s | two hits: 'hands' on 3, 'up' on 4 |
| `here_we_go_fem_1.wav` | "Here we go!", female festival MC | 0.89 s | the last bar of a build |
| `hey_fem_1.wav` | "Hey!", female festival MC | 0.78 s | on the snare of every second bar |
| `hey_fem_2.wav` | "Hey!", female festival MC | 0.95 s | on the snare of every second bar |
| `lets_go_fem_1.wav` | "Let's go!", female festival MC | 0.86 s | the line right before the drop |
| `lets_go_fem_2.wav` | "Let's go!", female festival MC | 0.93 s | the line right before the drop |
| `make_some_noise_fem_1.wav` | "Make some noise!", female festival MC | 0.88 s | 'noise' on beat 1 of the drop |
| `one_two_three_four_fem_1.wav` | "One, two, three, four!", female festival MC | 2.68 s | a count-in, one slice per beat |
| `put_your_hands_up_fem_1.wav` | "Put your hands up!", female festival MC | 1.19 s | syllables: one word per beat of the last bar |
| `put_your_hands_up_fem_2.wav` | "Put your hands up!", female festival MC | 1.10 s | syllables: one word per beat of the last bar |
| `say_what_fem_1.wav` | "Say what?", female festival MC | 0.86 s | call and response with the lead |
| `three_two_one_fem_1.wav` | "Three, two, one!", female festival MC | 1.85 s | the countdown into the drop |
| `turn_it_up_fem_1.wav` | "Turn it up!", female festival MC | 0.80 s | under a filter sweep opening |
| `woo_fem_1.wav` | "Woo!", female festival MC | 0.75 s | a crowd lift at the top of a build |
| `woo_fem_2.wav` | "Woo!", female festival MC | 1.08 s | a crowd lift at the top of a build |
| `yeah_fem_1.wav` | "Yeah!", female festival MC | 0.38 s | answer the hook's last word |
| `yeah_fem_2.wav` | "Yeah!", female festival MC | 0.42 s | answer the hook's last word |
| `yo_fem_1.wav` | "Yo!", female festival MC | 0.61 s | one-shot ad-lib: drop it on the 'and' of 4 or answer the snare |
| `yo_fem_2.wav` | "Yo!", female festival MC | 0.56 s | one-shot ad-lib: drop it on the 'and' of 4 or answer the snare |
| `yo_fem_3.wav` | "Yo!", female festival MC | 0.91 s | one-shot ad-lib: drop it on the 'and' of 4 or answer the snare |
| `yo_long_fem_1.wav` | "Yooooo!", female festival MC | 2.30 s | a long call: reverse it into a drop, or let it ring over a breakdown |
| `yo_question_fem_1.wav` | "Yo?", female festival MC | 0.42 s | a questioning yo for the gap before a fill |
| `yo_roll_fem_1.wav` | "Yo, yo, yo yo yo yo!" (the trap roll), female festival MC | 2.09 s | transients: one 'yo' per key, roll the last ones on 1/32s |
| `yo_roll_fem_2.wav` | "Yo, yo, yo yo yo yo!" (the trap roll), female festival MC | 1.77 s | transients: one 'yo' per key, roll the last ones on 1/32s |

## Shouts/Raspy (31)

| File | What | Length | Chop idea |
|---|---|---|---|
| `are_you_ready_rasp_1.wav` | "Are you ready?", raspy shouter | 0.96 s | the bar before the riser peaks |
| `bass_rasp_1.wav` | "Bass!", raspy shouter | 0.65 s | on the first sub hit; pitch it down |
| `bass_rasp_2.wav` | "Bass!", raspy shouter | 0.79 s | on the first sub hit; pitch it down |
| `come_on_rasp_1.wav` | "Come on!", raspy shouter | 0.84 s | stutter 'come' over a snare roll |
| `drop_it_rasp_1.wav` | "Drop it!", raspy shouter | 0.62 s | the last word before the drop |
| `everybody_jump_rasp_1.wav` | "Everybody jump!", raspy shouter | 2.34 s | 'jump' on the drop, 'everybody' as a pickup |
| `hands_up_clean_rasp_1.wav` | "Put your hands the heck up!" (clean), raspy shouter | 2.13 s | the radio edit of the explicit line |
| `hands_up_explicit_rasp_1.wav` | "Put your hands the fuck up!" (EXPLICIT), raspy shouter | 1.63 s | syllables: the festival call, word by word |
| `hands_up_explicit_rasp_2.wav` | "Put your hands the fuck up!" (EXPLICIT), raspy shouter | 1.48 s | syllables: the festival call, word by word |
| `hands_up_rasp_1.wav` | "Hands up!", raspy shouter | 1.12 s | two hits: 'hands' on 3, 'up' on 4 |
| `here_we_go_rasp_1.wav` | "Here we go!", raspy shouter | 1.68 s | the last bar of a build |
| `hey_rasp_1.wav` | "Hey!", raspy shouter | 0.66 s | on the snare of every second bar |
| `hey_rasp_2.wav` | "Hey!", raspy shouter | 2.29 s | on the snare of every second bar |
| `lets_go_rasp_1.wav` | "Let's go!", raspy shouter | 0.84 s | the line right before the drop |
| `lets_go_rasp_2.wav` | "Let's go!", raspy shouter | 2.17 s | the line right before the drop |
| `make_some_noise_rasp_1.wav` | "Make some noise!", raspy shouter | 1.14 s | 'noise' on beat 1 of the drop |
| `put_your_hands_up_rasp_1.wav` | "Put your hands up!", raspy shouter | 1.27 s | syllables: one word per beat of the last bar |
| `put_your_hands_up_rasp_2.wav` | "Put your hands up!", raspy shouter | 1.50 s | syllables: one word per beat of the last bar |
| `three_two_one_rasp_1.wav` | "Three, two, one!", raspy shouter | 2.40 s | the countdown into the drop |
| `turn_it_up_rasp_1.wav` | "Turn it up!", raspy shouter | 0.79 s | under a filter sweep opening |
| `what_rasp_1.wav` | "What!", raspy shouter | 0.52 s | a stab on the off-beat |
| `woo_rasp_1.wav` | "Woo!", raspy shouter | 0.78 s | a crowd lift at the top of a build |
| `woo_rasp_2.wav` | "Woo!", raspy shouter | 0.64 s | a crowd lift at the top of a build |
| `yeah_rasp_1.wav` | "Yeah!", raspy shouter | 1.12 s | answer the hook's last word |
| `yeah_rasp_2.wav` | "Yeah!", raspy shouter | 0.59 s | answer the hook's last word |
| `yo_long_rasp_1.wav` | "Yooooo!", raspy shouter | 0.67 s | a long call: reverse it into a drop, or let it ring over a breakdown |
| `yo_rasp_1.wav` | "Yo!", raspy shouter | 0.69 s | one-shot ad-lib: drop it on the 'and' of 4 or answer the snare |
| `yo_rasp_2.wav` | "Yo!", raspy shouter | 0.75 s | one-shot ad-lib: drop it on the 'and' of 4 or answer the snare |
| `yo_rasp_3.wav` | "Yo!", raspy shouter | 1.18 s | one-shot ad-lib: drop it on the 'and' of 4 or answer the snare |
| `yo_roll_rasp_1.wav` | "Yo, yo, yo yo yo yo!" (the trap roll), raspy shouter | 2.13 s | transients: one 'yo' per key, roll the last ones on 1/32s |
| `yo_roll_rasp_2.wav` | "Yo, yo, yo yo yo yo!" (the trap roll), raspy shouter | 1.70 s | transients: one 'yo' per key, roll the last ones on 1/32s |

## Shouts/Demon (10)

| File | What | Length | Chop idea |
|---|---|---|---|
| `bass_demon.wav` | "Bass!", demon voice (MC an octave down, driven) | 0.73 s | under the first bar of a riddim / dubstep drop |
| `come_on_demon.wav` | "Come on!", demon voice (MC an octave down, driven) | 1.16 s | under the first bar of a riddim / dubstep drop |
| `drop_it_demon.wav` | "Drop it!", demon voice (MC an octave down, driven) | 0.86 s | under the first bar of a riddim / dubstep drop |
| `get_low_demon.wav` | "Get low!", demon voice (MC an octave down, driven) | 1.13 s | under the first bar of a riddim / dubstep drop |
| `here_we_go_demon.wav` | "Here we go!", demon voice (MC an octave down, driven) | 1.32 s | under the first bar of a riddim / dubstep drop |
| `lets_go_demon.wav` | "Let's go!", demon voice (MC an octave down, driven) | 0.91 s | under the first bar of a riddim / dubstep drop |
| `make_some_noise_demon.wav` | "Make some noise!", demon voice (MC an octave down, driven) | 1.48 s | under the first bar of a riddim / dubstep drop |
| `put_your_hands_up_demon.wav` | "Put your hands up!", demon voice (MC an octave down, driven) | 1.41 s | under the first bar of a riddim / dubstep drop |
| `what_demon.wav` | "What!", demon voice (MC an octave down, driven) | 0.65 s | under the first bar of a riddim / dubstep drop |
| `yo_demon.wav` | "Yo!", demon voice (MC an octave down, driven) | 1.17 s | under the first bar of a riddim / dubstep drop |

## Shouts/FX Variants (30)

| File | What | Length | Chop idea |
|---|---|---|---|
| `are_you_ready_fem_distorted.wav` | "Are you ready?", female festival MC, Split Drive (drive 0.8) | 0.97 s | layer it on the drop |
| `are_you_ready_fem_megaphone.wav` | "Are you ready?", female festival MC, Digitize 'Megaphone' preset | 0.99 s | a hype call over a build |
| `are_you_ready_fem_reverb_throw.wav` | "Are you ready?", female festival MC, Reverb throw (mix 0.55, size 0.92, 3 s tail) | 2.31 s | the last word of a build, the tail washing into the drop |
| `are_you_ready_fem_stutter_150bpm.wav` | "Are you ready?", female festival MC, a 1/16 stutter of the first syllable at 150 bpm, then the line | 1.37 s | the last bar of a build |
| `are_you_ready_fem_telephone.wav` | "Are you ready?", female festival MC, Digitize 'Telephone' preset | 0.97 s | intro / breakdown call before the full-range line |
| `hands_up_rasp_distorted.wav` | "Hands up!", raspy shouter, Split Drive (drive 0.8) | 1.12 s | layer it on the drop |
| `hands_up_rasp_megaphone.wav` | "Hands up!", raspy shouter, Digitize 'Megaphone' preset | 1.15 s | a hype call over a build |
| `hands_up_rasp_reverb_throw.wav` | "Hands up!", raspy shouter, Reverb throw (mix 0.55, size 0.92, 3 s tail) | 2.79 s | the last word of a build, the tail washing into the drop |
| `hands_up_rasp_stutter_150bpm.wav` | "Hands up!", raspy shouter, a 1/16 stutter of the first syllable at 150 bpm, then the line | 1.52 s | the last bar of a build |
| `hands_up_rasp_telephone.wav` | "Hands up!", raspy shouter, Digitize 'Telephone' preset | 1.13 s | intro / breakdown call before the full-range line |
| `lets_go_mc_distorted.wav` | "Let's go!", gritty male hype MC, Split Drive (drive 0.8) | 0.67 s | layer it on the drop |
| `lets_go_mc_megaphone.wav` | "Let's go!", gritty male hype MC, Digitize 'Megaphone' preset | 0.68 s | a hype call over a build |
| `lets_go_mc_reverb_throw.wav` | "Let's go!", gritty male hype MC, Reverb throw (mix 0.55, size 0.92, 3 s tail) | 2.44 s | the last word of a build, the tail washing into the drop |
| `lets_go_mc_stutter_150bpm.wav` | "Let's go!", gritty male hype MC, a 1/16 stutter of the first syllable at 150 bpm, then the line | 1.07 s | the last bar of a build |
| `lets_go_mc_telephone.wav` | "Let's go!", gritty male hype MC, Digitize 'Telephone' preset | 0.67 s | intro / breakdown call before the full-range line |
| `make_some_noise_mc_distorted.wav` | "Make some noise!", gritty male hype MC, Split Drive (drive 0.8) | 1.28 s | layer it on the drop |
| `make_some_noise_mc_megaphone.wav` | "Make some noise!", gritty male hype MC, Digitize 'Megaphone' preset | 1.29 s | a hype call over a build |
| `make_some_noise_mc_reverb_throw.wav` | "Make some noise!", gritty male hype MC, Reverb throw (mix 0.55, size 0.92, 3 s tail) | 2.79 s | the last word of a build, the tail washing into the drop |
| `make_some_noise_mc_stutter_150bpm.wav` | "Make some noise!", gritty male hype MC, a 1/16 stutter of the first syllable at 150 bpm, then the line | 1.68 s | the last bar of a build |
| `make_some_noise_mc_telephone.wav` | "Make some noise!", gritty male hype MC, Digitize 'Telephone' preset | 1.27 s | intro / breakdown call before the full-range line |
| `put_your_hands_up_mc_distorted.wav` | "Put your hands up!", gritty male hype MC, Split Drive (drive 0.8) | 1.20 s | layer it on the drop |
| `put_your_hands_up_mc_megaphone.wav` | "Put your hands up!", gritty male hype MC, Digitize 'Megaphone' preset | 1.22 s | a hype call over a build |
| `put_your_hands_up_mc_reverb_throw.wav` | "Put your hands up!", gritty male hype MC, Reverb throw (mix 0.55, size 0.92, 3 s tail) | 2.98 s | the last word of a build, the tail washing into the drop |
| `put_your_hands_up_mc_stutter_150bpm.wav` | "Put your hands up!", gritty male hype MC, a 1/16 stutter of the first syllable at 150 bpm, then the line | 1.60 s | the last bar of a build |
| `put_your_hands_up_mc_telephone.wav` | "Put your hands up!", gritty male hype MC, Digitize 'Telephone' preset | 1.20 s | intro / breakdown call before the full-range line |
| `yeah_adlib_distorted.wav` | "Yeah!", deep trap ad-lib voice, Split Drive (drive 0.8) | 0.96 s | layer it on the drop |
| `yeah_adlib_megaphone.wav` | "Yeah!", deep trap ad-lib voice, Digitize 'Megaphone' preset | 0.97 s | a hype call over a build |
| `yeah_adlib_reverb_throw.wav` | "Yeah!", deep trap ad-lib voice, Reverb throw (mix 0.55, size 0.92, 3 s tail) | 2.30 s | the last word of a build, the tail washing into the drop |
| `yeah_adlib_stutter_150bpm.wav` | "Yeah!", deep trap ad-lib voice, a 1/16 stutter of the first syllable at 150 bpm, then the line | 1.36 s | the last bar of a build |
| `yeah_adlib_telephone.wav` | "Yeah!", deep trap ad-lib voice, Digitize 'Telephone' preset | 0.94 s | intro / breakdown call before the full-range line |

## Shouts/Loops (6)

| File | What | Length | Chop idea |
|---|---|---|---|
| `yo_roll_adlib_140bpm.wav` | the trap 'yo' roll on a grid (yo . yo . yo yo yo yo), deep trap ad-lib voice | 1.71 s | beats 1/8: rearrange the yo's, or play it whole on the bar before the drop |
| `yo_roll_fem_150bpm.wav` | the trap 'yo' roll on a grid (yo . yo . yo yo yo yo), female festival MC | 1.60 s | beats 1/8: rearrange the yo's, or play it whole on the bar before the drop |
| `yo_roll_mc_140bpm.wav` | the trap 'yo' roll on a grid (yo . yo . yo yo yo yo), gritty male hype MC | 1.71 s | beats 1/8: rearrange the yo's, or play it whole on the bar before the drop |
| `yo_triplets_adlib_140bpm.wav` | a triplet 'yo' roll, deep trap ad-lib voice | 1.71 s | beats 1/8: rearrange the yo's, or play it whole on the bar before the drop |
| `yo_triplets_fem_150bpm.wav` | a triplet 'yo' roll, female festival MC | 1.60 s | beats 1/8: rearrange the yo's, or play it whole on the bar before the drop |
| `yo_triplets_mc_140bpm.wav` | a triplet 'yo' roll, gritty male hype MC | 1.71 s | beats 1/8: rearrange the yo's, or play it whole on the bar before the drop |

## Vocal Phrases (13)

| File | What | Length | Chop idea |
|---|---|---|---|
| `phrase_city_poet_1.wav` | "The city never sleeps, the speakers never stop.", deep spoken-word voice | 4.00 s | spoken intro, or chopped on the 8ths |
| `phrase_city_poet_2.wav` | "The city never sleeps, the speakers never stop.", deep spoken-word voice | 4.80 s | spoken intro, or chopped on the 8ths |
| `phrase_feel_narr_1.wav` | "Can you feel it? Can you feel the bass?", breathy female narrator | 2.90 s | chop 'feel' and 'bass' into a hook |
| `phrase_feel_narr_2.wav` | "Can you feel it? Can you feel the bass?", breathy female narrator | 2.94 s | chop 'feel' and 'bass' into a hook |
| `phrase_future_poet_1.wav` | "Welcome to the future. Welcome to the sound.", deep spoken-word voice | 3.55 s | an intro line; reverse-throw 'sound' |
| `phrase_future_poet_2.wav` | "Welcome to the future. Welcome to the sound.", deep spoken-word voice | 3.68 s | an intro line; reverse-throw 'sound' |
| `phrase_lights_narr_1.wav` | "Turn the lights down low, and let the night begin.", breathy female narrator | 3.18 s | syllables + chords tuning: a melodic chop |
| `phrase_lights_narr_2.wav` | "Turn the lights down low, and let the night begin.", breathy female narrator | 3.31 s | syllables + chords tuning: a melodic chop |
| `phrase_rhythm_poet_1.wav` | "One more time, feel the rhythm, move your body.", deep spoken-word voice | 5.79 s | house vocal chops on the off-beats |
| `phrase_rhythm_poet_2.wav` | "One more time, feel the rhythm, move your body.", deep spoken-word voice | 3.87 s | house vocal chops on the off-beats |
| `phrase_stars_narr_1.wav` | "We are made of starlight, we are made of sound.", breathy female narrator | 4.00 s | breakdown texture, tuned to the chords |
| `phrase_stars_narr_2.wav` | "We are made of starlight, we are made of sound.", breathy female narrator | 3.08 s | breakdown texture, tuned to the chords |
| `sung_hook_aria_128bpm.wav` | sung hook 'oh-ah-yeah-na-na-hey-oh-ah' (Ling Voice, Aria), 128 bpm | 4.25 s | syllables + chords tuning: the future-bass chop |

## Breaks (5)

| File | What | Length | Chop idea |
|---|---|---|---|
| `break_amenish_170bpm.wav` | amen-style break (kick, snare, ghosts, ride), original, 170 bpm, 2 bars | 2.82 s | beats 1/16, To Piano Roll, Shuffle: jungle edits |
| `break_boombap_90bpm.wav` | boom-bap loop, 90 bpm, 2 bars | 5.33 s | beats 1/8, reverse slice 4 |
| `break_funky_140bpm.wav` | funky break with open hats, 140 bpm, 2 bars | 3.43 s | transients: stutter the snares into fills |
| `break_house_124bpm.wav` | four-on-the-floor house loop, 124 bpm, 2 bars | 3.87 s | beats 1/8: re-order for a garage swing |
| `break_trap_140bpm.wav` | trap loop with hat rolls, 140 bpm, 2 bars | 3.43 s | transients: rebuild the hat rolls |

## Stabs (3)

| File | What | Length | Chop idea |
|---|---|---|---|
| `growl_bass_hits_f_minor.wav` | 8 Growl 'stab' bass hits in F minor | 4.80 s | transients: one chord per key, play them off-beat or Shuffle |
| `stabs_prism_deep_120bpm.wav` | 4 Prism 'Deep Stab' chords on quarters, 120 bpm | 2.00 s | transients: one chord per key, play them off-beat or Shuffle |
| `stabs_prism_minor_chords.wav` | 8 Prism 'Brass Stab' chords: Am F C G Am F G E | 5.83 s | transients: one chord per key, play them off-beat or Shuffle |

## FX (11)

| File | What | Length | Chop idea |
|---|---|---|---|
| `data_burst.wav` | Ling Cinema 'Data Burst' | 1.87 s | glitch fills |
| `deep_braam.wav` | Ling Cinema 'Deep Braam' | 5.50 s | trailer hit / intro |
| `fast_whoosh.wav` | Ling Cinema 'Fast Whoosh' | 1.26 s | into a transition |
| `fx_hits_cinema.wav` | 6 Cinema hits in a row (impact, sub drop, laser, glitch, whoosh, tape stop) | 10.80 s | transients with a long gap: one hit per key |
| `laser_zap.wav` | Ling Cinema 'Laser Zap' | 1.52 s | the last 16th before the drop |
| `noise_downlifter.wav` | Ling Cinema 'Noise Downlifter' | 2.14 s | out of the drop |
| `reverse_cymbal.wav` | Ling Cinema 'Reverse Cymbal' | 2.17 s | into the downbeat |
| `sub_drop.wav` | Ling Cinema 'Sub Drop' | 2.20 s | under the impact |
| `tape_stop.wav` | Ling Cinema 'Tape Stop' | 2.13 s | the end of a drop |
| `trailer_hit.wav` | Ling Cinema 'Trailer Hit' | 3.00 s | on the drop's downbeat |
| `white_noise_riser.wav` | Ling Cinema 'White Noise Riser' | 8.72 s | the last 4 bars of a build |
