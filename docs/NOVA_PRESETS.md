# Ling Nova presets

Ling Nova is LingStationX's wavetable synthesizer for modern electronic and bass music. This guide lists every factory preset by category: what it is, where it sits, how to play it, what its macros do, and how to mix it. The same notes show under the preset chooser in the Nova panel and drive the song and medley generators (range, playing style, macro moves per section, preset switching).

Macro moves in the tables are given as build / drop / breakdown: `rise` = opens across the build, `wob8` / `wob16` = moves on 1/8 or 1/16 notes, `step16` = a stepped 1/16 pattern, `low` / `mid` / `high` = held there.

## How the generators produce with Nova

New AI Song and the Medley maker do more than load a preset (`novagen.rs`, `api/nova_api.rs`):

- **Mono or poly.** Every preset has a voice class from its own `voice mode` (below, "Voices"): the basses are mono (the colour basses poly, they play chords), the leads mono or legato, chords, plucks, pads and effects poly. The choosers measure each part's polyphony from its notes (`polyphony.rs`, small legato overlaps ignored) or expect it from the role (pads, chords, stabs and keys poly; basses, subs, 808s and leads mono) and pick a preset whose voice fits: a chord part never gets a mono preset while a poly one plays the role (a brass part in chords gets Brass Chord Stab, a brass line Brass Lead). Where only mono presets play a role and the part plays chords, the track's voice is set to poly (New AI Song, the Medley maker, the import and its Nova stage all run this guard), so no chord loses notes.
- **Which presets.** The club genres (dubstep, riddim, future bass, house, deep house, bass house, garage, drum and bass, breakbeat, trap, hyperpop, trance, hardstyle) play their electronic bass, lead, chord, pluck and pad parts on Nova, by family (growl, riddim, neuro, reese, colour, supersaw, screech ...). The song's seed rolls among the fitting presets, so different songs showcase different ones, and the plan's notes name them ("Nova presets: Growl Bass Snarl Bass, ..."). Elsewhere Nova plays only what fits the palette: pads and plucks in pop and reggaeton, pads, an arp and a lead in synthwave, dark pads in cinematic music, pads and bell plucks in ambient, Lofi Keys in lo-fi and hip hop, Detroit Stab in techno; never in jazz, rock, folk, orchestral music or ballads. Siren Screech is never chosen (its pitch LFO fails the tune check; another screech plays the part).
- **A song variant of the patch** ("Hungry Growl · song variant"): the wavetable positions and warps moved a little by the seed, the unison wider for the big genres and narrower for the soft ones, the low-pass brighter or darker for the genre, a formant's throat nudged, a fixed comb tuned to the song's key, a pluck's decay and a pad's swell and tail on the tempo, free LFOs locked to the nearest note value, the drive and the multiband by the genre's energy, more room in ambient and film music, a sub-heavy preset's own sub down. Pitch, tuning and glide are never touched, and the variant is tune-checked before it goes on (it is dropped if it would play out of tune).
- **A drop movement in the matrix.** Pads, chords, plucks and leads get a free LFO routed into the filter or the wavetable through a free matrix slot, scaled by a free macro; the macro opens in the drops only, and the next drop plays the LFO on another note value (a chord's 1/8 becomes 1/4 or 1/8T).
- **The story per section.** On top of each preset's own macro moves: the low-pass opens through every build (deeper on the next one), sits full in the drop, comes down in a breakdown and closes over the outro; the wavetable opens into the drop; a breakdown goes wider and wetter (a bass stays narrow and dry). Every section has a budget: at most three lanes moving in a build or a drop, two elsewhere, each within a capped span; lanes past it are held, spans past it scaled down.
- **Layers.** One track owns the sub: a sub part, or a Nova "Sub Layer" (Clean or Warm Sub, mono, cut above 140 Hz) that plays the bass line one note at a time, joined where a riddim chops it. The growls above it and their switching siblings lose their own sub and are cut below 95 Hz (120 Hz for Hungry Growl, Wet Gargle and Laser Wobble). In dubstep, drum and bass, hardstyle and bass house a "Top Layer" of the main growl plays the drops, driven harder, wide, above 600 Hz. A supersaw lead of the club genres is doubled by a pluck in the drops ("Pluck Double", on the tempo's pluck gate, half its level).
- **Voicings and gates.** Chords and pads of the club genres are re-voiced as a supersaw spread (the root at the bottom, the fifth, the other tones an octave up, the root on top); plucks and arps are gated on the grid (about 0.2 s rounded to one or two 1/16 notes).
- **The pump and the mix.** Where the genre pumps (house, garage, future bass, trance; dubstep and hardstyle a little less; drum and bass, breakbeat, synthwave and techno lighter; trap and hyperpop only the basses) every Nova track ducks under the kick through a Duck route: pads about 12 dB, chords 9, the sub 10, basses 7, plucks 5, leads 4, the release on a 1/8 or a 1/16 note. Pads, chords, plucks and leads get a gentle low cut by role (never above their own lowest note).

## Bass

### Yoi Talker

A talking yoi growl: the table sweeps "oo" to "ee" on every 1/8 while a formant filter shapes the throat - the classic vowel bass of dubstep.

- **Role:** bass (growl); **genres:** dubstep, riddim, brostep, drum and bass, bass house, trap
- **Range:** E1 to E2; **play:** Mono, short 1/8 and 1/16 stabs on one or two notes, slides of a fifth or an octave between phrases; let some notes ring for the movement.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Growl, M3 Grit, M4 Space, M5 Sub, M6 Formant, M7 Rate, M8 Width. M1 opens the table and the filter (ride it up through the build, keep it high in the drop); M2 is the growl movement (the LFO into the table and the formant - automate it on 1/8 or 1/16 steps in the drop); M3 is the grit (distortion into OTT); M4 a little room; M5 the sub; M6 shifts the formant; M7 speeds the growl LFO up; M8 widens the top.
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / wob8 / low; M3 mid / high / low; M4 mid / low / high
- **Pattern:** One long yoi per bar on the root, 1/16 stabs on the last beat; switch with Hollow Riddim or Grind Mouth every bar.
- **Switch with:** Grind Mouth, Wet Gargle, Metal Mouth, Snarl Bass, Robot Vowel, Hungry Growl, Brostep Roar, Chainsaw Growl, Yoi Screamer
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Grind Mouth

A grinding mouth growl: a formant table under a moving formant filter and a gritty FM layer - wet and chewy.

- **Role:** bass (growl); **genres:** dubstep, riddim, brostep, drum and bass, bass house, trap
- **Range:** E1 to E2; **play:** Mono, short 1/8 and 1/16 stabs on one or two notes, slides of a fifth or an octave between phrases; let some notes ring for the movement.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Growl, M3 Grit, M4 Space, M5 Sub, M6 Formant, M7 Rate, M8 Width. M1 opens the table and the filter (ride it up through the build, keep it high in the drop); M2 is the growl movement (the LFO into the table and the formant - automate it on 1/8 or 1/16 steps in the drop); M3 is the grit (distortion into OTT); M4 a little room; M5 the sub; M6 shifts the formant; M7 speeds the growl LFO up; M8 widens the top.
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / wob8 / low; M3 mid / high / low; M4 mid / low / high
- **Pattern:** 1/16 stabs with a long growl at the end of every 2 bars.
- **Switch with:** Yoi Talker, Wet Gargle, Metal Mouth, Snarl Bass, Robot Vowel, Hungry Growl, Brostep Roar, Chainsaw Growl, Yoi Screamer
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Wet Gargle

A gargling, bubbling growl: a mirror warp plus a comb in the filter makes the wet bubbles of a modern bass drop.

- **Role:** bass (growl); **genres:** dubstep, riddim, brostep, drum and bass, bass house, trap
- **Range:** E1 to E2; **play:** Mono, short 1/8 and 1/16 stabs on one or two notes, slides of a fifth or an octave between phrases; let some notes ring for the movement.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Growl, M3 Grit, M4 Space, M5 Sub, M6 Formant, M7 Rate, M8 Width. M1 opens the table and the filter (ride it up through the build, keep it high in the drop); M2 is the growl movement (the LFO into the table and the formant - automate it on 1/8 or 1/16 steps in the drop); M3 is the grit (distortion into OTT); M4 a little room; M5 the sub; M6 shifts the formant; M7 speeds the growl LFO up; M8 widens the top.
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / wob8 / low; M3 mid / high / low; M4 mid / low / high
- **Pattern:** Short 1/16 gargles; leave rests; call-and-response with Yoi Talker.
- **Switch with:** Yoi Talker, Grind Mouth, Metal Mouth, Snarl Bass, Robot Vowel, Hungry Growl, Brostep Roar, Chainsaw Growl, Yoi Screamer
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Metal Mouth

A metallic, clangy growl: the neuro grind table ring-modulated by oscillator B - bright and robotic.

- **Role:** bass (growl); **genres:** dubstep, riddim, brostep, drum and bass, bass house, trap
- **Range:** E1 to E2; **play:** Mono, short 1/8 and 1/16 stabs on one or two notes, slides of a fifth or an octave between phrases; let some notes ring for the movement.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Growl, M3 Grit, M4 Space, M5 Sub, M6 Formant, M7 Rate, M8 Width. M1 opens the table and the filter (ride it up through the build, keep it high in the drop); M2 is the growl movement (the LFO into the table and the formant - automate it on 1/8 or 1/16 steps in the drop); M3 is the grit (distortion into OTT); M4 a little room; M5 the sub; M6 shifts the formant; M7 speeds the growl LFO up; M8 widens the top.
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / wob8 / low; M3 mid / high / low; M4 mid / low / high
- **Pattern:** Bar 1 a long growl note, bar 2 1/16 stabs, answer with a sibling preset; wobble rate 1/8 with M7 low, 1/16 with M7 high.
- **Switch with:** Yoi Talker, Grind Mouth, Wet Gargle, Snarl Bass, Robot Vowel, Hungry Growl, Brostep Roar, Chainsaw Growl, Yoi Screamer
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Snarl Bass

A snarling growl with a sync warp: the table is synced up as the LFO moves, aggressive and bright.

- **Role:** bass (growl); **genres:** dubstep, riddim, brostep, drum and bass, bass house, trap
- **Range:** E1 to E2; **play:** Mono, short 1/8 and 1/16 stabs on one or two notes, slides of a fifth or an octave between phrases; let some notes ring for the movement.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Growl, M3 Grit, M4 Space, M5 Sub, M6 Formant, M7 Rate, M8 Width. M1 opens the table and the filter (ride it up through the build, keep it high in the drop); M2 is the growl movement (the LFO into the table and the formant - automate it on 1/8 or 1/16 steps in the drop); M3 is the grit (distortion into OTT); M4 a little room; M5 the sub; M6 shifts the formant; M7 speeds the growl LFO up; M8 widens the top.
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / wob8 / low; M3 mid / high / low; M4 mid / low / high
- **Pattern:** Bar 1 a long growl note, bar 2 1/16 stabs, answer with a sibling preset; wobble rate 1/8 with M7 low, 1/16 with M7 high.
- **Switch with:** Yoi Talker, Grind Mouth, Wet Gargle, Metal Mouth, Robot Vowel, Hungry Growl, Brostep Roar, Chainsaw Growl, Yoi Screamer
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Robot Vowel

A robotic vowel bass: the Vowel AEIOU table stepped through by a square-ish LFO with a bitcrush warp.

- **Role:** bass (growl); **genres:** dubstep, riddim, brostep, drum and bass, bass house, trap
- **Range:** E1 to E2; **play:** Mono, short 1/8 and 1/16 stabs on one or two notes, slides of a fifth or an octave between phrases; let some notes ring for the movement.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Growl, M3 Grit, M4 Space, M5 Sub, M6 Formant, M7 Rate, M8 Width. M1 opens the table and the filter (ride it up through the build, keep it high in the drop); M2 is the growl movement (the LFO into the table and the formant - automate it on 1/8 or 1/16 steps in the drop); M3 is the grit (distortion into OTT); M4 a little room; M5 the sub; M6 shifts the formant; M7 speeds the growl LFO up; M8 widens the top.
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / wob8 / low; M3 mid / high / low; M4 mid / low / high
- **Pattern:** Stepped 1/8 vowels: "a-e-i-o"; switch with Yoi Talker on every second bar.
- **Switch with:** Yoi Talker, Grind Mouth, Wet Gargle, Metal Mouth, Snarl Bass, Hungry Growl, Brostep Roar, Chainsaw Growl, Yoi Screamer
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Hungry Growl

A hungry, open-mouthed growl that opens slowly across each note - for half-time drops.

- **Role:** bass (growl); **genres:** dubstep, riddim, brostep, drum and bass, bass house, trap
- **Range:** E1 to E2; **play:** Mono, short 1/8 and 1/16 stabs on one or two notes, slides of a fifth or an octave between phrases; let some notes ring for the movement.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Growl, M3 Grit, M4 Space, M5 Sub, M6 Formant, M7 Rate, M8 Width. M1 opens the table and the filter (ride it up through the build, keep it high in the drop); M2 is the growl movement (the LFO into the table and the formant - automate it on 1/8 or 1/16 steps in the drop); M3 is the grit (distortion into OTT); M4 a little room; M5 the sub; M6 shifts the formant; M7 speeds the growl LFO up; M8 widens the top.
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / wob4 / low; M3 mid / high / low
- **Pattern:** Half-time: one note per beat with the growl opening across it.
- **Switch with:** Yoi Talker, Grind Mouth, Wet Gargle, Metal Mouth, Snarl Bass, Robot Vowel, Brostep Roar, Chainsaw Growl, Yoi Screamer
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Brostep Roar

A big brostep roar: a unison growl through a ladder filter, OTT and tube distortion, wide on top - loud and full.

- **Role:** bass (growl); **genres:** dubstep, riddim, brostep, drum and bass, bass house, trap
- **Range:** E1 to E2; **play:** Mono, short 1/8 and 1/16 stabs on one or two notes, slides of a fifth or an octave between phrases; let some notes ring for the movement.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Growl, M3 Grit, M4 Space, M5 Sub, M6 Formant, M7 Rate, M8 Width. M1 opens the table and the filter (ride it up through the build, keep it high in the drop); M2 is the growl movement (the LFO into the table and the formant - automate it on 1/8 or 1/16 steps in the drop); M3 is the grit (distortion into OTT); M4 a little room; M5 the sub; M6 shifts the formant; M7 speeds the growl LFO up; M8 widens the top.
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / wob8 / low; M3 mid / high / low; M4 mid / low / high
- **Pattern:** Bar 1 a long growl note, bar 2 1/16 stabs, answer with a sibling preset; wobble rate 1/8 with M7 low, 1/16 with M7 high.
- **Switch with:** Yoi Talker, Grind Mouth, Wet Gargle, Metal Mouth, Snarl Bass, Robot Vowel, Hungry Growl, Chainsaw Growl, Yoi Screamer
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Squelch Wobble

A classic squelchy wobble: a resonant low-pass opening and closing with the LFO - the original dubstep wob.

- **Role:** bass (wobble); **genres:** dubstep, riddim, brostep, drum and bass, bass house, trap
- **Range:** E1 to E2; **play:** Mono, short 1/8 and 1/16 stabs on one or two notes, slides of a fifth or an octave between phrases; let some notes ring for the movement.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Growl, M3 Grit, M4 Space, M5 Sub, M6 Formant, M7 Rate, M8 Width. M1 opens the table and the filter (ride it up through the build, keep it high in the drop); M2 is the growl movement (the LFO into the table and the formant - automate it on 1/8 or 1/16 steps in the drop); M3 is the grit (distortion into OTT); M4 a little room; M5 the sub; M6 shifts the formant; M7 speeds the growl LFO up; M8 widens the top.
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / wob8 / low; M7 low / step8 / low
- **Pattern:** Wobble rate changes per bar: 1/4, 1/8, 1/8T, 1/16 (ride M7).
- **Switch with:** Triplet Wobble, Slow Wub, Laser Wobble
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Triplet Wobble

A triplet wobble: a ladder filter on 1/8 triplets for the rolling half-time feel.

- **Role:** bass (wobble); **genres:** dubstep, riddim, brostep, drum and bass, bass house, trap
- **Range:** E1 to E2; **play:** Mono, short 1/8 and 1/16 stabs on one or two notes, slides of a fifth or an octave between phrases; let some notes ring for the movement.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Growl, M3 Grit, M4 Space, M5 Sub, M6 Formant, M7 Rate, M8 Width. M1 opens the table and the filter (ride it up through the build, keep it high in the drop); M2 is the growl movement (the LFO into the table and the formant - automate it on 1/8 or 1/16 steps in the drop); M3 is the grit (distortion into OTT); M4 a little room; M5 the sub; M6 shifts the formant; M7 speeds the growl LFO up; M8 widens the top.
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / wob8 / low; M7 low / step8 / low
- **Pattern:** Wobble rate changes per bar: 1/4, 1/8, 1/8T, 1/16 (ride M7).
- **Switch with:** Squelch Wobble, Slow Wub, Laser Wobble
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Slow Wub

A slow, heavy wub on quarter notes with the wub table under it - deep half-time wobble.

- **Role:** bass (wobble); **genres:** dubstep, riddim, brostep, drum and bass, bass house, trap
- **Range:** E1 to E2; **play:** Mono, short 1/8 and 1/16 stabs on one or two notes, slides of a fifth or an octave between phrases; let some notes ring for the movement.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Growl, M3 Grit, M4 Space, M5 Sub, M6 Formant, M7 Rate, M8 Width. M1 opens the table and the filter (ride it up through the build, keep it high in the drop); M2 is the growl movement (the LFO into the table and the formant - automate it on 1/8 or 1/16 steps in the drop); M3 is the grit (distortion into OTT); M4 a little room; M5 the sub; M6 shifts the formant; M7 speeds the growl LFO up; M8 widens the top.
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / wob8 / low; M7 low / step8 / low
- **Pattern:** Wobble rate changes per bar: 1/4, 1/8, 1/8T, 1/16 (ride M7).
- **Switch with:** Squelch Wobble, Triplet Wobble, Laser Wobble
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Laser Wobble

A bright laser wobble: a sync warp that moves with the filter makes each wobble a zap.

- **Role:** bass (wobble); **genres:** dubstep, riddim, brostep, drum and bass, bass house, trap
- **Range:** E1 to E2; **play:** Mono, short 1/8 and 1/16 stabs on one or two notes, slides of a fifth or an octave between phrases; let some notes ring for the movement.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Growl, M3 Grit, M4 Space, M5 Sub, M6 Formant, M7 Rate, M8 Width. M1 opens the table and the filter (ride it up through the build, keep it high in the drop); M2 is the growl movement (the LFO into the table and the formant - automate it on 1/8 or 1/16 steps in the drop); M3 is the grit (distortion into OTT); M4 a little room; M5 the sub; M6 shifts the formant; M7 speeds the growl LFO up; M8 widens the top.
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / wob8 / low; M7 low / step8 / low
- **Pattern:** Wobble rate changes per bar: 1/4, 1/8, 1/8T, 1/16 (ride M7).
- **Switch with:** Squelch Wobble, Triplet Wobble, Slow Wub
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Chainsaw Growl

A buzzing chainsaw growl: the fold-saw table with a fold warp moving on 1/16 notes - raw and saturated.

- **Role:** bass (growl); **genres:** dubstep, riddim, brostep, drum and bass, bass house, trap
- **Range:** E1 to E2; **play:** Mono, short 1/8 and 1/16 stabs on one or two notes, slides of a fifth or an octave between phrases; let some notes ring for the movement.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Growl, M3 Grit, M4 Space, M5 Sub, M6 Formant, M7 Rate, M8 Width. M1 opens the table and the filter (ride it up through the build, keep it high in the drop); M2 is the growl movement (the LFO into the table and the formant - automate it on 1/8 or 1/16 steps in the drop); M3 is the grit (distortion into OTT); M4 a little room; M5 the sub; M6 shifts the formant; M7 speeds the growl LFO up; M8 widens the top.
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / wob8 / low; M3 mid / high / low; M4 mid / low / high
- **Pattern:** Bar 1 a long growl note, bar 2 1/16 stabs, answer with a sibling preset; wobble rate 1/8 with M7 low, 1/16 with M7 high.
- **Switch with:** Yoi Talker, Grind Mouth, Wet Gargle, Metal Mouth, Snarl Bass, Robot Vowel, Hungry Growl, Brostep Roar, Yoi Screamer
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Yoi Screamer

A screaming yoi: the yoi table an octave up with a sync warp - the high answer to Yoi Talker.

- **Role:** bass (growl); **genres:** dubstep, riddim, brostep, drum and bass, bass house, trap
- **Range:** E2 to E3; **play:** Mono, short 1/8 and 1/16 stabs on one or two notes, slides of a fifth or an octave between phrases; let some notes ring for the movement.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Growl, M3 Grit, M4 Space, M5 Sub, M6 Formant, M7 Rate, M8 Width. M1 opens the table and the filter (ride it up through the build, keep it high in the drop); M2 is the growl movement (the LFO into the table and the formant - automate it on 1/8 or 1/16 steps in the drop); M3 is the grit (distortion into OTT); M4 a little room; M5 the sub; M6 shifts the formant; M7 speeds the growl LFO up; M8 widens the top.
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / wob8 / low; M3 mid / high / low; M4 mid / low / high
- **Pattern:** One long yoi per bar on the root, 1/16 stabs on the last beat; switch with Hollow Riddim or Grind Mouth every bar.
- **Switch with:** Yoi Talker, Grind Mouth, Wet Gargle, Metal Mouth, Snarl Bass, Robot Vowel, Hungry Growl, Brostep Roar, Chainsaw Growl
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Hollow Riddim

A hollow, honking riddim bass: a resonant square through a negative comb, stepped by a choppy LFO - minimal and heavy.

- **Role:** bass (riddim); **genres:** riddim, dubstep, brostep
- **Range:** E1 to G2; **play:** Mono, the same note over and over in stepped 1/16 and 1/8 rhythms with gaps; the space between hits is the groove.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Step, M3 Grit, M4 Space, M5 Sub, M6 Hollow, M7 Rate, M8 Width. M1 opens the honk; M2 is the stepped riddim movement (keep it low in the build, high in the drop, alternate with a sibling preset each bar); M3 the crunch; M6 makes it hollower (a deeper notch); M7 the step rate (1/8 to 1/16T).
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / step16 / low; M3 mid / high / low
- **Pattern:** Triplet-feel 1/16 hits on one note; alternate two riddim presets bar by bar (call and response); leave the third beat empty.
- **Switch with:** Square Stomp, Wonky Riddim, Crunch Riddim, Tearout Gate, Honk Riddim, Pluck Riddim
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Square Stomp

A stomping square riddim: the dirty square table, a PWM warp and hard clipping - simple and brutal.

- **Role:** bass (riddim); **genres:** riddim, dubstep, brostep
- **Range:** E1 to G2; **play:** Mono, the same note over and over in stepped 1/16 and 1/8 rhythms with gaps; the space between hits is the groove.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Step, M3 Grit, M4 Space, M5 Sub, M6 Hollow, M7 Rate, M8 Width. M1 opens the honk; M2 is the stepped riddim movement (keep it low in the build, high in the drop, alternate with a sibling preset each bar); M3 the crunch; M6 makes it hollower (a deeper notch); M7 the step rate (1/8 to 1/16T).
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / step16 / low; M3 mid / high / low
- **Pattern:** Triplet-feel 1/16 hits on one note; alternate two riddim presets bar by bar (call and response); leave the third beat empty.
- **Switch with:** Hollow Riddim, Wonky Riddim, Crunch Riddim, Tearout Gate, Honk Riddim, Pluck Riddim
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Wonky Riddim

A wonky, off-grid riddim: triplet steps and a bend warp make it lurch.

- **Role:** bass (riddim); **genres:** riddim, dubstep, brostep
- **Range:** E1 to G2; **play:** Mono, the same note over and over in stepped 1/16 and 1/8 rhythms with gaps; the space between hits is the groove.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Step, M3 Grit, M4 Space, M5 Sub, M6 Hollow, M7 Rate, M8 Width. M1 opens the honk; M2 is the stepped riddim movement (keep it low in the build, high in the drop, alternate with a sibling preset each bar); M3 the crunch; M6 makes it hollower (a deeper notch); M7 the step rate (1/8 to 1/16T).
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / step16 / low; M3 mid / high / low
- **Pattern:** Triplet-feel 1/16 hits on one note; alternate two riddim presets bar by bar (call and response); leave the third beat empty.
- **Switch with:** Hollow Riddim, Square Stomp, Crunch Riddim, Tearout Gate, Honk Riddim, Pluck Riddim
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Crunch Riddim

A crunchy riddim: a bitcrushed saw table into a downsampling distortion - lo-fi and aggressive.

- **Role:** bass (riddim); **genres:** riddim, dubstep, brostep
- **Range:** E1 to G2; **play:** Mono, the same note over and over in stepped 1/16 and 1/8 rhythms with gaps; the space between hits is the groove.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Step, M3 Grit, M4 Space, M5 Sub, M6 Hollow, M7 Rate, M8 Width. M1 opens the honk; M2 is the stepped riddim movement (keep it low in the build, high in the drop, alternate with a sibling preset each bar); M3 the crunch; M6 makes it hollower (a deeper notch); M7 the step rate (1/8 to 1/16T).
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / step16 / low; M3 mid / high / low
- **Pattern:** Triplet-feel 1/16 hits on one note; alternate two riddim presets bar by bar (call and response); leave the third beat empty.
- **Switch with:** Hollow Riddim, Square Stomp, Wonky Riddim, Tearout Gate, Honk Riddim, Pluck Riddim
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Tearout Gate

A tearout gate bass: a fold-warped square chopped by the step LFO into the amp - holes in the sound you can feel.

- **Role:** bass (riddim); **genres:** riddim, dubstep, brostep
- **Range:** E1 to G2; **play:** Mono, the same note over and over in stepped 1/16 and 1/8 rhythms with gaps; the space between hits is the groove.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Step, M3 Grit, M4 Space, M5 Sub, M6 Hollow, M7 Rate, M8 Width. M1 opens the honk; M2 is the stepped riddim movement (keep it low in the build, high in the drop, alternate with a sibling preset each bar); M3 the crunch; M6 makes it hollower (a deeper notch); M7 the step rate (1/8 to 1/16T).
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / step16 / low; M3 mid / high / low
- **Pattern:** Triplet-feel 1/16 hits on one note; alternate two riddim presets bar by bar (call and response); leave the third beat empty.
- **Switch with:** Hollow Riddim, Square Stomp, Wonky Riddim, Crunch Riddim, Honk Riddim, Pluck Riddim
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Honk Riddim

A nasal honk: the formant pulse table with a formant filter held on "a" - the honk that cuts through.

- **Role:** bass (riddim); **genres:** riddim, dubstep, brostep
- **Range:** E1 to G2; **play:** Mono, the same note over and over in stepped 1/16 and 1/8 rhythms with gaps; the space between hits is the groove.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Step, M3 Grit, M4 Space, M5 Sub, M6 Hollow, M7 Rate, M8 Width. M1 opens the honk; M2 is the stepped riddim movement (keep it low in the build, high in the drop, alternate with a sibling preset each bar); M3 the crunch; M6 makes it hollower (a deeper notch); M7 the step rate (1/8 to 1/16T).
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / step16 / low; M3 mid / high / low
- **Pattern:** Triplet-feel 1/16 hits on one note; alternate two riddim presets bar by bar (call and response); leave the third beat empty.
- **Switch with:** Hollow Riddim, Square Stomp, Wonky Riddim, Crunch Riddim, Tearout Gate, Pluck Riddim
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Pluck Riddim

A short, plucky riddim: a fast envelope closes each hit - tight 1/16 machine-gun riddim.

- **Role:** bass (riddim); **genres:** riddim, dubstep, brostep
- **Range:** E1 to G2; **play:** Mono, the same note over and over in stepped 1/16 and 1/8 rhythms with gaps; the space between hits is the groove.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Step, M3 Grit, M4 Space, M5 Sub, M6 Hollow, M7 Rate, M8 Width. M1 opens the honk; M2 is the stepped riddim movement (keep it low in the build, high in the drop, alternate with a sibling preset each bar); M3 the crunch; M6 makes it hollower (a deeper notch); M7 the step rate (1/8 to 1/16T).
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / step16 / low; M3 mid / high / low
- **Pattern:** Triplet-feel 1/16 hits on one note; alternate two riddim presets bar by bar (call and response); leave the third beat empty.
- **Switch with:** Hollow Riddim, Square Stomp, Wonky Riddim, Crunch Riddim, Tearout Gate, Honk Riddim
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Prism Colour Bass

A bright colour bass: a supersaw chord stack in the bass register with a filter envelope, OTT and a shimmering top - melodic dubstep's sound.

- **Role:** bass (colour); **genres:** colour bass, melodic dubstep, future bass, dubstep, hybrid trap
- **Range:** A1 to C3; **play:** Chords or power chords (root, fifth, octave) in the bass register, played as 1/8 and 1/16 stabs that follow the chord changes; pitch bends between chords.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Open, M2 Wobble, M3 Grit, M4 Space, M5 Sub, M6 Shimmer, M7 Rate, M8 Width. M1 opens the low-pass (closed for the build, open in the drop); M2 the wobble on the filter; M3 drive and OTT; M4 reverb and width; M6 adds the bright top octave.
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / wob16 / low; M3 mid / high / low; M4 mid / low / high
- **Pattern:** 1/8 chord stabs on the off-beats with a 1/16 roll at the end of the bar; swap with a sibling colour preset every two bars.
- **Switch with:** Neon Colour, Liquid Colour, Crystal Colour, Hyper Colour, Sunset Colour
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Neon Colour

A neon colour bass: a saw stack plus a pulse layer, hyper chorus and a bright plate - very wide and glossy.

- **Role:** bass (colour); **genres:** colour bass, melodic dubstep, future bass, dubstep, hybrid trap
- **Range:** A1 to C3; **play:** Chords or power chords (root, fifth, octave) in the bass register, played as 1/8 and 1/16 stabs that follow the chord changes; pitch bends between chords.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Open, M2 Wobble, M3 Grit, M4 Space, M5 Sub, M6 Shimmer, M7 Rate, M8 Width. M1 opens the low-pass (closed for the build, open in the drop); M2 the wobble on the filter; M3 drive and OTT; M4 reverb and width; M6 adds the bright top octave.
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / wob16 / low; M3 mid / high / low; M4 mid / low / high
- **Pattern:** 1/8 chord stabs on the off-beats with a 1/16 roll at the end of the bar; swap with a sibling colour preset every two bars.
- **Switch with:** Prism Colour Bass, Liquid Colour, Crystal Colour, Hyper Colour, Sunset Colour
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Liquid Colour

A softer colour bass: rounder tables and a 12 dB filter that wobbles gently - for melodic drops.

- **Role:** bass (colour); **genres:** colour bass, melodic dubstep, future bass, dubstep, hybrid trap
- **Range:** A1 to C3; **play:** Chords or power chords (root, fifth, octave) in the bass register, played as 1/8 and 1/16 stabs that follow the chord changes; pitch bends between chords.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Open, M2 Wobble, M3 Grit, M4 Space, M5 Sub, M6 Shimmer, M7 Rate, M8 Width. M1 opens the low-pass (closed for the build, open in the drop); M2 the wobble on the filter; M3 drive and OTT; M4 reverb and width; M6 adds the bright top octave.
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / wob16 / low; M3 mid / high / low; M4 mid / low / high
- **Pattern:** 1/8 chord stabs on the off-beats with a 1/16 roll at the end of the bar; swap with a sibling colour preset every two bars.
- **Switch with:** Prism Colour Bass, Neon Colour, Crystal Colour, Hyper Colour, Sunset Colour
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Crystal Colour

A glassy colour bass with a ringing bell octave on top - sparkles over the chord stabs.

- **Role:** bass (colour); **genres:** colour bass, melodic dubstep, future bass, dubstep, hybrid trap
- **Range:** A1 to C3; **play:** Chords or power chords (root, fifth, octave) in the bass register, played as 1/8 and 1/16 stabs that follow the chord changes; pitch bends between chords.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Open, M2 Wobble, M3 Grit, M4 Space, M5 Sub, M6 Shimmer, M7 Rate, M8 Width. M1 opens the low-pass (closed for the build, open in the drop); M2 the wobble on the filter; M3 drive and OTT; M4 reverb and width; M6 adds the bright top octave.
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / wob16 / low; M3 mid / high / low; M4 mid / low / high
- **Pattern:** 1/8 chord stabs on the off-beats with a 1/16 roll at the end of the bar; swap with a sibling colour preset every two bars.
- **Switch with:** Prism Colour Bass, Neon Colour, Liquid Colour, Hyper Colour, Sunset Colour
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Hyper Colour

An over-the-top colour bass: wide unison, a wider bend range and heavy OTT - for hyperpop and melodic riddim.

- **Role:** bass (colour); **genres:** colour bass, melodic dubstep, future bass, dubstep, hybrid trap
- **Range:** A1 to C3; **play:** Chords or power chords (root, fifth, octave) in the bass register, played as 1/8 and 1/16 stabs that follow the chord changes; pitch bends between chords.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Open, M2 Wobble, M3 Grit, M4 Space, M5 Sub, M6 Shimmer, M7 Rate, M8 Width. M1 opens the low-pass (closed for the build, open in the drop); M2 the wobble on the filter; M3 drive and OTT; M4 reverb and width; M6 adds the bright top octave.
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / wob16 / low; M3 mid / high / low; M4 mid / low / high
- **Pattern:** 1/8 chord stabs on the off-beats with a 1/16 roll at the end of the bar; swap with a sibling colour preset every two bars.
- **Switch with:** Prism Colour Bass, Neon Colour, Liquid Colour, Crystal Colour, Sunset Colour
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Sunset Colour

A warm sunset colour bass: organ drawbars under the saws, gently driven - for slower melodic bass.

- **Role:** bass (colour); **genres:** colour bass, melodic dubstep, future bass, dubstep, hybrid trap
- **Range:** A1 to C3; **play:** Chords or power chords (root, fifth, octave) in the bass register, played as 1/8 and 1/16 stabs that follow the chord changes; pitch bends between chords.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Open, M2 Wobble, M3 Grit, M4 Space, M5 Sub, M6 Shimmer, M7 Rate, M8 Width. M1 opens the low-pass (closed for the build, open in the drop); M2 the wobble on the filter; M3 drive and OTT; M4 reverb and width; M6 adds the bright top octave.
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / wob16 / low; M3 mid / high / low; M4 mid / low / high
- **Pattern:** 1/8 chord stabs on the off-beats with a 1/16 roll at the end of the bar; swap with a sibling colour preset every two bars.
- **Switch with:** Prism Colour Bass, Neon Colour, Liquid Colour, Crystal Colour, Hyper Colour
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Classic Reese

The classic reese: two detuned saws beating against each other under a ladder filter - the drum and bass staple.

- **Role:** bass (reese); **genres:** drum and bass, neurofunk, dubstep, techno, jungle
- **Range:** C1 to C2; **play:** Mono, long held notes and slow slides (portamento) - a reese moves by itself; two-note phrases an octave apart.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Detune, M3 Grit, M4 Space, M5 Sub, M6 Phase, M7 Rate, M8 Width. M1 opens the low-pass; M2 widens the detune (more beating); M3 the distortion; M5 the sub; M6 sweeps a phaser through it; M7 speeds up the movement.
- **Per section (build / drop / breakdown):** M1 rise / mid / low; M2 low / mid / low; M3 low / high / low; M6 low / wob4 / low
- **Pattern:** Whole and half notes with a slide into the downbeat; automate M1 slowly over 4 bars.
- **Switch with:** Dark Reese, Phaser Reese, Grit Reese, Rolling DnB Bass
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Dark Reese

A dark, rolling reese with the hollow saw table and a slow phaser - for halftime and neuro.

- **Role:** bass (reese); **genres:** drum and bass, neurofunk, dubstep, techno, jungle
- **Range:** C1 to C2; **play:** Mono, long held notes and slow slides (portamento) - a reese moves by itself; two-note phrases an octave apart.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Detune, M3 Grit, M4 Space, M5 Sub, M6 Phase, M7 Rate, M8 Width. M1 opens the low-pass; M2 widens the detune (more beating); M3 the distortion; M5 the sub; M6 sweeps a phaser through it; M7 speeds up the movement.
- **Per section (build / drop / breakdown):** M1 rise / mid / low; M2 low / mid / low; M3 low / high / low; M6 low / wob4 / low
- **Pattern:** Whole and half notes with a slide into the downbeat; automate M1 slowly over 4 bars.
- **Switch with:** Classic Reese, Phaser Reese, Grit Reese, Rolling DnB Bass
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Phaser Reese

A reese swept by a phaser and a slowly moving table - wide and alive.

- **Role:** bass (reese); **genres:** drum and bass, neurofunk, dubstep, techno, jungle
- **Range:** C1 to C2; **play:** Mono, long held notes and slow slides (portamento) - a reese moves by itself; two-note phrases an octave apart.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Detune, M3 Grit, M4 Space, M5 Sub, M6 Phase, M7 Rate, M8 Width. M1 opens the low-pass; M2 widens the detune (more beating); M3 the distortion; M5 the sub; M6 sweeps a phaser through it; M7 speeds up the movement.
- **Per section (build / drop / breakdown):** M1 rise / mid / low; M2 low / mid / low; M3 low / high / low; M6 low / wob4 / low
- **Pattern:** Whole and half notes with a slide into the downbeat; automate M1 slowly over 4 bars.
- **Switch with:** Classic Reese, Dark Reese, Grit Reese, Rolling DnB Bass
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Grit Reese

A distorted reese: diode-driven saws with OTT - aggressive and forward.

- **Role:** bass (reese); **genres:** drum and bass, neurofunk, dubstep, techno, jungle
- **Range:** C1 to C2; **play:** Mono, long held notes and slow slides (portamento) - a reese moves by itself; two-note phrases an octave apart.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Detune, M3 Grit, M4 Space, M5 Sub, M6 Phase, M7 Rate, M8 Width. M1 opens the low-pass; M2 widens the detune (more beating); M3 the distortion; M5 the sub; M6 sweeps a phaser through it; M7 speeds up the movement.
- **Per section (build / drop / breakdown):** M1 rise / mid / low; M2 low / mid / low; M3 low / high / low; M6 low / wob4 / low
- **Pattern:** Whole and half notes with a slide into the downbeat; automate M1 slowly over 4 bars.
- **Switch with:** Classic Reese, Dark Reese, Phaser Reese, Rolling DnB Bass
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Neuro Grinder

A neuro grinder: a ring-modulated table and a comb under a 1/16 LFO - the metallic neuro of modern DnB.

- **Role:** bass (neuro); **genres:** neurofunk, drum and bass, dubstep
- **Range:** C1 to C2; **play:** Mono, syncopated 1/16 bursts on one note with short slides; let a long note growl at the end of the phrase.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Grind, M3 Grit, M4 Space, M5 Sub, M6 Notch, M7 Rate, M8 Width. M1 opens it; M2 drives the grind LFO into the table and the comb; M3 is the distortion and OTT stack; M6 moves the comb notch; M7 the grind rate.
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / wob16 / low; M3 mid / high / low
- **Pattern:** Two-bar call: 1/16 stabs then a held, moving note; switch with another neuro preset on the answer.
- **Switch with:** Neuro Snap, Tech Neuro, Neuro Hoover
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Neuro Snap

A neuro bass that snaps like a snare at each hit: an FM feedback layer and a fast envelope into the comb.

- **Role:** bass (neuro); **genres:** neurofunk, drum and bass, dubstep
- **Range:** C1 to C2; **play:** Mono, syncopated 1/16 bursts on one note with short slides; let a long note growl at the end of the phrase.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Grind, M3 Grit, M4 Space, M5 Sub, M6 Notch, M7 Rate, M8 Width. M1 opens it; M2 drives the grind LFO into the table and the comb; M3 is the distortion and OTT stack; M6 moves the comb notch; M7 the grind rate.
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / wob16 / low; M3 mid / high / low
- **Pattern:** Two-bar call: 1/16 stabs then a held, moving note; switch with another neuro preset on the answer.
- **Switch with:** Neuro Grinder, Tech Neuro, Neuro Hoover
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Tech Neuro

A tight techy neuro with a quantize warp - digital, stepped grind.

- **Role:** bass (neuro); **genres:** neurofunk, drum and bass, dubstep
- **Range:** C1 to C2; **play:** Mono, syncopated 1/16 bursts on one note with short slides; let a long note growl at the end of the phrase.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Grind, M3 Grit, M4 Space, M5 Sub, M6 Notch, M7 Rate, M8 Width. M1 opens it; M2 drives the grind LFO into the table and the comb; M3 is the distortion and OTT stack; M6 moves the comb notch; M7 the grind rate.
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / wob16 / low; M3 mid / high / low
- **Pattern:** Two-bar call: 1/16 stabs then a held, moving note; switch with another neuro preset on the answer.
- **Switch with:** Neuro Grinder, Neuro Snap, Neuro Hoover
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Neuro Hoover

A hoover-flavoured neuro: wide detuned saw octaves with a pitch dip at the start of each note.

- **Role:** bass (neuro); **genres:** neurofunk, drum and bass, dubstep
- **Range:** C1 to C2; **play:** Mono, syncopated 1/16 bursts on one note with short slides; let a long note growl at the end of the phrase.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Grind, M3 Grit, M4 Space, M5 Sub, M6 Notch, M7 Rate, M8 Width. M1 opens it; M2 drives the grind LFO into the table and the comb; M3 is the distortion and OTT stack; M6 moves the comb notch; M7 the grind rate.
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / wob16 / low; M3 mid / high / low
- **Pattern:** Two-bar call: 1/16 stabs then a held, moving note; switch with another neuro preset on the answer.
- **Switch with:** Neuro Grinder, Neuro Snap, Tech Neuro
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### FM Wobbler

An FM wobble bass: oscillator B frequency-modulates A, the FM depth moving with the LFO - glassy and nasty at once.

- **Role:** bass (fm); **genres:** dubstep, riddim, brostep, drum and bass, bass house, trap
- **Range:** E1 to E2; **play:** Mono, short 1/8 and 1/16 stabs on one or two notes, slides of a fifth or an octave between phrases; let some notes ring for the movement.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Growl, M3 Grit, M4 Space, M5 Sub, M6 Formant, M7 Rate, M8 Width. M1 opens the table and the filter (ride it up through the build, keep it high in the drop); M2 is the growl movement (the LFO into the table and the formant - automate it on 1/8 or 1/16 steps in the drop); M3 is the grit (distortion into OTT); M4 a little room; M5 the sub; M6 shifts the formant; M7 speeds the growl LFO up; M8 widens the top.
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / wob8 / low; M3 mid / high / low; M4 mid / low / high
- **Pattern:** Bar 1 a long growl note, bar 2 1/16 stabs, answer with a sibling preset; wobble rate 1/8 with M7 low, 1/16 with M7 high.
- **Switch with:** Digital FM Bass, FM Growler, Rubber FM
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Digital FM Bass

A hard digital FM bass: the FM 2:1 table moved by a phase warp, crushed a little.

- **Role:** bass (fm); **genres:** dubstep, riddim, brostep, drum and bass, bass house, trap
- **Range:** E1 to E2; **play:** Mono, short 1/8 and 1/16 stabs on one or two notes, slides of a fifth or an octave between phrases; let some notes ring for the movement.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Growl, M3 Grit, M4 Space, M5 Sub, M6 Formant, M7 Rate, M8 Width. M1 opens the table and the filter (ride it up through the build, keep it high in the drop); M2 is the growl movement (the LFO into the table and the formant - automate it on 1/8 or 1/16 steps in the drop); M3 is the grit (distortion into OTT); M4 a little room; M5 the sub; M6 shifts the formant; M7 speeds the growl LFO up; M8 widens the top.
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / wob8 / low; M3 mid / high / low; M4 mid / low / high
- **Pattern:** Bar 1 a long growl note, bar 2 1/16 stabs, answer with a sibling preset; wobble rate 1/8 with M7 low, 1/16 with M7 high.
- **Switch with:** FM Wobbler, FM Growler, Rubber FM
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### FM Growler

A growling FM bass: the feedback FM table with a formant filter on top - between FM and vowel.

- **Role:** bass (fm); **genres:** dubstep, riddim, brostep, drum and bass, bass house, trap
- **Range:** E1 to E2; **play:** Mono, short 1/8 and 1/16 stabs on one or two notes, slides of a fifth or an octave between phrases; let some notes ring for the movement.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Growl, M3 Grit, M4 Space, M5 Sub, M6 Formant, M7 Rate, M8 Width. M1 opens the table and the filter (ride it up through the build, keep it high in the drop); M2 is the growl movement (the LFO into the table and the formant - automate it on 1/8 or 1/16 steps in the drop); M3 is the grit (distortion into OTT); M4 a little room; M5 the sub; M6 shifts the formant; M7 speeds the growl LFO up; M8 widens the top.
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / wob8 / low; M3 mid / high / low; M4 mid / low / high
- **Pattern:** Bar 1 a long growl note, bar 2 1/16 stabs, answer with a sibling preset; wobble rate 1/8 with M7 low, 1/16 with M7 high.
- **Switch with:** FM Wobbler, Digital FM Bass, Rubber FM
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Rubber FM

A rubbery, bouncy FM bass for future bass and bass house: a short envelope on the FM depth.

- **Role:** bass (fm); **genres:** future bass, bass house, house, trap
- **Range:** E1 to E2; **play:** Mono, short 1/8 and 1/16 stabs on one or two notes, slides of a fifth or an octave between phrases; let some notes ring for the movement.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Growl, M3 Grit, M4 Space, M5 Sub, M6 Formant, M7 Rate, M8 Width. M1 opens the table and the filter (ride it up through the build, keep it high in the drop); M2 is the growl movement (the LFO into the table and the formant - automate it on 1/8 or 1/16 steps in the drop); M3 is the grit (distortion into OTT); M4 a little room; M5 the sub; M6 shifts the formant; M7 speeds the growl LFO up; M8 widens the top.
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / wob8 / low; M3 mid / high / low; M4 mid / low / high
- **Pattern:** Bar 1 a long growl note, bar 2 1/16 stabs, answer with a sibling preset; wobble rate 1/8 with M7 low, 1/16 with M7 high.
- **Switch with:** FM Wobbler, Digital FM Bass, FM Growler
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Talking Vowel Bass

A talking bass that says "a-e-i-o-u": the vowel table and a formant filter walk the vowels with the LFO.

- **Role:** bass (talk); **genres:** dubstep, riddim, brostep, drum and bass, bass house, trap
- **Range:** E1 to E2; **play:** Mono, short 1/8 and 1/16 stabs on one or two notes, slides of a fifth or an octave between phrases; let some notes ring for the movement.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Growl, M3 Grit, M4 Space, M5 Sub, M6 Formant, M7 Rate, M8 Width. M1 opens the table and the filter (ride it up through the build, keep it high in the drop); M2 is the growl movement (the LFO into the table and the formant - automate it on 1/8 or 1/16 steps in the drop); M3 is the grit (distortion into OTT); M4 a little room; M5 the sub; M6 shifts the formant; M7 speeds the growl LFO up; M8 widens the top.
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / wob8 / low; M3 mid / high / low; M4 mid / low / high
- **Pattern:** Bar 1 a long growl note, bar 2 1/16 stabs, answer with a sibling preset; wobble rate 1/8 with M7 low, 1/16 with M7 high.
- **Switch with:** Talk Box Bass, Choir Bass
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Talk Box Bass

A talk-box bass: the mouth opens and closes on every note (an envelope into the vowel).

- **Role:** bass (talk); **genres:** dubstep, riddim, brostep, drum and bass, bass house, trap
- **Range:** E1 to E2; **play:** Mono, short 1/8 and 1/16 stabs on one or two notes, slides of a fifth or an octave between phrases; let some notes ring for the movement.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Growl, M3 Grit, M4 Space, M5 Sub, M6 Formant, M7 Rate, M8 Width. M1 opens the table and the filter (ride it up through the build, keep it high in the drop); M2 is the growl movement (the LFO into the table and the formant - automate it on 1/8 or 1/16 steps in the drop); M3 is the grit (distortion into OTT); M4 a little room; M5 the sub; M6 shifts the formant; M7 speeds the growl LFO up; M8 widens the top.
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / wob8 / low; M3 mid / high / low; M4 mid / low / high
- **Pattern:** Bar 1 a long growl note, bar 2 1/16 stabs, answer with a sibling preset; wobble rate 1/8 with M7 low, 1/16 with M7 high.
- **Switch with:** Talking Vowel Bass, Choir Bass
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Choir Bass

A choral "ah-oh" bass for melodic dubstep - human, wide and dark.

- **Role:** bass (talk); **genres:** dubstep, riddim, brostep, drum and bass, bass house, trap
- **Range:** E1 to E2; **play:** Mono, short 1/8 and 1/16 stabs on one or two notes, slides of a fifth or an octave between phrases; let some notes ring for the movement.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Growl, M3 Grit, M4 Space, M5 Sub, M6 Formant, M7 Rate, M8 Width. M1 opens the table and the filter (ride it up through the build, keep it high in the drop); M2 is the growl movement (the LFO into the table and the formant - automate it on 1/8 or 1/16 steps in the drop); M3 is the grit (distortion into OTT); M4 a little room; M5 the sub; M6 shifts the formant; M7 speeds the growl LFO up; M8 widens the top.
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / wob8 / low; M3 mid / high / low; M4 mid / low / high
- **Pattern:** Bar 1 a long growl note, bar 2 1/16 stabs, answer with a sibling preset; wobble rate 1/8 with M7 low, 1/16 with M7 high.
- **Switch with:** Talking Vowel Bass, Talk Box Bass
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Clean Sub

A clean sine sub with a touch of harmonics - sits under anything.

- **Role:** bass (sub); **genres:** trap, dubstep, drum and bass, future bass, house, hip hop, uk garage
- **Range:** C1 to C2; **play:** Mono, the root notes of the chords, held or in long syncopated notes; 808-style slides with the portamento.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Body, M2 Glide, M3 Drive, M4 -, M5 Sub, M6 Tone, M7 -, M8 -. M1 adds harmonics on top (so it reads on small speakers); M2 lengthens the glide; M3 saturates it; M6 brightens the tone.
- **Per section (build / drop / breakdown):** M1 low / mid / low; M3 low / mid / low
- **Pattern:** Root notes on the kick pattern; an octave slide into the drop.
- **Switch with:** Warm Sub, 808 Glide, Square Sub
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Warm Sub

A warm sub: a sine moving towards a triangle with a little tube drive - audible on phones.

- **Role:** bass (sub); **genres:** trap, dubstep, drum and bass, future bass, house, hip hop, uk garage
- **Range:** C1 to C2; **play:** Mono, the root notes of the chords, held or in long syncopated notes; 808-style slides with the portamento.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Body, M2 Glide, M3 Drive, M4 -, M5 Sub, M6 Tone, M7 -, M8 -. M1 adds harmonics on top (so it reads on small speakers); M2 lengthens the glide; M3 saturates it; M6 brightens the tone.
- **Per section (build / drop / breakdown):** M1 low / mid / low; M3 low / mid / low
- **Pattern:** Root notes on the kick pattern; an octave slide into the drop.
- **Switch with:** Clean Sub, 808 Glide, Square Sub
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### 808 Glide

An 808-style sub with a long glide and saturation - for trap and drill bass lines that slide.

- **Role:** bass (sub); **genres:** trap, drill, hip hop, future bass, dubstep
- **Range:** C1 to C2; **play:** Mono, long notes that slide (portamento) between roots an octave or a fifth apart.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Body, M2 Glide, M3 Drive, M4 -, M5 Sub, M6 Tone, M7 -, M8 -. M1 adds harmonics on top (so it reads on small speakers); M2 lengthens the glide; M3 saturates it; M6 brightens the tone.
- **Per section (build / drop / breakdown):** M1 low / mid / low; M3 low / mid / low
- **Pattern:** Root notes on the kick pattern; an octave slide into the drop.
- **Switch with:** Clean Sub, Warm Sub, Square Sub
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Square Sub

A square-ish sub, softly filtered - punchier than a sine for house and garage.

- **Role:** bass (sub); **genres:** house, uk garage, bass house, techno
- **Range:** C1 to C2; **play:** Mono, the root notes of the chords, held or in long syncopated notes; 808-style slides with the portamento.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Body, M2 Glide, M3 Drive, M4 -, M5 Sub, M6 Tone, M7 -, M8 -. M1 adds harmonics on top (so it reads on small speakers); M2 lengthens the glide; M3 saturates it; M6 brightens the tone.
- **Per section (build / drop / breakdown):** M1 low / mid / low; M3 low / mid / low
- **Pattern:** Root notes on the kick pattern; an octave slide into the drop.
- **Switch with:** Clean Sub, Warm Sub, 808 Glide
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Bass House Wob

A bass house mid-bass: a short, rubbery formant pluck with an organ-like body - bounces on the off-beats.

- **Role:** bass (mid); **genres:** bass house, house, uk garage, future house
- **Range:** C2 to C3; **play:** Mono, short off-beat 1/8 notes; octave jumps.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Bounce, M3 Grit, M4 Space, M5 Sub, M6 Vowel, M7 Rate, M8 Width. M1 opens; M2 the bounce (envelope depth into the vowel); M3 drive; M6 the vowel.
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / high / low; M3 low / mid / low
- **Pattern:** Off-beat 1/8 notes with octave jumps every bar.
- **Switch with:** Future House Bass, Garage Organ Bass, Mid Growl
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Future House Bass

A future house bass: metallic, pitched and bouncy, with a fast pitch dip into each note.

- **Role:** bass (mid); **genres:** bass house, house, uk garage, future house
- **Range:** C2 to C3; **play:** Mono, short off-beat 1/8 notes; octave jumps.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Bounce, M3 Grit, M4 Space, M5 Sub, M6 Vowel, M7 Rate, M8 Width. M1 opens; M2 the bounce (envelope depth into the vowel); M3 drive; M6 the vowel.
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / high / low; M3 low / mid / low
- **Pattern:** Off-beat 1/8 notes with octave jumps every bar.
- **Switch with:** Bass House Wob, Garage Organ Bass, Mid Growl
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Garage Organ Bass

A UK garage organ bass: warm drawbars, short and swung.

- **Role:** bass (mid); **genres:** uk garage, house, deep house
- **Range:** C2 to C3; **play:** Mono, short off-beat 1/8 notes; octave jumps.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Bounce, M3 Grit, M4 Space, M5 Sub, M6 Vowel, M7 Rate, M8 Width. M1 opens; M2 the bounce (envelope depth into the vowel); M3 drive; M6 the vowel.
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / high / low; M3 low / mid / low
- **Pattern:** Off-beat 1/8 notes with octave jumps every bar.
- **Switch with:** Bass House Wob, Future House Bass, Mid Growl
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Mid Growl

A mid-range growl to layer over a clean sub: no sub of its own, all mids and motion.

- **Role:** bass (mid); **genres:** dubstep, riddim, brostep, drum and bass, bass house, trap
- **Range:** C2 to C3; **play:** Mono, short 1/8 and 1/16 stabs on one or two notes, slides of a fifth or an octave between phrases; let some notes ring for the movement.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Growl, M3 Grit, M4 Space, M5 Sub, M6 Formant, M7 Rate, M8 Width. M1 opens the table and the filter (ride it up through the build, keep it high in the drop); M2 is the growl movement (the LFO into the table and the formant - automate it on 1/8 or 1/16 steps in the drop); M3 is the grit (distortion into OTT); M4 a little room; M5 the sub; M6 shifts the formant; M7 speeds the growl LFO up; M8 widens the top.
- **Per section (build / drop / breakdown):** M1 rise / high / low; M2 low / wob8 / low; M3 mid / high / low; M4 mid / low / high
- **Pattern:** Bar 1 a long growl note, bar 2 1/16 stabs, answer with a sibling preset; wobble rate 1/8 with M7 low, 1/16 with M7 high.
- **Switch with:** Bass House Wob, Future House Bass, Garage Organ Bass
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

### Rolling DnB Bass

A rolling DnB bass: short reese notes with an envelope on the filter - groovy and tight.

- **Role:** bass (mid); **genres:** drum and bass, neurofunk, dubstep, techno, jungle
- **Range:** C1 to C2; **play:** Mono, long held notes and slow slides (portamento) - a reese moves by itself; two-note phrases an octave apart.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Detune, M3 Grit, M4 Space, M5 Sub, M6 Phase, M7 Rate, M8 Width. M1 opens the low-pass; M2 widens the detune (more beating); M3 the distortion; M5 the sub; M6 sweeps a phaser through it; M7 speeds up the movement.
- **Per section (build / drop / breakdown):** M1 rise / mid / low; M2 low / mid / low; M3 low / high / low; M6 low / wob4 / low
- **Pattern:** Whole and half notes with a slide into the downbeat; automate M1 slowly over 4 bars.
- **Switch with:** Classic Reese, Dark Reese, Phaser Reese, Grit Reese
- **Mix:** Sidechain it to the kick (a fast duck), keep everything under 120 Hz mono (the imager does it) and leave the sub to this patch or to a separate sub, not both.

## Lead

### Neon Supersaw

A massive 9-voice supersaw lead with a bright top and a wide hyper chorus - the festival lead.

- **Role:** lead (supersaw); **genres:** future bass, melodic dubstep, trance, edm, progressive house, hyperpop
- **Range:** C4 to C6; **play:** Mono or two-voice lines, held notes with slides between them; let long notes vibrate (wheel or pressure).
- **Voices:** mono (legato voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Vibrato, M3 Grit, M4 Space, M5 Glide, M6 Tone, M7 Rate, M8 Width. M1 opens the filter and the table; M2 the vibrato depth; M3 the drive; M4 delay and reverb; M5 the glide; M6 the tone.
- **Per section (build / drop / breakdown):** M1 rise / high / mid; M4 mid / low / high
- **Pattern:** The topline in the drop, an octave up in the last 8 bars.
- **Switch with:** Stadium Saw, Trance Supersaw, Big Room Lead
- **Mix:** High-pass below 150 Hz, a 1/8 dotted delay on long notes, sidechain lightly.

### Stadium Saw

A huge stadium supersaw: 16 voices, an octave-up layer, a long reverb.

- **Role:** lead (supersaw); **genres:** future bass, melodic dubstep, trance, edm, progressive house, hyperpop
- **Range:** C4 to C6; **play:** Mono or two-voice lines, held notes with slides between them; let long notes vibrate (wheel or pressure).
- **Voices:** mono (legato voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Vibrato, M3 Grit, M4 Space, M5 Glide, M6 Tone, M7 Rate, M8 Width. M1 opens the filter and the table; M2 the vibrato depth; M3 the drive; M4 delay and reverb; M5 the glide; M6 the tone.
- **Per section (build / drop / breakdown):** M1 rise / high / mid; M4 mid / low / high
- **Pattern:** The topline in the drop, an octave up in the last 8 bars.
- **Switch with:** Neon Supersaw, Trance Supersaw, Big Room Lead
- **Mix:** High-pass below 150 Hz, a 1/8 dotted delay on long notes, sidechain lightly.

### Trance Supersaw

A trance supersaw with a dotted delay - the classic uplifting lead.

- **Role:** lead (supersaw); **genres:** trance, progressive house, edm
- **Range:** C4 to C6; **play:** Mono or two-voice lines, held notes with slides between them; let long notes vibrate (wheel or pressure).
- **Voices:** mono (legato voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Vibrato, M3 Grit, M4 Space, M5 Glide, M6 Tone, M7 Rate, M8 Width. M1 opens the filter and the table; M2 the vibrato depth; M3 the drive; M4 delay and reverb; M5 the glide; M6 the tone.
- **Per section (build / drop / breakdown):** M1 rise / high / mid; M4 mid / low / high
- **Pattern:** The topline in the drop, an octave up in the last 8 bars.
- **Switch with:** Neon Supersaw, Stadium Saw, Big Room Lead
- **Mix:** High-pass below 150 Hz, a 1/8 dotted delay on long notes, sidechain lightly.

### Big Room Lead

A big room lead: detuned saws an octave apart, a pitch blip and hard drive - short, loud riffs.

- **Role:** lead (supersaw); **genres:** big room, edm, festival trap, hardstyle
- **Range:** C4 to C6; **play:** Mono or two-voice lines, held notes with slides between them; let long notes vibrate (wheel or pressure).
- **Voices:** mono (legato voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Vibrato, M3 Grit, M4 Space, M5 Glide, M6 Tone, M7 Rate, M8 Width. M1 opens the filter and the table; M2 the vibrato depth; M3 the drive; M4 delay and reverb; M5 the glide; M6 the tone.
- **Per section (build / drop / breakdown):** M1 rise / high / mid; M4 mid / low / high
- **Pattern:** The topline in the drop, an octave up in the last 8 bars.
- **Switch with:** Neon Supersaw, Stadium Saw, Trance Supersaw
- **Mix:** High-pass below 150 Hz, a 1/8 dotted delay on long notes, sidechain lightly.

### Glass Screech

A glassy screech lead: a mirror-warped screech table (a high formant) under a bright low-pass - for dubstep and riddim leads.

- **Role:** lead (screech); **genres:** dubstep, riddim, brostep, drum and bass
- **Range:** C4 to C5; **play:** Mono, short screams of 1/16 notes with pitch bends; answer the bass.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Vibrato, M3 Grit, M4 Space, M5 Glide, M6 Tone, M7 Rate, M8 Width. M1 opens the filter and the table; M2 the vibrato depth; M3 the drive; M4 delay and reverb; M5 the glide; M6 the tone.
- **Per section (build / drop / breakdown):** M1 rise / high / mid; M4 mid / low / high
- **Pattern:** The topline in the drop, an octave up in the last 8 bars.
- **Switch with:** Laser Screech, Siren Screech
- **Mix:** High-pass below 150 Hz, a 1/8 dotted delay on long notes, sidechain lightly.

### Laser Screech

A laser screech: a pitch envelope dives from above into each note.

- **Role:** lead (screech); **genres:** dubstep, riddim, brostep, drum and bass
- **Range:** C4 to C5; **play:** Mono, short screams of 1/16 notes with pitch bends; answer the bass.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Vibrato, M3 Grit, M4 Space, M5 Glide, M6 Tone, M7 Rate, M8 Width. M1 opens the filter and the table; M2 the vibrato depth; M3 the drive; M4 delay and reverb; M5 the glide; M6 the tone.
- **Per section (build / drop / breakdown):** M1 rise / high / mid; M4 mid / low / high
- **Pattern:** The topline in the drop, an octave up in the last 8 bars.
- **Switch with:** Glass Screech, Siren Screech
- **Mix:** High-pass below 150 Hz, a 1/8 dotted delay on long notes, sidechain lightly.

### Siren Screech

A siren screech that rises and falls with a slow LFO on the pitch.

- **Role:** lead (screech); **genres:** dubstep, riddim, brostep, drum and bass
- **Range:** C4 to C5; **play:** Mono, short screams of 1/16 notes with pitch bends; answer the bass.
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Vibrato, M3 Grit, M4 Space, M5 Glide, M6 Tone, M7 Rate, M8 Width. M1 opens the filter and the table; M2 the vibrato depth; M3 the drive; M4 delay and reverb; M5 the glide; M6 the tone.
- **Per section (build / drop / breakdown):** M1 rise / high / mid; M4 mid / low / high
- **Pattern:** The topline in the drop, an octave up in the last 8 bars.
- **Switch with:** Glass Screech, Laser Screech
- **Mix:** High-pass below 150 Hz, a 1/8 dotted delay on long notes, sidechain lightly.

### Brass Lead

A synth brass lead: the brass swell table opened by a slow envelope - bold and warm.

- **Role:** lead (brass); **genres:** future bass, melodic dubstep, trance, edm, progressive house, hyperpop
- **Range:** C4 to C6; **play:** Mono or two-voice lines, held notes with slides between them; let long notes vibrate (wheel or pressure).
- **Voices:** mono (legato voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Vibrato, M3 Grit, M4 Space, M5 Glide, M6 Tone, M7 Rate, M8 Width. M1 opens the filter and the table; M2 the vibrato depth; M3 the drive; M4 delay and reverb; M5 the glide; M6 the tone.
- **Per section (build / drop / breakdown):** M1 rise / high / mid; M4 mid / low / high
- **Pattern:** The topline in the drop, an octave up in the last 8 bars.
- **Switch with:** Hard Brass
- **Mix:** High-pass below 150 Hz, a 1/8 dotted delay on long notes, sidechain lightly.

### Hard Brass

A hard brass stab lead: a fast swell, drive and OTT - for big room and festival trap.

- **Role:** lead (brass); **genres:** big room, festival trap, edm, dubstep
- **Range:** C4 to C6; **play:** Mono or two-voice lines, held notes with slides between them; let long notes vibrate (wheel or pressure).
- **Voices:** mono (legato voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Vibrato, M3 Grit, M4 Space, M5 Glide, M6 Tone, M7 Rate, M8 Width. M1 opens the filter and the table; M2 the vibrato depth; M3 the drive; M4 delay and reverb; M5 the glide; M6 the tone.
- **Per section (build / drop / breakdown):** M1 rise / high / mid; M4 mid / low / high
- **Pattern:** The topline in the drop, an octave up in the last 8 bars.
- **Switch with:** Brass Lead
- **Mix:** High-pass below 150 Hz, a 1/8 dotted delay on long notes, sidechain lightly.

### Pluck Lead

A plucky lead: a quick filter envelope, a short decay and a dotted delay - melodies that ring.

- **Role:** lead (pluck lead); **genres:** future bass, melodic dubstep, trance, edm, progressive house, hyperpop
- **Range:** C4 to C6; **play:** Mono or two-voice lines, held notes with slides between them; let long notes vibrate (wheel or pressure).
- **Voices:** mono (legato voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Vibrato, M3 Grit, M4 Space, M5 Glide, M6 Tone, M7 Rate, M8 Width. M1 opens the filter and the table; M2 the vibrato depth; M3 the drive; M4 delay and reverb; M5 the glide; M6 the tone.
- **Per section (build / drop / breakdown):** M1 rise / high / mid; M4 mid / low / high
- **Pattern:** The topline in the drop, an octave up in the last 8 bars.
- **Mix:** High-pass below 150 Hz, a 1/8 dotted delay on long notes, sidechain lightly.

### Chip Lead

A chiptune lead: 8-bit pulses with a fast vibrato - for hyperpop and chip-step.

- **Role:** lead (chip); **genres:** hyperpop, chiptune, kawaii, future bass
- **Range:** C4 to C6; **play:** Mono or two-voice lines, held notes with slides between them; let long notes vibrate (wheel or pressure).
- **Voices:** mono (legato voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Vibrato, M3 Grit, M4 Space, M5 Glide, M6 Tone, M7 Rate, M8 Width. M1 opens the filter and the table; M2 the vibrato depth; M3 the drive; M4 delay and reverb; M5 the glide; M6 the tone.
- **Per section (build / drop / breakdown):** M1 rise / high / mid; M4 mid / low / high
- **Pattern:** The topline in the drop, an octave up in the last 8 bars.
- **Mix:** High-pass below 150 Hz, a 1/8 dotted delay on long notes, sidechain lightly.

### Saw Wail

A wailing mono saw lead with portamento and a resonant ladder - singing and expressive.

- **Role:** lead (lead); **genres:** future bass, melodic dubstep, trance, edm, progressive house, hyperpop
- **Range:** C4 to C6; **play:** Mono or two-voice lines, held notes with slides between them; let long notes vibrate (wheel or pressure).
- **Voices:** mono (mono voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Vibrato, M3 Grit, M4 Space, M5 Glide, M6 Tone, M7 Rate, M8 Width. M1 opens the filter and the table; M2 the vibrato depth; M3 the drive; M4 delay and reverb; M5 the glide; M6 the tone.
- **Per section (build / drop / breakdown):** M1 rise / high / mid; M4 mid / low / high
- **Pattern:** The topline in the drop, an octave up in the last 8 bars.
- **Mix:** High-pass below 150 Hz, a 1/8 dotted delay on long notes, sidechain lightly.

### Vowel Lead

A talking lead that sings vowels: the formant filter follows the mod wheel and pressure.

- **Role:** lead (talk); **genres:** future bass, melodic dubstep, trance, edm, progressive house, hyperpop
- **Range:** C4 to C6; **play:** Mono or two-voice lines, held notes with slides between them; let long notes vibrate (wheel or pressure).
- **Voices:** mono (legato voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Vibrato, M3 Grit, M4 Space, M5 Glide, M6 Tone, M7 Rate, M8 Width. M1 opens the filter and the table; M2 the vibrato depth; M3 the drive; M4 delay and reverb; M5 the glide; M6 the tone.
- **Per section (build / drop / breakdown):** M1 rise / high / mid; M4 mid / low / high
- **Pattern:** The topline in the drop, an octave up in the last 8 bars.
- **Mix:** High-pass below 150 Hz, a 1/8 dotted delay on long notes, sidechain lightly.

### FM Bell Lead

A bright FM bell lead for melodic hooks - a sparkly attack and a singing tail.

- **Role:** lead (bell); **genres:** future bass, melodic dubstep, trance, edm, progressive house, hyperpop
- **Range:** C4 to C6; **play:** Mono or two-voice lines, held notes with slides between them; let long notes vibrate (wheel or pressure).
- **Voices:** mono (legato voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Vibrato, M3 Grit, M4 Space, M5 Glide, M6 Tone, M7 Rate, M8 Width. M1 opens the filter and the table; M2 the vibrato depth; M3 the drive; M4 delay and reverb; M5 the glide; M6 the tone.
- **Per section (build / drop / breakdown):** M1 rise / high / mid; M4 mid / low / high
- **Pattern:** The topline in the drop, an octave up in the last 8 bars.
- **Mix:** High-pass below 150 Hz, a 1/8 dotted delay on long notes, sidechain lightly.

### Hoover Lead

A hoover lead: wide, pitch-dipping, detuned saw octaves - rave energy.

- **Role:** lead (lead); **genres:** hardstyle, rave, drum and bass, techno, edm
- **Range:** C4 to C6; **play:** Mono or two-voice lines, held notes with slides between them; let long notes vibrate (wheel or pressure).
- **Voices:** mono (legato voice: one note at a time; for basslines, leads and single lines, never chords)
- **Macros:** M1 Open, M2 Vibrato, M3 Grit, M4 Space, M5 Glide, M6 Tone, M7 Rate, M8 Width. M1 opens the filter and the table; M2 the vibrato depth; M3 the drive; M4 delay and reverb; M5 the glide; M6 the tone.
- **Per section (build / drop / breakdown):** M1 rise / high / mid; M4 mid / low / high
- **Pattern:** The topline in the drop, an octave up in the last 8 bars.
- **Mix:** High-pass below 150 Hz, a 1/8 dotted delay on long notes, sidechain lightly.

## Chords

### Future Chord Swell

The future-bass chord: a detuned saw and pulse stack that swells open through the filter, wide and sidechained.

- **Role:** chord (chord); **genres:** future bass, melodic dubstep, edm, progressive house, kawaii, hyperpop
- **Range:** C3 to C5; **play:** Polyphonic chords (four or five notes, open voicings), in rhythmic stabs or held with the sidechain pumping them.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Open, M2 Swell, M3 Grit, M4 Space, M5 Detune, M6 Shimmer, M7 Wobble, M8 Width. M1 opens the low-pass (the future-bass swell in a build); M2 a volume swell per chord; M3 saturation; M4 reverb; M5 the unison detune; M6 the octave on top; M7 the filter wobble; M8 the width.
- **Per section (build / drop / breakdown):** M1 rise / high / mid; M4 mid / low / high; M7 low / wob8 / low
- **Pattern:** Off-beat 1/8 stabs or held chords with a hard sidechain; 1/16 rolls before the drop; pitch the last chord down.
- **Switch with:** Wobble Chords
- **Mix:** Heavy sidechain from the kick, high-pass at 120 Hz, wide (the imager keeps the low mono).

### Kawaii Chords

Sweet, bright future-bass chords with a bell octave and a chip pulse layer.

- **Role:** chord (chord); **genres:** future bass, melodic dubstep, edm, progressive house, kawaii, hyperpop
- **Range:** C3 to C5; **play:** Polyphonic chords (four or five notes, open voicings), in rhythmic stabs or held with the sidechain pumping them.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Open, M2 Swell, M3 Grit, M4 Space, M5 Detune, M6 Shimmer, M7 Wobble, M8 Width. M1 opens the low-pass (the future-bass swell in a build); M2 a volume swell per chord; M3 saturation; M4 reverb; M5 the unison detune; M6 the octave on top; M7 the filter wobble; M8 the width.
- **Per section (build / drop / breakdown):** M1 rise / high / mid; M4 mid / low / high; M7 low / wob8 / low
- **Pattern:** Off-beat 1/8 stabs or held chords with a hard sidechain; 1/16 rolls before the drop; pitch the last chord down.
- **Mix:** Heavy sidechain from the kick, high-pass at 120 Hz, wide (the imager keeps the low mono).

### Wobble Chords

Future-bass chords with a filter wobble on 1/8 triplets - the vocal-chop-like chord movement.

- **Role:** chord (chord); **genres:** future bass, melodic dubstep, edm, progressive house, kawaii, hyperpop
- **Range:** C3 to C5; **play:** Polyphonic chords (four or five notes, open voicings), in rhythmic stabs or held with the sidechain pumping them.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Open, M2 Swell, M3 Grit, M4 Space, M5 Detune, M6 Shimmer, M7 Wobble, M8 Width. M1 opens the low-pass (the future-bass swell in a build); M2 a volume swell per chord; M3 saturation; M4 reverb; M5 the unison detune; M6 the octave on top; M7 the filter wobble; M8 the width.
- **Per section (build / drop / breakdown):** M1 rise / high / mid; M4 mid / low / high; M7 low / wob8 / low
- **Pattern:** Off-beat 1/8 stabs or held chords with a hard sidechain; 1/16 rolls before the drop; pitch the last chord down.
- **Switch with:** Future Chord Swell
- **Mix:** Heavy sidechain from the kick, high-pass at 120 Hz, wide (the imager keeps the low mono).

### Supersaw Stab

A short supersaw stab: a plucky envelope, a big unison - for house and progressive chords.

- **Role:** chord (stab); **genres:** progressive house, big room, edm, house, trance
- **Range:** C3 to C5; **play:** Polyphonic chords (four or five notes, open voicings), in rhythmic stabs or held with the sidechain pumping them.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Open, M2 Swell, M3 Grit, M4 Space, M5 Detune, M6 Shimmer, M7 Wobble, M8 Width. M1 opens the low-pass (the future-bass swell in a build); M2 a volume swell per chord; M3 saturation; M4 reverb; M5 the unison detune; M6 the octave on top; M7 the filter wobble; M8 the width.
- **Per section (build / drop / breakdown):** M1 rise / high / mid; M4 mid / low / high; M7 low / wob8 / low
- **Pattern:** Off-beat 1/8 stabs or held chords with a hard sidechain; 1/16 rolls before the drop; pitch the last chord down.
- **Switch with:** Detroit Stab, Brass Chord Stab
- **Mix:** Heavy sidechain from the kick, high-pass at 120 Hz, wide (the imager keeps the low mono).

### Detroit Stab

A dub-techno style chord stab: the organ table, short and filtered, with a delay.

- **Role:** chord (stab); **genres:** deep house, techno, house
- **Range:** C3 to C5; **play:** Polyphonic chords (four or five notes, open voicings), in rhythmic stabs or held with the sidechain pumping them.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Open, M2 Swell, M3 Grit, M4 Space, M5 Detune, M6 Shimmer, M7 Wobble, M8 Width. M1 opens the low-pass (the future-bass swell in a build); M2 a volume swell per chord; M3 saturation; M4 reverb; M5 the unison detune; M6 the octave on top; M7 the filter wobble; M8 the width.
- **Per section (build / drop / breakdown):** M1 rise / high / mid; M4 mid / low / high; M7 low / wob8 / low
- **Pattern:** Off-beat 1/8 stabs or held chords with a hard sidechain; 1/16 rolls before the drop; pitch the last chord down.
- **Switch with:** Supersaw Stab, Brass Chord Stab
- **Mix:** Heavy sidechain from the kick, high-pass at 120 Hz, wide (the imager keeps the low mono).

### Vocal Chord

Chords that sing: choir and vowel tables under a formant filter - human, airy chords.

- **Role:** chord (chord); **genres:** future bass, melodic dubstep, edm, progressive house, kawaii, hyperpop
- **Range:** C3 to C5; **play:** Polyphonic chords (four or five notes, open voicings), in rhythmic stabs or held with the sidechain pumping them.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Open, M2 Swell, M3 Grit, M4 Space, M5 Detune, M6 Shimmer, M7 Wobble, M8 Width. M1 opens the low-pass (the future-bass swell in a build); M2 a volume swell per chord; M3 saturation; M4 reverb; M5 the unison detune; M6 the octave on top; M7 the filter wobble; M8 the width.
- **Per section (build / drop / breakdown):** M1 rise / high / mid; M4 mid / low / high; M7 low / wob8 / low
- **Pattern:** Off-beat 1/8 stabs or held chords with a hard sidechain; 1/16 rolls before the drop; pitch the last chord down.
- **Mix:** Heavy sidechain from the kick, high-pass at 120 Hz, wide (the imager keeps the low mono).

### Glass Chord

Glassy, thin chords: the glass table, high-passed, with a long plate - for melodic intros.

- **Role:** chord (chord); **genres:** future bass, melodic dubstep, edm, progressive house, kawaii, hyperpop
- **Range:** C3 to C5; **play:** Polyphonic chords (four or five notes, open voicings), in rhythmic stabs or held with the sidechain pumping them.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Open, M2 Swell, M3 Grit, M4 Space, M5 Detune, M6 Shimmer, M7 Wobble, M8 Width. M1 opens the low-pass (the future-bass swell in a build); M2 a volume swell per chord; M3 saturation; M4 reverb; M5 the unison detune; M6 the octave on top; M7 the filter wobble; M8 the width.
- **Per section (build / drop / breakdown):** M1 rise / high / mid; M4 mid / low / high; M7 low / wob8 / low
- **Pattern:** Off-beat 1/8 stabs or held chords with a hard sidechain; 1/16 rolls before the drop; pitch the last chord down.
- **Mix:** Heavy sidechain from the kick, high-pass at 120 Hz, wide (the imager keeps the low mono).

### Brass Chord Stab

Big brass chord stabs that swell: the brass table opened by the envelope.

- **Role:** chord (brass); **genres:** future bass, melodic dubstep, edm, progressive house, kawaii, hyperpop
- **Range:** C3 to C5; **play:** Polyphonic chords (four or five notes, open voicings), in rhythmic stabs or held with the sidechain pumping them.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Open, M2 Swell, M3 Grit, M4 Space, M5 Detune, M6 Shimmer, M7 Wobble, M8 Width. M1 opens the low-pass (the future-bass swell in a build); M2 a volume swell per chord; M3 saturation; M4 reverb; M5 the unison detune; M6 the octave on top; M7 the filter wobble; M8 the width.
- **Per section (build / drop / breakdown):** M1 rise / high / mid; M4 mid / low / high; M7 low / wob8 / low
- **Pattern:** Off-beat 1/8 stabs or held chords with a hard sidechain; 1/16 rolls before the drop; pitch the last chord down.
- **Switch with:** Supersaw Stab, Detroit Stab
- **Mix:** Heavy sidechain from the kick, high-pass at 120 Hz, wide (the imager keeps the low mono).

### Reese Chords

Dark detuned reese chords for melodic DnB and halftime - beating and moody.

- **Role:** chord (chord); **genres:** drum and bass, halftime, melodic dubstep
- **Range:** C3 to C5; **play:** Polyphonic chords (four or five notes, open voicings), in rhythmic stabs or held with the sidechain pumping them.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Open, M2 Swell, M3 Grit, M4 Space, M5 Detune, M6 Shimmer, M7 Wobble, M8 Width. M1 opens the low-pass (the future-bass swell in a build); M2 a volume swell per chord; M3 saturation; M4 reverb; M5 the unison detune; M6 the octave on top; M7 the filter wobble; M8 the width.
- **Per section (build / drop / breakdown):** M1 rise / high / mid; M4 mid / low / high; M7 low / wob8 / low
- **Pattern:** Off-beat 1/8 stabs or held chords with a hard sidechain; 1/16 rolls before the drop; pitch the last chord down.
- **Mix:** Heavy sidechain from the kick, high-pass at 120 Hz, wide (the imager keeps the low mono).

### Lofi Keys

Soft electric-piano-like chords: the FM 1:1 table, a short decay, a warm filter.

- **Role:** chord (keys); **genres:** lofi, chillout, future bass, house
- **Range:** C3 to C5; **play:** Polyphonic chords (four or five notes, open voicings), in rhythmic stabs or held with the sidechain pumping them.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Open, M2 Swell, M3 Grit, M4 Space, M5 Detune, M6 Shimmer, M7 Wobble, M8 Width. M1 opens the low-pass (the future-bass swell in a build); M2 a volume swell per chord; M3 saturation; M4 reverb; M5 the unison detune; M6 the octave on top; M7 the filter wobble; M8 the width.
- **Per section (build / drop / breakdown):** M1 rise / high / mid; M4 mid / low / high; M7 low / wob8 / low
- **Pattern:** Off-beat 1/8 stabs or held chords with a hard sidechain; 1/16 rolls before the drop; pitch the last chord down.
- **Mix:** Heavy sidechain from the kick, high-pass at 120 Hz, wide (the imager keeps the low mono).

### Pluck Chords

Plucked future-bass chords: the chord stack with a short envelope - rhythmic and bright.

- **Role:** chord (chord); **genres:** future bass, melodic dubstep, edm, progressive house, kawaii, hyperpop
- **Range:** C3 to C5; **play:** Polyphonic chords (four or five notes, open voicings), in rhythmic stabs or held with the sidechain pumping them.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Open, M2 Swell, M3 Grit, M4 Space, M5 Detune, M6 Shimmer, M7 Wobble, M8 Width. M1 opens the low-pass (the future-bass swell in a build); M2 a volume swell per chord; M3 saturation; M4 reverb; M5 the unison detune; M6 the octave on top; M7 the filter wobble; M8 the width.
- **Per section (build / drop / breakdown):** M1 rise / high / mid; M4 mid / low / high; M7 low / wob8 / low
- **Pattern:** Off-beat 1/8 stabs or held chords with a hard sidechain; 1/16 rolls before the drop; pitch the last chord down.
- **Mix:** Heavy sidechain from the kick, high-pass at 120 Hz, wide (the imager keeps the low mono).

## Pluck

### Crystal Pluck

A crystal pluck: the bright pluck-decay table with a bell octave - the future-bass arp sound.

- **Role:** pluck (pluck); **genres:** future bass, tropical house, progressive house, trance, edm, kawaii
- **Range:** C4 to C6; **play:** Fast melodic 1/8 and 1/16 lines, arpeggios over the chords; short notes.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Open, M2 Decay, M3 Grit, M4 Space, M5 Body, M6 Tone, M7 -, M8 Width. M1 opens the filter envelope; M2 lengthens the decay; M3 drive; M4 delay and reverb (more in breakdowns); M5 the body (lower oscillator); M6 the tone.
- **Per section (build / drop / breakdown):** M1 rise / high / mid; M4 mid / low / high
- **Pattern:** 1/16 arpeggio of the chord in the build, a 1/8 melody in the drop; delay synced to 1/8 dotted.
- **Mix:** High-pass at 200 Hz, a 1/8 dotted ping-pong delay, sidechain lightly.

### Tropical Pluck

A marimba-like tropical pluck: FM partials and a short decay.

- **Role:** pluck (pluck); **genres:** tropical house, future bass, pop, house
- **Range:** C4 to C6; **play:** Fast melodic 1/8 and 1/16 lines, arpeggios over the chords; short notes.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Open, M2 Decay, M3 Grit, M4 Space, M5 Body, M6 Tone, M7 -, M8 Width. M1 opens the filter envelope; M2 lengthens the decay; M3 drive; M4 delay and reverb (more in breakdowns); M5 the body (lower oscillator); M6 the tone.
- **Per section (build / drop / breakdown):** M1 rise / high / mid; M4 mid / low / high
- **Pattern:** 1/16 arpeggio of the chord in the build, a 1/8 melody in the drop; delay synced to 1/8 dotted.
- **Mix:** High-pass at 200 Hz, a 1/8 dotted ping-pong delay, sidechain lightly.

### Saw Pluck

A classic saw pluck: unison saws through a 24 dB filter envelope - progressive house and trance.

- **Role:** pluck (pluck); **genres:** progressive house, trance, edm, big room
- **Range:** C4 to C6; **play:** Fast melodic 1/8 and 1/16 lines, arpeggios over the chords; short notes.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Open, M2 Decay, M3 Grit, M4 Space, M5 Body, M6 Tone, M7 -, M8 Width. M1 opens the filter envelope; M2 lengthens the decay; M3 drive; M4 delay and reverb (more in breakdowns); M5 the body (lower oscillator); M6 the tone.
- **Per section (build / drop / breakdown):** M1 rise / high / mid; M4 mid / low / high
- **Pattern:** 1/16 arpeggio of the chord in the build, a 1/8 melody in the drop; delay synced to 1/8 dotted.
- **Mix:** High-pass at 200 Hz, a 1/8 dotted ping-pong delay, sidechain lightly.

### Kalimba Pluck

A soft kalimba-like pluck from glass partials - gentle and wooden.

- **Role:** pluck (pluck); **genres:** future bass, tropical house, progressive house, trance, edm, kawaii
- **Range:** C4 to C6; **play:** Fast melodic 1/8 and 1/16 lines, arpeggios over the chords; short notes.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Open, M2 Decay, M3 Grit, M4 Space, M5 Body, M6 Tone, M7 -, M8 Width. M1 opens the filter envelope; M2 lengthens the decay; M3 drive; M4 delay and reverb (more in breakdowns); M5 the body (lower oscillator); M6 the tone.
- **Per section (build / drop / breakdown):** M1 rise / high / mid; M4 mid / low / high
- **Pattern:** 1/16 arpeggio of the chord in the build, a 1/8 melody in the drop; delay synced to 1/8 dotted.
- **Mix:** High-pass at 200 Hz, a 1/8 dotted ping-pong delay, sidechain lightly.

### Chip Pluck

An 8-bit pluck: duty-cycle pulses, very short - for hyperpop arps.

- **Role:** pluck (pluck); **genres:** hyperpop, chiptune, kawaii
- **Range:** C4 to C6; **play:** Fast melodic 1/8 and 1/16 lines, arpeggios over the chords; short notes.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Open, M2 Decay, M3 Grit, M4 Space, M5 Body, M6 Tone, M7 -, M8 Width. M1 opens the filter envelope; M2 lengthens the decay; M3 drive; M4 delay and reverb (more in breakdowns); M5 the body (lower oscillator); M6 the tone.
- **Per section (build / drop / breakdown):** M1 rise / high / mid; M4 mid / low / high
- **Pattern:** 1/16 arpeggio of the chord in the build, a 1/8 melody in the drop; delay synced to 1/8 dotted.
- **Mix:** High-pass at 200 Hz, a 1/8 dotted ping-pong delay, sidechain lightly.

### Water Pluck

A watery pluck: a phaser filter and a pitch drop make each note a drop of water.

- **Role:** pluck (pluck); **genres:** future bass, tropical house, progressive house, trance, edm, kawaii
- **Range:** C4 to C6; **play:** Fast melodic 1/8 and 1/16 lines, arpeggios over the chords; short notes.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Open, M2 Decay, M3 Grit, M4 Space, M5 Body, M6 Tone, M7 -, M8 Width. M1 opens the filter envelope; M2 lengthens the decay; M3 drive; M4 delay and reverb (more in breakdowns); M5 the body (lower oscillator); M6 the tone.
- **Per section (build / drop / breakdown):** M1 rise / high / mid; M4 mid / low / high
- **Pattern:** 1/16 arpeggio of the chord in the build, a 1/8 melody in the drop; delay synced to 1/8 dotted.
- **Mix:** High-pass at 200 Hz, a 1/8 dotted ping-pong delay, sidechain lightly.

### Formant Pluck

A vocal pluck: the formant pulse table opened by the envelope - like a chopped vocal.

- **Role:** pluck (pluck); **genres:** future bass, tropical house, progressive house, trance, edm, kawaii
- **Range:** C4 to C6; **play:** Fast melodic 1/8 and 1/16 lines, arpeggios over the chords; short notes.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Open, M2 Decay, M3 Grit, M4 Space, M5 Body, M6 Tone, M7 -, M8 Width. M1 opens the filter envelope; M2 lengthens the decay; M3 drive; M4 delay and reverb (more in breakdowns); M5 the body (lower oscillator); M6 the tone.
- **Per section (build / drop / breakdown):** M1 rise / high / mid; M4 mid / low / high
- **Pattern:** 1/16 arpeggio of the chord in the build, a 1/8 melody in the drop; delay synced to 1/8 dotted.
- **Mix:** High-pass at 200 Hz, a 1/8 dotted ping-pong delay, sidechain lightly.

### Deep Pluck

A deep pluck for the low mids: a short body that works as a bass pluck in future bass and house.

- **Role:** pluck (pluck); **genres:** future bass, house, bass house
- **Range:** C2 to C4; **play:** Fast melodic 1/8 and 1/16 lines, arpeggios over the chords; short notes.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Open, M2 Decay, M3 Grit, M4 Space, M5 Body, M6 Tone, M7 -, M8 Width. M1 opens the filter envelope; M2 lengthens the decay; M3 drive; M4 delay and reverb (more in breakdowns); M5 the body (lower oscillator); M6 the tone.
- **Per section (build / drop / breakdown):** M1 rise / high / mid; M4 mid / low / high
- **Pattern:** 1/16 arpeggio of the chord in the build, a 1/8 melody in the drop; delay synced to 1/8 dotted.
- **Mix:** High-pass at 200 Hz, a 1/8 dotted ping-pong delay, sidechain lightly.

## Pad

### Aurora Pad

An evolving pad: additive and vowel tables drifting under two slow LFOs in a long hall - ambient and lush.

- **Role:** pad (pad); **genres:** future bass, ambient, melodic dubstep, trance, chillout, progressive house
- **Range:** C3 to C5; **play:** Long held chords (a bar or more), slow changes; let the movement do the work.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Brightness, M2 Motion, M3 Grit, M4 Space, M5 Air, M6 Shimmer, M7 Rate, M8 Width. M1 brightness; M2 the motion (LFO into the table and the filter); M3 saturation; M4 space; M5 air (noise); M6 the shimmer octave; M7 the motion rate; M8 the width.
- **Per section (build / drop / breakdown):** M1 rise / mid / mid; M2 mid / low / high; M4 mid / low / high
- **Pattern:** Whole-bar chords in intros and breakdowns, under the drop very quietly or not at all.
- **Mix:** High-pass at 150-200 Hz, duck it under the drop or leave it out, wide.

### Wide Supersaw Pad

A wide supersaw pad with a slow attack - a big soft wall behind breakdowns.

- **Role:** pad (pad); **genres:** future bass, ambient, melodic dubstep, trance, chillout, progressive house
- **Range:** C3 to C5; **play:** Long held chords (a bar or more), slow changes; let the movement do the work.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Brightness, M2 Motion, M3 Grit, M4 Space, M5 Air, M6 Shimmer, M7 Rate, M8 Width. M1 brightness; M2 the motion (LFO into the table and the filter); M3 saturation; M4 space; M5 air (noise); M6 the shimmer octave; M7 the motion rate; M8 the width.
- **Per section (build / drop / breakdown):** M1 rise / mid / mid; M2 mid / low / high; M4 mid / low / high
- **Pattern:** Whole-bar chords in intros and breakdowns, under the drop very quietly or not at all.
- **Mix:** High-pass at 150-200 Hz, duck it under the drop or leave it out, wide.

### Glass Choir Pad

A glassy choir pad: choir and glass tables, airy noise and a shimmer octave.

- **Role:** pad (pad); **genres:** future bass, ambient, melodic dubstep, trance, chillout, progressive house
- **Range:** C3 to C5; **play:** Long held chords (a bar or more), slow changes; let the movement do the work.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Brightness, M2 Motion, M3 Grit, M4 Space, M5 Air, M6 Shimmer, M7 Rate, M8 Width. M1 brightness; M2 the motion (LFO into the table and the filter); M3 saturation; M4 space; M5 air (noise); M6 the shimmer octave; M7 the motion rate; M8 the width.
- **Per section (build / drop / breakdown):** M1 rise / mid / mid; M2 mid / low / high; M4 mid / low / high
- **Pattern:** Whole-bar chords in intros and breakdowns, under the drop very quietly or not at all.
- **Mix:** High-pass at 150-200 Hz, duck it under the drop or leave it out, wide.

### Dark Drone Pad

A dark, slowly moving drone pad for intros and tension - low and wide.

- **Role:** pad (pad); **genres:** dubstep, drum and bass, ambient, techno
- **Range:** C2 to C4; **play:** Long held chords (a bar or more), slow changes; let the movement do the work.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Brightness, M2 Motion, M3 Grit, M4 Space, M5 Air, M6 Shimmer, M7 Rate, M8 Width. M1 brightness; M2 the motion (LFO into the table and the filter); M3 saturation; M4 space; M5 air (noise); M6 the shimmer octave; M7 the motion rate; M8 the width.
- **Per section (build / drop / breakdown):** M1 rise / mid / mid; M2 mid / low / high; M4 mid / low / high
- **Pattern:** Whole-bar chords in intros and breakdowns, under the drop very quietly or not at all.
- **Mix:** High-pass at 150-200 Hz, duck it under the drop or leave it out, wide.

### Breathing Pad

A pad that breathes: the level and the filter swell slowly with a sine LFO.

- **Role:** pad (pad); **genres:** future bass, ambient, melodic dubstep, trance, chillout, progressive house
- **Range:** C3 to C5; **play:** Long held chords (a bar or more), slow changes; let the movement do the work.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Brightness, M2 Motion, M3 Grit, M4 Space, M5 Air, M6 Shimmer, M7 Rate, M8 Width. M1 brightness; M2 the motion (LFO into the table and the filter); M3 saturation; M4 space; M5 air (noise); M6 the shimmer octave; M7 the motion rate; M8 the width.
- **Per section (build / drop / breakdown):** M1 rise / mid / mid; M2 mid / low / high; M4 mid / low / high
- **Pattern:** Whole-bar chords in intros and breakdowns, under the drop very quietly or not at all.
- **Mix:** High-pass at 150-200 Hz, duck it under the drop or leave it out, wide.

### Digital Pad

A digital, stepped pad: spectral noise and quantized tables - modern and glitchy.

- **Role:** pad (pad); **genres:** future bass, ambient, melodic dubstep, trance, chillout, progressive house
- **Range:** C3 to C5; **play:** Long held chords (a bar or more), slow changes; let the movement do the work.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Brightness, M2 Motion, M3 Grit, M4 Space, M5 Air, M6 Shimmer, M7 Rate, M8 Width. M1 brightness; M2 the motion (LFO into the table and the filter); M3 saturation; M4 space; M5 air (noise); M6 the shimmer octave; M7 the motion rate; M8 the width.
- **Per section (build / drop / breakdown):** M1 rise / mid / mid; M2 mid / low / high; M4 mid / low / high
- **Pattern:** Whole-bar chords in intros and breakdowns, under the drop very quietly or not at all.
- **Mix:** High-pass at 150-200 Hz, duck it under the drop or leave it out, wide.

### Organ Pad

A drawbar organ pad with a slow chorus - warm and gospel-tinged for future bass.

- **Role:** pad (pad); **genres:** future bass, ambient, melodic dubstep, trance, chillout, progressive house
- **Range:** C3 to C5; **play:** Long held chords (a bar or more), slow changes; let the movement do the work.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Brightness, M2 Motion, M3 Grit, M4 Space, M5 Air, M6 Shimmer, M7 Rate, M8 Width. M1 brightness; M2 the motion (LFO into the table and the filter); M3 saturation; M4 space; M5 air (noise); M6 the shimmer octave; M7 the motion rate; M8 the width.
- **Per section (build / drop / breakdown):** M1 rise / mid / mid; M2 mid / low / high; M4 mid / low / high
- **Pattern:** Whole-bar chords in intros and breakdowns, under the drop very quietly or not at all.
- **Mix:** High-pass at 150-200 Hz, duck it under the drop or leave it out, wide.

### Shimmer Pad

A shimmering pad: bell partials an octave up over a soft saw, long plate reverb and a slow pan.

- **Role:** pad (pad); **genres:** future bass, ambient, melodic dubstep, trance, chillout, progressive house
- **Range:** C3 to C5; **play:** Long held chords (a bar or more), slow changes; let the movement do the work.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Brightness, M2 Motion, M3 Grit, M4 Space, M5 Air, M6 Shimmer, M7 Rate, M8 Width. M1 brightness; M2 the motion (LFO into the table and the filter); M3 saturation; M4 space; M5 air (noise); M6 the shimmer octave; M7 the motion rate; M8 the width.
- **Per section (build / drop / breakdown):** M1 rise / mid / mid; M2 mid / low / high; M4 mid / low / high
- **Pattern:** Whole-bar chords in intros and breakdowns, under the drop very quietly or not at all.
- **Mix:** High-pass at 150-200 Hz, duck it under the drop or leave it out, wide.

## FX

### Noise Riser

A white-noise riser: band-passed noise and a detuned stack climbing as M1 goes up - automate M1 across the build.

- **Role:** fx (riser); **genres:** edm, dubstep, future bass, trance, drum and bass, house
- **Range:** C3 to C5; **play:** One long note across the build (4 or 8 bars), or a hit on the downbeat.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Rise, M2 Motion, M3 Grit, M4 Space, M5 Noise, M6 Pitch, M7 Rate, M8 Width. M1 is the rise itself (automate it 0 to 1 across the build); M2 the flutter; M3 grit; M4 space; M5 noise against tone; M6 the pitch sweep.
- **Per section (build / drop / breakdown):** M1 rise / low / low; M4 high / low / high
- **Pattern:** Start 8 bars before the drop, end on the downbeat; cut it dead or let the reverb tail ring.
- **Mix:** High-pass it, wide, and duck the music a little as it peaks.

### Pitch Riser

A pitch riser: a supersaw climbing two octaves with a flutter that speeds up.

- **Role:** fx (riser); **genres:** edm, dubstep, future bass, trance, drum and bass, house
- **Range:** C3 to C5; **play:** One long note across the build (4 or 8 bars), or a hit on the downbeat.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Rise, M2 Motion, M3 Grit, M4 Space, M5 Noise, M6 Pitch, M7 Rate, M8 Width. M1 is the rise itself (automate it 0 to 1 across the build); M2 the flutter; M3 grit; M4 space; M5 noise against tone; M6 the pitch sweep.
- **Per section (build / drop / breakdown):** M1 rise / low / low; M4 high / low / high
- **Pattern:** Start 8 bars before the drop, end on the downbeat; cut it dead or let the reverb tail ring.
- **Mix:** High-pass it, wide, and duck the music a little as it peaks.

### Siren FX

A siren: a sync-saw tone wailing up and down with a slow LFO - for builds and drops.

- **Role:** fx (riser); **genres:** edm, dubstep, future bass, trance, drum and bass, house
- **Range:** C3 to C5; **play:** One long note across the build (4 or 8 bars), or a hit on the downbeat.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Rise, M2 Motion, M3 Grit, M4 Space, M5 Noise, M6 Pitch, M7 Rate, M8 Width. M1 is the rise itself (automate it 0 to 1 across the build); M2 the flutter; M3 grit; M4 space; M5 noise against tone; M6 the pitch sweep.
- **Per section (build / drop / breakdown):** M1 rise / low / low; M4 high / low / high
- **Pattern:** Start 8 bars before the drop, end on the downbeat; cut it dead or let the reverb tail ring.
- **Mix:** High-pass it, wide, and duck the music a little as it peaks.

### Impact Drop

A downlifter impact: a big noisy stack that falls in pitch as it decays - play it on the downbeat of the drop.

- **Role:** fx (riser); **genres:** edm, dubstep, future bass, trance, drum and bass, house
- **Range:** C3 to C5; **play:** One long note across the build (4 or 8 bars), or a hit on the downbeat.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Rise, M2 Motion, M3 Grit, M4 Space, M5 Noise, M6 Pitch, M7 Rate, M8 Width. M1 is the rise itself (automate it 0 to 1 across the build); M2 the flutter; M3 grit; M4 space; M5 noise against tone; M6 the pitch sweep.
- **Per section (build / drop / breakdown):** M1 high / high / high; M4 high / high / high
- **Pattern:** Start 8 bars before the drop, end on the downbeat; cut it dead or let the reverb tail ring.
- **Mix:** High-pass it, wide, and duck the music a little as it peaks.

### Laser Zap

A laser zap: a fast pitch dive from high into the note - for fills and drops.

- **Role:** fx (riser); **genres:** edm, dubstep, future bass, trance, drum and bass, house
- **Range:** C3 to C5; **play:** One long note across the build (4 or 8 bars), or a hit on the downbeat.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Rise, M2 Motion, M3 Grit, M4 Space, M5 Noise, M6 Pitch, M7 Rate, M8 Width. M1 is the rise itself (automate it 0 to 1 across the build); M2 the flutter; M3 grit; M4 space; M5 noise against tone; M6 the pitch sweep.
- **Per section (build / drop / breakdown):** M1 mid / mid / mid
- **Pattern:** Start 8 bars before the drop, end on the downbeat; cut it dead or let the reverb tail ring.
- **Mix:** High-pass it, wide, and duck the music a little as it peaks.

### White Wash

A white-noise wash: filtered noise swelling and falling with a long reverb - for transitions out of a drop.

- **Role:** fx (riser); **genres:** edm, dubstep, future bass, trance, drum and bass, house
- **Range:** C3 to C5; **play:** One long note across the build (4 or 8 bars), or a hit on the downbeat.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Rise, M2 Motion, M3 Grit, M4 Space, M5 Noise, M6 Pitch, M7 Rate, M8 Width. M1 is the rise itself (automate it 0 to 1 across the build); M2 the flutter; M3 grit; M4 space; M5 noise against tone; M6 the pitch sweep.
- **Per section (build / drop / breakdown):** M1 rise / low / low; M4 high / low / high
- **Pattern:** Start 8 bars before the drop, end on the downbeat; cut it dead or let the reverb tail ring.
- **Mix:** High-pass it, wide, and duck the music a little as it peaks.

### Glitch Burst

A glitchy stutter: digital noise and a crushed table chopped by a 1/32 LFO - fills before the drop.

- **Role:** fx (riser); **genres:** edm, dubstep, future bass, trance, drum and bass, house
- **Range:** C3 to C5; **play:** One long note across the build (4 or 8 bars), or a hit on the downbeat.
- **Voices:** poly (plays chords and overlapping notes)
- **Macros:** M1 Rise, M2 Motion, M3 Grit, M4 Space, M5 Noise, M6 Pitch, M7 Rate, M8 Width. M1 is the rise itself (automate it 0 to 1 across the build); M2 the flutter; M3 grit; M4 space; M5 noise against tone; M6 the pitch sweep.
- **Per section (build / drop / breakdown):** M1 rise / mid / low; M2 high / high / low
- **Pattern:** Start 8 bars before the drop, end on the downbeat; cut it dead or let the reverb tail ring.
- **Mix:** High-pass it, wide, and duck the music a little as it peaks.
