# LingStationX developer notes

LingStationX is a DAW written in **Ling** (the language in `../ling`). The audio engine is the native
`ling-daw` crate (`../ling/crates/ling-daw`), exposed to scripts as `daw_*` builtins. All UI is `.ling`
code in `ling/`, drawn with pixel builtins (`px_*`) and the original LingStation font.

Run:  `../ling/target/debug/ling.exe run --interp ling/main.ling` (from this folder)
Test harness (screenshots + scripted input): `python tools/shot.py out.png [crop=x0,y0,x1,y1] -- <app args>`; smoke test of every dialog/tab/menu: `python tools/smoke.py`; extra action for tests: `--do "4,import:C:/path/file.wav"`.

App args: `--shot N` (screenshot at frame N then exit) · `--tab T` (0 arranger, 1 parameters, 2 piano roll,
3 node editor, 4 performance) · `--play` · `--do "frame,action;..."` (run a `do_action` id at a frame) ·
`--drive "frame,x,y,down[,rdown];..."` (synthetic mouse, holds state until the next event) ·
`--scroll "frame,amount;..."`.  Example — click something and look:
`python tools/shot.py out.png -- --shot 30 --tab 3 --drive "10,400,300,0;11,400,300,1;12,400,300,0"`
(double-click = two press/release pairs within ~7 frames; frames are ~20 ms each.)

## Ling language gotchas (learned the hard way)

* No plain assignment: `x = x + 1` is a parse error, write `bind x = x + 1`. Never loop with a step that can be zero or negative (a bad value from `daw_*` getters did exactly that once).
* `daw_*` getters return numbers even for yes/no (`daw_audio_rec_active()` is `0`/`1`): `!daw_x()` never fires — compare `> 0.5`.
* `tools/shot.py` / `smoke.py` use the **debug** ling build by default; set `LING_BIN` to the release exe after `cargo build --release`.
* Test hook: `--do "3,set:recmode0=1"` sets a numeric state key (ticks the Audio record box).
* Numbers are all floats: write `1.0`, `0.0`. `bind x = ...` both declares and re-assigns (also inside `if`/`while`).
* No unary minus: write `0.0 - x`. No `+=`. `&&`, `||`, `!` exist and work inside `if` (this repo's ling patches the parser).
* Booleans: `mouse_down()`, `file_exists()`, `str_starts_with()`, `key_down()` return Bool — compare with `if f() { }`, NOT `> 0.5`.
  Our own `u_*` predicates return Bool; `daw_*` getters return numbers (0/1).
* **Reserved words in every supported language can't be identifiers** (e.g. `si`, `ok`, `can`, `fit`, `form`, `give`, `share`,
  `move`, `copy`, `stop`, `post`, `own`, `where`, `wait`, `again`, `maybe`, `choose`, `change`, `try`, `type`, `start` (entry point only!)).
  If you get `expected LBrace, got Ident`, `unexpected token RParen` etc. suspect a reserved word first.
* Functions are top-level only: `fn name(a, b) { ... return v }`. A function sees **globals defined in `main.ling`** (the `C_*`
  colour constants, `MENU_H`...) read-only, but NOT its caller's locals, and it cannot mutate caller variables. Lists are values.
  => **All shared state lives in the native store: `st_set(key, v)`, `st_get(key, default)`, `st_add`, `st_has`, and list helpers
  `st_lpush/st_lget/st_lset/st_llen/st_ldel/st_lclear`.** Keys are strings; prefix yours (`nd_`, `pf_`...).
* Modules: `use "file.ling"` (path relative to the importing file) imports **functions only**, not `bind` constants.
* `return` inside a nested `fn` ends the whole enclosing block — don't nest functions.
* Strings: `+` concatenates, `num_str(x)`, `to_number(s)`, `str_split`, `str_slice(s, start, LENGTH)` (third argument is a length, not an end index), `str_find(s, sub)` (index or -1),
  `str_len`, `str_upper/lower/trim/replace/starts_with/ends_with`. Lists: `[a, b]`, `list_get(l, i)`, `len(l)`, `list_push(l, x)` (returns new list).
* `println("a", x)` concatenates with no separator. Math: `floor ceil round abs min max sqrt pow sin cos log10 ...`. `rand()` 0..1.
* Errors come with a traceback only under `--interp` (the default JIT backend currently panics on this program — always use `--interp`).
* Text uses ling-ui-free vector font from `assets/font.ttf`: no glyph clipping — use `px_fit`/`g_text_fit` or `u_clip` regions.

