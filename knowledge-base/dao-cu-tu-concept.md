---
name: dao-cu-tu-concept
description: Dùng khi dựng vũ khí hoặc phụ kiện 3D từ ảnh concept bằng script Blender, có hoa văn khắc thật rồi bake. Từ khóa - kiếm, vương miện, lông tai, hoa sen, đo tỉ lệ từ ảnh, chồng ảnh concept, khớp camera, bake high low, normal DirectX, UV atlas texel, điểm cầm, vũ khí cũ bỏ lại, AO bake bằng 0.
tools: Blender 5.2 chạy nền (Python + numpy, Cycles OPTIX), Python hệ thống có numpy và Pillow, Unreal Engine 5.9
---
# Đạo cụ dựng từ ảnh concept

## Dùng khi nào
- Có ảnh concept (không có bản vẽ kích thước), cần ra mesh game đúng tỉ lệ, đúng hoa văn, cầm vừa tay.
- Cần nhiều món cùng bộ, chung một atlas, hoặc phụ kiện phải ôm khít đầu và tóc.

## Tóm tắt
- Đo từ ảnh trước, đừng tin số ghi trong phiếu việc. Kiếm được ghi 100 cm, đo theo người trong ảnh ra 156 cm.
- Khóa dáng ở bản khối thô, cho cầm và chém thử, rồi mới làm hoa văn. Mọi kích thước để thành tham số.
- Viết bề mặt thành hàm toán dùng chung cho LOW và HIGH. Hai lưới luôn trùng nhau, bake không cần dựng cage tay.
- Hoa văn vẽ thành bản đồ độ cao, dời đỉnh thật ở lưới HIGH, rồi bake normal, AO, curvature, ID. Đừng vẽ hoa văn thẳng vào normal.
- So với concept bằng ảnh chồng cùng tỉ lệ px/cm. Nhìn bằng mắt đã bỏ sót lưỡi rộng quá gần 25%.
- Bake nhiều món vào một ảnh: tắt `use_clear`. Để bật thì AO của mọi món trừ món cuối thành 0, và nhìn ảnh atlas khó thấy.
- Kiểm trên FBX NHẬP LẠI, không kiểm trong .blend đang dựng.
- Điểm gốc của kiếm là điểm nắm tay phải. Đổi chiều dài hoặc đường kính chuôi thì phải báo người làm animation tay.

## Quy trình
Script ở `models/kiem/script/`. `<tmp>` là thư mục tạm riêng cho việc này. Lệnh Blender nền:
`"/c/Program Files/Blender Foundation/Blender 5.2/blender.exe" -b --factory-startup --disable-autoexec [tệp.blend] --python-exit-code 1 -P <script.py> -- <tham số>`

### A. Vũ khí chính
1. **Đo tỉ lệ.** Tìm ảnh có cả người lẫn kiếm. Người cao 1,975 m chiếm khoảng 640 px, tức 3,1 mm/px; kiếm 515 px, tức 156 cm, sai số khoảng 5 cm. Rồi đo từng phần trên ảnh cận: lưỡi 113 cm, chuôi 43, chắn tay 28,3.
2. **Lập ảnh chuẩn.** Cắt và xoay ảnh cận cho kiếm thẳng đứng, ghi lại hai số: cm/px và hàng pixel của gốc lưỡi. Ở đây 0,1122 cm/px, hàng 471.
3. **Bản khối thô.** Dựng, xuất, cầm thử trong game. Gốc = điểm nắm, +Z tới mũi, cạnh chém theo X. Chốt chiều dài và đường kính chuôi ở bước này.
4. **Bề mặt tham số** (`a07_shape.py`): bảng nội suy bề rộng, độ dày, tiết diện theo chiều dài. Mọi script sau đều import tệp này.
5. **Hoa văn** (`python a07_01_ornament.py <tmp>`): vẽ nét thon, xoắn, hạt vào lưới độ cao tính bằng cm, kèm mặt nạ vàng, bạc, nền. Xuất `.npz` và ảnh xem trước để so concept trước khi dựng lưới.
6. **Dựng LOW và HIGH** (`a07_02_build.py -- <tmp> [--low]`). LOW một slot, UV đóng bằng `pack_islands` (CONCAVE, xoay CARDINAL, lề 16,5/2048). HIGH là lưới dày dời theo độ cao, có attribute `MatID` và `Curv`.
   - Hệ số mật độ riêng cho từng đảo UV: chắn tay nhiều hoa văn 41 px/cm, mũi lưỡi khoảng 25 px/cm.
   - Lưu phép biến đổi của từng đảo sau khi đóng gói, áp lại cho LOD1 và LOD2. Ba LOD chung một texture.
