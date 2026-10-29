# EDM production techniques: bass, leads, pads, signature sounds (and what LingStationX can do)

Research notes, 2026-10-28. Every technique has a source link. Lines marked **[inference]** are my own reading, not something a source says. Lines marked **[community]** come from forums or third-party recreations, not from the artist.

The machine-readable companion is `docs/edm_recipes_draft.json`, a draft.

* **Size and coverage:** 35 recipes covering bass, lead, chord, pad, arp and fx.
* **Fields in each recipe:** `id`, `name`, `role`, `genres`, `inspired_by`, `instrument`, `params`, `fx_chain` (effect, params, why), `automation`, `composition`, `mix`, `sources` and `notes`.
* **Names are checked:** a script compared every param and effect-param name against the parameter lists in growl.rs, prism.rs, fx.rs, bassfx.rs, vocoder.rs and hypergrowl.rs. All of them match.
* **Name format:** names use spaces, as `param_names()` returns them. Patch files write `_` instead.
* **Guesses are flagged:** each recipe's `notes` field says which values are guesses.

**How to read the DAW mapping.** Each technique ends with **DAW:** and one of two labels:

* *now*: it can be done today. The line names the instrument and the parameters or effects to use.
* *missing*: it cannot be done today. The line says what would need to be added.

Parameter names are the exact names in `ling-daw/src/dsp/growl.rs`, `prism.rs`, `fx.rs` and `bassfx.rs`. Patch files write them with `_` in place of spaces.

Useful value mappings, read from the code:

| Instrument | Parameter | Value mapping |
|---|---|---|
| Growl | `cut` | Hz = 30 x 2^(9.2 v). 0.35 is about 280 Hz, 0.5 about 700 Hz, 0.55 about 1 kHz, 0.62 about 1.6 kHz. |
| Growl | `detn` | v x 40 cents |
| Growl | `mb xo` | crossovers at 60 x 2^(4 v) Hz and 8 times that. 0.4 gives about 180 Hz / 1.45 kHz. |
| Growl | matrix cell `m <src><dst>` | (amount + 4) / 8, so 0.5 = off and 0.625 / 0.75 / 0.875 / 1.0 = +1 to +4 |
| Growl | matrix destinations | p pitch, w wave position, f FM amount, c cutoff, q resonance, v vowel, d drive, a amp, n pan, r lane-1 rate, k comb tune, o fold, s frequency shift |
| Prism | `cut` | Hz = 20 x 2^(10 v). 0.38 is about 280 Hz, 0.5 about 640 Hz, 0.7 about 2.6 kHz. |
| Prism | `a uni` / `b uni` | voices = 1 + round(6 v), from 1 to 7 |
| Prism | `fenv` | 0.5 = no envelope |
| Prism | matrix cell `x <src><dst>` | (v - 0.5) x 2 |
| Shared pro stage | `mono lo` | corner about 40 x 10^v Hz. 0.48 is about 120 Hz. |
| `Imager` | `mono below` | 20 x 2^(5 v) Hz. 0.52 is about 120 Hz. |
| `Split Drive` | `split` | 40 x 2^(4.3 v) Hz. 0.37 is about 120 Hz. |

---

## 1. Bass

### 1.1 Dubstep growl (the core mid-bass)

