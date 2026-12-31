---
name: ue-nhap-va-dung-map
description: Dùng khi cần nhập texture, FBX, skeletal, animation, dựng vật liệu và dựng map trong Unreal bằng Python không mở cửa sổ, hoặc chụp ảnh game chạy ẩn. Từ khóa - ExecutePythonScript, FbxFactory, Interchange, MaterialEditingLibrary, HISM, placements JSON, RenderOffscreen, HighResShot.
tools: Unreal Engine 5.9.0 (changelist 61469031), Python trong editor, Git Bash trên Windows 11, RTX 3080
---

# Nhập tài nguyên và dựng map UE bằng script, không mở cửa sổ

## Dùng khi nào

- Có sẵn FBX, PNG và JSON tọa độ, cần đưa vào UE lặp lại nhiều lần mà không bấm tay.
- Cần chụp ảnh hoặc chạy thử game trên máy người khác đang dùng, không chiếm màn hình.

## Tóm tắt

- Chạy **editor đầy đủ** với `-ExecutePythonScript` và `-RenderOffscreen`. Đừng dùng `-run=pythonscript`: commandlet không có StaticMesh/LevelEditorSubsystem.
- Tắt Interchange cho FBX bằng một cvar trong ini, rồi mọi thứ (kể cả `import_lod`) đi `FbxFactory` cũ, tham số đọc được và ổn định.
- Ghi **dấu vân tay vào metadata của chính asset**. Tệp không đổi thì bỏ qua; asset hỏng thì không đóng dấu, lần sau tự làm lại.
- Mỗi nhóm việc ghi tệp `.OK` khi 0 lỗi. Script gọi đọc `.OK`, đừng tin mã thoát của UE.
- Map là **sản phẩm sinh ra**: xóa hết actor rồi đặt lại từ JSON. Đừng đặt tay gì vào map đó.
- Đặt thuộc tính xong phải đọc lại; lưu map xong phải nạp map khác rồi nạp lại mới tin.
- Tắt biên dịch texture không đồng bộ trước khi đo cỡ hoặc chụp ảnh, nếu không cỡ báo 32 và nhân vật trắng đen.
- Trong Git Bash phải `export MSYS_NO_PATHCONV=1`, nếu không `/Game/...` bị đổi thành đường dẫn Windows.

## Quy trình

Ví dụ lấy từ dự án `<gốc repo>` (viết tắt `<DA>`). Script ở `<DA>\pipeline\ue_final`.

1. **Kiểm nguồn bằng Python thường, không cần UE.** `kiem_truoc.py` đọc FBX nhị phân (`dvk_fbx.py`), PNG, JSON và đối chiếu slot vật liệu, UV, màu đỉnh, tọa độ. Kết quả mẫu: 71 texture, 54 lưới (91 FBX), 27.796 vật. Lỗi bắt ở đây rẻ hơn nhiều so với một lượt mở UE.
2. **Chuẩn bị dự án.** Trong `Config/DefaultEngine.ini` thêm `[ConsoleVariables]` rồi `Interchange.FeatureFlags.Import.FBX=0`. Bật plugin PythonScriptPlugin, EditorScriptingUtilities (chỉ cho Editor, xem [ue-dong-goi](ue-dong-goi.md)).
3. **Texture** (`b1_texture.py`, 77 s kể cả mở UE). Kiểu nén theo hậu tố tên:

   | Hậu tố | sRGB | Nén | Ghi chú |
   |---|---|---|---|
   | `_BC` | bật | TC_DEFAULT, da và tóc TC_BC7 | lá, cỏ, tóc: `do_scale_mips_for_alpha_coverage=True`, `alpha_coverage_thresholds=Vector4(0,0,0,ngưỡng)`, ngưỡng 0,33–0,4 |
   | `_N` | tắt | TC_NORMALMAP | `flip_green_channel=False` nếu nguồn đã là DirectX |
   | `_ORM`, `_Mask` | tắt | TC_MASKS | |

