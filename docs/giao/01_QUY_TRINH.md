# Quy trình chạy lại

Chạy trong Git Bash, đứng ở gốc repo.
```bash
BL="/c/Program Files/Blender Foundation/Blender 5.2/blender.exe"
VPY=anims/riu/tmp/xuong/venv/Scripts/python.exe     # python có opencv, onnxruntime, Pillow
```
**Mức kiểm chứng (25-12-2026):** hai bước của mục C, dựng combo và mô phỏng vải, đã diễn tập ở thư mục trống từ bản lưu, kết quả trùng bản gốc (lệch 0,0 cm). Các bước còn lại của C và toàn bộ D đã chạy thật cho bản 16. Mục A, B, E đã chạy được lúc làm, chưa chạy lại khi viết tài liệu.

## A. Cây giáo
| # | Bước | Lệnh | Ra |
|---|---|---|---|
| 1 | Hình dáng | sửa `models/giao/script/giao_shape.py` | hàm bề mặt chung cho low và high |
| 2 | Hoa văn | `python models/giao/script/giao_01_hoavan.py tmp` | `anims/giao/tmp/orn_*.npz` |
| 3 | Low, LOD, UV | `giao_02_low.py`, chạy trong Blender, scene tên `GIAO` | `models/giao/blender/Giao_Low.blend` |
| 4 | High | `"$BL" -b models/giao/blender/Giao_Low.blend -P models/giao/script/giao_03_high.py -- tmp` | `anims/giao/tmp/Giao_High.blend`, 6,2 triệu đỉnh |
| 5 | Bake | `"$BL" -b --factory-startup -P models/giao/script/giao_04_bake.py -- tmp <cụm A..G> <tên>` | `anims/giao/tmp/bake_*.npz` |
| 6 | Mask, mesh map | `python models/giao/script/giao_09_mask.py tmp` | `models/giao/painter/mask`, `mesh` |
| 7 | Painter | mục B | `Giao.spp`, `models/giao/textures` |
| 8 | Kéo dài 285 cm, xuất FBX | `"$BL" -b -P models/giao/script/giao_11_dai.py` | `models/giao/blender/Giao_285.blend`, `models/giao/fbx` |
| 9 | Kiểm, chụp | `giao_07_kiem.py`, `giao_08_render.py -- <tex\|high\|wire\|clay> <góc,...>` | số đo, ảnh |

Bake chỉ chạy **một tiến trình**. Chạy song song làm hết RAM, VRAM và chậm hơn.

## B. Tô màu trong Painter
```bash
powershell -File models/giao/script/mo_painter_giao.ps1 -Mo      # cửa sổ riêng, cổng 60055; bỏ -Mo nếu tạo mới
"$DVK_SP_MCP/.venv/Scripts/python.exe" -B models/giao/script/giao_10_painter.py tao map lop luu
"$DVK_SP_MCP/.venv/Scripts/python.exe" -B models/giao/script/giao_10_painter.py xuat:anims/giao/tmp/xuat_sp
```
`tao` từ chối nếu đã có `Giao.spp`. Bảng 21 lớp, màu, kim loại, nhám là biến `LOP`. Xuất ra thư mục thử, so rồi mới chép vào `models/giao/textures`. Đừng chạm chuột vào Painter lúc `lop` đang chạy.

## C. Combo 4 đòn
Dòng dữ liệu:
```
Videos\spear slash new.mp4 → anims/giao/tmp/slash/f/*.jpg
  → h1_nhan.py <phần> <tổng>     khớp 2D (RTMPose)
  → h2_3d.py → h3_chot.py        ghép 3 góc máy thành khung 3D
  → h5_giao.py                   hướng cán
  → h6_dl.py                     dl.npz: dáng để dựng
  → h7_dung.py (+ m4_dung, h7_bang, h7_chan)   thân, tay, giáo → anims/giao/tmp/h7/Danh.blend
  → t1_vai.py                    váy, khăn, xích → Danh_tp.blend
  → h8_render.py → h9_video.py   ảnh, video
  → h4_trang.py → m3_trang.py    trang index
```
Các script `h1` tới `h6` và `h4_trang` chạy **trong `anims/giao/tmp/slash`**; `m3_trang` chạy **trong `anims/giao/tmp/moi`**.

