---
name: rig-va-trong-so
description: Dùng khi dựng xương, đặt trọng số, xuất FBX và nhập UE cho nhân vật mặc giáp có váy, khăn, xích, tóc; từ khóa rig, skin weight, twist bone, half-angle bone, bone heat, vải, xích, FBX scale, Translation Retargeting, Leader Pose.
tools: Blender 5.2 chạy nền (bpy, numpy), Unreal Engine 5.9 (Python editor, C++)
---
# Rig và trọng số cho nhân vật giáp, váy, xích

## Dùng khi nào
Có lưới nhân vật tĩnh gồm nhiều mảnh (da, giáp, vải, xích) và cần một Skeletal Mesh chạy được trong UE.
Hoặc khi nhân vật đã có rig nhưng giáp uốn như cao su, khuỷu xẹp, mắt xích méo, da lọt qua giáp, scale sai lúc nhập.
Làm clip, chuyển động váy theo clip: xem `ghep-animation.md`.
Đường dẫn tương đối trong tệp này tính từ gốc repo; tên script đứng một mình nằm ở `models/nhan-vat/script/`.

## Tóm tắt
- Chốt tên xương, cây cha con và tư thế nghỉ từ bản mẫu. Bản sau **chỉ thêm xương**, có `assert` xương cũ lệch không quá 1e-6. Nhờ vậy clip cũ vẫn dùng được.
- Chia vật liệu thành bốn loại, mỗi loại một luật trọng số: tấm cứng (1 xương), mắt xích (cả mắt chung một bộ), vải (hàm theo vị trí), da (heat, rồi chép theo giáp phủ trên).
- Xương xoắn chữa "vỏ kẹo", xương nửa góc chữa khớp xẹp. Hai loại này không có key riêng: script tính lại từ xương chính ở mỗi khung.
- Da dưới giáp phải **chép trọng số của giáp**, không tự tính. Ở dự án mẫu, số đỉnh da lọt nhìn thấy khi vung kiếm giảm 19 → 9 → 4.
- FBX: nhân dữ liệu ×100 rồi đặt `scale_length=0.01`, xuất `FBX_SCALE_NONE`, `global_scale=1`. Mọi nút ra scale 1, chiều cao Blender và UE trùng nhau (197,11 cm).
- FBX chỉ chứa clip **không mang tư thế nghỉ**. Nhập riêng vào Blender thì khung 0 bị coi là nghỉ, mọi số đo sai.
- Gộp mảnh bằng `from_pydata` làm mất custom normals. Phải gán lại bằng `normals_split_custom_set`, nếu không normal map đã bake sẽ lệch.
- Trọng số không cứu được mọi thứ: cạp váy bám pelvis vẫn cắt đùi khi quỳ. Phần đó chữa bằng key trong clip.

## Quy trình
Mọi lệnh Blender chạy nền: `blender.exe -b --factory-startup --disable-autoexec <blend> --python-exit-code 1 -P <script.py> -- <tham số>`.
`--python-exit-code 1` bắt buộc: thiếu nó Blender vẫn trả mã 0 khi script lỗi (kiến thức chung).

1. **Chốt hợp đồng bộ xương.** Ghi một bảng: tên, cha, mặt nhìn, gốc, đơn vị.
   - Dự án mẫu: mặt nhìn -Y, gốc giữa hai chân, đế z=0, mét trong blend, 74 xương gốc.
   - Cây: `root > pelvis > spine_01 > spine_02 > chest > neck > head`; tay `clavicle > upperarm > lowerarm > hand` và 5 ngón 3 đốt; chân `thigh > calf > foot > ball`.
   - `Sword_R` là con của `hand_r`, không biến dạng, gốc ở điểm nắm, +Z chỉ mũi kiếm. Trục trùng trục kiếm nên trong UE gắn kiếm với transform 0.
