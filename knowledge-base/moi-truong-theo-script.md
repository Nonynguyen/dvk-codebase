---
name: moi-truong-theo-script
description: Dùng khi dựng cả bản đồ game bằng script Blender và numpy rồi đưa vào UE - đảo, địa hình, rừng, cỏ, phế thành mô-đun, rải vật. Từ khóa - heightfield, quadtree, route CSV, đường mòn, cây cổ thụ, card lá, UCX, LOD, Nanite, placements JSON, màu đỉnh rêu ẩm gió, texture CC0, bản khối thô, blockout, hành lang đường, marching cubes.
tools: Blender 5.2 chạy nền (Python + numpy, mathutils, bmesh), Python venv có numpy, scipy, opencv, scikit-image, fast-simplification, Unreal Engine 5.9
---
# Môi trường dựng hoàn toàn bằng script

## Dùng khi nào
- Cần một bản đồ chơi được sớm rồi nâng dần thành bản đẹp mà không phá phần đã thử.
- Nhiều người hoặc nhiều agent làm song song địa hình, công trình, vũ khí, và ghép vào một map UE.

## Tóm tắt
- Làm bản khối thô trước, đi thử trong UE cho tới khi không kẹt. Bản đẹp **giữ nguyên tên asset, pivot, va chạm, tọa độ** nên thay thẳng được.
- Một tệp CSV chứa các điểm đường đi là nguồn chuẩn. Địa hình, cây, đá, thành đều đọc nó và chừa hành lang.
- Vị trí vật nằm trong JSON theo tọa độ UE (cm, độ). Blender dựng lại cảnh TỪ JSON để kiểm, UE cũng đọc đúng JSON đó.
- Cao độ đặt vật phải lấy từ LƯỚI đã xuất bằng ray cast. Công thức và heightfield bước 2 m lệch lưới tới vài cm ở chỗ thường, tới 40 cm ở gò đá.
- Dồn ít texture lặp 2K cho cả bản đồ. Biến thiên lấy từ màu đỉnh và nhiễu theo tọa độ thế giới.
- Đo thay cho nhìn: khe hở bằng tia, va chạm bằng capsule, tầm nhìn bằng tia có tính alpha lá, vật lơ lửng bằng khối liên thông.
- Đổi thứ đã được thử (dời tháp, thu hẹp lối) thì phải ghi rõ trong báo cáo. Một lần lối trước cổng hẹp từ 18,32 xuống 12,69 m mà không ai báo.

## Quy trình
Gốc: thư mục repo. Script ở `models/moi-truong/script/`. Lệnh Blender nền:
`"/c/Program Files/Blender Foundation/Blender 5.2/blender.exe" -b --factory-startup --disable-autoexec [tệp.blend] --python-exit-code 1 -P <script.py> -- <tham số>`

### 1. Viết hợp đồng trước khi dựng
Mẫu: `pipeline\MOCK_CONTRACT.md`, `pipeline\PHASE2_ENV_CONTRACT.md`. Phải có:
- **Trục**: Blender mét, UE cm. `ue_x = 100*bx`, `ue_y = -100*by`, `ue_z = 100*bz`, `yaw_UE = -yaw_Blender`. Bắc = +X.
- **FBX tĩnh**: `apply_unit_scale=True, apply_scale_options='FBX_SCALE_NONE', global_scale=1.0, axis_forward='-Z', axis_up='Y', mesh_smooth_type='FACE', bake_anim=False`. Có màu đỉnh làm mặt nạ thì thêm `colors_type='LINEAR'`. Mỗi mesh một FBX, tên tệp = tên asset.
- **Placements**: `{"asset","x","y","z","yaw","pitch","roll","scale","group","collide"}`. `z: null` nghĩa là UE tự thả xuống đất rồi cộng `z_offset`. Bản cuối nên ghi z thật.
- **Bảng sở hữu tệp**: ai được ghi vào đâu. Bản mới ra thư mục riêng, không ghi đè bản khối thô.
- **Ngân sách**: đá, tường, địa hình tới 80.000 tam giác một mẫu (Nanite); cây LOD0 tới 45.000, LOD1 khoảng 40%, LOD2 khoảng 12%; cỏ 40-400; texture 512 px/m.

