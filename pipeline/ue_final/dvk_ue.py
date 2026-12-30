# -*- coding: utf-8 -*-
"""Phần dùng chung của các script b*.py, chạy trong Unreal Editor (không phải commandlet).
Cách gọi API lấy theo pipeline/ue_import.py của bản mock (đã chạy được). Chỗ nào là API mới thì ghi [CHUA THU]."""
import unreal, os, re, json, time, traceback
import dvk_bang as B

EAL = unreal.EditorAssetLibrary
MEL = unreal.MaterialEditingLibrary
AT = unreal.AssetToolsHelpers.get_asset_tools()
SMS = unreal.get_editor_subsystem(unreal.StaticMeshEditorSubsystem)
MATDIR = B.UE + '/Materials'
EP = os.environ.get('DVK_FORCE') == '1'      # nhập lại tất cả
os.makedirs(B.KET_QUA, exist_ok=True)

class Nhom:
    """Nhật ký, báo cáo JSON và tệp dấu <nhóm>.OK (chay.bat đọc dấu này để biết có đi tiếp không)."""
    def __init__(s, ten):
        s.ten = ten; s.bc = {'nhom': ten, 'loi': [], 'canh_bao': [], 'moi': [], 'giu': 0}; s.t = time.time(); s.f = open('%s/%s.log' % (B.KET_QUA, ten), 'w', encoding='utf-8')
        if os.path.exists(s.dau()): os.remove(s.dau())
    def dau(s): return '%s/%s.OK' % (B.KET_QUA, s.ten)
    def _ghi(s, *a): x = ' '.join(str(q) for q in a); s.f.write(x+'\n'); s.f.flush(); return x
    def log(s, *a): unreal.log('DVKV2 '+s._ghi(*a))
    def canh(s, *a): x = s._ghi('CANH BAO', *a); s.bc['canh_bao'].append(x[9:]); unreal.log_warning('DVKV2 '+x)
    def loi(s, *a): x = s._ghi('LOI', *a); s.bc['loi'].append(x[4:]); unreal.log_warning('DVKV2 '+x)
    def chay(s, ham):
        try: ham()
        except Exception: s.loi('EXC', traceback.format_exc())
        s.bc['giay'] = round(time.time()-s.t, 1)
        with open('%s/%s.json' % (B.KET_QUA, s.ten), 'w', encoding='utf-8') as f: json.dump(s.bc, f, indent=1, ensure_ascii=False)
        s.log('XONG %s: moi=%d giu=%d canh_bao=%d loi=%d, %.0f s' % (s.ten, len(s.bc['moi']), s.bc['giu'], len(s.bc['canh_bao']), len(s.bc['loi']), s.bc['giay']))
        if not s.bc['loi']: open(s.dau(), 'w').close()
        s.f.close()

def dat(o, **k):
    for a, b in k.items(): o.set_editor_property(a, b)
def nap(p): return EAL.load_asset(p) if EAL.does_asset_exist(p) else None

# Dấu vân tay nằm trong metadata của chính tài nguyên, nên xóa tài nguyên là tự nhập lại, không cần tệp cache riêng.
def con_moi(p, dau):
    if EP: return None
    a = nap(p); return a if a and EAL.get_metadata_tag(a, 'DVKSig') == dau else None
def dong_dau(a, dau): EAL.set_metadata_tag(a, 'DVKSig', dau); EAL.save_loaded_asset(a, False)

def nhap(tep, thu_muc, ten, options=None, fbx=True):
    t = unreal.AssetImportTask(); dat(t, filename=tep, destination_path=thu_muc, destination_name=ten, automated=True, replace_existing=True, save=False)
    if fbx: dat(t, replace_existing_settings=True, options=options, factory=unreal.FbxFactory())
    AT.import_asset_tasks([t]); return [str(p) for p in t.get_editor_property('imported_object_paths')]
def ui_fbx():
    u = unreal.FbxImportUI(); dat(u, automated_import_should_detect_type=False, import_materials=False, import_textures=False, import_animations=False); return u

