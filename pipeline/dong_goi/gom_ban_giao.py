# -*- coding: utf-8 -*-
"""A26: gom Delivery/<build_id>/Game, Source, Docs, manifest.json.
python gom_ban_giao.py <build_id>            thu kho: in se chep gi, dung luong, dieu kien con thieu. Khong ghi gi.
python gom_ban_giao.py <build_id> --ghi      gom that. Chi khi nguoi dieu phoi bao. Can tep pipeline/dong_goi/DUOC_GIAO.
python gom_ban_giao.py <build_id> --kiem     tinh lai sha256 cua Delivery da gom."""
import sys, os, json, re, shutil, hashlib, time, glob
sys.stdout.reconfigure(encoding='utf-8'); D = os.path.dirname(os.path.abspath(__file__)); G = os.path.normpath(os.path.join(D, '../..')); ID = sys.argv[1]; B = os.path.join(G, 'Build', ID); O = os.path.join(G, 'Delivery', ID); KIT = os.path.join(G, 'kit/reports')
def sha(p):
    h = hashlib.sha256()
    with open(p, 'rb') as f:
        while b := f.read(1 << 20): h.update(b)
    return h.hexdigest()
# (dich, nguon, duoi duoc lay hoac None)
NGUON = [('Source/Unreal/Config', 'game/DaoVongKiem/Config', None), ('Source/Unreal/Content', 'game/DaoVongKiem/Content', None), ('Source/Unreal/Source', 'game/DaoVongKiem/Source', None), ('Source/Unreal/Build', 'game/DaoVongKiem/Build', None),
    ('Source/Unreal/DaoVongKiem.uproject', 'game/DaoVongKiem/DaoVongKiem.uproject', None), ('Source/models', 'models', ('.blend', '.py', '.json', '.spp', '.fbx', '.png', '.tga', '.exr')), ('Source/anims', 'anims', ('.blend', '.py', '.sh', '.json', '.fbx')),
    ('Source/audio', 'audio', None), ('Source/pipeline', 'pipeline', ('.py', '.sh', '.bat', '.md', '.json', '.txt')), ('Source/kit', 'kit', ('.py', '.csv', '.json', '.md'))]
BO = re.compile(r'(^|/)(__pycache__|Intermediate|Saved|DerivedDataCache|Binaries|khoa|khoa_cho|khoa_mutex|sao_luu|ket_qua|node_modules|\.venv|venv|_tam|tam)(/|$)|\.blend\d+$|\.pyc$|\.log$|_ue\.log$', re.I)
def liet():
    ds = [('Game/'+f, os.path.join(B, 'Windows', f)) for f in json.load(open(os.path.join(B, 'build_manifest.json'), encoding='utf-8'))['tep']] if os.path.exists(os.path.join(B, 'build_manifest.json')) else []
    for d, n, duoi in NGUON:
        for goc in glob.glob(os.path.join(G, n)):
            if os.path.isfile(goc): ds.append((d if '*' not in n else d+'/'+os.path.basename(goc), goc)); continue
            for t, _, fs in os.walk(goc):
                for f in fs:
                    r = os.path.relpath(os.path.join(t, f), goc).replace('\\', '/')
                    if not BO.search(r) and (duoi is None or r.lower().endswith(duoi)): ds.append((d+'/'+r, os.path.join(t, f)))
    ds += [('Docs/build_manifest.json', os.path.join(B, 'build_manifest.json'))]
    for a in ('A23', 'A24', 'A25', 'A26'):
        L = sorted(glob.glob(os.path.join(KIT, a, '*/')))
        for t, _, fs in os.walk(L[-1]) if L else ():
            for f in fs:
                r = os.path.relpath(os.path.join(t, f), KIT).replace('\\', '/')
                if not r.endswith('.log') and '/goc/' not in r: ds.append(('Docs/'+r, os.path.join(t, f)))
    return ds
