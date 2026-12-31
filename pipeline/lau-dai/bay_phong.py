# -*- coding: utf-8 -*-
"""D05: xếp nội thất 17 phòng, xác lính trong nhà -> bo-tri/laudai/phong.json, xac_nha.json. <python có numpy> bay_phong.py
Đồ quay mặt +X của lưới ra giữa phòng. Vật có va chạm phải cách tuyến đi thử (bo_cuc.duong) và cửa ít nhất 55 cm; hết chỗ thì in ra."""
import os, sys, math, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import bo_cuc as L
sys.path.insert(0, L.DVK+'/models/moi-truong/script'); from d00_lib import dat, np; import d11_anh_sang_ue as D11
HOP = json.load(open(os.path.dirname(os.path.abspath(__file__))+'/hop_do.json')); HOP = {k: [a[0], -a[4], a[2], a[3], -a[1], a[5]] for k, a in HOP.items()}; R = np.random.default_rng(1027); ds, xac, thieu = [], [], []
hop = lambda n: HOP.get('SM_LangDo_'+n) or HOP.get('SM_Lang_'+n)
A = ['BatGo', 'CocThiec', 'Chai', 'DiaBanh', 'BatGo', 'CocThiec']      # đồ bày bàn
def ban(n, *do, y=.78, ghe=None):
    r = [(n, 0, 0, 0, 0, True)]; w = hop(n); dai = w[4]-.25
    # xếp theo bề ngang thật của từng món; hết mặt bàn thì bỏ bớt
    rong = lambda d: 1.05*2*max(math.hypot(x, z) for x in (hop(d)[0], hop(d)[3]) for z in (hop(d)[1], hop(d)[4])) if max(hop(d)[3]-hop(d)[0], hop(d)[4]-hop(d)[1]) < .4 else hop(d)[4]-hop(d)[1]+.04
    do = list(do)
    while do and sum(map(rong, do)) > 2*dai+.2: do.pop()
    du = (2*dai+.2-sum(map(rong, do)))/max(1, len(do)); p = -dai-.1
    for d in do: b = rong(d)+du; h = hop(d); tron = rong(d) > h[4]-h[1]+.05; r.append((d, 0 if not tron else R.uniform(-.06, .06), p+b/2-(0 if tron else (h[1]+h[4])/2), y, float(R.uniform(0, 360)) if tron else 0, False)); p += b
    if ghe == 'dai': r += [('GheDai', s*.72, 0, 0, 0, True) for s in (-1, 1)]
    if ghe: r += [(ghe, .85, dv, 0, 180+float(R.uniform(-25, 25)), True) for dv in ((-.5, .5) if dai > .8 else (0,)) if ghe != 'dai']
    return r
