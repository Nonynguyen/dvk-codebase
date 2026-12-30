# -*- coding: utf-8 -*-
"""Tạo kế hoạch cho pipeline/ue_final/trong_game.py. python ke_hoach.py <thư mục ảnh> <ra.json> <cảnh[,cảnh]> <kiểu[,kiểu]> [do]
Kiểu: goc phun dam bao suong tanh, hoặc set (bão, giữ chớp). "do": thêm một lượt đo khung hình 4 giây cho mỗi ảnh."""
import sys, json, os
G = os.path.dirname(os.path.abspath(__file__)); O, RA, CANH, KIEU = sys.argv[1:5]; DO = 'do' in sys.argv[5:]; b = []
NHA = dict(quanruou=[-1794, 8819, 940, 11], hiephoi=[8463, 2587, 950, 107])      # tâm vùng tối trong nhà (lang_khong_khi.json)
for c in CANH.split(','):
    if c == 'nguoi': v = dict(nguoi=dict(vt='P12', yaw=-20, pitch=-8), an_nguoi=False)
    elif c in NHA: x = NHA[c]; v = dict(nguoi=dict(vt=x[:3], yaw=x[3], pitch=-6), an_nguoi=False)
    elif c.startswith('P'): p, y = c.split(':'); v = dict(nguoi=dict(vt=p, yaw=float(y), pitch=-6), an_nguoi=False)
    else: J = json.load(open(G+'/../mockup/du_lieu/%s.json' % c)); n = J['nguoi']; v = dict(nguoi=dict(vt=n, yaw=J['yaw'], pitch=0), cam=J['vt']+[J['pitch'], J['yaw'], J['fov']])
    for i, k in enumerate(KIEU.split(',')):
        q = dict(v) if i == 0 else {}; q['lenh'] = ['dvk.ThoiTiet bao 1', 'dvk.Set 1'] if k == 'set' else ['dvk.Set 0', 'dvk.ThoiTiet %s 1' % k]; q['cho'] = 6 if i == 0 else 4; b.append(q)
        if DO: b.append(dict(cho=.5, do=dict(ten='tt_%s_%s' % (c.replace(':', '_'), k), s=4)))
        b.append(dict(cho=.1, anh=os.path.join(O, '%s_%s.png' % (c.replace(':', '_'), k)).replace('\\', '/')))
json.dump(dict(buoc=b, toi_da_s=190, ket_qua=RA.replace('.json', '_kq.json')), open(RA, 'w', encoding='utf-8'), ensure_ascii=False, indent=1); print(len(b), 'bước')
