# Kiểm animation A10, 2026-12-23 19:43:47

Bộ clip: `<tam>/claude/s/762023681366/scratchpad/qa/tam/../snap74` (bộ `v2_cmu`), đo trên bản chép. Người kiểm không dựng clip. Chưa kiểm trong UE.

## Nhận định (bản mốc, chép lúc 19:08 ngày 23-12-2026)

Đây là số đo của bộ clip cũ (`v2_cmu`), dùng làm mốc so sánh. Bộ 74 xương nằm ở trang này; bộ 142 xương đo trên lưới SK thật nằm ở [luoi_that_142/report.md](luoi_that_142/report.md).

1. **Khung nối Slash với Idle trong bộ 142 xương vẫn lệch đầu 17,07°** ở cả khung đầu và khung cuối. Bộ 74 xương đã sửa (lệch 0°), nhưng `anims/kiem/fbx/dot_dau/AS_Slash.fbx` là bản cũ, chưa dựng lại.
2. **Run, bộ 142: đuôi kiếm chọc qua khăn** ở 5/21 khung. Váy và xích cũng giật ngay tại mối lặp (bước nhảy 9,25 cm/khung, trong clip lớn nhất 5,59).
3. **Walk: gối giật khi nhấc chân** ở khung 2 và 15: góc gối đi 29°, 15°, 26° trong ba khung liền, đế giày bật từ sàn lên 4,7 cm trong một khung.
4. **IdleToWalk khung 3, WalkToIdle khung 15: tay phải giật** lúc đổi chỗ nắm. Slash khung 16: khuỷu phải giật lúc vung.
5. Cạnh chém đi trước (lệch 11°), khung lưỡi nhanh nhất, tay ôm cán (330° trở lên, lún tối đa 2,2 mm), chân trụ đúng tốc độ: đạt.

Giới hạn của phép đo:
- Chưa kiểm trong UE, chưa kiểm lúc trộn hai clip khác pha. Váy cắt chân không đo ở đây (A09 đo).
- Lưới v3 dùng cho clip 74 xương; va chạm với váy và khăn khi đó chỉ là ước lượng.
- Độ sâu kiếm cắt lưới là ước lượng; số cặp mặt giao nhau là đo thật.
- Mức giật tự nhiên lấy từ 6 clip Mixamo, ngưỡng 1,3 và 1,8 lần là lựa chọn của người kiểm.
- So giống nguồn trên bộ mốc chỉ là đối chứng: bộ cũ dựng từ mocap CMU, không phải từ 6 clip Mixamo.


## Tổng hợp

| Clip | Khung | Xương | Lưới đo | Lỗi | Cảnh báo | Chưa đo | Kết luận | Ảnh |
|---|---|---|---|---|---|---|---|---|
| AS_Idle | 210 | 74 | v3 tạm | 0 | 0 | 0 | Đạt | [AS_Idle_xau_nhat.png](AS_Idle_xau_nhat.png) |
| AS_IdleToWalk | 18 | 74 | v3 tạm | 1 | 2 | 1 | **Lỗi** | [AS_IdleToWalk_xau_nhat.png](AS_IdleToWalk_xau_nhat.png) |
| AS_Run | 20 | 74 | v3 tạm | 0 | 2 | 0 | Đạt, có cảnh báo | [AS_Run_xau_nhat.png](AS_Run_xau_nhat.png) |
| AS_Slash | 45 | 74 | v3 tạm | 1 | 2 | 0 | **Lỗi** | [AS_Slash_xau_nhat.png](AS_Slash_xau_nhat.png) |
| AS_SlashMove | 32 | 74 | v3 tạm | 0 | 2 | 0 | Đạt, có cảnh báo | [AS_SlashMove_xau_nhat.png](AS_SlashMove_xau_nhat.png) |
| AS_SlashMove_R | 32 | 74 | v3 tạm | 0 | 2 | 1 | Đạt, có cảnh báo | [AS_SlashMove_R_xau_nhat.png](AS_SlashMove_R_xau_nhat.png) |
| AS_Walk | 26 | 74 | v3 tạm | 1 | 1 | 0 | **Lỗi** | [AS_Walk_xau_nhat.png](AS_Walk_xau_nhat.png) |
| AS_WalkToIdle | 18 | 74 | v3 tạm | 1 | 0 | 0 | **Lỗi** | [AS_WalkToIdle_xau_nhat.png](AS_WalkToIdle_xau_nhat.png) |

## Lỗi

| Clip | Phép đo | Giá trị | Ngưỡng | Khung | Ghi chú |
|---|---|---|---|---|---|
| AS_IdleToWalk | Khung nhảy, ngoài đoạn vung | 2.33 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | 3 | hand_r nhảy 1.87 cm; 1 chỗ vượt; so với dải của 6 clip nguồn |
| AS_Slash | Khung nhảy, trong đoạn vung | 1.92 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | 16 | lowerarm_r nhảy 8.08 cm; 3 chỗ vượt; so với dải của 6 clip nguồn |
| AS_Walk | Khung nhảy, ngoài đoạn vung | 1.97 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | 2 | calf_r nhảy 2.96 cm; 13 chỗ vượt; so với dải của 6 clip nguồn |
| AS_WalkToIdle | Khung nhảy, ngoài đoạn vung | 2.33 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | 15 | hand_r nhảy 1.87 cm; 6 chỗ vượt; so với dải của 6 clip nguồn |

## Cảnh báo

| Clip | Phép đo | Giá trị | Ngưỡng | Khung | Ghi chú |
|---|---|---|---|---|---|
| AS_IdleToWalk | Cuối nối AS_Walk, đổi vận tốc đột ngột | 3.54 cm/khung | <= 8.08 (gia tốc lớn nhất trong clip) và <= 3 | 18 | ball_r |
| AS_IdleToWalk | Trôi cộng dồn một pha chạm, chân trái | 2.01 cm | <= 2, lỗi khi > 4 | 17 |  |
| AS_Run | Vận tốc liên tục qua mối nối, góc (váy, khăn, xích) | 1.20 lần | <= 1.2, lỗi khi > 1.6 | 0 | skirt_fl_01: bước nhảy 4.24 độ/khung, lớn nhất trong clip 3.53 |
| AS_Run | Khung nhảy, ngoài đoạn vung | 1.52 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | 5 | calf_l nhảy 2.27 cm; 6 chỗ vượt; so với dải của 6 clip nguồn |
| AS_Slash | Trượt chân phải, cm/khung | 0.76 | <= 0.5, lỗi khi > 1 | 21 | tốc độ 0 cm/s |
| AS_Slash | Đổi chỗ nắm ngoài đoạn vung | 41 độ/khung, 17.3 cm/khung | <= 20 độ và 4 cm mỗi khung | 2 |  |
| AS_SlashMove | Đầu nối AS_Walk, đổi vận tốc đột ngột | 5.73 cm/khung | <= 19.76 (gia tốc lớn nhất trong clip) và <= 3 | 0 | ball_r |
| AS_SlashMove | Cuối nối AS_Walk, đổi vận tốc đột ngột | 5.75 cm/khung | <= 19.76 (gia tốc lớn nhất trong clip) và <= 3 | 32 | ball_r |
| AS_SlashMove_R | Đầu nối AS_Walk, đổi vận tốc đột ngột | 5.74 cm/khung | <= 19.80 (gia tốc lớn nhất trong clip) và <= 3 | 0 | ball_l |
| AS_SlashMove_R | Cuối nối AS_Walk, đổi vận tốc đột ngột | 5.72 cm/khung | <= 19.80 (gia tốc lớn nhất trong clip) và <= 3 | 32 | ball_l |
| AS_Walk | Vận tốc liên tục qua mối nối, góc (váy, khăn, xích) | 1.21 lần | <= 1.2, lỗi khi > 1.6 | 0 | cape_04: bước nhảy 3.85 độ/khung, lớn nhất trong clip 3.17 |

## Chưa đo được

| Clip | Phép đo | Giá trị | Ngưỡng | Khung | Ghi chú |
|---|---|---|---|---|---|
| AS_IdleToWalk | So với clip nguồn | - |  |  | không có clip nguồn tương ứng |
| AS_SlashMove_R | So với clip nguồn | - |  |  | không có clip nguồn tương ứng |

## Tự kiểm bộ đo

Lỗi được cấy vào clip, xuất ra FBX thật rồi nhập lại và đo như clip thường. Hàng đối chứng không sửa gì và phải không phát sinh lỗi mới.

| Lỗi cấy | Clip | Cách làm | Bắt được | Bằng chứng | Phép khác cũng báo |
|---|---|---|---|---|---|
| doi_chung | AS_Walk | xuất rồi nhập lại, không sửa gì | Đúng | không phát sinh lỗi mới |  |
| doi_chung | AS_Slash | xuất rồi nhập lại, không sửa gì | Đúng | không phát sinh lỗi mới |  |
| doi_chung | AS_SlashMove | xuất rồi nhập lại, không sửa gì | Đúng | không phát sinh lỗi mới |  |
| doi_chung | AS_Run | xuất rồi nhập lại, không sửa gì | Đúng | không phát sinh lỗi mới |  |
| doi_chung | AS_Idle | xuất rồi nhập lại, không sửa gì | Đúng | không phát sinh lỗi mới |  |
| dau_17_do | AS_Slash | xoay đầu 17°, tăng dần trong 8 khung cuối | Đúng | Cuối nối AS_Idle khung 0, góc = 17.00 độ (trước: 0.00 độ) |  |
| truot_chan | AS_Walk | quay đùi trái 6° trong pha trụ | Đúng | Trượt chân trái, cm/khung = 1.61 (trước: 0.28); Trôi cộng dồn một pha chạm, chân trái = 5.41 cm (trước: 1.35 cm) | Đế giày lún sàn, Toàn thân dưới sàn (trừ vải) |
| kiem_qua_than | AS_SlashMove | bẻ cổ tay cho lưỡi quét qua bụng | Đúng | Kiếm cắt thân và giáp = 44/160 mẫu, 839 cặp mặt (trước: 0) | Khung nhảy, trong đoạn vung, Khung mũi nhanh nhất so với notify, Kiếm cắt đầu, cổ, Kiếm cắt cẳng tay phải |
| giat_mot_khung | AS_Idle | quay vai trái 6° đúng một khung | Đúng | Khung nhảy, ngoài đoạn vung = 7.03 lần mức tự nhiên (trước: 0.03 lần mức tự nhiên) |  |
| vong_lap_gay | AS_Walk | kéo thời gian: tư thế đầu cuối vẫn trùng, vận tốc thì không | Đúng | Vận tốc liên tục qua mối nối, vị trí = 1.84 lần (trước: 0.95 lần); Vận tốc liên tục qua mối nối, vị trí (váy, khăn, xích) = 1.93 lần (trước: 0.73 lần) | Trượt chân trái, cm/khung, Trôi cộng dồn một pha chạm, chân trái, Trượt chân phải, cm/khung, Trôi cộng dồn một pha chạm, chân phải |
| goi_gap_nguoc | AS_Run | gối trái gập ngược 15° | Đúng | Gối trái gập ngược = 14.84 độ (trước: 0.00 độ) | Trượt chân trái, cm/khung, Trôi cộng dồn một pha chạm, chân trái, Đế giày lún sàn, Toàn thân dưới sàn (trừ vải) |
| luoi_nam_ngang | AS_Slash | xoay kiếm 80° quanh trục của nó | Đúng | Cạnh chém đi trước, tại khung nhanh nhất = 69.34 độ (trước: 10.66 độ); Cạnh chém đi trước, trung vị cửa sổ vung = 69.89 độ (trước: 10.11 độ) |  |
| lun_4cm | AS_Walk | hạ cả người 4 cm | Đúng | Đế giày lún sàn = 4.45 cm (trước: 0.45 cm) | Trôi cộng dồn một pha chạm, chân phải, Toàn thân dưới sàn (trừ vải) |
| lo_lung_4cm | AS_Walk | nâng cả người 4 cm | Đúng | Lơ lửng: chân thấp nhất cách sàn = 4.07 cm (trước: 0.07 cm) |  |
| scale_105 | AS_Run | ngực phóng 1,05 đúng một khung | Đúng | Scale xương = lệch 0.0500 (trước: lệch 0.0000) |  |
| root_troi | AS_Walk | root trôi 20 cm | Đúng | Root đứng yên = 20.000 cm, 0.000 độ (trước: 0.000 cm, 0.000 độ) | Tư thế khung đầu = cuối, Trượt chân trái, cm/khung, Trôi cộng dồn một pha chạm, chân trái, Trượt chân phải, cm/khung |
| nguon_so_voi_chinh_no | nguồn Walking | lấy mẫu lại 30 fps, không sửa | Đúng | Hướng đoạn chân (trung vị, đoạn tệ nhất) = 0.0 độ; Hướng đoạn tay trái = 0.0 độ |  |
| mat_tinh_cach | nguồn Walking | giữ nguyên chân, đông cứng cột sống và tay trái | Đúng | Biên độ nhịp thân và chân, tỉ lệ tệ nhất = 7.72 lần |  |