4. **Vật liệu gốc và instance** (`b2_vat_lieu.py`, khoảng 33 s trong script). Dựng graph bằng `MaterialEditingLibrary`, phần khó viết HLSL trong `MaterialExpressionCustom`.
5. **Lưới tĩnh** (`b3_luoi.py`, 219 s cho đủ bộ). Nhập LOD0, nhập LOD1+ từ tệp `_LODn.fbx`, đặt cỡ màn hình, gán vật liệu theo `imported_material_slot_name`, Nanite, va chạm, rồi so với FBX.
6. **Nhân vật và clip** (`b4_nhan_vat.py`). Skeletal trước, clip sau, đóng dấu lưới sau cùng. Lưới đổi thì nhập lại mọi clip. Số liệu cho C++ ghi vào một DataAsset.
7. **Dựng map** (`b5_canh.py`, 4 s trong script, 20–60 s kể cả mở UE). Địa hình, vật rải, tường vô hình, ánh sáng, PlayerStart, GameMode.
8. **Kiểm sau nhập** (`b6_kiem_sau.py`, chỉ đọc).
9. **Chạy game ẩn để chụp** (`trong_game.py` với một kế hoạch JSON) rồi mở ảnh ra xem.

Trục khi xuất từ Blender (`axis_forward='-Z', axis_up='Y'`, `FBX_SCALE_NONE`): `ue = (100·bx, −100·by, 100·bz)`. FBX lật V ở **mọi** kênh UV, nên UV1 dùng để chứa dữ liệu phải đọc `1 - UV1.y`. Dựng cảnh trong Blender: [moi-truong-theo-script](moi-truong-theo-script.md).

## Lệnh chạy

Một script Python trong editor ẩn (nguyên từ `pipeline/ue_final/ue_canh.sh`):

```bash
"$UE" "$PJ" -ExecutePythonScript="pipeline/ue_final/$n.py" -unattended -nosplash -nosound -RenderOffscreen -stdout > $K/${n}_ue.log 2>&1
```

`$UE` là `UnrealEditor-Cmd.exe`, `$PJ` là đường dẫn tuyệt đối tới `.uproject`.

| Cờ | Để làm gì |
|---|---|
| `-RenderOffscreen` | có GPU, không có cửa sổ, không cướp tiêu điểm |
| `-unattended -nosplash -nosound` | không hộp thoại, không ảnh chào, không tiếng |
| `-stdout`, `-abslog=<tệp>` | log ra luồng hoặc ra đúng một tệp |
| `-DisablePlugins=XInputDevice,GameInput,GameInputWindows` | lượt ẩn không nhận tay cầm thật đang cắm |
| `-dpcvars=Editor.AsyncTextureCompilation=0,Editor.AsyncStaticMeshCompilation=0,Editor.AsyncSkinnedAssetCompilation=0` | asset biên dịch xong mới vẽ |
| `-ForceEnablePython -ExecCmds="py <tệp>"` | chạy Python bên trong `-game` |
| `-benchmark -fps=30 -dumpmovie` | xuất từng khung ở nhịp cố định để ghép phim |

## Công thức dùng lại

**Dấu vân tay và nhập** (`pipeline/ue_final/dvk_ue.py`):

```python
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
```

Dấu nên gồm: phiên bản script, mtime và cỡ mọi tệp nguồn, tham số ảnh hưởng tới kết quả (`dau_cua()` trong `b3_luoi.py`). Với vật liệu, dấu là md5 của chính script dựng graph.

**Đầu mỗi script** (`pipeline/ue_final/b3_luoi.py`). `__file__` có sẵn, nhưng thư mục script không chắc nằm trong `sys.path`, và module cũ còn trong bộ nhớ nếu editor đang mở:

```python
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
for _m in ('dvk_bang', 'dvk_ue', 'dvk_fbx'): sys.modules.pop(_m, None)
sys.dont_write_bytecode = True
import unreal, dvk_bang as B, dvk_fbx
from dvk_ue import *
```

**Lưới tĩnh** (`pipeline/ue_final/b3_luoi.py`). Cần giữ màu đỉnh thì đặt `VertexColorImportOption.REPLACE`:

```python
def nhap_lod0(m):
    u = ui_fbx(); dat(u, import_mesh=True, import_as_skeletal=False, mesh_type_to_import=unreal.FBXImportType.FBXIT_STATIC_MESH)
    dat(u.get_editor_property('static_mesh_import_data'), combine_meshes=True, import_uniform_scale=1.0, convert_scene=True, convert_scene_unit=False, force_front_x_axis=False, transform_vertex_to_absolute=True,
        auto_generate_collision=False, one_convex_hull_per_ucx=True, generate_lightmap_u_vs=False, remove_degenerates=True, build_nanite=False,
        normal_import_method=unreal.FBXNormalImportMethod.FBXNIM_IMPORT_NORMALS, vertex_color_import_option=unreal.VertexColorImportOption.REPLACE)
    nhap(m['lod'][0], m['dich'], m['ten'], u); return nap(m['dich']+'/'+m['ten'])
# ...
def nhap_lod(m, sm):    # [CHUA THU] import_lod, set_lod_screen_sizes
    for i, f in enumerate(m['lod'][1:], 1):
        if SMS.import_lod(sm, i, f) != i: N.loi(m['ten'], 'không nhập được LOD', i); return
# ...
def nanite(m, sm):
    ns = SMS.get_nanite_settings(sm)
    if ns.get_editor_property('enabled') == m['nanite'] and not (m['nanite'] and m['dia_hinh']): return
    dat(ns, enabled=m['nanite'])
    # Va chạm địa hình đọc từ lưới dự phòng của Nanite (StaticMesh.cpp, GetPhysicsTriMeshData), nên phải giữ đủ 100% tam giác. [CHUA THU]
    if m['dia_hinh']: dat(ns, generate_fallback=unreal.NaniteGenerateFallback.ENABLED, fallback_target=unreal.NaniteFallbackTarget.PERCENT_TRIANGLES, fallback_percent_triangles=1.0)
    SMS.set_nanite_settings(sm, ns, True)
```

**Cỡ màn hình của LOD theo mét** (`pipeline/ue_final/dvk_ue.py`), FOV ngang 75, khung 16:9:

```python
def co_man_hinh(R, m):
    """Cỡ màn hình của LOD ở khoảng cách m mét: 2*R*max(P00,P11)/2/D như ComputeBoundsScreenSize; FOV ngang 75, 16:9."""
    import math
    return 1.0/math.tan(math.radians(37.5))*16/9*R/(m*100.0)
```

**Skeletal và clip** (`pipeline/ue_final/b4_nhan_vat.py`, trích):

```python
        u = ui_fbx(); dat(u, import_mesh=True, import_as_skeletal=True, mesh_type_to_import=unreal.FBXImportType.FBXIT_SKELETAL_MESH, create_physics_asset=False)
        if EAL.does_asset_exist(SKEL): dat(u, skeleton=EAL.load_asset(SKEL))
        dat(u.get_editor_property('skeletal_mesh_import_data'), import_uniform_scale=1.0, convert_scene=True, convert_scene_unit=False, force_front_x_axis=False, import_morph_targets=False, use_t0_as_ref_pose=False,
            normal_import_method=unreal.FBXNormalImportMethod.FBXNIM_IMPORT_NORMALS, update_skeleton_reference_pose=True)
        N.log('nhập SK', nhap(NV['sk'], CHAR, 'SK_NuHiepSi', u)); sk = nap(SKP)
# ...
    u = ui_fbx(); dat(u, import_mesh=False, import_as_skeletal=True, import_animations=True, mesh_type_to_import=unreal.FBXImportType.FBXIT_ANIMATION, skeleton=skel)
    dat(u.get_editor_property('anim_sequence_import_data'), import_uniform_scale=1.0, convert_scene=True, convert_scene_unit=False, force_front_x_axis=False, animation_length=unreal.FBXAnimationLengthImportType.FBXALIT_EXPORTED_TIME,
        import_bone_tracks=True, remove_redundant_keys=False, use_default_sample_rate=False)
    ra = nhap(f, ANIM, ten, u)
    if not EAL.does_asset_exist(p) and ra: EAL.rename_asset(ra[0].split('.')[0], p)      # tên theo take
```

**Node vật liệu** (`pipeline/ue_final/dvk_ue.py`). `noi`, `ra` kiểm giá trị trả về vì nối sai tên cổng không ném lỗi:

```python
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
# ...
    def ma(s, code, kieu, x=-900, **vao):
        e = s.E(unreal.MaterialExpressionCustom, x, code=re.sub(r'\bss\(', 'smoothstep(', code), output_type=kieu); arr = []
        for n in vao: c = unreal.CustomInput(); c.set_editor_property('input_name', n); arr.append(c)
        e.set_editor_property('inputs', arr)
        for n, v in vao.items(): s.noi(v, e, n)
        return e
# ...
        er = MEL.recompile_material(s.m) or []      # 5.9 trả danh sách lỗi biên dịch
        for x in er: s.nh.loi('bien dich', s.ten, x)
        if not er and not s.hong: dong_dau(s.m, dau)      # hỏng thì không đóng dấu để lần sau dựng lại
        else: EAL.save_loaded_asset(s.m, False)
```

