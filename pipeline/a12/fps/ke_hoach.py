import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import json, sys
CAY, CO, XA = ['SM_Tree_'], ['SM_Grass', 'SM_Fern', 'SM_Bush'], ['SM_TreeBG']; R = DVK+'/'; S = 'r.Shadow.'
BIEN = [S+'Virtual.ResolutionLodBiasDirectional', S+'RadiusThreshold', S+'Virtual.NonNanite.IncludeInCoarsePages', S+'Virtual.SMRT.RayCountDirectional', S+'Virtual.MaxPhysicalPages', S+'Virtual.Clipmap.WPODisableDistance.LodBias', 'r.VolumetricFog.GridPixelSize', 'r.Lumen.ScreenProbeGather.DownsampleFactor', 'r.Lumen.TraceMeshSDFs.Allow', 'r.TSR.History.ScreenPercentage', 'r.ScreenPercentage', 'r.ForceLODShadow', 'foliage.LODDistanceScale', 'r.Lumen.Reflections.DownsampleFactor', 'r.VolumetricCloud', 'r.Lumen.HardwareRayTracing', 'r.RayTracing', 'r.ShadowQuality']
def l(*a): return dict(lenh=list(a))
def n(d, **q): return dict(nhom=[[d, q]])
A = [('cay_bong_cung', n(CAY+XA, bong='RIGID')), ('cay_gio_40m', n(CAY+XA, wpo=4000)), ('co_gio_25m', n(CO, wpo=2500)), ('co_ve_70m', n(CO, cull=[5500, 7000])), ('cay_xa_khong_bong', n(XA, do_bong=False)), ('bong_bias_0', l(S+'Virtual.ResolutionLodBiasDirectional 0')), ('bong_nho_004', l(S+'RadiusThreshold 0.04'))]
B = [('khong_trang_tho', l(S+'Virtual.NonNanite.IncludeInCoarsePages 0')), ('bong_lod1', l('r.ForceLODShadow 1')), ('tia_bong_4', l(S+'Virtual.SMRT.RayCountDirectional 4')), ('suong_16', l('r.VolumetricFog.GridPixelSize 16')), ('lumen_24', l('r.Lumen.ScreenProbeGather.DownsampleFactor 24')), ('lumen_khong_sdf_luoi', l('r.Lumen.TraceMeshSDFs.Allow 0')), ('tsr_100', l('r.TSR.History.ScreenPercentage 100')), ('ty_le_67', l('r.ScreenPercentage 67'))]
def kh(ten, ds, **k):
    g = len(ds)//2; b = [('goc_1', {})]+ds[:g]+[('goc_2', {})]+ds[g:]+[('goc_3', {})]; b = [dict(ten=t, dung=2.5, di=7, **c) for t, c in b]
    if k.pop('profile', 0): b[0]['profile'] = True; b.insert(0, dict(ten='p06', tu=['P06', 0], dung=3, profile=True))
    d = dict(ten=ten, ra=R+'kit/reports/U1/01/so_do', bien=BIEN, tu=['P07', 1000], toi_da_s=180, buoc=b, **k); json.dump(d, open(R+'pipeline/a12/fps/kh_%s.json' % ten, 'w'), indent=1)
kh('thu1', A, profile=1); kh('thu2', B)

ANH = R+'kit/reports/U1/01/anh/'
def anh(t): return dict(anh={p: ANH+'%s_%s.png' % (t, p) for p in ('P03', 'P06', 'P10')})
def g2(a, *c): return dict(nhom=[[CAY+XA, a]], lenh=[S+'Virtual.ResolutionLodBiasDirectional %s' % x for x in c])
D_ = [('gio40_bias05', g2(dict(wpo=4000), -.5)), ('gio40_bias0', g2(dict(wpo=4000), 0)), ('cung_bias05', g2(dict(bong='RIGID'), -.5)), ('gio25', g2(dict(wpo=2500))), ('gio25_bias05', g2(dict(wpo=2500), -.5))]
kh('thu3', D_)
kh('anh1', [])
import json as J
b = [dict(ten='goc', on=3, **anh('goc')), dict(D_[0][1], ten='gio40_bias05', on=3, **anh('gio40_bias05')), dict(D_[1][1], ten='gio40_bias0', on=3, **anh('gio40_bias0')), dict(D_[2][1], ten='cung_bias05', on=3, **anh('cung_bias05')), dict(D_[4][1], ten='gio25_bias05', on=3, **anh('gio25_bias05')), dict(ten='goc_lai', on=3, **anh('goc_lai'))]
J.dump(dict(ten='anh1', ra=R+'kit/reports/U1/01/so_do', bien=BIEN, tu=['P03', 0], toi_da_s=185, buoc=b), open(R+'pipeline/a12/fps/kh_anh1.json', 'w'), indent=1)

def anh2(t):
    d = {}
    for p in ('P03', 'P06'):
        d[p] = ANH+'%s_%s.png' % (t, p)
        for i in range(1, 5): d['%s#%d' % (p, i)] = ANH+'chuoi/%s_%s_%d.png' % (t, p, i)
    return dict(anh=d)
C_ = [('a2_goc', {}), ('a2_cung', g2(dict(bong='RIGID'))), ('a2_bias05', l(S+'Virtual.ResolutionLodBiasDirectional -0.5')), ('a2_cung_bias1', g2(dict(bong='RIGID'), -1)), ('a2_cung_bias05', g2(dict(bong='RIGID'), -.5)), ('a2_goc_lai', {})]
J.dump(dict(ten='anh2', ra=R+'kit/reports/U1/01/so_do', bien=BIEN, tu=['P03', 0], toi_da_s=185, buoc=[dict(c, ten=t, on=4, **anh2(t)) for t, c in C_]), open(R+'pipeline/a12/fps/kh_anh2.json', 'w'), indent=1)
kh('thu4', [('cung', g2(dict(bong='RIGID'))), ('cung_bias1', g2(dict(bong='RIGID'), -1)), ('cung_bias05', g2(dict(bong='RIGID'), -.5)), ('cung_bias0', g2(dict(bong='RIGID'), 0))], on=4)