## Native helpers added to ling for this app

Drawing (all colours are one packed number `r*65536+g*256+b`; optional last arg = alpha 0..1):
`px_rect(x,y,w,h,c[,a])` `px_outline(x,y,w,h,c[,a])` `px_rrect(x,y,w,h,radius,c[,a])` `px_rrect_outline(...)`
`px_hline(x,y,len,c[,a])` `px_vline(x,y,len,c[,a])` `px_line(x0,y0,x1,y1,c[,a])` (AA) `px_disc(cx,cy,r,c[,a])` `px_ring(cx,cy,r,c[,a])`
`px_theme(0|1)` (1 = Black colour scheme) `px_flat()` (called once at start) `px_text(font,x,y,size,c,text)` `px_fit(font,size,maxw,text)` `px_clip(x,y,w,h)` / `px_unclip()` `px_color(c)` then `draw_poly([x0,y0,x1,y1,...])`.
Files/dialogs: `fs_list(dir)` -> flat `[name, isdir, size, ...]`, `fs_join fs_parent fs_home fs_cwd fs_mkdir fs_copy fs_delete fs_reveal fs_is_dir`,
`dlg_open(title,"ext,ext")` `dlg_save(title,"ext","default.name")` `dlg_folder(title)` -> path or "".
Ling builtins used: `mouse_x/mouse_y/mouse_down/mouse_down_right/mouse_down_middle/mouse_scroll`, `key_down("a")`, `key_pressed("space")`,
`get_width/get_height`, `time_now`, `read_file/write_file/file_exists`, `screenshot(name)`.

## App helper library (ling/)

`core.ling` — input & widgets. Per-frame input is read with `u_mx() u_my() u_down() u_pressed() u_released() u_rpressed() u_double()
u_shift() u_ctrl() u_scroll()`. Hit-test with `u_hot(x,y,w,h)` (respects overlays/clip). Active-widget id: `u_active()/u_set_active(id)`.
Colours: `c_rgb c_mix c_tint c_pal(i)` (ROYGBIV palette) `c_track(t)` (track colour). Text: `g_text(x,y,size,c,s)` `g_text_c` `g_text_r` `g_text_fit(x,y,maxw,size,c,s)`
`g_text_w(size,s)`. Shapes: `g_rect g_rect_a g_frame g_rrect g_rrect_a g_rframe g_line g_disc g_tri g_poly`.
Widgets return their result: `u_button(id,x,y,w,h,label,fillColor|0)` (true on click), `u_icon_button`, `u_chip(id,x,y,w,h,label,on,col)`,
`u_check(id,x,y,label,on)`, `u_tab(id,x,y,w,h,label,on,accentCol)`, `u_hslider(id,x,y,w,h,v,lo,hi,col)` / `u_dragval(...)` /
`u_knob(id,cx,cy,r,label,v01,col,readout)` return the new value or a sentinel — test with `u_has(nv)`. `u_combo(id,x,y,w,h,names,cur)` (dropdown; returns new index or -1; overlay drawn by `combo_overlay()`) `u_scroll_y(id,x,y,w,h,contentH,off)`
draws a scrollbar + handles the wheel and returns the new offset. `u_clip/u_unclip` = clip region that also gates `u_hot`.
`u_meter_h(x,y,w,h,level01)`, `m_level(linearAmp)` -> 0..1, `sel(cond,a,b)`, `clampf(v,lo,hi)`, `fmt1/fmt2`.
`icons.ling`: `icon_draw(name,cx,cy,size,color)` names: play pause stop rec loop chev_r chev_d chev_u plus minus x trash folder file save undo redo eye
layers copy edit arrow_up arrow_down draw select move slice bars note gear info help refresh.
Popups/menus: `popup_list(items,x,y,accent,level)`, `ctx_open(kind,arg,x,y)`; modals: `modal_open(name)`, `modal_close()`, `win_begin(title,w,h)`
(then content origin is `st_get("wx")`, `st_get("wy")`), `u_textfield(id,x,y,w,h,value)`.
Shared state keys you will use: `sel_t` (selected track), `sel_c` (selected clip), `tab`, `status`, `now`.
Always call `daw_undo_push()` right before a user-driven model edit begins (once per gesture, not every frame).

## daw_* API (native, all numeric args; strings noted)

