# Chuỗi đòn mới và lướt né

Cập nhật 25-12-2026. Có trong bản đóng gói từ 25-12-2026.
**Hiệu ứng chém, lửa, mockup, tiếng: đã chuyển sang [vfx/](../vfx/README.md).** Bài học về clip: [ghep-animation](../knowledge-base/ghep-animation.md) mục 13 đến 16.

## Đang ở đâu

| Phần | Trong game từ editor | Ghi chú |
|---|---|---|
| Chuỗi 4 đòn `AS_Light1..4` | Có, mặc định | Chủ dự án đã duyệt đòn 1, 2, 3. Đòn 4 ở mức `manh` (chốt 25-12-2026) |
| Lướt né 8 hướng | Có, mặc định | Đã đo bằng bài `dash`. Chưa có ghi nhận chủ dự án duyệt |
| Hiệu ứng, lửa, tiếng | Có, mặc định | Xem [vfx/](../vfx/README.md) |

## Mở thử

| Muốn xem | Mở |
|---|---|
| Hiệu ứng chém trên đảo | `Thu_Heavy_FX.bat` |
| Lướt né trên map phẳng | `Thu_Dash.bat` |
| Từng động tác | `Thu_Animation.bat` |

## Dựng lại chuỗi đòn

```bash
cd <gốc repo>; export MSYS_NO_PATHCONV=1
bash pipeline/light_dung.sh 0            # Blender: dựng Knight_Light.blend
bash pipeline/light_xuat.sh AS_Light4    # xuất thân, tính vải -> anims/kiem/fbx/V4_light
cp anims/kiem/fbx/V4_light/Anim/AS_Light4.fbx anims/kiem/fbx/V3/
# BẮT BUỘC: chép mục AS_Light4 của V4_light/than/anim_info.json sang V3/anim_info.json
bash pipeline/ue_final/ue_canh.sh py b4_nhan_vat
```

- Quên dòng bắt buộc thì capsule đi theo bảng cũ và chân trượt. Đoạn Python làm sẵn việc này nằm trong `Luu_tu_nhap/luc_hang.sh`.
- `Luu_tu_nhap/nap_va_chup4.sh` chạy trọn một lượt nhưng **thiếu** bước đó.
- Kiểm: quãng tiến đo trong game phải bằng `quang_duong_cm` (đòn 4 mức `manh`: 73,5 khai, 73,7 đo).

**Đổi mức lực đòn 4:** `bash Luu_tu_nhap/luc_dung.sh manh` dựng vào `Luu_tu_nhap/luc/manh`, không đụng game. Đo trong game: `vua` 66,2 cm, `manh` 73,7 cm, `rat_manh` 81,2 cm.

**Quay lại chuỗi 5 đòn cũ:**

```bash
python pipeline/ue_final/doi_chuoi.py cu       # về bộ mới: light
bash pipeline/ue_final/ue_canh.sh py b4_nhan_vat
```

## Dựng lại lướt né

```bash
bash pipeline/dash_dung.sh <thư mục tạm>       # Blender: dash.blend và ảnh kiểm
bash pipeline/ue_final/ue_canh.sh py b9_dash   # nhập anims/kiem/fbx/Dash
bash pipeline/ue_final/quay_dash.sh <tên> 0    # đo và quay
```

`dash_dung.sh` chỉ dựng và chụp kiểm. Nó để bảng tốc độ cạnh tệp blend, tên `dash_DVKDashTable.inl`: chép tay thành `DVKDashTable.inl` trong thư mục mã rồi biên dịch.
FBX trong `anims/kiem/fbx/Dash` xuất bằng `a10_export.py` rồi tính vải bằng `a09_clips.py`, giống chuỗi đòn **(suy ra, chưa có script gộp)**. FBX và bảng phải cùng một bản dựng.
Số đo gần nhất: `kit/reports/DASH/v2/test_log.txt`.

## Hai dự án tạm

| Thư mục | `Content` | Dùng để |
|---|---|---|
| `Luu_tu_nhap/dvk_tam` | **junction** tới Content chính | Biên dịch và quay khi cửa sổ game đang giữ DLL |
| `Luu_tu_nhap/dvk_luc` | bản chép thật, 772 MB | Nạp clip mức lực khác |

**Không xóa đệ quy `dvk_tam`.** Gỡ junction trước: `cmd /c rmdir Luu_tu_nhap\dvk_tam\Content` (chỉ gỡ liên kết).

## Sao lưu của phần này

| Thư mục | Là bản |
|---|---|
| `pipeline/ue_final/cpp/sao_luu/truoc_heavy_fx` | C++ trước khi có hiệu ứng |
| `pipeline/ue_final/sao_luu_light_20261225` | Đầy đủ, trước khi đổi chuỗi đòn (kèm SHA256) |
| `pipeline/ue_final/sao_luu_light_v1` | Trước khi thêm lửa bản đầu |
| `pipeline/ue_final/sao_luu_light_v2_tay` | Trước khi duỗi thẳng tay |
| `pipeline/ue_final/sao_luu_light_v3_dam` | Trước khi tăng lực đòn 4 |
| `pipeline/ue_final/sao_luu_truoc_lua_kieu7` | Trước khi đưa lửa kiểu 7 vào game |
| `Luu_tu_nhap/sao_luu_tai_lieu_20261225` | `docs/` và `knowledge-base/` trước lần viết này |

## Giấy phép

| Nguồn | Chỗ | Giấy phép |
|---|---|---|
| Universal Animation Library 2, Quaternius | `anims/mocap/user_anim_light/` | CC0 1.0 |
| Free VFX image sequences & flipbooks, Unity Labs Paris | `vfx/nguon/lua_cc0/`, nguồn trong `NGUON.txt` | CC0 |
| Clip mẫu của chủ dự án (`mau.mp4` trong mockup) | mockup | Chỉ để so, **không phát hành** |
| Tiếng `SFX_FX_*`, ảnh nhiễu | tự sinh bằng mã | |

## Việc còn dở

1. Đã xong: đòn 4 mức Mạnh và nhịp đã chốt.
2. Đã xong: lửa kiểu 7, kiếm nung, aura.
3. Bài `anim`: `chem_manh` từng báo xong=0, khoa=1. Ba lượt chạy ngày 25-12-2026 sau khi có lửa kiểu 7 đều xong=1, khoa=0; nguyên nhân cũ chưa tìm ra.
4. Đo GPU, 20 đòn liên tiếp, ngắt đòn giữa chừng, thử ở P06 và P14 **(chưa kiểm)**.
5. `AS_Light3`: `hair_lock_l` xoay tới 222,9°, chưa rõ nguyên nhân.
6. Nghe duyệt 8 tiếng mới.
7. Đã xong: `HUONG_DAN_CHOI.txt` ghi đúng chuỗi 4 đòn, phím lướt và Caps Lock.

