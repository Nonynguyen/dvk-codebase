# -*- coding: utf-8 -*-
"""Đo hộp bao (m, trục UE) mọi lưới quanh bãi trận -> hop_tran.json; bề mặt vỏ cây (điểm mẫu, 3 mức LOD) -> kit/reports/LAU_DAI/D10/khung/cay.npz.
blender -b --factory-startup --python-exit-code 1 -P do_hop.py [-- <thư mục fbx thêm>]. Chạy lại khi đổi lưới."""
import bpy, glob, os, sys, json, numpy as np
D = os.path.dirname(os.path.abspath(__file__)); DVK = os.path.join(D, '../..'); F = DVK+'/models/moi-truong/fbx/'; o, cay = {}, {}; rng = np.random.default_rng(3); them = sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
fs = [f for d in ('Castle', 'Village', 'VillageProps', 'Weapons', 'LauDaiDo', 'TuSi') for f in glob.glob(F+d+'/SM_*.fbx')]+glob.glob(F+'Island/SM_[TRO]*_[ABC]*.fbx')+[f for d in them for f in glob.glob(d+'/**/SM_*.fbx', recursive=True)]
for f in fs:
    n = os.path.basename(f)[:-4]; lod = n.rpartition('_LOD')
    if lod[0] and not n.startswith('SM_Tree_') or n.startswith(('SM_Pho', 'SM_Lang_San')): continue
    [bpy.data.objects.remove(q) for q in list(bpy.data.objects)]; bpy.ops.import_scene.fbx(filepath=f); P = []
    for x in bpy.data.objects:
        if x.type != 'MESH' or x.name.startswith('UCX'): continue
        me = x.data; V = np.empty(len(me.vertices)*3); me.vertices.foreach_get('co', V); M = np.array(x.matrix_world); V = V.reshape(-1, 3)@M[:3, :3].T+M[:3, 3]; V[:, 1] *= -1; P.append(V)
        if n.startswith('SM_Tree_'):
            me.calc_loop_triangles(); T = np.array([t.vertices[:] for t in me.loop_triangles]); mi = np.array([t.material_index for t in me.loop_triangles]); vo = [i for i, m in enumerate(me.materials) if 'ark' in m.name]; T = T[np.isin(mi, vo)]; A, B, C = V[T[:, 0]], V[T[:, 1]], V[T[:, 2]]; s = np.linalg.norm(np.cross(B-A, C-A), axis=1)/2; k = rng.choice(len(T), 160000, p=s/s.sum()); a, b = rng.random((2, len(k))); w = a+b > 1; a[w], b[w] = 1-a[w], 1-b[w]; Q = A[k]+(B-A)[k]*a[:, None]+(C-A)[k]*b[:, None]; cay[n[8:]] = Q[(Q[:, 2] < 9) & (np.hypot(Q[:, 0], Q[:, 1]) < 7)].astype('f4')
    if P: P = np.vstack(P); o[n] = [round(float(q), 2) for q in (*P.min(0), *P.max(0))]
json.dump(o, open(D+'/hop_tran.json', 'w'), indent=0); d = DVK+'/kit/reports/LAU_DAI/D10/khung'; os.makedirs(d, exist_ok=True); np.savez_compressed(d+'/cay.npz', **cay); print('HOP', len(o), {k: len(v) for k, v in cay.items()})
