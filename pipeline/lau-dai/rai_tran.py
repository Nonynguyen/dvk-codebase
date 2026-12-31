# -*- coding: utf-8 -*-
"""D09, D10: xếp chiến trường và xác treo -> bo-tri/laudai/tran.json, treo.json; cỏ phải bỏ -> bo-tri/laudai_co.json. <python có numpy> rai_tran.py [kiem]
Mét, trục UE (X bắc, Y đông). Cần hop_tran.json và cay.npz của do_hop.py. Vật đặt theo mặt phẳng khớp mặt đất dưới chân nó. 'kiem': chỉ kiểm tệp đã ghi."""
import os, sys, csv, json, math, importlib.util
import numpy as np
from scipy.spatial import cKDTree
D = os.path.dirname(os.path.abspath(__file__)).replace('\\', '/'); DVK = D
while not os.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
sys.path.insert(0, DVK+'/pipeline/ue_final'); import dvk_bang as B
def nap(ten, tep): s = importlib.util.spec_from_file_location(ten, tep); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
LANG = nap('bo_cuc_lang', DVK+'/pipeline/lang/bo_cuc.py'); LD = nap('bo_cuc_ld', D+'/bo_cuc.py'); cao = LANG.cao; BT = DVK+'/models/moi-truong/bo-tri/'
HOP = json.load(open(D+'/hop_tran.json')); HOP['THANH'] = [-1.7, -22.6, 0, 27.6, 22.6, 24]; CAY_ = np.load(DVK+'/kit/reports/LAU_DAI/D10/khung/cay.npz'); R = np.random.default_rng(1016); P_ = 'SM_LauDai_'
LANE = 2.0      # nửa lòng đường trống
# cụm: X, Y, bán kính, xác, mũ, khiên, tên, hướng tên bay (độ), tản hướng
K = dict(k1=(-50, 4, 9, 11, 14, 16, 210, 45, 25), k2=(-65, -10, 9, 6, 7, 5, 60, 190, 25), k3=(-77, -26, 7, 5, 4, 3, 70, 60, 35), k4=(-63, 20, 8, 8, 9, 9, 130, 0, 180), k5=(-38, -2, 7, 6, 8, 7, 190, 185, 22), k6=(-19, 208, 12, 7, 8, 6, 110, -120, 40), k8=(12, -62, 6, 4, 4, 3, 40, -90, 25), k7=(-29, 178, 11, 5, 6, 5, 90, 100, 90))
# máy, xe: lưới, X, Y, hướng, cụm, tầm dò quanh chỗ định (m)
MAY = [('MayDa', 12, -62, 90, 'k8'), ('MayDa', -68, -13, 12, 'k2'), ('MayDaGay', -62, -2, 5, 'k2'), ('NoLon', -66, 6, -6, 'k2'), ('XeChay', -79, -30, 70, 'k3'), ('XeChay', -73, -24, 150, 'k3'), ('SM_Lang_Xe', -80, -20, 40, 'k3'), ('Thang', -37, -10, 15, 'k5'), ('NoLon', -58, 26, -20, 'k4'), ('MuiThuyen', -9, 222, 200, 'k6'), ('XeChay', -31, 170, 110, 'k7')]
PHU = [('KhienDa', -56, -6, 185, 'k2'), ('KhienDa', -44, -7, 190, 'k5'), ('Thang', -45, 7, 80, 'k5'), ('ThangGay', -38, 5, 130, 'k5'), ('SM_Lang_CoTran', -62, 21, 30, 'k4'), ('SM_Lang_CoTran', -46, 13, 10, 'k1'), ('CoGay_A', -64.5, 18, 60, 'k4'), ('CoGay_B', -51, 1, 200, 'k1'), ('SM_LangDo_NoiGang', -36.5, -4, 0, 'k5')]
# cây treo cổ trong bản kế hoạch: X, Y, loại, số người
CAY = [(-76.6, -32.8, 'C', 2), (-70.1, -53.6, 'A', 2), (-93.5, -26.6, 'B', 1), (-98.5, -15.7, 'A', 1), (-97.3, -9.2, 'B', 2), (-99.3, 1.8, 'B', 1), (-99.8, 8.9, 'A', 1), (-64.8, 79.9, 'A', 1), (-62.2, 96.1, 'B', 2), (-37, 91.6, 'C', 1), (-33.1, 107.3, 'A', 1), (-19.9, 161.5, 'A', 1)]
def duong():
    f = lambda t, a, b: [(float(r[a])/100, float(r[b])/100) for r in csv.DictReader(open(DVK+'/kit/reference/'+t, encoding='utf-8-sig'))]
    return dict(dao=f('route.csv', 'ue_x_cm', 'ue_y_cm'), lang=f('thu_lang.csv', 'x', 'y'), thanh=[(-26, 0), (-9, 0), (-2, 0)])
