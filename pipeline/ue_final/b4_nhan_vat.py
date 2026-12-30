# -*- coding: utf-8 -*-
"""Nhóm 4: SK_NuHiepSi, mọi clip AS_*, montage chém, notify, DA_KnightSetup. Cần b2 (vật liệu) và b3 (kiếm, tóc, phụ kiện).
Thư mục nguồn: cau_hinh.json > nhan_vat.thu_muc hoặc biến DVK_NHAN_VAT. Thời lượng, tốc độ, notify: anim_info.json."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
for _m in ('dvk_bang', 'dvk_ue', 'dvk_fbx'): sys.modules.pop(_m, None)
sys.dont_write_bytecode = True
import unreal, dvk_bang as B, dvk_fbx
from dvk_ue import *

VER = 'n1'
N = Nhom('b4_nhan_vat'); AL = unreal.AnimationLibrary
CHAR, ANIM = B.UE+'/Character', B.UE+'/Anim'; SKP, SKEL = CHAR+'/SK_NuHiepSi', CHAR+'/SK_NuHiepSi_Skeleton'
NV = B.nhan_vat()
def dau_tep(f): st = os.stat(f); return '%s|%s|%d_%d' % (VER, f.replace(B.GOC, ''), st.st_mtime, st.st_size)

def nhap_sk():
    """(SkeletalMesh, có vừa nhập lại không)"""
    dau = dau_tep(NV['sk']); sk = con_moi(SKP, dau); moi = sk is None
    if moi:
        u = ui_fbx(); dat(u, import_mesh=True, import_as_skeletal=True, mesh_type_to_import=unreal.FBXImportType.FBXIT_SKELETAL_MESH, create_physics_asset=False)
        if EAL.does_asset_exist(SKEL): dat(u, skeleton=EAL.load_asset(SKEL))
        dat(u.get_editor_property('skeletal_mesh_import_data'), import_uniform_scale=1.0, convert_scene=True, convert_scene_unit=False, force_front_x_axis=False, import_morph_targets=False, use_t0_as_ref_pose=False,
            normal_import_method=unreal.FBXNormalImportMethod.FBXNIM_IMPORT_NORMALS, update_skeleton_reference_pose=True)
        N.log('nhập SK', nhap(NV['sk'], CHAR, 'SK_NuHiepSi', u)); sk = nap(SKP)
    if not isinstance(sk, unreal.SkeletalMesh): N.loi('không nhập được', NV['sk']); return None, moi
    ms = sk.get_editor_property('materials'); slot = []
    for i, m in enumerate(ms):
        s = str(m.get_editor_property('imported_material_slot_name')); slot.append(s); k = B.mi_cho_slot('Character', 'SK_NuHiepSi', s); a = nap_mi(k)
        if a: m.set_editor_property('material_interface', a); ms[i] = m
        else: N.loi('SK slot', s, '->', k, 'chưa có, chạy b2_vat_lieu.py trước')
    sk.set_editor_property('materials', ms); b = sk.get_bounds(); cao = b.box_extent.z*2; lo, hi = B.CH['nhan_vat']['cao_cm']
    N.bc['sk'] = dict(nguon=NV['sk'].replace(B.GOC+'/', ''), cao=round(cao, 2), day=round(b.origin.z-b.box_extent.z, 2), slot=slot); N.log('SK', N.bc['sk'])
    if not lo <= cao <= hi: N.loi('SK cao', round(cao, 1), 'cm, cần', lo, hi)
    EAL.save_loaded_asset(sk.get_editor_property('skeleton'), False)
    if moi: N.bc['moi'].append(SKP)
    else: N.bc['giu'] += 1
    return sk, moi

def kiem_retarget(skel):
    """Translation Retargeting phải là Animation. Python không ghi được USkeleton.BoneTree (VisibleAnywhere) nên việc ĐẶT nằm ở hàm C++ của bản vá;
    sau đó đọc lại để kiểm. Mặc định khi nhập đã là Animation (mock ghi nhận 6 lần), nên chưa có bản vá thì vẫn kiểm được. [CHUA THU]"""
    can = B.CH['nhan_vat']['xuong_retarget_animation']; EXT = unreal.AnimPoseExtensions
    dat_ = getattr(unreal.DVKEditorTools, 'set_translation_retarget_animation', None)
    if dat_:
        n = dat_(skel, can)
        if n != len(can): N.loi('đặt Translation Retargeting được', n, 'trên', len(can), 'xương')
        EAL.save_loaded_asset(skel, False)
    try:
        ten = [str(n) for n in EXT.get_bone_names(EXT.get_reference_pose(skel))]; cay = skel.get_editor_property('bone_tree')
    except Exception as e: N.canh('không đọc được bone_tree (%s). Mở SK_NuHiepSi_Skeleton, Show Retargeting Options, xem 5 xương %s = Animation' % (e, can)); return
    thieu = [x for x in can if x not in ten]
    if thieu: N.loi('skeleton thiếu xương', thieu); return
    if len(ten) != len(cay): N.canh('bone_tree', len(cay), 'xương, tư thế gốc', len(ten), '- phải xem tay'); return
    kq = {x: str(cay[ten.index(x)].get_editor_property('translation_retargeting_mode')) for x in can}; N.bc['retarget'] = kq
    sai = [x for x, k in kq.items() if k.upper().split('.')[-1].split(':')[0].strip(' >') not in ('ANIMATION', '0')]
    if sai: N.loi('Translation Retargeting khác Animation ở', sai, '- sửa tay trong Skeleton Editor (Show Retargeting Options)', kq)
    else: N.log('Translation Retargeting = Animation:', can)

def nhap_clip(ten, f, skel, buoc):
    p = ANIM+'/'+ten; I = B.anim_info()['clip'].get(ten, {}); dinh = I.get('notify_luoi_nhanh_nhat_s'); dau = '%s|%s' % (dau_tep(f), dinh); sq = None if buoc else con_moi(p, dau)
    if sq: N.bc['giu'] += 1; return sq
    u = ui_fbx(); dat(u, import_mesh=False, import_as_skeletal=True, import_animations=True, mesh_type_to_import=unreal.FBXImportType.FBXIT_ANIMATION, skeleton=skel)
    dat(u.get_editor_property('anim_sequence_import_data'), import_uniform_scale=1.0, convert_scene=True, convert_scene_unit=False, force_front_x_axis=False, animation_length=unreal.FBXAnimationLengthImportType.FBXALIT_EXPORTED_TIME,
        import_bone_tracks=True, remove_redundant_keys=False, use_default_sample_rate=False)
    ra = nhap(f, ANIM, ten, u)
    if not EAL.does_asset_exist(p) and ra: EAL.rename_asset(ra[0].split('.')[0], p)      # tên theo take
    sq = nap(p)
    if not isinstance(sq, unreal.AnimSequence): N.loi('không nhập được', f); return None
    dat(sq, enable_root_motion=False); dai = sq.get_play_length(); can = I.get('dai_s')
    if can is None: N.canh(ten, 'không có trong anim_info.json')
    elif abs(dai-can) > B.CH['nhan_vat']['lech_giay_clip']: N.loi(ten, 'dài %.3f s, anim_info %.3f s: khác bộ' % (dai, can)); return sq
    if 'DVK' in [str(t) for t in AL.get_animation_notify_track_names(sq)]: AL.remove_animation_notify_track(sq, 'DVK')
    if dinh:
        AL.add_animation_notify_track(sq, 'DVK', unreal.LinearColor(1, .8, .2, 1)); [AL.add_animation_notify_event(sq, 'DVK', float(x), unreal.DVKNotify_SlashPeak) for x in (dinh if isinstance(dinh, list) else [dinh])]
    dong_dau(sq, dau); N.bc['moi'].append(p); N.log('clip', ten, '%.3f s' % dai, 'notify', dinh); return sq

def montage(ten_clip, skel):
    sq = nap(ANIM+'/'+ten_clip)
    if not sq: return None
    ten = 'AM'+ten_clip[2:]; p = ANIM+'/'+ten; mo = nap(p)
    if not mo:
        f = unreal.AnimMontageFactory(); dat(f, source_animation=sq, target_skeleton=skel); mo = AT.create_asset(ten, ANIM, unreal.AnimMontage, f)
    if not mo: N.loi('không tạo được', p); return None
    if abs(mo.get_play_length()-sq.get_play_length()) > .005: unreal.DVKEditorTools.sync_montage(mo, sq)
    vao, ra = B.blend(ten_clip)
    for q, t in (('blend_in', vao), ('blend_out', ra)):
        if t is None: N.canh(ten_clip, 'anim_info không có', q); continue
        a = mo.get_editor_property(q); dat(a, blend_time=t); mo.set_editor_property(q, a)
    EAL.save_loaded_asset(mo, False); N.log(ten, '%.3f s' % mo.get_play_length(), 'trộn', vao, ra); return mo

def dong_tac(ten, clip):
    """DVKMove từ anim_info.json: tốc độ capsule theo khung, lúc rời đất và chạm đất, đỉnh đòn."""
    I = B.anim_info()['clip'].get(ten, {}); m = unreal.DVKMove(); a = clip.get(ten)
    if not a: N.canh('chưa có', ten); return m
    s = I.get('toc_do_theo_khung_cm_s') or I.get('toc_do_capsule_cm_s'); s = [float(x) for x in s] if isinstance(s, list) else []
    r = I.get('play_rate_dung'); r = float(r) if ten == B.CH['anim']['dung_buoc'] and r else 1.0
    dat(m, clip=a, speed=s, play_rate=r, power=float(B.CH['anim'].get('luc', {}).get(ten, 0)))
    for q, k, c in (('blend_in', 'blend_vao_s', 1), ('blend_out', 'blend_ra_s', 1), ('leave_time', 'khung_roi_dat', 30), ('land_time', 'khung_cham_dat', 30), ('peak_time', 'notify_luoi_nhanh_nhat_s', 1), ('chain_time', 'khung_noi', 30), ('chain_blend', 'blend_noi_s', 1)):
        x = I.get(k); x = x[0] if isinstance(x, list) and x else x
        if isinstance(x, (int, float)): m.set_editor_property(q, float(x)/c)
    x = B.CH['anim'].get('blend_noi', {}).get(ten)
    if x is not None: m.set_editor_property('chain_blend', float(x))
    N.log('động tác', ten, 'khung tốc độ', len(s), 'rate', r, 'noi', round(m.get_editor_property('chain_time'), 3), 'blend', round(m.get_editor_property('chain_blend'), 3)); return m

def thiet_lap(clip):
    p = CHAR+'/DA_KnightSetup'; da = nap(p)
    if not da: f = unreal.DataAssetFactory(); dat(f, data_asset_class=unreal.DVKKnightSetup); da = AT.create_asset('DA_KnightSetup', CHAR, unreal.DVKKnightSetup, f)
    ds = []
    for a in B.phu_kien()[0]:
        sm = nap(CHAR+'/'+a['mesh'])
        if not sm: N.loi('chưa có phụ kiện', a['mesh'], ', chạy b3_luoi.py trước'); continue
        r = unreal.Rotator(); r.pitch, r.yaw, r.roll = a['goc']; x = unreal.DVKAccessory(); dat(x, mesh=sm, bone=a['xuong'], relative=unreal.Transform(unreal.Vector(*a['vi_tri']), r, unreal.Vector(*a['scale'])), visible=bool(a['hien'])); ds.append(x)
    v = B.van_toc(); A = B.CH['anim']
    for x in v['loi']: N.loi(x)
    dat(da, accessories=ds, slash_peak_time=v['chem_dinh_s'] if v['chem_dinh_s'] is not None else -1.0); N.bc['toc_do'] = v
    k = dict(skeletal_mesh=nap(SKP), sword=nap(CHAR+'/SM_KiemVong'), hair=nap(CHAR+'/SM_Hair'), idle=clip.get(A['dung']), walk=clip.get(A['di']), run=clip.get(A['chay']), slash_montage=nap(ANIM+'/AM'+A['chem'][2:]), slash_move_montage=nap(ANIM+'/AM'+A['chem_khi_di'][2:]) if clip.get(A['chem_khi_di']) else None,
             walk_speed=v['di'], run_speed=v['chay'], walk_clip_speed=v.get('di_clip', 0), run_clip_speed=v.get('chay_clip', 0))
    try: da.get_editor_property('walk_clip_speed'); co = True
    except Exception: co = False
    if co:
        thieu = [q for q, x in k.items() if x is None and q != 'slash_move_montage']
        if thieu: N.loi('DA_KnightSetup thiếu', thieu)
        dat(da, **{q: x for q, x in k.items() if x is not None})
        dat(da, slash_heavy=dong_tac(A['chem_manh'], clip), jump=dong_tac(A['nhay'], clip), stop_walk=dong_tac(A['dung_buoc'], clip), slash_move=dong_tac(A['chem_khi_di'], clip), combo=[dong_tac(x, clip) for x in A.get('chuoi', []) if clip.get(x)])
        if k['slash_move_montage'] is None: dat(da, slash_move_montage=None); N.canh('chưa có', A['chem_khi_di'], ': chém khi đang đi vẫn dùng', A['chem'])
        N.log('DA_KnightSetup: đi %g, chạy %g cm/s, play rate chạy %s' % (v['di'], v['chay'], v.get('chay_rate')))
    else: N.loi('lớp DVKKnightSetup chưa có trường tốc độ: chưa áp bản vá C++ (cpp/ap_dung_cpp.py) hoặc chưa biên dịch. Tài nguyên đã nhập, nhưng game vẫn dùng mock và 420 cm/s')
    EAL.save_loaded_asset(da, False)

def chinh():
    sk, moi = nhap_sk()
    if not sk: return
    skel = sk.get_editor_property('skeleton'); kiem_retarget(skel); so = len(N.bc['loi'])
    clip = {n: nhap_clip(n, f, skel, moi) for n, f in NV['clip'].items()}      # lưới đổi thì nhập lại mọi clip, như mock
    if moi and len(N.bc['loi']) == so: dong_dau(sk, dau_tep(NV['sk']))      # đóng dấu sau cùng: clip hỏng thì lần sau nhập lại cả bộ
    else: EAL.save_loaded_asset(sk, False)
    for n in clip:
        if 'Slash' in n and clip[n]: montage(n, skel)
    thiet_lap(clip)
N.chay(chinh)
