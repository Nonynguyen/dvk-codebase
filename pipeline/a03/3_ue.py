# -*- coding: utf-8 -*-
"""A03 trong UE, chỉ ghi /Game/DVK/Test. A03_BUOC=1: nhập, dựng MI_Test và LV_A03, đo, đếm, chụp nhám 0,25.
A03_BUOC=2: đếm, bật Auto Reimport trong phiên, xuất đè nhám 0,75, chờ; không chạy thì nhập lại thủ công; chụp, đếm lại."""
import os as _o; DVK = _o.path.abspath(__file__).replace('\\', '/')   # goc repo: thu muc chua .dvk_root
while DVK and not _o.path.exists(DVK+'/.dvk_root'): DVK = DVK.rpartition('/')[0]
import sys, os, json, time, hashlib, subprocess, traceback
G = DVK; sys.path.insert(0, G+'/pipeline/ue_final'); sys.dont_write_bytecode = True
import unreal, dvk_bang as B
RP = G+'/kit/reports/A03/'+('03' if os.environ['A03_BUOC'] == '4' else '02'); B.KET_QUA = RP+'/log'
from dvk_ue import *
BUOC = os.environ['A03_BUOC']; T = '/Game/DVK/Test'; EX = G+'/models/moi-truong/textures/Test'
N = Nhom('ue_buoc%s' % BUOC); V, C = unreal.Vector, unreal.LinearColor
EAS = unreal.get_editor_subsystem(unreal.EditorActorSubsystem); LES = unreal.get_editor_subsystem(unreal.LevelEditorSubsystem)
def rot(p, y): r = unreal.Rotator(); r.pitch = p; r.yaw = y; return r
def dem():
    ds = sorted(EAL.list_assets(T, True)); ar = unreal.AssetRegistryHelpers.get_asset_registry(); o = {}
    for p in ds: k = str(EAL.find_asset_data(p).asset_class_path.asset_name); o.setdefault(k, []).append(p.split('.')[0])
    tx = ar.get_assets_by_class(unreal.TopLevelAssetPath('/Script/Engine', 'Texture2D'))
    return dict(tong=len(ds), theo_loai={k: len(x) for k, x in o.items()}, duong_dan=o, texture_toan_DVK=sum(str(a.package_name).startswith('/Game/DVK/') for a in tx), ten_T_Test=sorted(str(a.package_name) for a in tx if 'T_Test_' in str(a.package_name)))
def nguon(t): d = t.get_editor_property('asset_import_data'); return [str(x) for x in d.extract_filenames()]
def md5(f): return hashlib.md5(open(f, 'rb').read()).hexdigest()

# ---------------------------------------------------------------- bước 1
def luoi():
    ra = {}
    for tep, ten in (('SM_Test_Khoi1m',)*2, ('SM_Test_Tuong',)*2, ('SM_Test_Giap',)*2):
        u = ui_fbx(); dat(u, import_mesh=True, import_as_skeletal=False, mesh_type_to_import=unreal.FBXImportType.FBXIT_STATIC_MESH); d = u.get_editor_property('static_mesh_import_data')
        dat(d, combine_meshes=True, import_uniform_scale=1.0, convert_scene=True, convert_scene_unit=False, force_front_x_axis=False, transform_vertex_to_absolute=True, auto_generate_collision=False,
            generate_lightmap_u_vs=False, remove_degenerates=True, build_nanite=False, normal_import_method=unreal.FBXNormalImportMethod.FBXNIM_IMPORT_NORMALS, vertex_color_import_option=unreal.VertexColorImportOption.REPLACE)
        nhap('%s/models/moi-truong/fbx/Test/%s.fbx' % (G, tep), T, ten, u); sm = nap(T+'/'+ten); b = sm.get_bounding_box(); a = [b.min.x, b.min.y, b.min.z, b.max.x, b.max.y, b.max.z]
        i = sm.get_editor_property('asset_import_data')
        ra[ten] = dict(min=[round(x, 3) for x in a[:3]], max=[round(x, 3) for x in a[3:]], kich_cm=[round(a[k+3]-a[k], 3) for k in range(3)], tam_giac=sm.get_num_triangles(0), slot=[str(s.get_editor_property('material_slot_name')) for s in sm.get_editor_property('static_materials')], bo_nhap=type(i).__name__,
            thiet_lap={k: str(i.get_editor_property(k)) for k in ('import_uniform_scale', 'convert_scene', 'convert_scene_unit', 'force_front_x_axis', 'normal_import_method')} if isinstance(i, unreal.FbxStaticMeshImportData) else None)
        try:      # tâm các đỉnh của từng slot: cho biết dấu mặt trước và đỉnh nằm phía nào
            md = sm.get_static_mesh_description(0); q = {}
            for p in range(md.get_polygon_count()):
                pid = unreal.PolygonID(); pid.set_editor_property('id_value', p); g = md.get_polygon_polygon_group(pid).get_editor_property('id_value')
                for v in md.get_polygon_vertices(pid): w = md.get_vertex_position(v); q.setdefault(g, []).append((w.x, w.y, w.z))
            ra[ten]['hop_theo_slot'] = {g: [[round(f(z[k] for z in x), 2) for k in range(3)] for f in (min, max)] for g, x in q.items()}
        except Exception as e: N.canh('khong doc duoc mesh description', e)
        N.log('luoi', ten, ra[ten])
    N.bc['luoi'] = ra