TUYEN = duong(); DOAN = np.array([(a, b) for t in TUYEN.values() for a, b in zip(t, t[1:]) if a != b])
def xa_duong(P, ds=None):
    d = DOAN if ds is None else ds; P = np.atleast_2d(P)[:, None]; a, b = d[:, 0], d[:, 1]-d[:, 0]; t = np.clip(((P-a)*b).sum(-1)/(b*b).sum(-1), 0, 1); return np.linalg.norm(P-a-t[..., None]*b, axis=2).min(1)
_h = B.doc_json(BT+'heightfield.json'); _Z = np.array(_h['z']).reshape(_h['ny'], _h['nx'])/100
def lech(Q):
    """chênh lớn nhất giữa hai bản đồ cao 0,5 m và 2 m dưới chân vật: chỗ bờ gắt, đất thật khó tin"""
    f = (np.asarray(Q)*100-[_h['origin_x'], _h['origin_y']])/_h['step']; i = np.floor(f).astype(int); a, b = (f-i).T; x, y = i.T; z = (_Z[y, x]*(1-a)+_Z[y, x+1]*a)*(1-b)+(_Z[y+1, x]*(1-a)+_Z[y+1, x+1]*a)*b; return float(abs(z-cao(Q[:, 0], Q[:, 1])).max())
def hop(n): return HOP[n]
def xoay2(P, yaw): c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); return np.column_stack([P[:, 0]*c-P[:, 1]*s, P[:, 0]*s+P[:, 1]*c])
def luoi(n, x, y, yaw, s=1., b=.25, le=0.):
    h = np.array(hop(n))*s; g = [np.linspace(h[i]-le, h[i+3]+le, max(2, int((h[i+3]-h[i]+2*le)/b)+1)) for i in (0, 1)]; Q = np.array([(p, q) for p in g[0] for q in g[1]]); return xoay2(Q, yaw)+[x, y]
def nghieng(n, x, y, yaw, s=1.):
    """mặt phẳng khớp đất dưới chân -> pitch, roll, z gốc, khe lớn nhất"""
    Q = luoi(n, x, y, yaw, s, .3); z = cao(Q[:, 0], Q[:, 1]); A = np.column_stack([Q-[x, y], np.ones(len(Q))]); k = np.linalg.lstsq(A, z, rcond=None)[0]; du = z-A@k; N = np.array([-k[0], -k[1], 1.]); N /= np.linalg.norm(N)
    f = np.array([math.cos(math.radians(yaw)), math.sin(math.radians(yaw)), 0]); X = f-N*(f@N)*1.; X = np.array([f[0], f[1], (k[0]*f[0]+k[1]*f[1])]); X /= np.linalg.norm(X); Y = np.cross(N, X); sy = np.array([-f[1], f[0], 0])
    return math.degrees(math.asin(X[2])), math.degrees(math.atan2(N@sy, Y@sy)), float(k[2]), float(abs(du).max())
