# -*- coding: utf-8 -*-
"""Chạy trong bản -game: chụp liền khung lúc nhân vật chạy và camera xoay, vì lỗi dính màn hình và viền quanh người chỉ lộ khi chuyển động. DVK_TT_KIEU: danh sách kiểu."""
import unreal, os, time, traceback
O = os.environ['DVK_TT_OUT']; G = unreal.GameplayStatics; S = unreal.SystemLibrary; W = unreal.find_object(None, '/Game/DVK/V2/Maps/LV_DaoVongKiem_V2.LV_DaoVongKiem_V2'); T = dict(i=0, t=time.time()+7, xoay=0.)
con = lambda c: S.execute_console_command(W, c); log = lambda *a: unreal.log_warning('DVKDONG '+' '.join(str(x) for x in a))
def vao(k):
    pc = G.get_player_controller(W, 0); p = G.get_player_pawn(W, 0); p.set_actor_location(unreal.Vector(*[float(x) for x in os.environ.get('DVK_TT_VT', '-7000,2800,1110').split(',')]), False, True); r = unreal.Rotator(); r.pitch, r.yaw = -10, -22; pc.set_control_rotation(r); con('dvk.ThoiTiet %s 1' % k)
def quay(v): T['xoay'] = v
def chup(n): con('HighResShot 1 filename="%s/%s.png"' % (O, n))
V = []
for k in os.environ.get('DVK_TT_KIEU', 'goc,dam,bao').split(','):
    V += [(lambda k=k: vao(k), 3), (lambda k=k: chup(k+'_0dung'), .8), (lambda: con('Input.+key W 1'), .9), (lambda k=k: chup(k+'_1di'), .7), (lambda: con('Input.+key LeftShift 1'), 1.), (lambda k=k: chup(k+'_2chay'), .7), (lambda: quay(70), .5), (lambda k=k: chup(k+'_3xoay'), .5), (lambda: (quay(0), con('Input.-key W'), con('Input.-key LeftShift')), .3)]
def nhip(dt):
    try:
        if T['xoay']: pc = G.get_player_controller(W, 0); r = pc.get_control_rotation(); r.yaw += T['xoay']*dt; pc.set_control_rotation(r)
        if time.time() < T['t']: return
        if T['i'] >= len(V): unreal.unregister_slate_post_tick_callback(H); log('XONG'); S.quit_game(W, None, unreal.QuitPreference.QUIT, True); return
        f, c = V[T['i']]; T['i'] += 1; f(); T['t'] = time.time()+c
    except Exception: log('LOI', traceback.format_exc().replace('\n', ' | ')); unreal.unregister_slate_post_tick_callback(H); S.quit_game(W, None, unreal.QuitPreference.QUIT, True)
H = unreal.register_slate_post_tick_callback(nhip); log('bat dau')
