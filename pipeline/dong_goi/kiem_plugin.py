# -*- coding: utf-8 -*-
"""kiem_plugin.py bien_dich                 doc Binaries/Win64/DaoVongKiem.target: plugin nao vao ban game, co plugin cam hay NoRedist khong
kiem_plugin.py ban <Build/id>              doc danh sach tep trong pak/utoc (UnrealPak -list), Manifest_*.txt va ten tep roi. Khong sua gi."""
import sys, os, re, json, glob, subprocess
sys.stdout.reconfigure(encoding='utf-8'); G = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..')); UE = (__import__('os').environ.get('DVK_UE') or 'C:/Program Files/Epic Games/UE_5.9')+'/Engine'
CAM = ['PythonScriptPlugin', 'EditorScriptingUtilities', 'RemoteControl', 'ModelContextProtocol', 'AllToolsets', 'AIAssistant', 'Fab']
# Hai plugin nay bi ControlRig, Niagara, Interchange... keo lai. Trong ban game chung chi con tep mo ta .uplugin: EditorScriptingUtilities chi co module Editor,
# PythonScriptPluginPreload bien dich voi WITH_PYTHON=0. Muon bo han phai tat 38 plugin engine, ke ca Niagara va ControlRig. Chi cho qua dung tep .uplugin.
CHI_MO_TA = {'PythonScriptPlugin', 'EditorScriptingUtilities'}
def qua(f): return re.search(r'(^|/)(%s)\.uplugin$' % '|'.join(CHI_MO_TA), f.replace('\\', '/')) is not None or f.replace('\\', '/').endswith('EditorScriptingUtilities/Config/DefaultEditorScriptingUtilities.ini')      # ini mo ta, khong co ma
P = {}
for f in glob.glob(UE+'/Plugins/**/*.uplugin', recursive=True):
    s = open(f, encoding='utf-8-sig').read(); P[os.path.basename(f)[:-8]] = bool(re.search(r'"NoRedist"\s*:\s*true', s))
NR = {n for n, x in P.items() if x}; loi = 0
if sys.argv[1] == 'bien_dich':
    c = sorted(glob.glob(G+'/game/DaoVongKiem/Binaries/Win64/DaoVongKiem*.target')); c = [f for f in c if 'Editor' not in f]
    for f in c:
        j = json.load(open(f, encoding='utf-8-sig')); bp = set(j.get('BuildPlugins', [])); rd = [r['Path'] for r in j.get('RuntimeDependencies', [])]; x = sorted(bp & ((set(CAM) | NR) - CHI_MO_TA)); y = [r for r in rd if not qua(r) and (any('/%s/' % n in r.replace('\\', '/') for n in set(CAM) | NR) or 'NoRedist' in r or re.search(r'python3?\d*\.dll', r, re.I))]
        print(os.path.basename(f), j.get('Configuration'), 'plugin', len(bp), '| plugin cam hoac NoRedist:', x, '| tep keo theo:', y[:10], '| chi con .uplugin:', [r.split('/')[-1] for r in rd if qua(r)]); loi += bool(x or y)
    if not c: print('chua co tep .target cua ban game'); loi = 1
else:
    B = os.path.join(sys.argv[2], 'Windows'); ds = [os.path.relpath(os.path.join(t, f), B).replace('\\', '/') for t, _, fs in os.walk(B) for f in fs]; trong = []
    for f in ds:
        if f.endswith('.pak') or f.endswith('.utoc'):
            r = subprocess.run([UE+'/Binaries/Win64/UnrealPak.exe', os.path.join(B, f), '-List'], capture_output=True, text=True, encoding='utf-8', errors='replace'); d = re.findall(r'"([^"]+)"', r.stdout); trong += d; print(f, 'tep trong goi:', len(d), 'ma', r.returncode)
        if re.search(r'Manifest_.*\.txt$', f): trong += [l.split('\t')[0] for l in open(os.path.join(B, f), encoding='utf-8', errors='replace').read().split('\n')]
    for ten, L in (('tep roi', ds), ('trong pak va manifest', trong)):
        x = [f for f in L if not qua(f) and (re.search(r'(^|[/\\])(%s)([/\\.]|$)' % '|'.join(sorted(set(CAM) | NR)), f) or 'NoRedist' in f or 'DefaultRemoteControl' in f or re.search(r'python3?\d*\.dll', f, re.I))]; m = [f for f in L if qua(f)]; print(ten, len(L), '| cam:', len(x), x[:12], '| chi con mo ta:', len(m)); loi += bool(x)
    ngoai = sorted({f for f in trong if re.search(r'Content/DVK/(?!(?:V2|Giao|Phep)/)', f) or 'LV_TestAnim' in f}); print('noi dung ngoai V2 hoac map thu lot vao ban game:', len(ngoai), ngoai[:15]); loi += bool(ngoai)
    print('goi V2 trong ban game:', len({f.rsplit('.', 1)[0] for f in trong if 'Content/DVK/V2/' in f}))
    if not trong: print('KHONG DOC DUOC DANH SACH TRONG PAK'); loi += 1
print('DAT' if not loi else 'KHONG DAT'); sys.exit(bool(loi))