BO = {(q['asset'], q['x'], q['y']) for n in ('lang_bo', 'laudai_go') for q in B.doc_json(BT+n+'.json')}
def san_co():
    """vật đã có gần các cụm: (tên, x, y, yaw, scale, chặn?)"""
    o = [('THANH', 0, 0, 0, 1, 'thanh')]
    for trk, ds in B.ds_dat().items():
        if trk == 'grass': continue
        for p in ds:
            n = p['asset']; x, y = p['x']/100, p['y']/100; s = B.bo_ba(p.get('scale', 1))[0]
            if p.get('group', '').startswith(('tran_', 'treo')) or (n, p['x'], p['y']) in BO or n.startswith(('SM_Pho', 'SM_Ivy', 'SM_TreeBG')) or n not in HOP or trk == 'laudai' and (x > -1.2 or not n.startswith(('SM_LauDai_Dong', 'SM_LauDai_HoDan', 'SM_LauDai_DaBan'))): continue
            if min(math.hypot(x-k[0], y-k[1])-k[2] for k in [*K.values(), (-10, 0, 12)]) < 14: o.append((n, x, y, p.get('yaw', 0), s, trk))
    return o
class Bai:
    def __init__(s): s.vat = []; s.ra = []; s.bk = []; s.co = san_co()
    def hop_co(s, n, trk):
        h = list(hop(n))
        if n.startswith('SM_Tree_'): return [-.55, -.55, 0, .55, .55, 9]
        if 'Mound' in n: return [q*.72 for q in h]
        return h
    def dung(s, Q, le, nhe=False):
        """Q lưới điểm chạm vật nào (nhe: bỏ qua đồ mỏng nằm đất)?"""
        V = s.co+s.vat; c = Q.mean(0); rq = np.hypot(*(Q-c).T).max()
        while len(s.bk) < len(V): n, x, y, _, sc, loai = V[len(s.bk)]; h = s.hop_co(n, loai) if len(s.bk) < len(s.co) else hop(n); s.bk.append((x, y, sc*math.hypot(max(abs(h[0]), abs(h[3])), max(abs(h[1]), abs(h[4])))))
        k = np.array(s.bk)
        for i in np.nonzero(np.hypot(k[:, 0]-c[0], k[:, 1]-c[1]) < k[:, 2]+rq+max(le, 0)+.1)[0]:
            n, x, y, yaw, sc, loai = V[i]
            h = s.hop_co(n, loai) if i < len(s.co) else hop(n); r = sc*math.hypot(max(abs(h[0]), abs(h[3])), max(abs(h[1]), abs(h[4])))
            if nhe and (loai in ('xac', 'do', 'ten') and nhe != loai) or loai == 'ten': continue
            W = Q[np.hypot(Q[:, 0]-x, Q[:, 1]-y) < r+max(le, 0)+.1]
            if not len(W): continue
            L = xoay2(W-[x, y], -yaw)/sc
            if n.startswith(('SM_LauDai_Dong', 'SM_LauDai_HoDan')):      # đống đổ, hố: hình tròn, rìa thưa
                if (np.hypot(*L.T)*sc < .7*sc*max(h[3], h[4])+min(le, .1)).any(): return True
                continue
            if le < -.3: le = .1      # lấn chỉ được phép với rìa đống đổ
            if ((L[:, 0] > h[0]-le) & (L[:, 0] < h[3]+le) & (L[:, 1] > h[1]-le) & (L[:, 1] < h[4]+le)).any(): return True
        return False
    def dat(s, n, x, y, yaw, nhom, loai, cham=False, sc=1., dz=-.02, them=(0, 0)):
        p, r, z, khe = nghieng(n, x, y, yaw, sc); s.vat.append((n, x, y, yaw, sc, loai)); s.ra.append(dict(asset=n, x=round(x*100, 1), y=round(y*100, 1), z=round((z+dz)*100, 1), yaw=round(yaw % 360, 2), pitch=round(p+them[0], 2), roll=round(r+them[1], 2), scale=round(sc, 3), group='tran_'+nhom, collide=cham, loai=loai, khe=round(khe, 3)))
    def tim(s, n, x, y, yaw, tam, le=.08, lane=LANE, khe=.16, nhe=False, sc=1., lan=900, tay=20):
        """chỗ hợp lệ gần (x, y) nhất trong tầm; lan lần thử rộng dần"""
        for i in range(lan):
            r = tam*math.sqrt(i/lan); a = R.uniform(0, 2*math.pi); u, v, g = x+r*math.cos(a), y+r*math.sin(a), yaw+(R.uniform(-tay, tay)*min(1, i/60)); Q = luoi(n, u, v, g, sc)
            if xa_duong([[u, v]])[0] < lane or cao(u, v) < .6 or xa_duong(Q).min() < lane or lech(Q) > (.04 if khe < .15 else .1) or s.dung(Q, le, nhe) or nghieng(n, u, v, g, sc)[3] > khe: continue
            return u, v, g
        return None
