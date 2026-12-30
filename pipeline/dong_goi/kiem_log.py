"""kiem_log.py <game.log>...: dung map, mot pawn, mot kiem, du am thanh, khong thieu asset, khong mo cong Remote Control."""
import sys, re, os
BANG = os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../game/DaoVongKiem/Source/DaoVongKiem/DVKAudioTable.inl')
t = open(BANG, encoding='utf-8-sig', errors='replace').read(); t = t[t.index('DVK_AUDIO_NAMES'):]; t = re.split(r'(?<!\\)\n', t, maxsplit=1)[0]; SO_AM = len(re.findall(r'\{\s*TEXT\(', t))
loi = 0; ED = '--editor' in sys.argv      # luot editor: MCP va Python von bat, khong tinh; chi can dung map, bo V2, khong loi
for f in [a for a in sys.argv[1:] if not a.startswith('--')]:
    s = open(f, encoding='utf-8', errors='replace').read(); print('=====', f, len(s))
    maps = re.findall(r'LoadMap: ([^\s?]+)', s) or re.findall(r'(?:Browse|Bringing World) (\S+)', s)
    pawn = set(re.findall(r'(DVKKnight_\d+)\.Name', s)) | set(re.findall(r'\d+\) DVKKnight [^\n]*?(DVKKnight_\d+)', s)); kiem = set(re.findall(r'(\S+)\.StaticMesh = [^\n]*SM_KiemVong', s))
    am = re.findall(r'Am thanh: (\d+) tep, thieu (\d+)', s); bo = re.findall(r'Bo nhan vat: ([^,\n]+)', s); tdv = re.findall(r'DVKTEST Pawn [^\n]+', s)
    xau = [l for l in s.split('\n') if re.search(r': Error:|Fatal|Assertion|Failed to (load|find)|Couldn\'t find|SkipPackage|missing (asset|package)|Can\'t find|missing (global )?shader|shader.*(not found|missing)|missing.*(usage flag|bUsedWith)|bUsedWith|usage flag|will use default material|default material will be used|LogMaterial: Warning', l, re.I)]
    xau = [l for l in xau if not re.search(r'aqProf\.dll|VtuneApi(32e)?\.dll|WinPixGpuCapturer\.dll|Display: FShaderMaterializationTableRegistry: Canonical table chunk not found', l)]      # cong cu do khong cai tren may, engine luon thu nap
    rc = [l for l in s.split('\n') if re.search(r'RemoteControl|LogPython|WebControl|ModelContextProtocol|LogHttpListener', l)]
    dem = dict(map_dung=bool(maps) and all('LV_DaoVongKiem_V2' in m for m in maps[-1:]), mot_pawn=len(pawn) == 1, mot_kiem=len(kiem) == 1, bo_v2=bool(bo) and '/Game/DVK/V2/' in bo[-1], toc_co_xuong='Toc co xuong' in s, am_du=bool(am) and am[-1] == (str(SO_AM), '0'), khong_loi=not xau, khong_remote=not rc, thoat_sach='LogExit: Exiting' in s)
    if not pawn and tdv: dem['mot_pawn'] = 'chi thay 1 pawn cua may thu'; dem['mot_kiem'] = 'khong liet ke o luot nay'      # getall chi chay o lan 1, lan 2
    lod = re.findall(r'ResolutionLodBiasDirectional = "([^"]+)"([^\n]*)', s)
    if lod: print('ResolutionLodBiasDirectional', lod); dem['bong_lod_-0.5'] = float(lod[-1][0]) == -.5
    if ED: xau = [l for l in xau if not re.search(r'LogHttpListener|LogModelContextProtocol', l)]; dem['khong_loi'] = not xau; [dem.pop(k) for k in ('mot_pawn', 'mot_kiem', 'khong_remote')]
    print('map', maps, '| pawn', pawn, '| kiem', len(kiem), '| am thanh', am, 'bang co', SO_AM, '| bo', bo); print('\n'.join(tdv[:1])); print(dem); loi += sum(not v for v in dem.values())
    for l in xau[:25]: print('  XAU', l[:260])
    for l in rc[:5]: print('  RC', l[:200])
print('KHONG DAT' if loi else 'DAT', loi); sys.exit(bool(loi))
