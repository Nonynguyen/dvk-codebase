# -*- coding: utf-8 -*-
"""Sinh kế hoạch cho trong_game.py. python ke_hoach.py phoi_sang | the | kiem  -> ket_qua/kh_<tên>.json
python ke_hoach.py chon [--ghi]: đọc ảnh phoi_sang, chọn giới hạn phơi sáng dưới; --ghi thì ghi vào anh_sang.json."""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import json, sys, os; sys.stdout.reconfigure(encoding="utf-8")
D = os.path.dirname(os.path.abspath(__file__)).replace('\\', '/'); R = DVK+'/kit/reports/'; TAM = R+'A21/01/phoi_sang/'
G = {'P01': ([-14600, -16200], -4), 'P06': ([-13400, -5600], -4), 'P10': ([0, 0], -5), 'P14': ([0, 0], 1), 'P18': ([0, 0], 2)}
MUC = [0, .06, .1, .15, .2]          # cd/m2 (du an khong bat ExtendDefaultLuminanceRange nen KHONG phai EV100); 0 = khong gioi han, giong -0,6 cu
def ng(vt, nhin=None, pitch=-4, **k): return dict(k, vt=vt, pitch=pitch, **({'nhin': nhin} if nhin else {}))
def goc(n, **k): return ng(n, *G[n], **k)
def phoi_sang():
    """P06 chụp thêm lúc nhân vật quay mặt về máy (P06m): đúng trường hợp mặt và ngực cháy trắng."""
    b = [dict(nguoi=goc('P10'), cho=5)]
    for m in MUC:
        b.append(dict(sang=dict(hau_ky=dict(auto_exposure_min_brightness=m)), nguoi=goc('P10'), cho=1.5))
        for n in ('P10', 'P14', 'P18', 'P01', 'P06'): b.append(dict(nguoi=goc(n), cho=3.2, anh=TAM+'%s_%s.png' % (n, m)))
        b.append(dict(nguoi=goc('P06', xoay=200), cho=2, anh=TAM+'P06m_%s.png' % m))
    return dict(buoc=b, cho_dau=8, toi_da_s=170)
TREN_CAO = [-11500, 1500, 5500, -50, -20, 75]
def rung():
    """Thử vùng hậu kỳ rừng (P06, P06m) và nén vùng sáng chung cho da dưới nắng trực diện (P14m)."""
    b = [dict(nguoi=goc('P06'), cho=5)]; h, s_, m = 'local_exposure_highlight_contrast_scale', 'local_exposure_shadow_contrast_scale', 'auto_exposure_min_brightness'
    for i, (a, c, d) in enumerate(((0, 1, 1), (.06, .7, .8), (.06, .5, .7), (.08, .5, .6))):
        b.append(dict(sang=dict(vung_rung=dict(hau_ky={m: a, h: c, s_: d})), nguoi=goc('P06'), cho=3.5, anh=TAM+'r%d_P06.png' % i)); b.append(dict(nguoi=goc('P06', xoay=200), cho=2, anh=TAM+'r%d_P06m.png' % i))
    for i, c in enumerate((1, .8, .6)):
        b.append(dict(sang=dict(hau_ky={h: c}), nguoi=goc('P10'), cho=3.5, anh=TAM+'c%d_P10.png' % i)); b.append(dict(nguoi=ng('P14', yaw=280, pitch=-3, xoay=100), cho=3.5, anh=TAM+'c%d_P14m.png' % i)); b.append(dict(nguoi=goc('P14'), cho=3, anh=TAM+'c%d_P14.png' % i))
    return dict(buoc=b, cho_dau=8, toi_da_s=170)