def ngau(k): a, r = R.uniform(0, 2*math.pi), k[2]*math.sqrt(R.random()); return k[0]+r*math.cos(a), k[1]+r*math.sin(a)
def xep():
    b = Bai(); thieu = []; q_ = lambda n: n if n.startswith('SM_') else P_+n
    for n, x, y, yaw, k in MAY+PHU:
        n = q_(n); mong = 'Co' in n[8:14] or 'Thang' in n; t = b.tim(n, x, y, yaw, 9, .15, khe=.24 if not mong else .3)
        if not t: thieu.append((k, n)); continue
        b.dat(n, *t, k, 'may', cham=not mong and 'CoTran' not in n, dz=.17 if 'NoiGang' in n else .05 if 'CoTran' in n else -.05 if not mong else -.03, them=(78, 0) if 'NoiGang' in n else (0, 0))
    # hai ngựa chết nằm ngay trước càng của hai xe cháy ở đoàn xe lương
    for n, i in (('NguaA', 4), ('NguaB', 5)):
        x, y, yaw = b.vat[i][1:4]; p = xoay2(np.array([[4.75, -.2]]), yaw)[0]; t = b.tim(P_+n, x+p[0], y+p[1], yaw+8, 3.5, .02, khe=.2)
        if t: b.dat(P_+n, *t, 'k3', 'may', cham=True, dz=-.03)
        else: thieu.append(('k3', n))
    # xe húc dạt sang bên cửa chính, hai cờ gãy hai bên cửa
    for n, u, v, yaw, tam in (('XeHuc', -4.0, -8.4, 12, 9), ('CoGay_A', 2.6, -5, 0, 9), ('CoGay_B', -2.6, -3, 0, 9)):
        X, Y, _ = LD.dao(u, v); t = b.tim(P_+n, X, Y, yaw, tam, -.5, khe=.2, tay=40)
        if t: b.dat(P_+n, *t, 'cua', 'may', cham=n == 'XeHuc', dz=0)
        else: thieu.append(('cua', n))
    T_ = 'ABCDEGHIKMNO'; j = 0
    for k, q in K.items():
        n_xac = q[3]
        for i in range(n_xac):
            for _ in range(60):
                if k == 'k1' and i < 8: x, y, g = q[0]+R.normal(0, .5), q[1]-7.5+i*2.1, 90*(R.random() < .5)*2+R.uniform(-35, 35)      # hàng khiên: một hàng ngang chắn lối lên cổng
                else: x, y = ngau(q); g = R.uniform(0, 360)
                t = b.tim('SM_Xac_'+T_[j % 12], x, y, g, 1.6, .06, khe=.13, lan=25)
                if t: b.dat('SM_Xac_'+T_[j % 12], *t, k, 'xac', dz=-.025); j += 1; break
            else: thieu.append((k, 'xac'))
        xac = [v[1:3] for v, r in zip(b.vat, b.ra) if r['loai'] == 'xac' and r['group'] == 'tran_'+k]
        for n, m in (('mu', q[4]), ('khien', q[5])):
            for i in range(m):
                for _ in range(80):
                    if xac and R.random() < .7: c = xac[R.integers(len(xac))]; a, r = R.uniform(0, 2*math.pi), R.uniform(.9, 2.2); x, y = c[0]+r*math.cos(a), c[1]+r*math.sin(a)
                    else: x, y = ngau(q)
                    ten = 'SM_LangDo_MuSat' if n == 'mu' else 'SM_LangDo_KhienVo' if i % 3 == 1 else 'SM_LangDo_Khien'; t = b.tim(ten, x, y, R.uniform(0, 360), .8, .12, khe=.08, lan=12)
                    if t:
                        dung_ = n == 'khien' and i % 4 == 2      # một phần tư số khiên cắm nghiêng cạnh xuống đất
                        b.dat(ten, *t, k, 'do', dz=.22 if dung_ else 0 if n == 'khien' else -.035, them=(R.uniform(52, 72), 0) if dung_ else (R.uniform(-5, 5), R.uniform(-5, 5)) if n == 'khien' else (R.uniform(-15, 15), R.uniform(-15, 15))); break
                else: thieu.append((k, n))
        n10 = q[6]//10; n20 = n10//3; ds = ['C', 'D']*n20; ds = [ds[i] for i in range(n20)]+['AB'[i % 2] for i in range(n10-2*n20)]
        for l in ds:
            n = P_+'TenCam_'+l
            for _ in range(200):
                x, y = ngau((q[0], q[1], q[2]+1)); g = q[7]+R.uniform(-q[8], q[8]); Q = luoi(n, x, y, g)
                if any(v[5] == 'ten' and math.hypot(v[1]-x, v[2]-y) < 1. for v in b.vat): continue
                if xa_duong(Q).min() < LANE-.4 or cao(x, y) < .6 or b.dung(Q, -.15, True) or nghieng(n, x, y, g)[3] > .10: continue
                b.dat(n, x, y, g, k, 'ten', dz=0); break
            else: thieu.append((k, n))
    return b, thieu
