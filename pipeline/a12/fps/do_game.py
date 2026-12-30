# -*- coding: utf-8 -*-
"""Do FPS trong -game (U1). Ke hoach JSON o DVK_KE_HOACH.
{"ghi_tuyen": true}: chi ghi vi tri theo khung va bat CSV trong luc bai -DVKTest di that.
{"bien": [...], "buoc": [{ten, lenh[], nhom[[tien_to], {wpo,cull,bong,do_bong}], dung: s, di: s, profile, anh: {P06: tep}}]}: truoc MOI buoc tra bien va nhom luoi ve gia tri doc luc khoi dong."""
import unreal, os, sys, json, time, math, traceback, bisect
KH = json.load(open(os.environ['DVK_KE_HOACH'], encoding='utf-8')); G = unreal.GameplayStatics; S = unreal.SystemLibrary; V = unreal.Vector
W = unreal.find_object(None, '/Game/DVK/V2/Maps/LV_DaoVongKiem_V2.LV_DaoVongKiem_V2'); RA = KH['ra']; os.makedirs(RA, exist_ok=True)
D = os.path.dirname(os.path.abspath(__file__)); P = json.load(open(os.path.join(D, '../../../models/moi-truong/script/a19_path.json'))); CD = [0.]
for a, b in zip(P, P[1:]): CD.append(CD[-1]+math.hypot(b[0]-a[0], b[1]-a[1]))
import csv
TUYEN = {r['id']: r for r in csv.DictReader(open(os.path.join(D, '../../../kit/reference/route.csv'), encoding='utf-8-sig'))}
def log(*a): unreal.log_warning('DVKFPS '+' '.join(str(x) for x in a))
def con(c): S.execute_console_command(W, c)
def diem(s):
    i = min(max(bisect.bisect_right(CD, s)-1, 0), len(P)-2); u = (s-CD[i])/max(1e-6, CD[i+1]-CD[i]); return [a+(b-a)*u for a, b in zip(P[i], P[i+1])]
def s_cua(pid): x, y = float(TUYEN[pid]['ue_x_cm']), float(TUYEN[pid]['ue_y_cm']); return CD[min(range(len(P)), key=lambda i: math.hypot(P[i][0]-x, P[i][1]-y))]
def rot(p, y): r = unreal.Rotator(); r.pitch, r.yaw = p, y; return r
def dat(s):
    ng = G.get_player_pawn(W, 0); pc = G.get_player_controller(W, 0); a, b = diem(s), diem(s+500); y = math.degrees(math.atan2(b[1]-a[1], b[0]-a[0]))
    ng.set_actor_location(V(a[0], a[1], a[2]+100), False, False); ng.set_actor_rotation(rot(0, y), False); pc.set_control_rotation(rot(-4, y))
CB = {}
def nhom():
    r = []
    for a in G.get_all_actors_of_class(W, unreal.DVKInstances): c = a.get_editor_property('instances'); r.append((c.static_mesh.get_name(), c))
    return r
def dat_nhom(c, q):
    c.set_visibility(False)
    if 'wpo' in q: c.set_world_position_offset_disable_distance(int(q['wpo']))
    if 'bong' in q: c.set_editor_property('shadow_cache_invalidation_behavior', q['bong'] if not isinstance(q['bong'], str) else getattr(unreal.ShadowCacheInvalidationBehavior, q['bong']))
    if 'cull' in q: c.set_cull_distances(*[int(x) for x in q['cull']])
    if 'do_bong' in q: c.set_cast_shadow(q['do_bong'])
    c.set_visibility(True)
def doc(c): return dict(wpo=c.get_editor_property('world_position_offset_disable_distance'), bong=c.get_editor_property('shadow_cache_invalidation_behavior'), cull=[c.get_editor_property('instance_start_cull_distance'), c.get_editor_property('instance_end_cull_distance')], do_bong=c.get_editor_property('cast_shadow'))
DA = set()
def ap(b):
    for k, v in CB['bien'].items(): con('%s %s' % (k, v))
    for i, (n, c) in enumerate(CB['nhom']):
        q = {}
        for dau, x in b.get('nhom', []):
            if n.startswith(tuple(dau)): q.update(x)
        if q: dat_nhom(c, q); DA.add(i)
        elif i in DA: dat_nhom(c, CB['goc'][i]); DA.discard(i)
    for c in b.get('lenh', []): con(c)
    log('AP', b['ten'], 'nhom doi', len(DA))
