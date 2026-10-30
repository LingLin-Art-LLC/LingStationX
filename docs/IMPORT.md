# Import: instruments, performance and production

The import dialog for MIDI files, FL Studio projects and tracker modules has two pages:

- **Parts.** Pick the plugin and sound for each part.
- **Production.** Set how the parts are played and what happens after the import.

At the bottom of both pages are the **PRODUCE WITH AI** switch, the status line, and Import / Cancel. Everything the import does is one undo step.

## Parts

Each part offers these plugins: Auto, the module's samples, the shared kit, a library drum sample, Ling Synth X, Membrane, Growl, Voice, Prism, **Ling Nova**, **Ling Chip**, **Ling Cinema**, **Sound recipe**, **Ling Sampler** and a SoundFont. The second list holds the chosen plugin's sounds, taken from the sound catalogue (below):

- **Nova, Prism, Growl, Chip and Cinema:** every preset, labelled and grouped by role: "Bass: Mid Growl", "Lead: ...", "Chords: ...", "Pad: ...", "Pluck / Keys: ...", "FX: ...". Nova's groups come from its presets' usage notes; the others' from `preset_info.tsv`. Your own presets (`instruments/User`) come first, as "User: name", under the instrument they were saved from.
- **Ling Synth X:** the General MIDI and Electronic GM sounds for the program, every Electronic GM and GM patch by name ("Electronic: Acid Bass", "GM: Violin") and the loose synth patches.
- **Ling Membrane:** every drum kit in `instruments` (the 20 `Kit_*.ling` kits, Ling Kit, Deep 808, Roomy, Tight Punchy).
- **Sound recipe:** every recipe in `assets/recipes` (and a user `recipes/` folder), grouped by role ("Bass: Riddim Gate A"). The part gets the recipe's instrument, its effect chain, its mix (level, width, mono low end), the duck under the kick and the automation over the sections. The part's notes stay as the file wrote them.
- **Ling Sampler:** a drum kit built from your sample folders, a kit for each drum folder found in them (for example "Drum kit: Drums/Kits/HQ Jazz Kit"), the FX one-shots in `samples/FX`, "A sample file you choose, played across the keys..." and "A drum kit from a folder you choose...". A sample kit gives each General MIDI drum key the folder's sample for that drum (kick, snare, closed and open hat, toms, crash, ride, clap, rim, percussion), so drum notes play the right drum.
- **SoundFont:** every `.sf2` / `.sf3` in `assets/soundfonts` by name, then "Choose a .sf2 file...".
- **Auto:** the module's samples, else the soundfont or the built-in GM sound; or "Pick by role and genre now", which runs the rules picker for that part and switches it to the sound it picks.

**Ask Qwen to choose** works in two steps:

1. Qwen names the genre.
2. It names a role for each part, such as "wobble bass", "supersaw lead" or "warm pad".

The engine then maps each role to a sound with `ai_import::choose_seeded` (each pick through `pick_full`), always to an entry of the catalogue:

- **Drums:** a Ling Membrane kit for the genre (`soundcat::kit_for`). The part's name decides first ("Brushes", "909", "808", "Amen", "Congas", "Metal" ...), then the genre: trap Kit Trap, hip hop Kit Boom Bap, lo-fi Kit LoFi, house, deep house and trance Kit House 909, techno and hardstyle Kit Techno Hard, drum and bass Kit Drum and Bass, dubstep and witch house Kit Industrial, jazz, folk and ambient Kit Brushes, rock Kit Rock, disco Kit Funk, hyperpop Kit Hyperpop, synthwave Kit New Wave, pop and chiptune Kit Electro 808. Orchestral and film music keep the soundfont's General MIDI kit.
- **Sound recipes** (`ai_import::recipe_for`): plucks, arps, pads, chord stabs, risers and atmospheres get a recipe when one is made for the genre (the recipe lists the genre, or a style of it). A bass gets one only when the part's name or the model's style word asks for the recipe's own style beyond the role ("Riddim", "Colour", "808", "Tearout" ...), and trap's sub bass gets the 808. Plain wobbles and growls stay on Nova or Growl. Never in jazz, rock, folk or orchestral. Two parts never get the same recipe.
- **Club genres** (dubstep, drum and bass, house, trance, hardstyle, hyperpop): a Ling Nova preset, picked by `novagen::pick_seeded` and rolled by a seed so each import differs. The pick is kept only if it plays the role in tune (`soundcat::pair_ok`).
- **Pop, synthwave, ambient, lo-fi, techno and film music:** a Nova preset only where the genre's Nova palette has one.
- **Jazz, rock, folk and orchestral:** never Nova. They keep acoustic or General MIDI sounds.
- **Everything else:** the genre's table, then the general table.

