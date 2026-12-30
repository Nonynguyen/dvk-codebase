# -*- coding: utf-8 -*-
"""blender -b --factory-startup -P tao_mat_dat.py : nướng bản đồ mặt nền 1 m từ màu đỉnh địa hình (đúng công thức lớp của M_Ground) ra DVKGroundMap.inl và ảnh xem.
Chạy lại khi địa hình trong models/moi-truong/fbx/Island đổi. d = đất, bùn, lá rừng; c = cỏ; a = đá, đá rêu, sỏi bờ."""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy, sys, os, numpy as np
from mathutils.kdtree import KDTree
R = DVK+'/'; RA = R+'audio/_nguon/cpp_de_xuat/DVKGroundMap.inl'
P, C = [], []
for f in range(9):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.fbx(filepath=R+'models/moi-truong/fbx/Island/SM_IslandTerrain_%02d.fbx' % f)
    for o in bpy.data.objects:
        if o.type != 'MESH': continue
        me = o.data; n = len(me.vertices); co = np.zeros(n*3); me.vertices.foreach_get('co', co); co = co.reshape(-1, 3); M = np.array(o.matrix_world); co = co@M[:3, :3].T+M[:3, 3]
        a = me.color_attributes['Col']; c = np.zeros(len(a.data)*4); a.data.foreach_get('color_srgb', c); vi = np.zeros(len(me.loops), int); me.loops.foreach_get('vertex_index', vi); t = np.zeros((n, 4)); t[vi] = c.reshape(-1, 4); P.append(co); C.append(t)
P = np.concatenate(P); C = np.concatenate(C); kd = KDTree(len(P))
for i, p in enumerate(P): kd.insert((p[0], p[1], 0), i)
kd.balance(); on = P[P[:, 2] > 0]; X0, X1 = int(np.floor(on[:, 0].min())), int(np.ceil(on[:, 0].max())); Y0, Y1 = int(np.floor((-on[:, 1]).min())), int(np.ceil((-on[:, 1]).max()))
W, H = Y1-Y0, X1-X0; G = np.zeros((H, W), 'U1'); T = {'d': 0, 'c': 0, 'a': 0}
for i in range(H):
    for j in range(W):
        k = kd.find_n((X0+i+.5, -(Y0+j+.5), 0), 4); w = np.array([1/(d+.05) for _, _, d in k]); r, g, b, a = (C[[q for _, q, _ in k]]*w[:, None]).sum(0)/w.sum(); v = [1, r, b, a, a*.37, g]; s = np.zeros(6); s[0] = 1
        for q in range(1, 6): x = min(max((v[q]-.3)/.4, 0), 1); x = x*x*(3-2*x); s *= 1-x; s[q] += x
        e = {'d': s[0]+s[5], 'c': s[1], 'a': s[2]+s[3]+s[4]}; z = max(e, key=e.get); G[i, j] = z; T[z] += 1
dong = []; truoc = None
for r in G:
    s = ''.join(r); u = ''; k = 0
    while k < W:
        n = 1
        while k+n < W and s[k+n] == s[k]: n += 1
        u += '%s%d' % (s[k], n); k += n
    dong.append('' if u == truoc else u); truoc = u
os.makedirs(os.path.dirname(RA), exist_ok=True)
open(RA, 'w', encoding='utf-8', newline='\n').write('// Sinh bởi audio/_nguon/tao_mat_dat.py từ màu đỉnh địa hình. Đừng sửa tay.\n// Mỗi dòng là một hàng 1 m theo X; trong hàng là các đoạn theo Y: d đất, c cỏ, a đá, kèm số mét. Chuỗi rỗng: giống hàng trước.\nstatic const int32 GDVKGroundX0 = %d, GDVKGroundY0 = %d, GDVKGroundW = %d;\nstatic const ANSICHAR* const GDVKGroundRows[] = {\n%s\n};\n' % (X0, Y0, W, '\n'.join('\t"%s",' % d for d in dong)))
im = bpy.data.images.new('m', W, H); mau = {'d': (.35, .22, .12, 1), 'c': (.35, .6, .2, 1), 'a': (.6, .6, .65, 1)}; im.pixels.foreach_set(np.array([mau[z] for z in G.ravel()], 'f').ravel()); im.filepath_raw = R+'kit/reports/A22/02/mat_nen_ban_do.png'; im.file_format = 'PNG'; im.save()
print('MD', X0, Y0, W, H, T, os.path.getsize(RA))
