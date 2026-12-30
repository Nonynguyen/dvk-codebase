# -*- coding: utf-8 -*-
"""Chạy trong bản -game (không cần -DVKTest): đi theo kế hoạch JSON ở biến môi trường DVK_KE_HOACH, chụp ảnh và đo.
Mỗi bước: lenh [chuỗi console], cam [x,y,z,pitch,yaw,fov] | nguoi {vt:[x,y] hoặc 'P10', yaw, pitch}, an_nguoi, sang {như anh_sang.json}, cho (giây), anh (đường dẫn png), do {ten, s}.
Kết thúc tự thoát. Kết quả đo ghi vào "ket_qua" của kế hoạch."""
import unreal, os, sys, json, time, math, traceback, csv
D = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, D); sys.dont_write_bytecode = True
import dvk_sang
KH = json.load(open(os.environ['DVK_KE_HOACH'], encoding='utf-8')); G = unreal.GameplayStatics; S = unreal.SystemLibrary
TUYEN = {r['id']: r for r in csv.DictReader(open(os.path.join(D, '../../kit/reference/route.csv'), encoding='utf-8-sig'))}
W = unreal.find_object(None, KH.get('map', '/Game/DVK/V2/Maps/LV_DaoVongKiem_V2.LV_DaoVongKiem_V2'))
T = dict(i=0, pha=0, t0=time.time(), khung=[], cuoi=None, dau=time.time()); KQ = []; MID = {}
def log(*a): unreal.log_warning('DVKCHUP '+' '.join(str(x) for x in a))
def con(c): S.execute_console_command(W, c)
def lay(lop):
    if lop.startswith('PPV_'): a = G.get_all_actors_with_tag(W, lop); return a[0] if a else None
    if lop == 'PostProcessVolume': return next((a for a in G.get_all_actors_of_class(W, unreal.PostProcessVolume) if a.get_editor_property('unbound')), None)
    a = G.get_all_actors_of_class(W, getattr(unreal, lop)); return a[0] if a else None
