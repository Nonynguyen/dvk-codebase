# -*- coding: utf-8 -*-
"""Đo độ cao bàn chân và mũi kiếm trong mọi clip (chọn bản theo chon_clip.py), mỗi nửa khung (60 Hz). Chỉ đọc FBX. Chạy trong Blender nền:
blender -b -t 4 --factory-startup --python-exit-code 1 -P do_clip.py -- <ra.json>"""
import bpy, sys, json, os
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from chon_clip import chon, sha
MUI = 127.4      # mũi kiếm trên trục Z cục bộ của Sword_R (Sword/READY.txt)
ra = {}; tep, _, moi = chon(); print('LAY TU DOT', moi)
for ten, f in sorted(tep.items()):
    bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; sc.render.fps = 30; bpy.ops.import_scene.fbx(filepath=f)
    a = next(x for x in bpy.data.objects if x.type == 'ARMATURE'); r0, r1 = a.animation_data.action.frame_range; N = round(r1-r0); d = {k: [] for k in ('ball_l', 'ball_r', 'mui_kiem')}
    for i in range(2*N+1):
        t = r0+i/2; sc.frame_set(int(t), subframe=t % 1)
        for b in ('ball_l', 'ball_r'): d[b].append([round(q*100, 2) for q in (a.matrix_world@a.pose.bones[b].matrix).translation])
        m = a.matrix_world@a.pose.bones['Sword_R'].matrix; d['mui_kiem'].append([round(q, 2) for q in m.translation*100+m.to_3x3().normalized().col[2]*MUI])
    ra[ten] = dict(khung=N, sha256=sha(f), vi_tri_cm=d)
json.dump(ra, open(sys.argv[-1], 'w'))
