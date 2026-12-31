# -*- coding: utf-8 -*-
"""Kế hoạch chụp, đo cho pipeline/ue_final/trong_game.py. python chup.py <tên> <thư mục báo cáo> [ngoai|trong|do ...]"""
import os, sys, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import bo_cuc as L
sys.path.insert(0, L.DVK+'/pipeline/lang'); import importlib.util as iu
_s = iu.spec_from_file_location('bo_cuc_lang', L.DVK+'/pipeline/lang/bo_cuc.py'); G = iu.module_from_spec(_s); _s.loader.exec_module(G)
def cam(p, q, fov=75):
    """máy ảnh tự do: p, q theo hệ đảo (m)"""
    d = [b-a for a, b in zip(p, q)]; return [*[c*100 for c in p], math.degrees(math.atan2(d[2], math.hypot(d[0], d[1]))), math.degrees(math.atan2(d[1], d[0])), fov]
def nha(p, q, fov=80): return cam(L.dao(*p), L.dao(*q), fov)
def dung(p, q, pitch=0): return dict(vt=[p[0]*100, p[1]*100, float(G.cao(*p))*100], yaw=math.degrees(math.atan2(q[1]-p[1], q[0]-p[0])), pitch=pitch)
NGOAI = dict(P10=dung((-80, -52), (0, 0), 3), P14=dung((-70, 28), (0, 0), 4), P18=dung((-26, 0), (5, 0), 12), CHO=dung((-52, 60), (-25, 76)), P06=dung((-152, -64), (-134, -56), -4))
def dung_nha(p, q, pitch=0): a, b = L.dao(*p), L.dao(*q); return dict(vt=[float(c)*100 for c in a], yaw=math.degrees(math.atan2(b[1]-a[1], b[0]-a[0])), pitch=pitch)
NGOAI.update(SANH=dung_nha((0, 2.2, 0), (0, 26, 0), 6), SANH2=dung_nha((0, 19, 0), (0, 0, 0), 4), TRAN=dung((-38, 2), (-10, 0), 4))      # trong sảnh, giữa bãi trận trước cửa
TREN = dict(toan_canh=cam((-62, -48, 48), (8, 0, 20), 60), tay=cam((-6, -58, 26), (12, -10, 20), 65), mat_truoc=cam((-30, 3, 15), (0, 0, 24), 90), sau=cam((60, -46, 40), (14, 0, 22), 60))
PH = {m: nha((R[4]+1.2 if R[4] > -9 else R[6]-1.3, R[5]+1.4, L.TANG[R[2]]+1.75), ((R[4]*.6+R[6]*.4), R[7]-1.5, L.TANG[R[2]]+1.), 88) for m, R in L.R.items() if m not in ('ngai', 'tt', 'td', 'ngam')}
TRONG = dict(vua_gan=nha((.75, 23.9, 4.0), (0, 25.9, 3.75), 60), ngai_cua=nha((0, 1.2, 1.9), (0, 26, 5.), 75), ngai_gan=nha((1.7, 21.2, 3.6), (0, 26.4, 4.6), 70), ngai_ban_cong=nha((0, 2.4, 6.6), (0, 26, 4), 75), ngai_nguoc=nha((-1.5, 23.6, 4.2), (0, 0, 4.5), 85), thang=nha((-9.2, 1.4, 1.8), (-10.8, 7, 3.), 90), thuong=nha((-5, 3, 26), (4, 24, 24), 80), **PH)
def tran():
    """góc chụp các cụm xác ngoài chiến trường và cây treo người, lấy từ bo-tri/laudai"""
    o = {}; cum = {}; cao = lambda x, y: float(G.cao(x, y))
    for p in json.load(open(L.BT+'laudai/tran.json', encoding='utf-8')): cum.setdefault(p['group'], []).append((p['x']/100, p['y']/100))
    for k, q in cum.items(): x, y = (sum(c[i] for c in q)/len(q) for i in (0, 1)); r = min(11, 4+max(math.dist((x, y), c) for c in q)*.6); d = math.hypot(x-8, y) or 1; a, b = x+(x-8)/d*r, y+y/d*r; o[k] = cam((a, b, cao(a, b)+2.1), (x, y, cao(x, y)+.6), 78)
    for i, p in enumerate(json.load(open(L.BT+'laudai/treo.json', encoding='utf-8'))): x, y, z = (p[c]/100 for c in 'xyz'); g = math.radians(p['yaw']+35); a, b = x+6.5*math.cos(g), y+6.5*math.sin(g); o['treo_%d' % i] = cam((a, b, cao(a, b)+1.8), (x, y, z-1.6), 70)
    return o
def lap(ten, bc, loai):
    o = L.DVK+'/'+bc; os.makedirs(o, exist_ok=True); b = [dict(nguoi=NGOAI['P18'], cho=5, lenh=['r.VSync 0', 't.MaxFPS 0', 'DVK.Weather 0'] if 0 else ['r.VSync 0', 't.MaxFPS 0'])]; chi = [c for c in os.environ.get('CHI', '').split(',') if c]
    if 'do' in loai or 'ngoai' in loai:
        for n, v in NGOAI.items():
            if chi and n not in chi: continue
            b.append(dict(nguoi=v, cho=7, **(dict(do=dict(ten='ld_%s_%s' % (ten, n), s=float(os.environ.get('GIAY', 20)))) if 'do' in loai else {}))); b.append(dict(cho=.2, anh='%s/%s_%s.png' % (o, ten, n)))
    for k, D in (('tren', TREN), ('trong', TRONG), ('tran', tran() if 'tran' in loai else {})):
        if k in loai:
            for n, c in D.items():
                if not chi or n in chi: b.append(dict(an_nguoi=True, cam=c, cho=4.5, anh='%s/%s_%s.png' % (o, ten, n)))
    return dict(buoc=b, cho_dau=8, toi_da_s=3000, ket_qua='%s/do_%s.json' % (o, ten))
if __name__ == '__main__':
    t, bc = sys.argv[1:3]; f = L.DVK+'/pipeline/ue_final/ket_qua/kh_ld_%s.json' % t; json.dump(lap(t, bc, sys.argv[3:]), open(f, 'w'), indent=1); print(f)
