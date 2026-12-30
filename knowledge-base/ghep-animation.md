---
name: ghep-animation
description: Dùng khi biến clip Mixamo hoặc CMU thành clip chạy trong game trên bộ xương riêng; từ khóa retarget Blender, GLB, lướt né 8 hướng, dash, foot lock, foot sliding, play rate, in-place, root motion, combo, montage, blend, input buffer, weapon grip, cloth secondary motion, AnimInstance C++, kiểm thử animation.
tools: Blender 5.2 chạy nền (bpy, mathutils BVHTree, numpy), Python 3.12, Unreal Engine 5.9 C++ (FAnimInstanceProxy, dynamic montage)
---
# Ghép animation: từ clip nguồn tới clip chạy trong game

## Dùng khi nào
Có clip Mixamo (hoặc mocap CMU), có bộ xương riêng khác tỉ lệ và khác tư thế nghỉ, cần đi, chạy, chém, chuỗi đòn, nhảy, chống kiếm.
Hoặc khi clip đã vào game nhưng chân trượt, đòn nối giật, tay xoắn, vải cắt chân.
Chỉ có video, không có clip: xem [anim-tu-video-mau.md](anim-tu-video-mau.md).
Dựng xương và trọng số: xem `rig-va-trong-so.md`. Điều khiển, camera nói chung: `ue-gameplay-cpp.md`.
Đường dẫn tương đối trong tệp này tính từ gốc repo; tên script đứng một mình nằm ở `models/nhan-vat/script/` (a09), `anims/kiem/script/`.

## Tóm tắt
- Retarget trong Blender rồi xuất thẳng lên skeleton của game. UE không cần cấu hình retarget.
- Thân chép phép quay cục bộ; tay chân dựng lại bằng IK theo hướng, vì T-pose của nguồn khác A-pose của đích.
- **Đo** tốc độ clip từ chân trụ, đừng khai. Play rate = tốc độ game / tốc độ clip. Từng khai 420 cm/s cho clip chạy 255: trượt 5,5 cm/khung.
- Mọi clip đứng tại chỗ. Quãng tiến tách ra thành bảng tốc độ theo khung; C++ đẩy capsule theo bảng đó.
- Chuỗi đòn: dựng khung 0 của đòn N+1 **trùng tư thế** đòn N ở khung nối. Khi đó blend rất ngắn (0,033 đến 0,067 s) là đủ và ít trượt nhất.
- Đòn có lực nhờ dồn quãng tiến vào vài khung và khóa thế sau đỉnh, không nhờ tăng tốc cả clip.
- Vải tính sau cùng, trên clip thân đã chốt. Đổi clip hoặc `khung_noi` thì phải tính lại vải của clip đó và clip kế.
- Bộ kiểm phải do bên khác viết, và phải cấy lỗi biết trước vào để thử chính nó.

## Quy trình
Lệnh Blender nền: xem đầu mục Quy trình của `rig-va-trong-so.md`.

### 1. Đọc clip nguồn
`a10_mixamo.py -- <thư mục fbx> <ra.npz>` ghi mỗi clip: tên xương `|B`, khớp lúc nghỉ `|H`, vị trí `|P` (m), phép quay thế giới so với nghỉ `|D`, `|fps`. Mixamo là 65 xương, 60 fps.
Clip Mixamo do chủ dự án cung cấp; đừng phát hành lại tệp gốc. Dữ liệu CMU dùng thương mại được, không bán lại dữ liệu: xem `anims/mocap/LICENSE_NOTES.md`.

### 2. Retarget sang bộ xương riêng (`a10_v3.py`)
`blender -b <blend có Armature> -P a10_v3.py -- <ra.blend> [Walk,Run,Slash,Trans,Move,Plant,Heavy,Jump]`
1. Tỉ lệ = chiều dài chân đích / chân nguồn (mẫu 0,932). Nhân cho mọi vị trí.
2. Thân: `Hips→pelvis, Spine→spine_01, Spine1→spine_02, Spine2→chest, Neck, Head`, chép phép quay **cục bộ** so với cha.
3. Hông: cao = cao cổ chân đích + tỉ lệ × (hông nguồn − cổ chân nguồn). Quên cổ chân đích (12,5 cm do giày) thì hông thấp, gối gập suốt.
4. Tay: lấy hướng bắp tay và cẳng tay của nguồn, giải IK hai đốt. Hướng khuỷu chọn bằng quy hoạch động cả clip (`solve_arm`, `left_track`): phạt xoắn bắp tay quá khoảng 60°, phạt đổi nhanh giữa hai khung.
5. Kéo giãn thời gian bằng hàm mượt (`tmap`, công thức 3): giữ đoạn vung gần tốc độ gốc, rút đoạn lấy đà và đoạn thu.
6. Clip một lượt phải đầu và cuối trùng `AS_Idle` khung 0 ở **mọi** xương.

### 3. Khóa chân
1. Tìm pha trụ: vận tốc bàn chân trong khung hông xấp xỉ tốc độ tiến (lệch < 16%) **và** độ cao gần mức sàn (`zc` 0,014 m khi đi, 0,04 m khi chạy).
2. Trong pha trụ đặt bàn chân đúng vị trí khóa. Ngoài pha trụ, tắt dần phần bù bằng đa thức khớp cả vị trí lẫn vận tốc hai đầu (công thức 1).
3. Bàn chân lăn: nhấc gót thì quay quanh mũi, nhấc mũi thì quay quanh gót (`ankle`).
4. Hạ hông mượt tới khi gối không bao giờ duỗi quá 98,5 đến 99% chiều dài chân (`settle`).
5. Clip đổi thế đứng: **chân này đặt xong chân kia mới nhấc**. Hai bước chồng thời gian làm cả hai chân rời sàn.

