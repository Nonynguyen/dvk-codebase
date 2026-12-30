# -*- coding: utf-8 -*-
"""Nhóm 2b: vật liệu vòm trời M_Troi (A21), Unlit + IsSky nên SkyLight thu được trời thật. Tham số mặc định; giá trị dùng thật nằm ở "vom_troi" trong anh_sang.json và được đặt lên MI_Troi."""
import sys, os, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
for _m in ('dvk_bang', 'dvk_ue', 'dvk_sang'): sys.modules.pop(_m, None)
sys.dont_write_bytecode = True
import unreal, dvk_sang, dvk_bang as B
from dvk_ue import *
N = Nhom('b2_troi'); F3 = unreal.CustomMaterialOutputType.CMOT_FLOAT3
MA = '''struct FTroi {
 float2 g(float2 p) { float a = frac(sin(dot(p, float2(127.1, 311.7))) * 43758.5453) * 6.2831853; return float2(cos(a), sin(a)); }
 float n(float2 p) { float2 i = floor(p), f = p - i, u = f*f*f*(f*(f*6 - 15) + 10); float2 x = float2(1, 0);
  return .5 + .7*lerp(lerp(dot(g(i), f), dot(g(i + x.xy), f - x.xy), u.x), lerp(dot(g(i + x.yx), f - x.yx), dot(g(i + 1), f - 1), u.x), u.y); }
 float fbm(float2 p, int k) { float a = .5, s = 0, t = 0; for (int i = 0; i < k; i++) { s += a*n(p); t += a; a *= .52; p = float2(p.x*1.6 - p.y*1.2, p.x*1.2 + p.y*1.6) + 7.3; } return s/t; }
};
FTroi q;
float3 d = normalize(WP - CP);
float z = max(d.z, 0);
float2 p = d.xy / (z + Cao) * Co + Gio * T;
float2 w = (float2(q.fbm(p*.7 + 3.1, 4), q.fbm(p*.7 + 19.7, 4)) - .5) * Xoan;
float c = q.fbm(p + w, 7)*.75 + q.fbm(p*2.3 + w*1.4 + 11.0, 5)*.25;
c = smoothstep(Tam - Mem, Tam + Mem, c);
float g = pow(saturate(dot(d, normalize(Nang.xyz))*.5 + .5), QuangHep);
float ria = saturate(1 - abs(c - .55)*2.4);
float3 r = lerp(Toi, Sang, c);
r = lerp(r, Chan, exp(-z*DoChan) * .75);
r += Am * g * (.25 + .75*c + .6*ria) * (1 - .35*exp(-z*20));
return max(r, 0) * DoSang;'''
def chinh():
    P = json.load(open(os.path.join(B.THU_MUC, 'anh_sang.json'), encoding='utf-8'))
    v = VatLieu(N, 'M_Troi'); dat(v.m, shading_model=unreal.MaterialShadingModel.MSM_UNLIT, two_sided=True, is_sky=True)
    v.ra(v.ma(MA, F3, WP=v.E(unreal.MaterialExpressionWorldPosition), CP=v.E(unreal.MaterialExpressionCameraPositionWS), T=v.E(unreal.MaterialExpressionTime), Co=v.so('Co', 1.4), Cao=v.so('Cao', .3), Gio=v.so('Gio', .003), Mem=v.so('Mem', .16), Tam=v.so('Tam', .55), Xoan=v.so('Xoan', .65),
      QuangHep=v.so('QuangHep', 30), DoChan=v.so('DoChan', 9), DoSang=v.so('DoSang', 1), Toi=v.mau('Toi', (.05, .056, .066)), Sang=v.mau('Sang', (.17, .178, .19)), Chan=v.mau('Chan', (.19, .195, .2)), Am=v.mau('Am', (.55, .38, .23)), Nang=v.mau('Nang', (0, 1, .3))), unreal.MaterialProperty.MP_EMISSIVE_COLOR)
    v.xong('troi')
    dst = MATDIR+'/MI_Troi'; mi = nap(dst) or AT.create_asset('MI_Troi', MATDIR, unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew())
    MEL.set_material_instance_parent(mi, v.m)
    for k, x in dvk_sang.tham_so_troi(P).items():
        MEL.set_material_instance_vector_parameter_value(mi, k, unreal.LinearColor(*x)) if isinstance(x, list) else MEL.set_material_instance_scalar_parameter_value(mi, k, float(x))
    MEL.update_material_instance(mi); EAL.save_loaded_asset(mi, False); N.log('MI_Troi', dvk_sang.tham_so_troi(P))
N.chay(chinh)
