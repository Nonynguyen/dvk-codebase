# -*- coding: utf-8 -*-
"""Bố cục lâu đài: nguồn duy nhất của phòng, tường, cửa, thang, chỗ vỡ, đống đổ. Mét.
Hệ riêng: u về đông, v về bắc tính từ mặt trước, y cao từ sàn tầng 1. Sang đảo: X = v+DX, Y = u, Z = y+SAN.
  python bo_cuc.py        kiểm va đụng, lối đi
  python bo_cuc.py ghi    kiểm rồi ghi kit/reports/LAU_DAI/D01/bo_cuc.json"""
import os, sys, json, math
import numpy as np
_d = os.path.dirname(os.path.abspath(__file__)).replace('\\', '/'); DVK = _d
while DVK and not os.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
BT = DVK+'/models/moi-truong/bo-tri/'
DX, SAN, DAT = -1., 12.15, 12.0
H1 = 4.8; TANG = [0, 4.8, 9.6, 14.4, 19.2, 24.]; DAY_SAN = .3
NG, TR = 1.4, .8                       # dày tường ngoài, tường trong (tim tường nằm trên lưới)
dao = lambda u, v, y=0.: (v+DX, u, y+SAN)
# mã, tên, tầng dưới, tầng trên, [u0, v0, u1, v1]
PHONG = [('ngai', 'Phòng ngai vàng', 0, 2, -8, 0, 8, 28), ('an', 'Đại sảnh tiệc', 0, 0, -22, 8, -8, 18), ('bep', 'Nhà bếp và kho lương', 0, 0, -22, 18, -8, 28), ('gac', 'Phòng lính gác', 0, 0, -22, 0, -12, 8),
 ('hd', 'Phòng hội đồng', 0, 0, 12, 0, 22, 8), ('ng', 'Nhà nguyện riêng', 0, 0, 8, 8, 22, 18), ('thu', 'Thư phòng', 0, 0, 8, 18, 22, 28), ('tt', 'Tháp cầu thang chính', 0, 5, -12, 0, -8, 8), ('td', 'Cầu thang đông', 0, 2, 8, 0, 12, 8),
 ('ngam', 'Ban công trên cửa', 1, 1, -8, 0, 8, 4), ('hau', 'Phòng hầu cận', 1, 1, -22, 0, -12, 8), ('vua', 'Phòng ngủ nhà vua', 1, 1, -22, 8, -8, 18), ('canh', 'Phòng tháp canh', 1, 2, -22, 18, -8, 28),
 ('tam', 'Phòng tắm, nhà xí', 1, 1, 12, 0, 22, 8), ('hh', 'Phòng hoàng hậu', 1, 1, 8, 8, 22, 18), ('con', 'Phòng các con vua', 1, 1, 8, 18, 22, 28), ('giap', 'Kho giáp của vua', 2, 2, -22, 8, -8, 18), ('bau', 'Kho báu', 2, 2, 8, 8, 22, 28),
 ('sum', 'Phòng sum họp hoàng gia', 3, 3, -8, 0, 8, 14), ('chi', 'Phòng chỉ huy', 3, 3, -8, 14, 8, 28), ('cung', 'Gác cung thủ', 4, 4, -8, 0, 8, 28)]
R = {p[0]: p for p in PHONG}
# cửa: tầng, hướng tường (h chạy theo u, v chạy theo v), u, v tâm, rộng, cao
CUA = [(0, 'h', 0, 0, 3.6, 4.4), *[(t, 'v', u, 1.55, 1.6, 2.9) for t in (0, 1) for u in (-12, -8, 8, 12)], (0, 'v', -8, 13, 2., 3.2), (0, 'v', 8, 13, 2., 3.2), (0, 'h', -17, 8, 1.7, 2.9), (0, 'h', 17, 8, 1.7, 2.9), (0, 'h', -15, 18, 1.7, 2.9), (0, 'h', 15, 18, 1.7, 2.9),
 (1, 'h', -17, 8, 1.7, 2.9), (1, 'h', 17, 8, 1.7, 2.9), (1, 'h', -12, 18, 1.7, 2.9), (1, 'h', 15, 18, 1.7, 2.9), (2, 'h', 9.3, 8, 1.6, 2.9), (3, 'v', -8, 1.55, 1.6, 2.9), (3, 'h', 0, 14, 2., 3.), (4, 'v', -8, 1.55, 1.6, 2.9), (5, 'v', -8, 1.55, 1.6, 2.6)]
