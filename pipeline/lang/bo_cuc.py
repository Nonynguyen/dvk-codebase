# -*- coding: utf-8 -*-
"""Bố cục làng: nguồn duy nhất của vị trí nhà, phố, đường bến, cầu tàu, điểm ngắm. Mét; X bắc, Y đông, gốc ở tâm thành.
python bo_cuc.py          kiểm va đụng, in bảng
python bo_cuc.py ghi      kiểm rồi ghi kit/reference/route_lang.csv và kit/reports/LANG/L01/bo_cuc.json"""
import sys, os, json, math, csv
import numpy as np
_d = os.path.dirname(os.path.abspath(__file__)).replace('\\', '/'); DVK = _d
while DVK and not os.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
BT = DVK+'/models/moi-truong/bo-tri/'
# mã, tên, góc phương vị (độ, từ bắc sang đông), bán kính, rộng theo phố, sâu, số tầng, cao trước khi cháy, khu, vào được
NHA = [('hiephoi', 'Hiệp hội thương nhân', 17, 88.5, 18, 12, 3, 16.5, 'hoi', 2), ('nguyen', 'Nhà nguyện', -1, 85, 9, 14, 1, 13, 'hoi', 1), ('loren', 'Lò rèn', 21, 68.5, 12, 9, 1, 9, 'hoi', 1),
 ('quanruou', 'Quán rượu Mỏ Neo Gãy', 101.5, 90, 14, 10, 3, 12, 'pho', 2), ('kho', 'Kho hàng', 89.5, 89.5, 16, 10, 2, 9, 'pho', 1), ('nha1', 'Nhà dân 1', 79, 88.5, 8, 7, 2, 7, 'pho', 0), ('nha2', 'Nhà dân 2', 70.5, 88.5, 8, 7, 1, 5, 'pho', 0),
 ('quanan', 'Quán ăn, nhà trọ', 118, 70.5, 13, 9, 2, 9.5, 'pho', 2), ('lobanh', 'Lò bánh', 106, 70.5, 9, 8, 2, 8, 'pho', 0), ('duoc', 'Tiệm thảo dược', 96.5, 70.5, 8, 8, 2, 8.5, 'pho', 0), ('nha3', 'Nhà dân 3', 87, 70.5, 8, 7, 2, 7, 'pho', 0),
 ('nha4', 'Nhà dân 4', 77.5, 70.5, 8, 7, 1, 5, 'pho', 0), ('chuong', 'Chuồng ngựa', 65.5, 70.5, 12, 7, 1, 5, 'pho', 1), ('gaccong', 'Nhà gác cổng', 131.5, 70, 8, 7, 2, 7, 'pho', 0), ('thapcanh', 'Tháp canh gỗ', 48, 87, 5, 5, 3, 11, 'pho', 2)]
PHO = [(-70, 28), (-64, 45), (-45, 66.5), (-25, 76), (0, 80), (27, 75.3), (52, 60.5), (68.5, 38), (75, 20), (74.5, 4)]      # V01..V10
CHO = (-44, 67, 9.5); GIENG = (-40, 83); LOI_GIENG = [(-46, 70), (-43, 77), (-40.5, 81.5)]
P14 = (-70, 28); GOC_BIEN = 75; RONG_PHO = 5; RONG_BEN = 4
CAU_TAU = dict(lui=6, dai=26, rong=3.2, san=1.2)      # bắt đầu 6 m trong bờ, vươn 26 m, mặt cầu cao 1,2 m trên biển
# điểm ngắm: x dọc mặt nhà, z ra phía phố tính từ tâm nhà, cao sàn, nhìn tới (bắc, đông, cao)
NGAM = dict(quanan=(0, 4, 3.1, (-46, 72, 9.5)), quanruou=(-1.5, 5.6, 3.2, (-44, 66, 9.5)), hiephoi=(-4, 3.8, 3.4, (40, 8, 13)), thapcanh=(0, 1.2, 8.4, (0, 78, 9)))
_u = np.array([math.cos(math.radians(GOC_BIEN)), math.sin(math.radians(GOC_BIEN))])

_z = np.load(BT+'heightfield_50cm.npz'); _H = _z['z_cm']/100.
def cao(x, y):
    fx, fy = (np.asarray(x, float)+300)*2, (np.asarray(y, float)+300)*2; i, j = np.floor(fx).astype(int), np.floor(fy).astype(int); a, b = fx-i, fy-j
    return (_H[j, i]*(1-a)+_H[j, i+1]*a)*(1-b)+(_H[j+1, i]*(1-a)+_H[j+1, i+1]*a)*b
