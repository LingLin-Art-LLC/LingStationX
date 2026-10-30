# Ling Slicer

Ling Slicer cuts any recording into slices and lays them across the keyboard: one slice per key, counting up from the root key (C3 by default). You can play the slices, rearrange them in the piano roll, and let the Slicer tune each pitched slice to the song's key or chords, following chord changes and key changes note by note.

Engine: `ling/crates/ling-daw/src/dsp/slicer.rs` · builtins: `api/slicer_api.rs` (`daw_slc_*`) · panel: `ling/slicer.ling`

## Quick start

1. Add a track and choose **Ling Slicer (chop a sample)** in the plugin chooser. You can also right-click a clip and choose **Slice into Ling Slicer** (see below).
2. Pick a kit in the preset chooser (for example "Trap Yo Roll" or "Amen-ish Break 170"). To use your own audio, click **load file** or drop a file from the Browser onto the waveform.
3. Click a slice in the waveform to hear it. Slice 1 is on the root key, slice 2 on the key above, and so on.
4. Press **To Piano Roll**. The track gets a MIDI clip at the playhead's bar that replays the file in its original order and timing at the song's tempo. Move, delete or copy the notes to rearrange the chops.
5. **Shuffle** writes the same rhythm with the slices dealt again. **Stutter** adds 1/16 and 1/32 rolls and repeats, which work well for fills and build-ups.

## Your own samples

You can chop any file of your own the same way as the factory kits.

- **load file** opens wav, mp3, ogg, flac and aif/aiff. WavPack and other formats are read through ffmpeg when it's installed. Mono or stereo files at any sample rate work; the Slicer resamples on playback.
- **Drag and drop:** drag a file from the Browser in the sidebar and drop it on the Slicer's waveform.
- **Slice this clip:** right-click a clip in the Arranger and choose one of these:
  - **Slice into Ling Slicer** makes a new Slicer track with the clip's audio and a MIDI clip that replays it at the same place, so the slices double the clip. Mute the original track to hear only the slices.
  - **Slice into Ling Slicer (replace clip)** does the same and removes the original clip.

  For an audio clip, the Slicer uses that clip's part of the file, with the clip's gain. For a MIDI clip (a synth part, a drum pattern or a bounced vocal), the clip is first rendered alone through its track's instrument and effects. Either way, the audio is written to the project's `audio/` folder.
- **Recordings and bounces:** a recorded take or a rendered track is an audio clip, so use *Slice this clip* on it, or **load file** on the rendered WAV.
- **Saving:** the project stores the file's path the same way as for the Sampler. When you save, the file is copied into `<project>/samples/`, so the project still works if you move it. The project also keeps the slices, every per-slice setting, the tuning plan and the harmony.
- **Missing files:** if a file has gone missing when you open a project, the slices and settings stay, the track plays silence, and the panel says which file is missing. Load the file again and the slices come back.

## Slicing modes

