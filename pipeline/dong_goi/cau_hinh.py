# -*- coding: utf-8 -*-
"""A23: ghi cau hinh dong goi vao Config/*.ini va .uproject. Chay lai nhieu lan van ra mot ket qua.
python cau_hinh.py [--ghi]    khong co --ghi thi chi in khac biet. Sao luu vao pipeline/dong_goi/sao_luu/<gio>/ truoc khi ghi.
Phai giu khoa UE khi --ghi."""
import sys, os, re, json, shutil, time, difflib
D = os.path.dirname(os.path.abspath(__file__)); PJ = os.path.normpath(os.path.join(D, '../../game/DaoVongKiem'))
MAP = '/Game/DVK/V2/Maps/LV_DaoVongKiem_V2'
T = {}; sys.stdout.reconfigure(encoding="utf-8")
def doc(f): return open(os.path.join(PJ, f), encoding='utf-8-sig').read().replace('\r\n', '\n')
def muc(s, ten, sua):
    """Sua noi dung mot muc [ten]; sua(dong) -> dong. Tao muc neu chua co."""
    m = re.search(r'(?ms)^\[%s\]\n(.*?)(?=^\[|\Z)' % re.escape(ten), s)
    if not m: return s.rstrip('\n')+'\n\n[%s]\n' % ten+'\n'.join(sua([]))+'\n'
    ds = [d for d in m.group(1).split('\n') if d.strip()]
    return s[:m.start()]+'[%s]\n' % ten+'\n'.join(sua(ds))+'\n\n'+s[m.end():]
def dat(**k):
    def f(ds):
        ds = [d for d in ds if d.split('=')[0] not in k]
        return ds+['%s=%s' % x for x in k.items()]
    return f

e = doc('Config/DefaultEngine.ini')
e = muc(e, '/Script/EngineSettings.GameMapsSettings', dat(GameDefaultMap=MAP+'.'+MAP.split('/')[-1]))
T['Config/DefaultEngine.ini'] = e.rstrip('\n')+'\n'

g = doc('Config/DefaultGame.ini')
g = muc(g, '/Script/EngineSettings.GeneralProjectSettings', dat(ProjectID='6D1B0F5A4C2E4B7E9A3D5F0C7E21A923', ProjectName='Dao Vong Kiem', ProjectVersion='0.1.0', Description='Demo dao trung co, goc nhin thu ba',
    ProjectDisplayedTitle='NSLOCTEXT("[/Script/EngineSettings]", "DVKTitle", "Đảo Vọng Kiếm")'))
def goi(ds):
    bo = ('+DirectoriesToAlwaysCook', '+DirectoriesToNeverCook', '+MapsToCook', 'BuildConfiguration', 'bSkipEditorContent', '+IniSectionDenylist')
    ds = [d for d in ds if d.split('=')[0] not in bo]
    return ds+['BuildConfiguration=PPBC_Development', '+MapsToCook=(FilePath="%s")' % MAP,
        # C++ nap cac thu muc nay bang duong dan chuoi (DVKKnight.cpp, DVKAudio.cpp, DVKPhep.cpp), map khong tham chieu nen phai ep cook
        '+DirectoriesToAlwaysCook=(Path="/Game/DVK/V2/Character")', '+DirectoriesToAlwaysCook=(Path="/Game/DVK/Giao")', '+DirectoriesToAlwaysCook=(Path="/Game/DVK/V2/Anim")', '+DirectoriesToAlwaysCook=(Path="/Game/DVK/V2/Audio")', '+DirectoriesToAlwaysCook=(Path="/Game/DVK/V2/FX")', '+DirectoriesToAlwaysCook=(Path="/Game/DVK/Phep")',
        '+DirectoriesToNeverCook=(Path="/Game/DVK/Test")',
        # trong LV_DaoVongKiem_V2.umap con chuoi /Game/DVK/Maps/LV_DaoVongKiem; chan de map khoi tho cu khong keo theo 56 goi mock
        '+DirectoriesToNeverCook=(Path="/Game/DVK/Maps")', '+DirectoriesToNeverCook=(Path="/ToolsetRegistry")', 'bSkipEditorContent=True',
        '+IniSectionDenylist=/Script/AndroidFileServerEditor.AndroidFileServerRuntimeSettings']
g = muc(g, '/Script/UnrealEd.ProjectPackagingSettings', goi)
g = muc(g, 'Staging', lambda ds: [d for d in ds if 'DefaultRemoteControl' not in d]+['+DisallowedConfigFiles=DaoVongKiem/Config/DefaultRemoteControl.ini'])
T['Config/DefaultGame.ini'] = g.rstrip('\n')+'\n'

u = doc('DaoVongKiem.uproject')      # plugin chi danh cho editor: khong bien dich, khong dua vao ban game
# Bon cai cuoi do UE 5.9 bat san: ModelContextProtocol tu mo may chu o cong 8000 ca trong game; ca bon la hoac keo theo plugin NoRedist (khong duoc phan phoi)
CHI_EDITOR = ('PythonScriptPlugin', 'EditorScriptingUtilities', 'RemoteControl', 'ModelContextProtocol', 'AllToolsets', 'AIAssistant', 'Fab')
for p in CHI_EDITOR:
    moi = '{ "Name": "%s", "Enabled": true, "TargetAllowList": [ "Editor" ] }' % p
    u, n = re.subn(r'\{\s*"Name": "%s"[^{}]*\}' % p, moi, u)
    if not n: u = re.sub(r'("Plugins": \[\n)', lambda m: m.group(1)+'\t\t'+moi+',\n', u, count=1)
j = json.loads(u); assert {q['Name'] for q in j['Plugins'] if q.get('TargetAllowList') == ['Editor']} >= set(CHI_EDITOR)
T['DaoVongKiem.uproject'] = u

doi = {f: s for f, s in T.items() if s != doc(f)}
for f, s in doi.items():
    for d in difflib.unified_diff(doc(f).split('\n'), s.split('\n'), f, f, lineterm='', n=0): print(d if 'SecurityToken' not in d else '(an)')
if not doi: print('cau hinh da dung, khong doi gi')
elif '--ghi' in sys.argv:
    L = os.path.join(D, 'sao_luu', time.strftime('%Y%m%d_%H%M%S')); os.makedirs(L)
    for f in T: shutil.copy2(os.path.join(PJ, f), L)
    for f, s in doi.items(): open(os.path.join(PJ, f), 'w', encoding='utf-8', newline='\r\n' if b'\r\n' in open(os.path.join(PJ, f), 'rb').read() else '\n').write(s)
    print('DA GHI', list(doi), 'sao luu', L)