### 4. Tốc độ và play rate
- Tốc độ clip = độ dài một chu kỳ / thời gian chu kỳ, sau tỉ lệ. Ghi vào `anim_info.json`: `toc_do_cm_s`, `play_rate_dung`.
- Kiểm trượt ở đúng play rate và cả khung lẻ: `python a10_truot_rate.py <clip.npz> <ra.json> <v_walk> <v_run>`.

| Clip | Clip gốc | Game | Play rate | Nhịp | Trượt lớn nhất (30 fps, mô phỏng) |
|---|---|---|---|---|---|
| Đi | 161,8 cm/s | 180 | 1,1125 | 143 bước/phút | 0,10 cm/khung |
| Chạy | 254,7 cm/s | 320 | 1,2564 | 188 bước/phút | 0,16 cm/khung |

Giữ play rate trong khoảng 0,85 đến 1,3 thì nhịp bước còn tự nhiên (ước lượng, chưa đo bằng người xem). Vượt thì tìm clip khác.

### 5. Clip tại chỗ kèm đường cong tốc độ
- `root` đứng yên. Quãng tiến của hông ghi thành `duong_cong_tien_cm` và `toc_do_capsule_cm_s` theo khung 30 fps.
- Nhấc cao và lệch ngang **vẫn nằm trong** xương pelvis. Đừng cộng thêm ở capsule.
- C++ mỗi Tick: đọc vị trí montage, nội suy bảng, đặt `Velocity`; lúc đó cho ma sát và hãm = 0 (công thức 5). Bảng tính bằng tích phân hình thang thì quãng đường khớp clip.
- Nhảy khi đang chạy: vào clip ở lúc rời đất + 0,04 s, blend 0,10 s, giữ tốc độ ngang tới khi chạm đất, còn giữ phím thì `Montage_Stop(0.3)` để đi tiếp.

### 6. Chuỗi đòn bấm liên tục (`a10_combo.py`)
Ví dụ ở mục này là chuỗi 5 đòn `AS_Combo1..5`, nay là bộ dự phòng. Bộ đang dùng là 4 đòn `AS_Light1..4`: mục 13. Cách nối giống nhau.
1. Chọn nguồn sao cho cuối đòn trước và đầu đòn sau cùng phía thân. Cắt lấy một nhát trong clip dài.
2. **Chọn khung nối**: sau đỉnh 3 đến 8 khung (đòn cuối 14), khi kiếm đã qua người và một chân đang trụ (suy ra từ 5 đòn mẫu). C++ hiện cho nối cả khi bấm muộn hơn khung nối; lúc đó tư thế không còn trùng nên trượt nhiều hơn **(suy ra, chưa đo)**.
3. Dựng đòn N+1 bắt đầu bằng đúng tư thế đòn N ở `khung_noi` (hông, chân, kiếm), rồi trộn dần sang nguồn trong 3 đến 5 khung. Đuôi mỗi clip vẫn thu về Idle khung 0.
4. Mô phỏng chỗ nối trước khi vào UE: `a10_combo_noi.py -- <ra.npz> [ra.blend] --blend=<số khung> --tron_toc_do`.
5. Ghi `anim_info.json`: `khung_noi`, `notify_luoi_nhanh_nhat_s`, `cua_so_chem_khung`, `toc_do_capsule_cm_s`.
6. C++ (công thức 5): bấm trong lúc chém chỉ **bật cờ**; tới `ChainTime` thì phát đòn sau. Cờ là một bit nên bấm dồn không chồng đòn. Sau `ChainTime` + 0,2 s mà đẩy cần, không bấm, thì `Montage_Stop(0.2)` và đi luôn.
7. Mỗi đòn xoay nhân vật về hướng cần đẩy tối đa 900°/s. Watchdog = thời gian clip + 0,75 s để cờ không kẹt.

| Đòn | Đỉnh | Khung nối | Dài | Tiến | Blend sang đòn sau (đang dùng) |
|---|---|---|---|---|---|
| 1 | 12 | 15 | 42 | 0 cm | 0,067 s |
| 2 (đâm) | 7 | 15 | 37 | 117,5 cm | 0,067 s |
| 3 | 10 | 14 | 36 | 50 cm | 0,05 s |
| 4 | 8 | 13 | 34 | 78 cm | 0,033 s |
| 5 | 12 | 26 | 38 | 220,3 cm | 0,2 s (về đòn 1) |

Trượt chân lớn nhất (cm/khung) theo blend, mô phỏng trong Blender:

| Blend | 1→2 | 2→3 | 3→4 | 4→5 |
|---|---|---|---|---|
| 0,1 s | 1,0 | 3,2 | 4,3 | 17,1 |
| 0,067 s | 0,1 | 1,0 | 2,7 | 4,1 |
| 0,033 s | 0,0 | 0,2 | 2,0 | 1,9 |

Blend quá ngắn thì thân đổi hướng gắt ở khung đầu. Giá trị đang chạy nằm ở `pipeline/ue_final/cau_hinh.json`, khóa `anim.blend_noi`; nó **đè** `blend_noi_s` (0,1) trong `anim_info.json`.