### 2. Bản khối thô và cổng "đi được"
1. `mock_island.py`, `mock_castle.py`: hình khối, màu trơn, UCX, placements, heightfield.
2. UE đọc JSON, dựng map, cho nhân vật tự đi hết tuyến. Bản này đi 721,8 m, kẹt 0 lần. Đó là điều kiện để làm tiếp.
3. Từ đây tuyến, cao độ trên đường, UCX ở lối đi là hợp đồng. Bản đẹp phải đo chênh với bản thô (đạt 0,4 cm trên đường).

### 3. Địa hình (`a16_lib.py`, `a16_island.py -- --hf50`)
1. **Đường bờ và ranh trảng cỏ** quét từ ảnh bản đồ: 360 tia từ tâm, dò ngưỡng màu, bỏ tia đi qua dấu số in trên ảnh, làm mượt. Đo lại thước trên bản đồ; đảo ra 504 x 510 m chứ không phải 480 như ghi trong phiếu.
2. **Đường đi**: Catmull-Rom hướng tâm cho XY, nội suy đơn điệu (PCHIP) cho Z để không vượt đà giữa hai điểm.
3. **Hàm độ cao** `height(P)`: tổng các lớp có mặt nạ `ss()` (smoothstep), rồi SAU CÙNG kéo về cao độ đường trong 2,6 m, tan dần tới 5-14 m. Lớp nào cộng sau bước này phải tự chừa đường.
4. **Lưới quadtree**: ô 0,25 m ở tim đường, to dần tới 4 m. Vá chỗ ô to cạnh ô nhỏ bằng quạt tam giác, kiểm quy tắc chênh một cấp. Cắt 9 mảnh, tổng 373.048 tam giác, mảnh lớn nhất 79.726.
5. **Heightfield** lấy bằng ray cast từ chính lưới đó: JSON bước 2 m cho mọi người, npz bước 0,5 m cho ai cần dưới 4 cm.
6. **Lớp vật liệu**: màu đỉnh R cỏ, G bùn đường, B cát bờ, A đá gốc, bằng 0 hết là lá mục. UV1.x là vũng nước, UV1.y là biến thiên rộng. Một slot cho cả địa hình.

### 4. Texture (`a16_fetch.py`, `a16_tex.py`, `a18_atlas.py`, `a17_01_texture.py`)
1. Tải CC0 từ Poly Haven và ambientCG, tên client chung chung, giải nén mỗi bộ một thư mục, chỉ đọc ảnh. Ghi `sources.csv`: tên, URL, giấy phép, ngày.
2. Phẳng hóa ánh sáng tần số thấp (`flat()`), kéo về màu trung bình đích (`tone()`), trộn hai nguồn bằng nhiễu lặp được để giấu dấu nhận dạng.
3. Alpha của BC chứa ĐỘ CAO (đất, đá, rêu, vỏ) để trộn theo độ cao; chỉ lá và cỏ dùng alpha làm độ trong.
4. **Texture tường tự sinh**: xếp 14 hàng, 152 viên trên ô 4 x 4 m, lưu nhãn từng viên vào `masonry_layout.npz`. Hình học đọc lại đúng nhãn đó (`u = m/4, v = z/4`), nên viên lồi, viên khuyết khớp mạch vữa trong ảnh.
5. Xem lát 3x3 và nhìn từ xa trước khi nhận.

### 5. Cây, rễ, cỏ (`a18_trees.py`, chạy sau texture)
1. Sinh xương nhánh bằng bước ngẫu nhiên có seed → quấn ống → **voxel remesh** thành một khối liền → biến dạng theo tọa độ xương (sống vỏ, bướu, hốc) → decimate → UV dọc thân.
2. Tán: card lá cắt từ atlas 4x2, gập chữ V, normal hướng ra từ tâm tán. Ba mẫu 32.452-37.543 tam giác, LOD1 37-38%, LOD2 8-9%.
3. Màu đỉnh A = gió: thân tới 0,15, cành 0,04-0,34, lá 0 ở cuống tới 1 ở ngọn. Vỏ và lá phải dùng CÙNG công thức WPO và cùng biên độ, nếu không cành tách khỏi lá.
4. **Va chạm**: lấy lại UCX của bản thô (đã đi thử), rồi thêm khối cho phần mới nhô ra. `a18_goc_ucx.py` thêm 18-24 khối quanh gốc xòe; `a18_re_ucx.py` thêm khối cho rễ, và chỉ bật `collide` với rễ nhô từ 20 cm và mép cách tim đường tới 5 m.
5. **Rừng nền** (`a16_bgforest.py`, bắt buộc sau `a16_island.py`): ba mẫu tới 1.516 tam giác, 638 vật xếp vành quanh trảng, cách đường 20 m, chừa khe hẹp nhìn ra biển.

