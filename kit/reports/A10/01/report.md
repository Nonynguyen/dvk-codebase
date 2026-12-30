# A10 / 01 / bản v3, đợt 3: chuỗi AS_Combo1..5 / 2026-12-23

- Trạng thái: 5 clip ở `anims/kiem/fbx/goc/dot3/`. Combo1, 4 là bản 1; Combo2, 3, 5 là bản 2 (bản 1 lưu ở `dot3_ban1/`). Chưa đo trong UE nên **chưa đề nghị PASS**.
- Dựng: `a10_combo.py`; cảnh `Knight_Anim_v3_dot3.blend`; số đo `so_do_v3_dot3.json`, `so_do_noi_combo.json`; ảnh `v3_Combo2.png`, `v3_Combo3.png`, `v3_Combo5_xoay.png`, `v3_IdleToPlant_sua2.png`.
- Chỉ đo bằng bộ đo của A10 (`a10_check.py`). Chưa chạy bộ kiểm độc lập cho đợt này.

| Đòn | Nguồn | Lưỡi nhanh nhất | khung_noi | Dài | Tiến | Trượt chân lớn nhất trong clip |
|---|---|---|---|---|---|---|
| 1 | light slash | 12 (0,40 s) | 15 | 42 | 0 cm | 0,01 cm/khung |
| 2 | Thrust Slash, chỉ nhát đâm | 7 (0,23 s) | 15 | 37 | 117,5 | 0,04 |
| 3 | Stable Sword Outward Slash | 10 (0,33 s) | 14 | 36 | 50 | 0,31 |
| 4 | Sword And Shield Slash (thư mục slash), nhát thứ hai | 8 (0,27 s) | 13 | 34 | 78 | 0,33 |
| 5 | Sword And Shield Attack, xoay 22 độ cho đi thẳng | 12 (0,40 s) | 26 | 38 | 220 | 0,72 |

Khung 0 của đòn N+1 trùng tư thế đòn N ở khung_noi. Kiếm không cắt thân ở cả 5 clip; Combo2 khung 6 lưỡi chạm áo choàng (đo trên vải tạm, trước khi A09 dựng lại).

Chỗ nối, mô phỏng trong Blender (trượt chân lớn nhất, cm/khung):

| Trộn | 1-2 | 2-3 | 3-4 | 4-5 |
|---|---|---|---|---|
| 0,1 s | 1,0 | 3,2 | 4,3 | 17,1 |
| 0,067 s | 0,1 | 1,0 | 2,7 | 4,1 |
| 0,033 s | 0,0 | 0,2 | 2,0 | 1,9 |

Còn lỗi: trộn 0,1 s chưa đạt mức trượt 1 cm/khung ở chỗ nối 2-3, 3-4, 4-5. Combo5 ở nửa khung 7,5 và 10,5 đế giày thấp hơn sàn 1,1 và 1,3 cm (thuộc phần đã duyệt, chưa sửa).

Đợt 2, Sửa 2: AS_IdleToPlant và AS_PlantToIdle dựng lại thành một chuyển động liền; mũi chạm đất khung 17, rời đất khung 13. Bàn tay lún vào chuôi tối đa 3,3 mm. Bản cũ ở `dot2_truoc_sua2/`.

---

# A10 / 01 / bản v3, đợt 2 / 2026-12-23

- Trạng thái: 6 clip ở `anims/kiem/fbx/goc/dot2/`, dùng kèm `dot1/` (Sửa 1). Chưa thử trong UE nên **chưa đề nghị PASS**.
- Cảnh `anims/kiem/blender/Knight_Anim_v3.blend`. Bằng chứng: `so_do_v3_dot2.json`, `../qa_v3_tu_chay/dot2_sua1/report.md`, `v3_SlashMove.mp4`, `v3_SlashHeavy.mp4`, `v3_Jump.mp4`, `v3_IdlePlant.mp4`, `v3_IdleToPlant.mp4`, `v3_PlantToIdle.mp4`.

