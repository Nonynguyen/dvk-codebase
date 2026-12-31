# -*- coding: utf-8 -*-
"""Nhóm 5: dựng map <gốc>/Maps/LV_DaoVongKiem_V2 từ models/moi-truong/bo-tri/placements_*.json, heightfield.json, route.csv. Cần b2, b3. Không đụng map mock.
Chạy lại thì xóa actor trong map V2 rồi đặt lại, nên không trùng; đừng đặt tay thứ gì vào map này."""
import sys, os, math, json
from collections import defaultdict, Counter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
for _m in ('dvk_bang', 'dvk_ue', 'dvk_sang'): sys.modules.pop(_m, None)
sys.dont_write_bytecode = True
import unreal, dvk_sang, dvk_bang as B
from dvk_ue import *
import l09_vat_lieu_ue as L9, l10_khong_khi_ue as L10, d11_anh_sang_ue as D11, d11_khong_khi_ue as D11K

N = Nhom('b5_canh'); C = B.CH['canh']; MAP = '%s/Maps/%s' % (B.UE, B.CH['ten_map'])
LES, EAS, UES = (unreal.get_editor_subsystem(x) for x in (unreal.LevelEditorSubsystem, unreal.EditorActorSubsystem, unreal.UnrealEditorSubsystem))
V = unreal.Vector; H = B.DoCao(); R = B.tuyen(); LUOI = {m['ten']: m for m in B.ds_luoi()}
def rot(p=0, y=0, r=0): q = unreal.Rotator(); q.pitch, q.yaw, q.roll = p, y, r; return q
_a = {}
def luoi(n):
    if n not in _a: _a[n] = nap(LUOI[n]['dich']+'/'+n) if n in LUOI else None
    return _a[n]
def sinh(lop, vt=(0, 0, 0), r=None, ten=None, tm=None):
    a = EAS.spawn_actor_from_class(lop, V(*vt), r or rot())
    if ten: a.set_actor_label(ten)
    if tm: a.set_folder_path(tm)
    return a
def sm_actor(sm, vt, r=None, s=(1, 1, 1), ten=None, tm=None, cham=True, vl=None):
    a = sinh(unreal.StaticMeshActor, vt, r, ten, tm); c = a.static_mesh_component; c.set_static_mesh(sm); a.set_actor_scale3d(V(*s))
    if vl: c.set_material(0, vl)
    if not cham: c.set_collision_profile_name('NoCollision')
    return a

def mo_map():
    if EAL.does_asset_exist(MAP):
        if not LES.load_level(MAP): raise RuntimeError('không mở được '+MAP)
    elif not LES.new_level(MAP): raise RuntimeError('không tạo được '+MAP)
    w = UES.get_editor_world()
    if B.CH['ten_map'] not in w.get_path_name(): raise RuntimeError('map đang mở là %s, dừng để không xóa nhầm' % w.get_path_name())
    n = 0
    for a in EAS.get_all_level_actors():
        if isinstance(a, (unreal.WorldSettings, unreal.Brush)) and not isinstance(a, unreal.PostProcessVolume): continue
        EAS.destroy_actor(a); n += 1
    N.log('map', MAP, 'xóa', n, 'actor cũ'); return w

def dia_hinh():
    ds = [n for n, m in LUOI.items() if m['dia_hinh']]; ok = 0
    for n in ds:      # StaticMeshActor riêng, tên mesh có "Terrain": bài thử GroundCheck dựa vào đó
        if luoi(n): sm_actor(luoi(n), (0, 0, 0), ten=n, tm='Terrain'); ok += 1
        else: N.loi('địa hình chưa nhập', n)
    b = sm_actor(EAL.load_asset('/Engine/BasicShapes/Plane'), (0, 0, 0), None, (30000, 30000, 1), 'Sea', 'Sea', False, nap_mi('M_Water')); b.static_mesh_component.set_cast_shadow(False); N.log('địa hình', ok, '/', len(ds))