### 6. Phế thành mô-đun (`a17_run.sh`)
Cần biến `A17_VENV` (python của venv) và `A17_TMP` (thư mục npz).
1. `a17_02_geom.py`: mô tả khối bằng SDF (tường, vòm, chỗ vỡ), từng viên lồi lõm theo nhãn texture, marching cubes, giảm lưới. Mép vỡ bỏ theo TỪNG VIÊN nên giật theo viên đá thật.
2. `a17_03_build.py`: ghép lưới với UCX. UCX gọi lại từ script bản thô (đoạn mã dưới). Đống đổ thì làm UCX mới chia múi quanh tâm, ôm sát.
3. `a17_04_place.py`: đọc placements bản thô, chỉ đổi mục có tên trong danh sách, `assert` tìm đúng một vật. Ba biến thể tường trộn 13/13/12, không cho cùng mẫu kề nhau.
4. Biến thể tường phải giữ nguyên các viên chạm mép mô-đun để mạch nối liền; chỉ đổi seed cho viên bên trong.
5. Kết quả: 276 vật, 4,95 triệu tam giác, mẫu lớn nhất 79.740.

### 7. Rải cỏ và vật nhỏ
1. Cỏ sinh trong `a16_island.py`: lưới rung, mật độ = khoảng cách tới đường x nhiễu, loại theo gò, cây, đá. 25.938 cụm.
2. Chỗ có vật cần thấy (vũ khí cắm đất) thì xuất danh sách capsule `grass_clear.json`; `python a16_grassclear.py` hạ cỏ thành 15-25 cm và tăng dần trong 90 cm. Không cần dựng lại địa hình.
3. Vũ khí: `python a19_place.py` (tránh đường, vòng trống, vật cản; ưu tiên chỗ ít cỏ che; cấm che cổng) → `a19_snap.py` (bám lưới thật) → `a19_check.py`. Chôn mũi ít nhất 11 cm.
4. Thứ tự khi địa hình đổi: `a16_island.py` → `a16_bgforest.py` → hai script UCX của gốc và rễ → `a19_place.py` → `a19_snap.py` → `a16_grassclear.py` → `a16_check.py`.

### 8. Giao cho UE
- `READY.txt` cạnh FBX: bảng asset → slot → texture, công thức trộn đầy đủ, cách nhập, asset mới, thứ phải thử lại.
- Import Normals; Vertex Color = **Replace** (bắt buộc, vì mặt nạ rêu, bùn, gió nằm ở đó); normal DirectX; ORM tắt sRGB. Tắt tự sinh va chạm khi có UCX.
- Nanite: bật cho đá, tường, địa hình; tắt cho cỏ, lá, dây leo. Địa hình: Use Complex As Simple.
- LOD đang dùng: cây 28 và 70 m; cỏ, bụi 18 và 45 m, cull 90-110 m; rừng nền 110 m.

## Công thức dùng lại

### Nhiễu và kéo địa hình về cao độ đường (`a16_lib.py`)
`PATH` là mảng N x 3 (m). `d` là khoảng cách tới đường, `r` là bán kính từ tâm đảo.
```python
def ss(a, b, x): t = np.clip((x-a)/(b-a), 0, 1); return t*t*(3-2*t)
PSUB = PATH[::2].astype(np.float32)
def path_z(P, chunk=20000):
    P = np.asarray(P, np.float32); o = np.empty(len(P))
    for i in range(0, len(P), chunk):
        q = P[i:i+chunk]; d = (q**2).sum(1)[:, None]+(PSUB[:, :2]**2).sum(1)-2*q@PSUB[:, :2].T
        w = 1/(np.maximum(d, 0)+0.12)**3; o[i:i+chunk] = (w@PSUB[:, 2])/w.sum(1)
    return o
# hai dòng cuối trong hàm độ cao
    outer = 5+9*ss(50, 60, r)
    wp = 1-ss(2.6, outer, d); h = h+wp*(path_z(P)-h)
```

