# -*- coding: utf-8 -*-
"""A03: khối 1 m có dấu mặt trước (mũi tên) và đỉnh (dấu cộng), mảng tường có UV. Xuất FBX tĩnh cùng thông số với pipeline/ue_testblock.py.
blender -b --factory-startup --disable-autoexec --python-exit-code 1 -P 1_luoi.py -- <thư mục FBX> <blend làm việc> <json số đo>
Trục Blender: mặt trước +X (UE +X, bắc), Z lên. Dấu khắc chìm 2 cm nên hộp bao vẫn đúng 1 m."""
import bpy, bmesh, json, sys, os
from mathutils import Vector
FB, BL, JS = sys.argv[sys.argv.index('--')+1:]
os.makedirs(FB, exist_ok=True); os.makedirs(os.path.dirname(BL), exist_ok=True)
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
def mat(n, c): m = bpy.data.materials.new(n); m.diffuse_color = c; return m
M = {n: mat(n, c) for n, c in dict(Khoi=(.5,.5,.5,1), DauTruoc=(.8,.05,.03,1), DauDinh=(.03,.2,.8,1), Test=(.4,.4,.42,1)).items()}
def khac(bm, ln, d, vt):
    """Khắc các ô phẳng lõm vào d mét, đáy lõm mang vật liệu vt."""
    r = bmesh.ops.extrude_face_region(bm, geom=ln); vs = [v for v in r['geom'] if isinstance(v, bmesh.types.BMVert)]
    fs = [f for f in r['geom'] if isinstance(f, bmesh.types.BMFace)]
    bmesh.ops.delete(bm, geom=ln, context='FACES_ONLY')
    for v in vs: v.co += d
    for f in fs: f.material_index = vt
def mat_co_dau(bm, da_giac, dat, vt, d):
    """Tạo một mặt vuông 1 m có đa giác dấu ở giữa: tô tam giác vùng quanh dấu rồi khắc dấu."""
    ngoai = [bm.verts.new(dat(*p)) for p in ((-.5,-.5),(.5,-.5),(.5,.5),(-.5,.5))]; trong = [bm.verts.new(dat(*p)) for p in da_giac]
    ed = [bm.edges.new((v[i], v[(i+1) % len(v)])) for v in (ngoai, trong) for i in range(len(v))]
    bmesh.ops.triangle_fill(bm, use_beauty=True, use_dissolve=False, edges=ed)
    huong = (dat(1,0)-dat(0,0)).cross(dat(0,1)-dat(0,0))
    f = bm.faces.new(trong); f.normal_update()
    if f.normal.dot(huong) < 0: f.normal_flip()
    khac(bm, [f], d, vt)
def lam(ten, bm, slot):
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new(ten); bm.to_mesh(me); bm.free()
    for s in slot: me.materials.append(M[s])
    o = bpy.data.objects.new(ten, me); bpy.context.collection.objects.link(o); return o
# khối: mặt trước +X có mũi tên chỉ lên, đỉnh +Z có dấu cộng
bm = bmesh.new(); z = lambda u, v: v+.5
MT = [(-.08,-.3),(.08,-.3),(.08,.05),(.22,.05),(0,.32),(-.22,.05),(-.08,.05)]
a, b = .07, .28
CO = [(-a,-b),(a,-b),(a,-a),(b,-a),(b,a),(a,a),(a,b),(-a,b),(-a,a),(-b,a),(-b,-a),(-a,-a)]
mat_co_dau(bm, MT, lambda u, v: Vector((.5, u, v+.5)), 1, Vector((-.02,0,0)))
mat_co_dau(bm, CO, lambda u, v: Vector((u, v, 1)), 2, Vector((0,0,-.02)))
for q in (((-.5,-.5,0),(-.5,.5,0),(.5,.5,0),(.5,-.5,0)), ((-.5,-.5,0),(-.5,-.5,1),(-.5,.5,1),(-.5,.5,0)), ((-.5,-.5,0),(.5,-.5,0),(.5,-.5,1),(-.5,-.5,1)), ((-.5,.5,0),(-.5,.5,1),(.5,.5,1),(.5,.5,0))):
    bm.faces.new([bm.verts.new(p) for p in q])
khoi = lam('SM_Test_Khoi1m', bm, ('Khoi','DauTruoc','DauDinh'))
bpy.context.view_layer.objects.active = khoi; khoi.select_set(True)
bpy.ops.object.mode_set(mode='EDIT'); bpy.ops.mesh.select_all(action='SELECT'); bpy.ops.uv.smart_project(island_margin=.02); bpy.ops.object.mode_set(mode='OBJECT'); khoi.select_set(False)
# tường 2 x 0,3 x 2 m, mặt trước +X chiếm UV vuông (u sang phải khi nhìn vào mặt, v lên), năm mặt còn lại ở dải đáy
bm = bmesh.new(); r = bmesh.ops.create_cube(bm, size=1)
for v in bm.verts: v.co = Vector((v.co.x*.3, v.co.y*2, (v.co.z+.5)*2))
bm.normal_update(); uv = bm.loops.layers.uv.new('UVMap'); k = 0
for f in bm.faces:
    if f.normal.x > .5:
        for l in f.loops: l[uv].uv = (.12+.86*(l.vert.co.y+1)/2, .12+.86*l.vert.co.z/2)
    else:
        n = f.normal; ax = [i for i in range(3) if abs(n[i]) < .5]; c = [[l.vert.co[i] for l in f.loops] for i in ax]
        for l in f.loops:
            p = [(l.vert.co[i]-min(q))/(max(q)-min(q)) for i, q in zip(ax, c)]; l[uv].uv = (.02+k*.19+p[0]*.17, .01+p[1]*.09)
        k += 1
tuong = lam('SM_Test_Tuong', bm, ('Test',))
so = {}
for o in (khoi, tuong):
    c = [v.co for v in o.data.vertices]; lo = [min(p[i] for p in c) for i in range(3)]; hi = [max(p[i] for p in c) for i in range(3)]
    bm = bmesh.new(); bm.from_mesh(o.data); ho = sum(1 for e in bm.edges if not e.is_manifold); vol = bm.calc_volume(signed=True); bm.free()
    so[o.name] = dict(min_m=[round(x, 5) for x in lo], max_m=[round(x, 5) for x in hi], scale=list(o.scale), goc=list(o.location), tam_giac=sum(len(p.vertices)-2 for p in o.data.polygons), canh_ho=ho, the_tich=round(vol, 4), uv=[u.name for u in o.data.uv_layers],
        tam_dau={m.name: [round(x, 4) for x in sum((p.center for p in o.data.polygons if p.material_index == i), Vector())/max(1, sum(p.material_index == i for p in o.data.polygons))] for i, m in enumerate(o.data.materials)})
    bpy.ops.object.select_all(action='DESELECT'); o.select_set(True)
    bpy.ops.export_scene.fbx(filepath=os.path.join(FB, o.name+'.fbx'), use_selection=True, apply_unit_scale=True, apply_scale_options='FBX_SCALE_NONE', global_scale=1.0,
        axis_forward='-Z', axis_up='Y', mesh_smooth_type='FACE', use_tspace=False, add_leaf_bones=False, bake_anim=False)
bpy.context.scene.unit_settings.system = 'METRIC'; tuong.location.y = 2.5
bpy.ops.wm.save_as_mainfile(filepath=BL)
json.dump(so, open(JS, 'w', encoding='utf-8'), indent=1, ensure_ascii=False); print(json.dumps(so, ensure_ascii=False))