def dat_vat():
    bo = {(q['asset'], q['x'], q['y']) for n in ('lang_bo', 'laudai_go', 'laudai_co') if os.path.exists(B.BO_TRI+'/%s.json' % n) for q in B.doc_json(B.BO_TRI+'/%s.json' % n)}; so_bo = 0      # cây có tán đâm vào nhà; tường, đá cũ trong nền lâu đài
    thieu, dem, inst, rieng, ho = Counter(), Counter(), defaultdict(list), 0, []
    for trk, ds in B.ds_dat().items():
        for i, p in enumerate(ds):
            if (p['asset'], p['x'], p['y']) in bo: so_bo += 1; continue
            sm = luoi(p['asset'])
            if not sm: thieu[p['asset']] += 1; continue
            z = p.get('z'); z = H(p['x'], p['y'])+(p.get('z_offset') or 0) if z is None else z      # z có sẵn đã gồm độ hạ thêm (Weapons/READY.txt)
            s = B.bo_ba(p.get('scale', 1)); r = rot(p.get('pitch', 0), p.get('yaw', 0), p.get('roll', 0)); cham = bool(p.get('collide', True)); dem[trk] += 1
            if not trk.startswith(('lang', 'laudai')) and trk not in C['actor_rieng'] and z-H(p['x'], p['y']) > C['nguong_ho_dat_cm']: ho.append((p['asset'], round(p['x']), round(p['y']), round(z-H(p['x'], p['y']))))
            if trk in C['actor_rieng']:
                a = sm_actor(sm, (p['x'], p['y'], z), r, s, '%s_%s_%03d' % (p['asset'], p.get('group', ''), i), dict(castle='Castle', lang='Village', lang_pho='Village', laudai='LauDai').get(trk, trk)+'/'+p.get('group', ''), cham); rieng += 1
                if p['asset'].startswith('SM_Xac_Treo'): a.static_mesh_component.set_mobility(unreal.ComponentMobility.MOVABLE); a.set_editor_property('tags', ['DVKDungDua'])      # DVKWeather::Swing
            else: inst[(trk, p['asset'], cham)].append(unreal.Transform(V(p['x'], p['y'], z), r, V(*s)))
    for (trk, n, cham), xs in inst.items():
        a = sinh(unreal.DVKInstances, ten='INST_%s_%s%s' % (trk, n, '' if cham else '_nocol'), tm='Instances/'+trk); c = a.get_editor_property('instances'); c.set_static_mesh(luoi(n)); c.set_collision_profile_name('BlockAll' if cham else 'NoCollision')
        cull = B.theo_tien_to(C['cull_cm'], n); wpo = B.theo_tien_to(C['wpo_tat_xa_cm'], n)
        if cull: c.set_cull_distances(int(cull[0]), int(cull[1]))
        if any(n.startswith(t) for t in C['khong_do_bong']): c.set_cast_shadow(False); dat(c, affect_distance_field_lighting=False, affect_dynamic_indirect_lighting=False)
        if wpo:
            try: dat(c, world_position_offset_disable_distance=int(wpo))      # [CHUA THU]
            except Exception as e: N.canh(n, 'không đặt được khoảng tắt gió', e)
        if n.startswith(tuple(C.get('bong_cung', []))): dat(c, shadow_cache_invalidation_behavior=unreal.ShadowCacheInvalidationBehavior.RIGID)      # U1: gió không làm mới bóng cây
        c.add_instances(xs, False, True)
        if c.get_instance_count() != len(xs): N.loi(n, 'có', c.get_instance_count(), 'instance, cần', len(xs))
    if so_bo != len(bo): N.loi('lang_bo.json, laudai_go.json có', len(bo), 'vật, chỉ khớp', so_bo)
    if thieu: N.loi('placements dùng mesh chưa nhập:', dict(thieu))
    if ho: N.canh(len(ho), 'vật có gốc cao hơn mặt đất quá', C['nguong_ho_dat_cm'], 'cm:', ho[:20])
    N.bc['dat'] = dict(dem); N.bc['ho_dat'] = ho; N.log('đặt', dict(dem), 'actor thành', rieng, 'nhóm instance', len(inst))

