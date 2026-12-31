# -*- coding: utf-8 -*-
"""Chạy trong bản -game: chụp các lớp cho mockup thời tiết. Không lưu gì vào map hay tài nguyên.
Mỗi góc: để cảnh chạy cho ổn phơi sáng, dừng hình, rồi chụp cùng một khung: nang (hiện tại), u (âm u), chop (chỉ ánh chớp), nham (roughness),
EXR: sau (chiều sâu cm), phap (pháp tuyến thế giới), nguoi (chiều sâu chỉ nhân vật), tren (chiều sâu nhìn từ trên xuống, để biết chỗ nào bị che mưa)."""
import unreal, os, sys, json, time, math, traceback, copy
DVK = os.environ['DVK']; sys.path.insert(0, DVK+'/pipeline/ue_final'); sys.dont_write_bytecode = True
import dvk_sang
OUT = os.environ['DVK_TT_OUT']; GOC = json.load(open(DVK+'/pipeline/ue_final/anh_sang.json', encoding='utf-8'))
G = unreal.GameplayStatics; S = unreal.SystemLibrary; R = unreal.RenderingLibrary
W = unreal.find_object(None, '/Game/DVK/V2/Maps/LV_DaoVongKiem_V2.LV_DaoVongKiem_V2')
VX, VY = 1920, 1080; TREN = 16000.0      # bề rộng vùng nhìn từ trên, cm
CANH = {'thanh': ([-7000, 2800, 1000], -21.8, 1), 'rung': ([-15200, -6400, 600], 23.96, -4), 'bia_rung': ([-8000, -5200, 900], 33.02, 1)}
CANH = {k: v for k, v in CANH.items() if k in os.environ.get('DVK_TT_CANH', ' '.join(CANH)).split()}
AMU = {'sun': {'intensity': .0}, 'troi': {'intensity': 5.2, 'light_color': [205, 218, 235]},
       'suong': {'directional_inscattering_luminance': [0, 0, 0, 1]},
       'vom_troi': dict(GOC['vom_troi'], Toi=[.040, .045, .053, 1], Sang=[.105, .114, .128, 1], Chan=[.13, .14, .152, 1], Am=[.0, .0, .0, 1])}
CHOP = {'sun_xoay': [-52, 62], 'sun': {'intensity': 9.0, 'light_color': [176, 200, 255], 'light_source_angle': .6}, 'troi': {'intensity': 0.0},
        'suong': {'directional_inscattering_luminance': [0, 0, 0, 1], 'fog_inscattering_luminance': [0, 0, 0, 1]},
        'vom_troi': dict(GOC['vom_troi'], Toi=[0, 0, 0, 1], Sang=[.5, .56, .7, 1], Chan=[.16, .18, .23, 1], Am=[0, 0, 0, 1])}
def log(*a): unreal.log_warning('DVKTT '+' '.join(str(x) for x in a))
def pc(): return G.get_player_controller(W, 0)
def con(c): S.execute_console_command(W, c, pc())
def lay(lop):
    if lop.startswith('PPV_'): a = G.get_all_actors_with_tag(W, lop); return a[0] if a else None
    if lop == 'PostProcessVolume': return next((a for a in G.get_all_actors_of_class(W, unreal.PostProcessVolume) if a.get_editor_property('unbound')), None)
    a = G.get_all_actors_of_class(W, getattr(unreal, lop)); return a[0] if a else None
def rot(p, y): r = unreal.Rotator(); r.pitch, r.yaw = p, y; return r
def sang(P):
    dvk_sang.ap(P, lay); t = dvk_sang.tham_so_troi(P); v = G.get_all_actors_with_tag(W, 'VomTroi')
    if t and v:
        c = v[0].static_mesh_component; m = c.get_material(0); m = m if isinstance(m, unreal.MaterialInstanceDynamic) else c.create_dynamic_material_instance(0, m)
        for k, x in t.items(): m.set_vector_parameter_value(k, unreal.LinearColor(*x)) if isinstance(x, list) else m.set_scalar_parameter_value(k, x)
def goc(): return {k: copy.deepcopy(GOC[k]) for k in ('sun_xoay', 'sun', 'troi', 'suong', 'vom_troi')}
def quay_ve():
    sang(goc())
RT = {}
def rt(ten, x, y):
    if ten not in RT: RT[ten] = R.create_render_target2d(W, x, y, unreal.TextureRenderTargetFormat.RTF_RGBA32F)
    return RT[ten]
def cap():
    a = G.get_all_actors_of_class(W, unreal.SceneCapture2D); return a[0] if a else None