def nha(ma):
    m = next(n for n in NHA if n[0] == ma); a = math.radians(m[2]); e = np.array([math.cos(a), math.sin(a)]); trong = m[3] < 80
    # t: dọc mặt nhà; f: hướng mặt tiền (về phía phố); vòng trong quay ra, vòng ngoài quay vào
    return dict(ma=m[0], ten=m[1], tam=m[3]*e, t=np.array([-e[1], e[0]]), f=e if trong else -e, w=m[4], d=m[5], tang=m[6], cao=m[7], khu=m[8], vao=m[9], az=m[2], r=m[3], trong=trong)
def luoi_nha(b, n=21): return np.array([b['tam']+b['t']*p+b['f']*q for p in np.linspace(-b['w']/2, b['w']/2, n) for q in np.linspace(-b['d']/2, b['d']/2, n)])
def cach(P, b): D = np.atleast_2d(P)-b['tam']; return np.hypot(np.maximum(abs(D@b['t'])-b['w']/2, 0), np.maximum(abs(D@b['f'])-b['d']/2, 0))
def min_(P, n=12):
    P = np.array(P, float); Q = np.vstack([2*P[0]-P[1], P, 2*P[-1]-P[-2]]); o = []
    for i in range(1, len(Q)-2):
        for t in np.arange(n)/n: o.append(.5*(2*Q[i]+(Q[i+1]-Q[i-1])*t+(2*Q[i-1]-5*Q[i]+4*Q[i+1]-Q[i+2])*t*t+(3*Q[i]-Q[i-1]-3*Q[i+1]+Q[i+2])*t**3))
    return np.array(o+[P[-1]])
def ben():
    """Trục đường bến từ P14 ra biển: (điểm nối phố, mép nước, gốc cầu, đầu cầu)."""
    s = np.arange(40, 260, .5); p = np.array(P14)+s[:, None]*_u; k = int(np.argmax(cao(p[:, 0], p[:, 1]) < .3)); bo = p[k]
    return np.array(P14)+66*_u, bo, bo-CAU_TAU['lui']*_u, bo+CAU_TAU['dai']*_u
def ngam(ma):
    x, z, y, nh = NGAM[ma]; b = nha(ma); s = 1 if b['trong'] else -1; g = luoi_nha(b); san = float(cao(g[:, 0], g[:, 1]).max())+.15
    p = b['tam']+b['f']*z+b['t']*x; return (*p, san+y), nh
def doc(n): return json.load(open(BT+'placements_%s.json' % n, encoding='utf-8'))
def xy(ds): return np.array([(p['x']/100, p['y']/100) for p in ds])