7. **Bake** (`a07_03_bake.py -- <tmp> 4096`, mở `Sword.blend`). Bake TỪNG nhóm bộ phận để tia không bắn sang bộ phận bên cạnh. Riêng lượt AO thì hiện mọi HIGH, để bộ phận này che tối bộ phận kia.
   - Cage 2,8 mm, tầm tia 7,5 mm; riêng cụm giữa chắn tay 5,5 và 10,5 mm. Margin 0, tự giãn màu ở bước sau.
   - Bake thêm vị trí (`POS`) qua EMIT. Pixel có POS = 0 là tia trượt, loại ra được bằng số.
8. **Texture** (`python a07_04_texture.py <tmp>`). Thu 4096 xuống 2048 có trọng số mặt nạ. Mòn, bẩn, xước dùng noise 3D theo tọa độ vật thể nên không lộ đường nối UV. Giãn mép đảo 24 px.
9. **Xuất và kiểm** (`a07_05_export.py -- <tmp>`): bắn tia vào HIGH để chứng minh normal là DirectX, xuất ba LOD, nhập lại, đo.
10. **Render cạnh concept** (`a07_06_render.py -- high|low <thư mục ra> <tiền tố> [fbx] [góc]`): ortho, cùng khung pixel với ảnh chuẩn ở bước 2, rồi chồng viền.

Kết quả bản này: 6.846/1.772/434 tam giác, UV phủ 54%, một bộ texture 2048.

### B. Phụ kiện ôm đầu (vương miện, lông vũ tai, hoa sen)
Script: `mock_accessories_01_build.py`, `mock_accessories_02_check.py`.
1. **Khớp camera với ảnh concept.** Chọn mốc trên mặt (mắt, mũi, cằm, tai) có ở cả ảnh lẫn model. Giải 6 số: pitch, yaw, roll, px/mm, tx, ty. Lưu thành JSON để lần sau render đúng góc.
2. **Hai ảnh khác góc thì tam giác hóa được** vị trí gốc và ngọn lông vũ trong không gian.
3. **Dựng trong hệ tọa độ thiết kế** của đầu: góc quanh trán, chiều cao, độ nhô khỏi mặt tóc, đổi sang 3D bằng một hàm `pos(x,h,o)`. Tóc đổi thì chỉ thay hàm này.
4. **Khe hở**: vành cách tóc 1-3 mm, cách da ít nhất 7,8 mm. Hai đuôi vành ở khoảng 105 độ từng hở 7 mm, phải ép riêng.
5. **Món cầm tay** (hoa sen): gốc = điểm kẹp ngón. Quét các góc xoay để tìm góc không đâm giáp, gắn theo xương tay trái, ẩn mặc định.
6. **Kiểm va với giáp và thân** ở 4 clip chuyển động, mỗi 4 khung. Clip đổi thì chạy lại.
7. **Ghi tệp gắn** (`attach.json`): xương, transform, công thức chỉnh khi tóc đổi.

### C. Bộ vũ khí bỏ lại (nhiều mẫu, một atlas)
`a19_shape.py` (hình, gỉ, mẻ, atlas) → `a19_build.py -- <tmp> [--no-ao]` → `python a19_texture.py <tmp>` → `a19_place.py` → `a19_snap.py` → `a19_check.py -- <thư mục>` → `a19_render.py -- <thư mục> canh_P10`.
- Vật nền không cần HIGH: normal tính thẳng từ độ cao gỉ và xước, chỉ AO là bake. Nhanh và không có lỗi tia.
- Năm mẫu chung atlas 2048, một slot, 37 đảo, phủ 82%. Lưỡi khoảng 22 px/cm, cán 11, vải 12,6.
- Tỉ lệ thép còn lộ (63-64%) chỉnh bằng phân vị của noise, không chỉnh ngưỡng bằng tay: đổi seed thì tỉ lệ vẫn giữ.
- Vải rách: hai lớp ngược chiều cách nhau 2 mm, không dùng two-sided. Kênh A của màu đỉnh = gió, 0 ở chỗ buộc.
- Cách rải ra bản đồ: xem `moi-truong-theo-script.md`.

