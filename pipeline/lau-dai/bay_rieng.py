# -*- coding: utf-8 -*-
"""D05: xếp đồ riêng của lâu đài (d05_do.py) vào phòng -> bo-tri/laudai/rieng.json. <python có numpy, scipy> bay_rieng.py
Chạy sau bay_phong.py, rai_sanh.py và sau kiem.py (dùng điểm mẫu lưới trong Luu_tu_nhap/lau_dai_kiem/luoi.npz). Tránh mọi vật đã có, cửa, cửa sổ, lỗ sàn, tuyến đi thử.
Đồ làng phải nhường chỗ: in ra và ghi pipeline/lau-dai/rieng_bo.json; tệp này không tự xóa gì trong phong.json."""
import os, sys, math, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import bo_cuc as L
sys.path.insert(0, L.DVK+'/models/moi-truong/script'); from d00_lib import dat, np
M = np.load(L.DVK+'/Luu_tu_nhap/lau_dai_kiem/luoi.npz'); HOP = json.load(open(os.path.dirname(os.path.abspath(__file__))+'/hop_rieng.json', encoding='utf-8')); R = np.random.default_rng(1042); ds, bo, thieu = [], [], []
PHANG = ('SM_LauDai_Vun', 'SM_LauDai_VaiVun', 'SM_LauDai_Ten', 'SM_LauDai_KinhVun', 'SM_LauDai_Tham', 'SM_LangDo_ChanVai', 'SM_LangDo_SoChay')      # vụn mỏng: đồ được đè lên
CU = [dict(p, tep=t) for t in ('phong', 'xac_nha', 'sanh') for p in json.load(open(L.BT+'laudai/%s.json' % t, encoding='utf-8'))]
def diem(p):
    q = M['v|'+p['asset']]*p.get('scale', 1); c, s = math.cos(math.radians(p['yaw'])), math.sin(math.radians(p['yaw'])); return np.column_stack([p['y']/100+q[:, 0]*s+q[:, 1]*c, p['x']/100-L.DX+q[:, 0]*c-q[:, 1]*s, p['z']/100-L.SAN+q[:, 2]])
for p in CU: p['P'] = diem(p) if 'v|'+p['asset'] in M.files else np.zeros((0, 3))
D = L.duong(); DOAN = [(np.array(a[1:3]), np.array(b[1:3]), *(0. if q[3] is None else q[3] for q in (a, b))) for a, b in zip(D, D[1:])]
def xa_tuyen(P, y):
    m = np.full(len(P), 9.)
    for a, b, ya, yb in DOAN:
        if max(ya, yb) < y-.3 or min(ya, yb) > y+1.9: continue
        d = b-a; k = np.clip((P-a)@d/max(1e-9, d@d), 0, 1); m = np.minimum(m, np.linalg.norm(P-a-k[:, None]*d, axis=1))
    return m.min()