Sai số vị trí xương sau khi xuất rồi nhập lại FBX: tối đa 0.0004 cm.

## Ngưỡng và lý do

| Phép | Ngưỡng | Lý do |
|---|---|---|
| Khung nối, góc xương | Đạt ≤ 2°, Lỗi > 5° | Clip nối thẳng phải trùng dáng. Dưới 2° không nhìn ra ở cự ly 3 m của camera; trên 5° ở đầu là nhảy thấy rõ (lỗi cũ là 17°). |
| Khung nối, vị trí xương | Đạt ≤ 1 cm, Lỗi > 3 cm | 1 cm là khoảng 2 điểm ảnh ở cự ly 3 m, FOV 75°, màn 1080p. |
| Khung nối, váy khăn xích | Đạt ≤ 6°, Lỗi > 15° | Vải mềm và có trộn 0,08 đến 0,2 s nên nới hơn thân. |
| Vòng lặp, tư thế | Đạt ≤ 0,1, Lỗi > 0,5 (cm hoặc độ) | Khung cuối phải là bản sao khung đầu. |
| Vòng lặp, vận tốc | Đạt ≤ 1,2 lần, Lỗi > 1,6 lần | Bước đổi vận tốc ở mối nối chia cho bước lớn nhất bên trong clip của chính xương đó. Trên 1 nghĩa là chỗ gắt nhất nằm đúng mối nối. |
| Chân trượt | Đạt ≤ 0,5 cm/khung, Lỗi > 1 | 0,5 cm/khung = 15 cm/s, khoảng 8% tốc độ đi. Đo trung vị các đỉnh đế giày chạm sàn, bỏ một khung sát mép pha chạm (báo riêng). |
| Trôi cộng dồn mỗi pha chạm | Đạt ≤ 2 cm, Lỗi > 4 cm | Bắt trường hợp trượt chậm đều mà từng khung vẫn dưới ngưỡng. 4 cm là nửa bề ngang đế giày. |
| Tốc độ chân trụ so với khai báo | Đạt ≤ 5%, Lỗi > 12% | 5% của 180 cm/s là 0,3 cm/khung, còn dưới ngưỡng trượt. |
| Lún sàn | Đạt ≤ 0,5 cm, Lỗi > 1 cm | Đế giày ở tư thế nghỉ nằm đúng 0. Cỏ và đất che được khoảng 1 cm. |
| Lơ lửng | Đạt ≤ 1 cm, Lỗi > 2 cm | Chân thấp nhất của mỗi khung. Không áp cho Run, Jump, SlashHeavy. |
| Gối, khuỷu gập ngược | Đạt 0°, Lỗi > 5° | Góc có dấu quanh trục bản lề giải phẫu, 0° là chi thẳng. |
| Gối lệch ngang | Đạt ≤ 20°, Lỗi > 35° | Tư thế nghỉ của rig đã lệch khoảng 3,5°; người thật lệch dưới 10°. |
| Khung nhảy (giật) | Đạt ≤ 1,3 lần, Lỗi > 1,8 lần mức tự nhiên | Sai phân bậc 4 chia 6: một khung bị nhảy h cm cho đúng h. Mức tự nhiên là giá trị lớn nhất đo trên 6 clip nguồn lấy mẫu 30 fps (đi: gối 1,5 cm, bàn chân 1,7 cm, tay 0,8 cm; chém và nhảy: tay 5,3 cm). Có clip nguồn tương ứng thì so với đúng xương và đoạn đó của nguồn. |
| Kiếm cắt thân, đầu, váy, khăn, tóc | 0 cặp mặt giao nhau | Lưỡi kiếm xuyên người luôn là lỗi. Có nội suy khung con khi mũi đi quá 8 cm mỗi khung. |
| Kiếm dưới sàn | Đạt ≤ 0,2 cm, Lỗi > 1 cm |  |
| Tay ôm cán | Đạt ≥ 240°, Lỗi < 200° | Phần chu vi cán có da tay trong vòng 0,8 cm. Dưới 200° thì cán tuột ra khỏi lòng tay. |
| Tay lún vào kiếm | Đạt ≤ 0,5 cm, Lỗi > 1 cm | Cán bán kính 1,8 cm; trong là đếm số vòng quấn theo tia trên lưới kiếm thật. |
| Kiếm xoay trong tay lúc vung | Đạt ≤ 3, Lỗi > 10 (độ mỗi khung, hoặc 5 × cm mỗi khung) | Lúc vung cán phải cố định trong tay. |
| Cạnh chém đi trước | Đạt ≤ 25° ở khung nhanh nhất, ≤ 30° trung vị; Lỗi > 45° | Quá 45° là vỗ bằng mặt phẳng lưỡi. Đo tại điểm cách tay 95 cm. |
| Khung lưỡi nhanh nhất | Đạt lệch ≤ 1 khung, Lỗi > 2 | 1 khung = 33 ms, dưới ngưỡng nghe lệch tiếng. |
| Giống nguồn, hướng chân | Trung vị ≤ 12°, Lỗi > 20° | Hai bộ xương lệch nhau 5 đến 6° ở đùi ngay tư thế nghỉ. |
| Giống nguồn, hướng tay | Trung vị ≤ 15°, Lỗi > 28° | Nới cho việc giữ kiếm dài 156 cm khỏi chạm người. |
| Giống nguồn, hông, ngực, đầu | Trung vị ≤ 15°, Lỗi > 25° | So phép quay so với tư thế nghỉ của mỗi bộ xương. |
| Giống nguồn, biên độ | Tỉ lệ ≤ 1,35, Lỗi > 1,8 | Nhấp nhô, xoay, nghiêng hông, xoay ngực, tầm vươn chân và tay trái, chuẩn hóa theo chiều cao hông. Bị là phẳng thì tỉ lệ này tăng vọt. |
| Giống nguồn, pha bước | Lệch ≤ 1 khung, Lỗi > 2,5 | Tương quan chéo của tầm vươn hai bàn chân và nhấp nhô hông. |

## Bảng đầy đủ

