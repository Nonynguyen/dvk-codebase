# -*- coding: utf-8 -*-
"""blender -b --factory-startup -P do_mat_dat.py -- <lượt>...: lớp vật liệu nhìn thấy (màu đỉnh của địa hình, đúng công thức M_Ground) dưới từng bước chân -> mat_dat.json cạnh mỗi lượt."""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy, sys, csv, json, numpy as np
from mathutils.kdtree import KDTree
P, C = [], []
for f in ('00', '01', '02', '03', '04', '05', '06', '07', '08'):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=DVK+'/models/moi-truong/fbx/Island/SM_IslandTerrain_%s.fbx' % f)
    for o in bpy.data.objects:
        if o.type != 'MESH': continue
        me = o.data; n = len(me.vertices); co = np.zeros(n*3); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); M = np.array(o.matrix_world); co = co@M[:3, :3].T+M[:3, 3]
        a = me.color_attributes['Col']; c = np.zeros(len(a.data)*4); a.data.foreach_get('color_srgb', c); vi = np.zeros(len(me.loops), int); me.loops.foreach_get('vertex_index', vi); t = np.zeros((n, 4)); t[vi] = c.reshape(-1, 4); P.append(co); C.append(t)
P = np.concatenate(P); C = np.concatenate(C); kd = KDTree(len(P))
for i, p in enumerate(P): kd.insert((p[0], p[1], 0), i)
kd.balance(); LOP = ('Rung', 'Co', 'Bo', 'Da', 'Reu', 'Bun')
def lop(x, y):
    # hai mét chung quanh: 6 đỉnh gần nhất, trọng số nghịch khoảng cách
    k = kd.find_n((x/100, -y/100, 0), 6); w = np.array([1/(d+.05) for _, _, d in k]); R, G, B, A = (C[[i for _, i, _ in k]]*w[:, None]).sum(0)/w.sum()
    v = [1, R, B, A, A*.5*.74, G]; r = np.zeros(6); r[0] = 1
    for i in range(1, 6): s = np.clip((v[i]-.3)/.4, 0, 1); s = s*s*(3-2*s); r *= 1-s; r[i] += s
    return r
for D in sys.argv[sys.argv.index('--')+1:]:
    ra = []
    for r in csv.DictReader(open(D+'/am_su_kien.csv', encoding='utf-8')):
        if r['am'].startswith('SFX_Buoc'): w = lop(float(r['x']), float(r['y'])); ra.append(dict(t=float(r['t_game']), x=float(r['x']), y=float(r['y']), vung=r['vung'], am=r['mat_nen'].split(':')[0], **{l: round(float(q), 2) for l, q in zip(LOP, w)}))
    json.dump(ra, open(D+'/mat_dat.json', 'w'), ensure_ascii=False)
    from collections import defaultdict
    g = defaultdict(list); [g[(q['vung'], q['am'])].append([q[l] for l in LOP]) for q in ra]
    for k in sorted(g): print('MD', D.split('/')[-1], *k, len(g[k]), dict(zip(LOP, np.round(np.mean(g[k], 0), 2).tolist())))