def texture():
    TC = unreal.TextureCompressionSettings; ra = {}
    for h, k in dict(BC=dict(srgb=True, compression_settings=TC.TC_DEFAULT), N=dict(srgb=False, compression_settings=TC.TC_NORMALMAP, flip_green_channel=False), ORM=dict(srgb=False, compression_settings=TC.TC_MASKS)).items():
        nhap('%s/T_Test_%s.png' % (EX, h), T, 'T_Test_'+h, fbx=False); t = nap('%s/T_Test_%s' % (T, h)); dat(t, **k); EAL.save_loaded_asset(t, False)
        ra[h] = dict({q: str(t.get_editor_property(q)) for q in ('srgb', 'compression_settings', 'flip_green_channel')}, nguon=nguon(t))
    N.bc['texture'] = ra; N.log('texture', ra)
def vat_lieu():
    def goc(ten):
        m = nap(T+'/'+ten)
        if m: MEL.delete_all_material_expressions(m)
        return m or AT.create_asset(ten, T, unreal.Material, unreal.MaterialFactoryNew())
    def mi(ten, cha):
        i = nap(T+'/'+ten) or AT.create_asset(ten, T, unreal.MaterialInstanceConstant, unreal.MaterialInstanceConstantFactoryNew()); MEL.set_material_instance_parent(i, cha); return i
    m = goc('M_Test'); ok = []
    for k, (h, s) in enumerate(dict(BC=ST.SAMPLERTYPE_COLOR, N=ST.SAMPLERTYPE_NORMAL, ORM=ST.SAMPLERTYPE_MASKS).items()):
        e = MEL.create_material_expression(m, unreal.MaterialExpressionTextureSampleParameter2D, -500, k*280); dat(e, parameter_name=h, texture=nap('%s/T_Test_%s' % (T, h)), sampler_type=s)
        for o, p in dict(BC={'RGB': P.MP_BASE_COLOR}, N={'RGB': P.MP_NORMAL}, ORM={'R': P.MP_AMBIENT_OCCLUSION, 'G': P.MP_ROUGHNESS, 'B': P.MP_METALLIC})[h].items(): ok.append((h, o, MEL.connect_material_property(e, o, p)))
    loi = MEL.recompile_material(m) or []; i = mi('MI_Test', m)
    for h in ('BC', 'N', 'ORM'): MEL.set_material_instance_texture_parameter_value(i, h, nap('%s/T_Test_%s' % (T, h)))
    d = goc('M_Test_Dau'); e = MEL.create_material_expression(d, unreal.MaterialExpressionVectorParameter, -400, 0); dat(e, parameter_name='Mau', default_value=C(.5, .5, .5, 1)); MEL.connect_material_property(e, '', P.MP_BASE_COLOR)
    for k, (q, v, p) in enumerate((('KimLoai', 0., P.MP_METALLIC), ('Nham', .6, P.MP_ROUGHNESS))): e = MEL.create_material_expression(d, unreal.MaterialExpressionScalarParameter, -400, 200+k*100); dat(e, parameter_name=q, default_value=v); MEL.connect_material_property(e, '', p)
    loi += MEL.recompile_material(d) or []
    ds = [m, d, i]
    for t, c in dict(MI_Test_Khoi=(.4, .4, .4), MI_Test_DauTruoc=(.7, .03, .02), MI_Test_DauDinh=(.02, .12, .7)).items(): x = mi(t, d); MEL.set_material_instance_vector_parameter_value(x, 'Mau', C(*c, 1)); ds.append(x)
    x = mi('MI_Test_DinhThat', d); MEL.set_material_instance_vector_parameter_value(x, 'Mau', C(.31, .32, .34, 1)); MEL.set_material_instance_scalar_parameter_value(x, 'KimLoai', 1.); MEL.set_material_instance_scalar_parameter_value(x, 'Nham', .38); ds.append(x)
    for x in ds: EAL.save_loaded_asset(x, False)
    N.log('noi kenh', ok, 'loi bien dich', loi)
    if loi or not all(x[2] for x in ok): N.loi('vat lieu', ok, loi)
    for ten, v in dict(SM_Test_Khoi1m=['MI_Test_Khoi', 'MI_Test_DauTruoc', 'MI_Test_DauDinh'], SM_Test_Tuong=['MI_Test'], SM_Test_Giap=['MI_Test_Khoi']).items():
        sm = nap(T+'/'+ten); sl = [str(s.get_editor_property('imported_material_slot_name')) for s in sm.get_editor_property('static_materials')]
        for k in range(len(sl)): sm.set_material(k, nap(T+'/'+('MI_Test_'+sl[k] if ten == 'SM_Test_Khoi1m' else v[0])))
        EAL.save_loaded_asset(sm, False)