**Mở map và dọn an toàn** (`pipeline/ue_final/b5_canh.py`):

```python
def mo_map():
    if EAL.does_asset_exist(MAP):
        if not LES.load_level(MAP): raise RuntimeError('không mở được '+MAP)
    elif not LES.new_level(MAP): raise RuntimeError('không tạo được '+MAP)
    w = UES.get_editor_world()
    if B.CH['ten_map'] not in w.get_path_name(): raise RuntimeError('map đang mở là %s, dừng để không xóa nhầm' % w.get_path_name())
    n = 0
    for a in EAS.get_all_level_actors():
        if isinstance(a, (unreal.WorldSettings, unreal.Brush)) and not isinstance(a, unreal.PostProcessVolume): continue
        EAS.destroy_actor(a); n += 1
    N.log('map', MAP, 'xóa', n, 'actor cũ'); return w
```

**Rải hàng chục nghìn vật** (`pipeline/ue_final/b5_canh.py`). `DVKInstances` là actor C++ chỉ chứa một HISM, dữ liệu lưu trong map. Nhóm theo (loại, lưới, có va chạm):

```python
    for (trk, n, cham), xs in inst.items():
        a = sinh(unreal.DVKInstances, ten='INST_%s_%s%s' % (trk, n, '' if cham else '_nocol'), tm='Instances/'+trk); c = a.get_editor_property('instances'); c.set_static_mesh(luoi(n)); c.set_collision_profile_name('BlockAll' if cham else 'NoCollision')
        cull = B.theo_tien_to(C['cull_cm'], n); wpo = B.theo_tien_to(C['wpo_tat_xa_cm'], n)
        if cull: c.set_cull_distances(int(cull[0]), int(cull[1]))
        if any(n.startswith(t) for t in C['khong_do_bong']): c.set_cast_shadow(False); dat(c, affect_distance_field_lighting=False, affect_dynamic_indirect_lighting=False)
# ...
        if n.startswith(tuple(C.get('bong_cung', []))): dat(c, shadow_cache_invalidation_behavior=unreal.ShadowCacheInvalidationBehavior.RIGID)      # U1: gió không làm mới bóng cây
        c.add_instances(xs, False, True)
        if c.get_instance_count() != len(xs): N.loi(n, 'có', c.get_instance_count(), 'instance, cần', len(xs))
```

**Đổi thuộc tính trên map đã lưu rồi chứng minh là đã lưu** (`pipeline/ue_final/b7_bong.py`):

```python
    if not LES.load_level(MAP): N.loi('không mở được map'); return
    t = doc('TRƯỚC')
    for a, c, n in nhom():
        if n.startswith(tuple(C['bong_cung'])): a.modify(); dat(c, **{K: RIGID})
    if not LES.save_current_level(): N.loi('không lưu được map'); return
    LES.load_level('/Engine/Maps/Entry'); LES.load_level(MAP); s = doc('SAU NẠP LẠI')
    if t[:2] != s[:2] or not s[2] or any('RIGID' not in x[2] for x in s[2]): N.loi('nạp lại không khớp')
    N.bc['moi'].append(MAP)
N.chay(chinh)

```

**Game ẩn, chụp ảnh** (`pipeline/ue_final/trong_game.py`): vòng lặp gắn vào `unreal.register_slate_post_tick_callback(nhip)`, mỗi bước đặt máy ảnh, chờ 2,5 s, xóa tệp cũ, gọi `HighResShot`, chờ tệp hiện:

```python
        elif T['pha'] == 2 and t-T['t0'] >= b.get('cho', 2.5):
            if 'do' in b: T['khung'] = []; con('csvprofile start filename=%s.csv' % b['do']['ten']); T.update(pha=3, t0=t)
            elif 'anh' in b:
                p = b['anh'].replace('\\', '/'); os.makedirs(os.path.dirname(p), exist_ok=True)
                if os.path.exists(p): os.remove(p)
                con('HighResShot %d filename="%s"' % (b.get('phong', 1), p)); T.update(pha=4, t0=t)
            else: T.update(pha=1, i=T['i']+1)
# ...
        elif T['pha'] == 4 and (os.path.exists(b['anh']) and t-T['t0'] > .5 or t-T['t0'] > 8): log('ANH', b['anh'], os.path.exists(b['anh'])); T.update(pha=1, i=T['i']+1)
# ...
def ket():
    unreal.unregister_slate_post_tick_callback(H)
    if KH.get('ket_qua'): json.dump(KQ, open(KH['ket_qua'], 'w', encoding='utf-8'), indent=1)
    log('XONG', T['i'], '/', len(KH['buoc'])); S.quit_game(W, None, unreal.QuitPreference.QUIT, True)
log('bat dau, world', W); H = unreal.register_slate_post_tick_callback(nhip)
```