### D. Vũ khí thứ hai cùng bộ (rìu hai tay)
Dự án rìu, script `models/riu/script/riu_*.py`, lệnh ở `docs/riu/01_QUY_TRINH.md` của dự án đó. Theo đúng mục A, thêm các điểm sau:
1. **Lấy tỉ lệ từ món đã duyệt.** Ảnh rìu không có người. Tay cầm được đặt bằng đường kính cán kiếm (3,6 cm), ra 0,277 cm/px, rìu dài 202,6 cm.
2. **Cùng tay thợ:** lấy nguyên lớp vẽ hoa văn và bảng màu vàng từ script của kiếm, không vẽ lại.
3. **Đo dáng bằng IoU** giữa viền model và viền concept, đạt 0,969 (`models/riu/script/Kiem/overlay.py`). Đo lại sau mỗi lần sửa lưới.
4. **LOW là các dải tứ giác** chạy theo dáng: 92,3% tứ giác, không ngon. Chia tam giác **trước khi bake** và giữ hai bản: `SM_RiuVong` (tam giác, để bake và vào game), `RIU_quad` (để sửa và chụp wireframe).
5. **Khóa bố cục UV** ra JSON ngay sau lần bake đầu (`uv_khoa.json`). Sửa lưới sau đó vẫn dùng lại được bake của phần không đổi.
6. **Khử răng cưa normal:** bake 4 lượt, mỗi lượt dịch UV 1/4 pixel theo hai trục, rồi cộng và chuẩn hóa (`riu_04_bake.py`, biến `JIT`).
7. **Tấm phẳng lớn:** pháp tuyến theo diện tích, rồi ép phẳng hẳn phần giữa. Không làm thì normal map phải gánh dải chuyển lớn, bóng bị ám.

Kết quả: 8.218/3.210/1.044 tam giác, 71 đảo UV phủ 56,5%, texture 4096, tia trượt dưới 1,1% ở mọi nhóm. Chưa thử trong Unreal.

### E. Vũ khí thứ ba cùng bộ, và đổi chiều dài sau khi xong (giáo)
Dự án giáo, script `models/giao/script/giao_01..11`, lệnh ở `docs/giao/01_QUY_TRINH.md` của dự án đó. Chép khung của mục D, thêm:
1. **Concept nhỏ (674 × 1200) và nghiêng:** xoay thẳng theo trục vũ khí, phóng 3 lần, đo trên ảnh đó. Mốc tỉ lệ là đường kính tay cầm 3,2 cm, ra giáo dài 247 cm.
2. **Hoa văn không đọc nổi từ ảnh thì nói rõ là sáng tác theo món đã có.** Dùng đúng bộ nét của kiếm (`giao_hoavan_lib.py`).
3. **Gộp bộ phận nằm xa nhau vào cùng cụm bake** (`CUM`), kèm bảng cụm liền kề để AO đúng (`KE`). 14 bộ phận còn 7 lượt bake, mỗi lượt chỉ nạp phần cần nên không hết RAM.
4. **Kéo dài mà không bake lại** (`giao_11_dai.py`): animation cần giáo 285 cm như video. Chỉ giãn đoạn thân đen tròn, trơn; UV và texture giữ nguyên. Chạy **sau cùng**: chạy lại bước xuất từ tệp cũ là quay về 247 cm.
5. Vết nứt và khe hở của lưỡi dựng thành hình thật trong hàm dáng, để low và high cùng có.

Kết quả: 4.566/1.886/778 tam giác, 97,4% tứ giác trước khi chia, 59 đảo UV phủ 69,2%, 0 chồng, 0 lật; viền trùng concept khoảng 0,90 (lưỡi 0,94, mũi chân 0,80). **Đã vào Unreal** bằng cách nhân bản material instance của kiếm và thay ba texture.

## Công thức dùng lại

### Khung render trùng khung ảnh concept (`a07_06_render.py`)
471 là hàng pixel của gốc lưỡi, `PX` là mét mỗi pixel, `S0` là cao độ gốc lưỡi trong model.
```python
S0, PX = .144, .001122
def row(y0, y1): return S0 + ((y0 + y1) / 2 - 471) * PX, (y1 - y0) * PX
if "full" in want: c, h = row(0, 1500); shot("full", (0, -3, c), (0, 0, c), (600, 3000), h)
```
`shot(tên, mắt, đích, cỡ ảnh, ortho_scale)` đặt camera ORTHO. Hai ảnh ra cùng px/cm nên chồng được ngay.