The genres are trance, house, deep house, techno, disco, hyperpop, witch house, lofi, ambient, pop, rock, jazz, cinematic, synthwave, drum and bass, dubstep, hardstyle, chiptune, orchestral, folk, **trap** and **hip hop**. Without the model, trap is guessed from the part names ("trap", "drill") or from half-time drums with rolling hats at 130 to 160 BPM, and hip hop from the names ("hip hop", "boom bap", "rap").

Every part's pick shows its reason under the lists, naming the source: "Qwen: drums - kit: Trap", "Rules: growl bass (guessed from name and range) - recipe: Riddim Gate A", "Qwen: wobble bass - Nova: Mid Growl". "Qwen" means the model named the role; "Rules" means the rules picker chose (no model, or Auto's "Pick by role and genre now").

The model's prompt (`soundcat::palette`) lists one candidate per role from the catalogue, the same pick the import would make, with its source: the genre's kit, a recipe, a Nova preset or a table patch. It stays short and only names sounds the role can use. For a club genre these are mostly Nova presets and recipes, and the worked example is a bass-music song (`daw_ai_example(genre)`).

If the model gives no role for a part, the part is guessed from its name, range and playing, using the same seeded pick. A build without the language model uses the same picker by its rules, with the genre guessed from the tempo, drums and harmony.

### Mono and poly parts

Every part's polyphony is measured from its notes (`polyphony.rs`). Small legato overlaps don't count: a note that runs into the next one by at most a 1/16 note, and by at most half its own length, is cut where the next one starts. Notes that start together are chord tones. A part is **poly** when two or more notes sound for at least 10% of the time something sounds, or when at least 8% of its onsets land on another sounding note. Otherwise it is **mono**.

- The prompt gives each part its voices, for example `voices: mono (one note at a time)` or `voices: poly (up to 4 notes at once, 95% of the time)`. The palette marks each Nova sound `[mono voice]` or `[poly voice]`, and the system prompt (`ai.ling`) tells Qwen not to give a bass or lead role to a poly part.
- The model's answer is checked. If it names a lead role for a part with chords of three or more notes, that role is dropped and the part is guessed instead.
- The picker gets the measured polyphony (`pick_full_part`, `nova_for_part`, `novagen::pick_for_part`, `recipe_for_part`). A chord part never gets a mono or legato Nova preset, or a Nova recipe on one, while a poly sound plays the role. For example, chords on a brass part get Brass Chord Stab instead of Brass Lead. A single line prefers a mono preset. The reason line names both voices, for example `(poly part, poly voice)`.
- The import has a final guard: after `daw_midi_import`, any Nova track whose notes are poly on a mono or legato voice gets `voice mode = poly`, and the status line counts these tracks. New AI Song, Make Medley and the import's Nova stage run the same guard (in `nova_dress`, and on Nova recipe tracks).

Ling Slicer is not offered in the import. A Slicer plays one slice per key, counting up from its root key, so General MIDI drum notes would trigger the wrong slices. Module samples already play through a Sampler, and the Sampler's kits map each drum by name.

### The sound catalogue