| Clip | Nhóm | Phép đo | Giá trị | Ngưỡng | Kết quả | Khung | Ghi chú |
|---|---|---|---|---|---|---|---|
| AS_Idle | Cấu trúc | Cây xương | 74 xương, 1 gốc, 0 sai | 74 hoặc 142, 1 gốc, cha con như SK | Đạt |  |  |
| AS_Idle | Cấu trúc | fps và số khung | 30 fps, 210 khung | 30 fps, 210 khung | Đạt |  |  |
| AS_Idle | Cấu trúc | NaN | 0 | 0 khung | Đạt |  |  |
| AS_Idle | Cấu trúc | Scale xương | lệch 0.0000 | <= 0,002; định thức dương | Đạt | 208 | skirt_fl_03 |
| AS_Idle | Cấu trúc | Root đứng yên | 0.000 cm, 0.000 độ | <= 0,01 cm và 0,05 độ | Đạt | 0 |  |
| AS_Idle | Cấu trúc | Độ dài xương so với SK | 0.000 cm | <= 0,05 cm (trừ pelvis, Sword_R, chain_back_*_01) | Đạt | 70 | skirt_r_03 |
| AS_Idle | Cấu trúc | sha256 khớp anim_info | khớp | khớp | Đạt |  |  |
| AS_Idle | Vòng lặp | Tư thế khung đầu = cuối | 0.00 (cm/độ) | <= 0.1, lỗi khi > 0.5 | Đạt | 210 | root |
| AS_Idle | Vòng lặp | Vận tốc liên tục qua mối nối, vị trí | 0.22 lần | <= 1.2, lỗi khi > 1.6 | Đạt | 0 | lowerarm_l: bước nhảy 0.09 cm/khung, lớn nhất trong clip 0.27 |
| AS_Idle | Vòng lặp | Vận tốc liên tục qua mối nối, vị trí (váy, khăn, xích) | 0.22 lần | <= 1.2, lỗi khi > 1.6 | Đạt | 0 | cape_04: bước nhảy 0.09 cm/khung, lớn nhất trong clip 0.14 |
| AS_Idle | Vòng lặp | Vận tốc liên tục qua mối nối, góc | 0.14 lần | <= 1.2, lỗi khi > 1.6 | Đạt | 0 | lowerarm_l: bước nhảy 0.28 độ/khung, lớn nhất trong clip 1.07 |
| AS_Idle | Vòng lặp | Vận tốc liên tục qua mối nối, góc (váy, khăn, xích) | 0.02 lần | <= 1.2, lỗi khi > 1.6 | Đạt | 0 | cape_01: bước nhảy 0.04 độ/khung, lớn nhất trong clip 0.07 |
| AS_Idle | Chân | Trượt chân trái, cm/khung | 0.00 | <= 0.5, lỗi khi > 1 | Đạt | 37 | tốc độ 0 cm/s |
| AS_Idle | Chân | Trôi cộng dồn một pha chạm, chân trái | 0.00 cm | <= 2, lỗi khi > 4 | Đạt | 209 |  |
| AS_Idle | Chân | Trượt chân phải, cm/khung | 0.00 | <= 0.5, lỗi khi > 1 | Đạt | 115 | tốc độ 0 cm/s |
| AS_Idle | Chân | Trôi cộng dồn một pha chạm, chân phải | 0.00 cm | <= 2, lỗi khi > 4 | Đạt | 209 |  |
| AS_Idle | Chân | Đế giày lún sàn | 0.02 cm | <= 0.5, lỗi khi > 1 | Đạt | 73 |  |
| AS_Idle | Chân | Lơ lửng: chân thấp nhất cách sàn | 0.00 cm | <= 1, lỗi khi > 2 | Đạt | 150 |  |
| AS_Idle | Chân | Chân treo bất động trên không | 0 khung | < 4 khung liền (đứng yên, đế cao 1,5 đến 12 cm) | Đạt |  |  |
| AS_Idle | Chân | Toàn thân dưới sàn (trừ vải) | 0.02 cm | <= 0.5, lỗi khi > 1 | Đạt | 70 |  |
| AS_Idle | Khớp | Gối trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 70 | gập từ 6 đến 12 độ |
| AS_Idle | Khớp | Gối trái lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 85 |  |
| AS_Idle | Khớp | Gối trái khóa cứng | 0 khung | clip đứng yên: chỉ ghi | Tham khảo |  |  |
| AS_Idle | Khớp | Khuỷu trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 193 | gập từ 13 đến 31 độ |
| AS_Idle | Khớp | Khuỷu trái khóa cứng | 0 khung | clip đứng yên: chỉ ghi | Tham khảo |  |  |
| AS_Idle | Khớp | Gối phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 125 | gập từ 27 đến 33 độ |
| AS_Idle | Khớp | Gối phải lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 77 |  |
| AS_Idle | Khớp | Gối phải khóa cứng | 0 khung | clip đứng yên: chỉ ghi | Tham khảo |  |  |
| AS_Idle | Khớp | Khuỷu phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 9 | gập từ 27 đến 49 độ |
| AS_Idle | Khớp | Khuỷu phải khóa cứng | 0 khung | clip đứng yên: chỉ ghi | Tham khảo |  |  |
| AS_Idle | Giật | Khung nhảy, ngoài đoạn vung | 0.03 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | 186 | lowerarm_l nhảy 0.03 cm; 0 chỗ vượt; so với dải của 6 clip nguồn |
| AS_Idle | Giật | Tốc độ quay khớp lớn nhất (thân, tay, chân) | 3 độ/khung | <= 45 (1350 độ/s) | Đạt | 184 | lowerarm_l |
| AS_Idle | Giật | Tốc độ quay ngón tay lớn nhất | 0 độ/khung | <= 45 | Đạt | 52 | pinky_01_l |
| AS_Idle | Kiếm | Kiếm cắt thân và giáp | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Idle | Kiếm | Kiếm cắt đầu, cổ | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Idle | Kiếm | Lưỡi, chắn tay, đuôi kiếm cắt bàn tay phải | 0 | 0 | Đạt | 0.0 | hở nhỏ nhất 0.3 cm |
| AS_Idle | Kiếm | Kiếm cắt cẳng tay phải | 0 | 0 | Đạt | 71.0 | hở nhỏ nhất 4.5 cm |
| AS_Idle | Kiếm | Kiếm cắt váy | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Idle | Kiếm | Kiếm cắt khăn | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Idle | Kiếm | Kiếm cắt tóc | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Idle | Kiếm | Kiếm dưới sàn | 0.00 cm | <= 0.2, lỗi khi > 1 | Đạt | 36.0 | thấp nhất 0.4 cm |
| AS_Idle | Kiếm | Tay không nắm quanh cán | 211/211 mẫu, tay cách kiếm tối đa 0.3 cm | <= 1 cm (tay đặt trên đuôi kiếm khi chống) | Đạt | 46.0 |  |
| AS_Idle | Kiếm | Tay lún vào kiếm | 0.00 cm | <= 0.5, lỗi khi > 1 | Đạt | 0.0 | 95% đỉnh lún dưới 0.00 cm |
| AS_Idle | Kiếm | Kiếm xoay/trượt trong bàn tay | 0.00 (độ, hoặc 5 x cm)/khung | <= 3, lỗi khi > 10 | Đạt | 112 | 0.0 độ, 0.00 cm |
| AS_Idle | Giống nguồn | So với clip nguồn | - |  | Tham khảo |  | AS_Idle giữ nguyên, không có nguồn mới |
| AS_IdleToWalk | Cấu trúc | Cây xương | 74 xương, 1 gốc, 0 sai | 74 hoặc 142, 1 gốc, cha con như SK | Đạt |  |  |
| AS_IdleToWalk | Cấu trúc | fps và số khung | 30 fps, 18 khung | 30 fps, 18 khung | Đạt |  |  |
| AS_IdleToWalk | Cấu trúc | NaN | 0 | 0 khung | Đạt |  |  |
| AS_IdleToWalk | Cấu trúc | Scale xương | lệch 0.0000 | <= 0,002; định thức dương | Đạt | 9 | skirt_r_01 |
| AS_IdleToWalk | Cấu trúc | Root đứng yên | 0.000 cm, 0.000 độ | <= 0,01 cm và 0,05 độ | Đạt | 0 |  |
| AS_IdleToWalk | Cấu trúc | Độ dài xương so với SK | 0.000 cm | <= 0,05 cm (trừ pelvis, Sword_R, chain_back_*_01) | Đạt | 18 | calf_r |
| AS_IdleToWalk | Cấu trúc | sha256 khớp anim_info | khớp | khớp | Đạt |  |  |
| AS_IdleToWalk | Khung nối | Đầu nối AS_Idle khung 0, góc | 0.00 độ | <= 2, lỗi khi > 5 | Đạt | 0 | mặc định; lệch nhất: pinky_02_l 0.0, pinky_03_r 0.0, thumb_02_r 0.0 |
| AS_IdleToWalk | Khung nối | Đầu nối AS_Idle khung 0, vị trí | 0.00 cm | <= 1, lỗi khi > 3 | Đạt | 0 | ring_03_r |
| AS_IdleToWalk | Khung nối | Đầu nối AS_Idle khung 0, váy khăn xích | 0.00 độ | <= 6, lỗi khi > 15 | Đạt | 0 | skirt_r_03 |
| AS_IdleToWalk | Khung nối | Đầu nối AS_Idle, đổi vận tốc đột ngột | 2.17 cm/khung | <= 8.08 (gia tốc lớn nhất trong clip) và <= 3 | Đạt | 0 | calf_l |
| AS_IdleToWalk | Khung nối | Cuối nối AS_Walk khung 13, góc | 0.00 độ | <= 2, lỗi khi > 5 | Đạt | 18 | khai báo; lệch nhất: thumb_02_r 0.0, index_03_r 0.0, pinky_02_l 0.0 |
| AS_IdleToWalk | Khung nối | Cuối nối AS_Walk khung 13, vị trí | 0.00 cm | <= 1, lỗi khi > 3 | Đạt | 18 | ball_r |
| AS_IdleToWalk | Khung nối | Cuối nối AS_Walk khung 13, váy khăn xích | 0.00 độ | <= 6, lỗi khi > 15 | Đạt | 18 | skirt_r_03 |
| AS_IdleToWalk | Khung nối | Cuối nối AS_Walk, đổi vận tốc đột ngột | 3.54 cm/khung | <= 8.08 (gia tốc lớn nhất trong clip) và <= 3 | Cảnh báo | 18 | ball_r |
| AS_IdleToWalk | Chân | Trượt chân trái, cm/khung | 0.25 | <= 0.5, lỗi khi > 1 | Đạt | 17 | tốc độ 180 * (t/0.6)^1.314 |
| AS_IdleToWalk | Chân | Trôi cộng dồn một pha chạm, chân trái | 2.01 cm | <= 2, lỗi khi > 4 | Cảnh báo | 17 |  |
| AS_IdleToWalk | Chân | Trượt lúc đặt/nhấc chân phải (khung sát mép pha chạm) | 0.16 cm/khung | <= 3; gót và mũi chân lăn nên khung mép luôn có chút | Đạt | 3 |  |
| AS_IdleToWalk | Chân | Trượt chân phải, cm/khung | 0.00 | <= 0.5, lỗi khi > 1 | Đạt | 2 | tốc độ 180 * (t/0.6)^1.314 |
| AS_IdleToWalk | Chân | Trôi cộng dồn một pha chạm, chân phải | 0.16 cm | <= 2, lỗi khi > 4 | Đạt | 3 |  |
| AS_IdleToWalk | Chân | Đế giày lún sàn | 0.14 cm | <= 0.5, lỗi khi > 1 | Đạt | 18 |  |
| AS_IdleToWalk | Chân | Lơ lửng: chân thấp nhất cách sàn | 0.00 cm | <= 1, lỗi khi > 2 | Đạt | 9 |  |
| AS_IdleToWalk | Chân | Chân treo bất động trên không | 0 khung | < 4 khung liền (đứng yên, đế cao 1,5 đến 12 cm) | Đạt |  |  |
| AS_IdleToWalk | Chân | Toàn thân dưới sàn (trừ vải) | 0.14 cm | <= 0.5, lỗi khi > 1 | Đạt | 18 |  |
| AS_IdleToWalk | Khớp | Gối trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 0 | gập từ 8 đến 41 độ |
| AS_IdleToWalk | Khớp | Gối trái lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 8 |  |
| AS_IdleToWalk | Khớp | Gối trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_IdleToWalk | Khớp | Khuỷu trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 10 | gập từ 20 đến 36 độ |
| AS_IdleToWalk | Khớp | Khuỷu trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_IdleToWalk | Khớp | Gối phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 17 | gập từ 23 đến 55 độ |
| AS_IdleToWalk | Khớp | Gối phải lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 13 |  |
| AS_IdleToWalk | Khớp | Gối phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_IdleToWalk | Khớp | Khuỷu phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 0 | gập từ 32 đến 84 độ |
| AS_IdleToWalk | Khớp | Khuỷu phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_IdleToWalk | Giật | Khung nhảy, ngoài đoạn vung | 2.33 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Lỗi | 3 | hand_r nhảy 1.87 cm; 1 chỗ vượt; so với dải của 6 clip nguồn |
| AS_IdleToWalk | Giật | Tốc độ quay khớp lớn nhất (thân, tay, chân) | 19 độ/khung | <= 45 (1350 độ/s) | Đạt | 2 | upperarm_r |
| AS_IdleToWalk | Giật | Tốc độ quay ngón tay lớn nhất | 43 độ/khung | <= 45 | Đạt | 3 | middle_01_r |
| AS_IdleToWalk | Kiếm | Kiếm cắt thân và giáp | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_IdleToWalk | Kiếm | Kiếm cắt đầu, cổ | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_IdleToWalk | Kiếm | Lưỡi, chắn tay, đuôi kiếm cắt bàn tay phải | 0 | 0 | Đạt | 4.0 | hở nhỏ nhất 0.3 cm |
| AS_IdleToWalk | Kiếm | Kiếm cắt cẳng tay phải | 0 | 0 | Đạt | 4.0 | hở nhỏ nhất 2.6 cm |
| AS_IdleToWalk | Kiếm | Kiếm cắt váy | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_IdleToWalk | Kiếm | Kiếm cắt khăn | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_IdleToWalk | Kiếm | Kiếm cắt tóc | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_IdleToWalk | Kiếm | Kiếm dưới sàn | 0.00 cm | <= 0.2, lỗi khi > 1 | Đạt | 0.0 | thấp nhất 0.4 cm |
| AS_IdleToWalk | Kiếm | Tay ôm cán khi kiếm đang đi (góc ôm) | 330.00 độ | >= 240, lỗi khi < 200 | Đạt | 9.0 | xét khi mũi trên 1 m/s |
| AS_IdleToWalk | Kiếm | Tay không nắm quanh cán | 4/28 mẫu, tay cách kiếm tối đa 0.5 cm | <= 1 cm (tay đặt trên đuôi kiếm khi chống) | Đạt | 1.0 |  |
| AS_IdleToWalk | Kiếm | Tay lún vào kiếm | 0.21 cm | <= 0.5, lỗi khi > 1 | Đạt | 5.0 | 95% đỉnh lún dưới 0.19 cm |
| AS_IdleToWalk | Giống nguồn | So với clip nguồn | - |  | Chưa đo |  | không có clip nguồn tương ứng |
| AS_Run | Cấu trúc | Cây xương | 74 xương, 1 gốc, 0 sai | 74 hoặc 142, 1 gốc, cha con như SK | Đạt |  |  |
| AS_Run | Cấu trúc | fps và số khung | 30 fps, 20 khung | 30 fps, 20 khung | Đạt |  |  |
| AS_Run | Cấu trúc | NaN | 0 | 0 khung | Đạt |  |  |
| AS_Run | Cấu trúc | Scale xương | lệch 0.0000 | <= 0,002; định thức dương | Đạt | 9 | skirt_r_02 |
| AS_Run | Cấu trúc | Root đứng yên | 0.000 cm, 0.000 độ | <= 0,01 cm và 0,05 độ | Đạt | 0 |  |
| AS_Run | Cấu trúc | Độ dài xương so với SK | 0.000 cm | <= 0,05 cm (trừ pelvis, Sword_R, chain_back_*_01) | Đạt | 10 | foot_l |
| AS_Run | Cấu trúc | sha256 khớp anim_info | khớp | khớp | Đạt |  |  |
| AS_Run | Vòng lặp | Tư thế khung đầu = cuối | 0.00 (cm/độ) | <= 0.1, lỗi khi > 0.5 | Đạt | 20 | root |
| AS_Run | Vòng lặp | Vận tốc liên tục qua mối nối, vị trí | 1.07 lần | <= 1.2, lỗi khi > 1.6 | Đạt | 0 | spine_01: bước nhảy 1.36 cm/khung, lớn nhất trong clip 1.27 |
| AS_Run | Vòng lặp | Vận tốc liên tục qua mối nối, vị trí (váy, khăn, xích) | 1.08 lần | <= 1.2, lỗi khi > 1.6 | Đạt | 0 | skirt_l_02: bước nhảy 3.46 cm/khung, lớn nhất trong clip 3.21 |
| AS_Run | Vòng lặp | Vận tốc liên tục qua mối nối, góc | 1.04 lần | <= 1.2, lỗi khi > 1.6 | Đạt | 0 | spine_01: bước nhảy 7.71 độ/khung, lớn nhất trong clip 7.40 |
| AS_Run | Vòng lặp | Vận tốc liên tục qua mối nối, góc (váy, khăn, xích) | 1.20 lần | <= 1.2, lỗi khi > 1.6 | Cảnh báo | 0 | skirt_fl_01: bước nhảy 4.24 độ/khung, lớn nhất trong clip 3.53 |
| AS_Run | Chân | Trượt lúc đặt/nhấc chân trái (khung sát mép pha chạm) | 0.44 cm/khung | <= 3; gót và mũi chân lăn nên khung mép luôn có chút | Đạt | 4 |  |
| AS_Run | Chân | Trượt chân trái, cm/khung | 0.33 | <= 0.5, lỗi khi > 1 | Đạt | 3 | tốc độ 420 cm/s |
| AS_Run | Chân | Trôi cộng dồn một pha chạm, chân trái | 0.88 cm | <= 2, lỗi khi > 4 | Đạt | 4 |  |
| AS_Run | Chân | Trượt lúc đặt/nhấc chân phải (khung sát mép pha chạm) | 0.42 cm/khung | <= 3; gót và mũi chân lăn nên khung mép luôn có chút | Đạt | 14 |  |
| AS_Run | Chân | Trượt chân phải, cm/khung | 0.31 | <= 0.5, lỗi khi > 1 | Đạt | 13 | tốc độ 420 cm/s |
| AS_Run | Chân | Trôi cộng dồn một pha chạm, chân phải | 0.84 cm | <= 2, lỗi khi > 4 | Đạt | 14 |  |
| AS_Run | Chân | Tốc độ thật của chân trụ so với khai báo | 0.61 % | <= 5, lỗi khi > 12 | Đạt |  | đo được 417 cm/s, khai báo 420 |
| AS_Run | Chân | Đế giày lún sàn | 0.19 cm | <= 0.5, lỗi khi > 1 | Đạt | 5 |  |
| AS_Run | Chân | Pha cả hai chân rời đất | 6/21 khung, cao nhất 2.7 cm | clip này được phép bay | Tham khảo | 6 |  |
| AS_Run | Chân | Chân treo bất động trên không | 0 khung | < 4 khung liền (đứng yên, đế cao 1,5 đến 12 cm) | Đạt |  |  |
| AS_Run | Chân | Toàn thân dưới sàn (trừ vải) | 0.19 cm | <= 0.5, lỗi khi > 1 | Đạt | 5 |  |
| AS_Run | Khớp | Gối trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 8 | gập từ 16 đến 106 độ |
| AS_Run | Khớp | Gối trái lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 12 |  |
| AS_Run | Khớp | Gối trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_Run | Khớp | Khuỷu trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 3 | gập từ 98 đến 121 độ |
| AS_Run | Khớp | Khuỷu trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_Run | Khớp | Gối phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 18 | gập từ 16 đến 108 độ |
| AS_Run | Khớp | Gối phải lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 2 |  |
| AS_Run | Khớp | Gối phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_Run | Khớp | Khuỷu phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 12 | gập từ 49 đến 64 độ |
| AS_Run | Khớp | Khuỷu phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_Run | Giật | Khung nhảy, ngoài đoạn vung | 1.52 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Cảnh báo | 5 | calf_l nhảy 2.27 cm; 6 chỗ vượt; so với dải của 6 clip nguồn |
| AS_Run | Giật | Tốc độ quay khớp lớn nhất (thân, tay, chân) | 21 độ/khung | <= 45 (1350 độ/s) | Đạt | 0 | calf_r |
| AS_Run | Giật | Tốc độ quay ngón tay lớn nhất | 0 độ/khung | <= 45 | Đạt | 14 | index_02_r |
| AS_Run | Kiếm | Kiếm cắt thân và giáp | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Run | Kiếm | Kiếm cắt đầu, cổ | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Run | Kiếm | Lưỡi, chắn tay, đuôi kiếm cắt bàn tay phải | 0 | 0 | Đạt | 0.0 | hở nhỏ nhất 3.1 cm |
| AS_Run | Kiếm | Kiếm cắt cẳng tay phải | 0 | 0 | Đạt | 18.0 | hở nhỏ nhất 4.2 cm |
| AS_Run | Kiếm | Kiếm cắt váy | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Run | Kiếm | Kiếm cắt khăn | 0 | 0 | Đạt | 17.0 | hở nhỏ nhất 5.3 cm |
| AS_Run | Kiếm | Kiếm cắt tóc | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Run | Kiếm | Kiếm dưới sàn | 0.00 cm | <= 0.2, lỗi khi > 1 | Đạt | 10.0 | thấp nhất 55.7 cm |
| AS_Run | Kiếm | Tay ôm cán khi kiếm đang đi (góc ôm) | 330.00 độ | >= 240, lỗi khi < 200 | Đạt | 0.0 | xét khi mũi trên 1 m/s |
| AS_Run | Kiếm | Tay lún vào kiếm | 0.17 cm | <= 0.5, lỗi khi > 1 | Đạt | 0.0 | 95% đỉnh lún dưới 0.15 cm |
| AS_Run | Kiếm | Kiếm xoay/trượt trong bàn tay | 0.00 (độ, hoặc 5 x cm)/khung | <= 3, lỗi khi > 10 | Đạt | 13 | 0.0 độ, 0.00 cm |
| AS_Run | Giống nguồn | Hướng đoạn chân (trung vị, đoạn tệ nhất) | 15.4 độ | <= 12, lỗi khi > 20 | Tham khảo | 17 | thigh_l; xấu nhất 31 độ; nguồn Mixamo không phải nguồn của clip này; chỉ là đối chứng |
| AS_Run | Giống nguồn | Hướng đoạn tay trái | 28.1 độ | <= 15, lỗi khi > 28 | Tham khảo | 0 | lowerarm_l; xấu nhất 53 độ; nguồn Mixamo không phải nguồn của clip này; chỉ là đối chứng |
| AS_Run | Giống nguồn | Hướng đoạn tay phải (tay kiếm) | 38.8 độ | <= 15, lỗi khi > 28 | Tham khảo | 19 | lowerarm_r; xấu nhất 78 độ; nguồn Mixamo không phải nguồn của clip này; chỉ là đối chứng |
| AS_Run | Giống nguồn | Quay hông, ngực, đầu so với nguồn (trung vị) | 20.8 độ | <= 15, lỗi khi > 25 | Tham khảo | 1 | chest, pelvis 12, chest 21, head 5, foot_l 13, foot_r 17; nguồn Mixamo không phải nguồn của clip này; chỉ là đối chứng |
| AS_Run | Giống nguồn | Biên độ nhịp thân và chân, tỉ lệ tệ nhất | 2.82 lần | <= 1.35, lỗi khi > 1.8 | Tham khảo |  | hông nghiêng: clip 22.6, nguồn 8.0; hông nhấp nhô 3.9/8.8, hông xoay 18.0/9.9, hông nghiêng 22.6/8.0, ngực xoay 21.8/45.1, chân trái vươn 93.8/69.9, tay trái vung 29.9/52.6, chân phải vươn 94.3/69.9, tay phải vung 17.5/57.9; nguồn Mixamo không phải nguồn của clip này; chỉ là đối chứng |
| AS_Run | Giống nguồn | Lệch pha bước và nhịp hông | 4.0 khung | <= 1, lỗi khi > 2.5 | Tham khảo |  | hông nhấp nhô +4, chân trái vươn -1, chân phải vươn +0, hông xoay +8; nguồn Mixamo không phải nguồn của clip này; chỉ là đối chứng |
| AS_Slash | Cấu trúc | Cây xương | 74 xương, 1 gốc, 0 sai | 74 hoặc 142, 1 gốc, cha con như SK | Đạt |  |  |
| AS_Slash | Cấu trúc | fps và số khung | 30 fps, 45 khung | 30 fps, 45 khung | Đạt |  |  |
| AS_Slash | Cấu trúc | NaN | 0 | 0 khung | Đạt |  |  |
| AS_Slash | Cấu trúc | Scale xương | lệch 0.0000 | <= 0,002; định thức dương | Đạt | 31 | skirt_r_01 |
| AS_Slash | Cấu trúc | Root đứng yên | 0.000 cm, 0.000 độ | <= 0,01 cm và 0,05 độ | Đạt | 0 |  |
| AS_Slash | Cấu trúc | Độ dài xương so với SK | 0.000 cm | <= 0,05 cm (trừ pelvis, Sword_R, chain_back_*_01) | Đạt | 13 | foot_l |
| AS_Slash | Cấu trúc | sha256 khớp anim_info | khớp | khớp | Đạt |  |  |
| AS_Slash | Khung nối | Đầu nối AS_Idle khung 0, góc | 0.00 độ | <= 2, lỗi khi > 5 | Đạt | 0 | khai báo; lệch nhất: pinky_03_r 0.0, thumb_02_r 0.0, index_02_r 0.0 |
| AS_Slash | Khung nối | Đầu nối AS_Idle khung 0, vị trí | 0.00 cm | <= 1, lỗi khi > 3 | Đạt | 0 | ring_03_r |
| AS_Slash | Khung nối | Đầu nối AS_Idle khung 0, váy khăn xích | 0.00 độ | <= 6, lỗi khi > 15 | Đạt | 0 | skirt_r_03 |
| AS_Slash | Khung nối | Đầu nối AS_Idle, đổi vận tốc đột ngột | 1.63 cm/khung | <= 19.88 (gia tốc lớn nhất trong clip) và <= 3 | Đạt | 0 | lowerarm_r |
| AS_Slash | Khung nối | Cuối nối AS_Idle khung 0, góc | 0.00 độ | <= 2, lỗi khi > 5 | Đạt | 45 | khai báo; lệch nhất: pinky_03_r 0.0, thumb_02_r 0.0, index_02_r 0.0 |
| AS_Slash | Khung nối | Cuối nối AS_Idle khung 0, vị trí | 0.00 cm | <= 1, lỗi khi > 3 | Đạt | 45 | Sword_R |
| AS_Slash | Khung nối | Cuối nối AS_Idle khung 0, váy khăn xích | 0.00 độ | <= 6, lỗi khi > 15 | Đạt | 45 | skirt_r_03 |
| AS_Slash | Khung nối | Cuối nối AS_Idle, đổi vận tốc đột ngột | 1.69 cm/khung | <= 19.88 (gia tốc lớn nhất trong clip) và <= 3 | Đạt | 45 | lowerarm_r |
| AS_Slash | Chân | Trượt lúc đặt/nhấc chân trái (khung sát mép pha chạm) | 0.05 cm/khung | <= 3; gót và mũi chân lăn nên khung mép luôn có chút | Đạt | 17 |  |
| AS_Slash | Chân | Trượt chân trái, cm/khung | 0.01 | <= 0.5, lỗi khi > 1 | Đạt | 18 | tốc độ 0 cm/s |
| AS_Slash | Chân | Trôi cộng dồn một pha chạm, chân trái | 0.08 cm | <= 2, lỗi khi > 4 | Đạt | 28 |  |
| AS_Slash | Chân | Trượt chân phải, cm/khung | 0.76 | <= 0.5, lỗi khi > 1 | Cảnh báo | 21 | tốc độ 0 cm/s |
| AS_Slash | Chân | Trôi cộng dồn một pha chạm, chân phải | 0.36 cm | <= 2, lỗi khi > 4 | Đạt | 44 |  |
| AS_Slash | Chân | Đế giày lún sàn | 0.38 cm | <= 0.5, lỗi khi > 1 | Đạt | 28 |  |
| AS_Slash | Chân | Lơ lửng: chân thấp nhất cách sàn | 0.00 cm | <= 1, lỗi khi > 2 | Đạt | 14 |  |
| AS_Slash | Chân | Chân treo bất động trên không | 0 khung | < 4 khung liền (đứng yên, đế cao 1,5 đến 12 cm) | Đạt |  |  |
| AS_Slash | Chân | Toàn thân dưới sàn (trừ vải) | 0.38 cm | <= 0.5, lỗi khi > 1 | Đạt | 28 |  |
| AS_Slash | Khớp | Gối trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 42 | gập từ 8 đến 61 độ |
| AS_Slash | Khớp | Gối trái lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 33 |  |
| AS_Slash | Khớp | Gối trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_Slash | Khớp | Khuỷu trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 0 | gập từ 24 đến 64 độ |
| AS_Slash | Khớp | Khuỷu trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_Slash | Khớp | Gối phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 42 | gập từ 30 đến 60 độ |
| AS_Slash | Khớp | Gối phải lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 18 |  |
| AS_Slash | Khớp | Gối phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_Slash | Khớp | Khuỷu phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 9 | gập từ 21 đến 130 độ |
| AS_Slash | Khớp | Khuỷu phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_Slash | Giật | Khung nhảy, ngoài đoạn vung | 1.01 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | 37 | hand_r nhảy 5.35 cm; 0 chỗ vượt; so với dải của 6 clip nguồn |
| AS_Slash | Giật | Khung nhảy, trong đoạn vung | 1.92 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Lỗi | 16 | lowerarm_r nhảy 8.08 cm; 3 chỗ vượt; so với dải của 6 clip nguồn |
| AS_Slash | Giật | Tốc độ quay khớp lớn nhất (thân, tay, chân) | 41 độ/khung | <= 45 (1350 độ/s) | Đạt | 15 | upperarm_r |
| AS_Slash | Giật | Tốc độ quay ngón tay lớn nhất | 43 độ/khung | <= 45 | Đạt | 41 | middle_01_r |
| AS_Slash | Kiếm | Khung mũi nhanh nhất so với notify | 0.00 khung | <= 1, lỗi khi > 2 | Đạt | 22 | đo được khung 22 (31.9 m/s), khai báo 22 |
| AS_Slash | Kiếm | Cạnh chém đi trước, tại khung nhanh nhất | 10.66 độ | <= 25, lỗi khi > 45 | Đạt | 22 | góc giữa hướng bay của lưỡi và cạnh +-X |
| AS_Slash | Kiếm | Cạnh chém đi trước, trung vị cửa sổ vung | 10.11 độ | <= 30, lỗi khi > 45 | Đạt | 23 | khung 20 đến 24, xấu nhất 13 độ |
| AS_Slash | Kiếm | Kiếm cắt thân và giáp | 0 | 0 | Đạt | 26.0 | hở nhỏ nhất 1.5 cm |
| AS_Slash | Kiếm | Kiếm cắt đầu, cổ | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Slash | Kiếm | Lưỡi, chắn tay, đuôi kiếm cắt bàn tay phải | 0 | 0 | Đạt | 4.0 | hở nhỏ nhất 0.3 cm |
| AS_Slash | Kiếm | Kiếm cắt cẳng tay phải | 0 | 0 | Đạt | 29.0 | hở nhỏ nhất 1.9 cm |
| AS_Slash | Kiếm | Kiếm cắt váy | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Slash | Kiếm | Kiếm cắt khăn | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Slash | Kiếm | Kiếm cắt tóc | 0 | 0 | Đạt | 16.0 | hở nhỏ nhất 3.9 cm |
| AS_Slash | Kiếm | Kiếm dưới sàn | 0.00 cm | <= 0.2, lỗi khi > 1 | Đạt | 0.0 | thấp nhất 0.4 cm |
| AS_Slash | Kiếm | Tay ôm cán khi kiếm đang đi (góc ôm) | 330.00 độ | >= 240, lỗi khi < 200 | Đạt | 8.0 | xét khi mũi trên 1 m/s |
| AS_Slash | Kiếm | Tay không nắm quanh cán | 8/163 mẫu, tay cách kiếm tối đa 0.5 cm | <= 1 cm (tay đặt trên đuôi kiếm khi chống) | Đạt | 1.0 |  |
| AS_Slash | Kiếm | Tay lún vào kiếm | 0.21 cm | <= 0.5, lỗi khi > 1 | Đạt | 5.0 | 95% đỉnh lún dưới 0.19 cm |
| AS_Slash | Kiếm | Kiếm xoay/trượt trong bàn tay lúc vung | 0.00 (độ, hoặc 5 x cm)/khung | <= 3, lỗi khi > 10 | Đạt | 13 | 0.0 độ, 0.00 cm |
| AS_Slash | Kiếm | Đổi chỗ nắm ngoài đoạn vung | 41 độ/khung, 17.3 cm/khung | <= 20 độ và 4 cm mỗi khung | Cảnh báo | 2 |  |
| AS_Slash | Giống nguồn | Hướng đoạn chân (trung vị, đoạn tệ nhất) | 26.3 độ | <= 12, lỗi khi > 20 | Tham khảo | 7 | calf_r; xấu nhất 48 độ; nguồn Mixamo không phải nguồn của clip này; chỉ là đối chứng |
| AS_Slash | Giống nguồn | Hướng đoạn tay trái | 41.7 độ | <= 15, lỗi khi > 28 | Tham khảo | 26 | upperarm_l; xấu nhất 57 độ; nguồn Mixamo không phải nguồn của clip này; chỉ là đối chứng |
| AS_Slash | Giống nguồn | Hướng đoạn tay phải (tay kiếm) | 73.6 độ | <= 15, lỗi khi > 28 | Tham khảo | 12 | lowerarm_r; xấu nhất 156 độ; nguồn Mixamo không phải nguồn của clip này; chỉ là đối chứng |
| AS_Slash | Giống nguồn | Quay hông, ngực, đầu so với nguồn (trung vị) | 32.0 độ | <= 15, lỗi khi > 25 | Tham khảo | 14 | head, pelvis 29, chest 30, head 32, foot_l 35, foot_r 36; nguồn Mixamo không phải nguồn của clip này; chỉ là đối chứng |
| AS_Slash | Giống nguồn | Biên độ nhịp thân và chân, tỉ lệ tệ nhất | 5.90 lần | <= 1.35, lỗi khi > 1.8 | Tham khảo |  | chân phải vươn: clip 14.1, nguồn 83.4; hông nhấp nhô 8.6/12.8, hông xoay 58.8/78.7, hông nghiêng 6.4/15.7, ngực xoay 71.5/107.0, chân trái vươn 29.9/33.6, tay trái vung 47.9/67.8, chân phải vươn 14.1/83.4, tay phải vung 67.6/84.2; nguồn Mixamo không phải nguồn của clip này; chỉ là đối chứng |
| AS_SlashMove | Cấu trúc | Cây xương | 74 xương, 1 gốc, 0 sai | 74 hoặc 142, 1 gốc, cha con như SK | Đạt |  |  |
| AS_SlashMove | Cấu trúc | fps và số khung | 30 fps, 32 khung | 30 fps, 32 khung | Đạt |  |  |
| AS_SlashMove | Cấu trúc | NaN | 0 | 0 khung | Đạt |  |  |
| AS_SlashMove | Cấu trúc | Scale xương | lệch 0.0000 | <= 0,002; định thức dương | Đạt | 0 | ball_r |
| AS_SlashMove | Cấu trúc | Root đứng yên | 0.000 cm, 0.000 độ | <= 0,01 cm và 0,05 độ | Đạt | 0 |  |
| AS_SlashMove | Cấu trúc | Độ dài xương so với SK | 0.001 cm | <= 0,05 cm (trừ pelvis, Sword_R, chain_back_*_01) | Đạt | 8 | foot_r |
| AS_SlashMove | Cấu trúc | sha256 khớp anim_info | khớp | khớp | Đạt |  |  |
| AS_SlashMove | Khung nối | Đầu nối AS_Walk khung 0, góc | 0.00 độ | <= 2, lỗi khi > 5 | Đạt | 0 | khai báo; lệch nhất: pinky_03_l 0.0, ring_03_l 0.0, ring_03_r 0.0 |
| AS_SlashMove | Khung nối | Đầu nối AS_Walk khung 0, vị trí | 0.00 cm | <= 1, lỗi khi > 3 | Đạt | 0 | Sword_R |
| AS_SlashMove | Khung nối | Đầu nối AS_Walk khung 0, váy khăn xích | 0.00 độ | <= 6, lỗi khi > 15 | Đạt | 0 | skirt_fl_03 |
| AS_SlashMove | Khung nối | Đầu nối AS_Walk, đổi vận tốc đột ngột | 5.73 cm/khung | <= 19.76 (gia tốc lớn nhất trong clip) và <= 3 | Cảnh báo | 0 | ball_r |
| AS_SlashMove | Khung nối | Cuối nối AS_Walk khung 0, góc | 0.00 độ | <= 2, lỗi khi > 5 | Đạt | 32 | khai báo; lệch nhất: pinky_03_l 0.0, ring_03_l 0.0, ring_03_r 0.0 |
| AS_SlashMove | Khung nối | Cuối nối AS_Walk khung 0, vị trí | 0.00 cm | <= 1, lỗi khi > 3 | Đạt | 32 | Sword_R |
| AS_SlashMove | Khung nối | Cuối nối AS_Walk khung 0, váy khăn xích | 0.00 độ | <= 6, lỗi khi > 15 | Đạt | 32 | skirt_fl_03 |
| AS_SlashMove | Khung nối | Cuối nối AS_Walk, đổi vận tốc đột ngột | 5.75 cm/khung | <= 19.76 (gia tốc lớn nhất trong clip) và <= 3 | Cảnh báo | 32 | ball_r |
| AS_SlashMove | Chân | Trượt chân trái, cm/khung | 0.06 | <= 0.5, lỗi khi > 1 | Đạt | 1 | tốc độ 0 cm/s |
| AS_SlashMove | Chân | Trôi cộng dồn một pha chạm, chân trái | 0.01 cm | <= 2, lỗi khi > 4 | Đạt | 31 |  |
| AS_SlashMove | Chân | Trượt chân phải, cm/khung | 0.13 | <= 0.5, lỗi khi > 1 | Đạt | 10 | tốc độ 0 cm/s |
| AS_SlashMove | Chân | Trôi cộng dồn một pha chạm, chân phải | 0.00 cm | <= 2, lỗi khi > 4 | Đạt | 31 |  |
| AS_SlashMove | Chân | Đế giày lún sàn | 0.34 cm | <= 0.5, lỗi khi > 1 | Đạt | 21 |  |
| AS_SlashMove | Chân | Lơ lửng: chân thấp nhất cách sàn | 0.00 cm | <= 1, lỗi khi > 2 | Đạt | 8 |  |
| AS_SlashMove | Chân | Chân treo bất động trên không | 0 khung | < 4 khung liền (đứng yên, đế cao 1,5 đến 12 cm) | Đạt |  |  |
| AS_SlashMove | Chân | Toàn thân dưới sàn (trừ vải) | 0.34 cm | <= 0.5, lỗi khi > 1 | Đạt | 21 |  |
| AS_SlashMove | Khớp | Gối trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 4 | gập từ 27 đến 58 độ |
| AS_SlashMove | Khớp | Gối trái lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 19 |  |
| AS_SlashMove | Khớp | Gối trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_SlashMove | Khớp | Khuỷu trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 0 | gập từ 21 đến 64 độ |
| AS_SlashMove | Khớp | Khuỷu trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_SlashMove | Khớp | Gối phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 0 | gập từ 35 đến 55 độ |
| AS_SlashMove | Khớp | Gối phải lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 11 |  |
| AS_SlashMove | Khớp | Gối phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_SlashMove | Khớp | Khuỷu phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 24 | gập từ 44 đến 133 độ |
| AS_SlashMove | Khớp | Khuỷu phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_SlashMove | Giật | Khung nhảy, ngoài đoạn vung | 0.20 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | 21 | mui_kiem nhảy 2.54 cm; 0 chỗ vượt; so với dải của 6 clip nguồn |
| AS_SlashMove | Giật | Khung nhảy, trong đoạn vung | 1.01 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | 15 | mui_kiem nhảy 13.11 cm; 0 chỗ vượt; so với dải của 6 clip nguồn |
| AS_SlashMove | Giật | Tốc độ quay khớp lớn nhất (thân, tay, chân) | 27 độ/khung | <= 45 (1350 độ/s) | Đạt | 8 | upperarm_r |
| AS_SlashMove | Giật | Tốc độ quay ngón tay lớn nhất | 2 độ/khung | <= 45 | Đạt | 5 | pinky_03_l |
| AS_SlashMove | Kiếm | Khung mũi nhanh nhất so với notify | 0.00 khung | <= 1, lỗi khi > 2 | Đạt | 15 | đo được khung 15 (31.8 m/s), khai báo 15 |
| AS_SlashMove | Kiếm | Cạnh chém đi trước, tại khung nhanh nhất | 10.68 độ | <= 25, lỗi khi > 45 | Đạt | 15 | góc giữa hướng bay của lưỡi và cạnh +-X |
| AS_SlashMove | Kiếm | Cạnh chém đi trước, trung vị cửa sổ vung | 10.17 độ | <= 30, lỗi khi > 45 | Đạt | 16 | khung 13 đến 17, xấu nhất 13 độ |
| AS_SlashMove | Kiếm | Kiếm cắt thân và giáp | 0 | 0 | Đạt | 7.75 | hở nhỏ nhất 1.3 cm |
| AS_SlashMove | Kiếm | Kiếm cắt đầu, cổ | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_SlashMove | Kiếm | Lưỡi, chắn tay, đuôi kiếm cắt bàn tay phải | 0 | 0 | Đạt | 0.0 | hở nhỏ nhất 3.1 cm |
| AS_SlashMove | Kiếm | Kiếm cắt cẳng tay phải | 0 | 0 | Đạt | 20.0 | hở nhỏ nhất 2.5 cm |
| AS_SlashMove | Kiếm | Kiếm cắt váy | 0 | 0 | Đạt | 27.67 | hở nhỏ nhất 4.4 cm |
| AS_SlashMove | Kiếm | Kiếm cắt khăn | 0 | 0 | Đạt | 27.67 | hở nhỏ nhất 4.5 cm |
| AS_SlashMove | Kiếm | Kiếm cắt tóc | 0 | 0 | Đạt | 9.0 | hở nhỏ nhất 3.9 cm |
| AS_SlashMove | Kiếm | Kiếm dưới sàn | 0.00 cm | <= 0.2, lỗi khi > 1 | Đạt | 0.0 | thấp nhất 27.5 cm |
| AS_SlashMove | Kiếm | Tay ôm cán khi kiếm đang đi (góc ôm) | 330.00 độ | >= 240, lỗi khi < 200 | Đạt | 0.0 | xét khi mũi trên 1 m/s |
| AS_SlashMove | Kiếm | Tay lún vào kiếm | 0.17 cm | <= 0.5, lỗi khi > 1 | Đạt | 0.33 | 95% đỉnh lún dưới 0.15 cm |
| AS_SlashMove | Kiếm | Kiếm xoay/trượt trong bàn tay lúc vung | 0.00 (độ, hoặc 5 x cm)/khung | <= 3, lỗi khi > 10 | Đạt | 14 | 0.0 độ, 0.00 cm |
| AS_SlashMove | Kiếm | Đổi chỗ nắm ngoài đoạn vung | 0 độ/khung, 0.0 cm/khung | <= 20 độ và 4 cm mỗi khung | Đạt | 30 |  |
| AS_SlashMove | Giống nguồn | Hướng đoạn chân (trung vị, đoạn tệ nhất) | 37.6 độ | <= 12, lỗi khi > 20 | Tham khảo | 30 | thigh_r; xấu nhất 60 độ; nguồn Mixamo không phải nguồn của clip này; chỉ là đối chứng |
| AS_SlashMove | Giống nguồn | Hướng đoạn tay trái | 52.7 độ | <= 15, lỗi khi > 28 | Tham khảo | 0 | lowerarm_l; xấu nhất 92 độ; nguồn Mixamo không phải nguồn của clip này; chỉ là đối chứng |
| AS_SlashMove | Giống nguồn | Hướng đoạn tay phải (tay kiếm) | 56.8 độ | <= 15, lỗi khi > 28 | Tham khảo | 32 | lowerarm_r; xấu nhất 160 độ; nguồn Mixamo không phải nguồn của clip này; chỉ là đối chứng |
| AS_SlashMove | Giống nguồn | Quay hông, ngực, đầu so với nguồn (trung vị) | 25.7 độ | <= 15, lỗi khi > 25 | Tham khảo | 32 | chest, pelvis 19, chest 26, head 12, foot_l 37, foot_r 81; nguồn Mixamo không phải nguồn của clip này; chỉ là đối chứng |
| AS_SlashMove | Giống nguồn | Biên độ nhịp thân và chân, tỉ lệ tệ nhất | 7.09 lần | <= 1.35, lỗi khi > 1.8 | Tham khảo |  | chân phải vươn: clip 11.8, nguồn 83.7; hông nhấp nhô 4.3/3.3, hông xoay 46.6/99.3, hông nghiêng 9.8/5.8, ngực xoay 66.0/112.2, chân trái vươn 17.0/33.6, tay trái vung 50.2/62.8, chân phải vươn 11.8/83.7, tay phải vung 67.6/58.3; nguồn Mixamo không phải nguồn của clip này; chỉ là đối chứng |
| AS_SlashMove_R | Cấu trúc | Cây xương | 74 xương, 1 gốc, 0 sai | 74 hoặc 142, 1 gốc, cha con như SK | Đạt |  |  |
| AS_SlashMove_R | Cấu trúc | fps và số khung | 30 fps, 32 khung | 30 fps, 32 khung | Đạt |  |  |
| AS_SlashMove_R | Cấu trúc | NaN | 0 | 0 khung | Đạt |  |  |
| AS_SlashMove_R | Cấu trúc | Scale xương | lệch 0.0000 | <= 0,002; định thức dương | Đạt | 10 | skirt_r_02 |
| AS_SlashMove_R | Cấu trúc | Root đứng yên | 0.000 cm, 0.000 độ | <= 0,01 cm và 0,05 độ | Đạt | 0 |  |
| AS_SlashMove_R | Cấu trúc | Độ dài xương so với SK | 0.000 cm | <= 0,05 cm (trừ pelvis, Sword_R, chain_back_*_01) | Đạt | 13 | calf_r |
| AS_SlashMove_R | Cấu trúc | sha256 khớp anim_info | khớp | khớp | Đạt |  |  |
| AS_SlashMove_R | Khung nối | Đầu nối AS_Walk khung 13, góc | 0.00 độ | <= 2, lỗi khi > 5 | Đạt | 0 | khai báo; lệch nhất: thumb_03_l 0.0, ball_r 0.0, thumb_02_l 0.0 |
| AS_SlashMove_R | Khung nối | Đầu nối AS_Walk khung 13, vị trí | 0.00 cm | <= 1, lỗi khi > 3 | Đạt | 0 | ball_r |
| AS_SlashMove_R | Khung nối | Đầu nối AS_Walk khung 13, váy khăn xích | 0.00 độ | <= 6, lỗi khi > 15 | Đạt | 0 | skirt_r_03 |
| AS_SlashMove_R | Khung nối | Đầu nối AS_Walk, đổi vận tốc đột ngột | 5.74 cm/khung | <= 19.80 (gia tốc lớn nhất trong clip) và <= 3 | Cảnh báo | 0 | ball_l |
| AS_SlashMove_R | Khung nối | Cuối nối AS_Walk khung 13, góc | 0.00 độ | <= 2, lỗi khi > 5 | Đạt | 32 | khai báo; lệch nhất: thumb_03_l 0.0, ball_r 0.0, thumb_02_l 0.0 |
| AS_SlashMove_R | Khung nối | Cuối nối AS_Walk khung 13, vị trí | 0.00 cm | <= 1, lỗi khi > 3 | Đạt | 32 | ball_r |
| AS_SlashMove_R | Khung nối | Cuối nối AS_Walk khung 13, váy khăn xích | 0.00 độ | <= 6, lỗi khi > 15 | Đạt | 32 | skirt_r_03 |
| AS_SlashMove_R | Khung nối | Cuối nối AS_Walk, đổi vận tốc đột ngột | 5.72 cm/khung | <= 19.80 (gia tốc lớn nhất trong clip) và <= 3 | Cảnh báo | 32 | ball_l |
| AS_SlashMove_R | Chân | Trượt chân trái, cm/khung | 0.12 | <= 0.5, lỗi khi > 1 | Đạt | 10 | tốc độ 0 cm/s |
| AS_SlashMove_R | Chân | Trôi cộng dồn một pha chạm, chân trái | 0.00 cm | <= 2, lỗi khi > 4 | Đạt | 31 |  |
| AS_SlashMove_R | Chân | Trượt chân phải, cm/khung | 0.05 | <= 0.5, lỗi khi > 1 | Đạt | 1 | tốc độ 0 cm/s |
| AS_SlashMove_R | Chân | Trôi cộng dồn một pha chạm, chân phải | 0.01 cm | <= 2, lỗi khi > 4 | Đạt | 31 |  |
| AS_SlashMove_R | Chân | Đế giày lún sàn | 0.34 cm | <= 0.5, lỗi khi > 1 | Đạt | 17 |  |
| AS_SlashMove_R | Chân | Lơ lửng: chân thấp nhất cách sàn | 0.00 cm | <= 1, lỗi khi > 2 | Đạt | 8 |  |
| AS_SlashMove_R | Chân | Chân treo bất động trên không | 0 khung | < 4 khung liền (đứng yên, đế cao 1,5 đến 12 cm) | Đạt |  |  |
| AS_SlashMove_R | Chân | Toàn thân dưới sàn (trừ vải) | 0.34 cm | <= 0.5, lỗi khi > 1 | Đạt | 17 |  |
| AS_SlashMove_R | Khớp | Gối trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 14 | gập từ 21 đến 43 độ |
| AS_SlashMove_R | Khớp | Gối trái lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 1 |  |
| AS_SlashMove_R | Khớp | Gối trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_SlashMove_R | Khớp | Khuỷu trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 0 | gập từ 36 đến 64 độ |
| AS_SlashMove_R | Khớp | Khuỷu trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_SlashMove_R | Khớp | Gối phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 9 | gập từ 14 đến 50 độ |
| AS_SlashMove_R | Khớp | Gối phải lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 19 |  |
| AS_SlashMove_R | Khớp | Gối phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_SlashMove_R | Khớp | Khuỷu phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 20 | gập từ 44 đến 133 độ |
| AS_SlashMove_R | Khớp | Khuỷu phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_SlashMove_R | Giật | Khung nhảy, ngoài đoạn vung | 0.23 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | 30 | hand_r nhảy 1.22 cm; 0 chỗ vượt; so với dải của 6 clip nguồn |
| AS_SlashMove_R | Giật | Khung nhảy, trong đoạn vung | 1.01 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Đạt | 15 | mui_kiem nhảy 13.12 cm; 0 chỗ vượt; so với dải của 6 clip nguồn |
| AS_SlashMove_R | Giật | Tốc độ quay khớp lớn nhất (thân, tay, chân) | 26 độ/khung | <= 45 (1350 độ/s) | Đạt | 8 | upperarm_r |
| AS_SlashMove_R | Giật | Tốc độ quay ngón tay lớn nhất | 2 độ/khung | <= 45 | Đạt | 4 | pinky_03_l |
| AS_SlashMove_R | Kiếm | Khung mũi nhanh nhất so với notify | 0.00 khung | <= 1, lỗi khi > 2 | Đạt | 15 | đo được khung 15 (31.7 m/s), khai báo 15 |
| AS_SlashMove_R | Kiếm | Cạnh chém đi trước, tại khung nhanh nhất | 10.70 độ | <= 25, lỗi khi > 45 | Đạt | 15 | góc giữa hướng bay của lưỡi và cạnh +-X |
| AS_SlashMove_R | Kiếm | Cạnh chém đi trước, trung vị cửa sổ vung | 10.17 độ | <= 30, lỗi khi > 45 | Đạt | 16 | khung 13 đến 17, xấu nhất 13 độ |
| AS_SlashMove_R | Kiếm | Kiếm cắt thân và giáp | 0 | 0 | Đạt | 19.0 | hở nhỏ nhất 1.5 cm |
| AS_SlashMove_R | Kiếm | Kiếm cắt đầu, cổ | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_SlashMove_R | Kiếm | Lưỡi, chắn tay, đuôi kiếm cắt bàn tay phải | 0 | 0 | Đạt | 0.0 | hở nhỏ nhất 3.1 cm |
| AS_SlashMove_R | Kiếm | Kiếm cắt cẳng tay phải | 0 | 0 | Đạt | 20.0 | hở nhỏ nhất 2.5 cm |
| AS_SlashMove_R | Kiếm | Kiếm cắt váy | 0 | 0 | Đạt | 27.67 | hở nhỏ nhất 4.8 cm |
| AS_SlashMove_R | Kiếm | Kiếm cắt khăn | 0 | 0 | Đạt | 30.0 | hở nhỏ nhất 3.1 cm |
| AS_SlashMove_R | Kiếm | Kiếm cắt tóc | 0 | 0 | Đạt | 9.0 | hở nhỏ nhất 3.9 cm |
| AS_SlashMove_R | Kiếm | Kiếm dưới sàn | 0.00 cm | <= 0.2, lỗi khi > 1 | Đạt | 0.0 | thấp nhất 25.4 cm |
| AS_SlashMove_R | Kiếm | Tay ôm cán khi kiếm đang đi (góc ôm) | 330.00 độ | >= 240, lỗi khi < 200 | Đạt | 0.0 | xét khi mũi trên 1 m/s |
| AS_SlashMove_R | Kiếm | Tay lún vào kiếm | 0.17 cm | <= 0.5, lỗi khi > 1 | Đạt | 0.0 | 95% đỉnh lún dưới 0.15 cm |
| AS_SlashMove_R | Kiếm | Kiếm xoay/trượt trong bàn tay lúc vung | 0.00 (độ, hoặc 5 x cm)/khung | <= 3, lỗi khi > 10 | Đạt | 7 | 0.0 độ, 0.00 cm |
| AS_SlashMove_R | Kiếm | Đổi chỗ nắm ngoài đoạn vung | 0 độ/khung, 0.0 cm/khung | <= 20 độ và 4 cm mỗi khung | Đạt | 25 |  |
| AS_SlashMove_R | Giống nguồn | So với clip nguồn | - |  | Chưa đo |  | không có clip nguồn tương ứng |
| AS_Walk | Cấu trúc | Cây xương | 74 xương, 1 gốc, 0 sai | 74 hoặc 142, 1 gốc, cha con như SK | Đạt |  |  |
| AS_Walk | Cấu trúc | fps và số khung | 30 fps, 26 khung | 30 fps, 26 khung | Đạt |  |  |
| AS_Walk | Cấu trúc | NaN | 0 | 0 khung | Đạt |  |  |
| AS_Walk | Cấu trúc | Scale xương | lệch 0.0000 | <= 0,002; định thức dương | Đạt | 21 | ball_r |
| AS_Walk | Cấu trúc | Root đứng yên | 0.000 cm, 0.000 độ | <= 0,01 cm và 0,05 độ | Đạt | 0 |  |
| AS_Walk | Cấu trúc | Độ dài xương so với SK | 0.000 cm | <= 0,05 cm (trừ pelvis, Sword_R, chain_back_*_01) | Đạt | 5 | calf_r |
| AS_Walk | Cấu trúc | sha256 khớp anim_info | khớp | khớp | Đạt |  |  |
| AS_Walk | Vòng lặp | Tư thế khung đầu = cuối | 0.00 (cm/độ) | <= 0.1, lỗi khi > 0.5 | Đạt | 26 | root |
| AS_Walk | Vòng lặp | Vận tốc liên tục qua mối nối, vị trí | 0.95 lần | <= 1.2, lỗi khi > 1.6 | Đạt | 0 | index_02_r: bước nhảy 0.64 cm/khung, lớn nhất trong clip 0.67 |
| AS_Walk | Vòng lặp | Vận tốc liên tục qua mối nối, vị trí (váy, khăn, xích) | 0.73 lần | <= 1.2, lỗi khi > 1.6 | Đạt | 0 | skirt_b_02: bước nhảy 0.71 cm/khung, lớn nhất trong clip 0.97 |
| AS_Walk | Vòng lặp | Vận tốc liên tục qua mối nối, góc | 0.82 lần | <= 1.2, lỗi khi > 1.6 | Đạt | 0 | hand_r: bước nhảy 2.08 độ/khung, lớn nhất trong clip 2.54 |
| AS_Walk | Vòng lặp | Vận tốc liên tục qua mối nối, góc (váy, khăn, xích) | 1.21 lần | <= 1.2, lỗi khi > 1.6 | Cảnh báo | 0 | cape_04: bước nhảy 3.85 độ/khung, lớn nhất trong clip 3.17 |
| AS_Walk | Chân | Trượt lúc đặt/nhấc chân trái (khung sát mép pha chạm) | 0.24 cm/khung | <= 3; gót và mũi chân lăn nên khung mép luôn có chút | Đạt | 14 |  |
| AS_Walk | Chân | Trượt chân trái, cm/khung | 0.28 | <= 0.5, lỗi khi > 1 | Đạt | 13 | tốc độ 180 cm/s |
| AS_Walk | Chân | Trôi cộng dồn một pha chạm, chân trái | 1.35 cm | <= 2, lỗi khi > 4 | Đạt | 14 |  |
| AS_Walk | Chân | Trượt lúc đặt/nhấc chân phải (khung sát mép pha chạm) | 0.23 cm/khung | <= 3; gót và mũi chân lăn nên khung mép luôn có chút | Đạt | 1 |  |
| AS_Walk | Chân | Trượt chân phải, cm/khung | 0.26 | <= 0.5, lỗi khi > 1 | Đạt | 25 | tốc độ 180 cm/s |
| AS_Walk | Chân | Trôi cộng dồn một pha chạm, chân phải | 0.80 cm | <= 2, lỗi khi > 4 | Đạt | 25 |  |
| AS_Walk | Chân | Tốc độ thật của chân trụ so với khai báo | 0.94 % | <= 5, lỗi khi > 12 | Đạt |  | đo được 178 cm/s, khai báo 180 |
| AS_Walk | Chân | Đế giày lún sàn | 0.45 cm | <= 0.5, lỗi khi > 1 | Đạt | 2 |  |
| AS_Walk | Chân | Lơ lửng: chân thấp nhất cách sàn | 0.07 cm | <= 1, lỗi khi > 2 | Đạt | 3 |  |
| AS_Walk | Chân | Chân treo bất động trên không | 0 khung | < 4 khung liền (đứng yên, đế cao 1,5 đến 12 cm) | Đạt |  |  |
| AS_Walk | Chân | Toàn thân dưới sàn (trừ vải) | 0.45 cm | <= 0.5, lỗi khi > 1 | Đạt | 2 |  |
| AS_Walk | Khớp | Gối trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 15 | gập từ 15 đến 56 độ |
| AS_Walk | Khớp | Gối trái lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 21 |  |
| AS_Walk | Khớp | Gối trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_Walk | Khớp | Khuỷu trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 5 | gập từ 16 đến 40 độ |
| AS_Walk | Khớp | Khuỷu trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_Walk | Khớp | Gối phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 2 | gập từ 15 đến 55 độ |
| AS_Walk | Khớp | Gối phải lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 7 |  |
| AS_Walk | Khớp | Gối phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_Walk | Khớp | Khuỷu phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 7 | gập từ 26 đến 57 độ |
| AS_Walk | Khớp | Khuỷu phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_Walk | Giật | Khung nhảy, ngoài đoạn vung | 1.97 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Lỗi | 2 | calf_r nhảy 2.96 cm; 13 chỗ vượt; so với dải của 6 clip nguồn |
| AS_Walk | Giật | Tốc độ quay khớp lớn nhất (thân, tay, chân) | 16 độ/khung | <= 45 (1350 độ/s) | Đạt | 4 | ball_r |
| AS_Walk | Giật | Tốc độ quay ngón tay lớn nhất | 0 độ/khung | <= 45 | Đạt | 19 | index_02_r |
| AS_Walk | Kiếm | Kiếm cắt thân và giáp | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Walk | Kiếm | Kiếm cắt đầu, cổ | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Walk | Kiếm | Lưỡi, chắn tay, đuôi kiếm cắt bàn tay phải | 0 | 0 | Đạt | 0.0 | hở nhỏ nhất 3.1 cm |
| AS_Walk | Kiếm | Kiếm cắt cẳng tay phải | 0 | 0 | Đạt | 0.0 | hở nhỏ nhất 3.4 cm |
| AS_Walk | Kiếm | Kiếm cắt váy | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Walk | Kiếm | Kiếm cắt khăn | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Walk | Kiếm | Kiếm cắt tóc | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_Walk | Kiếm | Kiếm dưới sàn | 0.00 cm | <= 0.2, lỗi khi > 1 | Đạt | 20.0 | thấp nhất 20.9 cm |
| AS_Walk | Kiếm | Tay ôm cán khi kiếm đang đi (góc ôm) | 330.00 độ | >= 240, lỗi khi < 200 | Đạt | 0.0 | xét khi mũi trên 1 m/s |
| AS_Walk | Kiếm | Tay lún vào kiếm | 0.17 cm | <= 0.5, lỗi khi > 1 | Đạt | 0.0 | 95% đỉnh lún dưới 0.15 cm |
| AS_Walk | Kiếm | Kiếm xoay/trượt trong bàn tay | 0.00 (độ, hoặc 5 x cm)/khung | <= 3, lỗi khi > 10 | Đạt | 11 | 0.0 độ, 0.00 cm |
| AS_Walk | Giống nguồn | Hướng đoạn chân (trung vị, đoạn tệ nhất) | 8.9 độ | <= 12, lỗi khi > 20 | Tham khảo | 16 | calf_r; xấu nhất 11 độ; nguồn Mixamo không phải nguồn của clip này; chỉ là đối chứng |
| AS_Walk | Giống nguồn | Hướng đoạn tay trái | 10.7 độ | <= 15, lỗi khi > 28 | Tham khảo | 3 | upperarm_l; xấu nhất 15 độ; nguồn Mixamo không phải nguồn của clip này; chỉ là đối chứng |
| AS_Walk | Giống nguồn | Hướng đoạn tay phải (tay kiếm) | 26.2 độ | <= 15, lỗi khi > 28 | Tham khảo | 15 | upperarm_r; xấu nhất 35 độ; nguồn Mixamo không phải nguồn của clip này; chỉ là đối chứng |
| AS_Walk | Giống nguồn | Quay hông, ngực, đầu so với nguồn (trung vị) | 8.6 độ | <= 15, lỗi khi > 25 | Tham khảo | 13 | head, pelvis 7, chest 5, head 9, foot_l 10, foot_r 15; nguồn Mixamo không phải nguồn của clip này; chỉ là đối chứng |
| AS_Walk | Giống nguồn | Biên độ nhịp thân và chân, tỉ lệ tệ nhất | 5.12 lần | <= 1.35, lỗi khi > 1.8 | Tham khảo |  | ngực xoay: clip 2.2, nguồn 11.2; hông nhấp nhô 5.8/4.1, hông xoay 8.4/14.7, hông nghiêng 12.5/11.8, ngực xoay 2.2/11.2, chân trái vươn 84.6/75.4, tay trái vung 39.0/47.2, chân phải vươn 83.5/80.9, tay phải vung 14.4/47.2; nguồn Mixamo không phải nguồn của clip này; chỉ là đối chứng |
| AS_Walk | Giống nguồn | Lệch pha bước và nhịp hông | 0.0 khung | <= 1, lỗi khi > 2.5 | Tham khảo |  | hông nhấp nhô +0, chân trái vươn +0, chân phải vươn +0, hông xoay -2; nguồn Mixamo không phải nguồn của clip này; chỉ là đối chứng |
| AS_WalkToIdle | Cấu trúc | Cây xương | 74 xương, 1 gốc, 0 sai | 74 hoặc 142, 1 gốc, cha con như SK | Đạt |  |  |
| AS_WalkToIdle | Cấu trúc | fps và số khung | 30 fps, 18 khung | 30 fps, 18 khung | Đạt |  |  |
| AS_WalkToIdle | Cấu trúc | NaN | 0 | 0 khung | Đạt |  |  |
| AS_WalkToIdle | Cấu trúc | Scale xương | lệch 0.0000 | <= 0,002; định thức dương | Đạt | 0 | ball_r |
| AS_WalkToIdle | Cấu trúc | Root đứng yên | 0.000 cm, 0.000 độ | <= 0,01 cm và 0,05 độ | Đạt | 0 |  |
| AS_WalkToIdle | Cấu trúc | Độ dài xương so với SK | 0.000 cm | <= 0,05 cm (trừ pelvis, Sword_R, chain_back_*_01) | Đạt | 14 | calf_r |
| AS_WalkToIdle | Cấu trúc | sha256 khớp anim_info | khớp | khớp | Đạt |  |  |
| AS_WalkToIdle | Khung nối | Đầu nối AS_Walk khung 0, góc | 0.00 độ | <= 2, lỗi khi > 5 | Đạt | 0 | khai báo; lệch nhất: pinky_03_l 0.0, ring_03_l 0.0, ball_r 0.0 |
| AS_WalkToIdle | Khung nối | Đầu nối AS_Walk khung 0, vị trí | 0.00 cm | <= 1, lỗi khi > 3 | Đạt | 0 | index_02_r |
| AS_WalkToIdle | Khung nối | Đầu nối AS_Walk khung 0, váy khăn xích | 0.00 độ | <= 6, lỗi khi > 15 | Đạt | 0 | pauldron_r |
| AS_WalkToIdle | Khung nối | Đầu nối AS_Walk, đổi vận tốc đột ngột | 2.34 cm/khung | <= 9.70 (gia tốc lớn nhất trong clip) và <= 3 | Đạt | 0 | ball_l |
| AS_WalkToIdle | Khung nối | Cuối nối AS_Idle khung 0, góc | 0.00 độ | <= 2, lỗi khi > 5 | Đạt | 18 | khai báo; lệch nhất: index_02_r 0.0, thumb_03_r 0.0, pinky_02_l 0.0 |
| AS_WalkToIdle | Khung nối | Cuối nối AS_Idle khung 0, vị trí | 0.00 cm | <= 1, lỗi khi > 3 | Đạt | 18 | ball_r |
| AS_WalkToIdle | Khung nối | Cuối nối AS_Idle khung 0, váy khăn xích | 0.00 độ | <= 6, lỗi khi > 15 | Đạt | 18 | skirt_fl_01 |
| AS_WalkToIdle | Khung nối | Cuối nối AS_Idle, đổi vận tốc đột ngột | 2.12 cm/khung | <= 9.70 (gia tốc lớn nhất trong clip) và <= 3 | Đạt | 18 | calf_l |
| AS_WalkToIdle | Chân | Trượt chân trái, cm/khung | 0.15 | <= 0.5, lỗi khi > 1 | Đạt | 8 | tốc độ 180 * (1 - t/0.6)^2.447 |
| AS_WalkToIdle | Chân | Trôi cộng dồn một pha chạm, chân trái | 1.79 cm | <= 2, lỗi khi > 4 | Đạt | 17 |  |
| AS_WalkToIdle | Chân | Trượt lúc đặt/nhấc chân phải (khung sát mép pha chạm) | 0.25 cm/khung | <= 3; gót và mũi chân lăn nên khung mép luôn có chút | Đạt | 13 |  |
| AS_WalkToIdle | Chân | Trượt chân phải, cm/khung | 0.25 | <= 0.5, lỗi khi > 1 | Đạt | 0 | tốc độ 180 * (1 - t/0.6)^2.447 |
| AS_WalkToIdle | Chân | Trôi cộng dồn một pha chạm, chân phải | 0.47 cm | <= 2, lỗi khi > 4 | Đạt | 1 |  |
| AS_WalkToIdle | Chân | Đế giày lún sàn | 0.45 cm | <= 0.5, lỗi khi > 1 | Đạt | 2 |  |
| AS_WalkToIdle | Chân | Lơ lửng: chân thấp nhất cách sàn | 0.07 cm | <= 1, lỗi khi > 2 | Đạt | 3 |  |
| AS_WalkToIdle | Chân | Chân treo bất động trên không | 0 khung | < 4 khung liền (đứng yên, đế cao 1,5 đến 12 cm) | Đạt |  |  |
| AS_WalkToIdle | Chân | Toàn thân dưới sàn (trừ vải) | 0.45 cm | <= 0.5, lỗi khi > 1 | Đạt | 2 |  |
| AS_WalkToIdle | Khớp | Gối trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 18 | gập từ 8 đến 49 độ |
| AS_WalkToIdle | Khớp | Gối trái lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 2 |  |
| AS_WalkToIdle | Khớp | Gối trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_WalkToIdle | Khớp | Khuỷu trái gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 5 | gập từ 18 đến 27 độ |
| AS_WalkToIdle | Khớp | Khuỷu trái khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_WalkToIdle | Khớp | Gối phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 2 | gập từ 20 đến 63 độ |
| AS_WalkToIdle | Khớp | Gối phải lệch ngang khỏi mặt bản lề | 0.00 độ | <= 20, lỗi khi > 35 | Đạt | 5 |  |
| AS_WalkToIdle | Khớp | Gối phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_WalkToIdle | Khớp | Khuỷu phải gập ngược | 0.00 độ | <= 0, lỗi khi > 5 | Đạt | 18 | gập từ 32 đến 65 độ |
| AS_WalkToIdle | Khớp | Khuỷu phải khóa cứng | 0 khung | <= 5 khung liền dưới 3 độ và bất động | Đạt |  |  |
| AS_WalkToIdle | Giật | Khung nhảy, ngoài đoạn vung | 2.33 lần mức tự nhiên | <= 1.3, lỗi khi > 1.8 | Lỗi | 15 | hand_r nhảy 1.87 cm; 6 chỗ vượt; so với dải của 6 clip nguồn |
| AS_WalkToIdle | Giật | Tốc độ quay khớp lớn nhất (thân, tay, chân) | 19 độ/khung | <= 45 (1350 độ/s) | Đạt | 15 | upperarm_r |
| AS_WalkToIdle | Giật | Tốc độ quay ngón tay lớn nhất | 43 độ/khung | <= 45 | Đạt | 14 | middle_01_r |
| AS_WalkToIdle | Kiếm | Kiếm cắt thân và giáp | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_WalkToIdle | Kiếm | Kiếm cắt đầu, cổ | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_WalkToIdle | Kiếm | Lưỡi, chắn tay, đuôi kiếm cắt bàn tay phải | 0 | 0 | Đạt | 14.0 | hở nhỏ nhất 0.3 cm |
| AS_WalkToIdle | Kiếm | Kiếm cắt cẳng tay phải | 0 | 0 | Đạt | 14.0 | hở nhỏ nhất 2.6 cm |
| AS_WalkToIdle | Kiếm | Kiếm cắt váy | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_WalkToIdle | Kiếm | Kiếm cắt khăn | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_WalkToIdle | Kiếm | Kiếm cắt tóc | 0 | 0 | Đạt |  | luôn cách trên 6 cm |
| AS_WalkToIdle | Kiếm | Kiếm dưới sàn | 0.00 cm | <= 0.2, lỗi khi > 1 | Đạt | 18.0 | thấp nhất 0.4 cm |
| AS_WalkToIdle | Kiếm | Tay ôm cán khi kiếm đang đi (góc ôm) | 330.00 độ | >= 240, lỗi khi < 200 | Đạt | 0.0 | xét khi mũi trên 1 m/s |
| AS_WalkToIdle | Kiếm | Tay không nắm quanh cán | 4/29 mẫu, tay cách kiếm tối đa 0.5 cm | <= 1 cm (tay đặt trên đuôi kiếm khi chống) | Đạt | 17.0 |  |
| AS_WalkToIdle | Kiếm | Tay lún vào kiếm | 0.21 cm | <= 0.5, lỗi khi > 1 | Đạt | 13.0 | 95% đỉnh lún dưới 0.19 cm |
| AS_WalkToIdle | Giống nguồn | Hướng đoạn chân (trung vị, đoạn tệ nhất) | 9.3 độ | <= 12, lỗi khi > 20 | Tham khảo | 12 | calf_r; xấu nhất 14 độ; nguồn Mixamo không phải nguồn của clip này; chỉ là đối chứng |
| AS_WalkToIdle | Giống nguồn | Hướng đoạn tay trái | 13.1 độ | <= 15, lỗi khi > 28 | Tham khảo | 1 | lowerarm_l; xấu nhất 19 độ; nguồn Mixamo không phải nguồn của clip này; chỉ là đối chứng |
| AS_WalkToIdle | Giống nguồn | Hướng đoạn tay phải (tay kiếm) | 76.2 độ | <= 15, lỗi khi > 28 | Tham khảo | 14 | upperarm_r; xấu nhất 85 độ; nguồn Mixamo không phải nguồn của clip này; chỉ là đối chứng |
| AS_WalkToIdle | Giống nguồn | Quay hông, ngực, đầu so với nguồn (trung vị) | 31.4 độ | <= 15, lỗi khi > 25 | Tham khảo | 11 | head, pelvis 8, chest 10, head 31, foot_l 1, foot_r 26; nguồn Mixamo không phải nguồn của clip này; chỉ là đối chứng |
| AS_WalkToIdle | Giống nguồn | Biên độ nhịp thân và chân, tỉ lệ tệ nhất | 1.92 lần | <= 1.35, lỗi khi > 1.8 | Tham khảo |  | ngực xoay: clip 4.5, nguồn 8.6; hông nhấp nhô 8.8/6.1, hông xoay 9.6/8.8, hông nghiêng 9.9/5.6, ngực xoay 4.5/8.6, chân trái vươn 27.4/39.8, tay trái vung 29.8/15.8, chân phải vươn 46.3/43.0, tay phải vung 7.8/21.2; nguồn Mixamo không phải nguồn của clip này; chỉ là đối chứng |

