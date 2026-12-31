# Kiến trúc mã

Toàn bộ cách chơi viết bằng C++, không có Blueprint logic. Mã ở `game/DaoVongKiem/Source/DaoVongKiem/`, khoảng 5.000 dòng (25-12-2026). Log dùng nhóm `LogDVK`.

## Các tệp

| Tệp | Việc |
|---|---|
| `DVKGameMode` | Chọn nhân vật; `AutoFit()` tự chỉnh theo máy; bật máy thử khi có `-DVKTest` |
| `DVKKnight` | Nhân vật: phím bấm, di chuyển, chuỗi đòn, nhảy, chống kiếm, camera, tùy chỉnh |
| `DVKDash` | Lướt né 8 hướng, và bài thử `dash` |
| `DVKHeavyFX` | Hiệu ứng chém: hình, tiếng, nhịp, khựng, rung. Chuỗi thường bật sẵn, tắt bằng `-DVKKhongFX`; chém mạnh cần `-DVKHeavyFX` |
| `DVKWeaponFX`, `DVKWeaponFX_Kiem` | Hồ sơ hiệu ứng của từng vũ khí: mốc đòn, nhịp, nguyên tố, tiếng |
| Module `DVKFXCore` | Phần chung: đường lưỡi từ clip, giao diện nguyên tố |
| Module `DVKFire` | Lửa: mô phỏng hạt và lượt vẽ sau Tonemap. Tài liệu: [vfx/](../vfx/README.md) |
| `DVKWeather` | Thời tiết: sáu kiểu, chuyển dần đèn, sương, vòm trời, gió cỏ, tiếng, sét 10 giây một lần. Tài liệu: [vfx/weather](../vfx/weather/docs/README.md) |
| Module `DVKWeather` | Hai lượt vẽ của thời tiết: làm ướt GBuffer sau base pass; mưa, nước bắn, tia chớp sau Tonemap (`Shaders/DVKWeather.usf`) |
| `DVKKnightSetup.h` | Kiểu dữ liệu của `DA_KnightSetup`: lưới, clip, tốc độ, phụ kiện |
| `DVKAnimInstance` | Đồ thị animation viết bằng C++ |
| `DVKSpringArm.h` | Cần camera: co ngay khi gặp vật cản, dãn từ từ khi hết |
| `DVKLegend` | Bảng phím trên màn hình (Slate) |
| `DVKMiniMap` | Mini map xoay theo camera, phím M; ảnh nền do `pipeline/lang/ban_do.py` vẽ |
| `DVKFauna` | Quạ, mòng biển, chuột, dơi của làng |
| `DVKLangTest` | Bài thử `-DVKMode=lang`: đi hết làng |
| `DVKAudio` | Âm nền theo vùng, bước chân theo mặt đất, tiếng của động tác |
| `DVKWorldActors` | `ADVKInstances` (rải cây, cỏ, đá, vũ khí) và tường vô hình |
| `DVKTestDriver` | Máy thử tự động, không chạy trong bản Shipping |
| `DVKAudioLog` | Ghi nhật ký âm khi có `-DVKRecord` |
| `DVKEditorTools` | Hai hàm cho script Python trong editor |
| `DVKAudioTable.inl`, `DVKGroundMap.inl` | **Tệp sinh tự động, đừng sửa tay.** Script trong `audio/_nguon/` ghi ra `_nguon/cpp_de_xuat/`, rồi chép sang đây |
| `DVKDashTable.inl` | **Tệp sinh tự động** từ `anims/kiem/script/a10_dash.py`: tốc độ capsule khi lướt |

## Dữ liệu nhân vật đi đường nào

```
models/nhan-vat/fbx/V3/ (SK_NuHiepSi.fbx, Anim/AS_*.fbx, anim_info.json)
   -> pipeline/ue_final/b4_nhan_vat.py
   -> /Game/DVK/V2/Character/DA_KnightSetup
   -> ADVKKnight đọc lúc bắt đầu
```

Tốc độ, thời điểm nối đòn và lực đòn **không ghi cứng trong C++**. Ngoại lệ: bảng lướt né, và bảng mốc đòn cùng nhịp đòn trong `DVKWeaponFX_Kiem.cpp`. Chúng nằm ở `anim_info.json` và `pipeline/ue_final/cau_hinh.json`. Sửa ở đó rồi chạy lại `b4_nhan_vat`. Giá trị `RunSpeed = 420` trong `DVKKnight.h` chỉ là mặc định dự phòng; game chạy 180 (đi) và 320 (chạy) cm/s.

