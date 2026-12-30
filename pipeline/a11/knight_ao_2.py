# -*- coding: utf-8 -*-
"""Lượt 2: thay map AO của Cloth và ArmorUpper trong Knight.spp. thu (gắn, xuất thử, KHÔNG lưu) | luu (cần bản dự phòng mới trùng hash) """
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys, json, glob, hashlib, runpy
sys.path.insert(0, DVK+'/pipeline')
import sp91, sp91_layers as L
G = DVK+'/'; K = G+'models/nhan-vat/painter/Knight.spp'; T = G+'models/nhan-vat/nguon/Armor/'; X = G+'models/chung/painter/xuat_thu_knight/'
AO = dict(Cloth=T+'Cloth_ao_v2.png', ArmorUpper=T+'ArmorUpper_ao_chain_v3.png')
MAPS = '''import substance_painter.textureset as t
result={s.name():{m:str(s.get_mesh_map_resource(getattr(t.MeshMapUsage,m))) for m in ('Normal','AO','Curvature','WorldSpaceNormal','Position','Thickness')} for s in t.all_texture_sets()}'''
h = lambda f: hashlib.sha256(open(f, 'rb').read()).hexdigest()
lop = lambda: [(m['name'], [l['name'] for l in m['stacks'][0]['layers']]) for m in L.structure()['materials']]
b = sp91.busy(); assert b['path'] == K and not b['busy'], b
if sys.argv[1] == 'thu':
    if b['dirty']: sys.exit('DUNG: co thay doi chua luu')
    m0, l0 = sp91.py(MAPS), lop()
    sp91.py('''import substance_painter.textureset as t, substance_painter.resource as r
for s,p in params['d'].items(): t.TextureSet.from_name(s).set_mesh_map_resource(t.MeshMapUsage.AO,r.import_project_resource(p,r.Usage.TEXTURE,name=p.split('/')[-1][:-4]).identifier())''', d=AO); L.idle()
    m1 = sp91.py(MAPS); print('map doi:', [(s, k) for s in m0 for k in m0[s] if m0[s][k] != m1[s][k]], 'lop giu nguyen:', lop() == l0)
    r = sp91.export(X+'sau2', ['Cloth', 'ArmorUpper', 'PK', 'ArmorLower'], 11); print('xuat', r['status'], len(r['files']))
else:
    d = sorted(glob.glob(G+'models/nhan-vat/painter/Knight_du_phong_*.spp'))[-1]; assert h(d) == h(K), 'du phong khong khop'; print('du phong', d)
    sp91.py('import substance_painter.project as p\np.save(p.ProjectSaveMode.Full)')
print(sp91.busy())