def canh():
    M = T+'/LV_A03'
    if EAL.does_asset_exist(M):
        LES.load_level(M); EAS.destroy_actors([a for a in EAS.get_all_level_actors() if not isinstance(a, (unreal.WorldSettings, unreal.Brush))])
    else: LES.new_level(M)
    def dat_luoi(p, vt, ten, s=(1, 1, 1), r=None):
        a = EAS.spawn_actor_from_object(nap(p), V(*vt), r or unreal.Rotator()); a.set_actor_label(ten); a.set_actor_scale3d(V(*s)); return a
    dat_luoi(T+'/SM_Test_Khoi1m', (0, -260, 0), 'Khoi1m'); dat_luoi(T+'/SM_Test_Tuong', (0, 0, 0), 'Tuong'); dat_luoi(T+'/SM_Test_Giap', (130, -330, 0), 'Giap')
    # hai đinh khối thật (cầu dẹt gắn trên tường) cạnh ba đinh vẽ bằng normal: cùng nguồn sáng thì bóng phải cùng phía
    for y in (23, -23): dat_luoi('/Engine/BasicShapes/Sphere', (15, y, 153.5), 'DinhThat', (.12, .21, .21)).static_mesh_component.set_material(0, nap(T+'/MI_Test_DinhThat'))
    dat_luoi('/Engine/BasicShapes/Plane', (0, 0, 0), 'San', (14, 14, 1)).static_mesh_component.set_material(0, nap(T+'/MI_Test_Khoi'))
    def sang(lop, vt, r, ten, **k):
        a = EAS.spawn_actor_from_class(lop, V(*vt), r); a.set_actor_label(ten); c = a.get_component_by_class(unreal.LightComponentBase); c.set_mobility(unreal.ComponentMobility.MOVABLE); dat(c, **k)
    sang(unreal.DirectionalLight, (0, 0, 500), rot(-55, 205), 'DenChinh', intensity=1.2)
    sang(unreal.RectLight, (300, 70, 75), rot(2.3, 193.8), 'DenSoi', intensity=10.0, intensity_units=unreal.LightUnits.CANDELAS, source_width=50.0, source_height=50.0, attenuation_radius=900.0, cast_shadows=False)
    sang(unreal.SkyLight, (0, 0, 300), rot(0, 0), 'Troi', source_type=unreal.SkyLightSourceType.SLS_SPECIFIED_CUBEMAP, cubemap=unreal.load_asset('/Engine/MapTemplates/Sky/DaylightAmbientCubemap'), intensity=.35)
    for ten, vt, r in (('MayTuong', (420, -100, 105), rot(-1, 166.6)), ('MayKhoi', (330, -420, 230), rot(-28, 154))):
        a = EAS.spawn_actor_from_class(unreal.SceneCapture2D, V(*vt), r); a.set_actor_label(ten); c = a.capture_component2d
        dat(c, capture_every_frame=False, capture_on_movement=False, always_persist_rendering_state=True, capture_source=unreal.SceneCaptureSource.SCS_FINAL_COLOR_LDR, fov_angle=42.0)
        st = c.get_editor_property('post_process_settings')
        for q, v in dict(auto_exposure_method=unreal.AutoExposureMethod.AEM_MANUAL, auto_exposure_apply_physical_camera_exposure=False, auto_exposure_bias=-.8, bloom_intensity=0.0, vignette_intensity=0.0, motion_blur_amount=0.0,
                         dynamic_global_illumination_method=unreal.DynamicGlobalIlluminationMethod.NONE, reflection_method=unreal.ReflectionMethod.NONE).items(): st.set_editor_property('override_'+q, True); st.set_editor_property(q, v)
        c.set_editor_property('post_process_settings', st)
    N.log('luu map', LES.save_current_level())