### 7. Làm đòn có lực
Ví dụ cú đâm, bản đầu bị chê yếu. Bản hai chỉ dựng lại khung 0 đến 15:
- Thu người khung 0 đến 4, lao ở khung 3 đến 9 (78 cm), khóa thế khung 9 đến 11.
- Capsule đỉnh 218 → 516 cm/s, bước 43 → 89 cm, tay duỗi 96%.
- Đỉnh tốc độ mũi kiếm phải đúng lúc **đâm tới**, không phải lúc xoay kiếm vào thế. Đặt notify theo đỉnh này.
- Phần game thêm ở đỉnh đòn: FOV `75 − 5·Kick²` về trong 0,3 s, và rung tay cầm, theo trường `Power` của động tác.

### 8. Tay cầm kiếm và chống kiếm (`a10_hand.py`)
- `Sword_R` có key vị trí nên kiếm trượt được trong lòng tay. UE phải để retargeting mode Animation.
- Đo biên dạng chuôi (bán kính theo chiều dài). Lòng bàn tay bám biên dạng; ngón khép dần tới khi **lưới tay thật** chạm chuôi. Ngón trỏ cần góc riêng: khe hở 2,1 → 0,1 cm, tay lún 4,5 → 1,7 mm.
- Cạnh chém xoay theo hướng chạy thật của giữa lưỡi (`auto_edge`).
- Chống kiếm: tay trượt lên chuôi **trước hoặc cùng nhịp** mũi kiếm chạm đất. Tay trượt sau khi mũi đã chạm thì nhìn khựng. Clip rút kiếm là bản đảo.
- Bấm chém lúc đang chống: phát thẳng đòn, blend 0,15 s. Tay lún khoảng 16 mm chưa tới một khung, không thấy ở cự ly chơi. Đi qua clip rút kiếm mất 1,467 s mới tới đỉnh chém, quá chậm.

### 9. Chuyển động phụ cho váy, khăn, xích, tóc
`python a09_clips.py <thư mục clip có anim_info.json> <ra> [--so 3] [--ram 5] [--chi AS_A,AS_B] [--them <ra đợt trước>] [--tat AS_Combo4=9]`. Chạy đủ khi cuối log in `HET_BO ... hong: []`.
1. Tính xương xoắn, nửa góc trước.
2. Mỗi khớp vải là một hạt lò xo kéo về **dáng rủ theo trọng lực**, không về dáng nghỉ của xương. Gió = tốc độ game × play rate.
3. Va chạm với lưới chân, giày, thân đã skin, đẩy theo hướng **ra ngoài** quanh hông.
4. Lọc Gauss theo thời gian, rải phần đẩy sang khung kề, rồi gỡ từng cặp mặt còn cắt nhau (`uncross`).
5. Clip lặp: chạy nhiều vòng tới khi sai khác < 4 mm rồi khép kín.
6. Clip nối: `--dem 12` chạy trước 12 khung cuối của clip trước để vải có đà; phần lệch tắt dần trong 9 đến 12 khung.
7. Xích giới hạn góc quanh phương rủ (24 đến 35°), xích lưng không rời lưng quá 22 mm. Lọn tóc tránh cổ áo bằng trường độ lún và quy hoạch động.

Kết quả: cặp mặt vải cắt giày 79/28/17/14 → 0; giật chỗ nối 2→3: 41 → 11, 4→5: 96 → 32 cm/khung².

Cách làm lại từ đầu cho đòn mạnh, giữ cả váy thành một tấm và cho bay kiểu dải lụa: [vai-mo-phong-tren-xuong.md](vai-mo-phong-tren-xuong.md).

### 10. Chữa váy cắt đùi khi quỳ
Mô phỏng không chữa được, vì cạp váy bám pelvis còn đùi gập lên trước. Cách làm: tối ưu trực tiếp key của xương váy.
1. Đo: `blender -b Knight_Rig.blend -P a09_vay_do.py -- do <ra.json> <clip>`. Đỉnh da vốn được váy che lúc nghỉ, nay nhìn thấy từ ≥ 3/24 hướng thì tính là hở.
2. Tìm dáng: `a09_vay_sua.py -- toi <clip.pkl> <khoa.pkl> <bước> <f0> <f1>`. Mỗi khung khóa chạy CMA-ES 42 biến (hướng 3 đốt trên của 7 chuỗi). Hàm phạt: hở, cắt giày, giãn, chìm sàn, lệch mô phỏng, nhảy so với khóa trước.
3. Ghép: `a09_vay_sua.py -- ghep <clip.pkl> <khoa.pkl> <ra.pkl> [ra.fbx]`. Nối Catmull-Rom, chỉ lọc quanh khung còn giật, giữ nguyên 2 khung đầu và 2 khung cuối.
4. Kiểm trên FBX nhập lại: `a09_vay_kiem.py`. Xương ngoài váy phải lệch 0.

| | Đỉnh hở lớn nhất | Hở trung bình | Tổng cặp cắt giày | Xoay xương lớn nhất | Giật |
|---|---|---|---|---|---|
| Chém mạnh | 58 → 34 | 27,5 → 13,6 | 264 → 81 | 150 → 44°/khung | 19,0 → 7,6 |
| Nhảy | 38 → 26 | 21,8 → 12,8 | 0 → 0 | 177 → 44°/khung | 17,5 → 7,9 cm/khung² |

Chỉ giảm khoảng một nửa, không hết. Hai clip này **chưa nhập UE**: nằm ở `anims/kiem/fbx/vay_cho_nhap/`.

