# -*- coding: utf-8 -*-
"""Sword.spp đang mở: bake 1K theo tên lưới, xuất ảnh mesh map, rồi gắn Normal và AO 2K đang dùng. Ghi bake_log."""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys, csv, time, json
sys.path.insert(0, DVK+'/pipeline')
import sp91, sp91_layers as L
G = DVK+'/'; R = G+'kit/reports/A11/03/'; b = sp91.busy(); assert b['path'].endswith('/Sword.spp'), b
F, Re = .004, .006; t = time.time()
r = sp91.bake('Sword', high=G+'models/chung/painter/luoi/Sword_high.fbx', size_log2=10, match_by_name=True, front=F, rear=Re, timeout=420); print(r, round(time.time()-t), 's', flush=True)
if 'Success' not in r[0]: sys.exit(1)
L.edition()
MAP = dict(Normal='normal_base', AO='ambient_occlusion', Curvature='curvature', WorldSpaceNormal='world_space_normals', Position='position')
o = sp91.py('''import substance_painter.export as x
ms=[{"fileName":"Sword_bake_"+k,"channels":[{"destChannel":c,"srcChannel":("L" if k in ("AO","Curvature") else c),"srcMapType":"meshMap","srcMapName":n} for c in "RGB"],"parameters":{"fileFormat":"png","bitDepth":"8","dithering":False,"sizeLog2":10,"paddingAlgorithm":"infinite"}} for k,n in params["m"].items()]
r=x.export_project_textures({"exportPath":params["o"],"exportShaderParams":False,"defaultExportPreset":"B","exportPresets":[{"name":"B","maps":ms}],"exportList":[{"rootPath":"Sword"}]})
result=[str(r.status),r.message,[f for v in r.textures.values() for f in v]]''', m=MAP, o=R+'bake'); print(o)
k = G+'models/chung/painter/kenh/Sword_'
print(sp91.py('''import substance_painter.textureset as t, substance_painter.resource as r
s=t.TextureSet.from_name('Sword')
for u,p in params['d'].items(): s.set_mesh_map_resource(getattr(t.MeshMapUsage,u),r.import_project_resource(p,r.Usage.TEXTURE,name='Sword_mesh_'+u).identifier())
result={u:str(s.get_mesh_map_resource(getattr(t.MeshMapUsage,u))) for u in params['m']}''', d=dict(Normal=k+'N.png', AO=k+'AO.png'), m=list(MAP)))
with open(R+'bake_log_kiem_painter.csv', 'w', newline='', encoding='utf-8-sig') as f:
    w = csv.writer(f); w.writerow(['texture_set', 'map', 'co_bake', 'luoi_thap', 'luoi_cao', 'cach_ghep', 'truoc', 'sau', 'ket_qua', 'dang_gan_trong_spp'])
    for m in MAP: w.writerow(['Sword', m, 1024, 'Sword_low.fbx', 'Sword_high.fbx', 'By Mesh Name _low/_high', F, Re, r[0], 'T_Sword_%s 2048 (bake Cycles, dang dung trong UE)' % ('N' if m == 'Normal' else 'ORM kenh R') if m in ('Normal', 'AO') else 'ban bake Painter 1024'])
