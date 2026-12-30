# Quy trình chạy lại

Mọi lệnh chạy trong Git Bash, đứng ở gốc repo. `BL` là:
```bash
BL="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"
# mỗi lần gọi: "$BL" -b --factory-startup --disable-autoexec [tệp.blend] --python-exit-code 1 -P <script> -- <tham số>
```
Mức kiểm chứng của từng lệnh: khi viết tài liệu này chỉ chạy lại **các phép đo của bản 7** và **bước sinh mã** (`tao.py`, `va.py`, `nang.py`: ra tệp trùng từng byte). Các lệnh khác chép từ mã và nhật ký, đã chạy được lúc làm, chưa chạy lại.

## A. Cây rìu
| # | Bước | Lệnh | Ra |
|---|---|---|---|
| 1 | Hình dáng | sửa `models/riu/script/riu_shape.py` | hàm bề mặt dùng chung cho low và high |
| 2 | Hoa văn | `python models/riu/script/riu_01_hoavan.py tmp [blade wing dia hub spear steel]` | `anims/riu/tmp/orn_*.npz` |
| 3 | Low, LOD, UV | `riu_02_low.py`, chạy bên trong Blender (nền hoặc qua MCP) | `models/riu/blender/Riu_Low.blend` |
| 4 | High | `riu_03_high.py -- tmp` | `anims/riu/tmp/Riu_High.blend`, 7,49 triệu đỉnh |
| 5 | Bake | `riu_04_bake.py -- tmp <nhóm,nhóm> <tên> [normal]` | `anims/riu/tmp/bake_<tên>.npz` |
| 6 | Mask, mesh map | `python models/riu/script/riu_05_mask.py tmp` | `models/riu/painter/mask`, `mesh` |
| 7 | FBX | `riu_06_export.py`, chạy trong Blender đang mở `Riu_Low.blend` | `models/riu/fbx` |
| 8 | Painter | xem dưới | `Riu.spp`, `models/riu/textures` |
| 9 | Ảnh kiểm | `riu_08_render.py -- <tex\|high\|wire\|clay\|both> <full,head,mid,...> <tiền tố>` | `anims/riu/tmp/<tiền tố>_*.png` |

- Nhóm bake: `lathe, spear, gem, lip, blade, wing, dia, hub, keys`. Chia nhóm cho các lượt chạy.
- **Chờ bake xong hẳn rồi mới chạy bước 6.** Từng xuất nhầm texture từ bake dở.
- Phép kiểm UV, viền, hướng normal, FBX: `models/riu/script/Kiem/` (`uvcheck.py`, `overlay.py`, `dxck.py`, `fbxck.py`), bản lưu của các script cùng tên trong `anims/riu/tmp/`.

Painter 9.1.1 phải mở bằng cờ `--enable-remote-scripting`:
```bash
SP_MCP_TIMEOUT=60 "$DVK_SP_MCP/.venv/Scripts/python.exe" -B models/riu/script/riu_07_painter.py tao lop map xuat
```
`tao` từ chối nếu đã có `Riu.spp`. `lop` bỏ qua lớp có sẵn. Bảng 25 lớp màu là biến `LOP` trong script. Script mượn `sp91.py`, `sp91_layers.py` của dự án kiếm.

## B. Sét khi rìu đứng yên
```bash
"$BL" -b --factory-startup -P models/riu/script/riu_09_aura.py -- nen
"$BL" -b --factory-startup -P models/riu/script/riu_09_aura.py -- lan 0 132
python models/riu/script/riu_10_ghep.py lan
```
Khung ra ở `anims/riu/tmp/aura/ral_*.png`. Chia `lan a b` cho vài tiến trình thì nhanh hơn.

## C. Đòn vung
Dòng dữ liệu:
```
Videos\axe.mp4 → anims/riu/tmp/xuong_b/f/*.jpg → sua.py (29 dáng đặt tay)
  → nang.py sinh giai3d.py → x3d.npz        xương 3D
  → tao.py + va.py sinh anims/riu/script/combo_07_vong.py
  → Combo.blend + riu.npz                    thân, rìu
  → noi.py                                   nới tay nắm
  → combo_10_vai.py                          vải
  → combo_08_fx.py, combo_09_ghep.py         hiệu ứng, ghép
  → phim.py                                  video
```
| Muốn đổi | Sửa ở | Rồi chạy |
|---|---|---|
| Dáng, độ cao, hướng cán, độ dạng chân | `anims/riu/tmp/vong/nang.py` | `python anims/riu/tmp/vong/nang.py`, `(cd anims/riu/tmp/xuong_b && python giai3d.py)`, `bash anims/riu/tmp/vong/kt.sh 0,18,21,24,40` |
| Nhịp, hướng lưỡi, cách nắm, khuỷu | `anims/riu/tmp/vong/tao.py`, `va.py` | `bash anims/riu/tmp/vong/kt.sh 0,18,21,24,40` |
| Vải | `anims/riu/script/combo_10_vai.py` | `bash anims/riu/tmp/vong/vai.sh` |
| Sét, vệt chém, máy quay | `anims/riu/script/combo_08_fx.py` | `bash anims/riu/tmp/vong/ve_het.sh`, `python anims/riu/tmp/vong/phim.py` |

- **Không sửa thẳng** `combo_07_vong.py` và `giai3d.py`: đó là tệp sinh ra.
- `kt.sh` (khoảng 70 giây) dựng thân, đo đủ bộ, ra `anims/riu/tmp/vong/so.jpg` và `ct.jpg`. Kết quả **chưa có vải**.
- `vai.sh` (khoảng 35 giây) luôn bắt đầu từ `anims/riu/tmp/vong/Combo_v6.blend`. Đổi thân thì chép thân mới thành bản riêng và sửa dòng đầu của `vai.sh`.
- `ve_het.sh` khoảng 4 phút, in `XONG`. `phim.py` ghi tên cố định `_v7`: **đổi số bản trước khi chạy** để khỏi đè.

Nhịp: một vòng 50 khung ở 30 khung/giây. Trong Blender, vòng chuẩn là khung 50–99. Ảnh render tên `74 + nhịp`.

### Đo một cảnh có sẵn
```bash
for x in xuyen cheo cotay xuyenvai; do "$BL" -b --factory-startup --disable-autoexec anims/riu/blender/Combo_v7.blend -P anims/riu/tmp/vong/$x.py 2>&1 | grep "^CK" & done; wait
```
Chỉ đọc, không ghi vào cảnh. **Đừng thêm `noi.py`**: nó lưu đè tệp đang mở.

### Khi `anims/riu/tmp/` đã bị dọn
```bash
mkdir -p tmp && cp -rn anims/riu/du-lieu/* anims/riu/tmp/ && cp -n anims/riu/blender/Combo_v6.blend anims/riu/tmp/vong/
```
Đã diễn tập 25-12-2026 ở thư mục trống: bước `nang.py`, `giai3d.py` cho xương 3D trùng hoàn toàn bản gốc. Chưa diễn tập các bước Blender sau đó; script Blender ghi cứng đường dẫn ``.

Môi trường Python của phần nhận dáng (`anims/riu/tmp/xuong/venv`) không được lưu; cài lại `rtmlib onnxruntime opencv-python numpy pillow`. `dung.sh` (gọi từ `kt.sh`) dùng venv này để ghép ảnh so sánh.

## D. Việc chưa có quy trình
Xuất FBX animation và nhập Unreal. Đề xuất ở [03_TRANG_THAI.md](03_TRANG_THAI.md).