Transport: `daw_play daw_pause daw_stop daw_seek(beat) daw_playing daw_position daw_bpm daw_set_bpm daw_loop_on daw_set_loop(on,start,end) daw_end_beat`.
Tracks: `daw_track_count daw_track_add("synth"|"drums"|"audio", patchPath|"") daw_track_remove(i) daw_track_move(i,delta) daw_track_dup(i,withClips)
daw_track_name(i) daw_track_set_name(i,s) daw_track_inst(i) daw_track_kind(i) daw_track_get(i,"vol|pan|mute|solo|meter_l|meter_r|audio|cr|cg|cb|clips|fx") daw_track_set(i,field,v)`.
Clips: `daw_clip_count(t) daw_clip_get(t,c,"start|len|end|audio|notes|gain|pitch|offset|seconds") daw_clip_set(t,c,field,v) daw_clip_name daw_clip_add_midi(t,start,len)
daw_clip_add_audio(t,path,start) daw_clip_import_midi(t,path,start) daw_clip_remove daw_clip_dup(t,c,newStart) daw_clip_split(t,c,beat) daw_clip_peaks(t,c,n)`.
Notes: `daw_clip_notes(t,c)` -> flat `[start,len,key,vel,pan,cutoff,reso]*N`; `daw_note_add(t,c,start,len,key,vel) daw_note_set(t,c,i,field,v) daw_note_remove(t,c,i)`.
Instruments: `daw_inst_params(t)` -> `[name,value,...]`, `daw_inst_set(t,name,v01) daw_inst_presets(t) daw_inst_preset(t,name) daw_inst_parts(t) daw_inst_part(t)
daw_inst_select_part(t,i) daw_inst_load(t,path) daw_inst_save(t,path) daw_live(t,key,vel,on)`.
Effects (target -1 = master, else track): `daw_fx_types() daw_fx_count(target) daw_fx_name(target,i) daw_fx_bypassed daw_fx_add(target,name) daw_fx_remove daw_fx_move(target,i,delta)
daw_fx_bypass(target,i,on) daw_fx_params(target,i) -> [name,v,...] daw_fx_set(target,i,paramIndex,v01)`.
Routing: `daw_route_count() daw_route_add(kind 0=send|1=sidechain, fromTrack, toTrack)` -> index or -1 (cycle/invalid) `daw_route_get(i,"from|to|kind|amount") daw_route_set(i,"amount",v) daw_route_remove(i)`.
Launcher: `daw_perf_scenes() daw_perf_scene_add(name) daw_perf_scene_remove(i) daw_perf_scene_name(i) daw_perf_scene_set_name(i,s) daw_perf_slot(scene,track)` -> session clip idx or -1
`daw_perf_slot_info(scene,track)` -> `[name,len,isAudio]` or `[]`, `daw_perf_slot_from_clip(scene,track,arrClip) daw_perf_slot_new(scene,track,len) daw_perf_slot_clear(scene,track)`
`daw_perf_launch(scene,track) daw_perf_launch_scene(scene) daw_perf_stop_track(track) daw_perf_stop_all() daw_perf_state(track)` -> `[playingScene|-1, queued(-1 none,-2 stop,scene), progress01]`
`daw_perf_slot_copy(fromScene,fromTrack,toScene,toTrack)` `daw_perf_only()/daw_perf_set_only(0|1)` (Session Only mode) `daw_perf_quant()/daw_perf_set_quant(beats)` `daw_perf_auto(0 smart|1 bar|2 phrase)`.
Automation: `daw_auto_lanes(t|-1) daw_auto_lane_add(t,param) daw_auto_lane_remove(t,i) daw_auto_points(t,i)` -> `[beat,value,...]`, `daw_auto_set_points(t,i,flatList) daw_auto_rec(0|1)`.
Params: `vol` (0..1.5) `pan` (-1..1), instrument param names (0..1), `fx<i>.<p>` (0..1).
Audio clips: `daw_clip_get/set(t,c,"warp")` (source BPM, 0 = off; the clip follows the project tempo with pitch kept) and `"pitch"` (semitones, duration kept) — rendered in the background by WSOLA, `daw_clip_detect_bpm(t,c)`, `daw_clip_get/set(t,c,"loop")` (loop length in beats, 0 = off), `daw_clip_to_track(t,c,newTrack)`.
Recording: `daw_rec_arm(track|-1)` (MIDI), `daw_auto_rec(0|1)`, `daw_perf_rec(0|1)`, `daw_audio_inputs() daw_audio_rec_start(track,""|device) daw_audio_rec_active() daw_audio_rec_level() daw_audio_rec_stop()` -> clip index; live take: `daw_audio_rec_wave(cols)` -> flat `[min,max]*n` of the take so far, `daw_audio_rec_info()` -> `[startBeat, lengthBeats, track]` or `[]`; MIDI in: `daw_midi_inputs() daw_midi_open(i) daw_midi_target(track)`.
Per-part import (MIDI files and FL Studio `.flp` projects share it): `daw_midi_scan(path)` -> flat `[name, program (-1 drums), channel, notes, bank, gm name]*N`, then `daw_midi_import(path, beat, choices)` with one choice per part (`""`/`"auto"`, `"gm"`, `"sf2"` or a `.ling` patch path).
Instrument panels: `daw_inst_get(t, name)` (-1 when missing), `daw_inst_plot(t, "wave"|"filter", n)`. Ling Growl parameter names: `table pos detn stack`, `b wave|rat|fm|lvl`, `sub nois ftype cut res vow drv shaper`, `amp|env a|d|s|r`, `glid wide dely verb out tempo bend whl hold`, lanes `l1..l4 len|int|loop|trig|p0..p15`, matrix `m <src><dst>` (src `l1 l2 l3 l4 env vel whl`, dst `pwfcqvdanr`; value = (amount+4)/8).
Ling Prism parameters: oscillators `a|b wave warp uni det sprd oct fine lvl` (+ `b semi`), `mode amt sub sub w noise noise c hum hum d`, filter `ftype cut res drive keytr fenv comb comb t comb fb`, `amp|flt a d s r`, `l1|l2 rate shp`, tuning `scale root stretch t0..t11`, effects `hz|ph|ch|dl|rv ...`, envelopes `m1..m8 len time loop int x0..x15 y0..y15`, matrix `x <src><dst>` (src `m1..m8 l1 l2 vel key whl`, dst `pit awv awp alv bwv bwp blv amt cut res drv cmb sub nos pan det bpt amp hum spr`; value = 0.5 + amount/2). `daw_inst_get_many(t, [names])` reads many parameters with one engine lock.
Lyrics (Ling Voice): `daw_lyric_apply(t, c, phrase, lang)` assigns IPA lyrics to the clip's notes in time order, `daw_lyric_ipa(phrase, lang)` previews, `daw_lyric_text(t,c)`, `daw_note_lyrics(t,c)`, `daw_note_lyric_set(t,c,i,s)`, `daw_lyric_script(text)`, `daw_clipboard_get()`. A note's stored lyric is `~` (tied / legato) + IPA syllables joined by `-`.
Export: `daw_bounce(path,start,end,tailSeconds,bits,"wav"|"flac"|"ogg",oggQuality01)`, `daw_midi_export_project(path)`, `daw_midi_export(track,path)`, `daw_clip_import_midi(t,path,start)`.
Project: `daw_new daw_project_save(path|"") daw_project_load(path) daw_project_path daw_project_name daw_set_project_name daw_dirty daw_undo_push daw_undo daw_redo daw_meta_get/set(key)`.