### Lưu phép đóng gói UV để LOD dùng lại (`a07_02_build.py`)
`u0` và `u1` là UV trước và sau `pack_islands`, `li` là chỉ số đảo của từng loop.
```python
u1 = np.zeros(nl * 2, np.float32); tmp.data.uv_layers[0].data.foreach_get("uv", u1)
u0, u1 = u0.reshape(-1, 2).astype(float), u1.reshape(-1, 2).astype(float)
li = np.repeat(isl, 3)
xf, err = {}, 0
for i, g in enumerate(g0):                             # bien doi dong dang cua tung dao -> dung lai cho LOD1/2
    a, b = u0[li == i], u1[li == i]
    M, *_ = np.linalg.lstsq(np.c_[a, np.ones(len(a))], b, rcond=None)
    err = max(err, np.abs(np.c_[a, np.ones(len(a))] @ M - b).max())
    xf[g.name] = (M[:2].tolist(), M[2].tolist())
```

### Thiết lập bake normal DirectX (`a07_03_bake.py`)
```python
sc.world.light_settings.distance = .02                  # AO trong 2 cm
bk = sc.render.bake
bk.use_selected_to_active, bk.use_cage, bk.cage_extrusion, bk.max_ray_distance = True, False, .0028, .0075
bk.margin, bk.use_clear = 0, True
bk.normal_space = 'TANGENT'; bk.normal_r, bk.normal_g, bk.normal_b = 'POS_X', 'NEG_Y', 'POS_Z'      # DirectX
```
Ở đây `use_clear = True` là đúng vì script đọc ảnh ra mảng ngay sau mỗi lượt. Bake dồn nhiều món vào một ảnh thì xem đoạn sau.

### Bake AO nhiều món vào một atlas (`a19_build.py`)
```python
    sc.render.bake.margin, sc.render.bake.use_clear = 0, False; buf = np.full(RES * RES * 4, -1, np.float32); img.pixels.foreach_set(buf); img.update()      # -1 = chua bake; KHONG xoa giua cac mau, neu xoa thi mau sau ghi 0 de len mau truoc
    for n in AS:
        for o in obs.values(): o.hide_render = o is not obs[n, 0]
        bpy.ops.object.select_all(action='DESELECT'); o = obs[n, 0]; o.select_set(True); bpy.context.view_layer.objects.active = o
        bpy.ops.object.bake(type='AO'); img.pixels.foreach_get(buf); print('AO', n, 'texel', int((buf[::4] >= 0).sum()), 'tb %.2f' % buf[::4][buf[::4] >= 0].mean())
    ao = buf.reshape(RES, RES, 4)[..., 0].copy(); ao[ao < 0] = 1
    np.save(T + "/ao.npy", ao); mat.node_tree.nodes.remove(tx); bpy.data.images.remove(img)
```
Giá trị -1 đánh dấu "chưa bake", nên đếm được texel của từng món.

### Noise 3D liền qua đường nối UV (`a07_04_texture.py`)
`p` là vị trí vật thể đã nhân tần số, lấy từ ảnh POS đã bake.
```python
def noise3(p, seed):
    """value noise 3D lien tuc qua duong noi UV (theo toa do vat the)"""
    i = np.floor(p).astype(np.int64); f = p - i; f = f * f * (3 - 2 * f); out = 0
    for c in range(8):
        o = np.array([c & 1, c >> 1 & 1, c >> 2 & 1]); h = (i + o) @ np.array([73856093, 19349663, 83492791]) + seed * 9781
        h = (h ^ (h >> 13)) * 1274126177 & 0xffffffff; h = (h ^ (h >> 16)) & 0xffff
        out = out + h / 65535. * np.prod(np.where(o, f, 1 - f), -1)
    return out
```

### Tìm và lật khối bị lộn mặt (`mock_accessories_01_build.py`)
Tính thể tích có dấu từng khối rời. Thể tích âm là lộn. Chỉ đúng với khối KÍN.
```python
def islands(me):
    par = list(range(len(me.vertices)))
    def fd(i):
        while par[i] != i: par[i] = par[par[i]]; i = par[i]
        return i
    for e in me.edges: par[fd(e.vertices[0])] = fd(e.vertices[1])
    d = {}
    for p in me.polygons: d.setdefault(fd(p.vertices[0]), []).append(p.index)
    return list(d.values())
def flip_inward(me):
    co = [v.co for v in me.vertices]; bad = []
    for g in islands(me):
        c = co[me.polygons[g[0]].vertices[0]]; vol = sum((co[me.polygons[i].vertices[0]] - c).dot((co[me.polygons[i].vertices[1]] - c).cross(co[me.polygons[i].vertices[2]] - c)) for i in g)
        if vol < 0: bad += g
    if bad:
        bm = bmesh.new(); bm.from_mesh(me); bm.faces.ensure_lookup_table(); bmesh.ops.reverse_faces(bm, faces=[bm.faces[i] for i in bad]); bm.to_mesh(me); bm.free()
```