# thang hai vế: chiếu nghỉ tầng v 0.7..2.3 (cả hai làn), vế A lên bắc, chiếu nghỉ giữa v 5.8..7.6 cao +2, vế B về nam
THANG = dict(v0=2.3, v1=5.8, giua=2., nghi0=.7, nghi1=7.6)
LAN = dict(tt=((-11.6, -10.05), (-9.95, -8.4)), td=((8.4, 9.95), (10.05, 11.6)))      # làn A, làn B theo u
RIENG = dict(phong='vua', u0=-9.6, u1=-16.2, v0=8.45, v1=10.05, tang=1)            # thang gỗ riêng từ phòng vua lên kho giáp, chân ở u0
# chỗ tường thủng trên mặt tường: hướng, tọa độ tường, vị trí dọc tường, cao, bán kính. di: đi lọt được (chỉ ở sàn tầng 1)
VO = [*[('h', 0, u, y, r) for u, y, r in ((3.8, 22.3, 3.3), (-3.4, 17.2, 2.), (5.6, 13.2, 1.9), (-5.6, 9.8, 1.5), (15.8, 8.6, 2.9), (-17, 7.6, 2.2), (18.6, 2.9, 1.7), (-14.4, 3.1, 1.2), (-10.4, 21.6, 1.7), (-20.6, 2.4, 1.), (11.2, 12.6, 1.6))],
 ('v', -22, 13, 1.5, 3.1), ('v', -22, 13.6, 7.2, 3.), ('v', -22, 13.8, 12.6, 2.6), ('h', 28, -16, 7.4, 2.6), ('h', 28, 0, 13., 1.1)]
VO_DI = ('v', -22, 11.2, 14.8)         # đoạn tường tây thủng tới sàn, đi vào được
LO_SAN = [(3, 0, 25, 2.4), (4, 0, 24.8, 2.8), (5, 0, 24.6, 3.1)]      # sàn thủng ngay trên ngai
# phòng ngai
COT = [(u, v) for u in (-6.75, 6.75) for v in (3.6, 7.6, 11.6, 15.6)]; COT_GAY = (6.75, 11.6)
THEM = dict(v0=18.9, bac=.45, n=9, cao=.25, nua=6.2)                   # chín bậc: v0 + i*bac, rộng 2*nua
BE = THEM['n']*THEM['cao']; NGAI = (0., 26., BE)                       # chân ngai
THAM = (1.4, .9, 24.3); LOI = 1.5                                       # nửa rộng thảm, từ v tới v; nửa rộng lối trống
DONG = [(5.4, 11.6, 2.1, 34), (-5.6, 4.6, 1.5, 20), (-5.2, 17., 1.6, 22), (5.4, 16.6, 1.4, 16), (5.8, 3.2, 1.2, 12), (4.6, 20.6, 1.5, 16), (4.5, 25.4, 1.4, 18), (-4.5, 25.2, 1.4, 14)]
NGOAI = [(6.4, -4.2, 4.2, 74), (-6.6, -3.8, 3.4, 46), (-16, -4, 3.7, 46), (16, -4.2, 4.2, 64), (-25.5, 13, 3., 40), (25.5, 10, 2.4, 16), (25.5, 24, 3., 26), (-9, -11, 2.2, 14), (8, -13, 2.4, 16), (-4.5, -19, 1.5, 9), (5.5, -23, 1.7, 10), (-16, 31, 2.6, 24)]
HO = [(4.8, -9.5, 1.5), (-5.4, -12, 1.2), (11.5, -10, 1.7), (-12.5, -9.5, 1.3), (-4, -22, 1.1)]
CO = [(t, v, k) for t, ks in ((-1, ('rach', 'chay', 'lanh', 'chem', 'roi')), (1, ('chay', 'chem', 'roi', 'qua', 'rach'))) for v, k in zip((5.6, 9.6, 13.6, 17.4, 21.2), ks)]
CUA_SO_BUOC = 4.