def fps():
    """Thử TỪNG thay đổi một so với nền, ở P06, 1920x1080, đứng yên 4 s mỗi cấu hình; sau mỗi thử trả về như cũ. CSV có thời gian từng lượt vẽ GPU."""
    CAY, CO = ('SM_Tree',), ('SM_Grass', 'SM_Fern', 'SM_Bush')
    N0 = dict(nhom=[[CAY, dict(wpo=12000, bong='AUTO')], [CO, dict(wpo=5000, cull=[9000, 11000])]], lenh=['r.Shadow.Virtual.SMRT.RayCountDirectional 7', 'r.Shadow.Virtual.ResolutionLodBiasDirectional 0', 'r.Lumen.ScreenProbeGather.DownsampleFactor 16', 'r.VolumetricFog.GridPixelSize 8', 'r.ShadowQuality 5'])
    CH = [('nen', {}), ('cay_gio45', dict(nhom=[[CAY, dict(wpo=4500)]])), ('cay_bong_cung', dict(nhom=[[CAY, dict(bong='RIGID')]])), ('cay_bong_tinh', dict(nhom=[[CAY, dict(bong='STATIC')]])), ('co_gio25', dict(nhom=[[CO, dict(wpo=2500)]])), ('co_tam70', dict(nhom=[[CO, dict(cull=[5500, 7000])]])),
          ('tia_bong4', dict(lenh=['r.Shadow.Virtual.SMRT.RayCountDirectional 4'])), ('bong_mem_hon', dict(lenh=['r.Shadow.Virtual.ResolutionLodBiasDirectional 0.5'])), ('lumen24', dict(lenh=['r.Lumen.ScreenProbeGather.DownsampleFactor 24'])), ('suong16', dict(lenh=['r.VolumetricFog.GridPixelSize 16'])),
          ('gop', dict(nhom=[[CAY, dict(wpo=4500, bong='RIGID')], [CO, dict(wpo=2500, cull=[7000, 9000])]], lenh=['r.Shadow.Virtual.SMRT.RayCountDirectional 5'])), ('nen_lai', {})]
    b = [dict(nguoi=goc('P06'), cho=10)]
    for n, c in CH: b.append(dict(N0, cho=.2)); b.append(dict(c, cho=2.5, do=dict(ten='fps_'+n, s=4))); b.append(dict(cho=.1, anh=TAM+'fps_%s.png' % n))
    return dict(buoc=b, cho_dau=10, toi_da_s=200, ket_qua=D+'/ket_qua/do_fps.json')
def huong(p, q, f):
    import math
    d = [b-a for a, b in zip(p, q)]; return list(p)+[math.degrees(math.atan2(d[2], math.hypot(d[0], d[1]))), math.degrees(math.atan2(d[1], d[0])), f]
def a20():
    """Ảnh gần và xa của cổng, cây, vũ khí; thử đổi rêu riêng ở MI cổng; va chạm rễ."""
    O = R+'A20/01/'; b = [dict(nguoi=ng('P14', yaw=60), an_nguoi=True, cho=5)]
    def a(p, cho=3.5, **k): b.append(dict(k, cho=cho, anh=p))
    a(O+'cong_xa.png', cam=huong([-7200, -300, 1250], [-3300, 0, 1500], 50)); G2 = huong([-4250, 420, 1420], [-3350, -150, 1480], 65)
    a(O+'cong_gan.png', cam=G2); a(O+'cong_can_chan.png', cam=huong([-3800, 180, 1320], [-3400, 330, 1280], 55))
    for i, m in enumerate((0, 1, 2.2)): a(O+'reu_cong_%d.png' % i, cam=huong([-4900, 500, 1500], [-3300, -50, 1560], 75), doi_mi=dict(MI_CastleGate_Masonry=dict(MossAmount=m), MI_CastleGate_Trim=dict(MossAmount=m)), cho=2)
    b.append(dict(doi_mi=dict(MI_CastleGate_Masonry=dict(MossAmount=1), MI_CastleGate_Trim=dict(MossAmount=1)), cho=.3))
    a(O+'cay_xa.png', cam=huong([-7900, -3300, 1100], [-7010, -5360, 1400], 65)); a(O+'cay_gan.png', cam=huong([-7150, -4870, 1010], [-7010, -5300, 960], 60)); a(O+'la_nguoc_sang.png', cam=huong([-7100, -5700, 1050], [-7000, -4900, 1700], 60))
    a(O+'vu_khi_xa.png', cam=huong([-7300, 2500, 1160], [-7600, 3800, 1010], 60)); a(O+'vu_khi_gan.png', cam=huong([-7640, 3440, 1075], [-7720, 3304, 1045], 50)); a(O+'vu_khi_giao.png', cam=huong([-7330, 3950, 1120], [-7203, 3798, 1090], 60))
    a(O+'nen_duong_dong.png', cam=huong([-7900, 2100, 1250], [-7000, 3000, 990], 70))
    V = R+'A18/03/'; b.append(dict(an_nguoi=False, cho=.2))
    a(V+'goc_cay_va_cham.png', cam=huong([-7300, -4830, 1040], [-7010, -5360, 960], 65), lenh=['ShowFlag.Collision 1']); b.append(dict(lenh=['ShowFlag.Collision 0'], cho=.3))
    return dict(buoc=b, cho_dau=8, toi_da_s=170)