N1 = lambda n, cham=True: [(n, 0, 0, 0, 0, cham)]
def lo(): return [('KhungCui', 0, 0, 0, 0, True), ('DongCui', .15, 1.15, 0, 90, True)]
# phòng: (sát tường, giữa phòng)
DO = dict(
 an=([lo(), N1('GiaVuKhi'), N1('GiaHang'), N1('ThungRuou'), N1('ThungRuou'), N1('ThungRuouVo'), N1('TuDo'), N1('GiaNen'), N1('GiaNen'), N1('Quay')], [ban('Ban', *A, ghe='dai'), ban('Ban', *A[2:], ghe='dai'), ban('Ban', *A[:3], ghe='dai'), N1('BanVo'), N1('BinhVo', False), N1('DiaBanh', False)]),
 bep=([N1('BepLo'), lo(), N1('GiaHang'), N1('GiaHang'), N1('ThungGo'), N1('ThungGoVo'), N1('BaoTai'), N1('BaoTai'), N1('ChumNuoc'), N1('ChumNuoc'), N1('ThungRuou'), N1('MangNhao')], [ban('Ban', 'BatGo', 'BinhGom', 'CoiGia', 'DiaBanh'), N1('NoiTreo'), N1('BaoRach', False), N1('XengBanh', False), N1('DongBao')]),
 gac=([N1('GiaVuKhi'), N1('Giuong'), N1('RuongSat'), N1('ThungGo'), N1('GiaNen')], [ban('BanTron', 'CocThiec', 'TuVa', y=.76, ghe='GheDau'), N1('CumTen', False)]),
 hd=([N1('GiaNen'), N1('GiaNen'), N1('TuDo'), N1('GiaHang')], [ban('Ban', 'BanDo', 'SoBut', 'CocThiec', 'CumNen', ghe='GheLungCao'), N1('GheLungCao')]),
 ng=([ban('BanTho', 'CumNen', 'CumNen', y=1.02), N1('GiaNen'), N1('GiaNen'), N1('RuongSat')], [N1('GheNguyen'), N1('GheNguyen'), N1('GheNguyen'), N1('GheNguyen'), N1('GheNguyen')]),
 thu=([N1('GiaHang'), N1('GiaHang'), N1('GiaHang'), N1('GiaHang'), N1('TuDo'), lo(), N1('GiaNen')], [ban('Ban', 'SoBut', 'CumNen', 'BanDo', ghe='GheLungCao'), N1('SoChay', False), N1('SoChay', False), N1('SoBut', False), N1('DongBao')]),
 hau=([N1('Giuong'), N1('Giuong'), N1('RuongSat'), N1('Chau'), N1('TuDo')], [N1('GheDau'), N1('ChanVai', False)]),
 vua=([N1('Giuong'), lo(), N1('RuongSat'), N1('TuDo'), N1('GiaNen'), N1('Giap', False)], [ban('BanTron', 'CocThiec', 'Chai', y=.76, ghe='GheLungCao'), N1('ChanVai', False)]),
 canh=([N1('GiaVuKhi'), N1('GiaVuKhi'), N1('CumTen', False), N1('ThungGo'), N1('GheDai')], [N1('BoTen', False), N1('BoTen', False), N1('KhienVo', False)]),
 tam=([N1('Chau'), N1('ChumNuoc'), N1('MangNuoc'), N1('GiaPhoi')], [N1('GheDau'), N1('XoGieng', False)]),
 hh=([N1('Giuong'), N1('TuDo'), N1('RuongSat'), lo(), N1('GiaNen'), N1('KienVai')], [ban('BanTron', 'BinhGom', 'CanDong', y=.76, ghe='GheDau'), N1('ChanVai', False), N1('GioMay')]),
 con=([N1('Giuong'), N1('Giuong'), N1('Giuong'), N1('RuongSat'), N1('TuDo'), N1('GiaNen')], [ban('BanTron', 'BatGo', y=.76, ghe='GheDau'), N1('TuVa', False), N1('GioMay'), N1('ChanVai', False)]),
 giap=([N1('GiaVuKhi'), N1('GiaVuKhi'), N1('GiaVuKhi'), N1('RuongSat'), N1('GiaHang'), N1('Giap', False), N1('Giap', False)], [N1('Khien', False), N1('MuSat', False), N1('PhoiKiem', False), N1('DaMai'), N1('KhienVo', False)]),
 bau=([N1('RuongSat')]*5+[N1('GiaHang'), N1('GiaHang'), N1('CanDong', False)], [ban('Ban', 'CanDong', 'CumNen', 'BinhGom', ghe='GheDau'), N1('RuongSat'), N1('ThungGo'), N1('ThungGoVo'), N1('TuVa', False), N1('TuVa', False), N1('KienVai')]),
 sum=([lo(), N1('GiaNen'), N1('GiaNen'), N1('TuDo'), N1('GheLungCao'), N1('GheLungCao')], [ban('BanTron', 'CocThiec', 'Chai', 'BatGo', y=.76, ghe='GheLungCao'), N1('ChanVai', False), N1('GheDai')]),
 chi=([N1('GiaVuKhi'), N1('GiaHang'), N1('RuongSat'), N1('GiaNen'), N1('GiaNen')], [ban('Ban', 'BanDo', 'SoBut', 'CocThiec', ghe='GheLungCao'), ban('Ban', 'BanDo', 'CumNen'), N1('BoTen', False)]),
 cung=([N1('GiaVuKhi'), N1('GiaVuKhi'), N1('ThungGo'), N1('ThungGo'), N1('CumTen', False), N1('CumTen', False), N1('GheDai')], [N1('BoTen', False), N1('BoTen', False), N1('BoTen', False), N1('GheDai'), N1('Khien', False)]))