def tuong():
    """Ô tường 1 m từ cạnh phòng -> {(tầng, hướng, k): [(a, b, ngoài?)]} các đoạn liền."""
    o = {}
    for t in range(6):
        dem = {}
        for p in PHONG:
            if not p[2] <= t <= p[3]: continue
            if p[0] == 'ngam': continue
            u0, v0, u1, v1 = p[4:]
            for u in range(u0, u1): [dem.__setitem__(('h', v, u), dem.get(('h', v, u), 0)+1) for v in (v0, v1)]
            for v in range(v0, v1): [dem.__setitem__(('v', u, v), dem.get(('v', u, v), 0)+1) for u in (u0, u1)]
        for (h, k, a), n in sorted(dem.items()):
            ngoai = n == 1; q = o.setdefault((t, h, k), [])
            if q and q[-1][1] == a and q[-1][2] == ngoai: q[-1][1] = a+1
            else: q.append([a, a+1, ngoai])
    return o
def dinh_nha(h, k, a):
    """Cao nhất của tường tại ô a trên mặt tường (h, k)."""
    return max([H1*(t+1) for (t, hh, kk), ds in tuong().items() if hh == h and kk == k for p, q, n in ds if p <= a < q] or [0])
def vo(h, k, a, y):
    """> 0: còn tường. Âm: đã thủng. a dọc tường."""
    d = np.full(np.broadcast(a, y).shape, 99.)
    for hh, kk, c, cy, r in VO:
        if hh == h and kk == k: d = np.minimum(d, np.hypot(a-c, y-cy)-r)
    return d
def cua_so():
    """Cửa sổ vòm tròn: (tầng, hướng, k, tâm dọc, chân, rộng, cao tới đỉnh vòm)."""
    o = []
    for (t, h, k), ds in tuong().items():
        for a, b, ng in ds:
            if not ng: continue
            for c in np.arange(math.ceil((a+1.2)/4)*4, b-1.1, 4.):
                if abs(c-a) < 1.2 or abs(b-c) < 1.2: continue
                if any(q[0] == t and q[1] == h and (q[3] if h == 'h' else q[2]) == k and abs((q[2] if h == 'h' else q[3])-c) < q[4]/2+1 for q in CUA): continue
                if h == 'h' and k == 28 and abs(c) < 8 and t < 3: continue      # chỗ của năm ô kính sau ngai
                if (h, k) == ('h', 0) and abs(c) < 8 and t == 0: continue
                if t == 5: continue
                o.append((t, h, k, float(c), TANG[t]+1.5, .7 if t < 2 else .9, TANG[t]+(3.1 if t < 2 else 3.4)))
    for c in (-5.2, -2.6, 0, 2.6, 5.2): o.append((0, 'h', 28, c, 4., 1.5, 12.6))
    return o
def phong_o(u, v, t): return next((p for p in PHONG if p[2] <= t <= p[3] and p[4] < u < p[6] and p[5] < v < p[7] and p[0] != 'ngam'), None)
def san(t):
    """Mặt sàn tầng t: danh sách hình chữ nhật (u0, v0, u1, v1), đã trừ lòng thang và khoảng thông."""
    o = []
    for p in PHONG:
        if p[2] == t and p[0] not in ('tt', 'td') and not (t and p[0] == 'ngai'): o.append((*p[4:], p[0]))
    if t:
        for m in ('tt', 'td'):
            if t <= R[m][3]:
                u0, v0, u1, v1 = R[m][4:]; o.append((u0, v0, u1, THANG['v0'], m))
                if t == R[m][3]: A = LAN[m][0]; o.append((u0, THANG['v0'], A[1]+.05, v1, m)) if m == 'td' else None
        if t == 5: o.append((-8, 0, 8, 28, 'thuong'))
    else: o += [(*R[m][4:], m) for m in ('tt', 'td')]
    return o
def xuong_thang(m, t):
    """Đường đi trong tháp thang từ tầng t lên t+1."""
    A, B = [sum(l)/2 for l in LAN[m]]; T = THANG; y = TANG[t]; s = .5*(T['nghi0']+T['v0'])
    return [(A, s, y), (A, T['v0']+.1, y), (A, T['v1']+.7, y+T['giua']), (B, T['v1']+.7, y+T['giua']), (B, T['v0']-.1, y+H1), (B, s, y+H1)]
