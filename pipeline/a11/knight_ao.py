# -*- coding: utf-8 -*-
"""Thay map AO của 3 bộ trong Knight.spp. Bước: mo (mở, xuất thử trước, gắn AO, xuất thử sau, KHÔNG lưu) | luu"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys, json
sys.path.insert(0, DVK+'/pipeline'); sys.path.insert(0, DVK+'/pipeline/a20')
import sp91, sp91_layers as L
G = DVK+'/'; K = G+'models/nhan-vat/painter/Knight.spp'; T = G+'models/nhan-vat/nguon/Armor/'; X = G+'models/chung/painter/xuat_thu_knight/'
S = ['Cloth', 'ArmorUpper', 'PK', 'ArmorLower']; AO = dict(ArmorUpper=T+'ArmorUpper_ao_chain_v2.png', ArmorLower=T+'ArmorLower_ao_v2.png', PK=T+'PK_ao_v2.png')
MAPS = '''import substance_painter.textureset as t
result={s.name():{m:str(s.get_mesh_map_resource(getattr(t.MeshMapUsage,m))) for m in ('Normal','AO','Curvature','WorldSpaceNormal','Position','Thickness')} for s in t.all_texture_sets()}'''
cay = lambda: json.dumps([[m['name'], m['stacks']] for m in L.structure()['materials']], sort_keys=True)
if sys.argv[1] == 'mo':
    b = sp91.busy(); assert not b['dirty'] and not b['busy'], b
    if b['open'] and b['path'] != K: sp91.py('import substance_painter.project as p\np.close()'); L.wait(lambda: not sp91.busy()['open'], 60)
    if not sp91.busy()['open']: sp91.py("import substance_painter.project as p\np.open(params['p'])", p=K)
    L.wait(lambda: (lambda b: b['open'] and b['edit'] and not b['busy'])(sp91.busy()), 240); b = sp91.busy(); assert b['path'] == K, b
    m0 = sp91.py(MAPS); lop0 = [(m['name'], len(m['stacks'][0]['layers'])) for m in L.structure()['materials']]; print(lop0, sp91.sets())
    r = sp91.export(X+'truoc', S, 11); print('truoc', r['status'], len(r['files']), flush=True)
    sp91.py('''import substance_painter.textureset as t, substance_painter.resource as r
for s,p in params['d'].items(): t.TextureSet.from_name(s).set_mesh_map_resource(t.MeshMapUsage.AO,r.import_project_resource(p,r.Usage.TEXTURE,name=s+'_mesh_AO_v2').identifier())''', d=AO); L.idle()
    m1 = sp91.py(MAPS); print('map doi:', [(s, k) for s in m0 for k in m0[s] if m0[s][k] != m1[s][k]]); print([(m['name'], len(m['stacks'][0]['layers'])) for m in L.structure()['materials']] == lop0)
    r = sp91.export(X+'sau', S, 11); print('sau', r['status'], len(r['files'])); json.dump(dict(truoc=m0, sau=m1), open(X+'maps.json', 'w'), indent=1)
elif sys.argv[1] == 'luu':
    b = sp91.busy(); assert b['path'] == K and not b['busy'], b
    print(sp91.py('import substance_painter.project as p\np.save(p.ProjectSaveMode.Full)\nresult=p.file_path()'))
print(sp91.busy())