2. **Đưa các mảnh về gốc** (`a08_rig.py`). Trước khi đọc tọa độ: gọi `animation_data_clear()` cho mọi object, bỏ ẩn, rồi `view_layer.update()`.
3. **Thêm xương phụ** (`a08_rig.py`, công thức 1). Bản mẫu thêm 68 xương, tổng 142.

   | Nhóm | Cách đặt |
   |---|---|
   | Xoắn | `upperarm_twist_01`, `thigh_twist_01` ở nửa đầu đoạn; `lowerarm_twist_01` ở nửa cuối |
   | Nửa góc | `lowerarm_half`, `calf_half`, `thigh_half`: đặt tại khớp, cha là xương **trên** khớp, dài 0,3 đoạn dưới |
   | Váy | 7 chuỗi × 5 đốt quanh hông; khớp ở z 1,08 / 0,74 / 0,42 / 0,15 / 0,045 m; hai đốt cuối bám gấu nằm trên sàn |
   | Khăn vai | 3 chuỗi × 5 (trước, giữa, sau), cha `clavicle_r` |
   | Xích | Xích lưng 2 chuỗi × 5 lấy mẫu đều theo chiều dài dây; xích ngắn mỗi dây một xương, trục nối hai móc |
   | Tóc | 2 lọn bên mặt và 1 búi, cha `head`; tọa độ gốc và ngọn do bên dựng tóc giao qua JSON |

   Váy hở giữa thì **tách đôi chuỗi trước** (trái, phải). Một chuỗi giữa sẽ kéo hai vạt dính nhau (suy ra).
4. **Tính trọng số** (`a09_weights.py`), theo thứ tự: da thô, tấm cứng, giáp thân, váy, khăn, da dưới giáp, áo xích, mắt xích, gộp. Áo xích phải tính **sau** da vì nó chép trọng số da cuối cùng.
   - Da: chạy bone heat trên lưới thô, chỉ với xương chính. Trước đó bỏ đảo dưới 20 đỉnh, `remove_doubles` 1e-5, `dissolve_degenerate`. Đỉnh nào trống thì gán xương gần nhất.
   - Thân và chân: đè kết quả heat bằng hàm theo độ cao (`torso`, `legmat`), vùng chuyển hẹp khoảng 8 cm ở thân. Giáp thân và cạp váy dùng **cùng hàm** nên không trượt lên nhau.
   - Chia phần xoắn rồi phần nửa góc (công thức 2), giới hạn 4 ảnh hưởng (công thức 3).
   - Lưới da mịn: tính trên lưới thô, để modifier SUBSURF cấp 1 nội suy vertex group sang lưới mịn. Kiểm số đỉnh và tọa độ trùng lưới đích.
5. **Gộp thành một mesh**: thống nhất tên lớp UV về một tên trước, giữ thứ tự đỉnh trong từng mảnh, gán lại pháp tuyến góc, ghi thuộc tính `part` (mảnh nào) để mọi phép đo sau lọc được theo mảnh.
6. **Bỏ da bị che** (`a09_hide.py`): lần đầu chạy `a09_weights.py` với biến `A09_GIU_DA=1` để giữ đủ da, vì chỉ số mặt trong JSON tính theo thân chưa cắt. Tính mặt ẩn trên các tư thế và khung clip, ghi `a09_body_hidden.json`, rồi chạy `a09_weights.py` lại.
7. **Thử tư thế** trước khi có clip: cầm cán, giơ tay, xoay thân, bước dài, gập khuỷu 120°, về nghỉ. Render ba góc và đo theo mục Cổng kiểm.
8. **Khóa tam giác rồi xuất** (`a09_export.py`, công thức 4). Khóa trước khi bake để Blender, công cụ bake và UE chia tam giác giống nhau. Script tự nhập lại FBX và ghi `kiem_xuat.json`.
9. **Nhập UE** (`pipeline/ue_final/b4_nhan_vat.py`, công thức 5). Đổi lưới thì nhập lại **mọi** clip. Không tạo Physics Asset.
10. **Đặt Translation Retargeting = Animation** cho đúng những xương có key vị trí. Bản mẫu có 5: `root, pelvis, Sword_R, chain_back_l_01, chain_back_r_01`. Đặt bằng C++ (công thức 6), đọc lại để kiểm.
11. **Tóc** là Skeletal Mesh riêng cùng skeleton, chạy bằng Leader Pose (`a09_hair.py`). Lọn theo `hair_lock_*`; tóc sát gáy chép trọng số cổ của da gần nhất; búi và bím chỉ theo `head`.

