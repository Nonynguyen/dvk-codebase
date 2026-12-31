# -*- coding: utf-8 -*-
"""D12: kiểm vị trí mọi vật của lâu đài, không cần Unreal. <python có numpy, scipy> kiem.py [so] ; "so": in hết, không thì mỗi loại 12 dòng.
Đọc bo-tri/laudai/*.json và de-xuat/placements_laudai.json -> kit/reports/LAU_DAI/D12/kiem.json. Mã thoát 1 khi có lỗi nặng.
Lưới đọc bằng Blender một lần, nhớ ở Luu_tu_nhap/lau_dai_kiem/luoi.npz; tệp FBX nào mới hơn thì đọc lại.
Trục UE của lưới: X giữ nguyên, Y đổi dấu so với Blender. Điểm mẫu rải theo diện tích nên khe hở nhỏ hơn 3 cm không thấy được."""
import os, sys, json, glob, math
_d = os.path.dirname(os.path.abspath(__file__)).replace('\\', '/'); DVK = os.path.dirname(os.path.dirname(_d)); NHO = DVK+'/Luu_tu_nhap/lau_dai_kiem/'; MAU = 2600
try: import bpy
except ImportError: bpy = None
if bpy:      # ---- chạy trong Blender: đọc FBX thành điểm mẫu
    import numpy as np
    ra = {}
    for n, f in json.load(open(NHO+'doc.json', encoding='utf-8')).items():
        [bpy.data.objects.remove(o) for o in list(bpy.data.objects)]; bpy.ops.import_scene.fbx(filepath=f); R = np.random.default_rng(1)
        for loai, obs in (('v', [o for o in bpy.data.objects if o.type == 'MESH' and not o.name.startswith('UCX')]), ('c', [o for o in bpy.data.objects if o.type == 'MESH' and o.name.startswith('UCX')])):
            P, tg = [], 0
            for o in obs:
                me = o.data; me.calc_loop_triangles(); tg += len(me.loop_triangles); V = np.array([o.matrix_world @ v.co for v in me.vertices], float); T = np.array([t.vertices[:] for t in me.loop_triangles])
                if len(T): P.append(V[T])
            if not P: ra[loai+'|'+n] = np.zeros((0, 3), 'f'); continue
            T = np.concatenate(P); s = np.linalg.norm(np.cross(T[:, 1]-T[:, 0], T[:, 2]-T[:, 0]), axis=1); i = R.choice(len(T), MAU, p=s/s.sum()); a, b = R.random((2, MAU)); k = a+b > 1; a[k], b[k] = 1-a[k], 1-b[k]
            Q = T[i, 0]+(T[i, 1]-T[i, 0])*a[:, None]+(T[i, 2]-T[i, 0])*b[:, None]; W = T.reshape(-1, 3); Q = np.concatenate([Q, W[W.argmin(0)], W[W.argmax(0)]]); Q[:, 1] *= -1; ra[loai+'|'+n] = Q.astype('f')
            if loai == 'v': ra['t|'+n] = np.array([tg, len(obs)])
    np.savez(NHO+'moi.npz', **ra); sys.exit(0)
