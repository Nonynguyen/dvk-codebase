# -*- coding: utf-8 -*-
"""quay.py: máy quay trong bản -game, dùng chính camera và cần camera của nhân vật. Biến môi trường:
DVK_Q=quay: đứng AS_Idle, xoay máy 360 độ ở hai khoảng cách, rồi chụp ảnh tĩnh và ba LOD tóc. Thư mục ảnh: DVK_Q_RA.
DVK_Q=theo: đi kèm DVKTestDriver (-DVKMode=clip), máy bám đầu; DVK_Q_MAY="yaw,pitch,dai" so với hướng nhân vật.
DVK_Q=do: không đụng máy; mỗi khung ghi vị trí hông, mũi chân, tốc độ, dt vào CSV DVK_Q_RA/khung.csv."""
import unreal, os, math, csv, json, traceback
G = unreal.GameplayStatics; S = unreal.SystemLibrary; CD = os.environ.get('DVK_Q', 'quay'); RA = os.environ['DVK_Q_RA'].replace('\\', '/'); os.makedirs(RA, exist_ok=True)
T = dict(k=0, w=None, i=0, k0=0, dong=[], xong=False)
def log(*a): unreal.log_warning('DVKQ '+' '.join(str(x) for x in a))
def the_gioi():
    for w in unreal.ObjectIterator(unreal.World):
        if G.get_player_pawn(w, 0): return w
def rot(p, y): r = unreal.Rotator(); r.pitch, r.yaw = p, y; return r
def tim():
    w = T['w']; ng = G.get_player_pawn(w, 0); T.update(ng=ng, pc=G.get_player_controller(w, 0), arm=ng.get_component_by_class(unreal.SpringArmComponent), cam=ng.get_component_by_class(unreal.CameraComponent))
    sk = ng.get_components_by_class(unreal.SkeletalMeshComponent); T['than'] = [c for c in sk if c.get_name() != 'HairSk'][0]; T['toc'] = next((c for c in sk if c.get_name() == 'HairSk' and c.get_skinned_asset()), None); T['tocsm'] = next((c for c in ng.get_components_by_class(unreal.StaticMeshComponent) if c.get_name() == 'Hair'), None)
    log('than', T['than'].get_skinned_asset().get_name(), 'toc co xuong', T['toc'].get_skinned_asset().get_name() if T['toc'] else None, 'toc tinh hien', T['tocsm'].is_visible() if T['tocsm'] else None)
def may(yaw, pitch, dai, tam, fov=None):                                 # cần camera tách khỏi điều khiển, quay quanh điểm tam
    a = T['arm']; a.set_editor_property('use_pawn_control_rotation', False); a.set_editor_property('do_collision_test', False); a.set_editor_property('enable_camera_lag', False); a.set_editor_property('socket_offset', unreal.Vector(0, 0, 0)); a.set_editor_property('target_arm_length', dai)
    a.set_world_location_and_rotation(tam, rot(pitch, yaw), False, False)
    if fov: T['cam'].set_editor_property('field_of_view', fov)
def dau(dz=6): p = T['than'].get_socket_location('head'); return unreal.Vector(p.x, p.y, p.z+dz)
def con(c): S.execute_console_command(T['w'], c)
def anh(ten): con('HighResShot 2 filename="%s/%s.png"' % (RA, ten))
def lod(n): (T['toc'].set_forced_lod(n) if T['toc'] else T['tocsm'].set_forced_lod_model(n))
H0 = lambda: T['ng'].get_actor_rotation().yaw
BUOC = [('quay', 120, 110.0, 8, 40), ('quay', 120, 300.0, 0, 75)]        # khung, cách, nâng tâm, fov
TINH = [('sau', 0, -6, 95), ('trai', 90, -4, 95), ('phai', -90, -4, 95), ('tren', 0, -72, 100), ('sau_cheo_trai', 40, -10, 95), ('sau_cheo_phai', -40, -10, 95), ('truoc', 180, -4, 95), ('truoc_cheo', 145, -6, 95), ('chan_toc_tren_truoc', 180, -50, 95), ('vai_giap', -25, -8, 170)]
def nhip_quay():
    k = T['k']-90
    if k < 0: may(H0(), -5, 110, dau(8), 40); return
    for _, n, d, dz, fov in BUOC:
        if k < n: may(H0()+360.0*k/n, -5 if d < 200 else -8, d, dau(dz if d < 200 else -30), fov); return
        k -= n
    if k == 0: open(RA+'/het_quay.txt', 'w').write(str(T['k']))
    j, r = divmod(k, 14)
    if j < len(TINH):
        t, y, p, d = TINH[j]; may(H0()+y, p, d, dau(4), 40)
        if r == 8: anh(t)
        return
    j -= len(TINH); L = [('lod%d_can' % i, i+1, 95, 40) for i in range(3)]+[('lod%d_choi' % i, i+1, 300, 75) for i in range(3)]+[('tu_dong_%dm' % m, 0, m*100, 20) for m in (3, 7, 16)]
    if j < len(L):
        t, f, d, fov = L[j]; may(H0()+(25 if d < 200 else 10), -6, d, dau(4), fov); lod(f) if r == 0 else None
        if r == 8: anh(t)
        return
    j -= len(L)
    if j < 3:                                                            # cây xương trong UE: đường nối đọc từ component, đặt cạnh lưới
        lod(0) if r == 0 else None; y = (180, 90, 0)[j]; p = T['ng'].get_actor_location(); f = unreal.Vector(p.x, p.y, p.z); a = math.radians(H0()+y+90); d = unreal.Vector(math.cos(a)*62, math.sin(a)*62, 0)
        may(H0()+y, -2, 720, unreal.Vector(p.x+d.x, p.y+d.y, p.z), 32); xuong(unreal.Vector(d.x*2, d.y*2, 0))
        if r == 8: anh(('ue_xuong_truoc', 'ue_xuong_trai', 'ue_xuong_sau')[j])
        return
    ket()