def gio():
    """Hai loạt 4 ảnh cách nhau khoảng 1 s, máy đứng yên: gốc cây, chân cỏ phải đứng yên, ngọn và lá di chuyển."""
    O = R+'A21/02/gio/'; b = [dict(nguoi=ng('P14', yaw=60), an_nguoi=True, cho=5)]
    for n, c in (('cay', huong([-7750, -3900, 1050], [-7010, -5360, 1450], 80)), ('co', huong([-7420, 3230, 1050], [-7600, 3560, 1010], 55))):
        for i in range(4): b.append(dict(cam=c, cho=4 if i == 0 else .3, anh=O+'%s_%d.png' % (n, i)))
    return dict(buoc=b, cho_dau=8, toi_da_s=120)
def hinh():
    """Bằng chứng hình học, số lượng, va chạm cho A16-A19 (không chấm ánh sáng)."""
    b = [dict(nguoi=goc('P10'), cho=5)]
    def a(p, cho=3, **k): b.append(dict(k, cho=cho, anh=R+p))
    a('A16/03/P04_khe_cay_bien.png', nguoi=ng('P04', yaw=237, pitch=-3), cho=4); a('A16/03/P01_bien.png', nguoi=ng('P01', yaw=210, pitch=-3), cho=4)
    a('A17/03/P10_thap_cong.png', nguoi=goc('P10'), cho=4); a('A17/03/qua_cong_P17.png', nguoi=ng('P16', [-3300, -600], 2)); a('A17/03/trong_san_nhin_ra.png', nguoi=ng('P18', [-4000, 0], -2)); a('A17/03/P18_san.png', nguoi=goc('P18'))
    a('A17/03/sat_vom.png', cam=huong([-3620, 60, 1330], [-3300, -160, 1700], 80)); a('A17/03/chan_tuong.png', cam=huong([-3900, 1350, 1330], [-3300, 900, 1260], 70)); a('A17/03/may_choi_sat_vom.png', nguoi=dict(vt=[-3300, 120, 1200], yaw=0, pitch=4)); a('A17/03/may_choi_sat_tru.png', nguoi=dict(vt=[-3560, 330, 1200], yaw=20, pitch=0))
    a('A18/03/P06_nguoc_sang.png', nguoi=ng('P06', yaw=100, pitch=4), cho=4); a('A18/03/P10_nguoc_sang.png', nguoi=ng('P10', yaw=100, pitch=4), cho=4)
    for i, (p, y) in enumerate((('P11', 300), ('P12', 105), ('P13', 60), ('P14', 135), ('P14', 280), ('P15', 150))): a('A19/03/di_%d_%s.png' % (i+1, p), nguoi=ng(p, yaw=y, pitch=-8), cho=3.5 if i == 0 else 2.5)
    a('A19/03/toan_dong_4K.png', cam=TREN_CAO, phong=2, an_nguoi=True, cho=5); b.append(dict(an_nguoi=False, cho=.1))
    a('A19/03/kiem_gi_canh_kiem_cam.png', nguoi=dict(vt=[-7760, 3390, 1010], yaw=-60, pitch=-10), cam=[-7600, 3140, 1130, -14, 128, 45], cho=4)
    c = ['ShowFlag.Collision 1']
    a('A18/03/va_cham_re_roi.png', nguoi=dict(vt=[-13344, -5224, 720], yaw=60, pitch=-20), lenh=c, cho=4); a('A18/03/va_cham_re_roi_can.png', cam=huong([-13344, -4930, 850], [-13344, -5224, 700], 65)); a('A18/03/va_cham_goc_cay.png', cam=huong([-7400, -4750, 1080], [-7010, -5360, 950], 65))
    a('A18/03/va_cham_duong_rung.png', nguoi=ng('P06', [-13400, -5600], -8), cho=4)
    for n in ('P01', 'P10', 'P18'): a('A16/03/va_cham_%s.png' % n, nguoi=goc(n), cho=3.5)
    return dict(buoc=b, cho_dau=8, toi_da_s=190)