Log đúng khi vào game: `Bo nhan vat: /Game/DVK/V2/Character/DA_KnightSetup..., di 180 chay 320 cm/s`. Thiếu tài nguyên thì có dòng `Thieu asset ...`.

## Điều khiển

| Việc | Bàn phím, chuột | Tay cầm Xbox |
|---|---|---|
| Đi | W A S D | Cần trái |
| Chạy (giữ) | Shift | RT hoặc LB |
| Xoay camera | Chuột | Cần phải |
| Chuỗi 4 đòn | Chuột trái | X |
| Chém mạnh | Chuột phải | Y |
| Nhảy | Phím cách | A |
| Lướt né 8 hướng | Q hoặc Ctrl trái | B |
| Chống kiếm, nhấc kiếm | F | D-pad xuống |
| Quay chậm (100, 50, 20%) | T | View |
| Đổi chế độ kiếm, phép | P | |
| Đổi thời tiết | R | D-pad trái |
| Mini map: nhỏ, cả đảo, tắt | M | |
| Ẩn, hiện bảng phím | H | Menu |
| Tốc độ chuột | - và + | |
| Đảo camera lên xuống | | D-pad lên |
| Đảo camera trái phải | | D-pad phải |
| Thoát | Esc | |

Phím 1 đến 0 phát từng clip để xem, có ở bản editor và Development, không có ở Shipping. Phím V đổi tốc độ chạy 1, 3, 6 lần để soát map (hoặc mở game với `-DVKChayNhanh=6`), cũng không có ở Shipping.

Thêm nút mới: khai trong `BuildInput()` và `SetupPlayerInputComponent()`, rồi thêm dòng vào `DVKLegend.cpp` và `pipeline/dong_goi/HUONG_DAN_CHOI.txt`.

## Đòn đánh

- Chuỗi chuột trái: `AS_Light1` đến `AS_Light4`. Bộ cũ `AS_Combo1` đến `AS_Combo5` còn trong dự án, đổi bằng `pipeline/ue_final/doi_chuoi.py`. Mỗi lần bấm một nhát; giữ chuột chỉ ra một nhát.
- Bấm khi một đòn đang phát thì đòn kế được xếp hàng (`bComboQueued`) và nối ở `ChainTime`.
- Đang đi hoặc chạy mà bấm: đòn phủ lên thân trên, chân vẫn bước (`Upper` trong `DVKAnimInstance`). Bấm tiếp thì vào đòn ba (`UpperNext`), vì kiếm đang ở bên phải.
- Lướt được phép ngắt đòn khi đã qua mốc nối; chém được nối sau lướt từ 0,43 s.
- Tốc độ lao tới của mỗi đòn lấy từ đường cong `Speed` theo khung. Clip không có root motion.
- `OnSlashWatchdog` mở khóa điều khiển nếu montage không báo kết thúc.
- Chưa có kẻ địch hay sát thương. Đề bài không yêu cầu.

## Animation

Đồ thị cố định: **Locomotion → Slot DefaultSlot → FloorLift → Output**.

- Đi và chạy dùng chung một pha bước, nên chuyển tốc độ không lệch chân.
- `FloorLift` nâng thân để chân không chìm dưới sàn khi nhảy lúc đang chạy. Đo 12 cú: chìm tối đa 0,04 cm, trước đó 9,33 cm.
- `TuckSwordArm` ép tay cầm kiếm sát người ở dáng đứng, đi, chạy; tự tắt dần khi tay rời xa dáng đó.
- Tóc là `SK_Hair`, dùng cùng bộ 142 xương và theo dáng thân.

## Camera

- Cần dài 300 cm, lệch vai (42, 8) cm, góc nhìn 75 độ.
- Khi quỳ ở đòn chém mạnh, camera hạ theo hông: tìm biến `ArmGoal` trong `DVKKnight.cpp`. **Bản hiện tại của dòng này chưa đo.** Bản ngay trước: còn 3 trên 47 khung bị cắt chân khi nhìn từ sau, 7 trên 47 khi nhìn từ trước.
- Khi lướt: góc nhìn 75 lên 81 độ rồi về, độ trễ camera tối đa 40 lên 100 cm.
- Đòn mạnh làm camera giật nhẹ (`Kick`) và rung tay cầm, theo `Power` của từng đòn.