def kiem():
    isl = doc('island'); cay = xy([p for p in isl if 'Tree' in p['asset']]); vk = xy(doc('weapons')); th = xy(doc('castle')); co = xy(doc('grass'))
    R = np.array([(float(r['ue_x_cm'])/100, float(r['ue_y_cm'])/100) for r in csv.DictReader(open(DVK+'/kit/reference/route.csv', encoding='utf-8-sig'))]); tuyen = np.vstack([np.linspace(R[i], R[i+1], 60) for i in range(17)])
    V = min_(PHO); loi, bang, bo = [], [], np.zeros(len(co), bool)
    def can(ok, *a):
        if not ok: loi.append(' '.join(str(x) for x in a))
    B = [nha(n[0]) for n in NHA]
    for b in B:
        g = luoi_nha(b); z = cao(g[:, 0], g[:, 1]); d = g-np.array(P14); s = d@_u; q = abs(d@np.array([-_u[1], _u[0]])); khe = float(np.where(s > 0, q-(7+.045*s), 99).min()); bo |= cach(co, b) < 1
        r = dict(ma=b['ma'], ten=b['ten'], khu=b['khu'], x_cm=round(b['tam'][0]*100), y_cm=round(b['tam'][1]*100), san_cm=round(float(z.max())*100+15), chenh_dat=round(float(np.ptp(z)), 2), rong=b['w'], sau=b['d'], tang=b['tang'], cao=b['cao'], vao=b['vao'],
                 cay=round(float(cach(cay, b).min()), 1), vu_khi=round(float(cach(vk, b).min()), 1), tuyen_cu=round(float(cach(tuyen, b).min()), 1), thanh=round(float(cach(th, b).min()), 1), khe_bien=round(khe, 1), pho=round(float(cach(V, b).min()), 1)); bang.append(r)
        can(r['chenh_dat'] <= .8, b['ma'], 'đất chênh', r['chenh_dat']); can(r['cay'] >= 1.5, b['ma'], 'sát cây', r['cay']); can(r['tuyen_cu'] >= 10, b['ma'], 'gần tuyến cũ', r['tuyen_cu']); can(khe >= 0, b['ma'], 'che khe nhìn biển', khe); can(r['pho'] >= RONG_PHO/2, b['ma'], 'lấn phố', r['pho'])
    kc = [(float(cach(luoi_nha(a), b).min()), a['ma'], b['ma']) for i, a in enumerate(B) for b in B[i+1:]]; can(min(kc)[0] >= 1.6, 'hai nhà sát nhau', min(kc))
    zz = cao(V[:, 0], V[:, 1]); ds = np.linalg.norm(np.diff(V, axis=0), axis=1); doc_ = float(np.degrees(np.arctan(abs(np.diff(zz))/ds)).max())
    noi, bo_, goc, dau = ben(); L = np.linspace(noi, goc, 120); zl = cao(L[:, 0], L[:, 1]); dl = float(np.degrees(np.arctan(abs(np.diff(zl))/np.linalg.norm(np.diff(L, axis=0), axis=1))).max()); cb = float(np.linalg.norm(cay[:, None]-L[None], axis=2).min())
    can(doc_ <= 15, 'phố dốc', doc_); can(dl <= 25, 'đường bến dốc', dl); can(cb >= RONG_BEN/2, 'cây chắn đường bến', cb); can(cach(np.array([GIENG]), nha('quanruou'))[0] > 3, 'giếng sát quán rượu')
    bo |= np.sqrt(((co[:, None]-V[None, ::2])**2).sum(-1)).min(1) < RONG_PHO/2+1; bo |= np.hypot(co[:, 0]-CHO[0], co[:, 1]-CHO[1]) < CHO[2]
    C = np.linspace(goc, dau, 14)
    kq = dict(nha=bang, pho_dai_m=round(float(ds.sum()), 1), pho_doc_do=round(doc_, 1), ben_dai_m=round(float(np.linalg.norm(goc-noi)), 1), ben_doc_do=round(dl, 1), cay_gan_ben_m=round(cb, 1), co_bo=int(bo.sum()), co_tong=len(co), hai_nha_gan_nhat=[round(min(kc)[0], 1), *min(kc)[1:]],
              ngam={k: dict(vt_cm=[round(v*100) for v in ngam(k)[0]], nhin_cm=[round(v*100) for v in ngam(k)[1]]) for k in NGAM}, cau_tau=dict(goc_cm=[round(v*100) for v in goc], dau_cm=[round(v*100) for v in dau], mep_nuoc_cm=[round(v*100) for v in bo_], day_bien_m=[round(float(v), 1) for v in cao(C[:, 0], C[:, 1])], **CAU_TAU), loi=loi)
    return kq
def diem():
    """Mốc đi thử: V phố, G lối giếng, D đường bến, T cầu tàu."""
    noi, bo_, goc, dau = ben(); ra = [('V%02d' % (i+1), *p) for i, p in enumerate(PHO)]+[('G01', *LOI_GIENG[1]), ('G02', *(np.array(GIENG)+np.array([-2.2, -1.2])))]
    # từ chợ ra đường bến: điểm nối phố nằm ở rìa rừng
    ra += [('D01', -55, 78)]+[('D%02d' % (i+2), *p) for i, p in enumerate(np.linspace(noi, goc, 6))]; ra += [('T01', *(goc+(dau-goc)*.45)), ('T02', *(dau-1.5*_u))]
    return [(n, float(x), float(y), CAU_TAU['san'] if n[0] == 'T' else float(cao(x, y))) for n, x, y in ra]
if __name__ == '__main__':
    sys.stdout.reconfigure(encoding='utf-8'); k = kiem()
    for r in k['nha']: print('%-9s x%6d y%6d san%5d chenh%.2f cây%5.1f vk%5.1f tuyến%5.1f thành%5.1f khe%5.1f phố%4.1f' % tuple(r[c] for c in ('ma', 'x_cm', 'y_cm', 'san_cm', 'chenh_dat', 'cay', 'vu_khi', 'tuyen_cu', 'thanh', 'khe_bien', 'pho')))
    print({a: b for a, b in k.items() if a != 'nha'}); print([(n, round(x, 1), round(y, 1), round(z, 1)) for n, x, y, z in diem()])
    if 'ghi' in sys.argv:
        with open(DVK+'/kit/reference/route_lang.csv', 'w', encoding='utf-8-sig', newline='') as f:
            w = csv.writer(f); w.writerow(['id', 'ue_x_cm', 'ue_y_cm', 'ground_z_cm']); [w.writerow([n, round(x*100), round(y*100), round(z*100)]) for n, x, y, z in diem()]
        o = DVK+'/kit/reports/LANG/L01'; os.makedirs(o, exist_ok=True); json.dump(k, open(o+'/bo_cuc.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    sys.exit(1 if k['loi'] else 0)