## Độ giật theo xương (jerk hiệu dụng, m/s³)

| Clip | pelvis | chest | head | hand_l | hand_r | foot_l | foot_r | lowerarm_l | lowerarm_r | calf_l | calf_r | mui_kiem |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| AS_Idle | 1 | 3 | 7 | 1 | 0 | 0 | 0 | 8 | 6 | 3 | 1 | 0 |
| AS_IdleToWalk | 73 | 71 | 75 | 136 | 741 | 53 | 601 | 86 | 533 | 180 | 619 | 704 |
| AS_Run | 195 | 254 | 372 | 584 | 112 | 1042 | 1044 | 435 | 260 | 961 | 932 | 104 |
| AS_Slash | 163 | 201 | 312 | 366 | 1943 | 401 | 66 | 369 | 2184 | 618 | 167 | 7285 |
| AS_SlashMove | 162 | 197 | 330 | 455 | 1507 | 59 | 33 | 406 | 1572 | 206 | 87 | 6382 |
| AS_SlashMove_R | 178 | 212 | 343 | 437 | 1570 | 32 | 59 | 421 | 1602 | 145 | 423 | 6428 |
| AS_Walk | 128 | 124 | 127 | 207 | 47 | 866 | 887 | 167 | 135 | 979 | 1108 | 60 |
| AS_WalkToIdle | 88 | 85 | 87 | 179 | 765 | 50 | 972 | 115 | 595 | 193 | 937 | 762 |

## Chạy lại

```
python anims/kiem/script/a10_qa_chay.py --clip <thư mục clip> --ra <thư mục kết quả> [--moc ketqua.json cũ] [--tu_kiem]
```
Đầu vào (sha256, 12 ký tự): SK b61fd6beaeb6, v3 191767caa4cd, kiem 9e883ff56346, toc 3fe23aa6d027. Thời gian chạy 126 s.
