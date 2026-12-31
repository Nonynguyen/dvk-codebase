"""Nhap mode phep vao /Game/DVK/Phep: 3 clip, bu nhin, anh bui, 2 vat lieu hieu ung, 11 tieng. Chay trong editor: xem nhap.sh"""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import unreal,json,glob,os,traceback
R=DVK+'/'; G='/Game/DVK/Phep'; E=unreal.EditorAssetLibrary; AT=unreal.AssetToolsHelpers.get_asset_tools(); ML=unreal.MaterialEditingLibrary; os.makedirs(R+'Luu_tu_nhap/phep_ue',exist_ok=True); LOG=open(R+'Luu_tu_nhap/phep_ue/nhap.log','w',encoding='utf-8')
def log(*a): x=' '.join(map(str,a)); LOG.write(x+'\n'); LOG.flush(); unreal.log('PHEP '+x)
def dat(o,**k):
    for a,b in k.items(): o.set_editor_property(a,b)
def nhap(f,n,u=None,fac=None):
    t=unreal.AssetImportTask(); dat(t,filename=f,destination_path=G,destination_name=n,automated=True,replace_existing=True,save=False)
    if u: dat(t,replace_existing_settings=True,options=u,factory=unreal.FbxFactory())
    if fac: dat(t,factory=fac)
    AT.import_asset_tasks([t]); ra=[str(p) for p in t.get_editor_property('imported_object_paths')]
    if not E.does_asset_exist(f'{G}/{n}') and ra: E.rename_asset(ra[0].split('.')[0],f'{G}/{n}')
    a=E.load_asset(f'{G}/{n}'); assert a,'khong nhap duoc '+f; return a
def ui(): u=unreal.FbxImportUI(); dat(u,automated_import_should_detect_type=False,import_materials=False,import_textures=False,import_animations=False); return u
def vl(n):
    p=f'{G}/{n}'; m=E.load_asset(p) if E.does_asset_exist(p) else AT.create_asset(n,G,unreal.Material,unreal.MaterialFactoryNew()); ML.delete_all_material_expressions(m); return m
def nut(m,c,x=0,y=0,**k): e=ML.create_material_expression(m,getattr(unreal,'MaterialExpression'+c),x,y); dat(e,**k); return e
P=unreal.MaterialProperty; noi=lambda a,o,b,i: ML.connect_material_expressions(a,o,b,i)
def tay(m,ma,vao,kieu=unreal.CustomMaterialOutputType.CMOT_FLOAT3):
    c=nut(m,'Custom',-300,0,code=ma,output_type=kieu); L=[]
    for t,_,_ in vao: q=unreal.CustomInput(); dat(q,input_name=t); L.append(q)
    dat(c,inputs=L)
    for t,e,o in vao: assert noi(e,o,c,t),('khong noi',t)
    return c