## Chạy biến thể mà không đụng bản chính

| Biến môi trường | Tác dụng |
|---|---|
| `DVK_NHAN_VAT` | Thư mục nhân vật khác cho `b4_nhan_vat` |
| `DVK_ANIM_INFO` | Tệp `anim_info.json` khác |
| `DVK_TEP_PJ` | Tệp `.uproject` khác cho `ue_canh.sh` |
| `DVK_PJ` | Thư mục dự án khác cho `quay_fx.sh` |

- Chỉ đổi mã: dự án tạm có `Content` là junction trỏ về Content chính (`Luu_tu_nhap/dvk_tam`). **Đừng xóa đệ quy thư mục này và đừng nhập tài nguyên qua nó**: cả hai đều đụng Content thật.
- Đổi tài nguyên: chép hẳn Content (`Luu_tu_nhap/dvk_luc`, 772 MB). Nạp xong so giờ tệp bên bản chính để chắc nó không đổi.
- Mẫu đầy đủ: `Luu_tu_nhap/luc_hang.sh`.

## API: cái nào chạy, cái nào không

| Việc | Kết quả ở 5.9 |
|---|---|
| `unreal.get_editor_subsystem(StaticMeshEditorSubsystem / LevelEditorSubsystem / EditorActorSubsystem)` | chạy trong editor đầy đủ, không có trong commandlet |
| `AssetToolsHelpers.import_asset_tasks` với `FbxFactory` | chạy khi Interchange FBX đã tắt |
| `StaticMeshEditorSubsystem.import_lod`, `set_lod_screen_sizes`, `set_nanite_settings` | chạy; `import_lod` trả lại chỉ số LOD nếu thành công |
| `MaterialEditingLibrary.recompile_material` | chạy, trả về danh sách lỗi biên dịch |
| `AnimationLibrary` thêm notify, `AnimMontageFactory`, `DataAssetFactory` | chạy |
| Ghi `USkeleton.BoneTree` (Translation Retargeting) | Python không ghi được. Viết một UFUNCTION C++ gọi `SetBoneTranslationRetargetingMode` (`Source/DaoVongKiem/DVKEditorTools.cpp`) |
| Dựng AnimGraph | Python không làm được. Viết AnimInstance C++ |
| `MaterialEditingLibrary` trong `-game` | bị chặn; dùng MaterialInstanceDynamic |
| `unreal.log` trong `-game` | không ra stdout; dùng `unreal.log_warning` |
| Đổi thuộc tính component khi game đang chạy | phải `set_visibility(False)` rồi `True` để tạo lại render state; đèn gọi `set_intensity` |

### Bản sao riêng cho một bộ vũ khí (giáo)
`pipeline/ue_giao/`: `u1_xuat.py` (Blender) → `u2_nhap.py` (Unreal) → `dich.sh` → `thu.sh`.
- Bản sao cả dự án, script nhập có `assert` đường dẫn dự án ở dòng đầu để không ghi nhầm vào bản gốc.
- **Không cần xuất lưới nhân vật:** chỉ xuất xương kèm key, nhập lên skeleton có sẵn. Tên và tỉ lệ xương phải giữ nguyên.
- Vũ khí được chép chuyển động vào xương `Sword_R`, có cả khóa vị trí. Clip để tại chỗ; quãng đi ghi ra JSON.
- Phần lắc nhỏ của hông giữ lại trong clip, phần quãng đi đã làm mượt đưa ra capsule. Đưa hết ra capsule thì camera sẽ rung **(suy ra)**.
- Kiểm: độ dài clip trong Unreal lệch JSON dưới 0,02 giây, script in `LECH` nếu sai.
- `thu.sh` bấm phím thật trong bản `-game`, quay khung và ghi quãng đi. `-saveddirsuffix` cho mỗi lượt một thư mục riêng, nên chạy hai map song song được.
- Chỉ đổi động tác thì không phải biên dịch: `u1_xuat.py -- Danh` rồi `u2_nhap.py`.

