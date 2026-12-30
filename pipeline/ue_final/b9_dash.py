# -*- coding: utf-8 -*-
"""Nhập 8 clip AS_Dash_* từ anims/kiem/fbx/Dash vào /Game/DVK/V2/Anim. Không đụng DA_KnightSetup hay clip khác. ue_canh.sh py b9_dash"""
import sys, os, glob
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
for _m in ('dvk_bang', 'dvk_ue'): sys.modules.pop(_m, None)
sys.dont_write_bytecode = True
import unreal, dvk_bang as B
from dvk_ue import *
N = Nhom('b9_dash'); ANIM = B.UE + '/Anim'
def chinh():
    skel = nap(B.UE + '/Character/SK_NuHiepSi_Skeleton'); ds = sorted(glob.glob(B.GOC + '/anims/kiem/fbx/Dash/AS_Dash_*.fbx'))
    if len(ds) != 8: N.loi('cần 8 tệp, có', len(ds))
    for f in ds:
        ten = os.path.splitext(os.path.basename(f))[0]; p = ANIM + '/' + ten; st = os.stat(f); dau = 'd1|%d_%d' % (st.st_mtime, st.st_size)
        if con_moi(p, dau): N.bc['giu'] += 1; continue
        u = ui_fbx(); dat(u, import_mesh=False, import_as_skeletal=True, import_animations=True, mesh_type_to_import=unreal.FBXImportType.FBXIT_ANIMATION, skeleton=skel)
        dat(u.get_editor_property('anim_sequence_import_data'), import_uniform_scale=1.0, convert_scene=True, convert_scene_unit=False, force_front_x_axis=False, animation_length=unreal.FBXAnimationLengthImportType.FBXALIT_EXPORTED_TIME, import_bone_tracks=True, remove_redundant_keys=False, use_default_sample_rate=False)
        ra = nhap(f.replace('\\', '/'), ANIM, ten, u)
        if not EAL.does_asset_exist(p) and ra: EAL.rename_asset(ra[0].split('.')[0], p)
        sq = nap(p)
        if not isinstance(sq, unreal.AnimSequence): N.loi('không nhập được', f); continue
        dat(sq, enable_root_motion=False); d = sq.get_play_length()
        if abs(d - 26 / 30) > .02: N.loi(ten, 'dài %.3f s, cần 0.867' % d)
        dong_dau(sq, dau); N.bc['moi'].append(p); N.log('clip', ten, '%.3f s' % d)
N.chay(chinh)
