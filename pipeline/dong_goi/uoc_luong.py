# -*- coding: utf-8 -*-
"""Uoc luong truoc khi cook, khong can UE: goi nao duoc cook (theo tham chieu doc tu bang ten trong uasset), goi nao bi bo, bao nhieu vat lieu, dung luong.
Chi la uoc luong: bang ten co the co duong dan khong phai tham chieu cung. Danh sach that nam trong log cook."""
import os, re, sys, collections
sys.stdout.reconfigure(encoding='utf-8'); C = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../game/DaoVongKiem/Content'))
F = {'/Game/'+os.path.relpath(os.path.join(t, f), C).replace('\\', '/').rsplit('.', 1)[0]: os.path.join(t, f) for t, _, fs in os.walk(C) for f in fs if f.endswith(('.uasset', '.umap'))}
D, E = {}, collections.Counter()
for k, p in F.items():
    b = open(p, 'rb').read(); D[k] = {m.decode() for m in re.findall(rb'/Game/[\w/]+', b)} & set(F)-{k}
    for m in set(re.findall(rb'/Engine/[\w/]+', b)): E[m.decode()] += 1
goc = ['/Game/DVK/V2/Maps/LV_DaoVongKiem_V2']+[k for k in F if re.match(r'/Game/DVK/V2/(Character|Anim|Audio)/', k)]; di = {}; q = [(g, None) for g in goc]
while q:
    k, tu = q.pop()
    if k in di: continue
    di[k] = tu; q += [(x, k) for x in D[k]]
def nhom(ds):
    n = collections.defaultdict(lambda: [0, 0])
    for k in ds: a = n['/'.join(k.split('/')[:5 if '/V2/' in k else 4])]; a[0] += 1; a[1] += os.path.getsize(F[k])
    return n
for ten, ds in (('DUOC COOK', di), ('BI BO', set(F)-set(di))):
    print('%s: %d gói, %.0f MB (tệp editor)' % (ten, len(ds), sum(os.path.getsize(F[k]) for k in ds)/1e6)); [print('   %-36s %4d %8.1f MB' % (a, *(b[0], b[1]/1e6))) for a, b in sorted(nhom(ds).items())]
la = [k for k in di if '/V2/' not in k]; print('ngoài V2 mà bị kéo vào:', len(la), [(k, di[k]) for k in la[:10]]); print('map được cook:', [k for k in di if F[k].endswith('.umap')])
vl = [k for k in di if '/Materials/' in k]; print('vật liệu gốc:', [k.split('/')[-1] for k in vl if k.split('/')[-1].startswith('M_')]); print('vật liệu con:', sum(k.split('/')[-1].startswith('MI_') for k in vl))
print('V2 bị bỏ:', sorted(k for k in set(F)-set(di) if '/V2/' in k)); print('engine hay dùng:', [k for k, _ in E.most_common(400) if not re.search(r'EditorMaterials|EngineResources/Default|/Engine/Transient', k)][:12])