TU = L.tuong(); CS = L.cua_so()
class Phong:
    def __init__(s, m, t):
        s.m, s.t, s.y = m, t, L.TANG[t]; r = L.R[m]; s.day = [.7 if any(ng and a < c1 and b > c0 for a, b, ng in TU.get((t, h, k), [])) else .4 for h, k, c0, c1 in (('h', r[5], r[4], r[6]), ('v', r[4], r[5], r[7]), ('h', r[7], r[4], r[6]), ('v', r[6], r[5], r[7]))]
        s.o = (r[4]+s.day[1], r[5]+s.day[0], r[6]-s.day[3], r[7]-s.day[2]); s.r = r; s.da = []
    def vat(s): return [p for p in CU if p not in bo and len(p['P']) and p['P'][:, 2].min() < s.y+2.6 and p['P'][:, 2].max() > s.y-.05 and s.r[4]-1 < p['P'][:, 0].mean() < s.r[6]+1 and s.r[5]-1 < p['P'][:, 1].mean() < s.r[7]+1 and not p['asset'].startswith(PHANG)]
    def khung(s, n, u, v, yaw, le=0.):
        h = HOP['SM_LauDai_'+n]; c, k = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); X = np.array([(a, b) for a in np.linspace(h[0][0]-le, h[1][0]+le, 12) for b in np.linspace(h[0][1]-le, h[1][1]+le, 12)]); return np.column_stack([u+X[:, 1]*k+X[:, 0]*c, v+X[:, 1]*c-X[:, 0]*k])      # hộp: ngang (u lưới), trước (v lưới)
    def duoc(s, n, u, v, yaw, cham=True, le=.06, tuyen=.52, bo_qua=()):
        P = s.khung(n, u, v, yaw); lo, hi = P.min(0), P.max(0)
        if lo[0] < s.o[0]-.01 or lo[1] < s.o[1]-.01 or hi[0] > s.o[2]+.01 or hi[1] > s.o[3]+.01: return False
        if any((np.hypot(P[:, 0]-a, P[:, 1]-b) < r+.7).any() for t, a, b, r in L.LO_SAN if t == s.t): return False
        q = L.RIENG
        if s.m in ('vua', 'giap') and ((P[:, 0] > q['u1']-(.9 if s.m == 'giap' else .4)) & (P[:, 0] < q['u0']+.9) & (P[:, 1] < q['v1']+.6)).any(): return False
        if cham and (xa_tuyen(P, s.y) < tuyen or any((np.hypot(P[:, 0]-c[2], P[:, 1]-c[3]) < 1.3).any() for c in L.CUA if c[0] == s.t)): return False
        if not cham and xa_tuyen(P, s.y) < (.05 if n in ('ThamGau', 'DongXu') else .3): return False
        h = HOP['SM_LauDai_'+n]; c, k = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
        for p in s.vat():
            if p in bo_qua: continue
            w = p['P'][p['P'][:, 2] < s.y+h[1][2]+.05]; e = w[:, :2]-[u, v]; a, b = e[:, 0]*c-e[:, 1]*k, e[:, 0]*k+e[:, 1]*c
            if ((a > h[0][0]-le) & (a < h[1][0]+le) & (b > h[0][1]-le) & (b < h[1][1]+le)).any(): return False
        return not any(giao(P, q) for q in s.da)
    def ghi(s, n, u, v, yaw, cham=True, y=0.): s.da.append(s.khung(n, u, v, yaw, .06)); ds.append(dat('SM_LauDai_'+n, round(u, 3), round(v, 3), s.y+y, yaw=yaw, nhom=s.m, cham=cham))
    def tuong(s, n, chon=(0, 1, 2, 3), lan=900, uu=None):
        """sát tường: 0 nam, 1 tây, 2 bắc, 3 đông; uu: chỗ mong muốn (u, v), lấy chỗ gần nhất"""
        lung = HOP['SM_LauDai_'+n][0][1]; o = []
        for w in chon:
            u0, v0, u1, v1 = s.o; e = .03-min(lung, 0)
            for q in np.arange((u0 if w in (0, 2) else v0), (u1 if w in (0, 2) else v1), .12): o.append((q, v0+e, 0) if w == 0 else (u0+e, q, 90) if w == 1 else (q, v1-e, 180) if w == 2 else (u1-e, q, 270))
        o.sort(key=lambda q: math.hypot(q[0]-uu[0], q[1]-uu[1])) if uu else R.shuffle(o); o = [(float(a), float(b), int(c)) for a, b, c in o]
        for u, v, yaw in o:
            if s.vo_tuong(n, u, v, yaw) and s.duoc(n, u, v, yaw): s.ghi(n, u, v, yaw); return True
        thieu.append((s.m, n)); return False
    def ep(s, n, chon=(0, 1, 2, 3), uu=None, toi_da=3):
        """món chính bắt buộc phải có: chọn chỗ sát tường mà ít đồ làng phải nhường nhất; không đụng xác, vũ khí, chậu than"""
        lung = HOP['SM_LauDai_'+n][0][1]; e = .03-min(lung, 0); u0, v0, u1, v1 = s.o; tot = None; h = HOP['SM_LauDai_'+n]; do_ = [p for p in s.vat() if p['tep'] == 'phong' and p['group'] == s.m and p['asset'].startswith('SM_LangDo_')]; goc = [p for p in do_ if abs(p['z']/100-L.SAN-s.y) < .1]
        for w in chon:
            for q in np.arange((u0 if w in (0, 2) else v0), (u1 if w in (0, 2) else v1), .15):
                u, v, yaw = [(q, v0+e, 0), (u0+e, q, 90), (q, v1-e, 180), (u1-e, q, 270)][w]; u, v = float(u), float(v)
                if not s.vo_tuong(n, u, v, yaw) or not s.duoc(n, u, v, yaw, bo_qua=do_): continue
                P = s.khung(n, u, v, yaw, .06); lo, hi = P.min(0), P.max(0); dung = [p for p in goc if ((p['P'][:, :2] > lo) & (p['P'][:, :2] < hi)).all(1).any()]; d = len(dung)+(.12*math.hypot(u-uu[0], v-uu[1]) if uu else 0)
                if len(dung) <= toi_da and (tot is None or d < tot[0]): tot = (d, u, v, yaw, dung)
        if tot is None: thieu.append((s.m, n)); return False
        for p in tot[4]: bo_mot(p, s.t)
        s.ghi(n, *tot[1:4]); return True
    def vo_tuong(s, n, u, v, yaw, cua_so=False):
        """lưng phải còn tường: không đứng trước lỗ thủng; thảm tường tránh cả cửa sổ"""
        w = {0: 0, 90: 1, 180: 2, 270: 3}[yaw]; h, k = (('h', s.r[5]), ('v', s.r[4]), ('h', s.r[7]), ('v', s.r[6]))[w]; b = (HOP['SM_LauDai_'+n][1][0]-HOP['SM_LauDai_'+n][0][0])/2; a = u if h == 'h' else v; g = np.array([(a+x, s.y+y) for x in np.linspace(-b, b, 7) for y in np.linspace(.1, min(2.7, HOP['SM_LauDai_'+n][1][2]), 6)])
        if (L.vo(h, k, g[:, 0], g[:, 1]) < .15).any() or (h, k) == L.VO_DI[:2] and s.t == 0 and a+b > L.VO_DI[2]-.2 and a-b < L.VO_DI[3]+.2: return False
        return not cua_so or not (any(c[0] == s.t and c[1] == h and c[2] == k and abs(c[3]-a) < b+c[5]/2+.15 for c in CS) or any(c[0] == s.t and c[1] == h and (c[3] if h == 'h' else c[2]) == k and abs((c[2] if h == 'h' else c[3])-a) < b+c[4]/2+.2 for c in L.CUA))
    def tham(s, n, chon=(0, 1, 2, 3), uu=None):
        """thảm tường: tường trống không cửa, không cửa sổ; đồ thấp hơn 0,9 m được đứng trước nếu cách tường 15 cm"""
        o = [(float(q), w) for w in chon for q in np.arange((s.o[0] if w in (0, 2) else s.o[1])+1.6, (s.o[2] if w in (0, 2) else s.o[3])-1.6, .1)]; o.sort(key=lambda q: math.hypot((q[0] if q[1] in (0, 2) else s.o[0 if q[1] == 1 else 2])-uu[0], (q[0] if q[1] in (1, 3) else s.o[1 if q[1] == 0 else 3])-uu[1])) if uu else R.shuffle(o)
        for q, w in o:
            q = float(q); w = int(w); u, v, yaw = (q, s.o[1]+.025, 0) if w == 0 else (s.o[0]+.025, q, 90) if w == 1 else (q, s.o[3]-.025, 180) if w == 2 else (s.o[2]-.025, q, 270)
            if s.vo_tuong(n, u, v, yaw, True) and s.duoc(n, u, v, yaw, False, le=.0): s.ghi(n, u, v, yaw, False); return True
        thieu.append((s.m, n)); return False
    def giua(s, n, uu=None, cham=True, lan=2500, tuyen=.52, goc=None, **k):
        for i in range(lan):
            u, v = R.uniform(s.o[0]+.2, s.o[2]-.2), R.uniform(s.o[1]+.2, s.o[3]-.2)
            if uu and i < lan*.8: r = .3+4*i/lan; u, v = uu[0]+R.uniform(-r, r), uu[1]+R.uniform(-r, r)
            yaw = float(R.uniform(0, 360)) if goc is None else goc+float(R.uniform(-7, 7))
            if s.duoc(n, u, v, yaw, cham, tuyen=tuyen, **k): s.ghi(n, float(u), float(v), round(yaw, 2), cham); return True
        thieu.append((s.m, n)); return False