## Design rules (keep the original LingStation look)

Near-black flat chrome (see `C_*` in main.ling), 12 px text, ROYGBIV track colours (`c_pal`), coloured menu titles, rounded mixer strips (8), flat square clips,
1 px separators, hover = brighten, selected = `C_SEL` (0,92,128). Improve where cheap: consistent 4/8 px spacing, hover + pressed feedback, tooltips (`u_tip`), empty-state hints.

## AI instrumentation (Ask Qwen)

`ling/ai.ling` drives ling-ai's `llm_*` builtins (`llm_load`, `llm_generate_start/poll/done`); the build needs `cargo build --release --bin ling --features llm,llm-cuda` (CUDA needs the MSVC environment: run inside vcvars64). Builtins from `ling-daw/src/api.rs`: `daw_ai_available`, `daw_ai_prompt(path)` (the question), `daw_ai_example()` (a worked question/answer pair built by the same code), `daw_ai_roles()`, `daw_ai_choose(path, reply)` (flat `[part, plugin, patch, why]*N` for every non-sample part) and `daw_ai_style(reply)`. The model answers with roles only; `ai_import.rs` owns the role -> plugin/patch table, tolerant JSON parsing, register/over-use sanity checks and the heuristic fallback, so a bad reply never produces an invalid choice. Models live in `assets/models/` (git-ignored). Evaluate with `ling run --interp tools/ai_eval.ling --model assets/models/<gguf>`.