### Trộn lớp đất theo độ cao (`models/moi-truong/fbx/Island/READY.txt`)
`w` là trọng số từ màu đỉnh, `h` là BC.A. Chồng lần lượt lá mục, cỏ, cát, đá, rêu, bùn.
```
f = SmoothStep(0.30, 0.70, w + (h_lop - h_nen) * 1.6 * min(w, 1-w))
ket_qua = lerp(nen, lop, f)      // BC, N, Roughness, AO, h
```
`min(w,1-w)` bảo đảm chỗ w bằng 0 hoặc 1 không bị độ cao làm lệch.

### Ma trận xoay UE sang Blender (`a17_05_check.py`)
Dùng để dựng lại cảnh từ JSON. Đúng cả khi có pitch và roll.
```python
F = Matrix.Diagonal((1, -1, 1, 1))
def ue_matrix(p):
    """FRotationMatrix cua UE -> he Blender"""
    P, Y, R = [math.radians(p[k]) for k in ('pitch', 'yaw', 'roll')]; sp, cp, sy, cy, sr, cr = math.sin(P), math.cos(P), math.sin(Y), math.cos(Y), math.sin(R), math.cos(R)
    X = (cp*cy, cp*sy, sp); Yv = (sr*sp*cy-cr*sy, sr*sp*sy+cr*cy, -sr*cp); Z = (-(cr*sp*cy+sr*sy), cy*sr-cr*sp*sy, cr*cp)
    M = Matrix((X, Yv, Z)).transposed().to_4x4(); U = Matrix.Translation(Vector((p['x'], p['y'], p['z']))/100) @ M @ Matrix.Diagonal((p['scale'],)*3+(1,))
    return F @ U @ F
```

### Nghiêng vật theo hướng bất kỳ rồi quy về pitch, roll của UE (`a19_place.py`)
`th` độ nghiêng, `ph` hướng nghiêng (rad), `yaw` độ.
```python
        q = ph - radians(yaw); ux, uy, uz = sin(th) * cos(q), sin(th) * sin(q), cos(th)
pitch = degrees(atan2(-ux, uz)); roll = degrees(asin(uy))
```
Dòng thứ hai rút từ lệnh `out.append(...)` ngay dưới.

### Bám vật xuống lưới địa hình thật (`a19_snap.py`)
```python
for f in F:
    old = set(bpy.data.objects); bpy.ops.import_scene.fbx(filepath=f)
    for o in set(bpy.data.objects) - old:
        if o.type == 'MESH' and not o.name.startswith("UCX"): k = len(vs); vs += [o.matrix_world @ v.co for v in o.data.vertices]; fs += [[k + a for a in p.vertices] for p in o.data.polygons]
T = BVHTree.FromPolygons(vs, fs); P = json.load(open(PL, encoding="utf-8")); D = []
for p in P:
    h = T.ray_cast(Vector((p["x"] / 100, -p["y"] / 100, 60)), Vector((0, 0, -1)))[0]; assert h is not None, p
    d = h.z * 100 - p["ground_z"]; D.append(d); p["z"] = round(p["z"] + d, 1); p["ground_z"] = round(p["ground_z"] + d, 1); p["ground"] = "mesh"
with open(PL, "w", encoding="utf-8") as f: f.write("[\n" + ",\n".join(json.dumps(o, ensure_ascii=False) for o in P) + "\n]\n")
print(f"SNAP {len(P)} mon, dich {min(D):.1f}..{max(D):.1f} cm")
```
Ghép chuỗi xong mới ghi tệp. `json.dump` thẳng vào tệp từng làm bên đọc nhận JSON cụt.

### Dùng lại UCX của bản khối thô mà không chạy nó (`a17_03_build.py`)
```python
src=open(os.path.join(HERE,'mock_castle.py'),encoding='utf8').read().rsplit('\nmain()',1)[0];mock={'__name__':'mock','__file__':os.path.join(HERE,'mock_castle.py')};exec(compile(src,'mock_castle','exec'),mock)
```
Cắt lời gọi `main()` ở cuối rồi nạp phần còn lại, sau đó gọi từng hàm dựng để lấy `.ucx`.

