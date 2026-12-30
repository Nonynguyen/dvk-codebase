# -*- coding: utf-8 -*-
"""nhay.py: trong bản -game, bơm IA_Move/IA_Run/IA_Jump qua Enhanced Input; 6 lần nhảy khi chạy, 6 lần khi đi, lệch nhau 1/6 chu kỳ bước. Ghi mọi khung vào DVK_Q_RA/nhay.csv."""
import unreal, os, math, csv, traceback
G = unreal.GameplayStatics; RA = os.environ['DVK_Q_RA']; os.makedirs(RA, exist_ok=True); T = dict(w=None, lan=-1, dong=[], xong=False, loi=0)
CK = dict(chay=.637, di=.84); LAN = [(c, i) for c in ('chay', 'di') for i in range(6)]+[('combo', 0), ('chem_manh', 0), ('chong', 0)]
if os.environ.get('DVK_N_LAN'): LAN = [(c.split('*')[0], i) for c in os.environ['DVK_N_LAN'].split(',') for i in range(int((c.split('*')+['1'])[1]))]
K_, NG_, SP_, LEN_, SOM_ = [float(x) for x in os.environ.get('DVK_N_MAY', '1.2,100,8,4,.14').split(',')]
COT = ['lan', 'che_do', 'pha', 'tu_luc_bam', 't', 'dt', 'z', 'toc_do', 'ball_l_z', 'ball_r_z', 'foot_l_z', 'foot_r_z', 'pelvis_z', 'nang', 'clip', 'clip_t', 'cam_z', 'dau_y', 'chan_y', 'tam_z', 'chan_r_y', 'goi_l_y', 'goi_r_y', 'them_z']
def log(*a): unreal.log_warning('DVKQ '+' '.join(str(x) for x in a))
def bom(ten, x, y=0):
    f = getattr(T['ss'], 'inject_input_vector_for_action', None)
    if f: f(T['ia'][ten], unreal.Vector(x, y, 0), [], [])
    else: T['ss'].call_method('InjectInputVectorForAction', args=(T['ia'][ten], unreal.Vector(x, y, 0), [], []))
def clip():
    m = T['sk'].get_anim_instance().get_current_active_montage()
    if not m: return '', -1
    try: n = m.get_editor_property('slot_anim_tracks')[0].get_editor_property('anim_track').get_editor_property('anim_segments')[0].get_editor_property('anim_reference').get_name()
    except Exception: n = m.get_name()
    return n, round(T['sk'].get_anim_instance().montage_get_position(m), 3)
def man(p):                                                             # tung độ trên màn hình, 0 = mép trên, 1 = mép dưới
    r = T['pc'].project_world_location_to_screen(p, False); v = r if isinstance(r, unreal.Vector2D) else (r[-1] if r else None); h = T['pc'].get_viewport_size(); return round(v.y/max(h[1], 1), 3) if v else -9
def may_dx(dt):                                                         # thử luật máy đề xuất qua SocketOffset: hạ theo hông, đón trước SOM_ giây khi hông đang rơi
    a = T['ng'].get_component_by_class(unreal.SpringArmComponent); dt = G.get_world_delta_seconds(T['w']); h = T['sk'].get_socket_location('pelvis').z-T['sk'].get_world_location().z
    v = (h-T.get('h', h))/max(dt, 1e-4); T['h'] = h
    if T['c'] != 'chem_manh_dx': return
    if 'goc_so' not in T: T['goc_so'] = a.get_editor_property('socket_offset').copy(); T['u'] = 0.0
    on = clip()[0] == 'AS_SlashHeavy'; d = min(0, (h+SOM_*min(0, v)-NG_)*K_) if on else min(0, h-85)*1.1; T['u'] += (d-T['u'])*min(1, (SP_ if d < T['u'] else LEN_)*dt); T['v'] = T['u']-a.get_editor_property('target_offset').z
    g = T['goc_so']; a.set_editor_property('socket_offset', unreal.Vector(g.x, g.y, g.z+T['v']))
