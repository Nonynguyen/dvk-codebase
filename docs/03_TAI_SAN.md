# Tài sản: hình ảnh, chuyển động, âm thanh

Quy ước chung: đơn vị cm, tỉ lệ 1, normal kiểu DirectX. Texture đặt tên `T_<Bộ>_BC` (màu, sRGB), `_N` (normal), `_ORM` (R bóng khe, G độ nhám, B kim loại, không sRGB). Mỗi thư mục trong `models/*/fbx` và `models/*/textures` có `READY.txt` ghi cách nhập và những gì đã đổi.

## Nhân vật

| Thứ | Chỗ | Ghi chú |
|---|---|---|
| Bản gốc | `E:\Model\...` | **Chỉ đọc** |
| Concept | `kit/reference/images/`, và `01_REF\01_CONCEPT` trong thư mục bản gốc | Chuẩn để so |
| Lưới, xương, trọng số | `models/nhan-vat/blender/Knight_Rig.blend` | Thay cho Knight_v005 và v006 trong đề bài |
| Tóc và bím | `models/nhan-vat/blender/Knight_Hair.blend` | Hair card; script `a13_*.py` |
| Kiếm | `models/kiem/blender/Sword.blend` | Dài 156 cm |
| Bản game đang dùng | `models/nhan-vat/fbx/V3/` | 142 xương, cao 197 cm, 7 vật liệu |

Dựng lại từ Blender: `a08_rig.py` → `a09_weights.py` → `a09_export.py`. Clip mới 74 xương phải qua `a09_secondary.py -- <vào.fbx> <ra.fbx>` để thêm chuyển động váy, khăn, xích và tóc.

Khi nhập: giữ nguyên normal của FBX, không tính lại. Các xương `root`, `pelvis`, `Sword_R`, `chain_back_l_01`, `chain_back_r_01` phải đặt Translation Retargeting là Animation; `b4_nhan_vat` đã tự làm.

Phụ kiện (vương miện, lông tai, hoa sen) vẫn lấy từ `models/nhan-vat/fbx/PhuKien/`.

## Texture nhân vật

- `models/nhan-vat/painter/Knight.spp`: giáp và phụ kiện. `Sword.spp`: kiếm. `Env_*.spp`: đá, gỗ, cỏ, đất, kim loại.
- **Không xuất lại vải từ `Knight.spp`.** Bản vải trong game được chỉnh sau khi xuất, bằng các script trong `pipeline/a12/` (`ao_hai_mat.py`, `va_vai.py`); xuất lại sẽ mất phần chỉnh.
- Da làm bằng `a12_skin_*.py`, không phải Painter.
- Kênh AO trong ORM hiện không có tác dụng trong UE, vì dự án giữ `r.AllowStaticLighting` mặc định.

## Animation

Nguồn: clip chủ dự án cung cấp (`anims/mocap/user_anim`, `user_anim_slash`, `user_anim_light`), đã chuyển sang bộ xương nhân vật trong Blender. UE không cần retarget. Tất cả 30 khung mỗi giây, đứng tại chỗ, không root motion.

| Clip trong game | Nguồn | Dài |
|---|---|---|
| `AS_Idle` | Standing Idle | 6,0 s |
| `AS_Walk`, `AS_Run` | Walking, Unarmed Run Forward | 0,93 và 0,8 s |
| **`AS_Light1` đến `AS_Light4`** (chuỗi đang dùng) | Universal Animation Library 2, CC0 | 1,20 / 1,27 / 1,73 / 1,53 s |
| `AS_SlashMove` (chém khi đang đi) | xem `anim_info.json` | |
| `AS_Dash_*`, 8 hướng | Tự dựng theo video mẫu, `a10_dash.py` | 0,87 s |
| `AS_Combo1` (bộ dự phòng, tới `AS_Combo5`) | light slash | 1,40 s |
| `AS_Combo2` | Thrust Slash | 1,23 s |
| `AS_Combo3` | Stable Sword Outward Slash | 1,20 s |
| `AS_Combo4` | Sword And Shield Slash (thư mục slash) | 1,13 s |
| `AS_Combo5` | Sword And Shield Attack | 1,27 s |
| `AS_SlashHeavy` | Sword And Shield Slash | 2,37 s |
| `AS_Jump` | Standing Jump | 1,73 s |
| `AS_IdleToPlant`, `AS_IdlePlant`, `AS_PlantToIdle` | Tự dựng theo concept; nhịp thở từ CMU 111_28 | 1,0 / 7,0 / 1,0 s |

