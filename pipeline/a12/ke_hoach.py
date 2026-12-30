# -*- coding: utf-8 -*-
"""python ke_hoach.py <ten> <thu muc anh>  -> pipeline/a12/kh_<ten>.json"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import json, sys
ten, ra = sys.argv[1:3]; ra = ra.rstrip('/')+'/'; CU = DVK+'/Luu_tu_nhap/_truoc_ao_tamgiac/T_%s_ORM.png'; KN = DVK+'/models/nhan-vat/textures/Knight/T_%s_ORM.png'
TT = dict(sun_xoay=[-40, -120], sun=dict(intensity=3, light_color=[255, 255, 255]), troi=dict(intensity=3, light_color=[255, 255, 255]), suong=dict(fog_density=0), suong_2=dict(fog_density=0),
          hau_ky=dict(auto_exposure_bias=0, color_saturation=[1, 1, 1, 1], color_contrast=[1, 1, 1, 1], white_temp=6500, vignette_intensity=0, bloom_intensity=0), vom_troi=dict(Toi=[.2, .2, .2, 1], Sang=[.5, .5, .5, 1], Chan=[.35, .35, .35, 1], Am=[0, 0, 0, 1]))
GOC = json.load(open(DVK+'/pipeline/ue_final/anh_sang.json', encoding='utf-8'))
M = {'truoc': dict(az=12, el=2, xa=930, fov=26), 'sau': dict(az=195, el=4, xa=930, fov=26), 'vai': dict(xuong='pauldron_r', lech=[0, 0, 0], az=150, el=8, xa=190, fov=25),
     'mat': dict(xuong='head', lech=[0, 0, 4], az=20, el=0, xa=120, fov=22), 'lung': dict(xuong='chest', lech=[0, 0, 8], az=178, el=5, xa=230, fov=24), 'vai_vay': dict(xuong='thigh_l', lech=[0, 0, -35], az=-150, el=0, xa=300, fov=26),
     'giap': dict(xuong='spine_02', lech=[0, 0, 2], az=8, el=0, xa=180, fov=24), 'canh_chim': dict(xuong='upperarm_r', lech=[-4, 6, -6], az=140, el=5, xa=120, fov=24),
     'tay': dict(xuong='hand_r', lech=[0, 0, -5], az=75, el=15, xa=110, fov=20), 'giay': dict(xuong='ball_r', lech=[0, 8, 4], az=15, el=12, xa=170, fov=22)}
P14 = dict(vt='P14', yaw=100-25); b = []
def a(t, may, cho=1.5, **k): b.append(dict(k, may=M[may], cho=cho, anh=ra+t+'.png'))
if ten == 'hien_trang':
    b.append(dict(nguoi=P14, cho=5)); [a('ngoai_'+m, m, 2) for m in ('truoc', 'sau', 'vai', 'mat', 'lung', 'vai_vay', 'giap', 'canh_chim')]
    b.append(dict(sang=TT, cho=4)); [a('trungtinh_'+m, m) for m in M]
elif ten == 'ao':
    R = dict(TT, sun=dict(intensity=0)); b.append(dict(nguoi=P14, sang=R, cho=6)); [a('ram_moi_'+m, m) for m in ('tay', 'giay')]
    b.append(dict(tex={s: dict(ORM=CU % s) for s in ('ArmorUpper', 'ArmorLower', 'PK')}, cho=3)); [a('ram_cu_'+m, m) for m in ('tay', 'giay')]
    b.append(dict(tex={s: dict(ORM=KN % s) for s in ('ArmorUpper', 'ArmorLower', 'PK')}, cho=3)); [a('ram_moitam_'+m, m) for m in ('tay', 'giay')]      # đối chứng: nạp tạm ORM mới phải giống asset
if ten == 'thu':
    V = sys.argv[3].rstrip('/')+'/T_Cloth_%s.png'; b.append(dict(nguoi=P14, tex=dict(Cloth={k: V % k for k in ('BC', 'ORM')}), so=dict(Cloth=dict(XuyenSang=.3)), cho=6)); a('v30_truoc', 'truoc', 2); a('v30_vay', 'vai_vay')
    for i, x in enumerate((1, .5, .25)): b.append(dict(so=dict(Head=dict(CuongDoSSS=x), Body=dict(CuongDoSSS=x)), cho=1)); a('sss%d_mat' % i, 'mat'); a('sss%d_giap' % i, 'giap'); a('sss%d_lung' % i, 'lung')
    b.append(dict(so=dict(Cloth=dict(XuyenSang=.6)), cho=1)); a('v60_truoc', 'truoc'); a('v60_vay', 'vai_vay'); b.append(dict(sang=TT, cho=4)); a('v60_tt_vay', 'vai_vay'); a('v60_tt_truoc', 'truoc'); a('v60_tt_sau', 'sau')
    R = dict(TT, sun=dict(intensity=0)); b.append(dict(sang=R, cho=4)); [a('ram_moi_'+m, m) for m in ('tay', 'giay')]; b.append(dict(tex={s: dict(ORM=CU % s) for s in ('ArmorUpper', 'ArmorLower', 'PK')}, cho=3)); [a('ram_cu_'+m, m) for m in ('tay', 'giay')]
if ten == 'cuoi':
    b.append(dict(nguoi=P14, cho=6)); [a('ngoai_'+m, m, 2 if m == 'truoc' else 1.2) for m in ('truoc', 'sau', 'vai', 'mat', 'lung', 'vai_vay', 'giap', 'canh_chim')]
    b.append(dict(sang=TT, cho=4)); [a('trungtinh_'+m, m, 1.2) for m in ('truoc', 'sau', 'vai', 'mat', 'lung', 'vai_vay', 'giap', 'canh_chim')]
if ten == 'do':
    C = sys.argv[3].rstrip('/')+'/ctl/%s_%d.png'; BO = ('ArmorUpper', 'ArmorLower', 'PK'); GB = ['r.BufferVisualizationTarget AmbientOcclusion', 'ShowFlag.VisualizeBuffer 1']
    M['moi'] = dict(xuong='head', lech=[8, 0, -3], az=0, el=0, xa=70, fov=12); M['moi_nghieng'] = dict(M['moi'], az=35); b.append(dict(nguoi=P14, dung=True, cho=6)); a('moi_ngoai', 'moi'); a('mat_ngoai', 'mat')
    for n, x in (('tren', [-75, -105]), ('trai', [-15, -30]), ('phai', [-15, -180])): b.append(dict(sang=dict(TT, sun_xoay=x), cho=2.5)); a('moi_'+n, 'moi'); a('mat_'+n, 'mat')
    b.append(dict(tex=dict(Head=dict(N=sys.argv[3].rstrip('/')+'/dau/T_Head_N.png')), cho=2)); a('diu_phai', 'moi')
    for n, x in (('trai', [-15, -30]), ('tren', [-75, -105])): b.append(dict(sang=dict(TT, sun_xoay=x), cho=2.5)); a('diu_'+n, 'moi')
    b.append(dict(tex=dict(Head=None), cho=1))
    b.append(dict(sang=dict(TT, sun=dict(intensity=0)), dung=True, cho=4))
    for k, tx in (('moi', None), ('cu', {s: dict(ORM=CU % s) for s in BO}), ('moitam', {s: dict(ORM=KN % s) for s in BO}), ('ao0', {s: dict(ORM=C % (s, 0)) for s in BO}), ('ao1', {s: dict(ORM=C % (s, 255)) for s in BO})):
        b.append(dict(tex=tx or {}, cho=2.5)); [a('ram_%s_%s' % (k, m), m, 1.2) for m in ('tay', 'giay')]
        b.append(dict(lenh=GB, cho=.6)); [a('gb_%s_%s' % (k, m), m, .8) for m in ('tay', 'giay')]; b.append(dict(lenh=['ShowFlag.VisualizeBuffer 0'], cho=.5))
if ten == 'nham':
    b.append(dict(nguoi=P14, cho=6)); [a('nham_doi_'+m, m, 1.5) for m in ('giap', 'lung')]
if ten == 'da':
    M['ban'] = dict(xuong='chest', lech=[0, 0, 22], az=20, el=5, xa=210, fov=26); ys = json.load(open(DVK+'/pipeline/ue_final/anh_sang.json', encoding='utf-8'))['sun_xoay'][1]
    CHO = (('p14', P14), ('rung', dict(vt=[-16200, -16800, 200], yaw=ys+180+35)), ('rung2', dict(vt=[-15600, -16500, 200], yaw=ys+180-40)))
    for t, n in CHO:
        b.append(dict(nguoi=n, dung=True, ssp={}, so=dict(Head=dict(CuongDoSSS=1), Body=dict(CuongDoSSS=1)), cho=6)); a(t+'_100', 'ban', 1)
        for x in (.4, .25, .12): b.append(dict(so=dict(Head=dict(CuongDoSSS=x), Body=dict(CuongDoSSS=x)), cho=.8)); a('%s_%03d' % (t, x*100), 'ban', 1)
        b.append(dict(ssp=dict(mean_free_path_distance=.35), so=dict(Head=dict(CuongDoSSS=1), Body=dict(CuongDoSSS=1)), cho=1.5)); a(t+'_mfp', 'ban', 1); b.append(dict(so=dict(Head=dict(CuongDoSSS=.5), Body=dict(CuongDoSSS=.5)), cho=.8)); a(t+'_mfp050', 'ban', 1); b.append(dict(ssp=dict(mean_free_path_distance=1.2), cho=1))
if ten == 'ab':
    GB = ['r.BufferVisualizationTarget AmbientOcclusion', 'ShowFlag.VisualizeBuffer 1']; GH = ['ShowFlag.VisualizeBuffer 0']; M['canh'] = dict(az=180, el=8, xa=420, fov=75, lech=[0, 0, 40]); M['lung_xa'] = dict(az=195, el=4, xa=420, fov=26); YAW = {}
    import csv; TU = list(csv.DictReader(open(DVK+'/kit/reference/route.csv', encoding='utf-8-sig')))
    import math
    for i, r in enumerate(TU):      # nhìn theo hướng đi tới điểm kế
        q, z = (TU[i], TU[i+1]) if i+1 < len(TU) else (TU[i-1], TU[i]); YAW[r['id']] = math.degrees(math.atan2(float(z['ue_y_cm'])-float(q['ue_y_cm']), float(z['ue_x_cm'])-float(q['ue_x_cm'])))
    b.append(dict(cho_shader=1, lenh=['t.MaxFPS 0', 'r.VSync 0'], cho=2)); 
    for v in ('P06', 'P14', 'P18'):
        b.append(dict(nguoi=dict(vt=v, yaw=YAW[v]), cho=7)); b.append(dict(cho_shader=1, cho=3))
        if v != 'P18': b.append(dict(may=M['canh'], cho=5, do_ms=20, csv=ra+v+'.csv'))
        b.append(dict(dung=True, cho=.3)); a(v, 'canh', 2); b.append(dict(lenh=GB, cho=.6)); a('gb_'+v, 'canh', .8); b.append(dict(lenh=GH, dung=False, cho=.3))
    b.append(dict(nguoi=P14, dung=True, cho=6)); b.append(dict(cho_shader=1, cho=2)); [a('nang_'+m, m, 1.2) for m in ('truoc', 'giap', 'lung', 'lung_xa')]
    b.append(dict(sang=dict(TT, sun=dict(intensity=0)), cho=4)); [a('ram_'+m, m, 1.2) for m in ('truoc', 'giap', 'lung', 'lung_xa', 'tay', 'giay')]
    b.append(dict(lenh=GB, cho=.6)); [a('gb_'+m, m, .8) for m in ('giap', 'lung_xa', 'tay')]
if ten in ('ms', 'ms_ao'):      # chỉ đo khung; ms_ao thêm phép ép AO giáp 0 và 1 (tham số 3: thư mục có ctl/)
    b.append(dict(cho_shader=1, lenh=['t.MaxFPS 0', 'r.VSync 0'], cho=2)); M['canh'] = dict(az=180, el=8, xa=420, fov=75, lech=[0, 0, 40])
    for v, y in (('P06', None), ('P14', None)):
        import csv, math
        TU = list(csv.DictReader(open(DVK+'/kit/reference/route.csv', encoding='utf-8-sig'))); i = [r['id'] for r in TU].index(v); q, z = TU[i], TU[i+1]; y = math.degrees(math.atan2(float(z['ue_y_cm'])-float(q['ue_y_cm']), float(z['ue_x_cm'])-float(q['ue_x_cm'])))
        b.append(dict(nguoi=dict(vt=v, yaw=y), cho=8)); b.append(dict(may=M['canh'], cho=4, do_ms=20, csv=ra+v+'.csv'))
    if ten == 'ms_ao':
        b.append(dict(nguoi=P14, dung=True, sang=dict(TT, sun=dict(intensity=0)), cho=5))
        for k in (0, 255): b.append(dict(tex={s: dict(ORM=sys.argv[3].rstrip('/')+'/ctl/%s_%d.png' % (s, k)) for s in ('ArmorUpper', 'ArmorLower', 'PK')}, cho=2.5)); [a('ao%d_%s' % (k, m), m, 1.2) for m in ('giay', 'giap')]
if ten == 'vai2':
    b.append(dict(nguoi=P14, cho=6)); [a('ngoai_'+m, m, 1.2) for m in ('truoc', 'sau', 'vai_vay', 'giap', 'lung')]; b.append(dict(sang=TT, cho=4)); [a('trungtinh_'+m, m, 1.2) for m in ('truoc', 'sau', 'vai_vay')]
p = DVK+'/pipeline/a12/kh_%s.json' % ten; json.dump(dict(buoc=b, cho_dau=8, toi_da_s=190, lenh=['r.Streaming.FullyLoadUsedTextures 1', 'DisableAllScreenMessages']), open(p, 'w', encoding='utf-8')); print(p, len(b))
