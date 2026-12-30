# -*- coding: utf-8 -*-
"""Lưới để nạp vào Painter. Tên vật liệu = tên texture set, để xuất ra đúng T_<Set>_*.
kiem: blender -b -t 4 --factory-startup --disable-autoexec models/kiem/blender/Sword.blend --python-exit-code 1 -P 1_luoi.py -- kiem
moi_truong: blender -b -t 4 --factory-startup --disable-autoexec --python-exit-code 1 -P 1_luoi.py -- moi_truong"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import bpy, sys, os
G = DVK; OUT = G+'/models/chung/painter/luoi/'; os.makedirs(OUT, exist_ok=True); V = sys.argv[-1]
def xuat(ten, obs):
    bpy.ops.object.select_all(action='DESELECT')
    for o in obs: o.hide_set(False); o.select_set(True)
    bpy.context.view_layer.objects.active = obs[0]
    bpy.ops.export_scene.fbx(filepath=OUT+ten+'.fbx', use_selection=True, apply_unit_scale=True, apply_scale_options='FBX_SCALE_NONE', global_scale=1.0, axis_forward='-Z', axis_up='Y', mesh_smooth_type='FACE', use_tspace=False, add_leaf_bones=False, bake_anim=False)
    print('LUOI', ten, sum(len(o.data.polygons) for o in obs), os.path.getsize(OUT+ten+'.fbx')//1024, 'KB', flush=True)
if V == 'kiem':
    for c in bpy.data.collections: c.hide_viewport = False
    lo, hi = [], []
    for o in list(bpy.data.objects):
        if o.name.startswith('LOW_'): o.name = o.name[4:]+'_low'; lo.append(o)
        elif o.name.startswith('HIGH_'):
            o.name = o.name[5:]+'_high'; hi.append(o); bpy.context.view_layer.objects.active = o
            m = o.modifiers.new('d', 'DECIMATE'); m.ratio = .25; bpy.ops.object.modifier_apply(modifier='d')      # 8 triệu tam giác -> 2 triệu, đủ cho bake 1K
    xuat('Sword_low', lo); xuat('Sword_high', hi)
else:
    for o in list(bpy.data.objects): bpy.data.objects.remove(o)
    def tam(set_, x):
        """Mảng phẳng 2 x 2 m, UV đúng 0..1, đứng quay về -Y."""
        me = bpy.data.meshes.new('Tam_'+set_); me.from_pydata([(x-1, 0, 0), (x+1, 0, 0), (x+1, 0, 2), (x-1, 0, 2)], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new(name='UVMap')
        for l, c in zip(uv.data, ((0, 0), (1, 0), (1, 1), (0, 1))): l.uv = c
        me.materials.append(bpy.data.materials.get(set_) or bpy.data.materials.new(set_)); o = bpy.data.objects.new('Tam_'+set_, me); bpy.context.collection.objects.link(o); return o
    def that(fbx, set_, x):
        """Lưới thật dùng atlas này, đặt trước mảng phẳng để xem lớp trên hình khối."""
        t = set(bpy.data.objects); bpy.ops.import_scene.fbx(filepath=G+('/models/kiem/fbx/' if fbx.startswith('Sword') else '/models/moi-truong/fbx/')+fbx); ra = []
        for o in set(bpy.data.objects)-t:
            if o.type != 'MESH' or o.name.startswith('UCX'): bpy.data.objects.remove(o); continue
            o.data.materials.clear(); o.data.materials.append(bpy.data.materials.get(set_) or bpy.data.materials.new(set_))
            for p in o.data.polygons: p.material_index = 0
            u = [c for l in o.data.uv_layers[0].data for c in l.uv]; print('UV', fbx, round(min(u), 3), round(max(u), 3)); o.location.x += x; o.location.y -= 1.2; ra.append(o)
        return ra
    BO = dict(Env_Da=(['Rock', 'Masonry', 'CastleTrim', 'Moss'], {}), Env_Dat=(['GroundForest', 'GroundGrass', 'GroundShore', 'Mud'], {}), Env_Go=(['Bark'], {}),
        Env_Co=(['Grass', 'Leaves', 'LeavesBG', 'Ivy'], {'Grass': ['Island/SM_Grass_A.fbx', 'Island/SM_Fern_A.fbx'], 'Ivy': ['Castle/SM_Ivy.fbx']}),
        Env_KimLoai=(['FieldWeapons'], {'FieldWeapons': ['Weapons/SM_FieldSword_A.fbx', 'Weapons/SM_FieldSword_B.fbx', 'Weapons/SM_FieldSpear_A.fbx', 'Weapons/SM_FieldSpear_B.fbx', 'Weapons/SM_FieldStake_A.fbx']}))
    for spp, (sets, f) in BO.items():
        obs = []
        for i, s in enumerate(sets):
            obs.append(tam(s, i*2.3))
            for k, t in enumerate(f.get(s, [])): obs += that(t, s, i*2.3+k*.5-.8)
        xuat(spp, obs)
