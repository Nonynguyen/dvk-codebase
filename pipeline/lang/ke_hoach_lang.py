# -*- coding: utf-8 -*-
"""Kế hoạch chụp, đo cho pipeline/ue_final/trong_game.py. python ke_hoach_lang.py moc|sau <thư mục báo cáo từ gốc repo>
moc: trước khi có làng; sau: thêm ảnh ở phố, khu hội, 4 điểm ngắm. Hai loại đo cùng điểm, cùng góc để so được."""
import sys, os, json, math
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import bo_cuc as L
def nh(p, q, pitch=0): return dict(vt=[p[0]*100, p[1]*100, float(L.cao(*p[:2]))*100], yaw=math.degrees(math.atan2(q[1]-p[1], q[0]-p[0])), pitch=pitch)
CO = dict(P06=nh((-152, -64), (-134, -56), -4), P10=nh((-80, -52), (0, 0), 1), P14_thanh=nh((-70, 28), (0, 0), 1), P14_bien=nh((-70, 28), (-70+26, 28+97), 0), P14_lang=nh((-70, 28), (-45, 66.5), 0),
          CHO=nh((-52, 60), (-25, 76), 0), PHO_GIUA=nh((0, 80), (27, 75), 0), KHU_HOI=nh((69, 37), (76, 15), 2), BEN=nh((-25.2, 195.2), (-52.9, 91.8), 0))
def lap(kieu, bc):
    o = L.DVK+'/'+bc; giay = float(os.environ.get('GIAY', 32)); b = [dict(nguoi=CO['P10'], cho=6, lenh=['r.VSync 0', 't.MaxFPS 0'])]
    for n in os.environ.get('DIEM', '').split(',') if os.environ.get('DIEM') else CO: b += [dict(nguoi=CO[n], cho=8, do=dict(ten='lang_%s_%s' % (kieu, n), s=giay)), dict(cho=.2, anh='%s/%s_%s.png' % (o, kieu, n))]
    if kieu == 'sau':
        for k in L.NGAM:
            (x, y, z), q = L.ngam(k); d = math.hypot(q[0]-x, q[1]-y); b.append(dict(an_nguoi=True, cam=[x*100, y*100, z*100, math.degrees(math.atan2(q[2]-z, d)), math.degrees(math.atan2(q[1]-y, q[0]-x)), 80], cho=5, anh='%s/ngam_%s.png' % (o, k)))
    return dict(buoc=b, cho_dau=8, toi_da_s=3000, ket_qua='%s/do_%s.json' % (o, kieu))
if __name__ == '__main__':
    k, bc = sys.argv[1:3]; os.makedirs(L.DVK+'/'+bc, exist_ok=True); f = L.DVK+'/pipeline/ue_final/ket_qua/kh_lang_%s.json' % k; json.dump(lap(k, bc), open(f, 'w'), indent=1); print(f)