# ---------------------------------------------------------------- chụp, trả quyền cho editor sau mỗi khung
def chup(may, ten):
    a = next(x for x in EAS.get_all_level_actors() if x.get_actor_label() == may); c = a.capture_component2d; w = unreal.EditorLevelLibrary.get_editor_world()
    rt = unreal.RenderingLibrary.create_render_target2d(w, 1280, 720, unreal.TextureRenderTargetFormat.RTF_RGBA8_SRGB); c.set_editor_property('texture_target', rt)
    for _ in range(45): c.capture_scene(); yield
    unreal.RenderingLibrary.export_render_target(w, rt, RP, ten+'.png'); c.set_editor_property('texture_target', None)
    t = a.get_actor_transform(); N.bc.setdefault('goc_may', {})[ten] = [str(t.translation.to_tuple()), str(t.rotation.rotator().to_tuple()), c.get_editor_property('fov_angle')]; N.log('anh', ten)
def cho_giay(s):
    t = time.time()
    while time.time()-t < s: yield

def buoc1():
    for p in ('LV_A03', 'MI_Test', 'MI_Test_Khoi', 'MI_Test_DauTruoc', 'MI_Test_DauDinh', 'MI_Test_DinhThat', 'M_Test', 'M_Test_Dau', 'T_Test_BC', 'T_Test_N', 'T_Test_ORM', 'SM_Test_Giap', 'SM_Test_Khoi1m', 'SM_Test_Tuong'):
        if EAL.does_asset_exist(T+'/'+p) and not EAL.delete_asset(T+'/'+p): N.loi('khong xoa duoc ban thu cu', p)      # chỉ các tài nguyên do script này tạo
    N.bc['truoc_khi_nhap'] = dem(); luoi(); texture(); vat_lieu(); canh(); yield from cho_giay(4)
    yield from chup('MayKhoi', 'khoi_truoc_dinh'); yield from chup('MayTuong', 'nham_025'); N.bc['sau_lan_1'] = dem()
def buoc2():
    LES.load_level(T+'/LV_A03'); N.bc['truoc'] = dem(); tx = nap(T+'/T_Test_ORM'); dd = tx.get_path_name(); f = EX+'/T_Test_ORM.png'; md_truoc = md5(f); ten = set(); goi = []
    sub = unreal.get_editor_subsystem(unreal.ImportSubsystem); cb = lambda o: goi.append(o.get_path_name()); sub.on_asset_reimport.add_callable(cb)
    # Lớp cài đặt Auto Reimport không mở cho Python, nên chay_ue.sh khai sẵn trong Saved_a03 (chỉ theo dõi models/moi-truong/textures/Test)
    yield from cho_giay(12)      # trình theo dõi dựng lại sau 5 giây
    moi = os.environ.get('A03_NHAM', '0.75'); N.log(subprocess.run(['python', G+'/pipeline/a03/2_anh_thay_the.py', moi], capture_output=True, text=True, creationflags=0x08000000).stdout.strip()); t = time.time()
    while time.time()-t < 25 and not goi: yield
    tu_dong = any('T_Test_ORM' in x for x in goi); N.log('tu dong', tu_dong, 'sau %.1f s' % (time.time()-t), goi)
    if not tu_dong: nhap(f, T, 'T_Test_ORM', fbx=False)
    tx = nap(T+'/T_Test_ORM'); sub.on_asset_reimport.remove_callable(cb)
    N.bc['nhap_lai'] = dict(cach='tu dong (Auto Reimport)' if tu_dong else 'thu cong (AssetImportTask cung duong dan)', doi_tuong=goi, duong_dan_truoc=dd, duong_dan_sau=tx.get_path_name(), nguon=nguon(tx), md5_truoc=md_truoc, md5_sau=md5(f), srgb=tx.get_editor_property('srgb'), nen=str(tx.get_editor_property('compression_settings')))
    yield from cho_giay(3); yield from chup('MayTuong', 'nham_075'); EAL.save_loaded_asset(tx, False); N.bc['sau'] = dem(); N.log(N.bc['nhap_lai'])

