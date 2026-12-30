# Quy trình chạy

## Máy cần có

| Thứ | Bản, chỗ đặt hiện tại |
|---|---|
| Unreal Engine 5.9 | biến `DVK_UE`, mặc định `C:\Program Files\Epic Games\UE_5.9` |
| Visual Studio, bộ công cụ C++ cho UE | để biên dịch |
| Blender 5.2 | biến `DVK_BLENDER`, mặc định `C:\Program Files\Blender Foundation\Blender 5.2\blender.exe` |
| Substance Painter 9.1.1 | chỉ khi sửa texture nhân vật, kiếm |
| Git Bash | các script `.sh` |
| Python 3.12 | `pip install -r docs/requirements.txt` |

**Đường dẫn.** Script tự tìm gốc repo nhờ tệp `.dvk_root`, nên đặt thư mục ở đâu cũng được. Chỗ cài phần mềm khai trong `moi_truong_rieng.sh` và `moi_truong_rieng.bat`; xem [CAI_DAT.md](CAI_DAT.md).

**Thư mục tạm cũ đã xóa ngày 24-12-2026**; phần cần giữ nằm ở `Luu_tu_nhap/`. Hai script liên quan:

| Script | Cách xử lý |
|---|---|
| `pipeline/ue_final/chay.bat` | Tự chuyển sang `python` nếu không thấy venv cũ; hoặc `set DVK_PY=<đường dẫn python>` |
| `pipeline/dong_goi/game.sh` | Chép bản game ra `Luu_tu_nhap/chay_thu/` để thử; xóa được sau khi thử. Đổi chỗ bằng `export DVK_SACH=<thư mục trống>` |

Trong Git Bash luôn chạy trước: `export MSYS_NO_PATHCONV=1`. Thiếu dòng này, đường dẫn `/Game/...` bị đổi thành `C:/Program Files/Git/Game/...`.

## Khóa UE

Mọi việc mở UE phải xếp hàng, vì hai tiến trình cùng ghi `Content` sẽ hỏng tài nguyên.

```bash
bash pipeline/ue_final/khoa.sh xem          # ai đang giữ, ai đang chờ
bash pipeline/ue_final/khoa.sh lay <ten>    # xin khóa, chờ tối đa 540 giây
bash pipeline/ue_final/khoa.sh nha <ten>    # trả khóa
```

Các script chính tự lấy và trả khóa. Nếu bị ngắt giữa chừng, khóa còn sót: kiểm không có tiến trình UE nào đang chạy, rồi xóa tệp trong `pipeline/ue_final/khoa/`.

## 1. Sửa C++

```bash
bash pipeline/ue_final/bien_dich.sh
```

Phải thấy `Result: Succeeded`. Log đầy đủ: `pipeline/ue_final/ket_qua/build.log`. Lệnh này dựng DLL cho editor. Bản game được biên dịch riêng khi đóng gói.

Biên dịch lại editor **trước khi** đóng gói. Bước cook dùng DLL editor, và script sẽ in `CANH BAO: nguon moi hon DLL editor` nếu quên.

## 2. Nhập tài nguyên và dựng map

`models/`, `anims/`, `audio/` là nguồn, `Content/DVK/V2` là kết quả. Tệp không đổi thì script giữ nguyên, đổi thì nhập đè cùng tên.

| Bước | Việc | Cần trước |
|---|---|---|
| `kiem_truoc.py` | Kiểm nguồn, không cần UE; phải ra 0 LOI | |
| `b1_texture` | Texture | |
| `b2_vat_lieu`, `b2_troi` | Vật liệu; vòm trời từ `anh_sang.json` | b1 |
| `b3_luoi` | Lưới tĩnh, va chạm, LOD, Nanite | b2 |
| `b4_nhan_vat` | Nhân vật, clip, montage, `DA_KnightSetup` | b2, b3 |
| `a13_toc` | Tóc có xương `SK_Hair` | b4 |
| `b5_canh` | Dựng lại map V2 | b2, b3 |
| `b6_kiem_sau` | Đối chiếu, chỉ đọc | tất cả |
| `b7_am_thanh` | Âm thanh | |
| `b8_heavy_fx`, `b9_net_chem` | Vật liệu và tiếng của hiệu ứng chém | |
| `b9_dash` | 8 clip lướt né từ `anims/kiem/fbx/Dash` | b4 |

Chạy một bước, hoặc nhiều bước nối nhau:

```bash
bash pipeline/ue_final/ue_canh.sh py b4_nhan_vat
bash pipeline/ue_final/re_map.sh b3_luoi b5_canh b6_kiem_sau
```

Kết quả ở `pipeline/ue_final/ket_qua/`: `<bước>.log`, `<bước>.json`, và `<bước>.OK` khi không lỗi.

**Đừng đặt tay thứ gì vào `LV_DaoVongKiem_V2`.** `b5_canh` xóa sạch rồi đặt lại từ `models/moi-truong/bo-tri/placements_*.json`, `heightfield.json` và `route.csv`.

Chỗ chỉnh hay dùng:

| Muốn đổi | Sửa | Chạy lại |
|---|---|---|
| Ánh sáng, sương, trời, phơi sáng | `pipeline/ue_final/anh_sang.json` | `b2_troi`, `b5_canh` |
| Tốc độ đi, chạy; clip nào cho đòn nào | `pipeline/ue_final/cau_hinh.json` | `b4_nhan_vat` |
| Vị trí gươm giáo | `models/moi-truong/script/a19_place.py`, xuất ra `models/moi-truong/bo-tri/placements_weapons.json` | `b5_canh` |
| Chuỗi 4 đòn hay 5 đòn | `python pipeline/ue_final/doi_chuoi.py light` hoặc `cu` | `b4_nhan_vat` |
| Khoảng LOD, Nanite | `cau_hinh.json` | `b3_luoi` |