## Đã thử và bỏ
| Cách thử | Kết quả | Vì sao bỏ | Khi nào nên thử lại |
|---|---|---|---|
| Kiếm 100 cm theo phiếu việc | Nhỏ hẳn so với ảnh | Đo theo người ra 156 cm | Không |
| Bề rộng lưỡi 8/5,5 cm (ước lượng trong bảng thông số) | Chồng viền thấy rộng hơn ảnh | Viền ảnh cho 6,5/4,5 cm | Không |
| Cán quấn nhiều dải mảnh, đường kính 3,20 cm | Trông gầy; ảnh đo khoảng 3,8 cm | Đổi sang 3 sợi phồng, 3,57 cm | Cán cho tay nhỏ |
| Vàng ngả cam | Lạc tông với giáp | Vàng kem nhạt #C7AF81, hốc #523F27 | - |
| Gắn hạt vào hai hốc tròn trên chắn tay | Trông như đôi mắt | Để hốc trơn | Concept có đá thật |
| Lông vũ một tấm, gấp nếp sâu, two-sided | Giống lá cây, nhìn sau đen | Hai tấm trước sau cách 1,3 mm chỉ chung mép; 36 tơ mỗi bên nông 0,35 mm | - |
| Vương miện là vòng kín | Ảnh góc sau cho thấy hở gáy, kiểu băng đô | Đọc hết các góc ảnh trước khi dựng | - |
| Vẽ hoa văn bằng phép affine của Pillow (rìu) | Mép răng cưa bậc thang | Tự nội suy song tuyến | - |
| Để Blender đóng gói lại UV sau mỗi lần sửa lưới (rìu) | Đảo đổi chỗ, bake cũ bỏ đi | Khóa bố cục | Trước lần bake đầu |
| Màu thép có lớp loang đậm ngả nâu (rìu) | Lưỡi trông như vân gỗ | Đổi lại màu các lớp thép | - |
| Phóng to vũ khí cắm đất cho giống concept | Kiếm trong ảnh lớn là do camera thấp và gần, không phải kiếm to | Hạ trục nhìn của máy ảnh; chỉ tăng nhẹ tỉ lệ 1,18-1,3 cho kiếm ngoài tiền cảnh | Cảnh dựng để chụp |

## Bẫy
| Dấu hiệu | Nguyên nhân | Cách xử lý |
|---|---|---|
| Vật trong atlas tối bất thường, chỉ một món đúng | Bake món sau xóa món trước (`use_clear`), AO = 0 | Tắt `use_clear`, khởi tạo -1, đo AO trung bình theo từng món trên FBX nhập lại (đạt 0,76-0,92), đặt sàn 0,18 |
| Chấm răng cưa dọc cạnh chém | Tia bake vòng qua mép mỏng, trúng mặt sau | Loại pixel sát mép có normal lệch hẳn, lấp từ lân cận |
| Khe đen trong hốc tròn | AO quá sâu ở hốc nhỏ | Sàn AO 0,55 riêng vùng hốc |
| Kim loại trông nâu trong game | Metallic gần 1 phản chiếu màu đất | Đo riêng vùng thép: texture 122/126/142, không nâu. Đừng sửa texture. Lần đo gộp cả phần vàng ra số sai |
| Bạc của phụ kiện lấy nhầm màu xích | Hai asset có slot trùng tên `M_Silver` | Tạo material instance riêng cho từng asset, hoặc đặt tên slot theo asset |
| Mặt lộn không thấy trong Blender | Viewport vẽ hai mặt | Bật backface culling khi render kiểm |
| Lông vũ có vệt đen | Normal đỉnh lệch hẳn khỏi normal mặt | Dò đỉnh có tích vô hướng dưới 0,35 và sửa |
| Phụ kiện đâm giáp dù đã kiểm | Clip hoặc nhân vật đổi sau lần kiểm | Kiểm lại trên bản mới nhất; so md5 để biết FBX nào thật sự đổi |
| Texture sai hẳn so với UV | Xuất trong lúc một phần bake song song chưa xong | Đợi mọi tiến trình bake kết thúc rồi mới ghép mask |
| Sửa normal mà bản cũ vẫn hiện | Script gộp nhiều tệp bake, tệp sau đè tệp trước | Sắp thứ tự tệp rõ ràng, in tên tệp đang thắng |
| Ảnh so sánh giống hệt lần trước | Render chưa xong, đang xem ảnh cũ | So giờ sửa tệp trước khi kết luận |