D = L.duong(); TUYEN = {t: [] for t in range(6)}
for a, b in zip(D, D[1:]):
    ya, yb = (0 if q[3] is None else q[3] for q in (a, b)); t = int(np.argmin([abs(y-min(ya, yb)) for y in L.TANG[:6]])); TUYEN[t].append((np.array(a[1:3]), np.array(b[1:3])))
def xa_tuyen(p, t):
    m = 9.
    for a, b in TUYEN[t]: d = b-a; k = np.clip((p-a)@d/max(1e-9, d@d), 0, 1); m = min(m, float(np.linalg.norm(p-a-k*d)))
    return m
def goc(ns, u, v, yaw):
    """các điểm viền của nhóm vật"""
    P, V = [], []; c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); q = lambda x, y: (u+x*s+y*c, v+x*c-y*s)
    for n, dx, dy, y, yw, ch in ns:
        if y > .1: continue
        h = hop(n); c2, s2 = math.cos(math.radians(yw)), math.sin(math.radians(yw)); (P if ch else V).extend(q(dx+a*c2-b*s2, dy+a*s2+b*c2) for a in np.linspace(h[0], h[3], 4) for b in np.linspace(h[1], h[4], 5))
    return np.array(P+V), len(P)
def them(ns, u, v, yaw, t, m):
    c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw))
    for n, dx, dy, y, yw, ch in ns: ds.append(dat('SM_LangDo_'+n, u+dx*s+dy*c, v+dx*c-dy*s, L.TANG[t]+y, yaw=yaw+yw, nhom=m, cham=ch))
def dat_phong(m, t, tuong, giua):
    R_ = L.R[m]; TU = L.tuong(); day = [.74 if any(ng and a < c1 and b > c0 for a, b, ng in TU.get((t, h, k), [])) else .46 for h, k, c0, c1 in (('v', R_[4], R_[5], R_[7]), ('h', R_[5], R_[4], R_[6]), ('v', R_[6], R_[5], R_[7]), ('h', R_[7], R_[4], R_[6]))]; u0, v0, u1, v1 = R_[4]+day[0], R_[5]+day[1], R_[6]-day[2], R_[7]-day[3]; da = [(np.array((a-.36, b-.36)), np.array((a+.36, b+.36))) for a, b, *_ in D11.LUA_.get(m, ())] if t == L.R[m][2] else []; tho = []; cua = [(c[2], c[3]) for c in L.CUA if c[0] == t]
    vt = [(a, b, r) for tt, a, b, r in L.LO_SAN if tt == t]
    if m == 'giap': r = L.RIENG; cam = (r['u1']-.8, r['v0']-.4, r['u0']+.6, r['v1']+.7)
    elif m == 'vua': r = L.RIENG; cam = (r['u1']-.4, r['v0']-.4, r['u0']+.9, r['v1']+.5)
    else: cam = None
    def duoc(P, k, le=.5):
        if P[:, 0].min() < u0-.02 or P[:, 0].max() > u1+.02 or P[:, 1].min() < v0-.02 or P[:, 1].max() > v1+.02: return False
        if cam and any(cam[0] < p[0] < cam[2] and cam[1] < p[1] < cam[3] for p in P): return False
        if any(math.hypot(p[0]-a, p[1]-b) < r+.8 for p in P for a, b, r in vt): return False
        if k and (any(xa_tuyen(p, t) < le for p in P[:k]) or any(math.hypot(p[0]-a, p[1]-b) < 1.35 for p in P[:k] for a, b in cua)): return False
        lo_, hi = P.min(0), P.max(0); return not any((lo_ < h2+.06).all() and (hi > l2-.06).all() for l2, h2 in da)
    def ghi(ns, u, v, yaw, P):
        if ns[0][0] == 'BanTho' and m == 'ng': tho.append((u, v))
        da.append((P.min(0), P.max(0))); them(ns, u, v, yaw, t, m)
    for ns in sorted(tuong, key=lambda q: -hop(q[0][0])[4]):
        for _ in range(500):
            w = int(R.integers(4)); xm = -hop(ns[0][0])[0]+.02; yaw = (0, 90, 180, 270)[w]; u, v = [(R.uniform(u0, u1), v0+xm), (u0+xm, R.uniform(v0, v1)), (R.uniform(u0, u1), v1-xm), (u1-xm, R.uniform(v0, v1))][w]; P, k = goc(ns, u, v, yaw)
            if duoc(P, k): ghi(ns, u, v, yaw, P); break
        else: thieu.append((m, ns[0][0]))
    for ns in giua:
        for i in range(700):
            u, v, yaw = R.uniform(u0, u1), R.uniform(v0, v1), float(R.uniform(-9, 9)+90*R.integers(4)); yaw = 90*round(math.degrees(math.atan2(tho[0][0]-u, tho[0][1]-v))/90)+float(R.uniform(-6, 6)) if tho and ns[0][0] in ('GheNguyen', 'GheDai') else yaw; P, k = goc(ns, u, v, yaw)
            if duoc(P, k, .5 if i < 400 else .46): ghi(ns, u, v, yaw, P); break
        else: thieu.append((m, ns[0][0]))
    return da, duoc
