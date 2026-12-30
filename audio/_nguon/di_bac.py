# -*- coding: utf-8 -*-
"""Trong game (-DVKRecord, -ForceEnablePython): đặt nhân vật trước bậc đá SM_Steps ở sân P18, đi thẳng lên 4 s rồi thoát, để thử tiếng bước trên đá."""
import unreal
S = dict(t=0., pha=0, h=None)
def tick(dt):
    try:
        w = unreal.find_object(None, '/Game/DVK/V2/Maps/LV_DaoVongKiem_V2.LV_DaoVongKiem_V2'); p = unreal.GameplayStatics.get_player_pawn(w, 0) if w else None
        if not p: return
        t = unreal.GameplayStatics.get_time_seconds(w)
        if S['pha'] == 0 and t > 2: p.set_actor_location(unreal.Vector(-2100, 560, 1300), False, True); S.update(pha=1, t=t)
        elif S['pha'] == 1 and t-S['t'] > 1.5: p.add_movement_input(unreal.Vector(0, 1, 0), 1., False)
        if S['pha'] == 1 and t-S['t'] > 5: S['pha'] = 2; unreal.log_warning('DVKTEST AM di bac: %s' % p.get_actor_location()); unreal.SystemLibrary.quit_game(w, None, unreal.QuitPreference.QUIT, False)
    except Exception as e: unreal.log_error('DVKTEST LOI %s' % e)
S['h'] = unreal.register_slate_post_tick_callback(tick)