### Luật trọng số theo loại vật
| Loại | Luật | Vì sao |
|---|---|---|
| Tấm giáp rời | Mỗi đảo lưới 1 xương, trọng số 1,0 | Sai lệch so với vật cứng đo được 0,00 mm |
| Giáp liền phủ qua khớp | Chia vùng, cho uốn; chóp gối theo `calf_half` | Mẫu gốc không tách tấm ở eo và gối; giữ cứng thì giáp cắt vào da |
| Ống giáp cẳng tay | Cả ống theo `lowerarm_twist_01` | Ống xoay như một khối theo cổ tay |
| Mắt xích | Lấy trọng số tại **tâm mắt**, gán cho mọi đỉnh của mắt | Uốn tối đa 1,28 mm trên một mắt ở dáng khó nhất |
| Dây xích treo hai đầu | Hai đầu theo giáp, giữa dây theo xương con lắc: `clip(5·s·(1-s), 0, 1)` | Hai móc không rời khỏi giáp |
| Váy, khăn | Hàm thuần theo vị trí: góc quanh hông × tham số dọc chuỗi | Hai lớp vải sát nhau luôn nhận cùng trọng số nên không cắt nhau |
| Mép trên của vải | Chuyển dần về pelvis hoặc vai trong 10 đến 15 cm | Bám cứng pelvis từng cho chênh trọng số 1,0 giữa hai đỉnh kề, vải rách |
| Mông dưới váy | Theo pelvis, không theo đùi | Đùi đưa ra sau không đẩy da qua cạp váy |
| Da dưới giáp | Tia theo pháp tuyến gặp giáp thì chép trọng số giáp tại điểm gặp, làm mượt 6 vòng ngoài mép | Da và giáp đi cùng nhau |

### Luật quay xương phụ
- `upperarm_twist_01`, `thigh_twist_01` = xương chính **bỏ hết** phần xoắn quanh trục của nó.
- `lowerarm_twist_01` = cẳng tay **cộng trọn** phần xoắn của bàn tay.
- `*_half` = slerp 0,5 giữa xương trên và xương dưới khớp.
- `pauldron_r` (giáp vai) = 38% góc của bắp tay so với xương đòn.

Người kiểm tính lại độc lập, lệch dưới 0,001 cm. `a10_lib.py` có bản tạm dùng hệ số 0,85 và 0,5; `a09_secondary.py` chạy sau cùng và ghi đè, nên lấy luật trên làm chuẩn.

## Công thức dùng lại

**1. Tạo xương xoắn, nửa góc và chép roll** (`models/nhan-vat/script/a08_rig.py`; `H`, `T` là đầu và đuôi xương, `eb` là edit bones)
```python
B = []                                                                   # ten, cha, dau, duoi, roll_theo (xuong lay huong) hoac None
def add(n, p, h, t, like=None): B.append((n, p, V(h), V(t), like))
# ---- xuong xoan
for s in ('_l', '_r'):
    a, c = H['upperarm' + s], H['lowerarm' + s]; add('upperarm_twist_01' + s, 'upperarm' + s, a, a.lerp(c, .5), 'upperarm' + s)
    a, c = H['lowerarm' + s], H['hand' + s]; add('lowerarm_twist_01' + s, 'lowerarm' + s, a.lerp(c, .5), c, 'lowerarm' + s)
    a, c = H['thigh' + s], H['calf' + s]; add('thigh_twist_01' + s, 'thigh' + s, a, a.lerp(c, .5), 'thigh' + s)
# ---- xuong nua goc (giu the tich khi gap sau): quay bang nua goc khop, dat tai khop
for s in ('_l', '_r'):
    for n, p, like in (('lowerarm_half', 'upperarm', 'lowerarm'), ('calf_half', 'thigh', 'calf'), ('thigh_half', 'pelvis', 'thigh')): add(n + s, p + s if p != 'pelvis' else p, H[like + s], H[like + s].lerp(T[like + s], .3), like + s)
```
```python
vl.objects.active = arm; arm.select_set(True); bpy.ops.object.mode_set(mode='EDIT'); eb = ad.edit_bones
for n, p, h, t, like in B:
    assert n not in OLD, n; e = eb.new(n); e.head = h; e.tail = t; e.parent = eb[p]; e.use_connect = False; e.use_deform = True
    if like: e.roll = eb[like].roll; e.align_roll(eb[like].z_axis)
    else: d = (t - h).normalized(); e.align_roll(V((0, -1, 0)) if abs(d.y) < .9 else V((0, 0, 1)))
```