import subprocess, collections, numpy as np
from scipy.spatial import cKDTree
sys.path.insert(0, _d); import bo_cuc as L
sys.path.insert(0, DVK+'/pipeline/ue_final'); import dvk_bang as B
CHI_TIET = 'so' in sys.argv; LOI = collections.OrderedDict(); NANG = {'thieu_fbx', 'lo_lung', 'chim', 'xuyen_tuong', 'chan_cua', 'tren_lo_san', 'chan_loi_di', 'xuyen_nhau', 'treo_sai', 'chua_gom', 'chau_than_vuong', 'xac_ho_nen'}
def loi(loai, p, *a, so=0.): LOI.setdefault(loai, []).append((round(float(so), 3), '%s [%s] %s' % (p['asset'], p.get('group', ''), ' '.join(map(str, a)))))
# ---- vị trí
TEP = {os.path.basename(f)[:-5]: json.load(open(f, encoding='utf-8')) for f in sorted(glob.glob(L.BT+'laudai/*.json'))}; ds = [dict(p, tep=k, i=i) for k, q in TEP.items() for i, p in enumerate(q)]; BO = {(p['asset'], p['x'], p['y'], p['z']) for p in json.load(open(os.path.dirname(os.path.abspath(__file__))+'/rieng_bo.json', encoding='utf-8'))}; ds = [p for p in ds if (p['asset'], p['x'], p['y'], p['z']) not in BO]
gom = json.load(open(L.BT+'de-xuat/placements_laudai.json', encoding='utf-8')); vo = [p for p in gom if p.get('group') == 'vo']
khoa = lambda p: (p['asset'], p['x'], p['y'], p['z'], p['yaw']); a, b = collections.Counter(map(khoa, ds)), collections.Counter(khoa(p) for p in gom if p.get('group') != 'vo')
for k, n in ((a-b)+(b-a)).items(): LOI.setdefault('chua_gom', []).append((n, '%s lệch giữa laudai/*.json và placements_laudai.json: chạy bay.py' % k[0]))
# ---- lưới
LUOI = {m['ten']: m['lod'][0] for m in B.ds_luoi()}; can = sorted({p['asset'] for p in ds+vo}); tm = NHO+'luoi.npz'; os.makedirs(NHO, exist_ok=True); M = dict(np.load(tm)) if os.path.exists(tm) else {}
for n in can:
    if n not in LUOI: LOI.setdefault('thieu_fbx', []).append((sum(p['asset'] == n for p in ds+vo), n))
moi = {n: LUOI[n] for n in can if n in LUOI and ('v|'+n not in M or float(M.get('m|'+n, 0)) != os.path.getmtime(LUOI[n]))}
if moi:
    print('doc', len(moi), 'FBX', flush=True); json.dump(moi, open(NHO+'doc.json', 'w', encoding='utf-8')); q = subprocess.run([os.environ['DVK_BLENDER'], '-b', '--factory-startup', '--python-exit-code', '1', '-P', os.path.abspath(__file__)], capture_output=True, text=True, encoding='utf-8', errors='replace')
    if q.returncode: print(q.stdout[-1500:], q.stderr[-1500:]); sys.exit(2)
    M.update(np.load(NHO+'moi.npz')); [M.__setitem__('m|'+n, np.array(os.path.getmtime(f))) for n, f in moi.items()]; np.savez(tm, **M)
def ma_tran(p):
    r, y, z = [math.radians(p.get(k, 0)) for k in ('roll', 'yaw', 'pitch')]; cr, sr, cy, sy, cp, sp = math.cos(r), math.sin(r), math.cos(y), math.sin(y), math.cos(z), math.sin(z)
    return np.array([[cp*cy, cp*sy, sp], [sr*sp*cy-cr*sy, sr*sp*sy+cr*cy, -sr*cp], [-(cr*sp*cy+sr*sy), cy*sr-cr*sp*sy, cr*cp]])      # hàng = trục X, Y, Z của lưới trong thế giới (FRotationMatrix)
def the_gioi(p, loai='v'):
    """điểm mẫu -> (u, v, y)"""
    q = M[loai+'|'+p['asset']]
    if not len(q): return np.zeros((0, 3))
    W = (q*np.array(B.bo_ba(p.get('scale', 1)))) @ ma_tran(p); return np.column_stack([W[:, 1]+p['y']/100, W[:, 0]+p['x']/100-L.DX, W[:, 2]+p['z']/100-L.SAN])
ds = [p for p in ds if 'v|'+p['asset'] in M]
for p in ds: p['P'] = the_gioi(p); p['lo'], p['hi'] = p['P'].min(0), p['P'].max(0); p['o'] = np.array([p['y']/100, p['x']/100-L.DX, p['z']/100-L.SAN]); p['trong'] = -22 < p['o'][0] < 22 and 0 <= p['o'][1] < 28 and p['o'][2] > -.1
MONG = ('SM_LauDai_HoDan', 'SM_LauDai_Tham', 'SM_LauDai_VaiVun', 'SM_LauDai_KinhVun', 'SM_LauDai_Vun', 'SM_LauDai_Ten'); TREO = ('SM_LauDai_Co_', 'SM_LauDai_CanhCua_Treo', 'SM_Xac_Treo', 'SM_NhaVua', 'SM_LauDai_VongNen'); VK = tuple('SM_LauDai_'+k for k in ('Kiem', 'Giao', 'Riu', 'Seax', 'Bua', 'Moc', 'XaBeng', 'Duoc', 'Xo', 'CoRoi'))+('SM_LangDo_Khien', 'SM_LangDo_MuSat'); VUN = ('SM_LauDai_Dong', 'SM_LauDai_DaBan', 'SM_LauDai_Vun')
la = lambda p, q: p['asset'].startswith(q); H = B.DoCao(); dat_ = lambda u, v: H((v+L.DX)*100, u*100)/100-L.SAN
def san(u, v, t):
    if t == 0 and abs(u) <= L.THEM['nua'] and v >= L.THEM['v0']: return min(L.THEM['n'], int((v-L.THEM['v0'])/L.THEM['bac'])+1)*L.THEM['cao']
    return L.TANG[t]
