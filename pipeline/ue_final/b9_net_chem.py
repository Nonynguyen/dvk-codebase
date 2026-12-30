# -*- coding: utf-8 -*-
"""Vật liệu nét chém theo video slash-effect: M_FX_Net (nét + mép sáng + bào mòn), M_FX_Gio (gió), M_FX_Lua (lưỡi lửa). ue_canh.sh py b9_net_chem"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import unreal
R=DVK; D='/Game/DVK/V2/FX'; LOG=R+'/pipeline/ue_final/ket_qua/b9_net_chem.log'; out=[]
E=unreal.EditorAssetLibrary; M=unreal.MaterialEditingLibrary; T=unreal.AssetToolsHelpers.get_asset_tools(); P=unreal.MaterialProperty
def log(*a): s=' '.join(map(str,a)); out.append(s); unreal.log('B9 '+s)
def anh(ten,kep):
    t=unreal.AssetImportTask()
    for k,x in dict(filename=R+'/vfx/nguon/'+ten+'.png',destination_path=D,destination_name=ten,automated=True,replace_existing=True,save=False).items(): t.set_editor_property(k,x)
    T.import_asset_tasks([t]); a=E.load_asset(D+'/'+ten); a.set_editor_property('srgb',False); a.set_editor_property('compression_settings',unreal.TextureCompressionSettings.TC_MASKS)
    a.set_editor_property('lod_group',unreal.TextureGroup.TEXTUREGROUP_EFFECTS); q=unreal.TextureAddress.TA_CLAMP if kep else unreal.TextureAddress.TA_WRAP; a.set_editor_property('address_x',q); a.set_editor_property('address_y',q); E.save_loaded_asset(a); return a
def moi(ten):
    p=D+'/'+ten
    if E.does_asset_exist(p): m=E.load_asset(p); M.delete_all_material_expressions(m)
    else: m=T.create_asset(ten,D,unreal.Material,unreal.MaterialFactoryNew())
    for k,x in dict(shading_model=unreal.MaterialShadingModel.MSM_UNLIT,blend_mode=unreal.BlendMode.BLEND_TRANSLUCENT,two_sided=True).items(): m.set_editor_property(k,x)
    return m
def nut(m,lop,x,y,**k):
    e=M.create_material_expression(m,lop,x,y)
    for a,b in k.items(): e.set_editor_property(a,b)
    return e
def noi(a,ao,b,bi): assert M.connect_material_expressions(a,ao,b,bi),(a,ao,b,bi)
def ma(m,code,vao,x,y):
    c=nut(m,unreal.MaterialExpressionCustom,x,y,code=code,output_type=unreal.CustomMaterialOutputType.CMOT_FLOAT4)
    L=[]
    for t in vao: i=unreal.CustomInput(); i.set_editor_property('input_name',t); L.append(i)
    c.set_editor_property('inputs',L)
    for t,(e,o) in vao.items(): noi(e,o,c,t)
    return c
def xong(m,ten,c):
    a=nut(m,unreal.MaterialExpressionComponentMask,200,0,r=True,g=True,b=True,a=False); b=nut(m,unreal.MaterialExpressionComponentMask,200,150,r=False,g=False,b=False,a=True); noi(c,'',a,''); noi(c,'',b,'')
    assert M.connect_material_property(a,'',P.MP_EMISSIVE_COLOR) and M.connect_material_property(b,'',P.MP_OPACITY); M.recompile_material(m); E.save_loaded_asset(m); log(ten,'xong',M.get_statistics(m).num_pixel_shader_instructions)
try:
    net,nh=anh('T_FX_Net',True),anh('T_FX_Nhieu',False)
    MK=unreal.MaterialSamplerType.SAMPLERTYPE_MASKS
    def chung(m):
        uv=nut(m,unreal.MaterialExpressionTextureCoordinate,-1300,0,coordinate_index=0); uw=nut(m,unreal.MaterialExpressionTextureCoordinate,-1300,250,coordinate_index=1)
        s=nut(m,unreal.MaterialExpressionTextureSample,-1000,0,texture=net,sampler_type=MK); n=nut(m,unreal.MaterialExpressionTextureSample,-1000,250,texture=nh,sampler_type=MK); noi(uv,'',s,'UVs'); noi(uw,'',n,'UVs')
        return uv,s,n,nut(m,unreal.MaterialExpressionVertexColor,-1000,500)
    # Màu đỉnh: R sức sáng, G độ đậm, A mức bào mòn. Bào mòn: điểm nào nhiễu thấp hơn ngưỡng thì mất.
    # Lửa: chỗ sắp cháy hết (nhiễu gần ngưỡng) đỏ cam, chỗ còn dày vàng sáng.
    LUA="""float3 lua = lerp(float3(.80, .035, .006), float3(1.0, .20, .018) * 2.6, smoothstep(0, .30, H));
lua = lerp(lua, float3(1.0, .50, .10) * 5.5, smoothstep(.25, .65, H)); lua = lerp(lua, float3(1.0, .80, .42) * 11.0, smoothstep(.62, 1.0, H));
"""
    m=moi('M_FX_Net'); uv,s,n,v=chung(m)
    c=ma(m,"""float k = smoothstep(Ero - .03, Ero + .05, N);
float H = saturate((N - Ero) * 1.5) * smoothstep(-.1, .85, UV.y) * lerp(.55, 1.0, UV.x) + E * .35 * Hot;
"""+LUA+"""return float4(lua, saturate(S * k * lerp(.55, 1.0, UV.y)) * Op);""",dict(UV=(uv,''),S=(s,'R'),E=(s,'G'),N=(n,'R'),Hot=(v,'R'),Op=(v,'G'),Ero=(v,'A')),-600,100); xong(m,'M_FX_Net',c)
    m=moi('M_FX_Gio'); uv,s,n,v=chung(m)
    c=ma(m,"""float band = smoothstep(0, .30, UV.x) * (1 - smoothstep(.80, 1, UV.x));
float soft = smoothstep(0, .25, UV.y) * (1 - smoothstep(.80, 1, UV.y));
return float4(float3(1.0, .30, .08) * .9, band * soft * smoothstep(Ero - .05, Ero + .05, N) * Op);""",dict(UV=(uv,''),N=(n,'G'),Op=(v,'G'),Ero=(v,'A')),-600,100); xong(m,'M_FX_Gio',c)
    # Lưỡi lửa: dải đứng trên cung chém, chân sáng, ngọn đỏ và rách.
    m=moi('M_FX_Lua'); uv,s,n,v=chung(m)
    c=ma(m,"""float dau = smoothstep(0, .25, UV.x) * (1 - smoothstep(.93, 1, UV.x));
float a = N * 1.15 - UV.y * .80 - Ero * .95 + .02;
float H = saturate(a * 1.9);
"""+LUA+"""return float4(lua, smoothstep(0, .10, a) * dau * smoothstep(0, .06, UV.y) * Op);""",dict(UV=(uv,''),N=(n,'R'),Op=(v,'G'),Ero=(v,'A')),-600,100); xong(m,'M_FX_Lua',c)
    log('XONG')
except Exception:
    import traceback; log('LOI',traceback.format_exc())
open(LOG,'w',encoding='utf8').write('\n'.join(out)+'\n')