| Clip | Dài | Mốc | Mũi kiếm thấp nhất | Trượt chân lớn nhất |
|---|---|---|---|---|
| AS_SlashMove | 37 khung | lưỡi nhanh nhất khung 14 (0,467 s) | 6,6 cm | 0,00 cm/khung |
| AS_SlashHeavy | 71 khung | rời đất 19,5; đỉnh 28; chạm đất 37,5; nhanh nhất 39 | 10,9 cm | 0,39 (bộ kiểm, khung 15) |
| AS_Jump | 52 khung | rời đất 15; đỉnh 22; chạm đất 32,8 | 23,1 cm | 0,02 |
| AS_IdlePlant | 210 khung, lặp | | chống sàn | 0,00 |
| AS_IdleToPlant, AS_PlantToIdle | 30 khung | | chống sàn | 0,53 |

Mọi khung nối khớp AS_Idle, AS_Walk, AS_IdlePlant. Kiếm không cắt người, váy, khăn, tóc, sàn. Tay lún vào kiếm tối đa 2,9 mm. Xoắn bắp tay tối đa 62,5 độ, cẳng tay so với bắp tay 64 độ.

## Sửa 1 (sau kiểm thử độc lập, bản cũ ở `anims/kiem/fbx/goc/dot2_truoc_sua1/`)

| Phép đo của bộ kiểm | Trước | Sau |
|---|---|---|
| AS_SlashHeavy, chân cách sàn ngoài đoạn bay | 3,75 cm (khung 63) | 0,74 cm |
| AS_SlashHeavy, trượt chân trái | 0,65 cm/khung | 0,39 |
| AS_SlashHeavy, trôi chân trái / phải | 2,65 / 2,29 cm | 1,67 / 0,81 |
| AS_Jump, chân cách sàn ngoài đoạn bay | 2,37 cm (khung 45) | 0,17 cm |

Cách sửa: chân trái đặt xong chân phải mới nhấc. SlashHeavy: trái 53 đến 62, phải 62,5 đến 69,5. Jump: trái 1 đến 6,5, phải 7 đến 12,5; lúc đứng dậy trái 38 đến 44,5, phải 45 đến 51. Thân, tay và kiếm lệch bản cũ tối đa 0,1 cm (SlashHeavy) và 0,6 cm (Jump). Bốn clip kia giữ nguyên từng byte.

## Nối AS_SlashMove từ Walk và Run (mô phỏng trong Blender, 7 pha Walk, 6 pha Run)

| Cách phát | Từ 180 | Từ 320 |
|---|---|---|
| Tách lớp từ spine_01, chân vẫn đi hoặc chạy | trượt tối đa 0,6 cm/khung | 1,0 cm/khung |
| Toàn thân, hãm trong 0,1 s | tới 33 cm/khung | tới 50 cm/khung |

Phải phát tách lớp khi đang di chuyển. Clip khóa chân tại chỗ nên phát toàn thân lúc đang đi hay chạy sẽ trượt rõ.

## Bấm chém khi đang AS_IdlePlant

Chọn phát thẳng AS_Slash, blend 0,15 s: nhát chém đến sau 0,467 s, đi qua AS_PlantToIdle là 1,467 s. Cái giá: trong lúc blend tay lún vào kiếm tới 15 mm và chân phải lướt sát sàn khi bước 42 cm.

## Năm mục Lỗi của bộ kiểm ở đợt 2

| Mục | Lý do |
|---|---|
| AS_Jump, hướng tay phải 47 độ | cố ý: tay giữ kiếm, không đánh tự do |
| AS_Jump, chân trái vươn 32,5 so với 13,9 | cố ý: hai đầu về thế AS_Idle; giữa clip chân lệch nguồn 2 đến 4 độ |
| AS_SlashMove, hướng chân 50 độ và biên độ chân 3,91 lần | cố ý: chân khóa ở thế bước của AS_Walk khung 0 theo yêu cầu |
| AS_SlashMove, hướng tay phải 31 độ | cố ý: lấy đà thấp như AS_Slash |

Số hướng tay phải AS_Slash từng ra 47 rồi 36 độ trên cùng một tệp là do bộ kiểm đổi phiên bản giữa hai lượt (thêm phép tự căn thời gian), không phải do số clip chạy chung. Số hiện hành là 36,3 độ (`../qa_v3_dot2/report.md`).

## Còn yếu