## Đã thử và bỏ

| Cách thử | Kết quả | Vì sao bỏ | Khi nào nên thử lại |
|---|---|---|---|
| `-run=pythonscript -nullrhi` | chạy được script thăm dò | thiếu subsystem của lưới tĩnh và level | chỉ đọc metadata, không cần GPU |
| Cache mtime trong tệp JSON riêng (`pipeline/ue_import.py`) | chạy được | xóa asset thì cache vẫn nói "đã nhập" | không nên |
| Tin mã thoát của `UnrealEditor-Cmd` | không phân biệt được lỗi trong script | script tự bắt ngoại lệ để ghi báo cáo, UE vẫn thoát bình thường | không nên |
| Kiểm "editor đang mở" bằng `tasklist` nối ống sang `find` | không chặn được, UE chạy thật ngoài ý muốn | `find` của Git Bash che lệnh `find` của Windows | gọi `%SystemRoot%\System32\find.exe` đủ đường dẫn, thêm biến cho phép `DVK_CHO_PHEP_UE=1` |
| Sửa trực tiếp trong map sinh ra | mất ở lượt dựng sau | b5 xóa hết actor | sửa JSON; hoặc script vá riêng kiểu `b7_bong.py` và cập nhật cả nguồn |

## Bẫy

| Dấu hiệu | Nguyên nhân | Cách xử lý |
|---|---|---|
| UE báo không thấy map `C:/Program Files/Git/Game/...` | MSYS đổi đường dẫn | `export MSYS_NO_PATHCONV=1` |
| Mọi texture báo cỡ 32 | đọc khi nền chưa biên dịch xong | lệnh console `Editor.AsyncTextureCompilation 0` trước khi đọc |
| Nhân vật trắng đen ở vài ảnh đầu | texture biên dịch không đồng bộ, không phải lỗi vật liệu | cờ `-dpcvars` ở trên |
| Địa hình Nanite va chạm thô, chân lún | va chạm đọc từ fallback mesh của Nanite | fallback 100% tam giác và `CTF_USE_COMPLEX_AS_SIMPLE` |
| LOD cũ còn sót khi số LOD giảm | nhập đè không xóa LOD | `remove_lods` trước khi nhập lại |
| Mất vật liệu sau khi xuất lại từ Blender | slot thành `M_Bark.002` | cắt hậu tố số khi tra bảng (`slot_sach()` trong `dvk_bang.py`) và so với bản cũ |
| Vật liệu nhiều lớp (đất 6 bộ, mỗi bộ 3 ảnh) vượt giới hạn 16 sampler | mỗi texture chiếm một sampler | `sampler_source=SSM_WRAP_WORLD_GROUP_SETTINGS` |
| Clip nhập ra tên lạ | FBX cũ đặt tên theo take | `rename_asset` về tên mong muốn |
| Mảng ca rô xám dưới đất | ảnh chụp khi bật `ShowFlag.Collision 1` | chụp lại không bật cờ trước khi đi tìm lỗi vật liệu |
| Map bị ghi đè sau khi đã bảo dừng | lượt dựng đang xếp hàng vẫn chạy tiếp | rút hàng chờ trước, sao lưu `.umap` trước mỗi lần dựng |
| Không lưu được asset | hai tiến trình UE cùng ghi Content | một khóa chung cho mọi lượt UE (`khoa.sh`), mỗi tiến trình một tên khóa |
| Chỉ số khung trong log lệch ảnh | `MovieFrame` N chứa hình của khung game N−1 | dữ liệu khung `f` đi với ảnh `f+1`; nghi thì đo vật chuyển động nhanh |
| Clip nhập xong, quãng đi vẫn cũ | `b4_nhan_vat` lấy bảng tốc độ từ `anim_info.json`, không từ FBX | cập nhật cả hai, xem [ghep-animation](ghep-animation.md) mục 13 |
| Khung phim bị lượt sau ghi đè | `-dumpmovie` luôn ghi `Saved/Screenshots/WindowsEditor/MovieFrame*` | dời khung sang thư mục riêng **trước** khi nhả khóa (`quay_phim.sh`) |
| Vỏ cây tối thêm khi bật AO vật liệu | graph đã nhân AO vào màu, lại nối cổng AO, thành nhân hai lần | chọn một chỗ |