def duong():
    """Đường đi thử: hết năm tầng, mọi phòng, sân thượng rồi quay ra. (tên, u, v, y, việc, nhìn)."""
    o = []; n = [0]
    def di(*ps, viec='', nhin=None, ten=None):
        for u, v, y in ps: n[0] += 1; o.append(('ld_%s' % (ten or '%03d' % n[0]), u, v, y, viec, nhin))
    def phong(m, u, v, t, nhin=None): di((u, v, TANG[t]), viec='ngam', ten=m, nhin=nhin or ((R[m][4]+R[m][6])/2, (R[m][5]+R[m][7])/2, TANG[t]+1.2))
    lui = lambda ps: di(*ps[::-1])
    di((0, -8, 0), (0, -1.2, 0)); phong('ngai', 0, 1.6, 0, (0, 26, 4.5)); di((0, 10, 0)); phong('canngai', 0, 17.6, 0, (0, 26, 4.3)); di((0, 22.6, BE*.95)); di((0, 17.5, 0), (0, 13, 0))
    w = [(-6, 13, 0), (-9.6, 13, 0)]; di(*w); phong('an', -10, 9.4, 0, (-17, 14, .8)); di((-15, 12.4, 0), (-19.5, 13, 0)); di((-23.6, 13, None), (-27, 13, 1.05), (-23.6, 13, .8), (-19.5, 13, 0), (-15, 14.6, 0)); di((-15, 16.6, 0), (-15, 19.4, 0)); phong('bep', -10, 20, 0, (-17, 25, .8)); di((-15, 19.4, 0), (-15, 16.6, 0), (-17, 13, 0), (-17, 9.4, 0), (-17, 6.8, 0)); phong('gac', -14, 6.6, 0, (-18.5, 2, .8)); di((-14, 1.55, 0), (-11, 1.55, 0), (-7, 1.55, 0), (0, 1.8, 0), (7, 1.55, 0), (11, 1.55, 0), (13.6, 1.55, 0)); phong('hd', 14, 6.4, 0, (18, 2.5, .8)); di((17, 6.6, 0), (17, 9.4, 0)); phong('ng', 10, 9.6, 0, (18, 13.5, 1.)); di((15, 12.6, 0), (15, 16.8, 0), (15, 19.4, 0)); phong('thu', 10, 20, 0, (18, 25, 1.)); di((15, 19.4, 0), (15, 16.8, 0), (12, 13, 0), (9.6, 13, 0), (6, 13.6, 0), (0, 13, 0), (0, 2, 0), (6.8, 1.55, 0))
    di(*xuong_thang('td', 0)); y = H1; di((13.4, 1.55, y)); phong('tam', 14, 6.4, 1); di((17, 6.6, y), (17, 9.4, y)); phong('hh', 10, 9.6, 1); di((15, 13.6, y), (15, 16.8, y), (15, 19.4, y)); phong('con', 10, 20, 1); di((15, 19.4, y), (15, 16.8, y), (17, 12, y), (17, 9.4, y), (17, 6.6, y), (13.6, 1.55, y), (11, 1.55, y))
    di(*xuong_thang('td', 1)); y = 2*H1; di((9.2, 1.7, y), (9.2, 6.6, y), (9.3, 9.6, y)); phong('bau', 10.5, 10, 2); di((9.3, 9.6, y), (9.2, 6.6, y), (9.2, 1.7, y)); lui(xuong_thang('td', 1)); y = H1; di((9, 1.55, y), (6.4, 1.7, y)); phong('ngam', 0, 2.4, 1, (0, 26, 5)); di((-6.4, 1.7, y), (-11, 1.55, y), (-13.4, 1.55, y)); phong('hau', -14, 6.4, 1); di((-17, 6.6, y), (-17, 9.4, y), (-17.4, 11.6, y)); phong('vua', -10, 16.4, 1, (-17, 12.5, y+1)); di((-12, 16.8, y), (-12, 19.4, y)); phong('canh', -10, 20.4, 1); di((-12, 19.4, y), (-12, 16.8, y), (-9.2, 11.6, y))
    r = RIENG; vm = (r['v0']+r['v1'])/2; di((-8.95, vm+.1, y), (r['u0']-.1, vm, y), (r['u1']-.3, vm, 2*H1), (r['u1']-1., vm+.6, 2*H1), (r['u1']-1., 12, 2*H1)); phong('giap', -10, 16.4, 2, (-17, 12.5, 2*H1+1)); di((r['u1']-1., 12, 2*H1), (r['u1']-1., vm+.5, 2*H1), (r['u1']-.3, vm, 2*H1), (r['u0']-.1, vm, y), (-8.95, vm+.1, y), (-9.2, 11.6, y), (-17.4, 11.6, y), (-17, 9.4, y), (-17, 6.6, y), (-13.6, 1.55, y), (-11, 1.55, y))
    di(*xuong_thang('tt', 1), *xuong_thang('tt', 2)); y = 3*H1; di((-6.6, 1.55, y)); phong('sum', -6.2, 2.4, 3); di((-2.6, 6, y), (-2.6, 12, y), (0, 13, y), (0, 15.2, y)); phong('chi', 5.6, 15.6, 3, (-3, 21, y+1)); di((0, 15.2, y), (0, 13, y), (-2.6, 12, y), (-2.6, 6, y), (-6.4, 1.7, y), (-9, 1.55, y)); di(*xuong_thang('tt', 3)); y = 4*H1; di((-6.6, 1.55, y)); phong('cung', -5, 14, 4, (2, 1, y+1.4)); di((-6.4, 1.7, y), (-9, 1.55, y)); di(*xuong_thang('tt', 4)); y = 5*H1; di((-6.4, 1.55, y)); phong('thuong', -3, 5, 5, (-10, -40, 10)); di((-5.4, 14, y)); phong('thuong_bac', -5, 20, 5, (0, 24.6, y-4)); di((-5.4, 14, y), (-6.4, 1.7, y), (-9, 1.55, y))
    for t in (4, 3, 2, 1, 0): lui(xuong_thang('tt', t))
    di((-6.8, 1.55, 0), (0, 1.8, 0), (0, -1.2, 0), (0, -8, None)); return o