def cay_that():
    ds = [p for p in B.ds_dat()['island'] if p['asset'].startswith('SM_Tree_') and (p['asset'], p['x'], p['y']) not in BO]; return ds
def treo():
    ra, tt, thieu = [], [], []; ds = cay_that(); i = 0; DAN = np.array([(a, b) for t in ('dao', 'lang') for a, b in zip(TUYEN[t], TUYEN[t][1:]) if a != b])
    for x, y, l, n in CAY:
        c = min((p for p in ds if p['asset'][-1] == l), key=lambda p: math.hypot(p['x']/100-x, p['y']/100-y)); tx, ty, tz, s, yaw = c['x']/100, c['y']/100, c['z']/100, B.bo_ba(c['scale'])[0], c['yaw']; assert not c.get('pitch') and not c.get('roll')
        be = [CAY_[l+k] for k in ('', '_LOD1', '_LOD2')]; ung = []; KD = [cKDTree(v) for v in be]
        vo = be[0]; K2 = cKDTree(vo[:, :2])
        for q in vo[(vo[:, 2] > 4.6/s) & (np.hypot(vo[:, 0], vo[:, 1]) > 1.15/s) & (np.hypot(vo[:, 0], vo[:, 1]) < 5)][::23]:
            # cành thật: điểm vỏ dưới bụng cành, còn vỏ cây trong 25 cm ở cả ba mức chi tiết
            p = q.astype(float); cot = vo[K2.query_ball_point(p[:2], .05)]; cot = cot[(cot[:, 2] < p[2]+.02) & (cot[:, 2] > p[2]-.5)]; p[2] = cot[:, 2].min()+.015
            W = np.append(xoay2(p[None, :2]*s, yaw)[0]+[tx, ty], tz+p[2]*s); dat_ = float(cao(W[0], W[1])); chan = W[2]-3.4-dat_
            if not .7 < chan < 3.3: continue
            lod = [float(k.query(p)[0])*s for k in KD]
            if max(lod) > .09: continue
            gan = vo[KD[0].query_ball_point(p, .3)]
            v = np.linalg.svd(gan-gan.mean(0))[2][0]; ngang = np.linalg.norm(np.cross(gan-gan.mean(0), v), axis=1).mean()*s      # nửa dày cành
            if ngang < .035 or abs(v[2]) > .75: continue
            than = vo[K2.query_ball_point(p[:2], .45/s)]; than = than[((p[2]-than[:, 2])*s > .5) & ((p[2]-than[:, 2])*s < 3.45)]
            if len(than): continue
            xd = float(xa_duong(W[None, :2], DAN)[0]); ung.append((xd+2*abs(chan-1.2)-12*min(ngang, .1), W, chan, lod, ngang, xd))
        ung.sort(key=lambda q: q[0]); lay = []
        for u in ung:
            if len(lay) == n: break
            if u[5] < 1.2 or any(np.linalg.norm(u[1][:2]-w[1][:2]) < 1.15 for w in lay): continue
            lay.append(u)
        if len(lay) < n: thieu.append((x, y, l, n-len(lay), len(ung)))
        for _, W, chan, lod, ngang, xd in lay:
            d = DAN[int(np.argmin([xa_duong(W[None, :2], e[None])[0] for e in DAN]))]; a, v = d[0], d[1]-d[0]; g = a+v*np.clip((W[:2]-a)@v/(v@v), 0, 1)-W[:2]
            ra.append(dict(asset='SM_Xac_Treo'+'ABCD'[i % 4], x=round(float(W[0])*100, 1), y=round(float(W[1])*100, 1), z=round(float(W[2])*100, 1), yaw=round(float(math.degrees(math.atan2(g[1], g[0]))-0+R.uniform(-55, 55)) % 360, 2), pitch=0., roll=0., scale=1., group='treo', collide=False, cay=[c['asset'], c['x'], c['y']])); i += 1
            tt.append(dict(cay=c['asset'][8:], X=round(float(W[0]), 1), Y=round(float(W[1]), 1), canh_cao=round(float(W[2])-float(cao(*W[:2])), 2), chan_cach_dat=round(float(chan), 2), canh_cach_LOD012=[round(float(q), 3) for q in lod], nua_day_canh=round(float(ngang), 3), cach_duong=round(float(xd), 1)))
    return ra, tt, thieu