## Đã thử và bỏ
| Cách thử | Kết quả | Vì sao bỏ | Khi nào nên thử lại |
|---|---|---|---|
| Đặt vật theo heightfield 2 m | Lệch lưới -4 tới +13 cm, vật hở chân hoặc chìm | Ray cast vào lưới đã xuất | Vật to, chôn sâu |
| Xóa hẳn cỏ quanh vũ khí | Thành các mảng đất tròn trống | Thay bằng 3.127 cụm cỏ ngắn, mép cao dần | Sân nền đá |
| Rừng nền có tấm lá rời trên đỉnh tán | Nhô lên trời như chiếc ô | Kéo lá vào khối tán. Đổi lại tán thấp hơn, che ở góc 4 độ tại một điểm còn 79,8% | - |
| Ảnh bùn CC0 có sẵn | Có dấu đế giày hiện đại | Đất đá nhỏ cộng bùn sinh bằng nhiễu | Bối cảnh hiện đại |
| Dùng lại UCX bản thô cho đống đổ đã dựng mới | Đá nhìn thấy nhô khỏi va chạm 1,38 m | Chia 8-12 múi, còn 0,11 m | Vật ngoài tầm với |
| Giữ gốc cây chỉ bằng UCX của bản thô | Gốc mới xòe rộng hơn, chân đi xuyên | Thêm khối theo từng rễ | - |
| Đổi seed để có biến thể tường lặp được | Viên khuyết không đổi | Mã viên theo chu kỳ bỏ qua seed; phải cộng độ lệch riêng cho viên không chạm mép | - |
| Mỗi lớp đất một slot vật liệu | Phải cắt lưới theo ranh, ranh giữa hai lớp cứng **(suy ra)** | Một slot, trọng số trong màu đỉnh | Bản khối thô |
| Đếm vật "thấy dọc tuyến" để nghiệm thu "40 món trong một ảnh" | Báo 42-48, nhưng một ảnh ở tầm mắt chỉ có tối đa 16 món trong 40 m | Hai đại lượng khác nhau; hỏi rõ cách đếm trước | - |

## Bẫy
| Dấu hiệu | Nguyên nhân | Cách xử lý |
|---|---|---|
| Vật xoay ngược chiều trong UE | Quên đổi dấu yaw khi đổi trục Y | `yaw_UE = -yaw_Blender`; có pitch, roll thì dùng ma trận |
| Mặt nạ rêu và gió mất trong UE | Vertex Color khi nhập không phải Replace | Đặt Replace, đọc lại một mesh để chắc |
| Mặt nạ lệch sáng | Màu đỉnh xuất sRGB | FLOAT_COLOR cộng `colors_type='LINEAR'` |
| Mạch tường lộ nhịp 4 m | Một mẫu tường lặp liền nhau | Ba biến thể, nhiễu theo tọa độ thế giới |
| Rêu thành vạch ngang thẳng | Mặt nạ chỉ theo cao độ | Cộng nhiễu vào mép trước khi smoothstep |
| Đi cạnh trụ cổng bị chặn vô hình | UCX là hộp bao cả vòm | Một khối lồi cho từng trụ, lòng cổng trống; quét tia ngang để bắt khối mỏng |
| Rải lại rừng thì va chạm rễ biến mất | Script rải ghi `collide=false`, script xuất ghi đè FBX | Chạy hai script UCX sau mọi script rải rừng; ghi thứ tự vào đầu script |
| Mảng ca rô xám dưới đất | Đang bật `ShowFlag.Collision` | Chụp lại không bật cờ trước khi sửa lưới |
| Vật nằm thấp hoặc cao sau khi track khác xuất lại | Placements tính trên bản địa hình cũ | In giờ và nguồn heightfield vào báo cáo, chạy lại snap |
| Lá ở mép ô bị cắt cụt | Lá chạm biên ô atlas | Bắt buộc alpha bằng 0 ở mép ô, kiểm bằng số |

## Cổng kiểm
Chạy trên FBX và JSON đã xuất (nhập lại), không trên .blend đang dựng.

