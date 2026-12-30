# -*- coding: utf-8 -*-
"""A13: nhập SK_Hair (LOD0..2, cùng skeleton với SK_NuHiepSi), gán MI_Hair, ghi DA_KnightSetup.hair_skel nếu C++ đã có trường đó.
Kèm phần kiểm chỉ đọc cho A08, A10: cây xương, chiều cao, slot, scale. Không sửa SK_NuHiepSi. Chạy: khoa.sh lay a13, rồi UE -ExecutePythonScript."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
for _m in ('dvk_bang', 'dvk_ue', 'dvk_fbx'): sys.modules.pop(_m, None)
sys.dont_write_bytecode = True
import unreal, math, dvk_bang as B
from dvk_ue import *
N = Nhom('a13_toc'); CHAR = B.UE+'/Character'; SKP, SKEL, HP, LSP = CHAR+'/SK_NuHiepSi', CHAR+'/SK_NuHiepSi_Skeleton', CHAR+'/SK_Hair', CHAR+'/LS_SK_Hair'
SRC = B.GOC+'/models/nhan-vat/fbx/Hair_xuong/'; SUB = unreal.get_editor_subsystem(unreal.SkeletalMeshEditorSubsystem); EXT = unreal.AnimPoseExtensions
DOI = [4.5, 10.0]         # mét: LOD0 tới 4,5 m (gồm camera chơi 3 m), LOD1 tới 10 m, xa hơn LOD2; góc nhìn 75 độ, khung 16:9
def cay(sk):
    p = EXT.get_reference_pose(sk.get_editor_property('skeleton')); return p, [str(n) for n in EXT.get_bone_names(p)]
def chinh():
    skel = nap(SKEL); body = nap(SKP); f = SRC+'SK_Hair.fbx'; dau = 'h5|'+'|'.join('%d' % os.stat(SRC+'SK_Hair%s.fbx' % s).st_mtime for s in ('', '_LOD1', '_LOD2')); h = con_moi(HP, dau)
    p0, ten0 = cay(body)
    if not h:
        if EAL.does_asset_exist(HP): EAL.delete_asset(HP)      # nhập đè giữ mục giảm lưới của lần trước (LOD0 còn 56%), nên xóa rồi nhập mới; DA_KnightSetup ghi lại bên dưới
        u = ui_fbx(); dat(u, import_mesh=True, import_as_skeletal=True, mesh_type_to_import=unreal.FBXImportType.FBXIT_SKELETAL_MESH, create_physics_asset=False, skeleton=skel)
        dat(u.get_editor_property('skeletal_mesh_import_data'), import_uniform_scale=1.0, convert_scene=True, convert_scene_unit=False, force_front_x_axis=False, import_morph_targets=False, use_t0_as_ref_pose=False,
            normal_import_method=unreal.FBXNormalImportMethod.FBXNIM_IMPORT_NORMALS, update_skeleton_reference_pose=False, vertex_color_import_option=unreal.VertexColorImportOption.REPLACE)
        N.log('nhập', nhap(f, CHAR, 'SK_Hair', u)); h = nap(HP)
        for i in (1, 2): N.log('LOD', i, SUB.import_lod(h, i, SRC+'SK_Hair_LOD%d.fbx' % i))
        N.bc['moi'].append(HP)
    if h.get_editor_property('skeleton') != skel: N.loi('SK_Hair dùng skeleton khác', h.get_editor_property('skeleton'))
    mi = nap_mi('MI_Hair') if 'nap_mi' in globals() else nap(B.UE+'/Materials/MI_Hair'); ms = h.get_editor_property('materials')
    for i, m in enumerate(ms): m.set_editor_property('material_interface', mi); ms[i] = m
    h.set_editor_property('materials', ms)
    ls = nap(LSP) or AT.create_asset('LS_SK_Hair', CHAR, unreal.SkeletalMeshLODSettings, unreal.DataAssetFactory())
    # HairSk dùng khung bao cố định của thân (C++: bComponentUseFixedSkelBounds), nên cỡ màn hình = 2,317 x bán kính thân / khoảng cách
    MAN = [1.0]+[round(2.317*body.get_bounds().sphere_radius/(100*d), 4) for d in DOI]; N.log('đổi LOD tại', DOI, 'm, cỡ', MAN, 'bán kính thân', round(body.get_bounds().sphere_radius, 1))
    try:
        g = []
        for s in MAN: q = unreal.SkeletalMeshLODGroupSettings(); x = unreal.PerPlatformFloat(); x.set_editor_property('default', s); q.set_editor_property('screen_size', x); r = q.get_editor_property('reduction_settings'); dat(r, num_of_triangles_percentage=1.0, num_of_vert_percentage=1.0, max_deviation_percentage=0.0); q.set_editor_property('reduction_settings', r); g.append(q)
        ls.set_editor_property('lod_groups', g); EAL.save_loaded_asset(ls, False); h.set_editor_property('lod_settings', None); h.set_editor_property('lod_settings', ls)
    except Exception as e: N.canh('LODSettings', e)
    n = SUB.get_lod_count(h); N.bc['toc'] = dict(lod=n, dinh=[SUB.get_num_verts(h, i) for i in range(n)], slot=[str(m.get_editor_property('material_slot_name')) for m in ms], vat_lieu=mi.get_name(), ban_kinh=round(h.get_bounds().sphere_radius, 2)); N.log('SK_Hair', N.bc['toc'])
    if n != 3 or not all(.98 < a/b < 1.02 for a, b in zip(N.bc['toc']['dinh'], (16858, 11008, 5826))): N.loi('SK_Hair có', n, 'LOD, đỉnh', N.bc['toc']['dinh'], ', cần 16858 11008 5826')
    else: EAL.save_loaded_asset(h, False)      # ngưỡng LOD nằm trong lưới, phải lưu lưới
    try: N.log('ngưỡng LOD trong lưới', [round(q.get_editor_property('screen_size').get_editor_property('default'), 4) for q in h.get_editor_property('lod_info')])
    except Exception as e: N.log('không đọc được lod_info', str(e)[:120])
    b = mi.get_base_material(); N.bc['mi_hair'] = dict(blend=str(b.get_editor_property('blend_mode')), hai_mat=b.get_editor_property('two_sided'), nguong=b.get_editor_property('opacity_mask_clip_value'), cho_xuong=b.get_editor_property('used_with_skeletal_mesh')); N.log('MI_Hair', N.bc['mi_hair'])
    if not N.bc['mi_hair']['cho_xuong']:      # b2 dựng lại M_Hair thì cờ này mất; chạy lại script này sau b2
        b.set_editor_property('used_with_skeletal_mesh', True); MEL.recompile_material(b); EAL.save_loaded_asset(b, False); N.bc['mi_hair']['cho_xuong'] = b.get_editor_property('used_with_skeletal_mesh'); N.log('bật used_with_skeletal_mesh cho M_Hair:', N.bc['mi_hair']['cho_xuong'])
    # Lọn tóc ngược sáng bị đen vì Default Lit không cho sáng xuyên. Two Sided Foliage với màu xuyên = màu gốc x TruyenSang.
    if b.get_editor_property('shading_model') != unreal.MaterialShadingModel.MSM_TWO_SIDED_FOLIAGE:
        goc = MEL.get_material_property_input_node(b, P.MP_BASE_COLOR); x = MEL.create_material_expression(b, unreal.MaterialExpressionScalarParameter, -900, 900); dat(x, parameter_name='TruyenSang', default_value=.45)
        y = MEL.create_material_expression(b, unreal.MaterialExpressionMultiply, -500, 900); ok = [MEL.connect_material_expressions(goc, '', y, 'A'), MEL.connect_material_expressions(x, '', y, 'B'), MEL.connect_material_property(y, '', P.MP_SUBSURFACE_COLOR)]
        b.set_editor_property('shading_model', unreal.MaterialShadingModel.MSM_TWO_SIDED_FOLIAGE); er = MEL.recompile_material(b); EAL.save_loaded_asset(b, False); N.log('M_Hair -> Two Sided Foliage', ok, er)
        if not all(ok) or er: N.loi('M_Hair', ok, er)
    dong_dau(h, dau)
    da = nap(CHAR+'/DA_KnightSetup')
    try: da.set_editor_property('hair_skel', h); EAL.save_loaded_asset(da, False); N.log('DA_KnightSetup.hair_skel = SK_Hair')
    except Exception as e: N.canh('DA_KnightSetup chưa có hair_skel (C++ chưa biên dịch):', str(e)[:120])
    # ---- kiểm chỉ đọc cho A08, A10
    W = unreal.AnimPoseSpaces.WORLD; Lc = unreal.AnimPoseSpaces.LOCAL; tt = []; goc = []
    for x in ten0:
        t = EXT.get_ref_bone_pose(p0, x, W) if hasattr(EXT, 'get_ref_bone_pose') else EXT.get_bone_pose(p0, x, W); l = EXT.get_ref_bone_pose(p0, x, Lc) if hasattr(EXT, 'get_ref_bone_pose') else EXT.get_bone_pose(p0, x, Lc)
        s = l.scale3d; tt.append(dict(ten=x, the_gioi_cm=[round(v, 3) for v in (t.translation.x, t.translation.y, t.translation.z)], scale=[round(v, 5) for v in (s.x, s.y, s.z)]))
    try: cha = {x: str(unreal.AnimationLibrary.find_bone_path_to_root(nap(B.UE+'/Anim/AS_Idle'), x)[1]) if x != 'root' else '' for x in ten0}
    except Exception as e: N.canh('cha', e); cha = {}
    b = body.get_bounds(); s = [round(v, 3) for v in (b.origin.z-b.box_extent.z, b.origin.z+b.box_extent.z)]
    N.bc['than'] = dict(so_xuong=len(ten0), xuong=tt, cha=cha, scale_khac_1=[q['ten'] for q in tt if max(abs(v-1) for v in q['scale']) > 1e-3], bounds_z=s, lod=SUB.get_lod_count(body), dinh=SUB.get_num_verts(body, 0), slot=[str(m.get_editor_property('material_slot_name')) for m in body.get_editor_property('materials')])
    N.log('thân', {k: v for k, v in N.bc['than'].items() if k not in ('xuong', 'cha')})
N.chay(chinh)