## Cổng kiểm
| Phép thử | Ngưỡng | Cách đo | Bẫy của chính phép đo |
|---|---|---|---|
| Đúng dáng concept | Viền trùng khi chồng | Ảnh ortho cùng px/cm, đặt cạnh và chồng | Ảnh concept có phối cảnh; chỉ chồng được ảnh đã xoay thẳng |
| Normal là DirectX (có HIGH) | Góc lệch theo DX nhỏ hơn cả GL và normal phẳng, ở mọi nhóm | 1.500 điểm mỗi nhóm, bắn tia vào HIGH, giải mã texture hai cách. Đạt DX 2-11 độ, GL 7-33 độ | Vùng phẳng không phân biệt được, phải có hoa văn |
| Normal là DirectX (không HIGH) | dR/dhàng và dG/dcột tương quan dương | Tính khả tích trên texture, đạt +0,886 | Tính theo hàng ảnh từ trên xuống; lật ảnh thì đổi dấu **(suy ra)** |
| UV | 0 pixel hai đảo cùng phủ, trong 0-1 | Tự raster từng tam giác | Tính tâm pixel; mép chung của cùng đảo không tính |
| AO còn sống | Trung bình theo diện tích trên 0,55; mặt gần 0 dưới 8% | Đọc texture qua UV của FBX nhập lại | Báo cáo lượt đầu ghi đạt vì không có phép này |
| Kích thước | z từ -28,6 đến 127,4 cm; đường kính cán 3,6 ± 0,1 | FBX nhập vào cảnh trống | Đo trong .blend không bắt được lỗi scale |
| Phụ kiện | 0 cạnh hở, 0 khối lộn, 0 mặt trùng, 0 UV diện tích 0 | `do_luoi.json` | Cánh hoa và tấm lông mở thì thể tích có dấu vô nghĩa |
| Va chạm lúc chuyển động | 0 cặp mặt, hoặc liệt kê khung | `BVHTree.overlap`, 4 clip, mỗi 4 khung | Bỏ sót khung ở giữa động tác nhanh |

## Chưa giải quyết
- Chênh tỉ lệ khung giữa camera chơi và concept: vũ khí gần hơn khoảng 4,5 m tụt khỏi khung khi camera cao 2 m.
- Kênh AO trong ORM không tác dụng trong UE với cấu hình `r.AllowStaticLighting` mặc định của dự án này. Muốn thấy AO thì nhân vào màu trong vật liệu, hoặc đổi cấu hình.
- Kiếm ước lượng từ ảnh còn sai số khoảng 5 cm.
- UV và bake cho giáp, thân nhân vật: xem `luoi-uv-bake.md`.

## Nguồn
Gốc: ``
- Kiếm: `models/kiem/script/a07_shape.py`, `a07_01_ornament.py`, `a07_02_build.py`, `a07_03_bake.py`, `a07_04_texture.py`, `a07_05_export.py`, `a07_06_render.py`; `models/kiem/fbx/Sword/READY.txt`; `kit\reports\A07\01\report.md`, `kit\reports\A07\03\report.md`.
- Ảnh: `kit\reports\A07\01\sosanh_full.png`, `sosanh_hilt.png` (cùng thư mục), `kit\reference\images\sword.png`.
- Phụ kiện: `models/nhan-vat/script/mock_accessories_01_build.py`, `mock_accessories_02_check.py`; `models/nhan-vat/fbx/PhuKien/`; `kit\reports\MOCK\accessories\camera_khop_concept.json`, `do_luoi.json`, `01_canh_concept_dau.png`.
- Rìu: `models/riu/script/riu_*.py`, `models/riu/script/Kiem/`, `docs/riu/`.
- Giáo: `models/giao/script/giao_*.py`, `docs\`.
- Vũ khí bỏ lại: `models/moi-truong/script/a19_shape.py`, `a19_build.py`, `a19_texture.py`, `a19_check.py`; `models/moi-truong/fbx/Weapons/READY.txt`; `kit\reports\A19\01\report.md`, `kit\reports\A19\01\so_concept.png`.
- Thông số từ concept: `pipeline\KNIGHT_ART_SPEC.md`.