| Phép thử | Ngưỡng | Cách đo | Bẫy của chính phép đo |
|---|---|---|---|
| Cao độ các điểm đường | Đạt 0,2 cm | Ray cast tại tọa độ CSV | Đo ở điểm chưa đủ, phải đo cả dốc dọc tuyến ở tim và hai bên 1,5 m |
| Dốc trên đường | Không tăng so với bản thô (6,09 độ) | Chênh cao mỗi khoảng 1 m | - |
| Đi lọt | 0 chạm; khe hẹp nhất 2,01 m | Capsule bán kính 40, cao 190 cm, 1.343 điểm so với mặt phẳng UCX | Phải gộp UCX của MỌI track. Bản này chưa tính thành chung với đảo |
| Lối cổng | 0/2.368 tia bị chặn | Tia dọc và ngang, trên cả UCX và lưới nhìn | Chỉ bắn dọc thì lọt khối mỏng |
| Tường không hở | 0 tia lọt, bước 5 cm | Tia ngang qua tường | Chỗ vỡ chữ V cố ý thì loại khỏi phép đo và ghi rõ |
| Vật lơ lửng | 0/14.377 mảnh | Tách khối liên thông, lan từ mảnh chạm đất sang mảnh chồng lưới | Chỉ xét gốc vật thì bỏ sót viên treo; bản thô từng có mảnh treo 62-120 cm |
| UCX lồi | Đỉnh không vượt mặt quá 2-4 mm | Mọi đỉnh so với mọi mặt | Khối lõm lọt vào UE không báo lỗi **(chưa kiểm)** |
| Tầm nhìn từ điểm đẹp | Cổng che dưới 3%, tháp dưới 10% (đạt 0%) | `a16_sight.py`: tia từ mắt 165 cm và từ camera lùi 3,5 m, tính alpha lá | Đứng yên đạt nhưng đi ngang vẫn che hết trong 3-4 m; đo cả dọc đường |
| Rừng che chân trời | Từ 85% ở góc cao 1-3 độ | `a16_sight.py -- --skyline` | Đo một góc cao thì không thấy tán bị thấp |
| Đi thật trong UE | Kẹt 0, rơi 0; chân -6 tới +2 cm | Nhân vật tự đi ở tốc độ thật 180 cm/s | Lượt tua nhanh 6 lần không thay được lượt tốc độ thật |

## Chưa giải quyết
- Rừng dày là chỗ nặng nhất của map; tối ưu xem `ue-anh-sang-va-hieu-nang.md`, nhập và dựng map xem `ue-nhap-va-dung-map.md`.
- T_Rock và T_Mud còn lộ nhịp lặp nhẹ khi nhìn từ xa.
- Dây leo 37 vật, khoảng 395.000 tam giác không dùng Nanite, chưa đo riêng chi phí.
- Vỏ thân cây phần trên 2 m lệch ra ngoài UCX 0,1-0,3 m.
- Giữ độ phủ alpha ở mip xa cho lá và cỏ đã bật (ngưỡng 0,33), chưa có ảnh so sánh.
- Số vũ khí trong map (131) vượt mức 40-70 của đề bài; giới hạn trong `a19_check.py` đã nới lên 140 nên báo "đạt" không có nghĩa là đạt đề bài.

## Bài học từ làng chợ cháy (31-12-2026)
Thêm 21 công trình, trong đó bảy nơi vào được và bốn nơi lên cao được, vào một map đã chơi được. Kết quả: đi 1.288 m, 146 điểm, kẹt 0, rơi 0.

- **Một tệp bố cục cho mọi agent** (`pipeline/lang/bo_cuc.py`: lô nhà, phố, vùng cấm, điểm ngắm). Khối thô, nhà chi tiết, đồ vật, động vật, bản đồ đều đọc nó. Đổi một lô thì chạy lại script, không sửa tay.
- **Va chạm chốt ở khối thô.** Nhà chi tiết dùng lại đúng UCX của khối thô (lệch 0) nên thay lưới không làm hỏng bài đi thử.
- **Script rải vật phải tránh cả nhà, không chỉ đường và cửa.** Bản đầu có một sạp nằm trong quán ăn và năm sạp lấn lòng phố.
- **Tán cây chui vào tầng trên.** Kiểm cây theo thân là chưa đủ. Mười trên 1.153 cây phải bỏ, ghi ở `lang_bo.json`, giữ nguyên tệp cây gốc.
- **Cầu thang lên sàn hở:** lỗ sàn phải tính cả đầu nhân vật ở các bậc cuối, không chỉ bề rộng thang. Tháp canh kẹt 10 lần tới khi nới lỗ.
- **Phép kiểm mảnh lơ lửng có thể xóa mất chi tiết thật.** Cổng làng mất một bản lề. Xem danh sách mảnh bị bỏ, đừng chỉ xem số.
- **Trong nhà tối đen** vì phơi sáng tính theo ngoài trời. Đặt `PostProcessVolume` riêng cho từng nhà kín.
- Người chơi không tự tìm được làng cách điểm đầu 262 m dù có đường lát. Có đường mới thì cần chỉ dẫn: bản đồ, biển chỉ đường hoặc mốc nhìn thấy từ xa.