def tim():
    for w in unreal.ObjectIterator(unreal.World):
        ng = G.get_player_pawn(w, 0)
        if ng: break
    else: return False
    T['w0'] = w; pc = G.get_player_controller(w, 0); sk = [c for c in ng.get_components_by_class(unreal.SkeletalMeshComponent) if c.get_name() != 'HairSk'][0]
    ia = {n: unreal.find_object(None, ng.get_path_name()+'.'+n) for n in ('IA_Move', 'IA_Run', 'IA_Jump', 'IA_Slash', 'IA_Heavy', 'IA_Plant')}; ss = next(iter([x for x in unreal.ObjectIterator(unreal.EnhancedInputLocalPlayerSubsystem) if 'Default__' not in x.get_path_name()]), None)
    T.update(w=w, ng=ng, pc=pc, sk=sk, ia=ia, ss=ss); log('ia', [str(k)+'='+str(bool(v)) for k, v in ia.items()], 'ss', bool(ss)); return True
def ket():
    if T['xong']: return
    T['xong'] = True
    with open(RA+'/nhay.csv', 'w', newline='') as f: w = csv.writer(f); w.writerow(COT); w.writerows(T['dong'])
    log('XONG', len(T['dong'])); unreal.SystemLibrary.quit_game(T.get('w0'), None, unreal.QuitPreference.QUIT, True)
def nhip(dt):
    if T['xong']: return
    try:
        if not T['w']:
            if tim(): T['t0'] = G.get_time_seconds(T['w'])+2.5
            return
        t = G.get_time_seconds(T['w']); s = t-T['t0']
        if s < 0: return
        if T['lan'] < 0 or s > T['dai']:
            T['lan'] += 1
            if T['lan'] >= len(LAN): return ket()
            c, i = LAN[T['lan']]; dv = c in ('combo', 'chem_manh', 'chem_manh_dx', 'chong'); T.update(c=c, i=i, bam=.6 if dv else 1.6+CK[c]*i/6, da=None, t0=t); T['dai'] = T['bam']+(dict(combo=5.5, chem_manh=3.6, chem_manh_dx=3.6, chong=5.5)[c] if dv else 3.0); s = 0; r = unreal.Rotator(); r.pitch, r.yaw = -8, 180*(T['lan'] % 2); T['pc'].set_control_rotation(r)
        dv = T['c'] in ('combo', 'chem_manh', 'chem_manh_dx', 'chong')
        if dv and s >= T['bam']:
            u = s-T['bam']; T['da'] = T['da'] or t
            if T['c'] == 'combo' and u < 2.8 and (u % .24) < .1: bom('IA_Slash', 1)
            if T['c'].startswith('chem_manh') and u < .06: bom('IA_Heavy', 1)
            if T['c'] == 'chong' and (u < .06 or 3 < u < 3.06): bom('IA_Plant', 1)
        if not dv and s < T['bam']+1.0:                                              # giữ đi/chạy qua cú nhảy
            bom('IA_Move', 0, 1)
            if T['c'] == 'chay': bom('IA_Run', 1)
        if not dv and s >= T['bam'] and s < T['bam']+.06:
            bom('IA_Jump', 1)
            if T['da'] is None: T['da'] = t
        L = T['ng'].get_actor_location(); v = T['ng'].get_velocity(); q = lambda b: round(T['sk'].get_socket_location(b).z, 3)
        T['dong'].append([T['lan'], T['c'], T['i'], round(t-T['da'], 4) if T['da'] else -9, round(t, 4), round(G.get_world_delta_seconds(T['w']), 5), round(L.z, 3), round(math.hypot(v.x, v.y), 1)]+[q(b) for b in ('ball_l', 'ball_r', 'foot_l', 'foot_r', 'pelvis')]+[round(q('root')-T['sk'].get_world_location().z, 3), *clip(), round(G.get_player_camera_manager(T['w'], 0).get_camera_location().z, 2), man(T['sk'].get_socket_location('head')), man(T['sk'].get_socket_location('ball_l')), round(T['ng'].get_component_by_class(unreal.SpringArmComponent).get_editor_property('target_offset').z, 2), *[man(T['sk'].get_socket_location(b)) for b in ('ball_r', 'calf_l', 'calf_r')], round(T.get('v', 0), 2)])
        may_dx(dt)
    except Exception:
        log('LOI', traceback.format_exc().replace('\n', ' | ')); T['loi'] += 1
        if T['loi'] > 3: ket()
log('bat dau nhay'); H = unreal.register_slate_post_tick_callback(nhip)