## 3. Thử tự động

Trong editor, chạy ẩn, không chiếm màn hình:

```bash
RX=1920 RY=1080 bash pipeline/ue_final/ue_canh.sh game route kit/reports/<thẻ>/<lần> 600
RX=1920 RY=1080 bash pipeline/ue_final/ue_canh.sh game doan  kit/reports/<thẻ>/<lần> 200 -DVKFrom=1 -DVKTo=10
```

Tham số: chế độ, thư mục kết quả, số giây tối đa, rồi các cờ thêm. Kết quả ở `dvktest.txt`. Danh sách chế độ: [01_KIEN_TRUC.md](01_KIEN_TRUC.md).

Quay phim trong game: `pipeline/ue_final/quay_phim.sh`. Quay đòn đánh: `quay_fx.sh`. Đo và quay lướt né: `quay_dash.sh`.

`ue_canh.sh` có ba kiểu: `py <bước>` chạy script trong editor, `game <chế độ>` chạy máy thử, `chup <kế hoạch.json>` chụp ảnh theo kế hoạch. Nó dừng nếu thấy cửa sổ game của dự án đang mở hoặc RAM trống dưới 5 GB.

**Chạy biến thể mà không đụng bản chính:** `DVK_TEP_PJ` (tệp `.uproject`), `DVK_NHAN_VAT` (thư mục nhân vật), `DVK_ANIM_INFO` (tệp `anim_info.json`), `DVK_PJ` (thư mục dự án cho `quay_fx.sh`). Mẫu: `Luu_tu_nhap/luc_hang.sh`.

Dựng lại chuỗi đòn, lướt né và mockup: [06_HIEU_UNG_VA_COMBO.md](06_HIEU_UNG_VA_COMBO.md).

## 4. Đóng gói

```bash
touch pipeline/dong_goi/DUOC_COOK                 # chốt an toàn, thiếu là script từ chối
bash pipeline/dong_goi/dong_goi.sh Development    # hoặc Shipping
rm pipeline/dong_goi/DUOC_COOK
```

Kết quả: `Build/<mã bản>/Windows/`, kèm `build_manifest.json` và `log/`. Mã bản mới nhất nằm ở `Build/MOI_NHAT.txt`. Mỗi lượt gần đây mất khoảng 2 đến 4 phút.

| Biến | Tác dụng |
|---|---|
| `COOK_SACH=1` | Cook lại từ đầu; dùng khi nghi bản cook tăng dần bị sai |
| `LUOT=1` / `LUOT=2` | Chỉ biên dịch / chỉ cook và đóng gói |
| `KHO=1` | Chạy khô, không ghi gì |

Nén để gửi: nén cả `Windows/` cùng `pipeline/dong_goi/HUONG_DAN_CHOI.txt`, bỏ các tệp `Manifest_*` và thư mục `Saved/`. Sau đó giải nén ra chỗ khác và mở thử. Bản zip hiện tại được nén bằng lệnh viết tay, chưa có script riêng.

**Development hay Shipping:** Development có log, phím thử, máy thử tự động và mở một cổng cho công cụ Trace của UE. Shipping không có các thứ đó và không mở cổng nào khi kiểm. Gửi người khác thì dùng Shipping.

## 5. Thử và đo bản đóng gói

Các script này cần **bản Development**. `MOI_NHAT.txt` đang trỏ vào bản Shipping, nên phải chỉ rõ `ID`:

```bash
export ID=dvk_20261225_1548_deve
bash pipeline/dong_goi/chay_thu.sh      kit/reports/A23/02      # mở hai lần, kiểm log
bash pipeline/dong_goi/do_ba_diem.sh    kit/reports/A24/02      # tốc độ ở P06, P14, P18
bash pipeline/dong_goi/do_rung.sh       kit/reports/A24/02      # đi bộ P01 đến P10
bash pipeline/dong_goi/thu_tuy_chinh.sh kit/reports/A23/02/tuy_chinh   # tốc độ chuột, đảo camera
bash pipeline/dong_goi/hoi_quy.sh       kit/reports/A25/02      # hồi quy
```

- Chỉ tin số đo khi card đồ họa rảnh và không có game hay editor nào khác đang mở. Script tự chờ GPU rảnh.
- `game.sh` tự thêm `-DVKNoAuto`. Muốn thử `AutoFit` thì đặt `AUTO=" "`.
- `tat_ca.sh` chạy cả chuỗi, từ đóng gói tới hồi quy.
- Các lượt thử chạy ẩn, độ phân giải đặt bằng `RX`, `RY`. Chúng không thay được việc nhìn game trên màn hình thật.

**Thử bản Shipping bằng cửa sổ thật:** `pipeline/dong_goi/cua_so_lua.ps1 <exe> <giây chờ> <thư mục ảnh>`. Script tự bấm Caps Lock và chém, nên đừng dùng máy lúc nó chạy.

## 6. Báo cáo và trạng thái thẻ

- Mỗi lần thử ghi vào `kit/reports/<thẻ>/<lần mới>/report.md`, theo `kit/templates/report.md`.
- Trạng thái 26 thẻ ở `kit/state/status.json`. Sao lưu trước khi sửa. Chỉ ghi PASS khi có bằng chứng.
- Tra mã nhanh: `Xem_Graph.bat` cập nhật và mở đồ thị mã. Dòng lệnh: `%USERPROFILE%\.local\bin\graphify.exe outline <tệp>`; công cụ có thể chưa nằm trong PATH.
- Bảng tiến trình cho chủ dự án: sửa `pipeline/progress/tracks.json`, mở bằng `Xem_Tien_Trinh.bat`.