## Prism preset banks

`tools/gen_prism.py` (the original 36) and `tools/gen_prism_fl.py` (Sytrus / Harmor style bank, family builders `pad lead bass pluck arp keys stab bell kick hat`) write `instruments/Prism/*.ling`, `ling-daw/src/prism_presets.txt` and patch the `Prism::PRESETS` array in `dsp/prism.rs`. Run `python tools/gen_prism.py` after editing either; `cargo test -p ling-daw` renders every preset.

## Theory assistant, composer, style

`ling-daw/src/theory.rs`: Krumhansl-Schmuckler key detection with a Viterbi over 24 keys for key changes (switching costs 1.0, the global key gets a small bonus, low notes count extra so relative major / minor settle), chord detection by template matching over a 2- or 4-beat grid, Roman numerals, a role per note (`R_CHORD..R_OUT`) with a suggested replacement, phrases, `next_chords`, `voice` (voice-leading), `autocorrect` (mask `FIX_KEY|FIX_TENSION|FIX_TIMING|FIX_DUPES|FIX_PASSING`), `retune`. `compose.rs`: `Spec` (from keyword text, a model's JSON, or "k=v;k=v" fields; later layers win), seeded generators (`gen_melody/chords/bass/arp`), `thumbprint` -> story + fields, `spec_from_style`. `api/theory_api.rs` exposes it (`daw_th_*`, `daw_style_*`, `daw_lib_*`); the clip analysis is cached per project revision so the roll can ask every frame. UI: `ling/theory.ling` plus hooks in `roll.ling`; the model call for "Ask Qwen to write" is `cmp_*` in `ai.ling` (the model's `key` / `progression` are ignored unless the request names them, small models invent them). Test hooks: `text:key=words`, `cmp.write`, `cmp.ai`, `lib.scan`.

Gotcha found while testing: minifb's `get_mouse_pos(Clamp)` panics on a window with no client area (minimised); `ling/src/runtime/mod.rs` now guards it.

## Timeline, patterns, derive

`ling/timeline.ling` is the shared ruler (`tl_input`, `tl_ruler_marks`, `tl_numbers`, `tl_region_*`): the selected range lives in project beats (`rg_on`, `rg_a`, `rg_b`), `mode` 0 = arranger, 1 = roll (origin = clip start). Labels step by powers of two so they are >= 44 px apart and fade out below ~3 px per unit. `ling/pattern.ling` is the Pattern tab; the generators are `compose.rs` (`gen_drums`, `rhythm_mask`/`euclid`, `arp_notes`, `arpeggiate`) reached through `daw_th_generate` (mode 0 replace the clip, 1 add, 2 replace only the written stretch) and `daw_roll_arp`. Derive: `daw_derive_prompt(t, seed)` returns a JSON object of 24 parameters (sound-shaping ones first), the model must return it with new values (temperature 0.3, a small model otherwise invents its own names), `daw_derive_apply(t, reply, gain)` writes known names only (gain 2.5 stretches the small nudges), `daw_derive_local` is the model-free fallback; `tools/derive_eval.ling` compares prompt layouts.

## Fix all, sections, vocal tuning, vocal effects

`ling-daw/src/arrange.rs` (pure): `plan_clips` (onsets / durations / overlaps / gaps against the grid most clips sit on) and `detect_sections` (per-bar features -> energy, boundaries at clear changes, tags by rules; four-on-the-floor music gets "drop" instead of "chorus"; fills are 1-bar markers). `api/fix_api.rs`: `daw_fix_scan(mask)` (first pass only, per clip), `daw_fix_run(mask, passes)` (repeats `theory::autocorrect` through `analyze` until a pass changes nothing; stops early if two passes in a row do not reduce the work), `daw_fix_report`, `daw_arr_scan/fix(mask)`, `daw_arr_sections`, `daw_arr_tags_set/tags` (project meta `sections` = "start:end:tag;..."). UI: `ling/fixall.ling` (the docked sidebar; the ruler tags are `arr_tags_draw`). `vocal.rs`: YIN on a 12 kHz copy -> f0 every 5 ms, voiced starts refined with a 1 ms envelope, a piecewise-linear time map from note starts, a correction contour (octave-folded, smoothed, optional vibrato), PSOLA with a single peak polarity per voiced run (alternating peaks made the output sub-periodic) normalised by the summed window; `api/vox_api.rs` (`daw_vox_sources`, `daw_vox_tune`) writes the tuned take as a float WAV in `<project>/audio/` (or `cache/vox/`). `dsp/vox.rs`: `Vox Filter`, `Vox Reverb`, `Vocal Halo`, registered in `dsp/fx.rs` (`EFFECT_NAMES`, `defaults`, `make`). Test hooks: `test.mess`, `fa.open`, `fa.run`, `fx.add:<name>`.

