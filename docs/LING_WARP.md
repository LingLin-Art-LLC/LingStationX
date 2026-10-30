# Ling Warp

Ling Warp is a tempo-synced time and volume shaper. It records what comes in and plays it back with a read head that moves through each cycle (a beat, half a bar, a bar or two bars) along a **time shape**, while a **gate shape** rides the volume. With it you can play a part at half speed, stop it like a tape, play it backwards, stutter it, scratch it, swing it, or pump it like a sidechain. Everything follows the song's tempo, and a render sounds the same as playback.

Ling Warp works on a track or on the master.

Engine: `ling/crates/ling-daw/src/dsp/warp.rs` · window: `ling/fxpanel.ling` (`lw_*`) · no new builtins (it uses `daw_fx_*`).

## Quick start

1. In the Mixer, click **+ Add FX** on a track (or on the master) and choose **Ling Warp**. Double-click the effect's row to open its window.
2. Press play. Slot 1 is **half speed**: each bar plays the first half of the bar at half speed, and the next bar starts in time again.
3. Click the numbers **1-8** above the pattern to switch slots while the song plays. The default bank holds tape stop, reverse beats, a roll build, scratch, triplet feel, a sidechain pump and a trance gate.
4. Choose a preset with **< >** in the header. Each preset sets up slot 1 and leaves the other slots as they are.
5. To make the switches part of the song, right-click a slot number and choose **Automate (create lane)**, or **Program shape** for a ready-made pattern. The lane's value picks the slot: 0-12% is slot 1, 12-25% is slot 2, and so on up to slot 8.

## Reading the pattern

The pattern display shows the slot that's playing.

- **Upper curve (time):** shows where the read head is through the cycle.
  - The dotted diagonal is straight playback.
  - A flatter line plays slower: half speed or a tape stop.
  - A falling line plays backwards.
  - A saw-tooth repeats a slice, as in a stutter or a beat repeat.
  - A line below the middle reads from the cycle before, which is lookback.
  - The head can never read ahead of the input, so a point drawn above the diagonal is held on the diagonal.
- **Lower curve (gate):** shows the volume through the cycle.
- The white line is the playhead.
- A purple area shows a fill from the variations mode.
- The line above the pattern shows the cycle length and the head's speed. For example, 0.50x is half speed and 0.00x is a stopped tape.

**Drawing your own shape:** drag on either curve. The slot switches to *drawn*, starting from a copy of the shape it had, so you can edit a factory shape instead of starting from nothing. Drawn curves are saved with the project, eight slots each with a time curve and a gate curve.

## Controls

The **slot** section shows the controls of the slot that's playing:

| Control | What it does |
|---|---|
| time | The time shape (24 built-in shapes, plus drawn). |
| gate | The gate shape (16 built-in shapes, plus drawn). |
| len | The cycle length: beat, half (half a bar), bar or 2 bars. |
| filter | A filter on the warped sound: off, LP, HP or BP. Changing the type or cutoff glides, so it never clicks. |
| cut | The cutoff of the slot's filter. |
| res | The resonance of the slot filters. This setting is shared by all slots. |

The other controls apply to every slot:

| Control | What it does |
|---|---|
| warp | Morphs from straight playback (0) to the whole time shape (100%). Automate it to bring an effect in gradually. |
| depth | How far the gate cuts the volume. |
| swing | Delays every second 16th. The head jumps instead of slowing down, so the pitch doesn't bend. 50% is straight and 75% is a hard shuffle. |
| human | Humanise: each gate step drifts a little early or late and plays a little softer, like a hand on a fader. |
| vary | Variations: fills at phrase ends. See [Variations](#variations). |
| seed | Picks another set of fills and drifts. |
| switch | When a slot change takes effect: instant, next beat or next cycle. |
| xfade | The crossfade on every jump of the read head, from 1 to 20 ms. |
| mix | Dry/wet. |

## No clicks

Every jump of the read head is crossfaded between two heads with an equal-power fade. This covers a stutter restarting, a slot switch, the cycle wrapping, swing and fills. The gate and the filter are smoothed in the same way. When a head slows to a standstill, its sound fades out the way a stopped tape goes silent, so it never holds a DC value. Ling Warp adds no latency.

## Variations

With **vary** above 0, Ling Warp adds fills at phrase ends: 8th repeats, 1/32 rolls, beat repeats, a tape stop on the last beat, a reversed last beat, a half-speed second half or a roll build. A fill comes most often on the 4th cycle of four, sometimes on the 2nd, and rarely elsewhere. A fill only replaces the end of a cycle, so the downbeat always lands. The choices come from the cycle number and the **seed**, so every play and every render gives the same fills.

## Time shapes

| Shape | What it does |
|---|---|
| normal | Straight playback. Use it with a gate for pumps and chops. |
| half speed | The first half of the cycle played at half speed. |
| half-time end | Normal for the first half, then half speed. |
| slow-mo echo | The previous half cycle played at half speed. |
| catch-up 2x | The cycle before, played at double speed, catching up by the end. |
| tape stop | Slows to a stop over the cycle. |
| stop on 4 | A tape stop on the last quarter only. |
| tape start | Spins up from a standstill. |
| stop & start | Stops, then spins back up. |
| reverse | The previous cycle played backwards. |
| mirror half | The first half, then the same half backwards. |
| reverse beats | Each beat plays the beat before it backwards. |
| repeat half / repeat beat | The first half or the first quarter of the cycle, repeated. |
| stutter 8th / stutter 16th | The first 1/8 or 1/16 of the cycle, repeated. |
| roll build | Normal playback, then repeats that get shorter: 1/8, then 1/16, then 1/32. |
| scratch / scratch fast | Back-and-forth strokes on every beat, like a hand on a record. |
| triplet feel | Straight 8ths turned into a triplet shuffle. |
| swing 16ths | A built-in 60% 16th swing. |
| beat juggle | 8ths re-ordered: 1 2 1 4 5 3 7 6. |
| lookback half / lookback full | The audio from half a cycle or a whole cycle ago. Use mix below 100% for an echo. |
| drawn | Your own time curve. |

## Gate shapes

- **open:** the volume is unchanged.
- **Sidechain pumps:**
  - **pump beat**, **hard pump** and **soft pump** follow every quarter of the cycle.
  - **pump 8th** follows every 8th.
- **Gates:**
  - **gate 8th** and **gate 16th** chop the sound.
  - **trance** follows a classic 16-step pattern.
  - **offbeat** opens only on the off-beat 8ths.
  - **triplet gate** follows a two-on, one-off triplet pattern.
  - **dotted gate** repeats every 3/16.
- **Fades:** **fade in**, **fade out** and **swell**.
- **end cut:** silences the last 8th of the cycle, a drop-out before the downbeat.
- **stutter gate:** chops the second half of the cycle in 16ths, then in 32nds.
- **drawn:** your own gate curve.

## Presets

| Preset | Slot 1 |
|---|---|
| Half-Time Groove | Half speed. This is the default. |
| Half-Time Drop | Normal, then half speed for the second half. |
| Slow-Mo Echo | The last half bar at half speed through a low-pass, 70% wet. |
| Double Catch-Up | Double-speed lookback, half-bar cycle. |
| Tape Brake | Tape stop over the bar. |
| Brake on the Four | Tape stop on the last beat. |
| Spin-Up | Tape start, half-bar cycle. |
| Stop and Go | Stop and start over two bars. |
| Full Reverse | The bar before, played backwards. |
| Mirror Half | Half a bar forward, then backwards. |
| Backspin Beats | Every beat reversed. |
| Repeat Half Bar | Half-bar repeat. |
| Beat Repeat | Beat repeat. |
| Stutter Eighths | 1/8 stutter. |
| Stutter Sixteenths | 1/16 stutter with a light 16th gate. |
| Roll Builder | A roll build over two bars. |
| Baby Scratch | Scratch. |
| Chirp Scratch | Fast scratch through a high-pass. |
| Triplet Shuffle | Triplet feel. |
| Swung Sixteenths | 16th swing. |
| Beat Juggle | Re-ordered 8ths. |
| Lookback Half Bar | Half-bar lookback, 60% wet. |
| Bar Echo | One-bar lookback through a band-pass, 45% wet. |
| Sidechain Pump | Pump on every beat. |
| Hard Pump | A deeper, longer pump. |
| Breathing Pump | A soft pump. |
| Eighth Pump | Pump on every 8th. |
| Trance Gate | The 16-step trance gate. |
| Offbeat Chop | Off-beat 8ths only. |
| Triplet Gate | Triplet gate. |
| Dotted Gate | Dotted-8th gate. |
| Phrase Fills | Straight playback with variations at 75%: fills at phrase ends. |
| Swing and Hands | 8th gate with 62% swing and humanise. |
| Underwater Half-Time | Half speed through a resonant low-pass. |

## Tips

- **Build-ups:** automate **warp** from 0 to 100% over the last bars of a build with slot 4 (roll build), then switch to slot 1 on the drop.
- **Drops:** put Ling Warp on the master with **switch** set to *next cycle*, and automate **slot** to switch between straight playback and tape stops.
- **Pumps:** use *normal* with a pump gate and set **depth** to 60-80% for a gentle sidechain feel without a sidechain route.