def buoc3():
    """Thử riêng Auto Reimport: ghi 0,25 tại chỗ, chờ; rồi 0,75 kiểu đổi tên tệp tạm, chờ. Kết thúc luôn trả về 0,75."""
    LES.load_level(T+'/LV_A03'); N.bc['truoc'] = dem(); goi = []; f = EX+'/T_Test_ORM.png'
    unreal.get_editor_subsystem(unreal.ImportSubsystem).on_asset_reimport.add_callable(lambda o: goi.append((round(time.time()-t, 1), o.get_name())))
    t = time.time(); yield from cho_giay(10); ra = []
    for nham, kieu in (('0.25', 'tai_cho'), ('0.75', 'doi_ten')):
        goi.clear(); N.log(subprocess.run(['python', G+'/pipeline/a03/2_anh_thay_the.py', nham], capture_output=True, text=True, creationflags=0x08000000, env=dict(os.environ, A03_GHI=kieu)).stdout.strip()); t = time.time()
        while time.time()-t < 28 and not goi: yield
        yield from cho_giay(2); ra.append(dict(nham=nham, kieu_ghi=kieu, goi=list(goi), tu_dong=bool(goi))); N.log(ra[-1])
        if goi and nham == '0.25': yield from chup('MayTuong', 'tu_dong_ve_025')
    if not ra[-1]['tu_dong']: nhap(f, T, 'T_Test_ORM', fbx=False)
    yield from cho_giay(2); yield from chup('MayTuong', 'lan_3_ve_075'); EAL.save_loaded_asset(nap(T+'/T_Test_ORM'), False); N.bc['tu_dong'] = ra; N.bc['sau'] = dem()

def buoc4():
    """Hai lần xuất thật của Painter: chép từng bộ vào đúng models/moi-truong/textures/Test, nhập lại thủ công cùng đường dẫn, chụp cùng góc."""
    import shutil
    LES.load_level(T+'/LV_A03'); N.bc['truoc'] = dem(); ra = []
    for bo, anh in (('painter_025', 'nham_025'), ('painter_075', 'nham_075')):
        doi = []
        for h in ('BC', 'N', 'ORM'):
            f = '%s/T_Test_%s.png' % (EX, h); q = '%s/models/moi-truong/nguon/Test/%s/T_Test_%s.png' % (G, bo, h)
            if anh == 'nham_075' and md5(f) == md5(q): continue      # lần hai chỉ nhập lại tệp có đổi
            shutil.copyfile(q, f); nhap(f, T, 'T_Test_'+h, fbx=False); doi.append(h)
        tt = {}
        for h, (s, c) in dict(BC=(True, 'DEFAULT'), N=(False, 'NORMALMAP'), ORM=(False, 'MASKS')).items():
            t = nap(T+'/T_Test_'+h); ok = t.get_editor_property('srgb') == s and t.get_editor_property('compression_settings') == getattr(unreal.TextureCompressionSettings, 'TC_'+c) and not t.get_editor_property('flip_green_channel')
            tt[h] = dict(duong_dan=t.get_path_name(), nguon=nguon(t), md5=md5('%s/T_Test_%s.png' % (EX, h)), thiet_lap_giu_dung=bool(ok))
            if not ok: N.loi('thiet lap texture bi doi sau khi nhap lai', h)
        yield from cho_giay(4); yield from chup('MayTuong', anh)
        for h in doi: EAL.save_loaded_asset(nap(T+'/T_Test_'+h), False)
        ra.append(dict(bo=bo, nhap_lai=doi, texture=tt, dem=dem())); N.log(bo, 'nhap lai', doi, 'tong', ra[-1]['dem']['tong'], ra[-1]['dem']['theo_loai'])
    N.bc['lan'] = ra; N.bc['duong_dan_giong_nhau'] = N.bc['truoc']['duong_dan'] == ra[0]['dem']['duong_dan'] == ra[1]['dem']['duong_dan']

g = {'1': buoc1, '2': buoc2, '3': buoc3, '4': buoc4}[BUOC](); unreal.EditorPythonScripting.set_keep_python_script_alive(True); T0 = time.time()
def nhip(dt):
    xong = False
    try:
        next(g)
        if time.time()-T0 > 95: N.loi('qua 95 giay, dung'); xong = True
    except StopIteration: xong = True
    except Exception: N.loi('EXC', traceback.format_exc()); xong = True
    if xong: unreal.unregister_slate_post_tick_callback(H); N.chay(lambda: None); unreal.EditorPythonScripting.set_keep_python_script_alive(False)
H = unreal.register_slate_post_tick_callback(nhip)