def kiem(T, H, tt=None):
    """đo lại từ tệp đã ghi, không dùng số của lúc xếp"""
    import collections; loi = []; dem = collections.Counter(); C = {}; khe_max = collections.defaultdict(float); gan = collections.defaultdict(lambda: 99.); chong = 0
    MA = lambda p: np.array(ma_tran(p['pitch'], p['yaw'], p['roll'])); nam = []
    for p in T:
        n = p['asset']; g = p['group'][5:]; loai = 'xac' if 'Xac' in n else 'mu' if 'MuSat' in n else 'khien' if n.startswith('SM_LangDo_Khien') else 'ten' if 'TenCam' in n else 'may'; dem[loai] += (10 if n[-1] in 'AB' else 20) if loai == 'ten' else 1; C.setdefault(g, collections.Counter())[loai] += (10 if n[-1] in 'AB' else 20) if loai == 'ten' else 1
        h = np.array(HOP[n])*p['scale']; Q = np.array([(a, b, 0.) for a in np.linspace(h[0], h[3], 7) for b in np.linspace(h[1], h[4], 7)]); W = Q@MA(p)+np.array([p['x'], p['y'], p['z']])/100; d = W[:, 2]-cao(W[:, 0], W[:, 1])
        if loai in ('xac', 'may', 'ten') and 'NoiGang' not in n: khe_max[loai+'_ho'] = max(khe_max[loai+'_ho'], d.max()); khe_max[loai+'_chim'] = max(khe_max[loai+'_chim'], -d.min())
        if loai == 'khien' or loai == 'mu': k = p['z']/100-float(cao(p['x']/100, p['y']/100)); khe_max[loai+'_goc'] = max(khe_max[loai+'_goc'], abs(k))
        x = xa_duong(W[:, :2]).min(); gan[loai] = min(gan[loai], x)
        if p['collide']: gan['chan'] = min(gan['chan'], x)
        if loai in ('xac', 'may'): nam.append((n, p['x']/100, p['y']/100, p['yaw'], p['scale']))
    for i, a in enumerate(nam):
        for b in nam[:i]:
            Q = luoi(a[0], *a[1:]); h = HOP[b[0]]; L = xoay2(Q-[b[1], b[2]], -b[3]); w = (L[:, 0] > h[0]+.03) & (L[:, 0] < h[3]-.03) & (L[:, 1] > h[1]+.03) & (L[:, 1] < h[4]-.03)
            if w.any(): chong += 1; print('  chong', a[0], b[0], [round(q, 1) for q in a[1:3]])
    for ten, can in dict(xac=52, mu=60, khien=54, ten=900).items():
        if dem[ten] != can: loi.append('%s %d, can %d' % (ten, dem[ten], can))
    co = collections.Counter(p['asset'][3:] for p in T); cua = {p['asset'] for p in T if p['group'] == 'tran_cua'}
    for n, k in dict(LauDai_MayDa=2, LauDai_MayDaGay=1, LauDai_NoLon=2, LauDai_XeChay=3, Lang_Xe=1, LauDai_MuiThuyen=1, LauDai_NguaA=1, LauDai_NguaB=1, LauDai_XeHuc=1).items():
        if co[n] != k: loi.append('%s %d, can %d' % (n, co[n], k))
    if len(cua) != 3: loi.append('cua thieu: co '+str(cua))
    for ten, tran in dict(xac_ho=.15, may_ho=.30).items():
        if khe_max[ten] > tran: loi.append('%s %.2f' % (ten, khe_max[ten]))
    if min(gan['chan'], gan['xac'], gan['may']) < 1.5: loi.append('sat duong')
    if chong: loi.append('chong %d' % chong)
    if len(H) != 16 or len({tuple(p['cay']) for p in H}) != 12: loi.append('treo %d nguoi, %d cay' % (len(H), len({tuple(p['cay']) for p in H})))
    print('DEM', dict(dem), 'vat', len(T)); print('CUM', {k: dict(v) for k, v in C.items()}); print('KHE m', {k: round(float(v), 3) for k, v in khe_max.items()}); print('CACH DUONG m', {k: round(float(v), 2) for k, v in gan.items()}); print('LOI', loi or 'khong'); return loi