def kiem():
    loi = []; can = lambda ok, *a: ok or loi.append(' '.join(map(str, a)))
    C = json.load(open(BT+'placements_castle.json', encoding='utf-8')); bo = [p for p in C if p.get('group') in ('court_block', 'keep')]
    trong = [p for p in C if p.get('group') not in ('court_block', 'keep', 'ivy') and -24.2 < p['y']/100 < 24.2 and DX-2.2 < p['x']/100 < DX+30.2]
    can(len(bo) == 20, 'vật phải gỡ', len(bo)); can(not trong, 'vật cũ nằm trong nền', [(p['asset'], p['x'], p['y']) for p in trong])
    # lối giữa thảm trống
    can(all(abs(u)-r*.62 > LOI-.7 for u, v, r, n in DONG), 'đống đổ lấn thảm')
    for a in CUA:
        co = [q for q in tuong().get((a[0], a[1], a[3] if a[1] == 'h' else a[2]), []) if q[0] <= (a[2] if a[1] == 'h' else a[3])-a[4]/2 and (a[2] if a[1] == 'h' else a[3])+a[4]/2 <= q[1]]; can(co, 'cửa không nằm trên tường', a)
    T = THANG; doc = [math.degrees(math.atan(h/(T['v1']-T['v0']))) for h in (T['giua'], H1-T['giua'])]; doc.append(math.degrees(math.atan(H1/abs(RIENG['u1']-RIENG['u0'])))); can(max(doc) < 40, 'thang dốc', doc)
    D = duong(); dai = sum(math.dist(a[1:3], b[1:3]) for a, b in zip(D, D[1:]))
    return dict(phong=len(PHONG)-2, cua=len(CUA), cua_so=len(cua_so()), go=len(bo), thang_do=[round(x, 1) for x in doc], moc_di=len(D), dai_di_m=round(dai), loi=loi)
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); k = kiem(); print(k)
    if 'ghi' in sys.argv: o = DVK+'/kit/reports/LAU_DAI/D01'; os.makedirs(o, exist_ok=True); json.dump(k, open(o+'/bo_cuc.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    sys.exit(1 if k['loi'] else 0)
