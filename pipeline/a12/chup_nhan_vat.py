# -*- coding: utf-8 -*-
"""Chạy trong bản -game: chụp cận nhân vật theo kế hoạch JSON (DVK_KE_HOACH). Bước: nguoi {vt, yaw}, sang, may {xuong, lech, az, el, xa, fov}, tex {slot: {BC|N|ORM: tệp}}, so {slot: {tham số: giá trị}}, dung (true: đóng băng hoạt cảnh), lenh [lệnh console], cho, anh.
az: 0 trước mặt, 90 bên phải nhân vật, 180 sau lưng. Texture đổi trong lượt chụp là tạm, không sinh asset."""
import unreal, os, sys, json, time, math, traceback, csv
D = os.path.dirname(os.path.abspath(__file__)); UF = os.path.join(D, '..', 'ue_final'); sys.path.insert(0, UF); sys.dont_write_bytecode = True
import dvk_sang
KH = json.load(open(os.environ['DVK_KE_HOACH'], encoding='utf-8')); G = unreal.GameplayStatics; S = unreal.SystemLibrary
TUYEN = {r['id']: r for r in csv.DictReader(open(os.path.join(D, '../../kit/reference/route.csv'), encoding='utf-8-sig'))}
W = unreal.find_object(None, KH.get('map', '/Game/DVK/V2/Maps/LV_DaoVongKiem_V2.LV_DaoVongKiem_V2')); T = dict(i=0, pha=0, t0=time.time(), dau=time.time()); GOC = {}; GIU = []
def log(*a): unreal.log_warning('DVKCHUP '+' '.join(str(x) for x in a))
def con(c): S.execute_console_command(W, c)
def lay(lop):
    a = G.get_all_actors_of_class(W, getattr(unreal, lop)); return a[0] if a else None
def rot(p, y): r = unreal.Rotator(); r.pitch, r.yaw = p, y; return r
def luoi():
    return [c for c in G.get_player_pawn(W, 0).get_components_by_class(unreal.SkeletalMeshComponent) if c.get_num_materials() >= 7][0]
def vao(b):
    pc = G.get_player_controller(W, 0); ng = G.get_player_pawn(W, 0); ng.disable_input(pc)
    for c in b.get('lenh', []): con(c)
    if 'sang' in b:
        dvk_sang.ap(b['sang'], lay); t = dvk_sang.tham_so_troi(b['sang']); v = G.get_all_actors_with_tag(W, 'VomTroi')
        if t and v:
            c = v[0].static_mesh_component; m = c.get_material(0); m = m if isinstance(m, unreal.MaterialInstanceDynamic) else c.create_dynamic_material_instance(0, m)
            for k, x in t.items(): m.set_vector_parameter_value(k, unreal.LinearColor(*x)) if isinstance(x, list) else m.set_scalar_parameter_value(k, x)
    if 'nguoi' in b:
        n = b['nguoi']; v = n['vt']; v = [float(TUYEN[v][k]) for k in ('ue_x_cm', 'ue_y_cm', 'ground_z_cm')] if isinstance(v, str) else v
        ng.set_actor_location(unreal.Vector(v[0], v[1], v[2]+110), False, True); ng.set_actor_rotation(rot(0, n['yaw']), True); pc.set_control_rotation(rot(0, n['yaw']))
    if 'dung' in b:
        for c in G.get_player_pawn(W, 0).get_components_by_class(unreal.SkeletalMeshComponent): c.set_editor_property('pause_anims', b['dung'])
    if b.get('cho_shader'):
        t1 = time.time(); L = getattr(unreal, 'AutomationLibrary', None); f = getattr(L, 'finish_loading_before_screenshot', None); log('SHADER', 'co ham' if f else 'KHONG CO HAM', f and f(), 'cho %.0f s' % (time.time()-t1)); T['dau'] += time.time()-t1
        log('CVAR r.AllowStaticLighting =', S.get_console_variable_int_value('r.AllowStaticLighting'))
    m = luoi(); ten = [str(x) for x in m.get_material_slot_names()]
    for s, ds in b.get('tex', {}).items():      # {slot: {tham số: tệp} | null}; null trả về vật liệu gốc
        i = ten.index(s); GOC.setdefault(s, m.get_material(i))
        if ds is None: m.set_material(i, GOC[s]); continue
        d = m.create_dynamic_material_instance(i, GOC[s])
        for q, p in ds.items():
            tx = unreal.RenderingLibrary.import_file_as_texture2d(W, p); tx.set_editor_property('srgb', q == 'BC')
            if q == 'N': tx.set_editor_property('compression_settings', unreal.TextureCompressionSettings.TC_NORMALMAP)
            d.set_texture_parameter_value(q, tx); GIU.append((tx, d)); log('TEX', s, q, p.split('/')[-1], tx.blueprint_get_size_x())
    for s, k in b.get('so', {}).items():
        i = ten.index(s); d = m.get_material(i)
        if not isinstance(d, unreal.MaterialInstanceDynamic): GOC.setdefault(s, d); d = m.create_dynamic_material_instance(i, d); GIU.append(d)
        for q, x in k.items(): d.set_vector_parameter_value(q, unreal.LinearColor(*x)) if isinstance(x, list) else d.set_scalar_parameter_value(q, x)
    if 'ssp' in b:      # {thuộc tính: giá trị} của hồ sơ tán xạ da, chỉ trong bộ nhớ, không lưu
        a = unreal.load_asset('/Game/DVK/V2/Materials/SSP_Da'); t = a.get_editor_property('settings')
        if not GOC.get('ssp'): GOC['ssp'] = 1; log('SSP', t.export_text())
        for k, x in b['ssp'].items(): t.set_editor_property(k, unreal.LinearColor(*x) if isinstance(x, list) else x)
        a.set_editor_property('settings', t); log('SSP moi', b['ssp'])