## Cổng kiểm

| Phép thử | Ngưỡng | Cách đo | Bẫy của chính phép đo |
|---|---|---|---|
| Nhập lần hai | `moi=0`, số asset không tăng | chạy lại nhóm, đọc dòng `XONG` | đổi `VER` thì mọi thứ thành mới, không phải lỗi |
| Hộp bao so với FBX | lệch ≤ 0,2 cm | `b3_luoi.py` so `get_bounding_box` với `dvk_fbx.tom_tat` | FBX phải đổi trục trước khi so |
| Số khối UCX | bằng số trong FBX | `get_convex_collision_count` | |
| Màu đỉnh, UV1 | còn đủ | `has_vertex_colors`, `get_num_uv_channels ≥ 2` | chỉ báo có, không báo đúng giá trị |
| Độ dài clip | sai ≤ 0,02 s | `get_play_length` so với JSON của bên xuất | clip và JSON phải cùng bộ |
| Số vật trong map | bằng số trong placements theo từng lưới | `b6_kiem_sau.py` nạp lại map và đếm instance | |
| Không trỏ về bộ cũ | 0 | asset registry `get_dependencies` | chuỗi đường dẫn trong C++ không hiện ở đây |
| Ảnh trong game | mở ra xem bằng mắt | `trong_game.py` | đo pixel không thay được mắt; ảnh khung đầu có thể chưa tải xong |

## Chưa giải quyết

- Chưa chạy bộ này qua Interchange, nên không biết Interchange có cho cùng kết quả hay không **(chưa kiểm)**.
- Một số chú thích `[CHUA THU]` còn trong script là chữ cũ. b1–b6 đã chạy thật với 0 lỗi ngày 23-12-2026.
- Đường dẫn dự án viết cứng trong nhiều script. Mang sang dự án khác phải sửa `UE`, `PJ` và `goc_ue` trong `cau_hinh.json`.

## Bài học từ làng chợ cháy (31-12-2026)
- **Chạy bước kiểm map trong một lượt Unreal riêng.** Chạy chung lượt với bước nhập thì báo nhầm texture cỡ 32, vì texture còn đang biên dịch.
- **Gộp nhiều bước nhập vào một lần mở editor** để đỡ thời gian khởi động: `ue_canh.sh py nhieu_nhom DVK_NHOM=b1_texture,b2_vat_lieu,b3_luoi,b5_canh`. Dừng ở nhóm lỗi đầu tiên.
- **Thay lưới bằng cách trùng tên:** `dvk_bang.py` đọc `Village`, rồi `VillageProps`, `VillageHouse`, `VillageHero`; thư mục sau thắng. Map và tệp bố trí không phải đổi.
- **Chữ ký nhập gồm ngày giờ và dung lượng tệp nguồn.** Chép dự án sang chỗ khác làm đổi ngày giờ, nên texture không ai sửa vẫn bị nhập lại và hiện ra trong git. Đọc `DVKSig` trong `.uasset` để biết lý do. Muốn hết hẳn thì đổi chữ ký sang mã băm (chưa làm).
- **Chép `.umap` sang tên khác thì không mở được đúng world.** Cần thử map cũ thì cất map mới, chép map cũ vào đúng tên, đo, rồi trả lại và so mã băm.

## Nguồn

- Script: `<DA>\pipeline\ue_final\` gồm `dvk_ue.py`, `dvk_bang.py`, `dvk_fbx.py`, `b1_texture.py`, `b2_vat_lieu.py`, `b2_troi.py`, `b3_luoi.py`, `b4_nhan_vat.py`, `b5_canh.py`, `b6_kiem_sau.py`, `b7_bong.py`, `kiem_truoc.py`, `ue_canh.sh`, `trong_game.py`, `quay_phim.sh`, `khoa.sh`, `chay.bat`, `cau_hinh.json`, `HUONG_DAN.md`.
- Bản đầu, đơn giản hơn: `<DA>\pipeline\ue_import.py`, `<DA>\pipeline\ue_level.py`, `<DA>\pipeline\ue_py.bat`.
- Kết quả: `<DA>\pipeline\ue_final\ket_qua\b1_texture.log` đến `b7_bong.log`, `<DA>\kit\reports\A16\03\report.md`.
