# -*- coding: utf-8 -*-
"""Trong bản -game trên LV_TestAnim: bấm chém mạnh rồi nhảy bằng lệnh Input.+key (chuột phải, phím cách), đi qua đúng đường bấm phím của game; tới đúng khung thì gần như dừng thời gian (0,0001 lần; dừng hẳn thì máy ảnh không cập nhật), chụp 4 phía. Thư mục ra: DVK_RA."""
import unreal, os, time, math, traceback
G = unreal.GameplayStatics; S = unreal.SystemLibrary; RA = os.environ['DVK_RA']; os.makedirs(RA, exist_ok=True); W = unreal.find_object(None, '/Game/DVK/V2/Maps/LV_TestAnim.LV_TestAnim')
VIEC = [('RightMouseButton', 'SlashHeavy', [24, 43, 47, 52]), ('SpaceBar', 'Jump', [24, 35, 39])]; PHIA = [('truoc', 25), ('phai', 100), ('sau', 180), ('trai', -100)]      # góc quanh người, 0 là trước mặt, dương là bên phải
T = dict(pha='cho', t=time.time(), dau=time.time(), v=0, k=0, a=0, cam=None, log=[])
def log(*a): unreal.log_warning('DVKVAY '+' '.join(str(x) for x in a))
def sang(p): T.update(pha=p, t=time.time())
def nguoi(): return G.get_player_pawn(W, 0)
def luoi(): return next(c for c in nguoi().get_components_by_class(unreal.SkeletalMeshComponent) if 'NuHiepSi' in c.get_skinned_asset().get_name())
def vi_tri():
    ai = luoi().get_anim_instance(); m = ai.get_current_active_montage(); return ai.montage_get_position(m) if m else -1.
def may(goc):
    if not T['cam']:                                                     # mượn camera của nhân vật, tháo khỏi cần lò xo trong lượt chạy này
        c = T['cam'] = nguoi().get_component_by_class(unreal.CameraComponent); R = unreal.DetachmentRule.KEEP_WORLD; c.detach_from_component(R, R, R, False); c.set_editor_property('use_pawn_control_rotation', False); c.set_editor_property('field_of_view', 40)
    p = luoi().get_socket_location('pelvis'); y = math.radians(nguoi().get_actor_rotation().yaw+goc); e = unreal.Vector(p.x+330*math.cos(y), p.y+330*math.sin(y), p.z+45); q = unreal.Vector(p.x, p.y, p.z-8)
    T['cam'].set_world_location_and_rotation(e, unreal.MathLibrary.find_look_at_rotation(e, q), False, True)
def ket():
    unreal.unregister_slate_post_tick_callback(H); log('XONG'); S.quit_game(W, None, unreal.QuitPreference.QUIT, True)
def nhip(dt):
    try:
        n = time.time(); q = n-T['t']; pc = G.get_player_controller(W, 0)
        if n-T['dau'] > 150: log('HET GIO', T['pha']); return ket()
        if T['pha'] == 'cho' and q > 9: G.set_global_time_dilation(W, .25); may(100); sang('bam')
        elif T['pha'] == 'bam' and q > 1:
            if T['v'] >= len(VIEC): return ket()
            S.execute_console_command(W, 'Input.+key '+VIEC[T['v']][0], pc)
            if vi_tri() > 0: S.execute_console_command(W, 'Input.-key '+VIEC[T['v']][0], pc); T['k'] = 0; log('bat dau', VIEC[T['v']][1]); sang('dien')
        elif T['pha'] == 'dien':
            K = VIEC[T['v']][2]
            if T['k'] >= len(K):
                if vi_tri() < 0 and q > 2: T['v'] += 1; sang('bam')
            elif vi_tri() >= K[T['k']]/30.: log(VIEC[T['v']][1], 'khung', K[T['k']], 'that %.2f' % (vi_tri()*30)); G.set_global_time_dilation(W, .0001); T['a'] = 0; may(PHIA[0][1]); sang('may')
        elif T['pha'] == 'may' and q > .7:
            p = '%s/%s_%02d_%s.png' % (RA, VIEC[T['v']][1], VIEC[T['v']][2][T['k']], PHIA[T['a']][0]); T['p'] = p
            if os.path.exists(p): os.remove(p)
            S.execute_console_command(W, 'HighResShot 1 filename="%s"' % p); sang('ghi')
        elif T['pha'] == 'ghi' and (os.path.exists(T['p']) and q > .3 or q > 6):
            T['a'] += 1
            if T['a'] < len(PHIA): may(PHIA[T['a']][1]); sang('may')
            else: T['k'] += 1; G.set_global_time_dilation(W, .25); sang('dien')
    except Exception: log('LOI', traceback.format_exc().replace('\n', ' | ')); ket()
log('bat dau, world', W); H = unreal.register_slate_post_tick_callback(nhip)