**2. Chia trọng số cho xương nửa góc** (`models/nhan-vat/script/a09_weights.py`): cha, nửa, con thành ba dải nối tiếp
```python
def half(w):                                                             # chia vung chuyen cho xuong nua goc: cha -> nua -> con, khop khong xep
    w = w.copy()
    for s in ('_l', '_r'):
        for h, U, L in (('lowerarm_half', ('upperarm' + s, 'upperarm_twist_01' + s), ('lowerarm' + s, 'lowerarm_twist_01' + s)), ('calf_half', ('thigh' + s, 'thigh_twist_01' + s), ('calf' + s,)), ('thigh_half', ('pelvis',), ('thigh' + s, 'thigh_twist_01' + s))):
            u, l = [BI[n] for n in U], [BI[n] for n in L]; a, b = w[:, u].sum(1), w[:, l].sum(1); t = a + b; r = b / np.maximum(t, 1e-9); m = (a > 1e-4) & (b > 1e-4)
            w[m, BI[h + s]] += (t * (1 - np.abs(2 * r - 1)))[m]; w[np.ix_(m, u)] *= (t * np.maximum(0, 1 - 2 * r) / np.maximum(a, 1e-9))[m][:, None]; w[np.ix_(m, l)] *= (t * np.maximum(0, 2 * r - 1) / np.maximum(b, 1e-9))[m][:, None]
    return w
```

**3. Giới hạn 4 ảnh hưởng và chuẩn hóa** (`models/nhan-vat/script/a09_weights.py`)
```python
def lim(w, k=4, eps=.004):
    w = np.where(w < eps, 0, w); th = -np.sort(-w, axis=1)[:, k - 1:k]; o = np.argsort(-w, axis=1)[:, k:]; w = w.copy(); np.put_along_axis(w, o, 0, 1); s = w.sum(1, keepdims=True); assert (s > 0).all(); return w / s
```

**4. Xuất FBX đúng cm, scale 1** (`models/nhan-vat/script/a09_export.py`)
```python
src = snap(sk, 100); old = list(sc['old_bones']); S = Matrix.Scale(100, 4); arm.data.transform(S); sk.data.transform(S); sc.unit_settings.scale_length = .01; vl.update()
for x in vl.objects: x.select_set(False)
for x in (arm, sk): x.hide_set(False); x.select_set(True)
vl.objects.active = arm
bpy.ops.export_scene.fbx(filepath=OUT + 'SK_NuHiepSi.fbx', bake_anim=False, object_types={'ARMATURE', 'MESH'}, use_selection=True, apply_unit_scale=True, apply_scale_options='FBX_SCALE_NONE', global_scale=1.0, axis_forward='-Z', axis_up='Y', mesh_smooth_type='FACE', add_leaf_bones=False, primary_bone_axis='Y', secondary_bone_axis='X', use_armature_deform_only=False, armature_nodetype='NULL')
```
Clip dùng cùng tham số trục, thêm `bake_anim_use_all_bones=True, bake_anim_step=1, bake_anim_simplify_factor=0` và nhân key `location` ×100 (`anims/kiem/script/a10_export.py`).

**5. Tùy chọn nhập UE** (`pipeline/ue_final/b4_nhan_vat.py`)
```python
dat(u.get_editor_property('skeletal_mesh_import_data'), import_uniform_scale=1.0, convert_scene=True, convert_scene_unit=False, force_front_x_axis=False, import_morph_targets=False, use_t0_as_ref_pose=False,
    normal_import_method=unreal.FBXNormalImportMethod.FBXNIM_IMPORT_NORMALS, update_skeleton_reference_pose=True)
```
```python
dat(u.get_editor_property('anim_sequence_import_data'), import_uniform_scale=1.0, convert_scene=True, convert_scene_unit=False, force_front_x_axis=False, animation_length=unreal.FBXAnimationLengthImportType.FBXALIT_EXPORTED_TIME,
    import_bone_tracks=True, remove_redundant_keys=False, use_default_sample_rate=False)
```