## Bài học từ lâu đài đổ nát (01-01-2027)

Thêm một lâu đài năm tầng, 19 phòng, hai tháp thang và một bãi chiến trường vào map đang chơi được. Kết quả: đi 701 m, kẹt 0, rơi 0, 1.284 vật.

- **Bố cục, va chạm, phần nhìn là ba lớp riêng.** `bo_cuc.py` giữ phòng, cửa, thang, chỗ vỡ. `d02_khoi_tho.py` sinh va chạm và lộ trình đi thử. Lưới chi tiết cùng tên chỉ thay phần nhìn. Phá tường, thêm đá vỡ bao nhiêu lần cũng không làm hỏng bài đi thử.
- **Mọi lưới vỏ chung một gốc, không xoay.** Ghép hàng chục mảnh tường, sàn, mái mà không phải tính vị trí từng mảnh.
- **Kiểm vị trí ngoài Unreal** (`pipeline/lau-dai/kiem.py`): rải điểm mẫu lên mặt lưới rồi tìm vật lơ lửng, chìm, xuyên tường, chắn cửa, nằm trên lỗ sàn, quay sai hướng. Lưới đọc bằng Blender một lần rồi nhớ lại, nên sửa xong là kiểm được ngay. Giới hạn: khe dưới 3 cm không thấy.
- **Blender và Unreal ngược dấu trục Y của lưới.** Quên đổi dấu thì phép kiểm báo sai với vật không đối xứng.
- **Đổ nát phải có nguyên nhân.** Chọn trước hướng đạn đá bay tới, rồi mới đặt lỗ thủng, đống đổ, muội và chỗ nắng lọt vào. Rải ngẫu nhiên trông như bãi rác.
- **Xác treo:** đo đầu dây tới mặt cây ở cả ba mức LOD (`do_treo.py`), vì cành ở LOD xa lệch so với LOD gần.

## Nguồn
Gốc: ``
- Hợp đồng: `pipeline\MOCK_CONTRACT.md`, `pipeline\PHASE2_ENV_CONTRACT.md`. Tuyến: `kit\reference\route.csv`, bản đồ `kit\reference\images\map.png`.
- Bản thô: `models/ban-tho/script/mock_island.py`, `mock_castle.py`; `models/ban-tho/xuat/`.
- Đảo, rừng: `models/moi-truong/script/a16_lib.py`, `a16_island.py`, `a16_tex.py`, `a16_fetch.py`, `a16_sources.py`, `a16_bgforest.py`, `a16_grassclear.py`, `a16_sight.py`, `a16_check.py`, `a18_trees.py`, `a18_atlas.py`, `a18_goc_ucx.py`, `a18_re_ucx.py`.
- Thành: `models/moi-truong/script/a17_run.sh`, `a17_01_texture.py`, `a17_02_geom.py`, `a17_03_build.py`, `a17_04_place.py`, `a17_05_check.py`, `a17_mat.py`.
- Vũ khí: `models/moi-truong/script/a19_place.py`, `a19_snap.py`, `a19_check.py`.
- Ghi chú xuất: `models/moi-truong/fbx/Island/READY.txt`, `models/moi-truong/fbx/Castle/READY.txt`, `models/moi-truong/fbx/Weapons/READY.txt`, `models/moi-truong/fbx/Weapons/grass_clear.json`.
- Báo cáo: `kit\reports\A16\01\report.md`, `kit\reports\A16\03\report.md`, `kit\reports\A17\01\report.md`, `kit\reports\A18\01\report.md`, `kit\reports\A19\01\report.md`.
- Ảnh: `kit\reports\A16\01\00_texture_3x3.jpg`, `kit\reports\A16\01\P10_canh_concept.jpg`, `kit\reports\A17\01\so_sanh_P10_concept.jpg`, `kit\reports\A18\01\01_ba_cay.jpg`, `kit\reports\A19\01\ban_do.png`.