- AS_SlashHeavy: bắp tay trái quay 50 độ/khung ở khung 14; cẳng tay phải xoắn 88 độ so với tư thế nghỉ ở khung 9 (Cảnh báo).
- AS_SlashMove: cẳng tay phải xoắn 98 độ so với tư thế nghỉ ở khung 7 (mức Lỗi 100).
- AS_Jump: đầu nảy 1,15 cm khi chạm đất.
- Váy và khăn chỉ là tạm, track rig thay.

---

# A10 / 01 / bản v3, đợt 1 / 2026-12-23

- Trạng thái: 6 clip đợt 1 ở `anims/kiem/fbx/goc/dot1/`. Chưa thử trong UE nên **chưa đề nghị PASS**.
- Nguồn: clip chủ dự án cung cấp (tên tệp ở khóa `nguon` trong `anim_info.json`); không phát hành riêng tệp gốc. AS_IdleToWalk là đoạn nối tự dựng.
- Dựng lại: `anims/kiem/script/a10_v3.py`, `a10_export.py`, `a10_info.py`; cảnh `anims/kiem/blender/Knight_Anim_v3_dot1.blend`.
- Bằng chứng: `so_do_v3_dot1.json`, `truot_play_rate_v3.json`, `../qa_v3_tu_chay/report.md`, `v3_Idle.mp4`, `v3_Walk.mp4`, `v3_Run.mp4`, `v3_IdleToWalk.mp4`, `v3_WalkToIdle.mp4`, `v3_Slash.mp4`, `v3_Slash_luoi_Thu_v2.png`.

## Tốc độ

| Clip | Tốc độ gốc | Tốc độ trong game | Play rate | Bước/phút | Trượt chân lớn nhất ở play rate đó |
|---|---|---|---|---|---|
| AS_Walk | 161,8 cm/s | 180 | 1,1125 | 143 | 0,10 cm/khung |
| AS_Run | 254,7 cm/s | 320 | 1,2564 | 188 | 0,16 cm/khung |

## Sửa 1 (sau kiểm thử độc lập)

| Lỗi | Trước | Sau | Cách sửa |
|---|---|---|---|
| AS_Slash, mũi kiếm bật ngược | đổi hướng 162 độ trong 1 khung (31 sang 20 cm/khung) | lúc quay đầu chậm nhất 14 cm/khung; lớn nhất 86 độ/khung ở khung 26 | theo nguồn tới khung 25 mới trộn về, clip dài 44 khung thay vì 40 |
| AS_Slash, cẳng tay lúc rời nguồn | 1,4 lên 28,3 độ/khung (số của bộ kiểm) | cẳng tay từ khung 21 trở đi tối đa 15 độ/khung | như trên |
| AS_Slash, cẳng tay khung 1 đến 2 | 36 độ/khung | 23 độ/khung (nguồn nhanh nhất 21); khung 6 lên 30 | trải đều đoạn lấy đà |
| Ngón trỏ phải, cả 6 clip | đốt giữa cách cán 1,9 cm | ôm sát cán; tay lún vào kiếm tối đa 1,7 mm (trước 4,5) | bảng góc ngón trỏ riêng |
| AS_WalkToIdle, mũi giày phải | lướt 2,3 cm/khung, tổng 4,2 cm | 0,25 cm/khung, tổng 0,9 cm | nhấc mũi thêm 1,4 cm từ khung 1 |

Đổi lại: cẳng tay phải AS_Slash xoắn so với tư thế nghỉ tăng từ 90 lên 99 độ ở khung 7 (Cảnh báo, mức Lỗi là 100). AS_Idle, AS_Walk, AS_Run, AS_IdleToWalk chỉ đổi ngón trỏ, các xương khác lệch 0,00 cm so với lần giao trước.

## Sáu mục Lỗi còn lại của bộ kiểm

| Mục | Số đo | Lý do |
|---|---|---|
| AS_Slash, hướng chân 21,5 độ | trung vị giữa clip 1,6 đến 10 độ | cố ý: hai đầu clip phải về AS_Idle, nguồn đứng thế rộng |
| AS_Slash, biên độ chân phải 2,35 lần | như trên | cố ý, cùng lý do |
| AS_Slash, hướng tay phải 47 độ | xem ghi chú dưới bảng | cố ý: lấy đà thấp để kiếm 156 cm không cắt người |
| AS_Slash, hướng tay trái 30 độ | theo ánh xạ thời gian đã dựng: trung vị 7 độ | bộ kiểm giả định nguồn chạy đều, nhưng đoạn về của clip được kéo dài |
| AS_Run, hướng tay phải 36 độ | mũi kiếm cách sàn 56 cm | cố ý: tay giữ kiếm thay vì đánh tự do |
| AS_WalkToIdle, hông xoay 2,3 so với 8,8 độ | khung 4 đến 13 lệch nguồn dưới 1 độ | cố ý: hai đầu phải khớp AS_Walk và AS_Idle |