def rot(p, y): r = unreal.Rotator(); r.pitch, r.yaw = p, y; return r
def vao(b):
    pc = G.get_player_controller(W, 0); ng = G.get_player_pawn(W, 0); ng.disable_input(pc)      # chuột, phím, tay cầm của người dùng không được lọt vào lượt chụp nền
    for c in b.get('lenh', []): con(c)
    if 'sang' in b:
        dvk_sang.ap(b['sang'], lay); t = dvk_sang.tham_so_troi(b['sang']); v = G.get_all_actors_with_tag(W, 'VomTroi')
        if t and v:
            c = v[0].static_mesh_component; m = c.get_material(0); m = m if isinstance(m, unreal.MaterialInstanceDynamic) else c.create_dynamic_material_instance(0, m)
            for k, x in t.items(): m.set_vector_parameter_value(k, unreal.LinearColor(*x)) if isinstance(x, list) else m.set_scalar_parameter_value(k, x)
    for dau, q in b.get('nhom', []):      # đổi thiết lập của nhóm instance theo tiền tố tên lưới: khoảng tắt gió, cách làm mới bóng ảo, tầm vẽ
        n = 0
        for a in G.get_all_actors_of_class(W, unreal.DVKInstances):
            c = a.get_editor_property('instances')
            if not c.static_mesh.get_name().startswith(tuple(dau)): continue
            n += 1; c.set_visibility(False)
            if 'wpo' in q: c.set_world_position_offset_disable_distance(int(q['wpo']))
            if 'bong' in q: c.set_editor_property('shadow_cache_invalidation_behavior', getattr(unreal.ShadowCacheInvalidationBehavior, q['bong']))
            if 'cull' in q: c.set_cull_distances(*q['cull'])
            c.set_visibility(True)
        log('nhom', dau, q, n)
    for ten, ts in b.get('doi_mi', {}).items():      # đổi tham số của đúng một MI, đếm lưới dùng nó và lưới không dùng
        trung, khac = {}, 0
        for a in G.get_all_actors_of_class(W, unreal.Actor):
            for c in a.get_components_by_class(unreal.StaticMeshComponent):
                for i, m in enumerate(c.get_materials()):
                    if m is None: continue
                    g = MID.get(m.get_path_name(), m.get_name())
                    if g != ten: khac += 1; continue
                    if not isinstance(m, unreal.MaterialInstanceDynamic): m = c.create_dynamic_material_instance(i, m); MID[m.get_path_name()] = ten
                    [m.set_scalar_parameter_value(k, x) for k, x in ts.items()]; n = c.static_mesh.get_name(); trung[n] = trung.get(n, 0)+1
        log('doi_mi', ten, ts, 'luoi dung', trung, 'slot khac khong dong', khac)
    if 'may_vl' in b:
        c = lay('VolumetricCloud').get_component_by_class(unreal.VolumetricCloudComponent); m = c.get_editor_property('material')
        if not isinstance(m, unreal.MaterialInstanceDynamic): m = unreal.MaterialLibrary.create_dynamic_material_instance(W, m); c.set_material(m)
        for k, x in b['may_vl'].items(): m.set_vector_parameter_value(k, unreal.LinearColor(*x)) if isinstance(x, list) else m.set_scalar_parameter_value(k, x)
    if 'nguoi' in b:
        n = b['nguoi']; v = n.get('vt')
        if v:
            if isinstance(v, str): v = [float(TUYEN[v]['ue_x_cm']), float(TUYEN[v]['ue_y_cm']), float(TUYEN[v]['ground_z_cm'])]
            ng.set_actor_location(unreal.Vector(v[0], v[1], (v[2] if len(v) > 2 else 1500)+110), False, True)
        if 'nhin' in n: L = ng.get_actor_location(); n['yaw'] = math.degrees(math.atan2(n['nhin'][1]-L.y, n['nhin'][0]-L.x))
        ng.set_actor_rotation(rot(0, n.get('xoay', n['yaw'])), True); pc.set_control_rotation(rot(n.get('pitch', -4), n['yaw'])); pc.set_view_target_with_blend(ng)
    if b.get('do_re'): do_re(ng)
    if b.get('thuoc'): thuoc()
    if 'cam_kiem' in b:      # máy ảnh theo hệ trục của kiếm: [x, y, z] máy, [x, y, z] điểm nhìn, fov
        t = kiem().get_world_transform(); p, q, f = b['cam_kiem']; p, q = t.transform_location(unreal.Vector(*p)), t.transform_location(unreal.Vector(*q)); r = unreal.MathLibrary.find_look_at_rotation(p, q); b['cam'] = [p.x, p.y, p.z, r.pitch, r.yaw, f]
    if 'an_nguoi' in b: [a.set_actor_hidden_in_game(b['an_nguoi']) for a in [ng]+list(ng.get_attached_actors())]
    if 'cam' in b:
        x, y, z, p, yw, f = b['cam']; c = lay('CameraActor')
        if b.get('theo_nguoi'): L = ng.get_actor_transform().transform_location(unreal.Vector(x, y, z)); x, y, z = L.x, L.y, L.z; yw += ng.get_actor_rotation().yaw
        c.set_actor_location(unreal.Vector(x, y, z), False, True); c.set_actor_rotation(rot(p, yw), True)
        k = c.get_component_by_class(unreal.CameraComponent); k.set_editor_property('field_of_view', f); k.set_editor_property('constrain_aspect_ratio', False); pc.set_view_target_with_blend(c)
