# -*- coding: utf-8 -*-
"""ban_ke.py van_tay <tep.json> | viet <Build/id> <cau hinh> <giay bien dich> <giay cook> | kiem <Build/id hoac ban chep> [manifest]
van_tay: sha256 cua Config, Content, Source, uproject, de biet ban chay lam tu nguon nao."""
import sys, os, json, hashlib, time, platform, re
G = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../..')); PJ = os.path.join(G, 'game/DaoVongKiem'); UE = (__import__('os').environ.get('DVK_UE') or 'C:/Program Files/Epic Games/UE_5.9')
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        while b := f.read(1 << 20): h.update(b)
    return h.hexdigest()
def tep(goc): return sorted(os.path.relpath(os.path.join(d, f), goc).replace('\\', '/') for d, _, fs in os.walk(goc) for f in fs)
def van_tay():
    nhom = {}
    for n in ('Config', 'Content', 'Source'):
        h = hashlib.sha256(); ds = tep(os.path.join(PJ, n))
        for f in ds: h.update(('%s %s\n' % (f, sha(os.path.join(PJ, n, f)))).encode())
        nhom[n] = dict(tep=len(ds), sha256=h.hexdigest())
    nhom['uproject'] = dict(tep=1, sha256=sha(os.path.join(PJ, 'DaoVongKiem.uproject'))); return nhom
def main():
    v = sys.argv[1]
    if v == 'van_tay': json.dump(van_tay(), open(sys.argv[2], 'w'), indent=1); return 0
    if v == 'viet':
        B, ch, a, b = sys.argv[2:6]; W = os.path.join(B, 'Windows'); truoc = json.load(open(os.path.join(B, 'log/van_tay.json'))); sau = van_tay()
        ver = json.load(open(UE+'/Engine/Build/Build.version')); lg = open(os.path.join(B, 'log/dong_goi.log'), encoding='utf-8', errors='replace').read()
        ini = open(PJ+'/Config/DefaultEngine.ini', encoding='utf-8-sig').read(); g = open(PJ+'/Config/DefaultGame.ini', encoding='utf-8-sig').read(); ds = tep(W)
        if not any(f.endswith('.exe') for f in ds) and not os.environ.get('KHO'): print('KHONG CO TEP CHAY trong', W); return 1
        m = dict(build_id=os.path.basename(B.rstrip('/')), tao_luc=time.strftime('%Y-%m-%dT%H:%M:%S%z'), cau_hinh=ch, nen_tang='Win64', engine='%(MajorVersion)d.%(MinorVersion)d.%(PatchVersion)d' % ver, engine_changelist=ver['Changelist'],
            phien_ban=re.search(r'ProjectVersion=(.*)', g).group(1), map_mac_dinh=re.search(r'GameDefaultMap=(\S+)', ini).group(1).split('.')[0], nguon=truoc, nguon_doi_luc_cook=truoc != sau,
            giay_bien_dich=int(a), giay_cook_dong_goi=int(b), loi_cook=len(re.findall(r'(?m)^.*Error: ', lg)), canh_bao_cook=len(re.findall(r'(?m)^.*Warning: ', lg)),
            tong_tep=len(ds), tong_byte=sum(os.path.getsize(os.path.join(W, f)) for f in ds), chay='Windows/DaoVongKiem.exe', tep={f: dict(byte=os.path.getsize(os.path.join(W, f)), sha256=sha(os.path.join(W, f))) for f in ds})
        json.dump(m, open(os.path.join(B, 'build_manifest.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
        print({k: x for k, x in m.items() if k not in ('tep', 'nguon')}); return 0
    if v == 'kiem':
        B = sys.argv[2]; m = json.load(open(sys.argv[3] if len(sys.argv) > 3 else os.path.join(B, 'build_manifest.json'), encoding='utf-8')); W = os.path.join(B, 'Windows')
        sai = [f for f, x in m['tep'].items() if not os.path.isfile(os.path.join(W, f)) or sha(os.path.join(W, f)) != x['sha256']]; them = [f for f in tep(W) if f not in m['tep']]
        print('kiem', m['build_id'], len(m['tep']), 'tep, sai hoac thieu', len(sai), sai[:5], 'tep la', len(them), them[:5]); return 1 if sai else 0
sys.exit(main())