# ------------------------------------------------------------------ dựng đồ thị vật liệu
F1, F2, F3, F4 = (getattr(unreal.CustomMaterialOutputType, 'CMOT_FLOAT%d' % i) for i in (1, 2, 3, 4))
P = unreal.MaterialProperty
ST = unreal.MaterialSamplerType
class VatLieu:
    """Bọc việc tạo node. Nút là expression hoặc (expression, 'tên cổng ra')."""
    def __init__(s, nh, ten):
        s.nh, s.ten, s.p = nh, ten, '%s/%s' % (MATDIR, ten); s.y = 0; s.hong = 0
        s.m = nap(s.p)
        if s.m: MEL.delete_all_material_expressions(s.m)
        else: s.m = AT.create_asset(ten, MATDIR, unreal.Material, unreal.MaterialFactoryNew())
        # trạng thái nền, để dựng lại trên vật liệu cũ không dính cờ của lần trước
        dat(s.m, shading_model=unreal.MaterialShadingModel.MSM_DEFAULT_LIT, blend_mode=unreal.BlendMode.BLEND_OPAQUE, two_sided=False, tangent_space_normal=True)
    def E(s, lop, x=-1600, **k):
        s.y += 90; e = MEL.create_material_expression(s.m, lop, x, s.y)
        if k: dat(e, **k)
        return e
    def noi(s, tu, den, cong):
        a, o = tu if isinstance(tu, tuple) else (tu, '')
        if not MEL.connect_material_expressions(a, o, den, cong): s.hong += 1; s.nh.loi('noi node', s.ten, type(a).__name__, o, '->', type(den).__name__, cong)
    def ra(s, tu, prop):
        a, o = tu if isinstance(tu, tuple) else (tu, '')
        if not MEL.connect_material_property(a, o, prop): s.hong += 1; s.nh.loi('noi vao vat lieu', s.ten, prop)
    def so(s, ten, v): return s.E(unreal.MaterialExpressionScalarParameter, -2000, parameter_name=ten, default_value=float(v))
    def mau(s, ten, v): return s.E(unreal.MaterialExpressionVectorParameter, -2000, parameter_name=ten, default_value=unreal.LinearColor(*(tuple(v)+(1,))[:4]))
    def cong_tac(s, ten, dung, sai, md=False):
        e = s.E(unreal.MaterialExpressionStaticSwitchParameter, -700, parameter_name=ten, default_value=md); s.noi(dung, e, 'True'); s.noi(sai, e, 'False'); return e
    def uv(s, kenh=0): return s.E(unreal.MaterialExpressionTextureCoordinate, -2300, coordinate_index=kenh)
    def nhan(s, a, b): e = s.E(unreal.MaterialExpressionMultiply, -2100); s.noi(a, e, 'A'); s.noi(b, e, 'B'); return e
    def anh(s, ten, tex, uv=None, chung=False):
        """Tham số texture. chung=True: dùng sampler chung (Shared: Wrap) để không vượt 16 sampler."""
        t = tim_texture(tex)
        if t is None: raise RuntimeError('chưa có %s, chạy b1_texture.py trước' % tex)
        loai = {'mau': ST.SAMPLERTYPE_COLOR, 'phap_tuyen': ST.SAMPLERTYPE_NORMAL, 'mat_na': ST.SAMPLERTYPE_MASKS}[B.HAU_TO[tex.rpartition('_')[2]]]
        e = s.E(unreal.MaterialExpressionTextureSampleParameter2D, -1700, parameter_name=ten, texture=t, sampler_type=loai)
        if chung: dat(e, sampler_source=unreal.SamplerSourceMode.SSM_WRAP_WORLD_GROUP_SETTINGS)   # [CHUA THU]
        if uv is not None: s.noi(uv, e, 'UVs')
        return e
    def bo(s, tien, tex, uv=None, chung=False): return {k: s.anh(tien+k, '%s_%s' % (tex, k), uv, chung) for k in ('BC', 'N', 'ORM')}
    def ma(s, code, kieu, x=-900, **vao):
        e = s.E(unreal.MaterialExpressionCustom, x, code=re.sub(r'\bss\(', 'smoothstep(', code), output_type=kieu); arr = []
        for n in vao: c = unreal.CustomInput(); c.set_editor_property('input_name', n); arr.append(c)
        e.set_editor_property('inputs', arr)
        for n, v in vao.items(): s.noi(v, e, n)
        return e
    def nhieu(s, vt, ten, chu_ky_cm, bac):
        """Nhiễu 0..1 quanh 0,5 theo tọa độ thế giới, chu kỳ cho bằng cm. Cùng loại node với bản mock."""
        n = s.E(unreal.MaterialExpressionNoise, -1500, noise_function=unreal.NoiseFunction.NOISEFUNCTION_GRADIENT_TEX3D, levels=bac, output_min=0.0, output_max=1.0, turbulence=False)
        s.noi(s.nhan(vt, s.so(ten, 1.0/chu_ky_cm)), n, ''); return n
    def xong(s, dau, dung_cho=()):
        U = {'instance': ('used_with_instanced_static_meshes', 'MATUSAGE_INSTANCED_STATIC_MESHES'), 'xuong': ('used_with_skeletal_mesh', 'MATUSAGE_SKELETAL_MESH'), 'nanite': ('used_with_nanite', 'MATUSAGE_NANITE')}
        for u in dung_cho:
            try: s.m.set_editor_property(U[u][0], True)
            except Exception as e:
                try: MEL.set_base_material_usage(s.m, getattr(unreal.MaterialUsage, U[u][1]), True)   # [CHUA THU]
                except Exception as e2: s.nh.loi('co su dung', s.ten, u, e, e2)
        er = MEL.recompile_material(s.m) or []      # 5.9 trả danh sách lỗi biên dịch
        for x in er: s.nh.loi('bien dich', s.ten, x)
        if not er and not s.hong: dong_dau(s.m, dau)      # hỏng thì không đóng dấu để lần sau dựng lại
        else: EAL.save_loaded_asset(s.m, False)
        s.nh.bc['moi'].append(s.p); s.nh.log('vat lieu goc', s.ten, 'loi', len(er)+s.hong); return s.m

_tex = {}
def tim_texture(ten):
    if not _tex: _tex.update({t['ten']: t['dich']+'/'+t['ten'] for t in B.ds_texture()})
    return nap(_tex[ten]) if ten in _tex else None
def nap_mi(ten): return nap('%s/%s' % (MATDIR, ten)) if ten else None
def ban_kinh(sm): return sm.get_bounds().sphere_radius
def co_man_hinh(R, m):
    """Cỡ màn hình của LOD ở khoảng cách m mét: 2*R*max(P00,P11)/2/D như ComputeBoundsScreenSize; FOV ngang 75, 16:9."""
    import math
    return 1.0/math.tan(math.radians(37.5))*16/9*R/(m*100.0)