`soundcat::catalogue(roots)` is one list of every sound the import can choose. The dialog's lists, the rules picker, the Qwen picker and the model's prompt all read it, so a new preset, recipe, kit or SoundFont shows up without code changes. It is scanned again when one of the folders changes.

Each entry has:

- the dialog's plugin kind;
- its label as the dialog lists it;
- its own name and an alias (the name inside the file, or the recipe's id);
- the choice string the import takes;
- a role group: bass, lead, chords, pad, pluck, fx, drums, voice or any;
- the genres it is made for;
- its source (Nova, recipe, kit, Prism, Growl, Voice, Chip, Cinema, Synth X, Electronic GM, GM, User, sample kit, sample, SoundFont).

The picks round-trip: `daw_imp_pick` returns each part's kind, label, choice string and reason; the dialog finds the entry by its choice string (else by its label), and `daw_imp_choice(kind, label)` turns a label back into its choice string.

The choice strings `daw_midi_import` takes per part:

| Choice | Plays |
|---|---|
| `auto` / `""` | the module's samples, else the soundfont, else the built-in GM sound |
| `gm` | the built-in GM sound only |
| a `.ling` path | that patch |
| `kind:<plugin>` | the plugin with its default sound |
| `recipe:<id>` | the sound recipe (instrument, chain, mix, duck, automation); its space follows the 6th argument, the genre |
| `smpkit:<folder>` | a Sampler kit: each GM drum key gets the folder's sample for that drum (`smpkit:` = the sample folders) |
| `smpfile:<file>` | one sample in a Sampler, played across the keys from its detected root |
| `sf2:<file>` | that SoundFont's preset for the part's bank and program |
| `orig`, `kit`, `lib:<words>`, `kitlib:<words>`, `file:<file>`, `kitfile:<file>` | a tracker module's own samples, the shared kit, a library drum sample |

## Production page

### Performance

**Style** sets how the parts are played. It runs whether or not Produce is on, and with or without the AI.

| Style | What it does |
|---|---|
| Tight | A firm quantize (60%), velocities evened out, small accents |
| Natural | A light quantize, a small timing feel shared by all parts, gentle accents, a slight phrase arch |
| Live player | No quantize, one human timing feel for the whole band (the bass stays on the kick), accents, a phrase arch, rolled chords, plus the Articulator's lanes |
| Laid back | Off-beats and snares behind the beat, melodic parts slightly late, notes held a little longer |
| Pushed | Parts ahead of the kick, notes shortened, strong accents |
| Expressive | Big phrase arches and accents, rolled chords, the Articulator's lanes at full |
| Robotic | Every note on the 1/16 or triplet grid, one velocity |

Other controls in this group:

- **Amount** scales the style.
- **Feel** is the existing emotional arc (`daw_song_feel`), applied after the production.
- **Per part** (the right column) gives a part a style of its own, for example tight drums and laid-back keys.

### Production stages

**PRODUCE WITH AI** switches every stage on or off at once. Each stage also has its own switch.

| Stage | What it does |
|---|---|
| Analyse | Detects the key (stored as `song_key`) and the tempo, and tags sections on the ruler (intro, build, drop, breakdown and so on) using the arranger's section finder. Existing tags are kept. |
| Clean up | Removes duplicate notes. Cuts overlapping notes of the same key where the next one starts. Ends stuck notes at the part's next onset. Trims notes that run past their clip. Lengthens notes shorter than 1/64 beat. |
| Roles | Gives each track a mix role (drums, bass, lead, chords, pad, vocal, fx) for Mix AI. |
| Nova | Runs the Medley's Nova production on each Nova part: a song variant, story automation, sub and top layers, sibling presets trading drop bars, and a low cut and pump by role. |
| Ducking | In genres that pump, basses, pads, chords, plucks and leads duck under the kick through a Duck route, using novagen's Ducker settings. |
| Mix AI | Sets levels, pans, EQ, compressors and space in the background, then drives the master to the loudness target. |
| Master | Adds a Ling Master preset suited to the genre at the end of the master chain (see below). An existing Ling Master is kept. |

The Master stage picks these presets:

- Bass Music Slam: dubstep, drum and bass, hardstyle, trap
- Mono-Safe Club: house, techno
- Club Loud: trance, disco, hyperpop
- Lo-Fi Warmth: lo-fi
- Gentle Glue: ambient, film music, orchestral, jazz, folk
- Streaming Polish: everything else

Two more controls set the targets:

- **Genre** is the one Qwen heard, the guessed one, or one you choose. It drives the ducking, the Nova story, the mix space, the loudness and the master preset.
- **Loudness** is one of Mix AI's loudness presets. Auto uses the genre's target.

When the import finishes, the status line reports each stage, the same way Make Medley does. For example: "Produced as dubstep: analysed: A minor, 140 bpm, 6 sections (...); clean-up: ...; performance: live player at 70% ...; roles: ...; Nova: ...; ducking: ...; master: Ling Master "Bass Music Slam" ...; Feel: ...; Mix AI: N moves".

## Engine

| File | Contents |
|---|---|
| `ling-daw/src/soundcat.rs` | The sound catalogue (`catalogue`, `scan`, `find_sound`, `counts`), the role groups, the genre kits (`KITS`, `kit_for`), the sample-folder kits (`drum_folders`), the prompt's palette |
| `ling-daw/src/ai_import.rs` | The pickers: `choose_seeded`, `pick_full`, `recipe_for`, `resolve`, the genres and the genre guess |
| `ling-daw/src/importprod.rs` | Performance styles, clean-up, role words and mix roles, the master preset and mix style per genre |
| `ling-daw/src/api/import_api.rs` | `daw_imp_version` (2), `daw_imp_sounds(kind, roots)` (label, value, group, source per sound), `daw_imp_catalog(roots)` (counts per source), `daw_imp_choice(kind, label)`, `daw_imp_kit(genre, part name, bpm)`, `daw_imp_pick(path, reply, genre, seed)` (part, kind, label, value, why, role per part), `daw_imp_perf_styles`, `daw_imp_master_preset(genre)`, `daw_imp_mix_style(genre)` and `daw_imp_produce(first, count, genre, opts)` |
| `ling-daw/tests/import_catalog.rs` | The catalogue covers every source; drum parts get their genre's kit; recipes where they fit; every pick round-trips; `recipe:`, kit, `smpfile:` and `smpkit:` choices import in memory |
| `ling-daw/tests/import_produce.rs` | Imports `library/LingAITune.mid` in memory as dubstep and as jazz, produces it, and runs Mix AI |

`daw_imp_produce` takes options as `k=v;...`:

- `perf=<style>`, `amt=0..1`, and `parts=<style>|...` (one per track; `song` means the song's style)
- `seed=` and `loud=<preset index>`
- stage switches: `analyse`, `clean`, `roles`, `nova`, `duck`, `master`, each `0` or `1`

The function reuses `fix_api::sections_of`, `song_api::project_sections`, `nova_api::nova_dress`, `daw_artic_*`, `daw_duck_add`, `daw_mix_set_role` and `novagen::ducker`.

Mix AI itself (`daw_mix_style` / `start` / `poll` / `plan` / `apply`) is started by `midi_import_finish` (actions.ling) and finished by `imp_tick` in `jobs_tick`.

The test hook `imp.demo` opens the dialog on `library/LingAITune.mid`. `imp.demo:1` opens it on the Production page with Produce on. `imp.demo:2` runs the rules picker for the guessed genre, and `imp.demo:rules:<genre>` runs it for that genre. `imp.demo:rules:<genre>@<file>` does the same on another file (for example `imp.demo:rules:trap@library/midi/AlterOfFire.mid`, which has a drum part).

The `.ling` side asks `daw_imp_version()` once when the dialog opens. Below 2 (an older engine), the dialog keeps its old lists and picker and never calls the catalogue builtins.