def quay():
    """Quay máy quanh nhân vật dưới nắng ở P14 và gần bìa rừng, ba mức chặn phơi sáng của vùng đồng."""
    b = [dict(nguoi=goc('P14'), cho=5)]
    for m in (0, .4, .6):
        b.append(dict(sang=dict(vung_dong=dict(hau_ky=dict(auto_exposure_min_brightness=m))), cho=.1))
        for i, y in enumerate((60, 150, 240, 330)): b.append(dict(nguoi=ng('P14', yaw=y, pitch=-4, xoay=160), cho=3, anh=TAM+'q%s_P14_%d.png' % (m, i)))
        for i, y in enumerate((100, 280)): b.append(dict(nguoi=dict(vt=[-7000, 5400, 1000], yaw=y, pitch=-3, xoay=130), cho=3, anh=TAM+'q%s_bia_%d.png' % (m, i)))
    return dict(buoc=b, cho_dau=8, toi_da_s=130)
def bo_sung():
    """Bổ sung cho A17-A19 sau khi đổi vũ khí; kèm phép dò va chạm rễ bằng tia và ảnh kiểm chỗ ô caro."""
    b = [dict(nguoi=goc('P14'), cho=6), dict(do_re=True, cho=.5)]
    def a(p, cho=2.5, **k): b.append(dict(k, cho=cho, anh=R+p))
    a('A17/03/sat_vom.png', cam=huong([-3620, 60, 1330], [-3300, -160, 1700], 80)); a('A17/03/chan_tuong.png', cam=huong([-3900, 1350, 1330], [-3300, 900, 1260], 70)); a('A17/03/may_choi_sat_vom.png', nguoi=dict(vt=[-3300, 120, 1200], yaw=0, pitch=4)); a('A17/03/may_choi_sat_tru.png', nguoi=dict(vt=[-3560, 330, 1200], yaw=20, pitch=0))
    for i, (p, y) in enumerate((('P11', 300), ('P12', 105), ('P13', 60), ('P14', 135), ('P14', 280), ('P15', 330))): a('A19/03/di_%d_%s.png' % (i+1, p), nguoi=ng(p, yaw=y, pitch=-8), cho=3.5 if i == 0 else 2.5)
    a('A19/03/toan_dong_4K.png', cam=TREN_CAO, phong=2, an_nguoi=True, cho=4); b.append(dict(an_nguoi=False, cho=.1))
    a('A19/03/kiem_gi_canh_kiem_cam.png', nguoi=dict(vt=[-7760, 3390, 1010], yaw=-60, pitch=-10), cam=[-7600, 3140, 1130, -14, 128, 45], cho=3.5)
    a('A18/03/re_roi_dung_len.png', nguoi=dict(vt=[-13344, -5224, 720], yaw=60, pitch=-20), cho=5); a('A18/03/P06_duong.png', nguoi=goc('P06')); a('A18/03/P10_trang_co.png', nguoi=goc('P10'))
    return dict(buoc=b, cho_dau=8, toi_da_s=130, ket_qua=D+'/ket_qua/do_re.json')
def u367():
    """U3: P14 máy quay 8 hướng, nhân vật đứng yên quay mặt 160 độ, trước (tắt tác dụng vùng đồng) và sau, kèm khung không người để tách vùng nhân vật. U6: tầm mắt P11-P15. U7: ảnh rễ không bật va chạm."""
    V = R+'A21/02/u3/'; b = [dict(nguoi=goc('P14'), cho=5)]; m, h = 'auto_exposure_min_brightness', 'local_exposure_highlight_contrast_scale'; q = lambda y: ng('P14', yaw=y, pitch=-4, xoay=160)
    b.append(dict(sang=dict(vung_dong=dict(hau_ky={m: 0, h: 1})), nguoi=q(0), cho=2))
    for y in range(0, 360, 45): b.append(dict(nguoi=q(y), cho=2.8, anh=V+'truoc_%03d.png' % y))
    b.append(dict(sang=dict(vung_dong=json.load(open(D+'/anh_sang.json', encoding='utf-8'))['vung_dong']), nguoi=q(0), cho=2))
    for y in range(0, 360, 45): b.append(dict(nguoi=q(y), cho=2.8, anh=V+'sau_%03d.png' % y)); b.append(dict(an_nguoi=True, cho=.25, anh=V+'nen_%03d.png' % y)); b.append(dict(an_nguoi=False, cho=.05))
    for p, y in (('P11', 300), ('P12', 105), ('P13', 60), ('P13', 285), ('P15', 150), ('P15', 330)): b.append(dict(nguoi=ng(p, yaw=y, pitch=-6), cho=2.8, anh=R+'A19/03/mat_%s_%d.png' % (p, y)))
    b.append(dict(nguoi=dict(vt=[-13344, -5224, 720], yaw=60, pitch=-20), cho=4, anh=R+'A18/03/re_roi_dung_len.png'))
    return dict(buoc=b, cho_dau=8, toi_da_s=175)