## Tự chỉnh theo máy: `AutoFit()`

Chạy trong `StartPlay`, trừ khi có `-DVKNoAuto` hoặc `-DVKTest`.

1. Đặt toàn màn hình không viền theo độ phân giải màn hình chính. Bỏ qua nếu dòng lệnh có `-ResX` hoặc `-windowed`.
2. Lần mở đầu, hoặc khi đổi card: chọn mức đồ họa theo bộ nhớ card (từ 9 GB là Epic, từ 7 GB là High, còn lại Medium; mới thử trên RTX 3080). Ánh sáng và phản chiếu không xuống dưới High, vì thấp hơn sẽ mất Lumen.
3. Bật dynamic resolution, nhắm 13,3 ms mỗi khung. Độ nét bên trong dao động khoảng 720 đến 1440 dòng.

Kết quả ghi ở log: `Tu chinh theo may: ...`. Trên RTX 3080, 1440p: mọi mức bằng 3 (Epic), độ nét 50 đến 100%.

## Cài đặt được lưu ở đâu

`GameUserSettings.ini`, mục `[DVK]`: `MouseScale`, `InvertPadY`, `InvertPadX`, `AutoGpu`.

| Bản | Thư mục |
|---|---|
| Development | `Build/<bản>/Windows/DaoVongKiem/Saved/Config/Windows/` |
| Shipping | `%LOCALAPPDATA%\DaoVongKiem\Saved\Config\Windows\` |

Xóa dòng `AutoGpu` để game chọn mức lại.

## Cờ dòng lệnh

| Cờ | Tác dụng |
|---|---|
| `-DVKNoAuto` | Tắt `AutoFit`. **Bắt buộc khi đo tốc độ**, nếu không độ nét sẽ tự đổi |
| `-DVKMock` | Dùng nhân vật khối thô |
| `-DVKTest` | Bật máy thử tự động |
| `-DVKMode=` | `route` `slash` `walls` `all` `shots` `char` `anim` `cay` `clip` `am` `doan` `fx` `dash` |
| `-DVKFrom=` `-DVKTo=` `-DVKRun` | Đoạn đường P01 đến P18 cho chế độ `doan`; `-DVKRun` là chạy |
| `-DVKFast` | Đi thử nhanh 6 lần; không dùng để kết luận về tốc độ khung hình |
| `-DVKOut=` | Thư mục ghi kết quả và ảnh |
| `-DVKRecord` | Ghi nhật ký âm |
| `-DVKKhongFX`, `-DVKHeavyFX`, `-DVKLight`, `-DVKNhat=`, `-DVKYaw=`, `-DVKFX...` | Hiệu ứng chém và quay phim: [vfx/chung/docs](../vfx/chung/docs/README.md), kèm các biến `dvk.HeavyFX.*` |

## Cấu hình đáng nhớ trong `Config/`

| Khóa | Vì sao |
|---|---|
| `r.Shadow.Virtual.ResolutionLodBiasDirectional=-0.5` | Giảm mạnh thời gian vẽ bóng trong rừng. Giá trị ini thắng mức Epic (-1,5) |
| `bAllowHighDPIInGameMode=True` | Không có thì hình bị mờ trên màn hình phóng 125% |
| Lumen, Virtual Shadow Map, TSR, chỉ SM6 | Máy chơi phải hỗ trợ DirectX 12 và Shader Model 6 |
| `Interchange.FeatureFlags.Import.FBX=0` | Script nhập dùng bộ nhập FBX cũ |
| `DirectoriesToAlwaysCook` | Character, Anim, Audio, FX nạp bằng chuỗi |
| `DirectoriesToNeverCook` | Giữ map khối thô và tài nguyên thử ngoài bản đóng gói |
| `r.AllowStaticLighting` để mặc định | Đã thử A/B; tắt đi làm rừng tối hơn và lộ đốm cỏ |

Các plugin ModelContextProtocol, AllToolsets, AIAssistant, Fab, RemoteControl, PythonScriptPlugin, EditorScriptingUtilities chỉ bật cho Editor. ProceduralMeshComponent bật cho cả game, dùng cho hiệu ứng chém.