## Genre-aware instrument choice and the batch

`ai_import.rs`: `GENRES`, `genre_prompt`/`parse_genre` (the first question), `guess_genre` (tempo, drums, harmony, names: the no-model fallback), `genre_candidates(genre, role)` (a genre's own plugins before the general role table; `("auto", "")` keeps acoustic parts on General MIDI), `fl_plugin_hint` (what an FL plugin is, added to each part's description via `ImportedTrack.plugin`), `choose_for(mid, reply, genre)`. Builtins `daw_ai_genre_prompt/genres/parse_genre/guess_genre`; `daw_ai_choose(path, reply, genre)`. `ai.ling` asks the genre first (24 tokens), then the roles (`ai_plugin_guide()` tells the model what the plugins are). Defaults: `default_comp` (per track: 2.5:1 at -14 dB, +1 dB) and `ensure_master_comp` (2:1 at -10 dB, slow) in `api.rs`, applied by `daw_new`, `daw_track_add` and the MIDI / FLP import, never when a project is loaded.

Windows Controlled Folder Access blocks writes under `Music` for programs it does not know (ling.exe and python both fail silently), so the batch writes to `C:/Users/User/LingStationXProjects` unless `--out` says otherwise; allow ling.exe under Windows Security > Ransomware protection to write into Music.


## Structure, order weighting, effect automation, harmonizer

`structure.rs` (pure): `best_page` (1/2/4/8-bar medoid page and how alike the pages already are), `loopify` (rebuild N beats from one page with `variation_level` turns every 4th / 8th repeat), `plan_statements` (a riff gets two statements, each at most 32 bars and a multiple of 8; a single statement in a long song is repeated in the next high-energy section). `api/fix_api.rs`: `daw_arr_struct_scan(mask)` -> `[track, clip(-1 = whole track), name, pages|riff|skip, text]*`, `daw_arr_struct_apply(mask)` (mask 1 = pages, 2 = riffs); `daw_fix_scan(mask, order)` / `daw_fix_run(mask, passes, order)`. `theory.rs`: `prominence`, `key_sections_vote` (per-instrument weighted majority vote), `autocorrect_ctx` (`order` 0..1 scales the tolerance for out-of-key / timing). UI: `fixall.ling` (`fa_order`, `fa_stp`, `fa_str`).

`dsp/hypergrowl.rs`: `PARAMS` (44, order = knob order = automation index), `TABLES` (12), `PRESETS` (8), `table_gain(table, x, morph)`, 24 zero-delay-feedback band-passes per channel (`Band`), a 32-grain delay on a 2 s buffer (`Grain`, shared scheduler so grains pan across L/R), a feedback comb, an in-file radix-2 FFT and `Spectral` (2048 points, sqrt-Hann, 4x overlap; moving-average envelope `(env/mag)^(0.9*squash)` clamped 0.05..6, bin shift, gate, per-bin gain blur, tilt); latency `LATENCY` = 2048, the dry ring matches it. `Effect::view()` (default empty) feeds `daw_fx_view(target, fx)`; for the growl it is 24 band gains + the LFO + the live grain count. Run `HG_DUMP=<dir> cargo test -p ling-daw --lib dump_presets -- --ignored` to write one WAV per preset (the spectrogram script in the session notes plotted them: formant arcs should move on Hypergrowl / Yoi Bass, stepped bands on Digital Chop).

Effect windows: `ling/fxpanel.ling` (`modal_fxview`). `fxp_spec(name)` lists sections as `"title|colour key|columns|tokens[|n]"` (a token is a knob, `@param:a/b/c` a choice - tiles up to five, a stepper beyond - or `~bands`; `n` starts a new row); `fxp_flow` measures and draws; `fxp_read` / `fxp_tip` give readouts and tooltips; knob ids are `fxk<param index>` so `knobmenu.ling` can resolve them. Builtins `daw_fx_view`, `daw_fx_presets(name)`, `daw_fx_preset(target, fx, i)`, `daw_fx_reset`, `daw_fx_random(target, fx, seed)`. Test hook `fx.view:<track>:<fx>`.