### Vòng sửa động tác
```bash
bash anims/giao/tmp/h7/dung.sh                                   # dựng, khoảng 20 giây
bash anims/giao/tmp/h7/v5.sh 167,168,169,170,175,181,184,187     # dựng, so clip 3 góc, đo chân, đứng im, va chạm
```
`v5.sh` ra `anims/giao/tmp/h7/kiem2/q1.jpg` (cạnh clip), `c4.jpg` (cận, ẩn váy), `do.txt`. **Mở ảnh ra xem**, đừng chỉ đọc số.

### Khi động tác đã ổn
```bash
"$BL" -b --factory-startup anims/giao/tmp/h7/Danh.blend --python-exit-code 1 -P anims/giao/script/t1_vai.py -- anims/giao/tmp/h7/Danh_tp.blend   # khoảng 2 phút rưỡi
bash anims/giao/tmp/h7/do3.sh Danh_tp                            # đo vải
bash anims/giao/tmp/h7/rc2.sh anims/giao/tmp/h7/Danh_tp.blend anims/giao/tmp/h7/r      # ảnh có váy
bash anims/giao/tmp/h7/rc2.sh anims/giao/tmp/h7/Danh_tp.blend anims/giao/tmp/h7/r0 1   # ảnh không váy
$VPY anims/giao/script/h9_video.py                          # ảnh có váy cho trang, video
$VPY anims/giao/script/h9_khongvay.py                       # ảnh không váy cho trang
(cd anims/giao/tmp/slash && $VPY ../../script/h4_trang.py)
(cd anims/giao/tmp/moi && $VPY ../../script/m3_trang.py)
(cd anims/giao/tmp/slash && python st2.py)                       # tiến trình trên trang; sửa chữ trong st2.py trước
(cd anims/giao/tmp/moi && node thu3.js; node thu4.js)            # thử trang
cp anims/giao/tmp/h7/Danh_tp.blend anims/giao/blender/Danh_giao_thu<số kế>.blend
```
Bản 16 thì `thu3.js` ra 36 dòng DAT, `thu4.js` ra `true` hai lần. Bỏ quên `h9_khongvay.py` thì nút tắt váy trên trang hiện động tác cũ.

### Chỉnh ở đâu
Thời gian `t` là số khung clip (78–210, 30 khung/giây). Khung Blender của `Chuoi` là `(t − 78) × 2`.
| Muốn đổi | Biến trong `h7_bang.py` |
|---|---|
| Độ cao hông lúc giáng | `GH` |
| Độ rộng chân | `CHR`. **Để nhỏ**; nới tay là gốc của dáng bành ở bản 15 |
| Nhịp thời gian đòn 3, đoạn giữ thế | `H3`, `HT` |
| Mũi giáo cắm đất | `CAM`, `CAMz`, `CAMh` |
| Lưng cuộn, mềm | `CUON`, `GIUD`, `lung_mem` |
| Nhịp phụ sau cú dừng, vai | `NHIP`, `nhip_than`, `vai_` |
| Hướng người theo mũi giáo | `HUW`, `HUL` |
| Mốc tay, hướng giáo | `MOC_TAY`, `GZ`, `GIU`, `GG4`, `LT`, `RT` |
| Duỗi tay, xòe tay, mở ngón | `DUOI`, `XOE`, `MON` |
| Chạm đất, nhảy | `CD`, `BAY`, `LE` |
| Chiều lăn quanh cán | hàm `lan_` trong `h7_dung.py` |