def u3b():
    """U3 lượt 2: thử mức chặn phơi sáng và tương phản vùng tối của vung_dong; mức 0 = không chặn, mức 1 = bản 00:21."""
    M = [(0, 1, 1), (.4, .75, 1), (.25, .7, .8), (.25, .65, .6), (.18, .6, .7)]; V = R+'A21/03/thu/'
    k = ('auto_exposure_min_brightness', 'local_exposure_highlight_contrast_scale', 'local_exposure_shadow_contrast_scale'); G5 = [('P14', 135), ('P14', 180), ('P14', 225), ('P12', 86), ('P13', 48), ('P13', -94), ('P15', 180)]
    b = [dict(nguoi=ng('P11', yaw=117, pitch=-6), cho=4)]
    for p, y in G5:
        for i, m in enumerate(M): b.append(dict(sang=dict(vung_dong=dict(hau_ky=dict(zip(k, m)))), nguoi=ng(p, yaw=y, pitch=-4 if p == 'P14' else -6, **(dict(xoay=160) if p == 'P14' else {})), cho=2.6 if i else 3, anh=V+'%s_%d_m%d.png' % (p, y, i)))
        b += [dict(an_nguoi=True, cho=.25, anh=V+'%s_%d_nen.png' % (p, y)), dict(an_nguoi=False, cho=.05)]
    b.append(dict(sang=dict(vung_dong=dict(hau_ky=dict(zip(k, M[2]))))))
    return dict(buoc=b+u6()['buoc'], cho_dau=8, toi_da_s=190)
def cuoi():
    """Bản chốt: P14 đủ 8 hướng kèm khung không người, rồi P11-P15 hai chiều."""
    V = R+'A21/03/'; b = [dict(nguoi=ng('P14', yaw=0, pitch=-4, xoay=160), cho=7)]
    for y in range(0, 360, 45): b += [dict(nguoi=ng('P14', yaw=y, pitch=-4, xoay=160), cho=3, anh=V+'sau_%03d.png' % y), dict(an_nguoi=True, cho=.25, anh=V+'nen_%03d.png' % y), dict(an_nguoi=False, cho=.05)]
    return dict(buoc=b+u6()['buoc'], cho_dau=8, toi_da_s=150)
def u6():
    """U6: tầm mắt P11-P15, chiều đi (toi) và chiều về (lui) theo tuyến."""
    b = [dict(nguoi=goc('P10'), cho=6, anh=R+'A19/04/P10.png'), dict(nguoi=ng('P11', yaw=117, pitch=-6), cho=2)]
    for p, t, l in (('P11', 117, -90), ('P12', 86, -63), ('P13', 48, -94), ('P14', 0, -132), ('P15', -51, 180)):
        for k, y in (('toi', t), ('lui', l)): b.append(dict(nguoi=ng(p, yaw=y, pitch=-6), cho=3, anh=R+'A19/04/%s_%s.png' % (p, k)))
    return dict(buoc=b, cho_dau=8, toi_da_s=120)