Automation: `engine.rs` `apply_automation` drives master effects from `master_auto` lanes named `fx<i>.<p>` (touch-protected like track lanes); `daw_fx_set` records master moves; `daw_auto_lane_add(-1, "fx<i>.<p>")` is accepted. New builtins `daw_inst_default(t, name)` (a fresh instrument of the track's kind), `daw_fx_default(target, fx, param)`, `daw_auto_shape(target, lane, shape, from, to, period, lo, hi, seed)` (`sine tri up down pulse steps random`, replaces the lane inside [from, to]). UI: `ling/knobmenu.ling` - `ds_knob` / `u_knob` call `kn_open(id)` on a right click; the id is mapped back with `kn_resolve` (`fxk<i>` = the effect in the effect window, `gk<name>` / `pk<name>` / `pk<track>_<name>` / `pk<track>_<part>_<name>` = instrument params). Test hooks `kn.open:<id>:<track>:<fx>`, `kn.do:<id>:<track>:<fx>:<action>`.

`daw_notes_apply(t, c, mode, selection, origins, origin lengths, p1, p2)` moves / resizes / stretches a whole piano-roll selection in one engine call (`roll_apply_*` use it; a call per note made 1000+ note selections lag). The roll also builds a per-frame selection flag list (`roll_mark_sel`, `roll_sel_flag`) instead of scanning the selection for every note.

`harmonize.rs` (pure): `parse_prompt` -> `Spec { voices, sustain, level }` (`Voice::Steps(n)` scale steps, `Stack(n)` n-th chord tone below, `Bass`, `Counter`), `harmonize(melody, chords, keys, main, spec)`. Builtins `daw_th_harm_summary(prompt)`, `daw_th_harmonize(t, c, selection, ref track or -1, prompt, dest track)` (writes a new "Harmony" clip). UI: Compose > Harmony (`th_harmony_tab`, `hm_run`); test hook `hm.run:<prompt>`.


## Fixer evidence rules, slicing, crash capture

`theory.rs`: `FixCtx` carries `clash` (per note, from `clashes_with_others`: a half step / major seventh against another instrument within 14 semitones, notes of 0.5 beat or more) and `others` (the other instruments' notes, sorted). `autocorrect_ctx`: out-of-key notes need `grinds || (len >= 0.75 && !in_local_triad)`; tension fixes only at order > 0.85; passing notes only with mask bit 16; a fix target that would clash is replaced by the nearest clean in-key pitch or skipped. `note_roles`: a tension suggestion must be in the key; an out-of-key note of at most 0.76 beat stepping a half step onto a note of the key (next or previous DIFFERENT pitch) is an ornament (`R_PASS`). `merge_short_keys(keys, 20)` runs in `analyze`. `daw_fix_run` analyses every clip once and reuses that key / chords for all passes. Scripts use mask 15, not 31. `tests/anthem_dump.rs` (ignored; `dump`, `diff`, `show`) prints what the analysis finds and which notes a fix run changes in a MIDI file.

`structure::slice_plan(notes, bars)` -> `SliceSeg { start_bar, page_bars, repeats, group }`; `daw_arr_slice_scan(min_bars)` / `daw_arr_slice_apply(min_bars)` (fix_api.rs) replace each long clip by its slices (looping clips with `loop_len` = one page). `daw_arr_name(mask)` (1 clips, 2 scenes, 4 session clips, 8 tidy track names) names things after the section tags, keeping the pattern letter. `perf::auto_scenes` mode 3 cuts scenes at section tags. `tools/make_startup.ling` builds the startup template (Qwen genre + roles -> import -> fix -> slice -> arrange -> tags -> scenes -> names -> save); `choose_for` ignores the model for acoustic General MIDI programs (< 80) in orchestral / cinematic / folk / jazz.

Crash capture: `run.bat` writes `lingstation.log`; every panic is appended with a backtrace to `lingstation_crash.log` (`install_panic_log` in api.rs); the audio thread catches engine panics (`audio.rs` `Resampler::pull`) and every engine lock recovers from poisoning. `tests/soak.rs` (ignored) plays every project for minutes of audio offline and reports panics / non-finite samples.