* **Recipe 1: saw through a band-pass, then OTT and grit.** A plain saw goes through a tight band-pass around **1 kHz**, then **three OTT instances in series** ("three is the sweet spot"), then a resonator (Corpus) or a frequency shifter for aliasing grit, then Erosion for noise. This is the Virtual Riot masterclass chain. [Slam Academy masterclass recap](https://slamacademy.com/blog/virtual-riot-masterclass)
  **DAW (now):** Growl with `table`=saw (0), `ftype`=bp (0.25), `cut`≈0.55, `res` 0.3-0.5 and `ott` 0.6. Then add up to two more `OTT` effects, a `Freq Shifter` (small `shift`, `mix` 0.3) or a `Comb`, and `crush` / `nois` for the Erosion-like noise. **Missing:** a stacked-OTT preset ("OTT x3") in one effect. A `stages` param on `OTT` would do it.
* **Recipe 2: FM, then filter, envelopes and a separate sub.** Add FM. Use a 24 dB low-pass at about **200 Hz** with roughly 25% resonance. Give the amp a long decay. Put the sine sub on its own track. Modulate the FM amount with an envelope or a one-shot LFO. [Attack Magazine, DnB foghorn bass](https://attackmagazine.com/?p=99684)
  **DAW (now):** Growl `b fm` + `b rat`, with matrix `m envf` (env → FM amount) and `m l1f` (lane 1 → FM amount). Use a Prism `Warm Sub` or Growl `sub` for the sub.
* **Recipe 3: move the wavetable position with an LFO.** The classic growl is an LFO (or a drawn shape) on wavetable position, usually through heavy distortion. [ADSR Skrillex-style growl in Serum](https://www.adsrsounds.com/serum-tutorials/making-a-skrillex-growl-in-serum/), [Bonedo Serum](https://www.bonedo.de/artikel/sounddesign-mit-serum-wavetable-in-der-praxis), [musicproductionwiki](https://musicproductionwiki.com/articles/how-to-recreate-the-dubstep-growl-bass) [community]
  **DAW (now):** Growl lanes `l1`-`l4` (16 points each; `len` 0.5-16 beats, `loop`, `trig`) into matrix `m l1w` (position) and `m l2c` (cutoff). Use `table`=grwl (0.333) or vox (0.667).
* **Recipe 4: FM from scratch.** Skrillex says he moved to FM8 because Noisia used it. He found FM "more elemental" than wavetable synths. [MusicRadar classic interview](https://www.musicradar.com/news/classic-interview-skrillex)
  The usual FM8 growl starts from a saw in a two-operator setup. [Dubspot FM8 growl](https://blog.dubspot.com/sound-design-tutorial-native-instruments-komplete-fm8)
  **DAW (now):** Growl osc B as the modulator (`b wave`, `b rat` from 0.5x to 7x, `b fm`). Prism `mode`=pm (0.4) with `amt`. **Missing:** a real multi-operator FM engine (an operator matrix with 3 or more operators and feedback). Growl has one modulator, and Prism has a single A/B phase-mod.
* **Recipe 5: formant-ready wavetable.** Virtual Riot's Pigments growl uses a formant-ready wavetable, tight band-pass filtering, stacked multiband dynamics and a little Corroder. He drives several targets from one downward function curve: wavetable position, filter, resonance and LFO speed. [Arturia: Virtual Riot](https://www.arturia.com/stories/virtual-riot)
  **DAW (now):** Growl `formant` (0.5 = off; it shifts the spectrum without moving pitch), `ftype`=bp, `ott`, and `mb drv` / `mb xo`. For the one-curve trick, draw one lane and route it to several destinations in the matrix: `m l1w`, `m l1c`, `m l1q`, `m l1r`. The `r` destination (lane-1 rate) is the "LFO speed" target.
* **Recipe 6: talking bass / vowels.** Classic growls use vowel (formant) filters driven by a vowel-shaped modulation, then get resampled. [Image-Line forum Skrillex growl thread](https://forum.image-line.com/viewtopic.php?p=586340) [community]
  **DAW (now):** Growl `ftype`=vow (1.0) with `vow`, or the **Talk** sequencer: `talk`, `t rate`, `t glid`, `t len`, `t res`, `t sh`, and the steps `t s0`..`t s15`. Matrix `m l1v` gives a lane-driven vowel.
* **Recipe 7: comb filter.** Route the oscillators into a comb filter tuned to the song, with feedback and damping. Add ring modulation. [SoundBridge dark dubstep synths](https://soundbridge.io/en/dark-dubstep-synths) [community]
  **DAW (now):** Growl `comb`, `c tune` (note-relative, ±24 semitones), `c fb` (negative = hollow) and `c damp`, with matrix `k` for sweeps. The `Comb` effect has a fixed `note`. **Missing:** key-tracking on the `Comb` *effect*, so it follows the MIDI. Only Growl's internal comb follows the note.
* **Recipe 8: multiband distortion.** Noisia "always use multiband" distortion (Trash, Clip Control) and say it adds sub content and keeps the stereo image. [iZotope: Noisia](https://www.izotope.com/en/learn/noisia)
  The Attack DnB patch distorts three bands: lows saturated with the crossover at about **200 Hz**, mids driven hard, highs saturated, with the mid/high split in the **mid-2 kHz** region. Then a compressor (about -28.6 dB threshold, 4.85:1), a boost around 4.85 kHz and a hard stereo widener. [Attack Magazine](https://attackmagazine.com/?p=99684)
  **DAW (now):** Growl `mb drv` with `mb xo`≈0.4-0.45 (about 180-210 Hz / 1.5-1.7 kHz), or the `Split Drive` effect (`split`, `drive`, `mode`, `tone`, `mono low`). **Missing:** a 3-band split with freely placed crossovers and a per-band distortion type. The `EQ` effect is only a 3-band shelf/peak; a parametric bell (for example +3 dB at 4.8 kHz) would need a parametric EQ.
* **Recipe 9: resampling chains.** Make a patch, split the frequencies, add effects, export to WAV, re-import into a sampler, and repeat. [dnbforum: bass resampling](https://dnbforum.com/threads/bass-resampling.120977/), [EDMProd: resampling](https://www.edmprod.com/resampling-audio/)
  Virtual Riot records long sound-design sessions, chops the usable bits, and resynthesises recordings or turns them into Serum wavetables. [Antares interview](https://www.antarestech.com/blog/virtual-riot-interview)
  Noisia prefer to work with small audio fragments so they can see the transients. [MusicRadar: Noisia](https://www.musicradar.com/news/tech/interview-noisia-on-beats-basslines-software-and-more-513071)
  **DAW (now):** `daw_bounce` plus a Sampler zone, or the Rainbow Hypergrowl sample section (`smix`, `spos`, `sscan`, `freeze`, `gsrc`). **Missing:** "resample to Growl wavetable", which would turn a bounced audio slice into a `table` slot for Growl or Prism. A one-click "bounce selection to a new Sampler track" would also help.
* **Recipe 10: phaser / flanger movement.** Riddim and neuro producers use flangers and phasers on resampled bass. [DNB Academy lesson list](https://edmprod.teachable.com/courses/1135170) [community]
  A phaser on a reese changes its character. [routenote reese](https://create.routenote.com/blog/how-to-make-a-reese-bass/)
  **DAW (now):** `Phaser` (`stages`, `rate`, `depth`, `center`, `feedback`, `stereo`) and `Flanger`. Note that the automatic chains in `space::pitch_altering` refuse the Flanger, so a recipe has to add it explicitly.
* **Recipe 11: pitch-envelope plucks and zaps.** A quick pitch envelope at the start of the sound gives zaps and chirps. [PML chord stab](https://www.productionmusiclive.com/blogs/news/1-2-5-how-to-make-a-chord-stab-in-serum-sound-design-tutorial)
  **DAW (now):** Growl `penv` (±48 semitones) and `pdec`. Prism matrix `x m1pit` with a fast MSEG.

### 1.2 Riddim

* **Tempo and drums.** 140-145 BPM. Kick on 1 and 3, snare/clap on 2 and 4, plus a quieter off-beat kick on 2 and 4. [EDMProd: riddim like Subtronics](https://www.edmprod.com/how-to-make-riddim/)
* **Bass.** Start from a short sample chop pitched down an octave. Place the chops to fit the drums and fade each one so the kick and clap come through. The chain is a filter in envelope mode, then a noise-shaper distortion with feedback (Roar), then OTT. [EDMProd](https://www.edmprod.com/how-to-make-riddim/)
* **Sound switching.** Replace one hit in the loop with a different Serum preset, then do the same again later in the loop. [EDMProd](https://www.edmprod.com/how-to-make-riddim/)
* **Sub.** The sub plays one note, its level is shaped by a 1/4-note LFO, and its ADSR matches the main bass. [EDMProd](https://www.edmprod.com/how-to-make-riddim/)
* **Arrangement map.** 2-bar anacrusis, 8 intro, 8 synth build, 8 drum build, 4-bar false drop, then drops 1A/1B (8 + 8 bars), the build again, drops 2A/2B, and an 8-bar outro. [EDMProd](https://www.edmprod.com/how-to-make-riddim/)
* **Subtronics** builds new basses for every song in Serum. [EDM.com interview](https://edm.com/interviews/subtronics-on-bass-music) (from the search snippet; the page itself returned 403)
* **DAW (now):** The Growl Technique "riddim" skin (`growlskin.rs`: gate 0.55, tresillo/son/halftime cells) and Growl lanes as a hard on/off gate (see `Growl_Radio_Riddim_Growl.ling`). The drum feel tools exist in the arrangement agent.
  **Missing:**
  * **Per-hit patch switching on one track.** A "sound slot" lane that picks one of N Growl patches per note or per bar, with an A/B morph. The workaround today is 2-4 Growl tracks with alternating clips.
  * **A riddim kick pattern with the off-beat "whack" kick** in the drum pattern library. [inference]
  * **Matching the sub envelope to the main bass automatically.** [inference]

### 1.3 Colour bass (chord-following growls)

* **What it is.** Heavy midrange growls that carry full major or minor chords. Producers get there with vocoders, resonators, granular synthesis and pitch-mapping (Zynaptiq Pitchmap). The genre runs at about 140-150 BPM, half-time. [Futureproof Genre Explorer](https://genreexplorer.futureproofmusicschool.com/genre/colour-bass)
* **The methods, as listed by Chime** (who coined the name): vocoding, convolution with chord impulses, Pitchmap, and Morph plugins. [Chime FAQ](https://chimetunes.net/faq)
* **Two community recipes:**
  * Convolve a decaying supersaw chord with the growl. [Image-Line forum](https://forum.image-line.com/viewtopic.php?p=1717981) [community]
  * Feed a synth chord into the vocoder's carrier and keep the vocoder away from the lows. [BassGorilla vocoder growl](https://bassgorilla.com/ableton-vocoder-tutorial-bass-growl/)
* **DAW (now), three ways:**
  1. **Vocoder.** Put the `Vocoder` effect on a Prism chord track (the carrier) and set `source`=aux, so the Growl track's routed audio is the modulator. Set `lo` so the lows stay out, then add `bands`, `q` and `formant`. The vocoder's own code describes it as "carrier = audio at the effect, modulator = routed aux".
  2. **Growl chord stack.** Growl `stack`=min (0.75) or maj (1.0) gives a fixed triad on every note. It is crude, but it is chord-coloured.
  3. **Resonators.** Prism (16 voices) with the note-tuned `comb`, `drive` and `vsat` plays real chords.
  **Missing:**
  * **A pitch-map / spectral-resonator effect** that re-tunes any audio's partials to the chord of the moment. `chops::chord_at` already knows the chord, so this effect could read it.
  * **A polyphonic Growl mode**, with up to 4 voices sharing the lanes.

### 1.4 Reese and neuro bass

* **The basic reese.** Two saws, one detuned about **-50 cents**, then a low-pass, a little distortion and unison. [dnbforum](https://dnbforum.com/threads/how-is-the-reese-effect-done.185969/) [community]
  * Beating gets faster as you play higher.
  * Set the phases to the same start point.
  * Use mono unison with 2 voices.
  * Lower the detune until the beating is the speed you want.
  [Futureproof: reese](https://futureproofmusicschool.com/blog/reese-bass-sound-design-everything-you-need-to-know)
* **Neuro processing.** Band-pass, distortion, multiband distortion, chorus, and a notch swept by an LFO or drawn curves. [dnbforum neuro thread](https://dnbforum.com/threads/neuro-bass-processing-tutorial.178895/) [community]
* **DAW (now):** `Prism_Radio_Reese_Bass` (`a det` / `b det`, `osc rst`=2 for phase reset, `fmodel` ladder, `lad drv`, `vsat`, `mono lo` 1.0). The neuro screech comes from Growl `sync` + `s mod` (hard sync swept by lane 3) and `ftype`=ntc (0.75) with `m l2c`.
  **Missing:** a detune expressed in cents (today it is relative), and a "beat rate" readout. [inference]

### 1.5 Wobble and future-bass bass

* **Wobble.** A rich oscillator, then a low-pass or band-pass, with an LFO on cutoff synced to song divisions; triplets (1/8T, 1/12) are common. Automating the LFO *rate* per beat is what makes the "wub" talk. A ramp shape gives a sharper wobble, a triangle a smoother one. [MusicRadar: LFO wobble](https://musicradar.com/how-to/lfo-wobble-bass), [DJTechTools forum](https://forum.djtechtools.com/t/anybody-know-how-to-make-a-repetitive-wobble-bass/69195)
  **DAW (now):**
  * Growl lanes have `len` 0.5-16 beats; the `r` matrix destination modulates lane-1 rate.
  * Prism `l1 sync` / `l2 sync` reach 2 bars to 1/16 (`SYNC_DIV` = 0.125, 0.25, 0.5, 1, 1.5, 2, 3, 4 cycles per beat). 3 cycles per beat is a real 1/8T. 1.5 is a 1/4T, although the code comment calls it "dotted 1/8".
  * A triplet wobble inside a Growl lane can be faked by drawing 3 bumps across a 1- or 2-beat lane (16 points do not divide by 3, so it is approximate).
  **Missing:** 1/16T and the dotted values (0.75 and 1.5 beats) in Prism `SYNC_DIV`, and 1/3, 2/3 and 1.5-beat lane lengths in Growl `LANE_LEN`. The code comment on 1.5 should also be fixed.
* **Future-bass bass.** Usually a plain detuned saw, or a reese-like note that follows the chord root under supersaw chords. [inference]
  **DAW (now):** Prism.

### 1.6 Sub, mono low end, kick and bass

* **Mono low end.** Keep 50-120 Hz centred: put a steep low-cut on the *side* channel at about 120 Hz. [Armada University](https://www.armadamusic.com/university/music-production-articles/how-to-mix-your-kick-and-bass-5-must-know-methods)
* **Sub layer.** Low-pass the sub at about 125 Hz and start the top layer's EQ there. [MusicTech](https://musictech.com/tutorials/weekend-workshop-sculpt-sub-bass/)
* **Ducking the bass under the kick.** Attack 0-5 ms, release 50-100 ms, ratio 3:1-6:1. [Dubspot Datsik analysis](https://blog.dubspot.com/electronic-music-theory-analyzing-dubstep-basslines-datsiks-3-fist-style) (from the search snippet)
  The alternative is a 1/4-note volume LFO on the sub. [DJTechTools forum](https://forum.djtechtools.com/t/kick-drum-sidechaining/27571)
* **Virtual Riot's setup.** A sidechain rack ducks everything except the drums from a MIDI trigger (C1). Under the distorted mid bass sits a clean sine sub, in grouped tracks. [Slam Academy](https://slamacademy.com/blog/virtual-riot-masterclass)
* **808.** A sine with a pitch envelope for the knock. Distort a copy for harmonics so it carries on phones; small glide. [Amped Studio](https://www.ampedstudio.com/blog/secrets-of-808-bass/), [Violet Recording](https://violetrecording.com/how-to-design-an-808/)
* **DAW (now):**
  * Growl / Prism `mono lo` (≈0.48 = 120 Hz), `Imager` `mono below` 0.52, `Split Drive` `mono low`.
  * Growl `sub`, `sub oct`, `sub sat`.
  * The `Ducker` effect (keyed by another track's notes: `depth`, `attack`, `hold`, `release`, `curve`).
  * 808: Growl `penv`/`pdec` + `sub sat` + `glid`, or a sine Prism with `x m1pit`.
  **Missing:**
  * **A "duck all but drums" bus macro.** Today you add one `Ducker` per track.
  * **A sub-follows-bass helper** that writes a sub track with the main bass's roots and envelope. [inference]

---

## 2. Leads

* **Supersaw.** Sources disagree on the numbers, so treat these as starting points:
  * **Attack (Sylenth):** 8 voices per oscillator with detune "just before halfway". Layers at 0 / +1 / -1 octave, fine ±0.09, slightly panned L/R. A pulse layer. Filters open with about 1/3 drive. Reverb size halfway. [Attack Magazine Sylenth supersaw](https://www.attackmagazine.com/technique/synth-secrets/sylenth-supersaw)
  * **Spire recipes:** 3 saws × 9 voices with small fine offsets, plus noise and a high-pass. [ProduceLikeAPro](https://producelikeapro.com/blog/supersaw-synth-explained/)
  * **Detune by ear:** raise it until it "just starts" to sound out of tune, or until it is wide but not phasey. Some push it to maximum. [Syntorial](https://www.syntorial.com/tag/synth-quickie/), [SoundBridge unison](https://www.soundbridge.io/make-bigger-synths-using-unison)
  **DAW (now):** `Prism_Radio_Supersaw_Anthem`: `a uni`=1.0 (7 voices) + `b uni` 0.67 (5), `a det` 0.5-0.6, `a sprd`/`b sprd` 1.0, `b semi` for +7 or `b oct` ±1, `blend` (centre-voice weighting, like Serum's blend), `width`, `mono lo`, `air`. **Missing:** more than 7 unison voices, and a third oscillator for the octave-down layer (the workaround is a second track).
* **Screech lead.** Several ways to get there:
  * Pitch envelopes, LFOs and sample & hold on pitch (Massive). [Loopmasters screech](https://www.loopmasters.com/articles/2107-Massive-Dubstep-Screech-Synth-Leads-FX-Part-3-4)
  * A sine-based wavetable into a "scream" filter; opening the cutoff turns the bass into a screech. [SoundBridge modern dubstep leads](https://soundbridge.io/en/modern-dubstep-leads)
  * For hardstyle screeches, an unsynced vibrato at about **20 Hz**. [ADSR hardstyle screech](https://www.adsrsounds.com/serum-tutorials/hardstyle-screech-sound-design-with-serum/)
  **DAW (now):** Growl `sync` + `s mod`, `table`=mtl, `ftype`=bp with high `res`, `fold`, `fshift`, `ott`. Prism `mode`=sync (0.6) with `amt` swept by an LFO. **Missing:** a vibrato at audio-ish rates (20 Hz) on a lead's pitch that the pitch guard accepts as intentional. Today `redesign::pitch_altering` refuses it unless the request names vibrato.
* **Future bass chord stabs.**
  * Detuned supersaw or layered synth, with a pitch envelope or LFO so the chords bend and swell into place. Use maj7 and m7 chords. [Loopmasters future bass drop](https://www.loopmasters.com/articles/4372-How-To-Make-A-Future-Bass-Drop-A-Future-Bass-Production-Tutorial), [feelyoursound](https://feelyoursound.com/articles/future-bass-tutorial/)
  * PML's Serum version: saw with 5 unison voices and low detune, low-pass with ENV2 (attack ≈685 ms, 30%) on cutoff, LFO at 1/16 on cutoff, reverb at 10%. [Production Music Live](https://www.productionmusiclive.com/blogs/news/how-to-make-a-future-bass-synth-in-serum-beginners)
  * Gating and volume shaping (LFO Tool) instead of compression. [sleepfreaks LFO Tool](https://sleepfreaks-dtm.com/en/softsynth/xfer-lfo-tool)
  **DAW (now):** `Prism_Radio_Future_Bass_Chord`, an `x l1amp` gate (LFO to amp), and `Ducker`. **Missing:**
  * **Per-note pitch bend / scoop in the note model.** DEV_NOTES: "the note model has none". The scoop into a chord (about -1 to -2 semitones up to the pitch over 1/16-1/8) needs a per-note bend or a per-note pitch-envelope trigger.
  * **A tempo-synced, drawable volume-shaper effect** (LFO-Tool-like) usable on any track.
* **Plucks.** Fast filter envelope (fast attack, short decay) on cutoff, with unison. [PML chord stab](https://www.productionmusiclive.com/blogs/news/1-2-5-how-to-make-a-chord-stab-in-serum-sound-design-tutorial)
  **DAW (now):** Prism `fenv` > 0.5, `flt a`≈0, `flt d` 0.25-0.4, `flt s` 0. Presets `Prism_Radio_Pluck_Arp` / `Progressive_Pluck`.
* **Vocal-like leads.** Virtual Riot uses Auto-Tune with the formant unlocked and Throat (formant change) on vocals. He slices vocals and pitches each slice (Auto-Tune Slice). [Antares](https://www.antarestech.com/blog/virtual-riot-interview)
  **DAW (now):** Growl `talk` / `vow` / `formant`, `Vocoder` with built-in vowels, Vocal Chops (`chops.rs`) with tuning, `Vocal Halo`.
* **Layering and stereo.** Narrow the risers to mono during the build and open them on the drop. [FaderPro](https://blog.faderpro.com/techniques/3-tips-for-better-edm-drops/)
  Pan the layers within the sound and add a light chorus. [MusicRadar pads](https://musicradar.com/tuition/tech/6-ways-to-personalise-your-pad-sound-618062)
  **DAW (now):** a `width` / `s width` lane, and an `Imager` `width` lane.

---

## 3. Pads

* **Starting point.** Two detuned saw or wavetable oscillators, slow amp envelope, low-pass for warmth, wide reverb. [Violet Recording](https://violetrecording.com/how-to-make-a-pad-sound/)
* **Evolving pads.** Layers plus heavy modulation, for example an LFO or envelope (about 9 s) on the reverb wet amount. [Syntorial evolving pad](https://www.syntorial.com/tutorials/synth-quickie-evolving-pad/)
* **Modulating the modulation.** Modulate LFO speed with a slower LFO, and leave the LFOs unsynced and free-running across notes. [MusicRadar](https://musicradar.com/tuition/tech/6-ways-to-personalise-your-pad-sound-618062)
* **Rhythmic pads.** A gate keyed by the drums, volume automation or tremolo. [Ableton: Pad It Out](https://www.ableton.com/en/blog/pad-it-out-10-ways-make-distinctive-pad-sounds/)
* **Virtual Riot's pad.** A granular pad whose grains randomly jump ±1 octave, quantised to stay in key. [Arturia](https://www.arturia.com/stories/virtual-riot)
* **Keeping pads out of the low end.** High-pass the pad, about 150-250 Hz in a dense drop, so the bass owns the lows. No single source gave a number. [inference] The general rule appears in the mono-low-end sources above.
* **DAW (now):**
  * `Prism_Radio_Wide_Pad` (`amp a` 0.35, `rv mix` 0.5, `rv size` 0.85, `width` 0.85).
  * MSEG / `l2 rate` free-running, matrix `x l1cut`.
  * `Ducker` for the pump.
  * `Vox Filter` `hp` or `EQ` `low` for the high-pass.
  * Hypergrowl `freeze` / grains (`gmix`, `gpitch`, `grand`) for granular pads.
  * The space profile already caps pad reverb per genre.
  **Missing:**
  * **LFO-to-LFO-rate in Prism** (needs `l1 rate` as a matrix destination).
  * **A matrix destination for reverb/delay wet**, so the reverb can breathe.
  * **A generic high-pass filter effect with a Hz readout.** `Vox Filter` works but is vocal-named.

---

## 4. Signature artists

| Artist | What is distinctive | Tools / method (sourced) | DAW mapping |
|---|---|---|---|
| **Virtual Riot** | Hyper-designed growls, colour-bass chords, screamers, eclectic genre switching, dynamic drops | Serum is his main synth, plus Pigments, Hive, Nexus and hardware. Long recorded sessions, chopped and turned into wavetables. Master volume dips in the build and comes back a few dB on the drop (after Knife Party / Pendulum). Vocals sliced and formant-shifted. [Antares](https://www.antarestech.com/blog/virtual-riot-interview) Saw → BP 1 kHz → OTT x3 → Corpus/freq shift → Erosion. "Hyper chorus" (20+ choruses with one macro on rate). Randomise and keep the gems. A-B-A-C phrasing (call, response, call, twist). Duck-all sidechain rack. Clean sine sub under the mid bass. [Slam Academy](https://slamacademy.com/blog/virtual-riot-masterclass) One curve on many targets. Formant-ready table, BP and multiband dynamics. [Arturia](https://www.arturia.com/stories/virtual-riot) Time-boxed looping workflow. [SlamCast](https://slamacademy.com/blog/virtual-riot-interview-slamcast) | Growl covers most of the growl chain (bp, `ott`, `fshift`, `comb`, `crush`, matrix). **Missing:** hyper-chorus (stack N chorus instances; `Chorus` has only `rate`/`depth`/`mix`), the master-volume drop dip as a song-build move, and resample-to-wavetable. |
| **Skrillex** | Talking FM growls, vocal-chop leads, hard edits | FM8 chosen because Noisia used it; FM is "elemental". [MusicRadar](https://www.musicradar.com/news/classic-interview-skrillex) Vowel modulation + resampling [community]. [Image-Line](https://forum.image-line.com/viewtopic.php?p=586340) | Growl `b fm` + talk + chops. Missing: multi-operator FM. |
| **Noisia** (neuro) | Precise, mid-range-heavy, resampled basses | Multiband distortion (Trash Clip Control) that keeps the stereo image; small audio fragments; FM8 for Reptilians bass. [iZotope](https://www.izotope.com/en/learn/noisia), [MusicRadar](https://www.musicradar.com/news/tech/interview-noisia-on-beats-basslines-software-and-more-513071), [Future Music via PressReader](https://www.pressreader.com/australia/future-music-9629/20160630/282024736574213) | Growl `mb drv`/`mb xo`, `Split Drive`. |
| **Subtronics** (riddim) | Wonky, sound-switching riddim | A new bass for every song, in Serum. [EDM.com](https://edm.com/interviews/subtronics-on-bass-music) Riddim method (sample chop, off-beat kick, switching) from a "like Subtronics" guide. [EDMProd](https://www.edmprod.com/how-to-make-riddim/) | Riddim skin; missing per-hit patch switching. |
| **Zomboy** | Aggressive dubstep / electro growls | Favours AIR, Nexus, Minimal Audio Rift, iZotope Trash. [SoundCloud Sound Advice](https://soundcloud.com/stories/post/sound-advice-zomboy) | Rift-style distortion ≈ Growl `fold`/`asym`/`shaper` + `mb drv`. |
| **Chime / Ace Aura / Au5** (colour bass) | Bass that carries the chords | Vocoding, chord-impulse convolution, Pitchmap, Morph. [Chime FAQ](https://chimetunes.net/faq), [Genre Explorer](https://genreexplorer.futureproofmusicschool.com/genre/colour-bass) Au5 is linked with an "inharmonic chorus-like" technique [community, a product listing](https://dawnofapples.gumroad.com/l/reshifter). | `Vocoder` (aux modulator) and Rainbow Hypergrowl (the README already names the Au5 HyperGrowl family). Missing: pitch-map. |
| **Porter Robinson** | Emotional synth-pop EDM, GM / game sounds | FL Studio. Most basses in Sytrus / 3xOsc, using the piano-roll slide notes. [Equipboard (secondary)](https://equipboard.com/porter-robinson) Worlds draws on GM / PlayStation-era sounds and Vocaloids. [Wikipedia: Worlds](https://en.wikipedia.org/wiki/Worlds_(Porter_Robinson_album)) | GM patches and Chip exist. **Missing:** slide notes (per-note glide/bend in the note model). |
| **Madeon** | Bright, chopped, funk-pop EDM | Patches start from basic subtractive designs; most of the sound comes from processing. [Gearspace (quoting his AMA)](https://gearspace.com/threads/synth-processing.910116/) He makes sounds and recombines them iteratively; he was a fan of Diva at the time. [Brooklyn Bowl Q&A](https://www.brooklynbowl.com/blog/detail/qa-madeon-discusses-his-sound-collaborations-and-bringing-his-live-show-to-las-vegas-for-the-first-time) | Prism (`fmodel` ladder, `warm`) + effects. |
| **Mr. Bill** | Glitch, micro-edits, resampling | Glitch in Ableton; chain selectors and dummy clips; a course with resampling and vocal-glitch lessons. [Ableton blog](https://ableton.com/en/blog/mr-bill-making-glitch-ableton-live), [BassGorilla course](https://bassgorilla.com/course/sound-design-and-arrangement-with-mr-bill/) | `beat_repeat`, chops. **Missing:** a stutter/glitch effect (buffer repeat, reverse and tape-stop on a lane). |
| **Seven Lions / Illenium / Said the Sky** (melodic dubstep) | Trance melody + dubstep drums/bass; cascading chords under vocals | Seven Lions on combining trance melody with dubstep drums and bass. [Live for Live Music](https://liveforlivemusic.com/features/live-from-ultra-seven-lions-talks-heavy-metal-owsla-and-future/) "Rush Over Me" described as layered cascading chords. [EDM Identity](https://edmidentity.com/?p=25108) Concrete patch methods: none found. | Supersaw + pad + growl drop. [inference] |
| **Excision, Kill The Noise, Flux Pavilion, Koan Sound, MitiS, Slushii, Marshmello** | Heavy festival dubstep (Excision), electro-dubstep (KTN, Flux), foley-rich neuro-funk (Koan), melodic future bass (MitiS, Slushii, Marshmello) | **No primary sound-design sources found** in this pass. Excision's site only speaks of "razor-sharp sound design". [excision.ca](https://excision.ca/about/) Anything said about their methods would be guesswork, so the recipes list them only under "inspired_by" as genre styles. [inference] | — |

---

## 5. Arrangement and mix

* **Build-ups**
  * **Snare roll.** Double the rate every 2-4 bars (1/4 → 1/8 → 1/16), with velocity rising each step. Watch for clipping. [routenote](https://create.routenote.com/blog/how-to-create-impactful-edm-drops-5-top-tips/), [W.A. Production](https://blog.waproduction.com/crafting-the-perfect-edm-build-up-techniques-and-tips)
    **DAW (now):** `songgen::build_roll`, the arrangement agent's `build`.
  * **Noise sweep.** White noise into a band-pass with cutoff and resonance automated; bounce it for reuse. [FaderPro](https://blog.faderpro.com/techniques/3-tips-for-better-edm-drops/)
    **DAW (now):** Prism `noise`/`noise c` + `ftype`=bp + a `cut` lane.
  * **Pitch riser.** A triangle synth with a 50 ms attack and 1000 ms release. Envelope 2 raises the pitch over the build length; an LFO on pitch speeds up as envelope 2 also drives the LFO rate. [FaderPro](https://blog.faderpro.com/techniques/3-tips-for-better-edm-drops/)
    **DAW (now):** Prism MSEG → `x m1pit`, with `l1 rate` automated. The riser track uses `riser_notes`. **Missing:** the Growl skin's "sawtooth bend" works only inside Growl. A generic "pitch riser" lane would follow the build length.
  * **Narrow then wide.** Group the risers, narrow them to mono through the build, open them at the drop. Automate delay and reverb feedback and wet on the group. [FaderPro](https://blog.faderpro.com/techniques/3-tips-for-better-edm-drops/)
    **DAW (now):** `Imager` `width` lane. **Missing:** an automatic version of this in the song build.
  * **Riddim build.** A clap on every beat, an Amen break faded in, a kick build, a choir pitched up, reverse sweeps, and a short silence before the drop. Bitcrush the lead as it fades. [EDMProd](https://www.edmprod.com/how-to-make-riddim/)
    **DAW (now):** `cut_gap`, the chops build, `breaks`.
* **The first hit of the drop**
  * Crash + kick + sub on beat 1. [inference] The songgen already does this.
  * Virtual Riot's master-volume trick: the master dips during the build and comes back a few dB at the drop. [Antares](https://www.antarestech.com/blog/virtual-riot-interview)
    **Missing:** a master `vol` dip lane in `songgen` builds (for example -2 to -3 dB through the build, back to 0 on the downbeat).
  * The silence gap: leave a gap, or split the riser and resume it on the drop. [FaderPro](https://blog.faderpro.com/techniques/3-tips-for-better-edm-drops/)
    **DAW (now):** `gap_after`.
* **Call and response.** A-B-A-C over the drop: call, answer, call, twist. [Slam Academy](https://slamacademy.com/blog/virtual-riot-masterclass)
  **DAW (now):** the medley `answer` smarts. **Missing:** a two-bass call-and-response writer, where bass A plays bars 1 and 3, bass B answers in 2, and 4 is the twist with a new patch.
* **Loudness**
  * Bass and dubstep masters measured at **-4 to -6 LUFS**, true peak about 0 dBTP. Forum guidance says -5.5 to -6.5 LUFS. Spotify normalises to -14 LUFS. [KVR thread](https://www.kvraudio.com/forum/viewtopic.php?p=8979058), [soundcamps (Spotify LUFS)](https://soundcamps.com/fr/blog/spotify-lufs/)
  * One mastering sample came in at -8.2 LUFS / -1 dBTP. [mixandmaster](https://mixandmaster.carrd.co/)
  * **DAW (now):** `mixai::lufs` measures BS.1770. The default `Style.loudness` is -14. **Missing:** genre loudness presets (dubstep / riddim about -6 to -8 LUFS for a club master, -14 for streaming), and a true-peak limiter target. [inference on the exact presets]

---

## 6. What to add next (prioritised)

1. **Per-note pitch gestures in the note model**: scoop, slide or glide-to and fall, with the pitch guard allowing them when written on purpose. This unlocks future-bass chord scoops, Porter-style slide basses, 808 glides and screech dives. **Done** (2026-10-28): `Note::bend` / `press` / `timbre` curves, the piano roll Pitch / Pressure / Timbre lanes, recipes / AI Song / Project Agent writing them on purpose (DEV_NOTES, Per-note expression).
2. **Riddim sound switching**: a per-note or per-bar "patch slot" lane on Growl (2-4 stored patches with a crossfade or instant swap), and a call-and-response bass writer (A-B-A-C) that uses it.
3. **Colour bass**: a pitch-map / spectral-resonator effect that tunes any audio to `chops::chord_at`. In the short term, a "colour bass" template that wires `Vocoder` (carrier: Prism chord, modulator: Growl aux) and Growl `stack`=min/maj.
4. **Resample-to-wavetable**: bounce a selection, then a Growl / Prism `table` slot. Add bounce-to-Sampler in one click (the Virtual Riot / Noisia workflow).
5. **Triplet and dotted divisions** in Growl `LANE_LEN` (it has none) and Prism `SYNC_DIV` (it has 1/4T and 1/8T, but no 1/16T or dotted values). These are for wobbles at 1/8T and 1/16T, and for the dotted-eighth delay.
6. **Build-craft gaps in `songgen`**: a master volume dip through the build (+ a few dB return on the drop), riser-group width narrowing (`Imager` lane), and a reverb/delay wet swell on the riser group.
7. **Genre loudness presets and a true-peak limiter** on the master in AI Mix & Master (dubstep -6 to -8 LUFS for a club master).
8. **Effects**: an OTT `stages` (x1-x3) option, key-tracking for the `Comb` effect, a parametric EQ (bells with frequency/Q, and an M/S side low-cut at 120 Hz), a tempo-synced volume shaper (LFO-Tool style), a "hyper chorus" (N stacked chorus voices with one rate macro), and a glitch / stutter effect.
9. **Synthesis depth**: a 3-4-operator FM block for Growl (FM8-style growls), more than 7 unison voices in Prism, and a polyphonic Growl mode (up to 4 voices).
10. **Modulation**: Prism `l1 rate` / `l2 rate` and reverb / delay wet as matrix destinations; a Growl lane on reverb send.
11. **Helpers**: sub-follows-bass (a sine sub track from the bass roots with a matching envelope), a "duck everything except drums" bus macro, and a riddim drum pattern with the off-beat "whack" kick.