def the():
    b = [dict(nguoi=goc('P01'), cho=5)]
    def a(p, cho=4.5, **k): b.append(dict(k, cho=cho, anh=R+p))
    for n in G: a('A21/01/%s.png' % n, nguoi=goc(n))
    a('A21/01/P18_back.png', nguoi=ng('P18', [-4000, 0], -2)); a('A21/01/P06_mat.png', nguoi=goc('P06', xoay=200), cho=2.5)
    a('A16/01/ue_v2/P01_bien.png', nguoi=ng('P01', yaw=210, pitch=-3)); a('A16/01/ue_v2/P04_khe_cay_bien.png', nguoi=ng('P04', yaw=237, pitch=-3))
    a('A18/01/ue_v2/P06_nguoc_sang.png', nguoi=ng('P06', yaw=100, pitch=4)); a('A18/01/ue_v2/P10_nguoc_sang.png', nguoi=ng('P10', yaw=100, pitch=4))
    for i, (p, y) in enumerate((('P14', 280), ('P14', 135), ('P13', 60), ('P11', 300), ('P12', 105), ('P15', 150))): a('A19/01/ue_v2/toan_dong_%s_%d.png' % (p, i+1), nguoi=ng(p, yaw=y, pitch=-9))
    a('A19/01/ue_v2/toan_dong_tren_cao.png', cam=TREN_CAO, phong=2)
    a('A19/01/ue_v2/so_kiem_gi_va_kiem_cam.png', nguoi=dict(vt=[-7760, 3390, 1010], yaw=-60, pitch=-10), cam=[-7600, 3140, 1130, -14, 128, 45], cho=5)
    for n in ('P01', 'P10', 'P18'): a('A16/01/ue_v2/va_cham_%s.png' % n, nguoi=goc(n), lenh=['ShowFlag.Collision 1'], cho=3.5)
    return dict(buoc=b, cho_dau=8, toi_da_s=170)
def kiem():
    t = dict(sun_xoay=[-45, -80], sun=dict(intensity=3, light_color=[255, 255, 255]), troi=dict(intensity=3, light_color=[255, 255, 255]), suong=dict(fog_density=0), suong_2=dict(fog_density=0),
             hau_ky=dict(auto_exposure_bias=0, color_saturation=[1, 1, 1, 1], color_contrast=[1, 1, 1, 1], white_temp=6500, vignette_intensity=0, bloom_intensity=0), vom_troi=dict(Toi=[.2, .2, .2, 1], Sang=[.5, .5, .5, 1], Chan=[.35, .35, .35, 1], Am=[0, 0, 0, 1]))
    b = [dict(sang=t, nguoi=ng('P14', yaw=100), lenh=['EnableCheats']+['summon /Script/Engine.StaticMeshActor']*16, cho=4), dict(thuoc=True, cho=2)]
    for i, (p, q, f) in enumerate((([20, 190, 70], [8, 0, 70], 55), ([20, -190, 70], [8, 0, 70], 55), ([30, 70, 20], [4, 0, 12], 45), ([15, 60, 95], [2, 0, 90], 40))): b.append(dict(cam_kiem=[p, q, f], cho=3, anh=R+'A07/01/ue_v2/kiem_thuoc_%d.png' % (i+1)))
    return dict(buoc=b, cho_dau=8, toi_da_s=120)
def chon(ghi):
    """Mức cao nhất mà P01, P10, P14, P18 đổi độ sáng dưới 2% so với hiện tại (-0,6); P06 và P06m để xem hiệu quả."""
    import numpy as np; from PIL import Image
    def doc(n, m): a = np.asarray(Image.open(TAM+'%s_%s.png' % (n, m)).convert('RGB').resize((960, 540)), float)/255; l = (a**2.2)@[.2126, .7152, .0722]; q = np.sort(l.ravel())[l.size//10:l.size*9//10]; return np.exp(np.log(q+1e-4).mean()), 100*(a[120:, 300:560].min(-1) > .88).mean()
    nen = {n: doc(n, MUC[0])[0] for n in G}; tot = MUC[0]; lien = True
    for m in MUC:
        d = {n: doc(n, m)[0]/nen[n]-1 for n in G}; ok = all(abs(d[n]) < .02 for n in ('P01', 'P10', 'P14', 'P18')); lien = lien and ok; tot = m if lien else tot
        print('min %5.1f ' % m, ' '.join('%s %+.1f%%' % (n, 100*x) for n, x in d.items()), '| P06m gần trắng %.2f%%' % doc('P06m', m)[1], 'giữ được P10' if ok else 'đổi cảnh ngoài P06')
    print('chọn', tot)
    if ghi:
        p = D+'/anh_sang.json'; P = json.load(open(p, encoding='utf-8')); P['hau_ky']['auto_exposure_min_brightness'] = tot; json.dump(P, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
if __name__ == '__main__':
    n = sys.argv[1]
    if n == 'chon': chon('--ghi' in sys.argv)
    else: p = D+'/ket_qua/kh_%s.json' % n; json.dump(globals()[n](), open(p, 'w', encoding='utf-8')); print(p)