def dieu_kien():
    k = []; m = os.path.join(B, 'build_manifest.json')
    if not os.path.exists(m): return ['chưa có Build/%s/build_manifest.json' % ID]
    M = json.load(open(m, encoding='utf-8')); 
    if M['loi_cook']: k.append('cook có %d dòng Error' % M['loi_cook'])
    L = sorted(glob.glob(os.path.join(KIT, 'A24/*/perf.json'))); P = json.load(open(L[-1], encoding='utf-8')) if L else {}
    for p in ('P06', 'P14', 'P18'):
        x = P.get(p); k.append('A24 %s chưa đo trên bản này' % p) if not x or x['build_id'] != ID else (k.append('A24 %s không đạt: %.1f FPS, P95 %.1f ms' % (p, x['mean_fps'], x['p95_ms'])) if not x['target_met'] else None)
    L = sorted(glob.glob(os.path.join(KIT, 'A25/*/test_log.csv')))
    import csv
    for r in csv.DictReader(open(L[-1], encoding='utf-8-sig')) if L else ():
        if r['case'] == 'T14': continue
        if r['status'] != 'PASS': k.append('A25 %s %s' % (r['case'], r['status']))
        elif r['build'] and r['build'] != ID: k.append('A25 %s thử trên bản khác: %s' % (r['case'], r['build']))
    L = sorted(glob.glob(os.path.join(KIT, 'A25/*/defects.md')))
    for l in open(L[-1], encoding='utf-8') if L else ():
        c = [x.strip() for x in l.split('|')]
        if len(c) > 10 and c[1] in ('P0', 'P1') and c[10].upper() != 'PASS': k.append('lỗi mở %s %s' % (c[1], c[2]))
    return k
def readme():
    M = json.load(open(os.path.join(B, 'build_manifest.json'), encoding='utf-8')); s = open(os.path.join(D, 'README_choi.md'), encoding='utf-8').read(); return s.replace('{BUILD}', ID).replace('{CAU_HINH}', M['cau_hinh']).replace('{ENGINE}', M['engine'])
if '--kiem' in sys.argv:
    M = json.load(open(os.path.join(O, 'manifest.json'), encoding='utf-8')); sai = [f for f, x in M['tep'].items() if not os.path.isfile(os.path.join(O, f)) or sha(os.path.join(O, f)) != x['sha256']]; print('kiểm', len(M['tep']), 'tệp, sai hoặc thiếu', len(sai), sai[:10]); sys.exit(bool(sai))
ds = liet(); nhom = {}
for d, n in ds: k = '/'.join(d.split('/')[:2]) if d.startswith('Source') else d.split('/')[0]; a = nhom.setdefault(k, [0, 0]); a[0] += 1; a[1] += os.path.getsize(n) if os.path.exists(n) else 0
for k, (n, b) in sorted(nhom.items()): print('%-24s %6d tệp %9.1f MB' % (k, n, b/1e6))
can = sum(b for _, b in nhom.values()); print('tổng %.2f GB, ổ còn %.1f GB' % (can/1e9, shutil.disk_usage(G).free/1e9)); K = dieu_kien(); print('Điều kiện còn thiếu:', len(K)); [print(' -', x) for x in K]
if '--ghi' not in sys.argv: print('thử khô, chưa ghi gì'); sys.exit(0)
if not os.path.exists(os.path.join(D, 'DUOC_GIAO')): sys.exit('CHƯA ĐƯỢC PHÉP: thiếu pipeline/dong_goi/DUOC_GIAO')
if os.path.exists(O): sys.exit('ĐÃ CÓ '+O+', không ghi đè')
if shutil.disk_usage(G).free < can*1.1+5e9: sys.exit('Ổ KHÔNG ĐỦ CHỖ')
for d, n in ds:
    t = os.path.join(O, d); os.makedirs(os.path.dirname(t), exist_ok=True); shutil.copy2(n, t)
# khong dua khoa Android tu sinh va cau hinh Remote Control vao goi nguon
p = os.path.join(O, 'Source/Unreal/Config/DefaultEngine.ini'); s = open(p, encoding='utf-8-sig').read(); open(p, 'w', encoding='utf-8').write(re.sub(r'(?m)^SecurityToken=.*\n', '', s)); q = os.path.join(O, 'Source/Unreal/Config/DefaultRemoteControl.ini'); os.path.exists(q) and os.remove(q)
open(os.path.join(O, 'Docs/README.md'), 'w', encoding='utf-8').write(readme()); nhan = 'bản thử' if K else 'bản giao'
T = {os.path.relpath(os.path.join(t, f), O).replace('\\', '/'): os.path.join(t, f) for t, _, fs in os.walk(O) for f in fs}
json.dump(dict(build_id=ID, nhan=nhan, gom_luc=time.strftime('%Y-%m-%dT%H:%M:%S%z'), gioi_han=K, tong_tep=len(T), tong_byte=sum(map(os.path.getsize, T.values())), tep={k: dict(byte=os.path.getsize(v), sha256=sha(v)) for k, v in sorted(T.items())}), open(os.path.join(O, 'manifest.json'), 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
print('ĐÃ GOM', O, 'nhãn', nhan)