def giao(P, Q):
    lo, hi = np.maximum(P.min(0), Q.min(0)), np.minimum(P.max(0), Q.max(0)); return bool((hi > lo).all()) and bool((np.linalg.norm(P[:, None]-Q[None], axis=2) < .16).any())
def bo_mot(p, t):
    """một món đồ làng nhường chỗ, kèm món nhỏ đang nằm trên nó"""
    if p in bo: return
    bo.append(p); a, b = p['P'].min(0), p['P'].max(0); bo.extend(q for q in CU if q is not p and q['tep'] == 'phong' and q not in bo and q['z']/100-L.SAN > L.TANG[t]+.3 and a[0] < q['y']/100 < b[0] and a[1] < q['x']/100-L.DX < b[1] and q['z']/100-L.SAN < L.TANG[t]+1.3)
def go_bo(m, t, *ten):
    for n in ten: [bo_mot(p, t) for p in [p for p in CU if p['tep'] == 'phong' and p['group'] == m and p['asset'] == 'SM_LangDo_'+n and p not in bo and abs(p['z']/100-L.SAN-L.TANG[t]) < .1][:1]]
# ---- đại sảnh tiệc
p = Phong('an', 0); p.ep('TuongKhien'); p.tuong('GheCao'); p.tham('ThamTuong_A', (0, 2, 3)); p.tham('ThamTuong_B', (0, 2, 3)); p.giua('DanLia', cham=False); p.giua('VongNenRoi', cham=False)
# ---- bếp
p = Phong('bep', 0); go_bo('bep', 0, 'BepLo'); p.ep('LoSuoi'); p.ep('KeThung'); p.giua('XienQuay')
# ---- lính gác, hội đồng
p = Phong('gac', 0); p.tuong('GiaKiem')
p = Phong('hd', 0); p.tham('ThamTuong_B'); p.tuong('GheCao')
# ---- nhà nguyện: bàn thờ thật thay bàn thờ làng
p = Phong('ng', 0); q = next(x for x in CU if x['group'] == 'ng' and x['asset'].endswith('BanTho')); uv = (q['y']/100, q['x']/100-L.DX); go_bo('ng', 0, 'BanTho'); p.ep('BanTho', uu=uv); p.tuong('HomThanh', uu=uv)
# ---- thư phòng
p = Phong('thu', 0); p.tuong('KeSach'); p.tuong('KeSach'); p.giua('BanViet', goc=0); p.giua('BanViet', goc=180)
# ---- phòng vua, hoàng hậu, các con, tắm
p = Phong('vua', 1); go_bo('vua', 1, 'Giuong'); p.ep('GiuongVua'); p.giua('ThamGau', cham=False); p.tham('ThamTuong_A'); p.tuong('RuongVang'); p.giua('BanCo')
p = Phong('hh', 1); go_bo('hh', 1, 'Giuong'); p.tuong('GiuongBa'); p.tuong('KhungDet'); p.tuong('BanGuong'); p.tham('ThamTuong_B'); p.giua('ThamGau', cham=False)
p = Phong('con', 1); p.giua('NoiEm'); p.giua('BanCo'); p.giua('ThamGau', cham=False)
p = Phong('tam', 1); p.giua('BonTam', goc=0) or (thieu.pop(), p.giua('BonTam'))
# ---- kho giáp, kho báu
p = Phong('giap', 2); p.ep('TuongKhien'); p.tuong('GiaKiem'); p.tuong('GiaKiem'); [p.tuong('GiaGiap') for _ in range(3)]
p = Phong('bau', 2); p.tuong('HomThanh'); [p.tuong('RuongVang') for _ in range(3)]; p.giua('RuongDo'); p.giua('RuongDo'); [p.giua('DongXu', cham=False) for _ in range(4)]
# ---- sum họp, chỉ huy, gác cung
p = Phong('sum', 3); p.tuong('GheCao'); p.tham('ThamTuong_A'); p.giua('BanCo'); p.giua('DanLia', cham=False); p.giua('ThamGau', cham=False)
p = Phong('chi', 3); p.giua('BanBanDo', goc=90); p.tuong('GiaGiap'); p.tuong('GiaKiem'); p.tham('ThamTuong_B')
p = Phong('cung', 4); p.tuong('TuongKhien'); p.tuong('GiaKiem')
# ---- vòng nến treo trần: giữa phòng, không trên lỗ sàn trên
for m, t, uv in (('an', 0, (-15, 13)), ('ng', 0, (15, 13)), ('sum', 3, (0, 7)), ('hh', 1, (15, 13))): ds.append(dat('SM_LauDai_VongNen', *uv, L.TANG[t], yaw=float(R.uniform(0, 45)), nhom=m, cham=False))
json.dump(ds, open(L.BT+'laudai/rieng.json', 'w', encoding='utf-8'), indent=1); json.dump([{k: v for k, v in q.items() if k not in ('P', 'tep')} for q in bo], open(os.path.dirname(os.path.abspath(__file__))+'/rieng_bo.json', 'w', encoding='utf-8'), indent=1)
import collections; print('RIENG', len(ds), dict(collections.Counter(q['asset'][10:] for q in ds)), 'thieu', len(thieu), thieu); print('NHUONG', [(q['asset'], q['group'], q['x'], q['y'], q['z'], q['yaw']) for q in bo])