### 11. Đồ thị anim C++ (`DVKAnimInstance.h/.cpp`)
`Locomotion → Slot DefaultSlot → FloorLift → Output`, dựng trong `FAnimInstanceProxy`, không có AnimBP.
- **Pha bước chung**: Walk và Run dùng một biến `Phase` 0 đến 1. Hai clip phải cùng quy ước: pha 0 chân trái chạm, 0,5 chân phải chạm. Vòng/giây = tốc độ thật / quãng một vòng (công thức 4), nên đúng ở mọi tốc độ.
- **Phủ thân trên**: chém khi đang đi thì trộn từ `spine_01` trong **không gian lưới**, trọng số 1/3, 2/3, 1 qua ba đốt. Góc vặn lớn nhất ở một đốt 46 đến 60° → 27 đến 29°.
- **FloorLift**: mọi clip có mũi chân thấp nhất 1,9 cm. Lúc trộn mà thấp hơn thì nâng root phần thiếu (công thức 6). Chìm khi nhảy 9,33 → 0,04 cm trên 12 cú. Đổi lại hông đổi độ cao nhanh hơn, 5,6 → 9 đến 10,6 cm/khung.
- `bHoldIdle`: động tác toàn thân đã trộn vào xong (0,2 s) thì lớp dưới về Idle khung 0, để lúc ra không lòi dáng chạy.
- Tiếng bước đếm theo `Phase`, sớm 0,06 vòng vì đo thấy tiếng ra sau gót 47 đến 59 ms.

### 12. Kiểm và giao
1. Xuất (`a10_export.py`), nhập lại (`a10_reimport.py`), đo (`a10_check.py`), ghi thông tin (`a10_info.py`, `a10_combo_info.py`).
2. Bộ kiểm độc lập: `python a10_qa_chay.py --clip <thư mục> --ra <thư mục> [--moc <ketqua.json cũ>] [--tu_kiem]`. Mất 1 đến 2,5 phút. Mã thoát 0 sạch, 2 có Lỗi, 1 bộ đo hỏng.
3. Đo trong UE: `kit/reports/A10/02/script/nhay.py` bơm phím và ghi mọi khung; `truot_ue.py`, `nhay_tinh.py` tính.
4. Ghi `READY.txt` **sau cùng**, kèm sha256. Thay bản thì xóa READY trước.

### 13. Chuỗi 4 đòn từ GLB (`a10_glb_light.py`, `a10_light.py`)
Nguồn: `anims/mocap/user_anim_light/Sword_-_light_combo.glb` (Universal Animation Library 2, Quaternius, CC0). Một clip dài, cắt thành bốn.

| Đòn | Nội dung | Dài (khung) | Khung nối | Khung lưỡi nhanh nhất | Tiến |
|---|---|---|---|---|---|
| `AS_Light1` | chéo phải sang trái | 36 | 13 | 8 | 12 cm |
| `AS_Light2` | ngang trái sang phải | 38 | 15 | 11 | 17 cm |
| `AS_Light3` | xoay một vòng rồi hất lên | 52 | 18 | 15 | 60 cm |
| `AS_Light4` | lao tới đâm | 46 | 24 | 14 | 65,7 cm |

Dây chuyền, đúng thứ tự:
1. `bash pipeline/light_dung.sh 0`: dựng `anims/kiem/blender/Knight_Light.blend`. Bỏ số 0 thì kèm ảnh kiểm.
2. `bash pipeline/light_xuat.sh AS_Light4`: xuất thân, ghi `anim_info.json`, tính vải. Đòn nào đổi tư thế ở khung nối thì tính lại vải cho **nó và đòn kế**.
3. Chép FBX từ `anims/kiem/fbx/V4_light/Anim` sang `anims/kiem/fbx/V3`.
4. **Chép mục của clip đó** từ `V4_light/than/anim_info.json` sang `V3/anim_info.json`. Quên bước này thì clip mới chạy với bảng tốc độ cũ.
5. `bash pipeline/ue_final/ue_canh.sh py b4_nhan_vat`, rồi đo quãng tiến trong game.

Mẫu làm đủ bước 3 và 4: đoạn Python trong `Luu_tu_nhap/luc_hang.sh`.
Đổi bộ: `python pipeline/ue_final/doi_chuoi.py cu` (hoặc `light`), rồi chạy `b4_nhan_vat`. Cả hai bộ clip đều nằm sẵn trong dự án.

### 14. Duỗi thẳng tay
Mắt thấy khuỷu cong dù tay đã vươn "gần hết". Quan hệ vươn và góc khuỷu:

| Vươn so với chiều dài tay | 88% | 97% | 99,8% trở lên |
|---|---|---|---|
| Khuỷu còn cong | khoảng 57° | khoảng 28° | trông thẳng |

- IK thường chặn ở 98,5% để tránh khóa khớp. Đoạn cần thẳng thì nâng trần lên 99,85% trong một cửa sổ, trộn vào và ra (`thang`, `duoi_thang`, `gop` trong `a10_light.py`).
- Đích IK là **chuôi kiếm**, không phải cổ tay. Cộng thêm 4 cm chỉ lên 91%; cộng 20 cm mới khóa thẳng.
- Giữ nguyên hướng tay và hướng kiếm của nguồn, chỉ kéo dài tầm với.
- Cửa sổ thẳng phải đi qua khung nối: đòn sau mở đầu bằng cửa sổ (−2, −1, ...) vì khung 0 của nó là tư thế khung nối của đòn trước.
- Đọc dòng `DUOI TAY %` trong log dựng, đừng tin ảnh nhỏ.