Tay phải AS_Slash lúc chém (khung 12 đến 20): số "8 đến 18 độ" tôi ghi trước đây sai. Bộ kiểm độc lập đo bắp tay lệch 16 đến 38 độ, cẳng tay 3 đến 14 độ. Đo theo đúng khung nguồn đã dùng thì bắp tay 4 đến 15 độ, cẳng tay 10 đến 19 độ. Hai cách khác nhau vì bộ kiểm giả định nguồn chạy đều (khung nguồn = 20 + 1,975 x khung), nên ở khung 14 nó so với khung nguồn 47,7 trong khi clip dùng khung 49,0; tay lúc đó quay rất nhanh.

## Còn thiếu hoặc còn yếu

- Chưa chạy trong UE. Dải play rate tự nhiên trong `anim_info.json` là ước lượng.
- AS_Run: hông nhấp nhô ít hơn nguồn khoảng một phần ba (6,0 so với 8,8 % chiều cao hông), vì chân đi giày cao gót phải co thêm.
- AS_Slash: mũi kiếm có tốc độ ngay khung đầu, cần blend vào 0,08 s.
- Váy và khăn trong clip chỉ là tạm, track rig thay.
- AS_Idle: nhịp thở nguồn gần như không thấy ở 3,5 m nên biên độ ngực và vai nhân 2.

## Lỗi của tôi ở bản v2

Tôi từng báo khung nối AS_Slash đã khớp trong khi đầu lệch 17,1 độ. Bản v3 đo lại trên FBX nhập lại: mọi khung nối đợt 1 lệch dưới 0,002 độ và 0,001 cm.

---

# Bản v2 (CMU), đã thay, giữ để tra cứu

# A10 / 01 / 2026-12-23

- Trạng thái: 7 clip đã giao. Chưa thử trong UE nên **chưa đề nghị PASS**. Thực hiện: agent track Chuyển động (Claude Code).
- Đầu vào: bản sao `models/nhan-vat/blender/Knight_mock.blend` (SK_NuHiepSi v3, 74 xương), mocap CMU dạng BVH. Công cụ: Blender 5.2 chạy nền, Python 3.12, ffmpeg.
- Đã lưu: `anims/kiem/fbx/goc/AS_*.fbx`, `anim_info.json`, `READY.txt`; nguồn `anims/kiem/blender/Knight_Anim.blend` và `anims/kiem/script/a10_*.py`; điều khoản `anims/mocap/LICENSE_NOTES.md`.
- Quay lại bản trước: clip cũ vẫn nguyên ở `models/ban-tho/xuat/Character/`.
- Đã kiểm: mọi khung, trên FBX nhập lại vào cảnh trống. Chưa kiểm: UE, va chạm giữa vải và thân, độ giật khi nhìn trong game.

## Clip

| Clip | Dài | Khung lưỡi nhanh nhất | Dùng khi |
|---|---|---|---|
| AS_Idle | 7,0 s, lặp | | đứng |
| AS_Walk | 0,867 s, lặp | | 180 cm/s |
| AS_Run | 0,667 s, lặp | | 420 cm/s |
| AS_IdleToWalk, AS_WalkToIdle | 0,6 s | | bắt đầu đi, dừng lại |
| AS_Slash | 1,5 s | 22 (0,733 s) | chém khi đứng Idle |
| AS_SlashMove | 1,067 s | 15 (0,5 s) | chém khi đang đi hoặc chạy |

## Phép thử

