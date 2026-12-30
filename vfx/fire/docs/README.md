# Lửa: đang có gì, ở đâu, chỉnh thế nào

Trong game từ 25-12-2026, bật sẵn cho chuỗi đòn thường. Người chơi bật tắt bằng **Caps Lock**; vào game là tắt, khi đó chỉ còn vệt chém trơn màu thép.

## Các tệp

| Việc | Tệp |
|---|---|
| Lượt vẽ | `game/DaoVongKiem/Source/DVKFire/DVKFire.{h,cpp}` |
| Tô màu; dải màu Cam thật | `game/DaoVongKiem/Shaders/DVKFire.usf`; sửa xong mở lại game là được, không cần biên dịch |
| Mô phỏng hạt, aura, nung | `Source/DVKFire/DVKFireSim.{h,cpp}` |
| Số chọn được cho từng vũ khí | `Source/DVKFire/DVKFireLook.h` |
| Ảnh lửa | `vfx/nguon/lua_dung/`, nhập bằng `ue_canh.sh py b10_lua` vào `/Game/DVK/V2/FX/Lua` |
| Tiếng | `audio/fx_lua/`, dựng `tao_lua2.py`, chọn `chon.sh <bật> <vù>`, nhập `ue_canh.sh py b12_tieng_lua` |

Bắt buộc: `DVKFXCore` và `DVKFire` nạp ở `PostConfigInit` trong `.uproject`; `r.CustomDepth=3` trong `DefaultEngine.ini`; `/Game/DVK/V2/FX` trong `DirectoriesToAlwaysCook`.

## Biến để thử

Đặt lúc mở game, ví dụ `-dpcvars=dvk.Lua.Luong=1.5`. Mặc định là **-1: theo hồ sơ vũ khí**; từ 0 trở lên thì đè.

| Biến | Số trong `FDVKFireLook` | Kiếm |
|---|---|---|
| `dvk.Lua.Day` / `.Luong` / `.Co` / `.Lau` | `Thick` / `Amount` / `Size` / `Last` | 0.33 / 2.00 / 0.85 / 0.50 |
| `dvk.Lua.Nung` / `.Aura` / `.CoAura` | `Heat` / `Aura` / `AuraSize` | 1.00 / 0.80 / 0.65 |
| `dvk.Lua.NungNghi` / `.AuraNghi` / `.NhipNghi` | `IdleHeat` / `IdleAura` / `IdleRate` | 0.30 / 0.27 / 0.51 |
| `dvk.Lua.Quang` / `.LanGiay` / `.Rung` | `Halo` / `Spread` / `Kick` | 1.07 / 2.2 / 2.00 |

Ba biến không theo hồ sơ: `dvk.Lua` (1; 0 là hiệu ứng đời đầu), `dvk.Lua.Tieng` (1; âm lượng), `dvk.Lua.ToiNen` (0; 1 làm tối nền để so với mockup).

## Trang mockup

`kit/reports/FX_HEAVY/mockup_lua/` (lửa khi chém), `mockup_nung/` (nung khi đứng yên), `nghe_tieng_lua/` (nghe tiếng). Mỗi lúc chỉ mở một trang.

## Giấy phép

Ảnh lửa: Unity Labs Paris, CC0 (`vfx/nguon/lua_cc0/NGUON.txt`). Tiếng: CC0 (`vfx/nguon/tieng_lua_cc0/NGUON.txt`).