Thử nhanh dáng tay mà không đụng bản chính: `anims/giao/tmp/h7/thu.sh <tên> "<mã ghi đè>"`. Nó dùng `dung_thu.py`, `bang_thu.py`: chép lại từ bản chính trước khi dùng.

## D. Đưa vào Unreal
```bash
"$BL" -b --factory-startup anims/giao/blender/Danh_giao_thu17.blend --python-exit-code 1 -P pipeline/ue_giao/u1_xuat.py -- Danh
# DiChay: DiChay_giao_thu2.blend; Ne: Ne_giao_thu2.blend; Nghi: Nghi_giao_thu1.blend

export MSYS_NO_PATHCONV=1
"/c/App design/unreal engine/UE_5.9/Engine/Binaries/Win64/UnrealEditor-Cmd.exe" game/DaoVongKiem/DaoVongKiem.uproject \
  -ExecutePythonScript="pipeline/ue_giao/u2_nhap.py" -unattended -nosplash -nosound -RenderOffscreen -stdout > Luu_tu_nhap/giao_ue/nhap_ue.log 2>&1
cat Luu_tu_nhap/giao_ue/nhap.log                                   # phải có XONG, không có LECH, LOI
bash pipeline/ue_giao/dich.sh                            # chỉ khi sửa C++
bash pipeline/ue_giao/thu.sh ten1 90 &                   # phòng thử, nhìn ngang
bash pipeline/ue_giao/thu.sh ten2 0 /Game/DVK/V2/Maps/LV_DaoVongKiem_V2 & wait     # trên đảo
```
- Đóng cửa sổ game trước khi nhập hoặc biên dịch.
- `u1_xuat.py` không lưu `.blend`. Clip đứng tại chỗ; quãng đi ghi ở `anims/giao/fbx/<nhóm>.json`; giáo nằm trong xương `Sword_R`.
- Mốc nối đòn, đỉnh đòn, tốc độ đi chạy: cuối `u2_nhap.py`. Đổi độ dài clip thì sửa các số này.
- Mặc định game cầm kiếm; bộ giáo bật bằng `-DVKGiao` (`Choi_Giao.bat` đã có sẵn).

## E. Đi, chạy, né, nghỉ
| Bộ | Đọc clip | Dựng | Render, video | Đo |
|---|---|---|---|---|
| Đi, chạy | `d1_nhan` → `d2_ghep` → `d3_do` → `l1_dang` | `l2_dung` | `l3_render`, `l4_video` | `anims/giao/tmp/dichay/va.py`, `kin.py` |
| Né | `n1_nhan` | `n2_dung` (`anims/giao/tmp/ne.sh`) | `n3_render`, `n4_video` | `anims/giao/tmp/nekt.sh`, `anims/giao/tmp/nex.sh` |
| Nghỉ | `r0_nhan` | `r1_nghi` (`anims/giao/tmp/nghi/dung.sh`) | `r2_render`, `r3_video` | `anims/giao/tmp/nghi/do.sh` |

## F. Khi `anims/giao/tmp/` đã bị dọn
```bash
mkdir -p tmp && cp -rn anims/giao/du-lieu/* anims/giao/tmp/
```
Đủ để chạy `dung.sh` và `t1_vai.py`. Không lưu trong đó:
- **Bake và lưới high** (`anims/giao/tmp/bake_*.npz`, `Giao_High.blend`): phải làm lại từ A2.
- Khung hình của các clip khác ngoài combo: tách lại từ video mẫu.
- Bộ ảnh render: chạy lại `rc2.sh`.
- Python có opencv nằm ở dự án rìu; mất thì cài `rtmlib onnxruntime opencv-python numpy scipy pillow`.

Script tự tìm gốc repo, dời thư mục không phải sửa gì.
**Sửa tệp trong `anims/giao/tmp/` thì chép lại vào `anims/giao/du-lieu/`.**
