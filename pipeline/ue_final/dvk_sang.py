# -*- coding: utf-8 -*-
"""Áp anh_sang.json lên các actor ánh sáng. Dùng chung cho b5_canh.py (trong editor) và trong_game.py (đang chơi)."""
import unreal, math
LOP = {'sun': ('DirectionalLight', 'DirectionalLightComponent'), 'khi_quyen': ('SkyAtmosphere', 'SkyAtmosphereComponent'), 'troi': ('SkyLight', 'SkyLightComponent'),
       'may': ('VolumetricCloud', 'VolumetricCloudComponent'), 'suong': ('ExponentialHeightFog', 'ExponentialHeightFogComponent')}
def _gia(k, x):
    if not isinstance(x, list): return x
    if k == 'light_color': return unreal.Color(r=x[0], g=x[1], b=x[2], a=255)
    return unreal.Vector4(*x) if k.startswith('color_') else unreal.LinearColor(*x)
def tham_so_troi(P):
    """Tham số MI_Troi; hướng quầng nắng luôn lấy theo sun_xoay."""
    t = dict(P.get('vom_troi', {}))
    if 'sun_xoay' in P: p, y = (math.radians(a) for a in P['sun_xoay']); t['Nang'] = [-math.cos(p)*math.cos(y), -math.cos(p)*math.sin(y), -math.sin(p), 1]
    return t
def ap(P, lay):
    """lay(ten_lop) trả actor. P là nội dung anh_sang.json, có thể chỉ gồm vài nhóm."""
    for n, (la, lc) in LOP.items():
        if n not in P and not (n == 'sun' and 'sun_xoay' in P) and not (n == 'suong' and 'suong_2' in P): continue
        a = lay(la)
        if a is None: continue
        c = a.get_component_by_class(getattr(unreal, lc))
        if n == 'sun' and 'sun_xoay' in P: r = unreal.Rotator(); r.pitch, r.yaw = P['sun_xoay']; a.set_actor_rotation(r, False)
        for k, x in P.get(n, {}).items():
            c.set_editor_property(k, _gia(k, x))
            if k == 'intensity': c.set_intensity(x)      # bản đang chơi chỉ cập nhật cảnh khi gọi hàm
        if n == 'suong' and 'suong_2' in P:
            s = c.get_editor_property('second_fog_data')
            for k, x in P['suong_2'].items(): s.set_editor_property(k, x)
            c.set_editor_property('second_fog_data', s)
    for nhom, ten in (('hau_ky', 'PostProcessVolume'), ('vung_rung', 'PPV_Rung'), ('vung_dong', 'PPV_Dong')):      # PPV_Rung: lay() phải tìm theo nhãn
        t = P.get(nhom, {}); t = t.get('hau_ky', {}) if nhom != 'hau_ky' else t
        p = lay(ten) if t else None
        if p is None: continue
        st = p.get_editor_property('settings')
        for k, x in t.items(): st.set_editor_property('override_'+k, True); st.set_editor_property(k, _gia(k, x))
        p.set_editor_property('settings', st)
