# -*- coding: utf-8 -*-
"""D11: chỗ đặt tiếng, quạ, bụi trong cột sáng của lâu đài -> models/moi-truong/bo-tri/laudai_khong_khi.json (cm). d11_khong_khi_ue.py đọc.
<python có numpy> khong_khi_ld.py. Chạy lại sau rai_tran.py và rai_sanh.py: chỗ xác treo, xác ngoài trời, cánh cửa, xe húc lấy từ bo-tri/laudai/*.json."""
import os, sys, json, glob, math
sys.dont_write_bytecode = True; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import bo_cuc as L, numpy as np
r = np.random.default_rng(1111); cm = lambda u, v, y: [round(100*float(c), 1) for c in L.dao(u, v, y)]
_h = json.load(open(L.BT+'heightfield.json'))
def dat_z(x, y):
    """cao mặt đất (cm) tại x, y (cm)"""
    h = _h; i, j = int((x-h['origin_x'])//h['step']), int((y-h['origin_y'])//h['step']); return float(h['z'][j*h['nx']+i]) if 0 <= i < h['nx'] and 0 <= j < h['ny'] else -600.
VAT = [p for f in sorted(glob.glob(L.BT+'laudai/*.json')) for p in json.load(open(f, encoding='utf-8'))]
ngoai = lambda p: not (-23*100 < p['y'] < 23*100 and (L.DX-1)*100 < p['x'] < (L.DX+29)*100)
def cum(ps, d, n):
    """gom điểm gần nhau (cm): tối đa n cụm, đông nhất trước"""
    ps = [np.array((p['x'], p['y'], p['z'])) for p in ps]; o = []
    while ps: g = max(ps, key=lambda a: sum(np.linalg.norm(a-b) < d for b in ps)); o.append([b for b in ps if np.linalg.norm(g-b) < d]); ps = [b for b in ps if np.linalg.norm(g-b) >= d]
    return sorted(o, key=lambda q: -len(q))[:n]
am = []; A = lambda ten, tep, vt, trong, tat, to=1., cao=1.: am.append(dict(ten='Am_LD_'+ten, tep=tep, vt=vt, trong=trong, tat=tat, to=to, cao=cao))
A('Gio_Sanh', 'AMB_Lang_GioNha_Loop', cm(0, 13, 7), 1000, 1100, .9, .92); A('Gio_LoTran', 'AMB_GioDong_Loop', cm(0, 24.7, 14.4), 350, 1300, .45); A('Gio_VoTay', 'AMB_Lang_GioNha_Loop', cm(-21.5, 13, 3), 350, 800, .8, 1.06)
A('Gio_ChiHuy', 'AMB_Lang_GioNha_Loop', cm(0, 20, L.TANG[3]+2), 600, 700, .8, .97); A('Gio_GacCung', 'AMB_Lang_GioNha_Loop', cm(0, 10, L.TANG[4]+2), 700, 800, 1., 1.08); A('Gio_KhoGiap', 'AMB_Lang_GioNha_Loop', cm(-20, 13, L.TANG[2]+2), 400, 700, .8)
for ten, u, v, y, to in (('Ngai', .8, 23.4, 2.4, .5), ('Bep', -19, 26, .4, .35), ('ThangDong', 10, 5, .4, .3), ('PhongTam', 19, 4, L.TANG[1]+.4, .4), ('KhoBau', 18, 25, L.TANG[2]+.4, .3)): A('Giot_'+ten, 'AMB_GiotMua_Loop', cm(u, v, y), 120, 750, to)
for i, p in enumerate(q for q in VAT if q['asset'].endswith(('CanhCua_Treo', 'XeHuc'))): A('Ket_%d' % (i+1), 'AMB_Lang_BienHieu_Loop', [p['x'], p['y'], p['z']+200], 200, 1000, .7, .8)
A('Ket_XaGac', 'AMB_Lang_BienHieu_Loop', cm(4, 12, L.TANG[4]+3.5), 200, 900, .5, .7)
dan = []; diem = lambda x, y, z: [round(float(x), 1), round(float(y), 1), round(float(z), 1), round(float(r.uniform(0, 360)), 1)]
def san(ten, tam, R, cao, n, ds): dan.append(dict(ten=ten, loai='qua', tam=[round(float(c), 1) for c in tam], ban_kinh=R, cao=cao, so_con=n, diem=ds))
lo = L.LO_SAN[-1]; T5 = L.TANG[5]
san('ld_san_thuong', cm(0, 12, T5+9), 1700, 350, 5, [diem(*cm(u, v, T5+.1)) for u, v in ((-6, 9.5), (-6.2, 14), (6.2, 6), (6, 12.5), (6.3, 17), (-6, 19), (0, 2), (3, 2.4), (-2.5, 16.5))])
san('ld_san_truoc', cm(0, -9, 11), 1600, 300, 3, [diem(q[0], q[1], dat_z(*q[:2])+10) for q in (cm(u, v, 0) for u, v in ((3.2, -8), (-3.6, -9.5), (9.5, -8.8), (-9.8, -7.6), (2.8, -15), (-3, -17), (12, -13)))])
def quanh(g, kho, n): return [diem(x, y, dat_z(x, y)+10) for q in g for a in r.uniform(0, 2*math.pi, 2) for x, y in [(q[0]+kho*math.cos(a), q[1]+kho*math.sin(a))]][:n]
treo = cum([p for p in VAT if p['asset'].startswith('SM_Xac_Treo')], 2500, 5); tran = cum([p for p in VAT if p['asset'].startswith('SM_Xac_') and 'Treo' not in p['asset'] and ngoai(p)], 1800, 5)
for i, g in enumerate(treo):
    c = np.mean(g, 0); san('ld_treo_%d' % (i+1), (c[0], c[1], c[2]+700), 1100, 250, min(3, len(g)+1), quanh(g, 150, 8)); A('DayTreo_%d' % (i+1), 'AMB_Lang_BienHieu_Loop', [round(float(x), 1) for x in g[0]], 150, 900, .5, .72)
for i, g in enumerate(tran): c = np.mean(g, 0); san('ld_tran_%d' % (i+1), (c[0], c[1], c[2]+1100), 1500, 350, 3, quanh(g, 110, 10))
# lửa: theo chậu than thật; miệng than cao 80 cm. Tiếng lửa tắt sau 8 m nên chỉ nghe chậu gần nhất
lua = [[p['x'], p['y'], round(p['z']+78, 1)] for p in VAT if p['asset'] == 'SM_LangDo_ChauThan' and not ngoai(p)]
for i, q in enumerate(lua): A('Lua_%02d' % (i+1), 'AMB_LD_LuaChau_Loop', q, 100, 700, 1., .94+.12*r.random())
# ruồi: chỗ đông xác nhất, người trên ngai một bầy riêng
vua = L.dao(L.NGAI[0], L.NGAI[1], L.NGAI[2]+1.3); A('Ruoi_Vua', 'AMB_LD_Ruoi_Loop', [round(100*c, 1) for c in vua], 80, 520)
for i, g in enumerate(cum([p for p in VAT if p['asset'].startswith('SM_Xac_') and 'Treo' not in p['asset']], 450, 16)+[[q] for q in [g[0] for g in treo]]):
    c = np.mean(g, 0); A('Ruoi_%02d' % (i+1), 'AMB_LD_Ruoi_Loop', [round(float(c[0]), 1), round(float(c[1]), 1), round(float(c[2])+(60 if i < 16 else -230), 1)], 60, 480, .9, .93+.14*r.random())
# bụi: trong cột sáng Den_RoiNgai của d11_anh_sang_ue.py; hạt rơi thêm 3,8 m trong vật liệu nên không đặt sát bệ
a, b = np.array(L.dao(-.3, 23.9, 25.6)), np.array(L.dao(0, 25.75, 3.3)); bui = []
for _ in range(420): t = .12+.72*r.random()**.8; R_ = (.35+1.75*t)*math.sqrt(r.random()); w = r.uniform(0, 2*math.pi); p = a+(b-a)*t+[R_*math.cos(w)-.3, R_*math.sin(w), 0]; bui.append([round(float(c)*100, 1) for c in p]+[round(float(r.uniform(.005, .013)), 4)])
json.dump(dict(am=am, dan=dan, bui=bui, lua=lua), open(L.BT+'laudai_khong_khi.json', 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
print('tiếng', len(am), 'đàn', [(d['ten'], d['so_con'], len(d['diem'])) for d in dan], 'bụi', len(bui), 'lửa', len(lua))
if not treo: print('CHÚ Ý: chưa có SM_Xac_Treo* trong bo-tri/laudai: chạy lại sau rai_tran.py')