| Mode | How the file is cut | Use it for |
|---|---|---|
| transients | Spectral-flux onsets: the rise of the log spectrum from one 21 ms frame to the next (or of the frame's level, so a pure tone starting counts too), above a moving median. **sens** finds softer hits as you raise it, and **gap** sets the shortest allowed slice. With **attack** on, each slice starts at the real attack (the steepest rise within 10 ms). With it off, a slice starts at the zero crossing just before the attack. | Drum loops, one-shots in a row, shouts |
| beats | A 1/4, 1/8 or 1/16 grid at the file's tempo, anchored on its first hit. The tempo is read from the file name ("break_170bpm.wav"), or measured if the name has none. | Loops you want to rearrange on the grid |
| syllables | The vocal-chop detector's syllables, the same one Make Medley uses. | Vocals, spoken phrases, shouts word by word |
| equal | **count** equal slices. | Pads, textures, granular-style chopping |
| manual | Your own markers. | Anything you want to place by hand |

Editing markers on the waveform switches the mode to *manual*:

- Double-click to add a marker.
- Drag a marker to move it.
- Right-click a marker, or use **delete marker**, to remove it.

**reslice** cuts the file again by the current mode, which replaces your manual markers.

## Per-slice and global settings

**Selected slice:**

- **gain**, **pan**
- **semi** / **cent** — pitch on top of the auto-tune
- **trim<** / **trim>** — cut off a share of the slice's start or end
- **fadein** / **fadeout**
- **reverse**
- **gate** — on: the slice stops when you let go of the key. Off: one-shot, it plays to its end.
- **loop** — loops the slice while the key is held.
- **choke** — a new slice in the same group cuts the one that is sounding. Every slice starts in group 1, so the Slicer is mono like a hi-hat. Set choke to *off* to let slices overlap.
- **all slices** — copies this slice's choke, gate and loop settings to every slice.

**Sound (whole instrument):**

- **atk**, **rel**
- **cut** / **res** — a low-pass filter
- **vel** — the velocity curve: fixed, linear or steep
- **lvl**
- **stretch to tempo** — time-stretches the whole file (WSOLA) from its own tempo to the song's. Loops stay locked to the song at any tempo, and To Piano Roll then writes the notes on the song's grid.

## Auto-tune

Each slice's pitch is measured once, with YIN over the steady middle of the voiced part, and gets a confidence. The panel shows it under each marker and as "sings E4 +12c" for the selected slice. Slices with no steady pitch (drums, noise, breaths, the "s" and "t" sounds of speech) are marked "-" and are never tuned.

**tune** has three settings:

- **off** — every slice plays as recorded.
- **key** — each note on a pitched slice moves to the nearest scale tone of the key at the beat where the note starts.
- **chords** — each note moves to the nearest tone of the chord sounding at that beat. Where no chord sounds, it uses the key's scale.

**follow** chooses what the harmony is read from:

- **the whole song** — all instrument tracks except drums, other Slicers, audio tracks and muted tracks.
- **one MIDI track** — for example your chord track or bass line.

The harmony is read the same way the vocal-chops tuner reads it (`chops/tune.rs`):

- Key sections come from the notes, bar by bar, with short detours merged.
- At every point where a note starts or ends, the chord is taken from the held notes and the bass. A lone bass note is filled out to its diatonic triad.

Because tuning is evaluated per note at that note's beat, a slice played over C major lands on C, E or G, and the same slice played a bar later over G major lands on G, B or D. When the song changes key, notes after the change use the new key.

**Other auto-tune settings:**

- **amount** — 0 % plays as recorded, 100 % lands exactly on the target. Values in between move part of the way, which keeps some of the natural drift.
- **keep length** (on by default) — the DAW renders the tuned slices ahead of time with `stretch.rs` (WSOLA, then resampling), so a tuned slice keeps its length and its place in the groove. It does this when you press play, when a render starts, and whenever the project changes while the panel is open. Formants move with the pitch; this is not a formant-preserving shifter.

  These slices are played by resampling (varispeed, so they get shorter as they go up and longer as they go down) instead:
  - slices shorter than about 0.17 s (too short for WSOLA)
  - notes you play live on the keyboard
  - every slice, when keep length is off
- **show harmony** — prints the keys and chords the tuner is reading to the status bar.

The tuning is stored with the project, so offline renders and reopened projects sound the same as playback.

## Factory kits

Every kit points at a file in `samples/` (see `samples/README.md`). The panel shows each kit's description and a "how to use it" note.

| Kit | Slicing | Tune | Idea |
|---|---|---|---|
| Trap Yo Roll | syllables | off | Yo's on the 8th-note hats, roll the last two on 1/32s into the drop |
| Hype MC Shouts | syllables | off | "Put your hands the f*ck up!" on the last bar of a build (explicit) |
| Hype MC Clean | syllables | off | The radio-safe version |
| Festival MC | syllables | off | "Make some noise!": "noise" on beat 1 of the drop |
| Deep Ad-Libs | transients | chords 60 % | Answer the hook's last word on the "and" of 4 |
| Raspy Countdown | syllables | off | "Three, two, one!", one count per beat into the drop |
| Demon Hype | syllables | off | An octave-down "put your hands up" under a riddim drop |
| Amen-ish Break 170 | beats 1/16 | off | To Piano Roll, then Shuffle for jungle edits |
| Breakbeat 140 | transients | off | Stutter the snares into fills |
| Boom Bap 90 | beats 1/8 | off | Reverse slice 4 for a lo-fi turnaround |
| Vocal Phrase Chops | syllables | chords | Syllables as an off-beat melody that follows the chords |
| Sung Hook Chops | syllables | chords | The future-bass vocal chop |
| Chord Stabs | transients | off | Off-beat house stabs, or Shuffle for a new progression |
| FX Hits | equal (6) | off | Impact on the drop, sub drop under it, laser on the last 16th |

## Vocal chops on the Slicer

Vocal Chops (Create > Vocal Chops, the VOCAL CHOPS switch of New AI Song) and Make Medley now put their chops on Ling Slicer tracks instead of Sampler tracks. Each track is a chop kit: every syllable the arrangement plays is a slice, one per key from C2 up, so you can see the chops in the Slicer panel, play them from the keyboard, and move or copy the notes in the piano roll.

**How the kit is made** (engine: `chops/kit.rs`):

- **Slices:** a slice is a syllable's whole span in the recording. The note's length ends it: the slice is gated, with a 3 ms attack, a 60 ms release, a 3 ms fade in and a 25 ms fade out, as the Sampler's chops had.
- **Reverse:** a reverse swell into a drop is the same syllable with **reverse** on. The file is the recording alone, without reversed copies.
- **Stutters:** a short note (a 1/16 or 1/32 stutter) plays a copy of its slice in choke group 2, so each retrigger cuts the one before. Other slices have choke *off* and ring into each other.
- **Pitch:** tune is *chords* at 100 % (or *key*, or *off*, following the chops' tune option). For each note, the kit chooses the whole-semitone copy of the slice that the Slicer's auto-tune turns into the pitch the arrangement meant at that beat. Usually that is the syllable on the nearest chord tone. A harmony layer gets a copy a third or an octave up, and a riser gets a step on the way up. If you change the chords later, the chops follow them.
- **Unpitched slices:** an "s", a breath or a shout has no steady pitch. It plays as recorded, moved by the semitones and cents the Sampler used.
- **Keys:** the slices run in recording order, with each syllable's copies next to it. A kit has up to 92 keys. If an arrangement needs more variants than that, the rarest ones play the nearest variant of the same syllable.

**Your old projects:** Sampler "Vocal Chops" tracks still load and play as before. The option `slicer=0` (Vocal Chops) or `chopslicer=0` (Make Medley) still makes Sampler chops.

**Editing a kit:** the slices of a kit may overlap. Editing a slice's **start** or **end** moves only that slice. **add marker**, **move marker** and **delete marker** cut the file into a plain row of slices again, which breaks the chop notes.

**How the chops are chosen** (`chops.rs`):

- **Clean syllables:** each syllable gets a cleanness score from 0 to 1. A steady sung vowel scores high. A breath, a hiss or noise (unvoiced, with many zero crossings) scores almost nothing. A very short or very quiet syllable scores less, and a sustained one a little more. Breaths never go into the gated rhythm or the stutters, and a breathy word does not become the hook.
- **Hook and answers:** the hook word on the downbeat is the call, and it stays the same in every four-bar phrase so the hook is recognisable. The answer is the best other word of the hook line. In the second phrase it moves to the "and" of 3, with the line's next word when there is one, and the third-bar stutter lands a beat later. Verses alternate the hook with the answers.
- **Into a drop:** the last bar before a drop rolls a two-beat stutter twice as fast.
- **The genre:**
  - trap and hip hop roll their stutters in triplets, six to the beat;
  - dubstep, drum and bass, future bass, hyperpop and breakbeat stutter on 1/32s and chop harder;
  - house, techno and trance keep to 16ths;
  - pop chops less;
  - lo-fi, ballads, folk, jazz, ambient and film music use few, gentle chops.
- **Breaks and verses:** these stay sparse, with a few long chops.

### Production edits

On top of the chops, Vocal Chops, the VOCAL CHOPS switch of New AI Song and Make Medley add a few production edits: the sampler moves a producer puts on a vocal. The engine chooses them per section (`chops/edits.rs`). The **Edits** selector (Vocal Chops dialog, Make Medley, EDITS in New AI Song's side column) sets *auto* (the default), *light* (half as many) or *off*. The option string takes `edits=auto|light|more|off`, or a list such as `edits=swell,tapestop,throw` (only those, where they fit). The result says what was used: "edits: 2 reverse swells, 1 tape stop, 1 echo throw".

**Where they go:**

- **Into a drop:** a build that loops gets a **pitch riser**: a held vowel bends up an octave over its last 4 or 8 beats into the breath before the drop. A section without a build gets a **reverse swell** of the hook word that ends on the downbeat, often a **filter sweep** (the chops' low-pass opens over the last 16 beats), and every other drop an **air pocket**: half a beat of silence before it (a beat at a fast tempo). In a medley the air pocket stops every part, not only the chops.
- **Where the energy falls** (a drop into a break) or a medley changes song: a **tape stop** (the last 1 to 2 beats slow to a halt, the pitch and the speed falling together) or an **echo throw** (a delay opens on the last word and rings out). There are never two tape stops in a row.
- **The end of the song:** the last syllable is held and does a **pitch dive** down an octave (or gets a throw).
- **The choruses:** the first one is the reference and gets one subtle edit at most. Later ones get two or three, never the ones the chorus before had:
  - an **octave jump** (the call of the second phrase an octave up);
  - a **chipmunk double** (the calls doubled an octave up, quiet and high-passed; the pitch shift moves the formants with it);
  - a **decaying stutter** on a phrase's last beat (each repeat quieter and shorter, like an echo);
  - a **half-time** phrase (a bar played over two) or a **double-time** bar;
  - a **trance gate** (a held vowel retriggered on 16ths in a gate pattern);
  - a **sample flip** (syllables of other words re-sequenced into a new hook melody on the chord tones);
  - **ear candy** (one-shot blips, reversed or an octave up, at phrase ends where there is room, left and right in turn);
  - a **choke cut** (a bar where each hit rings until the next cuts it).
- **Breaks:** a **vocal pad** (a held vowel under the break, on the chord tones) or a trance gate, and **glides** (long chops sliding into the next) or a throw.
- **Verses:** one throw or one fill at most. **Builds:** only the riser.
- **Call and response** (Make Medley, two acapellas or more): where one acapella sings alone, another answers with its hook word between the lines, every other such section.

**The genre:** trance gates are for the club genres, never for trap. Half-time and chipmunk doubles are for trap and bass music, and glides and pads for lo-fi. The acoustic genres (ballad, folk, jazz, rock, film music) get only swells, sweeps, glides, pads, ear candy, dives and throws.

**The vocal:** a pad, a gate or a riser needs a clean sung vowel to hold, and a flip needs three clean words besides the hook. On a Sampler track (`slicer=0`) there are no loops or one-shots, so those edits are left out, and a reverse swell needs the bank's reversed copy.

**Tracks:** the risers, pads, gates, doubles and ear candy play on a third track, **Vocal Chops edits** (or **Chops edits** in a medley). It has a high-pass at about 380 Hz, a little Vox Reverb and a 15 ms attack. The sweeps are a *cutoff* lane on the chop tracks. The throws are a Delay at the end of the chop track's chain (or the acapella's), synced to a dotted eighth (club, bass, pop) or a quarter. Its *mix* lane is 0 except during a throw. Everything else is notes on the chop tracks, which you can edit:
- a tape stop or a dive is a pitch curve on its notes (the Slicer plays it varispeed);
- a held vowel is a looped slice (**loop** on);
- ear candy is a one-shot (**gate** off);
- a choke cut uses choke group 3.

## Tracker export (MOD / S3M / XM / IT / MPTM)

When you export a project with a Slicer track to a tracker format (File > Export Tracker / PDF...), the Slicer is not sampled through held notes like the synths are. Instead, every slice the clips play becomes its own sample, taken straight from the slice audio. Each sample has the slice's trims, fades, reverse, gain, the level, the attack and the low-pass filter baked in.

- **Keys:** the slices sit on their own keys (root + i) and play untransposed. In IT and MPTM they form one keymapped instrument; XM uses instruments of up to 16 samples each; MOD and S3M get one instrument per slice. The sample names are "Track slice 3".
- **Auto-tune:** each note's tuning shift is worked out at that note's beat, exactly as the DAW plays it. Every (slice, shift) pair the song uses becomes its own sample with the pitch baked in, using WSOLA with keep length on, as in the DAW. These samples sit on the keys above the slices and are named "Track slice 3 +140c". Chord changes and key changes come through to the cent. There is no rounding to semitones.
- **Gate, loop and choke:** gated and looped slices get a note-off (IT, XM) or a cut (S3M, MOD) at the note's end. Looped slices keep their loop, and one-shots ring out. All the slices of a choke group share one channel, so each new slice cuts the last, as it does in the DAW. Slices with choke off are spread over free channels.
- **Limits:** MOD holds 31 samples; S3M and IT hold 99. If a song uses more slices or shifts than that, the rarest ones are dropped and the export report lists them ("slice 7, slice 3 +100c"). A dropped shifted variant plays its slice's own sample instead, and a dropped slice plays the nearest one kept.

Importing a module whose instrument holds a chopped break works as before. The importer keeps its own Sampler path.

## Tips

- **Shouts:** keep tune *off*. A shouted "yo" has little steady pitch, and the tuner leaves unpitched slices alone anyway.
- **Vocal chops:** use *syllables* with tune on *chords* at 100 %, set choke to *off* to let the syllables ring into each other, and add a short fade out.
- **Breaks:** turn on *stretch to tempo*, use *beats 1/16*, then To Piano Roll and Shuffle. Keep choke group 1 so each hit cuts the last, like a real break chop.
- **Builds:** run Stutter on a shout and put it on the last bar before the drop.
- **Long files:** choose *transients* with a larger *gap*, or *equal*. The Slicer keeps up to 128 slices, and keys run from the root upwards.
- **Production edits:** to hear only the edits, solo the **Vocal Chops edits** track. To keep the chops plain, set Edits to *off*.
- **Song generators:** New AI Song and Make Medley can drop a hype shout from the pack before each drop of an EDM or trap song, one per drop. This option is off by default. Turn it on with the HYPE SHOUT switch in New AI Song, or in Make Medley next to CINEMA FX. In a medley, the chops leave out their notes under the shout.
