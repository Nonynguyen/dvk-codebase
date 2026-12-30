"""Nhap giao, 14 clip, dung /Game/DVK/Giao/DA_GiaoSetup. Chay trong editor cua ban sao du an."""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import unreal,json,os,traceback
R=DVK+'/'; G='/Game/DVK/Giao'; E=unreal.EditorAssetLibrary; AT=unreal.AssetToolsHelpers.get_asset_tools(); AL=unreal.AnimationLibrary; LOG=open(R+'Luu_tu_nhap/giao_ue/nhap.log','w',encoding='utf-8')
def log(*a): x=' '.join(map(str,a)); LOG.write(x+'\n'); LOG.flush(); unreal.log('GIAO '+x)
def dat(o,**k):
    for a,b in k.items(): o.set_editor_property(a,b)
def nhap(f,d,n,u=None):
    t=unreal.AssetImportTask(); dat(t,filename=f,destination_path=d,destination_name=n,automated=True,replace_existing=True,save=False)
    if u: dat(t,replace_existing_settings=True,options=u,factory=unreal.FbxFactory())
    AT.import_asset_tasks([t]); return [str(p) for p in t.get_editor_property('imported_object_paths')]
def ui(): u=unreal.FbxImportUI(); dat(u,automated_import_should_detect_type=False,import_materials=False,import_textures=False,import_animations=False); return u
def chinh():
    assert os.path.normcase(os.path.abspath(unreal.Paths.convert_relative_path_to_full(unreal.Paths.project_dir()))).startswith(os.path.normcase(os.path.abspath(DVK))), 'sai du an'
    TC=unreal.TextureCompressionSettings; TX={}
    for k,c in(('BC',TC.TC_DEFAULT),('N',TC.TC_NORMALMAP),('ORM',TC.TC_MASKS)):
        nhap(R+f'models/giao/textures/T_Giao_{k}.png',G,'T_Giao_'+k); t=E.load_asset(f'{G}/T_Giao_{k}'); dat(t,srgb=k=='BC',compression_settings=c,flip_green_channel=False); E.save_loaded_asset(t,False); TX[k]=t; log('texture',k,t.blueprint_get_size_x())
    mi=E.load_asset(G+'/MI_Giao') or E.duplicate_asset('/Game/DVK/V2/Materials/MI_Sword',G+'/MI_Giao'); ML=unreal.MaterialEditingLibrary; log('tham so',[str(x) for x in ML.get_texture_parameter_names(mi)])
    for k in TX: ML.set_material_instance_texture_parameter_value(mi,k,TX[k])
    ML.update_material_instance(mi); E.save_loaded_asset(mi,False)
    u=ui(); dat(u,import_mesh=True,import_as_skeletal=False,mesh_type_to_import=unreal.FBXImportType.FBXIT_STATIC_MESH)
    dat(u.get_editor_property('static_mesh_import_data'),import_uniform_scale=1.0,convert_scene=True,convert_scene_unit=False,force_front_x_axis=False,combine_meshes=True,auto_generate_collision=False,normal_import_method=unreal.FBXNormalImportMethod.FBXNIM_IMPORT_NORMALS)
    nhap(R+'models/giao/fbx/SM_GiaoVong.fbx',G,'SM_GiaoVong',u); sm=E.load_asset(G+'/SM_GiaoVong'); [sm.set_material(i,mi) for i in range(len(sm.get_editor_property('static_materials')))]; b=sm.get_bounds(); log('giao dai',b.box_extent.x*2,b.box_extent.y*2,b.box_extent.z*2,'tam',b.origin.x,b.origin.y,b.origin.z)
    KS=E.load_asset('/Game/DVK/V2/Environment/../Character/SM_KiemVong'.replace('Environment/../','')); q=KS.get_bounds(); log('kiem doi chieu',q.box_extent.x*2,q.box_extent.y*2,q.box_extent.z*2,'tam z',q.origin.z); E.save_loaded_asset(sm,False)
    skel=E.load_asset('/Game/DVK/V2/Character/SK_NuHiepSi_Skeleton'); I={}
    for f in('Danh','DiChay','Ne','Nghi'): I.update(json.load(open(R+f'anims/giao/fbx/{f}.json')))
    DINH={'AS_G_Danh1':[24,45],'AS_G_Danh2':[13],'AS_G_Danh3':[30],'AS_G_Danh4':[70]}; C={}
    for n in I:
        u=ui(); dat(u,import_mesh=False,import_as_skeletal=True,import_animations=True,mesh_type_to_import=unreal.FBXImportType.FBXIT_ANIMATION,skeleton=skel)
        dat(u.get_editor_property('anim_sequence_import_data'),import_uniform_scale=1.0,convert_scene=True,convert_scene_unit=False,force_front_x_axis=False,animation_length=unreal.FBXAnimationLengthImportType.FBXALIT_EXPORTED_TIME,import_bone_tracks=True,remove_redundant_keys=False,use_default_sample_rate=False)
        ra=nhap(R+f'anims/giao/fbx/{n}.fbx',G,n,u)
        if not E.does_asset_exist(f'{G}/{n}') and ra: E.rename_asset(ra[0].split('.')[0],f'{G}/{n}')
        s=E.load_asset(f'{G}/{n}'); dat(s,enable_root_motion=False)
        if 'DVK' in [str(t) for t in AL.get_animation_notify_track_names(s)]: AL.remove_animation_notify_track(s,'DVK')
        if n in DINH: AL.add_animation_notify_track(s,'DVK',unreal.LinearColor(1,.8,.2,1)); [AL.add_animation_notify_event(s,'DVK',f/60,unreal.DVKNotify_SlashPeak) for f in DINH[n]]
        E.save_loaded_asset(s,False); C[n]=s; log(n,round(s.get_play_length(),3),'can',round(I[n]['dai'],3),'' if abs(s.get_play_length()-I[n]['dai'])<.02 else 'LECH')
    def mv(n,noi,vao,ra,luc=0,tron=.05): 
        m=unreal.DVKMove(); dat(m,clip=C[n],path=[unreal.Vector2D(*p) for p in I[n]['duong']],blend_in=vao,blend_out=ra,chain_time=noi,chain_blend=tron,power=luc,peak_time=DINH.get(n,[-60])[-1]/60); return m
    p=G+'/DA_GiaoSetup'; da=E.load_asset(p) if E.does_asset_exist(p) else E.duplicate_asset('/Game/DVK/V2/Character/DA_KnightSetup',p); V=unreal.DVKMove()
    dat(da,spear=True,sword=sm,idle=C['AS_G_Idle'],walk=C['AS_G_Walk'],run=C['AS_G_Run'],walk_speed=150.,run_speed=430.,walk_clip_speed=124.,run_clip_speed=450.,slash_move_montage=None,jump=V,stop_walk=V,slash_move=V,heavy_entry=16/60,
        combo=[mv('AS_G_Danh1',52/60,.08,.2,.25),mv('AS_G_Danh2',30/60,.05,.2,.3),mv('AS_G_Danh3',46/60,.05,.2,.4,.15)],slash_heavy=mv('AS_G_Danh4',98/60,.12,.2,1.),
        spear_dash=[mv('AS_G_Ne_F',50/60,.06,.2),mv('AS_G_Ne_R',38/60,.06,.2),mv('AS_G_Ne_B',84/60,.06,.2),mv('AS_G_Ne_L',42/60,.06,.2)],spear_rest=[C['AS_G_Nghi_vao'],C['AS_G_Nghi_lap'],C['AS_G_Nghi_ra']])
    E.save_loaded_asset(da,False); log('XONG')
try: chinh()
except Exception: log('LOI',traceback.format_exc())
LOG.close(); unreal.SystemLibrary.quit_editor()