def xuong(lech):
    m = T['than']; n = m.get_num_bones(); T.setdefault('ten', [m.get_bone_name(i) for i in range(n)]); T.setdefault('goc', sum(str(m.get_parent_bone(b)) == 'None' for b in T['ten']))
    for b in T['ten']:
        q = m.get_parent_bone(b); x = m.get_socket_location(b)+lech; phu = str(b).startswith(('skirt', 'cape', 'chain', 'star', 'hair')); c = unreal.LinearColor(1, .25, .02, 1) if phu else unreal.LinearColor(.05, .5, 1, 1)
        if str(q) not in ('None', 'root'): S.draw_debug_line(T['w'], m.get_socket_location(q)+lech, x, c, .08, .45)
        S.draw_debug_point(T['w'], x, 6.0, c, .08)
    if not T.get('bao'): T['bao'] = 1; log('UE so xuong', n, 'so goc', T['goc'], 'scale mesh', m.get_world_scale(), 'so kiem', sum(1 for c in T['ng'].get_components_by_class(unreal.StaticMeshComponent) if c.static_mesh and 'Kiem' in c.static_mesh.get_name()), 'scale kiem', [c.get_world_scale() for c in T['ng'].get_components_by_class(unreal.StaticMeshComponent) if c.static_mesh and 'Kiem' in c.static_mesh.get_name()])
def nhip_theo():
    y, p, d = [float(x) for x in os.environ.get('DVK_Q_MAY', '20,-8,130').split(',')]; may(H0()+y, p, d, dau(4), 50)
BON = [('hand_r', -150, -5, 75), ('calf_r', -70, 0, 150), ('upperarm_r', -140, 5, 140)]      # xương, yaw so với hướng nhân vật, pitch, cách
def nhip_bon():                                                         # tới 14,5 s (đi, xoay, chạy): bám đầu liền mạch; sau đó (chém, nhảy): 3 góc xen kẽ từng khung
    if G.get_time_seconds(T['w']) < 14.5: return may(H0()+30, -8, 130, dau(4), 50)
    if 'cat' not in T: T['cat'] = T['k']; log('CHUYEN GOC tu k', T['k'])
    b, y, p, d = BON[(T['k']-T['cat']) % 3]; q = T['than'].get_socket_location(b); G.get_player_camera_manager(T['w'], 0).set_game_camera_cut_this_frame(); may(H0()+y, p, d, q, 50)
LUOT = [('choi_combo', 175), ('choi_chem_manh', 105), ('choi_nhay', 75), ('chan_chem_manh', 105), ('chan_nhay', 75), ('gan_chem_manh', 105), ('xa_dan', 110), ('xa_dan_ep', 110), ('chan_chem_manh_tat_sua', 105)]    # choi: camera của game; chan: sát chân; gan: cần co còn 70 cm; xa_dan: lùi 2,5 tới 14 m
if os.environ.get('DVK_Q_LUOT'): LUOT = [x for x in LUOT if x[0] in os.environ['DVK_Q_LUOT'].split(',')]
def theo_doi(l, r):                                                     # tóc có được vẽ ở khung vừa rồi không, đang dùng LOD nào
    p = T['than'].get_socket_location('head'); c = G.get_player_camera_manager(T['w'], 0).get_camera_location(); T['dong'].append([T['k'], l, r, int(T['toc'].was_recently_rendered(.04)), int(T['than'].was_recently_rendered(.04)), T['toc'].get_predicted_lod_level(), round((p-c).length(), 1), round(p.z, 1)])
