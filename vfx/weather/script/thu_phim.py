# -*- coding: utf-8 -*-
"""Chạy trong bản -game: bấm R và D-pad trái thật (Input.+key của EnhancedInput), chụp bảng phím, đi hết một vòng rồi so đèn với lúc đầu."""
import unreal, os, json, time, traceback
O = os.environ['DVK_TT_OUT']; G = unreal.GameplayStatics; S = unreal.SystemLibrary; W = unreal.find_object(None, '/Game/DVK/V2/Maps/LV_DaoVongKiem_V2.LV_DaoVongKiem_V2'); T = dict(i=0, t=time.time()+7); GOC = {}
def con(c): S.execute_console_command(W, c)
def log(*a): unreal.log_warning('DVKPHIM '+' '.join(str(x) for x in a))
def doc():
    r = {}; mot = lambda l, c: G.get_all_actors_of_class(W, l)[0].get_component_by_class(c)
    s = [a for a in G.get_all_actors_of_class(W, unreal.DirectionalLight) if a.get_component_by_class(unreal.DirectionalLightComponent).get_editor_property('light_source_angle') > 1][0].get_component_by_class(unreal.DirectionalLightComponent)
    k = mot(unreal.SkyLight, unreal.SkyLightComponent); f = mot(unreal.ExponentialHeightFog, unreal.ExponentialHeightFogComponent)
    r['nang'] = s.get_editor_property('intensity'); r['troi'] = k.get_editor_property('intensity'); r['mau_troi'] = str(k.get_editor_property('light_color').to_tuple())
    for n in ('fog_density', 'fog_height_falloff', 'fog_inscattering_luminance', 'directional_inscattering_luminance', 'volumetric_fog_emissive'): x = f.get_editor_property(n); r[n] = x if isinstance(x, float) else str(x.to_tuple())
    c = G.get_all_actors_with_tag(W, 'VomTroi')[0].static_mesh_component; m = c.get_material(0); m = m if isinstance(m, unreal.MaterialInstanceDynamic) else c.create_dynamic_material_instance(0, m)
    for n in ('Toi', 'Sang', 'Chan', 'Am'): r['vom_'+n] = str(m.get_vector_parameter_value(n).to_tuple())
    r['phan_chieu_man_hinh'] = S.get_console_variable_int_value('r.Lumen.Reflections.ScreenTraces')
    return r
def bam(k): return [(lambda: con('Input.+key %s 1' % k), .15), (lambda: con('Input.-key %s' % k), 1.2)]
V = [(lambda: GOC.update(doc()), .3), (lambda: con('shot showui'), 1.5)]
V += bam('R')+bam('R')+[(lambda: con('shot showui'), 1.5)]+bam('Gamepad_DPad_Left')+bam('Gamepad_DPad_Left')+[(lambda: con('shot showui'), 1.5)]+bam('R')+bam('R')
def so(): m = doc(); s = {k: (GOC[k], m[k]) for k in m if GOC[k] != m[k]}; log('VE GOC', 'dung' if not s else s, 'so gia tri', len(m))
V += [(lambda: None, 21), (so, .3)]
def nhip(dt):
    try:
        if time.time() < T['t']: return
        if T['i'] >= len(V): unreal.unregister_slate_post_tick_callback(H); log('XONG'); S.quit_game(W, None, unreal.QuitPreference.QUIT, True); return
        f, c = V[T['i']]; T['i'] += 1; f(); T['t'] = time.time()+c
    except Exception: log('LOI', traceback.format_exc().replace('\n', ' | ')); unreal.unregister_slate_post_tick_callback(H); S.quit_game(W, None, unreal.QuitPreference.QUIT, True)
H = unreal.register_slate_post_tick_callback(nhip); log('bat dau')