def bat(ten): con('csvprofile startfile=u1_%s_%s.csv' % (KH['ten'], ten)); con('csvprofile start')
T = dict(i=-1, pha='dau', t0=time.time(), dau=time.time(), k=[], cuoi=None, hd=[]); KQ = []; TU = 0; TOC = KH.get('toc', 180)
def sang(p): T.update(pha=p, t0=time.time(), k=[])
def dem(ten, kieu):
    k = sorted(T['k'][3:]); n = len(k); r = dict(ten=ten, kieu=kieu, n=n, tb=sum(k)/n, p50=k[n//2], p95=k[int(.95*(n-1))], p99=k[int(.99*(n-1))], max=k[-1]); KQ.append(r); log('DO', ten, kieu, 'n', n, 'tb %.2f p50 %.2f p95 %.2f p99 %.2f' % (r['tb'], r['p50'], r['p95'], r['p99']))
def buoc_moi():
    global TU
    T['i'] += 1
    if T['i'] >= len(KH['buoc']): return ket()
    b = KH['buoc'][T['i']]; q = b.get('tu', KH['tu']); TU = s_cua(q[0])+q[1]; ap(b); dat(TU); T['anh'] = list(b.get('anh', {}).items()); sang('on')
def nhip(dt):
    try:
        t = time.time(); d = (t-T['cuoi'])*1000 if T['cuoi'] else 0; T['cuoi'] = t
        if KH.get('ghi_tuyen'):
            ng = G.get_player_pawn(W, 0)
            if ng is None: return
            if 'nhom' not in CB:
                CB.update(bien={}, nhom=nhom()); CB['goc'] = [doc(c) for _, c in CB['nhom']]; ap(dict(KH.get('ap', {}), ten=KH['ten'])); log('BIEN', {k.split()[0]: S.get_console_variable_string_value(k.split()[0]) for k in KH.get('ap', {}).get('lenh', [])})
            if T['pha'] == 'dau' and ng.get_velocity().length() > 50 and t-T['dau'] > 2: con('r.GPUCsvStatsEnabled 1'); bat('tuyen'); T['pha'] = 'ghi'
            return
        T['k'].append(d)
        if t-T['dau'] > KH.get('toi_da_s', 185): log('HET GIO o buoc', T['i']); return ket()
        p, q = T['pha'], t-T['t0']
        if p == 'dau':
            if q < KH.get('cho_dau', 10): dat(TU); return
            for c in ('r.VSync 0', 't.MaxFPS 0', 'r.GPUCsvStatsEnabled 1', 'r.ProfileGPU.ShowUI 0'): con(c)
            G.get_player_pawn(W, 0).disable_input(G.get_player_controller(W, 0))
            CB['bien'] = {k: S.get_console_variable_string_value(k) for k in KH['bien']}; CB['nhom'] = nhom(); CB['goc'] = [doc(c) for _, c in CB['nhom']]
            log('BIEN GOC', json.dumps(CB['bien'])); log('NHOM GOC', '; '.join('%s wpo %s cull %s bong %s do_bong %s' % (n, g['wpo'], g['cull'], str(g['bong']).split('.')[-1].split(':')[0], g['do_bong']) for (n, c), g in zip(CB['nhom'], CB['goc'])))
            return buoc_moi()
        b = KH['buoc'][T['i']]
        if p in ('on', 'dung'): dat(TU)
        if p == 'on' and q > b.get('on', KH.get('on', 1.8)): con('r.ProfileGPU.ShowUI 0'); bat(b['ten']+'_dung') if b.get('dung') else None; sang('dung')
        elif p == 'dung' and q >= b.get('dung', 0):
            if b.get('dung'): dem(b['ten'], 'dung'); con('csvprofile stop')
            if b.get('profile'): con('ProfileGPU')
            sang('nghi')
        elif p == 'nghi':
            dat(TU)
            if q > (2 if b.get('profile') else .5):
                if b.get('di'): bat(b['ten']+'_di'); sang('di')
                else: sang('anh')
        elif p == 'di':
            dat(TU+TOC*q)
            if q >= b['di']: dem(b['ten'], 'di'); con('csvprofile stop'); sang('anh')
        elif p == 'anh':
            if q < .4: return
            if not T['anh']: return buoc_moi()
            pid, f = T['anh'][0]; pid, _, lan = pid.partition('#'); dat(s_cua(pid))      # 'P06#2': anh lien tiep cung cho, khong cho lai
            if q > (.45 if lan else KH.get('cho_anh', 3)): 
                if os.path.exists(f): os.remove(f)
                con('HighResShot 1 filename="%s"' % f); T['f'] = f; sang('cho_anh')
        elif p == 'cho_anh':
            dat(s_cua(T['anh'][0][0].split('#')[0]))
            if (os.path.exists(T['f']) and q > .5) or q > 8: log('ANH', T['f'], os.path.exists(T['f'])); T['anh'].pop(0); sang('anh')
    except Exception: log('LOI', traceback.format_exc().replace('\n', ' | ')); ket()
def ket():
    unreal.unregister_slate_post_tick_callback(H); json.dump(dict(goc=CB.get('bien'), do=KQ), open('%s/%s.json' % (RA, KH['ten']), 'w'), indent=1); log('XONG', T['i'], '/', len(KH['buoc'])); S.quit_game(W, None, unreal.QuitPreference.QUIT, True)
log('bat dau', W); H = unreal.register_slate_post_tick_callback(nhip)