def do_re(ng):
    """Dò va chạm thật trong game: tia thẳng đứng xuống từng rễ rời; tia ngang ở cao 30 cm quanh gốc cây gần đường; quét capsule nhân vật dọc tim đường."""
    PL = json.load(open(os.path.join(D, '../../models/moi-truong/bo-tri/placements_island.json'), encoding='utf-8')); V = unreal.Vector; ch = unreal.TraceTypeQuery.TRACE_TYPE_QUERY1; nn = unreal.DrawDebugTrace.NONE
    def tia(a, b):
        h = S.line_trace_single(W, V(*a), V(*b), ch, False, [ng], nn, True); h = h[1] if isinstance(h, tuple) else h
        if h is None: return None
        t = h.to_tuple(); return dict(vt=t[4], luoi=next((x.static_mesh.get_name() for x in t if isinstance(x, unreal.StaticMeshComponent) and x.static_mesh), '?'))
    R_ = [p for p in PL if 'SM_Root' in p['asset']]; dung = 0; cao = []
    for p in R_:
        h = tia((p['x'], p['y'], p['z']+150), (p['x'], p['y'], p['z']-150)); la = bool(h and h['luoi'].startswith('SM_Root')); dung += la == p['collide']
        if la: cao.append(h['vt'].z-p['z'])
    T_ = [p for p in PL if p['asset'] in ('SM_Tree_A', 'SM_Tree_B', 'SM_Tree_C')]; T_ = [p for p in T_ if min(math.hypot(p['x']-float(r['ue_x_cm']), p['y']-float(r['ue_y_cm'])) for r in TUYEN.values()) < 1500]; xa = []
    for p in T_:
        m = 0
        for k in range(24):
            a = k*math.pi/12; h = tia((p['x']+400*math.cos(a), p['y']+400*math.sin(a), p['z']+30), (p['x'], p['y'], p['z']+30))
            if h and h['luoi'] == p['asset']: m = max(m, math.hypot(h['vt'].x-p['x'], h['vt'].y-p['y'])/p['scale'])
        xa.append(m)
    P = json.load(open(os.path.join(D, '../../models/moi-truong/script/a19_path.json')))[::6]; cham = []
    for q, w in zip(P, P[1:]):
        for lech in (-60, 0, 60):
            d = math.hypot(w[0]-q[0], w[1]-q[1]) or 1; nx, ny = -(w[1]-q[1])/d*lech, (w[0]-q[0])/d*lech
            h = S.capsule_trace_single(W, V(q[0]+nx, q[1]+ny, q[2]+155), V(w[0]+nx, w[1]+ny, w[2]+155), 34, 98, ch, False, [ng], nn, True); h = h[1] if isinstance(h, tuple) else h
            if h is None: continue
            t = h.to_tuple()
            if t[0]: cham.append((round(q[0]), round(q[1]), lech, next((x.static_mesh.get_name() for x in t if isinstance(x, unreal.StaticMeshComponent) and x.static_mesh), '?')))
    r = dict(re_roi=len(R_), dung_co_va_cham=dung, re_co_khoi=len(cao), dinh_khoi_so_goc_cm=[round(min(cao), 1), round(max(cao), 1)] if cao else None, cay_gan_moc=len(T_), goc_cay_cham_xa_nhat_cm_chia_ti_le=[round(min(xa)), round(sum(xa)/len(xa)), round(max(xa))] if xa else None, doan_quet=3*(len(P)-1), capsule_cham=cham[:20], so_cham=len(cham)); KQ.append(r); log('DO_RE', json.dumps(r, ensure_ascii=False))