def tang(p): return max(i for i, y in enumerate(L.TANG) if i == 0 or y <= p['o'][2]+.3)
# ---- đứng trên gì: đáy mỗi vật so với sàn, bậc, mặt bàn, đống đổ
for p in ds:
    if la(p, TREO): continue
    day = p['P'][p['P'][:, 2] < p['lo'][2]+.05]; day = day[:: max(1, len(day)//60)]
    if p['trong']: nen = np.array([san(u, v, tang(p)) for u, v, y in day])
    else: nen = np.array([dat_(u, v) for u, v, y in day])
    for q in ds:
        if q is p or la(q, TREO+MONG) or (q['lo'][:2] > p['hi'][:2]).any() or (q['hi'][:2] < p['lo'][:2]).any() or q['lo'][2] > p['lo'][2]+.05: continue
        k = q['P'][q['P'][:, 2] < p['lo'][2]+.12]
        if not len(k): continue
        d, i = cKDTree(k[:, :2]).query(day[:, :2], k=min(6, len(k)), distance_upper_bound=.07); z = np.append(k[:, 2], -99)[i]; nen = np.maximum(nen, z.max(1) if z.ndim > 1 else z)
    ho = float((day[:, 2]-nen).min()); w = 'u %.2f v %.2f y %.2f' % tuple(p['o'])
    if ho > .05: loi('lo_lung', p, w, 'hở %.2f m' % ho, so=ho)
    elif p['trong'] and p['tep'] != 'sanh' and p['o'][2] > L.TANG[tang(p)]+.4 and np.median(day[:, 2]-nen) > .1: loi('loi_mep_ban', p, w, so=np.median(day[:, 2]-nen))
    if not la(p, VUN+MONG+('SM_LauDai_HoDan', 'SM_FieldS')):
        if p['trong']: s = float((san(p['o'][0], p['o'][1], tang(p))-p['P'][:, 2] > .10).mean())
        else: s = float((np.array([dat_(u, v) for u, v, y in p['P'][::20]])-p['P'][::20, 2] > .10).mean())
        if s > .12: loi('chim', p, w, '%.0f%% thân dưới nền' % (100*s), so=s)
# ---- tường, cửa, lỗ sàn, cột
TG = {}
for (t, h, k), q in L.tuong().items(): TG.setdefault(t, []).extend((h, k, a, b, (L.NG if ng else L.TR)/2) for a, b, ng in q)
for p in ds:
    if not p['trong'] or la(p, VUN+MONG+TREO): continue
    t = tang(p); P = p['P']; xau = np.zeros(len(P), bool); w = 'u %.2f v %.2f tầng %d' % (p['o'][0], p['o'][1], t+1)
    for h, k, a, b, n in TG.get(t, []):
        d, c = (P[:, 1]-k, P[:, 0]) if h == 'h' else (P[:, 0]-k, P[:, 1]); m = (abs(d) < n-.05) & (c > a) & (c < b)
        if not m.any(): continue
        m &= L.vo(h, k, c, P[:, 2]) > 0
        for tt, hh, cu, cv, r, cao in L.CUA:
            if tt == t and hh == h and (cv if h == 'h' else cu) == k: m &= ~((abs(c-(cu if h == 'h' else cv)) < r/2) & (P[:, 2] < L.TANG[t]+cao))
        xau |= m
    if xau.mean() > .01: loi('xuyen_tuong', p, w, '%.0f%% trong tường' % (100*xau.mean()), so=xau.mean())
    for tt, hh, cu, cv, r, cao in L.CUA:
        if tt == t and p.get('collide', True) and not la(p, 'SM_LauDai_CanhCua'):
            c, d = (P[:, 0]-cu, P[:, 1]-cv) if hh == 'h' else (P[:, 1]-cv, P[:, 0]-cu); m = (abs(c) < r/2-.1) & (abs(d) < 1.) & (P[:, 2] > L.TANG[t]+.12) & (P[:, 2] < L.TANG[t]+2)
            if m.mean() > .01: loi('chan_cua', p, w, 'cửa u %s v %s' % (cu, cv), so=m.mean())
    for tt, u, v, r in L.LO_SAN:
        if tt == t and (np.hypot(P[:, 0]-u, P[:, 1]-v) < r).mean() > .1: loi('tren_lo_san', p, w, so=(np.hypot(P[:, 0]-u, P[:, 1]-v) < r).mean())
    if t == 0 and p['tep'] != 'sanh':
        for c in L.COT:
            m = (np.hypot(P[:, 0]-c[0], P[:, 1]-c[1]) < .42).mean()
            if m > .02: loi('xuyen_cot', p, w, so=m)
# ---- lối đi thử: nang nhân vật bán kính 0,34 m, bước lên được 0,45 m
rows = [r.strip().split(',') for r in open(DVK+'/kit/reference/thu_laudai.csv', encoding='utf-8')][1:]; D = [(r[0], float(r[2])/100, float(r[1])/100-L.DX, float(r[3])/100-L.SAN if r[3] else None) for r in rows]
D = [(n, u, v, dat_(u, v) if y is None else y) for n, u, v, y in D]; T5 = [(('P%02d' % (i+1)), r[2]/100, r[1]/100-L.DX) for i, r in enumerate(B.tuyen())]; T5 = [(n, u, v, dat_(u, v)) for n, u, v in T5]
def gan(p, A, Bb, day):
    a, b = np.array(A[1:3]), np.array(Bb[1:3]); lo, hi = np.minimum(a, b)-.6, np.maximum(a, b)+.6
    if (p['hi'][:2] < lo).any() or (p['lo'][:2] > hi).any() or p['hi'][2] < min(A[3], Bb[3])+day or p['lo'][2] > max(A[3], Bb[3])+1.9: return 9.
    P = p['C']; d = b-a; k = np.clip((P[:, :2]-a) @ d/max(1e-9, d @ d), 0, 1); y = A[3]+k*(Bb[3]-A[3]); m = (P[:, 2] > y+day) & (P[:, 2] < y+1.9); return float(np.linalg.norm(P[m, :2]-a-k[m, None]*d, axis=1).min()) if m.any() else 9.
for p in ds:
    if not p.get('collide', True): continue
    p['C'] = the_gioi(p, 'c'); p['C'] = p['C'] if len(p['C']) else p['P']
    for ten, tu in (('đi thử', D), ('P01-P18', T5)):
        m, A = min(((gan(p, a, b, .45), a[0]+'>'+b[0]) for a, b in zip(tu, tu[1:])), default=(9, ''))
        if m < .34: loi('di_qua_dong_do' if la(p, 'SM_LauDai_Dong') else 'chan_loi_di', p, 'u %.2f v %.2f y %.2f' % tuple(p['o']), ten, A, 'cách %.2f m' % m, so=.34-m)
        elif m < .42: loi('loi_di_sat', p, 'u %.2f v %.2f y %.2f' % tuple(p['o']), ten, A, 'cách %.2f m' % m, so=.42-m)
# ---- vật xuyên nhau: tỉ lệ điểm mẫu nằm sát mặt vật kia
Q = [p for p in ds if not la(p, MONG+TREO+('SM_LauDai_HoDan',))]
for p in Q: p['cay'] = cKDTree(p['P'])
for i, p in enumerate(Q):
    for q in Q[i+1:]:
        if (la(p, VUN) or la(q, VUN)) or (p['tep'] == q['tep'] == 'sanh') or (p['lo'] > q['hi']-.02).any() or (q['lo'] > p['hi']-.02).any(): continue
        if min(p['lo'][2], q['lo'][2])+.3 < max(p['lo'][2], q['lo'][2]) and abs(max(p['lo'][2], q['lo'][2])-min(p['hi'][2], q['hi'][2])) < .12: continue      # đồ đặt trên mặt bàn
        f = max((np.isfinite(b['cay'].query(a['P'], distance_upper_bound=.025)[0])).mean() for a, b in ((p, q), (q, p)))
        vk = any(la(a, VK) and la(b, ('SM_Xac_',)) for a, b in ((p, q), (q, p)))      # vũ khí rải cắt qua xác
        if f > .025: loi('vu_khi_xuyen_xac' if vk else 'xuyen_nhau', p, 'u %.2f v %.2f y %.2f' % tuple(p['o']), 'với', q['asset'], 'u %.2f v %.2f' % tuple(q['o'][:2]), '%.0f%%' % (100*f), so=f)
# ---- chậu than đặt chồng lên đồ khác; xác không áp xuống nền
for p in ds:
    if p.get('group') == 'den':
        for q in ds:
            if q is p or la(q, MONG+TREO+VUN) or (q['lo'] > p['hi']).any() or (q['hi'] < p['lo']).any(): continue
            m = (np.hypot(*(q['P'][:, :2]-p['o'][:2]).T) < .24) & (q['P'][:, 2] < p['o'][2]+1.) & (q['P'][:, 2] > p['o'][2]+.02)
            if m.mean() > .03: loi('chau_than_vuong', p, 'u %.2f v %.2f y %.2f' % tuple(p['o']), 'đè', q['asset'], 'u %.2f v %.2f' % tuple(q['o'][:2]), so=m.mean())
for n in sorted({p['asset'] for p in ds if la(p, 'SM_Xac_') and not la(p, TREO)}):
    z = M['v|'+n][:, 2]; ap = float((z < z.min()+.12).mean()); ap < .12 and loi('xac_ho_nen', dict(asset=n), 'chỉ %.0f%% bề mặt nằm trong 12 cm sát đất, giữa thân cao %.2f m, đặt %d chỗ' % (100*ap, np.median(z), sum(p['asset'] == n for p in ds)), so=.12-ap)
# ---- hướng: đồ sát tường quay lưng vào tường, ghế quay về bàn, ghế nguyện quay về bàn thờ
huong = lambda p: np.array([math.sin(math.radians(p['yaw'])), math.cos(math.radians(p['yaw']))]); dem = collections.Counter(); ho_lung = []
for p in ds:
    if p['tep'] != 'phong' or p['group'] not in L.R: continue
    n = p['asset'].replace('SM_LangDo_', '')
    if n == 'DongCui': continue      # đi kèm bếp củi, cố ý xoay ngang
    f = huong(p); t = tang(p); R = L.R[p['group']]
    if n in ('GheLungCao', 'GheDau'):
        bn = [q for q in ds if q['group'] == p['group'] and q['asset'] in ('SM_LangDo_Ban', 'SM_LangDo_BanTron') and abs(q['o'][2]-p['o'][2]) < .1 and np.linalg.norm(q['o'][:2]-p['o'][:2]) < 1.3]
        if bn:
            q = min(bn, key=lambda q: np.linalg.norm(q['o'][:2]-p['o'][:2])); d = q['o'][:2]-p['o'][:2]; x = huong(q) if q['asset'].endswith('Ban') else d/np.linalg.norm(d); x = x if x @ d > 0 else -x; dem['ghế gần bàn'] += 1; (x @ f < .8 and n != 'GheDau') and loi('ghe_quay_sai', p, 'u %.2f v %.2f' % tuple(p['o'][:2]), so=1-x @ f); continue
    if n == 'GheNguyen' and p['group'] == 'ng':
        q = next((q for q in ds if q['group'] == p['group'] and q['asset'].endswith('BanTho')), None)
        if q is None: loi('thieu_ban_tho', p); continue
        d = q['o'][:2]-p['o'][:2]; d /= np.linalg.norm(d); dem['ghế nguyện'] += 1; d @ f < .7 and loi('ghe_nguyen_quay_sai', p, 'u %.2f v %.2f, cos %.2f' % (*p['o'][:2], d @ f), so=1-d @ f); continue
    if abs((p['yaw']+45) % 90-45) > .01 or p['o'][2] > L.TANG[t]+.1: continue
    lung = -f; k = int(abs(lung[1]) > .5); cuc = p['lo'][k] if lung[k] < 0 else p['hi'][k]; tv = R[4+k] if lung[k] < 0 else R[6+k]; dd = abs(cuc-tv); nua = next((w[4] for w in TG[t] if w[0] == ('h' if k else 'v') and w[1] == tv and w[2] <= p['o'][1-k] <= w[3]), .4); khe = dd-nua; dem['đồ sát tường'] += 1
    if khe > .6: loi('lung_khong_vao_tuong', p, 'u %.2f v %.2f, lưng cách tường %.2f' % (*p['o'][:2], khe), so=khe)
    else: ho_lung.append((khe, nua))
for n in sorted({b for a, b in ho_lung}): k = [a for a, b in ho_lung if b == n]; print('khe sau lưng đồ, tường dày %.1f: giữa %.2f m, lớn nhất %.2f m, %d món' % (2*n, np.median(k), max(k), len(k)))
# ---- xác treo cây: gốc là đầu dây, phải nằm trên cành thật
C = np.load(DVK+'/kit/reports/LAU_DAI/D10/khung/cay.npz');      # vỏ cây thật, trục UE, do do_hop.py ghi
CAY = [p for p in json.load(open(L.BT+'placements_island.json', encoding='utf-8')) if p['asset'].startswith('SM_Tree_')]; treo = [p for p in ds if la(p, 'SM_Xac_Treo')]
for p in treo:
    x = np.array([p['x'], p['y'], p['z']])/100; gn = []
    for c in CAY:
        if math.hypot(c['x']/100-x[0], c['y']/100-x[1]) > 9: continue
        e = np.array(C[c['asset'][8:]])[:, :3]*B.bo_ba(c.get('scale', 1)) @ ma_tran(c)+np.array([c['x'], c['y'], c['z']])/100; gn.append(np.linalg.norm(e-x, axis=1).min())
    g = min(gn, default=99); chan = p['lo'][2]-dat_(p['o'][0], p['o'][1]); g > .10 and loi('treo_sai', p, 'x %.1f y %.1f' % tuple(x[:2]), 'cành gần nhất cách %.2f m' % g, so=g); .15 < chan < 4 or loi('treo_sai', p, 'x %.1f y %.1f' % tuple(x[:2]), 'chân cách đất %.2f m' % chan, so=abs(chan))
# ---- tổng
dem_a = collections.Counter(p['asset'] for p in ds+[q for q in vo if 'v|'+q['asset'] in M]); tg = {n: int(M['t|'+n][0]) for n in dem_a}; KQ = dict(vat=sum(dem_a.values()), theo_tep={k: len(q) for k, q in TEP.items()}, vo=len(vo), loai_luoi=len(dem_a), tam_giac_luoi=sum(tg.values()), tam_giac_canh=sum(tg[n]*k for n, k in dem_a.items()), luoi_qua_80k=[n for n in tg if tg[n] > 80000], xac=sum(k for n, k in dem_a.items() if n.startswith('SM_Xac_')), treo=len(treo), co_tran='tran' in TEP, dem_huong=dict(dem), nang_nhat=sorted(((tg[n]*k, n, k) for n, k in dem_a.items()), reverse=True)[:8])
if KQ['luoi_qua_80k']: LOI['luoi_qua_80k'] = [(tg[n], n) for n in KQ['luoi_qua_80k']]
KQ['loi'] = {k: len(q) for k, q in LOI.items()}; o = DVK+'/kit/reports/LAU_DAI/D12'; os.makedirs(o, exist_ok=True); json.dump(dict(KQ, chi_tiet={k: sorted(q, reverse=True) for k, q in LOI.items()}), open(o+'/kiem.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(json.dumps(KQ, ensure_ascii=False))
for k, q in LOI.items(): print('\n%s %s: %d' % ('NẶNG' if k in NANG else 'nhẹ', k, len(q))); [print('  ', *x) for x in sorted(q, reverse=True)[:None if CHI_TIET else 12]]
sys.exit(1 if NANG & set(LOI) else 0)