### 15. Cú lao có lực bằng thân, không chỉ bằng tay
Hàm `lao(n)` trong `a10_light.py`, cộng lên clip nguồn: vặn vai lấy đà −13°, dồn hông 16 cm, hạ hông, cúi 18°, vọt quá một chút ở khung 16 rồi yên.
- Độ dời hông phải nhân với trọng số trộn về Idle (`wo(i)`), nếu không khung cuối lệch Idle 15,7 cm.
- Bốn hệ số (dồn hông, hạ hông, cúi, vặn) ở bảng `LUC`, chọn bằng biến môi trường `DVK_LUC`: `vua` 1/1/1/1, `manh` 1,5/1,7/1,35/1,5, `rat_manh` 2/2,4/1,7/1,9.
- **Quãng tiến, điểm đặt chân và dồn hông phải tăng cùng một hệ số.** Từng để quãng tiến cố định 65,7 cm, hai mức mạnh sai theo.
- Nhịp và độ khựng phía C++: [net-chem-va-mockup](../vfx/chung/knowledge-base/net-chem-va-mockup.md).

### 16. Lướt né 8 hướng (`a10_dash.py`, `DVKDash.cpp`)
1. Dựng 8 clip `AS_Dash_{F,FR,R,BR,B,BL,L,FL}`, 26 khung, trong **không gian thế giới**, rồi lưu tại chỗ. Khung đầu và cuối trùng `AS_Idle` khung 0.
2. Quãng: trước 320, chéo trước 310, ngang 290, lùi và chéo lùi 270 cm. Script sinh luôn bảng tốc độ capsule `DVKDashTable.inl`; đừng sửa tay.
3. Lượng tử hướng đẩy thành 8 hướng **so với camera**. Phần lẻ, tối đa 22,5°, bù bằng xoay người.
4. Phím chỉ ghi giờ bấm; Tick mới xử lý. Nhờ vậy bấm hướng và lướt cùng khung vẫn đúng hướng.
5. Mốc trong clip: chạm đất 0,32 s; lướt tiếp hoặc chém nối từ 0,43 s; đẩy cần đi luôn từ 0,50 s; nhớ phím 0,30 s.
6. Cảm giác tốc độ: FOV 75 → 81 rồi về, camera được trễ xa hơn (40 → 100 cm).
7. Dựng: `bash pipeline/dash_dung.sh <thư mục tạm>`; nhập: `ue_canh.sh py b9_dash`; thử và quay: `pipeline/ue_final/quay_dash.sh`.

Đo trong game (`kit/reports/DASH/v2/test_log.txt`): đủ 8 hướng, đi 272 đến 322 cm, sai hướng 0,0°, mũi chân thấp nhất 1,9 cm; lướt liền hai cái, lướt nối chém, chém nối lướt đều đúng số lần và không kẹt khóa.

**Ép tay kiếm sát người** (`a10_tay_kiem.py`, `TuckSwordArm` trong `DVKAnimInstance.cpp`): ba phép quay cho vai, khuỷu, cổ tay tính tại `AS_Idle` khung 0, nhân lên mọi dáng. Lệch Idle dưới 8° thì chỉnh đủ, trên 40° thì không chỉnh, nên đòn chém không bị ảnh hưởng. Đổi trục quaternion Blender sang UE: `(x, y, z, w)` thành `(-x, y, -z, w)`.

## Công thức dùng lại

**1. Khóa chân, tắt dần phần bù** (`anims/kiem/script/a10_v3.py`; `a..b` là pha trụ, `M` số mẫu một vòng, `F` đường cổ chân)
```python
tg = np.stack([np.full(M, xx), yy + vT * q, np.full(M, AZ)], 1); off = tg - F; oa, ob = off[a].copy(), off[b].copy(); ma, mb = (off[a + 4] - off[a]) / 4, (off[b] - off[b - 4]) / 4
for i in range(M):
    if a <= i <= b: continue
    L_ = (a - b) % M; u = ((i - b) % M) / L_; off[i] = ob * (1 - ss(u)) + oa * ss(u) + mb * L_ * u * (1 - u)**4 - ma * L_ * (1 - u) * u**4
```

**2. Uốn đường swing khớp vị trí và vận tốc hai đầu** (`anims/kiem/script/a10_gait.py`)
```python
def swing_fix(u, m, a, b, da, db):                                     # duong mocap m(u) uon cho khop vi tri va van toc hai dau, giu dang giua
    e = u[1] - u[0]; ma, mb = m[0], m[-1]; dma, dmb = (m[1] - m[0]) / e, (m[-1] - m[-2]) / e
    y = m + (a - ma) * (1 - u) + (b - mb) * u; s0, s1 = da - (dma - (a - ma) + (b - mb)), db - (dmb - (a - ma) + (b - mb))
    return y + s0 * u * (1 - u)**4 - s1 * (1 - u) * u**4               # sua van toc tat nhanh ve hai dau
```

**3. Giãn thời gian mượt, và cạnh chém tự động** (`anims/kiem/script/a10_v3.py`)
```python
def tmap(keys):                                                        # ham thoi gian muot: noi tuyen tinh roi lam tron goc, giu hai dau
    x = np.linspace(keys[0][0], keys[-1][0], 401); y = np.interp(x, *zip(*keys)); e = y - np.interp(x, [x[0], x[-1]], [y[0], y[-1]]); k = np.hanning(61); k /= k.sum(); e = np.convolve(np.pad(e, 30, 'reflect', reflect_type='odd'), k, 'valid'); y = e + np.interp(x, [x[0], x[-1]], [y[0], y[-1]]); return lambda i: float(np.interp(i, x, y))
def tipv(ps): T_ = [P.P['Sword_R'] + P.D['Sword_R'] @ SW0.col[2] * SW_TIP for P in ps]; n = len(ps); return T_, [(T_[min(n - 1, i + 1)] - T_[max(0, i - 1)]).length * 15 for i in range(n)]
def auto_edge(ps, g, t, ks, a, b):                                     # canh dan = huong chay that cua giua luoi trong khoang chem [a, b]
    f = lambda i: g(i) + t(i).normalized() * .85
    for i in range(a, b + 1): d = f(i + .5) - f(i - .5); ks.append((i, d.normalized()))
    ks.sort(key=lambda q: q[0]); return ks
```

