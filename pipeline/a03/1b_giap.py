# -*- coding: utf-8 -*-
"""A03: giáp vai thử lấy từ bản làm việc (chỉ đọc), cùng thông số FBX với 1_luoi.py. Dời gốc về giữa đáy để dễ đặt.
blender -b --factory-startup --disable-autoexec models/nhan-vat/blender/Knight_v004.blend --python-exit-code 1 -P 1b_giap.py -- <fbx ra> <json>"""
import bpy, sys, json
from mathutils import Matrix
F, J = sys.argv[sys.argv.index('--')+1:]
g = bpy.data.objects['giap_ba_vai_low']; me = bpy.data.meshes.new_from_object(g.evaluated_get(bpy.context.evaluated_depsgraph_get())); me.transform(g.matrix_world)
q = [[f(v.co[i] for v in me.vertices) for i in range(3)] for f in (min, max)]; me.transform(Matrix.Translation((-(q[0][0]+q[1][0])/2, -(q[0][1]+q[1][1])/2, -q[0][2])))
o = bpy.data.objects.new('SM_Test_Giap', me); bpy.context.scene.collection.objects.link(o); bpy.ops.object.select_all(action='DESELECT'); o.select_set(True); bpy.context.view_layer.objects.active = o
bpy.ops.export_scene.fbx(filepath=F, use_selection=True, apply_unit_scale=True, apply_scale_options='FBX_SCALE_NONE', global_scale=1.0, axis_forward='-Z', axis_up='Y', mesh_smooth_type='FACE', use_tspace=False, add_leaf_bones=False, bake_anim=False)
r = dict(nguon='Knight_v004.blend / giap_ba_vai_low', kich_m=[round(b-a, 5) for a, b in zip(*q)], vi_tri_goc_m=[[round(x, 4) for x in p] for p in q], tam_giac=sum(len(p.vertices)-2 for p in me.polygons)); json.dump(r, open(J, 'w', encoding='utf-8'), indent=1); print(r)