# đồ thêm cho phòng rộng: xếp như trên; rồi vụn vỡ, vũ khí rơi không va chạm
THEM = dict(bau=(['RuongSat']*4+['GiaHang', 'TuDo', 'ThungGo', 'GiaVuKhi'], ['DongBao', 'KienVai', 'ThungRuouVo', 'RuongSat', 'BanVo', 'GioMay', 'ThungGoVo']), cung=(['GiaVuKhi', 'GiaVuKhi', 'GiaHang', 'ThungGo', 'ChumNuoc', 'GheDai', 'Giuong', 'Giuong'], ['BanVo', 'CumTen', 'ThungGoVo', 'KienVai', 'GheDai', 'BanTron']), canh=(['GiaHang', 'ChumNuoc', 'GiaVuKhi', 'Giuong'], ['BanVo', 'ThungGoVo', 'GheDai']), tam=(['TuDo', 'GheDai', 'ThungGo', 'ChumNuoc'], ['Chau', 'GioMay']), vua=(['GheLungCao', 'GiaHang', 'BanTho', 'GiaNen'], ['GheLungCao', 'BanVo', 'BeLo']), hh=(['TuDo', 'GiaPhoi', 'GheNguyen'], ['Chau', 'GheLungCao', 'KienVai']), sum=(['GiaHang', 'TuDo', 'GheNguyen', 'RuongSat', 'GiaNen'], ['BanVo', 'GheNguyen', 'ThungRuouVo', 'BanTron']), con=(['GiaHang', 'GheNguyen', 'GiaPhoi'], ['GheDai', 'BaoTai', 'ThungGoVo']), ng=(['GheDai', 'GiaNen', 'TuDo'], ['GheDai', 'BanVo']), hau=(['GiaPhoi', 'GheDai', 'ThungGo'], ['GioMay']), thu=(['GiaHang', 'TuDo', 'RuongSat'], ['BanVo', 'SoChay']), chi=(['GiaVuKhi', 'TuDo', 'GheDai'], ['BanVo', 'ThungGoVo', 'GheLungCao']), giap=(['ThungGo', 'GheDai'], ['BeLo', 'ThungGoVo']), bep=(['ThungRuou', 'GiaHang'], ['ThungRuouVo', 'GioCa']))
def rai_vun(m, t, da):
    R_ = L.R[m]; S_ = (R_[6]-R_[4])*(R_[7]-R_[5]); vt = [(a, b, r) for tt, a, b, r in L.LO_SAN if tt == t]
    for n, k in (('Vun', 14), ('VaiVun', 60), ('Kiem', 95), ('Giao', 130), ('GiaoGay', 110), ('Ten', 75), ('Riu', 150), ('Seax', 150)):
        for _ in range(max(n == 'Vun', int(S_/k+R.random()))):
            u, v = R.uniform(R_[4]+1.7, R_[6]-1.7), R.uniform(R_[5]+1.7, R_[7]-1.7)
            x = dict(Vun=.35, VaiVun=.3, Giao=1., GiaoGay=.7).get(n, .5)
            if not any(math.hypot(u-a, v-b) < r+1.4 for a, b, r in vt) and not any(l2[0]-x < u < h2[0]+x and l2[1]-x < v < h2[1]+x for l2, h2 in da): da.append((np.array((u-x*.6, v-x*.6)), np.array((u+x*.6, v+x*.6)))); ds.append(dat('SM_LauDai_'+n, u, v, L.TANG[t]+.004, yaw=float(R.uniform(0, 360)), nhom=m, cham=False))
