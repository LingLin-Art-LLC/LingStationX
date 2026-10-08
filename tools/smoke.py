"""UI smoke test: open every dialog/tab/menu in the real app and make sure nothing raises.

usage: python tools/smoke.py            (uses ../ling/target/debug/ling.exe or $LING_BIN)
Each case runs the app for a few frames with scripted input and fails on a Ling runtime/parse error.
"""
import os, subprocess, sys

root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ling = os.environ.get('LING_BIN', os.path.join(root, '..', 'ling', 'target', 'debug', 'ling.exe'))

def click(f, x, y):
    return f"{f},{x},{y},0;{f+1},{x},{y},1;{f+2},{x},{y},0"

FLP = os.path.join(os.path.expanduser('~'), 'Music', 'Anthem of Ling Country', 'Anthem of Ling Country.flp')
cases = {
    'arranger':       ['--tab', '0'],
    'parameters':     ['--tab', '1'],
    'piano roll':     ['--tab', '2'],
    'node editor':    ['--tab', '3'],
    'performance':    ['--tab', '4', '--do', '3,perf.auto_0'],
    'settings':       ['--do', '4,file.settings'],
    'render':         ['--do', '4,file.render'],
    'about':          ['--do', '4,help.about'],
    'shortcuts':      ['--do', '4,help.shortcuts'],
    'help':           ['--do', '4,help.help'],
    'metadata':       ['--do', '4,view.metadata'],
    'picker':         ['--do', '4,mixer.add'],
    'rename track':   ['--do', '4,mixer.rename'],
    'rename project': ['--do', '4,file.rename'],
    'project info':   ['--do', '4,view.info'],
    'menu file':      ['--drive', click(4, 22, 12)],
    'menu edit':      ['--drive', click(4, 62, 12)],
    'menu view':      ['--drive', click(4, 105, 12)],
    'menu submenu':   ['--drive', click(4, 22, 12) + ';' + f"12,60,58,0"],
    'tab clicks':     ['--drive', ';'.join(click(4 + 4 * i, 340 + 70 * i, 38) for i in range(5))],
    'undo redo':      ['--do', '4,edit.undo;6,edit.redo;8,edit.select_all;10,edit.copy;12,edit.paste;14,edit.delete;16,edit.undo'],
    'transport':      ['--do', '4,transport.play;10,transport.stop;12,transport.loop;14,transport.rec;16,transport.rec'],
    'track ops':      ['--do', '4,track.dup;8,mixer.copy;12,mixer.clone;16,mixer.remove;20,edit.undo'],
    'growl panel':    ['--tab', '1', '--do', '3,patch:instruments/Growl/Growl_neuro.ling'],
    'growl vowel':    ['--tab', '1', '--do', '3,patch:instruments/Growl/Growl_yoi.ling'],
    'growl play':     ['--tab', '1', '--do', '3,patch:instruments/Growl/Growl_wobble.ling;6,transport.play'],
    'voice panel':    ['--tab', '1', '--do', '3,demo.voice'],
    'voice lyrics':   ['--tab', '2', '--do', '3,demo.voice;5,lyric:[사랑][해]-[요][さ-く-ら][你好][สะ วัด]'],
    'voice sing':     ['--tab', '2', '--do', '3,demo.voice;6,transport.play;20,transport.stop'],
    'synth panel':    ['--tab', '1', '--do', '3,patch:instruments/Sub_Bass.ling'],
    'prism panel':    ['--tab', '1', '--do', '3,patch:instruments/Prism/Prism_Prism_Bloom.ling'],
    'prism randomize': ['--tab', '1', '--do', '3,patch:instruments/Prism/Prism_Supersaw_Lead.ling', '--drive', click(20, 633, 153) + ';' + click(34, 685, 180)],
    'prism play':     ['--tab', '1', '--do', '3,patch:instruments/Prism/Prism_Rolling_Bass.ling;6,transport.play;20,transport.stop'],
    'midi import dlg': ['--do', '4,import:tools/test_multi.mid'],
    'midi import dropdown': ['--do', '4,import:tools/test_multi.mid', '--drive', click(10, 800, 242)],
    'preset chooser': ['--tab', '1', '--do', '3,patch:instruments/Growl/Growl_wobble.ling', '--drive', click(10, 420, 178)],
    'plugin swap':    ['--tab', '1', '--do', '3,patch:instruments/Sub_Bass.ling', '--drive', click(10, 560, 183) + ';' + click(30, 560, 268)],
    'import plugin pick': ['--do', '4,import:tools/test_multi.mid', '--drive', click(10, 680, 242) + ';' + click(30, 680, 330) + ';' + click(40, 900, 242)],
    'midi import go': ['--do', '4,import:tools/test_multi.mid', '--drive', click(10, 870, 610)],
    'prism to membrane': ['--tab', '1', '--do', '3,patch:instruments/Prism/Prism_Supersaw_Lead.ling', '--drive', click(10, 560, 183) + ';' + click(30, 560, 235)],
    'growl to membrane': ['--tab', '1', '--do', '3,patch:instruments/Growl/Growl_wobble.ling', '--drive', click(10, 560, 183) + ';' + click(30, 560, 235)],
    'settings ai tab': ['--do', '4,file.settings;6,set:modal_tab=5'],
    'prism fl-style preset': ['--tab', '1', '--do', '3,patch:instruments/Prism/Prism_Hoover_Dark.ling;6,transport.play;20,transport.stop'],
    'theory lanes':   ['--tab', '2', '--do', '3,set:sel_t=1;3,set:sel_c=0'],
    'theory compose write': ['--tab', '2', '--do', '3,set:sel_t=2;3,set:sel_c=0;3,set:rtab=1;4,text:cmp_prompt=8 bars sparse trance melody;6,cmp.write'],
    'theory compose bass': ['--tab', '2', '--do', '3,set:sel_t=2;3,set:sel_c=0;3,set:rtab=1;3,set:cmp_part=3;4,text:cmp_prompt=house;6,cmp.write;9,cmp.write'],
    'theory fix tab': ['--tab', '2', '--do', '3,set:sel_t=1;3,set:sel_c=0;3,set:rtab=1;3,set:cmp_sub=1'],
    'theory style tab': ['--tab', '2', '--do', '3,set:sel_t=1;3,set:sel_c=0;3,set:rtab=1;3,set:cmp_sub=2;5,lib.scan'],
    'theory on drums': ['--tab', '2', '--do', '3,set:sel_t=0;3,set:sel_c=0;3,set:rtab=1'],
    'roll ruler seek': ['--tab', '2', '--do', '3,set:sel_t=1;3,set:sel_c=0', '--drive', click(10, 800, 117), '--scroll', '30,-3'],
    'render dialog':  ['--do', '4,file.render'],
    'roll range select': ['--tab', '2', '--do', '3,set:sel_t=1;3,set:sel_c=0', '--drive', click(10, 700, 117) + ';13,700,117,1;15,800,117,1;18,950,117,0'],
    'roll range then loop key': ['--tab', '2', '--do', '3,set:sel_t=1;3,set:sel_c=0', '--drive', click(10, 700, 117) + ';13,700,117,1;15,800,117,1;18,950,117,0;30,950,117,0'],
    'roll dup selection': ['--tab', '2', '--do', '3,set:sel_t=1;3,set:sel_c=0;12,edit.select_all;14,roll.dup'],
    'pattern drums':  ['--tab', '2', '--do', '3,set:sel_t=0;3,set:sel_c=0;3,set:rtab=1;3,set:pt_dpat=7;3,set:pt_where=0', '--drive', click(20, 370, 352)],
    'pattern arp':    ['--tab', '2', '--do', '3,set:sel_t=2;3,set:sel_c=0;3,set:rtab=1;3,set:cmp_sub=3;3,set:pt_rhy=5', '--drive', click(20, 370, 384) + ';' + click(30, 370, 418)],
    'arranger range': ['--tab', '0', '--drive', click(10, 700, 184) + ';13,700,184,1;15,800,184,1;18,950,184,0'],
    'derive sound':   ['--tab', '1', '--do', '3,patch:instruments/Prism/Prism_Hoover_Dark.ling;5,derive:darker'],
    'fix all open':   ['--tab', '0', '--do', '3,test.mess;5,fa.open'],
    'fix all run':    ['--tab', '0', '--do', '3,test.mess;5,fa.open;10,fa.run;20,fa.run'],
    'fix all sections': ['--tab', '0', '--do', '3,fa.open', '--drive', click(10, 883, 568) + ';' + click(20, 1004, 568)],
    'vocal panel':    ['--tab', '2', '--do', '3,import:tools/vox_test.wav;6,set:rtab=1'],
    'vox effects':    ['--tab', '0', '--do', '3,fx.add:Vox Filter;3,fx.add:Vox Reverb;3,fx.add:Vocal Halo;6,transport.play;40,transport.stop'],
    'save version':   ['--do', '4,file.new_now;8,edit.undo'],
}