**4. Pha bước chung theo tốc độ thật** (`game/DaoVongKiem/Source/DaoVongKiem/DVKAnimInstance.cpp`)
```cpp
const float WalkRate = Walk ? 1.f / FMath::Max(Walk->GetPlayLength(), 0.01f) : 1.f;
const float RunRate = Run ? 1.f / FMath::Max(Run->GetPlayLength(), 0.01f) : WalkRate;
const float A = FMath::Clamp((Speed - WalkSpeed) / FMath::Max(RunSpeed - WalkSpeed, 1.f), 0.f, 1.f);
const float Low = FMath::Clamp(Speed / WalkSpeed, 0.35f, 1.f);
MoveAlpha = FMath::FInterpConstantTo(MoveAlpha, Speed > 5.f ? 1.f : 0.f, Dt, 5.f);
float Rate = FMath::Lerp(WalkRate, RunRate, A) * Low;
if (WalkClipSpeed > 0.f && RunClipSpeed > 0.f)
{
	// Quãng đường một vòng bước của clip (cm). Vòng/giây = tốc độ thật / quãng đường, nên chân không trượt ở mọi tốc độ.
	const float Stride = FMath::Lerp(WalkClipSpeed / WalkRate, RunClipSpeed / RunRate, A);
	Rate = FMath::Max(Speed / FMath::Max(Stride, 1.f), 0.35f * WalkRate);
}
const float Next = Phase + Dt * Rate;
constexpr float Early = 0.06f; // đếm sớm 40 đến 50 ms: đo trong game thấy tiếng bước ra sau lúc gót chạm 47 ms (đi), 59 ms (chạy)
StepCount += FMath::FloorToInt((Next + Early) * 2.f) - FMath::FloorToInt((Phase + Early) * 2.f); // trái ở pha 0, phải ở 0,5
Phase = FMath::Frac(Next);
if (MoveAlpha <= 0.f) { Phase = 0.f; }
```

**5. Đẩy capsule theo bảng và nối đòn** (`game/DaoVongKiem/Source/DaoVongKiem/DVKKnight.cpp`, trong `Tick`)
```cpp
float V = 0.f;
if (Drive->Speed.Num() > 0)
{
	const float F = T * 30.f;
	const int32 I = FMath::Clamp(FMath::FloorToInt(F), 0, Drive->Speed.Num() - 1), J = FMath::Min(I + 1, Drive->Speed.Num() - 1);
	V = FMath::Lerp(Drive->Speed[I], Drive->Speed[J], FMath::Clamp(F - I, 0.f, 1.f)) * Drive->PlayRate;
}
else if (JumpSpeed > 0.f && T < Drive->LandTime) { V = JumpSpeed; }
if (ComboIdx >= 0)
{
	SetActorRotation(FMath::RInterpConstantTo(GetActorRotation(), FaceTarget, DeltaSeconds, 900.f));
	if (bComboQueued && T >= ChainAt(*Drive))
	{
		const int32 Next = (ComboIdx + 1) % Setup->Combo.Num();
		PlayCombo(Next, Drive->ChainBlend);
		return;
	}
}
UCharacterMovementComponent* Move = GetCharacterMovement();
Move->Velocity = FVector(DriveDir.X * V, DriveDir.Y * V, Move->Velocity.Z);
```

**6. Nâng thân khi trộn làm chân chìm** (`DVKAnimInstance.cpp`)
```cpp
constexpr float Toe = 1.9f; // mọi clip có mũi chân thấp nhất 1,9 đến 2,0 cm, nên chỉ tác dụng lúc trộn
float Low = Toe;
for (const TCHAR* N : { TEXT("ball_l"), TEXT("ball_r") })
{
	const int32 M = BC.GetPoseBoneIndexForBoneName(N);
	if (M == INDEX_NONE) { continue; }
	FCompactPoseBoneIndex I = BC.MakeCompactPoseIndex(FMeshPoseBoneIndex(M));
	if (!I.IsValid()) { continue; }
	FTransform T = Output.Pose[I];
	for (I = Output.Pose.GetParentBoneIndex(I); I.IsValid(); I = Output.Pose.GetParentBoneIndex(I)) { T *= Output.Pose[I]; }
	Low = FMath::Min(Low, (float)T.GetTranslation().Z);
}
if (Low < Toe) { Output.Pose[FCompactPoseBoneIndex(0)].AddToTranslation(FVector(0, 0, Toe - Low)); }
```

**7. Đo khung nhảy bằng sai phân bậc 4** (`anims/kiem/script/a10_qa_do.py`)
```python
def r4(x, vong):
    """sai phan bac 4 / 6: mot khung nhay h cm giua chuyen dong muot cho dung h"""
    N = len(x)
    if N < 6: return np.zeros(x.shape[:-1])
    y = np.concatenate([x[-3:-1], x, x[1:3]]) if vong else x; e = np.linalg.norm(y[:-4] - 4 * y[1:-3] + 6 * y[2:-2] - 4 * y[3:-1] + y[4:], axis=-1) / 6
    return e if vong else np.concatenate([np.zeros((2,) + e.shape[1:]), e, np.zeros((2,) + e.shape[1:])])
```