**6. Đặt Translation Retargeting bằng C++** (`game/DaoVongKiem/Source/DaoVongKiem/DVKEditorTools.cpp`)
```cpp
for (const FName& B : Bones)
{
	const int32 I = Skeleton->GetReferenceSkeleton().FindBoneIndex(B);
	if (I == INDEX_NONE) { continue; }
	Skeleton->SetBoneTranslationRetargetingMode(I, EBoneTranslationRetargetingMode::Animation, false);
	++N;
}
```

**7. Tính xương phụ mỗi khung** (`models/nhan-vat/script/a09_secondary.py`; `D` là phép quay tuyệt đối so với nghỉ, `P` là gốc xương)
```python
def axis_twist(D, ax):                                                  # phan xoan cua D quanh ax (toa do nghi)
    q = Matrix(D).to_quaternion(); v = V((q.x, q.y, q.z)).dot(V(ax)); return np.array(Quaternion((q.w, *(V(ax) * v))).normalized().to_matrix()) if abs(q.w) + abs(v) > 1e-6 else np.eye(3)
def helpers(rig, D, P):                                                 # xoan + giap vai, chay truoc vat ly
    BI, H, par = rig.BI, rig.H, rig.par
    for f in range(len(D)):
        d, p = D[f], P[f]
        def put(n, R): i = BI[n]; j = par[i]; d[i] = R; p[i] = p[j] + d[j] @ (H[i] - H[j])
        for s in ('_l', '_r'):
            for b, t, c in (('upperarm', 'upperarm_twist_01', 'lowerarm'), ('thigh', 'thigh_twist_01', 'calf')):
                i = BI[b + s]; j = par[i]; ax = nrm(H[BI[c + s]] - H[i]); loc = d[j].T @ d[i]; tw = axis_twist(loc, ax); put(t + s, d[i] @ tw.T)
            for h_, up, lo in (('lowerarm_half', 'upperarm' + s, 'lowerarm' + s), ('calf_half', 'thigh' + s, 'calf' + s), ('thigh_half', 'pelvis', 'thigh_twist_01' + s)): put(h_ + s, d[BI[up]] @ slerp(np.eye(3), d[BI[up]].T @ d[BI[lo]], .5))
            i, h = BI['lowerarm' + s], BI['hand' + s]; ax = nrm(H[h] - H[i]); tw = axis_twist(d[i].T @ d[h], ax); put('lowerarm_twist_01' + s, d[i] @ tw)
        c, u = BI['clavicle_r'], BI['upperarm_r']; put('pauldron_r', d[c] @ slerp(np.eye(3), d[c].T @ d[u], .38))
```

**8. Tóc theo Leader Pose không biến mất** (`game/DaoVongKiem/Source/DaoVongKiem/DVKKnight.cpp`)
```cpp
GetMesh()->bComponentUseFixedSkelBounds = true; // tóc lấy khung bao cả người
HairSk->bIgnoreLeaderPoseComponentLOD = true;   // thân chỉ có một LOD, tóc tự chọn LOD
HairSk->bSyncAttachParentLOD = false;
```

## Đã thử và bỏ
| Cách thử | Kết quả | Vì sao bỏ | Khi nào nên thử lại |
|---|---|---|---|
| Automatic weights thẳng trên thân nhiều mảnh | Hỏng ở bản mẫu | Lưới nhiều đảo nhỏ, đỉnh trùng | Chỉ sau khi làm sạch như bước 4, và vẫn đè hàm theo độ cao ở thân, chân |
| Khăn mới lấy trọng số bằng nội suy từ lưới khăn cũ | Chênh giữa hai đỉnh kề tới 0,305 | Hai lớp gấp cạnh nhau nhận trọng số khác nhau | Vải một lớp, không gấp |
| Khăn theo hàm vị trí nhưng dải chuyển ngang quá hẹp | Chênh tới 0,895 | Đặt bề rộng chuyển tối thiểu 10 cm thì còn 0,208 | Không |
| Cạp váy giáp bám cứng pelvis | Chênh 1,0 giữa hai đỉnh kề, rách | Thay bằng cùng hàm `torso` với áo ngực | Cạp là tấm kim loại rời |
| Giữ cứng tuyệt đối giáp ngực, ống chân | Giáp cắt vào da ở eo và gối | Lưới gốc liền một mảnh qua khớp | Khi chịu cắt lưới thành tấm rời |
| Da dưới giáp tự có trọng số riêng | Da lọt ra ngoài giáp khi vung kiếm | Chép trọng số giáp: 19 → 9 → 4 đỉnh nhìn thấy | Không |
| Sửa trọng số cạp váy để hết cắt đùi khi quỳ | Chưa làm, đã quyết không làm | Ảnh hưởng mọi clip; chọn sửa key váy trong 2 clip hỏng | Khi nhiều clip cùng bị |