def om_cau(ps):
    """Bỏ điểm tường nằm trên trục cầu, chèn bốn góc ôm mặt cầu. Hộp tường dày 80 cm nên lùi 40 cm để mép trong trùng mép cầu."""
    f = B.BO_TRI+'/lang_ben.json'
    if not os.path.exists(f): return ps
    c = B.doc_json(f); (gx, gy), (dx, dy) = c['goc'], c['dau']; d = math.hypot(dx-gx, dy-gy); ux, uy = (dx-gx)/d, (dy-gy)/d; r = c['rong']/2+40
    st = lambda p: ((p[0]-gx)*ux+(p[1]-gy)*uy, -(p[0]-gx)*uy+(p[1]-gy)*ux); vt = lambda s, t: (gx+ux*s-uy*t, gy+uy*s+ux*t)
    bo = [k for k, p in enumerate(ps) if st(p)[0] > -2000 and abs(st(p)[1]) < r+40]; con = [k for k in range(len(ps)) if k not in bo]
    # đoạn bờ cắt trục cầu: hai điểm còn lại liền nhau nằm hai bên trục
    for i, k in enumerate(con):
        q = con[(i+1) % len(con)]; (s0, t0), (s1, t1) = st(ps[k]), st(ps[q])
        if t0*t1 < 0 and min(s0, s1) > -2000 and max(abs(t0), abs(t1)) < 4000:
            h = 1 if t0 > 0 else -1; bien = lambda t: next((s for s in range(0, int(d), 20) if H(*vt(s, t)) < 45), 0); return [ps[j] for j in con[:i+1]]+[vt(bien(h*r), h*r), vt(d+40, h*r), vt(d+40, -h*r), vt(bien(-h*r), -h*r)]+[ps[j] for j in con[i+1:]]
    raise RuntimeError('không tìm được chỗ tường biển cắt cầu tàu')

def tuong_bien():
    """160 đoạn hộp vô hình quanh bờ, tại cao độ 45 cm, như mock. Chỗ có cầu tàu (lang_ben.json) thì vòng ra ôm mặt cầu."""
    n = 160; ps = []
    for k in range(n):
        a = 2*math.pi*k/n; r = 29800.0
        while r > 5000 and H(r*math.cos(a), r*math.sin(a)) < 45: r -= 50
        ps.append((r*math.cos(a), r*math.sin(a)))
    ps = om_cau(ps); n = len(ps)
    for k in range(n):
        (x0, y0), (x1, y1) = ps[k], ps[(k+1) % n]; d = math.hypot(x1-x0, y1-y0)
        w = sinh(unreal.DVKInvisibleWall, ((x0+x1)/2, (y0+y1)/2, 400), rot(0, math.degrees(math.atan2(y1-y0, x1-x0))), 'Wall_%03d' % k, 'CoastWall'); w.get_editor_property('box').set_box_extent(V(d/2+60, 40, 700), True)
    N.log('tường biển', n, 'đoạn, gần P01 nhất', round(min(math.hypot(R[0][1]-x, R[0][2]-y) for x, y in ps)), 'cm')