## Đã thử và bỏ
| Cách thử | Kết quả | Vì sao bỏ | Khi nào nên thử lại |
|---|---|---|---|
| Clip viết bằng công thức (FK, IK, sin) | Chạy được, cứng | Không ra trọng lượng người | Clip chuyển tiếp ngắn, clip chống kiếm |
| Mocap CMU BVH | Đạt số, dáng không hợp | Chủ dự án chọn bộ Mixamo | Khi cần dữ liệu tự do, clip dài |
| Chạy 420 cm/s với clip 255 | Trượt 5,5 cm/khung | Play rate 1,65 quá nhanh; hạ xuống 320 | Khi có clip chạy nhanh thật |
| Chém khi đang đi bằng clip toàn thân, capsule hãm 0,1 s | Trượt 33 (đi) và 50 (chạy) cm/khung | Thay bằng phủ thân trên | Đòn nặng, cố ý dừng lại |
| Clip chém riêng cho chân phải trước | Làm xong, không dùng | Phủ thân trên không cần biết chân nào | Nếu bỏ phủ lớp |
| Phủ lớp đủ trọng số ngay từ `spine_01` | Vặn 46 đến 60° ở một khớp, hở giáp lưng | Dùng 3 đốt | Không |
| Blend nối đòn 0,1 s | Trượt tới 17,1 cm/khung ở 4→5 | Hai tư thế đã trùng, blend dài chỉ trộn hai chân đang bước | Khi tư thế hai bên không trùng |
| Vải: va chạm theo bán kính quanh xương | Vải nhàu, bó | Thay bằng tia vào lưới thật, đẩy ra ngoài | Vật nhỏ, xa |
| Vải: mô phỏng thêm để chữa hở khi quỳ | Không hết | Cạp váy bám pelvis | Khi đã sửa trọng số cạp |
| Trọng tâm nhảy ép về rơi tự do | Không làm | Clip nguồn cũng 1387 cm/s² (chuẩn 981); chém mạnh thì 987, đạt | Khi nhảy nhìn giả |
| Vươn tay thêm 4 cm để duỗi thẳng | Chỉ 91%, khuỷu vẫn cong | Đích IK là chuôi kiếm, không phải cổ tay | Khi chỉ cần tay dài hơn chút |
| Tăng lực đòn bằng dồn hông, giữ quãng tiến cũ | Quãng tiến không theo mức lực | Tính cả ba từ một hệ số | Không |

## Bẫy
| Dấu hiệu | Nguyên nhân | Cách xử lý |
|---|---|---|
| Tay hoặc eo thắt như vỏ kẹo | Bắp tay xoắn tới 180° do IK chọn khuỷu từng khung | Quy hoạch động cả clip, chặn xoắn ±75° bắp tay, ±90° cẳng tay |
| Khuỷu lật khi tay đi ngang trước ngực | Góc khuỷu đo theo hướng tham chiếu cố định, có điểm kỳ dị | Đo theo khung chuyển song song dọc đường tay |
| Gối giật 15 đến 29° khi nhấc chân | Phần bù khóa chân tắt không khớp vận tốc | Công thức 1 |
| Hông tụt lúc chạm gót | Đặt mốc chạm sớm 2 khung, chân còn cách đất 2 đến 3 cm | Lấy mốc từ độ cao, không từ mắt |
| Kiếm bật ngược 162°/khung | Bắt đầu trộn về Idle giữa lúc còn theo nguồn | Theo nguồn qua hết nhát rồi mới trộn |
| Xoay hông 122° trong một khung | Slerp đi đường ngắn khi nguồn xoay gần trọn vòng | Nội suy góc yaw đã unwrap, rải trong 6 khung |
| "Khung đầu trùng khung cuối" nhưng vào game vẫn giật | Chỉ so clip với chính nó; đầu lệch Idle 17°, 85 mm | So với clip **kề** ở mọi xương |
| Chân chìm dù mọi khung nguyên đều đạt | UE nội suy giữa hai khung | Đo nửa khung: `a10_nua_khung.py` |
| Vải đứng khựng ở chỗ nối đòn | Vải đòn sau dựng theo `khung_noi` cũ | Đổi `khung_noi` thì dựng lại vải đòn kế, nhập lại UE |
| Montage trộn ra thì lòi dáng đi, chạy cũ | Locomotion vẫn cập nhật dưới montage | `bHoldIdle` |
| Bấm chém khi đang nhảy, đòn bị nuốt | `bComboQueued` chỉ bật khi đang ở chuỗi đòn | Có chủ ý; muốn khác thì thêm hàng đợi |
| Trường `khung_nhan_bam` không có tác dụng | C++ nhận bấm suốt đòn, không đọc trường này | Muốn cửa sổ bấm thì phải tự thêm |
| Clip mới vào game nhưng chân trượt khoảng 16 cm | Chép FBX mà quên mục tương ứng trong `V3/anim_info.json`; capsule vẫn đi 50 cm | Bước 4 của mục 13, rồi đo quãng tiến trong game. `Luu_tu_nhap/nap_va_chup4.sh` **chưa có** bước này |
| Khung cuối lệch Idle đúng bằng phần dồn hông | Cộng độ dời hông không nhân trọng số trộn | Nhân `wo(i)` |
| Chém khi đang đi, bấm tiếp thì kiếm giật sang bên kia | Nối vào đòn bắt đầu từ phía ngược | `UpperNext()`: bộ `AS_Light` nối vào đòn 3, bộ `AS_Combo` nối vào đòn 2 |

## Cổng kiểm
Ngưỡng ghi dạng cảnh báo / lỗi, lấy từ `NG` trong `a10_qa_do.py` và `a10_qa_them.py`.