| Phép thử | Mong đợi | Thực tế và đơn vị | Đạt hay lỗi | Đường dẫn bằng chứng |
|---|---|---|---|---|
| Chân trượt trong từng clip | dưới 0,5 cm/khung | Idle 0,00; Walk 0,28; Run 0,44; Slash 0,35; SlashMove 0,13; hai clip nối 0,25 và 0,25 | Đạt | `so_do_moi.json` |
| Tay lún vào kiếm | càng nhỏ càng tốt | Idle 1,2 mm; các clip khác tối đa 4,5 mm (Slash cũ 25,8 mm) | Đạt | `so_do_moi.json`, `so_do_cu.json`, `doi_cho_nam_can_canh.png` |
| Kiếm cắt thân, váy, khăn, tay, tóc | 0 | 0 ở mọi khung của 7 clip | Đạt | `so_do_moi.json` |
| Cây xương, root, scale | đúng 74 xương, root yên | đúng, dịch 0 cm | Đạt | `so_do_moi.json` |
| SlashMove bắt đầu và kết thúc ở Walk khung 0 | trùng, cả Sword_R | lệch dưới 0,0001 cm | Đạt | `so_do_moi.json` |
| Walk → SlashMove → Walk, Run → SlashMove → WalkToIdle | kiếm không nhảy, không cắt | 0 va chạm, tay lún tối đa 4,5 mm | Đạt | `noi_SlashMove.mp4`, `so_do_noi_SlashMove.json` |
| Chân lúc trộn vào SlashMove | dưới 0,5 cm/khung | xem bảng dưới | **Lỗi** | `tron_vao_SlashMove.png`, `so_do_noi_SlashMove.json` |
| Nhập và phát trong UE | đúng | chưa chạy | Chưa thử | |

Phép nối là mô phỏng trong Blender: trộn từng xương trong 0,1 s, tốc độ nhân vật về 0 trong 0,1 s.

| Bấm chém lúc | Chân trượt tối đa (cm/khung) | Đế giày lún tối đa (cm) |
|---|---|---|
| Chạy, khung 0 | 9,9 | 3,0 |
| Chạy, khung 5 | 35,8 | 11,7 |
| Chạy, khung 10 | 49,5 | 10,6 |
| Chạy, khung 15 | 27,1 | 2,0 |
| Đi, khung 0 | 4,9 | 0,8 |
| Đi, khung 6 | 15,2 | 2,5 |
| Đi, khung 13 | 29,9 | 9,2 |
| Đi, khung 19 | 29,0 | 2,8 |

## Vấn đề còn lại

1. **Chân trượt lúc vào SlashMove.** Clip luôn bắt đầu với chân trái trước. Tái hiện: bấm chém ở hầu hết pha bước; nhẹ nhất ở Walk khung 0, nặng nhất khi chân phải ở trước (Walk khung 13, Run khung 5 đến 10). Kéo dài khoảng 3 khung. Ảnh hưởng A15. Cách gỡ: làm thêm bản chân phải trước, bắt đầu từ Walk khung 13, rồi chọn bản theo pha bước; cách này giảm chứ không hết trượt ở các pha giữa bước. Chưa làm vì ngoài yêu cầu.
2. **Sau SlashMove khi đã thả phím đi** phải phát AS_WalkToIdle. Trộn thẳng về AS_Idle thì kiếm nhảy. AS_WalkToIdle cần nhân vật tiến 31,3 cm theo đường cong trong `anim_info.json`; nếu đứng yên thì chân trái trượt tới 5,4 cm/khung.
3. **Ngón tay lúc đổi chỗ nắm** (Slash và hai clip nối) xoay tới 67°/khung.
4. **Cẳng tay phải khi chém** xoắn tới 92° (Slash) và 88° (SlashMove), cổ tay gập tới 59° và 62°. Cần xương twist của A09.
5. **Độ giật cao hơn clip cũ:** hông khi đi (đỉnh 225 so với 108 m/s³), cổ tay phải ở AS_Slash (5143 so với 3793 m/s³).
6. **Dữ liệu CMU** lấy từ bản sao GitHub, điều khoản lấy từ bản lưu Wayback vì trang gốc không vào được.

## Bước kế

- Khi A09 chốt `SK_NuHiepSi.fbx`: chạy lại `a10_clips.py`, `a10_export.py`, `a10_reimport.py`, `a10_check.py` trên rig mới rồi xuất lại cả 7 clip. 6 clip đầu đã chạy thử được trên bản sao rig 142 xương; AS_SlashMove chưa thử.
- A14, A15: đặt Translation Retargeting của `Sword_R` là Animation, chọn AS_Slash hoặc AS_SlashMove theo trạng thái đứng hay đi.
