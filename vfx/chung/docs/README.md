# Phần chung: nét chém, nhịp, tiếng, cách quay

## Các tệp

Tính từ `game/DaoVongKiem/Source/`.

| Tệp | Việc |
|---|---|
| `DVKFXCore/DVKBladePath.*` | Đọc đường lưỡi từ clip |
| `DVKFXCore/DVKElementFX.h` | Giao diện mọi nguyên tố phải theo; ba dáng đòn |
| `DaoVongKiem/DVKWeaponFX.h` | Khuôn của một hồ sơ vũ khí |
| `DaoVongKiem/DVKWeaponFX_Kiem.cpp` | Hồ sơ kiếm, gồm cả lửa trên kiếm |
| `DaoVongKiem/DVKHeavyFX.cpp` | Nhịp, khựng, rung, tiếng, nối vào nhân vật |
| `DaoVongKiem/DVKHeavyFX_Ve.cpp` | Vẽ nét trơn, tia, tàn, bụi |
| `DaoVongKiem/DVKHeavyFX_Manh.cpp` | Chém mạnh, bản thử |
| `DaoVongKiem/DVKHeavyFX_MayAnh.cpp` | Chụp nền cho mockup |

Tên `HeavyFX` là tên cũ, giữ lại vì nhiều script đọc log theo tên đó. Nay nó lo mọi đòn.

## Cờ dòng lệnh

| Cờ | Tác dụng |
|---|---|
| `-DVKKhongFX` | Tắt toàn bộ hiệu ứng, nhịp mới và khựng của chuỗi thường (mặc định bật) |
| `-DVKHeavyFX` | Thêm hiệu ứng, nhịp mới và khựng cho chém mạnh (bản thử) |
| `-DVKTest -DVKMode=fx` | Máy thử đánh để quay phim; mặc định một cú chém mạnh |
| `-DVKLight` | Với `fx`: đánh chuỗi nhẹ thay vì chém mạnh |
| `-DVKNhat=4` | Với `fx`: số nhát trong chuỗi |
| `-DVKYaw=90` | Góc camera khi quay |
| `-DVKFXPlate` | Không vẽ hiệu ứng, ghi máy quay và đường kiếm ra log |
| `-DVKFXMatte` | Kèm Plate: ẩn người, giữ bóng |
| `-DVKFXKiem` | Kèm Plate: phủ xanh lá lưỡi kiếm, tắt bloom |
| `-DVKFXBam` | Ghi số đỉnh, nhịp, tiếng từng khung để so hai bản code |

## Biến console

`ConsoleKeys=None` nên người chơi không mở được console. Đặt bằng `-dpcvars=` hoặc `-ExecCmds=`.

| Biến | Mặc định | Việc |
|---|---|---|
| `dvk.HeavyFX` | 1 | 0 tắt hình để so |
| `dvk.HeavyFX.Timing` | 1 | 0 trả nhịp gốc của clip |
| `dvk.HeavyFX.Hold` | 0.10 | Khựng ở đỉnh chém mạnh, giây |
| `dvk.HeavyFX.Shake` | 1.45 | Độ rung camera |
| `dvk.HeavyFX.Line` | 270 | Nửa chiều dài vệt trắng, cm |
| `dvk.HeavyFX.Volume` | 1 | Âm lượng lớp hiệu ứng |

Chúng không có tác dụng khi game mở với `-DVKKhongFX`. Khựng của chuỗi nhẹ nằm trong hồ sơ vũ khí.

## Vật liệu và tiếng của hiệu ứng

| Bước | Ra |
|---|---|
| `python vfx/nguon/tao_anh.py` | Ảnh nhiễu `T_FX_Net`, `T_FX_Nhieu` |
| `ue_canh.sh py b8_heavy_fx` | `M_FX_Sang`, `M_FX_Toi`, `M_FX_Ruc` và 8 tiếng `SFX_FX_*` |
| `ue_canh.sh py b9_net_chem` | `M_FX_Net`, `M_FX_Gio`, `M_FX_Lua` |

Tất cả vào `/Game/DVK/V2/FX`. Thư mục này đã có trong `DirectoriesToAlwaysCook` của `Config/DefaultGame.ini`, vì mã nạp bằng chuỗi.

## Quay phim và làm lại mockup

```bash
bash pipeline/ue_final/quay_fx.sh <tên> <góc> test 60                              # chém mạnh, LV_TestAnim
THEM="-DVKLight -DVKNhat=4" bash pipeline/ue_final/quay_fx.sh <tên> <góc> test 60  # chuỗi nhẹ
bash Luu_tu_nhap/luc_chup.sh 7 dvk_tam                                             # sáu lượt nền và mặt nạ, bộ số 7
```

Đóng gói trang: chạy `python dong_goi2.py` trong thư mục mockup; `nhanh` là chỉ tính lại đường lửa, `3:cu`, `5:manh`, `6:rat` là tệp mức lực. Tiếng chỉ khớp ở lượt 30 hình/giây.
Thư mục ảnh đặt tên ngược: `_ben` là yaw 0, `_sau` là yaw 90.