| Phép thử | Ngưỡng | Cách đo | Bẫy của chính phép đo |
|---|---|---|---|
| Trượt chân | 0,5 / 1 cm/khung | Đỉnh đế đang tì sàn, ở play rate game, lấy mẫu 60 fps rồi quy về khung 30 fps | Chân lăng sát sàn từng báo trượt giả 21 cm; phải yêu cầu cả đế đang tì |
| Trôi cả pha chạm | 2 / 4 cm | Vị trí đầu so với cuối pha | Đo trong UE: khung khựng khi chụp ảnh làm p90 vọt 24 đến 40 cm; đo lượt riêng thì 0,57 (đi), 0,70 (chạy) |
| Lún / hở sàn | 0,5 / 1 cm và 1 / 2 cm | Lưới thật | Miễn cả clip có pha bay làm lọt lỗi hai chân rời sàn; chỉ miễn giữa rời đất và chạm đất |
| Khớp với clip kề | 2 / 5° và 1 / 3 cm | Mọi xương, khung khai trong `anim_info.json` | Phải đọc khung khai, không đoán khung 0 |
| Vòng lặp | 0,1 / 0,5 tư thế; 1,2 / 1,6 lần vận tốc | Bước qua mối nối so với bước lớn nhất trong clip | Tư thế trùng vẫn giật nếu vận tốc gãy |
| Giật | 1,3 / 1,8 lần mức tự nhiên | Công thức 7, chia cho mức của clip nguồn | Dùng hằng số cho mũi kiếm (13 cm) bỏ lọt cú bật ngược; gắn kiếm ảo vào tay clip nguồn để lấy mức |
| Xoắn tay | 75 / 100° | Xoắn quanh trục xương so với cha | Tách swing và twist; đừng đọc Euler |
| Giống nguồn | tay 15 / 28°, chân 12 / 20° | Hướng chi theo từng khung nguồn | Clip giãn không đều: ánh xạ đều cho lệch giả 16 đến 38°, thật 3 đến 16°. Dùng `khung_nguon_60fps` hoặc tự căn chỉ bằng thân và chân |
| Tay lún vào chuôi | 0,5 / 1 cm | Bắn tia từ trong ra | Đo theo pháp tuyến mặt gần nhất từng báo giả 31 mm |
| Bộ kiểm | bắt đủ lỗi cấy | `--tu_kiem` | Hai lần đo khác phiên bản bộ kiểm không so được (47° và 36°); ghi mã phiên bản vào báo cáo |
| Chuỗi đòn trong UE | 8 lần bấm ra 3 nhát nối; giữ 3 s ra 1 nhát | Log `Dong tac ...` | Bộ đếm cũ tính nhầm clip dừng bước là một nhát |
| Chìm khi nhảy trong UE | < 3 cm (đạt 0,04) | `nhay.py`, 12 cú lệch pha 1/6 vòng bước | Một cú là không đủ: kết quả phụ thuộc pha bước |

Hai lưu ý khi chạy: đừng chạy hai lượt `a10_qa_chay.py` cùng lúc vì chung `%TEMP%/a10_qa` (đổi bằng `A10_QA_TAM`); chép clip ra bản riêng theo sha trước khi đo, vì người làm clip có thể đang ghi đè.

## Chưa giải quyết
- Không có clip xoay người: đổi hướng khi đang đi trượt 2,4 đến 5,5 cm.
- Hai clip váy đã sửa chưa vào game; 12 cú nhảy chưa đo lại trên clip mới.
- Combo5 nửa khung 7,5 và 10,5: đế thấp hơn sàn 1,1 và 1,3 cm. FloorLift che được trong game (suy ra).
- Camera hạ theo hông khi quỳ: bản trước còn 3/47 khung cắt chân nhìn từ sau, 7/47 từ trước; công thức cuối trong `DVKKnight.cpp` **(chưa kiểm)**.
- Khoảng play rate tự nhiên chỉ là ước lượng theo nhịp bước.
- `AS_Light`: bàn chân lệch 1 đến 5 cm/khung ở nửa khung lúc vung nhanh nhất; mũi chân phải đòn 4 lún khoảng 4 cm ở một nửa khung lúc đặt chân.
- `AS_Light3`: xương `hair_lock_l` xoay tới 222,9° trong một phép đo, chưa rõ nguyên nhân, chưa thấy lỗi trong ảnh **(chưa kiểm khi chuyển động)**.
- `AS_Light1` cuối đòn tay mới vươn khoảng 89%; chủ dự án đã duyệt.

## Nguồn
- Script: `anims/kiem/script/a10_*.py`, `models/nhan-vat/script/a09_secondary.py`, `a09_clips.py`, `a09_vay_do.py`, `a09_vay_sua.py`, `a09_vay_kiem.py`.
- Clip và số liệu: `anims/kiem/fbx/V3/anim_info.json`, `anims/kiem/fbx/V3`, `anims/mocap/user_anim/user_anim.npz`, `anims/mocap/user_anim_slash/user_anim_slash.npz`.
- C++: `game/DaoVongKiem/Source/DaoVongKiem/DVKAnimInstance.cpp`, `DVKKnight.cpp`, `DVKKnightSetup.h`. Nhập UE: `pipeline/ue_final/b4_nhan_vat.py`, `pipeline/ue_final/cau_hinh.json`.
- Báo cáo: `kit/reports/A10/01/report.md`, `kit/reports/A10/02/report.md`, `kit/reports/A15/03/report.md`, `kit/reports/A09/03/do_vay.json`.
- Nhận định bộ kiểm: `kit/reports/A10/qa_v3_dot2/nhan_dinh.md`. Ảnh: `kit/reports/A10/02/ba_goc_khi_chem.png`, `kit/reports/A10/02/phim_30_khung.png`.