def anh_sang():
    """Thông số nằm trong anh_sang.json (A21)."""
    P = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'anh_sang.json'), encoding='utf-8')); mv = unreal.ComponentMobility.MOVABLE; co = {}
    for lop, ten, vt in (('DirectionalLight', 'Sun', (0, 0, 5000)), ('SkyAtmosphere', 'SkyAtmosphere', (0, 0, 0)), ('SkyLight', 'SkyLight', (0, 0, 3000)), ('VolumetricCloud', 'Clouds', (0, 0, 0)), ('ExponentialHeightFog', 'Fog', (0, 0, 900)), ('PostProcessVolume', 'PPV', (0, 0, 0))):
        if 'vom_troi' in P and lop in ('SkyAtmosphere', 'VolumetricCloud'): continue
        co[lop] = sinh(getattr(unreal, lop), vt, ten=ten, tm='Lighting')
    co['DirectionalLight'].get_component_by_class(unreal.DirectionalLightComponent).set_mobility(mv); co['SkyLight'].get_component_by_class(unreal.SkyLightComponent).set_mobility(mv)
    if 'vom_troi' in P:
        a = sm_actor(EAL.load_asset('/Engine/BasicShapes/Sphere'), (0, 0, 0), None, (30000, 30000, 30000), 'VomTroi', 'Lighting', False, nap_mi('MI_Troi')); a.set_editor_property('tags', ['VomTroi']); a.static_mesh_component.set_cast_shadow(False); a.static_mesh_component.set_mobility(mv)
        dat(a.static_mesh_component, affect_distance_field_lighting=False, affect_dynamic_indirect_lighting=False)
    else:
        c = co['VolumetricCloud'].get_component_by_class(unreal.VolumetricCloudComponent); mi = nap_mi('MI_CloudsGrey')
        if mi: c.set_material(mi) if hasattr(c, 'set_material') else dat(c, material=mi)
    p = co['PostProcessVolume']; dat(p, unbound=True); st = p.get_editor_property('settings'); dat(st, override_auto_exposure_method=True, auto_exposure_method=unreal.AutoExposureMethod.AEM_HISTOGRAM); dat(p, settings=st)
    for nhom, ten in (('vung_rung', 'PPV_Rung'), ('vung_dong', 'PPV_Dong')):
        if nhom not in P: continue
        v = P[nhom]; q = sinh(unreal.PostProcessVolume, tuple(v['tam']), ten=ten, tm='Lighting'); g0, g1 = q.get_actor_bounds(False); N.log(ten, 'hộp gốc', g1)
        if min(g1.x, g1.y, g1.z) < 1: N.loi(ten, 'không có hộp, không giới hạn được vùng')
        else: q.set_actor_scale3d(V(*(n/g for n, g in zip(v['nua'], (g1.x, g1.y, g1.z)))))
        dat(q, unbound=False, blend_radius=float(v['chuyen']), priority=1.0, tags=[ten]); co[ten] = q; g0, g1 = q.get_actor_bounds(False); N.log(ten, 'tâm', g0, 'nửa cạnh', g1)
    dvk_sang.ap(P, co.get)
    c = sinh(unreal.CameraActor, (0, 0, 3000), ten='CamChup', tm='Test'); c.get_component_by_class(unreal.CameraComponent).set_mobility(mv)      # máy ảnh cho trong_game.py, không tự kích hoạt

def chinh():
    w = mo_map(); dia_hinh(); dat_vat(); L9.dat_fauna(sinh, luoi); tuong_bien(); anh_sang(); L10.dat_khong_khi(sinh, N, B); D11.dat_anh_sang(sinh, N); D11K.dat_khong_khi_lau_dai(sinh, N, B)
    _, x, y, z = R[0]; sinh(unreal.PlayerStart, (x, y, max(z, H(x, y))+102), rot(0, math.degrees(math.atan2(R[1][2]-y, R[1][1]-x))), 'PlayerStart_P01', 'Gameplay')
    for n, x, y, z in R: sinh(unreal.TargetPoint, (x, y, z), ten=n, tm='Route')
    dat(w.get_world_settings(), default_game_mode=unreal.load_class(None, '/Script/DaoVongKiem.DVKGameMode'), kill_z=-3000.0)
    if not LES.save_current_level(): N.loi('không lưu được map')
    N.bc['moi'].append(MAP); N.log('actor', len(EAS.get_all_level_actors()))
N.chay(chinh)
