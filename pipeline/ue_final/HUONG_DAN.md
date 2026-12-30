> Tài liệu tổng: `docs/README.md`. Phần "Trạng thái" dưới đây viết ngày 23-12-2026, đã cũ; `GameDefaultMap` nay là map V2.

# Nhập bộ hoàn thiện vào UE 5.9

Tất cả tài nguyên mới vào `/Game/DVK/V2`. Không xóa, không ghi đè tài nguyên mock. Danh sách mock nào được thay bằng gì: `ket_qua/thay_the.json`.

## Trạng thái ngày 23-12-2026, 23 giờ

- b1 đến b6 đã chạy thật, 0 lỗi: 71 texture, 54 lưới, 27.796 vật. Bản vá C++ đã áp và biên dịch.
- Map V2 đi hết tuyến hai chiều, kẹt 0, rơi 0 (lượt thử nhanh 6 lần).
- Ánh sáng nằm trong `anh_sang.json`. Sửa xong chạy `b2_troi` rồi `b5_canh`.
- Lịch sử: b1 từng chạy nhầm lúc 20:40, trước khi được phép; 71 texture từ lượt đó được giữ lại và b6 đã kiểm đúng.
- Chưa thử: route tốc độ thật trên map V2, tường biển, giới hạn phơi sáng mới cho P06.

## Chạy khi editor khác đang mở

`chay.bat` dừng nếu thấy UnrealEditor. Dùng `ue_canh.sh` (Git Bash): chờ khóa `khoa/BUILD` và `khoa/a03`, tạo `khoa/canh`, dừng nếu RAM trống dưới 5 GB, ghi mức tải GPU trước khi chạy.

| Lệnh | Việc |
|---|---|
| `bash ue_canh.sh py b5_canh` | chạy một nhóm |
| `bash ue_canh.sh game route kit/reports/A21/01/route 600` | bài thử của DVKTestDriver; thêm `-DVKFast` để đi nhanh 6 lần |
| `python ke_hoach.py the`, rồi `bash ue_canh.sh chup pipeline/ue_final/ket_qua/kh_the.json` | chụp ảnh chốt thẻ |
| `python doc_csv.py <csv>` | đọc thời gian từng nhóm GPU |

Đặt `RX=1920 RY=1080` để đổi độ phân giải. Chỉ tin số khung hình khi GPU rảnh trước lượt chạy.

## Thứ tự chạy

Chạy trong cmd, tại `pipeline/ue_final`.

1. `python kiem_truoc.py`. Phải ra 0 LOI. Không cần UE; Python phải có Pillow. `chay.bat` mặc định dùng venv trong thư mục tạm, nếu thư mục đó đã bị dọn thì `set DVK_PY=<python có Pillow>`.
2. Đóng mọi cửa sổ Unreal Editor.
3. `python cpp\ap_dung_cpp.py` (thử khô, xem `ket_qua/cpp.diff`), rồi thêm `--ghi`. Hoàn tác: `--hoan-tac`.
4. `..\ue_build.bat`. Đã biên dịch được ngày 23-12-2026.
5. `set DVK_CHO_PHEP_UE=1`
6. Nên thử hẹp trước, theo đúng thứ tự: `chay.bat b1`, `chay.bat b2`, rồi `set DVK_CHI=SM_Tree_A,SM_Rock_A,SM_IslandTerrain_04` và `chay.bat b3`. Lần thử này luôn kết thúc bằng HONG vì chưa nhập đủ; đọc `ket_qua/b3_luoi.log`. Xong thì `set DVK_CHI=`.
7. `chay.bat`. Chạy kiểm trước rồi b1 đến b6, dừng ở nhóm đầu tiên có lỗi.
8. Mở map `/Game/DVK/V2/Maps/LV_DaoVongKiem_V2` và kiểm theo danh sách bên dưới.

| Nhóm | Việc | Cần trước |
|---|---|---|
| b1_texture | texture, sRGB, kiểu nén | không |
| b2_vat_lieu | 9 vật liệu gốc, biển, mây, các MI | b1 |
| b2_troi | vòm trời M_Troi, MI_Troi từ `anh_sang.json` | b1 |
| b3_luoi | lưới tĩnh, UCX, LOD, Nanite, slot | b2 |
| b4_nhan_vat | SK, clip, montage, notify, DA_KnightSetup, tốc độ | b2, b3, bản vá C++ |
| b5_canh | map V2 từ placements và `anh_sang.json` | b2, b2_troi, b3 |
| b6_kiem_sau | đối chiếu lại toàn bộ, chỉ đọc | b1 đến b5 |