## Bẫy
| Dấu hiệu | Nguyên nhân | Cách xử lý |
|---|---|---|
| Một mảnh giáp bay lơ lửng sau khi dời về gốc | Action còn sót khóa `location` = 0 | `animation_data_clear()` trước khi đặt vị trí |
| Tọa độ đọc ra vẫn là cũ | `matrix_world` chỉ cập nhật sau `view_layer.update()`; object ẩn không được evaluate | Bỏ ẩn, update, rồi mới đọc |
| Normal map lệch sáng tối sau khi gộp | `from_pydata` bỏ custom normals và cạnh sharp | `normals_split_custom_set`, so lại từng góc |
| Gộp xong mất UV của vài mảnh | Mỗi mảnh đặt tên lớp UV khác nhau | Đổi về một tên trước khi gộp |
| Phía sau váy không đỉnh nào theo chuỗi sau | Tìm hai chuỗi kề theo góc mà không khép vòng 0° và 360° | Thêm bản sao chuỗi đầu ở +360 và chuỗi cuối ở -360 |
| Nhập riêng FBX clip, mọi góc lệch | Blender lấy khung 0 làm tư thế nghỉ | Đọc ma trận tuyệt đối, lấy nghỉ từ FBX của SK |
| Chép ma trận thế giới sang skeleton khác thấy khớp hở | UE phát tư thế cục bộ so với cha, độ dài xương lấy từ skeleton | Trong Blender cũng chép tư thế cục bộ |
| Kiếm hoặc bàn tay lệch chỗ trong UE | Xương có key vị trí nhưng retargeting mode là Skeleton | Đặt Animation cho đúng danh sách ở bước 10 |
| Python báo không ghi được `BoneTree` | Thuộc tính `VisibleAnywhere` | Dùng hàm C++ ở công thức 6 |
| Tóc biến mất khi nhân vật cúi, quỳ (46/105 khung) | Thân không có Physics Asset nên `bUseBoundsFromLeaderPoseComponent` không có tác dụng, tóc bị cull | `bComponentUseFixedSkelBounds = true` trên mesh thân |
| Tóc luôn ở LOD của thân | Leader Pose ép LOD theo mesh dẫn | Hai cờ LOD ở công thức 8 |
| LOD0 tóc chỉ còn 56% đỉnh | UE tự giảm lưới ở lần nhập đầu | Gán `SkeletalMeshLODSettings` với tỉ lệ tam giác và đỉnh = 1,0, rồi kiểm số đỉnh (`pipeline/ue_final/a13_toc.py`) |
| Da bị xóa nhầm sau khi chạy lại | JSON mặt ẩn tính theo thân đã cắt | Giữ đủ da (`A09_GIU_DA=1`) rồi tính lại từ đầu |
| Phép thử "da bị che" ra 0 mặt | Giáp có hai lớp vỏ, tia dừng ở mặt trong | Cho tia đi xuyên tới khi gặp một mặt quay ra ngoài |

## Cổng kiểm
Ngưỡng mắt xích, về nghỉ, roll, thể tích khớp là đề xuất, đặt quanh số đo bản mẫu (suy ra). Các ngưỡng khác lấy từ phiếu việc hoặc script.

