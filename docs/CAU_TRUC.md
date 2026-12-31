# Cấu trúc và bảng đường dẫn cũ sang mới

Từ 30-12-2026, ba thư mục `dao-vong-kiem` (kiếm), `giao-dao-vong-kiem`, `riu-dao-vong-kiem` gộp thành ba repo nằm lồng nhau.

| Repo | Nằm ở | Chứa gì | Ai làm |
|---|---|---|---|
| `dvk-codebase` | `dvk/` | Dự án Unreal (cả `Content`), vfx, audio, pipeline, kit, docs, knowledge-base | lập trình, vfx |
| `dvk-model` | `dvk/models/` | `.blend`, `.spp`, FBX, texture nguồn của nhân vật, vũ khí, môi trường | model |
| `dvk-anim` | `dvk/anims/` | `.blend`, FBX, script, mocap của động tác | anim |

`models/` và `anims/` là hai repo riêng, codebase bỏ qua chúng. Commit và push **trong từng thư mục**.

## Vì sao chia như vậy

- **`Content/` ở nguyên trong codebase.** Các `.uasset` trỏ lẫn nhau: anim cần skeleton, material cần texture. Tách ra là hỏng liên kết.
- **Vfx ở chung codebase** vì mã game không biên dịch được nếu thiếu `DVKFXCore`, `DVKFire`, `DVKWeather`.
- File anim trỏ tới texture và rig ở `../models` bằng đường dẫn tương đối, nên hai repo phải nằm cạnh nhau đúng tên.

## Bên trong mỗi nhóm

`models/{nhan-vat, kiem, riu, giao, moi-truong, ban-tho, chung}`

| Thư mục con | Chứa |
|---|---|
| `script/` | script dựng, bake, xuất |
| `blender/`, `painter/` | tệp làm việc |
| `fbx/`, `textures/` | thành phẩm để nhập vào UE |
| `nguon/`, `ref/` | ảnh nguồn, ảnh mẫu |
| `web/` | trang xem tiến trình |

- `moi-truong/bo-tri/`: vị trí rải cảnh (`placements_*.json`) và độ cao địa hình.
- `ban-tho/`: khối thô ban đầu, một số script vẫn đọc.
- `chung/painter/`: lưới dùng chung cho Painter.

`anims/{kiem, giao, riu, mocap}`

- `kiem/fbx/V3` là bộ clip game đang dùng; `kiem/fbx/Dash` là lướt né.
- `giao/du-lieu`, `riu/du-lieu`: mã và số đọc từ clip mẫu. Script chạy trong `tmp/`, nên trước khi dựng lại hãy chép: `mkdir -p anims/giao/tmp && cp -rn anims/giao/du-lieu/* anims/giao/tmp/`.
- `mocap/`: clip nguồn. Điều khoản ở `LICENSE_NOTES.md`.

## Đưa một thay đổi từ model, anim vào game

1. Sửa trong `models/` hoặc `anims/`, xuất FBX, texture; commit và push ở repo đó.
2. Ở gốc `dvk/`, chạy bước nhập tương ứng trong `pipeline/ue_final` (kiếm, đảo) hoặc `pipeline/ue_giao` (giáo).
3. Commit các `.uasset` đổi ở codebase, ghi trong lời nhắn mã commit của repo model hoặc anim.

## Mặc định và cờ

| Mở bằng | Kết quả |
|---|---|
| `Choi_Kiem.bat`, không cờ | cầm kiếm |
| `Choi_Giao.bat`, `-DVKGiao` | cầm giáo |
| Rìu | chưa vào Unreal; mới có model và động tác |

## Không đưa vào git

Bản sao lưu, bản đóng gói, ảnh render, `tmp/`, bản khối thô trong `Content`, ảnh kênh Painter (`kenh/`, `xuat_thu/`), ảnh lửa CC0 chưa dùng (`vfx/nguon/lua_cc0`, còn tệp ghi nguồn), các tệp `.zip` ambientCG (ảnh trong đó đã giải nén). Tất cả còn ở ba thư mục cũ.

## Bảng đường dẫn

Kiếm và đảo, tính từ `dao-vong-kiem/`:

| Cũ | Mới |
|---|---|
| `Source/Blender/*.blend` | `models/<nhóm>/blender/`; `Knight_Anim*`, `Knight_Light`, `Knight_Dash` ở `anims/kiem/blender/` |
| `Source/Blender/a05, a06, a08, a09, a11..a13 *.py` | `models/nhan-vat/script/` |
| `Source/Blender/a07_*.py` | `models/kiem/script/` |
| `Source/Blender/a10_*.py` | `anims/kiem/script/` |
| `Source/Blender/a16..a19 *.py` | `models/moi-truong/script/` |
| `Source/Blender/mock_*.py` | `models/ban-tho/script/` |
| `Source/Painter/Env_*.spp` | `models/moi-truong/painter/` |
| `Source/Textures/Armor` | `models/nhan-vat/nguon/Armor` |
| `Source/Textures/Skin` | `models/nhan-vat/nguon/Skin` |
| `Source/Textures/Castle` | `models/moi-truong/nguon/Castle` |
| `Source/Textures/Island` | `models/moi-truong/nguon/Island` |
| `Source/Textures/Weapons` | `models/moi-truong/nguon/Weapons` |
| `Source/Painter/Knight` | `models/nhan-vat/painter/Knight` |
| `Source/Painter/Sword` | `models/kiem/painter/Sword` |
| `Source/Painter` | `models/chung/painter` |
| `Source/Mocap` | `anims/mocap` |
| `Source/FX_net` | `vfx/nguon` |
| `Export/FBX/Character/V3/Anim` | `anims/kiem/fbx/V3` |
| `Export/FBX/Character` | `models/nhan-vat/fbx` |
| `Export/FBX/Hair` | `models/nhan-vat/fbx/Hair` |
| `Export/FBX/Anim` | `anims/kiem/fbx/goc` |
| `Export/FBX/Dash` | `anims/kiem/fbx/Dash` |
| `Export/FBX/Sword` | `models/kiem/fbx/Sword` |
| `Export/FBX/Castle` | `models/moi-truong/fbx/Castle` |
| `Export/FBX/Island` | `models/moi-truong/fbx/Island` |
| `Export/FBX/Weapons` | `models/moi-truong/fbx/Weapons` |
| `Export/Textures/Knight` | `models/nhan-vat/textures/Knight` |
| `Export/Textures/Hair` | `models/nhan-vat/textures/Hair` |
| `Export/Textures/Skin` | `models/nhan-vat/textures/Skin` |
| `Export/Textures/Sword` | `models/kiem/textures/Sword` |
| `Export/Textures/Castle` | `models/moi-truong/textures/Castle` |
| `Export/Textures/Island` | `models/moi-truong/textures/Island` |
| `Export/Textures/Weapons` | `models/moi-truong/textures/Weapons` |
| `Export/Audio` | `audio` |
| `Export/Mock/Accessories` | `models/nhan-vat/fbx/PhuKien` |
| `Export/Mock` | `models/ban-tho/xuat` |
| `Export/placements_*` | `models/moi-truong/bo-tri/placements_*` |
| `Export/heightfield` | `models/moi-truong/bo-tri/heightfield` |
| `Unreal/DaoVongKiem` | `game/DaoVongKiem` |

Rìu, tính từ `riu-dao-vong-kiem/`:

| Cũ | Mới |
|---|---|
| `Source/Anim/tmp_luu` | `anims/riu/du-lieu` |
| `Source/Anim` | `anims/riu/blender` |
| `Source/combo_*` | `anims/riu/script/combo_*` |
| `Source/Painter` | `models/riu/painter` |
| `Source/Kiem` | `models/riu/script/Kiem` |
| `Source/riu_*` | `models/riu/script/riu_*` |
| `Source/uv_khoa` | `models/riu/script/uv_khoa` |
| `Source/Riu` | `models/riu/blender/Riu` |
| `Export/FBX` | `models/riu/fbx` |
| `Export/Textures` | `models/riu/textures` |
| `Export/Video` | `anims/riu/video` |
| `web_combo` | `anims/riu/web` |
| `web` | `models/riu/web` |
| `ref` | `models/riu/ref` |
| `docs` | `docs/riu` |

Giáo, tính từ `giao-dao-vong-kiem/`:

| Cũ | Mới |
|---|---|
| `Source/anim/tmp_luu` | `anims/giao/du-lieu` |
| `Source/anim` | `anims/giao/script` |
| `Source/Painter` | `models/giao/painter` |
| `Source/giao_*` | `models/giao/script/giao_*` |
| `Source/mo_painter` | `models/giao/script/mo_painter` |
| `Source/Giao` | `models/giao/blender/Giao` |
| `Source/Danh_*` | `anims/giao/blender/Danh_*` |
| `Source/DiChay_*` | `anims/giao/blender/DiChay_*` |
| `Source/Ne_*` | `anims/giao/blender/Ne_*` |
| `Source/Nghi_*` | `anims/giao/blender/Nghi_*` |
| `Source/Combo_*` | `anims/giao/blender/Combo_*` |
| `Export/FBX/Anim` | `anims/giao/fbx` |
| `Export/FBX` | `models/giao/fbx` |
| `Export/Textures` | `models/giao/textures` |
| `Unreal/script` | `pipeline/ue_giao` |
| `Unreal/DaoVongKiem` | `game/DaoVongKiem` |
| `web_anim` | `anims/giao/web` |
| `web_ghep` | `anims/giao/web_ghep` |
| `web` | `models/giao/web` |
| `ref` | `models/giao/ref` |
| `docs` | `docs/giao` |
