# Hợp đồng chung cho bản MOCK (Đảo Vọng Kiếm)

Mục tiêu: bản chơi thử sớm trong UE 5.9. Đi từ bờ đá qua rừng tới đồng gươm giáo và cổng thành, xoay camera, chạy, chém một nhát. Ưu tiên hình khối, tỷ lệ và chạy được. Chưa cần texture cuối. Không đánh PASS phiếu nào trong kit/state/status.json.

Gốc: `<gốc repo>`. Đề bài: `kit/AGENTS.md`, `kit/tasks/Axx.md`, `kit/reference/route.csv`, ảnh `kit/reference/images/{concept,map,hero,sword}.png` (xem ảnh trước khi dựng).

## Luật an toàn
- `E:\Model\...` CHỈ ĐỌC. Không lưu, không xóa, không ghi gì ở đó.
- Người dùng đang mở Blender (PID blender.exe có sẵn) và Painter. Không đóng, không gửi lệnh, không kill tiến trình nào mình không tự khởi động.
- Chỉ dùng Blender nền: `"C:/Program Files/Blender Foundation/Blender 5.2/blender.exe" -b --factory-startup --disable-autoexec ... --python-exit-code 1 -P script.py`
- Chỉ ghi vào các file/thư mục mình sở hữu (bảng dưới). Không đụng file của track khác. Không tải gì từ mạng, không publish.
- Dự án UE chỉ do track UE mở.
- Mỗi lệnh kiểm tra nên xong trong khoảng 1 phút; việc độc lập thì chạy song song vừa phải (tối đa 2 Blender một lúc mỗi track).

## Trục và đơn vị
- Blender dùng mét, Z lên. UE dùng cm. Quy đổi vị trí thế giới: `ue_x = 100*bx`, `ue_y = -100*by`, `ue_z = 100*bz`. Tức là bx = ue_x/100, by = -ue_y/100. Bắc = +X, Đông UE = +Y = Blender -Y.
- FBX tĩnh: `bpy.ops.export_scene.fbx(use_selection=True, apply_unit_scale=True, apply_scale_options='FBX_SCALE_NONE', global_scale=1.0, axis_forward='-Z', axis_up='Y', mesh_smooth_type='FACE', add_leaf_bones=False, bake_anim=False)`, transform đã apply, scale dương. Mỗi mesh một FBX, tên file = tên asset.
- Pivot: chân vật thể, ở giữa, z=0 (kiếm người chơi: giữa cán). Module thành: xem track Thành.
- Va chạm: thêm `UCX_<TênMesh>_00`, `_01`… lồi vào cùng FBX khi vật cần chặn người chơi. Vật trang trí nhỏ không cần.

## Slot vật liệu (dùng đúng tên, track UE tạo vật liệu màu trơn tương ứng)
M_Stone, M_StoneDark, M_Moss, M_Bark, M_Leaf, M_Grass, M_DryGrass, M_Dirt, M_Ground, M_Sand, M_Steel, M_Rust, M_Wood, M_Leather, M_ClothRed, và cho nhân vật: M_Skin, M_Eye, M_Armor, M_ClothLeather, M_Gold, M_HairTemp.

## File đặt vật thể
`models/ban-tho/xuat/placements_<track>.json`: danh sách `{"asset":"SM_X","x":ue_cm,"y":ue_cm,"z":ue_cm hoặc null,"yaw":độ,"pitch":0,"roll":0,"scale":1.0,"group":"tên","collide":true|false}`. Tọa độ và góc theo UE. `z:null` nghĩa là UE tự thả xuống mặt đất, rồi cộng `"z_offset"` (cm, mặc định 0).

## Chủ sở hữu
| Track | Script | Blend | Xuất |
|---|---|---|---|
| Nhân vật | models/ban-tho/script/mock_knight*.py | models/nhan-vat/blender/Knight_mock.blend | models/ban-tho/xuat/Character/SK_NuHiepSi.fbx, AS_Idle/AS_Walk/AS_Run/AS_Slash.fbx, SM_HairTemp.fbx |
| Vũ khí | models/ban-tho/script/mock_weapons*.py | models/ban-tho/blender/Weapons_mock.blend | models/ban-tho/xuat/Weapons/SM_KiemVong.fbx, SM_Field*.fbx, placements_weapons.json |
| Thành | models/ban-tho/script/mock_castle*.py | models/ban-tho/blender/CastleKit_mock.blend | models/ban-tho/xuat/Castle/SM_*.fbx, placements_castle.json |
| Đảo và rừng | models/ban-tho/script/mock_island*.py | models/ban-tho/blender/Island_mock.blend | models/ban-tho/xuat/Island/SM_*.fbx, placements_island.json, heightfield.json |
| UE | pipeline/ue_*.py, game/DaoVongKiem/** | - | game/DaoVongKiem |

Ảnh kiểm tra: `kit/reports/MOCK/<track>/`.

## Kích thước chung
- Đảo khoảng 480 m, biển z=0. Trảng cỏ bán kính khoảng 95–100 m quanh gốc. Thành 72 (đông-tây) × 64 (bắc-nam) m, tâm (0,0), cổng phía NAM, tường nam ở ue_x ≈ -3200. Nền thành phẳng ở ue_z=1200 trong bán kính khoảng 48 m quanh tâm.
- Đường mòn nối 18 điểm trong route.csv, cao độ mặt đất theo cột ground_z_cm, rộng 3–5 m.
- P18 (-2600, 0) nằm ngay sau vòm cổng: vòm và sân sau cổng phải trống, đá sập chặn từ ue_x > -1600.
- Vòng trống bán kính 6 m quanh P14 (-7000, 2800).
- Nhân vật cao khoảng 1,97 m trong Blender, mặt nhìn về -Y (thành +Y trong UE; UE xoay mesh -90° để hướng +X).
- Kiếm: theo KNIGHT_ART_SPEC.md (156 cm, lưỡi 113 cm). Mũi +Z cục bộ của Blender, gốc ở điểm nắm tay phải, cạnh chém ±X.

## Báo cáo cuối của mỗi track
Ngắn: file đã xuất, số tam giác, đã kiểm tra gì bằng cách nào, điều chưa làm hoặc còn lỗi. Không nói đạt nếu chưa thử.