def ghi_kiem(ten):
    with open(RA+'/'+ten, 'w', newline='') as f: w = csv.writer(f); w.writerow(['k', 'luot', 'khung', 'toc_ve', 'than_ve', 'lod', 'cach_dau_cm', 'dau_z']); w.writerows(T['dong'])
def bom(ten):
    ia = unreal.find_object(None, T['ng'].get_path_name()+'.'+ten)
    f = getattr(T['ss'], 'inject_input_vector_for_action', None)
    if f: f(ia, unreal.Vector(1, 0, 0), [], [])
    else: T['ss'].call_method('InjectInputVectorForAction', args=(ia, unreal.Vector(1, 0, 0), [], []))
def nhip_kiem():
    k = T['k']
    if k == 1:
        T['ss'] = next(iter([x for x in unreal.ObjectIterator(unreal.EnhancedInputLocalPlayerSubsystem) if 'Default__' not in x.get_path_name()]), None)
        log('khung bao co dinh', T['than'].get_editor_property('component_use_fixed_skel_bounds'), 'toc tu chon LOD', T['toc'].get_editor_property('ignore_leader_pose_component_lod'), 'lay LOD cha', T['toc'].get_editor_property('sync_attach_parent_lod'))
    k -= 50
    if k < 0: return
    for l, n in LUOT:
        if k < n: break
        k -= n
    else: ghi_kiem(os.environ.get('DVK_Q_CSV', 'toc_tung_khung.csv')); return ket()
    if k == 0: log('LUOT', l, 'tu k', T['k'])
    if l == 'choi_combo':
        if 10 <= k < 100 and k % 7 < 3: bom('IA_Slash')
    elif 'chem_manh' in l and 8 <= k < 10: bom('IA_Heavy')
    elif 'nhay' in l and 8 <= k < 10: bom('IA_Jump')
    if l.startswith('chan'): may(H0()-70, 0, 150, T['than'].get_socket_location('calf_r'), 50)
    if l.startswith('gan'): p = T['ng'].get_actor_location(); may(H0()+20, -15, 70, unreal.Vector(p.x, p.y, p.z+60), 75)
    if l == 'xa_dan_ep' and k == 0: T['toc'].set_editor_property('ignore_leader_pose_component_lod', True); T['toc'].set_editor_property('sync_attach_parent_lod', False); T['than'].set_editor_property('component_use_fixed_skel_bounds', True)
    if l.endswith('tat_sua') and k == 0: T['than'].set_editor_property('component_use_fixed_skel_bounds', False)
    if l.startswith('xa_dan'): may(H0()+15, -6, 250+1150*k/n, dau(0), 75)
    theo_doi(l, k)
def nhip_dem():                                                         # đi kèm DVKTestDriver, không đụng máy quay
    theo_doi('dem', T['k'])
    if len(T['dong']) % 60 == 0: ghi_kiem('toc_goc_cay.csv')
def nhip_do():
    m, ng = T['than'], T['ng']; L = ng.get_actor_location(); v = ng.get_velocity(); q = [T['k'], round(G.get_time_seconds(T['w']), 5), round(G.get_world_delta_seconds(T['w']), 5), round(L.x, 3), round(L.y, 3), round(L.z, 3), round(math.hypot(v.x, v.y), 2)]
    for b in ('pelvis', 'ball_l', 'ball_r', 'foot_l', 'foot_r', 'head'): p = m.get_socket_location(b); q += [round(p.x, 3), round(p.y, 3), round(p.z, 3)]
    T['dong'].append(q)
    if len(T['dong']) % 300 == 0: ghi()
def ghi():
    with open(RA+'/khung.csv', 'w', newline='') as f: w = csv.writer(f); w.writerow(['k', 't', 'dt', 'x', 'y', 'z', 'toc_do']+[b+c for b in ('pelvis', 'ball_l', 'ball_r', 'foot_l', 'foot_r', 'head') for c in ('_x', '_y', '_z')]); w.writerows(T['dong'])
def ket():
    if T['xong']: return
    T['xong'] = True; log('XONG', T['k']); S.quit_game(T['w'], None, unreal.QuitPreference.QUIT, True)
def nhip(dt):
    try:
        if T['xong']: return
        if not T['w']:
            w = the_gioi()
            if not w: return
            T['w'] = w; tim(); log('CD', CD)
        T['k'] += 1; {'quay': nhip_quay, 'theo': nhip_theo, 'bon': nhip_bon, 'kiem': nhip_kiem, 'dem': nhip_dem, 'do': nhip_do}[CD]()
    except Exception: log('LOI', traceback.format_exc().replace('\n', ' | ')); T['loi'] = T.get('loi', 0)+1; ket() if T['loi'] > 3 and CD in ('quay', 'kiem') else None
log('bat dau', CD); H = unreal.register_slate_post_tick_callback(nhip)
