# -*- coding: utf-8 -*-
"""Vị trí đồ trong sảnh ngai, mảnh vỡ và vũ khí quanh lâu đài -> bo-tri/laudai/sanh.json. <python có numpy> rai_sanh.py
Giữa thảm chừa 3 m (L.LOI mỗi bên 1,5 m): chỉ đồ mỏng không va chạm được chạm mép."""
import os, sys, math, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import bo_cuc as L
sys.path.insert(0, L.DVK+'/models/moi-truong/script'); from d00_lib import dat, np
R = np.random.default_rng(1016); ds = []; P = 'SM_LauDai_'; T = L.THEM; DAT_ = L.DAT-L.SAN
co = {'A': 1.5, 'B': 2.1, 'C': 3.6, 'D': 1.2}
def them(n, *a, nhom='sanh', cham=False, **k): ds.append(dat(n if n.startswith('SM_') else P+n, *a, nhom=nhom, cham=cham, **k))
def san(u, v): i = 0 if v < T['v0'] else min(T['n'], int((v-T['v0'])/T['bac'])+1); return i*T['cao'] if abs(u) <= T['nua'] and v >= T['v0'] else 0.
def xoay(): return float(R.uniform(0, 360))
def dong(u, v, r, y, nhom): k = min(co, key=lambda q: abs(co[q]-r)); them('Dong_'+k, u, v, y, yaw=xoay(), s=round(r/co[k], 3), cham=True, nhom=nhom)
them('SM_NhaVua'); them('Tham')
for i, (s, v, k) in enumerate(L.CO): them('Co_%d' % i, s*7.28, v, 10.6 if abs(v-21.2) > .1 else 11.6, yaw=0 if s < 0 else 180)
them('CoRoi_4', -4.4, 14.4, 0, yaw=24); them('CoRoi_7', 3.6, 13.9, 0, yaw=-31)
for u, v, r, n in L.DONG: dong(u, v, r, san(u, v), 'sanh')
them('CotDo', 6.0, 10.4, 0, yaw=-107, cham=True) if False else None
for u, v, r, n in L.NGOAI: dong(u, v, r, DAT_, 'ngoai')
for u, v, r in L.HO: them('HoDan', u, v, DAT_, yaw=xoay(), s=round(r/1.2, 2), nhom='ngoai'); them('DaBan', u+R.uniform(-.3, .3), v+R.uniform(-.3, .3), DAT_-.02, yaw=xoay(), nhom='ngoai', cham=True)
them('CanhCua_Do', 2.0, 3.2, 0, yaw=12, cham=True); them('CanhCua_Treo', -1.95, .78, 0, yaw=184, cham=True)
XAC_ = [(p['y']/100, p['x']/100-L.DX) for p in json.load(open(L.BT+'laudai/xac_nha.json', encoding='utf-8')) if p['group'] == 'xac_ngai']; import d11_anh_sang_ue as D11; XAC_ += [q[:2] for q in D11.LUA_['ngai']]      # chạy sau bay_phong.py: vũ khí không đâm xuyên xác
def tranh(u, v, ban, le=.55): return all(math.hypot(u-a, v-b) > r*le for a, b, r, _ in ban) and all(max(abs(u-a), abs(v-b)) > .8 for a, b in L.COT)
def rai(ten, n, kv, y, ban, nhom, giua=1.6, le=.62, cach=.55):
    u0, u1, v0, v1 = kv; da = []
    for _ in range(4000):
        if len(da) >= n: break
        u, v = R.uniform(u0, u1), R.uniform(v0, v1)
        if abs(u) < giua or not tranh(u, v, ban, le) or any(math.hypot(u-a, v-b) < cach for a, b in da) or nhom == 'sanh' and any(math.hypot(u-a, v-b) < (1.5 if n < 30 else 1.35) for a, b in XAC_): continue
        if 'CanhCua' and nhom == 'sanh' and 1.6 < u < 4.6 and 1. < v < 5.4: continue
        da.append((u, v)); them(ten[len(da) % len(ten)], u, v, y(u, v) if callable(y) else y, yaw=xoay(), nhom=nhom)
    if len(da) < n: print('thieu cho', ten, len(da), n)
S_ = (-7., 7., 1.4, 18.4); BE_ = (-5.8, 5.8, 23.1, 27)
rai(['Kiem', 'Giao', 'Riu', 'GiaoGay', 'Seax', 'SM_LangDo_KhienVo', 'Kiem', 'SM_LangDo_Khien', 'Giao'], 38, S_, 0, L.DONG, 'sanh'); rai(['Kiem', 'GiaoGay', 'SM_LangDo_KhienVo', 'Seax'], 7, BE_, L.BE, L.DONG, 'sanh', 1.7)
rai(['Bua', 'XaBeng', 'Duoc', 'Xo', 'Moc', 'Duoc'], 18, S_, 0, L.DONG, 'sanh', 1.8); rai(['Ten'], 26, S_, 0, L.DONG, 'sanh', .3, .4, .8); rai(['SM_LangDo_MuSat'], 7, S_, 0, L.DONG, 'sanh')
rai(['Vun'], 20, S_, 0, L.DONG, 'sanh', 1.9, .5, 1.2); rai(['VaiVun'], 12, S_, 0, L.DONG, 'sanh', 1.2, .6); rai(['KinhVun'], 9, (-5.9, 5.9, 25.6, 27.), L.BE, [], 'sanh', 1.1, .5, .9); rai(['Vun'], 6, BE_, L.BE, [], 'sanh', 1.8, .5, 1.6)
them('Vun', 0.2, 24.2, L.BE, yaw=40, s=.6); N_ = (-21, 21, -22, -2.6); them('Giao', -1.55, 25.15, L.BE, yaw=70)
rai(['Kiem', 'Giao', 'Riu', 'GiaoGay', 'SM_LangDo_KhienVo', 'SM_LangDo_Khien', 'Seax'], 30, N_, DAT_, L.NGOAI, 'ngoai', 1.7, .75, 1.); rai(['Bua', 'Moc', 'XaBeng', 'Duoc'], 10, (-14, 14, -12, -2.6), DAT_, L.NGOAI, 'ngoai', 1.8, .8); rai(['Vun'], 44, (-22, 22, -13, -1.6), DAT_, L.NGOAI, 'ngoai', 1.4, .6, 1.1); rai(['Ten'], 40, N_, DAT_, L.NGOAI, 'ngoai', .5, .5, .9); rai(['DaBan'], 6, (-20, 20, -14, -3), DAT_, L.NGOAI, 'ngoai', 2.4, 1.1, 3)
os.makedirs(L.BT+'laudai', exist_ok=True); json.dump(ds, open(L.BT+'laudai/sanh.json', 'w', encoding='utf-8'), indent=1); print('SANH', len(ds))