XAC = 'ABCDEGHIKMNO'; KET = {}
def nguoi(u, v, y, i=None, yaw=None, nhom='xac'): n = XAC[int(R.integers(len(XAC)))] if i is None else i; xac.append(dat('SM_Xac_'+n, u, v, y, yaw=float(R.uniform(0, 360)) if yaw is None else yaw, nhom=nhom, cham=False))
for m, (a, b) in DO.items():
    t = L.R[m][2]; q = THEM.get(m, ([], [])); KET[m] = dat_phong(m, t, a+[N1(x) for x in q[0]], b+[N1(x, x != 'SoChay') for x in q[1]]); rai_vun(m, t, KET[m][0])
    if m == 'canh': dat_phong('canh', 2, a[:3]+a[4:], b[:2])
# chậu than đứng trên sàn hay bậc; ngọn lửa cao hơn chân 1,2 m
T_ = L.THEM; san = lambda u, v: (0 if v < T_['v0'] else min(T_['n'], int((v-T_['v0'])/T_['bac'])+1))*T_['cao'] if abs(u) <= T_['nua'] and v >= T_['v0'] else 0.
D11.LUA_['ngai'] = [(u, v, san(u, v)+1.2, cd, r) for u, v, y, cd, r in D11.LUA_['ngai']]
for m, q in D11.LUA_.items():
    for u, v, y, cd, r in q: ds.append(dat('SM_LangDo_ChauThan', u, v, L.TANG[L.R[m][2]]+(san(u, v) if m == 'ngai' else 0), yaw=0, nhom='den', cham=xa_tuyen(np.array((u, v)), L.R[m][2]) > .75))
# mười lính gác chết dọc thảm, hai người trên bệ
for i, (u, v) in enumerate(((-2.5, 3.4), (2.7, 6.4), (-3.2, 7.2), (2.4, 9.6), (-2.6, 10.9), (3.4, 13.2), (-2.4, 13.7), (-3.4, 16.3), (2.5, 16.9), (2.6, 14.9))): nguoi(u, v, 0, 'AGMKNEBHAN'[i], nhom='xac_ngai')
nguoi(-3.3, 25.2, L.BE, 'K', nhom='xac_ngai'); nguoi(3.1, 24.0, L.BE, 'M', nhom='xac_ngai')
for u, yaw, n in ((-7.22, 90, 'F'), (7.22, 270, 'L')): nguoi(u, 13.2 if u < 0 else 5.4, 0, n, yaw=0 if u < 0 else 180, nhom='xac_ngai')      # ngồi gục tựa tường: lưng ở gốc, chân theo +u
for m, n in dict(an=5, bep=1, gac=2, hd=1, ng=2, thu=1, hau=1, vua=1, canh=2, hh=1, giap=2, bau=1, sum=1, chi=2, cung=3).items():
    R_, (da, duoc) = L.R[m], KET[m]
    for _ in range(n):
        for i in range(400):
            u, v, g = R.uniform(R_[4]+1.8, R_[6]-1.8), R.uniform(R_[5]+1.8, R_[7]-1.8), float(R.uniform(0, 360)); c, s = math.cos(math.radians(g)), math.sin(math.radians(g)); P = np.array([(u+a*c-b*s*0+b*s, v-a*s+b*c) for a in (-1, 0, 1) for b in (-.55, .55)])
            if duoc(P, 0) and min(xa_tuyen(p, R_[2]) for p in P) > .12: da.append((P.min(0), P.max(0))); nguoi(u, v, L.TANG[R_[2]], yaw=g, nhom='xac_'+m); break
        else: thieu.append((m, 'xac'))
for n, q in (('phong', ds), ('xac_nha', xac)): json.dump(q, open(L.BT+'laudai/%s.json' % n, 'w', encoding='utf-8'), indent=1)
print('PHONG', len(ds), 'XAC', len(xac), 'thieu', len(thieu), thieu)
print('DEN', D11.ghi_den(L))