Mỗi nhóm ghi `ket_qua/<nhóm>.log`, `.json` và `<nhóm>.OK` khi không lỗi. Log đầy đủ của UE: `<nhóm>_ue.log`.

Chạy lại: tệp nguồn không đổi thì giữ nguyên, đổi thì nhập đè cùng tên. b5 luôn xóa actor trong map V2 rồi đặt lại, nên đừng đặt tay gì vào map đó. Biến môi trường: xem đầu `chay.bat`.

## Đổi bộ nhân vật và clip

`cau_hinh.json`, mục `nhan_vat`: `thu_muc` (SK và Anim/) và `anim_info` phải cùng một bộ. Hiện trỏ vào `models/nhan-vat/fbx/V3`.

Tốc độ game nằm ở `toc_do_cm_s` (180 và 320). Play rate = tốc độ game / `toc_do_cm_s` của clip.

## Thời gian đo được

b1 77 giây, b3 đầy đủ 219 giây, b5 20 đến 60 giây, b6 26 đến 60 giây, tính cả mở và tắt UE (riêng b3 chỉ tính phần nhập).

Tự chọn, chưa có số trong READY: khoảng LOD của vũ khí, kiếm, tóc; khoảng tắt gió ở xa; độ xuyên sáng của vải; màu rêu trên vũ khí; Subsurface Profile để mặc định.

Chưa có trong lần nhập này: phụ kiện vẫn là bản mock; AS_IdleToWalk và AS_WalkToIdle được nhập nhưng game chưa phát; `GameDefaultMap` vẫn là map mock.

## Kiểm sau khi nhập

Chung: `ket_qua/b6_kiem_sau.json` không có lỗi. Log game có dòng `Bo nhan vat: /Game/DVK/V2/... di 180 chay 320`. Thêm `-DVKMock` vào dòng lệnh để so với mock.

| Phiếu | Kiểm |
|---|---|
| A03 | Chạy `chay.bat b1` hai lần: lần hai `moi=0`, số texture không tăng. Normal nổi đúng chiều dưới nắng xiên, không lõm. ORM tắt sRGB. |
| A04 | Đi hết P01 đến P18, không kẹt, không rơi, không nhảy. Đi 180, chạy 320. Đi bộ có dừng ngắm 3 đến 5 phút. |
| A12 | 7 slot đúng vật liệu. Vải không phản xạ như kim loại. Tai, mũi xuyên sáng nhẹ, da không bệt sáp. Lông mi thấy được cả hai mặt. |
| A13 | Tóc bám đầu khi quay, đi, chạy. Không lộ da đầu, không viền sáng. Xem đủ LOD0, 1, 2. |
| A14 | W đi đúng hướng sau khi xoay camera 90 độ. Nhả Shift về đi bộ. Camera co ở gốc cây rồi về êm. Chân không trượt ở 180 và 320. Chém lúc đứng, đi, chạy; đỉnh chém khớp notify. Kiếm nằm trong tay suốt clip. |
| A16 | P01 trên mặt nước. Chân chạm đất ở cả 18 điểm, không lún, không hở. Lớp đất chuyển mềm, vũng nước nằm chỗ trũng. Đi sát mép 9 mảnh địa hình, không có khe. |
| A17 | Từ P10 nhận ra cổng và tháp gãy. Không khe xuyên trời. Ra vào cổng và quay lại từ P18 không vướng. Rêu dày ở chân và hốc. SM_TowerBroken ở vị trí mới, va chạm khớp hình. |
| A18 | Từ camera chơi thấy đường. Không cây lơ lửng, rễ không lộ đáy. Lá và cỏ không mỏng dần ở xa, LOD không nhảy lộ ở 18, 28, 45, 70, 110 m. Gió không tách lá khỏi cành. Ghi FPS. |
| A19 | Có 40 đến 70 vũ khí, chân cắm vào đất. Vùng trống 12 m còn. Vải bay về +Y, không rách lớp. Phân biệt được với kiếm đang cầm. |

Translation Retargeting: mở `SK_NuHiepSi_Skeleton`, bật Show Retargeting Options, xem root, pelvis, Sword_R, chain_back_l_01, chain_back_r_01 đều là Animation.
