# -*- coding: utf-8 -*-
"""Nhóm 3: lưới tĩnh của thành, đảo, vũ khí bãi, kiếm, tóc, phụ kiện. UCX lấy trong FBX, LOD nhập từ <tên>_LODn.fbx, Nanite theo cau_hinh.json.
Cần vật liệu của b2. Dự án tắt Interchange FBX (DefaultEngine.ini) nên cả FbxFactory lẫn import_lod đi đường FBX cũ, giống mock."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
for _m in ('dvk_bang', 'dvk_ue', 'dvk_fbx'): sys.modules.pop(_m, None)
sys.dont_write_bytecode = True
import unreal, dvk_bang as B, dvk_fbx
from dvk_ue import *

VER = 'l1'
N = Nhom('b3_luoi'); N.bc['luoi'] = {}
def dau_cua(m): return '|'.join([VER, str(m['nanite']), str(m['lod_m'])]+['%d_%d' % (os.stat(f).st_mtime, os.stat(f).st_size) for f in m['lod']])

def nhap_lod0(m):
    u = ui_fbx(); dat(u, import_mesh=True, import_as_skeletal=False, mesh_type_to_import=unreal.FBXImportType.FBXIT_STATIC_MESH)
    dat(u.get_editor_property('static_mesh_import_data'), combine_meshes=True, import_uniform_scale=1.0, convert_scene=True, convert_scene_unit=False, force_front_x_axis=False, transform_vertex_to_absolute=True,
        auto_generate_collision=False, one_convex_hull_per_ucx=True, generate_lightmap_u_vs=False, remove_degenerates=True, build_nanite=False,
        normal_import_method=unreal.FBXNormalImportMethod.FBXNIM_IMPORT_NORMALS, vertex_color_import_option=unreal.VertexColorImportOption.REPLACE)
    nhap(m['lod'][0], m['dich'], m['ten'], u); return nap(m['dich']+'/'+m['ten'])

def gan_vat_lieu(m, sm):
    ds = [str(s.get_editor_property('imported_material_slot_name')) for s in sm.get_editor_property('static_materials')]
    for i, s in enumerate(ds):
        k = B.mi_cho_slot(m['nhom'], m['ten'], s); a = nap_mi(k)
        if not a: N.loi(m['ten'], 'slot', s, '->', k, 'chưa có, chạy b2_vat_lieu.py trước'); continue
        if sm.get_material(i) != a: sm.set_material(i, a)
    return ds

def nhap_lod(m, sm):    # [CHUA THU] import_lod, set_lod_screen_sizes
    for i, f in enumerate(m['lod'][1:], 1):
        if SMS.import_lod(sm, i, f) != i: N.loi(m['ten'], 'không nhập được LOD', i); return
    n = SMS.get_lod_count(sm)
    if n != len(m['lod']): N.loi(m['ten'], 'có', n, 'LOD, cần', len(m['lod'])); return
    if len(m['lod_m']) < n-1: N.loi(m['ten'], 'thiếu khoảng cách LOD trong cau_hinh.json'); return
    s = [1.0]
    for x in m['lod_m'][:n-1]: s.append(min(s[-1]*.98, co_man_hinh(ban_kinh(sm), x)))
    if not SMS.set_lod_screen_sizes(sm, s): N.loi(m['ten'], 'không đặt được cỡ màn hình LOD')
    N.log(m['ten'], 'LOD', n, 'cỡ màn hình', [round(x, 4) for x in s])

def nanite(m, sm):
    ns = SMS.get_nanite_settings(sm)
    if ns.get_editor_property('enabled') == m['nanite'] and not (m['nanite'] and m['dia_hinh']): return
    dat(ns, enabled=m['nanite'])
    # Va chạm địa hình đọc từ lưới dự phòng của Nanite (StaticMesh.cpp, GetPhysicsTriMeshData), nên phải giữ đủ 100% tam giác. [CHUA THU]
    if m['dia_hinh']: dat(ns, generate_fallback=unreal.NaniteGenerateFallback.ENABLED, fallback_target=unreal.NaniteFallbackTarget.PERCENT_TRIANGLES, fallback_percent_triangles=1.0)
    SMS.set_nanite_settings(sm, ns, True)

def mot(m):
    p = m['dich']+'/'+m['ten']; dau = dau_cua(m); sm = con_moi(p, dau)
    if sm:
        truoc = [sm.get_material(i) for i in range(len(sm.get_editor_property('static_materials')))]; gan_vat_lieu(m, sm)
        if truoc != [sm.get_material(i) for i in range(len(truoc))]: EAL.save_loaded_asset(sm, False)
        N.bc['giu'] += 1; return
    so_loi = len(N.bc['loi']); cu = nap(p)
    if isinstance(cu, unreal.StaticMesh) and SMS.get_lod_count(cu) > 1: SMS.remove_lods(cu)    # LOD cũ không được sót lại khi số LOD giảm
    sm = nhap_lod0(m)
    if not isinstance(sm, unreal.StaticMesh): N.loi('không nhập được', m['lod'][0]); return
    if len(m['lod']) > 1: nhap_lod(m, sm)
    slot = gan_vat_lieu(m, sm); nanite(m, sm)
    if m['dia_hinh']: sm.get_editor_property('body_setup').set_editor_property('collision_trace_flag', unreal.CollisionTraceFlag.CTF_USE_COMPLEX_AS_SIMPLE)
    # đối chiếu với tệp nguồn
    r = dvk_fbx.tom_tat(m['lod'][0]); lo, hi = [min(x['min'][k] for x in r['mesh']) for k in range(3)], [max(x['max'][k] for x in r['mesh']) for k in range(3)]
    b = sm.get_bounding_box(); g = [b.min.x, b.min.y, b.min.z, b.max.x, b.max.y, b.max.z]; lech = max(abs(a-c) for a, c in zip(g, lo+hi)); ucx = SMS.get_convex_collision_count(sm)
    if lech > .2: N.loi(m['ten'], 'hộp bao lệch FBX', round(lech, 2), 'cm')
    if ucx != len(r['ucx']): N.loi(m['ten'], 'UCX', ucx, 'trong FBX', len(r['ucx']))
    if any(x['so_mau'] for x in r['mesh']) and not SMS.has_vertex_colors(sm): N.loi(m['ten'], 'mất màu đỉnh')
    if m['dia_hinh'] and SMS.get_num_uv_channels(sm, 0) < 2: N.loi(m['ten'], 'mất UV1')
    N.bc['luoi'][m['ten']] = dict(tam_giac=[sm.get_num_triangles(i) for i in range(SMS.get_lod_count(sm))], ucx=ucx, slot=slot, nanite=SMS.get_nanite_settings(sm).get_editor_property('enabled'), kich=[round(g[k+3]-g[k], 1) for k in range(3)])
    if len(N.bc['loi']) == so_loi: dong_dau(sm, dau)
    else: EAL.save_loaded_asset(sm, False)
    N.bc['moi'].append(p); N.log('lưới', m['ten'], N.bc['luoi'][m['ten']])

def chinh():
    chi = [x for x in os.environ.get('DVK_CHI', '').split(',') if x]      # DVK_CHI=SM_Tree_A,SM_Rock_A: nhập thử vài mẫu
    for m in B.ds_luoi():
        if chi and m['ten'] not in chi: continue
        try: mot(m)
        except Exception as e: N.loi(m['ten'], traceback.format_exc())
    if chi: N.loi('đang chạy thử với DVK_CHI, chưa nhập đủ')      # giữ cho chay.bat không coi là xong
N.chay(chinh)