if os.path.exists(os.path.join(root, 'assets', 'models', 'Qwen3-1.7B-Q8_0.gguf')):
    cases['ask qwen'] = ['--shot', '400', '--do', '4,import:tools/test_multi.mid', '--drive', click(10, 655, 199)]

if os.path.exists(os.path.join(root, 'assets', 'models', 'Qwen3-1.7B-Q8_0.gguf')):
    cases['theory ask qwen'] = ['--shot', '400', '--tab', '2', '--do', '3,set:sel_t=2;3,set:sel_c=0;3,set:rtab=1;4,text:cmp_prompt=4 bars of a dreamy lead;5,cmp.ai']

if os.path.exists(FLP):
    cases['flp import dialog'] = ['--do', '4,import:' + FLP.replace('\\', '/')]
    cases['flp import go'] = ['--do', '4,import:' + FLP.replace('\\', '/'), '--drive', click(20, 870, 610)]

fails = 0
only = sys.argv[1:]
for name, args in cases.items():
    if only and name not in only:
        continue
    r = subprocess.run([ling, 'run', '--interp', 'ling/main.ling', '--shot', '30'] + args, cwd=root, capture_output=True, text=True, timeout=300)
    out = (r.stdout + r.stderr)
    bad = 'error[' in out or 'panicked' in out or 'traceback' in out
    print(('FAIL ' if bad else 'ok   ') + name)
    if bad:
        fails += 1
        print('     ' + out.strip().replace('\n', '\n     ')[:1200])
print('\n%d failure(s)' % fails)
sys.exit(1 if fails else 0)