def may(b):
    a = b['may']; pc = G.get_player_controller(W, 0); ng = G.get_player_pawn(W, 0); c = lay('CameraActor')
    p = luoi().get_socket_location(a['xuong']) if a.get('xuong') else ng.get_actor_location(); y = ng.get_actor_rotation().yaw; h = math.radians(y); lx, ly, lz = a.get('lech', [0, 0, 0])
    p = unreal.Vector(p.x+lx*math.cos(h)-ly*math.sin(h), p.y+lx*math.sin(h)+ly*math.cos(h), p.z+lz); az, el, d = math.radians(y+a['az']), math.radians(a.get('el', 0)), a['xa']
    c.set_actor_location(unreal.Vector(p.x+d*math.cos(az)*math.cos(el), p.y+d*math.sin(az)*math.cos(el), p.z+d*math.sin(el)), False, True); c.set_actor_rotation(rot(-a.get('el', 0), y+a['az']+180), True)
    k = c.get_component_by_class(unreal.CameraComponent); k.set_editor_property('field_of_view', a.get('fov', 25)); k.set_editor_property('constrain_aspect_ratio', False); pc.set_view_target_with_blend(c)
def nhip(dt):
    try:
        t = time.time()
        if t-T['dau'] > KH.get('toi_da_s', 200): log('HET GIO'); return ket()
        if T['pha'] == 0:
            if t-T['t0'] < KH.get('cho_dau', 6): return
            T['pha'] = 1; con('EnableCheats'); lay('CameraActor') or con('summon /Script/Engine.CameraActor')
            for l in KH.get('lenh', []): con(l)
            return
        if T['i'] >= len(KH['buoc']): return ket()
        b = KH['buoc'][T['i']]
        if T['pha'] == 1: vao(b); T.update(pha=2, t0=t)
        elif T['pha'] == 2:
            if 'may' in b: may(b)       # bám theo xương tới lúc chụp
            if t-T['t0'] < b.get('cho', 1.5): return
            if 'do_ms' in b:        # ghi thời lượng khung thật giữa hai nhịp, do_ms giây, ra b['csv']
                if 'ms' not in T: T.update(ms=[], cuoi=time.perf_counter()); return
                x = time.perf_counter(); T['ms'].append((x-T['cuoi'])*1000); T['cuoi'] = x
                if sum(T['ms']) < b['do_ms']*1000: return
                q = sorted(T.pop('ms')); os.makedirs(os.path.dirname(b['csv']), exist_ok=True); open(b['csv'], 'w').write('frame_ms\n'+'\n'.join('%.3f' % v for v in q)+'\n')
                log('MS', b['csv'].split('/')[-1], 'n', len(q), 'tb %.2f' % (sum(q)/len(q)), 'p50 %.2f' % q[len(q)//2], 'p95 %.2f' % q[math.ceil(.95*len(q))-1]); T.update(pha=1, i=T['i']+1); return
            if 'anh' not in b: T.update(pha=1, i=T['i']+1); return
            p = b['anh']; os.makedirs(os.path.dirname(p), exist_ok=True)
            if os.path.exists(p): os.remove(p)
            con('HighResShot 1 filename="%s"' % p); T.update(pha=4, t0=t)
        elif T['pha'] == 4 and (os.path.exists(b['anh']) and t-T['t0'] > .4 or t-T['t0'] > 8): log('ANH', b['anh'], os.path.exists(b['anh'])); T.update(pha=1, i=T['i']+1)
    except Exception: log('LOI', traceback.format_exc().replace('\n', ' | ')); ket()
def ket(): unreal.unregister_slate_post_tick_callback(H); log('XONG', T['i'], '/', len(KH['buoc'])); S.quit_game(W, None, unreal.QuitPreference.QUIT, True)
log('bat dau, world', W); H = unreal.register_slate_post_tick_callback(nhip)