def ma_tran(p, y, r):
    """hàng = trục X, Y, Z sau quay, đúng quy ước FRotationMatrix của Unreal"""
    p, y, r = map(math.radians, (p, y, r)); sp, cp, sy, cy, sr, cr = math.sin(p), math.cos(p), math.sin(y), math.cos(y), math.sin(r), math.cos(r)
    return [[cp*cy, cp*sy, sp], [sr*sp*cy-cr*sy, sr*sp*sy+cr*cy, -sr*cp], [-(cr*sp*cy+sr*sy), cy*sr-cr*sp*sy, cr*cp]]
def bo_co(T):
    """cỏ mọc xuyên qua xác, máy, khiên"""
    o = []; V = [(p['x'], p['y'], np.array(ma_tran(0, p['yaw'], 0))[:2, :2], np.array(HOP[p['asset']])*100) for p in T if 'TenCam' not in p['asset'] and 'MuSat' not in p['asset'] and not ('Khien' in p['asset'] and abs(p['pitch']) > 40)]; X = np.array([v[:2] for v in V])
    for g in B.ds_dat()['grass']:
        for i in np.nonzero(np.hypot(*(X-[g['x'], g['y']]).T) < 560)[0]:
            x, y, M, h = V[i]; L = M@np.array([g['x']-x, g['y']-y]); le = 5
            if h[0]-le < L[0] < h[3]+le and h[1]-le < L[1] < h[4]+le: o.append(dict(asset=g['asset'], x=g['x'], y=g['y'])); break
    return o
if __name__ == '__main__':
    ghi = lambda t, d: json.dump(d, open(BT+t, 'w', encoding='utf-8'), indent=1)
    if 'kiem' not in sys.argv:
        b, thieu = xep(); H, tt, thieu2 = treo(); [r.pop(k, None) for r in b.ra for k in ('loai', 'khe')]; print('THIEU', thieu, thieu2); [print('  TREO', t) for t in tt]
        ghi('laudai/tran.json', b.ra); ghi('laudai/treo.json', H); co = bo_co(b.ra); ghi('laudai_co.json', co); print('CO BO', len(co)); os.makedirs(DVK+'/kit/reports/LAU_DAI/D10', exist_ok=True); json.dump(tt, open(DVK+'/kit/reports/LAU_DAI/D10/treo_do.json', 'w'), indent=1)
    sys.exit(1 if kiem(json.load(open(BT+'laudai/tran.json')), json.load(open(BT+'laudai/treo.json'))) else 0)
