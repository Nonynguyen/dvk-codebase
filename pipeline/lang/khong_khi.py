# -*- coding: utf-8 -*-
"""L10: tính chỗ đặt tàn tro, tiếng nền theo chỗ, sương thấp -> models/moi-truong/bo-tri/lang_khong_khi.json (cm). b5_canh đọc qua l10_khong_khi_ue.py. Chạy lại khi bố cục đổi."""
import sys, os, json, math, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); sys.dont_write_bytecode = True; import bo_cuc as L
r = np.random.default_rng(10); V = L.min_(L.PHO); cm = lambda *p: [round(float(v)*100, 1) for v in p]
def dat_z(x, y): return float(L.cao(x, y))
tro = []
for _ in range(520):
    p = V[r.integers(len(V))]+r.uniform(-5, 5, 2); tro.append(cm(p[0], p[1], dat_z(*p)+4)+[round(float(r.uniform(.018, .036)), 4)])
am = []
_, _, goc, dau = L.ben(); g = (goc+dau)/2; am.append(dict(ten='Am_CauTau', tep='AMB_Lang_CauTau_Loop', vt=cm(g[0], g[1], L.CAU_TAU['san']), trong=1200, tat=2500))
for ma in ('hiephoi', 'nguyen', 'kho'): t = L.nha(ma)['tam']; am.append(dict(ten='Am_Gio_'+ma, tep='AMB_Lang_GioNha_Loop', vt=cm(t[0], t[1], dat_z(*t)+3), trong=500, tat=900))
for i, p in enumerate(q for q in json.load(open(L.BT+'de-xuat/placements_lang_do.json', encoding='utf-8')) if q['asset'] == 'SM_LangDo_BienHieu'): am.append(dict(ten='Am_BienHieu_%d' % (i+1), tep='AMB_Lang_BienHieu_Loop', vt=[p['x'], p['y'], p['z']], trong=200, tat=1400))
suong = [dict(vt=cm(x, y, dat_z(x, y)), ti_le=s) for x, y, s in ((-28, 165, 5.), (-26, 186, 5.), (-45, 142, 4.4))]
toi = []      # tầng trệt kín mái: phơi sáng riêng để không tối đen
for ma in ('hiephoi', 'quanruou', 'quanan', 'thapcanh'): b = L.nha(ma); g = L.luoi_nha(b); s = float(L.cao(g[:, 0], g[:, 1]).max())+.15; toi.append(dict(ten='PPV_Toi_'+ma, vt=cm(*b['tam'], s+1.45), nua=[(b['w']/2-.5)*100, (b['d']/2-.5)*100, 145], yaw=math.degrees(math.atan2(b['t'][1], b['t'][0]))))
json.dump(dict(tro=tro, am=am, suong=suong, toi=toi), open(L.BT+'lang_khong_khi.json', 'w', encoding='utf-8'), ensure_ascii=False); print(len(tro), [a['ten'] for a in am], suong)
# mặt phố không có va chạm (người đi trên địa hình), nên game nhận đá lát theo khoảng cách tới tim phố
with open(L.DVK+'/game/DaoVongKiem/Source/DaoVongKiem/DVKLangGround.inl', 'w', encoding='utf-8', newline='\n') as f:
    f.write('// Sinh bởi pipeline/lang/khong_khi.py từ bo_cuc.py. Đừng sửa tay. x, y, bán kính (cm)\nstatic const float GDVKPaved[][3] = {\n'+''.join('\t{ %.0f.f, %.0f.f, %.0f.f },\n' % (x*100, y*100, q*100) for x, y, q in [(*p, L.RONG_PHO/2) for p in L.min_(L.PHO, 16)]+[L.CHO])+'};\n')