def chinh():
    skel=E.load_asset('/Game/DVK/V2/Character/SK_NuHiepSi_Skeleton')
    for n in('AS_P_Run','AS_P_Gio','AS_P_Set','AS_P_Loc','AS_P_SetLon'):
        I=json.load(open(R+f'anims/phep/fbx/{n}.json')); u=ui(); dat(u,import_mesh=False,import_as_skeletal=True,import_animations=True,mesh_type_to_import=unreal.FBXImportType.FBXIT_ANIMATION,skeleton=skel)
        dat(u.get_editor_property('anim_sequence_import_data'),import_uniform_scale=1.0,convert_scene=True,convert_scene_unit=False,force_front_x_axis=False,animation_length=unreal.FBXAnimationLengthImportType.FBXALIT_EXPORTED_TIME,import_bone_tracks=True,remove_redundant_keys=False,use_default_sample_rate=False)
        s=nhap(R+f'anims/phep/fbx/{n}.fbx',n,u); dat(s,enable_root_motion=False); E.save_loaded_asset(s,False); log(n,round(s.get_play_length(),3),'can',round(I['dai'],3),'' if abs(s.get_play_length()-I['dai'])<.01 else 'LOI lech')
    for f in sorted(glob.glob(R+'audio/phep/*.wav')):
        w=nhap(f,os.path.basename(f)[:-4],None,unreal.SoundFactory()); dat(w,attenuation_settings=E.load_asset('/Game/DVK/V2/Audio/SA_NhanVat')); E.save_loaded_asset(w,False); log('tieng',w.get_name(),round(w.get_editor_property('duration'),2))
    t=nhap(R+'vfx/phep/T_PhepBui.png','T_PhepBui'); dat(t,srgb=False,compression_settings=unreal.TextureCompressionSettings.TC_DEFAULT); E.save_loaded_asset(t,False); log('anh',t.blueprint_get_size_x())
    # bui: anh sang tinh theo ca khoi, mo dan khi cham vat
    m=vl('M_PhepBui'); dat(m,blend_mode=unreal.BlendMode.BLEND_TRANSLUCENT,shading_model=unreal.MaterialShadingModel.MSM_DEFAULT_LIT,two_sided=True,translucency_lighting_mode=unreal.TranslucencyLightingMode.TLM_VOLUMETRIC_NON_DIRECTIONAL)
    x=nut(m,'TextureSample',-700,0,texture=t,sampler_type=unreal.MaterialSamplerType.SAMPLERTYPE_LINEAR_COLOR); v=nut(m,'VertexColor',-700,300)
    ML.connect_material_property(tay(m,'return C*(0.35+0.85*T);',[('C',v,''),('T',x,'R')]),'',P.MP_BASE_COLOR); ML.connect_material_property(nut(m,'Constant',r=1.0),'',P.MP_ROUGHNESS); ML.connect_material_property(nut(m,'Constant',r=0.0),'',P.MP_SPECULAR)
    a=tay(m,'return saturate(T*A*1.15);',[('T',x,'A'),('A',v,'A')],unreal.CustomMaterialOutputType.CMOT_FLOAT1); d=nut(m,'DepthFade',-100,400,fade_distance_default=18.0); noi(a,'',d,'Opacity') or noi(a,'',d,'InOpacity'); ML.connect_material_property(d,'',P.MP_OPACITY)
    ML.recompile_material(m); E.save_loaded_asset(m,False)
    # sang: loi trang, quang tim, cong sang; be rong luoi = 5 lan loi
    m=vl('M_PhepSang'); dat(m,blend_mode=unreal.BlendMode.BLEND_ADDITIVE,shading_model=unreal.MaterialShadingModel.MSM_UNLIT,two_sided=True); v=nut(m,'VertexColor',-700,300); uv=nut(m,'TextureCoordinate',-700,0)
    ML.connect_material_property(tay(m,'float d=abs(UV.y*2-1); float loi=smoothstep(0.26,0.12,d); float q=exp(-d*d*9)*saturate((1-d)*4); return lerp(C,float3(1,1,1),0.4)*loi*16+C*q*2.4;',[('UV',uv,''),('C',v,'')]),'',P.MP_EMISSIVE_COLOR); ML.recompile_material(m); E.save_loaded_asset(m,False)
    # than set to: A=1 loi trang dac, A=0 quang tim tat dan
    m=vl('M_PhepTia'); dat(m,blend_mode=unreal.BlendMode.BLEND_ADDITIVE,shading_model=unreal.MaterialShadingModel.MSM_UNLIT,two_sided=True); v=nut(m,'VertexColor',-700,300); uv=nut(m,'TextureCoordinate',-700,0)
    ML.connect_material_property(tay(m,'float d=abs(UV.y*2-1); float q=pow(saturate(1-d*d),4); float l=smoothstep(1.0,0.5,d); return lerp(C*q*0.75, C*l*14, A);',[('UV',uv,''),('C',v,''),('A',v,'A')]),'',P.MP_EMISSIVE_COLOR); ML.recompile_material(m); E.save_loaded_asset(m,False)
    # loc: khoi bui the tich, dung tung buoc trong hop (loc.hlsl)
    t=nhap(R+'vfx/phep/T_PhepNhieu.png','T_PhepNhieu'); dat(t,srgb=False,compression_settings=unreal.TextureCompressionSettings.TC_VECTOR_DISPLACEMENTMAP,mip_gen_settings=unreal.TextureMipGenSettings.TMGS_NO_MIPMAPS); E.save_loaded_asset(t,False)
    vt=E.load_asset(G+'/VT_PhepNhieu') if E.does_asset_exist(G+'/VT_PhepNhieu') else AT.create_asset('VT_PhepNhieu',G,unreal.VolumeTexture,unreal.VolumeTextureFactory())
    dat(vt,source2d_texture=t,source2d_tile_size_x=128,source2d_tile_size_y=128,srgb=False,compression_settings=unreal.TextureCompressionSettings.TC_VECTOR_DISPLACEMENTMAP,mip_gen_settings=unreal.TextureMipGenSettings.TMGS_NO_MIPMAPS); E.save_loaded_asset(vt,False)
    m=vl('M_PhepLoc'); dat(m,blend_mode=unreal.BlendMode.BLEND_ALPHA_COMPOSITE,shading_model=unreal.MaterialShadingModel.MSM_UNLIT,two_sided=True,disable_depth_test=True)
    so=lambda n,v: nut(m,'ScalarParameter',-900,0,parameter_name=n,default_value=v); CO=unreal.MaterialPositionTransformSource
    def cuc(e): q=nut(m,'TransformPosition',-900,0,transform_source_type=CO.TRANSFORMPOSSOURCE_WORLD,transform_type=CO.TRANSFORMPOSSOURCE_LOCAL); assert noi(e,'',q,''); return q
    def met(q): c=nut(m,'Custom',-600,0,code='return V*float3(.13,.13,.136)+float3(0,0,6.2);',output_type=unreal.CustomMaterialOutputType.CMOT_FLOAT3); i=unreal.CustomInput(); dat(i,input_name='V'); dat(c,inputs=[i]); assert noi(q,'',c,'V'); return c
    vao=[('Cam',met(cuc(nut(m,'CameraPositionWS'))),''),('Pix',met(cuc(nut(m,'WorldPosition'))),''),('Sau',nut(m,'SceneDepth'),''),('Gan',nut(m,'PixelDepth'),''),('Mat',nut(m,'TwoSidedSign'),''),('Nh',nut(m,'TextureObject',texture=vt,sampler_type=unreal.MaterialSamplerType.SAMPLERTYPE_LINEAR_COLOR),''),('Nhuom',nut(m,'VectorParameter',parameter_name='Nhuom',default_value=unreal.LinearColor(1,1,1,1)),'')]+[(n,nut(m,'VectorParameter',parameter_name=n,default_value=unreal.LinearColor(0,0,3,1)),'') for n in('ChopA','ChopB')]+[(n,so(n,v),'') for n,v in(('Tg',3.),('Cao',11.7),('Chan',1.35),('Mieng',3.9),('Tn',0.),('Al',1.),('Sang',.48),('Dien',0.),('SangA',0.),('SangB',0.))]
    c=tay(m,open(R+'pipeline/ue_phep/loc.hlsl',encoding='utf-8').read(),vao,unreal.CustomMaterialOutputType.CMOT_FLOAT4)
    for k,o in((dict(r=True,g=True,b=True,a=False),P.MP_EMISSIVE_COLOR),(dict(r=False,g=False,b=False,a=True),P.MP_OPACITY)): q=nut(m,'ComponentMask',0,0,**k); assert noi(c,'',q,''); ML.connect_material_property(q,'',o)
    ML.recompile_material(m); E.save_loaded_asset(m,False); log('loc',vt.blueprint_get_size_x() if hasattr(vt,'blueprint_get_size_x') else '')
    # mau cho bu nhin
    m=vl('M_PhepMau'); c=nut(m,'VectorParameter',-400,0,parameter_name='Mau',default_value=unreal.LinearColor(.5,.5,.5,1)); ML.connect_material_property(c,'',P.MP_BASE_COLOR); ML.connect_material_property(nut(m,'Constant',r=.9),'',P.MP_ROUGHNESS); ML.recompile_material(m); E.save_loaded_asset(m,False)
    u=ui(); dat(u,import_mesh=True,import_as_skeletal=False,mesh_type_to_import=unreal.FBXImportType.FBXIT_STATIC_MESH); dat(u.get_editor_property('static_mesh_import_data'),import_uniform_scale=1.0,convert_scene=True,convert_scene_unit=False,force_front_x_axis=False,combine_meshes=True,auto_generate_collision=True)
    s=nhap(R+'models/phep/SM_BuNhin.fbx','SM_BuNhin',u); MAU=dict(go=(.16,.095,.05),rom=(.62,.44,.16),den=(.01,.008,.006),ao=(.23,.055,.04),non=(.2,.13,.06),bo=(.4,.29,.17))
    for i,q in enumerate(s.get_editor_property('static_materials')):
        k=str(q.get_editor_property('material_slot_name')).split('_')[-1]; n='MI_Bu_'+k; mi=E.load_asset(f'{G}/{n}') if E.does_asset_exist(f'{G}/{n}') else AT.create_asset(n,G,unreal.MaterialInstanceConstant,unreal.MaterialInstanceConstantFactoryNew()); ML.set_material_instance_parent(mi,m); ML.set_material_instance_vector_parameter_value(mi,'Mau',unreal.LinearColor(*MAU[k],1)); E.save_loaded_asset(mi,False); s.set_material(i,mi)
    b=s.get_bounds(); ss=unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem); log('bu nhin cao',round(b.box_extent.z*2,1),'rong',round(b.box_extent.x*2,1),round(b.box_extent.y*2,1),'va cham',ss.get_simple_collision_count(s)+ss.get_convex_collision_count(s)); E.save_loaded_asset(s,False); log('XONG')
try: chinh()
except Exception: log('LOI',traceback.format_exc())
LOG.close(); unreal.SystemLibrary.quit_editor()