| Phép thử | Ngưỡng | Cách đo | Bẫy của chính phép đo |
|---|---|---|---|
| Cây xương cũ | lệch ≤ 1e-6, đúng cha | `assert` cuối `a08_rig.py` | So cả ma trận, không chỉ vị trí; roll sai thì vị trí vẫn đúng |
| Đỉnh trống, tổng, số ảnh hưởng | 0; 0,99 đến 1,01; ≤ 4 | `kit/reports/A09/02/weights.csv` | Đo trên FBX nhập lại, không đo trong blend |
| Tấm cứng | 0,00 mm so với vật cứng | Khớp phép quay cho từng mảnh ở 8 dáng và 138 khung | Mảnh liền phủ khớp phải tách nhóm, đừng tính chung |
| Mắt xích | ≤ 1,5 mm một mắt (bản mẫu 1,28) | Như trên, từng đảo lưới | Dáng xấu nhất là khuỷu gập hết cỡ |
| Về nghỉ | < 0,01 mm (bản mẫu 0,0006) | Đặt lại pose identity | Bỏ hết action trước |
| Đối xứng trái phải | 0,0 mm; roll < 0,1° | So 29 cặp xương qua mặt phẳng X | Đo cả roll, clip gương phụ thuộc roll |
| Thể tích khớp | khuỷu 120° ≥ 75% | Thể tích lát lưới quanh khớp; bản mẫu khuỷu 77%, vai 90% | Đo khi xương nửa góc đã được tính, không chỉ xoay xương chính |
| Da lọt giáp | báo số đỉnh nhìn thấy | Chỉ đếm đỉnh vốn bị che lúc nghỉ, nay ngoài giáp và có ít nhất 1/54 hướng camera thấy | Đếm mọi đỉnh ngoài giáp sẽ báo thừa ở mép cổ, nách |
| Mặt da đã xóa | 0 mặt lộ | Bắn tia từ 54 hướng camera trên mọi khung | Mẫu khung thưa bỏ sót; dùng `--moi_khung` |
| FBX | scale nút 1; số đỉnh, UV, pháp tuyến, trọng số trùng | `models/nhan-vat/fbx/kiem_xuat.json` | So theo thứ tự đỉnh chỉ đúng khi FBX giữ thứ tự |
| UE | cao trong 194 đến 200 cm, 142 xương, clip dài lệch ≤ 0,02 s so với `anim_info.json` | `b4_nhan_vat.py` tự báo lỗi | Chiều cao lấy từ bounds của SK; đổi lưới thì phải nhập lại clip |

## Chưa giải quyết
- Cạp váy và nếp háng (cao 0,74 đến 1,18 m lúc nghỉ) cắt đùi khi quỳ. Xem mục chữa váy ở `ghep-animation.md`.
- Gập mạnh cổ tay phải lộ khoảng 1 cm da giữa găng và ống tay. Chưa thấy ở dáng cầm kiếm.
- Vải giãn tới 357% (váy) và 243% (khăn) ở 1% cạnh xấu nhất. Trong UE nhìn chấp nhận được.
- Mặc định retargeting mode sau khi nhập là Animation hay không: script ghi "đã là Animation", nhưng nên luôn đọc lại **(chưa kiểm trên dự án khác)**.

## Bài học từ lâu đài đổ nát (01-01-2027)

- **Tay đặt lên tay ghế: tìm góc bằng máy, đừng chỉnh mắt.** Nhìn từ trước thì đúng, nhìn từ bên thì cẳng tay chìm vào ghế. Cho script thử các góc vai và khuỷu, chấm theo phần da nằm dưới mặt đệm, chọn bộ có 0%. Lấy độ cao mặt đệm từ lưới ghế (`MAT_TAY_VIN` trong `d06_nguoi.py`), không gõ tay.
- **Chụp ít nhất bốn góc sát chỗ tiếp xúc** trước khi báo xong: hai bên, trên xuống, và từ dưới lên.

## Nguồn
- Script: `models/nhan-vat/script/a08_rig.py`, `a09_weights.py`, `a09_hide.py`, `a09_test.py`, `a09_export.py`, `a09_hair.py`, `a09_secondary.py` (đều dưới `models/nhan-vat/script/`).
- Tệp rig: `models/nhan-vat/blender/Knight_Rig.blend`. FBX trong game: `models/nhan-vat/fbx/V3/SK_NuHiepSi.fbx`; bản đã khóa tam giác giao cho bake (`models/nhan-vat/fbx/V3_tam_giac/SK_NuHiepSi.fbx`) trùng sha256.
- Báo cáo: `kit/reports/A08/02/report.md`, `kit/reports/A09/02/report.md`, `kit/reports/A09/02/weights.csv`.
- Ảnh đáng xem: `kit/reports/A09/02/nam_tu_the.png`, `kit/reports/A09/02/kiem_goi.png`, `kit/reports/A09/02/can_vai_hong_tay.png`.
- Dựng lưới tóc: `toc-hair-card.md`. Nhập UE nói chung: `ue-nhap-va-dung-map.md`.