Số liệu chính xác nằm ở `anims/kiem/fbx/V3/anim_info.json`. Clip đi được phát nhanh 1,11 lần và clip chạy 1,26 lần để khớp tốc độ 180 và 320 cm/s.

Chuỗi mới dựng ở `anims/kiem/blender/Knight_Light.blend`, xuất qua `anims/kiem/fbx/V4_light/` rồi chép vào `V3/`. Clip lướt ở `anims/kiem/fbx/Dash/`, không đi qua `anim_info.json`.

**Clip váy mới, chưa vào game:** `anims/kiem/fbx/vay_cho_nhap/` có `AS_SlashHeavy` và `AS_Jump` đã sửa lỗi hở hông. Chỉ xương váy khác bản cũ. Cách nhập: [04_TRANG_THAI.md](04_TRANG_THAI.md), việc số 2.

## Cảnh

| Phần | Tệp Blender | Script | Vị trí đặt |
|---|---|---|---|
| Thành | `CastleKit.blend` | `a17_*.py` | `placements_castle.json` (276 vật) |
| Địa hình, rừng nền, cỏ | `Island.blend` | `a16_*.py` | `placements_island.json` (1.517), `placements_grass.json` (27.779) |
| Cây cổ thụ, rễ | `ForestKit.blend` | `a18_*.py` | trong `placements_island.json` |
| Gươm giáo bỏ lại | `WeaponsField.blend` | `a19_*.py` | `placements_weapons.json` (131 vũ khí, 4 cọc) |

- Đường đi gồm 18 mốc P01 đến P18 trong `kit/reference/route.csv`. Mốc chính: P01 bờ đá, P06 rừng già, P10 bìa rừng, P14 đồng gươm giáo, P18 sân cổng.
- Trục: X dương là bắc, Y dương là đông, gốc 0 ở thành.
- Giữ hành lang đường, lỗ cổng, vòng trống quanh P14 và sân P18. Vật mới không được lấn vào.
- Cây dùng bóng cứng (`bong_cung` trong `cau_hinh.json`): bóng lá không động theo gió, đổi lại rừng nhanh hơn nhiều. Chưa kiểm bóng lá khi di chuyển.
- `a18_trees.py` ghi tệp trung gian vào `Luu_tu_nhap/island/`.

## Âm thanh

- 38 tệp WAV 48 kHz trong `audio/`, tất cả **tự tổng hợp** bằng Python (`_nguon/tao_am.py`). Nguồn từng tệp: `audio_sources.csv`.
- Âm lượng và nhóm: `audio.json`. Thời điểm phát theo clip: `events.json`.
- Đổi thời điểm hoặc nhóm âm: chạy `_nguon/tao_su_kien.py`, chạy `b7_am_thanh`, **chép tay** `_nguon/cpp_de_xuat/DVKAudioTable.inl` vào thư mục mã C++, rồi biên dịch lại.
- Đổi địa hình: chạy thêm `_nguon/tao_mat_dat.py` (bằng Blender) và chép `DVKGroundMap.inl` theo cùng cách.
- 8 tiếng hiệu ứng chém `SFX_FX_*` ở `audio/fx_heavy/`, sinh bằng `tao_fx.py`, vào `/Game/DVK/V2/FX`. Không đi qua `audio.json` và `events.json`.
- Chất lượng nghe mới kiểm bằng số đo; chưa ai nghe và chốt.

## Bản quyền cần kiểm trước khi công khai

| Thứ | Tình trạng |
|---|---|
| Nhân vật, trang phục, concept (Ghostblade) | Của tác giả gốc. Dùng cá nhân; **phải có quyền trước khi phát hành hoặc bán** |
| Clip chủ dự án cung cấp | Xương kiểu Mixamo. Kiểm điều khoản của nơi tải; không phát hành riêng tệp clip |
| Clip chuỗi 4 đòn (Quaternius) | CC0 1.0 |
| Tiếng lửa gốc (OpenGameArt, `vfx/nguon/tieng_lua_cc0/NGUON.txt`) | CC0 |
| Ảnh lửa mô phỏng (Unity Labs Paris) | CC0; `vfx/nguon/lua_cc0/NGUON.txt`. Chưa vào game |
| Mocap CMU | Dùng được trong game, không bán lại dữ liệu. Nên ghi nguồn; câu ghi nguồn ở `anims/mocap/LICENSE_NOTES.md` |
| Texture môi trường | Tự tạo hoặc CC0; nguồn ghi trong báo cáo và `models/*/nguon/` |
| Âm thanh | Tự tổng hợp |