def lop(canh, ten, nguon, vt, r, x, y, fov=90, ortho=0, chi=None):
    a = cap(); c = a.capture_component2d; t = rt('%dx%d' % (x, y), x, y)
    c.set_editor_property('capture_every_frame', False); c.set_editor_property('capture_on_movement', False)
    c.set_editor_property('capture_source', nguon); c.set_editor_property('texture_target', t)
    c.set_editor_property('projection_type', unreal.CameraProjectionMode.ORTHOGRAPHIC if ortho else unreal.CameraProjectionMode.PERSPECTIVE)
    if ortho: c.set_editor_property('ortho_width', ortho)
    else: c.set_editor_property('fov_angle', fov)
    P = unreal.SceneCapturePrimitiveRenderMode
    c.set_editor_property('primitive_render_mode', P.PRM_USE_SHOW_ONLY_LIST if chi else P.PRM_RENDER_SCENE_PRIMITIVES)
    c.clear_show_only_components()
    for x in chi or []: c.show_only_actor_components(x)
    a.set_actor_location(vt, False, True); a.set_actor_rotation(r, True); c.capture_scene()
    os.makedirs(OUT, exist_ok=True); R.export_render_target(W, t, OUT, '%s_%s.exr' % (canh, ten))
def nhanvat(): n = G.get_player_pawn(W, 0); return n, [n]+list(n.get_attached_actors())
def dat(k):
    v, y, p = CANH[k]; n, _ = nhanvat(); n.disable_input(pc()); G.set_game_paused(W, False); quay_ve(); con('r.ScreenPercentage 100')
    n.set_actor_location(unreal.Vector(v[0], v[1], v[2]+110), False, True); n.set_actor_rotation(rot(0, y), True); pc().set_control_rotation(rot(p, y)); pc().set_view_target_with_blend(n)
def dung(k):
    G.set_game_paused(W, True)
def hinh(k):
    m = pc().player_camera_manager; L, r, f = m.get_camera_location(), m.get_camera_rotation(), m.get_fov_angle(); n, ds = nhanvat(); q = unreal.SceneCaptureSource
    json.dump(dict(vt=[L.x, L.y, L.z], pitch=r.pitch, yaw=r.yaw, roll=r.roll, fov=f, rong=VX, cao=VY, tren=dict(rong=TREN, z=L.z+6000), nguoi=[n.get_actor_location().x, n.get_actor_location().y, n.get_actor_location().z],
              nang=dvk_sang.tham_so_troi(GOC)['Nang'][:3]), open(OUT+'/%s_cam.json' % k, 'w'))
    lop(k, 'sau', q.SCS_SCENE_DEPTH, L, r, VX, VY, f); lop(k, 'phap', q.SCS_NORMAL, L, r, VX, VY, f); lop(k, 'nguoi', q.SCS_SCENE_DEPTH, L, r, VX, VY, f, chi=ds)
    a = math.radians(r.yaw); d = TREN*.42; lop(k, 'tren', q.SCS_SCENE_DEPTH, unreal.Vector(L.x+math.cos(a)*d, L.y+math.sin(a)*d, L.z+6000), rot(-90, r.yaw), 2048, 2048, ortho=TREN)
def chup(p):
    p = OUT+'/'+p; os.makedirs(OUT, exist_ok=True)
    if os.path.exists(p): os.remove(p)
    con('HighResShot 1 filename="%s"' % p)
B = [(lambda: (con('summon /Script/Engine.SceneCapture2D'), con('r.VSync 0')), 3)]
for k in CANH:
    B += [(lambda k=k: dat(k), 9), (lambda k=k: dung(k), 2), (lambda k=k: chup(k+'_nang.png'), 2.5), (lambda k=k: hinh(k), 2),
          (lambda: sang(dict(goc(), **AMU)), 6), (lambda k=k: chup(k+'_u.png'), 2.5), (lambda: sang(CHOP), 6), (lambda k=k: chup(k+'_chop.png'), 2.5),
          (lambda: (con('r.BufferVisualizationTarget Roughness'), con('viewmode VisualizeBuffer')), 2.5), (lambda k=k: chup(k+'_nham.png'), 2.5), (lambda: con('viewmode lit'), .5)]
T = dict(i=-1, t=time.time(), cho=7, dau=time.time())
def nhip(dt):
    try:
        t = time.time()
        if t-T['dau'] > 200: log('HET GIO'); return ket()
        if t-T['t'] < T['cho']: return
        T['i'] += 1
        if T['i'] >= len(B): return ket()
        f, c = B[T['i']]; f(); T.update(t=time.time(), cho=c); log('buoc', T['i'], 'may chup', cap() is not None)
    except Exception: log('LOI', traceback.format_exc().replace('\n', ' | ')); ket()
def ket(): unreal.unregister_slate_post_tick_callback(H); log('XONG', T['i'], '/', len(B)); S.quit_game(W, None, unreal.QuitPreference.QUIT, True)
log('bat dau', W); H = unreal.register_slate_post_tick_callback(nhip)
