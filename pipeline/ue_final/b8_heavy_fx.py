# -*- coding: utf-8 -*-
"""Mock HeavyFX: ba vật liệu và tám tiếng vào /Game/DVK/V2/FX. Không sửa tài nguyên có sẵn. ue_canh.sh py b8_heavy_fx"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import unreal, os, glob
R=DVK; D='/Game/DVK/V2/FX'; LOG=R+'/pipeline/ue_final/ket_qua/b8_heavy_fx.log'; out=[]
E=unreal.EditorAssetLibrary; M=unreal.MaterialEditingLibrary; T=unreal.AssetToolsHelpers.get_asset_tools(); P=unreal.MaterialProperty
def log(*a): s=' '.join(map(str,a)); out.append(s); unreal.log('B8 '+s)
def moi(ten,blend):
    p=D+'/'+ten
    if E.does_asset_exist(p): m=E.load_asset(p); M.delete_all_material_expressions(m)
    else: m=T.create_asset(ten,D,unreal.Material,unreal.MaterialFactoryNew())
    m.set_editor_property('shading_model',unreal.MaterialShadingModel.MSM_UNLIT); m.set_editor_property('blend_mode',blend); m.set_editor_property('two_sided',True); return m
def nut(m,lop,x,y,**k):
    e=M.create_material_expression(m,lop,x,y)
    for a,b in k.items(): e.set_editor_property(a,b)
    return e
def noi(a,ao,b,bi): assert M.connect_material_expressions(a,ao,b,bi),(a,ao,b,bi)
def nhan(m,a,ao,b,bo,x,y): e=nut(m,unreal.MaterialExpressionMultiply,x,y); noi(a,ao,e,'A'); noi(b,bo,e,'B'); return e
def mat_na(m):
    """1 ở tâm, 0 ở mép: dải dùng u=0,5 nên chỉ mờ theo bề ngang; tấm vuông mờ tròn."""
    uv=nut(m,unreal.MaterialExpressionTextureCoordinate,-1200,300); s=nut(m,unreal.MaterialExpressionSphereMask,-900,300,attenuation_radius=.5,hardness_percent=5.) 
    c=nut(m,unreal.MaterialExpressionConstant2Vector,-1200,450,r=.5,g=.5); noi(uv,'',s,'A'); noi(c,'',s,'B'); return s
def luu(m,ten):
    M.recompile_material(m); E.save_loaded_asset(m); log(ten,'xong',M.get_statistics(m).num_pixel_shader_instructions)
try:
    m=moi('M_FX_Sang',unreal.BlendMode.BLEND_ADDITIVE); v=nut(m,unreal.MaterialExpressionVertexColor,-900,0); g=nut(m,unreal.MaterialExpressionScalarParameter,-900,150,parameter_name='Sang',default_value=14.)
    a=nhan(m,v,'',g,'',-650,0); b=nhan(m,v,'A',mat_na(m),'',-650,250); c=nhan(m,a,'',b,'',-400,100); assert M.connect_material_property(c,'',P.MP_EMISSIVE_COLOR); luu(m,'M_FX_Sang')
    m=moi('M_FX_Toi',unreal.BlendMode.BLEND_TRANSLUCENT); v=nut(m,unreal.MaterialExpressionVertexColor,-900,0); b=nhan(m,v,'A',mat_na(m),'',-650,250)
    assert M.connect_material_property(v,'',P.MP_EMISSIVE_COLOR) and M.connect_material_property(b,'',P.MP_OPACITY); luu(m,'M_FX_Toi')
    m=moi('M_FX_Ruc',unreal.BlendMode.BLEND_ADDITIVE); m.set_editor_property('two_sided',False)
    r=nut(m,unreal.MaterialExpressionScalarParameter,-900,150,parameter_name='Ruc',default_value=0.); c=nut(m,unreal.MaterialExpressionVectorParameter,-900,0,parameter_name='Mau',default_value=unreal.LinearColor(1.15,.115,.014,1))
    w=nut(m,unreal.MaterialExpressionWorldPosition,-1300,350); n=nut(m,unreal.MaterialExpressionNoise,-1050,350,scale=.09,levels=2,output_min=-.6,output_max=1.4); noi(w,'',n,'')
    l=nut(m,unreal.MaterialExpressionLocalPosition,-1300,600); z=nut(m,unreal.MaterialExpressionComponentMask,-1100,600,r=False,g=False,b=True,a=False); noi(l,'',z,'')
    k=nut(m,unreal.MaterialExpressionSmoothStep,-900,600,const_min=16.,const_max=60.); noi(z,'',k,'Value'); r2=nhan(m,r,'',k,'',-750,300)   # chỉ lưỡi, không rực chuôi
    q=nut(m,unreal.MaterialExpressionSaturate,-850,400); noi(n,'',q,''); q2=nut(m,unreal.MaterialExpressionAdd,-700,400,const_b=.10); noi(q,'',q2,'A')
    a=nhan(m,c,'',r2,'',-650,0); b=nhan(m,a,'',q2,'',-400,100); assert M.connect_material_property(b,'',P.MP_EMISSIVE_COLOR); luu(m,'M_FX_Ruc')
    sa=E.load_asset('/Game/DVK/V2/Audio/SA_NhanVat')
    for f in sorted(glob.glob(R+'/audio/fx_heavy/*.wav')):
        ten=os.path.basename(f)[:-4]; t=unreal.AssetImportTask()
        for k,x in dict(filename=f,destination_path=D+'/Audio',destination_name=ten,automated=True,replace_existing=True,save=False,factory=unreal.SoundFactory()).items(): t.set_editor_property(k,x)
        T.import_asset_tasks([t]); w=E.load_asset(D+'/Audio/'+ten); w.set_editor_property('attenuation_settings',sa); w.set_editor_property('volume',{'G':.55,'X':.9,'D':.7,'T':.4}[ten[7]]); E.save_loaded_asset(w); log('am',ten,w.get_editor_property('duration'))
    ds=E.load_asset('/Game/DVK/V2/Character/DA_KnightSetup'); sw=ds.get_editor_property('sword'); log('kiem',sw.get_path_name(),'nanite',sw.get_editor_property('nanite_settings').get_editor_property('enabled'))
    log('XONG')
except Exception as e:
    import traceback; log('LOI',traceback.format_exc())
open(LOG,'w',encoding='utf8').write('\n'.join(out)+'\n')
