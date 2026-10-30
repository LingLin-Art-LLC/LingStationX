# Ling Master and the master chain

Ling Master is a multiband mastering maximizer for the end of the master chain. It turns a mix into a finished, loud master that stays under a set true-peak ceiling. This page also covers the **master chain**: the ordered list of effects on the master channel.

Engine: `ling/crates/ling-daw/src/dsp/master.rs` · AI Mix & Master: `api/mix_api.rs` · window: `ling/fxpanel.ling` (`lm_*`) · mixer: `ling/mixer.ling` (`mixer_master`).

## The master chain

The **Master** block at the bottom of the Mixer lists every effect on the master, in the order the sound goes through them.

- **+ Add FX** opens the effect list for the master. Every effect can go on the master, including Ling Warp and Ling Master.
- **Row buttons:** hover a row to show its buttons.
  - **↑ ↓** move the effect up or down the chain.
  - **x** removes the effect. Ctrl+Z undoes the removal.
  - **Byp** bypasses the effect.
- **dry/wet:** the slider on each row blends the effect with its input.
- **Opening an effect:** double-click a row to open its window. The window header says *on master*.
- **Automation:** right-click any knob in the effect's window, or a row's dry/wet slider, and choose **Automate (create lane)** or **Program shape**. Moving a knob while automation recording is on writes points too. Master lanes are named `fx<index>.<parameter>`, the same as on tracks.
- **Comp** turns the master glue compressor (the first Compressor in the chain) on and off.
- **Limiter** is the engine's safety limiter. It sits after the whole chain and the master level, and catches overs. When Ling Master or a Limiter is in the chain, the safety limiter has nothing left to do.
- **Saving:** the chain, its order, every bypass, every dry/wet setting, every parameter and every drawn curve (such as Ling Warp's) is saved with the project. Undo works the same as on tracks.

When the chain is longer than the space in the Master block, the block grows to up to half the mixer's height and then scrolls.

## Ling Master's signal path

1. **input:** gain into the chain, from -12 to +12 dB.
2. **Bands:** the signal is split into three or four bands by Linkwitz-Riley crossovers. The bands are phase-compensated, so they add back up flat. Each band has these controls:
   - **thresh:** above the threshold, **ratio** (1:1 to 10:1) pulls the level down. Below it, **up** (upward compression) lifts quiet detail by up to 12 dB. Nothing under -60 dBFS is lifted, so the noise floor doesn't pump.
   - **gain:** -12 to +12 dB after the band's compressor.
   - **width:** the band's stereo width, from 0 (mono) through 100% (unchanged) to 200%.
   - **solo:** hear only the soloed bands, which helps when you set the crossovers.
   - **attack** and **release** apply to all bands. The lows react a little slower and the highs a little faster.

   With every band neutral, the crossovers are switched out completely. A band you change is crossfaded in over 20 ms, so the change doesn't click.
3. **mono below:** puts everything below a frequency (20-300 Hz) in mono, for club-safe lows. The mid channel gets the same all-pass as the side, so nothing goes out of phase. It's off at the left end of the knob.
4. **sat:** warm tanh saturation. Small signals pass at unity gain; only the peaks are rounded.
5. **clip:** drive of 0 to +9 dB into a soft clipper at full scale. It adds loudness from the transients before the limiter.
6. **Limiter:** the look-ahead true-peak brickwall limiter. This is the same limiter as the Limiter effect.
   - **push:** 0 to +24 dB of drive into the limiter.
   - **ceiling:** -6 to 0 dBTP, -1 by default. The ceiling is never passed: the gain is set from the true peak between samples, and a final sample clamp catches anything left over.
   - **lim rel:** the release, from 10 ms to 1 s.
   - **look:** the look-ahead, from 0.5 to 5 ms.
7. **output:** trim of -12 to 0 dB after the limiter. It never goes above 0 dB, so the ceiling holds.

**Latency:** the limiter's look-ahead plus 6 samples, about 2 ms at the default setting. The engine has no latency compensation, so Ling Master keeps its latency low and shows it under the band display.

## Meters

The top-left display shows the frequency range from 20 Hz to 20 kHz with the crossovers marked.

- **Bands:**
  - The hatched area in each band is the band's level.
  - The bar from the middle line is what the band's compressor is doing: red going down is compression, and green going up is upward lift. The figure in dB is shown under each band.
  - A soloed band is outlined.
- **Under the bands:** the crossover frequencies and the latency.
- **Right-hand meters:** these read after the whole chain.
  - The limiter's gain reduction.
  - Loudness, short-term (3 s) and integrated (since the last reset), in LUFS.
  - The true peak out, in dBTP. It turns red if it's above the ceiling.
- **reset** starts the integrated loudness and the peak hold again.

## Presets

| Preset | What it is |
|---|---|
| Clean Ceiling -1 dBTP | Only the true-peak limiter at -1 dBTP. This is the default, and it's transparent until you add **push**. |
| Streaming Polish (-14 LUFS) | +4 dB push, light 2:1 glue on all bands, slower release. A starting point for a -14 LUFS streaming master. |
| Club Loud | +9 dB push, soft clip, a little saturation, 3:1 bands, a little upward lift on the highs, mono below 120 Hz, fast release. |
| Gentle Glue | +2 dB push, 1.7:1 on all bands, slower attack and release. |
| Lo-Fi Warmth | Three bands, saturation, top band -4 dB and narrower, lows +1.5 dB, mono below 150 Hz. |
| Bass Music Slam | +12 dB push, hard soft-clip, 4.6:1 on the lows, mono below 150 Hz: dense dubstep and riddim masters. |
| Wide Air | High bands widened, an upward lift and +1 dB on the top band, mono below 100 Hz. |
| Upward Detail | Upward compression on every band with light downward glue: brings out quiet detail. |
| Broadcast Safe -2 dBTP | -2 dBTP ceiling, 2.8:1 bands, slow release. |
| Vocal Forward | Mid bands +1.5 to +2 dB, lows held at 3.7:1. |
| Spoken Word | Three bands, mono below 200 Hz, firm compression with upward lift: podcasts and voice-over. |
| Mono-Safe Club | Mono below 140 Hz, a mono low band and a narrower low-mid, soft clip, +7 dB push. |

A preset sets the character of the master, but it can't know how loud your mix is. To reach an exact loudness, watch **integ** while the song plays and adjust **push**, or let AI Mix & Master set it (see below).

## Ling Master in AI Song, Medley and Mix & Master

The mix and master step of **AI Song**, **Medley** and **Mix & Master** sets the master's loudness through one limiter only:

- If the master has a Ling Master that's on, AI Mix & Master drives it. It sets **push**, **ceiling** and **lim rel**, and sets **output** to 0 dB. Your bands, clipper and saturation stay as you set them, and the loudness model measures the master through them.
- If the master has only a Limiter (as projects made before Ling Master do), the Limiter is used as before.
- If the master has neither, a **Ling Master** is added at the end of the chain. Its defaults are the plain true-peak limiter, so the result is the same as before.
- Any other Limiter or Ling Master on the master is bypassed, so the master is never limited twice.

## Tips

- Put Ling Master **last** in the master chain. Anything after it can push past the ceiling.
- Start from **Clean Ceiling**, raise **push** until **integ** reads your target, then shape the sound with the bands. When you raise compression, lower push a little.
- Solo a band to place its crossover by ear. Turn the solo off again before you render.
- For streaming, aim for about -14 LUFS integrated with the ceiling at -1 dBTP. For club masters, aim for -6 to -8 LUFS. For broadcast, use -23 LUFS at -2 dBTP.