def kiem(): return [c for c in G.get_player_pawn(W, 0).get_components_by_class(unreal.StaticMeshComponent) if c.static_mesh and c.static_mesh.get_name() == 'SM_KiemVong'][0]
def thuoc():
    """Thước 156 cm, vạch đen trắng 10 cm, gắn song song lưỡi kiếm. Chỉ sinh trong lượt chạy, không vào map."""
    k = kiem(); b = k.static_mesh.get_bounding_box(); ds = [a for a in G.get_all_actors_of_class(W, unreal.StaticMeshActor) if a.static_mesh_component.static_mesh is None]
    log('thuoc, so khoi', len(ds), 'kiem z', round(b.min.z, 1), round(b.max.z, 1)); goc = unreal.load_asset('/Engine/BasicShapes/BasicShapeMaterial')
    for i, a in enumerate(ds[:16]):
        dai = 10 if i < 15 else 6; c = a.static_mesh_component; c.set_mobility(unreal.ComponentMobility.MOVABLE); c.set_collision_enabled(unreal.CollisionEnabled.NO_COLLISION); c.set_static_mesh(unreal.load_asset('/Engine/BasicShapes/Cube'))
        m = unreal.MaterialLibrary.create_dynamic_material_instance(W, goc); x = .75 if i % 2 else .03; m.set_vector_parameter_value('Color', unreal.LinearColor(x, x, x, 1)); c.set_material(0, m)
        a.attach_to_component(k, '', unreal.AttachmentRule.SNAP_TO_TARGET, unreal.AttachmentRule.SNAP_TO_TARGET, unreal.AttachmentRule.KEEP_WORLD, False)
        a.set_actor_relative_location(unreal.Vector(KH.get('thuoc_x', 20), 0, b.min.z+i*10+dai/2), False, True); a.set_actor_scale3d(unreal.Vector(.02, .008, dai/100))
def nhip(dt):
    try:
        t = time.time()
        if T['cuoi']: T['khung'].append((t-T['cuoi'])*1000)
        T['cuoi'] = t
        if t-T['dau'] > KH.get('toi_da_s', 170): log('HET GIO'); return ket()
        if T['pha'] == 0:
            if t-T['t0'] < KH.get('cho_dau', 6): return
            T['pha'] = 1
        if T['i'] >= len(KH['buoc']): return ket()
        b = KH['buoc'][T['i']]
        if T['pha'] == 1: vao(b); T.update(pha=2, t0=t)
        elif T['pha'] == 2 and t-T['t0'] >= b.get('cho', 2.5):
            if 'do' in b: T['khung'] = []; con('csvprofile start filename=%s.csv' % b['do']['ten']); T.update(pha=3, t0=t)
            elif 'anh' in b:
                p = b['anh'].replace('\\', '/'); os.makedirs(os.path.dirname(p), exist_ok=True)
                if os.path.exists(p): os.remove(p)
                con('HighResShot %d filename="%s"' % (b.get('phong', 1), p)); T.update(pha=4, t0=t)
            else: T.update(pha=1, i=T['i']+1)
        elif T['pha'] == 3 and t-T['t0'] >= b['do'].get('s', 3):
            con('csvprofile stop'); k = sorted(T['khung'][2:]); r = dict(ten=b['do']['ten'], n=len(k), tb=sum(k)/max(1, len(k)), p50=k[len(k)//2] if k else 0, p95=k[int(.95*(len(k)-1))] if k else 0); KQ.append(r)
            log('DO', r['ten'], 'n', r['n'], 'tb %.1f p50 %.1f p95 %.1f ms' % (r['tb'], r['p50'], r['p95'])); T.update(pha=5, t0=t)
        elif T['pha'] == 4 and (os.path.exists(b['anh']) and t-T['t0'] > .5 or t-T['t0'] > 8): log('ANH', b['anh'], os.path.exists(b['anh'])); T.update(pha=1, i=T['i']+1)
        elif T['pha'] == 5 and t-T['t0'] > .6: T.update(pha=1, i=T['i']+1)
    except Exception: log('LOI', traceback.format_exc().replace('\n', ' | ')); ket()
def ket():
    unreal.unregister_slate_post_tick_callback(H)
    if KH.get('ket_qua'): json.dump(KQ, open(KH['ket_qua'], 'w', encoding='utf-8'), indent=1)
    log('XONG', T['i'], '/', len(KH['buoc'])); S.quit_game(W, None, unreal.QuitPreference.QUIT, True)
log('bat dau, world', W); H = unreal.register_slate_post_tick_callback(nhip)
