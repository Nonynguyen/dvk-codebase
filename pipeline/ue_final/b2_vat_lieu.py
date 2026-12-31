# -*- coding: utf-8 -*-
"""Nhóm 2: vật liệu gốc và instance. Cần texture của b1. Công thức lấy nguyên từ READY.txt của Castle (A17), Island (A16, A18),
Weapons (A19), Hair (A13), Skin (A12). ss(a, b, x) trong mã được đổi thành smoothstep khi tạo node."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
for _m in ('dvk_bang', 'dvk_ue'): sys.modules.pop(_m, None)
sys.dont_write_bytecode = True
import unreal, dvk_bang as B
from dvk_ue import *
import l09_vat_lieu_ue as L9, l10_khong_khi_ue as L10, d03_vat_lieu_ue as D3

N = Nhom('b2_vat_lieu')
VER = 'm1|' + B.md5(os.path.abspath(__file__), B.THU_MUC+'/dvk_ue.py', B.L3.__file__, L9.__file__, L10.__file__, D3.__file__)     # sửa script thì vật liệu gốc tự dựng lại
MSM, BM = unreal.MaterialShadingModel, unreal.BlendMode
def khoi(ten):
    """None nếu bản hiện có còn mới."""
    if con_moi('%s/%s' % (MATDIR, ten), VER): N.bc['giu'] += 1; return None
    return VatLieu(N, ten)
def mau_dinh(v): return v.E(unreal.MaterialExpressionVertexColor)

# ------------------------------------------------------------------ nhân vật, kiếm, phụ kiện
def m_surface():
    v = khoi('M_Surface')
    if not v: return
    t = v.bo('', 'T_ArmorUpper'); s = 'DungTexture'; vc = mau_dinh(v)
    bc = v.cong_tac(s, (t['BC'], 'RGB'), v.E(unreal.MaterialExpressionConstant3Vector, constant=unreal.LinearColor(1, 1, 1, 1)), True)
    orm = v.cong_tac(s, (t['ORM'], 'RGB'), v.ma('return float3(1, R, M);', F3, R=v.so('Roughness', .5), M=v.so('Metallic', 0)), True)
    n = v.cong_tac(s, (t['N'], 'RGB'), v.E(unreal.MaterialExpressionConstant3Vector, constant=unreal.LinearColor(0, 0, 1, 1)), True)
    mv = v.cong_tac('MauDinh', v.ma('return pow(saturate(V), 2.2);', F3, V=vc), v.E(unreal.MaterialExpressionConstant3Vector, constant=unreal.LinearColor(1, 1, 1, 1)))
    c = v.ma('return C * T.rgb * V;', F3, C=bc, T=v.mau('Tint', (1, 1, 1)), V=mv)
    v.ra(c, P.MP_BASE_COLOR); v.ra(n, P.MP_NORMAL)
    v.ra(v.ma('return O.r;', F1, O=orm), P.MP_AMBIENT_OCCLUSION); v.ra(v.ma('return saturate(O.g + D);', F1, O=orm, D=v.so('CongNham', 0)), P.MP_ROUGHNESS); v.ra(v.ma('return O.b;', F1, O=orm), P.MP_METALLIC)
    v.ra(v.so('Specular', .5), P.MP_SPECULAR)
    v.ra(v.ma('return C * X;', F3, C=c, X=v.so('XuyenSang', .3)), P.MP_SUBSURFACE_COLOR)     # chỉ có tác dụng ở instance đổi sang Two Sided Foliage
    v.xong(VER, ('xuong', 'instance'))

def m_skin():
    v = khoi('M_Skin')
    if not v: return
    ssp = nap(MATDIR+'/SSP_Da') or AT.create_asset('SSP_Da', MATDIR, unreal.SubsurfaceProfile, unreal.SubsurfaceProfileFactory())    # [CHUA THU] tham số để mặc định của UE
    if ssp: EAL.save_loaded_asset(ssp, False)
    dat(v.m, shading_model=MSM.MSM_SUBSURFACE_PROFILE, subsurface_profile=ssp)
    t = v.bo('', 'T_Head'); sss = v.anh('SSS', 'T_Skin_SSS')
    v.ra(v.ma('return C * T.rgb;', F3, C=(t['BC'], 'RGB'), T=v.mau('Tint', (1, 1, 1))), P.MP_BASE_COLOR); v.ra((t['N'], 'RGB'), P.MP_NORMAL)
    v.ra((t['ORM'], 'R'), P.MP_AMBIENT_OCCLUSION); v.ra(v.ma('return saturate(R + D);', F1, R=(t['ORM'], 'G'), D=v.so('CongNham', 0)), P.MP_ROUGHNESS); v.ra(v.so('Specular', .45), P.MP_SPECULAR)
    v.ra(v.ma('return saturate(dot(S, K.rgb) * M);', F1, S=(sss, 'RGB'), K=v.mau('KenhSSS', (1, 0, 0)), M=v.so('CuongDoSSS', 1)), P.MP_OPACITY)
    v.xong(VER, ('xuong',))

def m_hair():
    v = khoi('M_Hair')
    if not v: return
    dat(v.m, blend_mode=BM.BLEND_MASKED, two_sided=True, opacity_mask_clip_value=.33)
    t = v.bo('', 'T_Hair'); vc = mau_dinh(v)
    v.ra(v.ma('return C * T.rgb * (.45 + .55*R) * (.84 + .36*G);', F3, C=(t['BC'], 'RGB'), T=v.mau('Tint', (1, 1, 1)), R=(vc, 'R'), G=(vc, 'G')), P.MP_BASE_COLOR)
    v.ra((t['BC'], 'A'), P.MP_OPACITY_MASK); v.ra((t['N'], 'RGB'), P.MP_NORMAL); v.ra((t['ORM'], 'R'), P.MP_AMBIENT_OCCLUSION); v.ra((t['ORM'], 'G'), P.MP_ROUGHNESS); v.ra(v.so('Specular', .4), P.MP_SPECULAR)
    v.xong(VER, ('xuong',))

# ------------------------------------------------------------------ thành (A17)
CASTLE = '''float n1 = N1 - .5, n2 = N2 - .5, n3 = N3 - .5;
float m = VC.r * Moss * (1 + .25*NW.x) + .50*(1 - O.r) + .55*n1 + 1.0*n2 + .55*n3 + .25*(MO.r - .49); m = ss(.29, .72, m);
float w = ss(.25, .95, VA + .4*n1);
'''
def m_castle():
    v = khoi('M_Castle')
    if not v: return
    u0 = v.uv(); um = v.nhan(u0, v.so('ReuUV', 3)); t = v.bo('', 'T_Masonry', chung=True); r = v.bo('Reu_', 'T_Moss', um, True); vc = mau_dinh(v)
    wp = v.E(unreal.MaterialExpressionWorldPosition); nw = v.E(unreal.MaterialExpressionVertexNormalWS)
    ch = dict(VC=vc, VA=(vc, 'A'), O=(t['ORM'], 'RGB'), MO=(r['ORM'], 'RGB'), NW=nw, N1=v.nhieu(wp, 'TanSo1', 60, 4), N2=v.nhieu(wp, 'TanSo2', 17, 6), N3=v.nhieu(wp, 'TanSo3', 600, 2), Moss=v.so('MossAmount', 1))
    c = v.ma(CASTLE+'''float3 c = BC * T.rgb * (lerp(.70, 1.22, VC.b) + .45*n3) * lerp(1, O.r, AOM);
float g = ss(.12, .95, VC.g + .35*n1 + .22*(1 - O.r)); c = lerp(c, c * float3(.30, .27, .22), Grime * g);
float3 cm = lerp(MC * float3(1.75, 1.40, .85), MC, ss(-.12, .16, n3)) * lerp(1.1, .6, VC.g); c = lerp(c, cm, .92*m);
return max(lerp(c, c*.5, Wet*w), 0);''', F3, BC=(t['BC'], 'RGB'), MC=(r['BC'], 'RGB'), T=v.mau('Tint', (1, 1, 1)), Grime=v.so('GrimeAmount', .72), Wet=v.so('Wetness', .42), AOM=v.so('AOVaoMau', 0), **ch)
    v.ra(c, P.MP_BASE_COLOR)
    v.ra(v.ma(CASTLE+'return lerp(O.g * lerp(1, .62, w), .93, m);', F1, **ch), P.MP_ROUGHNESS)
    v.ra(v.ma(CASTLE+'return normalize(lerp(NB, NM, .75*m));', F3, NB=(t['N'], 'RGB'), NM=(r['N'], 'RGB'), **ch), P.MP_NORMAL)
    v.ra((t['ORM'], 'R'), P.MP_AMBIENT_OCCLUSION); v.xong(VER, ('nanite', 'instance'))

# ------------------------------------------------------------------ đảo (A16, A18)
GIO = 'return A * (float3(0,1,0) * D * (.6 + .4*sin(T*2.1 + W.x*.05)) + float3(0,0,1) * .25*D * sin(T*3.3 + W.y*.09));'
def gio(v, vc): v.ra(v.ma(GIO, F3, A=(vc, 'A'), D=v.so('D', 0), T=v.E(unreal.MaterialExpressionTime), W=v.E(unreal.MaterialExpressionWorldPosition)), P.MP_WORLD_POSITION_OFFSET)
def m_nature(ten, goc, co_gio):
    v = khoi(ten)
    if not v: return
    um = v.nhan(v.uv(), v.so('ReuUV', 1.6)); t = v.bo('', goc, chung=True); r = v.bo('Reu_', 'T_Moss', um, True); vc = mau_dinh(v)
    w = v.ma('return ss(.30, .70, VR + (HM - HN)*.45);', F1, VR=(vc, 'R'), HM=(r['BC'], 'A'), HN=(t['BC'], 'A'))
    ao = v.ma('return lerp(A, B, W);', F1, A=(t['ORM'], 'R'), B=(r['ORM'], 'R'), W=w)
    v.ra(v.ma('return lerp(C, M, W) * T.rgb * (1 - .65*V.g) * (.75 + .5*V.b) * (.4 + .6*AO);', F3, C=(t['BC'], 'RGB'), M=(r['BC'], 'RGB'), W=w, T=v.mau('Tint', (1, 1, 1)), V=vc, AO=ao), P.MP_BASE_COLOR)
    v.ra(v.ma('return lerp(A, B, W);', F1, A=(t['ORM'], 'G'), B=(r['ORM'], 'G'), W=w), P.MP_ROUGHNESS)
    v.ra(v.ma('return normalize(lerp(A, B, W));', F3, A=(t['N'], 'RGB'), B=(r['N'], 'RGB'), W=w), P.MP_NORMAL); v.ra(ao, P.MP_AMBIENT_OCCLUSION)
    if co_gio: gio(v, vc)
    v.xong(VER, ('instance',) if co_gio else ('instance', 'nanite'))

LOP = ('Rung', 'Co', 'Bo', 'Da', 'Reu', 'Bun')
DAT_ = '''float bienthien = 1 - UV1.y;     // FBX lật V của mọi kênh UV khi vào UE
float w[6] = {1, VC.r, VC.b, VA, VA * bienthien * .74, VC.g}; float h6[6] = {C0.a, C1.a, C2.a, C3.a, C4.a, C5.a}; float f[6]; float h = h6[0]; f[0] = 1;
[unroll] for (int i = 1; i < 6; i++) { f[i] = ss(.30, .70, w[i] + (h6[i] - h) * 1.6 * min(w[i], 1 - w[i])); h = lerp(h, h6[i], f[i]); }
float3 o = O0; o = lerp(o, O1, f[1]); o = lerp(o, O2, f[2]); o = lerp(o, O3, f[3]); o = lerp(o, O4, f[4]); o = lerp(o, O5, f[5]);
float q = UV1.x*1.35 - h*.75, vung = ss(.22, .40, q) * Nuoc, am = ss(-.35, .30, q) * Nuoc;
'''
def m_ground():
    v = khoi('M_Ground')
    if not v: return
    tex = B.MI['MI_Ground'][1]; ch = dict(VC=mau_dinh(v), UV1=v.uv(1), Nuoc=v.so('Nuoc', 1)); ch['VA'] = (ch['VC'], 'A'); n = {}; u0 = v.uv()
    for i, (l, uv) in enumerate(zip(LOP, (1.5, 1.25, 1.1, .8, 1.6, 1.0))):
        t = v.bo(l+'_', tex[l+'_BC'][:-3], v.nhan(u0, v.so(l+'_UV', uv)), True); ch['C%d' % i] = (t['BC'], 'RGBA'); ch['O%d' % i] = (t['ORM'], 'RGB'); n['N%d' % i] = (t['N'], 'RGB')
    tron = lambda k, s: 'float3 r = %s0%s; ' % (k, s) + ' '.join('r = lerp(r, %s%d%s, f[%d]);' % (k, i, s, i) for i in range(1, 6))
    v.ra(v.ma(DAT_+tron('C', '.rgb')+' return r * T.rgb * (.72 + .56*bienthien) * (.35 + .65*o.r) * (1 - .38*am - .22*vung);', F3, T=v.mau('Tint', (1, 1, 1)), **ch), P.MP_BASE_COLOR)
    v.ra(v.ma(DAT_+tron('N', '')+' return normalize(lerp(r, float3(0,0,1), vung));', F3, **dict(ch, **n)), P.MP_NORMAL)
    v.ra(v.ma(DAT_+'return lerp(o.g * (1 - .45*am), .05, vung);', F1, **ch), P.MP_ROUGHNESS); v.ra(v.ma(DAT_+'return o.r;', F1, **ch), P.MP_AMBIENT_OCCLUSION)
    v.xong(VER, ('nanite',))

def m_foliage():
    v = khoi('M_Foliage')
    if not v: return
    dat(v.m, blend_mode=BM.BLEND_MASKED, two_sided=True, shading_model=MSM.MSM_TWO_SIDED_FOLIAGE, opacity_mask_clip_value=.33)
    t = v.bo('', 'T_Leaves'); vc = mau_dinh(v)
    c = v.ma('return C * T.rgb * (1 - Goc*V.g) * lerp(Lo, Hi, V.b);', F3, C=(t['BC'], 'RGB'), T=v.mau('Tint', (1, 1, 1)), V=vc, Goc=v.so('ToiGoc', .6), Lo=v.so('SangThap', .7), Hi=v.so('SangCao', 1.3))
    v.ra(c, P.MP_BASE_COLOR); v.ra(v.ma('return C * X;', F3, C=c, X=v.so('XuyenSang', .35)), P.MP_SUBSURFACE_COLOR); v.ra((t['BC'], 'A'), P.MP_OPACITY_MASK)
    v.ra((t['N'], 'RGB'), P.MP_NORMAL); v.ra((t['ORM'], 'R'), P.MP_AMBIENT_OCCLUSION); v.ra(v.so('Specular', .08), P.MP_SPECULAR)
    v.ra(v.ma('return lerp(R, K, S);', F1, R=(t['ORM'], 'G'), K=v.so('NhamRieng', .82), S=v.so('DungNhamRieng', 0)), P.MP_ROUGHNESS); gio(v, vc); v.xong(VER, ('instance',))

# ------------------------------------------------------------------ vũ khí bãi (A19)
def m_field():
    v = khoi('M_FieldWeapon')
    if not v: return
    t = v.bo('', 'T_FieldWeapons'); vc = mau_dinh(v); rnd = v.E(unreal.MaterialExpressionPerInstanceRandom); reu = v.ma('return R * .5 * K;', F1, R=(vc, 'R'), K=v.so('Reu', 1))
    v.ra(v.ma('return lerp(C * T.rgb * lerp(.90, 1.08, V.b) * (1 + (Rand - .5)*.12), M.rgb, W);', F3, C=(t['BC'], 'RGB'), T=v.mau('Tint', (1, 1, 1)), V=vc, Rand=rnd, M=v.mau('MauReu', (.055, .062, .021)), W=reu), P.MP_BASE_COLOR)    # MauReu = trung bình T_Moss_BC
    v.ra(v.ma('return M * (1 - W);', F1, M=(t['ORM'], 'B'), W=reu), P.MP_METALLIC); v.ra((t['ORM'], 'G'), P.MP_ROUGHNESS); v.ra((t['ORM'], 'R'), P.MP_AMBIENT_OCCLUSION); v.ra((t['N'], 'RGB'), P.MP_NORMAL)
    v.ra(v.ma('return A * (float3(0,1,0) * 6 * sin(T*2.1 + W.x*.05) + float3(0,0,1) * 4 * sin(T*3.3 + W.x*.09 + Rand*6.28));', F3, A=(vc, 'A'), T=v.E(unreal.MaterialExpressionTime), W=v.E(unreal.MaterialExpressionWorldPosition), Rand=rnd), P.MP_WORLD_POSITION_OFFSET)
    v.xong(VER, ('instance',))

# ------------------------------------------------------------------ biển và mây: dựng lại đúng bản mock đã chạy được
def m_water():
    v = khoi('M_Water')
    if not v: return
    dat(v.m, tangent_space_normal=False)
    v.ra(v.ma('''float2 p = P.xy * 0.01; float2 g = 0;
float2 d[6] = {float2(.8,.6),float2(-.35,.94),float2(.97,-.24),float2(.2,.98),float2(-.8,.6),float2(.5,-.87)};
float k[6] = {.55,.9,1.7,2.9,4.7,7.3};
for (int i = 0; i < 6; i++) { float w = k[i]; float ph = dot(p, d[i]) * w + T * sqrt(9.8 * w) * 0.6 + sin(dot(p, d[(i + 2) % 6]) * w * .31) * 1.7; g += d[i] * cos(ph) * (.06 / (1.0 + i * .25)); }
g *= saturate(1.0 - Dep / 40000.0) * .85 + .15;
return normalize(float3(-g, 1));''', F3, P=v.E(unreal.MaterialExpressionWorldPosition), T=v.E(unreal.MaterialExpressionTime), Dep=v.E(unreal.MaterialExpressionPixelDepth)), P.MP_NORMAL)
    v.ra(v.mau('Tint', (.018, .032, .038)), P.MP_BASE_COLOR); v.ra(v.so('Roughness', .16), P.MP_ROUGHNESS); v.xong(VER)
def mi_may():
    src, dst = '/Engine/EngineSky/VolumetricClouds/m_SimpleVolumetricCloud_Inst', MATDIR+'/MI_CloudsGrey'
    if not EAL.does_asset_exist(src): N.loi('thiếu vật liệu mây mặc định của UE'); return
    mi = nap(dst) or EAL.duplicate_asset(src, dst); co = [str(n) for n in MEL.get_scalar_parameter_names(mi)]
    for n, x in (('Cloud_GlobalCoverage', .12), ('Cloud_GlobalDensity', .02)):
        if n in co: MEL.set_material_instance_scalar_parameter_value(mi, n, x)
        else: N.canh('mây không có tham số', n)
    MEL.update_material_instance(mi); EAL.save_loaded_asset(mi)

# ------------------------------------------------------------------ instance
def instance(ten, goc, tx, so, tc):
    p = '%s/%s' % (MATDIR, ten); dau = 'mi1|'+VER+json.dumps([goc, tx, so, tc], sort_keys=True)
    if con_moi(p, dau): N.bc['giu'] += 1; return
    ma = nap('%s/%s' % (MATDIR, goc))
    if not ma: N.loi(ten, 'chưa có vật liệu gốc', goc); return
    mi = nap(p) or AT.create_asset(ten, MATDIR, unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew())
    MEL.clear_all_material_instance_parameters(mi); MEL.set_material_instance_parent(mi, ma); hong = 0
    co = {str(n) for f in (MEL.get_scalar_parameter_names, MEL.get_vector_parameter_names, MEL.get_texture_parameter_names, MEL.get_static_switch_parameter_names) for n in f(ma)}
    for q in list(tx)+list(so):
        if q not in co: hong += 1; N.loi(ten, 'vật liệu gốc', goc, 'không có tham số', q)
    for q, t in tx.items():
        a = tim_texture(t)
        if not a: hong += 1; N.loi(ten, 'chưa có texture', t); continue
        MEL.set_material_instance_texture_parameter_value(mi, q, a)
    for q, x in so.items():
        if isinstance(x, (tuple, list)): MEL.set_material_instance_vector_parameter_value(mi, q, unreal.LinearColor(x[0], x[1], x[2], 1))
        else: MEL.set_material_instance_scalar_parameter_value(mi, q, float(x))
    if goc == 'M_Surface':
        MEL.set_material_instance_static_switch_parameter_value(mi, 'DungTexture', not tc.get('khong_texture')); MEL.set_material_instance_static_switch_parameter_value(mi, 'MauDinh', bool(tc.get('mau_dinh')))
    o = mi.get_editor_property('base_property_overrides'); hai, tsf, ng = bool(tc.get('hai_mat')), tc.get('shading') == 'TSF', tc.get('nguong')
    # TSF ở instance: vật liệu gốc một mặt nên bật hai mặt khi có hai_mat; lông vũ có mặt sau riêng nên để một mặt như mock
    dat(o, override_two_sided=hai, two_sided=hai, override_shading_model=tsf, shading_model=MSM.MSM_TWO_SIDED_FOLIAGE if tsf else MSM.MSM_DEFAULT_LIT, override_opacity_mask_clip_value=ng is not None, opacity_mask_clip_value=ng if ng is not None else .3333)
    mi.set_editor_property('base_property_overrides', o); MEL.update_material_instance(mi)
    if hong: EAL.save_loaded_asset(mi, False)
    else: dong_dau(mi, dau)
    N.bc['moi'].append(p); N.log('MI', ten, '<-', goc)

def chinh():
    EAL.make_directory(MATDIR)
    for f in (m_surface, m_skin, m_hair, m_castle, lambda: m_nature('M_NatureRock', 'T_Rock', False), lambda: m_nature('M_NatureBark', 'T_Bark', True), m_ground, m_foliage, m_field, m_water, mi_may, lambda: B.L3.m_lang(khoi, VER, mau_dinh), lambda: D3.m_lau_dai(khoi, VER, mau_dinh), lambda: B.L3.m_lang_pho(khoi, VER, mau_dinh), lambda: L9.m_fauna(khoi, VER), lambda: L10.m_tan_tro(khoi, VER)):
        try: f()
        except Exception as e: N.loi(getattr(f, '__name__', ''), type(e).__name__, e, traceback.format_exc())
    for ten, a in B.tat_ca_mi().items(): instance(ten, *a)
N.chay(chinh)
